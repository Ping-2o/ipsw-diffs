## bootpd

> `/usr/libexec/bootpd`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-557.0.0.0.0
+557.80.2.0.0
   __TEXT.__text: 0x1128c
   __TEXT.__auth_stubs: 0x970
-  __TEXT.__const: 0xe8
+  __TEXT.__const: 0xf8
   __TEXT.__cstring: 0x1f14
   __TEXT.__oslogstring: 0x11c4
   __TEXT.__unwind_info: 0x2f8

   - /System/Library/Frameworks/SystemConfiguration.framework/SystemConfiguration
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libresolv.9.dylib
-  UUID: 1BF934E4-AB27-3718-8645-77C6D1942CD9
+  UUID: E3BFA313-B288-30AF-83EB-E0C8D694918D
   Functions: 213
   Symbols:   199
   CStrings:  652
```
