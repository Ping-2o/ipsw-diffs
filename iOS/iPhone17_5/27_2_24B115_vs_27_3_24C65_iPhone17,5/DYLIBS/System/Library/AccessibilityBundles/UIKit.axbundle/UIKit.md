## UIKit

> `/System/Library/AccessibilityBundles/UIKit.axbundle/UIKit`

```diff

-3050.3.8.0.0
-  __TEXT.__text: 0x160034
-  __TEXT.__objc_methlist: 0xfde4
+3050.3.23.0.0
+  __TEXT.__text: 0x161d80
+  __TEXT.__objc_methlist: 0xfef4
   __TEXT.__dlopen_cstrs: 0xb8
-  __TEXT.__const: 0x1c8
-  __TEXT.__gcc_except_tab: 0x3608
-  __TEXT.__cstring: 0x19574
-  __TEXT.__oslogstring: 0x2869
+  __TEXT.__const: 0x1d0
+  __TEXT.__gcc_except_tab: 0x3768
+  __TEXT.__cstring: 0x197e1
+  __TEXT.__oslogstring: 0x2932
   __TEXT.__ustring: 0x78
-  __TEXT.__unwind_info: 0x43a8
+  __TEXT.__unwind_info: 0x44c0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1f58
-  __DATA_CONST.__objc_classlist: 0x1b90
+  __DATA_CONST.__const: 0x1fa8
+  __DATA_CONST.__objc_classlist: 0x1ba0
   __DATA_CONST.__objc_catlist: 0x30
   __DATA_CONST.__objc_protolist: 0x88
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5e58
+  __DATA_CONST.__objc_selrefs: 0x5ee8
   __DATA_CONST.__objc_protorefs: 0x48
-  __DATA_CONST.__objc_superrefs: 0xab0
+  __DATA_CONST.__objc_superrefs: 0xac0
   __DATA_CONST.__objc_arraydata: 0x160
-  __DATA_CONST.__got: 0xfe0
+  __DATA_CONST.__got: 0xfe8
   __AUTH_CONST.__const: 0x17e0
-  __AUTH_CONST.__cfstring: 0x1e1c0
-  __AUTH_CONST.__objc_const: 0x20bc0
-  __AUTH_CONST.__objc_intobj: 0x210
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
-  __DATA.__bss: 0x400
+  __DATA.__bss: 0x428
   __DATA_DIRTY.__objc_data: 0x10720
   __DATA_DIRTY.__common: 0x8
-  __DATA_DIRTY.__bss: 0x1f2
+  __DATA_DIRTY.__bss: 0x1ea
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libicucore.A.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 6055
-  Symbols:   12012
-  CStrings:  4225
+  Functions: 6097
+  Symbols:   12076
+  CStrings:  4250
 
Symbols:
+ +[_UIRoundBatteryViewAccessibility _accessibilityPerformValidations:]
+ +[_UIRoundBatteryViewAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[_UIRoundBatteryViewAccessibility(SafeCategory) safeCategoryTargetClassName]
+ -[UIBarButtonItemAccessibility _axSecondaryOnlyColumnToggleLabel]
+ -[UIFocusRingManagerAccessibility _axLogFocusRingPath:source:screenBounds:forItem:inView:]
+ -[UIImageAccessibility _accessibilityIdentifierWithAssetName:]
+ -[UIIndexBarAccessoryViewAccessibility _axEntryIndexNearestToContentOffset:]
+ -[UINavigationBarAccessibility _accessibilityHasBackButtonIndicatorOnlyStateChanged]
+ -[UINavigationBarAccessibility _axCachedBackButtonShowsOnlyIndicator]
+ -[UINavigationBarAccessibility _axSetCachedBackButtonShowsOnlyIndicator:]
+ -[UISearchTextFieldAccessibility _accessibilityIsSortPriorityContainer]
+ -[UISplitViewControllerAccessibility accessibilityPerformEscape]
+ -[UISystemShellApplicationAccessibility _axDisplayIDForSystemDisplayIdentifier:]
+ -[UITabBarAccessibility accessibilityElementsHidden]
+ -[UITableViewCellAccessibility _axBoundsExcludingVerticalBar:]
+ -[UIViewAccessibility _accessibilityHasVerticalBar]
+ -[UIViewAccessibility _accessibilityIsInVerticalBar]
+ -[UIViewAccessibility _accessibilityUncachedModalViewBlocksView:blockerView:]
+ -[UIViewAccessibility _accessibilityVerticalBarEdge]
+ -[_UIButtonBarButtonAccessibility _accessibilityBackButtonShowsOnlyIndicator]
+ -[_UIButtonBarButtonAccessibility _axIsOrphanedFromBarButtonItem]
+ -[_UIContextMenuCellContentViewAccessibility _axKeyboardShortcutView]
+ -[_UIContextMenuCellContentViewAccessibility _axLabelExcludingKeyboardShortcut]
+ -[_UIFloatingBarContainerViewAccessibility _traitCollectionHasVerticalBar]
+ -[_UIRemoteKeyboardPlaceholderViewAccessibility _accessibilityHitTest:withEvent:]
+ -[_UIRoundBatteryViewAccessibility _accessibilitySupportsActivateAction]
+ -[_UIRoundBatteryViewAccessibility _axInStatusBar]
+ -[_UIRoundBatteryViewAccessibility accessibilityHint]
+ -[_UIRoundBatteryViewAccessibility accessibilityLabel]
+ -[_UIRoundBatteryViewAccessibility accessibilityTraits]
+ -[_UIRoundBatteryViewAccessibility accessibilityValue]
+ -[_UIRoundBatteryViewAccessibility isAccessibilityElement]
+ -[_UISplitViewControllerAdaptiveImplAccessibility _axSelectedCellInView:]
+ -[_UISplitViewControllerAdaptiveImplAccessibility accessibilityPerformEscape]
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
+ GCC_except_table135
+ GCC_except_table1351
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
+ GCC_except_table170
+ GCC_except_table1785
+ GCC_except_table1796
+ GCC_except_table1807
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
+ GCC_except_table205
+ GCC_except_table2123
+ GCC_except_table2125
+ GCC_except_table2173
+ GCC_except_table2195
+ GCC_except_table2279
+ GCC_except_table2309
+ GCC_except_table2314
+ GCC_except_table2322
+ GCC_except_table2341
+ GCC_except_table2358
+ GCC_except_table2415
+ GCC_except_table2443
+ GCC_except_table2453
+ GCC_except_table2461
+ GCC_except_table2477
+ GCC_except_table2496
+ GCC_except_table2593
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
+ GCC_except_table3223
+ GCC_except_table3276
+ GCC_except_table3289
+ GCC_except_table3422
+ GCC_except_table3423
+ GCC_except_table3479
+ GCC_except_table3539
+ GCC_except_table3676
+ GCC_except_table3749
+ GCC_except_table3769
+ GCC_except_table3788
+ GCC_except_table3905
+ GCC_except_table3936
+ GCC_except_table3973
+ GCC_except_table3975
+ GCC_except_table4011
+ GCC_except_table4025
+ GCC_except_table4033
+ GCC_except_table4047
+ GCC_except_table4048
+ GCC_except_table4074
+ GCC_except_table4078
+ GCC_except_table4102
+ GCC_except_table4111
+ GCC_except_table4131
+ GCC_except_table4136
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
+ GCC_except_table4534
+ GCC_except_table4723
+ GCC_except_table4726
+ GCC_except_table4727
+ GCC_except_table4749
+ GCC_except_table4783
+ GCC_except_table4790
+ GCC_except_table4799
+ GCC_except_table4803
+ GCC_except_table4805
+ GCC_except_table4811
+ GCC_except_table4812
+ GCC_except_table4815
+ GCC_except_table4821
+ GCC_except_table4837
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
+ GCC_except_table769
+ GCC_except_table772
+ GCC_except_table778
+ GCC_except_table781
+ GCC_except_table809
+ GCC_except_table823
+ GCC_except_table845
+ GCC_except_table918
+ _AXModalBlockerHitTestCache
+ _AXModalBlockerHitTestDepth
+ _CFPreferencesGetAppBooleanValue
+ _NSStringFromCGAffineTransform
+ _OBJC_CLASS_$__UIRoundBatteryViewAccessibility
+ _OBJC_CLASS_$____UIRoundBatteryViewAccessibility_super
+ _OBJC_METACLASS_$__UIRoundBatteryViewAccessibility
+ _OBJC_METACLASS_$____UIRoundBatteryViewAccessibility_super
+ __AXFocusRingPathLoggingEnabled
+ __AXFocusRingPathLoggingEnabled.LoggingEnabled
+ __AXFocusRingPathLoggingEnabled.onceToken
+ __AXSVoiceOverTouchEnabled
+ __AXShowOnscreenKeyboardWithBrailleOverride
+ __OBJC_$_CLASS_METHODS__UIRoundBatteryViewAccessibility(SafeCategory)
+ __OBJC_$_INSTANCE_METHODS__UIRoundBatteryViewAccessibility
+ __OBJC_CLASS_RO_$__UIRoundBatteryViewAccessibility
+ __OBJC_CLASS_RO_$____UIRoundBatteryViewAccessibility_super
+ __OBJC_METACLASS_RO_$__UIRoundBatteryViewAccessibility
+ __OBJC_METACLASS_RO_$____UIRoundBatteryViewAccessibility_super
+ ___73-[_UISplitViewControllerAdaptiveImplAccessibility _axSelectedCellInView:]_block_invoke
+ ___76-[UIIndexBarAccessoryViewAccessibility _axEntryIndexNearestToContentOffset:]_block_invoke
+ ___76-[UIIndexBarAccessoryViewAccessibility _axEntryIndexNearestToContentOffset:]_block_invoke_2
+ ___77-[_UISplitViewControllerAdaptiveImplAccessibility accessibilityPerformEscape]_block_invoke
+ ___84-[UICollectionViewAccessibility _axFirstLastOpaqueHeaderElementInDirection:options:]_block_invoke
+ ___87-[_UINavigationBarTitleControlAccessibility _accessibilityLoadAccessibilityInformation]_block_invoke_3
+ ___UINavigationBarAccessibility___axCachedBackButtonShowsOnlyIndicator
+ ____AXFocusRingPathLoggingEnabled_block_invoke
+ ___block_descriptor_40_e8_32r_e16_B16?0"UIView"8lr32l8
+ ___block_descriptor_57_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48s56r_e5_v8?0lr56l8s32l8s40l8s48l8
+ ___os_log_helper_16_2_3_8_0_8_64_8_64
+ __axBackButtonViewsShowOnlyIndicator
+ __axLogFocusRingPath:source:screenBounds:forItem:inView:.lastMessage
+ _class_getMethodImplementation
+ _kAXSAccessibilityPreferenceDomain
+ _kCBTelemetryTriggers_block_invoke.BaseImplementation
+ _kCBTelemetryTriggers_block_invoke.onceToken
- -[UIIndexBarAccessoryViewAccessibility _accessibiityDisplayEntryNearestToContentOffset:]
- GCC_except_table1116
- GCC_except_table1123
- GCC_except_table1124
- GCC_except_table1163
- GCC_except_table1208
- GCC_except_table1236
- GCC_except_table1251
- GCC_except_table1285
- GCC_except_table1317
- GCC_except_table1321
- GCC_except_table1337
- GCC_except_table1349
- GCC_except_table136
- GCC_except_table1365
- GCC_except_table1378
- GCC_except_table1515
- GCC_except_table1535
- GCC_except_table1537
- GCC_except_table1551
- GCC_except_table1579
- GCC_except_table1582
- GCC_except_table1585
- GCC_except_table1606
- GCC_except_table1655
- GCC_except_table1684
- GCC_except_table1685
- GCC_except_table171
- GCC_except_table1781
- GCC_except_table1792
- GCC_except_table1803
- GCC_except_table1804
- GCC_except_table1811
- GCC_except_table1813
- GCC_except_table1820
- GCC_except_table1842
- GCC_except_table1871
- GCC_except_table1874
- GCC_except_table1923
- GCC_except_table1929
- GCC_except_table1949
- GCC_except_table1963
- GCC_except_table1974
- GCC_except_table2021
- GCC_except_table206
- GCC_except_table2115
- GCC_except_table2118
- GCC_except_table2167
- GCC_except_table2189
- GCC_except_table2273
- GCC_except_table2303
- GCC_except_table2308
- GCC_except_table2316
- GCC_except_table2335
- GCC_except_table2352
- GCC_except_table2408
- GCC_except_table2436
- GCC_except_table2446
- GCC_except_table2454
- GCC_except_table2470
- GCC_except_table2489
- GCC_except_table2585
- GCC_except_table2669
- GCC_except_table2725
- GCC_except_table2799
- GCC_except_table2803
- GCC_except_table2821
- GCC_except_table2840
- GCC_except_table2957
- GCC_except_table2991
- GCC_except_table3043
- GCC_except_table3067
- GCC_except_table3121
- GCC_except_table3205
- GCC_except_table3211
- GCC_except_table3264
- GCC_except_table3277
- GCC_except_table3408
- GCC_except_table3409
- GCC_except_table3465
- GCC_except_table3525
- GCC_except_table3662
- GCC_except_table3735
- GCC_except_table3754
- GCC_except_table3773
- GCC_except_table3889
- GCC_except_table3920
- GCC_except_table3957
- GCC_except_table3959
- GCC_except_table3993
- GCC_except_table3995
- GCC_except_table4017
- GCC_except_table4031
- GCC_except_table4032
- GCC_except_table4058
- GCC_except_table4063
- GCC_except_table4084
- GCC_except_table4093
- GCC_except_table4113
- GCC_except_table4118
- GCC_except_table4126
- GCC_except_table4128
- GCC_except_table4158
- GCC_except_table4197
- GCC_except_table4215
- GCC_except_table4221
- GCC_except_table4233
- GCC_except_table4255
- GCC_except_table4262
- GCC_except_table4401
- GCC_except_table4517
- GCC_except_table4706
- GCC_except_table4709
- GCC_except_table4710
- GCC_except_table4732
- GCC_except_table4766
- GCC_except_table4771
- GCC_except_table4773
- GCC_except_table4782
- GCC_except_table4786
- GCC_except_table4787
- GCC_except_table4794
- GCC_except_table4795
- GCC_except_table4798
- GCC_except_table4820
- GCC_except_table4836
- GCC_except_table4923
- GCC_except_table4982
- GCC_except_table499
- GCC_except_table509
- GCC_except_table5095
- GCC_except_table5106
- GCC_except_table5122
- GCC_except_table5147
- GCC_except_table5149
- GCC_except_table5154
- GCC_except_table521
- GCC_except_table5321
- GCC_except_table5455
- GCC_except_table5552
- GCC_except_table558
- GCC_except_table5648
- GCC_except_table5676
- GCC_except_table5721
- GCC_except_table5741
- GCC_except_table5847
- GCC_except_table5853
- GCC_except_table5868
- GCC_except_table5884
- GCC_except_table5905
- GCC_except_table5917
- GCC_except_table5934
- GCC_except_table596
- GCC_except_table608
- GCC_except_table616
- GCC_except_table620
- GCC_except_table626
- GCC_except_table657
- GCC_except_table664
- GCC_except_table765
- GCC_except_table768
- GCC_except_table774
- GCC_except_table777
- GCC_except_table807
- GCC_except_table821
- GCC_except_table843
- GCC_except_table916
- __AXSLoadAuxiliaryBundlesWithName
- ___63+[AXUIKitGlue _accessibilityInitializeSubclassRuntimeOverrides]_block_invoke_11
- ___88-[UIIndexBarAccessoryViewAccessibility _accessibiityDisplayEntryNearestToContentOffset:]_block_invoke
- ___88-[UIIndexBarAccessoryViewAccessibility _accessibiityDisplayEntryNearestToContentOffset:]_block_invoke_2
- ___block_descriptor_72_e8_32s40s48s56s64r_e5_v8?0lr64l8s32l8s40l8s48l8s56l8
- __accessibilityInitializeSubclassRuntimeOverrides.auxiliaryOnceToken
- _kCoreBrightnessDisplayInfoDisplayBuiltIn_block_invoke.BaseImplementation
- _kCoreBrightnessDisplayInfoDisplayBuiltIn_block_invoke.onceToken
CStrings:
+ "AXLogFocusRingPaths"
+ "Escape revealed column %ld; selected cell: %@, focusing: %@"
+ "FKA ring path item=%@ source=%@ ringView=%@ ringViewScreen=%@ ringViewTransform=%@ itemFrame=%@ sourceScreenBounds=%@ ringBounds=%@"
+ "Not using remote element for scene %@ — client process is suspended"
+ "SheetGrabber"
+ "Suppressing onscreen keyboard show because a braille display is active"
+ "UITraitCollection"
+ "_UIKeyboardShortcutView"
+ "_UIRoundBatteryView"
+ "_UIRoundBatteryViewAccessibility"
+ "_accessibilityBackButtonShowsOnlyIndicator"
+ "_handlePrimaryEdgeBarButtonItem:"
+ "_isInVerticalBar"
+ "_mirroredView"
+ "_renderingEnvironment"
+ "_renderingEnvironment.systemDisplayIdentifier"
+ "_visualProvider.contentView"
+ "accessibilityPath"
+ "columnToggleItemType"
+ "inputLabel"
+ "keyShortcutInputView"
+ "modifiersLabel"
+ "orientation"
+ "splitViewController"
+ "status.battery.charging.on.hold"
+ "status.battery.full"
+ "traitCollection"
+ "trash.fill"
+ "verticalBarEdge"
- "UIIndexBarDisplayEntry"
- "displayEntries"
- "entry"
- "entryIndex"
```
