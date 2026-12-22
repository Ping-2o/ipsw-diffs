## Pegasus

> `/System/Library/PrivateFrameworks/Pegasus.framework/Pegasus`

```diff

-310.100.0.0.0
-  __TEXT.__text: 0x44284
-  __TEXT.__objc_methlist: 0x469c
-  __TEXT.__const: 0x232
-  __TEXT.__cstring: 0x47de
+311.1.2.600.0
+  __TEXT.__text: 0x457c0
+  __TEXT.__objc_methlist: 0x47f4
+  __TEXT.__const: 0x2e4
+  __TEXT.__cstring: 0x47d8
   __TEXT.__oslogstring: 0x1acc
   __TEXT.__gcc_except_tab: 0x500
   __TEXT.__dlopen_cstrs: 0x52
-  __TEXT.__swift5_typeref: 0x26
-  __TEXT.__unwind_info: 0x1478
+  __TEXT.__swift5_typeref: 0x2c
+  __TEXT.__constg_swiftt: 0x50
+  __TEXT.__swift5_fieldmd: 0x10
+  __TEXT.__swift5_types: 0x4
+  __TEXT.__unwind_info: 0x14d8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
   __DATA_CONST.__const: 0x1c88
-  __DATA_CONST.__objc_classlist: 0x1b8
+  __DATA_CONST.__objc_classlist: 0x1c0
   __DATA_CONST.__objc_catlist: 0x50
   __DATA_CONST.__objc_protolist: 0xc8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2d48
+  __DATA_CONST.__objc_selrefs: 0x2de8
   __DATA_CONST.__objc_protorefs: 0x20
   __DATA_CONST.__objc_superrefs: 0x1a0
   __DATA_CONST.__objc_arraydata: 0x70
-  __DATA_CONST.__got: 0x488
+  __DATA_CONST.__got: 0x4a8
   __AUTH_CONST.__const: 0x400
   __AUTH_CONST.__cfstring: 0x2f40
-  __AUTH_CONST.__objc_const: 0xadd0
+  __AUTH_CONST.__objc_const: 0xb080
   __AUTH_CONST.__objc_intobj: 0x318
   __AUTH_CONST.__objc_doubleobj: 0x40
   __AUTH_CONST.__objc_arrayobj: 0x30
-  __AUTH_CONST.__auth_got: 0x530
+  __AUTH_CONST.__auth_got: 0x578
   __AUTH.__objc_data: 0xcd0
-  __DATA.__objc_ivar: 0x5e8
+  __AUTH.__data: 0x98
+  __DATA.__objc_ivar: 0x61c
   __DATA.__data: 0x990
-  __DATA.__bss: 0xd8
+  __DATA.__bss: 0xf0
+  __DATA.__common: 0x18
   __DATA_DIRTY.__objc_data: 0x460
   __DATA_DIRTY.__bss: 0x20
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics
+  - /System/Library/Frameworks/DeveloperToolsSupport.framework/DeveloperToolsSupport
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/QuartzCore.framework/QuartzCore
   - /System/Library/Frameworks/UIKit.framework/UIKit

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: E67792EF-4BF7-3704-8C71-1A303CD9E34C
-  Functions: 1768
-  Symbols:   3174
-  CStrings:  666
+  UUID: 8A8781D1-64D8-3E78-8854-992ECA559BC5
+  Functions: 1806
+  Symbols:   3238
+  CStrings:  667
 
Symbols:
+ +[PGControlsViewLayoutMetrics defaultControlsBottomPadding]
+ +[PGControlsViewLayoutMetrics defaultControlsEdgePadding]
+ +[PGPictureInPictureViewController animateViewWithAnimationType:initialSpringVelocity:options:animations:completion:]
+ +[UIView(PGAdditions) PG_animateUsingDefaultDampedSpringWithInitialSpringVelocity:options:animations:completion:]
+ -[PGControlsContainerView _insertSubviewBelowBorder:]
+ -[PGControlsContainerView _newBorderView]
+ -[PGControlsContainerView _updateBorder]
+ -[PGControlsContainerView _updateInterruptionDimmingView]
+ -[PGControlsContainerView cornerRadii]
+ -[PGControlsContainerView gestureRecognizer:shouldReceiveTouch:]
+ -[PGControlsContainerView isControlsSuppressed]
+ -[PGControlsContainerView prefersUniformBorder]
+ -[PGControlsContainerView setControlsSuppressed:]
+ -[PGControlsContainerView setCornerRadii:]
+ -[PGControlsContainerView setPrefersUniformBorder:]
+ -[PGControlsContainerView setUsesVibrantBorder:]
+ -[PGControlsContainerView usesVibrantBorder]
+ -[PGControlsView cornerRadii]
+ -[PGControlsView setCornerRadii:]
+ -[PGPictureInPictureViewController isControlsSuppressed]
+ -[PGPictureInPictureViewController prefersUniformBorder]
+ -[PGPictureInPictureViewController setContentCornerRadii:animated:]
+ -[PGPictureInPictureViewController setControlsSuppressed:]
+ -[PGPictureInPictureViewController setPrefersUniformBorder:]
+ -[PGPictureInPictureViewController setUsesVibrantBorder:]
+ -[PGPictureInPictureViewController usesVibrantBorder]
+ -[PGStashedMaskView _applyResolvedTabCornerRadius]
+ -[PGStashedMaskView _easedMainBodyCornerRadius]
+ -[PGStashedMaskView _resolvedTabCornerRadius]
+ GCC_except_table28
+ GCC_except_table37
+ GCC_except_table43
+ _CACornerRadiiUnset
+ _CGAffineTransformConcat
+ _CGAffineTransformMakeTranslation
+ _OBJC_CLASS_$__TtCs12_SwiftObject
+ _OBJC_IVAR_$_PGControlsContainerView._controlsSuppressed
+ _OBJC_IVAR_$_PGControlsContainerView._cornerRadii
+ _OBJC_IVAR_$_PGControlsContainerView._prefersUniformBorder
+ _OBJC_IVAR_$_PGControlsContainerView._uniformBorderView
+ _OBJC_IVAR_$_PGControlsContainerView._usesVibrantBorder
+ _OBJC_IVAR_$_PGControlsContainerView._vibrantBorderView
+ _OBJC_IVAR_$_PGControlsContainerView._wantsInterruptionDimmingView
+ _OBJC_IVAR_$_PGControlsView._cornerRadii
+ _OBJC_IVAR_$_PGPictureInPictureViewController._contentCornerRadii
+ _OBJC_IVAR_$_PGPictureInPictureViewController._controlsSuppressed
+ _OBJC_IVAR_$_PGPictureInPictureViewController._prefersUniformBorder
+ _OBJC_IVAR_$_PGPictureInPictureViewController._usesVibrantBorder
+ _OBJC_IVAR_$_PGStashedMaskView._contentCornerRadius
+ _OBJC_METACLASS_$__TtCs12_SwiftObject
+ _UIRectCornerRadiiZero
+ __DATA__TtC7PegasusP33_507C1C536306FAF93DEACF1CE0F445C919ResourceBundleClass
+ __METACLASS_DATA__TtC7PegasusP33_507C1C536306FAF93DEACF1CE0F445C919ResourceBundleClass
+ ___113+[UIView(PGAdditions) PG_animateUsingDefaultDampedSpringWithInitialSpringVelocity:options:animations:completion:]_block_invoke
+ ___117+[PGPictureInPictureViewController animateViewWithAnimationType:initialSpringVelocity:options:animations:completion:]_block_invoke
+ ___117+[PGPictureInPictureViewController animateViewWithAnimationType:initialSpringVelocity:options:animations:completion:]_block_invoke_2
+ ___40-[PGControlsContainerView _updateBorder]_block_invoke
+ ___67-[PGPictureInPictureViewController setContentCornerRadii:animated:]_block_invoke
+ ___swift_allocate_value_buffer
+ ___swift_project_value_buffer
+ _kCAFilterInputColorMatrix
+ _kCAFilterVibrantColorMatrix
+ _objc_opt_self
+ _swift_deallocClassInstance
+ _swift_deletedMethodError
+ _swift_getObjCClassFromMetadata
+ _swift_once
+ _swift_slowAlloc
+ _symbolic _____ 7Pegasus19ResourceBundleClass33_507C1C536306FAF93DEACF1CE0F445C9LLC
- +[PGControlsViewLayoutMetrics concentricCornerRadiusForViewSize:]
- GCC_except_table33
- ___105+[UIView(PGAdditions) PG_animateUsingDefaultDampedSpringWithInitialSpringVelocity:animations:completion:]_block_invoke
- ___109+[PGPictureInPictureViewController animateViewWithAnimationType:initialSpringVelocity:animations:completion:]_block_invoke
- ___109+[PGPictureInPictureViewController animateViewWithAnimationType:initialSpringVelocity:animations:completion:]_block_invoke_2
CStrings:
+ "#\xf0\x91"
+ "("
+ "PGToggleProminenceGlyph"
+ "\xa1"
- "#\xd1"
- "platter.filled.top.and.arrow.up.iphone"
- "\x91"
```
