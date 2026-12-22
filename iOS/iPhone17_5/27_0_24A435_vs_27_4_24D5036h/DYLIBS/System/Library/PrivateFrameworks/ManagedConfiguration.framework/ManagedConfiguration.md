## ManagedConfiguration

> `/System/Library/PrivateFrameworks/ManagedConfiguration.framework/ManagedConfiguration`

```diff

-2483.2.6.0.0
-  __TEXT.__text: 0xf7134
-  __TEXT.__objc_methlist: 0xb33c
-  __TEXT.__const: 0x152c
-  __TEXT.__cstring: 0x186ab
-  __TEXT.__oslogstring: 0x9798
-  __TEXT.__gcc_except_tab: 0x1040
+2483.60.9.0.0
+  __TEXT.__text: 0xf8200
+  __TEXT.__objc_methlist: 0xb404
+  __TEXT.__const: 0x1594
+  __TEXT.__cstring: 0x1889b
+  __TEXT.__oslogstring: 0x992f
+  __TEXT.__gcc_except_tab: 0x1094
   __TEXT.__dlopen_cstrs: 0xac
   __TEXT.__ustring: 0x50
-  __TEXT.__unwind_info: 0x3288
+  __TEXT.__unwind_info: 0x3298
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x4e40
+  __DATA_CONST.__const: 0x4e18
   __DATA_CONST.__objc_classlist: 0x3d8
   __DATA_CONST.__objc_catlist: 0x48
-  __DATA_CONST.__objc_protolist: 0x40
+  __DATA_CONST.__objc_protolist: 0x48
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5e18
+  __DATA_CONST.__objc_selrefs: 0x5e80
   __DATA_CONST.__objc_protorefs: 0x20
   __DATA_CONST.__objc_superrefs: 0x2d0
   __DATA_CONST.__objc_arraydata: 0xe8
-  __DATA_CONST.__got: 0xac0
-  __AUTH_CONST.__const: 0x2130
-  __AUTH_CONST.__cfstring: 0x19640
-  __AUTH_CONST.__objc_const: 0xd808
+  __DATA_CONST.__got: 0xac8
+  __AUTH_CONST.__const: 0x2190
+  __AUTH_CONST.__cfstring: 0x19840
+  __AUTH_CONST.__objc_const: 0xdec0
   __AUTH_CONST.__objc_intobj: 0x4f8
   __AUTH_CONST.__objc_arrayobj: 0xc0
   __AUTH_CONST.__auth_got: 0xbf8
-  __AUTH.__objc_data: 0x23f0
-  __DATA.__objc_ivar: 0x994
-  __DATA.__data: 0xca0
-  __DATA.__bss: 0xc89
+  __AUTH.__objc_data: 0x2350
+  __DATA.__objc_ivar: 0x99c
+  __DATA.__data: 0xd30
+  __DATA.__bss: 0xcb9
   __DATA.__common: 0x28
-  __DATA_DIRTY.__objc_data: 0x280
+  __DATA_DIRTY.__objc_data: 0x320
   __DATA_DIRTY.__bss: 0x228
   __DATA_DIRTY.__common: 0x68
   - /System/Library/Frameworks/Accounts.framework/Accounts

   - /usr/lib/liblockdown.dylib
   - /usr/lib/libmis.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 750248FB-39E8-30C6-95A5-6CB306763272
-  Functions: 5817
-  Symbols:   9720
-  CStrings:  4621
+  UUID: 7B02C81E-0B59-3CCC-95FC-AB1BB8021D31
+  Functions: 5840
+  Symbols:   9768
+  CStrings:  4646
 
Symbols:
+ +[MCAccountUtilities isDDMManagedAccount:]
+ +[MCAccountUtilities saveAccount:toAccountStore:timeout:error:]
+ +[MCManifest _fileDataIfPresentAtPath:error:]
+ +[MCManifest installedProfileDataWithIdentifier:error:]
+ +[MCManifest installedSystemProfileDataWithIdentifier:error:]
+ +[MCManifest installedUserProfileDataWithIdentifier:error:]
+ -[MCManifest identifiersOfProfilesWithFilterFlags:error:]
+ -[MCManifest setSystemManifestLoadError:]
+ -[MCManifest setUserManifestLoadError:]
+ -[MCManifest systemManifestLoadError]
+ -[MCManifest userManifestLoadError]
+ -[MCNotifier sendAllowCloudSyncChangedNotification]
+ -[MCProfileConnection _allowCloudSyncDidChange:]
+ -[MCProfileConnection(Misc) allowedWebClipIdentifiers]
+ -[MCProfileConnection(Misc) isPairingWithHomeDevicesAllowed]
+ -[MCProfileConnection(Private) releaseProfileReferencesToAccountWithIdentifier:]
+ -[MCProfileConnection(Profiles) installedPayloadsWithUUID:ofKindOfClass:filterFlags:]
+ GCC_except_table107
+ GCC_except_table29
+ GCC_except_table291
+ GCC_except_table374
+ GCC_except_table40
+ GCC_except_table45
+ GCC_except_table47
+ GCC_except_table53
+ GCC_except_table73
+ GCC_except_table79
+ GCC_except_table86
+ GCC_except_table94
+ GCC_except_table97
+ _MCAllowCloudSyncChangedNotification
+ _MCBKDeviceClass
+ _MCBKDeviceClass.onceToken
+ _MCBKDeviceClass.theClass
+ _MCBKDeviceManagerClass
+ _MCBKDeviceManagerClass.onceToken
+ _MCBKDeviceManagerClass.theClass
+ _MCBKUserProtectedConfigurationClass
+ _MCBKUserProtectedConfigurationClass.onceToken
+ _MCBKUserProtectedConfigurationClass.theClass
+ _MCBiometricKitFrameworkClassNamed
+ _MCFeatureAllowedWebClipIdentifiers
+ _MCFeaturePairingWithHomeDevicesAllowed
+ _MCGestaltIsHomeAccessory
+ _MCGestaltIsHomeAccessory.isHomeAccessory
+ _MCGestaltIsHomeAccessory.onceToken
+ _MCRemoteManagementTransferProfileAccount
+ _MCSendAllowCloudSyncChangedNotification
+ _MCTakeoverErrorDomain
+ _OBJC_IVAR_$_MCManifest._systemManifestLoadError
+ _OBJC_IVAR_$_MCManifest._userManifestLoadError
+ __OBJC_$_PROP_LIST_MCAccountPayloadProtocol
+ __OBJC_$_PROP_LIST_MCManifest
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_MCAccountPayloadProtocol
+ __OBJC_$_PROTOCOL_METHOD_TYPES_MCAccountPayloadProtocol
+ __OBJC_LABEL_PROTOCOL_$_MCAccountPayloadProtocol
+ __OBJC_PROTOCOL_$_MCAccountPayloadProtocol
+ ___48-[MCProfileConnection _allowCloudSyncDidChange:]_block_invoke
+ ___48-[MCProfileConnection _allowCloudSyncDidChange:]_block_invoke_2
+ ___57-[MCManifest identifiersOfProfilesWithFilterFlags:error:]_block_invoke
+ ___63+[MCAccountUtilities saveAccount:toAccountStore:timeout:error:]_block_invoke
+ ___80-[MCProfileConnection(Private) releaseProfileReferencesToAccountWithIdentifier:]_block_invoke
+ ___MCBKDeviceClass_block_invoke
+ ___MCBKDeviceManagerClass_block_invoke
+ ___MCBKUserProtectedConfigurationClass_block_invoke
+ ___MCBiometricKitFrameworkClassNamed_block_invoke
+ ___MCGestaltIsHomeAccessory_block_invoke
+ ___block_descriptor_48_e8_32s40r_e21_v20?0B8"NSBundle"12lr40l8s32l8
+ ___block_descriptor_64_e8_32s40s48r56r_e20_v20?0B8"NSError"12ls32l8r48l8r56l8s40l8
+ ___block_descriptor_72_e8_32s40r48r56r64r_e5_v8?0lr40l8s32l8r48l8r56l8r64l8
+ ___der_key_expert_tbm_support
+ ___der_key_state_abs_last_mesa_auth
+ ___der_key_state_abs_last_mesa_unlock
+ ___der_key_state_abs_last_passcode_auth
+ ___der_key_state_abs_last_passcode_unlock
+ ___der_key_state_abs_lock_time
+ _der_key_expert_tbm_support
+ _der_key_state_abs_last_mesa_auth
+ _der_key_state_abs_last_mesa_unlock
+ _der_key_state_abs_last_passcode_auth
+ _der_key_state_abs_last_passcode_unlock
+ _der_key_state_abs_lock_time
- -[MCProfileConnection(Profiles) provisiongProfileUUIDsForSignerIdentity:]
- -[MCProfileConnection(Profiles) removeTrustedCodeSigningIdentities:]
- -[MCProfileConnection(Profiles) signerIdentityForBundleID:]
- -[MCProfileConnection(Profiles) syncTrustedCodeSigningIdentitiesWithOutError:]
- -[MCProfileConnection(Profiles) verifiedTrustedCodeSigningIdentities]
- GCC_except_table102
- GCC_except_table116
- GCC_except_table290
- GCC_except_table373
- GCC_except_table43
- GCC_except_table46
- GCC_except_table49
- GCC_except_table72
- GCC_except_table77
- GCC_except_table80
- GCC_except_table82
- GCC_except_table85
- GCC_except_table89
- GCC_except_table99
- _MCBiometricKitClass
- _MCBiometricKitClass.onceToken
- _MCBiometricKitClass.theClass
- ___59-[MCProfileConnection(Profiles) signerIdentityForBundleID:]_block_invoke
- ___69-[MCProfileConnection(Profiles) verifiedTrustedCodeSigningIdentities]_block_invoke
- ___71+[MCAccountUtilities checkAccountConsistencyAndReleaseOrphanedAccounts]_block_invoke
- ___73-[MCProfileConnection(Profiles) provisiongProfileUUIDsForSignerIdentity:]_block_invoke
- ___78-[MCProfileConnection(Profiles) syncTrustedCodeSigningIdentitiesWithOutError:]_block_invoke
- ___MCBiometricKitClass_block_invoke
- ___MCBiometricKitClass_block_invoke_2
- ___block_descriptor_40_e8_32r_e27_v24?0"NSSet"8"NSError"16lr32l8
- ___block_descriptor_40_e8_32s_e17_v16?0"NSError"8ls32l8
- ___block_descriptor_48_e8_32s40r_e27_v24?0"NSSet"8"NSError"16ls32l8r40l8
- ___block_descriptor_48_e8_32s40r_e30_v24?0"NSString"8"NSError"16ls32l8r40l8
- ___block_descriptor_48_e8_32s40s_e20_v20?0B8"NSError"12ls32l8s40l8
CStrings:
+ "Account %{public}@ belongs to profile %{public}@, which was not installed by MDM; refusing transfer"
+ "Account %{public}@ is already owned by %{public}@; nothing to transfer"
+ "Account %{public}@ is not profile-managed; nothing to transfer"
+ "Account %{public}@ not found for profile-managed account transfer"
+ "BKDevice"
+ "BKDeviceManager"
+ "BKUserProtectedConfiguration"
+ "ERROR_ACCOUNT_TAKEOVER_ACCOUNT_NOT_FOUND_P_ID"
+ "ERROR_ACCOUNT_TAKEOVER_ALREADY_MANAGED_P_ID"
+ "ERROR_ACCOUNT_TAKEOVER_INVALID_INPUT"
+ "ERROR_ACCOUNT_TAKEOVER_NOT_PROFILE_MANAGED_P_ID"
+ "ERROR_ACCOUNT_TAKEOVER_PROFILE_NOT_INSTALLED_BY_MDM_P_ID"
+ "ERROR_ACCOUNT_TAKEOVER_SAVE_FAILED_P_ID"
+ "FEATURE_PAIRING_WITH_HOME_DEVICES"
+ "HomeAccessory"
+ "Localizable-J490"
+ "MCManifest could not load the system manifest at %{public}@: %{public}@"
+ "MCManifest could not load the user manifest at %{public}@: %{public}@"
+ "MCManifest could not parse the system manifest at %{public}@: %{public}@"
+ "MCManifest could not parse the user manifest at %{public}@: %{public}@"
+ "MCManifest not writing the system manifest because the one on disk could not be loaded."
+ "MCManifest not writing the user manifest because the one on disk could not be loaded."
+ "MCTakeoverErrorDomain"
+ "Missing required arguments for profile-managed account transfer"
+ "Profile-managed account transfer save %{public}@ did not succeed (%{public}@); restoring account"
+ "Received allow cloud sync changed notification"
+ "Received enabling restrictions changed notification"
+ "Release profile references to account error. Error: %{public}@"
+ "RemoteManagement"
+ "Removing profile information from DDM-managed account %{public}@"
+ "Sending allow cloud sync changed notification."
+ "Transferring profile-managed account %{public}@ from profile %{public}@ to owner %{public}@"
+ "allowPairingWithHomeDevices"
+ "allowedWebClipIdentifiers"
+ "com.apple.managedconfiguration.allowcloudsyncchanged"
- "BiometricKit"
- "MCProfileConnection+Profiles XPC failed to get provisioning profile UUIDs for signer identity '%{public}@' with error: %{public}@"
- "MCProfileConnection+Profiles XPC failed to get signer identity for bundle ID '%{public}@' with error: %{public}@"
- "MCProfileConnection+Profiles XPC failed to get trusted code signing identities with error: %{public}@"
- "MCProfileConnection+Profiles XPC failed to sync trusted code signing identities with error: %{public}@"
- "MCProfileConnection+Profiles failed to get provisioning profile UUIDs for signer identity '%{public}@' with error: %{public}@"
- "MCProfileConnection+Profiles failed to get signer identity for bundle ID '%{public}@' with error: %{public}@"
- "MCProfileConnection+Profiles failed to get trusted code signing identities with error: %{public}@"
- "MCProfileConnection+Profiles failed to sync trusted code signing identities with error: %{public}@"
- "v24@?0@\"NSSet\"8@\"NSError\"16"
```
