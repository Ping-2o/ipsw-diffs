## VoiceShortcuts

> `/System/Library/PrivateFrameworks/VoiceShortcuts.framework/VoiceShortcuts`

```diff

-5037.109.0.0.0
-  __TEXT.__text: 0x149f94
-  __TEXT.__objc_methlist: 0x568c
-  __TEXT.__const: 0x6918
-  __TEXT.__dlopen_cstrs: 0x1e1
-  __TEXT.__oslogstring: 0xfd79
-  __TEXT.__swift5_typeref: 0x350b
-  __TEXT.__swift5_fieldmd: 0x1834
-  __TEXT.__constg_swiftt: 0x223c
-  __TEXT.__swift5_reflstr: 0x1541
-  __TEXT.__swift5_builtin: 0x140
-  __TEXT.__swift5_assocty: 0x618
-  __TEXT.__swift5_capture: 0x2ee8
-  __TEXT.__cstring: 0xec22
-  __TEXT.__swift5_proto: 0x410
-  __TEXT.__swift5_types: 0x1f8
-  __TEXT.__swift_as_entry: 0x328
-  __TEXT.__swift_as_ret: 0x344
-  __TEXT.__swift_as_cont: 0x79c
+5301.0.1.0.0
+  __TEXT.__text: 0x154144
+  __TEXT.__objc_methlist: 0x551c
+  __TEXT.__const: 0x6f40
+  __TEXT.__dlopen_cstrs: 0x181
+  __TEXT.__swift5_typeref: 0x38a1
+  __TEXT.__oslogstring: 0xf35d
+  __TEXT.__cstring: 0xe86b
+  __TEXT.__swift5_fieldmd: 0x19a0
+  __TEXT.__constg_swiftt: 0x2384
+  __TEXT.__swift5_reflstr: 0x1721
+  __TEXT.__swift5_builtin: 0x168
+  __TEXT.__swift5_assocty: 0x6a8
+  __TEXT.__swift5_capture: 0x3448
+  __TEXT.__swift5_proto: 0x450
+  __TEXT.__swift5_types: 0x21c
+  __TEXT.__swift_as_entry: 0x34c
+  __TEXT.__swift_as_ret: 0x34c
+  __TEXT.__swift_as_cont: 0x790
   __TEXT.__swift5_protos: 0x4c
   __TEXT.__swift5_mpenum: 0x28
-  __TEXT.__gcc_except_tab: 0x90c
+  __TEXT.__gcc_except_tab: 0x950
   __TEXT.__ustring: 0x44
-  __TEXT.__unwind_info: 0x4f88
-  __TEXT.__eh_frame: 0x8dd8
+  __TEXT.__unwind_info: 0x51d8
+  __TEXT.__eh_frame: 0x9318
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1e68
-  __DATA_CONST.__objc_classlist: 0x310
-  __DATA_CONST.__objc_catlist: 0x110
+  __DATA_CONST.__const: 0x1da8
+  __DATA_CONST.__objc_classlist: 0x328
+  __DATA_CONST.__objc_catlist: 0x68
   __DATA_CONST.__objc_protolist: 0x2b8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x4880
+  __DATA_CONST.__objc_selrefs: 0x45a8
   __DATA_CONST.__objc_protorefs: 0xd0
-  __DATA_CONST.__objc_superrefs: 0x180
+  __DATA_CONST.__objc_superrefs: 0x190
   __DATA_CONST.__objc_arraydata: 0x40
-  __DATA_CONST.__got: 0x1a28
-  __AUTH_CONST.__const: 0xa5d8
-  __AUTH_CONST.__cfstring: 0x3f40
-  __AUTH_CONST.__objc_const: 0xa0d8
+  __DATA_CONST.__got: 0x18e8
+  __AUTH_CONST.__const: 0xb530
+  __AUTH_CONST.__cfstring: 0x4040
+  __AUTH_CONST.__objc_const: 0xa200
   __AUTH_CONST.__objc_intobj: 0xc0
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x2110
-  __AUTH.__objc_data: 0x8b0
-  __AUTH.__data: 0x1400
-  __DATA.__objc_ivar: 0x394
-  __DATA.__data: 0x2800
-  __DATA.__bss: 0x46c0
-  __DATA.__common: 0x10
-  __DATA_DIRTY.__objc_data: 0x13c0
-  __DATA_DIRTY.__data: 0x2558
+  __AUTH_CONST.__auth_got: 0x2220
+  __AUTH.__objc_data: 0x838
+  __AUTH.__data: 0x12a8
+  __DATA.__objc_ivar: 0x3e4
+  __DATA.__data: 0x2788
+  __DATA.__bss: 0x48a0
+  __DATA.__common: 0x18
+  __DATA_DIRTY.__objc_data: 0x1490
+  __DATA_DIRTY.__data: 0x2a20
   __DATA_DIRTY.__crash_info: 0x148
-  __DATA_DIRTY.__bss: 0x2e40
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
-  UUID: 69E793FA-603D-37AA-ACFE-59164CEF0324
-  Functions: 8058
-  Symbols:   5418
-  CStrings:  2309
+  UUID: E3C0A65E-CE65-3C8A-9852-FC7ABE30DCE7
+  Functions: 8504
+  Symbols:   5337
+  CStrings:  2272
 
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
+ -[VCCKShortcutSyncService setSyncLogUploadDebouncer:]
+ -[VCCKShortcutSyncService startObservingSyncNowRequests]
+ -[VCCKShortcutSyncService stopObservingSyncNowRequests]
+ -[VCCKShortcutSyncService syncLogUploadDebouncer]
+ -[VCCKShortcutSyncService updateEncryptedSchemaVersion:]
+ -[VCCKShortcutSyncService uploadSyncLogsFromDebouncer:]
+ -[VCCompanionSyncService currentSessionChangeCount]
+ -[VCCompanionSyncService setCurrentSessionChangeCount:]
+ -[VCCompanionSyncService setSyncEventLogger:]
+ -[VCCompanionSyncService syncEventLogger]
+ -[WFConfiguredSystemActionMigrator updateActionsUsingTransform:]
+ -[WFTriggerEventRunner completeInFlightRunForTestingWithClient:error:cancelled:]
+ -[WFTriggerEventRunner handleFinishedRunForClient:error:cancelled:]
+ -[WFTriggerEventRunner init]
+ -[WFTriggerEventRunner numberOfRunsInFlight]
+ -[WFTriggerEventRunner registerInFlightRunForTestingWithClient:triggerKey:workflowIdentifier:startDate:]
+ -[WFTriggerEventRunner takeInFlightRunForClient:]
+ -[WFTriggerInFlightRun .cxx_destruct]
+ -[WFTriggerInFlightRun client]
+ -[WFTriggerInFlightRun eventInfo]
+ -[WFTriggerInFlightRun initWithClient:triggerKey:workflowIdentifier:eventInfo:runEvent:startDate:]
+ -[WFTriggerInFlightRun runEvent]
+ -[WFTriggerInFlightRun startDate]
+ -[WFTriggerInFlightRun triggerKey]
+ -[WFTriggerInFlightRun workflowIdentifier]
+ -[WFTriggerNotificationScheduler isHiddenTriggerKey:]
+ GCC_except_table1001
+ GCC_except_table1051
+ GCC_except_table1053
+ GCC_except_table1057
+ GCC_except_table1082
+ GCC_except_table1099
+ GCC_except_table1103
+ GCC_except_table1188
+ GCC_except_table1194
+ GCC_except_table1196
+ GCC_except_table1199
+ GCC_except_table1200
+ GCC_except_table1205
+ GCC_except_table1256
+ GCC_except_table1306
+ GCC_except_table1312
+ GCC_except_table1324
+ GCC_except_table1330
+ GCC_except_table1340
+ GCC_except_table1345
+ GCC_except_table1382
+ GCC_except_table1400
+ GCC_except_table1404
+ GCC_except_table1418
+ GCC_except_table1420
+ GCC_except_table1424
+ GCC_except_table1442
+ GCC_except_table1445
+ GCC_except_table1459
+ GCC_except_table231
+ GCC_except_table303
+ GCC_except_table325
+ GCC_except_table411
+ GCC_except_table437
+ GCC_except_table450
+ GCC_except_table524
+ GCC_except_table604
+ GCC_except_table605
+ GCC_except_table618
+ GCC_except_table629
+ GCC_except_table658
+ GCC_except_table817
+ GCC_except_table89
+ GCC_except_table90
+ GCC_except_table949
+ GCC_except_table975
+ GCC_except_table981
+ GCC_except_table983
+ _CKStringFromAccountStatus
+ _OBJC_CLASS_$_CHSWidget
+ _OBJC_CLASS_$_CKSyncEngineDidFetchRecordZoneChangesEvent
+ _OBJC_CLASS_$_INAppDescriptor
+ _OBJC_CLASS_$_INAppResolver
+ _OBJC_CLASS_$_NSJSONSerialization
+ _OBJC_CLASS_$_WFDateComponentsPickerParameter
+ _OBJC_CLASS_$_WFDateComponentsSubstitutableState
+ _OBJC_CLASS_$_WFTriggerInFlightRun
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
+ _OBJC_IVAR_$_VCCKShortcutSyncService._syncLogUploadDebouncer
+ _OBJC_IVAR_$_VCCKShortcutSyncService._syncNowToken
+ _OBJC_IVAR_$_VCCompanionSyncService._currentSessionChangeCount
+ _OBJC_IVAR_$_VCCompanionSyncService._syncEventLogger
+ _OBJC_IVAR_$_WFTriggerEventRunner._inFlightRuns
+ _OBJC_IVAR_$_WFTriggerEventRunner._lock
+ _OBJC_IVAR_$_WFTriggerInFlightRun._client
+ _OBJC_IVAR_$_WFTriggerInFlightRun._eventInfo
+ _OBJC_IVAR_$_WFTriggerInFlightRun._runEvent
+ _OBJC_IVAR_$_WFTriggerInFlightRun._startDate
+ _OBJC_IVAR_$_WFTriggerInFlightRun._triggerKey
+ _OBJC_IVAR_$_WFTriggerInFlightRun._workflowIdentifier
+ _OBJC_METACLASS_$_WFTriggerInFlightRun
+ _SecTaskCopySigningIdentifier
+ _VCInstallationStateOfAppWithIdentifier
+ _VCMayBeRestoringApps
+ _WFCloudKitSyncVersionCoherence
+ _WFCloudKitSyncVersionLegacy
+ _WFDebugViewExpectedEncryptedSchemaVersion
+ _WFLogCategoryHomescreen
+ _WFNotificationUserInfoForTriggerKeys
+ _WFRunnerDefaultMaxRunTimeSeconds
+ _WFSyncNowRequested
+ _WFSystemShortcutTypeIdentifier
+ _WFWorkflowRunOutcomeForRunError
+ __DATA__TtC14VoiceShortcuts27VCAppReplacementCoordinator
+ __DATA__TtCC14VoiceShortcuts18WFTriggerRegistrar31ResourceAvailabilityEventSource
+ __INSTANCE_METHODS__TtCC14VoiceShortcuts18WFTriggerRegistrar31ResourceAvailabilityEventSource
+ __IVARS__TtC14VoiceShortcuts27VCAppReplacementCoordinator
+ __IVARS__TtCC14VoiceShortcuts18WFTriggerRegistrar31ResourceAvailabilityEventSource
+ __METACLASS_DATA__TtC14VoiceShortcuts27VCAppReplacementCoordinator
+ __METACLASS_DATA__TtCC14VoiceShortcuts18WFTriggerRegistrar31ResourceAvailabilityEventSource
+ __OBJC_$_CLASS_METHODS_VCDaemonDatabaseProvider
+ __OBJC_$_INSTANCE_METHODS_WFTriggerInFlightRun
+ __OBJC_$_INSTANCE_VARIABLES_WFTriggerInFlightRun
+ __OBJC_$_PROP_LIST_WFTriggerInFlightRun
+ __OBJC_CLASS_RO_$_WFTriggerInFlightRun
+ __OBJC_METACLASS_RO_$_WFTriggerInFlightRun
+ ___55-[VCCKShortcutSyncService uploadSyncLogsFromDebouncer:]_block_invoke
+ ___56-[VCCKShortcutSyncService startObservingSyncNowRequests]_block_invoke
+ ___56-[VCCKShortcutSyncService updateEncryptedSchemaVersion:]_block_invoke
+ ___56-[VCCKShortcutSyncService updateEncryptedSchemaVersion:]_block_invoke_2
+ ___79-[VCCKShortcutSyncCoordinator containerContainsRecordOfType:withTimeout:error:]_block_invoke
+ ___79-[VCCKShortcutSyncCoordinator containerContainsRecordOfType:withTimeout:error:]_block_invoke_2
+ ___87-[VCCKShortcutSyncCoordinator syncVersionConsultingDatabase:withCloudKitTimeout:error:]_block_invoke
+ ___block_descriptor_157_e8_32s40s_e26_"NSMutableDictionary"8?0ls32l8s40l8
+ ___block_descriptor_40_e8_32s_e20_v20?0B8"NSError"12ls32l8
+ ___block_descriptor_40_e8_32w_e8_v12?0i8lw32l8
+ ___block_descriptor_48_e8_32s40r_e35_v24?0"CKQueryCursor"8"NSError"16lr40l8s32l8
+ ___block_descriptor_48_e8_32s_e5_v8?0ls32l8
+ ___block_descriptor_64_e8_32s40s48r56r_e35_v24?0"CKAccountInfo"8"NSError"16ls32l8s40l8r48l8r56l8
+ ___block_descriptor_72_e8_32s40s48s56r64r_e29_v24?0"NSArray"8"NSError"16lr56l8s32l8s40l8s48l8r64l8
+ ___swift_closure_destructor.109Tm
+ ___swift_closure_destructor.14Tm
+ ___swift_closure_destructor.17Tm
+ ___swift_closure_destructor.31Tm
+ ___swift_closure_destructor.538Tm
+ ___swift_memcpy25_8
+ __dispatch_main_q
+ _associated conformance 14VoiceShortcuts18WFTriggerRegistrarC31ResourceAvailabilityEventSourceCAA06DaemongH0AA0G0AaFP_AA0iG0
+ _associated conformance 14VoiceShortcuts18WFTriggerRegistrarC42ResourceAvailabilityChangedEventDescriptorVAA06DaemonhI0AA0H0AaFP_AA0jH0
+ _associated conformance 14VoiceShortcuts18WFTriggerRegistrarC42ResourceAvailabilityChangedEventDescriptorVSHAASQ
+ _associated conformance SC11VCErrorCodeLeV10Foundation13CustomNSErrorSCs5Error
+ _associated conformance SC11VCErrorCodeLeV10Foundation21_BridgedStoredNSErrorSC0B0AcDP_8RawValueSYs17FixedWidthInteger
+ _associated conformance SC11VCErrorCodeLeV10Foundation21_BridgedStoredNSErrorSC0B0AcDP_AC06_ErrorB8Protocol
+ _associated conformance SC11VCErrorCodeLeV10Foundation21_BridgedStoredNSErrorSC0B0AcDP_SY
+ _associated conformance SC11VCErrorCodeLeV10Foundation21_BridgedStoredNSErrorSCAC06CustomF0
+ _associated conformance SC11VCErrorCodeLeV10Foundation21_BridgedStoredNSErrorSCAC26_ObjectiveCBridgeableError
+ _associated conformance SC11VCErrorCodeLeV10Foundation21_BridgedStoredNSErrorSCSH
+ _associated conformance SC11VCErrorCodeLeV10Foundation26_ObjectiveCBridgeableErrorSCs0F0
+ _associated conformance SC11VCErrorCodeLeVSHSCSQ
+ _associated conformance So11VCErrorCodeV10Foundation06_ErrorB8ProtocolSC01_D4TypeAcDP_AC21_BridgedStoredNSError
+ _associated conformance So11VCErrorCodeV10Foundation06_ErrorB8ProtocolSCSQ
+ _getWFSystemShortcutLogObject
+ _notify_cancel
+ _notify_register_dispatch
+ _objc_sync_enter
+ _objc_sync_exit
+ _swift_initStaticObject
+ _swift_stdlib_random
+ _symbolic Ig_
+ _symbolic SDySo19WFUnifiedTriggerKeyCSSG
+ _symbolic SDySo19WFUnifiedTriggerKeyC_____G 11WorkflowKit12WFNewTriggerC
+ _symbolic SS3key_yp5valuet
+ _symbolic SS_____Ieggd_ So22VCAppInstallationStateV
+ _symbolic SS_____Iegnr_ So22VCAppInstallationStateV
+ _symbolic SS_____SgIeggo_ 19VoiceShortcutClient14AppReplacementC
+ _symbolic SS_____SgIegnr_ 19VoiceShortcutClient14AppReplacementC
+ _symbolic SS______pIegHgzo_ s5ErrorP
+ _symbolic SS_ypt
+ _symbolic SSyt______pIegHnrzo_ s5ErrorP
+ _symbolic SaySo9CHSWidgetCG
+ _symbolic Say_____G 10Foundation11JSONEncoderC16OutputFormattingV
+ _symbolic Say_____G 11WorkflowKit36WFUnifiedAutomationTriggerDescriptorC
+ _symbolic Say_____G 7ToolKit0A10DefinitionV
+ _symbolic Say______pG So26CHSWidgetConfigurationHostP
+ _symbolic SbIegd_
+ _symbolic SbIegr_
+ _symbolic Sbyc
+ _symbolic ScCy___________pG 14VoiceShortcuts31SystemShortcutOrphanCleanupTaskC22ConfiguredWidgetTokens33_C75A3AE832D6F3623086BA112804A96ELLV s5ErrorP
+ _symbolic ShySSGSo10WFDatabaseCIeggg_
+ _symbolic ShySSGSo10WFDatabaseCytIegnnr_
+ _symbolic ShySo19WFUnifiedTriggerKeyCG
+ _symbolic So11LNValueTypeCm
+ _symbolic So20WFWorkflowCollectionC
+ _symbolic _____ 11WorkflowKit31TriggerRegistrationUpdateReasonO
+ _symbolic _____ 11WorkflowKit36WFUnifiedAutomationTriggerDescriptorC
+ _symbolic _____ 14VoiceShortcuts18WFTriggerRegistrarC31ResourceAvailabilityEventSourceC
+ _symbolic _____ 14VoiceShortcuts18WFTriggerRegistrarC32ResourceAvailabilityChangedEventV
+ _symbolic _____ 14VoiceShortcuts18WFTriggerRegistrarC42ResourceAvailabilityChangedEventDescriptorV
+ _symbolic _____ 14VoiceShortcuts24SystemShortcutOwnerSweepV
+ _symbolic _____ 14VoiceShortcuts24SystemShortcutOwnerSweepV7OutcomeV
+ _symbolic _____ 14VoiceShortcuts27VCAppReplacementCoordinatorC
+ _symbolic _____ 14VoiceShortcuts31SystemShortcutOrphanCleanupTaskC22ConfiguredWidgetTokens33_C75A3AE832D6F3623086BA112804A96ELLV
+ _symbolic _____ 19VoiceShortcutClient14AppReplacementC
+ _symbolic _____ SC11VCErrorCodeLeV
+ _symbolic _____ So11VCErrorCodeV
+ _symbolic _____ So22VCAppInstallationStateV
+ _symbolic _____ s5Int64V
+ _symbolic _____3key_SS5valuet 10Foundation4UUIDV
+ _symbolic _____3key_yp5valuet So15WFNewTriggerKeya
+ _symbolic _____3key_yp5valuet So19WFWorkflowActionKeya
+ _symbolic _____Ieghn_ 14VoiceShortcuts18WFTriggerRegistrarC32ResourceAvailabilityChangedEventV
+ _symbolic _____Iegr_ 11WorkflowKit31TriggerRegistrationUpdateReasonO
+ _symbolic _____SSc So22VCAppInstallationStateV
+ _symbolic _____Sg 10Foundation14DateComponentsV
+ _symbolic _____Sg 14VoiceShortcuts27VCAppReplacementCoordinatorC
+ _symbolic _____Sg 19VoiceShortcutClient14AppReplacementC
+ _symbolic _____SgSSc 19VoiceShortcutClient14AppReplacementC
+ _symbolic __________Iegnr_ 14VoiceShortcuts18WFTriggerRegistrarC32ResourceAvailabilityChangedEventV AA05EmptyH0V
+ _symbolic ______p 11WorkflowKit28WFTriggerRegistrationStoringP
+ _symbolic ______p s19_HasContiguousBytesP
+ _symbolic ______ypt So15WFNewTriggerKeya
+ _symbolic ______ypt So19WFWorkflowActionKeya
+ _symbolic ______yptSg So15WFNewTriggerKeya
+ _symbolic ______yptSg So19WFWorkflowActionKeya
+ _symbolic _____ySS_____G s17_NativeDictionaryV So22VCAppInstallationStateV
+ _symbolic _____ySS_____SgG s17_NativeDictionaryV 19VoiceShortcutClient14AppReplacementC
+ _symbolic _____ySS_yptG s23_ContiguousArrayStorageC
+ _symbolic _____ySo19WFUnifiedTriggerKeyCG s11_SetStorageC
+ _symbolic _____ySo19WFUnifiedTriggerKeyCSSG s17_NativeDictionaryV
+ _symbolic _____ySo19WFUnifiedTriggerKeyC_____G s17_NativeDictionaryV 11WorkflowKit12WFNewTriggerC
+ _symbolic _____ySo19WFUnifiedTriggerKeyC_____G s18_DictionaryStorageC 11WorkflowKit12WFNewTriggerC
+ _symbolic _____ySsG s23_ContiguousArrayStorageC
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 10Foundation11JSONEncoderC16OutputFormattingV
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 7ToolKit0D10DefinitionV
+ _symbolic _____y_____G s23_ContiguousArrayStorageC So22VCAppInstallationStateV
+ _symbolic _____y______G 14VoiceShortcuts17DaemonEventStreamV0D6SourceC AA18WFTriggerRegistrarC027ResourceAvailabilityChangedD10DescriptorV
+ _symbolic _____y______GSgXw 14VoiceShortcuts17DaemonEventStreamV0D6SourceC AA18WFTriggerRegistrarC027ResourceAvailabilityChangedD10DescriptorV
+ _symbolic _____y______yptG s23_ContiguousArrayStorageC So15WFNewTriggerKeya
+ _symbolic _____y______yptG s23_ContiguousArrayStorageC So19WFWorkflowActionKeya
+ _symbolic _____y_____y_____GG 14VoiceShortcuts14EventDebouncerC AA0C3MapC AA28BaseSpotlightToolCoordinatorC08IndexingC033_B3501D34E5BB41141772BAD66803B233LLV
+ _symbolic _____y_____y_____GGSgXw 14VoiceShortcuts14EventDebouncerC AA0C3MapC AA28BaseSpotlightToolCoordinatorC08IndexingC033_B3501D34E5BB41141772BAD66803B233LLV
+ _symbolic _____y_____y______GG 14VoiceShortcuts14EventDebouncerC AA06DaemonC6StreamV0C6SourceC AA18WFTriggerRegistrarC027ResourceAvailabilityChangedC10DescriptorV
+ _symbolic _____y_____y______GGSgXw 14VoiceShortcuts14EventDebouncerC AA06DaemonC6StreamV0C6SourceC AA18WFTriggerRegistrarC027ResourceAvailabilityChangedC10DescriptorV
+ _symbolic _____y_____ypG s18_DictionaryStorageC So19WFWorkflowActionKeya
+ _symbolic ySSYaKc
+ _symbolic yShySSG_So10WFDatabaseCtc
+ _type_layout_string 14VoiceShortcuts18WFTriggerRegistrarC42ResourceAvailabilityChangedEventDescriptorV
+ _type_layout_string 14VoiceShortcuts24SystemShortcutOwnerSweepV
+ _type_layout_string 14VoiceShortcuts24SystemShortcutOwnerSweepV7OutcomeV
+ _type_layout_string 14VoiceShortcuts31SystemShortcutOrphanCleanupTaskC22ConfiguredWidgetTokens33_C75A3AE832D6F3623086BA112804A96ELLV
+ _type_layout_string SC11VCErrorCodeLeV
+ _type_layout_string So14WFEventInfoKeya
- +[WFBluetoothTrigger(BiomeContext) stream]
- +[WFTrigger(BiomeContext) unregisterContextSyncClient]
- +[WFWalletTransactionTrigger(BiomeContext) registerContextSyncClient]
- +[WFWalletTransactionTrigger(BiomeContext) unregisterContextSyncClient]
- +[WFWorkoutTrigger(BiomeContext) registerContextSyncClient]
- +[WFWorkoutTrigger(BiomeContext) unregisterContextSyncClient]
- -[VCCKShortcutSyncCoordinator checkIfExistingCoherenceSyncRecordsArePresent]
- -[VCCKShortcutSyncCoordinator containerContainsRecordOfType:]
- -[VCCKShortcutSyncCoordinator handleWalrusStatusDidChange]
- -[VCCKShortcutSyncCoordinator migrateToCoherenceSyncIfPossible:]
- -[VCCKShortcutSyncService initWithContainer:database:daemonTaskScheduler:applicationObserver:debuggingOptions:logger:]
- -[VCCKShortcutSyncService sendChangedWorkflows]
- -[VCMetricSubmitter hasSeenAutoShortcutsSections]
- -[VCVoiceShortcutManager getVoiceShortcutsForAppsWithBundleIdentifiers:accessSpecifier:completion:]
- -[VCVoiceShortcutManagerAccessWrapper getConfiguredTriggerForTriggerID:completion:]
- -[VCVoiceShortcutManagerAccessWrapper getConfiguredTriggersForWorkflowID:completion:]
- -[VCVoiceShortcutManagerAccessWrapper getVoiceShortcutsForAppWithBundleIdentifier:completion:]
- -[VCXPCServer triggerManager]
- -[WFAirplaneModeTrigger(BiomeContext) publisherWithScheduler:]
- -[WFAirplaneModeTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFAlarmTrigger(BiomeContext) alarmEventForCurrentAlarmState]
- -[WFAlarmTrigger(BiomeContext) publisherWithScheduler:]
- -[WFAlarmTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFAppInFocusTrigger(BiomeContext) publisherWithScheduler:]
- -[WFAppInFocusTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFBatteryLevelTrigger(BiomeConext) publisherWithScheduler:]
- -[WFBatteryLevelTrigger(BiomeConext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFBluetoothTrigger(BiomeContext) getPreviousStateWithDeviceName:currentStateEvent:completionHandler:]
- -[WFBluetoothTrigger(BiomeContext) publisherWithScheduler:]
- -[WFBluetoothTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFCarPlayConnectionTrigger(BiomeContext) publisherWithScheduler:]
- -[WFCarPlayConnectionTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFExternalDisplayTrigger(BiomeContext) publisherWithScheduler:]
- -[WFExternalDisplayTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFKeyboardTrigger(BiomeContext) publisherWithScheduler:]
- -[WFKeyboardTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFLowPowerModeTrigger(BiomeContext) publisherWithScheduler:]
- -[WFLowPowerModeTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFMultiTaskingArrangementTrigger(BiomeContext) publisherWithScheduler:]
- -[WFMultiTaskingArrangementTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFNFCTrigger(BiomeContext) publisherWithScheduler:]
- -[WFNFCTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFNotificationTrigger(BiomeContext) publisherWithScheduler:]
- -[WFNotificationTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFPlugInTrigger(BiomeContext) publisherWithScheduler:]
- -[WFPlugInTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFScreenshotTrigger(BiomeContext) publisherWithScheduler:]
- -[WFScreenshotTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFSoundRecognitionTrigger(BiomeContext) publisherWithScheduler:]
- -[WFSoundRecognitionTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFStageManagerTrigger(BiomeContext) publisherWithScheduler:]
- -[WFStageManagerTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFTrigger(BiomeContext) hasRemotePublisher]
- -[WFTrigger(BiomeContext) publisherWithScheduler:]
- -[WFTrigger(BiomeContext) remotePublisherWithScheduler:]
- -[WFTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFTriggerEventRunner inProgressEventInfo]
- -[WFTriggerEventRunner inProgressRunEvent]
- -[WFTriggerEventRunner inProgressRunnerClient]
- -[WFTriggerEventRunner inProgressTriggerKey]
- -[WFTriggerEventRunner setInProgressEventInfo:]
- -[WFTriggerEventRunner setInProgressRunEvent:]
- -[WFTriggerEventRunner setInProgressRunnerClient:]
- -[WFTriggerEventRunner setInProgressTriggerKey:]
- -[WFUserFocusActivityTrigger(BiomeContext) publisherWithScheduler:]
- -[WFUserFocusActivityTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFWalletTransactionTrigger(BiomeContext) hasRemotePublisher]
- -[WFWalletTransactionTrigger(BiomeContext) isPassIdentifierValid:]
- -[WFWalletTransactionTrigger(BiomeContext) publisherWithScheduler:]
- -[WFWalletTransactionTrigger(BiomeContext) remotePublisherWithScheduler:]
- -[WFWalletTransactionTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFWalletTransactionTrigger(BiomeContext) transactionIdentifierWithEvent:]
- -[WFWifiTrigger(BiomeContext) publisherWithScheduler:]
- -[WFWifiTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- -[WFWorkflowRunCoordinator hasInitializedToastManager]
- -[WFWorkflowRunCoordinator setHasInitializedToastManager:]
- -[WFWorkoutTrigger(BiomeContext) hasRemotePublisher]
- -[WFWorkoutTrigger(BiomeContext) publisherWithScheduler:]
- -[WFWorkoutTrigger(BiomeContext) remotePublisherWithScheduler:]
- -[WFWorkoutTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]
- GCC_except_table1011
- GCC_except_table1017
- GCC_except_table1019
- GCC_except_table1037
- GCC_except_table1115
- GCC_except_table1132
- GCC_except_table1136
- GCC_except_table1162
- GCC_except_table1224
- GCC_except_table1230
- GCC_except_table1232
- GCC_except_table1235
- GCC_except_table1236
- GCC_except_table1241
- GCC_except_table1293
- GCC_except_table1339
- GCC_except_table1343
- GCC_except_table1357
- GCC_except_table1362
- GCC_except_table1372
- GCC_except_table1410
- GCC_except_table1414
- GCC_except_table1432
- GCC_except_table1436
- GCC_except_table1450
- GCC_except_table1452
- GCC_except_table1456
- GCC_except_table1474
- GCC_except_table1477
- GCC_except_table1491
- GCC_except_table228
- GCC_except_table299
- GCC_except_table313
- GCC_except_table334
- GCC_except_table342
- GCC_except_table369
- GCC_except_table391
- GCC_except_table454
- GCC_except_table473
- GCC_except_table556
- GCC_except_table567
- GCC_except_table638
- GCC_except_table639
- GCC_except_table652
- GCC_except_table663
- GCC_except_table692
- GCC_except_table78
- GCC_except_table83
- GCC_except_table851
- GCC_except_table985
- _AssistantServicesLibraryCore.frameworkLibrary
- _HealthKitLibrary.sLib
- _HealthKitLibrary.sOnce
- _OBJC_CLASS_$_BGRepeatingSystemTaskRequest
- _OBJC_CLASS_$_BMAccessibilitySoundDetection
- _OBJC_CLASS_$_BMAppInFocus
- _OBJC_CLASS_$_BMCarPlayConnected
- _OBJC_CLASS_$_BMClockAlarm
- _OBJC_CLASS_$_BMContextSyncWalletTransaction
- _OBJC_CLASS_$_BMContextSyncWorkout
- _OBJC_CLASS_$_BMDeviceAirplaneMode
- _OBJC_CLASS_$_BMDeviceBatteryLevel
- _OBJC_CLASS_$_BMDeviceBluetooth
- _OBJC_CLASS_$_BMDeviceLowPowerMode
- _OBJC_CLASS_$_BMDeviceNFCTag
- _OBJC_CLASS_$_BMDevicePluggedIn
- _OBJC_CLASS_$_BMDeviceWiFi
- _OBJC_CLASS_$_BMHealthWorkout
- _OBJC_CLASS_$_BMNotificationDelivery
- _OBJC_CLASS_$_BMPublisherOptions
- _OBJC_CLASS_$_BMScreenshotsScreenshot
- _OBJC_CLASS_$_BMSpringBoardDisplayConnected
- _OBJC_CLASS_$_BMSpringBoardKeyboard
- _OBJC_CLASS_$_BMSpringBoardMultiTaskingArrangement
- _OBJC_CLASS_$_BMUserFocusModeComputed
- _OBJC_CLASS_$_BMWalletTransaction
- _OBJC_CLASS_$_ContextSyncClient
- _OBJC_CLASS_$_WFAXSDSettings
- _OBJC_CLASS_$_WFAirplaneModeTrigger
- _OBJC_CLASS_$_WFAlarmTrigger
- _OBJC_CLASS_$_WFAppInFocusTrigger
- _OBJC_CLASS_$_WFArriveLocationTrigger
- _OBJC_CLASS_$_WFBatteryLevelTrigger
- _OBJC_CLASS_$_WFBluetoothTrigger
- _OBJC_CLASS_$_WFCarPlayConnectionTrigger
- _OBJC_CLASS_$_WFConfiguredTrigger
- _OBJC_CLASS_$_WFConfiguredTriggerRecord
- _OBJC_CLASS_$_WFDateSubstitutableState
- _OBJC_CLASS_$_WFExternalDisplayTrigger
- _OBJC_CLASS_$_WFKeyboardTrigger
- _OBJC_CLASS_$_WFLeaveLocationTrigger
- _OBJC_CLASS_$_WFLocationTrigger
- _OBJC_CLASS_$_WFLowPowerModeTrigger
- _OBJC_CLASS_$_WFMultiTaskingArrangementTrigger
- _OBJC_CLASS_$_WFNFCTrigger
- _OBJC_CLASS_$_WFNotificationTrigger
- _OBJC_CLASS_$_WFPlugInTrigger
- _OBJC_CLASS_$_WFScreenshotTrigger
- _OBJC_CLASS_$_WFSoundRecognitionTrigger
- _OBJC_CLASS_$_WFStageManagerTrigger
- _OBJC_CLASS_$_WFTimeOfDayTrigger
- _OBJC_CLASS_$_WFTriggerManager
- _OBJC_CLASS_$_WFUserFocusActivityTrigger
- _OBJC_CLASS_$_WFWalletTransactionTrigger
- _OBJC_CLASS_$_WFWifiTrigger
- _OBJC_CLASS_$_WFWorkoutTrigger
- _OBJC_IVAR_$_VCXPCServer._triggerManager
- _OBJC_IVAR_$_WFTriggerEventRunner._inProgressEventInfo
- _OBJC_IVAR_$_WFTriggerEventRunner._inProgressRunEvent
- _OBJC_IVAR_$_WFTriggerEventRunner._inProgressRunnerClient
- _OBJC_IVAR_$_WFTriggerEventRunner._inProgressTriggerKey
- _OBJC_IVAR_$_WFWorkflowRunCoordinator._hasInitializedToastManager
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
- _WFAllWalletTransactionMerchantTypes
- _WFLastViewedAutoShortcutsAtTimeKey
- _WFSystemNotificationIdentifierIsForTrigger
- _WFTriggerIDsToDisableNotificationUserInfoFromTriggers
- _WFWalrusEnabledKey
- __OBJC_$_CATEGORY_CLASS_METHODS_WFBluetoothTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_CLASS_METHODS_WFTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_CLASS_METHODS_WFWalletTransactionTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_CLASS_METHODS_WFWorkoutTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFAirplaneModeTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFAlarmTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFAppInFocusTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFBatteryLevelTrigger_$_BiomeConext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFBluetoothTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFCarPlayConnectionTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFExternalDisplayTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFKeyboardTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFLowPowerModeTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFMultiTaskingArrangementTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFNFCTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFNotificationTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFPlugInTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFScreenshotTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFSoundRecognitionTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFStageManagerTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFUserFocusActivityTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFWalletTransactionTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFWifiTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_INSTANCE_METHODS_WFWorkoutTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFAirplaneModeTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFAlarmTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFAppInFocusTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFBatteryLevelTrigger_$_BiomeConext
- __OBJC_$_CATEGORY_WFBluetoothTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFCarPlayConnectionTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFExternalDisplayTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFKeyboardTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFLowPowerModeTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFMultiTaskingArrangementTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFNFCTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFNotificationTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFPlugInTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFScreenshotTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFSoundRecognitionTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFStageManagerTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFUserFocusActivityTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFWalletTransactionTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFWifiTrigger_$_BiomeContext
- __OBJC_$_CATEGORY_WFWorkoutTrigger_$_BiomeContext
- ___100-[WFSoundRecognitionTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]_block_invoke
- ___101-[WFWalletTransactionTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]_block_invoke
- ___103-[WFBluetoothTrigger(BiomeContext) getPreviousStateWithDeviceName:currentStateEvent:completionHandler:]_block_invoke
- ___103-[WFBluetoothTrigger(BiomeContext) getPreviousStateWithDeviceName:currentStateEvent:completionHandler:]_block_invoke_2
- ___56-[VCMetricSubmitter numberOfPersonalAutomationsEnabled:]_block_invoke
- ___61-[VCCKShortcutSyncCoordinator containerContainsRecordOfType:]_block_invoke
- ___61-[VCCKShortcutSyncCoordinator containerContainsRecordOfType:]_block_invoke_2
- ___64-[VCCKShortcutSyncCoordinator migrateToCoherenceSyncIfPossible:]_block_invoke
- ___87-[VCVoiceShortcutManagerAccessWrapper resetAutomationConfirmationStatusWithCompletion:]_block_invoke
- ___93-[WFBluetoothTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]_block_invoke
- ___95-[WFBatteryLevelTrigger(BiomeConext) shouldFireInResponseToEvent:triggerIdentifier:completion:]_block_invoke
- ___95-[WFBatteryLevelTrigger(BiomeConext) shouldFireInResponseToEvent:triggerIdentifier:completion:]_block_invoke_2
- ___99-[VCVoiceShortcutManager getVoiceShortcutsForAppsWithBundleIdentifiers:accessSpecifier:completion:]_block_invoke
- ___99-[VCVoiceShortcutManager getVoiceShortcutsForAppsWithBundleIdentifiers:accessSpecifier:completion:]_block_invoke_2
- ___99-[VCVoiceShortcutManager getVoiceShortcutsForAppsWithBundleIdentifiers:accessSpecifier:completion:]_block_invoke_3
- ___AssistantServicesLibraryCore_block_invoke
- ___HealthKitLibrary_block_invoke
- ___block_descriptor_158_e8_32s40s_e26_"NSMutableDictionary"8?0ls32l8s40l8
- ___block_descriptor_32_e23_v16?0"BPSCompletion"8l
- ___block_descriptor_32_e40_v24?0"BPSCompletion"8"<BMBookmark>"16l
- ___block_descriptor_40_e8_32r_e18_16?0"NSString"8lr32l8
- ___block_descriptor_40_e8_32r_e22_v16?0"BMStoreEvent"8lr32l8
- ___block_descriptor_40_e8_32r_e36_v32?0"WFConfiguredTrigger"8Q16^B24lr32l8
- ___block_descriptor_40_e8_32s_e35_v24?0"CKQueryCursor"8"NSError"16ls32l8
- ___block_descriptor_40_e8_32s_e50_v32?0"NSString"8Q16?<v?"NSArray""NSError">24ls32l8
- ___block_descriptor_48_e8_32s40s_e36_v32?0"WFConfiguredTrigger"8Q16^B24ls32l8s40l8
- ___block_descriptor_56_e8_32s40s48bs_e27_v16?0"BMDeviceBluetooth"8ls32l8s48l8s40l8
- ___block_descriptor_56_e8_32s40s48r_e29_v24?0"NSArray"8"NSError"16ls32l8s40l8r48l8
- ___block_descriptor_64_e8_32s40s48r56r_e22_B16?0"BMStoreEvent"8lr48l8s32l8r56l8s40l8
- ___block_descriptor_64_e8_32s40s48r56r_e35_v24?0"CKAccountInfo"8"NSError"16ls32l8r48l8s40l8r56l8
- ___block_descriptor_67_e8_32s40bs48r56r_e22_v16?0"NSDictionary"8ls40l8r48l8s32l8r56l8
- ___getAFVisualIntelligenceCameraRestrictedSymbolLoc_block_invoke
- ___swift_closure_destructor.12Tm
- ___swift_closure_destructor.155Tm
- ___swift_closure_destructor.38Tm
- ___swift_closure_destructor.63Tm
- ___swift_closure_destructor.99Tm
- ___swift_project_boxed_opaque_existential_0Tm
- _associated conformance 14VoiceShortcuts22TriggerConversionErrorO10Foundation09LocalizedE0AAs0E0
- _audit_stringAssistantServices
- _getAFVisualIntelligenceCameraRestrictedSymbolLoc.ptr
- _init_HKWorkoutActivityNameForActivityType
- _softLink_HKWorkoutActivityNameForActivityType
- _swift_task_immediate
- _swift_task_isCurrentExecutorWithFlags
- _symbolic ScCyShy_____G______pG 10Foundation4UUIDV s5ErrorP
- _symbolic SccySo19WFConfiguredTriggerC_So19WFWorkflowReferenceCt______pG s5ErrorP
- _symbolic SccySo19WFConfiguredTriggerC______pG s5ErrorP
- _symbolic So16WFTriggerManagerCSgSg
- _symbolic _____ 11WorkflowKit26WFTriggerRegistrationStoreC
- _symbolic _____ 14VoiceShortcuts22TriggerConversionErrorO
- _symbolic _____ 19VoiceShortcutClient20ActionParameterValueV
- _symbolic _____Sg 19VoiceShortcutClient16ScheduledTriggerV
- _symbolic _____Sg 19VoiceShortcutClient16TimeOfDayTriggerV
- _symbolic _____Sg 19VoiceShortcutClient21LegacyLocationTriggerV9TimeRangeV
- _symbolic ___________t 19VoiceShortcutClient11TriggerTypeO AA013LegacyCodableD6ActionO
- _symbolic ______p 11WorkflowKit17SchedulingRequestP
- _symbolic _____ySSG s20CollectionDifferenceV
- _symbolic _____ySS_G s20CollectionDifferenceV6ChangeO
- _symbolic _____ySay_____GG 19VoiceShortcutClient0aB17ResponseWithValueO AA16ScheduledTriggerV
- _symbolic _____ySiG s23_ContiguousArrayStorageC
- _symbolic _____y_____G 19VoiceShortcutClient0aB17ResponseWithValueO AA16ScheduledTriggerV
- _symbolic _____y_____G s11_SetStorageC 10Foundation8CalendarV9ComponentO
- _symbolic _____y_____G s23_ContiguousArrayStorageC 10Foundation8CalendarV9ComponentO
- _symbolic _____y_____G s23_ContiguousArrayStorageC 19VoiceShortcutClient16ScheduledTriggerV
- _symbolic _____y_____SgG 19VoiceShortcutClient0aB17ResponseWithValueO AA16ScheduledTriggerV
- _symbolic _____y_____ySS_GG s23_ContiguousArrayStorageC s20CollectionDifferenceV6ChangeO
- _type_layout_string 14VoiceShortcuts22TriggerConversionErrorO
- _type_layout_string SC19WFDatabaseErrorCodeLeV
- _type_layout_string So16VCXPCEventStreama
CStrings:
+ " had no readable data blob."
+ " in root instead"
+ " in the system actions"
+ " isn't installed"
+ " to hash its content; it will be re-indexed every pass"
+ "%s Application moved into foreground, updating account status or sync service"
+ "%s Coherence Sync migration check hit an error: %{public}@"
+ "%s Could not retire hidden trigger %{public}@ to level Never: %{public}@"
+ "%s Encrypted schema version changed from %ld to %ld"
+ "%s Failed to resolve system shortcut %{public}@: %{public}@"
+ "%s Failed to upload sync logs: %{public}@"
+ "%s Hidden trigger %{public}@ fired a background running notification activity; retiring it without posting"
+ "%s No daemon-side handling for action (%{public}@) in category (%{public}@)"
+ "%s Not scheduling background running notification for hidden trigger %{public}@"
+ "%s Received completion for an untracked workflow runner client (cancelled: %{public}d, error: %{public}@). Ignoring."
+ "%s Should show Visual Intelligence: VI enabled: %@"
+ "%s Skipping registration of hidden trigger %{public}@ for background running notifications"
+ "%s Successfully fetched iCloud account info: %@, status = %@"
+ "%s Sync now requested from the debug menu, performing immediate sync"
+ "%s This automation is already running, so we can't run this newly-triggered one (%{public}@) (%{public}@)."
+ "%s Updated system action type: %@ with the transform, success: %i"
+ "%s Uploaded sync logs"
+ "%s Walrus status is unknown (%{public}@), not creating new sync service"
+ "%s iCloud account changed, resetting flags for sync availability."
+ "%s 🤖 Started workflow run for trigger (%{public}@) of type (%{public}@), workflow id (%{public}@), presentationMode (%{public}ld), needsConfirmation (%{public}d), runs in flight (%{public}lu)"
+ "%{public}ld stored system shortcut tokens are not held by a read widget, %{public}ld of them belong to removed apps"
+ ", unavailable resources: ["
+ "-[VCCKShortcutSyncCoordinator syncVersionConsultingDatabase:withCloudKitTimeout:error:]"
+ "-[VCCKShortcutSyncService sendChangedWorkflowsForEventName:]"
+ "-[VCCKShortcutSyncService startObservingSyncNowRequests]_block_invoke"
+ "-[VCCKShortcutSyncService updateEncryptedSchemaVersion:]"
+ "-[VCCKShortcutSyncService uploadSyncLogsFromDebouncer:]_block_invoke"
+ "-[WFConfiguredSystemActionMigrator updateActionsUsingTransform:]"
+ "-[WFSystemShortcutService runSystemShortcutWithToken:bundleIdentifier:reply:]"
+ "-[WFTriggerEventRunner handleFinishedRunForClient:error:cancelled:]"
+ ": no invocation summary, will retry next pass"
+ "<Trigger Resource Availability Changed Event>"
+ "Cleaned up %ld system shortcut tokens of removed apps"
+ "Coherence Sync migration check hit an error choosing sync version. %@:%ld"
+ "Could not encode tool "
+ "Could not extract a system shortcut token from a matching value"
+ "Couldn't replace "
+ "Create Key Points Action"
+ "Deleted the app shortcut domain of replaced app %{public}s"
+ "Deleting %{public}ld system shortcut tokens of removed apps (stored: %{public}ld, active: %{public}ld)"
+ "Deleting only part of the system shortcut tokens of removed apps this run, %{public}ld left for the next"
+ "Did not get a response to device records request."
+ "Did not get a response to request."
+ "Excluding %{public}ld run event(s) dated after now for trigger %{public}@; newest is %{public}s, so the clock moved backwards since they were recorded"
+ "Failed to delete record zone: %@"
+ "Failed to initialize VCAppReplacementCoordinator: missing the Spotlight sync service or the system action migrator. App Replacement requests will not be handled."
+ "Failed to read configured widgets: %@"
+ "Failed to replace app %{public}s in shortcut - %{public}s: %{public}s"
+ "Failed to save record zone: %@"
+ "Fetched %{public}ld active system shortcut tokens from configured widgets: %{public}s"
+ "Fetched %{public}ld stored system shortcut tokens: %{public}s"
+ "Fetched library with change tag %s has no readable data blob, so we can't merge it. Leaving local alone."
+ "Finished updating trigger registration with no changes. Skipped: %{public}ld. Total active: %{public}ld."
+ "Finished updating trigger registration. Registered: %{public}ld, re-registered: %{public}ld, unregistered: %{public}ld, skipped: %{public}ld, failed: %{public}ld. Total active: %{public}ld."
+ "Found a system shortcut token under value type %{public}s"
+ "Ignoring indexer prewarm request from %{public}s: feature flag disabled"
+ "Indexer prewarm requested by %{public}s"
+ "Library change tag "
+ "Local categories (%{public}s) do not match remote categories (%{public}s)"
+ "Name for Dark Mode"
+ "Name for Toggle Accessibility Keyboard"
+ "Name for Toggle Alternate Pointer Actions"
+ "Name for Toggle Full Keyboard Access"
+ "Name for Toggle Head Pointer"
+ "Name for Toggle Hover Text action"
+ "Name for Toggle Hover Typing action"
+ "Name for Toggle Live Captions"
+ "Name for Toggle Live Captions action"
+ "Name for Toggle Live Speech"
+ "Name for Toggle Mono Audio"
+ "Name for Toggle Motion Cues"
+ "Name for Toggle Motion Keys action"
+ "Name for Toggle Slow Keys"
+ "Name for Toggle Stage Manager"
+ "Name for Toggle Sticky Keys"
+ "Name for Toggle Switch Control"
+ "Name for Toggle WLAN action used inside China (WAPI-capable devices)"
+ "Name for Toggle Wi-Fi action"
+ "Name for the Call action"
+ "Name for the FaceTime call action"
+ "Name for the Toggle Audio Descriptions action"
+ "Name for the Toggle Background Sounds action"
+ "No system shortcut tokens of removed apps to clean up"
+ "Not deleting system shortcut tokens: %{public}ld system shortcut values and %{public}ld widgets could not be inspected"
+ "Not deleting system shortcut tokens: no active tokens found for %{public}ld stored tokens"
+ "Not deleting system shortcut tokens: the configured widgets could not be read: %@"
+ "Not running trigger %{public}s %{public}@, it is rate limited: %{public}@"
+ "Not stamping content hash for "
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
+ "Skipping orphan cleanup: apps may still be restoring, or LaunchServices could not say"
+ "Skipping trigger with identifier: %{public}s, key: %{public}@ | %{public}s."
+ "TriggerResourceAvailabilityChanged"
+ "Unable to fetch iCloud account details"
+ "Unrecognized system shortcut value type identifier %{public}s"
+ "Updating web clips for %ld shortcuts that moved to %{public}s"
+ "VCCKShortcutSyncService.encryptedSchemaVersionChanged"
+ "VCCKShortcutSyncService.uploadSyncLogs"
+ "VoiceShortcuts.ToastManager"
+ "Widget intent %s from %s has no link action to inspect"
+ "], unconfigured parameters: ["
+ "account info fetch failed: %@:%ld"
+ "account info fetch returned an error: %@:%ld"
+ "account status changed: %@ -> %@"
+ "coherence"
+ "com.apple.shortcuts.VCCKShortcutSyncService.syncLogUpload"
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
+ "register-triggers-time-change"
+ "reindex-domains-cleared"
+ "reindex-model-availability"
+ "searchAttributionAppBundleIdentifier"
+ "sourceApplication"
+ "startup shortcut sync"
+ "startup stored value sync"
+ "up to date"
+ "update encrypted schema version to %ld"
+ "v12@?0i8"
+ "walrus status changed: %@ -> %@"
+ "workflow"
- " when attempting to convert to WFLocationTrigger."
- "$"
- "%s ***WFWorkoutTrigger publisherWithScheduler reached. Candidate for deprecation"
- "%s ***WFWorkoutTrigger registerContextSyncClient reached. Candidate for deprecation"
- "%s ***WFWorkoutTrigger remotePublisherWithScheduler reached. Candidate for deprecation"
- "%s ***WFWorkoutTrigger shouldFireInResponseToEvent reached. Candidate for deprecation"
- "%s ***WFWorkoutTrigger unregisterContextSyncClient reached. Candidate for deprecation"
- "%s Alarm event alarmID string was not valid UUID"
- "%s An automation is already running (%{public}@), so we can't run this newly-triggered one (%{public}@) (%{public}@)."
- "%s App.InFocus: BundleID: %{public}@, isStarting: %d, launchReason: %{public}@"
- "%s App.InFocus: Trigger firing. bundleID: %{public}@, isStarting: %d"
- "%s App.InFocus: Trigger not firing - ignoring launch reason on focus: %{public}@"
- "%s App.InFocus: Trigger not firing: ignoring launch reason on background: %{public}@"
- "%s Application moved into foreground, updating account status"
- "%s Could not fetch transaction for wallet transaction event, ignoring merchant filtering."
- "%s Could not reset automation confirmation status for trigger: %{public}@ with error: %{public}@"
- "%s Error fetching device records: %{public}@"
- "%s Event device not contained in trigger devices, not firing"
- "%s Event in stream was not BMSpringBoardKeyboard event; not firing."
- "%s Event in stream was not of BMDeviceBluetooth event type."
- "%s Event received was not screenshot event, not firing."
- "%s Failed register for updates from context sync client with error: %@"
- "%s Failed to register workout for updates from context sync client with error: %@"
- "%s Failed to unregister client with error: %@"
- "%s Failed to unregister workout client with error: %@"
- "%s Found last event for device name: %@"
- "%s Found remote event converting to BMWalletTransaction"
- "%s Found remote workout event from ContextSync"
- "%s Get VoiceShortcuts for apps with bundle IDs = %@"
- "%s Handling CloudKit Walrus status change, walrusEnabled = %d"
- "%s Hit the event we are recieved for the trigger, which has timestamp %f"
- "%s Ignoring third-party workout event; not firing."
- "%s Invalid case hit for WFBatteryLevelTrigger"
- "%s Last Bluetooth connection event was same as current event, not firing"
- "%s No Airplane Mode event received for trigger; not firing."
- "%s No Alarm event received for trigger; not firing."
- "%s No App.InFocus ezvent received for trigger; not firing."
- "%s No Bluetooth event received for trigger; not firing."
- "%s No CarPlay event received for trigger; not firing."
- "%s No NFC event received for trigger; not firing."
- "%s No WiFi event received for trigger; not firing."
- "%s No display event received for trigger; not firing."
- "%s No wallet transaction event received for trigger; not firing."
- "%s No workout event received for trigger; not firing."
- "%s Processed previous event with different device: %@"
- "%s Received Airplane Mode connection event %@ for trigger with setting"
- "%s Received BMSpringBoardKeyboard event %@ for trigger"
- "%s Received Bluetooth connection event %@ for trigger with setting; trigger has onConnect %d and onDisconnect %d and event has starting %d"
- "%s Received CarPlay connection event %@ for trigger with setting"
- "%s Received Kettle mode change and the trigger has no semantic mode identifier. The unique identifier didn't match the trigger's unique identifier, not firing"
- "%s Received Kettle mode change, but the semantic mode identifier didn't match the trigger's semantic mode identifier, not firing"
- "%s Received NFC connection event %@ for trigger with setting"
- "%s Received WiFi connection event %@ for trigger with setting"
- "%s Received alarm event %@ for trigger"
- "%s Received change for Kettle mode (%{public}@) — incoming change (uuid: %{public}@, id: %{public}@, starting: %i), trigger (uuid: %{public}@, id: %{public}@, onEnable: %i, onDisable: %i)"
- "%s Received completion for an unexpected workflow runner client (in-progress trigger: %{public}@, cancelled: %{public}d, error: %{public}@). Ignoring."
- "%s Received event from screenshot stream: %@"
- "%s Received event in SpringBoard.Keyboard stream"
- "%s Received sound detection event %{public}@ for trigger containing sound detection types %{public}@"
- "%s Received wallet transaction event %@ for trigger. pass unique id: %@; transactionType: %lu"
- "%s Received workout event for trigger. activityType: %@; eventType: %d; trigger onStart: %d, onEnd: %d"
- "%s Recieved alarm event"
- "%s Should show Visual Intelligence: AI enabled: %@ VI enabled: %@"
- "%s Successfully fetched iCloud account info: %@, status = %ld"
- "%s Successfully registered for updates with context sync client"
- "%s Successfully registered workout for updates with context sync client"
- "%s Successfully unregistered from context sync client"
- "%s Successfully unregistered workout from context sync client"
- "%s Trigger set with onConnect: %d and onDisconnect: %d and event had starting: %d, not firing"
- "%s Walking back through bluetooth event with timestamp %f"
- "%s Walrus status did change, but we couldn't find a database to update: %@"
- "%s iCloud account changed, resetting flags for sync unavailable message"
- "%s 🤖 - No Notification event received for trigger; not firing."
- "%s 🤖 - Notification trigger not firing: no app configured"
- "%s 🤖 - Received possible notification event"
- "%s 🤖 - Skipping notification produced by this trigger (%{public}@); not firing."
- "%s 🤖 Started workflow run for trigger (%{public}@) of type (%{public}@), workflow id (%{public}@), presentationMode (%{public}ld), needsConfirmation (%{public}d)"
- "+[WFWalletTransactionTrigger(BiomeContext) registerContextSyncClient]"
- "+[WFWalletTransactionTrigger(BiomeContext) unregisterContextSyncClient]"
- "+[WFWorkoutTrigger(BiomeContext) registerContextSyncClient]"
- "+[WFWorkoutTrigger(BiomeContext) unregisterContextSyncClient]"
- "-[VCCKShortcutSyncCoordinator handleWalrusStatusDidChange]"
- "-[VCCKShortcutSyncCoordinator migrateToCoherenceSyncIfPossible:]"
- "-[VCCKShortcutSyncCoordinator migrateToCoherenceSyncIfPossible:]_block_invoke"
- "-[VCCKShortcutSyncService sendChangedWorkflows]"
- "-[VCVoiceShortcutManager getVoiceShortcutsForAppsWithBundleIdentifiers:accessSpecifier:completion:]"
- "-[VCVoiceShortcutManagerAccessWrapper resetAutomationConfirmationStatusWithCompletion:]_block_invoke"
- "-[WFAirplaneModeTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFAlarmTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFAppInFocusTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFBatteryLevelTrigger(BiomeConext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFBluetoothTrigger(BiomeContext) getPreviousStateWithDeviceName:currentStateEvent:completionHandler:]_block_invoke"
- "-[WFBluetoothTrigger(BiomeContext) getPreviousStateWithDeviceName:currentStateEvent:completionHandler:]_block_invoke_2"
- "-[WFBluetoothTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFBluetoothTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]_block_invoke"
- "-[WFCarPlayConnectionTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFExternalDisplayTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFKeyboardTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFNFCTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFNotificationTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFScreenshotTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFSoundRecognitionTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFTrigger shouldFireInResponseToEvent:] must be overridden"
- "-[WFTriggerEventRunner workflowRunnerClient:didFinishRunningWorkflowWithOutput:error:cancelled:]"
- "-[WFUserFocusActivityTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFWalletTransactionTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFWalletTransactionTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]_block_invoke"
- "-[WFWifiTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "-[WFWorkoutTrigger(BiomeContext) publisherWithScheduler:]"
- "-[WFWorkoutTrigger(BiomeContext) remotePublisherWithScheduler:]"
- "-[WFWorkoutTrigger(BiomeContext) shouldFireInResponseToEvent:triggerIdentifier:completion:]"
- "/System/Library/Frameworks/HealthKit.framework/HealthKit"
- "@16@?0@\"NSString\"8"
- "AFVisualIntelligenceCameraRestricted"
- "Attempted to convert WFTimeOfDayTrigger %{public}@ to TimeOfDayTrigger but did not find a time!"
- "Attempted to convert WFTimeOfDayTrigger to TimeOfDayTrigger but did not find a time!"
- "Automation.Trigger"
- "B16@?0@\"BMStoreEvent\"8"
- "BOOL soft_AFVisualIntelligenceCameraRestricted(void)"
- "Case not handled"
- "Cleaned up %ld orphaned system shortcut tokens"
- "Cleaned up system shortcut entries for %ld uninstalled apps"
- "Could not convert trigger with reason: "
- "Could not create time of day trigger"
- "Deleting %ld stale system shortcut tokens"
- "Failed to build background running notification user info for %{public}ld trigger(s): database unavailable."
- "Failed to cleanup entries for uninstalled apps: %@"
- "Failed to convert location trigger %{public}@: no region found"
- "Failed to convert time-of-day trigger %{public}@: could not create TimeOfDayTrigger"
- "Failed to convert trigger %{public}@: unsupported trigger type"
- "Failed to create WFTriggerManager: database unavailable."
- "Failed to create intent trigger: saveNewConfiguredTrigger returned nil (trigger manager unavailable?)"
- "Failed to create shortcut trigger for workflow %{public}s: saveNewConfiguredTrigger returned nil"
- "Failed to create template trigger for %{public}s: saveNewConfiguredTrigger returned nil"
- "Failed to create template trigger: could not load template %{public}s.wflow"
- "Failed to create trigger: no LN action metadata found for %{public}s/%{public}s"
- "Failed to create trigger: no workflow found for id %{public}s"
- "Failed to delete record zone: %@. %@"
- "Failed to force local library sync for library because database record is invalid"
- "Failed to force local library sync for library because trying to save library record failed: %@"
- "Failed to save record zone: %@. %@"
- "Fetched %ld active system shortcut tokens from configured widgets"
- "Fetched %ld stored system shortcut tokens"
- "Finished updating trigger registration. Registered: %{public}ld, re-registered: %{public}ld, unregistered: %{public}ld, skipped: %{public}ld. Total active: %{public}ld."
- "Inserted folder %s not found in local library."
- "Local categories (%s) do not match remote categories (%s)"
- "No orphaned system shortcut tokens to clean up"
- "No region found for location trigger."
- "Received library with no data blob. Not handling it and scheduling sync of ours"
- "Reconciling shortcuts in %s."
- "Reconciling shortcuts in folder %s."
- "SBFullScreenSwitcherSceneLiveContentOverlay"
- "SHORTCUTS_AUTOMATIONS"
- "Shortcuts in %s don't need to be reconciled."
- "Shortcuts in folder %s don't need to be reconciled."
- "Skipping template parameter override for %{public}s: invalid action index %{public}ld or missing parameters"
- "Skipping trigger with identifier: %{public}s, key: %{public}@ | isAvailable: %{bool,public}d, isValid: %{bool,public}d."
- "Unsupported trigger type"
- "VoiceShortcuts/Trigger+Convertible.swift"
- "_HKWorkoutActivityNameForActivityType"
- "autoShortcutsSectionsViewed"
- "bundleIdentifiers"
- "bundleIdentifiers are needed"
- "cleanupUninstalledAppSystemShortcutEntries"
- "com.apple.SpringBoard.backlight.transitionReason.idleTimer"
- "com.apple.SpringBoard.backlight.transitionReason.lockButton"
- "com.apple.shortcuts.walrus"
- "conflicted stored value: "
- "conflicted workflow: %@ (reason: %@)"
- "getVoiceShortcutsForAppsWithBundleIdentifiers"
- "held stored value pending MCV: "
- "ignored stored value: "
- "ignored workflow: %@ (reason: %@)"
- "nil"
- "softlink:o:path:/System/Library/PrivateFrameworks/AssistantServices.framework/AssistantServices"
- "transaction"
- "unfinished attempts in run history"
- "v16@?0@\"BMDeviceBluetooth\"8"
- "v16@?0@\"BMStoreEvent\"8"
- "v16@?0@\"BPSCompletion\"8"
- "v16@?0@\"NSDictionary\"8"
- "v24@?0@\"BPSCompletion\"8@\"<BMBookmark>\"16"
- "v32@?0@\"NSString\"8Q16@?<v@?@\"NSArray\"@\"NSError\">24"
- "v32@?0@\"WFConfiguredTrigger\"8Q16^B24"
- "void *AssistantServicesLibrary(void)"
```
