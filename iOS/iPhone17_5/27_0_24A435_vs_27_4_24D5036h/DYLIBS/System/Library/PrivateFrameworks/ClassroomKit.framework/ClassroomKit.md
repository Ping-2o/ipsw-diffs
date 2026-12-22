## ClassroomKit

> `/System/Library/PrivateFrameworks/ClassroomKit.framework/ClassroomKit`

```diff

-143.2.1.0.0
-  __TEXT.__text: 0xb4cdc
-  __TEXT.__objc_methlist: 0x130f4
-  __TEXT.__const: 0x190
-  __TEXT.__cstring: 0x8c09
-  __TEXT.__oslogstring: 0x4ab1
-  __TEXT.__gcc_except_tab: 0x720
+148.80.2.0.0
+  __TEXT.__text: 0xb69f0
+  __TEXT.__objc_methlist: 0x13394
+  __TEXT.__const: 0x1c0
+  __TEXT.__cstring: 0x8da3
+  __TEXT.__oslogstring: 0x4d2e
+  __TEXT.__gcc_except_tab: 0x768
   __TEXT.__ustring: 0x37e
-  __TEXT.__unwind_info: 0x3b20
+  __TEXT.__unwind_info: 0x3b98
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2a38
-  __DATA_CONST.__objc_classlist: 0xf28
+  __DATA_CONST.__const: 0x2a40
+  __DATA_CONST.__objc_classlist: 0xf48
   __DATA_CONST.__objc_catlist: 0xd0
   __DATA_CONST.__objc_protolist: 0x458
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x7038
+  __DATA_CONST.__objc_selrefs: 0x7120
   __DATA_CONST.__objc_protorefs: 0x80
-  __DATA_CONST.__objc_superrefs: 0xc10
+  __DATA_CONST.__objc_superrefs: 0xc28
   __DATA_CONST.__objc_arraydata: 0x288
-  __DATA_CONST.__got: 0x12f0
-  __AUTH_CONST.__const: 0x18e0
-  __AUTH_CONST.__cfstring: 0x9040
-  __AUTH_CONST.__objc_const: 0x26fd8
+  __DATA_CONST.__got: 0x1308
+  __AUTH_CONST.__const: 0x1960
+  __AUTH_CONST.__cfstring: 0x91a0
+  __AUTH_CONST.__objc_const: 0x27640
   __AUTH_CONST.__objc_dictobj: 0x370
   __AUTH_CONST.__objc_intobj: 0x318
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x7170
-  __DATA.__objc_ivar: 0x1270
+  __AUTH.__objc_data: 0x72b0
+  __DATA.__objc_ivar: 0x12b8
   __DATA.__data: 0x3428
-  __DATA.__bss: 0x190
+  __DATA.__bss: 0x1b0
   __DATA_DIRTY.__objc_data: 0x2620
-  __DATA_DIRTY.__bss: 0x630
-  - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
+  __DATA_DIRTY.__bss: 0x650
   - /System/Library/Frameworks/AVRouting.framework/AVRouting
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CFNetwork.framework/CFNetwork

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libarchive.2.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 4C8DA166-903A-3CC4-AA43-27698ECBFFC4
-  Functions: 6470
-  Symbols:   12431
-  CStrings:  1669
+  UUID: E219AE11-6269-3836-B62A-433B36CB6031
+  Functions: 6537
+  Symbols:   12546
+  CStrings:  1689
 
Symbols:
+ +[CRKAppLockToMultipleAppsMarkerFile fileURL]
+ +[CRKNetworkingDebugOverrides currentOverrides]
+ +[CRKNetworkingDebugOverrides hostForKey:inDefaults:]
+ +[CRKNetworkingDebugOverrides isValidHost:]
+ +[CRKNetworkingDebugOverrides overridesWithDefaults:]
+ +[CRKNetworkingDebugOverrides portForKey:inDefaults:]
+ +[CRKReImportEDUIdentityRequest allowlistedClassForResultObject]
+ +[CRKReImportEDUIdentityRequest supportsSecureCoding]
+ +[CRKReImportEDUIdentityResultObject supportsSecureCoding]
+ -[CRKAppLockToMultipleAppsMarkerFile .cxx_destruct]
+ -[CRKAppLockToMultipleAppsMarkerFile createWithError:]
+ -[CRKAppLockToMultipleAppsMarkerFile deleteWithError:]
+ -[CRKAppLockToMultipleAppsMarkerFile exists]
+ -[CRKAppLockToMultipleAppsMarkerFile fileMarker]
+ -[CRKAppLockToMultipleAppsMarkerFile initWithFileURL:]
+ -[CRKAppLockToMultipleAppsMarkerFile init]
+ -[CRKClassSessionBrowser _debugFireBeaconCallbacks]
+ -[CRKClassSessionBrowser _debugStartBeaconSimulationIfNeeded]
+ -[CRKClassSessionBrowser _debugStopBeaconSimulation]
+ -[CRKDevice appLockedApplications]
+ -[CRKDevice setAppLockedApplications:]
+ -[CRKGuidedBrowsingRequest addsToExistingAppLock]
+ -[CRKGuidedBrowsingRequest setAddsToExistingAppLock:]
+ -[CRKHostResourcesConfiguration advertisedHost]
+ -[CRKHostResourcesConfiguration applyDebugOverrides]
+ -[CRKHostResourcesConfiguration setAdvertisedHost:]
+ -[CRKNetworkingDebugOverrides .cxx_destruct]
+ -[CRKNetworkingDebugOverrides directConnectHostname]
+ -[CRKNetworkingDebugOverrides directConnectPort]
+ -[CRKNetworkingDebugOverrides documentSharingAdvertisedHost]
+ -[CRKNetworkingDebugOverrides documentSharingPort]
+ -[CRKNetworkingDebugOverrides initWithDirectConnectHostname:directConnectPort:documentSharingPort:documentSharingAdvertisedHost:]
+ -[CRKNetworkingDebugOverrides movesOffWellKnownPorts]
+ -[CRKOpenAppRequest addsToExistingAppLock]
+ -[CRKOpenAppRequest setAddsToExistingAppLock:]
+ -[CRKOpenURLRequest addsToExistingAppLock]
+ -[CRKOpenURLRequest setAddsToExistingAppLock:]
+ -[CRKReImportEDUIdentityResultObject .cxx_destruct]
+ -[CRKReImportEDUIdentityResultObject dictionaryValue]
+ -[CRKReImportEDUIdentityResultObject encodeWithCoder:]
+ -[CRKReImportEDUIdentityResultObject initWithCoder:]
+ -[CRKReImportEDUIdentityResultObject reason]
+ -[CRKReImportEDUIdentityResultObject setReason:]
+ -[CRKReImportEDUIdentityResultObject setWasIdentityReImported:]
+ -[CRKReImportEDUIdentityResultObject wasIdentityReImported]
+ -[CRKSession crk_debugKickOutOfBackoff]
+ -[CRKStartAppLockRequest addsToExistingAppLock]
+ -[CRKStartAppLockRequest bundleIdentifiers]
+ -[CRKStartAppLockRequest effectiveBundleIdentifiers]
+ -[CRKStartAppLockRequest setAddsToExistingAppLock:]
+ -[CRKStartAppLockRequest setBundleIdentifiers:]
+ _CRKDeviceAppLockedApplicationsKey
+ _CRKNetworkingDebugOverridesAllowed.allowed
+ _CRKNetworkingDebugOverridesAllowed.once
+ _OBJC_CLASS_$_CRKAppLockToMultipleAppsMarkerFile
+ _OBJC_CLASS_$_CRKNetworkingDebugOverrides
+ _OBJC_CLASS_$_CRKReImportEDUIdentityRequest
+ _OBJC_CLASS_$_CRKReImportEDUIdentityResultObject
+ _OBJC_CLASS_$_NSMutableOrderedSet
+ _OBJC_IVAR_$_CRKAppLockToMultipleAppsMarkerFile._fileMarker
+ _OBJC_IVAR_$_CRKClassSessionBrowser.mDebugBeaconTimer
+ _OBJC_IVAR_$_CRKClassSessionBrowser.mDebugLeaderIP
+ _OBJC_IVAR_$_CRKClassSessionBrowser.mDebugLeaderIPString
+ _OBJC_IVAR_$_CRKClassSessionBrowser.mDebugLeaderPort
+ _OBJC_IVAR_$_CRKDevice._appLockedApplications
+ _OBJC_IVAR_$_CRKGuidedBrowsingRequest._addsToExistingAppLock
+ _OBJC_IVAR_$_CRKHostResourcesConfiguration._advertisedHost
+ _OBJC_IVAR_$_CRKNetworkingDebugOverrides._directConnectHostname
+ _OBJC_IVAR_$_CRKNetworkingDebugOverrides._directConnectPort
+ _OBJC_IVAR_$_CRKNetworkingDebugOverrides._documentSharingAdvertisedHost
+ _OBJC_IVAR_$_CRKNetworkingDebugOverrides._documentSharingPort
+ _OBJC_IVAR_$_CRKOpenAppRequest._addsToExistingAppLock
+ _OBJC_IVAR_$_CRKOpenURLRequest._addsToExistingAppLock
+ _OBJC_IVAR_$_CRKReImportEDUIdentityResultObject._reason
+ _OBJC_IVAR_$_CRKReImportEDUIdentityResultObject._wasIdentityReImported
+ _OBJC_IVAR_$_CRKStartAppLockRequest._addsToExistingAppLock
+ _OBJC_IVAR_$_CRKStartAppLockRequest._bundleIdentifiers
+ _OBJC_METACLASS_$_CRKAppLockToMultipleAppsMarkerFile
+ _OBJC_METACLASS_$_CRKNetworkingDebugOverrides
+ _OBJC_METACLASS_$_CRKReImportEDUIdentityRequest
+ _OBJC_METACLASS_$_CRKReImportEDUIdentityResultObject
+ __OBJC_$_CLASS_METHODS_CRKAppLockToMultipleAppsMarkerFile
+ __OBJC_$_CLASS_METHODS_CRKNetworkingDebugOverrides
+ __OBJC_$_CLASS_METHODS_CRKReImportEDUIdentityRequest
+ __OBJC_$_CLASS_METHODS_CRKReImportEDUIdentityResultObject
+ __OBJC_$_CLASS_PROP_LIST_CRKAppLockToMultipleAppsMarkerFile
+ __OBJC_$_INSTANCE_METHODS_CRKAppLockToMultipleAppsMarkerFile
+ __OBJC_$_INSTANCE_METHODS_CRKNetworkingDebugOverrides
+ __OBJC_$_INSTANCE_METHODS_CRKReImportEDUIdentityResultObject
+ __OBJC_$_INSTANCE_VARIABLES_CRKAppLockToMultipleAppsMarkerFile
+ __OBJC_$_INSTANCE_VARIABLES_CRKNetworkingDebugOverrides
+ __OBJC_$_INSTANCE_VARIABLES_CRKReImportEDUIdentityResultObject
+ __OBJC_$_PROP_LIST_CRKAppLockToMultipleAppsMarkerFile
+ __OBJC_$_PROP_LIST_CRKNetworkingDebugOverrides
+ __OBJC_$_PROP_LIST_CRKReImportEDUIdentityResultObject
+ __OBJC_CLASS_PROTOCOLS_$_CRKAppLockToMultipleAppsMarkerFile
+ __OBJC_CLASS_PROTOCOLS_$_CRKReImportEDUIdentityResultObject
+ __OBJC_CLASS_RO_$_CRKAppLockToMultipleAppsMarkerFile
+ __OBJC_CLASS_RO_$_CRKNetworkingDebugOverrides
+ __OBJC_CLASS_RO_$_CRKReImportEDUIdentityRequest
+ __OBJC_CLASS_RO_$_CRKReImportEDUIdentityResultObject
+ __OBJC_METACLASS_RO_$_CRKAppLockToMultipleAppsMarkerFile
+ __OBJC_METACLASS_RO_$_CRKNetworkingDebugOverrides
+ __OBJC_METACLASS_RO_$_CRKReImportEDUIdentityRequest
+ __OBJC_METACLASS_RO_$_CRKReImportEDUIdentityResultObject
+ ___43+[CRKNetworkingDebugOverrides isValidHost:]_block_invoke
+ ___61-[CRKClassSessionBrowser _debugStartBeaconSimulationIfNeeded]_block_invoke
+ ___CRKNetworkingDebugOverridesAllowed_block_invoke
+ _freeaddrinfo
+ _gai_strerror
+ _getaddrinfo
+ _inet_ntop
+ _isValidHost:.invalidCharacters
+ _isValidHost:.once
+ _os_variant_has_internal_diagnostics
CStrings:
+ "\t2"
+ "<%@: %p { configuration = %@, lockInApp = %@, addsToExistingAppLock = %@ }>"
+ "App lock encountered an error and was canceled."
+ "CRKDebugDirectConnectHostname"
+ "CRKDebugDirectConnectPort"
+ "CRKDebugDirectConnectSimulateBeaconLoss"
+ "CRKDebugDocumentSharingAdvertisedHost"
+ "CRKDebugDocumentSharingPort"
+ "Debug direct connect: failed to resolve hostname %{private}@: %{private}s"
+ "Debug direct connect: starting beacon simulation for %{private}@:%u (%{private}@)"
+ "Debug document sharing: advertising host %{private}@"
+ "Debug document sharing: hosting on port %u"
+ "Ignoring advertised host %{private}@: not a host name or IPv4 address; the IP address is advertised instead"
+ "Library/studentd/isLockedToMultipleApps"
+ "Networking debug overrides: ignoring %{public}@ %{private}@: not a host name or IPv4 address"
+ "Networking debug overrides: ignoring out of range %{public}@ %ld"
+ "Publishing resources without a host: no valid URL for host %{private}@, port %ld; peers won't be able to download them"
+ "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.-"
+ "addsToExistingAppLock"
+ "appLockedApplications"
+ "wasIdentityReImported"
+ "\xa2"
- "<%@: %p { configuration = %@, lockInApp = %@ }>"
- "\x82"
```
