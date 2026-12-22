## AppPredictionClient

> `/System/Library/PrivateFrameworks/AppPredictionClient.framework/AppPredictionClient`

```diff

-671.0.2.0.1
-  __TEXT.__text: 0x18c558
-  __TEXT.__objc_methlist: 0x18f44
-  __TEXT.__const: 0x708
-  __TEXT.__cstring: 0x1c3ab
-  __TEXT.__oslogstring: 0x179bc
-  __TEXT.__gcc_except_tab: 0x2038
+678.2.6.0.2
+  __TEXT.__text: 0x195928
+  __TEXT.__objc_methlist: 0x19384
+  __TEXT.__const: 0x720
+  __TEXT.__cstring: 0x1d321
+  __TEXT.__oslogstring: 0x18719
+  __TEXT.__gcc_except_tab: 0x2114
   __TEXT.__dlopen_cstrs: 0x491
   __TEXT.__ustring: 0x18a
-  __TEXT.__unwind_info: 0x6910
+  __TEXT.__unwind_info: 0x6a70
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x63f0
-  __DATA_CONST.__objc_classlist: 0xe40
+  __DATA_CONST.__const: 0x6640
+  __DATA_CONST.__objc_classlist: 0xe48
   __DATA_CONST.__objc_catlist: 0x90
-  __DATA_CONST.__objc_protolist: 0x268
+  __DATA_CONST.__objc_protolist: 0x270
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xa0f8
+  __DATA_CONST.__objc_selrefs: 0xa370
   __DATA_CONST.__objc_protorefs: 0xb0
-  __DATA_CONST.__objc_superrefs: 0xc48
-  __DATA_CONST.__objc_arraydata: 0xb28
-  __DATA_CONST.__got: 0x1718
-  __AUTH_CONST.__const: 0x2b00
-  __AUTH_CONST.__cfstring: 0x155a0
-  __AUTH_CONST.__objc_const: 0x46178
-  __AUTH_CONST.__objc_intobj: 0xa68
-  __AUTH_CONST.__objc_arrayobj: 0x708
+  __DATA_CONST.__objc_superrefs: 0xc50
+  __DATA_CONST.__objc_arraydata: 0xb58
+  __DATA_CONST.__got: 0x1740
+  __AUTH_CONST.__const: 0x2be0
+  __AUTH_CONST.__cfstring: 0x15a40
+  __AUTH_CONST.__objc_const: 0x46bf0
+  __AUTH_CONST.__objc_intobj: 0xa80
+  __AUTH_CONST.__objc_arrayobj: 0x720
   __AUTH_CONST.__objc_doubleobj: 0x10
-  __AUTH_CONST.__objc_dictobj: 0x168
-  __AUTH_CONST.__auth_got: 0x790
-  __AUTH.__objc_data: 0x4740
-  __DATA.__objc_ivar: 0x1c98
-  __DATA.__data: 0x1cf0
-  __DATA.__bss: 0x438
+  __AUTH_CONST.__objc_dictobj: 0x190
+  __AUTH_CONST.__auth_got: 0x798
+  __AUTH.__objc_data: 0x4790
+  __DATA.__objc_ivar: 0x1d3c
+  __DATA.__data: 0x1d50
+  __DATA.__bss: 0x448
   __DATA_DIRTY.__objc_data: 0x4740
   __DATA_DIRTY.__data: 0x88
-  __DATA_DIRTY.__bss: 0x258
+  __DATA_DIRTY.__bss: 0x278
   - /System/Library/Frameworks/Contacts.framework/Contacts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libarchive.2.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  UUID: BB342D3A-25DE-3CB9-BE3A-E65F322DD9F4
-  Functions: 10921
-  Symbols:   16827
-  CStrings:  4821
+  UUID: 71CB7E0C-FABF-37EE-935F-3294DF7AF844
+  Functions: 11065
+  Symbols:   17020
+  CStrings:  4960
 
Symbols:
+ +[ATXApplicationRecord isStoreDownloadInstallTypeForBundle:]
+ +[ATXDefaultHomeScreenItemManager _pendingWidgetIdentifiersForPersonalities:clientIdentity:]
+ +[ATXDefaultHomeScreenItemManager _personalitiesOfPairedDeviceWidgets:replacedByLocalCopiesAmongDescriptors:]
+ +[ATXDefaultHomeScreenItemManager _snapshotOfSmartStackRequest:]
+ +[ATXDefaultHomeScreenItemManager _widgetIdentifiersInDenyListWithKey:]
+ +[ATXDefaultHomeScreenItemManager _widgetIdentifiersNotAllowedForClient:]
+ +[ATXDefaultHomeScreenItemManager _widgetIdentifiersNotAllowedOnTvOS]
+ +[ATXDefaultHomeScreenItemManager _widgetPersonalitiesFilteredOutOfDescriptors:keptDescriptors:personaIdentifier:]
+ +[ATXDefaultHomeScreenItemProducerUtilities _widgetKeyResolvingGatedWidgetPlaceholder:]
+ +[ATXDefaultHomeScreenItemProducerUtilities remoteWidgetsFromPairedDeviceRanking:size:personalityToDescriptorDictionary:]
+ +[ATXDefaultHomeScreenItemProducerUtilities similarThirdPartyWidgetsForPosition:assets:]
+ +[ATXDefaultHomeScreenItemProducerUtilities widgetsByInterleavingWidgets:withWidgets:limit:usedPersonalities:usedAppBundleIds:]
+ -[ATXAppLaunches _rawLaunchCountAndDistinctDaysLaunchedOverLastDays:withFilter:]
+ -[ATXAppLaunches rawLaunchCountAndDistinctDaysLaunchedForAllAppsOverLastDays:]
+ -[ATXDefaultHomeScreenItemManager _fetchWidgetSmartStackWithRequest:findingPendingWidgets:completionHandler:]
+ -[ATXDefaultHomeScreenItemManager _generateSmartStackResponseWithRequest:findingPendingWidgets:error:]
+ -[ATXDefaultHomeScreenItemManager _generateSmartStackWithDescriptorCacheFromRequest:findingPendingWidgets:error:]
+ -[ATXDefaultHomeScreenItemManager _pairedDeviceRankedWidgetsForClientIdentity:]
+ -[ATXDefaultHomeScreenItemManager observeWidgetSmartStackWithRequest:timeout:updateHandler:]
+ -[ATXDefaultHomeScreenItemManagerTransfer _deviceIdentifierForRelationshipIdentifier:]
+ -[ATXDefaultHomeScreenItemManagerTransfer _fetchWidgetSmartStackForPairedTvOSDeviceWithRequest:completionHandler:]
+ -[ATXDefaultHomeScreenItemManagerTransfer _hasPairedDeviceImportForVariant:]
+ -[ATXDefaultHomeScreenItemManagerTransfer _pairedDevicePathForVariant:sourceDeviceIdentifier:]
+ -[ATXDefaultHomeScreenItemManagerTransfer importedWidgetSmartStacksByPathForVariant:]
+ -[ATXDefaultHomeScreenItemManagerTransfer pairedDeviceWidgetSmartStackForVariant:relationshipIdentifier:maximumAge:]
+ -[ATXDefaultHomeScreenItemOnboardingStacks initWithOnboardingStacks:sortedThirdPartyWidgets:pendingWidgetPersonalities:]
+ -[ATXDefaultHomeScreenItemOnboardingStacks pendingWidgetPersonalities]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer _blendedStacksForSize:requiredWidgetPersonalitiesPerStack:rankedWidgets:usedWidgetPersonalities:maxNumberOfWidgetsPerStack:denyListOfExtensions:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer _dayZeroStacksFromRequiredPersonalitiesPerStack:size:maxNumberOfWidgetsPerStack:denyListOfExtensions:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer _firstWidgetThatIsntUsedYet:usedPersonalities:size:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer _generatedStacksWithRequest:includeRequiredWidgets:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer _isWaitingForDescriptorOfPersonality:size:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer _pairedDeviceRemoteWidgetsForSize:denyListOfExtensions:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer _pendingWidgetPersonalitiesForTvOSOnboardingStacksFromRequiredPersonalitiesPerStack:size:maxNumberOfWidgetsPerStack:denyListOfExtensions:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer _stacksByFillingWithPairedDeviceThirdPartyWidgets:size:maxNumberOfWidgetsPerStack:denyListOfExtensions:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer _standInForWidgetWithPersonality:appBundleId:supportedFamilies:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer _tvOSOnboardingStacksFromRequiredPersonalitiesPerStack:size:maxNumberOfWidgetsPerStack:denyListOfExtensions:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer _tvOSRequiredWidgetsKeyForOnboarding:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer pairedDeviceRankedWidgets]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer setPairedDeviceRankedWidgets:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer setShouldFindPendingWidgets:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer setWidgetIdentifiersDeniedForClient:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer setWidgetPersonalitiesFilteredOutForClient:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer shouldFindPendingWidgets]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer usageRankedStacksWithRequest:]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer widgetIdentifiersDeniedForClient]
+ -[ATXDefaultHomeScreenItemOnboardingStacksProducer widgetPersonalitiesFilteredOutForClient]
+ -[ATXDefaultHomeScreenItemProducer _computeNewlyInstalledThresholdsIfNeeded]
+ -[ATXDefaultHomeScreenItemProducer _onboardingStacksProducerForSmartStackRequest:]
+ -[ATXDefaultHomeScreenItemProducer pairedDeviceRankedWidgets]
+ -[ATXDefaultHomeScreenItemProducer setPairedDeviceRankedWidgets:]
+ -[ATXDefaultHomeScreenItemProducer setShouldFindPendingWidgets:]
+ -[ATXDefaultHomeScreenItemProducer setWidgetIdentifiersDeniedForClient:]
+ -[ATXDefaultHomeScreenItemProducer setWidgetPersonalitiesFilteredOutForClient:]
+ -[ATXDefaultHomeScreenItemProducer shouldFindPendingWidgets]
+ -[ATXDefaultHomeScreenItemProducer usageRankedStacksWithRequest:]
+ -[ATXDefaultHomeScreenItemProducer widgetIdentifiersDeniedForClient]
+ -[ATXDefaultHomeScreenItemProducer widgetPersonalitiesFilteredOutForClient]
+ -[ATXDefaultWidgetSuggesterClient fetchWidgetSmartStackForPairedTvOSDeviceWithRequest:completionHandler:]
+ -[ATXInformationStore _fetchDistinctWidgetsIgnoringIntentWithQuery:sinceDate:]
+ -[ATXInformationStore fetchAllDistinctWidgetsIgnoringIntentWithTimelineDonations]
+ -[ATXNotificationCategorizationClient collectEngagementMetricsForNotificationUUIDs:completion:]
+ -[ATXNotificationCategorizationClient collectNotificationFeedbackContentWithCompletion:]
+ -[ATXNotificationCategorizationClient deleteNotificationFeedbackContentWithCompletion:]
+ -[ATXPosterDescriptorGalleryOptions setTimeStyle:]
+ -[ATXPosterDescriptorGalleryOptions timeStyle]
+ -[ATXWidgetSmartStackObservation .cxx_destruct]
+ -[ATXWidgetSmartStackObservation _queue_deadlineDidPass]
+ -[ATXWidgetSmartStackObservation _queue_finishWithOutcome:]
+ -[ATXWidgetSmartStackObservation _queue_firstBuildDeadlineDidPass]
+ -[ATXWidgetSmartStackObservation _queue_generate]
+ -[ATXWidgetSmartStackObservation _queue_handleResponse:error:]
+ -[ATXWidgetSmartStackObservation _queue_scheduleRebuild]
+ -[ATXWidgetSmartStackObservation _queue_sendFinalResult]
+ -[ATXWidgetSmartStackObservation _queue_sendResponse:error:isFinal:]
+ -[ATXWidgetSmartStackObservation _queue_startDeadlineTimer]
+ -[ATXWidgetSmartStackObservation cancelWithReason:]
+ -[ATXWidgetSmartStackObservation cancel]
+ -[ATXWidgetSmartStackObservation cancellationReason]
+ -[ATXWidgetSmartStackObservation descriptorsDidChange]
+ -[ATXWidgetSmartStackObservation initWithTimeout:generator:updateHandler:]
+ -[ATXWidgetSmartStackObservation startObservingDescriptorCacheFromProvider:]
+ -[ATXWidgetSmartStackObservation startObservingDescriptorCacheFromProvider:rebuildNotificationName:]
+ -[ATXWidgetSmartStackObservation widgetDescriptorCacheDidUpdateHomeScreenDescriptors:]
+ -[ATXWidgetSmartStackResponse initWithStacks:pendingWidgetIdentifiers:isFinal:]
+ -[ATXWidgetSmartStackResponse isFinal]
+ -[ATXWidgetSmartStackResponse pendingWidgetIdentifiers]
+ -[ATXWidgetSmartStackResponse setSourceDeviceIdentifier:]
+ -[ATXWidgetSmartStackResponse sourceDeviceIdentifier]
+ GCC_except_table21
+ GCC_except_table236
+ GCC_except_table240
+ GCC_except_table244
+ GCC_except_table248
+ GCC_except_table252
+ GCC_except_table255
+ GCC_except_table259
+ GCC_except_table262
+ GCC_except_table266
+ GCC_except_table275
+ GCC_except_table280
+ GCC_except_table284
+ GCC_except_table288
+ GCC_except_table291
+ GCC_except_table294
+ GCC_except_table298
+ GCC_except_table302
+ GCC_except_table305
+ GCC_except_table34
+ GCC_except_table42
+ GCC_except_table45
+ _ATXCanonicalContainerBundleIdForWidgetDedup
+ _ATXCanonicalContainerBundleIdForWidgetDedup.aliases
+ _ATXCanonicalContainerBundleIdForWidgetDedup.onceToken
+ _ATXPairedDeviceWidgetRankingImportedDarwinNotificationName
+ _OBJC_CLASS_$_ATXWidgetSmartStackObservation
+ _OBJC_CLASS_$_CHSRemoteDeviceService
+ _OBJC_CLASS_$_NSOrderedSet
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemManagerTransfer._pairedDevicePathPrefix
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemManagerTransfer._widgetSuggesterClient
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemOnboardingStacks._pendingWidgetPersonalities
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemOnboardingStacksProducer._pairedDeviceRankedWidgets
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemOnboardingStacksProducer._shouldFindPendingWidgets
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemOnboardingStacksProducer._widgetIdentifiersDeniedForClient
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemOnboardingStacksProducer._widgetPersonalitiesFilteredOutForClient
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemProducer._newInstallThreshold
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemProducer._pairedDeviceRankedWidgets
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemProducer._shouldFindPendingWidgets
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemProducer._widgetIdentifiersDeniedForClient
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemProducer._widgetInstallDateThreshold
+ _OBJC_IVAR_$_ATXDefaultHomeScreenItemProducer._widgetPersonalitiesFilteredOutForClient
+ _OBJC_IVAR_$_ATXHomeScreenConfigCache._usesDefaultRootPath
+ _OBJC_IVAR_$_ATXPosterDescriptorGalleryOptions._timeStyle
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._buildQueue
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._cancellationReason
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._deadlinePassed
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._deadlineTimer
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._descriptorCache
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._generator
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._hasBuildResult
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._hasStarted
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._isFinished
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._isGenerating
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._isRebuildScheduled
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._lastSentResponse
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._latestError
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._latestResponse
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._needsGeneration
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._queue
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._rebuildNotificationToken
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._retainedSelf
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._signpostID
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._startUptime
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._timeout
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._updateCount
+ _OBJC_IVAR_$_ATXWidgetSmartStackObservation._updateHandler
+ _OBJC_IVAR_$_ATXWidgetSmartStackResponse._isFinal
+ _OBJC_IVAR_$_ATXWidgetSmartStackResponse._pendingWidgetIdentifiers
+ _OBJC_IVAR_$_ATXWidgetSmartStackResponse._sourceDeviceIdentifier
+ _OBJC_METACLASS_$_ATXWidgetSmartStackObservation
+ __OBJC_$_INSTANCE_METHODS_ATXWidgetSmartStackObservation
+ __OBJC_$_INSTANCE_VARIABLES_ATXWidgetSmartStackObservation
+ __OBJC_$_PROP_LIST_ATXWidgetSmartStackObservation
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_ATXWidgetDescriptorCacheObserver
+ __OBJC_$_PROTOCOL_METHOD_TYPES_ATXWidgetDescriptorCacheObserver
+ __OBJC_$_PROTOCOL_REFS_ATXWidgetDescriptorCacheObserver
+ __OBJC_CLASS_PROTOCOLS_$_ATXWidgetSmartStackObservation
+ __OBJC_CLASS_RO_$_ATXWidgetSmartStackObservation
+ __OBJC_LABEL_PROTOCOL_$_ATXWidgetDescriptorCacheObserver
+ __OBJC_METACLASS_RO_$_ATXWidgetSmartStackObservation
+ __OBJC_PROTOCOL_$_ATXWidgetDescriptorCacheObserver
+ ___100-[ATXWidgetSmartStackObservation startObservingDescriptorCacheFromProvider:rebuildNotificationName:]_block_invoke
+ ___103-[ATXDefaultHomeScreenItemOnboardingStacksProducer _generatedStacksWithRequest:includeRequiredWidgets:]_block_invoke
+ ___105-[ATXDefaultWidgetSuggesterClient fetchWidgetSmartStackForPairedTvOSDeviceWithRequest:completionHandler:]_block_invoke
+ ___107-[ATXDefaultHomeScreenItemOnboardingStacksProducer _pairedDeviceRemoteWidgetsForSize:denyListOfExtensions:]_block_invoke
+ ___109-[ATXDefaultHomeScreenItemManager _fetchWidgetSmartStackWithRequest:findingPendingWidgets:completionHandler:]_block_invoke
+ ___114-[ATXDefaultHomeScreenItemManagerTransfer _fetchWidgetSmartStackForPairedTvOSDeviceWithRequest:completionHandler:]_block_invoke
+ ___153-[ATXDefaultHomeScreenItemOnboardingStacksProducer _dayZeroStacksFromRequiredPersonalitiesPerStack:size:maxNumberOfWidgetsPerStack:denyListOfExtensions:]_block_invoke
+ ___153-[ATXDefaultHomeScreenItemOnboardingStacksProducer _dayZeroStacksFromRequiredPersonalitiesPerStack:size:maxNumberOfWidgetsPerStack:denyListOfExtensions:]_block_invoke_2
+ ___189-[ATXDefaultHomeScreenItemOnboardingStacksProducer _pendingWidgetPersonalitiesForTvOSOnboardingStacksFromRequiredPersonalitiesPerStack:size:maxNumberOfWidgetsPerStack:denyListOfExtensions:]_block_invoke
+ ___196-[ATXDefaultHomeScreenItemOnboardingStacksProducer _blendedStacksForSize:requiredWidgetPersonalitiesPerStack:rankedWidgets:usedWidgetPersonalities:maxNumberOfWidgetsPerStack:denyListOfExtensions:]_block_invoke
+ ___196-[ATXDefaultHomeScreenItemOnboardingStacksProducer _blendedStacksForSize:requiredWidgetPersonalitiesPerStack:rankedWidgets:usedWidgetPersonalities:maxNumberOfWidgetsPerStack:denyListOfExtensions:]_block_invoke_2
+ ___49-[ATXWidgetSmartStackObservation _queue_generate]_block_invoke
+ ___49-[ATXWidgetSmartStackObservation _queue_generate]_block_invoke_2
+ ___49-[ATXWidgetSmartStackObservation _queue_generate]_block_invoke_3
+ ___51-[ATXWidgetSmartStackObservation cancelWithReason:]_block_invoke
+ ___54-[ATXWidgetSmartStackObservation descriptorsDidChange]_block_invoke
+ ___55-[ATXDefaultHomeScreenItemProducer _personalizedUpdate]_block_invoke
+ ___56-[ATXWidgetSmartStackObservation _queue_scheduleRebuild]_block_invoke
+ ___59-[ATXWidgetSmartStackObservation _queue_startDeadlineTimer]_block_invoke
+ ___78-[ATXAppLaunches rawLaunchCountAndDistinctDaysLaunchedForAllAppsOverLastDays:]_block_invoke
+ ___78-[ATXInformationStore _fetchDistinctWidgetsIgnoringIntentWithQuery:sinceDate:]_block_invoke
+ ___78-[ATXInformationStore _fetchDistinctWidgetsIgnoringIntentWithQuery:sinceDate:]_block_invoke_2
+ ___78-[ATXInformationStore _fetchDistinctWidgetsIgnoringIntentWithQuery:sinceDate:]_block_invoke_3
+ ___80-[ATXAppLaunches _rawLaunchCountAndDistinctDaysLaunchedOverLastDays:withFilter:]_block_invoke
+ ___80-[ATXAppLaunches _rawLaunchCountAndDistinctDaysLaunchedOverLastDays:withFilter:]_block_invoke_2
+ ___80-[ATXAppLaunches _rawLaunchCountAndDistinctDaysLaunchedOverLastDays:withFilter:]_block_invoke_3
+ ___86-[ATXDefaultHomeScreenItemManagerTransfer _deviceIdentifierForRelationshipIdentifier:]_block_invoke
+ ___86-[ATXDefaultHomeScreenItemManagerTransfer _deviceIdentifierForRelationshipIdentifier:]_block_invoke_2
+ ___87-[ATXNotificationCategorizationClient deleteNotificationFeedbackContentWithCompletion:]_block_invoke
+ ___88+[ATXDefaultHomeScreenItemProducerUtilities similarThirdPartyWidgetsForPosition:assets:]_block_invoke
+ ___88-[ATXNotificationCategorizationClient collectNotificationFeedbackContentWithCompletion:]_block_invoke
+ ___92+[ATXDefaultHomeScreenItemManager _pendingWidgetIdentifiersForPersonalities:clientIdentity:]_block_invoke
+ ___92-[ATXDefaultHomeScreenItemManager observeWidgetSmartStackWithRequest:timeout:updateHandler:]_block_invoke
+ ___95-[ATXNotificationCategorizationClient collectEngagementMetricsForNotificationUUIDs:completion:]_block_invoke
+ ___ATXCanonicalContainerBundleIdForWidgetDedup_block_invoke
+ ___block_descriptor_40_e8_32bs_e28_v24?0"NSData"8"NSError"16ls32l8
+ ___block_descriptor_40_e8_32w_e49_v24?0"ATXWidgetSmartStackResponse"8"NSError"16lw32l8
+ ___block_descriptor_40_e8_32w_e8_v12?0i8lw32l8
+ ___block_descriptor_48_e8_32bs40w_e5_v8?0ls32l8w40l8
+ ___block_descriptor_48_e8_32s40bs_e49_v24?0"ATXWidgetSmartStackResponse"8"NSError"16ls40l8s32l8
+ ___block_descriptor_48_e8_32s40r_e29_v16?0"NSMutableDictionary"8lr40l8s32l8
+ ___block_descriptor_48_e8_32s40s_e29_v16?0"NSMutableDictionary"8ls32l8s40l8
+ ___block_descriptor_48_e8_32s_e30_B16?0"ATXWidgetPersonality"8ls32l8
+ ___block_descriptor_58_e8_32s40s48r_e54_v16?0?<v?"ATXWidgetSmartStackResponse""NSError">8lr48l8s32l8s40l8
+ ___pairedDeviceIdentifiersByRelationship_block_invoke
+ ___sharedWidgetSuggesterClient_block_invoke
+ __os_feature_enabled_impl
+ _cachePath
+ _canonicalDeviceIdentifier
+ _isNilOrArrayOfWidgets
+ _isWellFormedSmartStackResponse
+ _kATXAppLaunchesSmartStackLookbackDays
+ _kATXPairedDeviceWidgetRankingMaximumAge
+ _pairedDeviceIdentifiersByRelationship
+ _pairedDeviceIdentifiersByRelationship.lock
+ _pairedDeviceIdentifiersByRelationship.onceToken
+ _sharedWidgetSuggesterClient.client
+ _sharedWidgetSuggesterClient.onceToken
- +[ATXDefaultHomeScreenItemProducerUtilities similarThirdPartyWidgetsForPosition:]
- -[ATXAppLaunches _rawLaunchCountAndDistinctDaysLaunchedOverLast28DaysWithFilter:]
- -[ATXDefaultHomeScreenItemManager _generateSmartStackWithDescriptorCacheFromRequest:error:]
- -[ATXDefaultHomeScreenItemManager _generateSmartStacksWithRequest:error:]
- -[ATXDefaultHomeScreenItemOnboardingStacksProducer _firstWidgetThatIsntUsedYet:usedPersonalities:]
- GCC_except_table234
- GCC_except_table238
- GCC_except_table242
- GCC_except_table246
- GCC_except_table250
- GCC_except_table253
- GCC_except_table257
- GCC_except_table260
- GCC_except_table264
- GCC_except_table273
- GCC_except_table278
- GCC_except_table28
- GCC_except_table282
- GCC_except_table286
- GCC_except_table289
- GCC_except_table292
- GCC_except_table296
- GCC_except_table300
- GCC_except_table303
- ___67-[ATXInformationStore fetchDistinctWidgetsIgnoringIntentSinceDate:]_block_invoke
- ___67-[ATXInformationStore fetchDistinctWidgetsIgnoringIntentSinceDate:]_block_invoke_2
- ___67-[ATXInformationStore fetchDistinctWidgetsIgnoringIntentSinceDate:]_block_invoke_3
- ___71-[ATXWidgetDescriptorCache _queue_fetchAllDescriptorMetadataWithError:]_block_invoke
- ___79-[ATXAppLaunches rawLaunchCountAndDistinctDaysLaunchedOverLast28DaysForAllApps]_block_invoke
- ___79-[ATXDefaultHomeScreenItemOnboardingStacksProducer generatedStacksWithRequest:]_block_invoke
- ___81+[ATXDefaultHomeScreenItemProducerUtilities similarThirdPartyWidgetsForPosition:]_block_invoke
- ___81-[ATXAppLaunches _rawLaunchCountAndDistinctDaysLaunchedOverLast28DaysWithFilter:]_block_invoke
- ___81-[ATXAppLaunches _rawLaunchCountAndDistinctDaysLaunchedOverLast28DaysWithFilter:]_block_invoke_2
- ___81-[ATXAppLaunches _rawLaunchCountAndDistinctDaysLaunchedOverLast28DaysWithFilter:]_block_invoke_3
- ___86-[ATXDefaultHomeScreenItemManager fetchWidgetSmartStackWithRequest:completionHandler:]_block_invoke
- ___86-[ATXDefaultHomeScreenItemManager fetchWidgetSmartStackWithRequest:completionHandler:]_block_invoke_2
CStrings:
+ "%s: %lu third-party widgets available from the paired device's ranking"
+ "%s: %p already building, so building again after"
+ "%s: %p couldn't build the first stacks, and nothing will build them again: %{public}@"
+ "%s: %p couldn't build the first stacks, so waiting for descriptors to change: %{public}@"
+ "%s: %p couldn't register for %{public}@ (status %u), so it won't build again when it's posted"
+ "%s: %p finished (%{public}s, cancellation reason: %{public}s) after %.1fs and %lu updates, still waiting on %{public}@"
+ "%s: %p keeping the last stacks after a rebuild failed: %{public}@"
+ "%s: %p observing for Client: %@, variant: %lu, timeout: %.1fs"
+ "%s: %p rebuilt stacks are unchanged, still waiting on %lu widgets"
+ "%s: %p sending update %lu with %lu stacks, final: %{BOOL}d, still waiting on %lu widgets, error: %{public}@"
+ "%s: %p started, waiting up to %.1fs after the first stacks for missing widgets"
+ "%s: %p stopped waiting for missing widgets after %.1fs"
+ "%s: %p the first build didn't finish within %.1fs, so giving up"
+ "%s: Client has no persona, so it isn't waiting on %{public}@"
+ "%s: Couldn't copy the smart stack request, so the observation uses the caller's: %{public}@"
+ "%s: Couldn't reach duetexpertd (%@), generating smart stacks in process"
+ "%s: Couldn't read import at %@: %@"
+ "%s: Importing %lu smart stacks from source device %@"
+ "%s: No descriptor available for required personalities %{public}@"
+ "%s: No paired device for relationship %@"
+ "%s: No usable stacks from paired device %@ (error: %@)"
+ "%s: Not importing malformed smart stacks"
+ "%s: Number of Stacks being requested %lu, including required widgets: %{BOOL}d"
+ "%s: Requesting smart stacks from duetexpertd for Client: %@"
+ "%s: Skipping descriptor disfavored for tvOS: %@"
+ "%s: Skipping descriptor that does not support systemSmall: %@"
+ "%s: Skipping remote widget %{public}@:%{public}@ because a local version exists for %{public}@:%{public}@"
+ "%s: blending %lu of the paired device's %lu ranked widgets"
+ "%s: blending %lu of the paired device's %lu ranked widgets into gallery widgets"
+ "%s: building the tvOS onboarding stacks again with stand-ins for %lu missing widgets"
+ "%s: built day zero default stack with %lu widgets"
+ "%s: generating usage ranked stacks for Client. numDescriptors:%lu, descriptorCacheSize:%lu, appsWithLaunches:%lu"
+ "%s: local copies take the place of %lu of the paired device's widgets: %{public}@"
+ "%s: not adding default widget %{public}@ because it is already used"
+ "%s: not adding default widget %{public}@ because it is in the client's deny list"
+ "%s: not adding widget %{public}@ because it does not support stack layout size %lu"
+ "%s: stack has %lu of %lu widgets; the paired device has no more third-party widgets to fill it"
+ "%s: tvOS onboarding stacks are waiting on descriptors for %{public}@"
+ "(unstamped)"
+ "+[ATXDefaultHomeScreenItemManager _pendingWidgetIdentifiersForPersonalities:clientIdentity:]"
+ "+[ATXDefaultHomeScreenItemManager _snapshotOfSmartStackRequest:]"
+ "-[ATXDefaultHomeScreenItemManager _generateSmartStackResponseWithRequest:findingPendingWidgets:error:]"
+ "-[ATXDefaultHomeScreenItemManager _generateSmartStackWithDescriptorCacheFromRequest:findingPendingWidgets:error:]"
+ "-[ATXDefaultHomeScreenItemManager observeWidgetSmartStackWithRequest:timeout:updateHandler:]"
+ "-[ATXDefaultHomeScreenItemManagerTransfer _fetchWidgetSmartStackForPairedTvOSDeviceWithRequest:completionHandler:]"
+ "-[ATXDefaultHomeScreenItemManagerTransfer _fetchWidgetSmartStackForPairedTvOSDeviceWithRequest:completionHandler:]_block_invoke"
+ "-[ATXDefaultHomeScreenItemManagerTransfer importWidgetSmartStackWithRequest:response:completionHandler:]"
+ "-[ATXDefaultHomeScreenItemManagerTransfer importedWidgetSmartStacksByPathForVariant:]"
+ "-[ATXDefaultHomeScreenItemManagerTransfer pairedDeviceWidgetSmartStackForVariant:relationshipIdentifier:maximumAge:]"
+ "-[ATXDefaultHomeScreenItemOnboardingStacksProducer _blendedStacksForSize:requiredWidgetPersonalitiesPerStack:rankedWidgets:usedWidgetPersonalities:maxNumberOfWidgetsPerStack:denyListOfExtensions:]"
+ "-[ATXDefaultHomeScreenItemOnboardingStacksProducer _dayZeroStacksFromRequiredPersonalitiesPerStack:size:maxNumberOfWidgetsPerStack:denyListOfExtensions:]"
+ "-[ATXDefaultHomeScreenItemOnboardingStacksProducer _firstWidgetThatIsntUsedYet:usedPersonalities:size:]"
+ "-[ATXDefaultHomeScreenItemOnboardingStacksProducer _generatedStacksWithRequest:includeRequiredWidgets:]"
+ "-[ATXDefaultHomeScreenItemOnboardingStacksProducer _pendingWidgetPersonalitiesForTvOSOnboardingStacksFromRequiredPersonalitiesPerStack:size:maxNumberOfWidgetsPerStack:denyListOfExtensions:]"
+ "-[ATXDefaultHomeScreenItemOnboardingStacksProducer _stacksByFillingWithPairedDeviceThirdPartyWidgets:size:maxNumberOfWidgetsPerStack:denyListOfExtensions:]"
+ "-[ATXDefaultHomeScreenItemProducer usageRankedStacksWithRequest:]"
+ "-[ATXNotificationCategorizationClient collectEngagementMetricsForNotificationUUIDs:completion:]"
+ "-[ATXNotificationCategorizationClient collectEngagementMetricsForNotificationUUIDs:completion:]_block_invoke"
+ "-[ATXNotificationCategorizationClient collectNotificationFeedbackContentWithCompletion:]"
+ "-[ATXNotificationCategorizationClient collectNotificationFeedbackContentWithCompletion:]_block_invoke"
+ "-[ATXNotificationCategorizationClient deleteNotificationFeedbackContentWithCompletion:]"
+ "-[ATXNotificationCategorizationClient deleteNotificationFeedbackContentWithCompletion:]_block_invoke"
+ "-[ATXWidgetSmartStackObservation _queue_deadlineDidPass]"
+ "-[ATXWidgetSmartStackObservation _queue_finishWithOutcome:]"
+ "-[ATXWidgetSmartStackObservation _queue_firstBuildDeadlineDidPass]"
+ "-[ATXWidgetSmartStackObservation _queue_generate]"
+ "-[ATXWidgetSmartStackObservation _queue_handleResponse:error:]"
+ "-[ATXWidgetSmartStackObservation _queue_sendResponse:error:isFinal:]"
+ "-[ATXWidgetSmartStackObservation startObservingDescriptorCacheFromProvider:rebuildNotificationName:]_block_invoke"
+ "-[ATXWidgetSmartStackObservation startObservingDescriptorCacheFromProvider:rebuildNotificationName:]_block_invoke_2"
+ "ADAPTIVE"
+ "ATXDefaultWidgetSuggesterClient: XPC error; could not generate smart stacks for paired tvOS device via duetexpertd: %@"
+ "ATXStandInWidgetDevice"
+ "ATXWidgetSmartStackObservation"
+ "ATXWidgetSmartStackObservation.build"
+ "COMPACT"
+ "ClassicAnalog"
+ "ClassicCalendar"
+ "ClassicDigital"
+ "Could not copy intent for action %@; returning the action as is"
+ "DEFAULT"
+ "Failed to rebuild smart stacks"
+ "HomeCamera"
+ "HomeModular"
+ "Memories"
+ "Modular"
+ "PhotoFrame"
+ "PriorityFeedbackNegative"
+ "PriorityFeedbackPositive"
+ "PriorityFeedbackReportConcern"
+ "ResponsiveArt"
+ "Rushmore"
+ "SELECT DISTINCT extensionBundleId, containerBundleIdentifier, widgetKind, widgetFamily FROM timelineDonations;"
+ "SELECT timestamp, score, duration, suggestionId, suggestionMappingReason FROM timelineDonations WHERE extensionBundleId = :extensionBundleId AND widgetKind = :widgetKind AND containerBundleIdentifier IS :containerBundleIdentifier AND suggestionMappingReason IS NOT NULL ORDER BY timestamp"
+ "SharedPhotoFrame"
+ "Smart stacks to import are malformed"
+ "Snoopy"
+ "StandByInfraGallery"
+ "Timed out building the first smart stacks"
+ "apps:%lu"
+ "cancelled"
+ "com.apple.SoundScapesApp.SoundScapesWidget:SoundScapesWidget"
+ "com.apple.duetexpertd.pairedDeviceWidgetRankingImported"
+ "com.apple.iCal"
+ "dayZero:%{BOOL}d pairedDevice:%{BOOL}d"
+ "denyListWidgets"
+ "denyListWidgetsTvOS"
+ "descriptors:%lu"
+ "failed"
+ "final:%{BOOL}d stacks:%lu pending:%lu"
+ "gatedWidgetPlaceholder1"
+ "isFinal"
+ "metadata:%lu"
+ "no_longer_needed"
+ "none"
+ "nothing"
+ "onboardingDefaultStackTvOS"
+ "outcome:%{public}s cancellation:%{public}s updates:%lu pending:%lu"
+ "pendingWidgetIdentifiers"
+ "smartStackAppLaunchHistory"
+ "smartStackDenyListAssetLookup"
+ "smartStackDescriptorCacheAccess"
+ "smartStackFetchAndFilterDescriptors"
+ "smartStackFetchDescriptorMetadata"
+ "smartStackGenerateStacks"
+ "smartStackObservation"
+ "smartStackObservationRebuild"
+ "smartStackObservationUpdate"
+ "smartStackPairedDeviceRanking"
+ "smartStackProducerInit"
+ "smartStackProtectedAppsLookup"
+ "smartStackRequest"
+ "sourceDeviceIdentifier"
+ "stack_removed"
+ "stacks:%lu"
+ "stacks:%lu pending:%lu"
+ "stacks:0"
+ "timeStyle"
+ "timeStyle: %zd"
+ "timedOut"
+ "unspecified"
+ "user_edited_stack"
+ "v16@?0@\"NSMutableDictionary\"8"
+ "v16@?0@?<v@?@\"ATXWidgetSmartStackResponse\"@\"NSError\">8"
+ "v24@?0@\"ATXWidgetSmartStackResponse\"8@\"NSError\"16"
+ "widgets:%lu"
- "%s: Number of Stacks being requested %lu"
- "%s: Skipping remote widget because local version exists for %@:%@"
- "-[ATXDefaultHomeScreenItemManager _generateSmartStackWithDescriptorCacheFromRequest:error:]"
- "-[ATXDefaultHomeScreenItemManager _generateSmartStacksWithRequest:error:]"
- "-[ATXDefaultHomeScreenItemOnboardingStacksProducer _firstWidgetThatIsntUsedYet:usedPersonalities:]"
- "-[ATXDefaultHomeScreenItemOnboardingStacksProducer generatedStacksWithRequest:]"
- "SELECT timestamp, score, duration, suggestionId, suggestionMappingReason FROM timelineDonations WHERE extensionBundleId = :extensionBundleId AND widgetKind = :widgetKind AND containerBundleIdentifier = :containerBundleIdentifier AND suggestionMappingReason IS NOT NULL ORDER BY timestamp"
```
