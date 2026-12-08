## nearbyd

> `/usr/libexec/nearbyd`

### Sections with Same Size but Changed Content

- `__TEXT.__gcc_except_tab`
- `__TEXT.__const`
- `__TEXT.__swift5_typeref`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

   __TEXT.__auth_stubs: 0x3290
   __TEXT.__objc_stubs: 0x16a00
   __TEXT.__init_offsets: 0x700
-  __TEXT.__objc_methlist: 0xf8bc
+  __TEXT.__objc_methlist: 0xf8cc
   __TEXT.__gcc_except_tab: 0x54428
   __TEXT.__const: 0x3f1db0
   __TEXT.__cstring: 0x3811a
-  __TEXT.__objc_methname: 0x23f05
+  __TEXT.__objc_methname: 0x23f45
   __TEXT.__oslogstring: 0x6334d
   __TEXT.__objc_classname: 0x2206
-  __TEXT.__objc_methtype: 0x2338b
+  __TEXT.__objc_methtype: 0x233db
   __TEXT.__ustring: 0x60
   __TEXT.__swift5_typeref: 0xb82
   __TEXT.__swift5_capture: 0xab4

   __DATA_CONST.__auth_got: 0x1960
   __DATA_CONST.__got: 0xc78
   __DATA_CONST.__auth_ptr: 0x340
-  __DATA.__objc_const: 0x1bc98
-  __DATA.__objc_selrefs: 0x6e40
+  __DATA.__objc_const: 0x1bca0
+  __DATA.__objc_selrefs: 0x6e48
   __DATA.__objc_ivar: 0x1a0c
   __DATA.__objc_data: 0x5380
   __DATA.__data: 0x44ac

   - /usr/lib/swift/libswiftsimd.dylib
   Functions: 24186
   Symbols:   1293
-  CStrings:  19559
+  CStrings:  19562
 
CStrings:
+ "findMyAccessoryManager:didDisableDevice:withReasons:faults:"
+ "v44@0:8@\"CLFindMyAccessoryManager\"16@\"NSUUID\"24Q32I40"
+ "v44@0:8@16@24Q32I40"
```
