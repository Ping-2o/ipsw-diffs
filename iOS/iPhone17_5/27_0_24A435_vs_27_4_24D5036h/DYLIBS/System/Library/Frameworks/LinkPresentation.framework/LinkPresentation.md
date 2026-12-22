## LinkPresentation

> `/System/Library/Frameworks/LinkPresentation.framework/LinkPresentation`

### Sections with Same Size but Changed Content

- `__TEXT.__ustring`

```diff

-313.0.0.0.0
-  __TEXT.__text: 0x10bf5c
-  __TEXT.__objc_methlist: 0x1117c
-  __TEXT.__cstring: 0x8c01
-  __TEXT.__gcc_except_tab: 0x233d4
-  __TEXT.__const: 0x2354
+319.2.0.0.0
+  __TEXT.__text: 0x110218
+  __TEXT.__objc_methlist: 0x11274
+  __TEXT.__cstring: 0x8c81
+  __TEXT.__gcc_except_tab: 0x237ec
+  __TEXT.__const: 0x2584
   __TEXT.__ustring: 0x3f6
-  __TEXT.__oslogstring: 0x3b8b
+  __TEXT.__oslogstring: 0x3d8b
   __TEXT.__dlopen_cstrs: 0x9c7
-  __TEXT.__swift5_typeref: 0xaba
-  __TEXT.__constg_swiftt: 0x824
-  __TEXT.__swift5_fieldmd: 0x424
-  __TEXT.__swift5_types: 0xc0
-  __TEXT.__swift5_proto: 0xa4
+  __TEXT.__swift5_typeref: 0xaf6
+  __TEXT.__constg_swiftt: 0x864
+  __TEXT.__swift5_reflstr: 0x3f8
+  __TEXT.__swift5_fieldmd: 0x504
+  __TEXT.__swift5_proto: 0xc4
+  __TEXT.__swift5_types: 0xc8
   __TEXT.__swift5_builtin: 0xa0
-  __TEXT.__swift5_reflstr: 0x388
   __TEXT.__swift5_protos: 0xc
-  __TEXT.__swift5_capture: 0x230
+  __TEXT.__swift5_capture: 0x22c
   __TEXT.__swift_as_entry: 0x30
   __TEXT.__swift_as_ret: 0x28
   __TEXT.__swift_as_cont: 0x4c
   __TEXT.__swift5_assocty: 0x108
-  __TEXT.__unwind_info: 0x83f8
-  __TEXT.__eh_frame: 0xd18
+  __TEXT.__unwind_info: 0x8550
+  __TEXT.__eh_frame: 0xdc0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x27f8
+  __DATA_CONST.__const: 0x2830
   __DATA_CONST.__objc_classlist: 0x8d8
   __DATA_CONST.__objc_catlist: 0xa0
   __DATA_CONST.__objc_protolist: 0x240
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x7b40
+  __DATA_CONST.__objc_selrefs: 0x7bc8
   __DATA_CONST.__objc_protorefs: 0xb8
-  __DATA_CONST.__objc_superrefs: 0x5f0
-  __DATA_CONST.__objc_arraydata: 0x1640
-  __DATA_CONST.__got: 0xee0
-  __AUTH_CONST.__const: 0x1ed8
-  __AUTH_CONST.__cfstring: 0xdc00
-  __AUTH_CONST.__objc_const: 0x2de20
-  __AUTH_CONST.__objc_intobj: 0x348
+  __DATA_CONST.__objc_superrefs: 0x5e8
+  __DATA_CONST.__objc_arraydata: 0x1648
+  __DATA_CONST.__got: 0xf30
+  __AUTH_CONST.__const: 0x1fd8
+  __AUTH_CONST.__cfstring: 0xdd00
+  __AUTH_CONST.__objc_const: 0x2df90
+  __AUTH_CONST.__objc_intobj: 0x390
   __AUTH_CONST.__objc_arrayobj: 0x648
   __AUTH_CONST.__objc_dictobj: 0xc8
   __AUTH_CONST.__objc_doubleobj: 0x80
-  __AUTH_CONST.__auth_got: 0x1058
-  __AUTH.__objc_data: 0x36e8
+  __AUTH_CONST.__auth_got: 0x10e8
+  __AUTH.__objc_data: 0x36c0
   __AUTH.__data: 0x4d0
-  __DATA.__objc_ivar: 0x1808
-  __DATA.__data: 0x1c18
-  __DATA.__bss: 0x1b10
+  __DATA.__objc_ivar: 0x1828
+  __DATA.__data: 0x1c88
+  __DATA.__bss: 0x1f70
   __DATA.__common: 0x1d8
-  __DATA_DIRTY.__objc_data: 0x22b0
-  __DATA_DIRTY.__data: 0x10
-  __DATA_DIRTY.__bss: 0x108
+  __DATA_DIRTY.__objc_data: 0x22d8
+  __DATA_DIRTY.__bss: 0xd0
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/AVKit.framework/AVKit

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 66D8E57D-92EA-37E3-A068-3873FC663C87
-  Functions: 6860
-  Symbols:   11714
-  CStrings:  2319
+  UUID: 2946824F-97CE-31F4-8831-60BBC9D6EB93
+  Functions: 6949
+  Symbols:   11762
+  CStrings:  2335
 
Symbols:
+ +[LPMIMETypeRegistry isHomeAccessoryInfoUTI:]
+ +[LPMetadataProvider _copyWebViewConfigurationWithNetworkAttributionSourceApplicationBundleIdentifier:sourceApplicationSecondaryIdentifier:]
+ +[LPPresentationSpecializations isAppStoreSubscriptionInvitationURL:]
+ +[LPPresentationSpecializations shouldFetchAppleIconForURL:]
+ -[LPCollaborationFooterView _setPressed:]
+ -[LPCollaborationFooterView _updateBackgroundColor]
+ -[LPCollaborationFooterView touchesBegan:withEvent:]
+ -[LPCollaborationFooterView touchesCancelled:withEvent:]
+ -[LPCollaborationFooterView touchesEnded:withEvent:]
+ -[LPCollaborationFooterView touchesMoved:withEvent:]
+ -[LPFetcherConfiguration networkAttributionSourceApplicationBundleIdentifier]
+ -[LPFetcherConfiguration setNetworkAttributionSourceApplicationBundleIdentifier:]
+ -[LPFileMetadata(Transformers) _isAccessoryInfo]
+ -[LPHomeAccessoryInfo .cxx_destruct]
+ -[LPHomeAccessoryInfo contentLine1]
+ -[LPHomeAccessoryInfo contentLine2]
+ -[LPHomeAccessoryInfo iconSymbolName]
+ -[LPHomeAccessoryInfo setContentLine1:]
+ -[LPHomeAccessoryInfo setContentLine2:]
+ -[LPHomeAccessoryInfo setIconSymbolName:]
+ -[LPHomeAccessoryInfo setTitleString:]
+ -[LPHomeAccessoryInfo titleString]
+ -[LPLinkMetadata appleIconMetadata]
+ -[LPLinkMetadata appleIcon]
+ -[LPLinkMetadata appleSubtext]
+ -[LPLinkMetadata setAppleIcon:]
+ -[LPLinkMetadata setAppleIconMetadata:]
+ -[LPLinkMetadata setAppleSubtext:]
+ -[LPLinkView _initWithMetadataLoadedFromRequests:sourceBundleIdentifier:]
+ -[LPMediaAssetFetcher _streamingVideo]
+ -[LPMetadataProvider _networkAttributionSourceApplicationBundleIdentifier]
+ -[LPMetadataProvider _setNetworkAttributionSourceApplicationBundleIdentifier:]
+ -[LPMetadataProviderSpecializationContext initWithOriginalURL:postRedirectURL:MIMEType:webView:hasLoadedResource:shouldFetchSubresources:allowedSpecializations:fetchIsNotUserInitiated:networkAttributionSourceApplicationBundleIdentifier:]
+ -[LPMetadataProviderSpecializationContext networkAttributionSourceApplicationBundleIdentifier]
+ -[LPThemeBuilder adjustForAppStoreSubscriptionInvitation]
+ -[LPVideo _networkAttributionSourceApplicationBundleIdentifier]
+ -[LPVideo set_networkAttributionSourceApplicationBundleIdentifier:]
+ GCC_except_table1003
+ GCC_except_table1004
+ GCC_except_table1005
+ GCC_except_table1006
+ GCC_except_table1015
+ GCC_except_table1017
+ GCC_except_table1018
+ GCC_except_table1025
+ GCC_except_table1026
+ GCC_except_table1027
+ GCC_except_table1028
+ GCC_except_table1042
+ GCC_except_table1044
+ GCC_except_table1045
+ GCC_except_table1052
+ GCC_except_table1054
+ GCC_except_table1055
+ GCC_except_table1062
+ GCC_except_table1063
+ GCC_except_table1064
+ GCC_except_table1065
+ GCC_except_table1078
+ GCC_except_table1080
+ GCC_except_table1081
+ GCC_except_table1095
+ GCC_except_table1096
+ GCC_except_table1097
+ GCC_except_table1098
+ GCC_except_table1113
+ GCC_except_table1114
+ GCC_except_table1115
+ GCC_except_table1116
+ GCC_except_table1134
+ GCC_except_table1135
+ GCC_except_table1136
+ GCC_except_table1138
+ GCC_except_table1139
+ GCC_except_table1154
+ GCC_except_table1155
+ GCC_except_table1156
+ GCC_except_table1157
+ GCC_except_table1166
+ GCC_except_table1168
+ GCC_except_table1170
+ GCC_except_table125
+ GCC_except_table129
+ GCC_except_table133
+ GCC_except_table145
+ GCC_except_table154
+ GCC_except_table155
+ GCC_except_table164
+ GCC_except_table174
+ GCC_except_table181
+ GCC_except_table198
+ GCC_except_table199
+ GCC_except_table207
+ GCC_except_table208
+ GCC_except_table209
+ GCC_except_table211
+ GCC_except_table218
+ GCC_except_table224
+ GCC_except_table225
+ GCC_except_table237
+ GCC_except_table239
+ GCC_except_table250
+ GCC_except_table251
+ GCC_except_table253
+ GCC_except_table254
+ GCC_except_table255
+ GCC_except_table265
+ GCC_except_table267
+ GCC_except_table268
+ GCC_except_table269
+ GCC_except_table283
+ GCC_except_table284
+ GCC_except_table285
+ GCC_except_table297
+ GCC_except_table298
+ GCC_except_table299
+ GCC_except_table301
+ GCC_except_table310
+ GCC_except_table311
+ GCC_except_table312
+ GCC_except_table313
+ GCC_except_table314
+ GCC_except_table330
+ GCC_except_table331
+ GCC_except_table332
+ GCC_except_table333
+ GCC_except_table334
+ GCC_except_table362
+ GCC_except_table363
+ GCC_except_table364
+ GCC_except_table365
+ GCC_except_table385
+ GCC_except_table386
+ GCC_except_table387
+ GCC_except_table388
+ GCC_except_table406
+ GCC_except_table407
+ GCC_except_table408
+ GCC_except_table409
+ GCC_except_table427
+ GCC_except_table428
+ GCC_except_table429
+ GCC_except_table430
+ GCC_except_table442
+ GCC_except_table443
+ GCC_except_table444
+ GCC_except_table445
+ GCC_except_table467
+ GCC_except_table468
+ GCC_except_table469
+ GCC_except_table470
+ GCC_except_table488
+ GCC_except_table489
+ GCC_except_table490
+ GCC_except_table491
+ GCC_except_table493
+ GCC_except_table519
+ GCC_except_table520
+ GCC_except_table521
+ GCC_except_table522
+ GCC_except_table542
+ GCC_except_table543
+ GCC_except_table544
+ GCC_except_table545
+ GCC_except_table567
+ GCC_except_table568
+ GCC_except_table569
+ GCC_except_table570
+ GCC_except_table596
+ GCC_except_table597
+ GCC_except_table598
+ GCC_except_table599
+ GCC_except_table619
+ GCC_except_table620
+ GCC_except_table621
+ GCC_except_table622
+ GCC_except_table642
+ GCC_except_table643
+ GCC_except_table644
+ GCC_except_table645
+ GCC_except_table663
+ GCC_except_table664
+ GCC_except_table665
+ GCC_except_table666
+ GCC_except_table682
+ GCC_except_table683
+ GCC_except_table684
+ GCC_except_table685
+ GCC_except_table707
+ GCC_except_table708
+ GCC_except_table709
+ GCC_except_table710
+ GCC_except_table728
+ GCC_except_table729
+ GCC_except_table730
+ GCC_except_table731
+ GCC_except_table733
+ GCC_except_table751
+ GCC_except_table752
+ GCC_except_table753
+ GCC_except_table754
+ GCC_except_table756
+ GCC_except_table772
+ GCC_except_table773
+ GCC_except_table774
+ GCC_except_table775
+ GCC_except_table777
+ GCC_except_table794
+ GCC_except_table795
+ GCC_except_table796
+ GCC_except_table797
+ GCC_except_table799
+ GCC_except_table841
+ GCC_except_table842
+ GCC_except_table843
+ GCC_except_table844
+ GCC_except_table846
+ GCC_except_table866
+ GCC_except_table867
+ GCC_except_table868
+ GCC_except_table869
+ GCC_except_table881
+ GCC_except_table882
+ GCC_except_table883
+ GCC_except_table884
+ GCC_except_table886
+ GCC_except_table905
+ GCC_except_table906
+ GCC_except_table907
+ GCC_except_table908
+ GCC_except_table917
+ GCC_except_table918
+ GCC_except_table919
+ GCC_except_table920
+ GCC_except_table935
+ GCC_except_table936
+ GCC_except_table937
+ GCC_except_table938
+ GCC_except_table950
+ GCC_except_table951
+ GCC_except_table952
+ GCC_except_table953
+ GCC_except_table955
+ GCC_except_table967
+ GCC_except_table968
+ GCC_except_table969
+ GCC_except_table970
+ GCC_except_table992
+ GCC_except_table993
+ GCC_except_table995
+ GCC_except_table996
+ _AVURLAssetClientBundleIdentifierKey
+ _CGRectContainsPoint
+ _CVPixelBufferGetHeight
+ _CVPixelBufferGetWidth
+ _OBJC_CLASS_$_LPHomeAccessoryInfo
+ _OBJC_CLASS_$_WKWebpagePreferences
+ _OBJC_IVAR_$_LPAnimatedImageTranscoder._bufferSize
+ _OBJC_IVAR_$_LPCollaborationFooterView._pressed
+ _OBJC_IVAR_$_LPFetcherConfiguration._networkAttributionSourceApplicationBundleIdentifier
+ _OBJC_IVAR_$_LPHomeAccessoryInfo._contentLine1
+ _OBJC_IVAR_$_LPHomeAccessoryInfo._contentLine2
+ _OBJC_IVAR_$_LPHomeAccessoryInfo._iconSymbolName
+ _OBJC_IVAR_$_LPHomeAccessoryInfo._titleString
+ _OBJC_IVAR_$_LPLinkMetadata._appleIcon
+ _OBJC_IVAR_$_LPLinkMetadata._appleIconMetadata
+ _OBJC_IVAR_$_LPLinkMetadata._appleSubtext
+ _OBJC_IVAR_$_LPMediaAssetFetcher._networkAttributionSourceApplicationBundleIdentifier
+ _OBJC_IVAR_$_LPMetadataProvider._networkAttributionSourceApplicationBundleIdentifier
+ _OBJC_IVAR_$_LPMetadataProviderSpecializationContext._networkAttributionSourceApplicationBundleIdentifier
+ _OBJC_IVAR_$_LPVideo._networkAttributionSourceApplicationBundleIdentifier
+ _OBJC_METACLASS_$_LPHomeAccessoryInfo
+ __OBJC_$_INSTANCE_METHODS_LPHomeAccessoryInfo(Swift)
+ __OBJC_$_INSTANCE_VARIABLES_LPHomeAccessoryInfo
+ __OBJC_$_PROP_LIST_LPHomeAccessoryInfo
+ __OBJC_CLASS_RO_$_LPHomeAccessoryInfo
+ __OBJC_METACLASS_RO_$_LPHomeAccessoryInfo
+ ___40-[LPMetadataProvider _fetchSubresources]_block_invoke_5
+ ___73-[LPLinkView _initWithMetadataLoadedFromRequests:sourceBundleIdentifier:]_block_invoke
+ ___73-[LPLinkView _initWithMetadataLoadedFromRequests:sourceBundleIdentifier:]_block_invoke_2
+ ___block_descriptor_40_ea8_32s_e11_v24?0q8q16ls32l8
+ ___block_descriptor_49_ea8_32s40s_e15_"NSString"8?0ls32l8s40l8
+ ___swift_memcpy120_8
+ ___swift_memcpy1_1
+ _associated conformance 16LinkPresentation29ShareableAccessorySupportInfoV10CodingKeys028_6FD2513438649C6B6A07B53E0A6N3BA9LLOSHAASQ
+ _associated conformance 16LinkPresentation29ShareableAccessorySupportInfoV10CodingKeys028_6FD2513438649C6B6A07B53E0A6N3BA9LLOs0G3KeyAAs23CustomStringConvertible
+ _associated conformance 16LinkPresentation29ShareableAccessorySupportInfoV10CodingKeys028_6FD2513438649C6B6A07B53E0A6N3BA9LLOs0G3KeyAAs28CustomDebugStringConvertible
+ _stylePrefersAppleIcon
+ _swift_retain_x25
+ _symbolic SaySSG
+ _symbolic _____ 16LinkPresentation29ShareableAccessorySupportInfoV
+ _symbolic _____ 16LinkPresentation29ShareableAccessorySupportInfoV10CodingKeys028_6FD2513438649C6B6A07B53E0A6N3BA9LLO
+ _symbolic _____ySbG s23_ContiguousArrayStorageC
+ _symbolic _____y_____G s22KeyedDecodingContainerV 16LinkPresentation29ShareableAccessorySupportInfoV10CodingKeys028_6FD2513438649C6B6A07B53E0A6Q3BA9LLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 16LinkPresentation29ShareableAccessorySupportInfoV10CodingKeys028_6FD2513438649C6B6A07B53E0A6Q3BA9LLO
+ _symbolic _____y______pG s23_ContiguousArrayStorageC s7CVarArgP
+ _type_layout_string 16LinkPresentation29ShareableAccessorySupportInfoV
- -[LPAnimationMaskView .cxx_destruct]
- -[LPAnimationMaskView animationOrigin]
- -[LPAnimationMaskView imageView]
- -[LPAnimationMaskView image]
- -[LPAnimationMaskView initWithFrame:]
- -[LPAnimationMaskView layoutSubviews]
- -[LPAnimationMaskView setAnimationOrigin:]
- -[LPAnimationMaskView setImage:]
- -[LPLinkView _maskEnabled]
- -[LPLinkView _setMaskEnabled:]
- -[LPLinkView _setMaskEnabledForAnimation:]
- -[LPLinkView _setMaskImage:]
- -[LPLinkView _setSuppressChatKitMask:]
- -[LPLinkView _updateMasking]
- -[LPMetadataProviderSpecializationContext initWithOriginalURL:postRedirectURL:MIMEType:webView:hasLoadedResource:shouldFetchSubresources:allowedSpecializations:fetchIsNotUserInitiated:]
- GCC_except_table1000
- GCC_except_table1009
- GCC_except_table1011
- GCC_except_table1012
- GCC_except_table1019
- GCC_except_table1020
- GCC_except_table1021
- GCC_except_table1022
- GCC_except_table1036
- GCC_except_table1038
- GCC_except_table1039
- GCC_except_table1046
- GCC_except_table1048
- GCC_except_table1049
- GCC_except_table1056
- GCC_except_table1057
- GCC_except_table1058
- GCC_except_table1059
- GCC_except_table1072
- GCC_except_table1074
- GCC_except_table1075
- GCC_except_table1085
- GCC_except_table1089
- GCC_except_table1090
- GCC_except_table1092
- GCC_except_table1107
- GCC_except_table1108
- GCC_except_table1109
- GCC_except_table1110
- GCC_except_table1127
- GCC_except_table1128
- GCC_except_table1129
- GCC_except_table1130
- GCC_except_table1132
- GCC_except_table1148
- GCC_except_table1149
- GCC_except_table1150
- GCC_except_table1151
- GCC_except_table1160
- GCC_except_table1162
- GCC_except_table1164
- GCC_except_table130
- GCC_except_table134
- GCC_except_table148
- GCC_except_table150
- GCC_except_table151
- GCC_except_table185
- GCC_except_table194
- GCC_except_table196
- GCC_except_table197
- GCC_except_table202
- GCC_except_table203
- GCC_except_table204
- GCC_except_table205
- GCC_except_table212
- GCC_except_table214
- GCC_except_table226
- GCC_except_table227
- GCC_except_table232
- GCC_except_table233
- GCC_except_table241
- GCC_except_table244
- GCC_except_table247
- GCC_except_table248
- GCC_except_table249
- GCC_except_table259
- GCC_except_table261
- GCC_except_table264
- GCC_except_table275
- GCC_except_table277
- GCC_except_table289
- GCC_except_table291
- GCC_except_table292
- GCC_except_table293
- GCC_except_table302
- GCC_except_table304
- GCC_except_table305
- GCC_except_table306
- GCC_except_table316
- GCC_except_table318
- GCC_except_table319
- GCC_except_table320
- GCC_except_table324
- GCC_except_table325
- GCC_except_table326
- GCC_except_table327
- GCC_except_table328
- GCC_except_table356
- GCC_except_table357
- GCC_except_table358
- GCC_except_table359
- GCC_except_table379
- GCC_except_table380
- GCC_except_table381
- GCC_except_table382
- GCC_except_table400
- GCC_except_table401
- GCC_except_table402
- GCC_except_table403
- GCC_except_table422
- GCC_except_table423
- GCC_except_table424
- GCC_except_table436
- GCC_except_table437
- GCC_except_table438
- GCC_except_table439
- GCC_except_table461
- GCC_except_table462
- GCC_except_table463
- GCC_except_table464
- GCC_except_table482
- GCC_except_table483
- GCC_except_table484
- GCC_except_table485
- GCC_except_table487
- GCC_except_table513
- GCC_except_table514
- GCC_except_table515
- GCC_except_table516
- GCC_except_table536
- GCC_except_table537
- GCC_except_table538
- GCC_except_table539
- GCC_except_table561
- GCC_except_table562
- GCC_except_table563
- GCC_except_table564
- GCC_except_table590
- GCC_except_table591
- GCC_except_table592
- GCC_except_table593
- GCC_except_table613
- GCC_except_table614
- GCC_except_table615
- GCC_except_table616
- GCC_except_table636
- GCC_except_table637
- GCC_except_table638
- GCC_except_table639
- GCC_except_table657
- GCC_except_table658
- GCC_except_table659
- GCC_except_table660
- GCC_except_table676
- GCC_except_table677
- GCC_except_table678
- GCC_except_table679
- GCC_except_table701
- GCC_except_table702
- GCC_except_table703
- GCC_except_table704
- GCC_except_table722
- GCC_except_table723
- GCC_except_table724
- GCC_except_table725
- GCC_except_table727
- GCC_except_table745
- GCC_except_table746
- GCC_except_table747
- GCC_except_table748
- GCC_except_table750
- GCC_except_table766
- GCC_except_table767
- GCC_except_table768
- GCC_except_table769
- GCC_except_table771
- GCC_except_table788
- GCC_except_table789
- GCC_except_table790
- GCC_except_table791
- GCC_except_table793
- GCC_except_table835
- GCC_except_table836
- GCC_except_table837
- GCC_except_table838
- GCC_except_table840
- GCC_except_table860
- GCC_except_table861
- GCC_except_table862
- GCC_except_table863
- GCC_except_table875
- GCC_except_table876
- GCC_except_table877
- GCC_except_table878
- GCC_except_table880
- GCC_except_table899
- GCC_except_table900
- GCC_except_table901
- GCC_except_table902
- GCC_except_table911
- GCC_except_table912
- GCC_except_table913
- GCC_except_table914
- GCC_except_table929
- GCC_except_table930
- GCC_except_table931
- GCC_except_table932
- GCC_except_table944
- GCC_except_table945
- GCC_except_table946
- GCC_except_table947
- GCC_except_table949
- GCC_except_table96
- GCC_except_table961
- GCC_except_table962
- GCC_except_table963
- GCC_except_table964
- GCC_except_table986
- GCC_except_table987
- GCC_except_table989
- GCC_except_table990
- GCC_except_table997
- GCC_except_table998
- GCC_except_table999
- _CATransform3DMakeAffineTransform
- _OBJC_CLASS_$_LPAnimationMaskView
- _OBJC_IVAR_$_LPAnimationMaskView._animationOrigin
- _OBJC_IVAR_$_LPAnimationMaskView._image
- _OBJC_IVAR_$_LPAnimationMaskView._imageView
- _OBJC_IVAR_$_LPLinkView._animationMaskView
- _OBJC_IVAR_$_LPLinkView._maskEnabled
- _OBJC_IVAR_$_LPLinkView._maskEnabledForAnimation
- _OBJC_METACLASS_$_LPAnimationMaskView
- __OBJC_$_INSTANCE_METHODS_LPAnimationMaskView(Swift)
- __OBJC_$_INSTANCE_VARIABLES_LPAnimationMaskView
- __OBJC_$_PROP_LIST_LPAnimationMaskView
- __OBJC_CLASS_RO_$_LPAnimationMaskView
- __OBJC_METACLASS_RO_$_LPAnimationMaskView
- ___50-[LPLinkView _initWithMetadataLoadedFromRequests:]_block_invoke
- ___50-[LPLinkView _initWithMetadataLoadedFromRequests:]_block_invoke_2
- ___block_descriptor_41_ea8_32s_e15_"NSString"8?0ls32l8
- _appleMusicKeyColor.color
- _symbolic So19LPAnimationMaskViewC
- _symbolic So7UIImageC
CStrings:
+ "AppStoreSubscriptionInvitation"
+ "Apple Icon"
+ "From %@"
+ "HomeKitAccessoryFile"
+ "Invitation from"
+ "Invitation to Join Subscription"
+ "LPAnimatedImageTranscoder<%d>: failed, frame %zu is %gx%g, but the first frame is %gx%g"
+ "LPFetcherGroup<%d>: allocating web view for %@ (attributed=%d)"
+ "LPImageFetcher<%d>: allocating fallback web view, did not have webViewForProcessSharing (attributed=%d)"
+ "LPMediaAssetFetcher<%d>: creating asset (attributed=%d)"
+ "LPMetadataAppleIcon"
+ "LPMetadataAppleSubtext"
+ "LPMetadataProvider<%d>: attributing network activity to %{public}@"
+ "LPMetadataProvider<%d>: creating web view (attributed=%d)"
+ "LPMetadataProvider<%d>: ignoring network attribution set after fetching started"
+ "LPMetadataProvider<%d>: not reusing client-provided WKWebView for fetching"
+ "LPRawURLContentsFetcher<%d>: allocating fallback web view, did not have webViewForProcessSharing (attributed=%d)"
+ "_appleIcon"
+ "appleIcon"
+ "appleIconMetadata"
+ "appleSubtext"
+ "com.apple.home.accessoryinfo"
+ "homeHubSoftwareVersion"
+ "invite"
+ "v24@?0q8q16"
+ "\uf8ff\u202fmusic"
+ "\uf8ff\u202fmusic Classical"
+ "\xf0\xf0\xf0\xc1"
- "CKBalloonView"
- "LPAppleMusicKeyColor"
- "LPImageFetcher<%d>: allocating fallback web view, did not have webViewForProcessSharing"
- "LPRawURLContentsFetcher<%d>: allocating fallback web view, did not have webViewForProcessSharing"
- "LinkPresentation/LPAnimationMaskView.swift"
- "imageViewAnimation"
- "maskHeightSpring"
- "maskViewSpring"
- "maskWidthSpring"
- "\uf8ff\u202fMusic"
- "\uf8ff\u202fMusic Classical"
- "\xf0\xf0\xf0\xe1"
```
