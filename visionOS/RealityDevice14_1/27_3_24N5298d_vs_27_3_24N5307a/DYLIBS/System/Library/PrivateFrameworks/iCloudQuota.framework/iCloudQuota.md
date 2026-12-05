## iCloudQuota

> `/System/Library/PrivateFrameworks/iCloudQuota.framework/iCloudQuota`

```diff

-301.24.2.7.1
-  __TEXT.__text: 0x7c5bc
-  __TEXT.__objc_methlist: 0x5a3c
-  __TEXT.__const: 0x1388
-  __TEXT.__cstring: 0x5180
-  __TEXT.__oslogstring: 0x86a9
-  __TEXT.__gcc_except_tab: 0x5d8
-  __TEXT.__dlopen_cstrs: 0x46d
+301.24.2.9.0
+  __TEXT.__text: 0x7fcac
+  __TEXT.__objc_methlist: 0x5b5c
+  __TEXT.__const: 0x1548
+  __TEXT.__cstring: 0x5370
+  __TEXT.__oslogstring: 0x8a19
+  __TEXT.__gcc_except_tab: 0x5f8
+  __TEXT.__dlopen_cstrs: 0x52f
   __TEXT.__ustring: 0xe
-  __TEXT.__swift5_typeref: 0x7f8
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
-  __TEXT.__unwind_info: 0x1ea8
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
+  __TEXT.__unwind_info: 0x1fd8
+  __TEXT.__eh_frame: 0x1608
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xb78
-  __DATA_CONST.__objc_classlist: 0x3b8
+  __DATA_CONST.__const: 0xc68
+  __DATA_CONST.__objc_classlist: 0x3d0
   __DATA_CONST.__objc_catlist: 0x28
   __DATA_CONST.__objc_protolist: 0x50
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3088
+  __DATA_CONST.__objc_selrefs: 0x3160
   __DATA_CONST.__objc_protorefs: 0x18
-  __DATA_CONST.__objc_superrefs: 0x298
+  __DATA_CONST.__objc_superrefs: 0x2a0
   __DATA_CONST.__objc_arraydata: 0x730
-  __DATA_CONST.__got: 0x830
-  __AUTH_CONST.__const: 0x28a0
-  __AUTH_CONST.__cfstring: 0x6740
-  __AUTH_CONST.__objc_const: 0xb650
+  __DATA_CONST.__got: 0x848
+  __AUTH_CONST.__const: 0x2b30
+  __AUTH_CONST.__cfstring: 0x6980
+  __AUTH_CONST.__objc_const: 0xb8d0
   __AUTH_CONST.__objc_intobj: 0x9c0
   __AUTH_CONST.__objc_dictobj: 0x1b8
   __AUTH_CONST.__objc_arrayobj: 0xa8
-  __AUTH_CONST.__auth_got: 0xc80
-  __AUTH.__objc_data: 0x1498
-  __AUTH.__data: 0x5f0
-  __DATA.__objc_ivar: 0x6c4
-  __DATA.__data: 0x598
-  __DATA.__bss: 0x1170
+  __AUTH_CONST.__auth_got: 0xca0
+  __AUTH.__objc_data: 0x1540
+  __AUTH.__data: 0x690
+  __DATA.__objc_ivar: 0x6d0
+  __DATA.__data: 0x5b8
+  __DATA.__bss: 0x1300
   __DATA.__common: 0x10
   __DATA_DIRTY.__objc_data: 0x12b0
   __DATA_DIRTY.__data: 0x278
-  __DATA_DIRTY.__bss: 0x270
+  __DATA_DIRTY.__bss: 0x280
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 3089
-  Symbols:   4393
-  CStrings:  1643
+  Functions: 3188
+  Symbols:   4472
+  CStrings:  1687
 
Symbols:
+ +[ICQAgeRangeSnapshot _snapshotForAccount:]
+ +[ICQAgeRangeSnapshot completionAddingSnapshotForAccount:completion:]
+ +[ICQAgeRangeSnapshot snapshotFromReply:]
+ +[ICQSiriAICapabilityReader _capabilityFromReplyValue:errorCode:error:]
+ +[ICQSiriAICapabilityReader _capabilityRunningInIND:timeout:localRead:connectionProvider:completion:]
+ +[ICQSiriAICapabilityReader _capabilityWithAccountIsAdult:availabilityFound:capableIgnoringUserSetting:capableAndAccessRestricted:]
+ +[ICQSiriAICapabilityReader _capabilityWithAgeRange:altDSID:availabilityReader:error:]
+ +[ICQSiriAICapabilityReader _capabilityWithDaemonConnection:timeout:completion:]
+ +[ICQSiriAICapabilityReader _completionWithTimeout:onComplete:completion:]
+ +[ICQSiriAICapabilityReader capabilityWithCompletion:]
+ +[ICQSiriAICapabilityReader currentCapabilityWithError:]
+ +[ICQSiriAICapabilityReader nameForErrorCode:]
+ -[ICQAgeRangeSnapshot .cxx_destruct]
+ -[ICQAgeRangeSnapshot ageRange]
+ -[ICQAgeRangeSnapshot altDSID]
+ -[ICQAgeRangeSnapshot description]
+ -[ICQAgeRangeSnapshot initWithAgeRange:altDSID:]
+ -[ICQAgeRangeSnapshot isAdultForAltDSID:]
+ -[ICQOfferManager ageRangeSnapshot]
+ -[ICQOfferManager setAgeRangeSnapshot:]
+ _AssistantServicesLibraryCore.frameworkLibrary
+ _ICQSiriAICapabilityDaemonTimeout
+ _ICQSiriAICapabilityErrorDomain
+ _ICQSiriAICapabilityFail
+ _ICQSiriAICapabilityMakeError
+ _OBJC_CLASS_$_AKAccountManager
+ _OBJC_CLASS_$_ICQAgeRangeSnapshot
+ _OBJC_CLASS_$_ICQSiriAICapabilityReader
+ _OBJC_IVAR_$_ICQAgeRangeSnapshot._ageRange
+ _OBJC_IVAR_$_ICQAgeRangeSnapshot._altDSID
+ _OBJC_IVAR_$_ICQOfferManager._ageRangeSnapshot
+ _OBJC_METACLASS_$_ICQAgeRangeSnapshot
+ _OBJC_METACLASS_$_ICQSiriAICapabilityReader
+ __DATA__TtC11iCloudQuota32RealEnhancedSiriCapabilityReader
+ __METACLASS_DATA__TtC11iCloudQuota32RealEnhancedSiriCapabilityReader
+ __OBJC_$_CLASS_METHODS_ICQAgeRangeSnapshot
+ __OBJC_$_CLASS_METHODS_ICQSiriAICapabilityReader
+ __OBJC_$_INSTANCE_METHODS_ICQAgeRangeSnapshot
+ __OBJC_$_INSTANCE_VARIABLES_ICQAgeRangeSnapshot
+ __OBJC_$_PROP_LIST_ICQAgeRangeSnapshot
+ __OBJC_CLASS_RO_$_ICQAgeRangeSnapshot
+ __OBJC_CLASS_RO_$_ICQSiriAICapabilityReader
+ __OBJC_METACLASS_RO_$_ICQAgeRangeSnapshot
+ __OBJC_METACLASS_RO_$_ICQSiriAICapabilityReader
+ ___101+[ICQSiriAICapabilityReader _capabilityRunningInIND:timeout:localRead:connectionProvider:completion:]_block_invoke
+ ___54+[ICQSiriAICapabilityReader capabilityWithCompletion:]_block_invoke
+ ___54+[ICQSiriAICapabilityReader capabilityWithCompletion:]_block_invoke_2
+ ___56+[ICQSiriAICapabilityReader currentCapabilityWithError:]_block_invoke
+ ___69+[ICQAgeRangeSnapshot completionAddingSnapshotForAccount:completion:]_block_invoke
+ ___74+[ICQSiriAICapabilityReader _completionWithTimeout:onComplete:completion:]_block_invoke
+ ___74+[ICQSiriAICapabilityReader _completionWithTimeout:onComplete:completion:]_block_invoke_2
+ ___80+[ICQSiriAICapabilityReader _capabilityWithDaemonConnection:timeout:completion:]_block_invoke
+ ___AssistantServicesLibraryCore_block_invoke
+ ___block_descriptor_32_e25_"INDaemonConnection"8?0l
+ ___block_descriptor_40_e13_B24?0^B8^B16lu32l8
+ ___block_descriptor_40_e9_q16?0^8l
+ ___block_descriptor_48_e8_32bs40bs_e5_v8?0l
+ ___block_descriptor_48_e8_32bs_e11_v24?0q8q16l
+ ___block_descriptor_48_e8_32s40bs_e20_v24?0q8"NSError"16l
+ ___block_descriptor_56_e8_32bs40r_e5_v8?0l
+ ___block_descriptor_56_e8_32r40r48r_e20_v24?0q8"NSError"16l
+ ___block_descriptor_56_e8_32s40bs_e34_v24?0"NSDictionary"8"NSError"16l
+ ___copy_helper_block_e8_32b40b
+ ___copy_helper_block_e8_32r40r48r
+ ___destroy_helper_block_e8_32r40r48r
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
CStrings:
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
+ "Malformed age range in the default-offer reply: %@"
+ "No IdMS account (error: %@); age range snapshot is Unknown"
+ "No altDSID on account %@; no age range snapshot"
+ "NoPrimaryAccount"
+ "Read age range %{private}lu from the default-offer reply"
+ "UnknownError%ld"
+ "UnrecognizedReply"
+ "X-Apple-iCloud-Device-Enhanced-Siri-Capable"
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
+ "com.apple.iCloudQuota.SiriAICapability"
+ "com.apple.iCloudQuota.siriAICapability"
+ "iCloudNotificationAgent"
+ "ind"
+ "nil"
+ "present"
+ "q16@?0^@8"
+ "softlink:o:path:/System/Library/PrivateFrameworks/AssistantServices.framework/AssistantServices"
+ "unknown"
+ "v24@?0q8q16"
```
