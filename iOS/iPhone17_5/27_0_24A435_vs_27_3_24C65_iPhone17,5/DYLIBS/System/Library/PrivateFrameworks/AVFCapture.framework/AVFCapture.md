## AVFCapture

> `/System/Library/PrivateFrameworks/AVFCapture.framework/AVFCapture`

```diff

-764.22.13.0.0
-  __TEXT.__text: 0x1454a8
-  __TEXT.__objc_methlist: 0x113cc
-  __TEXT.__const: 0xf02
-  __TEXT.__gcc_except_tab: 0x314c
-  __TEXT.__cstring: 0x2f009
-  __TEXT.__oslogstring: 0xa75e
+764.60.13.0.1
+  __TEXT.__text: 0x148d38
+  __TEXT.__objc_methlist: 0x11754
+  __TEXT.__const: 0xf42
+  __TEXT.__gcc_except_tab: 0x31ac
+  __TEXT.__cstring: 0x2fae9
+  __TEXT.__oslogstring: 0xb3be
   __TEXT.__dlopen_cstrs: 0x274
   __TEXT.__ustring: 0x54
   __TEXT.__swift5_typeref: 0xef

   __TEXT.__swift5_reflstr: 0x24
   __TEXT.__swift5_fieldmd: 0x50
   __TEXT.__swift5_types: 0x8
-  __TEXT.__unwind_info: 0x5768
+  __TEXT.__unwind_info: 0x5840
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x9458
-  __DATA_CONST.__objc_classlist: 0x6c8
+  __DATA_CONST.__const: 0x96b8
+  __DATA_CONST.__objc_classlist: 0x6d8
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0xb0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x91d8
+  __DATA_CONST.__objc_selrefs: 0x93a8
   __DATA_CONST.__objc_protorefs: 0x8
-  __DATA_CONST.__objc_superrefs: 0x5f0
-  __DATA_CONST.__objc_arraydata: 0x4a8
-  __DATA_CONST.__got: 0x2fa0
-  __AUTH_CONST.__const: 0xe10
-  __AUTH_CONST.__cfstring: 0x16be0
-  __AUTH_CONST.__objc_const: 0x1cac8
-  __AUTH_CONST.__objc_intobj: 0xb70
+  __DATA_CONST.__objc_superrefs: 0x600
+  __DATA_CONST.__objc_arraydata: 0x530
+  __DATA_CONST.__got: 0x2ff8
+  __AUTH_CONST.__const: 0xe70
+  __AUTH_CONST.__cfstring: 0x16f00
+  __AUTH_CONST.__objc_const: 0x1cf48
+  __AUTH_CONST.__objc_intobj: 0xba0
   __AUTH_CONST.__objc_doubleobj: 0x10
-  __AUTH_CONST.__objc_arrayobj: 0x3a8
+  __AUTH_CONST.__objc_arrayobj: 0x408
   __AUTH_CONST.__objc_floatobj: 0x20
-  __AUTH_CONST.__auth_got: 0x1170
-  __AUTH.__objc_data: 0x2910
-  __AUTH.__data: 0x28
-  __DATA.__objc_ivar: 0x1ec8
-  __DATA.__data: 0xe48
-  __DATA.__bss: 0x900
-  __DATA.__common: 0x1c0
-  __DATA_DIRTY.__objc_data: 0x1ae0
-  __DATA_DIRTY.__data: 0x178
+  __AUTH_CONST.__auth_got: 0x1188
+  __AUTH.__objc_data: 0xdb8
+  __DATA.__objc_ivar: 0x1f10
+  __DATA.__data: 0xe58
+  __DATA.__bss: 0x940
+  __DATA.__common: 0x1e0
+  __DATA_DIRTY.__objc_data: 0x36d8
+  __DATA_DIRTY.__data: 0x198
   __DATA_DIRTY.__bss: 0x4e8
   __DATA_DIRTY.__common: 0x160
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 7817
-  Symbols:   14430
-  CStrings:  4187
+  Functions: 7909
+  Symbols:   14579
+  CStrings:  4259
 
Symbols:
+ +[AVCaptureDevice moduleSealedStateForDeviceType:position:]
+ +[AVCapturePersonalPhotographerSessionFinishCoordinator inactivityTimeoutForSystemPressureState:]
+ +[AVCaptureProprietaryDefaultsSingleton migrateDefaultsFromAppBundleID:newAppBundleID:]
+ +[AVCaptureResolvedPhotoSettings resolvedSettingsWithUniqueID:photoDimensions:rawPhotoDimensions:previewDimensions:embeddedThumbnailDimensions:rawEmbeddedThumbnailDimensions:livePhotoMovieEnabled:livePhotoMovieDimensions:livePhotoAssetIdentifier:portraitEffectsMatteDimensions:hairSegmentationMatteDimensions:skinSegmentationMatteDimensions:teethSegmentationMatteDimensions:glassesSegmentationMatteDimensions:spatialOverCapturePhotoDimensions:turboModeEnabled:flashEnabled:redEyeReductionEnabled:HDREnabled:adjustedPhotoFiltersEnabled:EV0PhotoDeliveryEnabled:stillImageStabilizationEnabled:virtualDeviceFusionEnabled:squareCropEnabled:deferredPhotoProxyDimensions:photoProcessingTimeRange:contentAwareDistortionCorrectionEnabled:spatialPhotoCaptureEnabled:photoManifest:digitalFlashUserInterfaceHints:digitalFlashUserInterfaceRGBEstimate:captureBeforeResolvingSettingsEnabled:secureSigningPhotoCapturePhotoEnabled:personalPhotographerDuplicateInfo:]
+ +[AVMetadataDeviceProximityDetectionObject deviceProximityDetectionWithDeviceDictionary:input:time:]
+ +[AVMetadataLightSourceEstimationObject lightSourceEstimationWithDictionary:input:time:]
+ -[AVCaptureConnection _additionalContentRotationDegreesForV68ThirdPartyCompatibility]
+ -[AVCaptureConnection _setV68ThirdPartyCompatibilityVideoRotationAngle:]
+ -[AVCaptureConnection _supportsV68ThirdPartyCompatibilityRotation]
+ -[AVCaptureConnection _v68ThirdPartyCompatibilityRotationMode]
+ -[AVCaptureConnection _v68ThirdPartyCompatibilityVideoRotationAngle]
+ -[AVCaptureDevice enablePrivateFormats]
+ -[AVCaptureDevice isPerceptionThumbnailChannelCoexistenceEnabled]
+ -[AVCaptureDevice moduleSealedState]
+ -[AVCaptureDevice perceptionThumbnailChannelCoexistenceSupported]
+ -[AVCaptureDevice setPerceptionThumbnailChannelCoexistenceEnabled:]
+ -[AVCaptureDevice supportedMetadataIdentifiersForPerceptionThumbnailChannel]
+ -[AVCaptureDeviceFormat isPerceptionThumbnailChannelCoexistenceSupported]
+ -[AVCaptureDeviceRotationCoordinator _handleDevicePrimaryDisplayRegionDidChangeNotification:]
+ -[AVCaptureDeviceRotationCoordinator _initWithDevice:previewLayer:suppliesVideoRotationAngleForHorizonLevelPreviewWithoutPreviewLayer:]
+ -[AVCaptureDeviceRotationCoordinator _initWithDeviceWithoutPreviewLayer:]
+ -[AVCaptureFaceIDConfiguration matchOperationTrigger]
+ -[AVCaptureFaceIDConfiguration matchSequenceType]
+ -[AVCaptureFaceIDConfiguration setMatchOperationTrigger:]
+ -[AVCaptureFaceIDConfiguration setMatchSequenceType:]
+ -[AVCaptureFigVideoDevice enablePrivateFormats]
+ -[AVCaptureFigVideoDevice isPerceptionThumbnailChannelCoexistenceEnabled]
+ -[AVCaptureFigVideoDevice moduleSealedState]
+ -[AVCaptureFigVideoDevice perceptionThumbnailChannelCoexistenceSupported]
+ -[AVCaptureFigVideoDevice setPerceptionThumbnailChannelCoexistenceEnabled:]
+ -[AVCaptureFigVideoDevice supportedMetadataIdentifiersForPerceptionThumbnailChannel]
+ -[AVCaptureMetadataOutput _metadataIdentifiersForPerceptionThumbnailChannel]
+ -[AVCaptureMetadataOutput deviceProximityDetectionDeviceTypes]
+ -[AVCaptureMetadataOutput deviceProximityDetectionTargetFrameRate]
+ -[AVCaptureMetadataOutput lightSourceEstimationAmbientLuminance]
+ -[AVCaptureMetadataOutput lightSourceEstimationTargetFrameRate]
+ -[AVCaptureMetadataOutput metadataObjectTypesForPerceptionThumbnailChannel]
+ -[AVCaptureMetadataOutput perceptionTestModeEnabled]
+ -[AVCaptureMetadataOutput setDeviceProximityDetectionDeviceTypes:]
+ -[AVCaptureMetadataOutput setLightSourceEstimationAmbientLuminance:]
+ -[AVCaptureMetadataOutput setMetadataObjectTypesForPerceptionThumbnailChannel:]
+ -[AVCaptureMetadataOutput setPerceptionTestModeEnabled:]
+ -[AVCaptureMetadataOutput supportedMetadataObjectTypesForPerceptionThumbnailChannel]
+ -[AVCaptureMovieFileOutput _updateConstituentDeviceSwitchingBehaviorForSourceDevice:]
+ -[AVCapturePersonalPhotographerSessionFinishCoordinator finishWithRequest:expectedSettingsIDs:error:]
+ -[AVCapturePersonalPhotographerSessionFinishCoordinator initWithInactivityTimeout:completionHandler:]
+ -[AVCapturePersonalPhotographerSessionFinishCoordinator recordStillComplete]
+ -[AVCapturePersonalPhotographerSessionResults _isPhotoRegisteredWithSettingsIDNumber:]
+ -[AVCapturePersonalPhotographerSessionResults _timestampsForSettingsIDs:]
+ -[AVCapturePersonalPhotographerSessionResults isPhotoRegisteredForDeletionWithSettingsID:]
+ -[AVCapturePersonalPhotographerSessionResults isPhotoRegisteredWithSettingsID:]
+ -[AVCapturePersonalPhotographerSessionResults registerPhotoSettingsIDForDeletion:]
+ -[AVCapturePersonalPhotographerSessionResults registerPhotoTimestamp:forSettingsID:]
+ -[AVCapturePersonalPhotographerSessionResults registerPhotoWithSettingsID:]
+ -[AVCapturePersonalPhotographerSessionResults systemRecommendedPhotosToDeleteBySettingsID]
+ -[AVCapturePersonalPhotographerSessionResults systemRecommendedPhotosToSaveBySettingsID]
+ -[AVCaptureProprietaryDefaultsSingleton migrateDefaultsFromAppBundleID:newAppBundleID:]
+ -[AVCaptureResolvedPhotoSettings _initWithUniqueID:photoDimensions:rawPhotoDimensions:previewDimensions:embeddedThumbnailDimensions:rawEmbeddedThumbnailDimensions:livePhotoMovieEnabled:livePhotoMovieDimensions:livePhotoAssetIdentifier:portraitEffectsMatteDimensions:hairSegmentationMatteDimensions:skinSegmentationMatteDimensions:teethSegmentationMatteDimensions:glassesSegmentationMatteDimensions:spatialOverCapturePhotoDimensions:turboModeEnabled:flashEnabled:redEyeReductionEnabled:HDREnabled:adjustedPhotoFiltersEnabled:EV0PhotoDeliveryEnabled:stillImageStabilizationEnabled:virtualDeviceFusionEnabled:squareCropEnabled:deferredPhotoProxyDimensions:photoProcessingTimeRange:contentAwareDistortionCorrectionEnabled:spatialPhotoCaptureEnabled:photoManifest:digitalFlashUserInterfaceHints:digitalFlashUserInterfaceRGBEstimate:captureBeforeResolvingSettingsEnabled:secureSigningPhotoCapturePhotoEnabled:personalPhotographerDuplicateInfo:]
+ -[AVCaptureResolvedPhotoSettings personalPhotographerDuplicateInfo]
+ -[AVCaptureSession _setUpAndUpdateV68ThirdPartyCompatibilityRotationAsynchronouslyIfNeededForDevice:]
+ -[AVCaptureSession _setUpV68ThirdPartyCompatibilityRotationCoordinatorForDevice:]
+ -[AVCaptureSession _tearDownV68ThirdPartyCompatibilityRotationCoordinatorIfUnusedForDeviceUniqueID:]
+ -[AVCaptureSession _updateRingLightSupportedAndUnavailableReasons]
+ -[AVCaptureSession _updateV68ThirdPartyCompatibilityRotationForAllConnections]
+ -[AVCaptureSession _v68ThirdPartyCompatibilityRotationIsNeededForDeviceUniqueID:]
+ -[AVMetadataDeviceProximityDetectionObject confidence]
+ -[AVMetadataDeviceProximityDetectionObject copyWithZone:]
+ -[AVMetadataDeviceProximityDetectionObject description]
+ -[AVMetadataDeviceProximityDetectionObject deviceID]
+ -[AVMetadataDeviceProximityDetectionObject deviceType]
+ -[AVMetadataDeviceProximityDetectionObject initDerivedMetadataObjectFromMetadataObject:withTransform:isVideoMirrored:rollAdjustment:]
+ -[AVMetadataDeviceProximityDetectionObject initWithDeviceDictionary:sourceCaptureInput:time:]
+ -[AVMetadataDeviceProximityDetectionObject pose]
+ -[AVMetadataFaceObject hasLookingAtCameraConfidence]
+ -[AVMetadataFaceObject lookingAtCameraConfidence]
+ -[AVMetadataFaceObjectInternal hasLookingAtCameraConfidence]
+ -[AVMetadataFaceObjectInternal lookingAtCameraConfidence]
+ -[AVMetadataFaceObjectInternal setHasLookingAtCameraConfidence:]
+ -[AVMetadataFaceObjectInternal setLookingAtCameraConfidence:]
+ -[AVMetadataLightSourceEstimationObject copyWithZone:]
+ -[AVMetadataLightSourceEstimationObject dealloc]
+ -[AVMetadataLightSourceEstimationObject description]
+ -[AVMetadataLightSourceEstimationObject initDerivedMetadataObjectFromMetadataObject:withTransform:isVideoMirrored:rollAdjustment:]
+ -[AVMetadataLightSourceEstimationObject initWithLightSourceEstimationDictionary:sourceCaptureInput:time:]
+ -[AVMetadataLightSourceEstimationObject payload]
+ -[AVMetadataObject sentToPerceptionThumbnailChannel]
+ -[AVMetadataObjectInternal sentToPerceptionThumbnailChannel]
+ -[AVMetadataObjectInternal setSentToPerceptionThumbnailChannel:]
+ GCC_except_table101
+ GCC_except_table1035
+ GCC_except_table1041
+ GCC_except_table1049
+ GCC_except_table1059
+ GCC_except_table143
+ GCC_except_table145
+ GCC_except_table146
+ GCC_except_table151
+ GCC_except_table152
+ GCC_except_table157
+ GCC_except_table162
+ GCC_except_table164
+ GCC_except_table171
+ GCC_except_table175
+ GCC_except_table176
+ GCC_except_table179
+ GCC_except_table184
+ GCC_except_table186
+ GCC_except_table194
+ GCC_except_table195
+ GCC_except_table197
+ GCC_except_table199
+ GCC_except_table209
+ GCC_except_table212
+ GCC_except_table214
+ GCC_except_table219
+ GCC_except_table221
+ GCC_except_table223
+ GCC_except_table226
+ GCC_except_table231
+ GCC_except_table232
+ GCC_except_table236
+ GCC_except_table242
+ GCC_except_table247
+ GCC_except_table248
+ GCC_except_table256
+ GCC_except_table271
+ GCC_except_table286
+ GCC_except_table295
+ GCC_except_table307
+ GCC_except_table312
+ GCC_except_table321
+ GCC_except_table324
+ GCC_except_table357
+ GCC_except_table361
+ GCC_except_table364
+ GCC_except_table368
+ GCC_except_table377
+ GCC_except_table381
+ GCC_except_table391
+ GCC_except_table400
+ GCC_except_table409
+ GCC_except_table430
+ GCC_except_table441
+ GCC_except_table443
+ GCC_except_table445
+ GCC_except_table454
+ GCC_except_table470
+ GCC_except_table493
+ GCC_except_table503
+ GCC_except_table515
+ GCC_except_table535
+ GCC_except_table538
+ GCC_except_table55
+ GCC_except_table564
+ GCC_except_table568
+ GCC_except_table581
+ GCC_except_table589
+ GCC_except_table6
+ GCC_except_table603
+ GCC_except_table608
+ GCC_except_table615
+ GCC_except_table622
+ GCC_except_table632
+ GCC_except_table646
+ GCC_except_table669
+ GCC_except_table680
+ GCC_except_table690
+ GCC_except_table704
+ GCC_except_table714
+ GCC_except_table726
+ GCC_except_table745
+ GCC_except_table766
+ GCC_except_table769
+ GCC_except_table812
+ GCC_except_table814
+ GCC_except_table816
+ GCC_except_table818
+ GCC_except_table859
+ GCC_except_table861
+ GCC_except_table867
+ GCC_except_table869
+ GCC_except_table912
+ GCC_except_table916
+ GCC_except_table983
+ GCC_except_table985
+ GCC_except_table987
+ GCC_except_table989
+ _AVCaptureClientHasEntitlement.checkDisableContinuityCameraHostOnceToken
+ _AVCaptureClientHasEntitlement.checkMigrateDefaultsOnceToken
+ _AVCaptureClientHasEntitlement.disableContinuityCameraHostAllowed
+ _AVCaptureClientHasEntitlement.migrateDefaults
+ _AVCaptureClientIsSafariWebContentVariant
+ _AVCaptureDevicePrimaryDisplayRegionDidChangeNotification
+ _AVCaptureDeviceTypeBuiltInInnerUltraWideCamera
+ _AVCaptureDeviceTypeBuiltInOuterUltraWideCamera
+ _AVCaptureEntitlementProprietaryDefaultsMigration
+ _AVCaptureEntitlementToggleContinuityCaptureEnablement
+ _AVCaptureSessionVideoInputDevicePerceptionThumbnailChannelCoexistenceEnabledChangedContext
+ _AVCaptureV68ThirdPartyCompatibilityEnabled
+ _AVCaptureV68ThirdPartyCompatibilityEnabled.sAnswer
+ _AVCaptureV68ThirdPartyCompatibilityEnabled.sOnceToken
+ _AVCaptureV68ThirdPartyCompatibilityShouldRotateVDO
+ _AVCaptureV68ThirdPartyCompatibilityShouldRotateVDO.sAnswer
+ _AVCaptureV68ThirdPartyCompatibilityShouldRotateVDO.sOnceToken
+ _AVControlCenterVideoEffectsRingLightOnboardingTipSignalPreferenceKey
+ _AVMetadataObjectTypeDeviceProximityDetection
+ _AVMetadataObjectTypeLightSourceEstimation
+ _CFPreferencesCopyAppValue
+ _CMTimeCopyDescription
+ _FigCaptureProprietaryDefaultsRingLightOnboardingTipSignalKey
+ _FigCaptureSkipTTR
+ _FigCaptureSourceRemoteGetPersonalizationStateForPosition
+ _J510_J511
+ _OBJC_CLASS_$_AVMetadataDeviceProximityDetectionObject
+ _OBJC_CLASS_$_AVMetadataLightSourceEstimationObject
+ _OBJC_IVAR_$_AVCaptureConnectionInternal.v68CompatibilityCoordinatorAngle
+ _OBJC_IVAR_$_AVCaptureConnectionInternal.v68CompatibilityEnabledForConnection
+ _OBJC_IVAR_$_AVCaptureDeviceRotationCoordinator._suppliesVideoRotationAngleForHorizonLevelPreviewWithoutPreviewLayer
+ _OBJC_IVAR_$_AVCaptureFaceIDConfiguration._matchOperationTrigger
+ _OBJC_IVAR_$_AVCaptureFaceIDConfiguration._matchSequenceType
+ _OBJC_IVAR_$_AVCaptureFigVideoDevice._perceptionThumbnailChannelCoexistenceEnabled
+ _OBJC_IVAR_$_AVCaptureFigVideoDevice._perceptionThumbnailChannelCoexistenceSupported
+ _OBJC_IVAR_$_AVCaptureFigVideoDevice._privateFormatsEnabled
+ _OBJC_IVAR_$_AVCaptureMetadataOutputInternal.deviceProximityDetectionDeviceTypes
+ _OBJC_IVAR_$_AVCaptureMetadataOutputInternal.lightSourceEstimationAmbientLuminance
+ _OBJC_IVAR_$_AVCaptureMetadataOutputInternal.metadataObjectTypesForPerceptionThumbnailChannel
+ _OBJC_IVAR_$_AVCaptureMetadataOutputInternal.perceptionTestModeEnabled
+ _OBJC_IVAR_$_AVCaptureMovieFileOutputInternal.deviceExposesOmahaConstituentDevices
+ _OBJC_IVAR_$_AVCaptureMovieFileOutputInternal.deviceIsBravoVariant
+ _OBJC_IVAR_$_AVCapturePersonalPhotographerSessionFinishCoordinator._expectedSetOfSettingsIDsCommitted
+ _OBJC_IVAR_$_AVCapturePersonalPhotographerSessionResults._capturedSettingsIDs
+ _OBJC_IVAR_$_AVCapturePersonalPhotographerSessionResults._systemRecommendedPhotosToDeleteBySettingsID
+ _OBJC_IVAR_$_AVCapturePersonalPhotographerSessionResults._systemRecommendedPhotosToSaveBySettingsID
+ _OBJC_IVAR_$_AVCapturePersonalPhotographerSessionResults._timestampsBySettingsID
+ _OBJC_IVAR_$_AVCaptureResolvedPhotoSettingsInternal.personalPhotographerDuplicateInfo
+ _OBJC_IVAR_$_AVCaptureSessionInternal.thirdPartyCompatibilityRotationCoordinatorsByDeviceUniqueID
+ _OBJC_IVAR_$_AVControlCenterModuleState._isOptedInForRingLight
+ _OBJC_IVAR_$_AVMetadataDeviceProximityDetectionObject._confidence
+ _OBJC_IVAR_$_AVMetadataDeviceProximityDetectionObject._deviceID
+ _OBJC_IVAR_$_AVMetadataDeviceProximityDetectionObject._deviceType
+ _OBJC_IVAR_$_AVMetadataDeviceProximityDetectionObject._pose
+ _OBJC_IVAR_$_AVMetadataFaceObjectInternal._hasLookingAtCameraConfidence
+ _OBJC_IVAR_$_AVMetadataFaceObjectInternal._lookingAtCameraConfidence
+ _OBJC_IVAR_$_AVMetadataLightSourceEstimationObject._payload
+ _OBJC_IVAR_$_AVMetadataObjectInternal._sentToPerceptionThumbnailChannel
+ _OBJC_METACLASS_$_AVMetadataDeviceProximityDetectionObject
+ _OBJC_METACLASS_$_AVMetadataLightSourceEstimationObject
+ _OUTLINED_FUNCTION_129
+ _OUTLINED_FUNCTION_130
+ _OUTLINED_FUNCTION_131
+ _OUTLINED_FUNCTION_132
+ _OUTLINED_FUNCTION_133
+ _OUTLINED_FUNCTION_134
+ _OUTLINED_FUNCTION_135
+ __OBJC_$_CLASS_METHODS_AVMetadataDeviceProximityDetectionObject
+ __OBJC_$_CLASS_METHODS_AVMetadataLightSourceEstimationObject
+ __OBJC_$_INSTANCE_METHODS_AVMetadataDeviceProximityDetectionObject
+ __OBJC_$_INSTANCE_METHODS_AVMetadataLightSourceEstimationObject
+ __OBJC_$_INSTANCE_VARIABLES_AVMetadataDeviceProximityDetectionObject
+ __OBJC_$_INSTANCE_VARIABLES_AVMetadataLightSourceEstimationObject
+ __OBJC_$_PROP_LIST_AVMetadataDeviceProximityDetectionObject
+ __OBJC_$_PROP_LIST_AVMetadataLightSourceEstimationObject
+ __OBJC_CLASS_PROTOCOLS_$_AVMetadataDeviceProximityDetectionObject
+ __OBJC_CLASS_PROTOCOLS_$_AVMetadataLightSourceEstimationObject
+ __OBJC_CLASS_RO_$_AVMetadataDeviceProximityDetectionObject
+ __OBJC_CLASS_RO_$_AVMetadataLightSourceEstimationObject
+ __OBJC_METACLASS_RO_$_AVMetadataDeviceProximityDetectionObject
+ __OBJC_METACLASS_RO_$_AVMetadataLightSourceEstimationObject
+ ___100-[AVCaptureSession _tearDownV68ThirdPartyCompatibilityRotationCoordinatorIfUnusedForDeviceUniqueID:]_block_invoke
+ ___101-[AVCapturePersonalPhotographerSessionFinishCoordinator initWithInactivityTimeout:completionHandler:]_block_invoke
+ ___101-[AVCaptureSession _setUpAndUpdateV68ThirdPartyCompatibilityRotationAsynchronouslyIfNeededForDevice:]_block_invoke
+ ___102-[AVCaptureFigVideoDevice _setActiveFormat:resetVideoZoomFactorAndMinMaxFrameDurations:sessionPreset:]_block_invoke_28
+ ___135-[AVCaptureDeviceRotationCoordinator _initWithDevice:previewLayer:suppliesVideoRotationAngleForHorizonLevelPreviewWithoutPreviewLayer:]_block_invoke
+ ___135-[AVCaptureDeviceRotationCoordinator _initWithDevice:previewLayer:suppliesVideoRotationAngleForHorizonLevelPreviewWithoutPreviewLayer:]_block_invoke_2
+ ___135-[AVCaptureDeviceRotationCoordinator _initWithDevice:previewLayer:suppliesVideoRotationAngleForHorizonLevelPreviewWithoutPreviewLayer:]_block_invoke_3
+ ___135-[AVCaptureDeviceRotationCoordinator _initWithDevice:previewLayer:suppliesVideoRotationAngleForHorizonLevelPreviewWithoutPreviewLayer:]_block_invoke_4
+ ___135-[AVCaptureDeviceRotationCoordinator _initWithDevice:previewLayer:suppliesVideoRotationAngleForHorizonLevelPreviewWithoutPreviewLayer:]_block_invoke_5
+ ___34-[AVCaptureFigVideoDevice formats]_block_invoke
+ ___47-[AVCaptureFigVideoDevice enablePrivateFormats]_block_invoke
+ ___73-[AVCaptureFigVideoDevice isPerceptionThumbnailChannelCoexistenceEnabled]_block_invoke
+ ___73-[AVControlCenterModuleState _proprietaryDefaultChanged:keyPath:context:]_block_invoke_2
+ ___75-[AVCaptureFigVideoDevice setPerceptionThumbnailChannelCoexistenceEnabled:]_block_invoke
+ ___78-[AVCaptureDeviceRotationCoordinator _handleDeviceAngleDidChangeNotification:]_block_invoke
+ ___87-[AVCaptureProprietaryDefaultsSingleton migrateDefaultsFromAppBundleID:newAppBundleID:]_block_invoke
+ ___93-[AVCaptureDeviceRotationCoordinator _handleDevicePrimaryDisplayRegionDidChangeNotification:]_block_invoke
+ ___AVCaptureV68ThirdPartyCompatibilityEnabled_block_invoke
+ ___AVCaptureV68ThirdPartyCompatibilityShouldRotateVDO_block_invoke
+ ____personalizationStateForPosition_block_invoke
+ ___block_descriptor_40_e8_32o_e232_v20?0i8^{FigRemoteOperation=iiQ^{__CFString}(?={?=^{__CFDictionary}^{__CFDictionary}}{?=^v^{__IOSurface}^{__IOSurface}}{?=^{opaqueCMSampleBuffer}Q^{__CFArray}}{?=^{opaqueCMFormatDescription}}{?=q^{opaqueCMFormatDescription}^IQ})}12ls32l8
+ ___block_descriptor_48_e8_32o40w_e232_v20?0i8^{FigRemoteOperation=iiQ^{__CFString}(?={?=^{__CFDictionary}^{__CFDictionary}}{?=^v^{__IOSurface}^{__IOSurface}}{?=^{opaqueCMSampleBuffer}Q^{__CFArray}}{?=^{opaqueCMFormatDescription}}{?=q^{opaqueCMFormatDescription}^IQ})}12ls32l8w40l8
+ ___block_descriptor_537_e8_32o40o48o56r64r72r80r88r96r104r112r120r128r136r144r152r160r168r176r184r192r200r208r216r224r232r240r248r256r264r272r280r288r296r304r312r320r328r336r344r352r360r368r376r384r392r400r408r416r424r432r440r448r456r464r472r480r488r496r504r512r520r528r_e5_v8?0ls32l8s40l8r56l8r64l8r72l8r80l8r88l8r96l8r104l8r112l8r120l8r128l8r136l8r144l8r152l8r160l8r168l8r176l8r184l8r192l8r200l8s48l8r208l8r216l8r224l8r232l8r240l8r248l8r256l8r264l8r272l8r280l8r288l8r296l8r304l8r312l8r320l8r328l8r336l8r344l8r352l8r360l8r368l8r376l8r384l8r392l8r400l8r408l8r416l8r424l8r432l8r440l8r448l8r456l8r464l8r472l8r480l8r488l8r496l8r504l8r512l8r520l8r528l8
+ ___block_descriptor_64_e8_32o40o48o56r_e5_v8?0ls32l8r56l8s40l8s48l8
+ __personalizationStateForPosition.sPersonalizationStatesByPosition
+ __personalizationStateForPosition.sPersonalizationStatesByPositionOnceToken
+ _avccm_shouldBeShownBundleIDForBundleID
+ _fvd_clampFrameDuration
+ _gAVCapturePersonalPhotographerSessionResultsTrace
+ _kFigCaptureSampleBufferAttachmentKey_DeviceProximityDetection
+ _kFigCaptureSampleBufferAttachmentKey_LightSourceEstimation
+ _kFigCaptureSessionDidFinishPersonalPhotographerSessionCaptureKey_PresentationTimestamp
+ _kFigCaptureSessionDidFinishPersonalPhotographerSessionCaptureKey_SettingsID
+ _kFigCaptureSessionWillBeginCaptureNotificationPayloadKey_PersonalPhotographerDuplicateInfo
+ _kFigCaptureStreamDetectedObjectKey_SentToPerceptionThumbnailChannel
+ _kFigCaptureStreamMetadata_LookingAtCameraConfidenceLevel
+ _kFigCaptureStreamSecureDetectedProximityDeviceKey_ConfidenceLevel
+ _kFigCaptureStreamSecureDetectedProximityDeviceKey_DeviceID
+ _kFigCaptureStreamSecureDetectedProximityDeviceKey_DeviceType
+ _kFigCaptureStreamSecureDetectedProximityDeviceKey_PoseMatrix
+ _kFigCaptureStreamSecureDetectedProximityDevicesKey_DevicesArray
+ _kFigCaptureStreamSecureFaceIDConfigurationKey_MatchOperationTrigger
+ _kFigCaptureStreamSecureFaceIDConfigurationKey_MatchSequenceType
- +[AVCaptureResolvedPhotoSettings resolvedSettingsWithUniqueID:photoDimensions:rawPhotoDimensions:previewDimensions:embeddedThumbnailDimensions:rawEmbeddedThumbnailDimensions:livePhotoMovieEnabled:livePhotoMovieDimensions:livePhotoAssetIdentifier:portraitEffectsMatteDimensions:hairSegmentationMatteDimensions:skinSegmentationMatteDimensions:teethSegmentationMatteDimensions:glassesSegmentationMatteDimensions:spatialOverCapturePhotoDimensions:turboModeEnabled:flashEnabled:redEyeReductionEnabled:HDREnabled:adjustedPhotoFiltersEnabled:EV0PhotoDeliveryEnabled:stillImageStabilizationEnabled:virtualDeviceFusionEnabled:squareCropEnabled:deferredPhotoProxyDimensions:photoProcessingTimeRange:contentAwareDistortionCorrectionEnabled:spatialPhotoCaptureEnabled:photoManifest:digitalFlashUserInterfaceHints:digitalFlashUserInterfaceRGBEstimate:captureBeforeResolvingSettingsEnabled:secureSigningPhotoCapturePhotoEnabled:]
- -[AVCaptureInputPort _updateRingLightSupportedWithDevice:]
- -[AVCaptureInputPort _updateRingLightUnavailableReasonsWithDevice:deviceInput:]
- -[AVCaptureMovieFileOutput _updateBravoCameraSelectionBehaviorForSourceDevice:]
- -[AVCapturePersonalPhotographerSessionFinishCoordinator _addExpectedTimestamp:]
- -[AVCapturePersonalPhotographerSessionFinishCoordinator finishWithRequest:expectedTimestamps:error:]
- -[AVCapturePersonalPhotographerSessionFinishCoordinator initWithCompletionHandler:]
- -[AVCapturePersonalPhotographerSessionFinishCoordinator recordStillCompleteForSettingsID:timestamp:]
- -[AVCapturePersonalPhotographerSessionResults _isPhotoRegisteredWithTimestampNSValue:]
- -[AVCapturePersonalPhotographerSessionResults isPhotoRegisteredForDeletionWithTimestamp:]
- -[AVCapturePersonalPhotographerSessionResults isPhotoRegisteredWithTimestamp:]
- -[AVCapturePersonalPhotographerSessionResults registerPhotoCapturedWithTimestamp:]
- -[AVCapturePersonalPhotographerSessionResults registerPhotoTimestampForDeletion:]
- -[AVCaptureResolvedPhotoSettings _initWithUniqueID:photoDimensions:rawPhotoDimensions:previewDimensions:embeddedThumbnailDimensions:rawEmbeddedThumbnailDimensions:livePhotoMovieEnabled:livePhotoMovieDimensions:livePhotoAssetIdentifier:portraitEffectsMatteDimensions:hairSegmentationMatteDimensions:skinSegmentationMatteDimensions:teethSegmentationMatteDimensions:glassesSegmentationMatteDimensions:spatialOverCapturePhotoDimensions:turboModeEnabled:flashEnabled:redEyeReductionEnabled:HDREnabled:adjustedPhotoFiltersEnabled:EV0PhotoDeliveryEnabled:stillImageStabilizationEnabled:virtualDeviceFusionEnabled:squareCropEnabled:deferredPhotoProxyDimensions:photoProcessingTimeRange:contentAwareDistortionCorrectionEnabled:spatialPhotoCaptureEnabled:photoManifest:digitalFlashUserInterfaceHints:digitalFlashUserInterfaceRGBEstimate:captureBeforeResolvingSettingsEnabled:secureSigningPhotoCapturePhotoEnabled:]
- -[AVControlCenterModuleState ringLightAutoColorEnabled]
- -[AVControlCenterModuleState ringLightRecommendedColor]
- -[AVControlCenterModuleState setRingLightAutoColorEnabled:]
- GCC_except_table100
- GCC_except_table1023
- GCC_except_table1029
- GCC_except_table1037
- GCC_except_table1047
- GCC_except_table112
- GCC_except_table131
- GCC_except_table133
- GCC_except_table136
- GCC_except_table141
- GCC_except_table148
- GCC_except_table149
- GCC_except_table150
- GCC_except_table159
- GCC_except_table160
- GCC_except_table161
- GCC_except_table165
- GCC_except_table167
- GCC_except_table169
- GCC_except_table170
- GCC_except_table180
- GCC_except_table182
- GCC_except_table187
- GCC_except_table191
- GCC_except_table2
- GCC_except_table205
- GCC_except_table206
- GCC_except_table211
- GCC_except_table215
- GCC_except_table217
- GCC_except_table218
- GCC_except_table220
- GCC_except_table224
- GCC_except_table229
- GCC_except_table230
- GCC_except_table233
- GCC_except_table234
- GCC_except_table239
- GCC_except_table240
- GCC_except_table250
- GCC_except_table265
- GCC_except_table274
- GCC_except_table289
- GCC_except_table30
- GCC_except_table306
- GCC_except_table309
- GCC_except_table318
- GCC_except_table339
- GCC_except_table350
- GCC_except_table355
- GCC_except_table358
- GCC_except_table362
- GCC_except_table369
- GCC_except_table371
- GCC_except_table385
- GCC_except_table388
- GCC_except_table403
- GCC_except_table424
- GCC_except_table435
- GCC_except_table437
- GCC_except_table439
- GCC_except_table448
- GCC_except_table464
- GCC_except_table487
- GCC_except_table497
- GCC_except_table509
- GCC_except_table52
- GCC_except_table529
- GCC_except_table532
- GCC_except_table557
- GCC_except_table558
- GCC_except_table562
- GCC_except_table575
- GCC_except_table583
- GCC_except_table591
- GCC_except_table602
- GCC_except_table609
- GCC_except_table616
- GCC_except_table626
- GCC_except_table640
- GCC_except_table663
- GCC_except_table674
- GCC_except_table684
- GCC_except_table698
- GCC_except_table708
- GCC_except_table720
- GCC_except_table739
- GCC_except_table760
- GCC_except_table763
- GCC_except_table800
- GCC_except_table802
- GCC_except_table804
- GCC_except_table806
- GCC_except_table833
- GCC_except_table847
- GCC_except_table849
- GCC_except_table855
- GCC_except_table900
- GCC_except_table904
- GCC_except_table971
- GCC_except_table973
- GCC_except_table975
- GCC_except_table977
- _AVCaptureSessionVideoInputDeviceVideoZoomFactorChangedContext
- _AVControlCenterVideoEffectsModuleGetDisplayRingLightColorForBundleID
- _AVControlCenterVideoEffectsModuleGetDisplayRingLightRecommendedNitsFloorForBundleID
- _AVControlCenterVideoEffectsModuleGetRingLightColorRecommendationEnabledForBundleID
- _AVControlCenterVideoEffectsModuleSetDisplayRingLightColorForBundleID
- _AVControlCenterVideoEffectsModuleSetRingLightColorRecommendationEnabledForBundleID
- _AVControlCenterVideoEffectsRingLightAutoColorEnabledPreferenceKey
- _AVControlCenterVideoEffectsRingLightBiasPreferenceKey
- _AVControlCenterVideoEffectsRingLightRecommendedColorPreferenceKey
- _FigCaptureProprietaryDefaultsRingLightAutoColorEnabledKey
- _FigCaptureProprietaryDefaultsRingLightBiasKey
- _FigCaptureProprietaryDefaultsRingLightRecommendedColorKey
- _FigCaptureRingLightAutoColorEnabledDefault
- _FigCaptureRingLightBiasDefault
- _FigCaptureRingLightRecommendedColorDefault
- _FigCaptureShaderPreloadingInProgress
- _OBJC_IVAR_$_AVCapturePersonalPhotographerSessionFinishCoordinator._expectedSetOfTimestampsCommitted
- _OBJC_IVAR_$_AVCapturePersonalPhotographerSessionFinishCoordinator._settingsIDByTimestamp
- _OBJC_IVAR_$_AVCapturePersonalPhotographerSessionFinishCoordinator._unmappedExpectedTimestamps
- _OBJC_IVAR_$_AVCapturePersonalPhotographerSessionResults._capturedPhotos
- _OBJC_IVAR_$_AVCapturePersonalPhotographerSessionResults._systemRecommendedPhotosToDeleteByTimestamp
- _OBJC_IVAR_$_AVCapturePersonalPhotographerSessionResults._systemRecommendedPhotosToSaveByTimestamp
- _OBJC_IVAR_$_AVControlCenterModuleState._ringLightAutoColorEnabled
- _OBJC_IVAR_$_AVControlCenterModuleState._ringLightAutoColorEnabledKey
- _OBJC_IVAR_$_AVControlCenterModuleState._ringLightBias
- _OBJC_IVAR_$_AVControlCenterModuleState._ringLightBiasKey
- _OBJC_IVAR_$_AVControlCenterModuleState._ringLightRecommendedColor
- _OBJC_IVAR_$_AVControlCenterModuleState._ringLightRecommendedColorKey
- ___64-[AVControlCenterModuleState installProprietaryDefaultsHandlers]_block_invoke_39
- ___64-[AVControlCenterModuleState installProprietaryDefaultsHandlers]_block_invoke_40
- ___64-[AVControlCenterModuleState installProprietaryDefaultsHandlers]_block_invoke_41
- ___66-[AVCaptureDeviceRotationCoordinator initWithDevice:previewLayer:]_block_invoke
- ___66-[AVCaptureDeviceRotationCoordinator initWithDevice:previewLayer:]_block_invoke_2
- ___66-[AVCaptureDeviceRotationCoordinator initWithDevice:previewLayer:]_block_invoke_3
- ___66-[AVCaptureDeviceRotationCoordinator initWithDevice:previewLayer:]_block_invoke_4
- ___66-[AVCaptureDeviceRotationCoordinator initWithDevice:previewLayer:]_block_invoke_5
- ___67-[AVCaptureFigVideoDevice setExposureTargetBias:completionHandler:]_block_invoke_2
- ___83-[AVCapturePersonalPhotographerSessionFinishCoordinator initWithCompletionHandler:]_block_invoke
- ___block_descriptor_40_e8_32o_e229_v20?0i8^{FigRemoteOperation=iiQ^{__CFString}(?={?=^{__CFDictionary}^{__CFDictionary}}{?=^v^{__IOSurface}^{__IOSurface}}{?=^{opaqueCMSampleBuffer}Q^{__CFArray}}{?=^{opaqueCMFormatDescription}}{?=q^{opaqueCMFormatDescription}})}12ls32l8
- ___block_descriptor_48_e8_32o40w_e229_v20?0i8^{FigRemoteOperation=iiQ^{__CFString}(?={?=^{__CFDictionary}^{__CFDictionary}}{?=^v^{__IOSurface}^{__IOSurface}}{?=^{opaqueCMSampleBuffer}Q^{__CFArray}}{?=^{opaqueCMFormatDescription}}{?=q^{opaqueCMFormatDescription}})}12ls32l8w40l8
- ___block_descriptor_521_e8_32o40o48o56r64r72r80r88r96r104r112r120r128r136r144r152r160r168r176r184r192r200r208r216r224r232r240r248r256r264r272r280r288r296r304r312r320r328r336r344r352r360r368r376r384r392r400r408r416r424r432r440r448r456r464r472r480r488r496r504r512r_e5_v8?0ls32l8s40l8r56l8r64l8r72l8r80l8r88l8r96l8r104l8r112l8r120l8r128l8r136l8r144l8r152l8r160l8r168l8r176l8r184l8r192l8r200l8s48l8r208l8r216l8r224l8r232l8r240l8r248l8r256l8r264l8r272l8r280l8r288l8r296l8r304l8r312l8r320l8r328l8r336l8r344l8r352l8r360l8r368l8r376l8r384l8r392l8r400l8r408l8r416l8r424l8r432l8r440l8r448l8r456l8r464l8r472l8r480l8r488l8r496l8r504l8r512l8
- ___block_descriptor_53_e8_32o40r_e5_v8?0ls32l8r40l8
CStrings:
+ "%@: %p deviceID: %d, confidence: %f, deviceType: %d"
+ ", expected: %lu"
+ ", sentToPerceptionThumbnailChannel=%d"
+ "-[AVCaptureConnection _setV68ThirdPartyCompatibilityVideoRotationAngle:]"
+ "-[AVCaptureConnection _setVideoRotationAngle:]"
+ "-[AVCaptureFigVideoDevice _drainManualControlRequestQueue:]"
+ "-[AVCaptureFigVideoDevice _handleManualControlCompletionForRequestQueue:withPayload:]"
+ "-[AVCaptureFigVideoDevice _setExposureWithMode:duration:ISO:lensAperture:requestID:newMaxFrameDuration:]"
+ "-[AVCaptureFigVideoDevice _setFocusWithMode:lensPosition:requestID:]"
+ "-[AVCaptureFigVideoDevice _setWhiteBalanceWithMode:whiteBalanceGains:requestID:featuresEnabled:]"
+ "-[AVCaptureFigVideoDevice setExposureTargetBias:completionHandler:]_block_invoke"
+ "-[AVCapturePersonalPhotographerSessionFinishCoordinator finishWithRequest:expectedSettingsIDs:error:]"
+ "-[AVCapturePersonalPhotographerSessionResults registerPhotoSettingsIDForDeletion:]"
+ "-[AVCapturePersonalPhotographerSessionResults registerPhotoTimestamp:forSettingsID:]"
+ "-[AVCapturePersonalPhotographerSessionResults registerPhotoWithSettingsID:]"
+ "-[AVCapturePhotoOutput _handleNotification:payload:]"
+ "-[AVCapturePhotoOutput _handleStillImageCompleteNotification:withPayload:forRequest:]"
+ "-[AVCaptureProprietaryDefaultsSingleton migrateDefaultsFromAppBundleID:newAppBundleID:]_block_invoke"
+ "-[AVCaptureSession _tearDownV68ThirdPartyCompatibilityRotationCoordinatorIfUnusedForDeviceUniqueID:]_block_invoke"
+ "-[AVCaptureVideoPreviewLayer setVideoGravity:]"
+ "2OOOK"
+ "<<<< AVCaptureConnection >>>> %s: %{public}@: v68 third party compatibility content rotation is now %d degrees"
+ "<<<< AVCaptureConnection >>>> %s: %{public}@: v68 third party compatibility overriding videoRotationAngle %.0f -> %.0f"
+ "<<<< AVCaptureConnection >>>> %s: %{public}@: v68 third party compatibility videoRotationAngle is now %d degrees"
+ "<<<< AVCaptureDevice >>>> %s: Module personalization state: back=%ld front=%ld"
+ "<<<< AVCaptureFigVideoDevice >>>> %s: [%{public}@] \tFiring completion handler %p for EXACT MATCH request with time %f (cur=%d/completed=%d)"
+ "<<<< AVCaptureFigVideoDevice >>>> %s: [%{public}@] \tFiring completion handler %p for earlier (coalesced?) request with time %f (cur=%d/completed=%d)"
+ "<<<< AVCaptureFigVideoDevice >>>> %s: [%{public}@] \tFiring completion handler %p for fake bias request with time %f (cur=%d/completed=%d)"
+ "<<<< AVCaptureFigVideoDevice >>>> %s: [%{public}@] \tFiring completion handler %p with kCMTimeInvalid due to error %d (cur=%d/completed=%d)"
+ "<<<< AVCaptureFigVideoDevice >>>> %s: [%{public}@] \tNot dequeueing request -- it's in the future (cur=%d/completed=%d)"
+ "<<<< AVCaptureFigVideoDevice >>>> %s: [%{public}@] Enqueued fake bias request %d"
+ "<<<< AVCaptureFigVideoDevice >>>> %s: [%{public}@] draining request %d from queue %{public}@"
+ "<<<< AVCaptureFigVideoDevice >>>> %s: [%{public}@] exposure operation: %{public}@"
+ "<<<< AVCaptureFigVideoDevice >>>> %s: [%{public}@] exposure-target-bias operation: %{public}@"
+ "<<<< AVCaptureFigVideoDevice >>>> %s: [%{public}@] focus operation: mode %d, lensPosition %f, %{public}@"
+ "<<<< AVCaptureFigVideoDevice >>>> %s: [%{public}@] white-balance operation: %{public}@"
+ "<<<< AVCaptureMetadataOutput >>>> %s: Face ID Result <rawFrameId: %lu, metadataFrameId: %lu, refFrameId: %lu, frameType: %d, projectorMode: %d>"
+ "<<<< AVCapturePersonalPhotographerSessionResults >>>> %s: Cannot register timestamp for unregistered photo with settingsID %lld"
+ "<<<< AVCapturePersonalPhotographerSessionResults >>>> %s: Could not find photo with settingsID %lld in array of captured photos: %@"
+ "<<<< AVCapturePersonalPhotographerSessionResults >>>> %s: Invalid timestamp for photo with settingsID %lld: %@"
+ "<<<< AVCapturePersonalPhotographerSessionResults >>>> %s: Photo with settingsID %lld already registered for deletion: %@"
+ "<<<< AVCapturePersonalPhotographerSessionResults >>>> %s: Photo with settingsID %lld already registered: %@"
+ "<<<< AVCapturePhotoOutput >>>> %s: %{public}@ Will wait for remaining captures: %{public}@"
+ "<<<< AVCapturePhotoOutput >>>> %s: (%p) Missing settings ID for capture to keep: %@"
+ "<<<< AVCapturePhotoOutput >>>> %s: (%p) Missing settings ID for capture to remove: %@"
+ "<<<< AVCapturePhotoOutput >>>> %s: (%p) Photo to keep with settingsID:%lld pts:%.6fs has already been registered for deletion"
+ "<<<< AVCapturePhotoOutput >>>> %s: (%p) Unknown photo to keep with settingsID:%lld pts:%.6fs"
+ "<<<< AVCapturePhotoOutput >>>> %s: (%p) Unknown photo to remove with settingsID:%lld pts:%.6fs"
+ "<<<< AVCapturePhotoOutput >>>> %s: *** (%p) %{public}@: Couldn't find a paired request for uniqueID %lld"
+ "<<<< AVCapturePhotoOutput >>>> %s: *** (%p) StillImageComplete error: (%d, %d) for uniqueID %lld"
+ "<<<< AVCaptureProprietaryDefaults >>>> %s: Failed to migrate defaults, error:%d, source:%p"
+ "<<<< AVCaptureSession >>>> %s: (%p) "
+ "<<<< AVCaptureSession >>>> %s: (%p) AVCaptureSession: CMCapture.framework is not loaded. Camera capture requires CMCapture, CMPhoto, and CMImaging frameworks."
+ "<<<< AVCaptureSession >>>> %s: (%p) [Routing] (pthread:%p) Not triggering buildAndRunGraph for audioInputRouteIsBuiltInMic change due to in-progress movie recording"
+ "<<<< AVCaptureSession >>>> %s: (%p) [Routing] (pthread:%p) Triggering buildAndRunGraph for audioInputRouteIsBuiltInMic change %{public}@ current audioCaptureMode %ld on input %{public}@"
+ "<<<< AVCaptureSession >>>> %s: (%p) no longer using device %{public}@, tearing down its v68 third party compatibility rotation coordinator"
+ "<<<< AVCaptureVideoPreviewLayer >>>> %s: %{public}@: v68_3rd_party_compatibility overriding videoGravity %{public}@ -> %{public}@"
+ "AVCaptureDevicePrimaryDisplayRegionDidChangeNotification"
+ "AVCaptureDeviceTypeBuiltInInnerUltraWideCamera"
+ "AVCaptureDeviceTypeBuiltInOuterUltraWideCamera"
+ "DeviceProximityDetection"
+ "Face ID matchOperationTrigger(%lu) outside of expected range for AVCaptureFaceIDMatchOperationTrigger."
+ "Face ID matchSequenceType(%lu) outside of expected range for AVCaptureFaceIDMatchSequenceType."
+ "HomeAccessory"
+ "J490"
+ "J491"
+ "J510"
+ "J510-J511"
+ "J511"
+ "LastShownBuild:AVCaptureConnection.m:953"
+ "LastShownBuild:AVCaptureDevice.m:4904"
+ "LastShownBuild:AVCaptureDevice.m:4908"
+ "LastShownBuild:AVCapturePhotoOutput.m:3227"
+ "LastShownBuild:AVCapturePhotoOutput.m:9731"
+ "LastShownBuild:AVCaptureVideoPreviewLayer.m:1372"
+ "LastShownBuild:AVCaptureVideoPreviewLayer.m:2342"
+ "LastShownBuild:AVControlCenterModules.m:4569"
+ "LastShownBuild:AVControlCenterModules.m:4573"
+ "LastShownDate:AVCaptureConnection.m:953"
+ "LastShownDate:AVCaptureDevice.m:4904"
+ "LastShownDate:AVCaptureDevice.m:4908"
+ "LastShownDate:AVCapturePhotoOutput.m:3227"
+ "LastShownDate:AVCapturePhotoOutput.m:9731"
+ "LastShownDate:AVCaptureVideoPreviewLayer.m:1372"
+ "LastShownDate:AVCaptureVideoPreviewLayer.m:2342"
+ "LastShownDate:AVControlCenterModules.m:4569"
+ "LastShownDate:AVControlCenterModules.m:4573"
+ "LightSourceEstimation"
+ "Not available - use -hasLookingAtCameraConfidence"
+ "Not supported - use isPerceptionThumbnailChannelCoexistenceSupported"
+ "Only AVCapturePrimaryConstituentDeviceSwitchingBehaviorAuto is supported as the primaryConstituentDeviceSwitchingBehaviorForRecording on this receiver"
+ "Perception coexistence is not supported on this receiver"
+ "Unsupported - check for AVMetadataDeviceProximityDetectionObject in -availableMetadataObjectTypes"
+ "Unsupported - check for AVMetadataLightSourceEstimationObject in -availableMetadataObjectTypes"
+ "Unsupported type found (%@) - use -supportedMetadataObjectTypesForPerceptionThumbnailChannel"
+ "_personalizationStateForPosition_block_invoke"
+ "avcapturedevice_moduleSealedStateOverrides"
+ "avcmdo_faceIDCollectionForSampleBuffer"
+ "com.apple.TVMirror"
+ "com.apple.private.avfoundation.capture.proprietary-defaults-migration"
+ "com.apple.private.avfoundation.capture.toggle-continuity-capture"
+ "description=CameraCapture_AVF-764.60.13.0.1"
+ "mdta/com.apple.quicktime.device-proximity-detection"
+ "mdta/com.apple.quicktime.light-source-estimation"
+ "perceptionThumbnailChannelCoexistenceEnabled"
+ "v20@?0i8^{FigRemoteOperation=iiQ^{__CFString}(?={?=^{__CFDictionary}^{__CFDictionary}}{?=^v^{__IOSurface}^{__IOSurface}}{?=^{opaqueCMSampleBuffer}Q^{__CFArray}}{?=^{opaqueCMFormatDescription}}{?=q^{opaqueCMFormatDescription}^IQ})}12"
+ "\xf0\xf0\xa1A"
- ", %lu expected (%lu unmapped)"
- "2OOOI"
- "<<<< AVCapturePhotoOutput >>>> %s: (%p) Photo to keep with timestamp %fs has already been registered for deletion"
- "<<<< AVCapturePhotoOutput >>>> %s: (%p) Unknown photo to keep with timestamp: %fs"
- "<<<< AVCapturePhotoOutput >>>> %s: (%p) Unknown photo to remove with timestamp: %fs"
- "<<<< AVCaptureSession >>>> %s: %p called"
- "<<<< AVCaptureSession >>>> %s: (%p)"
- "<<<< AVCaptureSession >>>> %s: (%p) (pthread %p)"
- "<<<< AVCaptureSession >>>> %s: AVCaptureSession: CMCapture.framework is not loaded. Camera capture requires CMCapture, CMPhoto, and CMImaging frameworks."
- "<<<< AVCaptureSession >>>> %s: [Routing] (%p) (thread %p) Not triggering buildAndRunGraph for audioInputRouteIsBuiltInMic change due to in-progress movie recording"
- "<<<< AVCaptureSession >>>> %s: [Routing] (%p) (thread %p) Triggering buildAndRunGraph for audioInputRouteIsBuiltInMic change %{public}@ current audioCaptureMode %ld on input %{public}@"
- "AVCaptureDeviceTypeBuiltInBostonUltraWideCamera"
- "AVCaptureDeviceTypeBuiltInRenoUltraWideCamera"
- "LastShownBuild:AVCaptureConnection.m:866"
- "LastShownBuild:AVCaptureDevice.m:4810"
- "LastShownBuild:AVCaptureDevice.m:4814"
- "LastShownBuild:AVCapturePhotoOutput.m:3224"
- "LastShownBuild:AVCapturePhotoOutput.m:9675"
- "LastShownBuild:AVCaptureVideoPreviewLayer.m:1362"
- "LastShownBuild:AVCaptureVideoPreviewLayer.m:2332"
- "LastShownBuild:AVControlCenterModules.m:4684"
- "LastShownBuild:AVControlCenterModules.m:4688"
- "LastShownDate:AVCaptureConnection.m:866"
- "LastShownDate:AVCaptureDevice.m:4810"
- "LastShownDate:AVCaptureDevice.m:4814"
- "LastShownDate:AVCapturePhotoOutput.m:3224"
- "LastShownDate:AVCapturePhotoOutput.m:9675"
- "LastShownDate:AVCaptureVideoPreviewLayer.m:1362"
- "LastShownDate:AVCaptureVideoPreviewLayer.m:2332"
- "LastShownDate:AVControlCenterModules.m:4684"
- "LastShownDate:AVControlCenterModules.m:4688"
- "Out of bounds input argument for ringLightIntensity"
- "description=CameraCapture_AVF-764.22.13"
- "v20@?0i8^{FigRemoteOperation=iiQ^{__CFString}(?={?=^{__CFDictionary}^{__CFDictionary}}{?=^v^{__IOSurface}^{__IOSurface}}{?=^{opaqueCMSampleBuffer}Q^{__CFArray}}{?=^{opaqueCMFormatDescription}}{?=q^{opaqueCMFormatDescription}})}12"
- "\xf0\xf0\x91A"
```
