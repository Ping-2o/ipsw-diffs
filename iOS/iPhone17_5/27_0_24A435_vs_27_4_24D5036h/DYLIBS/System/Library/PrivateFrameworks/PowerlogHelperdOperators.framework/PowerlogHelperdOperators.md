## PowerlogHelperdOperators

> `/System/Library/PrivateFrameworks/PowerlogHelperdOperators.framework/PowerlogHelperdOperators`

```diff

-3486.2.4.0.0
-  __TEXT.__text: 0x1e6bb8
-  __TEXT.__objc_methlist: 0x111c8
-  __TEXT.__const: 0x700
-  __TEXT.__cstring: 0x2694b
-  __TEXT.__oslogstring: 0x15b6e
-  __TEXT.__gcc_except_tab: 0x2598
+3486.80.16.0.0
+  __TEXT.__text: 0x1f01e0
+  __TEXT.__objc_methlist: 0x11648
+  __TEXT.__const: 0x730
+  __TEXT.__cstring: 0x273fc
+  __TEXT.__oslogstring: 0x16bf2
+  __TEXT.__gcc_except_tab: 0x25e4
   __TEXT.__ustring: 0x10
-  __TEXT.__unwind_info: 0x3c58
+  __TEXT.__unwind_info: 0x3db0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x4580
-  __DATA_CONST.__objc_classlist: 0x3a0
+  __DATA_CONST.__const: 0x4670
+  __DATA_CONST.__objc_classlist: 0x3b8
   __DATA_CONST.__objc_nlclslist: 0x108
   __DATA_CONST.__objc_protolist: 0x70
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0xb208
+  __DATA_CONST.__objc_selrefs: 0xb498
   __DATA_CONST.__objc_protorefs: 0x8
-  __DATA_CONST.__objc_superrefs: 0x2d8
-  __DATA_CONST.__objc_arraydata: 0x163c8
-  __DATA_CONST.__got: 0xf80
-  __AUTH_CONST.__const: 0x1a40
-  __AUTH_CONST.__cfstring: 0x33f80
-  __AUTH_CONST.__objc_const: 0x168c0
+  __DATA_CONST.__objc_superrefs: 0x2e0
+  __DATA_CONST.__objc_arraydata: 0x165e0
+  __DATA_CONST.__got: 0xf98
+  __AUTH_CONST.__const: 0x1b40
+  __AUTH_CONST.__cfstring: 0x34ea0
+  __AUTH_CONST.__objc_const: 0x16fc0
   __AUTH_CONST.__weak_auth_got: 0x18
-  __AUTH_CONST.__objc_intobj: 0x28c8
-  __AUTH_CONST.__objc_dictobj: 0x3ac0
-  __AUTH_CONST.__objc_doubleobj: 0xb90
-  __AUTH_CONST.__objc_arrayobj: 0x2fa0
-  __AUTH_CONST.__auth_got: 0xe00
-  __AUTH.__objc_data: 0xbe0
-  __DATA.__objc_ivar: 0x16c8
+  __AUTH_CONST.__objc_intobj: 0x29d0
+  __AUTH_CONST.__objc_dictobj: 0x3c00
+  __AUTH_CONST.__objc_doubleobj: 0xc10
+  __AUTH_CONST.__objc_arrayobj: 0x30c0
+  __AUTH_CONST.__auth_got: 0xe50
+  __AUTH.__objc_data: 0xca8
+  __DATA.__objc_ivar: 0x1728
   __DATA.__data: 0x580
-  __DATA.__bss: 0x20b8
+  __DATA.__bss: 0x2108
   __DATA.__common: 0x74
-  __DATA_DIRTY.__objc_data: 0x1860
+  __DATA_DIRTY.__objc_data: 0x1888
   __DATA_DIRTY.__data: 0x10
-  __DATA_DIRTY.__bss: 0x3b8
+  __DATA_DIRTY.__bss: 0x3c0
   __DATA_DIRTY.__common: 0x8
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreLocation.framework/CoreLocation

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  UUID: C81612F9-1420-3553-ABBF-E2B45074EA09
-  Functions: 8831
-  Symbols:   11942
-  CStrings:  9088
+  UUID: 44B110E5-18E6-3AF1-AEE8-BD230D8BD06A
+  Functions: 8986
+  Symbols:   12146
+  CStrings:  9274
 
Symbols:
+ +[PLAggregateSummarizationService _chunkNormalizationPropertyMappings]
+ +[PLAppTimeService entryAggregateDefinitionDisplayUsage]
+ +[PLBatteryAgent meetsTLCNotificationConditionsWithChargingState:uisoc:]
+ +[PLDisplayAgent entryEventForwardDefinitionDisplayALS]
+ +[PLDisplayAgent entryEventForwardDefinitionDisplayXALS]
+ +[PLUrsaUtilities diagnosticExtensionIDsForProcess:]
+ +[PLUrsaUtilities generateTTRURLWithRadarParams:context:metadataPath:]
+ +[PLUrsaUtilities remoteDiagnosticParamsForProcess:]
+ +[PLUrsaUtilities writeMetadata:toDirectory:]
+ +[PLUtilities isPlistSafeObject:]
+ +[PLUtilities isPlistSafeObject:atDepth:]
+ +[PLUtilities isValidBatteryUIRequestingService:]
+ +[PLUtilities privilegedCopyFileNamed:fromDirectoryFd:toDirectoryFd:]
+ +[PLUtilities privilegedCopyItemsFromPath:toDirectory:]
+ +[PLUtilities stringContainsControlCharacters:]
+ +[PPSFileUtilities(APFS) markFileDescriptorAsPurgeable:urgency:startDate:]
+ -[PLAggregateSummarizationService getQueryForDisplayAPL:]
+ -[PLAppTimeService aggregateEntryKeyForDisplayUsage]
+ -[PLAppTimeService setAggregateEntryKeyForDisplayUsage:]
+ -[PLAppTimeService updateScreenOnTimeInDBForBundleId:withTime:withDate:forContext:]
+ -[PLBatteryAgent batteryPackCount]
+ -[PLBatteryAgent lastFedDetails]
+ -[PLBatteryAgent logFedDetailsToCA:forPort:]
+ -[PLBatteryAgent parsedAlertKeysFromLowBatteryLogString:]
+ -[PLBatteryAgent parsedCPMSKeysFromLowBatteryLogString:]
+ -[PLBatteryAgent setBatteryPackCount:]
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
+ -[PLCoalitionAgent buildPLEntryDiffForObject:withNewUsage:hasPrevSample:withStartDate:withEndDate:]
+ -[PLCoalitionAgent logOSMetrics:withNewUsage:hasPrevSample:]
+ -[PLCoalitionAgent shouldLogCoalitionObject:withNewUsage:hasPrevSample:]
+ -[PLCoalitionAgent shouldProcessCoalitionID:seenCoalitionIDs:]
+ -[PLDisplayAgent displayALSEntryFromTelemetry:isDisplayX:]
+ -[PLDisplayAgent logEventForwardDisplayALSWithDate:isDisplayX:]
+ -[PLDisplayAgent logEventForwardDisplayALSWithOcclusionTrigger:]
+ -[PLEnergyIssuesService teardownOperatorDependancies]
+ -[PLMetricsFormatterJSON addDisplayAPL:userData:forIndex:]
+ -[PLSleepWakeAgent kaIDMax]
+ -[PLSleepWakeAgent kaIDMin]
+ -[PLSleepWakeAgent setKaIDMax:]
+ -[PLSleepWakeAgent setKaIDMin:]
+ -[PLUrsaViolationContext .cxx_destruct]
+ -[PLUrsaViolationContext init]
+ -[PLUrsaViolationContext internalOnlyRule]
+ -[PLUrsaViolationContext issueType]
+ -[PLUrsaViolationContext mitigationsEnabled]
+ -[PLUrsaViolationContext procName]
+ -[PLUrsaViolationContext ruleID]
+ -[PLUrsaViolationContext setInternalOnlyRule:]
+ -[PLUrsaViolationContext setIssueType:]
+ -[PLUrsaViolationContext setMitigationsEnabled:]
+ -[PLUrsaViolationContext setProcName:]
+ -[PLUrsaViolationContext setRuleID:]
+ -[PLUrsaViolationContext setViolationTime:]
+ -[PLUrsaViolationContext violationTime]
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
+ GCC_except_table216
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
+ _NSTemporaryDirectory
+ _OBJC_CLASS_$_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ _OBJC_CLASS_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ _OBJC_CLASS_$_PLUrsaViolationContext
+ _OBJC_IVAR_$_PLAppTimeService._aggregateEntryKeyForDisplayUsage
+ _OBJC_IVAR_$_PLBatteryAgent._batteryPackCount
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
+ _OBJC_IVAR_$_PLMetricsFormatterJSON.appDisplayXAPLMapping
+ _OBJC_IVAR_$_PLSleepWakeAgent._kaIDMax
+ _OBJC_IVAR_$_PLSleepWakeAgent._kaIDMin
+ _OBJC_IVAR_$_PLUrsaViolationContext._internalOnlyRule
+ _OBJC_IVAR_$_PLUrsaViolationContext._issueType
+ _OBJC_IVAR_$_PLUrsaViolationContext._mitigationsEnabled
+ _OBJC_IVAR_$_PLUrsaViolationContext._procName
+ _OBJC_IVAR_$_PLUrsaViolationContext._ruleID
+ _OBJC_IVAR_$_PLUrsaViolationContext._violationTime
+ _OBJC_IVAR_$_PLXPCAgent._hingeUsageXPCListener
+ _OBJC_METACLASS_$_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ _OBJC_METACLASS_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ _OBJC_METACLASS_$_PLUrsaViolationContext
+ _PLBatteryAgentIntegerFromLowBatteryLogValue
+ _PLBatteryAgentRealFromLowBatteryLogValue
+ _PLBatteryAgentSecondsFromLowBatteryLogDuration
+ _PLBatteryAgentSplitPerDisplayValue
+ _PLBatteryAgentSplitPerDisplayValue.once
+ _PLBatteryAgentSplitPerDisplayValue.regex
+ _PLBatteryUsageUIKeyForRequest
+ __OBJC_$_INSTANCE_METHODS_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_$_INSTANCE_METHODS_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ __OBJC_$_INSTANCE_METHODS_PLUrsaViolationContext
+ __OBJC_$_INSTANCE_VARIABLES_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_$_INSTANCE_VARIABLES_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ __OBJC_$_INSTANCE_VARIABLES_PLUrsaViolationContext
+ __OBJC_$_PROP_LIST_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_$_PROP_LIST_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ __OBJC_$_PROP_LIST_PLUrsaViolationContext
+ __OBJC_CLASS_PROTOCOLS_$_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_CLASS_PROTOCOLS_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ __OBJC_CLASS_RO_$_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_CLASS_RO_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ __OBJC_CLASS_RO_$_PLUrsaViolationContext
+ __OBJC_METACLASS_RO_$_PLBatteryUIResponseTypeMergedDailyDrainInformation
+ __OBJC_METACLASS_RO_$_PLBatteryUIResponseTypeMergedHourlyChargingInformation
+ __OBJC_METACLASS_RO_$_PLUrsaViolationContext
+ ___32-[PLXPCAgent logHingeUsageToCA:]_block_invoke
+ ___44-[PLBatteryAgent logFedDetailsToCA:forPort:]_block_invoke
+ ___47+[PLUtilities stringContainsControlCharacters:]_block_invoke
+ ___49+[PLUtilities isValidBatteryUIRequestingService:]_block_invoke
+ ___52+[PLUrsaUtilities diagnosticExtensionIDsForProcess:]_block_invoke
+ ___52+[PLUrsaUtilities remoteDiagnosticParamsForProcess:]_block_invoke
+ ___56-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLogString:]_block_invoke
+ ___56-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLogString:]_block_invoke_2
+ ___56-[PLBatteryUIResponderService plistSafeResultDictionary]_block_invoke
+ ___56-[PLBatteryUIResponderService plistSafeResultDictionary]_block_invoke_2
+ ___57-[PLAggregateSummarizationService getQueryForDisplayAPL:]_block_invoke
+ ___63-[PLDisplayAgent handleBrightnessClientNotification:withValue:]_block_invoke_3
+ ___73-[PLBatteryUIResponseTypeBatteryBreakdown applyStaticNameTransformation:]_block_invoke
+ ___83-[PLAppTimeService updateScreenOnTimeInDBForBundleId:withTime:withDate:forContext:]_block_invoke
+ ___84-[PLBatteryAgent logEventPointBatteryShutdownWithRawData:packID:systemShutdownData:]_block_invoke_3
+ ___86-[PLBatteryUIResponseTypeMergedHourlyChargingInformation intervalsForDay:windowStart:]_block_invoke
+ ___PLBatteryAgentSplitPerDisplayValue_block_invoke
+ ___block_descriptor_41_e8_32s_e17_"NSArray"16?0d8ls32l8
+ _applyStaticNameTransformation:.recapBundleIDs
+ _applyStaticNameTransformation:.recapOnce
+ _applyStaticNameTransformationsWithEnergyEntries:.recapBundleIDs
+ _applyStaticNameTransformationsWithEnergyEntries:.recapOnce
+ _closedir
+ _diagnosticExtensionIDsForProcess:.mapping
+ _diagnosticExtensionIDsForProcess:.onceToken
+ _dirfd
+ _fcopyfile
+ _fdopendir
+ _fstat
+ _isValidBatteryUIRequestingService:.disallowedCharacters
+ _isValidBatteryUIRequestingService:.onceToken
+ _kPLAppTimeServiceAggregateNameDisplayID
+ _kPLAppTimeServiceAggregateNameDisplayID_block_invoke.classDebugEnabled
+ _kPLAppTimeServiceAggregateNameDisplayID_block_invoke.defaultOnce
+ _kPLAppTimeServiceAggregateNameDisplayID_block_invoke_2.classDebugEnabled
+ _kPLAppTimeServiceAggregateNameDisplayID_block_invoke_2.defaultOnce
+ _kPLAppTimeServiceAggregateNameDisplayUsage
+ _kPLBatteryAgentStringAwakeTime
+ _kPLBatteryAgentStringCapacity
+ _kPLBatteryAgentStringForegroundApplications
+ _kPLBatteryAgentStringForegroundApplicationsX
+ _kPLBatteryAgentStringHingeState
+ _kPLBatteryAgentStringPartialCharge
+ _kPLBatteryAgentStringPowerAssertions
+ _kPLBatteryAgentStringRamRedundancyComparisons
+ _kPLBatteryAgentStringRamRedundancyCorrected
+ _kPLBatteryAgentStringRamRedundancyInfo
+ _kPLBatteryAgentStringRamRedundancyLastBank
+ _kPLBatteryAgentStringRamRedundancyLastInfo
+ _kPLBatteryAgentStringRamRedundancyLastOffset
+ _kPLBatteryAgentStringRamRedundancyLastTimestamp
+ _kPLBatteryAgentStringRamRedundancyUncorrectable
+ _kPLBatteryAgentStringScreenBrightness
+ _kPLBatteryAgentStringScreenBrightnessX
+ _kPLBatteryAgentStringStandbyTime
+ _kPLBatteryAgentStringVoltageMV
+ _kPLDisplayAgentEventForwardNameDisplayALS
+ _kPLDisplayAgentEventForwardNameDisplayXALS
+ _normalizedProcessName
+ _openat
+ _parsedCPMSKeysFromLowBatteryLogString:.kvRegex
+ _parsedCPMSKeysFromLowBatteryLogString:.once
+ _readdir
+ _remoteDiagnosticParamsForProcess:.mapping
+ _remoteDiagnosticParamsForProcess:.onceToken
+ _stringContainsControlCharacters:.controlCharacters
+ _stringContainsControlCharacters:.onceToken
+ _unlinkat
+ _updateScreenOnTimeInDBForBundleId:withTime:withDate:forContext:.classDebugEnabled
+ _updateScreenOnTimeInDBForBundleId:withTime:withDate:forContext:.defaultOnce
- +[PLUrsaUtilities generateTTRURLWithRadarParams:procName:mitigationsEnabled:violationTime:metadataPath:issueType:]
- -[PLAggregateSummarizationService getQueryForDisplayAPL]
- -[PLBatteryAgent parsedCPMSKeysFromLowBatteryLog]
- -[PLCoalitionAgent buildPLEntryDiffForObject:withStartDate:withEndDate:]
- -[PLCoalitionAgent logCoalitionObjectDifference]
- -[PLCoalitionAgent logOSMetrics:]
- -[PLCoalitionAgent shouldLogCoalitionObject:]
- -[PLCoalitionDataObject hasPrevSample]
- -[PLCoalitionDataObject prevCoalResourceUsage]
- -[PLMetricsFormatterJSON addDisplayAPL:userData:]
- GCC_except_table138
- GCC_except_table169
- GCC_except_table170
- GCC_except_table173
- GCC_except_table18
- GCC_except_table188
- GCC_except_table195
- GCC_except_table200
- GCC_except_table203
- GCC_except_table219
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
- _OBJC_IVAR_$_PLCoalitionDataObject._hasPrevSample
- _OBJC_IVAR_$_PLCoalitionDataObject._prevCoalResourceUsage
- ___48-[PLCoalitionAgent logCoalitionObjectDifference]_block_invoke
- ___49-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLog]_block_invoke
- ___49-[PLBatteryAgent parsedCPMSKeysFromLowBatteryLog]_block_invoke_2
- ___56-[PLAggregateSummarizationService getQueryForDisplayAPL]_block_invoke
- ___block_descriptor_49_e8_32s40s_e5_v8?0ls32l8s40l8
- _kPLAppTimeServiceAggregateNameHasAudioUsage_block_invoke.classDebugEnabled
- _kPLAppTimeServiceAggregateNameHasAudioUsage_block_invoke.defaultOnce
- _kPLAppTimeServiceAggregateNameHasAudioUsage_block_invoke_2.classDebugEnabled
- _kPLAppTimeServiceAggregateNameHasAudioUsage_block_invoke_2.defaultOnce
- _logCoalitionObjectDifference.classDebugEnabled
- _logCoalitionObjectDifference.defaultOnce
- _parsedCPMSKeysFromLowBatteryLog.kvRegex
- _parsedCPMSKeysFromLowBatteryLog.once
CStrings:
+ "\n\nNOTE: This issue was caught by a detection rule that is enabled on internal builds only. Mitigations for this rule are not applied on customer devices."
+ "                           SELECT bundleID AS %@, SUM(%f * Frames * (%f*AvgRed + %f*AvgGreen + %f*AvgBlue))/SUM(Frames) %@, SUM(Frames) %@ FROM %@                            WHERE timestamp >= %f AND timestamp < %f                           GROUP BY %@;"
+ "\""
+ "$rulePolicy"
+ "%@ recapsEnergy: %.3f, batteryPercent %.3f"
+ "-[PLAppTimeService updateScreenOnTimeInDBForBundleId:withTime:withDate:forContext:]"
+ "2033894"
+ ":"
+ ": "
+ "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-"
+ "AccumSystemEffectiveTotalLoad"
+ "AccumSystemEffectiveTotalLoadCount"
+ "AccumulatedBatteryPower"
+ "AveragePictureLevelX"
+ "Awake Time"
+ "AwakeTime"
+ "BatteryPowerAccumulatorCount"
+ "CACHED"
+ "CBDisplayTelemetrySnapshot"
+ "CBOcclusionTelemetrySample"
+ "CBOcclusionTelemetryTrigger"
+ "Capacity"
+ "Chunk interval memory: average suspended memory is zero (sampleCount: %ld, peakBytes: %lu)"
+ "CoreMotion"
+ "CoreMotion::HingeUsage"
+ "Could not open source directory %@ for privileged copy, errno %d"
+ "DisplayID"
+ "DisplayUsage"
+ "DisplayXAPL"
+ "DisplayX_ALS"
+ "Display_ALS"
+ "Drop Box (Multi-device)"
+ "Error copying files from source path %@ to destination path %@"
+ "ExclavesInferenceProvider"
+ "ExtensionIdentifiers"
+ "Failed to mark fd %d as purgeable with label: '%@' (error %d = '%s')"
+ "FedCapabilityData"
+ "FedExtSrcCapProductID"
+ "FedExtSrcCapVendorID"
+ "FedMaxCurrent"
+ "FedMaxPower"
+ "FedMaxVoltage"
+ "FedWPDebugData"
+ "FedWPPolicyData"
+ "For bundleID '%@' and display ID %@, added foreground %@"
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
+ "HomeKitPrimaryResident"
+ "INSTANT"
+ "Kernel assertions entry: kaID=%llu, duration=%f, count=%zu"
+ "Marked fd %d as purgeable with label: '%@'"
+ "Merged Daily Drain Information: \"bui_25\" feature flag is disabled, skipping"
+ "Merged Daily Drain Information: %lu days"
+ "Merged Daily Drain Information: not enough breakdown information"
+ "Merged Hourly Charging Information: \"bui_25\" feature flag is disabled, skipping"
+ "Merged Hourly Charging Information: %lu days"
+ "Merged Hourly Charging Information: not enough battery level information"
+ "Nearby"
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
+ "PLDisplayAgent_EventBackward_APLStats"
+ "PLDisplayAgent_EventBackward_APLStatsX"
+ "PLUrsaUtilities: %{public}@ exists but is not a directory"
+ "PLUrsaUtilities: could not remove existing metadata at %{public}@, overwriting in place: %{public}@"
+ "PLUrsaUtilities: could not set permissions on %{public}@, continuing: %{public}@"
+ "PLUrsaUtilities: could not write metadata to %{public}@, falling back to %{public}@"
+ "PLUrsaUtilities: created directory at: %{public}@"
+ "PLUrsaUtilities: failed to create directory %{public}@: errno=%d (%{public}s) error=%{public}@"
+ "PLUrsaUtilities: failed to create metadata file URL in %{public}@"
+ "PLUrsaUtilities: failed to write metadata to %{public}@: errno=%d (%{public}s) error=%{public}@"
+ "PLUrsaUtilities: failed to write metadata to both %{public}@ and %{public}@"
+ "PLUrsaUtilities: invalid metadata directory"
+ "PLUrsaUtilities: nil violation context"
+ "PLUrsaUtilities: requesting diagnostic extensions %{public}@ for %{public}@"
+ "PLUrsaUtilities: requesting remote device diagnostics for %{public}@: %{public}@ (component %{public}@ -> %{public}@)"
+ "Partial Charge"
+ "PartialCharge"
+ "Power Assertions"
+ "PowerAssertions"
+ "PowerExceptions"
+ "Privileged copy could not create destination %s, errno %d"
+ "Privileged copy could not open source %s, errno %d"
+ "Privileged copy could not remove partial destination %s, errno %d"
+ "Privileged copy could not stat source %s, errno %d"
+ "Privileged copy of %s failed, errno %d"
+ "Privileged copy refusing non-regular source %s"
+ "Pushing FedDetails metrics for port %d to CA: %@"
+ "RamRedundancy"
+ "RamRedundancyComparisons"
+ "RamRedundancyCorrected"
+ "RamRedundancyInfo"
+ "RamRedundancyLastBank"
+ "RamRedundancyLastInfo"
+ "RamRedundancyLastOffset"
+ "RamRedundancyLastTimestamp"
+ "RamRedundancyUncorrectable"
+ "Received log files request from %d"
+ "Refusing privileged copy to %@, errno %d"
+ "Refusing privileged copy to destination of unexpected class %{public}@"
+ "Refusing privileged copy to empty destination path"
+ "Rejecting requestingService containing disallowed characters"
+ "Rejecting requestingService of unexpected class %{public}@"
+ "Rejecting requestingService with invalid length %lu"
+ "RemoteDeviceSelections"
+ "Responder Service: omitting entry with unsafe key from plist"
+ "Responder Service: omitting entry with unsafe value from plist"
+ "Responder Service: omitting non-string key from plist"
+ "Screen Brightness"
+ "ScreenBrightness"
+ "ScreenBrightnessX"
+ "SiriRecap"
+ "Standby Time"
+ "StandbyTime"
+ "SystemEffectiveTotalLoad"
+ "TotalCloses"
+ "TotalFrameCountX"
+ "TotalOpens"
+ "Treating object graph nested deeper than %d levels as unsafe to serialize"
+ "UNUSABLE"
+ "VoltageMV"
+ "Watch"
+ "Watch,Mac,iPad"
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
+ "adding timeDifference=%f for bundleID=%@ and displayID=%lu"
+ "campo"
+ "collected RamRedundancyInfo: %@"
+ "colorALSMask"
+ "colorX_1"
+ "colorX_14"
+ "colorY_1"
+ "colorY_14"
+ "colorZ_1"
+ "colorZ_14"
+ "com.apple.DiagnosticExtensions.IMDiagnosticExtension"
+ "com.apple.ExclavesInferenceProvider"
+ "com.apple.PhotoLibraryServices.PhotosDiagnostics"
+ "com.apple.conversationd"
+ "com.apple.power.battery.FedDetails"
+ "com.apple.power.camera.property9.activeDuration"
+ "com.apple.power.hingeUsage"
+ "conversationd"
+ "deferredmediad"
+ "devicesharingd"
+ "displayX_apl"
+ "embeddingTableResidentRatio"
+ "expertsLoadedDuringPromptCount"
+ "expertsLoadedFromCacheDuringPromptCount"
+ "expertsNeedingNANDLoadDuringPromptCount"
+ "expertsSwappedDuringPromptCount"
+ "generateTTRURL: called with issueType = %d, ruleID = %d, internalOnlyRule = %d"
+ "getSignpostMetricsWithStartDate returned launchDurations=%lu extendedLaunchDurations=%lu launchesTimeSeries=%lu bundleIDs(launchDurations)=%@"
+ "harmonyStrength"
+ "imagent"
+ "imdpersistence.imdpersistenceagent"
+ "imdpersistenceagent"
+ "internalOnlyRule"
+ "logEventBackwardWifiProperties: needModelPower=%{public}d metricd=%{public}d device=%{public}d"
+ "lux_1"
+ "lux_11"
+ "lux_14"
+ "ruleID"
+ "totalExpertsLoadedCount"
+ "triggerTime"
+ "triggers"
+ "trustedALS"
+ "wifi properties: count=%{public}lu hasInstantTs=%{public}d hasCachedTs=%{public}d hasInstantPM=%{public}d hasInstantMPC=%{public}d"
- "                           SELECT bundleID AS %@, SUM(%f * Frames * (%f*AvgRed + %f*AvgGreen + %f*AvgBlue))/SUM(Frames) %@, SUM(Frames) %@ FROM PLDisplayAgent_EventBackward_APLStats                           WHERE timestamp >= %f AND timestamp < %f                           GROUP BY %@;"
- "-[PLCoalitionAgent logCoalitionObjectDifference]"
- "1946944"
- "BatteryLife"
- "Kernel assertions entry: paID=%llu, duration=%f, count=%zu"
- "No wifi properties"
- "PLUrsaUtilities: created Ursa directory at: %{public}@"
- "PLUrsaUtilities: failed to create Ursa directory: %{public}@"
- "PLUrsaUtilities: failed to create metadata file URL"
- "PLUrsaUtilities: failed to create metadata file with permissions"
- "Received log files request from %d, %@"
- "V68 SW"
- "generateTTRURL: called with issueType = %d"
- "self.lastCoalitionObjectDictionary=%@"
```
