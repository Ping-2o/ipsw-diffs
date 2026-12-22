## AirPlaySender

> `/System/Library/PrivateFrameworks/AirPlaySender.framework/AirPlaySender`

```diff

-980.77.1.2.0
-  __TEXT.__text: 0x244090
-  __TEXT.__objc_methlist: 0x7ec
-  __TEXT.__cstring: 0x8ec83
-  __TEXT.__const: 0x61f0
-  __TEXT.__gcc_except_tab: 0xa88
-  __TEXT.__dlopen_cstrs: 0x5c1
+1025.2.1.0.0
+  __TEXT.__text: 0x253970
+  __TEXT.__objc_methlist: 0x81c
+  __TEXT.__cstring: 0x92734
+  __TEXT.__const: 0x62c0
+  __TEXT.__gcc_except_tab: 0xaf4
+  __TEXT.__dlopen_cstrs: 0x61a
   __TEXT.__oslogstring: 0x1009
-  __TEXT.__unwind_info: 0x58c0
+  __TEXT.__unwind_info: 0x5b98
   __TEXT.__eh_frame: 0x48
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x76a8
+  __DATA_CONST.__const: 0x7968
   __DATA_CONST.__objc_classlist: 0x38
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x48
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xb08
+  __DATA_CONST.__objc_selrefs: 0xb98
   __DATA_CONST.__objc_superrefs: 0x38
   __DATA_CONST.__objc_arraydata: 0x170
-  __DATA_CONST.__got: 0x2388
-  __AUTH_CONST.__const: 0x7780
-  __AUTH_CONST.__cfstring: 0x148e0
+  __DATA_CONST.__got: 0x2420
+  __AUTH_CONST.__const: 0x7a40
+  __AUTH_CONST.__cfstring: 0x14c80
   __AUTH_CONST.__objc_const: 0xed0
   __AUTH_CONST.__objc_dictobj: 0x1b8
   __AUTH_CONST.__objc_intobj: 0x150

   __AUTH.__objc_data: 0x190
   __AUTH.__data: 0x878
   __DATA.__objc_ivar: 0x88
-  __DATA.__data: 0x18690
-  __DATA.__bss: 0x608
+  __DATA.__data: 0x187e0
+  __DATA.__bss: 0x630
   __DATA.__common: 0xa04
   __DATA_DIRTY.__objc_data: 0xa0
-  __DATA_DIRTY.__data: 0xf78
-  __DATA_DIRTY.__bss: 0x788
+  __DATA_DIRTY.__data: 0xfe8
+  __DATA_DIRTY.__bss: 0x7a0
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox
   - /System/Library/Frameworks/CoreAudio.framework/CoreAudio
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 2D49B39B-FB65-366B-9AB5-6995E5E0FEBF
-  Functions: 11443
-  Symbols:   8664
-  CStrings:  11583
+  UUID: 028CEBF9-0A1C-310E-8964-DB3D0B27B681
+  Functions: 11753
+  Symbols:   8839
+  CStrings:  11880
 
Symbols:
+ -[CUPairingManager(APPairingClientCoreUtils) allPairedPeers]
+ -[CUPairingManager(APPairingClientCoreUtils) migrateUngroupedPeer:groupID:]
+ -[CUPairingManager(APPairingClientCoreUtils) migrateUngroupedPeersForGroup:peers:]
+ -[CUPairingManager(APPairingClientCoreUtils) removePairedPeer:]
+ GCC_except_table131
+ GCC_except_table26
+ GCC_except_table31
+ GCC_except_table33
+ GCC_except_table50
+ GCC_except_table77
+ GCC_except_table78
+ GCC_except_table79
+ GCC_except_table80
+ GCC_except_table81
+ GCC_except_table82
+ GCC_except_table83
+ GCC_except_table95
+ GCC_except_table96
+ _APAudioFormatCopyPreferredBidirectionalAudioFormats
+ _APAudioFormatGetSupportedTransportAudioFormatsBidirectionalAudioSender
+ _APCarPlayCarNeedsVTAlwaysActive
+ _APEndpointAddNowPlayingAppMetrics
+ _APEndpointCopyAudioOutputLatencyMsForStream
+ _APEndpointFlushAndAddNowPlayingAppMetrics
+ _APEndpointPayloadRequiresCompositionRefresh
+ _APEndpointShouldTrackNowPlayingApps
+ _APMetadataSourceBeginRecordingNowPlayingAppDurations
+ _APMetadataSourceFlushAndCopyNowPlayingAppDurations
+ _APMetadataSourceResetNowPlayingAppDurations
+ _APPairingClientCoreUtilsCopyMigratableUngroupedPeers
+ _APPairingClientCoreUtilsCreateOrphanedPeersFromGroupInfo
+ _APPairingClientCoreUtilsMigrateUngroupedPeers
+ _APPairingClientCoreUtilsPatchUnpairedPeerWithGroupID
+ _APSAPAPExtensionConvertLoudnessInfoDictContentTypeToBBuf
+ _APSAPAPExtensionConvertLoudnessInfoDictLibraryLoudnessToBBuf
+ _APSAudioHoseMetricCollectorSetSenderRTMetrics
+ _APSCMTimeMakeWithRTPTimestamp
+ _APSGetSurroundRoleFromClusterMemberID
+ _APSIsBidirectionalAudioSenderEnabled
+ _APSIsHomeAccessory
+ _APSIsHomeTheaterSurroundEnabled
+ _APSIsUpdateInfoForwardingEnabled
+ _APSRTPPacketHandlerGetRTPPayloadTypeForTransportMessageType
+ _APSRTPPacketHandlerGetTransportMessageTypeForRTPPayloadType
+ _APSenderSessionGetFallbackToInfraReasonForUnselectedTransport
+ _APTDiagnosticSendStreamInfo
+ _APTNANDataSessionGetDatapathRSSI
+ _APTransportConnectionQoSFromSocketQoS
+ _APTransportDeviceForwardAirPlayInfoToBrowser
+ _APTransportTrafficCapturePrepareForCollection
+ _BDAEndpointCreateWithEndpointDescription
+ _BDAEndpointDescriptionCreateWithTransportDevice
+ _BDAEndpointManagerCreate
+ _BDAEndpointManagerCreateEx
+ _BDAEndpointManagerGetShared
+ _BDAEndpointManagerGetShared.once
+ _BDAEndpointManagerGetShared.sBDAEndpointManager
+ _BDAGetEndpointManager
+ _BDAGetEndpointManager.sCreateOnce
+ _FigCFNumberGetCFIndex
+ _FigCFSetGetCount
+ _FigEndpointAudioSinkResume
+ _FigEndpointGetClassID
+ _FigEndpointManagerRemoteCopyBidirectionalAudioManager
+ _FigEndpointSetProperty
+ _FigSignalErrorAt3
+ _OBJC_CLASS_$_CUSystemMonitor
+ __DefaultRuneLocale
+ ___60-[CUPairingManager(APPairingClientCoreUtils) allPairedPeers]_block_invoke
+ ___63-[CUPairingManager(APPairingClientCoreUtils) removePairedPeer:]_block_invoke
+ ___APMetadataSourceBeginRecordingNowPlayingAppDurations_block_invoke
+ ___APMetadataSourceFlushAndCopyNowPlayingAppDurations_block_invoke
+ ___APMetadataSourceResetNowPlayingAppDurations_block_invoke
+ ___APPairingClientCoreUtilsCreateOrphanedPeersFromGroupInfo_block_invoke
+ ___APPairingClientCoreUtilsCreateOrphanedPeersFromGroupInfo_block_invoke_2
+ ___APPairingClientCoreUtilsMigrateUngroupedPeers_block_invoke
+ ___BDAEndpointManagerGetShared_block_invoke
+ ___BDAGetEndpointManager_block_invoke
+ ___audioStream_handleIncomingInputDataMessage_block_invoke
+ ___audioStream_resetInputDataProcessing_block_invoke
+ ___bdaManager_Invalidate_block_invoke
+ ___bdaManager_createTransportDeviceFromInfo_block_invoke
+ ___block_descriptor_40_e8_32o_e15_v24?0r^v8r^v16ls32l8
+ ___block_descriptor_48_e8_32o40o_e29_v32?0"CUPairedPeer"8Q16^B24ls32l8s40l8
+ ___block_descriptor_48_e8_32o40r_e29_v24?0"NSArray"8"NSError"16lr40l8s32l8
+ ___block_descriptor_48_e8_32o40r_e34_v32?0"NSString"8"NSArray"16^B24ls32l8r40l8
+ ___block_descriptor_56_e15_v24?0r^v8r^v16l
+ ___carEndpoint_handleVideoPlayerBackButtonEvent_block_invoke
+ ___coreUtilsPairing_updatePairingGroupInfoIfNeeded_block_invoke_2
+ ___endpointCluster_reconcileResponsiveAudioTransports_block_invoke
+ ___endpoint_performRemoteTeardown_block_invoke
+ ___endpoint_performRemoteTeardown_block_invoke_2
+ ___endpoint_performRemoteTeardown_block_invoke_3
+ ___endpoint_startPowerSourceMonitorIfNeeded_block_invoke
+ ___endpoint_startPowerSourceMonitorIfNeeded_block_invoke_2
+ ___endpoint_startPowerSourceMonitorIfNeeded_block_invoke_3
+ ___manager_create_block_invoke_6
+ ___maskrune
+ _airPlayDescription_isAppleHomeAccessory
+ _apsession_getUsageDescription
+ _audioStream_getAPStreamType
+ _audioStream_handleIncomingInputDataMessage
+ _audioStream_resetInputDataProcessing
+ _bdaDescription_CopyDebugDescription
+ _bdaDescription_CopyFeatures
+ _bdaDescription_CopyProperty
+ _bdaDescription_DescribesSameTransportDevice
+ _bdaDescription_Finalize
+ _bdaDescription_HasFeature
+ _bdaDescription_SetProperty
+ _bdaDescription_copyAudioFormats
+ _bdaDescription_copyDeviceID
+ _bdaDescription_copyMACAddress
+ _bdaDescription_copyName
+ _bdaDescription_copySourceVersion
+ _bdaEndpoint_Activate
+ _bdaEndpoint_CopyDebugDescription
+ _bdaEndpoint_CopyProperty
+ _bdaEndpoint_Deactivate
+ _bdaEndpoint_Dissociate
+ _bdaEndpoint_Finalize
+ _bdaEndpoint_SetDelegate
+ _bdaEndpoint_SetDelegateRouting
+ _bdaEndpoint_SetProperty
+ _bdaEndpoint_activateInternal
+ _bdaEndpoint_callDelegateHandleFailed
+ _bdaEndpoint_clearEndpointState
+ _bdaEndpoint_copyShowInfoDictionary
+ _bdaEndpoint_copyStreams
+ _bdaEndpoint_createAudioHALDevices
+ _bdaEndpoint_deactivateInternal
+ _bdaEndpoint_deferredHandleSenderSessionFailed
+ _bdaEndpoint_dissociateInternal
+ _bdaEndpoint_dissociateStreamsAndStopSenderSession
+ _bdaEndpoint_handleSenderSessionFailed
+ _bdaEndpoint_handleStreamFailed
+ _bdaEndpoint_isConnected
+ _bdaEndpoint_resetActivationState
+ _bdaEndpoint_stopListeningToSenderSessionAndStreamsNotifications
+ _bdaEndpoint_updateStatus
+ _bdaManager_CopyDebugDescription
+ _bdaManager_CopyProperty
+ _bdaManager_Finalize
+ _bdaManager_Invalidate
+ _bdaManager_create
+ _bdaManager_createEndpoint
+ _bdaManager_destroyEndpoint
+ _bdaManager_notifyAvailableEndpointsChanged
+ _bdaManager_removeEndpointForID
+ _bufferedAudioEngine_isHoseClusterBuddy
+ _carManager_reportBonjourEventToCarKit
+ _carManager_reportBonjourSuccessIfNeeded
+ _emp_demoteEndpoint
+ _endpointAggregate_handleAudioStreamResumed
+ _endpointCluster_activateSubEndpointForcingTransportIfNeeded
+ _endpointCluster_copyActivatedSubEndpointsByTransportType
+ _endpointCluster_copyActivationOptionsForcingTransportType
+ _endpointCluster_copyForcedTransportForResponsiveAudio
+ _endpointCluster_failDelayMSecsForFailureCount.kFailDelayLadderPercent
+ _endpointCluster_failureCountForSubEndpoint
+ _endpoint_forwardUpdateInfo
+ _endpoint_handleAudioStreamResumed
+ _endpoint_startPowerSourceMonitorIfNeeded
+ _endpoint_stopPowerSourceMonitor
+ _endpoint_updateInactivityTimer
+ _gLogCategory_BDAEndpoint
+ _gLogCategory_BDAEndpointDescription
+ _gLogCategory_BDAEndpointManager
+ _gLogCategory_BDAEndpointManagerFactory
+ _kAPEndpointAggregateCreationOptionKey_ClusterType
+ _kAPEndpointCommandForwardToVideoPlayback_Params
+ _kAPEndpointCommandForwardToVideoPlayback_ParamsKey_Action
+ _kAPEndpointCommandForwardToVideoPlayback_ParamsVal_FadeOut
+ _kAPEndpointCoreAnalyticsDictionaryKey_IsWireless
+ _kAPEndpointDescriptionProperty_SupportsReceiverSideCALMLoudness
+ _kAPEndpointDescriptionProperty_SurroundRole
+ _kAPEndpointNowPlayingAppHistogramBounds
+ _kAPEndpointProperty_AudioOutputLatencyMs
+ _kAPEndpointProperty_SurroundRole
+ _kAPEndpointSharedContextParsingAudioEngineOption_IsBidirectionalAudio
+ _kAPEndpointStreamBufferedAudioEngineCreationOption_ForceFirstRemoteMediaTime
+ _kAPEndpointStreamConnectionKey_QoS
+ _kAPHALAudioDeviceCreationOptionDeviceType_BidirectionalAudio
+ _kAPSDynamicLatencyManagerVariantIdentifier_B525
+ _kAPSEndpointStreamAudioHoseRegistrarRegistrationOption_SurroundRole
+ _kBDAEndpointCreationOption_EventRecorder
+ _kBDAEndpointCreationOption_SenderSessionFactory
+ _kBDAEndpointDescriptionVTable
+ _kBDAEndpointDescription_BaseClassWrapper
+ _kBDAEndpointDescription_Class
+ _kBDAEndpointManagerVTable
+ _kBDAEndpointManager_BaseClassWrapper
+ _kBDAEndpointManager_FigEndpointManagerClassWrapper
+ _kBDAEndpointVTable
+ _kBDAEndpoint_BaseClassWrapper
+ _kBDAEndpoint_FigEndpointClassWrapper
+ _kFigEndpointActivateOptionKey_ForcedTransportType
+ _kFigEndpointCarPlayVideoPlaybackButton_BackButton
+ _kFigEndpointCarPlayVideoPlaybackButton_HideVideoButton
+ _kFigEndpointCarPlayVideoPlaybackPlayerEvent_ButtonTapped
+ _kFigEndpointForcedTransportType_Infra
+ _kFigEndpointInfoKey_DeviceName
+ _kFigEndpointInfoKey_NetworkAddress
+ _kFigEndpointInfoKey_NetworkPort
+ _kFigEndpointInfoKey_TXTRecord
+ _kFigEndpointManagerType_BidirectionalAudio
+ _kFigEndpointNotification_CarPlayVideoPlaybackPlayerEvent
+ _kFigEndpointProperty_CarPlayScreenFadeDurationInSeconds
+ _kFigEndpointProperty_SnoopCollectionPathPattern
+ _kFigEndpointStreamProperty_SupportsReceiverSideCALMLoudness
+ _kFigEndpointSubType_HomeAccessory
+ _kFigEndpointType_BidirectionalAudio
+ _metadataSource_closeNowPlayingAppEntry
+ _objc_release_x24
+ _objc_release_x26
+ _objc_release_x27
+ _objc_retain_x8
+ _sessionfactory_RemoveAirPlaySession
+ _sessionfactory_RemoveSessionClient
+ _stream_isBidirectionalAudio
- GCC_except_table127
- GCC_except_table48
- GCC_except_table67
- GCC_except_table68
- GCC_except_table69
- GCC_except_table70
- GCC_except_table71
- GCC_except_table72
- GCC_except_table73
- GCC_except_table88
- _APSEndpointStreamAudioHoseRegistrarRegisterProtocolDriverHoseLegacy
- _APSKeyHolderCreateEncryptionKeysForStream
- _APTDiagnosticMulticastDataToAllHosts
- _APTransportTrafficCaptureFlushForSysdiagnose
- _FigSignalErrorAtGM
- _OUTLINED_FUNCTION_272
- _OUTLINED_FUNCTION_273
- _OUTLINED_FUNCTION_274
- _OUTLINED_FUNCTION_275
- _OUTLINED_FUNCTION_276
- _OUTLINED_FUNCTION_277
- _OUTLINED_FUNCTION_278
- _OUTLINED_FUNCTION_279
- _OUTLINED_FUNCTION_280
- ___block_descriptor_48_e15_v24?0r^v8r^v16l
- ___endpoint_prepareLocalTeardown_block_invoke
- ___endpoint_prepareLocalTeardown_block_invoke_2
- ___endpoint_prepareLocalTeardown_block_invoke_3
- ___epp_EnsureAuthorizedWithCompletionCallback_block_invoke_2
- _apsession_getNANRSSI
- _apsession_requiresHKPairVerify
- _audioStream_preWarmNANDataSession
- _bufferedAudioEngine_isHoseInStereoPair
- _carManager_isDisconnectCausedBySignalInterference
- _carManager_reportBonjourFailureToCarKit
- _endpointCluster_getNumSubEndpointsActivated
- _endpoint_startInactivityTimer
- _kAPCarPlayCarServicesInterface_FailureInfoConnectionPhase_Discovery
- _kAPCarPlayCarServicesInterface_FailureInfoConnectionPhase_Running
- _kAPCarPlayCarServicesInterface_FailureInfoDiscoveryType_Bonjour
- _kAPCarPlayCarServicesInterface_FailureInfoKey_TransportType
- _kAPCarPlayCarServicesInterface_FailureInfoReason_ConnectionReset
- _kAPCarPlayCarServicesInterface_FailureInfoReason_NoBonjourRecord
- _kAPCarPlayCarServicesInterface_FailureInfoReason_NoConnectCmd
- _kAPCarPlayCarServicesInterface_FailureInfoReason_WiFiLinkUnusable
CStrings:
+ "\t[indexed] identifier: %@ infoKeys: %@\n"
+ "\t[ungrouped] identifier: %@  publicKey: %@\n"
+ "### BDAEndpoint %{ptr}: endpoint must be deactivated/dissociated before deallocation!\n"
+ "%@ms"
+ "%s%s%s signalled err=%d (%s) (%s) at %s:%d"
+ "-[CUPairingManager(APPairingClientCoreUtils) allPairedPeers]"
+ "-[CUPairingManager(APPairingClientCoreUtils) allPairedPeers]_block_invoke"
+ "-[CUPairingManager(APPairingClientCoreUtils) migrateUngroupedPeer:groupID:]"
+ "-[CUPairingManager(APPairingClientCoreUtils) migrateUngroupedPeersForGroup:peers:]"
+ "-[CUPairingManager(APPairingClientCoreUtils) removePairedPeer:]"
+ "-[CUPairingManager(APPairingClientCoreUtils) removePairedPeer:]_block_invoke"
+ "1025.2.1"
+ "5f07515b9cc54c47"
+ "<BDAEndpoint %p>"
+ "<BDAEndpointDescription %p, name=%@, advertiserInfo=%@>"
+ "<BDAEndpointManager %p, endpoints=%ld>"
+ "<ProactiveNANPairing> [%{ptr}] Feature disabled from prefs"
+ "APAudioEngineBufferedAdapter.c"
+ "APEndpoint.m"
+ "APEndpointCreateDecoratedName"
+ "APEndpointInactivityTimeoutType endpoint_determineInactivityTimeoutBehavior(FigEndpointRef, FigEndpointFeatures, CFDictionaryRef)"
+ "APEndpointPlaybackSessionRemoteControl.m"
+ "APEndpointStreamAggregateAudio.c"
+ "APEndpointStreamAudio.%{ptr}.inputDataProcessing"
+ "APPairingClientCoreUtilsPatchUnpairedPeerWithGroupID"
+ "APStreamType APSRTPPacketHandlerGetRTPPayloadTypeForTransportMessageType(OSType)"
+ "APVirtualDisplayTestSink.c"
+ "Action not supported"
+ "AirPlayCALMLoudness"
+ "Allocation error"
+ "AudioAccessory11"
+ "AudioOutputLatencyMs"
+ "BAE [%{ptr}] %s(startup) maxWaitPhaseTwoClusterBuddyMs set to %d (%lld ticks)\n"
+ "BAE [%{ptr}] %s(test) Forcing firstRemoteMediaTime to %1.6f (%lld/%d)\n"
+ "BAE [%{ptr}] %s[0x%04X] (startup) Cluster Member hose [%{ptr}] (%@) Primed -> Ready %s (clusterUUID %@)\n"
+ "BDA"
+ "BDAEndpoint"
+ "BDAEndpoint.%{ptr}.%s"
+ "BDAEndpointCreateWithEndpointDescription"
+ "BDAEndpointDescription"
+ "BDAEndpointDescription.%{ptr}.notification"
+ "BDAEndpointDescriptionCreateWithTransportDevice"
+ "BDAEndpointManager"
+ "BDAEndpointManagerCreate"
+ "BDAEndpointManagerFactory"
+ "BDAGetEndpointManager_block_invoke"
+ "BDAManager: Using advertising override to create endpoint; info: %@"
+ "BackButton"
+ "BidirectionalAudio"
+ "BidirectionalAudio Endpoint Manager [%{ptr}], err %#m\n"
+ "BidirectionalAudio Endpoint Manager creation failed with %#m\n"
+ "Boolean APCarPlayCarNeedsVTAlwaysActive(void)"
+ "Boolean APPairingClientCoreUtilsMigrateUngroupedPeers(void)"
+ "Boolean bdaDescription_HasFeature(APEndpointDescriptionRef, CFIndex)"
+ "Cannot register path"
+ "Creating BidirectionalAudio Endpoint Manager\n"
+ "Creating BidirectionalAudio Endpoint Manager Local\n"
+ "Eligible for fast reactivate"
+ "Failed allocating audio buffer"
+ "Failed to create deep copy"
+ "Failed to de-serialize"
+ "Failed to get all paired peers: %#m\n"
+ "Failed to get all paired peers; migration aborted\n"
+ "Failed to patch ungrouped peer %@ for migration\n"
+ "Failed to remove paired peer [%{ptr}]: %#m\n"
+ "Failed to save migrated peer %@ — migration skipped: %#m\n"
+ "Failed to serialize"
+ "Getting all paired peers\n"
+ "Got %d paired peers\n"
+ "HideVideoButton"
+ "HomeAccessory"
+ "HomeAccessoryBidirectional"
+ "Ignoring voice trigger since VT is actually disabled"
+ "IsBidirectionalAudio"
+ "Item is NULL"
+ "Local HT first loss"
+ "Matched target PPID %@ for %@\n"
+ "Migrated ungrouped peer %@ to group-indexed entry\n"
+ "No data in response"
+ "No group-indexed peers found; nothing to migrate\n"
+ "No incoming message"
+ "No matched request found"
+ "NoIdleTimeout activation option"
+ "OSStatus APMetadataSourceCreateWithNowPlayingAppPID(CFAllocatorRef, pid_t, APMetadataSourceRequestOptions, APMetadataSourceRef *)"
+ "OSStatus BDAEndpointCreateWithEndpointDescription(CFAllocatorRef, APEndpointDescriptionRef, CFDictionaryRef, FigEndpointRef *)"
+ "OSStatus BDAEndpointDescriptionCreateWithTransportDevice(CFAllocatorRef, APTransportDeviceRef, APEndpointDescriptionRef *)"
+ "OSStatus BDAGetEndpointManager(FigEndpointManagerRef *)"
+ "OSStatus BDAGetEndpointManager(FigEndpointManagerRef *)_block_invoke"
+ "OSStatus audioStream_createTransportAudioDataStream(APSenderSessionRef, APSNetworkClockRef, APTransportStreamSendBackingProviderRef, CFStringRef, CFStringRef, APTransportStreamRef *)"
+ "OSStatus audioStream_createTransportAudioInputStream(FigEndpointStreamRef, int *)"
+ "OSStatus audioStream_setupAudioStream(FigEndpointStreamRef, int, CFDictionaryRef, int, APSAudioFormatDescriptionRef, Boolean, CFDataRef, uint64_t, uint64_t *, int *, int *, CFDictionaryRef *, int *, uint32_t *, APSCryptorRef *, APSCryptorRef *)"
+ "OSStatus bdaDescription_CopyFeatures(APEndpointDescriptionRef, APSFeaturesRef *)"
+ "OSStatus bdaDescription_CopyProperty(CMBaseObjectRef, CFStringRef, CFAllocatorRef, void *)"
+ "OSStatus bdaDescription_SetProperty(CMBaseObjectRef, CFStringRef, CFTypeRef)"
+ "OSStatus bdaDescription_copyPropertyInternal(APEndpointDescriptionRef, CFStringRef, CFAllocatorRef, void *)"
+ "OSStatus bdaEndpoint_Activate(FigEndpointRef, FigEndpointFeatures, CFDictionaryRef, FigEndpointActivationCompletionCallback, void *)"
+ "OSStatus bdaEndpoint_CopyProperty(CMBaseObjectRef, CFStringRef, CFAllocatorRef, void *)"
+ "OSStatus bdaEndpoint_Deactivate(FigEndpointRef, CFDictionaryRef, FigEndpointActivationCompletionCallback, void *)"
+ "OSStatus bdaEndpoint_Dissociate(FigEndpointRef)"
+ "OSStatus bdaEndpoint_SetDelegateRouting(FigEndpointRef, const FigEndpointDelegateRouting *)"
+ "OSStatus bdaEndpoint_SetProperty(CMBaseObjectRef, CFStringRef, CFTypeRef)"
+ "OSStatus bdaEndpoint_createSenderSession(FigEndpointRef, APSNetworkClockRef, CFDictionaryRef, APSenderSessionRef *)"
+ "OSStatus bdaEndpoint_initStateFromEndpointDescription(FigEndpointRef)"
+ "OSStatus bdaEndpoint_setupAudioStream(FigEndpointRef, Boolean, FigEndpointStreamRef, Boolean, APAudioEngineVendorRef, CFDictionaryRef, CFStringRef)"
+ "OSStatus bdaEndpoint_setupStreams(FigEndpointRef, FigEndpointFeatures, CFDictionaryRef)"
+ "OSStatus bdaManager_CopyProperty(CMBaseObjectRef, CFStringRef, CFAllocatorRef, void *)"
+ "OSStatus bdaManager_Invalidate(CMBaseObjectRef)"
+ "OSStatus bdaManager_create(CFDictionaryRef, FigEndpointManagerRef *)"
+ "OSStatus bdaManager_createEndpoint(FigEndpointManagerRef, CFDictionaryRef, FigEndpointRef *)"
+ "OSStatus bdaManager_createTransportDeviceFromInfo(CFDictionaryRef, APTransportDeviceRef *)"
+ "OSStatus bdaManager_destroyEndpoint(FigEndpointManagerRef, FigEndpointRef)"
+ "OSStatus bufferedAudioEngine_createLatencyManagerEndpointOptions(FigEndpointStreamAudioEngineRef, APSAudioProtocolDriverHoseControlRef, APSSurroundRole, CFDictionaryRef *)"
+ "OSStatus carEndpoint_prepareFadeOutVideoPlaybackCommand(FigEndpointRef, CFDictionaryRef *)"
+ "OSStatus carEndpoint_sendVideoPlaybackParams(FigEndpointRef, CFDictionaryRef)"
+ "OSStatus carEndpoint_setupSenderSession(FigEndpointRef, APEndpointDescriptionRef, CFDictionaryRef)"
+ "OSStatus coreUtilsPairing_createAirPlayPairingSession(APPairingClientRef, PairingSessionType, Boolean, Boolean, Boolean, PairingSessionRef *)"
+ "OSStatus coreUtilsPairing_performSetupInternal(APPairingClientRef, const CFStringRef, APPairingType, Boolean, Boolean, Boolean, CFStringRef, CFStringRef *, CFDataRef *, CFDataRef *, CFTypeRef *, CFDictionaryRef *)"
+ "OSStatus endpointCluster_activateSubEndpointForcingTransportIfNeeded(FigEndpointRef, FigEndpointRef)"
+ "OSStatus epp_Dissociate(FigEndpointRef)_block_invoke"
+ "OSStatus manager_create(CFDictionaryRef, FigEndpointManagerRef *)_block_invoke"
+ "OSStatus manager_create(CFDictionaryRef, FigEndpointManagerRef *)_block_invoke_3"
+ "OSStatus manager_create(CFDictionaryRef, FigEndpointManagerRef *)_block_invoke_6"
+ "OSStatus sessionfactory_RemoveAirPlaySession(APSenderSessionFactoryRef, CFStringRef)"
+ "OSType APSRTPPacketHandlerGetTransportMessageTypeForRTPPayloadType(OSType)"
+ "Object invalidated"
+ "Override voiceTriggerMode to Voice Activity"
+ "P2POnly"
+ "P2POnlyOnBattery"
+ "Remote Copy BidirectionalAudio Endpoint Manager\n"
+ "Removed paired peer [%{ptr}]: %@\n"
+ "Removing paired peer [%{ptr}]: %@\n"
+ "Scheduling kFigEndpointManagerNotification_AvailableEndpointsChanged in %lld ns with %llu ns leeway\n"
+ "SupportsReceiverSideCALMLoudness"
+ "SurroundRole"
+ "Ungrouped peer migration %s\n"
+ "Ungrouped peer migration already done; skipping\n"
+ "Ungrouped peer migration started\n"
+ "Unknown message type %c%c%c%c\n"
+ "[%{ptr}] %###s: %@"
+ "[%{ptr}] %@ is%s recommended%?{end} with err=%#m"
+ "[%{ptr}] <BidirectionalAudioActivation> Activating endpoint %@ with seed %llu...\n"
+ "[%{ptr}] <BidirectionalAudioActivation> Activating endpoint '%@' with features %#ll{flags} and options %@\n"
+ "[%{ptr}] <BidirectionalAudioActivation> Deactivating endpoint %'@ with reason %'@...\n"
+ "[%{ptr}] <BidirectionalAudioActivation> Endpoint activated for features %#ll{flags}\n"
+ "[%{ptr}] <BidirectionalAudioActivation> Endpoint activation (seed %llu) failed with error %#m.\n"
+ "[%{ptr}] <BidirectionalAudioActivation> Request to deactivate endpoint...\n"
+ "[%{ptr}] <BidirectionalAudioDiscovery> %###s calling APTransportDeviceReconfirm\n"
+ "[%{ptr}] <BidirectionalAudioDiscovery> %###s inStatus = %#m; transportDevice = [%{ptr}]\n"
+ "[%{ptr}] Activation callback %@ for [%{ptr}]"
+ "[%{ptr}] AudioSink set to [%{ptr}]\n"
+ "[%{ptr}] Authorization request callback %@ for [%{ptr}] result %#m"
+ "[%{ptr}] BDAEndpoint invalidated APSenderSessionAirPlay [%{ptr}]\n"
+ "[%{ptr}] BDAEndpoint: Created APSenderSessionAirPlay [%{ptr}]\n"
+ "[%{ptr}] BDAEndpointDescription finalizing.\n"
+ "[%{ptr}] Bidirectional-audio endpoint [%{ptr}] is not tracked for [%@]"
+ "[%{ptr}] Bidirectional-audio endpoint already exists for [%@]"
+ "[%{ptr}] Bidirectional-audio stream requires CoreUtils pairing for encryption\n"
+ "[%{ptr}] Bonjour events monitoring: sending Bonjour info to CarKit: %@"
+ "[%{ptr}] COLLISION %@ clusterPlus [%{ptr}] subEndpointPlus [%{ptr}] has inner [%{ptr}] but found real [%{ptr}]"
+ "[%{ptr}] COLLISION %@ plus [%{ptr}] has inner [%{ptr}] but found real [%{ptr}]"
+ "[%{ptr}] Checking if need to report failure for disconnect reason: %d"
+ "[%{ptr}] Completion callback %@ for [%{ptr}]"
+ "[%{ptr}] Create: initial SupportsReceiverSideCALMLoudness=%d"
+ "[%{ptr}] Created BDAEndpoint with name %@\n"
+ "[%{ptr}] Created BDAEndpointManager"
+ "[%{ptr}] Created bidirectional-audio endpoint [%{ptr}] for [%@]"
+ "[%{ptr}] Created transport audio data input stream [%{ptr}]\n"
+ "[%{ptr}] Destroying bidirectional-audio endpoint [%{ptr}] for [%@]"
+ "[%{ptr}] Dissociating inner [%{ptr}]"
+ "[%{ptr}] Duplicate activate in stage %d; keeping current activation\n"
+ "[%{ptr}] Ensure Authorized with inner [%{ptr}] proxyID %@"
+ "[%{ptr}] Fail delay timer already running, discarding requested delay of %llu ms for subEndpoint [%{ptr}]%?{end}, failure count %ld"
+ "[%{ptr}] Failed to remove session for deviceID %@: %#m\n"
+ "[%{ptr}] Finalizing BDAEndpointManager"
+ "[%{ptr}] Forcing %@ transport for activating subEndpoint [%{ptr}]"
+ "[%{ptr}] Ignoring AvoidAuthentication for bidirectional audio\n"
+ "[%{ptr}] Ignoring subEndpoint [%{ptr}] failure, cluster is deactivated"
+ "[%{ptr}] Immediately triggering lost cluster buddy reconnect logic for [%{ptr}] (session state: %s, reason: %s)"
+ "[%{ptr}] Inactivity timeout type: %s%?{end} (%s)\n"
+ "[%{ptr}] Invalidating BDAEndpointManager"
+ "[%{ptr}] Monitoring power source for inactivity timer\n"
+ "[%{ptr}] NAN RSSI sample failed: %#m\n"
+ "[%{ptr}] NowPlaying app duration recording started, seed %@\n"
+ "[%{ptr}] NowPlaying app entry closed after %.3f s: %@\n"
+ "[%{ptr}] Power source changed: now on %s power\n"
+ "[%{ptr}] Power source monitor creation fail"
+ "[%{ptr}] RA Reconcile: Migrating subEndpoint [%{ptr}] from NAN to Infra"
+ "[%{ptr}] RA Reconcile: Reactivate subEndpoint [%{ptr}] error: %m"
+ "[%{ptr}] RA Reconcile: all subEndpoints already using %@"
+ "[%{ptr}] Receiver-side CALM loudness %s supported across all substreams."
+ "[%{ptr}] Removing orphaned pairing group peer [%{ptr}] with identifier %@\n"
+ "[%{ptr}] Removing session client for %@ endpoint [%{ptr}] due to failure in upgrade session path.\n"
+ "[%{ptr}] Removing session for %@ due to failure in new session path.\n"
+ "[%{ptr}] Send Command callback %@ for [%{ptr}] forward? %s"
+ "[%{ptr}] Set up %@ stream (subType=%@)"
+ "[%{ptr}] Set up %@ stream and useRealtimeAPAT=%s (localDeviceType=%d receiverSupportsRealtimeAPAT=%s isScreenMirroringUsage=%s engineType=%@"
+ "[%{ptr}] Set up %@/%@ stream [%{ptr}]\n"
+ "[%{ptr}] Setting up streams ...\n"
+ "[%{ptr}] Setting up streams ...[done], err %#m\n"
+ "[%{ptr}] Snoop collection path pattern requested, responding with %@ (err: %#m)\n"
+ "[%{ptr}] Starting fail delay timer for seed %llu, subEndpoint [%{ptr}], with delay of %llu ms%?{end}, failure count %ld"
+ "[%{ptr}] Stopped monitoring power source\n"
+ "[%{ptr}] SubEndpointStream(%{ptr}) is dissociated, excluding it from aggregate capabilities"
+ "[%{ptr}] Using inactivity timeout? %s%?{end} (type: %s)\n"
+ "[%{ptr}] audio output latency: %@ms\n"
+ "[%{ptr}] carEndpoint_prepareFadeOutVideoPlayback videoPlayback not in session"
+ "[%{ptr}] carEndpoint_prepareFadeOutVideoPlayback videoPlayback not supported"
+ "[%{ptr}] carEndpoint_prepareFadeOutVideoPlayback: %@"
+ "[%{ptr}] input data stream local port = %d\n"
+ "[%{ptr}] input message type '%C'\n"
+ "[%{ptr}] sending %@: %@ to HU"
+ "[%{ptr}] substream( %{ptr} support=%d )  SupportsReceiverSideCALMLoudness=%d"
+ "[%{ptr}] suspendDissociateAndReleaseStreams: audioStream=[%{ptr}], senderSession=[%{ptr}], teardown=[%{ptr}]\n"
+ "[%{ptr}] unrecognized button %@"
+ "[%{ptr}][%@] Creating HAL device for Bidirectional audio\n"
+ "action"
+ "aggregateClusterType"
+ "alloc failed"
+ "audioStream_createTransportAudioInputStream"
+ "audioStream_handleIncomingInputDataMessage"
+ "audioStream_processOneInputDataMessage"
+ "battery"
+ "bdaDescription_CopyFeatures"
+ "bdaDescription_CopyProperty"
+ "bdaDescription_SetProperty"
+ "bdaDescription_copyAudioFormats"
+ "bdaDescription_copyDeviceID"
+ "bdaDescription_copyMACAddress"
+ "bdaDescription_copyName"
+ "bdaDescription_copySourceVersion"
+ "bdaDescription_hasFeatureInternal"
+ "bdaEndpoint_Activate"
+ "bdaEndpoint_CopyProperty"
+ "bdaEndpoint_Deactivate"
+ "bdaEndpoint_SetDelegate"
+ "bdaEndpoint_SetDelegateRouting"
+ "bdaEndpoint_SetProperty"
+ "bdaEndpoint_activateInternal"
+ "bdaEndpoint_addEndpointStreamNotificationListeners"
+ "bdaEndpoint_addSenderSessionNotificationListeners"
+ "bdaEndpoint_copyPropertyInternal"
+ "bdaEndpoint_copyShowInfoDictionary"
+ "bdaEndpoint_copyShowInfoForStreamsSetEntry"
+ "bdaEndpoint_copyStreams"
+ "bdaEndpoint_copyTeardownOptions"
+ "bdaEndpoint_createAudioHALDevice"
+ "bdaEndpoint_createAudioOptions"
+ "bdaEndpoint_createAudioStreamOptions"
+ "bdaEndpoint_createSenderSession"
+ "bdaEndpoint_deactivateInternal"
+ "bdaEndpoint_initStateFromEndpointDescription"
+ "bdaEndpoint_reportActivationMetrics"
+ "bdaEndpoint_setPropertyInternal"
+ "bdaEndpoint_setupAudioStream"
+ "bdaEndpoint_setupEventRecorder"
+ "bdaEndpoint_setupStreams"
+ "bdaEndpoint_updateStatus"
+ "bdaManager_CopyProperty"
+ "bdaManager_create"
+ "bdaManager_createEndpoint"
+ "bdaManager_createTransportDeviceFromInfo"
+ "bdaManager_destroyEndpoint"
+ "because peer was primed or better"
+ "bidirectionalAudioStream"
+ "bufferedAudioEngine_isHoseClusterBuddy"
+ "c2cf40f3e8894bef"
+ "can't find valid video track"
+ "carEndpoint_activateInternal_block_invoke_4"
+ "carEndpoint_handleVideoPlayerBackButtonEvent"
+ "carEndpoint_prepareFadeOutVideoPlaybackCommand"
+ "carEndpoint_sendVideoPlaybackParams"
+ "carManager_reportBonjourEventToCarKit"
+ "com.apple.airplay.bidirectionalAudioEndpointManager.notification"
+ "com.apple.airplay.demo"
+ "com.apple.airplay.pairing-migration"
+ "com.apple.private.restrict-post.AirPlay.DACP.mutetoggle"
+ "com.apple.private.restrict-post.AirPlay.DACP.volumedown"
+ "com.apple.private.restrict-post.AirPlay.DACP.volumeup"
+ "due to timeout"
+ "endpointAggregate_createAndStartMetadataSource"
+ "endpointCluster_copyActivatedSubEndpointsByTransportType"
+ "endpointCluster_copyActivationOptionsForcingTransportType"
+ "endpointCluster_reconcileResponsiveAudioTransports"
+ "endpointCluster_reconcileResponsiveAudioTransports_block_invoke"
+ "endpoint_forwardUpdateInfo"
+ "err"
+ "fadeOut"
+ "forceFirstRemoteMediaTime"
+ "forwardToVideoPlayback"
+ "group info member count: %lu\n"
+ "group-indexed peers: %lu\n"
+ "isBidirectionalAudio"
+ "isBidirectionalAudioSession"
+ "kCMBaseObjectError_AllocationFailed"
+ "kCMBaseObjectError_Invalidated"
+ "kCMBaseObjectError_ParamErr"
+ "kCMBaseObjectError_ValueNotAvailable"
+ "kFigEndpointError_AllocationFailed"
+ "kFigEndpointPlaybackSessionError_AllocationFailed"
+ "kFigEndpointPlaybackSessionError_InvalidParameter"
+ "kFigEndpointStreamAudioEngineError_AllocationFailed"
+ "manager_create_block_invoke_6"
+ "maxWaitPhaseTwoClusterBuddyMs"
+ "messageID is missing in response event"
+ "nanWakeDiscoveryTimeoutMs"
+ "no platform-specific policy"
+ "nowPlayingAppDurationHist"
+ "nowPlayingAppSwitchCount"
+ "origin"
+ "senderClusterType"
+ "senderOSVersion"
+ "sessionfactory_RemoveAirPlaySession"
+ "setVideoPlaybackParameters"
+ "streamConnectionKeyQoS"
+ "type is missing in response event"
+ "ungrouped peers to migrate: %lu\n"
+ "ungroupedPeersMigrationDone"
+ "v32@?0@\"NSString\"8@\"NSArray\"16^B24"
+ "videoPlaybackFadeOut"
+ "void APMetadataSourceBeginRecordingNowPlayingAppDurations(APMetadataSourceRef, uint64_t)_block_invoke"
+ "void audioStream_handleIncomingInputDataMessage(APTransportStreamRef, OSType, CMBlockBufferRef, void *)"
+ "void bdaDescription_Finalize(CMBaseObjectRef)"
+ "void bdaDescription_setPropertyInternal(APEndpointDescriptionRef, CFStringRef, CFTypeRef)"
+ "void bdaEndpoint_Finalize(CMBaseObjectRef)"
+ "void bdaEndpoint_activateInternal(void *)"
+ "void bdaEndpoint_clearEndpointState(FigEndpointRef)"
+ "void bdaEndpoint_createAudioHALDevice(FigEndpointRef, CFStringRef)"
+ "void bdaEndpoint_createAudioHALDevices(void *)"
+ "void bdaEndpoint_deactivateInternal(void *)"
+ "void bdaEndpoint_dissociateInternal(void *)"
+ "void bdaEndpoint_dissociateStreamsAndStopSenderSession(void *)"
+ "void bdaEndpoint_handleSenderSessionFailed(CMNotificationCenterRef, const void *, CFStringRef, const void *, CFTypeRef)"
+ "void bdaEndpoint_handleStreamFailed(CMNotificationCenterRef, const void *, CFStringRef, const void *, CFTypeRef)"
+ "void bdaEndpoint_updateStatus(FigEndpointRef, OSStatus, BDAEndpointSessionState)"
+ "void bdaManager_Finalize(CMBaseObjectRef)"
+ "void bdaManager_notifyAvailableEndpointsChanged(FigEndpointManagerRef)"
+ "void bufferedAudioEngine_updateHosesPrimed(FigEndpointStreamAudioEngineRef, uint64_t, uint64_t, Boolean, APAudioEngineBufferedPrimingStats *)"
+ "void carManager_collectAnalyticsIfNeeded(FigEndpointManagerRef, FigEndpointRef, FigEndpointRef, int32_t, APCarPlayFailureInfoReason, CarManagerSessionResetMitigations)"
+ "void carManager_reportBonjourEventToCarKit(FigEndpointManagerRef, Boolean, APCarPlayFailureInfoReason)"
+ "void coreUtilsPairing_updatePairingGroupInfoIfNeeded(APPairingClientRef, CFDictionaryRef, CUPairedPeer *)_block_invoke_2"
+ "void endpointAggregate_handleAudioStreamResumed(CMNotificationCenterRef, const void *, CFStringRef, const void *, CFTypeRef)"
+ "void endpointCluster_CallActivationCompletionCallback(FigEndpointRef, uint64_t, FigEndpointFeatures, OSStatus, FigEndpointActivationCompletionCallback, void *)"
+ "void endpointCluster_reconcileResponsiveAudioTransports(FigEndpointRef, CFDictionaryRef *)"
+ "void endpointCluster_reconcileResponsiveAudioTransports(FigEndpointRef, CFDictionaryRef *)_block_invoke"
+ "void endpointCluster_startFailDelayTimerIfNeeded(FigEndpointRef, FigEndpointRef)"
+ "void endpoint_handleAudioStreamResumed(CMNotificationCenterRef, const void *, CFStringRef, const void *, CFTypeRef)"
+ "void endpoint_handlePowerSourceChanged(FigEndpointRef)"
+ "void endpoint_performRemoteTeardown(void *)_block_invoke"
+ "void endpoint_startPowerSourceMonitorIfNeeded(FigEndpointRef)"
+ "void endpoint_stopPowerSourceMonitor(FigEndpointRef)"
+ "void endpoint_updateInactivityTimer(FigEndpointRef, Boolean)"
+ "void metadataSource_closeNowPlayingAppEntry(APMetadataSourceRef, uint64_t)"
+ "wall"
- "%s signalled err=%d at <>:%d"
- "980.77.1.2"
- "APCarPlay_transportType"
- "BAE [%{ptr}] %s[0x%04X] (startup) Stereo Pair Hoses [%{ptr}] (%@) Primed -> Ready due to timeout\n"
- "BAE [%{ptr}] %s[0x%04X] (startup) Stereo Pair hose (peer) [%{ptr}] (%@) Primed -> Ready because peer was primed or better\n"
- "BAE [%{ptr}] %s[0x%04X] (startup) Stereo Pair hose [%{ptr}] (%@) Primed -> Ready because peer was primed or better\n"
- "EB60D13B-DFB8-4C16-AE98-D24F06B33E29"
- "OSStatus APMetadataSourceCreateWithNowPlayingAppPID(CFAllocatorRef, pid_t, APMetadataSourceRef *)"
- "OSStatus audioStream_createTransportAudioDataStream(APSenderSessionRef, APSNetworkClockRef, APTransportStreamSendBackingProviderRef, CFStringRef, APTransportStreamRef *)"
- "OSStatus audioStream_setupAudioStream(FigEndpointStreamRef, int, CFDictionaryRef, APSAudioFormatDescriptionRef, Boolean, CFDataRef, uint64_t, uint64_t *, int *, int *, CFDictionaryRef *, int *, uint32_t *, APSCryptorRef *)"
- "OSStatus bufferedAudioEngine_createLatencyManagerEndpointOptions(FigEndpointStreamAudioEngineRef, APSAudioProtocolDriverHoseControlRef, CFDictionaryRef *)"
- "OSStatus carEndpoint_setupSenderSession(FigEndpointRef, APEndpointDescriptionRef)"
- "OSStatus coreUtilsPairing_createAirPlayPairingSession(APPairingClientRef, PairingSessionType, Boolean, Boolean, PairingSessionRef *)"
- "OSStatus coreUtilsPairing_performSetupInternal(APPairingClientRef, const CFStringRef, APPairingType, Boolean, Boolean, CFStringRef, CFStringRef *, CFDataRef *, CFDataRef *, CFTypeRef *, CFDictionaryRef *)"
- "OSStatus manager_create(CFDictionaryRef, FigEndpointManagerRef *)_block_invoke_2"
- "OSStatus manager_create(CFDictionaryRef, FigEndpointManagerRef *)_block_invoke_4"
- "Scheduling kFigEndpointManagerNotification_AvailableEndpointsChanged in %lld ns\n"
- "Terminus_MeshRegistration"
- "WiFiLinkUnusable"
- "[%{ptr}] %@ is%s recommended?{end} with err=%#m"
- "[%{ptr}] Activate SubEndpoint [%{ptr}] on reconcile transports failed %m"
- "[%{ptr}] Activation callback with inner [%{ptr}] context %@ forward? %s"
- "[%{ptr}] Authorization request completion callback for inner %s [%{ptr}] result %#m"
- "[%{ptr}] Bonjour events monitoring: sending Bonjour failure info to CarKit: %@"
- "[%{ptr}] Checking if need to report failure for disconnect reason: %@"
- "[%{ptr}] Completion callback with inner [%{ptr}] context %@ forward? %s"
- "[%{ptr}] Dissociating"
- "[%{ptr}] Ensure Authorized with inner [%{ptr}] context %@"
- "[%{ptr}] Immediately triggering lost cluster buddy reconnect logic for [%{ptr}] during startup\n"
- "[%{ptr}] RA stereo pair transport mismatch detected, [%{ptr}] on %@, [%{ptr}] on %@, forcing [%{ptr}] to Infra"
- "[%{ptr}] RA stereo pair, no transport mismatch [%{ptr}] on %@, [%{ptr}] on %@"
- "[%{ptr}] Send Command callback with inner [%{ptr}] context %@ forward? %s"
- "[%{ptr}] Set up %@ stream and useRealtimeAPAT=%s (localDeviceType=%d receiverSupportsRealtimeAPAT=%s isScreenMirroringUsage=%s"
- "[%{ptr}] Starting fail delay timer for seed %llu with delay of %llu seconds.\n"
- "[%{ptr}] Using inactivity timeout? %d\n"
- "bonjour"
- "bufferedAudioEngine_isHoseInStereoPair"
- "carEndpoint_activateInternal_block_invoke_3"
- "carManager_reportBonjourFailureToCarKit"
- "com.apple.AirTunes.DACP.mutetoggle"
- "com.apple.AirTunes.DACP.volumedown"
- "com.apple.AirTunes.DACP.volumeup"
- "connectionReset"
- "discovery"
- "endpointCluster_reconcileSubEndpointTransportsIfNeeded"
- "manager_create_block_invoke_5"
- "noBonjourRecord"
- "noConnectCmd"
- "running"
- "void bufferedAudioEngine_updateHosesPrimed(FigEndpointStreamAudioEngineRef, uint64_t, Boolean, APAudioEngineBufferedPrimingStats *)"
- "void carManager_collectAnalyticsIfNeeded(FigEndpointManagerRef, FigEndpointRef, FigEndpointRef, int32_t, CFStringRef, CarManagerSessionResetMitigations)"
- "void carManager_reportBonjourFailureToCarKit(FigEndpointManagerRef, CFStringRef, CFStringRef)"
- "void endpointCluster_reconcileSubEndpointTransportsIfNeeded(FigEndpointRef, FigEndpointRef)"
- "void endpointCluster_startFailDelayTimerIfNeeded(FigEndpointRef)"
- "void endpoint_prepareLocalTeardown(APEndpointDeactivationContext *)_block_invoke"
- "void endpoint_startInactivityTimer(FigEndpointRef)"
```
