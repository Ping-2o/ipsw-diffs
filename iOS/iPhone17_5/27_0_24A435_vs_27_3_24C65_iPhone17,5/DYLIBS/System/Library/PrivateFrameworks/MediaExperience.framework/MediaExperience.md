## MediaExperience

> `/System/Library/PrivateFrameworks/MediaExperience.framework/MediaExperience`

```diff

-360.75.1.2.0
-  __TEXT.__text: 0x254540
+390.9.1.1.2
+  __TEXT.__text: 0x267a88
   __TEXT.__delay_helper: 0x304
   __TEXT.__lazy_helpers: 0xfc
-  __TEXT.__objc_methlist: 0x88c8
-  __TEXT.__cstring: 0x38f4b
-  __TEXT.__const: 0x1d08
-  __TEXT.__gcc_except_tab: 0x4eb4
-  __TEXT.__oslogstring: 0x501a3
+  __TEXT.__objc_methlist: 0x8eb8
+  __TEXT.__cstring: 0x3a726
+  __TEXT.__const: 0x1d60
+  __TEXT.__gcc_except_tab: 0x51f0
+  __TEXT.__oslogstring: 0x54d19
   __TEXT.__dlopen_cstrs: 0x613
-  __TEXT.__unwind_info: 0x5f90
+  __TEXT.__unwind_info: 0x61e0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x7248
-  __DATA_CONST.__objc_classlist: 0x310
+  __DATA_CONST.__const: 0x7470
+  __DATA_CONST.__objc_classlist: 0x348
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x68
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x54c0
+  __DATA_CONST.__objc_selrefs: 0x5810
   __DATA_CONST.__objc_protorefs: 0x10
-  __DATA_CONST.__objc_superrefs: 0x2e0
+  __DATA_CONST.__objc_superrefs: 0x318
   __DATA_CONST.__objc_arraydata: 0xf8
-  __DATA_CONST.__got: 0xd10
-  __AUTH_CONST.__const: 0x4988
-  __AUTH_CONST.__cfstring: 0x1c080
-  __AUTH_CONST.__objc_const: 0xcf28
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
-  __AUTH.__objc_data: 0x1d10
-  __AUTH.__data: 0x5f0
-  __DATA.__objc_ivar: 0xc78
-  __DATA.__data: 0x1410
-  __DATA.__bss: 0x1380
+  __AUTH.__objc_data: 0x19a0
+  __AUTH.__data: 0x650
+  __DATA.__objc_ivar: 0xd34
+  __DATA.__data: 0x1460
+  __DATA.__bss: 0x1438
   __DATA.__common: 0x5d0
-  __DATA_DIRTY.__objc_data: 0x190
-  __DATA_DIRTY.__bss: 0xce8
+  __DATA_DIRTY.__objc_data: 0x730
+  __DATA_DIRTY.__bss: 0xd10
   __DATA_DIRTY.__common: 0x60
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox
   - /System/Library/Frameworks/CoreAudio.framework/CoreAudio

   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 10094
-  Symbols:   13524
-  CStrings:  9897
+  Functions: 10393
+  Symbols:   13883
+  CStrings:  10242
 
Symbols:
+ +[MXMusicVADPlaybackTracker sharedInstance]
+ +[MXRoutingPrewarmingController sharedSystemMusicPrewarmingController]
+ +[MXSessionManager donateMatchRingtoneVolumeDisabledSignal]
+ +[MXSessionManager(Utilities) sendVolumeFollowingToggleSnapshotTelemetry]
+ +[MXSessionResumptionContext canExcludeSessionFromActiveSessionList:forResumingSession:]
+ +[MXSysdiagnoseVolumeLogging sharedInstance]
+ -[MXAirPlayPredictedRoutesRegistry bundleIDForPebbleInitiatedRouteUID:]
+ -[MXAirPlayPredictedRoutesRegistry discoveryTxtRecordForBundleID:]
+ -[MXAirPlayPredictedRoutesRegistry isVoiceBasedConversationApp:]
+ -[MXAirPlayPredictedRoutesRegistry setConversationalAppInfoForBundleID:discoveryTxtRecord:]
+ -[MXAirPlayPredictedRouting handleConnectedPortsDidChange]
+ -[MXAirPlayPredictedRouting isVoiceBasedConversationAppForRouteUID:]
+ -[MXAirPlayPredictedRouting prepareForConversationalAppEndpointActivation]
+ -[MXAirPlayPredictedRouting sessionHasPebbleInteractionPredictedRoutes:]
+ -[MXAirPlayPredictedRouting sessionIsPebbleInitiatedVoiceBasedConversationApp:]
+ -[MXAirPlayPredictedRouting setConversationalAppInfoForBundleID:discoveryTxtRecord:]
+ -[MXAirPlayPredictedRouting storeAndActivateBidirectionalAudioEndpoint:session:]
+ -[MXBiomeStreams donateDiscoverabilitySignalWithContentIdentifier:context:userInfo:]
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
+ -[MXCoreSessionBase getPreferredOutputSampleRatePointer]
+ -[MXCoreSessionBase preferredOutputSampleRate]
+ -[MXCoreSessionBase prefersAggressiveEchoCancellation]
+ -[MXCoreSessionBase setPreferredOutputSampleRate:]
+ -[MXCoreSessionBase setPrefersAggressiveEchoCancellation:]
+ -[MXCoreSessionBase setSampleRateAndBufferSizeForOnDemandVAD]
+ -[MXCustomEndpointCache clearCachedEndpointsForProtocol:]
+ -[MXMDEExtensionRequest .cxx_destruct]
+ -[MXMDEExtensionRequest completeWithReplyError:result:]
+ -[MXMDEExtensionRequest dealloc]
+ -[MXMDEExtensionRequest failUnresponsiveWithError:]
+ -[MXMDEExtensionRequest initWithOperation:instance:timeoutNsec:completion:]
+ -[MXMDEExtensionRequest remoteProxyForConnection:]
+ -[MXMDEExtensionRequest resolveUnresponsive:error:result:]
+ -[MXMDEPendingExtensionRequest completeWithError:result:]
+ -[MXMDEPendingExtensionRequest completeWithError:result:beforeSendingResult:]
+ -[MXMDEPendingExtensionRequest dealloc]
+ -[MXMDEPendingExtensionRequest initWithClientConnection:objectID:resultOpCode:requestID:]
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
+ -[MXRoutingPrewarmingController cancelPrewarmingIfNotIdle:]
+ -[MXRoutingPrewarmingController dealloc]
+ -[MXRoutingPrewarmingController finishPrewarmBlock]
+ -[MXRoutingPrewarmingController initWithRoutingContextUUID:]
+ -[MXRoutingPrewarmingController predictedRoutesDidChange:forBundleID:]
+ -[MXRoutingPrewarmingController prewarmFinishedWithChannel:predictedRoutes:]
+ -[MXRoutingPrewarmingController prewarmingState]
+ -[MXRoutingPrewarmingController routingContextUUID]
+ -[MXRoutingPrewarmingController sessionDidStartPlaying:shouldMuteSession:]
+ -[MXRoutingPrewarmingController sessionRequiresPrewarming:]
+ -[MXRoutingPrewarmingController setFinishPrewarmBlock:]
+ -[MXRoutingPrewarmingControllerImpl bundleID]
+ -[MXRoutingPrewarmingControllerImpl cancelBlock]
+ -[MXRoutingPrewarmingControllerImpl channel]
+ -[MXRoutingPrewarmingControllerImpl dealloc]
+ -[MXRoutingPrewarmingControllerImpl finishPrewarmBlock]
+ -[MXRoutingPrewarmingControllerImpl prewarmedRouteUUIDs]
+ -[MXRoutingPrewarmingControllerImpl prewarmingState]
+ -[MXRoutingPrewarmingControllerImpl setBundleID:]
+ -[MXRoutingPrewarmingControllerImpl setCancelBlock:]
+ -[MXRoutingPrewarmingControllerImpl setChannel:]
+ -[MXRoutingPrewarmingControllerImpl setFinishPrewarmBlock:]
+ -[MXRoutingPrewarmingControllerImpl setPrewarmedRouteUUIDs:]
+ -[MXRoutingPrewarmingControllerImpl setPrewarmingState:]
+ -[MXSessionManager alarmVolumeChangedOnPersonalRoute]
+ -[MXSessionManager populatePrimaryRouteConfig:routesInfo:systemAudioContextUUID:volumeButtonClientSession:]
+ -[MXSessionManager ringtoneVolumeChangedOnPersonalRoute]
+ -[MXSessionManager setAlarmVolumeChangedOnPersonalRoute:]
+ -[MXSessionManager setRingtoneVolumeChangedOnPersonalRoute:]
+ -[MXSessionManager(Utilities) canSessionsCoexistDueToSharePlay:victim:]
+ -[MXSessionManager(Utilities) doesAnyOtherConversationalAppSessionExist:]
+ -[MXSessionManager(Utilities) interruptActiveNonConversationalAppSessionsWithBundleID:reason:]
+ -[MXSessionManager(Utilities) interruptConversationalAppSession:bundleID:skipRemoteDeviceControlNotification:]
+ -[MXSessionManager(Utilities) isEndInterruptionLikelyToBeResumableForInterruptor:victim:]
+ -[MXSessionManager(Utilities) isSystemSoundLocalVADOnSamePhysicalDeviceAsDefaultVAD]
+ -[MXSessionManager(Utilities) postRemoteDeviceControlIsAllowedDidChange:]
+ -[MXSessionManager(Utilities) updateSampleRateAndBufferSizeForOnDemandVADIfNeeded:]
+ -[MXSysdiagnoseVolumeLogging clear]
+ -[MXSysdiagnoseVolumeLogging dealloc]
+ -[MXSysdiagnoseVolumeLogging pendingLog]
+ -[MXSysdiagnoseVolumeLogging setPendingLog:]
+ -[MXSysdiagnoseVolumeLogging setupVolumeOperationLogWithClientName:framework:reason:volumeButtonClientName:logSuppressed:]
+ -[MXSysdiagnoseVolumeLogging writeVolumeOperationLogForCategory:route:routeIdentifier:routeSubtype:volume:]
+ -[MXSystemCastingExtensionInstance noteUnresponsiveExtensionForOperation:error:]
+ -[MXSystemCastingExtensionInstance sendVolumeRequestForOperation:completionHandler:send:]
+ -[MXSystemCastingExtensionManager copyMirroringSystemCastingInstance]
+ -[MXSystemController canQueryRecordingClients]
+ -[MXSystemController hasEntitlementForRemoteDeviceControlByConversationApp]
+ -[MXSystemController hasEntitlementToQueryRecordingClients]
+ -[MXSystemController setHasEntitlementForRemoteDeviceControlByConversationApp:]
+ -[MXSystemController setHasEntitlementToQueryRecordingClients:]
+ -[MXSystemMediaCastingController_Client flushPendingHandlersWithError:]
+ -[MXSystemMediaCastingController_Client handleAsyncResult:]
+ -[MXSystemMediaCastingController_Client registerPendingHandler:]
+ -[MXSystemMediaCastingController_Client takePendingHandlerForRequestID:]
+ -[MXVolumeManager(RestingMediaVolume) startRestingMediaVolumeTimer]
+ -[MXVolumeManager(RestingMediaVolume) stopRestingMediaVolumeTimer:]
+ -[MXVolumeManager(RestingMediaVolume) updateMediaVolume:updateHigherThreshold:]
+ GCC_except_table105
+ GCC_except_table109
+ GCC_except_table118
+ GCC_except_table125
+ GCC_except_table138
+ GCC_except_table149
+ GCC_except_table151
+ GCC_except_table728
+ GCC_except_table77
+ GCC_except_table83
+ GCC_except_table84
+ GCC_except_table85
+ GCC_except_table90
+ _AVSystemController_MatchRingtoneVolumeToggleDidChangeNotification
+ _AVSystemController_MatchRingtoneVolumeToggleDidChangeNotificationParameter_AudioCategory
+ _AVSystemController_MatchRingtoneVolumeToggleDidChangeNotificationParameter_Enabled
+ _AVSystemController_RemoteDeviceControlIsAllowedDidChangeNotification
+ _AVSystemController_RemoteDeviceControlIsAllowedDidChangeNotificationParameter_Reason
+ _AudioObjectSetPropertyData
+ _CFDataGetLength
+ _CFStringGetRangeOfComposedCharactersAtIndex
+ _CMSMDeviceState_ItsAHomeAccessory
+ _CMSMNotificationUtility_PostMatchRingtoneVolumeToggleDidChange
+ _CMSMUtility_IsJBLSystemSoundAudioCategory
+ _CMSMVAUtility_IsPersonalAudioDeviceOrCarKitInUse
+ _CMSMVAUtility_SetPrefersAggressiveEchoCancellation
+ _FigCFArrayGetFirstIndexOfValue
+ _FigRoutingManagerActivateBidirectionalAudioEndpoint
+ _FigRoutingManagerCreateBidirectionalAudioEndpoint
+ _FigRoutingManagerDeactivateAndDestroyBidirectionalAudioEndpoint
+ _FigRoutingManager_ClearPendingAddsForContext
+ _FigRoutingManager_ExecutePendingAddsForContext
+ _FigStarkModeSanitizeVideoFadeDuration
+ _MX_FeatureFlags_IsAdditiveRoutingSessionFormatEnabled
+ _MX_FeatureFlags_IsAdditiveRoutingSessionFormatEnabled.onceToken
+ _MX_FeatureFlags_IsAdditiveRoutingSessionFormatEnabled.sIsAdditiveRoutingSessionFormatEnabled
+ _MX_FeatureFlags_IsBundleIDPredictedRoutingEnabled.isBundleIDPredictedRoutingEnabled
+ _MX_FeatureFlags_IsBundleIDPredictedRoutingEnabled.onceToken
+ _MX_FeatureFlags_IsConversationalAppsEnabled
+ _MX_FeatureFlags_IsConversationalAppsEnabled.isConversationalAppsEnabled
+ _MX_FeatureFlags_IsConversationalAppsEnabled.onceToken
+ _MX_FeatureFlags_IsTopologyPrewarmingEnabled
+ _MX_FeatureFlags_IsTopologyPrewarmingEnabled.isTopologyPrewarming
+ _MX_FeatureFlags_IsTopologyPrewarmingEnabled.onceToken
+ _OBJC_CLASS_$_MXMDEExtensionRequest
+ _OBJC_CLASS_$_MXMDEPendingExtensionRequest
+ _OBJC_CLASS_$_MXMusicVADPlaybackTracker
+ _OBJC_CLASS_$_MXPendingVolumeOperationLog
+ _OBJC_CLASS_$_MXRoutingPrewarmingController
+ _OBJC_CLASS_$_MXRoutingPrewarmingControllerImpl
+ _OBJC_CLASS_$_MXSysdiagnoseVolumeLogging
+ _OBJC_CLASS_$_NSLocale
+ _OBJC_IVAR_$_MXAirPlayPredictedRoutesRegistry.mConversationalAppBundleIDs
+ _OBJC_IVAR_$_MXAirPlayPredictedRoutesRegistry.mDiscoveryTxtRecordsByBundleID
+ _OBJC_IVAR_$_MXAirPlayPredictedRoutesRegistry.mPebbleInteractionInitiatedRoutes
+ _OBJC_IVAR_$_MXAirPlayPredictedRouting.mExpectingConversationalPortsConnection
+ _OBJC_IVAR_$_MXCoreSession._bidirectionalAudioEndpoint
+ _OBJC_IVAR_$_MXCoreSession._isAirPlayOdeonSetupSession
+ _OBJC_IVAR_$_MXCoreSession._isConversationalApp
+ _OBJC_IVAR_$_MXCoreSession._skipRemoteDeviceControlIsAllowedDidChangeOnInterruption
+ _OBJC_IVAR_$_MXCoreSessionBase._preferredOutputSampleRate
+ _OBJC_IVAR_$_MXCoreSessionBase._prefersAggressiveEchoCancellation
+ _OBJC_IVAR_$_MXMDEExtensionRequest._completion
+ _OBJC_IVAR_$_MXMDEExtensionRequest._done
+ _OBJC_IVAR_$_MXMDEExtensionRequest._instance
+ _OBJC_IVAR_$_MXMDEExtensionRequest._lock
+ _OBJC_IVAR_$_MXMDEExtensionRequest._operation
+ _OBJC_IVAR_$_MXMDEPendingExtensionRequest._clientConnection
+ _OBJC_IVAR_$_MXMDEPendingExtensionRequest._done
+ _OBJC_IVAR_$_MXMDEPendingExtensionRequest._lock
+ _OBJC_IVAR_$_MXMDEPendingExtensionRequest._objectID
+ _OBJC_IVAR_$_MXMDEPendingExtensionRequest._requestID
+ _OBJC_IVAR_$_MXMDEPendingExtensionRequest._resultOpCode
+ _OBJC_IVAR_$_MXMusicVADPlaybackTracker.mDidAppSwitchOccur
+ _OBJC_IVAR_$_MXMusicVADPlaybackTracker.mFirstAppThatPlayedToMusicVAD
+ _OBJC_IVAR_$_MXMusicVADPlaybackTracker.mIsMusicVADPresent
+ _OBJC_IVAR_$_MXPendingVolumeOperationLog.mClientName
+ _OBJC_IVAR_$_MXPendingVolumeOperationLog.mFramework
+ _OBJC_IVAR_$_MXPendingVolumeOperationLog.mLogSuppressed
+ _OBJC_IVAR_$_MXPendingVolumeOperationLog.mReason
+ _OBJC_IVAR_$_MXPendingVolumeOperationLog.mVolumeButtonClientName
+ _OBJC_IVAR_$_MXRoutingPrewarmingController._routingContextUUID
+ _OBJC_IVAR_$_MXRoutingPrewarmingController.mPrewarmingControllerImpl
+ _OBJC_IVAR_$_MXRoutingPrewarmingController.mRoutingContextController
+ _OBJC_IVAR_$_MXRoutingPrewarmingControllerImpl._bundleID
+ _OBJC_IVAR_$_MXRoutingPrewarmingControllerImpl._cancelBlock
+ _OBJC_IVAR_$_MXRoutingPrewarmingControllerImpl._channel
+ _OBJC_IVAR_$_MXRoutingPrewarmingControllerImpl._finishPrewarmBlock
+ _OBJC_IVAR_$_MXRoutingPrewarmingControllerImpl._prewarmedRouteUUIDs
+ _OBJC_IVAR_$_MXRoutingPrewarmingControllerImpl._prewarmingState
+ _OBJC_IVAR_$_MXSessionManager._alarmVolumeChangedOnPersonalRoute
+ _OBJC_IVAR_$_MXSessionManager._ringtoneVolumeChangedOnPersonalRoute
+ _OBJC_IVAR_$_MXSysdiagnoseVolumeLogging.mPendingLog
+ _OBJC_IVAR_$_MXSystemController._hasEntitlementForRemoteDeviceControlByConversationApp
+ _OBJC_IVAR_$_MXSystemController._hasEntitlementToQueryRecordingClients
+ _OBJC_IVAR_$_MXSystemMediaCastingController_Client.nextRequestID
+ _OBJC_IVAR_$_MXSystemMediaCastingController_Client.pendingHandlers
+ _OBJC_IVAR_$_MXSystemMediaCastingController_Client.pendingLock
+ _OBJC_IVAR_$_MXVolumeManager.mRestingVolumeTimer
+ _OBJC_IVAR_$_MXVolumeManager.mTimerDuration
+ _OBJC_METACLASS_$_MXMDEExtensionRequest
+ _OBJC_METACLASS_$_MXMDEPendingExtensionRequest
+ _OBJC_METACLASS_$_MXMusicVADPlaybackTracker
+ _OBJC_METACLASS_$_MXPendingVolumeOperationLog
+ _OBJC_METACLASS_$_MXRoutingPrewarmingController
+ _OBJC_METACLASS_$_MXRoutingPrewarmingControllerImpl
+ _OBJC_METACLASS_$_MXSysdiagnoseVolumeLogging
+ _OUTLINED_FUNCTION_163
+ _OUTLINED_FUNCTION_164
+ _OUTLINED_FUNCTION_165
+ _OUTLINED_FUNCTION_166
+ _OUTLINED_FUNCTION_167
+ _OUTLINED_FUNCTION_168
+ _OUTLINED_FUNCTION_169
+ _OUTLINED_FUNCTION_170
+ _PVMGetMappedRouteIdentifier
+ _PVMIsGlobalVolumeCategory
+ _TEMP_kFigEndpointCentralNotification_CarPlayScreenBeginFadeIn
+ _TEMP_kFigEndpointCentralNotification_CarPlayScreenBeginFadeOut
+ _TEMP_kFigEndpointFeature_BidirectionalAudio
+ _TEMP_kFigEndpointManagerType_BidirectionalAudio
+ _TEMP_kFigEndpointType_BidirectionalAudio
+ __OBJC_$_CLASS_METHODS_MXMusicVADPlaybackTracker
+ __OBJC_$_CLASS_METHODS_MXRoutingPrewarmingController
+ __OBJC_$_CLASS_METHODS_MXSessionManager(InterruptionActionMapper|DuckingUtilities|CameraAttributionInformationUtilities|MXSessionManagerContinuityScreenOutputPortUtilities|PickableRoutes|Common|VAUtilities|OnHeadBluetoothAccessoryPortUtilities|Utilities|ActivationUtilities)
+ __OBJC_$_CLASS_METHODS_MXSessionResumptionContext
+ __OBJC_$_CLASS_METHODS_MXSysdiagnoseVolumeLogging
+ __OBJC_$_INSTANCE_METHODS_MXMDEExtensionRequest
+ __OBJC_$_INSTANCE_METHODS_MXMDEPendingExtensionRequest
+ __OBJC_$_INSTANCE_METHODS_MXMusicVADPlaybackTracker
+ __OBJC_$_INSTANCE_METHODS_MXPendingVolumeOperationLog
+ __OBJC_$_INSTANCE_METHODS_MXRoutingPrewarmingController
+ __OBJC_$_INSTANCE_METHODS_MXRoutingPrewarmingControllerImpl
+ __OBJC_$_INSTANCE_METHODS_MXSysdiagnoseVolumeLogging
+ __OBJC_$_INSTANCE_METHODS_MXVolumeManager(Internal|RestingMediaVolume)
+ __OBJC_$_INSTANCE_VARIABLES_MXMDEExtensionRequest
+ __OBJC_$_INSTANCE_VARIABLES_MXMDEPendingExtensionRequest
+ __OBJC_$_INSTANCE_VARIABLES_MXMusicVADPlaybackTracker
+ __OBJC_$_INSTANCE_VARIABLES_MXPendingVolumeOperationLog
+ __OBJC_$_INSTANCE_VARIABLES_MXRoutingPrewarmingController
+ __OBJC_$_INSTANCE_VARIABLES_MXRoutingPrewarmingControllerImpl
+ __OBJC_$_INSTANCE_VARIABLES_MXSysdiagnoseVolumeLogging
+ __OBJC_$_INSTANCE_VARIABLES_MXVolumeManager
+ __OBJC_$_PROP_LIST_MXPendingVolumeOperationLog
+ __OBJC_$_PROP_LIST_MXRoutingPrewarmingController
+ __OBJC_$_PROP_LIST_MXRoutingPrewarmingControllerImpl
+ __OBJC_$_PROP_LIST_MXSysdiagnoseVolumeLogging
+ __OBJC_CLASS_RO_$_MXMDEExtensionRequest
+ __OBJC_CLASS_RO_$_MXMDEPendingExtensionRequest
+ __OBJC_CLASS_RO_$_MXMusicVADPlaybackTracker
+ __OBJC_CLASS_RO_$_MXPendingVolumeOperationLog
+ __OBJC_CLASS_RO_$_MXRoutingPrewarmingController
+ __OBJC_CLASS_RO_$_MXRoutingPrewarmingControllerImpl
+ __OBJC_CLASS_RO_$_MXSysdiagnoseVolumeLogging
+ __OBJC_METACLASS_RO_$_MXMDEExtensionRequest
+ __OBJC_METACLASS_RO_$_MXMDEPendingExtensionRequest
+ __OBJC_METACLASS_RO_$_MXMusicVADPlaybackTracker
+ __OBJC_METACLASS_RO_$_MXPendingVolumeOperationLog
+ __OBJC_METACLASS_RO_$_MXRoutingPrewarmingController
+ __OBJC_METACLASS_RO_$_MXRoutingPrewarmingControllerImpl
+ __OBJC_METACLASS_RO_$_MXSysdiagnoseVolumeLogging
+ ___107-[MXSysdiagnoseVolumeLogging writeVolumeOperationLogForCategory:route:routeIdentifier:routeSubtype:volume:]_block_invoke
+ ___112-[MXSystemCastingExtensionInstance activateDeviceWithDescription:withNWEndpoints:isMirroring:completionHandler:]_block_invoke_2
+ ___43+[MXMusicVADPlaybackTracker sharedInstance]_block_invoke
+ ___44+[MXSysdiagnoseVolumeLogging sharedInstance]_block_invoke
+ ___44+[MXSysdiagnoseVolumeLogging sharedInstance]_block_invoke_2
+ ___44+[MXSysdiagnoseVolumeLogging sharedInstance]_block_invoke_3
+ ___50-[MXMDEExtensionRequest remoteProxyForConnection:]_block_invoke
+ ___59-[MXRoutingPrewarmingController cancelPrewarmingIfNotIdle:]_block_invoke
+ ___62-[MXAirPlayPredictedRoutesRegistry setRoutes:origin:bundleID:]_block_invoke
+ ___67-[MXVolumeManager(RestingMediaVolume) startRestingMediaVolumeTimer]_block_invoke
+ ___67-[MXVolumeManager(RestingMediaVolume) stopRestingMediaVolumeTimer:]_block_invoke
+ ___70+[MXRoutingPrewarmingController sharedSystemMusicPrewarmingController]_block_invoke
+ ___70-[MXRoutingPrewarmingController predictedRoutesDidChange:forBundleID:]_block_invoke
+ ___70-[MXRoutingPrewarmingController predictedRoutesDidChange:forBundleID:]_block_invoke_2
+ ___72-[MXAirPlayPredictedRouting waitUntilNonPresetPredictedRoutesAreRouted:]_block_invoke
+ ___75-[MXMDEExtensionRequest initWithOperation:instance:timeoutNsec:completion:]_block_invoke
+ ___82-[MXSystemMediaCastingController_Client mediaSourceDataForKeys:completionHandler:]_block_invoke
+ ___84-[MXAirPlayPredictedRouting setConversationalAppInfoForBundleID:discoveryTxtRecord:]_block_invoke
+ ___84-[MXBiomeStreams donateDiscoverabilitySignalWithContentIdentifier:context:userInfo:]_block_invoke
+ ___89-[MXSystemCastingExtensionInstance sendVolumeRequestForOperation:completionHandler:send:]_block_invoke
+ ___89-[MXSystemCastingExtensionInstance sendVolumeRequestForOperation:completionHandler:send:]_block_invoke_2
+ ___89-[MXSystemMediaCastingController_Client sendData:forApplicationID:withCompletionHandler:]_block_invoke
+ ___92-[MXSystemMediaCastingController_Client sendApplicationLaunchMessage:withCompletionHandler:]_block_invoke
+ ___CMSMVAUtility_CreateMusicVADIfNeeded_block_invoke
+ ___MX_FeatureFlags_IsAdditiveRoutingSessionFormatEnabled_block_invoke
+ ___MX_FeatureFlags_IsBundleIDPredictedRoutingEnabled_block_invoke
+ ___MX_FeatureFlags_IsConversationalAppsEnabled_block_invoke
+ ___MX_FeatureFlags_IsTopologyPrewarmingEnabled_block_invoke
+ ___PVMSetCurrentState_block_invoke
+ ___block_descriptor_137_e8_32b_e5_v8?0ls32l8
+ ___block_descriptor_202_e5_v8?0l
+ ___block_descriptor_40_e8_32b_e34_v24?0"NSError"8"NSDictionary"16ls32l8
+ ___block_descriptor_40_e8_32o_e20_v24?0"NSError"816ls32l8
+ ___block_descriptor_40_e8_32o_e22_v16?0"NSDictionary"8ls32l8
+ ___block_descriptor_40_e8_32o_e34_v24?0"NSError"8"NSDictionary"16ls32l8
+ ___block_descriptor_40_e8_32o_e62_v24?0"<MediaDeviceServerInterface>"8?<v?"NSDictionary">16ls32l8
+ ___block_descriptor_44_e8_32o_e62_v24?0"<MediaDeviceServerInterface>"8?<v?"NSDictionary">16ls32l8
+ ___block_descriptor_48_e8_32o40b_e34_v24?0"NSError"8"NSDictionary"16ls40l8s32l8
+ ___block_descriptor_48_e8_32o40o_e34_v24?0"NSError"8"NSDictionary"16ls32l8s40l8
+ ___block_descriptor_48_e8_32o_e62_v24?0"<MediaDeviceServerInterface>"8?<v?"NSDictionary">16ls32l8
+ ___block_descriptor_56_e8_32o40o48w_e36_v16?0"MXRoutingPrewarmingChannel"8ls32l8w48l8s40l8
+ ___block_descriptor_56_e8_32o40o48w_e5_v8?0ls32l8s40l8w48l8
+ ___block_descriptor_57_e8_32r40r_e5_v8?0lr32l8r40l8
+ ___block_descriptor_68_e8_32o40o48o56o_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_81_e8_32r_e5_v8?0lr32l8
+ ___block_descriptor_93_e8_32r40r_e5_v8?0lr32l8r40l8
+ ___cmsmCopySystemSoundVolumeBehaviorForCurrentVAD_block_invoke
+ ___fsm_beginVideoCrossfadeForScreenTransition_block_invoke
+ ___getBDAGetEndpointManagerSymbolLoc_block_invoke
+ ___getBMDiscoverabilitySignalsClass_block_invoke
+ ___mxsvlFormatTimestamp_block_invoke
+ ___routingManager_getPendingAddsStorage_block_invoke
+ _cmsDeactivateAndDestroyBidirectionalAudioEndpointIfNeeded
+ _cmsmGetAudioHardwareControlFlagsForSystemSound
+ _cmsmGetMaxVoiceOverVolumeOnVADUID
+ _cmsmSetVolumeForSystemSound
+ _cmsmShouldJBLSystemSoundSetMediaVolumeOnSiriOutputVAD
+ _cmsmUpdateAudioHardwareControlFlagsOnActiveSessions
+ _cmsmUpdateSystemSoundVolume
+ _dispatch_suspend
+ _fsm_postCarPlayShellFadeNotification
+ _fsm_postStateChangedOnAllHandlers
+ _gMXSystemControllerRecordingClientsProperties
+ _gVolumeOperationQueue
+ _gVolumeOperationSampleStartTimes
+ _gVolumeOperations
+ _getBDAGetEndpointManagerSymbolLoc.ptr
+ _getBMDiscoverabilitySignalsClass.softClass
+ _getRestingMediaVolumeReasonAsString
+ _kCMSession_AudioBehaviorKey_SystemSound_OutputVAD
+ _kFigEndpointDescriptorKey_AudioRouteSubType_HomeAccessory
+ _kFigRoutingContextXPCMsgParam_PredictedRouteDescriptorsOptions_DiscoveryTxtRecord
+ _kFigRoutingContextXPCMsgParam_PredictedRouteDescriptorsOptions_IsVoiceBasedConversationApp
+ _kMXDiscoverabilitySignal_MatchRingtoneVolumeDisabledContentIdentifier
+ _kMXMusicVADPlaybackLog_AppSwitchOccurredDuringAirPlay
+ _kMXMusicVADPlaybackLog_SessionPlaybackSummary
+ _kMXSessionAudioCategory_HomeDeviceCriticalAlert
+ _kMXSessionInterruptionInfoKey_EndInterruptionLikelyToBeResumable
+ _kMXSessionProperty_IsAirPlayOdeonSetupSession
+ _kMXSessionProperty_PrefersAggressiveEchoCancellation
+ _kMXSession_InSystemSoundDetailsKey_VolumeRequeryOnly
+ _kMXSystemControllerNotificationKey_MatchRingtoneVolumeToggleDidChange_AudioCategory
+ _kMXSystemControllerNotificationKey_MatchRingtoneVolumeToggleDidChange_Enabled
+ _kMXSystemControllerNotificationKey_RemoteDeviceControlIsAllowedDidChange_Reason
+ _kMXSystemControllerNotification_MatchRingtoneVolumeToggleDidChange
+ _kMXSystemControllerNotification_RemoteDeviceControlIsAllowedDidChange
+ _kMXSystemMediaCastingControllerMsgParam_RequestID
+ _kMXSystemMediaCastingControllerReplyParam_ErrorCode
+ _kMXSystemMediaCastingControllerReplyParam_Result
+ _kVirtualAudioPlugInRouteConfigurationConversationalSessionKey_CFString
+ _mxsmccs_CopyActiveClient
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
+ _sharedSystemMusicPrewarmingController.onceToken
+ _sharedSystemMusicPrewarmingController.sharedController
+ _vaemGetConversationalSessionInputPortID
+ _vaemGetConversationalSessionOutputPortID
+ _vaemSetConversationalSessionInputPortID
+ _vaemSetConversationalSessionOutputPortID
+ _xpc_retain
- +[MXSessionManager sendTelemetryForMatchRingtoneVolumeToggleChange]
- -[MXCoreSession copyDetailedRouteDescriptionForContinuityScreenOutput:]
- -[MXCoreSession getPreferredOutputSampleRatePointer]
- -[MXCoreSession preferredOutputSampleRate]
- -[MXCoreSession setPreferredOutputSampleRate:]
- GCC_except_table108
- GCC_except_table115
- GCC_except_table117
- GCC_except_table119
- GCC_except_table122
- GCC_except_table137
- GCC_except_table142
- GCC_except_table144
- GCC_except_table239
- GCC_except_table720
- GCC_except_table76
- GCC_except_table96
- _CMSystemSoundMgrGetMaxVoiceOverVolumeOnSystemLocalVAD
- _FigRoutingContextUtilities_CopyPredictedEndpoints
- _OBJC_IVAR_$_MXCoreSession._preferredOutputSampleRate
- __OBJC_$_CLASS_METHODS_MXSessionManager
- __OBJC_$_INSTANCE_METHODS_MXVolumeManager(Internal)
- ___FigRoutingContextUtilities_CopyPredictedEndpoints_block_invoke
- ___block_descriptor_129_e8_32b_e5_v8?0ls32l8
- ___block_descriptor_40_e8_32b_e20_v24?0"NSError"816ls32l8
- ___block_descriptor_40_e8_32b_e22_v16?0"NSDictionary"8ls32l8
- ___block_descriptor_48_e8_32o40b_e22_v16?0"NSDictionary"8ls40l8s32l8
- ___block_descriptor_48_e8_32o40o_e20_v24?0"NSError"816ls32l8s40l8
- ___block_descriptor_48_e8_32o40r_e22_v16?0"NSDictionary"8lr40l8s32l8
- ___block_descriptor_56_e8_32o40o48r_e22_v16?0"NSDictionary"8lr48l8s32l8s40l8
- ___block_descriptor_57_e8_32r_e5_v8?0lr32l8
- ___block_descriptor_85_e8_32r40r_e5_v8?0lr32l8r40l8
- _customEndpoint_getFeaturesFromModelID.audioAndScreenModelIDs
- _pvmIsGlobalVolumeCategory
- _setAttributeForKeyInternal:andValue:.onceToken
- _vaemConvertToScalarInVAD
CStrings:
+ " (newest)"
+ " (oldest)"
+ "%@(%@)"
+ "%@~%.3f~%@~%@~%@"
+ "%@~%@"
+ "%@~%@~%@~%@"
+ "%u='%c%c%c%c'"
+ "+[MXSessionResumptionContext canExcludeSessionFromActiveSessionList:forResumingSession:]"
+ "-CMSMNotificationUtilities- %s: Not posting MatchRingtoneVolumeToggleDidChange notification; audioCategory is NULL"
+ "-CMSMNotificationUtilities- %s: Posting MatchRingtoneVolumeToggleDidChange notification for category '%{public}@' with %{BOOL}u"
+ "-CMSSleep- %s: Failed to create playback assertion for %{public}@"
+ "-CMSUtilities- %s: '%{public}@' will interrupt '%{public}@' because one of them is a conversational app and the other is routed to the default VAD"
+ "-CMSUtilities- %s: Allowing interrupting CurrentlyAirPlayingNowPlayingSession because session '%{public}@' has PebbleInteraction predicted routes"
+ "-CMSUtilities- %s: Client '%{public}@' is in the background and isn't allowed to start recording clientPID=%{public}@ hasEntitlementToStartRecordingInTheBackground=%{BOOL}u clientPriority=%{public}@} doesInterAppAudio=%{BOOL}u sessionIsResumingRecordingAfterInterruption=%{BOOL}u sessionIsWithinGracePeriodAfterStoppedInBackground=%{BOOL}u sessionAllowedToStartRecordingTemporarily=%{BOOL}u sessionIsConversationalApp=%{BOOL}u"
+ "-CMSessionMgr- %s: %{public}@ volume-sync override set on this personal audio route"
+ "-CMSessionMgr- %s: '%{public}@' will stop others because a conversational app is involved: isConversationalApp=%{BOOL}u"
+ "-CMSessionMgr- %s: Active conversational app '%{public}@' changed its category to '%{public}@', which is not PlayAndRecord; interrupting it"
+ "-CMSessionMgr- %s: Allow session '%{public}@' activation because it has PebbleInteraction predicted routes and is a conversational app"
+ "-CMSessionMgr- %s: Allow session '%{public}@' activation because it has PebbleInteraction predicted routes and is eligible to become the NowPlayingApp"
+ "-CMSessionMgr- %s: Conversational app '%{public}@' deactivated; deactivating and destroying bidirectional endpoint"
+ "-CMSessionMgr- %s: Could not find BT A2DP Port from portsArray. PortsArray = %{public}@. VA-reported port types: [%{public}@]"
+ "-CMSessionMgr- %s: Could not find a BT A2DP Port from portsArray since portsArray is nil"
+ "-CMSessionMgr- %s: Disallow session '%{public}@' activation because it has PebbleInteraction predicted routes and it is NOT eligible to become the NowPlayingApp and is not a conversational app"
+ "-CMSessionMgr- %s: Session '%{public}@' setting PrefersAggressiveEchoCancellation to %{BOOL}u on input VAD %u"
+ "-CMSessionMgr- %s: Skipping begin interruption for %{public}@ because it is the AirPlay Odeon setup session and a Measurement mode session is active"
+ "-CMVAEndpoint- %s: Queried VA for partners of port=%u (type='%{public}.4s'), VA returned partners=%{public}@"
+ "-CMVAEndptMgr- %s: Caching conversational session input port %u"
+ "-CMVAEndptMgr- %s: Caching conversational session output port %u"
+ "-CMVAEndptMgr- %s: Clearing the Ringtone and Alarm volume-sync overrides (Ringtone = %{BOOL}u, Alarm = %{BOOL}u) because no personal audio device or CarKit is in use anymore"
+ "-CMVAEndptMgr- %s: Clearing the Ringtone and Alarm volume-sync overrides (Ringtone = %{BOOL}u, Alarm = %{BOOL}u) because the active route moved to a different personal audio device. Old route %{public}@~%{public}@, new route %{public}@~%{public}@"
+ "-CMVAEndptMgr- %s: Conversational session input port %u disconnected; clearing cached port"
+ "-CMVAEndptMgr- %s: Conversational session output port %u disconnected; clearing cached port"
+ "-CMVAEndptMgr- %s: Forwarding routeConfiguration to VA because of: conversationalSessionKey"
+ "-CMVAEndptMgr- %s: Overwriting cached conversational session input port '%u' with '%u'"
+ "-CMVAEndptMgr- %s: Overwriting cached conversational session output port '%u' with '%u'"
+ "-CMVAEndptMgr- %s: conversationalSessionKey = '%{public}s'\n"
+ "-CMVAEndptUtl- %s: Connected wireless ports=%{public}@, supporting multiple connections=%{public}@"
+ "-CMVAEndptUtl- %s: Error setting kVirtualAudioDevicePropertyAggressiveEC, err = '%c%c%c%c'"
+ "-CMVAEndptUtl- %s: Not auto routing remote input or output portType"
+ "-CMVAEndptUtl- %s: Port %u is BTManaged but not in-ear, filtering out"
+ "-CMVAEndptUtl- %s: kVirtualAudioDevicePropertyAggressiveEC set to %u for vadID %u"
+ "-FigCustomEndpointManager- %s: Protocol %{public}@ no longer installed; clearing cache instead of saving"
+ "-FigCustomEndpointManager- %s: Skipping cached endpoint %{private}@, creation failed with err=%d"
+ "-FigEndpointUIAgentHelper- %s: Setting new endpointUIAgent, current cached (%p) "
+ "-FigRouteDiscoveryManager- %s: Non-preset predicted route discovery finished after %.3f sec: %{public}s. routeUIDs = %{public}@"
+ "-FigRouteDiscoveryManager- %s: Resolved non-preset predicted endpoint[%ld]: routeUID=%{public}@, endpoint=[%p], isDissociated=%{BOOL}u, isActivated=%{BOOL}u"
+ "-FigRouteDiscoveryManager- %s: Resolved only %ld of %lu requested non-preset predicted routeUIDs — the missing ones are either unavailable or were filtered as dissociated. Requested: %{public}@"
+ "-FigRouteDiscoveryManager- %s: Skipping endpoint with ID='%{public}@', Name='%{public}@' because it is dissociated"
+ "-FigRouteDiscoveryManager- %s: Skipping endpoint with ID='%{public}@', Name='%{public}@' for requested routeUID='%{public}@' isLocalDevice=%{BOOL}u: isRemoteControlOnly=%{BOOL}u, isWHAGroupable=%{BOOL}u"
+ "-FigRoutingContext- %s: Returning %lu predicted route descriptors to client (requested %lu UIDs), origin=%ld, descriptors=%{private}@"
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
+ "-FigRoutingManager_iOSEndpointHelpers- %s: This is a 3P Casting endpoint type"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: discoveryTxtRecord for bundleID='%{public}@' is %ld bytes, exceeds max %d, rejecting"
+ "-MXAirPlayPredictedRoutesRegistry- %s: \t mPebbleInteractionInitiatedRoutes = {"
+ "-MXAirPlayPredictedRoutesRegistry- %s: Ignoring predicted route descriptor of unexpected class %{public}@, expected a dictionary"
+ "-MXAirPlayPredictedRoutesRegistry- %s: Marking BundleID='%{public}@' as a voice-based conversation app, discoveryTxtRecord %{public}@ nil"
+ "-MXAirPlayPredictedRoutesRegistry- %s: PebbleInteractionInitiated: BundleID cannot be nil!"
+ "-MXAirPlayPredictedRoutesRegistry- %s: PebbleInteractionInitiated: Removing predicted routes for BundleID='%{public}@'"
+ "-MXAirPlayPredictedRoutesRegistry- %s: PebbleInteractionInitiated: Updating predicted routes for BundleID='%{public}@' to [%{public}@]"
+ "-MXAirPlayPredictedRoutesRegistry- %s: bundleIDForPebbleInitiatedRouteUID: routeUID cannot be nil!"
+ "-MXAirPlayPredictedRoutesRegistry- %s: discoveryTxtRecordForBundleID: BundleID cannot be nil!"
+ "-MXAirPlayPredictedRoutesRegistry- %s: isVoiceBasedConversationApp: BundleID cannot be nil!"
+ "-MXAirPlayPredictedRoutesRegistry- %s: routeUID is nil or not a string"
+ "-MXAirPlayPredictedRoutesRegistry- %s: setConversationalAppInfoForBundleID: BundleID cannot be nil!"
+ "-MXAirPlayPredictedRouting- %s: Conversational app '%{public}@' has no non-preset predicted routes; not routing via BidirectionalAudio endpoint"
+ "-MXAirPlayPredictedRouting- %s: Deactivating the endpoints on SystemMusic and interrupting its sessions because conversational app '%{public}@' is about to go active"
+ "-MXAirPlayPredictedRouting- %s: Failed to create a BidirectionalAudio endpoint for conversational app '%{public}@'"
+ "-MXAirPlayPredictedRouting- %s: Ignoring connected-ports change: no conversational-app endpoint activation is in progress"
+ "-MXAirPlayPredictedRouting- %s: Not deactivating the endpoints on SystemMusic because they are not the routes of conversational app '%{public}@'; app routeUIDs=%{private}@"
+ "-MXAirPlayPredictedRouting- %s: Predicted routing failed with kFigEndpointError_Dissociated (%d) for endpointName=%{public}@, routeUID=%{public}@ — a dissociated endpoint reached activation, falling back to the local route. See <rdar://154123401>."
+ "-MXAirPlayPredictedRouting- %s: Session '%{public}@' is already active"
+ "-MXAirPlayPredictedRouting- %s: Session '%{public}@' still holds a BidirectionalAudio endpoint; tearing it down first"
+ "-MXAirPlayPredictedRouting- %s: Session '%{public}@' with BundleID='%{public}@' has PebbleInteractionInitiated predicted routes ['%{public}@']"
+ "-MXAirPlayPredictedRouting- %s: Skipping routing to predicted routes because session '%{public}@' isn't a Pebble-initiated conversational app and isn't on SystemMusic routing context"
+ "-MXAirPlayPredictedRouting- %s: Waiting for AirPlay remote input and output ports to connect for conversational app '%{public}@'"
+ "-MXBiomeStreams- %s: Donating Discoverability.Signals event '%{public}@' (context %{public}@)"
+ "-MXBiomeStreams- %s: donateDiscoverabilitySignal called with nil/empty contentIdentifier"
+ "-MXCoreSessionSecureCommon- %s: Client %{public}@ setting PrefersAggressiveEchoCancellation to %{BOOL}u"
+ "-MXCustomEndpointCache- %s: Cleared cached endpoints for uninstalled protocol '%{public}@'"
+ "-MXCustomEndpointCache- %s: No cached endpoints found for protocol '%{public}@'"
+ "-MXMusicVADPlaybackTracker- %s: MusicVAD was created, starting to track apps playing to it"
+ "-MXMusicVADPlaybackTracker- %s: MusicVAD was destroyed without a tracked lifetime, skipping playback summary"
+ "-MXMusicVADPlaybackTracker- %s: Sending playback summary: %{public}@"
+ "-MXMusicVADPlaybackTracker- %s: Session '%{public}@' playing to MusicVAD on behalf of %{public}@ after %{public}@; multiple apps played during this AirPlay session"
+ "-MXMusicVADPlaybackTracker- %s: Session '%{public}@' playing to MusicVAD on behalf of %{public}@, the first app to play during this AirPlay session"
+ "-MXRoutingPrewarming- %s: Called. predictedRoutesUUIDs: %{public}@ forBundleID: %{public}@. prewarmedRoutesUUIDs: %{public}@ prewarmedBundleID: %{public}@"
+ "-MXRoutingPrewarming- %s: Cancelling prewarming once we get the channel back."
+ "-MXRoutingPrewarming- %s: Found predicted routes: %{public}@ for bundleID: %{public}@."
+ "-MXRoutingPrewarming- %s: Got the channel back. Closing it because something interupted prewarming."
+ "-MXRoutingPrewarming- %s: No predicted routes found for bundleID %{public}@."
+ "-MXRoutingPrewarming- %s: Not doing anything because the controller's routingContextUUID doesn't match the session's routingContextUUID."
+ "-MXRoutingPrewarming- %s: Predicted routes didn't change. State remains unmodified."
+ "-MXRoutingPrewarming- %s: Predicted routes were cleared. Cancelling prewarming."
+ "-MXRoutingPrewarming- %s: Prewarming finished got channel (%p). prewarmingState %ld"
+ "-MXRoutingPrewarming- %s: Resetting state to idle"
+ "-MXRoutingPrewarming- %s: There was an error while prewarming. Resetting state to idle."
+ "-MXSessionContext- %s: Client '%{public}@' is not added to active session list as it is the CarSession reclaiming mainAudio for '%{public}@' AirPlay Video playback"
+ "-MXSessionManagerDuckingUtilities- %s: [%p] '%{public}@' currentVolume = %.4f (%.2f dB); defaultDuckToLevelDB = %.4f, recomputedDuckToLevelDB = %.4f, setByClient = %{public}@; recomputedDuckVolume = %.4f"
+ "-MXSessionManagerDuckingUtilities- %s: [%p] '%{public}@' currentVolume = %.4f (%.2f dB); duckToLevelDB = %.4f; recomputedDuckVolume = %.4f"
+ "-MXSessionManagerUtilities- %s: Conversational-app session '%{public}@' exists"
+ "-MXSessionManagerUtilities- %s: INTERRUPTING conversational app session '%{public}@' because %{public}@"
+ "-MXSessionManagerUtilities- %s: INTERRUPTING non-conversational app session '%{public}@' because %{public}@"
+ "-MXSessionManagerUtilities- %s: Interruptor '%{public}@' and victim '%{public}@' can coexist due to SharePlay rules."
+ "-MXSessionManagerUtilities- %s: Resumption context diverged, but no interruptor session found"
+ "-MXSessionManagerUtilities- %s: Skipping volume sync for %{public}@ because user has changed the volume on this personal audio route"
+ "-MXSessionManagerUtilities- %s: VoiceOver: vsyl is on the same physical device as vdef; moving vsyl as secondary entry for VoiceOver destinations so it routes to vdef for real hardware volume"
+ "-MXSysdiagnoseVolumeLogging- %s: \t \t \t -> %{public}@%{public}@"
+ "-MXSysdiagnoseVolumeLogging- %s: \t \t Category = %{public}@ (%ld operations)"
+ "-MXSysdiagnoseVolumeLogging- %s: \t Route [%ld] = %{public}@"
+ "-MXSysdiagnoseVolumeLogging- %s: \t Route [%ld] = %{public}@ (untouched for over %ld days, newest operation only)"
+ "-MXSysdiagnoseVolumeLogging- %s: === Volume Operations Cache Dump ==="
+ "-MXSysdiagnoseVolumeLogging- %s: No volume operations cached"
+ "-MXSysdiagnoseVolumeLogging- %s: Total routes cached: %ld"
+ "-MXSystemController- %s: Client %{public}@/%d does not have entitlement to subscribe to %{public}@"
+ "-MXSystemMediaCasting- %s: <%{public}@> extension did not respond to '%{public}@': %{public}@"
+ "-MXSystemMediaCasting- %s: <%{public}@> terminating unresponsive extension after '%{public}@' timed out"
+ "-MXSystemMediaCasting- %s: No extension connection available for '%{public}@'; failing the request"
+ "-MXSystemMediaCastingController_Client- %s: No pending handler for requestID %llu"
+ "-MXSystemMediaCastingController_Server- %s: Ignoring StopApplication from non-active casting client; leaving the active app running."
+ "-MXSystemMediaCastingController_Server- %s: No active casting client; dropping media-source update."
+ "-MXSystemMediaCastingController_Server- %s: No active casting client; dropping received data."
+ "-MXSystemMediaCastingController_Server- %s: Sent media-source update to active casting client."
+ "-MXSystemMediaCastingController_Server- %s: Sent received data to active casting client."
+ "-MXSystemMediaCastingController_Server- %s: err %d when making DidReceiveMediaSourceUpdate message, %llu"
+ "-MXSystemMediaCastingController_Server- %s: err %d when making ReportDataReceived message, %llu"
+ "-MXSystemSounds-"
+ "-MXSystemSounds- %s: JBL Sound will not play to System Local VAD, returning 1.0 to SSS (volume for this sound is applied on the VAD itself, not in software)"
+ "-MXSystemSounds- %s: Recomputed volume for SSID = %d is silent on output VAD: %{public}@"
+ "-MXSystemSounds- %s: SSID = %d with systemSoundCategory = %{public}@ re-queried: OutVolume = %f for output VAD: %{public}@"
+ "-MXSystemSounds- %s: VoiceOver SystemSounds: vsyl is on the same physical device as vdef; moving vsyl as secondary entry for VoiceOver destinations so it routes to vdef for real hardware volume"
+ "-MXSystemSounds- %s: VoiceOver system sound %{public}@ is playing to Siri output VAD while Siri is inactive; using Audio/Video volume %1.3f"
+ "-MXSystemSounds- %s: Volume re-query for SSID = %d by PID = %d; recalculating volume for the current output VAD only, not starting a new sound"
+ "-MXSystemSounds- %s: pOutBehavior is NULL"
+ "-MXVolumeClient_Common- %s: Conversational session duplex speech output and input ports are present, not posting volume notification to AVVolumeClients"
+ "-MXVolumeManager- %s: Current Media Volume is %f, will try and update it."
+ "-MXVolumeManager- %s: Not starting the timer because timer is already running = %{public}@ or someSessionIsPlaying = %{BOOL}u"
+ "-MXVolumeManager- %s: Setting resting volume to %f on route = %{public}@~%{public}@~%{public}@ "
+ "-MXVolumeManager- %s: Starting resting media volume timer. Duration = %llu"
+ "-MXVolumeManager- %s: Stopping resting media volume timer now."
+ "-MXVolumeManager- %s: Stopping timer because '%{public}@'."
+ "-MXVolumeManager- %s: Stopping timer because of reason = %{public}@"
+ "-MXVolumeManager- %s: Stopping timer because timer expired. Updating resting media volumes (if needed)"
+ "-MXVolumeManager- %s: This is a bug, we should never come here. Please file a bug for MediaExperience Session | All."
+ "-MXVolumeManager- %s: Timer fired. Updating resting media volumes (if needed)."
+ "-MX_FeatureFlags- %s: MediaExperience/AdditiveRoutingSessionFormat feature is %{public}@"
+ "-MX_FeatureFlags- %s: MediaExperience/BundleIDPredictedRouting feature is %{public}s"
+ "-MX_FeatureFlags- %s: PebblePlay/ConversationalApps feature is %{public}s"
+ "-MX_FeatureFlags- %s: Topology Prewarming feature is %{public}s"
+ "-[MXAirPlayPredictedRoutesRegistry bundleIDForPebbleInitiatedRouteUID:]"
+ "-[MXAirPlayPredictedRoutesRegistry discoveryTxtRecordForBundleID:]"
+ "-[MXAirPlayPredictedRoutesRegistry isVoiceBasedConversationApp:]"
+ "-[MXAirPlayPredictedRoutesRegistry setConversationalAppInfoForBundleID:discoveryTxtRecord:]"
+ "-[MXAirPlayPredictedRouting handleConnectedPortsDidChange]"
+ "-[MXAirPlayPredictedRouting setConversationalAppInfoForBundleID:discoveryTxtRecord:]"
+ "-[MXAirPlayPredictedRouting storeAndActivateBidirectionalAudioEndpoint:session:]"
+ "-[MXBiomeStreams donateDiscoverabilitySignalWithContentIdentifier:context:userInfo:]"
+ "-[MXBiomeStreams donateDiscoverabilitySignalWithContentIdentifier:context:userInfo:]_block_invoke"
+ "-[MXCustomEndpointCache clearCachedEndpointsForProtocol:]"
+ "-[MXMDEExtensionRequest remoteProxyForConnection:]"
+ "-[MXMusicVADPlaybackTracker cachePlaybackStateForMusicVADSession:]"
+ "-[MXMusicVADPlaybackTracker musicVADWasCreated]"
+ "-[MXMusicVADPlaybackTracker musicVADWasDestroyed]"
+ "-[MXMusicVADPlaybackTracker sendPlaybackSummaryWithAppSwitchOccurred:]"
+ "-[MXRoutingPrewarmingController cancelPrewarmingIfNotIdle:]"
+ "-[MXRoutingPrewarmingController cancelPrewarmingIfNotIdle:]_block_invoke"
+ "-[MXRoutingPrewarmingController predictedRoutesDidChange:forBundleID:]"
+ "-[MXRoutingPrewarmingController prewarmFinishedWithChannel:predictedRoutes:]"
+ "-[MXRoutingPrewarmingController sessionDidStartPlaying:shouldMuteSession:]"
+ "-[MXRoutingPrewarmingController sessionRequiresPrewarming:]"
+ "-[MXSessionManager populatePrimaryRouteConfig:routesInfo:systemAudioContextUUID:volumeButtonClientSession:]"
+ "-[MXSessionManager(Utilities) canSessionsCoexistDueToSharePlay:victim:]"
+ "-[MXSessionManager(Utilities) doesAnyOtherConversationalAppSessionExist:]"
+ "-[MXSessionManager(Utilities) interruptActiveNonConversationalAppSessionsWithBundleID:reason:]"
+ "-[MXSessionManager(Utilities) interruptConversationalAppSession:bundleID:skipRemoteDeviceControlNotification:]"
+ "-[MXSystemCastingExtensionInstance noteUnresponsiveExtensionForOperation:error:]"
+ "-[MXSystemCastingExtensionInstance sendVolumeRequestForOperation:completionHandler:send:]_block_invoke_2"
+ "-[MXSystemMediaCastingController_Client handleAsyncResult:]"
+ "-[MXVolumeManager(RestingMediaVolume) startRestingMediaVolumeTimer]"
+ "-[MXVolumeManager(RestingMediaVolume) startRestingMediaVolumeTimer]_block_invoke"
+ "-[MXVolumeManager(RestingMediaVolume) stopRestingMediaVolumeTimer:]"
+ "-[MXVolumeManager(RestingMediaVolume) updateMediaVolume:updateHigherThreshold:]"
+ "-stark mode- %s: Calling send command for stark modes changed, dictionary %{public}@"
+ "-stark mode- %s: CarPlay video fade decision: targets=%{public}s duration=%f supported=%{BOOL}u -> %{public}s"
+ "-stark mode- %s: Clamping head-unit fade duration %f to %f"
+ "-stark mode- %s: Dropping Shell fade reason: not valid UTF-8"
+ "-stark mode- %s: Extended mode change queue hold to %.3f s: a second video crossfade engaged while one was already held (targets=%{public}s)"
+ "-stark mode- %s: Failed to send videoPlaybackFadeOut trigger to head unit, err=%d"
+ "-stark mode- %s: Finalizing FigStarkModeController for client with PID %d"
+ "-stark mode- %s: Held mode change queue for %.3f s video crossfade (targets=%{public}s)"
+ "-stark mode- %s: Ignoring negative head-unit fade duration %f"
+ "-stark mode- %s: Ignoring non-finite head-unit fade duration %f"
+ "-stark mode- %s: List of borrowers = %{public}@"
+ "-stark mode- %s: Mode change request (async) waited %.3f s to be scheduled (video crossfade or queue contention): %{public}s"
+ "-stark mode- %s: Mode change request waited %.3f s to be scheduled (video crossfade or queue contention): %{public}s"
+ "-stark mode- %s: Posted CarPlayScreenFade%{public}s notification to the Shell with duration:%f"
+ "-stark mode- %s: Posting state changed for token %p"
+ "-stark mode- %s: Released mode change queue during teardown: torn down mid video crossfade"
+ "-stark mode- %s: Released mode change queue: video crossfade window complete"
+ "-stark mode- %s: Returned with err=%d"
+ "-stark mode- %s: Sent videoPlaybackFadeOut trigger to head unit"
+ "-stark mode- %s: Skipping deferred (faded) modesChanged broadcast: superseded by a newer mode change"
+ "-stark mode- %s: Unexpected error: No session active over CarPlay Video"
+ "-stark mode- %s: called"
+ "-stark mode- %s: carPlayEndpoint is NULL"
+ "-stark mode- %s: carPlayEndpoint is NULL; cannot send videoPlaybackFadeOut trigger"
+ "-stark mode- %s: carPlayEndpoint or currentExtendedEndpoint is NULL"
+ "-stark mode- %s: controller is NULL"
+ "20:37:55"
+ "<no reason>"
+ "AVSystemController"
+ "AdditiveRoutingSessionFormat"
+ "AirPlay remote wireless input and output ports are connected"
+ "AirPlayBidirectionalAudio"
+ "AppSwitchOccurredDuringAirPlay"
+ "BDAGetEndpointManager"
+ "BMDiscoverabilitySignals"
+ "BidirectionalAudio"
+ "BidirectionalAudio endpoint failed"
+ "BundleIDPredictedRouting"
+ "CMSMNotificationUtility_PostMatchRingtoneVolumeToggleDidChange"
+ "CMSMVAUtility_CopyWirelessPortsSupportingMultipleConnections"
+ "CMSMVAUtility_CreateMusicVADIfNeeded_block_invoke"
+ "CMSMVAUtility_IsAnyRouteBTManagedAndInEar"
+ "CMSMVAUtility_SetPrefersAggressiveEchoCancellation"
+ "CMSUtility_IsSessionAllowedToInterruptCurrentlyAirPlayingNowPlayingSession"
+ "CMSessionManager_Utilities"
+ "CarPlay video route to car"
+ "CarPlay video route to phone"
+ "CarPlayScreenBeginFadeIn"
+ "CarPlayScreenBeginFadeOut"
+ "CarPlayScreenFadeDurationInSeconds"
+ "CarPlayScreenFadeReason"
+ "Categories"
+ "ConversationalApps"
+ "DiscoveryTxtRecord"
+ "ENGAGED"
+ "EndInterruptionLikelyToBeResumable"
+ "EndpointSubType_HomeAccessory"
+ "EndpointType_BidirectionalAudio"
+ "Extension was unresponsive to a request"
+ "FigRoutingManagerActivateBidirectionalAudioEndpoint"
+ "FigRoutingManagerAddEndpointToAggregate"
+ "FigRoutingManagerCreateBidirectionalAudioEndpoint"
+ "FigRoutingManagerDeactivateAndDestroyBidirectionalAudioEndpoint"
+ "FigRoutingManager_ClearPendingAddsForContext"
+ "FigRoutingManager_ExecutePendingAddsForContext"
+ "FigStarkModeSanitizeVideoFadeDuration"
+ "HomeAccessory"
+ "HomeDeviceCriticalAlert"
+ "In"
+ "IsAirPlayOdeonSetupSession"
+ "IsVoiceBasedConversationApp"
+ "ItsAHomeAccessory ="
+ "LastUsed"
+ "MXAirPlayPredictedRoutesRegistry.m"
+ "MXRoutingPrewarming.m"
+ "MXVolume"
+ "MXVolumeOperations"
+ "MX_FeatureFlags_IsAdditiveRoutingSessionFormatEnabled_block_invoke"
+ "MX_FeatureFlags_IsBundleIDPredictedRoutingEnabled_block_invoke"
+ "MX_FeatureFlags_IsConversationalAppsEnabled_block_invoke"
+ "MX_FeatureFlags_IsTopologyPrewarmingEnabled_block_invoke"
+ "MatchRingtoneVolumeToggleDidChange"
+ "MeterClient_HP"
+ "MeterClient_LP"
+ "Nov 17 2026"
+ "Out"
+ "OutputVAD"
+ "PebblePlay"
+ "Perception"
+ "Predicted routes were removed"
+ "PrefersAggressiveEchoCancellation"
+ "RemoteDeviceControlIsAllowedDidChange"
+ "RequestID"
+ "Result"
+ "RouteChanged"
+ "SKIPPED"
+ "SessionActuallyPlayingAudio"
+ "SharePlayCallFollowsMedia"
+ "SharePlayMediaFollowsCall"
+ "SharedDSP"
+ "TIMED OUT waiting for discovery (endpoints may have changed underneath us)"
+ "TopologyPrewarming"
+ "UNKNOWN(%d)"
+ "VADVolumeChange"
+ "VideoPlaybackOverlayBannerPressed"
+ "VideoPlayback_PlayerEvent"
+ "VolumeChanged"
+ "VolumeRequeryOnly"
+ "activateDevice"
+ "aggregate"
+ "callback"
+ "clientOptions"
+ "cmsDeactivateAndDestroyBidirectionalAudioEndpointIfNeeded"
+ "cmsmCopySystemSoundVolumeBehaviorForCurrentVAD"
+ "cmsmCopySystemSoundVolumeBehaviorForCurrentVAD_block_invoke"
+ "cmsmGetMaxVoiceOverVolumeOnVADUID"
+ "com.apple.MediaExperience.MusicVAD.SessionPlaybackSummary"
+ "com.apple.MediaExperience.matchRingtoneVolumeDisabled"
+ "com.apple.MediaExperience.sysdiagnoseVolumeLogging"
+ "com.apple.mediaexperience.SystemCastingExtension"
+ "com.apple.private.mediaexperience.queryrecordingclients.allow"
+ "com.apple.private.mediaexperience.remoteDeviceControlByConversationApp.allow"
+ "conversational session"
+ "deactivateDevice"
+ "decreaseVolume"
+ "en_US_POSIX"
+ "endpoint"
+ "fsm_beginVideoCrossfadeForScreenTransition"
+ "fsm_beginVideoCrossfadeForScreenTransition_block_invoke"
+ "fsm_copyShellFadeReason"
+ "fsm_postCarPlayShellFadeNotification"
+ "fsm_requestResourceModeChangeUnborrow"
+ "fsm_sendVideoFadeOutTriggerToHeadUnit"
+ "fsm_stateFinalize"
+ "fsmcontroller_RequestModeChangeAsync_block_invoke"
+ "fsmcontroller_RequestModeChange_block_invoke"
+ "getVolume"
+ "headUnitFadeOut"
+ "headUnitFadeOut+shellFadeIn"
+ "increaseVolume"
+ "internalOptions"
+ "is not"
+ "isAirPlayOdeonSetupSession ="
+ "it was marked as a conversational app"
+ "mediaSourceData"
+ "mxsvlDumpOperations"
+ "prefersAggressiveEchoCancellation ="
+ "restingVolumeTimerDuration"
+ "route changed away from AirPlay bidirectional audio"
+ "routingManager_queuePendingAddForContext"
+ "sendData"
+ "setVolume"
+ "shellFadeOut"
+ "signalled by discovery"
+ "startApplication"
+ "v16@?0@\"MXRoutingPrewarmingChannel\"8"
+ "v24@?0@\"<MediaDeviceServerInterface>\"8@?<v@?@\"NSDictionary\">16"
+ "v24@?0@\"NSError\"8@\"NSDictionary\"16"
+ "vaemSetConversationalSessionInputPortID"
+ "vaemSetConversationalSessionOutputPortID"
+ "videoPlaybackFadeOut"
+ "volumeOperations"
+ "yyyy-MM-dd HH:mm:ss"
- "-CMSUtilities- %s: Client '%{public}@' is in the background and isn't allowed to start recording clientPID=%{public}@ hasEntitlementToStartRecordingInTheBackground=%{BOOL}u clientPriority=%{public}@} doesInterAppAudio=%{BOOL}u sessionIsResumingRecordingAfterInterruption=%{BOOL}u sessionIsWithinGracePeriodAfterStoppedInBackground=%{BOOL}u sessionAllowedToStartRecordingTemporarily=%{BOOL}u"
- "-CMSessionMgr- %s: Could not find BT A2DP Port from portsArray. PortsArray = %{public}@"
- "-CMVAEndptMgr- %s: AudioObjectGetPropertyData(kAudioDevicePropertyVolumeDecibelsToScalar) failed with err = %d = %{public}.4s"
- "-FigEndpointUIAgentHelper- %s: Setting new endpointUIAgent (%p) old (%p) "
- "-MXAirPlayPredictedRoutesRegistry- %s: routeUID is nil"
- "-MXSessionManagerDuckingUtilities- %s: [%p] '%{public}@' currentVolume = %.4f; defaultDuckToLevelDB = %.4f, recomputedDuckToLevelDB = %.4f, setByClient = %{public}@; duckToLevelLinear = %.4f; recomputedDuckVolume = %.4f"
- "-MXSessionManagerDuckingUtilities- %s: [%p] '%{public}@' currentVolume = %.4f; duckToLevelDB = %.4f, duckToLevelLinear = %.4f; recomputedDuckVolume = %.4f"
- "-MXSessionManagerUtilities- %s: Resumption context diverged by interruptor but no interruptor session found"
- "-MXSystemMediaCastingController_Server- %s: Sent message to connection."
- "-MXSystemMediaCastingController_Server- %s: Timeout waiting for completion handler"
- "-MXSystemMediaCastingController_Server- %s: Timeout waiting for sendData completion handler"
- "-MXSystemSounds- %s: JBL Sound will not play to System Local VAD, returning 1.0 to SSS"
- "-[MXSystemCastingExtensionInstance decreaseVolumeByCount:forDevice:completionHandler:]_block_invoke"
- "-[MXSystemCastingExtensionInstance getVolumeForDevice:completionHandler:]_block_invoke"
- "-[MXSystemCastingExtensionInstance increaseVolumeByCount:forDevice:completionHandler:]_block_invoke"
- "-[MXSystemCastingExtensionInstance setVolume:forDevice:completionHandler:]_block_invoke"
- "15:48:22"
- "Aug  8 2026"
- "CMSystemSoundMgrGetMaxVoiceOverVolumeOnSystemLocalVAD"
- "FigRoutingContextUtilities_CopyPredictedEndpoints"
- "SemaphoreTimedOut"
- "Send data operation failed"
- "dataLength"
- "result"
- "success"
- "vaemConvertToScalarInVAD"
```
