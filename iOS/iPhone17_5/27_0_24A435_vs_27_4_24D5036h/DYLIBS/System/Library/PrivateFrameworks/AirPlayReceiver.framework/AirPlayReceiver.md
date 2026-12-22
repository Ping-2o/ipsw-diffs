## AirPlayReceiver

> `/System/Library/PrivateFrameworks/AirPlayReceiver.framework/AirPlayReceiver`

```diff

-980.77.1.2.0
-  __TEXT.__text: 0x17be4c
-  __TEXT.__objc_methlist: 0xaec
-  __TEXT.__const: 0x275db
+1025.2.1.0.0
+  __TEXT.__text: 0x17fe6c
+  __TEXT.__objc_methlist: 0xb2c
+  __TEXT.__const: 0x27639
   __TEXT.__dlopen_cstrs: 0xad
-  __TEXT.__gcc_except_tab: 0x834
-  __TEXT.__cstring: 0x33175
+  __TEXT.__gcc_except_tab: 0x89c
+  __TEXT.__cstring: 0x341c2
   __TEXT.__oslogstring: 0x2eb
-  __TEXT.__unwind_info: 0x1690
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
-  __DATA_CONST.__objc_selrefs: 0xbe0
+  __DATA_CONST.__objc_selrefs: 0xc20
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x48
   __DATA_CONST.__objc_arraydata: 0x10
-  __DATA_CONST.__got: 0x988
-  __AUTH_CONST.__const: 0x9400
-  __AUTH_CONST.__cfstring: 0xba60
-  __AUTH_CONST.__objc_const: 0x1550
+  __DATA_CONST.__got: 0x9c8
+  __AUTH_CONST.__const: 0x9440
+  __AUTH_CONST.__cfstring: 0xbd80
+  __AUTH_CONST.__objc_const: 0x15a0
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__objc_intobj: 0x18
-  __AUTH_CONST.__auth_got: 0x1e30
+  __AUTH_CONST.__auth_got: 0x1ed8
   __AUTH.__objc_data: 0x280
   __DATA.__objc_ivar: 0x174
-  __DATA.__data: 0x17cb0
-  __DATA.__bss: 0x5e8
+  __DATA.__data: 0x17c40
+  __DATA.__bss: 0x620
   __DATA.__common: 0xa80
   __DATA_DIRTY.__objc_data: 0xf0
-  __DATA_DIRTY.__data: 0x310
-  __DATA_DIRTY.__bss: 0x1a8
+  __DATA_DIRTY.__data: 0x380
+  __DATA_DIRTY.__bss: 0x1c0
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox
   - /System/Library/Frameworks/CoreAudio.framework/CoreAudio
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: B7BEBF3B-DCF2-3395-B106-F449A30FDB1C
-  Functions: 1703
-  Symbols:   3579
-  CStrings:  5194
+  UUID: EFDDAFF6-AD3E-38A7-8A78-853DA13D53F9
+  Functions: 1736
+  Symbols:   3660
+  CStrings:  5289
 
Symbols:
+ +[APAVAudioSessionManager bidirectionalAudioSessionManager]
+ -[AVAudioSession(APAVAudioSessionManager) ap_setIsAirPlayOdeonSetupSession:error:]
+ -[AVAudioSession(APAVAudioSessionManager) ap_setMXSessionPropertyWithLogging:value:error:]
+ -[AirPlayReceiverPlatform setIsBidirectionalAudioActive:]
+ GCC_except_table101
+ GCC_except_table1029
+ GCC_except_table105
+ GCC_except_table107
+ GCC_except_table110
+ GCC_except_table113
+ GCC_except_table1144
+ GCC_except_table115
+ GCC_except_table1163
+ GCC_except_table119
+ GCC_except_table1214
+ GCC_except_table1218
+ GCC_except_table124
+ GCC_except_table127
+ GCC_except_table1271
+ GCC_except_table1279
+ GCC_except_table128
+ GCC_except_table1281
+ GCC_except_table132
+ GCC_except_table1325
+ GCC_except_table1391
+ GCC_except_table148
+ GCC_except_table151
+ GCC_except_table152
+ GCC_except_table156
+ GCC_except_table159
+ GCC_except_table166
+ GCC_except_table167
+ GCC_except_table183
+ GCC_except_table194
+ GCC_except_table216
+ GCC_except_table218
+ GCC_except_table225
+ GCC_except_table231
+ GCC_except_table429
+ GCC_except_table495
+ GCC_except_table545
+ GCC_except_table605
+ GCC_except_table609
+ GCC_except_table616
+ GCC_except_table624
+ GCC_except_table762
+ GCC_except_table85
+ GCC_except_table89
+ _APAdvertiserInfoCopyNameWithoutMDNSLabelSuffix
+ _APAdvertiserUpdateAdvertising
+ _APAudioFormatGetSupportedTransportAudioFormatsBidirectionalAudioReceiver
+ _APAudioFormatToASBD
+ _APReceiverAudioSessionRealTimeWriteAudio
+ _APReceiverAudioSessionWriteAudio
+ _APSGetClusterMemberIDForSurroundRole
+ _APSGetSurroundRoleFromClusterSummary
+ _APSIsBidirectionalAudioReceiverEnabled
+ _APSIsHomeAccessory
+ _APSIsHomeTheaterSurroundEnabled
+ _APSIsTerminusMeshRegistrationEnabled
+ _APSSurroundToOdeonFallbackEnabled
+ _APTransportSocketQoSFromConnectionQoS
+ _AVAudioSessionModeVoiceChat
+ _AudioComponentFindNext
+ _AudioComponentInstanceDispose
+ _AudioComponentInstanceNew
+ _AudioOutputUnitStart
+ _AudioOutputUnitStop
+ _AudioUnitRender
+ _AudioUnitUninitialize
+ _MirroredRingBufferFree
+ _MirroredRingBufferInit
+ _OBJC_CLASS_$_NSFileManager
+ __APAdvertiserUpdateAdvertising
+ __HandleLikelyResumableInterruptionTimeout
+ __InputAudioEnsureTornDown
+ __InputAudioRenderCallback
+ __IsWiFiDECaptureAllowed.sBuildAllowsCapture
+ __IsWiFiDECaptureAllowed.sOnce
+ __OBJC_$_CATEGORY_AVAudioSession_$_APAVAudioSessionManager
+ __OBJC_$_CATEGORY_INSTANCE_METHODS_AVAudioSession_$_APAVAudioSessionManager
+ __PauseOnMediaAudioInterruption
+ __PostAdvertisingDidChange
+ __SetUpBidirectionalAudioSessionAndPublishID
+ __ShouldUseHardwareVolume
+ __TerminateSessionOnAudioInterruption
+ __UpdateAdvertisingIfStarted
+ ___59+[APAVAudioSessionManager bidirectionalAudioSessionManager]_block_invoke
+ ___APAdvertiserUpdateAdvertising_block_invoke
+ ____IsWiFiDECaptureAllowed_block_invoke
+ ____StartAudioSessionsIfNeeded_block_invoke
+ ___audioSession_createAudioInput_block_invoke
+ ___audioSession_createAudioInput_block_invoke_2
+ ___block_descriptor_48_e8_32r_e15_v24?0r^v8r^v16lr32l8
+ ___block_descriptor_76_e8_32o40o_e8_v12?0i8ls32l8s40l8
+ ___getMRNowPlayingInfoMediaTypeAudioSymbolLoc_block_invoke
+ ___getMRNowPlayingInfoMediaTypeVideoSymbolLoc_block_invoke
+ ___getkMRMediaRemoteNowPlayingInfoStrictMediaTypeSymbolLoc_block_invoke
+ ___getkMRMediaRemoteNowPlayingInfoTypeAudioSymbolLoc_block_invoke
+ ___getkMRMediaRemoteNowPlayingInfoTypeVideoSymbolLoc_block_invoke
+ __dispatch_source_type_data_add
+ _airplayReqProcessor_ensurePairingServices
+ _audioSession_audioInputEncoderInputCallback
+ _audioSession_destroyAudioInput
+ _bidirectionalAudioSessionManager.onceToken
+ _bidirectionalAudioSessionManager.sessionManager
+ _dispatch_source_merge_data
+ _getMRNowPlayingInfoMediaTypeAudioSymbolLoc.ptr
+ _getMRNowPlayingInfoMediaTypeVideo
+ _getMRNowPlayingInfoMediaTypeVideoSymbolLoc.ptr
+ _getkMRMediaRemoteNowPlayingInfoMediaType
+ _getkMRMediaRemoteNowPlayingInfoStrictMediaType
+ _getkMRMediaRemoteNowPlayingInfoStrictMediaTypeSymbolLoc.ptr
+ _getkMRMediaRemoteNowPlayingInfoTypeAudioSymbolLoc.ptr
+ _getkMRMediaRemoteNowPlayingInfoTypeVideo
+ _getkMRMediaRemoteNowPlayingInfoTypeVideoSymbolLoc.ptr
+ _kAPReceiverAudioSessionOption_AudioQoS
+ _kAPReceiverAudioSessionOption_InputEncryptionKey
+ _kAPReceiverAudioSessionOption_InputPeerPort
+ _kAPReceiverAudioSessionOption_RTCPQoS
+ _kAPTransportConnectionOption_QualityOfService
+ _kFigEndpointPlaybackSessionState_Paused
+ _kFigEndpointPlaybackSessionState_Playing
+ _kFigEndpointPlaybackSessionState_Stopped
+ _kMXSessionProperty_IsAirPlayOdeonSetupSession
+ _socket
+ _sysInfo_updateAdvertiserInfo
- GCC_except_table1001
- GCC_except_table104
- GCC_except_table106
- GCC_except_table109
- GCC_except_table1114
- GCC_except_table112
- GCC_except_table1133
- GCC_except_table114
- GCC_except_table117
- GCC_except_table1184
- GCC_except_table1188
- GCC_except_table123
- GCC_except_table1241
- GCC_except_table1249
- GCC_except_table1251
- GCC_except_table1296
- GCC_except_table134
- GCC_except_table1359
- GCC_except_table139
- GCC_except_table142
- GCC_except_table150
- GCC_except_table157
- GCC_except_table158
- GCC_except_table174
- GCC_except_table185
- GCC_except_table207
- GCC_except_table208
- GCC_except_table214
- GCC_except_table220
- GCC_except_table409
- GCC_except_table472
- GCC_except_table521
- GCC_except_table579
- GCC_except_table583
- GCC_except_table590
- GCC_except_table598
- GCC_except_table735
- GCC_except_table88
- GCC_except_table99
- __APAdvertiserInfoCopyAndRemoveMDNSLabelSuffix
- __APAdvertiserProcessP2PConfig
- __UpdateAdvertiserInfo
- ___APAdvertiserBTLEManagerUpdatePreferences_block_invoke
- ___block_descriptor_68_e8_32o40o_e8_v12?0i8ls32l8s40l8
- _kAPAdvertiserProperty_AdvertiserInfo
- _kAPAdvertiserProperty_P2PConfig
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
+ "-[AirPlayReceiverMediaRemoteHelper setMRNowPlayingInfo:withMergePolicy:]"
+ "-[AirPlayReceiverPlatform setIsBidirectionalAudioActive:]"
+ "/private/var/Managed Preferences/mobile/com.apple.wifianalyticsd.plist"
+ "1025.2.1"
+ "APAdvertiser.%{ptr}.dnssd"
+ "APAdvertiser.%{ptr}.nan"
+ "APAdvertiserInfoCopyNameWithoutMDNSLabelSuffix"
+ "APAdvertiserUpdateAdvertising"
+ "APReceiverAudioSessionRealTimeWriteAudio"
+ "APReceiverAudioSessionWriteAudio"
+ "AVAudioSessionInterruptionEndLikelyToBeResumableKey"
+ "Added a new %s session.\n"
+ "AirPlayCALMLoudness"
+ "Audio Interruption: %@-%@, options: %@\n"
+ "AudioInput: APSCryptorEncryptMessage failed: %#m\n"
+ "AudioInput: AudioConverterFillComplexBuffer failed: %#m\n"
+ "AudioInput: sendto errno=%d\n"
+ "AudioQoS"
+ "BidirectionalAudio"
+ "BidirectionalAudio recording session id published: %lld\n"
+ "BidirectionalAudioSessionID"
+ "CoreUtils"
+ "Dispatching onto HTTP queue in order to handle stall state: %u\n"
+ "Handling of stall state: %u finished\n"
+ "InputEncryptionKey"
+ "InputPeerPort"
+ "MRNowPlayingInfoMediaTypeAudio"
+ "MRNowPlayingInfoMediaTypeVideo"
+ "Music/"
+ "Now running on HTTP queue in order to handle stall state: %u\n"
+ "OSStatus APPairingServicesCoreUtilsCreate(CFAllocatorRef, APPairingServicesRef *)"
+ "OSStatus _InputAudioEnsureSetup(APReceiverAudioSessionPlatformRef)"
+ "OSStatus _StartAudioSessionsIfNeeded(AirPlayReceiverSessionRef)_block_invoke"
+ "OSStatus _StartServers(AirPlayReceiverServerRef)"
+ "OSStatus _UpdateAdvertisingIfStarted(AirPlayReceiverServerRef)"
+ "OSStatus airplayReqProcessor_ensurePairingServices(APReceiverRequestProcessorRef, Boolean, APSTransportMessageProcessingStatus *)"
+ "OSStatus audioSession_createAudioInput(APReceiverAudioSessionRealTimeStateRef, sockaddr_ip, CFDictionaryRef)"
+ "OSStatus audioSession_createAudioInputEncoder(APReceiverAudioSessionRealTimeStateRef)"
+ "OSStatus coreUtilsPairing_HandleSetup(APPairingServicesRef, CFStringRef, CFDataRef, CFDataRef *, Boolean *)"
+ "RTCPQoS"
+ "Releasing %s session\n"
+ "ServerConnectionInfo"
+ "ServerPort"
+ "Set BidirectionalAudio AVAudioSession to [%s]\n"
+ "Skipping WiFiDiagnosticExtension capture (%@): not collected on this build\n"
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
+ "[%{ptr}] Not the main session - Dropping now playing client\n"
+ "[%{ptr}] Not the main session - Dropping now playing info\n"
+ "[%{ptr}] Not the main session - Dropping playback state\n"
+ "[%{ptr}] Overriding media type from video to audio.\n"
+ "[%{ptr}] Publishing video player state %@ as MR playback state %u\n"
+ "[%{ptr}] Started %u seconds timer for likely-resumable audio interruption.\n"
+ "[%{ptr}] Starting APReceiverAudioSession [%{ptr}] set up before prepare for media\n"
+ "_APAdvertiserApplyAdvertiserInfo"
+ "_APAdvertiserUpdateAdvertising"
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
+ "kMRMediaRemoteNowPlayingInfoStrictMediaType"
+ "kMRMediaRemoteNowPlayingInfoTypeAudio"
+ "kMRMediaRemoteNowPlayingInfoTypeVideo"
+ "legacy"
+ "likelyResumableInterruptionTimeoutSecs"
+ "mediaBidirectionalAudio"
+ "mediaStandard"
+ "mrPlaybackStateFromSender"
+ "networkClockAsyncStartDurationMs"
+ "pgs"
+ "receiverSessionCount: %d -> %d (media %d -> %d)\n"
+ "streamConnectionKeyQoS"
+ "sysInfo_updateAdvertiserInfo"
+ "tightSyncGroupUUID"
+ "updateVideoPlaybackState"
+ "void _HandleLikelyResumableInterruptionTimeout(void *)"
+ "void _InputAudioEnsureTornDown(APReceiverAudioSessionPlatformRef)"
+ "void _PauseOnMediaAudioInterruption(AirPlayReceiverSessionRef)"
+ "void _PostAdvertisingDidChange(void)"
+ "void _SetUpBidirectionalAudioSessionAndPublishID(AirPlayReceiverPlatform *)"
+ "void _StartLikelyResumableInterruptionTimer(AirPlayReceiverSessionRef)"
+ "void audioSession_destroyAudioInput(APReceiverAudioSessionRealTimeStateRef)"
+ "void audioSession_sendAvailableAudioInput(APReceiverAudioSessionRealTimeStateRef)"
- "### Failed to %sactivate media AVAudioSession due to error: %@\n"
- "980.77.1.2"
- "Added a new AirPlay session.\n"
- "Audio Interruption: %@-%@\n"
- "Call to WiFiDiagnosticExtension for stall state: %u finished\n"
- "Dispatching onto HTTP queue in order to call WiFiDiagnosticExtension for stall state: %u\n"
- "Now running on HTTP queue in order to call WiFiDiagnosticExtension for stall state: %u\n"
- "OSStatus APPairingServicesCoreUtilsCreate(CFAllocatorRef, Boolean, APPairingServicesRef *)"
- "OSStatus _UpdateAdvertiserInfo(AirPlayReceiverServerRef)"
- "OSStatus _UpdateAdvertising(AirPlayReceiverServerRef)"
- "OSStatus coreUtilsPairing_HandleSetup(APPairingServicesRef, CFStringRef, APSecurityMode, CFDataRef, CFDataRef *, Boolean *)"
- "Releasing AirPlay session\n"
- "Terminus_MeshRegistration"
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
- "_APAdvertiserInfoCopyAndRemoveMDNSLabelSuffix"
- "_APAdvertiserProcessP2PConfig"
- "_APAdvertiserSetAdvertiserInfo"
- "_UpdateAdvertiserInfo"
- "_UpdateAdvertiserP2PConfig"
- "advertiserInfo"
- "private"
- "public"
- "receiverSessionCount: %d -> %d\n"
- "void _StartServers(AirPlayReceiverServerRef)"
```
