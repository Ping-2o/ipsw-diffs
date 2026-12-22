## AXSoundDetection

> `/System/Library/PrivateFrameworks/AXSoundDetection.framework/AXSoundDetection`

```diff

-539.1.1.0.0
-  __TEXT.__text: 0x7e38
-  __TEXT.__objc_methlist: 0x898
+543.2.22.0.0
+  __TEXT.__text: 0x869c
+  __TEXT.__objc_methlist: 0x8a8
   __TEXT.__const: 0x88
   __TEXT.__dlopen_cstrs: 0x6a
   __TEXT.__gcc_except_tab: 0x44
   __TEXT.__cstring: 0x1173
   __TEXT.__oslogstring: 0x72e
-  __TEXT.__unwind_info: 0x2b8
+  __TEXT.__unwind_info: 0x2c0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x230
+  __DATA_CONST.__const: 0x2c0
   __DATA_CONST.__objc_classlist: 0x20
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x8d8
+  __DATA_CONST.__objc_selrefs: 0x8e0
   __DATA_CONST.__objc_superrefs: 0x20
   __DATA_CONST.__got: 0x228
   __AUTH_CONST.__const: 0xe0

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: E9104C0A-C095-3846-93D4-A01DD3D226C4
-  Functions: 205
-  Symbols:   494
+  UUID: 01E9310D-6A9B-3F9D-937E-4CCE82A12E33
+  Functions: 207
+  Symbols:   496
   CStrings:  244
 
Symbols:
+ -[AXSDSettings invalidateCompanionSyncSnapshot]
+ GCC_except_table88
+ GCC_except_table93
+ _AXSDSoundDetectionTypeForSound
- GCC_except_table87
- GCC_except_table92
Functions:
+ _AXSDSoundDetectionTypeForSound
~ _AXSDSoundDetectionTypeForIdentifier : 1328 -> 1928
~ _AXSDSoundDetectionTypesForCategory : 532 -> 800
~ _AXSDSoundDetectionTypeIsAppliance : 108 -> 184
~ _AXSDSoundDetectionLocalizedStringForTypeFromSource : 1300 -> 1588
~ _bmTypeForSoundDetectionType : 616 -> 968
~ -[AXSDSettings(AXSoundDetectionUIAdditions) kShotCategoryForDetectionType:] : 204 -> 352
~ -[AXSDSettings soundAlertTopicForSoundDetectionType:] : 588 -> 948
+ -[AXSDSettings shouldStoreLocally]
```
