## SiriAudioFlowTools

> `/System/Library/FlowTools/Tools/SiriAudioFlowTools.flowtool/SiriAudioFlowTools`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_mpenum`
- `__DATA.__objc_data`

```diff

-3605.24.1.0.0
-  __TEXT.__text: 0x7a244
-  __TEXT.__auth_stubs: 0x1ca0
-  __TEXT.__objc_stubs: 0x4a0
-  __TEXT.__const: 0x7168
-  __TEXT.__constg_swiftt: 0x1518
-  __TEXT.__swift5_typeref: 0x1a1c
-  __TEXT.__swift5_reflstr: 0x15ef
-  __TEXT.__swift5_fieldmd: 0x192c
-  __TEXT.__swift5_assocty: 0x400
-  __TEXT.__swift5_proto: 0x5f8
-  __TEXT.__swift5_types: 0x1ac
-  __TEXT.__cstring: 0xc05
-  __TEXT.__swift5_capture: 0x1d4
-  __TEXT.__swift5_builtin: 0x14
+3610.10.2.11.1
+  __TEXT.__text: 0x8bf88
+  __TEXT.__auth_stubs: 0x20e0
+  __TEXT.__objc_stubs: 0x760
+  __TEXT.__const: 0x7798
+  __TEXT.__constg_swiftt: 0x175c
+  __TEXT.__swift5_typeref: 0x1dee
+  __TEXT.__swift5_reflstr: 0x176f
+  __TEXT.__swift5_fieldmd: 0x1b2c
+  __TEXT.__swift5_assocty: 0x418
+  __TEXT.__swift5_builtin: 0x28
+  __TEXT.__swift5_proto: 0x628
+  __TEXT.__swift5_types: 0x1d0
+  __TEXT.__cstring: 0xcb5
+  __TEXT.__swift5_capture: 0x258
   __TEXT.__swift5_mpenum: 0x6c
-  __TEXT.__oslogstring: 0x47e8
-  __TEXT.__swift_as_entry: 0x100
-  __TEXT.__swift_as_ret: 0x178
-  __TEXT.__swift_as_cont: 0xa0
-  __TEXT.__objc_classname: 0x1ef
-  __TEXT.__objc_methname: 0x410
-  __TEXT.__objc_methtype: 0x26
-  __TEXT.__swift5_protos: 0x50
-  __TEXT.__unwind_info: 0x1600
-  __TEXT.__eh_frame: 0x2c40
-  __DATA_CONST.__const: 0x3670
-  __DATA_CONST.__objc_classlist: 0x50
+  __TEXT.__oslogstring: 0x5278
+  __TEXT.__swift_as_entry: 0x138
+  __TEXT.__swift_as_ret: 0x1c8
+  __TEXT.__swift_as_cont: 0xd4
+  __TEXT.__objc_classname: 0x28f
+  __TEXT.__objc_methname: 0x5e3
+  __TEXT.__swift5_protos: 0x64
+  __TEXT.__objc_methtype: 0x46
+  __TEXT.__unwind_info: 0x1880
+  __TEXT.__eh_frame: 0x3328
+  __DATA_CONST.__const: 0x3bd0
+  __DATA_CONST.__objc_classlist: 0x68
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__auth_got: 0xe58
-  __DATA_CONST.__got: 0x548
-  __DATA_CONST.__auth_ptr: 0x22e8
-  __DATA.__objc_const: 0xae0
-  __DATA.__objc_selrefs: 0x128
+  __DATA_CONST.__auth_got: 0x1078
+  __DATA_CONST.__got: 0x678
+  __DATA_CONST.__auth_ptr: 0x2558
+  __DATA.__objc_const: 0xd88
+  __DATA.__objc_selrefs: 0x1d8
   __DATA.__objc_data: 0x140
-  __DATA.__data: 0x2628
-  __DATA.__bss: 0xa1c0
-  __DATA.__common: 0x268
+  __DATA.__data: 0x29f8
+  __DATA.__bss: 0xa540
+  __DATA.__common: 0x278
   - /System/Library/Frameworks/AppIntents.framework/AppIntents
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 1761
-  Symbols:   205
-  CStrings:  352
+  Functions: 1960
+  Symbols:   224
+  CStrings:  412
 
Symbols:
+ _NSSelectorFromString
+ _OBJC_CLASS_$_HMAccessory
+ _OBJC_CLASS_$_HMHome
+ _OBJC_CLASS_$_HMHomeManager
+ _OBJC_CLASS_$_HMMediaGroup
+ _OBJC_CLASS_$_HMMediaSystem
+ _OBJC_CLASS_$_HMMediaSystemComponent
+ _OBJC_CLASS_$_HMMutableHomeManagerConfiguration
+ _OBJC_CLASS_$_NSOperationQueue
+ _objc_retainAutorelease
+ _objc_retain_x27
+ _os_unfair_lock_lock
+ _os_unfair_lock_unlock
+ _swift_asyncLet_begin
+ _swift_asyncLet_finish
+ _swift_asyncLet_get
+ _swift_weakDestroy
+ _swift_weakInit
+ _swift_weakLoadStrong
CStrings:
+ "AudioContentSourceResolver.contentSource() - AudioSearch has no ranked results, content source unknown"
+ "AudioContentSourceResolver.contentSource() - SiriKit fallback entity is not for a 1P app, content source unknown"
+ "AudioContentSourceResolver.contentSource() - collection contentSource=%{public}d internalKind=%{public}s catalogIDCount=%{public}ld"
+ "AudioContentSourceResolver.contentSource() - contentSource=%{public}d matchedEntityId=%{bool,public}d rankedResultCount=%{public}ld"
+ "AudioContentSourceResolver.contentSource() - entity id is not a musicKit id, content source unknown"
+ "AudioContentSourceResolver.contentSource() - musicKit id contentSource=%{public}d"
+ "AudioContentSourceResolver.contentSource() - musicKit id has neither deviceLocalID nor catalogID, content source unknown"
+ "AudioContentSourceResolver.contentSource() - unknown RankingItem case: %s"
+ "HomeKitHomeSource.load() failed: %{public}s"
+ "HomeKitMediaSystemIdentifier.memberships() %{public}ld of %{public}ld route(s) in a media system, %{public}ld ms: %{private}s"
+ "HomeKitMediaSystemIdentifier.memberships() HomeKit not loaded within %{public}f s, not grouping"
+ "HomeKitMediaSystemIdentifier.startLoading() loading HomeKit"
+ "MediaSystemIdentifier"
+ "PlayAudioAppIntentExecutionStrategy.handleDestinationsAndWarmupAudioQueue() - connecting %{public}ld route(s), hostsPlaybackHere=%{bool,public}d"
+ "PlayAudioAppIntentExecutionStrategy.requestingDeviceAirPlayRouteId() - home-speaker request carried no originating route, SFA unavailable: hasAirPlayContext=%{bool,public}d"
+ "PlayAudioAppIntentExecutionStrategy.requestingDeviceAirPlayRouteId() - no SFA route: deviceIdiom=%{public}s, isCompanionPaired=%{bool,public}d"
+ "PlayAudioAppIntentExecutionStrategy.siriForAirPlayRouteId() - client has its own PlayAudioIntent, playback stays native"
+ "PlayAudioAppIntentExecutionStrategy.siriForAirPlayRouteId() - no client PlayAudioIntent for %{sensitive}s, AirPlaying back to the requesting device"
+ "PlayAudioAppIntentExecutionStrategy.siriForAirPlayRouteId() - residency lookup failed, skipping SFA route setup: %s"
+ "PlayAudioAppIntentExecutionStrategy.ttsOverlapDecision() - #CompanionWarmupDuringTTS sfa=%{bool,public}d"
+ "PlayAudioAppIntentExecutionStrategy.warmupAudioQueueIntent() - SFA: PlayAudioIntent runs on this device, warming up locally"
+ "PlayAudioAppIntentExecutionStrategy.warmupDuringTTS() - #HomePodWarmupDuringTTS end hasResult=%{bool,public}d companionPaired=%{bool,public}d"
+ "PlayAudioAppIntentExecutionStrategy.warmupDuringTTS() - #HomePodWarmupDuringTTS start companionPaired=%{bool,public}d"
+ "Smart Play can't start a third-party default music service"
+ "Smart Play could not start playback"
+ "SmartPlayTool.execute() default music service is third party: %{public}s"
+ "SmartPlayTool.execute() executorTraceID: %{public}s"
+ "SmartPlayTool.execute() failed: %{public}s"
+ "SmartPlayTool.execute() succeeded: %{public}s"
+ "ToolKitServiceProvider.getLocalToolDefinition() resolved local tool for %s: %s"
+ "WholeHouseAudioService.connectToSpeakers() connecting to %{public}ld route(s)"
+ "WholeHouseAudioService.connectToSpeakers() no route ids. Returning."
+ "WholeHouseAudioService.createSpeakerConnectionInvocation() runsOnThisDevice=%{bool,public}d"
+ "WholeHouseAudioService.hydrateMediaControlsDevices() hydrated %ld MediaControlsDevices"
+ "WholeHouseAudioService.hydrateMediaControlsDevices() hydrating MediaControlsDevice for route %s"
+ "WholeHouseAudioService.onePerMediaSystem() collapsed %{public}ld route(s) to %{public}ld"
+ "WholeHouseAudioService.resolveAllAccessories() resolved %ld accessories from groupRepresentation: %s"
+ "_TtC14SiriAudioTools13SmartPlayTool"
+ "_TtC14SiriAudioTools17HomeKitHomeSource"
+ "_TtC14SiriAudioTools28HomeKitMediaSystemIdentifier"
+ "_refreshBeforeDate:completionHandler:"
+ "accessory"
+ "audioDestinationIdentifier"
+ "audioGroupsController"
+ "components"
+ "destinationIdentifiers"
+ "deviceIdentifier"
+ "groups"
+ "homeManager"
+ "homes"
+ "initWithConfiguration:"
+ "initWithOptions:cachePolicy:"
+ "loadDeadline"
+ "makeSmartPlay"
+ "makeSource"
+ "mediaProfile"
+ "mediaSystems"
+ "memberships(forRouteIds:)"
+ "performSelector:"
+ "queue"
+ "respondsToSelector:"
+ "setContentSource:"
+ "setDelegateQueue:"
+ "setMaxConcurrentOperationCount:"
+ "setUnderlyingQueue:"
+ "state"
+ "uniqueIdentifier"
+ "v16@?0@\"NSError\"8"
+ "v8@?0"
+ "waitTimeout"
- "PlayAudioAppIntentExecutionStrategy.handleDestinations() - processing %ld destinations"
- "PlayAudioAppIntentExecutionStrategy.handleDestinationsAndWarmupAudioQueue() - handle destinations"
- "WholeHouseAudioService.connectToSpeakers() connecting to %ld accessories"
- "WholeHouseAudioService.convertAccessoriesToMediaControlsDevices() converted %ld MediaControlsDevices"
- "WholeHouseAudioService.convertAccessoriesToMediaControlsDevices() converting accessory %s to MediaControlsDevice"
- "WholeHouseAudioService.createSpeakerConnectionInvocation()..."
- "WholeHouseAudioService.handleDestinations() empty destinations. Returning."
- "WholeHouseAudioService.handleDestinations() no accessories resolved from destinations"
- "WholeHouseAudioService.handleDestinations() processing %ld destinations"
- "WholeHouseAudioService.resolveAllAccessories() resolved %ld accessories from groupRepresentation"
```
