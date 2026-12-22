#!/usr/bin/env python3
"""Reconcile database.json with the repository tree and render README.md."""

import argparse
import copy
import datetime
import glob
import json
import os
import re
import subprocess
import sys
import urllib.parse

OS_ORDER = [
    "iOS",
    "iPadOS",
    "macOS",
    "watchOS",
    "tvOS",
    "visionOS",
    "audioOS",
    "bridgeOS",
    "HomeView",
]

OS_META = {
    "iOS":      {"desc": "iPhone, iPod touch, and Studio Display firmware", "default_device": "iPhone18,1"},
    "iPadOS":   {"desc": "iPad firmware", "default_device": "iPad16,6"},
    "macOS":    {"desc": "Apple Silicon Mac Universal IPSWs", "default_device": "Mac17,6"},
    "watchOS":  {"desc": "Apple Watch firmware", "default_device": "Watch7,11"},
    "tvOS":     {"desc": "Apple TV firmware", "default_device": "AppleTV5,3"},
    "visionOS": {"desc": "Apple Vision Pro firmware", "default_device": "RealityDevice14,1"},
    "audioOS":  {"desc": "HomePod and HomePod mini firmware", "default_device": "AudioAccessory6,1"},
    "bridgeOS": {"desc": "T2 Security Chip firmware", "default_device": "iBridge2,1"},
    "HomeView": {"desc": "Apple Home Hub / HomeAccessory firmware", "default_device": "HomeAccessory17,1"},
}


def clean_str(val) -> str:
    if val is None:
        return ""
    return str(val).strip()


def normalize_date(val) -> str:
    s = clean_str(val)
    if not s:
        return ""
    s = s.split("T", 1)[0].strip()
    return s if re.match(r"^\d{4}(-\d{2}(-\d{2})?)?$", s) else ""


def pretty_version(raw: str) -> str:
    v = re.sub(r"(?<=\d)_(?=\d)", ".", raw)
    return v.replace("_", " ").strip()


def major_of(version: str, build: str) -> str:
    v = clean_str(version)
    if v and v.lower() != "manual":
        m = re.match(r"^(\d+)", v)
        if m:
            return m.group(1)
    m_b = re.match(r"^(\d+)", clean_str(build))
    return m_b.group(1) if m_b else "unknown"


def build_sort_key(build: str):
    """Order release builds above beta/seed builds within the same build train."""
    m = re.match(r"^(\d+)([A-Z])(\d+)([a-z]*)$", clean_str(build))
    if m:
        train_num, train_letter, num_s, suffix = m.groups()
        num = int(num_s)
        is_release = 0 if (suffix and num >= 5000) else 1
        return (int(train_num), train_letter, is_release, num, suffix)
    return (0, "", 0, 0, clean_str(build))


def is_newer_or_equal_build(new_build: str, new_rel: str, cur_build: str, cur_rel: str) -> bool:
    """Compare two builds, using normalized release date only when both are present."""
    if new_rel and cur_rel and new_rel != cur_rel:
        return new_rel > cur_rel
    return build_sort_key(new_build) >= build_sort_key(cur_build)


def is_strictly_newer_build(new_build: str, new_rel: str, cur_build: str, cur_rel: str) -> bool:
    if new_rel and cur_rel and new_rel != cur_rel:
        return new_rel > cur_rel
    return build_sort_key(new_build) > build_sort_key(cur_build)


def parse_endpoint(token: str):
    if "_" in token:
        ver_raw, build = token.rsplit("_", 1)
        return pretty_version(ver_raw), build
    return "", token


def load_database(path: str) -> dict:
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            if isinstance(loaded, dict):
                return loaded
            print(f"::warning::{path} is not a JSON object; initializing empty DB", file=sys.stderr)
        except Exception as exc:
            print(f"::warning::Failed to read {path}: {exc}; initializing empty DB", file=sys.stderr)
    return {"schema_version": 1, "updated_at": "", "platforms": {}, "diffs": []}


def migrate_legacy_cache(platforms: dict):
    for path in sorted(glob.glob(".cache/*.json")):
        stem = os.path.splitext(os.path.basename(path))[0]
        if "-" not in stem:
            continue
        os_name, dev_key = stem.split("-", 1)
        if os_name not in OS_META:
            continue
        dev_id = dev_key.replace("_", ",")
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                dev_tracks = platforms[os_name].setdefault("baselines", {}).setdefault(dev_id, {})
                for maj, info in data.items():
                    if isinstance(info, dict) and clean_str(info.get("build")) and maj not in dev_tracks:
                        dev_tracks[maj] = {
                            "version": clean_str(info.get("version")),
                            "build": clean_str(info.get("build")),
                            "released": normalize_date(info.get("released")),
                        }
        except Exception as exc:
            print(f"::warning::Failed to migrate legacy cache {path}: {exc}", file=sys.stderr)


def merge_leg_updates(platforms: dict) -> dict:
    leg_updates = {}
    for path in sorted(glob.glob(".db-updates/*.json")):
        try:
            with open(path, "r", encoding="utf-8") as f:
                upd = json.load(f)
            if not isinstance(upd, dict):
                continue
            os_name = clean_str(upd.get("os"))
            dev = clean_str(upd.get("device"))
            if os_name not in OS_META or not dev:
                continue

            status = clean_str(upd.get("status"))
            do_diff = bool(upd.get("do_diff"))
            upd_path = clean_str(upd.get("path")).replace("\\", "/").rstrip("/")

            # Skip failed/incomplete diff records whose output path is empty
            if do_diff and not upd_path:
                print(f"::warning::Skipping incomplete diff update {path} (missing path)", file=sys.stderr)
                continue

            if upd_path:
                upd["path"] = upd_path
                leg_updates[upd_path] = upd

            nv = clean_str(upd.get("next_version"))
            nb = clean_str(upd.get("next_build"))
            nm = clean_str(upd.get("next_major"))
            nr = normalize_date(upd.get("next_released"))
            if nb and nv.lower() != "manual" and nm and nm.lower() not in ("manual", "unknown"):
                dev_tracks = platforms[os_name].setdefault("baselines", {}).setdefault(dev, {})
                cur = dev_tracks.get(nm)
                cur_build = clean_str(cur.get("build")) if isinstance(cur, dict) else ""
                cur_rel = normalize_date(cur.get("released")) if isinstance(cur, dict) else ""
                cur_ver = clean_str(cur.get("version")) if isinstance(cur, dict) else ""
                if (
                    not cur_build
                    or status == "baseline_reset"
                    or is_newer_or_equal_build(nb, nr, cur_build, cur_rel)
                ):
                    same_build = (nb == cur_build) and status != "baseline_reset"
                    dev_tracks[nm] = {
                        "version": nv or (cur_ver if same_build else ""),
                        "build": nb,
                        "released": nr or (cur_rel if same_build else ""),
                    }
        except Exception as exc:
            print(f"::warning::Failed to process leg update {path}: {exc}", file=sys.stderr)
    return leg_updates


def reconcile(db: dict, include_leg_updates: bool) -> dict:
    before = copy.deepcopy(db)
    before.pop("updated_at", None)

    platforms = db.setdefault("platforms", {})
    for os_name, meta in OS_META.items():
        p = platforms.setdefault(os_name, {})
        p["description"] = meta["desc"]
        p["default_device"] = meta["default_device"]
        p.setdefault("baselines", {})

    migrate_legacy_cache(platforms)
    leg_updates = merge_leg_updates(platforms) if include_leg_updates else {}

    existing_by_path = {
        clean_str(d.get("path")).rstrip("/"): d
        for d in db.get("diffs", [])
        if isinstance(d, dict) and clean_str(d.get("path"))
    }

    raw_tree = subprocess.check_output(
        ["git", "-c", "core.quotepath=false", "ls-tree", "-r", "--name-only", "-z", "HEAD"]
    )
    tree_files = [entry.decode("utf-8", errors="replace") for entry in raw_tree.split(b"\0") if entry]

    dir_files = {}
    for rel in tree_files:
        parts = rel.split("/")
        if len(parts) < 3 or parts[0] not in OS_META:
            continue
        if "__vs_" in parts[1] or "_vs_" in parts[1]:
            diff_dir = "/".join(parts[:2])
            dir_files.setdefault(diff_dir, []).append(parts[-1])
        elif len(parts) >= 4 and ("__vs_" in parts[2] or "_vs_" in parts[2]):
            diff_dir = "/".join(parts[:3])
            dir_files.setdefault(diff_dir, []).append(parts[-1])

    all_diffs = []
    for diff_dir, files in sorted(dir_files.items()):
        parts = diff_dir.split("/")
        os_name = parts[0]
        has_device_dir = len(parts) == 3
        if has_device_dir:
            dev_id = parts[1].replace("_", ",")
            folder = parts[2]
        else:
            dev_id = "Legacy"
            folder = parts[1]

        sep = "__vs_" if "__vs_" in folder else "_vs_"
        prev_tok, next_tok = folder.split(sep, 1)
        prev_ver, prev_build = parse_endpoint(prev_tok)
        next_ver, next_build = parse_endpoint(next_tok)

        prev_rec = existing_by_path.get(diff_dir, {})
        upd_rec = leg_updates.get(diff_dir, {})
        report_path = f"{diff_dir}/README.md" if "README.md" in files else diff_dir

        upd_pv = clean_str(upd_rec.get("prev_version"))
        upd_nv = clean_str(upd_rec.get("next_version"))
        pv = upd_pv if upd_pv and upd_pv.lower() != "manual" else (clean_str(prev_rec.get("prev_version")) or prev_ver)
        nv = upd_nv if upd_nv and upd_nv.lower() != "manual" else (clean_str(prev_rec.get("next_version")) or next_ver)
        rel_date = normalize_date(upd_rec.get("next_released")) or normalize_date(prev_rec.get("released"))

        resolved_dev = (
            clean_str(upd_rec.get("device"))
            or (clean_str(prev_rec.get("device")) if has_device_dir else dev_id)
            or dev_id
        )

        rec = {
            "id": diff_dir,
            "os": os_name,
            "device": resolved_dev,
            "prev_version": pv,
            "prev_build": clean_str(upd_rec.get("prev_build")) or clean_str(prev_rec.get("prev_build")) or prev_build,
            "next_version": nv,
            "next_build": clean_str(upd_rec.get("next_build")) or clean_str(prev_rec.get("next_build")) or next_build,
            "released": rel_date,
            "path": diff_dir,
            "report": report_path,
        }
        all_diffs.append(rec)

        # Seed missing/older baseline only from device-scoped (<OS>/<device>/<diff>) folders
        if has_device_dir:
            maj = major_of(rec["next_version"], rec["next_build"])
            if maj != "unknown":
                dev_tracks = platforms[os_name].setdefault("baselines", {}).setdefault(rec["device"], {})
                cur = dev_tracks.get(maj)
                cur_build = clean_str(cur.get("build")) if isinstance(cur, dict) else ""
                cur_rel = normalize_date(cur.get("released")) if isinstance(cur, dict) else ""
                cur_ver = clean_str(cur.get("version")) if isinstance(cur, dict) else ""
                if not cur_build or is_strictly_newer_build(rec["next_build"], rec["released"], cur_build, cur_rel):
                    same_build = rec["next_build"] == cur_build
                    dev_tracks[maj] = {
                        "version": rec["next_version"] or (cur_ver if same_build else ""),
                        "build": rec["next_build"],
                        "released": rec["released"] or (cur_rel if same_build else ""),
                    }
                elif rec["next_build"] == cur_build:
                    # Backfill missing metadata for the same baseline build
                    dev_tracks[maj] = {
                        "version": cur_ver or rec["next_version"],
                        "build": cur_build,
                        "released": cur_rel or rec["released"],
                    }

    all_diffs.sort(
        key=lambda d: (
            d["os"],
            normalize_date(d.get("released")) or "0000-00-00",
            build_sort_key(d["next_build"]),
            d["path"],
        ),
        reverse=True,
    )
    db["schema_version"] = 1
    db["diffs"] = all_diffs

    after = copy.deepcopy(db)
    after.pop("updated_at", None)

    if after != before or not db.get("updated_at"):
        db["updated_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    return db


def md_url(path: str) -> str:
    return urllib.parse.quote(path, safe="/,_-.")


def md_cell(text: str) -> str:
    return clean_str(text).replace("|", "\\|")


def render_readme(db: dict, repo: str) -> str:
    platforms = db.get("platforms", {})
    all_diffs = db.get("diffs", [])

    diffs_by_os = {o: [] for o in OS_ORDER}
    for d in all_diffs:
        if d.get("os") in diffs_by_os:
            diffs_by_os[d["os"]].append(d)

    for o in diffs_by_os:
        diffs_by_os[o].sort(
            key=lambda d: (
                normalize_date(d.get("released")) or "0000-00-00",
                build_sort_key(d["next_build"]),
                d["path"],
            ),
            reverse=True,
        )

    total_diffs = len(all_diffs)
    tracked_devices = sum(
        len(
            set(platforms.get(o, {}).get("baselines", {}).keys())
            | {d["device"] for d in diffs_by_os.get(o, []) if d["device"] != "Legacy"}
        )
        for o in OS_ORDER
    )

    updated_iso = db.get("updated_at") or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    badge_ts = (
        updated_iso.replace("T", "_")
        .replace("Z", "_UTC")
        .replace("-", "--")
        .replace(":", "%3A")
    )

    out = []
    out.append("# Apple IPSW Firmware Diffs")
    out.append("")
    out.append(
        "Automated binary, kernelcache, `dyld_shared_cache`, entitlement, launchd, and filesystem diffs across Apple platforms — powered by [`blacktop/ipsw`](https://github.com/blacktop/ipsw) and backed by [`database.json`](database.json)."
    )
    out.append("")
    out.append(
        f"![Total Diffs](https://img.shields.io/badge/Total_Diffs-{total_diffs}-blue?style=flat-square) "
        f"![Platforms](https://img.shields.io/badge/Platforms-{len(OS_ORDER)}-black?style=flat-square) "
        f"![Tracked Devices](https://img.shields.io/badge/Tracked_Devices-{tracked_devices}-success?style=flat-square) "
        f"![Last Sync](https://img.shields.io/badge/Updated-{badge_ts}-informational?style=flat-square)"
    )
    if repo:
        out.append("")
        out.append(
            f"> **On-Demand Diffs:** Trigger a comparison anytime from [**Actions -> Diff**](https://github.com/{repo}/actions/workflows/diff.yml)."
        )
    out.append("")

    nav_links = [f"[{o} ({len(diffs_by_os.get(o, []))})](#{o.lower()})" for o in OS_ORDER]
    out.append("**Jump to System:** " + " | ".join(nav_links))
    out.append("")
    out.append("---")
    out.append("")

    out.append("## Platform Overview")
    out.append("")
    out.append("| System | Tracked Devices | Latest Baseline | Diffs | Latest Report |")
    out.append("| :--- | :--- | :--- | :---: | :--- |")

    for o in OS_ORDER:
        p_data = platforms.get(o, {})
        p_baselines = p_data.get("baselines", {})
        os_diffs = diffs_by_os.get(o, [])

        devs = sorted(
            set(p_baselines.keys())
            | {d["device"] for d in os_diffs if d["device"] != "Legacy"}
        )
        dev_str = ", ".join(f"`{md_cell(d)}`" for d in devs) if devs else "—"

        best_entry = None
        for _, tracks in p_baselines.items():
            for maj, info in tracks.items():
                rel = normalize_date(info.get("released"))
                bld = clean_str(info.get("build"))
                ver = clean_str(info.get("version"))
                key = (rel or "0000-00-00", int(maj) if str(maj).isdigit() else -1, build_sort_key(bld))
                if best_entry is None or key > best_entry[0]:
                    best_entry = (key, ver, bld, rel)

        if best_entry:
            _, ver, bld, rel = best_entry
            ver_part = f"**{md_cell(ver)}** " if ver else ""
            rel_part = f" ({rel})" if rel else ""
            latest_base_str = f"{ver_part}`{md_cell(bld)}`{rel_part}"
        else:
            latest_base_str = "—"

        if os_diffs:
            top = os_diffs[0]
            latest_link = f"[`{md_cell(top['prev_build'])}` -> `{md_cell(top['next_build'])}`]({md_url(top['report'])})"
        else:
            latest_link = "Pending"

        out.append(
            f"| [**{o}**](#{o.lower()}) | {dev_str} | {latest_base_str} | **{len(os_diffs)}** | {latest_link} |"
        )

    out.append("")
    out.append("---")
    out.append("")

    for o in OS_ORDER:
        p_data = platforms.get(o, {})
        desc = p_data.get("description", f"{o} firmware diffs")
        p_baselines = p_data.get("baselines", {})
        os_diffs = diffs_by_os.get(o, [])

        out.append(f"## {o}")
        out.append("")
        out.append(f"*{desc}*")
        out.append("")

        if p_baselines:
            out.append("### Active Baselines")
            out.append("")
            out.append("| Device | Major | Version | Build | Released |")
            out.append("| :--- | :---: | :--- | :---: | :--- |")
            for dev_id in sorted(p_baselines.keys()):
                tracks = p_baselines[dev_id]
                for maj in sorted(tracks.keys(), key=lambda x: int(x) if str(x).isdigit() else -1, reverse=True):
                    info = tracks[maj]
                    ver = md_cell(info.get("version")) or "—"
                    bld = md_cell(info.get("build")) or "—"
                    rel = normalize_date(info.get("released")) or "—"
                    out.append(f"| `{md_cell(dev_id)}` | `{md_cell(maj)}.x` | **{ver}** | `{bld}` | {rel} |")
            out.append("")

        out.append("### Diff History")
        out.append("")
        if not os_diffs:
            out.append("| Device | Status | Notes |")
            out.append("| :--- | :--- | :--- |")
            devs = sorted(p_baselines.keys()) or [p_data.get("default_device", "Default")]
            for dev_id in devs:
                out.append(
                    f"| `{md_cell(dev_id)}` | Baseline Tracked | Next build release will automatically generate a diff |"
                )
            out.append("")
            continue

        def format_row(d: dict) -> str:
            pv = md_cell(d["prev_version"]) or "—"
            nv = md_cell(d["next_version"]) or "—"
            rep_label = "Markdown" if d["report"].endswith(".md") else "Report"
            return (
                f"| `{md_cell(d['device'])}` | {pv} | `{md_cell(d['prev_build'])}` | **{nv}** | **`{md_cell(d['next_build'])}`** | "
                f"[{rep_label}]({md_url(d['report'])}) / [Directory]({md_url(d['path'])}) |"
            )

        recent = os_diffs[:15]
        older = os_diffs[15:]

        out.append("| Device | From Version | From Build | To Version | To Build | Report |")
        out.append("| :--- | :--- | :---: | :--- | :---: | :--- |")
        for d in recent:
            out.append(format_row(d))
        out.append("")

        if older:
            out.append(f"<details><summary>Archive ({len(older)} older {o} diffs)</summary>")
            out.append("")
            out.append("| Device | From Version | From Build | To Version | To Build | Report |")
            out.append("| :--- | :--- | :---: | :--- | :---: | :--- |")
            for d in older:
                out.append(format_row(d))
            out.append("")
            out.append("</details>")
            out.append("")

    return "\n".join(out).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reconcile", action="store_true", help="Reconcile database.json only")
    parser.add_argument("--dashboard", action="store_true", help="Merge leg updates and render README.md")
    parser.add_argument("--repo", default="", help="GitHub owner/repo slug")
    args = parser.parse_args()

    db = load_database("database.json")
    db = reconcile(db, include_leg_updates=args.dashboard)

    with open("database.json", "w", encoding="utf-8") as f:
        json.dump(db, f, indent=2, sort_keys=True)
        f.write("\n")

    if args.dashboard:
        readme_text = render_readme(db, args.repo)
        with open("README.md", "w", encoding="utf-8") as f:
            f.write(readme_text)

    print(f"Processed database.json ({len(db.get('diffs', []))} diffs across {len(OS_ORDER)} systems)")


if __name__ == "__main__":
    main()
