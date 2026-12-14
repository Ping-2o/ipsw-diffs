## CoreSpeech

> `/System/Library/PrivateFrameworks/CoreSpeech.framework/CoreSpeech`

```diff

-3605.32.1.0.0
-  __TEXT.__text: 0x14c5ec
-  __TEXT.__lazy_helpers: 0x54
-  __TEXT.__objc_methlist: 0x14ffc
+3610.19.5.11.2
+  __TEXT.__text: 0x14e72c
+  __TEXT.__lazy_helpers: 0xa8
+  __TEXT.__objc_methlist: 0x15264
   __TEXT.__const: 0x45c
-  __TEXT.__dlopen_cstrs: 0x1e0
-  __TEXT.__gcc_except_tab: 0x32e8
-  __TEXT.__cstring: 0x28f4c
-  __TEXT.__oslogstring: 0x2063d
-  __TEXT.__unwind_info: 0x4ff0
+  __TEXT.__dlopen_cstrs: 0x197
+  __TEXT.__gcc_except_tab: 0x32fc
+  __TEXT.__cstring: 0x29145
+  __TEXT.__oslogstring: 0x20d7b
+  __TEXT.__unwind_info: 0x5088
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x4330
+  __DATA_CONST.__const: 0x4460
   __DATA_CONST.__objc_classlist: 0x868
   __DATA_CONST.__objc_catlist: 0x40
-  __DATA_CONST.__objc_protolist: 0x4e0
+  __DATA_CONST.__objc_protolist: 0x500
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0xaef8
+  __DATA_CONST.__objc_selrefs: 0xb040
   __DATA_CONST.__objc_protorefs: 0x98
   __DATA_CONST.__objc_superrefs: 0x6a0
   __DATA_CONST.__objc_arraydata: 0x3f0
-  __DATA_CONST.__got: 0x1b58
-  __AUTH_CONST.__const: 0x1ec0
-  __AUTH_CONST.__cfstring: 0x9640
-  __AUTH_CONST.__objc_const: 0x21588
+  __DATA_CONST.__got: 0x1b68
+  __AUTH_CONST.__const: 0x1e80
+  __AUTH_CONST.__cfstring: 0x96a0
+  __AUTH_CONST.__objc_const: 0x217d0
   __AUTH_CONST.__weak_auth_got: 0x28
-  __AUTH_CONST.__lazy_load_got: 0x8
+  __AUTH_CONST.__lazy_load_got: 0x10
   __AUTH_CONST.__objc_intobj: 0x9c0
   __AUTH_CONST.__objc_doubleobj: 0xb0
   __AUTH_CONST.__objc_dictobj: 0x3c0
   __AUTH_CONST.__objc_floatobj: 0x4f0
   __AUTH_CONST.__objc_arrayobj: 0x120
-  __AUTH_CONST.__auth_got: 0xdb0
+  __AUTH_CONST.__auth_got: 0xdc0
   __AUTH.__objc_data: 0x3ca0
-  __DATA.__objc_ivar: 0x19bc
-  __DATA.__data: 0x3a14
-  __DATA.__bss: 0x660
+  __DATA.__objc_ivar: 0x19e0
+  __DATA.__data: 0x3b94
+  __DATA.__bss: 0x640
   __DATA.__common: 0x10
   __DATA_DIRTY.__objc_data: 0x1770
   __DATA_DIRTY.__data: 0xc0
-  __DATA_DIRTY.__bss: 0x150
+  __DATA_DIRTY.__bss: 0x160
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/Accelerate.framework/Accelerate

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 8190
-  Symbols:   14246
-  CStrings:  5618
+  Functions: 8240
+  Symbols:   14335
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
+ -[CSBuiltInVoiceTrigger _finishEnrollmentGateWithTriggerInfo:errorCode:]
+ -[CSBuiltInVoiceTrigger _handleEnrollmentGateSecondPassResult:]
+ -[CSBuiltInVoiceTrigger _isLinwoodEnabledAndAvailable]
+ -[CSBuiltInVoiceTrigger _setExclaveAsset:fallbackLocale:completion:]
+ -[CSBuiltInVoiceTrigger _shouldRequestExclaveAudioWithProvider:]
+ -[CSBuiltInVoiceTrigger _shouldRunVoiceTrigger]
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
+ -[CSEndpointerXPCClient cachedEventTypeByRequestId]
+ -[CSEndpointerXPCClient cachedMetricsByRequestId]
+ -[CSEndpointerXPCClient setCachedEventTypeByRequestId:]
+ -[CSEndpointerXPCClient setCachedMetricsByRequestId:]
+ -[CSOnDeviceCachedIrPurgingHandler _cleanUpSecondPassCheckerCachedIrs]
+ -[CSSiriAudioActivationInfo _canPrewarmForCrownHold]
+ -[CSSiriSpeechRecorder setServerAudioSentByClient:]
+ -[CSSpeechController _updateRCHandlingClientForLinwoodChange]
+ -[CSSpeechController dealloc]
+ -[CSSpeechController intelligenceAsrOnServerEnabledMonitor:didReceiveEnabled:]
+ -[CSSpeechManager builtInVoiceTrigger]
+ -[CSVoiceTriggerSecondPass _isLinwoodEnabledAndAvailable]
+ -[CSVoiceTriggerSecondPass _secondPassChannelForFirstPassChannel:channelSelectionScores:isLinwoodEnabledAndAvailable:]
+ -[CSVoiceTriggerSecondPassRequestOption setSuppressSiriActivation:]
+ -[CSVoiceTriggerSecondPassRequestOption suppressSiriActivation]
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
+ GCC_except_table1803
+ GCC_except_table1805
+ GCC_except_table1807
+ GCC_except_table1813
+ GCC_except_table1873
+ GCC_except_table1899
+ GCC_except_table1905
+ GCC_except_table1986
+ GCC_except_table2006
+ GCC_except_table2122
+ GCC_except_table2271
+ GCC_except_table2301
+ GCC_except_table2304
+ GCC_except_table2307
+ GCC_except_table2312
+ GCC_except_table2324
+ GCC_except_table2329
+ GCC_except_table2332
+ GCC_except_table2424
+ GCC_except_table2430
+ GCC_except_table2473
+ GCC_except_table2477
+ GCC_except_table2496
+ GCC_except_table2529
+ GCC_except_table2640
+ GCC_except_table269
+ GCC_except_table2699
+ GCC_except_table2711
+ GCC_except_table272
+ GCC_except_table2742
+ GCC_except_table2767
+ GCC_except_table2778
+ GCC_except_table2813
+ GCC_except_table2814
+ GCC_except_table2816
+ GCC_except_table2820
+ GCC_except_table2826
+ GCC_except_table2827
+ GCC_except_table2830
+ GCC_except_table2831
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
+ GCC_except_table3740
+ GCC_except_table3742
+ GCC_except_table3745
+ GCC_except_table3756
+ GCC_except_table3766
+ GCC_except_table3772
+ GCC_except_table3775
+ GCC_except_table3778
+ GCC_except_table3779
+ GCC_except_table3782
+ GCC_except_table3783
+ GCC_except_table3784
+ GCC_except_table3786
+ GCC_except_table3788
+ GCC_except_table3789
+ GCC_except_table3800
+ GCC_except_table3805
+ GCC_except_table3806
+ GCC_except_table3807
+ GCC_except_table3808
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
+ GCC_except_table4871
+ GCC_except_table4878
+ GCC_except_table4884
+ GCC_except_table4967
+ GCC_except_table5130
+ GCC_except_table5140
+ GCC_except_table5164
+ GCC_except_table5184
+ GCC_except_table5267
+ GCC_except_table5281
+ GCC_except_table5290
+ GCC_except_table5297
+ GCC_except_table5303
+ GCC_except_table5308
+ GCC_except_table5316
+ GCC_except_table5322
+ GCC_except_table5335
+ GCC_except_table5341
+ GCC_except_table5359
+ GCC_except_table5360
+ GCC_except_table5361
+ GCC_except_table5362
+ GCC_except_table5364
+ GCC_except_table5365
+ GCC_except_table5366
+ GCC_except_table5367
+ GCC_except_table5368
+ GCC_except_table5370
+ GCC_except_table5371
+ GCC_except_table5374
+ GCC_except_table5389
+ GCC_except_table5420
+ GCC_except_table5477
+ GCC_except_table5481
+ GCC_except_table5535
+ GCC_except_table554
+ GCC_except_table5565
+ GCC_except_table5568
+ GCC_except_table5660
+ GCC_except_table5681
+ GCC_except_table5693
+ GCC_except_table5697
+ GCC_except_table5707
+ GCC_except_table584
+ GCC_except_table585
+ GCC_except_table586
+ GCC_except_table590
+ GCC_except_table5946
+ GCC_except_table5997
+ GCC_except_table6037
+ GCC_except_table6046
+ GCC_except_table6076
+ GCC_except_table610
+ GCC_except_table612
+ GCC_except_table6150
+ GCC_except_table618
+ GCC_except_table6292
+ GCC_except_table6397
+ GCC_except_table6405
+ GCC_except_table6425
+ GCC_except_table6430
+ GCC_except_table644
+ GCC_except_table6536
+ GCC_except_table6591
+ GCC_except_table6671
+ GCC_except_table6693
+ GCC_except_table6694
+ GCC_except_table6704
+ GCC_except_table6705
+ GCC_except_table6717
+ GCC_except_table6748
+ GCC_except_table6759
+ GCC_except_table6764
+ GCC_except_table6769
+ GCC_except_table6797
+ GCC_except_table6869
+ GCC_except_table6881
+ GCC_except_table6904
+ GCC_except_table6915
+ GCC_except_table6918
+ GCC_except_table6941
+ GCC_except_table6953
+ GCC_except_table697
+ GCC_except_table7000
+ GCC_except_table717
+ GCC_except_table7250
+ GCC_except_table7286
+ GCC_except_table7359
+ GCC_except_table7413
+ GCC_except_table7436
+ GCC_except_table7472
+ GCC_except_table7491
+ GCC_except_table7502
+ GCC_except_table7647
+ GCC_except_table7655
+ GCC_except_table773
+ GCC_except_table775
+ GCC_except_table7771
+ GCC_except_table7772
+ GCC_except_table7773
+ GCC_except_table7774
+ GCC_except_table7775
+ GCC_except_table7780
+ GCC_except_table779
+ GCC_except_table784
+ GCC_except_table7889
+ GCC_except_table7897
+ GCC_except_table7903
+ GCC_except_table7931
+ GCC_except_table7937
+ GCC_except_table7943
+ GCC_except_table8082
+ GCC_except_table950
+ GCC_except_table962
+ GCC_except_table965
+ _AFDeviceIsLinwoodCapableWithAsrOnServer
+ _AFIsLinwoodEnabledAndAvailable
+ _OBJC_CLASS_$_CSCompanionRuntimeThresholdKeys
+ _OBJC_CLASS_$_CSIntelligenceAsrOnServerEnabledMonitor
+ _OBJC_CLASS_$_CSLinwoodEnabledAndAvailableMonitor
+ _OBJC_CLASS_$_DeviceSelectionTriggerAudio
+ _OBJC_CLASS_$_DeviceSelectionTriggerAudio$lazyGOT
+ _OBJC_CLASS_$_DeviceSelectionTriggerAudio$lazyGOT$loadHelper_x8
+ _OBJC_IVAR_$_CSAttSiriAttentionAssetsStatusProvider._assetHandler
+ _OBJC_IVAR_$_CSBuiltInVoiceTrigger._enrollmentGateCompletion
+ _OBJC_IVAR_$_CSBuiltInVoiceTrigger._enrollmentGateStartedAPVoiceTrigger
+ _OBJC_IVAR_$_CSBuiltInVoiceTrigger._enrollmentLocale
+ _OBJC_IVAR_$_CSBuiltInVoiceTrigger._isEnrollmentGateActive
+ _OBJC_IVAR_$_CSBuiltInVoiceTrigger._isListeningWithActiveCallContext
+ _OBJC_IVAR_$_CSEndpointerXPCClient._cachedEventTypeByRequestId
+ _OBJC_IVAR_$_CSEndpointerXPCClient._cachedMetricsByRequestId
+ _OBJC_IVAR_$_CSSiriSpeechRecorder._serverAudioSentByClient
+ _OBJC_IVAR_$_CSVoiceTriggerSecondPassRequestOption._suppressSiriActivation
+ _OBJC_IVAR_$_CSVoiceTriggerStatistics._vtStatsBiomeSource
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSBuiltInVoiceTriggering
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSIntelligenceAsrOnServerEnabledMonitorDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSLinwoodEnabledAndAvailableMonitorDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSVoiceTriggerManagerProviding
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSBuiltInVoiceTriggering
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSIntelligenceAsrOnServerEnabledMonitorDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSLinwoodEnabledAndAvailableMonitorDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSVoiceTriggerManagerProviding
+ __OBJC_$_PROTOCOL_REFS_CSBuiltInVoiceTriggering
+ __OBJC_$_PROTOCOL_REFS_CSIntelligenceAsrOnServerEnabledMonitorDelegate
+ __OBJC_$_PROTOCOL_REFS_CSLinwoodEnabledAndAvailableMonitorDelegate
+ __OBJC_$_PROTOCOL_REFS_CSVoiceTriggerManagerProviding
+ __OBJC_LABEL_PROTOCOL_$_CSBuiltInVoiceTriggering
+ __OBJC_LABEL_PROTOCOL_$_CSIntelligenceAsrOnServerEnabledMonitorDelegate
+ __OBJC_LABEL_PROTOCOL_$_CSLinwoodEnabledAndAvailableMonitorDelegate
+ __OBJC_LABEL_PROTOCOL_$_CSVoiceTriggerManagerProviding
+ __OBJC_PROTOCOL_$_CSBuiltInVoiceTriggering
+ __OBJC_PROTOCOL_$_CSIntelligenceAsrOnServerEnabledMonitorDelegate
+ __OBJC_PROTOCOL_$_CSLinwoodEnabledAndAvailableMonitorDelegate
+ __OBJC_PROTOCOL_$_CSVoiceTriggerManagerProviding
+ ___38-[CSBuiltInVoiceTrigger endEnrollment]_block_invoke
+ ___50-[CSBuiltInVoiceTrigger beginEnrollmentForLocale:]_block_invoke
+ ___57-[CSBuiltInVoiceTrigger cancelEnrollmentVoiceTriggerWait]_block_invoke
+ ___63+[CSSpeechController continuousVoiceTriggerActivationUserInfo:]_block_invoke
+ ___63-[CSBuiltInVoiceTrigger _handleEnrollmentGateSecondPassResult:]_block_invoke
+ ___66-[CSAttSiriAttentionAssetsStatusProvider _fetchCurrentAssetStatus]_block_invoke
+ ___67-[CSBuiltInVoiceTrigger awaitEnrollmentVoiceTriggerWithCompletion:]_block_invoke
+ ___68-[CSBuiltInVoiceTrigger _setExclaveAsset:fallbackLocale:completion:]_block_invoke
+ ___70-[CSDeviceSelectionNotifier _notifyTriggerAudioSliceVoiceTriggerInfo:]_block_invoke
+ ___70-[CSOnDeviceCachedIrPurgingHandler _cleanUpSecondPassCheckerCachedIrs]_block_invoke
+ ___78-[CSSpeechController intelligenceAsrOnServerEnabledMonitor:didReceiveEnabled:]_block_invoke
+ ___89-[CSBuiltInVoiceTrigger linwoodEnabledAndAvailableMonitor:didReceiveEnabledAndAvailable:]_block_invoke
+ ___block_descriptor_41_e8_32s_e8_v16?0Q8ls32l8
+ ___block_descriptor_48_e8_32bs_e5_v8?0ls32l8
+ ___block_descriptor_48_e8_32s40bs_e8_v16?0Q8ls40l8s32l8
+ ___block_descriptor_48_e8_32s40s_e8_v12?0B8ls32l8s40l8
+ ___block_descriptor_48_e8_32s_e31_v16?0"<SCDAContextMutating>"8ls32l8
+ ___block_descriptor_56_e8_32s40bs_e18_v16?0"NSString"8ls32l8s40l8
+ ___block_descriptor_56_e8_32s40bs_e23_v28?0B8"NSError"12Q20ls32l8s40l8
+ ___block_descriptor_56_e8_32s40bs_e26_v36?0B8"NSError"12Q20Q28ls32l8s40l8
+ ___block_descriptor_73_e8_32s40s48s56w_e58_v24?0"CSVoiceTriggerSecondPassResultHolder"8"NSError"16ls32l8w56l8s40l8s48l8
- +[CSMyriadPHash _generateFingerPrintFromVoiceTriggerInfo:audioHostTime:usingGenerator:]
- +[CSMyriadPHash generateFingerprintForVoiceTriggerInfo:forTime:]
- -[CSBuiltInVoiceTrigger _stopListening]
- -[CSDeviceSelectionNotifier _notifyFingerprintForVoiceTriggerInfo:]
- -[CSEndpointerXPCClient cachedEventType]
- -[CSEndpointerXPCClient cachedMetrics]
- -[CSEndpointerXPCClient setCachedEventType:]
- -[CSEndpointerXPCClient setCachedMetrics:]
- -[CSOnDeviceCachedIrPurgingHandler _cleanUpOnDeviceCompilationPath]
- GCC_except_table1274
- GCC_except_table1286
- GCC_except_table1492
- GCC_except_table1564
- GCC_except_table1607
- GCC_except_table1621
- GCC_except_table1645
- GCC_except_table1649
- GCC_except_table1665
- GCC_except_table1668
- GCC_except_table1698
- GCC_except_table1796
- GCC_except_table1798
- GCC_except_table1800
- GCC_except_table1806
- GCC_except_table1866
- GCC_except_table1892
- GCC_except_table1898
- GCC_except_table1979
- GCC_except_table1999
- GCC_except_table2115
- GCC_except_table2264
- GCC_except_table2294
- GCC_except_table2297
- GCC_except_table2300
- GCC_except_table2305
- GCC_except_table2317
- GCC_except_table2322
- GCC_except_table2325
- GCC_except_table2417
- GCC_except_table2423
- GCC_except_table2463
- GCC_except_table2466
- GCC_except_table2488
- GCC_except_table2521
- GCC_except_table2632
- GCC_except_table267
- GCC_except_table2691
- GCC_except_table270
- GCC_except_table2703
- GCC_except_table2734
- GCC_except_table2759
- GCC_except_table2770
- GCC_except_table2804
- GCC_except_table2805
- GCC_except_table2806
- GCC_except_table2807
- GCC_except_table2808
- GCC_except_table2818
- GCC_except_table2819
- GCC_except_table2822
- GCC_except_table2832
- GCC_except_table2838
- GCC_except_table2841
- GCC_except_table2911
- GCC_except_table3181
- GCC_except_table3260
- GCC_except_table3299
- GCC_except_table3313
- GCC_except_table3335
- GCC_except_table3338
- GCC_except_table3341
- GCC_except_table3372
- GCC_except_table3432
- GCC_except_table3605
- GCC_except_table3631
- GCC_except_table3659
- GCC_except_table3694
- GCC_except_table3695
- GCC_except_table3697
- GCC_except_table3699
- GCC_except_table3715
- GCC_except_table3717
- GCC_except_table3719
- GCC_except_table3721
- GCC_except_table3723
- GCC_except_table3725
- GCC_except_table3727
- GCC_except_table3741
- GCC_except_table3747
- GCC_except_table3749
- GCC_except_table3751
- GCC_except_table3755
- GCC_except_table3757
- GCC_except_table3758
- GCC_except_table3759
- GCC_except_table376
- GCC_except_table3760
- GCC_except_table3763
- GCC_except_table3767
- GCC_except_table3769
- GCC_except_table3771
- GCC_except_table3776
- GCC_except_table3790
- GCC_except_table3793
- GCC_except_table3934
- GCC_except_table3958
- GCC_except_table4024
- GCC_except_table4040
- GCC_except_table4061
- GCC_except_table4153
- GCC_except_table4405
- GCC_except_table4476
- GCC_except_table4477
- GCC_except_table4481
- GCC_except_table4484
- GCC_except_table4488
- GCC_except_table449
- GCC_except_table4513
- GCC_except_table4516
- GCC_except_table4569
- GCC_except_table4575
- GCC_except_table4645
- GCC_except_table4850
- GCC_except_table4857
- GCC_except_table4870
- GCC_except_table4953
- GCC_except_table5113
- GCC_except_table5123
- GCC_except_table5147
- GCC_except_table5167
- GCC_except_table5250
- GCC_except_table5264
- GCC_except_table5273
- GCC_except_table5280
- GCC_except_table5286
- GCC_except_table5288
- GCC_except_table5291
- GCC_except_table5299
- GCC_except_table5301
- GCC_except_table5307
- GCC_except_table5319
- GCC_except_table5331
- GCC_except_table5338
- GCC_except_table5340
- GCC_except_table5342
- GCC_except_table5343
- GCC_except_table5344
- GCC_except_table5345
- GCC_except_table5347
- GCC_except_table5349
- GCC_except_table5350
- GCC_except_table5351
- GCC_except_table5354
- GCC_except_table5403
- GCC_except_table5460
- GCC_except_table5464
- GCC_except_table547
- GCC_except_table5518
- GCC_except_table5548
- GCC_except_table5551
- GCC_except_table5641
- GCC_except_table5655
- GCC_except_table5662
- GCC_except_table5678
- GCC_except_table5688
- GCC_except_table572
- GCC_except_table577
- GCC_except_table578
- GCC_except_table583
- GCC_except_table5917
- GCC_except_table5950
- GCC_except_table5955
- GCC_except_table6001
- GCC_except_table603
- GCC_except_table6031
- GCC_except_table604
- GCC_except_table605
- GCC_except_table6105
- GCC_except_table6247
- GCC_except_table6352
- GCC_except_table6360
- GCC_except_table637
- GCC_except_table6380
- GCC_except_table6385
- GCC_except_table6491
- GCC_except_table6546
- GCC_except_table6626
- GCC_except_table6648
- GCC_except_table6649
- GCC_except_table6659
- GCC_except_table6660
- GCC_except_table6672
- GCC_except_table6703
- GCC_except_table6714
- GCC_except_table6719
- GCC_except_table6724
- GCC_except_table6752
- GCC_except_table6824
- GCC_except_table6836
- GCC_except_table6859
- GCC_except_table6870
- GCC_except_table6873
- GCC_except_table6896
- GCC_except_table690
- GCC_except_table6908
- GCC_except_table6955
- GCC_except_table710
- GCC_except_table7205
- GCC_except_table7241
- GCC_except_table7314
- GCC_except_table7368
- GCC_except_table7391
- GCC_except_table7427
- GCC_except_table7446
- GCC_except_table7457
- GCC_except_table7601
- GCC_except_table7609
- GCC_except_table766
- GCC_except_table768
- GCC_except_table772
- GCC_except_table7725
- GCC_except_table7726
- GCC_except_table7727
- GCC_except_table7728
- GCC_except_table7729
- GCC_except_table7734
- GCC_except_table777
- GCC_except_table7797
- GCC_except_table7851
- GCC_except_table7857
- GCC_except_table7882
- GCC_except_table7888
- GCC_except_table7894
- GCC_except_table8032
- GCC_except_table943
- GCC_except_table955
- GCC_except_table958
- _OBJC_IVAR_$_CSEndpointerXPCClient._cachedEventType
- _OBJC_IVAR_$_CSEndpointerXPCClient._cachedMetrics
- _ShazamKitLibraryCore.frameworkLibrary
- ___39-[CSBuiltInVoiceTrigger _stopListening]_block_invoke
- ___67-[CSDeviceSelectionNotifier _notifyFingerprintForVoiceTriggerInfo:]_block_invoke
- ___67-[CSOnDeviceCachedIrPurgingHandler _cleanUpOnDeviceCompilationPath]_block_invoke
- ___73-[CSAttSiriAttentionAssetsStatusProvider initWithMitigationAssetHandler:]_block_invoke
- ___ShazamKitLibraryCore_block_invoke
- ___block_descriptor_72_e8_32s40s48s56w_e58_v24?0"CSVoiceTriggerSecondPassResultHolder"8"NSError"16ls32l8w56l8s40l8s48l8
- ___getSHSignatureGeneratorClass_block_invoke
- _getSHSignatureGeneratorClass.softClass
- _kVTEIInputLatency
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
+ "%s CSVoiceTriggerSecondPass[%{public}@]:First pass selected channel %{public}tu, using channel %{public}tu for second pass"
+ "%s CSVoiceTriggerSecondPass[%{public}@]:No first pass score for allowed channels 0x%{public}llx, using first pass channel %{public}tu"
+ "%s CSVoiceTriggerSecondPass[%{public}@]:Siri activation suppressed, skip prewarm"
+ "%s Cannot wait for enrollment voice trigger : %{public}@"
+ "%s Device Selection Feature or AToA (Audio Time of Arrival) disabled, returning"
+ "%s Disable PHS since the enrollment gate only needs a Hey Siri detection"
+ "%s Donated trigger audio slice (%@, at: %llu) successfully"
+ "%s Enrollment ended, restoring the exclave asset"
+ "%s Enrollment for locale %{public}@"
+ "%s Enrollment gate finished with error code %lu"
+ "%s Enrollment gate got second pass result %d"
+ "%s Failed to donate trigger audio slice: %@"
+ "%s Failed to save trigger audio slice to file %{public}@"
+ "%s Fingerprint frame skip rate : %lu"
+ "%s Linwood disabled — destroying rcHandlingClient for hybrid SDSD"
+ "%s Linwood enabled and available changed to %{public}@, first pass channels 0x%{public}llx -> 0x%{public}llx. Apply the current voice trigger asset again."
+ "%s Linwood enabled and available changed to %{public}@, first pass channels 0x%{public}llx do not change"
+ "%s Linwood enabled — creating rcHandlingClient for hybrid SDSD"
+ "%s Setting the exclave asset for enrollment locale %{public}@ failed, restoring the regular asset"
+ "%s Trigger Audio length %lu, format: %@"
+ "%s Using %{public}@=%{public}@ from section %{public}@"
+ "%s VoiceTrigger is already listening, reuse it for the enrollment gate"
+ "%s VoiceTrigger is disabled, clean up second pass checker cached irs"
+ "%s VoiceTrigger is disabled, keep cached irs on HomePod"
+ "%s Waiting for enrollment voice trigger"
+ "%s Wrote trigger audio slice as a PCM WAV file: %@"
+ "%s skip purging cached irs for endpoint asset"
+ "+[CSMyriadPHash getTriggerAudioForVoiceTriggerInfo:withHostTime:writeFile:]"
+ "-[CSAggressiveECModeHandler init]"
+ "-[CSAsset(SpeakerRecognition) _firstNumberForKey:inSectionKeys:]"
+ "-[CSAttSiriAttentionAssetsStatusProvider initWithMitigationAssetHandler:delegate:]"
+ "-[CSBuiltInVoiceTrigger _finishEnrollmentGateWithTriggerInfo:errorCode:]"
+ "-[CSBuiltInVoiceTrigger _handleEnrollmentGateSecondPassResult:]"
+ "-[CSBuiltInVoiceTrigger _setExclaveAsset:fallbackLocale:completion:]_block_invoke"
+ "-[CSBuiltInVoiceTrigger awaitEnrollmentVoiceTriggerWithCompletion:]_block_invoke"
+ "-[CSBuiltInVoiceTrigger beginEnrollmentForLocale:]_block_invoke"
+ "-[CSBuiltInVoiceTrigger endEnrollment]_block_invoke"
+ "-[CSBuiltInVoiceTrigger linwoodEnabledAndAvailableMonitor:didReceiveEnabledAndAvailable:]_block_invoke"
+ "-[CSDeviceSelectionNotifier _notifyTriggerAudioSliceVoiceTriggerInfo:]"
+ "-[CSDeviceSelectionNotifier _notifyTriggerAudioSliceVoiceTriggerInfo:]_block_invoke"
+ "-[CSSpeechController _updateRCHandlingClientForLinwoodChange]"
+ "-[CSVoiceTriggerSecondPass _secondPassChannelForFirstPassChannel:channelSelectionScores:isLinwoodEnabledAndAvailable:]"
+ "2"
+ "CSSpeechRecordSettingsKey_serverAudioSentByClient"
+ "TriggerAudioSlice-"
+ "float32"
+ "int16"
- "%@/%@%@.pcm.wav"
- "%s #deviceSelection Error - no audio chunk for channel: %@"
- "%s #deviceSelection Error appending buffer to generator: %@"
- "%s #deviceSelection configured to grab maximum of %f seconds of audio"
- "%s #deviceSelection signature duration == 0.0, skipping"
- "%s Created OSDAnalyzer: %{public}@"
- "%s Donated fingerprint (%@, at: %llu) successfully"
- "%s Failed to donate fingerprint: %@"
- "%s Failed to save shazam signature chunk to file %{public}@"
- "%s Fingerprint duration = %f Signature len = %d channel = %@"
- "%s Signature length %lu"
- "%s VoiceTrigger is disabled, clean up cached ir path"
- "%s Wrote the fingerprint audio buffer as a PCM WAV file: %@"
- "%s purging for specific device is not handled here"
- "+[CSMyriadPHash _generateFingerPrintFromVoiceTriggerInfo:audioHostTime:usingGenerator:]"
- "+[CSMyriadPHash generateFingerprintForVoiceTriggerInfo:forTime:]"
- "-[CSAttSiriAttentionAssetsStatusProvider initWithMitigationAssetHandler:]"
- "-[CSBuiltInVoiceTrigger _stopListening]"
- "-[CSBuiltInVoiceTrigger _stopListening]_block_invoke"
- "-[CSDeviceSelectionNotifier _notifyFingerprintForVoiceTriggerInfo:]"
- "-[CSDeviceSelectionNotifier _notifyFingerprintForVoiceTriggerInfo:]_block_invoke"
- "-[CSOnDeviceCachedIrPurgingHandler _purgeCachedIrFilesWithAsset:]"
- "CSMyriadPHash_Test.h"
- "CSOnDeviceCachedIrPurgingHandler"
- "Class getSHSignatureGeneratorClass(void)_block_invoke"
- "SHSignatureGenerator"
- "ShazamPCM-"
- "softlink:r:path:/System/Library/Frameworks/ShazamKit.framework/ShazamKit"
- "void *ShazamKitLibrary(void)"
```
