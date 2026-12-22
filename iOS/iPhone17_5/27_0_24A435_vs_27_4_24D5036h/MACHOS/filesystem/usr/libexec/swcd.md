## swcd

> `/usr/libexec/swcd`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__got`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-1036.2.0.0.0
-  __TEXT.__text: 0x1d6c8
+1040.2.0.0.0
+  __TEXT.__text: 0x1dc08
   __TEXT.__auth_stubs: 0xa00
-  __TEXT.__objc_stubs: 0x3300
-  __TEXT.__objc_methlist: 0x1044
-  __TEXT.__gcc_except_tab: 0x3bd4
-  __TEXT.__cstring: 0x1c1f
+  __TEXT.__objc_stubs: 0x3360
+  __TEXT.__objc_methlist: 0x106c
+  __TEXT.__gcc_except_tab: 0x3c88
+  __TEXT.__cstring: 0x1c3d
   __TEXT.__const: 0xe0
-  __TEXT.__objc_methname: 0x3cc8
-  __TEXT.__oslogstring: 0x1948
+  __TEXT.__objc_methname: 0x3d99
+  __TEXT.__oslogstring: 0x1994
   __TEXT.__objc_classname: 0x1b4
-  __TEXT.__objc_methtype: 0x11e7
-  __TEXT.__unwind_info: 0xba0
-  __DATA_CONST.__const: 0xae0
+  __TEXT.__objc_methtype: 0x11f6
+  __TEXT.__unwind_info: 0xbe0
+  __DATA_CONST.__const: 0xb30
   __DATA_CONST.__cfstring: 0x13e0
   __DATA_CONST.__objc_classlist: 0x58
   __DATA_CONST.__objc_catlist: 0x8

   __DATA_CONST.__auth_got: 0x510
   __DATA_CONST.__got: 0x278
   __DATA.__objc_const: 0x1528
-  __DATA.__objc_selrefs: 0xf08
+  __DATA.__objc_selrefs: 0xf28
   __DATA.__objc_ivar: 0xdc
   __DATA.__objc_data: 0x370
   __DATA.__data: 0x3c0

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: F00DC6C2-C67C-3E22-9B2B-F300AB578EEC
-  Functions: 374
+  UUID: B083840E-968A-38B5-9D74-016C03DDDC09
+  Functions: 381
   Symbols:   249
-  CStrings:  1109
+  CStrings:  1116
 
CStrings:
+ "@32@0:8@16@?24"
+ "Ignoring associated domains for bundle record %@ because they are malformed"
+ "_entriesForApplicationIdentifier:fromJSONEnumeration:"
+ "_entriesFromAdditionalServiceDetailsForApplicationIdentifier:"
+ "_enumerateAdditionalServiceDetailsJSONFilesForApplicationIdentifier:block:"
+ "associatedDomains"
+ "v16@?0@?<v@?@\"_SWCDomain\"@C>8"
```
