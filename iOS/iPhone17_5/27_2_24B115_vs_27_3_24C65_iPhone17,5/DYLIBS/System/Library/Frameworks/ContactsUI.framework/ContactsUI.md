## ContactsUI

> `/System/Library/Frameworks/ContactsUI.framework/ContactsUI`

```diff

-1463.200.91.2.1
-  __TEXT.__text: 0x388b3c
-  __TEXT.__objc_methlist: 0x397ec
-  __TEXT.__dlopen_cstrs: 0x183b
-  __TEXT.__const: 0xc550
-  __TEXT.__oslogstring: 0xb2e1
+1463.300.53.0.0
+  __TEXT.__text: 0x38beb8
+  __TEXT.__objc_methlist: 0x3975c
+  __TEXT.__dlopen_cstrs: 0x183f
+  __TEXT.__const: 0xc500
+  __TEXT.__oslogstring: 0xb47d
   __TEXT.__swift5_typeref: 0xeff2
-  __TEXT.__cstring: 0x13955
+  __TEXT.__cstring: 0x139ce
   __TEXT.__constg_swiftt: 0x5620
-  __TEXT.__swift5_reflstr: 0x3a11
+  __TEXT.__swift5_reflstr: 0x3a21
   __TEXT.__swift5_fieldmd: 0x35f0
   __TEXT.__swift5_builtin: 0x230
   __TEXT.__swift5_assocty: 0xeb8

   __TEXT.__swift_as_cont: 0x1e8
   __TEXT.__swift5_mpenum: 0x8
   __TEXT.__swift5_protos: 0x18
-  __TEXT.__gcc_except_tab: 0x330c
+  __TEXT.__gcc_except_tab: 0x33b8
   __TEXT.__ustring: 0x79a
-  __TEXT.__unwind_info: 0xdde8
+  __TEXT.__unwind_info: 0xde60
   __TEXT.__eh_frame: 0x260c
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x6840
-  __DATA_CONST.__objc_classlist: 0x1778
+  __DATA_CONST.__const: 0x6970
+  __DATA_CONST.__objc_classlist: 0x1770
   __DATA_CONST.__objc_catlist: 0x130
-  __DATA_CONST.__objc_protolist: 0x980
+  __DATA_CONST.__objc_protolist: 0x970
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x187d0
+  __DATA_CONST.__objc_selrefs: 0x18898
   __DATA_CONST.__objc_protorefs: 0x1a8
   __DATA_CONST.__objc_superrefs: 0xf38
   __DATA_CONST.__objc_arraydata: 0x5f0
   __DATA_CONST.__got: 0x2bb8
-  __AUTH_CONST.__const: 0xa5b0
-  __AUTH_CONST.__cfstring: 0xba80
-  __AUTH_CONST.__objc_const: 0x59740
+  __AUTH_CONST.__const: 0xa5d0
+  __AUTH_CONST.__cfstring: 0xbb00
+  __AUTH_CONST.__objc_const: 0x593b0
   __AUTH_CONST.__objc_doubleobj: 0xd0
   __AUTH_CONST.__objc_intobj: 0x498
   __AUTH_CONST.__objc_arrayobj: 0x2b8
   __AUTH_CONST.__objc_dictobj: 0x78
-  __AUTH_CONST.__auth_got: 0x2d00
-  __AUTH.__objc_data: 0xfab8
+  __AUTH_CONST.__auth_got: 0x2cf8
+  __AUTH.__objc_data: 0xfa68
   __AUTH.__data: 0x3610
-  __DATA.__objc_ivar: 0x3c84
-  __DATA.__data: 0xaeb8
+  __DATA.__objc_ivar: 0x3cbc
+  __DATA.__data: 0xae28
   __DATA.__bss: 0xa5a8
   __DATA.__common: 0x358
   __DATA_DIRTY.__objc_data: 0x2318

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 24492
-  Symbols:   34220
-  CStrings:  3250
+  Functions: 24531
+  Symbols:   34267
+  CStrings:  3263
 
Symbols:
+ +[CNSharedLayout isUIKitEnhancedLandscapeBarEnabled]
+ -[CNAccountsAndGroupsCell hasVisibleLeadingAccessoryForEditing:]
+ -[CNAccountsAndGroupsCell setAccessories:]
+ -[CNAccountsAndGroupsCell setTitleTextViewLeadingConstraint:]
+ -[CNAccountsAndGroupsCell titleTextViewLeadingConstraint]
+ -[CNAccountsAndGroupsCell titleTextViewLeadingPaddingForEditing:]
+ -[CNAccountsAndGroupsCell titleTextViewLeadingPadding]
+ -[CNAccountsAndGroupsCell updateConfigurationUsingState:]
+ -[CNAccountsAndGroupsCell updateTitleTextViewLeadingConstraintForEditing:]
+ -[CNAccountsAndGroupsViewController restoreAccessoriesForCell:]
+ -[CNContactListBannerView hostLeadingSafeAreaInset]
+ -[CNContactListBannerView labelInsetForAvatarInset:]
+ -[CNContactListBannerView layoutSubviews]
+ -[CNContactListBannerView refreshLeadingConstraints]
+ -[CNContactListBannerView refreshLeadingInsets]
+ -[CNContactListViewController avatarLeadingOffsetForBannerView:]
+ -[CNContactListViewController bannerLeadingInsetCacheKey]
+ -[CNContactListViewController cachedBannerContentSizeCategory]
+ -[CNContactListViewController cachedBannerLeadingInset]
+ -[CNContactListViewController cancelPendingScrollRestoration]
+ -[CNContactListViewController contact:hasIdentifier:]
+ -[CNContactListViewController dataSourceIndexPathForGlobalIndex:]
+ -[CNContactListViewController dataSourceIndexPathForLoadedContact:]
+ -[CNContactListViewController globalIndexForDataSourceIndexPath:]
+ -[CNContactListViewController highlightDisplayedContact:]
+ -[CNContactListViewController pendingScrollRestorationCancellation]
+ -[CNContactListViewController pendingScrollRestorationCompletion]
+ -[CNContactListViewController pendingScrollRestorationDataRetry]
+ -[CNContactListViewController pendingScrollRestorationFinalPass]
+ -[CNContactListViewController pendingScrollRestorationIdentifier]
+ -[CNContactListViewController pendingScrollRestorationIndex]
+ -[CNContactListViewController pendingScrollRestorationOffset]
+ -[CNContactListViewController pendingScrollRestorationRelease]
+ -[CNContactListViewController performPendingScrollRestorationFinalPass]
+ -[CNContactListViewController releasePendingScrollRestoration]
+ -[CNContactListViewController restoreTopVisibleContactIdentifier:offset:index:completion:]
+ -[CNContactListViewController setBannerLeadingInsetCacheKey:]
+ -[CNContactListViewController setCachedBannerContentSizeCategory:]
+ -[CNContactListViewController setCachedBannerLeadingInset:]
+ -[CNContactListViewController setHasVerticalBar:]
+ -[CNContactListViewController setPendingScrollRestorationCancellation:]
+ -[CNContactListViewController setPendingScrollRestorationCompletion:]
+ -[CNContactListViewController setPendingScrollRestorationDataRetry:]
+ -[CNContactListViewController setPendingScrollRestorationFinalPass:]
+ -[CNContactListViewController setPendingScrollRestorationIdentifier:]
+ -[CNContactListViewController setPendingScrollRestorationIndex:]
+ -[CNContactListViewController setPendingScrollRestorationOffset:]
+ -[CNContactListViewController setPendingScrollRestorationRelease:]
+ -[CNContactListViewController topVisibleContactIdentifierWithOffset:index:]
+ -[CNContactListViewController trailingViewControllerHasVerticalBar]
+ -[CNContactNavigationController isServerFilterDataSource]
+ -[CNContactStoreDataSource indexPathForLoadedContact:]
+ -[CNContactStoreSnapshot loadedIndexPathForIdentifiers:]
+ -[CNContactViewServiceViewController confirmSaveThenToggleEditing]
+ -[CNContactViewServiceViewController finishSaveConfirmation:]
+ -[CNContactViewServiceViewController hostApplicationName]
+ -[CNContactViewServiceViewController isPresentingConfirmation:]
+ -[CNContactViewServiceViewController pendingSaveConfirmation]
+ -[CNContactViewServiceViewController presentSaveConfirmation:]
+ -[CNContactViewServiceViewController setPendingSaveConfirmation:]
+ -[CNContactViewServiceViewController toggleEditingRequestedByHost]
+ -[CNSensitiveContentAnalysisManager shouldLoadSensitivityAnalysisFor:]
+ -[CNSharedLayout hasVerticalBarForTraitCollection:]
+ GCC_except_table100
+ GCC_except_table10002
+ GCC_except_table10040
+ GCC_except_table10055
+ GCC_except_table10060
+ GCC_except_table10234
+ GCC_except_table10240
+ GCC_except_table10462
+ GCC_except_table10663
+ GCC_except_table10677
+ GCC_except_table10691
+ GCC_except_table10949
+ GCC_except_table10951
+ GCC_except_table11020
+ GCC_except_table11021
+ GCC_except_table11022
+ GCC_except_table11037
+ GCC_except_table11319
+ GCC_except_table11325
+ GCC_except_table11377
+ GCC_except_table11381
+ GCC_except_table1155
+ GCC_except_table1157
+ GCC_except_table11586
+ GCC_except_table11773
+ GCC_except_table11778
+ GCC_except_table11781
+ GCC_except_table11791
+ GCC_except_table11793
+ GCC_except_table11794
+ GCC_except_table11804
+ GCC_except_table11818
+ GCC_except_table11838
+ GCC_except_table11843
+ GCC_except_table11901
+ GCC_except_table12013
+ GCC_except_table1205
+ GCC_except_table12108
+ GCC_except_table12135
+ GCC_except_table1217
+ GCC_except_table12254
+ GCC_except_table12316
+ GCC_except_table12378
+ GCC_except_table12379
+ GCC_except_table12389
+ GCC_except_table12390
+ GCC_except_table1249
+ GCC_except_table12817
+ GCC_except_table12834
+ GCC_except_table12857
+ GCC_except_table13155
+ GCC_except_table13189
+ GCC_except_table13292
+ GCC_except_table13489
+ GCC_except_table13557
+ GCC_except_table13563
+ GCC_except_table13637
+ GCC_except_table13638
+ GCC_except_table13646
+ GCC_except_table13726
+ GCC_except_table13731
+ GCC_except_table13904
+ GCC_except_table13923
+ GCC_except_table14072
+ GCC_except_table14101
+ GCC_except_table14102
+ GCC_except_table14236
+ GCC_except_table14323
+ GCC_except_table14330
+ GCC_except_table14367
+ GCC_except_table14622
+ GCC_except_table14625
+ GCC_except_table14731
+ GCC_except_table14750
+ GCC_except_table15017
+ GCC_except_table15092
+ GCC_except_table15213
+ GCC_except_table15217
+ GCC_except_table15292
+ GCC_except_table15358
+ GCC_except_table15366
+ GCC_except_table15368
+ GCC_except_table15374
+ GCC_except_table15393
+ GCC_except_table15395
+ GCC_except_table15564
+ GCC_except_table15709
+ GCC_except_table15713
+ GCC_except_table15731
+ GCC_except_table1576
+ GCC_except_table15781
+ GCC_except_table15904
+ GCC_except_table16211
+ GCC_except_table16226
+ GCC_except_table16242
+ GCC_except_table16255
+ GCC_except_table16256
+ GCC_except_table16260
+ GCC_except_table16261
+ GCC_except_table16281
+ GCC_except_table16357
+ GCC_except_table1640
+ GCC_except_table1645
+ GCC_except_table1649
+ GCC_except_table16755
+ GCC_except_table16757
+ GCC_except_table16766
+ GCC_except_table16861
+ GCC_except_table16924
+ GCC_except_table16964
+ GCC_except_table17094
+ GCC_except_table17381
+ GCC_except_table17385
+ GCC_except_table17869
+ GCC_except_table17887
+ GCC_except_table17939
+ GCC_except_table17949
+ GCC_except_table17957
+ GCC_except_table17995
+ GCC_except_table18015
+ GCC_except_table18037
+ GCC_except_table18051
+ GCC_except_table18056
+ GCC_except_table18063
+ GCC_except_table18064
+ GCC_except_table18091
+ GCC_except_table18219
+ GCC_except_table18229
+ GCC_except_table18245
+ GCC_except_table18249
+ GCC_except_table18253
+ GCC_except_table18255
+ GCC_except_table18301
+ GCC_except_table1836
+ GCC_except_table18399
+ GCC_except_table18513
+ GCC_except_table18570
+ GCC_except_table18571
+ GCC_except_table18578
+ GCC_except_table18583
+ GCC_except_table18597
+ GCC_except_table18600
+ GCC_except_table18625
+ GCC_except_table18633
+ GCC_except_table18665
+ GCC_except_table18666
+ GCC_except_table18677
+ GCC_except_table18684
+ GCC_except_table18685
+ GCC_except_table18688
+ GCC_except_table18690
+ GCC_except_table18692
+ GCC_except_table18705
+ GCC_except_table18846
+ GCC_except_table1890
+ GCC_except_table18902
+ GCC_except_table2113
+ GCC_except_table2196
+ GCC_except_table2902
+ GCC_except_table2971
+ GCC_except_table3049
+ GCC_except_table3050
+ GCC_except_table3051
+ GCC_except_table3166
+ GCC_except_table3296
+ GCC_except_table3468
+ GCC_except_table3470
+ GCC_except_table3603
+ GCC_except_table3605
+ GCC_except_table364
+ GCC_except_table3683
+ GCC_except_table369
+ GCC_except_table376
+ GCC_except_table3803
+ GCC_except_table392
+ GCC_except_table394
+ GCC_except_table397
+ GCC_except_table398
+ GCC_except_table399
+ GCC_except_table4020
+ GCC_except_table4021
+ GCC_except_table4192
+ GCC_except_table4234
+ GCC_except_table4268
+ GCC_except_table4388
+ GCC_except_table4478
+ GCC_except_table4752
+ GCC_except_table4756
+ GCC_except_table4802
+ GCC_except_table4834
+ GCC_except_table4840
+ GCC_except_table5016
+ GCC_except_table5057
+ GCC_except_table5131
+ GCC_except_table5132
+ GCC_except_table5138
+ GCC_except_table5140
+ GCC_except_table5195
+ GCC_except_table5215
+ GCC_except_table5256
+ GCC_except_table5264
+ GCC_except_table5265
+ GCC_except_table5329
+ GCC_except_table5333
+ GCC_except_table5477
+ GCC_except_table5866
+ GCC_except_table5875
+ GCC_except_table5966
+ GCC_except_table5994
+ GCC_except_table6002
+ GCC_except_table6117
+ GCC_except_table6290
+ GCC_except_table6436
+ GCC_except_table6452
+ GCC_except_table6752
+ GCC_except_table6791
+ GCC_except_table6864
+ GCC_except_table7043
+ GCC_except_table7048
+ GCC_except_table7187
+ GCC_except_table7264
+ GCC_except_table738
+ GCC_except_table739
+ GCC_except_table7408
+ GCC_except_table746
+ GCC_except_table7661
+ GCC_except_table7759
+ GCC_except_table783
+ GCC_except_table8182
+ GCC_except_table822
+ GCC_except_table824
+ GCC_except_table8242
+ GCC_except_table8276
+ GCC_except_table8327
+ GCC_except_table8365
+ GCC_except_table8417
+ GCC_except_table8461
+ GCC_except_table8844
+ GCC_except_table8887
+ GCC_except_table8952
+ GCC_except_table8958
+ GCC_except_table9126
+ GCC_except_table9161
+ GCC_except_table9201
+ GCC_except_table9225
+ GCC_except_table924
+ GCC_except_table9290
+ GCC_except_table9419
+ GCC_except_table9423
+ GCC_except_table9550
+ GCC_except_table9556
+ GCC_except_table9562
+ GCC_except_table9566
+ GCC_except_table9569
+ GCC_except_table9574
+ GCC_except_table958
+ GCC_except_table9584
+ GCC_except_table9587
+ GCC_except_table9601
+ GCC_except_table9607
+ GCC_except_table9610
+ GCC_except_table9613
+ GCC_except_table9615
+ GCC_except_table97
+ GCC_except_table970
+ GCC_except_table9821
+ GCC_except_table9829
+ GCC_except_table9904
+ GCC_except_table9907
+ _CNBannerLeadingInsetToTarget
+ _OBJC_CLASS_$_CNLaunchServices
+ _OBJC_IVAR_$_CNAccountsAndGroupsCell._titleTextViewLeadingConstraint
+ _OBJC_IVAR_$_CNContactContentUnitaryViewController._lastKnownVerticalBarState
+ _OBJC_IVAR_$_CNContactListViewController._bannerLeadingInsetCacheKey
+ _OBJC_IVAR_$_CNContactListViewController._cachedBannerContentSizeCategory
+ _OBJC_IVAR_$_CNContactListViewController._cachedBannerLeadingInset
+ _OBJC_IVAR_$_CNContactListViewController._pendingScrollRestorationCancellation
+ _OBJC_IVAR_$_CNContactListViewController._pendingScrollRestorationCompletion
+ _OBJC_IVAR_$_CNContactListViewController._pendingScrollRestorationDataRetry
+ _OBJC_IVAR_$_CNContactListViewController._pendingScrollRestorationFinalPass
+ _OBJC_IVAR_$_CNContactListViewController._pendingScrollRestorationIdentifier
+ _OBJC_IVAR_$_CNContactListViewController._pendingScrollRestorationIndex
+ _OBJC_IVAR_$_CNContactListViewController._pendingScrollRestorationOffset
+ _OBJC_IVAR_$_CNContactListViewController._pendingScrollRestorationRelease
+ _OBJC_IVAR_$_CNContactListViewController._trailingViewControllerHasVerticalBar
+ _OBJC_IVAR_$_CNContactViewServiceViewController._pendingSaveConfirmation
+ _UIKitCoreLibraryCore.frameworkLibrary
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_CNContactListBannerViewDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_PHPickerViewControllerDelegate
+ ___37-[CNSharedLayout setTraitCollection:]_block_invoke
+ ___38-[CNContactListViewController dealloc]_block_invoke
+ ___52+[CNSharedLayout isUIKitEnhancedLandscapeBarEnabled]_block_invoke
+ ___53-[CNContactListViewController contact:hasIdentifier:]_block_invoke
+ ___54-[CNContactStoreDataSource indexPathForLoadedContact:]_block_invoke
+ ___62-[CNContactViewServiceViewController presentSaveConfirmation:]_block_invoke
+ ___64-[CNAccountsAndGroupsCell hasVisibleLeadingAccessoryForEditing:]_block_invoke
+ ___66-[CNContactViewServiceViewController confirmSaveThenToggleEditing]_block_invoke
+ ___66-[CNContactViewServiceViewController confirmSaveThenToggleEditing]_block_invoke_2
+ ___75-[CNContactListViewController topVisibleContactIdentifierWithOffset:index:]_block_invoke
+ ___75-[CNContactListViewController topVisibleContactIdentifierWithOffset:index:]_block_invoke_2
+ ___90-[CNContactListViewController restoreTopVisibleContactIdentifier:offset:index:completion:]_block_invoke
+ ___90-[CNContactListViewController restoreTopVisibleContactIdentifier:offset:index:completion:]_block_invoke_2
+ ___90-[CNContactListViewController restoreTopVisibleContactIdentifier:offset:index:completion:]_block_invoke_3
+ ___90-[CNContactListViewController restoreTopVisibleContactIdentifier:offset:index:completion:]_block_invoke_4
+ ___90-[CNContactListViewController restoreTopVisibleContactIdentifier:offset:index:completion:]_block_invoke_5
+ ___90-[CNContactListViewController restoreTopVisibleContactIdentifier:offset:index:completion:]_block_invoke_6
+ ___90-[CNContactListViewController restoreTopVisibleContactIdentifier:offset:index:completion:]_block_invoke_7
+ ___90-[CNContactListViewController restoreTopVisibleContactIdentifier:offset:index:completion:]_block_invoke_8
+ ___UIKitCoreLibraryCore_block_invoke
+ ___block_descriptor_32_e79_q24?0"UICollectionViewLayoutAttributes"8"UICollectionViewLayoutAttributes"16l
+ ___block_descriptor_33_e25_B16?0"UICellAccessory"8l
+ ___block_descriptor_40_e42_B16?0"UICollectionViewLayoutAttributes"8l
+ ___block_descriptor_48_e8_32r40w_e8_v16?0q8lr32l8w40l8
+ ___block_descriptor_48_e8_32s40w_e56_v16?0"<UIViewControllerTransitionCoordinatorContext>"8lw40l8s32l8
+ ___block_descriptor_48_e8_32w40w_e23_v16?0"UIAlertAction"8lw32l8w40l8
+ ___block_descriptor_56_e8_32bs40r48w_e8_v12?0B8lr40l8w48l8s32l8
+ ___block_descriptor_64_e8_32bs40bs48r56w_e5_v8?0lw56l8r48l8s32l8s40l8
+ ___block_descriptor_72_e8_32s40r48w_e5_B8?0lw48l8r40l8s32l8
+ ___get_UIEnhancedLandscapeBarEnabledSymbolLoc_block_invoke
+ _audit_stringUIKitCore
+ _bundleCanManageDuplicates.cn_once_object_27
+ _bundleCanManageDuplicates.cn_once_token_27
+ _descriptorForRequiredKeysForPreferredForNameMeContact.cn_once_object_14
+ _descriptorForRequiredKeysForPreferredForNameMeContact.cn_once_token_14
+ _emptyContact.cn_once_object_18
+ _emptyContact.cn_once_token_18
+ _get_UIEnhancedLandscapeBarEnabledSymbolLoc.ptr
+ _isUIKitEnhancedLandscapeBarEnabled.once
+ _isUIKitEnhancedLandscapeBarEnabled.result
+ _pathToContentUnavailableRow.cn_once_object_33
+ _pathToContentUnavailableRow.cn_once_token_33
+ _pathToCreateNewContactRow.cn_once_object_32
+ _pathToCreateNewContactRow.cn_once_token_32
+ _pathToDuplicatesBanner.cn_once_object_31
+ _pathToDuplicatesBanner.cn_once_token_31
+ _pathToLimitedAccessTipRow.cn_once_object_20
+ _pathToLimitedAccessTipRow.cn_once_token_20
- -[CNContactListBannerView updateAvatarLeadingConstraint]
- -[CNContactListBannerView updateLabelsLeadingInset]
- -[CNContactListViewController indexPathToSelect]
- -[CNContactListViewController setIndexPathToSelect:]
- -[CNContactNavigationController _updateUserActivity]
- -[CNContactNavigationController createUserActivity]
- -[CNContactNavigationController firstVisibleContact]
- -[CNContactNavigationController updateUserActivityState:]
- -[CNSensitiveContentAnalysisManager shouldUseFrameworkShieldFor:]
- -[CNToneKitPickerStyleProvider newAccessoryDisclosureIndicatorViewForTonePickerCell]
- -[CNToneKitPickerStyleProvider newAccessoryDisclosureIndicatorViewForVibrationPickerCell]
- -[CNToneKitPickerStyleProvider newBackgroundViewForSelectedTonePickerCell:]
- -[CNToneKitPickerStyleProvider newBackgroundViewForSelectedVibrationPickerCell:]
- -[CNToneKitPickerStyleProvider tonePickerCellBackgroundColor]
- -[CNToneKitPickerStyleProvider tonePickerCellHighlightedTextColor]
- -[CNToneKitPickerStyleProvider tonePickerCellTextColor]
- -[CNToneKitPickerStyleProvider tonePickerCellTextFont]
- -[CNToneKitPickerStyleProvider tonePickerCustomTableSeparatorBackdropOverlayBlendMode]
- -[CNToneKitPickerStyleProvider tonePickerCustomTableSeparatorColor]
- -[CNToneKitPickerStyleProvider tonePickerHeaderTextColor]
- -[CNToneKitPickerStyleProvider tonePickerHeaderTextFont]
- -[CNToneKitPickerStyleProvider tonePickerHeaderTextPaddingInsets]
- -[CNToneKitPickerStyleProvider tonePickerHeaderTextShadowColor]
- -[CNToneKitPickerStyleProvider tonePickerHeaderTextShadowOffset]
- -[CNToneKitPickerStyleProvider tonePickerHeaderTextShouldBeUppercase]
- -[CNToneKitPickerStyleProvider tonePickerTableViewSeparatorStyle]
- -[CNToneKitPickerStyleProvider tonePickerUsesOpaqueBackground]
- -[CNToneKitPickerStyleProvider vibrationPickerCellBackgroundColor]
- -[CNToneKitPickerStyleProvider vibrationPickerCellHighlightedTextColor]
- -[CNToneKitPickerStyleProvider vibrationPickerCellTextColor]
- -[CNToneKitPickerStyleProvider vibrationPickerCellTextFont]
- -[CNToneKitPickerStyleProvider vibrationPickerCustomTableSeparatorBackdropOverlayBlendMode]
- -[CNToneKitPickerStyleProvider vibrationPickerCustomTableSeparatorColor]
- -[CNToneKitPickerStyleProvider vibrationPickerHeaderTextColor]
- -[CNToneKitPickerStyleProvider vibrationPickerHeaderTextFont]
- -[CNToneKitPickerStyleProvider vibrationPickerHeaderTextPaddingInsets]
- -[CNToneKitPickerStyleProvider vibrationPickerHeaderTextShadowColor]
- -[CNToneKitPickerStyleProvider vibrationPickerHeaderTextShadowOffset]
- -[CNToneKitPickerStyleProvider vibrationPickerHeaderTextShouldBeUppercase]
- -[CNToneKitPickerStyleProvider vibrationPickerTableViewSeparatorStyle]
- -[CNToneKitPickerStyleProvider vibrationPickerUsesOpaqueBackground]
- -[CNToneKitPickerStyleProvider wantsCustomTonePickerHeaderView]
- -[CNToneKitPickerStyleProvider wantsCustomVibrationPickerHeaderView]
- GCC_except_table10173
- GCC_except_table10179
- GCC_except_table10401
- GCC_except_table10602
- GCC_except_table10616
- GCC_except_table10630
- GCC_except_table10888
- GCC_except_table10890
- GCC_except_table10959
- GCC_except_table10960
- GCC_except_table10961
- GCC_except_table10976
- GCC_except_table11258
- GCC_except_table11264
- GCC_except_table11316
- GCC_except_table11320
- GCC_except_table1144
- GCC_except_table1146
- GCC_except_table11525
- GCC_except_table11712
- GCC_except_table11717
- GCC_except_table11720
- GCC_except_table11730
- GCC_except_table11732
- GCC_except_table11733
- GCC_except_table11743
- GCC_except_table11757
- GCC_except_table11777
- GCC_except_table11782
- GCC_except_table11840
- GCC_except_table1194
- GCC_except_table11952
- GCC_except_table12047
- GCC_except_table1206
- GCC_except_table12074
- GCC_except_table12193
- GCC_except_table12255
- GCC_except_table12317
- GCC_except_table12318
- GCC_except_table12328
- GCC_except_table12329
- GCC_except_table1238
- GCC_except_table12756
- GCC_except_table12773
- GCC_except_table12796
- GCC_except_table13094
- GCC_except_table13128
- GCC_except_table13231
- GCC_except_table13428
- GCC_except_table13496
- GCC_except_table13502
- GCC_except_table13576
- GCC_except_table13577
- GCC_except_table13585
- GCC_except_table13665
- GCC_except_table13670
- GCC_except_table13843
- GCC_except_table13862
- GCC_except_table14011
- GCC_except_table14040
- GCC_except_table14041
- GCC_except_table14175
- GCC_except_table14262
- GCC_except_table14269
- GCC_except_table14306
- GCC_except_table14561
- GCC_except_table14564
- GCC_except_table14670
- GCC_except_table14689
- GCC_except_table14956
- GCC_except_table15031
- GCC_except_table15152
- GCC_except_table15156
- GCC_except_table15230
- GCC_except_table15296
- GCC_except_table15304
- GCC_except_table15306
- GCC_except_table15310
- GCC_except_table15329
- GCC_except_table15331
- GCC_except_table15500
- GCC_except_table15601
- GCC_except_table1565
- GCC_except_table15681
- GCC_except_table15685
- GCC_except_table15703
- GCC_except_table15753
- GCC_except_table15876
- GCC_except_table16183
- GCC_except_table16198
- GCC_except_table16214
- GCC_except_table16227
- GCC_except_table16228
- GCC_except_table16232
- GCC_except_table16233
- GCC_except_table16253
- GCC_except_table1629
- GCC_except_table16329
- GCC_except_table1634
- GCC_except_table1638
- GCC_except_table16718
- GCC_except_table16720
- GCC_except_table16729
- GCC_except_table16824
- GCC_except_table16887
- GCC_except_table16927
- GCC_except_table17057
- GCC_except_table17344
- GCC_except_table17348
- GCC_except_table17832
- GCC_except_table17850
- GCC_except_table17902
- GCC_except_table17912
- GCC_except_table17920
- GCC_except_table17941
- GCC_except_table17958
- GCC_except_table18000
- GCC_except_table18014
- GCC_except_table18017
- GCC_except_table18019
- GCC_except_table18026
- GCC_except_table18027
- GCC_except_table18182
- GCC_except_table18192
- GCC_except_table18208
- GCC_except_table18212
- GCC_except_table18216
- GCC_except_table18218
- GCC_except_table1825
- GCC_except_table18264
- GCC_except_table18362
- GCC_except_table18476
- GCC_except_table18533
- GCC_except_table18534
- GCC_except_table18541
- GCC_except_table18546
- GCC_except_table18551
- GCC_except_table18560
- GCC_except_table18563
- GCC_except_table18596
- GCC_except_table18610
- GCC_except_table18628
- GCC_except_table18629
- GCC_except_table18640
- GCC_except_table18648
- GCC_except_table18651
- GCC_except_table18653
- GCC_except_table18655
- GCC_except_table18668
- GCC_except_table1879
- GCC_except_table18809
- GCC_except_table18865
- GCC_except_table2102
- GCC_except_table2185
- GCC_except_table2891
- GCC_except_table2960
- GCC_except_table3038
- GCC_except_table3039
- GCC_except_table3040
- GCC_except_table3155
- GCC_except_table3285
- GCC_except_table3457
- GCC_except_table3459
- GCC_except_table353
- GCC_except_table358
- GCC_except_table3592
- GCC_except_table3594
- GCC_except_table365
- GCC_except_table3672
- GCC_except_table3792
- GCC_except_table381
- GCC_except_table383
- GCC_except_table386
- GCC_except_table387
- GCC_except_table388
- GCC_except_table4009
- GCC_except_table4010
- GCC_except_table4181
- GCC_except_table4223
- GCC_except_table4257
- GCC_except_table4377
- GCC_except_table4467
- GCC_except_table4741
- GCC_except_table4745
- GCC_except_table4817
- GCC_except_table4823
- GCC_except_table4998
- GCC_except_table5039
- GCC_except_table5113
- GCC_except_table5114
- GCC_except_table5120
- GCC_except_table5122
- GCC_except_table5177
- GCC_except_table5197
- GCC_except_table5238
- GCC_except_table5246
- GCC_except_table5247
- GCC_except_table5311
- GCC_except_table5315
- GCC_except_table5459
- GCC_except_table5845
- GCC_except_table5854
- GCC_except_table5945
- GCC_except_table5973
- GCC_except_table5981
- GCC_except_table6096
- GCC_except_table6269
- GCC_except_table6415
- GCC_except_table6431
- GCC_except_table6731
- GCC_except_table6770
- GCC_except_table6843
- GCC_except_table7022
- GCC_except_table7027
- GCC_except_table7166
- GCC_except_table7243
- GCC_except_table727
- GCC_except_table728
- GCC_except_table735
- GCC_except_table7387
- GCC_except_table7644
- GCC_except_table772
- GCC_except_table7742
- GCC_except_table811
- GCC_except_table813
- GCC_except_table8144
- GCC_except_table8201
- GCC_except_table8235
- GCC_except_table8286
- GCC_except_table8357
- GCC_except_table8401
- GCC_except_table8783
- GCC_except_table8826
- GCC_except_table8891
- GCC_except_table8897
- GCC_except_table9065
- GCC_except_table9100
- GCC_except_table913
- GCC_except_table9140
- GCC_except_table9164
- GCC_except_table9229
- GCC_except_table9358
- GCC_except_table9362
- GCC_except_table947
- GCC_except_table9488
- GCC_except_table9489
- GCC_except_table9495
- GCC_except_table9501
- GCC_except_table9505
- GCC_except_table9508
- GCC_except_table9513
- GCC_except_table9523
- GCC_except_table9526
- GCC_except_table9540
- GCC_except_table9546
- GCC_except_table9552
- GCC_except_table9554
- GCC_except_table959
- GCC_except_table9760
- GCC_except_table9768
- GCC_except_table9843
- GCC_except_table9846
- GCC_except_table9941
- GCC_except_table9979
- GCC_except_table9994
- GCC_except_table9999
- _OBJC_CLASS_$_CNToneKitPickerStyleProvider
- _OBJC_IVAR_$_CNContactListViewController._indexPathToSelect
- _OBJC_METACLASS_$_CNToneKitPickerStyleProvider
- _UIImageGetTableNext
- _UIOffsetZero
- __OBJC_$_INSTANCE_METHODS_CNToneKitPickerStyleProvider
- __OBJC_$_PROP_LIST_CNToneKitPickerStyleProvider
- __OBJC_$_PROP_LIST_TKTonePickerStyleProvider
- __OBJC_$_PROP_LIST_TKVibrationPickerStyleProvider
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_TKTonePickerStyleProvider
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_TKVibrationPickerStyleProvider
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_TKTonePickerStyleProvider
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_TKVibrationPickerStyleProvider
- __OBJC_$_PROTOCOL_METHOD_TYPES_TKTonePickerStyleProvider
- __OBJC_$_PROTOCOL_METHOD_TYPES_TKVibrationPickerStyleProvider
- __OBJC_$_PROTOCOL_REFS_TKTonePickerStyleProvider
- __OBJC_$_PROTOCOL_REFS_TKVibrationPickerStyleProvider
- __OBJC_CLASS_PROTOCOLS_$_CNToneKitPickerStyleProvider
- __OBJC_CLASS_RO_$_CNToneKitPickerStyleProvider
- __OBJC_LABEL_PROTOCOL_$_TKTonePickerStyleProvider
- __OBJC_LABEL_PROTOCOL_$_TKVibrationPickerStyleProvider
- __OBJC_METACLASS_RO_$_CNToneKitPickerStyleProvider
- __OBJC_PROTOCOL_$_TKTonePickerStyleProvider
- __OBJC_PROTOCOL_$_TKVibrationPickerStyleProvider
- ___46-[CNContactListViewController viewWillAppear:]_block_invoke
- ___52-[CNContactListViewController viewDidLayoutSubviews]_block_invoke_2
- ___52-[CNContactNavigationController firstVisibleContact]_block_invoke
- ___block_descriptor_32_e42_16?0"UICollectionViewLayoutAttributes"8l
- ___getTKBackdropViewOverlayBlendModeFromUIBackdropViewOverlayBlendModeSymbolLoc_block_invoke
- _bundleCanManageDuplicates.cn_once_object_24
- _bundleCanManageDuplicates.cn_once_token_24
- _descriptorForRequiredKeysForPreferredForNameMeContact.cn_once_object_11
- _descriptorForRequiredKeysForPreferredForNameMeContact.cn_once_token_11
- _emptyContact.cn_once_object_15
- _emptyContact.cn_once_token_15
- _getTKBackdropViewOverlayBlendModeFromUIBackdropViewOverlayBlendModeSymbolLoc.ptr
- _pathToContentUnavailableRow.cn_once_object_30
- _pathToContentUnavailableRow.cn_once_token_30
- _pathToCreateNewContactRow.cn_once_object_29
- _pathToCreateNewContactRow.cn_once_token_29
- _pathToDuplicatesBanner.cn_once_object_28
- _pathToDuplicatesBanner.cn_once_token_28
- _pathToLimitedAccessTipRow.cn_once_object_17
- _pathToLimitedAccessTipRow.cn_once_token_17
CStrings:
+ "B16@?0@\"UICellAccessory\"8"
+ "B16@?0@\"UICollectionViewLayoutAttributes\"8"
+ "BOOL IsEnhancedLandscapeBarEnabled(void)"
+ "CNSharedLayout.m"
+ "Could not present the save confirmation, the host's request to commit edits was dropped"
+ "Dropping the save confirmation: editing ended while waiting for a transition"
+ "Ignoring host request to commit edits: a save confirmation is already waiting on the user"
+ "Ignoring host request to toggle editing: editing is not allowed for this contact"
+ "Ignoring save confirmation: the editing session it was raised for has ended"
+ "SAVE"
+ "SAVE_CONTACT_CONFIRMATION_MESSAGE"
+ "SAVE_CONTACT_CONFIRMATION_MESSAGE_WITH_APP_NAME"
+ "SAVE_CONTACT_CONFIRMATION_TITLE"
+ "_UIEnhancedLandscapeBarEnabled"
+ "q24@?0@\"UICollectionViewLayoutAttributes\"8@\"UICollectionViewLayoutAttributes\"16"
+ "softlink:r:path:/System/Library/PrivateFrameworks/UIKitCore.framework/UIKitCore"
+ "void *UIKitCoreLibrary(void)"
+ "\xf0s\xf0!\x81\xf0\xf0\xf0\xf0\xf0\xf0\xf0a"
- "@16@?0@\"UICollectionViewLayoutAttributes\"8"
- "TKBackdropViewOverlayBlendMode CNSoftLinkTKBackdropViewOverlayBlendModeFromUIBackdropViewOverlayBlendMode(_UIBackdropViewOverlayBlendMode)"
- "TKBackdropViewOverlayBlendModeFromUIBackdropViewOverlayBlendMode"
- "person.crop.circle.fill"
- "\xf0c\xf0!\x81\xf0\xf0\xf0\xf0\xf0\xf0\xf0a"
```
