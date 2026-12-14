## CoreSpeechFoundation

> `/System/Library/PrivateFrameworks/CoreSpeechFoundation.framework/CoreSpeechFoundation`

```diff

-3605.32.1.0.0
-  __TEXT.__text: 0xcfe90
-  __TEXT.__objc_methlist: 0xdd20
-  __TEXT.__const: 0x1078
+3610.19.5.11.2
+  __TEXT.__text: 0xd5a18
+  __TEXT.__objc_methlist: 0xe358
+  __TEXT.__const: 0x1088
   __TEXT.__dlopen_cstrs: 0x24a
   __TEXT.__constg_swiftt: 0x2cc
   __TEXT.__swift5_typeref: 0x1dc
   __TEXT.__swift5_builtin: 0x28
   __TEXT.__swift5_types: 0x30
-  __TEXT.__cstring: 0x16dbe
+  __TEXT.__cstring: 0x17886
   __TEXT.__swift5_reflstr: 0x278
   __TEXT.__swift5_assocty: 0x78
   __TEXT.__swift5_fieldmd: 0x250
   __TEXT.__swift5_proto: 0x74
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__gcc_except_tab: 0x3e08
-  __TEXT.__oslogstring: 0x120ca
-  __TEXT.__unwind_info: 0x3f08
+  __TEXT.__gcc_except_tab: 0x3eec
+  __TEXT.__oslogstring: 0x132b7
+  __TEXT.__unwind_info: 0x4030
   __TEXT.__eh_frame: 0x270
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2958
-  __DATA_CONST.__objc_classlist: 0x758
+  __DATA_CONST.__const: 0x29f0
+  __DATA_CONST.__objc_classlist: 0x798
   __DATA_CONST.__objc_catlist: 0x58
-  __DATA_CONST.__objc_protolist: 0x228
+  __DATA_CONST.__objc_protolist: 0x238
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x18
-  __DATA_CONST.__objc_selrefs: 0x76d0
+  __DATA_CONST.__objc_selrefs: 0x79f8
   __DATA_CONST.__objc_protorefs: 0x30
-  __DATA_CONST.__objc_superrefs: 0x578
+  __DATA_CONST.__objc_superrefs: 0x5a0
   __DATA_CONST.__objc_arraydata: 0x1c8
-  __DATA_CONST.__got: 0x1048
-  __AUTH_CONST.__const: 0x1b80
-  __AUTH_CONST.__cfstring: 0x9d20
-  __AUTH_CONST.__objc_const: 0x152f0
+  __DATA_CONST.__got: 0x1098
+  __AUTH_CONST.__const: 0x1c40
+  __AUTH_CONST.__cfstring: 0xa0c0
+  __AUTH_CONST.__objc_const: 0x15de0
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__objc_dictobj: 0x1e0
-  __AUTH_CONST.__objc_intobj: 0x4e0
+  __AUTH_CONST.__objc_intobj: 0x4f8
   __AUTH_CONST.__objc_arrayobj: 0xa8
   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__objc_floatobj: 0x1a0
-  __AUTH_CONST.__auth_got: 0xfc8
-  __AUTH.__objc_data: 0x218
-  __DATA.__objc_ivar: 0xde4
-  __DATA.__data: 0x1a60
-  __DATA.__bss: 0x1588
+  __AUTH_CONST.__auth_got: 0x1010
+  __AUTH.__objc_data: 0x498
+  __DATA.__objc_ivar: 0xe78
+  __DATA.__data: 0x1b20
+  __DATA.__bss: 0x15f0
   __DATA_DIRTY.__objc_data: 0x4810
   __DATA_DIRTY.__data: 0x2e8
   __DATA_DIRTY.__bss: 0x668

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 5329
-  Symbols:   9989
-  CStrings:  3836
+  Functions: 5458
+  Symbols:   10243
+  CStrings:  3957
 
Symbols:
+ +[CSCompanionRuntimeThresholdKeys _originatingPlatformForSelfPlatform:servingPlatform:]
+ +[CSCompanionRuntimeThresholdKeys devicePrefixForPlatform:]
+ +[CSCompanionRuntimeThresholdKeys micSourceForRecordRoute:]
+ +[CSCompanionRuntimeThresholdKeys overrideKeyForSelfPlatform:servingPlatform:recordRoute:]
+ +[CSCompanionRuntimeThresholdKeys sectionKeysForSelfPlatform:servingPlatform:recordRoute:]
+ +[CSConfig audioProviderRetainedChannelBitsetForNumChannels:]
+ +[CSConfig audioProviderRetainedChannelBitsetForNumChannels:isHorseman:isPebble:horsemanDeviceType:pruningDisabled:fullRingDumpEnabled:]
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
+ +[CSUtils isAttendingOSDQuietModeEnabled]
+ +[CSUtils isDeviceSelectionParticipating]
+ +[CSUtils isDeviceSelectionShadowModeEnabled]
+ +[CSUtils isRequestLockEnforcingSingleTenancyEnabled]
+ +[CSUtils shouldExcludeBSSChannelsFromVoiceTrigger]
+ +[CSUtils shouldReuseLiveEmbeddingForCCProfile]
+ +[CSUtils supportMindPalaceAmbient]
+ +[CSUtils supportsVoiceTriggerAssetChannelSelection]
+ +[CSVoiceTriggerFirstPassConfigDecoder _processingChannelsBitSetWithoutBSS:]
+ +[CSVoiceTriggerFirstPassConfigDecoder decodeConfigFrom:shouldExcludeBSSChannels:]
+ +[CSVoiceTriggerFirstPassConfigDecoder decodeConfigFrom:shouldExcludeBSSChannels:isLinwoodEnabledAndAvailable:]
+ -[CSAsset _optimizedOSDConfigPath]
+ -[CSAsset _osdConfigPathForLinwoodEnabled:]
+ -[CSAsset osdConfigPath]
+ -[CSAudioCircularBuffer initWithNumChannels:recordingDuration:samplingRate:audioTimeConverter:retainedChannelMask:]
+ -[CSAudioCircularBuffer numRetainedChannels]
+ -[CSAudioCircularBuffer prunedChannelReadCount]
+ -[CSAudioPowerProvider _deactivateLocked]
+ -[CSAudioProvider isExclaveCursorRewindPending]
+ -[CSAudioProvider setIsExclaveCursorRewindPending:]
+ -[CSAudioStartStreamOption serverAudioSentByClient]
+ -[CSAudioStartStreamOption setServerAudioSentByClient:]
+ -[CSExclaveRecordClient setRaiseToSpeakDeviceOrientation:]
+ -[CSFMil2bnnsCompilationConfig _setOptionsFromDictionary:]
+ -[CSFPreferences deviceSelectionTriggerAudioSliceMs]
+ -[CSFPreferences isAudioProviderRingBufferPruningDisabled]
+ -[CSFPreferences selfTapGainOverride]
+ -[CSFPreferences spectralMeterNormalizationEnabledOverride]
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
+ GCC_except_table1382
+ GCC_except_table1413
+ GCC_except_table1496
+ GCC_except_table1502
+ GCC_except_table1503
+ GCC_except_table1504
+ GCC_except_table1505
+ GCC_except_table1507
+ GCC_except_table1517
+ GCC_except_table1521
+ GCC_except_table1526
+ GCC_except_table1528
+ GCC_except_table1529
+ GCC_except_table1533
+ GCC_except_table1534
+ GCC_except_table1536
+ GCC_except_table1540
+ GCC_except_table1552
+ GCC_except_table1942
+ GCC_except_table1943
+ GCC_except_table1944
+ GCC_except_table1945
+ GCC_except_table1946
+ GCC_except_table1950
+ GCC_except_table1953
+ GCC_except_table1962
+ GCC_except_table1969
+ GCC_except_table1971
+ GCC_except_table1987
+ GCC_except_table1993
+ GCC_except_table2081
+ GCC_except_table2086
+ GCC_except_table2151
+ GCC_except_table2163
+ GCC_except_table2205
+ GCC_except_table2206
+ GCC_except_table2208
+ GCC_except_table2217
+ GCC_except_table2229
+ GCC_except_table2236
+ GCC_except_table2279
+ GCC_except_table2297
+ GCC_except_table2380
+ GCC_except_table2492
+ GCC_except_table2527
+ GCC_except_table2700
+ GCC_except_table2704
+ GCC_except_table2783
+ GCC_except_table2794
+ GCC_except_table2796
+ GCC_except_table2803
+ GCC_except_table2816
+ GCC_except_table2823
+ GCC_except_table2825
+ GCC_except_table2843
+ GCC_except_table2864
+ GCC_except_table2911
+ GCC_except_table2915
+ GCC_except_table2968
+ GCC_except_table2970
+ GCC_except_table2971
+ GCC_except_table3141
+ GCC_except_table3282
+ GCC_except_table3290
+ GCC_except_table3298
+ GCC_except_table3308
+ GCC_except_table3312
+ GCC_except_table3314
+ GCC_except_table3315
+ GCC_except_table3351
+ GCC_except_table3357
+ GCC_except_table3421
+ GCC_except_table3425
+ GCC_except_table3480
+ GCC_except_table3492
+ GCC_except_table3496
+ GCC_except_table3503
+ GCC_except_table3515
+ GCC_except_table3539
+ GCC_except_table3540
+ GCC_except_table3541
+ GCC_except_table3542
+ GCC_except_table3567
+ GCC_except_table3580
+ GCC_except_table3775
+ GCC_except_table3849
+ GCC_except_table3891
+ GCC_except_table3892
+ GCC_except_table3921
+ GCC_except_table3922
+ GCC_except_table3924
+ GCC_except_table3927
+ GCC_except_table3928
+ GCC_except_table3929
+ GCC_except_table3953
+ GCC_except_table3955
+ GCC_except_table3960
+ GCC_except_table3961
+ GCC_except_table3962
+ GCC_except_table3970
+ GCC_except_table3996
+ GCC_except_table4022
+ GCC_except_table4043
+ GCC_except_table4063
+ GCC_except_table4064
+ GCC_except_table4065
+ GCC_except_table4066
+ GCC_except_table4076
+ GCC_except_table4181
+ GCC_except_table4182
+ GCC_except_table4185
+ GCC_except_table4186
+ GCC_except_table4189
+ GCC_except_table4190
+ GCC_except_table4191
+ GCC_except_table4192
+ GCC_except_table4193
+ GCC_except_table4194
+ GCC_except_table4195
+ GCC_except_table4196
+ GCC_except_table4197
+ GCC_except_table4200
+ GCC_except_table4201
+ GCC_except_table4207
+ GCC_except_table4210
+ GCC_except_table4212
+ GCC_except_table4213
+ GCC_except_table4215
+ GCC_except_table4216
+ GCC_except_table4219
+ GCC_except_table4220
+ GCC_except_table4223
+ GCC_except_table4224
+ GCC_except_table4225
+ GCC_except_table4227
+ GCC_except_table4228
+ GCC_except_table4229
+ GCC_except_table4231
+ GCC_except_table4232
+ GCC_except_table4234
+ GCC_except_table4235
+ GCC_except_table4236
+ GCC_except_table4237
+ GCC_except_table4265
+ GCC_except_table427
+ GCC_except_table4315
+ GCC_except_table4319
+ GCC_except_table4370
+ GCC_except_table4371
+ GCC_except_table4378
+ GCC_except_table4379
+ GCC_except_table4380
+ GCC_except_table4381
+ GCC_except_table4383
+ GCC_except_table4405
+ GCC_except_table4407
+ GCC_except_table4409
+ GCC_except_table4411
+ GCC_except_table4413
+ GCC_except_table4414
+ GCC_except_table4415
+ GCC_except_table4416
+ GCC_except_table4417
+ GCC_except_table4418
+ GCC_except_table4430
+ GCC_except_table4439
+ GCC_except_table4443
+ GCC_except_table4444
+ GCC_except_table4445
+ GCC_except_table4446
+ GCC_except_table4451
+ GCC_except_table4452
+ GCC_except_table4455
+ GCC_except_table4456
+ GCC_except_table4458
+ GCC_except_table4460
+ GCC_except_table4461
+ GCC_except_table4463
+ GCC_except_table4465
+ GCC_except_table4467
+ GCC_except_table4469
+ GCC_except_table4476
+ GCC_except_table4489
+ GCC_except_table4490
+ GCC_except_table4492
+ GCC_except_table4493
+ GCC_except_table4495
+ GCC_except_table4497
+ GCC_except_table4498
+ GCC_except_table4499
+ GCC_except_table4504
+ GCC_except_table4506
+ GCC_except_table4510
+ GCC_except_table4511
+ GCC_except_table4541
+ GCC_except_table4702
+ GCC_except_table4709
+ GCC_except_table4792
+ GCC_except_table4881
+ GCC_except_table4891
+ GCC_except_table4947
+ GCC_except_table4948
+ GCC_except_table4949
+ GCC_except_table4951
+ GCC_except_table4952
+ GCC_except_table4953
+ GCC_except_table4954
+ GCC_except_table4955
+ GCC_except_table4957
+ GCC_except_table4959
+ GCC_except_table4960
+ GCC_except_table4962
+ GCC_except_table4964
+ GCC_except_table4965
+ GCC_except_table4967
+ GCC_except_table5003
+ GCC_except_table5069
+ GCC_except_table5074
+ GCC_except_table5115
+ GCC_except_table512
+ GCC_except_table513
+ GCC_except_table5181
+ GCC_except_table548
+ GCC_except_table585
+ GCC_except_table593
+ GCC_except_table611
+ GCC_except_table679
+ GCC_except_table688
+ GCC_except_table690
+ GCC_except_table853
+ GCC_except_table860
+ GCC_except_table923
+ GCC_except_table924
+ GCC_except_table931
+ GCC_except_table932
+ GCC_except_table956
+ GCC_except_table957
+ GCC_except_table961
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
+ _OBJC_IVAR_$_CSAudioPowerProvider._cachedSpectralNormalizationEnabledOverride
+ _OBJC_IVAR_$_CSAudioPowerProvider._deactivateLock
+ _OBJC_IVAR_$_CSAudioPowerProvider._selfTapGain
+ _OBJC_IVAR_$_CSAudioPowerProvider._selfTapScratchBuffer
+ _OBJC_IVAR_$_CSAudioPowerProvider._selfTapScratchCapacity
+ _OBJC_IVAR_$_CSAudioPowerProvider._unconfiguredPowerMeterDropHeartbeat
+ _OBJC_IVAR_$_CSAudioProvider._isExclaveCursorRewindPending
+ _OBJC_IVAR_$_CSAudioStartStreamOption._serverAudioSentByClient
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
+ _OBJC_METACLASS_$_CSCompanionRuntimeThresholdKeys
+ _OBJC_METACLASS_$_CSIntelligenceAsrOnServerEnabledMonitor
+ _OBJC_METACLASS_$_CSLinwoodEnabledAndAvailableMonitor
+ _OBJC_METACLASS_$_CSRequestMutex
+ _OBJC_METACLASS_$_CSRequestMutexAnalyticsEventManager
+ _OBJC_METACLASS_$_CSRequestMutexAnalyticsSELFEmitter
+ _OBJC_METACLASS_$_CSRequestMutexController
+ _OBJC_METACLASS_$_CSRequestMutexTrackedRequest
+ __OBJC_$_CLASS_METHODS_CSCompanionRuntimeThresholdKeys
+ __OBJC_$_CLASS_METHODS_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_$_CLASS_METHODS_CSLinwoodEnabledAndAvailableMonitor
+ __OBJC_$_CLASS_METHODS_CSRequestMutex
+ __OBJC_$_CLASS_METHODS_CSRequestMutexController
+ __OBJC_$_INSTANCE_METHODS_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_$_INSTANCE_METHODS_CSLinwoodEnabledAndAvailableMonitor
+ __OBJC_$_INSTANCE_METHODS_CSRequestMutex
+ __OBJC_$_INSTANCE_METHODS_CSRequestMutexAnalyticsEventManager
+ __OBJC_$_INSTANCE_METHODS_CSRequestMutexAnalyticsSELFEmitter
+ __OBJC_$_INSTANCE_METHODS_CSRequestMutexController
+ __OBJC_$_INSTANCE_METHODS_CSRequestMutexTrackedRequest
+ __OBJC_$_INSTANCE_VARIABLES_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_$_INSTANCE_VARIABLES_CSLinwoodEnabledAndAvailableMonitor
+ __OBJC_$_INSTANCE_VARIABLES_CSRequestMutex
+ __OBJC_$_INSTANCE_VARIABLES_CSRequestMutexAnalyticsEventManager
+ __OBJC_$_INSTANCE_VARIABLES_CSRequestMutexController
+ __OBJC_$_INSTANCE_VARIABLES_CSRequestMutexTrackedRequest
+ __OBJC_$_PROP_LIST_CSRequestMutex
+ __OBJC_$_PROP_LIST_CSRequestMutexAnalyticsSELFEmitter
+ __OBJC_$_PROP_LIST_CSRequestMutexController
+ __OBJC_$_PROP_LIST_CSRequestMutexTrackedRequest
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSRequestMutexAnalyticsEmitting
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSRequestMutexObserver
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSRequestMutexAnalyticsEmitting
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSRequestMutexObserver
+ __OBJC_$_PROTOCOL_REFS_CSRequestMutexAnalyticsEmitting
+ __OBJC_$_PROTOCOL_REFS_CSRequestMutexObserver
+ __OBJC_CLASS_PROTOCOLS_$_CSRequestMutexAnalyticsSELFEmitter
+ __OBJC_CLASS_PROTOCOLS_$_CSRequestMutexController
+ __OBJC_CLASS_RO_$_CSCompanionRuntimeThresholdKeys
+ __OBJC_CLASS_RO_$_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_CLASS_RO_$_CSLinwoodEnabledAndAvailableMonitor
+ __OBJC_CLASS_RO_$_CSRequestMutex
+ __OBJC_CLASS_RO_$_CSRequestMutexAnalyticsEventManager
+ __OBJC_CLASS_RO_$_CSRequestMutexAnalyticsSELFEmitter
+ __OBJC_CLASS_RO_$_CSRequestMutexController
+ __OBJC_CLASS_RO_$_CSRequestMutexTrackedRequest
+ __OBJC_LABEL_PROTOCOL_$_CSRequestMutexAnalyticsEmitting
+ __OBJC_LABEL_PROTOCOL_$_CSRequestMutexObserver
+ __OBJC_METACLASS_RO_$_CSCompanionRuntimeThresholdKeys
+ __OBJC_METACLASS_RO_$_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_METACLASS_RO_$_CSLinwoodEnabledAndAvailableMonitor
+ __OBJC_METACLASS_RO_$_CSRequestMutex
+ __OBJC_METACLASS_RO_$_CSRequestMutexAnalyticsEventManager
+ __OBJC_METACLASS_RO_$_CSRequestMutexAnalyticsSELFEmitter
+ __OBJC_METACLASS_RO_$_CSRequestMutexController
+ __OBJC_METACLASS_RO_$_CSRequestMutexTrackedRequest
+ __OBJC_PROTOCOL_$_CSRequestMutexAnalyticsEmitting
+ __OBJC_PROTOCOL_$_CSRequestMutexObserver
+ ___42+[CSRequestMutexController sharedInstance]_block_invoke
+ ___46-[CSUncompressedAudioLogging _removeAudioFile]_block_invoke
+ ___52-[CSFPreferences deviceSelectionTriggerAudioSliceMs]_block_invoke
+ ___53+[CSLinwoodEnabledAndAvailableMonitor sharedInstance]_block_invoke
+ ___53+[CSUtils isRequestLockEnforcingSingleTenancyEnabled]_block_invoke
+ ___54+[CSOnDeviceCompilationUtils onDeviceCompilationQueue]_block_invoke
+ ___55-[CSRequestMutexController requestMutexOwnerDidChange:]_block_invoke
+ ___57+[CSIntelligenceAsrOnServerEnabledMonitor sharedInstance]_block_invoke
+ ___58-[CSFPreferences isAudioProviderRingBufferPruningDisabled]_block_invoke
+ ___69-[CSIntelligenceAsrOnServerEnabledMonitor _startMonitoringWithQueue:]_block_invoke
+ ___70-[CSRequestMutex _armAutoReleaseForOwner:generation:holdTimeInMillis:]_block_invoke
+ ___73-[CSLinwoodEnabledAndAvailableMonitor _didReceiveSiriCapabilitiesChanged]_block_invoke
+ ___80-[CSIntelligenceAsrOnServerEnabledMonitor _didReceiveAsrOnServerEnabledChanged:]_block_invoke
+ ___94+[CSFOnDeviceCachedIrPurgingUtils purgeCachedIrForAssetExcludingCurrentAsset:baseCachedIrDir:]_block_invoke
+ ___block_descriptor_100_e100_i28?0r^{AudioTimeStamp=dQdQ{SMPTETime=ssIIIssss}II}8I16r^{AudioBufferList=I[1{AudioBuffer=II^v}]}20l
+ ___block_descriptor_57_e8_32s_e5_v8?0ls32l8
+ __siriCapabilitiesDidChange
+ _arc4random
+ _deviceSelectionTriggerAudioSliceMs.durationMs
+ _deviceSelectionTriggerAudioSliceMs.onceToken
+ _isAudioProviderRingBufferPruningDisabled.disabled
+ _isAudioProviderRingBufferPruningDisabled.onceToken
+ _isAudioStreamProvidingEnabled.result
+ _isRequestLockEnforcingSingleTenancyEnabled.onceToken
+ _isRequestLockEnforcingSingleTenancyEnabled.result
+ _kAFSiriCapabilitiesDidChangeNotification
+ _objc_sync_enter
+ _objc_sync_exit
+ _onDeviceCompilationQueue.onceToken
+ _onDeviceCompilationQueue.queue
+ _os_unfair_recursive_lock_lock
+ _os_unfair_recursive_lock_unlock
+ _rename
- +[CSFOnDeviceCachedIrPurgingUtils purgeCachedIrForTrialAssetExcludingCurrentAsset:baseCachedIrDir:]
- +[CSUtils isDeviceSelectionEnabled]
- -[CSFPreferences deviceSelectionShazamDuration]
- -[CSUncompressedAudioLogging _moveAudioLoggingToCollectionDirectory:]
- -[CSUncompressedAudioLogging _removeTmpAudioFile]
- -[CSUncompressedAudioLogging setTmpAudioFilePath:]
- -[CSUncompressedAudioLogging setTmpDirectory:]
- -[CSUncompressedAudioLogging tmpAudioFilePath]
- -[CSUncompressedAudioLogging tmpDirectory]
- -[CSVoiceTriggerSecondPassConfig initWithPreTriggerAudioTime:prependingAudioTime:trailingAudioTime:resourcePath:configPathNDAPI:useRecognizerCombination:configPathRecognizer:useKeywordSpotting:phraseConfigs:wearerDetectionConfig:quasarCheckerResultCutOffCount:useTimeBasedTriggerLength:]
- GCC_except_table1363
- GCC_except_table1394
- GCC_except_table1477
- GCC_except_table1481
- GCC_except_table1482
- GCC_except_table1483
- GCC_except_table1484
- GCC_except_table1485
- GCC_except_table1486
- GCC_except_table1487
- GCC_except_table1488
- GCC_except_table1489
- GCC_except_table1497
- GCC_except_table1509
- GCC_except_table1512
- GCC_except_table1513
- GCC_except_table1514
- GCC_except_table1516
- GCC_except_table1927
- GCC_except_table1928
- GCC_except_table1929
- GCC_except_table1930
- GCC_except_table1931
- GCC_except_table1935
- GCC_except_table1938
- GCC_except_table1939
- GCC_except_table1941
- GCC_except_table1947
- GCC_except_table1957
- GCC_except_table1978
- GCC_except_table2066
- GCC_except_table2071
- GCC_except_table2134
- GCC_except_table2146
- GCC_except_table2188
- GCC_except_table2189
- GCC_except_table2191
- GCC_except_table2192
- GCC_except_table2198
- GCC_except_table2216
- GCC_except_table2259
- GCC_except_table2277
- GCC_except_table2358
- GCC_except_table2470
- GCC_except_table2505
- GCC_except_table2676
- GCC_except_table2680
- GCC_except_table2759
- GCC_except_table2770
- GCC_except_table2772
- GCC_except_table2777
- GCC_except_table2779
- GCC_except_table2792
- GCC_except_table2799
- GCC_except_table2819
- GCC_except_table2840
- GCC_except_table2887
- GCC_except_table2891
- GCC_except_table2944
- GCC_except_table2946
- GCC_except_table2947
- GCC_except_table3113
- GCC_except_table3254
- GCC_except_table3262
- GCC_except_table3270
- GCC_except_table3280
- GCC_except_table3284
- GCC_except_table3286
- GCC_except_table3287
- GCC_except_table3323
- GCC_except_table3329
- GCC_except_table3390
- GCC_except_table3394
- GCC_except_table3449
- GCC_except_table3461
- GCC_except_table3465
- GCC_except_table3472
- GCC_except_table3484
- GCC_except_table3508
- GCC_except_table3509
- GCC_except_table3510
- GCC_except_table3511
- GCC_except_table3536
- GCC_except_table3549
- GCC_except_table3719
- GCC_except_table3779
- GCC_except_table3793
- GCC_except_table3836
- GCC_except_table3865
- GCC_except_table3866
- GCC_except_table3868
- GCC_except_table3871
- GCC_except_table3872
- GCC_except_table3873
- GCC_except_table3896
- GCC_except_table3898
- GCC_except_table3903
- GCC_except_table3904
- GCC_except_table3905
- GCC_except_table3913
- GCC_except_table3939
- GCC_except_table3965
- GCC_except_table3986
- GCC_except_table4006
- GCC_except_table4007
- GCC_except_table4008
- GCC_except_table4009
- GCC_except_table4019
- GCC_except_table4110
- GCC_except_table4111
- GCC_except_table4120
- GCC_except_table4122
- GCC_except_table4123
- GCC_except_table4124
- GCC_except_table4125
- GCC_except_table4128
- GCC_except_table4129
- GCC_except_table4132
- GCC_except_table4133
- GCC_except_table4134
- GCC_except_table4135
- GCC_except_table4136
- GCC_except_table4137
- GCC_except_table4138
- GCC_except_table4139
- GCC_except_table4140
- GCC_except_table4143
- GCC_except_table4144
- GCC_except_table4150
- GCC_except_table4151
- GCC_except_table4153
- GCC_except_table4155
- GCC_except_table4156
- GCC_except_table4158
- GCC_except_table4159
- GCC_except_table4162
- GCC_except_table4163
- GCC_except_table4166
- GCC_except_table4170
- GCC_except_table4171
- GCC_except_table4172
- GCC_except_table4174
- GCC_except_table4175
- GCC_except_table4178
- GCC_except_table4258
- GCC_except_table4262
- GCC_except_table4313
- GCC_except_table4314
- GCC_except_table4321
- GCC_except_table4322
- GCC_except_table4323
- GCC_except_table4324
- GCC_except_table4326
- GCC_except_table4327
- GCC_except_table4348
- GCC_except_table4350
- GCC_except_table4351
- GCC_except_table4352
- GCC_except_table4354
- GCC_except_table4355
- GCC_except_table4356
- GCC_except_table4357
- GCC_except_table4358
- GCC_except_table4359
- GCC_except_table4360
- GCC_except_table4361
- GCC_except_table4373
- GCC_except_table4382
- GCC_except_table4385
- GCC_except_table4386
- GCC_except_table4387
- GCC_except_table4388
- GCC_except_table4389
- GCC_except_table4390
- GCC_except_table4392
- GCC_except_table4394
- GCC_except_table4395
- GCC_except_table4396
- GCC_except_table4397
- GCC_except_table4398
- GCC_except_table4399
- GCC_except_table4401
- GCC_except_table4403
- GCC_except_table4404
- GCC_except_table4406
- GCC_except_table4410
- GCC_except_table4419
- GCC_except_table4432
- GCC_except_table4433
- GCC_except_table4435
- GCC_except_table4436
- GCC_except_table4438
- GCC_except_table4440
- GCC_except_table4484
- GCC_except_table4596
- GCC_except_table4603
- GCC_except_table4686
- GCC_except_table4753
- GCC_except_table4763
- GCC_except_table4819
- GCC_except_table4820
- GCC_except_table4821
- GCC_except_table4823
- GCC_except_table4824
- GCC_except_table4825
- GCC_except_table4826
- GCC_except_table4827
- GCC_except_table4828
- GCC_except_table4830
- GCC_except_table4831
- GCC_except_table4833
- GCC_except_table4835
- GCC_except_table4836
- GCC_except_table4838
- GCC_except_table4874
- GCC_except_table4940
- GCC_except_table4945
- GCC_except_table4986
- GCC_except_table5052
- GCC_except_table509
- GCC_except_table510
- GCC_except_table543
- GCC_except_table580
- GCC_except_table583
- GCC_except_table606
- GCC_except_table674
- GCC_except_table678
- GCC_except_table685
- GCC_except_table848
- GCC_except_table855
- GCC_except_table918
- GCC_except_table919
- GCC_except_table926
- GCC_except_table941
- GCC_except_table942
- GCC_except_table943
- GCC_except_table950
- GCC_except_table951
- GCC_except_table958
- GCC_except_table962
- GCC_except_table963
- GCC_except_table978
- _OBJC_IVAR_$_CSUncompressedAudioLogging._tmpAudioFilePath
- _OBJC_IVAR_$_CSUncompressedAudioLogging._tmpDirectory
- ___47-[CSFPreferences deviceSelectionShazamDuration]_block_invoke
- ___49-[CSUncompressedAudioLogging _removeTmpAudioFile]_block_invoke
- ___99+[CSFOnDeviceCachedIrPurgingUtils purgeCachedIrForTrialAssetExcludingCurrentAsset:baseCachedIrDir:]_block_invoke
- ___block_descriptor_80_e100_i28?0r^{AudioTimeStamp=dQdQ{SMPTETime=ssIIIssss}II}8I16r^{AudioBufferList=I[1{AudioBuffer=II^v}]}20l
- _deviceSelectionShazamDuration.atoaDuration
- _deviceSelectionShazamDuration.onceToken
CStrings:
+ "#5\xb1B"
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
+ "%s CSAudioProvider[%{public}@]:Circular buffer keeps %{public}lu of %{public}lu channels (retainedMask = 0x%{public}llx)"
+ "%s Cannot start monitoring Intelligence ASR on server enablement because it was already started"
+ "%s Failed to allocate SelfTap gain scratch buffer; falling back to unity gain"
+ "%s Ignoring asset processingChannelsBitset=0x%{public}llx, using 0x%{public}llx"
+ "%s Ignoring invalid selfTapGainOverride %.3f; using unity gain"
+ "%s Invalid channel request: channelIdx=%{public}lu, numChannels=%{public}lu"
+ "%s Linwood enabled and available changed to %{public}@"
+ "%s Linwood is enabled and available, processingChannelsBitset=0x%{public}llx"
+ "%s Moving-window normalization %{public}s by override for route '%{public}@'"
+ "%s Optimized OSD config not in asset, falling back to %{public}@"
+ "%s Power meter is not configured yet, dropping audio chunk, heartbeat = %llu"
+ "%s Read of pruned channel %{public}lu (retainedMask=0x%{public}llx, reads so far=%{public}llu)"
+ "%s Second pass allowedChannelsBitset=0x%{public}llx, allowedChannelsBitset_linwood=0x%{public}llx"
+ "%s Secure sensor not allowed within %{public}.0fms, last status = %{public}d"
+ "%s SelfTap gain override applied: %.3fx (%.2f dB)"
+ "%s Start monitoring: Intelligence ASR on server enablement"
+ "%s Start monitoring: Linwood enabled and available, Linwood is %{public}@"
+ "%s Stop monitoring: Intelligence ASR on server enablement"
+ "%s Stop monitoring: Linwood enabled and available"
+ "%s asset specified as nil for purging"
+ "%s mil2bnns model config not found, using default options: %@"
+ "%s no cached ir directory for model type: %lu"
+ "%s numChannels: %{public}lu, retainedChannels: %{public}lu, retainedMask: 0x%{public}llx, recordingDuration: %{public}f, sampleRate: %{public}f"
+ "+[CSFOnDeviceCachedIrPurgingUtils purgeCachedIrForAssetExcludingCurrentAsset:baseCachedIrDir:]"
+ "+[CSFOnDeviceCachedIrPurgingUtils removeCachedIrsForModelType:]"
+ "+[CSVoiceTriggerFirstPassConfigDecoder decodeConfigFrom:shouldExcludeBSSChannels:isLinwoodEnabledAndAvailable:]"
+ "-[CSAsset _optimizedOSDConfigPath]"
+ "-[CSAudioCircularBuffer initWithNumChannels:recordingDuration:samplingRate:audioTimeConverter:retainedChannelMask:]"
+ "-[CSAudioPowerProvider _deactivateLocked]"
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
+ "BluetoothDoAP"
+ "BuiltIn"
+ "CSOnDeviceCompilationQueue"
+ "CSRequestMutex.autoRelease"
+ "CSRequestMutexController.observerNotification"
+ "CoreSpeechMil2BnnsCache"
+ "Could not move compiled BNNSIR to %@: %s"
+ "Device Selection Trigger Audio Slice Ms"
+ "Disable Audio Provider Ring Buffer Channel Pruning"
+ "[serverAudioSentByClient = %@]"
+ "_optimized"
+ "allowedChannelsBitset"
+ "allowedChannelsBitset_linwood"
+ "appletv"
+ "audio"
+ "audioaccessory"
+ "companion"
+ "enabled and available"
+ "es-CL"
+ "es-ES"
+ "es-MX"
+ "es-US"
+ "homeaccessory"
+ "ipad"
+ "iphone"
+ "local"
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
+ "support_mindpalace_ambient"
+ "unspecified"
+ "vision"
+ "watch"
- "%s %@: Failed to move audio logging %@"
- "%s %@: Failed to remove audio logging in the tmp : %@"
- "%s numChannels: %{public}lu, recordingDuration: %{public}f, sampleRate: %{public}f"
- "+[CSFOnDeviceCachedIrPurgingUtils purgeCachedIrForTrialAssetExcludingCurrentAsset:baseCachedIrDir:]"
- "+[CSVoiceTriggerFirstPassConfigDecoder decodeConfigFrom:]"
- "-[CSAudioCircularBuffer initWithNumChannels:recordingDuration:samplingRate:audioTimeConverter:]"
- "-[CSAudioPowerProvider deactivate]"
- "-[CSUncompressedAudioLogging _moveAudioLoggingToCollectionDirectory:]"
- "-[CSUncompressedAudioLogging _removeTmpAudioFile]_block_invoke"
- "CSOnDeviceCompilationHanlder"
- "Device Selection Shazam Duration"
- "config file not found for %@"
```
