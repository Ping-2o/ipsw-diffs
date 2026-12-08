## PhotosFormats

> `/System/Library/PrivateFrameworks/PhotosFormats.framework/PhotosFormats`

```diff

-912.0.235.0.0
-  __TEXT.__text: 0xde05c
-  __TEXT.__objc_methlist: 0xcfc0
-  __TEXT.__const: 0x33a0
+922.0.105.0.0
+  __TEXT.__text: 0xe05c8
+  __TEXT.__objc_methlist: 0xd220
+  __TEXT.__const: 0x3388
   __TEXT.__dlopen_cstrs: 0x1b7
-  __TEXT.__cstring: 0xe147
+  __TEXT.__cstring: 0xe1f7
   __TEXT.__constg_swiftt: 0xa0
   __TEXT.__swift5_typeref: 0xeb
   __TEXT.__swift5_reflstr: 0x162
   __TEXT.__swift5_fieldmd: 0xf4
   __TEXT.__swift5_proto: 0x2c
   __TEXT.__swift5_types: 0x10
-  __TEXT.__gcc_except_tab: 0x2da4
-  __TEXT.__oslogstring: 0x7954
+  __TEXT.__gcc_except_tab: 0x2e1c
+  __TEXT.__oslogstring: 0x7c8e
   __TEXT.__ustring: 0x44
-  __TEXT.__unwind_info: 0x3580
+  __TEXT.__unwind_info: 0x35e0
   __TEXT.__eh_frame: 0x380
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2b18
-  __DATA_CONST.__objc_classlist: 0x590
+  __DATA_CONST.__const: 0x2b20
+  __DATA_CONST.__objc_classlist: 0x5a0
   __DATA_CONST.__objc_protolist: 0x110
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0x64f0
+  __DATA_CONST.__objc_selrefs: 0x6580
   __DATA_CONST.__objc_protorefs: 0x10
-  __DATA_CONST.__objc_superrefs: 0x3c0
+  __DATA_CONST.__objc_superrefs: 0x3d0
   __DATA_CONST.__objc_arraydata: 0x800
-  __DATA_CONST.__got: 0x17a0
+  __DATA_CONST.__got: 0x17f8
   __AUTH_CONST.__const: 0x1da8
-  __AUTH_CONST.__cfstring: 0xcc80
-  __AUTH_CONST.__objc_const: 0x15380
+  __AUTH_CONST.__cfstring: 0xcd00
+  __AUTH_CONST.__objc_const: 0x156d8
   __AUTH_CONST.__weak_auth_got: 0x20
-  __AUTH_CONST.__objc_intobj: 0x900
+  __AUTH_CONST.__objc_intobj: 0x918
   __AUTH_CONST.__objc_arrayobj: 0x348
   __AUTH_CONST.__objc_doubleobj: 0x1b0
   __AUTH_CONST.__objc_dictobj: 0x208
-  __AUTH_CONST.__auth_got: 0x10e8
-  __AUTH.__objc_data: 0x7a0
-  __AUTH.__data: 0xd0
-  __DATA.__objc_ivar: 0xd8c
-  __DATA.__data: 0xe58
-  __DATA.__bss: 0x1270
+  __AUTH_CONST.__auth_got: 0x10f8
+  __DATA.__objc_ivar: 0xdb4
+  __DATA.__data: 0xd0
+  __DATA.__bss: 0x1208
   __DATA.__common: 0x8
-  __DATA_DIRTY.__objc_data: 0x3020
-  __DATA_DIRTY.__bss: 0x858
+  __DATA_DIRTY.__objc_data: 0x3860
+  __DATA_DIRTY.__data: 0xe58
+  __DATA_DIRTY.__bss: 0x7e8
   __DATA_DIRTY.__common: 0x8
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 5090
-  Symbols:   9739
-  CStrings:  2616
+  Functions: 5145
+  Symbols:   9833
+  CStrings:  2632
 
Symbols:
+ +[PFContentProvenanceEmbeddedImageWriter outputContentTypeForRegularImageContentType:]
+ +[PFImageMetadataChangePolicySetStarRating policyWithStarRating:]
+ +[PFImageMetadataChangePolicySetStarRating supportsSecureCoding]
+ +[PFImageMetadataChangePolicySetTitle policyWithTitle:]
+ +[PFImageMetadataChangePolicySetTitle supportsSecureCoding]
+ +[PFPosterEditConfiguration(DisplayFraming) editConfiguration:forDisplayContext:editConfigurationsPerDisplayContext:]
+ +[PFSharingUtilities addStarRating:toAVMetadata:]
+ +[PFSharingUtilities addTitle:toAVMetadata:]
+ -[PFAssetBundle setStarRating:]
+ -[PFAssetBundle starRating]
+ -[PFContentProvenanceProcessedImageInfo certificateChainDERData]
+ -[PFContentProvenanceProcessedImageInfo setCertificateChainDERData:]
+ -[PFImageMetadataBuilder setStarRating:]
+ -[PFImageMetadataChangePolicySetStarRating .cxx_destruct]
+ -[PFImageMetadataChangePolicySetStarRating encodeWithCoder:]
+ -[PFImageMetadataChangePolicySetStarRating initWithCoder:]
+ -[PFImageMetadataChangePolicySetStarRating metadataNeedsProcessing:]
+ -[PFImageMetadataChangePolicySetStarRating processMetadata:]
+ -[PFImageMetadataChangePolicySetStarRating setStarRating:]
+ -[PFImageMetadataChangePolicySetStarRating starRating]
+ -[PFImageMetadataChangePolicySetTitle .cxx_destruct]
+ -[PFImageMetadataChangePolicySetTitle encodeWithCoder:]
+ -[PFImageMetadataChangePolicySetTitle initWithCoder:]
+ -[PFImageMetadataChangePolicySetTitle metadataNeedsProcessing:]
+ -[PFImageMetadataChangePolicySetTitle processMetadata:]
+ -[PFImageMetadataChangePolicySetTitle setTitle:]
+ -[PFImageMetadataChangePolicySetTitle title]
+ -[PFJSONDebugDumpConverter JSONCompatibleNumberForNumber:]
+ -[PFMetadata sizeAndDateResourceValues]
+ -[PFMetadata starRating]
+ -[PFMetadataBuilder setStarRating:]
+ -[PFMetadataBuilder starRating]
+ -[PFMetadataImage starRating]
+ -[PFMetadataMovie starRating]
+ -[PFSharingRemakerOptions customStarRating]
+ -[PFSharingRemakerOptions customTitle]
+ -[PFSharingRemakerOptions setCustomStarRating:]
+ -[PFSharingRemakerOptions setCustomTitle:]
+ -[PFSharingRemakerOptions setShouldStripRating:]
+ -[PFSharingRemakerOptions setShouldStripTitle:]
+ -[PFSharingRemakerOptions shouldStripRating]
+ -[PFSharingRemakerOptions shouldStripTitle]
+ -[PFVideoMetadataBuilder starRatingItem]
+ -[PFVideoSharingOperation customStarRating]
+ -[PFVideoSharingOperation customTitle]
+ -[PFVideoSharingOperation setCustomStarRating:]
+ -[PFVideoSharingOperation setCustomTitle:]
+ -[PFVideoSharingOperation setShouldStripRating:]
+ -[PFVideoSharingOperation setShouldStripTitle:]
+ -[PFVideoSharingOperation shouldStripRating]
+ -[PFVideoSharingOperation shouldStripTitle]
+ GCC_except_table1124
+ GCC_except_table1131
+ GCC_except_table1134
+ GCC_except_table1169
+ GCC_except_table119
+ GCC_except_table1250
+ GCC_except_table1332
+ GCC_except_table1888
+ GCC_except_table1969
+ GCC_except_table1973
+ GCC_except_table1984
+ GCC_except_table2001
+ GCC_except_table2038
+ GCC_except_table2046
+ GCC_except_table2049
+ GCC_except_table2064
+ GCC_except_table2089
+ GCC_except_table2094
+ GCC_except_table2099
+ GCC_except_table2110
+ GCC_except_table2215
+ GCC_except_table2233
+ GCC_except_table2417
+ GCC_except_table2586
+ GCC_except_table2589
+ GCC_except_table2626
+ GCC_except_table2635
+ GCC_except_table271
+ GCC_except_table272
+ GCC_except_table273
+ GCC_except_table276
+ GCC_except_table278
+ GCC_except_table3011
+ GCC_except_table3025
+ GCC_except_table3027
+ GCC_except_table3208
+ GCC_except_table337
+ GCC_except_table338
+ GCC_except_table3428
+ GCC_except_table3429
+ GCC_except_table3430
+ GCC_except_table3431
+ GCC_except_table3432
+ GCC_except_table3433
+ GCC_except_table3434
+ GCC_except_table3443
+ GCC_except_table3447
+ GCC_except_table3448
+ GCC_except_table3449
+ GCC_except_table345
+ GCC_except_table3450
+ GCC_except_table3452
+ GCC_except_table3467
+ GCC_except_table3468
+ GCC_except_table3469
+ GCC_except_table347
+ GCC_except_table3470
+ GCC_except_table3471
+ GCC_except_table3473
+ GCC_except_table3475
+ GCC_except_table3477
+ GCC_except_table3478
+ GCC_except_table348
+ GCC_except_table3481
+ GCC_except_table3494
+ GCC_except_table3495
+ GCC_except_table3496
+ GCC_except_table3497
+ GCC_except_table3499
+ GCC_except_table350
+ GCC_except_table3500
+ GCC_except_table3502
+ GCC_except_table3513
+ GCC_except_table3514
+ GCC_except_table3515
+ GCC_except_table3517
+ GCC_except_table3519
+ GCC_except_table3520
+ GCC_except_table3522
+ GCC_except_table3525
+ GCC_except_table3526
+ GCC_except_table3527
+ GCC_except_table3529
+ GCC_except_table353
+ GCC_except_table3530
+ GCC_except_table3531
+ GCC_except_table3532
+ GCC_except_table3534
+ GCC_except_table3535
+ GCC_except_table3537
+ GCC_except_table3539
+ GCC_except_table3540
+ GCC_except_table3541
+ GCC_except_table3542
+ GCC_except_table3545
+ GCC_except_table3546
+ GCC_except_table3549
+ GCC_except_table3550
+ GCC_except_table3554
+ GCC_except_table3558
+ GCC_except_table3564
+ GCC_except_table3567
+ GCC_except_table3568
+ GCC_except_table3584
+ GCC_except_table3586
+ GCC_except_table3587
+ GCC_except_table3588
+ GCC_except_table3591
+ GCC_except_table3593
+ GCC_except_table3594
+ GCC_except_table3595
+ GCC_except_table3597
+ GCC_except_table3599
+ GCC_except_table3600
+ GCC_except_table3602
+ GCC_except_table3604
+ GCC_except_table3605
+ GCC_except_table3606
+ GCC_except_table3612
+ GCC_except_table3621
+ GCC_except_table3623
+ GCC_except_table3626
+ GCC_except_table3632
+ GCC_except_table3633
+ GCC_except_table3634
+ GCC_except_table3640
+ GCC_except_table3642
+ GCC_except_table3645
+ GCC_except_table3652
+ GCC_except_table3655
+ GCC_except_table3659
+ GCC_except_table3666
+ GCC_except_table3667
+ GCC_except_table3678
+ GCC_except_table3679
+ GCC_except_table3680
+ GCC_except_table3681
+ GCC_except_table3683
+ GCC_except_table3684
+ GCC_except_table3685
+ GCC_except_table3687
+ GCC_except_table3693
+ GCC_except_table3695
+ GCC_except_table3698
+ GCC_except_table3701
+ GCC_except_table3708
+ GCC_except_table3709
+ GCC_except_table3710
+ GCC_except_table3732
+ GCC_except_table3734
+ GCC_except_table3735
+ GCC_except_table3740
+ GCC_except_table3741
+ GCC_except_table3742
+ GCC_except_table3743
+ GCC_except_table3744
+ GCC_except_table3750
+ GCC_except_table3753
+ GCC_except_table3866
+ GCC_except_table3869
+ GCC_except_table3876
+ GCC_except_table3955
+ GCC_except_table397
+ GCC_except_table4101
+ GCC_except_table4103
+ GCC_except_table4105
+ GCC_except_table4112
+ GCC_except_table4117
+ GCC_except_table4127
+ GCC_except_table4142
+ GCC_except_table420
+ GCC_except_table422
+ GCC_except_table4239
+ GCC_except_table4290
+ GCC_except_table4313
+ GCC_except_table4315
+ GCC_except_table4319
+ GCC_except_table4328
+ GCC_except_table4329
+ GCC_except_table4332
+ GCC_except_table4339
+ GCC_except_table4341
+ GCC_except_table4343
+ GCC_except_table4344
+ GCC_except_table4345
+ GCC_except_table4352
+ GCC_except_table4353
+ GCC_except_table4354
+ GCC_except_table4356
+ GCC_except_table4361
+ GCC_except_table4362
+ GCC_except_table4364
+ GCC_except_table4368
+ GCC_except_table4393
+ GCC_except_table4403
+ GCC_except_table45
+ GCC_except_table4590
+ GCC_except_table4592
+ GCC_except_table4635
+ GCC_except_table4645
+ GCC_except_table4703
+ GCC_except_table4770
+ GCC_except_table4776
+ GCC_except_table4845
+ GCC_except_table4849
+ GCC_except_table4851
+ GCC_except_table4854
+ GCC_except_table4855
+ GCC_except_table4873
+ GCC_except_table4949
+ GCC_except_table4956
+ GCC_except_table4958
+ GCC_except_table620
+ GCC_except_table663
+ GCC_except_table676
+ GCC_except_table696
+ GCC_except_table718
+ GCC_except_table725
+ GCC_except_table728
+ GCC_except_table734
+ GCC_except_table738
+ GCC_except_table757
+ GCC_except_table764
+ GCC_except_table934
+ GCC_except_table955
+ GCC_except_table957
+ _AVMetadataIdentifierQuickTimeMetadataRatingUser
+ _AVMetadataQuickTimeMetadataKeyRatingUser
+ _CMPhotoCodecSessionPoolFlush
+ _NSURLContentModificationDateKey
+ _NSURLCreationDateKey
+ _NSURLFileSizeKey
+ _NSURLIsAliasFileKey
+ _OBJC_CLASS_$_PFImageMetadataChangePolicySetStarRating
+ _OBJC_CLASS_$_PFImageMetadataChangePolicySetTitle
+ _OBJC_IVAR_$_PFContentProvenanceProcessedImageInfo._certificateChainDERData
+ _OBJC_IVAR_$_PFImageMetadataChangePolicySetStarRating._starRating
+ _OBJC_IVAR_$_PFImageMetadataChangePolicySetTitle._title
+ _OBJC_IVAR_$_PFMetadata._sizeAndDateResourceValues
+ _OBJC_IVAR_$_PFMetadataBuilder._starRating
+ _OBJC_IVAR_$_PFSharingRemakerOptions._customStarRating
+ _OBJC_IVAR_$_PFSharingRemakerOptions._customTitle
+ _OBJC_IVAR_$_PFSharingRemakerOptions._shouldStripRating
+ _OBJC_IVAR_$_PFSharingRemakerOptions._shouldStripTitle
+ _OBJC_IVAR_$_PFVideoSharingOperation._customStarRating
+ _OBJC_IVAR_$_PFVideoSharingOperation._customTitle
+ _OBJC_IVAR_$_PFVideoSharingOperation._shouldStripRating
+ _OBJC_IVAR_$_PFVideoSharingOperation._shouldStripTitle
+ _OBJC_METACLASS_$_PFImageMetadataChangePolicySetStarRating
+ _OBJC_METACLASS_$_PFImageMetadataChangePolicySetTitle
+ _PFAssetBundleMetadataStarRatingKey
+ _PFFigDecodeOptionsWithMaxPixelSize
+ _PFFigEncodeOptionsWithTilingEnabled
+ _PFMetadataRealPathFromFileAlias
+ _PFPosterSanitizedNormalizedFrame
+ __OBJC_$_CLASS_METHODS_PFContentProvenanceEmbeddedImageWriter
+ __OBJC_$_CLASS_METHODS_PFImageMetadataChangePolicySetStarRating
+ __OBJC_$_CLASS_METHODS_PFImageMetadataChangePolicySetTitle
+ __OBJC_$_CLASS_METHODS_PFPosterEditConfiguration(DisplayFraming)
+ __OBJC_$_INSTANCE_METHODS_PFImageMetadataChangePolicySetStarRating
+ __OBJC_$_INSTANCE_METHODS_PFImageMetadataChangePolicySetTitle
+ __OBJC_$_INSTANCE_VARIABLES_PFImageMetadataChangePolicySetStarRating
+ __OBJC_$_INSTANCE_VARIABLES_PFImageMetadataChangePolicySetTitle
+ __OBJC_$_PROP_LIST_PFImageMetadataChangePolicySetStarRating
+ __OBJC_$_PROP_LIST_PFImageMetadataChangePolicySetTitle
+ __OBJC_CLASS_RO_$_PFImageMetadataChangePolicySetStarRating
+ __OBJC_CLASS_RO_$_PFImageMetadataChangePolicySetTitle
+ __OBJC_METACLASS_RO_$_PFImageMetadataChangePolicySetStarRating
+ __OBJC_METACLASS_RO_$_PFImageMetadataChangePolicySetTitle
+ __PFDecodeImageFromSource
+ ___29-[PFMetadataMovie starRating]_block_invoke
+ ___42-[PFVideoSharingOperation setCustomTitle:]_block_invoke
+ ___47-[PFVideoSharingOperation setCustomStarRating:]_block_invoke
+ ___47-[PFVideoSharingOperation setShouldStripTitle:]_block_invoke
+ ___48-[PFVideoSharingOperation setShouldStripRating:]_block_invoke
+ ___block_descriptor_104_e8_32s40r48r56r64r72r80r88r96r_e5_v8?0lr40l8s32l8r48l8r56l8r64l8r72l8r80l8r88l8r96l8
+ ___block_descriptor_56_e8_32s40s48r_e12_v24?0q8^B16ls32l8r48l8s40l8
+ _kCGImagePropertyIPTCStarRating
+ _kCMPhotoCompressionOption_Tiling
+ _kCMPhotoDecompressionOption_ApplyTransform
+ _kCMPhotoDecompressionOption_MaxPixelSize
+ _kCMPhotoProvenanceResult_CertificateChainData
+ _strtof
- -[PFContentProvenanceResourceInfo developmentStatus]
- -[PFContentProvenanceResourceInfo timestampStatus]
- -[PFImageMetadataBuilder setPeopleNames:]
- -[PFMetadataBuilder combinedKeywordsAndPeople]
- -[PFMetadataBuilder peopleNames]
- -[PFMetadataBuilder setPeopleNames:]
- GCC_except_table1142
- GCC_except_table1520
- GCC_except_table1527
- GCC_except_table1530
- GCC_except_table1565
- GCC_except_table1579
- GCC_except_table1685
- GCC_except_table1738
- GCC_except_table1759
- GCC_except_table1761
- GCC_except_table1837
- GCC_except_table1841
- GCC_except_table1852
- GCC_except_table1891
- GCC_except_table1893
- GCC_except_table1919
- GCC_except_table1930
- GCC_except_table1956
- GCC_except_table1964
- GCC_except_table1967
- GCC_except_table1982
- GCC_except_table2007
- GCC_except_table2017
- GCC_except_table2028
- GCC_except_table2131
- GCC_except_table2162
- GCC_except_table2169
- GCC_except_table2172
- GCC_except_table2178
- GCC_except_table2182
- GCC_except_table2196
- GCC_except_table2260
- GCC_except_table2269
- GCC_except_table2289
- GCC_except_table2357
- GCC_except_table2360
- GCC_except_table2367
- GCC_except_table2471
- GCC_except_table2583
- GCC_except_table2584
- GCC_except_table2591
- GCC_except_table2593
- GCC_except_table2594
- GCC_except_table2596
- GCC_except_table2599
- GCC_except_table2643
- GCC_except_table2666
- GCC_except_table2668
- GCC_except_table2796
- GCC_except_table285
- GCC_except_table3076
- GCC_except_table3142
- GCC_except_table3143
- GCC_except_table3146
- GCC_except_table3148
- GCC_except_table3149
- GCC_except_table3153
- GCC_except_table3155
- GCC_except_table3157
- GCC_except_table3158
- GCC_except_table3159
- GCC_except_table3161
- GCC_except_table3162
- GCC_except_table3169
- GCC_except_table3170
- GCC_except_table3171
- GCC_except_table3172
- GCC_except_table3174
- GCC_except_table3175
- GCC_except_table3176
- GCC_except_table3178
- GCC_except_table3186
- GCC_except_table3188
- GCC_except_table3191
- GCC_except_table3194
- GCC_except_table3201
- GCC_except_table3202
- GCC_except_table3203
- GCC_except_table3225
- GCC_except_table3227
- GCC_except_table3228
- GCC_except_table3234
- GCC_except_table3235
- GCC_except_table3236
- GCC_except_table3237
- GCC_except_table3238
- GCC_except_table3244
- GCC_except_table3247
- GCC_except_table3304
- GCC_except_table3453
- GCC_except_table3454
- GCC_except_table3455
- GCC_except_table3458
- GCC_except_table3460
- GCC_except_table3461
- GCC_except_table3462
- GCC_except_table3479
- GCC_except_table3482
- GCC_except_table3485
- GCC_except_table3490
- GCC_except_table3491
- GCC_except_table3492
- GCC_except_table3505
- GCC_except_table3506
- GCC_except_table3523
- GCC_except_table3569
- GCC_except_table3573
- GCC_except_table3576
- GCC_except_table3577
- GCC_except_table3636
- GCC_except_table3711
- GCC_except_table3779
- GCC_except_table3781
- GCC_except_table3798
- GCC_except_table3808
- GCC_except_table3823
- GCC_except_table3825
- GCC_except_table3914
- GCC_except_table4149
- GCC_except_table4151
- GCC_except_table4153
- GCC_except_table4160
- GCC_except_table4165
- GCC_except_table4175
- GCC_except_table4246
- GCC_except_table4247
- GCC_except_table4248
- GCC_except_table4252
- GCC_except_table4254
- GCC_except_table4261
- GCC_except_table4262
- GCC_except_table4265
- GCC_except_table4272
- GCC_except_table4274
- GCC_except_table4276
- GCC_except_table4277
- GCC_except_table4278
- GCC_except_table4285
- GCC_except_table4286
- GCC_except_table4287
- GCC_except_table4289
- GCC_except_table4295
- GCC_except_table4301
- GCC_except_table4326
- GCC_except_table4327
- GCC_except_table4331
- GCC_except_table4336
- GCC_except_table4370
- GCC_except_table4371
- GCC_except_table4372
- GCC_except_table4373
- GCC_except_table4374
- GCC_except_table4376
- GCC_except_table4382
- GCC_except_table4384
- GCC_except_table4385
- GCC_except_table4387
- GCC_except_table4389
- GCC_except_table4390
- GCC_except_table4391
- GCC_except_table4392
- GCC_except_table4396
- GCC_except_table4397
- GCC_except_table4399
- GCC_except_table4402
- GCC_except_table4474
- GCC_except_table4541
- GCC_except_table4547
- GCC_except_table4616
- GCC_except_table4620
- GCC_except_table4622
- GCC_except_table4625
- GCC_except_table4626
- GCC_except_table4644
- GCC_except_table4661
- GCC_except_table4664
- GCC_except_table4666
- GCC_except_table4930
- GCC_except_table4937
- GCC_except_table4939
- GCC_except_table633
- GCC_except_table649
- GCC_except_table652
- GCC_except_table710
- GCC_except_table717
- GCC_except_table756
- GCC_except_table760
- GCC_except_table761
- GCC_except_table770
- GCC_except_table773
- GCC_except_table774
- GCC_except_table776
- GCC_except_table777
- GCC_except_table778
- GCC_except_table781
- GCC_except_table785
- GCC_except_table786
- GCC_except_table787
- GCC_except_table788
- GCC_except_table789
- GCC_except_table790
- GCC_except_table795
- GCC_except_table796
- GCC_except_table801
- GCC_except_table802
- GCC_except_table806
- GCC_except_table812
- GCC_except_table813
- GCC_except_table814
- GCC_except_table815
- GCC_except_table816
- GCC_except_table818
- GCC_except_table819
- GCC_except_table820
- GCC_except_table821
- GCC_except_table822
- GCC_except_table825
- GCC_except_table827
- GCC_except_table828
- GCC_except_table829
- GCC_except_table830
- GCC_except_table834
- GCC_except_table839
- GCC_except_table853
- GCC_except_table855
- GCC_except_table856
- GCC_except_table857
- _OBJC_IVAR_$_PFContentProvenanceResourceInfo._developmentStatus
- _OBJC_IVAR_$_PFContentProvenanceResourceInfo._timestampStatus
- _OBJC_IVAR_$_PFMetadataBuilder._peopleNames
- __OBJC_$_CLASS_METHODS_PFPosterEditConfiguration
- ___block_descriptor_56_e8_32s40s48r_e12_v24?0q8^B16ls32l8s40l8r48l8
- ___block_descriptor_88_e8_32s40r48r56r64r72r80r_e5_v8?0lr40l8s32l8r48l8r56l8r64l8r72l8r80l8
- _kCGImagePropertyIPTCExtPersonInImage
CStrings:
+ "%.*g"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/local/include/boost/geometry/index/detail/exception.hpp"
+ "7"
+ "Adding star rating to video"
+ "Adding title to video: %{private}@"
+ "Could not mark live photo bundle at '%{public}@' as a package: %{public}@"
+ "Couldn't read file resource values for URL '%@' (ERROR: %@)"
+ "Decoded PFPosterEditConfiguration contains a degenerate %{public}@ %{public}@, ignored."
+ "Failed to write asset bundle to '%@' for an unknown reason"
+ "PFAssetBundleMetadataStarRatingKey"
+ "PFImageDecoding: decode rejected the image format, retrying with a fresh decode session"
+ "[PFAssetBundle] Could not mark asset bundle at '%{public}@' as a package: %{public}@"
+ "[PFSharingRemaker] Beginning remake with options:\nshouldStripLocation: %@\nshouldStripCaption: %@\nshouldStripAccessibilityDescription: %@\nshouldStripKeywords: %@\nshouldStripRating: %@\nshouldStripTitle: %@\nshouldStripAllMetadata: %@\nshouldConvertToSRGB: %@\ncustomLocation: %{private}@\ncustomDate: %{private}@\ncustomCaption: %{private}@\ncustomAccessibilityLabel: %{private}@\ncustomKeywords: %{private}@\ncustomStarRating: %{private}@\ncustomTitle: %{private}@\noutputDirectoryURL: %{public}@\noutputFilename: %{public}@\nexportPreset: %{public}@\nexportFileType: %{public}@\n"
+ "[PFVideoSharingOperation] Applying custom star rating to metadata: %{private}@"
+ "[PFVideoSharingOperation] Applying custom title to metadata: %{private}@"
+ "[PFVideoSharingOperation] Stripping star rating from metadata"
+ "[PFVideoSharingOperation] Stripping title from metadata"
+ "failed to write live photo bundle to '%@' for an unknown reason"
+ "starRating"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/local/include/boost/geometry/index/detail/exception.hpp"
- "5"
- "[PFSharingRemaker] Beginning remake with options:\nshouldStripLocation: %@\nshouldStripCaption: %@\nshouldStripAccessibilityDescription: %@\nshouldStripKeywords: %@\nshouldStripAllMetadata: %@\nshouldConvertToSRGB: %@\ncustomLocation: %{private}@\ncustomDate: %{private}@\ncustomCaption: %{private}@\ncustomAccessibilityLabel: %{private}@\ncustomKeywords: %{private}@\noutputDirectoryURL: %{public}@\noutputFilename: %{public}@\nexportPreset: %{public}@\nexportFileType: %{public}@\n"
```
