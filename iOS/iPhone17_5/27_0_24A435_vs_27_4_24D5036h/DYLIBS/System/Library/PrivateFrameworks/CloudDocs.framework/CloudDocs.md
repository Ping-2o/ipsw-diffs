## CloudDocs

> `/System/Library/PrivateFrameworks/CloudDocs.framework/CloudDocs`

```diff

-5168.0.55.0.0
-  __TEXT.__text: 0x7f1b0
-  __TEXT.__objc_methlist: 0x66e4
+5168.60.18.0.0
+  __TEXT.__text: 0x7ee30
+  __TEXT.__objc_methlist: 0x675c
   __TEXT.__const: 0x1b0
-  __TEXT.__gcc_except_tab: 0x3b68
-  __TEXT.__cstring: 0xb89c
-  __TEXT.__oslogstring: 0x8d22
+  __TEXT.__gcc_except_tab: 0x3c38
+  __TEXT.__cstring: 0xb90f
+  __TEXT.__oslogstring: 0x8e65
   __TEXT.__dlopen_cstrs: 0x4c
   __TEXT.__ustring: 0x8
-  __TEXT.__unwind_info: 0x2648
+  __TEXT.__unwind_info: 0x2698
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x24a8
+  __DATA_CONST.__const: 0x24e8
   __DATA_CONST.__objc_classlist: 0x318
   __DATA_CONST.__objc_catlist: 0xe8
   __DATA_CONST.__objc_protolist: 0x110
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x4248
+  __DATA_CONST.__objc_selrefs: 0x4298
   __DATA_CONST.__objc_protorefs: 0x68
   __DATA_CONST.__objc_superrefs: 0x240
   __DATA_CONST.__objc_arraydata: 0x88
-  __DATA_CONST.__got: 0x8d8
-  __AUTH_CONST.__const: 0x1060
+  __DATA_CONST.__got: 0x8e0
+  __AUTH_CONST.__const: 0x10c0
   __AUTH_CONST.__cfstring: 0x5f60
-  __AUTH_CONST.__objc_const: 0xdb30
+  __AUTH_CONST.__objc_const: 0xdb88
   __AUTH_CONST.__objc_arrayobj: 0x60
   __AUTH_CONST.__objc_intobj: 0x540
   __AUTH_CONST.__objc_doubleobj: 0x30
-  __AUTH_CONST.__auth_got: 0xa60
-  __AUTH.__objc_data: 0x16d0
-  __AUTH.__data: 0xc8
-  __DATA.__objc_ivar: 0x5e8
-  __DATA.__data: 0xd30
+  __AUTH_CONST.__auth_got: 0xa78
+  __AUTH.__objc_data: 0x1270
+  __AUTH.__data: 0xc0
+  __DATA.__objc_ivar: 0x5ec
+  __DATA.__data: 0xd28
   __DATA.__bss: 0x428
   __DATA.__common: 0x8
-  __DATA_DIRTY.__objc_data: 0x820
-  __DATA_DIRTY.__data: 0x20
+  __DATA_DIRTY.__objc_data: 0xc80
+  __DATA_DIRTY.__data: 0x30
   __DATA_DIRTY.__bss: 0x238
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CloudKit.framework/CloudKit

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  UUID: C70CB4F2-D171-3A85-A2E5-70FB897B0D87
-  Functions: 3032
-  Symbols:   5118
-  CStrings:  2202
+  UUID: 82718DC4-28F1-3F03-9A2A-26F6DAEEF7B2
+  Functions: 3054
+  Symbols:   5134
+  CStrings:  2208
 
Symbols:
+ +[BRContainer ubiquitousContainers:declarePublicDocumentScopeForContainerID:]
+ +[BRContainer(BRInternalAdditions) ubiquitousContainerPropertiesForContainerID:inUbiquitousContainers:]
+ +[BRFileProviderHelper br_appHasNonUploadedFiles:completion:]
+ +[BRXPCClientUtils executeWithMaxRetries:retriableError:error:block:]
+ +[NSURL(BRAdditions) br_withIOPolicyFlags:type:forBlock:]
+ -[BRContainer(BRInternalAdditions) isMetadataExtracted]
+ -[BRWaitForContainersDownloadOperation setUnregisterPriorityHintOnFinish:]
+ -[BRWaitForContainersDownloadOperation unregisterPriorityHintOnFinish]
+ -[NSURL(BRCPathAdditions) brc_issueSandboxExtensionOfClass:flags:error:]
+ GCC_except_table111
+ GCC_except_table115
+ GCC_except_table128
+ GCC_except_table133
+ GCC_except_table136
+ GCC_except_table141
+ GCC_except_table142
+ GCC_except_table182
+ GCC_except_table183
+ GCC_except_table185
+ GCC_except_table193
+ GCC_except_table198
+ GCC_except_table208
+ GCC_except_table210
+ GCC_except_table234
+ GCC_except_table51
+ GCC_except_table53
+ GCC_except_table59
+ GCC_except_table61
+ GCC_except_table67
+ GCC_except_table92
+ _ACErrorDomain
+ _FPAppHasNonUploadedFiles
+ _OBJC_IVAR_$_BRWaitForContainersDownloadOperation._unregisterPriorityHintOnFinish
+ ___55-[BRContainer(BRInternalAdditions) isMetadataExtracted]_block_invoke
+ ___57+[BRXPCClientUtils executeXPCWithMaxRetries:error:block:]_block_invoke
+ ___64-[ACAccountStore(BRAdditions) _br_getAllAppleAccountsWithError:]_block_invoke
+ ___64-[ACAccountStore(BRAdditions) _br_getAllAppleAccountsWithError:]_block_invoke_2
+ ___77-[NSFileProviderDomain(BRAdditions) br_volumeUUIDForDataSeparated:withError:]_block_invoke
+ ___block_descriptor_32_e17_B16?0"NSError"8l
+ ___block_descriptor_48_e8_32s40r_e9_B16?0^8lr40l8s32l8
+ _disableiopolicy_np
+ _enableiopolicy_np
- GCC_except_table110
- GCC_except_table127
- GCC_except_table131
- GCC_except_table135
- GCC_except_table140
- GCC_except_table147
- GCC_except_table153
- GCC_except_table155
- GCC_except_table161
- GCC_except_table163
- GCC_except_table172
- GCC_except_table179
- GCC_except_table189
- GCC_except_table190
- GCC_except_table204
- GCC_except_table206
- GCC_except_table230
- GCC_except_table42
- GCC_except_table58
- GCC_except_table60
- GCC_except_table66
- GCC_except_table68
- GCC_except_table74
- GCC_except_table91
- GCC_except_table97
- _BRReadOnlyShareUploadErrorCategory
CStrings:
+ "+[BRXPCClientUtils executeWithMaxRetries:retriableError:error:block:]"
+ "+[NSURL(BRAdditions) br_withIOPolicyFlags:type:forBlock:]"
+ "-[NSURL(BRCPathAdditions) brc_issueSandboxExtensionOfClass:flags:error:]"
+ "5168.60.18"
+ "App library not found"
+ "B16@?0@\"NSError\"8"
+ "Client zone not found"
+ "Failed fetching the apple accounts from the accounts store: %@"
+ "Got a nil accounts array back from the accounts store without an error"
+ "Invalid parameter '%@'"
+ "Unknown key"
+ "[CRIT] UNREACHABLE: encoded object has bogus mangledID%@"
+ "[CRIT] UNREACHABLE: invalid mangled string%@"
+ "[CRIT] UNREACHABLE: invalid zone or owner name%@"
+ "[CRIT] UNREACHABLE: malformed alias target%@"
+ "[ERROR] enableiopolicy_np failed for flags: %#x, type: %d, scope: %d, errno: %d%@"
+ "[ERROR] getiopolicy_np failed when enabling flags: %#x, type: %d, scope: %d%@"
+ "[ERROR] sandbox_check: current process does not allow iopolicy syscalls, not running block%@"
+ "[NOTICE] Accounts store returned %lu apple accounts, %lu of them active%@"
+ "[NOTICE] Block execution failed with a retriable error - retrying: %@%@"
- "+[BRXPCClientUtils executeXPCWithMaxRetries:error:block:]"
- "-[NSURL(BRCPathAdditions) brc_issueSandboxExtensionOfClass:error:]"
- "5168.0.55"
- "App library not found: '%@'"
- "Client zone not found: '%@'"
- "Got nil accounts array back from Accounts Store accountsWithAccountType"
- "Invalid parameter '%@': %@"
- "Unknown key: '%@'"
- "[CRIT] UNREACHABLE: encoded object has bogus mangledID %@%@"
- "[CRIT] UNREACHABLE: invalid mangled string %@%@"
- "[CRIT] UNREACHABLE: invalid zone %@ or owner name %@%@"
- "[CRIT] UNREACHABLE: malformed alias target: %@%@"
- "[NOTICE] Block execution failed because of XPC - retrying%@"
- "readOnlyShareUpload"
```
