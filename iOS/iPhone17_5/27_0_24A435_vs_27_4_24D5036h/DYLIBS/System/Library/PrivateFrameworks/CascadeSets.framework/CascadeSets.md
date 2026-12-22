## CascadeSets

> `/System/Library/PrivateFrameworks/CascadeSets.framework/CascadeSets`

```diff

-250.0.0.3.0
-  __TEXT.__text: 0xaa058
-  __TEXT.__objc_methlist: 0x66a4
-  __TEXT.__const: 0x3cc8
-  __TEXT.__gcc_except_tab: 0x18bc
-  __TEXT.__cstring: 0x8d47
-  __TEXT.__oslogstring: 0x5410
+259.7.0.1.0
+  __TEXT.__text: 0xb67e0
+  __TEXT.__objc_methlist: 0x6b3c
+  __TEXT.__const: 0x45a8
+  __TEXT.__gcc_except_tab: 0x1740
+  __TEXT.__cstring: 0xa067
+  __TEXT.__oslogstring: 0x5912
   __TEXT.__dlopen_cstrs: 0x3d8
-  __TEXT.__swift5_typeref: 0xe33
-  __TEXT.__constg_swiftt: 0x16bc
-  __TEXT.__swift5_reflstr: 0x1354
-  __TEXT.__swift5_fieldmd: 0x1a1c
-  __TEXT.__swift5_builtin: 0xf0
+  __TEXT.__swift5_typeref: 0x1025
+  __TEXT.__constg_swiftt: 0x199c
+  __TEXT.__swift5_reflstr: 0x16ed
+  __TEXT.__swift5_fieldmd: 0x1da4
+  __TEXT.__swift5_builtin: 0x118
   __TEXT.__swift5_assocty: 0x68
-  __TEXT.__swift5_proto: 0x214
-  __TEXT.__swift5_types: 0x1cc
-  __TEXT.__swift5_capture: 0x1b0
-  __TEXT.__swift5_mpenum: 0xd0
-  __TEXT.__swift5_protos: 0x38
-  __TEXT.__unwind_info: 0x3220
-  __TEXT.__eh_frame: 0x2970
+  __TEXT.__swift5_proto: 0x26c
+  __TEXT.__swift5_types: 0x210
+  __TEXT.__swift5_capture: 0x230
+  __TEXT.__swift5_mpenum: 0x100
+  __TEXT.__swift5_protos: 0x40
+  __TEXT.__unwind_info: 0x3550
+  __TEXT.__eh_frame: 0x2ff8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1ca8
-  __DATA_CONST.__objc_classlist: 0x510
+  __DATA_CONST.__const: 0x1d20
+  __DATA_CONST.__objc_classlist: 0x548
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0x1c8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3278
+  __DATA_CONST.__objc_selrefs: 0x3468
   __DATA_CONST.__objc_protorefs: 0x98
-  __DATA_CONST.__objc_superrefs: 0x360
+  __DATA_CONST.__objc_superrefs: 0x388
   __DATA_CONST.__objc_arraydata: 0x168
-  __DATA_CONST.__got: 0x6d8
-  __AUTH_CONST.__const: 0x38e8
-  __AUTH_CONST.__cfstring: 0x5ce0
-  __AUTH_CONST.__objc_const: 0x12428
-  __AUTH_CONST.__weak_auth_got: 0x18
+  __DATA_CONST.__got: 0x718
+  __AUTH_CONST.__const: 0x43b8
+  __AUTH_CONST.__cfstring: 0x60c0
+  __AUTH_CONST.__objc_const: 0x132a0
   __AUTH_CONST.__objc_intobj: 0x558
   __AUTH_CONST.__objc_arrayobj: 0x78
   __AUTH_CONST.__objc_floatobj: 0x40
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0xd70
-  __AUTH.__objc_data: 0x1278
-  __AUTH.__data: 0x6d0
-  __DATA.__objc_ivar: 0x694
-  __DATA.__data: 0x1a10
-  __DATA.__bss: 0x1d40
+  __AUTH_CONST.__auth_got: 0xdd0
+  __AUTH.__objc_data: 0x3e8
+  __AUTH.__data: 0x268
+  __DATA.__objc_ivar: 0x6f4
+  __DATA.__data: 0x1b50
+  __DATA.__bss: 0x1f30
   __DATA.__common: 0xa8
-  __DATA_DIRTY.__objc_data: 0x1890
-  __DATA_DIRTY.__data: 0x13f0
-  __DATA_DIRTY.__bss: 0x540
+  __DATA_DIRTY.__objc_data: 0x2910
+  __DATA_DIRTY.__data: 0x1a90
+  __DATA_DIRTY.__bss: 0x658
   __DATA_DIRTY.__common: 0x20
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 95609052-5E27-3A9A-928A-51913485D5EF
-  Functions: 4615
-  Symbols:   5131
-  CStrings:  1325
+  UUID: A319794A-E65C-3FB2-BC05-F7C0296B46D3
+  Functions: 4939
+  Symbols:   5345
+  CStrings:  1408
 
Symbols:
+ +[CCDatabaseItemFieldIndexer descriptorAllowList:allowsDescriptors:]
+ +[CCDatabaseItemFieldIndexer fieldTypeForIndexedFieldType:inConfiguration:]
+ +[CCDatabaseItemFieldIndexer indexerForPredicate:contentIndexer:metaContentIndexer:error:]
+ +[CCDatabaseItemFieldIndexer indexerFromConfiguration:forBlobTable:descriptors:itemType:]
+ +[CCDatabaseItemFieldIndexer validatePredicate:againstConfiguration:descriptors:itemType:error:]
+ +[CCDerivationPropagationSummary supportsSecureCoding]
+ +[CCDerivationReconciliationSummary supportsSecureCoding]
+ +[CCItemFieldPredicate _predicateWithCompoundOperator:subPredicates:error:]
+ +[CCItemFieldPredicate predicateWithAndSubPredicates:error:]
+ +[CCItemFieldPredicate predicateWithFieldType:betweenNumberValue:andNumberValue:error:]
+ +[CCItemFieldPredicate predicateWithFieldType:equalsAnyOfNumberValues:error:]
+ +[CCItemFieldPredicate predicateWithFieldType:equalsAnyOfStringValues:error:]
+ +[CCItemFieldPredicate predicateWithNotSubPredicate:error:]
+ +[CCItemFieldPredicate predicateWithOrSubPredicates:error:]
+ +[CCSQLCommandCriterion criterionWithColumnName:onTable:LESSTHANColumnValue:]
+ +[CCSetConfiguration allSetConfigurations]
+ +[CCSetConfiguration derivationSourceSetConfigurations]
+ +[CCSetConfiguration partitionConfigurationForItemType:descriptors:error:]
+ +[CCSetDonation donationWithName:itemType:descriptors:service:serviceOptions:errorCode:priors:]
+ +[CCSetStoreAdminXPCClient propagateDerivationFromSet:clientId:attribution:error:]
+ +[CCSetStoreAdminXPCClient reconcileDerivationOnAllSets:clientId:shouldDeferBlock:error:]
+ -[CCDataResourceWriteAccess _requestAccessToResource:withMode:useCase:callerConnection:error:]
+ -[CCDataResourceWriteAccess requestAccessToResource:withMode:useCase:callerConnection:error:]
+ -[CCDatabaseItemRetriever _criterionForPredicate:]
+ -[CCDatabaseItemRetriever _enumerateSourceItemIdHashesMatchingIndexedFieldPredicate:writtenBeforeMicros:error:usingBlock:]
+ -[CCDatabaseItemRetriever _enumerateSourceItemIdHashesMatchingPredicate:writtenBeforeMicros:resumeFromWrittenDate:outMaxWrittenDateSeen:error:usingBlock:]
+ -[CCDatabaseItemRetriever _enumerateSourceItemIdHashesWithItemIdentifier:itemIdentifierType:writtenBeforeMicros:error:usingBlock:]
+ -[CCDatabaseItemRetriever _enumerateSourceItemIdHashesWithSourceItemIdentifier:writtenBeforeMicros:error:usingBlock:]
+ -[CCDatabaseItemRetriever _enumerateSourceItemIdHashesWrittenBeforeMicros:resumeFromWrittenDate:outMaxWrittenDateSeen:error:usingBlock:]
+ -[CCDatabaseItemRetriever _selectForEnumeratingSourceItemIdHashesMatchingPredicate:writtenBeforeMicros:error:]
+ -[CCDatabaseItemRetriever enumerateSourceItemIdHashesMatchingPredicate:writtenBeforeMicros:error:usingBlock:]
+ -[CCDatabaseItemRetriever enumerateSourceItemIdHashesMatchingPredicate:writtenBeforeMicros:resumeFromWrittenDate:outMaxWrittenDateSeen:error:usingBlock:]
+ -[CCDatabaseWriter enumerateUnwrittenLocalInstancesMatchingPredicate:resumeFromWrittenDate:outMaxWrittenDateSeen:error:usingBlock:]
+ -[CCDatabaseWriter validateItemFieldPredicate:error:]
+ -[CCDatabaseWriter(Compaction) _compactContiguousTombstonesForDeviceRowId:vectorType:minimumTombstoneAge:shouldDefer:scanSummary:error:]
+ -[CCDatabaseWriter(Compaction) _deleteRecordsForDeviceRowId:vectorType:sequenceRange:excludingRowId:error:]
+ -[CCDatabaseWriter(Compaction) _firstRowIdForDeviceRowId:vectorType:sequenceRange:rowId:error:]
+ -[CCDatabaseWriter(Compaction) _processRange:deviceRowId:vectorType:stateSets:error:]
+ -[CCDatabaseWriter(Compaction) _updateTombstoneRowsForDeviceRowId:vectorType:markerRowId:sequenceRange:skippedEmptyRun:error:]
+ -[CCDatabaseWriter(CorruptionRecovery) _checkLocalSequenceCounterRegressionForKey:scanSummary:deletionAllowed:outCorruptionDetected:error:]
+ -[CCDerivationPropagationSummary copyWithZone:]
+ -[CCDerivationPropagationSummary description]
+ -[CCDerivationPropagationSummary encodeWithCoder:]
+ -[CCDerivationPropagationSummary failedPartitionCount]
+ -[CCDerivationPropagationSummary initWithCoder:]
+ -[CCDerivationPropagationSummary initWithVisitedPartitionCount:refusedLivePrimaryCount:skippedProtectionClassCount:failedPartitionCount:]
+ -[CCDerivationPropagationSummary isComplete]
+ -[CCDerivationPropagationSummary refusedLivePrimaryCount]
+ -[CCDerivationPropagationSummary skippedProtectionClassCount]
+ -[CCDerivationPropagationSummary visitedPartitionCount]
+ -[CCDerivationReconciliationSummary completedPartitionCount]
+ -[CCDerivationReconciliationSummary copyWithZone:]
+ -[CCDerivationReconciliationSummary deferred]
+ -[CCDerivationReconciliationSummary description]
+ -[CCDerivationReconciliationSummary encodeWithCoder:]
+ -[CCDerivationReconciliationSummary failedPartitionCount]
+ -[CCDerivationReconciliationSummary initWithCoder:]
+ -[CCDerivationReconciliationSummary initWithScannedItemCount:missingPrimaryCount:completedPartitionCount:failedPartitionCount:deferred:]
+ -[CCDerivationReconciliationSummary isComplete]
+ -[CCDerivationReconciliationSummary missingPrimaryCount]
+ -[CCDerivationReconciliationSummary scannedItemCount]
+ -[CCDonationXPCClient endSetDonationWithOptions:fullSetPredicate:revisionToken:reply:]
+ -[CCIncrementalSetDonation designateAsFullSetForItemsMatchingPredicate:error:]
+ -[CCItemFieldPredicate subPredicates]
+ -[CCProvenanceScanSummary duplicateSequenceCount]
+ -[CCProvenanceScanSummary firstDuplicateSequence]
+ -[CCProvenanceScanSummary highestSequenceNumber]
+ -[CCProvenanceScanSummary initWithHighestSequenceNumber:scanComplete:duplicateSequenceCount:firstDuplicateSequence:scannedRowCount:]
+ -[CCProvenanceScanSummary scanComplete]
+ -[CCProvenanceScanSummary scannedRowCount]
+ -[CCProvenanceStateSets duplicateSequenceCount]
+ -[CCProvenanceStateSets firstDuplicateSequence]
+ -[CCProvenanceStateSets ineligibleRowCount]
+ -[CCProvenanceStateSets initWithEligibleSequences:compactedSequences:ineligibleRowCount:highestSequenceNumber:scanComplete:duplicateSequenceCount:firstDuplicateSequence:scannedRowCount:]
+ -[CCProvenanceStateSets scannedRowCount]
+ -[CCSet keyPrefixedSourceItemIdentifierForSourceItemIdentifierHash:]
+ -[CCSetChangePublisher validateBookmarkValue:]
+ -[CCSetChangeTokenState .cxx_destruct]
+ -[CCSetChangeTokenState failedResolutionCount]
+ -[CCSetChangeTokenState filterStatus]
+ -[CCSetChangeTokenState init]
+ -[CCSetChangeTokenState setFailedResolutionCount:]
+ -[CCSetChangeTokenState setFilterStatus:]
+ -[CCSetChangeTokenState setIdentifierAllowList]
+ -[CCSetChangeTokenState setSetIdentifierAllowList:]
+ -[CCSetChangeTokenState setUnfilteredSince:]
+ -[CCSetChangeTokenState unfilteredSince]
+ -[CCSetChangeXPCNotifier _failResolutionForToken:]
+ -[CCSetChangeXPCNotifier _fireEvent:token:]
+ -[CCSetChangeXPCNotifier _fireEvent:withReplyToToken:handler:]
+ -[CCSetChangeXPCNotifier _notifyAndResolveFilterForToken:set:event:]
+ -[CCSetChangeXPCNotifier _notifyChangeToSet:event:token:]
+ -[CCSetChangeXPCNotifier _now]
+ -[CCSetChangeXPCNotifier _processForReply:]
+ -[CCSetChangeXPCNotifier _readableSetIdentifiersForReply:token:set:]
+ -[CCSetChangeXPCNotifier _resolveFilterForToken:readableSetIdentifiers:]
+ -[CCSetDerivationConfiguration .cxx_destruct]
+ -[CCSetDerivationConfiguration copyWithZone:]
+ -[CCSetDerivationConfiguration description]
+ -[CCSetDerivationConfiguration hash]
+ -[CCSetDerivationConfiguration initWithMode:sources:]
+ -[CCSetDerivationConfiguration isEqual:]
+ -[CCSetDerivationConfiguration mode]
+ -[CCSetDerivationConfiguration sources]
+ -[CCSetDerivationDependent .cxx_destruct]
+ -[CCSetDerivationDependent copyWithZone:]
+ -[CCSetDerivationDependent description]
+ -[CCSetDerivationDependent descriptors]
+ -[CCSetDerivationDependent hash]
+ -[CCSetDerivationDependent initWithSetIdentifier:descriptors:mode:]
+ -[CCSetDerivationDependent isEqual:]
+ -[CCSetDerivationDependent mode]
+ -[CCSetDerivationDependent setIdentifier]
+ -[CCSetDerivationSource .cxx_destruct]
+ -[CCSetDerivationSource copyWithZone:]
+ -[CCSetDerivationSource description]
+ -[CCSetDerivationSource descriptors]
+ -[CCSetDerivationSource hash]
+ -[CCSetDerivationSource initWithSetIdentifier:descriptors:]
+ -[CCSetDerivationSource isEqual:]
+ -[CCSetDerivationSource setIdentifier]
+ -[CCSetDonation _designateAsFullSetForItemsMatchingPredicate:error:]
+ -[CCSetDonation initWithName:itemType:descriptors:service:serviceOptions:errorCode:priors:flushThreshold:]
+ -[CCSetPartitionConfiguration derivationAttributionFrame]
+ -[CCSetPartitionConfiguration derivationConfiguration]
+ -[CCSetPartitionConfiguration derivationReferenceFieldType]
+ -[CCSetPartitionConfiguration derivedByPartitions]
+ -[CCSetPartitionConfiguration initWithConfiguredDescriptors:syncPolicy:indexedFields:dataProtectionClass:releaseToken:customTombstoneTTL:compressionType:derivationConfiguration:derivedByPartitions:derivationAttributionFrame:]
+ -[CCSetStoreAdminXPCClient initWithClientId:useCase:shouldDeferBlock:]
+ GCC_except_table27
+ GCC_except_table44
+ GCC_except_table46
+ GCC_except_table48
+ GCC_except_table53
+ GCC_except_table55
+ GCC_except_table70
+ GCC_except_table79
+ _BMUseCaseCascadeDerivation
+ _CCCompactionRunCriterion
+ _CCCompactionRunParameters
+ _CCSetStoreAdminServiceRegisterDerivationClasses
+ _OBJC_CLASS_$_CCDerivationPropagationSummary
+ _OBJC_CLASS_$_CCDerivationReconciliationSummary
+ _OBJC_CLASS_$_CCProvenanceScanSummary
+ _OBJC_CLASS_$_CCSetChangeTokenState
+ _OBJC_CLASS_$_CCSetDerivationConfiguration
+ _OBJC_CLASS_$_CCSetDerivationDependent
+ _OBJC_CLASS_$_CCSetDerivationSource
+ _OBJC_IVAR_$_CCDerivationPropagationSummary._failedPartitionCount
+ _OBJC_IVAR_$_CCDerivationPropagationSummary._refusedLivePrimaryCount
+ _OBJC_IVAR_$_CCDerivationPropagationSummary._skippedProtectionClassCount
+ _OBJC_IVAR_$_CCDerivationPropagationSummary._visitedPartitionCount
+ _OBJC_IVAR_$_CCDerivationReconciliationSummary._completedPartitionCount
+ _OBJC_IVAR_$_CCDerivationReconciliationSummary._deferred
+ _OBJC_IVAR_$_CCDerivationReconciliationSummary._failedPartitionCount
+ _OBJC_IVAR_$_CCDerivationReconciliationSummary._missingPrimaryCount
+ _OBJC_IVAR_$_CCDerivationReconciliationSummary._scannedItemCount
+ _OBJC_IVAR_$_CCItemFieldPredicate._subPredicates
+ _OBJC_IVAR_$_CCProvenanceScanSummary._duplicateSequenceCount
+ _OBJC_IVAR_$_CCProvenanceScanSummary._firstDuplicateSequence
+ _OBJC_IVAR_$_CCProvenanceScanSummary._highestSequenceNumber
+ _OBJC_IVAR_$_CCProvenanceScanSummary._scanComplete
+ _OBJC_IVAR_$_CCProvenanceScanSummary._scannedRowCount
+ _OBJC_IVAR_$_CCProvenanceStateSets._duplicateSequenceCount
+ _OBJC_IVAR_$_CCProvenanceStateSets._firstDuplicateSequence
+ _OBJC_IVAR_$_CCProvenanceStateSets._ineligibleRowCount
+ _OBJC_IVAR_$_CCProvenanceStateSets._scannedRowCount
+ _OBJC_IVAR_$_CCSetChangeTokenState._failedResolutionCount
+ _OBJC_IVAR_$_CCSetChangeTokenState._filterStatus
+ _OBJC_IVAR_$_CCSetChangeTokenState._setIdentifierAllowList
+ _OBJC_IVAR_$_CCSetChangeTokenState._unfilteredSince
+ _OBJC_IVAR_$_CCSetChangeXPCNotifier._resolutionQueue
+ _OBJC_IVAR_$_CCSetDerivationConfiguration._mode
+ _OBJC_IVAR_$_CCSetDerivationConfiguration._sources
+ _OBJC_IVAR_$_CCSetDerivationDependent._descriptors
+ _OBJC_IVAR_$_CCSetDerivationDependent._mode
+ _OBJC_IVAR_$_CCSetDerivationDependent._setIdentifier
+ _OBJC_IVAR_$_CCSetDerivationSource._descriptors
+ _OBJC_IVAR_$_CCSetDerivationSource._setIdentifier
+ _OBJC_IVAR_$_CCSetDonation._descriptors
+ _OBJC_IVAR_$_CCSetDonation._fullSetPredicate
+ _OBJC_IVAR_$_CCSetPartitionConfiguration._derivationAttributionFrame
+ _OBJC_IVAR_$_CCSetPartitionConfiguration._derivationConfiguration
+ _OBJC_IVAR_$_CCSetPartitionConfiguration._derivedByPartitions
+ _OBJC_METACLASS_$_CCDerivationPropagationSummary
+ _OBJC_METACLASS_$_CCDerivationReconciliationSummary
+ _OBJC_METACLASS_$_CCProvenanceScanSummary
+ _OBJC_METACLASS_$_CCSetChangeTokenState
+ _OBJC_METACLASS_$_CCSetDerivationConfiguration
+ _OBJC_METACLASS_$_CCSetDerivationDependent
+ _OBJC_METACLASS_$_CCSetDerivationSource
+ _OUTLINED_FUNCTION_42
+ _OUTLINED_FUNCTION_43
+ _OUTLINED_FUNCTION_44
+ __CLASS_METHODS_CCSetMetrics
+ __DATA_CCSetMetrics
+ __DATA__TtCC11CascadeSets10SetMetrics10Statements
+ __DATA__TtCCO11CascadeSets9SetChange18ItemInstanceReader17RemovalEnumerator
+ __INSTANCE_METHODS_CCSetMetrics
+ __IVARS__TtCC11CascadeSets10SetMetrics10Statements
+ __IVARS__TtCC11CascadeSets18ItemInstanceReader17RemovalEnumerator
+ __IVARS__TtCCO11CascadeSets9SetChange18ItemInstanceReader17RemovalEnumerator
+ __METACLASS_DATA_CCSetMetrics
+ __METACLASS_DATA__TtCC11CascadeSets10SetMetrics10Statements
+ __METACLASS_DATA__TtCCO11CascadeSets9SetChange18ItemInstanceReader17RemovalEnumerator
+ __OBJC_$_CLASS_METHODS_CCDerivationPropagationSummary
+ __OBJC_$_CLASS_METHODS_CCDerivationReconciliationSummary
+ __OBJC_$_CLASS_PROP_LIST_CCDerivationPropagationSummary
+ __OBJC_$_CLASS_PROP_LIST_CCDerivationReconciliationSummary
+ __OBJC_$_INSTANCE_METHODS_CCDerivationPropagationSummary
+ __OBJC_$_INSTANCE_METHODS_CCDerivationReconciliationSummary
+ __OBJC_$_INSTANCE_METHODS_CCProvenanceScanSummary
+ __OBJC_$_INSTANCE_METHODS_CCSetChangeTokenState
+ __OBJC_$_INSTANCE_METHODS_CCSetDerivationConfiguration
+ __OBJC_$_INSTANCE_METHODS_CCSetDerivationDependent
+ __OBJC_$_INSTANCE_METHODS_CCSetDerivationSource
+ __OBJC_$_INSTANCE_VARIABLES_CCDerivationPropagationSummary
+ __OBJC_$_INSTANCE_VARIABLES_CCDerivationReconciliationSummary
+ __OBJC_$_INSTANCE_VARIABLES_CCProvenanceScanSummary
+ __OBJC_$_INSTANCE_VARIABLES_CCSetChangeTokenState
+ __OBJC_$_INSTANCE_VARIABLES_CCSetDerivationConfiguration
+ __OBJC_$_INSTANCE_VARIABLES_CCSetDerivationDependent
+ __OBJC_$_INSTANCE_VARIABLES_CCSetDerivationSource
+ __OBJC_$_PROP_LIST_CCDerivationPropagationSummary
+ __OBJC_$_PROP_LIST_CCDerivationReconciliationSummary
+ __OBJC_$_PROP_LIST_CCProvenanceScanSummary
+ __OBJC_$_PROP_LIST_CCSetChangeTokenState
+ __OBJC_$_PROP_LIST_CCSetDerivationConfiguration
+ __OBJC_$_PROP_LIST_CCSetDerivationDependent
+ __OBJC_$_PROP_LIST_CCSetDerivationSource
+ __OBJC_CLASS_PROTOCOLS_$_CCDerivationPropagationSummary
+ __OBJC_CLASS_PROTOCOLS_$_CCDerivationReconciliationSummary
+ __OBJC_CLASS_PROTOCOLS_$_CCSetDerivationConfiguration
+ __OBJC_CLASS_PROTOCOLS_$_CCSetDerivationDependent
+ __OBJC_CLASS_PROTOCOLS_$_CCSetDerivationSource
+ __OBJC_CLASS_RO_$_CCDerivationPropagationSummary
+ __OBJC_CLASS_RO_$_CCDerivationReconciliationSummary
+ __OBJC_CLASS_RO_$_CCProvenanceScanSummary
+ __OBJC_CLASS_RO_$_CCSetChangeTokenState
+ __OBJC_CLASS_RO_$_CCSetDerivationConfiguration
+ __OBJC_CLASS_RO_$_CCSetDerivationDependent
+ __OBJC_CLASS_RO_$_CCSetDerivationSource
+ __OBJC_METACLASS_RO_$_CCDerivationPropagationSummary
+ __OBJC_METACLASS_RO_$_CCDerivationReconciliationSummary
+ __OBJC_METACLASS_RO_$_CCProvenanceScanSummary
+ __OBJC_METACLASS_RO_$_CCSetChangeTokenState
+ __OBJC_METACLASS_RO_$_CCSetDerivationConfiguration
+ __OBJC_METACLASS_RO_$_CCSetDerivationDependent
+ __OBJC_METACLASS_RO_$_CCSetDerivationSource
+ ___122-[CCDatabaseItemRetriever _enumerateSourceItemIdHashesMatchingIndexedFieldPredicate:writtenBeforeMicros:error:usingBlock:]_block_invoke
+ ___130-[CCDatabaseItemRetriever _enumerateSourceItemIdHashesWithItemIdentifier:itemIdentifierType:writtenBeforeMicros:error:usingBlock:]_block_invoke
+ ___136-[CCDatabaseItemRetriever _enumerateSourceItemIdHashesWrittenBeforeMicros:resumeFromWrittenDate:outMaxWrittenDateSeen:error:usingBlock:]_block_invoke
+ ___136-[CCDatabaseWriter(Compaction) _compactContiguousTombstonesForDeviceRowId:vectorType:minimumTombstoneAge:shouldDefer:scanSummary:error:]_block_invoke
+ ___44-[CCSetChangeXPCNotifier notifyChangeToSet:]_block_invoke_2
+ ___53-[CCDatabaseWriter validateItemFieldPredicate:error:]_block_invoke
+ ___68-[CCSetChangeXPCNotifier _notifyAndResolveFilterForToken:set:event:]_block_invoke
+ ___68-[CCSetChangeXPCNotifier _notifyAndResolveFilterForToken:set:event:]_block_invoke_2
+ ___82+[CCSetStoreAdminXPCClient propagateDerivationFromSet:clientId:attribution:error:]_block_invoke
+ ___82+[CCSetStoreAdminXPCClient propagateDerivationFromSet:clientId:attribution:error:]_block_invoke_2
+ ___86-[CCDonationXPCClient endSetDonationWithOptions:fullSetPredicate:revisionToken:reply:]_block_invoke
+ ___89+[CCDatabaseItemFieldIndexer indexerFromConfiguration:forBlobTable:descriptors:itemType:]_block_invoke
+ ___89+[CCSetStoreAdminXPCClient reconcileDerivationOnAllSets:clientId:shouldDeferBlock:error:]_block_invoke
+ ___89+[CCSetStoreAdminXPCClient reconcileDerivationOnAllSets:clientId:shouldDeferBlock:error:]_block_invoke_2
+ ___95-[CCDatabaseWriter(Compaction) _firstRowIdForDeviceRowId:vectorType:sequenceRange:rowId:error:]_block_invoke
+ ___block_descriptor_137_e8_32s40s48s56s64s72bs80r88r96r104r112r120r_e46_B32?0"NSObject<CCDatabaseValueRow>"8^16^B24ls32l8s40l8r80l8s72l8r88l8r96l8s48l8r104l8r112l8s56l8s64l8r120l8
+ ___block_descriptor_32_e22_v24?0"NSNumber"8^B16l
+ ___block_descriptor_48_e8_32r40r_e52_v24?0"CCDerivationPropagationSummary"8"NSError"16lr32l8r40l8
+ ___block_descriptor_48_e8_32r40r_e55_v24?0"CCDerivationReconciliationSummary"8"NSError"16lr32l8r40l8
+ ___block_descriptor_56_e8_32s40s48w_e33_v16?0"NSObject<OS_xpc_object>"8lw48l8s32l8s40l8
+ ___block_descriptor_64_e8_32s40s48bs56r_e46_B32?0"NSObject<CCDatabaseValueRow>"8^16^B24lr56l8s48l8s32l8s40l8
+ ___block_descriptor_72_e8_32s40s48r56r64r_e21_v16?0"CCItemField"8ls32l8s40l8r48l8r56l8r64l8
+ ___block_descriptor_76_e8_32s40s48s56r64r_e48_v28?0C8"NSError"12"CCDonationServicePriors"20ls32l8r56l8r64l8s40l8s48l8
+ ___block_descriptor_81_e8_32s40s48s56bs64r72r_e24_v32?0{_NSRange=QQ}8^B24ls56l8s32l8s40l8s48l8r64l8r72l8
+ ___block_descriptor_88_e8_32s40s48s56r64r72r80r_e48_v32?0"NSNumber"8"CCSetChangeTokenState"16^B24ls32l8s40l8s48l8r56l8r64l8r72l8r80l8
+ ___swift_exist.box.addr_destructor.124Tm
+ ___swift_exist.box.addr_destructor.133Tm
+ ___unnamed_10
+ ___unnamed_24
+ ___unnamed_26
+ ___unnamed_27
+ ___unnamed_9
+ __swiftEmptySetSingleton
+ __swift_stdlib_bridgeErrorToNSError
+ __xpc_type_dictionary
+ _associated conformance 11CascadeSets10SetMetricsC14DeviceIdentityVSHAASQ
+ _associated conformance 11CascadeSets9SetChangeO25ProvenanceCorruptionErrorV10Foundation09LocalizedG0AAs0G0
+ _clock_gettime_nsec_np
+ _dispatch_assert_queue_not$V2
+ _get_enum_tag_for_layout_string 11CascadeSets15SetMetricsErrorO
+ _get_enum_tag_for_layout_string 11CascadeSets9SetChangeO25ProvenanceCorruptionErrorV9ViolationO
+ _symbolic $s11CascadeSets16MetricsReportingP
+ _symbolic $s11CascadeSets21ItemInstanceRowSourceP
+ _symbolic SDySSSo8NSObjectCG
+ _symbolic SS3sql_t
+ _symbolic SS4scan_t
+ _symbolic Si10clockLimit_Si11bucketCountt
+ _symbolic SiSg16persistedCounter_Si9highWatert
+ _symbolic SiSgSg
+ _symbolic So5CCSetC
+ _symbolic _____ 11CascadeSets10SetMetricsC
+ _symbolic _____ 11CascadeSets10SetMetricsC10StatementsC
+ _symbolic _____ 11CascadeSets10SetMetricsC10StatementsC17ContentBlobCursorV
+ _symbolic _____ 11CascadeSets10SetMetricsC10StatementsC22RemoteProvenanceCursorV
+ _symbolic _____ 11CascadeSets10SetMetricsC10StatementsC25LocalContentBlobStatementV
+ _symbolic _____ 11CascadeSets10SetMetricsC10StatementsC25RemoteProvenanceStatementV
+ _symbolic _____ 11CascadeSets10SetMetricsC10StatementsC26MetaContentLengthStatementV
+ _symbolic _____ 11CascadeSets10SetMetricsC10StatementsC30RemoteOnlyContentBlobStatementV
+ _symbolic _____ 11CascadeSets10SetMetricsC14DeviceIdentityV
+ _symbolic _____ 11CascadeSets15SetMetricsErrorO
+ _symbolic _____ 11CascadeSets18ItemInstanceReaderC17RemovalEnumeratorC
+ _symbolic _____ 11CascadeSets21CoreAnalyticsReporterV
+ _symbolic _____ 11CascadeSets9SetChangeO010SharedItemD8ProviderC10StatementsC30MetaContentClockLimitStatementV
+ _symbolic _____ 11CascadeSets9SetChangeO18ItemInstanceReaderC17RemovalEnumeratorC
+ _symbolic _____ 11CascadeSets9SetChangeO25ProvenanceCorruptionErrorV
+ _symbolic _____ 11CascadeSets9SetChangeO25ProvenanceCorruptionErrorV11BucketStateV
+ _symbolic _____ 11CascadeSets9SetChangeO25ProvenanceCorruptionErrorV9ViolationO
+ _symbolic _____Iegd_ s6UInt64V
+ _symbolic _____Iegr_ s6UInt64V
+ _symbolic _____IeyBd_ 10ObjectiveC8ObjCBoolV
+ _symbolic _____Sg 11CascadeSets10SetMetricsC10StatementsC25LocalContentBlobStatementV
+ _symbolic _____Sg 11CascadeSets10SetMetricsC10StatementsC25RemoteProvenanceStatementV
+ _symbolic _____Sg 11CascadeSets10SetMetricsC10StatementsC26MetaContentLengthStatementV
+ _symbolic _____Sg 11CascadeSets10SetMetricsC10StatementsC30RemoteOnlyContentBlobStatementV
+ _symbolic _____Sg 11CascadeSets9SetChangeO010SharedItemD8ProviderC10StatementsC30MetaContentClockLimitStatementV
+ _symbolic _____Sg 11CascadeSets9SetChangeO25ProvenanceCorruptionErrorV
+ _symbolic _____ySDySSSo8NSObjectCGG s23_ContiguousArrayStorageC
+ _symbolic _____ySS_So8NSObjectCtG s23_ContiguousArrayStorageC
+ _symbolic _____y_SSSgG So20CCDatabaseConnectionC11CascadeSetsE6ColumnV
+ _symbolic _____y_____G s10_NativeSetV 11CascadeSets0B7MetricsC14DeviceIdentityV
+ _symbolic _____y_____G s11_SetStorageC 11CascadeSets0A7MetricsC14DeviceIdentityV
+ _type_layout_string 11CascadeSets10SetMetricsC10StatementsC17ContentBlobCursorV
+ _type_layout_string 11CascadeSets10SetMetricsC10StatementsC22RemoteProvenanceCursorV
+ _type_layout_string 11CascadeSets10SetMetricsC10StatementsC25RemoteProvenanceStatementV
+ _type_layout_string 11CascadeSets10SetMetricsC10StatementsC30RemoteOnlyContentBlobStatementV
+ _type_layout_string 11CascadeSets10SetMetricsC14DeviceIdentityV
+ _type_layout_string 11CascadeSets15SetMetricsErrorO
+ _type_layout_string 11CascadeSets9SetChangeO25ProvenanceCorruptionErrorV
+ _type_layout_string 11CascadeSets9SetChangeO25ProvenanceCorruptionErrorV11BucketStateV
+ _type_layout_string 11CascadeSets9SetChangeO25ProvenanceCorruptionErrorV9ViolationO
+ _xpc_dictionary_create_reply
+ _xpc_dictionary_expects_reply
+ _xpc_dictionary_get_audit_token
+ _xpc_dictionary_send_reply
+ _xpc_event_publisher_fire_with_reply
+ _xpc_get_type
- +[CCDatabaseItemFieldIndexer descriptorAllowList:allowsSet:]
- +[CCSetDonation donationWithName:itemType:service:serviceOptions:errorCode:priors:]
- +[CCSetMetrics _computeMetricsForSet:shouldDefer:error:]
- +[CCSetMetrics _populationStandardDeviation:mean:]
- +[CCSetMetrics computeAndReportMetricsForAllSets:shouldDefer:]
- +[CCSetMetrics reportAnalyticsEvent:withName:]
- +[CCSetMetrics shouldReportAnalyticsEventWithName:]
- -[CCDatabaseItemRetriever _enumerateSourceItemIdHashesMatchingIndexedFieldPredicate:error:usingBlock:]
- -[CCDatabaseItemRetriever _enumerateSourceItemIdHashesMatchingPredicate:error:usingBlock:]
- -[CCDatabaseItemRetriever _enumerateSourceItemIdHashesWithItemIdentifier:itemIdentifierType:error:usingBlock:]
- -[CCDatabaseItemRetriever _enumerateSourceItemIdHashesWithSourceItemIdentifier:error:usingBlock:]
- -[CCDatabaseItemRetriever _selectForEnumeratingSourceItemIdHashesMatchingPredicate:error:]
- -[CCDatabaseWriter enumerateUnwrittenLocalInstancesWithError:usingBlock:]
- -[CCDatabaseWriter(Compaction) _compactContiguousTombstonesForDeviceRowId:vectorType:minimumTombstoneAge:shouldDefer:highestSequenceNumber:scanComplete:hasDuplicateSequenceNumbers:error:]
- -[CCDatabaseWriter(Compaction) _deleteRecordsWithRowIds:vectorType:error:]
- -[CCDatabaseWriter(Compaction) _processRange:deviceRowId:vectorType:stateSets:error:shouldDefer:]
- -[CCDatabaseWriter(Compaction) _sortedRecordsForDeviceRowId:vectorType:sequenceRange:error:]
- -[CCDatabaseWriter(Compaction) _updateTombstoneRowsForDeviceRowId:vectorType:recordsToCompact:sequenceRange:stateSets:skippedEmptyRun:error:]
- -[CCDatabaseWriter(CorruptionRecovery) _checkLocalSequenceCounterRegressionForKey:derivedHighWater:outCorruptionDetected:error:]
- -[CCDonationXPCClient endSetDonationWithOptions:revisionToken:reply:]
- -[CCProvenanceCompactionRecord .cxx_destruct]
- -[CCProvenanceCompactionRecord initWithRowId:]
- -[CCProvenanceCompactionRecord rowId]
- -[CCProvenanceStateSets description]
- -[CCProvenanceStateSets hasDuplicateSequenceNumbers]
- -[CCProvenanceStateSets ineligibleSequences]
- -[CCProvenanceStateSets initWithIneligibleSequences:eligibleSequences:compactedSequences:highestSequenceNumber:scanComplete:hasDuplicateSequenceNumbers:]
- -[CCSetChangePublisher validateBookmark:]
- -[CCSetChangeXPCListener initWithIdentifier:batchHandlerBlock:queue:]
- -[CCSetChangeXPCListener initWithIdentifier:handlerBlock:queue:]
- -[CCSetDistribution .cxx_construct]
- -[CCSetDistribution .cxx_destruct]
- -[CCSetDistribution addSetChange:]
- -[CCSetDistribution compute]
- -[CCSetDistribution initWithSet:sizeInBytes:]
- -[CCSetDistribution init]
- -[CCSetDonation initWithName:itemType:service:serviceOptions:errorCode:priors:flushThreshold:]
- -[CCSetMetrics init]
- GCC_except_table35
- GCC_except_table43
- GCC_except_table47
- GCC_except_table54
- GCC_except_table58
- GCC_except_table71
- GCC_except_table77
- _CCAnalyticsEventNameSetDistribution
- _OBJC_CLASS_$_CCProvenanceCompactionRecord
- _OBJC_CLASS_$_CCSetDistribution
- _OBJC_IVAR_$_CCProvenanceCompactionRecord._rowId
- _OBJC_IVAR_$_CCProvenanceStateSets._hasDuplicateSequenceNumbers
- _OBJC_IVAR_$_CCProvenanceStateSets._ineligibleSequences
- _OBJC_IVAR_$_CCSetDistribution._contentLengths
- _OBJC_IVAR_$_CCSetDistribution._deviceContentCount
- _OBJC_IVAR_$_CCSetDistribution._devices
- _OBJC_IVAR_$_CCSetDistribution._localContentCount
- _OBJC_IVAR_$_CCSetDistribution._metaContentLengths
- _OBJC_IVAR_$_CCSetDistribution._set
- _OBJC_IVAR_$_CCSetDistribution._sizeInBytes
- _OBJC_IVAR_$_CCSetDistribution._sumContentLength
- _OBJC_IVAR_$_CCSetDistribution._sumMetaContentLength
- _OBJC_METACLASS_$_CCProvenanceCompactionRecord
- _OBJC_METACLASS_$_CCSetDistribution
- __OBJC_$_CLASS_METHODS_CCSetMetrics
- __OBJC_$_INSTANCE_METHODS_CCProvenanceCompactionRecord
- __OBJC_$_INSTANCE_METHODS_CCSetDistribution
- __OBJC_$_INSTANCE_METHODS_CCSetMetrics
- __OBJC_$_INSTANCE_VARIABLES_CCProvenanceCompactionRecord
- __OBJC_$_INSTANCE_VARIABLES_CCSetDistribution
- __OBJC_$_PROP_LIST_CCProvenanceCompactionRecord
- __OBJC_$_PROTOCOL_CLASS_METHODS_CCSetConfigurationProtocol
- __OBJC_CLASS_RO_$_CCProvenanceCompactionRecord
- __OBJC_CLASS_RO_$_CCSetDistribution
- __OBJC_CLASS_RO_$_CCSetMetrics
- __OBJC_METACLASS_RO_$_CCProvenanceCompactionRecord
- __OBJC_METACLASS_RO_$_CCSetDistribution
- __OBJC_METACLASS_RO_$_CCSetMetrics
- __ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info
- __ZNSt11logic_errorC2EPKc
- __ZNSt12length_errorC1B9fqe220106EPKc
- __ZNSt12length_errorD1Ev
- __ZNSt20bad_array_new_lengthC1Ev
- __ZNSt20bad_array_new_lengthD1Ev
- __ZNSt3__119__allocate_at_leastB9fqe220106INS_9allocatorIjEENS_16allocator_traitsIS2_EEEENS_19__allocation_resultINT0_7pointerENS6_9size_typeEEERT_m
- __ZNSt3__119__shared_weak_count14__release_weakEv
- __ZNSt3__119__shared_weak_count16__release_sharedB9fqe220106Ev
- __ZNSt3__119__shared_weak_countD2Ev
- __ZNSt3__120__shared_ptr_emplaceINS_6vectorIjNS_9allocatorIjEEEENS2_IS4_EEE16__on_zero_sharedEv
- __ZNSt3__120__shared_ptr_emplaceINS_6vectorIjNS_9allocatorIjEEEENS2_IS4_EEE21__on_zero_shared_weakEv
- __ZNSt3__120__shared_ptr_emplaceINS_6vectorIjNS_9allocatorIjEEEENS2_IS4_EEED0Ev
- __ZNSt3__120__shared_ptr_emplaceINS_6vectorIjNS_9allocatorIjEEEENS2_IS4_EEED1Ev
- __ZNSt3__120__throw_length_errorB9fqe220106EPKc
- __ZNSt3__16vectorIjNS_9allocatorIjEEE20__throw_length_errorB9fqe220106Ev
- __ZNSt3__16vectorIjNS_9allocatorIjEEE24__emplace_back_slow_pathIJRjEEEPjDpOT_
- __ZSt28__throw_bad_array_new_lengthB9fqe220106v
- __ZTINSt3__119__shared_weak_countE
- __ZTINSt3__120__shared_ptr_emplaceINS_6vectorIjNS_9allocatorIjEEEENS2_IS4_EEEE
- __ZTISt12length_error
- __ZTISt20bad_array_new_length
- __ZTSNSt3__120__shared_ptr_emplaceINS_6vectorIjNS_9allocatorIjEEEENS2_IS4_EEEE
- __ZTVN10__cxxabiv120__si_class_type_infoE
- __ZTVNSt3__120__shared_ptr_emplaceINS_6vectorIjNS_9allocatorIjEEEENS2_IS4_EEEE
- __ZTVSt12length_error
- __ZdlPv
- __ZdlPvSt19__type_descriptor_t
- __ZnwmSt19__type_descriptor_t
- ___102-[CCDatabaseItemRetriever _enumerateSourceItemIdHashesMatchingIndexedFieldPredicate:error:usingBlock:]_block_invoke
- ___110-[CCDatabaseItemRetriever _enumerateSourceItemIdHashesWithItemIdentifier:itemIdentifierType:error:usingBlock:]_block_invoke
- ___141-[CCDatabaseWriter(Compaction) _updateTombstoneRowsForDeviceRowId:vectorType:recordsToCompact:sequenceRange:stateSets:skippedEmptyRun:error:]_block_invoke
- ___187-[CCDatabaseWriter(Compaction) _compactContiguousTombstonesForDeviceRowId:vectorType:minimumTombstoneAge:shouldDefer:highestSequenceNumber:scanComplete:hasDuplicateSequenceNumbers:error:]_block_invoke
- ___56+[CCSetMetrics _computeMetricsForSet:shouldDefer:error:]_block_invoke
- ___56+[CCSetMetrics _computeMetricsForSet:shouldDefer:error:]_block_invoke_2
- ___69-[CCDonationXPCClient endSetDonationWithOptions:revisionToken:reply:]_block_invoke
- ___72+[CCDatabaseItemFieldIndexer indexerFromConfiguration:forBlobTable:set:]_block_invoke
- ___92-[CCDatabaseWriter(Compaction) _sortedRecordsForDeviceRowId:vectorType:sequenceRange:error:]_block_invoke
- ___block_descriptor_129_e8_32s40s48s56s64s72s80bs88r96r104r112r_e46_B32?0"NSObject<CCDatabaseValueRow>"8^16^B24ls32l8s40l8r88l8s80l8r96l8r104l8s48l8r112l8s56l8s64l8s72l8
- ___block_descriptor_32_e38_16?0"CCProvenanceCompactionRecord"8l
- ___block_descriptor_40_e8_32s_e46_B32?0"NSObject<CCDatabaseValueRow>"8^16^B24ls32l8
- ___block_descriptor_48_ea8_32r40r_e40_v24?0"BPSCompletion"8"<BMBookmark>"16lr32l8r40l8
- ___block_descriptor_56_e8_32s40s48r_e21_v16?0"CCItemField"8ls32l8s40l8r48l8
- ___block_descriptor_68_e8_32s40s48r56r_e48_v28?0C8"NSError"12"CCDonationServicePriors"20ls32l8r48l8r56l8s40l8
- ___block_descriptor_72_ea8_32s40bs48r56r64r_e21_B16?0"CCSetChange"8lr48l8s40l8s32l8r56l8r64l8
- ___block_descriptor_81_e8_32s40s48s56bs64r72r_e24_v32?0{_NSRange=QQ}8^B24lr64l8s32l8s40l8s48l8r72l8s56l8
- ___cxa_allocate_exception
- ___cxa_free_exception
- ___cxa_throw
- ___swift_exist.box.addr_destructor.113Tm
- ___swift_exist.box.addr_destructor.122Tm
- ___unnamed_23
- ___unnamed_25
- ___unnamed_8
- _os_variant_allows_internal_security_policies
CStrings:
+ " (absent)"
+ " (rdar://181541573)"
+ " are uncounted, enumerating from the table (rdar://181440946)"
+ " beyond clock limit "
+ " bookmarkWrittenSeqNum="
+ " currentDevice=none"
+ " currentDeviceRowId="
+ " hasBookmarkData="
+ " is behind the metacontent_provenance "
+ " localResourceGeneration="
+ "%@ (%lu listeners): set change notifications for set %@ sent to %d unknown, %d pending, %d unfiltered, %d filtered."
+ "%@ could not identify listener with token: %@ (%@)"
+ "%@ could not identify listener with token: %@ after %lu attempts, it will get every set change for %llu seconds"
+ "%@ firing xpc_event to %@ returned %d with error %s for set: %@"
+ "%@ xpc_event_publisher_fire_with_reply returned NULL or non-dictionary from token %@ for set: %@: %{public}@"
+ "%@: listener %@ replied with set list: %@"
+ "%@:%@ (operator: %u) subPredicates: %@"
+ ") in fully covered bucket "
+ ": localHighestMetaContent "
+ "; external build keeps the set"
+ "; external build skips the run"
+ "<%@: %@ default partition>"
+ "<%@: %@ descriptors:%@ mode:%ld>"
+ "<%@: %@ descriptors:%@>"
+ "<%@: %@ mode:%ld>"
+ "<%@: %@ whole set>"
+ "<%@: mode:%ld sources:%@>"
+ "<%@: partitions:%lu refused:%lu locked:%lu failed:%lu>"
+ "<%@: scanned:%lu missingPrimaries:%lu completed:%lu failed:%lu deferred:%d>"
+ "Aggregate produced no row: "
+ "BETWEEN predicate requires a value array of exactly two bounds: %@"
+ "CCDatabaseWriter+Compaction.m"
+ "CCItemFieldPredicate.m"
+ "Cascade provenance corruption in set %{public}s itemType=%{public}u protectionClass=%{public}d descriptors=%{public}ld during %{public}s: %{public}s"
+ "Cascade provenance corruption: %{public}s"
+ "Compaction: %@: _combineAndCompactRowsForDeviceRowId failed for device %@ %@ range %{public}@: %@"
+ "Compaction: %@: _deleteRecordsForDeviceRowId failed: %@"
+ "Compaction: %@: deferred before processing range %{public}@"
+ "Compaction: %@: deleting run %{public}@ from %@ failed - %@"
+ "Compaction: %@: no rows for claimed run %{public}@ (length %lu) in %{public}@ for device %{public}@ of set %{public}@ (%@)%{public}s. rdar://182604090."
+ "Compaction: %@: state sets for %{public}@: %lu eligible, %lu ineligible, highest sequence %lld"
+ "Compound"
+ "Compound predicate mixes fields indexed on different tables (%@ and %@), which is not supported: %@"
+ "Compound predicate requires at least one sub-predicate"
+ "Compound predicate requires at least one sub-predicate: %@"
+ "Compound predicates may only combine indexed-field predicates, not: %@"
+ "Deferred during "
+ "Deferred mid distribution calculation after %{public}llu %{public}s rows"
+ "Derivation descriptors failed to be sorted: %@"
+ "Detected %{public}@ regression for set %{public}@ (%@): persisted %lld%{public}s is %lld below derived high-water %lld across %lu scanned rows (%lu duplicate sequence numbers)%{public}s. rdar://182750141."
+ "Donation %@ called -designateAsFullSetForItemsMatchingPredicate:error: more than once. A donation may designate at most one predicate; combine the scopes or use a separate donation."
+ "Found %lu duplicate content sequence number(s) for set %{public}@ (%@) (first %lld) among %lu scanned rows, derived high-water %lld%{public}s. rdar://182750141."
+ "Found %lu duplicate metacontent sequence number(s) for set %{public}@ (%@) (first %lld) among %lu scanned rows, derived high-water %lld%{public}s. rdar://181440946."
+ "Indexed field %hu nests more than %lu repeated levels, which cannot be addressed; its values are appended rather than aligned"
+ "NOT compound predicate requires exactly one sub-predicate: %@"
+ "Preparing to compute metrics for %{public}ld set(s)"
+ "Removal enumeration for %@ skipped a compacted tombstone at seqNum=%ld, written after the bookmark, because its items are unknown"
+ "Reporting metrics for %{public}ld set(s)"
+ "SELECT\n    COALESCE(length(mc.metacontent), 0)\nFROM\n    (SELECT DISTINCT\n        instance_hash\n     FROM\n        metacontent_provenance\n     WHERE\n        (deleted_run_length != 0) = 0\n        AND instance_hash IS NOT NULL) d\nLEFT JOIN\n    metacontent mc ON mc.instance_hash = d.instance_hash"
+ "SELECT\n    c.content\nFROM\n    (SELECT DISTINCT\n        content_hash\n     FROM\n        metacontent_provenance\n     WHERE\n        (deleted_run_length != 0) = 0\n        AND content_hash IS NOT NULL) h\nLEFT JOIN\n    content c ON c.content_hash = h.content_hash"
+ "SELECT\n    c.content\nFROM\n    (SELECT DISTINCT\n        cp.content_hash\n     FROM\n        content_provenance cp\n     WHERE\n        (cp.deleted_run_length != 0) = 0\n        AND cp.content_hash IS NOT NULL\n        AND cp.device_row_id NOT IN (\n            SELECT device_row_id FROM device WHERE (options & 1) != 0 -- CCDeviceRecordOptionsLocal\n        )\n        AND NOT EXISTS (\n            SELECT 1 FROM metacontent_provenance mp\n            WHERE mp.content_hash = cp.content_hash AND (mp.deleted_run_length != 0) = 0\n        )) h\nLEFT JOIN\n    content c ON c.content_hash = h.content_hash"
+ "SELECT\n    cp.content_hash,\n    d.device_uuid,\n    d.ids_device_id,\n    d.device_platform\nFROM\n    content_provenance cp\nJOIN\n    device d ON d.device_row_id = cp.device_row_id\nWHERE\n    (cp.deleted_run_length != 0) = 0\n    AND (d.options & 1) = 0 -- CCDeviceRecordOptionsLocal\nORDER BY\n    cp.content_hash"
+ "SELECT clock_end FROM (\n    SELECT * FROM (\n        SELECT sequence_number + MAX(1, deleted_run_length) AS clock_end\n        FROM metacontent_provenance\n        WHERE (deleted_run_length != 0) = 0\n        ORDER BY sequence_number DESC\n        LIMIT 1\n    )\n    UNION ALL\n    SELECT * FROM (\n        SELECT sequence_number + MAX(1, deleted_run_length) AS clock_end\n        FROM metacontent_provenance\n        WHERE (deleted_run_length != 0) = 1\n        ORDER BY sequence_number DESC\n        LIMIT 1\n    )\n)\nORDER BY clock_end DESC\nLIMIT 1"
+ "Skipping metrics computation as the event: %{public}s is not used."
+ "Unexpected compound operator for DocumentCache translation: %@"
+ "Unexpected compound predicate operator: %ld"
+ "bookmarkWrittenSeqNum="
+ "com.apple.cascade.setChange.xpc.notifier.resolution"
+ "completedPartitionCount"
+ "copyWithFieldType: is not supported on compound predicates"
+ "copyWithFieldType:value: is not supported on compound predicates"
+ "deferred"
+ "designateAsFullSetForItemsMatchingPredicate: %@"
+ "equalsAnyOfNumberValues requires at least one value"
+ "equalsAnyOfStringValues requires at least one value"
+ "failedPartitionCount"
+ "item instance enumeration"
+ "item instance enumerator creation"
+ "item instance removal enumeration"
+ "loadDbTombstoneCounts"
+ "localCounterCheck"
+ "localResourceGeneration="
+ "lowerNumberValue"
+ "markPresent"
+ "maxWrittenSeqNum="
+ "missingPrimaryCount"
+ "numberValues"
+ "numberValues element"
+ "refusedLivePrimaryCount"
+ "rowId != NULL"
+ "scannedItemCount"
+ "shared item enumeration"
+ "shared item enumerator creation"
+ "skippedProtectionClassCount"
+ "stringValues"
+ "stringValues element"
+ "subPredicate"
+ "subPredicates"
+ "subPredicates element"
+ "tombstone counts are ahead of the provenance high-water (rdar://181440946)"
+ "upperNumberValue"
+ "v24@?0@\"CCDerivationPropagationSummary\"8@\"NSError\"16"
+ "v24@?0@\"CCDerivationReconciliationSummary\"8@\"NSError\"16"
+ "v32@?0@\"NSNumber\"8@\"CCSetChangeTokenState\"16^B24"
+ "visitedPartitionCount"
- "%@ firing xpc_event for set: %@ to %lu listener(s)"
- "%@ firing xpc_event returned %d with error %s for set: %@"
- "<CCProvenanceStateSets p:%@ d:%@ c:%@>"
- "@16@?0@\"CCProvenanceCompactionRecord\"8"
- "Compaction: %@: _deleteRecordsWithRowIds for content failed: %@"
- "Compaction: %@: _processDeletionForDeviceRowId failed for %@ %@: %@"
- "Compaction: %@: deferred during _processRange"
- "Compaction: %@: deleting rows from %@ fails for rowIds: %@ - %@"
- "Compaction: %@: no rows for claimed run %@ in %@%{public}s. rdar://182604090."
- "Compaction: %@: state sets for %@: %@"
- "Deferred mid distribution calculation for set: %@ after enumerating %lu set changes"
- "Detected %{public}@ regression for set %{public}@: persisted %lld below derived high-water %lld. rdar://182750141."
- "Failed to get sizeOfSetInBytes for set: %@ error: %@"
- "Found duplicate content sequence number(s) for set %{public}@%{public}s. rdar://182750141."
- "Found duplicate metacontent sequence number(s) for set %{public}@%{public}s. rdar://181440946."
- "Preparing to enumerate and compute metrics for %@ set(s)"
- "Reporting metrics for %@ set(s)"
- "Skipping metrics computation as the event: %@ is not used."
- "com.apple.Cascade"
- "contentCount"
- "sizeInBytes"
- "vector"
```
