## triald

> `/usr/libexec/triald`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`

```diff

-511.0.0.0.0
+511.2.4.0.0
   __TEXT.__text: 0x49c
   __TEXT.__auth_stubs: 0x1d0
   __TEXT.__objc_stubs: 0xa0
   __TEXT.__objc_methlist: 0x2c
-  __TEXT.__const: 0x40
+  __TEXT.__const: 0x48
   __TEXT.__cstring: 0x131
   __TEXT.__oslogstring: 0x3e
   __TEXT.__objc_methname: 0xb8

   - /System/Library/PrivateFrameworks/TrialServer.framework/TrialServer
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: CF1EC989-FE7C-3BA2-BF34-B12B435CD71E
+  UUID: 7F068A89-E308-39FC-A9B2-EBA076200DFE
   Functions: 5
   Symbols:   39
   CStrings:  20
```
