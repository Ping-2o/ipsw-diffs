## hangreporter

> `/usr/libexec/hangreporter`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

 430.1.0.0.0
-  __TEXT.__text: 0x267b0
+  __TEXT.__text: 0x267e0
   __TEXT.__auth_stubs: 0xf10
-  __TEXT.__objc_stubs: 0x3360
+  __TEXT.__objc_stubs: 0x3380
   __TEXT.__objc_methlist: 0x135c
   __TEXT.__const: 0x2a0
   __TEXT.__cstring: 0x4274
   __TEXT.__oslogstring: 0x4adf
   __TEXT.__objc_classname: 0x183
-  __TEXT.__objc_methname: 0x5b08
+  __TEXT.__objc_methname: 0x5b20
   __TEXT.__objc_methtype: 0x8f8
-  __TEXT.__gcc_except_tab: 0xd1c
+  __TEXT.__gcc_except_tab: 0xd34
   __TEXT.__unwind_info: 0x5e8
   __DATA_CONST.__const: 0x1710
   __DATA_CONST.__cfstring: 0x51a0

   __DATA_CONST.__got: 0x2c8
   __DATA_CONST.__auth_ptr: 0x10
   __DATA.__objc_const: 0x2e58
-  __DATA.__objc_selrefs: 0x1250
+  __DATA.__objc_selrefs: 0x1258
   __DATA.__objc_ivar: 0x2d8
   __DATA.__objc_data: 0x550
   __DATA.__data: 0x758

   - /usr/lib/libz.1.dylib
   Functions: 774
   Symbols:   333
-  CStrings:  2106
+  CStrings:  2107
 
Functions:
~ sub_10001304c : 13472 -> 13520
CStrings:
+ "setDisplayKernelFrames:"
```
