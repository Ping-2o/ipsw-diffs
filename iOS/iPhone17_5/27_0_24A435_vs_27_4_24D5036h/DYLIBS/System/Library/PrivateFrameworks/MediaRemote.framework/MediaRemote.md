## MediaRemote

> `/System/Library/PrivateFrameworks/MediaRemote.framework/MediaRemote`

```diff

-4026.110.4.0.0
-  __TEXT.__text: 0x317a30
-  __TEXT.__objc_methlist: 0x2c818
-  __TEXT.__const: 0x6b0
-  __TEXT.__cstring: 0x2df00
-  __TEXT.__oslogstring: 0xeaed
-  __TEXT.__gcc_except_tab: 0x6368
+4026.400.13.0.0
+  __TEXT.__text: 0x31d000
+  __TEXT.__objc_methlist: 0x2cba8
+  __TEXT.__const: 0x750
+  __TEXT.__cstring: 0x2e221
+  __TEXT.__oslogstring: 0xee7a
+  __TEXT.__gcc_except_tab: 0x63e8
   __TEXT.__dlopen_cstrs: 0x777
   __TEXT.__ustring: 0x7b8
-  __TEXT.__unwind_info: 0xbe18
+  __TEXT.__unwind_info: 0xbef0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xbb58
-  __DATA_CONST.__objc_classlist: 0x1210
+  __DATA_CONST.__const: 0xbd10
+  __DATA_CONST.__objc_classlist: 0x1218
   __DATA_CONST.__objc_catlist: 0x78
   __DATA_CONST.__objc_protolist: 0x260
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xf978
+  __DATA_CONST.__objc_selrefs: 0xfb30
   __DATA_CONST.__objc_protorefs: 0x88
-  __DATA_CONST.__objc_superrefs: 0x1038
+  __DATA_CONST.__objc_superrefs: 0x1040
   __DATA_CONST.__objc_arraydata: 0x260
-  __DATA_CONST.__got: 0x14d0
-  __AUTH_CONST.__const: 0x3440
-  __AUTH_CONST.__cfstring: 0x24a80
-  __AUTH_CONST.__objc_const: 0x47f48
+  __DATA_CONST.__got: 0x14e8
+  __AUTH_CONST.__const: 0x3520
+  __AUTH_CONST.__cfstring: 0x24e00
+  __AUTH_CONST.__objc_const: 0x48508
+  __AUTH_CONST.__objc_intobj: 0x540
   __AUTH_CONST.__objc_arrayobj: 0x180
-  __AUTH_CONST.__objc_intobj: 0x4f8
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__objc_doubleobj: 0x10
-  __AUTH_CONST.__auth_got: 0xbc0
-  __AUTH.__objc_data: 0x8700
-  __DATA.__objc_ivar: 0x33ec
+  __AUTH_CONST.__auth_got: 0xbf8
+  __AUTH.__objc_data: 0x5f50
+  __DATA.__objc_ivar: 0x3450
   __DATA.__data: 0x1ca8
-  __DATA.__bss: 0x9b8
+  __DATA.__bss: 0x9d8
   __DATA.__common: 0x8
-  __DATA_DIRTY.__objc_data: 0x2da0
+  __DATA_DIRTY.__objc_data: 0x55a0
   __DATA_DIRTY.__data: 0x88
   __DATA_DIRTY.__bss: 0x5c8
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 087D0D94-11A3-3BCF-9E4A-172C7F5CE4FE
-  Functions: 21030
-  Symbols:   30262
-  CStrings:  6776
+  UUID: CCA4BE18-10BE-3F3A-B6F8-7834ECD6543C
+  Functions: 21147
+  Symbols:   30424
+  CStrings:  6822
 
Symbols:
+ +[MRCBProductInfo isWXDeviceWithModelID:]
+ +[MRConcreteEndpoint connectionTypeForDesignatedGroupLeader:]
+ +[_MRDeviceInfoMessageProtobuf homeKitUserIdentifiersType]
+ -[MRAVConcreteOutputDevice supportsDiscoveredIsPlaying]
+ -[MRAVConcreteRoutingDiscoverySession detailsList]
+ -[MRAVDistantOutputDevice supportsDiscoveredIsPlaying]
+ -[MRAVEndpoint supportsDiscoveredIsPlaying]
+ -[MRAVOutputDevice isWXDevice]
+ -[MRAVOutputDevice supportsDiscoveredIsPlaying]
+ -[MRAVRoutingDiscoverySessionWrapper _onNotifyQueue_reevaluateAndNotify]
+ -[MRClient isSystemSoundScapesApplication]
+ -[MRClient representsSystemBooksApplication]
+ -[MRClient representsSystemClassicalRoomApplication]
+ -[MRClient representsSystemMediaApplication]
+ -[MRClient representsSystemPodcastsApplication]
+ -[MRClient representsSystemSoundScapesApplication]
+ -[MRCompanionLinkClientEvent setStatusFlags:]
+ -[MRCompanionLinkClientEvent statusFlags]
+ -[MRConcreteEndpoint initWithDesignatedGroupLeader:outputDevices:groupIDOverride:]
+ -[MRConcreteEndpoint initWithDesignatedGroupLeader:outputDevices:groupIDOverride:connectionType:]
+ -[MRDestinationResolver endpointChangesRegistration]
+ -[MRDestinationResolver setEndpointChangesRegistration:]
+ -[MRDeviceInfo airPlayBidirectionalAudioSessionID]
+ -[MRDeviceInfo airPlayServerConnectionInfo]
+ -[MRDeviceInfo deviceInfoByRedactingHomeKitUserIdentifiers]
+ -[MRDeviceInfo hasAirPlayBidirectionalAudioSessionID]
+ -[MRDeviceInfo homeKitUserIdentifiers]
+ -[MRDeviceInfo setAirPlayBidirectionalAudioSessionID:]
+ -[MRDeviceInfo setAirPlayServerConnectionInfo:]
+ -[MRDeviceInfo setHasAirPlayBidirectionalAudioSessionID:]
+ -[MRDeviceInfo setHomeKitUserIdentifiers:]
+ -[MRExternalDevice undiscoverableBehavior]
+ -[MRGroupComposition addHomeAccessoryWithModelIdentifier:]
+ -[MRGroupComposition homeAccessoryCount]
+ -[MRGroupComposition setHomeAccessoryCount:]
+ -[MRGroupComposition setSpeakerGroupCount:]
+ -[MRGroupComposition setTvAndSpeakerCount:]
+ -[MRGroupComposition setWalledHomeAccessoryCount:]
+ -[MRGroupComposition speakerGroupCount]
+ -[MRGroupComposition tvAndSpeakerCount]
+ -[MRGroupComposition walledHomeAccessoryCount]
+ -[MRMediaRemoteService requestPushToStartTokenWithCompletion:]
+ -[MRMediaRemoteServiceClient _invalidateCachedActivePlayerPath]
+ -[MRMediaRemoteServiceClient _onQueue_invalidateActivePlayerPathIfStale]
+ -[MRMediaRemoteServiceClient _registerActivePlayerPathNotifyToken]
+ -[MRNowPlayingControllerHelper controller:deviceLastPlayingDateDidChange:]
+ -[MRNowPlayingControllerHelper deviceLastPlayingDateDidChange]
+ -[MRNowPlayingControllerHelper setDeviceLastPlayingDateDidChange:]
+ -[MRNowPlayingPushTokenManager requestStartToken]
+ -[MRSystemEndpointHomeKitUserObserver .cxx_destruct]
+ -[MRSystemEndpointHomeKitUserObserver _handleActiveSystemEndpointDidChange:]
+ -[MRSystemEndpointHomeKitUserObserver _handleEndpointDeviceInfoDidChange:]
+ -[MRSystemEndpointHomeKitUserObserver _handleEndpointDidDisconnect:]
+ -[MRSystemEndpointHomeKitUserObserver _onQueue_reload]
+ -[MRSystemEndpointHomeKitUserObserver _onQueue_scheduleRetry]
+ -[MRSystemEndpointHomeKitUserObserver _onQueue_updateHomeKitUserIdentifiers:]
+ -[MRSystemEndpointHomeKitUserObserver begin]
+ -[MRSystemEndpointHomeKitUserObserver dealloc]
+ -[MRSystemEndpointHomeKitUserObserver delegate]
+ -[MRSystemEndpointHomeKitUserObserver end]
+ -[MRSystemEndpointHomeKitUserObserver homeKitUserIdentifiers]
+ -[MRSystemEndpointHomeKitUserObserver initWithDelegate:queue:]
+ -[MRSystemEndpointHomeKitUserObserver setDelegate:]
+ -[MRUserSettings remoteSessionStalenessGraceInterval]
+ -[MRUserSettings resetUserSelectedEndpointOnLocalPlayback]
+ -[MRUserSettings syncHomeKitUser]
+ -[MRV2NowPlayingController _notifyDelegateOfUpdatedDeviceLastPlayingDate:]
+ -[MRV2NowPlayingController _requestDeviceLastPlayingDateForPlayerPath:queue:completion:]
+ -[MRV2NowPlayingController lastKnownPlaybackState]
+ -[MRV2NowPlayingController setLastKnownPlaybackState:]
+ -[NSArray(MRAVAdditions) mr_containsAVOutputDeviceWithUIDs:inOutputContext:]
+ -[NSArray(MRAVAdditions) mr_containsOutputDeviceWithUIDs:]
+ -[_MRCommandOptionsProtobuf hasRequestDetails]
+ -[_MRCommandOptionsProtobuf requestDetails]
+ -[_MRCommandOptionsProtobuf setRequestDetails:]
+ -[_MRDeviceInfoMessageProtobuf addHomeKitUserIdentifiers:]
+ -[_MRDeviceInfoMessageProtobuf airPlayBidirectionalAudioSessionID]
+ -[_MRDeviceInfoMessageProtobuf airPlayServerConnectionInfo]
+ -[_MRDeviceInfoMessageProtobuf clearHomeKitUserIdentifiers]
+ -[_MRDeviceInfoMessageProtobuf hasAirPlayBidirectionalAudioSessionID]
+ -[_MRDeviceInfoMessageProtobuf hasAirPlayServerConnectionInfo]
+ -[_MRDeviceInfoMessageProtobuf homeKitUserIdentifiersAtIndex:]
+ -[_MRDeviceInfoMessageProtobuf homeKitUserIdentifiersCount]
+ -[_MRDeviceInfoMessageProtobuf homeKitUserIdentifiers]
+ -[_MRDeviceInfoMessageProtobuf setAirPlayBidirectionalAudioSessionID:]
+ -[_MRDeviceInfoMessageProtobuf setAirPlayServerConnectionInfo:]
+ -[_MRDeviceInfoMessageProtobuf setHasAirPlayBidirectionalAudioSessionID:]
+ -[_MRDeviceInfoMessageProtobuf setHomeKitUserIdentifiers:]
+ GCC_except_table119
+ GCC_except_table147
+ GCC_except_table195
+ GCC_except_table202
+ GCC_except_table222
+ GCC_except_table252
+ GCC_except_table321
+ _AVOutputContextPredictedOutputDevicesDidChangeNotification
+ _MGIsDeviceOneOfType
+ _MRAVOutputDeviceB525ModelID
+ _MRAVOutputDeviceB525ModelIDPrefix
+ _MRAVOutputDeviceJ490ModelID
+ _MRAVOutputDeviceJ491ModelID
+ _MRAVVolumeClientEndpointVolumeCategoryDidChangeNotification
+ _MRMediaRemoteAirPlayReceiverCopyServerConnectionInfo
+ _MRMediaRemoteAirPlayReceiverGetBidirectionalAudioSessionID
+ _MRMediaRemoteApplicationIsSystemSoundScapesApplication
+ _MRMediaRemoteApplicationIsSystemSoundScapesApplication.__allKnownSystemSoundScapesApplications
+ _MRMediaRemoteApplicationIsSystemSoundScapesApplication.__once
+ _MRRequestDetailsInitiatorCorianderLockScreen
+ _MRRequestDetailsInitiatorNowPlayingPlatter
+ _OBJC_CLASS_$_AVOutputContextPredictedDevicesOptions
+ _OBJC_CLASS_$_MRSystemEndpointHomeKitUserObserver
+ _OBJC_IVAR_$_MRCompanionLinkClientEvent._statusFlags
+ _OBJC_IVAR_$_MRDestinationResolver._endpointChangesRegistration
+ _OBJC_IVAR_$_MRDeviceInfo._airPlayBidirectionalAudioSessionID
+ _OBJC_IVAR_$_MRDeviceInfo._airPlayServerConnectionInfo
+ _OBJC_IVAR_$_MRDeviceInfo._hasAirPlayBidirectionalAudioSessionID
+ _OBJC_IVAR_$_MRDeviceInfo._homeKitUserIdentifiers
+ _OBJC_IVAR_$_MRGroupComposition._homeAccessoryCount
+ _OBJC_IVAR_$_MRGroupComposition._speakerGroupCount
+ _OBJC_IVAR_$_MRGroupComposition._tvAndSpeakerCount
+ _OBJC_IVAR_$_MRGroupComposition._walledHomeAccessoryCount
+ _OBJC_IVAR_$_MRMediaRemoteServiceClient._activePlayerPathNotifyToken
+ _OBJC_IVAR_$_MRNowPlayingControllerHelper._deviceLastPlayingDateDidChange
+ _OBJC_IVAR_$_MRSystemEndpointHomeKitUserObserver._delegate
+ _OBJC_IVAR_$_MRSystemEndpointHomeKitUserObserver._delegateQueue
+ _OBJC_IVAR_$_MRSystemEndpointHomeKitUserObserver._endpoint
+ _OBJC_IVAR_$_MRSystemEndpointHomeKitUserObserver._generation
+ _OBJC_IVAR_$_MRSystemEndpointHomeKitUserObserver._homeKitUserIdentifiers
+ _OBJC_IVAR_$_MRSystemEndpointHomeKitUserObserver._lock
+ _OBJC_IVAR_$_MRSystemEndpointHomeKitUserObserver._queue
+ _OBJC_IVAR_$_MRSystemEndpointHomeKitUserObserver._retryAttempt
+ _OBJC_IVAR_$_MRSystemEndpointHomeKitUserObserver._running
+ _OBJC_IVAR_$_MRV1NowPlayingController._helper
+ _OBJC_IVAR_$_MRV2NowPlayingController._lastKnownPlaybackState
+ _OBJC_IVAR_$__MRCommandOptionsProtobuf._requestDetails
+ _OBJC_IVAR_$__MRDeviceInfoMessageProtobuf._airPlayBidirectionalAudioSessionID
+ _OBJC_IVAR_$__MRDeviceInfoMessageProtobuf._airPlayServerConnectionInfo
+ _OBJC_IVAR_$__MRDeviceInfoMessageProtobuf._homeKitUserIdentifiers
+ _OBJC_METACLASS_$_MRSystemEndpointHomeKitUserObserver
+ _RPOptionStatusFlags
+ __MRActivePlayerPathDidChangeNotifyName
+ __MRDeviceClassFromMGDeviceClass
+ __OBJC_$_CLASS_METHODS_MRConcreteEndpoint
+ __OBJC_$_INSTANCE_METHODS_MRSystemEndpointHomeKitUserObserver
+ __OBJC_$_INSTANCE_VARIABLES_MRSystemEndpointHomeKitUserObserver
+ __OBJC_$_PROP_LIST_MRSystemEndpointHomeKitUserObserver
+ __OBJC_CLASS_RO_$_MRSystemEndpointHomeKitUserObserver
+ __OBJC_METACLASS_RO_$_MRSystemEndpointHomeKitUserObserver
+ ___37-[MRNowPlayingController _makeHelper]_block_invoke_23
+ ___37-[MRNowPlayingController _makeHelper]_block_invoke_24
+ ___42-[MRSystemEndpointHomeKitUserObserver end]_block_invoke
+ ___44-[MRSystemEndpointHomeKitUserObserver begin]_block_invoke
+ ___46-[MRSharedSettings supportAgentLiveActivities]_block_invoke
+ ___49-[MRNowPlayingPushTokenManager requestStartToken]_block_invoke
+ ___50-[MRAVConcreteRoutingDiscoverySession detailsList]_block_invoke
+ ___53-[MRUserSettings remoteSessionStalenessGraceInterval]_block_invoke
+ ___54-[MRSystemEndpointHomeKitUserObserver _onQueue_reload]_block_invoke
+ ___54-[MRSystemEndpointHomeKitUserObserver _onQueue_reload]_block_invoke_2
+ ___58-[NSArray(MRAVAdditions) mr_containsOutputDeviceWithUIDs:]_block_invoke
+ ___58-[NSArray(MRAVAdditions) mr_containsOutputDeviceWithUIDs:]_block_invoke_2
+ ___61-[MRSystemEndpointHomeKitUserObserver _onQueue_scheduleRetry]_block_invoke
+ ___62-[MRMediaRemoteService requestPushToStartTokenWithCompletion:]_block_invoke
+ ___63-[MRMediaRemoteServiceClient _invalidateCachedActivePlayerPath]_block_invoke
+ ___68-[MRSystemEndpointHomeKitUserObserver _handleEndpointDidDisconnect:]_block_invoke
+ ___68-[MRV2NowPlayingController _handlePlaybackStateChangedNotification:]_block_invoke_2
+ ___68-[MRV2NowPlayingController _handlePlaybackStateChangedNotification:]_block_invoke_3
+ ___70-[MRDestinationResolver registerForEndpointChangesForOutputDeviceUID:]_block_invoke_2
+ ___72-[MRAVRoutingDiscoverySessionWrapper _onNotifyQueue_reevaluateAndNotify]_block_invoke
+ ___72-[MRAVRoutingDiscoverySessionWrapper _onNotifyQueue_reevaluateAndNotify]_block_invoke_2
+ ___72-[MRAVRoutingDiscoverySessionWrapper _onNotifyQueue_reevaluateAndNotify]_block_invoke_3
+ ___72-[MRAVRoutingDiscoverySessionWrapper _onNotifyQueue_reevaluateAndNotify]_block_invoke_4
+ ___72-[MRAVRoutingDiscoverySessionWrapper _onNotifyQueue_reevaluateAndNotify]_block_invoke_5
+ ___72-[MRAVRoutingDiscoverySessionWrapper _onNotifyQueue_reevaluateAndNotify]_block_invoke_6
+ ___72-[MRAVRoutingDiscoverySessionWrapper _onNotifyQueue_reevaluateAndNotify]_block_invoke_7
+ ___72-[MRAVRoutingDiscoverySessionWrapper _onNotifyQueue_reevaluateAndNotify]_block_invoke_8
+ ___74-[MRSystemEndpointHomeKitUserObserver _handleEndpointDeviceInfoDidChange:]_block_invoke
+ ___75-[MRActiveRoutesObserver _handleActiveSystemEndpointDidRemoveOutputDevice:]_block_invoke_4
+ ___76-[MRSystemEndpointHomeKitUserObserver _handleActiveSystemEndpointDidChange:]_block_invoke
+ ___76-[NSArray(MRAVAdditions) mr_containsAVOutputDeviceWithUIDs:inOutputContext:]_block_invoke
+ ___77-[MRSystemEndpointHomeKitUserObserver _onQueue_updateHomeKitUserIdentifiers:]_block_invoke
+ ___88-[MRV2NowPlayingController _requestDeviceLastPlayingDateForPlayerPath:queue:completion:]_block_invoke
+ ___MRMediaRemoteApplicationIsSystemSoundScapesApplication_block_invoke
+ ___block_descriptor_120_e8_32s40s48s56s64bs72r80r88r96r104r_e63_v40?0"NSDictionary"8"NSArray"16"MRAVEndpoint"24"NSError"32ls32l8r72l8r80l8s40l8r88l8s48l8r96l8r104l8s64l8s56l8
+ ___block_descriptor_184_e8_32r40r48r56r64r72r80r88r96r104r112r120r128r136r144r152r160r168r176r_e45_v32?0"MRAVOutputDevice"8I16I20"NSString"24lr32l8r40l8r48l8r56l8r64l8r72l8r80l8r88l8r96l8r104l8r112l8r120l8r128l8r136l8r144l8r152l8r160l8r168l8r176l8
+ ___block_descriptor_48_e8_32s40s_e24_B16?0"AVOutputDevice"8ls32l8s40l8
+ ___block_descriptor_48_e8_32s40s_e28_v24?0"NSDate"8"NSError"16ls32l8s40l8
+ ___block_descriptor_48_e8_32s_e34_v24?0"MRAVEndpoint"8"NSError"16ls32l8
+ ___block_descriptor_48_e8_32w_e28_v16?0^{__MRAVEndpointRef=}8lw32l8
+ ___block_descriptor_56_e8_32s40s_e17_v16?0"NSError"8ls32l8s40l8
+ ___block_descriptor_64_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ _exp2
+ _notify_check
+ _notify_register_check
+ _objc_getProperty
+ _objc_retain_x10
+ _objc_setProperty_atomic_copy
+ _remoteSessionStalenessGraceInterval.__interval
+ _remoteSessionStalenessGraceInterval.__once
+ _supportAgentLiveActivities.__supports
+ _supportAgentLiveActivities.onceToken
- -[MRAVDistantRoutingDiscoverySession configurationWithCompletion:]
- -[MRAVRoutingDiscoverySessionWrapper _currentVisibleEndpointsForSession:]
- -[MRAVRoutingDiscoverySessionWrapper _currentVisibleOutputDevicesForSession:]
- -[MRAVRoutingDiscoverySessionWrapper _reevaluateAndNotify]
- -[MRAVRoutingDiscoverySessionWrapper _shouldNotify]
- -[MRConcreteEndpoint initWithDesignatedGroupLeader:outputDevices:preferredSuffix:]
- -[MRConcreteEndpoint initWithDesignatedGroupLeader:outputDevices:preferredSuffix:connectionType:]
- -[MRExternalDevice disconnectWhenUndiscoverable]
- -[MRMediaRemoteService remoteSessionAssertionsWithCompletion:]
- -[MRUserSettings remoteSessionDefaultAssertionInterval]
- GCC_except_table102
- GCC_except_table120
- GCC_except_table145
- GCC_except_table186
- GCC_except_table187
- GCC_except_table197
- GCC_except_table221
- GCC_except_table250
- GCC_except_table320
- GCC_except_table77
- _OBJC_IVAR_$_MRSharedSettings._supportAgentLiveActivities
- _OBJC_IVAR_$_MRV1NowPlayingController.helper
- __OBJC_$_INSTANCE_VARIABLES_MRSharedSettings
- ___50-[MRRapportTransportConnection _registerCallbacks]_block_invoke_3
- ___55-[MRUserSettings remoteSessionDefaultAssertionInterval]_block_invoke
- ___58-[MRAVRoutingDiscoverySessionWrapper _reevaluateAndNotify]_block_invoke
- ___58-[MRAVRoutingDiscoverySessionWrapper _reevaluateAndNotify]_block_invoke_2
- ___58-[MRAVRoutingDiscoverySessionWrapper _reevaluateAndNotify]_block_invoke_3
- ___58-[MRAVRoutingDiscoverySessionWrapper _reevaluateAndNotify]_block_invoke_4
- ___58-[MRAVRoutingDiscoverySessionWrapper _reevaluateAndNotify]_block_invoke_5
- ___58-[MRAVRoutingDiscoverySessionWrapper _reevaluateAndNotify]_block_invoke_6
- ___58-[MRAVRoutingDiscoverySessionWrapper _reevaluateAndNotify]_block_invoke_7
- ___58-[MRAVRoutingDiscoverySessionWrapper _reevaluateAndNotify]_block_invoke_8
- ___62-[MRMediaRemoteService remoteSessionAssertionsWithCompletion:]_block_invoke
- ___block_descriptor_112_e8_32s40s48s56s64s72bs80r88r96r104r_e46_v32?0"NSArray"8"MRAVEndpoint"16"NSError"24ls32l8r80l8r88l8s40l8r96l8s48l8r104l8s56l8s72l8s64l8
- ___block_descriptor_160_e8_32r40r48r56r64r72r80r88r96r104r112r120r128r136r144r152r_e45_v32?0"MRAVOutputDevice"8I16I20"NSString"24lr32l8r40l8r48l8r56l8r64l8r72l8r80l8r88l8r96l8r104l8r112l8r120l8r128l8r136l8r144l8r152l8
- _remoteSessionDefaultAssertionInterval.__interval
- _remoteSessionDefaultAssertionInterval.__once
CStrings:
+ "-[MRAVOutputDevice supportsDiscoveredIsPlaying]"
+ "05AC:110B"
+ "AudioAccessory11,"
+ "AudioAccessory11,1"
+ "CorianderLockScreen"
+ "Failed to register for activePlayerPath change notify token"
+ "GROUPSESSION_ROUTE_HOMEACCESSORY"
+ "GracePeriod"
+ "HomeAccessory"
+ "HomeAccessory17,1"
+ "HomeAccessory17,2"
+ "Invalidating cached activePlayerPath <%{public}@>: activePlayerPath changed since last checked"
+ "LiveActivitiesQFA"
+ "Localizable-J490"
+ "MRAVEndpoint.addOutputDevicesWithUIDs"
+ "MRAVEndpoint.moveOutputDevicesWithUIDs"
+ "MRAVVolumeClientEndpointVolumeCategoryDidChangeNotification"
+ "MenuBar"
+ "NowPlayingPlatter"
+ "OB"
+ "SpeakerGroup"
+ "TVAndSpeaker"
+ "UIDs=(%@), group=%@"
+ "Update: %{public}@<%{public}@> localGroupID detected. Substituting picked localDevice "
+ "[MRNowPlayingPushTokenManager] requestStartToken"
+ "[MRNowPlayingPushTokenManager] requestStartToken failed: %{public}@"
+ "[MRSystemEndpointHomeKitUserObserver] Failed to connect to system endpoint %{public}@: %{public}@"
+ "[MRSystemEndpointHomeKitUserObserver] Failed to resolve system endpoint: %{public}@"
+ "[MRSystemEndpointHomeKitUserObserver] HomeKit user identifiers changed: %{public}@"
+ "[MRSystemEndpointHomeKitUserObserver] Retrying in %.0fs"
+ "[MRSystemEndpointHomeKitUserObserver] System endpoint changed, reloading"
+ "[MRSystemEndpointHomeKitUserObserver] System endpoint disconnected: %{public}@"
+ "addOutputDevicesWithUIDs.xpcInterface"
+ "airPlayBidirectionalAudioSessionID"
+ "airPlayServerConnectionInfo"
+ "com.apple.MediaRemote.MRSystemEndpointHomeKitUserObserver"
+ "com.apple.SoundScapes"
+ "com.apple.SoundScapesApp"
+ "com.apple.mediaremote.internal.activePlayerPathDidChange"
+ "groupedDeviceUID"
+ "hifispeaker.2"
+ "homeAccessory: %lu;"
+ "homeKitUserIdentifiers"
+ "homepod.2.and.homepod.mini.2.and.appletv.fill"
+ "moveOutputDevicesWithUIDs.xpcInterface"
+ "remoteSessionStalenessGraceInterval"
+ "requestDetails"
+ "resetUserSelectedEndpointOnLocalPlayback"
+ "speakerGroup: %lu;"
+ "sync_homekit_user"
+ "tv.and.hifispeaker.fill"
+ "tvAndSpeaker: %lu;"
+ "walledHomeAccessory: %lu;"
- "76,4363"
- "MRDeviceInfo *MRMediaRemoteServiceCopyDeviceInfo(MRMediaRemoteServiceRef, MRPlayerPath *__strong)"
- "O"
- "Trying to call CopyDeviceInfo from Daemon"
- "assertions"
- "iphone"
- "remoteSessionDefaultAssertionInterval"
```
