## TVPlayback

> `/System/Library/PrivateFrameworks/TVPlayback.framework/TVPlayback`

```diff

-635.10.15.0.0
-  __TEXT.__text: 0x6b018
-  __TEXT.__objc_methlist: 0x61c0
+635.20.7.0.0
+  __TEXT.__text: 0x6be58
+  __TEXT.__objc_methlist: 0x6228
   __TEXT.__const: 0x268
-  __TEXT.__cstring: 0x6c12
-  __TEXT.__oslogstring: 0x7293
+  __TEXT.__cstring: 0x6ce3
+  __TEXT.__oslogstring: 0x764a
   __TEXT.__gcc_except_tab: 0x1fd8
-  __TEXT.__unwind_info: 0x1738
+  __TEXT.__unwind_info: 0x1750
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x24e8
+  __DATA_CONST.__const: 0x2550
   __DATA_CONST.__objc_classlist: 0x200
   __DATA_CONST.__objc_catlist: 0x88
   __DATA_CONST.__objc_protolist: 0xa8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3f18
+  __DATA_CONST.__objc_selrefs: 0x3f78
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x178
   __DATA_CONST.__objc_arraydata: 0x10
   __DATA_CONST.__got: 0x8f8
   __AUTH_CONST.__const: 0x6a0
-  __AUTH_CONST.__cfstring: 0x6dc0
-  __AUTH_CONST.__objc_const: 0x9d40
+  __AUTH_CONST.__cfstring: 0x6e60
+  __AUTH_CONST.__objc_const: 0x9da0
   __AUTH_CONST.__objc_intobj: 0x480
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__auth_got: 0x450
   __AUTH.__objc_data: 0x8c0
-  __DATA.__objc_ivar: 0x7e8
+  __DATA.__objc_ivar: 0x7f0
   __DATA.__data: 0xae0
   __DATA.__bss: 0xb8
   __DATA_DIRTY.__objc_data: 0xb40

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 2327
-  Symbols:   4280
-  CStrings:  1471
+  Functions: 2337
+  Symbols:   4297
+  CStrings:  1486
 
Symbols:
+ -[TVPPlayer _elapsedTimeAdjustedForTrailingInterstitialSnapback:]
+ -[TVPPlayer _trailingInterstitialSnapbackWorkaroundEnabled]
+ -[TVPPlayer _updateExternalPlaybackInterstitialSchedulingStrategy]
+ -[TVPPlayer _updatePlayedThroughTrailingInterstitial]
+ -[TVPPlayer lastSeekTargetTime]
+ -[TVPPlayer playedThroughTrailingInterstitial]
+ -[TVPPlayer setLastSeekTargetTime:]
+ -[TVPPlayer setPlayedThroughTrailingInterstitial:]
+ -[TVPPlayer waitingForAVKitSeekAfterFinishingExternalImageScanning]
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
+ GCC_except_table381
+ GCC_except_table390
+ GCC_except_table402
+ GCC_except_table421
+ GCC_except_table437
+ GCC_except_table438
+ GCC_except_table441
+ GCC_except_table446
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
+ GCC_except_table509
+ GCC_except_table516
+ GCC_except_table518
+ GCC_except_table520
+ GCC_except_table525
+ GCC_except_table535
+ GCC_except_table543
+ GCC_except_table546
+ GCC_except_table55
+ GCC_except_table558
+ GCC_except_table560
+ GCC_except_table563
+ GCC_except_table567
+ GCC_except_table60
+ _OBJC_IVAR_$_TVPPlayer._lastSeekTargetTime
+ _OBJC_IVAR_$_TVPPlayer._playedThroughTrailingInterstitial
+ _TVPMediaItemMetadataAlternateRenditionHLSURLString
+ _TVPMediaItemMetadataConfiguredTimeOffsetFromLive
+ _TVPMediaItemMetadataMayHaveExternalInterstitials
+ ___block_descriptor_312_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264s272s280s288s296s304s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8s264l8s272l8s280l8s288l8s296l8s304l8
+ ___block_descriptor_336_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264s272r280r288r296r304r312r320r328w_e5_v8?0lw328l8r272l8s32l8r280l8r288l8r296l8r304l8r312l8r320l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8s264l8
+ ___block_descriptor_368_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264s272s280s288s296bs304r312r320r328r336r344r352r360w_e5_v8?0lr304l8s32l8s40l8s48l8r312l8r320l8r328l8r336l8r344l8s296l8s56l8w360l8r352l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8s264l8s272l8s280l8s288l8
+ ___block_descriptor_56_e8_32s_e5_v8?0ls32l8
+ ___block_descriptor_72_e8_32s40s_e5_v8?0ls32l8s40l8
- GCC_except_table128
- GCC_except_table136
- GCC_except_table241
- GCC_except_table247
- GCC_except_table251
- GCC_except_table254
- GCC_except_table303
- GCC_except_table333
- GCC_except_table349
- GCC_except_table371
- GCC_except_table375
- GCC_except_table384
- GCC_except_table396
- GCC_except_table415
- GCC_except_table422
- GCC_except_table423
- GCC_except_table425
- GCC_except_table426
- GCC_except_table443
- GCC_except_table447
- GCC_except_table451
- GCC_except_table456
- GCC_except_table461
- GCC_except_table463
- GCC_except_table465
- GCC_except_table490
- GCC_except_table492
- GCC_except_table494
- GCC_except_table497
- GCC_except_table510
- GCC_except_table512
- GCC_except_table514
- GCC_except_table519
- GCC_except_table523
- GCC_except_table537
- GCC_except_table540
- GCC_except_table552
- GCC_except_table554
- GCC_except_table557
- GCC_except_table561
- GCC_except_table58
- ___block_descriptor_304_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264s272s280s288s296s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8s264l8s272l8s280l8s288l8s296l8
- ___block_descriptor_328_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264r272r280r288r296r304r312r320w_e5_v8?0lw320l8r264l8s32l8r272l8r280l8r288l8r296l8r304l8r312l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8
- ___block_descriptor_360_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136s144s152s160s168s176s184s192s200s208s216s224s232s240s248s256s264s272s280s288bs296r304r312r320r328r336r344r352w_e5_v8?0lr296l8s32l8s40l8s48l8r304l8r312l8r320l8r328l8r336l8s288l8s56l8w352l8r344l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8s136l8s144l8s152l8s160l8s168l8s176l8s184l8s192l8s200l8s208l8s216l8s224l8s232l8s240l8s248l8s256l8s264l8s272l8s280l8
CStrings:
+ "?=FP"
+ "??1FP"
+ "??2"
+ "DisablePostRollSnapbackWorkaround"
+ "Media item may have external interstitials. Prior to enqueueing item, seeking integrated timeline to %@"
+ "Not setting externalPlaybackInterstitialSchedulingStrategy since it is already AVPlayerExternalPlaybackInterstitialSchedulingDefault"
+ "Not setting externalPlaybackInterstitialSchedulingStrategy since it is already AVPlayerExternalPlaybackInterstitialSchedulingRequiresIntegratedTimeline"
+ "Playing trailing interstitial of an item with external interstitials"
+ "Prior to enqueueing item, seeking player item to %@"
+ "Reporting duration %@ as elapsed time instead of %@ due to trailing interstitial snapback"
+ "Setting configuredTimeOffsetFromLive to %@"
+ "Setting externalPlaybackInterstitialSchedulingStrategy to AVPlayerExternalPlaybackInterstitialSchedulingDefault"
+ "Setting externalPlaybackInterstitialSchedulingStrategy to AVPlayerExternalPlaybackInterstitialSchedulingRequiresIntegratedTimeline"
+ "Setting prefersAudioVideoVariants on interstitial player item %@"
+ "Setting prefersAudioVideoVariants on primary player item %@"
+ "TVPMediaItemMetadataAlternateRenditionHLSURLString"
+ "TVPMediaItemMetadataConfiguredTimeOffsetFromLive"
+ "TVPMediaItemMetadataMayHaveExternalInterstitials"
+ "com.apple.hls.view.up.url"
- "?<FP"
- "??0FP"
- "??1"
- "Prior to enqueueing item, seeking integrated timeline to %@"
```
