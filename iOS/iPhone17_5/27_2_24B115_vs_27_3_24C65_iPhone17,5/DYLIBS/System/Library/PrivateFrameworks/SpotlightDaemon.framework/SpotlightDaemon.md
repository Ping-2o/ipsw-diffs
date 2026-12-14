## SpotlightDaemon

> `/System/Library/PrivateFrameworks/SpotlightDaemon.framework/SpotlightDaemon`

```diff

-2465.1.9.0.0
-  __TEXT.__text: 0xcae84
-  __TEXT.__objc_methlist: 0x4e04
-  __TEXT.__const: 0x410
-  __TEXT.__cstring: 0x9f53
-  __TEXT.__gcc_except_tab: 0x4a80
-  __TEXT.__oslogstring: 0xd788
+2465.2.13.0.0
+  __TEXT.__text: 0xcd2b4
+  __TEXT.__objc_methlist: 0x4f3c
+  __TEXT.__const: 0x420
+  __TEXT.__cstring: 0xa082
+  __TEXT.__gcc_except_tab: 0x4b04
+  __TEXT.__oslogstring: 0xd97d
   __TEXT.__dlopen_cstrs: 0xf4
-  __TEXT.__unwind_info: 0x2a78
+  __TEXT.__unwind_info: 0x2b28
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x4980
-  __DATA_CONST.__objc_classlist: 0x1d0
+  __DATA_CONST.__const: 0x4a20
+  __DATA_CONST.__objc_classlist: 0x1d8
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x50
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3f00
+  __DATA_CONST.__objc_selrefs: 0x4008
   __DATA_CONST.__objc_protorefs: 0x8
-  __DATA_CONST.__objc_superrefs: 0x150
-  __DATA_CONST.__objc_arraydata: 0x318
-  __DATA_CONST.__got: 0xc38
-  __AUTH_CONST.__const: 0x1428
-  __AUTH_CONST.__cfstring: 0x8320
-  __AUTH_CONST.__objc_const: 0x6540
+  __DATA_CONST.__objc_superrefs: 0x158
+  __DATA_CONST.__objc_arraydata: 0x320
+  __DATA_CONST.__got: 0xc40
+  __AUTH_CONST.__const: 0x1448
+  __AUTH_CONST.__cfstring: 0x83c0
+  __AUTH_CONST.__objc_const: 0x6728
   __AUTH_CONST.__weak_auth_got: 0x10
   __AUTH_CONST.__objc_arrayobj: 0x3c0
   __AUTH_CONST.__objc_intobj: 0x228
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x1140
-  __AUTH.__objc_data: 0x280
-  __DATA.__objc_ivar: 0x56c
+  __AUTH_CONST.__auth_got: 0x1180
+  __AUTH.__objc_data: 0x2d0
+  __DATA.__objc_ivar: 0x594
   __DATA.__data: 0x410
-  __DATA.__bss: 0x198
+  __DATA.__bss: 0x1f8
   __DATA.__common: 0x4
   __DATA_DIRTY.__objc_data: 0xfa0
   __DATA_DIRTY.__data: 0x160
-  __DATA_DIRTY.__bss: 0x750
+  __DATA_DIRTY.__bss: 0x700
   __DATA_DIRTY.__common: 0x18
   - /System/Library/Frameworks/Contacts.framework/Contacts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libutil.dylib
-  Functions: 3477
-  Symbols:   5216
-  CStrings:  2773
+  Functions: 3529
+  Symbols:   5300
+  CStrings:  2793
 
Symbols:
+ +[SPCoreSpotlightIndexer enableRecycleOnProcessFdLimit]
+ -[CSSearchAgent _queryContextFromXPCDictionary:searchConnection:]
+ -[MDSearchableIndexService _evaluateFileProviderContainerGroups:excludedBundleIDs:allowedBundleIDs:completionHandler:]
+ -[SDConnectionConfiguration mayUseSupplementalQueryFields]
+ -[SDConnectionConfiguration platformBinary]
+ -[SDConnectionConfiguration shouldLogSupplementalQueryFieldRejection]
+ -[SPConcreteCoreSpotlightIndexer _checkIndexDirectoryProbe:]
+ -[SPConcreteCoreSpotlightIndexer _closeIndexOnLockSuspendQueue]
+ -[SPConcreteCoreSpotlightIndexer _commitUpdatesUnlessSuspended:]
+ -[SPConcreteCoreSpotlightIndexer _deferOpenAfterFdShortage:openErrno:what:]
+ -[SPConcreteCoreSpotlightIndexer _fileProviderItemVerdictForAttributes:visibility:]
+ -[SPConcreteCoreSpotlightIndexer _inFdShortageBackoff]
+ -[SPConcreteCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:completionHandler:]
+ -[SPConcreteCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:visibility:completionHandler:]
+ -[SPConcreteCoreSpotlightIndexer _oidPathIsHidden:visibility:]
+ -[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]
+ -[SPConcreteCoreSpotlightIndexer _resumeIndexOnLockSuspendQueue]
+ -[SPConcreteCoreSpotlightIndexer _test_isSuspending]
+ -[SPConcreteCoreSpotlightIndexer dispatchDeviceLockSuspendToGroup:]
+ -[SPConcreteCoreSpotlightIndexer lockSuspendQueue]
+ -[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:outstandingMaintenance:]
+ -[SPCoreSpotlightIndexer _finishLocalizedStringUsageTask:identifier:reporter:]
+ -[SPCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:completionHandler:]
+ -[SPCoreSpotlightIndexer _sampleLocalizedStringUsageWithReporter:completion:]
+ -[SPCoreSpotlightTask _makeAdditionalQueryGroupsForQueryContext:]
+ -[SPCoreSpotlightTask _makeInstantAnswersQueryGroupsForQueryContext:]
+ -[SPLocalizedStringUsageReporter addCensus:]
+ -[SPLocalizedStringUsageReporter cancelFlag]
+ -[SPLocalizedStringUsageReporter cancel]
+ -[SPLocalizedStringUsageReporter censusCount]
+ -[SPLocalizedStringUsageReporter claimTerminalCall]
+ -[SPLocalizedStringUsageReporter init]
+ -[SPLocalizedStringUsageReporter isCanceled]
+ -[SPLocalizedStringUsageReporter payload]
+ GCC_except_table1038
+ GCC_except_table1067
+ GCC_except_table1068
+ GCC_except_table1077
+ GCC_except_table1093
+ GCC_except_table1134
+ GCC_except_table1139
+ GCC_except_table1224
+ GCC_except_table1230
+ GCC_except_table1231
+ GCC_except_table1237
+ GCC_except_table1239
+ GCC_except_table1240
+ GCC_except_table1249
+ GCC_except_table1251
+ GCC_except_table1266
+ GCC_except_table1276
+ GCC_except_table1290
+ GCC_except_table1306
+ GCC_except_table1313
+ GCC_except_table1320
+ GCC_except_table1327
+ GCC_except_table1334
+ GCC_except_table1351
+ GCC_except_table1429
+ GCC_except_table1430
+ GCC_except_table1432
+ GCC_except_table1439
+ GCC_except_table1502
+ GCC_except_table1509
+ GCC_except_table1636
+ GCC_except_table1637
+ GCC_except_table335
+ GCC_except_table337
+ GCC_except_table357
+ GCC_except_table381
+ GCC_except_table391
+ GCC_except_table405
+ GCC_except_table439
+ GCC_except_table440
+ GCC_except_table444
+ GCC_except_table467
+ GCC_except_table49
+ GCC_except_table504
+ GCC_except_table505
+ GCC_except_table520
+ GCC_except_table521
+ GCC_except_table551
+ GCC_except_table56
+ GCC_except_table575
+ GCC_except_table589
+ GCC_except_table59
+ GCC_except_table592
+ GCC_except_table603
+ GCC_except_table604
+ GCC_except_table605
+ GCC_except_table63
+ GCC_except_table643
+ GCC_except_table657
+ GCC_except_table66
+ GCC_except_table669
+ GCC_except_table67
+ GCC_except_table692
+ GCC_except_table698
+ GCC_except_table717
+ GCC_except_table718
+ GCC_except_table728
+ GCC_except_table764
+ GCC_except_table78
+ GCC_except_table789
+ GCC_except_table790
+ GCC_except_table791
+ GCC_except_table81
+ GCC_except_table818
+ GCC_except_table885
+ GCC_except_table90
+ GCC_except_table909
+ GCC_except_table931
+ GCC_except_table935
+ GCC_except_table939
+ GCC_except_table947
+ GCC_except_table96
+ GCC_except_table970
+ GCC_except_table999
+ _OBJC_CLASS_$_SPLocalizedStringUsageReporter
+ _OBJC_IVAR_$_SDConnectionConfiguration._platformBinary
+ _OBJC_IVAR_$_SDConnectionConfiguration._supplementalQueryFieldRejectionLogged
+ _OBJC_IVAR_$_SPConcreteCoreSpotlightIndexer._fdProcessLimitSinceUptimeNs
+ _OBJC_IVAR_$_SPConcreteCoreSpotlightIndexer._fdShortageUptimeNs
+ _OBJC_IVAR_$_SPConcreteCoreSpotlightIndexer._lockSuspendQueue
+ _OBJC_IVAR_$_SPConcreteCoreSpotlightIndexer._suspendsPending
+ _OBJC_IVAR_$_SPLocalizedStringUsageReporter._canceled
+ _OBJC_IVAR_$_SPLocalizedStringUsageReporter._censusCount
+ _OBJC_IVAR_$_SPLocalizedStringUsageReporter._lock
+ _OBJC_IVAR_$_SPLocalizedStringUsageReporter._terminalCallClaimed
+ _OBJC_IVAR_$_SPLocalizedStringUsageReporter._totals
+ _OBJC_METACLASS_$_SPLocalizedStringUsageReporter
+ _SPFdShortageForOpen
+ _SPFdShortageMarksNow
+ _SPLocalizedStringUsageEventName
+ _SPLocalizedStringUsageLocalizedFieldCountKey
+ _SPLocalizedStringUsageLocalizedVariantCountKey
+ _SPLocalizedStringUsagePagesPerIndex
+ _SPLocalizedStringUsagePayload
+ _SPLocalizedStringUsageRegularFieldCountKey
+ _SPLocalizedStringUsageRoundedEstimate
+ _SPLocalizedStringUsageSampledPagesKey
+ _SPLocalizedStringUsageTotalsAddCensus
+ _SPLogUnattributedFdShortageOnce
+ __OBJC_$_INSTANCE_METHODS_SPLocalizedStringUsageReporter
+ __OBJC_$_INSTANCE_VARIABLES_SPLocalizedStringUsageReporter
+ __OBJC_CLASS_RO_$_SPLocalizedStringUsageReporter
+ __OBJC_METACLASS_RO_$_SPLocalizedStringUsageReporter
+ __SISampleStringFieldCensus
+ ___118-[MDSearchableIndexService _evaluateFileProviderContainerGroups:excludedBundleIDs:allowedBundleIDs:completionHandler:]_block_invoke
+ ___118-[MDSearchableIndexService _evaluateFileProviderContainerGroups:excludedBundleIDs:allowedBundleIDs:completionHandler:]_block_invoke_2
+ ___154-[SPCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:completionHandler:]_block_invoke
+ ___154-[SPCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:completionHandler:]_block_invoke_2
+ ___173-[SPConcreteCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:visibility:completionHandler:]_block_invoke
+ ___173-[SPConcreteCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:visibility:completionHandler:]_block_invoke_2
+ ___30-[SPCoreSpotlightIndexer init]_block_invoke_7
+ ___31-[SPCoreSpotlightIndexer start]_block_invoke_5
+ ___31-[SPCoreSpotlightIndexer start]_block_invoke_6
+ ___31-[SPCoreSpotlightIndexer start]_block_invoke_7
+ ___44-[SPConcreteCoreSpotlightIndexer closeIndex]_block_invoke
+ ___64-[SPConcreteCoreSpotlightIndexer _resumeIndexOnLockSuspendQueue]_block_invoke
+ ___64-[SPConcreteCoreSpotlightIndexer _resumeIndexOnLockSuspendQueue]_block_invoke_2
+ ___67-[SPConcreteCoreSpotlightIndexer dispatchDeviceLockSuspendToGroup:]_block_invoke
+ ___77-[SPCoreSpotlightIndexer _sampleLocalizedStringUsageWithReporter:completion:]_block_invoke
+ ___77-[SPCoreSpotlightIndexer _sampleLocalizedStringUsageWithReporter:completion:]_block_invoke_2
+ ___78-[SPCoreSpotlightIndexer _finishLocalizedStringUsageTask:identifier:reporter:]_block_invoke
+ ___83-[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:outstandingMaintenance:]_block_invoke
+ ___83-[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:outstandingMaintenance:]_block_invoke_2
+ ___83-[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:outstandingMaintenance:]_block_invoke_3
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_2
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_3
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_4
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_5
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_6
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_7
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_8
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_9
+ ___block_descriptor_48_e8_32s40s_e38_v16?0r^{SIStringFieldCensus=QQQQQQQ}8ls32l8s40l8
+ ___block_descriptor_59_e8_32s40s48r_e5_v8?0lr48l8s32l8s40l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72s80bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ __exit
+ __openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:.lastReport
+ __openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:.lastTime
+ __openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:.onceToken
+ __openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:.totalCost
+ _bundleIDsOutsideScope
+ _clock_gettime_nsec_np
+ _fd_resource_error_count
+ _fd_thread_resource_error_count
+ _objc_retain_x7
+ _sFdRecycleClaimed
+ _sFdRecycleEnabledUptimeNs
+ _sFdRecycleWouldHaveFiredLogged
+ _sFdUnattributedShortageLogged
+ _set_dir_stats
+ _strchr
+ _touch_crash_state
- -[MDSearchableIndexService _evaluateFileProviderContainerGroups:excludedBundleIDs:completionHandler:]
- -[SPConcreteCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:completionHandler:]
- -[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:]
- -[SPCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:completionHandler:]
- -[SPCoreSpotlightTask _makeAdditionalQueryStringForQueryContext:]
- -[SPCoreSpotlightTask _makeFilterQueryStringForQueryContext:]
- -[SPCoreSpotlightTask _makeInstantAnswersQueryStringForQueryContext:]
- GCC_except_table1004
- GCC_except_table1033
- GCC_except_table1034
- GCC_except_table1043
- GCC_except_table1059
- GCC_except_table1100
- GCC_except_table1105
- GCC_except_table1156
- GCC_except_table1196
- GCC_except_table1197
- GCC_except_table1203
- GCC_except_table1204
- GCC_except_table1205
- GCC_except_table1206
- GCC_except_table1215
- GCC_except_table1217
- GCC_except_table1232
- GCC_except_table1242
- GCC_except_table1256
- GCC_except_table1279
- GCC_except_table1286
- GCC_except_table1293
- GCC_except_table1300
- GCC_except_table1317
- GCC_except_table1395
- GCC_except_table1396
- GCC_except_table1398
- GCC_except_table1405
- GCC_except_table1468
- GCC_except_table1475
- GCC_except_table1602
- GCC_except_table1603
- GCC_except_table332
- GCC_except_table342
- GCC_except_table372
- GCC_except_table382
- GCC_except_table396
- GCC_except_table429
- GCC_except_table430
- GCC_except_table434
- GCC_except_table457
- GCC_except_table47
- GCC_except_table486
- GCC_except_table487
- GCC_except_table502
- GCC_except_table503
- GCC_except_table51
- GCC_except_table533
- GCC_except_table54
- GCC_except_table557
- GCC_except_table571
- GCC_except_table574
- GCC_except_table58
- GCC_except_table585
- GCC_except_table586
- GCC_except_table587
- GCC_except_table61
- GCC_except_table625
- GCC_except_table639
- GCC_except_table65
- GCC_except_table651
- GCC_except_table674
- GCC_except_table680
- GCC_except_table699
- GCC_except_table700
- GCC_except_table710
- GCC_except_table743
- GCC_except_table768
- GCC_except_table769
- GCC_except_table770
- GCC_except_table796
- GCC_except_table80
- GCC_except_table82
- GCC_except_table862
- GCC_except_table88
- GCC_except_table886
- GCC_except_table908
- GCC_except_table912
- GCC_except_table916
- GCC_except_table944
- GCC_except_table95
- GCC_except_table973
- GCC_except_table98
- _OBJC_IVAR_$_SPConcreteCoreSpotlightIndexer._suspending
- ___101-[MDSearchableIndexService _evaluateFileProviderContainerGroups:excludedBundleIDs:completionHandler:]_block_invoke
- ___101-[MDSearchableIndexService _evaluateFileProviderContainerGroups:excludedBundleIDs:completionHandler:]_block_invoke_2
- ___137-[SPCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:completionHandler:]_block_invoke
- ___137-[SPCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:completionHandler:]_block_invoke_2
- ___145-[SPConcreteCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:completionHandler:]_block_invoke
- ___145-[SPConcreteCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:completionHandler:]_block_invoke_2
- ___45-[SPConcreteCoreSpotlightIndexer resumeIndex]_block_invoke_2
- ___60-[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:]_block_invoke
- ___60-[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:]_block_invoke_2
- ___60-[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:]_block_invoke_3
- ___78-[SPConcreteCoreSpotlightIndexer openIndex:shouldReindexAll:readOnly:forcePC:]_block_invoke_2
- ___78-[SPConcreteCoreSpotlightIndexer openIndex:shouldReindexAll:readOnly:forcePC:]_block_invoke_3
- ___78-[SPConcreteCoreSpotlightIndexer openIndex:shouldReindexAll:readOnly:forcePC:]_block_invoke_4
- ___78-[SPConcreteCoreSpotlightIndexer openIndex:shouldReindexAll:readOnly:forcePC:]_block_invoke_5
- ___78-[SPConcreteCoreSpotlightIndexer openIndex:shouldReindexAll:readOnly:forcePC:]_block_invoke_6
- ___78-[SPConcreteCoreSpotlightIndexer openIndex:shouldReindexAll:readOnly:forcePC:]_block_invoke_7
- ___78-[SPConcreteCoreSpotlightIndexer openIndex:shouldReindexAll:readOnly:forcePC:]_block_invoke_8
- ___78-[SPConcreteCoreSpotlightIndexer openIndex:shouldReindexAll:readOnly:forcePC:]_block_invoke_9
- _openIndex:shouldReindexAll:readOnly:forcePC:.lastReport
- _openIndex:shouldReindexAll:readOnly:forcePC:.lastTime
- _openIndex:shouldReindexAll:readOnly:forcePC:.onceToken
- _openIndex:shouldReindexAll:readOnly:forcePC:.totalCost
CStrings:
+ "Client %@ sent a query without a context dictionary"
+ "Ignoring supplemental query fields from client %@"
+ "SIOpenIndexAtPathWithCallbacks"
+ "Task %@ sampled %lu indexes, payload:%@"
+ "[ProtectedApps] container item donated: owner:%@ provider:%@"
+ "abi"
+ "aq"
+ "com.apple.searchd.reportLocalizedStringUsage"
+ "com.apple.spotlight.index.LocalizedStringUsage"
+ "com.apple.spotlight.lockSuspendQueue.%@"
+ "create-open of the new index"
+ "fd recycle would have fired (%{public}@, EMFILE for %llus)"
+ "iab"
+ "iaq"
+ "index directory probe"
+ "localizedFieldCount"
+ "localizedVariantCount"
+ "not written"
+ "openIndex %@: %s failed for lack of file descriptors (%d); retry in %llus"
+ "openIndex %{public}@: open failed (%d) while fd shortages were counted"
+ "openIndex %{public}@: out of file descriptors (EMFILE) for %llus; exiting to recycle (crash record %{public}s)"
+ "regularFieldCount"
+ "sampledPages"
+ "v16@?0r^{SIStringFieldCensus=QQQQQQQ}8"
+ "written"
+ "\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf01"
- "("
- "((%@) && (%@ == \"%@\") && (%@))"
- "((%@) && (%@))"
- "With filters: %@"
- "_kMDItemOID"
- "\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xc1"
```
