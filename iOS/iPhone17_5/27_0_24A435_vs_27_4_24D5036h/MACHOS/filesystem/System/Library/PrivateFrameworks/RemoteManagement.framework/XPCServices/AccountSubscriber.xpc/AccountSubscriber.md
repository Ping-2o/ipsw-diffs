## AccountSubscriber

> `/System/Library/PrivateFrameworks/RemoteManagement.framework/XPCServices/AccountSubscriber.xpc/AccountSubscriber`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-624.2.3.0.0
-  __TEXT.__text: 0x13a80
-  __TEXT.__auth_stubs: 0x390
-  __TEXT.__objc_stubs: 0x2100
-  __TEXT.__objc_methlist: 0x86c
-  __TEXT.__const: 0x88
-  __TEXT.__gcc_except_tab: 0x220
-  __TEXT.__cstring: 0x10e9
+624.60.12.0.0
+  __TEXT.__text: 0x176f8
+  __TEXT.__auth_stubs: 0x3a0
+  __TEXT.__objc_stubs: 0x2520
+  __TEXT.__objc_methlist: 0x95c
+  __TEXT.__const: 0x80
+  __TEXT.__gcc_except_tab: 0x2bc
+  __TEXT.__cstring: 0x1221
   __TEXT.__objc_classname: 0x419
-  __TEXT.__objc_methname: 0x1e36
-  __TEXT.__objc_methtype: 0x2f1
-  __TEXT.__oslogstring: 0xfd0
-  __TEXT.__unwind_info: 0x3f8
-  __DATA_CONST.__const: 0x8d8
-  __DATA_CONST.__cfstring: 0xd20
+  __TEXT.__objc_methname: 0x2183
+  __TEXT.__objc_methtype: 0x319
+  __TEXT.__oslogstring: 0x1108
+  __TEXT.__unwind_info: 0x430
+  __DATA_CONST.__const: 0x948
+  __DATA_CONST.__cfstring: 0xe00
   __DATA_CONST.__objc_classlist: 0xa0
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_superrefs: 0x58
-  __DATA_CONST.__auth_got: 0x1d8
-  __DATA_CONST.__got: 0x3f8
+  __DATA_CONST.__auth_got: 0x1e0
+  __DATA_CONST.__got: 0x488
   __DATA.__objc_const: 0xfd0
-  __DATA.__objc_selrefs: 0x978
+  __DATA.__objc_selrefs: 0xa70
   __DATA.__objc_ivar: 0x10
   __DATA.__objc_data: 0x640
   __DATA.__data: 0x120

   - /System/Library/PrivateFrameworks/DMCUtilities.framework/DMCUtilities
   - /System/Library/PrivateFrameworks/DataAccess.framework/DataAccess
   - /System/Library/PrivateFrameworks/DataAccess.framework/Frameworks/DALDAP.framework/DALDAP
+  - /System/Library/PrivateFrameworks/ExchangeSync.framework/Frameworks/DAEAS.framework/DAEAS
   - /System/Library/PrivateFrameworks/ExchangeSyncExpress.framework/ExchangeSyncExpress
   - /System/Library/PrivateFrameworks/MDMClientLibrary.framework/MDMClientLibrary
   - /System/Library/PrivateFrameworks/ManagedConfiguration.framework/ManagedConfiguration

   - /System/Library/PrivateFrameworks/RemoteManagementStore.framework/RemoteManagementStore
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: FEEB1A9B-6C9D-3C1E-B49B-CB82A55971A2
-  Functions: 299
-  Symbols:   300
-  CStrings:  555
+  UUID: 37D705BF-73C1-32C5-A7F3-B6138C3B7E85
+  Functions: 333
+  Symbols:   328
+  CStrings:  599
 
Symbols:
+ _ACAccountPropertyDAAccountHost
+ _ACAccountPropertySendingAccountIdentifier
+ _ACAccountTypeIdentifierSMTP
+ _AccountPropertyCommunicationServiceRules
+ _AccountPropertyMailAllowAppSheet
+ _AccountPropertyMailAllowMailRecentsSyncing
+ _AccountPropertyMailAllowMove
+ _AccountPropertyMailEnableMailDrop
+ _AccountPropertyRemoteManagementExchangeProtocolType
+ _AccountPropertyRemoteManagementProfileTransferDate
+ _AccountPropertyRemoteManagementTransferredFromProfileIdentifier
+ _MCRemoteManagementTransferProfileAccount
+ _MailAccountHostname
+ _MailAccountPortNumber
+ _OBJC_CLASS_$_MFAccount
+ _OBJC_CLASS_$_NSDate
+ _OBJC_CLASS_$_RMFeatureFlags
+ _RMModelAccountMailDeclaration_IncomingServer_AuthenticationMethod_CRAMMD5
+ _RMModelAccountMailDeclaration_IncomingServer_AuthenticationMethod_HTTPMD5
+ _RMModelAccountMailDeclaration_IncomingServer_AuthenticationMethod_NTLM
+ _RMModelStatusAccountListExchange_ProtocolType_EAS
+ _RemoteManagementManagingOwnerIdentifier
+ ___NSArray0__struct
+ _kASEncryptionIdentityPersistentReference
+ _kASSigningIdentityPersistentReference
+ _kDAAccountEmailAddress
+ _kDAAccountPort
+ _kMCCommunicationServiceRulesAccountProperty
CStrings:
+ "%{public}@ does not implement profile account transfer for %{public}@"
+ "@48@0:8@16@24@32@40"
+ "@56@0:8@16@24@32@40@48"
+ "Account cannot be saved: %{public}@ %{public}@"
+ "AudioCall"
+ "B40@0:8@16@24^@32"
+ "Best-effort username resolve failed for asset %{public}@: %{public}@"
+ "Configuration change to calendar URL or username requires account to be recreated"
+ "Credentials asset specified but resolved no username; skipping transfer candidate lookup"
+ "DefaultServiceHandlers"
+ "Failed to record failure for %{public}@: %{public}@"
+ "Found profile-managed account %{public}@ for transfer"
+ "Multiple profile-managed accounts match; refusing ambiguous transfer"
+ "No existing DDM-managed account for key %{public}@, checking for profile transfer candidate"
+ "No incoming server type in declaration %{public}@; skipping transfer candidate lookup"
+ "No supported protocol in EnabledProtocolTypes: %{public}@"
+ "Only EAS is supported on this device"
+ "Refusing to transfer profile-managed account %{public}@ for configuration %{public}@: %{public}@"
+ "RemoteManagementExchangeProtocolType"
+ "RemoteManagementProfileTransferDate"
+ "RemoteManagementTransferredFromProfileIdentifier"
+ "Skipping configuration %{public}@ after failed profile transfer: %{public}@"
+ "Transformer does not implement profile account transfer"
+ "_profileAccountToTransferForConfiguration:error:"
+ "_remotemanagement_communicationServiceRules"
+ "_remotemanagement_mailAllowAppSheet"
+ "_remotemanagement_mailAllowMailRecentsSyncing"
+ "_remotemanagement_mailAllowMove"
+ "_remotemanagement_mailEnableMailDrop"
+ "_transferProfileManagedAccountWithIdentifier:error:"
+ "accountWithPersistentAccount:"
+ "accountsMatchingEmail:inAccounts:"
+ "accountsMatchingHostname:port:username:inAccounts:"
+ "accountsMatchingOutgoingHostname:port:username:inAccounts:store:"
+ "canSaveAccount:withCompletionHandler:"
+ "componentsWithString:"
+ "componentsWithURL:resolvingAgainstBaseURL:"
+ "copy"
+ "date"
+ "deliveryAccount"
+ "denialErrorForSavingAccount:accountStore:"
+ "emailsForAccount:"
+ "isAccountTakeoverEnabled"
+ "isEqualToNumber:"
+ "isValue:equalToValue:"
+ "lowercaseString"
+ "path"
+ "payloadAudioCall"
+ "payloadDefaultServiceHandlers"
+ "profileAccountToTransferForConfiguration:error:"
+ "profileAccountsToTransferForConfiguration:store:error:"
+ "profileManagedAccountsOfType:store:"
+ "profileSecondaryAccountsToTransferForAccount:store:"
+ "query"
+ "reloadDeliveryAccounts"
+ "removeAccountPropertyForKey:"
+ "removeSearchSettings:"
+ "searchSettings"
+ "setStatusProtocolType:"
+ "shouldPreventProfileTransferForAccount:configuration:error:"
+ "transferProfileAccount:configuration:error:"
+ "user"
+ "usernameForCredentialsAsset:configuration:"
- "@48@0:8@16@24@32^@40"
- "EmailAuthCRAMMD5"
- "EmailAuthHTTPMD5"
- "EmailAuthNTLM"
- "Found profile-managed account %{public}@ matching email for transfer"
- "Multiple profile-managed accounts (%lu) of type %@ match the requested email; refusing ambiguous transfer"
- "No email address provided for profile-managed account lookup"
- "No profile transfer candidate found among %lu accounts of type %{public}@"
- "No profile-managed account matches email %{public}@ for declaration %{public}@"
- "Only EAS is supported on iOS"
- "Profile account transfer to DDM"
- "Resolver returned nil userIdentity with no error for asset %{public}@ (declaration %{public}@)"
- "Searching %lu accounts of type %{public}@ for profile transfer candidate"
- "_transferProfileAccountForConfiguration:error:"
- "createNotImplementedErrorForFeature:"
- "findProfileAccountToTransferForEmail:accountTypeIdentifier:store:error:"
- "transferProfileAccount: not implemented on this platform for account %{public}@"
- "transferProfileAccount:error:"
- "transferProfileAccountForConfiguration:error:"
```
