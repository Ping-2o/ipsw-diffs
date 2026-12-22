## OnBoardingKit

> `/System/Library/PrivateFrameworks/OnBoardingKit.framework/OnBoardingKit`

```diff

-3977.0.23.0.0
-  __TEXT.__text: 0x48830
-  __TEXT.__objc_methlist: 0x61bc
-  __TEXT.__cstring: 0x1939
-  __TEXT.__const: 0x504
-  __TEXT.__oslogstring: 0x136c
+3977.2.4.0.0
+  __TEXT.__text: 0x4ab7c
+  __TEXT.__objc_methlist: 0x6434
+  __TEXT.__cstring: 0x1aa9
+  __TEXT.__const: 0x524
+  __TEXT.__oslogstring: 0x139e
   __TEXT.__ustring: 0x4
   __TEXT.__gcc_except_tab: 0x88
   __TEXT.__swift5_typeref: 0xe
   __TEXT.__constg_swiftt: 0x50
   __TEXT.__swift5_fieldmd: 0x10
   __TEXT.__swift5_types: 0x4
-  __TEXT.__unwind_info: 0x1000
+  __TEXT.__unwind_info: 0x10b0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x708
-  __DATA_CONST.__objc_classlist: 0x2d8
+  __DATA_CONST.__const: 0x798
+  __DATA_CONST.__objc_classlist: 0x2f0
   __DATA_CONST.__objc_catlist: 0x38
   __DATA_CONST.__objc_protolist: 0x98
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3fb0
+  __DATA_CONST.__objc_selrefs: 0x41b0
   __DATA_CONST.__objc_protorefs: 0x10
-  __DATA_CONST.__objc_superrefs: 0x290
-  __DATA_CONST.__objc_arraydata: 0x90
-  __DATA_CONST.__got: 0x4f8
-  __AUTH_CONST.__const: 0x1c0
-  __AUTH_CONST.__cfstring: 0x2060
-  __AUTH_CONST.__objc_const: 0xdb38
-  __AUTH_CONST.__objc_intobj: 0x1f8
+  __DATA_CONST.__objc_superrefs: 0x2a8
+  __DATA_CONST.__objc_arraydata: 0xa0
+  __DATA_CONST.__got: 0x538
+  __AUTH_CONST.__const: 0x280
+  __AUTH_CONST.__cfstring: 0x2160
+  __AUTH_CONST.__objc_const: 0xdf50
+  __AUTH_CONST.__objc_intobj: 0x258
+  __AUTH_CONST.__objc_doubleobj: 0x10
+  __AUTH_CONST.__objc_arrayobj: 0x48
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__objc_arrayobj: 0x30
-  __AUTH_CONST.__auth_got: 0x488
-  __AUTH.__objc_data: 0xfa0
+  __AUTH_CONST.__auth_got: 0x490
+  __AUTH.__objc_data: 0x1040
   __AUTH.__data: 0x98
-  __DATA.__objc_ivar: 0x684
+  __DATA.__objc_ivar: 0x6bc
   __DATA.__data: 0x720
-  __DATA.__bss: 0x48
+  __DATA.__bss: 0x78
   __DATA.__common: 0x60
-  __DATA_DIRTY.__objc_data: 0xc80
+  __DATA_DIRTY.__objc_data: 0xcd0
   __DATA_DIRTY.__data: 0x8
   __DATA_DIRTY.__bss: 0x58
   - /System/Library/Frameworks/Accessibility.framework/Accessibility

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 8F61A0EE-293B-3D7A-A633-EE68F20EB5A8
-  Functions: 1874
-  Symbols:   3448
-  CStrings:  375
+  UUID: BE12C5DA-10BA-348C-97FD-8EC210B17CFC
+  Functions: 1937
+  Symbols:   3558
+  CStrings:  388
 
Symbols:
+ +[_OBVariableBlurView layerClass]
+ -[OBBaseWelcomeController isShowingVerticalBar]
+ -[OBButtonTray _updatePrivacyLinkControllerMarginConstraints]
+ -[OBButtonTray(OBButtonTrayScrollPocketInteraction) setColorForBottomScrollPocket:]
+ -[OBDevice isV68]
+ -[OBHeaderBadgeLabel intrinsicContentSize]
+ -[OBPrivacyLinkButton _isLaidOutEdgeToEdgeWithWindow]
+ -[OBPrivacyLinkButton _setSafeAreaAnchoringTrustedForContentGutter:]
+ -[OBPrivacyLinkButton _textLeadingContainerConstraintForTesting]
+ -[OBSetupAssistantFinishedController _updateButtonTrayHorizontalConstraints]
+ -[OBSetupAssistantFinishedController buttonTrayHorizontalConstraints]
+ -[OBSetupAssistantFinishedController setButtonTrayHorizontalConstraints:]
+ -[OBSetupAssistantFinishedController viewWillAppear:]
+ -[OBSetupAssistantSpinnerController _accessibilityLayoutTopOffset]
+ -[OBSetupAssistantSpinnerController _titleTextStyle]
+ -[OBTextAccessoryButton intrinsicContentSize]
+ -[OBTextAccessoryButton lastIntrinsicContentSizeWidth]
+ -[OBTextAccessoryButton layoutSubviews]
+ -[OBTextAccessoryButton setLastIntrinsicContentSizeWidth:]
+ -[OBTextBulletedListItem dotSize]
+ -[OBTrayButton .cxx_destruct]
+ -[OBTrayButton _restoreStashedTitles]
+ -[OBTrayButton _stashTitles]
+ -[OBTrayButton setStashedAttributedTitles:]
+ -[OBTrayButton setStashedTitles:]
+ -[OBTrayButton stashedAttributedTitles]
+ -[OBTrayButton stashedTitles]
+ -[OBWelcomeController _scrollViewUnderTray]
+ -[OBWelcomeController _updateLayoutForDivisionRegion]
+ -[OBWelcomeController _updateScrollViewWithLeadingInset:]
+ -[OBWelcomeController buttonTrayContainerCenterXConstraint]
+ -[OBWelcomeController forceHeaderInLeadingColumn]
+ -[OBWelcomeController fullBleedContentPreferredHeightConstraint]
+ -[OBWelcomeController fullBleedFadeStartConstraint]
+ -[OBWelcomeController fullBleedLastHeaderFrame]
+ -[OBWelcomeController leadingColumnHeaderCenterYConstraint]
+ -[OBWelcomeController leadingColumnHeaderLeadingConstraint]
+ -[OBWelcomeController setButtonTrayContainerCenterXConstraint:]
+ -[OBWelcomeController setForceHeaderInLeadingColumn:]
+ -[OBWelcomeController setFullBleedContentPreferredHeightConstraint:]
+ -[OBWelcomeController setFullBleedFadeStartConstraint:]
+ -[OBWelcomeController setFullBleedLastHeaderFrame:]
+ -[OBWelcomeController setLeadingColumnHeaderCenterYConstraint:]
+ -[OBWelcomeController setLeadingColumnHeaderLeadingConstraint:]
+ -[OBWelcomeController(FullBleedBackground) _animateFullBleedFadeFromHeaderTop:]
+ -[OBWelcomeController(FullBleedBackground) _applyFullBleedLabelVibrancy]
+ -[OBWelcomeController(FullBleedBackground) _fullBleedEffectBackgroundColor]
+ -[OBWelcomeController(FullBleedBackground) _fullBleedHeaderScrollViewDidLayoutSubviews]
+ -[OBWelcomeController(FullBleedBackground) _setupFullBleedBackgroundEffectView]
+ -[OBWelcomeController(FullBleedBackground) _setupFullBleedLabelVibrancy]
+ -[OBWelcomeController(FullBleedBackground) _updateFullBleedScrollViewInsets]
+ -[_OBVariableBlurView initWithFrame:]
+ -[_OBVisualEffectView .cxx_destruct]
+ -[_OBVisualEffectView _updateForReduceTransparency]
+ -[_OBVisualEffectView initWithColor:]
+ _OBFullBleedFadeImage
+ _OBFullBleedFadeImage.image
+ _OBFullBleedFadeImage.onceToken
+ _OBFullBleedVibrantSecondaryLabelColor.color
+ _OBFullBleedVibrantSecondaryLabelColor.onceToken
+ _OBJC_CLASS_$_CABackdropLayer
+ _OBJC_CLASS_$_CAFilter
+ _OBJC_CLASS_$_NSConstantDoubleNumber
+ _OBJC_CLASS_$_OBHeaderBadgeLabel
+ _OBJC_CLASS_$_UIGraphicsImageRenderer
+ _OBJC_CLASS_$_UIGraphicsImageRendererFormat
+ _OBJC_CLASS_$_UITraitUserInterfaceStyle
+ _OBJC_CLASS_$_UIViewReservedRegionKind
+ _OBJC_CLASS_$__OBVariableBlurView
+ _OBJC_CLASS_$__OBVisualEffectView
+ _OBJC_IVAR_$_OBPrivacyLinkButton._safeAreaAnchoringTrustedForContentGutter
+ _OBJC_IVAR_$_OBSetupAssistantFinishedController._buttonTrayHorizontalConstraints
+ _OBJC_IVAR_$_OBTextAccessoryButton._lastIntrinsicContentSizeWidth
+ _OBJC_IVAR_$_OBTrayButton._stashedAttributedTitles
+ _OBJC_IVAR_$_OBTrayButton._stashedTitles
+ _OBJC_IVAR_$_OBWelcomeController._buttonTrayContainerCenterXConstraint
+ _OBJC_IVAR_$_OBWelcomeController._forceHeaderInLeadingColumn
+ _OBJC_IVAR_$_OBWelcomeController._fullBleedContentPreferredHeightConstraint
+ _OBJC_IVAR_$_OBWelcomeController._fullBleedFadeStartConstraint
+ _OBJC_IVAR_$_OBWelcomeController._fullBleedLastHeaderFrame
+ _OBJC_IVAR_$_OBWelcomeController._leadingColumnHeaderCenterYConstraint
+ _OBJC_IVAR_$_OBWelcomeController._leadingColumnHeaderLeadingConstraint
+ _OBJC_IVAR_$__OBVisualEffectView._blurView
+ _OBJC_IVAR_$__OBVisualEffectView._color
+ _OBJC_IVAR_$__OBVisualEffectView._colorView
+ _OBJC_METACLASS_$_OBHeaderBadgeLabel
+ _OBJC_METACLASS_$__OBVariableBlurView
+ _OBJC_METACLASS_$__OBVisualEffectView
+ _OBRectIsFlushHorizontally
+ _UIAccessibilityIsReduceTransparencyEnabled
+ _UIAccessibilityReduceTransparencyStatusDidChangeNotification
+ __OBJC_$_CLASS_METHODS__OBVariableBlurView
+ __OBJC_$_INSTANCE_METHODS_OBHeaderBadgeLabel
+ __OBJC_$_INSTANCE_METHODS__OBVariableBlurView
+ __OBJC_$_INSTANCE_METHODS__OBVisualEffectView
+ __OBJC_$_INSTANCE_VARIABLES__OBVisualEffectView
+ __OBJC_CLASS_RO_$_OBHeaderBadgeLabel
+ __OBJC_CLASS_RO_$__OBVariableBlurView
+ __OBJC_CLASS_RO_$__OBVisualEffectView
+ __OBJC_METACLASS_RO_$_OBHeaderBadgeLabel
+ __OBJC_METACLASS_RO_$__OBVariableBlurView
+ __OBJC_METACLASS_RO_$__OBVisualEffectView
+ ___37-[OBTrayButton _restoreStashedTitles]_block_invoke
+ ___37-[OBTrayButton _restoreStashedTitles]_block_invoke_2
+ ___75-[OBWelcomeController(FullBleedBackground) _fullBleedEffectBackgroundColor]_block_invoke
+ ___75-[OBWelcomeController(FullBleedBackground) _fullBleedEffectBackgroundColor]_block_invoke_2
+ ___79-[OBWelcomeController(FullBleedBackground) _animateFullBleedFadeFromHeaderTop:]_block_invoke
+ ___OBFullBleedFadeImage_block_invoke
+ ___OBFullBleedFadeImage_block_invoke_2
+ ___OBFullBleedVibrantSecondaryLabelColor_block_invoke
+ ___OBFullBleedVibrantSecondaryLabelColor_block_invoke_2
+ ___block_descriptor_32_e36_"UIColor"16?0"UITraitCollection"8l
+ ___block_descriptor_32_e40_v16?0"UIGraphicsImageRendererContext"8l
+ ___block_descriptor_40_e8_32s_e35_v32?0"NSNumber"8"NSString"16^B24ls32l8
+ ___block_descriptor_40_e8_32s_e45_v32?0"NSNumber"8"NSAttributedString"16^B24ls32l8
+ ___kCFBooleanTrue
+ __fullBleedEffectBackgroundColor.color
+ __fullBleedEffectBackgroundColor.onceToken
+ _kCAFilterPlusD
+ _kCAFilterPlusL
+ _kCAFilterVariableBlur
- -[OBPrivacyLinkButton _isLaidOutEdgeToEdgeWithSuperview]
- -[OBSetupAssistantSpinnerController _updateTextColor]
- -[OBWelcomeController headerBlurView]
- -[OBWelcomeController setHeaderBlurView:]
- -[OBWelcomeController(FullBleedBackground) _setupFullBleedBackgroundBlur]
- -[OBWelcomeController(FullBleedBackground) _setupFullBleedScrollPockets]
- -[OBWelcomeController(FullBleedBackground) _updateHeaderBlurGradientMask]
- _OBJC_CLASS_$_CAGradientLayer
- _OBJC_CLASS_$_UIBlurEffect
- _OBJC_CLASS_$_UIVisualEffectView
- _OBJC_IVAR_$_OBWelcomeController._headerBlurView
CStrings:
+ "%@_HOMEACCESSORY"
+ "-seed"
+ "@\"UIColor\"16@?0@\"UITraitCollection\"8"
+ "HideFromCombinedListForGMECHINA"
+ "HideFromCombinedListForGMECHINA must be a boolean"
+ "HomeAccessory"
+ "filters.variableBlur.inputFade"
+ "filters.variableBlur.inputMaskImage"
+ "filters.variableBlur.inputNormalizeEdges"
+ "filters.variableBlur.inputRadius"
+ "v16@?0@\"UIGraphicsImageRendererContext\"8"
+ "v32@?0@\"NSNumber\"8@\"NSAttributedString\"16^B24"
+ "v32@?0@\"NSNumber\"8@\"NSString\"16^B24"
```
