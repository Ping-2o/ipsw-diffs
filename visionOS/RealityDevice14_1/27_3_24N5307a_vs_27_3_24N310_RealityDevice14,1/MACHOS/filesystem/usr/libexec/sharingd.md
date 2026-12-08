## sharingd

> `/usr/libexec/sharingd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__gcc_except_tab`
- `__TEXT.__swift5_typeref`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_cont`
- `__TEXT.__swift_as_ret`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

 2131.30.65.0.0
-  __TEXT.__text: 0x6185b0
-  __TEXT.__auth_stubs: 0xa8a0
+  __TEXT.__text: 0x619134
+  __TEXT.__auth_stubs: 0xa890
   __TEXT.__objc_stubs: 0x374a0
   __TEXT.__objc_methlist: 0x1e2cc
-  __TEXT.__cstring: 0x3d931
+  __TEXT.__cstring: 0x3d951
   __TEXT.__objc_methname: 0x4dd85
   __TEXT.__objc_classname: 0x5837
   __TEXT.__objc_methtype: 0xb373
   __TEXT.__const: 0x13f78
   __TEXT.__gcc_except_tab: 0x6934
-  __TEXT.__oslogstring: 0x3a258
+  __TEXT.__oslogstring: 0x3a318
   __TEXT.__ustring: 0x94
   __TEXT.__dlopen_cstrs: 0x372
   __TEXT.__swift5_typeref: 0x77fc

   __DATA_CONST.__objc_dictobj: 0x1720
   __DATA_CONST.__objc_arrayobj: 0x720
   __DATA_CONST.__objc_doubleobj: 0x20
-  __DATA_CONST.__auth_got: 0x5460
+  __DATA_CONST.__auth_got: 0x5458
   __DATA_CONST.__got: 0x37b8
   __DATA_CONST.__auth_ptr: 0x3ea0
   __DATA.__objc_const: 0x375f8

   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
   - /usr/lib/xr/libRuntimeSupport.dylib
-  Functions: 25229
-  Symbols:   4786
-  CStrings:  27033
+  Functions: 25230
+  Symbols:   4785
+  CStrings:  27037
 
Symbols:
- _$s10Foundation4DataV15withUnsafeBytesyxxSPyq_GKXEKr0_lF
CStrings:
+ "', params='ftsType:anyToken')"
+ "Rejecting AirDrop stream header with negative declared length %ld"
+ "Rejecting truncated AirDrop stream header (%ld bytes)"
+ "SDAirDropCompressor: rejecting bogus chunk size %ld"
+ "qselect(NIL,and(pvp(PS1,CS97),pvp(nm_unknownHandle,'"
+ "text(NIL,PS33, '"
- ", params='ftsType:anyToken')"
- "qselect(NIL,and(pvp(PS1,CS97),pvp(nm_unknownHandle,"
```
