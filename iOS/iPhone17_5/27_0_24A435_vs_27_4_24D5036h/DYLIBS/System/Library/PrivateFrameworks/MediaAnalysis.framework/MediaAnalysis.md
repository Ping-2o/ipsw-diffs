## MediaAnalysis

> `/System/Library/PrivateFrameworks/MediaAnalysis.framework/MediaAnalysis`

```diff

-435.79.1.5.0
-  __TEXT.__text: 0x46ac70
+490.1.1.0.0
+  __TEXT.__text: 0x474138
   __TEXT.__delay_stubs: 0xc0
-  __TEXT.__delay_helper: 0xa4
-  __TEXT.__objc_methlist: 0x22b90
-  __TEXT.__const: 0x16608
-  __TEXT.__gcc_except_tab: 0x647d0
-  __TEXT.__cstring: 0x1fda3
-  __TEXT.__oslogstring: 0x30bab
+  __TEXT.__delay_helper: 0x284
+  __TEXT.__objc_methlist: 0x22e30
+  __TEXT.__const: 0x16648
+  __TEXT.__gcc_except_tab: 0x654f0
+  __TEXT.__cstring: 0x20781
+  __TEXT.__oslogstring: 0x319db
   __TEXT.__dlopen_cstrs: 0x4b8
   __TEXT.__ustring: 0x40
-  __TEXT.__swift5_typeref: 0x9dc
+  __TEXT.__swift5_typeref: 0x9f4
   __TEXT.__swift5_reflstr: 0x50f
   __TEXT.__swift5_assocty: 0x30
   __TEXT.__constg_swiftt: 0x730

   __TEXT.__swift_as_ret: 0x90
   __TEXT.__swift_as_cont: 0xd8
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__unwind_info: 0x133c0
-  __TEXT.__eh_frame: 0x1a20
+  __TEXT.__unwind_info: 0x135c8
+  __TEXT.__eh_frame: 0x19e8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x7b50
-  __DATA_CONST.__objc_classlist: 0x15b8
+  __DATA_CONST.__const: 0x7c00
+  __DATA_CONST.__objc_classlist: 0x15c8
   __DATA_CONST.__objc_catlist: 0x1c8
   __DATA_CONST.__objc_protolist: 0x140
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0xf050
+  __DATA_CONST.__objc_selrefs: 0xf1c0
   __DATA_CONST.__objc_protorefs: 0x60
-  __DATA_CONST.__objc_superrefs: 0xfa0
-  __DATA_CONST.__objc_arraydata: 0x12c0
-  __DATA_CONST.__got: 0x2548
-  __AUTH_CONST.__const: 0x63a8
-  __AUTH_CONST.__cfstring: 0x1d500
-  __AUTH_CONST.__objc_const: 0x41a30
+  __DATA_CONST.__objc_superrefs: 0xfa8
+  __DATA_CONST.__objc_arraydata: 0x1328
+  __DATA_CONST.__got: 0x2568
+  __AUTH_CONST.__const: 0x63b0
+  __AUTH_CONST.__cfstring: 0x1dc00
+  __AUTH_CONST.__objc_const: 0x41e88
   __AUTH_CONST.__weak_auth_got: 0x80
-  __AUTH_CONST.__objc_floatobj: 0x2f0
-  __AUTH_CONST.__objc_arrayobj: 0xcf0
+  __AUTH_CONST.__objc_floatobj: 0x300
+  __AUTH_CONST.__objc_arrayobj: 0xd50
   __AUTH_CONST.__objc_doubleobj: 0x490
-  __AUTH_CONST.__objc_intobj: 0x38b8
+  __AUTH_CONST.__objc_intobj: 0x3960
   __AUTH_CONST.__objc_dictobj: 0xc8
-  __AUTH_CONST.__auth_got: 0x2568
-  __AUTH.__objc_data: 0x2f0
-  __AUTH.__data: 0x118
+  __AUTH_CONST.__auth_got: 0x2550
+  __AUTH.__objc_data: 0x190
   __AUTH.__thread_vars: 0x30
   __AUTH.__thread_bss: 0x10
-  __DATA.__objc_ivar: 0x3690
-  __DATA.__data: 0x1efc
-  __DATA.__bss: 0x30d9
+  __DATA.__objc_ivar: 0x36e0
+  __DATA.__data: 0xed0
+  __DATA.__bss: 0x30c9
   __DATA.__common: 0x3c1
-  __DATA_DIRTY.__objc_data: 0xdc28
-  __DATA_DIRTY.__data: 0x2b0
-  __DATA_DIRTY.__bss: 0x758
+  __DATA_DIRTY.__objc_data: 0xde28
+  __DATA_DIRTY.__data: 0x1400
+  __DATA_DIRTY.__bss: 0x780
   __DATA_DIRTY.__common: 0x30
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: C7B5B0AB-779F-3B0D-8AEF-79B22F351146
-  Functions: 16454
-  Symbols:   28100
-  CStrings:  8326
+  UUID: 5ED0DF7A-A629-3D7C-9DD3-8F92EF288AC4
+  Functions: 16554
+  Symbols:   28250
+  CStrings:  8449
 
Symbols:
+ +[MADTextEmbeddingMD10DefaultResource sharedResourceWithComputeUnits:]
+ +[MADTextEmbeddingMD10ExtendedResource extendedContextLength]
+ +[MADTextEmbeddingMD10ExtendedResource sharedResourceWithComputeUnits:]
+ +[MADTextEmbeddingMD10Resource revision]
+ +[MADTextTokenizerMD10Resource sharedResource]
+ +[PHAsset(MediaAnalysisComputeSync) mad_currentComputeSyncMajorVersion]
+ +[PHPhotoLibrary(MediaAnalysis) mad_isInitialAnalysisPass]
+ +[VCPImageBackboneAnalyzer minimumInputDimension]
+ +[VCPMovieAssetWriter assetWriterWithURL:andTrack:andBitrate:withOutputSize:enableAudio:enableStyle:hasStyleApplied:enableTextureStyle:]
+ +[VCPPhotoAnalyzer backboneInputBufferForLowRes:fullRes:isPano:]
+ +[VCPPhotoAnalyzer downscaleWidth:height:majorDimension:]
+ +[VCPPhotoAnalyzer isBufferBelowBackboneMinimum:]
+ +[VCPPhotoAnalyzer maxImageDimension]
+ +[VCPPhotoAnalyzer recordSkippedImageCaptionInAnalysis:]
+ +[VCPVideoTransformerBackbone isMicaCaptionerAvailableForRevision:]
+ -[MADEmbeddingStoreService _isEmbeddingSupportedWithError:]
+ -[MADHKSVClip generativeMetrics]
+ -[MADHKSVClip setGenerativeMetrics:]
+ -[MADHKSVGenerativeMetrics copyWithZone:]
+ -[MADHKSVGenerativeMetrics pccProcessingDurationMilliseconds]
+ -[MADHKSVGenerativeMetrics pccVideoCaptionDurationMilliseconds]
+ -[MADHKSVGenerativeMetrics pccVideoDecodeDurationMilliseconds]
+ -[MADHKSVGenerativeMetrics pccVideoEmbeddingDurationMilliseconds]
+ -[MADHKSVGenerativeMetrics pccVideoGatingDurationMilliseconds]
+ -[MADHKSVGenerativeMetrics setPccProcessingDurationMilliseconds:]
+ -[MADHKSVGenerativeMetrics setPccVideoCaptionDurationMilliseconds:]
+ -[MADHKSVGenerativeMetrics setPccVideoDecodeDurationMilliseconds:]
+ -[MADHKSVGenerativeMetrics setPccVideoEmbeddingDurationMilliseconds:]
+ -[MADHKSVGenerativeMetrics setPccVideoGatingDurationMilliseconds:]
+ -[MADServicePhotosVideoAsset isPhotosAsset]
+ -[MADServiceVideoAsset isPhotosAsset]
+ -[MADServiceVideoSafetyProcessingTask storeSafetyClassificationResults]
+ -[MADSharedTextTokenizer tokenIDsForText:offsets:]
+ -[MADTextEmbeddingMD10Resource calibrationVersion]
+ -[MADTextEmbeddingMD10Resource tokenEmbeddingType]
+ -[MADTextEmbeddingMD10Resource version]
+ -[MADTextTokenizationTask processInput:resource:computeOffsets:tokenIDs:tokenOffsets:error:]
+ -[MADTextTokenizerMD10Resource version]
+ -[MADTextureStyleMetaAnalyzer .cxx_destruct]
+ -[MADTextureStyleMetaAnalyzer initWithRequestAnalyses:formatDescription:]
+ -[MADTextureStyleMetaAnalyzer privateResults]
+ -[MADTextureStyleMetaAnalyzer processMetadataGroup:flags:]
+ -[PHAsset(MediaAnalysisTUProcessing) mad_TUMustUseExpeditedPath]
+ -[PHAsset(MediaAnalysisTUProcessing) mad_hasContentClassificationPassport]
+ -[VCPFullAnalysisURLProcessingTask dealloc]
+ -[VCPHomeKitAnalysisSession processWithVideoFragments:previousAnalysis:captionFrameCount:embeddingOnly:clientPrompt:clientLocale:faceMetadata:captionOverride:decodeTargetMaxResolution:completionHandler:]
+ -[VCPHomeKitAnalysisSession requestGenerativeProcessingWithClipID:previousAnalysis:fragmentTimeRange:embeddingOnly:clientPrompt:clientLocale:completionHandler:]
+ -[VCPHomeMaintenanceTask _runResidentMaintenanceWithResults:error:]
+ -[VCPMediaAnalysisService submitDatabaseRestoreFastPassProcessingWithCompletionHandler:]
+ -[VCPMediaAnalysisService submitPhotosFaceFastPassProcessingForPhotoLibraryURL:withCompletionHandler:]
+ -[VCPMediaAnalysisService submitPhotosSceneFastPassProcessingForPhotoLibraryURL:withCompletionHandler:]
+ -[VCPMediaAnalysisService submitPhotosTUFastPassProcessingForPhotoLibraryURL:withCompletionHandler:]
+ -[VCPMovieAnalyzer initWithPHAsset:withPausedAnalysis:forAnalysisTypes:downloadedResourceURL:]
+ -[VCPMovieAssetWriter addSkinPixelBuffer:withTime:withAttachment:]
+ -[VCPMovieAssetWriter addTextureStyleInfoData:timerange:]
+ -[VCPMovieAssetWriter initWithURL:andTrack:andBitrate:withOutputSize:enableAudio:enableStyle:hasStyleApplied:enableTextureStyle:]
+ -[VCPMovieAssetWriter popSkinSample]
+ -[VCPMovieAssetWriter pushSkinSample:]
+ -[VCPMovieAssetWriter setupSkinTrack]
+ -[VCPVideoInterpolator createMetadataItem:identifier:timerange:]
+ -[VCPVideoInterpolator createSkinTrackDecoder:timerange:]
+ -[VCPVideoInterpolator createTextureStyleInfoMetadata:timerange:]
+ -[VCPVideoInterpolator deserializeMetadata:faceROIs:]
+ -[VCPVideoInterpolator enableTextureStyle]
+ -[VCPVideoInterpolator faceROIRect:fromDictionary:]
+ -[VCPVideoInterpolator findIntraFrameList:into:]
+ -[VCPVideoInterpolator hasIntraFrameAtEndBoundary]
+ -[VCPVideoInterpolator interpolateSkinMap]
+ GCC_except_table249
+ GCC_except_table276
+ GCC_except_table294
+ GCC_except_table303
+ GCC_except_table312
+ GCC_except_table325
+ GCC_except_table328
+ GCC_except_table331
+ GCC_except_table334
+ GCC_except_table337
+ GCC_except_table340
+ GCC_except_table343
+ GCC_except_table346
+ GCC_except_table356
+ GCC_except_table365
+ GCC_except_table374
+ GCC_except_table392
+ GCC_except_table401
+ GCC_except_table410
+ GCC_except_table437
+ GCC_except_table441
+ GCC_except_table444
+ GCC_except_table453
+ GCC_except_table455
+ GCC_except_table462
+ GCC_except_table464
+ GCC_except_table467
+ GCC_except_table470
+ GCC_except_table473
+ GCC_except_table476
+ GCC_except_table480
+ GCC_except_table493
+ GCC_except_table496
+ GCC_except_table499
+ GCC_except_table502
+ GCC_except_table505
+ GCC_except_table508
+ GCC_except_table509
+ GCC_except_table513
+ GCC_except_table516
+ GCC_except_table519
+ GCC_except_table521
+ GCC_except_table522
+ GCC_except_table525
+ GCC_except_table527
+ GCC_except_table528
+ GCC_except_table530
+ GCC_except_table531
+ GCC_except_table534
+ GCC_except_table535
+ GCC_except_table536
+ GCC_except_table538
+ GCC_except_table539
+ GCC_except_table541
+ GCC_except_table542
+ _CMFormatDescriptionGetExtension
+ _MediaAnalysisMetaTSInfoResultsKey
+ _MediaAnalysisMetaTSResultsKey
+ _NSClassFromString
+ _OBJC_CLASS_$_MADTextEmbeddingMD10DefaultResource
+ _OBJC_CLASS_$_MADTextEmbeddingMD10ExtendedResource
+ _OBJC_CLASS_$_MADTextEmbeddingMD10Resource
+ _OBJC_CLASS_$_MADTextTokenizerMD10Resource
+ _OBJC_CLASS_$_MADTextureStyleMetaAnalyzer
+ _OBJC_CLASS_$_PHAssetMediaAnalysisProperties
+ _OBJC_CLASS_$_PNAssetCurationUtilities$loadHelper_x8
+ _OBJC_CLASS_$_PNPersonClusterManager$loadHelper_x8
+ _OBJC_CLASS_$_PNPersonPromoter$loadHelper_x25
+ _OBJC_CLASS_$_PNPersonPromoter$loadHelper_x8
+ _OBJC_CLASS_$_PNPersonPromoter$loadHelper_x8$for$_MADPersonPromoterHasProcessedForLibrary+4
+ _OBJC_IVAR_$_MADHKSVClip._generativeMetrics
+ _OBJC_IVAR_$_MADHKSVGenerativeMetrics._pccProcessingDurationMilliseconds
+ _OBJC_IVAR_$_MADHKSVGenerativeMetrics._pccVideoCaptionDurationMilliseconds
+ _OBJC_IVAR_$_MADHKSVGenerativeMetrics._pccVideoDecodeDurationMilliseconds
+ _OBJC_IVAR_$_MADHKSVGenerativeMetrics._pccVideoEmbeddingDurationMilliseconds
+ _OBJC_IVAR_$_MADHKSVGenerativeMetrics._pccVideoGatingDurationMilliseconds
+ _OBJC_IVAR_$_MADTextureStyleMetaAnalyzer._results
+ _OBJC_IVAR_$_VCPFullAnalysisURLProcessingTask._started
+ _OBJC_IVAR_$_VCPImageBackboneAnalyzer._bridgeEmbeddingVersion
+ _OBJC_IVAR_$_VCPMovieAssetWriter._enableTextureStyle
+ _OBJC_IVAR_$_VCPMovieAssetWriter._skinDequeueSemaphore
+ _OBJC_IVAR_$_VCPMovieAssetWriter._skinEnqueueSemaphore
+ _OBJC_IVAR_$_VCPMovieAssetWriter._skinInput
+ _OBJC_IVAR_$_VCPMovieAssetWriter._skinQueue
+ _OBJC_IVAR_$_VCPMovieAssetWriter._skinsampleQueue
+ _OBJC_IVAR_$_VCPMovieAssetWriter._textureStyleInfoAdaptor
+ _OBJC_IVAR_$_VCPVideoInterpolator._enableTextureStyle
+ _OBJC_IVAR_$_VCPVideoInterpolator._previousTextureStyleMetadata
+ _OBJC_IVAR_$_VCPVideoInterpolator._stylesMetadataInterpolator
+ _OBJC_IVAR_$_VCPVideoInterpolator._textureStyleMetadata
+ _OBJC_IVAR_$_VCPVideoInterpolator._videoOutputTimeline
+ _OBJC_METACLASS_$_MADTextEmbeddingMD10DefaultResource
+ _OBJC_METACLASS_$_MADTextEmbeddingMD10ExtendedResource
+ _OBJC_METACLASS_$_MADTextEmbeddingMD10Resource
+ _OBJC_METACLASS_$_MADTextTokenizerMD10Resource
+ _OBJC_METACLASS_$_MADTextureStyleMetaAnalyzer
+ _PNPersonPromoterVersion$loadHelper_x8
+ _VCPAnalyticsField17246HKSVProcessingConsecutiveIndex
+ _VCPAnalyticsField17246HKSVProcessingCountPreviousRequestsPendingWhenAdmitted
+ _VCPAnalyticsField17246HKSVProcessingDidGlobalLastClipIDMismatchPredecessor
+ _VCPAnalyticsField17246HKSVProcessingDidLapseConsecutiveWindow
+ _VCPAnalyticsField17246HKSVProcessingFragmentTotalDurationMilliseconds
+ _VCPAnalyticsField17246HKSVProcessingPendingPredecessorElapsedMilliseconds
+ _VCPAnalyticsField17246HKSVProcessingPreviousConsecutiveStatus
+ _VCPAnalyticsField17246HKSVProcessingPreviousOSStatus
+ _VCPAnalyticsField17246HKSVProcessingRetryCount
+ _VCPAnalyticsField17246HKSVProcessingRetryDelayBucket
+ _VCPAnalyticsFieldNumberOfAssetsThumbnailSufficient
+ _VCPAnalyticsFieldNumberOfAssetsThumbnailTooSmall
+ _VCPAnalyticsFieldTimeFetchingFullInSeconds
+ _VCPAnalyticsFieldTimeFetchingGatingInSeconds
+ _VCPAnalyticsFieldTimePreparingFullInSeconds
+ _VCPAnalyticsFieldTimePreparingGatingInSeconds
+ _VCPAnalyticsFieldTimePublishingFullInSeconds
+ _VCPAnalyticsFieldTimePublishingGatingInSeconds
+ __OBJC_$_CLASS_METHODS_MADTextEmbeddingMD10DefaultResource
+ __OBJC_$_CLASS_METHODS_MADTextEmbeddingMD10ExtendedResource
+ __OBJC_$_CLASS_METHODS_MADTextEmbeddingMD10Resource
+ __OBJC_$_CLASS_METHODS_MADTextTokenizerMD10Resource
+ __OBJC_$_INSTANCE_METHODS_MADTextEmbeddingMD10Resource
+ __OBJC_$_INSTANCE_METHODS_MADTextTokenizerMD10Resource
+ __OBJC_$_INSTANCE_METHODS_MADTextureStyleMetaAnalyzer
+ __OBJC_$_INSTANCE_VARIABLES_MADTextureStyleMetaAnalyzer
+ __OBJC_CLASS_RO_$_MADTextEmbeddingMD10DefaultResource
+ __OBJC_CLASS_RO_$_MADTextEmbeddingMD10ExtendedResource
+ __OBJC_CLASS_RO_$_MADTextEmbeddingMD10Resource
+ __OBJC_CLASS_RO_$_MADTextTokenizerMD10Resource
+ __OBJC_CLASS_RO_$_MADTextureStyleMetaAnalyzer
+ __OBJC_METACLASS_RO_$_MADTextEmbeddingMD10DefaultResource
+ __OBJC_METACLASS_RO_$_MADTextEmbeddingMD10ExtendedResource
+ __OBJC_METACLASS_RO_$_MADTextEmbeddingMD10Resource
+ __OBJC_METACLASS_RO_$_MADTextTokenizerMD10Resource
+ __OBJC_METACLASS_RO_$_MADTextureStyleMetaAnalyzer
+ __ZL17shapeElementCountP7NSArrayIP8NSNumberE
+ __ZN5Darts15DoubleArrayImplIvvivE10copy_arrayEPKvm
+ __ZNK5Darts15DoubleArrayImplIvvivE8validateEi
+ __ZNKSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEE11target_typeEv
+ __ZNKSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEE6targetERKSt9type_info
+ __ZNKSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEE7__cloneEPNS0_6__baseISH_EE
+ __ZNKSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEE7__cloneEv
+ __ZNKSt3__18functionIFvNS_17basic_string_viewIcNS_11char_traitsIcEEEEPNS_6vectorINS_4pairIS4_iEENS_9allocatorIS7_EEEEiEEclES4_SB_i
+ __ZNSt3__110__function12__value_funcIFvNS_17basic_string_viewIcNS_11char_traitsIcEEEEPNS_6vectorINS_4pairIS5_iEENS_9allocatorIS8_EEEEiEE4swapB9fqe220106ERSE_
+ __ZNSt3__110__function12__value_funcIFvNS_17basic_string_viewIcNS_11char_traitsIcEEEEPNS_6vectorINS_4pairIS5_iEENS_9allocatorIS8_EEEEiEED2B9fqe220106Ev
+ __ZNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEE18destroy_deallocateEv
+ __ZNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEE7destroyEv
+ __ZNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEED0Ev
+ __ZNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEED1Ev
+ __ZNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEEclEOS8_OSG_Oi
+ __ZTINSt3__110__function6__baseIFvNS_17basic_string_viewIcNS_11char_traitsIcEEEEPNS_6vectorINS_4pairIS5_iEENS_9allocatorIS8_EEEEiEEE
+ __ZTINSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEEE
+ __ZTSNSt3__110__function6__baseIFvNS_17basic_string_viewIcNS_11char_traitsIcEEEEPNS_6vectorINS_4pairIS5_iEENS_9allocatorIS8_EEEEiEEE
+ __ZTSNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEEE
+ __ZTVNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEiEEE
+ __ZZ47+[VCPFreeFormSearch getMaxSimilarityDiffFor1UP]E17maxSimilarityDiff
+ __ZZ58+[PHPhotoLibrary(MediaAnalysis) mad_isInitialAnalysisPass]E21isInitialAnalysisPass
+ __ZZ58+[PHPhotoLibrary(MediaAnalysis) mad_isInitialAnalysisPass]E4once
+ __ZZ71+[PHAsset(MediaAnalysisComputeSync) mad_currentComputeSyncMajorVersion]E12majorVersion
+ __ZZ71+[PHAsset(MediaAnalysisComputeSync) mad_currentComputeSyncMajorVersion]E4once
+ ___100-[VCPMediaAnalysisService submitPhotosTUFastPassProcessingForPhotoLibraryURL:withCompletionHandler:]_block_invoke
+ ___100-[VCPMediaAnalysisService submitPhotosTUFastPassProcessingForPhotoLibraryURL:withCompletionHandler:]_block_invoke_2
+ ___102-[VCPMediaAnalysisService submitPhotosFaceFastPassProcessingForPhotoLibraryURL:withCompletionHandler:]_block_invoke
+ ___102-[VCPMediaAnalysisService submitPhotosFaceFastPassProcessingForPhotoLibraryURL:withCompletionHandler:]_block_invoke_2
+ ___103-[VCPMediaAnalysisService submitPhotosSceneFastPassProcessingForPhotoLibraryURL:withCompletionHandler:]_block_invoke
+ ___103-[VCPMediaAnalysisService submitPhotosSceneFastPassProcessingForPhotoLibraryURL:withCompletionHandler:]_block_invoke_2
+ ___160-[VCPHomeKitAnalysisSession requestGenerativeProcessingWithClipID:previousAnalysis:fragmentTimeRange:embeddingOnly:clientPrompt:clientLocale:completionHandler:]_block_invoke
+ ___160-[VCPHomeKitAnalysisSession requestGenerativeProcessingWithClipID:previousAnalysis:fragmentTimeRange:embeddingOnly:clientPrompt:clientLocale:completionHandler:]_block_invoke_2
+ ___160-[VCPHomeKitAnalysisSession requestGenerativeProcessingWithClipID:previousAnalysis:fragmentTimeRange:embeddingOnly:clientPrompt:clientLocale:completionHandler:]_block_invoke_3
+ ___203-[VCPHomeKitAnalysisSession processWithVideoFragments:previousAnalysis:captionFrameCount:embeddingOnly:clientPrompt:clientLocale:faceMetadata:captionOverride:decodeTargetMaxResolution:completionHandler:]_block_invoke
+ ___203-[VCPHomeKitAnalysisSession processWithVideoFragments:previousAnalysis:captionFrameCount:embeddingOnly:clientPrompt:clientLocale:faceMetadata:captionOverride:decodeTargetMaxResolution:completionHandler:]_block_invoke_2
+ ___46+[MADTextTokenizerMD10Resource sharedResource]_block_invoke
+ ___50-[MADSharedTextTokenizer tokenIDsForText:offsets:]_block_invoke
+ ___58+[PHPhotoLibrary(MediaAnalysis) mad_isInitialAnalysisPass]_block_invoke
+ ___67-[VCPHomeMaintenanceTask _runResidentMaintenanceWithResults:error:]_block_invoke
+ ___70+[MADTextEmbeddingMD10DefaultResource sharedResourceWithComputeUnits:]_block_invoke
+ ___71+[MADTextEmbeddingMD10ExtendedResource sharedResourceWithComputeUnits:]_block_invoke
+ ___71+[PHAsset(MediaAnalysisComputeSync) mad_currentComputeSyncMajorVersion]_block_invoke
+ ___88-[VCPMediaAnalysisService submitDatabaseRestoreFastPassProcessingWithCompletionHandler:]_block_invoke
+ ___88-[VCPMediaAnalysisService submitDatabaseRestoreFastPassProcessingWithCompletionHandler:]_block_invoke_2
+ ___block_descriptor_105_ea8_32s40s48s56s64s72s80s88bs_e5_v8?0ls32l8s88l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___block_descriptor_129_ea8_32s40s48s56s64s72bs_e5_v8?0ls32l8s72l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_32_e35_"MADTextTokenizerMD10Resource"8?0l
+ ___block_descriptor_40_e42_"MADTextEmbeddingMD10DefaultResource"8?0l
+ ___block_descriptor_40_e43_"MADTextEmbeddingMD10ExtendedResource"8?0l
+ ___block_descriptor_48_ea8_32s40bs_e17_v16?0"NSError"8ls32l8s40l8
+ ___block_descriptor_64_ea8_32s40s48r56r_e34_v24?0"NSDictionary"8"NSError"16ls32l8r48l8r56l8s40l8
+ ___block_descriptor_64_ea8_32s40s48r56r_e5_v8?0ls32l8s40l8r48l8r56l8
+ ___block_descriptor_65_ea8_32s40bs48r_e5_i8?0lr48l8s40l8s32l8
+ _dlopenHelper$PhotosIntelligence
+ _dlopenHelperFlag$PhotosIntelligence
+ _kCMITextureStylesPersonInputDataKey_faceID
+ _kCMITextureStylesPersonInputDataKey_faceROI
+ _kVTCompressionPropertyKey_MaximumRealTimeFrameRate
+ _kVTProfileLevel_HEVC_Monochrome_AutoLevel
+ _symbolic _____Sg So11CVBufferRefa
+ _symbolic _____y_____SgG s23_ContiguousArrayStorageC So11CVBufferRefa
- +[MADTextEmbeddingMD8SafariDefaultResource sharedResourceWithComputeUnits:]
- +[MADTextEmbeddingMD8SafariExtendedResource extendedContextLength]
- +[MADTextEmbeddingMD8SafariExtendedResource sharedResourceWithComputeUnits:]
- +[MADTextEmbeddingMD8SafariResource revision]
- +[PHAssetResourceManager(MediaAnalysis) vcp_inMemoryDownload:withTaskID:toData:cancel:]
- +[VCPHomeKitAnalysisSession requestHistogramCalculationForPixelBuffer:normalizedBoundingBox:error:]
- +[VCPHomeKitAnalysisSession sessionWithProperties:andResultsHandler:]
- +[VCPMovieAssetWriter assetWriterWithURL:andTrack:andBitrate:withOutputSize:enableAudio:enableStyle:hasStyleApplied:]
- -[MADServiceVideoSafetyProcessingTask storeSafetyClassificationResultsForSharedAsset]
- -[MADTextEmbeddingMD8SafariResource tokenEmbeddingType]
- -[MADTextEmbeddingMD8SafariResource version]
- -[MADTextTokenizationTask processInput:resource:tokenIDs:error:]
- -[VCPHomeKitAnalysisSession processWithVideoAnalyzerFragmentResult:completionHandler:]
- -[VCPHomeKitAnalysisSession processWithVideoFragments:previousAnalysis:captionFrameCount:embeddingOnly:clientPrompt:clientLocale:faceMetadata:completionHandler:]
- -[VCPHomeKitAnalysisSession requestGenerativeProcessingWithClipID:previousAnalysis:fragmentSequenceRange:embeddingOnly:clientPrompt:completionHandler:]
- -[VCPHomeKitAnalysisSession requestGenerativeProcessingWithPreviousAnalysis:fragmentRange:embeddingOnly:clientPrompt:completionHandler:]
- -[VCPMADResourceManager reserveBudgetNormalized:]
- -[VCPMovieAssetWriter initWithURL:andTrack:andBitrate:withOutputSize:enableAudio:enableStyle:hasStyleApplied:]
- -[VCPVideoInterpolator deserializeMetadata:]
- -[VCPVideoInterpolator findIntraFrameList:]
- GCC_except_table265
- GCC_except_table271
- GCC_except_table282
- GCC_except_table300
- GCC_except_table309
- GCC_except_table326
- GCC_except_table327
- GCC_except_table332
- GCC_except_table336
- GCC_except_table341
- GCC_except_table344
- GCC_except_table345
- GCC_except_table353
- GCC_except_table362
- GCC_except_table371
- GCC_except_table389
- GCC_except_table398
- GCC_except_table407
- GCC_except_table416
- GCC_except_table439
- GCC_except_table445
- GCC_except_table448
- GCC_except_table449
- GCC_except_table451
- GCC_except_table454
- GCC_except_table457
- GCC_except_table460
- GCC_except_table465
- GCC_except_table466
- GCC_except_table468
- GCC_except_table477
- GCC_except_table482
- GCC_except_table485
- GCC_except_table486
- GCC_except_table488
- GCC_except_table494
- GCC_except_table497
- GCC_except_table503
- GCC_except_table504
- GCC_except_table515
- GCC_except_table517
- _OBJC_CLASS_$_MADSafariTextEmbeddingAdapter
- _OBJC_CLASS_$_MADTextEmbeddingMD8SafariDefaultResource
- _OBJC_CLASS_$_MADTextEmbeddingMD8SafariExtendedResource
- _OBJC_CLASS_$_MADTextEmbeddingMD8SafariResource
- _OBJC_IVAR_$_MADSharedTextEncoder._safariAdapter
- _OBJC_METACLASS_$_MADTextEmbeddingMD8SafariDefaultResource
- _OBJC_METACLASS_$_MADTextEmbeddingMD8SafariExtendedResource
- _OBJC_METACLASS_$_MADTextEmbeddingMD8SafariResource
- __OBJC_$_CLASS_METHODS_MADTextEmbeddingMD8SafariDefaultResource
- __OBJC_$_CLASS_METHODS_MADTextEmbeddingMD8SafariExtendedResource
- __OBJC_$_CLASS_METHODS_MADTextEmbeddingMD8SafariResource
- __OBJC_$_INSTANCE_METHODS_MADTextEmbeddingMD8SafariResource
- __OBJC_CLASS_RO_$_MADTextEmbeddingMD8SafariDefaultResource
- __OBJC_CLASS_RO_$_MADTextEmbeddingMD8SafariExtendedResource
- __OBJC_CLASS_RO_$_MADTextEmbeddingMD8SafariResource
- __OBJC_METACLASS_RO_$_MADTextEmbeddingMD8SafariDefaultResource
- __OBJC_METACLASS_RO_$_MADTextEmbeddingMD8SafariExtendedResource
- __OBJC_METACLASS_RO_$_MADTextEmbeddingMD8SafariResource
- __ZNKSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEE11target_typeEv
- __ZNKSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEE6targetERKSt9type_info
- __ZNKSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEE7__cloneEPNS0_6__baseISH_EE
- __ZNKSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEE7__cloneEv
- __ZNKSt3__18functionIFvNS_17basic_string_viewIcNS_11char_traitsIcEEEEPNS_6vectorINS_4pairIS4_iEENS_9allocatorIS7_EEEEEEclES4_SB_
- __ZNSt3__110__function12__value_funcIFvNS_17basic_string_viewIcNS_11char_traitsIcEEEEPNS_6vectorINS_4pairIS5_iEENS_9allocatorIS8_EEEEEE4swapB9fqe220106ERSE_
- __ZNSt3__110__function12__value_funcIFvNS_17basic_string_viewIcNS_11char_traitsIcEEEEPNS_6vectorINS_4pairIS5_iEENS_9allocatorIS8_EEEEEED2B9fqe220106Ev
- __ZNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEE18destroy_deallocateEv
- __ZNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEE7destroyEv
- __ZNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEED0Ev
- __ZNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEED1Ev
- __ZNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEEclEOS8_OSG_
- __ZTINSt3__110__function6__baseIFvNS_17basic_string_viewIcNS_11char_traitsIcEEEEPNS_6vectorINS_4pairIS5_iEENS_9allocatorIS8_EEEEEEE
- __ZTINSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEEE
- __ZTSNSt3__110__function6__baseIFvNS_17basic_string_viewIcNS_11char_traitsIcEEEEPNS_6vectorINS_4pairIS5_iEENS_9allocatorIS8_EEEEEEE
- __ZTSNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEEE
- __ZTVNSt3__110__function6__funcIZNK13sentencepiece3bpe5Model12SampleEncodeENS_17basic_string_viewIcNS_11char_traitsIcEEEEfE3$_0FvS8_PNS_6vectorINS_4pairIS8_iEENS_9allocatorISC_EEEEEEE
- ___161-[VCPHomeKitAnalysisSession processWithVideoFragments:previousAnalysis:captionFrameCount:embeddingOnly:clientPrompt:clientLocale:faceMetadata:completionHandler:]_block_invoke
- ___161-[VCPHomeKitAnalysisSession processWithVideoFragments:previousAnalysis:captionFrameCount:embeddingOnly:clientPrompt:clientLocale:faceMetadata:completionHandler:]_block_invoke_2
- ___29-[VCPHomeMaintenanceTask run]_block_invoke
- ___69+[VCPHomeKitAnalysisSession sessionWithProperties:andResultsHandler:]_block_invoke
- ___75+[MADTextEmbeddingMD8SafariDefaultResource sharedResourceWithComputeUnits:]_block_invoke
- ___76+[MADTextEmbeddingMD8SafariExtendedResource sharedResourceWithComputeUnits:]_block_invoke
- ___87+[PHAssetResourceManager(MediaAnalysis) vcp_inMemoryDownload:withTaskID:toData:cancel:]_block_invoke
- ___block_descriptor_40_e47_"MADTextEmbeddingMD8SafariDefaultResource"8?0l
- ___block_descriptor_40_e48_"MADTextEmbeddingMD8SafariExtendedResource"8?0l
- ___block_descriptor_40_e8_32s_e16_v16?0"NSData"8ls32l8
- ___block_descriptor_40_e8_32s_e8_v16?0d8ls32l8
- ___block_descriptor_48_ea8_32s40bs_e62_v32?0"MADHKSVClip"8"MADHKSVGenerativeMetrics"16"NSError"24ls32l8s40l8
- ___block_descriptor_64_e8_32s40s_e17_v16?0"NSError"8ls32l8s40l8
- ___block_descriptor_64_ea8_32s40bs48r56c22_ZTS2CFIP10__CVBufferE_e5_i8?0l
- ___block_descriptor_64_ea8_32s40s48s56bs_e5_v8?0ls56l8s32l8s40l8s48l8
- ___block_descriptor_72_ea8_32s40s48r56r64r_e34_v24?0"NSDictionary"8"NSError"16ls32l8s40l8r48l8r56l8r64l8
- ___block_descriptor_93_ea8_32s40s48s56s64s72s80bs_e5_v8?0ls32l8s80l8s40l8s48l8s56l8s64l8s72l8
CStrings:
+ "!pieces_blob.empty()"
+ "%@ %s Home Maintenance task (%d)"
+ "%@ HomeAI submit returned invalid task ID"
+ "%@ HomeAI subtask (%d) canceled"
+ "%@ HomeAI subtask (%d) did not complete within %.0fs; deferring"
+ "(piece_offsets_[i]) < (pieces_blob.size())"
+ "(pieces_blob.back()) == ('\\0')"
+ "(unk_id_) < (GetPieceSize())"
+ "(unk_id_) >= (0)"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/src/mmap_model_proto.cc"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1161: exception: failed to insert key: negative value"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1163: exception: failed to insert key: zero-length key"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1177: exception: failed to insert key: invalid null character"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1182: exception: failed to insert key: wrong key order"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1394: exception: failed to modify unit: too large offset"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1730: exception: failed to build double-array: invalid null character"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1732: exception: failed to build double-array: negative value"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1747: exception: failed to build double-array: wrong key order"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:798: exception: failed to resize pool: std::bad_alloc"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:914: exception: failed to build rank index: std::bad_alloc"
+ "/System/Library/PrivateFrameworks/PhotosIntelligence.framework/PhotosIntelligence"
+ "@\"MADTextEmbeddingMD10DefaultResource\"8@?0"
+ "@\"MADTextEmbeddingMD10ExtendedResource\"8@?0"
+ "@\"MADTextTokenizerMD10Resource\"8@?0"
+ "CMIStylesMetadataInterpolator"
+ "CSUTokenizer_tokenIDsAndOffsetMappingForText"
+ "Canceling"
+ "Compute sync major version: %d"
+ "ConsecutiveIndex"
+ "CountPreviousRequestsPendingWhenAdmitted"
+ "DidGlobalLastClipIDMismatchPredecessor"
+ "DidLapseConsecutiveWindow"
+ "Expected %lu query embeddings, received %lu"
+ "Expected %lu visual search results, received %lu"
+ "Failed to append texturestyle-info at %.6f"
+ "Failed to create skin map decoder"
+ "Failed to create skin map writer input"
+ "Failed to create the text encoder"
+ "Failed to generate MADImageEmbeddingResult: expected shape %@ (%lu fp16 elements), got %lu elements"
+ "Failed to populate the composition from the original asset (%@)"
+ "Failed to prewarm text encoder; unsupported version (%d)"
+ "Failed to prewarm text tokenizer; unsupported version (%d)"
+ "Failed to splice the skin map segment (%@)"
+ "Failed to start FRC session for the skin map at usage %ld"
+ "FragmentTotalDurationMilliseconds"
+ "Interpolated facebox %u has no usable faceROI, keys %@"
+ "Library understanding - isBridgeVersionCompatible is temporarily set to YES for MD8 bridge with MD10 enabled <rdar://186037930>"
+ "MADInterpolatedFaceROIs"
+ "MetaTSInfoResults"
+ "MetaTSResults"
+ "Missing query embedding data"
+ "Missing texture style metadata"
+ "Missing video track (processed %lu, composition %lu)"
+ "No recorded video output timeline to follow"
+ "No skin map track on a texture styled asset"
+ "No skin map track to interpolate on a texture styled asset"
+ "No skin map writer input to append to"
+ "No texturestyle-info track to append to"
+ "Number of frames inconsistent with texture style metadata"
+ "NumberOfAssetsThumbnailSufficient"
+ "NumberOfAssetsThumbnailTooSmall"
+ "Offset output not supported for multi-segment input"
+ "PCC processing duration"
+ "PCC video caption duration"
+ "PCC video decode duration"
+ "PCC video embedding duration"
+ "PCC video gating duration"
+ "PendingPredecessorElapsedMilliseconds"
+ "PreviousConsecutiveStatus"
+ "PreviousOSStatus"
+ "RetryCount"
+ "RetryDelayBucket"
+ "Safety only supported for MD5-MD10"
+ "SearchUnifiedEmbeddingMD10"
+ "Skin interpolation returned %lu frames for %lu expected between anchors %lu and %lu (%@)"
+ "Skin map %.0fx%.0f has no FRC usage"
+ "Skin map frame count does not match the video track timeline"
+ "Skin map ran out of samples at timeline entry %lu of %lu"
+ "Skin map sample %lu carries no image buffer"
+ "Skin map segment 1 is %.4f but video is %.4f"
+ "Skin map through the processed segment is %.4f but video is %.4f"
+ "Skin map track has %lu format descriptions"
+ "Styles metadata interpolation returned %lu results for %lu inserted frames over the gap at %.6f, payloads %@"
+ "Styles metadata interpolation returned no SmartStyle coefficients"
+ "Texture style enabled but the skin map is missing (processed %d, composition %d, original %d)"
+ "Texture style enabled but the texturestyle-info track is missing (processed %d, composition %d, original %d)"
+ "The trie of the pieces is invalid."
+ "The trie of the reserved ids is invalid."
+ "TimeFetchingFullInSeconds"
+ "TimeFetchingGatingInSeconds"
+ "TimePreparingFullInSeconds"
+ "TimePreparingGatingInSeconds"
+ "TimePublishingFullInSeconds"
+ "TimePublishingGatingInSeconds"
+ "Timing out on"
+ "Tokenization failed to produce offsets"
+ "Tokenization produced unexpected offset count"
+ "Unsupported embedding version (%d)"
+ "Unsupported tokenizer version (%d)"
+ "VCPMADImageEmbeddingTask expected shape %@ (%lu fp16 elements) but got %lu elements"
+ "Video output timeline has %lu entries for %lu insertion points"
+ "[%@] Analysis was never executed"
+ "[%@] Configuring typeNFrameCountThreshold: %u, typeGFrameCountThreshold: %u,            typeVFrameCountThreshold: %u"
+ "[%@] Failed to obtain analysis result for Photos asset."
+ "[%@] Invalid configuration, goreFrameCountThreshold must be > 0"
+ "[%@] Invalid configuration, violentFrameCountThreshold must be > 0"
+ "[%@][MOCForPath] Failed to create persistent store coordinator for path %@"
+ "[ComputeSyncPayload][%@] Asset already at target version %d.%d, skip re-generating payload"
+ "[ComputeSyncPayload][%@] No payload for target stage None"
+ "[FRC] Failed to end the skin map FRC session"
+ "[FRC] Failed to read the sync samples of track %d"
+ "[FRC] Skin inserted frame %lu of pair %lu at %.6f, video track used %.6f"
+ "[FRC] Skin map encoding aborted"
+ "[FRC] Skin map encoding failed"
+ "[FRC] Skin map encoding finished"
+ "[FRC] Skipping asset: CMIStylesMetadataInterpolator %s"
+ "[FRC] Skipping asset: texturestyle-info without a style or a skin map"
+ "[ImageCaption] no MiCa captioner for backbone revision %d; skipping image caption"
+ "[MADCD|Asset] Failed to find asset with object id that matches %@"
+ "[MADEmbeddingStoreService] Embedding is unsupported on this device"
+ "[MediaAnalysis] Error connecting to submit FastPass Face BGST service"
+ "[MediaAnalysis] Error connecting to submit FastPass Scene BGST service"
+ "[MediaAnalysis] Error connecting to submit FastPass TU BGST service"
+ "[MediaAnalysis] Error connecting to submit database restore FastPass BGST service"
+ "[MediaAnalysis] Submit FastPass Face BGST %d has completed"
+ "[MediaAnalysis] Submit FastPass Scene BGST %d has completed"
+ "[MediaAnalysis] Submit FastPass TU BGST %d has completed"
+ "[MediaAnalysis] Submit database restore FastPass BGST %d has completed"
+ "[MediaAnalysis] [MADTextureStyleMetaAnalyzer] Read %lu texture style info samples"
+ "[MediaAnalysis] [MADTextureStyleMetaAnalyzer] Texture style item carries no value"
+ "[ResourceManager] Request to activate nil resource; ignoring"
+ "[VCPPhotoAnalyzer] Downscaled buffer %zux%zu is below the backbone minimum %d; using the full-resolution buffer"
+ "[VCPPhotoAnalyzer] Image embedding skipped, buffer %zux%zu is below the backbone minimum %d"
+ "[VCPPhotoAnalyzer] MiCa caption skipped, buffer is below the backbone minimum"
+ "[VideoCaption] no CSU MiCa video captioner for backbone revision %d"
+ "[VideoCaption] no MiCa captioner for backbone revision %d; skipping video caption"
+ "anchor"
+ "class not found"
+ "com.apple.mediaanalysisd.movieassetwriter.mediaDataRequest.skinEncoding"
+ "currentAnalysisMajorVersion"
+ "faceROIs"
+ "generativeMetrics"
+ "has no initialiser"
+ "has no interpolation method"
+ "inserted"
+ "interpolateStylesMetadataFromStartFrameMetadataDict:startFrameTime:endFrameMetadataDict:endFrameTime:frameTimesToInterpolate:"
+ "mdta/com.apple.quicktime.texturestyle-info"
+ "mubb_md10"
+ "pccProcessingDurationMilliseconds"
+ "pccVideoCaptionDurationMilliseconds"
+ "pccVideoDecodeDurationMilliseconds"
+ "pccVideoEmbeddingDurationMilliseconds"
+ "pccVideoGatingDurationMilliseconds"
+ "pieces_.validate(GetPieceSize())"
+ "precompiled_charsmap is invalid."
+ "reserved_id_map_.validate(GetPieceSize())"
+ "smartStyleMetadata"
+ "textureStyleMetadata"
- "%@ Canceling Home Maintenance task (%d)"
- "(num_nodes) < (trie_results.size())"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1111: exception: failed to insert key: negative value"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1113: exception: failed to insert key: zero-length key"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1127: exception: failed to insert key: invalid null character"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1132: exception: failed to insert key: wrong key order"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1344: exception: failed to modify unit: too large offset"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1680: exception: failed to build double-array: invalid null character"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1682: exception: failed to build double-array: negative value"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:1697: exception: failed to build double-array: wrong key order"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:748: exception: failed to resize pool: std::bad_alloc"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/SentencePiece/third_party/darts_clone/darts.h:864: exception: failed to build rank index: std::bad_alloc"
- "@\"MADTextEmbeddingMD8SafariDefaultResource\"8@?0"
- "@\"MADTextEmbeddingMD8SafariExtendedResource\"8@?0"
- "Attempt to download resource: %@"
- "Cancelling download (ID:%d)"
- "Download resource timed-out (ID:%d)"
- "Failed to create Safari text embedding adapter"
- "Failed to generate MADImageEmbeddingResult"
- "MD8 encoder did not produce spatial_embed for Safari adapter"
- "Requesting in-process PCC processing is disabled"
- "Safari adapter inference failed (%d)"
- "Safety only supported for MD5-MD8"
- "SearchUnifiedEmbeddingMD8"
- "[%@] Configuring sensitiveFrameCountThreshold: %u"
- "[%@] Download progress: %.2f"
- "[%@] Failed to obtain analysis result for shared Photos asset."
- "[ComputeSyncPayload][%@] Asset already at target stage %d, skip re-generating payload"
- "[HomeKit] Failed to create MADHistogramCalculator"
- "[HomeKit] Failed to create histogram calculator"
- "[HomeKit] Histogram calculation completed successfully"
- "[HomeKit] Histogram calculation failed: %@"
- "[HomeKit] Received request to calculate histogram"
- "[HomeKit] Requesting in-process PCC processing is disabled"
- "v32@?0@\"MADHKSVClip\"8@\"MADHKSVGenerativeMetrics\"16@\"NSError\"24"
```
