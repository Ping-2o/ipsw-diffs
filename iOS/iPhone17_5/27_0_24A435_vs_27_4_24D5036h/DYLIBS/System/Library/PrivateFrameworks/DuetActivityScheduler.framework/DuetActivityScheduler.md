## DuetActivityScheduler

> `/System/Library/PrivateFrameworks/DuetActivityScheduler.framework/DuetActivityScheduler`

```diff

-2467.2.2.0.0
-  __TEXT.__text: 0x3f2a0
-  __TEXT.__objc_methlist: 0x4a00
+2467.80.12.0.0
+  __TEXT.__text: 0x3fd3c
+  __TEXT.__objc_methlist: 0x4ad8
   __TEXT.__const: 0x200
-  __TEXT.__gcc_except_tab: 0x1624
-  __TEXT.__cstring: 0x41a7
-  __TEXT.__oslogstring: 0x32ed
-  __TEXT.__unwind_info: 0x12c8
+  __TEXT.__gcc_except_tab: 0x1654
+  __TEXT.__cstring: 0x42dd
+  __TEXT.__oslogstring: 0x337b
+  __TEXT.__unwind_info: 0x1308
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xf78
+  __DATA_CONST.__const: 0xfa0
   __DATA_CONST.__objc_classlist: 0x158
   __DATA_CONST.__objc_catlist: 0x48
   __DATA_CONST.__objc_protolist: 0x110
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2938
+  __DATA_CONST.__objc_selrefs: 0x29b8
   __DATA_CONST.__objc_protorefs: 0x30
   __DATA_CONST.__objc_superrefs: 0x118
   __DATA_CONST.__objc_arraydata: 0x180
   __DATA_CONST.__got: 0x330
   __AUTH_CONST.__const: 0x380
-  __AUTH_CONST.__cfstring: 0x5280
-  __AUTH_CONST.__objc_const: 0x7f88
+  __AUTH_CONST.__cfstring: 0x5420
+  __AUTH_CONST.__objc_const: 0x8010
   __AUTH_CONST.__objc_arrayobj: 0xf0
   __AUTH_CONST.__objc_dictobj: 0x78
   __AUTH_CONST.__objc_intobj: 0x228
   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x6e0
+  __AUTH.__objc_data: 0x640
   __AUTH.__data: 0x28
-  __DATA.__objc_ivar: 0x4a4
+  __DATA.__objc_ivar: 0x4ac
   __DATA.__data: 0xd68
   __DATA.__bss: 0xf8
   __DATA.__common: 0x8
-  __DATA_DIRTY.__objc_data: 0x690
+  __DATA_DIRTY.__objc_data: 0x730
   __DATA_DIRTY.__bss: 0xb0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 1386F766-2841-3DDB-8F99-316EEA4114AF
-  Functions: 1689
-  Symbols:   2840
-  CStrings:  1004
+  UUID: C1ADE652-8F08-3C63-A9E3-469C9E4049E9
+  Functions: 1714
+  Symbols:   2862
+  CStrings:  1021
 
Symbols:
+ -[_DASActivity isHighPriorityIdleStackTask]
+ -[_DASActivity isMediumPriorityIdleStackTask]
+ -[_DASActivity isMindPalaceAmbientActivity]
+ -[_DASActivity isMindPalaceUserInitiatedActivity]
+ -[_DASActivity launchQoS]
+ -[_DASActivity setLaunchQoS:]
+ -[_DASContinuedProcessingWrapper hostManagedProgressUI]
+ -[_DASContinuedProcessingWrapper setHostManagedProgressUI:]
+ -[_DASScheduler carryLaunchQoSFromActivity:toActivity:]
+ -[_DASScheduler getAppUsagePriorities]
+ -[_DASScheduler setDoItNowRuntimeBudget:groupType:percentAvailable:]
+ -[_DASScheduler submitRateLimitConfiguration:synchronously:]
+ -[_DASScheduler submitRateLimitConfigurationAsynchronously:]
+ -[_DASScheduler updateAppUsagePriorities:version:timestamp:completionHandler:]
+ GCC_except_table142
+ GCC_except_table148
+ GCC_except_table149
+ GCC_except_table150
+ GCC_except_table160
+ GCC_except_table193
+ GCC_except_table239
+ GCC_except_table321
+ GCC_except_table324
+ GCC_except_table327
+ GCC_except_table330
+ _OBJC_IVAR_$__DASActivity._launchQoS
+ _OBJC_IVAR_$__DASContinuedProcessingWrapper._hostManagedProgressUI
+ __DASQoSClassName
+ ___38-[_DASScheduler getAppUsagePriorities]_block_invoke
+ ___60-[_DASScheduler submitRateLimitConfiguration:synchronously:]_block_invoke
+ ___68-[_DASScheduler setDoItNowRuntimeBudget:groupType:percentAvailable:]_block_invoke
+ ___78-[_DASScheduler updateAppUsagePriorities:version:timestamp:completionHandler:]_block_invoke
+ ___block_descriptor_48_e8_32s40bs_e20_v20?0B8"NSError"12ls32l8s40l8
+ _objc_retain_x5
- GCC_except_table123
- GCC_except_table136
- GCC_except_table138
- GCC_except_table145
- GCC_except_table147
- GCC_except_table157
- GCC_except_table190
- GCC_except_table221
- GCC_except_table246
- GCC_except_table258
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT__DASActivitySchedulerIntrospectingServer
- ___46-[_DASScheduler submitRateLimitConfiguration:]_block_invoke
CStrings:
+ "(unknown)"
+ ", Launch QoS: %@"
+ "ERROR Submitting %@: Please contact us to prevent this activity from getting rejected. Configuration: %@"
+ "Error getting app usage priorities: %@"
+ "Error setting runtime budget for %@: %@"
+ "QoS %u"
+ "QoS Downgrade,"
+ "Unspecified"
+ "User Initiated"
+ "User Interactive"
+ "Verify: dastool compute activityTimeline %@ --start -48h"
+ "com.apple.mindpalace.executeCompaction"
+ "com.apple.mindpalace.executeCompactionUserInitiated"
+ "com.apple.mindpalace.executeExtraction"
+ "com.apple.mindpalace.executeExtractionUserInitiated"
+ "hostManagedProgressUI"
+ "launchQoS"
+ "updateAppUsagePriorities Failed: %@"
+ "updateAppUsagePriorities Failed: Server error %@"
- "ERROR Submitting %@: Please contact das-core@group.apple.com to prevent this activity from getting rejected. Configuration: %@"
- "Verify: dastool compute activityTimeline %@ --last 48"
```
