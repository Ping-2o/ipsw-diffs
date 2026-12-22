## TrialServer

> `/System/Library/PrivateFrameworks/TrialServer.framework/TrialServer`

```diff

-511.0.0.0.0
-  __TEXT.__text: 0x1518d4
+511.2.4.0.0
+  __TEXT.__text: 0x1547a0
   __TEXT.__delay_stubs: 0x80
   __TEXT.__delay_helper: 0x794
   __TEXT.__lazy_helpers: 0xe8
-  __TEXT.__objc_methlist: 0xc7ac
-  __TEXT.__const: 0xeec
+  __TEXT.__objc_methlist: 0xc984
+  __TEXT.__const: 0xef8
   __TEXT.__dlopen_cstrs: 0x54
-  __TEXT.__cstring: 0x16925
+  __TEXT.__cstring: 0x16c0e
   __TEXT.__constg_swiftt: 0x38
   __TEXT.__swift5_typeref: 0x14
   __TEXT.__swift5_fieldmd: 0x10
   __TEXT.__swift5_types: 0x4
-  __TEXT.__oslogstring: 0x1def5
-  __TEXT.__gcc_except_tab: 0x7f28
-  __TEXT.__unwind_info: 0x43a8
+  __TEXT.__oslogstring: 0x1e43a
+  __TEXT.__gcc_except_tab: 0x7fdc
+  __TEXT.__unwind_info: 0x4438
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x6938
-  __DATA_CONST.__objc_classlist: 0x9c0
+  __DATA_CONST.__const: 0x6a08
+  __DATA_CONST.__objc_classlist: 0x9c8
   __DATA_CONST.__objc_catlist: 0x88
   __DATA_CONST.__objc_protolist: 0x270
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x6570
+  __DATA_CONST.__objc_selrefs: 0x6678
   __DATA_CONST.__objc_protorefs: 0x50
-  __DATA_CONST.__objc_superrefs: 0x630
-  __DATA_CONST.__objc_arraydata: 0x388
-  __DATA_CONST.__got: 0x1430
+  __DATA_CONST.__objc_superrefs: 0x638
+  __DATA_CONST.__objc_arraydata: 0x398
+  __DATA_CONST.__got: 0x1448
   __AUTH_CONST.__const: 0x1320
-  __AUTH_CONST.__cfstring: 0xee80
-  __AUTH_CONST.__objc_const: 0x182e0
+  __AUTH_CONST.__cfstring: 0xf0e0
+  __AUTH_CONST.__objc_const: 0x18458
   __AUTH_CONST.__lazy_load_got: 0x10
   __AUTH_CONST.__objc_intobj: 0xe40
   __AUTH_CONST.__objc_arrayobj: 0x378
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x1258
+  __AUTH.__objc_data: 0x12a8
   __AUTH.__data: 0x6e0
-  __DATA.__objc_ivar: 0x968
+  __DATA.__objc_ivar: 0x97c
   __DATA.__data: 0x2b40
   __DATA.__crash_info: 0x148
   __DATA.__bss: 0xb8

   - /usr/lib/swift/libswiftObjectiveC.dylib
   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
-  UUID: 2E431AC1-3221-33FF-AF6A-BFC6F60FCAAE
-  Functions: 4979
-  Symbols:   9387
-  CStrings:  4227
+  UUID: E52A31AA-ABA8-366E-AA22-70F74E399600
+  Functions: 5023
+  Symbols:   9466
+  CStrings:  4279
 
Symbols:
+ +[NSFileManager(TRIServer) _triTakeOwnershipOfItemAtPath:]
+ +[NSFileManager(TRIServer) _triTakeOwnershipOfTreeAtPath:]
+ +[NSFileManager(TRIServer) triCopyDirectoryWithoutFollowingLinksFromPath:toNewPath:]
+ +[TRIExternalConfigurationChangeProcessor processAdsMapsBucketIdChangeIfNecessaryForBucketId:withServerContext:withTaskQueue:]
+ +[TRIInternalAgentToSystemServiceRequestHandler _areValidFactorNames:]
+ +[TRIInternalAgentToSystemServiceRequestHandler _isValidGlobalFactorPackPath:treatmentsDir:]
+ +[TRISystemInfo _adsMapsBucketId:]
+ -[TRIDServer _handlePowerlogTaskingNotificationWithContext:]
+ -[TRIExperimentUpdateProcessor _rewriteActiveFactorProviders]
+ -[TRIExperimentUpdateProcessor initWithServerContext:]
+ -[TRIExperimentUpdateScheduler initWithServerContext:taskQueue:]
+ -[TRIExternalParameterManager _fetchSafariSearchEngine]
+ -[TRIExternalParameterManager _loadGuardedDataFromCachedDictionary:]
+ -[TRIExternalParameterManager _processSafariSearchEngineBiomeEvent:streamError:]
+ -[TRIExternalParameterManager _subscribeToSafariSearchEngineUpdate]
+ -[TRIExternalParameterManager safariSearchEngine]
+ -[TRIFBFactorPackStorage _removeUnreferencedFactorLevelsWithExternalReferenceStore:removedCount:]
+ -[TRIFBFactorPackStorage _removeUnreferencedFactorPackSetsWithNamespaceName:externalReferenceStore:removedCount:]
+ -[TRIFBFactorPackStorage _removeUnreferencedFactorPackSetsWithParentDir:externalReferenceStore:removedCount:]
+ -[TRIFBFactorPackStorage removeUnreferencedFactorLevelsWithServerContext:removedCount:]
+ -[TRIFactorPackStorage _removeUnreferencedFactorPackSetsWithNamespaceName:externalReferenceStore:removedCount:]
+ -[TRIFactorPackStorage _removeUnreferencedFactorPackSetsWithParentDir:externalReferenceStore:removedCount:]
+ -[TRIFactorPackStorage _removeUnreferencedFactorPacksWithExternalReferenceStore:removedCount:]
+ -[TRIFactorPackStorage removeUnreferencedFactorPacksWithServerContext:removedCount:]
+ -[TRIGlobalFactorPackExternalReferenceStore .cxx_destruct]
+ -[TRIGlobalFactorPackExternalReferenceStore hasReferenceToPath:]
+ -[TRIGlobalFactorPackExternalReferenceStore initWithServerContext:]
+ -[TRIInternalAgentToSystemServiceRequestHandler _ensureGlobalFactorPackIsOwnedByCurrentProcessAtPath:]
+ -[TRIInternalAgentToSystemServiceRequestHandler _replaceGlobalFactorPackAtPath:withCopyOfDirectory:]
+ -[TRINamespaceResolverStorage _overwriteActiveFactorProvidersUsingGlobalPath:withNamespaceMap:rolloutDeploymentMap:experimentDeploymentMap:stagedExperimentDeploymentMap:experimentTreatmentMap:treatmentFactorPackSetIdsMap:counterfactualTreatmentsMap:experimentEndDatesMap:factorPackMap:]
+ -[TRINamespaceResolverStorage _processExperimentRecord:isStaging:namespaceMap:fpNamespaceMap:experimentDeploymentMap:stagedExperimentDeploymentMap:experimentTreatmentMap:treatmentFactorPackSetIdsMap:counterfactualTreatmentsMap:experimentEndDatesMap:setStorage:]
+ -[TRIPersistentUserSettings persistActivePowerlogTaskRequestNames:]
+ -[TRIPersistentUserSettings persistAdsMapsBucketId:]
+ -[TRIPersistentUserSettings persistedActivePowerlogTaskRequestNames]
+ -[TRIPersistentUserSettings persistedAdsMapsBucketId]
+ -[TRISystemConfiguration adsMapsBucketId]
+ -[TRISystemConfiguration safariSearchEngine]
+ -[TRISystemConfiguration(Server) activePowerlogTaskRequestNames]
+ -[TRISystemConfiguration(Server) lastPowerlogUploadDate]
+ -[TRISystemInfo _getSafariSearchEngine]
+ -[TRISystemInfo adsMapsBucketId]
+ -[TRISystemInfo safariSearchEngine]
+ -[TRISystemInfo setAdsMapsBucketId:]
+ -[TRISystemInfo setSafariSearchEngine:]
+ _CFStringCreateWithCString
+ _NSFileGroupOwnerAccountID
+ _NSFileOwnerAccountID
+ _NSFilePosixPermissions
+ _OBJC_CLASS_$_TRIGlobalFactorPackExternalReferenceStore
+ _OBJC_IVAR_$_TRIExperimentUpdateProcessor._serverContext
+ _OBJC_IVAR_$_TRIExternalParameterGuardedData.guardedSafariSearchEngine
+ _OBJC_IVAR_$_TRIGlobalFactorPackExternalReferenceStore._activeFactorPackIds
+ _OBJC_IVAR_$_TRIGlobalFactorPackExternalReferenceStore._context
+ _OBJC_IVAR_$_TRISystemInfo._adsMapsBucketId
+ _OBJC_IVAR_$_TRISystemInfo._safariSearchEngine
+ _OBJC_METACLASS_$_TRIGlobalFactorPackExternalReferenceStore
+ _TRIAdsNamespaceAppStore
+ _TRIAdsNamespaceMaps
+ _TRIPersistentActivePowerlogTaskRequestNames
+ _TRIPersistentAdsMapsBucket
+ _TRISystemCovariate_ActivePowerlogTaskRequestNames
+ _TRISystemCovariate_AdsMapsBucketId
+ _TRISystemCovariate_DaysSinceLastPowerlogUpload
+ _TRISystemCovariate_SafariSearchEngine
+ __CFPreferencesAppSynchronizeWithContainer
+ __CFPreferencesCopyAppValueWithContainer
+ __OBJC_$_CLASS_METHODS_TRIInternalAgentToSystemServiceRequestHandler
+ __OBJC_$_INSTANCE_METHODS_TRIGlobalFactorPackExternalReferenceStore
+ __OBJC_$_INSTANCE_VARIABLES_TRIGlobalFactorPackExternalReferenceStore
+ __OBJC_CLASS_PROTOCOLS_$_TRIGlobalFactorPackExternalReferenceStore
+ __OBJC_CLASS_RO_$_TRIGlobalFactorPackExternalReferenceStore
+ __OBJC_METACLASS_RO_$_TRIGlobalFactorPackExternalReferenceStore
+ ___107-[TRIFactorPackStorage _removeUnreferencedFactorPackSetsWithParentDir:externalReferenceStore:removedCount:]_block_invoke
+ ___109-[TRIFBFactorPackStorage _removeUnreferencedFactorPackSetsWithParentDir:externalReferenceStore:removedCount:]_block_invoke
+ ___261-[TRINamespaceResolverStorage _processExperimentRecord:isStaging:namespaceMap:fpNamespaceMap:experimentDeploymentMap:stagedExperimentDeploymentMap:experimentTreatmentMap:treatmentFactorPackSetIdsMap:counterfactualTreatmentsMap:experimentEndDatesMap:setStorage:]_block_invoke
+ ___286-[TRINamespaceResolverStorage _overwriteActiveFactorProvidersUsingGlobalPath:withNamespaceMap:rolloutDeploymentMap:experimentDeploymentMap:stagedExperimentDeploymentMap:experimentTreatmentMap:treatmentFactorPackSetIdsMap:counterfactualTreatmentsMap:experimentEndDatesMap:factorPackMap:]_block_invoke
+ ___286-[TRINamespaceResolverStorage _overwriteActiveFactorProvidersUsingGlobalPath:withNamespaceMap:rolloutDeploymentMap:experimentDeploymentMap:stagedExperimentDeploymentMap:experimentTreatmentMap:treatmentFactorPackSetIdsMap:counterfactualTreatmentsMap:experimentEndDatesMap:factorPackMap:]_block_invoke_2
+ ___49-[TRIExternalParameterManager safariSearchEngine]_block_invoke
+ ___55-[TRIExternalParameterManager _fetchSafariSearchEngine]_block_invoke
+ ___58+[NSFileManager(TRIServer) _triTakeOwnershipOfTreeAtPath:]_block_invoke
+ ___61-[TRIExperimentUpdateProcessor _rewriteActiveFactorProviders]_block_invoke
+ ___67-[TRIExternalParameterManager _subscribeToSafariSearchEngineUpdate]_block_invoke
+ ___68-[TRIExternalParameterManager _loadGuardedDataFromCachedDictionary:]_block_invoke
+ ___80-[TRIExternalParameterManager _processSafariSearchEngineBiomeEvent:streamError:]_block_invoke
+ ___block_descriptor_112_e8_32s40s48s56s64s72s80s88s96s104s_e33_v24?0"TRIExperimentRecord"8^B16ls32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8
+ ___block_descriptor_40_e8_32w_e34_v24?0"NSDictionary"8"NSError"16lw32l8
+ ___block_descriptor_48_e8_32s40r_e41_v16?0"TRIExternalParameterGuardedData"8ls32l8r40l8
+ ___block_descriptor_48_e8_32s40s_e15_"NSString"8?0ls32l8s40l8
+ ___block_descriptor_56_e8_32s40s48s_e33_v24?0"TRIExperimentRecord"8^B16ls32l8s40l8s48l8
+ __powerlogSetting
+ _container_system_group_path_for_identifier
+ _copyfile
+ _getegid
+ _geteuid
+ _kPowerlogLastUploadDateKey
+ _kPowerlogPreferenceDomain
+ _kPowerlogTaskingRequestsKey
- -[TRIExperimentUpdateProcessor initWithExperimentDatabase:]
- -[TRIExperimentUpdateScheduler experimentDatabase]
- -[TRIExperimentUpdateScheduler initWithExperimentDatabase:taskQueue:]
- -[TRIFBFactorPackStorage _removeUnreferencedFactorPackSetsWithParentDir:removedCount:]
- -[TRIFBFactorPackStorage removeUnreferencedFactorLevelsWithRemovedCount:]
- -[TRIFactorPackStorage _removeUnreferencedFactorPackSetsWithParentDir:removedCount:]
- -[TRINamespaceResolverStorage _overwriteActiveFactorProvidersUsingGlobalPath:withNamespaceMap:rolloutDeploymentMap:experimentDeploymentMap:stagedExperimentDeploymentMap:experimentTreatmentMap:treatmentFactorPackSetIdsMap:counterfactualTreatmentsMap:factorPackMap:]
- -[TRINamespaceResolverStorage _processExperimentRecord:isStaging:namespaceMap:fpNamespaceMap:experimentDeploymentMap:stagedExperimentDeploymentMap:experimentTreatmentMap:treatmentFactorPackSetIdsMap:counterfactualTreatmentsMap:setStorage:]
- GCC_except_table50
- _OBJC_IVAR_$_TRIExperimentUpdateScheduler._experimentDatabase
- ___239-[TRINamespaceResolverStorage _processExperimentRecord:isStaging:namespaceMap:fpNamespaceMap:experimentDeploymentMap:stagedExperimentDeploymentMap:experimentTreatmentMap:treatmentFactorPackSetIdsMap:counterfactualTreatmentsMap:setStorage:]_block_invoke
- ___264-[TRINamespaceResolverStorage _overwriteActiveFactorProvidersUsingGlobalPath:withNamespaceMap:rolloutDeploymentMap:experimentDeploymentMap:stagedExperimentDeploymentMap:experimentTreatmentMap:treatmentFactorPackSetIdsMap:counterfactualTreatmentsMap:factorPackMap:]_block_invoke
- ___264-[TRINamespaceResolverStorage _overwriteActiveFactorProvidersUsingGlobalPath:withNamespaceMap:rolloutDeploymentMap:experimentDeploymentMap:stagedExperimentDeploymentMap:experimentTreatmentMap:treatmentFactorPackSetIdsMap:counterfactualTreatmentsMap:factorPackMap:]_block_invoke_2
- ___54-[TRIExternalParameterManager initWithProvider:paths:]_block_invoke
- ___84-[TRIFactorPackStorage _removeUnreferencedFactorPackSetsWithParentDir:removedCount:]_block_invoke
- ___86-[TRIFBFactorPackStorage _removeUnreferencedFactorPackSetsWithParentDir:removedCount:]_block_invoke
- ___block_descriptor_104_e8_32s40s48s56s64s72s80s88s96s_e33_v24?0"TRIExperimentRecord"8^B16ls32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8
- ___block_descriptor_56_e8_32s40r_e22_v24?0"NSString"8^B16lr40l8s32l8
CStrings:
+ "+[TRIExternalConfigurationChangeProcessor processAdsMapsBucketIdChangeIfNecessaryForBucketId:withServerContext:withTaskQueue:]"
+ "-[TRIDServer _handlePowerlogTaskingNotificationWithContext:]"
+ "-[TRIFBFactorPackStorage _removeUnreferencedFactorPackSetsWithNamespaceName:externalReferenceStore:removedCount:]"
+ "-[TRIFactorPackStorage _removeUnreferencedFactorPackSetsWithNamespaceName:externalReferenceStore:removedCount:]"
+ "@\"NSString\"8@?0"
+ "ActivePowerlogTaskRequestNames"
+ "Ads: maps bucket id: %@"
+ "AdsMapsBucketId"
+ "Cannot copy %{public}@, not a directory"
+ "Cannot copy to %{public}@, already exists"
+ "Could not update ownership of factor pack: %@"
+ "DaysSinceLastPowerlogUpload"
+ "Dec  2 2026"
+ "Empty event for %@"
+ "Error reading %@ data stream: %{public}@"
+ "Experiment %{public}@ has already expired (end date: %{public}@), rejecting end date extension"
+ "External parameter changed, sending SystemInfo update notification."
+ "Failed to copy %{public}@ to %{public}@: %s (%d)"
+ "Failed to look up %{public}s container, error %llu"
+ "Failed to read %{public}@: %{public}@"
+ "Failed to read attributes of %{public}@: %{public}@"
+ "Failed to take ownership of %{public}@: %{public}@"
+ "Failed to write users per factor file with error: %{public}@"
+ "Global factor pack at %@ is not a directory"
+ "Invalid factor names: %@"
+ "Invalid type for %@ event: %{public}@"
+ "MAPS"
+ "PLLastUploadDate"
+ "PLTaskingRequests"
+ "Persisted Ads Maps Bucket Id: %@"
+ "Powerlog tasking notification relevancy: %d"
+ "Reading SafariSearchEngine from Biome."
+ "Rejecting invalid factor name: %@"
+ "Rejecting invalid global factor pack path: %@"
+ "Replacing global factor pack at %@ owned by uid %u with a copy"
+ "Safari.SearchEngine"
+ "SafariSearchEngine"
+ "Skipping expired experiment %@ from activeEnvVarNamespaces"
+ "Skipping expired experiment %@ from activeSysctlNamespaces"
+ "Skipping expired experiment from experimentIdsWithEnrollmentAndPostEnrollmentStateAndNamespaceName %{public}@"
+ "Subscribing to SafariSearchEngine changes from Biome."
+ "TaskedOTA"
+ "TrialXP-511.2.4"
+ "Unable to fetch Ads Maps Bucket Id."
+ "Unable to update the factor providers after experiment end date update."
+ "Updaing Safari.SearchEngine to %{public}@"
+ "Update event received for %@."
+ "adsMapsBucketId"
+ "adsMapsBucketId != nil"
+ "com.apple.powerlog.tasking_completed"
+ "com.apple.powerlog.tasking_received"
+ "com.apple.powerlogd"
+ "com.apple.triald.persisted.Ads.Maps.BucketId"
+ "com.apple.triald.persisted.activePowerlogTaskRequestNames"
+ "experimentEndDates"
+ "safariSearchEngine"
+ "searchEngineIdentifier"
+ "systemgroup.com.apple.powerlog"
- "-[TRIFBFactorPackStorage _removeUnreferencedFactorPackSetsWithNamespaceName:removedCount:]"
- "-[TRIFactorPackStorage _removeUnreferencedFactorPackSetsWithNamespaceName:removedCount:]"
- "Asked to delete factor pack at non-global or non-treatment directory location: %@"
- "Aug  8 2026"
- "Failed to write users per factor file to temp path with error: %{public}@"
- "TrialXP-511"
```
