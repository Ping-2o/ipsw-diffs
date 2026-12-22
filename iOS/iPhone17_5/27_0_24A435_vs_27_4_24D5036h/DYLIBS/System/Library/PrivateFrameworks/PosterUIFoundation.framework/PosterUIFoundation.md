## PosterUIFoundation

> `/System/Library/PrivateFrameworks/PosterUIFoundation.framework/PosterUIFoundation`

```diff

-355.0.8.0.0
-  __TEXT.__text: 0x950a8
-  __TEXT.__objc_methlist: 0xabdc
-  __TEXT.__const: 0xdc4
-  __TEXT.__oslogstring: 0x3a51
-  __TEXT.__cstring: 0x67d3
-  __TEXT.__gcc_except_tab: 0x17bc
-  __TEXT.__dlopen_cstrs: 0x216
+355.4.1.0.0
+  __TEXT.__text: 0x9bd04
+  __TEXT.__objc_methlist: 0xb0c4
+  __TEXT.__const: 0xe44
+  __TEXT.__cstring: 0x6c23
+  __TEXT.__oslogstring: 0x44d1
+  __TEXT.__gcc_except_tab: 0x1964
+  __TEXT.__dlopen_cstrs: 0x272
   __TEXT.__swift5_typeref: 0x80a
   __TEXT.__constg_swiftt: 0x708
   __TEXT.__swift5_reflstr: 0x113

   __TEXT.__swift5_proto: 0x28
   __TEXT.__swift5_types: 0x2c
   __TEXT.__swift5_capture: 0x30
-  __TEXT.__unwind_info: 0x29e8
+  __TEXT.__unwind_info: 0x2b80
   __TEXT.__eh_frame: 0x40
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2720
-  __DATA_CONST.__objc_classlist: 0x500
-  __DATA_CONST.__objc_catlist: 0xe0
-  __DATA_CONST.__objc_protolist: 0x1c0
+  __DATA_CONST.__const: 0x28f8
+  __DATA_CONST.__objc_classlist: 0x558
+  __DATA_CONST.__objc_catlist: 0xe8
+  __DATA_CONST.__objc_protolist: 0x1d0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5930
+  __DATA_CONST.__objc_selrefs: 0x5c58
   __DATA_CONST.__objc_protorefs: 0x10
-  __DATA_CONST.__objc_superrefs: 0x410
-  __DATA_CONST.__objc_arraydata: 0x19d0
-  __DATA_CONST.__got: 0xfb8
-  __AUTH_CONST.__const: 0x1100
-  __AUTH_CONST.__cfstring: 0x8060
-  __AUTH_CONST.__objc_const: 0x1f038
-  __AUTH_CONST.__objc_dictobj: 0xd70
-  __AUTH_CONST.__objc_intobj: 0xe10
+  __DATA_CONST.__objc_superrefs: 0x430
+  __DATA_CONST.__objc_arraydata: 0x1a60
+  __DATA_CONST.__got: 0x1098
+  __AUTH_CONST.__const: 0x1140
+  __AUTH_CONST.__cfstring: 0x84a0
+  __AUTH_CONST.__objc_const: 0x20428
+  __AUTH_CONST.__objc_dictobj: 0xde8
+  __AUTH_CONST.__objc_intobj: 0xe70
   __AUTH_CONST.__objc_doubleobj: 0x2b0
   __AUTH_CONST.__objc_arrayobj: 0xa8
   __AUTH_CONST.__objc_floatobj: 0x10
-  __AUTH_CONST.__auth_got: 0x10c0
-  __AUTH.__objc_data: 0x2410
+  __AUTH_CONST.__auth_got: 0x1148
+  __AUTH.__objc_data: 0x2780
   __AUTH.__data: 0x1a0
-  __DATA.__objc_ivar: 0xbe4
-  __DATA.__data: 0x17a8
-  __DATA.__bss: 0x900
+  __DATA.__objc_ivar: 0xc34
+  __DATA.__data: 0x18b0
+  __DATA.__bss: 0x950
   __DATA.__common: 0x18
   __DATA_DIRTY.__objc_data: 0xdc0
-  __DATA_DIRTY.__bss: 0xe0
+  __DATA_DIRTY.__bss: 0xd0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics
   - /System/Library/Frameworks/CoreImage.framework/CoreImage

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 6C8ACE77-4A4D-351D-B579-0164BE56124C
-  Functions: 4161
-  Symbols:   7431
-  CStrings:  1510
+  UUID: 995FFC32-DE5E-31BF-AF81-AEB8B5A1396D
+  Functions: 4300
+  Symbols:   7726
+  CStrings:  1586
 
Symbols:
+ +[PUIHingeState supportsSecureCoding]
+ +[PUIPosterSnapshotDeadline deadlineAtContinuousTime:]
+ +[PUIPosterSnapshotDeadline deadlineWithBudget:]
+ +[PUIPosterSnapshotDeadline supportsSecureCoding]
+ +[PUISceneResolverBridgeExtension hostComponents]
+ -[FBSMutableSceneClientSettings(PosterUIFoundation) pui_setArbitrationBlockingReasons:]
+ -[FBSMutableSceneSettings(PosterUIFoundation) pui_setComplicationColumnConfigured:]
+ -[FBSMutableSceneSettings(PosterUIFoundation) pui_setSnapshotDeadlineContinuousTime:]
+ -[FBSMutableSceneSettings(PosterUIFoundation) pui_setSuppressesPresentationGraces:]
+ -[FBSSceneClientSettings(PosterUIFoundation) pui_arbitrationBlockingReasons]
+ -[FBSSceneClientSettingsDiff(PosterUIFoundation) pui_arbitrationBlockingReasonsDidChange]
+ -[FBSSceneSettings(PosterUIFoundation) pui_isComplicationColumnConfigured]
+ -[FBSSceneSettings(PosterUIFoundation) pui_snapshotDeadlineContinuousTime]
+ -[FBSSceneSettings(PosterUIFoundation) pui_suppressesPresentationGraces]
+ -[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:invalidateSnapshottingAssertion:]
+ -[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:]
+ -[FBScene(PosterUIFoundation) _pui_executeOutOfProcessSnapshotWithPromise:descriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:]
+ -[FBScene(PosterUIFoundation) _pui_finishAndCleanupSnapshottingPromise:bundle:outputDestination:snapshottingAssertion:error:invalidateSnapshottingAssertion:]
+ -[PUIHingeState angleDegrees]
+ -[PUIHingeState copyWithZone:]
+ -[PUIHingeState description]
+ -[PUIHingeState encodeWithCoder:]
+ -[PUIHingeState hash]
+ -[PUIHingeState hingeProgress]
+ -[PUIHingeState initWithCoder:]
+ -[PUIHingeState initWithStatus:angleDegrees:]
+ -[PUIHingeState isEqual:]
+ -[PUIHingeState isEqualToHingeState:]
+ -[PUIHingeState status]
+ -[PUIMainDisplayTransformer transformDisplayConfiguration:]
+ -[PUIMappedImageCacheManager _cacheLock_scheduleManifestWrite]
+ -[PUIMappedImageCacheManager manifestIOQueue]
+ -[PUIMappedImageCacheManager manifestURL]
+ -[PUIPosterRenderingSceneSpecification allowsHostedSoftwareKeyboard]
+ -[PUIPosterSceneSnapshotter installSceneForTesting:]
+ -[PUIPosterSceneSnapshotter scene:clientDidConnect:]
+ -[PUIPosterSnapshotBundle _cacheImage:forLevelSet:decodedFromIdentifier:]
+ -[PUIPosterSnapshotBundle _pui_afscObserveCompressionIfNeeded]
+ -[PUIPosterSnapshotBundle dealloc]
+ -[PUIPosterSnapshotDeadline _initWithContinuousTime:]
+ -[PUIPosterSnapshotDeadline continuousTime]
+ -[PUIPosterSnapshotDeadline copyWithZone:]
+ -[PUIPosterSnapshotDeadline description]
+ -[PUIPosterSnapshotDeadline encodeWithCoder:]
+ -[PUIPosterSnapshotDeadline hash]
+ -[PUIPosterSnapshotDeadline initWithCoder:]
+ -[PUIPosterSnapshotDeadline intervalBoundedByRemaining:]
+ -[PUIPosterSnapshotDeadline intervalBoundedByRemaining:atContinuousTime:]
+ -[PUIPosterSnapshotDeadline intervalForStage:]
+ -[PUIPosterSnapshotDeadline intervalForStage:atContinuousTime:]
+ -[PUIPosterSnapshotDeadline isEqual:]
+ -[PUIPosterSnapshotDeadline isExpired]
+ -[PUIPosterSnapshotDeadline remainingAtContinuousTime:]
+ -[PUIPosterSnapshotDeadline remainingLessReserve:]
+ -[PUIPosterSnapshotDeadline remaining]
+ -[PUIPosterSnapshotDescriptor copyWithDeadline:]
+ -[PUIPosterSnapshotHostConfigurationDescriptor copyWithDeadline:]
+ -[PUIPosterSnapshotHostConfigurationDescriptor deadline]
+ -[PUIPosterSnapshotHostConfigurationDescriptor initWithHostWorkQueue:waitUntilReady:inProcessSnapshot:abortsIfBacklightNotFull:captureTimeoutInterval:deadline:]
+ -[PUISceneResolverBridge .cxx_destruct]
+ -[PUISceneResolverBridge _forwardBarPositionResolvers]
+ -[PUISceneResolverBridge barPositionClientDidChangeResolvers:]
+ -[PUISceneResolverBridge dealloc]
+ -[PUISceneResolverBridge initWithScene:]
+ -[PUISceneResolverBridge invalidate]
+ -[PUISceneResolverBridge parentScene]
+ -[PUISceneResolverBridge setParentScene:]
+ -[PUISceneResolverBridgeHostComponent .cxx_destruct]
+ -[PUISceneResolverBridgeHostComponent parentScene]
+ -[PUISceneResolverBridgeHostComponent scene:willUpdateSettings:withTransitionContext:]
+ -[PUISceneResolverBridgeHostComponent setParentScene:]
+ -[PUIStylePickerHomeScreenComponentViewController _layoutAsPad]
+ -[PUIStylePickerHomeScreenComponentViewController estimatedWidth]
+ -[PUIStylePickerViewController _calculatePreferredContentWidth]
+ -[UISheetPresentationController(PosterUIFoundation) pui_applyPosterEditorGlassBackground]
+ -[UIView(PUIRedMode) pui_applyRedModeFilterAnimated:withCompletion:]
+ -[UIView(PUIRedMode) pui_applyRedModeFilterAnimated:withCoordinatedAnimationBlock:completion:]
+ -[UIView(PUIRedMode) pui_clearRedModeFilterAnimated:withCompletion:]
+ -[UIView(PUIRedMode) pui_clearRedModeFilterAnimated:withCoordinatedAnimationBlock:completion:]
+ -[UIView(PUIRedMode) shouldUseColorMatrixFilter]
+ -[_PUIAFSCBundleRun .cxx_destruct]
+ -[_PUIAFSCBundleRun completions]
+ -[_PUIAFSCBundleRun initWithURL:key:]
+ -[_PUIAFSCBundleRun key]
+ -[_PUIAFSCBundleRun setStartQoS:]
+ -[_PUIAFSCBundleRun setWaiterQoS:]
+ -[_PUIAFSCBundleRun startQoS]
+ -[_PUIAFSCBundleRun url]
+ -[_PUIAFSCBundleRun waiterQoS]
+ -[_PUIPosterEnqueuedSnapshot extendError]
+ -[_PUIPosterEnqueuedSnapshot extendPathValidityForExecution]
+ GCC_except_table15
+ GCC_except_table29
+ GCC_except_table32
+ GCC_except_table33
+ GCC_except_table34
+ GCC_except_table45
+ GCC_except_table89
+ _BSHashPurifyNS
+ _NSStringFromPUIPosterArbitrationBlockingReason
+ _NSURLFileResourceIdentifierKey
+ _OBJC_CLASS_$_BSAnimationSettings
+ _OBJC_CLASS_$_BSCornerRadiusConfiguration
+ _OBJC_CLASS_$_FBSDisplayConfigurationBuilder
+ _OBJC_CLASS_$_NSNotificationCenter
+ _OBJC_CLASS_$_NSNull
+ _OBJC_CLASS_$_NSUserDefaults
+ _OBJC_CLASS_$_PUIHingeState
+ _OBJC_CLASS_$_PUIMainDisplayTransformer
+ _OBJC_CLASS_$_PUIPosterEditingSceneSpecification
+ _OBJC_CLASS_$_PUIPosterPagedEditingSceneSpecification
+ _OBJC_CLASS_$_PUIPosterRenderingSceneSpecification
+ _OBJC_CLASS_$_PUIPosterSceneSpecification
+ _OBJC_CLASS_$_PUIPosterSnapshotDeadline
+ _OBJC_CLASS_$_PUISceneResolverBridge
+ _OBJC_CLASS_$_PUISceneResolverBridgeExtension
+ _OBJC_CLASS_$_PUISceneResolverBridgeHostComponent
+ _OBJC_CLASS_$_UISheetPresentationController
+ _OBJC_CLASS_$__PUIAFSCBundleRun
+ _OBJC_IVAR_$_PUIHingeState._angleDegrees
+ _OBJC_IVAR_$_PUIHingeState._hingeProgress
+ _OBJC_IVAR_$_PUIHingeState._status
+ _OBJC_IVAR_$_PUIMappedImageCacheManager._manifestIOQueue
+ _OBJC_IVAR_$_PUIPosterSceneSnapshotter._mainQueue_deadline
+ _OBJC_IVAR_$_PUIPosterSceneSnapshotter._mainQueue_sceneDidDeactivate
+ _OBJC_IVAR_$_PUIPosterSnapshotBundle._afscCompressionObserver
+ _OBJC_IVAR_$_PUIPosterSnapshotBundle._decodedImages
+ _OBJC_IVAR_$_PUIPosterSnapshotDeadline._continuousTime
+ _OBJC_IVAR_$_PUIPosterSnapshotHostConfigurationDescriptor._deadline
+ _OBJC_IVAR_$_PUISceneResolverBridge._hostComponent
+ _OBJC_IVAR_$_PUISceneResolverBridge._parentScene
+ _OBJC_IVAR_$_PUISceneResolverBridge._scene
+ _OBJC_IVAR_$_PUISceneResolverBridgeHostComponent._parentScene
+ _OBJC_IVAR_$__PUIAFSCBundleRun._completions
+ _OBJC_IVAR_$__PUIAFSCBundleRun._key
+ _OBJC_IVAR_$__PUIAFSCBundleRun._startQoS
+ _OBJC_IVAR_$__PUIAFSCBundleRun._url
+ _OBJC_IVAR_$__PUIAFSCBundleRun._waiterQoS
+ _OBJC_IVAR_$__PUIPosterEnqueuedSnapshot._extendError
+ _OBJC_METACLASS_$_PUIHingeState
+ _OBJC_METACLASS_$_PUIMainDisplayTransformer
+ _OBJC_METACLASS_$_PUIPosterEditingSceneSpecification
+ _OBJC_METACLASS_$_PUIPosterPagedEditingSceneSpecification
+ _OBJC_METACLASS_$_PUIPosterRenderingSceneSpecification
+ _OBJC_METACLASS_$_PUIPosterSceneSpecification
+ _OBJC_METACLASS_$_PUIPosterSnapshotDeadline
+ _OBJC_METACLASS_$_PUISceneResolverBridge
+ _OBJC_METACLASS_$_PUISceneResolverBridgeExtension
+ _OBJC_METACLASS_$_PUISceneResolverBridgeHostComponent
+ _OBJC_METACLASS_$_UIApplicationSceneSpecification
+ _OBJC_METACLASS_$__PUIAFSCBundleRun
+ _PFDeviceGlyphSystemImageName
+ _PFPosterRoleAmbient
+ _PF_IS_V68_DEVICE
+ _PUIAFSCCompressBundleAtURL
+ _PUIAFSCCompressBundleAtURLWithQoS
+ _PUIAFSCCompressionBundleURLKey
+ _PUIAFSCCompressionFileNamesKey
+ _PUIAFSCDidCompressBundleNotificationForBundle
+ _PUIAFSCMaximumBundleCompressionQoS
+ _PUIAFSCMaximumConcurrentBundleCompressions
+ _PUIAFSCPendingWorkCountForTesting
+ _PUIAFSCPrefaultFileIfCompressed
+ _PUIAFSCRaiseBundleCompressionQoS
+ _PUIAFSCSetBundleCompressorForTesting
+ _PUIAFSCSetVolumeSupportCheckForTesting
+ _PUIPosterSceneSpecificationForSceneRole
+ _PUIPosterSnapshotDeadlineContinuousTimeNow
+ _PUIPosterSnapshotDeadlineContinuousTimeNow.onceToken
+ _PUIPosterSnapshotDeadlineContinuousTimeNow.timebase
+ _PUIPosterSnapshotDeadlineExtensionResponseReserve
+ _PUIPosterSnapshotDeadlineHostTransportReserve
+ _PUIPosterSnapshotMaximumWorkingBudget
+ _PUIPosterSnapshotSceneActionTimeoutInterval
+ _PUIRedModeAnimationCurve
+ _PUIRedModeAnimationDuration
+ _PUIRedModeAnimationSettings
+ _PUISceneRolePagedEditing
+ _PUIWindowSceneHostInformedOrientation
+ _PUIWindowSceneSetHostInformedOrientation
+ _PUIWindowSceneSetShouldSuppressFencedUpdates
+ _PUIWindowSceneShouldSuppressFencedUpdates
+ _SpringBoardHomeLibraryCore.frameworkLibrary
+ __OBJC_$_CATEGORY_INSTANCE_METHODS_UISheetPresentationController_$_PosterUIFoundation
+ __OBJC_$_CATEGORY_UISheetPresentationController_$_PosterUIFoundation
+ __OBJC_$_CLASS_METHODS_PUIHingeState
+ __OBJC_$_CLASS_METHODS_PUIPosterSnapshotDeadline
+ __OBJC_$_CLASS_METHODS_PUISceneResolverBridgeExtension
+ __OBJC_$_CLASS_PROP_LIST_PUIHingeState
+ __OBJC_$_CLASS_PROP_LIST_PUIPosterSnapshotDeadline
+ __OBJC_$_INSTANCE_METHODS_PUIHingeState
+ __OBJC_$_INSTANCE_METHODS_PUIMainDisplayTransformer
+ __OBJC_$_INSTANCE_METHODS_PUIPosterRenderingSceneSpecification
+ __OBJC_$_INSTANCE_METHODS_PUIPosterSnapshotDeadline
+ __OBJC_$_INSTANCE_METHODS_PUISceneResolverBridge
+ __OBJC_$_INSTANCE_METHODS_PUISceneResolverBridgeHostComponent
+ __OBJC_$_INSTANCE_METHODS_UIView(UIKitViewHierarchy|PUIRedMode|PosterUIFoundation|PosterUIFoundation_Swift)
+ __OBJC_$_INSTANCE_METHODS__PUIAFSCBundleRun
+ __OBJC_$_INSTANCE_VARIABLES_PUIHingeState
+ __OBJC_$_INSTANCE_VARIABLES_PUIPosterSnapshotDeadline
+ __OBJC_$_INSTANCE_VARIABLES_PUISceneResolverBridge
+ __OBJC_$_INSTANCE_VARIABLES_PUISceneResolverBridgeHostComponent
+ __OBJC_$_INSTANCE_VARIABLES__PUIAFSCBundleRun
+ __OBJC_$_PROP_LIST_PUIHingeState
+ __OBJC_$_PROP_LIST_PUIMainDisplayTransformer
+ __OBJC_$_PROP_LIST_PUIPosterSnapshotDeadline
+ __OBJC_$_PROP_LIST_PUISceneResolverBridge
+ __OBJC_$_PROP_LIST_PUISceneResolverBridgeHostComponent
+ __OBJC_$_PROP_LIST__PUIAFSCBundleRun
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_FBSDisplayTransformer
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS__UISceneBarPositionClientObserver
+ __OBJC_$_PROTOCOL_METHOD_TYPES_FBSDisplayTransformer
+ __OBJC_$_PROTOCOL_METHOD_TYPES__UISceneBarPositionClientObserver
+ __OBJC_$_PROTOCOL_REFS_FBSDisplayTransformer
+ __OBJC_$_PROTOCOL_REFS__UISceneBarPositionClientObserver
+ __OBJC_CLASS_PROTOCOLS_$_PUIHingeState
+ __OBJC_CLASS_PROTOCOLS_$_PUIMainDisplayTransformer
+ __OBJC_CLASS_PROTOCOLS_$_PUIPosterSnapshotDeadline
+ __OBJC_CLASS_PROTOCOLS_$_PUISceneResolverBridge
+ __OBJC_CLASS_RO_$_PUIHingeState
+ __OBJC_CLASS_RO_$_PUIMainDisplayTransformer
+ __OBJC_CLASS_RO_$_PUIPosterEditingSceneSpecification
+ __OBJC_CLASS_RO_$_PUIPosterPagedEditingSceneSpecification
+ __OBJC_CLASS_RO_$_PUIPosterRenderingSceneSpecification
+ __OBJC_CLASS_RO_$_PUIPosterSceneSpecification
+ __OBJC_CLASS_RO_$_PUIPosterSnapshotDeadline
+ __OBJC_CLASS_RO_$_PUISceneResolverBridge
+ __OBJC_CLASS_RO_$_PUISceneResolverBridgeExtension
+ __OBJC_CLASS_RO_$_PUISceneResolverBridgeHostComponent
+ __OBJC_CLASS_RO_$__PUIAFSCBundleRun
+ __OBJC_LABEL_PROTOCOL_$_FBSDisplayTransformer
+ __OBJC_LABEL_PROTOCOL_$__UISceneBarPositionClientObserver
+ __OBJC_METACLASS_RO_$_PUIHingeState
+ __OBJC_METACLASS_RO_$_PUIMainDisplayTransformer
+ __OBJC_METACLASS_RO_$_PUIPosterEditingSceneSpecification
+ __OBJC_METACLASS_RO_$_PUIPosterPagedEditingSceneSpecification
+ __OBJC_METACLASS_RO_$_PUIPosterRenderingSceneSpecification
+ __OBJC_METACLASS_RO_$_PUIPosterSceneSpecification
+ __OBJC_METACLASS_RO_$_PUIPosterSnapshotDeadline
+ __OBJC_METACLASS_RO_$_PUISceneResolverBridge
+ __OBJC_METACLASS_RO_$_PUISceneResolverBridgeExtension
+ __OBJC_METACLASS_RO_$_PUISceneResolverBridgeHostComponent
+ __OBJC_METACLASS_RO_$__PUIAFSCBundleRun
+ __OBJC_PROTOCOL_$_FBSDisplayTransformer
+ __OBJC_PROTOCOL_$__UISceneBarPositionClientObserver
+ ___113-[FBScene(PosterUIFoundation) pui_executeSnapshotForDescriptor:outputDestination:candidateBundlesFutureProvider:]_block_invoke
+ ___113-[FBScene(PosterUIFoundation) pui_executeSnapshotForDescriptor:outputDestination:candidateBundlesFutureProvider:]_block_invoke_2
+ ___113-[FBScene(PosterUIFoundation) pui_executeSnapshotForDescriptor:outputDestination:candidateBundlesFutureProvider:]_block_invoke_3
+ ___146-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:]_block_invoke
+ ___146-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:]_block_invoke_2
+ ___146-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:]_block_invoke_3
+ ___146-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:]_block_invoke_4
+ ___146-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:]_block_invoke_5
+ ___146-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:]_block_invoke_6
+ ___146-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:]_block_invoke_7
+ ___146-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:]_block_invoke_8
+ ___158-[FBScene(PosterUIFoundation) _pui_executeOutOfProcessSnapshotWithPromise:descriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:]_block_invoke
+ ___204-[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:invalidateSnapshottingAssertion:]_block_invoke
+ ___204-[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:invalidateSnapshottingAssertion:]_block_invoke_2
+ ___204-[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:invalidateSnapshottingAssertion:]_block_invoke_3
+ ___204-[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:invalidateSnapshottingAssertion:]_block_invoke_4
+ ___204-[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:invalidateSnapshottingAssertion:]_block_invoke_5
+ ___40-[PUIMappedImageCacheManager invalidate]_block_invoke
+ ___62-[PUIMappedImageCacheManager _cacheLock_scheduleManifestWrite]_block_invoke
+ ___62-[PUIPosterSnapshotBundle _pui_afscObserveCompressionIfNeeded]_block_invoke
+ ___67+[FBSDisplayMonitor(PosterUIFoundation) pui_mainDisplayTransformer]_block_invoke
+ ___77-[PUIPosterSceneSnapshotter _teardownSceneSynchronously:sceneWasDeactivated:]_block_invoke_3
+ ___94-[UIView(PUIRedMode) pui_applyRedModeFilterAnimated:withCoordinatedAnimationBlock:completion:]_block_invoke
+ ___94-[UIView(PUIRedMode) pui_applyRedModeFilterAnimated:withCoordinatedAnimationBlock:completion:]_block_invoke_2
+ ___94-[UIView(PUIRedMode) pui_clearRedModeFilterAnimated:withCoordinatedAnimationBlock:completion:]_block_invoke
+ ___94-[UIView(PUIRedMode) pui_clearRedModeFilterAnimated:withCoordinatedAnimationBlock:completion:]_block_invoke_2
+ ___PUIAFSCCompressBundleAtURLWithQoS_block_invoke
+ ___PUIPosterSnapshotDeadlineContinuousTimeNow_block_invoke
+ ___SpringBoardHomeLibraryCore_block_invoke
+ ____pui_afscCallBackWithoutRunning_block_invoke
+ ____pui_afscCompressBundleNow_block_invoke
+ ____pui_afscFinishRun_block_invoke
+ ____pui_afscStartRuns_block_invoke
+ ___block_descriptor_32_e20_v24?0Q8"NSError"16l
+ ___block_descriptor_40_e8_32s_e24_v16?0"NSNotification"8ls32l8
+ ___block_descriptor_56_e8_32bs40r48r_e45_v24?0"PUIPosterSnapshotBundle"8"NSError"16lr40l8r48l8s32l8
+ ___block_descriptor_56_e8_32s40bs_e5_v8?0ls40l8s32l8
+ ___block_descriptor_56_e8_32s40s48s_e31_v16?0"PUISceneConfiguration"8ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48w_e33_v16?0"FBSMutableSceneSettings"8lw48l8s32l8s40l8
+ ___block_descriptor_56_e8_32s40s48w_e35_v16?0"FBSMutableSceneParameters"8lw48l8s32l8s40l8
+ ___block_descriptor_57_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s56l8s48l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e5_v8?0ls56l8s32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_66_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_72_e8_32s40s48s56bs64r_e26_v16?0"BSActionResponse"8ls32l8s40l8r64l8s48l8s56l8
+ ___block_descriptor_80_e8_32s40s48s56bs64bs72w_e35_"<PFTFuture>"16?0"RBSAssertion"8lw72l8s56l8s32l8s64l8s40l8s48l8
+ ___block_descriptor_80_e8_32s40s48s56s64s72bs_e30_"<PFTFuture>"16?0"NSError"8ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_80_e8_32s40s48s56s64s72bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_81_e8_32s40s48s56s64s72bs_e45_v24?0"PUIPosterSnapshotBundle"8"NSError"16ls32l8s40l8s48l8s56l8s72l8s64l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72bs80bs_e30_"<PFTFuture>"16?0"NSArray"8ls72l8s32l8s40l8s48l8s80l8s56l8s64l8
+ ___getSBHDisplayCornerMetricsForScreenTypeSymbolLoc_block_invoke
+ __pui_afscBundleError
+ __pui_afscCallBackWithoutRunning
+ __pui_afscCloneProtectionVerdict
+ __pui_afscCompressFilesAtPaths
+ __pui_afscDispatchAtQoS
+ __pui_afscPOSIXError
+ __pui_afscPathIsAlreadyCompressed
+ __pui_afscReadBackImagesAtPaths
+ __pui_afscRunsLock
+ __pui_afscRunsLock_compressorForTesting
+ __pui_afscRunsLock_runningCount
+ __pui_afscRunsLock_runsByKey
+ __pui_afscRunsLock_takeStartableRuns
+ __pui_afscRunsLock_volumeSupportCheckForTesting
+ __pui_afscRunsLock_waitingRuns
+ __pui_afscStartRuns
+ __pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:.fallbackQueue
+ __pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:invalidateSnapshottingAssertion:.onceToken
+ _audit_stringSpringBoardHome
+ _clonefile
+ _close
+ _dispatch_block_create_with_qos_class
+ _dispatch_sync
+ _fcntl
+ _getSBHDisplayCornerMetricsForScreenTypeSymbolLoc.ptr
+ _get_witness_table 7SwiftUI4ViewRzs12IdentifiableRd__AaBRd_0_r_0_lqd0__AaBHD4_AaBPAAE15fullScreenCover4item9onDismiss7contentQrAA7BindingVyqd__SgG_yycSgqd_0_qd__ctsACRd__AaBRd_0_r0_lFQOyx_qd__qd_0_Qo_HO
+ _kCAFilterColorMatrix
+ _kCAFilterInputColorMap
+ _kCAFilterInputColorMatrix
+ _kCAFilterInputPremultipliedValues
+ _kCAFilterLut
+ _kCAFilterVibrantColorMatrix
+ _kPUIWindowSceneHostInformedOrientationKey
+ _kPUIWindowSceneShouldSuppressFencedUpdatesKey
+ _listxattr
+ _mach_continuous_time
+ _mach_timebase_info
+ _malloc_type_malloc
+ _open
+ _os_unfair_recursive_lock_lock
+ _pread
+ _pui_mainDisplayTransformer.displayTransformer
+ _pui_mainDisplayTransformer.onceToken
+ _qos_class_self
+ _read
+ _renamex_np
+ _stat
+ _symbolic _____yx_qd__qd_0_Qo_ 7SwiftUI4ViewPAAE15fullScreenCover4item9onDismiss7contentQrAA7BindingVyqd__SgG_yycSgqd_0_qd__cts12IdentifiableRd__AaBRd_0_r0_lFQO
+ _unlink
- -[FBSMutableSceneSettings(PosterUIFoundation) pui_setRenderSessionTimeoutInterval:]
- -[FBSSceneSettings(PosterUIFoundation) pui_renderSessionTimeoutInterval]
- -[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:]
- -[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:]
- -[FBScene(PosterUIFoundation) _pui_executeOutOfProcessSnapshotWithPromise:descriptor:outputDestination:snapshottingAssertion:]
- -[FBScene(PosterUIFoundation) _pui_finishAndCleanupSnapshottingPromise:bundle:outputDestination:snapshottingAssertion:error:]
- -[PUIMappedImageCacheManager _cacheLock_writeManifest]
- GCC_except_table20
- GCC_except_table31
- GCC_except_table40
- GCC_except_table87
- _PF_IS_PAD_DEVICE
- _PUIAFSCEnqueueCompressionForURL
- _PUIDynamicRotationIsActive
- _PUIDynamicRotationIsActive.dynamicRotationIsActive
- _PUIDynamicRotationIsActive.onceToken
- __OBJC_$_INSTANCE_METHODS_UIView(UIKitViewHierarchy|PosterUIFoundation|PosterUIFoundation_Swift)
- ___114-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:]_block_invoke
- ___114-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:]_block_invoke_2
- ___114-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:]_block_invoke_3
- ___114-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:]_block_invoke_4
- ___114-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:]_block_invoke_5
- ___114-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:]_block_invoke_6
- ___114-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:]_block_invoke_7
- ___114-[FBScene(PosterUIFoundation) _pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:]_block_invoke_8
- ___126-[FBScene(PosterUIFoundation) _pui_executeOutOfProcessSnapshotWithPromise:descriptor:outputDestination:snapshottingAssertion:]_block_invoke
- ___172-[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:]_block_invoke
- ___172-[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:]_block_invoke_2
- ___172-[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:]_block_invoke_3
- ___172-[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:]_block_invoke_4
- ___172-[FBScene(PosterUIFoundation) _pui_checkForSuitableSnapshotBundlesWithPromise:candidateBundlesFuture:descriptor:outputDestination:snapshottingAssertion:executeIfNecessary:]_block_invoke_5
- ___PUIAFSCEnqueueCompressionForURL_block_invoke
- ___PUIAFSCEnqueueCompressionForURL_block_invoke_2
- ___PUIDynamicRotationIsActive_block_invoke
- ____pui_afscQueue_block_invoke
- ___block_descriptor_40_e8_32s_e31_v16?0"PUISceneConfiguration"8ls32l8
- ___block_descriptor_48_e8_32s40w_e33_v16?0"FBSMutableSceneSettings"8lw40l8s32l8
- ___block_descriptor_48_e8_32s40w_e35_v16?0"FBSMutableSceneParameters"8lw40l8s32l8
- ___block_descriptor_56_e8_32s40r48r_e45_v24?0"PUIPosterSnapshotBundle"8"NSError"16ls32l8r40l8r48l8
- ___block_descriptor_64_e8_32s40s48s56r_e26_v16?0"BSActionResponse"8ls32l8s40l8r56l8s48l8
- ___block_descriptor_72_e8_32s40s48s56s64s_e30_"<PFTFuture>"16?0"NSError"8ls32l8s40l8s48l8s56l8s64l8
- ___block_descriptor_72_e8_32s40s48s56s64s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8
- ___block_descriptor_73_e8_32s40s48s56s64s_e45_v24?0"PUIPosterSnapshotBundle"8"NSError"16ls32l8s40l8s48l8s56l8s64l8
- ___block_descriptor_80_e8_32s40s48s56s64s72bs_e30_"<PFTFuture>"16?0"NSArray"8ls72l8s32l8s40l8s48l8s56l8s64l8
- __pui_afscQueue.onceToken
- __pui_afscQueue.queue
- __pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:.fallbackQueue
- __pui_executeInProcessSnapshotForDescriptor:outputDestination:snapshottingAssertion:.onceToken
- _dispatch_queue_attr_make_with_qos_class
- _get_witness_table 7SwiftUI4ViewRzs12IdentifiableRd__AaBRd_0_r_0_lqd0__AaBHD4_AaBPAAE5sheet4item9onDismiss7contentQrAA7BindingVyqd__SgG_yycSgqd_0_qd__ctsACRd__AaBRd_0_r0_lFQOyx_qd__qd_0_Qo_HO
- _os_unfair_recursive_lock_lock_with_options
- _symbolic _____yx_qd__qd_0_Qo_ 7SwiftUI4ViewPAAE5sheet4item9onDismiss7contentQrAA7BindingVyqd__SgG_yycSgqd_0_qd__cts12IdentifiableRd__AaBRd_0_r0_lFQO
CStrings:
+ "%lu file(s), throttled=%d"
+ "(%{public}@) Deferring capture, client not connected"
+ "(%{public}@) clientDidConnect:'%@'"
+ "(%{public}@) not snapshotting %{public}@: %{public}@"
+ "(could not compare)"
+ "-[PUIPosterSceneSnapshotter installSceneForTesting:]"
+ "<%@: %p; continuousTime: %.3f; remaining: %.3f>"
+ "@\"<PFTFuture>\"16@?0@\"RBSAssertion\"8"
+ "AFSC CompressFile refused %{public}@; leaving it uncompressed"
+ "AFSC clone of %{public}@ did not keep the source's protection class; discarding it"
+ "AFSC clone of %{public}@ lost xattr %{public}@; discarding it"
+ "AFSC compressed %lu file(s) under %{public}@ in %.1fms"
+ "AFSC compressed %lu of %lu file(s) under %{public}@ in %.1fms: %{public}@"
+ "AFSC compressed %{public}@ (%lld -> %lld bytes, %.0f%% smaller) in %.1fms (inode %llu -> %llu)"
+ "AFSC compressing %lu file(s) under %{public}@ (throttled IO: %{BOOL}d)"
+ "AFSC could not clone %{public}@ (%{darwin.errno}d); leaving it uncompressed"
+ "AFSC could not compare the protection class of %{public}@ (%{darwin.errno}d); discarding the compressed copy"
+ "AFSC could not discard the clone of %{public}@ (%{darwin.errno}d); it stays on disk until the next sweep"
+ "AFSC could not identify %{public}@, so no holder will drop its cached decodes: %{public}@"
+ "AFSC could not open compressed %{public}@ to prefault it (%{darwin.errno}d)"
+ "AFSC could not prefault %{public}@ after %lld bytes (%{darwin.errno}d)"
+ "AFSC could not read back %lu of %lu file(s)"
+ "AFSC could not read back %lu of %lu file(s) under %{public}@: %{public}@"
+ "AFSC could not read the bundle"
+ "AFSC could not stat %{public}@ (%{darwin.errno}d); skipping it"
+ "AFSC could not stat %{public}@ to prefault it (%{darwin.errno}d)"
+ "AFSC could not swap in %{public}@ (%{darwin.errno}d); discarding the compressed copy"
+ "AFSC failed on %lu of %lu file(s); see the per-file errors above"
+ "AFSC finished a run without a running slot"
+ "AFSC is not supported on the volume of %{public}@; leaving it uncompressed"
+ "AFSC joined the compression already queued or running for %{public}@"
+ "AFSC left %{public}@ (%lld bytes) uncompressed after %.1fms"
+ "AFSC prefaulted compressed %{public}@ (%lld bytes) in %.1fms"
+ "AFSC produced no usable compressed copy of %{public}@: %{public}@ (%{darwin.errno}d)"
+ "AFSC queued %{public}@ at QoS %#x with %lu running and %lu waiting"
+ "AFSC raised the waiting compression of %{public}@ to QoS %#x"
+ "AFSC skipped %lu already-compressed file(s) under %{public}@ and read them back in"
+ "AFSC skipped %{public}@ (%lld bytes), already compressed"
+ "AFSC source %{public}@ was rewritten during compression (inode %llu -> %llu); discarding the compressed copy"
+ "AFSC source %{public}@ went away during compression (%{darwin.errno}d); discarding the compressed copy"
+ "AFSC swapped in %{public}@ but could not read its new inode"
+ "AFSC swapped in %{public}@ but could not remove the old copy (%{darwin.errno}d)"
+ "AFSC swept a stale clone at %{public}@"
+ "AFSC was asked to compress a bundle without a path"
+ "AppleFSCompression didn't load; leaving %{public}@ uncompressed"
+ "Error transforming display configuration: %{public}@;  Configuration: %{public}@"
+ "Failed to acquire snapshotting assertion"
+ "NightModeLUT"
+ "PUIAFSCCompressionBundleURL"
+ "PUIAFSCCompressionFileNames"
+ "PUIAFSCDidCompressBundle-%@"
+ "PosterKit.pagedEditing"
+ "SBHDisplayCornerMetricsForScreenType"
+ "Scene became invalid while acquiring snapshotting assertion"
+ "Scene deallocated while acquiring snapshotting assertion"
+ "[%{public}@/%p] scheduleManifestWrite"
+ "[%{public}@/%p] scheduleManifestWrite failed to write to url: %{public}@"
+ "[%{public}@/%p] scheduleManifestWrite finished"
+ "[%{public}@/%p] scheduleManifestWrite serialization failed: %{public}@"
+ "_deadline"
+ "afsctmp"
+ "already compressed"
+ "angleDegrees"
+ "com.apple.PaperBoardUI.PUIMappedImageCacheManager.manifest-io"
+ "com.apple.PosterKit.UseColorMatrixNightModeFilter"
+ "compressed %lu, declined %lu, already %lu, failed %lu"
+ "continuousTime"
+ "customizeSheet"
+ "deadline"
+ "extendedRenderSession"
+ "filters"
+ "filters.%@"
+ "filters.colorMatrix"
+ "filters.vibrantColorMatrix"
+ "hingeProgress"
+ "iPad19,1"
+ "iPad19,2"
+ "iPhone19,4"
+ "softlink:r:path:/System/Library/PrivateFrameworks/SpringBoardHome.framework/SpringBoardHome"
+ "stat failed"
+ "status"
+ "the clone is not the size the source was"
+ "the clone reports the right size but its last byte will not decode"
+ "the clone vanished"
+ "the clone would not open"
+ "v16@?0@\"NSNotification\"8"
+ "v24@?0Q8@\"NSError\"16"
+ "wakeRampInProgress"
- "%lu file(s)"
- "AFSC CompressFile rejected every path"
- "AFSC compressed %lu of %lu file(s) under %{public}@ (remainder left uncompressed): %{public}@"
- "Solarium"
- "SwiftUI"
- "[%{public}@/%p] writeManifest"
- "[%{public}@/%p] writeManifest failed to write to url: %{public}@"
- "[%{public}@/%p] writeManifest failed: %{public}@"
- "[%{public}@/%p] writeManifest finished"
- "com.apple.posteruifoundation.afsc-compression"
- "compressed %lu of %lu"
- "ipad"
```
