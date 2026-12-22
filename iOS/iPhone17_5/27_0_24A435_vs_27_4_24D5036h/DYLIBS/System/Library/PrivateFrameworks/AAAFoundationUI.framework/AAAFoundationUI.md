## AAAFoundationUI

> `/System/Library/PrivateFrameworks/AAAFoundationUI.framework/AAAFoundationUI`

```diff

-117.0.0.0.0
-  __TEXT.__text: 0x1b3d0
-  __TEXT.__objc_methlist: 0x1bc
-  __TEXT.__const: 0x1cb6
-  __TEXT.__swift5_typeref: 0xafa
-  __TEXT.__swift5_capture: 0x428
-  __TEXT.__swift5_fieldmd: 0x568
-  __TEXT.__constg_swiftt: 0xe10
-  __TEXT.__swift5_builtin: 0x14
-  __TEXT.__swift5_reflstr: 0x37f
-  __TEXT.__swift5_protos: 0x24
-  __TEXT.__swift5_types: 0x84
-  __TEXT.__oslogstring: 0x464
-  __TEXT.__swift5_assocty: 0x168
-  __TEXT.__cstring: 0x3d9
-  __TEXT.__swift5_proto: 0x110
-  __TEXT.__swift_as_entry: 0x74
-  __TEXT.__swift_as_ret: 0x78
-  __TEXT.__swift_as_cont: 0xb8
-  __TEXT.__unwind_info: 0xa08
-  __TEXT.__eh_frame: 0x1448
+117.250.4.0.0
+  __TEXT.__text: 0x27690
+  __TEXT.__objc_methlist: 0x91c
+  __TEXT.__const: 0x2504
+  __TEXT.__cstring: 0x689
+  __TEXT.__swift5_typeref: 0xdcc
+  __TEXT.__swift5_capture: 0x4f4
+  __TEXT.__swift5_fieldmd: 0x7fc
+  __TEXT.__constg_swiftt: 0x11fc
+  __TEXT.__swift5_builtin: 0x3c
+  __TEXT.__swift5_reflstr: 0x5bd
+  __TEXT.__swift5_protos: 0x28
+  __TEXT.__swift5_types: 0xbc
+  __TEXT.__oslogstring: 0x695
+  __TEXT.__swift5_assocty: 0x1d8
+  __TEXT.__swift5_proto: 0x12c
+  __TEXT.__swift_as_entry: 0xd4
+  __TEXT.__swift_as_ret: 0xe0
+  __TEXT.__swift_as_cont: 0x14c
+  __TEXT.__swift5_mpenum: 0x10
+  __TEXT.__unwind_info: 0xec0
+  __TEXT.__eh_frame: 0x1db8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1b8
-  __DATA_CONST.__objc_protolist: 0x28
+  __DATA_CONST.__const: 0x1e0
+  __DATA_CONST.__objc_classlist: 0x68
+  __DATA_CONST.__objc_catlist: 0x8
+  __DATA_CONST.__objc_protolist: 0x50
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x168
-  __DATA_CONST.__objc_protorefs: 0x18
-  __DATA_CONST.__got: 0x0
-  __AUTH_CONST.__const: 0x16c0
-  __AUTH_CONST.__objc_const: 0x450
-  __AUTH_CONST.__auth_got: 0x810
-  __AUTH.__data: 0x70
-  __DATA.__data: 0xeb8
-  __DATA.__bss: 0x1f80
-  __DATA.__common: 0x10
+  __DATA_CONST.__objc_selrefs: 0x838
+  __DATA_CONST.__objc_protorefs: 0x20
+  __DATA_CONST.__objc_superrefs: 0x20
+  __DATA_CONST.__objc_arraydata: 0x1b0
+  __DATA_CONST.__got: 0x370
+  __AUTH_CONST.__const: 0x1b58
+  __AUTH_CONST.__cfstring: 0x480
+  __AUTH_CONST.__objc_const: 0x1e80
+  __AUTH_CONST.__objc_intobj: 0x120
+  __AUTH_CONST.__objc_floatobj: 0x70
+  __AUTH_CONST.__objc_arrayobj: 0xc0
+  __AUTH_CONST.__objc_doubleobj: 0x20
+  __AUTH_CONST.__auth_got: 0xb58
+  __AUTH.__objc_data: 0x388
+  __AUTH.__data: 0x4c8
+  __DATA.__objc_ivar: 0x80
+  __DATA.__data: 0x11e0
+  __DATA.__bss: 0x2340
+  __DATA.__common: 0x28
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
+  - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics
   - /System/Library/Frameworks/ExtensionFoundation.framework/ExtensionFoundation
   - /System/Library/Frameworks/ExtensionKit.framework/ExtensionKit
   - /System/Library/Frameworks/Foundation.framework/Foundation
+  - /System/Library/Frameworks/QuartzCore.framework/QuartzCore
   - /System/Library/Frameworks/SwiftUI.framework/SwiftUI
   - /System/Library/Frameworks/UIKit.framework/UIKit
   - /System/Library/PrivateFrameworks/AAAFoundationSwift.framework/AAAFoundationSwift

   - /usr/lib/swift/libswiftObservation.dylib
   - /usr/lib/swift/libswiftQuartzCore.dylib
   - /usr/lib/swift/libswiftSpatial.dylib
+  - /usr/lib/swift/libswiftSynchronization.dylib
   - /usr/lib/swift/libswiftUniformTypeIdentifiers.dylib
   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: BFD3771F-5855-32DC-A62A-F8B63A5D1598
-  Functions: 739
-  Symbols:   469
-  CStrings:  48
+  UUID: 311EB9E8-7960-36C9-BB7A-07128FD109E5
+  Functions: 1080
+  Symbols:   877
+  CStrings:  97
 
Symbols:
+ +[AAFInvisibleInkEffectView initialize]
+ +[AAFInvisibleInkEffectView updateInterval]
+ -[AAFInvisibleInkEffectController .cxx_destruct]
+ -[AAFInvisibleInkEffectController _updateBorrowedEffectViewSnapshot]
+ -[AAFInvisibleInkEffectController borrowEffectView]
+ -[AAFInvisibleInkEffectController borrowedEffectViewSnapshot]
+ -[AAFInvisibleInkEffectController dealloc]
+ -[AAFInvisibleInkEffectController effectViewNeedsReset]
+ -[AAFInvisibleInkEffectController effectView]
+ -[AAFInvisibleInkEffectController hostViewDidLayoutSubviews]
+ -[AAFInvisibleInkEffectController hostViewDidUpdateSnapshot:]
+ -[AAFInvisibleInkEffectController hostView]
+ -[AAFInvisibleInkEffectController initWithHostView:]
+ -[AAFInvisibleInkEffectController invisibleInkEffectViewWasUncovered:]
+ -[AAFInvisibleInkEffectController isEnabled]
+ -[AAFInvisibleInkEffectController isPaused]
+ -[AAFInvisibleInkEffectController isSuspended]
+ -[AAFInvisibleInkEffectController prepareForDisplay]
+ -[AAFInvisibleInkEffectController resumeTimerFired:]
+ -[AAFInvisibleInkEffectController resumeTimer]
+ -[AAFInvisibleInkEffectController returnBorrowedEffectView]
+ -[AAFInvisibleInkEffectController setBorrowedEffectViewSnapshot:]
+ -[AAFInvisibleInkEffectController setEffectView:]
+ -[AAFInvisibleInkEffectController setEffectViewNeedsReset:]
+ -[AAFInvisibleInkEffectController setEnabled:]
+ -[AAFInvisibleInkEffectController setHostView:]
+ -[AAFInvisibleInkEffectController setPaused:]
+ -[AAFInvisibleInkEffectController setResumeTimer:]
+ -[AAFInvisibleInkEffectController setSuspended:]
+ -[AAFInvisibleInkEffectController suspendForTimeInterval:]
+ -[AAFInvisibleInkEffectController updateBorrowedEffectViewSnapshot]
+ -[AAFInvisibleInkEffectCoverageTracker .cxx_destruct]
+ -[AAFInvisibleInkEffectCoverageTracker _checkForCover:]
+ -[AAFInvisibleInkEffectCoverageTracker dealloc]
+ -[AAFInvisibleInkEffectCoverageTracker delegate]
+ -[AAFInvisibleInkEffectCoverageTracker initWithSize:touchLifetime:]
+ -[AAFInvisibleInkEffectCoverageTracker isUncovered]
+ -[AAFInvisibleInkEffectCoverageTracker recordTouchAtPoint:]
+ -[AAFInvisibleInkEffectCoverageTracker reset]
+ -[AAFInvisibleInkEffectCoverageTracker setDelegate:]
+ -[AAFInvisibleInkEffectCoverageTracker setSize:]
+ -[AAFInvisibleInkEffectCoverageTracker setUncovered:]
+ -[AAFInvisibleInkEffectCoverageTracker size]
+ -[AAFInvisibleInkEffectCoverageTracker touchLifetime]
+ -[AAFInvisibleInkEffectView .cxx_destruct]
+ -[AAFInvisibleInkEffectView coverageTracker]
+ -[AAFInvisibleInkEffectView delegate]
+ -[AAFInvisibleInkEffectView endEmittersForTouchesCancelled:]
+ -[AAFInvisibleInkEffectView endEmittersForTouchesEnded:]
+ -[AAFInvisibleInkEffectView image]
+ -[AAFInvisibleInkEffectView initWithFrame:]
+ -[AAFInvisibleInkEffectView invisibleInkEffectCoverageTrackerDidUncover:]
+ -[AAFInvisibleInkEffectView isPaused]
+ -[AAFInvisibleInkEffectView isSuspended]
+ -[AAFInvisibleInkEffectView layoutSubviews]
+ -[AAFInvisibleInkEffectView moveEmittersForTouchesBegan:]
+ -[AAFInvisibleInkEffectView moveEmittersForTouchesMoved:]
+ -[AAFInvisibleInkEffectView prepareForDisplay]
+ -[AAFInvisibleInkEffectView reset]
+ -[AAFInvisibleInkEffectView setCoverageTracker:]
+ -[AAFInvisibleInkEffectView setDelegate:]
+ -[AAFInvisibleInkEffectView setImage:]
+ -[AAFInvisibleInkEffectView setPaused:]
+ -[AAFInvisibleInkEffectView setSuspended:]
+ -[AAFInvisibleInkGestureRecognizer .cxx_destruct]
+ -[AAFInvisibleInkGestureRecognizer _finishTrackingTouches]
+ -[AAFInvisibleInkGestureRecognizer _hasActiveTouchesInEvent:]
+ -[AAFInvisibleInkGestureRecognizer canBePreventedByGestureRecognizer:]
+ -[AAFInvisibleInkGestureRecognizer canPreventGestureRecognizer:]
+ -[AAFInvisibleInkGestureRecognizer firstTouch]
+ -[AAFInvisibleInkGestureRecognizer reset]
+ -[AAFInvisibleInkGestureRecognizer setFirstTouch:]
+ -[AAFInvisibleInkGestureRecognizer setStartLocation:]
+ -[AAFInvisibleInkGestureRecognizer setStartTime:]
+ -[AAFInvisibleInkGestureRecognizer shouldBeRequiredToFailByGestureRecognizer:]
+ -[AAFInvisibleInkGestureRecognizer shouldRequireFailureOfGestureRecognizer:]
+ -[AAFInvisibleInkGestureRecognizer startLocation]
+ -[AAFInvisibleInkGestureRecognizer startTime]
+ -[AAFInvisibleInkGestureRecognizer touchesBegan:withEvent:]
+ -[AAFInvisibleInkGestureRecognizer touchesCancelled:withEvent:]
+ -[AAFInvisibleInkGestureRecognizer touchesEnded:withEvent:]
+ -[AAFInvisibleInkGestureRecognizer touchesMoved:withEvent:]
+ -[AAFInvisibleInkImageEffectView .cxx_destruct]
+ -[AAFInvisibleInkImageEffectView addDustRandomEmitterAnimationsWithSize:]
+ -[AAFInvisibleInkImageEffectView animationDidStop:finished:]
+ -[AAFInvisibleInkImageEffectView blurredImageContainerLayer]
+ -[AAFInvisibleInkImageEffectView blurredImageLayer]
+ -[AAFInvisibleInkImageEffectView disableBlending]
+ -[AAFInvisibleInkImageEffectView drawEmitterContainerLayer]
+ -[AAFInvisibleInkImageEffectView drawEmitterLayer]
+ -[AAFInvisibleInkImageEffectView dustEmitterContainerLayer]
+ -[AAFInvisibleInkImageEffectView dustEmitterLayer]
+ -[AAFInvisibleInkImageEffectView enableBlending]
+ -[AAFInvisibleInkImageEffectView endDrawEmitterEffects]
+ -[AAFInvisibleInkImageEffectView endDustEmitterFingerEffects]
+ -[AAFInvisibleInkImageEffectView endEmittersForTouchesCancelled:]
+ -[AAFInvisibleInkImageEffectView endEmittersForTouchesEnded:]
+ -[AAFInvisibleInkImageEffectView initWithFrame:]
+ -[AAFInvisibleInkImageEffectView layoutSubviews]
+ -[AAFInvisibleInkImageEffectView moveEmittersForTouchesBegan:]
+ -[AAFInvisibleInkImageEffectView moveEmittersForTouchesMoved:]
+ -[AAFInvisibleInkImageEffectView moveEmittersWithTouches:]
+ -[AAFInvisibleInkImageEffectView reset]
+ -[AAFInvisibleInkImageEffectView setBlurredImageContainerLayer:]
+ -[AAFInvisibleInkImageEffectView setBlurredImageLayer:]
+ -[AAFInvisibleInkImageEffectView setDrawEmitterContainerLayer:]
+ -[AAFInvisibleInkImageEffectView setDrawEmitterLayer:]
+ -[AAFInvisibleInkImageEffectView setDustEmitterContainerLayer:]
+ -[AAFInvisibleInkImageEffectView setDustEmitterLayer:]
+ -[AAFInvisibleInkImageEffectView setImage:]
+ -[AAFInvisibleInkImageEffectView setPaused:]
+ -[AAFInvisibleInkImageEffectView setRandomAttractorsEnabled:]
+ -[AAFInvisibleInkImageEffectView setSuspended:]
+ -[AAFInvisibleInkImageEffectView setupDrawEmitter]
+ -[AAFInvisibleInkImageEffectView setupDustEmitter]
+ -[AAFInvisibleInkImageEffectView touchesBegan:withEvent:]
+ -[AAFInvisibleInkImageEffectView touchesCancelled:withEvent:]
+ -[AAFInvisibleInkImageEffectView touchesEnded:withEvent:]
+ -[AAFInvisibleInkImageEffectView touchesMoved:withEvent:]
+ -[UIScrollView(AAFInvisibleInk) __aaf_isVerticallyRubberBanding]
+ _CACurrentMediaTime
+ _CFAbsoluteTimeGetCurrent
+ _CGAffineTransformIdentity
+ _CGPointZero
+ _CGRectGetMaxY
+ _CGRectGetMinY
+ _CGRectInset
+ _CGRectIsEmpty
+ _CGRectOffset
+ _OBJC_CLASS_$_AAFInvisibleInkEffectController
+ _OBJC_CLASS_$_AAFInvisibleInkEffectCoverageTracker
+ _OBJC_CLASS_$_AAFInvisibleInkEffectView
+ _OBJC_CLASS_$_AAFInvisibleInkGestureRecognizer
+ _OBJC_CLASS_$_AAFInvisibleInkImageEffectView
+ _OBJC_CLASS_$_CAAnimation
+ _OBJC_CLASS_$_CABasicAnimation
+ _OBJC_CLASS_$_CAEmitterBehavior
+ _OBJC_CLASS_$_CAEmitterCell
+ _OBJC_CLASS_$_CAEmitterLayer
+ _OBJC_CLASS_$_CAFilter
+ _OBJC_CLASS_$_CAKeyframeAnimation
+ _OBJC_CLASS_$_CALayer
+ _OBJC_CLASS_$_CAMediaTimingFunction
+ _OBJC_CLASS_$_CATransaction
+ _OBJC_CLASS_$_NSArray
+ _OBJC_CLASS_$_NSBundle
+ _OBJC_CLASS_$_NSConstantArray
+ _OBJC_CLASS_$_NSConstantDoubleNumber
+ _OBJC_CLASS_$_NSConstantFloatNumber
+ _OBJC_CLASS_$_NSConstantIntegerNumber
+ _OBJC_CLASS_$_NSDate
+ _OBJC_CLASS_$_NSMutableArray
+ _OBJC_CLASS_$_NSNumber
+ _OBJC_CLASS_$_NSObject
+ _OBJC_CLASS_$_NSString
+ _OBJC_CLASS_$_NSTimer
+ _OBJC_CLASS_$_NSUserDefaults
+ _OBJC_CLASS_$_NSValue
+ _OBJC_CLASS_$_UIGestureRecognizer
+ _OBJC_CLASS_$_UIImage
+ _OBJC_CLASS_$_UILongPressGestureRecognizer
+ _OBJC_CLASS_$_UIPanGestureRecognizer
+ _OBJC_CLASS_$_UIPreviewInteractionController
+ _OBJC_CLASS_$_UIScrollView
+ _OBJC_CLASS_$_UITapGestureRecognizer
+ _OBJC_CLASS_$_UIView
+ _OBJC_CLASS_$__EXExtensionIdentity
+ _OBJC_CLASS_$__EXQuery
+ _OBJC_CLASS_$__EXQueryController
+ _OBJC_CLASS_$__TtC15AAAFoundationUI27InvisibleInkOverlayHostView
+ _OBJC_CLASS_$__TtC15AAAFoundationUI31AAFNonUIExtensionExportedObject
+ _OBJC_CLASS_$__TtCs12_SwiftObject
+ _OBJC_IVAR_$_AAFInvisibleInkEffectController._borrowedEffectViewSnapshot
+ _OBJC_IVAR_$_AAFInvisibleInkEffectController._effectView
+ _OBJC_IVAR_$_AAFInvisibleInkEffectController._effectViewNeedsReset
+ _OBJC_IVAR_$_AAFInvisibleInkEffectController._enabled
+ _OBJC_IVAR_$_AAFInvisibleInkEffectController._hostView
+ _OBJC_IVAR_$_AAFInvisibleInkEffectController._paused
+ _OBJC_IVAR_$_AAFInvisibleInkEffectController._resumeTimer
+ _OBJC_IVAR_$_AAFInvisibleInkEffectController._suspended
+ _OBJC_IVAR_$_AAFInvisibleInkEffectCoverageTracker._cellHeight
+ _OBJC_IVAR_$_AAFInvisibleInkEffectCoverageTracker._cellWidth
+ _OBJC_IVAR_$_AAFInvisibleInkEffectCoverageTracker._delegate
+ _OBJC_IVAR_$_AAFInvisibleInkEffectCoverageTracker._expiryTimes
+ _OBJC_IVAR_$_AAFInvisibleInkEffectCoverageTracker._height
+ _OBJC_IVAR_$_AAFInvisibleInkEffectCoverageTracker._recoverTimer
+ _OBJC_IVAR_$_AAFInvisibleInkEffectCoverageTracker._size
+ _OBJC_IVAR_$_AAFInvisibleInkEffectCoverageTracker._touchLifetime
+ _OBJC_IVAR_$_AAFInvisibleInkEffectCoverageTracker._uncovered
+ _OBJC_IVAR_$_AAFInvisibleInkEffectCoverageTracker._width
+ _OBJC_IVAR_$_AAFInvisibleInkEffectView._coverageTracker
+ _OBJC_IVAR_$_AAFInvisibleInkEffectView._delegate
+ _OBJC_IVAR_$_AAFInvisibleInkEffectView._image
+ _OBJC_IVAR_$_AAFInvisibleInkEffectView._paused
+ _OBJC_IVAR_$_AAFInvisibleInkEffectView._suspended
+ _OBJC_IVAR_$_AAFInvisibleInkGestureRecognizer._firstTouch
+ _OBJC_IVAR_$_AAFInvisibleInkGestureRecognizer._startLocation
+ _OBJC_IVAR_$_AAFInvisibleInkGestureRecognizer._startTime
+ _OBJC_IVAR_$_AAFInvisibleInkImageEffectView._blurredImageContainerLayer
+ _OBJC_IVAR_$_AAFInvisibleInkImageEffectView._blurredImageLayer
+ _OBJC_IVAR_$_AAFInvisibleInkImageEffectView._drawEmitterContainerLayer
+ _OBJC_IVAR_$_AAFInvisibleInkImageEffectView._drawEmitterLayer
+ _OBJC_IVAR_$_AAFInvisibleInkImageEffectView._dustEmitterContainerLayer
+ _OBJC_IVAR_$_AAFInvisibleInkImageEffectView._dustEmitterLayer
+ _OBJC_METACLASS_$_AAFInvisibleInkEffectController
+ _OBJC_METACLASS_$_AAFInvisibleInkEffectCoverageTracker
+ _OBJC_METACLASS_$_AAFInvisibleInkEffectView
+ _OBJC_METACLASS_$_AAFInvisibleInkGestureRecognizer
+ _OBJC_METACLASS_$_AAFInvisibleInkImageEffectView
+ _OBJC_METACLASS_$_UIGestureRecognizer
+ _OBJC_METACLASS_$_UIView
+ _OBJC_METACLASS_$__TtC15AAAFoundationUI27InvisibleInkOverlayHostView
+ _OBJC_METACLASS_$__TtC15AAAFoundationUI31AAFNonUIExtensionExportedObject
+ _UIAccessibilityIsAssistiveTouchRunning
+ __DATA__TtC15AAAFoundationUI21AAFNonUIExtensionHost
+ __DATA__TtC15AAAFoundationUI22AAFNonUIExtensionModel
+ __DATA__TtC15AAAFoundationUI23AAFNonUIExtensionClient
+ __DATA__TtC15AAAFoundationUI27AAFNonUIExtensionConnection
+ __DATA__TtC15AAAFoundationUI27InvisibleInkOverlayHostView
+ __DATA__TtC15AAAFoundationUI30AAFNonUIExtensionConfiguration
+ __DATA__TtC15AAAFoundationUI31AAFNonUIExtensionExportedObject
+ __DATA__TtC15AAAFoundationUIP33_8BE59BC5FA53833AC941E9EC112B7CCD19ResourceBundleClass
+ __INSTANCE_METHODS__TtC15AAAFoundationUI31AAFNonUIExtensionExportedObject
+ __IVARS__TtC15AAAFoundationUI21AAFNonUIExtensionHost
+ __IVARS__TtC15AAAFoundationUI22AAFNonUIExtensionModel
+ __IVARS__TtC15AAAFoundationUI23AAFNonUIExtensionClient
+ __IVARS__TtC15AAAFoundationUI27AAFNonUIExtensionConnection
+ __IVARS__TtC15AAAFoundationUI27InvisibleInkOverlayHostView
+ __IVARS__TtC15AAAFoundationUI30AAFNonUIExtensionConfiguration
+ __IVARS__TtC15AAAFoundationUI31AAFNonUIExtensionExportedObject
+ __METACLASS_DATA__TtC15AAAFoundationUI21AAFNonUIExtensionHost
+ __METACLASS_DATA__TtC15AAAFoundationUI22AAFNonUIExtensionModel
+ __METACLASS_DATA__TtC15AAAFoundationUI23AAFNonUIExtensionClient
+ __METACLASS_DATA__TtC15AAAFoundationUI27AAFNonUIExtensionConnection
+ __METACLASS_DATA__TtC15AAAFoundationUI27InvisibleInkOverlayHostView
+ __METACLASS_DATA__TtC15AAAFoundationUI30AAFNonUIExtensionConfiguration
+ __METACLASS_DATA__TtC15AAAFoundationUI31AAFNonUIExtensionExportedObject
+ __METACLASS_DATA__TtC15AAAFoundationUIP33_8BE59BC5FA53833AC941E9EC112B7CCD19ResourceBundleClass
+ __OBJC_$_CATEGORY_INSTANCE_METHODS_UIScrollView_$_AAFInvisibleInk
+ __OBJC_$_CATEGORY_UIScrollView_$_AAFInvisibleInk
+ __OBJC_$_CLASS_METHODS_AAFInvisibleInkEffectView
+ __OBJC_$_CLASS_PROP_LIST_AAFInvisibleInkEffectView
+ __OBJC_$_INSTANCE_METHODS_AAFInvisibleInkEffectController
+ __OBJC_$_INSTANCE_METHODS_AAFInvisibleInkEffectCoverageTracker
+ __OBJC_$_INSTANCE_METHODS_AAFInvisibleInkEffectView
+ __OBJC_$_INSTANCE_METHODS_AAFInvisibleInkGestureRecognizer
+ __OBJC_$_INSTANCE_METHODS_AAFInvisibleInkImageEffectView
+ __OBJC_$_INSTANCE_METHODS__TtC15AAAFoundationUI27InvisibleInkOverlayHostView(AAAFoundationUI)
+ __OBJC_$_INSTANCE_VARIABLES_AAFInvisibleInkEffectController
+ __OBJC_$_INSTANCE_VARIABLES_AAFInvisibleInkEffectCoverageTracker
+ __OBJC_$_INSTANCE_VARIABLES_AAFInvisibleInkEffectView
+ __OBJC_$_INSTANCE_VARIABLES_AAFInvisibleInkGestureRecognizer
+ __OBJC_$_INSTANCE_VARIABLES_AAFInvisibleInkImageEffectView
+ __OBJC_$_PROP_LIST_AAFInvisibleInkEffectController
+ __OBJC_$_PROP_LIST_AAFInvisibleInkEffectCoverageTracker
+ __OBJC_$_PROP_LIST_AAFInvisibleInkEffectHosting
+ __OBJC_$_PROP_LIST_AAFInvisibleInkEffectView
+ __OBJC_$_PROP_LIST_AAFInvisibleInkGestureRecognizer
+ __OBJC_$_PROP_LIST_AAFInvisibleInkImageEffectView
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_AAFInvisibleInkEffectHosting
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_AAFInvisibleInkEffectCoverageTrackerDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_AAFInvisibleInkEffectViewDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_CAAnimationDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AAFInvisibleInkEffectCoverageTrackerDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AAFInvisibleInkEffectHosting
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AAFInvisibleInkEffectViewDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CAAnimationDelegate
+ __OBJC_$_PROTOCOL_REFS_AAFInvisibleInkEffectCoverageTrackerDelegate
+ __OBJC_$_PROTOCOL_REFS_AAFInvisibleInkEffectViewDelegate
+ __OBJC_$_PROTOCOL_REFS_CAAnimationDelegate
+ __OBJC_CLASS_PROTOCOLS_$_AAFInvisibleInkEffectController
+ __OBJC_CLASS_PROTOCOLS_$_AAFInvisibleInkEffectView
+ __OBJC_CLASS_PROTOCOLS_$_AAFInvisibleInkImageEffectView
+ __OBJC_CLASS_PROTOCOLS_$__TtC15AAAFoundationUI27InvisibleInkOverlayHostView(AAAFoundationUI)
+ __OBJC_CLASS_RO_$_AAFInvisibleInkEffectController
+ __OBJC_CLASS_RO_$_AAFInvisibleInkEffectCoverageTracker
+ __OBJC_CLASS_RO_$_AAFInvisibleInkEffectView
+ __OBJC_CLASS_RO_$_AAFInvisibleInkGestureRecognizer
+ __OBJC_CLASS_RO_$_AAFInvisibleInkImageEffectView
+ __OBJC_LABEL_PROTOCOL_$_AAFInvisibleInkEffectCoverageTrackerDelegate
+ __OBJC_LABEL_PROTOCOL_$_AAFInvisibleInkEffectHosting
+ __OBJC_LABEL_PROTOCOL_$_AAFInvisibleInkEffectViewDelegate
+ __OBJC_LABEL_PROTOCOL_$_CAAnimationDelegate
+ __OBJC_METACLASS_RO_$_AAFInvisibleInkEffectController
+ __OBJC_METACLASS_RO_$_AAFInvisibleInkEffectCoverageTracker
+ __OBJC_METACLASS_RO_$_AAFInvisibleInkEffectView
+ __OBJC_METACLASS_RO_$_AAFInvisibleInkGestureRecognizer
+ __OBJC_METACLASS_RO_$_AAFInvisibleInkImageEffectView
+ __OBJC_PROTOCOL_$_AAFInvisibleInkEffectCoverageTrackerDelegate
+ __OBJC_PROTOCOL_$_AAFInvisibleInkEffectHosting
+ __OBJC_PROTOCOL_$_AAFInvisibleInkEffectViewDelegate
+ __OBJC_PROTOCOL_$_CAAnimationDelegate
+ __PROTOCOLS__TtC15AAAFoundationUI31AAFNonUIExtensionExportedObject
+ ___46-[AAFInvisibleInkEffectController setEnabled:]_block_invoke
+ ___59-[AAFInvisibleInkEffectCoverageTracker recordTouchAtPoint:]_block_invoke
+ ___CFConstantStringClassReference
+ ___block_descriptor_40_e8_32s_e5_v8?0ls32l8
+ ___kCFBooleanFalse
+ ___kCFBooleanTrue
+ ___swift_closure_destructor.15Tm
+ ___swift_closure_destructor.17Tm
+ ___swift_closure_destructor.47Tm
+ ___swift_memcpy16_8
+ ___swift_memcpy9_8
+ __dispatch_main_q
+ __swiftEmptySetSingleton
+ _associated conformance 15AAAFoundationUI22AAFNonUIExtensionErrorOSHAASQ
+ _associated conformance 15AAAFoundationUI28InvisibleInkOverlayContainer33_C2B345DAD7D297935560FA83C1E32CFELLVyxG05SwiftB04ViewAA4BodyAfGP_AfG
+ _associated conformance 15AAAFoundationUI31_AAFNonUIClientMessageTransport33_95842DF33093BC60133C216C0E6A3B6DLLV0A5Swift05AsynceF0AaE0eF0
+ _associated conformance 15AAAFoundationUI32AAFExtensionHostLifecycleManagerCyxq_G0A5Swift21AsyncMessageTransportAaE0iJ0
+ _associated conformance 15AAAFoundationUI32InvisibleInkOverlayRepresentable33_C2B345DAD7D297935560FA83C1E32CFELLVyxG05SwiftB006UIViewF0AaF4View
+ _associated conformance 15AAAFoundationUI32InvisibleInkOverlayRepresentable33_C2B345DAD7D297935560FA83C1E32CFELLVyxG05SwiftB04ViewAA4BodyAfGP_AfG
+ _associated conformance 15AAAFoundationUI33_AAFExtensionHostMessageTransport33_6560A2F5489914F751C60E166FD59270LLV0A5Swift05AsynceF0AaE0eF0
+ _cos
+ _dispatch_async
+ _drawCellNormalScale
+ _gestureRecognizerIsAllowed
+ _get_witness_table 7SwiftUI4ViewRzl013AAAFoundationB028InvisibleInkOverlayContainer33_C2B345DAD7D297935560FA83C1E32CFELLVyxGAaBHPyHC
+ _get_witness_table 7SwiftUI4ViewRzlqd0__AaBHD3_AaBPAAE8onChange2of7initial_Qrqd___Sbyqd___qd__tctSQRd__lFQOyAA5GroupVyAA19_ConditionalContentVyAA08ModifiedJ0VyxAA16_OverlayModifierVy013AAAFoundationB0012InvisibleInkL13Representable33_C2B345DAD7D297935560FA83C1E32CFELLVyxGGGxGG_SbQo_HO
+ _kCAAnimationDiscrete
+ _kCAEmitterBehaviorColorOverLife
+ _kCAEmitterBehaviorSimpleAttractor
+ _kCAEmitterBehaviorValueOverLife
+ _kCAEmitterCellPoint
+ _kCAEmitterLayerCheapColorDodge
+ _kCAEmitterLayerPoint
+ _kCAEmitterLayerRectangle
+ _kCAFillModeBoth
+ _kCAFilterDestOut
+ _kCAFilterGaussianBlur
+ _kCAGravityResizeAspectFill
+ _kCAMediaTimingFunctionEaseInEaseOut
+ _malloc_type_malloc
+ _objc_alloc
+ _objc_alloc_init
+ _objc_autoreleaseReturnValue
+ _objc_claimAutoreleasedReturnValue
+ _objc_destroyWeak
+ _objc_enumerationMutation
+ _objc_loadWeakRetained
+ _objc_opt_class
+ _objc_opt_isKindOfClass
+ _objc_opt_respondsToSelector
+ _objc_release_x1
+ _objc_release_x9
+ _objc_retainAutorelease
+ _objc_retainAutoreleaseReturnValue
+ _objc_retain_x25
+ _objc_retain_x3
+ _objc_retain_x9
+ _objc_storeStrong
+ _objc_storeWeak
+ _sin
+ _swift_continuation_resume
+ _swift_continuation_throwingResume
+ _swift_continuation_throwingResumeWithError
+ _swift_defaultActor_deallocate
+ _swift_defaultActor_destroy
+ _swift_defaultActor_initialize
+ _swift_getObjCClassFromMetadata
+ _swift_getSingletonMetadata
+ _swift_once
+ _swift_storeEnumTagMultiPayload
+ _swift_task_localValueGet
+ _swift_task_localValuePop
+ _swift_task_localValuePush
+ _swift_unknownObjectWeakDestroy
+ _swift_updateClassMetadata2
+ _symbolic $s15AAAFoundationUI019AAFExtensionWithNonB0P
+ _symbolic $s7SwiftUI19UIViewRepresentableP
+ _symbolic BD
+ _symbolic G0R2_
+ _symbolic G1R2_
+ _symbolic IeAgH_
+ _symbolic IeghH_
+ _symbolic SbSo15NSXPCConnectionCYbcSg
+ _symbolic ScTyyt_____GSg s5NeverO
+ _symbolic SccySaySo20_EXExtensionIdentityCG_____G s5NeverO
+ _symbolic Sccy___________pG 10Foundation4DataV s5ErrorP
+ _symbolic Sd
+ _symbolic Sd7seconds_t
+ _symbolic SdSg25automaticallyUncoverAfter_t
+ _symbolic So15NSXPCConnectionC
+ _symbolic So31AAFInvisibleInkEffectControllerCSg
+ _symbolic So6NSDataC
+ _symbolic So6NSDataCSgSo7NSErrorCSgIeyByy_
+ _symbolic So6UIViewC
+ _symbolic So7UIImageCSg
+ _symbolic So7UIImageCSg___________tScMYccSg So6CGSizeV 12CoreGraphics7CGFloatV
+ _symbolic _____ 12CoreGraphics7CGFloatV
+ _symbolic _____ 15AAAFoundationUI11ResumeState33_94A97A40B55FD92E0C053451EF62AA2DLLV
+ _symbolic _____ 15AAAFoundationUI19ResourceBundleClass33_8BE59BC5FA53833AC941E9EC112B7CCDLLC
+ _symbolic _____ 15AAAFoundationUI21AAFNonUIExtensionHostC
+ _symbolic _____ 15AAAFoundationUI21AAFNonUIExtensionHostC23DeliveringConnectionBoxV
+ _symbolic _____ 15AAAFoundationUI22AAFNonUIExtensionErrorO
+ _symbolic _____ 15AAAFoundationUI22AAFNonUIExtensionModelC
+ _symbolic _____ 15AAAFoundationUI23AAFNonUIExtensionClientC
+ _symbolic _____ 15AAAFoundationUI26InvisibleInkCoveragePolicyO
+ _symbolic _____ 15AAAFoundationUI27AAFNonUIExtensionConnectionC
+ _symbolic _____ 15AAAFoundationUI27InvisibleInkOverlayHostViewC
+ _symbolic _____ 15AAAFoundationUI28InvisibleInkOverlayContainer33_C2B345DAD7D297935560FA83C1E32CFELLV
+ _symbolic _____ 15AAAFoundationUI30AAFNonUIExtensionConfigurationC
+ _symbolic _____ 15AAAFoundationUI31AAFNonUIExtensionExportedObjectC
+ _symbolic _____ 15AAAFoundationUI31_AAFNonUIClientMessageTransport33_95842DF33093BC60133C216C0E6A3B6DLLV
+ _symbolic _____ 15AAAFoundationUI32InvisibleInkOverlayRepresentable33_C2B345DAD7D297935560FA83C1E32CFELLV
+ _symbolic _____ 19ExtensionFoundation04_AppA7ProcessV
+ _symbolic _____ 7SwiftUI17EnvironmentValuesV
+ _symbolic _____ So6CGSizeV
+ _symbolic _____Sg 15AAAFoundationUI21AAFNonUIExtensionHostC23DeliveringConnectionBoxV
+ _symbolic _____SgXw 15AAAFoundationUI27InvisibleInkOverlayHostViewC
+ _symbolic _____SgXwz_Xx 15AAAFoundationUI27InvisibleInkOverlayHostViewC
+ _symbolic ______p___________pIeghHnrzo_ 15AAAFoundationUI23AAFExtensionXPCProtocolP 10Foundation4DataV s5ErrorP
+ _symbolic _____ySOG s11_SetStorageC
+ _symbolic _____ySbG 2os21OSAllocatedUnfairLockV
+ _symbolic _____ySbG 7SwiftUI11EnvironmentV
+ _symbolic _____ySb_____G s13ManagedBufferCsRi__rlE So16os_unfair_lock_sV
+ _symbolic _____yShySOGG 2os21OSAllocatedUnfairLockV
+ _symbolic _____yShySOG_____G s13ManagedBufferCsRi__rlE So16os_unfair_lock_sV
+ _symbolic _____ySo20_EXExtensionIdentityC______pG 18AAAFoundationSwift8LazyTaskC s5ErrorP
+ _symbolic _____y_____G 15Synchronization5MutexVAARi_zrlE 15AAAFoundationUI11ResumeState33_94A97A40B55FD92E0C053451EF62AA2DLLV
+ _symbolic _____y_____G 15Synchronization5_CellVAARi_zrlE 15AAAFoundationUI11ResumeState33_94A97A40B55FD92E0C053451EF62AA2DLLV
+ _symbolic _____y_____G 7SwiftUI30_EnvironmentKeyWritingModifierV AA0C6ValuesV
+ _symbolic _____y_____G_Xx 15Synchronization5MutexVAARi_zrlE 15AAAFoundationUI11ResumeState33_94A97A40B55FD92E0C053451EF62AA2DLLV
+ _symbolic _____y_____SgG s9TaskLocalC 15AAAFoundationUI21AAFNonUIExtensionHostC23DeliveringConnectionBoxV
+ _symbolic _____y_____y_____y_____yx_____y_____yxGGGxGG_SbQo_ 7SwiftUI4ViewPAAE8onChange2of7initial_Qrqd___Sbyqd___qd__tctSQRd__lFQO AA5GroupV AA19_ConditionalContentV AA08ModifiedJ0V AA16_OverlayModifierV 013AAAFoundationB0012InvisibleInkL13Representable33_C2B345DAD7D297935560FA83C1E32CFELLV
+ _symbolic _____yxG 15AAAFoundationUI28InvisibleInkOverlayContainer33_C2B345DAD7D297935560FA83C1E32CFELLV
+ _symbolic _____yx_____y_____GG 7SwiftUI15ModifiedContentV AA30_EnvironmentKeyWritingModifierV AA0E6ValuesV
+ _symbolic xSo15NSXPCConnectionCSg12ResponseType_____Qz______pIegHngrzo_ 18AAAFoundationSwift7MessageP s5ErrorP
+ _symbolic ySbScMYccSg
+ _symbolic yt
+ _symbolic yyc
+ _type_layout_string 15AAAFoundationUI11ResumeState33_94A97A40B55FD92E0C053451EF62AA2DLLV
+ _type_layout_string 15AAAFoundationUI21AAFNonUIExtensionHostC23DeliveringConnectionBoxV
+ _type_layout_string 15AAAFoundationUI31_AAFNonUIClientMessageTransport33_95842DF33093BC60133C216C0E6A3B6DLLV
+ _type_layout_string So6CGSizeV
+ _updateInterval
- _OBJC_CLASS_$_NSData
- _OBJC_CLASS_$_NSSet
- ___swift_closure_destructor.12Tm
- ___swift_closure_destructor.23Tm
- ___swift_project_boxed_opaque_existential_1Tm
- _associated conformance 15AAAFoundationUI20AAFExtensionXPCErrorO22InvalidReplyCodingKeys33_87360C072271F36946BB004095677F5DLLOs0G3KeyAAs23CustomStringConvertible
- _associated conformance 15AAAFoundationUI20AAFExtensionXPCErrorO22InvalidReplyCodingKeys33_87360C072271F36946BB004095677F5DLLOs0G3KeyAAs28CustomDebugStringConvertible
- _associated conformance 15AAAFoundationUI20AAFExtensionXPCErrorO27ProxyNotAvailableCodingKeys33_87360C072271F36946BB004095677F5DLLOs0H3KeyAAs23CustomStringConvertible
- _associated conformance 15AAAFoundationUI20AAFExtensionXPCErrorO27ProxyNotAvailableCodingKeys33_87360C072271F36946BB004095677F5DLLOs0H3KeyAAs28CustomDebugStringConvertible
- _swift_getDynamicType
- _swift_retain_x24
- _symbolic So6NSDataCSgSo7NSErrorCSgIeyBhyy_
- _symbolic So6NSDataCm
- _symbolic So7NSErrorCm
- _symbolic _____ 15AAAFoundationUI20AAFExtensionXPCErrorO22InvalidReplyCodingKeys33_87360C072271F36946BB004095677F5DLLO
- _symbolic _____ 15AAAFoundationUI20AAFExtensionXPCErrorO27ProxyNotAvailableCodingKeys33_87360C072271F36946BB004095677F5DLLO
- _symbolic _____Sg______pSgIeghgg_ 10Foundation4DataV s5ErrorP
- _symbolic ______pm 15AAAFoundationUI23AAFExtensionXPCProtocolP
- _symbolic _____y_____G s22KeyedDecodingContainerV 15AAAFoundationUI20AAFExtensionXPCErrorO22InvalidReplyCodingKeys33_87360C072271F36946BB004095677F5DLLO
- _symbolic _____y_____G s22KeyedDecodingContainerV 15AAAFoundationUI20AAFExtensionXPCErrorO27ProxyNotAvailableCodingKeys33_87360C072271F36946BB004095677F5DLLO
- _symbolic _____y_____G s22KeyedEncodingContainerV 15AAAFoundationUI20AAFExtensionXPCErrorO22InvalidReplyCodingKeys33_87360C072271F36946BB004095677F5DLLO
- _symbolic _____y_____G s22KeyedEncodingContainerV 15AAAFoundationUI20AAFExtensionXPCErrorO27ProxyNotAvailableCodingKeys33_87360C072271F36946BB004095677F5DLLO
- _symbolic _____y___________pGIegg_ s6ResultOsRi_zRi0_zrlE 10Foundation4DataV s5ErrorP
- _symbolic _____y___________pGIegn_ s6ResultOsRi_zRi0_zrlE 10Foundation4DataV s5ErrorP
- _symbolic _____yxq_GSgXw 15AAAFoundationUI32AAFExtensionHostLifecycleManagerC
- _symbolic _____yxq_GSgXwz_x_q_SeRzSERzSeR_SER_r0_lXX 15AAAFoundationUI32AAFExtensionHostLifecycleManagerC
- _symbolic _____yypG s23_ContiguousArrayStorageC
- _symbolic ypXp
CStrings:
+ "!"
+ "\""
+ "AAAFoundationUI.AAFNonUIExtensionExportedObject"
+ "AAAFoundationUI.InvisibleInkOverlayHostView"
+ "AAAFoundationUI/AAFInvisibleInkOverlay.swift"
+ "AAFNonUIExtensionConnection: invalidating"
+ "AAFNonUIExtensionDiscovery: found %ld extension(s) matching extension point"
+ "AAFNonUIExtensionDiscovery: found extension with bundle ID: %s"
+ "AAFNonUIExtensionDiscovery: no extension found for bundle: %s"
+ "AAFNonUIExtensionExportedObject.%s called"
+ "Accessing Environment<%s>'s value outside of being installed on a View. This will always read the default value and will not update."
+ "AsyncMessageTransport.%s called"
+ "DebugInvisibleInkUpdateInterval"
+ "Q"
+ "Rejecting non-UI connection: accept policy returned false"
+ "_AAFNonUIClientMessageTransport.%s called"
+ "additive"
+ "alphaBehavior"
+ "birthRate"
+ "blurLarge"
+ "cheapAdditive"
+ "color.alpha"
+ "colors"
+ "disableBlending"
+ "drawCell"
+ "dustCell"
+ "emitterBehaviors.fingerAttractor.enabled"
+ "emitterBehaviors.fingerAttractor.falloff"
+ "emitterBehaviors.fingerAttractor.position"
+ "emitterBehaviors.fingerAttractor.radius"
+ "emitterBehaviors.fingerAttractor.stiffness"
+ "emitterBehaviors.randomAttractor%d.falloff"
+ "emitterBehaviors.randomAttractor%d.position"
+ "emitterBehaviors.randomAttractor%d.stiffness"
+ "emitterBehaviors.scaleBehavior.values"
+ "emitterBehaviors.scaleBehavior.values.@index(1)"
+ "emitterCells.dustCell.birthRate"
+ "falloff"
+ "fingerAttractor"
+ "i"
+ "init(frame:)"
+ "inputNormalizeEdges"
+ "inputRadius"
+ "keyPath"
+ "locations"
+ "onMessage called again for %s; ignoring duplicate registration"
+ "position"
+ "q"
+ "radius"
+ "randomAttractor%d"
+ "scale"
+ "scaleBehavior"
+ "sendMessage(data:)"
+ "speckle"
+ "stiffness"
+ "v8@?0"
+ "values"
+ "withProxy(as:operation:)"
- "AAAFoundationUI/AAFExtensionXPCProtocol.swift"
- "Failed to get proxy %@"
- "MessageTransport.%s called"
- "Proxy is nil. proxy(%s != %s"
- "XPC interface setup failed: could not cast paramAllowedClasses NSSet to Set."
- "XPC interface setup failed: could not cast replyAllowedClasses NSSet to Set."
- "proxyNotAvailable"
- "send(_:completion:)"
- "sendMessage(data:reply:)"
```
