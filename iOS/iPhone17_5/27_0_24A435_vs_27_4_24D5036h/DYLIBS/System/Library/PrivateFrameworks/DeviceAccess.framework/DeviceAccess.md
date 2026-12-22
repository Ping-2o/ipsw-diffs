## DeviceAccess

> `/System/Library/PrivateFrameworks/DeviceAccess.framework/DeviceAccess`

```diff

-2700.34.0.0.0
-  __TEXT.__text: 0x54c00
-  __TEXT.__objc_methlist: 0x46e4
-  __TEXT.__const: 0x908
-  __TEXT.__cstring: 0xa223
-  __TEXT.__gcc_except_tab: 0x1330
+2703.1.0.0.0
+  __TEXT.__text: 0x5a0c4
+  __TEXT.__objc_methlist: 0x4ad4
+  __TEXT.__const: 0xbf8
+  __TEXT.__cstring: 0xacd3
+  __TEXT.__gcc_except_tab: 0x1360
   __TEXT.__constg_swiftt: 0x3b8
   __TEXT.__swift5_typeref: 0x25a
   __TEXT.__swift5_builtin: 0x3c

   __TEXT.__swift5_proto: 0x14
   __TEXT.__swift5_protos: 0x8
   __TEXT.__swift5_capture: 0x1c
-  __TEXT.__unwind_info: 0x1410
+  __TEXT.__unwind_info: 0x14c0
   __TEXT.__eh_frame: 0x4d0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xe80
-  __DATA_CONST.__objc_classlist: 0x1f0
+  __DATA_CONST.__const: 0xf78
+  __DATA_CONST.__objc_classlist: 0x208
   __DATA_CONST.__objc_catlist: 0x10
-  __DATA_CONST.__objc_protolist: 0x70
+  __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1fa8
+  __DATA_CONST.__objc_selrefs: 0x2180
   __DATA_CONST.__objc_protorefs: 0x38
-  __DATA_CONST.__objc_superrefs: 0x188
-  __DATA_CONST.__objc_arraydata: 0x48
-  __DATA_CONST.__got: 0x538
-  __AUTH_CONST.__const: 0x6d0
-  __AUTH_CONST.__cfstring: 0x3680
-  __AUTH_CONST.__objc_const: 0x8070
+  __DATA_CONST.__objc_superrefs: 0x198
+  __DATA_CONST.__objc_arraydata: 0x70
+  __DATA_CONST.__got: 0x550
+  __AUTH_CONST.__const: 0x6f0
+  __AUTH_CONST.__cfstring: 0x3a40
+  __AUTH_CONST.__objc_const: 0x8768
+  __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__objc_intobj: 0x90
-  __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0xc20
-  __AUTH.__objc_data: 0x98
+  __AUTH_CONST.__auth_got: 0xc30
+  __AUTH.__objc_data: 0x138
   __AUTH.__data: 0x90
-  __DATA.__objc_ivar: 0x71c
-  __DATA.__data: 0xc08
-  __DATA.__bss: 0x2f0
+  __DATA.__objc_ivar: 0x784
+  __DATA.__data: 0xc68
+  __DATA.__bss: 0x300
   __DATA.__common: 0x8
-  __DATA_DIRTY.__objc_data: 0x1298
+  __DATA_DIRTY.__objc_data: 0x12e8
   __DATA_DIRTY.__data: 0x270
   __DATA_DIRTY.__common: 0x8
   __DATA_DIRTY.__bss: 0x10

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: AAA15E26-EC62-3164-BD2F-2D85314C9017
-  Functions: 2302
-  Symbols:   3351
-  CStrings:  1519
+  UUID: 8DFF9E2E-F262-3574-8841-335F4D9BA4D7
+  Functions: 2422
+  Symbols:   3504
+  CStrings:  1604
 
Symbols:
+ +[DADevice appServicesFromArchive:]
+ +[DADevice normalizedPersistentServices:]
+ +[DADevice persistentServiceInfos:deviceID:perApp:authorizations:]
+ +[DAExtension extensionPointForType:]
+ +[DAExtensionEventEligibility supportsSecureCoding]
+ +[DASession migrateAppAccessFromBundleID:toBundleID:migratedCount:error:]
+ -[DADevice accessoryServicesMapForBundleID:]
+ -[DADevice appServicesInternalMap]
+ -[DADevice appServicesMap]
+ -[DADevice encodeAppServices]
+ -[DADevice loadPersistentServices:authorizations:]
+ -[DADevice scopedToBundleID:]
+ -[DADevice setAppServicesInternalMap:]
+ -[DADevice setEncodeAppServices:]
+ -[DADeviceAppAccessInfo inheritedAccessoryOptions]
+ -[DADeviceAppAccessInfo pendingMigrationTime]
+ -[DADeviceAppAccessInfo pendingMigrationToBundleID]
+ -[DADeviceAppAccessInfo setInheritedAccessoryOptions:]
+ -[DADeviceAppAccessInfo setPendingMigrationTime:]
+ -[DADeviceAppAccessInfo setPendingMigrationToBundleID:]
+ -[DADeviceAppAccessInfo setUnclaimedMigrationFromBundleID:]
+ -[DADeviceAppAccessInfo unclaimedMigrationFromBundleID]
+ -[DAEventExtension bundleID]
+ -[DAEventExtension capabilityFlags]
+ -[DAEventExtension setBundleID:]
+ -[DAEventExtension setCapabilityFlags:]
+ -[DAExtension _capabilitiesReconcileFromRunnableFlags:reason:]
+ -[DAExtension _removeCapabilityWithFlag:reason:]
+ -[DAExtension _runnableFlags]
+ -[DAExtension _setEnrolledFlags:assertedFlags:]
+ -[DAExtension assertedFlags]
+ -[DAExtension extensionFlags]
+ -[DAExtension sandboxProfileName]
+ -[DAExtension sessionStarted]
+ -[DAExtension setEnrolledFlags:assertedFlags:]
+ -[DAExtensionCapability _terminateLaunchedProcess]
+ -[DAExtensionCapability invalidateRequested]
+ -[DAExtensionCapability setInvalidateRequested:]
+ -[DAExtensionCapabilityConfiguration extensionType]
+ -[DAExtensionCapabilityConfiguration setExtensionType:]
+ -[DAExtensionCapabilityXPCStartConfiguration capabilityFlag]
+ -[DAExtensionCapabilityXPCStartConfiguration descriptionWithLevel:]
+ -[DAExtensionCapabilityXPCStartConfiguration setCapabilityFlag:]
+ -[DAExtensionConfiguration alwaysRunningOverride]
+ -[DAExtensionConfiguration extensionFlags]
+ -[DAExtensionConfiguration extensionPoint]
+ -[DAExtensionConfiguration sandboxProfileName]
+ -[DAExtensionConfiguration setAlwaysRunningOverride:]
+ -[DAExtensionConfiguration setExtensionFlags:]
+ -[DAExtensionConfiguration setExtensionPoint:]
+ -[DAExtensionConfiguration setSandboxProfileName:]
+ -[DAExtensionEventEligibility descriptionWithLevel:]
+ -[DAExtensionEventEligibility description]
+ -[DAExtensionEventEligibility eligibleFlags]
+ -[DAExtensionEventEligibility encodeWithCoder:]
+ -[DAExtensionEventEligibility encodeWithXPCObject:]
+ -[DAExtensionEventEligibility initWithCoder:]
+ -[DAExtensionEventEligibility initWithDevice:]
+ -[DAExtensionEventEligibility initWithXPCObject:error:]
+ -[DAExtensionEventEligibility setEligibleFlags:]
+ -[DAExtensionPoint .cxx_destruct]
+ -[DAExtensionPoint capabilityFlags]
+ -[DAExtensionPoint descriptionWithLevel:]
+ -[DAExtensionPoint description]
+ -[DAExtensionPoint extensionPointCapabilities]
+ -[DAExtensionPoint initWithDictionary:]
+ -[DAExtensionPoint pointIdentifier]
+ -[DAExtensionPoint type]
+ -[DAExtensionPointCapability .cxx_destruct]
+ -[DAExtensionPointCapability capabilityFlags]
+ -[DAExtensionPointCapability descriptionWithLevel:]
+ -[DAExtensionPointCapability description]
+ -[DAExtensionPointCapability encrypt]
+ -[DAExtensionPointCapability sandboxProfileName]
+ -[DAExtensionPointCapability setCapabilityFlags:]
+ -[DAExtensionPointCapability setEncrypt:]
+ -[DAExtensionPointCapability setSandboxProfileName:]
+ -[DAExtensionSessionConfiguration extensionTypeFlags]
+ -[DAExtensionSessionConfiguration isListeningForEvent:]
+ -[DAExtensionSessionConfiguration setExtensionTypeFlags:]
+ -[DAExtensionXPCStartConfiguration descriptionWithLevel:]
+ -[DAExtensionXPCStartConfiguration description]
+ -[DASession getEligibleCapabilityFlags:completionHandler:]
+ -[DASession requestFeatureAuthorization:deviceIdentifier:completionHandler:]
+ GCC_except_table101
+ GCC_except_table104
+ GCC_except_table123
+ GCC_except_table129
+ GCC_except_table133
+ GCC_except_table145
+ GCC_except_table19
+ GCC_except_table23
+ GCC_except_table39
+ GCC_except_table40
+ GCC_except_table41
+ GCC_except_table46
+ GCC_except_table56
+ GCC_except_table59
+ GCC_except_table60
+ GCC_except_table69
+ GCC_except_table70
+ GCC_except_table71
+ GCC_except_table75
+ GCC_except_table80
+ GCC_except_table82
+ GCC_except_table84
+ GCC_except_table88
+ GCC_except_table97
+ GCC_except_table99
+ _DAExtensionCapabilityAssertionAttributes
+ _DAExtensionCapabilityEligibilityDomain
+ _DAExtensionCapabilityFlagsEligible
+ _OBJC_CLASS_$_DAExtensionEventEligibility
+ _OBJC_CLASS_$_DAExtensionPoint
+ _OBJC_CLASS_$_DAExtensionPointCapability
+ _OBJC_CLASS_$_EXExtensionPointCatalog
+ _OBJC_CLASS_$_RBSDomainAttribute
+ _OBJC_IVAR_$_DADevice._appServicesInternalMap
+ _OBJC_IVAR_$_DADevice._encodeAppServices
+ _OBJC_IVAR_$_DADeviceAppAccessInfo._inheritedAccessoryOptions
+ _OBJC_IVAR_$_DADeviceAppAccessInfo._pendingMigrationTime
+ _OBJC_IVAR_$_DADeviceAppAccessInfo._pendingMigrationToBundleID
+ _OBJC_IVAR_$_DADeviceAppAccessInfo._unclaimedMigrationFromBundleID
+ _OBJC_IVAR_$_DAEventExtension._bundleID
+ _OBJC_IVAR_$_DAEventExtension._capabilityFlags
+ _OBJC_IVAR_$_DAExtension._assertedFlags
+ _OBJC_IVAR_$_DAExtension._sandboxProfileName
+ _OBJC_IVAR_$_DAExtension._sessionStarted
+ _OBJC_IVAR_$_DAExtensionCapability._invalidateRequested
+ _OBJC_IVAR_$_DAExtensionCapabilityConfiguration._extensionType
+ _OBJC_IVAR_$_DAExtensionCapabilityXPCStartConfiguration._capabilityFlag
+ _OBJC_IVAR_$_DAExtensionConfiguration._alwaysRunningOverride
+ _OBJC_IVAR_$_DAExtensionConfiguration._extensionFlags
+ _OBJC_IVAR_$_DAExtensionConfiguration._extensionPoint
+ _OBJC_IVAR_$_DAExtensionConfiguration._sandboxProfileName
+ _OBJC_IVAR_$_DAExtensionEventEligibility._eligibleFlags
+ _OBJC_IVAR_$_DAExtensionPoint._capabilityFlags
+ _OBJC_IVAR_$_DAExtensionPoint._extensionPointCapabilities
+ _OBJC_IVAR_$_DAExtensionPoint._pointIdentifier
+ _OBJC_IVAR_$_DAExtensionPoint._type
+ _OBJC_IVAR_$_DAExtensionPointCapability._capabilityFlags
+ _OBJC_IVAR_$_DAExtensionPointCapability._encrypt
+ _OBJC_IVAR_$_DAExtensionPointCapability._sandboxProfileName
+ _OBJC_IVAR_$_DAExtensionSessionConfiguration._extensionTypeFlags
+ _OBJC_METACLASS_$_DAExtensionEventEligibility
+ _OBJC_METACLASS_$_DAExtensionPoint
+ _OBJC_METACLASS_$_DAExtensionPointCapability
+ __MergedGlobals
+ __OBJC_$_CLASS_METHODS_DAExtension
+ __OBJC_$_CLASS_METHODS_DAExtensionEventEligibility
+ __OBJC_$_INSTANCE_METHODS_DAExtensionEventEligibility
+ __OBJC_$_INSTANCE_METHODS_DAExtensionPoint
+ __OBJC_$_INSTANCE_METHODS_DAExtensionPointCapability
+ __OBJC_$_INSTANCE_VARIABLES_DAExtensionEventEligibility
+ __OBJC_$_INSTANCE_VARIABLES_DAExtensionPoint
+ __OBJC_$_INSTANCE_VARIABLES_DAExtensionPointCapability
+ __OBJC_$_PROP_LIST_DAExtensionEventEligibility
+ __OBJC_$_PROP_LIST_DAExtensionPoint
+ __OBJC_$_PROP_LIST_DAExtensionPointCapability
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_CUDebugExtensions
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CUDebugExtensions
+ __OBJC_CLASS_RO_$_DAExtensionEventEligibility
+ __OBJC_CLASS_RO_$_DAExtensionPoint
+ __OBJC_CLASS_RO_$_DAExtensionPointCapability
+ __OBJC_LABEL_PROTOCOL_$_CUDebugExtensions
+ __OBJC_METACLASS_RO_$_DAExtensionEventEligibility
+ __OBJC_METACLASS_RO_$_DAExtensionPoint
+ __OBJC_METACLASS_RO_$_DAExtensionPointCapability
+ __OBJC_PROTOCOL_$_CUDebugExtensions
+ ___25-[DADevice copyWithZone:]_block_invoke
+ ___33-[DADevice descriptionWithLevel:]_block_invoke_4
+ ___41+[DADevice normalizedPersistentServices:]_block_invoke
+ ___46-[DAExtension setEnrolledFlags:assertedFlags:]_block_invoke
+ ___50-[DADevice loadPersistentServices:authorizations:]_block_invoke
+ ___58-[DASession getEligibleCapabilityFlags:completionHandler:]_block_invoke
+ ___58-[DASession getEligibleCapabilityFlags:completionHandler:]_block_invoke_2
+ ___73+[DASession migrateAppAccessFromBundleID:toBundleID:migratedCount:error:]_block_invoke
+ ___76-[DASession requestFeatureAuthorization:deviceIdentifier:completionHandler:]_block_invoke
+ ___76-[DASession requestFeatureAuthorization:deviceIdentifier:completionHandler:]_block_invoke_2
+ ___DAExtensionCapabilityFlagsEligible_block_invoke
+ ___block_descriptor_40_e8_32r_e5_v8?0lr32l8
+ ___block_descriptor_40_e8_32s_e39_v32?0"NSString"8"NSDictionary"16^B24ls32l8
+ ___block_descriptor_40_e8_32s_e46_v32?0"NSString"8"NSMutableDictionary"16^B24ls32l8
+ ___block_descriptor_48_e8_32bs_e33_v16?0"NSObject<OS_xpc_object>"8ls32l8
+ ___block_descriptor_52_e8_32r40r_e46_v32?0"NSString"8"NSMutableDictionary"16^B24lr32l8r40l8
+ ___block_descriptor_56_e8_32s40r_e21_v20?0C8"NSString"12ls32l8r40l8
+ ___block_descriptor_56_e8_32s40s48s_e39_v32?0"NSString"8"NSDictionary"16^B24ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
+ _dyld_get_active_platform
+ _os_eligibility_get_domain_answer
- -[DAExtension _capabilitiesEnsureStoppedWithFlags:error:]
- -[DAExtension alwaysRunningOverride]
- -[DAExtension setAlwaysRunningOverride:]
- -[DAExtension setEnrolledFlags:]
- -[DAExtension setName:]
- -[DAExtension setPid:]
- -[DAExtension setType:]
- -[DAExtensionCapability setExtensionType:]
- GCC_except_table117
- GCC_except_table121
- GCC_except_table137
- GCC_except_table17
- GCC_except_table32
- GCC_except_table36
- GCC_except_table38
- GCC_except_table42
- GCC_except_table45
- GCC_except_table48
- GCC_except_table50
- GCC_except_table54
- GCC_except_table55
- GCC_except_table57
- GCC_except_table58
- GCC_except_table63
- GCC_except_table67
- GCC_except_table72
- GCC_except_table76
- GCC_except_table81
- GCC_except_table86
- GCC_except_table87
- GCC_except_table90
- GCC_except_table96
- _OBJC_IVAR_$_DAEventExtension._capabilityFlag
- ___32-[DAExtension setEnrolledFlags:]_block_invoke
- ___57-[DAExtension _capabilitiesEnsureStoppedWithFlags:error:]_block_invoke
- ___block_descriptor_56_e8_32r_e5_v8?0lr32l8
- ___block_descriptor_56_e8_32s40s_e5_v8?0ls32l8s40l8
CStrings:
+ "### Empty extension point declaration for '%@'"
+ "### Empty extension point definition"
+ "### Event for capability %@ not hosted by this extension: %@"
+ "### Failed to parse extension point declaration for '%@'"
+ "### Failed to terminate PID %d: %@"
+ "### Module not supported for capability '%@', skipping"
+ "### No EXSandboxProfileName for capability '%@', skipping"
+ "### No capability for %@ in this extension: %@"
+ "### No extension point declaration for '%@'"
+ "### No point identifier in extension point definition: %@"
+ "### ReportEventToExtension failed with nil xpc connection"
+ "### Unsupported capability '%@', skipping"
+ "%@ <%p>"
+ "+[DADevice persistentServiceInfos:deviceID:perApp:authorizations:]"
+ "+[DAExtension extensionPointForType:]"
+ "+[DASession migrateAppAccessFromBundleID:toBundleID:migratedCount:error:]"
+ "-[DAExtension _capabilitiesReconcileFromRunnableFlags:reason:]"
+ "-[DAExtension _removeCapabilityWithFlag:reason:]"
+ "-[DAExtension _setEnrolledFlags:assertedFlags:]"
+ "-[DAExtensionCapability _terminateLaunchedProcess]"
+ "-[DAExtensionPoint initWithDictionary:]"
+ "-[DAExtensionSessionConfiguration isListeningForEvent:]"
+ "-[DASession getEligibleCapabilityFlags:completionHandler:]_block_invoke_2"
+ "-[DASession requestFeatureAuthorization:deviceIdentifier:completionHandler:]_block_invoke_2"
+ "AccessoryLiveActivities"
+ "AccessoryNotifications"
+ "AccessoryTransportExtension"
+ "AppExtensionGPUBackground"
+ "AppExtensionGeneralWorker"
+ "AsrtFl %@"
+ "AssertWithExpiration for %@: %@"
+ "Asserted capabilities changed: %@ -> %@: %@"
+ "AssertionReleased"
+ "AudioAccessoryKit"
+ "Capability %@ no longer runnable (%@), stopping: %@"
+ "Capability %@ runnable, starting: %@"
+ "CapabilityInfoMap: no accessory services found for '%@' on %@"
+ "DAEncryptionRequired"
+ "DAErrorCodeIneligible"
+ "DAErrorCodeTaskInterrupted"
+ "DAErrorCodeTaskRejected"
+ "DASession-MigrateAppAccess"
+ "EXSandboxProfileName"
+ "ElFl %@"
+ "ElgF"
+ "EligibilityChanged"
+ "Encrypt %s"
+ "GetEligibleCapabilityFlags completed: %@ -> %@, %@"
+ "Invalidated while launching"
+ "Invalidated while launching, %s PID %d: %@"
+ "MgAA"
+ "MigrateAppAccess %@ -> %@ complete, %llu device(s)"
+ "MigrateAppAccess %@ -> %@ start"
+ "NSExtension"
+ "NSExtensionPointIdentifier"
+ "No destination bundle ID"
+ "No source bundle ID"
+ "Parsed extension point '%@': CapFl %@, Profiles %lu"
+ "PtID '%@'"
+ "Read extension point declaration '%@' from %@"
+ "RqFA"
+ "Session: No device identifier"
+ "Session: invalid feature requested: %@"
+ "Session: only one capability may be requested at a time, received %@"
+ "Skip event reporting, configuration is not listening for data events %@: %@"
+ "Skip event reporting, configuration is not listening for lifecycle events %@: %@"
+ "Skip event reporting, configuration is not listening for this capability %@: %@"
+ "SndBx '%@'"
+ "Verifying runnableFlags %@, inFlags %@, capabilityFlag %@"
+ "[ServiceInfo Decoding Error] %@"
+ "appServices"
+ "com.apple.extensionkit"
+ "dApS"
+ "exElF"
+ "exTyFl"
+ "inhOp"
+ "inheritedAccessoryOptions"
+ "inheritedOptions %@"
+ "mgCnt"
+ "mgDst"
+ "mgSrc"
+ "mgUnc"
+ "no command"
+ "not starting"
+ "pendingMigrationTime"
+ "pendingMigrationTo %@ (since %@)"
+ "pendingMigrationToBundleID"
+ "pmT"
+ "pmTo"
+ "requestFeatureAuthorization completed: %@ on '%@', level %tu, %@"
+ "services"
+ "terminating"
+ "unclaimedMigrationFrom %@"
+ "unclaimedMigrationFromBundleID"
+ "v32@?0@\"NSString\"8@\"NSDictionary\"16^B24"
+ "v32@?0@\"NSString\"8@\"NSMutableDictionary\"16^B24"
- "### EnsureCapabilityStopped %@: %@"
- "-[DAExtension _capabilitiesEnsureStoppedWithFlags:error:]"
- "-[DAExtension _capabilitiesEnsureStoppedWithFlags:error:]_block_invoke"
- "-[DAExtension _removeCapabilityWithFlag:]"
- "-[DAExtension setEnrolledFlags:]_block_invoke"
- "AssertWithExpiration for %@, '%@': %@"
- "Capability %@"
- "CapabilityInfoMap: no accessory services found for %@"
- "Skipping capability with missing service info for %@: %@"
- "Stopping %@"
- "Verifying enrolledFlags %@, inFlags %@, capabilityFlag %@"
```
