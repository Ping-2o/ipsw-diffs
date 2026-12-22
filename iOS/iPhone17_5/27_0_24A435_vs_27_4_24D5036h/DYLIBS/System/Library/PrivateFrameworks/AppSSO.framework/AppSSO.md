## AppSSO

> `/System/Library/PrivateFrameworks/AppSSO.framework/AppSSO`

```diff

-643.0.47.0.0
-  __TEXT.__text: 0x2bca8
-  __TEXT.__objc_methlist: 0x1c54
-  __TEXT.__const: 0x158
-  __TEXT.__gcc_except_tab: 0x195c
-  __TEXT.__oslogstring: 0x4c95
-  __TEXT.__cstring: 0x3806
+643.80.6.0.0
+  __TEXT.__text: 0x2dd54
+  __TEXT.__objc_methlist: 0x1cec
+  __TEXT.__const: 0x1b8
+  __TEXT.__gcc_except_tab: 0x18d0
+  __TEXT.__oslogstring: 0x524f
+  __TEXT.__cstring: 0x3b7f
   __TEXT.__dlopen_cstrs: 0x6dc
-  __TEXT.__unwind_info: 0xe40
+  __TEXT.__unwind_info: 0xec8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xd70
+  __DATA_CONST.__const: 0xd98
   __DATA_CONST.__objc_classlist: 0xc0
   __DATA_CONST.__objc_protolist: 0x90
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1318
+  __DATA_CONST.__objc_selrefs: 0x13d8
   __DATA_CONST.__objc_protorefs: 0x30
   __DATA_CONST.__objc_superrefs: 0x88
   __DATA_CONST.__objc_arraydata: 0x28
-  __DATA_CONST.__got: 0x240
+  __DATA_CONST.__got: 0x258
   __AUTH_CONST.__const: 0x3e0
-  __AUTH_CONST.__cfstring: 0x1320
-  __AUTH_CONST.__objc_const: 0x4900
+  __AUTH_CONST.__cfstring: 0x1560
+  __AUTH_CONST.__objc_const: 0x4950
   __AUTH_CONST.__objc_intobj: 0x60
   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__auth_got: 0x0
   __AUTH.__objc_data: 0xa0
-  __DATA.__objc_ivar: 0x174
+  __DATA.__objc_ivar: 0x17c
   __DATA.__data: 0x6d0
   __DATA.__bss: 0x210
   __DATA_DIRTY.__objc_data: 0x6e0
-  __DATA_DIRTY.__bss: 0x1d0
+  __DATA_DIRTY.__bss: 0x1d8
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /System/Library/PrivateFrameworks/SoftLinking.framework/SoftLinking
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: F3A910C0-EE69-3334-99FC-6421CF9DAFE6
-  Functions: 1065
-  Symbols:   1490
-  CStrings:  733
+  UUID: 4626B21E-50A2-3109-9DCD-84BBEC5E4650
+  Functions: 1105
+  Symbols:   1535
+  CStrings:  777
 
Symbols:
+ +[SODDMConfigurationHost _prepareConfigurationDataVaultAtPath:attributes:discardUntrustedContents:error:]
+ +[SODDMConfigurationHost _prepareUserWritableConfigurationDataVaultAtPath:error:]
+ +[SODDMConfigurationHost _prepareUserWritableConfigurationDataVaultNamed:inDirectory:path:error:]
+ +[SODDMConfigurationHost _sealPinnedConfigurationDirectory:named:inDirectory:path:error:]
+ +[SODDMConfigurationHost _setAsideUntrustedConfigurationDataVaultNamed:inDirectory:]
+ -[SODDMConfigurationHost _isSystemConfigurationDirectory:]
+ -[SOExtension _failRegisteredDelegatesWithMessage:]
+ -[SOExtension _resetFailedRequestIdentifiers]
+ -[SOExtension abandonRequestWithIdentifier:]
+ -[SOExtension attachAuthorizationViewControllerWithCompletion:]
+ -[SOExtension sessionSetupTimeout]
+ -[SOExtension setSessionSetupTimeout:]
+ GCC_except_table54
+ GCC_except_table63
+ GCC_except_table65
+ GCC_except_table66
+ GCC_except_table67
+ GCC_except_table79
+ _NSLocalizedDescriptionKey
+ _NSPOSIXErrorDomain
+ _OBJC_CLASS_$_NSUUID
+ _OBJC_IVAR_$_SOExtension._failedRequestIdentifiers
+ _OBJC_IVAR_$_SOExtension._sessionSetupTimeout
+ _SODirectoryDescriptorIsDataVault
+ _SOPOSIXError
+ _SOPurgeDirectoryContents
+ _SORemoveDirectoryEntry
+ _SOSetEntryAttributes
+ _SOUnlockEntry
+ __OBJC_$_CLASS_METHODS_SODDMConfigurationHost
+ ___block_descriptor_40_e8_32bs_e5_v8?0ls32l8
+ ___block_descriptor_48_e8_32r40r_e5_B8?0lr32l8r40l8
+ ___block_descriptor_56_e8_32s40s48bs_e20_v20?0B8"NSError"12ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40bs48bs56r_e28_v24?0"NSUUID"8"NSError"16ls32l8s40l8s48l8r56l8
+ _close
+ _closedir
+ _fcntl
+ _fdopendir
+ _fgetxattr
+ _fsetattrlist
+ _fstat
+ _fstatat
+ _mkdirat
+ _open
+ _openat
+ _os_unfair_lock_lock
+ _os_unfair_lock_unlock
+ _readdir
+ _readlinkat
+ _renameat
+ _setattrlistat
+ _snprintf
+ _strlen
+ _unlinkat
- GCC_except_table40
- GCC_except_table41
- GCC_except_table59
- GCC_except_table61
- GCC_except_table73
- GCC_except_table77
- ___block_descriptor_56_e8_32s40bs48r_e28_v24?0"NSUUID"8"NSError"16ls32l8s40l8r48l8
- ___block_descriptor_56_e8_32s40s48bs_e20_v20?0B8"NSError"12ls32l8s48l8s40l8
- ___block_descriptor_65_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s56l8s48l8
CStrings:
+ "%s/%s"
+ "+[SODDMConfigurationHost _prepareConfigurationDataVaultAtPath:attributes:discardUntrustedContents:error:]"
+ "-[SOExtension abandonRequestWithIdentifier:]"
+ "-[SOExtension attachAuthorizationViewControllerWithCompletion:]"
+ "."
+ ".."
+ ".untrusted-%@"
+ "/"
+ "Attaching a view controller is not supported on this platform"
+ "B8@?0"
+ "No remote extension context for the session"
+ "Only a single Platform SSO configuration is supported"
+ "Rejecting configuration: more than one Platform SSO configuration is not supported"
+ "Timed out setting up a session for extension %{public}@ -- failing the request"
+ "Timed out setting up the extension session"
+ "com.apple.rootless"
+ "configuration directory changed before it could be sealed"
+ "configuration directory changed while it was being sealed"
+ "configuration directory exists without data-vault protection; discarding its contents before sealing: %{public}@"
+ "configuration directory is nested too deeply to purge"
+ "configuration directory is not a plain directory owned by the current user; not sealing it: %{public}@"
+ "configuration directory path is not a directory; removing it: %{public}@"
+ "configuration directory path is not absolute"
+ "configuration directory path is not absolute: %{public}@"
+ "configuration directory was replaced while it was being sealed: %{public}@"
+ "extension session unloaded"
+ "failed to check %@: %s"
+ "failed to check the configuration directory at %{public}@: %{public}s"
+ "failed to create %@: %s"
+ "failed to create configuration directory at %{public}@: %{public}s"
+ "failed to create the parent of the configuration directory at %{public}@: %{public}@"
+ "failed to empty the new configuration data vault"
+ "failed to empty the new data vault at %{public}@"
+ "failed to move an unemptied configuration data vault aside: %{public}s"
+ "failed to open %@: %s"
+ "failed to open a configuration directory to purge it: %{public}s"
+ "failed to open the parent of the configuration directory without following a symlink: %{public}@: %{public}s"
+ "failed to remove %{public}s from a configuration directory: %{public}s"
+ "failed to remove the untrusted configuration directory"
+ "failed to resolve the configuration directory to seal it"
+ "failed to resolve the configuration directory to seal it: %{public}@"
+ "failing %lu registered delegate(s): %{public}@"
+ "refusing to follow a symlink that is not owned by root: %{public}s"
+ "request %{public}@ already completed -- nothing to abandon"
```
