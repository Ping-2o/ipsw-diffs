## CoreBrightness

> `/System/Library/PrivateFrameworks/CoreBrightness.framework/CoreBrightness`

```diff

-2300.42.3.0.0
-  __TEXT.__text: 0x17ffdc
-  __TEXT.__objc_methlist: 0xdfb8
-  __TEXT.__cstring: 0xd475
-  __TEXT.__const: 0x1b788
-  __TEXT.__oslogstring: 0x1b5dd
-  __TEXT.__gcc_except_tab: 0x2a54
+2300.60.34.0.2
+  __TEXT.__text: 0x1898d4
+  __TEXT.__objc_methlist: 0xe390
+  __TEXT.__cstring: 0xd83a
+  __TEXT.__const: 0x1bbe8
+  __TEXT.__oslogstring: 0x1c2dd
+  __TEXT.__gcc_except_tab: 0x2ac8
   __TEXT.__dlopen_cstrs: 0x218
-  __TEXT.__swift5_typeref: 0xf3b
-  __TEXT.__constg_swiftt: 0xd64
+  __TEXT.__swift5_typeref: 0xf8c
+  __TEXT.__constg_swiftt: 0xd88
   __TEXT.__swift5_builtin: 0x118
-  __TEXT.__swift5_reflstr: 0xade
-  __TEXT.__swift5_fieldmd: 0x10f4
+  __TEXT.__swift5_reflstr: 0xaf4
+  __TEXT.__swift5_fieldmd: 0x111c
   __TEXT.__swift5_assocty: 0x288
   __TEXT.__swift5_proto: 0x328
-  __TEXT.__swift5_types: 0x138
+  __TEXT.__swift5_types: 0x13c
   __TEXT.__swift5_protos: 0x8
-  __TEXT.__swift5_capture: 0x3d0
+  __TEXT.__swift5_capture: 0x3e0
   __TEXT.__swift5_mpenum: 0x28
-  __TEXT.__unwind_info: 0x59e8
-  __TEXT.__eh_frame: 0xb90
+  __TEXT.__unwind_info: 0x5bb0
+  __TEXT.__eh_frame: 0xc40
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x32d8
-  __DATA_CONST.__objc_classlist: 0x7a0
+  __DATA_CONST.__const: 0x3438
+  __DATA_CONST.__objc_classlist: 0x7c8
   __DATA_CONST.__objc_catlist: 0x20
-  __DATA_CONST.__objc_protolist: 0x3a0
+  __DATA_CONST.__objc_protolist: 0x3b0
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0x5e28
+  __DATA_CONST.__objc_selrefs: 0x5fa0
   __DATA_CONST.__objc_protorefs: 0x158
-  __DATA_CONST.__objc_superrefs: 0x640
-  __DATA_CONST.__objc_arraydata: 0xda8
-  __DATA_CONST.__got: 0x800
-  __AUTH_CONST.__const: 0x3fc8
-  __AUTH_CONST.__cfstring: 0xeec0
-  __AUTH_CONST.__objc_const: 0x39520
+  __DATA_CONST.__objc_superrefs: 0x658
+  __DATA_CONST.__objc_arraydata: 0xdc0
+  __DATA_CONST.__got: 0x820
+  __AUTH_CONST.__const: 0x40b8
+  __AUTH_CONST.__cfstring: 0xf320
+  __AUTH_CONST.__objc_const: 0x3a5e0
   __AUTH_CONST.__weak_auth_got: 0x28
+  __AUTH_CONST.__objc_arrayobj: 0x468
   __AUTH_CONST.__objc_doubleobj: 0x80
   __AUTH_CONST.__objc_intobj: 0xdc8
-  __AUTH_CONST.__objc_arrayobj: 0x450
   __AUTH_CONST.__objc_floatobj: 0x1b0
   __AUTH_CONST.__objc_dictobj: 0x5f0
-  __AUTH_CONST.__auth_got: 0x13b0
-  __AUTH.__objc_data: 0x2d30
-  __AUTH.__data: 0x788
-  __DATA.__objc_ivar: 0x18c0
-  __DATA.__data: 0x351c0
-  __DATA.__bss: 0x6b50
+  __AUTH_CONST.__auth_got: 0x1430
+  __AUTH.__objc_data: 0x2f00
+  __AUTH.__data: 0x7d8
+  __DATA.__objc_ivar: 0x1964
+  __DATA.__data: 0x352a8
+  __DATA.__bss: 0x6b80
   __DATA.__common: 0x10
   __DATA_DIRTY.__objc_data: 0x2238
   __DATA_DIRTY.__data: 0x4e8

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 9152
-  Symbols:   10797
-  CStrings:  4925
+  Functions: 9380
+  Symbols:   10991
+  CStrings:  5057
 
Symbols:
+ +[CBDisplayContaineriOS brightnessFrom:]
+ -[CBALSService orientation]
+ -[CBColorFilter frontPlacement]
+ -[CBColorFilter setSyncDisplayPolicy:]
+ -[CBColorFilter syncDisplayPolicy]
+ -[CBColorModuleShared applyALSSelectionPolicies]
+ -[CBColorModuleShared applySeededWPMatrix]
+ -[CBColorModuleShared colorSyncPropertyHandler:]
+ -[CBColorModuleShared copyColorSyncState]
+ -[CBColorModuleShared copyTelemetrySnapshot]
+ -[CBColorModuleShared displayTransitionSuppressionPropertyHandler:]
+ -[CBColorModuleShared displayTransitionSyncModePropertyHandler:]
+ -[CBDisplayBrightnessClient .cxx_construct]
+ -[CBDisplayBrightnessClient .cxx_destruct]
+ -[CBDisplayBrightnessClient brightnessObserver]
+ -[CBDisplayContaineriOS .cxx_construct]
+ -[CBDisplayContaineriOS copyPropertyForKeyNoQueue:]
+ -[CBDisplayContaineriOS copyTelemetrySnapshot]
+ -[CBDisplayContaineriOS handleExtGenericAvailability:from:]
+ -[CBDisplayContaineriOS initialiseExtGenericDisplay]
+ -[CBDisplayContaineriOS tearDownExtGenericDisplay]
+ -[CBDisplayModuleExtGeneric announceAvailability:]
+ -[CBDisplayModuleExtGeneric commitBrightness:]
+ -[CBDisplayModuleExtGeneric copyPropertyForKey:]
+ -[CBDisplayModuleExtGeneric dealloc]
+ -[CBDisplayModuleExtGeneric displayMode]
+ -[CBDisplayModuleExtGeneric endFirstReadSignpost:]
+ -[CBDisplayModuleExtGeneric firstReadSucceededWithCurrent:max:]
+ -[CBDisplayModuleExtGeneric handleDisplayModeUpdate:withDuration:callback:]
+ -[CBDisplayModuleExtGeneric handleFirstRead:linkNotReady:]
+ -[CBDisplayModuleExtGeneric handleNotificationForKey:withProperty:]
+ -[CBDisplayModuleExtGeneric initWithService:andQueue:andDisplayId:]
+ -[CBDisplayModuleExtGeneric newStatusInfo]
+ -[CBDisplayModuleExtGeneric performFirstRead]
+ -[CBDisplayModuleExtGeneric probeBrightnessAttempt:]
+ -[CBDisplayModuleExtGeneric scheduleFirstReadAfter:]
+ -[CBDisplayModuleExtGeneric setDisplayMode:]
+ -[CBDisplayModuleExtGeneric setProperty:forKey:]
+ -[CBDisplayModuleExtGeneric start]
+ -[CBDisplayModuleExtGeneric stop]
+ -[CBDisplayModuleExtGeneric writeControl:value:]
+ -[CBIOAVServiceLookup dealloc]
+ -[CBIOAVServiceLookup edidBytesMatchDisplay:]
+ -[CBIOAVServiceLookup handleServiceArrival:]
+ -[CBIOAVServiceLookup initWithVendorId:productId:serialNumber:queue:]
+ -[CBIOAVServiceLookup registerNotificationBlock:]
+ -[CBIOAVServiceLookup start]
+ -[CBIOAVServiceLookup stop]
+ -[CBIOAVServiceLookup unregisterNotificationBlock]
+ -[CBSliderMappingGenericMac configureSegmentCoefficients]
+ -[CBSliderMappingGenericMac copyStatusInfo]
+ -[CBSliderMappingGenericMac initWithPanelParameters:]
+ -[CBSliderMappingGenericMac nitsForSlider:]
+ -[CBSliderMappingGenericMac sliderForNits:]
+ -[CBSliderMappingGenericMac validateParameters]
+ GCC_except_table113
+ GCC_except_table122
+ GCC_except_table130
+ GCC_except_table137
+ GCC_except_table142
+ GCC_except_table145
+ GCC_except_table171
+ GCC_except_table201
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
+ _OBJC_CLASS_$_CBSliderMappingGenericMac
+ _OBJC_IVAR_$_CBALSService._orientation
+ _OBJC_IVAR_$_CBColorFilter._syncDisplayPolicy
+ _OBJC_IVAR_$_CBColorModuleShared._colorSelectionPolicyNative
+ _OBJC_IVAR_$_CBColorModuleShared._colorSelectionPolicySync
+ _OBJC_IVAR_$_CBColorModuleShared._firstALSSelectionPolicyNative
+ _OBJC_IVAR_$_CBColorModuleShared._firstALSSelectionPolicySync
+ _OBJC_IVAR_$_CBColorModuleShared._seededHarmonyMatrix
+ _OBJC_IVAR_$_CBColorModuleShared._syncDisplayPolicy
+ _OBJC_IVAR_$_CBColorModuleShared._transitionHold
+ _OBJC_IVAR_$_CBDisplayBrightnessClient._brightnessGranularity
+ _OBJC_IVAR_$_CBDisplayBrightnessClient._brightnessObserver
+ _OBJC_IVAR_$_CBDisplayBrightnessClient._lastBrightness
+ _OBJC_IVAR_$_CBDisplayBrightnessClient._observerLock
+ _OBJC_IVAR_$_CBDisplayContaineriOS._cachedSlider
+ _OBJC_IVAR_$_CBDisplayContaineriOS._extGenericModuleActive
+ _OBJC_IVAR_$_CBDisplayContaineriOS._extGenericServiceLookup
+ _OBJC_IVAR_$_CBDisplayContaineriOS._significantSliderChange
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._avService
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._displayId
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._displayMode
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._firstReadAttempts
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._firstReadGeneration
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._firstReadSignpost
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._firstReadStart
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._linkWaitExpired
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._live
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._logHandle
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._maxLevel
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._slider
+ _OBJC_IVAR_$_CBDisplayModuleExtGeneric._userBrightness
+ _OBJC_IVAR_$_CBIOAVServiceLookup._foundBlock
+ _OBJC_IVAR_$_CBIOAVServiceLookup._logHandle
+ _OBJC_IVAR_$_CBIOAVServiceLookup._notificationPort
+ _OBJC_IVAR_$_CBIOAVServiceLookup._productId
+ _OBJC_IVAR_$_CBIOAVServiceLookup._queue
+ _OBJC_IVAR_$_CBIOAVServiceLookup._serialNumber
+ _OBJC_IVAR_$_CBIOAVServiceLookup._serviceIterator
+ _OBJC_IVAR_$_CBIOAVServiceLookup._vendorId
+ _OBJC_IVAR_$_CBIndicatorBrightnessModule._lastSILOffRequestTimestampUs
+ _OBJC_IVAR_$_CBIndicatorBrightnessModule._lastSILOnRequestTimestampUs
+ _OBJC_IVAR_$_CBSliderMappingGenericMac._b1
+ _OBJC_IVAR_$_CBSliderMappingGenericMac._b2
+ _OBJC_IVAR_$_CBSliderMappingGenericMac._m1
+ _OBJC_IVAR_$_CBSliderMappingGenericMac._m2
+ _OBJC_IVAR_$_CBSliderMappingGenericMac._panelParameters
+ _OBJC_IVAR_$_VMDisplayModule._requestDelegate
+ _OBJC_METACLASS_$_CBDisplayModuleExtGeneric
+ _OBJC_METACLASS_$_CBIOAVServiceLookup
+ _OBJC_METACLASS_$_CBMultiPanelTelemetry
+ _OBJC_METACLASS_$_CBMultiPanelTelemetryState
+ _OBJC_METACLASS_$_CBSliderMappingGenericMac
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
+ __OBJC_$_INSTANCE_METHODS_CBDisplayModuleExtGeneric
+ __OBJC_$_INSTANCE_METHODS_CBIOAVServiceLookup
+ __OBJC_$_INSTANCE_METHODS_CBSliderMappingGenericMac
+ __OBJC_$_INSTANCE_VARIABLES_CBDisplayModuleExtGeneric
+ __OBJC_$_INSTANCE_VARIABLES_CBIOAVServiceLookup
+ __OBJC_$_INSTANCE_VARIABLES_CBSliderMappingGenericMac
+ __OBJC_$_PROP_LIST_CBDisplayBrightnessClientProtocol
+ __OBJC_$_PROP_LIST_CBDisplayModuleExtGeneric
+ __OBJC_$_PROP_LIST_CBIOAVServiceLookup
+ __OBJC_$_PROP_LIST_CBSliderMappingGenericMac
+ __OBJC_$_PROTOCOL_CLASS_METHODS_CBDisplayBrightnessClientProtocol
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CBServiceLookupProtocol
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CBSliderMapping
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_VMRequestDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CBServiceLookupProtocol
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CBSliderMapping
+ __OBJC_$_PROTOCOL_METHOD_TYPES_VMRequestDelegate
+ __OBJC_$_PROTOCOL_REFS_CBServiceLookupProtocol
+ __OBJC_$_PROTOCOL_REFS_CBSliderMapping
+ __OBJC_$_PROTOCOL_REFS_VMRequestDelegate
+ __OBJC_CLASS_PROTOCOLS_$_CBDisplayModuleExtGeneric
+ __OBJC_CLASS_PROTOCOLS_$_CBIOAVServiceLookup
+ __OBJC_CLASS_PROTOCOLS_$_CBSliderMappingGenericMac
+ __OBJC_CLASS_RO_$_CBDisplayModuleExtGeneric
+ __OBJC_CLASS_RO_$_CBIOAVServiceLookup
+ __OBJC_CLASS_RO_$_CBSliderMappingGenericMac
+ __OBJC_LABEL_PROTOCOL_$_CBServiceLookupProtocol
+ __OBJC_LABEL_PROTOCOL_$_CBSliderMapping
+ __OBJC_LABEL_PROTOCOL_$_VMRequestDelegate
+ __OBJC_METACLASS_RO_$_CBDisplayModuleExtGeneric
+ __OBJC_METACLASS_RO_$_CBIOAVServiceLookup
+ __OBJC_METACLASS_RO_$_CBSliderMappingGenericMac
+ __OBJC_PROTOCOL_$_CBServiceLookupProtocol
+ __OBJC_PROTOCOL_$_CBSliderMapping
+ __OBJC_PROTOCOL_$_VMRequestDelegate
+ __PROPERTIES_CBMultiPanelTelemetryState
+ __ZL11readControlP13__IOAVServicehPU19objcproto9OS_os_log8NSObject
+ __ZL12kReadBackoff
+ __ZL16ioReturnToStringi
+ __ZN14CoreBrightnessL14sbimLimitsJ51xE
+ __ZN4AABC30UpdateMultiPanelTelemetryStateEP26CBMultiPanelTelemetryState
+ ___42-[CBDisplayModuleExtGeneric newStatusInfo]_block_invoke
+ ___45-[CBDisplayModuleExtGeneric performFirstRead]_block_invoke
+ ___45-[CBDisplayModuleExtGeneric performFirstRead]_block_invoke_2
+ ___51-[CBDisplayContaineriOS copyPropertyForKeyNoQueue:]_block_invoke
+ ___51-[CBDisplayContaineriOS copyPropertyForKeyNoQueue:]_block_invoke_2
+ ___52-[CBDisplayContaineriOS initialiseExtGenericDisplay]_block_invoke
+ ___52-[CBDisplayModuleExtGeneric probeBrightnessAttempt:]_block_invoke
+ ___52-[CBDisplayModuleExtGeneric scheduleFirstReadAfter:]_block_invoke
+ ___59-[CBDisplayContaineriOS handleExtGenericAvailability:from:]_block_invoke
+ ___CBU_isExtGenericDisplayEnabled_block_invoke
+ ___IOAVClassMatching
+ ____CFXSharedLogHandle_block_invoke
+ ____ZN4AABC15registerDisplayEP9__DisplayP16CBDisplayContext_block_invoke
+ ____ZN4AABC30UpdateMultiPanelTelemetryStateEP26CBMultiPanelTelemetryState_block_invoke
+ ___block_descriptor_40_e36_v16?0"CBMultiPanelTelemetryState"8l
+ ___block_descriptor_40_e8_32o_e35_v24?0^{__IOHIDServiceClient=}8^v16ls32l8
+ ___block_descriptor_40_e8_32w_e8_v16?08lw32l8
+ ___block_descriptor_48_e8_32o40r_e25_v32?0"NSString"8Q16^B24ls32l8r40l8
+ ___block_descriptor_48_e8_32w40w_e11_v24?0816lw32l8w40l8
+ ___block_descriptor_65_e8_32o40o_e5_v8?0ls32l8s40l8
+ ___block_descriptor_68_e8_32o_e5_v8?0ls32l8
+ ___swift_memcpy21_8
+ _kCBDisplayBrightnessValue
+ _objc_copyWeak
+ _objc_destroyWeak
+ _objc_initWeak
+ _objc_loadWeak
+ _objc_storeWeak
+ _os_release
+ _os_variant_has_internal_content
+ _serviceArrivalCallback
+ _symbolic Sf1x_Sf1ySf1ztSg
+ _symbolic So26CBMultiPanelTelemetryStateCIeyBy_
+ _symbolic _____ 14CoreBrightness9ALSSample33_ADFF7477EA2E5A35BDDA6C6C9A26C148LLV
+ _symbolic _____y__________G s18_DictionaryStorageC s5Int32V 14CoreBrightness9ALSSample33_ADFF7477EA2E5A35BDDA6C6C9A26C148LLV
+ _type_layout_string 14CoreBrightness9ALSSample33_ADFF7477EA2E5A35BDDA6C6C9A26C148LLV
- GCC_except_table100
- GCC_except_table102
- GCC_except_table111
- GCC_except_table120
- GCC_except_table123
- GCC_except_table135
- GCC_except_table136
- GCC_except_table169
- GCC_except_table198
- GCC_except_table47
- GCC_except_table84
- _OBJC_IVAR_$_CBDisplayBrightnessClient._observers
- _OBJC_IVAR_$_CBIndicatorBrightnessModule._lastSILOffTimestampUs
- _OBJC_IVAR_$_CBIndicatorBrightnessModule._lastSILOnTimestampUs
- _OBJC_IVAR_$_VMDisplayModule._headroomRequestDelegate
- _OBJC_IVAR_$_VMDisplayModule._lastBrightnessTransaction
- __CFXLogHandle.log
- __CFXLogHandle.once
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_VMHeadroomRequestDelegate
- __OBJC_$_PROTOCOL_METHOD_TYPES_VMHeadroomRequestDelegate
- __OBJC_$_PROTOCOL_REFS_VMHeadroomRequestDelegate
- __OBJC_LABEL_PROTOCOL_$_VMHeadroomRequestDelegate
- __OBJC_PROTOCOL_$_VMHeadroomRequestDelegate
- ___44-[CBDisplayContaineriOS copyPropertyForKey:]_block_invoke_2
- ___44-[CBDisplayContaineriOS copyPropertyForKey:]_block_invoke_3
- ___44-[CBDisplayContaineriOS copyPropertyForKey:]_block_invoke_4
- ____CFXLogHandle_block_invoke
- _xpc_retain
CStrings:
+ "AABTelemetrySnapshot"
+ "AOD"
+ "AVService"
+ "B1"
+ "B2"
+ "CBDisplayTelemetrySnapshot"
+ "Color filter display sync policy %s; valid services: %{public}@"
+ "ColorSync"
+ "ColorTelemetrySnapshot"
+ "CurrentLevel"
+ "DisplayServicesBrightness"
+ "DisplayServicesBrightnessCommit"
+ "DisplayServicesCanChangeBrightness"
+ "DisplayServicesSetBrightnessSmooth"
+ "EDID candidate: ven=0x%04x prod=0x%04x ser=0x%08x | expected: ven=0x%04llx prod=0x%04llx ser=0x%08llx"
+ "EDID does not match this display, skipping"
+ "EDID too short (%ld bytes), skipping"
+ "ExtGeneric"
+ "ExtGeneric: display module already present for displayID=%u, ignoring arrival"
+ "ExtGeneric: failed to create module for displayID=%u"
+ "ExtGeneric: lookup already in flight for displayID=%u"
+ "ExtGeneric: module created, probing for displayID=%u"
+ "ExtGeneric: module failed to start for displayID=%u"
+ "ExtGeneric: no externalDisplayAttributes for displayID=%u, skipping"
+ "ExtGeneric: service lookup failed to start for displayID=%u"
+ "ExtGeneric: starting lookup for displayID=%u (vid=0x%04x pid=0x%04x)"
+ "ExtGenericAvailability"
+ "ExtGenericFirstRead"
+ "ExtGenericReadControl"
+ "ExtGenericWriteControl"
+ "Generic non-LUT"
+ "HID service arrived after ExtGeneric fallback, retiring ExtGeneric module"
+ "IOAVClassMatching returned NULL"
+ "IOAVService"
+ "IOAVServiceCopyEDID failed (0x%x), skipping"
+ "IOAVServiceCreateWithService returned NULL, skipping"
+ "L_Max"
+ "L_Mid"
+ "L_Min"
+ "M1"
+ "M2"
+ "MaxLevel"
+ "Multitouch event - X: %{private}f, Y: %{private}f, range: %{private}f, minor r: %{private}f, major r: %{private}f, touch: %{private}d, ALS[%d] obstruction %sdetected"
+ "NACK"
+ "Offline"
+ "Online (%p)"
+ "ReadAttempts"
+ "S_Max"
+ "S_Mid"
+ "S_Min"
+ "SharedColorState"
+ "WPMatrix"
+ "[Handoff] AOD in progress - dropping seeded harmony matrix"
+ "[Handoff] Color state captured. Target WP is %f/%f"
+ "[Handoff] Color sync should always arrive before display on"
+ "[Handoff] Display sync policy %s -> %s"
+ "[Handoff] Not enabling transition hold due to harmony being off"
+ "[Handoff] State is not ready to be transferred."
+ "[Handoff] applied seeded harmony matrix led to WP=%f/%f"
+ "[Handoff] color state from displayID=%lu to displayID=%lu"
+ "[Handoff] color state received - matrix=%s"
+ "[Handoff] color transition hold %s -> %s"
+ "[Handoff] color transition hold - not applying sample %{public}@"
+ "[Handoff] harmony not enabled - dropping seeded harmony matrix"
+ "[Harmony thresholds] 1.5D Harmony: deltauv=%f, uv_thr1(new_ramp)=%f, uv_thr2(interrupt)=%f Lux=%f"
+ "[Harmony thresholds] Mitigation triggered -> 1D Harmony: deltauv=%f, uv_thr1(new_ramp)=%f, uv_thr2(interrupt)=%f Lux=%f"
+ "[Linear Weighted] ALS services: %@"
+ "[Linear Weighted] service %p xy= %f | %f ratio=%f"
+ "[Service:0x%llX] Failed to create CBHIDEvent -> dropping event"
+ "__ObjC.CBMultiPanelTelemetry"
+ "bad reply"
+ "brightness control read failed for display %u: %{public}s (%{public}s 0x%08x) after %u attempts"
+ "color-sync"
+ "colorALSMask"
+ "colorX_%d"
+ "colorY_%d"
+ "colorZ_%d"
+ "com.apple.CoreBrightness.CBDisplayModuleExtGeneric"
+ "com.apple.CoreBrightness.CBIOAVServiceLookup"
+ "com.apple.CoreBrightness.ColorEffects.%d"
+ "com.apple.CoreBrightness.ExtGeneric"
+ "commitBrightness: rejecting non-finite value"
+ "commitBrightness: slider=%.3f -> level %u/%u"
+ "content protection negotiating"
+ "control=0x%02x"
+ "control=0x%02x value=%u"
+ "copyPropertyForKey: \"%@\""
+ "copyPropertyForKey: unknown key, returning nil"
+ "dealloc: displayId=%u avService=%p"
+ "defer"
+ "display"
+ "display %u online — brightness %u/%u (%.2f) after %u attempt(s)"
+ "display %u: %.0f ms since start, reading without checking the link"
+ "display %u: %{public}s, deferring read for %.0f ms"
+ "display %u: brightness control %{public}s"
+ "display %u: probing brightness control, first read in %.0f ms"
+ "display %u: read control attempt %u/%u: %{public}s (%{public}s 0x%08x), retrying in %.0f ms"
+ "display %u: stop (live %d, %u read attempt(s))"
+ "display %u: write control 0x%02x failed: %{public}s 0x%08x, level %u"
+ "display=%u"
+ "display=%u available=%d"
+ "ext_generic_display_brightness"
+ "failed to create notification port"
+ "failed to register IOService notification: 0x%x"
+ "handleServiceArrival: service=%u"
+ "harmonyStrength"
+ "id=0x%lX location=%lu internal=%d orientation=%lu placement=%lu"
+ "init: avService=%p queue=%p"
+ "init: ven=0x%04llx prod=0x%04llx ser=0x%08llx"
+ "invalid iterator"
+ "invalid refcon"
+ "late probe gave up after %d attempts"
+ "late probe: attempt %d cur=%u -> %.3f"
+ "link down"
+ "lux_%d"
+ "matched IOAVService for display ven=0x%04llx prod=0x%04llx"
+ "newStatusInfo: %@"
+ "not read"
+ "ok"
+ "outcome=%{public}s attempts=%u elapsed=%.0fms"
+ "read control 0x%02x: bad reply %{public}.*P"
+ "reply failed"
+ "request failed"
+ "requestDelegate is nil, cannot request brightness transaction"
+ "requestDelegate is nil, ignoring headroom request"
+ "result=%{public}s ret=0x%08x current=%u max=%u"
+ "ret=0x%08x"
+ "setProperty: key=\"%@\" value=%@ class=%@"
+ "significant-slider-change"
+ "skipping embedded display"
+ "stale handle"
+ "stopped"
+ "triggers"
+ "trustedALS"
+ "unknown"
+ "v16@?0@\"CBMultiPanelTelemetryState\"8"
+ "v16@?0@8"
+ "v32@?0@\"NSString\"8Q16^B24"
+ "write incomplete"
+ "writeControl: opcode=0x%02x value=%u (avService=%p)"
+ "\x81"
- "Ignore ALS with placement %d for panel with placement = %d"
- "InternalBuild"
- "Multitouch event - X: %f, Y: %f, range: %f, minor r: %f, major r: %f, touch: %d, ALS[%d] obstruction %sdetected"
- "The response didn't contain brightness or it had wrong type"
- "[Harmony thresholds] 1.5D Harmony: uv_thr1(new_ramp)=%f, uv_thr2(interrupt)=%f Lux=%f"
- "[Harmony thresholds] Mitigation triggered -> 1D Harmony: uv_thr1(new_ramp)=%f, uv_thr2(interrupt)=%f Lux=%f"
- "headroomRequestDelegate is nil, cannot request brightness transaction"
- "headroomRequestDelegate is nil, ignoring headroom request"
- "id=0x%lX location=%lu internal=%d placement=%lu"
```
