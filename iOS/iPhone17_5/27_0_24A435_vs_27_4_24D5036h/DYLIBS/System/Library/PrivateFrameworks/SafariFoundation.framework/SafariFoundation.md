## SafariFoundation

> `/System/Library/PrivateFrameworks/SafariFoundation.framework/SafariFoundation`

```diff

-625.1.29.10.29
-  __TEXT.__text: 0x35dec
-  __TEXT.__objc_methlist: 0x21e0
-  __TEXT.__cstring: 0x2a67
-  __TEXT.__const: 0x734
-  __TEXT.__gcc_except_tab: 0x12cc
-  __TEXT.__oslogstring: 0x1708
+626.2.3.10.3
+  __TEXT.__text: 0x3dfa8
+  __TEXT.__objc_methlist: 0x2478
+  __TEXT.__cstring: 0x2bca
+  __TEXT.__const: 0x894
+  __TEXT.__gcc_except_tab: 0x12e8
+  __TEXT.__oslogstring: 0x17c8
   __TEXT.__dlopen_cstrs: 0x203
   __TEXT.__ustring: 0x224
-  __TEXT.__swift5_typeref: 0x38e
-  __TEXT.__constg_swiftt: 0x400
-  __TEXT.__swift5_reflstr: 0x187
-  __TEXT.__swift5_fieldmd: 0x1ac
-  __TEXT.__swift5_capture: 0x2c8
-  __TEXT.__swift5_types: 0x20
-  __TEXT.__swift_as_entry: 0x74
+  __TEXT.__swift5_typeref: 0x42e
+  __TEXT.__constg_swiftt: 0x5d4
+  __TEXT.__swift5_reflstr: 0x1ed
+  __TEXT.__swift5_fieldmd: 0x270
+  __TEXT.__swift5_capture: 0x35c
+  __TEXT.__swift5_types: 0x30
+  __TEXT.__swift_as_entry: 0x7c
   __TEXT.__swift_as_ret: 0x68
-  __TEXT.__swift_as_cont: 0xd4
-  __TEXT.__swift5_proto: 0xc
-  __TEXT.__unwind_info: 0x14a0
-  __TEXT.__eh_frame: 0xef0
+  __TEXT.__swift_as_cont: 0x100
+  __TEXT.__swift5_proto: 0x10
+  __TEXT.__unwind_info: 0x16f8
+  __TEXT.__eh_frame: 0x14b8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x14e0
-  __DATA_CONST.__objc_classlist: 0x140
+  __DATA_CONST.__const: 0x15b8
+  __DATA_CONST.__objc_classlist: 0x160
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x19b8
+  __DATA_CONST.__objc_selrefs: 0x1b08
   __DATA_CONST.__objc_protorefs: 0x30
-  __DATA_CONST.__objc_superrefs: 0xb0
+  __DATA_CONST.__objc_superrefs: 0xc0
   __DATA_CONST.__objc_arraydata: 0x110
-  __DATA_CONST.__got: 0x540
-  __AUTH_CONST.__const: 0xe68
-  __AUTH_CONST.__cfstring: 0x1ee0
-  __AUTH_CONST.__objc_const: 0x3a68
+  __DATA_CONST.__got: 0x588
+  __AUTH_CONST.__const: 0xfd0
+  __AUTH_CONST.__cfstring: 0x1f40
+  __AUTH_CONST.__objc_const: 0x3ef8
   __AUTH_CONST.__objc_intobj: 0x78
   __AUTH_CONST.__objc_arrayobj: 0x30
-  __AUTH_CONST.__auth_got: 0x8b0
-  __AUTH.__objc_data: 0xd8
-  __DATA.__objc_ivar: 0x1e0
-  __DATA.__data: 0x550
-  __DATA.__bss: 0x1d0
-  __DATA_DIRTY.__objc_data: 0xb90
-  __DATA_DIRTY.__data: 0x5f0
+  __AUTH_CONST.__auth_got: 0x998
+  __AUTH.__objc_data: 0x168
+  __AUTH.__data: 0x1f8
+  __DATA.__objc_ivar: 0x1f0
+  __DATA.__data: 0x1f8
+  __DATA.__bss: 0x270
+  __DATA_DIRTY.__objc_data: 0xcb8
+  __DATA_DIRTY.__data: 0xaa0
   __DATA_DIRTY.__bss: 0x110
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 25AFD1DD-A340-320D-8EFB-264918840EC9
-  Functions: 1412
-  Symbols:   2082
-  CStrings:  439
+  UUID: 0C34B1C4-181C-3B70-BE7A-9C71B35DB674
+  Functions: 1572
+  Symbols:   2195
+  CStrings:  448
 
Symbols:
+ +[SFAutoFillOneTimeCode _embeddedDomainArrayFromIMCoreEmbeddedDomains:]
+ +[SFWebContentRestrictionsConfiguration urlForWebContentRestrictionsConfiguration]
+ +[_SFAutoFillDeliveredOneTimeCodeRecord _deliveredCodeRecordWithKind:]
+ +[_SFAutoFillDeliveredOneTimeCodeRecord supportsSecureCoding]
+ -[SFAppAutoFillOneTimeCodeProvider _currentOneTimeCodesForWebBrowserOnInternalQueueWithWebsiteFrameURLs:fieldClassification:inContext:]
+ -[SFAppAutoFillOneTimeCodeProvider _localizedApplicationNameForApplicationIdentifier:]
+ -[SFAppAutoFillOneTimeCodeProvider didFocusOneTimeCodeFieldWithProvenance:maskedEmailAddress:canReportUnfocus:]
+ -[SFAppAutoFillOneTimeCodeProvider didUnfocusOneTimeCodeField]
+ -[SFAppAutoFillOneTimeCodeProvider getCurrentOneTimeCodesForWebBrowserWithWebsiteFrameURLs:fieldClassification:completionHandler:]
+ -[SFAppAutoFillOneTimeCodeProvider getCurrentOneTimeCodesForWebBrowserWithWebsiteFrameURLs:fieldClassification:inContext:completionHandler:]
+ -[SFAutoFillOneTimeCode _initByCopyingOneTimeCode:]
+ -[SFAutoFillOneTimeCode _localizedSubtitleDescribingSources]
+ -[SFAutoFillOneTimeCode _oneTimeCodeByMergingSourcesFromOneTimeCode:]
+ -[SFAutoFillOneTimeCode _sourceForDomainBoundValues]
+ -[SFAutoFillOneTimeCode deliveredCodeRecords]
+ -[SFAutoFillOneTimeCode initWithBulkInferenceData:appDisplayName:]
+ -[SFAutoFillOneTimeCode initWithIMCoreDictionary:appDisplayName:]
+ -[SFAutoFillOneTimeCode initWithMailOneTimeCode:timestamp:messageID:appDisplayName:]
+ -[SFAutoFillOneTimeCode initWithMessagesOneTimeCode:displayCode:displayMoneyAmount:GUID:handle:machineReadableCode:domain:domainStrictMatch:embeddedDomain:embeddedDomains:timestamp:appDisplayName:]
+ -[SFAutoFillOneTimeCode initWithNotificationOneTimeCode:displayCode:timestamp:appDisplayName:sourceAppApplicationIdentifer:notificationIdentifier:]
+ -[SFCredentialIdentity _computeDomainWithoutWWWDotLocked]
+ -[SFStrongPasswordGenerator(AppAutoFill) getAutomaticStrongPasswordForApplicationIdentifier:passwordRules:confirmPasswordRules:completionHandler:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord .cxx_destruct]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord GUID]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord _fillableCode]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord applicationIdentifier]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord description]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord detectedCode]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord displayCode]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord displayMoneyAmount]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord displayName]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord domainStrictMatch]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord domain]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord embeddedDomain]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord embeddedDomains]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord encodeWithCoder:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord handle]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord hash]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord initWithCoder:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord isEqual:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord kind]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord machineReadableCode]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord messageID]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord notificationIdentifier]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setApplicationIdentifier:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setDetectedCode:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setDisplayCode:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setDisplayMoneyAmount:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setDisplayName:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setDomain:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setDomainStrictMatch:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setEmbeddedDomain:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setEmbeddedDomains:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setGUID:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setHandle:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setMachineReadableCode:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setMessageID:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord setNotificationIdentifier:]
+ -[_SFAutoFillDeliveredOneTimeCodeRecord supportsDomainBoundCodes]
+ GCC_except_table19
+ GCC_except_table49
+ _EmailLibraryCore
+ _OBJC_CLASS_$_NSListFormatter
+ _OBJC_CLASS_$_SFWebContentRestrictionsConfiguration
+ _OBJC_CLASS_$__SFAutoFillDeliveredOneTimeCodeRecord
+ _OBJC_IVAR_$_SFAutoFillHelperProxy._connectionLock
+ _OBJC_IVAR_$_SFAutoFillOneTimeCode._deliveredCodeRecords
+ _OBJC_IVAR_$_SFAutoFillOneTimeCode._generatedCodeDomain
+ _OBJC_IVAR_$_SFCredentialIdentity._domainWithoutWWWDotLock
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._GUID
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._applicationIdentifier
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._detectedCode
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._displayCode
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._displayMoneyAmount
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._displayName
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._domain
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._domainStrictMatch
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._embeddedDomain
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._embeddedDomains
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._handle
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._kind
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._machineReadableCode
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._messageID
+ _OBJC_IVAR_$__SFAutoFillDeliveredOneTimeCodeRecord._notificationIdentifier
+ _OBJC_METACLASS_$_SFWebContentRestrictionsConfiguration
+ _OBJC_METACLASS_$__SFAutoFillDeliveredOneTimeCodeRecord
+ _OBJC_METACLASS_$__TtCFE16SafariFoundationCSo32SFAppAutoFillOneTimeCodeProviderg23deliveredCodesDidChangeGVs11AsyncStreamT__L_8Observer
+ _OUTLINED_FUNCTION_5
+ _SFSafariProximityHandoffAnnotationKeyData
+ _SFSafariProximityHandoffAnnotationKeySourcePersonaUniqueIdentifier
+ __DATA__TtCC16SafariFoundation19SFGuidedBrowsingTab6Status
+ __DATA__TtCFE16SafariFoundationCSo32SFAppAutoFillOneTimeCodeProviderg23deliveredCodesDidChangeGVs11AsyncStreamT__L_8Observer
+ __INSTANCE_METHODS__TtCFE16SafariFoundationCSo32SFAppAutoFillOneTimeCodeProviderg23deliveredCodesDidChangeGVs11AsyncStreamT__L_8Observer
+ __IVARS__TtCC16SafariFoundation19SFGuidedBrowsingTab6Status
+ __IVARS__TtCFE16SafariFoundationCSo32SFAppAutoFillOneTimeCodeProviderg23deliveredCodesDidChangeGVs11AsyncStreamT__L_8Observer
+ __METACLASS_DATA__TtCC16SafariFoundation19SFGuidedBrowsingTab6Status
+ __METACLASS_DATA__TtCFE16SafariFoundationCSo32SFAppAutoFillOneTimeCodeProviderg23deliveredCodesDidChangeGVs11AsyncStreamT__L_8Observer
+ __OBJC_$_CLASS_METHODS_SFWebContentRestrictionsConfiguration
+ __OBJC_$_CLASS_METHODS__SFAutoFillDeliveredOneTimeCodeRecord
+ __OBJC_$_CLASS_PROP_LIST_SFWebContentRestrictionsConfiguration
+ __OBJC_$_CLASS_PROP_LIST__SFAutoFillDeliveredOneTimeCodeRecord
+ __OBJC_$_INSTANCE_METHODS_SFStrongPasswordGenerator(AppAutoFill)
+ __OBJC_$_INSTANCE_METHODS__SFAutoFillDeliveredOneTimeCodeRecord
+ __OBJC_$_INSTANCE_VARIABLES__SFAutoFillDeliveredOneTimeCodeRecord
+ __OBJC_$_PROP_LIST__SFAutoFillDeliveredOneTimeCodeRecord
+ __OBJC_CLASS_PROTOCOLS_$__SFAutoFillDeliveredOneTimeCodeRecord
+ __OBJC_CLASS_RO_$_SFWebContentRestrictionsConfiguration
+ __OBJC_CLASS_RO_$__SFAutoFillDeliveredOneTimeCodeRecord
+ __OBJC_METACLASS_RO_$_SFWebContentRestrictionsConfiguration
+ __OBJC_METACLASS_RO_$__SFAutoFillDeliveredOneTimeCodeRecord
+ __PROTOCOLS__TtCFE16SafariFoundationCSo32SFAppAutoFillOneTimeCodeProviderg23deliveredCodesDidChangeGVs11AsyncStreamT__L_8Observer
+ ___111-[SFAppAutoFillOneTimeCodeProvider didFocusOneTimeCodeFieldWithProvenance:maskedEmailAddress:canReportUnfocus:]_block_invoke
+ ___135-[SFAppAutoFillOneTimeCodeProvider _currentOneTimeCodesForWebBrowserOnInternalQueueWithWebsiteFrameURLs:fieldClassification:inContext:]_block_invoke
+ ___135-[SFAppAutoFillOneTimeCodeProvider _currentOneTimeCodesForWebBrowserOnInternalQueueWithWebsiteFrameURLs:fieldClassification:inContext:]_block_invoke_2
+ ___140-[SFAppAutoFillOneTimeCodeProvider getCurrentOneTimeCodesForWebBrowserWithWebsiteFrameURLs:fieldClassification:inContext:completionHandler:]_block_invoke
+ ___140-[SFAppAutoFillOneTimeCodeProvider getCurrentOneTimeCodesForWebBrowserWithWebsiteFrameURLs:fieldClassification:inContext:completionHandler:]_block_invoke_2
+ ___146-[SFStrongPasswordGenerator(AppAutoFill) getAutomaticStrongPasswordForApplicationIdentifier:passwordRules:confirmPasswordRules:completionHandler:]_block_invoke
+ ___146-[SFStrongPasswordGenerator(AppAutoFill) getAutomaticStrongPasswordForApplicationIdentifier:passwordRules:confirmPasswordRules:completionHandler:]_block_invoke_2
+ ___60-[SFAppAutoFillOneTimeCodeProvider associatedDomainsManager]_block_invoke
+ ___64-[SFAppAutoFillOneTimeCodeProvider setAssociatedDomainsManager:]_block_invoke
+ ___block_descriptor_32_e41_v16?0"EMEnterOneTimeCodeFieldResponse"8l
+ ___block_descriptor_40_e8_32s_e55_"NSString"16?0"SFSharedWebCredentialsDatabaseEntry"8ls32l8
+ ___block_descriptor_56_e8_32s40s48bs_e30_v24?0"NSString"8"NSArray"16ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_72_e8_32s40s48s56r_e5_v8?0lr56l8s32l8s40l8s48l8
+ ___getEMOneTimeCodeFieldContextClass_block_invoke
+ ___swift_closure_destructor.201Tm
+ __swiftEmptyDictionarySingleton
+ _bzero
+ _getEMOneTimeCodeFieldContextClass.softClass
+ _memmove
+ _objc_getProperty
+ _objc_setProperty_atomic
+ _os_unfair_recursive_lock_lock
+ _swift_cvw_initStructMetadataWithLayoutString
+ _swift_cvw_initWithTake
+ _swift_getEnumTagSinglePayloadGeneric
+ _swift_isUniquelyReferenced_nonNull_native
+ _swift_retain_x27
+ _swift_storeEnumTagSinglePayloadGeneric
+ _swift_task_deinitOnExecutor
+ _swift_task_isCurrentExecutor
+ _swift_task_reportUnexpectedExecutor
+ _symbolic SDy__________G 10Foundation4UUIDV 06SafariA022SFGuidedBrowsingClientC7WeakTab33_B3096BB282D3FE579566CCBE624FBB60LLV
+ _symbolic SSSg
+ _symbolic SiSg
+ _symbolic So22SFFileVaultRecoveryKeyCSgSo7NSErrorCSgIeyByy_Sg
+ _symbolic So7NSArrayCSgSo7NSErrorCSgIeyByy_Sg
+ _symbolic So7NSErrorCSgIeyBy_Sg
+ _symbolic _____ 10Foundation3URLV
+ _symbolic _____ 10Foundation4UUIDV
+ _symbolic _____ 10SafariCore32WBSGuidedBrowsingNavigationEventC
+ _symbolic _____ 16SafariFoundation19SFGuidedBrowsingTabC15NavigationEventV
+ _symbolic _____ 16SafariFoundation19SFGuidedBrowsingTabC6StatusC
+ _symbolic _____ 16SafariFoundation22SFGuidedBrowsingClientC7WeakTab33_B3096BB282D3FE579566CCBE624FBB60LLV
+ _symbolic _____ So32SFAppAutoFillOneTimeCodeProviderC16SafariFoundationE23deliveredCodesDidChangeScSyytGvg8ObserverL_C
+ _symbolic _____Sg 16SafariFoundation19SFGuidedBrowsingTabC15NavigationEventV
+ _symbolic _____Sg 16SafariFoundation22SFGuidedBrowsingClientC7WeakTab33_B3096BB282D3FE579566CCBE624FBB60LLV
+ _symbolic _____SgXw 16SafariFoundation19SFGuidedBrowsingTabC
+ _symbolic ___________t 10Foundation4UUIDV 06SafariA022SFGuidedBrowsingClientC7WeakTab33_B3096BB282D3FE579566CCBE624FBB60LLV
+ _symbolic _____y__________G s18_DictionaryStorageC 10Foundation4UUIDV 06SafariC022SFGuidedBrowsingClientC7WeakTab33_B3096BB282D3FE579566CCBE624FBB60LLV
+ _symbolic _____yyt_G ScS12ContinuationV
+ _symbolic _____yyt__G ScS12ContinuationV11YieldResultO
+ _symbolic _____yyt__G ScS12ContinuationV15BufferingPolicyO
+ _type_layout_string 16SafariFoundation22SFGuidedBrowsingClientC7WeakTab33_B3096BB282D3FE579566CCBE624FBB60LLV
- -[SFAppAutoFillOneTimeCodeProvider test_deliverOneTimeCode:fromSource:]
- -[SFAppAutoFillOneTimeCodeProvider test_setOverrideForAppIdentifier:associatedDomainEntriess:]
- -[SFAppAutoFillOneTimeCodeProvider test_setOverrideForAppIdentifier:isWebBrowser:]
- -[SFAutoFillFeatureManager _preferredCredentialProviderForSaving]
- -[SFAutoFillFeatureManager preferredCredentialProviderForSaving]
- -[SFAutoFillFeatureManager setPreferredCredentialProviderForSaving:]
- -[SFAutoFillHelperProxy _getAutomaticStrongPasswordForAppWithPasswordRules:confirmPasswordRules:overrideApplicationIdentifier:completion:]
- -[SFAutoFillHelperProxy getAutomaticStrongPasswordForAppWithPasswordRules:confirmPasswordRules:completion:]
- -[SFAutoFillHelperProxy getAutomaticStrongPasswordForAppWithPasswordRules:confirmPasswordRules:overrideApplicationIdentifier:completion:]
- -[SFAutoFillOneTimeCode _embeddedDomainArrayFromIMCoreEmbeddedDomains:]
- -[SFAutoFillOneTimeCode initWithBulkInferenceData:]
- -[SFAutoFillOneTimeCode initWithIMCoreDictionary:]
- -[SFAutoFillOneTimeCode initWithMailOneTimeCode:timestamp:messageID:]
- -[SFAutoFillOneTimeCode initWithNotificationOneTimeCode:displayCode:timestamp:sourceAppName:sourceAppApplicationIdentifer:notificationIdentifier:]
- GCC_except_table55
- GCC_except_table9
- _CFGetTypeID
- _CFPreferencesCopyAppValue
- _CFStringGetTypeID
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._GUID
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._detectedCode
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._displayCode
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._displayMoneyAmount
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._domain
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._domainStrictMatch
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._embeddedDomain
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._embeddedDomains
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._handle
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._machineReadableCode
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._messageID
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._notificationIdentifier
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._source
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._sourceAppName
- _OBJC_IVAR_$_SFAutoFillOneTimeCode._sourceApplicationIdentifier
- _WBSMailAppBundleIdentifier
- _WBSMessagesAppBundleIdentifier
- __OBJC_$_INSTANCE_METHODS_SFStrongPasswordGenerator
- ___119-[SFAppAutoFillOneTimeCodeProvider currentOneTimeCodesForWebBrowserWithWebsiteFrameURLs:fieldClassification:inContext:]_block_invoke_2
- ___119-[SFAppAutoFillOneTimeCodeProvider currentOneTimeCodesForWebBrowserWithWebsiteFrameURLs:fieldClassification:inContext:]_block_invoke_3
- ___138-[SFAutoFillHelperProxy _getAutomaticStrongPasswordForAppWithPasswordRules:confirmPasswordRules:overrideApplicationIdentifier:completion:]_block_invoke
- ___64-[SFAutoFillFeatureManager preferredCredentialProviderForSaving]_block_invoke
- ___71-[SFAppAutoFillOneTimeCodeProvider test_deliverOneTimeCode:fromSource:]_block_invoke
- ___block_descriptor_56_e8_32s40s_e5_v8?0ls32l8s40l8
- ___swift_closure_destructor.142Tm
- _fillCodeString
- _fromAppNameString
- _os_unfair_recursive_lock_lock_with_options
- _swift_release_x26
- _symbolic Say_____G 16SafariFoundation19SFGuidedBrowsingTabC
- _symbolic So22SFFileVaultRecoveryKeyCSgSo7NSErrorCSgIeyByy_
- _symbolic So7NSArrayCSgSo7NSErrorCSgIeyByy_
- _symbolic So7NSErrorCSgIeyBy_
CStrings:
+ "/Library/Managed Preferences/mobile/com.apple.webcontentfilter.plist"
+ "<%@: %p; kind=%ld; applicationIdentifier=\"%@\"; displayName=\"%@\"; code=\"%@\"; displayCode=\"%@\"; domain=\"%@\">"
+ "Could not fetch application record to resolve a display name for application identifier %{private}@, with error: %@"
+ "EMOneTimeCodeFieldContext"
+ "Fatal error"
+ "Mail one-time code field-enter response: accountMatchResult=%ld accountIsActive=%d"
+ "ProximityHandoffData"
+ "ProximityHandoffSourcePersonaUniqueIdentifier"
+ "SafariFoundation/SFFileVaultRecoveryKey.swift"
+ "SafariFoundation/SFFileVaultRecoveryKeySaveRequest.swift"
+ "SafariFoundation/SFGuidedBrowsingClient.swift"
+ "applicationIdentifier"
+ "deliveredCodeRecords"
+ "generatedCodeDomain"
+ "kind"
+ "messageID"
+ "notificationIdentifier"
+ "v16@?0@\"EMEnterOneTimeCodeFieldResponse\"8"
- "From Mail"
- "From Messages"
- "PreferredCredentialProviderForSaving"
- "SafariFoundation_Private.SFFileVaultRecoveryKey"
- "SafariFoundation_Private.SFFileVaultRecoveryKeySaveRequest"
- "notificationIdentifierKey"
- "source"
- "sourceAppName"
- "sourceApplicationIdentifier"
```
