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
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-2701.6.0.0.0
-  __TEXT.__text: 0x9616c
-  __TEXT.__auth_stubs: 0x2280
-  __TEXT.__objc_stubs: 0x83a0
-  __TEXT.__objc_methlist: 0x2810
-  __TEXT.__const: 0x1c88
-  __TEXT.__cstring: 0x16154
+2702.8.1.1.0
+  __TEXT.__text: 0x9bbdc
+  __TEXT.__auth_stubs: 0x22b0
+  __TEXT.__objc_stubs: 0x8960
+  __TEXT.__objc_methlist: 0x2920
+  __TEXT.__const: 0x1d78
+  __TEXT.__cstring: 0x16f64
   __TEXT.__objc_classname: 0x3f5
-  __TEXT.__objc_methtype: 0x1b9a
-  __TEXT.__gcc_except_tab: 0x432c
-  __TEXT.__objc_methname: 0xa8a4
+  __TEXT.__objc_methtype: 0x1bda
+  __TEXT.__gcc_except_tab: 0x4980
+  __TEXT.__objc_methname: 0xae9f
   __TEXT.__dlopen_cstrs: 0x62
   __TEXT.__swift5_typeref: 0x9ee
   __TEXT.__swift5_fieldmd: 0x490

   __TEXT.__swift_as_ret: 0x24
   __TEXT.__swift_as_cont: 0x3c
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__unwind_info: 0x1b10
+  __TEXT.__unwind_info: 0x1b70
   __TEXT.__eh_frame: 0x10a0
-  __DATA_CONST.__const: 0x29c0
-  __DATA_CONST.__cfstring: 0x2240
+  __DATA_CONST.__const: 0x2980
+  __DATA_CONST.__cfstring: 0x2340
   __DATA_CONST.__objc_classlist: 0xa0
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x48
-  __DATA_CONST.__objc_arraydata: 0x80
+  __DATA_CONST.__objc_intobj: 0xd8
+  __DATA_CONST.__objc_arraydata: 0x88
   __DATA_CONST.__objc_arrayobj: 0x48
-  __DATA_CONST.__objc_intobj: 0xc0
-  __DATA_CONST.__auth_got: 0x1150
-  __DATA_CONST.__got: 0x8d0
+  __DATA_CONST.__auth_got: 0x1168
+  __DATA_CONST.__got: 0x8e8
   __DATA_CONST.__auth_ptr: 0x2b8
-  __DATA.__objc_const: 0x3698
-  __DATA.__objc_selrefs: 0x2868
-  __DATA.__objc_ivar: 0x2f8
+  __DATA.__objc_const: 0x3778
+  __DATA.__objc_selrefs: 0x29d8
+  __DATA.__objc_ivar: 0x310
   __DATA.__objc_data: 0x8c0
   __DATA.__data: 0x13e8
   __DATA.__bss: 0xec8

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
-  Functions: 2557
-  Symbols:   915
-  CStrings:  4079
+  Functions: 2595
+  Symbols:   921
+  CStrings:  4221
 
Symbols:
+ _DAExtensionCapabilityFlagsEligible
+ _DAExtensionCapabilityFlagsToTCCStrings
+ _OBJC_CLASS_$_BGNonRepeatingSystemTaskRequest
+ _OBJC_CLASS_$_BGSystemTaskScheduler
+ _OBJC_CLASS_$_DAExtensionEventEligibility
+ _SipHash
CStrings:
+ "### Asserted %@ refused, '%@' is not paired with LE Secure Connections"
+ "### Device's app info not found: %@, %@"
+ "### GetDevices: app access entry for '%@' on %@ unusable (appInfo %@, bundleID %@): %@"
+ "### GetDevices: devices directory unreadable at %@: %@"
+ "### GetEligibleCapabilityFlags failed: %@, from %@"
+ "### MigrateAppAccess moved per-app service '%@' %@ -> %@ on %@"
+ "### RemoveAppsAccess: removing %@ for '%@' failed: %@"
+ "### RemovedDevice: failed to delete messages for '%@': %@"
+ "### RequestFeatureAuthorization create reply failed"
+ "### RequestFeatureAuthorization failed: %@ from %@"
+ "### Secure Connections check for '%@' failed: %@"
+ "### Skip adding extension session, '%@' has no authorized feature: %@"
+ "### Worker task %@ was not submitted, registered %s: %@"
+ "'%@' does not implement %@"
+ "'%@' has no access to device '%@': %@"
+ "'%@' has no accessory '%@' to enroll"
+ "'%@' has no authorized feature on device '%@'"
+ "'%@' is not granted %@ on device '%@'"
+ "'%@' may not enroll '%@'"
+ "+[DAExtensionCoordinator extensionIdentityForType:bundleID:capabilityFlags:error:]"
+ "+[DAExtensionCoordinator extensionIdentityForType:bundleID:capabilityFlags:error:]_block_invoke"
+ "+[DAExtensionCoordinator validateCapabilityID:capabilityFlag:error:]_block_invoke"
+ "-[DABluetoothPairingManager _addNewTask:completion:bluetoothOp:pairCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:classicOnly:launchedWithProximityPairing:]"
+ "-[DABluetoothPairingManager persistBluetoothDevice:pairingRequired:pairWithCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:pairClassicOnly:launchedWithProximityPairing:completion:]"
+ "-[DADaemonServer _activate]_block_invoke_11"
+ "-[DADaemonServer _activate]_block_invoke_5"
+ "-[DADaemonServer _authorizedExtensionBundleIDsForDevice:]"
+ "-[DADaemonServer _eligibilityDomainChanged]"
+ "-[DADaemonServer _handleExtensionSessionCommandRuntime:appID:error:]"
+ "-[DADaemonServer _handleExtensionSessionCommandRuntime:appID:error:]_block_invoke"
+ "-[DADaemonServer _isSecureConnectionsPairedDevice:bundleID:]"
+ "-[DADaemonServer _reportRemovedDevice:appID:discovery:]_block_invoke"
+ "-[DADaemonServer _updateAssertedFlagsForDaemonSession:]"
+ "-[DADaemonServer extensionSessionExecuteCommand:appID:error:]_block_invoke"
+ "-[DADaemonServer getDevicesWithFlags:appID:error:]_block_invoke_2"
+ "-[DADaemonServer setUpTCCNotificationForService:]_block_invoke_2"
+ "-[DADaemonXPCConnection _xpcGetEligibleCapabilityFlags:]"
+ "-[DADaemonXPCConnection _xpcGetEligibleCapabilityFlags:]_block_invoke"
+ "-[DADaemonXPCConnection _xpcRequestFeatureAuthorization:]"
+ "-[DADaemonXPCConnection _xpcRequestFeatureAuthorization:]_block_invoke"
+ "-[DAExtensionCoordinator _activateExtension:capabilityFlags:assertedFlags:]"
+ "-[DAExtensionCoordinator _extensionEnsureStopped:reason:]"
+ "-[DAExtensionCoordinator _recomputeCapabilityFlags]"
+ "-[DAExtensionCoordinator _updateAssertedFlags:]"
+ "-[DAExtensionCoordinator _workerTaskExpired:flag:]"
+ "-[DAExtensionCoordinator _workerTaskFinish:]"
+ "-[DAExtensionCoordinator _workerTaskIdentifier:]"
+ "-[DAExtensionCoordinator _workerTaskLaunched:flag:]"
+ "-[DAExtensionCoordinator _workerTaskSubmit:]"
+ "<all>"
+ "@48@0:8q16@24^Q32^@40"
+ "AccessoryGPUWorker"
+ "AccessoryTransportExtension"
+ "AccessoryWorker"
+ "Activate: %@, AccessLevel %d, AppID %@, ParentAppID %@"
+ "Added daemon session for '%@': %@"
+ "AsrtFl %@"
+ "AssertedFlags: %@ -> %@"
+ "CPU"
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
+ "NULL"
+ "No TCC service for %@"
+ "No authorized extension feature, device not found: %@"
+ "No device identifier"
+ "RemovedDevice: deleted all messages for '%@'"
+ "RequestFeatureAuthorization: %@ for '%@' on %@, level %tu, from %@"
+ "Resolved capabilities for '%@': %@"
+ "RqFA"
+ "Runnable %@, resuming TransportBluetooth so it can open a feature session: %@"
+ "Skipped invalid capability ID: %@"
+ "T@\"NSString\",R,C,N,V_prefTestExtensionBundleID"
+ "TB,N,V_launchedWithProximityPairing"
+ "TCC authorization updated previous: %lu, current: %lu for deviceID:%@ service:%@ app:%@"
+ "Worker task %@ cancelled"
+ "Worker task %@ completed"
+ "Worker task %@ expired, dasd suspended %@"
+ "Worker task %@ launched"
+ "Worker task %@ launched after release, completing"
+ "Worker task %@ left by a previous launch, cancelled"
+ "Worker task %@ submitted %s"
+ "Worker task hashes: BundleID '%@' -> %016llx, DeviceID '%@' -> %016llx"
+ "_activateExtension:capabilityFlags:assertedFlags:"
+ "_addNewTask:completion:bluetoothOp:pairCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:classicOnly:launchedWithProximityPairing:"
+ "_assertedFlags"
+ "_authorizedExtensionBundleIDsForDevice:"
+ "_daemonExtensionSessions"
+ "_daemonExtensionsMap"
+ "_eligibilityDomainChanged"
+ "_eligibilityDomainChangedNotifyToken"
+ "_eligibleCapabilityFlags"
+ "_eligibleFlags"
+ "_extensionEnsureStopped:reason:"
+ "_handleExtensionSessionCommandRuntime:appID:error:"
+ "_isSecureConnectionsPairedDevice:bundleID:"
+ "_launchedWithProximityPairing"
+ "_recomputeCapabilityFlags"
+ "_runnableAssertedFlags"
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
+ "_xpcRequestFeatureAuthorization:"
+ "accessoryServicesMapForBundleID:"
+ "appServices"
+ "appServicesInternalMap"
+ "auL"
+ "cancelTaskRequestWithIdentifier:error:"
+ "clientPID"
+ "com.apple.deviceaccessd.%@.%016llx.%016llx"
+ "com.apple.os-eligibility-domain.change"
+ "compare:"
+ "dasd declined %@"
+ "dasd stopped %@"
+ "deregisterTaskWithIdentifier:"
+ "eligibleFlags"
+ "exElF"
+ "extensionIdentityForType:bundleID:capabilityFlags:error:"
+ "extensionSessionExecuteCommand:appID:error:"
+ "extensionWithBundleID:"
+ "global session requires private entitlement: Session AppID '%@', AppID '%@', ParentAppID '%@'"
+ "initWithBundleIdentifier:error:"
+ "initWithCapacity:"
+ "invalid feature requested: %@"
+ "isListeningForEvent:"
+ "launchedWithProximityPairing"
+ "launchedWithProximityPairing %d"
+ "loadPersistentServices:authorizations:"
+ "missing capability ID"
+ "missing capability flags"
+ "missing out flag"
+ "no bundle ID for %@"
+ "no bundle ID: %@"
+ "normalizedPersistentServices:"
+ "not eligible: %@"
+ "not permitted to activate session for '%@': AppID '%@', ParentAppID '%@'"
+ "not permitted to command: no app identity, AppID '%@', ParentAppID '%@'"
+ "only one capability may be requested at a time, received %@"
+ "persistBluetoothDevice:pairingRequired:pairWithCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:pairClassicOnly:launchedWithProximityPairing:completion:"
+ "prefTestExtensionBundleID"
+ "registerForTaskWithIdentifier:usingQueue:launchHandler:"
+ "runnableFlags"
+ "scopedToBundleID:"
+ "setAppServicesInternalMap:"
+ "setEligibleFlags:"
+ "setEncodeAppServices:"
+ "setEnrolledFlags:assertedFlags:"
+ "setExpirationHandler:"
+ "setLaunchedWithProximityPairing:"
+ "setPriority:"
+ "setRelatedApplications:"
+ "setResources:"
+ "setTaskCompleted"
+ "sharedScheduler"
+ "sortedArrayUsingSelector:"
+ "submitTaskRequest:error:"
+ "updateAssertedFlags:"
+ "v16@?0@\"BGSystemTask\"8"
+ "v40@0:8@16@24^@32"
+ "v40@0:8@16Q24Q32"
+ "v72@0:8@16B24B28@32@40B48B52B56B60@?64"
+ "v76@0:8@16@?24q32B40@44@52B60B64B68B72"
+ "validateCapabilityID:capabilityFlag:error:"
- "### Failed to delete messages for device '%@': %@"
- "### Skip adding extension session with no authorized feature: %@"
- "-[DABluetoothPairingManager _addNewTask:completion:bluetoothOp:pairCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:classicOnly:]"
- "-[DABluetoothPairingManager persistBluetoothDevice:pairingRequired:pairWithCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:pairClassicOnly:completion:]"
- "-[DADaemonServer _activate]_block_invoke_3"
- "-[DADaemonServer _activate]_block_invoke_9"
- "-[DADaemonServer _deviceHasAuthorizedExtensionFeature:bundleID:]"
- "-[DADaemonServer _deviceHasAuthorizedExtensionFeature:bundleID:]_block_invoke_2"
- "-[DADaemonServer _handleExtensionSessionCommandRuntime:error:]"
- "-[DADaemonServer _handleExtensionSessionCommandRuntime:error:]_block_invoke"
- "-[DADaemonServer extensionSessionExecuteCommand:error:]_block_invoke"
- "-[DADaemonServer getDevicesWithFlags:appID:error:]_block_invoke_4"
- "-[DAExtensionCoordinator _activateExtension:capabilityFlags:]"
- "-[DAExtensionCoordinator _deleteMessagesForDevice:]_block_invoke"
- "-[DAExtensionCoordinator _extensionEnsureStopped:]"
- "-[DAExtensionCoordinator _extensionIdentityForType:]"
- "-[DAExtensionCoordinator _extensionIdentityForType:]_block_invoke"
- "-[DAExtensionCoordinator _validateCapabilityID:capabilityFlag:error:]_block_invoke"
- "Added daemon session: %@"
- "Deleted all messages for device: '%@'"
- "Device '%@' has authorized extension feature: %@, Level %lu"
- "EnsureStopped: %@"
- "ExecuteCommand: %@"
- "Extension should run %s: Type %@, Connection %@, KED %s, CapFl %@, EnFl %@"
- "No authorized extension feature, missing access info: %@"
- "No authorized extension feature, missing bundle identifier: %@"
- "No authorized extension feature, missing services: %@"
- "No authorized extension feature, not authorized (info): %@"
- "No authorized extension feature, not authorized (service): %@"
- "Skip event reporting, configuration is not listening for data events %@: %@"
- "Skip event reporting, configuration is not listening for lifecycle events %@: %@"
- "Skip event reporting, configuration is not listening for this capability %@: %@"
- "[ServiceInfo Decoding Error] %@"
- "_activateExtension:capabilityFlags:"
- "_addNewTask:completion:bluetoothOp:pairCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:classicOnly:"
- "_deviceHasAuthorizedExtensionFeature:bundleID:"
- "_extensionEnsureStopped:"
- "_extensionSessionMap"
- "_handleExtensionSessionCommandRuntime:error:"
- "_validateCapabilityID:capabilityFlag:error:"
- "extensionSessionExecuteCommand:error:"
- "initWithPersistentDictionaryRepresentation:deviceID:error:"
- "missing capability ID: %@"
- "missing out flag: %@"
- "persistBluetoothDevice:pairingRequired:pairWithCTKD:displayName:taskTimeout:appConfirmsAuth:supportsHID:pairClassicOnly:completion:"
- "setEnrolledFlags:"
- "v32@?0@\"NSString\"8@\"DADaemonExtensionSession\"16^B24"
- "v68@0:8@16B24B28@32@40B48B52B56@?60"
- "v72@0:8@16@?24q32B40@44@52B60B64B68"
```
