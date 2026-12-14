## iCloudDriveCore

> `/System/Library/PrivateFrameworks/iCloudDriveCore.framework/iCloudDriveCore`

```diff

-5168.40.162.0.0
-  __TEXT.__text: 0x30a0cc
-  __TEXT.__objc_methlist: 0x1c204
+5168.60.18.0.0
+  __TEXT.__text: 0x30b194
+  __TEXT.__objc_methlist: 0x1c20c
   __TEXT.__const: 0x4f0
-  __TEXT.__cstring: 0x849ab
-  __TEXT.__oslogstring: 0x3ee7b
-  __TEXT.__gcc_except_tab: 0x17adc
+  __TEXT.__cstring: 0x84a7a
+  __TEXT.__oslogstring: 0x3efd7
+  __TEXT.__gcc_except_tab: 0x17c1c
   __TEXT.__ustring: 0x36
-  __TEXT.__unwind_info: 0xa588
+  __TEXT.__unwind_info: 0xa5c0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xa1f8
+  __DATA_CONST.__const: 0xa220
   __DATA_CONST.__objc_classlist: 0xad0
   __DATA_CONST.__objc_catlist: 0xd8
   __DATA_CONST.__objc_protolist: 0x2d0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xf310
+  __DATA_CONST.__objc_selrefs: 0xf338
   __DATA_CONST.__objc_protorefs: 0x20
   __DATA_CONST.__objc_superrefs: 0x968
   __DATA_CONST.__objc_arraydata: 0xeb8
-  __DATA_CONST.__got: 0x17b8
-  __AUTH_CONST.__const: 0x2d28
-  __AUTH_CONST.__cfstring: 0x23b20
+  __DATA_CONST.__got: 0x17c8
+  __AUTH_CONST.__const: 0x2d78
+  __AUTH_CONST.__cfstring: 0x23b40
   __AUTH_CONST.__objc_const: 0x423a8
   __AUTH_CONST.__objc_intobj: 0xc18
   __AUTH_CONST.__objc_arrayobj: 0x2b8
   __AUTH_CONST.__objc_dictobj: 0xf0
   __AUTH_CONST.__objc_doubleobj: 0x50
-  __AUTH_CONST.__auth_got: 0xda0
+  __AUTH_CONST.__auth_got: 0xdb0
   __AUTH.__objc_data: 0x2698
   __AUTH.__data: 0x18
   __DATA.__objc_ivar: 0x2054

   - /usr/lib/libprequelite.dylib
   - /usr/lib/libsqlite3.dylib
   - /usr/lib/libz.1.dylib
-  Functions: 14324
-  Symbols:   18404
-  CStrings:  12267
+  Functions: 14336
+  Symbols:   18415
+  CStrings:  12275
 
Symbols:
+ +[AppTelemetryTimeSeriesEvent(BRCAdditions) newNonSandboxedIPCAccessEventForCheck:bundleID:selector:]
+ -[BRCAccountSession(IPCTelemetry) postNonSandboxedIPCCheckTelemetry:bundleID:selector:]
+ -[BRCClientZone _loadPersistedStateFromPlist:]
+ -[BRCXPCRegularIPCsClient(FPFSAdditions) getDefaultAppContainerItemForContainerID:localBundleDeclaresDocumentScopePublic:recreateDocumentsIfNeeded:reply:]
+ -[PQLConnection(BRCAdditions) registerFunction:nArgs:directOnly:handler:error:]
+ GCC_except_table244
+ GCC_except_table247
+ GCC_except_table267
+ GCC_except_table278
+ GCC_except_table287
+ GCC_except_table291
+ GCC_except_table293
+ GCC_except_table295
+ GCC_except_table297
+ GCC_except_table299
+ GCC_except_table301
+ GCC_except_table303
+ GCC_except_table306
+ GCC_except_table311
+ GCC_except_table321
+ GCC_except_table325
+ GCC_except_table329
+ GCC_except_table332
+ GCC_except_table334
+ GCC_except_table337
+ GCC_except_table340
+ GCC_except_table342
+ GCC_except_table344
+ GCC_except_table362
+ GCC_except_table365
+ GCC_except_table370
+ GCC_except_table373
+ GCC_except_table377
+ GCC_except_table379
+ GCC_except_table381
+ GCC_except_table384
+ GCC_except_table387
+ GCC_except_table389
+ GCC_except_table394
+ GCC_except_table398
+ GCC_except_table400
+ GCC_except_table406
+ GCC_except_table408
+ GCC_except_table410
+ GCC_except_table414
+ GCC_except_table419
+ GCC_except_table423
+ GCC_except_table428
+ GCC_except_table433
+ GCC_except_table436
+ GCC_except_table440
+ GCC_except_table444
+ GCC_except_table447
+ GCC_except_table450
+ GCC_except_table452
+ GCC_except_table456
+ GCC_except_table458
+ GCC_except_table460
+ GCC_except_table467
+ GCC_except_table471
+ GCC_except_table473
+ GCC_except_table477
+ GCC_except_table481
+ GCC_except_table483
+ GCC_except_table485
+ GCC_except_table487
+ GCC_except_table489
+ GCC_except_table493
+ GCC_except_table495
+ GCC_except_table497
+ GCC_except_table500
+ _NSFileProviderCloudDocsContainerIdentifier
+ _SANDBOX_EXTENSION_NOFOLLOW
+ ___154-[BRCXPCRegularIPCsClient(FPFSAdditions) getDefaultAppContainerItemForContainerID:localBundleDeclaresDocumentScopePublic:recreateDocumentsIfNeeded:reply:]_block_invoke
+ ___154-[BRCXPCRegularIPCsClient(FPFSAdditions) getDefaultAppContainerItemForContainerID:localBundleDeclaresDocumentScopePublic:recreateDocumentsIfNeeded:reply:]_block_invoke_2
+ ___81-[BRCFSSchedulerBase scheduleWithBatchSize:whereSQLClause:columns:actionHandler:]_block_invoke
+ ___block_descriptor_74_e8_32s40s48s56bs_e17_v16?0"NSError"8ls32l8s56l8s40l8s48l8
+ ___block_descriptor_84_e8_32s40s48s56bs64r_e23_B16?0"PQLConnection"8ls32l8s40l8s48l8r64l8s56l8
+ ___br_reingest_cloudocs_container_fixup_block_invoke
+ _br_reingest_cloudocs_container_fixup
+ _br_update_tables_34_105
+ _brc_destroy_xfunc
+ _brc_invoke_xfunc
+ _sqlite3_create_function_v2
+ _sqlite3_user_data
- +[AppTelemetryTimeSeriesEvent(BRCAdditions) newNonSandboxedIPCAccessEventForCheck:bundleID:]
- -[BRCAccountSession(IPCTelemetry) postNonSandboxedIPCCheckTelemetry:bundleID:]
- -[BRCXPCRegularIPCsClient(FPFSAdditions) getDefaultAppContainerItemForContainerID:recreateDocumentsIfNeeded:reply:]
- -[PQLConnection(BRCAdditions) registerFunction:nArgs:handler:error:]
- GCC_except_table158
- GCC_except_table185
- GCC_except_table211
- GCC_except_table230
- GCC_except_table233
- GCC_except_table245
- GCC_except_table266
- GCC_except_table275
- GCC_except_table279
- GCC_except_table290
- GCC_except_table292
- GCC_except_table294
- GCC_except_table296
- GCC_except_table305
- GCC_except_table310
- GCC_except_table320
- GCC_except_table324
- GCC_except_table328
- GCC_except_table331
- GCC_except_table333
- GCC_except_table336
- GCC_except_table339
- GCC_except_table346
- GCC_except_table348
- GCC_except_table361
- GCC_except_table364
- GCC_except_table369
- GCC_except_table372
- GCC_except_table376
- GCC_except_table378
- GCC_except_table380
- GCC_except_table383
- GCC_except_table386
- GCC_except_table388
- GCC_except_table390
- GCC_except_table396
- GCC_except_table399
- GCC_except_table404
- GCC_except_table407
- GCC_except_table409
- GCC_except_table413
- GCC_except_table418
- GCC_except_table422
- GCC_except_table427
- GCC_except_table432
- GCC_except_table435
- GCC_except_table439
- GCC_except_table443
- GCC_except_table446
- GCC_except_table449
- GCC_except_table451
- GCC_except_table455
- GCC_except_table457
- GCC_except_table459
- GCC_except_table466
- GCC_except_table470
- GCC_except_table472
- GCC_except_table476
- GCC_except_table480
- GCC_except_table482
- GCC_except_table484
- GCC_except_table486
- GCC_except_table488
- GCC_except_table492
- GCC_except_table494
- GCC_except_table496
- GCC_except_table498
- ___115-[BRCXPCRegularIPCsClient(FPFSAdditions) getDefaultAppContainerItemForContainerID:recreateDocumentsIfNeeded:reply:]_block_invoke
- ___115-[BRCXPCRegularIPCsClient(FPFSAdditions) getDefaultAppContainerItemForContainerID:recreateDocumentsIfNeeded:reply:]_block_invoke_2
- ___block_descriptor_66_e8_32s40s48s56bs_e17_v16?0"NSError"8ls32l8s56l8s40l8s48l8
CStrings:
+ "-[BRCClientZone _loadPersistedStateFromPlist:]"
+ "-[BRCXPCRegularIPCsClient(FPFSAdditions) getDefaultAppContainerItemForContainerID:localBundleDeclaresDocumentScopePublic:recreateDocumentsIfNeeded:reply:]"
+ "-[BRCXPCRegularIPCsClient(FPFSAdditions) getDefaultAppContainerItemForContainerID:localBundleDeclaresDocumentScopePublic:recreateDocumentsIfNeeded:reply:]_block_invoke"
+ "-[PQLConnection(BRCAdditions) registerFunction:nArgs:directOnly:handler:error:]"
+ "[CRIT] Assertion failed: self.dbHandle%@"
+ "[DEBUG] Done force ingestion of the CloudDocs container to update its capabilities%@"
+ "[ERROR] Force ingestion of the CloudDocs container failed with error %@%@"
+ "[WARNING] Clearing stale wants-data-unlinked on %@%@"
+ "[WARNING] resolveBookmarkDataToURL denied for %@: can't enforce symlink-free path resolution%@"
+ "br_reingest_cloudocs_container_fixup_block_invoke"
+ "connection is closed"
- "-[BRCXPCRegularIPCsClient(FPFSAdditions) getDefaultAppContainerItemForContainerID:recreateDocumentsIfNeeded:reply:]"
- "-[BRCXPCRegularIPCsClient(FPFSAdditions) getDefaultAppContainerItemForContainerID:recreateDocumentsIfNeeded:reply:]_block_invoke"
- "-[PQLConnection(BRCAdditions) registerFunction:nArgs:handler:error:]"
```
