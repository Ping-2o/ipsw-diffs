## LocalSpeechRecognitionBridge

> `/System/Library/PrivateFrameworks/LocalSpeechRecognitionBridge.framework/LocalSpeechRecognitionBridge`

```diff

-3600.70.47.11.1
-  __TEXT.__text: 0x1dd64
-  __TEXT.__objc_methlist: 0x25a4
+3615.1.4.0.0
+  __TEXT.__text: 0x1f490
+  __TEXT.__objc_methlist: 0x2684
   __TEXT.__dlopen_cstrs: 0xb0
   __TEXT.__const: 0xb0
-  __TEXT.__gcc_except_tab: 0x230
-  __TEXT.__cstring: 0x4b44
-  __TEXT.__oslogstring: 0x2d90
-  __TEXT.__unwind_info: 0x738
+  __TEXT.__gcc_except_tab: 0x278
+  __TEXT.__cstring: 0x4ec4
+  __TEXT.__oslogstring: 0x3162
+  __TEXT.__unwind_info: 0x780
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x858
+  __DATA_CONST.__const: 0x968
   __DATA_CONST.__objc_classlist: 0xe8
-  __DATA_CONST.__objc_protolist: 0xb8
+  __DATA_CONST.__objc_protolist: 0xc8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1350
-  __DATA_CONST.__objc_protorefs: 0x58
+  __DATA_CONST.__objc_selrefs: 0x13d8
+  __DATA_CONST.__objc_protorefs: 0x68
   __DATA_CONST.__objc_superrefs: 0xd0
   __DATA_CONST.__objc_arraydata: 0x20
-  __DATA_CONST.__got: 0x1f0
-  __AUTH_CONST.__const: 0xc0
-  __AUTH_CONST.__cfstring: 0x1b00
-  __AUTH_CONST.__objc_const: 0x3ec8
+  __DATA_CONST.__got: 0x1e8
+  __AUTH_CONST.__const: 0xe0
+  __AUTH_CONST.__cfstring: 0x1be0
+  __AUTH_CONST.__objc_const: 0x3fc8
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x5f0
-  __DATA.__objc_ivar: 0x2d8
-  __DATA.__data: 0x8b0
-  __DATA_DIRTY.__objc_data: 0x320
+  __AUTH.__objc_data: 0x500
+  __DATA.__objc_ivar: 0x2e8
+  __DATA.__data: 0x970
+  __DATA_DIRTY.__objc_data: 0x410
   __DATA_DIRTY.__bss: 0x58
   __DATA_DIRTY.__common: 0x8
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: F402090D-ECFB-3DF2-B3C4-A8C014C5E5B6
-  Functions: 754
-  Symbols:   1508
-  CStrings:  615
+  UUID: 0029945B-D09A-3AAE-B739-14B56AFBE3F5
+  Functions: 780
+  Symbols:   1553
+  CStrings:  650
 
Symbols:
+ -[LBAudioStreamProvider _anchorHostTimeForPacketIndex:inHostTimes:baseIndex:]
+ -[LBAudioStreamProvider _forwardUserSpeakingEndWithSecondsFromEnd:lastPacketIndex:forStreamId:]
+ -[LBAudioStreamProvider forwardUserSpeakingEndWithSecondsFromEnd:lastPacketIndex:forStreamId:]
+ -[LBAudioStreamProvider previousPacketHostTimesBaseIndex]
+ -[LBAudioStreamProvider previousPacketHostTimes]
+ -[LBAudioStreamProvider previousStreamId]
+ -[LBAudioStreamProvider setPreviousPacketHostTimes:]
+ -[LBAudioStreamProvider setPreviousPacketHostTimesBaseIndex:]
+ -[LBAudioStreamProvider setPreviousStreamId:]
+ -[LBLocalSpeechRecognitionSettings applicationProcessIdentifier]
+ -[LBLocalSpeechRecognitionSettings initWithRequestId:inputOrigin:speechRecognitionTaskName:speechRecognitionMode:location:jitGrammar:overrideModelPath:applicationName:detectUtterances:continuousListening:shouldHandleCapitalization:secureOfflineOnly:maximumRecognitionDuration:recognitionOverrides:shouldStoreAudioOnDevice:deliverEagerPackage:enableEmojiRecognition:enableAutoPunctuation:UILanguage:enableVoiceCommands:dictationUIInteractionId:sharedUserInfos:prefixText:postfixText:selectedText:powerContext:shouldStartAudioCapture:audioCaptureStartHostTime:audioRecordType:audioRecordDeviceId:shouldGenerateVoiceCommandCandidates:asrLocale:activeUserInfo:messagesContext:sessionId:applicationProcessIdentifier:]
+ -[LBLocalSpeechRecognitionSettings initWithRequestId:inputOrigin:speechRecognitionTaskName:speechRecognitionMode:location:jitGrammar:overrideModelPath:applicationName:detectUtterances:continuousListening:shouldHandleCapitalization:secureOfflineOnly:maximumRecognitionDuration:recognitionOverrides:shouldStoreAudioOnDevice:deliverEagerPackage:enableEmojiRecognition:enableAutoPunctuation:UILanguage:enableVoiceCommands:dictationUIInteractionId:sharedUserInfos:prefixText:postfixText:selectedText:powerContext:shouldStartAudioCapture:audioCaptureStartHostTime:audioRecordType:audioRecordDeviceId:shouldGenerateVoiceCommandCandidates:asrLocale:activeUserInfo:messagesContext:sessionId:isLinwoodEnabled:applicationProcessIdentifier:]
+ -[LBLocalSpeechRecognitionSettings initWithRequestId:inputOrigin:speechRecognitionTaskName:speechRecognitionMode:location:jitGrammar:overrideModelPath:applicationName:detectUtterances:continuousListening:shouldHandleCapitalization:secureOfflineOnly:maximumRecognitionDuration:recognitionOverrides:shouldStoreAudioOnDevice:deliverEagerPackage:enableEmojiRecognition:enableAutoPunctuation:UILanguage:enableVoiceCommands:dictationUIInteractionId:sharedUserInfos:prefixText:postfixText:selectedText:powerContext:shouldStartAudioCapture:audioCaptureStartHostTime:audioRecordType:audioRecordDeviceId:shouldGenerateVoiceCommandCandidates:asrLocale:activeUserInfo:messagesContext:sessionId:isLinwoodEnabled:applicationProcessIdentifier:isAudioSourceRemote:]
+ -[LBLocalSpeechRecognitionSettings isAudioSourceRemote]
+ -[LBRequestMutexClient .cxx_destruct]
+ -[LBRequestMutexClient _connection]
+ -[LBRequestMutexClient _dropConnection]
+ -[LBRequestMutexClient _invalidate]
+ -[LBRequestMutexClient _serviceWithErrorHandler:]
+ -[LBRequestMutexClient _tryAcquireCSRequestMutex:requestId:resourceType:holdTimeInMillis:completion:]
+ -[LBRequestMutexClient dealloc]
+ -[LBRequestMutexClient init]
+ -[LBRequestMutexClient invalidate]
+ -[LBRequestMutexClient releaseCSRequestMutex:requestId:resourceType:]
+ -[LBRequestMutexClient requestMutexOwnershipChanged:]
+ -[LBRequestMutexClient setDelegate:]
+ -[LBRequestMutexClient tryAcquireCSRequestMutex:requestId:resourceType:holdTimeInMillis:completion:]
+ GCC_except_table167
+ GCC_except_table318
+ GCC_except_table335
+ GCC_except_table458
+ GCC_except_table462
+ GCC_except_table475
+ GCC_except_table557
+ GCC_except_table759
+ GCC_except_table768
+ _LBRequestMutexServiceDelegateGetXPCInterface
+ _LBRequestMutexServiceGetXPCInterface
+ _LBRequestMutexServiceName
+ _OBJC_CLASS_$_LBRequestMutexClient
+ _OBJC_IVAR_$_LBAudioStreamProvider._previousPacketHostTimes
+ _OBJC_IVAR_$_LBAudioStreamProvider._previousPacketHostTimesBaseIndex
+ _OBJC_IVAR_$_LBAudioStreamProvider._previousStreamId
+ _OBJC_IVAR_$_LBLocalSpeechRecognitionSettings._applicationProcessIdentifier
+ _OBJC_IVAR_$_LBLocalSpeechRecognitionSettings._isAudioSourceRemote
+ _OBJC_IVAR_$_LBRequestMutexClient._delegate
+ _OBJC_IVAR_$_LBRequestMutexClient._queue
+ _OBJC_IVAR_$_LBRequestMutexClient._xpcConnection
+ _OBJC_METACLASS_$_LBRequestMutexClient
+ __OBJC_$_INSTANCE_METHODS_LBRequestMutexClient
+ __OBJC_$_INSTANCE_VARIABLES_LBRequestMutexClient
+ __OBJC_$_PROP_LIST_LBRequestMutexClient
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_LBRequestMutexService
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_LBRequestMutexServiceDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_LBRequestMutexService
+ __OBJC_$_PROTOCOL_METHOD_TYPES_LBRequestMutexServiceDelegate
+ __OBJC_$_PROTOCOL_REFS_LBRequestMutexService
+ __OBJC_$_PROTOCOL_REFS_LBRequestMutexServiceDelegate
+ __OBJC_CLASS_PROTOCOLS_$_LBRequestMutexClient
+ __OBJC_CLASS_RO_$_LBRequestMutexClient
+ __OBJC_LABEL_PROTOCOL_$_LBRequestMutexService
+ __OBJC_LABEL_PROTOCOL_$_LBRequestMutexServiceDelegate
+ __OBJC_METACLASS_RO_$_LBRequestMutexClient
+ __OBJC_PROTOCOL_$_LBRequestMutexService
+ __OBJC_PROTOCOL_$_LBRequestMutexServiceDelegate
+ __OBJC_PROTOCOL_REFERENCE_$_LBRequestMutexService
+ __OBJC_PROTOCOL_REFERENCE_$_LBRequestMutexServiceDelegate
+ ___100-[LBRequestMutexClient tryAcquireCSRequestMutex:requestId:resourceType:holdTimeInMillis:completion:]_block_invoke
+ ___101-[LBRequestMutexClient _tryAcquireCSRequestMutex:requestId:resourceType:holdTimeInMillis:completion:]_block_invoke
+ ___101-[LBRequestMutexClient _tryAcquireCSRequestMutex:requestId:resourceType:holdTimeInMillis:completion:]_block_invoke_2
+ ___34-[LBRequestMutexClient invalidate]_block_invoke
+ ___35-[LBRequestMutexClient _connection]_block_invoke
+ ___36-[LBRequestMutexClient setDelegate:]_block_invoke
+ ___69-[LBRequestMutexClient releaseCSRequestMutex:requestId:resourceType:]_block_invoke
+ ___94-[LBAudioStreamProvider forwardUserSpeakingEndWithSecondsFromEnd:lastPacketIndex:forStreamId:]_block_invoke
+ ___block_descriptor_56_e8_32s40bs48r_e17_v16?0"NSError"8ls32l8r48l8s40l8
+ ___block_descriptor_56_e8_32s40bs48r_e20_v20?0B8"NSError"12ls32l8r48l8s40l8
+ ___block_descriptor_56_e8_32s40bs48r_e5_v8?0lr48l8s32l8s40l8
+ ___block_descriptor_57_e8_32s40bs48r_e5_v8?0lr48l8s32l8s40l8
+ ___block_descriptor_57_e8_32s40w_e5_v8?0lw40l8s32l8
+ ___block_descriptor_73_e8_32s40bs48w_e5_v8?0lw48l8s40l8s32l8
- +[LBLocalSpeechRecognitionSettings companionSettingsWithRequestId:inputOrigin:]
- +[LBLocalSpeechRecognizerTurnFinalizedContext supportsSecureCoding]
- -[LBAudioStreamProvider _anchorHostTimeForPacketIndex:]
- -[LBLocalSpeechRecognizerClient turnFinalizedwithContext:]
- -[LBLocalSpeechRecognizerTurnFinalizedContext .cxx_destruct]
- -[LBLocalSpeechRecognizerTurnFinalizedContext copyWithZone:]
- -[LBLocalSpeechRecognizerTurnFinalizedContext description]
- -[LBLocalSpeechRecognizerTurnFinalizedContext encodeWithCoder:]
- -[LBLocalSpeechRecognizerTurnFinalizedContext initWithCoder:]
- -[LBLocalSpeechRecognizerTurnFinalizedContext initWithRequestId:selectedTrpId:runtimeType:selectedRuntime:]
- -[LBLocalSpeechRecognizerTurnFinalizedContext requestId]
- -[LBLocalSpeechRecognizerTurnFinalizedContext runtimeType]
- -[LBLocalSpeechRecognizerTurnFinalizedContext selectedRuntime]
- -[LBLocalSpeechRecognizerTurnFinalizedContext selectedTrpId]
- GCC_except_table169
- GCC_except_table314
- GCC_except_table328
- GCC_except_table451
- GCC_except_table455
- GCC_except_table461
- GCC_except_table561
- _OBJC_CLASS_$_LBLocalSpeechRecognizerTurnFinalizedContext
- _OBJC_IVAR_$_LBLocalSpeechRecognizerTurnFinalizedContext._requestId
- _OBJC_IVAR_$_LBLocalSpeechRecognizerTurnFinalizedContext._runtimeType
- _OBJC_IVAR_$_LBLocalSpeechRecognizerTurnFinalizedContext._selectedRuntime
- _OBJC_IVAR_$_LBLocalSpeechRecognizerTurnFinalizedContext._selectedTrpId
- _OBJC_METACLASS_$_LBLocalSpeechRecognizerTurnFinalizedContext
- __OBJC_$_CLASS_METHODS_LBLocalSpeechRecognizerTurnFinalizedContext
- __OBJC_$_CLASS_PROP_LIST_LBLocalSpeechRecognizerTurnFinalizedContext
- __OBJC_$_INSTANCE_METHODS_LBLocalSpeechRecognizerTurnFinalizedContext
- __OBJC_$_INSTANCE_VARIABLES_LBLocalSpeechRecognizerTurnFinalizedContext
- __OBJC_$_PROP_LIST_LBLocalSpeechRecognizerTurnFinalizedContext
- __OBJC_CLASS_PROTOCOLS_$_LBLocalSpeechRecognizerTurnFinalizedContext
- __OBJC_CLASS_RO_$_LBLocalSpeechRecognizerTurnFinalizedContext
- __OBJC_METACLASS_RO_$_LBLocalSpeechRecognizerTurnFinalizedContext
- ___58-[LBLocalSpeechRecognizerClient turnFinalizedwithContext:]_block_invoke
CStrings:
+ "!"
+ "%s #mutex XPC error releasing ownership : %{public}@"
+ "%s #mutex XPC error reserving ownership : %{public}@"
+ "%s #mutex creating new xpc connection..."
+ "%s #mutex invalidating connection"
+ "%s #mutex listening for ownership changes"
+ "%s #mutex ownership changed to %lu"
+ "%s #mutex releasing ownership is a no-op, no connection"
+ "%s #mutex releasing ownership, isCompanionRequest : %d, requestId : %@"
+ "%s #mutex reservation success : %d, error : %{public}@"
+ "%s #mutex reserving ownership, isCompanionRequest : %d, requestId : %@, holdTimeInMillis : %ld"
+ "%s #mutex stopped listening for ownership changes"
+ "%s #mutex xpc connection %{public}@ interrupted"
+ "%s #mutex xpc connection %{public}@ invalidated"
+ "%s #stream LBAudioStreamProvider DROP legacy USE, no live stream to attribute it to"
+ "%s #stream LBAudioStreamProvider DROP nil streamId"
+ "%s #stream LBAudioStreamProvider DROP no packet hostTimes tracked for streamId=%@ (stream may not have produced packets yet)"
+ "%s #stream LBAudioStreamProvider DROP unknown streamId=%@ (current=%@, previous=%@)"
+ "%s #stream LBAudioStreamProvider ENTRY (legacy, no streamId) secondsFromEnd=%f lastPacketIndex=%llu"
+ "%s #stream LBAudioStreamProvider ENTRY secondsFromEnd=%f lastPacketIndex=%llu streamId=%@"
+ "%s #stream LBAudioStreamProvider XPC SEND useHostTime=%llu (anchorHostTime=%llu, secondsFromEnd=%f, streamId=%@, stream=%{public}@)"
+ "-[LBAudioStreamProvider _anchorHostTimeForPacketIndex:inHostTimes:baseIndex:]"
+ "-[LBAudioStreamProvider _forwardUserSpeakingEndWithSecondsFromEnd:lastPacketIndex:forStreamId:]"
+ "-[LBAudioStreamProvider forwardUserSpeakingEndWithSecondsFromEnd:lastPacketIndex:forStreamId:]"
+ "-[LBAudioStreamProvider forwardUserSpeakingEndWithSecondsFromEnd:lastPacketIndex:forStreamId:]_block_invoke"
+ "-[LBRequestMutexClient _connection]"
+ "-[LBRequestMutexClient _connection]_block_invoke"
+ "-[LBRequestMutexClient _invalidate]"
+ "-[LBRequestMutexClient _tryAcquireCSRequestMutex:requestId:resourceType:holdTimeInMillis:completion:]"
+ "-[LBRequestMutexClient _tryAcquireCSRequestMutex:requestId:resourceType:holdTimeInMillis:completion:]_block_invoke_2"
+ "-[LBRequestMutexClient releaseCSRequestMutex:requestId:resourceType:]_block_invoke"
+ "-[LBRequestMutexClient requestMutexOwnershipChanged:]"
+ "-[LBRequestMutexClient setDelegate:]_block_invoke"
+ "ContinuityEndReceived"
+ "Dismissal"
+ "LBLocalSpeechRecognitionSettings:::applicationProcessIdentifier"
+ "LBLocalSpeechRecognitionSettings:::isAudioSourceRemote"
+ "LBRequestMutexClient Queue"
+ "NoTRPArrived"
+ "SpeechRecognitionDelayedStart"
+ "[applicationProcessIdentifier = %ld]"
+ "[isAudioSourceRemote = %@]"
+ "com.apple.siri.request.ownership.mutex.service.xpc"
+ "current"
+ "previous"
- "%s #stream LBAudioStreamProvider DROP no packet hostTimes tracked (stream may not have produced packets yet)"
- "%s #stream LBAudioStreamProvider ENTRY secondsFromEnd=%f lastPacketIndex=%llu"
- "%s #stream LBAudioStreamProvider XPC SEND useHostTime=%llu (anchorHostTime=%llu, secondsFromEnd=%f)"
- "%s LBLocalSpeechRecognizerClient[%@], xpcConnection[%@]:TurnFinalizedContext : %@"
- "-[LBAudioStreamProvider _anchorHostTimeForPacketIndex:]"
- "-[LBLocalSpeechRecognizerClient turnFinalizedwithContext:]_block_invoke"
- "LBLocalSpeechRecognizerTurnFinalizedContext:::requestId"
- "LBLocalSpeechRecognizerTurnFinalizedContext:::runtimeType"
- "LBLocalSpeechRecognizerTurnFinalizedContext:::selectedRuntime"
- "LBLocalSpeechRecognizerTurnFinalizedContext:::selectedTrpId"
```
