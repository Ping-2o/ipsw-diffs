## MetricKit

> `/System/Library/Frameworks/MetricKit.framework/MetricKit`

```diff

-367.0.0.0.0
-  __TEXT.__text: 0x7c140
-  __TEXT.__objc_methlist: 0x290c
-  __TEXT.__const: 0x8d76
-  __TEXT.__cstring: 0x1ec2
+369.60.5.0.0
+  __TEXT.__text: 0x8d3b0
+  __TEXT.__objc_methlist: 0x2ac4
+  __TEXT.__const: 0x9556
+  __TEXT.__cstring: 0x1fc2
+  __TEXT.__oslogstring: 0x3c9
   __TEXT.__gcc_except_tab: 0x18
-  __TEXT.__oslogstring: 0x349
-  __TEXT.__swift5_typeref: 0x1884
-  __TEXT.__swift5_reflstr: 0x1183
+  __TEXT.__swift5_typeref: 0x1a90
+  __TEXT.__swift5_reflstr: 0x1190
   __TEXT.__swift5_assocty: 0x4b0
   __TEXT.__constg_swiftt: 0x143c
-  __TEXT.__swift5_fieldmd: 0x1c30
+  __TEXT.__swift5_fieldmd: 0x1c3c
   __TEXT.__swift5_builtin: 0x28
-  __TEXT.__swift5_proto: 0x8c4
+  __TEXT.__swift5_proto: 0x94c
   __TEXT.__swift5_types: 0x218
+  __TEXT.__swift5_capture: 0x20
   __TEXT.__swift_as_entry: 0x4
   __TEXT.__swift_as_ret: 0x4
   __TEXT.__swift_as_cont: 0xc
-  __TEXT.__unwind_info: 0x2390
-  __TEXT.__eh_frame: 0x27b8
+  __TEXT.__unwind_info: 0x25c0
+  __TEXT.__eh_frame: 0x27e0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x148
+  __DATA_CONST.__const: 0x190
   __DATA_CONST.__objc_classlist: 0x1b8
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x68
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1220
+  __DATA_CONST.__objc_selrefs: 0x1348
   __DATA_CONST.__objc_protorefs: 0x38
   __DATA_CONST.__objc_superrefs: 0x178
-  __DATA_CONST.__got: 0x480
-  __AUTH_CONST.__const: 0x4681
-  __AUTH_CONST.__cfstring: 0x1ba0
-  __AUTH_CONST.__objc_const: 0x67f0
-  __AUTH_CONST.__auth_got: 0x9f0
+  __DATA_CONST.__got: 0x4a0
+  __AUTH_CONST.__const: 0x4741
+  __AUTH_CONST.__cfstring: 0x1c00
+  __AUTH_CONST.__objc_const: 0x6820
+  __AUTH_CONST.__auth_got: 0xa90
   __AUTH.__objc_data: 0x188
   __AUTH.__data: 0x1c0
-  __DATA.__objc_ivar: 0x43c
-  __DATA.__data: 0x11c0
-  __DATA.__bss: 0x12720
-  __DATA.__common: 0x40
+  __DATA.__objc_ivar: 0x440
+  __DATA.__data: 0x1430
+  __DATA.__bss: 0x13840
+  __DATA.__common: 0x58
   __DATA_DIRTY.__objc_data: 0x11b0
   __DATA_DIRTY.__data: 0x1298
   __DATA_DIRTY.__bss: 0x390

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 13AE075C-3BAC-30C0-86ED-D1A314A19391
-  Functions: 3311
-  Symbols:   2438
-  CStrings:  354
+  UUID: B30CD152-C5DC-38E1-95DB-7008D39BBAE7
+  Functions: 3554
+  Symbols:   2533
+  CStrings:  365
 
Symbols:
+ -[MXAnimationMetric nullableHitchTimeRatio]
+ -[MXAppRunTimeMetric nullableCumulativeBackgroundAudioTime]
+ -[MXAppRunTimeMetric nullableCumulativeBackgroundLocationTime]
+ -[MXAppRunTimeMetric nullableCumulativeBackgroundTime]
+ -[MXAppRunTimeMetric nullableCumulativeForegroundTime]
+ -[MXAverage nullableAverageMeasurement]
+ -[MXCPUMetric nullableCumulativeCPUInstructions]
+ -[MXCPUMetric nullableCumulativeCPUTime]
+ -[MXDiskIOMetric nullableCumulativeLogicalWrites]
+ -[MXDiskSpaceUsageMetric nullableTotalBinaryFileSize]
+ -[MXDiskSpaceUsageMetric nullableTotalCacheFolderSize]
+ -[MXDiskSpaceUsageMetric nullableTotalCloneSize]
+ -[MXDiskSpaceUsageMetric nullableTotalDataFileSize]
+ -[MXDiskSpaceUsageMetric nullableTotalDiskSpaceCapacity]
+ -[MXDiskSpaceUsageMetric nullableTotalDiskSpaceUsedSize]
+ -[MXGPUMetric nullableCumulativeGPUTime]
+ -[MXHistogramBucket nullableBucketEnd]
+ -[MXHistogramBucket nullableBucketStart]
+ -[MXLocationActivityMetric nullableCumulativeBestAccuracyForNavigationTime]
+ -[MXLocationActivityMetric nullableCumulativeBestAccuracyTime]
+ -[MXLocationActivityMetric nullableCumulativeHundredMetersAccuracyTime]
+ -[MXLocationActivityMetric nullableCumulativeKilometerAccuracyTime]
+ -[MXLocationActivityMetric nullableCumulativeNearestTenMetersAccuracyTime]
+ -[MXLocationActivityMetric nullableCumulativeReducedAccuracyTime]
+ -[MXLocationActivityMetric nullableCumulativeThreeKilometersAccuracyTime]
+ -[MXMemoryMetric nullableAverageSuspendedMemory]
+ -[MXMemoryMetric nullablePeakMemoryUsage]
+ -[MXMetalFrameRateMetric nullableActiveDrawingDuration]
+ -[MXMetalFrameRateMetric nullableAverageFrameRate]
+ -[MXMetricManager _memoryExceptionDiagnosticCountForPayloads:]
+ -[MXMetricManager _reportMemoryDiagnosticsDeliveredForPayloads:]
+ -[MXMetricManager setStateAware:]
+ -[MXMetricManager stateAware]
+ -[MXNetworkTransferMetric nullableCumulativeCellularDownload]
+ -[MXNetworkTransferMetric nullableCumulativeCellularUpload]
+ -[MXNetworkTransferMetric nullableCumulativeWifiDownload]
+ -[MXNetworkTransferMetric nullableCumulativeWifiUpload]
+ _MXNullableBridgedValue
+ _MXNullableBridgedValue.log
+ _MXNullableBridgedValue.onceToken
+ _NSStringFromClass
+ _OBJC_IVAR_$_MXMetricManager._stateAware
+ __Block_copy
+ __Block_release
+ ___33-[MXMetricManager addSubscriber:]_block_invoke_2
+ ___64-[MXMetricManager _reportMemoryDiagnosticsDeliveredForPayloads:]_block_invoke
+ ___MXNullableBridgedValue_block_invoke
+ ___block_descriptor_32_e5_v8?0l
+ ___block_descriptor_40_e8_32s_e19_"NSDictionary"8?0ls32l8
+ ___swift_closure_destructor
+ _associated conformance 9MetricKit0A6ReportV10StateEntryVSHAASQ
+ _associated conformance 9MetricKit0A6ReportV11EnvironmentVSHAASQ
+ _associated conformance 9MetricKit0A6ReportV13IntervalEntryVSHAASQ
+ _associated conformance 9MetricKit0A6ReportVSHAASQ
+ _associated conformance 9MetricKit0A6ResultOSHAASQ
+ _associated conformance 9MetricKit14HangDiagnosticVSHAASQ
+ _associated conformance 9MetricKit14SignpostRecordVSHAASQ
+ _associated conformance 9MetricKit15CrashDiagnosticV25ObjectiveCExceptionReasonVSHAASQ
+ _associated conformance 9MetricKit15CrashDiagnosticVSHAASQ
+ _associated conformance 9MetricKit16DiagnosticReportV11EnvironmentVSHAASQ
+ _associated conformance 9MetricKit16DiagnosticReportVSHAASQ
+ _associated conformance 9MetricKit16DiagnosticResultOSHAASQ
+ _associated conformance 9MetricKit19AppLaunchDiagnosticVSHAASQ
+ _associated conformance 9MetricKit22CPUExceptionDiagnosticVSHAASQ
+ _associated conformance 9MetricKit25MemoryExceptionDiagnosticVSHAASQ
+ _associated conformance 9MetricKit28DiskWriteExceptionDiagnosticVSHAASQ
+ _associated conformance 9MetricKit9OSVersionVSHAASQ
+ _block_copy_helper
+ _block_descriptor
+ _block_destroy_helper
+ _swift_deallocObject
+ _swift_getMetatypeMetadata
+ _swift_getTupleTypeMetadata2
+ _swift_initStackObject
+ _swift_retain_x2
+ _swift_retain_x25
+ _symbolic SDySSSo8NSObjectCGIego_
+ _symbolic SS_So8NSObjectCt
+ _symbolic So14NSUnitDurationCm
+ _symbolic So15NSUnitFrequencyCm
+ _symbolic So24NSUnitInformationStorageCm
+ _symbolic _____Sg_ABt 9MetricKit0A6ReportV11EnvironmentV
+ _symbolic _____Sg_ABt 9MetricKit15CrashDiagnosticV25ObjectiveCExceptionReasonV
+ _symbolic ______AAt 9MetricKit0A6ResultO
+ _symbolic ______AAt 9MetricKit16DiagnosticResultO
+ _symbolic _____ySSSo8NSObjectCG s18_DictionaryStorageC
+ _symbolic _____ySS_So8NSObjectCtG s23_ContiguousArrayStorageC
+ _symbolic _____ySo15NSUnitFrequencyCGSg 10Foundation11MeasurementV
+ _symbolic _____ySo16MXUnitSignalBarsCGSg 10Foundation11MeasurementV
+ _symbolic _____ySo27MXUnitAveragePixelLuminanceCGSg 10Foundation11MeasurementV
+ _symbolic _____y_____G 10Foundation11MeasurementV 9MetricKit10SignalBarsC
+ _symbolic _____y_____G s23_ContiguousArrayStorageC s5UInt8V
+ _symbolic _____y_____GSg 10Foundation11MeasurementV 9MetricKit10SignalBarsC
+ _symbolic _____y_____GSg 10Foundation11MeasurementV 9MetricKit21AveragePixelLuminanceC
+ _symbolic _____y_____GSg 9MetricKit17AverageStatisticsV AA0C14PixelLuminanceC
CStrings:
+ "MetricReport"
+ "Nonnull declared measurement has unexpected unit: %s (expected %s)"
+ "Nonnull declared nil value encountered: %@.%s (nil)"
+ "averageFrameRate"
+ "averageMeasurement"
+ "com.apple.metrickit.legacyManagerAdopted"
+ "com.apple.metrickit.memoryDiagnosticsDelivered"
+ "com.apple.metrickit.swiftManagerAdopted"
+ "key value "
+ "stateReportingDomainCount"
+ "unknown"
```
