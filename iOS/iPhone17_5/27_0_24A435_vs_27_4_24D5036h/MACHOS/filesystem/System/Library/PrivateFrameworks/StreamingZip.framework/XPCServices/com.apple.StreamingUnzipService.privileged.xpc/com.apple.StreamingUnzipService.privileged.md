## com.apple.StreamingUnzipService.privileged

> `/System/Library/PrivateFrameworks/StreamingZip.framework/XPCServices/com.apple.StreamingUnzipService.privileged.xpc/com.apple.StreamingUnzipService.privileged`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__data`

```diff

-257.0.0.0.0
-  __TEXT.__text: 0x157a0
+262.0.0.0.0
+  __TEXT.__text: 0x1578c
   __TEXT.__auth_stubs: 0xae0
   __TEXT.__objc_stubs: 0x2260
   __TEXT.__objc_methlist: 0xeec
   __TEXT.__const: 0x190
   __TEXT.__gcc_except_tab: 0x3c
-  __TEXT.__cstring: 0x3005
-  __TEXT.__oslogstring: 0x37fe
   __TEXT.__objc_classname: 0x1f1
+  __TEXT.__cstring: 0x2ffc
+  __TEXT.__oslogstring: 0x37fe
   __TEXT.__objc_methname: 0x2e96
   __TEXT.__objc_methtype: 0xcb3
   __TEXT.__unwind_info: 0x2c8

   __DATA.__bss: 0x98
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
+  - /System/Library/Frameworks/Security.framework/Security
   - /System/Library/PrivateFrameworks/StreamingZip.framework/StreamingZip
   - /usr/lib/libAppleArchive.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  UUID: 44EF0AF3-3322-3D4F-81F7-865A9E18386C
+  UUID: A222A1AD-9F19-3C3C-9D0F-8FA3C847C8C0
   Functions: 306
   Symbols:   220
   CStrings:  1228
Functions:
~ sub_100000f80 -> sub_100000fd8 : 1052 -> 1032
CStrings:
+ "03:18:25"
+ "Dec  2 2026"
+ "Unknown Process Name"
- "15:25:33"
- "Aug  8 2026"
- "Unknown Process Name (pid %d)"
```
