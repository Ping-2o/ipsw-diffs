## AVCHalogen

> `/System/Library/Audio/Plug-Ins/AVC/AVCHalogen.driver/AVCHalogen`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-980.77.1.2.0
-  __TEXT.__text: 0xaa94
-  __TEXT.__auth_stubs: 0x8c0
-  __TEXT.__cstring: 0x285a
+1025.2.1.0.0
+  __TEXT.__text: 0xb70c
+  __TEXT.__auth_stubs: 0x8e0
+  __TEXT.__cstring: 0x2c56
   __TEXT.__const: 0xb0
   __TEXT.__oslogstring: 0x4b
-  __TEXT.__unwind_info: 0x230
+  __TEXT.__unwind_info: 0x248
   __DATA_CONST.__const: 0x3e8
   __DATA_CONST.__cfstring: 0x2a0
-  __DATA_CONST.__auth_got: 0x460
-  __DATA_CONST.__got: 0x1e0
+  __DATA_CONST.__auth_got: 0x470
+  __DATA_CONST.__got: 0x1f8
   __DATA.__data: 0x1c0
   __DATA.__bss: 0x90
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/AirPlaySupport.framework/AirPlaySupport
   - /System/Library/PrivateFrameworks/CoreUtils.framework/CoreUtils
   - /usr/lib/libSystem.B.dylib
-  UUID: F7A87B36-8C98-3C17-BFF2-5A8C06BA9BBF
-  Functions: 219
-  Symbols:   207
-  CStrings:  201
+  UUID: 7F4E5A63-8D1C-3EA7-8116-8C430111B075
+  Functions: 232
+  Symbols:   212
+  CStrings:  232
 
Symbols:
+ _APAudioSinkJitterBufferCreate
+ _CFGetAllocator
+ _FigSignalErrorAt3
+ _kAPEndpointStreamProperty_IsP2PConnection
+ _kAPHALAudioDeviceCreationOptionDeviceType_BidirectionalAudio
+ _kFigEndpointStreamProperty_AudioSink
- _FigSignalErrorAtGM
CStrings:
+ "### [%{ptr}] BidirectionalAudio input StartIO failed: %#m\n"
+ "%s%s%s signalled err=%d (%s) (%s) at %s:%d"
+ "APHALAudioControl.c"
+ "APHALAudioDevice.c"
+ "APHALAudioStream-%{ptr}-input"
+ "APHALAudioStream.c"
+ "Could not allocate APHALAudioSharedState"
+ "Could not allocate volumeContextRef"
+ "Device was unplugged"
+ "EndpointStream has NULL ID"
+ "Expecting ReadInput operation"
+ "Expecting WriteMix operation"
+ "Failed to create notification queue"
+ "NULL changeRecord"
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
+ "kFigEndpointStreamError_InvalidParameter"
+ "off"
+ "on"
- "%s signalled err=%d at <>:%d"
- "OSStatus APHALAudioStreamCreate(CFAllocatorRef, FigHALAudioObjectMapper, AudioObjectID, FigEndpointStreamAudioEngineRef, AudioServerPlugInHostRef, APHALAudioSharedStateRef, FigHALAudioStreamRef *)"
```
