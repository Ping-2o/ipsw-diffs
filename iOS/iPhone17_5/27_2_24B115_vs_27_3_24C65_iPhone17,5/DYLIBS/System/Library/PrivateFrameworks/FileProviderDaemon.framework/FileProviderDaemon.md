## FileProviderDaemon

> `/System/Library/PrivateFrameworks/FileProviderDaemon.framework/FileProviderDaemon`

```diff

-4838.42.2.0.0
-  __TEXT.__text: 0xaa10e8
-  __TEXT.__objc_methlist: 0x9b6c
-  __TEXT.__const: 0x2e640
-  __TEXT.__cstring: 0x500d5
-  __TEXT.__oslogstring: 0x21992
-  __TEXT.__gcc_except_tab: 0xd9d8
-  __TEXT.__ustring: 0x1880
+4838.60.56.0.0
+  __TEXT.__text: 0xaa8e24
+  __TEXT.__objc_methlist: 0x9c3c
+  __TEXT.__const: 0x2e6a0
+  __TEXT.__cstring: 0x50215
+  __TEXT.__oslogstring: 0x21cc2
+  __TEXT.__gcc_except_tab: 0xdac0
+  __TEXT.__ustring: 0x180e
   __TEXT.__dlopen_cstrs: 0x114
-  __TEXT.__constg_swiftt: 0x149cc
+  __TEXT.__constg_swiftt: 0x14a38
   __TEXT.__swift5_typeref: 0x14d8a
-  __TEXT.__swift5_builtin: 0x8fc
-  __TEXT.__swift5_reflstr: 0xfa8d
-  __TEXT.__swift5_fieldmd: 0xd2ac
-  __TEXT.__swift5_mpenum: 0x144
+  __TEXT.__swift5_builtin: 0x910
+  __TEXT.__swift5_reflstr: 0xfb4d
+  __TEXT.__swift5_fieldmd: 0xd328
+  __TEXT.__swift5_mpenum: 0x154
   __TEXT.__swift5_assocty: 0x29f0
-  __TEXT.__swift5_capture: 0x1abe4
+  __TEXT.__swift5_capture: 0x1ad24
   __TEXT.__swift5_proto: 0x1cc4
   __TEXT.__swift5_types: 0xc64
   __TEXT.__swift5_types2: 0x8

   __TEXT.__swift_as_ret: 0x188
   __TEXT.__swift_as_cont: 0x36c
   __TEXT.__swift5_protos: 0xbc
-  __TEXT.__unwind_info: 0x16d78
-  __TEXT.__eh_frame: 0x2d078
+  __TEXT.__unwind_info: 0x16e18
+  __TEXT.__eh_frame: 0x2d160
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_catlist: 0x58
   __DATA_CONST.__objc_protolist: 0x2f8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x6450
+  __DATA_CONST.__objc_selrefs: 0x64e0
   __DATA_CONST.__objc_protorefs: 0x158
   __DATA_CONST.__objc_superrefs: 0x2a8
-  __DATA_CONST.__objc_arraydata: 0x128
-  __DATA_CONST.__got: 0x1940
-  __AUTH_CONST.__const: 0x4cce8
-  __AUTH_CONST.__cfstring: 0x7880
-  __AUTH_CONST.__objc_const: 0x28370
+  __DATA_CONST.__objc_arraydata: 0x140
+  __DATA_CONST.__got: 0x1948
+  __AUTH_CONST.__const: 0x4cf98
+  __AUTH_CONST.__cfstring: 0x79a0
+  __AUTH_CONST.__objc_const: 0x28540
   __AUTH_CONST.__objc_arrayobj: 0x108
   __AUTH_CONST.__objc_intobj: 0x198
-  __AUTH_CONST.__objc_dictobj: 0x78
-  __AUTH_CONST.__auth_got: 0x3180
+  __AUTH_CONST.__objc_dictobj: 0xa0
+  __AUTH_CONST.__auth_got: 0x3188
   __AUTH.__objc_data: 0x1ca8
   __AUTH.__data: 0x28a8
-  __DATA.__objc_ivar: 0xc00
-  __DATA.__data: 0x82b0
+  __DATA.__objc_ivar: 0xc18
+  __DATA.__data: 0x82a0
   __DATA.__bss: 0x27290
   __DATA.__common: 0x21b
-  __DATA_DIRTY.__objc_data: 0x34b0
-  __DATA_DIRTY.__data: 0x10e70
+  __DATA_DIRTY.__objc_data: 0x34d0
+  __DATA_DIRTY.__data: 0x10ee0
   __DATA_DIRTY.__bss: 0x10198
   __DATA_DIRTY.__common: 0x900
   - /System/Library/Frameworks/Accounts.framework/Accounts

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 31853
-  Symbols:   12747
-  CStrings:  8354
+  Functions: 31921
+  Symbols:   12779
+  CStrings:  8375
 
Symbols:
+ -[FPDDeadEndExtensionSession cancelAsyncSuspendingExtensionCreation]
+ -[FPDDeadEndExtensionSession resumeExtensionCreationWithBackingStoreIdentity:]
+ -[FPDDomain startSessionSuspended]
+ -[FPDDomainIndexerState donatedRootKey]
+ -[FPDDomainIndexerState setDonatedRootKey:]
+ -[FPDExtensionManager _updateProviderListForFilteredFPDExtensions:additionalProviders:]
+ -[FPDExtensionManager _updateProviderListForMatchingExtensionRecords:offloadedExtensionRecords:]
+ -[FPDExtensionManager clearStartupErrorForProviderDomainID:]
+ -[FPDExtensionManager offloadedExtensionRecords]
+ -[FPDExtensionManager offloadedProvidersForExtensionRecords:]
+ -[FPDExtensionManager reportStartupErrorForProviderDomainID:using:]
+ -[FPDExtensionSession cancelAsyncSuspendingExtensionCreation]
+ -[FPDExtensionSession initWithDomain:extension:queue:creationSuspended:]
+ -[FPDExtensionSession resumeExtensionCreationWithBackingStoreIdentity:]
+ -[FPDProvider _refreshDomainRootsIfDomainNameVisibilityChangedFrom:]
+ -[FPDProviderDescriptor initWithPlaceholderExtensionRecord:]
+ -[FPDProviderDescriptor owningApplicationIsOffloaded]
+ -[FPDProviderDescriptor setOwningApplicationIsOffloaded:]
+ GCC_except_table64
+ _FPIsFileProviderExtensionRecordIncludingOffloaded
+ _OBJC_IVAR_$_FPDDomainIndexerState._donatedRootKeyURL
+ _OBJC_IVAR_$_FPDExtensionManager._offloadedProviderUUIDs
+ _OBJC_IVAR_$_FPDExtensionManager._providerDomainsSentStartupTelemetry
+ _OBJC_IVAR_$_FPDExtensionSession._creationBackingStoreIdentity
+ _OBJC_IVAR_$_FPDExtensionSession._creationSuspendedSinceDate
+ _OBJC_IVAR_$_FPDProviderDescriptor._owningApplicationIsOffloaded
+ ___24-[FPDDomain finishSetup]_block_invoke
+ ___49-[FPDExtensionManager synchronousProviderUpdate:]_block_invoke_3
+ ___61-[FPDExtensionManager offloadedProvidersForExtensionRecords:]_block_invoke
+ ___61-[FPDExtensionSession cancelAsyncSuspendingExtensionCreation]_block_invoke
+ ___71-[FPDExtensionSession resumeExtensionCreationWithBackingStoreIdentity:]_block_invoke
+ ___72-[FPDExtensionSession initWithDomain:extension:queue:creationSuspended:]_block_invoke
+ ___87-[FPDExtensionManager _updateProviderListForFilteredFPDExtensions:additionalProviders:]_block_invoke
+ ___87-[FPDExtensionManager _updateProviderListForFilteredFPDExtensions:additionalProviders:]_block_invoke_2
+ ___96-[FPDExtensionManager _updateProviderListForMatchingExtensionRecords:offloadedExtensionRecords:]_block_invoke
+ ___block_descriptor_99_e8_32s40s48s56s64s72s80bs_e5_v8?0ls32l8s40l8s80l8s48l8s56l8s64l8s72l8
+ ___swift_closure_destructor.113Tm
+ ___swift_closure_destructor.116Tm
+ ___swift_closure_destructor.125Tm
+ ___swift_closure_destructor.141Tm
+ ___swift_closure_destructor.14Tm
+ ___swift_closure_destructor.155Tm
+ ___swift_closure_destructor.1631Tm
+ ___swift_closure_destructor.1682Tm
+ ___swift_closure_destructor.1685Tm
+ ___swift_closure_destructor.172Tm
+ ___swift_closure_destructor.1772Tm
+ ___swift_closure_destructor.1871Tm
+ ___swift_closure_destructor.1899Tm
+ ___swift_closure_destructor.189Tm
+ ___swift_closure_destructor.208Tm
+ ___swift_closure_destructor.263Tm
+ ___swift_closure_destructor.266Tm
+ ___swift_closure_destructor.292Tm
+ ___swift_closure_destructor.307Tm
+ ___swift_closure_destructor.342Tm
+ ___swift_closure_destructor.368Tm
+ ___swift_closure_destructor.393Tm
+ ___swift_closure_destructor.430Tm
+ ___swift_closure_destructor.456Tm
+ ___swift_closure_destructor.542Tm
+ ___swift_closure_destructor.545Tm
+ ___swift_closure_destructor.551Tm
+ ___swift_closure_destructor.573Tm
+ ___swift_closure_destructor.96Tm
+ _extensionUnavailableError
+ _symbolic SSSgIegg_
+ _symbolic Sb18requiresQuickFlush_t
+ _symbolic _____ 18FileProviderDaemon15FlushWaitReasonO
+ _symbolic ______pSgIegg_AB_____XjSg_____Iegggny_ s5ErrorP 18FileProviderDaemon25_DatabaseReadOnlyAccessor_pRi0_s_XPXg AC15FlushWaitReasonO
- -[FPDDeadEndExtensionSession cancelAsync]
- -[FPDExtensionManager _updateProviderListForFilteredFPDExtensions:]
- -[FPDExtensionManager _updateProviderListForMatchingExtensionRecords:]
- -[FPDExtensionSession cancelAsync]
- -[FPDExtensionSession initWithDomain:extension:queue:]
- __ZL27containingApplicationRecordP8NSString
- ___34-[FPDExtensionSession cancelAsync]_block_invoke
- ___54-[FPDExtensionSession initWithDomain:extension:queue:]_block_invoke
- ___67-[FPDExtensionManager _updateProviderListForFilteredFPDExtensions:]_block_invoke
- ___67-[FPDExtensionManager _updateProviderListForFilteredFPDExtensions:]_block_invoke_2
- ___70-[FPDExtensionManager _updateProviderListForMatchingExtensionRecords:]_block_invoke
- ___block_descriptor_99_e8_32s40s48s56s64s72s80bs_e5_v8?0ls32l8s80l8s40l8s48l8s56l8s64l8s72l8
- ___swift_closure_destructor.1028Tm
- ___swift_closure_destructor.115Tm
- ___swift_closure_destructor.1237Tm
- ___swift_closure_destructor.154Tm
- ___swift_closure_destructor.1643Tm
- ___swift_closure_destructor.1694Tm
- ___swift_closure_destructor.1697Tm
- ___swift_closure_destructor.171Tm
- ___swift_closure_destructor.174Tm
- ___swift_closure_destructor.1784Tm
- ___swift_closure_destructor.1883Tm
- ___swift_closure_destructor.188Tm
- ___swift_closure_destructor.190Tm
- ___swift_closure_destructor.1911Tm
- ___swift_closure_destructor.275Tm
- ___swift_closure_destructor.351Tm
- ___swift_closure_destructor.376Tm
- ___swift_closure_destructor.413Tm
- ___swift_closure_destructor.439Tm
- ___swift_closure_destructor.525Tm
- ___swift_closure_destructor.534Tm
- ___swift_closure_destructor.556Tm
- ___swift_closure_destructor.68Tm
- ___swift_closure_destructor.95Tm
- _symbolic ______pSgIegg_AB_____XjSgIegggn_ s5ErrorP 18FileProviderDaemon25_DatabaseReadOnlyAccessor_pRi0_s_XPXg
- _symbolic ______pSgXw So29FPDReplicationSessionProtocolP
CStrings:
+ "      donated-root-key: %@\n"
+ " creation suspended for %.1fs;"
+ "<none yet>"
+ "Cannot refresh the domain root donation: %@"
+ "[DEBUG] Updating extensions: %@ -> %@ (held: %@ -> %@, offloaded: %@ -> %@)"
+ "[DEBUG] [installation held or offloaded] Initializing disconnected provider for %@"
+ "[ERROR] [Indexer] Can't persist donated root key, error: %@"
+ "[INFO] %{public}@: resuming extension creation after %.3fs, backing store %{public}@"
+ "[NOTICE] Registering offloaded provider %{public}@ of %{public}@"
+ "[WARNING] %{public}@: cancelling extension request and suspending extension creation"
+ "[WARNING] Failed to create descriptor for placeholder extension %@"
+ "_owningApplicationIsOffloaded"
+ "could not decode the backingStoreIdentity, extension will not be available: %@"
+ "directory %llu enumeration failed after %d entries: %{public}@"
+ "directory %llu stopped after %d entries, continuing from the checkpoint: %{public}@"
+ "domain-unable-to-startup"
+ "donated-root-key"
+ "extension-session"
+ "fpfsDomain"
+ "indexOneBatch(completionHandler:)"
+ "new-proxy"
+ "refreshDomainRootForIndexing(completionHandler:)"
+ "refreshSession()"
+ "unableToStartup"
+ "🧲 no root display name: empty display name for %s"
+ "🧲 no root display name: no provider domain for %s"
- "Precondition throwed error "
- "[ASSERT] ‼️ missing backing store identity for domain %@"
- "[DEBUG] Updating extensions: %@ -> %@ (held: %@ -> %@)"
- "[WARNING] %{public}@: cancelling extension request"
- "\xe1"
```
