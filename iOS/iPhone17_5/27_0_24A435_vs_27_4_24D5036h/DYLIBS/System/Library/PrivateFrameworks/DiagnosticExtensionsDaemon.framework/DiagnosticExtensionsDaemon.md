## DiagnosticExtensionsDaemon

> `/System/Library/PrivateFrameworks/DiagnosticExtensionsDaemon.framework/DiagnosticExtensionsDaemon`

```diff

-222.0.0.0.0
-  __TEXT.__text: 0x75d10
-  __TEXT.__objc_methlist: 0x700c
-  __TEXT.__const: 0x362
-  __TEXT.__cstring: 0x5700
-  __TEXT.__gcc_except_tab: 0x1ac0
-  __TEXT.__oslogstring: 0x9828
+225.0.1.0.0
+  __TEXT.__text: 0x76480
+  __TEXT.__objc_methlist: 0x708c
+  __TEXT.__const: 0x382
+  __TEXT.__cstring: 0x5730
+  __TEXT.__gcc_except_tab: 0x1ae4
+  __TEXT.__oslogstring: 0x9998
   __TEXT.__ustring: 0xc
   __TEXT.__constg_swiftt: 0x8c
   __TEXT.__swift5_typeref: 0x48

   __TEXT.__swift5_reflstr: 0x80
   __TEXT.__swift5_proto: 0x4
   __TEXT.__swift5_types: 0xc
-  __TEXT.__unwind_info: 0x1cd0
+  __TEXT.__unwind_info: 0x1ce8
   __TEXT.__eh_frame: 0x48
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2180
-  __DATA_CONST.__objc_classlist: 0x278
+  __DATA_CONST.__const: 0x21c8
+  __DATA_CONST.__objc_classlist: 0x270
   __DATA_CONST.__objc_catlist: 0x38
   __DATA_CONST.__objc_protolist: 0xe0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3b98
+  __DATA_CONST.__objc_selrefs: 0x3bf8
   __DATA_CONST.__objc_protorefs: 0x28
   __DATA_CONST.__objc_superrefs: 0x1b0
   __DATA_CONST.__objc_arraydata: 0x48
-  __DATA_CONST.__got: 0x6e8
-  __AUTH_CONST.__const: 0xc20
-  __AUTH_CONST.__cfstring: 0x5040
-  __AUTH_CONST.__objc_const: 0x13aa0
+  __DATA_CONST.__got: 0x6e0
+  __AUTH_CONST.__const: 0xc40
+  __AUTH_CONST.__cfstring: 0x50a0
+  __AUTH_CONST.__objc_const: 0x13b30
   __AUTH_CONST.__objc_arrayobj: 0x78
   __AUTH_CONST.__objc_intobj: 0x360
   __AUTH_CONST.__objc_dictobj: 0x50
-  __AUTH_CONST.__auth_got: 0x6a0
+  __AUTH_CONST.__auth_got: 0x6b0
   __AUTH.__objc_data: 0x90
   __AUTH.__data: 0x90
-  __DATA.__objc_ivar: 0x5e8
+  __DATA.__objc_ivar: 0x600
   __DATA.__data: 0xad0
-  __DATA.__bss: 0x1d0
-  __DATA_DIRTY.__objc_data: 0x18e0
+  __DATA.__bss: 0x1f0
+  __DATA_DIRTY.__objc_data: 0x1890
   __DATA_DIRTY.__data: 0x50
   __DATA_DIRTY.__bss: 0x2a8
   - /System/Library/Frameworks/CloudKit.framework/CloudKit

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 3BF3A642-9C62-31A0-8EE4-EAF1C16D3838
-  Functions: 2926
-  Symbols:   4287
-  CStrings:  1789
+  UUID: F36A1647-5AF1-3F7A-94CE-38602CDEE55D
+  Functions: 2943
+  Symbols:   4316
+  CStrings:  1795
 
Symbols:
+ +[DEDSeedingFinisher(SecurityResearchDevice) isERMCommPageCheckCompiledIn]
+ -[DEDBugSessionConfiguration attributesDataUsageToFeedbackAssistant]
+ -[DEDBugSessionConfiguration seedingCookieName]
+ -[DEDBugSessionConfiguration seedingFilerURL]
+ -[DEDBugSessionConfiguration seedingUsesPinning]
+ -[DEDBugSessionConfiguration setAttributesDataUsageToFeedbackAssistant:]
+ -[DEDBugSessionConfiguration setSeedingCookieName:]
+ -[DEDBugSessionConfiguration setSeedingFilerURL:]
+ -[DEDBugSessionConfiguration setSeedingUsesPinning:]
+ -[DEDConfiguration protectedDefaults]
+ -[DEDController _applyDataUsageAttributionToConfiguration:fromInbound:]
+ -[DEDPersistence discardLegacyStoreKeys]
+ -[DEDPersistence protectedDefaults]
+ -[DEDPersistence setProtectedDefaults:]
+ -[DEDXPCConnector _signingIdentifierForConnection:]
+ -[DEDXPCInbound isFeedbackAssistantCaller]
+ -[DEDXPCInbound setIsFeedbackAssistantCaller:]
+ GCC_except_table107
+ GCC_except_table135
+ GCC_except_table137
+ GCC_except_table22
+ GCC_except_table25
+ _DEDDeferredExtensionUserDefaultsKey
+ _DEDDeviceNameForProductType
+ _DEDDevicePlatformHomeAccessory
+ _DEDDevicePlatformHomeView
+ _DEDFBABundleIdentifier
+ _DEDGroupContainerName
+ _DEDKeyAttributesDataUsageToFeedbackAssistant
+ _DEDKeySeedingCookieName
+ _DEDKeySeedingFilerURL
+ _DEDKeySeedingUsesPinning
+ _OBJC_IVAR_$_DEDBugSessionConfiguration._attributesDataUsageToFeedbackAssistant
+ _OBJC_IVAR_$_DEDBugSessionConfiguration._seedingCookieName
+ _OBJC_IVAR_$_DEDBugSessionConfiguration._seedingFilerURL
+ _OBJC_IVAR_$_DEDBugSessionConfiguration._seedingUsesPinning
+ _OBJC_IVAR_$_DEDPersistence._protectedDefaults
+ _OBJC_IVAR_$_DEDXPCInbound._isFeedbackAssistantCaller
+ _SecTaskCopySigningIdentifier
+ _SecTaskCreateWithAuditToken
+ __OBJC_$_CLASS_METHODS_DEDSeedingFinisher(SecurityResearchDevice)
+ ___37-[DEDConfiguration protectedDefaults]_block_invoke
+ ___73-[DEDSeedingFinisher(SecurityResearchDevice) isSecurityResearchDeviceERM]_block_invoke
+ _isSecurityResearchDeviceERM.ermEnabled
+ _isSecurityResearchDeviceERM.onceToken
+ _kCFAllocatorDefault
+ _protectedDefaults.onceToken
+ _protectedDefaults.protectedDefaults
- +[DEDDirectoriesCleanup didRun]
- +[DEDDirectoriesCleanup isDryRun]
- +[DEDDirectoriesCleanup run]
- +[DEDDirectoriesCleanup shouldRun]
- -[DEDController upgradeToClassCDataProtectionIfNeeded]
- GCC_except_table106
- GCC_except_table124
- GCC_except_table136
- GCC_except_table138
- _DEDKeySeedingEnvironment
- _DEDSeedingClientFilerURL
- _NSURLFileProtectionCompleteUntilFirstUserAuthentication
- _OBJC_CLASS_$_DEDDirectoriesCleanup
- _OBJC_METACLASS_$_DEDDirectoriesCleanup
- __OBJC_$_CLASS_METHODS_DEDDirectoriesCleanup
- __OBJC_$_CLASS_METHODS_DEDSeedingFinisher
- __OBJC_CLASS_RO_$_DEDDirectoriesCleanup
- __OBJC_METACLASS_RO_$_DEDDirectoriesCleanup
- ___54-[DEDController upgradeToClassCDataProtectionIfNeeded]_block_invoke
CStrings:
+ "1"
+ "Could not copy signing identifier for pid [%{public}d]: [%{public}@]"
+ "Could not create task for pid [%{public}d]"
+ "Data usage attribution: finishing move [%{public}s] -> [%{public}@]"
+ "Discovery returned [%lu] extensions"
+ "HomeAccessory"
+ "HomeView"
+ "No cached extensions; re-running discovery"
+ "Pinning disabled by config; skipping pinning check."
+ "Session [%{public}@] attributes data usage to Feedback Assistant: [%{public}d]"
+ "attributesDataUsageToFeedbackAssistant"
+ "bugsession:"
+ "could not match de directory [%{public}@] to known extensions. This is only an issue if file was triggered by DE flow."
+ "could not match de directory url [%{public}@] to known extensions. This is only an issue if file was triggered by DE flow"
+ "discarded [%lu] legacy keys"
+ "failed to archive bug session [%{public}@], not updating the store: [%{public}@]"
+ "group.com.apple.diagnosticextensionsd"
+ "homeaccessory"
+ "no group container for [%{public}@]; protected defaults will not be protected"
+ "overrideDevice"
+ "seedingCookieName"
+ "seedingFilerURL"
+ "seedingUsesPinning"
- "%@.c-data-class-upgrade"
- "Bundle identifier responsible data usage: [%@]"
- "DEDUpgradedToClassC"
- "Error setting file protection key: %@"
- "FBAFilerURL"
- "Running in development mode; skipping pinning check."
- "Upgrading: [%{public}@]"
- "Using user default value for filer URL"
- "_seedportal_session_uat"
- "could not match de directory [%{public}@] to known extensions"
- "directoriesCleanupDone"
- "directoriesCleanupDryRun"
- "failed to archive bug session with error: [%{public}@]"
- "seedingEnvironment"
- "upgradeToClassCDataProtectionIfNeeded already done"
- "upgradeToClassCDataProtectionIfNeeded end"
- "upgradeToClassCDataProtectionIfNeeded start"
```
