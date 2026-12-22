## CoreBrightness

> `/System/Library/PrivateFrameworks/CoreBrightness.framework/CoreBrightness`

```diff

-2300.2.9.0.0
-  __TEXT.__text: 0x17b78c
-  __TEXT.__objc_methlist: 0xdc6c
-  __TEXT.__cstring: 0xd2f5
-  __TEXT.__oslogstring: 0x1ad8d
-  __TEXT.__const: 0x1b6b8
-  __TEXT.__gcc_except_tab: 0x28d4
+2300.80.9.0.0
+  __TEXT.__text: 0x18c058
+  __TEXT.__objc_methlist: 0xe480
+  __TEXT.__cstring: 0xd87a
+  __TEXT.__const: 0x1bc08
+  __TEXT.__oslogstring: 0x1c70d
+  __TEXT.__gcc_except_tab: 0x2ad4
   __TEXT.__dlopen_cstrs: 0x218
-  __TEXT.__swift5_typeref: 0xf3b
-  __TEXT.__constg_swiftt: 0xd64
+  __TEXT.__swift5_typeref: 0xf8c
+  __TEXT.__constg_swiftt: 0xd88
   __TEXT.__swift5_builtin: 0x118
-  __TEXT.__swift5_reflstr: 0xade
-  __TEXT.__swift5_fieldmd: 0x10e8
+  __TEXT.__swift5_reflstr: 0xaf4
+  __TEXT.__swift5_fieldmd: 0x111c
   __TEXT.__swift5_assocty: 0x288
   __TEXT.__swift5_proto: 0x328
-  __TEXT.__swift5_types: 0x138
-  __TEXT.__swift5_capture: 0x3d0
-  __TEXT.__swift5_mpenum: 0x28
+  __TEXT.__swift5_types: 0x13c
   __TEXT.__swift5_protos: 0x8
-  __TEXT.__unwind_info: 0x58f0
-  __TEXT.__eh_frame: 0xb90
+  __TEXT.__swift5_capture: 0x3e0
+  __TEXT.__swift5_mpenum: 0x28
+  __TEXT.__unwind_info: 0x5bf8
+  __TEXT.__eh_frame: 0xc40
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x31b8
-  __DATA_CONST.__objc_classlist: 0x790
-  __DATA_CONST.__objc_catlist: 0x18
-  __DATA_CONST.__objc_protolist: 0x398
+  __DATA_CONST.__const: 0x34c8
+  __DATA_CONST.__objc_classlist: 0x7c8
+  __DATA_CONST.__objc_catlist: 0x20
+  __DATA_CONST.__objc_protolist: 0x3b0
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0x5c80
+  __DATA_CONST.__objc_selrefs: 0x6040
   __DATA_CONST.__objc_protorefs: 0x158
-  __DATA_CONST.__objc_superrefs: 0x638
-  __DATA_CONST.__objc_arraydata: 0xcf8
-  __DATA_CONST.__got: 0x7e8
-  __AUTH_CONST.__const: 0x3fa0
-  __AUTH_CONST.__cfstring: 0xed00
-  __AUTH_CONST.__objc_const: 0x38c38
+  __DATA_CONST.__objc_superrefs: 0x658
+  __DATA_CONST.__objc_arraydata: 0xdc0
+  __DATA_CONST.__got: 0x830
+  __AUTH_CONST.__const: 0x40b8
+  __AUTH_CONST.__cfstring: 0xf360
+  __AUTH_CONST.__objc_const: 0x3a800
   __AUTH_CONST.__weak_auth_got: 0x28
+  __AUTH_CONST.__objc_arrayobj: 0x468
   __AUTH_CONST.__objc_doubleobj: 0x80
-  __AUTH_CONST.__objc_intobj: 0xd98
-  __AUTH_CONST.__objc_arrayobj: 0x420
-  __AUTH_CONST.__objc_dictobj: 0x550
+  __AUTH_CONST.__objc_intobj: 0xdc8
   __AUTH_CONST.__objc_floatobj: 0x1b0
-  __AUTH_CONST.__auth_got: 0x13b0
-  __AUTH.__objc_data: 0x2c90
-  __AUTH.__data: 0x788
-  __DATA.__objc_ivar: 0x1860
-  __DATA.__data: 0x35160
-  __DATA.__bss: 0x6b40
+  __AUTH_CONST.__objc_dictobj: 0x5f0
+  __AUTH_CONST.__auth_got: 0x1430
+  __AUTH.__objc_data: 0x2f00
+  __AUTH.__data: 0x7d8
+  __DATA.__objc_ivar: 0x19a8
+  __DATA.__data: 0x352a8
+  __DATA.__bss: 0x6b70
   __DATA.__common: 0x10
   __DATA_DIRTY.__objc_data: 0x2238
   __DATA_DIRTY.__data: 0x4e8

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: FC560559-9548-31F3-B300-874FFBC74B5E
-  Functions: 9043
-  Symbols:   10659
-  CStrings:  4865
+  UUID: D2ABEB8A-7FE8-3F91-BEC5-A1C945FFA08E
+  Functions: 9412
+  Symbols:   11043
+  CStrings:  5083
 
Symbols:
+ +[CBDisplayBrightnessClient copyNSNumberForKey:client:handle:andError:]
+ +[CBDisplayContaineriOS brightnessFrom:]
+ +[CBDisplayModuleExtGeneric newTransferQueueForDisplayId:]
+ +[CBRampProfileSpring defaultSpringProfile]
+ -[BrightnessSystemClient observerSlug:]
+ -[BrightnessSystemClient refreshKeys]
+ -[CBALSService orientation]
+ -[CBCEModule copyCachedInferenceForEvent:]
+ -[CBCEModule invalidateInferenceCache]
+ -[CBCEModule shouldRunInferenceAtTime:]
+ -[CBColorFilter frontPlacement]
+ -[CBColorFilter setSyncDisplayPolicy:]
+ -[CBColorFilter syncDisplayPolicy]
+ -[CBColorModuleShared CEModulePropertyHandler:key:]
+ -[CBColorModuleShared applyALSSelectionPolicies]
+ -[CBColorModuleShared applySeededWPMatrix]
+ -[CBColorModuleShared colorSyncPropertyHandler:]
+ -[CBColorModuleShared copyColorSyncState]
+ -[CBColorModuleShared copyTelemetrySnapshot]
+ -[CBColorModuleShared displayTransitionSuppressionPropertyHandler:]
+ -[CBColorModuleShared displayTransitionSyncModePropertyHandler:]
+ -[CBColorPolicyFilter colorAdaptationActive]
+ -[CBColorPolicyFilter setColorAdaptationActive:]
+ -[CBDisplayBrightnessClient .cxx_construct]
+ -[CBDisplayBrightnessClient .cxx_destruct]
+ -[CBDisplayBrightnessClient brightnessObserver]
+ -[CBDisplayBrightnessClient currentSDRNitsWithError:]
+ -[CBDisplayBrightnessClient description]
+ -[CBDisplayBrightnessClient maxSDRDisplayNitsWithError:]
+ -[CBDisplayClient description]
+ -[CBDisplayContaineriOS .cxx_construct]
+ -[CBDisplayContaineriOS copyPropertyForKeyNoQueue:]
+ -[CBDisplayContaineriOS copyTelemetrySnapshot]
+ -[CBDisplayContaineriOS handleExtGenericAvailability:from:]
+ -[CBDisplayContaineriOS handleExtGenericServiceTerminated]
+ -[CBDisplayContaineriOS initialiseExtGenericDisplay]
+ -[CBDisplayContaineriOS retireExtGenericModule]
+ -[CBDisplayContaineriOS tearDownExtGenericDisplay]
+ -[CBDisplayModuleExtGeneric .cxx_construct]
+ -[CBDisplayModuleExtGeneric announceAvailability:]
+ -[CBDisplayModuleExtGeneric beginFirstReadAfter:]
+ -[CBDisplayModuleExtGeneric commitBrightness:]
+ -[CBDisplayModuleExtGeneric copyPropertyForKey:]
+ -[CBDisplayModuleExtGeneric dealloc]
+ -[CBDisplayModuleExtGeneric displayMode]
+ -[CBDisplayModuleExtGeneric dropTransfers]
+ -[CBDisplayModuleExtGeneric endFirstReadSignpost:]
+ -[CBDisplayModuleExtGeneric extendReplyWait]
+ -[CBDisplayModuleExtGeneric firstReadSucceededWithCurrent:max:]
+ -[CBDisplayModuleExtGeneric flushPendingWrite]
+ -[CBDisplayModuleExtGeneric handleDisplayModeUpdate:withDuration:callback:]
+ -[CBDisplayModuleExtGeneric handleFirstRead:linkNotReady:]
+ -[CBDisplayModuleExtGeneric handleLateProbe:attempt:]
+ -[CBDisplayModuleExtGeneric handleNotificationForKey:withProperty:]
+ -[CBDisplayModuleExtGeneric handleWriteResult:level:]
+ -[CBDisplayModuleExtGeneric initWithService:andQueue:andTransferQueue:andDisplayId:]
+ -[CBDisplayModuleExtGeneric newStatusInfo]
+ -[CBDisplayModuleExtGeneric performFirstRead]
+ -[CBDisplayModuleExtGeneric probeBrightnessAttempt:]
+ -[CBDisplayModuleExtGeneric rampBrightness:]
+ -[CBDisplayModuleExtGeneric replyWait]
+ -[CBDisplayModuleExtGeneric restartFirstReadWithReason:after:]
+ -[CBDisplayModuleExtGeneric scheduleFirstReadAfter:]
+ -[CBDisplayModuleExtGeneric sendBrightnessUpdate]
+ -[CBDisplayModuleExtGeneric setDisplayMode:]
+ -[CBDisplayModuleExtGeneric setProperty:forKey:]
+ -[CBDisplayModuleExtGeneric setWriteGap:]
+ -[CBDisplayModuleExtGeneric sloperRampLevelAt:]
+ -[CBDisplayModuleExtGeneric start]
+ -[CBDisplayModuleExtGeneric stepSloperRamp]
+ -[CBDisplayModuleExtGeneric stop]
+ -[CBDisplayModuleExtGeneric widenWriteGapAfter:ret:]
+ -[CBDisplayTransitionPolicy isDeviceStableOpen]
+ -[CBDisplayTransitionPolicy isSourceSettled:target:]
+ -[CBDisplayTransitionPolicy isTopToBottomHandoffFromSource:toTarget:]
+ -[CBDisplayTransitionPolicy panelPlacementForContainer:]
+ -[CBDisplayTransitionPolicy updateAngle:]
+ -[CBHIDEventManager addUnfilteredClient:]
+ -[CBIOAVServiceLookup dealloc]
+ -[CBIOAVServiceLookup edidBytesMatchDisplay:]
+ -[CBIOAVServiceLookup handleServiceArrival:]
+ -[CBIOAVServiceLookup handleServiceTerminated]
+ -[CBIOAVServiceLookup initWithVendorId:productId:serialNumber:displayId:queue:]
+ -[CBIOAVServiceLookup registerNotificationBlock:]
+ -[CBIOAVServiceLookup registerTerminationBlock:]
+ -[CBIOAVServiceLookup start]
+ -[CBIOAVServiceLookup stop]
+ -[CBIOAVServiceLookup unregisterNotificationBlock]
+ -[CBIndicatorBrightnessModule canJumpToTargetIndicatorBrightness]
+ -[CBIndicatorBrightnessModule isPipelineStalled]
+ -[CBIndicatorBrightnessModule isThermalPressureCritical]
+ -[CBIndicatorBrightnessModule jumpTo:forReason:withForce:]
+ -[CBIndicatorBrightnessModule recordSwapStall:]
+ -[CBIndicatorBrightnessModule registerForThermalPressureNotifications]
+ -[CBIndicatorBrightnessModule setThermalPressure:]
+ -[CBIndicatorBrightnessModule startMonitoringForSwapStalls]
+ -[CBIndicatorBrightnessModule stopMonitoringForSwapStalls]
+ -[CBIndicatorBrightnessModule thermalPressureNotificationHandler:]
+ -[CBPreset alwaysRequestMaxHeadroom]
+ -[CBPreset maxPotentialEDRHeadroom]
+ -[CBPresetsParser alwaysRequestMaxHeadroom:]
+ -[CBPresetsParser maxPotentialEDRHeadroomForDisplay:]
+ -[CBRampManager insertNewRampOrigin:target:length:frequency:identifier:profile:]
+ -[CBRampManager insertNewRampOrigin:target:length:frequency:startRamp:identifier:profile:]
+ -[CBRampProfileLinear normalizedOutputForProgress:]
+ -[CBRampProfileSpring _cacheNormalizer]
+ -[CBRampProfileSpring _springValAtT:]
+ -[CBRampProfileSpring damping]
+ -[CBRampProfileSpring init]
+ -[CBRampProfileSpring initialVelocity]
+ -[CBRampProfileSpring mass]
+ -[CBRampProfileSpring normalizedOutputForProgress:]
+ -[CBRampProfileSpring setDamping:]
+ -[CBRampProfileSpring setInitialVelocity:]
+ -[CBRampProfileSpring setMass:]
+ -[CBRampProfileSpring setStiffness:]
+ -[CBRampProfileSpring stiffness]
+ -[CBRingLight resetUserAdjustmentState]
+ -[CBRingLight statusInfo]
+ -[CBSliderMappingGenericMac configureSegmentCoefficients]
+ -[CBSliderMappingGenericMac copyStatusInfo]
+ -[CBSliderMappingGenericMac initWithPanelParameters:]
+ -[CBSliderMappingGenericMac nitsForSlider:]
+ -[CBSliderMappingGenericMac sliderForNits:]
+ -[CBSliderMappingGenericMac validateParameters]
+ -[CBSystemContext frameInfoProvider]
+ -[CBSystemContext setFrameInfoProvider:]
+ -[NSArray(PrimitiveDataProvider) copyFloatVector]
+ -[NSSet(PrettyDescription) prettyDescription]
+ -[NightModeControl stop]
+ -[VMBLControl addDisplayModuleForBrightnessControlProxy:]
+ -[VMBLControl findDisplays]
+ -[VMBLControl handleCAWindowServerDisplay:]
+ -[VMBLControl sendBrightnessTransactionRequestForDisplayUUID:builtIn:]
+ -[VMBLControl sendBrightnessTransactionRequestOnQueueForDisplayUUID:builtIn:]
+ -[VMBLControl sendHeadroomRequestOnQueue:forDisplayUUID:builtIn:]
+ -[VMDisplayModule setPropertyOnQueue:forKey:]
+ GCC_except_table101
+ GCC_except_table113
+ GCC_except_table122
+ GCC_except_table130
+ GCC_except_table137
+ GCC_except_table140
+ GCC_except_table143
+ GCC_except_table145
+ GCC_except_table148
+ GCC_except_table153
+ GCC_except_table158
+ GCC_except_table159
+ GCC_except_table171
+ GCC_except_table201
+ GCC_except_table41
+ GCC_except_table42
+ GCC_except_table48
+ GCC_except_table74
+ _CBU_DeviceEnclosureColor
+ _CBU_IsMultiPanelTelemetryEnabled
+ _CBU_isExtGenericDisplayEnabled
+ _CBU_isExtGenericDisplayEnabled.once
+ _CBU_isExtGenericDisplayEnabled.result
+ _CFStringGetIntValue
+ _CFXClearForceAdaptationOnNextAmbientChange
+ _CFXGetCurrentHarmonyMatrix
+ _CFXSetLogIdentity
+ _IOAVServiceCopyEDID
+ _IOAVServiceCreateWithService
+ _IOAVServiceGetLinkData
+ _IOAVServiceGetLocation
+ _IOAVServiceGetProtectionStatus
+ _IOAVServiceReadI2C
+ _IOAVServiceWriteI2C
+ _OBJC_CLASS_$_CBDisplayModuleExtGeneric
+ _OBJC_CLASS_$_CBIOAVServiceLookup
+ _OBJC_CLASS_$_CBMultiPanelTelemetry
+ _OBJC_CLASS_$_CBMultiPanelTelemetryState
+ _OBJC_CLASS_$_CBRampProfileLinear
+ _OBJC_CLASS_$_CBRampProfileSpring
+ _OBJC_CLASS_$_CBSliderMappingGenericMac
+ _OBJC_CLASS_$_NSHashTable
+ _OBJC_IVAR_$_BLControl._transitionPolicy
+ _OBJC_IVAR_$_BrightnessSystemClient._observedKeys
+ _OBJC_IVAR_$_BrightnessSystemClient._observersCount
+ _OBJC_IVAR_$_CBALSService._orientation
+ _OBJC_IVAR_$_CBAODModule._alsNodes
+ _OBJC_IVAR_$_CBCEModule._cachedResult
+ _OBJC_IVAR_$_CBCEModule._cadenceSeconds
+ _OBJC_IVAR_$_CBCEModule._lastInferenceTime
+ _OBJC_IVAR_$_CBCPMSModule._currentHDRNits
+ _OBJC_IVAR_$_CBColorFilter._syncDisplayPolicy
+ _OBJC_IVAR_$_CBColorModuleShared._colorSelectionPolicyNative
+ _OBJC_IVAR_$_CBColorModuleShared._colorSelectionPolicySync
+ _OBJC_IVAR_$_CBColorModuleShared._firstALSSelectionPolicyNative
+ _OBJC_IVAR_$_CBColorModuleShared._firstALSSelectionPolicySync
+ _OBJC_IVAR_$_CBColorModuleShared._seededHarmonyMatrix
+ _OBJC_IVAR_$_CBColorModuleShared._syncDisplayPolicy
+ _OBJC_IVAR_$_CBColorModuleShared._transitionHold
+ _OBJC_IVAR_$_CBColorPolicyFilter._ceModelID
+ _OBJC_IVAR_$_CBColorPolicyFilter._colorAdaptationActive
+ _OBJC_IVAR_$_CBDisplayBrightnessClient._brightnessGranularity
+ _OBJC_IVAR_$_CBDisplayBrightnessClient._brightnessObserver
+ _OBJC_IVAR_$_CBDisplayBrightnessClient._lastBrightness
+ _OBJC_IVAR_$_CBDisplayBrightnessClient._observerLock
+ _OBJC_IVAR_$_CBDisplayContaineriOS._cachedSlider
+ _OBJC_IVAR_$_CBDisplayContaineriOS._extGenericModuleActive
+ _OBJC_IVAR_$_CBDisplayContaineriOS._extGenericServiceLookup
+ _OBJC_IVAR_$_CBDisplayContaineriOS._extGenericTransferQueue
+ _OBJC_IVAR_$_CBDisplayContaineriOS._significantSliderChange
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._avService
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._brightnessSetByUser
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._busyPauseUsed
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._displayId
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._displayMode
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._firstReadAttempts
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._firstReadSignpost
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._firstReadStart
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._generation
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._linkWaitExpired
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._linkWaitStart
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._live
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._logHandle
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._maxLevel
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._pendingLevel
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._refusedAttempts
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._relayReplyWait
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._reprobing
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._slider
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._sloperRamp
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._sloperRampCount
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._transferQueue
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._userBrightness
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._writeFailures
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._writeGap
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._writeInFlight
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._writesPaused
+ _OBJC_IVAR_$_CBDisplayTransitionPolicy._currentAngleDegrees
+ _OBJC_IVAR_$_CBDisplayTransitionPolicy._hasAngleSample
+ _OBJC_IVAR_$_CBDisplayTransitionPolicy._lastAngleBelowCriticalThresholdTime
+ _OBJC_IVAR_$_CBHIDEventManager._unfilteredClients
+ _OBJC_IVAR_$_CBIOAVServiceLookup._foundBlock
+ _OBJC_IVAR_$_CBIOAVServiceLookup._logHandle
+ _OBJC_IVAR_$_CBIOAVServiceLookup._notificationPort
+ _OBJC_IVAR_$_CBIOAVServiceLookup._productId
+ _OBJC_IVAR_$_CBIOAVServiceLookup._queue
+ _OBJC_IVAR_$_CBIOAVServiceLookup._serialNumber
+ _OBJC_IVAR_$_CBIOAVServiceLookup._serviceIterator
+ _OBJC_IVAR_$_CBIOAVServiceLookup._terminationBlock
+ _OBJC_IVAR_$_CBIOAVServiceLookup._terminationNotification
+ _OBJC_IVAR_$_CBIOAVServiceLookup._vendorId
+ _OBJC_IVAR_$_CBIndicatorBrightnessModule._consecutiveSwapStalledCount
+ _OBJC_IVAR_$_CBIndicatorBrightnessModule._lastSILOffRequestTimestampUs
+ _OBJC_IVAR_$_CBIndicatorBrightnessModule._lastSILOnRequestTimestampUs
+ _OBJC_IVAR_$_CBIndicatorBrightnessModule._swapStallObserverToken
+ _OBJC_IVAR_$_CBIndicatorBrightnessModule._thermalPressure
+ _OBJC_IVAR_$_CBIndicatorBrightnessModule._thermalPressureNotificationToken
+ _OBJC_IVAR_$_CBPreset._alwaysRequestMaxHeadroom
+ _OBJC_IVAR_$_CBPreset._maxPotentialEDRHeadroom
+ _OBJC_IVAR_$_CBRampProfileSpring._damping
+ _OBJC_IVAR_$_CBRampProfileSpring._initialVelocity
+ _OBJC_IVAR_$_CBRampProfileSpring._mass
+ _OBJC_IVAR_$_CBRampProfileSpring._normalizer
+ _OBJC_IVAR_$_CBRampProfileSpring._stiffness
+ _OBJC_IVAR_$_CBRingLight._overriddenByUser
+ _OBJC_IVAR_$_CBSliderMappingGenericMac._b1
+ _OBJC_IVAR_$_CBSliderMappingGenericMac._b2
+ _OBJC_IVAR_$_CBSliderMappingGenericMac._m1
+ _OBJC_IVAR_$_CBSliderMappingGenericMac._m2
+ _OBJC_IVAR_$_CBSliderMappingGenericMac._panelParameters
+ _OBJC_IVAR_$_CBSystemContext._frameInfoProvider
+ _OBJC_IVAR_$_VMDisplayModule._requestDelegate
+ _OBJC_METACLASS_$_CBDisplayModuleExtGeneric
+ _OBJC_METACLASS_$_CBIOAVServiceLookup
+ _OBJC_METACLASS_$_CBMultiPanelTelemetry
+ _OBJC_METACLASS_$_CBMultiPanelTelemetryState
+ _OBJC_METACLASS_$_CBRampProfileLinear
+ _OBJC_METACLASS_$_CBRampProfileSpring
+ _OBJC_METACLASS_$_CBSliderMappingGenericMac
+ _OUTLINED_FUNCTION_35
+ _OUTLINED_FUNCTION_36
+ __CFXSharedLogHandle.log
+ __CFXSharedLogHandle.once
+ __DATA_CBMultiPanelTelemetry
+ __DATA_CBMultiPanelTelemetryState
+ __INSTANCE_METHODS_CBMultiPanelTelemetry
+ __INSTANCE_METHODS_CBMultiPanelTelemetryState
+ __IVARS_CBMultiPanelTelemetry
+ __IVARS_CBMultiPanelTelemetryState
+ __METACLASS_DATA_CBMultiPanelTelemetry
+ __METACLASS_DATA_CBMultiPanelTelemetryState
+ __OBJC_$_CATEGORY_INSTANCE_METHODS_NSSet_$_PrettyDescription
+ __OBJC_$_CATEGORY_NSSet_$_PrettyDescription
+ __OBJC_$_CLASS_METHODS_CBDisplayModuleExtGeneric
+ __OBJC_$_CLASS_METHODS_CBRampProfileSpring
+ __OBJC_$_INSTANCE_METHODS_CBDisplayModuleExtGeneric
+ __OBJC_$_INSTANCE_METHODS_CBIOAVServiceLookup
+ __OBJC_$_INSTANCE_METHODS_CBRampProfileLinear
+ __OBJC_$_INSTANCE_METHODS_CBRampProfileSpring
+ __OBJC_$_INSTANCE_METHODS_CBSliderMappingGenericMac
+ __OBJC_$_INSTANCE_VARIABLES_CBDisplayModuleExtGeneric
+ __OBJC_$_INSTANCE_VARIABLES_CBIOAVServiceLookup
+ __OBJC_$_INSTANCE_VARIABLES_CBRampProfileSpring
+ __OBJC_$_INSTANCE_VARIABLES_CBSliderMappingGenericMac
+ __OBJC_$_PROP_LIST_CBDisplayBrightnessClientProtocol
+ __OBJC_$_PROP_LIST_CBDisplayModuleExtGeneric
+ __OBJC_$_PROP_LIST_CBIOAVServiceLookup
+ __OBJC_$_PROP_LIST_CBRampProfileLinear
+ __OBJC_$_PROP_LIST_CBRampProfileSpring
+ __OBJC_$_PROP_LIST_CBSliderMappingGenericMac
+ __OBJC_$_PROP_LIST_NSSet_$_PrettyDescription
+ __OBJC_$_PROTOCOL_CLASS_METHODS_CBDisplayBrightnessClientProtocol
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CBRampProfile
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CBServiceLookupProtocol
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CBSliderMapping
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_VMRequestDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CBRampProfile
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CBServiceLookupProtocol
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CBSliderMapping
+ __OBJC_$_PROTOCOL_METHOD_TYPES_VMRequestDelegate
+ __OBJC_$_PROTOCOL_REFS_CBRampProfile
+ __OBJC_$_PROTOCOL_REFS_CBServiceLookupProtocol
+ __OBJC_$_PROTOCOL_REFS_CBSliderMapping
+ __OBJC_$_PROTOCOL_REFS_VMRequestDelegate
+ __OBJC_CLASS_PROTOCOLS_$_CBDisplayModuleExtGeneric
+ __OBJC_CLASS_PROTOCOLS_$_CBIOAVServiceLookup
+ __OBJC_CLASS_PROTOCOLS_$_CBRampProfileLinear
+ __OBJC_CLASS_PROTOCOLS_$_CBRampProfileSpring
+ __OBJC_CLASS_PROTOCOLS_$_CBSliderMappingGenericMac
+ __OBJC_CLASS_RO_$_CBDisplayModuleExtGeneric
+ __OBJC_CLASS_RO_$_CBIOAVServiceLookup
+ __OBJC_CLASS_RO_$_CBRampProfileLinear
+ __OBJC_CLASS_RO_$_CBRampProfileSpring
+ __OBJC_CLASS_RO_$_CBSliderMappingGenericMac
+ __OBJC_LABEL_PROTOCOL_$_CBRampProfile
+ __OBJC_LABEL_PROTOCOL_$_CBServiceLookupProtocol
+ __OBJC_LABEL_PROTOCOL_$_CBSliderMapping
+ __OBJC_LABEL_PROTOCOL_$_VMRequestDelegate
+ __OBJC_METACLASS_RO_$_CBDisplayModuleExtGeneric
+ __OBJC_METACLASS_RO_$_CBIOAVServiceLookup
+ __OBJC_METACLASS_RO_$_CBRampProfileLinear
+ __OBJC_METACLASS_RO_$_CBRampProfileSpring
+ __OBJC_METACLASS_RO_$_CBSliderMappingGenericMac
+ __OBJC_PROTOCOL_$_CBRampProfile
+ __OBJC_PROTOCOL_$_CBServiceLookupProtocol
+ __OBJC_PROTOCOL_$_CBSliderMapping
+ __OBJC_PROTOCOL_$_VMRequestDelegate
+ __PROPERTIES_CBMultiPanelTelemetryState
+ __ZL11kCommandGap
+ __ZL11readControlP13__IOAVServicehNSt3__16chrono8durationIdNS1_5ratioILl1ELl1000EEEEEPU19objcproto9OS_os_log8NSObject
+ __ZL12kReadBackoff
+ __ZL15kRefusedBackoff
+ __ZL16ioReturnToStringi
+ __ZL18readResultToString10ReadResult
+ __ZN14CoreBrightness19lookupValueWithAxisIfEET_NSt3__16vectorIS1_NS2_9allocatorIS1_EEEES6_S1_
+ __ZN14CoreBrightnessL14sbimLimitsJ51xE
+ __ZN4AABC22BrightnessRestrictionsD2Ev
+ __ZN4AABC30UpdateMultiPanelTelemetryStateEP26CBMultiPanelTelemetryState
+ __ZN4AABC39BrightnessRestrictionMultiPointValues_saSERKS0_
+ ___29-[VMDisplayModule invalidate]_block_invoke
+ ___35-[CBHIDEventManager addHIDService:]_block_invoke_3
+ ___38-[CBHIDEventManager removeHIDService:]_block_invoke_2
+ ___41-[CBHIDEventManager addUnfilteredClient:]_block_invoke
+ ___42-[CBDisplayModuleExtGeneric newStatusInfo]_block_invoke
+ ___43-[CBDisplayModuleExtGeneric stepSloperRamp]_block_invoke
+ ___45-[CBDisplayModuleExtGeneric performFirstRead]_block_invoke
+ ___45-[CBDisplayModuleExtGeneric performFirstRead]_block_invoke_2
+ ___45-[VMDisplayModule setPropertyOnQueue:forKey:]_block_invoke
+ ___46-[CBDisplayModuleExtGeneric flushPendingWrite]_block_invoke
+ ___46-[CBDisplayModuleExtGeneric flushPendingWrite]_block_invoke_2
+ ___47-[CBIndicatorBrightnessModule recordSwapStall:]_block_invoke
+ ___51-[CBDisplayContaineriOS copyPropertyForKeyNoQueue:]_block_invoke
+ ___51-[CBDisplayContaineriOS copyPropertyForKeyNoQueue:]_block_invoke_2
+ ___52-[CBDisplayContaineriOS initialiseExtGenericDisplay]_block_invoke
+ ___52-[CBDisplayModuleExtGeneric probeBrightnessAttempt:]_block_invoke
+ ___52-[CBDisplayModuleExtGeneric probeBrightnessAttempt:]_block_invoke_2
+ ___52-[CBDisplayModuleExtGeneric probeBrightnessAttempt:]_block_invoke_3
+ ___52-[CBDisplayModuleExtGeneric scheduleFirstReadAfter:]_block_invoke
+ ___52-[CBHIDEventManager hidEventCallbackWithEvent:from:]_block_invoke_2
+ ___53-[CBDisplayModuleExtGeneric handleWriteResult:level:]_block_invoke
+ ___58-[VMBLControl sendHeadroomRequest:forDisplayUUID:builtIn:]_block_invoke
+ ___59-[CBDisplayContaineriOS handleExtGenericAvailability:from:]_block_invoke
+ ___59-[CBIndicatorBrightnessModule startMonitoringForSwapStalls]_block_invoke
+ ___70-[CBIndicatorBrightnessModule registerForThermalPressureNotifications]_block_invoke
+ ___70-[VMBLControl sendBrightnessTransactionRequestForDisplayUUID:builtIn:]_block_invoke
+ ___90-[CBRampManager insertNewRampOrigin:target:length:frequency:startRamp:identifier:profile:]_block_invoke
+ ___CBU_isExtGenericDisplayEnabled_block_invoke
+ ___IOAVClassMatching
+ ____CFXSharedLogHandle_block_invoke
+ ____ZN4AABC15registerDisplayEP9__DisplayP16CBDisplayContext_block_invoke
+ ____ZN4AABC30UpdateMultiPanelTelemetryStateEP26CBMultiPanelTelemetryState_block_invoke
+ _____DisplayReportCommit_block_invoke_2
+ ___block_descriptor_108_e8_32o40r_e23_v24?0"CBALSNode"8^B16ls32l8r40l8
+ ___block_descriptor_40_e36_v16?0"CBMultiPanelTelemetryState"8l
+ ___block_descriptor_40_e8_32b_e33_v16?0r^{?=IIQQQQIBBBfffQIBQQfB}8ls32l8
+ ___block_descriptor_40_e8_32o_e20_v40?0{?=QIBBBffff}8ls32l8
+ ___block_descriptor_40_e8_32o_e35_v24?0^{__IOHIDServiceClient=}8^v16ls32l8
+ ___block_descriptor_40_e8_32o_e36_v24?0"<CBHIDServiceProtocol>"8^B16ls32l8
+ ___block_descriptor_40_e8_32r_e20_v40?0{?=QIBBBffff}8lr32l8
+ ___block_descriptor_40_e8_32r_e8_v12?0i8lr32l8
+ ___block_descriptor_40_e8_32w_e5_v8?0lw32l8
+ ___block_descriptor_40_e8_32w_e8_v16?08lw32l8
+ ___block_descriptor_48_e8_32o40r_e25_v32?0"NSString"8Q16^B24ls32l8r40l8
+ ___block_descriptor_48_e8_32w40w_e11_v24?0816lw32l8w40l8
+ ___block_descriptor_49_e8_32o40o_e15_v32?08Q16^B24ls32l8s40l8
+ ___block_descriptor_49_e8_32o40o_e5_v8?0ls32l8s40l8
+ ___block_descriptor_54_e8_32o_e5_v8?0ls32l8
+ ___block_descriptor_57_e8_32o40o48o_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_68_e8_32o_e5_v8?0ls32l8
+ ___block_descriptor_74_e8_32o40o_e5_v8?0ls32l8s40l8
+ ___block_descriptor_76_e8_32o40o_e5_v8?0ls32l8s40l8
+ ___swift_memcpy21_8
+ _interpolate_value_in_table
+ _kCADisplayModeSDR
+ _kCBDisplayBrightnessValue
+ _kCBSPIBrightnessCommitUpdate
+ _kCBSPIBrightnessCommitUpdateNitsFinal
+ _kCBSPIBrightnessCommitUpdateNitsInitial
+ _kOSThermalNotificationPressureLevelName
+ _load_mapping_table_from_defaults
+ _mapping_table_is_valid
+ _objc_copyWeak
+ _objc_destroyWeak
+ _objc_initWeak
+ _objc_loadWeak
+ _objc_storeWeak
+ _os_release
+ _os_variant_has_internal_content
+ _save_mapping_table_to_defaults
+ _serviceArrivalCallback
+ _serviceInterestCallback
+ _symbolic Sf1x_Sf1ySf1ztSg
+ _symbolic So26CBMultiPanelTelemetryStateCIeyBy_
+ _symbolic _____ 14CoreBrightness9ALSSample33_ADFF7477EA2E5A35BDDA6C6C9A26C148LLV
+ _symbolic _____y__________G s18_DictionaryStorageC s5Int32V 14CoreBrightness9ALSSample33_ADFF7477EA2E5A35BDDA6C6C9A26C148LLV
+ _type_layout_string 14CoreBrightness9ALSSample33_ADFF7477EA2E5A35BDDA6C6C9A26C148LLV
- -[CBColorModuleShared CEOverridePropertyHandler:key:]
- -[CBDisplayTransitionPolicy isSourceSettled:]
- -[CBIndicatorBrightnessModule jumpTo:]
- -[CBRingLight getStatusInfo]
- -[VMBLControl requestBrightnessTransactionForDisplayUUID:builtIn:]
- GCC_except_table100
- GCC_except_table102
- GCC_except_table110
- GCC_except_table119
- GCC_except_table123
- GCC_except_table134
- GCC_except_table135
- GCC_except_table136
- GCC_except_table139
- GCC_except_table141
- GCC_except_table149
- GCC_except_table154
- GCC_except_table155
- GCC_except_table194
- GCC_except_table39
- GCC_except_table47
- GCC_except_table62
- GCC_except_table70
- GCC_except_table83
- _OBJC_IVAR_$_CBAODModule._alsServiceClients
- _OBJC_IVAR_$_CBCPMSModule._currentSDRNits
- _OBJC_IVAR_$_CBDisplayBrightnessClient._observers
- _OBJC_IVAR_$_CBIndicatorBrightnessModule._lastSILOffTimestampUs
- _OBJC_IVAR_$_CBIndicatorBrightnessModule._lastSILOnTimestampUs
- _OBJC_IVAR_$_CBRingLight._overridenByUser
- _OBJC_IVAR_$_VMDisplayModule._headroomRequestDelegate
- _OBJC_IVAR_$_VMDisplayModule._lastBrightnessTransaction
- __CFXLogHandle.log
- __CFXLogHandle.once
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_VMHeadroomRequestDelegate
- __OBJC_$_PROTOCOL_METHOD_TYPES_VMHeadroomRequestDelegate
- __OBJC_$_PROTOCOL_REFS_VMHeadroomRequestDelegate
- __OBJC_LABEL_PROTOCOL_$_VMHeadroomRequestDelegate
- __OBJC_PROTOCOL_$_VMHeadroomRequestDelegate
- ___18-[BLControl start]_block_invoke_7
- ___44-[CBDisplayContaineriOS copyPropertyForKey:]_block_invoke_2
- ___44-[CBDisplayContaineriOS copyPropertyForKey:]_block_invoke_3
- ___44-[CBDisplayContaineriOS copyPropertyForKey:]_block_invoke_4
- ___83-[VMDisplayModule initWithBrightnessControl:displayUUID:builtIn:delegate:andQueue:]_block_invoke_2
- ____CFXLogHandle_block_invoke
- ___block_descriptor_108_e8_32o40r_e33_v32?0"HIDServiceClient"8Q16^B24ls32l8r40l8
- ___block_descriptor_40_e8_32b_e32_v16?0r^{?=IIQQQQIBBBfffQIBQQf}8ls32l8
- ___block_descriptor_40_e8_32o_e19_v40?0{?=QIBBffff}8ls32l8
- _xpc_retain
CStrings:
+ "%@<%@>"
+ "%@@%@ with %@"
+ "-[BrightnessSystemClient unregisterObserver:]"
+ "AABTelemetrySnapshot"
+ "AOD"
+ "AUX NACK"
+ "AUX defer"
+ "AVService"
+ "Add unfiltered client %@"
+ "Adding module for display with ID = %d uuid:%@ builtIn:%d"
+ "Angle=%f"
+ "B1"
+ "B2"
+ "Backboardd restarted"
+ "BrightnessCommitUpdate"
+ "CBDisplayModuleExtGeneric"
+ "CBDisplayTelemetrySnapshot"
+ "CBIOAVServiceLookup"
+ "CECadence"
+ "CPMSCurrentHDRNits"
+ "Color filter display sync policy %s; valid services: %{public}@"
+ "ColorSync"
+ "ColorTelemetrySnapshot"
+ "CurrentLevel"
+ "Display on seeded by handoff — skipping snap to own curve"
+ "DisplayIntegrated"
+ "DisplayPanelPlacement"
+ "DisplayServicesBrightness"
+ "DisplayServicesBrightnessCommit"
+ "DisplayServicesCanChangeBrightness"
+ "DisplayServicesSetBrightnessSmooth"
+ "EDID candidate: ven=0x%04x prod=0x%04x ser=0x%08x | expected: ven=0x%04llx prod=0x%04llx ser=0x%08llx"
+ "EDID does not match this display, skipping"
+ "EDID too short (%ld bytes), skipping"
+ "EXBrightSILStateTrusted"
+ "ExtGeneric"
+ "ExtGeneric: display in %{public}@ mode for displayID=%u, not offering brightness control"
+ "ExtGeneric: display module already present for displayID=%u, ignoring arrival"
+ "ExtGeneric: failed to create module for displayID=%u"
+ "ExtGeneric: lookup already in flight for displayID=%u"
+ "ExtGeneric: module created, probing for displayID=%u"
+ "ExtGeneric: module failed to start for displayID=%u"
+ "ExtGeneric: no externalDisplayAttributes for displayID=%u, skipping"
+ "ExtGeneric: service lookup failed to start for displayID=%u"
+ "ExtGeneric: service terminated for displayID=%u, retiring module"
+ "ExtGeneric: starting lookup for displayID=%u (vid=0x%04x pid=0x%04x)"
+ "ExtGenericAvailability"
+ "ExtGenericFirstRead"
+ "ExtGenericReadControl"
+ "ExtGenericWriteControl"
+ "ExtGenericWriteGap"
+ "Generic non-LUT"
+ "Grimaldi lux cap = %.2f"
+ "HID service arrived after ExtGeneric fallback, retiring ExtGeneric module"
+ "HarmonyStrength"
+ "I2C NACK"
+ "I2C defer"
+ "IOAVClassMatching returned NULL"
+ "IOAVService"
+ "IOAVServiceCopyEDID failed (0x%x), skipping"
+ "IOAVServiceCreateWithService returned NULL, skipping"
+ "Ignoring %{public}@: expected %zu levels, got %lu"
+ "Ignoring %{public}@: not ascending: %{public}@"
+ "Ignoring negative CE cadence %f"
+ "IlluminanceToLuminanceAggregated_AOD: nits cap = %f, ceiling = %f, AOD L = %f >>> L %f"
+ "Initial thermal pressure level: %llu"
+ "Jumping to target indicator brightness: %f for reason: %s (forced=%d)"
+ "L_Max"
+ "L_Mid"
+ "L_Min"
+ "Loaded Restriction Dictionary (Dynamic Slider Configuration) from defaults (StoreDemoMode = %d): %@"
+ "M1"
+ "M2"
+ "MaxLevel"
+ "Multitouch event - X: %{private}f, Y: %{private}f, range: %{private}f, minor r: %{private}f, major r: %{private}f, touch: %{private}d, ALS[%d] obstruction %sdetected"
+ "Offline"
+ "Online (%p)"
+ "OverriddenByUser"
+ "Overriding Boot-nits: %.2f -> %.2f nits"
+ "Presets(%lu): always request max headroom = %d"
+ "Presets(%lu): maxPotentialEDRHeadroom: %@"
+ "Ramp too long"
+ "ReadAttempts"
+ "Render pipeline stalled"
+ "S_Max"
+ "S_Mid"
+ "S_Min"
+ "Semantic ambient lux levels: %{public}@"
+ "Setting CE inference cadence to %f s"
+ "SharedColorState"
+ "Swap stall state changed: stalled=%d (%u consecutive)"
+ "Thermal pressure critical"
+ "Thermal pressure level changed: %llu -> %llu"
+ "WPMatrix"
+ "WSDisplays: %{public}@"
+ "WriteGapMs"
+ "[%@]"
+ "[%@]cached strength: %.2f, confidence: %f"
+ "[BRT update: %s]: Begin slider drag"
+ "[BRT update: %s]: begin ramp L: %0.2f -> %0.2f P: %0.2f -> %0.2f (hwMax-perceptual) t: %f rate: %0.2f nits/s %0.2fhz"
+ "[CPMS] Current HDR brightness updated: %f -> %f"
+ "[CPMS] Sending nits cap ramp to display: target=%f duration=%fs start=%f"
+ "[CPMS] Using current HDR nits (%f) instead of cap (%f) for ramp duration calculation"
+ "[Color Mitigation] lux=%.1f nits=%.1f mitigated=%d ceEnabled=%d ttActive=%d ceAttempted=%d source=%s confidence=%.3f threshold=%.3f crossedThreshold=%d strength=%.3f"
+ "[Display Transition] ALS suppression OFF"
+ "[Display Transition] ALS suppression OFF - handling skipped"
+ "[Display Transition] ALS suppression ON"
+ "[Display] CPMS cap ramp: seeding origin %f -> %f (target %f, headroom %f)"
+ "[Display] CPMS ramp request: target=%f duration=%f start=%f"
+ "[Dynamic Slider] MAX - failed to convert thresholds or factors to a float vector"
+ "[Dynamic Slider] MAX - missing thresholds or factors"
+ "[Dynamic Slider] MAX - thresholds and factors differ in size (%zu vs %zu)"
+ "[Dynamic Slider] MAX - thresholds and factors need at least 1 entry"
+ "[Dynamic Slider] MAX - thresholds or factors are not arrays"
+ "[Dynamic Slider] MAX - thresholds or factors not sorted in ascending order"
+ "[Dynamic Slider] MIN - failed to convert thresholds or factors to a float vector"
+ "[Dynamic Slider] MIN - missing thresholds or factors"
+ "[Dynamic Slider] MIN - thresholds and factors differ in size (%zu vs %zu)"
+ "[Dynamic Slider] MIN - thresholds and factors need at least 1 entry"
+ "[Dynamic Slider] MIN - thresholds or factors are not arrays"
+ "[Dynamic Slider] MIN - thresholds or factors not sorted in ascending order"
+ "[Handoff] AOD in progress - dropping seeded harmony matrix"
+ "[Handoff] Color state captured. Target WP is %f/%f"
+ "[Handoff] Color sync should always arrive before display on"
+ "[Handoff] Display sync policy %s -> %s"
+ "[Handoff] Not enabling transition hold due to harmony being off"
+ "[Handoff] State is not ready to be transferred."
+ "[Handoff] angle at %.0f degrees, no dip below %.0f degrees for %.1fs - not a hinge-open motion, skipping grace period, fast-ramping target instead"
+ "[Handoff] applied seeded harmony matrix led to WP=%f/%f"
+ "[Handoff] color state from displayID=%lu to displayID=%lu"
+ "[Handoff] color state received - matrix=%s"
+ "[Handoff] color transition hold %s -> %s"
+ "[Handoff] color transition hold - not applying sample %{public}@"
+ "[Handoff] harmony not enabled - dropping seeded harmony matrix"
+ "[Handoff] source is exiting AOD - skipping grace period, fast-ramping target instead"
+ "[Handoff] source is in fast ramp - skipping grace period, fast-ramping target instead"
+ "[Harmony thresholds] 1.5D Harmony: deltauv=%f, uv_thr1(new_ramp)=%f, uv_thr2(interrupt)=%f Lux=%f"
+ "[Harmony thresholds] Mitigation triggered -> 1D Harmony: deltauv=%f, uv_thr1(new_ramp)=%f, uv_thr2(interrupt)=%f Lux=%f"
+ "[Linear Weighted] ALS services: %@"
+ "[Linear Weighted] service %p xy= %f | %f ratio=%f"
+ "[Observer] Adding %@"
+ "[Observer] Not adding %@ - no observable properties"
+ "[Observer] Observed keys 🔑: %@ - %@ + %@ = %@"
+ "[Observer] Refreshing %@"
+ "[Observer] Removing %@ since the set of properties become empty."
+ "[Observer] Unregistering %@"
+ "[Service:0x%llX] Failed to create CBHIDEvent -> dropping event"
+ "[dcpRoleID=%d] [ReadBack] Couldn't fetch SIL state!"
+ "[dcpRoleID=%d] [ReadBack] SIL=%d"
+ "[dcpRoleID=%d] [ReadBack] SIL=%d, sessionID=%u"
+ "[dcpRoleID=%d] [WillSend] SIL=%d"
+ "[dcpRoleID=%d] [WillSend] SIL=%d failed!"
+ "_S=%f"
+ "__ObjC.CBMultiPanelTelemetry"
+ "already tracking a matched IOAVService, skipping"
+ "bad checksum"
+ "bad reply"
+ "brightness control read failed for display %u: %{public}s (%{public}s 0x%08x) after %u attempts"
+ "color-sync"
+ "colorALSMask"
+ "colorX_%d"
+ "colorY_%d"
+ "colorZ_%d"
+ "com.apple.CoreBrightness.ColorEffects.%d"
+ "com.apple.demo-settings"
+ "commitBrightness: rejecting non-finite value"
+ "commitBrightness: slider=%.3f -> level %u/%u"
+ "content protection"
+ "content protection negotiating"
+ "control=0x%02x"
+ "control=0x%02x value=%u"
+ "copyPropertyForKey: \"%@\""
+ "copyPropertyForKey: unknown key, returning nil"
+ "crgb lookup: found=%d parsed=%d value=%d"
+ "dealloc: displayId=%u avService=%p"
+ "display"
+ "display %u online — brightness %u/%u (%.2f) after %u attempt(s)"
+ "display %u: %.0f ms since the first read, reading without checking %{public}s"
+ "display %u: %{public}s capped at %.0f ms"
+ "display %u: %{public}s must be a number of ms >= 0"
+ "display %u: %{public}s, deferring read for %.0f ms"
+ "display %u: %{public}s, probing brightness control again in %.0f ms"
+ "display %u: brightness control %{public}s"
+ "display %u: null message, reads now wait %.0f ms for the reply"
+ "display %u: probing brightness control, first read in %.0f ms"
+ "display %u: read control attempt %u/%u: %{public}s (%{public}s 0x%08x), retrying in %.0f ms"
+ "display %u: read control attempt %u: %{public}s (%{public}s 0x%08x), display busy, retrying in %.0f ms"
+ "display %u: stop (live %d, %u read attempt(s))"
+ "display %u: write control 0x%02x failed: %{public}s 0x%08x, level %u, brightness control off until reconnect"
+ "display %u: write control 0x%02x failed: %{public}s 0x%08x, level %u, failure %u/%u"
+ "display %u: write failed (%{public}s), writes now %.0f ms apart, were %.0f ms"
+ "display %u: writes %.0f ms apart, were %.0f ms"
+ "display busy"
+ "display=%u"
+ "display=%u available=%d"
+ "ext_generic_display_brightness"
+ "failed to create notification port"
+ "failed to register IOService notification: 0x%x"
+ "failed to watch the matched IOAVService for termination (0x%x), skipping"
+ "grimaldi-lux-cap"
+ "handleServiceArrival: service=%u"
+ "harmonyStrength"
+ "id=0x%lX location=%lu internal=%d orientation=%lu placement=%lu"
+ "init: avService=%p queue=%p"
+ "init: ven=0x%04llx prod=0x%04llx ser=0x%08llx"
+ "initialNits"
+ "invalid iterator"
+ "invalid refcon"
+ "late probe gave up after %u attempts: %{public}s (%{public}s 0x%08x)"
+ "late probe: attempt %u cur=%u -> %.3f"
+ "link down"
+ "lux_%d"
+ "matched IOAVService for display ven=0x%04llx prod=0x%04llx"
+ "matched IOAVService terminated for display ven=0x%04llx prod=0x%04llx"
+ "newStatusInfo: %@"
+ "not read"
+ "notify_get_state failed with %d for token %d"
+ "notify_register_dispatch failed with %d for %s"
+ "null message"
+ "ok"
+ "outcome=%{public}s attempts=%u elapsed=%.0fms"
+ "override-boot-brightness-nits"
+ "rampBrightness: rejecting non-finite value"
+ "rampBrightness: slider=%.3f -> %.3f, level %.1f -> %.1f over %.0f ms"
+ "read control 0x%02x: bad checksum %{public}.*P"
+ "read control 0x%02x: bad reply %{public}.*P"
+ "reply failed"
+ "request failed"
+ "requestDelegate is nil, cannot request brightness transaction"
+ "requestDelegate is nil, ignoring headroom request"
+ "restarted"
+ "result=%{public}s ret=0x%08x current=%u max=%u"
+ "ret=0x%08x"
+ "semantic-lux-levels"
+ "setProperty: key=\"%@\" value=%@ class=%@"
+ "significant-slider-change"
+ "skipping embedded display"
+ "stale handle"
+ "startNits"
+ "stopped"
+ "the link"
+ "triggers"
+ "trustedALS"
+ "unknown"
+ "unsupported"
+ "v16@?0@\"CBMultiPanelTelemetryState\"8"
+ "v16@?0@8"
+ "v16@?0r^{?=IIQQQQIBBBfffQIBQQfB}8"
+ "v24@?0@\"<CBHIDServiceProtocol>\"8^B16"
+ "v24@?0@\"CBALSNode\"8^B16"
+ "v32@?0@\"NSString\"8Q16^B24"
+ "v40@?0{?=QIBBBffff}8"
+ "write failures"
+ "write incomplete"
+ "\x81"
- "/var/mobile/Library/Preferences/com.apple.demo-settings"
- "ALS transition suppression: %s"
- "BrightnessRestrictions were loaded from CFPreferences (StoreDemoMode = %s)"
- "CPMSCurrentSDRNits"
- "Failed to load BrightnessRestrictions from CFPreferences (StoreDemoMode = %s)"
- "Ignore ALS with placement %d for panel with placement = %d"
- "IlluminanceToLuminanceAggregated_AOD: E(Lux) = %f | normal L(Nits) = %f | restricted normal L(Nits) = %f | AOD L(Nits) = %f >>> L %f"
- "InternalBuild"
- "Jumping to target indicator brightness: %f"
- "Multitouch event - X: %f, Y: %f, range: %f, minor r: %f, major r: %f, touch: %d, ALS[%d] obstruction %sdetected"
- "OverridenByUser"
- "Received angle %f"
- "Registered observer %@ with handle %@, properties %@. Subscribing to the following new keys: %@"
- "Removing observer %@ with handle %@. Unregistering the following keys: %@"
- "Setting PLT angle to %f"
- "The response didn't contain brightness or it had wrong type"
- "Transitioning to Flipbook, forcing NaN IB to CA!"
- "[%x]: _S=%f"
- "[CPMS] Current SDR brightness updated: %f -> %f"
- "[CPMS] Sending nits cap ramp to display: target=%f duration=%fs"
- "[CPMS] Using current SDR nits (%f) instead of cap (%f) for ramp duration calculation"
- "[Color Mitigation] lux=%.1f nits=%.1f mitigated=%d ceEnabled=%d ceAttempted=%d source=%s confidence=%.3f threshold=%.3f crossedThreshold=%d strength=%.3f"
- "[Display] CPMS ramp request: target=%f duration=%f"
- "[Handoff] source exiting AOD, not settled"
- "[Handoff] source in fast ramp, not settled"
- "[Handoff] source not settled - skip grace period"
- "[Harmony thresholds] 1.5D Harmony: uv_thr1(new_ramp)=%f, uv_thr2(interrupt)=%f Lux=%f"
- "[Harmony thresholds] Mitigation triggered -> 1D Harmony: uv_thr1(new_ramp)=%f, uv_thr2(interrupt)=%f Lux=%f"
- "[dcpRoleID=%d] SIL=%d, monotonicTimeUS=%llu. Sending to EXBright: %@."
- "error: unknown notification type (%@)"
- "headroomRequestDelegate is nil, ignoring headroom request"
- "id=0x%lX location=%lu internal=%d placement=%lu"
- "key=%@ (type=%tu) value=%@  block=%p queue=%p"
- "key=%@ property=%@ queue=%p clientBlock=%p"
- "no callback or queue available - ignoring notification"
- "v16@?0r^{?=IIQQQQIBBBfffQIBQQf}8"
- "v40@?0{?=QIBBffff}8"
```
