## CarKit

> `/System/Library/PrivateFrameworks/CarKit.framework/CarKit`

```diff

-807.4.1.0.0
-  __TEXT.__text: 0x62bd8
-  __TEXT.__objc_methlist: 0x6404
-  __TEXT.__const: 0x558
-  __TEXT.__gcc_except_tab: 0xa1c
-  __TEXT.__oslogstring: 0x6c96
-  __TEXT.__cstring: 0x5b6d
+808.9.1.0.0
+  __TEXT.__text: 0x6421c
+  __TEXT.__objc_methlist: 0x65e4
+  __TEXT.__const: 0x568
+  __TEXT.__gcc_except_tab: 0xa44
+  __TEXT.__oslogstring: 0x6e16
+  __TEXT.__cstring: 0x5cdd
   __TEXT.__dlopen_cstrs: 0x15e
   __TEXT.__constg_swiftt: 0x1a0
   __TEXT.__swift5_typeref: 0x17e

   __TEXT.__swift5_builtin: 0x50
   __TEXT.__swift5_assocty: 0x30
   __TEXT.__swift5_proto: 0x10
-  __TEXT.__unwind_info: 0x1c20
+  __TEXT.__unwind_info: 0x1c80
   __TEXT.__eh_frame: 0x80
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x20c8
-  __DATA_CONST.__objc_classlist: 0x278
+  __DATA_CONST.__const: 0x20f0
+  __DATA_CONST.__objc_classlist: 0x288
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0x170
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3770
+  __DATA_CONST.__objc_selrefs: 0x3880
   __DATA_CONST.__objc_protorefs: 0x108
-  __DATA_CONST.__objc_superrefs: 0x1e0
+  __DATA_CONST.__objc_superrefs: 0x1e8
   __DATA_CONST.__objc_arraydata: 0xc0
-  __DATA_CONST.__got: 0x888
+  __DATA_CONST.__got: 0x8b0
   __AUTH_CONST.__const: 0x1bc0
-  __AUTH_CONST.__cfstring: 0x5d80
-  __AUTH_CONST.__objc_const: 0x10370
+  __AUTH_CONST.__cfstring: 0x5e60
+  __AUTH_CONST.__objc_const: 0x10750
   __AUTH_CONST.__objc_intobj: 0x288
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__auth_got: 0xad0
-  __AUTH.__objc_data: 0x1400
+  __AUTH.__objc_data: 0x14a0
   __AUTH.__data: 0x188
-  __DATA.__objc_ivar: 0x734
+  __DATA.__objc_ivar: 0x758
   __DATA.__data: 0x1190
   __DATA.__bss: 0x740
   __DATA_DIRTY.__objc_data: 0x640

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 3060
-  Symbols:   4761
-  CStrings:  1436
+  Functions: 3106
+  Symbols:   4834
+  CStrings:  1453
 
Symbols:
+ +[CRCarPlayFeatureDenyList _featureDisabledWithIdentifier:inFeatureList:]
+ +[CRCarPlayFeatureDenyList _featureWithName:disabledForiOSVersion:inFeatureList:]
+ +[CRCarPlayFeatureDenyList featureDisabledForIdentifier:]
+ +[CRCarPlayPreferences isAppIntegrationOptionsEnabled]
+ +[CRCarPlayPreferences setAppIntegrationOptionsEnabled:]
+ +[CRVehicleMessagingSupport supportWithHandling:handlingWithAI:]
+ -[CAROEMPunchThrough backgroundOpacity]
+ -[CARSession _pairedVehiclesDidChange:]
+ -[CARSession cachedVehicleHandlesMessages]
+ -[CARSession setCachedVehicleHandlesMessages:]
+ -[CARSession vehicleHandlesMessages]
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
+ GCC_except_table105
+ GCC_except_table109
+ GCC_except_table116
+ GCC_except_table126
+ GCC_except_table16
+ GCC_except_table167
+ GCC_except_table191
+ GCC_except_table197
+ GCC_except_table225
+ GCC_except_table40
+ GCC_except_table61
+ _CARSessionVehicleHandlesMessagesChangedNotification
+ _CRIsVehicleHandlingMessagesForCertificateSerialNumber
+ _OBJC_CLASS_$_CARSessionChannelSendContext
+ _OBJC_CLASS_$_CRVehicleMessagingSupport
+ _OBJC_IVAR_$_CAROEMPunchThrough._backgroundOpacity
+ _OBJC_IVAR_$_CARSession._cachedVehicleHandlesMessages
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
+ __OBJC_$_CLASS_PROP_LIST_CRCarPlayPreferences
+ __OBJC_$_INSTANCE_METHODS_CARSessionChannelSendContext
+ __OBJC_$_INSTANCE_METHODS_CRVehicleMessagingSupport
+ __OBJC_$_INSTANCE_VARIABLES_CARSessionChannelSendContext
+ __OBJC_$_INSTANCE_VARIABLES_CRVehicleMessagingSupport
+ __OBJC_$_PROP_LIST_CARSessionChannelSendContext
+ __OBJC_$_PROP_LIST_CRVehicleMessagingSupport
+ __OBJC_CLASS_RO_$_CARSessionChannelSendContext
+ __OBJC_CLASS_RO_$_CRVehicleMessagingSupport
+ __OBJC_METACLASS_RO_$_CARSessionChannelSendContext
+ __OBJC_METACLASS_RO_$_CRVehicleMessagingSupport
+ ___36-[CARSession vehicleHandlesMessages]_block_invoke
+ ___CRIsVehicleHandlingMessagesForCertificateSerialNumber_block_invoke
+ ___CRIsVehicleHandlingMessagesForCertificateSerialNumber_block_invoke_2
+ ___block_descriptor_40_e8_32bs_e30_v24?0"NSNumber"8"NSError"16ls32l8
+ _kFigEndpointCarPlayVideoPlaybackButton_BackButton
+ _kFigEndpointCarPlayVideoPlaybackButton_HideVideoButton
+ _kFigEndpointCarPlayVideoPlaybackPlayerEvent_ButtonTapped
+ _kFigEndpointNotification_CarPlayVideoPlaybackPlayerEvent
- -[CRCarPlayAppDeclaration launchUsingSiri]
- -[CRCarPlayAppDeclaration setLaunchUsingSiri:]
- -[CRCarPlayAppDeclaration setSupportsTemplates:]
- -[CRCarPlayAppDeclaration supportsTemplates]
- -[CRCarPlayAppPolicy setLaunchUsingMusicUIService:]
- -[CRCarPlayAppPolicy setLaunchUsingSiri:]
- -[CRCarPlayAppPolicy setLaunchUsingTemplateUI:]
- -[CRVehicle(FeatureSupport) supportsAmbientLightSync]
- GCC_except_table108
- GCC_except_table112
- GCC_except_table119
- GCC_except_table122
- GCC_except_table160
- GCC_except_table184
- GCC_except_table190
- GCC_except_table218
- GCC_except_table37
- _OBJC_IVAR_$_CRCarPlayAppDeclaration._launchUsingSiri
- _OBJC_IVAR_$_CRCarPlayAppDeclaration._supportsTemplates
- _OBJC_IVAR_$_CRCarPlayAppPolicy._launchUsingMusicUIService
- _OBJC_IVAR_$_CRCarPlayAppPolicy._launchUsingSiri
- _OBJC_IVAR_$_CRCarPlayAppPolicy._launchUsingTemplateUI
- _kVideoPlayback_PlayerEventRef
CStrings:
+ "\t%{public}@"
+ "\t%{public}@ : %{public}@"
+ "\tCreated touchpad: %{public}@"
+ "<%@: %p kind: %lu>"
+ "<%@: %p> version = %@, disabledFeature = %@, nowPlayingAlbumArtMode = %@, liveActivitiesMode = %@, lodWidgetsMode = %@, routeSharingMode = %@, appIntegrationOptionsMode = %@, userInterfaceStyle = %@, viewAreaInset = %@, dashboardRoundedCorners = %@, userInfo = %@, persisted = %@, zoomFactor = %@, zoomFactorByDisplayIndex = %@, hideSmartZoom = %@"
+ "<%@: %p> version = %@, disabledFeature = %@, nowPlayingAlbumArtMode = %ld, liveActivitiesMode = %ld, lodWidgetsMode = %ld, routeSharingMode = %ld, appIntegrationOptionsMode = %ld,userInterfaceStyle = %ld, viewAreaInset = %@, dashboardRoundedCorners = %@, userInfo = %@, persisted = %@, zoomFactor = %@, zoomFactorByDisplayIndex = %@, hideSmartZoom = %@"
+ "AppIntegrationOptions"
+ "CARInputDeviceManager generating input devices END"
+ "CARInputDeviceManager generating input devices START"
+ "CARSessionVehicleHandlesMessagesChangedNotification"
+ "CRCapabilitiesAppIntegrationOptionsKey"
+ "EnableAppIntegrationOptions"
+ "Endpoint input devices:"
+ "IOHIDServices for screen \"%{public}@\":"
+ "Touchpad requested for sender ID: %ld"
+ "contactsSyncStatus"
+ "failed to fetch isVehicleHandlingMessages: %@"
+ "fetched isVehicleHandlingMessages: %{public}@, error: %@"
+ "hasAcceptedVehicleHandlesMessagingWithAIPrompt"
+ "supportsVehicleHandlesMessaging"
+ "supportsVehicleHandlesMessagingWithAI"
+ "vehicle identifier = %@\nplist version = %@\ndisabledFeature mask = %@\nnowPlayingAlbumArtMode = %@\nliveActivitiesMode = %@\nlodWidgetsMode = %@\nrouteSharingMode = %@\nappIntegrationOptionsMode = %@\nuserInterfaceStyle = %@\nviewAreaInset = %@\ndashboardRoundedCorners = %@\nuserInfo = %@, persisted = %@\nzoomFactor = %@\nzoomFactorByDisplayIndex = %@\nhideSmartZoom = %@"
+ "vehicleHandlesMessagingStatus"
+ "vehicleHandlesMessagingWithAIStatus"
+ "\xf0\xf0\xa1"
- "<%@: %p> version = %@, disabledFeature = %@, nowPlayingAlbumArtMode = %@, liveActivitiesMode = %@, lodWidgetsMode = %@, routeSharingMode = %@, userInterfaceStyle = %@, viewAreaInset = %@, dashboardRoundedCorners = %@, userInfo = %@, persisted = %@, zoomFactor = %@, zoomFactorByDisplayIndex = %@, hideSmartZoom = %@"
- "<%@: %p> version = %@, disabledFeature = %@, nowPlayingAlbumArtMode = %ld, liveActivitiesMode = %ld, lodWidgetsMode = %ld, routeSharingMode = %ld,userInterfaceStyle = %ld, viewAreaInset = %@, dashboardRoundedCorners = %@, userInfo = %@, persisted = %@, zoomFactor = %@, zoomFactorByDisplayIndex = %@, hideSmartZoom = %@"
- "BackButton"
- "HidVideoButton"
- "VideoPlaybackPlayerEvent_ButtonTapped"
- "VideoPlayback_PlayerEvent"
- "vehicle identifier = %@\nplist version = %@\ndisabledFeature mask = %@\nnowPlayingAlbumArtMode = %@\nliveActivitiesMode = %@\nlodWidgetsMode = %@\nrouteSharingMode = %@\nuserInterfaceStyle = %@\nviewAreaInset = %@\ndashboardRoundedCorners = %@\nuserInfo = %@, persisted = %@\nzoomFactor = %@\nzoomFactorByDisplayIndex = %@\nhideSmartZoom = %@"
- "\xf0\xf0\x91"
```
