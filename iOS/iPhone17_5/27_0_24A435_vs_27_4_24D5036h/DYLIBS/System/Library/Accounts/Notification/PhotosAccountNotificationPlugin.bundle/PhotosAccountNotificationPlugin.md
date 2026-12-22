## PhotosAccountNotificationPlugin

> `/System/Library/Accounts/Notification/PhotosAccountNotificationPlugin.bundle/PhotosAccountNotificationPlugin`

```diff

-912.0.235.0.0
-  __TEXT.__text: 0x1f28
+930.0.120.0.0
+  __TEXT.__text: 0x209c
   __TEXT.__objc_methlist: 0x22c
-  __TEXT.__const: 0x48
+  __TEXT.__const: 0x50
   __TEXT.__gcc_except_tab: 0xc0
   __TEXT.__cstring: 0xe9
-  __TEXT.__oslogstring: 0x769
+  __TEXT.__oslogstring: 0x7b9
   __TEXT.__unwind_info: 0xa8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_classlist: 0x8
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x248
+  __DATA_CONST.__objc_selrefs: 0x250
   __DATA_CONST.__objc_superrefs: 0x8
   __DATA_CONST.__got: 0x0
   __AUTH_CONST.__cfstring: 0x160

   - /System/Library/PrivateFrameworks/PhotoLibraryServicesCore.framework/PhotoLibraryServicesCore
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 027EF985-8B95-371B-A96D-6588C041B7BD
+  UUID: 8ECAF181-B05F-362C-BFB3-BA9332C086A9
   Functions: 17
-  Symbols:   77
+  Symbols:   79
   CStrings:  51
 
Symbols:
+ _PLCurrentLibraryLogTag
+ _PLPlatformVisualIntelligenceSyncSupported
Functions:
~ sub_242f29014 -> sub_24d231014 : 412 -> 456
~ sub_242f291b0 -> sub_24d2311dc : 24 -> 28
~ sub_242f291c8 -> sub_24d2311f8 : 24 -> 28
~ sub_242f29ba0 -> sub_24d231bd4 : 316 -> 328
~ sub_242f29f98 -> sub_24d231fd8 : 2500 -> 2680
~ sub_242f2a95c -> sub_24d232a50 : 668 -> 764
~ sub_242f2abf8 -> sub_24d232d4c : 444 -> 476
CStrings:
+ "%{public}sSetting feature dataclasses state to, enabled: %{public}@, disabled: %{public}@ on library bundle: %@"
+ "%{public}sUnable to %@ My Photo Stream due to missing library bundle"
+ "%{public}sUnable to %@ My Photo Stream for unsupported platform"
+ "%{public}sUnable to %@ iCPL in library bundle %@ for unsupported platform"
+ "%{public}sUnable to %@ shared albums for unsupported platform"
+ "%{public}sUnable to auto-enable iCloud Photos for account %@: %@"
+ "%{public}sUnable to find default %s library: %@"
+ "%{public}sUnable to set feature dataclasses state due to missing library bundle, enabled: %{public}@, disabled: %{public}@"
- "Setting feature dataclasses state to, enabled: %{public}@, disabled: %{public}@ on library bundle: %@"
- "Unable to %@ My Photo Stream due to missing library bundle"
- "Unable to %@ My Photo Stream for unsupported platform"
- "Unable to %@ iCPL in library bundle %@ for unsupported platform"
- "Unable to %@ shared albums for unsupported platform"
- "Unable to auto-enable iCloud Photos for account %@: %@"
- "Unable to find default %s library: %@"
- "Unable to set feature dataclasses state due to missing library bundle, enabled: %{public}@, disabled: %{public}@"
```
