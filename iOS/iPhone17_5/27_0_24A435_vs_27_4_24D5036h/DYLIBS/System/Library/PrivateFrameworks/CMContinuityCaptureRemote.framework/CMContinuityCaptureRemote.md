## CMContinuityCaptureRemote

> `/System/Library/PrivateFrameworks/CMContinuityCaptureRemote.framework/CMContinuityCaptureRemote`

```diff

-764.22.13.0.0
-  __TEXT.__text: 0xae1ec
-  __TEXT.__objc_methlist: 0x5fb4
-  __TEXT.__const: 0x13d0
-  __TEXT.__cstring: 0xa7d5
-  __TEXT.__oslogstring: 0xb27d
-  __TEXT.__gcc_except_tab: 0x33bc
+764.80.6.0.0
+  __TEXT.__text: 0xb10f4
+  __TEXT.__objc_methlist: 0x60a4
+  __TEXT.__const: 0x13f0
+  __TEXT.__cstring: 0xad35
+  __TEXT.__oslogstring: 0xbca6
+  __TEXT.__gcc_except_tab: 0x3434
   __TEXT.__dlopen_cstrs: 0x54
   __TEXT.__swift5_typeref: 0x905
   __TEXT.__swift5_capture: 0x69c

   __TEXT.__swift5_proto: 0x54
   __TEXT.__swift5_acfuncs: 0x64
   __TEXT.__swift5_builtin: 0x28
-  __TEXT.__unwind_info: 0x2ab0
+  __TEXT.__unwind_info: 0x2b20
   __TEXT.__eh_frame: 0x2488
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1f30
-  __DATA_CONST.__objc_classlist: 0x228
+  __DATA_CONST.__const: 0x1f88
+  __DATA_CONST.__objc_classlist: 0x240
   __DATA_CONST.__objc_catlist: 0x8
-  __DATA_CONST.__objc_protolist: 0x1a8
+  __DATA_CONST.__objc_protolist: 0x1b0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2ed0
-  __DATA_CONST.__objc_protorefs: 0x48
-  __DATA_CONST.__objc_superrefs: 0x1e8
+  __DATA_CONST.__objc_selrefs: 0x2f20
+  __DATA_CONST.__objc_protorefs: 0x50
+  __DATA_CONST.__objc_superrefs: 0x1f8
   __DATA_CONST.__objc_arraydata: 0x80
-  __DATA_CONST.__got: 0xb98
+  __DATA_CONST.__got: 0xbb8
   __AUTH_CONST.__const: 0x15d8
-  __AUTH_CONST.__cfstring: 0x3ce0
-  __AUTH_CONST.__objc_const: 0xac90
+  __AUTH_CONST.__cfstring: 0x3dc0
+  __AUTH_CONST.__objc_const: 0xaf58
   __AUTH_CONST.__objc_intobj: 0x528
   __AUTH_CONST.__objc_doubleobj: 0x40
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__objc_arrayobj: 0x48
-  __AUTH_CONST.__auth_got: 0x1038
-  __AUTH.__objc_data: 0x1c00
+  __AUTH_CONST.__auth_got: 0x1058
+  __AUTH.__objc_data: 0x1cf0
   __AUTH.__data: 0x2c8
-  __DATA.__objc_ivar: 0x83c
-  __DATA.__data: 0x15b0
-  __DATA.__bss: 0xc60
-  __DATA.__common: 0xe0
+  __DATA.__objc_ivar: 0x848
+  __DATA.__data: 0x1610
+  __DATA.__bss: 0xc70
+  __DATA.__common: 0x130
   __DATA_DIRTY.__objc_data: 0x140
   __DATA_DIRTY.__bss: 0x38
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 7520633E-B998-3E4A-9342-FA610E26930E
-  Functions: 3176
-  Symbols:   4612
-  CStrings:  1849
+  UUID: 168268F7-6DDD-3159-BFFF-FB874CB7AEF2
+  Functions: 3211
+  Symbols:   4672
+  CStrings:  1901
 
Symbols:
+ +[CMContinuityCaptureCameraCapabilitiesClient _requestCameraCapabilities:]
+ +[CMContinuityCaptureCameraCapabilitiesClient cameraCapabilitiesWithError:]
+ +[CMContinuityCaptureCameraCapabilitiesClient cameraCapabilities]
+ +[CMContinuityCaptureCameraCapabilitiesClient initialize]
+ +[CMContinuityCaptureCapabilitiesXPCServer initialize]
+ -[CMContinuityCaptureCameraCapabilitiesPreferencesObserver .cxx_destruct]
+ -[CMContinuityCaptureCameraCapabilitiesPreferencesObserver dealloc]
+ -[CMContinuityCaptureCameraCapabilitiesPreferencesObserver init]
+ -[CMContinuityCaptureCameraCapabilitiesPreferencesObserver observeValueForKeyPath:ofObject:change:context:]
+ -[CMContinuityCaptureCapabilitiesXPCServer .cxx_destruct]
+ -[CMContinuityCaptureCapabilitiesXPCServer init]
+ -[CMContinuityCaptureCapabilitiesXPCServer listener:shouldAcceptNewConnection:]
+ -[CMContinuityCaptureCapabilitiesXPCServer requestContinuityCaptureCameraCapabilities:]
+ -[CMContinuityCaptureCapabilitiesXPCServer startListening]
+ _CFPreferencesGetAppIntegerValue
+ _CMContinuityCaptureCameraCapabilitiesChangedNotification
+ _CVPixelBufferGetIOSurface
+ _FigContinuityCapturePreferencesDomain
+ _FigContinuityCapturePreferencesKey_Disabled
+ _IOSurfaceGetID
+ _NSCocoaErrorDomain
+ _OBJC_CLASS_$_CMContinuityCaptureCameraCapabilitiesClient
+ _OBJC_CLASS_$_CMContinuityCaptureCameraCapabilitiesPreferencesObserver
+ _OBJC_CLASS_$_CMContinuityCaptureCapabilitiesXPCServer
+ _OBJC_IVAR_$_CMContinuityCaptureCameraCapabilitiesPreferencesObserver._cameraCaptureUserDefaults
+ _OBJC_IVAR_$_CMContinuityCaptureCapabilitiesXPCServer._listener
+ _OBJC_IVAR_$_CMContinuityCaptureCapabilitiesXPCServer._queue
+ _OBJC_METACLASS_$_CMContinuityCaptureCameraCapabilitiesClient
+ _OBJC_METACLASS_$_CMContinuityCaptureCameraCapabilitiesPreferencesObserver
+ _OBJC_METACLASS_$_CMContinuityCaptureCapabilitiesXPCServer
+ __OBJC_$_CLASS_METHODS_CMContinuityCaptureCameraCapabilitiesClient
+ __OBJC_$_CLASS_METHODS_CMContinuityCaptureCapabilitiesXPCServer
+ __OBJC_$_CLASS_PROP_LIST_CMContinuityCaptureCameraCapabilitiesClient
+ __OBJC_$_INSTANCE_METHODS_CMContinuityCaptureCameraCapabilitiesPreferencesObserver
+ __OBJC_$_INSTANCE_METHODS_CMContinuityCaptureCapabilitiesXPCServer
+ __OBJC_$_INSTANCE_VARIABLES_CMContinuityCaptureCameraCapabilitiesPreferencesObserver
+ __OBJC_$_INSTANCE_VARIABLES_CMContinuityCaptureCapabilitiesXPCServer
+ __OBJC_$_PROP_LIST_CMContinuityCaptureCapabilitiesXPCServer
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CMContinuityCaptureCapabilitiesXPCServerAction
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CMContinuityCaptureCapabilitiesXPCServerAction
+ __OBJC_$_PROTOCOL_REFS_CMContinuityCaptureCapabilitiesXPCServerAction
+ __OBJC_CLASS_PROTOCOLS_$_CMContinuityCaptureCapabilitiesXPCServer
+ __OBJC_CLASS_RO_$_CMContinuityCaptureCameraCapabilitiesClient
+ __OBJC_CLASS_RO_$_CMContinuityCaptureCameraCapabilitiesPreferencesObserver
+ __OBJC_CLASS_RO_$_CMContinuityCaptureCapabilitiesXPCServer
+ __OBJC_LABEL_PROTOCOL_$_CMContinuityCaptureCapabilitiesXPCServerAction
+ __OBJC_METACLASS_RO_$_CMContinuityCaptureCameraCapabilitiesClient
+ __OBJC_METACLASS_RO_$_CMContinuityCaptureCameraCapabilitiesPreferencesObserver
+ __OBJC_METACLASS_RO_$_CMContinuityCaptureCapabilitiesXPCServer
+ __OBJC_PROTOCOL_$_CMContinuityCaptureCapabilitiesXPCServerAction
+ __OBJC_PROTOCOL_REFERENCE_$_CMContinuityCaptureCapabilitiesXPCServerAction
+ ___67-[CMContinuityCaptureTimeSyncClock startEmittingHeartBeatSignposts]_block_invoke
+ ___74+[CMContinuityCaptureCameraCapabilitiesClient _requestCameraCapabilities:]_block_invoke
+ ___74+[CMContinuityCaptureCameraCapabilitiesClient _requestCameraCapabilities:]_block_invoke_2
+ ___75+[CMContinuityCaptureCameraCapabilitiesClient cameraCapabilitiesWithError:]_block_invoke
+ ___block_descriptor_40_e8_32r_e17_v16?0"NSError"8lr32l8
+ ___block_descriptor_40_e8_32r_e22_v16?0"NSDictionary"8lr32l8
+ _cameraCapabilitiesWithError:.onceToken
+ _cameraCapabilitiesWithError:.preferencesObserver
+ _gCMContinuityCaptureCameraCapabilitiesClient
+ _gCMContinuityCaptureCapabilitiesXPCServer
+ _gCMContinuityCaptureTimeSyncClockTrace
+ _gGMFigKTraceEnabled
+ _kdebug_trace
+ _sDisabledPreferenceObservationContext
- ___70-[CMContinuityCaptureXPCServerCCD listener:shouldAcceptNewConnection:]_block_invoke_3
- ___70-[CMContinuityCaptureXPCServerCCD listener:shouldAcceptNewConnection:]_block_invoke_4
- ___80-[CMContinuityCaptureXPCClientCCD connectToContinuityCaptureServerWithDelegate:]_block_invoke_3
- ___80-[CMContinuityCaptureXPCClientCCD connectToContinuityCaptureServerWithDelegate:]_block_invoke_4
- ___80-[CMContinuityCaptureXPCClientCCD connectToContinuityCaptureServerWithDelegate:]_block_invoke_5
CStrings:
+ "+[CMContinuityCaptureCameraCapabilitiesClient _requestCameraCapabilities:]_block_invoke"
+ "+[CMContinuityCaptureCameraCapabilitiesClient cameraCapabilitiesWithError:]"
+ "+[CMContinuityCaptureCameraCapabilitiesClient cameraCapabilities]"
+ "-[CMContinuityCaptureCameraCapabilitiesPreferencesObserver observeValueForKeyPath:ofObject:change:context:]"
+ "-[CMContinuityCaptureCapabilitiesXPCServer listener:shouldAcceptNewConnection:]"
+ "-[CMContinuityCaptureCapabilitiesXPCServer requestContinuityCaptureCameraCapabilities:]"
+ "-[CMContinuityCaptureCapabilitiesXPCServer startListening]"
+ "-[CMContinuityCaptureTimeSyncClock initWithClock:]"
+ "-[CMContinuityCaptureTimeSyncClock startEmittingHeartBeatSignposts]"
+ "-[CMContinuityCaptureTimeSyncClock startEmittingHeartBeatSignposts]_block_invoke"
+ "-[CMContinuityCaptureXPCClientCCD connectToContinuityCaptureServerWithDelegate:]_block_invoke_2"
+ "-[CMContinuityCaptureXPCServerCCD listener:shouldAcceptNewConnection:]_block_invoke_2"
+ "-[CVPixelBufferCoder _createPixelBufferForImage:fillWidth:fillHeight:]"
+ "-[CVPixelBufferCoder encodeWithCoder:]"
+ "-[CVPixelBufferCoder initWithCoder:]"
+ "-[NSCoder(CVPixelBuffer) decodeCVPixelBufferForKey:expectSourceMedia:]"
+ "<<<< CMContinuityCaptureCameraCapabilitiesClient >>>> %s: Camera capabilities request interrupted, retrying: %@"
+ "<<<< CMContinuityCaptureCameraCapabilitiesClient >>>> %s: Capabilities Dictionary: %@"
+ "<<<< CMContinuityCaptureCameraCapabilitiesClient >>>> %s: Continuity capture enabled user preference changed: %@"
+ "<<<< CMContinuityCaptureCameraCapabilitiesClient >>>> %s: Failed to request camera capabilities: %@"
+ "<<<< CMContinuityCaptureCameraCapabilitiesClient >>>> %s: Timed out after %lld ms waiting for camera capabilities from continuitycaptured, invalidating connection"
+ "<<<< CMContinuityCaptureCapabilitiesXPCServer >>>> %s: %@"
+ "<<<< CMContinuityCaptureCapabilitiesXPCServer >>>> %s: Camera capabilities requested by %@"
+ "<<<< CMContinuityCaptureCapabilitiesXPCServer >>>> %s: Capabilities Dictionary: %@"
+ "<<<< CMContinuityCaptureCapabilitiesXPCServer >>>> %s: Received new connection from : %@"
+ "<<<< CMContinuityCaptureCapabilitiesXPCServer >>>> %s: Rejecting unentitled connection %@"
+ "<<<< CMContinuityCaptureTimeSyncClock >>>> %s: %@ %lld: (%lld) %lld -> %lld"
+ "<<<< CMContinuityCaptureTimeSyncClock >>>> %s: %@ starting heart beat signposts with interval %lu seconds"
+ "<<<< CMContinuityCaptureTimeSyncClock >>>> %s: Failed to create PTP clock with identifier %llu, available identifiers %@"
+ "<<<< CMContinuityCaptureXPCClientCCD >>>> %s: connection interrupted %@. Scheduling reconnect in 3 seconds."
+ "<<<< CMContinuityCaptureXPCClientCCD >>>> %s: connection invalidated %@"
+ "<<<< CMContinuityCaptureXPCServer >>>> %s: connection interrupted %@"
+ "<<<< CMContinuityCaptureXPCServer >>>> %s: connection invalidated %@"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: Could not create pixel buffer: %d"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: Could not read source media %@, falling back to pixel buffer copy"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: Could not serialize pixel buffer, error %d"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: Error creating pixel buffer %zu x %zu: %d"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: Expected source media but pixel buffer data was found instead (not fatal)"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: Failed to create pixel buffer %zu x %zu"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: Fallback not using atom data, outdated peer connection for pixel buffer"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: No pixel data"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: bad source image offset"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: image planes don't match, encoded %d allocated %d"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: source image offset overrun"
+ "<<<< NSCoding+CVPixelBufferRef >>>> %s: source image stride overrun"
+ "CMContinuityCaptureCameraCapabilitiesChangedNotification"
+ "CMContinuityCaptureCameraCapabilitiesClient"
+ "CMContinuityCaptureCapabilitiesXPCServer"
+ "cmcontinuitycapturetimesyncclock_trace"
+ "com.apple.continuitycapture.capabilities.xpcconnection"
+ "com.apple.continuitycaptured.capabilities"
+ "com.apple.private.continuitycapture.capabilities"
+ "continuitycapture_timesync_heartbeat_interval"
+ "v16@?0@\"NSDictionary\"8"
- "-[CMContinuityCaptureXPCClientCCD connectToContinuityCaptureServerWithDelegate:]_block_invoke_5"
- "-[CMContinuityCaptureXPCServerCCD listener:shouldAcceptNewConnection:]_block_invoke_4"
```
