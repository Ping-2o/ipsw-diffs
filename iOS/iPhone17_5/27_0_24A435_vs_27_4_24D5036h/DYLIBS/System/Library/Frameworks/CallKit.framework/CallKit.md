## CallKit

> `/System/Library/Frameworks/CallKit.framework/CallKit`

```diff

-1403.100.1.0.0
-  __TEXT.__text: 0x678a8
-  __TEXT.__objc_methlist: 0x92a4
+1406.300.71.0.0
+  __TEXT.__text: 0x69470
+  __TEXT.__objc_methlist: 0x93bc
   __TEXT.__const: 0x130
-  __TEXT.__cstring: 0x63ab
-  __TEXT.__oslogstring: 0x3c25
-  __TEXT.__gcc_except_tab: 0x6f8
-  __TEXT.__unwind_info: 0x1de8
+  __TEXT.__cstring: 0x656a
+  __TEXT.__oslogstring: 0x3ebe
+  __TEXT.__gcc_except_tab: 0x8a8
+  __TEXT.__unwind_info: 0x1e50
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xdb8
-  __DATA_CONST.__objc_classlist: 0x410
+  __DATA_CONST.__const: 0xe08
+  __DATA_CONST.__objc_classlist: 0x418
   __DATA_CONST.__objc_catlist: 0x30
   __DATA_CONST.__objc_protolist: 0x1f0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x34e8
+  __DATA_CONST.__objc_selrefs: 0x3550
   __DATA_CONST.__objc_protorefs: 0xb8
-  __DATA_CONST.__objc_superrefs: 0x390
+  __DATA_CONST.__objc_superrefs: 0x398
   __DATA_CONST.__objc_arraydata: 0x18
-  __DATA_CONST.__got: 0x4f0
+  __DATA_CONST.__got: 0x4f8
   __AUTH_CONST.__const: 0x560
-  __AUTH_CONST.__cfstring: 0x4360
-  __AUTH_CONST.__objc_const: 0xf0e8
+  __AUTH_CONST.__cfstring: 0x4460
+  __AUTH_CONST.__objc_const: 0xf240
   __AUTH_CONST.__objc_intobj: 0x60
   __AUTH_CONST.__objc_arrayobj: 0x48
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x2300
-  __DATA.__objc_ivar: 0x94c
+  __AUTH.__objc_data: 0x1c70
+  __DATA.__objc_ivar: 0x958
   __DATA.__data: 0x1740
   __DATA.__bss: 0x100
-  __DATA_DIRTY.__objc_data: 0x5a0
+  __DATA_DIRTY.__objc_data: 0xc80
   __DATA_DIRTY.__bss: 0x80
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
-  UUID: BD9AED3C-B16D-3236-A0AA-B6D64B22C892
-  Functions: 3244
-  Symbols:   5453
-  CStrings:  1006
+  UUID: 1F5D348B-ABBE-318F-AA9F-01DEF4EDAA36
+  Functions: 3279
+  Symbols:   5494
+  CStrings:  1032
 
Symbols:
+ +[CXSetPrimaryVideoPausedCallAction supportsSecureCoding]
+ -[CXCallAction failWithProviderErrorCode:]
+ -[CXCallAction providerErrorCode]
+ -[CXCallAction setProviderErrorCode:]
+ -[CXCallAction updateCopy:withZone:]
+ -[CXCallDirectoryHost migrateAllDataFromExtensionWithBundleID:toExtensionWithBundleID:withReply:]
+ -[CXCallDirectoryHost synchronizeExtensionsIfPlistValidationChangesWithReply:]
+ -[CXCallDirectoryManager migrateAllDataFromExtensionWithBundleID:toExtensionWithBundleID:withCompletionHandler:]
+ -[CXCallDirectoryManager synchronizeExtensionsIfPlistValidationChangesWithCompletionHandler:]
+ -[CXCallDirectoryStore featureFlags]
+ -[CXCallDirectoryStore initReadOnly:temporary:featureFlags:error:]
+ -[CXCallDirectoryStore initWithTemplateURL:readOnly:temporary:featureFlags:error:]
+ -[CXCallDirectoryStore migrateAllDataFromExtensionWithBundleID:toExtensionWithBundleID:error:]
+ -[CXFeatures isCallDirectoryApplicationMigrationEnabled]
+ -[CXSetPrimaryVideoPausedCallAction copyWithZone:]
+ -[CXSetPrimaryVideoPausedCallAction encodeWithCoder:]
+ -[CXSetPrimaryVideoPausedCallAction initWithCallUUID:primaryVideoPaused:]
+ -[CXSetPrimaryVideoPausedCallAction initWithCoder:]
+ -[CXSetPrimaryVideoPausedCallAction isPrimaryVideoPaused]
+ GCC_except_table13
+ GCC_except_table18
+ GCC_except_table46
+ GCC_except_table51
+ GCC_except_table53
+ GCC_except_table55
+ GCC_except_table57
+ GCC_except_table77
+ GCC_except_table79
+ GCC_except_table85
+ GCC_except_table97
+ GCC_except_table99
+ _OBJC_CLASS_$_CXSetPrimaryVideoPausedCallAction
+ _OBJC_IVAR_$_CXCallAction._providerErrorCode
+ _OBJC_IVAR_$_CXCallDirectoryStore._featureFlags
+ _OBJC_IVAR_$_CXSetPrimaryVideoPausedCallAction._primaryVideoPaused
+ _OBJC_METACLASS_$_CXSetPrimaryVideoPausedCallAction
+ _OUTLINED_FUNCTION_5
+ __OBJC_$_CLASS_METHODS_CXSetPrimaryVideoPausedCallAction
+ __OBJC_$_INSTANCE_METHODS_CXSetPrimaryVideoPausedCallAction
+ __OBJC_$_INSTANCE_VARIABLES_CXSetPrimaryVideoPausedCallAction
+ __OBJC_$_PROP_LIST_CXSetPrimaryVideoPausedCallAction
+ __OBJC_CLASS_RO_$_CXSetPrimaryVideoPausedCallAction
+ __OBJC_METACLASS_RO_$_CXSetPrimaryVideoPausedCallAction
+ ___112-[CXCallDirectoryManager migrateAllDataFromExtensionWithBundleID:toExtensionWithBundleID:withCompletionHandler:]_block_invoke
+ ___112-[CXCallDirectoryManager migrateAllDataFromExtensionWithBundleID:toExtensionWithBundleID:withCompletionHandler:]_block_invoke_2
+ ___78-[CXCallDirectoryHost synchronizeExtensionsIfPlistValidationChangesWithReply:]_block_invoke
+ ___93-[CXCallDirectoryManager synchronizeExtensionsIfPlistValidationChangesWithCompletionHandler:]_block_invoke
+ ___93-[CXCallDirectoryManager synchronizeExtensionsIfPlistValidationChangesWithCompletionHandler:]_block_invoke_2
+ ___94-[CXCallDirectoryStore migrateAllDataFromExtensionWithBundleID:toExtensionWithBundleID:error:]_block_invoke
+ ___97-[CXCallDirectoryHost migrateAllDataFromExtensionWithBundleID:toExtensionWithBundleID:withReply:]_block_invoke
+ ___block_descriptor_64_e8_32s40s48s56bs_e5_v8?0ls32l8s56l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48s56r_e20_B24?0?<B?^>8^16ls32l8s40l8r56l8s48l8
- -[CXCallDirectoryStore initWithTemplateURL:readOnly:temporary:error:]
- GCC_except_table12
- GCC_except_table15
- GCC_except_table17
- GCC_except_table43
- GCC_except_table47
- GCC_except_table52
- GCC_except_table56
- GCC_except_table76
- GCC_except_table78
- GCC_except_table84
CStrings:
+ "CallDirectoryApplicationMigration"
+ "DELETE FROM Extension WHERE bundle_id = ?"
+ "Deleting old extension"
+ "Failed to create new extension: %@"
+ "Failed to delete old extension: %@"
+ "Failed to update blocking entries: %@"
+ "Failed to update identification entries: %@"
+ "Failed to update new extension state: %@"
+ "Getting new extension's unique id"
+ "Getting old extension's data"
+ "New extension's unique id not found; creating"
+ "Old extension not found; nothing to migrate"
+ "SELECT id FROM Extension WHERE bundle_id = ?"
+ "SELECT id, priority, state FROM Extension WHERE bundle_id = ?"
+ "UPDATE Extension SET priority = ?, state = ? WHERE bundle_id = ?"
+ "UPDATE PhoneNumberBlockingEntry SET extension_id = ? WHERE extension_id = ?"
+ "UPDATE PhoneNumberIdentificationEntry SET extension_id = ? WHERE extension_id = ?"
+ "Updating blocking entries"
+ "Updating identification entries"
+ "Updating new extension state"
+ "[WARN] Application migration is disabled by feature flag"
+ "application-migration"
+ "compactStoreWithReply"
+ "migrateAllDataFromExtensionWithBundleID:toExtensionWithBundleID:withReply:"
+ "primaryVideoPaused"
+ "synchronizeExtensionsIfPlistValidationChangesWithReply"
```
