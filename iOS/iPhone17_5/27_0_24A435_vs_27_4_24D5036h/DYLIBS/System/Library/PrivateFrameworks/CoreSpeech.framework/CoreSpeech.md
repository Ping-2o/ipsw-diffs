## CoreSpeech

> `/System/Library/PrivateFrameworks/CoreSpeech.framework/CoreSpeech`

```diff

-3600.70.47.11.1
-  __TEXT.__text: 0x14d1ec
-  __TEXT.__lazy_helpers: 0x54
-  __TEXT.__objc_methlist: 0x1508c
-  __TEXT.__const: 0x42c
-  __TEXT.__dlopen_cstrs: 0x1e0
-  __TEXT.__gcc_except_tab: 0x3230
-  __TEXT.__cstring: 0x28ec2
-  __TEXT.__oslogstring: 0x20308
-  __TEXT.__unwind_info: 0x5010
+3615.1.4.0.0
+  __TEXT.__text: 0x14e7e8
+  __TEXT.__lazy_helpers: 0xa8
+  __TEXT.__objc_methlist: 0x15274
+  __TEXT.__const: 0x45c
+  __TEXT.__dlopen_cstrs: 0x197
+  __TEXT.__gcc_except_tab: 0x32fc
+  __TEXT.__cstring: 0x29163
+  __TEXT.__oslogstring: 0x20d7b
+  __TEXT.__unwind_info: 0x5088
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x4258
+  __DATA_CONST.__const: 0x4460
   __DATA_CONST.__objc_classlist: 0x868
   __DATA_CONST.__objc_catlist: 0x40
-  __DATA_CONST.__objc_protolist: 0x4e8
+  __DATA_CONST.__objc_protolist: 0x500
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0xaea8
-  __DATA_CONST.__objc_protorefs: 0xa0
+  __DATA_CONST.__objc_selrefs: 0xb048
+  __DATA_CONST.__objc_protorefs: 0x98
   __DATA_CONST.__objc_superrefs: 0x6a0
-  __DATA_CONST.__objc_arraydata: 0x3e8
-  __DATA_CONST.__got: 0x1b40
-  __AUTH_CONST.__const: 0x1f60
-  __AUTH_CONST.__cfstring: 0x96c0
-  __AUTH_CONST.__objc_const: 0x21458
+  __DATA_CONST.__objc_arraydata: 0x3f0
+  __DATA_CONST.__got: 0x1b68
+  __AUTH_CONST.__const: 0x1e80
+  __AUTH_CONST.__cfstring: 0x96a0
+  __AUTH_CONST.__objc_const: 0x217d0
   __AUTH_CONST.__weak_auth_got: 0x28
-  __AUTH_CONST.__lazy_load_got: 0x8
-  __AUTH_CONST.__objc_intobj: 0x9a8
+  __AUTH_CONST.__lazy_load_got: 0x10
+  __AUTH_CONST.__objc_intobj: 0x9c0
   __AUTH_CONST.__objc_doubleobj: 0xb0
   __AUTH_CONST.__objc_dictobj: 0x3c0
   __AUTH_CONST.__objc_floatobj: 0x4f0
-  __AUTH_CONST.__objc_arrayobj: 0x108
-  __AUTH_CONST.__auth_got: 0xda8
+  __AUTH_CONST.__objc_arrayobj: 0x120
+  __AUTH_CONST.__auth_got: 0xdc0
   __AUTH.__objc_data: 0x3ca0
-  __DATA.__objc_ivar: 0x1998
-  __DATA.__data: 0x3a74
-  __DATA.__bss: 0x660
+  __DATA.__objc_ivar: 0x19e0
+  __DATA.__data: 0x3b94
+  __DATA.__bss: 0x650
   __DATA.__common: 0x10
   __DATA_DIRTY.__objc_data: 0x1770
   __DATA_DIRTY.__data: 0xc0
-  __DATA_DIRTY.__bss: 0x158
+  __DATA_DIRTY.__bss: 0x150
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/Accelerate.framework/Accelerate

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 59CCE7EF-E611-3822-A9CB-2E536B5C9C74
-  Functions: 8197
-  Symbols:   14246
-  CStrings:  5613
+  UUID: D18DDBAD-70E8-3B60-A4BF-9C944FCE56D3
+  Functions: 8241
+  Symbols:   14336
+  CStrings:  5646
 
Symbols:
+ +[CSAudioInjectionServices invalidateConnection:]
+ +[CSMyriadPHash getTriggerAudioForVoiceTriggerInfo:withHostTime:writeFile:]
+ +[CSSiriAudioActivationInfo _isLinwoodEnabledAndAvailable]
+ +[CSSpeechController continuousVoiceTriggerActivationUserInfo:]
+ -[CSAsset(SpeakerRecognition) _firstNumberForKey:inSectionKeys:]
+ -[CSAsset(SpeakerRecognition) _numberForKey:inSection:]
+ -[CSAsset(SpeakerRecognition) inRequestSegmentSpkrIdScoreThresholdForSelfPlatform:servingPlatform:recordRoute:]
+ -[CSAttSiriAttentionAssetsStatusProvider _fetchCurrentAssetStatus]
+ -[CSAttSiriAttentionAssetsStatusProvider assetHandler]
+ -[CSAttSiriAttentionAssetsStatusProvider initWithDelegate:]
+ -[CSAttSiriAttentionAssetsStatusProvider initWithMitigationAssetHandler:delegate:]
+ -[CSAttSiriAttentionAssetsStatusProvider setAssetHandler:]
+ -[CSAttSiriAudioSessionStateClient dispatchStateChangedFrom:to:hostTime:]
+ -[CSAttSiriAudioSessionStateClient setTtsEndHostTime:]
+ -[CSAttSiriAudioSessionStateClient ttsEndHostTime]
+ -[CSAttSiriMitigationAssetProvider getMitigationAssetWithCompletion:]
+ -[CSBuiltInVoiceTrigger _finishEnrollmentGateWithTriggerInfo:errorCode:]
+ -[CSBuiltInVoiceTrigger _handleEnrollmentGateSecondPassResult:]
+ -[CSBuiltInVoiceTrigger _isLinwoodEnabledAndAvailable]
+ -[CSBuiltInVoiceTrigger _setExclaveAsset:fallbackLocale:completion:]
+ -[CSBuiltInVoiceTrigger _shouldRequestExclaveAudioWithProvider:]
+ -[CSBuiltInVoiceTrigger _shouldRunVoiceTrigger]
+ -[CSBuiltInVoiceTrigger _stopAPVoiceTriggerWithCompletion:]
+ -[CSBuiltInVoiceTrigger awaitEnrollmentVoiceTriggerWithCompletion:]
+ -[CSBuiltInVoiceTrigger beginEnrollmentForLocale:]
+ -[CSBuiltInVoiceTrigger cancelEnrollmentVoiceTriggerWait]
+ -[CSBuiltInVoiceTrigger endEnrollment]
+ -[CSBuiltInVoiceTrigger enrollmentGateCompletion]
+ -[CSBuiltInVoiceTrigger enrollmentGateStartedAPVoiceTrigger]
+ -[CSBuiltInVoiceTrigger enrollmentLocale]
+ -[CSBuiltInVoiceTrigger isEnrollmentGateActive]
+ -[CSBuiltInVoiceTrigger isListeningWithActiveCallContext]
+ -[CSBuiltInVoiceTrigger linwoodEnabledAndAvailableMonitor:didReceiveEnabledAndAvailable:]
+ -[CSBuiltInVoiceTrigger setEnrollmentGateCompletion:]
+ -[CSBuiltInVoiceTrigger setEnrollmentGateStartedAPVoiceTrigger:]
+ -[CSBuiltInVoiceTrigger setEnrollmentLocale:]
+ -[CSBuiltInVoiceTrigger setIsEnrollmentGateActive:]
+ -[CSBuiltInVoiceTrigger setIsListeningWithActiveCallContext:]
+ -[CSDeviceSelectionNotifier _notifyTriggerAudioSliceVoiceTriggerInfo:]
+ -[CSDeviceSelectionNotifier _shouldDonateTriggerAudioSlice]
+ -[CSEndpointDelayReporter analytics]
+ -[CSEndpointDelayReporter selfLoggingStream]
+ -[CSEndpointDelayReporter setAnalytics:]
+ -[CSEndpointDelayReporter setSelfLoggingStream:]
+ -[CSEndpointerXPCClient cachedEventTypeByRequestId]
+ -[CSEndpointerXPCClient cachedMetricsByRequestId]
+ -[CSEndpointerXPCClient setCachedEventTypeByRequestId:]
+ -[CSEndpointerXPCClient setCachedMetricsByRequestId:]
+ -[CSOnDeviceCachedIrPurgingHandler _cleanUpSecondPassCheckerCachedIrs]
+ -[CSSiriAudioActivationInfo _canPrewarmForCrownHold]
+ -[CSSiriAudioActivationInfo myriadElectionIdentity]
+ -[CSSiriSpeechRecorder _playStopAlertWithError:]
+ -[CSSiriSpeechRecorder _waitForElectionThenPlayStopAlertWithError:recordRoute:]
+ -[CSSiriSpeechRecorder electionLedger]
+ -[CSSiriSpeechRecorder setElectionLedger:]
+ -[CSSiriSpeechRecorder setServerAudioSentByClient:]
+ -[CSSiriSpeechRecorder suppressUtteranceGradingIfRequiredForElection:]
+ -[CSSpeechController _invalidateRecordSessionActivationState]
+ -[CSSpeechController _noteAudioSessionActivatedForRecord:]
+ -[CSSpeechController _notifyDelegateDidStartRecordingSuccessfully:error:]
+ -[CSSpeechController _updateRCHandlingClientForLinwoodChange]
+ -[CSSpeechController dealloc]
+ -[CSSpeechController didActivateAudioSessionForRecord]
+ -[CSSpeechController intelligenceAsrOnServerEnabledMonitor:didReceiveEnabled:]
+ -[CSSpeechController prefetchedAudioDeviceInfo]
+ -[CSSpeechController setDidActivateAudioSessionForRecord:]
+ -[CSSpeechController setPrefetchedAudioDeviceInfo:]
+ -[CSSpeechManager builtInVoiceTrigger]
+ -[CSVoiceIdXPCConnection delegate]
+ -[CSVoiceIdXPCConnection setDelegate:]
+ -[CSVoiceTriggerAPModeSuspendPolicyIOS _isHearstRouted]
+ -[CSVoiceTriggerAPModeSuspendPolicyIOS _isPhoneCallActive]
+ -[CSVoiceTriggerAssetHandlerMac _handleTriggerAssetRefresh]
+ -[CSVoiceTriggerAssetHandlerMac compileAndUpdateDeviceCachesWithAsset:assetType:endpointId:]
+ -[CSVoiceTriggerEnabledPolicyATVExclave _addVoiceTriggerEnabledConditions]
+ -[CSVoiceTriggerEnabledPolicyATVExclave _subscribeEventMonitors]
+ -[CSVoiceTriggerEnabledPolicyATVExclave init]
+ -[CSVoiceTriggerSecondPass _isLinwoodEnabledAndAvailable]
+ -[CSVoiceTriggerSecondPass _secondPassChannelForFirstPassChannel:channelSelectionScores:isLinwoodEnabledAndAvailable:]
+ -[CSVoiceTriggerSecondPass requestExclaveAudio]
+ -[CSVoiceTriggerSecondPass setRequestExclaveAudio:]
+ -[CSVoiceTriggerSecondPassRequestOption setSuppressSiriActivation:]
+ -[CSVoiceTriggerSecondPassRequestOption suppressSiriActivation]
+ -[CSXPCClient _sendMessageAndReplySync:reply:error:]
+ -[CSXPCClient activateAudioSessionWithReason:dynamicAttribute:bundleID:audioDeviceInfo:error:]
+ GCC_except_table1281
+ GCC_except_table1293
+ GCC_except_table1499
+ GCC_except_table1571
+ GCC_except_table1614
+ GCC_except_table1628
+ GCC_except_table1652
+ GCC_except_table1656
+ GCC_except_table1672
+ GCC_except_table1675
+ GCC_except_table1705
+ GCC_except_table178
+ GCC_except_table1803
+ GCC_except_table1805
+ GCC_except_table1807
+ GCC_except_table1813
+ GCC_except_table1873
+ GCC_except_table1899
+ GCC_except_table1905
+ GCC_except_table1986
+ GCC_except_table2006
+ GCC_except_table202
+ GCC_except_table2122
+ GCC_except_table2271
+ GCC_except_table2304
+ GCC_except_table2307
+ GCC_except_table2312
+ GCC_except_table2324
+ GCC_except_table2329
+ GCC_except_table2332
+ GCC_except_table2424
+ GCC_except_table2430
+ GCC_except_table246
+ GCC_except_table2470
+ GCC_except_table2473
+ GCC_except_table2477
+ GCC_except_table2496
+ GCC_except_table2529
+ GCC_except_table254
+ GCC_except_table2640
+ GCC_except_table269
+ GCC_except_table2699
+ GCC_except_table2711
+ GCC_except_table272
+ GCC_except_table2742
+ GCC_except_table2767
+ GCC_except_table2778
+ GCC_except_table2812
+ GCC_except_table2813
+ GCC_except_table2814
+ GCC_except_table2815
+ GCC_except_table2816
+ GCC_except_table2823
+ GCC_except_table2827
+ GCC_except_table2830
+ GCC_except_table2831
+ GCC_except_table2840
+ GCC_except_table2846
+ GCC_except_table2848
+ GCC_except_table2849
+ GCC_except_table2919
+ GCC_except_table3189
+ GCC_except_table3268
+ GCC_except_table3307
+ GCC_except_table3321
+ GCC_except_table333
+ GCC_except_table3343
+ GCC_except_table3346
+ GCC_except_table3349
+ GCC_except_table3386
+ GCC_except_table3446
+ GCC_except_table3620
+ GCC_except_table3646
+ GCC_except_table3674
+ GCC_except_table3709
+ GCC_except_table3710
+ GCC_except_table3712
+ GCC_except_table3714
+ GCC_except_table3732
+ GCC_except_table3734
+ GCC_except_table3736
+ GCC_except_table3738
+ GCC_except_table3740
+ GCC_except_table3742
+ GCC_except_table3745
+ GCC_except_table3756
+ GCC_except_table3762
+ GCC_except_table3764
+ GCC_except_table3768
+ GCC_except_table3770
+ GCC_except_table3772
+ GCC_except_table3773
+ GCC_except_table3775
+ GCC_except_table3778
+ GCC_except_table3779
+ GCC_except_table3782
+ GCC_except_table3784
+ GCC_except_table3786
+ GCC_except_table3788
+ GCC_except_table3792
+ GCC_except_table383
+ GCC_except_table3949
+ GCC_except_table3973
+ GCC_except_table4039
+ GCC_except_table4055
+ GCC_except_table4076
+ GCC_except_table4168
+ GCC_except_table4420
+ GCC_except_table4491
+ GCC_except_table4492
+ GCC_except_table4496
+ GCC_except_table4499
+ GCC_except_table4503
+ GCC_except_table4528
+ GCC_except_table4531
+ GCC_except_table456
+ GCC_except_table4584
+ GCC_except_table4590
+ GCC_except_table4864
+ GCC_except_table4871
+ GCC_except_table4878
+ GCC_except_table4884
+ GCC_except_table4967
+ GCC_except_table5130
+ GCC_except_table5140
+ GCC_except_table5164
+ GCC_except_table5184
+ GCC_except_table5267
+ GCC_except_table5290
+ GCC_except_table5297
+ GCC_except_table5303
+ GCC_except_table5305
+ GCC_except_table5308
+ GCC_except_table5316
+ GCC_except_table5318
+ GCC_except_table5324
+ GCC_except_table5335
+ GCC_except_table5341
+ GCC_except_table5348
+ GCC_except_table5353
+ GCC_except_table5357
+ GCC_except_table5359
+ GCC_except_table5360
+ GCC_except_table5361
+ GCC_except_table5364
+ GCC_except_table5365
+ GCC_except_table5366
+ GCC_except_table5368
+ GCC_except_table5370
+ GCC_except_table5372
+ GCC_except_table5389
+ GCC_except_table5420
+ GCC_except_table5477
+ GCC_except_table5481
+ GCC_except_table5535
+ GCC_except_table554
+ GCC_except_table5565
+ GCC_except_table5568
+ GCC_except_table5660
+ GCC_except_table5674
+ GCC_except_table5681
+ GCC_except_table5697
+ GCC_except_table5707
+ GCC_except_table579
+ GCC_except_table584
+ GCC_except_table585
+ GCC_except_table586
+ GCC_except_table590
+ GCC_except_table5946
+ GCC_except_table5993
+ GCC_except_table5998
+ GCC_except_table6038
+ GCC_except_table6047
+ GCC_except_table6077
+ GCC_except_table610
+ GCC_except_table611
+ GCC_except_table612
+ GCC_except_table6151
+ GCC_except_table618
+ GCC_except_table6293
+ GCC_except_table6398
+ GCC_except_table6406
+ GCC_except_table6426
+ GCC_except_table6431
+ GCC_except_table644
+ GCC_except_table6537
+ GCC_except_table6592
+ GCC_except_table6694
+ GCC_except_table6705
+ GCC_except_table6706
+ GCC_except_table6718
+ GCC_except_table6749
+ GCC_except_table6760
+ GCC_except_table6765
+ GCC_except_table6770
+ GCC_except_table6798
+ GCC_except_table6870
+ GCC_except_table6905
+ GCC_except_table6916
+ GCC_except_table6942
+ GCC_except_table6954
+ GCC_except_table697
+ GCC_except_table7001
+ GCC_except_table717
+ GCC_except_table7251
+ GCC_except_table7287
+ GCC_except_table7360
+ GCC_except_table7414
+ GCC_except_table7437
+ GCC_except_table7473
+ GCC_except_table7492
+ GCC_except_table7503
+ GCC_except_table7648
+ GCC_except_table7656
+ GCC_except_table773
+ GCC_except_table7772
+ GCC_except_table7773
+ GCC_except_table7774
+ GCC_except_table7775
+ GCC_except_table7776
+ GCC_except_table7781
+ GCC_except_table779
+ GCC_except_table784
+ GCC_except_table7844
+ GCC_except_table7890
+ GCC_except_table7898
+ GCC_except_table7904
+ GCC_except_table7932
+ GCC_except_table7938
+ GCC_except_table7944
+ GCC_except_table8083
+ GCC_except_table950
+ GCC_except_table962
+ GCC_except_table965
+ _AFDeviceIsLinwoodCapableWithAsrOnServer
+ _AFIsLinwoodEnabledAndAvailable
+ _AFIsWaffleiron
+ _CSIsJ265
+ _OBJC_CLASS_$_CSCompanionRuntimeThresholdKeys
+ _OBJC_CLASS_$_CSFModelConfigDecoder
+ _OBJC_CLASS_$_CSIntelligenceAsrOnServerEnabledMonitor
+ _OBJC_CLASS_$_CSLinwoodEnabledAndAvailableMonitor
+ _OBJC_CLASS_$_CSPickableRouteChangeMonitor
+ _OBJC_CLASS_$_CSVoiceTriggerEnabledPolicyATVExclave
+ _OBJC_CLASS_$_DeviceSelectionTriggerAudio
+ _OBJC_CLASS_$_DeviceSelectionTriggerAudio$lazyGOT
+ _OBJC_CLASS_$_DeviceSelectionTriggerAudio$lazyGOT$loadHelper_x8
+ _OBJC_CLASS_$_SCDAElectionLedger
+ _OBJC_IVAR_$_CSAttSiriAttentionAssetsStatusProvider._assetHandler
+ _OBJC_IVAR_$_CSAttSiriAudioSessionStateClient._ttsEndHostTime
+ _OBJC_IVAR_$_CSBuiltInVoiceTrigger._enrollmentGateCompletion
+ _OBJC_IVAR_$_CSBuiltInVoiceTrigger._enrollmentGateStartedAPVoiceTrigger
+ _OBJC_IVAR_$_CSBuiltInVoiceTrigger._enrollmentLocale
+ _OBJC_IVAR_$_CSBuiltInVoiceTrigger._isEnrollmentGateActive
+ _OBJC_IVAR_$_CSBuiltInVoiceTrigger._isListeningWithActiveCallContext
+ _OBJC_IVAR_$_CSEndpointDelayReporter._analytics
+ _OBJC_IVAR_$_CSEndpointDelayReporter._selfLoggingStream
+ _OBJC_IVAR_$_CSEndpointerXPCClient._cachedEventTypeByRequestId
+ _OBJC_IVAR_$_CSEndpointerXPCClient._cachedMetricsByRequestId
+ _OBJC_IVAR_$_CSSiriAudioActivationInfo._myriadElectionIdentity
+ _OBJC_IVAR_$_CSSiriSpeechRecorder._electionLedgerOverride
+ _OBJC_IVAR_$_CSSiriSpeechRecorder._serverAudioSentByClient
+ _OBJC_IVAR_$_CSSiriSpeechRecordingContext._electionIdentity
+ _OBJC_IVAR_$_CSSpeechController._didActivateAudioSessionForRecord
+ _OBJC_IVAR_$_CSSpeechController._prefetchedAudioDeviceInfo
+ _OBJC_IVAR_$_CSVoiceIdXPCConnection._delegate
+ _OBJC_IVAR_$_CSVoiceTriggerSecondPass._requestExclaveAudio
+ _OBJC_IVAR_$_CSVoiceTriggerSecondPassRequestOption._suppressSiriActivation
+ _OBJC_IVAR_$_CSVoiceTriggerStatistics._vtStatsBiomeSource
+ _OBJC_METACLASS_$_CSVoiceTriggerEnabledPolicyATVExclave
+ __OBJC_$_INSTANCE_METHODS_CSVoiceTriggerEnabledPolicyATVExclave
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSBuiltInVoiceTriggering
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSIntelligenceAsrOnServerEnabledMonitorDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSLinwoodEnabledAndAvailableMonitorDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSVoiceTriggerManagerProviding
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_CSAudioSessionProviding
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSBuiltInVoiceTriggering
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSIntelligenceAsrOnServerEnabledMonitorDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSLinwoodEnabledAndAvailableMonitorDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSVoiceTriggerManagerProviding
+ __OBJC_$_PROTOCOL_REFS_CSBuiltInVoiceTriggering
+ __OBJC_$_PROTOCOL_REFS_CSIntelligenceAsrOnServerEnabledMonitorDelegate
+ __OBJC_$_PROTOCOL_REFS_CSLinwoodEnabledAndAvailableMonitorDelegate
+ __OBJC_$_PROTOCOL_REFS_CSVoiceTriggerManagerProviding
+ __OBJC_CLASS_RO_$_CSVoiceTriggerEnabledPolicyATVExclave
+ __OBJC_LABEL_PROTOCOL_$_CSBuiltInVoiceTriggering
+ __OBJC_LABEL_PROTOCOL_$_CSIntelligenceAsrOnServerEnabledMonitorDelegate
+ __OBJC_LABEL_PROTOCOL_$_CSLinwoodEnabledAndAvailableMonitorDelegate
+ __OBJC_LABEL_PROTOCOL_$_CSVoiceTriggerManagerProviding
+ __OBJC_METACLASS_RO_$_CSVoiceTriggerEnabledPolicyATVExclave
+ __OBJC_PROTOCOL_$_CSBuiltInVoiceTriggering
+ __OBJC_PROTOCOL_$_CSIntelligenceAsrOnServerEnabledMonitorDelegate
+ __OBJC_PROTOCOL_$_CSLinwoodEnabledAndAvailableMonitorDelegate
+ __OBJC_PROTOCOL_$_CSVoiceTriggerManagerProviding
+ ___38-[CSBuiltInVoiceTrigger endEnrollment]_block_invoke
+ ___41-[CSSpeechController releaseAudioSession]_block_invoke_2
+ ___42-[CSSpeechController releaseAudioSession:]_block_invoke_2
+ ___50-[CSBuiltInVoiceTrigger beginEnrollmentForLocale:]_block_invoke
+ ___52-[CSXPCClient _sendMessageAndReplySync:reply:error:]_block_invoke
+ ___57-[CSBuiltInVoiceTrigger cancelEnrollmentVoiceTriggerWait]_block_invoke
+ ___58-[CSSpeechController _noteAudioSessionActivatedForRecord:]_block_invoke
+ ___59-[CSBuiltInVoiceTrigger _stopAPVoiceTriggerWithCompletion:]_block_invoke
+ ___59-[CSBuiltInVoiceTrigger _stopAPVoiceTriggerWithCompletion:]_block_invoke_2
+ ___59-[CSVoiceTriggerAssetHandlerMac _handleTriggerAssetRefresh]_block_invoke
+ ___63+[CSSpeechController continuousVoiceTriggerActivationUserInfo:]_block_invoke
+ ___63-[CSBuiltInVoiceTrigger _handleEnrollmentGateSecondPassResult:]_block_invoke
+ ___66-[CSAttSiriAttentionAssetsStatusProvider _fetchCurrentAssetStatus]_block_invoke
+ ___67-[CSBuiltInVoiceTrigger awaitEnrollmentVoiceTriggerWithCompletion:]_block_invoke
+ ___68-[CSBuiltInVoiceTrigger _setExclaveAsset:fallbackLocale:completion:]_block_invoke
+ ___69-[CSAttSiriMitigationAssetProvider getMitigationAssetWithCompletion:]_block_invoke
+ ___70-[CSDeviceSelectionNotifier _notifyTriggerAudioSliceVoiceTriggerInfo:]_block_invoke
+ ___70-[CSOnDeviceCachedIrPurgingHandler _cleanUpSecondPassCheckerCachedIrs]_block_invoke
+ ___70-[CSSiriSpeechRecorder suppressUtteranceGradingIfRequiredForElection:]_block_invoke
+ ___70-[CSSiriSpeechRecorder suppressUtteranceGradingIfRequiredForElection:]_block_invoke_2
+ ___74-[CSVoiceTriggerEnabledPolicyATVExclave _addVoiceTriggerEnabledConditions]_block_invoke
+ ___78-[CSSpeechController intelligenceAsrOnServerEnabledMonitor:didReceiveEnabled:]_block_invoke
+ ___79-[CSSiriSpeechRecorder _waitForElectionThenPlayStopAlertWithError:recordRoute:]_block_invoke
+ ___79-[CSSiriSpeechRecorder _waitForElectionThenPlayStopAlertWithError:recordRoute:]_block_invoke_2
+ ___79-[CSSiriSpeechRecorder _waitForElectionThenPlayStopAlertWithError:recordRoute:]_block_invoke_3
+ ___89-[CSBuiltInVoiceTrigger linwoodEnabledAndAvailableMonitor:didReceiveEnabledAndAvailable:]_block_invoke
+ ___block_descriptor_40_e8_32bs_e32_v20?0B8"SCDAElectionOutcome"12ls32l8
+ ___block_descriptor_40_e8_32bs_e8_v12?0B8ls32l8
+ ___block_descriptor_41_e8_32bs_e5_v8?0ls32l8
+ ___block_descriptor_41_e8_32s_e8_v16?0Q8ls32l8
+ ___block_descriptor_48_e8_32bs_e5_v8?0ls32l8
+ ___block_descriptor_48_e8_32s40bs_e8_v16?0Q8ls40l8s32l8
+ ___block_descriptor_48_e8_32s40s_e8_v12?0B8ls32l8s40l8
+ ___block_descriptor_48_e8_32s40w_e8_v12?0B8ls32l8w40l8
+ ___block_descriptor_48_e8_32s_e31_v16?0"<SCDAContextMutating>"8ls32l8
+ ___block_descriptor_49_e8_32s40w_e8_v12?0B8lw40l8s32l8
+ ___block_descriptor_56_e8_32s40bs_e18_v16?0"NSString"8ls32l8s40l8
+ ___block_descriptor_56_e8_32s40bs_e23_v28?0B8"NSError"12Q20ls32l8s40l8
+ ___block_descriptor_56_e8_32s40bs_e26_v36?0B8"NSError"12Q20Q28ls32l8s40l8
+ ___block_descriptor_59_e8_32s40r_e20_v20?0B8"NSError"12ls32l8r40l8
+ ___block_descriptor_64_e8_32s40s48r56w_e29_v24?0"CSAsset"8"NSError"16lw56l8s32l8s40l8r48l8
+ ___block_descriptor_68_e8_32s40s48r_e5_v8?0ls32l8s40l8r48l8
+ ___block_descriptor_73_e8_32s40s48s56w_e58_v24?0"CSVoiceTriggerSecondPassResultHolder"8"NSError"16ls32l8w56l8s40l8s48l8
- +[CSMyriadPHash _generateFingerPrintFromVoiceTriggerInfo:audioHostTime:usingGenerator:]
- +[CSMyriadPHash generateFingerprintForVoiceTriggerInfo:forTime:]
- +[SpeechModelTrainingClient initialize]
- -[CSAttSiriAudioSessionStateClient dispatchStateChangedFrom:to:]
- -[CSBuiltInVoiceTrigger _stopListening]
- -[CSDeviceSelectionNotifier _notifyFingerprintForVoiceTriggerInfo:]
- -[CSEndpointerXPCClient cachedEventType]
- -[CSEndpointerXPCClient cachedMetrics]
- -[CSEndpointerXPCClient setCachedEventType:]
- -[CSEndpointerXPCClient setCachedMetrics:]
- -[CSOnDeviceCachedIrPurgingHandler _cleanUpOnDeviceCompilationPath]
- -[CSVoiceTriggerAPModeSuspendPolicyIOS _isHearstRoutedAndWithNoPhoneCall]
- -[SpeechModelTrainingClient .cxx_destruct]
- -[SpeechModelTrainingClient _serviceProxyWithErrorHandler:]
- -[SpeechModelTrainingClient buildPhoneticMatchWithLanguage:saveIntermediateFsts:completion:]
- -[SpeechModelTrainingClient buildSpeechProfileForLanguage:]
- -[SpeechModelTrainingClient dealloc]
- -[SpeechModelTrainingClient extractBundledOovs:appLmDataFileSandboxExtension:appBundleId:completion:]
- -[SpeechModelTrainingClient generateAudioWithTexts:language:completion:]
- -[SpeechModelTrainingClient generateConfusionPairsWithUUID:parameters:language:task:samplingRate:recognizedNbest:recognizedText:correctedText:selectedAlternatives:completion:]
- -[SpeechModelTrainingClient generateConfusionPairsWithUUID:parameters:language:task:samplingRate:recognizedTokens:recognizedText:correctedText:selectedAlternatives:completion:]
- -[SpeechModelTrainingClient initWithServiceName:]
- -[SpeechModelTrainingClient init]
- -[SpeechModelTrainingClient invalidate]
- -[SpeechModelTrainingClient trainAllAppLMWithLanguage:]
- -[SpeechModelTrainingClient trainAllAppLMWithLanguage:completion:]
- -[SpeechModelTrainingClient trainAppLMWithLanguage:configuration:appBundleId:appLmDataFile:appLmDataFileSandboxExtension:]
- -[SpeechModelTrainingClient trainAppLMWithLanguage:configuration:appBundleId:appLmDataFile:appLmDataFileSandboxExtension:completion:]
- -[SpeechModelTrainingClient trainAppLMWithLanguage:configuration:appBundleId:appLmDataFile:appLmModelFile:appLmDataFileSandboxExtension:]
- -[SpeechModelTrainingClient trainAppLMWithLanguage:configuration:appBundleId:appLmDataFile:appLmModelFile:appLmDataFileSandboxExtension:completion:]
- -[SpeechModelTrainingClient trainGlobalNNLMwithFidesSessionURL:completion:]
- -[SpeechModelTrainingClient trainPartialAllAppLMWithLanguage:]
- -[SpeechModelTrainingClient trainPartialAllAppLMWithLanguage:completion:]
- -[SpeechModelTrainingClient trainPersonalizedLMWithLanguage:configuration:asset:directory:completion:]
- -[SpeechModelTrainingClient trainPersonalizedLMWithLanguage:configuration:asset:fides:activity:completion:]
- -[SpeechModelTrainingClient trainPersonalizedLMWithLanguage:configuration:fides:activity:completion:]
- -[SpeechModelTrainingClient trainPersonalizedLMWithLanguage:directory:completion:]
- -[SpeechModelTrainingClient upperCaseString:completion:]
- -[SpeechModelTrainingClient wakeUpWithCompletion:]
- -[SpeechModelTrainingClient xpcExitClean]
- GCC_except_table1272
- GCC_except_table1284
- GCC_except_table1490
- GCC_except_table1562
- GCC_except_table1617
- GCC_except_table1641
- GCC_except_table1645
- GCC_except_table1661
- GCC_except_table1664
- GCC_except_table1694
- GCC_except_table176
- GCC_except_table1792
- GCC_except_table1794
- GCC_except_table1796
- GCC_except_table1802
- GCC_except_table1862
- GCC_except_table1888
- GCC_except_table1894
- GCC_except_table1975
- GCC_except_table1995
- GCC_except_table200
- GCC_except_table2111
- GCC_except_table2260
- GCC_except_table2290
- GCC_except_table2293
- GCC_except_table2296
- GCC_except_table2313
- GCC_except_table2318
- GCC_except_table2321
- GCC_except_table2413
- GCC_except_table2419
- GCC_except_table244
- GCC_except_table2459
- GCC_except_table2462
- GCC_except_table2466
- GCC_except_table2484
- GCC_except_table2517
- GCC_except_table252
- GCC_except_table2620
- GCC_except_table265
- GCC_except_table2679
- GCC_except_table268
- GCC_except_table2691
- GCC_except_table2722
- GCC_except_table2747
- GCC_except_table2758
- GCC_except_table2792
- GCC_except_table2793
- GCC_except_table2794
- GCC_except_table2795
- GCC_except_table2796
- GCC_except_table2800
- GCC_except_table2803
- GCC_except_table2806
- GCC_except_table2807
- GCC_except_table2810
- GCC_except_table2811
- GCC_except_table2828
- GCC_except_table2829
- GCC_except_table2899
- GCC_except_table3165
- GCC_except_table3243
- GCC_except_table3280
- GCC_except_table3291
- GCC_except_table3313
- GCC_except_table3316
- GCC_except_table3319
- GCC_except_table3350
- GCC_except_table3410
- GCC_except_table3642
- GCC_except_table3668
- GCC_except_table3696
- GCC_except_table3731
- GCC_except_table3733
- GCC_except_table3735
- GCC_except_table374
- GCC_except_table3751
- GCC_except_table3755
- GCC_except_table3757
- GCC_except_table3759
- GCC_except_table3761
- GCC_except_table3763
- GCC_except_table3787
- GCC_except_table3793
- GCC_except_table3794
- GCC_except_table3795
- GCC_except_table3796
- GCC_except_table3798
- GCC_except_table3799
- GCC_except_table3803
- GCC_except_table3804
- GCC_except_table3809
- GCC_except_table3811
- GCC_except_table3812
- GCC_except_table3820
- GCC_except_table3825
- GCC_except_table3826
- GCC_except_table3827
- GCC_except_table3828
- GCC_except_table3969
- GCC_except_table3993
- GCC_except_table4059
- GCC_except_table4075
- GCC_except_table4096
- GCC_except_table4188
- GCC_except_table4440
- GCC_except_table447
- GCC_except_table4511
- GCC_except_table4512
- GCC_except_table4516
- GCC_except_table4519
- GCC_except_table4523
- GCC_except_table4548
- GCC_except_table4601
- GCC_except_table4607
- GCC_except_table4677
- GCC_except_table4881
- GCC_except_table4888
- GCC_except_table4895
- GCC_except_table4901
- GCC_except_table4984
- GCC_except_table5144
- GCC_except_table5154
- GCC_except_table5178
- GCC_except_table5198
- GCC_except_table5295
- GCC_except_table5304
- GCC_except_table5311
- GCC_except_table5317
- GCC_except_table5319
- GCC_except_table5330
- GCC_except_table5332
- GCC_except_table5338
- GCC_except_table5349
- GCC_except_table5350
- GCC_except_table5369
- GCC_except_table5373
- GCC_except_table5375
- GCC_except_table5376
- GCC_except_table5378
- GCC_except_table5379
- GCC_except_table5380
- GCC_except_table5381
- GCC_except_table5382
- GCC_except_table5384
- GCC_except_table5385
- GCC_except_table5386
- GCC_except_table5388
- GCC_except_table5403
- GCC_except_table5434
- GCC_except_table545
- GCC_except_table5491
- GCC_except_table5495
- GCC_except_table5549
- GCC_except_table5579
- GCC_except_table5582
- GCC_except_table5672
- GCC_except_table5686
- GCC_except_table570
- GCC_except_table5705
- GCC_except_table5709
- GCC_except_table5719
- GCC_except_table575
- GCC_except_table576
- GCC_except_table577
- GCC_except_table581
- GCC_except_table5948
- GCC_except_table5981
- GCC_except_table5986
- GCC_except_table601
- GCC_except_table602
- GCC_except_table6023
- GCC_except_table603
- GCC_except_table6032
- GCC_except_table6062
- GCC_except_table609
- GCC_except_table6130
- GCC_except_table6272
- GCC_except_table635
- GCC_except_table6375
- GCC_except_table6383
- GCC_except_table6403
- GCC_except_table6408
- GCC_except_table6514
- GCC_except_table6569
- GCC_except_table6649
- GCC_except_table6671
- GCC_except_table6682
- GCC_except_table6683
- GCC_except_table6726
- GCC_except_table6737
- GCC_except_table6742
- GCC_except_table6747
- GCC_except_table6775
- GCC_except_table6847
- GCC_except_table6859
- GCC_except_table688
- GCC_except_table6893
- GCC_except_table6896
- GCC_except_table6931
- GCC_except_table6978
- GCC_except_table708
- GCC_except_table7226
- GCC_except_table7262
- GCC_except_table7335
- GCC_except_table7389
- GCC_except_table7412
- GCC_except_table7453
- GCC_except_table7464
- GCC_except_table7608
- GCC_except_table7616
- GCC_except_table764
- GCC_except_table766
- GCC_except_table770
- GCC_except_table7732
- GCC_except_table7733
- GCC_except_table7734
- GCC_except_table7735
- GCC_except_table7736
- GCC_except_table7741
- GCC_except_table7804
- GCC_except_table7850
- GCC_except_table7858
- GCC_except_table7864
- GCC_except_table7889
- GCC_except_table7895
- GCC_except_table7901
- GCC_except_table8039
- GCC_except_table941
- GCC_except_table953
- GCC_except_table956
- _NSSearchPathForDirectoriesInDomains
- _OBJC_CLASS_$_SpeechModelTrainingClient
- _OBJC_IVAR_$_CSEndpointerXPCClient._cachedEventType
- _OBJC_IVAR_$_CSEndpointerXPCClient._cachedMetrics
- _OBJC_IVAR_$_SpeechModelTrainingClient._smtConnection
- _OBJC_METACLASS_$_SpeechModelTrainingClient
- _ShazamKitLibraryCore.frameworkLibrary
- _SpeechModelTrainingGetInterface
- __OBJC_$_CLASS_METHODS_SpeechModelTrainingClient
- __OBJC_$_INSTANCE_METHODS_SpeechModelTrainingClient
- __OBJC_$_INSTANCE_VARIABLES_SpeechModelTrainingClient
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_SpeechModelTrainingProtocol
- __OBJC_$_PROTOCOL_METHOD_TYPES_SpeechModelTrainingProtocol
- __OBJC_CLASS_RO_$_SpeechModelTrainingClient
- __OBJC_LABEL_PROTOCOL_$_SpeechModelTrainingProtocol
- __OBJC_METACLASS_RO_$_SpeechModelTrainingClient
- __OBJC_PROTOCOL_$_SpeechModelTrainingProtocol
- __OBJC_PROTOCOL_REFERENCE_$_SpeechModelTrainingProtocol
- ___101-[SpeechModelTrainingClient extractBundledOovs:appLmDataFileSandboxExtension:appBundleId:completion:]_block_invoke
- ___101-[SpeechModelTrainingClient trainPersonalizedLMWithLanguage:configuration:fides:activity:completion:]_block_invoke
- ___101-[SpeechModelTrainingClient trainPersonalizedLMWithLanguage:configuration:fides:activity:completion:]_block_invoke_2
- ___102-[SpeechModelTrainingClient trainPersonalizedLMWithLanguage:configuration:asset:directory:completion:]_block_invoke
- ___122-[SpeechModelTrainingClient trainAppLMWithLanguage:configuration:appBundleId:appLmDataFile:appLmDataFileSandboxExtension:]_block_invoke
- ___133-[SpeechModelTrainingClient trainAppLMWithLanguage:configuration:appBundleId:appLmDataFile:appLmDataFileSandboxExtension:completion:]_block_invoke
- ___137-[SpeechModelTrainingClient trainAppLMWithLanguage:configuration:appBundleId:appLmDataFile:appLmModelFile:appLmDataFileSandboxExtension:]_block_invoke
- ___148-[SpeechModelTrainingClient trainAppLMWithLanguage:configuration:appBundleId:appLmDataFile:appLmModelFile:appLmDataFileSandboxExtension:completion:]_block_invoke
- ___175-[SpeechModelTrainingClient generateConfusionPairsWithUUID:parameters:language:task:samplingRate:recognizedNbest:recognizedText:correctedText:selectedAlternatives:completion:]_block_invoke
- ___176-[SpeechModelTrainingClient generateConfusionPairsWithUUID:parameters:language:task:samplingRate:recognizedTokens:recognizedText:correctedText:selectedAlternatives:completion:]_block_invoke
- ___33-[SpeechModelTrainingClient init]_block_invoke
- ___39-[CSBuiltInVoiceTrigger _stopListening]_block_invoke
- ___41-[SpeechModelTrainingClient xpcExitClean]_block_invoke
- ___44-[CSBuiltInVoiceTrigger _stopAPVoiceTrigger]_block_invoke
- ___44-[CSBuiltInVoiceTrigger _stopAPVoiceTrigger]_block_invoke_2
- ___45-[CSXPCClient sendMessageAndReplySync:error:]_block_invoke
- ___50-[SpeechModelTrainingClient wakeUpWithCompletion:]_block_invoke
- ___55-[SpeechModelTrainingClient trainAllAppLMWithLanguage:]_block_invoke
- ___56-[SpeechModelTrainingClient upperCaseString:completion:]_block_invoke
- ___56-[SpeechModelTrainingClient upperCaseString:completion:]_block_invoke_2
- ___56-[SpeechModelTrainingClient upperCaseString:completion:]_block_invoke_3
- ___58-[CSSiriSpeechRecorder suppressUtteranceGradingIfRequired]_block_invoke
- ___59-[SpeechModelTrainingClient buildSpeechProfileForLanguage:]_block_invoke
- ___62-[SpeechModelTrainingClient trainPartialAllAppLMWithLanguage:]_block_invoke
- ___66-[SpeechModelTrainingClient trainAllAppLMWithLanguage:completion:]_block_invoke
- ___67-[CSDeviceSelectionNotifier _notifyFingerprintForVoiceTriggerInfo:]_block_invoke
- ___67-[CSOnDeviceCachedIrPurgingHandler _cleanUpOnDeviceCompilationPath]_block_invoke
- ___72-[SpeechModelTrainingClient generateAudioWithTexts:language:completion:]_block_invoke
- ___73-[CSAttSiriAttentionAssetsStatusProvider initWithMitigationAssetHandler:]_block_invoke
- ___73-[SpeechModelTrainingClient trainPartialAllAppLMWithLanguage:completion:]_block_invoke
- ___75-[SpeechModelTrainingClient trainGlobalNNLMwithFidesSessionURL:completion:]_block_invoke
- ___92-[SpeechModelTrainingClient buildPhoneticMatchWithLanguage:saveIntermediateFsts:completion:]_block_invoke
- ___92-[SpeechModelTrainingClient buildPhoneticMatchWithLanguage:saveIntermediateFsts:completion:]_block_invoke_2
- ___ShazamKitLibraryCore_block_invoke
- ___block_descriptor_40_e8_32bs_e30_v24?0"NSString"8"NSError"16ls32l8
- ___block_descriptor_40_e8_32bs_e34_v24?0"NSDictionary"8"NSError"16ls32l8
- ___block_descriptor_58_e8_32s40r_e20_v20?0B8"NSError"12ls32l8r40l8
- ___block_descriptor_67_e8_32s40s48r_e5_v8?0ls32l8s40l8r48l8
- ___block_descriptor_72_e8_32s40s48s56w_e58_v24?0"CSVoiceTriggerSecondPassResultHolder"8"NSError"16ls32l8w56l8s40l8s48l8
- ___getSHSignatureGeneratorClass_block_invoke
- _getSHSignatureGeneratorClass.softClass
- _kVTEIInputLatency
- _sLog
CStrings:
+ "%@/%@%-@ch%d-mct%llu.pcm.wav"
+ "%s #deviceSelection AToA Failed to get trigger audio buffer"
+ "%s #deviceSelection AToA exclave trigger; no slice is donated on this build"
+ "%s #deviceSelection AToA trigger audio chunk is empty; no slice to donate"
+ "%s #deviceSelection AToA trigger audio has no buffer timestamp; it cannot be ordered"
+ "%s #deviceSelection AToA trigger audio slice has no samples; nothing donated"
+ "%s #deviceSelection Error - no audio chunk for trigger audio slice, channel: %@"
+ "%s #deviceSelection Trigger audio buffer too short for %lu samples; slice will start at 0"
+ "%s #deviceSelection Trigger audio slice: %lu samples, format: %@, channel: %@"
+ "%s Audio injection enabled, skip creating CSAggressiveECModeHandler"
+ "%s Audio session activated for record, audioDeviceInfo = %{public}@"
+ "%s Audio session was already activated for record, skipping activation in startRecording"
+ "%s Audio stream failed to start after reporting didStartRecording early, will report didStop : %{public}@"
+ "%s Audio stream started, didStartRecording was already reported early"
+ "%s BTLE Myriad loss; not playing speech stop alert"
+ "%s BTLE recorder is gone; not playing speech stop alert"
+ "%s BTLE request was cancelled; not playing speech stop alert"
+ "%s BTLE speech controller began waiting for Myriad decision (identity %@)"
+ "%s CSVoiceTriggerSecondPass[%{public}@]:First pass selected channel %{public}tu, using channel %{public}tu for second pass"
+ "%s CSVoiceTriggerSecondPass[%{public}@]:No first pass score for allowed channels 0x%{public}llx, using first pass channel %{public}tu"
+ "%s CSVoiceTriggerSecondPass[%{public}@]:Siri activation suppressed, skip prewarm"
+ "%s Cannot wait for enrollment voice trigger : %{public}@"
+ "%s Client %{public}p connection disconnected, notifying xpc listener"
+ "%s Device Selection Feature or AToA (Audio Time of Arrival) disabled, returning"
+ "%s Disable PHS since the enrollment gate only needs a Hey Siri detection"
+ "%s Donated trigger audio slice (%@, at: %llu) successfully"
+ "%s Enrollment ended, restoring the exclave asset"
+ "%s Enrollment for locale %{public}@"
+ "%s Enrollment gate finished with error code %lu"
+ "%s Enrollment gate got second pass result %d"
+ "%s Failed to donate trigger audio slice: %@"
+ "%s Failed to get audio stream handle ID : %{public}@"
+ "%s Failed to save trigger audio slice to file %{public}@"
+ "%s Fingerprint frame skip rate : %lu"
+ "%s Invalidating cached record session activation state"
+ "%s Linwood disabled — destroying rcHandlingClient for hybrid SDSD"
+ "%s Linwood enabled and available changed to %{public}@, first pass channels 0x%{public}llx -> 0x%{public}llx. Apply the current voice trigger asset again."
+ "%s Linwood enabled and available changed to %{public}@, first pass channels 0x%{public}llx do not change"
+ "%s Linwood enabled — creating rcHandlingClient for hybrid SDSD"
+ "%s Odeon VT with “Sound When Using Siri” disabled, suppressing twoshot alert play"
+ "%s Report unexpectedly long launch latency %{public}.3f"
+ "%s Report unexpectedly long launch latency %{public}.3f AudioTimeConverter: %@"
+ "%s Reporting didStartRecording early, ahead of the audio stream start"
+ "%s Sending client speechControllerDidStartRecording successfully? %{public}@"
+ "%s Sending client speechControllerDidStartRecording successfully? %{public}@, audioDeviceInfo = %{public}@"
+ "%s Setting the exclave asset for enrollment locale %{public}@ failed, restoring the regular asset"
+ "%s Speech Controller to use default channel for OdeonProxy VT: %{public}tu"
+ "%s Trigger Audio length %lu, format: %@"
+ "%s Using %{public}@=%{public}@ from section %{public}@"
+ "%s VoiceTrigger cannot be turned on since Hearst is routed and owned with A2DP"
+ "%s VoiceTrigger cannot be turned on since Siri locale is not FarField VT supported"
+ "%s VoiceTrigger cannot be turned on since other non-eligible App is recording and we are not in a connected or outgoing call"
+ "%s VoiceTrigger is already listening, reuse it for the enrollment gate"
+ "%s VoiceTrigger is disabled, clean up second pass checker cached irs"
+ "%s VoiceTrigger is disabled, keep cached irs on HomePod"
+ "%s Waiting for enrollment voice trigger"
+ "%s Wrote trigger audio slice as a PCM WAV file: %@"
+ "%s fromState:%llu, toState:%llu, hostTime:%llu"
+ "%s isSiriMode=%d, speechEvent=%ld, wasRequestCancelled=%d, shouldSuppressAlert=%d, recordRoute=%@"
+ "%s reporting request completion with %s:%llu"
+ "%s skip purging cached irs for endpoint asset"
+ "%s stop alert: didWin=%d, withError=%d, recordRoute=%@"
+ "%s tts Finished:%u isRequestCompleted:%u ttsEndHostTime:%llu currentHostTime:%llu"
+ "+[CSMyriadPHash getTriggerAudioForVoiceTriggerInfo:withHostTime:writeFile:]"
+ "-[CSAggressiveECModeHandler init]"
+ "-[CSAsset(SpeakerRecognition) _firstNumberForKey:inSectionKeys:]"
+ "-[CSAttSiriAttentionAssetsStatusProvider initWithMitigationAssetHandler:delegate:]"
+ "-[CSAttSiriAudioSessionStateClient dispatchStateChangedFrom:to:hostTime:]"
+ "-[CSBuiltInVoiceTrigger _finishEnrollmentGateWithTriggerInfo:errorCode:]"
+ "-[CSBuiltInVoiceTrigger _handleEnrollmentGateSecondPassResult:]"
+ "-[CSBuiltInVoiceTrigger _setExclaveAsset:fallbackLocale:completion:]_block_invoke"
+ "-[CSBuiltInVoiceTrigger _stopAPVoiceTriggerWithCompletion:]"
+ "-[CSBuiltInVoiceTrigger _stopAPVoiceTriggerWithCompletion:]_block_invoke"
+ "-[CSBuiltInVoiceTrigger awaitEnrollmentVoiceTriggerWithCompletion:]_block_invoke"
+ "-[CSBuiltInVoiceTrigger beginEnrollmentForLocale:]_block_invoke"
+ "-[CSBuiltInVoiceTrigger endEnrollment]_block_invoke"
+ "-[CSBuiltInVoiceTrigger linwoodEnabledAndAvailableMonitor:didReceiveEnabledAndAvailable:]_block_invoke"
+ "-[CSDeviceSelectionNotifier _notifyTriggerAudioSliceVoiceTriggerInfo:]"
+ "-[CSDeviceSelectionNotifier _notifyTriggerAudioSliceVoiceTriggerInfo:]_block_invoke"
+ "-[CSSiriSpeechRecorder _playStopAlertWithError:]"
+ "-[CSSiriSpeechRecorder _waitForElectionThenPlayStopAlertWithError:recordRoute:]_block_invoke"
+ "-[CSSiriSpeechRecorder suppressUtteranceGradingIfRequiredForElection:]_block_invoke"
+ "-[CSSpeechController _invalidateRecordSessionActivationState]"
+ "-[CSSpeechController _noteAudioSessionActivatedForRecord:]_block_invoke"
+ "-[CSSpeechController _notifyDelegateDidStartRecordingSuccessfully:error:]"
+ "-[CSSpeechController _updateRCHandlingClientForLinwoodChange]"
+ "-[CSVoiceTriggerAssetHandlerMac _handleTriggerAssetRefresh]_block_invoke"
+ "-[CSVoiceTriggerEnabledPolicyATVExclave _addVoiceTriggerEnabledConditions]_block_invoke"
+ "-[CSVoiceTriggerSecondPass _secondPassChannelForFirstPassChannel:channelSelectionScores:isLinwoodEnabledAndAvailable:]"
+ "2"
+ "CSSpeechRecordSettingsKey_serverAudioSentByClient"
+ "CSVoiceTriggerAssetHandlerMac.m"
+ "Nil asset"
+ "Recording stop alert"
+ "TriggerAudioSlice-"
+ "float32"
+ "int16"
+ "requestAudioDeviceInfo"
+ "ttsEndHostTime"
+ "v20@?0B8@\"SCDAElectionOutcome\"12"
+ "\xa5"
+ "\xf03"
- "%@"
- "%@ Interrupted"
- "%@ Invalidated"
- "%@/%@%@.pcm.wav"
- "%s #deviceSelection Error - no audio chunk for channel: %@"
- "%s #deviceSelection Error appending buffer to generator: %@"
- "%s #deviceSelection configured to grab maximum of %f seconds of audio"
- "%s #deviceSelection signature duration == 0.0, skipping"
- "%s BTLE Myriad Not explicitly playing speech stop alert"
- "%s BTLE speech controller began waiting for Myriad decision"
- "%s Client %{public}p connection disconnected, noticing xpc listener"
- "%s Created OSDAnalyzer: %{public}@"
- "%s Disable FF since this is Exclave hardware without Siri DSP"
- "%s Donated fingerprint (%@, at: %llu) successfully"
- "%s Failed to donate fingerprint: %@"
- "%s Failed to get audio stream handle ID : %{publid}@"
- "%s Failed to save shazam signature chunk to file %{public}@"
- "%s Fingerprint duration = %f Signature len = %d channel = %@"
- "%s Report unexpectedly long launch latency %{publlic}.3f"
- "%s Report unexpectedly long launch latency %{publlic}.3f AudioTimeConverter: %@"
- "%s Sending client speechControllerDidStartRecording successfully? %{pubic}@"
- "%s Sending client speechControllerDidStartRecording successfully? %{pubic}@, audioDeviceInfo = %{public}@"
- "%s Signature length %lu"
- "%s VoiceTrigger is disabled, clean up cached ir path"
- "%s Wrote the fingerprint audio buffer as a PCM WAV file: %@"
- "%s fromState:%llu, toState:%llu"
- "%s isSiriMode=%d, speechEvent=%ld, wasRequestCancelled=%d, shouldSuppressAlert=%d, isMonitoringMyriadEvents=%d, didMyriadWin=%d, recordRoute=%@"
- "%s purging for specific device is not handled here"
- "%s tts Finished:%u isRequestCompleted:%u"
- "+[CSMyriadPHash _generateFingerPrintFromVoiceTriggerInfo:audioHostTime:usingGenerator:]"
- "+[CSMyriadPHash generateFingerprintForVoiceTriggerInfo:forTime:]"
- "-[CSAttSiriAttentionAssetsStatusProvider initWithMitigationAssetHandler:]"
- "-[CSAttSiriAudioSessionStateClient dispatchStateChangedFrom:to:]"
- "-[CSBuiltInVoiceTrigger _stopAPVoiceTrigger]"
- "-[CSBuiltInVoiceTrigger _stopAPVoiceTrigger]_block_invoke"
- "-[CSBuiltInVoiceTrigger _stopListening]"
- "-[CSBuiltInVoiceTrigger _stopListening]_block_invoke"
- "-[CSDeviceSelectionNotifier _notifyFingerprintForVoiceTriggerInfo:]"
- "-[CSDeviceSelectionNotifier _notifyFingerprintForVoiceTriggerInfo:]_block_invoke"
- "-[CSEndpointAnalyzerBase getHybridEndpointerConfigForAsset:]"
- "-[CSOnDeviceCachedIrPurgingHandler _purgeCachedIrFilesWithAsset:]"
- "-[CSSiriSpeechRecorder suppressUtteranceGradingIfRequired]"
- "-[CSSiriSpeechRecorder suppressUtteranceGradingIfRequired]_block_invoke"
- "Assistant/SpeechPersonalizedLM"
- "Assistant/SpeechPersonalizedLM_Fides"
- "CSMyriadPHash_Test.h"
- "CSOnDeviceCachedIrPurgingHandler"
- "Class getSHSignatureGeneratorClass(void)_block_invoke"
- "Client is 24-hour job"
- "Client is DictationPersonalizationFidesPlugin"
- "Client is PersonalizedLmFidesPlugin"
- "Dealloc-ing"
- "Input directory path(%@) does not match expected path"
- "Invalidating"
- "Received Error %@"
- "Received an error while accessing %@ service: %@"
- "SHSignatureGenerator"
- "ShazamPCM-"
- "SpeechModelTrainingClient"
- "buildSpeechProfile is unavailable when siri_vocabulary_speech_profile feature flag is enabled."
- "com.apple.corespeech.speechmodeltraining.xpc"
- "com.apple.siri.speechmodeltraining"
- "com.apple.speech.speechmodeltraining"
- "personalizedLMPath=%@ fidesPersonalizedLMPath=%@"
- "siri_vocabulary_speech_profile"
- "softlink:r:path:/System/Library/Frameworks/ShazamKit.framework/ShazamKit"
- "void *ShazamKitLibrary(void)"
- "\xa3"
- "\xf0#"
```
