## demod

> `/usr/libexec/demod`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__swift5_typeref`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__got`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

   __TEXT.__text: 0xf9790
   __TEXT.__auth_stubs: 0x21c0
   __TEXT.__objc_stubs: 0x1bda0
-  __TEXT.__objc_methlist: 0xd8f4
+  __TEXT.__objc_methlist: 0xd8fc
   __TEXT.__const: 0x31c
   __TEXT.__gcc_except_tab: 0x48dc
   __TEXT.__cstring: 0x1125a
   __TEXT.__oslogstring: 0x1ca0c
   __TEXT.__objc_classname: 0x1797
   __TEXT.__objc_methtype: 0x3b1a
-  __TEXT.__objc_methname: 0x219f4
+  __TEXT.__objc_methname: 0x21a29
   __TEXT.__swift5_typeref: 0x6a
   __TEXT.__swift5_capture: 0x70
   __TEXT.__constg_swiftt: 0x64

   __DATA_CONST.__auth_got: 0x10f0
   __DATA_CONST.__got: 0xed8
   __DATA_CONST.__auth_ptr: 0x60
-  __DATA.__objc_const: 0x197e8
-  __DATA.__objc_selrefs: 0x83a8
+  __DATA.__objc_const: 0x197f0
+  __DATA.__objc_selrefs: 0x83b0
   __DATA.__objc_ivar: 0xb8c
   __DATA.__objc_data: 0x4760
   __DATA.__data: 0x2760

   - /usr/lib/swift/libswiftsimd.dylib
   Functions: 6064
   Symbols:   1020
-  CStrings:  11043
+  CStrings:  11044
 
CStrings:
+ "homeDidSetHasOwnerAcknowledgedHomePodSiriOnboarding:"
```
