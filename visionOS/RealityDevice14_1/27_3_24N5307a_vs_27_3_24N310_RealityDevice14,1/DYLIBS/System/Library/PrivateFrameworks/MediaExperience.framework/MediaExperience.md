## MediaExperience

> `/System/Library/PrivateFrameworks/MediaExperience.framework/MediaExperience`

```diff

 390.9.1.0.0
-  __TEXT.__text: 0x20a8dc
+  __TEXT.__text: 0x20f08c
   __TEXT.__delay_helper: 0xdc
   __TEXT.__lazy_helpers: 0xa8
-  __TEXT.__objc_methlist: 0x706c
-  __TEXT.__cstring: 0x33d49
-  __TEXT.__const: 0x1da0
-  __TEXT.__gcc_except_tab: 0x39d0
-  __TEXT.__oslogstring: 0x45f83
+  __TEXT.__objc_methlist: 0x717c
+  __TEXT.__cstring: 0x343ea
+  __TEXT.__const: 0x1dd0
+  __TEXT.__gcc_except_tab: 0x3ad4
+  __TEXT.__oslogstring: 0x4753e
   __TEXT.__dlopen_cstrs: 0x6db
-  __TEXT.__unwind_info: 0x4f60
+  __TEXT.__unwind_info: 0x4fb8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x5a30
+  __DATA_CONST.__const: 0x5a60
   __DATA_CONST.__objc_classlist: 0x240
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x38
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x4760
+  __DATA_CONST.__objc_selrefs: 0x4810
   __DATA_CONST.__objc_superrefs: 0x218
   __DATA_CONST.__objc_arraydata: 0x10
-  __DATA_CONST.__got: 0xb78
-  __AUTH_CONST.__const: 0x5600
-  __AUTH_CONST.__cfstring: 0x1ac60
-  __AUTH_CONST.__objc_const: 0xa688
+  __DATA_CONST.__got: 0xb80
+  __AUTH_CONST.__const: 0x5650
+  __AUTH_CONST.__cfstring: 0x1adc0
+  __AUTH_CONST.__objc_const: 0xa768
   __AUTH_CONST.__weak_auth_got: 0x18
   __AUTH_CONST.__lazy_load_got: 0x8
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__objc_intobj: 0x198
   __AUTH_CONST.__objc_floatobj: 0x10
-  __AUTH_CONST.__auth_got: 0x1000
+  __AUTH_CONST.__auth_got: 0x1010
   __AUTH.__objc_data: 0xc30
   __AUTH.__data: 0x8
-  __DATA.__objc_ivar: 0xa4c
-  __DATA.__data: 0x1040
-  __DATA.__bss: 0x1280
+  __DATA.__objc_ivar: 0xa60
+  __DATA.__data: 0x1050
+  __DATA.__bss: 0x12b0
   __DATA.__common: 0x4d0
   __DATA_DIRTY.__objc_data: 0xa50
-  __DATA_DIRTY.__data: 0x5a8
+  __DATA_DIRTY.__data: 0x5c8
   __DATA_DIRTY.__bss: 0xc70
   __DATA_DIRTY.__common: 0x60
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox

   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 9096
-  Symbols:   12294
-  CStrings:  8994
+  Functions: 9154
+  Symbols:   12351
+  CStrings:  9079
 
Symbols:
+ -[MXAirPlayPredictedRoutesRegistry bundleIDForPebbleInitiatedRouteUID:]
+ -[MXAirPlayPredictedRoutesRegistry discoveryTxtRecordForBundleID:]
+ -[MXAirPlayPredictedRoutesRegistry isVoiceBasedConversationApp:]
+ -[MXAirPlayPredictedRoutesRegistry setConversationalAppInfoForBundleID:discoveryTxtRecord:]
+ -[MXAirPlayPredictedRouting handleConnectedPortsDidChange]
+ -[MXAirPlayPredictedRouting isVoiceBasedConversationAppForRouteUID:]
+ -[MXAirPlayPredictedRouting sessionIsPebbleInitiatedVoiceBasedConversationApp:]
+ -[MXAirPlayPredictedRouting setConversationalAppInfoForBundleID:discoveryTxtRecord:]
+ -[MXAirPlayPredictedRouting storeAndActivateBidirectionalAudioEndpoint:session:]
+ -[MXCoreSession bidirectionalAudioEndpoint]
+ -[MXCoreSession isConversationalAppWithConnectedRemoteAudioPorts]
+ -[MXCoreSession isConversationalApp]
+ -[MXCoreSession setBidirectionalAudioEndpoint:]
+ -[MXCoreSession setIsConversationalApp:]
+ -[MXCoreSession setSkipRemoteDeviceControlIsAllowedDidChangeOnInterruption:]
+ -[MXCoreSession skipRemoteDeviceControlIsAllowedDidChangeOnInterruption]
+ -[MXSessionManager(Utilities) doesAnyOtherConversationalAppSessionExist:]
+ -[MXSessionManager(Utilities) interruptActiveNonConversationalAppSessionsWithBundleID:reason:]
+ -[MXSessionManager(Utilities) interruptConversationalAppSession:bundleID:skipRemoteDeviceControlNotification:]
+ -[MXSessionManager(Utilities) postRemoteDeviceControlIsAllowedDidChange:]
+ -[MXSystemController hasEntitlementForRemoteDeviceControlByConversationApp]
+ -[MXSystemController setHasEntitlementForRemoteDeviceControlByConversationApp:]
+ GCC_except_table115
+ GCC_except_table119
+ GCC_except_table123
+ GCC_except_table129
+ GCC_except_table153
+ GCC_except_table154
+ GCC_except_table66
+ GCC_except_table749
+ GCC_except_table86
+ _CFDataGetLength
+ _FigRoutingManagerActivateBidirectionalAudioEndpoint
+ _FigRoutingManagerCreateBidirectionalAudioEndpoint
+ _FigRoutingManagerDeactivateAndDestroyBidirectionalAudioEndpoint
+ _MX_FeatureFlags_IsConversationalAppsEnabled
+ _MX_FeatureFlags_IsConversationalAppsEnabled.isConversationalAppsEnabled
+ _MX_FeatureFlags_IsConversationalAppsEnabled.onceToken
+ _OBJC_CLASS_$_NSPropertyListSerialization
+ _OBJC_IVAR_$_MXAirPlayPredictedRouting.mExpectingConversationalPortsConnection
+ _OBJC_IVAR_$_MXCoreSession._bidirectionalAudioEndpoint
+ _OBJC_IVAR_$_MXCoreSession._isConversationalApp
+ _OBJC_IVAR_$_MXCoreSession._skipRemoteDeviceControlIsAllowedDidChangeOnInterruption
+ _OBJC_IVAR_$_MXSystemController._hasEntitlementForRemoteDeviceControlByConversationApp
+ _TEMP_kFigEndpointFeature_BidirectionalAudio
+ _TEMP_kFigEndpointManagerType_BidirectionalAudio
+ _TEMP_kFigEndpointType_BidirectionalAudio
+ ___62-[MXAirPlayPredictedRoutesRegistry setRoutes:origin:bundleID:]_block_invoke
+ ___72-[MXAirPlayPredictedRouting waitUntilNonPresetPredictedRoutesAreRouted:]_block_invoke
+ ___84-[MXAirPlayPredictedRouting setConversationalAppInfoForBundleID:discoveryTxtRecord:]_block_invoke
+ ___MX_FeatureFlags_IsConversationalAppsEnabled_block_invoke
+ ___block_descriptor_56_e8_32o40o_e5_v8?0l
+ ___getBDAGetEndpointManagerSymbolLoc_block_invoke
+ _cmsDeactivateAndDestroyBidirectionalAudioEndpointIfNeeded
+ _getBDAGetEndpointManagerSymbolLoc.ptr
+ _kFigRoutingContextXPCMsgParam_PredictedRouteDescriptorsOptions_DiscoveryTxtRecord
+ _kFigRoutingContextXPCMsgParam_PredictedRouteDescriptorsOptions_IsVoiceBasedConversationApp
+ _kVirtualAudioPlugInRouteConfigurationConversationalSessionKey_CFString
+ _objc_terminate
+ _postRemoteDeviceControlIsAllowedDidChange:.sLastNotifiedRemoteDeviceControlDisallowedReason
+ _routingManager_endpointIsBidirectionalAudio
+ _vaemGetConversationalSessionInputPortID
+ _vaemGetConversationalSessionOutputPortID
+ _vaemSetConversationalSessionInputPortID
+ _vaemSetConversationalSessionOutputPortID
- GCC_except_table114
- GCC_except_table121
- GCC_except_table126
- GCC_except_table149
- GCC_except_table150
- GCC_except_table175
- GCC_except_table748
- GCC_except_table84
CStrings:
+ "-CMSUtilities- %s: '%{public}@' will interrupt '%{public}@' because one of them is a conversational app and the other is routed to the default VAD"
+ "-CMSUtilities- %s: Client '%{public}@' is in the background and isn't allowed to start recording clientPID=%{public}@ hasEntitlementToStartRecordingInTheBackground=%{BOOL}u clientPriority=%{public}@} doesInterAppAudio=%{BOOL}u sessionIsResumingRecordingAfterInterruption=%{BOOL}u sessionIsWithinGracePeriodAfterStoppedInBackground=%{BOOL}u sessionAllowedToStartRecordingTemporarily=%{BOOL}u sessionIsConversationalApp=%{BOOL}u"
+ "-CMSessionMgr- %s: '%{public}@' will stop others because a conversational app is involved: isConversationalApp=%{BOOL}u"
+ "-CMSessionMgr- %s: Active conversational app '%{public}@' changed its category to '%{public}@', which is not PlayAndRecord; interrupting it"
+ "-CMSessionMgr- %s: Allow session '%{public}@' activation because it has PebbleInteraction predicted routes and is a conversational app"
+ "-CMSessionMgr- %s: Conversational app '%{public}@' deactivated; deactivating and destroying bidirectional endpoint"
+ "-CMSessionMgr- %s: Disallow session '%{public}@' activation because it has PebbleInteraction predicted routes and it is NOT eligible to become the NowPlayingApp and is not a conversational app"
+ "-CMVAEndptMgr- %s: Caching conversational session input port %u"
+ "-CMVAEndptMgr- %s: Caching conversational session output port %u"
+ "-CMVAEndptMgr- %s: Conversational session input port %u disconnected; clearing cached port"
+ "-CMVAEndptMgr- %s: Conversational session output port %u disconnected; clearing cached port"
+ "-CMVAEndptMgr- %s: Forwarding routeConfiguration to VA because of: conversationalSessionKey"
+ "-CMVAEndptMgr- %s: Overwriting cached conversational session input port '%u' with '%u'"
+ "-CMVAEndptMgr- %s: Overwriting cached conversational session output port '%u' with '%u'"
+ "-CMVAEndptMgr- %s: conversationalSessionKey = '%{public}s'\n"
+ "-CMVAEndptUtl- %s: Not auto routing remote input or output portType"
+ "-FigRoutingManager- %s: MediaExperience created BidirectionalAudioEndpointManager (%p)"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Activated BidirectionalAudio endpoint"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: BidirectionalAudio endpoint failed - delegate error: %d"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Completion callback received for Bidirectional Audio endpoint"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Created BidirectionalAudio endpoint for bundleID='%{public}@'"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Creating BidirectionalAudio endpoint for bundleID='%{public}@', discoveryTxtRecord %{public}s"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Deactivating BidirectionalAudio endpoint"
+ "-FigRoutingManager_iOSEndpointHelpers- %s: Destroyed BidirectionalAudio endpoint that was never activated"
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
+ "-MXAirPlayPredictedRouting- %s: Waiting for AirPlay remote input and output ports to connect for conversational app '%{public}@'"
+ "-MXSessionManagerUtilities- %s: Conversational-app session '%{public}@' exists"
+ "-MXSessionManagerUtilities- %s: INTERRUPTING conversational app session '%{public}@' because %{public}@"
+ "-MXSessionManagerUtilities- %s: INTERRUPTING non-conversational app session '%{public}@' because %{public}@"
+ "-MX_FeatureFlags- %s: PebblePlay/ConversationalApps feature is %{public}s"
+ "-[MXAirPlayPredictedRoutesRegistry bundleIDForPebbleInitiatedRouteUID:]"
+ "-[MXAirPlayPredictedRoutesRegistry discoveryTxtRecordForBundleID:]"
+ "-[MXAirPlayPredictedRoutesRegistry isVoiceBasedConversationApp:]"
+ "-[MXAirPlayPredictedRoutesRegistry setConversationalAppInfoForBundleID:discoveryTxtRecord:]"
+ "-[MXAirPlayPredictedRouting handleConnectedPortsDidChange]"
+ "-[MXAirPlayPredictedRouting setConversationalAppInfoForBundleID:discoveryTxtRecord:]"
+ "-[MXAirPlayPredictedRouting storeAndActivateBidirectionalAudioEndpoint:session:]"
+ "-[MXSessionManager(Utilities) doesAnyOtherConversationalAppSessionExist:]"
+ "-[MXSessionManager(Utilities) interruptActiveNonConversationalAppSessionsWithBundleID:reason:]"
+ "-[MXSessionManager(Utilities) interruptConversationalAppSession:bundleID:skipRemoteDeviceControlNotification:]"
+ "17:33:57"
+ "AirPlay remote wireless input and output ports are connected"
+ "AirPlayBidirectionalAudio"
+ "BDAGetEndpointManager"
+ "BidirectionalAudio"
+ "BidirectionalAudio endpoint failed"
+ "ConversationalApps"
+ "DiscoveryTxtRecord"
+ "EndpointType_BidirectionalAudio"
+ "FigRoutingManagerActivateBidirectionalAudioEndpoint"
+ "FigRoutingManagerCreateBidirectionalAudioEndpoint"
+ "FigRoutingManagerDeactivateAndDestroyBidirectionalAudioEndpoint"
+ "IsVoiceBasedConversationApp"
+ "MXAirPlayPredictedRoutesRegistry.m"
+ "MX_FeatureFlags_IsConversationalAppsEnabled_block_invoke"
+ "Nov  9 2026"
+ "PebblePlay"
+ "Predicted routes were removed"
+ "cmsDeactivateAndDestroyBidirectionalAudioEndpointIfNeeded"
+ "com.apple.private.mediaexperience.remoteDeviceControlByConversationApp.allow"
+ "conversational session"
+ "is not"
+ "it was marked as a conversational app"
+ "route changed away from AirPlay bidirectional audio"
+ "vaemSetConversationalSessionInputPortID"
+ "vaemSetConversationalSessionOutputPortID"
+ "\xf0\xf0\xf0\xf0\xf0!"
- "-CMSUtilities- %s: Client '%{public}@' is in the background and isn't allowed to start recording clientPID=%{public}@ hasEntitlementToStartRecordingInTheBackground=%{BOOL}u clientPriority=%{public}@} doesInterAppAudio=%{BOOL}u sessionIsResumingRecordingAfterInterruption=%{BOOL}u sessionIsWithinGracePeriodAfterStoppedInBackground=%{BOOL}u sessionAllowedToStartRecordingTemporarily=%{BOOL}u"
- "-CMSessionMgr- %s: Disallow session '%{public}@' activation because it has PebbleInteraction predicted routes and it is NOT eligible to become the NowPlayingApp"
- "18:58:31"
- "Nov 17 2026"
```
