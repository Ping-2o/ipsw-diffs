## checkpointd

> `/usr/libexec/checkpointd`

### Sections with Same Size but Changed Content

- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_selrefs`
- `__DATA.__data`

```diff

 40.0.0.0.0
-  __TEXT.__text: 0x54568
+  __TEXT.__text: 0x54538
   __TEXT.__auth_stubs: 0x320
   __TEXT.__objc_stubs: 0x320
   __TEXT.__cstring: 0x644

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 94DA53FA-25EA-3EDE-AE33-8FAF77F89562
+  UUID: 5BDC7FC4-A117-3A2D-BAB5-DB24F6396B80
   Functions: 126
   Symbols:   86
   CStrings:  110
Functions:
~ sub_100000bdc : 4908 -> 4860
```
