## VoiceShortcuts

> `/System/Library/PrivateFrameworks/VoiceShortcuts.framework/VoiceShortcuts`

```diff

-5114.0.8.3.0
-  __TEXT.__text: 0x13f328
-  __TEXT.__objc_methlist: 0x5374
-  __TEXT.__const: 0x6c48
-  __TEXT.__dlopen_cstrs: 0x1e1
-  __TEXT.__oslogstring: 0xe94f
-  __TEXT.__swift5_typeref: 0x35a1
-  __TEXT.__swift5_fieldmd: 0x1888
-  __TEXT.__constg_swiftt: 0x22b4
-  __TEXT.__swift5_reflstr: 0x1551
+5206.0.6.502.0
+  __TEXT.__text: 0x14b29c
+  __TEXT.__objc_methlist: 0x5534
+  __TEXT.__const: 0x6da0
+  __TEXT.__dlopen_cstrs: 0x181
+  __TEXT.__oslogstring: 0xf15d
+  __TEXT.__swift5_typeref: 0x376b
+  __TEXT.__swift5_fieldmd: 0x1920
+  __TEXT.__constg_swiftt: 0x2324
+  __TEXT.__swift5_reflstr: 0x1661
   __TEXT.__swift5_builtin: 0x154
   __TEXT.__swift5_assocty: 0x690
-  __TEXT.__swift5_capture: 0x3180
-  __TEXT.__cstring: 0xe2ba
+  __TEXT.__swift5_capture: 0x33a0
+  __TEXT.__cstring: 0xe73b
   __TEXT.__swift5_proto: 0x448
-  __TEXT.__swift5_types: 0x208
-  __TEXT.__swift_as_entry: 0x328
-  __TEXT.__swift_as_ret: 0x324
-  __TEXT.__swift_as_cont: 0x750
+  __TEXT.__swift5_types: 0x210
+  __TEXT.__swift_as_entry: 0x340
+  __TEXT.__swift_as_ret: 0x340
+  __TEXT.__swift_as_cont: 0x778
   __TEXT.__swift5_protos: 0x4c
   __TEXT.__swift5_mpenum: 0x28
-  __TEXT.__gcc_except_tab: 0x838
+  __TEXT.__gcc_except_tab: 0x950
   __TEXT.__ustring: 0x44
-  __TEXT.__unwind_info: 0x4e90
-  __TEXT.__eh_frame: 0x8980
+  __TEXT.__unwind_info: 0x5040
+  __TEXT.__eh_frame: 0x8e68
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1d10
-  __DATA_CONST.__objc_classlist: 0x320
+  __DATA_CONST.__const: 0x1d78
+  __DATA_CONST.__objc_classlist: 0x328
   __DATA_CONST.__objc_catlist: 0x68
   __DATA_CONST.__objc_protolist: 0x2b8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x4478
+  __DATA_CONST.__objc_selrefs: 0x45a0
   __DATA_CONST.__objc_protorefs: 0xd0
   __DATA_CONST.__objc_superrefs: 0x190
   __DATA_CONST.__objc_arraydata: 0x40
-  __DATA_CONST.__got: 0x1888
-  __AUTH_CONST.__const: 0xab88
-  __AUTH_CONST.__cfstring: 0x3e20
-  __AUTH_CONST.__objc_const: 0x9d98
+  __DATA_CONST.__got: 0x18d8
+  __AUTH_CONST.__const: 0xb238
+  __AUTH_CONST.__cfstring: 0x4040
+  __AUTH_CONST.__objc_const: 0xa210
   __AUTH_CONST.__objc_intobj: 0xc0
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x20b8
+  __AUTH_CONST.__auth_got: 0x2160
   __AUTH.__objc_data: 0x830
-  __AUTH.__data: 0x11e0
-  __DATA.__objc_ivar: 0x3a4
-  __DATA.__data: 0x2650
+  __AUTH.__data: 0x12a8
+  __DATA.__objc_ivar: 0x3e8
+  __DATA.__data: 0x26d8
   __DATA.__bss: 0x47a0
   __DATA.__common: 0x18
   __DATA_DIRTY.__objc_data: 0x1490
-  __DATA_DIRTY.__data: 0x2a20
+  __DATA_DIRTY.__data: 0x2a10
   __DATA_DIRTY.__crash_info: 0x148
-  __DATA_DIRTY.__bss: 0x3450
+  __DATA_DIRTY.__bss: 0x3440
   __DATA_DIRTY.__common: 0x20
   - /System/Library/Frameworks/AppIntents.framework/AppIntents
   - /System/Library/Frameworks/CloudKit.framework/CloudKit

   - /usr/lib/swift/libswiftOSLog.dylib
   - /usr/lib/swift/libswiftObjectiveC.dylib
   - /usr/lib/swift/libswiftQuartzCore.dylib
-  - /usr/lib/swift/libswiftRegexBuilder.dylib
   - /usr/lib/swift/libswiftSpatial.dylib
   - /usr/lib/swift/libswiftUniformTypeIdentifiers.dylib
   - /usr/lib/swift/libswiftXPC.dylib

   - /usr/lib/swift/libswift_DarwinFoundation3.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 8053
-  Symbols:   5275
-  CStrings:  2212
+  Functions: 8307
+  Symbols:   5308
+  CStrings:  2260
 
Symbols:
+ +[VCDaemonDatabaseProvider loadActionKit]
+ -[VCCKShortcutSyncCoordinator checkIfExistingCoherenceSyncRecordsArePresentWithTimeout:error:]
+ -[VCCKShortcutSyncCoordinator containerContainsRecordOfType:withTimeout:error:]
+ -[VCCKShortcutSyncCoordinator handleSyncReadinessChange]
+ -[VCCKShortcutSyncCoordinator initWithDatabaseProvider:daemonTaskScheduler:cloudKitContainer:operationRunner:]
+ -[VCCKShortcutSyncCoordinator lastSyncVersionCheckFailed]
+ -[VCCKShortcutSyncCoordinator operationRunner]
+ -[VCCKShortcutSyncCoordinator setLastSyncVersionCheckFailed:]
+ -[VCCKShortcutSyncCoordinator syncVersionConsultingDatabase:withCloudKitTimeout:error:]
+ -[VCCKShortcutSyncCoordinator walrusStatus]
+ -[VCCKShortcutSyncService encryptedSchemaVersion]
+ -[VCCKShortcutSyncService fetchCycleChanged]
+ -[VCCKShortcutSyncService fetchCycleDeleted]
+ -[VCCKShortcutSyncService fetchCycleFailed]
+ -[VCCKShortcutSyncService fetchCycleFirstError]
+ -[VCCKShortcutSyncService fetchCycleNotApplied]
+ -[VCCKShortcutSyncService inFetchCycle]
+ -[VCCKShortcutSyncService initWithContainer:database:daemonTaskScheduler:applicationObserver:debuggingOptions:logger:encryptedSchemaVersion:]
+ -[VCCKShortcutSyncService noteRecordOutcome:recordType:identifier:reason:]
+ -[VCCKShortcutSyncService sendChangedWorkflowsForEventName:]
+ -[VCCKShortcutSyncService sendCycleChanged]
+ -[VCCKShortcutSyncService sendCycleDeleted]
+ -[VCCKShortcutSyncService sendCycleFailed]
+ -[VCCKShortcutSyncService sendCycleFirstError]
+ -[VCCKShortcutSyncService setEncryptedSchemaVersion:]
+ -[VCCKShortcutSyncService setFetchCycleChanged:]
+ -[VCCKShortcutSyncService setFetchCycleDeleted:]
+ -[VCCKShortcutSyncService setFetchCycleFailed:]
+ -[VCCKShortcutSyncService setFetchCycleFirstError:]
+ -[VCCKShortcutSyncService setFetchCycleNotApplied:]
+ -[VCCKShortcutSyncService setInFetchCycle:]
+ -[VCCKShortcutSyncService setSendCycleChanged:]
+ -[VCCKShortcutSyncService setSendCycleDeleted:]
+ -[VCCKShortcutSyncService setSendCycleFailed:]
+ -[VCCKShortcutSyncService setSendCycleFirstError:]
+ -[VCCKShortcutSyncService startObservingSyncNowRequests]
+ -[VCCKShortcutSyncService stopObservingSyncNowRequests]
+ -[VCCKShortcutSyncService updateEncryptedSchemaVersion:]
+ -[VCCompanionSyncService currentSessionChangeCount]
+ -[VCCompanionSyncService setCurrentSessionChangeCount:]
+ -[VCCompanionSyncService setSyncEventLogger:]
+ -[VCCompanionSyncService syncEventLogger]
+ -[WFConfiguredSystemActionMigrator updateActionsUsingTransform:]
+ GCC_except_table1003
+ GCC_except_table1053
+ GCC_except_table1055
+ GCC_except_table1059
+ GCC_except_table1084
+ GCC_except_table1101
+ GCC_except_table1105
+ GCC_except_table1190
+ GCC_except_table1196
+ GCC_except_table1198
+ GCC_except_table1201
+ GCC_except_table1202
+ GCC_except_table1207
+ GCC_except_table1258
+ GCC_except_table1308
+ GCC_except_table1314
+ GCC_except_table1326
+ GCC_except_table1332
+ GCC_except_table1347
+ GCC_except_table1380
+ GCC_except_table1402
+ GCC_except_table1420
+ GCC_except_table1422
+ GCC_except_table1426
+ GCC_except_table1444
+ GCC_except_table1447
+ GCC_except_table1461
+ GCC_except_table437
+ GCC_except_table450
+ GCC_except_table524
+ GCC_except_table604
+ GCC_except_table605
+ GCC_except_table618
+ GCC_except_table658
+ GCC_except_table817
+ GCC_except_table951
+ GCC_except_table977
+ GCC_except_table983
+ GCC_except_table985
+ _CKStringFromAccountStatus
+ _OBJC_CLASS_$_CHSWidget
+ _OBJC_CLASS_$_CKSyncEngineDidFetchRecordZoneChangesEvent
+ _OBJC_CLASS_$_INAppDescriptor
+ _OBJC_CLASS_$_INAppResolver
+ _OBJC_IVAR_$_VCCKShortcutSyncCoordinator._lastSyncVersionCheckFailed
+ _OBJC_IVAR_$_VCCKShortcutSyncCoordinator._operationRunner
+ _OBJC_IVAR_$_VCCKShortcutSyncCoordinator._walrusStatus
+ _OBJC_IVAR_$_VCCKShortcutSyncService._encryptedSchemaVersion
+ _OBJC_IVAR_$_VCCKShortcutSyncService._fetchCycleChanged
+ _OBJC_IVAR_$_VCCKShortcutSyncService._fetchCycleDeleted
+ _OBJC_IVAR_$_VCCKShortcutSyncService._fetchCycleFailed
+ _OBJC_IVAR_$_VCCKShortcutSyncService._fetchCycleFirstError
+ _OBJC_IVAR_$_VCCKShortcutSyncService._fetchCycleNotApplied
+ _OBJC_IVAR_$_VCCKShortcutSyncService._inFetchCycle
+ _OBJC_IVAR_$_VCCKShortcutSyncService._sendCycleChanged
+ _OBJC_IVAR_$_VCCKShortcutSyncService._sendCycleDeleted
+ _OBJC_IVAR_$_VCCKShortcutSyncService._sendCycleFailed
+ _OBJC_IVAR_$_VCCKShortcutSyncService._sendCycleFirstError
+ _OBJC_IVAR_$_VCCKShortcutSyncService._syncNowToken
+ _OBJC_IVAR_$_VCCompanionSyncService._currentSessionChangeCount
+ _OBJC_IVAR_$_VCCompanionSyncService._syncEventLogger
+ _SecTaskCopySigningIdentifier
+ _WFCloudKitSyncVersionCoherence
+ _WFCloudKitSyncVersionLegacy
+ _WFDebugViewExpectedEncryptedSchemaVersion
+ _WFLogCategoryHomescreen
+ _WFSyncNowRequested
+ _WFSystemShortcutTypeIdentifier
+ __DATA__TtC14VoiceShortcuts27VCAppReplacementCoordinator
+ __IVARS__TtC14VoiceShortcuts27VCAppReplacementCoordinator
+ __METACLASS_DATA__TtC14VoiceShortcuts27VCAppReplacementCoordinator
+ __OBJC_$_CLASS_METHODS_VCDaemonDatabaseProvider
+ ___56-[VCCKShortcutSyncService startObservingSyncNowRequests]_block_invoke
+ ___56-[VCCKShortcutSyncService updateEncryptedSchemaVersion:]_block_invoke
+ ___56-[VCCKShortcutSyncService updateEncryptedSchemaVersion:]_block_invoke_2
+ ___79-[VCCKShortcutSyncCoordinator containerContainsRecordOfType:withTimeout:error:]_block_invoke
+ ___79-[VCCKShortcutSyncCoordinator containerContainsRecordOfType:withTimeout:error:]_block_invoke_2
+ ___87-[VCCKShortcutSyncCoordinator syncVersionConsultingDatabase:withCloudKitTimeout:error:]_block_invoke
+ ___block_descriptor_157_e8_32s40s_e26_"NSMutableDictionary"8?0ls32l8s40l8
+ ___block_descriptor_40_e8_32w_e8_v12?0i8lw32l8
+ ___block_descriptor_48_e8_32s40r_e35_v24?0"CKQueryCursor"8"NSError"16lr40l8s32l8
+ ___block_descriptor_48_e8_32s_e5_v8?0ls32l8
+ ___block_descriptor_64_e8_32s40s48r56r_e35_v24?0"CKAccountInfo"8"NSError"16ls32l8s40l8r48l8r56l8
+ ___block_descriptor_72_e8_32s40s48s56r64r_e29_v24?0"NSArray"8"NSError"16lr56l8s32l8s40l8s48l8r64l8
+ ___kCFBooleanFalse
+ ___swift_closure_destructor.109Tm
+ ___swift_closure_destructor.14Tm
+ ___swift_closure_destructor.17Tm
+ ___swift_closure_destructor.31Tm
+ ___swift_closure_destructor.5Tm
+ ___swift_memcpy25_8
+ __dispatch_main_q
+ _getWFSystemShortcutLogObject
+ _notify_cancel
+ _notify_register_dispatch
+ _objc_sync_enter
+ _objc_sync_exit
+ _symbolic Ig_
+ _symbolic SDySo19WFUnifiedTriggerKeyCSSG
+ _symbolic SS3key_yp5valuet
+ _symbolic SS______pIegHgzo_ s5ErrorP
+ _symbolic SS_ypt
+ _symbolic SSyt______pIegHnrzo_ s5ErrorP
+ _symbolic SaySo9CHSWidgetCG
+ _symbolic Say______pG So26CHSWidgetConfigurationHostP
+ _symbolic ScCy___________pG 14VoiceShortcuts31SystemShortcutOrphanCleanupTaskC22ConfiguredWidgetTokens33_C75A3AE832D6F3623086BA112804A96ELLV s5ErrorP
+ _symbolic ShySSGSo10WFDatabaseCIeggg_
+ _symbolic ShySSGSo10WFDatabaseCytIegnnr_
+ _symbolic ShySo19WFUnifiedTriggerKeyCG
+ _symbolic So11LNValueTypeCm
+ _symbolic So20WFWorkflowCollectionC
+ _symbolic _____ 14VoiceShortcuts27VCAppReplacementCoordinatorC
+ _symbolic _____ 14VoiceShortcuts31SystemShortcutOrphanCleanupTaskC22ConfiguredWidgetTokens33_C75A3AE832D6F3623086BA112804A96ELLV
+ _symbolic _____ 19VoiceShortcutClient14AppReplacementC
+ _symbolic _____3key_yp5valuet So15WFNewTriggerKeya
+ _symbolic _____3key_yp5valuet So19WFWorkflowActionKeya
+ _symbolic _____Sg 14VoiceShortcuts27VCAppReplacementCoordinatorC
+ _symbolic ______p 11WorkflowKit28WFTriggerRegistrationStoringP
+ _symbolic ______ypt So15WFNewTriggerKeya
+ _symbolic ______ypt So19WFWorkflowActionKeya
+ _symbolic ______yptSg So15WFNewTriggerKeya
+ _symbolic ______yptSg So19WFWorkflowActionKeya
+ _symbolic _____ySS_yptG s23_ContiguousArrayStorageC
+ _symbolic _____ySo19WFUnifiedTriggerKeyCG s11_SetStorageC
+ _symbolic _____ySo19WFUnifiedTriggerKeyCSSG s17_NativeDictionaryV
+ _symbolic _____ySsG s23_ContiguousArrayStorageC
+ _symbolic _____y______yptG s23_ContiguousArrayStorageC So15WFNewTriggerKeya
+ _symbolic _____y______yptG s23_ContiguousArrayStorageC So19WFWorkflowActionKeya
+ _symbolic _____y_____ypG s18_DictionaryStorageC So19WFWorkflowActionKeya
+ _symbolic ySSYaKc
+ _symbolic yShySSG_So10WFDatabaseCtc
+ _type_layout_string 14VoiceShortcuts31SystemShortcutOrphanCleanupTaskC22ConfiguredWidgetTokens33_C75A3AE832D6F3623086BA112804A96ELLV
+ _type_layout_string SC11VCErrorCodeLeV
+ _type_layout_string So14WFEventInfoKeya
- -[VCCKShortcutSyncCoordinator checkIfExistingCoherenceSyncRecordsArePresent]
- -[VCCKShortcutSyncCoordinator containerContainsRecordOfType:]
- -[VCCKShortcutSyncCoordinator handleWalrusStatusDidChange]
- -[VCCKShortcutSyncCoordinator migrateToCoherenceSyncIfPossible:]
- -[VCCKShortcutSyncService initWithContainer:database:daemonTaskScheduler:applicationObserver:debuggingOptions:logger:]
- -[VCCKShortcutSyncService sendChangedWorkflows]
- -[VCMetricSubmitter hasSeenAutoShortcutsSections]
- GCC_except_table1051
- GCC_except_table1068
- GCC_except_table1072
- GCC_except_table1098
- GCC_except_table1157
- GCC_except_table1163
- GCC_except_table1165
- GCC_except_table1168
- GCC_except_table1169
- GCC_except_table1174
- GCC_except_table1225
- GCC_except_table1271
- GCC_except_table1275
- GCC_except_table1289
- GCC_except_table1294
- GCC_except_table1304
- GCC_except_table1310
- GCC_except_table1346
- GCC_except_table1364
- GCC_except_table1368
- GCC_except_table1382
- GCC_except_table1388
- GCC_except_table1409
- GCC_except_table1423
- GCC_except_table389
- GCC_except_table494
- GCC_except_table575
- GCC_except_table576
- GCC_except_table589
- GCC_except_table600
- GCC_except_table788
- GCC_except_table922
- GCC_except_table948
- GCC_except_table954
- GCC_except_table956
- GCC_except_table974
- _AssistantServicesLibraryCore.frameworkLibrary
- _OUTLINED_FUNCTION_290
- _OUTLINED_FUNCTION_291
- _OUTLINED_FUNCTION_292
- _OUTLINED_FUNCTION_293
- _OUTLINED_FUNCTION_294
- _OUTLINED_FUNCTION_295
- _OUTLINED_FUNCTION_296
- _OUTLINED_FUNCTION_297
- _OUTLINED_FUNCTION_298
- _OUTLINED_FUNCTION_299
- _OUTLINED_FUNCTION_300
- _OUTLINED_FUNCTION_301
- _OUTLINED_FUNCTION_302
- _OUTLINED_FUNCTION_303
- _OUTLINED_FUNCTION_304
- _OUTLINED_FUNCTION_305
- _OUTLINED_FUNCTION_306
- _OUTLINED_FUNCTION_307
- _OUTLINED_FUNCTION_308
- _OUTLINED_FUNCTION_309
- _OUTLINED_FUNCTION_310
- _OUTLINED_FUNCTION_311
- _OUTLINED_FUNCTION_312
- _OUTLINED_FUNCTION_313
- _OUTLINED_FUNCTION_314
- _OUTLINED_FUNCTION_315
- _OUTLINED_FUNCTION_316
- _OUTLINED_FUNCTION_317
- _OUTLINED_FUNCTION_318
- _OUTLINED_FUNCTION_319
- _OUTLINED_FUNCTION_320
- _OUTLINED_FUNCTION_321
- _OUTLINED_FUNCTION_322
- _OUTLINED_FUNCTION_323
- _OUTLINED_FUNCTION_324
- _OUTLINED_FUNCTION_325
- _OUTLINED_FUNCTION_326
- _OUTLINED_FUNCTION_327
- _OUTLINED_FUNCTION_328
- _OUTLINED_FUNCTION_329
- _OUTLINED_FUNCTION_330
- _OUTLINED_FUNCTION_331
- _OUTLINED_FUNCTION_332
- _OUTLINED_FUNCTION_333
- _OUTLINED_FUNCTION_334
- _OUTLINED_FUNCTION_335
- _OUTLINED_FUNCTION_336
- _OUTLINED_FUNCTION_337
- _OUTLINED_FUNCTION_338
- _OUTLINED_FUNCTION_339
- _OUTLINED_FUNCTION_340
- _OUTLINED_FUNCTION_341
- _OUTLINED_FUNCTION_342
- _OUTLINED_FUNCTION_343
- _OUTLINED_FUNCTION_344
- _OUTLINED_FUNCTION_345
- _OUTLINED_FUNCTION_346
- _OUTLINED_FUNCTION_347
- _OUTLINED_FUNCTION_348
- _OUTLINED_FUNCTION_349
- _OUTLINED_FUNCTION_350
- _OUTLINED_FUNCTION_351
- _OUTLINED_FUNCTION_352
- _OUTLINED_FUNCTION_353
- _OUTLINED_FUNCTION_354
- _OUTLINED_FUNCTION_355
- _OUTLINED_FUNCTION_356
- _OUTLINED_FUNCTION_357
- _OUTLINED_FUNCTION_358
- _WFLastViewedAutoShortcutsAtTimeKey
- _WFWalrusEnabledKey
- ___61-[VCCKShortcutSyncCoordinator containerContainsRecordOfType:]_block_invoke
- ___61-[VCCKShortcutSyncCoordinator containerContainsRecordOfType:]_block_invoke_2
- ___64-[VCCKShortcutSyncCoordinator migrateToCoherenceSyncIfPossible:]_block_invoke
- ___AssistantServicesLibraryCore_block_invoke
- ___block_descriptor_158_e8_32s40s_e26_"NSMutableDictionary"8?0ls32l8s40l8
- ___block_descriptor_40_e8_32s_e35_v24?0"CKQueryCursor"8"NSError"16ls32l8
- ___block_descriptor_56_e8_32s40s48r_e29_v24?0"NSArray"8"NSError"16ls32l8s40l8r48l8
- ___block_descriptor_64_e8_32s40s48r56r_e35_v24?0"CKAccountInfo"8"NSError"16ls32l8r48l8s40l8r56l8
- ___getAFVisualIntelligenceCameraRestrictedSymbolLoc_block_invoke
- ___swift_closure_destructor.12Tm
- ___swift_closure_destructor.198Tm
- ___swift_closure_destructor.38Tm
- ___swift_closure_destructor.63Tm
- ___swift_closure_destructor.99Tm
- _audit_stringAssistantServices
- _getAFVisualIntelligenceCameraRestrictedSymbolLoc.ptr
- _swift_task_immediate
- _swift_task_isCurrentExecutorWithFlags
- _symbolic SbIegd_
- _symbolic ScCyShy_____G______pG 10Foundation4UUIDV s5ErrorP
- _symbolic _____ 11WorkflowKit26WFTriggerRegistrationStoreC
- _symbolic _____Iegd_ s5Int32V
- _symbolic _____Iegr_ s5Int32V
- _symbolic _____ySSG s20CollectionDifferenceV
- _symbolic _____ySS_G s20CollectionDifferenceV6ChangeO
- _symbolic _____y_____G s23_ContiguousArrayStorageC 10Foundation4UUIDV
- _symbolic _____y_____ySS_GG s23_ContiguousArrayStorageC s20CollectionDifferenceV6ChangeO
- _type_layout_string SC19WFDatabaseErrorCodeLeV
- _type_layout_string So16VCXPCEventStreama
CStrings:
+ " in root instead"
+ " in the system actions"
+ " isn't installed"
+ "%s Application moved into foreground, updating account status or sync service"
+ "%s Coherence Sync migration check hit an error: %{public}@"
+ "%s Encrypted schema version changed from %ld to %ld"
+ "%s Failed to resolve system shortcut %{public}@: %{public}@"
+ "%s Should show Visual Intelligence: VI enabled: %@"
+ "%s Successfully fetched iCloud account info: %@, status = %@"
+ "%s Sync now requested from the debug menu, performing immediate sync"
+ "%s Updated system action type: %@ with the transform, success: %i"
+ "%s Walrus status is unknown (%{public}@), not creating new sync service"
+ "%s iCloud account changed, resetting flags for sync availability."
+ ", unavailable resources: ["
+ "-[VCCKShortcutSyncCoordinator syncVersionConsultingDatabase:withCloudKitTimeout:error:]"
+ "-[VCCKShortcutSyncService sendChangedWorkflowsForEventName:]"
+ "-[VCCKShortcutSyncService startObservingSyncNowRequests]_block_invoke"
+ "-[VCCKShortcutSyncService updateEncryptedSchemaVersion:]"
+ "-[WFConfiguredSystemActionMigrator updateActionsUsingTransform:]"
+ "-[WFSystemShortcutService runSystemShortcutWithToken:bundleIdentifier:reply:]"
+ "Coherence Sync migration check hit an error choosing sync version. %@:%ld"
+ "Could not extract a system shortcut token from a matching value"
+ "Couldn't replace "
+ "Deleted the app shortcut domain of replaced app %{public}s"
+ "Deleting %{public}ld stale system shortcut tokens (stored: %{public}ld, active: %{public}ld)"
+ "Did not get a response to device records request."
+ "Did not get a response to request."
+ "Failed to initialize VCAppReplacementCoordinator: missing the Spotlight sync service or the system action migrator. App Replacement requests will not be handled."
+ "Failed to read configured widgets: %@"
+ "Failed to replace app %{public}s in shortcut - %{public}s: %{public}s"
+ "Fetched %{public}ld active system shortcut tokens from configured widgets: %{public}s"
+ "Fetched %{public}ld stored system shortcut tokens: %{public}s"
+ "Finished updating trigger registration with no changes. Skipped: %{public}ld. Total active: %{public}ld."
+ "Finished updating trigger registration. Registered: %{public}ld, re-registered: %{public}ld, unregistered: %{public}ld, skipped: %{public}ld, failed: %{public}ld. Total active: %{public}ld."
+ "Found a system shortcut token under value type %{public}s"
+ "Ignoring indexer prewarm request from %{public}s: feature flag disabled"
+ "Indexer prewarm requested by %{public}s"
+ "Local categories (%{public}s) do not match remote categories (%{public}s)"
+ "Read %{public}ld widget hosts, %{public}ld configured widgets, %{public}ld uninspectable"
+ "Reading configured widgets returned neither hosts nor an error"
+ "Received unregistered events for %{public}ld apps, confirmed inactive, entries kept: %s, ignored as still active: %s"
+ "Reconciliation added folder %{public}s"
+ "Reconciliation failed to add shortcut "
+ "Reconciliation failed to add shortcut %{public}s to category %{public}s, should be unreachable."
+ "Reconciliation: can't find folder "
+ "Reconciliation: can't find folder %{public}s, putting %{public}s in root instead."
+ "Reconciliation: couldn't get shortcuts for folder "
+ "Reconciliation: throwing on getting shortcuts from a folder ID (%{public}s) we got from the same library should be unreachable. \n%s"
+ "Reconciling shortcuts in %{public}s."
+ "Reconciling shortcuts in folder %{public}s."
+ "Replaced app %{public}s with %{public}s in %ld shortcuts, %ld failed"
+ "Replacement app %{public}s isn't installed; leaving shortcuts as they are"
+ "Shortcuts in %{public}s don't need to be reconciled."
+ "Shortcuts in folder %{public}s don't need to be reconciled."
+ "Skipping orphan cleanup: %{public}ld system shortcut values and %{public}ld widgets could not be inspected"
+ "Skipping orphan cleanup: no active tokens found for %{public}ld stored tokens"
+ "Skipping trigger with identifier: %{public}s, key: %{public}@ | %{public}s."
+ "Unable to fetch iCloud account details"
+ "Unrecognized system shortcut value type identifier %{public}s"
+ "Updating web clips for %ld shortcuts that moved to %{public}s"
+ "VCCKShortcutSyncService.encryptedSchemaVersionChanged"
+ "Widget intent %s from %s has no link action to inspect"
+ "], unconfigured parameters: ["
+ "account info fetch failed: %@:%ld"
+ "account info fetch returned an error: %@:%ld"
+ "account status changed: %@ -> %@"
+ "coherence"
+ "com.apple.shortcuts.WFTriggerRegistrar.registration"
+ "com.apple.shortcuts.app-replacement"
+ "could not build WFNewTrigger"
+ "could not safely choose sync 1 or sync 2"
+ "encrypted schema version changed: %ld -> %ld"
+ "fetched folder %@ with newer encrypted schema version %lld, leaving it alone"
+ "fetched workflow %@ with newer encrypted schema version %lld, leaving it alone"
+ "folder"
+ "legacy"
+ "logUninstalledAppsForSystemShortcutEntries"
+ "not starting sync service: walrus status unknown"
+ "searchAttributionAppBundleIdentifier"
+ "up to date"
+ "update encrypted schema version to %ld"
+ "v12@?0i8"
+ "walrus status changed: %@ -> %@"
+ "workflow"
- "%s Application moved into foreground, updating account status"
- "%s Error fetching device records: %{public}@"
- "%s Handling CloudKit Walrus status change, walrusEnabled = %d"
- "%s Should show Visual Intelligence: AI enabled: %@ VI enabled: %@"
- "%s Successfully fetched iCloud account info: %@, status = %ld"
- "%s Walrus status did change, but we couldn't find a database to update: %@"
- "%s iCloud account changed, resetting flags for sync unavailable message"
- "-[VCCKShortcutSyncCoordinator handleWalrusStatusDidChange]"
- "-[VCCKShortcutSyncCoordinator migrateToCoherenceSyncIfPossible:]"
- "-[VCCKShortcutSyncCoordinator migrateToCoherenceSyncIfPossible:]_block_invoke"
- "-[VCCKShortcutSyncService sendChangedWorkflows]"
- "AFVisualIntelligenceCameraRestricted"
- "BOOL soft_AFVisualIntelligenceCameraRestricted(void)"
- "Cleaned up system shortcut entries for %ld uninstalled apps"
- "Deleting %ld stale system shortcut tokens"
- "Failed to cleanup entries for uninstalled apps: %@"
- "Fetched %ld active system shortcut tokens from configured widgets"
- "Fetched %ld stored system shortcut tokens"
- "Finished updating trigger registration. Registered: %{public}ld, re-registered: %{public}ld, unregistered: %{public}ld, skipped: %{public}ld. Total active: %{public}ld."
- "Inserted folder %s not found in local library."
- "Local categories (%s) do not match remote categories (%s)"
- "Reconciling shortcuts in %s."
- "Reconciling shortcuts in folder %s."
- "Shortcuts in %s don't need to be reconciled."
- "Shortcuts in folder %s don't need to be reconciled."
- "Skipping trigger with identifier: %{public}s, key: %{public}@ | isAvailable: %{bool,public}d, isValid: %{bool,public}d."
- "autoShortcutsSectionsViewed"
- "cleanupUninstalledAppSystemShortcutEntries"
- "com.apple.shortcuts.walrus"
- "conflicted stored value: "
- "conflicted workflow: %@ (reason: %@)"
- "held stored value pending MCV: "
- "ignored stored value: "
- "ignored workflow: %@ (reason: %@)"
- "softlink:o:path:/System/Library/PrivateFrameworks/AssistantServices.framework/AssistantServices"
- "void *AssistantServicesLibrary(void)"
```
