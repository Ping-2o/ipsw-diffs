## CoreCDPInternal

> `/System/Library/PrivateFrameworks/CoreCDPInternal.framework/CoreCDPInternal`

```diff

-447.0.0.0.0
-  __TEXT.__text: 0x8dda4
-  __TEXT.__objc_methlist: 0x568c
+448.375.1.0.0
+  __TEXT.__text: 0x93864
+  __TEXT.__objc_methlist: 0x58e4
   __TEXT.__const: 0x888
-  __TEXT.__oslogstring: 0x14a9e
-  __TEXT.__cstring: 0xe0c5
-  __TEXT.__gcc_except_tab: 0xb68
+  __TEXT.__oslogstring: 0x1592e
+  __TEXT.__cstring: 0xf025
+  __TEXT.__gcc_except_tab: 0xb94
   __TEXT.__dlopen_cstrs: 0xb0
   __TEXT.__swift5_typeref: 0x3b7
   __TEXT.__swift5_fieldmd: 0x80

   __TEXT.__swift_as_entry: 0x60
   __TEXT.__swift_as_ret: 0x58
   __TEXT.__swift_as_cont: 0x68
-  __TEXT.__unwind_info: 0x1e10
-  __TEXT.__eh_frame: 0x8f0
+  __TEXT.__unwind_info: 0x1f40
+  __TEXT.__eh_frame: 0x918
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x25c8
-  __DATA_CONST.__objc_classlist: 0x298
+  __DATA_CONST.__const: 0x27e8
+  __DATA_CONST.__objc_classlist: 0x2a0
   __DATA_CONST.__objc_catlist: 0x40
   __DATA_CONST.__objc_protolist: 0x188
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3908
+  __DATA_CONST.__objc_selrefs: 0x3ae8
   __DATA_CONST.__objc_protorefs: 0x50
-  __DATA_CONST.__objc_superrefs: 0x160
-  __DATA_CONST.__objc_arraydata: 0x220
-  __DATA_CONST.__got: 0x10f0
-  __AUTH_CONST.__const: 0xad0
-  __AUTH_CONST.__cfstring: 0x9520
-  __AUTH_CONST.__objc_const: 0x100b0
+  __DATA_CONST.__objc_superrefs: 0x168
+  __DATA_CONST.__objc_arraydata: 0x150
+  __DATA_CONST.__got: 0x11b0
+  __AUTH_CONST.__const: 0xb50
+  __AUTH_CONST.__cfstring: 0x9e60
+  __AUTH_CONST.__objc_const: 0x102b8
   __AUTH_CONST.__objc_intobj: 0x180
-  __AUTH_CONST.__objc_arrayobj: 0xc0
-  __AUTH_CONST.__auth_got: 0x960
-  __AUTH.__objc_data: 0x120
-  __DATA.__objc_ivar: 0x3b0
+  __AUTH_CONST.__objc_arrayobj: 0xa8
+  __AUTH_CONST.__objc_dictobj: 0x28
+  __AUTH_CONST.__auth_got: 0x968
+  __AUTH.__objc_data: 0x170
+  __DATA.__objc_ivar: 0x3d8
   __DATA.__data: 0x1220
   __DATA.__bss: 0x490
   __DATA_DIRTY.__objc_data: 0x19b0

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
+  - /usr/lib/swift/libswiftAVFoundation.dylib
   - /usr/lib/swift/libswiftAccelerate.dylib
   - /usr/lib/swift/libswiftCompression.dylib
   - /usr/lib/swift/libswiftCore.dylib

   - /usr/lib/swift/libswiftCoreFoundation.dylib
   - /usr/lib/swift/libswiftCoreImage.dylib
   - /usr/lib/swift/libswiftCoreLocation.dylib
+  - /usr/lib/swift/libswiftCoreMIDI.dylib
   - /usr/lib/swift/libswiftDispatch.dylib
+  - /usr/lib/swift/libswiftIntents.dylib
   - /usr/lib/swift/libswiftMetal.dylib
   - /usr/lib/swift/libswiftOSLog.dylib
   - /usr/lib/swift/libswiftObjectiveC.dylib

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 12F601CF-4EED-3F03-B44F-A54F7285E52F
-  Functions: 3159
-  Symbols:   4153
-  CStrings:  2809
+  UUID: 48D6032A-2504-3460-AFB4-19818780C3DF
+  Functions: 3266
+  Symbols:   4284
+  CStrings:  2935
 
Symbols:
+ +[CDPDPCSController _flagsForValidateTelemetry:]
+ +[CDPDPCSController isRecordPasswordGenerationMismatchError:]
+ +[CDPDPCSController passwordVersionMismatchForValidateTelemetry:]
+ +[CDPDPCSController passwordVersionsWereComparedForValidateTelemetry:]
+ +[CDPDPCSController primaryAttemptsRemainingForValidateTelemetry:]
+ +[CDPDPCSController recordGenerationIsAheadOfAccountForValidateTelemetry:]
+ +[CDPDPCSController wrappingKeyNeededRepairForValidateTelemetry:]
+ +[CDPDPCSController wrappingKeyWasRebuiltForValidateTelemetry:]
+ +[CDPDXPCListener _isAppleBinaryOrInternalBuildWithCodeSignFlags:isInternalBuild:]
+ -[CDPContext(Daemon) hasConfirmedPDPIneligibility]
+ -[CDPDAsyncSecureBackupEnableTracker .cxx_destruct]
+ -[CDPDAsyncSecureBackupEnableTracker _recordOutcomeWithReason:]
+ -[CDPDAsyncSecureBackupEnableTracker _timeOutCurrentWaiter]
+ -[CDPDAsyncSecureBackupEnableTracker awaitSettleWithTimeout:completionHandler:]
+ -[CDPDAsyncSecureBackupEnableTracker enableStarted]
+ -[CDPDAsyncSecureBackupEnableTracker recordDidEnable:error:]
+ -[CDPDAsyncSecureBackupEnableTracker recordEnableStarted]
+ -[CDPDAuthProxyImpl recreatePDPRecordWithFallbackForAltDSID:telemetryFlowID:completion:]
+ -[CDPDClientHandler createDBRRecordForPasskeyWithContext:request:completion:]
+ -[CDPDPCSController _registerPasskeyWithCredentialID:prfOutput:force:allowRenewal:completion:]
+ -[CDPDPCSController _renewCredentialsAndRetryPasskeyWithCredentialID:prfOutput:force:originalError:completion:]
+ -[CDPDPCSController _sendGeneratePDPBlob:completion:]
+ -[CDPDPCSController _sendSetupPDPIdentities:completion:]
+ -[CDPDPCSController createDBRRecordForPasskeyWithCredentialID:prfOutput:force:completion:]
+ -[CDPDPDPRecoveryController recreatePDPRecordWithFallbackWithCompletion:]
+ -[CDPDPDPRecoveryController retirePDPFollowUpIfAccountConfirmedIneligible]
+ -[CDPDStateMachine _afterAsyncSecureBackupEnableSettles:]
+ -[CDPDStateMachine _attemptLegacyIntermissionFallbackWithCompletion:]
+ -[CDPDStateMachine _attemptNativeIntermissionSalvageAfterSetupError:completion:]
+ -[CDPDStateMachine _attemptPreOctagonPDPSetupWithCompletion:continuation:]
+ -[CDPDStateMachine _confirmPDPRepair:fallbackError:completion:]
+ -[CDPDStateMachine _finishSignInWithSecretTeardownShouldComplete:cloudDataProtectionEnabled:error:completion:]
+ -[CDPDStateMachine _makeDeferredSOSStateMachineWithContext:]
+ -[CDPDStateMachine _markRepairPairReported]
+ -[CDPDStateMachine _routePostOctagonPDPSetupFailure:completion:]
+ -[CDPDStateMachine _sendDBRDetectionEventsWithDetails:healthState:]
+ -[CDPDStateMachine _sendDBRRepairEntryEventWithDetails:validationError:includeRepairContext:]
+ -[CDPDStateMachine _sendPDPServerRecreationEvent:didSucceed:error:]
+ -[CDPDStateMachine _shouldAttemptPDPServerRecreationAfterSetupError:]
+ -[CDPDStateMachine initWithContext:uiProvider:asyncSecureBackupEnableTracker:]
+ -[CDPDXPCEventObserver initWithEventStreamRegistrar:]
+ -[CDPDXPCEventObserver init]
+ -[CDPDXPCListener _buildRawEntitlementsBitMaskForConnection:]
+ -[CDPDXPCListener _connection:hasRawEntitlement:]
+ -[CDPDXPCListener _isAppleBinaryOrInternalBuildConnection:]
+ -[CDPWalrusDaemonService _shouldDenyPCSKeysAccess]
+ GCC_except_table29
+ GCC_except_table32
+ GCC_except_table33
+ GCC_except_table50
+ GCC_except_table52
+ GCC_except_table54
+ _AKAppleIDAuthenticationServerErrorDomain
+ _CDPDAsyncSecureBackupEnableTrackerErrorDomain
+ _OBJC_CLASS_$_AKBasicServerRequest
+ _OBJC_CLASS_$_CDPDAsyncSecureBackupEnableTracker
+ _OBJC_CLASS_$_NSConstantDictionary
+ _OBJC_IVAR_$_CDPDAsyncSecureBackupEnableTracker._didRecordOutcome
+ _OBJC_IVAR_$_CDPDAsyncSecureBackupEnableTracker._enableStarted
+ _OBJC_IVAR_$_CDPDAsyncSecureBackupEnableTracker._lock
+ _OBJC_IVAR_$_CDPDAsyncSecureBackupEnableTracker._outcomeReason
+ _OBJC_IVAR_$_CDPDAsyncSecureBackupEnableTracker._waiter
+ _OBJC_IVAR_$_CDPDStateMachine._asyncSecureBackupEnableTracker
+ _OBJC_IVAR_$_CDPDStateMachine._pdpDetectionEventsAlreadySent
+ _OBJC_IVAR_$_CDPDStateMachine._pdpRepairPairAlreadySent
+ _OBJC_IVAR_$_CDPDStateMachine._pdpServerRecreationAlreadyAttempted
+ _OBJC_IVAR_$_CDPDXPCEventObserver._registrar
+ _OBJC_METACLASS_$_CDPDAsyncSecureBackupEnableTracker
+ _OUTLINED_FUNCTION_12
+ _SecTaskGetCodeSignStatus
+ __OBJC_$_CLASS_METHODS_CDPDPCSController
+ __OBJC_$_INSTANCE_METHODS_CDPDAsyncSecureBackupEnableTracker
+ __OBJC_$_INSTANCE_VARIABLES_CDPDAsyncSecureBackupEnableTracker
+ __OBJC_$_PROP_LIST_CDPDAsyncSecureBackupEnableTracker
+ __OBJC_CLASS_RO_$_CDPDAsyncSecureBackupEnableTracker
+ __OBJC_METACLASS_RO_$_CDPDAsyncSecureBackupEnableTracker
+ ___110-[CDPDStateMachine _finishSignInWithSecretTeardownShouldComplete:cloudDataProtectionEnabled:error:completion:]_block_invoke
+ ___111-[CDPDPCSController _renewCredentialsAndRetryPasskeyWithCredentialID:prfOutput:force:originalError:completion:]_block_invoke
+ ___28-[CDPDXPCEventObserver init]_block_invoke
+ ___53-[CDPDPCSController _sendGeneratePDPBlob:completion:]_block_invoke
+ ___53-[CDPDPCSController _sendGeneratePDPBlob:completion:]_block_invoke_2
+ ___54-[CDPDStateMachine _attemptPDPFallbackWithCompletion:]_block_invoke_2
+ ___54-[CDPDStateMachine _attemptPDPFallbackWithCompletion:]_block_invoke_3
+ ___56-[CDPDPCSController _sendSetupPDPIdentities:completion:]_block_invoke
+ ___56-[CDPDPCSController _sendSetupPDPIdentities:completion:]_block_invoke_2
+ ___56-[CDPDPCSController _sendSetupPDPIdentities:completion:]_block_invoke_3
+ ___56-[CDPDPCSController _sendSetupPDPIdentities:completion:]_block_invoke_4
+ ___56-[CDPDStateMachine _attemptPDPFallbackForProximityFlow:]_block_invoke_2
+ ___57-[CDPDStateMachine _afterAsyncSecureBackupEnableSettles:]_block_invoke
+ ___61+[CDPDPCSController isRecordPasswordGenerationMismatchError:]_block_invoke
+ ___63-[CDPDStateMachine _confirmPDPRepair:fallbackError:completion:]_block_invoke
+ ___64-[CDPDStateMachine _routePostOctagonPDPSetupFailure:completion:]_block_invoke
+ ___69-[CDPDStateMachine _attemptLegacyIntermissionFallbackWithCompletion:]_block_invoke
+ ___73-[CDPDPDPRecoveryController recreatePDPRecordWithFallbackWithCompletion:]_block_invoke
+ ___74-[CDPDStateMachine _attemptPreOctagonPDPSetupWithCompletion:continuation:]_block_invoke
+ ___77-[CDPDClientHandler createDBRRecordForPasskeyWithContext:request:completion:]_block_invoke
+ ___79-[CDPDAsyncSecureBackupEnableTracker awaitSettleWithTimeout:completionHandler:]_block_invoke
+ ___80-[CDPDStateMachine _attemptNativeIntermissionSalvageAfterSetupError:completion:]_block_invoke
+ ___88-[CDPDAuthProxyImpl recreatePDPRecordWithFallbackForAltDSID:telemetryFlowID:completion:]_block_invoke
+ ___94-[CDPDPCSController _registerPasskeyWithCredentialID:prfOutput:force:allowRenewal:completion:]_block_invoke
+ ___block_descriptor_32_e76_v32?0r*8"NSObject<OS_dispatch_queue>"16?<v?"NSObject<OS_xpc_object>">24l
+ ___block_descriptor_40_e8_32bs_e43_v24?0"AKBasicServerResponse"8"NSError"16ls32l8
+ ___block_descriptor_48_e8_32bs40r_e20_v24?0q8"NSError"16lr40l8s32l8
+ ___block_descriptor_48_e8_32bs40r_e28_v24?0"NSData"8"NSError"16lr40l8s32l8
+ ___block_descriptor_48_e8_32bs40r_e28_v24?0"NSData"8"NSError"16ls32l8r40l8
+ ___block_descriptor_48_e8_32bs40r_e30_v24?0"NSNumber"8"NSError"16lr40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e37_v32?0Q8"NSDictionary"16"NSError"24ls32l8s40l8
+ ___block_descriptor_56_e8_32s40bs48bs_e37_v32?0Q8"NSDictionary"16"NSError"24ls40l8s32l8s48l8
+ ___block_descriptor_56_e8_32s40r48w_e35_v16?0?<v?"NSNumber""NSError">8lw48l8s32l8r40l8
+ ___block_descriptor_56_e8_32s40s48bs_e37_v32?0Q8"NSDictionary"16"NSError"24ls32l8s48l8s40l8
+ ___block_descriptor_56_e8_32s40s48r_e33_v16?0?<v?"NSData""NSError">8ls32l8s40l8r48l8
+ ___block_descriptor_57_e8_32s40s48bs_e20_v20?0"NSError"8B16ls48l8s32l8s40l8
+ ___block_descriptor_57_e8_32s40s48bs_e20_v20?0B8"NSError"12ls48l8s32l8s40l8
+ ___block_descriptor_64_e8_32s40s48bs56bs_e20_v20?0"NSError"8B16ls32l8s40l8s48l8s56l8
+ ___block_descriptor_65_e8_32s40s48s56bs_e17_v16?0"NSError"8ls56l8s32l8s40l8s48l8
+ ___block_descriptor_66_e8_32s40s48s56bs_e28_v24?0"NSData"8"NSError"16ls32l8s40l8s48l8s56l8
+ __swift_FORCE_LOAD_$_swiftAVFoundation
+ __swift_FORCE_LOAD_$_swiftAVFoundation_$_CoreCDPInternal
+ __swift_FORCE_LOAD_$_swiftCoreMIDI
+ __swift_FORCE_LOAD_$_swiftCoreMIDI_$_CoreCDPInternal
+ __swift_FORCE_LOAD_$_swiftIntents
+ __swift_FORCE_LOAD_$_swiftIntents_$_CoreCDPInternal
+ _kAAAnalyticsEventCustodianHealthCheckOwnerCleanupOrphanedCustodian
+ _kAAAnalyticsEventDeviceListCacheHit
+ _kAAAnalyticsEventDeviceListCacheMiss
+ _kAAAnalyticsEventDeviceListCacheValidation
+ _kCDPAnalyticsPDPRecordGenerationAheadEvent
+ _kCDPAnalyticsPDPRecordGenerationCheckSkippedEvent
+ _kCDPAnalyticsPDPServerRecreationFinishEvent
+ _kCDPAnalyticsPDPServerRecreationSetupAfterRecreateEvent
+ _kCDPAnalyticsPDPServerRecreationSkippedEvent
+ _kCDPAnalyticsPDPServerRecreationStartEvent
+ _kCDPAnalyticsPDPSetupHealedOnRevalidateEvent
+ _kCDPAnalyticsPDPWrappingKeyRepairEvent
+ _kCDPAnalyticsPasskeyRecordCreationEvent
+ _kCDPAnalyticsPasskeyRecordCreationStartEvent
+ _kDataAccessRecoveryContactSuggestionFamily
+ _kDataAccessRecoveryContactSuggestionMegadome
+ _kPCSDBRTelemetryFlags
+ _kPCSDBRTelemetryLocalPasswordVersion
+ _kPCSDBRTelemetryPrimaryAttemptsRemaining
+ _kPCSDBRTelemetryRecordPasswordVersion
+ _kPCSErrorDomain
- -[CDPDXPCListener _shouldAcceptNewConnectionWithEntitlements:]
- GCC_except_table30
- GCC_except_table31
- GCC_except_table38
- GCC_except_table40
- GCC_except_table47
- ___70-[CDPDClientHandler setUserVisibleKeychainSyncEnabled:withCompletion:]_block_invoke_2
- ___72-[CDPDClientHandler deleteRecoveryKeyWithContext:uiProvider:completion:]_block_invoke_2
- ___77-[CDPDClientHandler removeNonViewAwarePeersFromCircleWithContext:completion:]_block_invoke_2
- ___block_descriptor_40_e8_32bs_e28_v24?0"NSData"8"NSError"16ls32l8
- ___block_descriptor_48_e8_32s40bs_e37_v32?0Q8"NSDictionary"16"NSError"24ls40l8s32l8
- ___block_descriptor_56_e8_32s40s48bs_e20_v20?0"NSError"8B16ls32l8s40l8s48l8
CStrings:
+ "%@: Missing DSID. Passkey recovery record creation is not possible."
+ "%@: Missing credential ID or PRF value. Passkey recovery record creation is not possible."
+ "%@: Renewed credentials, retrying PDP blob generation"
+ "Accepting new connection %@ with raw entitlements mask %i"
+ "CDPDAsyncSecureBackupEnableTracker"
+ "CDPDStateMachine: Active PDP user PDP fallback failed — blocking sign-in directly (bypassing localCompletion head)"
+ "CDPDStateMachine: Attempting native intermission for active DBR user"
+ "CDPDStateMachine: Attempting post-Octagon PDP setup"
+ "CDPDStateMachine: DBR password-version mismatch, attempting server-side recreation"
+ "CDPDStateMachine: DBR record healthy after the failed setup, skipping escalation"
+ "CDPDStateMachine: DBR record not healthy after server-side recreation (state: %lu), running setup"
+ "CDPDStateMachine: DBR setup failed on auth, skipping server-side recreation"
+ "CDPDStateMachine: DBR setup still failed after server-side recreation: %@"
+ "CDPDStateMachine: DBR setup succeeded but the record still needs repair (state: %lu)"
+ "CDPDStateMachine: DBR setup succeeded but validate skipped the staleness check, the record is unconfirmed"
+ "CDPDStateMachine: DBRServerRecreationTestSkipSetup is set, skipping post-Octagon PDP setup"
+ "CDPDStateMachine: Intermission ineligible (non-active PDP user): %@"
+ "CDPDStateMachine: Native intermission succeeded, processing temporary stingray record"
+ "CDPDStateMachine: Post-Octagon PDP fallback should not be attempted on HomePod"
+ "CDPDStateMachine: Post-repair validate could not run (%@), keeping the setup result"
+ "CDPDStateMachine: Server-side recreation failed: %@"
+ "CDPDStateMachine: Server-side recreation healed the DBR record"
+ "CDPDStateMachine: Server-side recreation healed the DBR record after setup"
+ "CDPDStateMachine: Skipping post-Octagon PDP setup due to forced Manatee reset"
+ "CDPDStateMachine: TTSU recovery, bypassing password-based PDP setup; routing to native intermission"
+ "CDPDStateMachine: asynchronous secure-backup enable did not deliver, skipping post-Octagon PDP setup: %@"
+ "CDPDStateMachine: post-Octagon setupPDPState did %@ set up with error=%@"
+ "CDPDStateMachine: server-side recreation already attempted in this sign-in, skipping"
+ "CDPDStateMachine: waiting up to %@s for asynchronous secure-backup enable to settle before post-Octagon PDP setup"
+ "Creating passkey recovery record for PDP eligible user (state: %lu), force=%{BOOL}d..."
+ "DBRAsyncEnableSettleTimeout"
+ "Denying access to passkey recovery record creation, missing entitlements."
+ "Denying hasLocalSecret: missing cdp.utility entitlement."
+ "Denying isICDPEnabledForDSID: missing cdp.utility entitlement."
+ "Denying isUserVisibleKeychainSyncEnabled: missing cdp.statemachine entitlement."
+ "Denying new connection %@: caller is not an Apple-signed binary or an internal build."
+ "Denying removeNonViewAwarePeersFromCircle: missing cdp.statemachine entitlement."
+ "Denying setUserVisibleKeychainSyncEnabled: missing cdp.statemachine entitlement."
+ "Denying synchronizeUserVisibleKeychainSyncEligibility: missing cdp.statemachine entitlement."
+ "Denying verifyRecoveryKeyObservingSystemsHaveMatchingState: missing cdp.recoverykey entitlement."
+ "Denying walrus operation. Missing walrus entitlement."
+ "Denying walrus operation. Missing walrus.pcskeys entitlement."
+ "Finished passkey recovery record creation with salt length=%lu error=%@"
+ "PCS returned no salt for the passkey record"
+ "PDP: Account is ineligible for PDP, retiring the PDP repair CFU it can no longer satisfy"
+ "PDP: Cannot attribute the PDP repair CFU to this account, leaving it in place"
+ "PDP: server-side recreation did %@ succeed, error=%{public}@"
+ "PDP: server-side recreation needs an altDSID"
+ "Passkey record creation failed with authentication error: %@"
+ "Passkey record creation failed: %@"
+ "Passkey record creation refused with an authentication error, renewing: %@"
+ "Passkey recovery record creation requires PDP eligible state, current state: %lu"
+ "RUIHTTPRequestErrorDomain"
+ "Requesting server-side DBR recreation for %{mask.hash}@"
+ "Server-side DBR recreation returned HTTP status %ld"
+ "ak-button"
+ "altDsId"
+ "application/json"
+ "com.apple.appleaccount.custodian.healthcheck.owner.cleanupPhantomCustodian"
+ "com.apple.appleaccount.recoveryContact.custodian.nto.landing"
+ "com.apple.appleaccounttransparency.cachedEventsFetched"
+ "com.apple.appleaccounttransparency.metadataGenerated"
+ "com.apple.appleaccounttransparency.metadataGenerated.hook"
+ "com.apple.appleaccounttransparency.pushReceived"
+ "com.apple.appleaccounttransparency.syncTriggered"
+ "com.apple.authkit.TDIDTrustLoss"
+ "com.apple.authkit.TDLChangePushReceived"
+ "com.apple.authkit.TDLTDIDAvailability"
+ "com.apple.authkit.appleSMSSenderCacheRefreshed"
+ "com.apple.authkit.callsignalsRequested"
+ "com.apple.authkit.codeDisplayedWithinvisibleInk"
+ "com.apple.authkit.grayTextDisclosures"
+ "com.apple.authkit.invisibleInkRemovedFromCode"
+ "com.apple.authkit.localAuthentication"
+ "com.apple.authkit.pushReceived"
+ "com.apple.authkit.signIn.2FAApprovalFlowEnd"
+ "com.apple.authkit.signIn.2FAApprovalFlowStart"
+ "com.apple.authkit.signIn.appleSMSSenderDetected"
+ "com.apple.authkit.signIn.check2FACodeLegitimacy"
+ "com.apple.authkit.signoutEnd"
+ "com.apple.authkit.signoutStart"
+ "com.apple.corecdp.pdpRecordGenerationAhead"
+ "com.apple.corecdp.pdpRecordGenerationCheckSkipped"
+ "com.apple.corecdp.pdpWrappingKeyRepair"
+ "com.apple.distnoted.matching.trusted"
+ "com.apple.remoteUI.loadURLComplete"
+ "com.apple.remoteui.appleid_account_manage_approval_signin"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_closeButtonBarItem_1"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_confirm"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_confirm_post_HSA2Code_1"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_confirm_post_PiggybackingCode_1"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_confirm_post_SMSCode_1"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_confirm_post_SkybridgeCode_1"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_confirm_post_closeButtonBarItem_1"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_confirm_post_multiChoice_1"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_confirm_post_page"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_deny"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_deny_multiChoice_1"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_deny_multiChoice_2"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_deny_page"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_labelRow_1"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_labelRow_2"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_multiChoice_1"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_multiChoice_2"
+ "com.apple.remoteui.appleid_account_manage_approval_signin_page"
+ "com.apple.remoteui.appleid_account_manage_security_password"
+ "com.apple.remoteui.appleid_settings_account_manage_security"
+ "com.apple.remoteui.appleid_settings_account_manage_security_password"
+ "com.apple.remoteui.appleid_settings_account_manage_security_password_put"
+ "com.apple.remoteui.appleid_settings_account_manage_security_password_signout_put"
+ "com.apple.remoteui.auth"
+ "com.apple.remoteui.auth_header_1"
+ "com.apple.remoteui.auth_navigationBar_1"
+ "com.apple.remoteui.auth_page"
+ "com.apple.remoteui.auth_verify_biometrics"
+ "com.apple.remoteui.auth_verify_passcode"
+ "com.apple.remoteui.auth_verify_phone_1_put"
+ "com.apple.remoteui.auth_verify_phone_securitycode"
+ "com.apple.security.RKSponsorSelection"
+ "com.apple.security.TLKProofInvalid"
+ "com.apple.security.anyPotentialRKSponsorsWithFlagSet"
+ "com.apple.security.joinWithCircleReset"
+ "com.apple.security.prepareTDIDPresence"
+ "com.apple.security.recoverRKTLKShares.fetchRKTLKSharesForRecovery"
+ "com.apple.security.recoverRKTLKShares.recoveredRKTLKShares"
+ "com.apple.security.tdlTDIDDuplicates"
+ "com.apple.security.tdlTDIDReappearance"
+ "com.apple.security.tdlTDIDStability"
+ "com.apple.security.vouchWithRecoveryKeyOperation"
+ "kSecurityRTCErrorDomain"
+ "pdpRecreateWithFallback"
+ "v16@?0@?<v@?@\"NSData\"@\"NSError\">8"
+ "v24@?0@\"AKBasicServerResponse\"8@\"NSError\"16"
+ "v32@?0r*8@\"NSObject<OS_dispatch_queue>\"16@?<v@?@\"NSObject<OS_xpc_object>\">24"
- "Accepting new connection %@ with entitlements mask %i"
- "CDPDStateMachine: PDP fallback (native intermission) should not be attempted on HomePod"
- "Generate PDP Blob retry completed with blob length=%lu error=%@"
- "com.apple.authkit.StableIDAvailability"
- "com.apple.authkit.TDIDAvailability"
- "com.apple.authkit.TDIDAvailability.signin"
- "com.apple.authkit.TDIDAvailability.upgrade"
- "com.apple.distnoted.matching"
```
