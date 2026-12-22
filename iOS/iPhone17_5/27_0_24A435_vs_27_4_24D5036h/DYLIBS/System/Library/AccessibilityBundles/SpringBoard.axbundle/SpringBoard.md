## SpringBoard

> `/System/Library/AccessibilityBundles/SpringBoard.axbundle/SpringBoard`

```diff

-3048.0.0.0.0
-  __TEXT.__text: 0x38610
-  __TEXT.__objc_methlist: 0x4c34
+3050.3.23.0.0
+  __TEXT.__text: 0x42850
+  __TEXT.__objc_methlist: 0x53e4
   __TEXT.__dlopen_cstrs: 0x98
-  __TEXT.__const: 0xd0
-  __TEXT.__gcc_except_tab: 0xa60
-  __TEXT.__cstring: 0xa401
-  __TEXT.__oslogstring: 0x72a
-  __TEXT.__unwind_info: 0x12f0
+  __TEXT.__const: 0x108
+  __TEXT.__gcc_except_tab: 0xcb0
+  __TEXT.__cstring: 0xaf7a
+  __TEXT.__oslogstring: 0x1307
+  __TEXT.__unwind_info: 0x1560
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xdf0
-  __DATA_CONST.__objc_classlist: 0x960
-  __DATA_CONST.__objc_protolist: 0x30
+  __DATA_CONST.__const: 0x1008
+  __DATA_CONST.__objc_classlist: 0x9e0
+  __DATA_CONST.__objc_protolist: 0x38
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2568
+  __DATA_CONST.__objc_selrefs: 0x2a98
   __DATA_CONST.__objc_protorefs: 0x8
-  __DATA_CONST.__objc_superrefs: 0x3d0
+  __DATA_CONST.__objc_superrefs: 0x410
   __DATA_CONST.__objc_arraydata: 0x30
-  __DATA_CONST.__got: 0x5c0
-  __AUTH_CONST.__const: 0x770
-  __AUTH_CONST.__cfstring: 0xb940
-  __AUTH_CONST.__objc_const: 0xb270
-  __AUTH_CONST.__objc_intobj: 0xf0
+  __DATA_CONST.__got: 0x638
+  __AUTH_CONST.__const: 0x830
+  __AUTH_CONST.__cfstring: 0xca80
+  __AUTH_CONST.__objc_const: 0xbdd0
+  __AUTH_CONST.__objc_intobj: 0x108
   __AUTH_CONST.__objc_arrayobj: 0x48
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0xcd0
-  __DATA.__objc_ivar: 0x68
-  __DATA.__data: 0x248
+  __AUTH.__objc_data: 0xff0
+  __DATA.__objc_ivar: 0x8c
+  __DATA.__data: 0x2b0
   __DATA.__common: 0x11
-  __DATA.__bss: 0xd0
-  __DATA_DIRTY.__objc_data: 0x50f0
+  __DATA.__bss: 0x130
+  __DATA_DIRTY.__objc_data: 0x52d0
   __DATA_DIRTY.__data: 0x4
   __DATA_DIRTY.__bss: 0xb8
   - /System/Library/Frameworks/Accessibility.framework/Accessibility

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 7880FFFF-2072-3C16-8FBE-60F6348646E6
-  Functions: 1589
-  Symbols:   3804
-  CStrings:  1632
+  UUID: 31341A6D-C4B9-3A60-9D74-52E3AFB53C79
+  Functions: 1784
+  Symbols:   4153
+  CStrings:  1819
 
Symbols:
+ +[AXSpringBoardGlue handleActiveDisplayChangeForHardwareIdentifier:postScreenChange:]
+ +[AXSpringBoardGlue handleOrientationChangeToDeviceOrientation:]
+ +[SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility _accessibilityPerformValidations:]
+ +[SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility(SafeCategory) safeCategoryTargetClassName]
+ +[SBDynamicFlashlightActivityElementAccessibility _accessibilityPerformValidations:]
+ +[SBDynamicFlashlightActivityElementAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[SBDynamicFlashlightActivityElementAccessibility(SafeCategory) safeCategoryTargetClassName]
+ +[SBFolderWindowAccessibility _accessibilityPerformValidations:]
+ +[SBFolderWindowAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[SBFolderWindowAccessibility(SafeCategory) safeCategoryTargetClassName]
+ +[SBHomeScreenControllerAccessibility _accessibilityPerformValidations:]
+ +[SBHomeScreenControllerAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[SBHomeScreenControllerAccessibility(SafeCategory) safeCategoryTargetClassName]
+ +[SBNSObjectDisplayContentAccessibility _accessibilityPerformValidations:]
+ +[SBNSObjectDisplayContentAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[SBNSObjectDisplayContentAccessibility(SafeCategory) safeCategoryTargetClassName]
+ +[SBPosterEditingTransientOverlayViewControllerAccessibility _accessibilityPerformValidations:]
+ +[SBPosterEditingTransientOverlayViewControllerAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[SBPosterEditingTransientOverlayViewControllerAccessibility(SafeCategory) safeCategoryTargetClassName]
+ +[SBSplitViewHandleNubViewAccessibility _accessibilityPerformValidations:]
+ +[SBSplitViewHandleNubViewAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[SBSplitViewHandleNubViewAccessibility(SafeCategory) safeCategoryTargetClassName]
+ +[SpeakScreenUnintendedInteractionObserver sharedObserver]
+ -[AXSBFolderFocusState .cxx_destruct]
+ -[AXSBFolderFocusState contributesHint]
+ -[AXSBFolderFocusState focusedItemBeforeOpening]
+ -[AXSBFolderFocusState forgetStateBeforeOpening]
+ -[AXSBFolderFocusState keyWindowBeforeOpening]
+ -[AXSBFolderFocusState mayHoldKeyboardFocus]
+ -[AXSBFolderFocusState openingFolder]
+ -[AXSBFolderFocusState openingToken]
+ -[AXSBFolderFocusState setContributesHint:]
+ -[AXSBFolderFocusState setFocusedItemBeforeOpening:]
+ -[AXSBFolderFocusState setKeyWindowBeforeOpening:]
+ -[AXSBFolderFocusState setOpeningFolder:]
+ -[AXSBFolderFocusState setOpeningToken:]
+ -[AXSBFolderFocusState setTookKeyboardFocus:]
+ -[AXSBFolderFocusState tookKeyboardFocus]
+ -[SBAppSwitcherAppAccessibilityElement _accessibilityHintIsInstructional]
+ -[SBChargingAlertElementAccessibility _updateBatteryContent]
+ -[SBCoverSheetPresentationManagerAccessibility _axIsOnInactiveDisplay]
+ -[SBDashBoardLockScreenEnvironmentAccessibility _axIsDisplayContentModeTransitionWakeWhileAwake:]
+ -[SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility _accessibilitySetRemoteElementIfNecessaryForScene:]
+ -[SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility _axActivePreflightScene]
+ -[SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility _axContextLayersForScene:]
+ -[SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility accessibilityElements]
+ -[SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility dealloc]
+ -[SBDynamicFlashlightActivityElementAccessibility setFlashlightState:]
+ -[SBFloatingDockWindowAccessibility _accessibilityIgnoresStatusBarFrame]
+ -[SBFloatingDockWindowAccessibility _axDockIsCoveredByAppSwitcher]
+ -[SBFloatingDockWindowAccessibility _axDockIsCoveredByFullScreenContent]
+ -[SBFloatingDockWindowAccessibility _axDockIsCoveredByHomeScreenFolder]
+ -[SBFloatingDockWindowAccessibility _axDockIsOccludedByOverlay]
+ -[SBFloatingDockWindowAccessibility _axIsNonPrimaryDisplayDockWindow]
+ -[SBFluidSwitcherItemContainerAccessibility _accessibilityArrangementActions]
+ -[SBFluidSwitcherItemContainerAccessibility _accessibilityCloseAppFromCustomAction:]
+ -[SBFluidSwitcherItemContainerAccessibility _accessibilityHintIsInstructional]
+ -[SBFluidSwitcherItemContainerAccessibility _axSwitcherViewController]
+ -[SBFluidSwitcherViewControllerAccessibility _axAppExposeBundleIdentifier]
+ -[SBFluidSwitcherViewControllerAccessibility _axAppLayoutIsPlaceableInDeck:]
+ -[SBFluidSwitcherViewControllerAccessibility _axPendingScrollAppLayout]
+ -[SBFluidSwitcherViewControllerAccessibility _axReachableAppLayouts]
+ -[SBFluidSwitcherViewControllerAccessibility _setAXPendingScrollAppLayout:]
+ -[SBFolderWindowAccessibility _axIsOccluded]
+ -[SBFolderWindowAccessibility accessibilityElementsHidden]
+ -[SBFolderWindowAccessibility accessibilityViewIsModal]
+ -[SBHomeScreenControllerAccessibility _accessibilityIsWindowBehindOpenFolder:]
+ -[SBHomeScreenControllerAccessibility _accessibilityOpenFolderHoldsKeyboardFocus]
+ -[SBHomeScreenControllerAccessibility _axFolderFocusState]
+ -[SBHomeScreenControllerAccessibility _axFolderWindow]
+ -[SBHomeScreenControllerAccessibility _axHomeScreenKeyWindow]
+ -[SBHomeScreenControllerAccessibility _axHomeScreenWindow]
+ -[SBHomeScreenControllerAccessibility _axOpenedFolderControllerInFolderWindow]
+ -[SBHomeScreenControllerAccessibility _axRestoreKeyboardFocusToView:]
+ -[SBHomeScreenControllerAccessibility _axUpdateFolderKeyboardFocusHint]
+ -[SBHomeScreenControllerAccessibility _updateHomeScreenVisibleKeyboardFocusDeferringRule]
+ -[SBHomeScreenControllerAccessibility iconManager:didCloseFolder:]
+ -[SBHomeScreenControllerAccessibility iconManager:didOpenFolder:]
+ -[SBHomeScreenControllerAccessibility iconManager:willCloseFolder:]
+ -[SBHomeScreenControllerAccessibility iconManager:willOpenFolder:]
+ -[SBHomeScreenWindowAccessibility _accessibilityHitTest:withEvent:]
+ -[SBHomeScreenWindowAccessibility _accessibilityIsHomeScreenOccluded]
+ -[SBHomeScreenWindowAccessibility _accessibilityIsMainAppSwitcherCoveringHomeScreen]
+ -[SBHomeScreenWindowAccessibility _axIsBehindOpenFolderHoldingKeyboardFocus]
+ -[SBKeyboardFocusCoordinatorAccessibility _accessibilityDeferringGraphFocusLockForScene:fromWindowScene:]
+ -[SBKeyboardFocusCoordinatorAccessibility _axDeferringGraphFocusLockForScene:]
+ -[SBKeyboardFocusCoordinatorAccessibility _axDeferringGraphFocusLockForScene:fromWindowScene:]
+ -[SBKeyboardFocusCoordinatorAccessibility _axFocusRequesterDeathWatcher]
+ -[SBKeyboardFocusCoordinatorAccessibility _axFullKeyboardAccessDaemonPid]
+ -[SBKeyboardFocusCoordinatorAccessibility _axSceneForPid:sceneID:]
+ -[SBKeyboardFocusCoordinatorAccessibility _axSetFocusRequesterDeathWatcher:]
+ -[SBLockScreenManagerAccessibility _axAuthenticationFailureAnnouncement:]
+ -[SBNSObjectDisplayContentAccessibility _accessibilityIsDisplayContentActive]
+ -[SBPosterEditingTransientOverlayViewControllerAccessibility _axIsVisible]
+ -[SBPosterEditingTransientOverlayViewControllerAccessibility _axKeyboardFocusDeferral]
+ -[SBPosterEditingTransientOverlayViewControllerAccessibility _axLockKeyboardFocusToEditingSceneWithRemainingAttempts:]
+ -[SBPosterEditingTransientOverlayViewControllerAccessibility _axReleaseKeyboardFocusDeferral]
+ -[SBPosterEditingTransientOverlayViewControllerAccessibility _axSetIsVisible:]
+ -[SBPosterEditingTransientOverlayViewControllerAccessibility _axSetKeyboardFocusDeferral:]
+ -[SBPosterEditingTransientOverlayViewControllerAccessibility viewDidAppear:]
+ -[SBPosterEditingTransientOverlayViewControllerAccessibility viewDidDisappear:]
+ -[SBPosterEditingTransientOverlayViewControllerAccessibility viewWillDisappear:]
+ -[SBRecordingIndicatorViewControllerAccessibility _axLoadAccessibilityInformationForIndicator:]
+ -[SBRecordingIndicatorViewControllerAccessibility _axLoadAccessibilityInformationForIndicatorView:overridesInvisibility:]
+ -[SBSplitViewHandleNubViewAccessibility _axActionForBundleID:appName:formatKey:fallbackKey:gesture:]
+ -[SBSplitViewHandleNubViewAccessibility _axAppNameFromLayout:]
+ -[SBSplitViewHandleNubViewAccessibility _axAppsRegionModel]
+ -[SBSplitViewHandleNubViewAccessibility _axBundleIdentifierFromLayout:]
+ -[SBSplitViewHandleNubViewAccessibility _axHasTwoAppSplit]
+ -[SBSplitViewHandleNubViewAccessibility _axHitTestZoneContainsPoint:]
+ -[SBSplitViewHandleNubViewAccessibility _axHitTestZoneInSuperview]
+ -[SBSplitViewHandleNubViewAccessibility _axIsStronglyPaired]
+ -[SBSplitViewHandleNubViewAccessibility _axSendHitTestOverrideFrame:]
+ -[SBSplitViewHandleNubViewAccessibility _axUpdateHitTestOverride]
+ -[SBSplitViewHandleNubViewAccessibility accessibilityCustomActions]
+ -[SBSplitViewHandleNubViewAccessibility accessibilityFrame]
+ -[SBSplitViewHandleNubViewAccessibility accessibilityLabel]
+ -[SBSplitViewHandleNubViewAccessibility accessibilityValue]
+ -[SBSplitViewHandleNubViewAccessibility didMoveToWindow]
+ -[SBSplitViewHandleNubViewAccessibility isAccessibilityElement]
+ -[SBSplitViewHandleNubViewAccessibility layoutSubviews]
+ -[SBSplitViewHandleNubViewAccessibility willMoveToWindow:]
+ -[SBStatusBarWindowAccessibility _accessibilityHitTest:withEvent:]
+ -[SBStatusBarWindowAccessibility _axShouldDeferToActiveDisplayStatusBar]
+ -[SBStatusBarWindowAccessibility _axStatusBarWrapper]
+ -[SBStatusBarWindowAccessibility _axStatusBar]
+ -[SBStatusBarWindowAccessibility _isStatusBarWindow]
+ -[SBSwitcherShelfViewControllerAccessibility initWithShelf:dataSource:delegate:applicationController:pictureInPictureCoordinator:]
+ -[STUIStatusBarAccessibility__SpringBoardFramework__SystemStatusUI _accessibilityScrollToTopForStatusBarItem:]
+ -[SpeakScreenGestureRecognizer gestureRecognizerShouldBegin:]
+ -[SpeakScreenGestureRecognizer initWithTarget:action:]
+ -[SpeakScreenGestureRecognizer reset]
+ -[SpeakScreenGestureRecognizer touchesBegan:withEvent:]
+ -[SpeakScreenUnintendedInteractionObserver touchBeganAtTimestampOverlapsSuppression:]
+ -[SpeakScreenUnintendedInteractionObserver unintendedInteractionSuppressionCoordinatorDidEnableInteractions:]
+ -[SpeakScreenUnintendedInteractionObserver unintendedInteractionSuppressionCoordinatorWillDisableInteractions:]
+ -[SpringBoardAccessibility _accessibilityElementsForStatusBar:sorted:]
+ -[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:forWindowScene:]
+ -[SpringBoardAccessibility _axAcquireOrientationDeferralAssertionForDisplayID:]
+ -[SpringBoardAccessibility _axActivateActiveInterfaceOrientationObserver]
+ -[SpringBoardAccessibility _axHandleActiveInterfaceOrientationState:]
+ -[SpringBoardAccessibility _axIsContentTransferSwap]
+ -[SpringBoardAccessibility _axSBDisplayContentModeCoordinator]
+ -[SpringBoardAccessibility _axTeardownActiveInterfaceOrientationObserver]
+ -[SpringBoardAccessibility displayContentModeCoordinator:handleDisplayContentModeTransition:]
+ -[SpringBoardAccessibility displayContentModeCoordinator:handleSwapTransitionFromPrimaryWindowScene:toPrimaryWindowScene:withContinuationLockProvider:]
+ GCC_except_table1081
+ GCC_except_table1083
+ GCC_except_table111
+ GCC_except_table1175
+ GCC_except_table1246
+ GCC_except_table1266
+ GCC_except_table127
+ GCC_except_table1273
+ GCC_except_table1277
+ GCC_except_table1281
+ GCC_except_table1284
+ GCC_except_table1289
+ GCC_except_table1437
+ GCC_except_table1447
+ GCC_except_table1454
+ GCC_except_table1458
+ GCC_except_table1495
+ GCC_except_table1499
+ GCC_except_table1504
+ GCC_except_table1507
+ GCC_except_table1526
+ GCC_except_table1532
+ GCC_except_table1534
+ GCC_except_table1538
+ GCC_except_table1546
+ GCC_except_table1552
+ GCC_except_table1563
+ GCC_except_table1565
+ GCC_except_table1635
+ GCC_except_table1642
+ GCC_except_table1643
+ GCC_except_table1710
+ GCC_except_table172
+ GCC_except_table1764
+ GCC_except_table228
+ GCC_except_table251
+ GCC_except_table281
+ GCC_except_table285
+ GCC_except_table311
+ GCC_except_table337
+ GCC_except_table342
+ GCC_except_table345
+ GCC_except_table407
+ GCC_except_table419
+ GCC_except_table462
+ GCC_except_table54
+ GCC_except_table568
+ GCC_except_table631
+ GCC_except_table658
+ GCC_except_table664
+ GCC_except_table665
+ GCC_except_table667
+ GCC_except_table779
+ GCC_except_table780
+ GCC_except_table782
+ GCC_except_table784
+ GCC_except_table79
+ GCC_except_table798
+ GCC_except_table806
+ GCC_except_table810
+ GCC_except_table815
+ GCC_except_table817
+ GCC_except_table838
+ GCC_except_table840
+ GCC_except_table858
+ GCC_except_table880
+ GCC_except_table887
+ GCC_except_table93
+ GCC_except_table955
+ GCC_except_table99
+ _AXActiveSBBacklightController
+ _AXDeviceIsViridian
+ _AXDeviceSupportsArrangementMultitasking
+ _AXLogAppAccessibility
+ _AXRemoteElementConcatSceneUUIDAndContextId
+ _AXSBAnnounceLockScreenCoaching
+ _AXSpringBoardKeyboardFocusUsesDeferringGraph
+ _AXSpringBoardKeyboardFocusUsesDeferringGraph.onceToken
+ _AXSpringBoardKeyboardFocusUsesDeferringGraph.usesDeferringGraph
+ _AXStringForDisplayContentMode
+ _AXStringForSurfaceType
+ _AX_SBIconLocationFloatingDockUtilities_block_invoke.sLastText
+ _AX_SBIconLocationFloatingDockUtilities_block_invoke.sLastTime
+ _CGRectNull
+ _OBJC_CLASS_$_AXBackBoardServer
+ _OBJC_CLASS_$_AXSBFolderFocusState
+ _OBJC_CLASS_$_FBSActiveInterfaceOrientationObserver
+ _OBJC_CLASS_$_FBSceneLayer
+ _OBJC_CLASS_$_NSProcessInfo
+ _OBJC_CLASS_$_NSThread
+ _OBJC_CLASS_$_NSUUID
+ _OBJC_CLASS_$_SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility
+ _OBJC_CLASS_$_SBDynamicFlashlightActivityElementAccessibility
+ _OBJC_CLASS_$_SBFolderWindowAccessibility
+ _OBJC_CLASS_$_SBHomeScreenControllerAccessibility
+ _OBJC_CLASS_$_SBNSObjectDisplayContentAccessibility
+ _OBJC_CLASS_$_SBPosterEditingTransientOverlayViewControllerAccessibility
+ _OBJC_CLASS_$_SBSplitViewHandleNubViewAccessibility
+ _OBJC_CLASS_$_SpeakScreenUnintendedInteractionObserver
+ _OBJC_CLASS_$_UIFocusUpdateContext
+ _OBJC_CLASS_$_UIImage
+ _OBJC_CLASS_$___SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility_super
+ _OBJC_CLASS_$___SBDynamicFlashlightActivityElementAccessibility_super
+ _OBJC_CLASS_$___SBFolderWindowAccessibility_super
+ _OBJC_CLASS_$___SBHomeScreenControllerAccessibility_super
+ _OBJC_CLASS_$___SBNSObjectDisplayContentAccessibility_super
+ _OBJC_CLASS_$___SBPosterEditingTransientOverlayViewControllerAccessibility_super
+ _OBJC_CLASS_$___SBSplitViewHandleNubViewAccessibility_super
+ _OBJC_IVAR_$_AXSBFolderFocusState._contributesHint
+ _OBJC_IVAR_$_AXSBFolderFocusState._focusedItemBeforeOpening
+ _OBJC_IVAR_$_AXSBFolderFocusState._keyWindowBeforeOpening
+ _OBJC_IVAR_$_AXSBFolderFocusState._openingFolder
+ _OBJC_IVAR_$_AXSBFolderFocusState._openingToken
+ _OBJC_IVAR_$_AXSBFolderFocusState._tookKeyboardFocus
+ _OBJC_IVAR_$_SpeakScreenGestureRecognizer._firstTouchTimestamp
+ _OBJC_IVAR_$_SpeakScreenUnintendedInteractionObserver._lastSuppressionEndTimestamp
+ _OBJC_IVAR_$_SpeakScreenUnintendedInteractionObserver._suppressingInteractions
+ _OBJC_METACLASS_$_AXSBFolderFocusState
+ _OBJC_METACLASS_$_SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility
+ _OBJC_METACLASS_$_SBDynamicFlashlightActivityElementAccessibility
+ _OBJC_METACLASS_$_SBFolderWindowAccessibility
+ _OBJC_METACLASS_$_SBHomeScreenControllerAccessibility
+ _OBJC_METACLASS_$_SBNSObjectDisplayContentAccessibility
+ _OBJC_METACLASS_$_SBPosterEditingTransientOverlayViewControllerAccessibility
+ _OBJC_METACLASS_$_SBSplitViewHandleNubViewAccessibility
+ _OBJC_METACLASS_$_SpeakScreenUnintendedInteractionObserver
+ _OBJC_METACLASS_$___SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility_super
+ _OBJC_METACLASS_$___SBDynamicFlashlightActivityElementAccessibility_super
+ _OBJC_METACLASS_$___SBFolderWindowAccessibility_super
+ _OBJC_METACLASS_$___SBHomeScreenControllerAccessibility_super
+ _OBJC_METACLASS_$___SBNSObjectDisplayContentAccessibility_super
+ _OBJC_METACLASS_$___SBPosterEditingTransientOverlayViewControllerAccessibility_super
+ _OBJC_METACLASS_$___SBSplitViewHandleNubViewAccessibility_super
+ _UIFocusDidUpdateNotification
+ _UIFocusUpdateContextKey
+ __AXSBActiveInterfaceOrientationObserver
+ __AXSBDisplayTransferGeneration
+ __AXSBLastBroadcastDisplayIdentity
+ __AXSBLastBroadcastOrientation
+ __OBJC_$_CLASS_METHODS_SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility(SafeCategory)
+ __OBJC_$_CLASS_METHODS_SBDynamicFlashlightActivityElementAccessibility(SafeCategory)
+ __OBJC_$_CLASS_METHODS_SBFolderWindowAccessibility(SafeCategory)
+ __OBJC_$_CLASS_METHODS_SBHomeScreenControllerAccessibility(SafeCategory)
+ __OBJC_$_CLASS_METHODS_SBNSObjectDisplayContentAccessibility(SafeCategory)
+ __OBJC_$_CLASS_METHODS_SBPosterEditingTransientOverlayViewControllerAccessibility(SafeCategory)
+ __OBJC_$_CLASS_METHODS_SBSplitViewHandleNubViewAccessibility(SafeCategory)
+ __OBJC_$_CLASS_METHODS_SpeakScreenUnintendedInteractionObserver
+ __OBJC_$_INSTANCE_METHODS_AXSBFolderFocusState
+ __OBJC_$_INSTANCE_METHODS_SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility
+ __OBJC_$_INSTANCE_METHODS_SBDynamicFlashlightActivityElementAccessibility
+ __OBJC_$_INSTANCE_METHODS_SBFolderWindowAccessibility
+ __OBJC_$_INSTANCE_METHODS_SBHomeScreenControllerAccessibility
+ __OBJC_$_INSTANCE_METHODS_SBNSObjectDisplayContentAccessibility
+ __OBJC_$_INSTANCE_METHODS_SBPosterEditingTransientOverlayViewControllerAccessibility
+ __OBJC_$_INSTANCE_METHODS_SBSplitViewHandleNubViewAccessibility
+ __OBJC_$_INSTANCE_METHODS_SpeakScreenUnintendedInteractionObserver
+ __OBJC_$_INSTANCE_VARIABLES_AXSBFolderFocusState
+ __OBJC_$_INSTANCE_VARIABLES_SpeakScreenGestureRecognizer
+ __OBJC_$_INSTANCE_VARIABLES_SpeakScreenUnintendedInteractionObserver
+ __OBJC_$_PROP_LIST_AXSBFolderFocusState
+ __OBJC_$_PROP_LIST_SpeakScreenGestureRecognizer
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_UIGestureRecognizerDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_UIGestureRecognizerDelegate
+ __OBJC_$_PROTOCOL_REFS_UIGestureRecognizerDelegate
+ __OBJC_CLASS_PROTOCOLS_$_SpeakScreenGestureRecognizer
+ __OBJC_CLASS_RO_$_AXSBFolderFocusState
+ __OBJC_CLASS_RO_$_SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility
+ __OBJC_CLASS_RO_$_SBDynamicFlashlightActivityElementAccessibility
+ __OBJC_CLASS_RO_$_SBFolderWindowAccessibility
+ __OBJC_CLASS_RO_$_SBHomeScreenControllerAccessibility
+ __OBJC_CLASS_RO_$_SBNSObjectDisplayContentAccessibility
+ __OBJC_CLASS_RO_$_SBPosterEditingTransientOverlayViewControllerAccessibility
+ __OBJC_CLASS_RO_$_SBSplitViewHandleNubViewAccessibility
+ __OBJC_CLASS_RO_$_SpeakScreenUnintendedInteractionObserver
+ __OBJC_CLASS_RO_$___SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility_super
+ __OBJC_CLASS_RO_$___SBDynamicFlashlightActivityElementAccessibility_super
+ __OBJC_CLASS_RO_$___SBFolderWindowAccessibility_super
+ __OBJC_CLASS_RO_$___SBHomeScreenControllerAccessibility_super
+ __OBJC_CLASS_RO_$___SBNSObjectDisplayContentAccessibility_super
+ __OBJC_CLASS_RO_$___SBPosterEditingTransientOverlayViewControllerAccessibility_super
+ __OBJC_CLASS_RO_$___SBSplitViewHandleNubViewAccessibility_super
+ __OBJC_LABEL_PROTOCOL_$_UIGestureRecognizerDelegate
+ __OBJC_METACLASS_RO_$_AXSBFolderFocusState
+ __OBJC_METACLASS_RO_$_SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility
+ __OBJC_METACLASS_RO_$_SBDynamicFlashlightActivityElementAccessibility
+ __OBJC_METACLASS_RO_$_SBFolderWindowAccessibility
+ __OBJC_METACLASS_RO_$_SBHomeScreenControllerAccessibility
+ __OBJC_METACLASS_RO_$_SBNSObjectDisplayContentAccessibility
+ __OBJC_METACLASS_RO_$_SBPosterEditingTransientOverlayViewControllerAccessibility
+ __OBJC_METACLASS_RO_$_SBSplitViewHandleNubViewAccessibility
+ __OBJC_METACLASS_RO_$_SpeakScreenUnintendedInteractionObserver
+ __OBJC_METACLASS_RO_$___SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility_super
+ __OBJC_METACLASS_RO_$___SBDynamicFlashlightActivityElementAccessibility_super
+ __OBJC_METACLASS_RO_$___SBFolderWindowAccessibility_super
+ __OBJC_METACLASS_RO_$___SBHomeScreenControllerAccessibility_super
+ __OBJC_METACLASS_RO_$___SBNSObjectDisplayContentAccessibility_super
+ __OBJC_METACLASS_RO_$___SBPosterEditingTransientOverlayViewControllerAccessibility_super
+ __OBJC_METACLASS_RO_$___SBSplitViewHandleNubViewAccessibility_super
+ __OBJC_PROTOCOL_$_UIGestureRecognizerDelegate
+ ___100-[SBSplitViewHandleNubViewAccessibility _axActionForBundleID:appName:formatKey:fallbackKey:gesture:]_block_invoke
+ ___103-[SBDeviceApplicationSceneClassicAccessoryViewAccessibility _accessibilityLoadAccessibilityInformation]_block_invoke
+ ___105-[SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility _accessibilityResetRemoteElementArray]_block_invoke
+ ___110-[STUIStatusBarAccessibility__SpringBoardFramework__SystemStatusUI _accessibilityScrollToTopForStatusBarItem:]_block_invoke
+ ___118-[SBPosterEditingTransientOverlayViewControllerAccessibility _axLockKeyboardFocusToEditingSceneWithRemainingAttempts:]_block_invoke
+ ___121-[SBRecordingIndicatorViewControllerAccessibility _axLoadAccessibilityInformationForIndicatorView:overridesInvisibility:]_block_invoke
+ ___151-[SpringBoardAccessibility displayContentModeCoordinator:handleSwapTransitionFromPrimaryWindowScene:toPrimaryWindowScene:withContinuationLockProvider:]_block_invoke
+ ___151-[SpringBoardAccessibility displayContentModeCoordinator:handleSwapTransitionFromPrimaryWindowScene:toPrimaryWindowScene:withContinuationLockProvider:]_block_invoke_2
+ ___48-[SpringBoardAccessibility accessibilityDisable]_block_invoke
+ ___58+[SpeakScreenUnintendedInteractionObserver sharedObserver]_block_invoke
+ ___58+[SpeakScreenUnintendedInteractionObserver sharedObserver]_block_invoke_2
+ ___61-[SpringBoardAccessibility _accessibilityPerformOneTimeSetup]_block_invoke_3
+ ___66-[SBHomeScreenControllerAccessibility iconManager:willOpenFolder:]_block_invoke
+ ___66-[SBKeyboardFocusCoordinatorAccessibility _axSceneForPid:sceneID:]_block_invoke
+ ___66-[SBKeyboardFocusCoordinatorAccessibility _axSceneForPid:sceneID:]_block_invoke_2
+ ___67-[SBSplitViewHandleNubViewAccessibility accessibilityCustomActions]_block_invoke
+ ___67-[SBSplitViewHandleNubViewAccessibility accessibilityCustomActions]_block_invoke_2
+ ___67-[SBSplitViewHandleNubViewAccessibility accessibilityCustomActions]_block_invoke_3
+ ___67-[SBSplitViewHandleNubViewAccessibility accessibilityCustomActions]_block_invoke_4
+ ___68-[SBFluidSwitcherViewControllerAccessibility _axReachableAppLayouts]_block_invoke
+ ___69-[SBHomeScreenControllerAccessibility _axRestoreKeyboardFocusToView:]_block_invoke
+ ___69-[SBHomeScreenControllerAccessibility _axRestoreKeyboardFocusToView:]_block_invoke_2
+ ___69-[SBHomeScreenControllerAccessibility _axRestoreKeyboardFocusToView:]_block_invoke_3
+ ___70-[SpringBoardAccessibility _accessibilityElementsForStatusBar:sorted:]_block_invoke
+ ___70-[SpringBoardAccessibility _accessibilityElementsForStatusBar:sorted:]_block_invoke_2
+ ___70-[SpringBoardAccessibility _accessibilityElementsForStatusBar:sorted:]_block_invoke_3
+ ___73-[SBKeyboardFocusCoordinatorAccessibility _axFullKeyboardAccessDaemonPid]_block_invoke
+ ___73-[SBKeyboardFocusCoordinatorAccessibility _axFullKeyboardAccessDaemonPid]_block_invoke_2
+ ___73-[SpringBoardAccessibility _axActivateActiveInterfaceOrientationObserver]_block_invoke
+ ___73-[SpringBoardAccessibility _axActivateActiveInterfaceOrientationObserver]_block_invoke_2
+ ___77-[SBFluidSwitcherItemContainerAccessibility _accessibilityArrangementActions]_block_invoke
+ ___77-[SBFluidSwitcherItemContainerAccessibility _accessibilityArrangementActions]_block_invoke_2
+ ___77-[SBNSObjectDisplayContentAccessibility _accessibilityIsDisplayContentActive]_block_invoke
+ ___79-[SpringBoardAccessibility _axAcquireOrientationDeferralAssertionForDisplayID:]_block_invoke
+ ___82-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:forWindowScene:]_block_invoke
+ ___82-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:forWindowScene:]_block_invoke_2
+ ___82-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:forWindowScene:]_block_invoke_3
+ ___82-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:forWindowScene:]_block_invoke_4
+ ___82-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:forWindowScene:]_block_invoke_5
+ ___93-[SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility _axContextLayersForScene:]_block_invoke
+ ___93-[SpringBoardAccessibility displayContentModeCoordinator:handleDisplayContentModeTransition:]_block_invoke
+ ___93-[SpringBoardAccessibility displayContentModeCoordinator:handleDisplayContentModeTransition:]_block_invoke_2
+ ___93-[SpringBoardAccessibility displayContentModeCoordinator:handleDisplayContentModeTransition:]_block_invoke_3
+ ___93-[SpringBoardAccessibility displayContentModeCoordinator:handleDisplayContentModeTransition:]_block_invoke_4
+ ___93-[SpringBoardAccessibility displayContentModeCoordinator:handleDisplayContentModeTransition:]_block_invoke_5
+ ___94-[SBKeyboardFocusCoordinatorAccessibility _axDeferringGraphFocusLockForScene:fromWindowScene:]_block_invoke
+ ___94-[SBKeyboardFocusCoordinatorAccessibility _axDeferringGraphFocusLockForScene:fromWindowScene:]_block_invoke_2
+ ___AXSBAnnounceLockScreenCoaching_block_invoke
+ ___AXSpringBoardKeyboardFocusUsesDeferringGraph_block_invoke
+ ___SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility___accessibilityGetRemoteElementArray
+ ___SBFluidSwitcherViewControllerAccessibility___axPendingScrollAppLayout
+ ___SBKeyboardFocusCoordinatorAccessibility___axFocusRequesterDeathWatcher
+ ___SBPosterEditingTransientOverlayViewControllerAccessibility___axIsVisible
+ ___SBPosterEditingTransientOverlayViewControllerAccessibility___axKeyboardFocusDeferral
+ ____AXSBSetDisplayContentModeTransitionInProgress_block_invoke
+ ___block_descriptor_32_e11_v24?0816l
+ ___block_descriptor_40_e37_B16?0"UIAccessibilityCustomAction"8l
+ ___block_descriptor_40_e8_32s_e15_B32?08Q16^B24ls32l8
+ ___block_descriptor_41_e27_q24?0"UIView"8"UIView"16lu32l8
+ ___block_descriptor_48_e8_32s40s_e37_B16?0"UIAccessibilityCustomAction"8ls32l8s40l8
+ ___block_descriptor_48_e8_32s_e37_B16?0"UIAccessibilityCustomAction"8ls32l8
+ ___block_descriptor_48_e8_32w40w_e50_v16?0"FBSActiveInterfaceOrientationStateUpdate"8lw32l8w40l8
+ ___block_descriptor_48_e8_32w_e5_v8?0lw32l8
+ ___block_descriptor_49_e8_32bs40w_e5_v8?0lw40l8s32l8
+ ___block_descriptor_56_e8_32s40bs48w_e24_v16?0"NSNotification"8lw48l8s32l8s40l8
+ ___block_descriptor_56_e8_32s40w48w_e5_v8?0lw40l8w48l8s32l8
+ ___block_descriptor_56_e8_32s_e5_v8?0ls32l8
+ ___block_descriptor_56_e8_32s_e5_v8?0lu40l8s32l8
+ ___block_descriptor_65_e8_32s40s48s56bs_e11_v16?0B8B12ls32l8s40l8s56l8s48l8
+ ___block_descriptor_65_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s56l8s48l8
+ ___block_descriptor_72_e8_32s40s48s56s64r_e5_v8?0lr64l8s32l8s40l8s48l8s56l8
+ __handleAuthenticationFeedback:.sLastFailureFeedbackTime
+ __os_feature_enabled_impl
+ __os_log_fault_impl
+ _dispatch_after
+ _dispatch_time
+ _kAXPageScrollShouldSpeakElement
+ _objc_retain_x10
+ _objc_retain_x27
+ _sharedObserver.SharedObserver
+ _sharedObserver.onceToken
- -[SBFluidSwitcherViewControllerAccessibility _axPostScreenChangeToFocusAppLayout:attempt:]
- -[SBKeyboardFocusCoordinatorAccessibility _accessibilityTokenStringForPid:sceneID:]
- -[SBSwitcherShelfViewControllerAccessibility initWithShelf:dataSource:delegate:applicationController:]
- GCC_except_table103
- GCC_except_table1114
- GCC_except_table1134
- GCC_except_table1141
- GCC_except_table1145
- GCC_except_table1148
- GCC_except_table119
- GCC_except_table1300
- GCC_except_table1326
- GCC_except_table1330
- GCC_except_table1335
- GCC_except_table1338
- GCC_except_table1357
- GCC_except_table1363
- GCC_except_table1365
- GCC_except_table1373
- GCC_except_table1379
- GCC_except_table1390
- GCC_except_table1392
- GCC_except_table1515
- GCC_except_table1569
- GCC_except_table208
- GCC_except_table229
- GCC_except_table257
- GCC_except_table261
- GCC_except_table287
- GCC_except_table313
- GCC_except_table318
- GCC_except_table321
- GCC_except_table382
- GCC_except_table394
- GCC_except_table437
- GCC_except_table48
- GCC_except_table543
- GCC_except_table578
- GCC_except_table605
- GCC_except_table611
- GCC_except_table614
- GCC_except_table71
- GCC_except_table714
- GCC_except_table720
- GCC_except_table721
- GCC_except_table723
- GCC_except_table725
- GCC_except_table738
- GCC_except_table745
- GCC_except_table746
- GCC_except_table750
- GCC_except_table752
- GCC_except_table775
- GCC_except_table791
- GCC_except_table813
- GCC_except_table820
- GCC_except_table85
- GCC_except_table91
- GCC_except_table962
- GCC_except_table964
- __AXLogWithFacility
- ___67-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:]_block_invoke
- ___67-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:]_block_invoke_2
- ___67-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:]_block_invoke_3
- ___67-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:]_block_invoke_4
- ___67-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:]_block_invoke_5
- ___67-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:]_block_invoke_6
- ___67-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:]_block_invoke_7
- ___67-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:]_block_invoke_8
- ___67-[SpringBoardAccessibility _accessibilityStatusBarElements:sorted:]_block_invoke_9
- ___83-[SBKeyboardFocusCoordinatorAccessibility _accessibilityTokenStringForPid:sceneID:]_block_invoke
- ___83-[SBKeyboardFocusCoordinatorAccessibility _accessibilityTokenStringForPid:sceneID:]_block_invoke_2
- ___90-[SBFluidSwitcherViewControllerAccessibility _axPostScreenChangeToFocusAppLayout:attempt:]_block_invoke
- ___93-[SBRecordingIndicatorViewControllerAccessibility _accessibilityLoadAccessibilityInformation]_block_invoke
- ___block_descriptor_40_e27_q24?0"UIView"8"UIView"16lu32l8
- ___block_descriptor_48_e8_32s40bs_e11_v16?0B8B12ls40l8s32l8
- ___block_descriptor_56_e8_32s40w_e5_v8?0lw40l8s32l8
- ___block_descriptor_64_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s56l8s48l8
CStrings:
+ ".auxiliaryContent"
+ ".cover"
+ ".default"
+ ".disabled"
+ ".inner"
+ ".invalid"
+ ".primaryContent"
+ ".surface3"
+ ".unknown"
+ "0`"
+ "AXSBFolderFocusState"
+ "AXSBFolderKeyboardFocusHolderCount"
+ "AXSBFolderMayHoldKeyboardFocus"
+ "AXSBFolderWindowOccluded"
+ "Applying screen curtain change to %d"
+ "CSNotificationDispatcher"
+ "Cannot determine SpringBoard focus lock state under the deferring graph; assuming not locked."
+ "Cannot lock keyboard focus to scene %{public}@ under the deferring graph. hostWindowScene: %@, target: %@, reason: %@"
+ "Could not check in as: %{public}s"
+ "Could not route keyboard focus to the poster editing scene. scene: %@, windowScene: %@"
+ "DeferringGraph"
+ "Error"
+ "FBSceneLayerManager"
+ "FKA: folder closed, returning keyboard focus to %{public}@"
+ "FKA: keeping keyboard focus in the open folder's window"
+ "FKA: moving keyboard focus into opened folder %{public}@ (folder window key: %{BOOL}d)"
+ "FKA: opened folder is not hosted in the folder window, leaving keyboard focus alone"
+ "FKA: restoring keyboard focus to the item focused before the folder opened"
+ "Folder window %p occluded: %{BOOL}d (home screen hidden: %{BOOL}d, cover sheet visible: %{BOOL}d, scene showing home screen: %{BOOL}d, presenting folder: %{BOOL}d)"
+ "Found no accessibility daemon scene for pid: %@ sceneID: %@"
+ "Holding device orientation across all panels (requested displayID %u)"
+ "Holding device orientation device-wide (requested displayID %u)"
+ "Holding device orientation for displayID %u (window scene %{public}@)"
+ "Ignoring Speak Screen gesture: its touches began during or just after hinge motion"
+ "KeyboardArbiter"
+ "Lock button: returning SBBacklightActionNone, awake behind screen curtain"
+ "Locked keyboard focus to scene %{public}@ via the deferring graph, assertion: %{public}@"
+ "No Full Keyboard Access daemon to bound the keyboard focus override for pid: %i"
+ "Not posting screen change for cover sheet presented=%{BOOL}d on inactive display"
+ "PRUISModalRemoteViewController"
+ "Posting silent screen on: display content mode transition woke a panel while awake"
+ "Preflight remote elements stale; cleared and scheduled rebuild for next tick"
+ "Preflight remote elements validation failed. Expected: %@, Existing: %@"
+ "RBSProcessHandle"
+ "RBSProcessIdentity"
+ "Reset keyboard focus override for pid: %i because Full Keyboard Access (pid: %i) exited while it was in effect"
+ "SBAppsRegionModel"
+ "SBDeviceApplicationCounterRotatableSceneOverlayView"
+ "SBDeviceApplicationCounterRotatableSceneOverlayViewAccessibility"
+ "SBDeviceApplicationSceneView"
+ "SBDeviceOrientationUpdateDeferralManager"
+ "SBDisplayContentModeCoordinator"
+ "SBDynamicFlashlightActivityElement"
+ "SBDynamicFlashlightActivityElementAccessibility"
+ "SBDynamicFlashlightStateOff"
+ "SBDynamicFlashlightStateOn"
+ "SBFolderWindow"
+ "SBFolderWindowAccessibility"
+ "SBHomeScreenControllerAccessibility"
+ "SBKeyboardFocusLockReason"
+ "SBKeyboardFocusTarget"
+ "SBNSObjectDisplayContentAccessibility"
+ "SBPosterEditingTransientOverlayViewController"
+ "SBPosterEditingTransientOverlayViewControllerAccessibility"
+ "SBSceneView"
+ "SBSplitViewHandleNubView"
+ "SBSplitViewHandleNubViewAccessibility"
+ "SBStatusBarDefaults"
+ "SBSwitcherWindowManagementContext"
+ "SBUnintendedInteractionSuppressionCoordinator"
+ "SBVOT: failed to read entitlements for caller (pid=%d): %{public}@"
+ "SBWindowingSwitcherPersonality"
+ "STUIStatusBar_Wrapper"
+ "Screen curtain changed to %d while asleep, applying on next wake"
+ "Should always update remote view AX properties on the main thread"
+ "Speak Screen gesture began"
+ "Status bar scroll to top sent at x %.1f"
+ "Status bar scroll to top unavailable: scene view controller %{public}@, scene %d, content space %d"
+ "UIStatusBarTapAction"
+ "VoiceOverTouch is back... (%d)"
+ "_accessibilityIsHomeScreenOccluded"
+ "_axKeyboardFocusCoordinator"
+ "_axSceneStatusBarElements"
+ "_classicAppPhoneOnPadPrefersLandscape"
+ "_isInButterflyStrongPairConfiguration"
+ "_isInSplitPIP"
+ "_isPresentingFolder"
+ "_remoteViewController"
+ "_rotationButton"
+ "_sbWindowScene"
+ "_sceneIdentifier"
+ "_sceneView"
+ "_updateBatteryContent"
+ "_updateHomeScreenVisibleKeyboardFocusDeferringRule"
+ "_visibleOverlayAccessoryViews"
+ "_visibleUnderlayAccessoryViews"
+ "_windowManagementContext"
+ "accessibility:"
+ "acquireDeviceOrientationUpdateDeferralAssertionWithReason:"
+ "activated active interface orientation observer"
+ "addObserver:"
+ "app.has.multiple.windows"
+ "appsRegionModel"
+ "arrangement.move.left"
+ "arrangement.move.right"
+ "batteryPercentage"
+ "biometricLockout"
+ "broadcasting active interface orientation %ld (hardwareIdentifier=%{public}@, displayChanged=%d)"
+ "charging"
+ "classic.rotate.to.landscape.button"
+ "classic.rotate.to.portrait.button"
+ "com.apple.fullkeyboardaccess"
+ "content transfer: %{public}@ -> %{public}@, announce=%{BOOL}d (voiceOver=%{BOOL}d contentTransfer=%{BOOL}d)"
+ "content transfer: announcing move to %{public}@"
+ "continuousExposeIdentifier"
+ "coverSheetPresentationManager"
+ "currentContext"
+ "currentLeftAppLayout"
+ "currentRightAppLayout"
+ "currentTransitionContext"
+ "deferFromSBWindowScene:toTarget:lockReason:"
+ "delegate.windowControlsViewController"
+ "deviceOrientationUpdateDeferralManager"
+ "didMoveToWindow"
+ "display.transfer.to.cover"
+ "display.transfer.to.inner"
+ "displayConfiguration"
+ "displayContentModeCoordinator"
+ "displayContentModeForWindowScene:"
+ "displayID"
+ "enabled"
+ "flashlightState"
+ "folderWindow"
+ "handleForIdentifier:error:"
+ "hardwareIdentifier"
+ "hasOpenFolder"
+ "highLevelView"
+ "homeScreenWindow"
+ "iconManager:didCloseFolder:"
+ "iconManager:didOpenFolder:"
+ "iconManager:willCloseFolder:"
+ "iconManager:willOpenFolder:"
+ "identityForDaemonJobLabel:"
+ "initWithShelf:dataSource:delegate:applicationController:pictureInPictureCoordinator:"
+ "initWithType:xPosition:"
+ "interactive"
+ "isButterflyEnabled"
+ "isDisplayedWithLimitedSize"
+ "isFullScreen"
+ "isHomeScreenVisible"
+ "isInScreenOffMode"
+ "isKeyboardLayer"
+ "isKeyboardProxyLayer"
+ "isModeSwapTransition"
+ "isOn"
+ "layerManager"
+ "layers"
+ "layoutSubviews"
+ "lockscreen.press.home.to.unlock"
+ "lockscreen.swipe.up.to.unlock"
+ "mainDisplay"
+ "nubContainerView"
+ "nubHitTestSize"
+ "o^@"
+ "openedFolderController"
+ "primaryWindowScene"
+ "rectangle.lefthalf.inset.fill"
+ "rectangle.righthalf.inset.fill"
+ "sbWindowScene"
+ "sbui_systemArbitratedInterfaceOrientation"
+ "scene"
+ "sceneContentCoordinateSpace"
+ "screen"
+ "screen.displayIdentity"
+ "secondaryIndicator"
+ "sendActions:"
+ "setFlashlightState:"
+ "show.all.shelf.apps"
+ "singleTapOpensControlCenter"
+ "splitview.handle.dismiss.format"
+ "splitview.handle.dismiss.left"
+ "splitview.handle.dismiss.right"
+ "splitview.handle.fullscreen.format"
+ "splitview.handle.fullscreen.left"
+ "splitview.handle.fullscreen.right"
+ "splitview.handle.label"
+ "splitview.handle.pin"
+ "splitview.handle.pinned.value"
+ "splitview.handle.swap"
+ "splitview.handle.switch.left"
+ "splitview.handle.switch.right"
+ "splitview.handle.unpin"
+ "splitview.handle.unpinned.value"
+ "statusBarDefaults"
+ "statusBarOrientation"
+ "surfaceType"
+ "targetForFBScene:"
+ "trailingBatteryLabel"
+ "unintendedInteractionSuppressionCoordinator"
+ "v16@?0@\"FBSActiveInterfaceOrientationStateUpdate\"8"
+ "v24@?0@8@16"
+ "visibleSplitViewHandleNubViews"
+ "willMoveToWindow:"
+ "{CGSize=dd}"
- "AXStatusBarHasSyntheticElementsKey"
- "Could not check in as: %s\n"
- "Found nil tokenString for pid: %@ sceneID: %@"
- "SBNotificationDestination"
- "SBVOT: failed to read entitlements for caller (pid=%d): %@"
- "SBVOT: skipping screen curtain apply for enabled=%d because system is sleeping; will not be resynced on wake"
- "VoiceOverTouch is back... (%d)\n"
- "_clockWiseRotationButton"
- "_counterClockWiseRotationButton"
- "_notePipelineManagerChangedInterfaceOrientation: duration: updateMirroredDisplays: force: logMessage:"
- "alr_requiresPreflight"
- "clockwise.rotation.button"
- "counter.clockwise.rotation.button"
- "deviceOrientationUpdateDeferralAssertionWithReason:"
- "initWithShelf:dataSource:delegate:applicationController:"
- "visibleOverlayAccessoryViews"
- "visibleUnderlayAccessoryViews"
```
