## restorecameraispd

> `/usr/libexec/restorecameraispd`

### Sections with Same Size but Changed Content

- `__TEXT.__cstring`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__objc_selrefs`

```diff

-20.111.0.0.0
-  __TEXT.__text: 0x1d928
+20.207.0.0.0
+  __TEXT.__text: 0x1d924
   __TEXT.__auth_stubs: 0xfb0
   __TEXT.__objc_stubs: 0x4a0
   __TEXT.__const: 0x16e0

   __DATA_CONST.__got: 0x148
   __DATA_CONST.__auth_ptr: 0x20
   __DATA.__objc_selrefs: 0x128
-  __DATA.__data: 0x5acc88
+  __DATA.__data: 0x5ace88
   __DATA.__common: 0x7
   __DATA.__bss: 0x60
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libamsupport.dylib
+  - /usr/lib/libbsm.0.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
Functions:
~ sub_100000db0 -> sub_100000de8 : 1792 -> 1788
CStrings:
+ "20.207"
- "20.111"
```
