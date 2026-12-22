## SpringBoardUIServices

> `/System/Library/PrivateFrameworks/SpringBoardUIServices.framework/SpringBoardUIServices`

```diff

-4636.115.0.0.0
-  __TEXT.__text: 0xa33b4
-  __TEXT.__objc_methlist: 0xe954
-  __TEXT.__const: 0xb48
-  __TEXT.__gcc_except_tab: 0x988
-  __TEXT.__cstring: 0xac53
+4637.3.4.101.0
+  __TEXT.__text: 0xaeea8
+  __TEXT.__objc_methlist: 0xfa7c
+  __TEXT.__const: 0xbd0
+  __TEXT.__gcc_except_tab: 0xac8
+  __TEXT.__cstring: 0xb024
   __TEXT.__dlopen_cstrs: 0x42e
   __TEXT.__ustring: 0x4
-  __TEXT.__oslogstring: 0x4802
-  __TEXT.__unwind_info: 0x3310
+  __TEXT.__oslogstring: 0x5628
+  __TEXT.__unwind_info: 0x36c0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2be8
-  __DATA_CONST.__objc_classlist: 0x998
+  __DATA_CONST.__const: 0x2db8
+  __DATA_CONST.__objc_classlist: 0xa00
   __DATA_CONST.__objc_catlist: 0xd8
-  __DATA_CONST.__objc_protolist: 0x4a8
+  __DATA_CONST.__objc_protolist: 0x4e0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x7d10
-  __DATA_CONST.__objc_protorefs: 0x140
-  __DATA_CONST.__objc_superrefs: 0x5f8
+  __DATA_CONST.__objc_selrefs: 0x8648
+  __DATA_CONST.__objc_protorefs: 0x158
+  __DATA_CONST.__objc_superrefs: 0x610
   __DATA_CONST.__objc_arraydata: 0x110
-  __DATA_CONST.__got: 0x10c8
-  __AUTH_CONST.__const: 0x9e0
-  __AUTH_CONST.__cfstring: 0xa340
-  __AUTH_CONST.__objc_const: 0x2db80
+  __DATA_CONST.__got: 0x1160
+  __AUTH_CONST.__const: 0xa40
+  __AUTH_CONST.__cfstring: 0xa740
+  __AUTH_CONST.__objc_const: 0x30528
   __AUTH_CONST.__objc_doubleobj: 0x160
   __AUTH_CONST.__objc_floatobj: 0x10
   __AUTH_CONST.__objc_intobj: 0x168
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__objc_arrayobj: 0x138
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x5140
-  __DATA.__objc_ivar: 0xd44
-  __DATA.__data: 0x3810
-  __DATA.__bss: 0x408
-  __DATA_DIRTY.__objc_data: 0xeb0
+  __AUTH.__objc_data: 0x5528
+  __DATA.__objc_ivar: 0xe58
+  __DATA.__data: 0x3ab0
+  __DATA.__bss: 0x418
+  __DATA_DIRTY.__objc_data: 0xed8
   __DATA_DIRTY.__data: 0x8
   __DATA_DIRTY.__bss: 0x8
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics
+  - /System/Library/Frameworks/CoreText.framework/CoreText
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit
   - /System/Library/Frameworks/IOSurface.framework/IOSurface

   - /System/Library/PrivateFrameworks/RunningBoardServices.framework/RunningBoardServices
   - /System/Library/PrivateFrameworks/SPOwner.framework/SPOwner
   - /System/Library/PrivateFrameworks/Sharing.framework/Sharing
+  - /System/Library/PrivateFrameworks/ShellSceneKit.framework/ShellSceneKit
   - /System/Library/PrivateFrameworks/SoftLinking.framework/SoftLinking
   - /System/Library/PrivateFrameworks/SpringBoardFoundation.framework/SpringBoardFoundation
   - /System/Library/PrivateFrameworks/SpringBoardServices.framework/SpringBoardServices

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libicucore.A.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: D09B665E-309E-3592-AECD-35563FF791F9
-  Functions: 4822
-  Symbols:   9462
-  CStrings:  1830
+  UUID: 980DD854-66D4-3963-9188-CC6EA2878DB2
+  Functions: 5162
+  Symbols:   9995
+  CStrings:  1918
 
Symbols:
+ +[SBLightPasscodeNumberPadButton _numberPadButtonOuterCircleDiameterForScreen:]
+ +[SBLightPasscodeNumberPadButton defaultSizeForScreen:]
+ +[SBLightPasscodeNumberPadButton outerCircleDiameter]
+ +[SBPasscodeNumberPadButton _isPortraitForScreen:]
+ +[SBPasscodeNumberPadButton _numberPadButtonOuterCircleDiameterForScreen:]
+ +[SBPasscodeNumberPadButton _sizingScreen]
+ +[SBPasscodeNumberPadButton _withSizingScreen:perform:]
+ +[SBPasscodeNumberPadButton defaultSizeForScreen:]
+ +[SBPasscodeNumberPadButton outerCircleDiameterForScreen:]
+ +[SBPasscodeNumberPadButton paddingOutsideRingForScreen:]
+ +[SBSUICloseToLockSceneExtension clientComponents]
+ +[SBSUICloseToLockSceneExtension clientSettingsExtensions]
+ +[SBSUICloseToLockSceneExtension hostComponents]
+ +[SBSUIDisplayYoinkingSceneExtension clientSettingsExtensions]
+ +[SBSUIDisplayYoinkingSceneExtension hostComponents]
+ +[SBSUIDisplayYoinkingSceneExtension settingsExtensions]
+ +[SBSUIRemoteAlertClientSettingsExtension configureSetting:]
+ +[SBSUISurfaceTypeSceneExtension clientComponents]
+ +[SBSUISurfaceTypeSceneExtension propagateToSceneWithDefinition:]
+ +[SBUIDeviceDeterminedConfiguration _configurationFromScreenSize:nativeBounds:scale:nativeScale:]
+ +[SBUIDeviceDeterminedConfiguration _configurationFromScreenSize:nativeBounds:surfaceType:scale:nativeScale:]
+ +[SBUIDeviceDeterminedConfiguration _configurationFromWindowScene:surfaceType:]
+ +[SBUIDeviceDeterminedConfiguration configurationFromDisplayConfigurationContext:]
+ +[SBUIDeviceDeterminedConfiguration configurationFromWindowScene:]
+ +[SBUIDisplayActivationTrackingSceneExtension hostComponents]
+ +[SBUIPasscodeLockNumberPad _buttonForCharacter:withLightStyle:screen:]
+ +[SBUIPasscodeLockNumberPad _desiredFrameForNumberPad:screen:]
+ +[SBUIPasscodeLockNumberPad _inputButtonCircleSizeForScreen:]
+ +[SBUIPasscodeLockNumberPad _inputButtonCircleSpacingForScreen:]
+ +[SBUIPasscodeLockViewFactory _passcodeLockViewForStyle:withLightStyle:dimmed:screen:]
+ +[SBUIPasscodeLockViewFactory installTonightPasscodeLockViewForUsersCurrentStyleDestinationScreen:]
+ +[SBUIPasscodeLockViewFactory lightPasscodeLockViewForStyle:destinationScreen:]
+ +[SBUIPasscodeLockViewFactory lightPasscodeLockViewForUsersCurrentStyleDestinationScreen:]
+ +[SBUIPasscodeLockViewFactory passcodeLockViewForStyle:destinationScreen:]
+ +[SBUIPasscodeLockViewFactory passcodeLockViewForUsersCurrentStyleDestinationScreen:]
+ +[SBUIPasscodeLockViewFactory undimmedLightPasscodeLockViewForStyle:destinationScreen:]
+ +[SBUIPasscodeLockViewFactory undimmedLightPasscodeLockViewForUsersCurrentStyleDestinationScreen:]
+ +[SBUIPasscodeLockViewFactory undimmedPasscodeLockViewForStyle:destinationScreen:]
+ +[SBUIPasscodeLockViewFactory undimmedPasscodeLockViewForUsersCurrentStyleDestinationScreen:]
+ +[SBUIPhoneUnlockWithWatchController errorCodeIndicatesWatchUnavailable:]
+ +[_SBSUIDisplayYoinkingWindow _isSecure]
+ -[FBSScene(SBSUICloseToLockClient) sbsui_closeToLockClient]
+ -[FBSScene(SBSUISurfaceTypeClient) sbsui_surfaceTypeClient]
+ -[SBSUICloseToLockClientComponent setCloseToLockDisabled:]
+ -[SBSUIDisplayYoinkingSceneComponent .cxx_destruct]
+ -[SBSUIDisplayYoinkingSceneComponent _reportSlideStateOfViewController:]
+ -[SBSUIDisplayYoinkingSceneComponent _sceneWillInvalidate:]
+ -[SBSUIDisplayYoinkingSceneComponent _scene]
+ -[SBSUIDisplayYoinkingSceneComponent _setScene:]
+ -[SBSUIDisplayYoinkingSceneComponent displayYoinkingViewControllerDidBeginInteraction:]
+ -[SBSUIDisplayYoinkingSceneComponent displayYoinkingViewControllerDidBeginSlide:]
+ -[SBSUIDisplayYoinkingSceneComponent displayYoinkingViewControllerDidCancelSlide:]
+ -[SBSUIDisplayYoinkingSceneComponent displayYoinkingViewControllerDidChangePastSwapThreshold:]
+ -[SBSUIDisplayYoinkingSceneComponent displayYoinkingViewControllerDidChangePastTouchBlockingThreshold:]
+ -[SBSUIDisplayYoinkingSceneComponent displayYoinkingViewControllerDidCompleteSlide:]
+ -[SBSUIDisplayYoinkingSceneComponent displayYoinkingViewControllerDidEndInteraction:]
+ -[SBSUIDisplayYoinkingSceneComponent initWithScene:]
+ -[SBSUIDisplayYoinkingSceneComponent scene:didUpdateSettings:]
+ -[SBSUIDisplayYoinkingSceneHostComponent .cxx_destruct]
+ -[SBSUIDisplayYoinkingSceneHostComponent _handleSliderStateChangeToPhase:pastSwapThreshold:pastTouchBlockingThreshold:interacting:]
+ -[SBSUIDisplayYoinkingSceneHostComponent delegate]
+ -[SBSUIDisplayYoinkingSceneHostComponent scene:didUpdateClientSettings:]
+ -[SBSUIDisplayYoinkingSceneHostComponent sceneWillDeactivate:withContext:]
+ -[SBSUIDisplayYoinkingSceneHostComponent setDelegate:]
+ -[SBSUIDisplayYoinkingSceneHostComponent slidePhase]
+ -[SBSUIDisplayYoinkingSceneSpecification affectsAppLifecycleIfInternal]
+ -[SBSUIDisplayYoinkingSceneSpecification affectsScreenOrientation]
+ -[SBSUIDisplayYoinkingSceneSpecification baseSceneComponentClassDictionary]
+ -[SBSUIDisplayYoinkingSceneSpecification defaultExtensions]
+ -[SBSUIDisplayYoinkingSceneSpecification isInternal]
+ -[SBSUIDisplayYoinkingSceneSpecification uiSceneSessionRole]
+ -[SBSUIDisplayYoinkingViewController .cxx_destruct]
+ -[SBSUIDisplayYoinkingViewController _canShowWhileLocked]
+ -[SBSUIDisplayYoinkingViewController _cancelSlideIfPending]
+ -[SBSUIDisplayYoinkingViewController _createActionSlider]
+ -[SBSUIDisplayYoinkingViewController _createDimmingBackdropViewWithFrame:]
+ -[SBSUIDisplayYoinkingViewController _dimmingTintAlphaForProgress:]
+ -[SBSUIDisplayYoinkingViewController _pixelAlignedValue:]
+ -[SBSUIDisplayYoinkingViewController _rebuildActionSlider]
+ -[SBSUIDisplayYoinkingViewController _rebuildDimmingBackdropView]
+ -[SBSUIDisplayYoinkingViewController _setFeedbackGeneratorActive:]
+ -[SBSUIDisplayYoinkingViewController _setTouchesActive:]
+ -[SBSUIDisplayYoinkingViewController _sliderConfigurationWithTrackHeight:trackWidth:titleFont:titleLeadingInset:]
+ -[SBSUIDisplayYoinkingViewController _sliderDidCompleteSlide]
+ -[SBSUIDisplayYoinkingViewController _sliderDidUpdateProgress:]
+ -[SBSUIDisplayYoinkingViewController _sliderSystemImageName]
+ -[SBSUIDisplayYoinkingViewController _sliderTitleFont]
+ -[SBSUIDisplayYoinkingViewController _sliderTitle]
+ -[SBSUIDisplayYoinkingViewController _sliderTrackHeight]
+ -[SBSUIDisplayYoinkingViewController _updatePastSwapThresholdForProgress:]
+ -[SBSUIDisplayYoinkingViewController _updatePastTouchBlockingThresholdForProgress:]
+ -[SBSUIDisplayYoinkingViewController dealloc]
+ -[SBSUIDisplayYoinkingViewController delegate]
+ -[SBSUIDisplayYoinkingViewController initWithSettings:delegate:]
+ -[SBSUIDisplayYoinkingViewController isInteracting]
+ -[SBSUIDisplayYoinkingViewController isPastSwapThreshold]
+ -[SBSUIDisplayYoinkingViewController isPastTouchBlockingThreshold]
+ -[SBSUIDisplayYoinkingViewController setDelegate:]
+ -[SBSUIDisplayYoinkingViewController setSettings:]
+ -[SBSUIDisplayYoinkingViewController settings]
+ -[SBSUIDisplayYoinkingViewController slidePhase]
+ -[SBSUIDisplayYoinkingViewController supportedInterfaceOrientations]
+ -[SBSUIDisplayYoinkingViewController viewDidLayoutSubviews]
+ -[SBSUIDisplayYoinkingViewController viewDidLoad]
+ -[SBSUIDuoDisplaySceneRequestBuilder _specification]
+ -[SBSUIDuoDisplaySceneSpecification uiSceneSessionRole]
+ -[SBSUIRemoteAlertScene setMovesAutomaticallyToPrimaryDisplay:]
+ -[SBSUIRemoteAlertSceneHostComponent movesAutomaticallyToPrimaryDisplay]
+ -[SBSUIRemoteAlertSceneHostComponent preferredStatusBarAxis]
+ -[SBSUIRemoteAlertSceneHostComponent setDefaultStatusBarHeightsForStatusBarProvider:]
+ -[SBSUISurfaceTypeClientComponent .cxx_destruct]
+ -[SBSUISurfaceTypeClientComponent _notifyObservers:surfaceTypeChange:]
+ -[SBSUISurfaceTypeClientComponent addSurfaceTypeObserver:]
+ -[SBSUISurfaceTypeClientComponent removeSurfaceTypeObserver:]
+ -[SBSUISurfaceTypeClientComponent sbsui_surfaceType]
+ -[SBSUISurfaceTypeClientComponent scene:didUpdateSettings:]
+ -[SBSUISurfaceTypeClientComponent scene:surfaceTypeDidUpdate:]
+ -[SBSimplePasscodeEntryFieldButton paddingOutsideRing]
+ -[SBSimplePasscodeEntryFieldButton setPaddingOutsideRing:]
+ -[SBUIAlphanumericPasscodeEntryField initWithDefaultSizeAndLightStyle:screen:]
+ -[SBUIBiometricResource _bioConvenienceSuppressionDidChange]
+ -[SBUIBiometricResource _credentialSetForMatchMode:]
+ -[SBUIBiometricResource _effectiveLockoutStateWithBaseState:]
+ -[SBUIBiometricResource _isUnlockAllowedForDeviceKind:]
+ -[SBUIBiometricResource _noteUpdatedFingerPresence:]
+ -[SBUIBiometricResource _notifyObserversOfEvent:forDeviceKind:]
+ -[SBUIBiometricResource _notifyObserversOfMesaOcclusionChange]
+ -[SBUIBiometricResource _operation:failedToStartForAssertion:withError:]
+ -[SBUIBiometricResource _prewarmBioConvenienceIfEligible]
+ -[SBUIBiometricResource _restartMatchOperationsForStrictTouchCoverageIfNeeded]
+ -[SBUIBiometricResource _restartMatchOperationsForStrictTouchCoverage]
+ -[SBUIBiometricResource _restartTouchIDOperationsForStrictTouchCoverageForAssertion:]
+ -[SBUIBiometricResource _shouldActivateMatchOperations]
+ -[SBUIBiometricResource _startMatchOperations:forAssertion:]
+ -[SBUIBiometricResource _transferBioConvenienceOperationsFromAssertion:toAssertion:]
+ -[SBUIBiometricResource _updateFingerPresenceIfNeededWithOperations:]
+ -[SBUIBiometricResource _updateHandlersForEvent:forDeviceKind:]
+ -[SBUIBiometricResource _updateLastBioUnlockDeviceKind]
+ -[SBUIBiometricResource acquireBioConvenienceSuppressionAssertionForReason:]
+ -[SBUIBiometricResource acquireMatchingAssertionWithMode:reason:replacingAssertion:]
+ -[SBUIBiometricResource acquireMesaOcclusionAssertionForReason:]
+ -[SBUIBiometricResource biometricKitInterface:fingerPresenceDidChange:]
+ -[SBUIBiometricResource biometricKitInterface:handleEvent:forDeviceKind:]
+ -[SBUIBiometricResource biometricLockoutStateForDeviceKind:]
+ -[SBUIBiometricResource hasAuthenticationCapabilityEnabledForDeviceKind:]
+ -[SBUIBiometricResource hasBioConvenienceSupport]
+ -[SBUIBiometricResource hasVisualBiometricSupport]
+ -[SBUIBiometricResource isBioConvenienceSuppressed]
+ -[SBUIBiometricResource isMesaOccluded]
+ -[SBUIBiometricResource lastBioUnlockDeviceKind]
+ -[SBUIBiometricResource lastBioUnlockPlaysAccessibilityAuthenticationHaptic]
+ -[SBUIBiometricResource noteScreenWillTurnOnFromSource:]
+ -[SBUIBiometricResource requiresFaceIDLatencyMitigation]
+ -[SBUILongNumericPasscodeEntryField initWithDefaultSizeAndLightStyle:screen:]
+ -[SBUINumericPasscodeEntryFieldBase initWithDefaultSizeAndLightStyle:screen:]
+ -[SBUIPasscodeBiometricAuthenticationView _isPoseidonPhoneAuthentication]
+ -[SBUIPasscodeBiometricAuthenticationView _updatePhoneScreenBasedConstraintConstants]
+ -[SBUIPasscodeBiometricAuthenticationView _updatePhoneScreenBasedConstraintsScreen:]
+ -[SBUIPasscodeBiometricAuthenticationView cancelButtonCenterXConstraint]
+ -[SBUIPasscodeBiometricAuthenticationView cancelButtonCenterYConstraint]
+ -[SBUIPasscodeBiometricAuthenticationView centeredContentHelperGuide]
+ -[SBUIPasscodeBiometricAuthenticationView emergencyButtonCenterXConstraint]
+ -[SBUIPasscodeBiometricAuthenticationView hasPoseidonSupport]
+ -[SBUIPasscodeBiometricAuthenticationView layoutDelegateDidUpdateValues:screen:]
+ -[SBUIPasscodeBiometricAuthenticationView setCancelButtonCenterXConstraint:]
+ -[SBUIPasscodeBiometricAuthenticationView setCancelButtonCenterYConstraint:]
+ -[SBUIPasscodeBiometricAuthenticationView setCenteredContentHelperGuide:]
+ -[SBUIPasscodeBiometricAuthenticationView setEmergencyButtonCenterXConstraint:]
+ -[SBUIPasscodeBiometricAuthenticationView setHasPoseidonSupport:]
+ -[SBUIPasscodeBiometricAuthenticationView setUsePasscodeButton:]
+ -[SBUIPasscodeBiometricAuthenticationView setUsePasscodeButtonVisible:]
+ -[SBUIPasscodeBiometricAuthenticationView updateConstraints]
+ -[SBUIPasscodeBiometricAuthenticationView usePasscodeButtonVisible]
+ -[SBUIPasscodeBiometricAuthenticationView usePasscodeButton]
+ -[SBUIPasscodeBiometricResource acquireBioConvenienceSuppressionAssertionForReason:]
+ -[SBUIPasscodeBiometricResource acquireMesaOcclusionAssertionForReason:]
+ -[SBUIPasscodeBiometricResource biometricLockoutStateForDeviceKind:]
+ -[SBUIPasscodeBiometricResource hasAuthenticationCapabilityEnabledForDeviceKind:]
+ -[SBUIPasscodeBiometricResource hasBioConvenienceSupport]
+ -[SBUIPasscodeBiometricResource hasVisualBiometricSupport]
+ -[SBUIPasscodeBiometricResource isBioConvenienceSuppressed]
+ -[SBUIPasscodeBiometricResource isMesaOccluded]
+ -[SBUIPasscodeBiometricResource lastBioUnlockDeviceKind]
+ -[SBUIPasscodeBiometricResource lastBioUnlockPlaysAccessibilityAuthenticationHaptic]
+ -[SBUIPasscodeEntryField initWithDefaultSizeAndLightStyle:screen:]
+ -[SBUIPasscodeLockNumberPad _distanceToTopOfFirstButtonForScreen:]
+ -[SBUIPasscodeLockNumberPad _effectiveDeviceClass]
+ -[SBUIPasscodeLockNumberPad _effectiveScreen]
+ -[SBUIPasscodeLockNumberPad _tightNumberPadHeight]
+ -[SBUIPasscodeLockNumberPad _updateAncillaryButtonOffsetForCurrentScreen]
+ -[SBUIPasscodeLockNumberPad _updateAncillaryButtonOffsetForScreen:isPortrait:]
+ -[SBUIPasscodeLockNumberPad _updateNumberPadLayout]
+ -[SBUIPasscodeLockNumberPad desiredFrame]
+ -[SBUIPasscodeLockNumberPad didMoveToWindow]
+ -[SBUIPasscodeLockNumberPad initWithDefaultSizeAndLightStyle:screen:]
+ -[SBUIPasscodeLockNumberPad layoutSubviews]
+ -[SBUIPasscodeLockNumberPad nonUniversalOffsetY]
+ -[SBUIPasscodeLockNumberPad setDesiredFrame:]
+ -[SBUIPasscodeLockNumberPad setNonUniversalOffsetY:]
+ -[SBUIPasscodeLockNumberPad updateConstraints]
+ -[SBUIPasscodeLockViewBase _beginPasscodeEntryUnlockSuppressionIfTouchIDLockedOut]
+ -[SBUIPasscodeLockViewBase _biometricAuthenticationLockoutState]
+ -[SBUIPasscodeLockViewBase _biometricHardwareDeviceKind]
+ -[SBUIPasscodeLockViewBase _effectiveDeviceClass]
+ -[SBUIPasscodeLockViewBase _endPasscodeEntryUnlockSuppression]
+ -[SBUIPasscodeLockViewBase _isPoseidonPhone]
+ -[SBUIPasscodeLockViewBase _isV68DeviceClass]
+ -[SBUIPasscodeLockViewBase _lastBioUnlockWasTouchID]
+ -[SBUIPasscodeLockViewBase _noteEntryFieldTextDidChange]
+ -[SBUIPasscodeLockViewBase _permittedBoundsForRegions:]
+ -[SBUIPasscodeLockViewBase _showPendingWatchUnlockFailureStatus]
+ -[SBUIPasscodeLockViewBase _updatePoseidonCoachingLabelVisibility]
+ -[SBUIPasscodeLockViewBase _updateValuesForLayoutDelegate]
+ -[SBUIPasscodeLockViewBase biometricResource:mesaOcclusionDidChange:]
+ -[SBUIPasscodeLockViewBase biometricResource:observeEvent:forDeviceKind:]
+ -[SBUIPasscodeLockViewBase passcodeBiometricAuthenticationViewNumberPadAncillaryButtonOffset:fromTopOfScreen:]
+ -[SBUIPasscodeLockViewBase setUnlockIntent:]
+ -[SBUIPasscodeLockViewBase unlockIntent]
+ -[SBUIPasscodeLockViewInstallTonightLongNumericKeypad initWithLightStyle:providesDimming:screen:]
+ -[SBUIPasscodeLockViewLongNumericKeypad .cxx_destruct]
+ -[SBUIPasscodeLockViewLongNumericKeypad _newEntryFieldForScreen:]
+ -[SBUIPasscodeLockViewLongNumericKeypad initWithLightStyle:providesDimming:screen:]
+ -[SBUIPasscodeLockViewSimpleFixedDigitKeypad _newEntryFieldForScreen:]
+ -[SBUIPasscodeLockViewSimpleFixedDigitKeypad initWithLightStyle:providesDimming:numberOfDigits:screen:]
+ -[SBUIPasscodeLockViewWithKeyboard _effectiveScreen]
+ -[SBUIPasscodeLockViewWithKeyboard didMoveToWindow]
+ -[SBUIPasscodeLockViewWithKeyboard initWithLightStyle:pinKeyboardToBottom:screen:]
+ -[SBUIPasscodeLockViewWithKeyboard initWithLightStyle:screen:]
+ -[SBUIPasscodeLockViewWithKeypad _defaultEntryFieldPositionForBounds:]
+ -[SBUIPasscodeLockViewWithKeypad _effectiveScreen]
+ -[SBUIPasscodeLockViewWithKeypad _newEntryFieldForScreen:]
+ -[SBUIPasscodeLockViewWithKeypad _permittedBoundsOffsetYForNumberPad:]
+ -[SBUIPasscodeLockViewWithKeypad didMoveToWindow]
+ -[SBUIPasscodeLockViewWithKeypad initWithLightStyle:providesDimming:screen:]
+ -[SBUIPasscodeLockViewWithKeypad passcodeLockNumberPadDidUpdateLayout:]
+ -[SBUIPhoneUnlockWithRemoteDeviceCoordinator biometricResource:observeEvent:forDeviceKind:]
+ -[SBUIPhoneUnlockWithWatchController _cancelUnlockAttempt]
+ -[SBUIPhoneUnlockWithWatchController _hardwareHasFaceRequirements]
+ -[SBUIPhoneUnlockWithWatchController _lockoutStatePermitsPhoneUnlockWithWatch]
+ -[SBUIPhoneUnlockWithWatchController acquireUnlockSuppressionAssertionForReason:]
+ -[SBUIPhoneUnlockWithWatchController isTouchIDPhoneWithoutHomeButton]
+ -[SBUIPhoneUnlockWithWatchController isUnlockSuppressed]
+ -[SBUIPoseidonContainerViewController _addSuppressionAssertion:]
+ -[SBUIPoseidonContainerViewController _applyEffectiveCoachingSuppressionLevel]
+ -[SBUIPoseidonContainerViewController _effectiveCoachingSuppressionLevel]
+ -[SBUIPoseidonContainerViewController _isHingeOpenOnCoverSurface]
+ -[SBUIPoseidonContainerViewController _removeSuppressionAssertion:]
+ -[SBUIPoseidonContainerViewController _surfaceType]
+ -[SBUIPoseidonContainerViewController _updateIconViewState]
+ -[SBUIPoseidonContainerViewController acquireCoachingSuppressionAssertionWithLevel:]
+ -[SBUIPoseidonContainerViewController devicePose]
+ -[SBUIPoseidonContainerViewController isCoachingLabelVisible]
+ -[SBUIPoseidonContainerViewController overrideSurfaceType]
+ -[SBUIPoseidonContainerViewController setCoachingLabelVisible:]
+ -[SBUIPoseidonContainerViewController setCoachingSuppressed:]
+ -[SBUIPoseidonContainerViewController setDevicePose:]
+ -[SBUIPoseidonContainerViewController setOverrideSurfaceType:]
+ -[SBUIPoseidonContainerViewController viewDidMoveToWindow:shouldAppearOrDisappear:]
+ -[SBUIPoseidonIconView _coachingLabelTargetAlpha]
+ -[SBUIPoseidonIconView _currentOrientation]
+ -[SBUIPoseidonIconView _deviceClass]
+ -[SBUIPoseidonIconView _hasIntersectingUI]
+ -[SBUIPoseidonIconView _intersectionOffset]
+ -[SBUIPoseidonIconView columnFrame]
+ -[SBUIPoseidonIconView isCoachingLabelVisible]
+ -[SBUIPoseidonIconView setCoachingLabelVisible:]
+ -[SBUIPoseidonIconView setColumnFrame:]
+ -[SBUIProudLockContainerViewController _shouldShowCoachingForBiometricMatchFailure]
+ -[SBUISActivityMetrics _ambientWidgetScaleFactor]
+ -[SBUISActivityMetrics _innerSurfaceWidgetCardItemMetricsWithAvailableWidth:screen:]
+ -[SBUISActivityMetrics _isCoverSurface]
+ -[SBUISActivityMetrics _isInnerSurface]
+ -[SBUISActivityMetrics _orientationSensitiveItemMetrics:scaleFactor:screen:]
+ -[SBUISActivityMetrics _supportsInnerSurfaceGutter]
+ -[SBUISActivityMetrics ambientDefaultMetricsForContentType:]
+ -[SBUISActivityMetrics initWithWindowScene:allowsPortraitInAmbient:surfaceType:avoidingFold:activeLayoutDirection:]
+ -[SBUISActivityMetrics isAvoidingFold]
+ -[SBUISActivityMetrics surfaceType]
+ -[SBUISimpleFixedDigitPasscodeEntryField _characterIndicatorContainerFrameForScreen:numberOfDigits:]
+ -[SBUISimpleFixedDigitPasscodeEntryField _effectiveScreen]
+ -[SBUISimpleFixedDigitPasscodeEntryField didMoveToWindow]
+ -[SBUISimpleFixedDigitPasscodeEntryField initWithDefaultSizeAndLightStyle:numberOfDigits:screen:]
+ -[SBUISimpleFixedDigitPasscodeEntryField layoutSubviews]
+ -[SBUISystemApertureLayoutMetrics _deviceWidth]
+ -[SBUISystemApertureLayoutMetrics _realDeviceMainScreenScale]
+ -[SBUISystemApertureLayoutMetrics _realDeviceNativeBoundsInPixels]
+ -[SBUISystemApertureLayoutMetrics _realDeviceNativeScreenSizeInPoints]
+ -[SBUISystemApertureLayoutMetrics _sizeIsCoverDisplay:]
+ -[UIWindowScene(SBSUICloseToLockClient) sbsui_closeToLockClient]
+ -[UIWindowScene(SBSUISurfaceTypeClient) sbsui_surfaceTypeClient]
+ -[_SBUIBiometricKitInterface _createMatchOperationsForDevices:withMode:credentialSet:error:]
+ -[_SBUIBiometricKitInterface _deviceForKind:]
+ -[_SBUIBiometricKitInterface _deviceKindForOperation:]
+ -[_SBUIBiometricKitInterface _hardwareDeviceKind]
+ -[_SBUIBiometricKitInterface _isAccessDeferredForDevice:]
+ -[_SBUIBiometricKitInterface _matchModeForDevice:withMatchMode:]
+ -[_SBUIBiometricKitInterface _queryRequiresFaceIDLatencyMitigation]
+ -[_SBUIBiometricKitInterface _refreshEnrolledIdentitiesCount]
+ -[_SBUIBiometricKitInterface _sendDelegateEvent:forOperation:]
+ -[_SBUIBiometricKitInterface _setFingerDetected:]
+ -[_SBUIBiometricKitInterface _shouldCreateMatchOperationForDevice:withMatchMode:]
+ -[_SBUIBiometricKitInterface bioConvenienceMatchModeForMatchMode:]
+ -[_SBUIBiometricKitInterface createMatchOperationsWithMode:credentialSet:error:]
+ -[_SBUIBiometricKitInterface createMatchOperationsWithMode:credentialSet:excludingDeviceKind:error:]
+ -[_SBUIBiometricKitInterface createMatchOperationsWithMode:credentialSet:forDeviceKind:error:]
+ -[_SBUIBiometricKitInterface hasEnrolledIdentitiesForDeviceKind:]
+ -[_SBUIBiometricKitInterface isBioConvenienceCapable]
+ -[_SBUIBiometricKitInterface isBioConvenienceMatchingSuppressed]
+ -[_SBUIBiometricKitInterface isBioConvenienceOperation:]
+ -[_SBUIBiometricKitInterface isTouchIDMatchingSuppressed]
+ -[_SBUIBiometricKitInterface isTouchIDOperation:]
+ -[_SBUIBiometricKitInterface lastTouchDidFailToMatch]
+ -[_SBUIBiometricKitInterface lockoutStateForDeviceKind:]
+ -[_SBUIBiometricKitInterface prewarmBioConvenience]
+ -[_SBUIBiometricKitInterface requiresFaceIDLatencyMitigation]
+ -[_SBUIBiometricKitInterface setBioConvenienceMatchingSuppressed:]
+ -[_SBUIBiometricKitInterface setLastTouchDidFailToMatch:]
+ -[_SBUIBiometricKitInterface setTouchIDMatchingSuppressed:]
+ -[_SBUIBiometricKitInterface updateFingerPresenceWithOperations:completion:]
+ -[_SBUIPoseidonCoachingSuppressionAssertion .cxx_destruct]
+ -[_SBUIPoseidonCoachingSuppressionAssertion dealloc]
+ -[_SBUIPoseidonCoachingSuppressionAssertion initWithLevel:invalidationBlock:]
+ -[_SBUIPoseidonCoachingSuppressionAssertion invalidate]
+ -[_SBUIPoseidonCoachingSuppressionAssertion level]
+ GCC_except_table150
+ GCC_except_table17
+ GCC_except_table30
+ GCC_except_table35
+ GCC_except_table37
+ GCC_except_table40
+ GCC_except_table42
+ GCC_except_table44
+ GCC_except_table75
+ GCC_except_table79
+ _MCFeatureFingerprintUnlockAllowed
+ _NSStringForSurfaceType
+ _NSStringFromSBUIBiometricDeviceKind
+ _OBJC_CLASS_$_BSAuditToken
+ _OBJC_CLASS_$_SBSUICloseToLockClientComponent
+ _OBJC_CLASS_$_SBSUICloseToLockSceneExtension
+ _OBJC_CLASS_$_SBSUIDisplayYoinkingSceneComponent
+ _OBJC_CLASS_$_SBSUIDisplayYoinkingSceneExtension
+ _OBJC_CLASS_$_SBSUIDisplayYoinkingSceneHostComponent
+ _OBJC_CLASS_$_SBSUIDisplayYoinkingSceneSpecification
+ _OBJC_CLASS_$_SBSUIDisplayYoinkingViewController
+ _OBJC_CLASS_$_SBSUIDuoDisplaySceneRequestBuilder
+ _OBJC_CLASS_$_SBSUIDuoDisplaySceneSpecification
+ _OBJC_CLASS_$_SBSUISurfaceTypeClientComponent
+ _OBJC_CLASS_$_SBSUISurfaceTypeSceneExtension
+ _OBJC_CLASS_$_SBUIDisplayActivationTrackingSceneExtension
+ _OBJC_CLASS_$_TPGlassActionSliderDisplayHandoffConfiguration
+ _OBJC_CLASS_$_UIViewReservedRegionKind
+ _OBJC_CLASS_$__SBSUIDisplayYoinkingWindow
+ _OBJC_CLASS_$__SBUIPoseidonCoachingSuppressionAssertion
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingSceneComponent._fbsScene
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingSceneComponent._viewController
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingSceneComponent._window
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingSceneComponent._windowScene
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingSceneHostComponent._delegate
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingSceneHostComponent._interacting
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingSceneHostComponent._pastSwapThreshold
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingSceneHostComponent._pastTouchBlockingThreshold
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingSceneHostComponent._phase
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._actionSlider
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._backdropView
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._cancelPending
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._delegate
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._dimmingTintView
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._displayYoinkFeedbackGenerator
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._feedbackGeneratorActive
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._pastSwapThreshold
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._pastTouchBlockingThreshold
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._settings
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._slidePhase
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._sliderHasStartedSliding
+ _OBJC_IVAR_$_SBSUIDisplayYoinkingViewController._touchesActive
+ _OBJC_IVAR_$_SBSUISurfaceTypeClientComponent._observers
+ _OBJC_IVAR_$_SBSUISurfaceTypeClientComponent._pendingObservers
+ _OBJC_IVAR_$_SBUIBiometricResource._bioConvenienceSuppressionAssertions
+ _OBJC_IVAR_$_SBUIBiometricResource._hasBioConvenienceCapability
+ _OBJC_IVAR_$_SBUIBiometricResource._hasFingerPresenceSinceScreenOff
+ _OBJC_IVAR_$_SBUIBiometricResource._lastBioUnlockDeviceKind
+ _OBJC_IVAR_$_SBUIBiometricResource._lastWakeSource
+ _OBJC_IVAR_$_SBUIBiometricResource._mesaOcclusionAssertions
+ _OBJC_IVAR_$_SBUIBiometricResource._needsFingerPresenceUpdate
+ _OBJC_IVAR_$_SBUIBiometricResource._needsStrictTouchCoverageAppliedOnFingerOff
+ _OBJC_IVAR_$_SBUIPasscodeBiometricAuthenticationView._cancelButtonCenterXConstraint
+ _OBJC_IVAR_$_SBUIPasscodeBiometricAuthenticationView._cancelButtonCenterYConstraint
+ _OBJC_IVAR_$_SBUIPasscodeBiometricAuthenticationView._centeredContentHelperGuide
+ _OBJC_IVAR_$_SBUIPasscodeBiometricAuthenticationView._emergencyButtonCenterXConstraint
+ _OBJC_IVAR_$_SBUIPasscodeBiometricAuthenticationView._hasPoseidonSupport
+ _OBJC_IVAR_$_SBUIPasscodeBiometricAuthenticationView._lastConstraintUpdateSize
+ _OBJC_IVAR_$_SBUIPasscodeBiometricAuthenticationView._usePasscodeButton
+ _OBJC_IVAR_$_SBUIPasscodeBiometricAuthenticationView._usePasscodeButtonVisible
+ _OBJC_IVAR_$_SBUIPasscodeLockNumberPad._cancelButtonConstraintCenterY
+ _OBJC_IVAR_$_SBUIPasscodeLockNumberPad._desiredFrame
+ _OBJC_IVAR_$_SBUIPasscodeLockNumberPad._nonUniversalOffsetY
+ _OBJC_IVAR_$_SBUIPasscodeLockNumberPad._screen
+ _OBJC_IVAR_$_SBUIPasscodeLockNumberPad._sizeAtLastLayout
+ _OBJC_IVAR_$_SBUIPasscodeLockViewBase._bioConvenienceSuppressionAssertion
+ _OBJC_IVAR_$_SBUIPasscodeLockViewBase._unlockIntent
+ _OBJC_IVAR_$_SBUIPasscodeLockViewBase._watchUnlockSuppressionAssertion
+ _OBJC_IVAR_$_SBUIPasscodeLockViewLongNumericKeypad._screen
+ _OBJC_IVAR_$_SBUIPasscodeLockViewWithKeyboard._screen
+ _OBJC_IVAR_$_SBUIPasscodeLockViewWithKeypad._permittedBounds
+ _OBJC_IVAR_$_SBUIPasscodeLockViewWithKeypad._screen
+ _OBJC_IVAR_$_SBUIPhoneUnlockWithWatchController._unlockSuppressionAssertions
+ _OBJC_IVAR_$_SBUIPoseidonContainerViewController._coachingSuppressionAssertions
+ _OBJC_IVAR_$_SBUIPoseidonContainerViewController._devicePose
+ _OBJC_IVAR_$_SBUIPoseidonContainerViewController._isHingeFullyClosed
+ _OBJC_IVAR_$_SBUIPoseidonContainerViewController._overrideSurfaceType
+ _OBJC_IVAR_$_SBUIPoseidonContainerViewController._wantsCoaching
+ _OBJC_IVAR_$_SBUIPoseidonIconView._coachingLabelVisible
+ _OBJC_IVAR_$_SBUIPoseidonIconView._columnFrame
+ _OBJC_IVAR_$_SBUISActivityMetrics._avoidingFold
+ _OBJC_IVAR_$_SBUISActivityMetrics._surfaceType
+ _OBJC_IVAR_$_SBUISimpleFixedDigitPasscodeEntryField._mostRecentLayoutDiameter
+ _OBJC_IVAR_$_SBUISimpleFixedDigitPasscodeEntryField._mostRecentLayoutScreen
+ _OBJC_IVAR_$_SBUISimpleFixedDigitPasscodeEntryField._screen
+ _OBJC_IVAR_$__SBUIBiometricKitInterface._bioConvenienceDevice
+ _OBJC_IVAR_$__SBUIBiometricKitInterface._bioConvenienceMatchingSuppressed
+ _OBJC_IVAR_$__SBUIBiometricKitInterface._bioConveniencePrewarmQueue
+ _OBJC_IVAR_$__SBUIBiometricKitInterface._enrolledIdentitiesCountByDevice
+ _OBJC_IVAR_$__SBUIBiometricKitInterface._isBioConveniencePrewarming
+ _OBJC_IVAR_$__SBUIBiometricKitInterface._isDeferringBioConvenienceDeviceAccess
+ _OBJC_IVAR_$__SBUIBiometricKitInterface._lastTouchDidFailToMatch
+ _OBJC_IVAR_$__SBUIBiometricKitInterface._requiresFaceIDLatencyMitigation
+ _OBJC_IVAR_$__SBUIBiometricKitInterface._touchIDMatchingSuppressed
+ _OBJC_IVAR_$__SBUIPoseidonCoachingSuppressionAssertion._invalidationBlock
+ _OBJC_IVAR_$__SBUIPoseidonCoachingSuppressionAssertion._level
+ _OBJC_METACLASS_$_SBSUICloseToLockClientComponent
+ _OBJC_METACLASS_$_SBSUICloseToLockSceneExtension
+ _OBJC_METACLASS_$_SBSUIDisplayYoinkingSceneComponent
+ _OBJC_METACLASS_$_SBSUIDisplayYoinkingSceneExtension
+ _OBJC_METACLASS_$_SBSUIDisplayYoinkingSceneHostComponent
+ _OBJC_METACLASS_$_SBSUIDisplayYoinkingSceneSpecification
+ _OBJC_METACLASS_$_SBSUIDisplayYoinkingViewController
+ _OBJC_METACLASS_$_SBSUIDuoDisplaySceneRequestBuilder
+ _OBJC_METACLASS_$_SBSUIDuoDisplaySceneSpecification
+ _OBJC_METACLASS_$_SBSUISurfaceTypeClientComponent
+ _OBJC_METACLASS_$_SBSUISurfaceTypeSceneExtension
+ _OBJC_METACLASS_$_SBUIDisplayActivationTrackingSceneExtension
+ _OBJC_METACLASS_$__SBSUIDisplayYoinkingWindow
+ _OBJC_METACLASS_$__SBUIPoseidonCoachingSuppressionAssertion
+ _SBFPermittedBoundsAvoidingRegionRects
+ _SBLogDisplayContentMode
+ _SBRectCornerRadiiByReplacingIntersectedCorners
+ _SBRectCornerRadiiConvertCornerRadiiFromOrientationToOrientation
+ _SBRectCornerRadiiIsSymmetrical
+ _SBSCurrentCoverDisplaySize
+ _SBSUISurfaceTypeFromSSKSurfaceType
+ _SBSUISurfaceTypeIsValid
+ _SBSUIWindowSceneSessionRoleDisplayYoinking
+ _SBSUIWindowSceneSessionRoleDuoDisplay
+ _SBTransformedRectCornerRadiiWithScale
+ _SBUIBiometricEventSuppressesFailureFeedback
+ _SBUIBiometricLockoutStateFromBKLockoutState
+ _UIFontWeightBold
+ __OBJC_$_CLASS_METHODS_SBSUICloseToLockSceneExtension
+ __OBJC_$_CLASS_METHODS_SBSUIDisplayYoinkingSceneExtension
+ __OBJC_$_CLASS_METHODS_SBSUISurfaceTypeSceneExtension
+ __OBJC_$_CLASS_METHODS_SBUIDisplayActivationTrackingSceneExtension
+ __OBJC_$_CLASS_METHODS__SBSUIDisplayYoinkingWindow
+ __OBJC_$_INSTANCE_METHODS_FBSScene(Resizability|SBSUISurfaceTypeClient|SBSUICameraOverlaySceneClientMonitor|SBSUICloseToLockClient|SBSUIRemoteAlertSceneClientComponent|SBUIContinuitySessionParticipantClientComponent|SBContinuitySessionSceneParticipant)
+ __OBJC_$_INSTANCE_METHODS_SBSUICloseToLockClientComponent
+ __OBJC_$_INSTANCE_METHODS_SBSUIDisplayYoinkingSceneComponent
+ __OBJC_$_INSTANCE_METHODS_SBSUIDisplayYoinkingSceneHostComponent
+ __OBJC_$_INSTANCE_METHODS_SBSUIDisplayYoinkingSceneSpecification
+ __OBJC_$_INSTANCE_METHODS_SBSUIDisplayYoinkingViewController
+ __OBJC_$_INSTANCE_METHODS_SBSUIDuoDisplaySceneRequestBuilder
+ __OBJC_$_INSTANCE_METHODS_SBSUIDuoDisplaySceneSpecification
+ __OBJC_$_INSTANCE_METHODS_SBSUISurfaceTypeClientComponent
+ __OBJC_$_INSTANCE_METHODS_UIWindowScene(SBSUIScreenSharingOverlaySceneSpecification|RetailDemoSupport|Resizability|SBSUISurfaceTypeClient|SBSUIHearingTestModeAdditions|SBSUICloseToLockClient|SBUISystemAperture)
+ __OBJC_$_INSTANCE_METHODS__SBUIPoseidonCoachingSuppressionAssertion
+ __OBJC_$_INSTANCE_VARIABLES_SBSUIDisplayYoinkingSceneComponent
+ __OBJC_$_INSTANCE_VARIABLES_SBSUIDisplayYoinkingSceneHostComponent
+ __OBJC_$_INSTANCE_VARIABLES_SBSUIDisplayYoinkingViewController
+ __OBJC_$_INSTANCE_VARIABLES_SBSUISurfaceTypeClientComponent
+ __OBJC_$_INSTANCE_VARIABLES_SBUIPasscodeLockViewLongNumericKeypad
+ __OBJC_$_INSTANCE_VARIABLES__SBUIPoseidonCoachingSuppressionAssertion
+ __OBJC_$_PROP_LIST_SBSUICloseToLockClientComponent
+ __OBJC_$_PROP_LIST_SBSUICloseToLockClientSettings
+ __OBJC_$_PROP_LIST_SBSUIDisplayYoinkingSceneClientSettings
+ __OBJC_$_PROP_LIST_SBSUIDisplayYoinkingSceneComponent
+ __OBJC_$_PROP_LIST_SBSUIDisplayYoinkingSceneHostComponent
+ __OBJC_$_PROP_LIST_SBSUIDisplayYoinkingSceneSettings
+ __OBJC_$_PROP_LIST_SBSUIDisplayYoinkingViewController
+ __OBJC_$_PROP_LIST_SBSUISurfaceTypeClient
+ __OBJC_$_PROP_LIST_SBSUISurfaceTypeClientComponent
+ __OBJC_$_PROP_LIST__SBUIPoseidonCoachingSuppressionAssertion
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SBSUICloseToLockClient
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SBSUICloseToLockClientSettings
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SBSUIDisplayYoinkingSceneClientSettings
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SBSUIDisplayYoinkingSceneSettings
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SBSUIDisplayYoinkingViewControllerDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SBSUISurfaceTypeClient
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SSKDisplayTraitsObserver
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SBSUICloseToLockClient
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SBSUICloseToLockClientSettings
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SBSUIDisplayYoinkingSceneClientSettings
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SBSUIDisplayYoinkingSceneSettings
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SBSUIDisplayYoinkingViewControllerDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SBSUISurfaceTypeClient
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SSKDisplayTraitsObserver
+ __OBJC_$_PROTOCOL_REFS_SBSUICloseToLockClient
+ __OBJC_$_PROTOCOL_REFS_SBSUICloseToLockClientSettings
+ __OBJC_$_PROTOCOL_REFS_SBSUIDisplayYoinkingSceneClientSettings
+ __OBJC_$_PROTOCOL_REFS_SBSUIDisplayYoinkingSceneSettings
+ __OBJC_$_PROTOCOL_REFS_SBSUIDisplayYoinkingViewControllerDelegate
+ __OBJC_$_PROTOCOL_REFS_SBSUISurfaceTypeClient
+ __OBJC_$_PROTOCOL_REFS_SSKDisplayTraitsObserver
+ __OBJC_CLASS_PROTOCOLS_$_SBSUICloseToLockClientComponent
+ __OBJC_CLASS_PROTOCOLS_$_SBSUIDisplayYoinkingSceneComponent
+ __OBJC_CLASS_PROTOCOLS_$_SBSUISurfaceTypeClientComponent
+ __OBJC_CLASS_PROTOCOLS_$__SBUIPoseidonCoachingSuppressionAssertion
+ __OBJC_CLASS_RO_$_SBSUICloseToLockClientComponent
+ __OBJC_CLASS_RO_$_SBSUICloseToLockSceneExtension
+ __OBJC_CLASS_RO_$_SBSUIDisplayYoinkingSceneComponent
+ __OBJC_CLASS_RO_$_SBSUIDisplayYoinkingSceneExtension
+ __OBJC_CLASS_RO_$_SBSUIDisplayYoinkingSceneHostComponent
+ __OBJC_CLASS_RO_$_SBSUIDisplayYoinkingSceneSpecification
+ __OBJC_CLASS_RO_$_SBSUIDisplayYoinkingViewController
+ __OBJC_CLASS_RO_$_SBSUIDuoDisplaySceneRequestBuilder
+ __OBJC_CLASS_RO_$_SBSUIDuoDisplaySceneSpecification
+ __OBJC_CLASS_RO_$_SBSUISurfaceTypeClientComponent
+ __OBJC_CLASS_RO_$_SBSUISurfaceTypeSceneExtension
+ __OBJC_CLASS_RO_$_SBUIDisplayActivationTrackingSceneExtension
+ __OBJC_CLASS_RO_$__SBSUIDisplayYoinkingWindow
+ __OBJC_CLASS_RO_$__SBUIPoseidonCoachingSuppressionAssertion
+ __OBJC_LABEL_PROTOCOL_$_SBSUICloseToLockClient
+ __OBJC_LABEL_PROTOCOL_$_SBSUICloseToLockClientSettings
+ __OBJC_LABEL_PROTOCOL_$_SBSUIDisplayYoinkingSceneClientSettings
+ __OBJC_LABEL_PROTOCOL_$_SBSUIDisplayYoinkingSceneSettings
+ __OBJC_LABEL_PROTOCOL_$_SBSUIDisplayYoinkingViewControllerDelegate
+ __OBJC_LABEL_PROTOCOL_$_SBSUISurfaceTypeClient
+ __OBJC_LABEL_PROTOCOL_$_SSKDisplayTraitsObserver
+ __OBJC_METACLASS_RO_$_SBSUICloseToLockClientComponent
+ __OBJC_METACLASS_RO_$_SBSUICloseToLockSceneExtension
+ __OBJC_METACLASS_RO_$_SBSUIDisplayYoinkingSceneComponent
+ __OBJC_METACLASS_RO_$_SBSUIDisplayYoinkingSceneExtension
+ __OBJC_METACLASS_RO_$_SBSUIDisplayYoinkingSceneHostComponent
+ __OBJC_METACLASS_RO_$_SBSUIDisplayYoinkingSceneSpecification
+ __OBJC_METACLASS_RO_$_SBSUIDisplayYoinkingViewController
+ __OBJC_METACLASS_RO_$_SBSUIDuoDisplaySceneRequestBuilder
+ __OBJC_METACLASS_RO_$_SBSUIDuoDisplaySceneSpecification
+ __OBJC_METACLASS_RO_$_SBSUISurfaceTypeClientComponent
+ __OBJC_METACLASS_RO_$_SBSUISurfaceTypeSceneExtension
+ __OBJC_METACLASS_RO_$_SBUIDisplayActivationTrackingSceneExtension
+ __OBJC_METACLASS_RO_$__SBSUIDisplayYoinkingWindow
+ __OBJC_METACLASS_RO_$__SBUIPoseidonCoachingSuppressionAssertion
+ __OBJC_PROTOCOL_$_SBSUICloseToLockClient
+ __OBJC_PROTOCOL_$_SBSUICloseToLockClientSettings
+ __OBJC_PROTOCOL_$_SBSUIDisplayYoinkingSceneClientSettings
+ __OBJC_PROTOCOL_$_SBSUIDisplayYoinkingSceneSettings
+ __OBJC_PROTOCOL_$_SBSUIDisplayYoinkingViewControllerDelegate
+ __OBJC_PROTOCOL_$_SBSUISurfaceTypeClient
+ __OBJC_PROTOCOL_$_SSKDisplayTraitsObserver
+ __OBJC_PROTOCOL_REFERENCE_$_SBSUICloseToLockClientSettings
+ __OBJC_PROTOCOL_REFERENCE_$_SBSUIDisplayYoinkingSceneClientSettings
+ __OBJC_PROTOCOL_REFERENCE_$_SBSUIDisplayYoinkingSceneSettings
+ ___34-[_SBUIBiometricKitInterface init]_block_invoke_2
+ ___34-[_SBUIBiometricKitInterface init]_block_invoke_3
+ ___44-[SBUIPasscodeLockNumberPad didMoveToWindow]_block_invoke
+ ___48-[SBUIPoseidonIconView setCoachingLabelVisible:]_block_invoke
+ ___49-[SBUIPasscodeLockViewWithKeypad didMoveToWindow]_block_invoke
+ ___51-[_SBUIBiometricKitInterface prewarmBioConvenience]_block_invoke
+ ___55-[SBSUIDuoDisplaySceneSpecification uiSceneSessionRole]_block_invoke
+ ___55-[SBUIPasscodeLockViewBase _permittedBoundsForRegions:]_block_invoke
+ ___56-[SBUISimpleFixedDigitPasscodeEntryField layoutSubviews]_block_invoke
+ ___57-[SBSUIDisplayYoinkingViewController _createActionSlider]_block_invoke
+ ___57-[SBSUIDisplayYoinkingViewController _createActionSlider]_block_invoke_2
+ ___57-[SBSUIDisplayYoinkingViewController _createActionSlider]_block_invoke_3
+ ___58-[SBSUICloseToLockClientComponent setCloseToLockDisabled:]_block_invoke
+ ___60-[SBUIBiometricResource _startMatchOperations:forAssertion:]_block_invoke
+ ___60-[SBUIBiometricResource _startMatchOperations:forAssertion:]_block_invoke_2
+ ___62-[SBSUIDisplayYoinkingSceneComponent scene:didUpdateSettings:]_block_invoke
+ ___63-[SBSUIRemoteAlertScene setMovesAutomaticallyToPrimaryDisplay:]_block_invoke
+ ___63-[SBUIBiometricResource _updateHandlersForEvent:forDeviceKind:]_block_invoke
+ ___64-[SBUIBiometricResource acquireMesaOcclusionAssertionForReason:]_block_invoke
+ ___69-[SBUIBiometricResource _updateFingerPresenceIfNeededWithOperations:]_block_invoke
+ ___71+[SBUIPasscodeLockNumberPad _buttonForCharacter:withLightStyle:screen:]_block_invoke
+ ___71-[SBUIPasscodeBiometricAuthenticationView setUsePasscodeButtonVisible:]_block_invoke
+ ___72-[SBSUIDisplayYoinkingSceneComponent _reportSlideStateOfViewController:]_block_invoke
+ ___73-[SBUIPasscodeLockViewBase biometricResource:observeEvent:forDeviceKind:]_block_invoke
+ ___76-[SBUIBiometricResource acquireBioConvenienceSuppressionAssertionForReason:]_block_invoke
+ ___76-[_SBUIBiometricKitInterface updateFingerPresenceWithOperations:completion:]_block_invoke
+ ___76-[_SBUIBiometricKitInterface updateFingerPresenceWithOperations:completion:]_block_invoke_2
+ ___81-[SBUIPhoneUnlockWithWatchController acquireUnlockSuppressionAssertionForReason:]_block_invoke
+ ___84-[SBUIBiometricResource acquireMatchingAssertionWithMode:reason:replacingAssertion:]_block_invoke
+ ___84-[SBUIPoseidonContainerViewController acquireCoachingSuppressionAssertionWithLevel:]_block_invoke
+ ___85-[SBSUIRemoteAlertSceneHostComponent setDefaultStatusBarHeightsForStatusBarProvider:]_block_invoke
+ ___85-[SBSUIRemoteAlertSceneHostComponent setDefaultStatusBarHeightsForStatusBarProvider:]_block_invoke_2
+ ___91-[SBUIPhoneUnlockWithRemoteDeviceCoordinator biometricResource:observeEvent:forDeviceKind:]_block_invoke
+ ___block_descriptor_32_e21_B16?0"BKOperation"8l
+ ___block_descriptor_32_e39_"NSValue"16?0"UIViewReservedRegion"8l
+ ___block_descriptor_40_e8_32w_e51_v16?0"_SBUIPoseidonCoachingSuppressionAssertion"8lw32l8
+ ___block_descriptor_43_e69_v24?0"FBSMutableSceneClientSettings"8"FBSSceneTransitionContext"16l
+ ___block_descriptor_48_e8_32s40w_e5_v8?0ls32l8w40l8
+ ___block_descriptor_50_e8_32s_e8_v12?0B8ls32l8
+ ___block_descriptor_56_e8_32r_e5_v8?0lr32l8u40l8
+ ___block_descriptor_56_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48s_e20_v20?0B8"NSError"12ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_64_e8_32s40s48s56s_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_88_e8_32s40r48r_e49_v32?0"SBSimplePasscodeEntryFieldButton"8Q16^B24ls32l8r40l8r48l8
+ __sbPasscodeButtonSizingScreen
+ _kCTFontUIFontDesignCompactRounded
+ _memcpy
+ _scene:didUpdateSettings:.onceToken
+ _scene:didUpdateSettings:.sliderSettingsSelectorNames
- +[SBLightPasscodeNumberPadButton _numberPadButtonOuterCircleDiameter]
- +[SBPasscodeNumberPadButton _isPortrait]
- +[SBPasscodeNumberPadButton _numberPadButtonOuterCircleDiameter]
- +[SBSUIRemoteAlertClientSettingsExtension valueForUndefinedSetting:]
- +[SBUIPasscodeLockNumberPad _buttonForCharacter:withLightStyle:]
- +[SBUIPasscodeLockNumberPad _inputButtonCircleSize]
- +[SBUIPasscodeLockNumberPad _inputButtonCircleSpacing]
- +[SBUIPasscodeLockViewFactory _passcodeLockViewForStyle:withLightStyle:dimmed:]
- +[SBUIPhoneRLSceneSpecification isSupported]
- -[SBSUIRemoteAlertSceneHostComponent setDefaultStatusBarHeightsForWindowScene:]
- -[SBUIAlphanumericPasscodeEntryField initWithDefaultSizeAndLightStyle:]
- -[SBUIBiometricResource _notifyObserversOfEvent:]
- -[SBUIBiometricResource _updateHandlersForEvent:]
- -[SBUIBiometricResource biometricKitInterface:handleEvent:]
- -[SBUIBiometricResource noteScreenWillTurnOn]
- -[SBUIBiometricResource setLastBacklightChangeSource:]
- -[SBUILongNumericPasscodeEntryField initWithDefaultSizeAndLightStyle:]
- -[SBUINumericPasscodeEntryFieldBase initWithDefaultSizeAndLightStyle:]
- -[SBUIPasscodeBiometricAuthenticationView faceIDLabelAndReasonHelperGuide]
- -[SBUIPasscodeBiometricAuthenticationView faceIDUsePasscodeButtonVisible]
- -[SBUIPasscodeBiometricAuthenticationView faceIDUsePasscodeButton]
- -[SBUIPasscodeBiometricAuthenticationView setFaceIDLabelAndReasonHelperGuide:]
- -[SBUIPasscodeBiometricAuthenticationView setFaceIDUsePasscodeButton:]
- -[SBUIPasscodeBiometricAuthenticationView setFaceIDUsePasscodeButtonVisible:]
- -[SBUIPasscodeLockNumberPad _distanceToTopOfFirstButton]
- -[SBUIPasscodeLockViewBase biometricResource:observeEvent:]
- -[SBUIPasscodeLockViewBase passcodeBiometricAuthenticationViewNumberPadAncillaryButtonOffsetFromTopOfScreen:]
- -[SBUIPasscodeLockViewLongNumericKeypad _newEntryField]
- -[SBUIPasscodeLockViewSimpleFixedDigitKeypad _newEntryField]
- -[SBUIPasscodeLockViewWithKeypad _defaultEntryFieldPosition]
- -[SBUIPasscodeLockViewWithKeypad _newEntryField]
- -[SBUIPhoneRLSceneSpecification allowsHostedSoftwareKeyboard]
- -[SBUIPhoneRLSceneSpecification defaultExtensions]
- -[SBUIPhoneRLSceneSpecification uiSceneMinimumClass]
- -[SBUIPhoneRLSceneSpecification uiSceneSessionRole]
- -[SBUIPhoneUnlockWithRemoteDeviceCoordinator biometricResource:observeEvent:]
- -[SBUIPoseidonContainerViewController viewDidLoad]
- -[SBUISActivityMetrics ambientDefaultMetrics]
- -[SBUISActivityMetrics initWithWindowScene:allowsPortraitInAmbient:activeLayoutDirection:]
- -[SBUISystemApertureLayoutMetrics sensorVariant]
- -[SBUISystemApertureLayoutMetrics setSensorVariant:]
- -[_SBUIBiometricKitInterface createMatchOperationsWithMode:andCredentialSet:error:]
- GCC_except_table138
- GCC_except_table16
- GCC_except_table21
- GCC_except_table29
- _OBJC_CLASS_$_SBUIPhoneRLSceneSpecification
- _OBJC_IVAR_$_SBUIBiometricResource._lastBacklightChangeSource
- _OBJC_IVAR_$_SBUIPasscodeBiometricAuthenticationView._faceIDLabelAndReasonHelperGuide
- _OBJC_IVAR_$_SBUIPasscodeBiometricAuthenticationView._faceIDUsePasscodeButton
- _OBJC_IVAR_$_SBUIPasscodeBiometricAuthenticationView._faceIDUsePasscodeButtonVisible
- _OBJC_IVAR_$_SBUISystemApertureLayoutMetrics._sensorVariant
- _OBJC_IVAR_$__SBUIBiometricKitInterface._enrolledIdentitiesCount
- _OBJC_IVAR_$__SBUIBiometricKitInterface._lastBacklightChangeSource
- _OBJC_METACLASS_$_SBUIPhoneRLSceneSpecification
- _SBUISceneLevelPhoneRL
- _SBUIWindowSceneSessionRolePhoneRL
- __OBJC_$_CLASS_METHODS_SBUIPhoneRLSceneSpecification
- __OBJC_$_INSTANCE_METHODS_FBSScene(Resizability|SBSUICameraOverlaySceneClientMonitor|SBSUIRemoteAlertSceneClientComponent|SBUIContinuitySessionParticipantClientComponent|SBContinuitySessionSceneParticipant)
- __OBJC_$_INSTANCE_METHODS_SBUIPhoneRLSceneSpecification
- __OBJC_$_INSTANCE_METHODS_UIWindowScene(SBSUIScreenSharingOverlaySceneSpecification|RetailDemoSupport|Resizability|SBSUIHearingTestModeAdditions|SBUISystemAperture)
- __OBJC_CLASS_RO_$_SBUIPhoneRLSceneSpecification
- __OBJC_METACLASS_RO_$_SBUIPhoneRLSceneSpecification
- ___44+[SBUIPhoneRLSceneSpecification isSupported]_block_invoke
- ___49-[SBUIBiometricResource _activateMatchAssertion:]_block_invoke
- ___49-[SBUIBiometricResource _activateMatchAssertion:]_block_invoke_2
- ___49-[SBUIBiometricResource _updateHandlersForEvent:]_block_invoke
- ___59-[SBUIPasscodeLockViewBase biometricResource:observeEvent:]_block_invoke
- ___65-[SBUIBiometricResource acquireMatchingAssertionWithMode:reason:]_block_invoke
- ___77-[SBUIPasscodeBiometricAuthenticationView setFaceIDUsePasscodeButtonVisible:]_block_invoke
- ___77-[SBUIPhoneUnlockWithRemoteDeviceCoordinator biometricResource:observeEvent:]_block_invoke
- ___79-[SBSUIRemoteAlertSceneHostComponent setDefaultStatusBarHeightsForWindowScene:]_block_invoke
- ___79-[SBSUIRemoteAlertSceneHostComponent setDefaultStatusBarHeightsForWindowScene:]_block_invoke_2
- ___block_descriptor_49_e8_32s_e8_v12?0B8ls32l8
- _isSupported.__onceToken
- _isSupported.__supported
- _notify_get_state
CStrings:
+ ".cover"
+ ".default"
+ ".inner"
+ ".unknown"
+ "@\"NSValue\"16@?0@\"UIViewReservedRegion\"8"
+ "@`"
+ "Applying strict touch coverage update after finger off"
+ "B16@?0@\"BKOperation\"8"
+ "BKDeviceConvenience"
+ "BKMatchConvenienceOperation"
+ "Bio unlock attributed to device: %{public}@, finger present since screen off: %d, finger on: %d"
+ "BioConvenience"
+ "BioConvenience prewarm complete"
+ "BioConvenience prewarm failed: %{public}@"
+ "BioConvenience suppressed: %d for assertions: %@"
+ "BioConvenienceSuppression"
+ "BioConvenienceSuppressionAssertions"
+ "Cancelling BioConvenience operation %{public}@ for match assertion %{public}@, BioConvenience suppressed"
+ "Cancelling phone unlock with watch attempt, unlock is suppressed"
+ "Deferring identities query for device %@ until first unlock"
+ "Deferring strict matching update until finger off"
+ "Error updating finger presence: %{public}@"
+ "Error(%li)"
+ "Failed to create operations for match assertion %{public}@, not handing off BioConvenience operations: %{public}@"
+ "Failed to query Face ID latency-mitigation device property: %{public}@"
+ "Failed to read lockout state for %{public}@ device %@: %{public}@"
+ "Failed to replace Touch ID operations for match assertion %{public}@ with error %{public}@"
+ "Failed to start operation %{public}@ for match assertion %{public}@: %{public}@"
+ "FlexibleLockScreen"
+ "Handing off UC match operations %{public}@ from assertion %{public}@ to %{public}@"
+ "Ignoring biometric event %{public}@ on passcode view, failure feedback is suppressed"
+ "Ignoring duplicate match failure for a touch that has already failed"
+ "Ignoring phone unlock with watch failure while unlock is suppressed: %{public}@"
+ "Ignoring start failure for operation %{public}@ (doesn't belong to a matching assertion): %{public}@"
+ "Lockout state %ld for device %@"
+ "Match mode should have been resolved per-device by -_matchModeForDevice: %@"
+ "Mesa"
+ "Mesa occluded %{public}@ - all assertions: %@"
+ "MesaOcclusion"
+ "MesaOcclusionAssertions"
+ "No %{public}@ device to report a lockout state for"
+ "Not attempting phone unlock with watch because of biolockout: %{public}@"
+ "Not attempting phone unlock with watch because unlock is suppressed"
+ "Not prewarming BioConvenience, capability isn't enabled"
+ "Not prewarming BioConvenience, deferring device access until first unlock"
+ "Not prewarming BioConvenience, device is locked out: %{public}@"
+ "Not prewarming BioConvenience, no device support"
+ "Not prewarming BioConvenience, prewarm already in flight"
+ "Not refreshing finger presence, no Touch ID operation"
+ "Not restarting match assertion %{public}@ for BioConvenience, finger is on"
+ "PHONE_UNLOCK_REQUIRED_FACE_PROMPT"
+ "PHONE_UNLOCK_REQUIRED_TOUCH_PROMPT"
+ "Passcode entry began with Touch ID lockout state %{public}@, suppressing UC/PAU unlocks"
+ "Passcode entry for Touch ID biolock"
+ "Pearl"
+ "PhoneUnlockWithWatchSuppression"
+ "PosterKit"
+ "PreArmAndBioConvenienceUnlock"
+ "Received commit of scene size: %{public}@"
+ "Replacing Touch ID operations %{public}@ for match assertion %{public}@"
+ "Restarting match assertion %{public}@ for BioConvenience, BioConvenience is no longer suppressed"
+ "SBCloseToLockHostComponent"
+ "SBDisplayActivationTrackingHostComponent"
+ "SBSUICloseToLockClientComponent: process lacks %{public}@, not setting disablesCloseToLock"
+ "SBSUIDisplayYoinkingSceneComponent"
+ "SBSUIWindowSceneSessionRoleDisplayYoinking"
+ "SBSUIWindowSceneSessionRoleDuoDisplay"
+ "SBSceneRegionSceneExtension"
+ "SBUIPoseidonContainerViewController.m"
+ "SWIPE_UP_TO_RETRY_FACE_PROMPT"
+ "Skipping PAU failure feedback, unlock error %ld indicates Watch unavailablity"
+ "Skipping creation of BioConvenience match operation, BioConvenience matching is suppressed"
+ "Skipping creation of BioConvenience match operation, lockout state %{public}@"
+ "Skipping creation of Touch ID match operation, Touch ID matching is suppressed"
+ "Skipping creation of match operation for device %@, deferring device access until first unlock"
+ "Skipping creation of match operation for device %@, no enrolled identities"
+ "Skipping creation of presence detect operation for device %@, deferring device access until first unlock"
+ "Starting BioConvenience prewarm"
+ "Unknown enrolled identities count for device %@, creating match operation anyway"
+ "Updated finger presence: %d"
+ "[Display Yoinking] ignoring a slide completion that never began in the slider scene"
+ "[Display Yoinking] slide began in the slider scene"
+ "[Display Yoinking] slide completed in the slider scene"
+ "[Display Yoinking] slide returned to rest in the slider scene; finger lifted"
+ "[Display Yoinking] slider %{public}@"
+ "[Display Yoinking] slider scene component attached to a non-window scene"
+ "[Display Yoinking] slider scene connected %{public}@"
+ "[Display Yoinking] slider scene invalidating %{public}@"
+ "b"
+ "com.apple.springboard.bioconvenience.prewarm"
+ "com.apple.springboard.disableCloseToLock"
+ "invalidationBlock != nil"
+ "ipad.landscape"
+ "needsStrictTouchCoverageAppliedOnFingerOff"
+ "shown"
+ "strictTouchCoverageRequired"
+ "v16@?0@\"_SBUIPoseidonCoachingSuppressionAssertion\"8"
+ "\xd1"
+ "\xf0\xb1"
- "%@"
- "A"
- "Failed to activate match assertion %{public}@ with error %{public}@"
- "Not attempting phone unlock with watch because of biolockout"
- "PHONE_UNLOCK_REQUIRED_PROMPT"
- "SBPhoneRLWindowScene"
- "SBUIWindowSceneSessionRolePhoneRL"
- "SWIPE_UP_TO_RETRY_PROMPT"
- "adi"
- "debug"
- "\xf0\x91"
```
