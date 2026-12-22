## TipsCore

> `/System/Library/PrivateFrameworks/TipsCore.framework/TipsCore`

```diff

-866.0.0.0.0
-  __TEXT.__text: 0xb4220
-  __TEXT.__objc_methlist: 0x8bf0
-  __TEXT.__const: 0x2b44
-  __TEXT.__cstring: 0x5103
-  __TEXT.__oslogstring: 0x1465
-  __TEXT.__gcc_except_tab: 0x1040
+866.4.2.0.0
+  __TEXT.__text: 0xb5200
+  __TEXT.__objc_methlist: 0x8d38
+  __TEXT.__const: 0x2b34
+  __TEXT.__cstring: 0x5193
+  __TEXT.__oslogstring: 0x141e
+  __TEXT.__gcc_except_tab: 0xfdc
   __TEXT.__ustring: 0x118
-  __TEXT.__dlopen_cstrs: 0xb4
-  __TEXT.__constg_swiftt: 0x18fc
-  __TEXT.__swift5_typeref: 0x100a
-  __TEXT.__swift5_reflstr: 0x12a2
-  __TEXT.__swift5_fieldmd: 0x1100
+  __TEXT.__constg_swiftt: 0x193c
+  __TEXT.__swift5_typeref: 0x1026
+  __TEXT.__swift5_reflstr: 0x1342
+  __TEXT.__swift5_fieldmd: 0x1170
   __TEXT.__swift5_builtin: 0xa0
   __TEXT.__swift5_assocty: 0x270
   __TEXT.__swift5_proto: 0x16c
-  __TEXT.__swift5_types: 0x118
-  __TEXT.__swift5_capture: 0x744
-  __TEXT.__swift_as_entry: 0x70
-  __TEXT.__swift_as_ret: 0x60
-  __TEXT.__swift_as_cont: 0x108
+  __TEXT.__swift5_types: 0x11c
+  __TEXT.__swift5_capture: 0x710
+  __TEXT.__swift_as_entry: 0x6c
+  __TEXT.__swift_as_ret: 0x5c
+  __TEXT.__swift_as_cont: 0xfc
   __TEXT.__swift5_mpenum: 0x8
   __TEXT.__swift5_protos: 0x8
-  __TEXT.__unwind_info: 0x34a0
-  __TEXT.__eh_frame: 0x1908
+  __TEXT.__unwind_info: 0x3468
+  __TEXT.__eh_frame: 0x1820
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x23c0
+  __DATA_CONST.__const: 0x2380
   __DATA_CONST.__objc_classlist: 0x518
   __DATA_CONST.__objc_catlist: 0x38
   __DATA_CONST.__objc_protolist: 0xd8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3d90
+  __DATA_CONST.__objc_selrefs: 0x3e30
   __DATA_CONST.__objc_protorefs: 0x50
   __DATA_CONST.__objc_superrefs: 0x330
   __DATA_CONST.__objc_arraydata: 0xc0
-  __DATA_CONST.__got: 0x978
-  __AUTH_CONST.__const: 0x4050
-  __AUTH_CONST.__cfstring: 0x54a0
-  __AUTH_CONST.__objc_const: 0xe920
+  __DATA_CONST.__got: 0x990
+  __AUTH_CONST.__const: 0x4058
+  __AUTH_CONST.__cfstring: 0x5780
+  __AUTH_CONST.__objc_const: 0xeae8
   __AUTH_CONST.__objc_intobj: 0x2b8
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0x11e8
+  __AUTH_CONST.__auth_got: 0x1200
   __AUTH.__objc_data: 0x710
-  __AUTH.__data: 0xa0
-  __DATA.__objc_ivar: 0x7d4
-  __DATA.__data: 0x12e0
-  __DATA.__bss: 0x2b30
+  __AUTH.__data: 0x90
+  __DATA.__objc_ivar: 0x7f4
+  __DATA.__data: 0x1330
+  __DATA.__bss: 0x2b00
   __DATA.__common: 0x10
-  __DATA_DIRTY.__objc_data: 0x43f8
-  __DATA_DIRTY.__data: 0x11c8
-  __DATA_DIRTY.__bss: 0x4a0
+  __DATA_DIRTY.__objc_data: 0x4408
+  __DATA_DIRTY.__data: 0x1250
+  __DATA_DIRTY.__bss: 0x488
   __DATA_DIRTY.__common: 0x48
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/NetAppsUtilities.framework/NetAppsUtilities
   - /System/Library/PrivateFrameworks/PegasusAPI.framework/PegasusAPI
   - /System/Library/PrivateFrameworks/PegasusKit.framework/PegasusKit
-  - /System/Library/PrivateFrameworks/SoftLinking.framework/SoftLinking
   - /System/Library/PrivateFrameworks/UserManagement.framework/UserManagement
   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 7E0CCA49-7CE9-3F6D-8D8B-6D08BD42EC85
-  Functions: 5442
-  Symbols:   5844
-  CStrings:  1139
+  UUID: CDDDF797-4E19-3F1E-AABC-20F9C793B0FB
+  Functions: 5456
+  Symbols:   5863
+  CStrings:  1153
 
Symbols:
+ +[NSLocale(TPSCoreAdditions) tps_systemLanguages]
+ +[TPSAnalyticsEventSearchResultSelected eventWithSearchID:searchTerm:articleID:source:]
+ +[TPSCommonDefines isTVUI]
+ +[TPSContentURLController normalizeVirtualMachineModelIfNeeded:]
+ -[TPSAnalyticsEventSearchPerformed _addIdentifiersToEventRepresentation:]
+ -[TPSAnalyticsEventSearchPerformed deShown]
+ -[TPSAnalyticsEventSearchPerformed identifier]
+ -[TPSAnalyticsEventSearchPerformed numArticles]
+ -[TPSAnalyticsEventSearchPerformed numFlows]
+ -[TPSAnalyticsEventSearchPerformed numTips]
+ -[TPSAnalyticsEventSearchPerformed numTopics]
+ -[TPSAnalyticsEventSearchPerformed resultType]
+ -[TPSAnalyticsEventSearchPerformed secondaryIdentifier]
+ -[TPSAnalyticsEventSearchPerformed setDeShown:]
+ -[TPSAnalyticsEventSearchPerformed setIdentifier:]
+ -[TPSAnalyticsEventSearchPerformed setNumArticles:]
+ -[TPSAnalyticsEventSearchPerformed setNumFlows:]
+ -[TPSAnalyticsEventSearchPerformed setNumTips:]
+ -[TPSAnalyticsEventSearchPerformed setNumTopics:]
+ -[TPSAnalyticsEventSearchPerformed setResultType:]
+ -[TPSAnalyticsEventSearchPerformed setSecondaryIdentifier:]
+ -[TPSAnalyticsEventSearchResultSelected _initWithSearchID:searchTerm:articleID:source:]
+ -[TPSAnalyticsEventSearchResultSelected articleID]
+ -[TPSAnalyticsEventSearchResultSelected resultType]
+ -[TPSAnalyticsEventSearchResultSelected setArticleID:]
+ -[TPSAnalyticsEventSearchResultSelected setResultType:]
+ -[TPSAnalyticsEventSearchResultSelected setSource:]
+ -[TPSAnalyticsEventSearchResultSelected source]
+ -[TPSCommonDefines rolloutBucket]
+ -[TPSCommonDefines setRolloutBucket:]
+ GCC_except_table75
+ GCC_except_table82
+ _NSURLFileSizeKey
+ _OBJC_IVAR_$_TPSAnalyticsEventSearchPerformed._deShown
+ _OBJC_IVAR_$_TPSAnalyticsEventSearchPerformed._identifier
+ _OBJC_IVAR_$_TPSAnalyticsEventSearchPerformed._numArticles
+ _OBJC_IVAR_$_TPSAnalyticsEventSearchPerformed._numFlows
+ _OBJC_IVAR_$_TPSAnalyticsEventSearchPerformed._numTips
+ _OBJC_IVAR_$_TPSAnalyticsEventSearchPerformed._numTopics
+ _OBJC_IVAR_$_TPSAnalyticsEventSearchPerformed._resultType
+ _OBJC_IVAR_$_TPSAnalyticsEventSearchPerformed._secondaryIdentifier
+ _OBJC_IVAR_$_TPSAnalyticsEventSearchResultSelected._articleID
+ _OBJC_IVAR_$_TPSAnalyticsEventSearchResultSelected._resultType
+ _OBJC_IVAR_$_TPSAnalyticsEventSearchResultSelected._source
+ _OBJC_IVAR_$_TPSURLSessionTask._taskLock
+ _TPSAnalyticsSearchResultSourceDeviceExpertAnswer
+ _TPSAnalyticsSearchResultSourceResultsList
+ _TPSAnalyticsSearchResultTypeArticle
+ _TPSAnalyticsSearchResultTypeSupportFlow
+ _TPSAnalyticsSearchResultTypeTip
+ _TPSAnalyticsSearchResultTypeTopic
+ _TPSCommonDefinesCollectionNameHardware
+ _TPSCommonDefinesCollectionOverrideMajorVersion
+ __OBJC_$_CLASS_METHODS__TtC8TipsCore33TPSAnalyticsEventLearnMoreSession(TipsCore)
+ _swift_getObjCClassFromMetadata
+ _symbolic _____ 8TipsCore28LearnMoreAnalyticsControllerC17PendingUsedSearch33_ACA61E624AC8C1EE2DA2ACFA5CDF23E4LLV
+ _symbolic _____ s15ContinuousClockV7InstantV
+ _symbolic _____Sg 16GenerativeModels0aB12AvailabilityV6PolicyV
+ _symbolic _____Sg 8TipsCore28LearnMoreAnalyticsControllerC17PendingUsedSearch33_ACA61E624AC8C1EE2DA2ACFA5CDF23E4LLV
- +[TPSFeatureFlags allowModernTipView]
- -[TPSAnalyticsEventSearchPerformed collectionID]
- -[TPSAnalyticsEventSearchPerformed setCollectionID:]
- -[TPSAnalyticsEventSearchPerformed setTipID:]
- -[TPSAnalyticsEventSearchPerformed tipID]
- -[TPSURLSessionACAuthHandler setSsoAuthenticator:]
- -[TPSURLSessionACAuthHandler ssoAuthenticator]
- -[TPSURLSessionManager setUrlRedirector:]
- -[TPSURLSessionManager urlRedirector]
- GCC_except_table59
- GCC_except_table74
- _OBJC_IVAR_$_TPSAnalyticsEventSearchPerformed._collectionID
- _OBJC_IVAR_$_TPSAnalyticsEventSearchPerformed._tipID
- _OBJC_IVAR_$_TPSURLSessionACAuthHandler._ssoAuthenticator
- _OBJC_IVAR_$_TPSURLSessionManager._urlRedirector
- _PingPongClientLibrary
- _PingPongClientLibraryCore
- _PingPongClientLibraryCore.frameworkLibrary
- ___37+[TPSFeatureFlags allowModernTipView]_block_invoke
- ___60-[TPSURLSessionACAuthHandler _authenticateWithAppleConnect:]_block_invoke
- ___60-[TPSURLSessionACAuthHandler _authenticateWithAppleConnect:]_block_invoke_2
- ___PingPongClientLibraryCore_block_invoke
- ___block_descriptor_40_e8_32r_e5_v8?0lr32l8
- ___block_descriptor_48_e8_32s40bs_e34_v24?0"NSDictionary"8"NSError"16ls32l8s40l8
- ___getPPCExtensibleSSOAuthenticatorClass_block_invoke
- ___getPPCRedirectClass_block_invoke
- ___getkExtensibleSSOTokenKeySymbolLoc_block_invoke
- ___getkExtensibleSSOUsernameKeySymbolLoc_block_invoke
- __sl_dlopen
- _abort_report_np
- _allowModernTipView.allowFeature
- _allowModernTipView.predicate
- _audit_stringPingPongClient
- _dlerror
- _dlsym
- _getPPCExtensibleSSOAuthenticatorClass.softClass
- _getPPCRedirectClass.softClass
- _getkExtensibleSSOTokenKeySymbolLoc.ptr
- _getkExtensibleSSOUsernameKeySymbolLoc.ptr
- _objc_getClass
CStrings:
+ ", containsChinaPolicy: "
+ "27"
+ "A2117"
+ "A2737"
+ "A3256"
+ "A3281"
+ "A3357"
+ "AppleTV"
+ "IsVirtualDevice"
+ "TPSOverrideRolloutBucket"
+ "TPSRolloutBucket"
+ "article"
+ "article_id"
+ "de"
+ "de_shown"
+ "device_expert_answer"
+ "ec5be57655e13fa5afb54167ccf91580f8bd99dc"
+ "flow"
+ "hardware"
+ "num_articles"
+ "num_flows"
+ "num_tips"
+ "num_topics"
+ "result_type"
+ "results_list"
+ "secondary_identifier"
+ "source"
+ "topic"
- "\t"
- "Mapped URL Request: %@"
- "PPCExtensibleSSOAuthenticator"
- "PPCRedirect"
- "PPCRedirect initialized."
- "PPCRedirect not found."
- "Unable to find class %s"
- "X-AppleConnect-Token"
- "X-AppleConnect-User"
- "kExtensibleSSOTokenKey"
- "kExtensibleSSOUsernameKey"
- "modern_tip_view"
- "softlink:o:path:/System/Library/PrivateFrameworks/PingPongClient.framework/PingPongClient"
- "v24@?0@\"NSDictionary\"8@\"NSError\"16"
```
