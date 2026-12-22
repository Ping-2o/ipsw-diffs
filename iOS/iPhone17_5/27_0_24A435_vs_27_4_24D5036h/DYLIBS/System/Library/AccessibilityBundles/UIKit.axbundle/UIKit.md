## UIKit

> `/System/Library/AccessibilityBundles/UIKit.axbundle/UIKit`

```diff

-3048.0.0.0.0
-  __TEXT.__text: 0x15b3b8
-  __TEXT.__objc_methlist: 0xfc24
+3050.3.23.0.0
+  __TEXT.__text: 0x161d80
+  __TEXT.__objc_methlist: 0xfef4
   __TEXT.__dlopen_cstrs: 0xb8
-  __TEXT.__const: 0x1c0
-  __TEXT.__gcc_except_tab: 0x35c8
-  __TEXT.__cstring: 0x19451
-  __TEXT.__oslogstring: 0x2712
+  __TEXT.__const: 0x1d0
+  __TEXT.__gcc_except_tab: 0x3768
+  __TEXT.__cstring: 0x197e1
+  __TEXT.__oslogstring: 0x2932
   __TEXT.__ustring: 0x78
-  __TEXT.__unwind_info: 0x4308
+  __TEXT.__unwind_info: 0x44c0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1ee8
-  __DATA_CONST.__objc_classlist: 0x1b70
+  __DATA_CONST.__const: 0x1fa8
+  __DATA_CONST.__objc_classlist: 0x1ba0
   __DATA_CONST.__objc_catlist: 0x30
   __DATA_CONST.__objc_protolist: 0x88
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5d88
+  __DATA_CONST.__objc_selrefs: 0x5ee8
   __DATA_CONST.__objc_protorefs: 0x48
-  __DATA_CONST.__objc_superrefs: 0xa90
+  __DATA_CONST.__objc_superrefs: 0xac0
   __DATA_CONST.__objc_arraydata: 0x160
-  __DATA_CONST.__got: 0xfd8
-  __AUTH_CONST.__const: 0x17c0
-  __AUTH_CONST.__cfstring: 0x1e0e0
-  __AUTH_CONST.__objc_const: 0x20980
-  __AUTH_CONST.__objc_intobj: 0x210
+  __DATA_CONST.__got: 0xfe8
+  __AUTH_CONST.__const: 0x17e0
+  __AUTH_CONST.__cfstring: 0x1e480
+  __AUTH_CONST.__objc_const: 0x20ce0
+  __AUTH_CONST.__objc_intobj: 0x228
   __AUTH_CONST.__objc_dictobj: 0x140
   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0xc80
+  __AUTH.__objc_data: 0xd20
   __DATA.__objc_ivar: 0x130
   __DATA.__data: 0x6a0
-  __DATA.__bss: 0x408
-  __DATA_DIRTY.__objc_data: 0x105e0
+  __DATA.__bss: 0x428
+  __DATA_DIRTY.__objc_data: 0x10720
   __DATA_DIRTY.__common: 0x8
   __DATA_DIRTY.__bss: 0x1ea
   - /System/Library/Frameworks/Accelerate.framework/Accelerate

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libicucore.A.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 731439B9-866C-3335-9429-A7AC20AB87FC
-  Functions: 5998
-  Symbols:   11930
-  CStrings:  4215
+  UUID: 9092DEB7-8EFA-3B72-87D9-816185B3F405
+  Functions: 6097
+  Symbols:   12076
+  CStrings:  4250
 
Symbols:
+ +[UIKeyboardModeSwitcherViewAccessibility _accessibilityPerformValidations:]
+ +[UIKeyboardModeSwitcherViewAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[UIKeyboardModeSwitcherViewAccessibility(SafeCategory) safeCategoryTargetClassName]
+ +[_UINavigationItemProxyAccessibility _accessibilityPerformValidations:]
+ +[_UINavigationItemProxyAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[_UINavigationItemProxyAccessibility(SafeCategory) safeCategoryTargetClassName]
+ +[_UIRoundBatteryViewAccessibility _accessibilityPerformValidations:]
+ +[_UIRoundBatteryViewAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[_UIRoundBatteryViewAccessibility(SafeCategory) safeCategoryTargetClassName]
+ -[UIAccessibilityElementMockView accessibilitySupportsTextSelection]
+ -[UIApplicationAccessibility _accessibilityElementsForStatusBar:sorted:]
+ -[UIApplicationAccessibility _accessibilityStatusBarElements:sorted:forWindowScene:]
+ -[UIApplicationAccessibility _axFirstVisibleAccessibleElementInContainer:]
+ -[UIApplicationAccessibility _axShouldDeferOffscreenFirstFocusForElement:]
+ -[UIBarButtonItemAccessibility _axSecondaryOnlyColumnToggleLabel]
+ -[UICollectionViewAccessibility _accessibilityViewChildrenWithOptions:]
+ -[UICollectionViewCellAccessibilityElement accessibilitySupportsTextSelection]
+ -[UIDropShadowViewAccessibility _axCoversWindow]
+ -[UIDropShadowViewAccessibility _axSheetDimmingViewIsModal]
+ -[UIDropShadowViewAccessibility accessibilityViewIsModal]
+ -[UIFocusRingManagerAccessibility _axCircularFocusRingClipForView:]
+ -[UIFocusRingManagerAccessibility _axLogFocusRingPath:source:screenBounds:forItem:inView:]
+ -[UIImageAccessibility _accessibilityIdentifierWithAssetName:]
+ -[UIIndexBarAccessoryViewAccessibility _axEntryIndexNearestToContentOffset:]
+ -[UIIndexBarAccessoryViewAccessibility _axLabelForEntry:lowercaseTitle:]
+ -[UIKeyboardModeSwitcherViewAccessibility accessibilityLabel]
+ -[UIKeyboardModeSwitcherViewAccessibility accessibilityTraits]
+ -[UIKeyboardModeSwitcherViewAccessibility isAccessibilityElement]
+ -[UINavigationBarAccessibility _accessibilityHasBackButtonIndicatorOnlyStateChanged]
+ -[UINavigationBarAccessibility _axCachedBackButtonShowsOnlyIndicator]
+ -[UINavigationBarAccessibility _axSetCachedBackButtonShowsOnlyIndicator:]
+ -[UIResponderAccessibility _axFKAArrowKeysAdjustingValue]
+ -[UIScrollViewAccessibility accessibilityApplyScrollContent:sendScrollStatus:animateWithDuration:animationCurve:allowDelegateTargetRedirect:]
+ -[UIScrollViewAccessibility accessibilityApplyScrollContentOverride:sendScrollStatus:animateWithDuration:animationCurve:allowDelegateTargetRedirect:]
+ -[UISearchTextFieldAccessibility _accessibilityIsSortPriorityContainer]
+ -[UISegmentAccessibility accessibilityFrame]
+ -[UISplitViewControllerAccessibility accessibilityPerformEscape]
+ -[UISystemShellApplicationAccessibility _axDisplayIDForSystemDisplayIdentifier:]
+ -[UITabBarAccessibility accessibilityElementsHidden]
+ -[UITableViewCellAccessibility _axBoundsExcludingVerticalBar:]
+ -[UITableViewCellAccessibilityElement accessibilitySupportsTextSelection]
+ -[UITextViewAccessibility accessibilitySupportsTextSelection]
+ -[UITransitionViewAccessibility _accessibilityDimmingViewObscuresScreen]
+ -[UIViewAccessibility _accessibilityHasVerticalBar]
+ -[UIViewAccessibility _accessibilityIsInVerticalBar]
+ -[UIViewAccessibility _accessibilityUncachedModalViewBlocksView:blockerView:]
+ -[UIViewAccessibility _accessibilityVerticalBarEdge]
+ -[_AXUITextViewParagraphElement accessibilitySupportsTextSelection]
+ -[_UIButtonBarButtonAccessibility _accessibilityBackButtonShowsOnlyIndicator]
+ -[_UIButtonBarButtonAccessibility _axHitTestReachesSelfAtPoint:]
+ -[_UIButtonBarButtonAccessibility _axIsOrphanedFromBarButtonItem]
+ -[_UIButtonBarButtonAccessibility accessibilityActivationPoint]
+ -[_UIButtonBarButtonAccessibility accessibilityCustomActions]
+ -[_UIContextMenuCellContentViewAccessibility _axKeyboardShortcutView]
+ -[_UIContextMenuCellContentViewAccessibility _axLabelExcludingKeyboardShortcut]
+ -[_UIContextMenuUIControllerAccessibility _axModalPresentedByMenuActionOwnsFocusForTriggerElement:]
+ -[_UIFloatingBarContainerViewAccessibility _accessibilityUsesDefaultHitTesting]
+ -[_UIFloatingBarContainerViewAccessibility _traitCollectionHasVerticalBar]
+ -[_UIInterfaceActionCustomViewRepresentationViewAccessibility accessibilityActivate]
+ -[_UIModernBarButtonAccessibility _accessibilityOwningButtonBarButton]
+ -[_UIModernBarButtonAccessibility accessibilityLabel]
+ -[_UINavigationItemProxyAccessibility initWithDestinationNavigationItem:sourceNavigationItem:]
+ -[_UINavigationItemProxyAccessibility navigationItemUpdatedTitleContent:animated:]
+ -[_UIRemoteKeyboardPlaceholderViewAccessibility _accessibilityHitTest:withEvent:]
+ -[_UIRoundBatteryViewAccessibility _accessibilitySupportsActivateAction]
+ -[_UIRoundBatteryViewAccessibility _axInStatusBar]
+ -[_UIRoundBatteryViewAccessibility accessibilityHint]
+ -[_UIRoundBatteryViewAccessibility accessibilityLabel]
+ -[_UIRoundBatteryViewAccessibility accessibilityTraits]
+ -[_UIRoundBatteryViewAccessibility accessibilityValue]
+ -[_UIRoundBatteryViewAccessibility isAccessibilityElement]
+ -[_UIScenePresentationViewAccessibility _accessibilityHitTest:withEvent:]
+ -[_UISplitViewControllerAdaptiveImplAccessibility _axSelectedCellInView:]
+ -[_UISplitViewControllerAdaptiveImplAccessibility accessibilityPerformEscape]
+ -[_UITabButtonAccessibility _accessibilityUpdatesOnActivationAfterDelay]
+ GCC_except_table1118
+ GCC_except_table1125
+ GCC_except_table1126
+ GCC_except_table1165
+ GCC_except_table1210
+ GCC_except_table1238
+ GCC_except_table1253
+ GCC_except_table1287
+ GCC_except_table1319
+ GCC_except_table1323
+ GCC_except_table1339
+ GCC_except_table1351
+ GCC_except_table1367
+ GCC_except_table1369
+ GCC_except_table1380
+ GCC_except_table1516
+ GCC_except_table1521
+ GCC_except_table1539
+ GCC_except_table1541
+ GCC_except_table1555
+ GCC_except_table1583
+ GCC_except_table1586
+ GCC_except_table1589
+ GCC_except_table1610
+ GCC_except_table1659
+ GCC_except_table1688
+ GCC_except_table1689
+ GCC_except_table1785
+ GCC_except_table1807
+ GCC_except_table1808
+ GCC_except_table1812
+ GCC_except_table1815
+ GCC_except_table1817
+ GCC_except_table1824
+ GCC_except_table1846
+ GCC_except_table1875
+ GCC_except_table1878
+ GCC_except_table1927
+ GCC_except_table1933
+ GCC_except_table1953
+ GCC_except_table1967
+ GCC_except_table1978
+ GCC_except_table2028
+ GCC_except_table2123
+ GCC_except_table2125
+ GCC_except_table2173
+ GCC_except_table2195
+ GCC_except_table2279
+ GCC_except_table2314
+ GCC_except_table2322
+ GCC_except_table2341
+ GCC_except_table2358
+ GCC_except_table2415
+ GCC_except_table2453
+ GCC_except_table2461
+ GCC_except_table2477
+ GCC_except_table2496
+ GCC_except_table2593
+ GCC_except_table263
+ GCC_except_table2677
+ GCC_except_table2737
+ GCC_except_table2811
+ GCC_except_table2815
+ GCC_except_table2833
+ GCC_except_table2852
+ GCC_except_table2969
+ GCC_except_table3003
+ GCC_except_table3055
+ GCC_except_table3079
+ GCC_except_table3133
+ GCC_except_table3217
+ GCC_except_table3276
+ GCC_except_table3289
+ GCC_except_table3423
+ GCC_except_table3479
+ GCC_except_table3539
+ GCC_except_table3676
+ GCC_except_table3749
+ GCC_except_table3769
+ GCC_except_table3788
+ GCC_except_table3905
+ GCC_except_table3936
+ GCC_except_table3975
+ GCC_except_table4009
+ GCC_except_table4011
+ GCC_except_table4025
+ GCC_except_table403
+ GCC_except_table4033
+ GCC_except_table4047
+ GCC_except_table4048
+ GCC_except_table4078
+ GCC_except_table4102
+ GCC_except_table4111
+ GCC_except_table4131
+ GCC_except_table4136
+ GCC_except_table4144
+ GCC_except_table4146
+ GCC_except_table4161
+ GCC_except_table4175
+ GCC_except_table4214
+ GCC_except_table4232
+ GCC_except_table4238
+ GCC_except_table4250
+ GCC_except_table4272
+ GCC_except_table4279
+ GCC_except_table4418
+ GCC_except_table448
+ GCC_except_table4534
+ GCC_except_table460
+ GCC_except_table4723
+ GCC_except_table4727
+ GCC_except_table4783
+ GCC_except_table4788
+ GCC_except_table4799
+ GCC_except_table4803
+ GCC_except_table4804
+ GCC_except_table4805
+ GCC_except_table4811
+ GCC_except_table4812
+ GCC_except_table4815
+ GCC_except_table4821
+ GCC_except_table4837
+ GCC_except_table4853
+ GCC_except_table4870
+ GCC_except_table4940
+ GCC_except_table4999
+ GCC_except_table500
+ GCC_except_table510
+ GCC_except_table5116
+ GCC_except_table5127
+ GCC_except_table5143
+ GCC_except_table5168
+ GCC_except_table5170
+ GCC_except_table5175
+ GCC_except_table523
+ GCC_except_table5352
+ GCC_except_table5483
+ GCC_except_table5497
+ GCC_except_table5594
+ GCC_except_table560
+ GCC_except_table5690
+ GCC_except_table5718
+ GCC_except_table5763
+ GCC_except_table5783
+ GCC_except_table5889
+ GCC_except_table5895
+ GCC_except_table5910
+ GCC_except_table5926
+ GCC_except_table5947
+ GCC_except_table5959
+ GCC_except_table5976
+ GCC_except_table598
+ GCC_except_table612
+ GCC_except_table618
+ GCC_except_table622
+ GCC_except_table628
+ GCC_except_table659
+ GCC_except_table666
+ GCC_except_table767
+ GCC_except_table769
+ GCC_except_table772
+ GCC_except_table776
+ GCC_except_table778
+ GCC_except_table779
+ GCC_except_table781
+ GCC_except_table809
+ GCC_except_table823
+ GCC_except_table845
+ GCC_except_table918
+ _AXDeviceIsViridian
+ _AXIsHostedScene
+ _AXLocalizationForLocale
+ _AXModalBlockerHitTestCache
+ _AXModalBlockerHitTestDepth
+ _AXScrollViewTotalPages
+ _CFPreferencesGetAppBooleanValue
+ _NSStringFromCGAffineTransform
+ _OBJC_CLASS_$_UIKeyboardModeSwitcherViewAccessibility
+ _OBJC_CLASS_$__UINavigationItemProxyAccessibility
+ _OBJC_CLASS_$__UIRoundBatteryViewAccessibility
+ _OBJC_CLASS_$___UIKeyboardModeSwitcherViewAccessibility_super
+ _OBJC_CLASS_$____UINavigationItemProxyAccessibility_super
+ _OBJC_CLASS_$____UIRoundBatteryViewAccessibility_super
+ _OBJC_METACLASS_$_UIKeyboardModeSwitcherViewAccessibility
+ _OBJC_METACLASS_$__UINavigationItemProxyAccessibility
+ _OBJC_METACLASS_$__UIRoundBatteryViewAccessibility
+ _OBJC_METACLASS_$___UIKeyboardModeSwitcherViewAccessibility_super
+ _OBJC_METACLASS_$____UINavigationItemProxyAccessibility_super
+ _OBJC_METACLASS_$____UIRoundBatteryViewAccessibility_super
+ __AXFocusRingPathLoggingEnabled
+ __AXFocusRingPathLoggingEnabled.LoggingEnabled
+ __AXFocusRingPathLoggingEnabled.onceToken
+ __AXSBrailleScreenInputEnabled
+ __AXSVoiceOverTouchEnabled
+ __AXShowOnscreenKeyboardWithBrailleOverride
+ __AXTransferNavigationItemAccessibilityLabel
+ __OBJC_$_CLASS_METHODS_UIKeyboardModeSwitcherViewAccessibility(SafeCategory)
+ __OBJC_$_CLASS_METHODS__UINavigationItemProxyAccessibility(SafeCategory)
+ __OBJC_$_CLASS_METHODS__UIRoundBatteryViewAccessibility(SafeCategory)
+ __OBJC_$_INSTANCE_METHODS_UIKeyboardModeSwitcherViewAccessibility
+ __OBJC_$_INSTANCE_METHODS__UINavigationItemProxyAccessibility
+ __OBJC_$_INSTANCE_METHODS__UIRoundBatteryViewAccessibility
+ __OBJC_CLASS_RO_$_UIKeyboardModeSwitcherViewAccessibility
+ __OBJC_CLASS_RO_$__UINavigationItemProxyAccessibility
+ __OBJC_CLASS_RO_$__UIRoundBatteryViewAccessibility
+ __OBJC_CLASS_RO_$___UIKeyboardModeSwitcherViewAccessibility_super
+ __OBJC_CLASS_RO_$____UINavigationItemProxyAccessibility_super
+ __OBJC_CLASS_RO_$____UIRoundBatteryViewAccessibility_super
+ __OBJC_METACLASS_RO_$_UIKeyboardModeSwitcherViewAccessibility
+ __OBJC_METACLASS_RO_$__UINavigationItemProxyAccessibility
+ __OBJC_METACLASS_RO_$__UIRoundBatteryViewAccessibility
+ __OBJC_METACLASS_RO_$___UIKeyboardModeSwitcherViewAccessibility_super
+ __OBJC_METACLASS_RO_$____UINavigationItemProxyAccessibility_super
+ __OBJC_METACLASS_RO_$____UIRoundBatteryViewAccessibility_super
+ ___102-[UITableViewAccessibility _accessibilitySortedElementsWithinPreservingFloatingHeader:sortedElements:]_block_invoke_2
+ ___141-[UIScrollViewAccessibility accessibilityApplyScrollContent:sendScrollStatus:animateWithDuration:animationCurve:allowDelegateTargetRedirect:]_block_invoke
+ ___141-[UIScrollViewAccessibility accessibilityApplyScrollContent:sendScrollStatus:animateWithDuration:animationCurve:allowDelegateTargetRedirect:]_block_invoke_2
+ ___141-[UIScrollViewAccessibility accessibilityApplyScrollContent:sendScrollStatus:animateWithDuration:animationCurve:allowDelegateTargetRedirect:]_block_invoke_3
+ ___141-[UIScrollViewAccessibility accessibilityApplyScrollContent:sendScrollStatus:animateWithDuration:animationCurve:allowDelegateTargetRedirect:]_block_invoke_4
+ ___152-[UIKeyboardLayoutStarAccessibility continueFromInternationalActionForTouchUp:withActions:timestamp:interval:didLongPress:prevActions:executionContext:]_block_invoke_2
+ ___71-[UIKeyboardLayoutStarAccessibility _accessibilityCreateElementForKey:]_block_invoke_2
+ ___73-[_UISplitViewControllerAdaptiveImplAccessibility _axSelectedCellInView:]_block_invoke
+ ___74-[UIApplicationAccessibility _axFirstVisibleAccessibleElementInContainer:]_block_invoke
+ ___74-[UIApplicationAccessibility _axShouldDeferOffscreenFirstFocusForElement:]_block_invoke
+ ___76-[UIIndexBarAccessoryViewAccessibility _axEntryIndexNearestToContentOffset:]_block_invoke
+ ___76-[UIIndexBarAccessoryViewAccessibility _axEntryIndexNearestToContentOffset:]_block_invoke_2
+ ___77-[_UISplitViewControllerAdaptiveImplAccessibility accessibilityPerformEscape]_block_invoke
+ ___84-[UICollectionViewAccessibility _axFirstLastOpaqueHeaderElementInDirection:options:]_block_invoke
+ ___84-[_UIInterfaceActionCustomViewRepresentationViewAccessibility accessibilityActivate]_block_invoke
+ ___87-[_UINavigationBarTitleControlAccessibility _accessibilityLoadAccessibilityInformation]_block_invoke_2
+ ___87-[_UINavigationBarTitleControlAccessibility _accessibilityLoadAccessibilityInformation]_block_invoke_3
+ ___UINavigationBarAccessibility___axCachedBackButtonShowsOnlyIndicator
+ ____AXFocusRingPathLoggingEnabled_block_invoke
+ ___block_descriptor_40_e16_B16?0"UIView"8lu32l8
+ ___block_descriptor_40_e8_32r_e12_v24?08^B16lr32l8
+ ___block_descriptor_40_e8_32r_e16_B16?0"UIView"8lr32l8
+ ___block_descriptor_48_e8_32w40w_e15_"NSString"8?0lw32l8w40l8
+ ___block_descriptor_57_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48s56r_e5_v8?0lr56l8s32l8s40l8s48l8
+ ___os_log_helper_16_2_3_8_0_8_64_8_64
+ ___os_log_helper_16_3_2_8_65_8_65
+ __axBackButtonViewsShowOnlyIndicator
+ __axLogFocusRingPath:source:screenBounds:forItem:inView:.lastMessage
+ _accessibilityLocalizedStringForLanguage
+ _axLanguageOverridingAllContainedElements
+ _class_getMethodImplementation
+ _fmodf
+ _kAXSAccessibilityPreferenceDomain
+ _kCBTelemetryTriggers_block_invoke.BaseImplementation
+ _kCBTelemetryTriggers_block_invoke.onceToken
- -[UIIndexBarAccessoryViewAccessibility _accessibiityDisplayEntryNearestToContentOffset:]
- GCC_except_table1109
- GCC_except_table1116
- GCC_except_table1117
- GCC_except_table1156
- GCC_except_table1201
- GCC_except_table1229
- GCC_except_table1244
- GCC_except_table1278
- GCC_except_table1308
- GCC_except_table1321
- GCC_except_table1334
- GCC_except_table1350
- GCC_except_table1352
- GCC_except_table1363
- GCC_except_table1500
- GCC_except_table1520
- GCC_except_table1522
- GCC_except_table1536
- GCC_except_table1563
- GCC_except_table1566
- GCC_except_table1569
- GCC_except_table1590
- GCC_except_table1639
- GCC_except_table1668
- GCC_except_table1669
- GCC_except_table1764
- GCC_except_table1775
- GCC_except_table1786
- GCC_except_table1787
- GCC_except_table1791
- GCC_except_table1794
- GCC_except_table1803
- GCC_except_table1825
- GCC_except_table1854
- GCC_except_table1857
- GCC_except_table1906
- GCC_except_table1912
- GCC_except_table1932
- GCC_except_table1946
- GCC_except_table1956
- GCC_except_table2002
- GCC_except_table2096
- GCC_except_table2099
- GCC_except_table2147
- GCC_except_table2169
- GCC_except_table2253
- GCC_except_table2277
- GCC_except_table2282
- GCC_except_table2290
- GCC_except_table2326
- GCC_except_table2382
- GCC_except_table2410
- GCC_except_table2420
- GCC_except_table2427
- GCC_except_table2462
- GCC_except_table2555
- GCC_except_table261
- GCC_except_table2639
- GCC_except_table2695
- GCC_except_table2763
- GCC_except_table2767
- GCC_except_table2785
- GCC_except_table2804
- GCC_except_table2921
- GCC_except_table2954
- GCC_except_table3005
- GCC_except_table3028
- GCC_except_table3080
- GCC_except_table3164
- GCC_except_table3170
- GCC_except_table3236
- GCC_except_table3365
- GCC_except_table3366
- GCC_except_table3482
- GCC_except_table3619
- GCC_except_table3692
- GCC_except_table3711
- GCC_except_table3730
- GCC_except_table3846
- GCC_except_table3877
- GCC_except_table3914
- GCC_except_table3916
- GCC_except_table3949
- GCC_except_table3951
- GCC_except_table3965
- GCC_except_table3987
- GCC_except_table3988
- GCC_except_table401
- GCC_except_table4014
- GCC_except_table4019
- GCC_except_table4040
- GCC_except_table4049
- GCC_except_table4069
- GCC_except_table4082
- GCC_except_table4084
- GCC_except_table4100
- GCC_except_table4114
- GCC_except_table4153
- GCC_except_table4171
- GCC_except_table4177
- GCC_except_table4189
- GCC_except_table4211
- GCC_except_table4218
- GCC_except_table4356
- GCC_except_table446
- GCC_except_table4472
- GCC_except_table458
- GCC_except_table4661
- GCC_except_table4664
- GCC_except_table4665
- GCC_except_table4687
- GCC_except_table4721
- GCC_except_table4728
- GCC_except_table4737
- GCC_except_table4741
- GCC_except_table4742
- GCC_except_table4743
- GCC_except_table4750
- GCC_except_table4753
- GCC_except_table4759
- GCC_except_table4775
- GCC_except_table4807
- GCC_except_table4876
- GCC_except_table4934
- GCC_except_table494
- GCC_except_table504
- GCC_except_table5047
- GCC_except_table5058
- GCC_except_table5074
- GCC_except_table5099
- GCC_except_table5101
- GCC_except_table5106
- GCC_except_table515
- GCC_except_table5273
- GCC_except_table5401
- GCC_except_table5496
- GCC_except_table552
- GCC_except_table5592
- GCC_except_table5620
- GCC_except_table5665
- GCC_except_table5684
- GCC_except_table5790
- GCC_except_table5796
- GCC_except_table5811
- GCC_except_table5827
- GCC_except_table5848
- GCC_except_table5860
- GCC_except_table5877
- GCC_except_table590
- GCC_except_table602
- GCC_except_table604
- GCC_except_table614
- GCC_except_table620
- GCC_except_table651
- GCC_except_table658
- GCC_except_table759
- GCC_except_table761
- GCC_except_table762
- GCC_except_table764
- GCC_except_table768
- GCC_except_table771
- GCC_except_table773
- GCC_except_table801
- GCC_except_table815
- GCC_except_table837
- GCC_except_table910
- __AXSLoadAuxiliaryBundlesWithName
- ___113-[UIScrollViewAccessibility accessibilityApplyScrollContent:sendScrollStatus:animateWithDuration:animationCurve:]_block_invoke
- ___113-[UIScrollViewAccessibility accessibilityApplyScrollContent:sendScrollStatus:animateWithDuration:animationCurve:]_block_invoke_2
- ___113-[UIScrollViewAccessibility accessibilityApplyScrollContent:sendScrollStatus:animateWithDuration:animationCurve:]_block_invoke_3
- ___113-[UIScrollViewAccessibility accessibilityApplyScrollContent:sendScrollStatus:animateWithDuration:animationCurve:]_block_invoke_4
- ___63+[AXUIKitGlue _accessibilityInitializeSubclassRuntimeOverrides]_block_invoke_11
- ___88-[UIIndexBarAccessoryViewAccessibility _accessibiityDisplayEntryNearestToContentOffset:]_block_invoke
- ___88-[UIIndexBarAccessoryViewAccessibility _accessibiityDisplayEntryNearestToContentOffset:]_block_invoke_2
- ___block_descriptor_72_e8_32s40s48s56s64r_e5_v8?0lr64l8s32l8s40l8s48l8s56l8
- __accessibilityInitializeSubclassRuntimeOverrides.auxiliaryOnceToken
- _kCoreBrightnessDisplayInfoDisplayBuiltIn_block_invoke.BaseImplementation
- _kCoreBrightnessDisplayInfoDisplayBuiltIn_block_invoke.onceToken
CStrings:
+ "AXLogFocusRingPaths"
+ "AXProxyDestinationNavigationItem"
+ "Escape revealed column %ld; selected cell: %@, focusing: %@"
+ "FKA ring path item=%@ source=%@ ringView=%@ ringViewScreen=%@ ringViewTransform=%@ itemFrame=%@ sourceScreenBounds=%@ ringBounds=%@"
+ "No local children for remote %{private}@, fell back to remote first/last %{private}@"
+ "Not using remote element for scene %@ — client process is suspended"
+ "SheetGrabber"
+ "Suppressing onscreen keyboard show because a braille display is active"
+ "UIKeyboardModeSwitcherView"
+ "UIKeyboardModeSwitcherViewAccessibility"
+ "UITraitCollection"
+ "_UIKeyboardShortcutView"
+ "_UINavigationItemProxy"
+ "_UINavigationItemProxyAccessibility"
+ "_UIRoundBatteryView"
+ "_UIRoundBatteryViewAccessibility"
+ "_accessibilityBackButtonShowsOnlyIndicator"
+ "_accessibilityPreferredFocusedWindow"
+ "_handlePrimaryEdgeBarButtonItem:"
+ "_isInVerticalBar"
+ "_mirroredView"
+ "_renderingEnvironment"
+ "_renderingEnvironment.systemDisplayIdentifier"
+ "_visualProvider.contentView"
+ "accessibilityPath"
+ "columnToggleItemType"
+ "dimmingView"
+ "initWithDestinationNavigationItem:sourceNavigationItem:"
+ "inputLabel"
+ "keyShortcutInputView"
+ "keyboardModeSwitcherView"
+ "modifiersLabel"
+ "navigationItemUpdatedTitleContent:animated:"
+ "orientation"
+ "rdar://179296860 First-focus deferred off-screen element %{private}@ to visible %{private}@ in a pre-scrolled container"
+ "rdar://179296860 First-focus resolved to an off-screen element inside a scrolled-away container (expected a visible element): %{private}@"
+ "splitViewController"
+ "status.battery.charging.on.hold"
+ "status.battery.full"
+ "trash.fill"
+ "verticalBarEdge"
- "UIIndexBarDisplayEntry"
- "_imageButton"
- "_titleButton"
- "displayEntries"
- "entry"
- "entryIndex"
```
