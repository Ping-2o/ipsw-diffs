## CarKit

> `/System/Library/PrivateFrameworks/CarKit.framework/CarKit`

```diff

-799.3.0.0.0
-  __TEXT.__text: 0x61d2c
-  __TEXT.__delay_stubs: 0x40
-  __TEXT.__delay_helper: 0xa4
-  __TEXT.__objc_methlist: 0x6354
-  __TEXT.__const: 0x558
-  __TEXT.__gcc_except_tab: 0x9f8
-  __TEXT.__oslogstring: 0x6ae6
-  __TEXT.__cstring: 0x5a9d
+808.9.1.0.0
+  __TEXT.__text: 0x6421c
+  __TEXT.__objc_methlist: 0x65e4
+  __TEXT.__const: 0x568
+  __TEXT.__gcc_except_tab: 0xa44
+  __TEXT.__oslogstring: 0x6e16
+  __TEXT.__cstring: 0x5cdd
   __TEXT.__dlopen_cstrs: 0x15e
   __TEXT.__constg_swiftt: 0x1a0
-  __TEXT.__swift5_typeref: 0x188
+  __TEXT.__swift5_typeref: 0x17e
   __TEXT.__swift5_fieldmd: 0x94
   __TEXT.__swift5_types: 0x1c
   __TEXT.__swift5_reflstr: 0x88
   __TEXT.__swift5_builtin: 0x50
   __TEXT.__swift5_assocty: 0x30
   __TEXT.__swift5_proto: 0x10
-  __TEXT.__unwind_info: 0x1be0
+  __TEXT.__unwind_info: 0x1c80
   __TEXT.__eh_frame: 0x80
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2040
-  __DATA_CONST.__objc_classlist: 0x278
+  __DATA_CONST.__const: 0x20f0
+  __DATA_CONST.__objc_classlist: 0x288
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0x170
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x36f0
+  __DATA_CONST.__objc_selrefs: 0x3880
   __DATA_CONST.__objc_protorefs: 0x108
-  __DATA_CONST.__objc_superrefs: 0x1e0
+  __DATA_CONST.__objc_superrefs: 0x1e8
   __DATA_CONST.__objc_arraydata: 0xc0
-  __DATA_CONST.__got: 0x870
-  __AUTH_CONST.__const: 0x1bb0
-  __AUTH_CONST.__cfstring: 0x5c60
-  __AUTH_CONST.__objc_const: 0x102b8
+  __DATA_CONST.__got: 0x8b0
+  __AUTH_CONST.__const: 0x1bc0
+  __AUTH_CONST.__cfstring: 0x5e60
+  __AUTH_CONST.__objc_const: 0x10750
   __AUTH_CONST.__objc_intobj: 0x288
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__objc_arrayobj: 0x30
-  __AUTH_CONST.__auth_got: 0xac8
-  __AUTH.__objc_data: 0x1400
-  __AUTH.__data: 0x1b8
-  __DATA.__objc_ivar: 0x72c
-  __DATA.__data: 0x11a0
+  __AUTH_CONST.__auth_got: 0xad0
+  __AUTH.__objc_data: 0x14a0
+  __AUTH.__data: 0x188
+  __DATA.__objc_ivar: 0x758
+  __DATA.__data: 0x1190
   __DATA.__bss: 0x740
   __DATA_DIRTY.__objc_data: 0x640
+  __DATA_DIRTY.__data: 0x30
   __DATA_DIRTY.__bss: 0xc8
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 3044
-  Symbols:   4739
-  CStrings:  1419
+  Functions: 3106
+  Symbols:   4834
+  CStrings:  1453
 
Symbols:
+ +[CARSession _stringForAppearanceMode:]
+ +[CRCarPlayFeatureDenyList _featureDisabledWithIdentifier:inFeatureList:]
+ +[CRCarPlayFeatureDenyList _featureWithName:disabledForiOSVersion:inFeatureList:]
+ +[CRCarPlayFeatureDenyList featureDisabledForIdentifier:]
+ +[CRCarPlayPreferences isAppIntegrationOptionsEnabled]
+ +[CRCarPlayPreferences setAppIntegrationOptionsEnabled:]
+ +[CRVehicleMessagingSupport supportWithHandling:handlingWithAI:]
+ +[CRVehicleVideoSettings _analyticsEntriesFromData:]
+ -[CAROEMPunchThrough backgroundOpacity]
+ -[CARScreenInfo descriptionForScreenType]
+ -[CARSession _pairedVehiclesDidChange:]
+ -[CARSession _videoPlaybackAudioOnlyMode]
+ -[CARSession cachedVehicleHandlesMessages]
+ -[CARSession carPlaySnoopCollectionPath]
+ -[CARSession createRemoteControlSession:channelID:withoutReply:sendAsIs:qualityOfService:streamPriority:sendSocketBufferSize:error:]
+ -[CARSession handleDDPChangeWithAppearance:screenID:]
+ -[CARSession lastPlayingVideoAppBundleId]
+ -[CARSession setCachedVehicleHandlesMessages:]
+ -[CARSession setLastPlayingVideoAppBundleId:]
+ -[CARSession vehicleHandlesMessages]
+ -[CARSessionChannel initWithSession:channelType:channelID:withoutReply:sendAsIs:qualityOfService:streamPriority:sendSocketBufferSize:]
+ -[CARSessionChannel sendSocketBufferSize]
+ -[CARSessionChannelSendContext .cxx_destruct]
+ -[CARSessionChannelSendContext channel]
+ -[CARSessionChannelSendContext setChannel:]
+ -[CARSessionConfiguration appIntegrationOptionsMode]
+ -[CRCarPlayAppDeclaration setUserInterfaceHost:]
+ -[CRCarPlayAppDeclaration userInterfaceHost]
+ -[CRCarPlayAppPolicy setUserInterfaceHost:]
+ -[CRCarPlayAppPolicy userInterfaceHost]
+ -[CRCarPlayCapabilities appIntegrationOptionsMode]
+ -[CRCarPlayCapabilities setAppIntegrationOptionsMode:]
+ -[CRVehicle contactsSyncStatus]
+ -[CRVehicle hasAcceptedVehicleHandlesMessagingWithAIPrompt]
+ -[CRVehicle setContactsSyncStatus:]
+ -[CRVehicle setHasAcceptedVehicleHandlesMessagingWithAIPrompt:]
+ -[CRVehicle setSupportsVehicleHandlesMessaging:]
+ -[CRVehicle setSupportsVehicleHandlesMessagingWithAI:]
+ -[CRVehicle setVehicleHandlesMessagingStatus:]
+ -[CRVehicle setVehicleHandlesMessagingWithAIStatus:]
+ -[CRVehicle setVehicleMessagingSelection:]
+ -[CRVehicle supportsVehicleHandlesMessagingWithAI]
+ -[CRVehicle supportsVehicleHandlesMessaging]
+ -[CRVehicle vehicleHandlesMessagingStatus]
+ -[CRVehicle vehicleHandlesMessagingWithAIStatus]
+ -[CRVehicle vehicleMessagingSelection]
+ -[CRVehicle vehicleMessagingSupport]
+ -[CRVehicleMessagingSupport builtInSelection]
+ -[CRVehicleMessagingSupport description]
+ -[CRVehicleMessagingSupport initWithHandling:handlingWithAI:]
+ -[CRVehicleMessagingSupport isAIOptional]
+ -[CRVehicleMessagingSupport kind]
+ -[CRVehicleMessagingSupport offersAI]
+ -[CRVehicleMessagingSupport offersBuiltIn]
+ -[CRVehicleMessagingSupport selectionForAIPromptAccepted:]
+ -[CRVehicleMessagingSupport supportedSelectionForSelection:]
+ GCC_except_table104
+ GCC_except_table105
+ GCC_except_table109
+ GCC_except_table118
+ GCC_except_table123
+ GCC_except_table126
+ GCC_except_table16
+ GCC_except_table167
+ GCC_except_table191
+ GCC_except_table197
+ GCC_except_table225
+ GCC_except_table40
+ GCC_except_table61
+ _CARScreenTypeForDisplayIndex
+ _CARSessionVehicleHandlesMessagesChangedNotification
+ _CARkAPEndpointProperty_SnoopCollectionPath
+ _CRFetchTapToRadarDraftBannerInfo
+ _CRIsVehicleHandlingMessagesForCertificateSerialNumber
+ _OBJC_CLASS_$_CARSessionChannelSendContext
+ _OBJC_CLASS_$_CRVehicleMessagingSupport
+ _OBJC_CLASS_$_NSJSONSerialization
+ _OBJC_IVAR_$_CAROEMPunchThrough._backgroundOpacity
+ _OBJC_IVAR_$_CARSession._cachedVehicleHandlesMessages
+ _OBJC_IVAR_$_CARSession._lastPlayingVideoAppBundleId
+ _OBJC_IVAR_$_CARSessionChannel._sendSocketBufferSize
+ _OBJC_IVAR_$_CARSessionChannelSendContext._channel
+ _OBJC_IVAR_$_CARSessionConfiguration._appIntegrationOptionsMode
+ _OBJC_IVAR_$_CRCarPlayAppDeclaration._userInterfaceHost
+ _OBJC_IVAR_$_CRCarPlayAppPolicy._userInterfaceHost
+ _OBJC_IVAR_$_CRCarPlayCapabilities._appIntegrationOptionsMode
+ _OBJC_IVAR_$_CRVehicle._contactsSyncStatus
+ _OBJC_IVAR_$_CRVehicle._hasAcceptedVehicleHandlesMessagingWithAIPrompt
+ _OBJC_IVAR_$_CRVehicle._supportsVehicleHandlesMessaging
+ _OBJC_IVAR_$_CRVehicle._supportsVehicleHandlesMessagingWithAI
+ _OBJC_IVAR_$_CRVehicle._vehicleHandlesMessagingStatus
+ _OBJC_IVAR_$_CRVehicle._vehicleHandlesMessagingWithAIStatus
+ _OBJC_IVAR_$_CRVehicleMessagingSupport._kind
+ _OBJC_METACLASS_$_CARSessionChannelSendContext
+ _OBJC_METACLASS_$_CRVehicleMessagingSupport
+ __OBJC_$_CLASS_METHODS_CRVehicleMessagingSupport
+ __OBJC_$_CLASS_METHODS_CRVehicleVideoSettings
+ __OBJC_$_CLASS_METHODS__TtC6CarKit18CRDisplayScaleInfo(CarKit|CarKit1)
+ __OBJC_$_CLASS_PROP_LIST_CRCarPlayPreferences
+ __OBJC_$_INSTANCE_METHODS_CARSessionChannelSendContext
+ __OBJC_$_INSTANCE_METHODS_CRVehicleMessagingSupport
+ __OBJC_$_INSTANCE_METHODS__TtC6CarKit18CRDisplayScaleInfo(CarKit|CarKit1)
+ __OBJC_$_INSTANCE_VARIABLES_CARSessionChannelSendContext
+ __OBJC_$_INSTANCE_VARIABLES_CRVehicleMessagingSupport
+ __OBJC_$_PROP_LIST_CARSessionChannelSendContext
+ __OBJC_$_PROP_LIST_CRVehicleMessagingSupport
+ __OBJC_CLASS_RO_$_CARSessionChannelSendContext
+ __OBJC_CLASS_RO_$_CRVehicleMessagingSupport
+ __OBJC_METACLASS_RO_$_CARSessionChannelSendContext
+ __OBJC_METACLASS_RO_$_CRVehicleMessagingSupport
+ ___132-[CARSession createRemoteControlSession:channelID:withoutReply:sendAsIs:qualityOfService:streamPriority:sendSocketBufferSize:error:]_block_invoke
+ ___36-[CARSession vehicleHandlesMessages]_block_invoke
+ ___53-[CARSession handleDDPChangeWithAppearance:screenID:]_block_invoke
+ ___CRFetchTapToRadarDraftBannerInfo_block_invoke
+ ___CRFetchTapToRadarDraftBannerInfo_block_invoke_2
+ ___CRFetchTapToRadarDraftBannerInfo_block_invoke_3
+ ___CRIsVehicleHandlingMessagesForCertificateSerialNumber_block_invoke
+ ___CRIsVehicleHandlingMessagesForCertificateSerialNumber_block_invoke_2
+ ___block_descriptor_40_e8_32bs_e30_v24?0"NSNumber"8"NSError"16ls32l8
+ ___block_descriptor_48_e8_32bs40bs_e33_v32?0q8"NSString"16"NSError"24ls32l8s40l8
+ ___block_descriptor_48_e8_32s40bs_e28_v24?0"NSData"8"NSError"16ls40l8s32l8
+ ___block_descriptor_64_e8_32s40s_e5_v8?0ls32l8s40l8
+ _kFigEndpointAirPlayVideoPlaybackAudioOnlyMode_Forced
+ _kFigEndpointCarPlayVideoPlaybackButton_BackButton
+ _kFigEndpointCarPlayVideoPlaybackButton_HideVideoButton
+ _kFigEndpointCarPlayVideoPlaybackPlayerEvent_ButtonTapped
+ _kFigEndpointNotification_CarPlayVideoPlaybackPlayerEvent
+ _kFigEndpointRemoteControlSessionCreationOption_SendSocketBufferSize
- -[CARSession createRemoteControlSession:channelID:withoutReply:sendAsIs:qualityOfService:streamPriority:error:]
- -[CARSession handleDDPChangeAppearance:screenID:]
- -[CRCarPlayAppDeclaration launchUsingSiri]
- -[CRCarPlayAppDeclaration setLaunchUsingSiri:]
- -[CRCarPlayAppDeclaration setSupportsTemplates:]
- -[CRCarPlayAppDeclaration supportsTemplates]
- -[CRCarPlayAppPolicy setLaunchUsingMusicUIService:]
- -[CRCarPlayAppPolicy setLaunchUsingSiri:]
- -[CRCarPlayAppPolicy setLaunchUsingTemplateUI:]
- -[CRVehicle(FeatureSupport) supportsAmbientLightSync]
- GCC_except_table102
- GCC_except_table108
- GCC_except_table112
- GCC_except_table119
- GCC_except_table121
- GCC_except_table155
- GCC_except_table179
- GCC_except_table185
- GCC_except_table213
- GCC_except_table37
- _AFIsLinwoodEnabledAndWasEverAvailable
- _AFIsLinwoodEnabledAndWasEverAvailable$delayInitStub
- _OBJC_IVAR_$_CRCarPlayAppDeclaration._launchUsingSiri
- _OBJC_IVAR_$_CRCarPlayAppDeclaration._supportsTemplates
- _OBJC_IVAR_$_CRCarPlayAppPolicy._launchUsingMusicUIService
- _OBJC_IVAR_$_CRCarPlayAppPolicy._launchUsingSiri
- _OBJC_IVAR_$_CRCarPlayAppPolicy._launchUsingTemplateUI
- __OBJC_$_INSTANCE_METHODS__TtC6CarKit18CRDisplayScaleInfo(CarKit)
- ___111-[CARSession createRemoteControlSession:channelID:withoutReply:sendAsIs:qualityOfService:streamPriority:error:]_block_invoke
- ___49-[CARSession handleDDPChangeAppearance:screenID:]_block_invoke
- _dlopenHelper$AssistantServices
- _dlopenHelperFlag$AssistantServices
- _symbolic _____ySSG s23_ContiguousArrayStorageC
CStrings:
+ "\t%{public}@"
+ "\t%{public}@ : %{public}@"
+ "\tCreated touchpad: %{public}@"
+ " %@[ui=%@ map=%@]"
+ "%{public}s   %{public}s"
+ "%{public}s %{public}s"
+ "<%@: %p kind: %lu>"
+ "<%@: %p> version = %@, disabledFeature = %@, nowPlayingAlbumArtMode = %@, liveActivitiesMode = %@, lodWidgetsMode = %@, routeSharingMode = %@, appIntegrationOptionsMode = %@, userInterfaceStyle = %@, viewAreaInset = %@, dashboardRoundedCorners = %@, userInfo = %@, persisted = %@, zoomFactor = %@, zoomFactorByDisplayIndex = %@, hideSmartZoom = %@"
+ "<%@: %p> version = %@, disabledFeature = %@, nowPlayingAlbumArtMode = %ld, liveActivitiesMode = %ld, lodWidgetsMode = %ld, routeSharingMode = %ld, appIntegrationOptionsMode = %ld,userInterfaceStyle = %ld, viewAreaInset = %@, dashboardRoundedCorners = %@, userInfo = %@, persisted = %@, zoomFactor = %@, zoomFactorByDisplayIndex = %@, hideSmartZoom = %@"
+ "AppIntegrationOptions"
+ "Attempting to start remote control session for channel %{public}@ channelID: %{public}@ withoutReply: %d sendAsIs: %d qualityOfService: %{public}@ streamPriority: %{public}@ sendSocketBufferSize: %{public}@"
+ "CARInputDeviceManager generating input devices END"
+ "CARInputDeviceManager generating input devices START"
+ "CARSessionVehicleHandlesMessagesChangedNotification"
+ "CRCapabilitiesAppIntegrationOptionsKey"
+ "DDP appearance: raw=%{public}@ resolved=%{public}@ screenID=%{public}@"
+ "EnableAppIntegrationOptions"
+ "Endpoint input devices:"
+ "IOHIDServices for screen \"%{public}@\":"
+ "No MFi certificate serial number for the current session"
+ "SiriApp is installed"
+ "SnoopCollectionPath"
+ "Touchpad requested for sender ID: %ld"
+ "Video is playing in audio only mode for app %@"
+ "Video playback player event: %@"
+ "[Appearance-Init]"
+ "[Appearance-Init] locationNightMode=%d, nightMode=%d, appearancePreference=%{public}@, resolved:%{public}@"
+ "[Appearance-State]"
+ "[Appearance-Update] Preference %{public}@ -> %{public}@"
+ "[Appearance-Update] Screen %{public}@: appearance %{public}@ -> %{public}@"
+ "[Appearance-Update] Screen %{public}@: mapAppearance %{public}@ -> %{public}@"
+ "[Appearance-Update] nightMode: %d -> %d"
+ "com.apple.WebKit.GPU"
+ "com.apple.mobilesafari"
+ "contactsSyncStatus"
+ "couldn't expand analytics into entries, returning single blob: %{public}@"
+ "couldn't serialize analytics entry: %{public}@"
+ "dark(1)"
+ "endpoint is MFi Mutual Authenticated"
+ "endpoint is MFi SAP authenticated"
+ "endpoint is NOT authenticated"
+ "endpoint is not authenticayed because it is missing serial data."
+ "failed to fetch isVehicleHandlingMessages: %@"
+ "fetched isVehicleHandlingMessages: %{public}@, error: %@"
+ "hasAcceptedVehicleHandlesMessagingWithAIPrompt"
+ "light(0)"
+ "supportsVehicleHandlesMessaging"
+ "supportsVehicleHandlesMessagingWithAI"
+ "v32@?0q8@\"NSString\"16@\"NSError\"24"
+ "vehicle identifier = %@\nplist version = %@\ndisabledFeature mask = %@\nnowPlayingAlbumArtMode = %@\nliveActivitiesMode = %@\nlodWidgetsMode = %@\nrouteSharingMode = %@\nappIntegrationOptionsMode = %@\nuserInterfaceStyle = %@\nviewAreaInset = %@\ndashboardRoundedCorners = %@\nuserInfo = %@, persisted = %@\nzoomFactor = %@\nzoomFactorByDisplayIndex = %@\nhideSmartZoom = %@"
+ "vehicleHandlesMessagingStatus"
+ "vehicleHandlesMessagingWithAIStatus"
+ "\xf0\xf0\xa1"
- "/System/Library/PrivateFrameworks/AssistantServices.framework/AssistantServices"
- "<%@: %p> version = %@, disabledFeature = %@, nowPlayingAlbumArtMode = %@, liveActivitiesMode = %@, lodWidgetsMode = %@, routeSharingMode = %@, userInterfaceStyle = %@, viewAreaInset = %@, dashboardRoundedCorners = %@, userInfo = %@, persisted = %@, zoomFactor = %@, zoomFactorByDisplayIndex = %@, hideSmartZoom = %@"
- "<%@: %p> version = %@, disabledFeature = %@, nowPlayingAlbumArtMode = %ld, liveActivitiesMode = %ld, lodWidgetsMode = %ld, routeSharingMode = %ld,userInterfaceStyle = %ld, viewAreaInset = %@, dashboardRoundedCorners = %@, userInfo = %@, persisted = %@, zoomFactor = %@, zoomFactorByDisplayIndex = %@, hideSmartZoom = %@"
- "Attempting to start remote control session for channel %{public}@"
- "DDP appearance: mode=%{public}@ screenID=%{public}@"
- "Forced"
- "Initial CARAppearanceState state: %{public}s"
- "Initial state: locationNightMode=%d, nightMode=%d, appearancePreference=%{public}@"
- "Linwood not enabled or was never available, hiding Campo from CarPlay"
- "New state: %{public}s"
- "Preference %{public}@ -> %{public}@"
- "Screen %{public}@: appearance %{public}@ -> %{public}@"
- "Screen %{public}@: mapAppearance %{public}@ -> %{public}@"
- "SiriApp is installed and Linwood is enabled and available"
- "endpoint is authenticated"
- "nightMode: %d -> %d"
- "vehicle identifier = %@\nplist version = %@\ndisabledFeature mask = %@\nnowPlayingAlbumArtMode = %@\nliveActivitiesMode = %@\nlodWidgetsMode = %@\nrouteSharingMode = %@\nuserInterfaceStyle = %@\nviewAreaInset = %@\ndashboardRoundedCorners = %@\nuserInfo = %@, persisted = %@\nzoomFactor = %@\nzoomFactorByDisplayIndex = %@\nhideSmartZoom = %@"
- "withDDPAppearanceMode: undefined mode for screenID=%{public}s, keeping screen in AirPlay"
- "\xf0\xf0\x91"
```
