## Announce

> `/System/Library/PrivateFrameworks/Announce.framework/Announce`

```diff

-331.0.0.0.0
-  __TEXT.__text: 0x3da18
-  __TEXT.__objc_methlist: 0x3220
-  __TEXT.__const: 0x1ca4
-  __TEXT.__cstring: 0x4069
-  __TEXT.__oslogstring: 0x201a
-  __TEXT.__gcc_except_tab: 0x4e8
-  __TEXT.__constg_swiftt: 0x820
-  __TEXT.__swift5_typeref: 0x90c
-  __TEXT.__swift5_builtin: 0x50
-  __TEXT.__swift5_mpenum: 0x10
-  __TEXT.__swift5_reflstr: 0x8d2
-  __TEXT.__swift5_fieldmd: 0x698
-  __TEXT.__swift5_assocty: 0x1d8
-  __TEXT.__swift5_proto: 0x128
-  __TEXT.__swift5_types: 0x78
-  __TEXT.__swift_as_entry: 0x38
-  __TEXT.__swift_as_ret: 0x40
-  __TEXT.__swift_as_cont: 0x78
-  __TEXT.__swift5_capture: 0x124
-  __TEXT.__unwind_info: 0x12f8
-  __TEXT.__eh_frame: 0x7e8
+344.3.1.0.0
+  __TEXT.__text: 0x40e88
+  __TEXT.__objc_methlist: 0x32c0
+  __TEXT.__const: 0x1fe4
+  __TEXT.__cstring: 0x4285
+  __TEXT.__oslogstring: 0x2157
+  __TEXT.__gcc_except_tab: 0x4fc
+  __TEXT.__swift5_typeref: 0x9ca
+  __TEXT.__swift5_reflstr: 0x907
+  __TEXT.__swift5_assocty: 0x1f0
+  __TEXT.__constg_swiftt: 0x8c8
+  __TEXT.__swift5_builtin: 0x64
+  __TEXT.__swift5_fieldmd: 0x6e4
+  __TEXT.__swift5_proto: 0x15c
+  __TEXT.__swift5_types: 0x88
+  __TEXT.__swift5_capture: 0xfc
+  __TEXT.__swift_as_entry: 0x40
+  __TEXT.__swift_as_ret: 0x4c
+  __TEXT.__swift_as_cont: 0x8c
+  __TEXT.__swift5_mpenum: 0x18
+  __TEXT.__unwind_info: 0x1498
+  __TEXT.__eh_frame: 0xa38
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xfc8
+  __DATA_CONST.__const: 0x1040
   __DATA_CONST.__objc_classlist: 0x190
   __DATA_CONST.__objc_catlist: 0x50
   __DATA_CONST.__objc_protolist: 0x150
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1c28
+  __DATA_CONST.__objc_selrefs: 0x1cc8
   __DATA_CONST.__objc_protorefs: 0x88
   __DATA_CONST.__objc_superrefs: 0xb8
-  __DATA_CONST.__got: 0x400
-  __AUTH_CONST.__const: 0x1480
-  __AUTH_CONST.__cfstring: 0x3080
-  __AUTH_CONST.__objc_const: 0x5610
+  __DATA_CONST.__got: 0x430
+  __AUTH_CONST.__const: 0x1628
+  __AUTH_CONST.__cfstring: 0x3120
+  __AUTH_CONST.__objc_const: 0x5680
   __AUTH_CONST.__objc_intobj: 0xf0
   __AUTH_CONST.__objc_floatobj: 0x10
   __AUTH_CONST.__objc_doubleobj: 0x110
-  __AUTH_CONST.__auth_got: 0x830
-  __AUTH.__objc_data: 0x1058
+  __AUTH_CONST.__auth_got: 0x888
+  __AUTH.__objc_data: 0x1080
   __AUTH.__data: 0x470
   __DATA.__objc_ivar: 0x238
-  __DATA.__data: 0x1260
-  __DATA.__bss: 0x2630
+  __DATA.__data: 0x12f0
+  __DATA.__bss: 0x2cb0
   __DATA.__common: 0x50
   __DATA_DIRTY.__objc_data: 0x800
   __DATA_DIRTY.__data: 0x120
   __DATA_DIRTY.__bss: 0x80
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
+  - /System/Library/Frameworks/ActivityKit.framework/ActivityKit
   - /System/Library/Frameworks/AppIntents.framework/AppIntents
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/Frameworks/Speech.framework/Speech
   - /System/Library/Frameworks/UIKit.framework/UIKit
   - /System/Library/PrivateFrameworks/AudioToolboxCore.framework/AudioToolboxCore
+  - /System/Library/PrivateFrameworks/CoreSpeech.framework/CoreSpeech
   - /System/Library/PrivateFrameworks/CoreUtilsSwift.framework/CoreUtilsSwift
   - /System/Library/PrivateFrameworks/HMFoundation.framework/HMFoundation
   - /System/Library/PrivateFrameworks/HomeMessagingUtils.framework/HomeMessagingUtils

   - /usr/lib/swift/libswiftCoreMIDI.dylib
   - /usr/lib/swift/libswiftDispatch.dylib
   - /usr/lib/swift/libswiftIntents.dylib
-  - /usr/lib/swift/libswiftMLCompute.dylib
   - /usr/lib/swift/libswiftMetal.dylib
-  - /usr/lib/swift/libswiftNaturalLanguage.dylib
   - /usr/lib/swift/libswiftOSLog.dylib
   - /usr/lib/swift/libswiftObjectiveC.dylib
   - /usr/lib/swift/libswiftQuartzCore.dylib

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: EC1CB83F-ED2A-3DAD-AE63-468D4DE16570
-  Functions: 1665
-  Symbols:   2435
-  CStrings:  706
+  UUID: 8E3872E6-E626-3657-A3E9-1024136BCCE0
+  Functions: 1767
+  Symbols:   2476
+  CStrings:  723
 
Symbols:
+ +[ANDevice isHomeAccessory]
+ +[AVAudioSession(Announce) an_fetchSiriAudioSessionIDWithCompletion:]
+ -[ANAnnounce dismissLiveActivityForAnnouncementIdentifiers:]
+ -[ANAnnounce dismissLiveActivityForAnnouncementIdentifiers:completionHandler:]
+ -[HMAccessory(Announce_PersonalSiri) an_isPersonalSiriEnabled]
+ GCC_except_table68
+ _ANDefaultDisableSiriKitIntentHandlersOnHomeAccessory
+ _ANDefaultUseAlternativeAudioSessionModeOnHomeAccessory
+ _ANLogHandleAccessory_Announce
+ _ANSettingKeyPathPersonalSiriEnabled
+ _OBJC_CLASS_$_CSAudioSessionController
+ __OBJC_$_CLASS_METHODS_HMAccessory(Announce_ObjC|Announce_PersonalSiri|Announce)
+ __OBJC_$_INSTANCE_METHODS_HMAccessory(Announce_ObjC|Announce_PersonalSiri|Announce)
+ ___36-[ANHomeManager(Home) homeWithName:]_block_invoke
+ ___36-[ANHomeManager(Home) homeWithName:]_block_invoke_2
+ ___36-[ANHomeManager(Home) homeWithName:]_block_invoke_3
+ ___60-[ANAnnounce dismissLiveActivityForAnnouncementIdentifiers:]_block_invoke
+ ___69+[AVAudioSession(Announce) an_fetchSiriAudioSessionIDWithCompletion:]_block_invoke
+ ___78-[ANAnnounce dismissLiveActivityForAnnouncementIdentifiers:completionHandler:]_block_invoke
+ ___block_descriptor_32_e16_B16?0"HMHome"8l
+ ___block_descriptor_40_e8_32bs_e20_v20?0I8"NSError"12ls32l8
+ ___block_descriptor_40_e8_32s_e16_B16?0"HMHome"8ls32l8
+ ___kCFBooleanTrue
+ ___swift_destroy_boxed_opaque_existential_1
+ ___swift_memcpy25_8
+ ___swift_memcpy8_8
+ ___swift_project_boxed_opaque_existential_1
+ _associated conformance 8Announce30IntercomLiveActivityAttributesV0D3Kit0dE0AA12ContentStateAdEP_SE
+ _associated conformance 8Announce30IntercomLiveActivityAttributesV0D3Kit0dE0AA12ContentStateAdEP_SH
+ _associated conformance 8Announce30IntercomLiveActivityAttributesV0D3Kit0dE0AA12ContentStateAdEP_Se
+ _associated conformance 8Announce30IntercomLiveActivityAttributesV0D3Kit0dE0AASE
+ _associated conformance 8Announce30IntercomLiveActivityAttributesV0D3Kit0dE0AASe
+ _associated conformance 8Announce30IntercomLiveActivityAttributesV10CodingKeys33_AB963DE31D8BD3201F542F0C8F6D726ELLOs0F3KeyAAs23CustomStringConvertible
+ _associated conformance 8Announce30IntercomLiveActivityAttributesV10CodingKeys33_AB963DE31D8BD3201F542F0C8F6D726ELLOs0F3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 8Announce30IntercomLiveActivityAttributesV12ContentStateV10CodingKeys33_AB963DE31D8BD3201F542F0C8F6D726ELLOSHAASQ
+ _associated conformance 8Announce30IntercomLiveActivityAttributesV12ContentStateV10CodingKeys33_AB963DE31D8BD3201F542F0C8F6D726ELLOs0H3KeyAAs23CustomStringConvertible
+ _associated conformance 8Announce30IntercomLiveActivityAttributesV12ContentStateV10CodingKeys33_AB963DE31D8BD3201F542F0C8F6D726ELLOs0H3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 8Announce30IntercomLiveActivityAttributesV12ContentStateVSHAASQ
+ _swift_deletedAsyncMethodErrorTu
+ _symbolic $s11ActivityKit0A10AttributesP
+ _symbolic SS4room_t
+ _symbolic Sccy__________G s6UInt32V s5NeverO
+ _symbolic _____ 8Announce27PersonaSharedUserIDResolverV
+ _symbolic _____ 8Announce30IntercomLiveActivityAttributesV
+ _symbolic _____ 8Announce30IntercomLiveActivityAttributesV10CodingKeys33_AB963DE31D8BD3201F542F0C8F6D726ELLO
+ _symbolic _____ 8Announce30IntercomLiveActivityAttributesV12ContentStateV
+ _symbolic _____ 8Announce30IntercomLiveActivityAttributesV12ContentStateV10CodingKeys33_AB963DE31D8BD3201F542F0C8F6D726ELLO
+ _symbolic _____ySSG s11_SetStorageC
+ _symbolic _____y_____G s22KeyedDecodingContainerV 8Announce30IntercomLiveActivityAttributesV12ContentStateV10CodingKeys33_AB963DE31D8BD3201F542F0C8F6D726ELLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 8Announce30IntercomLiveActivityAttributesV10CodingKeys33_AB963DE31D8BD3201F542F0C8F6D726ELLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 8Announce30IntercomLiveActivityAttributesV12ContentStateV10CodingKeys33_AB963DE31D8BD3201F542F0C8F6D726ELLO
+ _type_layout_string 8Announce30IntercomLiveActivityAttributesV12ContentStateV
- __OBJC_$_CLASS_METHODS_HMAccessory(Announce_ObjC|Announce)
- __OBJC_$_INSTANCE_METHODS_HMAccessory(Announce_ObjC|Announce)
- ___swift_memcpy24_8
- __swift_FORCE_LOAD_$_swiftMLCompute
- __swift_FORCE_LOAD_$_swiftMLCompute_$_Announce
- __swift_FORCE_LOAD_$_swiftNaturalLanguage
- __swift_FORCE_LOAD_$_swiftNaturalLanguage_$_Announce
- _associated conformance 8Announce27SendAnnouncementIntentErrorOSHAASQ
- _objc_retain_x27
- _symbolic So17ANPlaybackCommandC
- _symbolic _____ 8Announce27SendAnnouncementIntentErrorO
CStrings:
+ "%@Failed to fetch Siri audio session ID. Error = %@"
+ "%@Personal Siri Enabled Setting For Accessory %@: %d"
+ "%@Personal Siri enabled setting not found in data source for accessory %@, defaulting to YES"
+ "%@Personal Siri settings not found in data source for accessory %@, defaulting to YES"
+ "%@Siri audio session ID = %u"
+ "-[ANAnnounce dismissLiveActivityForAnnouncementIdentifiers:]_block_invoke"
+ "-[ANAnnounce dismissLiveActivityForAnnouncementIdentifiers:completionHandler:]_block_invoke"
+ "Announce is DISABLED For Accessory %@ because it does not support Announce"
+ "AnnouncementIdentifiers="
+ "B16@?0@\"HMHome\"8"
+ "[BOOL] Disable SiriKit Intent Handlers on HomeAccessory"
+ "[BOOL] Use Alternative Audio Session Mode on HomeAccessory"
+ "announcementIdentifiers"
+ "disable_sirikit_intent_handlers_on_homeaccessory"
+ "launchLiveActivity"
+ "root.siri.personalSiriEnabled"
+ "use_alternative_audio_mode_on_homeaccessory"
+ "v20@?0I8@\"NSError\"12"
- "Not waiting for playback to complete. Returning success early."
```
