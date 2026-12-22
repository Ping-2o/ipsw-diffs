## AttentionAwareness

> `/System/Library/PrivateFrameworks/AttentionAwareness.framework/AttentionAwareness`

```diff

-265.0.3.0.0
-  __TEXT.__text: 0x374e0
-  __TEXT.__objc_methlist: 0x281c
-  __TEXT.__const: 0x200
-  __TEXT.__gcc_except_tab: 0x884
-  __TEXT.__oslogstring: 0x5832
-  __TEXT.__cstring: 0x4186
-  __TEXT.__unwind_info: 0xd48
+265.60.4.0.3
+  __TEXT.__text: 0x3ec20
+  __TEXT.__objc_methlist: 0x2a8c
+  __TEXT.__const: 0x5f4
+  __TEXT.__cstring: 0x463d
+  __TEXT.__swift5_typeref: 0x13c
+  __TEXT.__swift5_capture: 0xf0
+  __TEXT.__swift5_reflstr: 0x8a
+  __TEXT.__swift5_assocty: 0x30
+  __TEXT.__constg_swiftt: 0x14c
+  __TEXT.__swift5_builtin: 0x28
+  __TEXT.__swift5_fieldmd: 0x5c
+  __TEXT.__swift5_proto: 0x28
+  __TEXT.__swift5_types: 0x10
+  __TEXT.__swift_as_entry: 0x24
+  __TEXT.__swift_as_ret: 0x18
+  __TEXT.__swift_as_cont: 0x18
+  __TEXT.__gcc_except_tab: 0x8c4
+  __TEXT.__oslogstring: 0x5fd0
+  __TEXT.__unwind_info: 0xf90
+  __TEXT.__eh_frame: 0x2f0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xe48
-  __DATA_CONST.__objc_classlist: 0x128
+  __DATA_CONST.__const: 0xef0
+  __DATA_CONST.__objc_classlist: 0x148
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0xe8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1450
+  __DATA_CONST.__objc_selrefs: 0x1580
   __DATA_CONST.__objc_protorefs: 0x20
-  __DATA_CONST.__objc_superrefs: 0x110
+  __DATA_CONST.__objc_superrefs: 0x120
   __DATA_CONST.__objc_arraydata: 0x40
-  __DATA_CONST.__got: 0x228
-  __AUTH_CONST.__const: 0x448
-  __AUTH_CONST.__cfstring: 0x1da0
-  __AUTH_CONST.__objc_const: 0x5270
+  __DATA_CONST.__got: 0x2c8
+  __AUTH_CONST.__const: 0x730
+  __AUTH_CONST.__cfstring: 0x1f40
+  __AUTH_CONST.__objc_const: 0x57c8
   __AUTH_CONST.__weak_auth_got: 0x8
   __AUTH_CONST.__objc_intobj: 0xd8
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x50
-  __DATA.__objc_ivar: 0x54c
-  __DATA.__data: 0xae0
-  __DATA.__bss: 0x90
-  __DATA_DIRTY.__objc_data: 0xb40
-  __DATA_DIRTY.__data: 0x8
-  __DATA_DIRTY.__bss: 0x138
+  __AUTH_CONST.__auth_got: 0x750
+  __AUTH.__objc_data: 0x130
+  __DATA.__objc_ivar: 0x58c
+  __DATA.__data: 0xb78
+  __DATA.__bss: 0x5f0
+  __DATA_DIRTY.__objc_data: 0xd28
+  __DATA_DIRTY.__data: 0x68
+  __DATA_DIRTY.__bss: 0x140
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreMotion.framework/CoreMotion

   - /System/Library/PrivateFrameworks/BiometricKit.framework/BiometricKit
   - /System/Library/PrivateFrameworks/CoreAnalytics.framework/CoreAnalytics
   - /System/Library/PrivateFrameworks/PowerLog.framework/PowerLog
+  - /System/Library/PrivateFrameworks/WirelessPerception.framework/WirelessPerception
+  - /System/Library/PrivateFrameworks/WirelessPerceptionRuntime.framework/WirelessPerceptionRuntime
   - /usr/lib/libAccessibility.dylib
   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
+  - /usr/lib/swift/libswiftCore.dylib
   - /usr/lib/swift/libswiftCoreFoundation.dylib
   - /usr/lib/swift/libswiftDispatch.dylib
   - /usr/lib/swift/libswiftObjectiveC.dylib
   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
+  - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 3FE0723D-E84D-3A31-9873-37472B9E0303
-  Functions: 973
-  Symbols:   2134
-  CStrings:  857
+  UUID: 393299A8-21ED-3C1C-9685-B44C97E4874F
+  Functions: 1176
+  Symbols:   2330
+  CStrings:  924
 
Symbols:
+ +[AWWifiMotionDetectAttentionEvent supportsSecureCoding]
+ +[WirelessPerceptionEngine isWirelessPerceptionSupported]
+ +[WirelessPerceptionEngine sharedEngine]
+ -[AWAVFoundationAttentionStreamer setInnerDisplayActive:]
+ -[AWAttentionAwareService innerDisplayStateChanging:]
+ -[AWAttentionSampler setInnerDisplayActive:]
+ -[AWAttentionStreamer setInnerDisplayStateWithMask:innerDisplayActive:]
+ -[AWFaceDetectAttentionEvent eyeWearConfidence]
+ -[AWFaceDetectAttentionEvent eyesClosedConfidence]
+ -[AWFaceDetectAttentionEvent eyesOccludedConfidence]
+ -[AWFaceDetectAttentionEvent eyesOpenConfidence]
+ -[AWFaceDetectAttentionEvent maskConfidence]
+ -[AWPearlAttentionSampler setInnerDisplayActive:]
+ -[AWRemoteClient isWifiMotionDetectClient]
+ -[AWRemoteClient notifyWifiMotionDetectEvent:motionDetected:timestamp:]
+ -[AWScheduler handleWirelessPerceptionEvent:]
+ -[AWScheduler innerDisplayStateChanging:]
+ -[AWScheduler shouldActivateWifiMotionDetect]
+ -[AWWifiMotionDetectAttentionEvent description]
+ -[AWWifiMotionDetectAttentionEvent encodeWithCoder:]
+ -[AWWifiMotionDetectAttentionEvent initWithCoder:]
+ -[AWWifiMotionDetectAttentionEvent initWithTimestamp:tagIndex:motionDetected:]
+ -[AWWifiMotionDetectAttentionEvent motionDetected]
+ -[AWWifiMotionDetectAttentionEvent validateMask]
+ -[ScreenStateObserver backlight:activatingWithEvent:]
+ -[ScreenStateObserver backlight:deactivatingWithEvent:]
+ -[ScreenStateObserver dealloc]
+ -[ScreenStateObserver observeValueForKeyPath:ofObject:change:context:]
+ -[ScreenStateObserver startObservingPrimaryDisplayRegion]
+ -[ScreenStateObserver updateDisplayState:]
+ -[WirelessPerceptionEngine .cxx_destruct]
+ -[WirelessPerceptionEngine cancelRetryTimer]
+ -[WirelessPerceptionEngine dealloc]
+ -[WirelessPerceptionEngine initWithQueue:]
+ -[WirelessPerceptionEngine registerCallbackBlock:]
+ -[WirelessPerceptionEngine scheduleRetry]
+ -[WirelessPerceptionEngine setupAndStartWirelessPerception]
+ -[WirelessPerceptionEngine stopWirelessPerception]
+ GCC_except_table121
+ GCC_except_table167
+ GCC_except_table168
+ GCC_except_table172
+ GCC_except_table189
+ GCC_except_table208
+ GCC_except_table214
+ GCC_except_table239
+ GCC_except_table273
+ GCC_except_table297
+ GCC_except_table359
+ GCC_except_table371
+ GCC_except_table390
+ GCC_except_table453
+ GCC_except_table47
+ GCC_except_table49
+ GCC_except_table51
+ GCC_except_table53
+ GCC_except_table540
+ GCC_except_table546
+ GCC_except_table55
+ GCC_except_table551
+ GCC_except_table555
+ GCC_except_table559
+ GCC_except_table564
+ GCC_except_table568
+ GCC_except_table57
+ GCC_except_table572
+ GCC_except_table639
+ GCC_except_table663
+ GCC_except_table736
+ GCC_except_table85
+ GCC_except_table890
+ GCC_except_table922
+ GCC_except_table926
+ GCC_except_table930
+ GCC_except_table933
+ GCC_except_table935
+ GCC_except_table937
+ GCC_except_table938
+ GCC_except_table948
+ GCC_except_table950
+ GCC_except_table955
+ GCC_except_table961
+ GCC_except_table963
+ _CFPreferencesGetAppBooleanValue
+ _MGIsDeviceOfType
+ _NSKeyValueChangeNewKey
+ _OBJC_CLASS_$_AWWifiMotionDetectAttentionEvent
+ _OBJC_CLASS_$_WirelessPerceptionEngine
+ _OBJC_CLASS_$__TtC18AttentionAwareness24WirelessPerceptionHelper
+ _OBJC_CLASS_$__TtC18AttentionAwareness24WirelessPerceptionOutput
+ _OBJC_IVAR_$_AVFoundationOperation._frames
+ _OBJC_IVAR_$_AWAVFoundationAttentionStreamer._innerDisplayActive
+ _OBJC_IVAR_$_AWFaceDetectAttentionEvent._eyeWearConfidence
+ _OBJC_IVAR_$_AWFaceDetectAttentionEvent._eyesClosedConfidence
+ _OBJC_IVAR_$_AWFaceDetectAttentionEvent._eyesOccludedConfidence
+ _OBJC_IVAR_$_AWFaceDetectAttentionEvent._eyesOpenConfidence
+ _OBJC_IVAR_$_AWFaceDetectAttentionEvent._maskConfidence
+ _OBJC_IVAR_$_AWPearlAttentionSampler._innerDisplayActive
+ _OBJC_IVAR_$_AWRemoteClient._firstWifiMotionEventDelivered
+ _OBJC_IVAR_$_AWScheduler._wifiMotionDetectStarted
+ _OBJC_IVAR_$_AWScheduler._wirelessPerceptionEngine
+ _OBJC_IVAR_$_AWWifiMotionDetectAttentionEvent._motionDetected
+ _OBJC_IVAR_$_ScreenStateObserver._avdevice
+ _OBJC_IVAR_$_ScreenStateObserver._innerDisplayActive
+ _OBJC_IVAR_$_WirelessPerceptionEngine._callbackBlock
+ _OBJC_IVAR_$_WirelessPerceptionEngine._lastOutput
+ _OBJC_IVAR_$_WirelessPerceptionEngine._queue
+ _OBJC_IVAR_$_WirelessPerceptionEngine._retryTimer
+ _OBJC_IVAR_$_WirelessPerceptionEngine._wirelessPerceptionHelper
+ _OBJC_METACLASS_$_AWWifiMotionDetectAttentionEvent
+ _OBJC_METACLASS_$_WirelessPerceptionEngine
+ _OBJC_METACLASS_$__TtC18AttentionAwareness24WirelessPerceptionHelper
+ _OBJC_METACLASS_$__TtC18AttentionAwareness24WirelessPerceptionOutput
+ _PrimaryDisplayRegionContext
+ _WirelessPerceptionHelperErrorDomain_block_invoke.onceToken
+ __Block_copy
+ __Block_release
+ __CLASS_METHODS__TtC18AttentionAwareness24WirelessPerceptionHelper
+ __CLASS_PROPERTIES__TtC18AttentionAwareness24WirelessPerceptionHelper
+ __DATA__TtC18AttentionAwareness24WirelessPerceptionHelper
+ __DATA__TtC18AttentionAwareness24WirelessPerceptionOutput
+ __INSTANCE_METHODS__TtC18AttentionAwareness24WirelessPerceptionHelper
+ __INSTANCE_METHODS__TtC18AttentionAwareness24WirelessPerceptionOutput
+ __IVARS__TtC18AttentionAwareness24WirelessPerceptionHelper
+ __IVARS__TtC18AttentionAwareness24WirelessPerceptionOutput
+ __METACLASS_DATA__TtC18AttentionAwareness24WirelessPerceptionHelper
+ __METACLASS_DATA__TtC18AttentionAwareness24WirelessPerceptionOutput
+ __OBJC_$_CLASS_METHODS_AWWifiMotionDetectAttentionEvent
+ __OBJC_$_CLASS_METHODS_WirelessPerceptionEngine
+ __OBJC_$_CLASS_PROP_LIST_AWWifiMotionDetectAttentionEvent
+ __OBJC_$_INSTANCE_METHODS_AWWifiMotionDetectAttentionEvent
+ __OBJC_$_INSTANCE_METHODS_WirelessPerceptionEngine
+ __OBJC_$_INSTANCE_VARIABLES_AWWifiMotionDetectAttentionEvent
+ __OBJC_$_INSTANCE_VARIABLES_WirelessPerceptionEngine
+ __OBJC_$_PROP_LIST_AWWifiMotionDetectAttentionEvent
+ __OBJC_CLASS_PROTOCOLS_$_AWWifiMotionDetectAttentionEvent
+ __OBJC_CLASS_RO_$_AWWifiMotionDetectAttentionEvent
+ __OBJC_CLASS_RO_$_WirelessPerceptionEngine
+ __OBJC_METACLASS_RO_$_AWWifiMotionDetectAttentionEvent
+ __OBJC_METACLASS_RO_$_WirelessPerceptionEngine
+ __PROPERTIES__TtC18AttentionAwareness24WirelessPerceptionOutput
+ ___40+[WirelessPerceptionEngine sharedEngine]_block_invoke
+ ___41-[WirelessPerceptionEngine scheduleRetry]_block_invoke
+ ___42-[ScreenStateObserver updateDisplayState:]_block_invoke
+ ___45-[AWScheduler handleWirelessPerceptionEvent:]_block_invoke
+ ___45-[AWScheduler shouldActivateWifiMotionDetect]_block_invoke
+ ___50-[WirelessPerceptionEngine stopWirelessPerception]_block_invoke
+ ___53-[AWAttentionAwareService innerDisplayStateChanging:]_block_invoke
+ ___54-[ScreenStateObserver initWithCallbackQueue:observer:]_block_invoke_2
+ ___59-[WirelessPerceptionEngine setupAndStartWirelessPerception]_block_invoke
+ ___70-[ScreenStateObserver observeValueForKeyPath:ofObject:change:context:]_block_invoke
+ ___block_descriptor_32_e17_v16?0"NSError"8l
+ ___block_descriptor_40_e8_32w_e17_v16?0"NSError"8lw32l8
+ ___block_descriptor_40_e8_32w_e60_v16?0"_TtC18AttentionAwareness24WirelessPerceptionOutput"8lw32l8
+ ___block_descriptor_40_e8_32w_e8_v16?0q8lw32l8
+ ___block_descriptor_48_e8_32s40w_e5_v8?0lw40l8s32l8
+ ___chkstk_darwin
+ ___doesPlatformSupportAutoDimRGBFaceDetect_block_invoke
+ ___isAccessibilityAttentionToggleEnabled_block_invoke
+ ___isAccessibilityAttentionToggleEnabled_block_invoke_2
+ ___isRGBFaceDetectEnabledViaOverride_block_invoke
+ ___isRGBFaceDetectFeatureEnabled_block_invoke
+ ___swift__destructor
+ ___swift_async_cont_functlets
+ ___swift_async_entry_functlets
+ ___swift_async_ret_functlets
+ ___swift_closure_destructor
+ ___swift_closure_destructor.20Tm
+ ___swift_closure_destructor.24Tm
+ ___swift_instantiateConcreteTypeFromMangledNameV2
+ __os_feature_enabled_impl
+ __swift_stdlib_reportUnimplementedInitializer
+ _associated conformance 18AttentionAwareness29WirelessPerceptionHelperErrorO10Foundation021_ObjectiveCBridgeableF0AAs0F0
+ _associated conformance 18AttentionAwareness29WirelessPerceptionHelperErrorO10Foundation15_BridgedNSErrorAA8RawValueSY_s17FixedWidthInteger
+ _associated conformance 18AttentionAwareness29WirelessPerceptionHelperErrorO10Foundation15_BridgedNSErrorAASH
+ _associated conformance 18AttentionAwareness29WirelessPerceptionHelperErrorO10Foundation15_BridgedNSErrorAASY
+ _associated conformance 18AttentionAwareness29WirelessPerceptionHelperErrorO10Foundation15_BridgedNSErrorAaD021_ObjectiveCBridgeableF0
+ _associated conformance 18AttentionAwareness29WirelessPerceptionHelperErrorOSHAASQ
+ _associated conformance 18AttentionAwareness30WirelessPerceptionNotificationOSHAASQ
+ _doesPlatformSupportAutoDimRGBFaceDetect.onceToken
+ _doesPlatformSupportAutoDimRGBFaceDetect.supported
+ _doesPlatformSupportFaceDetectEvent
+ _doesPlatformSupportRGBFaceDetect.supported
+ _getAVFoundationDevice
+ _isAccessibilityAttentionToggleEnabled
+ _isAccessibilityAttentionToggleEnabled.accessibilityValue
+ _isAccessibilityAttentionToggleEnabled.onceToken
+ _isAccessibilityAttentionToggleEnabled.queue
+ _isRGBFaceDetectEnabledViaOverride.enabled
+ _isRGBFaceDetectEnabledViaOverride.onceToken
+ _isRGBFaceDetectFeatureEnabled.enabled
+ _isRGBFaceDetectFeatureEnabled.onceToken
+ _objc_allocWithZone
+ _objc_opt_self
+ _swift_allocError
+ _swift_allocObject
+ _swift_beginAccess
+ _swift_bridgeObjectRelease
+ _swift_deallocObject
+ _swift_dynamicCast
+ _swift_endAccess
+ _swift_errorRelease
+ _swift_errorRetain
+ _swift_getObjectType
+ _swift_getTypeByMangledNameInContext2
+ _swift_getWitnessTable
+ _swift_isaMask
+ _swift_lookUpClassMethod
+ _swift_once
+ _swift_release
+ _swift_release_x1
+ _swift_release_x19
+ _swift_release_x20
+ _swift_release_x21
+ _swift_release_x25
+ _swift_release_x8
+ _swift_retain
+ _swift_retain_x1
+ _swift_retain_x19
+ _swift_retain_x20
+ _swift_retain_x21
+ _swift_retain_x22
+ _swift_task_alloc
+ _swift_task_create
+ _swift_task_dealloc
+ _swift_task_switch
+ _swift_unknownObjectRelease
+ _swift_unknownObjectRetain
+ _swift_unknownObjectWeakDestroy
+ _swift_unknownObjectWeakInit
+ _swift_unknownObjectWeakLoadStrong
+ _swift_willThrow
+ _symbolic $sSY
+ _symbolic IeAgH_
+ _symbolic IeghH_
+ _symbolic Sb
+ _symbolic ScA_pSg
+ _symbolic ScPSg
+ _symbolic ScTyyt_____GSg s5NeverO
+ _symbolic Scsy___________pG 25WirelessPerceptionRuntime11MotionEventV s5ErrorP
+ _symbolic Si
+ _symbolic So7NSErrorCSgIeyBy_
+ _symbolic So8NSObjectC
+ _symbolic _____ 18AttentionAwareness24WirelessPerceptionHelperC
+ _symbolic _____ 18AttentionAwareness24WirelessPerceptionOutputC
+ _symbolic _____ 18AttentionAwareness29WirelessPerceptionHelperErrorO
+ _symbolic _____ 18AttentionAwareness30WirelessPerceptionNotificationO
+ _symbolic _____IeyBy_ 18AttentionAwareness24WirelessPerceptionOutputC
+ _symbolic _____IeyBy_ 18AttentionAwareness30WirelessPerceptionNotificationO
+ _symbolic _____Sg 18WirelessPerception0aB6MotionC
+ _symbolic _____Sg 25WirelessPerceptionRuntime11MotionEventV
+ _symbolic _____SgXw 18AttentionAwareness24WirelessPerceptionHelperC
+ _symbolic _____SgXwz_Xx 18AttentionAwareness24WirelessPerceptionHelperC
+ _symbolic ______p s5ErrorP
+ _symbolic _____y___________p_G Scs8IteratorV 25WirelessPerceptionRuntime11MotionEventV s5ErrorP
+ _symbolic y_____cSg 18AttentionAwareness24WirelessPerceptionOutputC
+ _symbolic y_____cSg 18AttentionAwareness30WirelessPerceptionNotificationO
+ _symbolic ytIeAgHr_
- -[AWAVFoundationAttentionStreamer isAttentionAwareFeaturesEnabled]
- -[AWAVFoundationAttentionStreamer setIsAttentionAwareFeaturesEnabled:]
- -[AWPearlAttentionStreamer isAttentionAwareFeaturesEnabled]
- -[AWPearlAttentionStreamer setIsAttentionAwareFeaturesEnabled:]
- -[ScreenStateObserver backlight:performingEvent:]
- GCC_except_table118
- GCC_except_table119
- GCC_except_table165
- GCC_except_table166
- GCC_except_table170
- GCC_except_table185
- GCC_except_table204
- GCC_except_table206
- GCC_except_table231
- GCC_except_table267
- GCC_except_table291
- GCC_except_table345
- GCC_except_table357
- GCC_except_table376
- GCC_except_table440
- GCC_except_table441
- GCC_except_table46
- GCC_except_table48
- GCC_except_table50
- GCC_except_table511
- GCC_except_table517
- GCC_except_table52
- GCC_except_table530
- GCC_except_table535
- GCC_except_table539
- GCC_except_table54
- GCC_except_table543
- GCC_except_table610
- GCC_except_table634
- GCC_except_table706
- GCC_except_table80
- GCC_except_table848
- GCC_except_table854
- GCC_except_table880
- GCC_except_table884
- GCC_except_table888
- GCC_except_table891
- GCC_except_table893
- GCC_except_table895
- GCC_except_table906
- GCC_except_table908
- GCC_except_table913
- GCC_except_table919
- GCC_except_table921
- _BLSBacklightStateIsActive
- _CARColorFilterIntensityBlueYellowKey_block_invoke.onceToken
- _OBJC_IVAR_$_AWAVFoundationAttentionStreamer._isAttentionAwareFeaturesEnabled
- _OBJC_IVAR_$_AWPearlAttentionStreamer._isAttentionAwareFeaturesEnabled
- _OBJC_IVAR_$_AWScheduler._useAVFoundation
- ___49-[ScreenStateObserver backlight:performingEvent:]_block_invoke
- ___block_descriptor_48_e8_32s40w_e5_v8?0ls32l8w40l8
- ___isPearlDisabledViaAccessibility_block_invoke
- ___isPearlDisabledViaAccessibility_block_invoke_2
- _doesPlatformSupportRGBFaceDetect.answer
- _isPearlDisabledViaAccessibility.accessibilityValue
- _isPearlDisabledViaAccessibility.onceToken
- _isPearlDisabledViaAccessibility.queue
CStrings:
+ " Inner display active"
+ "%13.5f: %@ does not report a primary display region"
+ "%13.5f: %@ ignoring sample with deadline %13.5f for client %@ since the inner display is active"
+ "%13.5f: Activating WifiMotionDetect"
+ "%13.5f: Attention detection %s"
+ "%13.5f: Callback block not configured for WirelessPerceptionEngine"
+ "%13.5f: Deactivating WifiMotionDetect"
+ "%13.5f: Error %@ when trying to stop WirelessPerception"
+ "%13.5f: Inner display %s primary"
+ "%13.5f: Inner display active, not starting attention stream"
+ "%13.5f: Inner display state changed to %s"
+ "%13.5f: Primary display region: %ld"
+ "%13.5f: User has Attention Aware features off, cannot start streaming operation with AVFoundation"
+ "%13.5f: Using AVFoundation for RGB Face detect operations (allowRGBFaceDetect=%s, hasPearl=%s)"
+ "%13.5f: WirelessPerception error %@ received, retrying in %.0f seconds"
+ "%13.5f: WirelessPerception event received: %@"
+ "%13.5f: WirelessPerception interrupted, retrying in %.0f seconds"
+ "%13.5f: WirelessPerception not supported on this device"
+ "%13.5f: WirelessPerception not supported on this device: %@"
+ "%13.5f: WirelessPerception notification %ld received"
+ "%30s:%-4d: %13.5f: %@ does not report a primary display region"
+ "%30s:%-4d: %13.5f: %@ ignoring sample with deadline %13.5f for client %@ since the inner display is active"
+ "%30s:%-4d: %13.5f: %d active WifiMotion clients"
+ "%30s:%-4d: %13.5f: Activating WifiMotionDetect"
+ "%30s:%-4d: %13.5f: Attention detection %s"
+ "%30s:%-4d: %13.5f: Deactivating WifiMotionDetect"
+ "%30s:%-4d: %13.5f: Error %@ when trying to stop WirelessPerception"
+ "%30s:%-4d: %13.5f: Inner display %s primary"
+ "%30s:%-4d: %13.5f: Inner display state changed to %s"
+ "%30s:%-4d: %13.5f: Primary display region: %ld"
+ "%30s:%-4d: %13.5f: Received event %@ from WirelessPerceptionEngine"
+ "%30s:%-4d: %13.5f: Using AVFoundation for RGB Face detect operations (allowRGBFaceDetect=%s, hasPearl=%s)"
+ "%30s:%-4d: %13.5f: WirelessPerception error %@ received, retrying in %.0f seconds"
+ "%30s:%-4d: %13.5f: WirelessPerception event received: %@"
+ "%30s:%-4d: %13.5f: WirelessPerception interrupted, retrying in %.0f seconds"
+ "%30s:%-4d: %13.5f: WirelessPerception not supported on this device"
+ "%30s:%-4d: %13.5f: WirelessPerception not supported on this device: %@"
+ "%30s:%-4d: %13.5f: WirelessPerception notification %ld received"
+ "-[AWRemoteClient notifyWifiMotionDetectEvent:motionDetected:timestamp:]"
+ "-[AWWifiMotionDetectAttentionEvent validateMask]"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/AttentionAwareness/Framework/XPCService/Device States/ScreenStateObserver.m"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/AttentionAwareness/Framework/XPCService/WirelessPerception/WirelessPerceptionEngine.m"
+ "<%@: %p> (timestamp: %13.5f motionDetected: %u %@)"
+ "Active"
+ "AttentionAwareness.WirelessPerceptionHelperError"
+ "AttentionAwareness.WirelessPerceptionOutput"
+ "Inactive"
+ "NO"
+ "RGBFaceDetect"
+ "RGBFaceDetectEnabled"
+ "WifiMotionDetect|"
+ "WirelessPerception motionDetected: "
+ "WirelessPerceptionErrorDomain"
+ "WirelessPerceptionNotSupported"
+ "YES"
+ "active"
+ "com.apple.AttentionAwareness.attentionAccessibilitySettingsChanged"
+ "enabled"
+ "eyeWearConfidence"
+ "eyesClosedConfidence"
+ "eyesOccludedConfidence"
+ "eyesOpenConfidence"
+ "inactive"
+ "init()"
+ "inner display %s"
+ "mask == AWAttentionEventMaskWifiMotionDetect"
+ "maskConfidence"
+ "motionDetected"
+ "not supported"
+ "primaryDisplayRegion"
+ "self.eventMask == AWAttentionEventMaskWifiMotionDetect"
+ "v16@?0@\"_TtC18AttentionAwareness24WirelessPerceptionOutput\"8"
+ "v16@?0q8"
+ "\xc1"
- "%13.5f: RGB metadata received on a AWFaceDetectAttentionEvent class, not passing it to client %@"
- "%13.5f: Using AVFoundation for RGB Face detect operations"
- "%30s:%-4d: %13.5f: Pearl disabled via accessibility; disabling FaceDetect"
- "%30s:%-4d: %13.5f: Using AVFoundation for RGB Face detect operations"
- "AVFoundation"
- "com.apple.AttentionAwareness.pearlAccessibilitySettingsChanged"
- "\x81"
```
