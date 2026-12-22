## SpotlightDaemon

> `/System/Library/PrivateFrameworks/SpotlightDaemon.framework/SpotlightDaemon`

```diff

-2459.105.0.0.0
-  __TEXT.__text: 0xc463c
-  __TEXT.__objc_methlist: 0x4bd4
-  __TEXT.__const: 0x3e8
-  __TEXT.__cstring: 0x991b
-  __TEXT.__gcc_except_tab: 0x4a1c
-  __TEXT.__oslogstring: 0xd359
-  __TEXT.__dlopen_cstrs: 0x4a
-  __TEXT.__unwind_info: 0x2900
+2465.3.1.0.0
+  __TEXT.__text: 0xcd2bc
+  __TEXT.__objc_methlist: 0x4f3c
+  __TEXT.__const: 0x420
+  __TEXT.__cstring: 0xa086
+  __TEXT.__gcc_except_tab: 0x4b04
+  __TEXT.__oslogstring: 0xd97d
+  __TEXT.__dlopen_cstrs: 0xf4
+  __TEXT.__unwind_info: 0x2b28
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x47b0
-  __DATA_CONST.__objc_classlist: 0x1b0
+  __DATA_CONST.__const: 0x4a20
+  __DATA_CONST.__objc_classlist: 0x1d8
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x50
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3d18
+  __DATA_CONST.__objc_selrefs: 0x4008
   __DATA_CONST.__objc_protorefs: 0x8
-  __DATA_CONST.__objc_superrefs: 0x138
-  __DATA_CONST.__objc_arraydata: 0x310
-  __DATA_CONST.__got: 0xbf8
-  __AUTH_CONST.__const: 0x1328
-  __AUTH_CONST.__cfstring: 0x7fa0
-  __AUTH_CONST.__objc_const: 0x6128
+  __DATA_CONST.__objc_superrefs: 0x158
+  __DATA_CONST.__objc_arraydata: 0x320
+  __DATA_CONST.__got: 0xc40
+  __AUTH_CONST.__const: 0x1448
+  __AUTH_CONST.__cfstring: 0x83e0
+  __AUTH_CONST.__objc_const: 0x6728
   __AUTH_CONST.__weak_auth_got: 0x10
-  __AUTH_CONST.__objc_arrayobj: 0x3a8
+  __AUTH_CONST.__objc_arrayobj: 0x3c0
   __AUTH_CONST.__objc_intobj: 0x228
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x1120
-  __AUTH.__objc_data: 0x140
-  __DATA.__objc_ivar: 0x540
-  __DATA.__data: 0x418
-  __DATA.__bss: 0x160
+  __AUTH_CONST.__auth_got: 0x1180
+  __AUTH.__objc_data: 0x2d0
+  __DATA.__objc_ivar: 0x594
+  __DATA.__data: 0x410
+  __DATA.__bss: 0x1f8
   __DATA.__common: 0x4
   __DATA_DIRTY.__objc_data: 0xfa0
-  __DATA_DIRTY.__data: 0x158
-  __DATA_DIRTY.__bss: 0x6d8
+  __DATA_DIRTY.__data: 0x160
+  __DATA_DIRTY.__bss: 0x700
   __DATA_DIRTY.__common: 0x18
   - /System/Library/Frameworks/Contacts.framework/Contacts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libutil.dylib
-  UUID: 0E4D6CF1-C15B-3CFB-AA53-25D6CD2A4E1C
-  Functions: 3378
-  Symbols:   5048
-  CStrings:  2701
+  UUID: D1CE1B7D-6FFC-32A7-9A64-446B218FCC14
+  Functions: 3529
+  Symbols:   5300
+  CStrings:  2794
 
Symbols:
+ +[CSAccessMetricsRegistry sharedRegistry]
+ +[CSAccessMetricsReporter reportAccessForClient:target:kind:]
+ +[SPCoreSpotlightIndexer enableRecycleOnProcessFdLimit]
+ -[CSAccessMetricsRegistry .cxx_destruct]
+ -[CSAccessMetricsRegistry claimFirstSightOfClient:target:kind:]
+ -[CSAccessMetricsRegistry init]
+ -[CSAccessTuple .cxx_destruct]
+ -[CSAccessTuple hash]
+ -[CSAccessTuple initWithClient:target:kind:]
+ -[CSAccessTuple isEqual:]
+ -[CSBundleFilterEscalatedIdentifiers .cxx_destruct]
+ -[CSBundleFilterEscalatedIdentifiers excludedAppBundleIdentifiers]
+ -[CSBundleFilterEscalatedIdentifiers fileProviderExcludedBundleIDs]
+ -[CSBundleFilterEscalatedIdentifiers hiddenAppBundleIdentifiers]
+ -[CSBundleFilterEscalatedIdentifiers initWithLockedAppBundleIdentifiers:hiddenAppBundleIdentifiers:mdmRestrictedBundleIdentifiers:excludedAppBundleIdentifiers:fileProviderExcludedBundleIDs:]
+ -[CSBundleFilterEscalatedIdentifiers lockedAppBundleIdentifiers]
+ -[CSBundleFilterEscalatedIdentifiers mdmRestrictedBundleIdentifiers]
+ -[CSSearchAgent _queryContextFromXPCDictionary:searchConnection:]
+ -[MDSearchableIndexService _decodeAttributeBackfillResultForGroup:plistBytes:]
+ -[MDSearchableIndexService _decodeBundleFilterEvaluationRequest:error:]
+ -[MDSearchableIndexService _evaluateFileProviderContainerGroups:excludedBundleIDs:allowedBundleIDs:completionHandler:]
+ -[MDSearchableIndexService _mergeFileProviderExcludedBundleIDsForRequest:lockedAppBundleIdentifiers:hiddenAppBundleIdentifiers:excludedAppBundleIdentifiers:]
+ -[MDSearchableIndexService _processIndexDataForBundle:protectionClass:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:donationXPCTraceID:deletes:completionHandler:]
+ -[MDSearchableIndexService _rejectIfDisallowedBundleID:]
+ -[MDSearchableIndexService _rejectIfNotInternal:reason:]
+ -[MDSearchableIndexService _resolveAttributeBackfillResultsForGroups:completionHandler:]
+ -[MDSearchableIndexService _resolveEscalatedIdentifiersForRequest:]
+ -[MDSearchableIndexService _resolveExcludedAppBundleIdentifiers]
+ -[MDSearchableIndexService _resolveFileProviderAndAttributeBackfillForRequest:escalated:completionHandler:]
+ -[MDSearchableIndexService _resolveHiddenAppBundleIdentifiers]
+ -[MDSearchableIndexService _resolveLockedAppBundleIdentifiers]
+ -[MDSearchableIndexService _resolveMDMRestrictedBundleIdentifiers]
+ -[MDSearchableIndexService _sendBundleFilterEvaluationReply:overConnection:indexID:evaluationReply:attributeBackfillResults:evaluationError:escalated:]
+ -[MDSearchableIndexService _validateAttributeBackfillGroup:]
+ -[MDSearchableIndexService _validateAttributeBackfillGroupsInRequest:]
+ -[MDSearchableIndexService _validateBundleFilterEvaluationRequest:]
+ -[MDSearchableIndexService _validateFileProviderContainerGroup:]
+ -[MDSearchableIndexService _validateFileProviderContainerGroupsInRequest:]
+ -[MDSearchableIndexService evaluateFilters:]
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
+ -[SPConcreteCoreSpotlightIndexer _oidPath:containsAnyOID:]
+ -[SPConcreteCoreSpotlightIndexer _oidPathIsHidden:visibility:]
+ -[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]
+ -[SPConcreteCoreSpotlightIndexer _resumeIndexOnLockSuspendQueue]
+ -[SPConcreteCoreSpotlightIndexer _test_isSuspending]
+ -[SPConcreteCoreSpotlightIndexer dispatchDeviceLockSuspendToGroup:]
+ -[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:donationXPCTraceID:deletes:canCreateNewIndex:completionHandler:]
+ -[SPConcreteCoreSpotlightIndexer lockSuspendQueue]
+ -[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:outstandingMaintenance:]
+ -[SPCoreSpotlightIndexer _finishLocalizedStringUsageTask:identifier:reporter:]
+ -[SPCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:completionHandler:]
+ -[SPCoreSpotlightIndexer _sampleLocalizedStringUsageWithReporter:completion:]
+ -[SPCoreSpotlightIndexer indexFromBundle:fromClient:protectionClass:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:donationXPCTraceID:deletes:canCreateNewIndex:completionHandler:]
+ -[SPCoreSpotlightTask _knownDisabledBundleIDsFromBundleIDs:excludingFPBundleIDs:]
+ -[SPCoreSpotlightTask _makeAdditionalQueryGroupsForQueryContext:]
+ -[SPCoreSpotlightTask _makeInstantAnswersQueryGroupsForQueryContext:]
+ -[SPCoreSpotlightTask _makeNotificationSourcesQueryStringWithBundleIDs:]
+ -[SPCoreSpotlightTask _makePrefsQueryStringWithPrefsDisabledBundles:]
+ -[SPLocalizedStringUsageReporter addCensus:]
+ -[SPLocalizedStringUsageReporter cancelFlag]
+ -[SPLocalizedStringUsageReporter cancel]
+ -[SPLocalizedStringUsageReporter censusCount]
+ -[SPLocalizedStringUsageReporter claimTerminalCall]
+ -[SPLocalizedStringUsageReporter init]
+ -[SPLocalizedStringUsageReporter isCanceled]
+ -[SPLocalizedStringUsageReporter payload]
+ GCC_except_table102
+ GCC_except_table104
+ GCC_except_table1067
+ GCC_except_table1068
+ GCC_except_table1077
+ GCC_except_table1093
+ GCC_except_table1134
+ GCC_except_table1190
+ GCC_except_table1224
+ GCC_except_table1230
+ GCC_except_table1231
+ GCC_except_table1237
+ GCC_except_table1238
+ GCC_except_table1240
+ GCC_except_table1249
+ GCC_except_table1251
+ GCC_except_table1266
+ GCC_except_table127
+ GCC_except_table1272
+ GCC_except_table128
+ GCC_except_table129
+ GCC_except_table1290
+ GCC_except_table1306
+ GCC_except_table131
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
+ GCC_except_table176
+ GCC_except_table177
+ GCC_except_table178
+ GCC_except_table179
+ GCC_except_table180
+ GCC_except_table181
+ GCC_except_table182
+ GCC_except_table183
+ GCC_except_table184
+ GCC_except_table185
+ GCC_except_table186
+ GCC_except_table187
+ GCC_except_table188
+ GCC_except_table189
+ GCC_except_table19
+ GCC_except_table190
+ GCC_except_table192
+ GCC_except_table193
+ GCC_except_table194
+ GCC_except_table195
+ GCC_except_table196
+ GCC_except_table197
+ GCC_except_table198
+ GCC_except_table199
+ GCC_except_table200
+ GCC_except_table201
+ GCC_except_table202
+ GCC_except_table206
+ GCC_except_table207
+ GCC_except_table324
+ GCC_except_table335
+ GCC_except_table337
+ GCC_except_table348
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
+ GCC_except_table53
+ GCC_except_table551
+ GCC_except_table56
+ GCC_except_table589
+ GCC_except_table592
+ GCC_except_table60
+ GCC_except_table603
+ GCC_except_table604
+ GCC_except_table605
+ GCC_except_table64
+ GCC_except_table643
+ GCC_except_table657
+ GCC_except_table66
+ GCC_except_table669
+ GCC_except_table67
+ GCC_except_table692
+ GCC_except_table698
+ GCC_except_table70
+ GCC_except_table717
+ GCC_except_table718
+ GCC_except_table728
+ GCC_except_table764
+ GCC_except_table789
+ GCC_except_table79
+ GCC_except_table790
+ GCC_except_table791
+ GCC_except_table81
+ GCC_except_table818
+ GCC_except_table87
+ GCC_except_table885
+ GCC_except_table909
+ GCC_except_table931
+ GCC_except_table935
+ GCC_except_table939
+ GCC_except_table94
+ GCC_except_table947
+ GCC_except_table970
+ GCC_except_table999
+ _CSAccessMetricsReportQuery
+ _CSAccessMetricsSendQueue.onceToken
+ _CSAccessMetricsSendQueue.queue
+ _CSShouldTraceMessagesDonation
+ _MDItemEventSourceBundleIdentifier
+ _OBJC_CLASS_$_CSAccessMetricsRegistry
+ _OBJC_CLASS_$_CSAccessMetricsReporter
+ _OBJC_CLASS_$_CSAccessTuple
+ _OBJC_CLASS_$_CSBundleFilterAttributeBackfillResult
+ _OBJC_CLASS_$_CSBundleFilterEscalatedIdentifiers
+ _OBJC_CLASS_$_CSBundleFilterEvaluationReply
+ _OBJC_CLASS_$_CSBundleFilterEvaluationRequest
+ _OBJC_CLASS_$_SPLocalizedStringUsageReporter
+ _OBJC_IVAR_$_CSAccessMetricsRegistry._lock
+ _OBJC_IVAR_$_CSAccessMetricsRegistry._seen
+ _OBJC_IVAR_$_CSAccessTuple._client
+ _OBJC_IVAR_$_CSAccessTuple._hash
+ _OBJC_IVAR_$_CSAccessTuple._kind
+ _OBJC_IVAR_$_CSAccessTuple._target
+ _OBJC_IVAR_$_CSBundleFilterEscalatedIdentifiers._excludedAppBundleIdentifiers
+ _OBJC_IVAR_$_CSBundleFilterEscalatedIdentifiers._fileProviderExcludedBundleIDs
+ _OBJC_IVAR_$_CSBundleFilterEscalatedIdentifiers._hiddenAppBundleIdentifiers
+ _OBJC_IVAR_$_CSBundleFilterEscalatedIdentifiers._lockedAppBundleIdentifiers
+ _OBJC_IVAR_$_CSBundleFilterEscalatedIdentifiers._mdmRestrictedBundleIdentifiers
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
+ _OBJC_METACLASS_$_CSAccessMetricsRegistry
+ _OBJC_METACLASS_$_CSAccessMetricsReporter
+ _OBJC_METACLASS_$_CSAccessTuple
+ _OBJC_METACLASS_$_CSBundleFilterEscalatedIdentifiers
+ _OBJC_METACLASS_$_SPLocalizedStringUsageReporter
+ _SPBundleFilterAllowedAttributeBackfillAttributeNames.onceToken
+ _SPBundleFilterAllowedAttributeBackfillAttributeNames.sAllowed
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
+ _SpotlightServicesLibraryCore.frameworkLibrary
+ __MDPlistContainerAllocFailure
+ __OBJC_$_CLASS_METHODS_CSAccessMetricsRegistry
+ __OBJC_$_CLASS_METHODS_CSAccessMetricsReporter
+ __OBJC_$_INSTANCE_METHODS_CSAccessMetricsRegistry
+ __OBJC_$_INSTANCE_METHODS_CSAccessTuple
+ __OBJC_$_INSTANCE_METHODS_CSBundleFilterEscalatedIdentifiers
+ __OBJC_$_INSTANCE_METHODS_SPLocalizedStringUsageReporter
+ __OBJC_$_INSTANCE_VARIABLES_CSAccessMetricsRegistry
+ __OBJC_$_INSTANCE_VARIABLES_CSAccessTuple
+ __OBJC_$_INSTANCE_VARIABLES_CSBundleFilterEscalatedIdentifiers
+ __OBJC_$_INSTANCE_VARIABLES_SPLocalizedStringUsageReporter
+ __OBJC_$_PROP_LIST_CSBundleFilterEscalatedIdentifiers
+ __OBJC_CLASS_RO_$_CSAccessMetricsRegistry
+ __OBJC_CLASS_RO_$_CSAccessMetricsReporter
+ __OBJC_CLASS_RO_$_CSAccessTuple
+ __OBJC_CLASS_RO_$_CSBundleFilterEscalatedIdentifiers
+ __OBJC_CLASS_RO_$_SPLocalizedStringUsageReporter
+ __OBJC_METACLASS_RO_$_CSAccessMetricsRegistry
+ __OBJC_METACLASS_RO_$_CSAccessMetricsReporter
+ __OBJC_METACLASS_RO_$_CSAccessTuple
+ __OBJC_METACLASS_RO_$_CSBundleFilterEscalatedIdentifiers
+ __OBJC_METACLASS_RO_$_SPLocalizedStringUsageReporter
+ __SDEventMonitorSetUserInfoError
+ __SISampleStringFieldCensus
+ ___107-[MDSearchableIndexService _resolveFileProviderAndAttributeBackfillForRequest:escalated:completionHandler:]_block_invoke
+ ___107-[MDSearchableIndexService _resolveFileProviderAndAttributeBackfillForRequest:escalated:completionHandler:]_block_invoke_2
+ ___107-[MDSearchableIndexService _resolveFileProviderAndAttributeBackfillForRequest:escalated:completionHandler:]_block_invoke_3
+ ___118-[MDSearchableIndexService _evaluateFileProviderContainerGroups:excludedBundleIDs:allowedBundleIDs:completionHandler:]_block_invoke
+ ___118-[MDSearchableIndexService _evaluateFileProviderContainerGroups:excludedBundleIDs:allowedBundleIDs:completionHandler:]_block_invoke_2
+ ___154-[SPCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:completionHandler:]_block_invoke
+ ___154-[SPCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:completionHandler:]_block_invoke_2
+ ___173-[SPConcreteCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:visibility:completionHandler:]_block_invoke
+ ___173-[SPConcreteCoreSpotlightIndexer _matchFileProviderContainerExclusionsForBundleID:identifiers:knownOIDPaths:excludedBundleIDs:allowedBundleIDs:visibility:completionHandler:]_block_invoke_2
+ ___234-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:donationXPCTraceID:deletes:canCreateNewIndex:completionHandler:]_block_invoke
+ ___234-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:donationXPCTraceID:deletes:canCreateNewIndex:completionHandler:]_block_invoke_2
+ ___234-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:donationXPCTraceID:deletes:canCreateNewIndex:completionHandler:]_block_invoke_3
+ ___234-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:donationXPCTraceID:deletes:canCreateNewIndex:completionHandler:]_block_invoke_4
+ ___234-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:donationXPCTraceID:deletes:canCreateNewIndex:completionHandler:]_block_invoke_5
+ ___242-[SPCoreSpotlightIndexer indexFromBundle:fromClient:protectionClass:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:donationXPCTraceID:deletes:canCreateNewIndex:completionHandler:]_block_invoke
+ ___242-[SPCoreSpotlightIndexer indexFromBundle:fromClient:protectionClass:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:donationXPCTraceID:deletes:canCreateNewIndex:completionHandler:]_block_invoke_2
+ ___30-[SPCoreSpotlightIndexer init]_block_invoke_7
+ ___31-[SPCoreSpotlightIndexer start]_block_invoke_5
+ ___31-[SPCoreSpotlightIndexer start]_block_invoke_6
+ ___31-[SPCoreSpotlightIndexer start]_block_invoke_7
+ ___41+[CSAccessMetricsRegistry sharedRegistry]_block_invoke
+ ___44-[MDSearchableIndexService evaluateFilters:]_block_invoke
+ ___44-[SPConcreteCoreSpotlightIndexer closeIndex]_block_invoke
+ ___58-[SPConcreteCoreSpotlightIndexer _oidPath:containsAnyOID:]_block_invoke
+ ___64-[SPConcreteCoreSpotlightIndexer _resumeIndexOnLockSuspendQueue]_block_invoke
+ ___64-[SPConcreteCoreSpotlightIndexer _resumeIndexOnLockSuspendQueue]_block_invoke_2
+ ___67-[SPConcreteCoreSpotlightIndexer dispatchDeviceLockSuspendToGroup:]_block_invoke
+ ___77-[SPCoreSpotlightIndexer _sampleLocalizedStringUsageWithReporter:completion:]_block_invoke
+ ___77-[SPCoreSpotlightIndexer _sampleLocalizedStringUsageWithReporter:completion:]_block_invoke_2
+ ___78-[SPCoreSpotlightIndexer _finishLocalizedStringUsageTask:identifier:reporter:]_block_invoke
+ ___83-[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:outstandingMaintenance:]_block_invoke
+ ___83-[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:outstandingMaintenance:]_block_invoke_2
+ ___83-[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:outstandingMaintenance:]_block_invoke_3
+ ___88-[MDSearchableIndexService _resolveAttributeBackfillResultsForGroups:completionHandler:]_block_invoke
+ ___88-[MDSearchableIndexService _resolveAttributeBackfillResultsForGroups:completionHandler:]_block_invoke_2
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_2
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_3
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_4
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_5
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_6
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_7
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_8
+ ___97-[SPConcreteCoreSpotlightIndexer _openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:]_block_invoke_9
+ ___CSAccessMetricsSendQueue_block_invoke
+ ___CSAccessMetricsSend_block_invoke
+ ___CSAccessMetricsSend_block_invoke_2
+ ___MDQueryCreateStringByAddingBackslashEscapes
+ ___SPBundleFilterAllowedAttributeBackfillAttributeNames_block_invoke
+ ___SpotlightServicesLibraryCore_block_invoke
+ ____bgst_queue_block_invoke
+ ___bgst_complete_task_block_invoke
+ ___bgst_expire_task_block_invoke
+ ___bgst_register_task_block_invoke
+ ___block_descriptor_112_e8_32s40s48s56s_e63_v32?0"CSBundleFilterEvaluationReply"8"NSArray"16"NSError"24ls32l8s40l8s48l8s56l8
+ ___block_descriptor_160_e8_32s40s48s56s64s72s80r88r96r104r112r120w_e69_v48?0"SPQueryJob"8q16Q24^{__MDStoreOIDArray=}32^{__MDPlistBytes=}40lw120l8r80l8r88l8s32l8s40l8r96l8r104l8r112l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_162_e8_32s40s48s56s64s72s80s88s96s104s112s120bs_e5_v8?0ls32l8s120l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8
+ ___block_descriptor_168_e8_32s40s48s56s64s72s80s88s96s104s112s120r128r136r_e40_v16?0"SPConcreteCoreSpotlightIndexer"8ls32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8r120l8r128l8r136l8
+ ___block_descriptor_202_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136bs144w_e18_v20?0^{__SI=}8C16lw144l8s136l8s32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8
+ ___block_descriptor_48_e8_32s40r_e17_v16?0"NSArray"8lr40l8s32l8
+ ___block_descriptor_48_e8_32s40s_e25_v16?0"OSLogEventProxy"8ls32l8s40l8
+ ___block_descriptor_48_e8_32s40s_e37_v24?0Q8"OSLogEventStreamPosition"16ls32l8s40l8
+ ___block_descriptor_48_e8_32s40s_e38_v16?0r^{SIStringFieldCensus=QQQQQQQ}8ls32l8s40l8
+ ___block_descriptor_56_e8_32s40r48r_e51_v24?0"CSBundleFilterEvaluationReply"8"NSError"16lr40l8r48l8s32l8
+ ___block_descriptor_56_e8_32s40s48s_e35_v32?0"NSString"8"NSString"16^B24ls32l8s40l8s48l8
+ ___block_descriptor_59_e8_32s40s48r_e5_v8?0lr48l8s32l8s40l8
+ ___block_descriptor_64_e8_32bs40r48r56r_e5_v8?0ls32l8r40l8r48l8r56l8
+ ___block_descriptor_64_e8_32s40s48r_e5_v8?0ls32l8r48l8s40l8
+ ___block_descriptor_72_e8_32s40s48s56s64bs_e22_v16?0"NSDictionary"8ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_73_e8_32s40s48s56r64r_e5_v8?0lr56l8r64l8s32l8s40l8s48l8
+ ___block_descriptor_80_e8_32s40s48s56s64r72r_e20_v24?08"NSError"16ls32l8s40l8r64l8r72l8s48l8s56l8
+ ___block_descriptor_80_e8_32s40s48s56s64r72r_e41_v32?0"NSArray"8"NSArray"16"NSError"24lr64l8r72l8s32l8s40l8s48l8s56l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72s80bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___getSSCopyExcludedAppBundleIDsFromPreferencesCacheSymbolLoc_block_invoke
+ ___isWellFormedBundleID_block_invoke
+ ___logForCSLogCategoryDonationTracing_block_invoke
+ ___syslogCollectSlice_block_invoke
+ ___syslogMakeStream_block_invoke
+ __bgst_queue
+ __bgst_queue.onceToken
+ __bgst_queue.queue
+ __exit
+ __oidPath:containsAnyOID:.nonDigits
+ __oidPath:containsAnyOID:.onceToken
+ __openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:.lastReport
+ __openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:.lastTime
+ __openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:.onceToken
+ __openIndexOnLockSuspendQueue:shouldReindexAll:readOnly:forcePC:.totalCost
+ _audit_stringSpotlightServices
+ _bgst_complete_task
+ _bgst_expire_task
+ _bgst_register_task
+ _bundleIDsOutsideScope
+ _bundleIDsPassingGrammar
+ _clock_gettime_nsec_np
+ _fd_resource_error_count
+ _fd_thread_resource_error_count
+ _getSSCopyExcludedAppBundleIDsFromPreferencesCacheSymbolLoc.ptr
+ _isWellFormedBundleID
+ _isWellFormedBundleID.allowed
+ _isWellFormedBundleID.once
+ _kSPUserActivityPurgeTargets_block_invoke_11.registered
+ _kSyslogSliceDurations
+ _logForCSLogCategoryDonationTracing
+ _logForCSLogCategoryDonationTracing.onceToken
+ _logForCSLogCategoryDonationTracing.sDonationTracingLog
+ _objc_retain_x7
+ _sFdRecycleClaimed
+ _sFdRecycleEnabledUptimeNs
+ _sFdRecycleWouldHaveFiredLogged
+ _sFdUnattributedShortageLogged
+ _set_dir_stats
+ _sharedRegistry.onceToken
+ _sharedRegistry.sharedInstance
+ _strchr
+ _stringQueryTemplatesOnly
+ _syslogDateString
+ _syslogEventTimestamp
+ _syslogFileGeneration
+ _syslogLocalTimeString
+ _syslogLossMarker
+ _syslogRotateGenerations
+ _syslogSliceStamp
+ _syslogWriteHeader
+ _syslogWriteLine
+ _syslogWriteTrailer
+ _touch_crash_state
+ _xpc_data_get_bytes_ptr
+ _xpc_data_get_length
- -[MDSearchableIndexService _processIndexDataForBundle:protectionClass:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:deletes:completionHandler:]
- -[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:deletes:canCreateNewIndex:completionHandler:]
- -[SPConcreteCoreSpotlightIndexer suspendIndexForDeviceLock:]
- -[SPCoreSpotlightIndexer indexFromBundle:fromClient:protectionClass:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:deletes:canCreateNewIndex:completionHandler:]
- -[SPCoreSpotlightTask _makeAdditionalQueryStringForQueryContext:]
- -[SPCoreSpotlightTask _makeFilterQueryStringForQueryContext:]
- -[SPCoreSpotlightTask _makeInstantAnswersQueryStringForQueryContext:]
- -[SPCoreSpotlightTask _makePrefsQueryStringWithBundleIDs:prefsDisabledBundles:]
- GCC_except_table1012
- GCC_except_table1013
- GCC_except_table1022
- GCC_except_table1039
- GCC_except_table105
- GCC_except_table108
- GCC_except_table1083
- GCC_except_table1088
- GCC_except_table113
- GCC_except_table114
- GCC_except_table1173
- GCC_except_table1179
- GCC_except_table1180
- GCC_except_table1186
- GCC_except_table1187
- GCC_except_table1188
- GCC_except_table1189
- GCC_except_table1198
- GCC_except_table1200
- GCC_except_table1215
- GCC_except_table1221
- GCC_except_table1225
- GCC_except_table123
- GCC_except_table124
- GCC_except_table125
- GCC_except_table1255
- GCC_except_table1262
- GCC_except_table1269
- GCC_except_table1283
- GCC_except_table1300
- GCC_except_table134
- GCC_except_table135
- GCC_except_table136
- GCC_except_table1378
- GCC_except_table1379
- GCC_except_table138
- GCC_except_table1381
- GCC_except_table1388
- GCC_except_table1448
- GCC_except_table1455
- GCC_except_table150
- GCC_except_table151
- GCC_except_table152
- GCC_except_table153
- GCC_except_table154
- GCC_except_table155
- GCC_except_table156
- GCC_except_table157
- GCC_except_table158
- GCC_except_table1582
- GCC_except_table1583
- GCC_except_table161
- GCC_except_table162
- GCC_except_table163
- GCC_except_table165
- GCC_except_table166
- GCC_except_table314
- GCC_except_table322
- GCC_except_table332
- GCC_except_table338
- GCC_except_table362
- GCC_except_table372
- GCC_except_table386
- GCC_except_table419
- GCC_except_table420
- GCC_except_table424
- GCC_except_table447
- GCC_except_table45
- GCC_except_table476
- GCC_except_table477
- GCC_except_table48
- GCC_except_table492
- GCC_except_table493
- GCC_except_table50
- GCC_except_table51
- GCC_except_table52
- GCC_except_table523
- GCC_except_table54
- GCC_except_table547
- GCC_except_table561
- GCC_except_table564
- GCC_except_table576
- GCC_except_table577
- GCC_except_table58
- GCC_except_table61
- GCC_except_table615
- GCC_except_table629
- GCC_except_table640
- GCC_except_table659
- GCC_except_table665
- GCC_except_table684
- GCC_except_table685
- GCC_except_table695
- GCC_except_table723
- GCC_except_table748
- GCC_except_table749
- GCC_except_table750
- GCC_except_table77
- GCC_except_table776
- GCC_except_table80
- GCC_except_table842
- GCC_except_table86
- GCC_except_table866
- GCC_except_table887
- GCC_except_table89
- GCC_except_table891
- GCC_except_table895
- GCC_except_table923
- GCC_except_table95
- GCC_except_table952
- GCC_except_table983
- _OBJC_IVAR_$_SPConcreteCoreSpotlightIndexer._suspending
- _OUTLINED_FUNCTION_46
- __SDEventMonitorErrorMake
- ___215-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:deletes:canCreateNewIndex:completionHandler:]_block_invoke
- ___215-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:deletes:canCreateNewIndex:completionHandler:]_block_invoke_2
- ___215-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:deletes:canCreateNewIndex:completionHandler:]_block_invoke_3
- ___215-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:deletes:canCreateNewIndex:completionHandler:]_block_invoke_4
- ___215-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:deletes:canCreateNewIndex:completionHandler:]_block_invoke_5
- ___223-[SPCoreSpotlightIndexer indexFromBundle:fromClient:protectionClass:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:deletes:canCreateNewIndex:completionHandler:]_block_invoke
- ___223-[SPCoreSpotlightIndexer indexFromBundle:fromClient:protectionClass:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:deletes:canCreateNewIndex:completionHandler:]_block_invoke_2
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
- ___block_descriptor_152_e8_32s40s48s56s64s72r80r88r96r104r112w_e69_v48?0"SPQueryJob"8q16Q24^{__MDStoreOIDArray=}32^{__MDPlistBytes=}40lw112l8r72l8s32l8r80l8r88l8r96l8r104l8s40l8s48l8s56l8s64l8
- ___block_descriptor_154_e8_32s40s48s56s64s72s80s88s96s104s112s120bs_e5_v8?0ls32l8s120l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8
- ___block_descriptor_160_e8_32s40s48s56s64s72s80s88s96s104s112s120r128r136r_e40_v16?0"SPConcreteCoreSpotlightIndexer"8ls32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8r120l8r128l8r136l8
- ___block_descriptor_194_e8_32s40s48s56s64s72s80s88s96s104s112s120s128s136bs144w_e18_v20?0^{__SI=}8C16lw144l8s136l8s32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8s112l8s120l8s128l8
- ___block_descriptor_40_e8_32s_e25_v16?0"OSLogEventProxy"8ls32l8
- ___block_descriptor_40_e8_32s_e37_v24?0Q8"OSLogEventStreamPosition"16ls32l8
- ___block_descriptor_72_e8_32s40s48s56r64r_e5_v8?0lr56l8r64l8s32l8s40l8s48l8
- ___collectSpotlightLogs_block_invoke_2
- _openIndex:shouldReindexAll:readOnly:forcePC:.lastReport
- _openIndex:shouldReindexAll:readOnly:forcePC:.lastTime
- _openIndex:shouldReindexAll:readOnly:forcePC:.onceToken
- _openIndex:shouldReindexAll:readOnly:forcePC:.totalCost
CStrings:
+ " && _kMDItemBundleID!=\"com.apple.people.screenTimeRequest\" && _kMDItemBundleID!=\"com.apple.Preferences\""
+ "### BEGIN slice=[%@, %@]\n"
+ "### END status=%s events=%llu lossEvents=%llu lossMessages=%llu%s writeFailures=%llu\n"
+ "### LOG LOSS: %u%s message(s) dropped between %@ and %@\n"
+ "###collectSpotlightLogs Deadline reached after %zu of %zu slices"
+ "###collectSpotlightLogs Failed to create stream for slice"
+ "###collectSpotlightLogs Getting spotlight oslog past 60 mins in %zu slices, newest first"
+ "###collectSpotlightLogs Timeout draining oslog handlers"
+ "###collectSpotlightLogs Write failed, log will be short: %@"
+ "#apphistory dropping action for %@: attribute set encoding was abandoned"
+ "%@ == \"%@\""
+ "%@.%06d%c%02ld%02ld"
+ "%Y%m%dT%H%M%S%z"
+ "%Y-%m-%d %H:%M:%S"
+ "%Y-%m-%d %H:%M:%S%z"
+ "%ld%@"
+ "%llu"
+ "(!((%@) || (%@) || (%@) || (%@) || ((%@)%@)))"
+ "(_kMDItemBundleID = \"com.apple.usernotificationsd\" && %@)"
+ "(all)"
+ "(qid=%ld, bid=%s, context) Filtering out prefs disabled bundle %s"
+ "+"
+ "+ (counter saturated)"
+ "-[MDSearchableIndexService evaluateFilters:]"
+ "-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:donationXPCTraceID:deletes:canCreateNewIndex:completionHandler:]_block_invoke"
+ ".1.%@.log"
+ "0123456789"
+ "23F"
+ "3rd party"
+ "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-."
+ "Access"
+ "AppProtection bundle IDs"
+ "Attempt to access Mail by client %@"
+ "BGST activity:%@ already registered, launch handler unchanged"
+ "BGST activity:%@ rejected, never registered in this process"
+ "Client %@ passed a non-string %@ entry; dropping it"
+ "Client %@ passed malformed %@ entry (%@); dropping it"
+ "Client %@ sent a query without a context dictionary"
+ "Client %@ trying to search additional bundle (%@) without having entitlement %@"
+ "Client %@ trying to use instant answers without being an allowed client"
+ "ClientBundleID"
+ "DaemonName"
+ "Donation dispatched to concrete indexer, donationXPCTraceID=%llu bundleID=%@ dataclass=%@ itemsBytes=%lu deletesBytes=%lu"
+ "DonationTracing"
+ "Excluded Apps bundle IDs"
+ "Failed to deserialize user info property list, class:%@, error:%@"
+ "Failed to expire BGST activity:%@, completing instead, error:%@"
+ "Ignoring supplemental query fields from client %@"
+ "IsCrossBundle"
+ "MDM-restricted bundle IDs"
+ "Non-internal client %@ requested %s"
+ "Re-serializing %lu donated items after collaboration lookup was refused by the plist builder (nesting too deep?); indexing them without the collaboration attributes"
+ "Received \"%s\" notification with no event name"
+ "Registered BGST activity:%@"
+ "SIOpenIndexAtPathWithCallbacks"
+ "SSCopyExcludedAppBundleIDsFromPreferencesCache"
+ "TRUNCATED-deadline"
+ "TRUNCATED-no-stream"
+ "TRUNCATED-undrained"
+ "TargetBundleID"
+ "Task %@ sampled %lu indexes, payload:%@"
+ "[ProtectedApps] container item donated: owner:%@ provider:%@"
+ "_kMDItemOIDPath"
+ "abi"
+ "additionalBundleIDs"
+ "additionalQueries"
+ "aq"
+ "attribute backfill"
+ "com.apple.corespotlight.syslog-collect"
+ "com.apple.distnoted.matching.trusted"
+ "com.apple.searchd.bgst"
+ "com.apple.searchd.reportLocalizedStringUsage"
+ "com.apple.spotlight.CSAccessMetrics.send"
+ "com.apple.spotlight.index.BundleAccess"
+ "com.apple.spotlight.index.LocalizedStringUsage"
+ "com.apple.spotlight.lockSuspendQueue.%@"
+ "complete"
+ "create-open of the new index"
+ "cross-bundle exclusion match"
+ "disableBundles"
+ "donation-xpc-trace-id"
+ "evaluate-filters-data"
+ "evaluate-filters-data-size"
+ "evaluate_filters"
+ "failed to encode bundle filter evaluation reply %@"
+ "fd recycle would have fired (%{public}@, EMFILE for %llus)"
+ "fetchAttributes has no index for protectionClass:%@, bundleID:%@"
+ "iab"
+ "iaq"
+ "index directory probe"
+ "instantAnswersBundleIDs"
+ "instantAnswersQueries"
+ "invalid"
+ "kMDItemCreator"
+ "localizedFieldCount"
+ "localizedVariantCount"
+ "not written"
+ "openIndex %@: %s failed for lack of file descriptors (%d); retry in %llus"
+ "openIndex %{public}@: open failed (%d) while fd shortages were counted"
+ "openIndex %{public}@: out of file descriptors (EMFILE) for %llus; exiting to recycle (crash record %{public}s)"
+ "prefsDisabledBundles"
+ "regularFieldCount"
+ "sampledPages"
+ "softlink:r:path:/System/Library/PrivateFrameworks/SpotlightServices.framework/SpotlightServices"
+ "stream-error"
+ "v16@?0r^{SIStringFieldCensus=QQQQQQQ}8"
+ "v24@?0@\"CSBundleFilterEvaluationReply\"8@\"NSError\"16"
+ "v32@?0@\"CSBundleFilterEvaluationReply\"8@\"NSArray\"16@\"NSError\"24"
+ "v32@?0@\"NSArray\"8@\"NSArray\"16@\"NSError\"24"
+ "v32@?0@\"NSString\"8@\"NSString\"16^B24"
+ "written"
+ "\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf01"
- "###collectSpotlightLogs  Writing to file: %s"
- "###collectSpotlightLogs Failed to truncate file: %s"
- "###collectSpotlightLogs Getting spotlight oslog past 60 mins"
- "###collectSpotlightLogs Timeout on getting oslog stream"
- "("
- "(!((%@) || (%@) || (%@) || ((%@) && _kMDItemBundleID!=\"com.apple.people.screenTimeRequest\")))"
- "(%@ == %@)"
- "((%@) && (%@))"
- "-[SPConcreteCoreSpotlightIndexer indexFromBundle:fromClient:personaID:options:items:itemsText:itemsHTML:clientState:expectedClientState:clientStateName:donationTimestamp:deletes:canCreateNewIndex:completionHandler:]_block_invoke"
- ".%d.log"
- ".1.log"
- "Failed to expire task %@ with error: %@"
- "Failed to expire task with error"
- "Registering BGST activity:%@"
- "Registering BGST repeating task %@"
- "Using disabledBundleIDs for (%ld, %s)"
- "With filters: %@"
- "_kMDItemOID"
- "\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xc1"
```
