## HearingModeService_Private

> `/System/Library/PrivateFrameworks/HearingModeService_Private.framework/HearingModeService_Private`

```diff

 42.6.0.0.0
-  __TEXT.__text: 0xee14
-  __TEXT.__objc_methlist: 0xb94
+  __TEXT.__text: 0xf0c8
+  __TEXT.__objc_methlist: 0xb9c
   __TEXT.__const: 0x86
   __TEXT.__gcc_except_tab: 0x330
-  __TEXT.__cstring: 0x3b5d
+  __TEXT.__cstring: 0x3cb4
   __TEXT.__unwind_info: 0x508
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x170
+  __DATA_CONST.__const: 0x190
   __DATA_CONST.__objc_classlist: 0x38
   __DATA_CONST.__objc_protolist: 0x38
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xcc8
+  __DATA_CONST.__objc_selrefs: 0xce0
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x30
-  __DATA_CONST.__got: 0x1d8
+  __DATA_CONST.__got: 0x1e0
   __AUTH_CONST.__const: 0x800
   __AUTH_CONST.__cfstring: 0x640
   __AUTH_CONST.__objc_const: 0x1488

   - /System/Library/PrivateFrameworks/ToneLibrary.framework/ToneLibrary
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 404
-  Symbols:   612
-  CStrings:  354
+  Functions: 410
+  Symbols:   615
+  CStrings:  359
 
Symbols:
+ -[HMDeviceManager _hearingAssistEligibleViaTINDomain]
+ _OBJC_CLASS_$_OSEligibilityQuery
+ _OUTLINED_FUNCTION_12
CStrings:
+ "### OSEligibility TIN domain query failed: %@"
+ "-[HMDeviceManager _hearingAssistEligibleViaTINDomain]"
+ "HearingAidV2 region status upgraded to Supported via OSEligibility TIN domain (HealthKit reported %s)"
+ "HearingAssist region status upgraded to Supported via OSEligibility TIN domain (HealthKit reported %s)"
+ "OSEligibility TIN domain eligible: %d"
```
