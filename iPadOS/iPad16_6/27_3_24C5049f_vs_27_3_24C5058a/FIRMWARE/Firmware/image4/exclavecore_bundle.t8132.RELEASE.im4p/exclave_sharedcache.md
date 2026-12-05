## exclave_sharedcache

> `Firmware/image4/exclavecore_bundle.t8132.RELEASE.im4p/exclave_sharedcache`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_protos`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_types`
- `__TEXT.__swift5_types2`
- `__TEXT.__swift5_capture`
- `__TEXT.__swift5_mpenum`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__swift5_entry`
- `__TEXT.__chain_fixups`
- `__DATA.__TIGHTBEAM_VT`
- `__DATA.__TIGHTBEAM`
- `__DATA.__mod_init_func`
- `__DATA.__auth_ptr`
- `__DATA.__shared_cache`
- `__DATA.__got`
- `__PDATA.__auth_ptr`
- `__PDATA.__data`
- `__PDATA.__shared_cache`

```diff

 1777.60.18.0.1
-  __TEXT.__text: 0xec21d4
+  __TEXT.__text: 0xec86e0
   __TEXT.__lcxx_override: 0xe4
-  __TEXT.__cstring: 0xb03a1
-  __TEXT.__const: 0x1b5d64
-  __TEXT.__swift5_typeref: 0x2f934
-  __TEXT.__swift5_reflstr: 0x43af8
+  __TEXT.__cstring: 0xb0491
+  __TEXT.__const: 0x1b5d94
+  __TEXT.__swift5_typeref: 0x2f924
+  __TEXT.__swift5_reflstr: 0x43ae8
   __TEXT.__swift5_assocty: 0xfd30
-  __TEXT.__swift5_fieldmd: 0x684cc
-  __TEXT.__constg_swiftt: 0x6d798
+  __TEXT.__swift5_fieldmd: 0x684c0
+  __TEXT.__constg_swiftt: 0x6d77c
   __TEXT.__swift5_protos: 0x13f4
   __TEXT.__swift5_proto: 0xafd4
   __TEXT.__swift5_types: 0x6d3c
   __TEXT.__swift5_types2: 0xc4
-  __TEXT.__swift5_builtin: 0x2c38
+  __TEXT.__swift5_builtin: 0x2c24
   __TEXT.__swift5_capture: 0x36e8
   __TEXT.__objc_methtype: 0x576
   __TEXT.__swift5_mpenum: 0x103c

   __TEXT.__term_offsets: 0x0
   __TEXT.__thread_starts: 0x0
   __TEXT.__chain_fixups: 0x138
-  __TEXT.__eh_frame: 0x839c0
+  __TEXT.__eh_frame: 0x83a38
   __DATA.__TIGHTBEAM_VT: 0x1350
   __DATA.__TIGHTBEAM: 0x508
-  __DATA.__const: 0xfee68
-  __DATA.__data: 0x590c0
+  __DATA.__const: 0xfee50
+  __DATA.__data: 0x590b8
   __DATA.__mod_init_func: 0x40
   __DATA.__ENDPOINTS: 0x1cb39
   __DATA.__auth_ptr: 0x7a08

   __DATA.__bss: 0x24e90
   __DATA.__common: 0x3381
   __PDATA.__auth_ptr: 0x280
-  __PDATA.__const: 0x6910
+  __PDATA.__const: 0x69a0
   __PDATA.__objc_imageinfo: 0x8
   __PDATA.__mod_init_func: 0x18
   __PDATA.__data: 0x2af0

   __PDATA.__common: 0x2578
   __DATA_CONST.__mod_init_func: 0x0
   __DATA_CONST.__mod_term_func: 0x0
-  Functions: 50981
+  Functions: 50988
   Symbols:   1
   CStrings:  16351
 
CStrings:
+ "@(#)VERSION:ExclaveOS Image4 Framework Version 7.0.0: Tue Nov 17 20:05:48 PST 2026; root:AppleImage4_exclavecore-374~20459/ExclaveImage4/RELEASE_ARM64E"
+ "Build Date: Tue Nov 17 19:45:22 PST 2026"
+ "ExclaveOS Image4 Framework Version 7.0.0: Tue Nov 17 20:05:48 PST 2026; root:AppleImage4_exclavecore-374~20459/ExclaveImage4/RELEASE_ARM64E"
+ "No init endpoint for asid "
+ "Tightbeam array count overflows the array allocation size"
+ "Tue Nov 17 22:01:25 PST 2026"
+ "getOrAllocateComponentResourceCapFromEdge(edge:permissions:)"
+ "init(indirectTag:cap:compBadge:clientNotificationType:)"
- "@(#)VERSION:ExclaveOS Image4 Framework Version 7.0.0: Tue Nov 10 02:06:38 PST 2026; root:AppleImage4_exclavecore-374~20321/ExclaveImage4/RELEASE_ARM64E"
- "Build Date: Tue Nov 10 01:46:21 PST 2026"
- "ExclaveOS Image4 Framework Version 7.0.0: Tue Nov 10 02:06:38 PST 2026; root:AppleImage4_exclavecore-374~20321/ExclaveImage4/RELEASE_ARM64E"
- "Tue Nov 10 02:35:54 PST 2026"
- "getOrAllocateComponentResourceCapFromEdge(edge:)"
- "init(indirectTag:cap:identifier:compBadge:clientNotificationType:)"
- "mtx_lock() failed"
- "mtx_unlock() failed"
```
