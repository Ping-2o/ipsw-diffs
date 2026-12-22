## CoreSpeechFoundation

> `/System/Library/PrivateFrameworks/CoreSpeechFoundation.framework/CoreSpeechFoundation`

```diff

-3600.70.47.11.1
-  __TEXT.__text: 0xcbfc4
-  __TEXT.__objc_methlist: 0xd9e8
-  __TEXT.__const: 0xfe8
+3615.1.4.0.0
+  __TEXT.__text: 0xd5a30
+  __TEXT.__objc_methlist: 0xe378
+  __TEXT.__const: 0x1088
   __TEXT.__dlopen_cstrs: 0x24a
   __TEXT.__constg_swiftt: 0x2cc
   __TEXT.__swift5_typeref: 0x1dc
   __TEXT.__swift5_builtin: 0x28
   __TEXT.__swift5_types: 0x30
-  __TEXT.__cstring: 0x1685c
+  __TEXT.__cstring: 0x17886
   __TEXT.__swift5_reflstr: 0x278
   __TEXT.__swift5_assocty: 0x78
   __TEXT.__swift5_fieldmd: 0x250
   __TEXT.__swift5_proto: 0x74
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__gcc_except_tab: 0x3cec
-  __TEXT.__oslogstring: 0x11a3e
-  __TEXT.__unwind_info: 0x3e08
+  __TEXT.__gcc_except_tab: 0x3eec
+  __TEXT.__oslogstring: 0x132b7
+  __TEXT.__unwind_info: 0x4038
   __TEXT.__eh_frame: 0x270
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2840
-  __DATA_CONST.__objc_classlist: 0x748
+  __DATA_CONST.__const: 0x29f0
+  __DATA_CONST.__objc_classlist: 0x798
   __DATA_CONST.__objc_catlist: 0x58
-  __DATA_CONST.__objc_protolist: 0x220
+  __DATA_CONST.__objc_protolist: 0x238
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x18
-  __DATA_CONST.__objc_selrefs: 0x7508
+  __DATA_CONST.__objc_selrefs: 0x7a10
   __DATA_CONST.__objc_protorefs: 0x30
-  __DATA_CONST.__objc_superrefs: 0x568
+  __DATA_CONST.__objc_superrefs: 0x5a0
   __DATA_CONST.__objc_arraydata: 0x1c8
-  __DATA_CONST.__got: 0x1038
-  __AUTH_CONST.__const: 0x1ae0
-  __AUTH_CONST.__cfstring: 0x95e0
-  __AUTH_CONST.__objc_const: 0x14e50
+  __DATA_CONST.__got: 0x1098
+  __AUTH_CONST.__const: 0x1c40
+  __AUTH_CONST.__cfstring: 0xa0c0
+  __AUTH_CONST.__objc_const: 0x15de0
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__objc_dictobj: 0x1e0
-  __AUTH_CONST.__objc_intobj: 0x4b0
+  __AUTH_CONST.__objc_intobj: 0x4f8
   __AUTH_CONST.__objc_arrayobj: 0xa8
   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__objc_floatobj: 0x1a0
-  __AUTH_CONST.__auth_got: 0xfc0
-  __AUTH.__objc_data: 0x1c8
-  __DATA.__objc_ivar: 0xd9c
-  __DATA.__data: 0x1a00
-  __DATA.__bss: 0x1580
-  __DATA_DIRTY.__objc_data: 0x47c0
+  __AUTH_CONST.__auth_got: 0x1010
+  __AUTH.__objc_data: 0x498
+  __DATA.__objc_ivar: 0xe78
+  __DATA.__data: 0x1b20
+  __DATA.__bss: 0x15e8
+  __DATA_DIRTY.__objc_data: 0x4810
   __DATA_DIRTY.__data: 0x2e8
-  __DATA_DIRTY.__bss: 0x608
+  __DATA_DIRTY.__bss: 0x668
   __DATA_DIRTY.__common: 0x70
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/Accelerate.framework/Accelerate

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: C68DB36E-707A-319D-B068-33276BC9BC61
-  Functions: 5244
-  Symbols:   9844
-  CStrings:  3751
+  UUID: 8AD57D48-6325-35DD-92EC-8ED8AB89FC03
+  Functions: 5461
+  Symbols:   10246
+  CStrings:  3957
 
Symbols:
+ +[CSAudioConsumingStateMonitor sharedInstance]
+ +[CSAudioStartStreamOption getRecordingStartTime:useMachContinuousTime:]
+ +[CSAudioStartStreamOption getRecordingStartTime:useMachContinuousTime:isVoiceTriggered:voiceTriggerInfo:useVoiceTriggerStartTime:]
+ +[CSAudioStreamHoldRequestOption defaultOptionWithTimeout:requestExclaveAudio:]
+ +[CSCompanionRuntimeThresholdKeys _originatingPlatformForSelfPlatform:servingPlatform:]
+ +[CSCompanionRuntimeThresholdKeys devicePrefixForPlatform:]
+ +[CSCompanionRuntimeThresholdKeys micSourceForRecordRoute:]
+ +[CSCompanionRuntimeThresholdKeys overrideKeyForSelfPlatform:servingPlatform:recordRoute:]
+ +[CSCompanionRuntimeThresholdKeys sectionKeysForSelfPlatform:servingPlatform:recordRoute:]
+ +[CSConfig audioProviderRetainedChannelBitsetForNumChannels:]
+ +[CSConfig audioProviderRetainedChannelBitsetForNumChannels:isHorseman:isPebble:horsemanDeviceType:pruningDisabled:fullRingDumpEnabled:]
+ +[CSConfig inputRecordingDurationInSecsAttentive]
+ +[CSFModelConfigDecoder purgeCachedConfigs]
+ +[CSFModelConfigDecoder(Test) cachedConfigPathsForTesting]
+ +[CSFOnDeviceCachedIrPurgingUtils purgeCachedIrForAssetExcludingCurrentAsset:baseCachedIrDir:]
+ +[CSFOnDeviceCachedIrPurgingUtils removeCachedIrsForModelType:]
+ +[CSIntelligenceAsrOnServerEnabledMonitor sharedInstance]
+ +[CSLinwoodEnabledAndAvailableMonitor sharedInstance]
+ +[CSOnDeviceCompilationUtils onDeviceCompilationQueue]
+ +[CSRequestMutex CSRequestMutexOwnerDescription:]
+ +[CSRequestMutex CSRequestMutexOwnerShortName:]
+ +[CSRequestMutexController CSRequestMutexControllerResourceTypeDescription:]
+ +[CSRequestMutexController DefaultHoldTimeInMillisForResourceTypeDescription:]
+ +[CSRequestMutexController MaxHoldTimeInMillisForResourceTypeDescription:]
+ +[CSRequestMutexController sharedInstance]
+ +[CSUtils allowAttentiveRingBufferSize]
+ +[CSUtils isATVFarFieldVoiceTriggerSupportedLanguageCode:]
+ +[CSUtils isAttendingOSDQuietModeEnabled]
+ +[CSUtils isAudioBufferPoolEnabled]
+ +[CSUtils isBargeInDisabled]
+ +[CSUtils isContinuousConversationDisabledInSiriX]
+ +[CSUtils isDelayDuckingDisabled]
+ +[CSUtils isDeviceSelectionParticipating]
+ +[CSUtils isDeviceSelectionShadowModeEnabled]
+ +[CSUtils isDuckOnMyriadWinEnabled]
+ +[CSUtils isPerceptionBasedSpeakerChangeDetectionEnabled]
+ +[CSUtils isRequestLockEnforcingSingleTenancyEnabled]
+ +[CSUtils isVADDuckingEnabled]
+ +[CSUtils isWaffleIron]
+ +[CSUtils shouldExcludeBSSChannelsFromVoiceTrigger]
+ +[CSUtils shouldReuseLiveEmbeddingForCCProfile]
+ +[CSUtils supportEarlyRecordingStartNotification]
+ +[CSUtils supportMindPalaceAmbient]
+ +[CSUtils supportsVoiceTriggerAssetChannelSelection]
+ +[CSUtils(AudioDevice) isCarPlayRecordRoute:]
+ +[CSUtils(Directory) _clearLogFilesInDirectory:matchingPatterns:exceedNumber:outError:]
+ +[CSUtils(Directory) clearLogFilesInDirectory:matchingPatterns:exceedNumber:]
+ +[CSUtils(Directory) clearLogFilesInDirectorySync:matchingPatterns:exceedNumber:outError:]
+ +[CSVoiceTriggerFirstPassConfigDecoder _processingChannelsBitSetWithoutBSS:]
+ +[CSVoiceTriggerFirstPassConfigDecoder decodeConfigFrom:shouldExcludeBSSChannels:]
+ +[CSVoiceTriggerFirstPassConfigDecoder decodeConfigFrom:shouldExcludeBSSChannels:isLinwoodEnabledAndAvailable:]
+ -[CSAsset _optimizedOSDConfigPath]
+ -[CSAsset _osdConfigPathForLinwoodEnabled:]
+ -[CSAsset osdConfigPath]
+ -[CSAudioCircularBuffer initWithNumChannels:recordingDuration:samplingRate:audioTimeConverter:retainedChannelMask:]
+ -[CSAudioCircularBuffer numRetainedChannels]
+ -[CSAudioCircularBuffer prunedChannelReadCount]
+ -[CSAudioConsumingStateMonitor _setAudioConsumingActive:]
+ -[CSAudioConsumingStateMonitor _startMonitoringWithQueue:]
+ -[CSAudioConsumingStateMonitor _stopMonitoring]
+ -[CSAudioConsumingStateMonitor backdateSessionStartBySeconds:]
+ -[CSAudioConsumingStateMonitor init]
+ -[CSAudioConsumingStateMonitor isAudioConsumingSessionActive]
+ -[CSAudioConsumingStateMonitor notifyAudioConsumingSessionDidStart]
+ -[CSAudioConsumingStateMonitor notifyAudioConsumingSessionDidStop]
+ -[CSAudioPowerProvider _deactivateLocked]
+ -[CSAudioProvider _acquirePowerMeterLockFrom:option:needsBoost12dB:]
+ -[CSAudioProvider _anyPowerMeterLockNeedsBoost12dB]
+ -[CSAudioProvider _clientIdentityQualifiesForPowerMeter:]
+ -[CSAudioProvider _forceReleaseAllPowerMeterLocks]
+ -[CSAudioProvider _forceReleasePowerMeterLockFrom:]
+ -[CSAudioProvider _rewindExclaveCursorForLookbackWithOption:]
+ -[CSAudioProvider _setStreamStateStreamingForTesting]
+ -[CSAudioProvider exfiltratingStreamHolderCountLock]
+ -[CSAudioProvider exfiltratingStreamHolderCount]
+ -[CSAudioProvider hasPowerMeterLock]
+ -[CSAudioProvider isExclaveCursorRewindPending]
+ -[CSAudioProvider isLinwoodEnabledForPowerMeter]
+ -[CSAudioProvider powerMeterLocks]
+ -[CSAudioProvider powerMeterNeedsBoost12dB]
+ -[CSAudioProvider setExfiltratingStreamHolderCount:]
+ -[CSAudioProvider setExfiltratingStreamHolderCountLock:]
+ -[CSAudioProvider setHasPowerMeterLock:]
+ -[CSAudioProvider setIsExclaveCursorRewindPending:]
+ -[CSAudioProvider setIsLinwoodEnabledForPowerMeter:]
+ -[CSAudioProvider setPowerMeterLocks:]
+ -[CSAudioProvider setPowerMeterNeedsBoost12dB:]
+ -[CSAudioProviderPowerMeterLock initWithClientIdentity:needsBoost12dB:]
+ -[CSAudioProviderPowerMeterLock needsBoost12dB]
+ -[CSAudioRecordContext canCreateContinuousConversationProfile]
+ -[CSAudioRecordContext isInitialRequest]
+ -[CSAudioRecordContext isOdeonProxyVoiceTriggered]
+ -[CSAudioRecordContext isPullDownGesture]
+ -[CSAudioSpectralMeter setMovingWindowNormalizationEnabled:]
+ -[CSAudioSpectralMeter setMovingWindowNormalizationTarget:windowSeconds:primeThreshold:]
+ -[CSAudioSpectralMeter setNormalizationEnabled:]
+ -[CSAudioStartStreamOption serverAudioSentByClient]
+ -[CSAudioStartStreamOption setServerAudioSentByClient:]
+ -[CSAudioStreamHoldRequestOption initWithTimeout:clientIdentity:requireRecordModeLock:requireListeningMicIndicatorLock:requestExclaveAudio:]
+ -[CSAudioStreamHoldRequestOption requestExclaveAudio]
+ -[CSAudioStreamHolding initWithName:clientIdentity:requestExclaveAudio:]
+ -[CSAudioStreamHolding requestExclaveAudio]
+ -[CSEventMonitor _removeObserverOnQueue:]
+ -[CSExclaveRecordClient setRaiseToSpeakDeviceOrientation:]
+ -[CSExclaveRecordClient skipProcessingRaiseToSpeakAOE:]
+ -[CSFMil2bnnsCompilationConfig _setOptionsFromDictionary:]
+ -[CSFPreferences deviceSelectionTriggerAudioSliceMs]
+ -[CSFPreferences isAudioProviderRingBufferPruningDisabled]
+ -[CSFPreferences selfTapGainOverride]
+ -[CSFPreferences spectralMeterNormalizationEnabledOverride]
+ -[CSFPreferences spectralMeterNormalizationPrimeThresholdOverride]
+ -[CSFPreferences spectralMeterNormalizationTargetOverride]
+ -[CSFPreferences spectralMeterNormalizationWindowSecondsOverride]
+ -[CSIntelligenceAsrOnServerEnabledMonitor _checkAsrOnServerEnabled]
+ -[CSIntelligenceAsrOnServerEnabledMonitor _didReceiveAsrOnServerEnabledChanged:]
+ -[CSIntelligenceAsrOnServerEnabledMonitor _notifyObserver:withEnabled:]
+ -[CSIntelligenceAsrOnServerEnabledMonitor _startMonitoringWithQueue:]
+ -[CSIntelligenceAsrOnServerEnabledMonitor _stopMonitoring]
+ -[CSIntelligenceAsrOnServerEnabledMonitor init]
+ -[CSIntelligenceAsrOnServerEnabledMonitor isEnabled]
+ -[CSLinwoodEnabledAndAvailableMonitor _checkLinwoodEnabledAndAvailable]
+ -[CSLinwoodEnabledAndAvailableMonitor _didReceiveSiriCapabilitiesChanged]
+ -[CSLinwoodEnabledAndAvailableMonitor _notifyObserver:withEnabledAndAvailable:]
+ -[CSLinwoodEnabledAndAvailableMonitor _startMonitoringWithQueue:]
+ -[CSLinwoodEnabledAndAvailableMonitor _stopMonitoring]
+ -[CSLinwoodEnabledAndAvailableMonitor init]
+ -[CSLinwoodEnabledAndAvailableMonitor isEnabledAndAvailable]
+ -[CSRequestMutex .cxx_destruct]
+ -[CSRequestMutex _armAutoReleaseForOwner:generation:holdTimeInMillis:]
+ -[CSRequestMutex _clearOwnerLocked]
+ -[CSRequestMutex _notifyOwnerDidChangeFrom:to:]
+ -[CSRequestMutex _tryAcquireForOwner:client:requestId:holdTimeInMillis:]
+ -[CSRequestMutex acquisitionTime]
+ -[CSRequestMutex initWithSingleTenancyEnforced:]
+ -[CSRequestMutex init]
+ -[CSRequestMutex ownerRequestId]
+ -[CSRequestMutex registerObserver:]
+ -[CSRequestMutex releaseAllForRemoteClient:]
+ -[CSRequestMutex releaseForOwner:requestId:]
+ -[CSRequestMutex releaseForRemoteClient:requestId:isCompanionRequest:]
+ -[CSRequestMutex releaseForRequestId:]
+ -[CSRequestMutex requestMutexOwner]
+ -[CSRequestMutex tryAcquireForCompanionWithRequestId:holdTimeInMillis:]
+ -[CSRequestMutex tryAcquireForLocalWithRequestId:holdTimeInMillis:]
+ -[CSRequestMutex tryAcquireForOwner:requestId:holdTimeInMillis:]
+ -[CSRequestMutex tryAcquireForRemoteClient:requestId:isCompanionRequest:holdTimeInMillis:]
+ -[CSRequestMutex unregisterObserver:]
+ -[CSRequestMutexAnalyticsEventManager .cxx_destruct]
+ -[CSRequestMutexAnalyticsEventManager _mhIdForTrackedRequest:requestId:mhId:requester:]
+ -[CSRequestMutexAnalyticsEventManager _trackedRequestForRequestId:]
+ -[CSRequestMutexAnalyticsEventManager acquisitionRefusedForRequestId:mhId:requester:resourceType:snapshot:]
+ -[CSRequestMutexAnalyticsEventManager acquisitionSucceededForRequestId:mhId:requester:resourceType:]
+ -[CSRequestMutexAnalyticsEventManager initWithEmitter:capacity:]
+ -[CSRequestMutexAnalyticsEventManager init]
+ -[CSRequestMutexAnalyticsSELFEmitter _emitMutexRequested:forMhId:]
+ -[CSRequestMutexAnalyticsSELFEmitter _mutexRequestedForRequester:requestedResourceType:successfullyAcquired:]
+ -[CSRequestMutexAnalyticsSELFEmitter emitFirstAcquisitionForMhId:requester:requestedResourceType:]
+ -[CSRequestMutexAnalyticsSELFEmitter emitFirstRefusalForMhId:requester:requestedResourceType:snapshot:]
+ -[CSRequestMutexController .cxx_destruct]
+ -[CSRequestMutexController _acquisitionSnapshotAtHostTime:]
+ -[CSRequestMutexController _aggregateOwnersRuntimeType]
+ -[CSRequestMutexController _areAllResourcesAvailableToAcquireByOwner:resourceType:]
+ -[CSRequestMutexController _publishAggregateOwnerIfChanged]
+ -[CSRequestMutexController _reportAcquisitionForOwner:requestId:mhId:resourceType:succeeded:snapshot:]
+ -[CSRequestMutexController _resourceOwnerDescription]
+ -[CSRequestMutexController areAllResourcesAvailableToAcquireByOwner:resourceType:]
+ -[CSRequestMutexController dealloc]
+ -[CSRequestMutexController initWithSingleTenancyEnforced:]
+ -[CSRequestMutexController initWithSingleTenancyEnforced:analyticsEventManager:]
+ -[CSRequestMutexController init]
+ -[CSRequestMutexController registerObserver:]
+ -[CSRequestMutexController releaseAllForRemoteClient:]
+ -[CSRequestMutexController releaseForOwner:requestId:resourceType:]
+ -[CSRequestMutexController releaseForRemoteClient:requestId:isCompanionRequest:resourceType:]
+ -[CSRequestMutexController releaseForRequestId:resourceType:]
+ -[CSRequestMutexController releaseIfHeldForRequestId:resourceType:]
+ -[CSRequestMutexController requestMutexOwnerDidChange:]
+ -[CSRequestMutexController tryAcquireForCompanionWithRequestId:resourceType:]
+ -[CSRequestMutexController tryAcquireForLocalWithRequestId:mhId:resourceType:]
+ -[CSRequestMutexController tryAcquireForLocalWithRequestId:resourceType:]
+ -[CSRequestMutexController tryAcquireForOwner:requestId:mhId:resourceType:]
+ -[CSRequestMutexController tryAcquireForRemoteClient:requestId:isCompanionRequest:resourceType:holdTimeInMillis:]
+ -[CSRequestMutexController unregisterObserver:]
+ -[CSRequestMutexTrackedRequest .cxx_destruct]
+ -[CSRequestMutexTrackedRequest acquired]
+ -[CSRequestMutexTrackedRequest mhId]
+ -[CSRequestMutexTrackedRequest refused]
+ -[CSRequestMutexTrackedRequest setAcquired:]
+ -[CSRequestMutexTrackedRequest setMhId:]
+ -[CSRequestMutexTrackedRequest setRefused:]
+ -[CSUncompressedAudioLogging _removeAudioFile]
+ -[CSVoiceTriggerSecondPassConfig allowedChannelsBitsetLinwood]
+ -[CSVoiceTriggerSecondPassConfig allowedChannelsBitset]
+ -[CSVoiceTriggerSecondPassConfig initWithPreTriggerAudioTime:prependingAudioTime:trailingAudioTime:resourcePath:configPathNDAPI:useRecognizerCombination:configPathRecognizer:useKeywordSpotting:phraseConfigs:wearerDetectionConfig:quasarCheckerResultCutOffCount:useTimeBasedTriggerLength:allowedChannelsBitset:allowedChannelsBitsetLinwood:]
+ GCC_except_table1385
+ GCC_except_table1416
+ GCC_except_table1499
+ GCC_except_table1503
+ GCC_except_table1504
+ GCC_except_table1505
+ GCC_except_table1506
+ GCC_except_table1508
+ GCC_except_table1509
+ GCC_except_table1510
+ GCC_except_table1511
+ GCC_except_table1520
+ GCC_except_table1523
+ GCC_except_table1524
+ GCC_except_table1529
+ GCC_except_table1531
+ GCC_except_table1532
+ GCC_except_table1535
+ GCC_except_table1536
+ GCC_except_table1537
+ GCC_except_table1539
+ GCC_except_table1543
+ GCC_except_table1555
+ GCC_except_table1945
+ GCC_except_table1947
+ GCC_except_table1948
+ GCC_except_table1949
+ GCC_except_table1953
+ GCC_except_table1956
+ GCC_except_table1957
+ GCC_except_table1959
+ GCC_except_table1965
+ GCC_except_table1972
+ GCC_except_table1974
+ GCC_except_table1975
+ GCC_except_table1990
+ GCC_except_table1996
+ GCC_except_table2084
+ GCC_except_table2089
+ GCC_except_table2154
+ GCC_except_table2166
+ GCC_except_table2208
+ GCC_except_table2209
+ GCC_except_table2211
+ GCC_except_table2212
+ GCC_except_table2220
+ GCC_except_table2232
+ GCC_except_table2239
+ GCC_except_table2282
+ GCC_except_table2300
+ GCC_except_table2383
+ GCC_except_table2495
+ GCC_except_table2530
+ GCC_except_table262
+ GCC_except_table2703
+ GCC_except_table2707
+ GCC_except_table274
+ GCC_except_table2786
+ GCC_except_table2797
+ GCC_except_table2799
+ GCC_except_table2804
+ GCC_except_table2806
+ GCC_except_table2819
+ GCC_except_table2826
+ GCC_except_table2846
+ GCC_except_table2867
+ GCC_except_table2914
+ GCC_except_table2918
+ GCC_except_table2971
+ GCC_except_table2973
+ GCC_except_table2974
+ GCC_except_table306
+ GCC_except_table3144
+ GCC_except_table328
+ GCC_except_table3285
+ GCC_except_table329
+ GCC_except_table3293
+ GCC_except_table3301
+ GCC_except_table3311
+ GCC_except_table3315
+ GCC_except_table3317
+ GCC_except_table3318
+ GCC_except_table333
+ GCC_except_table334
+ GCC_except_table3354
+ GCC_except_table3360
+ GCC_except_table339
+ GCC_except_table342
+ GCC_except_table3424
+ GCC_except_table3428
+ GCC_except_table3483
+ GCC_except_table3495
+ GCC_except_table3499
+ GCC_except_table3506
+ GCC_except_table3518
+ GCC_except_table3542
+ GCC_except_table3543
+ GCC_except_table3544
+ GCC_except_table3545
+ GCC_except_table3570
+ GCC_except_table3583
+ GCC_except_table3778
+ GCC_except_table3838
+ GCC_except_table3852
+ GCC_except_table3894
+ GCC_except_table3895
+ GCC_except_table3925
+ GCC_except_table3927
+ GCC_except_table3930
+ GCC_except_table3931
+ GCC_except_table3932
+ GCC_except_table3956
+ GCC_except_table3958
+ GCC_except_table3963
+ GCC_except_table3964
+ GCC_except_table3965
+ GCC_except_table3973
+ GCC_except_table3999
+ GCC_except_table400
+ GCC_except_table401
+ GCC_except_table402
+ GCC_except_table403
+ GCC_except_table404
+ GCC_except_table4046
+ GCC_except_table4067
+ GCC_except_table4069
+ GCC_except_table4079
+ GCC_except_table4170
+ GCC_except_table4171
+ GCC_except_table4180
+ GCC_except_table4182
+ GCC_except_table4183
+ GCC_except_table4184
+ GCC_except_table4185
+ GCC_except_table4188
+ GCC_except_table4189
+ GCC_except_table4192
+ GCC_except_table4193
+ GCC_except_table4194
+ GCC_except_table4195
+ GCC_except_table4196
+ GCC_except_table4197
+ GCC_except_table4198
+ GCC_except_table4199
+ GCC_except_table4200
+ GCC_except_table4203
+ GCC_except_table4204
+ GCC_except_table4210
+ GCC_except_table4211
+ GCC_except_table4213
+ GCC_except_table4215
+ GCC_except_table4216
+ GCC_except_table4218
+ GCC_except_table4219
+ GCC_except_table4222
+ GCC_except_table4223
+ GCC_except_table4226
+ GCC_except_table4227
+ GCC_except_table4230
+ GCC_except_table4231
+ GCC_except_table4232
+ GCC_except_table4234
+ GCC_except_table4235
+ GCC_except_table4240
+ GCC_except_table4268
+ GCC_except_table427
+ GCC_except_table4322
+ GCC_except_table4373
+ GCC_except_table4374
+ GCC_except_table4381
+ GCC_except_table4382
+ GCC_except_table4383
+ GCC_except_table4384
+ GCC_except_table4386
+ GCC_except_table4387
+ GCC_except_table4408
+ GCC_except_table4410
+ GCC_except_table4411
+ GCC_except_table4412
+ GCC_except_table4414
+ GCC_except_table4415
+ GCC_except_table4416
+ GCC_except_table4417
+ GCC_except_table4418
+ GCC_except_table4419
+ GCC_except_table4420
+ GCC_except_table4421
+ GCC_except_table4433
+ GCC_except_table4442
+ GCC_except_table4444
+ GCC_except_table4445
+ GCC_except_table4446
+ GCC_except_table4447
+ GCC_except_table4448
+ GCC_except_table4449
+ GCC_except_table4450
+ GCC_except_table4452
+ GCC_except_table4454
+ GCC_except_table4455
+ GCC_except_table4456
+ GCC_except_table4457
+ GCC_except_table4458
+ GCC_except_table4459
+ GCC_except_table4461
+ GCC_except_table4463
+ GCC_except_table4464
+ GCC_except_table4466
+ GCC_except_table4468
+ GCC_except_table4470
+ GCC_except_table4472
+ GCC_except_table4479
+ GCC_except_table4492
+ GCC_except_table4493
+ GCC_except_table4495
+ GCC_except_table4496
+ GCC_except_table4498
+ GCC_except_table4500
+ GCC_except_table4501
+ GCC_except_table4502
+ GCC_except_table4507
+ GCC_except_table4509
+ GCC_except_table4513
+ GCC_except_table4514
+ GCC_except_table4544
+ GCC_except_table4705
+ GCC_except_table4712
+ GCC_except_table4795
+ GCC_except_table4884
+ GCC_except_table4894
+ GCC_except_table4950
+ GCC_except_table4951
+ GCC_except_table4952
+ GCC_except_table4954
+ GCC_except_table4955
+ GCC_except_table4956
+ GCC_except_table4957
+ GCC_except_table4958
+ GCC_except_table4960
+ GCC_except_table4962
+ GCC_except_table4963
+ GCC_except_table4965
+ GCC_except_table4968
+ GCC_except_table4970
+ GCC_except_table5006
+ GCC_except_table5072
+ GCC_except_table5077
+ GCC_except_table5118
+ GCC_except_table512
+ GCC_except_table513
+ GCC_except_table5184
+ GCC_except_table548
+ GCC_except_table585
+ GCC_except_table588
+ GCC_except_table593
+ GCC_except_table611
+ GCC_except_table679
+ GCC_except_table683
+ GCC_except_table688
+ GCC_except_table690
+ GCC_except_table853
+ GCC_except_table860
+ GCC_except_table923
+ GCC_except_table924
+ GCC_except_table931
+ GCC_except_table932
+ GCC_except_table949
+ GCC_except_table954
+ GCC_except_table959
+ GCC_except_table960
+ GCC_except_table961
+ GCC_except_table964
+ GCC_except_table965
+ GCC_except_table966
+ GCC_except_table968
+ GCC_except_table969
+ GCC_except_table970
+ GCC_except_table984
+ _AFDeviceIsLinwoodCapableWithAsrOnServer
+ _AFDeviceSelectionParticipating
+ _AFIsLinwoodEnabledAndAvailable
+ _AFMeDeviceLinwoodEnablementDidChangeNotification
+ _CSAudioPoolCleanup
+ _CSAudioPoolDataWithBytes
+ _CSIsJ265
+ _CSIsJ265.isJ265
+ _CSIsJ265.onceToken
+ _CSSupportsCompanionRuntime
+ _OBJC_CLASS_$_CSAudioConsumingStateMonitor
+ _OBJC_CLASS_$_CSAudioProviderPowerMeterLock
+ _OBJC_CLASS_$_CSCompanionRuntimeThresholdKeys
+ _OBJC_CLASS_$_CSIntelligenceAsrOnServerEnabledMonitor
+ _OBJC_CLASS_$_CSLinwoodEnabledAndAvailableMonitor
+ _OBJC_CLASS_$_CSRequestMutex
+ _OBJC_CLASS_$_CSRequestMutexAnalyticsEventManager
+ _OBJC_CLASS_$_CSRequestMutexAnalyticsSELFEmitter
+ _OBJC_CLASS_$_CSRequestMutexController
+ _OBJC_CLASS_$_CSRequestMutexTrackedRequest
+ _OBJC_CLASS_$_MHSchemaMHMutexRequested
+ _OBJC_IVAR_$_CSAsset._didResolveOptimizedOSDConfigPath
+ _OBJC_IVAR_$_CSAsset._optimizedOSDConfigPath
+ _OBJC_IVAR_$_CSAudioConsumingStateMonitor._audioConsumingActive
+ _OBJC_IVAR_$_CSAudioConsumingStateMonitor._audioConsumingStartHostTime
+ _OBJC_IVAR_$_CSAudioConsumingStateMonitor._lock
+ _OBJC_IVAR_$_CSAudioPowerProvider._cachedSelfTapIOBufferDurationOverride
+ _OBJC_IVAR_$_CSAudioPowerProvider._cachedSpectralNormalizationEnabledOverride
+ _OBJC_IVAR_$_CSAudioPowerProvider._cachedSpectralNormalizationPrimeThresholdOverride
+ _OBJC_IVAR_$_CSAudioPowerProvider._cachedSpectralNormalizationTargetOverride
+ _OBJC_IVAR_$_CSAudioPowerProvider._cachedSpectralNormalizationWindowSecondsOverride
+ _OBJC_IVAR_$_CSAudioPowerProvider._deactivateLock
+ _OBJC_IVAR_$_CSAudioPowerProvider._farFieldNormalizationEnabled
+ _OBJC_IVAR_$_CSAudioPowerProvider._selfTapGain
+ _OBJC_IVAR_$_CSAudioPowerProvider._selfTapScratchBuffer
+ _OBJC_IVAR_$_CSAudioPowerProvider._selfTapScratchCapacity
+ _OBJC_IVAR_$_CSAudioPowerProvider._spectralNormalizationEnabled
+ _OBJC_IVAR_$_CSAudioPowerProvider._unconfiguredPowerMeterDropHeartbeat
+ _OBJC_IVAR_$_CSAudioProvider._exfiltratingStreamHolderCount
+ _OBJC_IVAR_$_CSAudioProvider._exfiltratingStreamHolderCountLock
+ _OBJC_IVAR_$_CSAudioProvider._hasPowerMeterLock
+ _OBJC_IVAR_$_CSAudioProvider._isExclaveCursorRewindPending
+ _OBJC_IVAR_$_CSAudioProvider._isLinwoodEnabledForPowerMeter
+ _OBJC_IVAR_$_CSAudioProvider._powerMeterLocks
+ _OBJC_IVAR_$_CSAudioProvider._powerMeterNeedsBoost12dB
+ _OBJC_IVAR_$_CSAudioProviderPowerMeterLock._needsBoost12dB
+ _OBJC_IVAR_$_CSAudioStartStreamOption._serverAudioSentByClient
+ _OBJC_IVAR_$_CSAudioStreamHoldRequestOption._requestExclaveAudio
+ _OBJC_IVAR_$_CSAudioStreamHolding._requestExclaveAudio
+ _OBJC_IVAR_$_CSIntelligenceAsrOnServerEnabledMonitor._isAsrOnServerEnabled
+ _OBJC_IVAR_$_CSIntelligenceAsrOnServerEnabledMonitor._notifyToken
+ _OBJC_IVAR_$_CSLinwoodEnabledAndAvailableMonitor._isLinwoodEnabledAndAvailable
+ _OBJC_IVAR_$_CSRequestMutex._acquisitionTime
+ _OBJC_IVAR_$_CSRequestMutex._autoReleaseQueue
+ _OBJC_IVAR_$_CSRequestMutex._generation
+ _OBJC_IVAR_$_CSRequestMutex._lock
+ _OBJC_IVAR_$_CSRequestMutex._observers
+ _OBJC_IVAR_$_CSRequestMutex._ownersRequestId
+ _OBJC_IVAR_$_CSRequestMutex._ownersRuntimeType
+ _OBJC_IVAR_$_CSRequestMutex._ownersXPCConnectionId
+ _OBJC_IVAR_$_CSRequestMutex._singleTenancyEnforced
+ _OBJC_IVAR_$_CSRequestMutexAnalyticsEventManager._capacity
+ _OBJC_IVAR_$_CSRequestMutexAnalyticsEventManager._emitter
+ _OBJC_IVAR_$_CSRequestMutexAnalyticsEventManager._lock
+ _OBJC_IVAR_$_CSRequestMutexAnalyticsEventManager._trackedRequestIdsInInsertionOrder
+ _OBJC_IVAR_$_CSRequestMutexAnalyticsEventManager._trackedRequests
+ _OBJC_IVAR_$_CSRequestMutexController._analyticsEventManager
+ _OBJC_IVAR_$_CSRequestMutexController._lock
+ _OBJC_IVAR_$_CSRequestMutexController._observerNotificationQueue
+ _OBJC_IVAR_$_CSRequestMutexController._observers
+ _OBJC_IVAR_$_CSRequestMutexController._publishedOwnersRuntimeType
+ _OBJC_IVAR_$_CSRequestMutexController._requestMutexes
+ _OBJC_IVAR_$_CSRequestMutexController._singleTenancyEnforced
+ _OBJC_IVAR_$_CSRequestMutexTrackedRequest._acquired
+ _OBJC_IVAR_$_CSRequestMutexTrackedRequest._mhId
+ _OBJC_IVAR_$_CSRequestMutexTrackedRequest._refused
+ _OBJC_IVAR_$_CSVoiceTriggerSecondPassConfig._allowedChannelsBitset
+ _OBJC_IVAR_$_CSVoiceTriggerSecondPassConfig._allowedChannelsBitsetLinwood
+ _OBJC_METACLASS_$_CSAudioConsumingStateMonitor
+ _OBJC_METACLASS_$_CSAudioProviderPowerMeterLock
+ _OBJC_METACLASS_$_CSCompanionRuntimeThresholdKeys
+ _OBJC_METACLASS_$_CSIntelligenceAsrOnServerEnabledMonitor
+ _OBJC_METACLASS_$_CSLinwoodEnabledAndAvailableMonitor
+ _OBJC_METACLASS_$_CSRequestMutex
+ _OBJC_METACLASS_$_CSRequestMutexAnalyticsEventManager
+ _OBJC_METACLASS_$_CSRequestMutexAnalyticsSELFEmitter
+ _OBJC_METACLASS_$_CSRequestMutexController
+ _OBJC_METACLASS_$_CSRequestMutexTrackedRequest
+ __CSInternalNumberOverrideForKey
+ __OBJC_$_CLASS_METHODS_CSAudioConsumingStateMonitor
+ __OBJC_$_CLASS_METHODS_CSCompanionRuntimeThresholdKeys
+ __OBJC_$_CLASS_METHODS_CSFModelConfigDecoder(Test)
+ __OBJC_$_CLASS_METHODS_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_$_CLASS_METHODS_CSLinwoodEnabledAndAvailableMonitor
+ __OBJC_$_CLASS_METHODS_CSRequestMutex
+ __OBJC_$_CLASS_METHODS_CSRequestMutexController
+ __OBJC_$_INSTANCE_METHODS_CSAudioConsumingStateMonitor
+ __OBJC_$_INSTANCE_METHODS_CSAudioProviderPowerMeterLock
+ __OBJC_$_INSTANCE_METHODS_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_$_INSTANCE_METHODS_CSLinwoodEnabledAndAvailableMonitor
+ __OBJC_$_INSTANCE_METHODS_CSRequestMutex
+ __OBJC_$_INSTANCE_METHODS_CSRequestMutexAnalyticsEventManager
+ __OBJC_$_INSTANCE_METHODS_CSRequestMutexAnalyticsSELFEmitter
+ __OBJC_$_INSTANCE_METHODS_CSRequestMutexController
+ __OBJC_$_INSTANCE_METHODS_CSRequestMutexTrackedRequest
+ __OBJC_$_INSTANCE_VARIABLES_CSAudioConsumingStateMonitor
+ __OBJC_$_INSTANCE_VARIABLES_CSAudioProviderPowerMeterLock
+ __OBJC_$_INSTANCE_VARIABLES_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_$_INSTANCE_VARIABLES_CSLinwoodEnabledAndAvailableMonitor
+ __OBJC_$_INSTANCE_VARIABLES_CSRequestMutex
+ __OBJC_$_INSTANCE_VARIABLES_CSRequestMutexAnalyticsEventManager
+ __OBJC_$_INSTANCE_VARIABLES_CSRequestMutexController
+ __OBJC_$_INSTANCE_VARIABLES_CSRequestMutexTrackedRequest
+ __OBJC_$_PROP_LIST_CSAudioConsumingStateMonitor
+ __OBJC_$_PROP_LIST_CSAudioProviderPowerMeterLock
+ __OBJC_$_PROP_LIST_CSRequestMutex
+ __OBJC_$_PROP_LIST_CSRequestMutexAnalyticsSELFEmitter
+ __OBJC_$_PROP_LIST_CSRequestMutexController
+ __OBJC_$_PROP_LIST_CSRequestMutexTrackedRequest
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSAudioConsumingStateMonitorProviding
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSRequestMutexAnalyticsEmitting
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSRequestMutexObserver
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_CSAudioSessionProviding
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSAudioConsumingStateMonitorProviding
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSRequestMutexAnalyticsEmitting
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSRequestMutexObserver
+ __OBJC_$_PROTOCOL_REFS_CSAudioConsumingStateMonitorProviding
+ __OBJC_$_PROTOCOL_REFS_CSRequestMutexAnalyticsEmitting
+ __OBJC_$_PROTOCOL_REFS_CSRequestMutexObserver
+ __OBJC_CLASS_PROTOCOLS_$_CSAudioConsumingStateMonitor
+ __OBJC_CLASS_PROTOCOLS_$_CSRequestMutexAnalyticsSELFEmitter
+ __OBJC_CLASS_PROTOCOLS_$_CSRequestMutexController
+ __OBJC_CLASS_RO_$_CSAudioConsumingStateMonitor
+ __OBJC_CLASS_RO_$_CSAudioProviderPowerMeterLock
+ __OBJC_CLASS_RO_$_CSCompanionRuntimeThresholdKeys
+ __OBJC_CLASS_RO_$_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_CLASS_RO_$_CSLinwoodEnabledAndAvailableMonitor
+ __OBJC_CLASS_RO_$_CSRequestMutex
+ __OBJC_CLASS_RO_$_CSRequestMutexAnalyticsEventManager
+ __OBJC_CLASS_RO_$_CSRequestMutexAnalyticsSELFEmitter
+ __OBJC_CLASS_RO_$_CSRequestMutexController
+ __OBJC_CLASS_RO_$_CSRequestMutexTrackedRequest
+ __OBJC_LABEL_PROTOCOL_$_CSAudioConsumingStateMonitorProviding
+ __OBJC_LABEL_PROTOCOL_$_CSRequestMutexAnalyticsEmitting
+ __OBJC_LABEL_PROTOCOL_$_CSRequestMutexObserver
+ __OBJC_METACLASS_RO_$_CSAudioConsumingStateMonitor
+ __OBJC_METACLASS_RO_$_CSAudioProviderPowerMeterLock
+ __OBJC_METACLASS_RO_$_CSCompanionRuntimeThresholdKeys
+ __OBJC_METACLASS_RO_$_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_METACLASS_RO_$_CSLinwoodEnabledAndAvailableMonitor
+ __OBJC_METACLASS_RO_$_CSRequestMutex
+ __OBJC_METACLASS_RO_$_CSRequestMutexAnalyticsEventManager
+ __OBJC_METACLASS_RO_$_CSRequestMutexAnalyticsSELFEmitter
+ __OBJC_METACLASS_RO_$_CSRequestMutexController
+ __OBJC_METACLASS_RO_$_CSRequestMutexTrackedRequest
+ __OBJC_PROTOCOL_$_CSAudioConsumingStateMonitorProviding
+ __OBJC_PROTOCOL_$_CSRequestMutexAnalyticsEmitting
+ __OBJC_PROTOCOL_$_CSRequestMutexObserver
+ __ZN24CSAudioSpectralMeterImpl14_processWindowEPf
+ __ZN24CSAudioSpectralMeterImpl18resetNormalizationEv
+ __ZN24CSAudioSpectralMeterImpl22setNormalizationTargetEf
+ __ZN24CSAudioSpectralMeterImpl23setNormalizationEnabledEb
+ __ZN24CSAudioSpectralMeterImpl29setNormalizationWindowSecondsEf
+ __ZN24CSAudioSpectralMeterImpl30setNormalizationPrimeThresholdEf
+ __ZN24CSAudioSpectralMeterImpl35setMovingWindowNormalizationEnabledEb
+ ___42+[CSRequestMutexController sharedInstance]_block_invoke
+ ___46+[CSAudioConsumingStateMonitor sharedInstance]_block_invoke
+ ___46-[CSUncompressedAudioLogging _removeAudioFile]_block_invoke
+ ___50+[CSUtils isContinuousConversationDisabledInSiriX]_block_invoke
+ ___50-[CSAudioProvider _forceReleaseAllPowerMeterLocks]_block_invoke
+ ___51-[CSAudioProvider _forceReleasePowerMeterLockFrom:]_block_invoke
+ ___52-[CSFPreferences deviceSelectionTriggerAudioSliceMs]_block_invoke
+ ___53+[CSLinwoodEnabledAndAvailableMonitor sharedInstance]_block_invoke
+ ___53+[CSUtils isRequestLockEnforcingSingleTenancyEnabled]_block_invoke
+ ___54+[CSOnDeviceCompilationUtils onDeviceCompilationQueue]_block_invoke
+ ___55-[CSRequestMutexController requestMutexOwnerDidChange:]_block_invoke
+ ___57+[CSIntelligenceAsrOnServerEnabledMonitor sharedInstance]_block_invoke
+ ___57-[CSAudioConsumingStateMonitor _setAudioConsumingActive:]_block_invoke
+ ___58+[CSUtils isATVFarFieldVoiceTriggerSupportedLanguageCode:]_block_invoke
+ ___58-[CSFPreferences isAudioProviderRingBufferPruningDisabled]_block_invoke
+ ___68-[CSAudioProvider _acquirePowerMeterLockFrom:option:needsBoost12dB:]_block_invoke
+ ___69-[CSIntelligenceAsrOnServerEnabledMonitor _startMonitoringWithQueue:]_block_invoke
+ ___70-[CSRequestMutex _armAutoReleaseForOwner:generation:holdTimeInMillis:]_block_invoke
+ ___73-[CSLinwoodEnabledAndAvailableMonitor _didReceiveSiriCapabilitiesChanged]_block_invoke
+ ___77+[CSUtils(Directory) clearLogFilesInDirectory:matchingPatterns:exceedNumber:]_block_invoke
+ ___80-[CSIntelligenceAsrOnServerEnabledMonitor _didReceiveAsrOnServerEnabledChanged:]_block_invoke
+ ___87+[CSUtils(Directory) _clearLogFilesInDirectory:matchingPatterns:exceedNumber:outError:]_block_invoke
+ ___87+[CSUtils(Directory) _clearLogFilesInDirectory:matchingPatterns:exceedNumber:outError:]_block_invoke_2
+ ___94+[CSFOnDeviceCachedIrPurgingUtils purgeCachedIrForAssetExcludingCurrentAsset:baseCachedIrDir:]_block_invoke
+ ___CSIsJ265_block_invoke
+ ____ensurePools_block_invoke
+ ___block_descriptor_100_e100_i28?0r^{AudioTimeStamp=dQdQ{SMPTETime=ssIIIssss}II}8I16r^{AudioBufferList=I[1{AudioBuffer=II^v}]}20l
+ ___block_descriptor_40_e8_32s_e25_q24?0"NSURL"8"NSURL"16ls32l8
+ ___block_descriptor_42_e8_32s_e5_v8?0ls32l8
+ ___block_descriptor_51_e8_32s40s_e5_v8?0ls32l8s40l8
+ ___block_descriptor_57_e8_32s_e5_v8?0ls32l8
+ __ensurePools.onceToken
+ __siriCapabilitiesDidChange
+ _arc4random
+ _deviceSelectionTriggerAudioSliceMs.durationMs
+ _deviceSelectionTriggerAudioSliceMs.onceToken
+ _isATVFarFieldVoiceTriggerSupportedLanguageCode:.farFieldSupportedLocales
+ _isATVFarFieldVoiceTriggerSupportedLanguageCode:.onceToken
+ _isAudioProviderRingBufferPruningDisabled.disabled
+ _isAudioProviderRingBufferPruningDisabled.onceToken
+ _isContinuousConversationDisabledInSiriX.onceToken
+ _isRequestLockEnforcingSingleTenancyEnabled.onceToken
+ _isRequestLockEnforcingSingleTenancyEnabled.result
+ _kAFSiriCapabilitiesDidChangeNotification
+ _kCSDiagnosticReporterAudioConsumingSessionStale
+ _kCSEventMonitorQueueKey
+ _objc_sync_enter
+ _objc_sync_exit
+ _onDeviceCompilationQueue.onceToken
+ _onDeviceCompilationQueue.queue
+ _os_unfair_recursive_lock_lock
+ _os_unfair_recursive_lock_unlock
+ _rename
+ _sConfigCache
+ _sConfigCacheLock
+ _sConfigStamp
+ _sLargePool
+ _sSmallPool
+ _stat
- +[CSFOnDeviceCachedIrPurgingUtils purgeCachedIrForTrialAssetExcludingCurrentAsset:baseCachedIrDir:]
- +[CSUtils isDeviceSelectionEnabled]
- +[CSUtils isSiriDSPTurnedOn]
- +[CSUtils(Directory) clearLogFilesInDirectory:matchingPattern:exceedNumber:]
- -[CSFPreferences deviceSelectionShazamDuration]
- -[CSUncompressedAudioLogging _moveAudioLoggingToCollectionDirectory:]
- -[CSUncompressedAudioLogging _removeTmpAudioFile]
- -[CSUncompressedAudioLogging setTmpAudioFilePath:]
- -[CSUncompressedAudioLogging setTmpDirectory:]
- -[CSUncompressedAudioLogging tmpAudioFilePath]
- -[CSUncompressedAudioLogging tmpDirectory]
- -[CSVoiceTriggerSecondPassConfig initWithPreTriggerAudioTime:prependingAudioTime:trailingAudioTime:resourcePath:configPathNDAPI:useRecognizerCombination:configPathRecognizer:useKeywordSpotting:phraseConfigs:wearerDetectionConfig:quasarCheckerResultCutOffCount:useTimeBasedTriggerLength:]
- GCC_except_table1343
- GCC_except_table1374
- GCC_except_table1453
- GCC_except_table1457
- GCC_except_table1458
- GCC_except_table1459
- GCC_except_table1460
- GCC_except_table1461
- GCC_except_table1462
- GCC_except_table1463
- GCC_except_table1464
- GCC_except_table1465
- GCC_except_table1472
- GCC_except_table1475
- GCC_except_table1476
- GCC_except_table1481
- GCC_except_table1483
- GCC_except_table1484
- GCC_except_table1487
- GCC_except_table1488
- GCC_except_table1489
- GCC_except_table1491
- GCC_except_table1495
- GCC_except_table1901
- GCC_except_table1902
- GCC_except_table1903
- GCC_except_table1904
- GCC_except_table1905
- GCC_except_table1909
- GCC_except_table1912
- GCC_except_table1913
- GCC_except_table1915
- GCC_except_table1921
- GCC_except_table1928
- GCC_except_table1930
- GCC_except_table1931
- GCC_except_table1952
- GCC_except_table2040
- GCC_except_table2045
- GCC_except_table2105
- GCC_except_table2115
- GCC_except_table2157
- GCC_except_table2158
- GCC_except_table2160
- GCC_except_table2161
- GCC_except_table2167
- GCC_except_table2178
- GCC_except_table2185
- GCC_except_table2228
- GCC_except_table2246
- GCC_except_table2325
- GCC_except_table2435
- GCC_except_table2470
- GCC_except_table260
- GCC_except_table2626
- GCC_except_table2630
- GCC_except_table2709
- GCC_except_table272
- GCC_except_table2720
- GCC_except_table2722
- GCC_except_table2727
- GCC_except_table2729
- GCC_except_table2742
- GCC_except_table2749
- GCC_except_table2751
- GCC_except_table2769
- GCC_except_table2790
- GCC_except_table2885
- GCC_except_table2887
- GCC_except_table2888
- GCC_except_table302
- GCC_except_table3050
- GCC_except_table3191
- GCC_except_table3199
- GCC_except_table3207
- GCC_except_table3217
- GCC_except_table322
- GCC_except_table3221
- GCC_except_table3223
- GCC_except_table3224
- GCC_except_table324
- GCC_except_table325
- GCC_except_table3260
- GCC_except_table3266
- GCC_except_table327
- GCC_except_table3327
- GCC_except_table3331
- GCC_except_table335
- GCC_except_table3386
- GCC_except_table3398
- GCC_except_table3402
- GCC_except_table3409
- GCC_except_table3418
- GCC_except_table3441
- GCC_except_table3442
- GCC_except_table3443
- GCC_except_table3444
- GCC_except_table3469
- GCC_except_table3482
- GCC_except_table3641
- GCC_except_table3701
- GCC_except_table3715
- GCC_except_table3757
- GCC_except_table3758
- GCC_except_table3787
- GCC_except_table3788
- GCC_except_table3790
- GCC_except_table3793
- GCC_except_table3794
- GCC_except_table3795
- GCC_except_table3818
- GCC_except_table3820
- GCC_except_table3824
- GCC_except_table3825
- GCC_except_table3826
- GCC_except_table3829
- GCC_except_table3854
- GCC_except_table3880
- GCC_except_table389
- GCC_except_table3901
- GCC_except_table3921
- GCC_except_table3922
- GCC_except_table3923
- GCC_except_table393
- GCC_except_table3934
- GCC_except_table394
- GCC_except_table395
- GCC_except_table397
- GCC_except_table4026
- GCC_except_table4035
- GCC_except_table4037
- GCC_except_table4038
- GCC_except_table4039
- GCC_except_table4040
- GCC_except_table4043
- GCC_except_table4044
- GCC_except_table4047
- GCC_except_table4048
- GCC_except_table4049
- GCC_except_table4050
- GCC_except_table4051
- GCC_except_table4052
- GCC_except_table4053
- GCC_except_table4054
- GCC_except_table4055
- GCC_except_table4058
- GCC_except_table4059
- GCC_except_table4065
- GCC_except_table4070
- GCC_except_table4071
- GCC_except_table4073
- GCC_except_table4074
- GCC_except_table4077
- GCC_except_table4078
- GCC_except_table4081
- GCC_except_table4082
- GCC_except_table4083
- GCC_except_table4085
- GCC_except_table4086
- GCC_except_table4087
- GCC_except_table4089
- GCC_except_table4090
- GCC_except_table4092
- GCC_except_table4093
- GCC_except_table4094
- GCC_except_table4095
- GCC_except_table4123
- GCC_except_table4173
- GCC_except_table4177
- GCC_except_table4229
- GCC_except_table4236
- GCC_except_table4241
- GCC_except_table4242
- GCC_except_table4263
- GCC_except_table4265
- GCC_except_table4266
- GCC_except_table4267
- GCC_except_table4269
- GCC_except_table4270
- GCC_except_table4271
- GCC_except_table4272
- GCC_except_table4273
- GCC_except_table4274
- GCC_except_table4275
- GCC_except_table4276
- GCC_except_table4288
- GCC_except_table4297
- GCC_except_table4299
- GCC_except_table4300
- GCC_except_table4301
- GCC_except_table4302
- GCC_except_table4303
- GCC_except_table4304
- GCC_except_table4305
- GCC_except_table4307
- GCC_except_table4309
- GCC_except_table4310
- GCC_except_table4311
- GCC_except_table4312
- GCC_except_table4313
- GCC_except_table4314
- GCC_except_table4316
- GCC_except_table4319
- GCC_except_table4321
- GCC_except_table4323
- GCC_except_table4325
- GCC_except_table4327
- GCC_except_table4334
- GCC_except_table4347
- GCC_except_table4348
- GCC_except_table4350
- GCC_except_table4351
- GCC_except_table4353
- GCC_except_table4355
- GCC_except_table4356
- GCC_except_table4357
- GCC_except_table4362
- GCC_except_table4364
- GCC_except_table4368
- GCC_except_table4369
- GCC_except_table4399
- GCC_except_table4511
- GCC_except_table4518
- GCC_except_table4601
- GCC_except_table4668
- GCC_except_table4678
- GCC_except_table4734
- GCC_except_table4735
- GCC_except_table4736
- GCC_except_table4738
- GCC_except_table4739
- GCC_except_table4740
- GCC_except_table4741
- GCC_except_table4742
- GCC_except_table4743
- GCC_except_table4746
- GCC_except_table4748
- GCC_except_table4750
- GCC_except_table4751
- GCC_except_table4789
- GCC_except_table4855
- GCC_except_table4860
- GCC_except_table4901
- GCC_except_table502
- GCC_except_table503
- GCC_except_table536
- GCC_except_table573
- GCC_except_table576
- GCC_except_table581
- GCC_except_table599
- GCC_except_table667
- GCC_except_table671
- GCC_except_table676
- GCC_except_table678
- GCC_except_table841
- GCC_except_table848
- GCC_except_table911
- GCC_except_table912
- GCC_except_table919
- GCC_except_table934
- GCC_except_table935
- GCC_except_table936
- GCC_except_table940
- GCC_except_table941
- GCC_except_table942
- GCC_except_table943
- GCC_except_table944
- GCC_except_table946
- GCC_except_table951
- GCC_except_table952
- GCC_except_table971
- _OBJC_IVAR_$_CSUncompressedAudioLogging._tmpAudioFilePath
- _OBJC_IVAR_$_CSUncompressedAudioLogging._tmpDirectory
- __OBJC_$_CLASS_METHODS_CSFModelConfigDecoder
- ___47-[CSFPreferences deviceSelectionShazamDuration]_block_invoke
- ___49-[CSUncompressedAudioLogging _removeTmpAudioFile]_block_invoke
- ___76+[CSUtils(Directory) clearLogFilesInDirectory:matchingPattern:exceedNumber:]_block_invoke
- ___99+[CSFOnDeviceCachedIrPurgingUtils purgeCachedIrForTrialAssetExcludingCurrentAsset:baseCachedIrDir:]_block_invoke
- ___block_descriptor_80_e100_i28?0r^{AudioTimeStamp=dQdQ{SMPTETime=ssIIIssss}II}8I16r^{AudioBufferList=I[1{AudioBuffer=II^v}]}20l
- _deviceSelectionShazamDuration.atoaDuration
- _deviceSelectionShazamDuration.onceToken
CStrings:
+ "#5\xb1B"
+ "%ld.%09ld:%lld"
+ "%s #output_stream Failed to connect source node to main mixer: %@"
+ "%s #requestLock #analytics MHMutexRequested mhId: %@ { requester: %c, requestedResourceType: %s, successfullyAcquired: 0, currentOwner: %c, holdTimeOfUnspecifiedResourceInMs: %u, holdTimeOfAudioResourceInMs: %u, holdTimeOfASRResourceInMs: %u }"
+ "%s #requestLock #analytics MHMutexRequested mhId: %@ { requester: %c, requestedResourceType: %s, successfullyAcquired: 1 }"
+ "%s #requestLock #analytics mhId %@ isn't a UUID, skipping MHMutexRequested"
+ "%s #requestLock #analytics no mhId yet for local requestId %@, not reporting its acquire"
+ "%s #requestLock #analytics no mhId yet for local requestId %@, not reporting its refusal"
+ "%s #requestLock aggregate owner changed from %s to %s, notifying %lu observer(s)"
+ "%s #requestLock hold of %ld ms for %s expiry superseded, no-op"
+ "%s #requestLock hold of %ld ms for %s request %@ expired: the request that took the hold over never released it, owner now is none"
+ "%s #requestLock hold of %ld ms for %s request %@ expired: the reserving client never started a request, owner now is none"
+ "%s #requestLock lock owner changed but aggregate owner unchanged: %s, %@"
+ "%s #requestLock owner changed from %s to %s, notifying %lu observer(s)"
+ "%s #requestLock releaseAllForRemoteClient: remote client went away holding %s ownership, owner now is none"
+ "%s #requestLock releaseForOwner: %s, requestId: %@, resource: %s, %@"
+ "%s #requestLock releaseForOwner: no-op for %@, nobody holds the mutex"
+ "%s #requestLock releaseForOwner: no-op for %s request %@, %s holds the mutex for %@"
+ "%s #requestLock releaseForOwner: released %s ownership held by %@, released by %@, owner now is none"
+ "%s #requestLock releaseForRemoteClient: %s, requestId: %@, resource: %s, %@"
+ "%s #requestLock releaseForRemoteClient: no-op, remote client does not hold %s ownership for %@ (held for %@)"
+ "%s #requestLock releaseForRemoteClient: released %s ownership held for %@, owner now is none"
+ "%s #requestLock releaseForRequestId: no-op for %@, nobody holds the mutex"
+ "%s #requestLock releaseForRequestId: released %s ownership held by %@, released by %@, owner now is none"
+ "%s #requestLock releaseForRequestId: requestId: %@, resource: %s, %@"
+ "%s #requestLock releaseIfHeldForRequestId: requestId: %@, resource: %s, held for it: %d, %@"
+ "%s #requestLock resource %s is unavailable to owner %s b/c resource %s is already held by %s."
+ "%s #requestLock resources disagree on owner: %s and %s both hold one, reporting %s"
+ "%s #requestLock tryAcquire called when feature, RequestLockEnforcingSingleTenancyEnabled, not enabled"
+ "%s #requestLock tryAcquire for %s request %@: acquired (previous owner: %s for %@, holdTimeInMillis: %ld, remote client: %d)"
+ "%s #requestLock tryAcquire for %s request %@: blocked, %s currently owns the mutex for %@"
+ "%s #requestLock tryAcquireForOwner: %s, requestId: %@, resource: %s, succeeded: %i, %@"
+ "%s #requestLock tryAcquireForRemoteClient: %s, requestId: %@, resource: %s, succeeded: %i, %@"
+ "%s #requestLock tryAcquireForRemoteClient: rejected, no xpcConnectionId supplied"
+ "%s %@: Audio sample does not exist : %@"
+ "%s %@: Failed to remove audio logging : %@"
+ "%s Acquiring listening mic indicator lock from : %{public}@ %@"
+ "%s Acquiring power meter lock from : %{public}@ %@"
+ "%s Acquiring recordModeLock from : %{public}@"
+ "%s Audio consuming session active for %.1fs with no stop notification; resetting stale state"
+ "%s CSAudioProvider[%{public}@]:%{public}@ ask for audio hold stream from %{public}@ for %{public}.2f secs, requestExclaveAudio = %{public}s"
+ "%s CSAudioProvider[%{public}@]:Circular buffer keeps %{public}lu of %{public}lu channels (retainedMask = 0x%{public}llx)"
+ "%s CSAudioProvider[%{public}@]:Clamping exclave lookback from requestedSampleCount = %{public}llu to oldestRetainedSampleCount = %{public}llu"
+ "%s CSAudioProvider[%{public}@]:Remaining audio stream holder requesting audio exfiltration: %{public}lu stream holders"
+ "%s CSAudioProvider[%{public}@]:Set LastFetchedExclaveAudioSampleCount = %{public}llu for exclave lookback (startRecordingHostTime = %{public}llu, currentExclaveAudioSampleCount = %{public}llu)"
+ "%s CSAudioProvider[%{public}@]:Skipping exclave lookback rewind, requestedSampleCount = %{public}llu is not in the past of currentExclaveAudioSampleCount = %{public}llu"
+ "%s Cached decoded model config %{public}@ (%{public}lu top-level keys, %{public}lu cached)"
+ "%s Cannot start monitoring Intelligence ASR on server enablement because it was already started"
+ "%s Clearing listening mic indicator lock property, locks = %tu"
+ "%s Could not read directory %{public}@: %{public}@"
+ "%s ERR: could not decode model config %{public}@: %{public}@"
+ "%s ERR: could not read model config %{public}@"
+ "%s ERR: model config %{public}@ is %{public}@, expected a dictionary"
+ "%s Failed to allocate SelfTap gain scratch buffer; falling back to unity gain"
+ "%s Force releasing all %tu listening mic indicator locks"
+ "%s Force releasing all %tu power meter locks"
+ "%s Ignoring asset processingChannelsBitset=0x%{public}llx, using 0x%{public}llx"
+ "%s Ignoring invalid selfTapGainOverride %.3f; using unity gain"
+ "%s Invalid channel request: channelIdx=%{public}lu, numChannels=%{public}lu"
+ "%s Linwood enabled and available changed to %{public}@"
+ "%s Linwood is enabled and available, processingChannelsBitset=0x%{public}llx"
+ "%s Moving-window normalization %{public}s by override for route '%{public}@'"
+ "%s Optimized OSD config not in asset, falling back to %{public}@"
+ "%s Power meter is not configured yet, dropping audio chunk, heartbeat = %llu"
+ "%s Purged %{public}lu cached model config(s)"
+ "%s Read of pruned channel %{public}lu (retainedMask=0x%{public}llx, reads so far=%{public}llu)"
+ "%s RecordSettings received from AVVC: %@"
+ "%s Releasing listening mic indicator lock from : %{public}@"
+ "%s Releasing listening mic indicator lock from : %{public}@ UUID = %@"
+ "%s Releasing listening mic indicator lock from = %{public}@"
+ "%s Releasing power meter lock from : %{public}@"
+ "%s Releasing recordModeLock from : %{public}@"
+ "%s Releasing recordModeLock from : %{public}@ UUID = %@"
+ "%s Second pass allowedChannelsBitset=0x%{public}llx, allowedChannelsBitset_linwood=0x%{public}llx"
+ "%s Secure sensor not allowed within %{public}.0fms, last status = %{public}d"
+ "%s SelfTap gain override applied: %.3fx (%.2f dB)"
+ "%s Setting listening mic indicator lock property, locks = %tu"
+ "%s Spectral meter moving-window normalization enabled (far-field path)"
+ "%s Spectral meter normalization enabled (CarPlay path)"
+ "%s Start monitoring: Intelligence ASR on server enablement"
+ "%s Start monitoring: Linwood enabled and available, Linwood is %{public}@"
+ "%s Stop monitoring: Intelligence ASR on server enablement"
+ "%s Stop monitoring: Linwood enabled and available"
+ "%s Updating audio device info : recordRoute[%{public}@] deviceId[%{public}@] isRemoteDevice[%d]"
+ "%s asset specified as nil for purging"
+ "%s mil2bnns model config not found, using default options: %@"
+ "%s no cached ir directory for model type: %lu"
+ "%s numChannels: %{public}lu, retainedChannels: %{public}lu, retainedMask: 0x%{public}llx, recordingDuration: %{public}f, sampleRate: %{public}f"
+ "+[CSFModelConfigDecoder purgeCachedConfigs]"
+ "+[CSFOnDeviceCachedIrPurgingUtils purgeCachedIrForAssetExcludingCurrentAsset:baseCachedIrDir:]"
+ "+[CSFOnDeviceCachedIrPurgingUtils removeCachedIrsForModelType:]"
+ "+[CSUtils(Directory) _clearLogFilesInDirectory:matchingPatterns:exceedNumber:outError:]"
+ "+[CSVoiceTriggerFirstPassConfigDecoder decodeConfigFrom:shouldExcludeBSSChannels:isLinwoodEnabledAndAvailable:]"
+ "-[CSAsset _optimizedOSDConfigPath]"
+ "-[CSAudioCircularBuffer initWithNumChannels:recordingDuration:samplingRate:audioTimeConverter:retainedChannelMask:]"
+ "-[CSAudioConsumingStateMonitor isAudioConsumingSessionActive]"
+ "-[CSAudioPowerProvider _deactivateLocked]"
+ "-[CSAudioProvider _acquirePowerMeterLockFrom:option:needsBoost12dB:]"
+ "-[CSAudioProvider _forceReleaseAllListeningMicIndicatorLocks]"
+ "-[CSAudioProvider _forceReleaseAllPowerMeterLocks]"
+ "-[CSAudioProvider _forceReleasePowerMeterLockFrom:]"
+ "-[CSAudioProvider _rewindExclaveCursorForLookbackWithOption:]"
+ "-[CSAudioRecorder recordSettingsWithStreamHandleId:]"
+ "-[CSIntelligenceAsrOnServerEnabledMonitor _startMonitoringWithQueue:]"
+ "-[CSIntelligenceAsrOnServerEnabledMonitor _stopMonitoring]"
+ "-[CSLinwoodEnabledAndAvailableMonitor _didReceiveSiriCapabilitiesChanged]"
+ "-[CSLinwoodEnabledAndAvailableMonitor _startMonitoringWithQueue:]"
+ "-[CSLinwoodEnabledAndAvailableMonitor _stopMonitoring]"
+ "-[CSRequestMutex _armAutoReleaseForOwner:generation:holdTimeInMillis:]_block_invoke"
+ "-[CSRequestMutex _notifyOwnerDidChangeFrom:to:]"
+ "-[CSRequestMutex _tryAcquireForOwner:client:requestId:holdTimeInMillis:]"
+ "-[CSRequestMutex releaseAllForRemoteClient:]"
+ "-[CSRequestMutex releaseForOwner:requestId:]"
+ "-[CSRequestMutex releaseForRemoteClient:requestId:isCompanionRequest:]"
+ "-[CSRequestMutex releaseForRequestId:]"
+ "-[CSRequestMutex tryAcquireForRemoteClient:requestId:isCompanionRequest:holdTimeInMillis:]"
+ "-[CSRequestMutexAnalyticsEventManager acquisitionRefusedForRequestId:mhId:requester:resourceType:snapshot:]"
+ "-[CSRequestMutexAnalyticsEventManager acquisitionSucceededForRequestId:mhId:requester:resourceType:]"
+ "-[CSRequestMutexAnalyticsSELFEmitter _emitMutexRequested:forMhId:]"
+ "-[CSRequestMutexAnalyticsSELFEmitter emitFirstAcquisitionForMhId:requester:requestedResourceType:]"
+ "-[CSRequestMutexAnalyticsSELFEmitter emitFirstRefusalForMhId:requester:requestedResourceType:snapshot:]"
+ "-[CSRequestMutexController _aggregateOwnersRuntimeType]"
+ "-[CSRequestMutexController _areAllResourcesAvailableToAcquireByOwner:resourceType:]"
+ "-[CSRequestMutexController _publishAggregateOwnerIfChanged]"
+ "-[CSRequestMutexController releaseForOwner:requestId:resourceType:]"
+ "-[CSRequestMutexController releaseForRemoteClient:requestId:isCompanionRequest:resourceType:]"
+ "-[CSRequestMutexController releaseForRequestId:resourceType:]"
+ "-[CSRequestMutexController releaseIfHeldForRequestId:resourceType:]"
+ "-[CSRequestMutexController tryAcquireForOwner:requestId:mhId:resourceType:]"
+ "-[CSRequestMutexController tryAcquireForRemoteClient:requestId:isCompanionRequest:resourceType:holdTimeInMillis:]"
+ "-[CSUncompressedAudioLogging _removeAudioFile]_block_invoke"
+ ".%u"
+ ".bnnsir"
+ "AppleTV18,1"
+ "BluetoothDoAP"
+ "BuiltIn"
+ "CSAudioRecordTypeOdeonProxyVoiceTrigger"
+ "CSAudioRecordTypePullDownGesture"
+ "CSOnDeviceCompilationQueue"
+ "CSRequestMutex.autoRelease"
+ "CSRequestMutexController.observerNotification"
+ "CoreSpeechMil2BnnsCache"
+ "Could not move compiled BNNSIR to %@: %s"
+ "Device Selection Trigger Audio Slice Ms"
+ "Disable Audio Provider Ring Buffer Channel Pruning"
+ "IntutiveConvAudioCapture"
+ "IntutiveConvAudioCaptureHolding"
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
+ "LocalAttendingInitiator"
+ "LocalAttendingInitiatorHolding"
+ "NotHeld"
+ "OpportuneSpeakListener"
+ "OpportuneSpeakListenerHolding"
+ "SiriHolding"
+ "SiriRecordStartAlert"
+ "VoiceTriggerTraining"
+ "[serverAudioSentByClient = %@]"
+ "_optimized"
+ "allowedChannelsBitset"
+ "allowedChannelsBitset_linwood"
+ "appletv"
+ "audio"
+ "audioConsumingSessionStale"
+ "audioaccessory"
+ "companion"
+ "de-AT"
+ "de-CH"
+ "en-IE"
+ "en-IN"
+ "en-NZ"
+ "en-ZA"
+ "enabled and available"
+ "es-CL"
+ "es-ES"
+ "es-MX"
+ "es-US"
+ "fi-FI"
+ "fr-BE"
+ "fr-CH"
+ "he-IL"
+ "homeaccessory"
+ "ipad"
+ "iphone"
+ "local"
+ "nb-NO"
+ "nl-BE"
+ "nl-NL"
+ "none"
+ "not enabled or not available"
+ "override_selftap_gain"
+ "processingChannelsBitset_linwood"
+ "pt-BR"
+ "pt-PT"
+ "request_lock"
+ "resourceOwners: (%c, %c, %c)"
+ "serverAudioSentByClient"
+ "spectral_meter_normalization_enabled"
+ "spectral_meter_normalization_prime_threshold"
+ "spectral_meter_normalization_target"
+ "spectral_meter_normalization_window_seconds"
+ "startAlertBehavior=%ld"
+ "support_mindpalace_ambient"
+ "sv-SE"
+ "unspecified"
+ "vision"
+ "watch"
+ "zh-TW"
+ "\xf0\"1"
- "%s %@: Failed to move audio logging %@"
- "%s %@: Failed to remove audio logging in the tmp : %@"
- "%s Acquiring listening mic indicator lock from : %d %@"
- "%s Acquiring recordModeLock from : %d"
- "%s CSAudioProvider[%{public}@]:%{public}@ ask for audio hold stream for %{public}f"
- "%s Clearing listening mic indicator lock property"
- "%s ERR: metaData is nil, defaulting to NO for %{public}@"
- "%s ERR: read metafile %{public}@ failed with %{public}@ - defaulting to NO"
- "%s Releasing listening mic indicator lock UUID = %@"
- "%s Releasing listening mic indicator lock from : %d"
- "%s Releasing listening mic indicator lock from = %d"
- "%s Releasing recordModeLock from : %d"
- "%s Releasing recordModeLock lock UUID = %@"
- "%s Setting listening mic indicator lock property"
- "%s numChannels: %{public}lu, recordingDuration: %{public}f, sampleRate: %{public}f"
- "+[CSFOnDeviceCachedIrPurgingUtils purgeCachedIrForTrialAssetExcludingCurrentAsset:baseCachedIrDir:]"
- "+[CSVoiceTriggerFirstPassConfigDecoder decodeConfigFrom:]"
- "-[CSAudioCircularBuffer initWithNumChannels:recordingDuration:samplingRate:audioTimeConverter:]"
- "-[CSAudioPowerProvider deactivate]"
- "-[CSUncompressedAudioLogging _moveAudioLoggingToCollectionDirectory:]"
- "-[CSUncompressedAudioLogging _removeTmpAudioFile]_block_invoke"
- "CSOnDeviceCompilationHanlder"
- "Conclaves"
- "Device Selection Shazam Duration"
- "com_apple_audiomxd_conclave"
- "config file not found for %@"
- "support_audio_streaming"
```
