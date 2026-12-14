## MediaPlaybackCore

> `/System/Library/PrivateFrameworks/MediaPlaybackCore.framework/MediaPlaybackCore`

```diff

-26210.26.40.301.0
-  __TEXT.__text: 0x4aed6c
-  __TEXT.__objc_methlist: 0x17f60
+26300.26.46.101.0
+  __TEXT.__text: 0x4cc100
+  __TEXT.__objc_methlist: 0x182b0
   __TEXT.__dlopen_cstrs: 0x114
-  __TEXT.__const: 0x10a80
-  __TEXT.__oslogstring: 0x4d157
-  __TEXT.__cstring: 0x26063
-  __TEXT.__swift5_typeref: 0x54d0
-  __TEXT.__swift5_capture: 0xb1bc
-  __TEXT.__constg_swiftt: 0x7bdc
-  __TEXT.__swift5_reflstr: 0x5b02
-  __TEXT.__swift5_fieldmd: 0x5718
-  __TEXT.__swift5_builtin: 0x6f4
+  __TEXT.__const: 0x11200
+  __TEXT.__oslogstring: 0x4ebe2
+  __TEXT.__cstring: 0x263d5
+  __TEXT.__swift5_typeref: 0x5702
+  __TEXT.__swift5_capture: 0xb330
+  __TEXT.__constg_swiftt: 0x7eec
+  __TEXT.__swift5_reflstr: 0x5d62
+  __TEXT.__swift5_fieldmd: 0x59e8
+  __TEXT.__swift5_builtin: 0x708
   __TEXT.__swift5_mpenum: 0x130
-  __TEXT.__swift5_assocty: 0xbc0
-  __TEXT.__swift5_proto: 0x934
-  __TEXT.__swift5_types: 0x568
-  __TEXT.__swift_as_entry: 0x4b8
-  __TEXT.__swift_as_ret: 0x5e0
-  __TEXT.__swift_as_cont: 0xe54
-  __TEXT.__swift5_protos: 0xd8
+  __TEXT.__swift5_assocty: 0xc08
+  __TEXT.__swift5_proto: 0x970
+  __TEXT.__swift5_types: 0x58c
+  __TEXT.__swift_as_entry: 0x4f8
+  __TEXT.__swift_as_ret: 0x620
+  __TEXT.__swift_as_cont: 0xf10
+  __TEXT.__swift5_protos: 0xe8
   __TEXT.__swift5_types2: 0x4
-  __TEXT.__gcc_except_tab: 0x5a6c
+  __TEXT.__gcc_except_tab: 0x5b28
   __TEXT.__ustring: 0x4dc
-  __TEXT.__unwind_info: 0xdae8
-  __TEXT.__eh_frame: 0x105b8
+  __TEXT.__unwind_info: 0xe0f8
+  __TEXT.__eh_frame: 0x11480
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x9498
-  __DATA_CONST.__objc_classlist: 0xd30
+  __DATA_CONST.__const: 0x9600
+  __DATA_CONST.__objc_classlist: 0xd58
   __DATA_CONST.__objc_catlist: 0x298
-  __DATA_CONST.__objc_protolist: 0x7f0
+  __DATA_CONST.__objc_protolist: 0x7f8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xcc18
+  __DATA_CONST.__objc_selrefs: 0xcd90
   __DATA_CONST.__objc_protorefs: 0x3a0
-  __DATA_CONST.__objc_superrefs: 0x6d8
-  __DATA_CONST.__objc_arraydata: 0x288
-  __DATA_CONST.__got: 0x34a0
-  __AUTH_CONST.__const: 0x24018
-  __AUTH_CONST.__cfstring: 0x1ede0
-  __AUTH_CONST.__objc_const: 0x349d0
-  __AUTH_CONST.__objc_intobj: 0x8a0
-  __AUTH_CONST.__objc_arrayobj: 0x270
+  __DATA_CONST.__objc_superrefs: 0x6e8
+  __DATA_CONST.__objc_arraydata: 0x280
+  __DATA_CONST.__got: 0x3530
+  __AUTH_CONST.__const: 0x245f0
+  __AUTH_CONST.__cfstring: 0x1f0a0
+  __AUTH_CONST.__objc_const: 0x35640
+  __AUTH_CONST.__objc_intobj: 0x8b8
+  __AUTH_CONST.__objc_arrayobj: 0x258
   __AUTH_CONST.__objc_dictobj: 0xc8
   __AUTH_CONST.__objc_doubleobj: 0x60
-  __AUTH_CONST.__auth_got: 0x34a0
-  __AUTH.__objc_data: 0x5a40
-  __AUTH.__data: 0x40f0
-  __DATA.__objc_ivar: 0x1adc
-  __DATA.__data: 0x7310
-  __DATA.__bss: 0xf538
-  __DATA.__common: 0x238
-  __DATA_DIRTY.__objc_data: 0x3598
-  __DATA_DIRTY.__data: 0x45d8
+  __AUTH_CONST.__auth_got: 0x3580
+  __AUTH.__objc_data: 0x5c38
+  __AUTH.__data: 0x4390
+  __DATA.__objc_ivar: 0x1b40
+  __DATA.__data: 0x75e0
+  __DATA.__bss: 0xfac8
+  __DATA.__common: 0x280
+  __DATA_DIRTY.__objc_data: 0x35f0
+  __DATA_DIRTY.__data: 0x45e8
   __DATA_DIRTY.__bss: 0x1328
   __DATA_DIRTY.__common: 0xc8
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 24731
-  Symbols:   18718
-  CStrings:  8299
+  Functions: 25329
+  Symbols:   18946
+  CStrings:  8409
 
Symbols:
+ +[MPCPlaybackPerformanceController supportsAssetConnectionPrewarming]
+ -[MPCAssistantPlaybackQueue privateListeningOverride]
+ -[MPCAssistantPlaybackQueue setPrivateListeningOverride:]
+ -[MPCModelGenericAVItem _applyTimedMetadataResponse:metadataChangeTime:]
+ -[MPCModelGenericAVItem _computeNormalizedGainFromPlayerItem:reason:]
+ -[MPCModelGenericAVItem _prepareLeaseWithShouldRequireLeaseAcquisition:completesWhenRequestSent:completionHandler:]
+ -[MPCModelGenericAVItem cachedTimebase]
+ -[MPCModelGenericAVItem normalizedGain]
+ -[MPCModelGenericAVItem setCachedTimebase:]
+ -[MPCModelGenericAVItem setNormalizedGain:]
+ -[MPCModelGenericAVItemTimedMetadataRequest lastFinalResponse]
+ -[MPCModelGenericAVItemTimedMetadataRequest setLastFinalResponse:]
+ -[MPCPlayPerfMetrics set_tokenMintWaitTime:]
+ -[MPCPlayPerfMetrics tokenMintWaitTime]
+ -[MPCPlaybackAccount _isUnknownAccount]
+ -[MPCPlaybackAccountManager _defaultMediaUserChangedNotification:]
+ -[MPCPlaybackEngine assetTokenManager]
+ -[MPCPlaybackEngine audioTapDelegate]
+ -[MPCPlaybackEngine isSelfieSingSessionActive]
+ -[MPCPlaybackEngine selfieSingSessionController]
+ -[MPCPlaybackEngine setAudioTapDelegate:]
+ -[MPCPlaybackEngine takeSelfieSingSessionAssertion]
+ -[MPCPlaybackPerformanceController prewarmFrequentHLSConnections]
+ -[MPCPlaybackPerformanceController recordHLSAssetURL:options:]
+ -[MPCPlayerItemConfigurator assetTokenManager]
+ -[MPCReportingLyricsViewEvent isSelfieSingShare]
+ -[MPCReportingLyricsViewEvent setSelfieSingShare:]
+ -[MPCSelfieSingSessionController .cxx_destruct]
+ -[MPCSelfieSingSessionController _assertionDidInvalidateWithIdentifier:released:]
+ -[MPCSelfieSingSessionController _scheduleActiveStateUpdate]
+ -[MPCSelfieSingSessionController _updateActiveState]
+ -[MPCSelfieSingSessionController initWithEngineID:activeStateHandler:]
+ -[MPCSelfieSingSessionController isActive]
+ -[MPCSelfieSingSessionController takeAssertion]
+ -[MPCSingleTrackAudioProcessor currentContentItemID]
+ -[MPCSingleTrackAudioProcessor setCurrentContentItemID:]
+ -[MPCWhiskyController engineDidBeginSelfieSingSession:]
+ -[MPCWhiskyController engineDidEndSelfieSingSession:]
+ -[_MPCPlaybackEnginePlayer engineDidBeginSelfieSingSession:]
+ -[_MPCPlaybackEnginePlayer engineDidEndSelfieSingSession:]
+ -[_MPCSelfieSingSessionAssertion .cxx_destruct]
+ -[_MPCSelfieSingSessionAssertion _invalidateReleased:]
+ -[_MPCSelfieSingSessionAssertion _invalidateReplaced]
+ -[_MPCSelfieSingSessionAssertion dealloc]
+ -[_MPCSelfieSingSessionAssertion description]
+ -[_MPCSelfieSingSessionAssertion identifier]
+ -[_MPCSelfieSingSessionAssertion initWithController:]
+ -[_MPCSelfieSingSessionAssertion invalidate]
+ -[_MPCSelfieSingSessionAssertion isInvalidated]
+ GCC_except_table1003
+ GCC_except_table1007
+ GCC_except_table1010
+ GCC_except_table1013
+ GCC_except_table1203
+ GCC_except_table1208
+ GCC_except_table1210
+ GCC_except_table1380
+ GCC_except_table1382
+ GCC_except_table1429
+ GCC_except_table1447
+ GCC_except_table1454
+ GCC_except_table1491
+ GCC_except_table1503
+ GCC_except_table1512
+ GCC_except_table1555
+ GCC_except_table1728
+ GCC_except_table1730
+ GCC_except_table1743
+ GCC_except_table1748
+ GCC_except_table1818
+ GCC_except_table1904
+ GCC_except_table1905
+ GCC_except_table196
+ GCC_except_table2016
+ GCC_except_table2036
+ GCC_except_table2038
+ GCC_except_table2067
+ GCC_except_table2076
+ GCC_except_table2081
+ GCC_except_table2083
+ GCC_except_table2086
+ GCC_except_table2097
+ GCC_except_table2107
+ GCC_except_table2222
+ GCC_except_table2273
+ GCC_except_table2277
+ GCC_except_table2280
+ GCC_except_table2306
+ GCC_except_table2330
+ GCC_except_table2362
+ GCC_except_table2442
+ GCC_except_table2629
+ GCC_except_table2657
+ GCC_except_table2686
+ GCC_except_table2831
+ GCC_except_table2852
+ GCC_except_table2859
+ GCC_except_table2860
+ GCC_except_table2887
+ GCC_except_table2892
+ GCC_except_table2896
+ GCC_except_table2898
+ GCC_except_table2900
+ GCC_except_table2902
+ GCC_except_table2905
+ GCC_except_table2931
+ GCC_except_table2947
+ GCC_except_table2956
+ GCC_except_table2957
+ GCC_except_table2962
+ GCC_except_table2965
+ GCC_except_table2968
+ GCC_except_table2988
+ GCC_except_table2996
+ GCC_except_table3039
+ GCC_except_table3129
+ GCC_except_table3133
+ GCC_except_table3144
+ GCC_except_table3145
+ GCC_except_table3169
+ GCC_except_table3177
+ GCC_except_table3221
+ GCC_except_table3222
+ GCC_except_table3238
+ GCC_except_table3295
+ GCC_except_table3315
+ GCC_except_table3316
+ GCC_except_table3326
+ GCC_except_table3368
+ GCC_except_table3370
+ GCC_except_table3377
+ GCC_except_table3388
+ GCC_except_table3392
+ GCC_except_table3434
+ GCC_except_table3479
+ GCC_except_table3484
+ GCC_except_table359
+ GCC_except_table3616
+ GCC_except_table3637
+ GCC_except_table3644
+ GCC_except_table3669
+ GCC_except_table3673
+ GCC_except_table3683
+ GCC_except_table3740
+ GCC_except_table3745
+ GCC_except_table3749
+ GCC_except_table3819
+ GCC_except_table3918
+ GCC_except_table3922
+ GCC_except_table3933
+ GCC_except_table3949
+ GCC_except_table3955
+ GCC_except_table3964
+ GCC_except_table405
+ GCC_except_table4092
+ GCC_except_table413
+ GCC_except_table4137
+ GCC_except_table4138
+ GCC_except_table4158
+ GCC_except_table4167
+ GCC_except_table4186
+ GCC_except_table4191
+ GCC_except_table4193
+ GCC_except_table4207
+ GCC_except_table421
+ GCC_except_table4230
+ GCC_except_table4241
+ GCC_except_table430
+ GCC_except_table4330
+ GCC_except_table4349
+ GCC_except_table4362
+ GCC_except_table4373
+ GCC_except_table4404
+ GCC_except_table4575
+ GCC_except_table4576
+ GCC_except_table4754
+ GCC_except_table4789
+ GCC_except_table4791
+ GCC_except_table4799
+ GCC_except_table4807
+ GCC_except_table4822
+ GCC_except_table4830
+ GCC_except_table4838
+ GCC_except_table4848
+ GCC_except_table4863
+ GCC_except_table4907
+ GCC_except_table4921
+ GCC_except_table4937
+ GCC_except_table4940
+ GCC_except_table4946
+ GCC_except_table4998
+ GCC_except_table5036
+ GCC_except_table5124
+ GCC_except_table514
+ GCC_except_table5225
+ GCC_except_table530
+ GCC_except_table531
+ GCC_except_table547
+ GCC_except_table5470
+ GCC_except_table5471
+ GCC_except_table548
+ GCC_except_table5551
+ GCC_except_table5632
+ GCC_except_table5647
+ GCC_except_table5670
+ GCC_except_table5672
+ GCC_except_table5823
+ GCC_except_table5848
+ GCC_except_table5965
+ GCC_except_table6046
+ GCC_except_table6054
+ GCC_except_table6055
+ GCC_except_table6144
+ GCC_except_table6179
+ GCC_except_table6182
+ GCC_except_table6185
+ GCC_except_table6271
+ GCC_except_table6488
+ GCC_except_table6505
+ GCC_except_table6553
+ GCC_except_table6566
+ GCC_except_table7082
+ GCC_except_table7416
+ GCC_except_table7431
+ GCC_except_table7525
+ GCC_except_table7534
+ GCC_except_table7623
+ GCC_except_table7630
+ GCC_except_table7648
+ GCC_except_table7699
+ GCC_except_table7700
+ GCC_except_table7703
+ GCC_except_table7708
+ GCC_except_table7724
+ GCC_except_table799
+ GCC_except_table857
+ GCC_except_table937
+ GCC_except_table968
+ GCC_except_table971
+ GCC_except_table973
+ GCC_except_table978
+ GCC_except_table980
+ GCC_except_table993
+ GCC_except_table997
+ _AVPlayerInterstitialEventMonitorCurrentEventDidChangeNotification
+ _AVPlayerInterstitialEventMonitorEventsDidChangeNotification
+ _AudioFormatGetProperty
+ _CGRectGetHeight
+ _CGRectGetWidth
+ _ICUserProfileStoreDefaultMediaUserDidChangeNotification
+ _MPCPlaybackEngineEventAssetTokenSourceCached
+ _MPCPlaybackEngineEventAssetTokenSourceMinted
+ _MPCPlaybackEngineEventAssetTokenSourceResumeRefresh
+ _MPCPlaybackEngineEventAssetTokenSourceScheduledRefresh
+ _MPCPlaybackEngineEventAssetTokenSourceSeekRefresh
+ _MPCPlaybackEngineEventItemMetadataKeyRequiresAssetToken
+ _MPCPlaybackEngineEventPayloadKeyAssetTokenDurationSeconds
+ _MPCPlaybackEngineEventPayloadKeyAssetTokenError
+ _MPCPlaybackEngineEventPayloadKeyAssetTokenExpiration
+ _MPCPlaybackEngineEventPayloadKeyAssetTokenRefreshAttempt
+ _MPCPlaybackEngineEventPayloadKeyAssetTokenSource
+ _MPCPlaybackEngineEventPayloadKeyAssetTokenTTLSeconds
+ _MPCPlaybackEngineEventPayloadKeyInterstitialDuration
+ _MPCPlaybackEngineEventTypeAssetTokenAcquired
+ _MPCPlaybackEngineEventTypeSelfieSingSessionBegin
+ _MPCPlaybackEngineEventTypeSelfieSingSessionEnd
+ _MPModelPropertySongVisualTraits
+ _MPNowPlayingContentItemUserInfoKeyPodcastEpisodeRequiresAssetToken
+ _OBJC_CLASS_$_AVPlayerInterstitialEventController
+ _OBJC_CLASS_$_MPCAssetTokenManager
+ _OBJC_CLASS_$_MPCSelfieSingSessionController
+ _OBJC_CLASS_$_UIScreen
+ _OBJC_CLASS_$__MPCSelfieSingSessionAssertion
+ _OBJC_IVAR_$_MPCAssistantPlaybackQueue._privateListeningOverride
+ _OBJC_IVAR_$_MPCModelGenericAVItem._cachedTimebase
+ _OBJC_IVAR_$_MPCModelGenericAVItem._lastFinalTimedMetadataResponse
+ _OBJC_IVAR_$_MPCModelGenericAVItem._normalizedGain
+ _OBJC_IVAR_$_MPCModelGenericAVItem._timedMetadataStationFallbackGeneration
+ _OBJC_IVAR_$_MPCModelGenericAVItemTimedMetadataRequest._lastFinalResponse
+ _OBJC_IVAR_$_MPCModelRadioQueueFeeder._stationArtworkCacheRequestInFlight
+ _OBJC_IVAR_$_MPCPlaybackEngine._assetTokenManager
+ _OBJC_IVAR_$_MPCPlaybackEngine._audioTapDelegate
+ _OBJC_IVAR_$_MPCPlaybackEngine._selfieSingSessionController
+ _OBJC_IVAR_$_MPCPlaybackPerformanceController._hlsHostCounts
+ _OBJC_IVAR_$_MPCPlaybackPerformanceController._hlsPrewarmOptions
+ _OBJC_IVAR_$_MPCPlaybackPerformanceController._hlsTotalPlays
+ _OBJC_IVAR_$_MPCPlaybackPerformanceController._lastHLSConnectionActivity
+ _OBJC_IVAR_$_MPCQueueController._liveItemBeginQueueItemID
+ _OBJC_IVAR_$_MPCQueueController._liveItemBeginQueueSectionID
+ _OBJC_IVAR_$_MPCReportingLyricsViewEvent._selfieSingShare
+ _OBJC_IVAR_$_MPCSelfieSingSessionController._active
+ _OBJC_IVAR_$_MPCSelfieSingSessionController._activeStateHandler
+ _OBJC_IVAR_$_MPCSelfieSingSessionController._engineID
+ _OBJC_IVAR_$_MPCSelfieSingSessionController._holder
+ _OBJC_IVAR_$_MPCSelfieSingSessionController._holderIdentifier
+ _OBJC_IVAR_$_MPCSelfieSingSessionController._lock
+ _OBJC_IVAR_$_MPCSingleTrackAudioProcessor._currentContentItemID
+ _OBJC_IVAR_$__MPCSelfieSingSessionAssertion._controller
+ _OBJC_IVAR_$__MPCSelfieSingSessionAssertion._identifier
+ _OBJC_IVAR_$__MPCSelfieSingSessionAssertion._invalidated
+ _OBJC_IVAR_$__MPCSelfieSingSessionAssertion._lock
+ _OBJC_METACLASS_$_MPCAssetTokenManager
+ _OBJC_METACLASS_$_MPCSelfieSingSessionController
+ _OBJC_METACLASS_$__MPCSelfieSingSessionAssertion
+ _OUTLINED_FUNCTION_498
+ _OUTLINED_FUNCTION_499
+ _OUTLINED_FUNCTION_622
+ _OUTLINED_FUNCTION_623
+ _OUTLINED_FUNCTION_624
+ _OUTLINED_FUNCTION_625
+ _OUTLINED_FUNCTION_626
+ _OUTLINED_FUNCTION_627
+ _OUTLINED_FUNCTION_628
+ _OUTLINED_FUNCTION_629
+ _OUTLINED_FUNCTION_630
+ _OUTLINED_FUNCTION_631
+ _OUTLINED_FUNCTION_632
+ _OUTLINED_FUNCTION_633
+ _OUTLINED_FUNCTION_634
+ _OUTLINED_FUNCTION_635
+ _OUTLINED_FUNCTION_636
+ _OUTLINED_FUNCTION_637
+ _OUTLINED_FUNCTION_638
+ _OUTLINED_FUNCTION_639
+ _OUTLINED_FUNCTION_640
+ _OUTLINED_FUNCTION_641
+ _OUTLINED_FUNCTION_642
+ _OUTLINED_FUNCTION_643
+ _OUTLINED_FUNCTION_644
+ _OUTLINED_FUNCTION_645
+ _OUTLINED_FUNCTION_646
+ _OUTLINED_FUNCTION_647
+ _OUTLINED_FUNCTION_648
+ __DATA_MPCAssetTokenManager
+ __DATA__TtC17MediaPlaybackCore17AssetTokenSession
+ __DATA__TtC17MediaPlaybackCore32InterstitialRestrictionOverrider
+ __IVARS_MPCAssetTokenManager
+ __IVARS__TtC17MediaPlaybackCore17AssetTokenSession
+ __IVARS__TtC17MediaPlaybackCore32InterstitialRestrictionOverrider
+ __METACLASS_DATA_MPCAssetTokenManager
+ __METACLASS_DATA__TtC17MediaPlaybackCore17AssetTokenSession
+ __METACLASS_DATA__TtC17MediaPlaybackCore32InterstitialRestrictionOverrider
+ __MPCFreeAudioBufferList
+ __OBJC_$_CLASS_METHODS_MPCAssetTokenManager(MediaPlaybackCore|MediaPlaybackCore1)
+ __OBJC_$_INSTANCE_METHODS_MPCAssetTokenManager(MediaPlaybackCore|MediaPlaybackCore1)
+ __OBJC_$_INSTANCE_METHODS_MPCSelfieSingSessionController
+ __OBJC_$_INSTANCE_METHODS__MPCSelfieSingSessionAssertion
+ __OBJC_$_INSTANCE_VARIABLES_MPCSelfieSingSessionController
+ __OBJC_$_INSTANCE_VARIABLES__MPCSelfieSingSessionAssertion
+ __OBJC_$_PROP_LIST_MPCSelfieSingSessionAssertion
+ __OBJC_$_PROP_LIST_MPCSelfieSingSessionController
+ __OBJC_$_PROP_LIST__MPCSelfieSingSessionAssertion
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_MPCSelfieSingSessionAssertion
+ __OBJC_$_PROTOCOL_METHOD_TYPES_MPCSelfieSingSessionAssertion
+ __OBJC_$_PROTOCOL_REFS_MPCSelfieSingSessionAssertion
+ __OBJC_CLASS_PROTOCOLS_$_MPCAssetTokenManager(MediaPlaybackCore|MediaPlaybackCore1)
+ __OBJC_CLASS_PROTOCOLS_$__MPCSelfieSingSessionAssertion
+ __OBJC_CLASS_RO_$_MPCSelfieSingSessionController
+ __OBJC_CLASS_RO_$__MPCSelfieSingSessionAssertion
+ __OBJC_LABEL_PROTOCOL_$_MPCSelfieSingSessionAssertion
+ __OBJC_METACLASS_RO_$_MPCSelfieSingSessionController
+ __OBJC_METACLASS_RO_$__MPCSelfieSingSessionAssertion
+ __OBJC_PROTOCOL_$_MPCSelfieSingSessionAssertion
+ ___115-[MPCModelGenericAVItem _prepareLeaseWithShouldRequireLeaseAcquisition:completesWhenRequestSent:completionHandler:]_block_invoke
+ ___115-[MPCModelGenericAVItem _prepareLeaseWithShouldRequireLeaseAcquisition:completesWhenRequestSent:completionHandler:]_block_invoke_2
+ ___40-[MPCPlaybackEngine initWithParameters:]_block_invoke
+ ___42-[MPCSelfieSingSessionController isActive]_block_invoke
+ ___47-[MPCSelfieSingSessionController takeAssertion]_block_invoke
+ ___47-[_MPCSelfieSingSessionAssertion isInvalidated]_block_invoke
+ ___52-[MPCModelGenericAVItem _reloadTimedMetadataRequest]_block_invoke_3
+ ___52-[MPCSelfieSingSessionController _updateActiveState]_block_invoke
+ ___53-[_MPCSelfieSingSessionAssertion _invalidateReplaced]_block_invoke
+ ___54-[_MPCSelfieSingSessionAssertion _invalidateReleased:]_block_invoke
+ ___60-[MPCSelfieSingSessionController _scheduleActiveStateUpdate]_block_invoke
+ ___64-[MPCPlayPerfMetrics addAssetSelectionWithCursor:itemIDPayload:]_block_invoke_2
+ ___65-[MPCPlaybackPerformanceController prewarmFrequentHLSConnections]_block_invoke
+ ___65-[MPCPlaybackPerformanceController prewarmFrequentHLSConnections]_block_invoke_2
+ ___78-[MPCModelGenericAVItem _finishDeferredLeaseAcquisitionWithCompletionHandler:]_block_invoke_3
+ ___78-[MPCModelGenericAVItem _finishDeferredLeaseAcquisitionWithCompletionHandler:]_block_invoke_4
+ ___81-[MPCSelfieSingSessionController _assertionDidInvalidateWithIdentifier:released:]_block_invoke
+ ____MPCAudioTapProcess_block_invoke
+ ____MPCQCBMSessionTypeAccounts_block_invoke
+ ___block_descriptor_32_e31_q24?0"NSNumber"8"NSNumber"16l
+ ___block_descriptor_48_e8_32bs40w_e8_v16?0q8lw40l8s32l8
+ ___block_descriptor_48_e8_32s_e18_B16?0"NSString"8ls32l8
+ ___block_descriptor_49_e8_32s40bs_e64_v24?0"MPCModelGenericAVItemTimedMetadataResponse"8"NSError"16ls40l8s32l8
+ ___block_descriptor_50_e8_32s40bs_e97_v32?0"ICMusicSubscriptionLeaseSession"8"MPSubscriptionStatusPlaybackInformation"16"NSError"24ls32l8s40l8
+ ___block_descriptor_58_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
+ ___block_descriptor_73_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_88_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___swift_closure_destructor.107Tm
+ ___swift_closure_destructor.113Tm
+ ___swift_closure_destructor.227Tm
+ ___swift_closure_destructor.28Tm
+ ___swift_closure_destructor.500Tm
+ ___swift_closure_destructor.609Tm
+ ___swift_closure_destructor.97Tm
+ ___swift_memcpy41_8
+ ___unnamed_11
+ _associated conformance 17MediaPlaybackCore17AssetTokenManagerC18InvalidationReasonOSHAASQ
+ _associated conformance SC31MPCAssistantXSchemeURLErrorCodeLeV10Foundation13CustomNSErrorSCs5Error
+ _associated conformance SC31MPCAssistantXSchemeURLErrorCodeLeV10Foundation21_BridgedStoredNSErrorSC0D0AcDP_8RawValueSYs17FixedWidthInteger
+ _associated conformance SC31MPCAssistantXSchemeURLErrorCodeLeV10Foundation21_BridgedStoredNSErrorSC0D0AcDP_AC06_ErrorD8Protocol
+ _associated conformance SC31MPCAssistantXSchemeURLErrorCodeLeV10Foundation21_BridgedStoredNSErrorSC0D0AcDP_SY
+ _associated conformance SC31MPCAssistantXSchemeURLErrorCodeLeV10Foundation21_BridgedStoredNSErrorSCAC06CustomH0
+ _associated conformance SC31MPCAssistantXSchemeURLErrorCodeLeV10Foundation21_BridgedStoredNSErrorSCAC26_ObjectiveCBridgeableError
+ _associated conformance SC31MPCAssistantXSchemeURLErrorCodeLeV10Foundation21_BridgedStoredNSErrorSCSH
+ _associated conformance SC31MPCAssistantXSchemeURLErrorCodeLeV10Foundation26_ObjectiveCBridgeableErrorSCs0H0
+ _associated conformance SC31MPCAssistantXSchemeURLErrorCodeLeVSHSCSQ
+ _associated conformance So31MPCAssistantXSchemeURLErrorCodeV10Foundation06_ErrorD8ProtocolSC01_F4TypeAcDP_AC21_BridgedStoredNSError
+ _associated conformance So31MPCAssistantXSchemeURLErrorCodeV10Foundation06_ErrorD8ProtocolSCSQ
+ _bzero
+ _get_enum_tag_for_layout_string 17MediaPlaybackCore17PodcastsPlayEvent33_9E2A88F7161E17A7C0D0C9ACE6FC197BLLV14AssetPlacementO
+ _objc_getProperty
+ _objc_setProperty_atomic_copy
+ _symbolic $s17MediaPlaybackCore15AssetTokenClockP
+ _symbolic $s17MediaPlaybackCore20AssetTokenRequestingP
+ _symbolic $s17MediaPlaybackCore21AssetTokenManagerHostP
+ _symbolic $s17MediaPlaybackCore25AssetTokenSessionReporterP
+ _symbolic SDySS_____G 17MediaPlaybackCore17AssetTokenSessionC
+ _symbolic SDy__________G 18PodcastsFoundation17AssetTokenRequestV 17MediaPlaybackCore06CachedD0V
+ _symbolic SSSg2id_SdSg13startPositionAC8durationt
+ _symbolic ScTy___________pGSg 18PodcastsFoundation10AssetTokenV s5ErrorP
+ _symbolic So35AVPlayerInterstitialEventControllerC
+ _symbolic _____ 17MediaPlaybackCore11CachedTokenV
+ _symbolic _____ 17MediaPlaybackCore11SystemClockV
+ _symbolic _____ 17MediaPlaybackCore17AssetTokenManagerC
+ _symbolic _____ 17MediaPlaybackCore17AssetTokenManagerC18InvalidationReasonO
+ _symbolic _____ 17MediaPlaybackCore17AssetTokenSessionC
+ _symbolic _____ 17MediaPlaybackCore17PodcastsPlayEvent33_9E2A88F7161E17A7C0D0C9ACE6FC197BLLV14AssetPlacementO
+ _symbolic _____ 17MediaPlaybackCore32InterstitialRestrictionOverriderC
+ _symbolic _____ 18PodcastsFoundation10AssetTokenV
+ _symbolic _____ 18PodcastsFoundation17AssetTokenRequestV
+ _symbolic _____ 18PodcastsFoundation23AssetTokenRefreshPolicyV
+ _symbolic _____ SC31MPCAssistantXSchemeURLErrorCodeLeV
+ _symbolic _____ So31MPCAssistantXSchemeURLErrorCodeV
+ _symbolic _____Sg 17MediaPlaybackCore32InterstitialRestrictionOverriderC
+ _symbolic _____Sg 18PodcastsFoundation10AssetTokenV
+ _symbolic _____SgXw 17MediaPlaybackCore17AssetTokenManagerC
+ _symbolic _____SgXw 17MediaPlaybackCore17AssetTokenSessionC
+ _symbolic _____SgXw 17MediaPlaybackCore32InterstitialRestrictionOverriderC
+ _symbolic _____SgXwz_Xx 17MediaPlaybackCore17AssetTokenManagerC
+ _symbolic _____SgXwz_Xx 17MediaPlaybackCore17AssetTokenSessionC
+ _symbolic ______p 17MediaPlaybackCore15AssetTokenClockP
+ _symbolic ______p 18PodcastsFoundation18AssetTokenProviderP
+ _symbolic ______pSgXw 17MediaPlaybackCore21AssetTokenManagerHostP
+ _symbolic ______pSgXw 17MediaPlaybackCore25AssetTokenSessionReporterP
+ _type_layout_string 17MediaPlaybackCore17PodcastsPlayEvent33_9E2A88F7161E17A7C0D0C9ACE6FC197BLLV14AssetPlacementO
+ _type_layout_string SC31MPCAssistantXSchemeURLErrorCodeLeV
- -[MPCPlaybackAccountManager guestAccount]
- -[MPCPlaybackAccountManager unknownAccount]
- -[MPCPlaybackPerformanceController lastCDNWarming]
- -[MPCPlaybackPerformanceController loadAVAssetWithURL:]
- -[MPCPlaybackPerformanceController markCDNConnectionWarmed]
- -[MPCPlaybackPerformanceController setLastCDNWarming:]
- -[MPCPlaybackPerformanceController warmCDNConnection]
- GCC_except_table1002
- GCC_except_table1005
- GCC_except_table1192
- GCC_except_table1196
- GCC_except_table1198
- GCC_except_table1366
- GCC_except_table1368
- GCC_except_table1415
- GCC_except_table1426
- GCC_except_table1433
- GCC_except_table1477
- GCC_except_table1489
- GCC_except_table1498
- GCC_except_table1541
- GCC_except_table1714
- GCC_except_table1716
- GCC_except_table1729
- GCC_except_table1734
- GCC_except_table1804
- GCC_except_table1890
- GCC_except_table1891
- GCC_except_table194
- GCC_except_table2002
- GCC_except_table2022
- GCC_except_table2024
- GCC_except_table2052
- GCC_except_table2061
- GCC_except_table2066
- GCC_except_table2068
- GCC_except_table2071
- GCC_except_table2082
- GCC_except_table2092
- GCC_except_table2207
- GCC_except_table2258
- GCC_except_table2262
- GCC_except_table2265
- GCC_except_table2291
- GCC_except_table2315
- GCC_except_table2347
- GCC_except_table2427
- GCC_except_table2614
- GCC_except_table2642
- GCC_except_table2669
- GCC_except_table2814
- GCC_except_table2835
- GCC_except_table2842
- GCC_except_table2843
- GCC_except_table2868
- GCC_except_table2870
- GCC_except_table2875
- GCC_except_table2879
- GCC_except_table2881
- GCC_except_table2883
- GCC_except_table2888
- GCC_except_table2914
- GCC_except_table2923
- GCC_except_table2928
- GCC_except_table2930
- GCC_except_table2934
- GCC_except_table2939
- GCC_except_table2948
- GCC_except_table2971
- GCC_except_table2979
- GCC_except_table3022
- GCC_except_table3108
- GCC_except_table3112
- GCC_except_table3123
- GCC_except_table3124
- GCC_except_table3148
- GCC_except_table3156
- GCC_except_table3197
- GCC_except_table3198
- GCC_except_table3214
- GCC_except_table3271
- GCC_except_table3289
- GCC_except_table3298
- GCC_except_table3340
- GCC_except_table3342
- GCC_except_table3349
- GCC_except_table3360
- GCC_except_table3364
- GCC_except_table3408
- GCC_except_table3453
- GCC_except_table3458
- GCC_except_table355
- GCC_except_table3590
- GCC_except_table3611
- GCC_except_table3618
- GCC_except_table3643
- GCC_except_table3647
- GCC_except_table3657
- GCC_except_table3714
- GCC_except_table3719
- GCC_except_table3723
- GCC_except_table3793
- GCC_except_table3890
- GCC_except_table3894
- GCC_except_table3905
- GCC_except_table3921
- GCC_except_table3927
- GCC_except_table3936
- GCC_except_table403
- GCC_except_table4064
- GCC_except_table4109
- GCC_except_table411
- GCC_except_table4110
- GCC_except_table4111
- GCC_except_table4130
- GCC_except_table4157
- GCC_except_table4162
- GCC_except_table4164
- GCC_except_table4178
- GCC_except_table419
- GCC_except_table4201
- GCC_except_table4212
- GCC_except_table428
- GCC_except_table4301
- GCC_except_table4320
- GCC_except_table4333
- GCC_except_table4344
- GCC_except_table4375
- GCC_except_table4546
- GCC_except_table4547
- GCC_except_table4725
- GCC_except_table4760
- GCC_except_table4762
- GCC_except_table4770
- GCC_except_table4778
- GCC_except_table4793
- GCC_except_table4801
- GCC_except_table4809
- GCC_except_table4819
- GCC_except_table4834
- GCC_except_table4878
- GCC_except_table4892
- GCC_except_table4908
- GCC_except_table4911
- GCC_except_table4917
- GCC_except_table4969
- GCC_except_table5007
- GCC_except_table5095
- GCC_except_table512
- GCC_except_table5196
- GCC_except_table528
- GCC_except_table529
- GCC_except_table5439
- GCC_except_table5440
- GCC_except_table545
- GCC_except_table546
- GCC_except_table5516
- GCC_except_table5608
- GCC_except_table5760
- GCC_except_table5785
- GCC_except_table5902
- GCC_except_table5983
- GCC_except_table5991
- GCC_except_table5992
- GCC_except_table6056
- GCC_except_table6081
- GCC_except_table6116
- GCC_except_table6122
- GCC_except_table6208
- GCC_except_table6425
- GCC_except_table6442
- GCC_except_table6490
- GCC_except_table6503
- GCC_except_table7019
- GCC_except_table7353
- GCC_except_table7368
- GCC_except_table7462
- GCC_except_table7471
- GCC_except_table7560
- GCC_except_table7567
- GCC_except_table7585
- GCC_except_table7636
- GCC_except_table7637
- GCC_except_table7640
- GCC_except_table7645
- GCC_except_table7661
- GCC_except_table797
- GCC_except_table853
- GCC_except_table929
- GCC_except_table960
- GCC_except_table963
- GCC_except_table965
- GCC_except_table970
- GCC_except_table972
- GCC_except_table985
- GCC_except_table989
- GCC_except_table995
- GCC_except_table999
- _OBJC_IVAR_$_MPCPlaybackAccountManager._guestAccount
- _OBJC_IVAR_$_MPCPlaybackAccountManager._unknownAccount
- _OBJC_IVAR_$_MPCPlaybackPerformanceController._lastCDNWarming
- _OUTLINED_FUNCTION_514
- _OUTLINED_FUNCTION_515
- ___55-[MPCPlaybackPerformanceController loadAVAssetWithURL:]_block_invoke
- ___90-[MPCModelGenericAVItem _prepareLeaseWithShouldRequireLeaseAcquisition:completionHandler:]_block_invoke
- ___90-[MPCModelGenericAVItem _prepareLeaseWithShouldRequireLeaseAcquisition:completionHandler:]_block_invoke_2
- ___block_descriptor_48_e8_32s40bs_e64_v24?0"MPCModelGenericAVItemTimedMetadataResponse"8"NSError"16ls40l8s32l8
- ___block_descriptor_49_e8_32s40bs_e97_v32?0"ICMusicSubscriptionLeaseSession"8"MPSubscriptionStatusPlaybackInformation"16"NSError"24ls32l8s40l8
- ___block_descriptor_57_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
- ___block_descriptor_89_e8_32s40s48s56s64bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8
- ___swift_closure_destructor.106Tm
- ___swift_closure_destructor.112Tm
- ___swift_closure_destructor.225Tm
- ___swift_closure_destructor.22Tm
- ___swift_closure_destructor.498Tm
- ___swift_closure_destructor.607Tm
- ___swift_closure_destructor.96Tm
- ___unnamed_10
- _symbolic So14MPMediaLibraryCIego_
- _symbolic ySSc
- _type_layout_string SC7AVErrorLeV
CStrings:
+ "<%@: %p id=%@ invalidated=%d>"
+ "Acquiring token, contentItemID=%{public}s"
+ "Active account changed, dropping %ld cached token(s)"
+ "Already paused, ignoring"
+ "Asset Token Refresh"
+ "Asset needs no FairPlay key session, using url: %{private}s"
+ "Asset token refresh"
+ "AssetConnectionPrewarming"
+ "AssetTokenRefresh"
+ "Atmos: %@"
+ "HTTP %ld on CAT-protected stream for episode=%{private,mask.hash}s. Clearing CAT state to retry with a fresh token."
+ "Invalidating manager, %ld session(s)"
+ "Invalidating session, hadTimer=%{bool,public}d hadToken=%{bool,public}d contentItemID=%{public}s"
+ "Invalidating session, reason=%{public}s contentItemID=%{public}s"
+ "Joining pending fetch, contentItemID=%{public}s"
+ "MPCAssetTokenManager"
+ "MPCPlaybackPerformanceHLSHostCounts"
+ "MPCPlaybackPerformanceHLSPrewarmOptions"
+ "MPCPlaybackPerformanceHLSTotalPlays"
+ "MediaPlaybackCore.AssetTokenManager"
+ "Mint failed offline for downloaded item=%{private,mask.hash}s error=%{public}s; falling back to the download."
+ "No AssetTokenManager set on item=%{private,mask.hash}s; cannot acquire token"
+ "Object is a video"
+ "Offline; playing the download for item=%{private,mask.hash}s"
+ "Pausing"
+ "Pausing session, cancelling timer, contentItemID=%{public}s"
+ "PodcastsAssetToken"
+ "Position jumped, contentItemID=%{public}s"
+ "Pre-fetch cancelled, contentItemID=%{public}s"
+ "Pre-fetch failed, contentItemID=%{public}s error=%{public}s"
+ "Pre-fetching token, contentItemID=%{public}s"
+ "Prefetch failed, contentItemID=%{public}s error=%{public}s"
+ "Prefetching token for next item, contentItemID=%{public}s"
+ "Rate changed, rate=%{public}f contentItemID=%{public}s"
+ "Refresh already in flight, coalescing, contentItemID=%{public}s"
+ "Refresh skipped, host gone, contentItemID=%{public}s"
+ "Refresh skipped, item mismatch: current=%{public}s session=%{public}s"
+ "Refresh skipped, no cached token, contentItemID=%{public}s"
+ "Refreshing on resume, contentItemID=%{public}s"
+ "Refreshing on seek, contentItemID=%{public}s"
+ "Resume ignored, no cached token, contentItemID=%{public}s"
+ "Resume ignored, no session, contentItemID=%{public}s"
+ "Resume ignored, not paused, contentItemID=%{public}s"
+ "Returning cached token, contentItemID=%{public}s"
+ "Scheduling refresh in %lds, contentItemID=%{public}s"
+ "Scheduling refresh timer on resume, contentItemID=%{public}s"
+ "Skipping prewarm; deferring asset load until activation."
+ "Skipping refresh, token outlives playback, contentItemID=%{public}s"
+ "Skipping teardown invalidate, item still current, contentItemID=%{public}s"
+ "Surround: %@"
+ "TokenMint"
+ "[%{public}@]-[LeaseRatePreparation] - %{public}@: Completing without waiting for lease acquisition response [online keys already available]"
+ "[%{public}@]-[LeaseRatePreparation] - %{public}@: Not waiting for key renewals [downloaded asset]"
+ "[%{public}@]-[SelfieSing] - %{public}@ - normalizedGain changed from %f to %f. Update reason=%{public}@, track=%{public}@"
+ "[AC] Failed to download %{public}s to asset cache: %{public}s"
+ "[AC] Not downloading %{public}s to asset cache [asset cache unavailable]"
+ "[AC] Not downloading %{public}s to asset cache [cache item is not downloadable]"
+ "[AC] Not downloading %{public}s to asset cache [item already has a download task]"
+ "[AC] Not downloading %{public}s to asset cache [item was released]"
+ "[AC] Not downloading %{public}s to asset cache [no cache item]"
+ "[AP] - %{public}@ - Applying restriction deferred during the Selfie Sing session"
+ "[AP] - %{public}@ - Deferring restriction until the Selfie Sing session ends [%{public}@]"
+ "[AP] - %{public}@ - Not arming the pause timeout [Selfie Sing session active]"
+ "[ENG:%{public}@] SelfieSingSession | invalidating assertion [] id=%{public}@"
+ "[ENG:%{public}@] SelfieSingSession | invalidating assertion [released without invalidate] id=%{public}@"
+ "[ENG:%{public}@] SelfieSingSession | session began []"
+ "[ENG:%{public}@] SelfieSingSession | session ended []"
+ "[ENG:%{public}@] SelfieSingSession | taking assertion [] id=%{public}@"
+ "[ENG:%{public}@] SelfieSingSession | taking assertion [already held] heldID=%{public}@"
+ "[LeaseRatePreparation] - %{public}@: Stopped waiting for key renewals [timeout] reason=%ld"
+ "[PL:%{public}s] PLAYER CONTROLLER: An interstitial event could not be carried over, so the provider's schedule is left in place rather than unscheduling an ad break"
+ "[PL:%{public}s] PLAYER CONTROLLER: Dropped navigation restrictions from %{public}ld of %{public}ld interstitial events"
+ "[PL:%{public}s] PLAYER CONTROLLER: Dropping the held itemDidBecomeCurrent of the incoming item the queue already considers current - item:%{public}s"
+ "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - Lifted forwardBufferDuration cap on current item: %{public}@ [item became current while capped]"
+ "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - Saving playback resume time: %{public}f [%{public}s]"
+ "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - Seek to time completed [%{public}s] - target time:%{public}f - identifier: %{public}s"
+ "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - pausesAtItemEnd:%{bool,public}d - current item: %{public}s"
+ "[PL:%{public}s] STACK PROCESSING: Reloading current item [%{public}s] - Asset loading is suspended %{public}s, nothing to reload"
+ "[PL:%{public}s] STACK PROCESSING: Reloading current item [%{public}s] - Lifting asset load prevention %{public}s"
+ "[PL:%{public}s] STATE MACHINE: Applying target start time %{public}fs parked while changing queue - identifier:%{public}s in state: %{public}s"
+ "[PL:%{public}s] STATE MACHINE: Discarding target start time %{public}fs superseded by jump to %{public}fs - identifier:%{public}s"
+ "[Prewarm] Failed to prewarm HLS connection to %{public}@: %{public}@"
+ "[Prewarm] Prewarmed HLS connection to %{public}@"
+ "[Prewarm] Prewarming HLS connection to %{public}@"
+ "[SelfieSing] - %{public}@ - normalizedGain set to %.1f: AudioFormatGetProperty(ComputeLoudnessScalar) failed: %d. Update reason=%{public}@, track=%{public}@"
+ "[SelfieSing] - %{public}@ - normalizedGain set to %.1f: effectiveLoudnessInfo is nil. Update reason=%{public}@"
+ "[SelfieSing] - %{public}@ - queueItem.timebase is nil at configuration time for item: %{public}@"
+ "[SelfieSing] - audio tap callback skipped: contentItemID changed from %{public}@ to %{public}@"
+ "[SelfieSing] - audio tap callback skipped: currentItem is nil"
+ "[SelfieSing] - audio tap callback skipped: failed to copy audio buffer list"
+ "[XSQ:%{sonic:fourCC}u] fitContent(...) | pre-check []\nplaybackAccountID=%{public}s\ncanPlaySubscriptionContent=%{bool}d \ncanBorrowAndPlaySubscriptionContent=%{bool}d \nborrowableCatalogPlaybackAccountID=%{public}s\ncanRemoteSetQueue=%{bool}d \nintentDestination=%{public}s"
+ "[XSQ:%{sonic:fourCC}u] fitContent(...) | restored content [purchases not in library, borrowing subscription] \nborrowableCatalogPlaybackAccountID=%{public}s\ncontent=%{public}s\nitems=%{public}s"
+ "asset-token-acquired"
+ "asset-token-duration-seconds"
+ "asset-token-error"
+ "asset-token-expiration"
+ "asset-token-refresh-attempt"
+ "asset-token-source"
+ "asset-token-ttl-seconds"
+ "a\xf0\xa1"
+ "forwarded to incoming item "
+ "https"
+ "interstitial-duration"
+ "itemIsReadyToPlay"
+ "minted"
+ "non-subscriber-default"
+ "paused at item end"
+ "playbackDidStart"
+ "playbackStartTimeOverride set on queue item "
+ "q24@?0@\"NSNumber\"8@\"NSNumber\"16"
+ "requires-asset-token"
+ "resume-refresh"
+ "scheduled-refresh"
+ "seek-refresh"
+ "selfie-sing-session-begin"
+ "selfie-sing-session-end"
+ "selfie_sing"
+ "tokenMintWaitTime"
+ "tracksDidChange"
+ "|%{public}@ %{public}@ %2i %{public}@  │ requiresAssetToken: %{BOOL}u"
+ "|%{public}@ %{public}@ %2i %{public}@  ╰ duration: %0.2f"
+ "|%{public}@ %{public}@ %2i %{public}@  ╰ ttl: %.0fs; expires: %{public}@"
+ "|%{public}@ %{public}@ %2i %{public}@ ╲╭ source: %{public}@; attempt: %ld"
+ "\xf0\xf0\xf0\xe1"
- "Asset is STDQ, no fairplay needed, using url: %{private}s"
- "Completed warming asset CDN connection with asset: %{public}@"
- "DownloadToAssetCache"
- "MUSIC_PLAYBACK_PERFORMANCE_WARMING_CDN"
- "Object is a video without traits"
- "Unexpected item type for loaded enhanced audio"
- "Warming asset CDN connection with URL: %@"
- "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - Saving playback resume time: %{public}f [playbackStartTimeOverride set on queue item]"
- "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - Seek to time completed [playbackStartTimeOverride set on queue item] - target time:%{public}f - queue item:%{public}s - identifier: %{public}s"
- "[XSQ:%{sonic:fourCC}u] fitContent(...) | pre-check [] \ncanPlaySubscriptionContent=%{bool}d \ncanRemoteSetQueue=%{bool}d \nintentDestination=%{public}s"
- "assetURL1"
- "assetURL2"
- "warmingInterval"
- "\xf0\xf0\xf0\xa1"
```
