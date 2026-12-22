## fsck_exfat

> `/System/Library/Filesystems/exfat.fs/fsck_exfat`

### Sections with Same Size but Changed Content

- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-561.0.3.0.0
-  __TEXT.__text: 0xcf14
+561.60.3.0.0
+  __TEXT.__text: 0xcfd8
   __TEXT.__auth_stubs: 0x610
   __TEXT.__const: 0x280
-  __TEXT.__cstring: 0x35af
+  __TEXT.__cstring: 0x35da
   __TEXT.__oslogstring: 0x18
   __TEXT.__unwind_info: 0x238
   __DATA_CONST.__const: 0x3e8

   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/PrivateFrameworks/CoreAnalytics.framework/CoreAnalytics
   - /usr/lib/libSystem.B.dylib
-  UUID: 58D394EE-0257-34EB-A2DC-C094569129CB
+  UUID: DA7B4C8E-6BE5-360D-9354-C277439DBBAE
   Functions: 193
   Symbols:   115
-  CStrings:  375
+  CStrings:  376
 
Functions:
~ sub_100007204 : 1816 -> 1892
~ sub_100007cdc -> sub_100007d28 : 740 -> 860
CStrings:
+ "FAT (%u sectors) too small for %u clusters"
```
