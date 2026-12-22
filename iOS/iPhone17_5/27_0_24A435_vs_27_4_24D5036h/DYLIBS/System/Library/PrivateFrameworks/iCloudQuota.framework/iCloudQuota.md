## iCloudQuota

> `/System/Library/PrivateFrameworks/iCloudQuota.framework/iCloudQuota`

```diff

-301.24.0.27.0
-  __TEXT.__text: 0x7be34
-  __TEXT.__objc_methlist: 0x59cc
-  __TEXT.__const: 0x1378
-  __TEXT.__cstring: 0x5050
-  __TEXT.__oslogstring: 0x8999
-  __TEXT.__gcc_except_tab: 0x5a8
-  __TEXT.__dlopen_cstrs: 0x3b5
-  __TEXT.__ustring: 0x4
-  __TEXT.__swift5_typeref: 0x7f8
+301.24.2.10.0
+  __TEXT.__text: 0x817cc
+  __TEXT.__objc_methlist: 0x5c0c
+  __TEXT.__const: 0x1548
+  __TEXT.__cstring: 0x52e0
+  __TEXT.__oslogstring: 0x9019
+  __TEXT.__gcc_except_tab: 0x5e0
+  __TEXT.__dlopen_cstrs: 0x4d9
+  __TEXT.__ustring: 0xe
+  __TEXT.__swift5_typeref: 0x860
   __TEXT.__swift5_capture: 0x39c
-  __TEXT.__swift5_reflstr: 0x2f1
-  __TEXT.__swift5_assocty: 0x90
-  __TEXT.__constg_swiftt: 0x788
-  __TEXT.__swift5_fieldmd: 0x3c8
-  __TEXT.__swift5_proto: 0x94
-  __TEXT.__swift5_types: 0x5c
-  __TEXT.__swift_as_entry: 0x80
-  __TEXT.__swift_as_ret: 0x84
-  __TEXT.__swift_as_cont: 0xe0
-  __TEXT.__swift5_protos: 0x1c
-  __TEXT.__swift5_builtin: 0x28
-  __TEXT.__unwind_info: 0x1ec0
-  __TEXT.__eh_frame: 0x1500
+  __TEXT.__swift5_reflstr: 0x331
+  __TEXT.__swift5_assocty: 0xa8
+  __TEXT.__constg_swiftt: 0x820
+  __TEXT.__swift5_fieldmd: 0x428
+  __TEXT.__swift5_proto: 0xa4
+  __TEXT.__swift5_types: 0x68
+  __TEXT.__swift_as_entry: 0x94
+  __TEXT.__swift_as_ret: 0x94
+  __TEXT.__swift_as_cont: 0x120
+  __TEXT.__swift5_protos: 0x20
+  __TEXT.__swift5_builtin: 0x3c
+  __TEXT.__unwind_info: 0x2030
+  __TEXT.__eh_frame: 0x1608
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1e68
-  __DATA_CONST.__objc_classlist: 0x3b8
+  __DATA_CONST.__const: 0x20b0
+  __DATA_CONST.__objc_classlist: 0x3d8
   __DATA_CONST.__objc_catlist: 0x28
-  __DATA_CONST.__objc_protolist: 0x50
+  __DATA_CONST.__objc_protolist: 0x58
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3088
+  __DATA_CONST.__objc_selrefs: 0x3200
   __DATA_CONST.__objc_protorefs: 0x18
-  __DATA_CONST.__objc_superrefs: 0x290
+  __DATA_CONST.__objc_superrefs: 0x2a0
   __DATA_CONST.__objc_arraydata: 0x730
-  __DATA_CONST.__got: 0x828
-  __AUTH_CONST.__const: 0x1450
-  __AUTH_CONST.__cfstring: 0x6680
-  __AUTH_CONST.__objc_const: 0xb5b0
+  __DATA_CONST.__got: 0x838
+  __AUTH_CONST.__const: 0x15e0
+  __AUTH_CONST.__cfstring: 0x69a0
+  __AUTH_CONST.__objc_const: 0xbcc0
   __AUTH_CONST.__objc_intobj: 0x9a8
   __AUTH_CONST.__objc_dictobj: 0x1b8
   __AUTH_CONST.__objc_arrayobj: 0xa8
-  __AUTH_CONST.__auth_got: 0xc80
-  __AUTH.__objc_data: 0x1678
-  __AUTH.__data: 0x5f0
-  __DATA.__objc_ivar: 0x6b4
-  __DATA.__data: 0x5a8
-  __DATA.__bss: 0x1150
+  __AUTH_CONST.__auth_got: 0xca0
+  __AUTH.__objc_data: 0x1770
+  __AUTH.__data: 0x690
+  __DATA.__objc_ivar: 0x6d0
+  __DATA.__data: 0x618
+  __DATA.__bss: 0x12e0
   __DATA.__common: 0x10
   __DATA_DIRTY.__objc_data: 0x10d0
   __DATA_DIRTY.__data: 0x278
-  __DATA_DIRTY.__bss: 0x268
+  __DATA_DIRTY.__bss: 0x288
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: E63E62B7-D906-3365-A071-384A0271F17B
-  Functions: 3036
-  Symbols:   4340
-  CStrings:  1644
+  UUID: 0A33D855-2AD6-3D30-9B97-E7F18C56A528
+  Functions: 3160
+  Symbols:   4456
+  CStrings:  1706
 
Symbols:
+ +[ICQAgeRangeSnapshot _snapshotForAccount:]
+ +[ICQAgeRangeSnapshot completionAddingSnapshotForAccount:completion:]
+ +[ICQAgeRangeSnapshot snapshotFromReply:]
+ +[ICQOffer _appendAdopterBannerSpecificationsFromEntries:source:to:]
+ +[ICQOffer(Internal) adopterBannerSpecificationsFromServerDictionary:]
+ +[ICQSiriAICapabilityReader _capabilityFromReplyValue:errorCode:error:]
+ +[ICQSiriAICapabilityReader _capabilityRunningInIND:timeout:localRead:connectionProvider:completion:]
+ +[ICQSiriAICapabilityReader _capabilityWithAccountIsAdult:availabilityFound:capableIgnoringUserSetting:capableAndAccessRestricted:]
+ +[ICQSiriAICapabilityReader _capabilityWithAgeRange:altDSID:availabilityReader:error:]
+ +[ICQSiriAICapabilityReader _capabilityWithDaemonConnection:timeout:completion:]
+ +[ICQSiriAICapabilityReader _completionWithTimeout:onComplete:completion:]
+ +[ICQSiriAICapabilityReader capabilityWithCompletion:]
+ +[ICQSiriAICapabilityReader currentCapabilityWithError:]
+ +[ICQSiriAICapabilityReader nameForErrorCode:]
+ +[_ICQDeviceInfo _canFillTemplate:words:]
+ +[_ICQDeviceInfo filledTemplate:itemCount:albumName:]
+ +[_ICQDeviceInfo filledTemplateForItemCount:albumName:lookup:]
+ +[_ICQDeviceInfo normalizedAlbumName:]
+ +[_ICQDeviceInfo normalizedPendingItemsCount:]
+ +[_ICQDeviceInfo wordsToReplaceForItemCount:albumName:]
+ +[_ICQHelperFunctions fillTemplate:words:]
+ -[ICQAgeRangeSnapshot .cxx_destruct]
+ -[ICQAgeRangeSnapshot ageRange]
+ -[ICQAgeRangeSnapshot altDSID]
+ -[ICQAgeRangeSnapshot description]
+ -[ICQAgeRangeSnapshot initWithAgeRange:altDSID:]
+ -[ICQAgeRangeSnapshot isAdultForAltDSID:]
+ -[ICQNotifyDeleteReporter .cxx_destruct]
+ -[ICQNotifyDeleteReporter initWithAccount:]
+ -[ICQNotifyDeleteReporter reportDeleteWithSuccess:bundleId:completion:]
+ -[ICQOffer exactMessageSpecificationForReason:bundleId:]
+ -[ICQOffer inAppAlertKeyForReason:bundleId:placement:]
+ -[ICQOfferManager _debugMockRegularOfferIfEnabled]
+ -[ICQOfferManager ageRangeSnapshot]
+ -[ICQOfferManager setAgeRangeSnapshot:]
+ -[ICQRemoteContext placementSceneIdentifier]
+ -[ICQRemoteContext setPlacementSceneIdentifier:]
+ -[_ICQAlertSpecification messageWithKey:]
+ -[_ICQAlertSpecification titleWithKey:]
+ -[_ICQBannerSpecification appId]
+ GCC_except_table37
+ GCC_except_table52
+ GCC_except_table70
+ _AssistantServicesLibraryCore.frameworkLibrary
+ _ICQBannerSourceAppFeatureMessagingInfo
+ _ICQSiriAICapabilityDaemonTimeout
+ _ICQSiriAICapabilityErrorDomain
+ _ICQSiriAICapabilityFail
+ _ICQSiriAICapabilityMakeError
+ _OBJC_CLASS_$_AKAccountManager
+ _OBJC_CLASS_$_ICQAgeRangeSnapshot
+ _OBJC_CLASS_$_ICQNotifyDeleteReporter
+ _OBJC_CLASS_$_ICQSiriAICapabilityReader
+ _OBJC_IVAR_$_ICQAgeRangeSnapshot._ageRange
+ _OBJC_IVAR_$_ICQAgeRangeSnapshot._altDSID
+ _OBJC_IVAR_$_ICQNotifyDeleteReporter._account
+ _OBJC_IVAR_$_ICQOfferManager._ageRangeSnapshot
+ _OBJC_IVAR_$_ICQRemoteContext._placementSceneIdentifier
+ _OBJC_IVAR_$__ICQAlertSpecification._messageTemplates
+ _OBJC_IVAR_$__ICQAlertSpecification._titleTemplates
+ _OBJC_METACLASS_$_ICQAgeRangeSnapshot
+ _OBJC_METACLASS_$_ICQNotifyDeleteReporter
+ _OBJC_METACLASS_$_ICQSiriAICapabilityReader
+ __DATA__TtC11iCloudQuota32RealEnhancedSiriCapabilityReader
+ __METACLASS_DATA__TtC11iCloudQuota32RealEnhancedSiriCapabilityReader
+ __OBJC_$_CLASS_METHODS_ICQAgeRangeSnapshot
+ __OBJC_$_CLASS_METHODS_ICQSiriAICapabilityReader
+ __OBJC_$_INSTANCE_METHODS_ICQAgeRangeSnapshot
+ __OBJC_$_INSTANCE_METHODS_ICQNotifyDeleteReporter
+ __OBJC_$_INSTANCE_VARIABLES_ICQAgeRangeSnapshot
+ __OBJC_$_INSTANCE_VARIABLES_ICQNotifyDeleteReporter
+ __OBJC_$_PROP_LIST_ICQAgeRangeSnapshot
+ __OBJC_$_PROP_LIST_ICQNotifyDeleteReporter
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_ICQNotifyDeleteReporting
+ __OBJC_$_PROTOCOL_METHOD_TYPES_ICQNotifyDeleteReporting
+ __OBJC_$_PROTOCOL_REFS_ICQNotifyDeleteReporting
+ __OBJC_CLASS_PROTOCOLS_$_ICQNotifyDeleteReporter
+ __OBJC_CLASS_RO_$_ICQAgeRangeSnapshot
+ __OBJC_CLASS_RO_$_ICQNotifyDeleteReporter
+ __OBJC_CLASS_RO_$_ICQSiriAICapabilityReader
+ __OBJC_LABEL_PROTOCOL_$_ICQNotifyDeleteReporting
+ __OBJC_METACLASS_RO_$_ICQAgeRangeSnapshot
+ __OBJC_METACLASS_RO_$_ICQNotifyDeleteReporter
+ __OBJC_METACLASS_RO_$_ICQSiriAICapabilityReader
+ __OBJC_PROTOCOL_$_ICQNotifyDeleteReporting
+ ___101+[ICQSiriAICapabilityReader _capabilityRunningInIND:timeout:localRead:connectionProvider:completion:]_block_invoke
+ ___42+[_ICQHelperFunctions fillTemplate:words:]_block_invoke
+ ___54+[ICQSiriAICapabilityReader capabilityWithCompletion:]_block_invoke
+ ___54+[ICQSiriAICapabilityReader capabilityWithCompletion:]_block_invoke_2
+ ___56+[ICQSiriAICapabilityReader currentCapabilityWithError:]_block_invoke
+ ___69+[ICQAgeRangeSnapshot completionAddingSnapshotForAccount:completion:]_block_invoke
+ ___71-[ICQNotifyDeleteReporter reportDeleteWithSuccess:bundleId:completion:]_block_invoke
+ ___74+[ICQSiriAICapabilityReader _completionWithTimeout:onComplete:completion:]_block_invoke
+ ___74+[ICQSiriAICapabilityReader _completionWithTimeout:onComplete:completion:]_block_invoke_2
+ ___80+[ICQSiriAICapabilityReader _capabilityWithDaemonConnection:timeout:completion:]_block_invoke
+ ___80+[ICQSiriAICapabilityReader _capabilityWithDaemonConnection:timeout:completion:]_block_invoke_2
+ ___AssistantServicesLibraryCore_block_invoke
+ ___block_descriptor_32_e25_"INDaemonConnection"8?0l
+ ___block_descriptor_32_e31_q24?0"NSString"8"NSString"16l
+ ___block_descriptor_40_e13_B24?0^B8^B16lu32l8
+ ___block_descriptor_40_e9_q16?0^8l
+ ___block_descriptor_48_e8_32bs40bs_e5_v8?0ls32l8s40l8
+ ___block_descriptor_48_e8_32bs_e11_v24?0q8q16ls32l8
+ ___block_descriptor_48_e8_32s40bs_e20_v24?0q8"NSError"16ls32l8s40l8
+ ___block_descriptor_56_e8_32bs40r_e5_v8?0lr40l8s32l8
+ ___block_descriptor_56_e8_32r40r48r_e20_v24?0q8"NSError"16lr32l8r40l8r48l8
+ ___block_descriptor_56_e8_32s40bs_e34_v24?0"NSDictionary"8"NSError"16ls32l8s40l8
+ ___block_descriptor_56_e8_32s40bs_e5_v8?0ls40l8s32l8
+ ___getAFSiriAvailabilityClass_block_invoke
+ _associated conformance 11iCloudQuota25ICQEnhancedSiriCapabilityOSHAASQ
+ _audit_stringAssistantServices
+ _getAFSiriAvailabilityClass.softClass
+ _swift_asyncLet_begin
+ _swift_asyncLet_finish
+ _swift_asyncLet_get
+ _swift_bridgeObjectRelease_n
+ _symbolic $s11iCloudQuota32ICQEnhancedSiriCapabilityReadingP
+ _symbolic Sccy___________pG So19ICQSiriAICapabilityV s5ErrorP
+ _symbolic _____ 11iCloudQuota25ICQEnhancedSiriCapabilityO
+ _symbolic _____ 11iCloudQuota32RealEnhancedSiriCapabilityReaderC
+ _symbolic _____ So19ICQSiriAICapabilityV
+ _symbolic ______p 11iCloudQuota32ICQEnhancedSiriCapabilityReadingP
- GCC_except_table30
- GCC_except_table35
- GCC_except_table36
- GCC_except_table51
- GCC_except_table69
- GCC_except_table71
CStrings:
+ "%$AlbumName"
+ "%{public}@ has no value, skipping the template"
+ "<%@: ageRange %lu>"
+ "@\"INDaemonConnection\"8@?0"
+ "AFSiriAvailability"
+ "AccountNotAdult"
+ "Added age range %{private}lu to the default-offer reply"
+ "AgeRangeUnknown"
+ "AssistantServicesMissing"
+ "AvailabilityNotPublished"
+ "B24@?0^B8^B16"
+ "DaemonConnectionFailed"
+ "DaemonTimedOut"
+ "DaemonUnsupported"
+ "Default-offer reply has no age range"
+ "Default-offer reply sent without an age range (reply: %{public}@, error: %@)"
+ "Failed to report delete with error: %@"
+ "ICQBannerSourceAppFeatureMessagingInfo"
+ "Malformed age range in the default-offer reply: %@"
+ "No IdMS account (error: %@); age range snapshot is Unknown"
+ "No altDSID on account %@; no age range snapshot"
+ "No appFeatureMessagingInfo entry for reason: %{public}@, placement: %{public}@, bundleId: %{public}@ in offer %{public}@"
+ "NoPrimaryAccount"
+ "Read age range %{private}lu from the default-offer reply"
+ "Returning icqctl debug mock offer for bundle %@: %@"
+ "UnknownError%ld"
+ "UnrecognizedReply"
+ "X-Apple-iCloud-Device-Enhanced-Siri-Capable"
+ "XPC error connecting to ind daemon."
+ "[SiriAI] Age range %{private}lu"
+ "[SiriAI] AssistantServices or AFSiriAvailability is missing; sending unknown"
+ "[SiriAI] No Siri availability could be read"
+ "[SiriAI] No capability within %.1f s; sending unknown"
+ "[SiriAI] Read capability %{private}ld"
+ "[SiriAI] ind call failed: %@"
+ "[SiriAI] ind sent unrecognized capability %ld, error code %{private}ld; sending unknown"
+ "[UpsellSignals] Enhanced Siri capability unknown: %{private}s"
+ "[UpsellSignals] enhancedSiriCapable=%{private}s process=%{public}s"
+ "_ICQAgeRangeSnapshot"
+ "`"
+ "ageRange"
+ "albumName is empty or whitespace, treating as nil"
+ "appFeatureMessagingInfo entry for reason: %{public}@, placement: %{public}@ in offer %{public}@ has an alertKey of unexpected type %{public}@"
+ "appFeatureMessagingInfo entry for reason: %{public}@, placement: %{public}@ in offer %{public}@ has no SHOW_INLINE_ALERT link with an alertKey"
+ "com.apple.iCloudQuota.SiriAICapability"
+ "com.apple.iCloudQuota.siriAICapability"
+ "contextBasedMesg"
+ "contextBasedTitle"
+ "debug-mock-offer"
+ "iCloudNotificationAgent"
+ "ind"
+ "nil"
+ "pendingItemsCount %@ is too low, treating as nil"
+ "placementSceneIdentifier"
+ "present"
+ "q16@?0^@8"
+ "q24@?0@\"NSString\"8@\"NSString\"16"
+ "reportDeleteWithSuccess:bundleId:completion: called by %{public}@ with success: %d."
+ "softlink:o:path:/System/Library/PrivateFrameworks/AssistantServices.framework/AssistantServices"
+ "unknown"
+ "v24@?0q8q16"
+ "\u2068%@\u2069"
```
