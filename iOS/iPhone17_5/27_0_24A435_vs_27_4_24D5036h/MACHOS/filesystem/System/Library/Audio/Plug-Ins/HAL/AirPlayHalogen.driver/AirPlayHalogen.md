## AirPlayHalogen

> `/System/Library/Audio/Plug-Ins/HAL/AirPlayHalogen.driver/AirPlayHalogen`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-980.77.1.2.0
-  __TEXT.__text: 0xe7fc
-  __TEXT.__auth_stubs: 0x930
-  __TEXT.__const: 0xcc
-  __TEXT.__cstring: 0x3182
-  __TEXT.__oslogstring: 0x4b
-  __TEXT.__unwind_info: 0x308
+1025.2.1.0.0
+  __TEXT.__text: 0xf714
+  __TEXT.__auth_stubs: 0x990
+  __TEXT.__const: 0xd0
+  __TEXT.__cstring: 0x3654
+  __TEXT.__oslogstring: 0xb6
+  __TEXT.__unwind_info: 0x330
   __DATA_CONST.__const: 0x7b8
   __DATA_CONST.__cfstring: 0x320
-  __DATA_CONST.__auth_got: 0x498
-  __DATA_CONST.__got: 0x1e0
+  __DATA_CONST.__auth_got: 0x4c8
+  __DATA_CONST.__got: 0x1f8
   __DATA.__data: 0x238
   __DATA.__bss: 0x100
+  __DATA.__common: 0x10
   - /System/Library/Frameworks/CoreAudio.framework/CoreAudio
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreMedia.framework/CoreMedia

   - /System/Library/PrivateFrameworks/AirPlaySupport.framework/AirPlaySupport
   - /System/Library/PrivateFrameworks/CoreUtils.framework/CoreUtils
   - /usr/lib/libSystem.B.dylib
-  UUID: 630524C4-BFDE-3BCA-836F-38FF799FA1CA
-  Functions: 316
-  Symbols:   214
-  CStrings:  241
+  UUID: 0328220C-FBE2-3761-B592-273E63268573
+  Functions: 331
+  Symbols:   223
+  CStrings:  279
 
Symbols:
+ _APAudioSinkJitterBufferCreate
+ _CFGetAllocator
+ _FigSignalErrorAt3
+ __os_log_send_and_compose_impl
+ _fig_log_call_emit_and_clean_up_after_send_and_compose
+ _fig_log_emitter_get_os_log_and_send_and_compose_flags_and_os_log_type
+ _kAPEndpointStreamProperty_IsP2PConnection
+ _kAPHALAudioDeviceCreationOptionDeviceType_BidirectionalAudio
+ _kFigEndpointStreamProperty_AudioSink
+ _os_log_type_enabled
- _FigSignalErrorAtGM
CStrings:
+ "### [%{ptr}] BidirectionalAudio input StartIO failed: %#m\n"
+ "%s%s%s signalled err=%d (%s) (%s) at %s:%d"
+ "APHALAudioControl.c"
+ "APHALAudioDevice.c"
+ "APHALAudioStream-%{ptr}-input"
+ "APHALAudioStream.c"
+ "APHALHandoffAudioControl.c"
+ "APHALHandoffAudioDevice.c"
+ "APHALHandoffAudioStream.c"
+ "AirPlayHALPluginFactory %s: apPlugin_InstantiateAirPlayEndpointManager: APGetEndpointManager returned [%p]"
+ "Could not allocate APHALAudioSharedState"
+ "Could not allocate APHALHandoffAudioSharedState"
+ "Could not allocate volumeContextRef"
+ "Device was unplugged"
+ "EndpointStream has NULL ID"
+ "Expecting ReadInput operation"
+ "Expecting WriteMix operation"
+ "Failed to create notification queue"
+ "NULL changeRecord"
+ "Need at least one supported PCM format from endpointStream"
+ "No AudioEngine"
+ "OSStatus APHALAudioStreamCreate(CFAllocatorRef, FigHALAudioObjectMapper, AudioObjectID, FigEndpointStreamAudioEngineRef, AudioServerPlugInHostRef, APHALAudioSharedStateRef, Boolean, FigHALAudioStreamRef *)"
+ "OSStatus device_startInputIO(FigHALAudioDeviceRef)"
+ "OSStatus device_stopInputIO(FigHALAudioDeviceRef)"
+ "Unknown change action"
+ "[%{ptr}] BidirectionalAudio input StartIO: input=%s\n"
+ "[%{ptr}] BidirectionalAudio input StopIO completed: %#m\n"
+ "[%{ptr}] Created APHALAudioStream (input) [%{ptr}]\n"
+ "[%{ptr}]APHALDevice-input linked to audioSink %{ptr} \n"
+ "device_startInputIO"
+ "device_stopInputIO"
+ "kAudioHardwareBadDeviceError"
+ "kAudioHardwareBadObjectError"
+ "kAudioHardwareIllegalOperationError"
+ "kAudioHardwareUnsupportedOperationError"
+ "kCMBaseObjectError_AllocationFailed"
+ "kCMBaseObjectError_ParamErr"
+ "kFigEndpointStreamError_InvalidParameter"
+ "off"
+ "on"
- "%s signalled err=%d at <>:%d"
- "OSStatus APHALAudioStreamCreate(CFAllocatorRef, FigHALAudioObjectMapper, AudioObjectID, FigEndpointStreamAudioEngineRef, AudioServerPlugInHostRef, APHALAudioSharedStateRef, FigHALAudioStreamRef *)"
```
