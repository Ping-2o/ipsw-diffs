## AirPlayReceiver

> `/System/Library/PrivateFrameworks/AirPlayReceiver.framework/AirPlayReceiver`

```diff

-1005.13.1.1.0
-  __TEXT.__text: 0x17ce2c
-  __TEXT.__objc_methlist: 0xaec
+1015.8.1.0.0
+  __TEXT.__text: 0x17fe70
+  __TEXT.__objc_methlist: 0xb2c
   __TEXT.__const: 0x2762b
   __TEXT.__dlopen_cstrs: 0xad
-  __TEXT.__gcc_except_tab: 0x890
-  __TEXT.__cstring: 0x33399
+  __TEXT.__gcc_except_tab: 0x89c
+  __TEXT.__cstring: 0x341c2
   __TEXT.__oslogstring: 0x2eb
-  __TEXT.__unwind_info: 0x16e0
+  __TEXT.__unwind_info: 0x1720
   __TEXT.__eh_frame: 0x128
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2048
+  __DATA_CONST.__const: 0x20b8
   __DATA_CONST.__objc_classlist: 0x58
+  __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xbf0
+  __DATA_CONST.__objc_selrefs: 0xc20
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x48
   __DATA_CONST.__objc_arraydata: 0x10
-  __DATA_CONST.__got: 0x998
-  __AUTH_CONST.__const: 0x9420
-  __AUTH_CONST.__cfstring: 0xbaa0
-  __AUTH_CONST.__objc_const: 0x1550
+  __DATA_CONST.__got: 0x9c8
+  __AUTH_CONST.__const: 0x9440
+  __AUTH_CONST.__cfstring: 0xbd80
+  __AUTH_CONST.__objc_const: 0x15a0
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__objc_intobj: 0x18
-  __AUTH_CONST.__auth_got: 0x1e58
+  __AUTH_CONST.__auth_got: 0x1ed8
   __AUTH.__objc_data: 0x280
   __DATA.__objc_ivar: 0x174
   __DATA.__data: 0x17c40
-  __DATA.__bss: 0x610
+  __DATA.__bss: 0x620
   __DATA.__common: 0xa80
   __DATA_DIRTY.__objc_data: 0xf0
   __DATA_DIRTY.__data: 0x380

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 1715
-  Symbols:   3610
-  CStrings:  5208
+  Functions: 1736
+  Symbols:   3660
+  CStrings:  5289
 
Symbols:
+ +[APAVAudioSessionManager bidirectionalAudioSessionManager]
+ -[AVAudioSession(APAVAudioSessionManager) ap_setIsAirPlayOdeonSetupSession:error:]
+ -[AVAudioSession(APAVAudioSessionManager) ap_setMXSessionPropertyWithLogging:value:error:]
+ -[AirPlayReceiverPlatform setIsBidirectionalAudioActive:]
+ GCC_except_table1029
+ GCC_except_table1144
+ GCC_except_table1163
+ GCC_except_table1214
+ GCC_except_table1218
+ GCC_except_table1271
+ GCC_except_table1279
+ GCC_except_table1281
+ GCC_except_table1325
+ GCC_except_table1391
+ GCC_except_table429
+ GCC_except_table495
+ GCC_except_table545
+ GCC_except_table605
+ GCC_except_table609
+ GCC_except_table616
+ GCC_except_table624
+ GCC_except_table762
+ _APAudioFormatGetSupportedTransportAudioFormatsBidirectionalAudioReceiver
+ _APAudioFormatToASBD
+ _APReceiverAudioSessionRealTimeWriteAudio
+ _APReceiverAudioSessionWriteAudio
+ _APSIsBidirectionalAudioReceiverEnabled
+ _AVAudioSessionModeVoiceChat
+ _AirPlayManagedDefaultsLogging_HandleReceiverManagedDefaultsLoggingChanged
+ _AudioComponentFindNext
+ _AudioComponentInstanceDispose
+ _AudioComponentInstanceNew
+ _AudioOutputUnitStart
+ _AudioOutputUnitStop
+ _AudioUnitRender
+ _AudioUnitUninitialize
+ _CFPreferencesAppSynchronize
+ _LogControlCF
+ _MirroredRingBufferFree
+ _MirroredRingBufferInit
+ __HandleLikelyResumableInterruptionTimeout
+ __InputAudioEnsureTornDown
+ __InputAudioRenderCallback
+ __OBJC_$_CATEGORY_AVAudioSession_$_APAVAudioSessionManager
+ __OBJC_$_CATEGORY_INSTANCE_METHODS_AVAudioSession_$_APAVAudioSessionManager
+ __PauseOnMediaAudioInterruption
+ __PostAdvertisingDidChange
+ __SetUpBidirectionalAudioSessionAndPublishID
+ __TerminateSessionOnAudioInterruption
+ ___59+[APAVAudioSessionManager bidirectionalAudioSessionManager]_block_invoke
+ ____StartAudioSessionsIfNeeded_block_invoke
+ ___audioSession_createAudioInput_block_invoke
+ ___audioSession_createAudioInput_block_invoke_2
+ ___block_descriptor_48_e8_32r_e15_v24?0r^v8r^v16lr32l8
+ ___block_descriptor_76_e8_32o40o_e8_v12?0i8ls32l8s40l8
+ __dispatch_source_type_data_add
+ _airplayReqProcessor_ensurePairingServices
+ _audioSession_audioInputEncoderInputCallback
+ _audioSession_destroyAudioInput
+ _bidirectionalAudioSessionManager.onceToken
+ _bidirectionalAudioSessionManager.sessionManager
+ _dispatch_source_merge_data
+ _kAPReceiverAudioSessionOption_InputEncryptionKey
+ _kAPReceiverAudioSessionOption_InputPeerPort
+ _kFigEndpointPlaybackSessionState_Paused
+ _kFigEndpointPlaybackSessionState_Playing
+ _kFigEndpointPlaybackSessionState_Stopped
+ _kMXSessionProperty_IsAirPlayOdeonSetupSession
+ _socket
- GCC_except_table1014
- GCC_except_table1127
- GCC_except_table1146
- GCC_except_table1197
- GCC_except_table1201
- GCC_except_table1254
- GCC_except_table1262
- GCC_except_table1264
- GCC_except_table1308
- GCC_except_table1371
- GCC_except_table419
- GCC_except_table482
- GCC_except_table532
- GCC_except_table592
- GCC_except_table596
- GCC_except_table603
- GCC_except_table611
- GCC_except_table748
- ___block_descriptor_68_e8_32o40o_e8_v12?0i8ls32l8s40l8
CStrings:
+ " (denied by MX: insufficient priority)"
+ "### AudioInput: AudioConverterNew failed: %#m\n"
+ "### AudioInput: socket() failed: %d\n"
+ "### Failed to %sactivate media AVAudioSession due to error: %@%s\n"
+ "### InputAudio: AudioOutputUnitStart failed: %#m\n"
+ "### InputAudio: no VoiceProcessingIO AudioComponent\n"
+ "### Invalid session type: %d.\n"
+ "### Setting BidirectionalAudio AVAudioSession to [%s] failed with error %@\n"
+ "### [%{ptr}] Bidirectional-audio stream requires a bidirectional-audio session\n"
+ "### [%{ptr}] Bidirectional-audio stream requires stream encryption keys\n"
+ "%@ AudioInput (BidirectionalAudio) destroyed\n"
+ "%@ Created audio input session\n"
+ "%@ Creating audio input session\n"
+ "%@ InputAudio setting up\n"
+ "%@ InputAudio setup complete (%u Hz, %u ch, %u bit)\n"
+ "%@ InputAudio torn down\n"
+ "%@ [AudioInput] Overriding peer port to %d]\n"
+ "-[AVAudioSession(APAVAudioSessionManager) ap_setMXSessionPropertyWithLogging:value:error:]"
+ "-[AirPlayReceiverPlatform setIsBidirectionalAudioActive:]"
+ "1015.8.1"
+ "APReceiverAudioSessionRealTimeWriteAudio"
+ "APReceiverAudioSessionWriteAudio"
+ "AVAudioSessionInterruptionEndLikelyToBeResumableKey"
+ "Added a new %s session.\n"
+ "AirPlayCALMLoudness"
+ "AirPlayServerLoggingLevel"
+ "AirPlayServerLoggingOutput"
+ "Audio Interruption: %@-%@, options: %@\n"
+ "AudioInput: APSCryptorEncryptMessage failed: %#m\n"
+ "AudioInput: AudioConverterFillComplexBuffer failed: %#m\n"
+ "AudioInput: sendto errno=%d\n"
+ "BidirectionalAudio"
+ "BidirectionalAudio recording session id published: %lld\n"
+ "BidirectionalAudioSessionID"
+ "CoreUtils"
+ "InputEncryptionKey"
+ "InputPeerPort"
+ "MediaControlSenderLogControlCF"
+ "Music/"
+ "OSStatus APPairingServicesCoreUtilsCreate(CFAllocatorRef, APPairingServicesRef *)"
+ "OSStatus _InputAudioEnsureSetup(APReceiverAudioSessionPlatformRef)"
+ "OSStatus _StartAudioSessionsIfNeeded(AirPlayReceiverSessionRef)_block_invoke"
+ "OSStatus _StartServers(AirPlayReceiverServerRef)"
+ "OSStatus airplayReqProcessor_ensurePairingServices(APReceiverRequestProcessorRef, Boolean, APSTransportMessageProcessingStatus *)"
+ "OSStatus audioSession_createAudioInput(APReceiverAudioSessionRealTimeStateRef, sockaddr_ip, CFDictionaryRef)"
+ "OSStatus audioSession_createAudioInputEncoder(APReceiverAudioSessionRealTimeStateRef)"
+ "OSStatus coreUtilsPairing_HandleSetup(APPairingServicesRef, CFStringRef, CFDataRef, CFDataRef *, Boolean *)"
+ "Releasing %s session\n"
+ "ServerConnectionInfo"
+ "ServerPort"
+ "Set BidirectionalAudio AVAudioSession to [%s]\n"
+ "TXTRecord"
+ "Video ended, restoring MR playback state %u from sender\n"
+ "[%@] %@ property set to %@.\n"
+ "[%@] Failed to set %@ property with err: %@.\n"
+ "[%{ptr}] APPairingServicesCoreUtils created.\n"
+ "[%{ptr}] APReceiverAudioSession [%{ptr}] already started\n"
+ "[%{ptr}] Audio interruption is likely resumable. Survive it for up to %u seconds.\n"
+ "[%{ptr}] Bidirectional-audio session requires HomeKit or account-owner pair-verify\n"
+ "[%{ptr}] Created %s pairing services [%{ptr}]\n"
+ "[%{ptr}] General audio setup, stream type %d\n"
+ "[%{ptr}] Ignoring MR playback state %u from sender while the video player owns it\n"
+ "[%{ptr}] Likely-resumable audio interruption did not end in %u seconds. Terminate session.\n"
+ "[%{ptr}] Likely-resumable audio interruption ended and it is resumable. Cancel the timer.\n"
+ "[%{ptr}] Likely-resumable audio interruption ended, but it is not resumable. Terminate session.\n"
+ "[%{ptr}] Media audio session was paused on resumable interruption.\n"
+ "[%{ptr}] Not paused on media audio interruption. Do nothing.\n"
+ "[%{ptr}] Publishing video player state %@ as MR playback state %u\n"
+ "[%{ptr}] Started %u seconds timer for likely-resumable audio interruption.\n"
+ "[%{ptr}] Starting APReceiverAudioSession [%{ptr}] set up before prepare for media\n"
+ "_InputAudioEnsureSetup"
+ "_InputAudioRenderCallback"
+ "_StartAudioSessionsIfNeeded_block_invoke"
+ "_StartLikelyResumableInterruptionTimer"
+ "_StartServers"
+ "active"
+ "airplayReqProcessor_ensurePairingServices"
+ "audioSession_createAudioInput"
+ "audioSession_createAudioInputEncoder"
+ "audioSession_initializeInputCryptor"
+ "audioSession_sendAvailableAudioInput"
+ "bidirectionalAudioStream"
+ "com.apple.airplay.audioinput.sender"
+ "com.apple.airplay.bidirectionalAudioSessionIDDidChange"
+ "disablePairSetupThrottling"
+ "inactive"
+ "isBidirectionalAudioActive %d -> %d\n"
+ "isBidirectionalAudioSession"
+ "isLikelyResumable"
+ "legacy"
+ "likelyResumableInterruptionTimeoutSecs"
+ "mediaBidirectionalAudio"
+ "mediaStandard"
+ "mrPlaybackStateFromSender"
+ "networkClockAsyncStartDurationMs"
+ "receiverSessionCount: %d -> %d (media %d -> %d)\n"
+ "updateVideoPlaybackState"
+ "void _HandleLikelyResumableInterruptionTimeout(void *)"
+ "void _InputAudioEnsureTornDown(APReceiverAudioSessionPlatformRef)"
+ "void _PauseOnMediaAudioInterruption(AirPlayReceiverSessionRef)"
+ "void _SetUpBidirectionalAudioSessionAndPublishID(AirPlayReceiverPlatform *)"
+ "void _StartLikelyResumableInterruptionTimer(AirPlayReceiverSessionRef)"
+ "void audioSession_destroyAudioInput(APReceiverAudioSessionRealTimeStateRef)"
+ "void audioSession_sendAvailableAudioInput(APReceiverAudioSessionRealTimeStateRef)"
- "### Failed to %sactivate media AVAudioSession due to error: %@\n"
- "1005.13.1.1"
- "Added a new AirPlay session.\n"
- "Audio Interruption: %@-%@\n"
- "OSStatus APPairingServicesCoreUtilsCreate(CFAllocatorRef, Boolean, APPairingServicesRef *)"
- "OSStatus coreUtilsPairing_HandleSetup(APPairingServicesRef, CFStringRef, APSecurityMode, CFDataRef, CFDataRef *, Boolean *)"
- "Releasing AirPlay session\n"
- "[%@] Failed to set IsAirPlayReceiverSession property with err: %@.\n"
- "[%@] Failed to set IsEligibleForNowPlayingAppConsideration property with err: %@.\n"
- "[%@] IsAirPlayReceiverSession property set to YES.\n"
- "[%@] IsEligibleForNowPlayingAppConsideration property set to NO.\n"
- "[%{ptr}-%s] Prefer No Interruption set to true for audio mode: %@ with return %d.\n"
- "[%{ptr}] APPairingServicesCoreUtils (%s) created.\n"
- "[%{ptr}] Created legacy pairing services [%{ptr}]\n"
- "[%{ptr}] Created pairing services [%{ptr}] for pair-setup.\n"
- "[%{ptr}] Created pairing services [%{ptr}] for pair-verify\n"
- "[%{ptr}] General audio setup\n"
- "[%{ptr}] Sender doesn't support SurviveAudioInterruption. Do nothing. \n"
- "[%{ptr}] Sender supports resumable interruption. Was paused on media audio interruption? %s.\n"
- "private"
- "public"
- "receiverSessionCount: %d -> %d\n"
- "void _StartServers(AirPlayReceiverServerRef)"
```
