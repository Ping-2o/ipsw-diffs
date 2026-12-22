# Apple IPSW Firmware Diffs

Automated binary, kernelcache, `dyld_shared_cache`, entitlement, launchd, and filesystem diffs across Apple platforms — powered by [`blacktop/ipsw`](https://github.com/blacktop/ipsw) and backed by [`database.json`](database.json).

![Total Diffs](https://img.shields.io/badge/Total_Diffs-195-blue?style=flat-square) ![Platforms](https://img.shields.io/badge/Platforms-9-black?style=flat-square) ![Tracked Devices](https://img.shields.io/badge/Tracked_Devices-10-success?style=flat-square) ![Last Sync](https://img.shields.io/badge/Updated-2026--12--22_16%3A35%3A30_UTC-informational?style=flat-square)

> **On-Demand Diffs:** Trigger a comparison anytime from [**Actions -> Diff**](https://github.com/Ping-2o/ipsw-diffs/actions/workflows/diff.yml).

**Jump to System:** [iOS (163)](#ios) | [iPadOS (2)](#ipados) | [macOS (25)](#macos) | [watchOS (1)](#watchos) | [tvOS (1)](#tvos) | [visionOS (2)](#visionos) | [audioOS (0)](#audioos) | [bridgeOS (0)](#bridgeos) | [HomeView (1)](#homeview)

---

## Platform Overview

| System | Tracked Devices | Latest Baseline | Diffs | Latest Report |
| :--- | :--- | :--- | :---: | :--- |
| [**iOS**](#ios) | `iPhone17,5`, `iPhone18,1` | **27.4 beta** `24D5036h` (2026-12-15) | **163** | [`24A435` -> `24D5036h`](iOS/iPhone17_5/27_3_24C65_vs_27_4_24D5036h_iPhone17,5/README.md) |
| [**iPadOS**](#ipados) | `iPad16,6` | **27.3 beta 3** `24C5058a` (2026-11-30) | **2** | [`24C5049f` -> `24C5058a`](iPadOS/iPad16_6/27_3_24C5049f_vs_27_3_24C5058a/README.md) |
| [**macOS**](#macos) | `Mac17,6` | **27.2.26B5086k** `Mac18,5` (2026-11-30) | **25** | [`26A5421a` -> `26A5425a`](macOS/27_0_26A5421a_vs_27_0_26A5425a/README.md) |
| [**watchOS**](#watchos) | `Watch7,11` | **27.2.1** `24S132` (2026-11-09) | **1** | [`24S118` -> `24S132`](watchOS/Watch7_11/27_2_24S118_vs_27_2_1_24S132/README.md) |
| [**tvOS**](#tvos) | `AppleTV5,3` | **26.6.1.23L781** `AppleTV5,3` | **1** | [`23L773` -> `AppleTV5,3`](tvOS/AppleTV5_3/26_6_23L773_vs_26_6_1_23L781_AppleTV5,3/README.md) |
| [**visionOS**](#visionos) | `RealityDevice14,1` | **27.3 beta 3** `24N5307a` (2026-11-30) | **2** | [`24N5298d` -> `24N5307a`](visionOS/RealityDevice14_1/27_3_24N5298d_vs_27_3_24N5307a/README.md) |
| [**audioOS**](#audioos) | `AudioAccessory6,1` | **26.6** `23L773` (2026-07-27) | **0** | Pending |
| [**bridgeOS**](#bridgeos) | `iBridge2,1` | **11.0** `24P6005` (2026-09-14) | **0** | Pending |
| [**HomeView**](#homeview) | `HomeAccessory17,1` | **27.2.2** `24V560` (2026-12-02) | **1** | [`24V553` -> `24V560`](HomeView/HomeAccessory17_1/27_2_1_24V553_vs_27_2_2_24V560/README.md) |

---

## iOS

*iPhone, iPod touch, and Studio Display firmware*

### Active Baselines

| Device | Major | Version | Build | Released |
| :--- | :---: | :--- | :---: | :--- |
| `iPhone17,5` | `27.x` | **27.4 beta** | `24D5036h` | 2026-12-15 |
| `iPhone17,5` | `18.x` | **18.4** | `22E5222f` | — |
| `iPhone18,1` | `27.x` | **27.3 beta 3** | `24C5058a` | 2026-11-30 |
| `iPhone18,1` | `26.x` | **26.7.1** | `23H30` | — |
| `iPhone18,1` | `23.x` | **23D771330a** | `iPhone17,1` | — |
| `iPhone18,1` | `18.x` | **18.7.7** | `22H340` | — |
| `iPhone18,1` | `17.x` | **17.7.8** | `21H440` | — |
| `iPhone18,1` | `16.x` | **16.7.15** | `20H380` | — |
| `iPhone18,1` | `15.x` | **15.8.7** | `19H411` | — |
| `iPhone18,1` | `12.x` | **12.5.8** | `16H88` | — |

### Diff History

| Device | From Version | From Build | To Version | To Build | Report |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `iPhone17,5` | 27.0 RC | `24A435` | **27.4 beta** | **`24D5036h`** | [Markdown](iOS/iPhone17_5/27_3_24C65_vs_27_4_24D5036h_iPhone17,5/README.md) / [Directory](iOS/iPhone17_5/27_3_24C65_vs_27_4_24D5036h_iPhone17,5) |
| `iPhone17,5` | 27.0 RC | `24A435` | **27.4 beta** | **`24D5036h`** | [Markdown](iOS/iPhone17_5/27_0_24A435_vs_27_4_24D5036h/README.md) / [Directory](iOS/iPhone17_5/27_0_24A435_vs_27_4_24D5036h) |
| `iPhone18,1` | 27.3 beta 2 | `24C5049f` | **27.3 beta 3** | **`24C5058a`** | [Markdown](iOS/iPhone18_1/27_3_24C5049f_vs_27_3_24C5058a/README.md) / [Directory](iOS/iPhone18_1/27_3_24C5049f_vs_27_3_24C5058a) |
| `Legacy` | 27.2 | `24B115` | **27.3** | **`24C5037i`** | [Markdown](iOS/27_2_24B115_vs_27_3_24C5037i/README.md) / [Directory](iOS/27_2_24B115_vs_27_3_24C5037i) |
| `Legacy` | 27.2 | `24B115` | **27.2.1** | **`24B156`** | [Markdown](iOS/27_2_24B115_vs_27_2_1_24B156/README.md) / [Directory](iOS/27_2_24B115_vs_27_2_1_24B156) |
| `Legacy` | 27.2 | `24B5110a` | **27.2** | **`24B115`** | [Markdown](iOS/27_2_24B5110a_vs_27_2_24B115/README.md) / [Directory](iOS/27_2_24B5110a_vs_27_2_24B115) |
| `Legacy` | 27.2 | `24B5099f` | **27.2** | **`24B5110a`** | [Markdown](iOS/27_2_24B5099f_vs_27_2_24B5110a/README.md) / [Directory](iOS/27_2_24B5099f_vs_27_2_24B5110a) |
| `Legacy` | 27.2 | `24B5089g` | **27.2** | **`24B5099f`** | [Markdown](iOS/27_2_24B5089g_vs_27_2_24B5099f/README.md) / [Directory](iOS/27_2_24B5089g_vs_27_2_24B5099f) |
| `Legacy` | 27.2 | `24B5084k` | **27.2** | **`24B5089g`** | [Markdown](iOS/27_2_24B5084k_vs_27_2_24B5089g/README.md) / [Directory](iOS/27_2_24B5084k_vs_27_2_24B5089g) |
| `Legacy` | 27.0 | `24A437` | **27.2** | **`24B5084k`** | [Markdown](iOS/27_0_24A437_vs_27_2_24B5084k/README.md) / [Directory](iOS/27_0_24A437_vs_27_2_24B5084k) |
| `Legacy` | 27.0 | `24A437` | **27.0.1** | **`24A446`** | [Markdown](iOS/27_0_24A437_vs_27_0_1_24A446/README.md) / [Directory](iOS/27_0_24A437_vs_27_0_1_24A446) |
| `Legacy` | 27.0 | `24A435` | **27.0** | **`24A437`** | [Markdown](iOS/27_0_24A435_vs_27_0_24A437/README.md) / [Directory](iOS/27_0_24A435_vs_27_0_24A437) |
| `Legacy` | 27.0 | `24A5430a` | **27.0** | **`24A435`** | [Markdown](iOS/27_0_24A5430a_vs_27_0_24A435/README.md) / [Directory](iOS/27_0_24A5430a_vs_27_0_24A435) |
| `Legacy` | 27.0 | `24A5424a` | **27.0** | **`24A5430a`** | [Markdown](iOS/27_0_24A5424a_vs_27_0_24A5430a/README.md) / [Directory](iOS/27_0_24A5424a_vs_27_0_24A5430a) |
| `Legacy` | 27.0 | `24A5418b` | **27.0** | **`24A5424a`** | [Markdown](iOS/27_0_24A5418b_vs_27_0_24A5424a/README.md) / [Directory](iOS/27_0_24A5418b_vs_27_0_24A5424a) |

<details><summary>Archive (148 older iOS diffs)</summary>

| Device | From Version | From Build | To Version | To Build | Report |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Legacy` | 27.0 | `24A5408d` | **27.0** | **`24A5418b`** | [Markdown](iOS/27_0_24A5408d_vs_27_0_24A5418b/README.md) / [Directory](iOS/27_0_24A5408d_vs_27_0_24A5418b) |
| `Legacy` | 27.0 | `24A5390f` | **27.0** | **`24A5408d`** | [Markdown](iOS/27_0_24A5390f_vs_27_0_24A5408d/README.md) / [Directory](iOS/27_0_24A5390f_vs_27_0_24A5408d) |
| `Legacy` | 27.0 | `24A5380h` | **27.0** | **`24A5390f`** | [Markdown](iOS/27_0_24A5380h_vs_27_0_24A5390f/README.md) / [Directory](iOS/27_0_24A5380h_vs_27_0_24A5390f) |
| `Legacy` | 27.0 | `24A5370h` | **27.0** | **`24A5380h`** | [Markdown](iOS/27_0_24A5370h_vs_27_0_24A5380h/README.md) / [Directory](iOS/27_0_24A5370h_vs_27_0_24A5380h) |
| `Legacy` | 27.0 | `24A5355q` | **27.0** | **`24A5370h`** | [Markdown](iOS/27_0_24A5355q_vs_27_0_24A5370h/README.md) / [Directory](iOS/27_0_24A5355q_vs_27_0_24A5370h) |
| `Legacy` | 26.5 | `23F77` | **27.0** | **`24A5355q`** | [Markdown](iOS/26_5_23F77_vs_27_0_24A5355q/README.md) / [Directory](iOS/26_5_23F77_vs_27_0_24A5355q) |
| `Legacy` | 26.7 | `23H24` | **26.7.1** | **`23H30`** | [Markdown](iOS/26_7_23H24_vs_26_7_1_23H30/README.md) / [Directory](iOS/26_7_23H24_vs_26_7_1_23H30) |
| `Legacy` | 26.6 | `23G71` | **26.6.1** | **`23G83`** | [Markdown](iOS/26_6_23G71_vs_26_6_1_23G83/README.md) / [Directory](iOS/26_6_23G71_vs_26_6_1_23G83) |
| `Legacy` | 26.6 | `23G71` | **26.6.1** | **`23G82`** | [Markdown](iOS/26_6_23G71_vs_26_6_1_23G82/README.md) / [Directory](iOS/26_6_23G71_vs_26_6_1_23G82) |
| `Legacy` | 26.6 | `23G5065a` | **26.6** | **`23G71`** | [Markdown](iOS/26_6_23G5065a_vs_26_6_23G71/README.md) / [Directory](iOS/26_6_23G5065a_vs_26_6_23G71) |
| `Legacy` | 26.6 | `23G5057c` | **26.6** | **`23G5065a`** | [Markdown](iOS/26_6_23G5057c_vs_26_6_23G5065a/README.md) / [Directory](iOS/26_6_23G5057c_vs_26_6_23G5065a) |
| `Legacy` | 26.6 | `23G5052d` | **26.6** | **`23G5057c`** | [Markdown](iOS/26_6_23G5052d_vs_26_6_23G5057c/README.md) / [Directory](iOS/26_6_23G5052d_vs_26_6_23G5057c) |
| `Legacy` | 26.6 | `23G5043d` | **26.6** | **`23G5052d`** | [Markdown](iOS/26_6_23G5043d_vs_26_6_23G5052d/README.md) / [Directory](iOS/26_6_23G5043d_vs_26_6_23G5052d) |
| `Legacy` | 26.6 | `23G5028e` | **26.6** | **`23G5043d`** | [Markdown](iOS/26_6_23G5028e_vs_26_6_23G5043d/README.md) / [Directory](iOS/26_6_23G5028e_vs_26_6_23G5043d) |
| `Legacy` | 26.5 | `23F77` | **26.6** | **`23G5028e`** | [Markdown](iOS/26_5_23F77_vs_26_6_23G5028e/README.md) / [Directory](iOS/26_5_23F77_vs_26_6_23G5028e) |
| `Legacy` | 26.5.1 | `23F81` | **26.5.2** | **`23F84`** | [Markdown](iOS/26_5_1_23F81_vs_26_5_2_23F84/README.md) / [Directory](iOS/26_5_1_23F81_vs_26_5_2_23F84) |
| `Legacy` | 26.5 | `23F77` | **26.5.1** | **`23F81`** | [Markdown](iOS/26_5_23F77_vs_26_5_1_23F81/README.md) / [Directory](iOS/26_5_23F77_vs_26_5_1_23F81) |
| `Legacy` | 26.5 | `23F75` | **26.5** | **`23F77`** | [Markdown](iOS/26_5_23F75_vs_26_5_23F77/README.md) / [Directory](iOS/26_5_23F75_vs_26_5_23F77) |
| `Legacy` | 26.5 | `23F5069b` | **26.5** | **`23F75`** | [Markdown](iOS/26_5_23F5069b_vs_26_5_23F75/README.md) / [Directory](iOS/26_5_23F5069b_vs_26_5_23F75) |
| `Legacy` | 26.5 | `23F5059e` | **26.5** | **`23F5069b`** | [Markdown](iOS/26_5_23F5059e_vs_26_5_23F5069b/README.md) / [Directory](iOS/26_5_23F5059e_vs_26_5_23F5069b) |
| `Legacy` | 26.5 | `23F5054h` | **26.5** | **`23F5059e`** | [Markdown](iOS/26_5_23F5054h_vs_26_5_23F5059e/README.md) / [Directory](iOS/26_5_23F5054h_vs_26_5_23F5059e) |
| `Legacy` | 26.5 | `23F5043k` | **26.5** | **`23F5054h`** | [Markdown](iOS/26_5_23F5043k_vs_26_5_23F5054h/README.md) / [Directory](iOS/26_5_23F5043k_vs_26_5_23F5054h) |
| `Legacy` | 26.5 | `23F5043g` | **26.5** | **`23F5043k`** | [Markdown](iOS/26_5_23F5043g__vs_26_5_23F5043k/README.md) / [Directory](iOS/26_5_23F5043g__vs_26_5_23F5043k) |
| `Legacy` | 26.4 | `23E246` | **26.5** | **`23F5043g`** | [Markdown](iOS/26_4_23E246__vs_26_5_23F5043g/README.md) / [Directory](iOS/26_4_23E246__vs_26_5_23F5043g) |
| `Legacy` | 26.4.1 | `23E254` | **26.4.2** | **`23E261`** | [Markdown](iOS/26_4_1_23E254_vs_26_4_2_23E261/README.md) / [Directory](iOS/26_4_1_23E254_vs_26_4_2_23E261) |
| `Legacy` | 26.4 | `23E246` | **26.4.1** | **`23E254`** | [Markdown](iOS/26_4_23E246_vs_26_4_1_23E254/README.md) / [Directory](iOS/26_4_23E246_vs_26_4_1_23E254) |
| `Legacy` | 26.4 | `23E244` | **26.4** | **`23E246`** | [Markdown](iOS/26_4_23E244__vs_26_4_23E246/README.md) / [Directory](iOS/26_4_23E244__vs_26_4_23E246) |
| `Legacy` | 26.4 | `23E5234a` | **26.4** | **`23E244`** | [Markdown](iOS/26_4_23E5234a__vs_26_4_23E244/README.md) / [Directory](iOS/26_4_23E5234a__vs_26_4_23E244) |
| `Legacy` | 26.4 | `23E5223k` | **26.4** | **`23E5234a`** | [Markdown](iOS/26_4_23E5223k__vs_26_4_23E5234a/README.md) / [Directory](iOS/26_4_23E5223k__vs_26_4_23E5234a) |
| `Legacy` | 26.4 | `23E5223f` | **26.4** | **`23E5223k`** | [Markdown](iOS/26_4_23E5223f__vs_26_4_23E5223k/README.md) / [Directory](iOS/26_4_23E5223f__vs_26_4_23E5223k) |
| `Legacy` | 26.4 | `23E5218e` | **26.4** | **`23E5223f`** | [Markdown](iOS/26_4_23E5218e__vs_26_4_23E5223f/README.md) / [Directory](iOS/26_4_23E5218e__vs_26_4_23E5223f) |
| `Legacy` | 26.4 | `23E5207q` | **26.4** | **`23E5218e`** | [Markdown](iOS/26_4_23E5207q__vs_26_4_23E5218e/README.md) / [Directory](iOS/26_4_23E5207q__vs_26_4_23E5218e) |
| `Legacy` | 26.3 | `23D127` | **26.4** | **`23E5207q`** | [Markdown](iOS/26_3_23D127__vs_26_4_23E5207q/README.md) / [Directory](iOS/26_3_23D127__vs_26_4_23E5207q) |
| `Legacy` | 26.3 | `23D127` | **26.3.1** | **`23D8133`** | [Markdown](iOS/26_3_23D127__vs_26_3_1_23D8133/README.md) / [Directory](iOS/26_3_23D127__vs_26_3_1_23D8133) |
| `Legacy` | 26.3 | `23D125` | **26.3** | **`23D127`** | [Markdown](iOS/26_3_23D125__vs_26_3_23D127/README.md) / [Directory](iOS/26_3_23D125__vs_26_3_23D127) |
| `Legacy` | 26.3 | `23D5114d` | **26.3** | **`23D125`** | [Markdown](iOS/26_3_23D5114d__vs_26_3_23D125/README.md) / [Directory](iOS/26_3_23D5114d__vs_26_3_23D125) |
| `Legacy` | 26.3 | `23D5103d` | **26.3** | **`23D5114d`** | [Markdown](iOS/26_3_23D5103d__vs_26_3_23D5114d/README.md) / [Directory](iOS/26_3_23D5103d__vs_26_3_23D5114d) |
| `Legacy` | 26.3 | `23D5089e` | **26.3** | **`23D5103d`** | [Markdown](iOS/26_3_23D5089e__vs_26_3_23D5103d/README.md) / [Directory](iOS/26_3_23D5089e__vs_26_3_23D5103d) |
| `Legacy` | 26.2 | `23C55` | **26.3** | **`23D5089e`** | [Markdown](iOS/26_2_23C55__vs_26_3_23D5089e/README.md) / [Directory](iOS/26_2_23C55__vs_26_3_23D5089e) |
| `Legacy` | 26.2 | `23C55` | **26.2.1** | **`23C71`** | [Markdown](iOS/26_2_23C55__vs_26_2_1_23C71/README.md) / [Directory](iOS/26_2_23C55__vs_26_2_1_23C71) |
| `Legacy` | 26.2 | `23C54` | **26.2** | **`23C55`** | [Markdown](iOS/26_2_23C54__vs_26_2_23C55/README.md) / [Directory](iOS/26_2_23C54__vs_26_2_23C55) |
| `Legacy` | 26.2 | `23C52` | **26.2** | **`23C54`** | [Markdown](iOS/26_2_23C52__vs_26_2_23C54/README.md) / [Directory](iOS/26_2_23C52__vs_26_2_23C54) |
| `Legacy` | 26.2 | `23C5044b` | **26.2** | **`23C52`** | [Markdown](iOS/26_2_23C5044b__vs_26_2_23C52/README.md) / [Directory](iOS/26_2_23C5044b__vs_26_2_23C52) |
| `Legacy` | 26.2 | `23C5033h` | **26.2** | **`23C5044b`** | [Markdown](iOS/26_2_23C5033h__vs_26_2_23C5044b/README.md) / [Directory](iOS/26_2_23C5033h__vs_26_2_23C5044b) |
| `Legacy` | 26.2 | `23C5027f` | **26.2** | **`23C5033h`** | [Markdown](iOS/26_2_23C5027f__vs_26_2_23C5033h/README.md) / [Directory](iOS/26_2_23C5027f__vs_26_2_23C5033h) |
| `Legacy` | 26.1 | `23B85` | **26.2** | **`23C5027f`** | [Markdown](iOS/26_1_23B85__vs_26_2_23C5027f/README.md) / [Directory](iOS/26_1_23B85__vs_26_2_23C5027f) |
| `Legacy` | 26.1 | `23B82` | **26.1** | **`23B85`** | [Markdown](iOS/26_1_23B82__vs_26_1_23B85/README.md) / [Directory](iOS/26_1_23B82__vs_26_1_23B85) |
| `Legacy` | 26.1 | `23B5073a` | **26.1** | **`23B82`** | [Markdown](iOS/26_1_23B5073a__vs_26_1_23B82/README.md) / [Directory](iOS/26_1_23B5073a__vs_26_1_23B82) |
| `Legacy` | 26.1 | `23B5064e` | **26.1** | **`23B5073a`** | [Markdown](iOS/26_1_23B5064e__vs_26_1_23B5073a/README.md) / [Directory](iOS/26_1_23B5064e__vs_26_1_23B5073a) |
| `Legacy` | 26.1 | `23B5059e` | **26.1** | **`23B5064e`** | [Markdown](iOS/26_1_23B5059e__vs_26_1_23B5064e/README.md) / [Directory](iOS/26_1_23B5059e__vs_26_1_23B5064e) |
| `Legacy` | 26.1 | `23B5044l` | **26.1** | **`23B5059e`** | [Markdown](iOS/26_1_23B5044l__vs_26_1_23B5059e/README.md) / [Directory](iOS/26_1_23B5044l__vs_26_1_23B5059e) |
| `Legacy` | 26.0 | `23A345` | **26.1** | **`23B5044l`** | [Markdown](iOS/26_0_23A345__vs_26_1_23B5044l/README.md) / [Directory](iOS/26_0_23A345__vs_26_1_23B5044l) |
| `Legacy` | 26.0 | `23A345` | **26.0.1** | **`23A355`** | [Markdown](iOS/26_0_23A345__vs_26_0_1_23A355/README.md) / [Directory](iOS/26_0_23A345__vs_26_0_1_23A355) |
| `Legacy` | 26.0 | `23A341` | **26.0** | **`23A345`** | [Markdown](iOS/26_0_23A341__vs_26_0_23A345/README.md) / [Directory](iOS/26_0_23A341__vs_26_0_23A345) |
| `Legacy` | 26.0 | `23A340` | **26.0** | **`23A341`** | [Markdown](iOS/26_0_23A340__vs_26_0_23A341/README.md) / [Directory](iOS/26_0_23A340__vs_26_0_23A341) |
| `Legacy` | 26.0 | `23A5336a` | **26.0** | **`23A340`** | [Markdown](iOS/26_0_23A5336a__vs_26_0_23A340/README.md) / [Directory](iOS/26_0_23A5336a__vs_26_0_23A340) |
| `Legacy` | 26.0 | `23A5326a` | **26.0** | **`23A340`** | [Markdown](iOS/26_0_23A5326a__vs_26_0_23A340/README.md) / [Directory](iOS/26_0_23A5326a__vs_26_0_23A340) |
| `Legacy` | 26.0 | `23A5330a` | **26.0** | **`23A5336a`** | [Markdown](iOS/26_0_23A5330a__vs_26_0_23A5336a/README.md) / [Directory](iOS/26_0_23A5330a__vs_26_0_23A5336a) |
| `Legacy` | 26.0 | `23A5326a` | **26.0** | **`23A5330a`** | [Markdown](iOS/26_0_23A5326a__vs_26_0_23A5330a/README.md) / [Directory](iOS/26_0_23A5326a__vs_26_0_23A5330a) |
| `Legacy` | 26.0 | `23A5318c` | **26.0** | **`23A5326a`** | [Markdown](iOS/26_0_23A5318c__vs_26_0_23A5326a/README.md) / [Directory](iOS/26_0_23A5318c__vs_26_0_23A5326a) |
| `Legacy` | 26.0 | `23A5308g` | **26.0** | **`23A5318c`** | [Markdown](iOS/26_0_23A5308g__vs_26_0_23A5318c/README.md) / [Directory](iOS/26_0_23A5308g__vs_26_0_23A5318c) |
| `Legacy` | 26.0 | `23A5297i` | **26.0** | **`23A5308g`** | [Markdown](iOS/26_0_23A5297i__vs_26_0_23A5308g/README.md) / [Directory](iOS/26_0_23A5297i__vs_26_0_23A5308g) |
| `Legacy` | 26.0 | `23A5287g` | **26.0** | **`23A5297i`** | [Markdown](iOS/26_0_23A5287g__vs_26_0_23A5297i/README.md) / [Directory](iOS/26_0_23A5287g__vs_26_0_23A5297i) |
| `Legacy` | 26.0 | `23A5276f` | **26.0** | **`23A5287g`** | [Markdown](iOS/26_0_23A5276f__vs_26_0_23A5287g/README.md) / [Directory](iOS/26_0_23A5276f__vs_26_0_23A5287g) |
| `Legacy` | 26.0 | `23A5260u` | **26.0** | **`23A5276f`** | [Markdown](iOS/26_0_23A5260u__vs_26_0_23A5276f/README.md) / [Directory](iOS/26_0_23A5260u__vs_26_0_23A5276f) |
| `Legacy` | 26.0 | `23A5260n` | **26.0** | **`23A5260u`** | [Markdown](iOS/26_0_23A5260n__vs_26_0_23A5260u/README.md) / [Directory](iOS/26_0_23A5260n__vs_26_0_23A5260u) |
| `Legacy` | 18.5 | `22F76` | **26.0** | **`23A5260n`** | [Markdown](iOS/18_5_22F76__vs_26_0_23A5260n/README.md) / [Directory](iOS/18_5_22F76__vs_26_0_23A5260n) |
| `Legacy` | 18.7.7 | `22H333` | **18.7.7** | **`22H340`** | [Markdown](iOS/18_7_7_22H333__vs_18_7_7_22H340/README.md) / [Directory](iOS/18_7_7_22H333__vs_18_7_7_22H340) |
| `Legacy` | 18.7.6 | `22H320` | **18.7.7** | **`22H340`** | [Markdown](iOS/18_7_6_22H320__vs_18_7_7_22H340/README.md) / [Directory](iOS/18_7_6_22H320__vs_18_7_7_22H340) |
| `Legacy` | 18.7.2 | `22H124` | **18.7.3** | **`22H217`** | [Markdown](iOS/18_7_2_22H124__vs_18_7_3_22H217/README.md) / [Directory](iOS/18_7_2_22H124__vs_18_7_3_22H217) |
| `Legacy` | 18.7.1 | `22H31` | **18.7.2** | **`22H124`** | [Markdown](iOS/18_7_1_22H31__vs_18_7_2_22H124/README.md) / [Directory](iOS/18_7_1_22H31__vs_18_7_2_22H124) |
| `Legacy` | 18.6.1 | `22G90` | **18.6.2** | **`22G100`** | [Markdown](iOS/18_6_1_22G90__vs_18_6_2_22G100/README.md) / [Directory](iOS/18_6_1_22G90__vs_18_6_2_22G100) |
| `Legacy` | 18.6 | `22G86` | **18.6.1** | **`22G90`** | [Markdown](iOS/18_6_22G86__vs_18_6_1_22G90/README.md) / [Directory](iOS/18_6_22G86__vs_18_6_1_22G90) |
| `Legacy` | 18.6 | `22G84` | **18.6** | **`22G86`** | [Markdown](iOS/18_6_22G84__vs_18_6_22G86/README.md) / [Directory](iOS/18_6_22G84__vs_18_6_22G86) |
| `Legacy` | 18.6 | `22G5073b` | **18.6** | **`22G84`** | [Markdown](iOS/18_6_22G5073b__vs_18_6_22G84/README.md) / [Directory](iOS/18_6_22G5073b__vs_18_6_22G84) |
| `Legacy` | 18.6 | `22G5064d` | **18.6** | **`22G5073b`** | [Markdown](iOS/18_6_22G5064d__vs_18_6_22G5073b/README.md) / [Directory](iOS/18_6_22G5064d__vs_18_6_22G5073b) |
| `Legacy` | 18.6 | `22G5054d` | **18.6** | **`22G5064d`** | [Markdown](iOS/18_6_22G5054d__vs_18_6_22G5064d/README.md) / [Directory](iOS/18_6_22G5054d__vs_18_6_22G5064d) |
| `Legacy` | 18.5 | `22F76` | **18.6** | **`22G5054d`** | [Markdown](iOS/18_5_22F76__vs_18_6_22G5054d/README.md) / [Directory](iOS/18_5_22F76__vs_18_6_22G5054d) |
| `Legacy` | 18.5 | `22F75` | **18.5** | **`22F76`** | [Markdown](iOS/18_5_22F75__vs_18_5_22F76/README.md) / [Directory](iOS/18_5_22F75__vs_18_5_22F76) |
| `Legacy` | 18.5 | `22F5068a` | **18.5** | **`22F75`** | [Markdown](iOS/18_5_22F5068a__vs_18_5_22F75/README.md) / [Directory](iOS/18_5_22F5068a__vs_18_5_22F75) |
| `Legacy` | 18.5 | `22F5053j` | **18.5** | **`22F5068a`** | [Markdown](iOS/18_5_22F5053j__vs_18_5_22F5068a/README.md) / [Directory](iOS/18_5_22F5053j__vs_18_5_22F5068a) |
| `Legacy` | 18.5 | `22F5053f` | **18.5** | **`22F5053j`** | [Markdown](iOS/18_5_22F5053f__vs_18_5_22F5053j/README.md) / [Directory](iOS/18_5_22F5053f__vs_18_5_22F5053j) |
| `Legacy` | 18.5 | `22F5042g` | **18.5** | **`22F5053f`** | [Markdown](iOS/18_5_22F5042g__vs_18_5_22F5053f/README.md) / [Directory](iOS/18_5_22F5042g__vs_18_5_22F5053f) |
| `Legacy` | 18.4 | `22E240` | **18.5** | **`22F5042g`** | [Markdown](iOS/18_4_22E240__vs_18_5_22F5042g/README.md) / [Directory](iOS/18_4_22E240__vs_18_5_22F5042g) |
| `Legacy` | 18.4 | `22E240` | **18.4.1** | **`22E252`** | [Markdown](iOS/18_4_22E240__vs_18_4_1_22E252/README.md) / [Directory](iOS/18_4_22E240__vs_18_4_1_22E252) |
| `Legacy` | 18.4 | `22E239` | **18.4** | **`22E240`** | [Markdown](iOS/18_4_22E239__vs_18_4_22E240/README.md) / [Directory](iOS/18_4_22E239__vs_18_4_22E240) |
| `Legacy` | 18.4 | `22E5232a` | **18.4** | **`22E239`** | [Markdown](iOS/18_4_22E5232a__vs_18_4_22E239/README.md) / [Directory](iOS/18_4_22E5232a__vs_18_4_22E239) |
| `Legacy` | 18.4 | `22E5222f` | **18.4** | **`22E5232a`** | [Markdown](iOS/18_4_22E5222f__vs_18_4_22E5232a/README.md) / [Directory](iOS/18_4_22E5222f__vs_18_4_22E5232a) |
| `iPhone17,5` | 18.4 | `22E5216h` | **18.4** | **`22E5222f`** | [Markdown](iOS/iPhone17_5/18_4_22E5216h__vs_18_4_22E5222f/README.md) / [Directory](iOS/iPhone17_5/18_4_22E5216h__vs_18_4_22E5222f) |
| `Legacy` | 18.4 | `22E5216h` | **18.4** | **`22E5222f`** | [Markdown](iOS/18_4_22E5216h__vs_18_4_22E5222f/README.md) / [Directory](iOS/18_4_22E5216h__vs_18_4_22E5222f) |
| `Legacy` | 18.4 | `22E5200s` | **18.4** | **`22E5216h`** | [Markdown](iOS/18_4_22E5200s__vs_18_4_22E5216h/README.md) / [Directory](iOS/18_4_22E5200s__vs_18_4_22E5216h) |
| `Legacy` | 18.3.1 | `22D8075` | **18.4** | **`22E5216h`** | [Markdown](iOS/18_3_1_22D8075__vs_18_4_22E5216h/README.md) / [Directory](iOS/18_3_1_22D8075__vs_18_4_22E5216h) |
| `Legacy` | 18.3.1 | `22D72` | **18.4** | **`22E5200s`** | [Markdown](iOS/18_3_1_22D72__vs_18_4_22E5200s/README.md) / [Directory](iOS/18_3_1_22D72__vs_18_4_22E5200s) |
| `Legacy` | 18.3.1 | `22D72` | **18.3.2** | **`22D82`** | [Markdown](iOS/18_3_1_22D72__vs_18_3_2_22D82/README.md) / [Directory](iOS/18_3_1_22D72__vs_18_3_2_22D82) |
| `Legacy` | 18.3 | `22D63` | **18.3.1** | **`22D72`** | [Markdown](iOS/18_3_22D63__vs_18_3_1_22D72/README.md) / [Directory](iOS/18_3_22D63__vs_18_3_1_22D72) |
| `Legacy` | 18.3 | `22D63` | **18.3** | **`22D64`** | [Markdown](iOS/18_3_22D63__vs_18_3_22D64/README.md) / [Directory](iOS/18_3_22D63__vs_18_3_22D64) |
| `Legacy` | 18.3 | `22D60` | **18.3** | **`22D63`** | [Markdown](iOS/18_3_22D60__vs_18_3_22D63/README.md) / [Directory](iOS/18_3_22D60__vs_18_3_22D63) |
| `Legacy` | 18.3 | `22D5055b` | **18.3** | **`22D60`** | [Markdown](iOS/18_3_22D5055b__vs_18_3_22D60/README.md) / [Directory](iOS/18_3_22D5055b__vs_18_3_22D60) |
| `Legacy` | 18.3 | `22D5040d` | **18.3** | **`22D5055b`** | [Markdown](iOS/18_3_22D5040d__vs_18_3_22D5055b/README.md) / [Directory](iOS/18_3_22D5040d__vs_18_3_22D5055b) |
| `Legacy` | 18.3 | `22D5034e` | **18.3** | **`22D5040d`** | [Markdown](iOS/18_3_22D5034e__vs_18_3_22D5040d/README.md) / [Directory](iOS/18_3_22D5034e__vs_18_3_22D5040d) |
| `Legacy` | 18.2 | `22C152` | **18.3** | **`22D5034e`** | [Markdown](iOS/18_2_22C152__vs_18_3_22D5034e/README.md) / [Directory](iOS/18_2_22C152__vs_18_3_22D5034e) |
| `Legacy` | 18.2 | `22C152` | **18.2.1** | **`22C161`** | [Markdown](iOS/18_2_22C152__vs_18_2_1_22C161/README.md) / [Directory](iOS/18_2_22C152__vs_18_2_1_22C161) |
| `Legacy` | 18.2 | `22C151` | **18.2** | **`22C152`** | [Markdown](iOS/18_2_22C151__vs_18_2_22C152/README.md) / [Directory](iOS/18_2_22C151__vs_18_2_22C152) |
| `Legacy` | 18.2 | `22C150` | **18.2** | **`22C151`** | [Markdown](iOS/18_2_22C150__vs_18_2_22C151/README.md) / [Directory](iOS/18_2_22C150__vs_18_2_22C151) |
| `Legacy` | 18.2 | `22C5142a` | **18.2** | **`22C150`** | [Markdown](iOS/18_2_22C5142a__vs_18_2_22C150/README.md) / [Directory](iOS/18_2_22C5142a__vs_18_2_22C150) |
| `Legacy` | 18.2 | `22C5131e` | **18.2** | **`22C5142a`** | [Markdown](iOS/18_2_22C5131e__vs_18_2_22C5142a/README.md) / [Directory](iOS/18_2_22C5131e__vs_18_2_22C5142a) |
| `Legacy` | 18.2 | `22C5125e` | **18.2** | **`22C5131e`** | [Markdown](iOS/18_2_22C5125e__vs_18_2_22C5131e/README.md) / [Directory](iOS/18_2_22C5125e__vs_18_2_22C5131e) |
| `Legacy` | 18.2 | `22C5109p` | **18.2** | **`22C5125e`** | [Markdown](iOS/18_2_22C5109p__vs_18_2_22C5125e/README.md) / [Directory](iOS/18_2_22C5109p__vs_18_2_22C5125e) |
| `Legacy` | 18.1 | `22B82` | **18.2** | **`22C5109p`** | [Markdown](iOS/18_1_22B82__vs_18_2_22C5109p/README.md) / [Directory](iOS/18_1_22B82__vs_18_2_22C5109p) |
| `Legacy` | 18.1 | `22B82` | **18.1.1** | **`22B91`** | [Markdown](iOS/18_1_22B82__vs_18_1_1_22B91/README.md) / [Directory](iOS/18_1_22B82__vs_18_1_1_22B91) |
| `Legacy` | 18.1 | `22B5075a` | **18.1** | **`22B82`** | [Markdown](iOS/18_1_22B5075a__vs_18_1_22B82/README.md) / [Directory](iOS/18_1_22B5075a__vs_18_1_22B82) |
| `Legacy` | 18.1 | `22B5069a` | **18.1** | **`22B5075a`** | [Markdown](iOS/18_1_22B5069a__vs_18_1_22B5075a/README.md) / [Directory](iOS/18_1_22B5069a__vs_18_1_22B5075a) |
| `Legacy` | 18.1 | `22B5054e` | **18.1** | **`22B5069a`** | [Markdown](iOS/18_1_22B5054e__vs_18_1_22B5069a/README.md) / [Directory](iOS/18_1_22B5054e__vs_18_1_22B5069a) |
| `Legacy` | 18.1 | `22B5045h` | **18.1** | **`22B5054e`** | [Markdown](iOS/18_1_22B5045h__vs_18_1_22B5054e/README.md) / [Directory](iOS/18_1_22B5045h__vs_18_1_22B5054e) |
| `Legacy` | 18.1 | `22B5045g` | **18.1** | **`22B5045h`** | [Markdown](iOS/18_1_22B5045g__vs_18_1_22B5045h/README.md) / [Directory](iOS/18_1_22B5045g__vs_18_1_22B5045h) |
| `Legacy` | 18.1 | `22B5034e` | **18.1** | **`22B5045g`** | [Markdown](iOS/18_1_22B5034e__vs_18_1_22B5045g/README.md) / [Directory](iOS/18_1_22B5034e__vs_18_1_22B5045g) |
| `Legacy` | 18.1 | `22B5023e` | **18.1** | **`22B5034e`** | [Markdown](iOS/18_1_22B5023e__vs_18_1_22B5034e/README.md) / [Directory](iOS/18_1_22B5023e__vs_18_1_22B5034e) |
| `Legacy` | 18.1 | `22B5007p` | **18.1** | **`22B5023e`** | [Markdown](iOS/18_1_22B5007p__vs_18_1_22B5023e/README.md) / [Directory](iOS/18_1_22B5007p__vs_18_1_22B5023e) |
| `Legacy` | 18.0 | `22A5316k` | **18.1** | **`22B5007p`** | [Report](iOS/18_0_22A5316k__vs_18_1_22B5007p) / [Directory](iOS/18_0_22A5316k__vs_18_1_22B5007p) |
| `Legacy` | 18.0 | `22A3354` | **18.0.1** | **`22A3370`** | [Markdown](iOS/18_0_22A3354__vs_18_0_1_22A3370/README.md) / [Directory](iOS/18_0_22A3354__vs_18_0_1_22A3370) |
| `Legacy` | 18.0 | `22A5350a` | **18.0** | **`22A3354`** | [Markdown](iOS/18_0_22A5350a__vs_18_0_22A3354/README.md) / [Directory](iOS/18_0_22A5350a__vs_18_0_22A3354) |
| `Legacy` | 18.0 | `22A5346a` | **18.0** | **`22A5350a`** | [Markdown](iOS/18_0_22A5346a__vs_18_0_22A5350a/README.md) / [Directory](iOS/18_0_22A5346a__vs_18_0_22A5350a) |
| `Legacy` | 18.0 | `22A5338b` | **18.0** | **`22A5346a`** | [Markdown](iOS/18_0_22A5338b__vs_18_0_22A5346a/README.md) / [Directory](iOS/18_0_22A5338b__vs_18_0_22A5346a) |
| `Legacy` | 18.0 | `22A5326f` | **18.0** | **`22A5338b`** | [Markdown](iOS/18_0_22A5326f__vs_18_0_22A5338b/README.md) / [Directory](iOS/18_0_22A5326f__vs_18_0_22A5338b) |
| `Legacy` | 18.0 | `22A5316k` | **18.0** | **`22A5326f`** | [Report](iOS/18_0_22A5316k__vs_18_0_22A5326f) / [Directory](iOS/18_0_22A5316k__vs_18_0_22A5326f) |
| `Legacy` | 18.0 | `22A5307i` | **18.0** | **`22A5316j`** | [Report](iOS/18_0_22A5307i__vs_18_0_22A5316j) / [Directory](iOS/18_0_22A5307i__vs_18_0_22A5316j) |
| `Legacy` | 18.0 | `22A5307f` | **18.0** | **`22A5307i`** | [Report](iOS/18_0_22A5307f__vs_18_0_22A5307i) / [Directory](iOS/18_0_22A5307f__vs_18_0_22A5307i) |
| `Legacy` | 18.0 | `22A5297f` | **18.0** | **`22A5307f`** | [Report](iOS/18_0_22A5297f__vs_18_0_22A5307f) / [Directory](iOS/18_0_22A5297f__vs_18_0_22A5307f) |
| `Legacy` | 18.0 | `22A5282m` | **18.0** | **`22A5297f`** | [Report](iOS/18_0_22A5282m__vs_18_0_22A5297f) / [Directory](iOS/18_0_22A5282m__vs_18_0_22A5297f) |
| `Legacy` | 17.5.1 | `21F90` | **18.0** | **`22A5282m`** | [Report](iOS/17_5_1_21F90__vs_18_0_22A5282m) / [Directory](iOS/17_5_1_21F90__vs_18_0_22A5282m) |
| `Legacy` | 17.7.7 | `21H433` | **17.7.8** | **`21H440`** | [Markdown](iOS/17_7_7_21H433__vs_17_7_8_21H440/README.md) / [Directory](iOS/17_7_7_21H433__vs_17_7_8_21H440) |
| `Legacy` | 17.7.5 | `21H420` | **17.7.6** | **`21H423`** | [Markdown](iOS/17_7_5_21H420__vs_17_7_6_21H423/README.md) / [Directory](iOS/17_7_5_21H420__vs_17_7_6_21H423) |
| `Legacy` | 17.6.1 | `21G101` | **17.7** | **`21H16`** | [Markdown](iOS/17_6_1_21G101__vs_17_7_21H16/README.md) / [Directory](iOS/17_6_1_21G101__vs_17_7_21H16) |
| `Legacy` | 17.6.1 | `21G93` | **17.6.1** | **`21G101`** | [Markdown](iOS/17_6_1_21G93__vs_17_6_1_21G101/README.md) / [Directory](iOS/17_6_1_21G93__vs_17_6_1_21G101) |
| `Legacy` | 17.6 | `21G79` | **17.6.1** | **`21G93`** | [Markdown](iOS/17_6_21G79__vs_17_6_1_21G93/README.md) / [Directory](iOS/17_6_21G79__vs_17_6_1_21G93) |
| `Legacy` | 17.6 | `21G5075a` | **17.6** | **`21G79`** | [Report](iOS/17_6_21G5075a__vs_17_6_21G79) / [Directory](iOS/17_6_21G5075a__vs_17_6_21G79) |
| `Legacy` | 17.6 | `21G5066d` | **17.6** | **`21G5075a`** | [Report](iOS/17_6_21G5066d__vs_17_6_21G5075a) / [Directory](iOS/17_6_21G5066d__vs_17_6_21G5075a) |
| `Legacy` | 17.6 | `21G5061c` | **17.6** | **`21G5066d`** | [Report](iOS/17_6_21G5061c__vs_17_6_21G5066d) / [Directory](iOS/17_6_21G5061c__vs_17_6_21G5066d) |
| `Legacy` | 17.6 | `21G5052e` | **17.6** | **`21G5061c`** | [Report](iOS/17_6_21G5052e__vs_17_6_21G5061c) / [Directory](iOS/17_6_21G5052e__vs_17_6_21G5061c) |
| `Legacy` | 16.7.14 | `20H370` | **16.7.15** | **`20H380`** | [Markdown](iOS/16_7_14_20H370__vs_16_7_15_20H380/README.md) / [Directory](iOS/16_7_14_20H370__vs_16_7_15_20H380) |
| `Legacy` | 16.7.13 | `20H365` | **16.7.14** | **`20H370`** | [Markdown](iOS/16_7_13_20H365__vs_16_7_14_20H370/README.md) / [Directory](iOS/16_7_13_20H365__vs_16_7_14_20H370) |
| `Legacy` | 15.8.6 | `19H402` | **15.8.7** | **`19H411`** | [Markdown](iOS/15_8_6_19H402__vs_15_8_7_19H411/README.md) / [Directory](iOS/15_8_6_19H402__vs_15_8_7_19H411) |
| `Legacy` | 12.5.7 | `16H81` | **12.5.8** | **`16H88`** | [Markdown](iOS/12_5_7_16H81__vs_12_5_8_16H88/README.md) / [Directory](iOS/12_5_7_16H81__vs_12_5_8_16H88) |
| `iPhone18,1` | 27.3 | `24C5058a` | **27.3.24C65** | **`iPhone18,1`** | [Markdown](iOS/iPhone18_1/27_3_24C5058a_vs_27_3_24C65_iPhone18,1/README.md) / [Directory](iOS/iPhone18_1/27_3_24C5058a_vs_27_3_24C65_iPhone18,1) |
| `iPhone17,5` | 27.3 | `24C65` | **27.3.24C69** | **`iPhone17,5`** | [Markdown](iOS/iPhone17_5/27_3_24C65_vs_27_3_24C69_iPhone17,5/README.md) / [Directory](iOS/iPhone17_5/27_3_24C65_vs_27_3_24C69_iPhone17,5) |
| `iPhone17,5` | 27.2 | `24B115` | **27.3.24C65** | **`iPhone17,5`** | [Markdown](iOS/iPhone17_5/27_2_24B115_vs_27_3_24C65_iPhone17,5/README.md) / [Directory](iOS/iPhone17_5/27_2_24B115_vs_27_3_24C65_iPhone17,5) |
| `iPhone17,5` | 27.0 | `24A435` | **27.3.24C65** | **`iPhone17,5`** | [Markdown](iOS/iPhone17_5/27_0_24A435_vs_27_3_24C65_iPhone17,5/README.md) / [Directory](iOS/iPhone17_5/27_0_24A435_vs_27_3_24C65_iPhone17,5) |
| `Legacy` | 23D8133 | `iPhone17,1` | **23D771330a** | **`iPhone17,1`** | [Markdown](iOS/23D8133__iPhone17,1__vs_23D771330a__iPhone17,1/README.md) / [Directory](iOS/23D8133__iPhone17,1__vs_23D771330a__iPhone17,1) |

</details>

## iPadOS

*iPad firmware*

### Active Baselines

| Device | Major | Version | Build | Released |
| :--- | :---: | :--- | :---: | :--- |
| `iPad16,6` | `27.x` | **27.3 beta 3** | `24C5058a` | 2026-11-30 |

### Diff History

| Device | From Version | From Build | To Version | To Build | Report |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `iPad16,6` | 27.3 beta 2 | `24C5049f` | **27.3 beta 3** | **`24C5058a`** | [Markdown](iPadOS/iPad16_6/27_3_24C5049f_vs_27_3_24C5058a/README.md) / [Directory](iPadOS/iPad16_6/27_3_24C5049f_vs_27_3_24C5058a) |
| `iPad16,6` | 27.3 | `24C5058a` | **27.3.24C65** | **`iPad16,6`** | [Markdown](iPadOS/iPad16_6/27_3_24C5058a_vs_27_3_24C65_iPad16,6/README.md) / [Directory](iPadOS/iPad16_6/27_3_24C5058a_vs_27_3_24C65_iPad16,6) |

## macOS

*Apple Silicon Mac Universal IPSWs*

### Active Baselines

| Device | Major | Version | Build | Released |
| :--- | :---: | :--- | :---: | :--- |
| `Mac17,6` | `27.x` | **27.2.26B5086k** | `Mac18,5` | 2026-11-30 |
| `Mac17,6` | `26.x` | **26.7.1** | `25G313` | — |
| `Mac17,6` | `15.x` | **15.5** | `24F5042g` | — |

### Diff History

| Device | From Version | From Build | To Version | To Build | Report |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Legacy` | 27.0 | `26A5421a` | **27.0** | **`26A5425a`** | [Markdown](macOS/27_0_26A5421a_vs_27_0_26A5425a/README.md) / [Directory](macOS/27_0_26A5421a_vs_27_0_26A5425a) |
| `Legacy` | 27.0 | `26A5388g` | **27.0** | **`26A5421a`** | [Markdown](macOS/27_0_26A5388g_vs_27_0_26A5421a/README.md) / [Directory](macOS/27_0_26A5388g_vs_27_0_26A5421a) |
| `Legacy` | 27.0 | `26A5378n` | **27.0** | **`26A5388g`** | [Markdown](macOS/27_0_26A5378n_vs_27_0_26A5388g/README.md) / [Directory](macOS/27_0_26A5378n_vs_27_0_26A5388g) |
| `Legacy` | 27.0 | `26A5378j` | **27.0** | **`26A5378n`** | [Markdown](macOS/27_0_26A5378j_vs_27_0_26A5378n/README.md) / [Directory](macOS/27_0_26A5378j_vs_27_0_26A5378n) |
| `Legacy` | 27.0 | `26A5368g` | **27.0** | **`26A5378j`** | [Markdown](macOS/27_0_26A5368g_vs_27_0_26A5378j/README.md) / [Directory](macOS/27_0_26A5368g_vs_27_0_26A5378j) |
| `Legacy` | 27.0 | `26A5353q` | **27.0** | **`26A5368g`** | [Markdown](macOS/27_0_26A5353q_vs_27_0_26A5368g/README.md) / [Directory](macOS/27_0_26A5353q_vs_27_0_26A5368g) |
| `Legacy` | 26.7.1 | `25G309` | **26.7.1** | **`25G313`** | [Markdown](macOS/26_7_1_25G309_vs_26_7_1_25G313/README.md) / [Directory](macOS/26_7_1_25G309_vs_26_7_1_25G313) |
| `Legacy` | 26.7 | `25G229` | **26.7.1** | **`25G309`** | [Markdown](macOS/26_7_25G229_vs_26_7_1_25G309/README.md) / [Directory](macOS/26_7_25G229_vs_26_7_1_25G309) |
| `Legacy` | 26.7 | `25G229` | **26.7.1** | **`25G241`** | [Markdown](macOS/26_7_25G229_vs_26_7_1_25G241/README.md) / [Directory](macOS/26_7_25G229_vs_26_7_1_25G241) |
| `Legacy` | 26.7 | `25G224` | **26.7** | **`25G227`** | [Markdown](macOS/26_7_25G224_vs_26_7_25G227/README.md) / [Directory](macOS/26_7_25G224_vs_26_7_25G227) |
| `Legacy` | 26.7 | `25G220` | **26.7** | **`25G224`** | [Markdown](macOS/26_7_25G220_vs_26_7_25G224/README.md) / [Directory](macOS/26_7_25G220_vs_26_7_25G224) |
| `Legacy` | 26.6.2 | `25G83` | **26.7** | **`25G220`** | [Markdown](macOS/26_6_2_25G83_vs_26_7_25G220/README.md) / [Directory](macOS/26_6_2_25G83_vs_26_7_25G220) |
| `Legacy` | 26.6.2 | `25G82` | **26.6.2** | **`25G83`** | [Markdown](macOS/26_6_2_25G82_vs_26_6_2_25G83/README.md) / [Directory](macOS/26_6_2_25G82_vs_26_6_2_25G83) |
| `Legacy` | 26.6.1 | `25G76` | **26.6.2** | **`25G82`** | [Markdown](macOS/26_6_1_25G76_vs_26_6_2_25G82/README.md) / [Directory](macOS/26_6_1_25G76_vs_26_6_2_25G82) |
| `Legacy` | 26.6 | `25G72` | **26.6.1** | **`25G76`** | [Markdown](macOS/26_6_25G72_vs_26_6_1_25G76/README.md) / [Directory](macOS/26_6_25G72_vs_26_6_1_25G76) |

<details><summary>Archive (10 older macOS diffs)</summary>

| Device | From Version | From Build | To Version | To Build | Report |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Legacy` | 26.6 | `25G70` | **26.6** | **`25G72`** | [Markdown](macOS/26_6_25G70_vs_26_6_25G72/README.md) / [Directory](macOS/26_6_25G70_vs_26_6_25G72) |
| `Legacy` | 26.6 | `25G5043d` | **26.6** | **`25G5052e`** | [Markdown](macOS/26_6_25G5043d_vs_26_6_25G5052e/README.md) / [Directory](macOS/26_6_25G5043d_vs_26_6_25G5052e) |
| `Legacy` | 26.6 | `25G5028f` | **26.6** | **`25G5043d`** | [Markdown](macOS/26_6_25G5028f_vs_26_6_25G5043d/README.md) / [Directory](macOS/26_6_25G5028f_vs_26_6_25G5043d) |
| `Legacy` | 26.5 | `25F71` | **26.5.1** | **`25F80`** | [Markdown](macOS/26_5_25F71__vs_26_5_1_25F80/README.md) / [Directory](macOS/26_5_25F71__vs_26_5_1_25F80) |
| `Legacy` | 26.4 | `25E246` | **26.4.1** | **`25E253`** | [Markdown](macOS/26_4_25E246_vs_26_4_1_25E253/README.md) / [Directory](macOS/26_4_25E246_vs_26_4_1_25E253) |
| `Legacy` | 26.3 | `25D5087f` | **26.3** | **`25D5101c`** | [Markdown](macOS/26_3_25D5087f__vs_26_3_25D5101c/README.md) / [Directory](macOS/26_3_25D5087f__vs_26_3_25D5101c) |
| `Legacy` | 15.4 | `24E248` | **15.5** | **`24F5042g`** | [Markdown](macOS/15_4_24E248__vs_15_5_24F5042g/README.md) / [Directory](macOS/15_4_24E248__vs_15_5_24F5042g) |
| `Legacy` | 15.3.2 | `24D81` | **15.4** | **`24E248`** | [Markdown](macOS/15_3_2_24D81__vs_15_4_24E248/README.md) / [Directory](macOS/15_3_2_24D81__vs_15_4_24E248) |
| `Legacy` | 15.0 | `24A5279h` | **15.0** | **`24A5289g`** | [Report](macOS/15_0_24A5279h__vs_15_0_24A5289g) / [Directory](macOS/15_0_24A5279h__vs_15_0_24A5289g) |
| `Legacy` | 27.0 | `26A428` | **27.2.26B5086k** | **`Mac18,5`** | [Markdown](macOS/27_0_26A428_vs_27_2_26B5086k_Mac18,5/README.md) / [Directory](macOS/27_0_26A428_vs_27_2_26B5086k_Mac18,5) |

</details>

## watchOS

*Apple Watch firmware*

### Active Baselines

| Device | Major | Version | Build | Released |
| :--- | :---: | :--- | :---: | :--- |
| `Watch7,11` | `27.x` | **27.2.1** | `24S132` | 2026-11-09 |

### Diff History

| Device | From Version | From Build | To Version | To Build | Report |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Watch7,11` | 27.2 | `24S118` | **27.2.1** | **`24S132`** | [Markdown](watchOS/Watch7_11/27_2_24S118_vs_27_2_1_24S132/README.md) / [Directory](watchOS/Watch7_11/27_2_24S118_vs_27_2_1_24S132) |

## tvOS

*Apple TV firmware*

### Active Baselines

| Device | Major | Version | Build | Released |
| :--- | :---: | :--- | :---: | :--- |
| `AppleTV5,3` | `26.x` | **26.6.1.23L781** | `AppleTV5,3` | — |

### Diff History

| Device | From Version | From Build | To Version | To Build | Report |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `AppleTV5,3` | 26.6 | `23L773` | **26.6.1.23L781** | **`AppleTV5,3`** | [Markdown](tvOS/AppleTV5_3/26_6_23L773_vs_26_6_1_23L781_AppleTV5,3/README.md) / [Directory](tvOS/AppleTV5_3/26_6_23L773_vs_26_6_1_23L781_AppleTV5,3) |

## visionOS

*Apple Vision Pro firmware*

### Active Baselines

| Device | Major | Version | Build | Released |
| :--- | :---: | :--- | :---: | :--- |
| `RealityDevice14,1` | `27.x` | **27.3 beta 3** | `24N5307a` | 2026-11-30 |

### Diff History

| Device | From Version | From Build | To Version | To Build | Report |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `RealityDevice14,1` | 27.3 beta 2 | `24N5298d` | **27.3 beta 3** | **`24N5307a`** | [Markdown](visionOS/RealityDevice14_1/27_3_24N5298d_vs_27_3_24N5307a/README.md) / [Directory](visionOS/RealityDevice14_1/27_3_24N5298d_vs_27_3_24N5307a) |
| `RealityDevice14,1` | 27.3 | `24N5307a` | **27.3.24N310** | **`RealityDevice14,1`** | [Markdown](visionOS/RealityDevice14_1/27_3_24N5307a_vs_27_3_24N310_RealityDevice14,1/README.md) / [Directory](visionOS/RealityDevice14_1/27_3_24N5307a_vs_27_3_24N310_RealityDevice14,1) |

## audioOS

*HomePod and HomePod mini firmware*

### Active Baselines

| Device | Major | Version | Build | Released |
| :--- | :---: | :--- | :---: | :--- |
| `AudioAccessory6,1` | `26.x` | **26.6** | `23L773` | 2026-07-27 |

### Diff History

| Device | Status | Notes |
| :--- | :--- | :--- |
| `AudioAccessory6,1` | Baseline Tracked | Next build release will automatically generate a diff |

## bridgeOS

*T2 Security Chip firmware*

### Active Baselines

| Device | Major | Version | Build | Released |
| :--- | :---: | :--- | :---: | :--- |
| `iBridge2,1` | `11.x` | **11.0** | `24P6005` | 2026-09-14 |

### Diff History

| Device | Status | Notes |
| :--- | :--- | :--- |
| `iBridge2,1` | Baseline Tracked | Next build release will automatically generate a diff |

## HomeView

*Apple Home Hub / HomeAccessory firmware*

### Active Baselines

| Device | Major | Version | Build | Released |
| :--- | :---: | :--- | :---: | :--- |
| `HomeAccessory17,1` | `27.x` | **27.2.2** | `24V560` | 2026-12-02 |

### Diff History

| Device | From Version | From Build | To Version | To Build | Report |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `HomeAccessory17,1` | 27.2.1 | `24V553` | **27.2.2** | **`24V560`** | [Markdown](HomeView/HomeAccessory17_1/27_2_1_24V553_vs_27_2_2_24V560/README.md) / [Directory](HomeView/HomeAccessory17_1/27_2_1_24V553_vs_27_2_2_24V560) |
