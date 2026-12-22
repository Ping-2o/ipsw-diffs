## PowerlogCore

> `/System/Library/PrivateFrameworks/PowerlogCore.framework/PowerlogCore`

```diff

-3486.2.4.0.0
-  __TEXT.__text: 0xe8af4
-  __TEXT.__objc_methlist: 0x97a8
-  __TEXT.__const: 0x1c38
-  __TEXT.__cstring: 0x4387e
-  __TEXT.__oslogstring: 0x8a24
-  __TEXT.__gcc_except_tab: 0x2a38
-  __TEXT.__unwind_info: 0x3108
+3486.80.16.0.0
+  __TEXT.__text: 0xebe54
+  __TEXT.__objc_methlist: 0x98c8
+  __TEXT.__const: 0x1ca8
+  __TEXT.__cstring: 0x43f85
+  __TEXT.__oslogstring: 0x9593
+  __TEXT.__gcc_except_tab: 0x2a58
+  __TEXT.__unwind_info: 0x31c8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2600
+  __DATA_CONST.__const: 0x2668
   __DATA_CONST.__objc_classlist: 0x378
   __DATA_CONST.__objc_nlclslist: 0x80
   __DATA_CONST.__objc_catlist: 0x28
   __DATA_CONST.__objc_protolist: 0x60
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x59a0
+  __DATA_CONST.__objc_selrefs: 0x5a60
   __DATA_CONST.__objc_protorefs: 0x20
   __DATA_CONST.__objc_superrefs: 0x2d0
-  __DATA_CONST.__objc_arraydata: 0x45e58
-  __DATA_CONST.__got: 0x7e8
-  __AUTH_CONST.__const: 0x2540
-  __AUTH_CONST.__cfstring: 0x6cf60
-  __AUTH_CONST.__objc_const: 0xaa30
+  __DATA_CONST.__objc_arraydata: 0x466e8
+  __DATA_CONST.__got: 0x7e0
+  __AUTH_CONST.__const: 0x25c0
+  __AUTH_CONST.__cfstring: 0x6dcc0
+  __AUTH_CONST.__objc_const: 0xaa60
   __AUTH_CONST.__weak_auth_got: 0x10
-  __AUTH_CONST.__objc_intobj: 0x4cb0
+  __AUTH_CONST.__objc_intobj: 0x4ce0
   __AUTH_CONST.__objc_doubleobj: 0x14d0
   __AUTH_CONST.__objc_arrayobj: 0x1230
-  __AUTH_CONST.__objc_dictobj: 0xfcf8
-  __AUTH_CONST.__auth_got: 0xdc0
+  __AUTH_CONST.__objc_dictobj: 0xff50
+  __AUTH_CONST.__auth_got: 0xe28
   __AUTH.__objc_data: 0x460
-  __DATA.__objc_ivar: 0x7d0
+  __DATA.__objc_ivar: 0x7d4
   __DATA.__data: 0x4a0
-  __DATA.__bss: 0x1709
+  __DATA.__bss: 0x16f1
   __DATA.__common: 0x10
   __DATA_DIRTY.__objc_data: 0x1e50
   __DATA_DIRTY.__data: 0x28
-  __DATA_DIRTY.__bss: 0x1198
+  __DATA_DIRTY.__bss: 0x11e8
   __DATA_DIRTY.__common: 0x8
   - /System/Library/Frameworks/CloudKit.framework/CloudKit
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libsqlite3.dylib
   - /usr/lib/libsystemstats.dylib
   - /usr/lib/libz.1.dylib
-  UUID: 4B154782-9038-3F1C-A0C9-940A28992B34
-  Functions: 4953
-  Symbols:   7265
-  CStrings:  15273
+  UUID: 3160329E-6B3F-3E7E-BD19-CF48101516F1
+  Functions: 5029
+  Symbols:   7315
+  CStrings:  15429
 
Symbols:
+ +[PLDefaults(Submission) addActiveTaskingRequest:]
+ +[PLDefaults(Submission) removeActiveTaskingRequest:]
+ +[PLDefaults(Submission) removeAllActiveTaskingRequests]
+ +[PLDefaults(Submission) setLastUploadDate:ForSubmitReason:]
+ +[PLGestaltUtilities isV68]
+ +[PLUtilities isPlistSafeObject:]
+ +[PLUtilities isPlistSafeObject:atDepth:]
+ +[PLUtilities isValidBatteryUIRequestingService:]
+ +[PLUtilities privilegedCopyFileNamed:fromDirectoryFd:toDirectoryFd:]
+ +[PLUtilities privilegedCopyItemsFromPath:toDirectory:]
+ +[PLUtilities stringContainsControlCharacters:]
+ +[PPSFileUtilities(APFS) markFileDescriptorAsPurgeable:urgency:startDate:]
+ -[PLCoreOperator enumerateOperatorsWithBlock:]
+ -[PLCoreOperator teardownOperatorDependancies]
+ -[PLCoreStorage backgroundProcessingResponder]
+ -[PLCoreStorage setBackgroundProcessingResponder:]
+ -[PLOperator teardownOperatorDependancies]
+ -[PLSubmissionConfig getSubmitReasonTypeToDefaultsKey]
+ -[PLSubmissionFilePLL declaredRetentionIsExactly24HoursForLegacyEntryKeyConfig:]
+ -[PLSubmissionFilePLL declaredRetentionIsExactly24HoursForTimeToLiveInDays:]
+ -[PLSubmissionFilePLL tableHas24HourRetention:]
+ -[PLSubmissionFilePLL trialsTaskingTrimCutoffForEndDate:]
+ -[PLSubmissionFilePLL trialsTaskingTrimFiltersForTables:beforeDate:]
+ -[PLSubmissions shouldNotifyTaskingReceivedAndCompletedForConfig:]
+ GCC_except_table103
+ GCC_except_table126
+ GCC_except_table131
+ GCC_except_table136
+ GCC_except_table147
+ GCC_except_table168
+ GCC_except_table177
+ GCC_except_table211
+ GCC_except_table36
+ GCC_except_table44
+ GCC_except_table64
+ GCC_except_table99
+ _OBJC_IVAR_$_PLCoreStorage._backgroundProcessingResponder
+ _OUTLINED_FUNCTION_15
+ _OUTLINED_FUNCTION_16
+ _PLCopyPrunedBackgroundProcessingLog
+ __OBJC_$_CLASS_METHODS_PLDefaults(Submission)
+ ___103-[PLEntryNotificationOperatorComposition initNotificationTimerWithWorkQueue:withMaxInterval:withBlock:]_block_invoke_2
+ ___27+[PLGestaltUtilities isV68]_block_invoke
+ ___46-[PLCoreOperator teardownOperatorDependancies]_block_invoke
+ ___47+[PLUtilities stringContainsControlCharacters:]_block_invoke
+ ___49+[PLUtilities isValidBatteryUIRequestingService:]_block_invoke
+ ___block_descriptor_48_e8_32s40s_e20_v16?0"PLOperator"8ls32l8s40l8
+ _closedir
+ _dirfd
+ _fchown
+ _fcopyfile
+ _fdopendir
+ _fstat
+ _geteuid
+ _getpwnam_r
+ _initNotificationTimerWithWorkQueue:withMaxInterval:withBlock:.onceToken
+ _isV68.onceToken
+ _isV68.ret
+ _isValidBatteryUIRequestingService:.disallowedCharacters
+ _isValidBatteryUIRequestingService:.onceToken
+ _openat
+ _readdir
+ _stringContainsControlCharacters:.controlCharacters
+ _stringContainsControlCharacters:.onceToken
+ _sysconf
+ _unlinkat
- -[PLCoreOperator initOperatorDependanciesWithBlock:]
- GCC_except_table106
- GCC_except_table125
- GCC_except_table130
- GCC_except_table135
- GCC_except_table138
- GCC_except_table146
- GCC_except_table167
- GCC_except_table169
- GCC_except_table203
- GCC_except_table73
- GCC_except_table98
- _NSFileOwnerAccountName
- __OBJC_$_CLASS_METHODS_PLDefaults
- ___41-[PLCoreStorage initOperatorDependancies]_block_invoke_6
- ___41-[PLCoreStorage initOperatorDependancies]_block_invoke_7
CStrings:
+ "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-"
+ "Abandoning '%@' task after %lu stalled retries with no progress..."
+ "AccumSystemEffectiveTotalLoad"
+ "AccumSystemEffectiveTotalLoadCount"
+ "AccumulatedBatteryPower"
+ "AggAngleCloses"
+ "AggAngleOpens"
+ "AggIntAngleCloses"
+ "AggIntAngleOpens"
+ "AppIntentsServices"
+ "AwakeTime"
+ "Background processing log not placed at destination '%{public}@': %{public}@"
+ "BackgroundProcessingLog"
+ "BatteryPowerAccumulatorCount"
+ "Capacity"
+ "ChunkDurationMins"
+ "Chunks"
+ "CollectionSummary"
+ "Could not open source directory %@ for privileged copy, errno %d"
+ "CumulativeDayMins"
+ "DisplayID"
+ "DistinctCategoryCount"
+ "DuetDiagnosticExtension"
+ "Error copying files from source path %@ to destination path %@"
+ "Failed to convert trials tasking trim window to monotonic time"
+ "Failed to copy background processing log into %@: %@"
+ "Failed to copy background processing log: %@"
+ "Failed to create a scratch directory for the background processing log: %{public}@"
+ "Failed to mark fd %d as purgeable with label: '%@' (error %d = '%s')"
+ "Failed to remove the background processing log scratch directory: %{public}@"
+ "FedCapabilityData"
+ "FedExtSrcCapProductID"
+ "FedExtSrcCapVendorID"
+ "FedMaxCurrent"
+ "FedMaxPower"
+ "FedMaxVoltage"
+ "FedWPDebugData"
+ "FedWPPolicyData"
+ "ForegroundApplications"
+ "ForegroundApplicationsX"
+ "HingeMetricsStartTime"
+ "HingeState"
+ "HingeUsage"
+ "IBLMNotificationDecision"
+ "Ignoring requested owner of unexpected class %{public}@"
+ "InternalOTA"
+ "InternalSafeguardOTA"
+ "IntervalStartDate"
+ "J510"
+ "J511"
+ "LiveRewindEnabled"
+ "Marked fd %d as purgeable with label: '%@'"
+ "MindPalace"
+ "MindPalaceEnabled"
+ "MitigationValue"
+ "Not applying requested ownership: fchown failed %{darwin.errno}d"
+ "Not applying requested ownership: fstat failed %{darwin.errno}d"
+ "Not applying requested ownership: open failed %{darwin.errno}d"
+ "Not applying requested ownership: passwd buffer allocation failed"
+ "Not applying requested ownership: unexpected file (mode 0%o links %u uid %u)"
+ "Not applying requested ownership: unknown user (rc %d)"
+ "NotificationDecision"
+ "Notify of powerlog tasking request received: %@"
+ "Object graph has control characters in a key, unsafe to serialize"
+ "Object graph has control characters in a string value, unsafe to serialize"
+ "Object graph has non-string key of class %{public}@, unsafe to serialize"
+ "PLAppTimeService_Aggregate_DisplayUsage"
+ "PLDefaults: Attempted to add duplicate tasking request: %@"
+ "PLDisplayAgent_EventForward_DisplayX_ALS"
+ "PLDisplayAgent_EventForward_Display_ALS"
+ "PLLastUploadDate"
+ "PLTaskingRequests"
+ "PPSSignpostControllerStalledRetryCount"
+ "PartialCharge"
+ "PowerAssertions"
+ "Powerlog tasking completed: %@"
+ "Powerlog tasking request received: %@"
+ "Powerlog tasking submit reason: (%d) %@"
+ "Privileged copy could not create destination %s, errno %d"
+ "Privileged copy could not open source %s, errno %d"
+ "Privileged copy could not remove partial destination %s, errno %d"
+ "Privileged copy could not stat source %s, errno %d"
+ "Privileged copy of %s failed, errno %d"
+ "Privileged copy refusing non-regular source %s"
+ "ProcessingBudgetHrs"
+ "RamRedundancyComparisons"
+ "RamRedundancyCorrected"
+ "RamRedundancyLastBank"
+ "RamRedundancyLastInfo"
+ "RamRedundancyLastOffset"
+ "RamRedundancyLastTimestamp"
+ "RamRedundancyUncorrectable"
+ "Received safe log file request from %d"
+ "Refusing privileged copy to %@, errno %d"
+ "Refusing privileged copy to destination of unexpected class %{public}@"
+ "Refusing privileged copy to empty destination path"
+ "Refusing submission request: destination path is missing or of unexpected class %{public}@"
+ "Refusing to copy the background processing log to the destination requested by %@"
+ "Rejecting requestingService containing disallowed characters"
+ "Rejecting requestingService of unexpected class %{public}@"
+ "Rejecting requestingService with invalid length %lu"
+ "RunDuration"
+ "ScreenBrightness"
+ "ScreenBrightnessX"
+ "Send notification of tasking completed (%@)"
+ "SignpostServiceMetrics"
+ "StandbyTime"
+ "Stop Powerlog Services"
+ "Submission file not placed at destination '%{public}@': %{public}@"
+ "Submission file not placed at destination '%{public}@': requested owner not applied"
+ "SystemEffectiveTotalLoad"
+ "TLCMitigation"
+ "TaskedOTA"
+ "TaskedUpgradeOTA"
+ "TotalCloses"
+ "TotalConversationMinutes"
+ "TotalConversationOnBatteryMinutes"
+ "TotalOpens"
+ "TotalSignpostCount"
+ "Treating object graph nested deeper than %d levels as unsafe to serialize"
+ "Trimming %lu trials tasking tables to 24h window (cutoff=%@)"
+ "Updated last upload date for %@"
+ "VoltageMV"
+ "WasRetry"
+ "bspw"
+ "ceH0"
+ "ceH2"
+ "ceHH"
+ "ceHL"
+ "ceHr"
+ "ceHy"
+ "ceHz"
+ "ceh4"
+ "ceh6"
+ "colorALSMask"
+ "colorX_1"
+ "colorX_14"
+ "colorY_1"
+ "colorY_14"
+ "colorZ_1"
+ "colorZ_14"
+ "com.apple.powerlog.tasking_completed"
+ "com.apple.powerlog.tasking_received"
+ "displayX_apl"
+ "embeddingTableMemoryCostKB"
+ "embeddingTableResidentRatio"
+ "expertsLoadedDuringPromptCount"
+ "expertsLoadedFromCacheDuringPromptCount"
+ "expertsNeedingNANDLoadDuringPromptCount"
+ "expertsSwappedDuringPromptCount"
+ "harmonyStrength"
+ "hspw"
+ "lux_1"
+ "lux_11"
+ "lux_14"
+ "target"
+ "teardownOperatorDependancies: nil workQueue for %@, skipping"
+ "teardownOperatorDependancies: timed out waiting for %lu operator(s): %{public}@"
+ "totalExpertsLoadedCount"
+ "triggers"
+ "trustedALS"
- "Error moving file %@"
- "Error setting attr %@"
- "Received safe log file request from %d, %@"
- "timestamp is NULL OR timestamp < %f"
- "timestamp is NULL OR timestamp < (SELECT max(timestamp) FROM 'PLConfigAgent_EventNone_Config' WHERE timestamp < %f)"
```
