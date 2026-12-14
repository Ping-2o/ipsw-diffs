## DuetActivityScheduler

> `/System/Library/PrivateFrameworks/DuetActivityScheduler.framework/DuetActivityScheduler`

```diff

-2467.40.49.0.0
-  __TEXT.__text: 0x3f360
-  __TEXT.__objc_methlist: 0x4a48
+2467.62.1.0.0
+  __TEXT.__text: 0x3fd3c
+  __TEXT.__objc_methlist: 0x4ad8
   __TEXT.__const: 0x200
-  __TEXT.__gcc_except_tab: 0x1628
-  __TEXT.__cstring: 0x4280
-  __TEXT.__oslogstring: 0x32d7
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
-  __DATA_CONST.__objc_selrefs: 0x2960
+  __DATA_CONST.__objc_selrefs: 0x29b8
   __DATA_CONST.__objc_protorefs: 0x30
   __DATA_CONST.__objc_superrefs: 0x118
   __DATA_CONST.__objc_arraydata: 0x180
   __DATA_CONST.__got: 0x330
   __AUTH_CONST.__const: 0x380
-  __AUTH_CONST.__cfstring: 0x5340
-  __AUTH_CONST.__objc_const: 0x7fb8
+  __AUTH_CONST.__cfstring: 0x5420
+  __AUTH_CONST.__objc_const: 0x8010
   __AUTH_CONST.__objc_arrayobj: 0xf0
   __AUTH_CONST.__objc_dictobj: 0x78
   __AUTH_CONST.__objc_intobj: 0x228

   __AUTH_CONST.__auth_got: 0x0
   __AUTH.__objc_data: 0x640
   __AUTH.__data: 0x28
-  __DATA.__objc_ivar: 0x4a8
+  __DATA.__objc_ivar: 0x4ac
   __DATA.__data: 0xd68
   __DATA.__bss: 0xf8
   __DATA.__common: 0x8

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 1695
-  Symbols:   2847
-  CStrings:  1010
+  Functions: 1714
+  Symbols:   2862
+  CStrings:  1021
 
Symbols:
+ -[_DASActivity launchQoS]
+ -[_DASActivity setLaunchQoS:]
+ -[_DASScheduler carryLaunchQoSFromActivity:toActivity:]
+ -[_DASScheduler getAppUsagePriorities]
+ -[_DASScheduler setDoItNowRuntimeBudget:groupType:percentAvailable:]
+ -[_DASScheduler submitRateLimitConfiguration:synchronously:]
+ -[_DASScheduler submitRateLimitConfigurationAsynchronously:]
+ -[_DASScheduler updateAppUsagePriorities:version:timestamp:completionHandler:]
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
+ __DASQoSClassName
+ ___38-[_DASScheduler getAppUsagePriorities]_block_invoke
+ ___60-[_DASScheduler submitRateLimitConfiguration:synchronously:]_block_invoke
+ ___68-[_DASScheduler setDoItNowRuntimeBudget:groupType:percentAvailable:]_block_invoke
+ ___78-[_DASScheduler updateAppUsagePriorities:version:timestamp:completionHandler:]_block_invoke
+ ___block_descriptor_48_e8_32s40bs_e20_v20?0B8"NSError"12ls32l8s40l8
+ _objc_retain_x5
- GCC_except_table123
- GCC_except_table136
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
+ ", Launch QoS: %@"
+ "Error getting app usage priorities: %@"
+ "Error setting runtime budget for %@: %@"
+ "QoS %u"
+ "QoS Downgrade,"
+ "Unspecified"
+ "User Initiated"
+ "User Interactive"
+ "launchQoS"
+ "updateAppUsagePriorities Failed: %@"
+ "updateAppUsagePriorities Failed: Server error %@"
```
