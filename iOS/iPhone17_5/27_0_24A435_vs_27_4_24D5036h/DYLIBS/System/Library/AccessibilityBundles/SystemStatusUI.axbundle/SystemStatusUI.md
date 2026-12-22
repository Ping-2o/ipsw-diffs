## SystemStatusUI

> `/System/Library/AccessibilityBundles/SystemStatusUI.axbundle/SystemStatusUI`

```diff

-3048.0.0.0.0
-  __TEXT.__text: 0x7354
-  __TEXT.__objc_methlist: 0xa58
-  __TEXT.__const: 0x10
-  __TEXT.__gcc_except_tab: 0xfc
-  __TEXT.__cstring: 0x23c0
-  __TEXT.__unwind_info: 0x2f8
+3050.3.23.0.0
+  __TEXT.__text: 0xab14
+  __TEXT.__objc_methlist: 0xcc4
+  __TEXT.__const: 0x18
+  __TEXT.__gcc_except_tab: 0x1e4
+  __TEXT.__cstring: 0x295d
+  __TEXT.__oslogstring: 0x5e
+  __TEXT.__unwind_info: 0x3b8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x358
-  __DATA_CONST.__objc_classlist: 0x1a8
+  __DATA_CONST.__const: 0x410
+  __DATA_CONST.__objc_classlist: 0x1e8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x430
-  __DATA_CONST.__objc_superrefs: 0xc8
+  __DATA_CONST.__objc_selrefs: 0x550
+  __DATA_CONST.__objc_superrefs: 0xe8
   __DATA_CONST.__objc_arraydata: 0xe0
-  __DATA_CONST.__got: 0x258
+  __DATA_CONST.__got: 0x278
   __AUTH_CONST.__const: 0xe0
-  __AUTH_CONST.__cfstring: 0x28c0
-  __AUTH_CONST.__objc_const: 0x1dd0
+  __AUTH_CONST.__cfstring: 0x2f60
+  __AUTH_CONST.__objc_const: 0x2250
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__auth_got: 0x0
+  __AUTH.__objc_data: 0x280
   __DATA.__bss: 0x9
   __DATA_DIRTY.__objc_data: 0x1090
-  __DATA_DIRTY.__bss: 0x28
+  __DATA_DIRTY.__bss: 0x20
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 0EA7E00E-4D29-36ED-A6CB-4145F8DD06C2
-  Functions: 202
-  Symbols:   659
-  CStrings:  343
+  UUID: 500A1BC1-6DD8-30AC-BBF0-C10C8739F87F
+  Functions: 260
+  Symbols:   782
+  CStrings:  402
 
Symbols:
+ +[AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI _accessibilityPerformValidations:]
+ +[AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI(SafeCategory) safeCategoryBaseClass]
+ +[AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI(SafeCategory) safeCategoryTargetClassName]
+ +[STUIStatusBarCombinedItemAccessibility _accessibilityPerformValidations:]
+ +[STUIStatusBarCombinedItemAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[STUIStatusBarCombinedItemAccessibility(SafeCategory) safeCategoryTargetClassName]
+ +[STUIStatusBarCombinedViewAccessibility _accessibilityPerformValidations:]
+ +[STUIStatusBarCombinedViewAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[STUIStatusBarCombinedViewAccessibility(SafeCategory) safeCategoryTargetClassName]
+ +[STUIStatusBarRoundBatteryViewAccessibility _accessibilityPerformValidations:]
+ +[STUIStatusBarRoundBatteryViewAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[STUIStatusBarRoundBatteryViewAccessibility(SafeCategory) safeCategoryTargetClassName]
+ -[AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI _accessibilitySupportsActivateAction]
+ -[AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI accessibilityActivate]
+ -[STUIStatusBarAccessibility _accessibilityAllowOutOfBoundsHitTestAtPoint:withEvent:]
+ -[STUIStatusBarAccessibility _accessibilityStatusBarIsVerticalAlongWindowEdge]
+ -[STUIStatusBarAccessibility _accessibilityStatusBarItemsFrameInView:]
+ -[STUIStatusBarAccessibility _axSceneStatusBarElements]
+ -[STUIStatusBarAccessibility _axVendsSceneStatusBarElements]
+ -[STUIStatusBarAccessibility shouldGroupAccessibilityChildren]
+ -[STUIStatusBarActivityViewAccessibility _accessibilitySupportsActivateAction]
+ -[STUIStatusBarActivityViewAccessibility accessibilityActivate]
+ -[STUIStatusBarBatteryViewAccessibility accessibilityActivate]
+ -[STUIStatusBarCombinedItemAccessibility applyUpdate:toDisplayItem:]
+ -[STUIStatusBarCombinedViewAccessibility _accessibilityHitTest:withEvent:]
+ -[STUIStatusBarCombinedViewAccessibility _axCellularLabelForPrimary:hasDualSIM:]
+ -[STUIStatusBarCombinedViewAccessibility _axDecoratedIndicatorNodes]
+ -[STUIStatusBarCombinedViewAccessibility _axSignalStringForMode:activeBars:totalBars:]
+ -[STUIStatusBarCombinedViewAccessibility accessibilityElements]
+ -[STUIStatusBarCombinedViewAccessibility isAccessibilityElement]
+ -[STUIStatusBarImageViewAccessibility _accessibilitySupportsActivateAction]
+ -[STUIStatusBarImageViewAccessibility accessibilityActivate]
+ -[STUIStatusBarLockViewAccessibility _accessibilitySupportsActivateAction]
+ -[STUIStatusBarLockViewAccessibility accessibilityActivate]
+ -[STUIStatusBarPillViewAccessibility _accessibilitySupportsActivateAction]
+ -[STUIStatusBarPillViewAccessibility accessibilityActivate]
+ -[STUIStatusBarRoundBatteryViewAccessibility _accessibilitySupplementaryFooterViews]
+ -[STUIStatusBarRoundBatteryViewAccessibility _accessibilitySupportsActivateAction]
+ -[STUIStatusBarRoundBatteryViewAccessibility _axCombinedViewSiblings]
+ -[STUIStatusBarRoundBatteryViewAccessibility accessibilityActivate]
+ -[STUIStatusBarRoundBatteryViewAccessibility accessibilityHint]
+ -[STUIStatusBarRoundBatteryViewAccessibility accessibilityTraits]
+ -[STUIStatusBarSignalViewAccessibility _accessibilitySupportsActivateAction]
+ -[STUIStatusBarSignalViewAccessibility accessibilityActivate]
+ -[STUIStatusBarStringViewAccessibility _accessibilitySupportsActivateAction]
+ -[STUIStatusBarStringViewAccessibility accessibilityActivate]
+ -[STUIStatusBar_WrapperAccessibility _accessibilityStatusBarIsVerticalAlongWindowEdge]
+ GCC_except_table105
+ GCC_except_table194
+ GCC_except_table29
+ GCC_except_table35
+ GCC_except_table58
+ GCC_except_table75
+ GCC_except_table86
+ _AXLogCommon
+ _AXStatusBarItemActivate
+ _AX_CGRectGetCenter
+ _CGRectGetMaxX
+ _CGRectGetMaxY
+ _CGRectGetMinX
+ _CGRectGetMinY
+ _CGRectIsEmpty
+ _CGRectNull
+ _NSSelectorFromString
+ _OBJC_CLASS_$_AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI
+ _OBJC_CLASS_$_NSHashTable
+ _OBJC_CLASS_$_NSMutableArray
+ _OBJC_CLASS_$_STUIStatusBarCombinedItemAccessibility
+ _OBJC_CLASS_$_STUIStatusBarCombinedViewAccessibility
+ _OBJC_CLASS_$_STUIStatusBarRoundBatteryViewAccessibility
+ _OBJC_CLASS_$_UIView
+ _OBJC_CLASS_$___AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI_super
+ _OBJC_CLASS_$___STUIStatusBarCombinedItemAccessibility_super
+ _OBJC_CLASS_$___STUIStatusBarCombinedViewAccessibility_super
+ _OBJC_CLASS_$___STUIStatusBarRoundBatteryViewAccessibility_super
+ _OBJC_METACLASS_$_AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI
+ _OBJC_METACLASS_$_STUIStatusBarCombinedItemAccessibility
+ _OBJC_METACLASS_$_STUIStatusBarCombinedViewAccessibility
+ _OBJC_METACLASS_$_STUIStatusBarRoundBatteryViewAccessibility
+ _OBJC_METACLASS_$___AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI_super
+ _OBJC_METACLASS_$___STUIStatusBarCombinedItemAccessibility_super
+ _OBJC_METACLASS_$___STUIStatusBarCombinedViewAccessibility_super
+ _OBJC_METACLASS_$___STUIStatusBarRoundBatteryViewAccessibility_super
+ _UIAccessibilityPointForPoint
+ __OBJC_$_CLASS_METHODS_AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI(SafeCategory)
+ __OBJC_$_CLASS_METHODS_STUIStatusBarCombinedItemAccessibility(SafeCategory)
+ __OBJC_$_CLASS_METHODS_STUIStatusBarCombinedViewAccessibility(SafeCategory)
+ __OBJC_$_CLASS_METHODS_STUIStatusBarRoundBatteryViewAccessibility(SafeCategory)
+ __OBJC_$_INSTANCE_METHODS_AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI
+ __OBJC_$_INSTANCE_METHODS_STUIStatusBarCombinedItemAccessibility
+ __OBJC_$_INSTANCE_METHODS_STUIStatusBarCombinedViewAccessibility
+ __OBJC_$_INSTANCE_METHODS_STUIStatusBarRoundBatteryViewAccessibility
+ __OBJC_CLASS_RO_$_AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI
+ __OBJC_CLASS_RO_$_STUIStatusBarCombinedItemAccessibility
+ __OBJC_CLASS_RO_$_STUIStatusBarCombinedViewAccessibility
+ __OBJC_CLASS_RO_$_STUIStatusBarRoundBatteryViewAccessibility
+ __OBJC_CLASS_RO_$___AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI_super
+ __OBJC_CLASS_RO_$___STUIStatusBarCombinedItemAccessibility_super
+ __OBJC_CLASS_RO_$___STUIStatusBarCombinedViewAccessibility_super
+ __OBJC_CLASS_RO_$___STUIStatusBarRoundBatteryViewAccessibility_super
+ __OBJC_METACLASS_RO_$_AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI
+ __OBJC_METACLASS_RO_$_STUIStatusBarCombinedItemAccessibility
+ __OBJC_METACLASS_RO_$_STUIStatusBarCombinedViewAccessibility
+ __OBJC_METACLASS_RO_$_STUIStatusBarRoundBatteryViewAccessibility
+ __OBJC_METACLASS_RO_$___AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI_super
+ __OBJC_METACLASS_RO_$___STUIStatusBarCombinedItemAccessibility_super
+ __OBJC_METACLASS_RO_$___STUIStatusBarCombinedViewAccessibility_super
+ __OBJC_METACLASS_RO_$___STUIStatusBarRoundBatteryViewAccessibility_super
+ ___55-[STUIStatusBarAccessibility _axSceneStatusBarElements]_block_invoke
+ ___67-[STUIStatusBarBatteryItemAccessibility applyUpdate:toDisplayItem:]_block_invoke_3
+ ___68-[STUIStatusBarCombinedViewAccessibility _axDecoratedIndicatorNodes]_block_invoke
+ ___70-[STUIStatusBarAccessibility _axHitTestCombinedViewAtPoint:withEvent:]_block_invoke
+ ___76-[STUIStatusBarCombinedViewAccessibility _axConfigureElement:forIdentifier:]_block_invoke
+ ___76-[STUIStatusBarCombinedViewAccessibility _axConfigureElement:forIdentifier:]_block_invoke_2
+ ___76-[STUIStatusBarCombinedViewAccessibility _axConfigureElement:forIdentifier:]_block_invoke_3
+ ___76-[STUIStatusBarCombinedViewAccessibility _axConfigureElement:forIdentifier:]_block_invoke_4
+ ___76-[STUIStatusBarCombinedViewAccessibility _axConfigureElement:forIdentifier:]_block_invoke_5
+ ___76-[STUIStatusBarCombinedViewAccessibility _axConfigureElement:forIdentifier:]_block_invoke_6
+ ___AXStatusBarItemActivate_block_invoke
+ ___block_descriptor_32_e12_B24?08^B16l
+ ___block_descriptor_40_e16_B16?0"UIView"8lu32l8
+ ___block_descriptor_40_e8_32s_e15_B32?08Q16^B24ls32l8
+ ___block_descriptor_40_e8_32w_e16_{CGPoint=dd}8?0lw32l8
+ ___block_descriptor_48_e8_32s40s_e5_v8?0ls32l8s40l8
+ __os_log_impl
+ _hypot
+ _objc_alloc_init
+ _objc_opt_respondsToSelector
+ _objc_retain_x22
+ _objc_retain_x25
+ _objc_retain_x27
+ _os_log_type_enabled
- GCC_except_table26
- GCC_except_table31
- GCC_except_table50
- GCC_except_table67
- GCC_except_table77
- GCC_except_table96
- __AXSLoadAuxiliaryBundlesWithName
- ___53+[AXSystemStatusUIGlue accessibilityInitializeBundle]_block_invoke_4
- _accessibilityInitializeBundle.onceToken
CStrings:
+ " (region)"
+ "AXCombinedDecoratedNodes"
+ "AXStatusBarCombinedDataNetworkLabelKey"
+ "AXStatusBarCombinedPrimaryCellularServiceKey"
+ "AXStatusBarCombinedSecondaryCellularServiceKey"
+ "AccessibilityNodeAccessibility__SystemStatusUI__SwiftUI"
+ "B16@?0@\"UIView\"8"
+ "B24@?0@8^B16"
+ "STUIStatusBarAction"
+ "STUIStatusBarCombined."
+ "STUIStatusBarCombined.airplane"
+ "STUIStatusBarCombined.cellularPrimary"
+ "STUIStatusBarCombined.cellularSecondary"
+ "STUIStatusBarCombined.liquid"
+ "STUIStatusBarCombined.satellite"
+ "STUIStatusBarCombined.sos"
+ "STUIStatusBarCombined.wifi"
+ "STUIStatusBarCombinedItem"
+ "STUIStatusBarCombinedItemAccessibility"
+ "STUIStatusBarCombinedView"
+ "STUIStatusBarCombinedViewAccessibility"
+ "STUIStatusBarRoundBatteryView"
+ "STUIStatusBarRoundBatteryViewAccessibility"
+ "STUIStatusBarVisualProvider"
+ "Status bar item activated: %{public}@, display item: %{public}@, action: %{public}@%{public}s"
+ "SwiftUI.AccessibilityNode"
+ "_UIRoundBatteryView"
+ "_axCombinedViewSiblings"
+ "_axVendsSceneStatusBarElements"
+ "`"
+ "action"
+ "bottomCellularEnabled"
+ "bottomCellularNumberOfActiveBars"
+ "bottomCellularSOSEnabled"
+ "bottomCellularSignalMode"
+ "cellularEntry"
+ "controlCenterController"
+ "expanded"
+ "isBootstrapCellular"
+ "isVerticalLayout"
+ "isVisible"
+ "none"
+ "performWithStatusBar:completionHandler:"
+ "secondaryCellularEntry"
+ "status.battery.charging.on.hold"
+ "status.battery.full"
+ "status.cellular.sos"
+ "status.wifi.disabled"
+ "status.wifi.warning"
+ "status.wlan.disabled"
+ "status.wlan.warning"
+ "topCellularEnabled"
+ "topCellularNumberOfActiveBars"
+ "topCellularSOSEnabled"
+ "topCellularSignalMode"
+ "wifiMode"
+ "wifiNumberOfActiveBars"
+ "wifiSignalMode"
+ "{CGPoint=dd}8@?0"
```
