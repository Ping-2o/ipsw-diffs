## PowerlogLiteOperators

> `/System/Library/PrivateFrameworks/PowerlogLiteOperators.framework/PowerlogLiteOperators`

```diff

-3486.42.1.0.0
-  __TEXT.__text: 0x4f8f78
-  __TEXT.__objc_methlist: 0x2f854
-  __TEXT.__const: 0x2cc0
+3486.62.1.0.0
+  __TEXT.__text: 0x4fd864
+  __TEXT.__objc_methlist: 0x2f9d4
+  __TEXT.__const: 0x2d00
   __TEXT.__swift5_typeref: 0x710
   __TEXT.__constg_swiftt: 0x544
   __TEXT.__swift5_reflstr: 0x4de

   __TEXT.__swift5_types: 0x54
   __TEXT.__swift5_assocty: 0x30
   __TEXT.__swift5_builtin: 0x3c
-  __TEXT.__cstring: 0x60bab
+  __TEXT.__cstring: 0x61217
   __TEXT.__swift5_capture: 0x73c
   __TEXT.__swift5_protos: 0xc
   __TEXT.__swift_as_entry: 0x64
   __TEXT.__swift_as_ret: 0x6c
   __TEXT.__swift_as_cont: 0xd0
-  __TEXT.__oslogstring: 0x16b24
+  __TEXT.__oslogstring: 0x1734e
   __TEXT.__swift5_mpenum: 0x10
-  __TEXT.__gcc_except_tab: 0x2d90
+  __TEXT.__gcc_except_tab: 0x2dc8
   __TEXT.__ustring: 0x22
-  __TEXT.__unwind_info: 0x8490
+  __TEXT.__unwind_info: 0x8500
   __TEXT.__eh_frame: 0x16d8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x9740
+  __DATA_CONST.__const: 0x97b0
   __DATA_CONST.__objc_classlist: 0xa78
   __DATA_CONST.__objc_nlclslist: 0x268
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0xa0
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x14e70
+  __DATA_CONST.__objc_selrefs: 0x14f88
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0xb50
-  __DATA_CONST.__objc_arraydata: 0x16da0
-  __DATA_CONST.__got: 0x1b78
-  __AUTH_CONST.__const: 0x2a98
-  __AUTH_CONST.__cfstring: 0x78600
-  __AUTH_CONST.__objc_const: 0x38c70
+  __DATA_CONST.__objc_arraydata: 0x16e20
+  __DATA_CONST.__got: 0x1b88
+  __AUTH_CONST.__const: 0x2ad8
+  __AUTH_CONST.__cfstring: 0x78fa0
+  __AUTH_CONST.__objc_const: 0x38dc0
   __AUTH_CONST.__weak_auth_got: 0x18
   __AUTH_CONST.__objc_intobj: 0x6ea0
-  __AUTH_CONST.__objc_arrayobj: 0x3180
-  __AUTH_CONST.__objc_dictobj: 0x5140
-  __AUTH_CONST.__objc_doubleobj: 0x1320
+  __AUTH_CONST.__objc_arrayobj: 0x3198
+  __AUTH_CONST.__objc_dictobj: 0x5168
+  __AUTH_CONST.__objc_doubleobj: 0x1330
   __AUTH_CONST.__auth_got: 0x1960
   __AUTH.__objc_data: 0x2c10
   __AUTH.__data: 0x668

   __DATA.__data: 0x10f8
   __DATA.__common: 0x1f8
   __DATA.__bss: 0x26f0
-  __DATA_DIRTY.__objc_ivar: 0x1390
+  __DATA_DIRTY.__objc_ivar: 0x13ac
   __DATA_DIRTY.__objc_data: 0x3f58
   __DATA_DIRTY.__data: 0x728
-  __DATA_DIRTY.__bss: 0x4798
+  __DATA_DIRTY.__bss: 0x47a8
   __DATA_DIRTY.__common: 0xb8
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CloudKit.framework/CloudKit

   - /System/Library/PrivateFrameworks/PowerlogAccounting.framework/PowerlogAccounting
   - /System/Library/PrivateFrameworks/PowerlogCore.framework/PowerlogCore
   - /System/Library/PrivateFrameworks/ProtocolBuffer.framework/ProtocolBuffer
+  - /System/Library/PrivateFrameworks/RelevanceServices.framework/RelevanceServices
   - /System/Library/PrivateFrameworks/RunningBoardServices.framework/RunningBoardServices
   - /System/Library/PrivateFrameworks/SPOwner.framework/SPOwner
   - /System/Library/PrivateFrameworks/SignpostSupport.framework/SignpostSupport

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  Functions: 19904
-  Symbols:   25910
-  CStrings:  19924
+  Functions: 19950
+  Symbols:   25968
+  CStrings:  20048
 
Symbols:
+ +[PLBLMDebugService shouldRun]
+ +[PLBatteryAgent meetsTLCNotificationConditionsWithChargingState:uisoc:]
+ +[PLDisplayAgent entryEventForwardDefinitionDisplayALS]
+ +[PLDisplayAgent entryEventForwardDefinitionDisplayXALS]
+ +[PPSFileUtilities(APFS) markFileDescriptorAsPurgeable:urgency:startDate:]
+ -[PLBatteryAgent lastFedDetails]
+ -[PLBatteryAgent logFedDetailsToCA:forPort:]
+ -[PLBatteryAgent parsedAlertKeysFromLowBatteryLogString:]
+ -[PLBatteryAgent parsedCPMSKeysFromLowBatteryLogString:]
+ -[PLBatteryAgent setLastFedDetails:]
+ -[PLDisplayAgent displayALSEntryFromTelemetry:isDisplayX:]
+ -[PLDisplayAgent logEventForwardDisplayALSWithDate:isDisplayX:]
+ -[PLDisplayAgent logEventForwardDisplayALSWithOcclusionTrigger:]
+ -[PLEnergyIssuesService teardownOperatorDependancies]
+ -[PLIOReportMetricsAgent apWakeFiveMinTimer]
+ -[PLIOReportMetricsAgent buildVTHeatMapSet:]
+ -[PLIOReportMetricsAgent logAPWakeFiveMin]
+ -[PLIOReportMetricsAgent sampleChannelsVTHeatMap]
+ -[PLIOReportMetricsAgent setApWakeFiveMinTimer:]
+ -[PLIOReportMetricsAgent setSampleChannelsVTHeatMap:]
+ -[PLIOReportMetricsAgent setVtHeatMapGauges:]
+ -[PLIOReportMetricsAgent setVtHeatMapMetricGroups:]
+ -[PLIOReportMetricsAgent streamVTHeatMapToOSMetrics]
+ -[PLIOReportMetricsAgent vtHeatMapGauges]
+ -[PLIOReportMetricsAgent vtHeatMapMetricGroups]
+ -[PLSiriAgent setSiriRecapGlobalEnabledNotification:]
+ -[PLSiriAgent siriRecapGlobalEnabledNotification]
+ -[PLSiriAgent updateSiriRecapDistribution:]
+ -[PLXPCAgent handleHingeUsageNotificationWithPayload:]
+ -[PLXPCAgent hingeUsageXPCListener]
+ -[PLXPCAgent logHingeUsageToCA:]
+ -[PLXPCAgent setHingeUsageXPCListener:]
+ GCC_except_table117
+ GCC_except_table120
+ GCC_except_table139
+ GCC_except_table143
+ GCC_except_table172
+ GCC_except_table190
+ GCC_except_table196
+ GCC_except_table202
+ GCC_except_table264
+ GCC_except_table266
+ GCC_except_table268
+ GCC_except_table273
+ GCC_except_table288
+ GCC_except_table289
+ GCC_except_table293
+ GCC_except_table301
+ GCC_except_table336
+ GCC_except_table340
+ GCC_except_table344
+ GCC_except_table42
+ GCC_except_table437
+ GCC_except_table65
+ GCC_except_table77
+ GCC_except_table81
+ _OBJC_CLASS_$_RSAudioUnderstandingSettingsManager
+ _PLBatteryAgentIntegerFromLowBatteryLogValue
+ _PLBatteryAgentRealFromLowBatteryLogValue
+ _PLBatteryAgentSecondsFromLowBatteryLogDuration
+ _PLBatteryAgentSplitPerDisplayValue
+ _RSMindPalaceGlobalEnabledDidChangeNotification
+ ___32-[PLXPCAgent logHingeUsageToCA:]_block_invoke
+ ___44-[PLBatteryAgent logFedDetailsToCA:forPort:]_block_invoke
+ ___44-[PLIOReportMetricsAgent buildVTHeatMapSet:]_block_invoke
+ ___52-[PLIOReportMetricsAgent streamVTHeatMapToOSMetrics]_block_invoke
+ ___56-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLogString:]_block_invoke
+ ___56-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLogString:]_block_invoke_2
+ ___63-[PLDisplayAgent handleBrightnessClientNotification:withValue:]_block_invoke_3
+ ___84-[PLBatteryAgent logEventPointBatteryShutdownWithRawData:packID:systemShutdownData:]_block_invoke_3
+ ___PLBatteryAgentSplitPerDisplayValue_block_invoke
+ ___block_descriptor_80_e8_32s40r48r56r64r72r_e25_i16?0^{__CFDictionary=}8ls32l8r40l8r48l8r56l8r64l8r72l8
+ _kPLBatteryAgentStringAwakeTime
+ _kPLBatteryAgentStringCapacity
+ _kPLBatteryAgentStringForegroundApplications
+ _kPLBatteryAgentStringForegroundApplicationsX
+ _kPLBatteryAgentStringHingeState
+ _kPLBatteryAgentStringPartialCharge
+ _kPLBatteryAgentStringPowerAssertions
+ _kPLBatteryAgentStringScreenBrightness
+ _kPLBatteryAgentStringScreenBrightnessX
+ _kPLBatteryAgentStringStandbyTime
+ _kPLBatteryAgentStringVoltageMV
+ _kPLDisplayAgentEventForwardNameDisplayALS
+ _kPLDisplayAgentEventForwardNameDisplayXALS
- -[PLBatteryAgent parsedCPMSKeysFromLowBatteryLog]
- GCC_except_table116
- GCC_except_table138
- GCC_except_table142
- GCC_except_table170
- GCC_except_table188
- GCC_except_table195
- GCC_except_table200
- GCC_except_table261
- GCC_except_table265
- GCC_except_table267
- GCC_except_table270
- GCC_except_table275
- GCC_except_table276
- GCC_except_table283
- GCC_except_table298
- GCC_except_table330
- GCC_except_table333
- GCC_except_table337
- GCC_except_table43
- GCC_except_table433
- GCC_except_table61
- GCC_except_table70
- GCC_except_table76
- ___49-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLog]_block_invoke
- ___49-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLog]_block_invoke_2
- ___block_descriptor_49_e8_32s40s_e5_v8?0ls32l8s40l8
CStrings:
+ "(none)"
+ ": "
+ "Awake Time"
+ "AwakeTime"
+ "CACHED"
+ "CBDisplayTelemetrySnapshot"
+ "CBOcclusionTelemetrySample"
+ "CBOcclusionTelemetryTrigger"
+ "Capacity"
+ "CoreMotion"
+ "CoreMotion::HingeUsage"
+ "DisplayX_ALS"
+ "Display_ALS"
+ "ExclavesInferenceProvider"
+ "Failed to mark fd %d as purgeable with label: '%@' (error %d = '%s')"
+ "FedCapabilityData"
+ "FedExtSrcCapProductID"
+ "FedExtSrcCapVendorID"
+ "FedMaxCurrent"
+ "FedMaxPower"
+ "FedMaxVoltage"
+ "FedWPDebugData"
+ "FedWPPolicyData"
+ "Foreground Applications"
+ "ForegroundApplications"
+ "ForegroundApplicationsX"
+ "Hinge State"
+ "HingeMetricsStartTime"
+ "HingeState"
+ "HingeUsage"
+ "HingeUsage payload: %@"
+ "HingeUsage: logging data to CA: %@"
+ "HingeUsage: logging entry: %@"
+ "HingeUsage: received nil payload"
+ "INSTANT"
+ "IOReportMetrics: AP Wake 5-minute timer fired"
+ "IOReportMetrics: V-T heat map subscription returned no live channels for %{public}@"
+ "IOReportMetrics: V-T heat map timer armed, interval %{public}d s"
+ "IOReportMetrics: V-T tick got a nil delta"
+ "IOReportMetrics: V-T tick: %{public}d channels, %{public}d buckets, %{public}d non-zero, %{public}lu gauges live, max %{public}@ = %{public}.3f s"
+ "IOReportMetrics: unexpected IOReport format for %@, skipping"
+ "Marked fd %d as purgeable with label: '%@'"
+ "PLBatteryUIAppRecapEnergyUsedKey"
+ "Partial Charge"
+ "PartialCharge"
+ "Power Assertions"
+ "PowerAssertions"
+ "Pushing FedDetails metrics for port %d to CA: %@"
+ "RelevanceServices unavailable, skipping Siri Recap setup"
+ "Screen Brightness"
+ "ScreenBrightness"
+ "ScreenBrightnessX"
+ "Siri Recap enabled state: %d"
+ "Siri Recap global enabled changed: %@"
+ "SiriRecap"
+ "Standby Time"
+ "StandbyTime"
+ "TLC: Charging State: %d  UISOC: %d  Meets Notification Conditions: %d"
+ "TotalCloses"
+ "TotalOpens"
+ "UNUSABLE"
+ "V-T HM"
+ "V-T heat map set has following subscription %{public}@"
+ "VoltageMV"
+ "WiFi cumulative UNUSABLE: hasLastEntry=%{public}d wifiPowered=%{public}d"
+ "WiFi cumulative dataset=%{public}s (valid=%{public}d hasLastEntry=%{public}d instantTs=%{public}lu cachedTs=%{public}lu lastLoggedTs=%{public}lu)"
+ "WiFi cumulative entry stashed in lastEntryForMetricd, not persisted"
+ "WiFi cumulative entry ts=%{public}@ hasLastEntry=%{public}d metricd=%{public}d"
+ "WiFi power properties not logged from %{public}@: available=NO"
+ "WiFi power properties not logged: no wifi manager/device (manager=%{public}d device=%{public}d)"
+ "WiFi power-off cumulative entry stashed in lastEntryForMetricd, not persisted"
+ "WiFiDeviceClientCopyProperty(POWER_DEBUG_INFO) returned a non-dictionary value: class=%{public}@"
+ "WiFiDeviceClientCopyProperty(POWER_DEBUG_INFO) returned an empty dictionary"
+ "WiFiDeviceClientCopyProperty(POWER_DEBUG_INFO) returned nil, power properties not logged (associated=%{public}d)"
+ "\\.inner:\\s*(\\{[^}]*\\}|[^,}]+?)\\s*,\\s*\\.cover:\\s*(\\{[^}]*\\}|[^,}]+?)\\s*\\}"
+ "a0-ppt0,ANE V-T HM"
+ "a0-ppt0,DRAM V-T HM"
+ "a0-ppt0,SoC V-T HM"
+ "a1-ppt0,ANE V-T HM"
+ "a1-ppt0,DRAM V-T HM"
+ "a1-ppt0,SoC V-T HM"
+ "alignFastValidSectors"
+ "alignRegularValidSectors"
+ "campo"
+ "colorALSMask"
+ "colorX_1"
+ "colorX_14"
+ "colorY_1"
+ "colorY_14"
+ "colorZ_1"
+ "colorZ_14"
+ "com.apple.ExclavesInferenceProvider"
+ "com.apple.campo"
+ "com.apple.conversationd"
+ "com.apple.power.battery.FedDetails"
+ "com.apple.power.camera.property9.activeDuration"
+ "com.apple.power.hingeUsage"
+ "conversationd"
+ "embeddingTableResidentRatio"
+ "expertsLoadedDuringPromptCount"
+ "expertsLoadedFromCacheDuringPromptCount"
+ "expertsNeedingNANDLoadDuringPromptCount"
+ "expertsSwappedDuringPromptCount"
+ "harmonyStrength"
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
+ "logEventBackwardWifiProperties: needModelPower=%{public}d metricd=%{public}d device=%{public}d"
+ "lux_1"
+ "lux_11"
+ "lux_14"
+ "totalExpertsLoadedCount"
+ "triggerTime"
+ "triggers"
+ "trustedALS"
+ "wifi properties: count=%{public}lu hasInstantTs=%{public}d hasCachedTs=%{public}d hasInstantPM=%{public}d hasInstantMPC=%{public}d"
- "No wifi properties"
```
