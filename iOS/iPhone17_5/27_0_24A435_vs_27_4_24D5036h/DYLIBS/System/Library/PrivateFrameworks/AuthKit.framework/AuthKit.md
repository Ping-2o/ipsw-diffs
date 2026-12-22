## AuthKit

> `/System/Library/PrivateFrameworks/AuthKit.framework/AuthKit`

```diff

-559.0.0.0.0
-  __TEXT.__text: 0x1a1ba0
-  __TEXT.__objc_methlist: 0x10584
-  __TEXT.__const: 0xd30
-  __TEXT.__cstring: 0x12f98
-  __TEXT.__oslogstring: 0x15b61
-  __TEXT.__gcc_except_tab: 0x6638
+560.375.1.1.0
+  __TEXT.__text: 0x1af078
+  __TEXT.__objc_methlist: 0x10db4
+  __TEXT.__const: 0xd40
+  __TEXT.__cstring: 0x13853
+  __TEXT.__oslogstring: 0x167ee
+  __TEXT.__gcc_except_tab: 0x67c4
   __TEXT.__dlopen_cstrs: 0x267
-  __TEXT.__ustring: 0x34a
-  __TEXT.__unwind_info: 0x4878
+  __TEXT.__ustring: 0x3be
+  __TEXT.__unwind_info: 0x4a30
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x7908
-  __DATA_CONST.__objc_classlist: 0x7d0
+  __DATA_CONST.__const: 0x7b98
+  __DATA_CONST.__objc_classlist: 0x818
   __DATA_CONST.__objc_catlist: 0x88
-  __DATA_CONST.__objc_protolist: 0x240
+  __DATA_CONST.__objc_protolist: 0x268
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x81c0
-  __DATA_CONST.__objc_protorefs: 0xf0
-  __DATA_CONST.__objc_superrefs: 0x4c8
+  __DATA_CONST.__objc_selrefs: 0x8518
+  __DATA_CONST.__objc_protorefs: 0xf8
+  __DATA_CONST.__objc_superrefs: 0x510
   __DATA_CONST.__objc_arraydata: 0x358
-  __DATA_CONST.__got: 0xbc8
-  __AUTH_CONST.__const: 0x1400
-  __AUTH_CONST.__cfstring: 0x13fc0
-  __AUTH_CONST.__objc_const: 0x2e8c0
+  __DATA_CONST.__got: 0xbe8
+  __AUTH_CONST.__const: 0x1460
+  __AUTH_CONST.__cfstring: 0x14a00
+  __AUTH_CONST.__objc_const: 0x30908
   __AUTH_CONST.__objc_intobj: 0x300
   __AUTH_CONST.__objc_dictobj: 0x410
   __AUTH_CONST.__objc_arrayobj: 0x90
   __AUTH_CONST.__auth_got: 0x528
-  __AUTH.__objc_data: 0x3890
-  __DATA.__objc_ivar: 0x1248
-  __DATA.__data: 0x1bf0
-  __DATA.__bss: 0x6d0
-  __DATA_DIRTY.__objc_data: 0x1590
-  __DATA_DIRTY.__bss: 0x2f0
+  __AUTH.__objc_data: 0x37a0
+  __DATA.__objc_ivar: 0x12ec
+  __DATA.__data: 0x1dd0
+  __DATA.__bss: 0x708
+  __DATA_DIRTY.__objc_data: 0x1950
+  __DATA_DIRTY.__bss: 0x300
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CFNetwork.framework/CFNetwork
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/AAAFoundation.framework/AAAFoundation
   - /System/Library/PrivateFrameworks/AppSupport.framework/AppSupport
   - /System/Library/PrivateFrameworks/AppleIDAuthSupport.framework/AppleIDAuthSupport
+  - /System/Library/PrivateFrameworks/DMCUtilities.framework/DMCUtilities
   - /System/Library/PrivateFrameworks/FrontBoardServices.framework/FrontBoardServices
   - /System/Library/PrivateFrameworks/ManagedConfiguration.framework/ManagedConfiguration
   - /System/Library/PrivateFrameworks/MobileKeyBag.framework/MobileKeyBag

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: A5DF987F-FA8C-3BA0-98E6-FA2E4FF357D4
-  Functions: 6112
-  Symbols:   12304
-  CStrings:  4633
+  UUID: A5A85C06-225C-3200-BB7C-7A2D1ED5C218
+  Functions: 6278
+  Symbols:   12682
+  CStrings:  4775
 
Symbols:
+ +[AKApprovalFlowCardCopy supportsSecureCoding]
+ +[AKApprovalFlowIdentifiers supportsSecureCoding]
+ +[AKApprovalFlowPushInfo supportsSecureCoding]
+ +[AKApprovalFlowViewServiceInterface XPCInterface]
+ +[AKChildAccountModel emailComponentsFromEmail:]
+ +[AKCommandLineUtilities serverFaultForResponse:]
+ +[AKPasskeyAuthorizationCredential supportsSecureCoding]
+ +[AKURLCachePolicyContext supportsSecureCoding]
+ -[AKAccountManager _propertyForKey:account:]
+ -[AKAccountManager _setValue:forKey:account:]
+ -[AKAccountManager dateFromAccount:withKey:]
+ -[AKAccountManager numberFromAccount:withKey:]
+ -[AKAccountManager setDate:forAccount:withKey:]
+ -[AKAccountManager setNumber:forAccount:withKey:]
+ -[AKAccountManager setString:forAccount:withKey:]
+ -[AKAccountManager setStringArray:forAccount:withKey:]
+ -[AKAccountManager stringArrayFromAccount:withKey:]
+ -[AKAccountManager stringFromAccount:withKey:]
+ -[AKAccountRecoveryStepLocalAuthentication _pinViewAttributesFromResponse:]
+ -[AKAnalyticsSender .cxx_destruct]
+ -[AKAnalyticsSender initWithAnalyticsReporter:]
+ -[AKAnalyticsSender init]
+ -[AKAnalyticsSender sendAnalyticsEventNamed:context:account:error:]
+ -[AKAppleIDAuthenticationCommandLineContext childAppleID]
+ -[AKAppleIDAuthenticationCommandLineContext setChildAppleID:]
+ -[AKAppleIDAuthenticationContext(Accounts) shouldMatchAccountByUsername]
+ -[AKAppleIDPasskeyCredential prfOutput]
+ -[AKAppleIDPasskeyCredential setPrfOutput:]
+ -[AKAppleIDPasskeyCredentialRequestContext prfSeed]
+ -[AKAppleIDPasskeyCredentialRequestContext setPrfSeed:]
+ -[AKAppleIDServerResourceLoadDelegate continuationHeaders]
+ -[AKAppleIDServerResourceLoadDelegate gsTokenIdentifier]
+ -[AKAppleIDServerResourceLoadDelegate pushTransactionID]
+ -[AKAppleIDServerResourceLoadDelegate setContinuationHeaders:]
+ -[AKAppleIDServerResourceLoadDelegate setGsTokenIdentifier:]
+ -[AKAppleIDServerResourceLoadDelegate setPushTransactionID:]
+ -[AKAppleIDServerResourceLoadDelegate setSkipProcessBAAExclusionCheck:]
+ -[AKAppleIDServerResourceLoadDelegate skipProcessBAAExclusionCheck]
+ -[AKAppleIDSession setSkipProcessBAAExclusionCheck:]
+ -[AKAppleIDSession skipProcessBAAExclusionCheck]
+ -[AKAppleIDSessionContext setSkipProcessExclusionCheck:]
+ -[AKAppleIDSessionContext skipProcessExclusionCheck]
+ -[AKApprovalFlowCardCopy .cxx_destruct]
+ -[AKApprovalFlowCardCopy copyWithZone:]
+ -[AKApprovalFlowCardCopy description]
+ -[AKApprovalFlowCardCopy encodeWithCoder:]
+ -[AKApprovalFlowCardCopy initWithCoder:]
+ -[AKApprovalFlowCardCopy initWithTitle:subtitle:primaryActionTitle:]
+ -[AKApprovalFlowCardCopy primaryActionTitle]
+ -[AKApprovalFlowCardCopy subtitle]
+ -[AKApprovalFlowCardCopy title]
+ -[AKApprovalFlowContext approvalCode]
+ -[AKApprovalFlowContext cardCopy]
+ -[AKApprovalFlowContext flowIdentifiers]
+ -[AKApprovalFlowContext initWithCodeType:flowIdentifiers:ruiURLString:pushInfo:approvalCode:cardCopy:serverRequestConfiguration:]
+ -[AKApprovalFlowContext pushInfo]
+ -[AKApprovalFlowContext ruiURLString]
+ -[AKApprovalFlowIdentifiers .cxx_destruct]
+ -[AKApprovalFlowIdentifiers copyWithZone:]
+ -[AKApprovalFlowIdentifiers description]
+ -[AKApprovalFlowIdentifiers encodeWithCoder:]
+ -[AKApprovalFlowIdentifiers flowKey]
+ -[AKApprovalFlowIdentifiers initWithCoder:]
+ -[AKApprovalFlowIdentifiers initWithFlowKey:telemetryFlowID:]
+ -[AKApprovalFlowIdentifiers telemetryFlowID]
+ -[AKApprovalFlowPushInfo .cxx_destruct]
+ -[AKApprovalFlowPushInfo copyWithZone:]
+ -[AKApprovalFlowPushInfo description]
+ -[AKApprovalFlowPushInfo encodeWithCoder:]
+ -[AKApprovalFlowPushInfo idmsData]
+ -[AKApprovalFlowPushInfo initWithCoder:]
+ -[AKApprovalFlowPushInfo initWithPushCommand:idmsData:]
+ -[AKApprovalFlowPushInfo pushCommand]
+ -[AKAttestationRequestData setSkipProcessExclusionCheck:]
+ -[AKAttestationRequestData skipProcessExclusionCheck]
+ -[AKAuthorizationContext setTelemetryFlowID:]
+ -[AKAuthorizationContext telemetryFlowID]
+ -[AKBasicServerRequest additionalHeaders]
+ -[AKBasicServerRequest gsTokenID]
+ -[AKBasicServerRequest setAdditionalHeaders:]
+ -[AKBasicServerRequest setGsTokenID:]
+ -[AKCDPFactory beginCreateDBRRecordForPasskeyWithAltDSID:credentialID:prfOutput:force:completion:]
+ -[AKCLIServerUIFlowController _resetLoopProtectionState]
+ -[AKCLIServerUIFlowController _shouldAbortForRepeatedOrExcessiveResponse:]
+ -[AKChildAccountModel resolvedAppleIDWithServerInfo:]
+ -[AKChildAccountRequestHelper _logResponseForStep:data:httpResponse:]
+ -[AKChildAccountRequestHelper _maskedHeaderFields:]
+ -[AKConfiguration approvalFlowTimeoutSecondsOverride]
+ -[AKConfiguration callerContactRecencyWindowSecondsOverride]
+ -[AKConfiguration setCallerContactRecencyWindowSecondsOverride:]
+ -[AKDevice isAuthenticatedGuestMode]
+ -[AKDevice isSharedIPad]
+ -[AKDevice supportsSharedIPadPasscodeAuth]
+ -[AKDeviceListDeltaMessagePayload stableID]
+ -[AKDeviceListRequestContext setTelemetryFlowID:]
+ -[AKDeviceListRequestContext telemetryFlowID]
+ -[AKOSEligibilityManager regulatoryCountryRegionsForDomain:]
+ -[AKPasskeyAuthorizationCredential .cxx_destruct]
+ -[AKPasskeyAuthorizationCredential authenticatorData]
+ -[AKPasskeyAuthorizationCredential clientDataJSON]
+ -[AKPasskeyAuthorizationCredential credentialID]
+ -[AKPasskeyAuthorizationCredential description]
+ -[AKPasskeyAuthorizationCredential encodeWithCoder:]
+ -[AKPasskeyAuthorizationCredential extensionData]
+ -[AKPasskeyAuthorizationCredential initWithCoder:]
+ -[AKPasskeyAuthorizationCredential initWithUserIdentifier:requestID:credentialID:authenticatorData:clientDataJSON:signature:userHandle:prfOutput:extensionData:]
+ -[AKPasskeyAuthorizationCredential prfOutput]
+ -[AKPasskeyAuthorizationCredential requestID]
+ -[AKPasskeyAuthorizationCredential signature]
+ -[AKPasskeyAuthorizationCredential userHandle]
+ -[AKPasskeyAuthorizationCredential userIdentifier]
+ -[AKSMSCodeApprovalController init]
+ -[AKSMSCodeApprovalController presentSMSApprovalForCode:completion:]
+ -[AKSMSCodeApprovalController validatePrimaryUserIsExpectingSMSCode:completion:]
+ -[AKSMSCodeApprovalController validateSMSSender:completion:]
+ -[AKScopedTokenCLIController _refreshAllTokensForAltDSID:completion:]
+ -[AKScopedTokenCLIController refreshAllTokensForAltDSID:completion:]
+ -[AKServerBackoffCLIController clearBackoffCacheWithCompletion:]
+ -[AKServerBackoffCLIController init]
+ -[AKServerBackoffCLIController injectBackoffForURLBagKey:clientBundleID:proxiedAppBundleID:durationSeconds:completion:]
+ -[AKServerBackoffCLIController readCacheForURLBagKey:completion:]
+ -[AKServerBackoffController _clientInfoForContext:urlBagKey:]
+ -[AKServerBackoffController _sendBackoffEventNamed:clientInfo:]
+ -[AKServerBackoffController reportClientBackoffTelemetryForContext:urlBagKey:]
+ -[AKServerBackoffHelper _backoffControllerWhenFeatureEnabled]
+ -[AKServerBackoffHelper shouldBackoffRequest:urlBagKey:]
+ -[AKServerRequestConfiguration continuationHeaders]
+ -[AKServerRequestConfiguration setContinuationHeaders:]
+ -[AKServerRequestConfiguration setShouldReturnContinuationHeaders:]
+ -[AKServerRequestConfiguration shouldReturnContinuationHeaders]
+ -[AKSignoutInfo setTelemetryFlowID:]
+ -[AKSignoutInfo telemetryFlowID]
+ -[AKTransparencyController init]
+ -[AKTransparencyController metadataForAltDSID:flowId:completion:]
+ -[AKURLCachePolicyContext bypassesURLCache]
+ -[AKURLCachePolicyContext copyWithZone:]
+ -[AKURLCachePolicyContext encodeWithCoder:]
+ -[AKURLCachePolicyContext initWithBypassesURLCache:]
+ -[AKURLCachePolicyContext initWithCoder:]
+ -[AKURLSession URLSession:dataTask:willCacheResponse:completionHandler:]
+ -[AKURLSession requestByEnforcingURLCachePolicy:]
+ -[AKURLSession shouldBypassURLCacheForRequest:]
+ -[AKUserInformation _parsePasskeyDBRInfo:]
+ -[AKUserInformation passkeyDBRCredentialIDsNeedingRecord]
+ -[AKUserInformation passkeyDBRCredentialIDsWithRecord]
+ -[AKUserInformation passkeyPRFSeed]
+ -[AKUserInformation setPasskeyDBRCredentialIDsNeedingRecord:]
+ -[AKUserInformation setPasskeyDBRCredentialIDsWithRecord:]
+ -[AKUserInformation setPasskeyPRFSeed:]
+ -[AKUserInformation setTcEligibility:]
+ -[AKUserInformation tcEligibility]
+ -[NSData(AuthKit) ak_base64UrlEncodedString]
+ -[NSMutableURLRequest(AKURLCachePolicy) ak_updateWithURLCachePolicyContext:]
+ -[NSMutableURLRequest(AuthKit) ak_addAttestationDataHeadersSkippingProcessExclusionCheck:]
+ -[NSMutableURLRequest(AuthKit) ak_addAuthenticatedGuestModeHeader]
+ -[NSMutableURLRequest(AuthKit) ak_addPushTransactionIdHeader:]
+ -[NSURLRequest(AKURLCachePolicy) ak_extractURLCachePolicyContext]
+ GCC_except_table100
+ GCC_except_table107
+ GCC_except_table110
+ GCC_except_table114
+ GCC_except_table139
+ GCC_except_table141
+ GCC_except_table142
+ GCC_except_table143
+ GCC_except_table147
+ GCC_except_table148
+ GCC_except_table149
+ GCC_except_table161
+ GCC_except_table165
+ GCC_except_table170
+ GCC_except_table177
+ GCC_except_table194
+ GCC_except_table197
+ GCC_except_table203
+ GCC_except_table218
+ GCC_except_table229
+ GCC_except_table230
+ GCC_except_table232
+ GCC_except_table235
+ GCC_except_table236
+ GCC_except_table237
+ GCC_except_table238
+ GCC_except_table241
+ GCC_except_table243
+ GCC_except_table282
+ GCC_except_table301
+ GCC_except_table304
+ GCC_except_table307
+ GCC_except_table315
+ GCC_except_table316
+ GCC_except_table318
+ GCC_except_table319
+ GCC_except_table320
+ GCC_except_table321
+ GCC_except_table322
+ GCC_except_table323
+ GCC_except_table324
+ GCC_except_table356
+ GCC_except_table365
+ GCC_except_table379
+ GCC_except_table380
+ GCC_except_table381
+ GCC_except_table382
+ GCC_except_table383
+ GCC_except_table384
+ GCC_except_table385
+ GCC_except_table386
+ GCC_except_table64
+ GCC_except_table97
+ GCC_except_table99
+ _AKAppleIDAuthenticationAppProvidedContextApproval
+ _AKAppleSMSSenderListKey
+ _AKApprovalFlowErrorIsEndWithoutFailure
+ _AKAuthenticationSMSCodeHeaderField
+ _AKNumberPropertyKeyTCEligibility
+ _AKOSEDomainFirstPartyAppConsentRequired
+ _AKOSEDomainTeenAttachedToFamilyOfferToJoin
+ _AKPasskeyDBRCredentialIDResponseKey
+ _AKPasskeyDBRInfoResponseKey
+ _AKPasskeyDBRNeedsRecordResponseKey
+ _AKPasskeyDBRPRFSeedResponseKey
+ _AKPasskeyDBRPasskeysResponseKey
+ _AKPrivateConnectionEntitlement
+ _AKRiskingSignalActiveCallTypeKey
+ _AKRiskingSignalCallerContactRecencyKey
+ _AKRiskingSignalsActionKey
+ _AKRiskingSignalsDirectiveKey
+ _AKRiskingSignalsPostbackKey
+ _AKSecrecyFeatureServerDrivenApprovalFlowSMS
+ _AKTTRComponentID
+ _AKTTRComponentName
+ _AKTTRComponentVersion
+ _AKTemporaryCollectRiskingSignalsHeaderKey
+ _AKTemporaryRiskingSignalsHeaderKey
+ _AKTrustLossNotification
+ _AKURLBagKeyFetchPasskeyPrfSalt
+ _AKURLBagKeyHasActiveSMSCode
+ _AKURLBagKeyPDPRecreateWithFallback
+ _AKURLBagKeyPresentSMSProtectionFlow
+ _AKURLBagKeySMSApprovalFlowEnabled
+ _AKURLBagKeySavePasskeyPrfSalt
+ _AKURLBagKeyStartPasskeyAuthentication
+ _AKURLCachePolicyNSURLPropertyKey
+ _OBJC_CLASS_$_AKApprovalFlowCardCopy
+ _OBJC_CLASS_$_AKApprovalFlowIdentifiers
+ _OBJC_CLASS_$_AKApprovalFlowPushInfo
+ _OBJC_CLASS_$_AKApprovalFlowViewServiceInterface
+ _OBJC_CLASS_$_AKPasskeyAuthorizationCredential
+ _OBJC_CLASS_$_AKSMSCodeApprovalController
+ _OBJC_CLASS_$_AKServerBackoffCLIController
+ _OBJC_CLASS_$_AKTransparencyController
+ _OBJC_CLASS_$_AKURLCachePolicyContext
+ _OBJC_CLASS_$_DMCMultiUserModeUtilities
+ _OBJC_IVAR_$_AKAnalyticsSender._analyticsReporter
+ _OBJC_IVAR_$_AKAppleIDAuthenticationCommandLineContext._childAppleID
+ _OBJC_IVAR_$_AKAppleIDPasskeyCredential._prfOutput
+ _OBJC_IVAR_$_AKAppleIDPasskeyCredentialRequestContext._prfSeed
+ _OBJC_IVAR_$_AKAppleIDServerResourceLoadDelegate._gsTokenIdentifier
+ _OBJC_IVAR_$_AKAppleIDServerResourceLoadDelegate._pushTransactionID
+ _OBJC_IVAR_$_AKAppleIDServerResourceLoadDelegate._skipProcessBAAExclusionCheck
+ _OBJC_IVAR_$_AKAppleIDSession._skipProcessBAAExclusionCheck
+ _OBJC_IVAR_$_AKAppleIDSessionContext._skipProcessExclusionCheck
+ _OBJC_IVAR_$_AKApprovalFlowCardCopy._primaryActionTitle
+ _OBJC_IVAR_$_AKApprovalFlowCardCopy._subtitle
+ _OBJC_IVAR_$_AKApprovalFlowCardCopy._title
+ _OBJC_IVAR_$_AKApprovalFlowContext._approvalCode
+ _OBJC_IVAR_$_AKApprovalFlowContext._cardCopy
+ _OBJC_IVAR_$_AKApprovalFlowContext._flowIdentifiers
+ _OBJC_IVAR_$_AKApprovalFlowContext._pushInfo
+ _OBJC_IVAR_$_AKApprovalFlowContext._ruiURLString
+ _OBJC_IVAR_$_AKApprovalFlowIdentifiers._flowKey
+ _OBJC_IVAR_$_AKApprovalFlowIdentifiers._telemetryFlowID
+ _OBJC_IVAR_$_AKApprovalFlowPushInfo._idmsData
+ _OBJC_IVAR_$_AKApprovalFlowPushInfo._pushCommand
+ _OBJC_IVAR_$_AKAttestationRequestData._skipProcessExclusionCheck
+ _OBJC_IVAR_$_AKAuthorizationContext._telemetryFlowID
+ _OBJC_IVAR_$_AKBasicServerRequest._additionalHeaders
+ _OBJC_IVAR_$_AKBasicServerRequest._gsTokenID
+ _OBJC_IVAR_$_AKCLIServerUIFlowController._consecutiveRepeatCount
+ _OBJC_IVAR_$_AKCLIServerUIFlowController._lastProcessedResponseDataHash
+ _OBJC_IVAR_$_AKCLIServerUIFlowController._lastProcessedResponseURL
+ _OBJC_IVAR_$_AKCLIServerUIFlowController._totalStepCount
+ _OBJC_IVAR_$_AKDeviceListDeltaMessagePayload._stableID
+ _OBJC_IVAR_$_AKDeviceListRequestContext._telemetryFlowID
+ _OBJC_IVAR_$_AKPasskeyAuthorizationCredential._authenticatorData
+ _OBJC_IVAR_$_AKPasskeyAuthorizationCredential._clientDataJSON
+ _OBJC_IVAR_$_AKPasskeyAuthorizationCredential._credentialID
+ _OBJC_IVAR_$_AKPasskeyAuthorizationCredential._extensionData
+ _OBJC_IVAR_$_AKPasskeyAuthorizationCredential._prfOutput
+ _OBJC_IVAR_$_AKPasskeyAuthorizationCredential._requestID
+ _OBJC_IVAR_$_AKPasskeyAuthorizationCredential._signature
+ _OBJC_IVAR_$_AKPasskeyAuthorizationCredential._userHandle
+ _OBJC_IVAR_$_AKPasskeyAuthorizationCredential._userIdentifier
+ _OBJC_IVAR_$_AKServerBackoffHelper._aaaFoundationBackoffController
+ _OBJC_IVAR_$_AKServerRequestConfiguration._continuationHeaders
+ _OBJC_IVAR_$_AKServerRequestConfiguration._shouldReturnContinuationHeaders
+ _OBJC_IVAR_$_AKSignoutInfo._telemetryFlowID
+ _OBJC_IVAR_$_AKURLCachePolicyContext._bypassesURLCache
+ _OBJC_IVAR_$_AKUserInformation._passkeyDBRCredentialIDsNeedingRecord
+ _OBJC_IVAR_$_AKUserInformation._passkeyDBRCredentialIDsWithRecord
+ _OBJC_IVAR_$_AKUserInformation._passkeyPRFSeed
+ _OBJC_IVAR_$_AKUserInformation._tcEligibility
+ _OBJC_METACLASS_$_AKApprovalFlowCardCopy
+ _OBJC_METACLASS_$_AKApprovalFlowIdentifiers
+ _OBJC_METACLASS_$_AKApprovalFlowPushInfo
+ _OBJC_METACLASS_$_AKApprovalFlowViewServiceInterface
+ _OBJC_METACLASS_$_AKPasskeyAuthorizationCredential
+ _OBJC_METACLASS_$_AKSMSCodeApprovalController
+ _OBJC_METACLASS_$_AKServerBackoffCLIController
+ _OBJC_METACLASS_$_AKTransparencyController
+ _OBJC_METACLASS_$_AKURLCachePolicyContext
+ __AKAppleIDSessionContextSkipProcessExclusionCheckKey
+ __AKApprovalFlowTimeoutSecondsOverrideKey
+ __AKCallerContactRecencyWindowSecondsOverrideKey
+ __AKHTTPHeaderMultiUserGuestMode
+ __AKInformationStableIDKey
+ __AKLogAASecurity
+ __AKLogAASecurity.log
+ __AKLogAASecurity.onceToken
+ __AKPushTransactionID
+ __AKURLCachePolicyContextBypassesURLCacheKey
+ __OBJC_$_CLASS_METHODS_AKApprovalFlowCardCopy
+ __OBJC_$_CLASS_METHODS_AKApprovalFlowIdentifiers
+ __OBJC_$_CLASS_METHODS_AKApprovalFlowPushInfo
+ __OBJC_$_CLASS_METHODS_AKApprovalFlowViewServiceInterface
+ __OBJC_$_CLASS_METHODS_AKChildAccountModel
+ __OBJC_$_CLASS_METHODS_AKCommandLineUtilities
+ __OBJC_$_CLASS_METHODS_AKPasskeyAuthorizationCredential
+ __OBJC_$_CLASS_METHODS_AKURLCachePolicyContext
+ __OBJC_$_CLASS_METHODS_NSMutableURLRequest(AKTokenScoping|AKURLCachePolicy|AuthKit)
+ __OBJC_$_CLASS_PROP_LIST_AKApprovalFlowCardCopy
+ __OBJC_$_CLASS_PROP_LIST_AKApprovalFlowIdentifiers
+ __OBJC_$_CLASS_PROP_LIST_AKApprovalFlowPushInfo
+ __OBJC_$_CLASS_PROP_LIST_AKPasskeyAuthorizationCredential
+ __OBJC_$_CLASS_PROP_LIST_AKURLCachePolicyContext
+ __OBJC_$_INSTANCE_METHODS_AKAnalyticsSender
+ __OBJC_$_INSTANCE_METHODS_AKApprovalFlowCardCopy
+ __OBJC_$_INSTANCE_METHODS_AKApprovalFlowIdentifiers
+ __OBJC_$_INSTANCE_METHODS_AKApprovalFlowPushInfo
+ __OBJC_$_INSTANCE_METHODS_AKPasskeyAuthorizationCredential
+ __OBJC_$_INSTANCE_METHODS_AKSMSCodeApprovalController
+ __OBJC_$_INSTANCE_METHODS_AKServerBackoffCLIController
+ __OBJC_$_INSTANCE_METHODS_AKTransparencyController
+ __OBJC_$_INSTANCE_METHODS_AKURLCachePolicyContext
+ __OBJC_$_INSTANCE_METHODS_NSMutableURLRequest(AKTokenScoping|AKURLCachePolicy|AuthKit)
+ __OBJC_$_INSTANCE_METHODS_NSURLRequest(AKTokenScoping|AKURLCachePolicy|AuthKit)
+ __OBJC_$_INSTANCE_VARIABLES_AKAnalyticsSender
+ __OBJC_$_INSTANCE_VARIABLES_AKApprovalFlowCardCopy
+ __OBJC_$_INSTANCE_VARIABLES_AKApprovalFlowIdentifiers
+ __OBJC_$_INSTANCE_VARIABLES_AKApprovalFlowPushInfo
+ __OBJC_$_INSTANCE_VARIABLES_AKPasskeyAuthorizationCredential
+ __OBJC_$_INSTANCE_VARIABLES_AKURLCachePolicyContext
+ __OBJC_$_PROP_LIST_AKApprovalFlowCardCopy
+ __OBJC_$_PROP_LIST_AKApprovalFlowIdentifiers
+ __OBJC_$_PROP_LIST_AKApprovalFlowPushInfo
+ __OBJC_$_PROP_LIST_AKCDPFactory
+ __OBJC_$_PROP_LIST_AKPasskeyAuthorizationCredential
+ __OBJC_$_PROP_LIST_AKTransparencyController
+ __OBJC_$_PROP_LIST_AKURLCachePolicyContext
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_AKAnisetteDataProviding
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_AKApprovalFlowViewServiceProtocol
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_AKCDPFactoryProtocol
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_AKODIAssessmentSending
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_AKTransparencyInterface
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AKAnisetteDataProviding
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AKApprovalFlowViewServiceProtocol
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AKCDPFactoryProtocol
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AKODIAssessmentSending
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AKTransparencyInterface
+ __OBJC_$_PROTOCOL_REFS_AKAnisetteDataProviding
+ __OBJC_$_PROTOCOL_REFS_AKApprovalFlowViewServiceProtocol
+ __OBJC_$_PROTOCOL_REFS_AKCDPFactoryProtocol
+ __OBJC_$_PROTOCOL_REFS_AKODIAssessmentSending
+ __OBJC_$_PROTOCOL_REFS_AKTransparencyInterface
+ __OBJC_CLASS_PROTOCOLS_$_AKAnisetteProvisioningController
+ __OBJC_CLASS_PROTOCOLS_$_AKApprovalFlowCardCopy
+ __OBJC_CLASS_PROTOCOLS_$_AKApprovalFlowIdentifiers
+ __OBJC_CLASS_PROTOCOLS_$_AKApprovalFlowPushInfo
+ __OBJC_CLASS_PROTOCOLS_$_AKCDPFactory
+ __OBJC_CLASS_PROTOCOLS_$_AKPasskeyAuthorizationCredential
+ __OBJC_CLASS_PROTOCOLS_$_AKTransparencyController
+ __OBJC_CLASS_PROTOCOLS_$_AKURLCachePolicyContext
+ __OBJC_CLASS_RO_$_AKApprovalFlowCardCopy
+ __OBJC_CLASS_RO_$_AKApprovalFlowIdentifiers
+ __OBJC_CLASS_RO_$_AKApprovalFlowPushInfo
+ __OBJC_CLASS_RO_$_AKApprovalFlowViewServiceInterface
+ __OBJC_CLASS_RO_$_AKPasskeyAuthorizationCredential
+ __OBJC_CLASS_RO_$_AKSMSCodeApprovalController
+ __OBJC_CLASS_RO_$_AKServerBackoffCLIController
+ __OBJC_CLASS_RO_$_AKTransparencyController
+ __OBJC_CLASS_RO_$_AKURLCachePolicyContext
+ __OBJC_LABEL_PROTOCOL_$_AKAnisetteDataProviding
+ __OBJC_LABEL_PROTOCOL_$_AKApprovalFlowViewServiceProtocol
+ __OBJC_LABEL_PROTOCOL_$_AKCDPFactoryProtocol
+ __OBJC_LABEL_PROTOCOL_$_AKODIAssessmentSending
+ __OBJC_LABEL_PROTOCOL_$_AKTransparencyInterface
+ __OBJC_METACLASS_RO_$_AKApprovalFlowCardCopy
+ __OBJC_METACLASS_RO_$_AKApprovalFlowIdentifiers
+ __OBJC_METACLASS_RO_$_AKApprovalFlowPushInfo
+ __OBJC_METACLASS_RO_$_AKApprovalFlowViewServiceInterface
+ __OBJC_METACLASS_RO_$_AKPasskeyAuthorizationCredential
+ __OBJC_METACLASS_RO_$_AKSMSCodeApprovalController
+ __OBJC_METACLASS_RO_$_AKServerBackoffCLIController
+ __OBJC_METACLASS_RO_$_AKTransparencyController
+ __OBJC_METACLASS_RO_$_AKURLCachePolicyContext
+ __OBJC_PROTOCOL_$_AKAnisetteDataProviding
+ __OBJC_PROTOCOL_$_AKApprovalFlowViewServiceProtocol
+ __OBJC_PROTOCOL_$_AKCDPFactoryProtocol
+ __OBJC_PROTOCOL_$_AKODIAssessmentSending
+ __OBJC_PROTOCOL_$_AKTransparencyInterface
+ __OBJC_PROTOCOL_REFERENCE_$_AKApprovalFlowViewServiceProtocol
+ ___119-[AKServerBackoffCLIController injectBackoffForURLBagKey:clientBundleID:proxiedAppBundleID:durationSeconds:completion:]_block_invoke
+ ___24-[AKDevice isSharedIPad]_block_invoke
+ ___36-[AKDevice isAuthenticatedGuestMode]_block_invoke
+ ___50+[AKApprovalFlowViewServiceInterface XPCInterface]_block_invoke
+ ___51-[AKChildAccountRequestHelper _maskedHeaderFields:]_block_invoke
+ ___60-[AKSMSCodeApprovalController validateSMSSender:completion:]_block_invoke
+ ___64-[AKServerBackoffCLIController clearBackoffCacheWithCompletion:]_block_invoke
+ ___65-[AKServerBackoffCLIController readCacheForURLBagKey:completion:]_block_invoke
+ ___65-[AKTransparencyController metadataForAltDSID:flowId:completion:]_block_invoke
+ ___68-[AKSMSCodeApprovalController presentSMSApprovalForCode:completion:]_block_invoke
+ ___68-[AKScopedTokenCLIController refreshAllTokensForAltDSID:completion:]_block_invoke
+ ___69-[AKScopedTokenCLIController _refreshAllTokensForAltDSID:completion:]_block_invoke
+ ___80-[AKSMSCodeApprovalController validatePrimaryUserIsExpectingSMSCode:completion:]_block_invoke
+ ___98-[AKCDPFactory beginCreateDBRRecordForPasskeyWithAltDSID:credentialID:prfOutput:force:completion:]_block_invoke
+ ____AKLogAASecurity_block_invoke
+ ___block_descriptor_56_e8_32s40s48s_e35_v32?0"NSString"8"NSString"16^B24ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32bs40r_e17_v16?0"NSError"8ls32l8r40l8
+ ___block_descriptor_64_e8_32bs40r_e20_v20?0B8"NSError"12ls32l8r40l8
+ ___block_descriptor_64_e8_32bs40r_e30_v24?0"NSString"8"NSError"16ls32l8r40l8
+ ___getAAFServerBackoffControllerClass_block_invoke
+ ___getASAuthorizationPublicKeyCredentialPRFAssertionInputValuesClass_block_invoke
+ ___getASAuthorizationPublicKeyCredentialPRFRegistrationInputClass_block_invoke
+ ___os_log_helper_16_2_3_8_0_8_64_8_64
+ _getAAFServerBackoffControllerClass
+ _getAAFServerBackoffControllerClass.softClass
+ _getASAuthorizationPublicKeyCredentialPRFAssertionInputValuesClass
+ _getASAuthorizationPublicKeyCredentialPRFAssertionInputValuesClass.softClass
+ _getASAuthorizationPublicKeyCredentialPRFRegistrationInputClass
+ _getASAuthorizationPublicKeyCredentialPRFRegistrationInputClass.softClass
+ _isAuthenticatedGuestMode.isAuthenticatedGuestMode
+ _isAuthenticatedGuestMode.onceToken
+ _isSharedIPad.isSharedIPad
+ _isSharedIPad.onceToken
+ _kAKAnalyticsApprovalCodeType
+ _kAKAnalyticsContextType
+ _kAKAnalyticsEvent2FAApprovalFlowEnd
+ _kAKAnalyticsEvent2FAApprovalFlowStart
+ _kAKAnalyticsEventAppleSMSSenderDetected
+ _kAKAnalyticsEventBackoffClient
+ _kAKAnalyticsEventBackoffServer
+ _kAKAnalyticsEventCallSignalsRequested
+ _kAKAnalyticsEventCheck2FACodeLegitimacy
+ _kAKAnalyticsEventLocalAuthentication
+ _kAKAnalyticsEventPushReceived
+ _kAKAnalyticsEventSignInDisclosure
+ _kAKAnalyticsEventSignoutEnd
+ _kAKAnalyticsEventSignoutStart
+ _kAKAnalyticsEventTDIDTrustLoss
+ _kAKAnalyticsEventTDLChangePushReceived
+ _kAKApprovalFlowApprovalCodeKey
+ _kAKApprovalFlowCardCopyKey
+ _kAKApprovalFlowCardCopyPrimaryActionTitleKey
+ _kAKApprovalFlowCardCopySubtitleKey
+ _kAKApprovalFlowCardCopyTitleKey
+ _kAKApprovalFlowContextKey
+ _kAKApprovalFlowFlowIdentifiersKey
+ _kAKApprovalFlowIdentifiersFlowKeyKey
+ _kAKApprovalFlowIdentifiersTelemetryFlowIDKey
+ _kAKApprovalFlowPushInfoIdMSDataKey
+ _kAKApprovalFlowPushInfoKey
+ _kAKApprovalFlowPushInfoPushCommandKey
+ _kAKApprovalFlowRUIURLStringKey
+ _kAKBasicServerRequestAdditionalHeaders
+ _kAKBasicServerRequestGSTokenID
+ _kAKFirstPartyAppConsentRequiredDomain
+ _kAKSignoutInfoTelemetryFlowIDKey
+ _kAKTeenAttachedToFamilyOfferToJoinDomain
+ _kApprovalFlowAppleAccountAvatarViewRemoteUITag
+ _kApprovalFlowSMSRemoteUITag
+ _kApprovalFlowSignInDisclosureViewRemoteUITag
- -[AKAccountManager previousAccountInfoRefreshDateForAccount:]
- -[AKAccountManager setPreviousAccountInfoRefreshDate:forAccount:]
- -[AKAppleIDAuthenticationController __presentTestApprovalFlowWithXML:completion:]
- -[AKAppleIDServerResourceLoadDelegate _retrieveContinuationHeaders]
- -[AKApprovalFlowContext baseURLString]
- -[AKApprovalFlowContext initWithCodeType:baseURLString:initialXML:]
- -[AKApprovalFlowContext initialXML]
- -[AKApprovalFlowContext setServerRequestConfiguration:]
- -[AKDevice coverGlassColor]
- -[AKDevice isMultiUserMode]
- -[AKDevice setCoverGlassColor:]
- -[AKFeatureManager isBackgroundiCloudSignInEnabled]
- -[AKFeatureManager isTrustedDeviceIdEnabled]
- -[AKRemoteDevice coverGlassColorCode]
- -[AKRemoteDevice secureDeviceId]
- -[AKRemoteDevice setCoverGlassColorCode:]
- -[AKRemoteDevice setSecureDeviceId:]
- -[AKRemoteDevice setStableId:]
- -[AKRemoteDevice stableId]
- -[AKURLBag isBackgroundiCloudSignInEnabled]
- GCC_except_table112
- GCC_except_table120
- GCC_except_table121
- GCC_except_table124
- GCC_except_table150
- GCC_except_table160
- GCC_except_table162
- GCC_except_table168
- GCC_except_table171
- GCC_except_table173
- GCC_except_table184
- GCC_except_table193
- GCC_except_table208
- GCC_except_table211
- GCC_except_table212
- GCC_except_table213
- GCC_except_table216
- GCC_except_table220
- GCC_except_table228
- GCC_except_table257
- GCC_except_table258
- GCC_except_table259
- GCC_except_table261
- GCC_except_table263
- GCC_except_table264
- GCC_except_table265
- GCC_except_table266
- GCC_except_table272
- GCC_except_table292
- GCC_except_table293
- GCC_except_table311
- GCC_except_table314
- GCC_except_table327
- GCC_except_table328
- GCC_except_table329
- GCC_except_table330
- GCC_except_table331
- GCC_except_table332
- GCC_except_table333
- GCC_except_table334
- GCC_except_table335
- GCC_except_table336
- GCC_except_table375
- GCC_except_table376
- GCC_except_table54
- GCC_except_table59
- GCC_except_table60
- _AKAuthenticationBackgroundSignInKey
- _AKCarouselAlertSupplementViewApprovalFlow
- _AKCarouselApprovalFlowAlertIdentifier
- _AKDeviceCoverGlassColorCodeKey
- _AKDeviceStableIdKey
- _AKPreviousAccountInfoRefreshDateKey
- _AKSecureDeviceIdKey
- _NRDevicePropertyDeviceCoverGlassColor
- _OBJC_IVAR_$_AKApprovalFlowContext._baseURLString
- _OBJC_IVAR_$_AKApprovalFlowContext._initialXML
- _OBJC_IVAR_$_AKApprovalFlowContext._lock
- _OBJC_IVAR_$_AKDevice._coverGlassColor
- _OBJC_IVAR_$_AKDevice._shouldUpdateCoverGlassColor
- _OBJC_IVAR_$_AKRemoteDevice._coverGlassColorCode
- _OBJC_IVAR_$_AKRemoteDevice._secureDeviceId
- _OBJC_IVAR_$_AKRemoteDevice._stableId
- __AKCoverGlassColorKey
- __AKURLBagKeyBackgroundiCloudSignInConfigKey
- __OBJC_$_CLASS_METHODS_NSMutableURLRequest(AKTokenScoping|AuthKit)
- __OBJC_$_INSTANCE_METHODS_NSMutableURLRequest(AKTokenScoping|AuthKit)
- __OBJC_$_INSTANCE_METHODS_NSURLRequest(AKTokenScoping|AuthKit)
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_AKAuthKitUIMacServiceProtocol
- __OBJC_$_PROTOCOL_METHOD_TYPES_AKAuthKitUIMacServiceProtocol
- ___27-[AKDevice coverGlassColor]_block_invoke
- ___27-[AKDevice isMultiUserMode]_block_invoke
- ___31-[AKDevice setCoverGlassColor:]_block_invoke
- ___51-[AKApprovalFlowContext serverRequestConfiguration]_block_invoke
- ___55-[AKApprovalFlowContext setServerRequestConfiguration:]_block_invoke
- ___81-[AKAppleIDAuthenticationController __presentTestApprovalFlowWithXML:completion:]_block_invoke
- ___96-[AKAuthorizationController fetchPrimaryApplicationInformationForWebServiceWithInfo:completion:]_block_invoke_2
- ___block_descriptor_48_e8_32r40r_e5_v8?0lr32l8r40l8
- ___block_descriptor_48_e8_32s40bs_e46_v32?0"NSData"8"NSURLResponse"16"NSError"24ls32l8s40l8
- ___block_descriptor_80_e8_32bs40r48r56r_e34_v24?0"NSDictionary"8"NSError"16lr40l8r48l8r56l8s32l8
- _isMultiUserMode.isMultiUserMode
- _isMultiUserMode.onceToken
- _kAKApprovalFlowBaseURLStringKey
- _kAKApprovalFlowInitialXMLKey
CStrings:
+ "621449"
+ "<%@: %p codeType=%@ flowIdentifiers=%@ ruiURLString=%@ hasPushInfo=%@ cardCopy=%@>"
+ "<%@: %p flowKey=%@ telemetryFlowID=%@>"
+ "<%@: %p pushCommand=%lu hasIdMSData=%@>"
+ "<%@: %p title=%@ subtitle=%@ primaryActionTitle=%@>"
+ "<%@: %p; altDSID=%@, urlBagKey=%@, requestBody=%@, additionalHeaders=%@, expectedResponseFormat=%lu, requestBodyFormat=%lu, telemetryFlowID=%@, gsTokenID=%@>"
+ "<%@: reason=%ld, processName=%@, signOutBeginTime=%@, signOutFinishTime=%@, signOutError=%@, telemetryFlowID=%@>"
+ "<%@:%p> Name: %@, SN: %@, TrustedDeviceId: %@, Build: %@, OS: %@, Version: %@, Model: %@, Timestamp: %@, Trusted: %d, Safety State' %@, Circle Status: %d, Color Code: %@, Additional Info %@, services: %@, lastCacheUpdatedDate: %@, deletedDate: %@, removalReason: %ld, isThisDevice: %d "
+ "A sender number was not provided."
+ "AAAFoundation backoff controller unavailable or selector-mismatched; falling back to legacy controller."
+ "AAFServerBackoffController"
+ "AKApprovalFlowContext failed to archive the server request configuration, %@"
+ "AKApprovalFlowContext initialization failed, nil cardCopy"
+ "AKApprovalFlowContext initialization failed, nil flowIdentifiers"
+ "AKApprovalFlowContext initialization failed, nil ruiURLString"
+ "AKApprovalFlowContext initialization failed, nil serverRequestConfiguration data"
+ "AKApprovalFlowContext initialization failed, unreadable serverRequestConfiguration, %@"
+ "AKApprovalFlowIdentifiers initialization failed, nil flowKey"
+ "AKServerBackoffController - No cached directive for urlBagKey %{public}@; reporting context-only client backoff"
+ "ASAuthorizationPublicKeyCredentialPRFAssertionInputValues"
+ "ASAuthorizationPublicKeyCredentialPRFRegistrationInput"
+ "All"
+ "An SMS code was not provided."
+ "AppleAccountAvatarView"
+ "AuthPostProcessing"
+ "Authentication service returned an XPC error presenting SMS approval: %@"
+ "Authentication service returned an XPC error validating SMS sender: %@"
+ "Authentication service returned an XPC error validating expected SMS code: %@"
+ "BEGIN [%lld]: PresentSMSApproval  enableTelemetry=YES "
+ "BEGIN [%lld]: ScopedTokenCLI-Refresh  enableTelemetry=YES "
+ "BEGIN [%lld]: TransparencyMetadata_Client  enableTelemetry=YES "
+ "BEGIN [%lld]: ValidatePrimaryUserIsExpectingCode  enableTelemetry=YES "
+ "BEGIN [%lld]: ValidateSMSSender  enableTelemetry=YES "
+ "Clear server backoff cache returned an error: %@"
+ "Clear server backoff cache was successful."
+ "CoreCDP stateController does not support beginCreateDBRRecordForPasskeyWithCredentialID:prfOutput:force:completion:"
+ "Creating passkey recovery record, force=%d"
+ "Dispatching SMS approval presentation to daemon"
+ "Dispatching SMS code validation to daemon"
+ "Dispatching SMS sender validation to daemon"
+ "Dispatching refresh all scoped tokens to AKD."
+ "END [%lld] %fs:PresentSMSApproval "
+ "END [%lld] %fs:ScopedTokenCLI-Refresh "
+ "END [%lld] %fs:TransparencyMetadata_Client "
+ "END [%lld] %fs:ValidatePrimaryUserIsExpectingCode "
+ "END [%lld] %fs:ValidateSMSSender "
+ "EphemeralAuthSkipMatchAccountByUsername"
+ "Exception caught fetching property %@: %@"
+ "Exception caught setting property %@: %@"
+ "FIRST_PARTY_APP_CONSENT_REQUIRED"
+ "Failed to decode AKURLCachePolicyContext: %@"
+ "Failed to encode AKURLCachePolicyContext: %@"
+ "Fetching transparency metadata for altDSID: %{mask.hash}@"
+ "Flow exceeded %lu total steps; aborting to avoid an infinite loop"
+ "Inject server backoff returned an error: %@"
+ "Inject server backoff was successful."
+ "Invalid domain string for regulatory regions: %@"
+ "Local authentication failed: push-style response (xa=push) has no pinView element with a usable url"
+ "No CDP context for the requested altDSID - refusing to create a passkey recovery record"
+ "No area IDs found for domain %@ (%llu), falling back to age assurance region"
+ "No area IDs or age assurance region found for domain %@ (%llu)"
+ "No matching flow step found for status %ld"
+ "No stored GS token for identifier %@"
+ "OS_ELIGIBILITY_CONTEXT_AGE_ASSURANCE_REGION"
+ "Passcode verification failed: %@"
+ "Passkey recovery record created."
+ "Passkey recovery record creation failed with error %{private}@"
+ "PasskeyDBR"
+ "PiggybackEscapeHatchContinuationData"
+ "PiggybackNonConnectableAdvertising"
+ "PresentSMSApproval"
+ "Push-style local authentication (xa=push): reading challenge from pinView. headerFields: %@, data: %@"
+ "Read server backoff cache returned an error: %@"
+ "Read server backoff cache was successful."
+ "Received server time [%@], from - %@"
+ "Refresh all scoped tokens reply received: %@"
+ "SMS"
+ "SMSCode"
+ "ScopedTokenCLI-Refresh"
+ "Security code verification failed: %@"
+ "Server returned status %ld, content type %@"
+ "Server returned the identical response %lu times in a row; aborting to avoid an infinite loop"
+ "SignInDisclosureView"
+ "Signing request with GS token for identifier %@"
+ "Successfully obtained passkey credential."
+ "TEEN_ATTACHED_TO_FAMILY_OFFER_TO_JOIN"
+ "Teen attached to family offer to join - setting AKOSEOptionTeenAttachedToFamilyOfferToJoin flag"
+ "TransparencyMetadata_Client"
+ "Updating delegate heartbeat token failed: key not found in results"
+ "Updating delegate heartbeat token succeeded."
+ "User is teen, using teen attached to family offer to join domain"
+ "ValidatePrimaryUserIsExpectingCode"
+ "ValidateSMSSender"
+ "X-Apple-Collect-Risking-Signals"
+ "X-Apple-I-MU-Guest-Mode"
+ "X-Apple-I-Push-Txn-Id"
+ "X-Apple-I-SMS-Code"
+ "X-Apple-Risking-Signals"
+ "[%@] No usable email prefix from caller childAppleID or cachedServerInfo"
+ "[%@] Response body (%lu bytes, keys): %@"
+ "[%@] Response body: %lu bytes (non-dict JSON, not printed)"
+ "[%@] Response headers (HTTP %ld): %@"
+ "[%@] Skipping account-name/primary-email overrides: no usable childAppleID or auto-generated email"
+ "[Redirect] HTTP %ld from %@ has no '%@' continuation headers — following redirect as-is"
+ "_AKApprovalFlowTimeoutSecondsOverride"
+ "_AKCallerContactRecencyWindowSecondsOverride"
+ "_approvalCode"
+ "_bypassesURLCache"
+ "_cardCopy"
+ "_clientDataJSON"
+ "_continuationHeaders"
+ "_extensionData"
+ "_flowIdentifiers"
+ "_flowKey"
+ "_gsTokenIdentifier"
+ "_passkeyDBRCredentialIDsNeedingRecord"
+ "_passkeyDBRCredentialIDsWithRecord"
+ "_passkeyPRFSeed"
+ "_prfOutput"
+ "_prfSeed"
+ "_primaryActionTitle"
+ "_pushCommand"
+ "_pushInfo"
+ "_pushTransactionID"
+ "_requestID"
+ "_ruiURLString"
+ "_shouldReturnContinuationHeaders"
+ "_skipProcessBAAExclusionCheck"
+ "_skipProcessExclusionCheck"
+ "_subtitle"
+ "_tcEligibility"
+ "_userHandle"
+ "abpSmsEnabled"
+ "activeCallType"
+ "additionalHeaders"
+ "ak:collectRiskingSignals"
+ "appleAccountSecurity"
+ "appleSmsSenderList"
+ "approval"
+ "approvalCodeType"
+ "approvalFlowContext"
+ "callerContactRecency"
+ "com.apple.authkit.TDIDTrustLoss"
+ "com.apple.authkit.TDLChangePushReceived"
+ "com.apple.authkit.TDLTDIDAvailability"
+ "com.apple.authkit.callsignalsRequested"
+ "com.apple.authkit.client.private"
+ "com.apple.authkit.grayTextDisclosures"
+ "com.apple.authkit.localAuthentication"
+ "com.apple.authkit.pushReceived"
+ "com.apple.authkit.signIn.2FAApprovalFlowEnd"
+ "com.apple.authkit.signIn.2FAApprovalFlowStart"
+ "com.apple.authkit.signIn.appleSMSSenderDetected"
+ "com.apple.authkit.signIn.check2FACodeLegitimacy"
+ "com.apple.authkit.signoutEnd"
+ "com.apple.authkit.signoutStart"
+ "com.apple.authkit.trust-loss"
+ "com.apple.authkit.urlcachepolicycontext"
+ "contextType"
+ "credentialId"
+ "fetchPrfSalt"
+ "gsTokenID"
+ "hsa2SmsAuthApprovalFlowUrl"
+ "needsDBRRecord"
+ "passkeyDBRInfo"
+ "passkeys"
+ "pdpRecreateWithFallback"
+ "prfSeed"
+ "riskingSignals"
+ "savePrfSalt"
+ "set-cookie"
+ "signals"
+ "startPasskeyAuthentication"
+ "stid"
+ "tcEligibility"
+ "validActiveSmsCodeUrl"
+ "x-apple-i-cont"
+ "❌ Password change failed: the server returned status %ld."
- "<%@: %p codeType=%@ baseURLString=%@ hasInitialXML=%@ hasServerRequestConfiguration=%@>"
- "<%@: %p; altDSID=%@, urlBagKey=%@, requestBody=%@, expectedResponseFormat=%lu, requestBodyFormat=%lu, telemetryFlowID=%@>"
- "<%@: reason=%ld, processName=%@, signOutBeginTime=%@, signOutFinishTime=%@, signOutError=%@>"
- "<%@:%p> Name: %@, SN: %@, SDID: %@, TrustedDeviceId: %@, Build: %@, OS: %@, Version: %@, Model: %@, Timestamp: %@, Trusted: %d, Safety State' %@, Circle Status: %d, Color Code: %@, Additional Info %@, services: %@, lastCacheUpdatedDate: %@, deletedDate: %@, removalReason: %ld, stableId: %@, isThisDevice: %d "
- "AKApprovalFlowContext initialization failed, invalid base URL string"
- "AKApprovalFlowContext initialization failed, nil initial XML"
- "BackgroundiCloudSignIn"
- "Calling out to remote auth service to present test approval flow"
- "DeviceCoverGlassColor"
- "Ignoring duplicate primary bundle ID completion (XPC interrupt race)."
- "Local authentication failed: missing clientInfo element"
- "Local authentication: using push-style URL %@"
- "No area IDs found for domain %@ (%llu)"
- "No matching flow step found"
- "Not an Internal Build. Aborting test approval flow."
- "Redirect session is missing continuation header's."
- "Result of present test approval flow: error=%{public}@"
- "Successfully obtained passkey credential: %@"
- "TrustedDeviceId"
- "[%@] Auto-generated email has empty prefix"
- "[%@] Auto-generated email has no @ separator"
- "[%@] No auto-generated email in cachedServerInfo"
- "_baseURLString"
- "_coverGlassColor"
- "_coverGlassColorCode"
- "_initialXML"
- "_secureDeviceId"
- "_stableId"
- "background-iCloud-SignIn-enable"
- "clcg"
- "com.apple.AuthKit.AKApprovalFlow"
- "com.apple.AuthKit.ApprovalFlowAlert"
- "com.apple.authkit.TDIDAvailability"
- "isEligibleForBackgroundSignIn"
- "previousAccountInfoRefreshDate"
- "sdid"
```
