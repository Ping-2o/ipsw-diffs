## MediaExperience

> `/System/Library/PrivateFrameworks/MediaExperience.framework/MediaExperience`

```diff

-385.10.1.0.0
-  __TEXT.__text: 0x25db5c
+390.9.1.1.2
+  __TEXT.__text: 0x267a88
   __TEXT.__delay_helper: 0x304
   __TEXT.__lazy_helpers: 0xfc
-  __TEXT.__objc_methlist: 0x8c18
-  __TEXT.__cstring: 0x39bc8
-  __TEXT.__const: 0x1d30
-  __TEXT.__gcc_except_tab: 0x5028
-  __TEXT.__oslogstring: 0x52afd
+  __TEXT.__objc_methlist: 0x8eb8
+  __TEXT.__cstring: 0x3a726
+  __TEXT.__const: 0x1d60
+  __TEXT.__gcc_except_tab: 0x51f0
+  __TEXT.__oslogstring: 0x54d19
   __TEXT.__dlopen_cstrs: 0x613
-  __TEXT.__unwind_info: 0x60e0
+  __TEXT.__unwind_info: 0x61e0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x73c0
-  __DATA_CONST.__objc_classlist: 0x330
+  __DATA_CONST.__const: 0x7470
+  __DATA_CONST.__objc_classlist: 0x348
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x68
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5688
+  __DATA_CONST.__objc_selrefs: 0x5810
   __DATA_CONST.__objc_protorefs: 0x10
-  __DATA_CONST.__objc_superrefs: 0x300
+  __DATA_CONST.__objc_superrefs: 0x318
   __DATA_CONST.__objc_arraydata: 0xf8
-  __DATA_CONST.__got: 0xd38
-  __AUTH_CONST.__const: 0x4a28
-  __AUTH_CONST.__cfstring: 0x1c4c0
-  __AUTH_CONST.__objc_const: 0xd630
+  __DATA_CONST.__got: 0xd58
+  __AUTH_CONST.__const: 0x4b08
+  __AUTH_CONST.__cfstring: 0x1ca60
+  __AUTH_CONST.__objc_const: 0xdae8
   __AUTH_CONST.__weak_auth_got: 0x18
   __AUTH_CONST.__lazy_load_got: 0x10
   __AUTH_CONST.__objc_arrayobj: 0x78

   __AUTH_CONST.__objc_dictobj: 0x118
   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x18b0
-  __AUTH.__data: 0x630
-  __DATA.__objc_ivar: 0xcf0
-  __DATA.__data: 0x1450
-  __DATA.__bss: 0x13c8
+  __AUTH.__objc_data: 0x19a0
+  __AUTH.__data: 0x650
+  __DATA.__objc_ivar: 0xd34
+  __DATA.__data: 0x1460
+  __DATA.__bss: 0x1438
   __DATA.__common: 0x5d0
   __DATA_DIRTY.__objc_data: 0x730
-  __DATA_DIRTY.__bss: 0xce8
+  __DATA_DIRTY.__bss: 0xd10
   __DATA_DIRTY.__common: 0x60
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox
   - /System/Library/Frameworks/CoreAudio.framework/CoreAudio

   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 10252
-  Symbols:   13721
-  CStrings:  10083
+  Functions: 10393
+  Symbols:   13883
+  CStrings:  10242
 
Symbols:
+ +[MXMusicVADPlaybackTracker sharedInstance]
+ +[MXSysdiagnoseVolumeLogging sharedInstance]
+ -[MXAirPlayPredictedRoutesRegistry bundleIDForPebbleInitiatedRouteUID:]
+ -[MXAirPlayPredictedRoutesRegistry discoveryTxtRecordForBundleID:]
+ -[MXAirPlayPredictedRoutesRegistry isVoiceBasedConversationApp:]
+ -[MXAirPlayPredictedRoutesRegistry setConversationalAppInfoForBundleID:discoveryTxtRecord:]
+ -[MXAirPlayPredictedRouting handleConnectedPortsDidChange]
+ -[MXAirPlayPredictedRouting isVoiceBasedConversationAppForRouteUID:]
+ -[MXAirPlayPredictedRouting prepareForConversationalAppEndpointActivation]
+ -[MXAirPlayPredictedRouting sessionIsPebbleInitiatedVoiceBasedConversationApp:]
+ -[MXAirPlayPredictedRouting setConversationalAppInfoForBundleID:discoveryTxtRecord:]
+ -[MXAirPlayPredictedRouting storeAndActivateBidirectionalAudioEndpoint:session:]
+ -[MXCoreSession bidirectionalAudioEndpoint]
+ -[MXCoreSession isAirPlayOdeonSetupSession]
+ -[MXCoreSession isConversationalAppWithConnectedRemoteAudioPorts]
+ -[MXCoreSession isConversationalApp]
+ -[MXCoreSession setBidirectionalAudioEndpoint:]
+ -[MXCoreSession setIsAirPlayOdeonSetupSession:]
+ -[MXCoreSession setIsConversationalApp:]
+ -[MXCoreSession setSkipRemoteDeviceControlIsAllowedDidChangeOnInterruption:]
+ -[MXCoreSession skipRemoteDeviceControlIsAllowedDidChangeOnInterruption]
+ -[MXCoreSession updateDetailedRouteDescriptionForInputIfNeeded:]
+ -[MXCoreSession updateDetailedRouteDescriptionForOutputIfNeeded:]
+ -[MXMusicVADPlaybackTracker bundleIDForSession:]
+ -[MXMusicVADPlaybackTracker cachePlaybackStateForMusicVADSession:]
+ -[MXMusicVADPlaybackTracker cachePlaybackStateForMusicVADSessionsOnRouteChange]
+ -[MXMusicVADPlaybackTracker dealloc]
+ -[MXMusicVADPlaybackTracker init]
+ -[MXMusicVADPlaybackTracker musicVADWasCreated]
+ -[MXMusicVADPlaybackTracker musicVADWasDestroyed]
+ -[MXMusicVADPlaybackTracker resetMusicVADLifetimeState]
+ -[MXMusicVADPlaybackTracker sendPlaybackSummaryWithAppSwitchOccurred:]
+ -[MXPendingVolumeOperationLog clientName]
+ -[MXPendingVolumeOperationLog dealloc]
+ -[MXPendingVolumeOperationLog framework]
+ -[MXPendingVolumeOperationLog initWithClientName:framework:reason:volumeButtonClientName:logSuppressed:]
+ -[MXPendingVolumeOperationLog logSuppressed]
+ -[MXPendingVolumeOperationLog reason]
+ -[MXPendingVolumeOperationLog volumeButtonClientName]
+ -[MXSessionManager(Utilities) doesAnyOtherConversationalAppSessionExist:]
+ -[MXSessionManager(Utilities) interruptActiveNonConversationalAppSessionsWithBundleID:reason:]
+ -[MXSessionManager(Utilities) interruptConversationalAppSession:bundleID:skipRemoteDeviceControlNotification:]
+ -[MXSessionManager(Utilities) isEndInterruptionLikelyToBeResumableForInterruptor:victim:]
+ -[MXSessionManager(Utilities) postRemoteDeviceControlIsAllowedDidChange:]
+ -[MXSysdiagnoseVolumeLogging clear]
+ -[MXSysdiagnoseVolumeLogging dealloc]
+ -[MXSysdiagnoseVolumeLogging pendingLog]
+ -[MXSysdiagnoseVolumeLogging setPendingLog:]
+ -[MXSysdiagnoseVolumeLogging setupVolumeOperationLogWithClientName:framework:reason:volumeButtonClientName:logSuppressed:]
+ -[MXSysdiagnoseVolumeLogging writeVolumeOperationLogForCategory:route:routeIdentifier:routeSubtype:volume:]
+ -[MXSystemController canQueryRecordingClients]
+ -[MXSystemController hasEntitlementToQueryRecordingClients]
+ -[MXSystemController setHasEntitlementToQueryRecordingClients:]
+ GCC_except_table120
+ GCC_except_table126
+ GCC_except_table128
+ GCC_except_table149
+ GCC_except_table151
+ GCC_except_table62
+ GCC_except_table64
+ GCC_except_table728
+ GCC_except_table84
+ _CFDataGetLength
+ _CFStringGetRangeOfComposedCharactersAtIndex
+ _FigRoutingManagerActivateBidirectionalAudioEndpoint
+ _FigRoutingManagerCreateBidirectionalAudioEndpoint
+ _FigRoutingManagerDeactivateAndDestroyBidirectionalAudioEndpoint
+ _FigRoutingManager_ClearPendingAddsForContext
+ _FigRoutingManager_ExecutePendingAddsForContext
+ _MX_FeatureFlags_IsConversationalAppsEnabled
+ _MX_FeatureFlags_IsConversationalAppsEnabled.isConversationalAppsEnabled
+ _MX_FeatureFlags_IsConversationalAppsEnabled.onceToken
+ _OBJC_CLASS_$_MXMusicVADPlaybackTracker
+ _OBJC_CLASS_$_MXPendingVolumeOperationLog
+ _OBJC_CLASS_$_MXSysdiagnoseVolumeLogging
+ _OBJC_CLASS_$_NSLocale
+ _OBJC_IVAR_$_MXAirPlayPredictedRoutesRegistry.mConversationalAppBundleIDs
+ _OBJC_IVAR_$_MXAirPlayPredictedRoutesRegistry.mDiscoveryTxtRecordsByBundleID
+ _OBJC_IVAR_$_MXAirPlayPredictedRouting.mExpectingConversationalPortsConnection
+ _OBJC_IVAR_$_MXCoreSession._bidirectionalAudioEndpoint
+ _OBJC_IVAR_$_MXCoreSession._isAirPlayOdeonSetupSession
+ _OBJC_IVAR_$_MXCoreSession._isConversationalApp
+ _OBJC_IVAR_$_MXCoreSession._skipRemoteDeviceControlIsAllowedDidChangeOnInterruption
+ _OBJC_IVAR_$_MXMusicVADPlaybackTracker.mDidAppSwitchOccur
+ _OBJC_IVAR_$_MXMusicVADPlaybackTracker.mFirstAppThatPlayedToMusicVAD
+ _OBJC_IVAR_$_MXMusicVADPlaybackTracker.mIsMusicVADPresent
+ _OBJC_IVAR_$_MXPendingVolumeOperationLog.mClientName
+ _OBJC_IVAR_$_MXPendingVolumeOperationLog.mFramework
+ _OBJC_IVAR_$_MXPendingVolumeOperationLog.mLogSuppressed
+ _OBJC_IVAR_$_MXPendingVolumeOperationLog.mReason
+ _OBJC_IVAR_$_MXPendingVolumeOperationLog.mVolumeButtonClientName
+ _OBJC_IVAR_$_MXSysdiagnoseVolumeLogging.mPendingLog
+ _OBJC_IVAR_$_MXSystemController._hasEntitlementToQueryRecordingClients
+ _OBJC_METACLASS_$_MXMusicVADPlaybackTracker
+ _OBJC_METACLASS_$_MXPendingVolumeOperationLog
+ _OBJC_METACLASS_$_MXSysdiagnoseVolumeLogging
+ _OUTLINED_FUNCTION_167
+ _OUTLINED_FUNCTION_168
+ _OUTLINED_FUNCTION_169
+ _OUTLINED_FUNCTION_170
+ _PVMIsGlobalVolumeCategory
+ _TEMP_kFigEndpointFeature_BidirectionalAudio
+ _TEMP_kFigEndpointManagerType_BidirectionalAudio
+ _TEMP_kFigEndpointType_BidirectionalAudio
+ __OBJC_$_CLASS_METHODS_MXMusicVADPlaybackTracker
+ __OBJC_$_CLASS_METHODS_MXSysdiagnoseVolumeLogging
+ __OBJC_$_INSTANCE_METHODS_MXMusicVADPlaybackTracker
+ __OBJC_$_INSTANCE_METHODS_MXPendingVolumeOperationLog
+ __OBJC_$_INSTANCE_METHODS_MXSysdiagnoseVolumeLogging
+ __OBJC_$_INSTANCE_VARIABLES_MXMusicVADPlaybackTracker
+ __OBJC_$_INSTANCE_VARIABLES_MXPendingVolumeOperationLog
+ __OBJC_$_INSTANCE_VARIABLES_MXSysdiagnoseVolumeLogging
+ __OBJC_$_PROP_LIST_MXPendingVolumeOperationLog
+ __OBJC_$_PROP_LIST_MXSysdiagnoseVolumeLogging
+ __OBJC_CLASS_RO_$_MXMusicVADPlaybackTracker
+ __OBJC_CLASS_RO_$_MXPendingVolumeOperationLog
+ __OBJC_CLASS_RO_$_MXSysdiagnoseVolumeLogging
+ __OBJC_METACLASS_RO_$_MXMusicVADPlaybackTracker
+ __OBJC_METACLASS_RO_$_MXPendingVolumeOperationLog
+ __OBJC_METACLASS_RO_$_MXSysdiagnoseVolumeLogging
+ ___107-[MXSysdiagnoseVolumeLogging writeVolumeOperationLogForCategory:route:routeIdentifier:routeSubtype:volume:]_block_invoke
+ ___43+[MXMusicVADPlaybackTracker sharedInstance]_block_invoke
+ ___44+[MXSysdiagnoseVolumeLogging sharedInstance]_block_invoke
+ ___44+[MXSysdiagnoseVolumeLogging sharedInstance]_block_invoke_2
+ ___44+[MXSysdiagnoseVolumeLogging sharedInstance]_block_invoke_3
+ ___62-[MXAirPlayPredictedRoutesRegistry setRoutes:origin:bundleID:]_block_invoke
+ ___72-[MXAirPlayPredictedRouting waitUntilNonPresetPredictedRoutesAreRouted:]_block_invoke
+ ___84-[MXAirPlayPredictedRouting setConversationalAppInfoForBundleID:discoveryTxtRecord:]_block_invoke
+ ___MX_FeatureFlags_IsConversationalAppsEnabled_block_invoke
+ ___block_descriptor_202_e5_v8?0l
+ ___block_descriptor_57_e8_32r40r_e5_v8?0lr32l8r40l8
+ ___block_descriptor_68_e8_32o40o48o56o_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_93_e8_32r40r_e5_v8?0lr32l8r40l8
+ ___cmsmCopySystemSoundVolumeBehaviorForCurrentVAD_block_invoke
+ ___getBDAGetEndpointManagerSymbolLoc_block_invoke
+ ___mxsvlFormatTimestamp_block_invoke
+ ___routingManager_getPendingAddsStorage_block_invoke
+ _cmsDeactivateAndDestroyBidirectionalAudioEndpointIfNeeded
+ _cmsmGetAudioHardwareControlFlagsForSystemSound
+ _cmsmSetVolumeForSystemSound
+ _cmsmUpdateAudioHardwareControlFlagsOnActiveSessions
+ _cmsmUpdateSystemSoundVolume
+ _gMXSystemControllerRecordingClientsProperties
+ _gVolumeOperationQueue
+ _gVolumeOperationSampleStartTimes
+ _gVolumeOperations
+ _getBDAGetEndpointManagerSymbolLoc.ptr
+ _kCMSession_AudioBehaviorKey_SystemSound_OutputVAD
+ _kFigRoutingContextXPCMsgParam_PredictedRouteDescriptorsOptions_DiscoveryTxtRecord
+ _kFigRoutingContextXPCMsgParam_PredictedRouteDescriptorsOptions_IsVoiceBasedConversationApp
+ _kMXMusicVADPlaybackLog_AppSwitchOccurredDuringAirPlay
+ _kMXMusicVADPlaybackLog_SessionPlaybackSummary
+ _kMXSessionInterruptionInfoKey_EndInterruptionLikelyToBeResumable
+ _kMXSessionProperty_IsAirPlayOdeonSetupSession
+ _kMXSession_InSystemSoundDetailsKey_VolumeRequeryOnly
+ _kVirtualAudioPlugInRouteConfigurationConversationalSessionKey_CFString
+ _mxsvlCopyRouteEntry
+ _mxsvlFormatTimestamp.onceToken
+ _mxsvlFormatTimestamp.sTimestampFormatter
+ _mxsvlGetOperationIdentity
+ _mxsvlSanitizeOperationField
+ _mxsvlShouldRetainRouteForever
+ _mxsvlWriteOperationsPreference
+ _mxvcSetupVolumeOperationLogForSysdiagnose
+ _objc_sync_enter
+ _objc_sync_exit
+ _postRemoteDeviceControlIsAllowedDidChange:.sLastNotifiedRemoteDeviceControlDisallowedReason
+ _routingManager_endpointIsBidirectionalAudio
+ _routingManager_queuePendingAddForContext
+ _sPendingAddsForContext
+ _sPendingAddsOnceToken
+ _vaemGetConversationalSessionInputPortID
+ _vaemGetConversationalSessionOutputPortID
+ _vaemSetConversationalSessionInputPortID
+ _vaemSetConversationalSessionOutputPortID
- -[MXCoreSession copyDetailedRouteDescriptionForContinuityScreenOutput:]
- GCC_except_table108
- GCC_except_table117
- GCC_except_table119
- GCC_except_table122
- GCC_except_table145
- GCC_except_table146
- GCC_except_table725
- GCC_except_table96
- ___block_descriptor_194_e5_v8?0l
- ___block_descriptor_85_e8_32r40r_e5_v8?0lr32l8r40l8
- _pvmIsGlobalVolumeCategory
- _setAttributeForKeyInternal:andValue:.onceToken
CStrings:
+ " (newest)"
+ " (oldest)"
+ "%@(%@)"
+ "%@~%.3f~%@~%@~%@"
+ "%@~%@"
+ "%@~%@~%@~%@"
+ "-CMSUtilities- %s: '%{public}@' will interrupt '%{public}@' because one of them is a conversational app and the other is routed to the default VAD"
+ "-CMSUtilities- %s: Client '%{public}@' is in the background and isn't allowed to start recording clientPID=%{public}@ hasEntitlementToStartRecordingInTheBackground=%{BOOL}u clientPriority=%{public}@} doesInterAppAudio=%{BOOL}u sessionIsResumingRecordingAfterInterruption=%{BOOL}u sessionIsWithinGracePeriodAfterStoppedInBackground=%{BOOL}u sessionAllowedToStartRecordingTemporarily=%{BOOL}u sessionIsConversationalApp=%{BOOL}u"
+ "-CMSessionMgr- %s: '%{public}@' will stop others because a conversational app is involved: isConversationalApp=%{BOOL}u"
+ "-CMSessionMgr- %s: Active conversational app '%{public}@' changed its category to '%{public}@', which is not PlayAndRecord; interrupting it"
+ "-CMSessionMgr- %s: Allow session '%{public}@' activation because it has PebbleInteraction predicted routes and is a conversational app"
+ "-CMSessionMgr- %s: Allow session '%{public}@' activation because it has PebbleInteraction predicted routes and is eligible to become the NowPlayingApp"
+ "-CMSessionMgr- %s: Conversational app '%{public}@' deactivated; deactivating and destroying bidirectional endpoint"
+ "-CMSessionMgr- %s: Disallow session '%{public}@' activation because it has PebbleInteraction predicted routes and it is NOT eligible to become the NowPlayingApp and is not a conversational app"
+ "-CMSessionMgr- %s: Skipping begin interruption for %{public}@ because it is the AirPlay Odeon setup session and a Measurement mode session is active"
+ "-CMVAEndptMgr- %s: Caching conversational session input port %u"
+ "-CMVAEndptMgr- %s: Caching conversational session output port %u"
+ "-CMVAEndptMgr- %s: Conversational session input port %u disconnected; clearing cached port"
+ "-CMVAEndptMgr- %s: Conversational session output port %u disconnected; clearing cached port"
+ "-CMVAEndptMgr- %s: Forwarding routeConfiguration to VA because of: conversationalSessionKey"
+ "-CMVAEndptMgr- %s: Overwriting cached conversational session input port '%u' with '%u'"
+ "-CMVAEndptMgr- %s: Overwriting cached conversational session output port '%u' with '%u'"
+ "-CMVAEndptMgr- %s: conversationalSessionKey = '%{public}s'\n"
+ "-CMVAEndptUtl- %s: Not auto routing remote input or output portType"
+ "-FigRoutingManager- %s: Adding endpoint to the aggregate: routeUID=%{public}@, name=%{public}@, endpoint=[%p], routingContextUUID=%{public}@"
+ "-FigRoutingManager- %s: Aggregate not activated, queueing add for activation completion callback"
+ "-FigRoutingManager- %s: MediaExperience created BidirectionalAudioEndpointManager (%p)"
+ "-FigRoutingManager- %s: Not adding DISSOCIATED endpoint to aggregate: routeUID=%{public}@, name=%{public}@, endpoint=[%p], routingContextUUID=%{public}@"
+ "-FigRoutingManager_iOS- %s: Local AirPlay endpoint name=%{public}@ is dissociated, not adding it to the system music aggregate"
+ "-FigRoutingManager_iOS- %s: Local AirPlay endpoint: name=%{public}@, uid=%{public}@, isDissociated=%{BOOL}u"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Activated BidirectionalAudio endpoint"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: BidirectionalAudio endpoint failed - delegate error: %d"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Clearing %lu pending adds for context %{public}@ due to aggregate activation failure"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Completion callback received for Bidirectional Audio endpoint"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Created BidirectionalAudio endpoint for bundleID='%{public}@'"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Creating BidirectionalAudio endpoint for bundleID='%{public}@', discoveryTxtRecord %{public}s"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Deactivating BidirectionalAudio endpoint"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Destroyed BidirectionalAudio endpoint that was never activated"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Discarding pending add for endpoint name='%{public}@', id='%{public}@', ptr=[%p] - aggregate activation failed"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Executing %lu pending adds for context %{public}@"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Executing pending add for endpoint name='%{public}@', id='%{public}@', ptr=[%p]"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Failed to deactivate BidirectionalAudio endpoint with err=%d"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Failed to deserialize discoveryTxtRecord for bundleID='%{public}@', error=%{public}@"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: FigEndpointManagerCreateEndpoint failed for bundleID='%{public}@' with err=%d"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: FigEndpointManagerDestroyEndpoint failed for BidirectionalAudio endpoint that was never activated, err=%d"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: FigEndpointManagerDestroyEndpoint failed for BidirectionalAudio endpoint with err=%d"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: FigRoutingManager_iOSActivateEndpoint failed for BidirectionalAudio endpoint, err=%d"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: No BidirectionalAudio FigEndpointManager registered, cannot create endpoint for bundleID='%{public}@'"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: No BidirectionalAudio FigEndpointManager registered, cannot destroy endpoint that was never activated"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: No BidirectionalAudio endpoint to deactivate"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: No discoveryTxtRecord for bundleID='%{public}@', skipping BidirectionalAudio endpoint creation"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Queued pending add for endpoint name='%{public}@', id='%{public}@', ptr=[%p] on context %{public}@, %lu pending"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: discoveryTxtRecord for bundleID='%{public}@' is %ld bytes, exceeds max %d, rejecting"
+ "-MXAirPlayPredictedRoutesRegistry- %s: Marking BundleID='%{public}@' as a voice-based conversation app, discoveryTxtRecord %{public}@ nil"
+ "-MXAirPlayPredictedRoutesRegistry- %s: bundleIDForPebbleInitiatedRouteUID: routeUID cannot be nil!"
+ "-MXAirPlayPredictedRoutesRegistry- %s: discoveryTxtRecordForBundleID: BundleID cannot be nil!"
+ "-MXAirPlayPredictedRoutesRegistry- %s: isVoiceBasedConversationApp: BundleID cannot be nil!"
+ "-MXAirPlayPredictedRoutesRegistry- %s: setConversationalAppInfoForBundleID: BundleID cannot be nil!"
+ "-MXAirPlayPredictedRouting- %s: Conversational app '%{public}@' has no non-preset predicted routes; not routing via BidirectionalAudio endpoint"
+ "-MXAirPlayPredictedRouting- %s: Deactivating the endpoints on SystemMusic and interrupting its sessions because conversational app '%{public}@' is about to go active"
+ "-MXAirPlayPredictedRouting- %s: Failed to create a BidirectionalAudio endpoint for conversational app '%{public}@'"
+ "-MXAirPlayPredictedRouting- %s: Ignoring connected-ports change: no conversational-app endpoint activation is in progress"
+ "-MXAirPlayPredictedRouting- %s: Not deactivating the endpoints on SystemMusic because they are not the routes of conversational app '%{public}@'; app routeUIDs=%{private}@"
+ "-MXAirPlayPredictedRouting- %s: Session '%{public}@' is already active"
+ "-MXAirPlayPredictedRouting- %s: Session '%{public}@' still holds a BidirectionalAudio endpoint; tearing it down first"
+ "-MXAirPlayPredictedRouting- %s: Skipping routing to predicted routes because session '%{public}@' isn't a Pebble-initiated conversational app and isn't on SystemMusic routing context"
+ "-MXAirPlayPredictedRouting- %s: Waiting for AirPlay remote input and output ports to connect for conversational app '%{public}@'"
+ "-MXMusicVADPlaybackTracker- %s: MusicVAD was created, starting to track apps playing to it"
+ "-MXMusicVADPlaybackTracker- %s: MusicVAD was destroyed without a tracked lifetime, skipping playback summary"
+ "-MXMusicVADPlaybackTracker- %s: Sending playback summary: %{public}@"
+ "-MXMusicVADPlaybackTracker- %s: Session '%{public}@' playing to MusicVAD on behalf of %{public}@ after %{public}@; multiple apps played during this AirPlay session"
+ "-MXMusicVADPlaybackTracker- %s: Session '%{public}@' playing to MusicVAD on behalf of %{public}@, the first app to play during this AirPlay session"
+ "-MXSessionManagerUtilities- %s: Conversational-app session '%{public}@' exists"
+ "-MXSessionManagerUtilities- %s: INTERRUPTING conversational app session '%{public}@' because %{public}@"
+ "-MXSessionManagerUtilities- %s: INTERRUPTING non-conversational app session '%{public}@' because %{public}@"
+ "-MXSysdiagnoseVolumeLogging- %s: \t \t \t -> %{public}@%{public}@"
+ "-MXSysdiagnoseVolumeLogging- %s: \t \t Category = %{public}@ (%ld operations)"
+ "-MXSysdiagnoseVolumeLogging- %s: \t Route [%ld] = %{public}@"
+ "-MXSysdiagnoseVolumeLogging- %s: \t Route [%ld] = %{public}@ (untouched for over %ld days, newest operation only)"
+ "-MXSysdiagnoseVolumeLogging- %s: === Volume Operations Cache Dump ==="
+ "-MXSysdiagnoseVolumeLogging- %s: No volume operations cached"
+ "-MXSysdiagnoseVolumeLogging- %s: Total routes cached: %ld"
+ "-MXSystemController- %s: Client %{public}@/%d does not have entitlement to subscribe to %{public}@"
+ "-MXSystemSounds-"
+ "-MXSystemSounds- %s: Recomputed volume for SSID = %d is silent on output VAD: %{public}@"
+ "-MXSystemSounds- %s: SSID = %d with systemSoundCategory = %{public}@ re-queried: OutVolume = %f for output VAD: %{public}@"
+ "-MXSystemSounds- %s: Volume re-query for SSID = %d by PID = %d; recalculating volume for the current output VAD only, not starting a new sound"
+ "-MXSystemSounds- %s: pOutBehavior is NULL"
+ "-MXVolumeClient_Common- %s: Conversational session duplex speech output and input ports are present, not posting volume notification to AVVolumeClients"
+ "-MX_FeatureFlags- %s: PebblePlay/ConversationalApps feature is %{public}s"
+ "-[MXAirPlayPredictedRoutesRegistry bundleIDForPebbleInitiatedRouteUID:]"
+ "-[MXAirPlayPredictedRoutesRegistry discoveryTxtRecordForBundleID:]"
+ "-[MXAirPlayPredictedRoutesRegistry isVoiceBasedConversationApp:]"
+ "-[MXAirPlayPredictedRoutesRegistry setConversationalAppInfoForBundleID:discoveryTxtRecord:]"
+ "-[MXAirPlayPredictedRouting handleConnectedPortsDidChange]"
+ "-[MXAirPlayPredictedRouting setConversationalAppInfoForBundleID:discoveryTxtRecord:]"
+ "-[MXAirPlayPredictedRouting storeAndActivateBidirectionalAudioEndpoint:session:]"
+ "-[MXMusicVADPlaybackTracker cachePlaybackStateForMusicVADSession:]"
+ "-[MXMusicVADPlaybackTracker musicVADWasCreated]"
+ "-[MXMusicVADPlaybackTracker musicVADWasDestroyed]"
+ "-[MXMusicVADPlaybackTracker sendPlaybackSummaryWithAppSwitchOccurred:]"
+ "-[MXSessionManager(Utilities) doesAnyOtherConversationalAppSessionExist:]"
+ "-[MXSessionManager(Utilities) interruptActiveNonConversationalAppSessionsWithBundleID:reason:]"
+ "-[MXSessionManager(Utilities) interruptConversationalAppSession:bundleID:skipRemoteDeviceControlNotification:]"
+ "-stark mode- %s: Dropping Shell fade reason: not valid UTF-8"
+ "20:37:55"
+ "AVSystemController"
+ "AirPlay remote wireless input and output ports are connected"
+ "AirPlayBidirectionalAudio"
+ "AppSwitchOccurredDuringAirPlay"
+ "BDAGetEndpointManager"
+ "BidirectionalAudio"
+ "BidirectionalAudio endpoint failed"
+ "CMSessionManager_Utilities"
+ "CarPlayScreenFadeReason"
+ "Categories"
+ "ConversationalApps"
+ "DiscoveryTxtRecord"
+ "EndInterruptionLikelyToBeResumable"
+ "EndpointType_BidirectionalAudio"
+ "FigRoutingManagerActivateBidirectionalAudioEndpoint"
+ "FigRoutingManagerCreateBidirectionalAudioEndpoint"
+ "FigRoutingManagerDeactivateAndDestroyBidirectionalAudioEndpoint"
+ "FigRoutingManager_ClearPendingAddsForContext"
+ "FigRoutingManager_ExecutePendingAddsForContext"
+ "IsAirPlayOdeonSetupSession"
+ "IsVoiceBasedConversationApp"
+ "LastUsed"
+ "MXAirPlayPredictedRoutesRegistry.m"
+ "MXVolume"
+ "MXVolumeOperations"
+ "MX_FeatureFlags_IsConversationalAppsEnabled_block_invoke"
+ "Nov 17 2026"
+ "OutputVAD"
+ "PebblePlay"
+ "Predicted routes were removed"
+ "SharePlayCallFollowsMedia"
+ "SharePlayMediaFollowsCall"
+ "VADVolumeChange"
+ "VolumeRequeryOnly"
+ "aggregate"
+ "callback"
+ "clientOptions"
+ "cmsDeactivateAndDestroyBidirectionalAudioEndpointIfNeeded"
+ "cmsmCopySystemSoundVolumeBehaviorForCurrentVAD"
+ "cmsmCopySystemSoundVolumeBehaviorForCurrentVAD_block_invoke"
+ "com.apple.MediaExperience.MusicVAD.SessionPlaybackSummary"
+ "com.apple.MediaExperience.sysdiagnoseVolumeLogging"
+ "com.apple.private.mediaexperience.queryrecordingclients.allow"
+ "com.apple.private.mediaexperience.remoteDeviceControlByConversationApp.allow"
+ "conversational session"
+ "en_US_POSIX"
+ "endpoint"
+ "fsm_copyShellFadeReason"
+ "internalOptions"
+ "is not"
+ "isAirPlayOdeonSetupSession ="
+ "it was marked as a conversational app"
+ "mxsvlDumpOperations"
+ "route changed away from AirPlay bidirectional audio"
+ "routingManager_queuePendingAddForContext"
+ "vaemSetConversationalSessionInputPortID"
+ "vaemSetConversationalSessionOutputPortID"
+ "volumeOperations"
+ "yyyy-MM-dd HH:mm:ss"
+ "\xf0\xf0\xf0\xf0\xb1"
- "-CMSUtilities- %s: Client '%{public}@' is in the background and isn't allowed to start recording clientPID=%{public}@ hasEntitlementToStartRecordingInTheBackground=%{BOOL}u clientPriority=%{public}@} doesInterAppAudio=%{BOOL}u sessionIsResumingRecordingAfterInterruption=%{BOOL}u sessionIsWithinGracePeriodAfterStoppedInBackground=%{BOOL}u sessionAllowedToStartRecordingTemporarily=%{BOOL}u"
- "-CMSessionMgr- %s: Disallow session '%{public}@' activation because it has PebbleInteraction predicted routes and it is NOT eligible to become the NowPlayingApp"
- "-FigRoutingManager- %s: Adding a DISSOCIATED endpoint to the aggregate — activation is expected to fail with kFigEndpointError_Dissociated: routeUID=%{public}@, name=%{public}@, endpoint=[%p], routingContextUUID=%{public}@"
- "-FigRoutingManager- %s: Adding endpoint to the aggregate: routeUID=%{public}@, name=%{public}@, endpoint=[%p], isDissociated=NO, routingContextUUID=%{public}@"
- "22:52:50"
- "Oct  7 2026"
- "\xf0\xf0\xf0\xf0\xa1"
```
