## corespeechd

> `/System/Library/PrivateFrameworks/CoreSpeech.framework/corespeechd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_classname`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-3610.19.5.0.0
-  __TEXT.__text: 0x191ffc
-  __TEXT.__auth_stubs: 0x1620
+3610.19.5.16.1
+  __TEXT.__text: 0x1922b4
+  __TEXT.__auth_stubs: 0x1630
   __TEXT.__lazy_helpers: 0xa8
-  __TEXT.__objc_stubs: 0x23300
-  __TEXT.__objc_methlist: 0x1d1a4
+  __TEXT.__objc_stubs: 0x23380
+  __TEXT.__objc_methlist: 0x1d21c
   __TEXT.__dlopen_cstrs: 0x2d1
   __TEXT.__const: 0x408
   __TEXT.__gcc_except_tab: 0x319c
-  __TEXT.__objc_methname: 0x4b005
-  __TEXT.__cstring: 0x31c97
-  __TEXT.__oslogstring: 0x296c7
+  __TEXT.__objc_methname: 0x4b31e
+  __TEXT.__cstring: 0x31c64
+  __TEXT.__oslogstring: 0x29767
   __TEXT.__objc_classname: 0x3cbb
-  __TEXT.__objc_methtype: 0x9afb
+  __TEXT.__objc_methtype: 0x9ae3
   __TEXT.__unwind_info: 0x6200
   __DATA_CONST.__const: 0x6e68
   __DATA_CONST.__cfstring: 0x93e0

   __DATA_CONST.__objc_arrayobj: 0x198
   __DATA_CONST.__objc_dictobj: 0x348
   __DATA_CONST.__objc_floatobj: 0x5a0
-  __DATA_CONST.__auth_got: 0xb28
-  __DATA_CONST.__got: 0x1540
+  __DATA_CONST.__auth_got: 0xb30
+  __DATA_CONST.__got: 0x1548
   __DATA_CONST.__auth_ptr: 0x8
-  __DATA.__objc_const: 0x2e0d8
-  __DATA.__objc_selrefs: 0xd760
-  __DATA.__objc_ivar: 0x23d8
+  __DATA.__objc_const: 0x2e1c8
+  __DATA.__objc_selrefs: 0xd7b0
+  __DATA.__objc_ivar: 0x23ec
   __DATA.__objc_data: 0x68b0
   __DATA.__lazy_load_got: 0x10
   __DATA.__data: 0x48c4

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 11061
-  Symbols:   1040
-  CStrings:  17882
+  Functions: 11071
+  Symbols:   1042
+  CStrings:  17904
 
Symbols:
+ _AFDeviceIsLinwoodCapableWithAsrOnServer
+ _OBJC_CLASS_$_CESRServerSpeechRecognizer
CStrings:
+ "%s %@ created server speech recognizer %@"
+ "%s Added %{public}lu packets to the server speech recognizer (total: %{public}lu packets, %.3f seconds)"
+ "%s Added %{public}lu samples to opus converter"
+ "%s Created opusConverter: %@"
+ "%s Received empty packets array from audio converter"
+ "%s Triggering asset refresh at Siri UI dismissal, for rootRequestId:%@"
+ "%s assistantd sends server ASR audio for %{public}@; not encoding it here"
+ "-[CSAttSiriSpeechRecognitionNode _opusConverter]"
+ "-[CSAttSiriSpeechRecognitionNode audioConverterDidConvertPackets:packets:durationInSec:timestamp:arrivalTimestampToAudioRecorder:]"
+ "-[CSIntuitiveConvRequestHandler dismissAttendingRequestedForRootRequest:]"
+ "T@\"CSFAudioConverter\",&,N,V_opusConverter"
+ "TB,N,V_isDeviceLinwoodCapableWithAsrOnServer"
+ "TB,N,V_serverAudioSentByClient"
+ "TQ,N,V_serverSpeechRecognizerTotalPacketsDelivered"
+ "Td,N,V_serverSpeechRecognizerTotalProcessedAudioDuration"
+ "_isDeviceLinwoodCapableWithAsrOnServer"
+ "_opusConverter"
+ "_serverAudioSentByClient"
+ "_serverSpeechRecognizerTotalPacketsDelivered"
+ "_serverSpeechRecognizerTotalProcessedAudioDuration"
+ "addAudioPackets:totalPacketsDelivered:totalProcessedAudioDuration:packetRecordedTime:packetReadyUpstreamTime:"
+ "dismissAttendingRequestedForRootRequest:"
+ "isDeviceLinwoodCapableWithAsrOnServer"
+ "serverAudioSentByClient"
+ "serverSpeechRecognizerTotalPacketsDelivered"
+ "serverSpeechRecognizerTotalProcessedAudioDuration"
+ "setIsDeviceLinwoodCapableWithAsrOnServer:"
+ "setOpusConverter:"
+ "setServerAudioSentByClient:"
+ "setServerSpeechRecognizerTotalPacketsDelivered:"
+ "setServerSpeechRecognizerTotalProcessedAudioDuration:"
- "%s Sending Siri UI dismissal updates to listeners for rootRequestId: %@"
- "%s Triggering asset refresh at Siri UI dismissal, for rootRequestId:%@, requestIdOriginatedFromClient: %i"
- "%s UI dismissal for stale session %@ does not match current session %@. Skipping."
- "-[CSAttendingStatesProvidingProxy dismissAttendingForRootRequestId:]_block_invoke"
- "-[CSIntuitiveConvRequestHandler dismissAttendingRequestedForRootRequest:requestIdOriginatedFromClient:]"
- "-[CSIntuitiveConvRequestHandler dismissAttendingRequestedForRootRequest:requestIdOriginatedFromClient:]_block_invoke_2"
- "dismissAttendingForRootRequestId:"
- "dismissAttendingRequestedForRootRequest:requestIdOriginatedFromClient:"
- "v28@0:8@\"NSString\"16B24"
```
