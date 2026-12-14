## corespeechd

> `/System/Library/PrivateFrameworks/CoreSpeech.framework/corespeechd`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__auth_ptr`

```diff

-3605.32.1.0.0
-  __TEXT.__text: 0x183f5c
-  __TEXT.__auth_stubs: 0x1620
-  __TEXT.__lazy_helpers: 0x54
-  __TEXT.__objc_stubs: 0x226a0
-  __TEXT.__objc_methlist: 0x1c430
-  __TEXT.__dlopen_cstrs: 0x31a
-  __TEXT.__const: 0x400
-  __TEXT.__gcc_except_tab: 0x3138
-  __TEXT.__objc_methname: 0x49432
-  __TEXT.__cstring: 0x312c0
-  __TEXT.__oslogstring: 0x283f6
-  __TEXT.__objc_classname: 0x3aa5
-  __TEXT.__objc_methtype: 0x97ff
-  __TEXT.__unwind_info: 0x61a0
+3610.19.5.11.2
+  __TEXT.__text: 0x189a00
+  __TEXT.__auth_stubs: 0x1650
+  __TEXT.__lazy_helpers: 0xa8
+  __TEXT.__objc_stubs: 0x22fa0
+  __TEXT.__objc_methlist: 0x1cae8
+  __TEXT.__dlopen_cstrs: 0x2d1
+  __TEXT.__const: 0x3f8
+  __TEXT.__gcc_except_tab: 0x3198
+  __TEXT.__objc_methname: 0x4aba0
+  __TEXT.__cstring: 0x31b09
+  __TEXT.__oslogstring: 0x29731
+  __TEXT.__objc_classname: 0x3b9d
+  __TEXT.__objc_methtype: 0x9a29
+  __TEXT.__unwind_info: 0x62d8
   __DATA_CONST.__const: 0x5f50
-  __DATA_CONST.__cfstring: 0x91e0
-  __DATA_CONST.__objc_classlist: 0xa28
+  __DATA_CONST.__cfstring: 0x9320
+  __DATA_CONST.__objc_classlist: 0xa38
   __DATA_CONST.__objc_catlist: 0x28
-  __DATA_CONST.__objc_protolist: 0x5d0
+  __DATA_CONST.__objc_protolist: 0x600
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0xf8
-  __DATA_CONST.__objc_superrefs: 0x850
+  __DATA_CONST.__objc_superrefs: 0x860
   __DATA_CONST.__objc_doubleobj: 0x80
   __DATA_CONST.__objc_intobj: 0xd68
   __DATA_CONST.__objc_arraydata: 0x290
   __DATA_CONST.__objc_arrayobj: 0x180
   __DATA_CONST.__objc_dictobj: 0x348
   __DATA_CONST.__objc_floatobj: 0x5b0
-  __DATA_CONST.__auth_got: 0xb28
-  __DATA_CONST.__got: 0x1560
+  __DATA_CONST.__auth_got: 0xb40
+  __DATA_CONST.__got: 0x1588
   __DATA_CONST.__auth_ptr: 0x8
-  __DATA.__objc_const: 0x2ca28
-  __DATA.__objc_selrefs: 0xd258
-  __DATA.__objc_ivar: 0x22b4
-  __DATA.__objc_data: 0x6590
-  __DATA.__lazy_load_got: 0x8
-  __DATA.__data: 0x45c4
-  __DATA.__bss: 0x708
+  __DATA.__objc_const: 0x2d428
+  __DATA.__objc_selrefs: 0xd610
+  __DATA.__objc_ivar: 0x2350
+  __DATA.__objc_data: 0x6630
+  __DATA.__lazy_load_got: 0x10
+  __DATA.__data: 0x4804
+  __DATA.__bss: 0x6f8
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 10639
-  Symbols:   1039
-  CStrings:  17480
+  Functions: 10780
+  Symbols:   1048
+  CStrings:  17779
 
Symbols:
+ _AFDeviceIsLinwoodCapableWithAsrOnServer
+ _LBRequestMutexServiceDelegateGetXPCInterface
+ _LBRequestMutexServiceGetXPCInterface
+ _LBRequestMutexServiceName
+ _OBJC_CLASS_$_CESRServerSpeechRecognizer
+ _OBJC_CLASS_$_CSCompanionRuntimeThresholdKeys
+ _OBJC_CLASS_$_CSLinwoodEnabledAndAvailableMonitor
+ _OBJC_CLASS_$_CSRequestMutexController
+ _OBJC_CLASS_$_DeviceSelectionTriggerAudio
+ _OBJC_CLASS_$_SSRSpeakerProfileEmbeddingServiceListener
+ _kCSAttSiriHSCategoryKey
+ _kSFSpeechProfileDefaultUserId
- _OBJC_CLASS_$_AVAudioFormat
- _OBJC_CLASS_$_AVAudioPCMBuffer
- _kVTEIInputLatency
CStrings:
+ "\n"
+ "!F"
+ "#Bqb"
+ "$\""
+ "%@/%@%-@ch%d-mct%llu.pcm.wav"
+ "%s #deviceSelection AToA Failed to get trigger audio buffer"
+ "%s #deviceSelection AToA exclave trigger; no slice is donated on this build"
+ "%s #deviceSelection AToA trigger audio chunk is empty; no slice to donate"
+ "%s #deviceSelection AToA trigger audio has no buffer timestamp; it cannot be ordered"
+ "%s #deviceSelection AToA trigger audio slice has no samples; nothing donated"
+ "%s #deviceSelection Error - no audio chunk for trigger audio slice, channel: %@"
+ "%s #deviceSelection Trigger audio buffer too short for %lu samples; slice will start at 0"
+ "%s #deviceSelection Trigger audio slice: %lu samples, format: %@, channel: %@"
+ "%s #mutex Request mutex service xpc connection started listening"
+ "%s #mutex owner changed to %lu, notifying clients"
+ "%s #mutex received release, isCompanionRequest: %d, requestId: %@, pid: %d"
+ "%s #mutex received tryAcquire, isCompanionRequest: %d, requestId: %@, holdTimeInMillis: %ld, pid: %d"
+ "%s #mutex release without a current connection"
+ "%s #mutex tryAcquire with feature flag disabled"
+ "%s #mutex tryAcquire without a current connection"
+ "%s #requestLock cannot disable consuming for requestId %@: a companion request holds Audio"
+ "%s #requestLock cannot enable consuming for requestId %@: a local request holds Audio"
+ "%s #requestLock cannot handle PrepareRequest : companion request mutex is held, streamClientType:%lu"
+ "%s #requestLock cannot handle startAudioStream : companion request mutex is held, streamClientType:%lu"
+ "%s #requestlock ignoring companion ASR start for requestId %@, local request mutex is held"
+ "%s #requestlock ignoring local ASR start for requestId %@, companion request mutex is held"
+ "%s #stream #requestLock could not acquire CSRequestMutex"
+ "%s #stream Audio streaming stopping and clearing buffer"
+ "%s #stream resetting audio chunk queue on stream stop as force clear was requested"
+ "%s %@ created server speech recognizer %@"
+ "%s ASR didComplete for requestId %@, releasing request mutex"
+ "%s Acquired local request mutex for startAudioStream, streamClientType:%lu"
+ "%s Added %{public}lu packets to the server speech recognizer (total: %{public}lu packets, %.3f seconds)"
+ "%s Added %{public}lu samples to opus converter"
+ "%s Attending OSD SPG quiet mode requested rows: %lu (threshold %.0f ms), applied rows: %lu (0 = asset unsupported)"
+ "%s Audio injection enabled, skip creating CSAggressiveECModeHandler"
+ "%s CSVoiceTriggerSecondPass[%{public}@]:First pass selected channel %{public}tu, using channel %{public}tu for second pass"
+ "%s CSVoiceTriggerSecondPass[%{public}@]:No first pass score for allowed channels 0x%{public}llx, using first pass channel %{public}tu"
+ "%s CSVoiceTriggerSecondPass[%{public}@]:Siri activation suppressed, skip prewarm"
+ "%s Cannot wait for enrollment voice trigger : %{public}@"
+ "%s Captured turn audio start: startSampleCount=%llu hostTime=%llu route=%@"
+ "%s Created opusConverter: %@"
+ "%s Deferring two shot at %{public}fms of processed audio, audio is %{public}.0fms behind real time"
+ "%s Detected speech start at %{public}fms of processed audio, after the two shot"
+ "%s Detected speech start at %{public}fms of processed audio, no two shot"
+ "%s Device Selection Feature or AToA (Audio Time of Arrival) disabled, returning"
+ "%s Disable PHS since the enrollment gate only needs a Hey Siri detection"
+ "%s Donated trigger audio slice (%@, at: %llu) successfully"
+ "%s Enrollment ended, restoring the exclave asset"
+ "%s Enrollment for locale %{public}@"
+ "%s Enrollment gate finished with error code %lu"
+ "%s Enrollment gate got second pass result %d"
+ "%s Failed to donate trigger audio slice: %@"
+ "%s Failed to save trigger audio slice to file %{public}@"
+ "%s Fingerprint frame skip rate : %lu"
+ "%s Ignoring ASR start for retired requestId %@"
+ "%s Ignoring rising edge at %ldms, not after TRP silStart %.1fms"
+ "%s Linwood enabled and available changed to %{public}@, first pass channels 0x%{public}llx -> 0x%{public}llx. Apply the current voice trigger asset again."
+ "%s Linwood enabled and available changed to %{public}@, first pass channels 0x%{public}llx do not change"
+ "%s Mitigation asset updated, dropping resident mitigator"
+ "%s Mitigation not supported for ctx: %{public}@, skipping neural combiner for requestId: %@"
+ "%s Mitigator config changed from %{public}@ to %{public}@, rebuilding"
+ "%s No final scorecard after %llu ms, releasing session %{public}@"
+ "%s No mitigation config to preload"
+ "%s Preloaded URES Mitigator for %{public}@"
+ "%s Received empty packets array from audio converter"
+ "%s Remote audio source stopped with endpoint mode unset; treating as manual stop"
+ "%s Selected multi-user TRP candidate trpCandidateId: %{public}@"
+ "%s Setting the exclave asset for enrollment locale %{public}@ failed, restoring the regular asset"
+ "%s Silence to speech transition detected at %ldms with currentSignalDuration: %f"
+ "%s Skip AFTM - shadow mode on HomePod Classic"
+ "%s Stopping CSAttSiriTwoShotDetector"
+ "%s TSSD: reference voice profile was not ready within %.3f seconds, target skipped"
+ "%s TSSD: target scored %.3f vs threshold %.3f (selfPlatform:%lu originatingDeviceType:%lu recordRoute:%{public}@)"
+ "%s Trigger Audio length %lu, format: %@"
+ "%s Two shot feedback eligible: %d, silence threshold: %.0f ms, requestMHUUID: %@"
+ "%s Two shot heartbeat = %{public}llu, processedAudioMs: %{public}.0f, silenceDurationMs: %{public}.0f, armed: %d, didDetectSpeech: %d, didNotifyTwoShot: %d"
+ "%s Unable to preload Ures mitigator with err: %{public}@"
+ "%s Using %{public}@=%{public}@ from section %{public}@"
+ "%s VoiceTrigger is already listening, reuse it for the enrollment gate"
+ "%s VoiceTrigger is disabled, clean up second pass checker cached irs"
+ "%s VoiceTrigger is disabled, keep cached irs on HomePod"
+ "%s Waiting for enrollment voice trigger"
+ "%s Wrote trigger audio slice as a PCM WAV file: %@"
+ "%s assistantd sends server ASR audio for %{public}@; not encoding it here"
+ "%s endpointerTurnXPCService two shot detector at %f"
+ "%s skip purging cached irs for endpoint asset"
+ "%s stopping audio stream and clearing buffer since companion user turn ended"
+ "+[CSMyriadPHash getTriggerAudioForVoiceTriggerInfo:withHostTime:writeFile:]"
+ "-[CSAggressiveECModeHandler init]"
+ "-[CSAsset(SpeakerRecognition) _firstNumberForKey:inSectionKeys:]"
+ "-[CSAttSiriConnectionManager setupRequestMutexServiceListener]"
+ "-[CSAttSiriEndpointerTurnXPCService twoShotDetector:didDetectTwoShotAtTime:]_block_invoke"
+ "-[CSAttSiriInRequestSpkrIdNode _addReferenceVoiceProfileAndWait:withReferenceAudio:context:]"
+ "-[CSAttSiriInRequestSpkrIdNode _addReferenceVoiceProfileAndWait:withReferenceAudio:context:]_block_invoke"
+ "-[CSAttSiriOSDProvider start:useOwnVoiceVAD:startOfSpeechThresholdInMs:completion:]_block_invoke"
+ "-[CSAttSiriSSRNode _holdSessionForFinalScoreCard:]_block_invoke"
+ "-[CSAttSiriSSRNode _notifyLocalSRBridgeWithScoreCard:]"
+ "-[CSAttSiriSpeechPresenceMessageBuilder didGenerateMultiUserTRPCandidatePackage:selectedTRPCandidateId:]"
+ "-[CSAttSiriSpeechRecognitionNode _opusConverter]"
+ "-[CSAttSiriSpeechRecognitionNode audioConverterDidConvertPackets:packets:durationInSec:timestamp:arrivalTimestampToAudioRecorder:]"
+ "-[CSAttSiriTwoShotDetector _evaluateOSDFeatures:]"
+ "-[CSAttSiriTwoShotDetector startWithRecordContext:voiceTriggerEventInfo:requestMHUUID:]_block_invoke"
+ "-[CSAttSiriTwoShotDetector stop]_block_invoke"
+ "-[CSAttSiriUresNode _preloadMitigatorForAsset:]_block_invoke"
+ "-[CSAttSiriUresNode invalidateMitigator]_block_invoke"
+ "-[CSAudioStreamProviderServiceHandler _stopStreamingAndClearBuffer]"
+ "-[CSBuiltInVoiceTrigger _finishEnrollmentGateWithTriggerInfo:errorCode:]"
+ "-[CSBuiltInVoiceTrigger _handleEnrollmentGateSecondPassResult:]"
+ "-[CSBuiltInVoiceTrigger _setExclaveAsset:fallbackLocale:completion:]_block_invoke"
+ "-[CSBuiltInVoiceTrigger awaitEnrollmentVoiceTriggerWithCompletion:]_block_invoke"
+ "-[CSBuiltInVoiceTrigger beginEnrollmentForLocale:]_block_invoke"
+ "-[CSBuiltInVoiceTrigger endEnrollment]_block_invoke"
+ "-[CSBuiltInVoiceTrigger linwoodEnabledAndAvailableMonitor:didReceiveEnabledAndAvailable:]_block_invoke"
+ "-[CSDeviceSelectionNotifier _notifyTriggerAudioSliceVoiceTriggerInfo:]"
+ "-[CSDeviceSelectionNotifier _notifyTriggerAudioSliceVoiceTriggerInfo:]_block_invoke"
+ "-[CSIntuitiveConvRequestHandler didCompleteRecognitionTaskWithStatistics:requestId:endpointMode:error:]"
+ "-[CSRequestMutexServiceHandler releaseCSRequestMutex:requestId:resourceType:]"
+ "-[CSRequestMutexServiceHandler requestMutexOwnerDidChange:]"
+ "-[CSRequestMutexServiceHandler tryAcquireCSRequestMutex:requestId:resourceType:holdTimeInMillis:completion:]"
+ "-[CSVoiceTriggerSecondPass _secondPassChannelForFirstPassChannel:channelSelectionScores:isLinwoodEnabledAndAvailable:]"
+ "2"
+ "3"
+ "@\"<CSAttSiriTwoShotDetectorOutputDelegate>\""
+ "@\"<CSBuiltInVoiceTriggering>\"16@0:8"
+ "@\"BMSource\""
+ "@\"CSAttSiriTwoShotDetector\""
+ "@\"CSRequestMutexServiceHandler\""
+ "@36@0:8@16^Q24B32"
+ "AB"
+ "B24@0:8@\"NSString\"16"
+ "CSAttSiriTwoShotDetector"
+ "CSAttSiriTwoShotDetector queue"
+ "CSAttSiriTwoShotDetectorOutputDelegate"
+ "CSBuiltInVoiceTriggering"
+ "CSLinwoodEnabledAndAvailableMonitorDelegate"
+ "CSRequestMutexControllerObserver"
+ "CSRequestMutexServiceHandler"
+ "CSVoiceTriggerManagerProviding"
+ "Companion request mutex is held; local ASR start rejected"
+ "LBRequestMutexService"
+ "Local request mutex is held; companion ASR start rejected"
+ "Q36@0:8Q16@24B32"
+ "RequestMutexServiceListener"
+ "StopAndClearBuffer"
+ "T@\"<CSAttSiriTwoShotDetectorOutputDelegate>\",W,N,V_outputDelegate"
+ "T@\"<CSSpeakerRecognitionSession>\",&,N,V_finishingSession"
+ "T@\"CSAttSiriTwoShotDetector\",&,N,V_twoShotDetector"
+ "T@\"CSConnectionListener\",&,N,V_requestMutexServiceListener"
+ "T@\"CSFAudioConverter\",&,N,V_opusConverter"
+ "T@\"CSRequestMutexServiceHandler\",&,N,V_requestMutexServiceHandler"
+ "T@\"NSString\",C,N,V_enrollmentLocale"
+ "T@\"NSString\",C,N,V_mitigatorConfigFile"
+ "T@\"NSString\",C,N,V_requestMHUUID"
+ "T@?,C,N,V_enrollmentGateCompletion"
+ "TB,N,V_didDeferTwoShot"
+ "TB,N,V_enrollmentGateStartedAPVoiceTrigger"
+ "TB,N,V_isArmed"
+ "TB,N,V_isDeviceLinwoodCapableWithAsrOnServer"
+ "TB,N,V_isListeningWithActiveCallContext"
+ "TB,N,V_keepMitigatorLoaded"
+ "TB,N,V_precomputedEmbeddingEnabled"
+ "TB,N,V_serverAudioSentByClient"
+ "TB,N,V_suppressSiriActivation"
+ "TB,V_discardingPendingAudio"
+ "TB,V_isEnrollmentGateActive"
+ "TQ,N,V_heartbeat"
+ "TQ,N,V_serverSpeechRecognizerTotalPacketsDelivered"
+ "Td,N,V_audioDeliveryLagMs"
+ "Td,N,V_serverSpeechRecognizerTotalProcessedAudioDuration"
+ "Td,N,V_silenceThresholdMs"
+ "Td,N,V_vtExtraAudioAtStartMs"
+ "Tq,N,V_risingEdgeTimestampMs"
+ "TriggerAudioSlice-"
+ "Vv36@0:8B16@\"NSString\"20Q28"
+ "Vv36@0:8B16@20Q28"
+ "Vv52@0:8B16@\"NSString\"20Q28q36@?<v@?B@\"NSError\">44"
+ "Vv52@0:8B16@20Q28q36@?44"
+ "_addReferenceVoiceProfileAndWait:withReferenceAudio:context:"
+ "_armWithRecordContext:voiceTriggerEventInfo:"
+ "_audioDeliveryLagMs"
+ "_audioMutexLock"
+ "_audioMutexRequestId"
+ "_cleanUpSecondPassCheckerCachedIrs"
+ "_didDeferTwoShot"
+ "_disarm"
+ "_discardingPendingAudio"
+ "_enrollmentGateCompletion"
+ "_enrollmentGateStartedAPVoiceTrigger"
+ "_enrollmentLocale"
+ "_evaluateOSDFeatures:"
+ "_finishEnrollmentGateWithTriggerInfo:errorCode:"
+ "_finishingSession"
+ "_firstNumberForKey:inSectionKeys:"
+ "_handleEnrollmentGateSecondPassResult:"
+ "_heartbeat"
+ "_holdSessionForFinalScoreCard:"
+ "_holdsAudioMutex"
+ "_isArmed"
+ "_isDeviceLinwoodCapableWithAsrOnServer"
+ "_isEnrollmentGateActive"
+ "_isLinwoodEnabledAndAvailable"
+ "_isListeningWithActiveCallContext"
+ "_isLocalDeviceSiriRequest"
+ "_keepMitigatorLoaded"
+ "_mitigatorConfigFile"
+ "_notifyLocalSRBridgeWithScoreCard:"
+ "_notifyTriggerAudioSliceVoiceTriggerInfo:"
+ "_numberForKey:inSection:"
+ "_opusConverter"
+ "_precomputedEmbeddingEnabled"
+ "_preloadMitigatorForAsset:"
+ "_recordAudioRequestMutexHeldForRequestId:"
+ "_releaseAudioRequestMutexForRequestId:"
+ "_releaseAudioRequestMutexIfHeld"
+ "_requestMutexServiceHandler"
+ "_requestMutexServiceListener"
+ "_retiredRequestIds"
+ "_retiredRequestIdsLock"
+ "_risingEdgeTimestampMs"
+ "_secondPassChannelForFirstPassChannel:channelSelectionScores:isLinwoodEnabledAndAvailable:"
+ "_serverAudioSentByClient"
+ "_serverSpeechRecognizerTotalPacketsDelivered"
+ "_serverSpeechRecognizerTotalProcessedAudioDuration"
+ "_setExclaveAsset:fallbackLocale:completion:"
+ "_shouldDonateTriggerAudioSlice"
+ "_shouldHoldSessionForFinalScoreCard"
+ "_shouldPublishFinalScoreCardToLocalSRBridge"
+ "_shouldRequestExclaveAudioWithProvider:"
+ "_shouldRunVoiceTrigger"
+ "_shouldWaitForReferenceProfile"
+ "_silenceThresholdMs"
+ "_startPreloadingMitigator"
+ "_stopStreamingAndClearBuffer"
+ "_suppressSiriActivation"
+ "_trpCandidateFromGuestUser:"
+ "_twoShotDetector"
+ "_vtExtraAudioAtStartMs"
+ "_vtStatsBiomeSource"
+ "addAudioPackets:totalPacketsDelivered:totalProcessedAudioDuration:packetRecordedTime:packetReadyUpstreamTime:"
+ "allowedChannelsBitset"
+ "allowedChannelsBitsetLinwood"
+ "areAllResourcesAvailableToAcquireByOwner:resourceType:"
+ "audioDeliveryLagMs"
+ "awaitEnrollmentVoiceTriggerWithCompletion:"
+ "beginEnrollmentForLocale:"
+ "builtInVoiceTrigger"
+ "cancelEnrollmentVoiceTriggerWait"
+ "decodeConfigFrom:shouldExcludeBSSChannels:isLinwoodEnabledAndAvailable:"
+ "deviceSelectionTriggerAudioSliceMs"
+ "didDeferTwoShot"
+ "didGenerateMultiUserTRPCandidatePackage:selectedTRPCandidateId:"
+ "discardingPendingAudio"
+ "donateTriggerAudioSlice:withCompletion:"
+ "endEnrollment"
+ "enrollmentGateCompletion"
+ "enrollmentGateStartedAPVoiceTrigger"
+ "enrollmentLocale"
+ "extractEmbeddingFromSession:toProfile:withContext:withCompletion:"
+ "f28@0:8Q16B24"
+ "f40@0:8Q16Q24@\"NSString\"32"
+ "f40@0:8Q16Q24@32"
+ "fetchFinalEmbeddingWithCompletion:"
+ "finishingSession"
+ "float32"
+ "getTriggerAudioForVoiceTriggerInfo:withHostTime:writeFile:"
+ "heartbeat"
+ "inRequestSegmentSpkrIdScoreThresholdForSelfPlatform:servingPlatform:recordRoute:"
+ "initWithBuffer:sampleRate:isFloat32:timestamp:triggerStartMachTime:triggerEndMachTime:dspLatency:"
+ "initWithConfigFile:sampleRate:context:queue:delegate:osdAnalyzerAssetLocker:quietRowsPerCompute:quietResumeAfterSilenceMs:"
+ "initWithPrecomputedEmbedding:"
+ "insertObject:atIndex:"
+ "int16"
+ "invalidateMitigator"
+ "isArmed"
+ "isAttendingOSDQuietModeEnabled"
+ "isDeviceLinwoodCapableWithAsrOnServer"
+ "isDeviceSelectionParticipating"
+ "isDeviceSelectionShadowModeEnabled"
+ "isEnabledAndAvailable"
+ "isEnrollmentGateActive"
+ "isListeningWithActiveCallContext"
+ "isRequestIdRetired:"
+ "isRequestLockEnforcingSingleTenancyEnabled"
+ "keepMitigatorLoaded"
+ "linwoodEnabledAndAvailableMonitor:didReceiveEnabledAndAvailable:"
+ "mitigatorConfigFile"
+ "onDeviceCompilationQueue"
+ "osdConfigPath"
+ "precomputedEmbeddingEnabled"
+ "prepareToStartRequestWithStartStreamOption:"
+ "purgeCachedIrForAssetExcludingCurrentAsset:baseCachedIrDir:"
+ "quietModeRows"
+ "releaseAllForRemoteClient:"
+ "releaseCSRequestMutex:requestId:resourceType:"
+ "releaseForOwner:requestId:resourceType:"
+ "releaseForRemoteClient:requestId:isCompanionRequest:resourceType:"
+ "releaseIfHeldForRequestId:resourceType:"
+ "removeCachedIrsForModelType:"
+ "requestMutexOwnerDidChange:"
+ "requestMutexOwnershipChanged:"
+ "requestMutexServiceHandler"
+ "requestMutexServiceListener"
+ "risingEdgeTimestampMs"
+ "sectionKeysForSelfPlatform:servingPlatform:recordRoute:"
+ "serverASR"
+ "serverAudioSentByClient"
+ "serverSpeechRecognizerTotalPacketsDelivered"
+ "serverSpeechRecognizerTotalProcessedAudioDuration"
+ "setAudioDeliveryLagMs:"
+ "setDidDeferTwoShot:"
+ "setDiscardingPendingAudio:"
+ "setEnrollmentGateCompletion:"
+ "setEnrollmentGateStartedAPVoiceTrigger:"
+ "setEnrollmentLocale:"
+ "setFinishingSession:"
+ "setHeartbeat:"
+ "setIsArmed:"
+ "setIsDeviceLinwoodCapableWithAsrOnServer:"
+ "setIsEnrollmentGateActive:"
+ "setIsListeningWithActiveCallContext:"
+ "setKeepMitigatorLoaded:"
+ "setMitigatorConfigFile:"
+ "setOpusConverter:"
+ "setPrecomputedEmbeddingEnabled:"
+ "setRequestMutexServiceHandler:"
+ "setRequestMutexServiceListener:"
+ "setRisingEdgeTimestampMs:"
+ "setServerAudioSentByClient:"
+ "setServerSpeechRecognizerTotalPacketsDelivered:"
+ "setServerSpeechRecognizerTotalProcessedAudioDuration:"
+ "setSilenceThresholdMs:"
+ "setSuppressSiriActivation:"
+ "setTwoShotDetector:"
+ "setVtExtraAudioAtStartMs:"
+ "setupRequestMutexServiceListener"
+ "sha256HashStringFromInputString:"
+ "shouldExcludeBSSChannelsFromVoiceTrigger"
+ "shouldReuseLiveEmbeddingForCCProfile"
+ "silenceThresholdMs"
+ "start:useOwnVoiceVAD:startOfSpeechThresholdInMs:completion:"
+ "startWithRecordContext:voiceTriggerEventInfo:requestMHUUID:"
+ "stopStreamingAndClearBuffer"
+ "supportMindPalaceAmbient"
+ "supportsVoiceTriggerAssetChannelSelection"
+ "suppressSiriActivation"
+ "trailingSilenceDurationThresholdMsForDeviceType:runningInCompanionRuntime:"
+ "trailingSilenceDurationThresholdMsPebbleCompanion"
+ "trailingSilenceDurationThresholdMsPebbleStandalone"
+ "tryAcquireCSRequestMutex:requestId:resourceType:holdTimeInMillis:completion:"
+ "tryAcquireForCompanionWithRequestId:resourceType:"
+ "tryAcquireForLocalWithRequestId:mhId:resourceType:"
+ "tryAcquireForLocalWithRequestId:resourceType:"
+ "tryAcquireForRemoteClient:requestId:isCompanionRequest:resourceType:holdTimeInMillis:"
+ "twoShotDetector"
+ "twoShotDetector:didDetectTwoShotAtTime:"
+ "userId"
+ "v24@0:8@?<v@?@\"NSData\">16"
+ "v24@0:8@?<v@?BQ@\"NSError\">16"
+ "v28@0:8@\"CSLinwoodEnabledAndAvailableMonitor\"16B24"
+ "v32@0:8@\"CSAttSiriTwoShotDetector\"16d24"
+ "v32@0:8@\"SMTMultiUserTRPCandidate\"16@\"NSString\"24"
+ "v40@0:8B16B20d24@?32"
+ "vtExtraAudioAtStartMs"
- "#Bab"
- "%@/%@%@.pcm.wav"
- "%s #deviceSelection Error - no audio chunk for channel: %@"
- "%s #deviceSelection Error appending buffer to generator: %@"
- "%s #deviceSelection configured to grab maximum of %f seconds of audio"
- "%s #deviceSelection signature duration == 0.0, skipping"
- "%s Captured turn audio start: startSampleCount=%llu hostTime=%llu fromExclave=%d route=%@"
- "%s Created OSDAnalyzer: %{public}@"
- "%s Donated fingerprint (%@, at: %llu) successfully"
- "%s Failed to donate fingerprint: %@"
- "%s Failed to save shazam signature chunk to file %{public}@"
- "%s Fingerprint duration = %f Signature len = %d channel = %@"
- "%s Signature length %lu"
- "%s Silence to speech transition detected at %ldms"
- "%s Skipping NC inference for requestId %@: mitigation bypassed for this context"
- "%s TSSD: target scored %.3f vs threshold %.3f"
- "%s VoiceTrigger is disabled, clean up cached ir path"
- "%s Wrote the fingerprint audio buffer as a PCM WAV file: %@"
- "%s purging for specific device is not handled here"
- "%s stopping audio stream since companion user turn ended"
- "+[CSMyriadPHash _generateFingerPrintFromVoiceTriggerInfo:audioHostTime:usingGenerator:]"
- "+[CSMyriadPHash generateFingerprintForVoiceTriggerInfo:forTime:]"
- "-[CSAttSiriOSDProvider start:useOwnVoiceVAD:completion:]_block_invoke"
- "-[CSAttSiriSSRNode speakerRecognitionSession:hasSpeakerInfo:]_block_invoke_2"
- "-[CSAttSiriSpeechPresenceMessageBuilder didGenerateMultiUserTRPCandidatePackage:]"
- "-[CSBuiltInVoiceTrigger _stopListening]"
- "-[CSBuiltInVoiceTrigger _stopListening]_block_invoke"
- "-[CSDeviceSelectionNotifier _notifyFingerprintForVoiceTriggerInfo:]"
- "-[CSDeviceSelectionNotifier _notifyFingerprintForVoiceTriggerInfo:]_block_invoke"
- "-[CSOnDeviceCachedIrPurgingHandler _purgeCachedIrFilesWithAsset:]"
- "@32@0:8@16^Q24"
- "@40@0:8@16^Q24@32"
- "C!E"
- "SHSignatureGenerator"
- "ShazamPCM-"
- "T"
- "T@\"NSString\",C,N,V_previousRequestId"
- "TB,N,V_turnAudioFromExclave"
- "_cleanUpOnDeviceCompilationPath"
- "_generateFingerPrintFromVoiceTriggerInfo:audioHostTime:usingGenerator:"
- "_notifyFingerprintForVoiceTriggerInfo:"
- "_previousRequestId"
- "_turnAudioFromExclave"
- "appendBuffer:atTime:error:"
- "dataRepresentation"
- "deviceSelectionShazamDuration"
- "donateFingerprint:forTimestamp:triggerStartMachTime:triggerEndMachTime:withCompletion:"
- "duration"
- "floatChannelData"
- "frameCapacity"
- "generateFingerprintForVoiceTriggerInfo:forTime:"
- "initWithCommonFormat:sampleRate:channels:interleaved:"
- "initWithPCMFormat:frameCapacity:"
- "int16ChannelData"
- "isDeviceSelectionEnabled"
- "purgeCachedIrForTrialAssetExcludingCurrentAsset:baseCachedIrDir:"
- "removeOnDeviceCachedPath"
- "setFrameLength:"
- "setTurnAudioFromExclave:"
- "softlink:r:path:/System/Library/Frameworks/ShazamKit.framework/ShazamKit"
- "start:useOwnVoiceVAD:completion:"
- "trailingSilenceDurationThresholdMsForDeviceType:"
- "trailingSilenceDurationThresholdMsPebble"
- "turnAudioFromExclave"
- "v32@0:8B16B20@?24"
```
