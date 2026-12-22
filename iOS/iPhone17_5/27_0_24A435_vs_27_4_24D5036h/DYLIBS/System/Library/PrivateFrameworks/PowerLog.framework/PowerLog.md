## PowerLog

> `/System/Library/PrivateFrameworks/PowerLog.framework/PowerLog`

```diff

-3486.2.4.0.0
-  __TEXT.__text: 0x1f02c
+3486.80.16.0.0
+  __TEXT.__text: 0x1f810
   __TEXT.__objc_methlist: 0x150c
-  __TEXT.__const: 0xf78
-  __TEXT.__gcc_except_tab: 0x6c8
-  __TEXT.__cstring: 0x23f6
-  __TEXT.__oslogstring: 0x3a4a
-  __TEXT.__unwind_info: 0x7b8
+  __TEXT.__const: 0xfa8
+  __TEXT.__gcc_except_tab: 0x6a0
+  __TEXT.__cstring: 0x24a8
+  __TEXT.__oslogstring: 0x3b06
+  __TEXT.__unwind_info: 0x7c8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_superrefs: 0x50
   __DATA_CONST.__objc_arraydata: 0x198
   __DATA_CONST.__got: 0x1c8
-  __AUTH_CONST.__const: 0x540
-  __AUTH_CONST.__cfstring: 0x29c0
+  __AUTH_CONST.__const: 0x560
+  __AUTH_CONST.__cfstring: 0x2a60
   __AUTH_CONST.__objc_const: 0x22c8
   __AUTH_CONST.__objc_intobj: 0x4c8
   __AUTH_CONST.__objc_arrayobj: 0x120
   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__objc_dictobj: 0xc8
   __AUTH_CONST.__auth_got: 0x4c0
-  __AUTH.__objc_data: 0x550
+  __AUTH.__objc_data: 0x4d8
   __DATA.__objc_ivar: 0x1b4
-  __DATA.__data: 0x1e8
+  __DATA.__data: 0x1ec
   __DATA.__bss: 0x160
   __DATA.__common: 0x8
-  __DATA_DIRTY.__objc_data: 0xf0
+  __DATA_DIRTY.__objc_data: 0x168
   __DATA_DIRTY.__data: 0x8
-  __DATA_DIRTY.__bss: 0x88
+  __DATA_DIRTY.__bss: 0x90
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/PrivateFrameworks/AggregateDictionary.framework/AggregateDictionary

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
-  UUID: 944A80F1-894A-3D28-9963-252E253290AE
-  Functions: 836
-  Symbols:   1230
-  CStrings:  688
+  UUID: 6BDE02C3-A157-321B-9626-612C8E80419E
+  Functions: 846
+  Symbols:   1239
+  CStrings:  697
 
Symbols:
+ _PLClientPPSBatchSize.onceToken
+ _PLClientPPSBatchSize.sPPSBatchSize
+ _PLConfigureBUIQueryDailyDrainInformation
+ _PLConfigureBUIQueryHourlyChargingInformation
+ _PLCopyPrunedBackgroundProcessingLog
+ ___PLClientPPSBatchSize_block_invoke
+ ___PLConfigureBUIQueryDailyDrainInformation_block_invoke
+ ___PLConfigureBUIQueryHourlyChargingInformation_block_invoke
+ _dailyDrainInformation
+ _hourlyChargingInformation
- _PLSysdiagnoseCopyBackgroundProcessingLog
CStrings:
+ "MergedDailyDrainInformation"
+ "MergedHourlyChargingInformation"
+ "PLBatteryUIDailyDrainInformationKey"
+ "PLBatteryUIHourlyChargingInformationKey"
+ "SignpostServiceMetrics::CollectionSummary"
+ "invalid queryResult, no daily drain information"
+ "invalid queryResult, no hourly charging information"
+ "returning daily drain information=%@"
+ "returning hourly charging information for %lu days"
```
