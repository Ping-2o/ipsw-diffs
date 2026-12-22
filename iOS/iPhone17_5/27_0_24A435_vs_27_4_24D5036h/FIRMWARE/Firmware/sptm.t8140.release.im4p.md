## sptm.t8140.release.im4p

> `Firmware/sptm.t8140.release.im4p`

### Sections with Same Size but Changed Content

- `__TEXT.__chain_starts`
- `__DATA.__auth_ptr`

```diff

-820.0.22.0.0
-  __TEXT.__cstring: 0x1571d
+820.80.2.0.0
+  __TEXT.__cstring: 0x15cda
   __TEXT.__const: 0xa74
   __TEXT.__binname: 0x40
   __TEXT.__chain_starts: 0x14
-  __DATA_CONST.__const: 0x7bf0
-  __LATE_CONST.__late_const: 0x70870
-  __TEXT_EXEC.__text: 0x5fa2c
+  __DATA_CONST.__const: 0x7c00
+  __LATE_CONST.__late_const: 0x70880
+  __TEXT_EXEC.__text: 0x611f4
   __TEXT_EXEC.__exc: 0x2000
   __LAST.__pinst: 0xc
   __DATA.__data: 0xf

   __DATA.__bss: 0x60a8
   __DATA.__common: 0x8a88
   __BOOTDATA.__data: 0x18000
-  UUID: 0EF461B7-7A09-3E76-8B64-4ADD0487AC24
-  Functions: 398
+  UUID: FEA89F82-1318-3124-8F51-4A22EC794FE5
+  Functions: 403
   Symbols:   1
-  CStrings:  2527
+  CStrings:  2560
 
CStrings:
+ "%s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d) iommu_read_refcnt(%u)\n"
+ "%s(%s:%d) - papt_start(%#llx), num_mappings(%u), flags(%#x)\n"
+ "%s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %p"
+ "%s: (range %s): no primary range found for requested alias at phys %p, size %u"
+ "%s: (range %s): reserved VA range must not have a physical address"
+ "%s: Failed to verify TLBI"
+ "%s: The GMMU TLBI verification register should be 8B-aligned"
+ "%s: UAT Dekker gate acquisition timed out after %llu ns (spun for %llu cycles)"
+ "%s: UAT Dekker lock acquisition timed out after %llu ns (spun for %llu cycles)"
+ "%s: dart %p (%s:%u): Inconsistent unganged clock protection configuration"
+ "%s: dart %p (%s:%u): relaxed_rw_protections and allow_pte_remap are not supported together"
+ "%s: gmmu-tlbi-verification-bit (%llu) is unset or out of range [0, 63]"
+ "%s: unexpected size %u for property '%s'"
+ "%s: verify-gmmu-tlbis-at-sync is enabled but gmmu-tlbi-verification-reg is not set"
+ "(&dart_gapf_ungang_map[state->gapf_ungang_map_index].lock)"
+ "/chosen/manifest-properties"
+ "0x4B1D000000000003ULL"
+ "SPTM-820.80.2|2026-12-02:01:28:33.817342|"
+ "SPTM_FUNCTIONID_REMAP_REGION_RNX"
+ "VIOLATION_NVME_ILLEGAL_HIBERNATION_QUEUE_LATCH"
+ "VIOLATION_T8110_DART_UNGANG_GAPF_RACE"
+ "enforce_no_hib_latch"
+ "gmmu-tlbi-verification-bit"
+ "gmmu-tlbi-verification-reg"
+ "hib_header_copy->handoffPageCount < HIB_HANDOFF_PAGECOUNT_LIMIT"
+ "internal-use-only-unit"
+ "iuos"
+ "sptm_allow_vm_isa_internal_guests"
+ "sptm_is_iuou_or_iuos_device"
+ "sptm_prepare_region_for_remapping"
+ "sptm_remap_region_rnx"
+ "sptm_t8110dart_skip_disable_clock_protection_write"
+ "target_papt.num_mappings"
+ "target_papt.start"
+ "uat_dekker_gate_lock"
+ "uat_dekkerlock_lock"
+ "uat_sync_outer_tlb_sapt_flush"
+ "verify-gmmu-tlbis-at-sync"
- "%s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d)\n"
- "%s: dart %p (%s:%u): SID %u leaf page table flags present in level %hhu page table entry %#zx: 0x%016llx"
- "0x4B1D000000000002ULL"
- "SPTM-820.0.22|2026-08-08:13:24:32.076410|"
- "wrprot"
```
