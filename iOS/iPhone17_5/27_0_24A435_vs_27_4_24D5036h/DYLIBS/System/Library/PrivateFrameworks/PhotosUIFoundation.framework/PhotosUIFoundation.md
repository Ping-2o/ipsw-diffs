## PhotosUIFoundation

> `/System/Library/PrivateFrameworks/PhotosUIFoundation.framework/PhotosUIFoundation`

### Sections with Same Size but Changed Content

- `__TEXT.__ustring`

```diff

-912.0.235.0.0
-  __TEXT.__text: 0xf622c
-  __TEXT.__objc_methlist: 0xfc64
-  __TEXT.__const: 0x7160
-  __TEXT.__swift5_typeref: 0x2df4
-  __TEXT.__constg_swiftt: 0x3a64
+930.0.120.0.0
+  __TEXT.__text: 0xf7724
+  __TEXT.__objc_methlist: 0xfdec
+  __TEXT.__const: 0x72a0
+  __TEXT.__swift5_typeref: 0x2e10
+  __TEXT.__constg_swiftt: 0x3a8c
   __TEXT.__swift5_builtin: 0x208
-  __TEXT.__swift5_reflstr: 0x17c7
-  __TEXT.__swift5_fieldmd: 0x1b78
+  __TEXT.__swift5_reflstr: 0x17aa
+  __TEXT.__swift5_fieldmd: 0x1ba4
   __TEXT.__swift5_assocty: 0x9d0
-  __TEXT.__swift5_proto: 0x3b0
-  __TEXT.__swift5_types: 0x264
-  __TEXT.__cstring: 0xba7f
-  __TEXT.__swift5_capture: 0xe08
+  __TEXT.__swift5_proto: 0x3bc
+  __TEXT.__swift5_types: 0x26c
+  __TEXT.__cstring: 0xb9d0
   __TEXT.__swift5_protos: 0x98
-  __TEXT.__oslogstring: 0x1a3a
+  __TEXT.__swift5_capture: 0xe28
+  __TEXT.__oslogstring: 0x1a71
   __TEXT.__swift_as_entry: 0x74
   __TEXT.__swift_as_ret: 0x50
   __TEXT.__swift_as_cont: 0x94
   __TEXT.__swift5_mpenum: 0x10
   __TEXT.__gcc_except_tab: 0xce4
   __TEXT.__ustring: 0x124
-  __TEXT.__unwind_info: 0x5720
-  __TEXT.__eh_frame: 0x1cb0
+  __TEXT.__unwind_info: 0x57a8
+  __TEXT.__eh_frame: 0x1ce8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x3f70
+  __DATA_CONST.__const: 0x3f30
   __DATA_CONST.__objc_classlist: 0x788
   __DATA_CONST.__objc_catlist: 0xe8
   __DATA_CONST.__objc_protolist: 0x348
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x7850
+  __DATA_CONST.__objc_selrefs: 0x7960
   __DATA_CONST.__objc_protorefs: 0xc0
   __DATA_CONST.__objc_superrefs: 0x518
   __DATA_CONST.__objc_arraydata: 0x300
-  __DATA_CONST.__got: 0xe98
-  __AUTH_CONST.__const: 0x6060
-  __AUTH_CONST.__cfstring: 0x7e00
-  __AUTH_CONST.__objc_const: 0x1f108
-  __AUTH_CONST.__objc_intobj: 0x150
-  __AUTH_CONST.__objc_doubleobj: 0x1e0
+  __DATA_CONST.__got: 0xea8
+  __AUTH_CONST.__const: 0x61d8
+  __AUTH_CONST.__cfstring: 0x7d60
+  __AUTH_CONST.__objc_const: 0x1f360
   __AUTH_CONST.__objc_arrayobj: 0x120
   __AUTH_CONST.__objc_dictobj: 0x168
-  __AUTH_CONST.__auth_got: 0x1958
-  __AUTH.__objc_data: 0x49e0
-  __AUTH.__data: 0x1b70
-  __DATA.__objc_ivar: 0x10e4
-  __DATA.__data: 0x4880
-  __DATA.__bss: 0x6ad0
+  __AUTH_CONST.__objc_intobj: 0x150
+  __AUTH_CONST.__objc_doubleobj: 0x1e0
+  __AUTH_CONST.__auth_got: 0x1988
+  __AUTH.__objc_data: 0x4838
+  __AUTH.__data: 0x1b48
+  __DATA.__objc_ivar: 0x1108
+  __DATA.__data: 0x48a0
+  __DATA.__bss: 0x6c48
   __DATA.__common: 0x10
-  __DATA_DIRTY.__objc_data: 0x690
+  __DATA_DIRTY.__objc_data: 0x818
+  __DATA_DIRTY.__data: 0x30
   __DATA_DIRTY.__bss: 0x48
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/CoreData.framework/CoreData

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: C07414C0-9764-3272-860B-C005B07CDCA0
-  Functions: 9565
-  Symbols:   11128
-  CStrings:  1584
+  UUID: 7E9A3584-1F16-3101-8789-51C072415229
+  Functions: 9643
+  Symbols:   11178
+  CStrings:  1580
 
Symbols:
+ +[PXAssetActionMenuBuilder _submenuWithTitle:systemImageName:actionTypes:actionManager:topRowActionTypesSet:titleOverrides:shouldInlineSingleAction:]
+ +[PXBadgeHelper setSharedAlbumBadgeSymbolName:]
+ +[PXBadgeHelper sharedAlbumBadgeImageMini]
+ +[PXBadgeHelper sharedAlbumBadgeImage]
+ +[PXBadgeHelper sharedAlbumBadgeSymbolName]
+ -[PXActionPerformer dismissHostViewControllerWithCompletionHandler:]
+ -[PXActionPerformer setWaitsForAsynchronousWork:]
+ -[PXActionPerformer waitsForAsynchronousWork]
+ -[PXAssetActionManager objectReferenceOverridesSelection]
+ -[PXAssetActionManager setObjectReferenceOverridesSelection:]
+ -[PXBaseDisplayCollection px_allowsScopedSearch]
+ -[PXExtendedTraitCollection _setVerticalBarEdge:]
+ -[PXExtendedTraitCollection _updateVerticalBarEdgeIfNeeded]
+ -[PXExtendedTraitCollection backingLayoutMargins]
+ -[PXExtendedTraitCollection backingSafeAreaInsets]
+ -[PXExtendedTraitCollection invalidateVerticalBarEdge]
+ -[PXExtendedTraitCollection verticalBarEdge]
+ -[PXExtendedTraitCollection(PlatformSpecific) getVerticalBarEdge:]
+ -[PXFeatureSpec verticalBarEdge]
+ -[PXMediaProvider setSearchResultContextualVideoThumbnailIdentifiers:]
+ -[PXSyntheticUIMediaProvider delaysImageRequests]
+ -[PXSyntheticUIMediaProvider setDelaysImageRequests:]
+ -[PXUserDefaults allPhotosLibraryPreferredIndividualItemsColumnWidth]
+ -[PXUserDefaults capturedByMe]
+ -[PXUserDefaults photosGridPreferredIndividualItemsColumnWidth]
+ -[PXUserDefaults searchPreferredIndividualItemsColumnWidth]
+ -[PXUserDefaults setAllPhotosLibraryPreferredIndividualItemsColumnWidth:]
+ -[PXUserDefaults setCapturedByMe:]
+ -[PXUserDefaults setPhotosGridPreferredIndividualItemsColumnWidth:]
+ -[PXUserDefaults setSearchPreferredIndividualItemsColumnWidth:]
+ -[PXUserTransformView setUserAffineTransform:asUserZoom:]
+ -[PXViewControllerExtendedTraitCollection backingLayoutMargins]
+ -[PXViewControllerExtendedTraitCollection backingSafeAreaInsets]
+ -[UIScrollView(PhotosUICore) px_setPocketPreferredUserInterfaceStyle:forEdges:]
+ -[UIScrollView(PhotosUICore) px_setTopEdgePocketHidden:]
+ GCC_except_table1009
+ GCC_except_table1097
+ GCC_except_table1122
+ GCC_except_table1156
+ GCC_except_table117
+ GCC_except_table1174
+ GCC_except_table1206
+ GCC_except_table1284
+ GCC_except_table1294
+ GCC_except_table142
+ GCC_except_table147
+ GCC_except_table1563
+ GCC_except_table1565
+ GCC_except_table1600
+ GCC_except_table1623
+ GCC_except_table180
+ GCC_except_table1895
+ GCC_except_table190
+ GCC_except_table1959
+ GCC_except_table2008
+ GCC_except_table2173
+ GCC_except_table224
+ GCC_except_table2428
+ GCC_except_table2432
+ GCC_except_table2435
+ GCC_except_table2438
+ GCC_except_table2446
+ GCC_except_table2450
+ GCC_except_table2457
+ GCC_except_table2459
+ GCC_except_table2461
+ GCC_except_table2463
+ GCC_except_table2465
+ GCC_except_table2467
+ GCC_except_table2469
+ GCC_except_table2475
+ GCC_except_table2511
+ GCC_except_table2512
+ GCC_except_table2525
+ GCC_except_table257
+ GCC_except_table2590
+ GCC_except_table2592
+ GCC_except_table2879
+ GCC_except_table3030
+ GCC_except_table3228
+ GCC_except_table3301
+ GCC_except_table3392
+ GCC_except_table3640
+ GCC_except_table3651
+ GCC_except_table3724
+ GCC_except_table3726
+ GCC_except_table3737
+ GCC_except_table3740
+ GCC_except_table3759
+ GCC_except_table3764
+ GCC_except_table3772
+ GCC_except_table3776
+ GCC_except_table3780
+ GCC_except_table3967
+ GCC_except_table3988
+ GCC_except_table3997
+ GCC_except_table3999
+ GCC_except_table4016
+ GCC_except_table4044
+ GCC_except_table4087
+ GCC_except_table4088
+ GCC_except_table4091
+ GCC_except_table438
+ GCC_except_table452
+ GCC_except_table456
+ GCC_except_table4574
+ GCC_except_table463
+ GCC_except_table470
+ GCC_except_table485
+ GCC_except_table492
+ GCC_except_table4933
+ GCC_except_table506
+ GCC_except_table5159
+ GCC_except_table5232
+ GCC_except_table5253
+ GCC_except_table5278
+ GCC_except_table614
+ GCC_except_table691
+ GCC_except_table692
+ GCC_except_table822
+ GCC_except_table826
+ GCC_except_table842
+ GCC_except_table902
+ _MGCopyAnswer
+ _MGIsDeviceOfType
+ _OBJC_IVAR_$_PXActionPerformer._waitsForAsynchronousWork
+ _OBJC_IVAR_$_PXAssetActionManager._objectReferenceOverridesSelection
+ _OBJC_IVAR_$_PXExtendedTraitCollection._verticalBarEdge
+ _OBJC_IVAR_$_PXFeatureSpec._verticalBarEdge
+ _OBJC_IVAR_$_PXSyntheticUIMediaProvider._delaysImageRequests
+ _OBJC_IVAR_$_PXUserDefaults._allPhotosLibraryPreferredIndividualItemsColumnWidth
+ _OBJC_IVAR_$_PXUserDefaults._capturedByMe
+ _OBJC_IVAR_$_PXUserDefaults._photosGridPreferredIndividualItemsColumnWidth
+ _OBJC_IVAR_$_PXUserDefaults._searchPreferredIndividualItemsColumnWidth
+ _PXApplyVerticalBarEdgePaddingIfNeeded
+ _PXBarButtonItemPreferredAxis
+ _PXBarButtonItemSetPreferredAxis
+ _PXBoundaryLayoutRegions
+ _PXDeviceIsV68
+ _PXDeviceIsV68.isV68
+ _PXDeviceIsV68.onceToken
+ _PXEnhancedLandscapeBarEnabled
+ _PXHasCenteredBoundaryLayoutRegion
+ _PXHasVerticalBar
+ _PXHasVerticalBarEdge
+ _PXHasVerticalStatusBar
+ _PXImageFromCGImageWithSize
+ _PXUserDefaultsCapturedByMe
+ _UIAccessibilityTraitHeader
+ __OBJC_$_CATEGORY_CLASS_METHODS_UIViewController_$_PXExtendedTraitCollection
+ __OBJC_$_CATEGORY_NSObject_$_PhotosUIFoundation
+ __OBJC_$_CATEGORY_NSValue_$_PXDisplayAsset
+ __OBJC_$_CATEGORY_UINavigationController_$_PhotosDetailsNavigation
+ __OBJC_$_CATEGORY_UIViewController_$_PXExtendedTraitCollection
+ __OBJC_$_CATEGORY_UIView_$_PhotosUICoreScrolling
+ __OBJC_$_CLASS_METHODS_NSObject(PhotosUIFoundation|PXAssertAdditions|PXReusableObject)
+ __OBJC_$_CLASS_METHODS_NSValue(PXDisplayAsset|PXEdgeInsets|PXViewSpecDescriptor|PXSimpleIndexPath|PXTileGeometry)
+ __OBJC_$_CLASS_METHODS_UIView(PhotosUICoreScrolling|PhotosUIFoundation)
+ __OBJC_$_INSTANCE_METHODS_NSObject(PhotosUIFoundation|PXAssertAdditions|PXReusableObject)
+ __OBJC_$_INSTANCE_METHODS_NSValue(PXDisplayAsset|PXEdgeInsets|PXViewSpecDescriptor|PXSimpleIndexPath|PXTileGeometry)
+ __OBJC_$_INSTANCE_METHODS_PXAssetsDataSource(DisplayAsset|FetchResultInfo)
+ __OBJC_$_INSTANCE_METHODS_PXExtendedTraitCollection(SwiftImplementation|PlatformSpecific|PXExtendedTraitCollectionSnapshot)
+ __OBJC_$_INSTANCE_METHODS_UINavigationController(PhotosDetailsNavigation|PhotosUIFoundation|PhotosUICore_PPT)
+ __OBJC_$_INSTANCE_METHODS_UIView(PhotosUICoreScrolling|PhotosUIFoundation)
+ __OBJC_$_INSTANCE_METHODS_UIViewController(PXExtendedTraitCollection|PhotosDetailsNavigation|PhotosUIFoundation)
+ __OBJC_CLASS_PROTOCOLS_$_PXAssetsDataSource(DisplayAsset|FetchResultInfo)
+ __OBJC_CLASS_PROTOCOLS_$_UIView(PhotosUICoreScrolling|PhotosUIFoundation)
+ __OBJC_CLASS_PROTOCOLS_$_UIViewController(PXExtendedTraitCollection|PhotosDetailsNavigation|PhotosUIFoundation)
+ __UIEnhancedLandscapeBarEnabled
+ ___68-[PXActionPerformer dismissHostViewControllerWithCompletionHandler:]_block_invoke
+ ___PXDeviceIsV68_block_invoke
+ ___block_descriptor_48_e8_32bs40r_e5_v8?0ls32l8r40l8
+ ___block_descriptor_64_e8_32s40bs48r_e12_v24?0Q8^B16ls32l8s40l8r48l8
+ __sharedAlbumBadgeSymbolName
+ _arc4random_uniform
+ _associated conformance 18PhotosUIFoundation0A18StatusSymbolEffectOSHAASQ
+ _atoi
+ _getenv
+ _symbolic Ig_
+ _symbolic _____ 18PhotosUIFoundation0A18StatusSymbolEffectO
+ _symbolic _____ 18PhotosUIFoundation40IsPXEnhancedLandscapeBarEnabledPredicateV
- -[PXFeatureSpec _fullscreenContentInsetsForWidth:]
- -[UIScrollView(PhotosUICore) px_setClearPocketStyleForAllEdges]
- -[UIScrollView(PhotosUICore) px_setPocketPreferredUserInterfaceStyleForTopEdge:]
- -[UIScrollView(PhotosUICore) px_setPocketPreferredUserInterfaceStyleForVerticalEdges:]
- GCC_except_table1131
- GCC_except_table1135
- GCC_except_table1138
- GCC_except_table1141
- GCC_except_table1149
- GCC_except_table1153
- GCC_except_table1160
- GCC_except_table1162
- GCC_except_table1164
- GCC_except_table1166
- GCC_except_table1168
- GCC_except_table1170
- GCC_except_table1172
- GCC_except_table1178
- GCC_except_table1240
- GCC_except_table1305
- GCC_except_table15
- GCC_except_table1567
- GCC_except_table1577
- GCC_except_table1602
- GCC_except_table1628
- GCC_except_table1848
- GCC_except_table1869
- GCC_except_table1878
- GCC_except_table1880
- GCC_except_table1897
- GCC_except_table1935
- GCC_except_table1936
- GCC_except_table1939
- GCC_except_table2076
- GCC_except_table2091
- GCC_except_table2109
- GCC_except_table2149
- GCC_except_table2237
- GCC_except_table2401
- GCC_except_table2619
- GCC_except_table2653
- GCC_except_table2654
- GCC_except_table2681
- GCC_except_table2950
- GCC_except_table3049
- GCC_except_table3051
- GCC_except_table3104
- GCC_except_table3118
- GCC_except_table3122
- GCC_except_table3129
- GCC_except_table3136
- GCC_except_table3151
- GCC_except_table3158
- GCC_except_table316
- GCC_except_table3172
- GCC_except_table3441
- GCC_except_table3476
- GCC_except_table3497
- GCC_except_table3577
- GCC_except_table3579
- GCC_except_table3614
- GCC_except_table3645
- GCC_except_table3649
- GCC_except_table3665
- GCC_except_table3712
- GCC_except_table3728
- GCC_except_table4028
- GCC_except_table4038
- GCC_except_table4101
- GCC_except_table411
- GCC_except_table412
- GCC_except_table4255
- GCC_except_table431
- GCC_except_table4366
- GCC_except_table4387
- GCC_except_table4392
- GCC_except_table4543
- GCC_except_table464
- GCC_except_table4662
- GCC_except_table4950
- GCC_except_table4952
- GCC_except_table4963
- GCC_except_table4966
- GCC_except_table4985
- GCC_except_table4990
- GCC_except_table4998
- GCC_except_table5002
- GCC_except_table5006
- GCC_except_table5039
- GCC_except_table5098
- GCC_except_table5124
- GCC_except_table5165
- _PXAdditionalEnhancedLandscapeEnabled
- _PXAdditionalEnhancedLandscapeSupported.onceToken
- _PXAdditionalEnhancedLandscapeSupported.supported
- _PXBarItemIdentifierAddTo
- _PXBarItemIdentifierButtonEndSpacing
- _PXBarItemIdentifierEdit
- _PXBarItemIdentifierFavorite
- _PXBarItemIdentifierSharedCollectionAddParticipants
- _PXBarItemIdentifierSharedCollectionShowShareOptions
- _PXBarItemIdentifierShowAll
- _PXBarItemIdentifierSlideshow
- _PXBarItemIdentifierSummarize
- _PXPhotosBundle.bundle
- _PXPhotosBundle.onceToken
- _PXResolvedPocketUserInterfaceStyle
- __OBJC_$_CATEGORY_CLASS_METHODS_UIView_$_PhotosUIFoundation
- __OBJC_$_CATEGORY_NSObject_$_PXReusableObject
- __OBJC_$_CATEGORY_NSValue_$_PXEdgeInsets
- __OBJC_$_CATEGORY_UINavigationController_$_PhotosUIFoundation
- __OBJC_$_CATEGORY_UIViewController_$_PhotosDetailsNavigation
- __OBJC_$_CATEGORY_UIView_$_PhotosUIFoundation
- __OBJC_$_CLASS_METHODS_NSObject(PXReusableObject|PhotosUIFoundation|PXAssertAdditions)
- __OBJC_$_CLASS_METHODS_NSValue(PXEdgeInsets|PXViewSpecDescriptor|PXTileGeometry|PXDisplayAsset|PXSimpleIndexPath)
- __OBJC_$_CLASS_METHODS_UIViewController(PhotosDetailsNavigation|PhotosUIFoundation|PXExtendedTraitCollection)
- __OBJC_$_INSTANCE_METHODS_NSObject(PXReusableObject|PhotosUIFoundation|PXAssertAdditions)
- __OBJC_$_INSTANCE_METHODS_NSValue(PXEdgeInsets|PXViewSpecDescriptor|PXTileGeometry|PXDisplayAsset|PXSimpleIndexPath)
- __OBJC_$_INSTANCE_METHODS_PXAssetsDataSource(FetchResultInfo|DisplayAsset)
- __OBJC_$_INSTANCE_METHODS_PXExtendedTraitCollection(SwiftImplementation|PXExtendedTraitCollectionSnapshot|PlatformSpecific)
- __OBJC_$_INSTANCE_METHODS_UINavigationController(PhotosUIFoundation|PhotosUICore_PPT|PhotosDetailsNavigation)
- __OBJC_$_INSTANCE_METHODS_UIView(PhotosUIFoundation|PhotosUICoreScrolling)
- __OBJC_$_INSTANCE_METHODS_UIViewController(PhotosDetailsNavigation|PhotosUIFoundation|PXExtendedTraitCollection)
- __OBJC_CATEGORY_PROTOCOLS_$_UIView_$_PhotosUIFoundation
- __OBJC_CLASS_PROTOCOLS_$_PXAssetsDataSource(FetchResultInfo|DisplayAsset)
- __OBJC_CLASS_PROTOCOLS_$_UIViewController(PhotosDetailsNavigation|PhotosUIFoundation|PXExtendedTraitCollection)
- ___PXAdditionalEnhancedLandscapeSupported_block_invoke
- ___PXPhotosBundle_block_invoke
- ___block_descriptor_48_e8_32bs40r_e5_v8?0lr40l8s32l8
- ___block_descriptor_64_e8_32o40b48r_e12_v24?0Q8^B16ls40l8s32l8r48l8
- ___swift_closure_destructor.2Tm
CStrings:
+ "%@ does not support contextual video thumbnails"
+ "1\xc1"
+ "CapturedByMe"
+ "TargetSubType"
+ "V68"
+ "V68_DEVICE_EMULATION_ENABLED"
+ "_boundaryLayoutRegions"
+ "allPhotosLibraryPreferredIndividualItemsColumnWidth"
+ "photosGridPreferredIndividualItemsColumnWidth"
+ "searchPreferredIndividualItemsColumnWidth"
+ "\xf0\xd1"
- "/System/Library/Photos/Resources/PhotosBundle.bundle"
- "1\xb1"
- "PXAdditionalEnhancedLandscape"
- "PXBarItemIdentifierAddTo"
- "PXBarItemIdentifierButtonEndSpacing"
- "PXBarItemIdentifierEdit"
- "PXBarItemIdentifierFavorite"
- "PXBarItemIdentifierSharedCollectionAddParticipants"
- "PXBarItemIdentifierSharedCollectionShowShareOptions"
- "PXBarItemIdentifierShowAll"
- "PXBarItemIdentifierSlideshow"
- "PXBarItemIdentifierSummarize"
- "isSupported"
- "\xd5"
- "\xf0\x91"
```
