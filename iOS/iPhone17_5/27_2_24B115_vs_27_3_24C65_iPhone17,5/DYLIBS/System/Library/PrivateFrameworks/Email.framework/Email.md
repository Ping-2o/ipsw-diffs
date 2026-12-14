## Email

> `/System/Library/PrivateFrameworks/Email.framework/Email`

```diff

-3901.200.71.2.2
-  __TEXT.__text: 0xd928c
-  __TEXT.__objc_methlist: 0xce84
-  __TEXT.__const: 0x18c2
-  __TEXT.__gcc_except_tab: 0x1ada0
-  __TEXT.__cstring: 0xc379
+3901.300.60.0.0
+  __TEXT.__text: 0xdc994
+  __TEXT.__objc_methlist: 0xd1dc
+  __TEXT.__const: 0x18e8
+  __TEXT.__gcc_except_tab: 0x1b3a4
+  __TEXT.__cstring: 0xc5d9
   __TEXT.__ustring: 0x170
-  __TEXT.__oslogstring: 0x67a3
+  __TEXT.__oslogstring: 0x6993
   __TEXT.__dlopen_cstrs: 0x160
-  __TEXT.__swift5_typeref: 0x4aa
-  __TEXT.__constg_swiftt: 0x538
+  __TEXT.__swift5_typeref: 0x4c0
+  __TEXT.__constg_swiftt: 0x540
   __TEXT.__swift5_builtin: 0xa0
   __TEXT.__swift5_reflstr: 0x41f
   __TEXT.__swift5_fieldmd: 0x610

   __TEXT.__swift5_capture: 0x48
   __TEXT.__swift5_protos: 0x4
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__unwind_info: 0x8128
+  __TEXT.__unwind_info: 0x8310
   __TEXT.__eh_frame: 0x328
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x45d8
-  __DATA_CONST.__objc_classlist: 0x580
+  __DATA_CONST.__const: 0x4698
+  __DATA_CONST.__objc_classlist: 0x5a0
   __DATA_CONST.__objc_catlist: 0x78
   __DATA_CONST.__objc_protolist: 0x320
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x6178
+  __DATA_CONST.__objc_selrefs: 0x6308
   __DATA_CONST.__objc_protorefs: 0x110
-  __DATA_CONST.__objc_superrefs: 0x478
+  __DATA_CONST.__objc_superrefs: 0x490
   __DATA_CONST.__objc_arraydata: 0x1e8
-  __DATA_CONST.__got: 0xc58
-  __AUTH_CONST.__const: 0x1f40
-  __AUTH_CONST.__cfstring: 0xa400
-  __AUTH_CONST.__objc_const: 0x16c30
+  __DATA_CONST.__got: 0xcb0
+  __AUTH_CONST.__const: 0x1f60
+  __AUTH_CONST.__cfstring: 0xa700
+  __AUTH_CONST.__objc_const: 0x17248
   __AUTH_CONST.__objc_intobj: 0x348
   __AUTH_CONST.__objc_arrayobj: 0x108
   __AUTH_CONST.__objc_dictobj: 0x50
-  __AUTH_CONST.__auth_got: 0xbd0
-  __AUTH.__objc_data: 0x200
+  __AUTH_CONST.__auth_got: 0xbe8
+  __AUTH.__objc_data: 0x340
   __AUTH.__data: 0x28
-  __DATA.__objc_ivar: 0xc4c
-  __DATA.__data: 0x28e0
+  __DATA.__objc_ivar: 0xc80
+  __DATA.__data: 0x2908
   __DATA.__bss: 0x23d0
-  __DATA_DIRTY.__objc_data: 0x3768
+  __DATA_DIRTY.__objc_data: 0x3770
   __DATA_DIRTY.__data: 0x380
   __DATA_DIRTY.__bss: 0xad0
   - /System/Library/Frameworks/Accounts.framework/Accounts

   - /usr/lib/swift/libswift_DarwinFoundation1.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 5161
-  Symbols:   8931
-  CStrings:  2150
+  Functions: 5234
+  Symbols:   9053
+  CStrings:  2183
 
Symbols:
+ +[EMAccountMatchResult supportsSecureCoding]
+ +[EMEnterOneTimeCodeFieldResponse supportsSecureCoding]
+ +[EMMailSearchQueryBiomeLogger _normalizedKeyForQueryString:]
+ +[EMOneTimeCodeAccelerator maskCharacter]
+ +[EMOneTimeCodeFieldContext supportsSecureCoding]
+ +[EMXiCloudHMEHeaderVerifier _hasVerifiedTrustedSignatureCoveringXiCloudHMEHeader:verifier:]
+ +[EMXiCloudHMEHeaderVerifier dkimSignatureCoversXiCloudHMEHeader:]
+ +[EMXiCloudHMEHeaderVerifier hasExactlyOneXiCloudHMEHeader:]
+ +[EMXiCloudHMEHeaderVerifier signingDomainsFromServerConfigurationValue:]
+ +[EMXiCloudHMEHeaderVerifier tagValueListForHeaderBody:isVerified:]
+ +[EMXiCloudHMEHeaderVerifier trustedSigningDomains]
+ +[EMXiCloudHMEHeaderVerifier trustedTagValueListForHeaders:deliveredByICloud:]
+ +[EMXiCloudHMEHeaderVerifier trustedTagValueListForHeaders:deliveredByICloud:verifier:]
+ -[EMAccountMatchResult accountIsActive]
+ -[EMAccountMatchResult description]
+ -[EMAccountMatchResult encodeWithCoder:]
+ -[EMAccountMatchResult initWithCoder:]
+ -[EMAccountMatchResult initWithMatch:accountIsActive:]
+ -[EMAccountMatchResult match]
+ -[EMAccountRepository bestAccountMatchForMaskedEmailAddress:]
+ -[EMBaseMessageListItem isXiCloudHMEHeaderVerified]
+ -[EMBaseMessageListItem setIsXiCloudHMEHeaderVerified:]
+ -[EMEnterOneTimeCodeFieldResponse accountIsActive]
+ -[EMEnterOneTimeCodeFieldResponse accountMatchResult]
+ -[EMEnterOneTimeCodeFieldResponse description]
+ -[EMEnterOneTimeCodeFieldResponse encodeWithCoder:]
+ -[EMEnterOneTimeCodeFieldResponse initWithAccountMatch:]
+ -[EMEnterOneTimeCodeFieldResponse initWithAccountMatchResult:accountIsActive:]
+ -[EMEnterOneTimeCodeFieldResponse initWithCoder:]
+ -[EMFetchController expectingOneTimeCodeUntilDateWithReply:]
+ -[EMFetchController startExpectingOneTimeCode]
+ -[EMFetchController stopExpectingOneTimeCode]
+ -[EMLocalSearchInfo initWithQueryStatus:hasQueryEmbedding:hasKeywordResults:hasEmbeddingResults:querySafety:rankingSignalsByObjectID:]
+ -[EMLocalSearchInfo querySafety]
+ -[EMMailSearchQueryBiomeLogger _canLogCurrentState]
+ -[EMMailSearchQueryBiomeLogger _logEngagedStateIfSafe]
+ -[EMMailSearchQueryBiomeLogger querySafetyByQueryString]
+ -[EMMailSearchQueryBiomeLogger querySafetyKeysInInsertionOrder]
+ -[EMMailSearchQueryBiomeLogger setQuerySafetyByQueryString:]
+ -[EMMailSearchQueryBiomeLogger setQuerySafetyKeysInInsertionOrder:]
+ -[EMMailSearchQueryBiomeLogger trackQuerySafety:forQueryString:]
+ -[EMMessageTransferAction initWithQuery:origin:actor:destinationMailbox:flagChange:copyMessages:]
+ -[EMOneTimeCodeAccelerator didEnterOneTimeCodeFieldWithContext:completion:]
+ -[EMOneTimeCodeFieldContext .cxx_destruct]
+ -[EMOneTimeCodeFieldContext canReportUnfocus]
+ -[EMOneTimeCodeFieldContext copyWithZone:]
+ -[EMOneTimeCodeFieldContext description]
+ -[EMOneTimeCodeFieldContext emailAddress]
+ -[EMOneTimeCodeFieldContext encodeWithCoder:]
+ -[EMOneTimeCodeFieldContext initWithCoder:]
+ -[EMOneTimeCodeFieldContext initWithEmailAddress:canReportUnfocus:provenance:]
+ -[EMOneTimeCodeFieldContext provenance]
+ -[EMOutgoingMessageRepository canCancelLastDelayedMessage:]
+ -[EMOutgoingMessageRepository invalidateLastDelayedMessageTimer:]
+ -[EMOutgoingMessageRepository outboxPresenceOfUnsentMessageWithMessageIDHeaderHash:completion:]
+ -[EMOutgoingMessageRepository restartLastDelayedMessageTimer:]
+ -[EMSearchQueryState querySafety]
+ -[EMSearchQueryState setQuerySafety:]
+ -[EMSearchableIndexQuery querySafetyBlock]
+ -[EMSearchableIndexQuery setQuerySafetyBlock:]
+ -[EMSearchableIndexTopHitsQuery querySafetyHandler]
+ -[EMSearchableIndexTopHitsQuery setQuerySafetyHandler:]
+ _ECMessageHeaderKeyHMEAddress
+ _EMQuerySafetyByCombining
+ _EMQuerySafetyForIsUnsafeQuery
+ _EMStringForAccountMatch
+ _EMUserDefaultHideDebugMenuInViewOptions
+ _OBJC_CLASS_$_ECAngleBracketIDHash
+ _OBJC_CLASS_$_ECDKIMVerifier
+ _OBJC_CLASS_$_ECTagValueList
+ _OBJC_CLASS_$_EMAccountMatchResult
+ _OBJC_CLASS_$_EMEnterOneTimeCodeFieldResponse
+ _OBJC_CLASS_$_EMOneTimeCodeFieldContext
+ _OBJC_CLASS_$_EMXiCloudHMEHeaderVerifier
+ _OBJC_IVAR_$_EMAccountMatchResult._accountIsActive
+ _OBJC_IVAR_$_EMAccountMatchResult._match
+ _OBJC_IVAR_$_EMBaseMessageListItem._isXiCloudHMEHeaderVerified
+ _OBJC_IVAR_$_EMEnterOneTimeCodeFieldResponse._accountIsActive
+ _OBJC_IVAR_$_EMEnterOneTimeCodeFieldResponse._accountMatchResult
+ _OBJC_IVAR_$_EMLocalSearchInfo._querySafety
+ _OBJC_IVAR_$_EMMailSearchQueryBiomeLogger._querySafetyByQueryString
+ _OBJC_IVAR_$_EMMailSearchQueryBiomeLogger._querySafetyKeysInInsertionOrder
+ _OBJC_IVAR_$_EMOneTimeCodeFieldContext._canReportUnfocus
+ _OBJC_IVAR_$_EMOneTimeCodeFieldContext._emailAddress
+ _OBJC_IVAR_$_EMOneTimeCodeFieldContext._provenance
+ _OBJC_IVAR_$_EMSearchQueryState._querySafety
+ _OBJC_IVAR_$_EMSearchableIndexQuery._querySafetyBlock
+ _OBJC_IVAR_$_EMSearchableIndexTopHitsQuery._querySafetyHandler
+ _OBJC_METACLASS_$_EMAccountMatchResult
+ _OBJC_METACLASS_$_EMEnterOneTimeCodeFieldResponse
+ _OBJC_METACLASS_$_EMOneTimeCodeFieldContext
+ _OBJC_METACLASS_$_EMXiCloudHMEHeaderVerifier
+ __OBJC_$_CLASS_METHODS_EMAccountMatchResult
+ __OBJC_$_CLASS_METHODS_EMEnterOneTimeCodeFieldResponse
+ __OBJC_$_CLASS_METHODS_EMOneTimeCodeFieldContext
+ __OBJC_$_CLASS_METHODS_EMXiCloudHMEHeaderVerifier
+ __OBJC_$_CLASS_PROP_LIST_EMAccountMatchResult
+ __OBJC_$_CLASS_PROP_LIST_EMEnterOneTimeCodeFieldResponse
+ __OBJC_$_CLASS_PROP_LIST_EMOneTimeCodeFieldContext
+ __OBJC_$_CLASS_PROP_LIST_EMXiCloudHMEHeaderVerifier
+ __OBJC_$_INSTANCE_METHODS_EMAccountMatchResult
+ __OBJC_$_INSTANCE_METHODS_EMEnterOneTimeCodeFieldResponse
+ __OBJC_$_INSTANCE_METHODS_EMOneTimeCodeFieldContext
+ __OBJC_$_INSTANCE_VARIABLES_EMAccountMatchResult
+ __OBJC_$_INSTANCE_VARIABLES_EMEnterOneTimeCodeFieldResponse
+ __OBJC_$_INSTANCE_VARIABLES_EMOneTimeCodeFieldContext
+ __OBJC_$_PROP_LIST_EMAccountMatchResult
+ __OBJC_$_PROP_LIST_EMEnterOneTimeCodeFieldResponse
+ __OBJC_$_PROP_LIST_EMOneTimeCodeFieldContext
+ __OBJC_CLASS_PROTOCOLS_$_EMAccountMatchResult
+ __OBJC_CLASS_PROTOCOLS_$_EMEnterOneTimeCodeFieldResponse
+ __OBJC_CLASS_PROTOCOLS_$_EMOneTimeCodeFieldContext
+ __OBJC_CLASS_RO_$_EMAccountMatchResult
+ __OBJC_CLASS_RO_$_EMEnterOneTimeCodeFieldResponse
+ __OBJC_CLASS_RO_$_EMOneTimeCodeFieldContext
+ __OBJC_CLASS_RO_$_EMXiCloudHMEHeaderVerifier
+ __OBJC_METACLASS_RO_$_EMAccountMatchResult
+ __OBJC_METACLASS_RO_$_EMEnterOneTimeCodeFieldResponse
+ __OBJC_METACLASS_RO_$_EMOneTimeCodeFieldContext
+ __OBJC_METACLASS_RO_$_EMXiCloudHMEHeaderVerifier
+ ___61-[EMAccountRepository bestAccountMatchForMaskedEmailAddress:]_block_invoke
+ ___61-[EMAccountRepository bestAccountMatchForMaskedEmailAddress:]_block_invoke_2
+ ___64-[EMMailSearchQueryBiomeLogger trackQuerySafety:forQueryString:]_block_invoke
+ ___66+[EMXiCloudHMEHeaderVerifier dkimSignatureCoversXiCloudHMEHeader:]_block_invoke
+ ___75-[EMOneTimeCodeAccelerator didEnterOneTimeCodeFieldWithContext:completion:]_block_invoke
+ ___95-[EMOutgoingMessageRepository outboxPresenceOfUnsentMessageWithMessageIDHeaderHash:completion:]_block_invoke
+ ___block_descriptor_40_ea8_32bs_e30_v16?0"EMAccountMatchResult"8ls32l8
+ ___block_descriptor_40_ea8_32s_e30_v16?0"EMAccountMatchResult"8ls32l8
+ ___block_descriptor_48_ea8_32bs_e5_v8?0ls32l8
+ ___block_descriptor_56_ea8_32bs40bs48w_e27_v16?0"CSAttributedQuery"8lw48l8s32l8s40l8
+ _objc_retain_x7
+ _swift_arrayInitWithCopy
+ _symbolic _____Sg 16GenerativeModels0aB12AvailabilityV6PolicyV
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 5Email21ActivityStateObserverC08ObservedE0V
- -[EMContentRepresentation setSkipMessageReformatting:]
- -[EMContentRepresentation skipMessageReformatting]
- -[EMFetchController performFetchForOTC]
- -[EMLocalSearchInfo initWithQueryStatus:hasQueryEmbedding:hasKeywordResults:hasEmbeddingResults:rankingSignalsByObjectID:]
- -[EMMessageContentCachedMetadata setSkipMessageReformatting:]
- -[EMMessageContentCachedMetadata skipMessageReformatting]
- -[EMSearchQueryState canBeLogged]
- -[EMSearchQueryState isUnsafeQuery]
- -[EMSearchQueryState setIsUnsafeQuery:]
- _OBJC_IVAR_$_EMSearchQueryState._isUnsafeQuery
- ___block_descriptor_48_ea8_32bs40w_e27_v16?0"CSAttributedQuery"8lw40l8s32l8
- _objc_retain_x6
CStrings:
+ "(none)"
+ "<%@ %p queryStatus: %d, hasQueryEmbedding: %@, hasKeywordResults: %@, hasEmbeddingResults: %@ querySafety: %ld rankingSignalsByObjectID.count: %lu>"
+ "<%@: %p> accountMatchResult: %@, accountIsActive: %d"
+ "<%@: %p> emailAddress: %@, canReportUnfocus: %d, provenance: %@"
+ "<%@: %p> match: %@, accountIsActive: %d"
+ "AuthenticatorApp"
+ "Device isChinaRegion=%{bool}d"
+ "EFPropertyKey_accountIsActive"
+ "EFPropertyKey_accountMatchResult"
+ "EFPropertyKey_canReportUnfocus"
+ "EFPropertyKey_emailAddress"
+ "EFPropertyKey_isXiCloudHMEHeaderVerified"
+ "EFPropertyKey_match"
+ "EFPropertyKey_provenance"
+ "EFPropertyKey_querySafety"
+ "Email"
+ "Exact"
+ "Failed to match the masked email address to an account, due to error: %{public}@"
+ "HideDebugMenuInViewOptions"
+ "No email address to match; reporting Unknown without checking accounts"
+ "NoAccountsConfigured"
+ "Not logging query because querySafety=%ld"
+ "One Time Code field has been entered with context %{public}@"
+ "Partial"
+ "Received one-time code response: %{public}@"
+ "Skipped looking for best account match for email address since no completion handler was provided"
+ "TemporaryItems"
+ "TextMessage"
+ "Tracking querySafety=%ld for a query"
+ "Unavailable"
+ "Unknown (%ld)"
+ "Unmatched"
+ "encountered error while looking for an unsent outbox message: %{public}@"
+ "v16@?0@\"EMAccountMatchResult\"8"
+ "x-icloud-hme"
+ "x-icloud-hme-signing-domains"
- "<%@ %p queryStatus: %d, hasQueryEmbedding: %@, hasKeywordResults: %@, hasEmbeddingResults: %@ rankingSignalsByObjectID.count: %lu>"
- "One Time Code field has been entered."
- "SkipMessageReformat"
```
