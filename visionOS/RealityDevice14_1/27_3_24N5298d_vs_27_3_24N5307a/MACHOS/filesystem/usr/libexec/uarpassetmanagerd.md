## uarpassetmanagerd

> `/usr/libexec/uarpassetmanagerd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__gcc_except_tab`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__data`

```diff

-1587.60.14.0.0
-  __TEXT.__text: 0x2f8a0
+1587.67.2.0.0
+  __TEXT.__text: 0x2f878
   __TEXT.__auth_stubs: 0x4f0
   __TEXT.__objc_stubs: 0x2960
   __TEXT.__objc_methlist: 0x14fc

   __TEXT.__objc_classname: 0x341
   __TEXT.__objc_methtype: 0x897
   __TEXT.__gcc_except_tab: 0x11c
-  __TEXT.__unwind_info: 0x408
+  __TEXT.__unwind_info: 0x410
   __DATA_CONST.__const: 0x2d78
   __DATA_CONST.__cfstring: 0x3080
   __DATA_CONST.__objc_classlist: 0x98

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 526
-  Symbols:   1742
+  Functions: 527
+  Symbols:   1743
   CStrings:  1266
 
Symbols:
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/AppleAccessoryManager/install/TempContent/Objects/AppleAccessoryManager.build/uarpassetmanagerd.build/Objects-normal/arm64e/UARPAssetManagerServiceInstance-aae3c511433a90eb18b42ede2b108a7b.o
+ _clearSeedEnablementForCustomerBuilds
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/AppleAccessoryManager/install/TempContent/Objects/AppleAccessoryManager.build/uarpassetmanagerd.build/Objects-normal/arm64e/UARPAssetManagerServiceInstance-fd1b85d5dc29cf4243afc3ac534e4b0e.o
Functions:
~ -[AUDeveloperSettingsDatabase isSeedParticipationEnabled:] : 352 -> 304
+ _clearSeedEnablementForCustomerBuilds
~ -[UARPAssetManagerController initWithIdleTimeout:] : 1164 -> 1168
```
