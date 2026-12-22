## TVPlayback

> `/System/Library/PrivateFrameworks/TVPlayback.framework/TVPlayback`

```diff

-635.0.7.0.0
-  __TEXT.__text: 0x68e2c
-  __TEXT.__objc_methlist: 0x5fb0
+635.30.1.0.0
+  __TEXT.__text: 0x6be58
+  __TEXT.__objc_methlist: 0x6228
   __TEXT.__const: 0x268
-  __TEXT.__cstring: 0x6b1f
-  __TEXT.__oslogstring: 0x7016
+  __TEXT.__cstring: 0x6ce3
+  __TEXT.__oslogstring: 0x764a
   __TEXT.__gcc_except_tab: 0x1fd8
-  __TEXT.__unwind_info: 0x16d8
+  __TEXT.__unwind_info: 0x1750
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x24e0
-  __DATA_CONST.__objc_classlist: 0x1f8
-  __DATA_CONST.__objc_catlist: 0x80
+  __DATA_CONST.__const: 0x2550
+  __DATA_CONST.__objc_classlist: 0x200
+  __DATA_CONST.__objc_catlist: 0x88
   __DATA_CONST.__objc_protolist: 0xa8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3e08
+  __DATA_CONST.__objc_selrefs: 0x3f78
   __DATA_CONST.__objc_protorefs: 0x18
-  __DATA_CONST.__objc_superrefs: 0x170
+  __DATA_CONST.__objc_superrefs: 0x178
   __DATA_CONST.__objc_arraydata: 0x10
-  __DATA_CONST.__got: 0x8d8
-  __AUTH_CONST.__const: 0x680
-  __AUTH_CONST.__cfstring: 0x6c80
-  __AUTH_CONST.__objc_const: 0x9aa8
+  __DATA_CONST.__got: 0x8f8
+  __AUTH_CONST.__const: 0x6a0
+  __AUTH_CONST.__cfstring: 0x6e60
+  __AUTH_CONST.__objc_const: 0x9da0
   __AUTH_CONST.__objc_intobj: 0x480
   __AUTH_CONST.__objc_arrayobj: 0x30
-  __AUTH_CONST.__auth_got: 0x430
-  __AUTH.__objc_data: 0x870
-  __DATA.__objc_ivar: 0x7cc
+  __AUTH_CONST.__auth_got: 0x450
+  __AUTH.__objc_data: 0x8c0
+  __DATA.__objc_ivar: 0x7f0
   __DATA.__data: 0xae0
-  __DATA.__bss: 0xa8
+  __DATA.__bss: 0xb8
   __DATA_DIRTY.__objc_data: 0xb40
   __DATA_DIRTY.__bss: 0x230
   __DATA_DIRTY.__common: 0x8

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: F15C6D16-D25F-35E1-B8C8-3465FEC7E4A0
-  Functions: 2276
-  Symbols:   4204
-  CStrings:  1449
+  UUID: 62022DDF-1B3A-3BAC-9B01-5F15605A0E35
+  Functions: 2337
+  Symbols:   4297
+  CStrings:  1486
 
Symbols:
+ +[AVMediaSelectionGroup(TVPSignLanguageAdditions) tvp_signLanguageOptionMatchingLanguage:inOptions:]
+ +[TVPPlayer _downloadedOptionsInGroup:ofAsset:]
+ +[TVPPlayer _updateVideoSelectionCriteriaForAVQueuePlayer:isInterstitialPlayer:preferredSignLanguage:]
+ +[TVPPlayer savedPreferredSignLanguage]
+ -[AVMediaSelectionGroup(TVPSignLanguageAdditions) tvp_signLanguageDownloadOption]
+ -[AVQueuePlayer(TVPAdditions) setTvp_cachedVideoSelectionCriteria:]
+ -[AVQueuePlayer(TVPAdditions) tvp_cachedVideoSelectionCriteria]
+ -[TVPPlayer _downloadedSignLanguageOptions]
+ -[TVPPlayer _effectiveSignLanguage]
+ -[TVPPlayer _elapsedTimeAdjustedForTrailingInterstitialSnapback:]
+ -[TVPPlayer _nextChapterInDirection:]
+ -[TVPPlayer _signLanguageForSelectionCriteria]
+ -[TVPPlayer _trailingInterstitialSnapbackWorkaroundEnabled]
+ -[TVPPlayer _updateExternalPlaybackInterstitialSchedulingStrategy]
+ -[TVPPlayer _updatePlayedThroughTrailingInterstitial]
+ -[TVPPlayer _updateVideoSelectionCriteria]
+ -[TVPPlayer allowsSignLanguageSelection]
+ -[TVPPlayer cachedSelectedVideoOption]
+ -[TVPPlayer canSkipToNextChapterInDirection:]
+ -[TVPPlayer lastSeekTargetTime]
+ -[TVPPlayer playedThroughTrailingInterstitial]
+ -[TVPPlayer preferredSignLanguage]
+ -[TVPPlayer selectedVideoOption]
+ -[TVPPlayer setAllowsSignLanguageSelection:]
+ -[TVPPlayer setArtworkImageData:onPlayerItem:]
+ -[TVPPlayer setCachedSelectedVideoOption:]
+ -[TVPPlayer setLastSeekTargetTime:]
+ -[TVPPlayer setPlayedThroughTrailingInterstitial:]
+ -[TVPPlayer setPreferredSignLanguage:]
+ -[TVPPlayer setSelectedVideoOption:]
+ -[TVPPlayer setSignLanguageChosenByViewer:]
+ -[TVPPlayer signLanguageChosenByViewer]
+ -[TVPPlayer videoOptions]
+ -[TVPPlayer waitingForAVKitSeekAfterFinishingExternalImageScanning]
+ -[TVPVideoOption .cxx_destruct]
+ -[TVPVideoOption avMediaSelectionOption]
+ -[TVPVideoOption description]
+ -[TVPVideoOption extendedLanguageCode]
+ -[TVPVideoOption hasMediaCharacteristic:]
+ -[TVPVideoOption hasSignLanguage]
+ -[TVPVideoOption hash]
+ -[TVPVideoOption initWithOption:isDefault:isDownloaded:]
+ -[TVPVideoOption isDefault]
+ -[TVPVideoOption isDownloaded]
+ -[TVPVideoOption isEqual:]
+ -[TVPVideoOption localizedDisplayString]
+ -[TVPVideoOption mediaCharacteristics]
+ -[TVPVideoOption setAvMediaSelectionOption:]
+ -[TVPVideoOption setIsDefault:]
+ -[TVPVideoOption setIsDownloaded:]
+ GCC_except_table129
+ GCC_except_table138
+ GCC_except_table243
+ GCC_except_table249
+ GCC_except_table253
+ GCC_except_table256
+ GCC_except_table305
+ GCC_except_table339
+ GCC_except_table355
+ GCC_except_table377
+ GCC_except_table390
+ GCC_except_table402
+ GCC_except_table421
+ GCC_except_table429
+ GCC_except_table431
+ GCC_except_table434
+ GCC_except_table435
+ GCC_except_table437
+ GCC_except_table438
+ GCC_except_table440
+ GCC_except_table449
+ GCC_except_table453
+ GCC_except_table457
+ GCC_except_table462
+ GCC_except_table467
+ GCC_except_table469
+ GCC_except_table471
+ GCC_except_table496
+ GCC_except_table498
+ GCC_except_table500
+ GCC_except_table503
+ GCC_except_table509
+ GCC_except_table516
+ GCC_except_table518
+ GCC_except_table520
+ GCC_except_table529
+ GCC_except_table535
+ GCC_except_table543
+ GCC_except_table55
+ GCC_except_table558
+ GCC_except_table560
+ GCC_except_table563
+ GCC_except_table567
+ GCC_except_table60
+ _AVMediaCharacteristicSignLanguageInterpretationForAccessibility
+ _AVMediaCharacteristicVisual
+ _CFPreferencesAppSynchronize
+ _CFPreferencesCopyAppValue
+ _CFPreferencesSetAppValue
+ _NSLocaleCountryCode
+ _OBJC_CLASS_$_TVPVideoOption
+ _OBJC_IVAR_$_TVPPlayer._allowsSignLanguageSelection
+ _OBJC_IVAR_$_TVPPlayer._cachedSelectedVideoOption
+ _OBJC_IVAR_$_TVPPlayer._lastSeekTargetTime
+ _OBJC_IVAR_$_TVPPlayer._playedThroughTrailingInterstitial
+ _OBJC_IVAR_$_TVPPlayer._preferredSignLanguage
+ _OBJC_IVAR_$_TVPPlayer._signLanguageChosenByViewer
+ _OBJC_IVAR_$_TVPVideoOption._avMediaSelectionOption
+ _OBJC_IVAR_$_TVPVideoOption._isDefault
+ _OBJC_IVAR_$_TVPVideoOption._isDownloaded
+ _OBJC_METACLASS_$_TVPVideoOption
+ _TVPMediaItemMetadataAlternateRenditionHLSURLString
+ _TVPMediaItemMetadataArtworkImageData
+ _TVPMediaItemMetadataConfiguredTimeOffsetFromLive
+ _TVPMediaItemMetadataMayHaveExternalInterstitials
+ _TVPSignLanguageCopyPreference
+ _TVPSignLanguageDefaultLanguageCode
+ _TVPSignLanguageDefaultLanguageCode.onceToken
+ _TVPSignLanguageDefaultLanguageCode.sDefaultLanguageCode
+ _TVPSignLanguageDownloadLanguage
+ _TVPSignLanguagePreferredLanguage
+ _TVPSignLanguageSetPreferredLanguage
+ _TVPSignLanguageSettingEnabled
+ __OBJC_$_CATEGORY_AVMediaSelectionGroup_$_TVPSignLanguageAdditions
+ __OBJC_$_CATEGORY_CLASS_METHODS_AVMediaSelectionGroup_$_TVPSignLanguageAdditions
+ __OBJC_$_CATEGORY_INSTANCE_METHODS_AVMediaSelectionGroup_$_TVPSignLanguageAdditions
+ __OBJC_$_INSTANCE_METHODS_TVPVideoOption
+ __OBJC_$_INSTANCE_VARIABLES_TVPVideoOption
+ __OBJC_$_PROP_LIST_AVMediaSelectionGroup_$_TVPSignLanguageAdditions
+ __OBJC_$_PROP_LIST_TVPVideoOption
+ __OBJC_CLASS_RO_$_TVPVideoOption
+ __OBJC_METACLASS_RO_$_TVPVideoOption
+ ___TVPSignLanguageDefaultLanguageCode_block_invoke
+ ___block_descriptor_312_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264s272s280s288s296s304s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8s264l8s272l8s280l8s288l8s296l8s304l8
+ ___block_descriptor_336_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264s272r280r288r296r304r312r320r328w_e5_v8?0lw328l8r272l8s32l8r280l8r288l8r296l8r304l8r312l8r320l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8s264l8
+ ___block_descriptor_368_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264s272s280s288s296bs304r312r320r328r336r344r352r360w_e5_v8?0lr304l8s32l8s40l8s48l8r312l8r320l8r328l8r336l8r344l8s296l8s56l8w360l8r352l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8s264l8s272l8s280l8s288l8
+ ___block_descriptor_56_e8_32s_e5_v8?0ls32l8
+ ___block_descriptor_72_e8_32s40s_e5_v8?0ls32l8s40l8
+ _notify_post
- GCC_except_table128
- GCC_except_table134
- GCC_except_table234
- GCC_except_table240
- GCC_except_table244
- GCC_except_table247
- GCC_except_table295
- GCC_except_table325
- GCC_except_table335
- GCC_except_table357
- GCC_except_table361
- GCC_except_table370
- GCC_except_table400
- GCC_except_table407
- GCC_except_table408
- GCC_except_table410
- GCC_except_table411
- GCC_except_table413
- GCC_except_table414
- GCC_except_table416
- GCC_except_table417
- GCC_except_table419
- GCC_except_table420
- GCC_except_table425
- GCC_except_table436
- GCC_except_table448
- GCC_except_table450
- GCC_except_table475
- GCC_except_table477
- GCC_except_table479
- GCC_except_table482
- GCC_except_table488
- GCC_except_table495
- GCC_except_table497
- GCC_except_table499
- GCC_except_table504
- GCC_except_table508
- GCC_except_table514
- GCC_except_table522
- GCC_except_table537
- GCC_except_table539
- GCC_except_table542
- GCC_except_table58
- ___block_descriptor_304_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264s272s280s288s296s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8s264l8s272l8s280l8s288l8s296l8
- ___block_descriptor_328_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264r272r280r288r296r304r312r320w_e5_v8?0lw320l8r264l8s32l8r272l8r280l8r288l8r296l8r304l8r312l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8
- ___block_descriptor_360_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264s272s280s288bs296r304r312r320r328r336r344r352w_e5_v8?0lr296l8s32l8s40l8s48l8r304l8r312l8r320l8r328l8r336l8s288l8s56l8w352l8r344l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8s264l8s272l8s280l8
CStrings:
+ "%@ isDefault: %@ isDownloaded: %@"
+ "?=FP"
+ "??1FP"
+ "??2"
+ "DisablePostRollSnapbackWorkaround"
+ "GB"
+ "Media item may have external interstitials. Prior to enqueueing item, seeking integrated timeline to %@"
+ "Not setting externalPlaybackInterstitialSchedulingStrategy since it is already AVPlayerExternalPlaybackInterstitialSchedulingDefault"
+ "Not setting externalPlaybackInterstitialSchedulingStrategy since it is already AVPlayerExternalPlaybackInterstitialSchedulingRequiresIntegratedTimeline"
+ "Not the same show; clearing the preferred sign language"
+ "Performing automatic re-selection of video for player item %@ in player %@"
+ "Playing trailing interstitial of an item with external interstitials"
+ "PreferredSignLanguage"
+ "PreferredSignLanguageDownload"
+ "Prior to enqueueing item, seeking player item to %@"
+ "Replacing default media selection with sign-language selection for %@"
+ "Reporting duration %@ as elapsed time instead of %@ due to trailing interstitial snapback"
+ "Selected video option: %@"
+ "Selecting video media option: %@"
+ "Setting cached video option from active player item %@ to %@."
+ "Setting configuredTimeOffsetFromLive to %@"
+ "Setting externalPlaybackInterstitialSchedulingStrategy to AVPlayerExternalPlaybackInterstitialSchedulingDefault"
+ "Setting externalPlaybackInterstitialSchedulingStrategy to AVPlayerExternalPlaybackInterstitialSchedulingRequiresIntegratedTimeline"
+ "Setting prefersAudioVideoVariants on interstitial player item %@"
+ "Setting prefersAudioVideoVariants on primary player item %@"
+ "Setting visual media selection criteria on %@ (is interstitial player: %@) to %@"
+ "TVPMediaItemMetadataAlternateRenditionHLSURLString"
+ "TVPMediaItemMetadataArtworkImageData"
+ "TVPMediaItemMetadataConfiguredTimeOffsetFromLive"
+ "TVPMediaItemMetadataMayHaveExternalInterstitials"
+ "Unable to load visual media selection group due to error %@"
+ "Updating player item external metadata with artwork"
+ "Video selection option is nil, not selecting"
+ "Will perform automatic re-selection of video for player item %@ in player %@"
+ "ase"
+ "bfi"
+ "com.apple.AppleTV.signLanguageSettingDidChange"
+ "com.apple.hls.view.up.url"
+ "com.apple.videos-preferences"
+ "selectedVideoOption"
+ "videoOptions"
- "?<FP"
- "??0FP"
- "??1"
- "Prior to enqueueing item, seeking integrated timeline to %@"
```
