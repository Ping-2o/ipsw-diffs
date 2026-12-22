## AssistantUI

> `/System/Library/PrivateFrameworks/AssistantUI.framework/AssistantUI`

```diff

-3600.55.37.11.4
-  __TEXT.__text: 0x65e1c
-  __TEXT.__objc_methlist: 0x7290
-  __TEXT.__cstring: 0x8a46
-  __TEXT.__const: 0x1094
-  __TEXT.__gcc_except_tab: 0x121c
-  __TEXT.__oslogstring: 0x57f3
+3615.1.2.0.0
+  __TEXT.__text: 0x67fa0
+  __TEXT.__objc_methlist: 0x7420
+  __TEXT.__cstring: 0x8d7b
+  __TEXT.__const: 0x10a4
+  __TEXT.__gcc_except_tab: 0x1230
+  __TEXT.__oslogstring: 0x5940
   __TEXT.__dlopen_cstrs: 0x46f
   __TEXT.__ustring: 0x1c
   __TEXT.__constg_swiftt: 0x638
-  __TEXT.__swift5_typeref: 0xaf2
-  __TEXT.__swift5_reflstr: 0x442
-  __TEXT.__swift5_fieldmd: 0x3a0
+  __TEXT.__swift5_typeref: 0xb1e
+  __TEXT.__swift5_reflstr: 0x421
+  __TEXT.__swift5_fieldmd: 0x394
   __TEXT.__swift5_builtin: 0x8c
   __TEXT.__swift5_assocty: 0xa8
-  __TEXT.__swift5_capture: 0x150
+  __TEXT.__swift5_capture: 0x138
   __TEXT.__swift5_proto: 0x5c
   __TEXT.__swift5_types: 0x50
   __TEXT.__swift_as_entry: 0x8
   __TEXT.__swift_as_ret: 0x8
   __TEXT.__swift_as_cont: 0xc
-  __TEXT.__unwind_info: 0x21b0
-  __TEXT.__eh_frame: 0x338
+  __TEXT.__unwind_info: 0x2218
+  __TEXT.__eh_frame: 0x348
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1bc8
-  __DATA_CONST.__objc_classlist: 0x1d0
+  __DATA_CONST.__const: 0x1c30
+  __DATA_CONST.__objc_classlist: 0x1d8
   __DATA_CONST.__objc_catlist: 0xa0
   __DATA_CONST.__objc_protolist: 0x1b0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x53c0
+  __DATA_CONST.__objc_selrefs: 0x54d8
   __DATA_CONST.__objc_protorefs: 0x20
-  __DATA_CONST.__objc_superrefs: 0x108
-  __DATA_CONST.__got: 0xdf0
-  __AUTH_CONST.__const: 0x12d8
-  __AUTH_CONST.__cfstring: 0x2b20
-  __AUTH_CONST.__objc_const: 0x83d0
+  __DATA_CONST.__objc_superrefs: 0x110
+  __DATA_CONST.__got: 0xe68
+  __AUTH_CONST.__const: 0x1290
+  __AUTH_CONST.__cfstring: 0x2ba0
+  __AUTH_CONST.__objc_const: 0x8550
   __AUTH_CONST.__objc_doubleobj: 0x40
   __AUTH_CONST.__objc_intobj: 0x60
-  __AUTH_CONST.__auth_got: 0xc48
-  __AUTH.__objc_data: 0x1440
+  __AUTH_CONST.__auth_got: 0xc80
+  __AUTH.__objc_data: 0x1488
   __AUTH.__data: 0x2f8
-  __DATA.__objc_ivar: 0x578
-  __DATA.__data: 0x1830
-  __DATA.__bss: 0xea0
+  __DATA.__objc_ivar: 0x590
+  __DATA.__data: 0x1870
+  __DATA.__bss: 0xef0
   __DATA.__common: 0x278
   __DATA_DIRTY.__objc_data: 0x320
   __DATA_DIRTY.__bss: 0x30

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 2440C73C-C1B3-31AF-95FD-9615C80F3C88
-  Functions: 2803
-  Symbols:   4439
-  CStrings:  1222
+  UUID: AEC1159A-1CC6-37C5-A2F2-0CD486E43E79
+  Functions: 2842
+  Symbols:   4495
+  CStrings:  1241
 
Symbols:
+ +[AFUICarPlayUtilities requestOptions:referToSameNotificationAs:]
+ +[AFUISiriSAEEffectsViewController _mgDisplayIndexFromScreen:]
+ +[AFUISiriSAEEffectsViewController _normalizedCameraButtonRectForIndex:]
+ +[AFUISiriSAEEffectsViewController _normalizedLockButtonRectForIndex:]
+ +[AFUISiriSAEEffectsViewController normalizedCameraButtonRectWithScreen:]
+ +[AFUISiriSAEEffectsViewController normalizedLockButtonRectWithScreen:]
+ +[AFUIUtilities overrideBuddyImage]
+ +[AFUIUtilities shouldOverrideBuddyBehavior]
+ +[SRUIFSiriFeatureFlag(SWEFeatureFlags) isContinuousConversationHomepodEnabled]
+ +[SRUIFSiriUIFeatureFlag(SWEFeatureFlags) isDisplayTransitionCallEnabled]
+ -[AFUISceneHostingViewController horizontalBoundaryPosition]
+ -[AFUISceneHostingViewController setHorizontalBoundaryPosition:]
+ -[AFUISceneHostingViewController viewDidLayoutSubviews]
+ -[AFUISiriCarPlayView _deviceSupportsSAE]
+ -[AFUISiriCarPlayView _deviceSupportsSiriAI]
+ -[AFUISiriCompactView _restoreSuppressedLockScreenBlurIfNeeded]
+ -[AFUISiriCompactView shouldForceBlurHiddenForReason:]
+ -[AFUISiriCompactView siriWillPresentOverVisualIntelligence]
+ -[AFUISiriRemoteSceneViewController setSnippetWantsDisplayTransition:]
+ -[AFUISiriRemoteSceneViewController siriWillPerformDisplayTransition]
+ -[AFUISiriSAEEffectsViewController _resetEffectsSetUpForRetargeting]
+ -[AFUISiriSAEEffectsViewController _updateEdgeLightMaskLayerCustomCornerRadii]
+ -[AFUISiriSAEEffectsViewController hintedInvocationType]
+ -[AFUISiriSAEEffectsViewController setHintedInvocationType:]
+ -[AFUISiriSession _launchContextMachAbsoluteTimeForRequestOptions:]
+ -[AFUISiriSession performIFAction:turnIdentifier:]
+ -[AFUISiriSession setCarOwnsCommunication:]
+ -[AFUISiriSetupContentView _shouldIgnoreTopSafeAreaInset]
+ -[AFUISiriSetupContentView safeAreaInsets]
+ -[AFUISiriViewController carOwnsCommunication]
+ -[AFUISiriViewController setCarOwnsCommunication:]
+ -[AFUISiriViewController setSnippetWantsDisplayTransition:]
+ -[AFUISiriViewController siriWillPerformDisplayTransition]
+ GCC_except_table102
+ GCC_except_table108
+ GCC_except_table121
+ GCC_except_table217
+ GCC_except_table221
+ GCC_except_table228
+ GCC_except_table232
+ GCC_except_table234
+ GCC_except_table240
+ GCC_except_table247
+ GCC_except_table261
+ GCC_except_table264
+ GCC_except_table269
+ GCC_except_table272
+ GCC_except_table280
+ GCC_except_table281
+ GCC_except_table282
+ GCC_except_table287
+ GCC_except_table29
+ GCC_except_table290
+ GCC_except_table301
+ GCC_except_table320
+ GCC_except_table331
+ GCC_except_table333
+ GCC_except_table401
+ GCC_except_table404
+ GCC_except_table417
+ GCC_except_table420
+ GCC_except_table422
+ GCC_except_table43
+ GCC_except_table433
+ GCC_except_table435
+ GCC_except_table442
+ GCC_except_table443
+ GCC_except_table449
+ GCC_except_table45
+ GCC_except_table454
+ GCC_except_table456
+ GCC_except_table62
+ _MGCopyAnswerForDisplayAtIndex
+ _MGGetLogicalDeviceDisplayCount
+ _OBJC_CLASS_$_AFUISiriSetupContentView
+ _OBJC_CLASS_$_UICornerConfiguration
+ _OBJC_CLASS_$_UICornerRadius
+ _OBJC_CLASS_$_UIViewReservedRegionKind
+ _OBJC_IVAR_$_AFUISceneHostingViewController._horizontalBoundaryPosition
+ _OBJC_IVAR_$_AFUISiriCompactDimmingView._horizontalBoundaryPosition
+ _OBJC_IVAR_$_AFUISiriCompactView._hasSuppressedLockScreenBlur
+ _OBJC_IVAR_$_AFUISiriCompactView._horizontalBoundaryPosition
+ _OBJC_IVAR_$_AFUISiriSAEEffectsViewController._hintedInvocationType
+ _OBJC_IVAR_$_AFUISiriViewController._carOwnsCommunication
+ _OBJC_METACLASS_$_AFUISiriSetupContentView
+ _SiriUIDeviceEnablePopUI
+ _SiriUIDeviceIsV68
+ __OBJC_$_INSTANCE_METHODS_AFUISiriSetupContentView
+ __OBJC_CLASS_RO_$_AFUISiriSetupContentView
+ __OBJC_METACLASS_RO_$_AFUISiriSetupContentView
+ ___50-[AFUISiriSession performIFAction:turnIdentifier:]_block_invoke
+ ___58-[AFUISiriViewController siriWillPerformDisplayTransition]_block_invoke
+ ___69-[AFUISiriRemoteSceneViewController siriWillPerformDisplayTransition]_block_invoke
+ ___71+[AFUISiriSAEEffectsViewController normalizedLockButtonRectWithScreen:]_block_invoke
+ ___73+[AFUISiriSAEEffectsViewController normalizedCameraButtonRectWithScreen:]_block_invoke
+ ___block_descriptor_34_e43_v16?0"UIMutableApplicationSceneSettings"8l
+ ___block_descriptor_48_e5_v8?0l
+ ___block_descriptor_56_e8_32s40s48w_e5_v8?0ls32l8s40l8w48l8
+ __swiftEmptyDictionarySingleton
+ _kMGDisplayIndexedQueryCameraButtonNormalizedCGRect
+ _kMGDisplayIndexedQueryUserIntentPhysicalButtonNormalizedCGRect
+ _normalizedCameraButtonRectWithScreen:.displayIndexOneNormalizedCameraButtonRect
+ _normalizedCameraButtonRectWithScreen:.displayIndexOneOnce
+ _normalizedCameraButtonRectWithScreen:.displayIndexZeroNormalizedCameraButtonRect
+ _normalizedCameraButtonRectWithScreen:.displayIndexZeroOnce
+ _normalizedLockButtonRectWithScreen:.displayIndexOneNormalizedLockButtonRect
+ _normalizedLockButtonRectWithScreen:.displayIndexOneOnce
+ _normalizedLockButtonRectWithScreen:.displayIndexZeroNormalizedLockButtonRect
+ _normalizedLockButtonRectWithScreen:.displayIndexZeroOnce
+ _swift_initStackObject
+ _swift_setDeallocating
+ _symbolic SS_ypt
+ _symbolic _____ySS_yptG s23_ContiguousArrayStorageC
+ _symbolic _____ySSypG s18_DictionaryStorageC
+ _symbolic _____y______pG s23_ContiguousArrayStorageC s7CVarArgP
- +[AFUISiriSAEEffectsViewController normalizedCameraButtonRect]
- +[AFUISiriSAEEffectsViewController normalizedLockButtonRect]
- -[AFUISiriCarPlayView _deviceSupportsAI]
- -[AFUISiriCarPlayView _showContentViews]
- -[AFUISiriCompactView siriWillPresentOverVisualIntelliengece]
- GCC_except_table0
- GCC_except_table104
- GCC_except_table120
- GCC_except_table17
- GCC_except_table214
- GCC_except_table220
- GCC_except_table222
- GCC_except_table224
- GCC_except_table227
- GCC_except_table231
- GCC_except_table237
- GCC_except_table241
- GCC_except_table256
- GCC_except_table259
- GCC_except_table260
- GCC_except_table265
- GCC_except_table270
- GCC_except_table274
- GCC_except_table276
- GCC_except_table279
- GCC_except_table283
- GCC_except_table286
- GCC_except_table299
- GCC_except_table316
- GCC_except_table325
- GCC_except_table327
- GCC_except_table328
- GCC_except_table36
- GCC_except_table38
- GCC_except_table397
- GCC_except_table400
- GCC_except_table413
- GCC_except_table416
- GCC_except_table418
- GCC_except_table425
- GCC_except_table427
- GCC_except_table438
- GCC_except_table439
- GCC_except_table445
- GCC_except_table446
- GCC_except_table452
- GCC_except_table60
- _AFUISiriSAEEffectsViewControllerFallbackNormalizedCameraButtonRect
- _AFUISiriSAEEffectsViewControllerFallbackNormalizedLockButtonRect
- _MGCopyAnswer
- __IVARS__TtC11AssistantUI23AgentSessionStoreBridge
- ___35-[AFUISiriSession performIFAction:]_block_invoke
- ___60+[AFUISiriSAEEffectsViewController normalizedLockButtonRect]_block_invoke
- ___62+[AFUISiriSAEEffectsViewController normalizedCameraButtonRect]_block_invoke
- _normalizedCameraButtonRect.normalizedCameraButtonRect
- _normalizedCameraButtonRect.once
- _normalizedLockButtonRect.normalizedLockButtonRect
- _normalizedLockButtonRect.once
- _symbolic _____ 15AgentSessionKit0aB5StoreC
CStrings:
+ "%s #displayTransition Unable to notify service view controller of display transition due to error: %{public}@"
+ "%s #effects normalizedCameraButtonRectWithScreen %{public}@: %{public}@"
+ "%s #effects normalizedLockButtonRectWithScreen %{public}@: %{public}@"
+ "%s #effects resetting hinted effects set-up to retarget them"
+ "%s action: %@, turnIdentifier: %@"
+ "'\xa4\xd4A!"
+ "+[AFUISiriSAEEffectsViewController _normalizedCameraButtonRectForIndex:]"
+ "+[AFUISiriSAEEffectsViewController _normalizedLockButtonRectForIndex:]"
+ "+[AFUISiriSAEEffectsViewController normalizedCameraButtonRectWithScreen:]"
+ "+[AFUISiriSAEEffectsViewController normalizedCameraButtonRectWithScreen:]_block_invoke"
+ "+[AFUISiriSAEEffectsViewController normalizedLockButtonRectWithScreen:]"
+ "+[AFUISiriSAEEffectsViewController normalizedLockButtonRectWithScreen:]_block_invoke"
+ "-[AFUISiriRemoteSceneViewController siriWillPerformDisplayTransition]_block_invoke"
+ "-[AFUISiriSAEEffectsViewController _resetEffectsSetUpForRetargeting]"
+ "-[AFUISiriSession performIFAction:turnIdentifier:]"
+ "AgentSessionKit is not available"
+ "AgentSessionKit is not present on this device; agent sessions are disabled"
+ "activeDisplay"
+ "com.apple.AssistantUI"
+ "continuous_conversation_homepod"
+ "deviceSnapshot-V68"
+ "displayIndexOneNormalizedCameraButtonRect"
+ "displayIndexOneNormalizedLockButtonRect"
+ "displayIndexZeroNormalizedCameraButtonRect"
+ "displayIndexZeroNormalizedLockButtonRect"
+ "display_transition_call"
+ "\x92\xf0\xf0\x81"
- "%s action: %@"
- "'\xa4\xd4!!"
- "+[AFUISiriSAEEffectsViewController normalizedCameraButtonRect]_block_invoke"
- "+[AFUISiriSAEEffectsViewController normalizedLockButtonRect]_block_invoke"
- "-[AFUISiriSession performIFAction:]"
- "CameraButtonNormalizedCGRect"
- "UserIntentPhysicalButtonNormalizedCGRect"
- "\x92\xf0\xf0a"
```
