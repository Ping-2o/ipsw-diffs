## FeedbackService

> `/System/Library/PrivateFrameworks/FeedbackService.framework/FeedbackService`

```diff

-235.0.0.0.0
-  __TEXT.__text: 0x9701c
-  __TEXT.__objc_methlist: 0x1420
-  __TEXT.__const: 0xcb04
-  __TEXT.__oslogstring: 0x14a6
-  __TEXT.__cstring: 0x2bd2
+243.4.1.0.0
+  __TEXT.__text: 0x9b864
+  __TEXT.__objc_methlist: 0x151c
+  __TEXT.__const: 0xcda4
+  __TEXT.__oslogstring: 0x1606
+  __TEXT.__cstring: 0x2ff2
   __TEXT.__ustring: 0xd8
   __TEXT.__gcc_except_tab: 0xb8
-  __TEXT.__swift5_typeref: 0x2af3
-  __TEXT.__constg_swiftt: 0x25a4
-  __TEXT.__swift5_reflstr: 0x1382
-  __TEXT.__swift5_fieldmd: 0x2790
+  __TEXT.__swift5_typeref: 0x2b91
+  __TEXT.__constg_swiftt: 0x25dc
+  __TEXT.__swift5_reflstr: 0x1412
+  __TEXT.__swift5_fieldmd: 0x2810
   __TEXT.__swift5_builtin: 0xb4
   __TEXT.__swift5_mpenum: 0x44
-  __TEXT.__swift5_proto: 0xb5c
-  __TEXT.__swift5_types: 0x380
-  __TEXT.__swift5_capture: 0x5dc
-  __TEXT.__swift_as_entry: 0x98
-  __TEXT.__swift_as_ret: 0x94
-  __TEXT.__swift_as_cont: 0x148
-  __TEXT.__swift5_assocty: 0x168
+  __TEXT.__swift5_proto: 0xb7c
+  __TEXT.__swift5_types: 0x388
+  __TEXT.__swift5_capture: 0x5ec
+  __TEXT.__swift_as_entry: 0xa0
+  __TEXT.__swift_as_ret: 0x9c
+  __TEXT.__swift_as_cont: 0x164
+  __TEXT.__swift5_assocty: 0x180
   __TEXT.__swift5_protos: 0x4
-  __TEXT.__unwind_info: 0x2720
-  __TEXT.__eh_frame: 0x28f8
+  __TEXT.__unwind_info: 0x2838
+  __TEXT.__eh_frame: 0x2a68
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x588
-  __DATA_CONST.__objc_classlist: 0x150
+  __DATA_CONST.__const: 0x5d8
+  __DATA_CONST.__objc_classlist: 0x158
   __DATA_CONST.__objc_protolist: 0x50
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xbe8
+  __DATA_CONST.__objc_selrefs: 0xc78
   __DATA_CONST.__objc_protorefs: 0x28
-  __DATA_CONST.__objc_superrefs: 0x70
-  __DATA_CONST.__got: 0x438
-  __AUTH_CONST.__const: 0x61c9
-  __AUTH_CONST.__cfstring: 0xe40
-  __AUTH_CONST.__objc_const: 0x2fe0
-  __AUTH_CONST.__auth_got: 0xbc0
-  __AUTH.__objc_data: 0x3f0
-  __AUTH.__data: 0x110
-  __DATA.__objc_ivar: 0x120
-  __DATA.__data: 0x12e8
-  __DATA.__bss: 0xb570
-  __DATA.__common: 0x28
+  __DATA_CONST.__objc_superrefs: 0x78
+  __DATA_CONST.__got: 0x450
+  __AUTH_CONST.__const: 0x6330
+  __AUTH_CONST.__cfstring: 0x1020
+  __AUTH_CONST.__objc_const: 0x31b0
+  __AUTH_CONST.__auth_got: 0xc30
+  __AUTH.__objc_data: 0x440
+  __AUTH.__data: 0x118
+  __DATA.__objc_ivar: 0x138
+  __DATA.__data: 0x16b8
+  __DATA.__bss: 0xbab0
+  __DATA.__common: 0x40
   __DATA_DIRTY.__objc_data: 0x18d0
-  __DATA_DIRTY.__data: 0x1a90
-  __DATA_DIRTY.__common: 0xe8
-  __DATA_DIRTY.__bss: 0xb6c0
+  __DATA_DIRTY.__data: 0x1730
+  __DATA_DIRTY.__bss: 0xb5a0
+  __DATA_DIRTY.__common: 0xd0
   - /System/Library/Frameworks/CFNetwork.framework/CFNetwork
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswift_DarwinFoundation1.dylib
   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 7FCBE0CE-7587-375A-B5EB-EF199DBF1E3A
-  Functions: 3898
-  Symbols:   2102
-  CStrings:  468
+  UUID: 93A7B05E-26EF-35EE-B379-07CDCF82ADF5
+  Functions: 3997
+  Symbols:   2161
+  CStrings:  497
 
Symbols:
+ +[FBKEnvironmentConfig configForEnvironmentName:]
+ +[FBKEnvironmentConfig internalEnvironmentsByName]
+ +[FBKEnvironmentConfig isInternalInstall]
+ +[FBKEnvironmentConfig productionConfig]
+ +[FBKEnvironmentConfig resolvedConfigForEnvironmentName:]
+ +[FBKEnvironmentConfig resolvedConfigForEnvironmentName:defaults:]
+ +[FBKSSharedConstants overrideEnvironment:]
+ +[FBKSSharedConstants usesCertificatePinning]
+ -[FBKEnvironmentConfig .cxx_destruct]
+ -[FBKEnvironmentConfig cookieName]
+ -[FBKEnvironmentConfig description]
+ -[FBKEnvironmentConfig disableCertificatePinning]
+ -[FBKEnvironmentConfig filerURL]
+ -[FBKEnvironmentConfig host]
+ -[FBKEnvironmentConfig initWithName:host:disableCertificatePinning:usesUATAuth:cookieName:filerURL:]
+ -[FBKEnvironmentConfig logDescription]
+ -[FBKEnvironmentConfig name]
+ -[FBKEnvironmentConfig usesUATAuth]
+ _FBKBoolFromPlistEntry
+ _FBKSCustomCookieNameKey
+ _FBKSCustomDisableCertificatePinningKey
+ _FBKSCustomFilerURLKey
+ _FBKSCustomHostKey
+ _FBKSCustomUsesUATAuthKey
+ _FBKSUltraChoiceEnabledKey
+ _FBKStringFromPlistEntry
+ _FBKValidateBoolField
+ _FBKValidateStringField
+ _OBJC_CLASS_$_FBKEnvironmentConfig
+ _OBJC_CLASS_$_NSUUID
+ _OBJC_IVAR_$_FBKEnvironmentConfig._cookieName
+ _OBJC_IVAR_$_FBKEnvironmentConfig._disableCertificatePinning
+ _OBJC_IVAR_$_FBKEnvironmentConfig._filerURL
+ _OBJC_IVAR_$_FBKEnvironmentConfig._host
+ _OBJC_IVAR_$_FBKEnvironmentConfig._name
+ _OBJC_IVAR_$_FBKEnvironmentConfig._usesUATAuth
+ _OBJC_METACLASS_$_FBKEnvironmentConfig
+ __OBJC_$_CLASS_METHODS_FBKEnvironmentConfig
+ __OBJC_$_INSTANCE_METHODS_FBKEnvironmentConfig
+ __OBJC_$_INSTANCE_VARIABLES_FBKEnvironmentConfig
+ __OBJC_$_PROP_LIST_FBKEnvironmentConfig
+ __OBJC_CLASS_RO_$_FBKEnvironmentConfig
+ __OBJC_METACLASS_RO_$_FBKEnvironmentConfig
+ ___40+[FBKEnvironmentConfig productionConfig]_block_invoke
+ ___50+[FBKEnvironmentConfig internalEnvironmentsByName]_block_invoke
+ ___block_descriptor_40_e5_v8?0l
+ ___block_descriptor_40_e8_32s_e15_v32?0816^B24ls32l8
+ _associated conformance 15FeedbackService14FBKSEvaluationC21RemoteEvaluationErrorO10Foundation13CustomNSErrorAAs0F0
+ _associated conformance 15FeedbackService14FBKSEvaluationC21RemoteEvaluationErrorOSHAASQ
+ _associated conformance 15FeedbackService7FailureV10Foundation13CustomNSErrorAAs5Error
+ _internalEnvironmentsByName.environments
+ _internalEnvironmentsByName.onceToken
+ _productionConfig.config
+ _productionConfig.onceToken
+ _swift_release_x12
+ _swift_retain_x27
+ _symbolic ScCy_____Sg______pG 10Foundation4DataV s5ErrorP
+ _symbolic ScCy___________pG 15FeedbackService12FBKSDonationC14DeletionResultV s5ErrorP
+ _symbolic Shy_____G 10Foundation4UUIDV
+ _symbolic So6NSUUIDCm
+ _symbolic So7NSArrayCm
+ _symbolic _____ 15FeedbackService12FBKSDonationC14DeletionResultV
+ _symbolic _____ 15FeedbackService14FBKSEvaluationC21RemoteEvaluationErrorO
+ _symbolic _____Sg 10Foundation4DataV
+ _symbolic _____y_____G s11_SetStorageC 10Foundation4UUIDV
+ _symbolic _____y___________pGIegn_ s6ResultOsRi_zRi0_zrlE 15FeedbackService12FBKSDonationC08DeletionA0V s5ErrorP
+ _type_layout_string 15FeedbackService12FBKSDonationC14DeletionResultV
- +[FBKSSharedConstants overrideEnvironment:host:]
- _FBKSDevelopmentHostKey
- _FBKSEnvironmentDemoString
- _FBKSEnvironmentDevelopmentString
- _FBKSEnvironmentProductionString
- _FBKSEnvironmentStagingDevString
- _FBKSEnvironmentStagingString
- __overrideHostString
CStrings:
+ "%{public}s count: %{public}ld"
+ "%{public}s: -> %{public}@"
+ "%{public}s: resolved from defaults -> %{public}@"
+ "+[FBKSSharedConstants environment]"
+ "+[FBKSSharedConstants overrideEnvironment:]"
+ "/AppleInternal/Library/Application Support/com.apple.feedback/environments.plist"
+ "<%@: %@ host=%@ disablePinning=%@ usesUATAuth=%@>"
+ "Another remote evaluation is already in progress"
+ "Failed to decode FBKSEvaluation"
+ "Remote evaluation finished with evaluation action [%{public}s] evaluationID [%{public}s] feedbackID [%{public}s] answers [%{public}s]"
+ "Running in custom environment; skipping pinning check (internal only)."
+ "The Feedback Form closed without reporting an evaluation"
+ "The Feedback Form did not report an evaluation in time"
+ "UltraChoiceEnabled"
+ "_remoteEvaluateReturningEvaluation(action:sceneID:bundleID:showFeedbackForm:associateWithAppleAccount:)"
+ "_sendRemoteEvaluationRequest(action:sceneID:bundleID:showFeedbackForm:associateWithAppleAccount:returnsEvaluation:)"
+ "com.apple.FeedbackService.RemoteEvaluation"
+ "cookieName"
+ "custom"
+ "customCookieName"
+ "customDisableCertificatePinning"
+ "customFilerURL"
+ "customHost"
+ "customUsesUATAuth"
+ "delete(donationIDs:)"
+ "delete(donationIDs:_:)"
+ "disableCertificatePinning"
+ "environments.plist at %{public}@ is missing or not a dictionary"
+ "environments.plist contains a malformed top-level entry (key or value has wrong type); skipping"
+ "environments.plist entry '%{public}@' failed validation; skipping"
+ "environments.plist entry '%{public}@' missing or invalid required bool field '%{public}@'"
+ "environments.plist entry '%{public}@' missing or invalid required string field '%{public}@'"
+ "filerURL"
+ "host"
+ "https://cssubmissions.apple.com/CusSeedSub/submit?version=2"
+ "name=[%@] host=[%@] cookie=[%@] filer=[%@] disablePinning=[%@] usesUATAuth=[%@]"
+ "remoteEvaluateForResult(action:sceneID:bundleID:associateWithAppleAccount:showFeedbackForm:)"
+ "returnsEvaluation"
+ "uat"
+ "ultra"
+ "usesUATAuth"
+ "v32@?0@8@16^B24"
- "%{public}s: %hd -> [%hd] [%{public}@]"
- "+[FBKSSharedConstants overrideEnvironment:host:]"
- "Donation is not supported on FCS"
- "Failed to decode FBKSInteraction"
- "Remote evaluation finished bad JSON FBKEvaluation"
- "Remote evaluation finished with evaluation %{public}@"
- "Remote evaluation finished. No FBKSInteraction"
- "Running in development/stagingDev mode; skipping pinning check (internal only)."
- "Using non-production server: %{public}@"
- "_remoteEvaluate(action:showFeedbackForm:associateWithAppleAccount:)"
- "developmentHost"
- "staging"
- "stagingDev"
```
