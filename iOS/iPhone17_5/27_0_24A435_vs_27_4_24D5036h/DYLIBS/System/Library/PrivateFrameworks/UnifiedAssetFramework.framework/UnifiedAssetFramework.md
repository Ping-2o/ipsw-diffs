## UnifiedAssetFramework

> `/System/Library/PrivateFrameworks/UnifiedAssetFramework.framework/UnifiedAssetFramework`

```diff

-3600.77.1.0.0
-  __TEXT.__text: 0x77d94
-  __TEXT.__objc_methlist: 0x36d8
-  __TEXT.__const: 0x190
+3615.3.1.0.0
+  __TEXT.__text: 0x77b08
+  __TEXT.__objc_methlist: 0x3708
+  __TEXT.__const: 0x198
   __TEXT.__constg_swiftt: 0x48
   __TEXT.__swift5_typeref: 0x67
   __TEXT.__swift5_reflstr: 0x9
   __TEXT.__swift5_fieldmd: 0x1c
-  __TEXT.__cstring: 0xb871
-  __TEXT.__oslogstring: 0xee16
+  __TEXT.__cstring: 0xb924
+  __TEXT.__oslogstring: 0xf225
   __TEXT.__swift5_types: 0x4
-  __TEXT.__gcc_except_tab: 0xe08
-  __TEXT.__unwind_info: 0x1200
+  __TEXT.__gcc_except_tab: 0xe0c
+  __TEXT.__unwind_info: 0x1250
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1d10
-  __DATA_CONST.__objc_classlist: 0x1b8
+  __DATA_CONST.__const: 0x1d38
+  __DATA_CONST.__objc_classlist: 0x1b0
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x26b0
+  __DATA_CONST.__objc_selrefs: 0x2680
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0xf0
-  __DATA_CONST.__objc_arraydata: 0x130
-  __DATA_CONST.__got: 0x5c0
-  __AUTH_CONST.__const: 0x5c8
-  __AUTH_CONST.__cfstring: 0x51c0
-  __AUTH_CONST.__objc_const: 0x46c0
+  __DATA_CONST.__objc_arraydata: 0x128
+  __DATA_CONST.__got: 0x550
+  __AUTH_CONST.__const: 0x608
+  __AUTH_CONST.__cfstring: 0x56a0
+  __AUTH_CONST.__objc_const: 0x4660
   __AUTH_CONST.__objc_arrayobj: 0x90
-  __AUTH_CONST.__objc_intobj: 0x228
+  __AUTH_CONST.__objc_intobj: 0x1f8
   __AUTH_CONST.__objc_dictobj: 0x50
-  __AUTH_CONST.__auth_got: 0x890
-  __AUTH.__objc_data: 0x6b0
-  __AUTH.__data: 0xc8
-  __DATA.__objc_ivar: 0x320
-  __DATA.__data: 0x2c0
-  __DATA.__bss: 0x38
+  __AUTH_CONST.__auth_got: 0x8a0
+  __AUTH.__objc_data: 0x98
+  __DATA.__objc_ivar: 0x324
+  __DATA.__data: 0x298
+  __DATA.__bss: 0x40
   __DATA.__common: 0x8
-  __DATA_DIRTY.__objc_data: 0xa50
-  __DATA_DIRTY.__bss: 0x250
+  __DATA_DIRTY.__objc_data: 0x1018
+  __DATA_DIRTY.__data: 0xc8
+  __DATA_DIRTY.__bss: 0x278
   __DATA_DIRTY.__common: 0x68
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 33DC818B-CA6C-3908-BC04-7772266CF4D3
-  Functions: 1460
-  Symbols:   2770
-  CStrings:  2119
+  UUID: 3E116DC6-3512-3BB6-90C8-A35E440139F0
+  Functions: 1469
+  Symbols:   2763
+  CStrings:  2168
 
Symbols:
+ +[UAFAssetOriginReport absentAttributesForEntry:]
+ +[UAFAutoAssetManager getDownloadStatusesFromAssetSetUsages:configurationManager:]
+ +[UAFAutoAssetManager listenForEliminates:updateHandler:]
+ +[UAFAutoAssetManager populateAlterTelemetry:status:addedSpecifiers:removedSpecifiers:]
+ +[UAFAutoAssetManager registerNotification:queue:updateHandler:]
+ +[UAFAutoAssetManager shouldEmitAlterForPSUSStatus:]
+ +[UAFAutoBugCapture captureWithType:subType:context:logCategory:pid:]
+ +[UAFAutoBugCapture captureWithType:subType:context:logCategory:pid:withSDRDiagnosticReporter:]
+ +[UAFCommonUtilities acquireRunningBoardAssertion:]
+ +[UAFCommonUtilities nameForPid:]
+ +[UAFCommonUtilities pathFromRealpath:]
+ +[UAFCommonUtilities releaseRunningBoardAssertion:]
+ +[UAFCommonUtilities urlFromRealpath:]
+ +[UAFInstrumentationProvider _emitAssetDailyStatusEvent:atomicInstanceMetadata:entries:assetOriginReport:assetSetDailyStatusEventType:error:]
+ +[UAFInstrumentationProvider logUAFAssetSetDailyStatus:atomicInstanceMetadata:entries:assetOriginReport:assetSetDailyStatusEventType:error:]
+ +[UAFSubscriptionStoreManager _reportsDatabaseFailuresInProcess:]
+ +[UAFSubscriptionStoreManager _reportsDatabaseFailures]
+ -[UAFAssetOriginReport _logSummaryForTotal:unrecorded:partial:]
+ -[UAFAssetSetManager downloadStatusesForSubscribers:]
+ -[UAFOSEligibility isMainlandChina]
+ -[UAFSubscriptionStoreManager _enumerateSubscriptionsByName:user:usingBlock:]
+ -[UAFSubscriptionStoreManager _getAllSubscriptionsFlat:]
+ -[UAFSubscriptionStoreManager _readSystemConfigurationForKey:value:]
+ -[UAFSubscriptionStoreManager _reportCorruption:]
+ -[UAFSubscriptionStoreManager _reportFailedReset:error:]
+ -[UAFSubscriptionStoreManager _reportFailedWrite:]
+ -[UAFSubscriptionStoreManager _reportFailureToABC:context:]
+ -[UAFSubscriptionStoreManager _reportSkippedRows:]
+ GCC_except_table102
+ GCC_except_table104
+ GCC_except_table112
+ GCC_except_table118
+ GCC_except_table127
+ GCC_except_table134
+ GCC_except_table151
+ GCC_except_table44
+ GCC_except_table48
+ GCC_except_table55
+ GCC_except_table58
+ GCC_except_table62
+ GCC_except_table67
+ GCC_except_table74
+ GCC_except_table81
+ GCC_except_table85
+ _OBJC_CLASS_$_NSNull
+ _OBJC_IVAR_$_UAFOSEligibility._isMainlandChina
+ ___39+[UAFAutoAssetManager observeAssetSet:]_block_invoke_2
+ ___45-[UAFAssetSetSubscription expirationAsString]_block_invoke
+ ___53-[UAFAssetSetManager downloadStatusesForSubscribers:]_block_invoke
+ ___54+[UAFAutoAssetManager logAtomicInstance:name:entries:]_block_invoke_2
+ ___54-[UAFSubscriptionStoreManager _getSubscriptions:user:]_block_invoke
+ ___64+[UAFAutoAssetManager registerNotification:queue:updateHandler:]_block_invoke
+ ___64+[UAFCommonUtilities getISO8601Timestamp:withFractionalSeconds:]_block_invoke
+ ___66-[UAFSubscriptionStoreManager _getSubscriptionsAsDictionary:user:]_block_invoke
+ ___block_descriptor_40_e8_32s_e33_v16?0"UAFAssetSetSubscription"8ls32l8
+ _gReportedFailures
+ _objc_retain_x9
+ _realpath$DARWIN_EXTSN
+ _sysctl
- +[UAFAutoBugCapture captureWithType:subType:context:logCategory:]
- +[UAFAutoBugCapture captureWithType:subType:context:logCategory:withSDRDiagnosticReporter:]
- +[UAFBiomeInstrumenter _constructBiomeAssetSet:storeManager:]
- +[UAFBiomeInstrumenter _createBiomeAssetSet:withAssets:sourceType:]
- +[UAFBiomeInstrumenter _getAssetOriginType:]
- +[UAFBiomeInstrumenter _getAssetSource:]
- +[UAFBiomeInstrumenter _getBiomeAssetSetStatus:atomicInstanceMetadata:assetSetOriginReport:entries:errorCodes:]
- +[UAFBiomeInstrumenter _getBiomeEventDeviceMetadata]
- +[UAFBiomeInstrumenter _getBiomeStreamForAssetSetStatus:atomicInstanceMetadata:assetSetOriginReport:entries:errorCodes:assetSetDailyStatusEventType:]
- +[UAFBiomeInstrumenter _getBiomeStreamForScheduledDailyAssetStatus]
- +[UAFBiomeInstrumenter _getBiomeUAFAssetSet:atomicInstanceMetadata:assetSetOriginReport:entries:errorCodes:]
- +[UAFBiomeInstrumenter _getSubscriptionsStatus]
- +[UAFBiomeInstrumenter defaultDeviceId]
- +[UAFBiomeInstrumenter isBiomeAvailable]
- +[UAFBiomeInstrumenter logAlterFromAtomicInstance:sourceType:addedAssets:removedAssets:]
- +[UAFBiomeInstrumenter logAssetSetDownloadEvent:atomicInstanceMetadata:entries:errorCodes:assetOriginReport:assetSetDailyStatusEventType:]
- +[UAFBiomeInstrumenter logScheduledDailyAssetStatus]
- +[UAFCommonUtilities pathByResolvingSymlinksButKeepingPrivatePrefix:]
- +[UAFCommonUtilities urlByResolvingSymlinksButKeepingPrivatePrefix:]
- +[UAFInstrumentationProvider _emitAssetDailyStatusEvent:atomicInstanceMetadata:entries:assetOriginReport:assetSetDailyStatusEventType:]
- +[UAFInstrumentationProvider logUAFAssetSetDailyStatus:atomicInstanceMetadata:entries:assetOriginReport:assetSetDailyStatusEventType:]
- -[UAFSubscriptionStoreManager _getSubscriptionsAsDictionary:subscriptionsFor:]
- GCC_except_table101
- GCC_except_table107
- GCC_except_table111
- GCC_except_table120
- GCC_except_table149
- GCC_except_table37
- GCC_except_table41
- GCC_except_table46
- GCC_except_table49
- GCC_except_table52
- GCC_except_table54
- GCC_except_table71
- GCC_except_table75
- GCC_except_table77
- GCC_except_table96
- GCC_except_table99
- _OBJC_CLASS_$_BMAssetDeliveryDailyStatus
- _OBJC_CLASS_$_BMUAFAsset
- _OBJC_CLASS_$_BMUAFAssetSet
- _OBJC_CLASS_$_BMUAFAssetSetStatus
- _OBJC_CLASS_$_BMUAFAssetSetSubscription
- _OBJC_CLASS_$_BMUAFAssetSetUsage
- _OBJC_CLASS_$_BMUAFAssetSubscriberSubscriptions
- _OBJC_CLASS_$_BMUAFAssetUsageAlias
- _OBJC_CLASS_$_BMUAFAvailableAssetDailyStatus
- _OBJC_CLASS_$_BMUAFDeviceMetadata
- _OBJC_CLASS_$_BMUAFISOLocale
- _OBJC_CLASS_$_BMUAFMobileAssetDownloadErrorCodeFrequency
- _OBJC_CLASS_$_NSDateFormatter
- _OBJC_CLASS_$_NSLocale
- _OBJC_CLASS_$_UAFBiomeInstrumenter
- _OBJC_METACLASS_$_UAFBiomeInstrumenter
- __OBJC_$_CLASS_METHODS_UAFBiomeInstrumenter
- __OBJC_CLASS_RO_$_UAFBiomeInstrumenter
- __OBJC_METACLASS_RO_$_UAFBiomeInstrumenter
- ___39+[UAFBiomeInstrumenter defaultDeviceId]_block_invoke
- ___47+[UAFBiomeInstrumenter _getSubscriptionsStatus]_block_invoke
- ___54+[UAFAutoAssetManager listenForUpdates:updateHandler:]_block_invoke
- _kUAFABCAssetSourceUknownFailure
- _kUAFABCInstanceFailure
- _kUAFABCInstrumentationFailure
- _kUAFABCMissingAvailableOSBuildFailure
- _kUAFABCMissingDownloadedOSBuildFailure
- _objc_retain_x6
CStrings:
+ "%@ %@"
+ "%@ %ld"
+ "%s '%{public}@'/%{public}@: %lu of %lu entries have no origin attributes recorded"
+ "%s '%{public}@'/%{public}@: %lu of %lu entries incomplete, %lu of them recorded only in part"
+ "%s '%{public}@'/%{public}@: '%{public}@' has no origin attributes recorded: %{public}@"
+ "%s '%{public}@'/%{public}@: '%{public}@' recorded only in part, absent: %{public}@"
+ "%s Alter event suppressed for auto asset set %{public}@: instance not re-confirmed for the running OS, error %ld: %{public}@"
+ "%s Alter event will be emitted for auto asset set %{public}@: freshness could not be determined, error %ld: %{public}@"
+ "%s Alter event will be emitted for auto asset set %{public}@: instance is fresh for the running OS"
+ "%s Alter event will be emitted for auto asset set %{public}@: no freshness information"
+ "%s Binding current time to the fetch expired subscriptions query failed SQLite error: %d (%s, Extended: %d)"
+ "%s Could not enable fullfsync SQLite error: %d (%s, Extended: %d)"
+ "%s Could not find subscription '%{public}@' for subscriber '%{public}@', returning unknown status"
+ "%s Could not get subscriptions for subscriber '%{public}@': %{public}@"
+ "%s Error binding read SystemConfiguration key for '%{public}@' SQLite error: %d (%s, Extended: %d)"
+ "%s Error invalidating RB assertion: %{public}@"
+ "%s Failed to read subscription '%{public}@' for %{public}@"
+ "%s For asset set '%{public}@', input atomic instance '%{public}@' matches short term locker atomic instance '%{public}@', skipping"
+ "%s No country policy value found"
+ "%s Reading db version from DbVersion table failed SQLite error: %d (%s, Extended: %d)"
+ "%s Reporting failure to ABC.  Failure type: %@, subType: %@, context: %@, process: %@"
+ "%s Returning status unknown for subscribers: %{public}@ as the asset set usages are nil"
+ "%s Skipped %lu rows of Subscriptions that don't read while reading all subscriptions"
+ "%s Subscription '%{public}@' for subscriber '%{public}@' includes asset set '%{public}@' but no status for that set, returning unknown status"
+ "%s Unable to acquire RB assertion '%{public}@': %{public}@"
+ "%s lockedAtomicEntriesOriginReportSync returned nil for '%{public}@'/%{public}@: %{public}@"
+ "%s removeAllSubscriptions called without a prepared statement (read-only connection?)"
+ "%s removeAllSystemAssetSetUsages called without a prepared statement (read-only connection?)"
+ "%s removeAllUsers called without a prepared statement (read-only connection?)"
+ "%s routing to V2 download event for assetSet=%{public}@ eventType=%lu"
+ "%s sysctl returned %d %d:%s"
+ "(unnamed specifier)"
+ "+[UAFAutoAssetManager logAtomicInstance:name:entries:]_block_invoke_2"
+ "+[UAFAutoAssetManager observeAssetSet:]_block_invoke_2"
+ "+[UAFAutoAssetManager registerNotification:queue:updateHandler:]"
+ "+[UAFAutoAssetManager registerNotification:queue:updateHandler:]_block_invoke"
+ "+[UAFAutoAssetManager shouldEmitAlterForPSUSStatus:]"
+ "+[UAFAutoBugCapture captureWithType:subType:context:logCategory:pid:withSDRDiagnosticReporter:]"
+ "+[UAFCommonUtilities acquireRunningBoardAssertion:]"
+ "+[UAFCommonUtilities getISO8601Timestamp:withFractionalSeconds:]_block_invoke"
+ "+[UAFCommonUtilities nameForPid:]"
+ "+[UAFCommonUtilities releaseRunningBoardAssertion:]"
+ "+[UAFInstrumentationProvider _emitAssetDailyStatusEvent:atomicInstanceMetadata:entries:assetOriginReport:assetSetDailyStatusEventType:error:]"
+ "+[UAFInstrumentationProvider logUAFAssetSetDailyStatus:atomicInstanceMetadata:entries:assetOriginReport:assetSetDailyStatusEventType:error:]"
+ "-[UAFAssetOriginReport _logSummaryForTotal:unrecorded:partial:]"
+ "-[UAFAssetSetManager downloadStatusesForSubscribers:]_block_invoke"
+ "-[UAFOSEligibility _updateCountryPolicy:]"
+ "-[UAFSubscriptionStoreManager _enumerateSubscriptionsByName:user:usingBlock:]"
+ "-[UAFSubscriptionStoreManager _readSystemConfigurationForKey:value:]"
+ "-[UAFSubscriptionStoreManager _reportSkippedRows:]"
+ ":%@"
+ "EligibleAppleIntelligenceIsMainlandChina"
+ "LOCALE_ACW_SA"
+ "LOCALE_AFB_AE"
+ "LOCALE_AJP_JO"
+ "LOCALE_AJP_PS"
+ "LOCALE_APC_LB"
+ "LOCALE_APC_SY"
+ "LOCALE_ARS_SA"
+ "LOCALE_ARZ_EG"
+ "LOCALE_AZ_AZ"
+ "LOCALE_BE_BY"
+ "LOCALE_BG_BG"
+ "LOCALE_BN_IN"
+ "LOCALE_ET_EE"
+ "LOCALE_GU_IN"
+ "LOCALE_HI_LATN"
+ "LOCALE_IS_IS"
+ "LOCALE_KN_IN"
+ "LOCALE_ML_IN"
+ "LOCALE_MR_IN"
+ "LOCALE_PA_IN"
+ "LOCALE_SL_SI"
+ "LOCALE_SR_RS"
+ "LOCALE_TA_IN"
+ "LOCALE_TE_IN"
+ "LOCALE_UR_IN"
+ "LOCALE_UZ_UZ"
+ "OS_ELIGIBILITY_CONTEXT_COUNTRY_POLICY"
+ "PRAGMA fullfsync = ON"
+ "SELECT k0, k2, k4 FROM Subscriptions WHERE k3 <> 0.0 AND k3 < ?"
+ "SELECT k1 FROM Subscriptions WHERE k0 = ? AND k4 = ?"
+ "Subscriptions:%lu"
+ "UAF asset set lock"
+ "UAF.downloadStatusesForSubscribers"
+ "UAFAssetAccess"
+ "UAFAutoAssetManager.AtomicInstanceLogger"
+ "assetsubscriptiond"
+ "available-build"
+ "client"
+ "com.apple.MobileAsset.CN.Guardrail"
+ "corruption"
+ "downloaded-build"
+ "move"
+ "open"
+ "prepare"
+ "proxy"
+ "reset"
+ "reset failed"
+ "skipped rows"
+ "source"
+ "sub"
+ "subscriber"
+ "user"
+ "v16@?0@\"UAFAssetSetSubscription\"8"
- "%s Biome unavailable for %{public}@, aborting"
- "%s Captured device metadata for UAFAssetDailyStatusWithDeviceProperties event"
- "%s Could not get short term status for asset set %{public}@: %{public}@"
- "%s Emitting daily status scheduled event for asset set %{public}@"
- "%s Error binding read subscription for '%{public}@' SQLite error: %d (%s, Extended: %d)"
- "%s Failed to read subscription: %s"
- "%s Input atomic instance '%{public}@' for asset set '%{public}@' matches short term locker atomic instance '%{public}@', skipping"
- "%s MA Asset Origin Report asset source is unknown"
- "%s MA Asset Origin Report missing Available OS Build"
- "%s MA Asset Origin Report missing Downloaded OS Build"
- "%s Reading db version from DbVersion table failed"
- "%s Reporting failure to ABC.  Failure type: %@, subType: %@, context: %@"
- "%s Sending Biome event for %{public}@ assetSet=%{public}@"
- "%s Sending Biome event for assetSet=%{public}@"
- "%s Sending scheduled daily status Biome event"
- "%s UAFAssetOriginReport: lockedAtomicEntriesOriginReportSync returned nil for '%{public}@'/%{public}@: %{public}@"
- "%s Unexpected object type passed in assets set"
- "%s V1 versions of UAF Biome schemas unavailable, aborting"
- "%s assetSet=%{public}@ eventType=%lu entryCount=%lu errorCount=%lu"
- "%s assetSet=%{public}@ subscription=%{public}@ addedCount=%lu removedCount=%lu"
- "%s nil assetSetName for %{public}@, aborting"
- "%s routing to logAssetSetDownloadEvent for assetSet=%{public}@ eventType=%lu"
- "%s starting scheduled daily status logging"
- "+[UAFAutoAssetManager listenForUpdates:updateHandler:]"
- "+[UAFAutoAssetManager listenForUpdates:updateHandler:]_block_invoke"
- "+[UAFAutoAssetManager logAtomicInstance:name:entries:]_block_invoke"
- "+[UAFAutoBugCapture captureWithType:subType:context:logCategory:withSDRDiagnosticReporter:]"
- "+[UAFBiomeInstrumenter _constructBiomeAssetSet:storeManager:]"
- "+[UAFBiomeInstrumenter _createBiomeAssetSet:withAssets:sourceType:]"
- "+[UAFBiomeInstrumenter _getBiomeEventDeviceMetadata]"
- "+[UAFBiomeInstrumenter _getBiomeUAFAssetSet:atomicInstanceMetadata:assetSetOriginReport:entries:errorCodes:]"
- "+[UAFBiomeInstrumenter _getSubscriptionsStatus]_block_invoke"
- "+[UAFBiomeInstrumenter logAlterFromAtomicInstance:sourceType:addedAssets:removedAssets:]"
- "+[UAFBiomeInstrumenter logAssetSetDownloadEvent:atomicInstanceMetadata:entries:errorCodes:assetOriginReport:assetSetDailyStatusEventType:]"
- "+[UAFBiomeInstrumenter logScheduledDailyAssetStatus]"
- "+[UAFCommonUtilities getISO8601Timestamp:withFractionalSeconds:]"
- "+[UAFInstrumentationProvider _emitAssetDailyStatusEvent:atomicInstanceMetadata:entries:assetOriginReport:assetSetDailyStatusEventType:]"
- "+[UAFInstrumentationProvider logUAFAssetSetDailyStatus:atomicInstanceMetadata:entries:assetOriginReport:assetSetDailyStatusEventType:]"
- "-[UAFSubscriptionStoreManager _getAllSubscriptions:]"
- "-[UAFSubscriptionStoreManager _getSubscriptionsAsDictionary:subscriptionsFor:]"
- "-[UAFSubscriptionStoreManager getSystemConfigurationForKey:]_block_invoke"
- "-[UAFSubscriptionStoreManager setSystemConfigurationForKey:withValue:]"
- "AssetSource is reported Unknown by MA"
- "AutoAsset Instance Missing Asset"
- "CAReportingAssetSet"
- "FactoryAlteredAssetSet"
- "FinishTaskUninterruptable"
- "Instrumentation Failure"
- "Missing Available OS Build in Asset Origin Report"
- "Missing Downloaded OS Build in Asset Origin Report"
- "PSUSAlteredAssetSet"
- "PersistedDeviceId"
- "SELECT k0, k2, k4 FROM Subscriptions WHERE k3 <> 0.0 AND datetime(k3, 'unixepoch') < datetime('now')"
- "SELECT k2 FROM Subscriptions WHERE k0 = ? AND k4 = ?"
- "com.apple.common"
- "yyyy-MM-dd'T'HH:mm:ss"
```
