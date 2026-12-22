## SymptomEvaluator

> `/System/Library/PrivateFrameworks/Symptoms.framework/Frameworks/SymptomEvaluator.framework/SymptomEvaluator`

```diff

-2394.0.4.0.0
-  __TEXT.__text: 0x2a1080
-  __TEXT.__objc_methlist: 0x18cf8
-  __TEXT.__cstring: 0x27970
-  __TEXT.__const: 0x1268
-  __TEXT.__oslogstring: 0x47eb5
-  __TEXT.__gcc_except_tab: 0x52c8
+2394.80.2.0.0
+  __TEXT.__text: 0x2a70b4
+  __TEXT.__objc_methlist: 0x19080
+  __TEXT.__cstring: 0x27db0
+  __TEXT.__const: 0x1308
+  __TEXT.__oslogstring: 0x48535
+  __TEXT.__gcc_except_tab: 0x543c
   __TEXT.__dlopen_cstrs: 0x56
   __TEXT.__swift5_typeref: 0x38d
   __TEXT.__swift5_capture: 0x518

   __TEXT.__swift_as_entry: 0x4c
   __TEXT.__swift_as_ret: 0x68
   __TEXT.__swift_as_cont: 0x78
-  __TEXT.evaluator_cfg: 0x6532
+  __TEXT.evaluator_cfg: 0x664b
   __TEXT.default_clp: 0x2fe0
-  __TEXT.symptoms_clp: 0x6000
+  __TEXT.symptoms_clp: 0x6010
   __TEXT.network_clp: 0x4bb0
   __TEXT.baseband_clp: 0xed50
   __TEXT.bb_MAV_clp: 0x89e0
   __TEXT.bb_INT_clp: 0x6d20
   __TEXT.modules_clp: 0x16e0
-  __TEXT.__unwind_info: 0x7ab0
+  __TEXT.__unwind_info: 0x7c30
   __TEXT.__eh_frame: 0x7d8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x7058
-  __DATA_CONST.__objc_classlist: 0x8b8
+  __DATA_CONST.__const: 0x7148
+  __DATA_CONST.__objc_classlist: 0x8c8
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x1c0
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0xd548
+  __DATA_CONST.__objc_selrefs: 0xd800
   __DATA_CONST.__objc_protorefs: 0x30
-  __DATA_CONST.__objc_superrefs: 0x5d8
+  __DATA_CONST.__objc_superrefs: 0x5f0
   __DATA_CONST.__objc_arraydata: 0x980
-  __DATA_CONST.__got: 0x10c0
-  __AUTH_CONST.__const: 0x3230
-  __AUTH_CONST.__cfstring: 0x1f560
-  __AUTH_CONST.__objc_const: 0x41b80
+  __DATA_CONST.__got: 0x10f0
+  __AUTH_CONST.__const: 0x3250
+  __AUTH_CONST.__cfstring: 0x1fd80
+  __AUTH_CONST.__objc_const: 0x42848
   __AUTH_CONST.__weak_auth_got: 0x10
   __AUTH_CONST.__objc_arrayobj: 0x1c8
   __AUTH_CONST.__objc_dictobj: 0xa00
-  __AUTH_CONST.__objc_intobj: 0x9f0
+  __AUTH_CONST.__objc_intobj: 0xa20
   __AUTH_CONST.__objc_doubleobj: 0x50
   __AUTH_CONST.__objc_floatobj: 0x30
-  __AUTH_CONST.__auth_got: 0x1790
-  __AUTH.__objc_data: 0x11c8
+  __AUTH_CONST.__auth_got: 0x17d0
+  __AUTH.__objc_data: 0xfe8
   __AUTH.__data: 0xc8
-  __DATA.__objc_ivar: 0x31b8
-  __DATA.__data: 0x1f20
+  __DATA.__objc_ivar: 0x321c
+  __DATA.__data: 0x1f30
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0xee8
-  __DATA.__common: 0xa8
-  __DATA_DIRTY.__objc_data: 0x4588
-  __DATA_DIRTY.__data: 0x1f0
-  __DATA_DIRTY.__bss: 0x18d0
-  __DATA_DIRTY.__common: 0x1a8
+  __DATA.__bss: 0xec8
+  __DATA.__common: 0xa0
+  __DATA_DIRTY.__objc_data: 0x4808
+  __DATA_DIRTY.__data: 0x200
+  __DATA_DIRTY.__bss: 0x1850
+  __DATA_DIRTY.__common: 0x1b0
   - /System/Library/Frameworks/CFNetwork.framework/CFNetwork
   - /System/Library/Frameworks/CoreData.framework/CoreData
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: FF80630D-377C-3039-A2A2-37E2C16B89FE
-  Functions: 12241
-  Symbols:   20044
-  CStrings:  12231
+  UUID: 84323904-3505-310A-931C-AA234029D4D1
+  Functions: 12360
+  Symbols:   20216
+  CStrings:  12307
 
Symbols:
+ +[NetworkAnalyticsEngine _armSustainedTimer:forValue:delaySecs:label:readUnderlying:setSustained:readSustained:]
+ +[NetworkAnalyticsEngine _clearSharedInstanceForTesting]
+ +[NetworkAnalyticsEngine _onDnsOutChangedTo:forRelay:]
+ +[NetworkAnalyticsEngine _onInternetDnsOutChangedTo:forRelay:]
+ +[NetworkAnalyticsEngine _sustainedDnsOutDelaySecsForTesting]
+ +[NetworkAnalyticsEngine _testDriveDnsOutForRelay:on:]
+ +[NetworkAnalyticsEngine _testDriveInternetDnsOutForRelay:on:]
+ +[NetworkAnalyticsEngine _testResetNetworkTunablesState]
+ +[NetworkAnalyticsEngine _testSetSustainedDnsOutDelaySecs:]
+ -[CanUseAppsCache removeEntryFor:state:]
+ -[CellFallbackHandler _dataStallRefreshSecsForTesting]
+ -[CellFallbackHandler _evaluateExploreEvict]
+ -[CellFallbackHandler _handleBundleAddedNotification:]
+ -[CellFallbackHandler _polledScoreSampleCountForTesting]
+ -[CellFallbackHandler _registerPolledFlowObserver]
+ -[CellFallbackHandler _setDataStallHandlerForTesting:]
+ -[CellFallbackHandler _setDataStallRefreshSecsForTesting:]
+ -[CellFallbackHandler _setDataStallTimeSecsForTesting:]
+ -[CellFallbackHandler _setExploreEvictDeltaBytesForTesting:]
+ -[CellFallbackHandler _setExploreEvictHoldMsecsForTesting:]
+ -[CellFallbackHandler _setExploreEvictTimeMsecsForTesting:]
+ -[CellFallbackHandler _unregisterPolledFlowObserver]
+ -[CellFallbackHandler descriptionTunablesExtended]
+ -[ConfigurationParams initWithUnderlyingDictionary:logHandle:]
+ -[NWActivityHandler openTelemetryExporter]
+ -[NWActivityHandler setOpenTelemetryExporter:]
+ -[NetworkAnalyticsEngine _configureNetworkParamsFromPrefs:]
+ -[NetworkAnalyticsEngine _elevateWiFiLoadedLqmOnFreshL2Evidence]
+ -[NetworkAnalyticsEngine _evalNetworkTunables:treatmentID:]
+ -[NetworkAnalyticsEngine _forgetWiFiL2Averages]
+ -[NetworkAnalyticsEngine _restoreElevatedWiFiLoadedLqm]
+ -[NetworkAnalyticsEngine _setRealTimeLqm:onInterfaceType:]
+ -[NetworkAnalyticsEngine _setTrialExperimentHandlerForTesting:]
+ -[NetworkAnalyticsEngine initTestInstanceWithQueue:]
+ -[NetworkAnalyticsEngine trialExperimentHandler]
+ -[NetworkStateRelay setSustainedInternetDnsOut:]
+ -[NetworkStateRelay sustainedInternetDnsOut]
+ -[NetworkTrialExperimentHandler .cxx_destruct]
+ -[NetworkTrialExperimentHandler initWithQueue:]
+ -[NetworkTrialExperimentHandler setTreatmentID:]
+ -[NetworkTrialExperimentHandler setTrialTunablesGeneralParams:]
+ -[NetworkTrialExperimentHandler subscribeToTrialUpdates]
+ -[NetworkTrialExperimentHandler treatmentID]
+ -[NetworkTrialExperimentHandler trialExperimentWithProjectIDHasBegun:namespaceName:factorName:treatmentID:trialConfiguration:]
+ -[NetworkTrialExperimentHandler trialExperimentWithProjectIDHasEnded:namespaceName:factorName:]
+ -[NetworkTrialExperimentHandler trialTunablesGeneralParams]
+ -[NetworkTrialExperimentHandler unsubscribeFromTrialUpdates]
+ -[OpenTelemetryExporter .cxx_destruct]
+ -[OpenTelemetryExporter URLSession:didReceiveChallenge:completionHandler:]
+ -[OpenTelemetryExporter _enqueueSpanBytes:serviceName:]
+ -[OpenTelemetryExporter _flushPendingSpans]
+ -[OpenTelemetryExporter _lookupTraceIDForActivityUUID:]
+ -[OpenTelemetryExporter _resolveTraceIDForActivityUUID:parent:]
+ -[OpenTelemetryExporter _sendPayload:retryCount:]
+ -[OpenTelemetryExporter activityTraceIDCache]
+ -[OpenTelemetryExporter clientAttributesCache]
+ -[OpenTelemetryExporter collectorURL]
+ -[OpenTelemetryExporter consecutiveFailures]
+ -[OpenTelemetryExporter dealloc]
+ -[OpenTelemetryExporter exportActivityEpilogue:externalUUID:externalParentUUID:]
+ -[OpenTelemetryExporter exportActivityStart:externalUUID:externalParentUUID:]
+ -[OpenTelemetryExporter exportFragmentWithUUID:fragmentType:attributes:]
+ -[OpenTelemetryExporter exportQueue]
+ -[OpenTelemetryExporter flushTimerSuspended]
+ -[OpenTelemetryExporter flushTimer]
+ -[OpenTelemetryExporter flush]
+ -[OpenTelemetryExporter grpcCollectorURL]
+ -[OpenTelemetryExporter initWithCollectorURL:teamKey:]
+ -[OpenTelemetryExporter isShutdown]
+ -[OpenTelemetryExporter lastFailureBackoffTime]
+ -[OpenTelemetryExporter pendingSpans]
+ -[OpenTelemetryExporter scopeBytes]
+ -[OpenTelemetryExporter setConsecutiveFailures:]
+ -[OpenTelemetryExporter setFlushTimer:]
+ -[OpenTelemetryExporter setFlushTimerSuspended:]
+ -[OpenTelemetryExporter setIsShutdown:]
+ -[OpenTelemetryExporter setLastFailureBackoffTime:]
+ -[OpenTelemetryExporter setSpanCounter:]
+ -[OpenTelemetryExporter shutdown]
+ -[OpenTelemetryExporter spanCounter]
+ -[OpenTelemetryExporter staticResourceAttributesBytes]
+ -[OpenTelemetryExporter teamKey]
+ -[OpenTelemetryExporter urlSession]
+ -[OpenTelemetryPendingSpan .cxx_destruct]
+ -[OpenTelemetryPendingSpan initWithSpanBytes:serviceName:]
+ -[OpenTelemetryPendingSpan serviceName]
+ -[OpenTelemetryPendingSpan spanBytes]
+ -[SymptomsCAObserver(XCTestFunctions) addDelegateForTesting:]
+ -[SymptomsCAObserver(XCTestFunctions) delegateCountForTesting]
+ GCC_except_table100
+ GCC_except_table116
+ GCC_except_table124
+ GCC_except_table132
+ GCC_except_table136
+ GCC_except_table140
+ GCC_except_table144
+ GCC_except_table152
+ GCC_except_table160
+ GCC_except_table168
+ GCC_except_table172
+ GCC_except_table173
+ GCC_except_table180
+ GCC_except_table184
+ GCC_except_table188
+ GCC_except_table192
+ GCC_except_table196
+ GCC_except_table200
+ GCC_except_table204
+ GCC_except_table212
+ GCC_except_table216
+ GCC_except_table220
+ GCC_except_table224
+ GCC_except_table228
+ GCC_except_table232
+ GCC_except_table236
+ GCC_except_table240
+ GCC_except_table244
+ GCC_except_table248
+ GCC_except_table252
+ GCC_except_table256
+ GCC_except_table268
+ GCC_except_table274
+ GCC_except_table275
+ GCC_except_table276
+ GCC_except_table279
+ GCC_except_table285
+ GCC_except_table286
+ GCC_except_table291
+ GCC_except_table299
+ GCC_except_table318
+ GCC_except_table322
+ GCC_except_table323
+ GCC_except_table327
+ GCC_except_table329
+ GCC_except_table330
+ GCC_except_table337
+ GCC_except_table338
+ GCC_except_table360
+ GCC_except_table364
+ GCC_except_table365
+ GCC_except_table366
+ GCC_except_table375
+ GCC_except_table379
+ GCC_except_table385
+ GCC_except_table424
+ GCC_except_table429
+ GCC_except_table433
+ GCC_except_table441
+ GCC_except_table452
+ GCC_except_table52
+ GCC_except_table72
+ GCC_except_table80
+ GCC_except_table89
+ GCC_except_table96
+ _CC_SHA256_Final
+ _CC_SHA256_Init
+ _CC_SHA256_Update
+ _NSURLAuthenticationMethodServerTrust
+ _OBJC_CLASS_$_NSCache
+ _OBJC_CLASS_$_NSURLComponents
+ _OBJC_CLASS_$_NSURLCredential
+ _OBJC_CLASS_$_NetworkTrialExperimentHandler
+ _OBJC_CLASS_$_OpenTelemetryExporter
+ _OBJC_CLASS_$_OpenTelemetryPendingSpan
+ _OBJC_IVAR_$_CellFallbackHandler.bundleAddedObserver
+ _OBJC_IVAR_$_CellFallbackHandler.dataStallRefreshPending
+ _OBJC_IVAR_$_CellFallbackHandler.exploreEvictDeltaBytes
+ _OBJC_IVAR_$_CellFallbackHandler.exploreEvictHoldMsecs
+ _OBJC_IVAR_$_CellFallbackHandler.exploreEvictTimeMsecs
+ _OBJC_IVAR_$_CellFallbackHandler.exploreEvictUsageMarker
+ _OBJC_IVAR_$_NWActivityHandler._openTelemetryExporter
+ _OBJC_IVAR_$_NetworkAnalyticsEngine._registeredWithCTShim
+ _OBJC_IVAR_$_NetworkAnalyticsEngine._trialExperimentHandler
+ _OBJC_IVAR_$_NetworkAnalyticsEngine.wifiL2ElevationRetried
+ _OBJC_IVAR_$_NetworkStateRelay._sustainedInternetDnsOut
+ _OBJC_IVAR_$_NetworkTrialExperimentHandler._treatmentID
+ _OBJC_IVAR_$_NetworkTrialExperimentHandler._trialManager
+ _OBJC_IVAR_$_NetworkTrialExperimentHandler._trialTunablesGeneralParams
+ _OBJC_IVAR_$_OpenTelemetryExporter._activityTraceIDCache
+ _OBJC_IVAR_$_OpenTelemetryExporter._clientAttributesCache
+ _OBJC_IVAR_$_OpenTelemetryExporter._collectorURL
+ _OBJC_IVAR_$_OpenTelemetryExporter._consecutiveFailures
+ _OBJC_IVAR_$_OpenTelemetryExporter._exportQueue
+ _OBJC_IVAR_$_OpenTelemetryExporter._flushTimer
+ _OBJC_IVAR_$_OpenTelemetryExporter._flushTimerSuspended
+ _OBJC_IVAR_$_OpenTelemetryExporter._grpcCollectorURL
+ _OBJC_IVAR_$_OpenTelemetryExporter._isShutdown
+ _OBJC_IVAR_$_OpenTelemetryExporter._lastFailureBackoffTime
+ _OBJC_IVAR_$_OpenTelemetryExporter._pendingSpans
+ _OBJC_IVAR_$_OpenTelemetryExporter._scopeBytes
+ _OBJC_IVAR_$_OpenTelemetryExporter._spanCounter
+ _OBJC_IVAR_$_OpenTelemetryExporter._staticResourceAttributesBytes
+ _OBJC_IVAR_$_OpenTelemetryExporter._teamKey
+ _OBJC_IVAR_$_OpenTelemetryExporter._urlSession
+ _OBJC_IVAR_$_OpenTelemetryPendingSpan._serviceName
+ _OBJC_IVAR_$_OpenTelemetryPendingSpan._spanBytes
+ _OBJC_METACLASS_$_NetworkTrialExperimentHandler
+ _OBJC_METACLASS_$_OpenTelemetryExporter
+ _OBJC_METACLASS_$_OpenTelemetryPendingSpan
+ _SFGetStandardQueue.SFTargetQueueMetrics
+ __NWActivityAnonymizeUUID
+ __OBJC_$_INSTANCE_METHODS_NetworkTrialExperimentHandler
+ __OBJC_$_INSTANCE_METHODS_OpenTelemetryExporter
+ __OBJC_$_INSTANCE_METHODS_OpenTelemetryPendingSpan
+ __OBJC_$_INSTANCE_METHODS_SymptomsCAObserver(XCTestFunctions)
+ __OBJC_$_INSTANCE_VARIABLES_NetworkTrialExperimentHandler
+ __OBJC_$_INSTANCE_VARIABLES_OpenTelemetryExporter
+ __OBJC_$_INSTANCE_VARIABLES_OpenTelemetryPendingSpan
+ __OBJC_$_PROP_LIST_NetworkTrialExperimentHandler
+ __OBJC_$_PROP_LIST_OpenTelemetryExporter
+ __OBJC_$_PROP_LIST_OpenTelemetryPendingSpan
+ __OBJC_CLASS_PROTOCOLS_$_NetworkTrialExperimentHandler
+ __OBJC_CLASS_PROTOCOLS_$_OpenTelemetryExporter
+ __OBJC_CLASS_RO_$_NetworkTrialExperimentHandler
+ __OBJC_CLASS_RO_$_OpenTelemetryExporter
+ __OBJC_CLASS_RO_$_OpenTelemetryPendingSpan
+ __OBJC_METACLASS_RO_$_NetworkTrialExperimentHandler
+ __OBJC_METACLASS_RO_$_OpenTelemetryExporter
+ __OBJC_METACLASS_RO_$_OpenTelemetryPendingSpan
+ ___112+[NetworkAnalyticsEngine _armSustainedTimer:forValue:delaySecs:label:readUnderlying:setSustained:readSustained:]_block_invoke
+ ___27-[CellFallbackHandler init]_block_invoke_4
+ ___27-[CellFallbackHandler init]_block_invoke_5
+ ___28-[NetworkStateRelay primary]_block_invoke
+ ___30-[OpenTelemetryExporter flush]_block_invoke
+ ___32-[NetworkStateRelay setPrimary:]_block_invoke
+ ___33-[OpenTelemetryExporter shutdown]_block_invoke
+ ___36-[NetworkStateRelay madePrimaryDate]_block_invoke
+ ___40-[NetworkStateRelay setMadePrimaryDate:]_block_invoke
+ ___44-[CellFallbackHandler _evaluateExploreEvict]_block_invoke
+ ___44-[NetworkStateRelay sustainedInternetDnsOut]_block_invoke
+ ___48-[NetworkStateRelay setSustainedInternetDnsOut:]_block_invoke
+ ___49-[OpenTelemetryExporter _sendPayload:retryCount:]_block_invoke
+ ___49-[OpenTelemetryExporter _sendPayload:retryCount:]_block_invoke_2
+ ___50-[CellFallbackHandler _registerPolledFlowObserver]_block_invoke
+ ___50-[CellFallbackHandler _registerPolledFlowObserver]_block_invoke_2
+ ___54+[NetworkAnalyticsEngine _onDnsOutChangedTo:forRelay:]_block_invoke
+ ___54+[NetworkAnalyticsEngine _onDnsOutChangedTo:forRelay:]_block_invoke_2
+ ___54+[NetworkAnalyticsEngine _onDnsOutChangedTo:forRelay:]_block_invoke_3
+ ___54-[OpenTelemetryExporter initWithCollectorURL:teamKey:]_block_invoke
+ ___55-[OpenTelemetryExporter _enqueueSpanBytes:serviceName:]_block_invoke
+ ___61-[NetworkAnalyticsEngine wifiShim_L2NewMetrics:forInterface:]_block_invoke_3
+ ___61-[SymptomsCAObserver(XCTestFunctions) addDelegateForTesting:]_block_invoke
+ ___62+[NetworkAnalyticsEngine _onInternetDnsOutChangedTo:forRelay:]_block_invoke
+ ___62+[NetworkAnalyticsEngine _onInternetDnsOutChangedTo:forRelay:]_block_invoke_2
+ ___62+[NetworkAnalyticsEngine _onInternetDnsOutChangedTo:forRelay:]_block_invoke_3
+ ___62-[SymptomsCAObserver(XCTestFunctions) delegateCountForTesting]_block_invoke
+ ___88-[CellFallbackHandler initTestInstanceWithCellRelay:wifiRelay:motionRelay:outrankRelay:]_block_invoke_3
+ ___88-[CellFallbackHandler initTestInstanceWithCellRelay:wifiRelay:motionRelay:outrankRelay:]_block_invoke_4
+ ____NWActivityAnonymizeUUID_block_invoke
+ ____deviceModel_block_invoke
+ ____pbAppendAttributesFlattened_block_invoke
+ ___block_descriptor_48_ea8_32s40r_e5_v8?0lr40l8s32l8
+ ___block_descriptor_48_ea8_32s40s_e5_v8?0ls32l8s40l8
+ ___block_descriptor_52_e8_32s40s_e15_v32?0816^B24ls32l8s40l8
+ ___block_descriptor_56_e8_32w_e5_v8?0lw32l8
+ ___block_descriptor_72_e8_32bs40bs_e5_v8?0ls32l8s40l8
+ ___block_descriptor_72_e8_32s40s48s56w_e46_v32?0"NSData"8"NSURLResponse"16"NSError"24ls32l8w56l8s40l8s48l8
+ ___block_descriptor_80_e8_32s40r48r_e5_v8?0ls32l8r40l8r48l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72w_e5_v8?0lw72l8s32l8s40l8s48l8s56l8s64l8
+ __currentTimeNanos
+ __deviceModel.model
+ __deviceModel.onceToken
+ __pbAppendAttributesFlattened
+ __pbAppendBytesPtr
+ __pbAppendFixed64
+ __pbAppendInt
+ __pbAppendKeyValue
+ __pbAppendMessage
+ __pbAppendString
+ __traceIDBytesFromUUID
+ _csops_audittoken
+ _hasSustainedDnsTunableSetLocally
+ _kExploreEvictDeltaBytesRNF
+ _kExploreEvictHoldMsecsRNF
+ _kExploreEvictTimeMsecsRNF
+ _kNetworkParamsName
+ _kNotificationBundleAdded
+ _kNotificationBundleIDAdded
+ _kSustainedDnsOutDelaySecs
+ _nw_activity_set_reporting_strategy
+ _nw_settings_copy_activity_opentelemetry_collector_url
+ _nw_settings_copy_honeycomb_team_key
+ _sUUIDSalt
+ _sUUIDSaltOnce
+ _sustainedDnsOutDelaySecs
+ _sustainedDnsOutTimer
+ _sustainedInternetDnsOutTimer
+ _uname
- -[CellFallbackHandler _flushPendingSustainedDnsOut]
- -[CellFallbackHandler _onDnsOutChangedTo:]
- -[NWActivityHandler _pruneOldMappings]
- -[NWActivityHandler mappedMetrics]
- -[NWActivityHandler mapperForUUID:reason:]
- -[NWActivityHandler nullUUIDMapper]
- -[NWUUIDMapper .cxx_destruct]
- -[NWUUIDMapper description]
- -[NWUUIDMapper externalUUID]
- -[NWUUIDMapper lastAccessDate]
- -[NWUUIDMapper setExternalUUID:]
- -[NWUUIDMapper setLastAccessDate:]
- -[NWUUIDMapper setUsageFlags:]
- -[NWUUIDMapper usageFlags]
- GCC_except_table106
- GCC_except_table121
- GCC_except_table122
- GCC_except_table146
- GCC_except_table154
- GCC_except_table162
- GCC_except_table170
- GCC_except_table174
- GCC_except_table178
- GCC_except_table186
- GCC_except_table190
- GCC_except_table194
- GCC_except_table198
- GCC_except_table202
- GCC_except_table210
- GCC_except_table214
- GCC_except_table217
- GCC_except_table218
- GCC_except_table222
- GCC_except_table230
- GCC_except_table234
- GCC_except_table238
- GCC_except_table242
- GCC_except_table246
- GCC_except_table250
- GCC_except_table254
- GCC_except_table258
- GCC_except_table259
- GCC_except_table265
- GCC_except_table266
- GCC_except_table270
- GCC_except_table272
- GCC_except_table293
- GCC_except_table296
- GCC_except_table300
- GCC_except_table302
- GCC_except_table303
- GCC_except_table308
- GCC_except_table312
- GCC_except_table357
- GCC_except_table358
- GCC_except_table359
- GCC_except_table363
- GCC_except_table393
- GCC_except_table397
- GCC_except_table414
- GCC_except_table54
- GCC_except_table57
- GCC_except_table69
- GCC_except_table76
- GCC_except_table81
- GCC_except_table86
- GCC_except_table90
- GCC_except_table98
- _OBJC_CLASS_$_NWUUIDMapper
- _OBJC_IVAR_$_CellFallbackHandler.sustainedDnsOutDelaySecs
- _OBJC_IVAR_$_CellFallbackHandler.sustainedDnsOutTimer
- _OBJC_IVAR_$_NWActivityHandler._mappedMetrics
- _OBJC_IVAR_$_NWActivityHandler._nullUUIDMapper
- _OBJC_IVAR_$_NWUUIDMapper._externalUUID
- _OBJC_IVAR_$_NWUUIDMapper._lastAccessDate
- _OBJC_IVAR_$_NWUUIDMapper._usageFlags
- _OBJC_METACLASS_$_NWUUIDMapper
- __OBJC_$_INSTANCE_METHODS_NWUUIDMapper
- __OBJC_$_INSTANCE_METHODS_SymptomsCAObserver
- __OBJC_$_INSTANCE_VARIABLES_NWUUIDMapper
- __OBJC_$_PROP_LIST_NWUUIDMapper
- __OBJC_CLASS_RO_$_NWUUIDMapper
- __OBJC_METACLASS_RO_$_NWUUIDMapper
- ___38-[NWActivityHandler _pruneOldMappings]_block_invoke
- ___42-[CellFallbackHandler _onDnsOutChangedTo:]_block_invoke
- ___block_descriptor_64_e8_32s_e5_v8?0ls32l8
- _kSustainedDnsOutDelaySecsRNF
- _minAgeAtEviction
- _numEvictionsConnection
- _numEvictionsNWActivity
- _numHitLookupsConnectionFromCFNetworkArray
- _numHitLookupsConnectionFromLibnetcore
- _numHitLookupsNWActivity
- _numHitLookupsNWActivityClientMetric
- _numHitLookupsNWActivityEpilogue
- _numHitLookupsNWActivityEpilogueParent
- _numHitLookupsNWActivityFromCFNetwork
- _numHitLookupsNWActivityFromCellArray
- _numHitLookupsNWActivityFromLibnetcoreArray
- _numHitLookupsNWActivityFromTerminusArray
- _numHitLookupsNWActivityFromWiFiArray
- _numHitLookupsNWActivityParent
- _numMissedLookupsConnectionFromCFNetworkArray
- _numMissedLookupsConnectionFromLibnetcore
- _numMissedLookupsNWActivity
- _numMissedLookupsNWActivityClientMetric
- _numMissedLookupsNWActivityEpilogue
- _numMissedLookupsNWActivityEpilogueParent
- _numMissedLookupsNWActivityFromCFNetwork
- _numMissedLookupsNWActivityFromCellArray
- _numMissedLookupsNWActivityFromLibnetcoreArray
- _numMissedLookupsNWActivityFromTerminusArray
- _numMissedLookupsNWActivityFromWiFiArray
- _numMissedLookupsNWActivityParent
- _numPrunes
- _totalAgeAtEviction
CStrings:
+ "\t\t\tCFSM evict action for: explore - RNF cell usage moved %llu bytes over window, withdrawing advice (was %ld) for %llu ms"
+ "\t\t\tCFSM evict no-op for: explore - RNF cell usage moved %llu bytes, advice %ld"
+ "%@.%lu"
+ "%lu"
+ "%s (active%s/primary%s/constrained%s/expensive%s/rssifull%s/rssithresh%s/txthresh%s/arp%s/dns%s/sust-dns%s/i-dns%s/sust-i-dns%s/i-stuck%s/rssiexempt:%d/rnfPoll:%d/rnfFrict%s/rnfDStall%s/rnfFback%s/apsd%s/1ppservconnfric%s/tcphints:%ld/lqm:%ld/assess:%ld/advisory:%d/pwrDL:%ld/pwrUL:%ld/ic:%ld%s/txRate:%.1f/rxRate:%.1f/wfrict:%lu/wfft%s/bbh:%d)"
+ "%s:%d (completion %u)"
+ "(active == NO) OR (primary == NO) OR (rxSignalFullBars == NO) OR ((apsdFailure == NO) AND (sustainedDnsOut == NO) AND (tcpProgressHintsScore <= 10) AND (wifiFrictionScore <= 10) AND (wifiFrictionFastTrack == NO))"
+ "(active == NO) OR (primary == NO) OR (rxSignalFullBars == NO) OR ((sustainedDnsOut == NO) AND (tcpProgressHintsScore <= 10) AND (wifiFrictionScore <= 10))"
+ "(active == YES) AND (primary == YES) AND (rxSignalFullBars == YES) AND ((apsdFailure == YES) OR (sustainedDnsOut == YES) OR (tcpProgressHintsScore > 10) OR (wifiFrictionScore > 10) OR (wifiFrictionFastTrack == YES))"
+ "(active == YES) AND (primary == YES) AND (rxSignalFullBars == YES) AND ((apsdFailure == YES) OR (sustainedInternetDnsOut == YES) OR (tcpProgressHintsScore > 50) OR (wifiFrictionScore > 50) OR (wifiFrictionFastTrack == YES))"
+ "(active == YES) AND (primary == YES) AND (rxSignalFullBars == YES) AND ((sustainedDnsOut == YES) OR (tcpProgressHintsScore > 10) OR (wifiFrictionScore > 10))"
+ "(active == YES) AND (primary == YES) AND (rxSignalFullBars == YES) AND ((sustainedInternetDnsOut == YES) OR (tcpProgressHintsScore > 50) OR (wifiFrictionScore > 50))"
+ "/opentelemetry.proto.collector.trace.v1.TraceService/Export"
+ "1.0"
+ "2\x81\""
+ "BundleIDAdded"
+ "CFSM cache: removed (appName/state): %@/%ld"
+ "CFSM cache: wants non-nil args (appName): %p"
+ "CFSM extra-tunables from %s: %@"
+ "CFSM: bundle added to FAE DB, evicting stale policy cache entry for %{private}@"
+ "CFSM: bundle-added notification with no/invalid bundle name, userInfo: %{private}@"
+ "CFSM: config rnf_params extra, %@"
+ "CFSM: default tunables extra, %@"
+ "CFSM: trial-augmented tunables extra, %@"
+ "ClientAttributes"
+ "Content-Type"
+ "Grpc-Message"
+ "Grpc-Status"
+ "Managed event caller (pid %d) authorized: %{public}s entitlement"
+ "Managed event caller (pid %d) authorized: platform binary"
+ "Managed event request from caller (pid %d) denied: not a platform binary and missing entitlement %{public}s"
+ "NWACT: OpenTelemetry export disabled: collectorURL=%{public}s teamKey=%{public}s"
+ "NWACT: OpenTelemetry export enabled"
+ "NWACT: failed to anonymize UUID for activity uuid %@"
+ "NWACT: failed to anonymize UUID for activityStats %@"
+ "NWACT: failed to anonymize UUID for client metric %@"
+ "NWACT: failed to anonymize UUID for connection uuid %@"
+ "NWACT: failed to anonymize UUID for epilogue %@"
+ "NWACT: failed to anonymize UUID for parent connection uuid %@"
+ "NWACT: failed to anonymize UUID for session stats %@"
+ "NWActivityUUIDSalt"
+ "No matching delegate entry to unregister for %@"
+ "Not restoring Wi-Fi loaded LQM: no epoch"
+ "Not retrying Wi-Fi loaded LQM elevation: driver LQM %d, loaded LQM %d"
+ "OpenTelemetry: Dropped %lu pending spans due to overflow (max %lu)"
+ "OpenTelemetry: Export failed (status %ld, grpc-status %{public}@, grpc-message %{public}@, error %@), retrying. Response headers: %{public}@. Response body: %{public}@"
+ "OpenTelemetry: Export failed after retry (status %ld, grpc-status %{public}@, grpc-message %{public}@, error %@), dropping batch. Consecutive failures: %lu. Response headers: %{public}@. Response body: %{public}@"
+ "OpenTelemetry: Export succeeded, resetting failure counter from %lu"
+ "OpenTelemetry: Exporter initialized with collector URL %{public}@"
+ "OpenTelemetry: Retrying after backoff period"
+ "OpenTelemetry: Uploading batch of %lu spans (%lu services) to %{private}@ (protobuf %lu bytes)"
+ "OpenTelemetry: gRPC POST %{private}@ body_bytes=%lu (protobuf=%lu) retry=%lu"
+ "OpenTelemetry: protobuf encoding produced empty payload"
+ "OpenTelemetryExporter.activityTraceIDCache"
+ "OpenTelemetryExporter.clientAttributesCache"
+ "POST"
+ "TE"
+ "TrialTunablesGeneralParams"
+ "application/grpc+proto"
+ "cell.fragment"
+ "client.metric"
+ "com.apple.symptoms.opentelemetry.export"
+ "com.apple.symptoms.standard.metrics.queue"
+ "com.apple.symptoms.symptomsd.managed_events.read"
+ "com.apple.symptomsd.MotionStateRelay"
+ "config %s restored to defaults, sustainedDnsOutDelaySecs: %.1f"
+ "config %s, sustainedDnsOutDelaySecs: %.1f"
+ "default tunables, sustainedDnsOutDelaySecs: %.1f"
+ "device.class"
+ "device.internal"
+ "device.model.identifier"
+ "device.product.type"
+ "device.seed_build"
+ "dsTshold: %d, dsTimeSecs: %d, dsRefreshSecs: %d, probesFailureFactor: %.2f, packetsFrictionFactor %.2f, progressTimeSecs: %d, historyProgressTimeSecs: %d, maxPreferResidencyMsecs: %llu, rnfToCellRatio: %.2f, fallbackHeavyRatio: %.2f, usePolledScore: %d, rnfPolledScoreWindowSize: %lu, useOpportunistic: %d, usePrefer: %d, fallbackClosedLoop: %d, fallbackClosedLoopCount: %u, fallbackClosedLoopMsecs: %llu"
+ "exploreEvictDeltaBytes"
+ "exploreEvictDeltaBytes: %llu, "
+ "exploreEvictHoldMsecs"
+ "exploreEvictHoldMsecs: %llu, "
+ "exploreEvictTimeMsecs"
+ "exploreEvictTimeMsecs: %llu, "
+ "extra-tunables (%s)"
+ "fragment.%u"
+ "grpc-accept-encoding"
+ "grpc-message"
+ "grpc-status"
+ "http.method"
+ "http.status_code"
+ "httpMethod"
+ "identity"
+ "kNotificationBundleAdded"
+ "meta.annotation_type"
+ "missing"
+ "network_params"
+ "network_params: Trial configuration: %@"
+ "network_params: trialExperimentWithProjectIDHasBegun TrialTunablesGeneralParams: %@"
+ "network_params: trialExperimentWithProjectIDHasBegun for %d/%@/%@/%@"
+ "network_params: trialExperimentWithProjectIDHasEnded for %d/%@/%@"
+ "nw.activity.%u.%u"
+ "nw.activity.%u.%u.start"
+ "nw.client_metric.name"
+ "nw.fragment.type"
+ "nwConnection.fragment"
+ "nw_activity"
+ "nw_activity_bringup"
+ "os.build"
+ "os.build.platform"
+ "os.name"
+ "os.version"
+ "relay %s: armed (%.1fs)"
+ "relay %s: cancelled (recovered before %.1fs)"
+ "relay %s: cleared"
+ "relay %s: fired (sustained for %.1fs)"
+ "service.name"
+ "span.name"
+ "span_event"
+ "statusCode"
+ "sustainedInternetDnsOut"
+ "taskMetrics.fragment"
+ "terminus.fragment"
+ "trailers"
+ "trial-augmented tunables, treatmentID: %@, sustainedDnsOutDelaySecs: %.1f"
+ "trialTunablesGeneralParams"
+ "trialTunablesGeneralParams changed, re-evaluating tunables"
+ "wifi.fragment"
+ "x-honeycomb-team"
- " client-metric"
- " conn-cfnet"
- " conn-libnetcore"
- " null-uuid"
- " nw-activity"
- " nw-cell"
- " nw-cfnet"
- " nw-epi-parent"
- " nw-epilogue"
- " nw-libnetcore"
- " nw-parent"
- " nw-wifi"
- "%s (active%s/primary%s/constrained%s/expensive%s/rssifull%s/rssithresh%s/txthresh%s/arp%s/dns%s/sust-dns%s/i-dns%s/i-stuck%s/rssiexempt:%d/rnfPoll:%d/rnfFrict%s/rnfDStall%s/rnfFback%s/apsd%s/1ppservconnfric%s/tcphints:%ld/lqm:%ld/assess:%ld/advisory:%d/pwrDL:%ld/pwrUL:%ld/ic:%ld%s/txRate:%.1f/rxRate:%.1f/wfrict:%lu/wfft%s/bbh:%d)"
- "(active == NO) OR (primary == NO) OR (rxSignalFullBars == NO) OR ((apsdFailure == NO) AND (dnsOut == NO) AND (tcpProgressHintsScore <= 10) AND (wifiFrictionScore <= 10) AND (wifiFrictionFastTrack == NO))"
- "(active == NO) OR (primary == NO) OR (rxSignalFullBars == NO) OR ((dnsOut == NO) AND (tcpProgressHintsScore <= 10) AND (wifiFrictionScore <= 10))"
- "(active == YES) AND (primary == YES) AND (rxSignalFullBars == YES) AND ((apsdFailure == YES) OR (dnsOut == YES) OR (tcpProgressHintsScore > 10) OR (wifiFrictionScore > 10) OR (wifiFrictionFastTrack == YES))"
- "(active == YES) AND (primary == YES) AND (rxSignalFullBars == YES) AND ((apsdFailure == YES) OR (internetDnsOut == YES) OR (tcpProgressHintsScore > 50) OR (wifiFrictionScore > 50) OR (wifiFrictionFastTrack == YES))"
- "(active == YES) AND (primary == YES) AND (rxSignalFullBars == YES) AND ((dnsOut == YES) OR (tcpProgressHintsScore > 10) OR (wifiFrictionScore > 10))"
- "(active == YES) AND (primary == YES) AND (rxSignalFullBars == YES) AND ((internetDnsOut == YES) OR (tcpProgressHintsScore > 50) OR (wifiFrictionScore > 50))"
- "2\x81!\xd1"
- "<private>"
- "CFSM sustainedDnsOut: armed (%.1fs)"
- "CFSM sustainedDnsOut: cancelled (recovered before %.1fs)"
- "CFSM sustainedDnsOut: cleared"
- "CFSM sustainedDnsOut: cleared (admin disable)"
- "CFSM sustainedDnsOut: fired (sustained for %.1fs)"
- "NWACT Cache hits Activity %lld (parent %lld) Epilogue %lld (parent %lld)"
- "NWACT Cache hits CFNet activity %lld CFNet connection %lld  NWConnection activity %lld NWConnection connection %lld"
- "NWACT Cache hits Cell activity %lld"
- "NWACT Cache hits WiFi activity %lld"
- "NWACT Cache misses Activity %lld (parent %lld) Epilogue %lld (parent %lld)"
- "NWACT Cache misses CFNet activity %lld CFNet connection %lld  NWConnection activity %lld NWConnection connection %lld"
- "NWACT Cache misses Cell activity %lld"
- "NWACT Cache misses WiFi activity %lld"
- "NWACT Cache prunes %lld evictions: connection %lld activity %lld (average age %.3f minimum age %.3f)"
- "NWACT: Add mapper %p to dictionary %@"
- "NWACT: Prune cache, invocation %lld"
- "NWACT: Use null mapper for unknown libnetcore activity uuid"
- "NWACT: mapper for %@ is %@"
- "NWACT: no activity mapper for activity uuid %@"
- "NWACT: no activity mapper for activityStats %@"
- "NWACT: no activity mapper for client metric %@"
- "NWACT: no activity mapper for connection uuid %@"
- "NWACT: no activity mapper for epilogue %@"
- "NWACT: no activity mapper for parent connection uuid %@"
- "NWACT: no activity mapper for session stats %@"
- "NWUUIDMapper at %p external UUID %@ lastAccess %@ %s%s%s%s%s%s%s%s%s%s%s%s"
- "com.apple.symptoms.metrics.queue"
- "dsTshold: %d, dsTimeSecs: %d, dsRefreshSecs: %d, probesFailureFactor: %.2f, packetsFrictionFactor %.2f, progressTimeSecs: %d, historyProgressTimeSecs: %d, maxPreferResidencyMsecs: %llu, rnfToCellRatio: %.2f, fallbackHeavyRatio: %.2f, usePolledScore: %d, rnfPolledScoreWindowSize: %lu, useOpportunistic: %d, usePrefer: %d, fallbackClosedLoop: %d, fallbackClosedLoopCount: %u, fallbackClosedLoopMsecs: %llu, sustainedDnsOutDelaySecs: %.1f"
```
