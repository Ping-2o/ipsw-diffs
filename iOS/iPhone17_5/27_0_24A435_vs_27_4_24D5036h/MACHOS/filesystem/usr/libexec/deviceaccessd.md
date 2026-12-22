## deviceaccessd

> `/usr/libexec/deviceaccessd`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_typeref`
- `__TEXT.__swift5_fieldmd`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_capture`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_types`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__swift5_mpenum`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`

```diff

-2700.34.0.0.0
-  __TEXT.__text: 0x91f2c
-  __TEXT.__auth_stubs: 0x2280
-  __TEXT.__objc_stubs: 0x7f40
-  __TEXT.__objc_methlist: 0x2740
-  __TEXT.__const: 0x1c88
-  __TEXT.__cstring: 0x15394
-  __TEXT.__objc_classname: 0x3e5
-  __TEXT.__gcc_except_tab: 0x40c0
-  __TEXT.__objc_methname: 0xa3e4
-  __TEXT.__objc_methtype: 0x1b2a
+2703.1.0.0.0
+  __TEXT.__text: 0x9baf4
+  __TEXT.__auth_stubs: 0x22b0
+  __TEXT.__objc_stubs: 0x8920
+  __TEXT.__objc_methlist: 0x2920
+  __TEXT.__const: 0x1d68
+  __TEXT.__cstring: 0x16f24
+  __TEXT.__objc_classname: 0x3f5
+  __TEXT.__objc_methtype: 0x1bda
+  __TEXT.__gcc_except_tab: 0x4980
+  __TEXT.__objc_methname: 0xae4f
   __TEXT.__dlopen_cstrs: 0x62
   __TEXT.__swift5_typeref: 0x9ee
   __TEXT.__swift5_fieldmd: 0x490

   __TEXT.__swift_as_ret: 0x24
   __TEXT.__swift_as_cont: 0x3c
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__unwind_info: 0x1ab0
+  __TEXT.__unwind_info: 0x1b70
   __TEXT.__eh_frame: 0x10a0
-  __DATA_CONST.__const: 0x2920
-  __DATA_CONST.__cfstring: 0x2200
+  __DATA_CONST.__const: 0x2980
+  __DATA_CONST.__cfstring: 0x2320
   __DATA_CONST.__objc_classlist: 0xa0
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x48
-  __DATA_CONST.__objc_arraydata: 0x80
-  __DATA_CONST.__objc_arrayobj: 0x48
   __DATA_CONST.__objc_intobj: 0xd8
-  __DATA_CONST.__auth_got: 0x1150
-  __DATA_CONST.__got: 0x8c8
+  __DATA_CONST.__objc_arraydata: 0x88
+  __DATA_CONST.__objc_arrayobj: 0x48
+  __DATA_CONST.__auth_got: 0x1168
+  __DATA_CONST.__got: 0x8e8
   __DATA_CONST.__auth_ptr: 0x2b8
-  __DATA.__objc_const: 0x3668
-  __DATA.__objc_selrefs: 0x2750
-  __DATA.__objc_ivar: 0x2f4
+  __DATA.__objc_const: 0x3758
+  __DATA.__objc_selrefs: 0x29c8
+  __DATA.__objc_ivar: 0x30c
   __DATA.__objc_data: 0x8c0
-  __DATA.__data: 0x1378
+  __DATA.__data: 0x13e8
   __DATA.__bss: 0xec8
   __DATA.__common: 0x38
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth

   - /System/Library/PrivateFrameworks/AccessorySetupKitCore.framework/AccessorySetupKitCore
   - /System/Library/PrivateFrameworks/AppConduit.framework/AppConduit
   - /System/Library/PrivateFrameworks/ApplePushService.framework/ApplePushService
+  - /System/Library/PrivateFrameworks/BackgroundSystemTasks.framework/BackgroundSystemTasks
   - /System/Library/PrivateFrameworks/CoreUtils.framework/CoreUtils
   - /System/Library/PrivateFrameworks/CoreWiFi.framework/CoreWiFi
   - /System/Library/PrivateFrameworks/DANECPWrapper.framework/DANECPWrapper

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 4CD708D7-301F-3E85-A189-037BEE4C0B12
-  Functions: 2520
-  Symbols:   914
-  CStrings:  3973
+  UUID: 9317AB12-5740-33DA-9288-19EF69C59A4D
+  Functions: 2595
+  Symbols:   921
+  CStrings:  4216
 
Symbols:
+ _DAExtensionCapabilityFlagsEligible
+ _DAExtensionCapabilityFlagsToTCCStrings
+ _OBJC_CLASS_$_BGNonRepeatingSystemTaskRequest
+ _OBJC_CLASS_$_BGSystemTaskScheduler
+ _OBJC_CLASS_$_DAExtensionEventEligibility
+ _OBJC_CLASS_$_NSMutableString
+ _OBJC_CLASS_$_NSSet
+ _SipHash
- _OBJC_CLASS_$_NSMutableOrderedSet
CStrings:
+ " %@"
+ " (%@)"
+ " (%@:%d)"
+ "### Activate failed, unknown type: %@"
+ "### Asserted %@ refused, '%@' is not paired with LE Secure Connections"
+ "### Device's app info not found: %@, %@"
+ "### Failed to start %@ extension for %@"
+ "### GetDevices: app access entry for '%@' on %@ unusable (appInfo %@, bundleID %@): %@"
+ "### GetDevices: devices directory unreadable at %@: %@"
+ "### GetEligibleCapabilityFlags failed: %@, from %@"
+ "### MigrateAppAccess %@ -> %@ finished, migrated %lu device(s)"
+ "### MigrateAppAccess %@ -> %@, %lu candidate device(s)"
+ "### MigrateAppAccess %@ already has access to %@, re-checking services"
+ "### MigrateAppAccess %@ declares no accessory support, reserving %lu device(s) for it"
+ "### MigrateAppAccess %@ still marked for migration: %@ has no access to %@, so removing %@ could unpair it"
+ "### MigrateAppAccess authorized %@ on %@ for %@, inherited %@, wifiAwarePairingID %llu"
+ "### MigrateAppAccess clearing the migration marker on %@ for %@ failed: %@"
+ "### MigrateAppAccess create reply failed"
+ "### MigrateAppAccess failed: %@ from %@"
+ "### MigrateAppAccess finished migrating %@ on %@%s"
+ "### MigrateAppAccess marked %@ on %@ for migration to %@"
+ "### MigrateAppAccess marking %@ on %@ for migration to %@ failed: %@"
+ "### MigrateAppAccess moved per-app service '%@' %@ -> %@ on %@"
+ "### MigrateAppAccess retagged service '%@' %@ -> %@ on %@"
+ "### MigrateAppAccess rollback of Wi-Fi Aware authorization failed: %@"
+ "### MigrateAppAccess skip %@, %@ holds no transport to migrate"
+ "### MigrateAppAccess skip %@, state %@ is still mid-setup, will retry later"
+ "### MigrateAppAccess skip service '%@' on %@, no authorization"
+ "### MigrateAppAccess skip, no access info for %@ on %@"
+ "### No %@ instance for CapFl %@ (%lu running)"
+ "### No extension point definition for %@ extension"
+ "### RemoveAppsAccess: removing %@ for '%@' failed: %@"
+ "### RemovedDevice: failed to delete messages for '%@': %@"
+ "### RequestFeatureAuthorization create reply failed"
+ "### RequestFeatureAuthorization failed: %@ from %@"
+ "### ResolvePendingAppMigrations %@"
+ "### ResolvePendingAppMigrations %@ -> %@ failed, will try again later: %@"
+ "### ResolvePendingAppMigrations %@ -> %@ migrated %lu device(s)"
+ "### ResolvePendingAppMigrations get devices failed: %@"
+ "### ResolvePendingAppMigrations unfinished, keeping the access of %@"
+ "### Secure Connections check for '%@' failed: %@"
+ "### Skip adding extension session, '%@' has no authorized feature: %@"
+ "### UpdateAppsAccess: %@ inherited access from %@ and declares %@, so keeping it on %@"
+ "### UpdateAppsAccess: %@ now declares %@, which it inherited on %@"
+ "### UpdateAppsAccess: %@ taking over access inherited from %@ on %@, %@ now, %@ later"
+ "### Worker task %@ was not submitted, registered %s: %@"
+ "### init failed with nil dispatch queue"
+ "### removeAppsAccess %@ is mid-migration, keeping its access to %@"
+ "%@ extension '%@' invalidated: %@"
+ "'%@' does not implement %@"
+ "'%@' has no access to device '%@': %@"
+ "'%@' has no accessory '%@' to enroll"
+ "'%@' has no authorized feature on device '%@'"
+ "'%@' is not granted %@ on device '%@'"
+ "'%@' may not enroll '%@'"
+ "+[DAExtensionCoordinator extensionIdentityForType:bundleID:capabilityFlags:error:]"
+ "+[DAExtensionCoordinator extensionIdentityForType:bundleID:capabilityFlags:error:]_block_invoke"
+ "+[DAExtensionCoordinator validateCapabilityID:capabilityFlag:error:]_block_invoke"
+ ", source app gone so its record was dropped"
+ "-[DABluetoothPairingManager _addNewTask:completion:bluetoothOp:pairCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:classicOnly:launchedWithProximityPairing:]"
+ "-[DABluetoothPairingManager persistBluetoothDevice:pairingRequired:pairWithCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:pairClassicOnly:launchedWithProximityPairing:completion:]"
+ "-[DADaemonServer _activate]_block_invoke_11"
+ "-[DADaemonServer _activate]_block_invoke_5"
+ "-[DADaemonServer _authorizedExtensionBundleIDsForDevice:]"
+ "-[DADaemonServer _eligibilityDomainChanged]"
+ "-[DADaemonServer _handleExtensionSessionCommandRuntime:appID:error:]"
+ "-[DADaemonServer _handleExtensionSessionCommandRuntime:appID:error:]_block_invoke"
+ "-[DADaemonServer _isSecureConnectionsPairedDevice:bundleID:]"
+ "-[DADaemonServer _moveWiFiProfileForDevice:fromBundleID:toBundleID:]"
+ "-[DADaemonServer _reportRemovedDevice:appID:discovery:]_block_invoke"
+ "-[DADaemonServer _saveDeviceAppAccessInfo:device:accessoryOptionsCap:error:]"
+ "-[DADaemonServer _updateAssertedFlagsForDaemonSession:]"
+ "-[DADaemonServer extensionSessionExecuteCommand:appID:error:]_block_invoke"
+ "-[DADaemonServer getDevicesWithFlags:appID:error:]_block_invoke_2"
+ "-[DADaemonServer setUpTCCNotificationForService:]_block_invoke_2"
+ "-[DADaemonServer updateAppAccessInfo:accessoryDevice:removalType:accessoryOptionsCap:error:]"
+ "-[DADaemonServer updateAppAccessInfo:accessoryDevice:removalType:accessoryOptionsCap:error:]_block_invoke"
+ "-[DADaemonServer(AppMigration) _clearPendingMigrationForDevice:fromBundleID:]"
+ "-[DADaemonServer(AppMigration) _markPendingMigrationForDevices:fromBundleID:toBundleID:error:]"
+ "-[DADaemonServer(AppMigration) _migrateAccessoryServiceInfosForDevice:fromBundleID:toBundleID:error:]"
+ "-[DADaemonServer(AppMigration) _migrateAppAccessForDevice:fromBundleID:toBundleID:destinationOptions:outMigrated:error:]"
+ "-[DADaemonServer(AppMigration) _pendingAppMigrationPairs]"
+ "-[DADaemonServer(AppMigration) migrateAppAccessFromBundleID:toBundleID:migratedCount:error:]"
+ "-[DADaemonServer(AppMigration) resolvePendingAppMigrations]"
+ "-[DADaemonXPCConnection _xpcGetEligibleCapabilityFlags:]"
+ "-[DADaemonXPCConnection _xpcGetEligibleCapabilityFlags:]_block_invoke"
+ "-[DADaemonXPCConnection _xpcMigrateAppAccess:]"
+ "-[DADaemonXPCConnection _xpcMigrateAppAccess:]_block_invoke"
+ "-[DADaemonXPCConnection _xpcRequestFeatureAuthorization:]"
+ "-[DADaemonXPCConnection _xpcRequestFeatureAuthorization:]_block_invoke"
+ "-[DAExtensionCoordinator _activateExtension:capabilityFlags:assertedFlags:]"
+ "-[DAExtensionCoordinator _executeCommandRuntimeAssertion:error:]"
+ "-[DAExtensionCoordinator _extensionEnsureStopped:reason:]"
+ "-[DAExtensionCoordinator _extensionInvalidated:]"
+ "-[DAExtensionCoordinator _extensionWithType:capabilityFlags:]"
+ "-[DAExtensionCoordinator _handleEventLifecycle:]"
+ "-[DAExtensionCoordinator _recomputeCapabilityFlags]"
+ "-[DAExtensionCoordinator _updateAssertedFlags:]"
+ "-[DAExtensionCoordinator _workerTaskExpired:flag:]"
+ "-[DAExtensionCoordinator _workerTaskFinish:]"
+ "-[DAExtensionCoordinator _workerTaskIdentifier:]"
+ "-[DAExtensionCoordinator _workerTaskLaunched:flag:]"
+ "-[DAExtensionCoordinator _workerTaskSubmit:]"
+ "-[DAExtensionCoordinator initWithDevice:bundleID:dispatchQueue:]"
+ "<all>"
+ "@32@0:8q16@24"
+ "@32@0:8q16Q24"
+ "@48@0:8@16@24Q32^@40"
+ "@48@0:8q16@24^Q32^@40"
+ "AccessoryGPUWorker"
+ "AccessoryTransportExtension"
+ "AccessoryWorker"
+ "Activate: %@, AccessLevel %d, AppID %@, ParentAppID %@"
+ "Added daemon session for '%@': %@"
+ "AppMigration"
+ "AsrtFl %@"
+ "AssertedFlags: %@ -> %@"
+ "Authorize Wi-Fi Aware for %@ on %@ failed"
+ "B48@0:8@16@24^Q32^@40"
+ "B56@0:8@16@24q32Q40^@48"
+ "B64@0:8@16@24@32Q40^B48^@56"
+ "CPU"
+ "Capability %@ ended, %lu still running: %@"
+ "DAAppMigration"
+ "DataDeliverySuccess: %@ untracked, deleting anyway"
+ "Device '%@' has authorized extension features for %@"
+ "Device '%@' has no authorized feature"
+ "Device services changed: %@"
+ "ElFl %@"
+ "ElgF"
+ "Eligibility changed: %@, ElFl %@"
+ "EligibleFlags: %@ -> %@"
+ "EnsureStopped: %@, Reason %@"
+ "ExecuteCommand: %@, from %@"
+ "Extension should run %s: Type %@, Connection %@, KED %s, CapFl %@, EnFl %@, AsrtFl %@, ElFl %@"
+ "ExtensionSessionRuntimeAssertion: '%@' resolved to app '%@'"
+ "FlushPending: transport %@ has not started its session, deferring message '%@'"
+ "Found extension point: %@"
+ "GPU"
+ "GetDevices: %lu device record(s) on disk, %lu with app access, %lu with services"
+ "GetDevices: %lu of %lu device record(s) matched flags %@ for '%@'"
+ "GetDevices: DvF %@, AppID '%@'"
+ "GetDevices: app access for '%@' holds %lu device(s) %@, from %@"
+ "GetDevices: no accessory services directory at %@: %@"
+ "GetDevices: services for %@ hold no '%@' dictionary"
+ "GetDevices: services for %@ unreadable at %@"
+ "GetDevices: skipping %@, flags %@ do not match query %@"
+ "GetDevices: stored device unreadable, returning the coordinator's copy: %@"
+ "GetEligibleCapabilityFlags: %@ -> %@, from %@"
+ "Internal build with prefs TestExtensionBundleID '%@', overriding access level for %@: %d -> %d"
+ "Marking %@ for migration failed"
+ "MgAA"
+ "MigrateAppAccess: %@ -> %@, from %@"
+ "NULL"
+ "No TCC service for %@"
+ "No authorized extension feature, device not found: %@"
+ "No destination bundle ID"
+ "No device identifier"
+ "No source bundle ID"
+ "RemovedDevice: deleted all messages for '%@'"
+ "RequestFeatureAuthorization: %@ for '%@' on %@, level %tu, from %@"
+ "Resolved capabilities for '%@': %@"
+ "RqFA"
+ "Runnable %@, resuming TransportBluetooth so it can open a feature session: %@"
+ "RuntimeAssertion: starting %@: CapFl %@"
+ "Skipped invalid capability ID: %@"
+ "T@\"NSString\",R,C,N,V_prefTestExtensionBundleID"
+ "TB,N,V_launchedWithProximityPairing"
+ "TB,N,V_mayHavePendingAppMigrations"
+ "TCC authorization updated previous: %lu, current: %lu for deviceID:%@ service:%@ app:%@"
+ "Worker task %@ cancelled"
+ "Worker task %@ completed"
+ "Worker task %@ expired, dasd suspended %@"
+ "Worker task %@ launched"
+ "Worker task %@ launched after release, completing"
+ "Worker task %@ left by a previous launch, cancelled"
+ "Worker task %@ submitted %s"
+ "Worker task hashes: BundleID '%@' -> %016llx, DeviceID '%@' -> %016llx"
+ "[WiFi] failed to move profile = '%@' from '%@' to '%@' error = '%@'"
+ "[WiFi] moved profile = '%@' from '%@' to '%@'"
+ "_activateExtension:capabilityFlags:assertedFlags:"
+ "_addNewTask:completion:bluetoothOp:pairCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:classicOnly:launchedWithProximityPairing:"
+ "_appAccessInfoFilenameForBundleID:"
+ "_assertedFlags"
+ "_authorizedExtensionBundleIDsForDevice:"
+ "_clearPendingMigrationForDevice:fromBundleID:"
+ "_daemonExtensionSessions"
+ "_daemonExtensionsMap"
+ "_eligibilityDomainChanged"
+ "_eligibilityDomainChangedNotifyToken"
+ "_eligibleCapabilityFlags"
+ "_eligibleFlags"
+ "_extensionArray"
+ "_extensionEnsureStopped:reason:"
+ "_extensionInvalidated:"
+ "_extensionWithType:capabilityFlags:"
+ "_extensionWithType:sandboxName:"
+ "_extensionsWithType:"
+ "_handleExtensionSessionCommandRuntime:appID:error:"
+ "_isSecureConnectionsPairedDevice:bundleID:"
+ "_launchedWithProximityPairing"
+ "_markPendingMigrationForDevices:fromBundleID:toBundleID:error:"
+ "_mayHavePendingAppMigrations"
+ "_migrateAccessoryServiceInfosForDevice:fromBundleID:toBundleID:error:"
+ "_migrateAppAccessForDevice:fromBundleID:toBundleID:destinationOptions:outMigrated:error:"
+ "_moveWiFiProfileForDevice:fromBundleID:toBundleID:"
+ "_pendingAppMigrationPairs"
+ "_recomputeCapabilityFlags"
+ "_removeExtension:"
+ "_runnableAssertedFlags"
+ "_saveDeviceAppAccessInfo:device:accessoryOptionsCap:error:"
+ "_stopReasonForCapabilityFlags:"
+ "_updateAssertedFlags:"
+ "_updateAssertedFlagsForDaemonSession:"
+ "_workerTaskExpired:flag:"
+ "_workerTaskFinish:"
+ "_workerTaskIdentifier:"
+ "_workerTaskLaunched:flag:"
+ "_workerTaskMap"
+ "_workerTaskSubmit:"
+ "_xpcGetEligibleCapabilityFlags:"
+ "_xpcMigrateAppAccess:"
+ "_xpcRequestFeatureAuthorization:"
+ "accessoryServicesMapForBundleID:"
+ "appServices"
+ "appServicesInternalMap"
+ "appendFormat:"
+ "auL"
+ "cancelTaskRequestWithIdentifier:error:"
+ "capability %@ is enrolled but not running, dropping event: %@"
+ "capability %@ is not enrolled, dropping event: %@"
+ "clientPID"
+ "com.apple.deviceaccessd.%@.%016llx.%016llx"
+ "com.apple.os-eligibility-domain.change"
+ "compare:"
+ "dasd declined %@"
+ "dasd stopped %@"
+ "deregisterTaskWithIdentifier:"
+ "eligibleFlags"
+ "exElF"
+ "extensionFlags"
+ "extensionIdentityForType:bundleID:capabilityFlags:error:"
+ "extensionPointCapabilities"
+ "extensionPointForType:"
+ "extensionSessionExecuteCommand:appID:error:"
+ "extensionWithBundleID:"
+ "extensionsWithType:"
+ "global session requires private entitlement: Session AppID '%@', AppID '%@', ParentAppID '%@'"
+ "inheritedAccessoryOptions"
+ "initWithBundleIdentifier:error:"
+ "initWithCapacity:"
+ "initWithDevice:bundleID:dispatchQueue:"
+ "initWithName:authorizationLevel:bundleID:deviceID:"
+ "invalid feature requested: %@"
+ "isListeningForEvent:"
+ "launchedWithProximityPairing"
+ "launchedWithProximityPairing %d"
+ "loadPersistentServices:authorizations:"
+ "mayHavePendingAppMigrations"
+ "mgCnt"
+ "mgDst"
+ "mgSrc"
+ "migrateAppAccessFromBundleID:toBundleID:migratedCount:error:"
+ "missing capability ID"
+ "missing capability flags"
+ "missing extension with type %@, CapFl %@: %@"
+ "missing out flag"
+ "no bundle ID for %@"
+ "no bundle ID: %@"
+ "no capability declared for sessionID '%@': %@"
+ "normalizedPersistentServices:"
+ "not eligible: %@"
+ "not permitted to activate session for '%@': AppID '%@', ParentAppID '%@'"
+ "not permitted to command: no app identity, AppID '%@', ParentAppID '%@'"
+ "only one capability may be requested at a time, received %@"
+ "pendingMigrationToBundleID"
+ "persistBluetoothDevice:pairingRequired:pairWithCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:pairClassicOnly:launchedWithProximityPairing:completion:"
+ "prefTestExtensionBundleID"
+ "process not entitled for migration"
+ "registerForTaskWithIdentifier:usingQueue:launchHandler:"
+ "resolvePendingAppMigrations"
+ "runnableFlags"
+ "sandboxProfileName"
+ "scopedToBundleID:"
+ "sessionStarted"
+ "setAppServicesInternalMap:"
+ "setEligibleFlags:"
+ "setEncodeAppServices:"
+ "setEnrolledFlags:assertedFlags:"
+ "setExpirationHandler:"
+ "setExtensionFlags:"
+ "setExtensionPoint:"
+ "setInheritedAccessoryOptions:"
+ "setLaunchedWithProximityPairing:"
+ "setMayHavePendingAppMigrations:"
+ "setPendingMigrationTime:"
+ "setPendingMigrationToBundleID:"
+ "setPriority:"
+ "setRelatedApplications:"
+ "setResources:"
+ "setSandboxProfileName:"
+ "setStateRestorationID:"
+ "setTaskCompleted"
+ "setUnclaimedMigrationFromBundleID:"
+ "setWithObject:"
+ "sharedScheduler"
+ "sortedArrayUsingSelector:"
+ "submitTaskRequest:error:"
+ "unclaimedMigrationFromBundleID"
+ "unsignedLongLongValue"
+ "updateAppAccessInfo:accessoryDevice:removalType:accessoryOptionsCap:error:"
+ "updateAssertedFlags:"
+ "v16@?0@\"BGSystemTask\"8"
+ "v32@?0@\"NSNumber\"8@\"NSMutableDictionary\"16^B24"
+ "v40@0:8@16@24^@32"
+ "v40@0:8@16Q24Q32"
+ "v72@0:8@16B24B28@32@40B48B52B56B60@?64"
+ "v76@0:8@16@?24q32B40@44@52B60B64B68B72"
+ "validateCapabilityID:capabilityFlag:error:"
- "### Failed to delete messages for device '%@': %@"
- "### Failed to start %@ extension, init returned nil"
- "### Skip adding extension session with no authorized feature: %@"
- "%@ (%@:%d)"
- "%@ extension invalidated: %@"
- "-[DABluetoothPairingManager _addNewTask:completion:bluetoothOp:pairCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:classicOnly:]"
- "-[DABluetoothPairingManager persistBluetoothDevice:pairingRequired:pairWithCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:pairClassicOnly:completion:]"
- "-[DADaemonServer _activate]_block_invoke_3"
- "-[DADaemonServer _activate]_block_invoke_9"
- "-[DADaemonServer _deviceHasAuthorizedExtensionFeature:bundleID:]"
- "-[DADaemonServer _deviceHasAuthorizedExtensionFeature:bundleID:]_block_invoke_2"
- "-[DADaemonServer _handleExtensionSessionCommandRuntime:error:]"
- "-[DADaemonServer _handleExtensionSessionCommandRuntime:error:]_block_invoke"
- "-[DADaemonServer _saveDeviceAppAccessInfo:device:error:]"
- "-[DADaemonServer extensionSessionExecuteCommand:error:]_block_invoke"
- "-[DADaemonServer getDevicesWithFlags:appID:error:]_block_invoke_4"
- "-[DADaemonServer updateAppAccessInfo:accessoryDevice:removalType:error:]"
- "-[DADaemonServer updateAppAccessInfo:accessoryDevice:removalType:error:]_block_invoke"
- "-[DAExtensionCoordinator _deleteMessagesForDevice:]_block_invoke"
- "-[DAExtensionCoordinator _executeCommandRuntimeAssertion:error:]_block_invoke_2"
- "-[DAExtensionCoordinator _extensionIdentityForType:]"
- "-[DAExtensionCoordinator _extensionIdentityForType:]_block_invoke"
- "-[DAExtensionCoordinator _extensionInvalidatedWithType:]"
- "-[DAExtensionCoordinator _validateCapabilityID:capabilityFlag:error:]_block_invoke"
- "-[DAExtensionCoordinator initWithDevice:bundleID:]"
- "Added daemon session: %@"
- "CheckAppSessionAccessSeconds: %f -> %f"
- "Deleted all messages for device: '%@'"
- "Device '%@' has authorized extension feature: %@, Level %lu"
- "ExecuteCommand: %@"
- "Extension should run %s: Type %@, Connection %@, KED %s, CapFl %@, EnFl %@"
- "FlushPending: transport %@ not yet running (state %d), deferring message '%@'"
- "No authorized extension feature, missing access info: %@"
- "No authorized extension feature, missing bundle identifier: %@"
- "No authorized extension feature, missing services: %@"
- "No authorized extension feature, not authorized (info): %@"
- "No authorized extension feature, not authorized (service): %@"
- "Skip event reporting, configuration is not listening for data events %@: %@"
- "Skip event reporting, configuration is not listening for lifecycle events %@: %@"
- "Skip event reporting, configuration is not listening for this capability %@: %@"
- "Skip reporting to session, extension is not running: %@"
- "Skip reporting to session, no extension exists for %@"
- "[ServiceInfo Decoding Error] %@"
- "_addNewTask:completion:bluetoothOp:pairCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:classicOnly:"
- "_deviceHasAuthorizedExtensionFeature:bundleID:"
- "_extensionEnsureStoppedWithType:"
- "_extensionInvalidatedWithType:"
- "_extensionSessionMap"
- "_handleExtensionSessionCommandRuntime:error:"
- "_prefCheckAppSessionAccessSeconds"
- "_removeExtensionWithType:"
- "_saveDeviceAppAccessInfo:device:error:"
- "_validateCapabilityID:capabilityFlag:error:"
- "checkAppSessionAccessSeconds"
- "endTime"
- "extensionInvalidatedWithType:"
- "extensionSessionExecuteCommand:error:"
- "extensionWithType:"
- "getExtensionPidByType:"
- "i24@0:8q16"
- "initWithDevice:bundleID:"
- "initWithPersistentDictionaryRepresentation:deviceID:error:"
- "missing capability ID: %@"
- "missing extension with type %@: %@"
- "missing out flag: %@"
- "no capability with sessionID for event: %@"
- "persistBluetoothDevice:pairingRequired:pairWithCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:pairClassicOnly:completion:"
- "setCapabilityFlag:"
- "setEndTime:"
- "setEnrolledFlags:"
- "unable to get extension with type: %@, %@"
- "v16@?0q8"
- "v32@?0@\"NSString\"8@\"DADaemonExtensionSession\"16^B24"
- "v32@?0@\"NSString\"8@\"DAExtension\"16^B24"
- "v68@0:8@16B24B28@32@40B48B52B56@?60"
- "v72@0:8@16@?24q32B40@44@52B60B64B68"
```
