## networkserviceproxy

> `/usr/libexec/networkserviceproxy`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__gcc_except_tab`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__data`

```diff

 990.60.12.0.1
-  __TEXT.__text: 0xd0cf0
+  __TEXT.__text: 0xd0d48
   __TEXT.__auth_stubs: 0x1910
   __TEXT.__objc_stubs: 0xd500
   __TEXT.__objc_methlist: 0x50e4
   __TEXT.__const: 0x2f0
   __TEXT.__dlopen_cstrs: 0x64
   __TEXT.__gcc_except_tab: 0x39e8
-  __TEXT.__oslogstring: 0x12664
-  __TEXT.__cstring: 0xe65a
+  __TEXT.__oslogstring: 0x126a3
+  __TEXT.__cstring: 0xe665
   __TEXT.__objc_methname: 0x10a0a
   __TEXT.__objc_classname: 0xc2e
   __TEXT.__objc_methtype: 0x2bcb
   __TEXT.__unwind_info: 0x1a98
   __DATA_CONST.__const: 0x29d0
-  __DATA_CONST.__cfstring: 0x8e40
+  __DATA_CONST.__cfstring: 0x8e60
   __DATA_CONST.__objc_classlist: 0x2d8
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0xf0

   - /usr/lib/libobjc.A.dylib
   Functions: 2315
   Symbols:   653
-  CStrings:  6461
+  CStrings:  6463
 
Functions:
~ sub_10000fd84 : 3104 -> 3184
~ sub_100047f20 -> sub_100047f70 : 584 -> 592
CStrings:
+ "Ignoring proxy match dictionary, not applicable for internal"
+ "Ignoring proxy match dictionary, not applicable for public"
+ "Internal"
+ "Public"
- "Ignoring proxy match dictionary, not applicable for seed"
- "Seed"
```
