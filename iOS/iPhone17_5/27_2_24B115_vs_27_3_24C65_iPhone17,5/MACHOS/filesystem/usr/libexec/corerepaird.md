## corerepaird

> `/usr/libexec/corerepaird`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-1307.40.66.0.0
+1307.60.23.0.0
   __TEXT.__text: 0x91b4
   __TEXT.__auth_stubs: 0x350
   __TEXT.__objc_stubs: 0x1240
-  __TEXT.__objc_methlist: 0xb1c
+  __TEXT.__objc_methlist: 0xb24
   __TEXT.__const: 0x78
-  __TEXT.__objc_methname: 0x14ff
+  __TEXT.__objc_methname: 0x1517
   __TEXT.__cstring: 0xb2e
   __TEXT.__oslogstring: 0x537
   __TEXT.__objc_classname: 0x232

   __DATA_CONST.__objc_doubleobj: 0x20
   __DATA_CONST.__auth_got: 0x1b8
   __DATA_CONST.__got: 0x128
-  __DATA.__objc_const: 0x1910
-  __DATA.__objc_selrefs: 0x630
+  __DATA.__objc_const: 0x1918
+  __DATA.__objc_selrefs: 0x638
   __DATA.__objc_ivar: 0x74
   __DATA.__objc_data: 0x8c0
   __DATA.__data: 0x388

   - /usr/lib/updaters/libSavageUpdater_iOS.dylib
   Functions: 180
   Symbols:   102
-  CStrings:  519
+  CStrings:  520
 
CStrings:
+ "issueMFiCert:withReply:"
```
