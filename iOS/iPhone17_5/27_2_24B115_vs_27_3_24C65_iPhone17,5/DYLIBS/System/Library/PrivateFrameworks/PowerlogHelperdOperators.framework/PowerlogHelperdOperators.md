## PowerlogHelperdOperators

> `/System/Library/PrivateFrameworks/PowerlogHelperdOperators.framework/PowerlogHelperdOperators`

```diff

-3486.42.1.0.0
-  __TEXT.__text: 0x1e9064
-  __TEXT.__objc_methlist: 0x11300
-  __TEXT.__const: 0x700
-  __TEXT.__cstring: 0x26c67
-  __TEXT.__oslogstring: 0x15fdd
-  __TEXT.__gcc_except_tab: 0x25a4
+3486.62.1.0.0
+  __TEXT.__text: 0x1efd04
+  __TEXT.__objc_methlist: 0x11648
+  __TEXT.__const: 0x730
+  __TEXT.__cstring: 0x27336
+  __TEXT.__oslogstring: 0x16bd2
+  __TEXT.__gcc_except_tab: 0x25bc
   __TEXT.__ustring: 0x10
-  __TEXT.__unwind_info: 0x3c80
+  __TEXT.__unwind_info: 0x3da8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x45b8
-  __DATA_CONST.__objc_classlist: 0x3a8
+  __DATA_CONST.__const: 0x4630
+  __DATA_CONST.__objc_classlist: 0x3b8
   __DATA_CONST.__objc_nlclslist: 0x108
   __DATA_CONST.__objc_protolist: 0x70
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0xb2d8
+  __DATA_CONST.__objc_selrefs: 0xb498
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x2e0
-  __DATA_CONST.__objc_arraydata: 0x16478
-  __DATA_CONST.__got: 0xf88
-  __AUTH_CONST.__const: 0x1a80
-  __AUTH_CONST.__cfstring: 0x34380
-  __AUTH_CONST.__objc_const: 0x16b00
+  __DATA_CONST.__objc_arraydata: 0x165e0
+  __DATA_CONST.__got: 0xf98
+  __AUTH_CONST.__const: 0x1b40
+  __AUTH_CONST.__cfstring: 0x34d80
+  __AUTH_CONST.__objc_const: 0x16fc0
   __AUTH_CONST.__weak_auth_got: 0x18
-  __AUTH_CONST.__objc_intobj: 0x28e0
-  __AUTH_CONST.__objc_dictobj: 0x3b38
-  __AUTH_CONST.__objc_doubleobj: 0xba0
-  __AUTH_CONST.__objc_arrayobj: 0x3060
-  __AUTH_CONST.__auth_got: 0xe08
-  __AUTH.__objc_data: 0xc08
-  __DATA.__objc_ivar: 0x16ec
+  __AUTH_CONST.__objc_intobj: 0x29d0
+  __AUTH_CONST.__objc_dictobj: 0x3c00
+  __AUTH_CONST.__objc_doubleobj: 0xc10
+  __AUTH_CONST.__objc_arrayobj: 0x30c0
+  __AUTH_CONST.__auth_got: 0xe50
+  __AUTH.__objc_data: 0xca8
+  __DATA.__objc_ivar: 0x1728
   __DATA.__data: 0x580
-  __DATA.__bss: 0x20d8
+  __DATA.__bss: 0x2108
   __DATA.__common: 0x74
   __DATA_DIRTY.__objc_data: 0x1888
   __DATA_DIRTY.__data: 0x10

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  Functions: 8864
-  Symbols:   11993
-  CStrings:  9134
+  Functions: 8984
+  Symbols:   12138
+  CStrings:  9264
 
Symbols:
+ +[PLAggregateSummarizationService _chunkNormalizationPropertyMappings]
+ +[PLBatteryAgent meetsTLCNotificationConditionsWithChargingState:uisoc:]
+ +[PLDisplayAgent entryEventForwardDefinitionDisplayALS]
+ +[PLDisplayAgent entryEventForwardDefinitionDisplayXALS]
+ +[PLUtilities isPlistSafeObject:]
+ +[PLUtilities isPlistSafeObject:atDepth:]
+ +[PLUtilities isValidBatteryUIRequestingService:]
+ +[PLUtilities privilegedCopyFileNamed:fromDirectoryFd:toDirectoryFd:]
+ +[PLUtilities privilegedCopyItemsFromPath:toDirectory:]
+ +[PLUtilities stringContainsControlCharacters:]
+ +[PPSFileUtilities(APFS) markFileDescriptorAsPurgeable:urgency:startDate:]
+ -[PLBatteryAgent lastFedDetails]
+ -[PLBatteryAgent logFedDetailsToCA:forPort:]
+ -[PLBatteryAgent parsedAlertKeysFromLowBatteryLogString:]
+ -[PLBatteryAgent parsedCPMSKeysFromLowBatteryLogString:]
+ -[PLBatteryAgent setLastFedDetails:]
+ -[PLBatteryUIResponderService plistSafeResultDictionary]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation .cxx_destruct]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation addUsageTimesWithScreenOnTime:screenOffTime:toDaySummary:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation appsForDay:withDrainSummary:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation coalesce]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation configure:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation dailyDrainInformationWithFullDayBreakdown:dynamicDayBreakdown:drainSummaries:screenOnTimes:screenOffTimes:screenTimesEndDate:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation days]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation dependencies]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation drainSummaries]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation dynamicDayBreakdown]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation fullDayBreakdown]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation responderService]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation result]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation run]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation screenOffTimes]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation screenOnTimes]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation screenTimesEndDate]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation screenTimesIndexForDay:bucketCount:endDate:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation setDays:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation setDrainSummaries:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation setDynamicDayBreakdown:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation setFullDayBreakdown:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation setResponderService:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation setScreenOffTimes:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation setScreenOnTimes:]
+ -[PLBatteryUIResponseTypeMergedDailyDrainInformation setScreenTimesEndDate:]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation .cxx_destruct]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation batteryLevels]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation chargingStateIntervals]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation coalesce]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation configure:]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation days]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation dependencies]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation endTime]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation hourlyChargingInformationWithBatteryLevels:chargingStateIntervals:endTime:]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation hoursWithBatteryLevels:firstIndex:windowStart:hasLevelData:]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation intervalsForDay:windowStart:]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation responderService]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation result]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation run]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation setBatteryLevels:]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation setChargingStateIntervals:]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation setDays:]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation setEndTime:]
+ -[PLBatteryUIResponseTypeMergedHourlyChargingInformation setResponderService:]
+ -[PLDisplayAgent displayALSEntryFromTelemetry:isDisplayX:]
+ -[PLDisplayAgent logEventForwardDisplayALSWithDate:isDisplayX:]
+ -[PLDisplayAgent logEventForwardDisplayALSWithOcclusionTrigger:]
+ -[PLEnergyIssuesService teardownOperatorDependancies]
+ -[PLXPCAgent handleHingeUsageNotificationWithPayload:]
+ -[PLXPCAgent hingeUsageXPCListener]
+ -[PLXPCAgent logHingeUsageToCA:]
+ -[PLXPCAgent setHingeUsageXPCListener:]
+ GCC_except_table139
+ GCC_except_table143
+ GCC_except_table172
+ GCC_except_table177
+ GCC_except_table190
+ GCC_except_table196
+ GCC_except_table202
+ GCC_except_table211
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
+ GCC_except_table36
+ GCC_except_table437
+ _OBJC_CLASS_$_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ _OBJC_CLASS_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ _OBJC_IVAR_$_PLBatteryAgent._lastFedDetails
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedDailyDrainInformation._days
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedDailyDrainInformation._drainSummaries
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedDailyDrainInformation._dynamicDayBreakdown
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedDailyDrainInformation._fullDayBreakdown
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedDailyDrainInformation._responderService
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedDailyDrainInformation._screenOffTimes
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedDailyDrainInformation._screenOnTimes
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedDailyDrainInformation._screenTimesEndDate
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation._batteryLevels
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation._chargingStateIntervals
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation._days
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation._endTime
+ _OBJC_IVAR_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation._responderService
+ _OBJC_IVAR_$_PLXPCAgent._hingeUsageXPCListener
+ _OBJC_METACLASS_$_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ _OBJC_METACLASS_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ _PLBatteryAgentIntegerFromLowBatteryLogValue
+ _PLBatteryAgentRealFromLowBatteryLogValue
+ _PLBatteryAgentSecondsFromLowBatteryLogDuration
+ _PLBatteryAgentSplitPerDisplayValue
+ _PLBatteryAgentSplitPerDisplayValue.once
+ _PLBatteryAgentSplitPerDisplayValue.regex
+ _PLBatteryUsageUIKeyForRequest
+ __OBJC_$_INSTANCE_METHODS_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_$_INSTANCE_METHODS_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ __OBJC_$_INSTANCE_VARIABLES_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_$_INSTANCE_VARIABLES_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ __OBJC_$_PROP_LIST_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_$_PROP_LIST_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ __OBJC_CLASS_PROTOCOLS_$_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_CLASS_PROTOCOLS_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ __OBJC_CLASS_RO_$_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_CLASS_RO_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ __OBJC_METACLASS_RO_$_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_METACLASS_RO_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ ___32-[PLXPCAgent logHingeUsageToCA:]_block_invoke
+ ___44-[PLBatteryAgent logFedDetailsToCA:forPort:]_block_invoke
+ ___47+[PLUtilities stringContainsControlCharacters:]_block_invoke
+ ___49+[PLUtilities isValidBatteryUIRequestingService:]_block_invoke
+ ___56-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLogString:]_block_invoke
+ ___56-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLogString:]_block_invoke_2
+ ___56-[PLBatteryUIResponderService plistSafeResultDictionary]_block_invoke
+ ___56-[PLBatteryUIResponderService plistSafeResultDictionary]_block_invoke_2
+ ___63-[PLDisplayAgent handleBrightnessClientNotification:withValue:]_block_invoke_3
+ ___73-[PLBatteryUIResponseTypeBatteryBreakdown applyStaticNameTransformation:]_block_invoke
+ ___84-[PLBatteryAgent logEventPointBatteryShutdownWithRawData:packID:systemShutdownData:]_block_invoke_3
+ ___86-[PLBatteryUIResponseTypeMergedHourlyChargingInformation intervalsForDay:windowStart:]_block_invoke
+ ___PLBatteryAgentSplitPerDisplayValue_block_invoke
+ _applyStaticNameTransformation:.recapBundleIDs
+ _applyStaticNameTransformation:.recapOnce
+ _applyStaticNameTransformationsWithEnergyEntries:.recapBundleIDs
+ _applyStaticNameTransformationsWithEnergyEntries:.recapOnce
+ _closedir
+ _dirfd
+ _fcopyfile
+ _fdopendir
+ _fstat
+ _isValidBatteryUIRequestingService:.disallowedCharacters
+ _isValidBatteryUIRequestingService:.onceToken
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
+ _openat
+ _parsedCPMSKeysFromLowBatteryLogString:.kvRegex
+ _parsedCPMSKeysFromLowBatteryLogString:.once
+ _readdir
+ _stringContainsControlCharacters:.controlCharacters
+ _stringContainsControlCharacters:.onceToken
+ _unlinkat
- -[PLBatteryAgent parsedCPMSKeysFromLowBatteryLog]
- GCC_except_table138
- GCC_except_table169
- GCC_except_table170
- GCC_except_table18
- GCC_except_table188
- GCC_except_table195
- GCC_except_table200
- GCC_except_table203
- GCC_except_table25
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
- GCC_except_table433
- GCC_except_table82
- ___49-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLog]_block_invoke
- ___49-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLog]_block_invoke_2
- ___block_descriptor_49_e8_32s40s_e5_v8?0ls32l8s40l8
- _parsedCPMSKeysFromLowBatteryLog.kvRegex
- _parsedCPMSKeysFromLowBatteryLog.once
CStrings:
+ "%@ recapsEnergy: %.3f, batteryPercent %.3f"
+ ":"
+ ": "
+ "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-"
+ "Awake Time"
+ "AwakeTime"
+ "CACHED"
+ "CBDisplayTelemetrySnapshot"
+ "CBOcclusionTelemetrySample"
+ "CBOcclusionTelemetryTrigger"
+ "Capacity"
+ "CoreMotion"
+ "CoreMotion::HingeUsage"
+ "Could not open source directory %@ for privileged copy, errno %d"
+ "DisplayX_ALS"
+ "Display_ALS"
+ "Error copying files from source path %@ to destination path %@"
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
+ "Marked fd %d as purgeable with label: '%@'"
+ "Merged Daily Drain Information: \"bui_25\" feature flag is disabled, skipping"
+ "Merged Daily Drain Information: %lu days"
+ "Merged Daily Drain Information: not enough breakdown information"
+ "Merged Hourly Charging Information: \"bui_25\" feature flag is disabled, skipping"
+ "Merged Hourly Charging Information: %lu days"
+ "Merged Hourly Charging Information: not enough battery level information"
+ "Object graph has control characters in a key, unsafe to serialize"
+ "Object graph has control characters in a string value, unsafe to serialize"
+ "Object graph has non-string key of class %{public}@, unsafe to serialize"
+ "PLBatteryUIAnomalousQualifierKey"
+ "PLBatteryUIAppRecapEnergyUsedKey"
+ "PLBatteryUIDailyDrainInformationKey"
+ "PLBatteryUIDrainToday"
+ "PLBatteryUIGraphChargingIntervalTypeKey"
+ "PLBatteryUIHourlyChargingInformationKey"
+ "PLBatteryUIHourlyChargingIntervalsKey"
+ "PLBatteryUIHourlyHasDataKey"
+ "PLBatteryUIHourlyIsChargingKey"
+ "PLBatteryUIHourlyIsCriticalKey"
+ "PLBatteryUIHourlyIsInterpolatedKey"
+ "PLBatteryUIHourlyIsLowPowerModeKey"
+ "PLBatteryUIHourlyLevelKey"
+ "PLBatteryUIHourlyLevelsKey"
+ "Partial Charge"
+ "PartialCharge"
+ "Power Assertions"
+ "PowerAssertions"
+ "Privileged copy could not create destination %s, errno %d"
+ "Privileged copy could not open source %s, errno %d"
+ "Privileged copy could not remove partial destination %s, errno %d"
+ "Privileged copy could not stat source %s, errno %d"
+ "Privileged copy of %s failed, errno %d"
+ "Privileged copy refusing non-regular source %s"
+ "Pushing FedDetails metrics for port %d to CA: %@"
+ "Refusing privileged copy to %@, errno %d"
+ "Refusing privileged copy to destination of unexpected class %{public}@"
+ "Refusing privileged copy to empty destination path"
+ "Rejecting requestingService containing disallowed characters"
+ "Rejecting requestingService of unexpected class %{public}@"
+ "Rejecting requestingService with invalid length %lu"
+ "Responder Service: omitting entry with unsafe key from plist"
+ "Responder Service: omitting entry with unsafe value from plist"
+ "Responder Service: omitting non-string key from plist"
+ "Screen Brightness"
+ "ScreenBrightness"
+ "ScreenBrightnessX"
+ "SiriRecap"
+ "Standby Time"
+ "StandbyTime"
+ "TotalCloses"
+ "TotalOpens"
+ "Treating object graph nested deeper than %d levels as unsafe to serialize"
+ "UNUSABLE"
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
+ "campo"
+ "colorALSMask"
+ "colorX_1"
+ "colorX_14"
+ "colorY_1"
+ "colorY_14"
+ "colorZ_1"
+ "colorZ_14"
+ "com.apple.ExclavesInferenceProvider"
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
+ "logEventBackwardWifiProperties: needModelPower=%{public}d metricd=%{public}d device=%{public}d"
+ "lux_1"
+ "lux_11"
+ "lux_14"
+ "totalExpertsLoadedCount"
+ "triggerTime"
+ "triggers"
+ "trustedALS"
+ "wifi properties: count=%{public}lu hasInstantTs=%{public}d hasCachedTs=%{public}d hasInstantPM=%{public}d hasInstantMPC=%{public}d"
- "1946944"
- "BatteryLife"
- "No wifi properties"
- "V68 SW"
```
