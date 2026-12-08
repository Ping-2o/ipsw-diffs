## MediaPlaybackCore

> `/System/Library/PrivateFrameworks/MediaPlaybackCore.framework/MediaPlaybackCore`

```diff

-26110.26.31.301.0
-  __TEXT.__text: 0x4a197c
-  __TEXT.__objc_methlist: 0x17e10
+26300.26.46.101.0
+  __TEXT.__text: 0x4cc100
+  __TEXT.__objc_methlist: 0x182b0
   __TEXT.__dlopen_cstrs: 0x114
-  __TEXT.__const: 0x10870
-  __TEXT.__oslogstring: 0x4c598
-  __TEXT.__cstring: 0x25ad1
-  __TEXT.__swift5_typeref: 0x547a
-  __TEXT.__swift5_capture: 0xaee4
-  __TEXT.__constg_swiftt: 0x7b40
-  __TEXT.__swift5_reflstr: 0x5a02
-  __TEXT.__swift5_fieldmd: 0x569c
-  __TEXT.__swift5_builtin: 0x6f4
-  __TEXT.__swift5_mpenum: 0xf0
-  __TEXT.__swift5_assocty: 0xbc0
-  __TEXT.__swift5_proto: 0x92c
-  __TEXT.__swift5_types: 0x564
-  __TEXT.__swift_as_entry: 0x4a4
-  __TEXT.__swift_as_ret: 0x5bc
-  __TEXT.__swift_as_cont: 0xe14
-  __TEXT.__swift5_protos: 0xd8
+  __TEXT.__const: 0x11200
+  __TEXT.__oslogstring: 0x4ebe2
+  __TEXT.__cstring: 0x263d5
+  __TEXT.__swift5_typeref: 0x5702
+  __TEXT.__swift5_capture: 0xb330
+  __TEXT.__constg_swiftt: 0x7eec
+  __TEXT.__swift5_reflstr: 0x5d62
+  __TEXT.__swift5_fieldmd: 0x59e8
+  __TEXT.__swift5_builtin: 0x708
+  __TEXT.__swift5_mpenum: 0x130
+  __TEXT.__swift5_assocty: 0xc08
+  __TEXT.__swift5_proto: 0x970
+  __TEXT.__swift5_types: 0x58c
+  __TEXT.__swift_as_entry: 0x4f8
+  __TEXT.__swift_as_ret: 0x620
+  __TEXT.__swift_as_cont: 0xf10
+  __TEXT.__swift5_protos: 0xe8
   __TEXT.__swift5_types2: 0x4
-  __TEXT.__gcc_except_tab: 0x5988
+  __TEXT.__gcc_except_tab: 0x5b28
   __TEXT.__ustring: 0x4dc
-  __TEXT.__unwind_info: 0xdd78
-  __TEXT.__eh_frame: 0x10284
+  __TEXT.__unwind_info: 0xe0f8
+  __TEXT.__eh_frame: 0x11480
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x9380
-  __DATA_CONST.__objc_classlist: 0xd30
+  __DATA_CONST.__const: 0x9600
+  __DATA_CONST.__objc_classlist: 0xd58
   __DATA_CONST.__objc_catlist: 0x298
-  __DATA_CONST.__objc_protolist: 0x7f0
+  __DATA_CONST.__objc_protolist: 0x7f8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xcb40
+  __DATA_CONST.__objc_selrefs: 0xcd90
   __DATA_CONST.__objc_protorefs: 0x3a0
-  __DATA_CONST.__objc_superrefs: 0x6d0
-  __DATA_CONST.__objc_arraydata: 0x290
-  __DATA_CONST.__got: 0x3458
-  __AUTH_CONST.__const: 0x23858
-  __AUTH_CONST.__cfstring: 0x1ea00
-  __AUTH_CONST.__objc_const: 0x34770
-  __AUTH_CONST.__objc_intobj: 0x888
-  __AUTH_CONST.__objc_arrayobj: 0x288
+  __DATA_CONST.__objc_superrefs: 0x6e8
+  __DATA_CONST.__objc_arraydata: 0x280
+  __DATA_CONST.__got: 0x3530
+  __AUTH_CONST.__const: 0x245f0
+  __AUTH_CONST.__cfstring: 0x1f0a0
+  __AUTH_CONST.__objc_const: 0x35640
+  __AUTH_CONST.__objc_intobj: 0x8b8
+  __AUTH_CONST.__objc_arrayobj: 0x258
   __AUTH_CONST.__objc_dictobj: 0xc8
-  __AUTH_CONST.__objc_doubleobj: 0x70
-  __AUTH_CONST.__auth_got: 0x3448
-  __AUTH.__objc_data: 0x5a40
-  __AUTH.__data: 0x40b0
-  __DATA.__objc_ivar: 0x1ac4
-  __DATA.__data: 0x72b0
-  __DATA.__bss: 0xf438
-  __DATA.__common: 0x240
-  __DATA_DIRTY.__objc_data: 0x3590
-  __DATA_DIRTY.__data: 0x4548
+  __AUTH_CONST.__objc_doubleobj: 0x60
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
-  Functions: 24465
-  Symbols:   18657
-  CStrings:  8247
+  Functions: 25329
+  Symbols:   18946
+  CStrings:  8409
 
Symbols:
+ +[MPCAssistantRemoteControlDestination companionLocalFallbackPolicy]
+ +[MPCPlaybackPerformanceController supportsAssetConnectionPrewarming]
+ +[_MPCVideoViewControllerMediaFoundationImplementation keyPathsForValuesAffectingCustomControlItems]
+ -[AVURLAsset(MPCHLSSessionData) mpc_HLSAudioAssetMetadataDictionaryWithTimeout:completionHandler:]
+ -[AVURLAsset(MPCHLSSessionData) mpc_HLSAudioAssetMetadataDictionaryWithTimeout:error:]
+ -[AVURLAsset(MPCHLSSessionData) mpc_HLSMetadataItemInMetadata:]
+ -[AVURLAsset(MPCHLSSessionData) mpc_HLSSessionMetadataItemWithTimeout:completionHandler:]
+ -[MPCAssistantPlaybackQueue privateListeningOverride]
+ -[MPCAssistantPlaybackQueue setPrivateListeningOverride:]
+ -[MPCAudioAssetTypeSelector descriptionForExpectedAlbumAvailableDateTime:]
+ -[MPCAudioAssetTypeSelector preferredAudioAssetTypeForSongWithTrait:isStartItem:applyJitterTreatment:expectedAlbumAvailableDateTime:]
+ -[MPCAudioAssetTypeSelector stereoAssetTypeWithIsStartItem:applyJitterTreatment:explanation:]
+ -[MPCFuture _removeInvalidHandler:]
+ -[MPCFuture invalidHandlers]
+ -[MPCFutureInvalidationToken dealloc]
+ -[MPCFutureInvalidationToken handler]
+ -[MPCFutureInvalidationToken setHandler:]
+ -[MPCModelGenericAVItem _albumForPreReleaseTreatment]
+ -[MPCModelGenericAVItem _applyTimedMetadataResponse:metadataChangeTime:]
+ -[MPCModelGenericAVItem _computeNormalizedGainFromPlayerItem:reason:]
+ -[MPCModelGenericAVItem _hasPendingDeferredLeaseAcquisition]
+ -[MPCModelGenericAVItem _prepareLeaseWithShouldRequireLeaseAcquisition:completesWhenRequestSent:completionHandler:]
+ -[MPCModelGenericAVItem _setHasPendingDeferredLeaseAcquisition:]
+ -[MPCModelGenericAVItem cachedTimebase]
+ -[MPCModelGenericAVItem expectedAlbumAvailableDateTime]
+ -[MPCModelGenericAVItem leaseAcquisitionJitterTime]
+ -[MPCModelGenericAVItem normalizedGain]
+ -[MPCModelGenericAVItem setCachedTimebase:]
+ -[MPCModelGenericAVItem setNormalizedGain:]
+ -[MPCModelGenericAVItem shouldApplyJitterTreatment]
+ -[MPCModelGenericAVItem(KeyDeliveryDeferral) _sharedKeySegmentDurationFromHLSSessionDataOfAsset:completionHandler:]
+ -[MPCModelGenericAVItem(KeyDeliveryDeferral) keyDeliveryJitterTimeWithCompletionHandler:]
+ -[MPCModelGenericAVItem(KeyDeliveryDeferral) sharedKeySegmentDurationWithCompletionHandler:]
+ -[MPCModelGenericAVItemTimedMetadataRequest lastFinalResponse]
+ -[MPCModelGenericAVItemTimedMetadataRequest setLastFinalResponse:]
+ -[MPCModelStorePlaybackItemsRequest setVersionHashesByStoreID:]
+ -[MPCModelStorePlaybackItemsRequest versionHashesByStoreID]
+ -[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:serverObjectDatabase:libraryObjectDatabase:performanceMetrics:]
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
+ -[MPCPlaybackErrorController playbackDidSucceedForItem:]
+ -[MPCPlaybackPerformanceController prewarmFrequentHLSConnections]
+ -[MPCPlaybackPerformanceController recordHLSAssetURL:options:]
+ -[MPCPlayerItemConfigurator _audioFormatsDictionaryWithHLSAudioAssetMetadataDictionary:]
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
+ -[_MPCControllerPropertyProxy .cxx_destruct]
+ -[_MPCControllerPropertyProxy customControlItems]
+ -[_MPCControllerPropertyProxy setCustomControlItems:]
+ -[_MPCModelStorePlaybackItemsRequestAccumulator_Legacy initWithRequest:serverObjectDatabase:account:]
+ -[_MPCModelStorePlaybackItemsRequestAccumulator_Modern initWithRequest:serverObjectDatabase:account:]
+ -[_MPCPlaybackEnginePlayer _logTimeJumpForItem:fromTime:fromPrimaryTime:toTime:toPrimaryTime:userInitiated:timeStamp:]
+ -[_MPCPlaybackEnginePlayer _playbackDidStopForItem:source:reason:time:primaryTime:timeStamp:]
+ -[_MPCPlaybackEnginePlayer engineDidBeginSelfieSingSession:]
+ -[_MPCPlaybackEnginePlayer engineDidEndSelfieSingSession:]
+ -[_MPCPlaybackEnginePlayer userSeekCompletedForItem:fromTime:fromPrimaryTime:toTime:toPrimaryTime:timeStamp:]
+ -[_MPCSelfieSingSessionAssertion .cxx_destruct]
+ -[_MPCSelfieSingSessionAssertion _invalidateReleased:]
+ -[_MPCSelfieSingSessionAssertion _invalidateReplaced]
+ -[_MPCSelfieSingSessionAssertion dealloc]
+ -[_MPCSelfieSingSessionAssertion description]
+ -[_MPCSelfieSingSessionAssertion identifier]
+ -[_MPCSelfieSingSessionAssertion initWithController:]
+ -[_MPCSelfieSingSessionAssertion invalidate]
+ -[_MPCSelfieSingSessionAssertion isInvalidated]
+ -[_MPCVideoViewControllerMediaFoundationImplementation customControlItems]
+ -[_MPCVideoViewControllerMediaFoundationImplementation setCustomControlItems:]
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
+ GCC_except_table1440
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
+ GCC_except_table2885
+ GCC_except_table2887
+ GCC_except_table2892
+ GCC_except_table2896
+ GCC_except_table2898
+ GCC_except_table2900
+ GCC_except_table2902
+ GCC_except_table2905
+ GCC_except_table2940
+ GCC_except_table2945
+ GCC_except_table2947
+ GCC_except_table2951
+ GCC_except_table2956
+ GCC_except_table2957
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
+ GCC_except_table357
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
+ GCC_except_table4139
+ GCC_except_table4158
+ GCC_except_table4167
+ GCC_except_table4186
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
+ GCC_except_table6119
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
+ GCC_except_table993
+ _AVPlayerInterstitialEventMonitorCurrentEventDidChangeNotification
+ _AVPlayerInterstitialEventMonitorEventsDidChangeNotification
+ _AudioFormatGetProperty
+ _CGRectGetHeight
+ _CGRectGetWidth
+ _ICUserProfileStoreDefaultMediaUserDidChangeNotification
+ _MPCHLSAudioAssetMetadataDictionaryKey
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
+ _MPCPlaybackEngineEventPayloadKeyInterstitialPrimaryPosition
+ _MPCPlaybackEngineEventPayloadKeyItemPrimaryEndPosition
+ _MPCPlaybackEngineEventPayloadKeyItemPrimaryStartPosition
+ _MPCPlaybackEngineEventPayloadKeyVideoRenderingModeDidChangePosition
+ _MPCPlaybackEngineEventPayloadKeyVideoRenderingModeDidChangePrimaryPosition
+ _MPCPlaybackEngineEventTypeAssetTokenAcquired
+ _MPCPlaybackEngineEventTypeSelfieSingSessionBegin
+ _MPCPlaybackEngineEventTypeSelfieSingSessionEnd
+ _MPHomeMonitorCurrentHomeDidChangeNotification
+ _MPHomeMonitorHomeUsersDidChangeNotification
+ _MPModelPropertyAlbumExpectedReleaseDateComponents
+ _MPModelPropertySongVisualTraits
+ _MPNowPlayingContentItemUserInfoKeyPodcastEpisodeRequiresAssetToken
+ _NSURLFileSizeKey
+ _NSURLIsRegularFileKey
+ _OBJC_CLASS_$_AVPlayerInterstitialEventController
+ _OBJC_CLASS_$_MPCAssetTokenManager
+ _OBJC_CLASS_$_MPCSelfieSingSessionController
+ _OBJC_CLASS_$_NSPointerArray
+ _OBJC_CLASS_$_UIScreen
+ _OBJC_CLASS_$__MPCSelfieSingSessionAssertion
+ _OBJC_IVAR_$_MPCAssistantPlaybackQueue._privateListeningOverride
+ _OBJC_IVAR_$_MPCFuture._invalidHandlers
+ _OBJC_IVAR_$_MPCFutureInvalidationToken._handler
+ _OBJC_IVAR_$_MPCModelGenericAVItem._cachedTimebase
+ _OBJC_IVAR_$_MPCModelGenericAVItem._lastFinalTimedMetadataResponse
+ _OBJC_IVAR_$_MPCModelGenericAVItem._normalizedGain
+ _OBJC_IVAR_$_MPCModelGenericAVItem._timedMetadataStationFallbackGeneration
+ _OBJC_IVAR_$_MPCModelGenericAVItemTimedMetadataRequest._lastFinalResponse
+ _OBJC_IVAR_$_MPCModelRadioQueueFeeder._stationArtworkCacheRequestInFlight
+ _OBJC_IVAR_$_MPCModelStorePlaybackItemsRequest._versionHashesByStoreID
+ _OBJC_IVAR_$_MPCPlaybackAccountManager._accountsUpdateQueue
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
+ _OBJC_IVAR_$__MPCControllerPropertyProxy._customControlItems
+ _OBJC_IVAR_$__MPCMediaRemotePublisher._hostingSharedSessionIDInitialized
+ _OBJC_IVAR_$__MPCModelStorePlaybackItemsRequestAccumulator_Legacy._hasHandledStoreResponse
+ _OBJC_IVAR_$__MPCSelfieSingSessionAssertion._controller
+ _OBJC_IVAR_$__MPCSelfieSingSessionAssertion._identifier
+ _OBJC_IVAR_$__MPCSelfieSingSessionAssertion._invalidated
+ _OBJC_IVAR_$__MPCSelfieSingSessionAssertion._lock
+ _OBJC_METACLASS_$_MPCAssetTokenManager
+ _OBJC_METACLASS_$_MPCSelfieSingSessionController
+ _OBJC_METACLASS_$__MPCSelfieSingSessionAssertion
+ _OUTLINED_FUNCTION_500
+ _OUTLINED_FUNCTION_501
+ _OUTLINED_FUNCTION_621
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
+ ___101-[_MPCModelStorePlaybackItemsRequestAccumulator_Legacy initWithRequest:serverObjectDatabase:account:]_block_invoke
+ ___101-[_MPCModelStorePlaybackItemsRequestAccumulator_Legacy initWithRequest:serverObjectDatabase:account:]_block_invoke_2
+ ___101-[_MPCModelStorePlaybackItemsRequestAccumulator_Legacy initWithRequest:serverObjectDatabase:account:]_block_invoke_3
+ ___101-[_MPCModelStorePlaybackItemsRequestAccumulator_Modern _locked_progressiveSectionWithoutVersionHash:]_block_invoke
+ ___101-[_MPCModelStorePlaybackItemsRequestAccumulator_Modern initWithRequest:serverObjectDatabase:account:]_block_invoke
+ ___101-[_MPCModelStorePlaybackItemsRequestAccumulator_Modern initWithRequest:serverObjectDatabase:account:]_block_invoke_2
+ ___101-[_MPCModelStorePlaybackItemsRequestAccumulator_Modern initWithRequest:serverObjectDatabase:account:]_block_invoke_3
+ ___115-[MPCModelGenericAVItem _prepareLeaseWithShouldRequireLeaseAcquisition:completesWhenRequestSent:completionHandler:]_block_invoke
+ ___115-[MPCModelGenericAVItem _prepareLeaseWithShouldRequireLeaseAcquisition:completesWhenRequestSent:completionHandler:]_block_invoke_2
+ ___115-[MPCModelGenericAVItem(KeyDeliveryDeferral) _sharedKeySegmentDurationFromHLSSessionDataOfAsset:completionHandler:]_block_invoke
+ ___119-[MPCAssistantRemoteControlDestination resolveWithRouteIdentifiers:allowedPlaybackTargets:audioRoutingInfo:completion:]_block_invoke_2
+ ___140-[MPCModelGenericAVItem(KeyDeliveryDeferral) shouldPerformKeyDeliveryRequestForKey:isPrefetchKey:isPersistable:isRenewal:completionHandler:]_block_invoke_4
+ ___175-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:serverObjectDatabase:libraryObjectDatabase:performanceMetrics:]_block_invoke
+ ___175-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:serverObjectDatabase:libraryObjectDatabase:performanceMetrics:]_block_invoke_2
+ ___175-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:serverObjectDatabase:libraryObjectDatabase:performanceMetrics:]_block_invoke_3
+ ___175-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:serverObjectDatabase:libraryObjectDatabase:performanceMetrics:]_block_invoke_4
+ ___175-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:serverObjectDatabase:libraryObjectDatabase:performanceMetrics:]_block_invoke_5
+ ___175-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:serverObjectDatabase:libraryObjectDatabase:performanceMetrics:]_block_invoke_6
+ ___35-[MPCFuture _removeInvalidHandler:]_block_invoke
+ ___36+[MPCPlaybackEngine preheatPlayback]_block_invoke_2
+ ___40-[MPCPlaybackEngine initWithParameters:]_block_invoke
+ ___42-[MPCSelfieSingSessionController isActive]_block_invoke
+ ___47-[MPCSelfieSingSessionController takeAssertion]_block_invoke
+ ___47-[_MPCSelfieSingSessionAssertion isInvalidated]_block_invoke
+ ___52-[MPCModelGenericAVItem _reloadTimedMetadataRequest]_block_invoke_3
+ ___52-[MPCSelfieSingSessionController _updateActiveState]_block_invoke
+ ___53-[_MPCSelfieSingSessionAssertion _invalidateReplaced]_block_invoke
+ ___54-[_MPCSelfieSingSessionAssertion _invalidateReleased:]_block_invoke
+ ___57-[MPCPlaybackAccountManager performAfterLoadingAccounts:]_block_invoke
+ ___58-[MPCModelGenericAVItem prepareForRate:completionHandler:]_block_invoke_4
+ ___58-[MPCModelGenericAVItem prepareForRate:completionHandler:]_block_invoke_5
+ ___60-[MPCSelfieSingSessionController _scheduleActiveStateUpdate]_block_invoke
+ ___64-[MPCPlayPerfMetrics addAssetSelectionWithCursor:itemIDPayload:]_block_invoke_2
+ ___65-[MPCPlaybackPerformanceController prewarmFrequentHLSConnections]_block_invoke
+ ___65-[MPCPlaybackPerformanceController prewarmFrequentHLSConnections]_block_invoke_2
+ ___78-[MPCModelGenericAVItem _finishDeferredLeaseAcquisitionWithCompletionHandler:]_block_invoke_3
+ ___78-[MPCModelGenericAVItem _finishDeferredLeaseAcquisitionWithCompletionHandler:]_block_invoke_4
+ ___81-[MPCSelfieSingSessionController _assertionDidInvalidateWithIdentifier:released:]_block_invoke
+ ___86-[AVURLAsset(MPCHLSSessionData) mpc_HLSAudioAssetMetadataDictionaryWithTimeout:error:]_block_invoke
+ ___88-[MPCPlayerItemConfigurator _audioFormatsDictionaryWithHLSAudioAssetMetadataDictionary:]_block_invoke
+ ___89-[AVURLAsset(MPCHLSSessionData) mpc_HLSSessionMetadataItemWithTimeout:completionHandler:]_block_invoke
+ ___89-[MPCModelGenericAVItem(KeyDeliveryDeferral) keyDeliveryJitterTimeWithCompletionHandler:]_block_invoke
+ ___98-[AVURLAsset(MPCHLSSessionData) mpc_HLSAudioAssetMetadataDictionaryWithTimeout:completionHandler:]_block_invoke
+ ____MPCAudioTapProcess_block_invoke
+ ____MPCQCBMSessionTypeAccounts_block_invoke
+ ___block_descriptor_32_e31_q24?0"NSNumber"8"NSNumber"16l
+ ___block_descriptor_48_e8_32bs40w_e8_v16?0q8lw40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e36_v24?0"AVMetadataItem"8"NSError"16ls40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e8_v16?0d8ls40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e8_v16?0q8ls32l8s40l8
+ ___block_descriptor_48_e8_32s40bs_e9_v16?0^v8ls32l8s40l8
+ ___block_descriptor_48_e8_32s_e18_B16?0"NSString"8ls32l8
+ ___block_descriptor_49_e8_32s40bs_e64_v24?0"MPCModelGenericAVItemTimedMetadataResponse"8"NSError"16ls40l8s32l8
+ ___block_descriptor_49_e8_32s40s_e18_16?0"NSString"8ls32l8s40l8
+ ___block_descriptor_50_e8_32s40bs_e97_v32?0"ICMusicSubscriptionLeaseSession"8"MPSubscriptionStatusPlaybackInformation"16"NSError"24ls32l8s40l8
+ ___block_descriptor_56_e8_32s40r48r_e34_v24?0"NSDictionary"8"NSError"16lr40l8r48l8s32l8
+ ___block_descriptor_56_e8_32s40s48bs_e29_v24?0"NSArray"8"NSError"16ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48bs_e5_v8?0ls48l8s32l8s40l8
+ ___block_descriptor_58_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
+ ___block_descriptor_61_e8_32s40s48s_e49_v16?0"MPIdentifierSet<MPMutableIdentifierSet>"8ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48r56r_e5_v8?0ls32l8s40l8r48l8r56l8
+ ___block_descriptor_73_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_88_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___swift_closure_destructor.107Tm
+ ___swift_closure_destructor.113Tm
+ ___swift_closure_destructor.227Tm
+ ___swift_closure_destructor.28Tm
+ ___swift_closure_destructor.500Tm
+ ___swift_closure_destructor.609Tm
+ ___swift_closure_destructor.70Tm
+ ___swift_closure_destructor.97Tm
+ ___swift_memcpy41_8
+ ___unnamed_11
+ _arc4random
+ _associated conformance 17MediaPlaybackCore17AssetTokenManagerC18InvalidationReasonOSHAASQ
+ _associated conformance 17MediaPlaybackCore23AudioSignatureProcessorV10SliceRange33_70D6E225C33896E6E4196C32A146759DLLVSHAASQ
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
+ _symbolic Sb7success_______pSg4itemSdSg9startTimeAE012primaryStartD0Sd03endD0AE0e3EndD0SS10identifierSb7passive_____9timeStampt 17MediaPlaybackCore10PlayerItemP AA9EventTimeC
+ _symbolic ScTy___________pGSg 18PodcastsFoundation10AssetTokenV s5ErrorP
+ _symbolic So35AVPlayerInterstitialEventControllerC
+ _symbolic _____ 17MediaPlaybackCore11CachedTokenV
+ _symbolic _____ 17MediaPlaybackCore11SystemClockV
+ _symbolic _____ 17MediaPlaybackCore17AssetTokenManagerC
+ _symbolic _____ 17MediaPlaybackCore17AssetTokenManagerC18InvalidationReasonO
+ _symbolic _____ 17MediaPlaybackCore17AssetTokenSessionC
+ _symbolic _____ 17MediaPlaybackCore17PodcastsPlayEvent33_9E2A88F7161E17A7C0D0C9ACE6FC197BLLV14AssetPlacementO
+ _symbolic _____ 17MediaPlaybackCore23AudioSignatureProcessorV10SliceRange33_70D6E225C33896E6E4196C32A146759DLLV
+ _symbolic _____ 17MediaPlaybackCore32InterstitialRestrictionOverriderC
+ _symbolic _____ 18PodcastsFoundation10AssetTokenV
+ _symbolic _____ 18PodcastsFoundation17AssetTokenRequestV
+ _symbolic _____ 18PodcastsFoundation23AssetTokenRefreshPolicyV
+ _symbolic _____ SC31MPCAssistantXSchemeURLErrorCodeLeV
+ _symbolic _____ So31MPCAssistantXSchemeURLErrorCodeV
+ _symbolic _____Iegr_ 17MediaPlaybackCore12PlayingStateC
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
+ _symbolic _____ySDy_____So11SHSignatureCGG 2os21OSAllocatedUnfairLockV 17MediaPlaybackCore23AudioSignatureProcessorV10SliceRange33_70D6E225C33896E6E4196C32A146759DLLV
+ _symbolic _____y_____G 2os21OSAllocatedUnfairLockV 10Foundation3URLV
+ _type_layout_string 17MediaPlaybackCore17PodcastsPlayEvent33_9E2A88F7161E17A7C0D0C9ACE6FC197BLLV14AssetPlacementO
+ _type_layout_string SC31MPCAssistantXSchemeURLErrorCodeLeV
+ _type_layout_string SNySdG
- -[AVURLAsset(MPCHLSSessionData) mpc_HLSAVMetadataItemInMetadata:]
- -[AVURLAsset(MPCHLSSessionData) mpc_synchronousHLSSessionDataWithTimeout:error:]
- -[MPCAudioAssetTypeSelector preferredAudioAssetTypeForSongWithTrait:isStartItem:]
- -[MPCAudioAssetTypeSelector stereoAssetTypeWithIsStartItem:explanation:]
- -[MPCFuture invalidBlocks]
- -[MPCModelGenericAVItem(KeyDeliveryDeferral) keyDeliveryJitterTime]
- -[MPCModelGenericAVItem(KeyDeliveryDeferral) sharedKeySegmentDuration]
- -[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:libraryObjectDatabase:performanceMetrics:]
- -[MPCPlaybackAccountManager guestAccount]
- -[MPCPlaybackAccountManager unknownAccount]
- -[MPCPlaybackPerformanceController lastCDNWarming]
- -[MPCPlaybackPerformanceController loadAVAssetWithURL:]
- -[MPCPlaybackPerformanceController markCDNConnectionWarmed]
- -[MPCPlaybackPerformanceController setLastCDNWarming:]
- -[MPCPlaybackPerformanceController warmCDNConnection]
- -[MPCPlayerItemConfigurator _HLSMetadataForAsset:error:]
- -[MPCPlayerItemConfigurator _audioFormatsDictionaryWithHLSMetadata:]
- -[_MPCModelStorePlaybackItemsRequestAccumulator_Legacy initWithRequest:serverObjectDatabase:]
- -[_MPCModelStorePlaybackItemsRequestAccumulator_Modern initWithRequest:serverObjectDatabase:]
- -[_MPCPlaybackEnginePlayer _logTimeJumpForItem:fromTime:toTime:userInitiated:timeStamp:]
- -[_MPCPlaybackEnginePlayer _playbackDidStopForItem:source:reason:time:timeStamp:]
- -[_MPCPlaybackEnginePlayer userSeekCompletedForItem:fromTime:toTime:timeStamp:]
- GCC_except_table1000
- GCC_except_table1187
- GCC_except_table1191
- GCC_except_table1193
- GCC_except_table1361
- GCC_except_table1363
- GCC_except_table1410
- GCC_except_table1421
- GCC_except_table1428
- GCC_except_table1435
- GCC_except_table1472
- GCC_except_table1484
- GCC_except_table1493
- GCC_except_table1536
- GCC_except_table1709
- GCC_except_table1711
- GCC_except_table1724
- GCC_except_table1729
- GCC_except_table1799
- GCC_except_table1885
- GCC_except_table1886
- GCC_except_table194
- GCC_except_table1997
- GCC_except_table2017
- GCC_except_table2019
- GCC_except_table2047
- GCC_except_table2056
- GCC_except_table2061
- GCC_except_table2063
- GCC_except_table2066
- GCC_except_table2077
- GCC_except_table2087
- GCC_except_table2202
- GCC_except_table2253
- GCC_except_table2257
- GCC_except_table2260
- GCC_except_table2286
- GCC_except_table2310
- GCC_except_table2342
- GCC_except_table2422
- GCC_except_table2609
- GCC_except_table2637
- GCC_except_table2664
- GCC_except_table2807
- GCC_except_table2828
- GCC_except_table2835
- GCC_except_table2836
- GCC_except_table2861
- GCC_except_table2863
- GCC_except_table2868
- GCC_except_table2872
- GCC_except_table2874
- GCC_except_table2876
- GCC_except_table2878
- GCC_except_table2881
- GCC_except_table2907
- GCC_except_table2914
- GCC_except_table2919
- GCC_except_table2921
- GCC_except_table2925
- GCC_except_table2930
- GCC_except_table2936
- GCC_except_table2939
- GCC_except_table2942
- GCC_except_table2970
- GCC_except_table3013
- GCC_except_table3099
- GCC_except_table3103
- GCC_except_table3114
- GCC_except_table3115
- GCC_except_table3139
- GCC_except_table3147
- GCC_except_table3188
- GCC_except_table3189
- GCC_except_table3205
- GCC_except_table3262
- GCC_except_table3280
- GCC_except_table3287
- GCC_except_table3329
- GCC_except_table3331
- GCC_except_table3338
- GCC_except_table3349
- GCC_except_table3353
- GCC_except_table3391
- GCC_except_table3436
- GCC_except_table3441
- GCC_except_table351
- GCC_except_table353
- GCC_except_table3569
- GCC_except_table3590
- GCC_except_table3597
- GCC_except_table3622
- GCC_except_table3626
- GCC_except_table3636
- GCC_except_table3693
- GCC_except_table3698
- GCC_except_table3702
- GCC_except_table3772
- GCC_except_table3869
- GCC_except_table3873
- GCC_except_table3884
- GCC_except_table3900
- GCC_except_table3906
- GCC_except_table3915
- GCC_except_table399
- GCC_except_table4043
- GCC_except_table407
- GCC_except_table4087
- GCC_except_table4088
- GCC_except_table4089
- GCC_except_table4109
- GCC_except_table4118
- GCC_except_table4136
- GCC_except_table4141
- GCC_except_table4143
- GCC_except_table415
- GCC_except_table4157
- GCC_except_table4180
- GCC_except_table424
- GCC_except_table4280
- GCC_except_table4299
- GCC_except_table4312
- GCC_except_table4323
- GCC_except_table4354
- GCC_except_table4525
- GCC_except_table4526
- GCC_except_table4704
- GCC_except_table4739
- GCC_except_table4741
- GCC_except_table4749
- GCC_except_table4757
- GCC_except_table4772
- GCC_except_table4780
- GCC_except_table4788
- GCC_except_table4798
- GCC_except_table4813
- GCC_except_table4857
- GCC_except_table4872
- GCC_except_table4888
- GCC_except_table4891
- GCC_except_table4897
- GCC_except_table4949
- GCC_except_table4987
- GCC_except_table507
- GCC_except_table5074
- GCC_except_table5175
- GCC_except_table523
- GCC_except_table524
- GCC_except_table540
- GCC_except_table541
- GCC_except_table5413
- GCC_except_table5414
- GCC_except_table5489
- GCC_except_table5580
- GCC_except_table5732
- GCC_except_table5757
- GCC_except_table5874
- GCC_except_table5955
- GCC_except_table5963
- GCC_except_table5964
- GCC_except_table6028
- GCC_except_table6053
- GCC_except_table6088
- GCC_except_table6091
- GCC_except_table6094
- GCC_except_table6180
- GCC_except_table6397
- GCC_except_table6414
- GCC_except_table6462
- GCC_except_table6475
- GCC_except_table6991
- GCC_except_table7325
- GCC_except_table7335
- GCC_except_table7428
- GCC_except_table7437
- GCC_except_table7521
- GCC_except_table7528
- GCC_except_table7546
- GCC_except_table7597
- GCC_except_table7598
- GCC_except_table7601
- GCC_except_table7606
- GCC_except_table7622
- GCC_except_table792
- GCC_except_table848
- GCC_except_table924
- GCC_except_table955
- GCC_except_table958
- GCC_except_table960
- GCC_except_table965
- GCC_except_table967
- GCC_except_table984
- GCC_except_table990
- GCC_except_table994
- _OBJC_IVAR_$_MPCFuture._invalidBlocks
- _OBJC_IVAR_$_MPCPlaybackAccountManager._guestAccount
- _OBJC_IVAR_$_MPCPlaybackAccountManager._unknownAccount
- _OBJC_IVAR_$_MPCPlaybackPerformanceController._lastCDNWarming
- _OUTLINED_FUNCTION_514
- _OUTLINED_FUNCTION_515
- ___114-[_MPCModelStorePlaybackItemsRequestAccumulator_Legacy _locked_resolveContentDescriptorsUsingServerObjectDatabase]_block_invoke_3
- ___114-[_MPCModelStorePlaybackItemsRequestAccumulator_Legacy _locked_resolveContentDescriptorsUsingServerObjectDatabase]_block_invoke_4
- ___154-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:libraryObjectDatabase:performanceMetrics:]_block_invoke
- ___154-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:libraryObjectDatabase:performanceMetrics:]_block_invoke_2
- ___154-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:libraryObjectDatabase:performanceMetrics:]_block_invoke_3
- ___154-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:libraryObjectDatabase:performanceMetrics:]_block_invoke_4
- ___154-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:libraryObjectDatabase:performanceMetrics:]_block_invoke_5
- ___154-[MPCModelStorePlaybackItemsRequestAccumulation initWithProgressiveResults:properties:personalizationProperties:libraryObjectDatabase:performanceMetrics:]_block_invoke_6
- ___55-[MPCPlaybackPerformanceController loadAVAssetWithURL:]_block_invoke
- ___68-[MPCPlayerItemConfigurator _audioFormatsDictionaryWithHLSMetadata:]_block_invoke
- ___80-[AVURLAsset(MPCHLSSessionData) mpc_synchronousHLSSessionDataWithTimeout:error:]_block_invoke
- ___90-[MPCModelGenericAVItem _prepareLeaseWithShouldRequireLeaseAcquisition:completionHandler:]_block_invoke
- ___90-[MPCModelGenericAVItem _prepareLeaseWithShouldRequireLeaseAcquisition:completionHandler:]_block_invoke_2
- ___93-[_MPCModelStorePlaybackItemsRequestAccumulator_Legacy initWithRequest:serverObjectDatabase:]_block_invoke
- ___93-[_MPCModelStorePlaybackItemsRequestAccumulator_Legacy initWithRequest:serverObjectDatabase:]_block_invoke_2
- ___93-[_MPCModelStorePlaybackItemsRequestAccumulator_Legacy initWithRequest:serverObjectDatabase:]_block_invoke_3
- ___93-[_MPCModelStorePlaybackItemsRequestAccumulator_Modern initWithRequest:serverObjectDatabase:]_block_invoke
- ___93-[_MPCModelStorePlaybackItemsRequestAccumulator_Modern initWithRequest:serverObjectDatabase:]_block_invoke_2
- ___93-[_MPCModelStorePlaybackItemsRequestAccumulator_Modern initWithRequest:serverObjectDatabase:]_block_invoke_3
- ___block_descriptor_41_e8_32s_e18_16?0"NSString"8ls32l8
- ___block_descriptor_48_e8_32s40bs_e64_v24?0"MPCModelGenericAVItemTimedMetadataResponse"8"NSError"16ls40l8s32l8
- ___block_descriptor_49_e8_32s40bs_e97_v32?0"ICMusicSubscriptionLeaseSession"8"MPSubscriptionStatusPlaybackInformation"16"NSError"24ls32l8s40l8
- ___block_descriptor_53_e8_32s40s_e49_v16?0"MPIdentifierSet<MPMutableIdentifierSet>"8ls32l8s40l8
- ___block_descriptor_56_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
- ___block_descriptor_57_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
- ___block_descriptor_64_e8_32s40s48r56r_e5_v8?0lr48l8s32l8r56l8s40l8
- ___block_descriptor_89_e8_32s40s48s56s64bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8
- ___swift_closure_destructor.106Tm
- ___swift_closure_destructor.112Tm
- ___swift_closure_destructor.225Tm
- ___swift_closure_destructor.22Tm
- ___swift_closure_destructor.498Tm
- ___swift_closure_destructor.607Tm
- ___swift_closure_destructor.96Tm
- ___swift_memcpy72_8
- ___swift_memcpy73_8
- ___unnamed_10
- _objc_release_x10
- _swift_retain_x11
- _symbolic Sb7success_______pSg4itemSdSg9startTimeSd03endD0SS10identifierSb7passive_____9timeStampt 17MediaPlaybackCore10PlayerItemP AA9EventTimeC
- _symbolic So14MPMediaLibraryCIego_
- _symbolic ySSc
- _symbolic yt______pIgrzo_ s5ErrorP
- _type_layout_string SC7AVErrorLeV
CStrings:
+ " versionHashesByStoreID=%@"
+ "4.AlbumAvailability"
+ "<%@: %p id=%@ invalidated=%d>"
+ "AccumulationSectionPromotionUnsupported"
+ "Acquiring token, contentItemID=%{public}s"
+ "Active account changed, dropping %ld cached token(s)"
+ "Already paused, ignoring"
+ "Asset Token Refresh"
+ "Asset needs no FairPlay key session, using url: %{private}s"
+ "Asset token refresh"
+ "AssetConnectionPrewarming"
+ "AssetTokenRefresh"
+ "Atmos: %@"
+ "Cannot promote items to sections for a request using sectionedModelObjects: %@"
+ "FIRST-SEGMENT-DURATION"
+ "Failed to decode HLS session data - Asset:%@"
+ "Failed to load HLS session metadata - Asset:%@"
+ "Forcing HLS to apply jitter treatment"
+ "Future has accumulated %lu invalidation handlers: %{public}@"
+ "HLSSessionDataDecodingFailed"
+ "HLSSessionDataFetchTimedOut"
+ "HLSSessionDataUnavailable"
+ "HTTP %ld on CAT-protected stream for episode=%{private,mask.hash}s. Clearing CAT state to retry with a fresh token."
+ "Invalidating manager, %ld session(s)"
+ "Invalidating session, hadTimer=%{bool,public}d hadToken=%{bool,public}d contentItemID=%{public}s"
+ "Invalidating session, reason=%{public}s contentItemID=%{public}s"
+ "Joining pending fetch, contentItemID=%{public}s"
+ "MPCAssetTokenManager"
+ "MPCModelGenericAVItem+KeyDeliveryDeferral.m"
+ "MPCModelStorePlaybackItemsRequestVersionHashesByStoreID"
+ "MPCPlaybackPerformanceHLSHostCounts"
+ "MPCPlaybackPerformanceHLSPrewarmOptions"
+ "MPCPlaybackPerformanceHLSTotalPlays"
+ "MediaPlaybackCore.AssetTokenManager"
+ "Mint failed offline for downloaded item=%{private,mask.hash}s error=%{public}s; falling back to the download."
+ "No AssetTokenManager set on item=%{private,mask.hash}s; cannot acquire token"
+ "No HLS session data available - Asset:%@"
+ "Object is a video"
+ "Offline; playing the download for item=%{private,mask.hash}s"
+ "Pausing"
+ "Pausing session, cancelling timer, contentItemID=%{public}s"
+ "Playback queue superseded before response; re-requesting"
+ "PodcastsAssetToken"
+ "Position jumped, contentItemID=%{public}s"
+ "Pre-fetch cancelled, contentItemID=%{public}s"
+ "Pre-fetch failed, contentItemID=%{public}s error=%{public}s"
+ "Pre-fetching token, contentItemID=%{public}s"
+ "Prefetch failed, contentItemID=%{public}s error=%{public}s"
+ "Prefetching token for next item, contentItemID=%{public}s"
+ "PreheatPlayback"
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
+ "SHARED-KEY-SEGMENT-COUNT"
+ "Scheduling refresh in %lds, contentItemID=%{public}s"
+ "Scheduling refresh timer on resume, contentItemID=%{public}s"
+ "Skipping prewarm; deferring asset load until activation."
+ "Skipping refresh, token outlives playback, contentItemID=%{public}s"
+ "Skipping teardown invalidate, item still current, contentItemID=%{public}s"
+ "Surround: %@"
+ "Timed out retrieving HLS session metadata - Asset:%@"
+ "TokenMint"
+ "Unable to load queue, all items blocked by content restrictions."
+ "Unexpected nil urlAsset"
+ "Update: %{public}@<%{public}@> Falling back to watch due to error=%@. Connect Device Dialog Imminent"
+ "XL-Accumulator-VersionHashLess"
+ "[%{public}@]-MPCPlayerItemConfigurator %p - [AP] - Deferring Alchemy configuration [start item, transitions disabled, audio accessory]: %{public}@"
+ "[%{public}@]-[LeaseRatePreparation] - %{public}@: Completing without waiting for lease acquisition response [online keys already available]"
+ "[%{public}@]-[LeaseRatePreparation] - %{public}@: Not waiting for key renewals [downloaded asset]"
+ "[%{public}@]-[SelfieSing] - %{public}@ - normalizedGain changed from %f to %f. Update reason=%{public}@, track=%{public}@"
+ "[%{public}@]-❗️MPCErrorControllerImplementation %p <%{public}@> - Ending playback [Item failed repeatedly]"
+ "[AC] Failed to download %{public}s to asset cache: %{public}s"
+ "[AC] Not downloading %{public}s to asset cache [asset cache unavailable]"
+ "[AC] Not downloading %{public}s to asset cache [cache item is not downloadable]"
+ "[AC] Not downloading %{public}s to asset cache [item already has a download task]"
+ "[AC] Not downloading %{public}s to asset cache [item was released]"
+ "[AC] Not downloading %{public}s to asset cache [no cache item]"
+ "[AP] - %{public}@ - Applying restriction deferred during the Selfie Sing session"
+ "[AP] - %{public}@ - Deferring restriction until the Selfie Sing session ends [%{public}@]"
+ "[AP] - %{public}@ - Not arming the pause timeout [Selfie Sing session active]"
+ "[BMUS:%{public}@:%{public}@] _addPlaybackContext: | disabling auto play [%{public}@]"
+ "[Chapter/ContentItem] Unable to convert chapter %{private,mask.hash}s to content item without a duration."
+ "[Chapters/%{private,mask.hash}s] Normalizing %{private,mask.hash}ld chapters with duration %{private,mask.hash}s."
+ "[Chapters/%{private,mask.hash}s] Segments changed, re-normalizing chapters with duration %{private,mask.hash}f."
+ "[Chapters/%{private,mask.hash}s] Unable to get duration for episode with %{private,mask.hash}s."
+ "[Chapters/%{private,mask.hash}s] Unable to get duration for episode with error %s."
+ "[Chapters] Finished chapter durations for minimum threshold."
+ "[Chapters] Removing chapter %{private,mask.hash}s."
+ "[Chapters] Verifying chapter durations for minimum threshold %f."
+ "[ENG:%{public}@] SelfieSingSession | invalidating assertion [] id=%{public}@"
+ "[ENG:%{public}@] SelfieSingSession | invalidating assertion [released without invalidate] id=%{public}@"
+ "[ENG:%{public}@] SelfieSingSession | session began []"
+ "[ENG:%{public}@] SelfieSingSession | session ended []"
+ "[ENG:%{public}@] SelfieSingSession | taking assertion [] id=%{public}@"
+ "[ENG:%{public}@] SelfieSingSession | taking assertion [already held] heldID=%{public}@"
+ "[LeaseRatePreparation] - %{public}@: Stopped waiting for key renewals [timeout] reason=%ld"
+ "[PIA] %p container has no children with any versionHash [empty, not a versionHash mismatch] identifier=%{public}@ versionHash=%{public}@"
+ "[PIA] %p failing request [section promotion unsupported for sectionedModelObjects] indexPaths=%{public}@"
+ "[PIA] %p store resolved a different versionHash than requested [using store version] identifier=%{public}@ requestedVersionHash=%{public}@"
+ "[PL:%{public}s] PLAYER CONTROLLER: An interstitial event could not be carried over, so the provider's schedule is left in place rather than unscheduling an ad break"
+ "[PL:%{public}s] PLAYER CONTROLLER: Dropped navigation restrictions from %{public}ld of %{public}ld interstitial events"
+ "[PL:%{public}s] PLAYER CONTROLLER: Dropping the held itemDidBecomeCurrent of the incoming item the queue already considers current - item:%{public}s"
+ "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - Lifted forwardBufferDuration cap on current item: %{public}@ [item became current while capped]"
+ "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - Saving playback resume time: %{public}f [%{public}s]"
+ "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - Seek to time completed [%{public}s] - target time:%{public}f - identifier: %{public}s"
+ "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - pausesAtItemEnd:%{bool,public}d - current item: %{public}s"
+ "[PL:%{public}s] STACK PROCESSING: Reloading current item [%{public}s] - Asset loading is suspended %{public}s, nothing to reload"
+ "[PL:%{public}s] STACK PROCESSING: Reloading current item [%{public}s] - Lifting asset load prevention %{public}s"
+ "[PL:%{public}s] STACK PROCESSING: setQueueWithInitialItem [new start item %{public}s] - isResend:%{bool,public}d - capturedIntent:%{bool,public}d - shouldPlay:%{bool,public}d"
+ "[PL:%{public}s] STATE MACHINE: Applying target start time %{public}fs parked while changing queue - identifier:%{public}s in state: %{public}s"
+ "[PL:%{public}s] STATE MACHINE: Discarding target start time %{public}fs superseded by jump to %{public}fs - identifier:%{public}s"
+ "[PL:%{public}s] TRANSITION: Skipping transition setup - a seek/jump is in flight [caller: %{public}s] - will re-evaluate on seek completion"
+ "[PodcastAVItem/LocalAsset]: Downloaded asset at %{private}s is unplayable and there is no remote stream to fall back on for adamid=%{public}lld"
+ "[PodcastAVItem/LocalAsset]: Downloaded asset at %{private}s is unplayable for adamid=%{public}lld; streaming %{private}s instead"
+ "[Prewarm] Failed to prewarm HLS connection to %{public}@: %{public}@"
+ "[Prewarm] Prewarmed HLS connection to %{public}@"
+ "[Prewarm] Prewarming HLS connection to %{public}@"
+ "[SPIR:%{sonic:fourCC}u] execute | finished with placeholders [prioritized batch reported complete]"
+ "[SPIR:%{sonic:fourCC}u] execute | finished with placeholders [prioritized batch reported complete] unpersonalizedContentDescriptors=%{public}@"
+ "[SPIR:%{sonic:fourCC}u] execute | loadPage [firstPage]"
+ "[SPIR:%{sonic:fourCC}u] populateSection:sectionIndex: | populated section [store resolved a different versionHash than requested; using store version] progressiveSection=%{public}@ requestedVersionHash=%{public}@ relatedProgressiveResults.count=%ld"
+ "[SelfieSing] - %{public}@ - normalizedGain set to %.1f: AudioFormatGetProperty(ComputeLoudnessScalar) failed: %d. Update reason=%{public}@, track=%{public}@"
+ "[SelfieSing] - %{public}@ - normalizedGain set to %.1f: effectiveLoudnessInfo is nil. Update reason=%{public}@"
+ "[SelfieSing] - %{public}@ - queueItem.timebase is nil at configuration time for item: %{public}@"
+ "[SelfieSing] - audio tap callback skipped: contentItemID changed from %{public}@ to %{public}@"
+ "[SelfieSing] - audio tap callback skipped: currentItem is nil"
+ "[SelfieSing] - audio tap callback skipped: failed to copy audio buffer list"
+ "[XSQ:%{sonic:fourCC}u] fitContent(...) | pre-check []\nplaybackAccountID=%{public}s\ncanPlaySubscriptionContent=%{bool}d \ncanBorrowAndPlaySubscriptionContent=%{bool}d \nborrowableCatalogPlaybackAccountID=%{public}s\ncanRemoteSetQueue=%{bool}d \nintentDestination=%{public}s"
+ "[XSQ:%{sonic:fourCC}u] fitContent(...) | restored content [purchases not in library, borrowing subscription] \nborrowableCatalogPlaybackAccountID=%{public}s\ncontent=%{public}s\nitems=%{public}s"
+ "_controllerPropertyProxy.customControlItems"
+ "asset-token-acquired"
+ "asset-token-duration-seconds"
+ "asset-token-error"
+ "asset-token-expiration"
+ "asset-token-refresh-attempt"
+ "asset-token-source"
+ "asset-token-ttl-seconds"
+ "assetQueueDidChange(state:)"
+ "a\xf0\xa1"
+ "com.apple.mediaplaybackcore.accountmanager.update"
+ "data source unsupported"
+ "forwarded to incoming item "
+ "guest account unsupported"
+ "https"
+ "internalController.customControlItems"
+ "interstitial-duration"
+ "interstitial-primary-position"
+ "item-primary-end-position"
+ "item-primary-start-position"
+ "itemIsReadyToPlay"
+ "key-delivery-jitter-window"
+ "lease-acquisition"
+ "minted"
+ "non-subscriber-default"
+ "paused at item end"
+ "playbackDidStart"
+ "playbackStartTimeOverride set on queue item "
+ "primaryStartTime"
+ "q24@?0@\"NSNumber\"8@\"NSNumber\"16"
+ "requires-asset-token"
+ "restoreCurrentTransitionIfNeeded()"
+ "resume-refresh"
+ "scheduled-refresh"
+ "seek-refresh"
+ "selfie-sing-session-begin"
+ "selfie-sing-session-end"
+ "selfie_sing"
+ "sendOverlappedPlaybackDidEndForOngoingTransition()"
+ "setupNextPlayerItemTransition(_:caller:)"
+ "success item startTime primaryStartTime endTime primaryEndTime identifier passive timeStamp "
+ "tokenMintWaitTime"
+ "tracksDidChange"
+ "v24@?0@\"AVMetadataItem\"8@\"NSError\"16"
+ "video-rendering-mode-did-change-position"
+ "video-rendering-mode-did-change-primary-position"
+ "|%{public}@ %{public}@ %2i %{public}@  │ primaryEnd: %0.2f"
+ "|%{public}@ %{public}@ %2i %{public}@  │ primaryStart: %0.2f"
+ "|%{public}@ %{public}@ %2i %{public}@  │ requiresAssetToken: %{BOOL}u"
+ "|%{public}@ %{public}@ %2i %{public}@  ╰ duration: %0.2f"
+ "|%{public}@ %{public}@ %2i %{public}@  ╰ primaryPosition: %0.2f"
+ "|%{public}@ %{public}@ %2i %{public}@  ╰ ttl: %.0fs; expires: %{public}@"
+ "|%{public}@ %{public}@ %2i %{public}@ ╲╭ source: %{public}@; attempt: %ld"
+ "\xf0\xf0\xf0\xe1"
- "\nc"
- "Asset is STDQ, no fairplay needed, using url: %{private}s"
- "Completed warming asset CDN connection with asset: %{public}@"
- "DownloadToAssetCache"
- "MPC_LIVE_LINK_UNABLE_TO_SHAREPLAY_ALERT_ACTION"
- "MPC_LIVE_LINK_UNABLE_TO_SHAREPLAY_ALERT_TITLE"
- "MUSIC_PLAYBACK_PERFORMANCE_WARMING_CDN"
- "Object is a video without traits"
- "Unexpected item type for loaded enhanced audio"
- "UniversalQueue"
- "Warming asset CDN connection with URL: %@"
- "[%{public}@]-MPCErrorControllerImplementation %p <%{public}@> - Playback has succeeded for at least one item [Ignoring queue failure]"
- "[%{public}@]-MPCPlayerItemConfigurator %p - [AL] - Error decoding HLS metadata [Clearing audioFormatsDictionary] - Error:%{public}@"
- "[%{public}@]-❗️MPCErrorControllerImplementation %p <%{public}@> - Ending playback [Entire queue failure]"
- "[BMUS:%{public}@:%{public}@] _addPlaybackContext: | disabling auto play [data source unsupported]"
- "[Chapters/%{private,mask.hash}s] Segments changed, re-normalizing chapters with duration %f."
- "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - Saving playback resume time: %{public}f [playbackStartTimeOverride set on queue item]"
- "[PL:%{public}s] PLAYER PROCESSING: InternalPlayerController - Seek to time completed [playbackStartTimeOverride set on queue item] - target time:%{public}f - queue item:%{public}s - identifier: %{public}s"
- "[PL:%{public}s] STACK PROCESSING: setQueueWithInitialItem [new start item %{public}s]"
- "[SPIR%{sonic:fourCC}u] execute | loadPage [firstPage]"
- "[SPIR:%{sonic:fourCC}u] execute | finished with placeholders [prioritized IDs loaded]"
- "[SPIR:%{sonic:fourCC}u] execute | finished with placeholders [prioritized IDs loaded] unpersonalizedContentDescriptors=%{public}@"
- "[XSQ:%{sonic:fourCC}u] fitContent(...) | pre-check [] \ncanPlaySubscriptionContent=%{bool}d \ncanRemoteSetQueue=%{bool}d \nintentDestination=%{public}s"
- "assetURL1"
- "assetURL2"
- "success item startTime endTime identifier passive timeStamp "
- "warmingInterval"
- "\xe1"
- "\xf0\xf0\xf0\xa1"
```
