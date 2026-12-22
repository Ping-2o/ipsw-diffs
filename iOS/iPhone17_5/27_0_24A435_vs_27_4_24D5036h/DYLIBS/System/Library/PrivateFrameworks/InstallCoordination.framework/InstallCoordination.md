## InstallCoordination

> `/System/Library/PrivateFrameworks/InstallCoordination.framework/InstallCoordination`

```diff

-842.0.1.0.0
-  __TEXT.__text: 0x6c874
-  __TEXT.__objc_methlist: 0x48b0
-  __TEXT.__const: 0x100
-  __TEXT.__cstring: 0x102c0
-  __TEXT.__oslogstring: 0x86c9
-  __TEXT.__gcc_except_tab: 0x1ef8
+849.80.6.0.0
+  __TEXT.__text: 0x70c94
+  __TEXT.__objc_methlist: 0x4d50
+  __TEXT.__const: 0x108
+  __TEXT.__cstring: 0x10afb
+  __TEXT.__oslogstring: 0x8a04
+  __TEXT.__gcc_except_tab: 0x1fd8
   __TEXT.__ustring: 0x4
-  __TEXT.__unwind_info: 0x1a90
+  __TEXT.__unwind_info: 0x1be8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1e98
-  __DATA_CONST.__objc_classlist: 0x1f8
+  __DATA_CONST.__const: 0x1fb0
+  __DATA_CONST.__objc_classlist: 0x238
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0xe8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2360
+  __DATA_CONST.__objc_selrefs: 0x2560
   __DATA_CONST.__objc_protorefs: 0x20
-  __DATA_CONST.__objc_superrefs: 0x168
+  __DATA_CONST.__objc_superrefs: 0x1a8
   __DATA_CONST.__objc_arraydata: 0x120
-  __DATA_CONST.__got: 0x4d0
-  __AUTH_CONST.__const: 0x380
-  __AUTH_CONST.__cfstring: 0x6240
-  __AUTH_CONST.__objc_const: 0xcb68
+  __DATA_CONST.__got: 0x538
+  __AUTH_CONST.__const: 0x3e0
+  __AUTH_CONST.__cfstring: 0x6560
+  __AUTH_CONST.__objc_const: 0xd818
   __AUTH_CONST.__objc_intobj: 0x330
   __AUTH_CONST.__objc_arrayobj: 0x120
   __AUTH_CONST.__auth_got: 0x608
-  __AUTH.__objc_data: 0x410
-  __AUTH.__data: 0x8
-  __DATA.__objc_ivar: 0x258
-  __DATA.__data: 0xae8
-  __DATA.__bss: 0xa8
-  __DATA_DIRTY.__objc_data: 0xfa0
-  __DATA_DIRTY.__data: 0x8
-  __DATA_DIRTY.__bss: 0x68
+  __AUTH.__objc_data: 0xf0
+  __DATA.__objc_ivar: 0x28c
+  __DATA.__bss: 0xe0
+  __DATA_DIRTY.__objc_data: 0x1540
+  __DATA_DIRTY.__data: 0xb18
+  __DATA_DIRTY.__bss: 0x60
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/ImageIO.framework/ImageIO
   - /System/Library/Frameworks/Security.framework/Security
   - /System/Library/Frameworks/UniformTypeIdentifiers.framework/UniformTypeIdentifiers
+  - /System/Library/PrivateFrameworks/AppProtection.framework/AppProtection
   - /System/Library/PrivateFrameworks/CacheDelete.framework/CacheDelete
   - /System/Library/PrivateFrameworks/IconServices.framework/IconServices
   - /System/Library/PrivateFrameworks/InstalledContentLibrary.framework/InstalledContentLibrary
+  - /System/Library/PrivateFrameworks/ManagedDevice.framework/ManagedDevice
   - /System/Library/PrivateFrameworks/MobileInstallation.framework/MobileInstallation
   - /System/Library/PrivateFrameworks/RunningBoardServices.framework/RunningBoardServices
   - /System/Library/PrivateFrameworks/StreamingZip.framework/StreamingZip

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: CDF88538-7B6C-3C17-A68E-35591BD53354
-  Functions: 2206
-  Symbols:   3071
-  CStrings:  1897
+  UUID: 6475E5E1-AEC4-31F9-9333-FA15043579F1
+  Functions: 2327
+  Symbols:   3261
+  CStrings:  1951
 
Symbols:
+ +[IXAppInstallCoordinator(IXAppReplacement) appReplacementRefusedForAppIdentity:options:error:]
+ +[IXAppInstallCoordinator(IXAppReplacement) getAppReplacementSource:forAppIdentity:options:error:]
+ +[IXAppInstallCoordinator(IXAppReplacement) performAppReplacementFromAppIdentity:toAppIdentity:options:error:]
+ +[IXAppInstallCoordinator(IXAppReplacement) prepareForAppReplacementSourceLookupWithOptions:error:]
+ +[IXAppInstallCoordinator(IXAppReplacement) resumeInterruptedAppReplacementWithOptions:completion:]
+ +[IXAppInstallCoordinator(IXAppReplacement_Private) resetAppReplacementStateForAppIdentity:options:error:]
+ +[IXAppReplacementOptions supportsSecureCoding]
+ +[IXAppReplacementRefusalOptions supportsSecureCoding]
+ +[IXAppReplacementSourceOptions supportsSecureCoding]
+ +[IXAppReplacementSourceResolver _deviceHasPersonas]
+ +[IXAppReplacementStateResetOptions supportsSecureCoding]
+ +[IXDataReplacementRequest supportsSecureCoding]
+ +[IXManagedAppTracker sharedTracker]
+ -[IXAppReplacementOptions copyWithZone:]
+ -[IXAppReplacementOptions encodeWithCoder:]
+ -[IXAppReplacementOptions initForTesting]
+ -[IXAppReplacementOptions initWithCoder:]
+ -[IXAppReplacementOptions isEqual:]
+ -[IXAppReplacementRefusalOptions copyWithZone:]
+ -[IXAppReplacementRefusalOptions encodeWithCoder:]
+ -[IXAppReplacementRefusalOptions initForTesting]
+ -[IXAppReplacementRefusalOptions initWithCoder:]
+ -[IXAppReplacementRefusalOptions isEqual:]
+ -[IXAppReplacementSourceCacheOptions copyWithZone:]
+ -[IXAppReplacementSourceCacheOptions hash]
+ -[IXAppReplacementSourceCacheOptions initForTesting]
+ -[IXAppReplacementSourceCacheOptions isEqual:]
+ -[IXAppReplacementSourceOptions copyWithZone:]
+ -[IXAppReplacementSourceOptions encodeWithCoder:]
+ -[IXAppReplacementSourceOptions initForTesting]
+ -[IXAppReplacementSourceOptions initWithCoder:]
+ -[IXAppReplacementSourceOptions isEqual:]
+ -[IXAppReplacementSourceResolver .cxx_destruct]
+ -[IXAppReplacementSourceResolver _appIsHidden:]
+ -[IXAppReplacementSourceResolver _appIsRestricted:]
+ -[IXAppReplacementSourceResolver _personaForIdentity:record:error:]
+ -[IXAppReplacementSourceResolver _personaForRecord:error:]
+ -[IXAppReplacementSourceResolver identity]
+ -[IXAppReplacementSourceResolver initWithIdentity:managedAppBundleIdentifiers:]
+ -[IXAppReplacementSourceResolver managedAppBundleIdentifiers]
+ -[IXAppReplacementSourceResolver resolveAppReplacementSource:replacementRuledOut:replacementCandidate:error:]
+ -[IXAppReplacementStateResetOptions copyWithZone:]
+ -[IXAppReplacementStateResetOptions encodeWithCoder:]
+ -[IXAppReplacementStateResetOptions initForTesting]
+ -[IXAppReplacementStateResetOptions initWithCoder:]
+ -[IXAppReplacementStateResetOptions isEqual:]
+ -[IXApplicationIdentity hasUnresolvedPersona]
+ -[IXApplicationIdentity initWithLSApplicationIdentity:]
+ -[IXDataReplacementRequest .cxx_destruct]
+ -[IXDataReplacementRequest copyWithZone:]
+ -[IXDataReplacementRequest dataContainerURL]
+ -[IXDataReplacementRequest description]
+ -[IXDataReplacementRequest destinationIdentity]
+ -[IXDataReplacementRequest encodeWithCoder:]
+ -[IXDataReplacementRequest entityType]
+ -[IXDataReplacementRequest hash]
+ -[IXDataReplacementRequest initWithCoder:]
+ -[IXDataReplacementRequest initWithSourceIdentity:destinationIdentity:entityType:dataContainerURL:]
+ -[IXDataReplacementRequest isEqual:]
+ -[IXDataReplacementRequest sourceIdentity]
+ -[IXManagedAppTracker .cxx_destruct]
+ -[IXManagedAppTracker _onQueue_resubscribeAfterBackoff]
+ -[IXManagedAppTracker _onQueue_resubscribe]
+ -[IXManagedAppTracker _onQueue_subscribeWithError:]
+ -[IXManagedAppTracker init]
+ -[IXManagedAppTracker managedAppBundleIdentifiersWithError:]
+ -[IXManagedAppTracker managedAppBundleIdentifiers]
+ -[IXManagedAppTracker queue]
+ -[IXManagedAppTracker reSubscribeCount]
+ -[IXManagedAppTracker resubscribeBackoff]
+ -[IXManagedAppTracker setManagedAppBundleIdentifiers:]
+ -[IXManagedAppTracker setReSubscribeCount:]
+ -[IXManagedAppTracker setResubscribeBackoff:]
+ -[IXManagedAppTracker setSubscription:]
+ -[IXManagedAppTracker startTrackingWithError:]
+ -[IXManagedAppTracker subscription]
+ -[IXPlaceholderAttributes alternateDisplayNames]
+ -[IXPlaceholderAttributes pebblePlayBundleMetadata]
+ -[IXPlaceholderAttributes setAlternateDisplayNames:]
+ -[IXPlaceholderAttributes setPebblePlayBundleMetadata:]
+ _IXAppReplacementErrorDomain
+ _IXStringForReplacementEntityType
+ _LSUserApplicationType
+ _MobileInstallationPrepareAppReplacement
+ _MobileInstallationPushReplacementInfo
+ _MobileInstallationSetAppLaunchProhibited
+ _MobileInstallationSetAppReplacementStatus
+ _OBJC_CLASS_$_APApplication
+ _OBJC_CLASS_$_ICLWorkspace
+ _OBJC_CLASS_$_IXAppReplacementOptions
+ _OBJC_CLASS_$_IXAppReplacementRefusalOptions
+ _OBJC_CLASS_$_IXAppReplacementSourceCacheOptions
+ _OBJC_CLASS_$_IXAppReplacementSourceOptions
+ _OBJC_CLASS_$_IXAppReplacementSourceResolver
+ _OBJC_CLASS_$_IXAppReplacementStateResetOptions
+ _OBJC_CLASS_$_IXDataReplacementRequest
+ _OBJC_CLASS_$_IXManagedAppTracker
+ _OBJC_CLASS_$_LSBundleRecord
+ _OBJC_CLASS_$_MDFManagedAppMonitor
+ _OBJC_CLASS_$_MIUserManagement
+ _OBJC_IVAR_$_IXAppReplacementSourceResolver._identity
+ _OBJC_IVAR_$_IXAppReplacementSourceResolver._managedAppBundleIdentifiers
+ _OBJC_IVAR_$_IXDataReplacementRequest._dataContainerURL
+ _OBJC_IVAR_$_IXDataReplacementRequest._destinationIdentity
+ _OBJC_IVAR_$_IXDataReplacementRequest._entityType
+ _OBJC_IVAR_$_IXDataReplacementRequest._sourceIdentity
+ _OBJC_IVAR_$_IXManagedAppTracker._managedAppBundleIdentifiers
+ _OBJC_IVAR_$_IXManagedAppTracker._queue
+ _OBJC_IVAR_$_IXManagedAppTracker._reSubscribeCount
+ _OBJC_IVAR_$_IXManagedAppTracker._resubscribeBackoff
+ _OBJC_IVAR_$_IXManagedAppTracker._subscription
+ _OBJC_IVAR_$_IXPlaceholderAttributes._alternateDisplayNames
+ _OBJC_IVAR_$_IXPlaceholderAttributes._pebblePlayBundleMetadata
+ _OBJC_METACLASS_$_IXAppReplacementOptions
+ _OBJC_METACLASS_$_IXAppReplacementRefusalOptions
+ _OBJC_METACLASS_$_IXAppReplacementSourceCacheOptions
+ _OBJC_METACLASS_$_IXAppReplacementSourceOptions
+ _OBJC_METACLASS_$_IXAppReplacementSourceResolver
+ _OBJC_METACLASS_$_IXAppReplacementStateResetOptions
+ _OBJC_METACLASS_$_IXDataReplacementRequest
+ _OBJC_METACLASS_$_IXManagedAppTracker
+ __OBJC_$_CLASS_METHODS_IXAppInstallCoordinator(IXAppReplacement|IXAppReplacement_Private|IXTesting|IXPersonaBasedMultiUser|IXDiskImageMounter|IXRootContentRegistration|IXSimpleInstaller|IXSimpleInstallerPrivate|IXPersona|IXPersona_Private|IXOSModuleRegistration|IXPersonaConstruction|IXDemoteToPlaceholder|IXDemoteToPlaceholderTesting)
+ __OBJC_$_CLASS_METHODS_IXAppReplacementOptions
+ __OBJC_$_CLASS_METHODS_IXAppReplacementRefusalOptions
+ __OBJC_$_CLASS_METHODS_IXAppReplacementSourceOptions
+ __OBJC_$_CLASS_METHODS_IXAppReplacementSourceResolver
+ __OBJC_$_CLASS_METHODS_IXAppReplacementStateResetOptions
+ __OBJC_$_CLASS_METHODS_IXDataReplacementRequest
+ __OBJC_$_CLASS_METHODS_IXManagedAppTracker
+ __OBJC_$_CLASS_PROP_LIST_IXAppReplacementOptions
+ __OBJC_$_CLASS_PROP_LIST_IXAppReplacementRefusalOptions
+ __OBJC_$_CLASS_PROP_LIST_IXAppReplacementSourceOptions
+ __OBJC_$_CLASS_PROP_LIST_IXAppReplacementStateResetOptions
+ __OBJC_$_CLASS_PROP_LIST_IXDataReplacementRequest
+ __OBJC_$_CLASS_PROP_LIST_IXManagedAppTracker
+ __OBJC_$_INSTANCE_METHODS_IXAppReplacementOptions
+ __OBJC_$_INSTANCE_METHODS_IXAppReplacementRefusalOptions
+ __OBJC_$_INSTANCE_METHODS_IXAppReplacementSourceCacheOptions
+ __OBJC_$_INSTANCE_METHODS_IXAppReplacementSourceOptions
+ __OBJC_$_INSTANCE_METHODS_IXAppReplacementSourceResolver
+ __OBJC_$_INSTANCE_METHODS_IXAppReplacementStateResetOptions
+ __OBJC_$_INSTANCE_METHODS_IXDataReplacementRequest
+ __OBJC_$_INSTANCE_METHODS_IXManagedAppTracker
+ __OBJC_$_INSTANCE_VARIABLES_IXAppReplacementSourceResolver
+ __OBJC_$_INSTANCE_VARIABLES_IXDataReplacementRequest
+ __OBJC_$_INSTANCE_VARIABLES_IXManagedAppTracker
+ __OBJC_$_PROP_LIST_IXAppReplacementSourceResolver
+ __OBJC_$_PROP_LIST_IXDataReplacementRequest
+ __OBJC_$_PROP_LIST_IXManagedAppTracker
+ __OBJC_CLASS_PROTOCOLS_$_IXAppReplacementOptions
+ __OBJC_CLASS_PROTOCOLS_$_IXAppReplacementRefusalOptions
+ __OBJC_CLASS_PROTOCOLS_$_IXAppReplacementSourceCacheOptions
+ __OBJC_CLASS_PROTOCOLS_$_IXAppReplacementSourceOptions
+ __OBJC_CLASS_PROTOCOLS_$_IXAppReplacementStateResetOptions
+ __OBJC_CLASS_PROTOCOLS_$_IXDataReplacementRequest
+ __OBJC_CLASS_RO_$_IXAppReplacementOptions
+ __OBJC_CLASS_RO_$_IXAppReplacementRefusalOptions
+ __OBJC_CLASS_RO_$_IXAppReplacementSourceCacheOptions
+ __OBJC_CLASS_RO_$_IXAppReplacementSourceOptions
+ __OBJC_CLASS_RO_$_IXAppReplacementSourceResolver
+ __OBJC_CLASS_RO_$_IXAppReplacementStateResetOptions
+ __OBJC_CLASS_RO_$_IXDataReplacementRequest
+ __OBJC_CLASS_RO_$_IXManagedAppTracker
+ __OBJC_METACLASS_RO_$_IXAppReplacementOptions
+ __OBJC_METACLASS_RO_$_IXAppReplacementRefusalOptions
+ __OBJC_METACLASS_RO_$_IXAppReplacementSourceCacheOptions
+ __OBJC_METACLASS_RO_$_IXAppReplacementSourceOptions
+ __OBJC_METACLASS_RO_$_IXAppReplacementSourceResolver
+ __OBJC_METACLASS_RO_$_IXAppReplacementStateResetOptions
+ __OBJC_METACLASS_RO_$_IXDataReplacementRequest
+ __OBJC_METACLASS_RO_$_IXManagedAppTracker
+ ___106+[IXAppInstallCoordinator(IXAppReplacement_Private) resetAppReplacementStateForAppIdentity:options:error:]_block_invoke
+ ___110+[IXAppInstallCoordinator(IXAppReplacement) performAppReplacementFromAppIdentity:toAppIdentity:options:error:]_block_invoke
+ ___36+[IXManagedAppTracker sharedTracker]_block_invoke
+ ___43-[IXPlaceholderAttributes infoPlistContent]_block_invoke
+ ___46-[IXManagedAppTracker startTrackingWithError:]_block_invoke
+ ___51-[IXManagedAppTracker _onQueue_subscribeWithError:]_block_invoke
+ ___51-[IXManagedAppTracker _onQueue_subscribeWithError:]_block_invoke_2
+ ___51-[IXManagedAppTracker _onQueue_subscribeWithError:]_block_invoke_3
+ ___55-[IXManagedAppTracker _onQueue_resubscribeAfterBackoff]_block_invoke
+ ___60-[IXManagedAppTracker managedAppBundleIdentifiersWithError:]_block_invoke
+ ___95+[IXAppInstallCoordinator(IXAppReplacement) appReplacementRefusedForAppIdentity:options:error:]_block_invoke
+ ___98+[IXAppInstallCoordinator(IXAppReplacement) getAppReplacementSource:forAppIdentity:options:error:]_block_invoke
+ ___99+[IXAppInstallCoordinator(IXAppReplacement) resumeInterruptedAppReplacementWithOptions:completion:]_block_invoke
+ ___block_descriptor_40_e8_32s_e35_v32?0"NSString"8"NSString"16^B24ls32l8
+ ___block_descriptor_48_e8_32s40w_e20_v24?0q8"NSError"16ls32l8w40l8
+ ___block_descriptor_48_e8_32s40w_e28_v16?0"MDFManagedAppEvent"8ls32l8w40l8
+ ___block_descriptor_48_e8_32s40w_e5_v8?0lw40l8s32l8
+ ___block_descriptor_48_e8_32w_e5_v8?0lw32l8
+ _sharedTracker.onceToken
+ _sharedTracker.sharedTracker
- __OBJC_$_CLASS_METHODS_IXAppInstallCoordinator(IXTesting|IXPersonaBasedMultiUser|IXDiskImageMounter|IXRootContentRegistration|IXSimpleInstaller|IXSimpleInstallerPrivate|IXPersona|IXPersona_Private|IXOSModuleRegistration|IXPersonaConstruction|IXDemoteToPlaceholder|IXDemoteToPlaceholderTesting)
CStrings:
+ "%@ is not installed for persona %@. Found: %@"
+ "%s: %@ is not installed for persona %@. Found: %@ : %@"
+ "%s: %@ is restricted for reason %lu"
+ "%s: Failed to fetch list of managed apps: %@"
+ "%s: Failed to re-subscribe to managed app events: %@"
+ "%s: Failed to record app replacement as not applicable: %@"
+ "%s: Failed to record app replacement refusal for %@: %@"
+ "%s: Failed to replace %@ with %@: %@"
+ "%s: Failed to reset app replacement state for %@: %@"
+ "%s: Failed to resume interrupted app replacement: %@"
+ "%s: Found %lu personas associated with %@; persona resolution is ambiguous. Found: %@ : %@"
+ "%s: Giving up on managed app events after %d failed re-subscribe attempts in a row"
+ "%s: Managed app subscription invalidated for reason %ld: %@"
+ "%s: The set of apps MDM manages isn't known: nothing has subscribed to managed app events in this process, or the subscription has gone away : %@"
+ "+[IXAppInstallCoordinator(IXAppReplacement) appReplacementRefusedForAppIdentity:options:error:]_block_invoke"
+ "+[IXAppInstallCoordinator(IXAppReplacement) getAppReplacementSource:forAppIdentity:options:error:]"
+ "+[IXAppInstallCoordinator(IXAppReplacement) getAppReplacementSource:forAppIdentity:options:error:]_block_invoke"
+ "+[IXAppInstallCoordinator(IXAppReplacement) performAppReplacementFromAppIdentity:toAppIdentity:options:error:]_block_invoke"
+ "+[IXAppInstallCoordinator(IXAppReplacement) resumeInterruptedAppReplacementWithOptions:completion:]_block_invoke"
+ "+[IXAppInstallCoordinator(IXAppReplacement_Private) resetAppReplacementStateForAppIdentity:options:error:]_block_invoke"
+ "-[IXAppReplacementSourceResolver _appIsRestricted:]"
+ "-[IXAppReplacementSourceResolver _personaForIdentity:record:error:]"
+ "-[IXAppReplacementSourceResolver _personaForRecord:error:]"
+ "-[IXManagedAppTracker _onQueue_resubscribe]"
+ "-[IXManagedAppTracker _onQueue_subscribeWithError:]_block_invoke_3"
+ "-[IXManagedAppTracker managedAppBundleIdentifiersWithError:]"
+ "24B"
+ "<%@: %@ -> %@ (entityType: %@, dataContainer: %@)>"
+ "App Replacement source is being restored from backup."
+ "App Replacement source is being updated."
+ "App Replacement source is unavailable due to an in-flight install."
+ "AppExtension"
+ "CFBundleDisplayName#"
+ "Car"
+ "Failed to replace data container."
+ "Found %lu personas associated with %@; persona resolution is ambiguous. Found: %@"
+ "IXAppReplacementErrorDomain"
+ "Invalid"
+ "PebblePlay"
+ "The set of apps MDM manages isn't known: nothing has subscribed to managed app events in this process, or the subscription has gone away"
+ "Unhandled reason for code: %lu in domain IXAppReplacementErrorDomain"
+ "Unknown IXReplacementEntityType value: %lu"
+ "alternateDisplayNames"
+ "com.apple.developer.appmanagedfeatures"
+ "com.apple.developer.severe-vehicular-crash-event"
+ "com.apple.developer.superseded-application-identifiers"
+ "com.apple.installcoordination.managed-app-events"
+ "dataContainerURL"
+ "destinationIdentity"
+ "entityType"
+ "sourceIdentity"
+ "v16@?0@\"MDFManagedAppEvent\"8"
+ "v24@?0q8@\"NSError\"16"
+ "v32@?0@\"NSString\"8@\"NSString\"16^B24"
```
