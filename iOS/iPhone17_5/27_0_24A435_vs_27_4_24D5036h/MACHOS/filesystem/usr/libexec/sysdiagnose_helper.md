## sysdiagnose_helper

> `/usr/libexec/sysdiagnose_helper`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_builtin`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__auth_ptr`

```diff

-1598.0.6.0.0
-  __TEXT.__text: 0x25314
-  __TEXT.__auth_stubs: 0xfe0
-  __TEXT.__objc_stubs: 0x17c0
-  __TEXT.__objc_methlist: 0x5e4
-  __TEXT.__const: 0x490
-  __TEXT.__gcc_except_tab: 0x7c4
-  __TEXT.__oslogstring: 0x2781
-  __TEXT.__cstring: 0x9861
-  __TEXT.__objc_classname: 0xfc
+1598.80.2.0.0
+  __TEXT.__text: 0x269d4
+  __TEXT.__auth_stubs: 0x1010
+  __TEXT.__objc_stubs: 0x1880
+  __TEXT.__objc_methlist: 0x634
+  __TEXT.__const: 0x4d0
+  __TEXT.__gcc_except_tab: 0x7f4
+  __TEXT.__oslogstring: 0x2871
+  __TEXT.__cstring: 0x9b0b
+  __TEXT.__objc_classname: 0x13d
   __TEXT.__objc_methtype: 0x2a9
-  __TEXT.__objc_methname: 0x1735
-  __TEXT.__swift5_typeref: 0x91
-  __TEXT.__swift5_capture: 0x30
-  __TEXT.__constg_swiftt: 0x64
-  __TEXT.__swift5_fieldmd: 0x2c
+  __TEXT.__objc_methname: 0x17cf
+  __TEXT.__swift5_typeref: 0x97
+  __TEXT.__swift5_capture: 0x5c
+  __TEXT.__constg_swiftt: 0x90
+  __TEXT.__swift5_fieldmd: 0x3c
   __TEXT.__swift5_builtin: 0x14
   __TEXT.__swift5_reflstr: 0x17
-  __TEXT.__swift5_types: 0x8
-  __TEXT.__swift_as_entry: 0x8
-  __TEXT.__swift_as_ret: 0x8
-  __TEXT.__swift_as_cont: 0xc
-  __TEXT.__unwind_info: 0x650
-  __TEXT.__eh_frame: 0x130
-  __DATA_CONST.__const: 0x898
-  __DATA_CONST.__cfstring: 0x1e00
-  __DATA_CONST.__objc_classlist: 0x38
+  __TEXT.__swift5_types: 0xc
+  __TEXT.__swift_as_entry: 0xc
+  __TEXT.__swift_as_ret: 0xc
+  __TEXT.__swift_as_cont: 0x14
+  __TEXT.__unwind_info: 0x6b0
+  __TEXT.__eh_frame: 0x1d0
+  __DATA_CONST.__const: 0x910
+  __DATA_CONST.__cfstring: 0x1ec0
+  __DATA_CONST.__objc_classlist: 0x40
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_superrefs: 0x20
   __DATA_CONST.__objc_arraydata: 0x170
   __DATA_CONST.__objc_arrayobj: 0xc0
   __DATA_CONST.__objc_intobj: 0x60
-  __DATA_CONST.__auth_got: 0x800
-  __DATA_CONST.__got: 0x230
+  __DATA_CONST.__auth_got: 0x818
+  __DATA_CONST.__got: 0x258
   __DATA_CONST.__auth_ptr: 0xe0
-  __DATA.__objc_const: 0x700
-  __DATA.__objc_selrefs: 0x658
+  __DATA.__objc_const: 0x748
+  __DATA.__objc_selrefs: 0x688
   __DATA.__objc_ivar: 0x34
-  __DATA.__objc_data: 0x290
-  __DATA.__data: 0x5c0
-  __DATA.__bss: 0x180
+  __DATA.__objc_data: 0x340
+  __DATA.__data: 0x5e8
+  __DATA.__bss: 0x1a0
   __DATA.__common: 0x5a
   - /System/Library/Frameworks/AppManagedFeatures.framework/AppManagedFeatures
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/CoreDiagnostics.framework/CoreDiagnostics
   - /System/Library/PrivateFrameworks/CoreRepairCore.framework/CoreRepairCore
   - /System/Library/PrivateFrameworks/CrashReporterSupport.framework/CrashReporterSupport
+  - /System/Library/PrivateFrameworks/DeviceConfiguration.framework/DeviceConfiguration
   - /System/Library/PrivateFrameworks/GenerativeExperiences.framework/GenerativeExperiences
   - /System/Library/PrivateFrameworks/HID.framework/HID
   - /System/Library/PrivateFrameworks/IntelligencePlatform.framework/IntelligencePlatform

   - /System/Library/PrivateFrameworks/ProactiveInputPredictions.framework/ProactiveInputPredictions
   - /System/Library/PrivateFrameworks/Proximity.framework/Proximity
   - /System/Library/PrivateFrameworks/RapidResourceDelivery.framework/RapidResourceDelivery
+  - /System/Library/PrivateFrameworks/RegionalSafetyAnalysis.framework/RegionalSafetyAnalysis
   - /System/Library/PrivateFrameworks/RunningBoardServices.framework/RunningBoardServices
   - /System/Library/PrivateFrameworks/SpeakerRecognition.framework/SpeakerRecognition
   - /System/Library/PrivateFrameworks/SpringBoardServices.framework/SpringBoardServices

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: DFD23524-651E-3E70-8097-C1A79F883592
-  Functions: 365
-  Symbols:   357
-  CStrings:  2194
+  UUID: 23EBA4DA-8634-392C-A13B-043092AAB166
+  Functions: 392
+  Symbols:   365
+  CStrings:  2243
 
Symbols:
+ _$s19DeviceConfiguration20DiagnosticsCollectorV04copyC02to23shouldRedactPrivateDatay10Foundation3URLV_SbtYaFZ
+ _$s19DeviceConfiguration20DiagnosticsCollectorV04copyC02to23shouldRedactPrivateDatay10Foundation3URLV_SbtYaFZTu
+ _$s19DeviceConfiguration20DiagnosticsCollectorVMa
+ _$s19DeviceConfiguration20DiagnosticsCollectorVMn
+ _$s19DeviceConfiguration20DiagnosticsCollectorVN
+ _OBJC_CLASS_$_RegionalSafetyAnalysisUtil
+ _objc_autoreleasePoolPop
+ _objc_retain_x24
+ _swift_release_x23
- _objc_retain_x26
CStrings:
+ "/.nofollow"
+ "/.nofollow/"
+ "/.resolve/"
+ "Couldn't write Regional Safety Asset version"
+ "DeviceConfiguration"
+ "DiagnosticsCollector symbol not found"
+ "OpenBandExtraSensesOnLastWLPerMode"
+ "OpenBandExtraSensesPerMode"
+ "OpenBandReadsPerMode"
+ "Regional Safety Utility SPI not found"
+ "TASK_TYPE_DEVICE_CONFIGURATION"
+ "Timed out collecting device configuration diagnostics"
+ "Unable to obtain Regional Safety asset version"
+ "_TtC18sysdiagnose_helper28DeviceConfigurationCollector"
+ "alignFastValidSectors"
+ "alignRegularValidSectors"
+ "asset_version.txt"
+ "debugDataCompressionFailed"
+ "debugDataDumpSuccess"
+ "debugDataGetFail"
+ "debugDataGetSuccess"
+ "debugDataHandoffToRxBurn"
+ "debugDataRequestDropped"
+ "debugDataRequestDump"
+ "debugDataTrimCalled"
+ "deviceConfigurationTaskWithDir:withTimeout:"
+ "getRegionalSafetyAssetVersion:withTimeout:"
+ "getVersion:"
+ "hasPrefix:"
+ "hpBatchDropped"
+ "hpBatchHandoffs"
+ "hpEntriesByRunLen"
+ "hpHotUnits"
+ "hpMulEvictHot"
+ "hpMulInserts"
+ "hpMulLive"
+ "hpOtoInserts"
+ "hpOtoLive"
+ "hpUnits"
+ "hpUnitsByHitAlignFast"
+ "hpUnitsByHitAlignRegular"
+ "idleStackFlowVCurveCDPAtSlowGC"
+ "isAbsolutePath"
+ "rangeOfString:options:range:"
+ "sanitizeDoneTime"
+ "sanitizeReject"
+ "sanitizeStartTime"
+ "sanitizeStatus"
+ "timer_read64_synced"
+ "v16@?0@\"NSString\"8"
- "idleStackPurgeableValidityCurveAtSlowGC"
```
