## spindump

> `/usr/sbin/spindump`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`

```diff

-448.0.0.0.0
-  __TEXT.__text: 0xb9ef4
+454.5.0.0.0
+  __TEXT.__text: 0xb9edc
   __TEXT.__auth_stubs: 0x13d0
   __TEXT.__objc_stubs: 0x41e0
   __TEXT.__objc_methlist: 0xa04

   - /usr/lib/libsystemstats.dylib
   - /usr/lib/libtailspin.dylib
   - /usr/lib/libz.1.dylib
-  UUID: 56A4F8DD-2E57-3363-8732-718F9D1A056B
+  UUID: 39BCBE92-C9D9-35E8-AA2C-33CA24F9C7D0
   Functions: 1833
   Symbols:   395
   CStrings:  3891
Functions:
~ sub_10002adfc : 6988 -> 6964
```
