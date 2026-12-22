## AssistantServices

> `/System/Library/PrivateFrameworks/AssistantServices.framework/AssistantServices`

```diff

-3600.68.61.11.11
-  __TEXT.__text: 0x19e234
-  __TEXT.__objc_methlist: 0x1f094
-  __TEXT.__const: 0x3d0
+3615.1.3.0.0
+  __TEXT.__text: 0x1aa0c0
+  __TEXT.__objc_methlist: 0x1f804
+  __TEXT.__const: 0x3e0
   __TEXT.__dlopen_cstrs: 0x538
-  __TEXT.__gcc_except_tab: 0x21b8
-  __TEXT.__cstring: 0x3d3fa
-  __TEXT.__oslogstring: 0xf5ac
+  __TEXT.__gcc_except_tab: 0x2334
+  __TEXT.__cstring: 0x3e95c
+  __TEXT.__oslogstring: 0x10770
   __TEXT.__ustring: 0x2ac
-  __TEXT.__unwind_info: 0x8170
+  __TEXT.__unwind_info: 0x8440
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x85f0
-  __DATA_CONST.__objc_classlist: 0xef8
+  __DATA_CONST.__const: 0x88e8
+  __DATA_CONST.__objc_classlist: 0xf00
   __DATA_CONST.__objc_catlist: 0x2a8
-  __DATA_CONST.__objc_protolist: 0x5e8
+  __DATA_CONST.__objc_protolist: 0x608
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xc0f0
-  __DATA_CONST.__objc_protorefs: 0x170
-  __DATA_CONST.__objc_superrefs: 0xf10
-  __DATA_CONST.__objc_arraydata: 0x23a0
-  __DATA_CONST.__got: 0x16d0
-  __AUTH_CONST.__const: 0x3ca0
-  __AUTH_CONST.__cfstring: 0x28480
-  __AUTH_CONST.__objc_const: 0x36340
-  __AUTH_CONST.__objc_intobj: 0x2628
-  __AUTH_CONST.__objc_dictobj: 0xcf8
-  __AUTH_CONST.__objc_arrayobj: 0x5d0
+  __DATA_CONST.__objc_selrefs: 0xc4f8
+  __DATA_CONST.__objc_protorefs: 0x178
+  __DATA_CONST.__objc_superrefs: 0xf18
+  __DATA_CONST.__objc_arraydata: 0x2308
+  __DATA_CONST.__got: 0x1838
+  __AUTH_CONST.__const: 0x3ee0
+  __AUTH_CONST.__cfstring: 0x28dc0
+  __AUTH_CONST.__objc_const: 0x36ba8
+  __AUTH_CONST.__objc_intobj: 0x2730
+  __AUTH_CONST.__objc_dictobj: 0xd20
+  __AUTH_CONST.__objc_arrayobj: 0x5b8
   __AUTH_CONST.__objc_doubleobj: 0x40
-  __AUTH_CONST.__auth_got: 0xae8
-  __AUTH.__objc_data: 0x8610
-  __AUTH.__data: 0x248
-  __DATA.__objc_ivar: 0x257c
-  __DATA.__data: 0x4800
-  __DATA.__bss: 0x13a0
+  __AUTH_CONST.__auth_got: 0xb00
+  __AUTH.__objc_data: 0x84f8
+  __AUTH.__data: 0x280
+  __AUTH.__thread_vars: 0x30
+  __AUTH.__thread_bss: 0x10
+  __DATA.__objc_ivar: 0x2610
+  __DATA.__data: 0x4988
+  __DATA.__bss: 0x14f8
   __DATA.__common: 0x18
-  __DATA_DIRTY.__objc_data: 0xfa0
+  __DATA_DIRTY.__objc_data: 0x1108
   __DATA_DIRTY.__data: 0x18
-  __DATA_DIRTY.__bss: 0x200
+  __DATA_DIRTY.__bss: 0x1a8
   __DATA_DIRTY.__common: 0xf8
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/CoreAnalytics.framework/CoreAnalytics
   - /System/Library/PrivateFrameworks/FaceTimeNameUtility.framework/FaceTimeNameUtility
   - /System/Library/PrivateFrameworks/FeedbackLogger.framework/FeedbackLogger
+  - /System/Library/PrivateFrameworks/GenerativeModels.framework/GenerativeModels
   - /System/Library/PrivateFrameworks/ManagedConfiguration.framework/ManagedConfiguration
   - /System/Library/PrivateFrameworks/MediaRemote.framework/MediaRemote
   - /System/Library/PrivateFrameworks/ProactiveSupport.framework/ProactiveSupport
   - /System/Library/PrivateFrameworks/ProtocolBuffer.framework/ProtocolBuffer
   - /System/Library/PrivateFrameworks/SAObjects.framework/SAObjects
   - /System/Library/PrivateFrameworks/SiriAnalytics.framework/SiriAnalytics
+  - /System/Library/PrivateFrameworks/SiriAvailability.framework/SiriAvailability
   - /System/Library/PrivateFrameworks/SiriCrossDeviceArbitration.framework/SiriCrossDeviceArbitration
   - /System/Library/PrivateFrameworks/SiriCrossDeviceArbitrationFeedback.framework/SiriCrossDeviceArbitrationFeedback
   - /System/Library/PrivateFrameworks/SiriInstrumentation.framework/SiriInstrumentation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 19E35456-74DA-3131-93C6-AC608C935EC9
-  Functions: 12116
-  Symbols:   22222
-  CStrings:  8603
+  UUID: 18C84EEA-A95F-37FB-BC96-AA54A7ED4178
+  Functions: 12388
+  Symbols:   22681
+  CStrings:  8818
 
Symbols:
+ +[AFFeatureFlags(SWEFeatureFlags) emergencyOrchestrationModeEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isAceSyncDisabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isAppExclusionsEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isCloudKitCacheMirroredChangeTokensEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isDeviceSelectionShadowModeEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isHomePodASRStartOnActivationEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isHomePodPauseMusicOnRequestEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isLinwoodModalityConnectionSkipEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isPebbleFutureLocaleWavesEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isPebbleRecognitionWithVoiceProfileEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isPebbleVoiceIdMUDownloadEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isSiriCapabilitiesSettleCoalescingDisabled]
+ +[AFFeatureFlags(SWEFeatureFlags) linwoodEnabledForCandidateHomePods]
+ +[AFFeatureFlags(SWEFeatureFlags) linwoodEnabledForHomePod2ndGen]
+ +[AFFeatureFlags(SWEFeatureFlags) siriAIPromptFromSiriClassicEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) siriAvailabilityOverXPCEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) visualStandbyEnabled]
+ +[AFLocalization _featureGateAppliesToThisDevice]
+ +[AFLocalization _setFeatureGateAppliesOverrideForTesting:]
+ +[AFVoiceInfo(AFLocalizationAdditions) _allVoicesForSiriSessionLanguage:includeGatedVoices:]
+ -[AFClientConfiguration carOwnsCommunication]
+ -[AFClientConfiguration initWithAccessibilityState:deviceRingerSwitchState:isDeviceInCarDNDMode:isDeviceInStarkMode:supportsCarPlayVehicleData:isDeviceWatchAuthenticated:areAnnouncementRequestsPermittedByPresentationWhileActive:outputVolume:tapToSiriAudioPlaybackRequest:twoShotAudioPlaybackRequest:deviceSetupFlowBeginDate:deviceSetupFlowEndDate:carOwnsMainAudio:isEyesFreeDevice:carOwnsCommunication:]
+ -[AFCompanionDeviceInfo buildVersion]
+ -[AFCompanionDeviceInfo ifpCapableDevice]
+ -[AFCompanionDeviceInfo initWithAssistantID:speechID:idsIdentifier:productPrefix:aceHost:syncMetadata:syncMetadataCapability:peerToPeerHandoffCapability:muxSupportCapability:meDevice:siriLanguage:companionName:buildVersion:linwoodEnabled:linwoodCapableDevice:ifpCapableDevice:siriAvailability:]
+ -[AFCompanionDeviceInfo linwoodCapableDevice]
+ -[AFCompanionDeviceInfo linwoodEnabled]
+ -[AFCompanionDeviceInfo siriAvailability]
+ -[AFCompanionDeviceInfo(BackwardCompatibility) initWithAssistantID:speechID:idsIdentifier:productPrefix:aceHost:syncMetadata:syncMetadataCapability:peerToPeerHandoffCapability:muxSupportCapability:meDevice:siriLanguage:companionName:]
+ -[AFCompanionDeviceInfo(BackwardCompatibility) initWithAssistantID:speechID:idsIdentifier:productPrefix:aceHost:syncMetadata:syncMetadataCapability:peerToPeerHandoffCapability:muxSupportCapability:meDevice:siriLanguage:companionName:buildVersion:]
+ -[AFCompanionDeviceInfo(BackwardCompatibility) initWithAssistantID:speechID:idsIdentifier:productPrefix:aceHost:syncMetadata:syncMetadataCapability:peerToPeerHandoffCapability:muxSupportCapability:meDevice:siriLanguage:companionName:buildVersion:linwoodEnabled:]
+ -[AFCompanionDeviceInfo(BackwardCompatibility) initWithAssistantID:speechID:idsIdentifier:productPrefix:aceHost:syncMetadata:syncMetadataCapability:peerToPeerHandoffCapability:muxSupportCapability:meDevice:siriLanguage:companionName:buildVersion:linwoodEnabled:linwoodCapableDevice:]
+ -[AFCompanionDeviceInfo(BackwardCompatibility) initWithAssistantID:speechID:idsIdentifier:productPrefix:aceHost:syncMetadata:syncMetadataCapability:peerToPeerHandoffCapability:muxSupportCapability:meDevice:siriLanguage:companionName:buildVersion:linwoodEnabled:linwoodCapableDevice:ifpCapableDevice:]
+ -[AFCompanionDeviceInfo(SiriAvailability) createSiriAvailability]
+ -[AFConnection _cleanupRoutingStandby]
+ -[AFConnection _endUsefulUserFacingResultsIntervalIfNeeded]
+ -[AFConnection _exchangeInputAudioPowerUpdater:]
+ -[AFConnection _inputAudioPowerUpdaterForPolling]
+ -[AFConnection _rejectsCallDuringDealloc:]
+ -[AFConnection _removeSharedObserverListeners]
+ -[AFConnection _replyMissingDelegateMethodTo:]
+ -[AFConnection _resetSpeechTimingForSpeechRequest:options:systemUptime:]
+ -[AFConnection notifyAppLaunchWillBePresentedToUser]
+ -[AFConnection scdaStandbyDidBegin]
+ -[AFConnection scdaStandbyDidEndAsWon:]
+ -[AFConnection setCarOwnsCommunication:]
+ -[AFConnection siriDidBecomeEffectivelyActive]
+ -[AFConnection siriDidBecomeEffectivelyInactive]
+ -[AFConnectionClientServiceDelegate notifyAppLaunchWillBePresentedToUser]
+ -[AFConnectionEntitlementCache cacheEntitlement:forPID:pidVersion:bundleID:]
+ -[AFConnectionEntitlementCache hasEntitlement:forPID:pidVersion:]
+ -[AFDeviceContextConnection _endUpdateLocalDeviceContextForGeneration:]
+ -[AFDictationConnection _exchangeInputAudioPowerUpdater:]
+ -[AFDictationConnection _homeAccessoryDictationIsAvailableForLanguage:offlineDictationStatus:]
+ -[AFDictationConnection _inputAudioPowerUpdaterForPolling]
+ -[AFDictationOptions applicationProcessIdentifier]
+ -[AFDictationOptions setApplicationProcessIdentifier:]
+ -[AFDisambiguationOutcomeDescriptor selectsAll]
+ -[AFDisambiguationOutcomeDescriptor setSelectsAll:]
+ -[AFLocalTurnStatusService .cxx_destruct]
+ -[AFLocalTurnStatusService connection]
+ -[AFLocalTurnStatusService currentLocalTurnStatus:]
+ -[AFLocalTurnStatusService dealloc]
+ -[AFLocalTurnStatusService serviceWithErrorHandler:]
+ -[AFLocalTurnStatusService setConnection:]
+ -[AFLocalization _loadInfoForVoicesWithLanguageCode:includeGatedVoices:]
+ -[AFLocalization _voiceMapsIncludingGatedVoices:]
+ -[AFLocalization _voiceNamesForOutputLanguageCode:gender:includeGatedVoices:]
+ -[AFLocalization _voicesFromVoiceMapWithLanguage:includeGatedVoices:]
+ -[AFMultiArgumentSafetyBlock dealloc]
+ -[AFMultiUserConnection isRecognizeMyVoiceEnabledForAnyUser:]
+ -[AFPluginManager _factoryInstanceForPlugin:]
+ -[AFPluginManager _loadBundlesIntoDomainKeyDictionary:]
+ -[AFPluginManager _publishDomainKeyDictionary:]
+ -[AFPluginManager _registerBundle:inDomainKeyDictionary:]
+ -[AFPreferences _AFPublicPreferencesSetValue:forKey:]
+ -[AFPreferences _AFPublicPreferencesValueForKey:]
+ -[AFPreferences _setLinwoodEnabledMeDevice:]
+ -[AFPreferences announceNotificationsInCarPlayTemporarilyDisabled]
+ -[AFPreferences assistantEnabledBeforeRestrictionIsCurrentVersion]
+ -[AFPreferences fetchUseWithSiriEnabledForApp:completion:]
+ -[AFPreferences fetchUseWithSiriStateForApp:completion:]
+ -[AFPreferences getMessageWithoutConfirmationHomeEnabled]
+ -[AFPreferences linwoodEnabledMeDevice]
+ -[AFPreferences setMessageWithoutConfirmationHomeEnabled:]
+ -[AFPreferences updateUseWithSiriEnabled:forApp:]
+ -[AFPreferences(Accessibility) companionLinwoodCapableIgnoringUserSetting]
+ -[AFPreferences(Accessibility) removeAppleIntelligenceFallback]
+ -[AFPreferences(Accessibility) setCompanionLinwoodCapableIgnoringUserSetting:]
+ -[AFRequestInfo myriadElectionIdentity]
+ -[AFSettingsConnection armAnnounceOverrideFollowUpText:reply:]
+ -[AFSettingsConnection fetchCompanionSiriAvailabilityForSetup:completion:]
+ -[AFSettingsConnection forceWeeklyCloudKitSyncWithCompletion:]
+ -[AFSettingsConnection isLinwoodEnabledOnAnyHomeDevice:]
+ -[AFSettingsConnection(Internal) _syncDataWithAnchorKeys:forceReset:reason:completionWithError:]
+ -[AFSiriAnnounceWorkoutVoiceFeedbackRequest performRequestWithResultCompletion:]
+ -[AFSiriAvailability createDictionaryExcludingBootSession]
+ -[AFSiriAvailability initWithDictionary:]
+ -[AFSiriAvailability initWithSiriLanguageCode:]
+ -[AFSiriAvailability isLinwoodAccessRestricted]
+ -[AFSiriAvailability isLinwoodCapableIgnoringUserSettingWithCompanionSiriAvailability:]
+ -[AFSiriAvailability isLinwoodGMSAvailable]
+ -[AFSiriAvailability isLinwoodGMSEnabled]
+ -[AFSiriCapabilitiesServiceClient siriAvailability:]
+ -[AFSiriCapabilitiesServiceClient siriAvailabilitySync]
+ -[AFSpeakableUtteranceParser _currentDateForFunctions]
+ -[AFSpeakableUtteranceParser _setCurrentDateForTesting:]
+ -[AFSpeechConnectionRequestContext initWithRequestId:inputOrigin:]
+ -[AFSpeechConnectionRequestContext inputOrigin]
+ -[AFSpeechRequestOptions isReplyToSiriPrompt]
+ -[AFSpeechRequestOptions myriadElectionIdentity]
+ -[AFSpeechRequestOptions setIsReplyToSiriPrompt:]
+ -[AFSpeechRequestOptions setMyriadElectionIdentity:]
+ -[AFSystemAssistantExperienceStatusManager availabilityProviderForTesting]
+ -[AFSystemAssistantExperienceStatusManager setAvailabilityProviderForTesting:]
+ -[AFUIApplicationSiriTaskDeliverer _invalidateAppStateMonitor]
+ -[AFUIApplicationSiriTaskDeliverer _invalidateProcessAssertion]
+ -[AFWatchdogTimer _cancelLocked]
+ -[AFWatchdogTimer _startLocked]
+ -[AFWatchdogTimer _stopLocked]
+ -[AFWatchdogTimer _timeRemainingLocked]
+ -[_AFClientConfigurationMutation getCarOwnsCommunication]
+ -[_AFClientConfigurationMutation setCarOwnsCommunication:]
+ -[_AFCompanionDeviceInfoMutation getBuildVersion]
+ -[_AFCompanionDeviceInfoMutation getIfpCapableDevice]
+ -[_AFCompanionDeviceInfoMutation getLinwoodCapableDevice]
+ -[_AFCompanionDeviceInfoMutation getLinwoodEnabled]
+ -[_AFCompanionDeviceInfoMutation getSiriAvailability]
+ -[_AFCompanionDeviceInfoMutation setBuildVersion:]
+ -[_AFCompanionDeviceInfoMutation setIfpCapableDevice:]
+ -[_AFCompanionDeviceInfoMutation setLinwoodCapableDevice:]
+ -[_AFCompanionDeviceInfoMutation setLinwoodEnabled:]
+ -[_AFCompanionDeviceInfoMutation setSiriAvailability:]
+ -[_AFSpeechConnectionRequestContextMutation getInputOrigin]
+ -[_AFSpeechConnectionRequestContextMutation setInputOrigin:]
+ GCC_except_table10045
+ GCC_except_table10050
+ GCC_except_table10180
+ GCC_except_table10390
+ GCC_except_table10430
+ GCC_except_table10461
+ GCC_except_table10466
+ GCC_except_table10467
+ GCC_except_table10471
+ GCC_except_table10660
+ GCC_except_table10831
+ GCC_except_table10860
+ GCC_except_table10957
+ GCC_except_table10961
+ GCC_except_table10965
+ GCC_except_table10994
+ GCC_except_table1131
+ GCC_except_table11348
+ GCC_except_table11350
+ GCC_except_table11353
+ GCC_except_table11365
+ GCC_except_table11436
+ GCC_except_table11457
+ GCC_except_table11482
+ GCC_except_table11488
+ GCC_except_table11647
+ GCC_except_table11651
+ GCC_except_table11653
+ GCC_except_table11656
+ GCC_except_table11662
+ GCC_except_table11666
+ GCC_except_table11672
+ GCC_except_table11879
+ GCC_except_table1197
+ GCC_except_table1203
+ GCC_except_table12203
+ GCC_except_table12337
+ GCC_except_table12340
+ GCC_except_table12342
+ GCC_except_table1324
+ GCC_except_table1327
+ GCC_except_table1509
+ GCC_except_table1546
+ GCC_except_table1552
+ GCC_except_table1558
+ GCC_except_table1578
+ GCC_except_table1584
+ GCC_except_table1587
+ GCC_except_table1953
+ GCC_except_table2067
+ GCC_except_table2200
+ GCC_except_table2323
+ GCC_except_table2336
+ GCC_except_table2337
+ GCC_except_table2349
+ GCC_except_table2357
+ GCC_except_table2360
+ GCC_except_table2366
+ GCC_except_table238
+ GCC_except_table2413
+ GCC_except_table2415
+ GCC_except_table2417
+ GCC_except_table2435
+ GCC_except_table244
+ GCC_except_table2441
+ GCC_except_table2484
+ GCC_except_table2496
+ GCC_except_table250
+ GCC_except_table2645
+ GCC_except_table265
+ GCC_except_table2734
+ GCC_except_table2788
+ GCC_except_table3025
+ GCC_except_table3028
+ GCC_except_table3029
+ GCC_except_table3229
+ GCC_except_table3288
+ GCC_except_table3503
+ GCC_except_table3506
+ GCC_except_table3518
+ GCC_except_table3519
+ GCC_except_table3532
+ GCC_except_table3533
+ GCC_except_table3534
+ GCC_except_table3540
+ GCC_except_table3578
+ GCC_except_table3584
+ GCC_except_table3590
+ GCC_except_table3658
+ GCC_except_table3660
+ GCC_except_table3698
+ GCC_except_table373
+ GCC_except_table3809
+ GCC_except_table3872
+ GCC_except_table3874
+ GCC_except_table3876
+ GCC_except_table3878
+ GCC_except_table3892
+ GCC_except_table3898
+ GCC_except_table392
+ GCC_except_table397
+ GCC_except_table4023
+ GCC_except_table4027
+ GCC_except_table4032
+ GCC_except_table4050
+ GCC_except_table4413
+ GCC_except_table4428
+ GCC_except_table4435
+ GCC_except_table4451
+ GCC_except_table4520
+ GCC_except_table4529
+ GCC_except_table4559
+ GCC_except_table4597
+ GCC_except_table4598
+ GCC_except_table4599
+ GCC_except_table4624
+ GCC_except_table4648
+ GCC_except_table5008
+ GCC_except_table5013
+ GCC_except_table5016
+ GCC_except_table5019
+ GCC_except_table5022
+ GCC_except_table5025
+ GCC_except_table5028
+ GCC_except_table5031
+ GCC_except_table5034
+ GCC_except_table5037
+ GCC_except_table5067
+ GCC_except_table5213
+ GCC_except_table5216
+ GCC_except_table5277
+ GCC_except_table5285
+ GCC_except_table5290
+ GCC_except_table5303
+ GCC_except_table5647
+ GCC_except_table5660
+ GCC_except_table5664
+ GCC_except_table5676
+ GCC_except_table5680
+ GCC_except_table5793
+ GCC_except_table5795
+ GCC_except_table5873
+ GCC_except_table5917
+ GCC_except_table603
+ GCC_except_table6282
+ GCC_except_table6295
+ GCC_except_table6297
+ GCC_except_table6299
+ GCC_except_table6351
+ GCC_except_table6353
+ GCC_except_table6359
+ GCC_except_table6364
+ GCC_except_table6368
+ GCC_except_table6374
+ GCC_except_table6381
+ GCC_except_table6383
+ GCC_except_table6388
+ GCC_except_table6390
+ GCC_except_table6395
+ GCC_except_table6407
+ GCC_except_table6410
+ GCC_except_table6424
+ GCC_except_table6428
+ GCC_except_table6430
+ GCC_except_table6432
+ GCC_except_table6434
+ GCC_except_table6436
+ GCC_except_table6483
+ GCC_except_table6509
+ GCC_except_table654
+ GCC_except_table6566
+ GCC_except_table6626
+ GCC_except_table7035
+ GCC_except_table7183
+ GCC_except_table7328
+ GCC_except_table7566
+ GCC_except_table7575
+ GCC_except_table7593
+ GCC_except_table7968
+ GCC_except_table7972
+ GCC_except_table8017
+ GCC_except_table8023
+ GCC_except_table8048
+ GCC_except_table8054
+ GCC_except_table8280
+ GCC_except_table8389
+ GCC_except_table8400
+ GCC_except_table8433
+ GCC_except_table8436
+ GCC_except_table8514
+ GCC_except_table8521
+ GCC_except_table8533
+ GCC_except_table8544
+ GCC_except_table855
+ GCC_except_table8559
+ GCC_except_table858
+ GCC_except_table8645
+ GCC_except_table8647
+ GCC_except_table865
+ GCC_except_table8671
+ GCC_except_table8794
+ GCC_except_table8857
+ GCC_except_table8860
+ GCC_except_table8864
+ GCC_except_table8881
+ GCC_except_table8895
+ GCC_except_table8972
+ GCC_except_table9030
+ GCC_except_table9056
+ GCC_except_table9347
+ GCC_except_table9493
+ GCC_except_table9507
+ GCC_except_table9552
+ GCC_except_table9652
+ GCC_except_table9756
+ GCC_except_table9856
+ GCC_except_table996
+ _AFAttentionAwarenessSupportsFaceDetect
+ _AFCDAFaceDetectionHelper
+ _AFCleanup2026IncidentMetadata
+ _AFDaemonIsExitingCleanly
+ _AFDaemonWillExitCleanlyNotification
+ _AFDeviceIsLinwoodCapableWithAsrOnServer
+ _AFDeviceSelectionExcludedHomePod
+ _AFDeviceSelectionParticipating
+ _AFDictionarySchemaFailingKeyPath
+ _AFIsAffectedBy2026Incident
+ _AFIsAppleDictationClientSigningIdentity
+ _AFIsHomeAccessory
+ _AFIsHomePod
+ _AFIsHomePod.isHomePod
+ _AFIsHomePod.onceToken
+ _AFIsHomePod2ndGen
+ _AFIsIPad.isiPad
+ _AFIsJ265
+ _AFIsJ265.isJ265
+ _AFIsJ265.onceToken
+ _AFIsLinwoodCandidateHomePod
+ _AFIsLinwoodCandidateHomePodWithoutLinwood
+ _AFIsMitigated2026IncidentByThisBuildUpdate
+ _AFIsSiriAvailabilityFrameworkLoaded
+ _AFIsSiriAvailabilityFrameworkLoaded.isLoaded
+ _AFIsSiriAvailabilityFrameworkLoaded.onceToken
+ _AFIsSupportedHomePodForLinwood
+ _AFIsWaffleiron
+ _AFMeDeviceLinwoodEnablementDidChangeNotification
+ _AFMyriadElectionActivationKindForSpeechEvent
+ _AFObjectsAreEqual
+ _AFPluginManagerLoadsOnCurrentThread
+ _AFPluginManagerLoadsOnCurrentThread$tlv$init
+ _AFPreferencesDeviceOwnerTwentyFourHourTimeDisplay
+ _AFPreferencesRecognizedSpeakerTwentyFourHourTimeDisplay
+ _AFPreferencesSetDeviceOwnerTwentyFourHourTimeDisplay
+ _AFPreferencesSetRecognizedSpeakerTwentyFourHourTimeDisplay
+ _AFPublicPreferencesSynchronize
+ _AFRecognizedSpeakerHasNoTwentyFourHourTimeChoice
+ _AFRemotePeerCommandDispositionForAceCommand
+ _AFRemotePeerCommandDispositionForResolvedAceCommand
+ _AFRemotePeerCommandDispositionGetName
+ _AFResetDaemonIsExitingCleanlyForTesting
+ _AFSUPPrefersTwentyFourHourTime
+ _AFSetPendingDictationContinuationDrainedHandlerForTesting
+ _AFSetSiriTaskDeliveryTimeoutForTesting
+ _AFSettingsServiceXPCInterface.__onceToken
+ _AFSettingsServiceXPCInterface.interface
+ _AFSimulateDaemonWillExitCleanlyForTesting
+ _AFSiriActivationOdeonProxyVoiceTrigger
+ _AFSiriTaskmasterQueueKey
+ _AFSiriWorkoutVoiceFeedbackResultGetFromName
+ _AFSiriWorkoutVoiceFeedbackResultGetFromName.map
+ _AFSiriWorkoutVoiceFeedbackResultGetFromName.onceToken
+ _AFSiriWorkoutVoiceFeedbackResultGetIsValid
+ _AFSiriWorkoutVoiceFeedbackResultGetIsValidAndSpecified
+ _AFSiriWorkoutVoiceFeedbackResultGetName
+ _AFSpeakableUtteranceParserNestingDepth
+ _AFSpeakableUtteranceParserNestingDepth$tlv$init
+ _AFSpeechRecognitionArrayHash
+ _AFSpeechRecognitionArrayOfClass
+ _AFSpeechTokenArrayOfClass
+ _AFUseWithSiriAvailableForApp
+ _AFUseWithSiriEnabledForApp
+ _AFUseWithSiriSetEnabled
+ _AFUserUtteranceInterpretationIndices
+ _AFUsesRecognizedSpeakerTwentyFourHourTime
+ _AFVisualIntelligenceCameraRestricted.once
+ _AWAttentionAwarenessConfigurationFunction
+ _AttentionAwarenessLibrary.frameworkLibrary
+ _CFBundleCreate
+ _IntentsLibrary.sLib
+ _IntentsLibrary.sOnce
+ _LSBundleProxyFunction
+ _LSSystemApplicationTypeFunction
+ _OBJC_CLASS_$_AFLocalTurnStatusService
+ _OBJC_CLASS_$_GMAvailabilityWrapper
+ _OBJC_CLASS_$_NSExtension
+ _OBJC_CLASS_$_SAUIStreamChunk
+ _OBJC_CLASS_$_SCDAElectionIdentity
+ _OBJC_CLASS_$_SCDAFeatureFlags
+ _OBJC_CLASS_$_SCDAStandbyObserver
+ _OBJC_CLASS_$_SODeviceDescriptor
+ _OBJC_CLASS_$_SOHomePodDescriptor
+ _OBJC_IVAR_$_AFAudioPowerUpdater._providerLock
+ _OBJC_IVAR_$_AFClientConfiguration._carOwnsCommunication
+ _OBJC_IVAR_$_AFCompanionDeviceInfo._buildVersion
+ _OBJC_IVAR_$_AFCompanionDeviceInfo._ifpCapableDevice
+ _OBJC_IVAR_$_AFCompanionDeviceInfo._linwoodCapableDevice
+ _OBJC_IVAR_$_AFCompanionDeviceInfo._linwoodEnabled
+ _OBJC_IVAR_$_AFCompanionDeviceInfo._siriAvailability
+ _OBJC_IVAR_$_AFConnection._deallocInProgress
+ _OBJC_IVAR_$_AFConnection._inputAudioPowerUpdaterLock
+ _OBJC_IVAR_$_AFConnection._isInRoutingStandby
+ _OBJC_IVAR_$_AFConnectionEntitlementCache._bundleIDToKeyMap
+ _OBJC_IVAR_$_AFDeviceContextConnection._localDeviceContextUpdateGeneration
+ _OBJC_IVAR_$_AFDictationConnection._didLogUnreadableOfflineDictationStatus
+ _OBJC_IVAR_$_AFDictationConnection._inputAudioPowerUpdaterLock
+ _OBJC_IVAR_$_AFDictationOptions._applicationProcessIdentifier
+ _OBJC_IVAR_$_AFDisambiguationOutcomeDescriptor._selectsAll
+ _OBJC_IVAR_$_AFLocalTurnStatusService._connection
+ _OBJC_IVAR_$_AFLocalization._cachedUngatedVoiceMaps
+ _OBJC_IVAR_$_AFLocalization._cachedUngatedVoiceMapsSource
+ _OBJC_IVAR_$_AFLocalization._cachedVoiceMaps
+ _OBJC_IVAR_$_AFLocalization._cachedVoiceMapsSignature
+ _OBJC_IVAR_$_AFLocalization._cachedVoiceMapsUnfilteredSource
+ _OBJC_IVAR_$_AFLocalization._voiceMapsLock
+ _OBJC_IVAR_$_AFPluginManager._bundlesLock
+ _OBJC_IVAR_$_AFPluginManager._factoryInstanceLock
+ _OBJC_IVAR_$_AFSiriTaskExecution._taskDeliveryWatchdogTimer
+ _OBJC_IVAR_$_AFSpeakableUtteranceParser._currentDateForTesting
+ _OBJC_IVAR_$_AFSpeechConnectionRequestContext._inputOrigin
+ _OBJC_IVAR_$_AFSpeechRequestOptions._isReplyToSiriPrompt
+ _OBJC_IVAR_$_AFSpeechRequestOptions._myriadElectionIdentity
+ _OBJC_IVAR_$_AFSystemAssistantExperienceStatusManager._availabilityProviderForTesting
+ _OBJC_IVAR_$__AFClientConfigurationMutation._carOwnsCommunication
+ _OBJC_IVAR_$__AFCompanionDeviceInfoMutation._buildVersion
+ _OBJC_IVAR_$__AFCompanionDeviceInfoMutation._ifpCapableDevice
+ _OBJC_IVAR_$__AFCompanionDeviceInfoMutation._linwoodCapableDevice
+ _OBJC_IVAR_$__AFCompanionDeviceInfoMutation._linwoodEnabled
+ _OBJC_IVAR_$__AFCompanionDeviceInfoMutation._siriAvailability
+ _OBJC_IVAR_$__AFSpeechConnectionRequestContextMutation._inputOrigin
+ _OBJC_METACLASS_$_AFLocalTurnStatusService
+ _SAABMultiPersonSearchClassIdentifier
+ _SAABPersonSearchClassIdentifier
+ _SAAcknowledgeAlertClassIdentifier
+ _SACalendarDefaultSourceGetClassIdentifier
+ _SACalendarEventSearchClassIdentifier
+ _SACalendarGroupIdentifier
+ _SADeviceControlGroupIdentifier
+ _SADomainObjectCancelClassIdentifier
+ _SADomainObjectCommitClassIdentifier
+ _SADomainObjectCreateClassIdentifier
+ _SADomainObjectDeleteClassIdentifier
+ _SADomainObjectPunchOutClassIdentifier
+ _SADomainObjectRetrieveClassIdentifier
+ _SADomainObjectUpdateClassIdentifier
+ _SAEmailGroupIdentifier
+ _SAEmailSearchClassIdentifier
+ _SAGroupIdentifier
+ _SAHAGroupIdentifier
+ _SAPhoneCallClassIdentifier
+ _SAPhoneGroupIdentifier
+ _SAPhoneSearchClassIdentifier
+ _SAReminderGroupIdentifier
+ _SAReminderListSearchClassIdentifier
+ _SAReminderSearchClassIdentifier
+ _SAReminderSnoozeClassIdentifier
+ _SASettingGroupIdentifier
+ _SASmsGroupIdentifier
+ _SASmsGroupSearchClassIdentifier
+ _SASmsRecipientSearchClassIdentifier
+ _SASmsSearchClassIdentifier
+ _SAStockAddClassIdentifier
+ _SAStockGroupIdentifier
+ _SAStockSearchClassIdentifier
+ _SAUILGroupIdentifier
+ _SAUILParseExpressionsClassIdentifier
+ _SecTaskGetCodeSignStatus
+ _TCCLibrary.sLib
+ _TCCLibrary.sOnce
+ __AFAVFAudioFrameworkPath
+ __AFAceDictionaryHasGroupAndClass
+ __AFBeginExitingCleanly
+ __AFCopyBundleForAppID
+ __AFGetAVAudioSessionClass
+ __AFMigratedPreferencesQueue
+ __AFMigratedPreferencesQueue.onceToken
+ __AFMigratedPreferencesQueue.queue
+ __AFPreferencesAnnouncementPlatformOverride
+ __AFPreferencesCachedLanguageValue
+ __AFPreferencesGetMessageWithoutConfirmationHomeEnabled
+ __AFPreferencesInvalidateLanguageCaches
+ __AFPreferencesIsAnnouncementPlatformOverrideActive
+ __AFPreferencesLanguageCacheGenerationForTesting
+ __AFPreferencesLanguageObserverRegistrationAttemptsForTesting
+ __AFPreferencesLongLivedIdentifierUploadingEnabledWithPreferences
+ __AFPreferencesMigrateToPublicDomainIfNeeded
+ __AFPreferencesObserveLanguageChanges.observerOnceToken
+ __AFPreferencesResolveUseDeviceSpeakerForTTS
+ __AFPreferencesSetAnnouncementPlatformOverride
+ __AFPreferencesSetLanguageBackedUpReaderForTesting
+ __AFPreferencesSetLanguageBackedUpSynchronizerForTesting
+ __AFPreferencesSetLanguageCacheDidComputeHookForTesting
+ __AFPreferencesSetLanguageIsInternalInstallOverrideForTesting
+ __AFPreferencesSetMessageWithoutConfirmationHomeEnabled
+ __AFPreferencesSetSiriPersonalContentSetting
+ __AFPreferencesSiriPersonalContentSetting
+ __AFPreferencesSyncMigratedDefaultsToPublicDomain
+ __AFPreferencesSyncMigratedDefaultsToPublicDomainOnQueue
+ __AFPublicPreferencesBoolForKeyWithDefault
+ __AFPublicPreferencesBoolValueForKey
+ __AFPublicPreferencesSetValueForKey
+ __AFPublicPreferencesSetValueForKeyWithContext
+ __AFPublicPreferencesValueForKey
+ __AFPublicPreferencesValueForKeyWithContext
+ __AFRemotePeerAllowedCommands.onceToken
+ __AFRemotePeerAllowedCommands.sAllowedCommands
+ __AFRemotePeerCommandDispositionForResolvedGroupAndClass
+ __AFRemotePeerRefusedGroups.onceToken
+ __AFRemotePeerRefusedGroups.sRefusedGroups
+ __AFSiriAvailabilityValue
+ __AFSoftLinkOptionalClass
+ __OBJC_$_CATEGORY_AceObject_$_AFSecurityDigestibleChunksProvider
+ __OBJC_$_CATEGORY_NSArray_$_AFSecurityDigestibleChunksProvider
+ __OBJC_$_CATEGORY_NSDate_$_AFSecurityDigestibleChunksProvider
+ __OBJC_$_CATEGORY_NSDictionary_$_AFSecurityDigestibleChunksProvider
+ __OBJC_$_CATEGORY_NSNull_$_AFSecurityDigestibleChunksProvider
+ __OBJC_$_CATEGORY_NSString_$_AFSecurityDigestibleChunksProvider
+ __OBJC_$_CATEGORY_NSURL_$_AFSecurityDigestibleChunksProvider
+ __OBJC_$_CLASS_METHODS_AFVoiceInfo(SiriTTSServiceAdditions|AFLocalizationAdditions|VSAdditions)
+ __OBJC_$_CLASS_METHODS_NSString(AFSecurityDigestibleChunksProvider|AFSiriRequest|AFPreferences|AssistantServices|ShortDescription)
+ __OBJC_$_CLASS_METHODS_NSURL(AFSecurityDigestibleChunksProvider|STSiriMessage|AFBundleResourceSupport|AMOSExtensions)
+ __OBJC_$_INSTANCE_METHODS_AFClockAlarmSnapshot(AFClockAlarmSnapshotMutability|Utility|ShortDescription|ContextSnapshot)
+ __OBJC_$_INSTANCE_METHODS_AFClockTimer(AFClockTimerMutability|ClockItem)
+ __OBJC_$_INSTANCE_METHODS_AFClockTimerSnapshot(AFClockTimerSnapshotMutability|Utility|ShortDescription|ContextSnapshot)
+ __OBJC_$_INSTANCE_METHODS_AFCompanionDeviceInfo(BackwardCompatibility|SiriAvailability|AFCompanionDeviceInfoMutability)
+ __OBJC_$_INSTANCE_METHODS_AFLocalTurnStatusService
+ __OBJC_$_INSTANCE_METHODS_AFLocationSnapshot(AFLocationSnapshotMutability|Ace|ShortDescription|ContextSnapshot)
+ __OBJC_$_INSTANCE_METHODS_AFVoiceInfo(SiriTTSServiceAdditions|AFLocalizationAdditions|VSAdditions)
+ __OBJC_$_INSTANCE_METHODS_AceObject(AFSecurityDigestibleChunksProvider|AssistantAdditions|AnalyticsContextVending)
+ __OBJC_$_INSTANCE_METHODS_NSArray(AFSecurityDigestibleChunksProvider|AFCollectionUtilities)
+ __OBJC_$_INSTANCE_METHODS_NSDate(AFSecurityDigestibleChunksProvider|AssistantAdditions)
+ __OBJC_$_INSTANCE_METHODS_NSDictionary(AFSecurityDigestibleChunksProvider|AFCollectionUtilities)
+ __OBJC_$_INSTANCE_METHODS_NSNull(AFSecurityDigestibleChunksProvider|AFBundleResourceSupport)
+ __OBJC_$_INSTANCE_METHODS_NSString(AFSecurityDigestibleChunksProvider|AFSiriRequest|AFPreferences|AssistantServices|ShortDescription)
+ __OBJC_$_INSTANCE_METHODS_NSURL(AFSecurityDigestibleChunksProvider|STSiriMessage|AFBundleResourceSupport|AMOSExtensions)
+ __OBJC_$_INSTANCE_VARIABLES_AFLocalTurnStatusService
+ __OBJC_$_PROP_LIST_AFLocalTurnStatusService
+ __OBJC_$_PROP_LIST_AFPreferences
+ __OBJC_$_PROP_LIST_NSArray_$_AFSecurityDigestibleChunksProvider
+ __OBJC_$_PROP_LIST_NSDate_$_AFSecurityDigestibleChunksProvider
+ __OBJC_$_PROP_LIST_NSDictionary_$_AFSecurityDigestibleChunksProvider
+ __OBJC_$_PROP_LIST_NSString_$_AFSecurityDigestibleChunksProvider
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_AFLocalTurnStatusServiceInterface
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_AFPreferencesInternalProviding
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_AFPreferencesProviding
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SCDAStandbyListening
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AFLocalTurnStatusServiceInterface
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AFPreferencesInternalProviding
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AFPreferencesProviding
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SCDAStandbyListening
+ __OBJC_$_PROTOCOL_REFS_AFPreferencesInternalProviding
+ __OBJC_$_PROTOCOL_REFS_AFPreferencesProviding
+ __OBJC_$_PROTOCOL_REFS_SCDAStandbyListening
+ __OBJC_CATEGORY_PROTOCOLS_$_NSArray_$_AFSecurityDigestibleChunksProvider
+ __OBJC_CATEGORY_PROTOCOLS_$_NSDate_$_AFSecurityDigestibleChunksProvider
+ __OBJC_CATEGORY_PROTOCOLS_$_NSDictionary_$_AFSecurityDigestibleChunksProvider
+ __OBJC_CATEGORY_PROTOCOLS_$_NSString_$_AFSecurityDigestibleChunksProvider
+ __OBJC_CLASS_PROTOCOLS_$_AFClockAlarmSnapshot(AFClockAlarmSnapshotMutability|Utility|ShortDescription|ContextSnapshot)
+ __OBJC_CLASS_PROTOCOLS_$_AFClockTimer(AFClockTimerMutability|ClockItem)
+ __OBJC_CLASS_PROTOCOLS_$_AFClockTimerSnapshot(AFClockTimerSnapshotMutability|Utility|ShortDescription|ContextSnapshot)
+ __OBJC_CLASS_PROTOCOLS_$_AFLocationSnapshot(AFLocationSnapshotMutability|Ace|ShortDescription|ContextSnapshot)
+ __OBJC_CLASS_PROTOCOLS_$_AFPreferences
+ __OBJC_CLASS_PROTOCOLS_$_AceObject(AFSecurityDigestibleChunksProvider|AssistantAdditions|AnalyticsContextVending)
+ __OBJC_CLASS_PROTOCOLS_$_NSNull(AFSecurityDigestibleChunksProvider|AFBundleResourceSupport)
+ __OBJC_CLASS_PROTOCOLS_$_NSURL(AFSecurityDigestibleChunksProvider|STSiriMessage|AFBundleResourceSupport|AMOSExtensions)
+ __OBJC_CLASS_RO_$_AFLocalTurnStatusService
+ __OBJC_LABEL_PROTOCOL_$_AFLocalTurnStatusServiceInterface
+ __OBJC_LABEL_PROTOCOL_$_AFPreferencesInternalProviding
+ __OBJC_LABEL_PROTOCOL_$_AFPreferencesProviding
+ __OBJC_LABEL_PROTOCOL_$_SCDAStandbyListening
+ __OBJC_METACLASS_RO_$_AFLocalTurnStatusService
+ __OBJC_PROTOCOL_$_AFLocalTurnStatusServiceInterface
+ __OBJC_PROTOCOL_$_AFPreferencesInternalProviding
+ __OBJC_PROTOCOL_$_AFPreferencesProviding
+ __OBJC_PROTOCOL_$_SCDAStandbyListening
+ __OBJC_PROTOCOL_REFERENCE_$_AFLocalTurnStatusServiceInterface
+ ___118-[AFDeviceContextConnection donateSerializedContextMapByPrivacyClass:withMetadataMap:forType:pushToRemote:completion:]_block_invoke_2
+ ___294-[AFCompanionDeviceInfo initWithAssistantID:speechID:idsIdentifier:productPrefix:aceHost:syncMetadata:syncMetadataCapability:peerToPeerHandoffCapability:muxSupportCapability:meDevice:siriLanguage:companionName:buildVersion:linwoodEnabled:linwoodCapableDevice:ifpCapableDevice:siriAvailability:]_block_invoke
+ ___35-[AFConnection scdaStandbyDidBegin]_block_invoke
+ ___39-[AFConnection scdaStandbyDidEndAsWon:]_block_invoke
+ ___40-[AFConnection setCarOwnsCommunication:]_block_invoke
+ ___403-[AFClientConfiguration initWithAccessibilityState:deviceRingerSwitchState:isDeviceInCarDNDMode:isDeviceInStarkMode:supportsCarPlayVehicleData:isDeviceWatchAuthenticated:areAnnouncementRequestsPermittedByPresentationWhileActive:outputVolume:tapToSiriAudioPlaybackRequest:twoShotAudioPlaybackRequest:deviceSetupFlowBeginDate:deviceSetupFlowEndDate:carOwnsMainAudio:isEyesFreeDevice:carOwnsCommunication:]_block_invoke
+ ___41-[AFSiriAvailability initWithDictionary:]_block_invoke
+ ___48-[AFDeviceContextMetadata initWithBackingStore:]_block_invoke
+ ___51-[AFLocalTurnStatusService currentLocalTurnStatus:]_block_invoke
+ ___51-[AFLocalTurnStatusService currentLocalTurnStatus:]_block_invoke_2
+ ___52-[AFSiriCapabilitiesServiceClient siriAvailability:]_block_invoke
+ ___52-[AFSiriCapabilitiesServiceClient siriAvailability:]_block_invoke_2
+ ___55-[AFSiriCapabilitiesServiceClient siriAvailabilitySync]_block_invoke
+ ___55-[AFSiriCapabilitiesServiceClient siriAvailabilitySync]_block_invoke_2
+ ___56-[AFPreferences fetchUseWithSiriStateForApp:completion:]_block_invoke
+ ___56-[AFSettingsConnection isLinwoodEnabledOnAnyHomeDevice:]_block_invoke
+ ___56-[AFSettingsConnection isLinwoodEnabledOnAnyHomeDevice:]_block_invoke_2
+ ___58-[AFSiriTaskmaster handleSiriTaskUsageResult:fromRequest:]_block_invoke
+ ___61-[AFMultiUserConnection isRecognizeMyVoiceEnabledForAnyUser:]_block_invoke
+ ___61-[AFMultiUserConnection isRecognizeMyVoiceEnabledForAnyUser:]_block_invoke_2
+ ___62-[AFSettingsConnection armAnnounceOverrideFollowUpText:reply:]_block_invoke
+ ___62-[AFSettingsConnection forceWeeklyCloudKitSyncWithCompletion:]_block_invoke
+ ___66-[AFSpeechConnectionRequestContext initWithRequestId:inputOrigin:]_block_invoke
+ ___68-[AFDeviceContextConnection _fetchLocalDeviceContextWithCompletion:]_block_invoke_2
+ ___73-[AFConnectionClientServiceDelegate notifyAppLaunchWillBePresentedToUser]_block_invoke
+ ___74-[AFSettingsConnection fetchCompanionSiriAvailabilityForSetup:completion:]_block_invoke
+ ___74-[AFSettingsConnection fetchCompanionSiriAvailabilityForSetup:completion:]_block_invoke_2
+ ___80-[AFSiriAnnounceWorkoutVoiceFeedbackRequest performRequestWithResultCompletion:]_block_invoke
+ ___96-[AFSettingsConnection(Internal) _syncDataWithAnchorKeys:forceReset:reason:completionWithError:]_block_invoke
+ ___AFIsHomePod_block_invoke
+ ___AFIsJ265_block_invoke
+ ___AFIsSiriAvailabilityFrameworkLoaded_block_invoke
+ ___AFSettingsServiceXPCInterface_block_invoke
+ ___AFSiriActivationOdeonProxyVoiceTrigger_block_invoke
+ ___AFSiriWorkoutVoiceFeedbackResultGetFromName_block_invoke
+ ___AFUseWithSiriAvailableForApp_block_invoke
+ ___AFVisualIntelligenceCameraRestricted_block_invoke
+ ___IntentsLibrary_block_invoke
+ ___TCCLibrary_block_invoke
+ ____AFMigratedPreferencesQueue_block_invoke
+ ____AFPreferencesMigrateToPublicDomainIfNeeded_block_invoke
+ ____AFPreferencesObserveLanguageChanges_block_invoke
+ ____AFPreferencesObserveLanguageChanges_block_invoke_2
+ ____AFPreferencesSyncMigratedDefaultsToPublicDomain_block_invoke
+ ____AFRemotePeerAllowedCommands_block_invoke
+ ____AFRemotePeerRefusedGroups_block_invoke
+ ____AFSetAudioSessionActiveResultCreateDeallocated_block_invoke
+ ___block_descriptor_119_e8_32s40s48s56s64s72s80s88s96s104s_e41_v16?0"<AFCompanionDeviceInfoMutating>"8ls32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8s104l8
+ ___block_descriptor_32_e18_"NSString"16?08l
+ ___block_descriptor_32_e8_16?0Q8l
+ ___block_descriptor_40_e8_32bs_e21_v24?0Q8"NSString"16ls32l8
+ ___block_descriptor_40_e8_32r_e28_v16?0"AFSiriAvailability"8lr32l8
+ ___block_descriptor_40_e8_32s_e25_v32?0"NSString"8Q16^B24ls32l8
+ ___block_descriptor_40_e8_32s_e45_"NSNumber"24?0"NSDictionary"8"NSString"16ls32l8
+ ___block_descriptor_48_e8_32bs40r_e28_v16?0"AFSiriAvailability"8ls32l8r40l8
+ ___block_descriptor_48_e8_32bs40w_e5_v8?0lw40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e20_v20?0B8"NSError"12ls40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e29_v24?0"NSArray"8"NSError"16ls32l8s40l8
+ ___block_descriptor_48_e8_32s40s_e52_v16?0"<AFSpeechConnectionRequestContextMutating>"8ls32l8s40l8
+ ___block_descriptor_48_e8_32w_e17_v16?0"NSError"8lw32l8
+ ___block_descriptor_56_e8_32s40r48r_e40_v24?0"AFSiriAvailability"8"NSError"16lr40l8r48l8s32l8
+ ___block_descriptor_56_e8_32s40r48w_e25_v16?0"AFDeviceContext"8lw48l8r40l8s32l8
+ ___block_descriptor_56_e8_32s40s48r_e25_v32?0"NSNumber"8Q16^B24ls32l8r48l8s40l8
+ ___block_descriptor_56_e8_32s40s48r_e31_v16?0"NSXPCListenerEndpoint"8ls32l8r48l8s40l8
+ ___block_descriptor_64_e8_32bs40r48r56r_e8_v16?0q8ls32l8r40l8r48l8r56l8
+ ___block_descriptor_90_e8_32s40s48s56s64bs_e33_v16?0"AceObject<SAAceCommand>"8ls32l8s64l8s40l8s48l8s56l8
+ ___block_descriptor_92_e8_32s40s48s56s64s_e41_v16?0"<AFClientConfigurationMutating>"8ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_98_e8_32s40s48s56s64s72bs_e5_v8?0ls32l8s72l8s40l8s48l8s56l8s64l8
+ ___copy_constructor_8_8_s0_s8_s16_s24
+ ___initAWAttentionAwarenessConfiguration_block_invoke
+ ___initLSBundleProxy_block_invoke
+ ___initLSSystemApplicationType_block_invoke
+ ___initkTCCInfoGranted_block_invoke
+ ___initkTCCInfoService_block_invoke
+ ___initkTCCServiceSiri_block_invoke
+ ___move_assignment_8_8_s0_s8_s16_s24
+ __tlv_bootstrap
+ _classAWAttentionAwarenessConfiguration
+ _classLSBundleProxy
+ _constantLSSystemApplicationType
+ _constantkTCCInfoGranted
+ _constantkTCCInfoService
+ _constantkTCCServiceSiri
+ _dispatch_get_specific
+ _dispatch_queue_set_specific
+ _getAWAttentionAwarenessConfigurationClass
+ _getLSBundleProxyClass
+ _getLSSystemApplicationType
+ _getkTCCInfoGranted
+ _getkTCCInfoService
+ _getkTCCServiceSiri
+ _initAWAttentionAwarenessConfiguration
+ _initAWAttentionAwarenessConfiguration.sOnce
+ _initLSBundleProxy
+ _initLSBundleProxy.sOnce
+ _initLSSystemApplicationType
+ _initLSSystemApplicationType.sOnce
+ _initTCCAccessCopyInformationForBundle
+ _initTCCAccessSetForBundle
+ _initkTCCInfoGranted
+ _initkTCCInfoGranted.sOnce
+ _initkTCCInfoService
+ _initkTCCInfoService.sOnce
+ _initkTCCServiceSiri
+ _initkTCCServiceSiri.sOnce
+ _kAFAppleIntelligenceFallbackEnabledKey
+ _kAFDictationSLSEnabledKey
+ _kAFDictationSLSLanguagesEnabledKey
+ _kAFDisplayedLowStorageNotificationStatus
+ _kAFLinwoodEnabledMeDeviceKey
+ _kAFLocalTurnStatusServiceEntitlement
+ _kAFLocalTurnStatusServiceErrorDomain
+ _kAFLocalTurnStatusServiceMachServiceName
+ _kAFMessageWithoutConfirmationHomeKey
+ _kAFOfflineDictationStatusKey
+ _kAFPersonalContentSettingChangedDarwinNotification
+ _kAFPublicPreferencesMigratedKey
+ _kAFRemotePeerDeliveredCommandKey
+ _kAFRemotePeerDeliveredCommandValue
+ _kAFSiriTVPersonalContentSettingKey
+ _kAssistantPublicPreferenceDomain
+ _kTCCInfoGrantedFunction
+ _kTCCInfoServiceFunction
+ _kTCCServiceSiriFunction
+ _objc_setProperty_atomic_copy
+ _sAFDaemonIsExitingCleanly
+ _sAFPendingDictationContinuationDrainedHandler
+ _sFeatureGateOverrideForTesting
+ _sLanguageBackedUpReaderForTesting
+ _sLanguageBackedUpSynchronizerForTesting
+ _sLanguageCacheDidComputeHookForTesting
+ _sLanguageCachePublished
+ _sLanguageCaches
+ _sLanguageIsInternalInstallOverrideForTesting
+ _sLanguageObserverRegistrationAttemptsForTesting
+ _sSupportedLanguagesGeneration
+ _sSupportedLanguagesGeneration_block_invoke.token
+ _sSupportedLanguagesLock
+ _s_deliveryTimeoutOverride
+ _softLinkTCCAccessCopyInformationForBundle
+ _softLinkTCCAccessSetForBundle
- +[AFFeatureFlags(SWEFeatureFlags) isHintsEnabled]
- +[AFSiriAvailability fromDictionary:]
- -[AFClientConfiguration initWithAccessibilityState:deviceRingerSwitchState:isDeviceInCarDNDMode:isDeviceInStarkMode:supportsCarPlayVehicleData:isDeviceWatchAuthenticated:areAnnouncementRequestsPermittedByPresentationWhileActive:outputVolume:tapToSiriAudioPlaybackRequest:twoShotAudioPlaybackRequest:deviceSetupFlowBeginDate:deviceSetupFlowEndDate:carOwnsMainAudio:isEyesFreeDevice:]
- -[AFCompanionDeviceInfo initWithAssistantID:speechID:idsIdentifier:productPrefix:aceHost:syncMetadata:syncMetadataCapability:peerToPeerHandoffCapability:muxSupportCapability:meDevice:siriLanguage:companionName:]
- -[AFConnectionEntitlementCache cacheEntitlement:forPID:bundleID:]
- -[AFConnectionEntitlementCache hasEntitlement:forPID:]
- -[AFPluginManager _registerBundle:]
- -[AFSpeechConnectionRequestContext initWithRequestId:]
- GCC_except_table10148
- GCC_except_table10188
- GCC_except_table10219
- GCC_except_table10224
- GCC_except_table10225
- GCC_except_table10229
- GCC_except_table10418
- GCC_except_table10589
- GCC_except_table10618
- GCC_except_table10715
- GCC_except_table10719
- GCC_except_table10723
- GCC_except_table10752
- GCC_except_table1103
- GCC_except_table11106
- GCC_except_table11108
- GCC_except_table11111
- GCC_except_table11120
- GCC_except_table11181
- GCC_except_table11202
- GCC_except_table11227
- GCC_except_table11233
- GCC_except_table11377
- GCC_except_table11381
- GCC_except_table11383
- GCC_except_table11386
- GCC_except_table11392
- GCC_except_table11396
- GCC_except_table11402
- GCC_except_table11606
- GCC_except_table1169
- GCC_except_table1175
- GCC_except_table11930
- GCC_except_table12064
- GCC_except_table12067
- GCC_except_table12069
- GCC_except_table1468
- GCC_except_table1481
- GCC_except_table1485
- GCC_except_table1497
- GCC_except_table1501
- GCC_except_table1606
- GCC_except_table1608
- GCC_except_table1680
- GCC_except_table1724
- GCC_except_table2086
- GCC_except_table2093
- GCC_except_table2099
- GCC_except_table2101
- GCC_except_table2103
- GCC_except_table2148
- GCC_except_table2150
- GCC_except_table2156
- GCC_except_table2162
- GCC_except_table2166
- GCC_except_table2170
- GCC_except_table2173
- GCC_except_table2175
- GCC_except_table2180
- GCC_except_table2182
- GCC_except_table2187
- GCC_except_table2199
- GCC_except_table2202
- GCC_except_table2216
- GCC_except_table2218
- GCC_except_table2220
- GCC_except_table2222
- GCC_except_table2224
- GCC_except_table2226
- GCC_except_table2228
- GCC_except_table2273
- GCC_except_table2299
- GCC_except_table231
- GCC_except_table237
- GCC_except_table2389
- GCC_except_table243
- GCC_except_table257
- GCC_except_table2763
- GCC_except_table3051
- GCC_except_table3248
- GCC_except_table3256
- GCC_except_table3314
- GCC_except_table352
- GCC_except_table3691
- GCC_except_table370
- GCC_except_table374
- GCC_except_table3740
- GCC_except_table3746
- GCC_except_table3771
- GCC_except_table3777
- GCC_except_table3987
- GCC_except_table4096
- GCC_except_table4107
- GCC_except_table4140
- GCC_except_table4143
- GCC_except_table4220
- GCC_except_table4224
- GCC_except_table4234
- GCC_except_table4245
- GCC_except_table4258
- GCC_except_table4343
- GCC_except_table4345
- GCC_except_table4369
- GCC_except_table4484
- GCC_except_table4547
- GCC_except_table4550
- GCC_except_table4554
- GCC_except_table4571
- GCC_except_table4585
- GCC_except_table4659
- GCC_except_table4717
- GCC_except_table4743
- GCC_except_table5017
- GCC_except_table5160
- GCC_except_table5173
- GCC_except_table5217
- GCC_except_table5311
- GCC_except_table5419
- GCC_except_table5421
- GCC_except_table5602
- GCC_except_table5639
- GCC_except_table5645
- GCC_except_table5649
- GCC_except_table5669
- GCC_except_table5675
- GCC_except_table5678
- GCC_except_table576
- GCC_except_table6044
- GCC_except_table6158
- GCC_except_table626
- GCC_except_table6412
- GCC_except_table6425
- GCC_except_table6438
- GCC_except_table6445
- GCC_except_table6446
- GCC_except_table6449
- GCC_except_table6455
- GCC_except_table6502
- GCC_except_table6504
- GCC_except_table6506
- GCC_except_table6524
- GCC_except_table6530
- GCC_except_table6573
- GCC_except_table6585
- GCC_except_table6731
- GCC_except_table6817
- GCC_except_table6871
- GCC_except_table7107
- GCC_except_table7110
- GCC_except_table7111
- GCC_except_table7308
- GCC_except_table7367
- GCC_except_table7581
- GCC_except_table7584
- GCC_except_table7596
- GCC_except_table7597
- GCC_except_table7610
- GCC_except_table7611
- GCC_except_table7612
- GCC_except_table7618
- GCC_except_table7656
- GCC_except_table7662
- GCC_except_table7668
- GCC_except_table7736
- GCC_except_table7738
- GCC_except_table7773
- GCC_except_table7776
- GCC_except_table7887
- GCC_except_table7950
- GCC_except_table7952
- GCC_except_table7954
- GCC_except_table7956
- GCC_except_table7970
- GCC_except_table7976
- GCC_except_table8099
- GCC_except_table8103
- GCC_except_table8108
- GCC_except_table827
- GCC_except_table830
- GCC_except_table837
- GCC_except_table8479
- GCC_except_table8494
- GCC_except_table8501
- GCC_except_table8517
- GCC_except_table8584
- GCC_except_table8593
- GCC_except_table8623
- GCC_except_table8661
- GCC_except_table8662
- GCC_except_table8663
- GCC_except_table8688
- GCC_except_table8712
- GCC_except_table9072
- GCC_except_table9077
- GCC_except_table9080
- GCC_except_table9086
- GCC_except_table9089
- GCC_except_table9092
- GCC_except_table9095
- GCC_except_table9266
- GCC_except_table9269
- GCC_except_table9330
- GCC_except_table9338
- GCC_except_table9343
- GCC_except_table9356
- GCC_except_table9516
- GCC_except_table9616
- GCC_except_table968
- GCC_except_table9805
- GCC_except_table9810
- GCC_except_table9940
- _AFIsHorseman.isHorseman
- _AFIsHorseman.onceToken
- _AFIsIPad.isIPad
- _AFLocaleIdentifierSupportsSAE.once
- _AFLocaleIdentifierSupportsSAE.supportedGlobalLocalesWave2
- _AFLocaleIdentifierSupportsSAE.supportedLocales
- _AFPreferencesSupportedDictationLanguages.onceToken
- _AFPreferencesSupportedDictationLanguages.sSupportedDictationLanguages
- _AFPreferencesSupportedDictationLanguagesSet.onceToken
- _AFPreferencesSupportedDictationLanguagesSet.stAllLanguagesSet
- _AFPreferencesSupportedLanguages.onceToken
- _AFPreferencesSupportedLanguages.stAllLanguageCodes
- _AFProcessGetInstanceUUID.instanceUUID
- _AVAudioSessionFunction
- _AVFAudioLibrary.frameworkLibrary
- _OBJC_IVAR_$_AFConnectionEntitlementCache._bundleIDToPIDMap
- __AFPreferencesDictationLanguagePrefixes.onceToken
- __AFPreferencesDictationLanguagePrefixes.sLanguagePrefixes
- __OBJC_$_CATEGORY_AceObject_$_AssistantAdditions
- __OBJC_$_CATEGORY_NSArray_$_AFCollectionUtilities
- __OBJC_$_CATEGORY_NSDate_$_AssistantAdditions
- __OBJC_$_CATEGORY_NSDictionary_$_AFCollectionUtilities
- __OBJC_$_CATEGORY_NSNull_$_AFBundleResourceSupport
- __OBJC_$_CATEGORY_NSString_$_AFPreferences
- __OBJC_$_CATEGORY_NSURL_$_AFBundleResourceSupport
- __OBJC_$_CLASS_METHODS_AFVoiceInfo(AFLocalizationAdditions|SiriTTSServiceAdditions|VSAdditions)
- __OBJC_$_CLASS_METHODS_NSString(AFPreferences|AssistantServices|AFSecurityDigestibleChunksProvider|AFSiriRequest|ShortDescription)
- __OBJC_$_CLASS_METHODS_NSURL(AFBundleResourceSupport|AMOSExtensions|AFSecurityDigestibleChunksProvider|STSiriMessage)
- __OBJC_$_INSTANCE_METHODS_AFClockAlarmSnapshot(Utility|AFClockAlarmSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_$_INSTANCE_METHODS_AFClockTimer(ClockItem|AFClockTimerMutability)
- __OBJC_$_INSTANCE_METHODS_AFClockTimerSnapshot(Utility|AFClockTimerSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_$_INSTANCE_METHODS_AFCompanionDeviceInfo(AFCompanionDeviceInfoMutability)
- __OBJC_$_INSTANCE_METHODS_AFLocationSnapshot(Ace|AFLocationSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_$_INSTANCE_METHODS_AFVoiceInfo(AFLocalizationAdditions|SiriTTSServiceAdditions|VSAdditions)
- __OBJC_$_INSTANCE_METHODS_AceObject(AssistantAdditions|AFSecurityDigestibleChunksProvider|AnalyticsContextVending)
- __OBJC_$_INSTANCE_METHODS_NSArray(AFCollectionUtilities|AFSecurityDigestibleChunksProvider)
- __OBJC_$_INSTANCE_METHODS_NSDate(AssistantAdditions|AFSecurityDigestibleChunksProvider)
- __OBJC_$_INSTANCE_METHODS_NSDictionary(AFCollectionUtilities|AFSecurityDigestibleChunksProvider)
- __OBJC_$_INSTANCE_METHODS_NSNull(AFBundleResourceSupport|AFSecurityDigestibleChunksProvider)
- __OBJC_$_INSTANCE_METHODS_NSString(AFPreferences|AssistantServices|AFSecurityDigestibleChunksProvider|AFSiriRequest|ShortDescription)
- __OBJC_$_INSTANCE_METHODS_NSURL(AFBundleResourceSupport|AMOSExtensions|AFSecurityDigestibleChunksProvider|STSiriMessage)
- __OBJC_CLASS_PROTOCOLS_$_AFClockAlarmSnapshot(Utility|AFClockAlarmSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_CLASS_PROTOCOLS_$_AFClockTimer(ClockItem|AFClockTimerMutability)
- __OBJC_CLASS_PROTOCOLS_$_AFClockTimerSnapshot(Utility|AFClockTimerSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_CLASS_PROTOCOLS_$_AFLocationSnapshot(Ace|AFLocationSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_CLASS_PROTOCOLS_$_AceObject(AssistantAdditions|AFSecurityDigestibleChunksProvider|AnalyticsContextVending)
- __OBJC_CLASS_PROTOCOLS_$_NSArray(AFCollectionUtilities|AFSecurityDigestibleChunksProvider)
- __OBJC_CLASS_PROTOCOLS_$_NSDate(AssistantAdditions|AFSecurityDigestibleChunksProvider)
- __OBJC_CLASS_PROTOCOLS_$_NSDictionary(AFCollectionUtilities|AFSecurityDigestibleChunksProvider)
- __OBJC_CLASS_PROTOCOLS_$_NSNull(AFBundleResourceSupport|AFSecurityDigestibleChunksProvider)
- __OBJC_CLASS_PROTOCOLS_$_NSString(AFPreferences|AssistantServices|AFSecurityDigestibleChunksProvider|AFSiriRequest|ShortDescription)
- __OBJC_CLASS_PROTOCOLS_$_NSURL(AFBundleResourceSupport|AMOSExtensions|AFSecurityDigestibleChunksProvider|STSiriMessage)
- ___211-[AFCompanionDeviceInfo initWithAssistantID:speechID:idsIdentifier:productPrefix:aceHost:syncMetadata:syncMetadataCapability:peerToPeerHandoffCapability:muxSupportCapability:meDevice:siriLanguage:companionName:]_block_invoke
- ___28-[AFSiriTaskExecution start]_block_invoke_3
- ___382-[AFClientConfiguration initWithAccessibilityState:deviceRingerSwitchState:isDeviceInCarDNDMode:isDeviceInStarkMode:supportsCarPlayVehicleData:isDeviceWatchAuthenticated:areAnnouncementRequestsPermittedByPresentationWhileActive:outputVolume:tapToSiriAudioPlaybackRequest:twoShotAudioPlaybackRequest:deviceSetupFlowBeginDate:deviceSetupFlowEndDate:carOwnsMainAudio:isEyesFreeDevice:]_block_invoke
- ___54-[AFSpeechConnectionRequestContext initWithRequestId:]_block_invoke
- ___65+[AFFeatureFlags(SWEFeatureFlags) isSiriUODAvailableForLanguage:]_block_invoke
- ___82-[AFDictationConnection forcedOfflineDictationIsAvailableForLanguage:synchronous:]_block_invoke_2
- ___83+[SASSpeechPartialResult(AFSpeechTokenAdditions) createUsingPhrases:andUtterances:]_block_invoke
- ___AFIsHorseman_block_invoke
- ___AFLocaleIdentifierSupportsSAE_block_invoke
- ___block_descriptor_100_e8_32s40s48s56s64s72s80s88s_e41_v16?0"<AFCompanionDeviceInfoMutating>"8ls32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8
- ___block_descriptor_32_e25_v32?0"NSString"8Q16^B24l
- ___block_descriptor_40_e8_32s_e52_v16?0"<AFSpeechConnectionRequestContextMutating>"8ls32l8
- ___block_descriptor_48_e8_32bs40w_e25_v16?0"AFDeviceContext"8lw40l8s32l8
- ___block_descriptor_48_e8_32bs40w_e5_v8?0ls32l8w40l8
- ___block_descriptor_48_e8_32r40r_e15_v32?08Q16^B24lr32l8r40l8
- ___block_descriptor_48_e8_32s40bs_e20_v20?0B8"NSError"12ls32l8s40l8
- ___block_descriptor_48_e8_32s40s_e25_v32?0"NSNumber"8Q16^B24ls32l8s40l8
- ___block_descriptor_56_e8_32s40s48r_e31_v16?0"NSXPCListenerEndpoint"8lr48l8s32l8s40l8
- ___block_descriptor_82_e8_32s40s48s56bs_e33_v16?0"AceObject<SAAceCommand>"8ls32l8s56l8s40l8s48l8
- ___block_descriptor_90_e8_32s40s48s56s64bs_e5_v8?0ls32l8s64l8s40l8s48l8s56l8
- ___block_descriptor_91_e8_32s40s48s56s64s_e41_v16?0"<AFClientConfigurationMutating>"8ls32l8s40l8s48l8s56l8s64l8
- ___initAVAudioSession_block_invoke
- _classAVAudioSession
- _getAVAudioSessionClass
- _initAVAudioSession
- _initAVAudioSession.sOnce
- _isSiriUODAvailableForLanguage:.bottomLocales
- _isSiriUODAvailableForLanguage:.once
- _isSiriUODAvailableForLanguage:.top13Locales
- _uuid_clear
- _xpc_get_instance
CStrings:
+ "$class"
+ "$group"
+ "%@ (%@)"
+ "%@ {accessibilityState = %@, deviceRingerSwitchState = %@, isDeviceInCarDNDMode = %@, isDeviceInStarkMode = %@, supportsCarPlayVehicleData = %@, isDeviceWatchAuthenticated = %@, areAnnouncementRequestsPermittedByPresentationWhileActive = %@, outputVolume = %f, tapToSiriAudioPlaybackRequest = %@, twoShotAudioPlaybackRequest = %@, deviceSetupFlowBeginDate = %@, deviceSetupFlowEndDate = %@, carOwnsMainAudio = %@, isEyesFreeDevice = %@, carOwnsCommunication = %@}"
+ "%@ {assistantID = %@, speechID = %@, idsIdentifier = %@, productPrefix = %@, aceHost = %@, syncMetadata = %@, syncMetadataCapability = %@, peerToPeerHandoffCapability = %@, muxSupportCapability = %@, meDevice = %@, siriLanguage = %@, companionName = %@, buildVersion = %@, linwoodEnabled = %@, linwoodCapableDevice = %@, ifpCapableDevice = %@, siriAvailability = %@}"
+ "%@ {requestId = %@, inputOrigin = %@}"
+ "%s #Montara restrictions in China, mdm: false, AFMontaraRestricted: false."
+ "%s #SiriAvailability fetching Siri availability for setup with the companion's: %{public}@"
+ "%s #SiriAvailability ignored %lu wrong-typed value(s): %{public}@"
+ "%s %p Ignored because generation %lu is not the current one (%lu)."
+ "%s %p No offline dictation status; reporting unavailable, will retry"
+ "%s %p entering routing standby - suppressing interstitials"
+ "%s %p generation = %lu"
+ "%s %p ignoring %{public}@ during dealloc"
+ "%s %p leaving routing standby (didWin = %d)"
+ "%s %p not creating a connection during dealloc"
+ "%s %p skipping interstitials while in routing standby (reason = %{public}@)"
+ "%s %{public}lu of %{public}lu server utterances have interpretation indices that do not fit the %{public}lu phrases; they are left out"
+ "%s %{public}s has no class %{public}s"
+ "%s +provider called on %@ but the shared instance is a %@"
+ "%s 24-hour time: %d (speaker %@, owner %@)"
+ "%s Asked to set nil iCloudAltDSID for personal content setting"
+ "%s Called back while loading bundles from \"%@\"; no bundles are available yet"
+ "%s Could not load %{public}s for %{public}s: %{public}s"
+ "%s Delivery of %@ timed out after %{public}.2f seconds"
+ "%s Dropping punchout outcome: result=%@ has description %@, request=%@ has name %@"
+ "%s Enumerating apps with an Intents extension to resolve %@"
+ "%s Enumeration returned %lu apps while resolving %@"
+ "%s Error in isRecognizeMyVoiceEnabledForAnyUser:%@"
+ "%s Ignoring an utterance that is not an AFSpeechUtterance"
+ "%s Ignoring phrases that are not an array of AFSpeechPhrase"
+ "%s Ignoring utterance interpretationIndices that are not an array"
+ "%s Ignoring utterance interpretationIndices with a non-number index"
+ "%s Ignoring utterance whose interpretation index %{public}lu at phrase %{public}lu is past its %{public}lu interpretations"
+ "%s Ignoring utterance whose interpretation indices are not an array"
+ "%s Ignoring utterance whose phrase %{public}lu has interpretations that are not an array of AFSpeechInterpretation"
+ "%s Ignoring utterance whose selected interpretation at phrase %{public}lu has tokens that are not an array of AFSpeechToken"
+ "%s Ignoring utterance with %{public}lu interpretation indices for %{public}lu phrases"
+ "%s Ignoring utterance with a non-number interpretation index"
+ "%s Ignoring utterances that are not an array of AFSpeechUtterance"
+ "%s Is Medoc Supported? %d"
+ "%s No bundle for %@, cannot set Use with Siri"
+ "%s No bundle for %@, reporting Use with Siri as off"
+ "%s No delegate on %@; punchout outcome %@ is being discarded"
+ "%s No plugin bundles at path \"%@\":%@"
+ "%s No readable AFSiriAvailability in this process; the Device Configuration Visual Intelligence restriction is not applied here. Enforcing it requires read access to com.apple.assistant.backedup."
+ "%s Not treating %{public}@ as an Apple client: code sign status 0x%x is not a valid platform binary, or the identifier does not start with com.apple."
+ "%s Overriding SAE as supported as Linwood is supported"
+ "%s Pending dictation request was refused; there is nothing to continue"
+ "%s Requested nil iCloudAltDSID for personal content setting"
+ "%s Siri plugin %@ has a non-array %@ entry, ignoring it"
+ "%s Siri plugin %@ has a non-string %@ identifier, ignoring it"
+ "%s TCC rejected the Use with Siri write for %@"
+ "%s The requestId=%@ is malformed, unable to log ServerExecutionValuesReported"
+ "%s Use with Siri %@ for %@"
+ "%s Use with Siri available for %@"
+ "%s Use with Siri unavailable for %@: Siri is disabled"
+ "%s Use with Siri unavailable for %@: could not enumerate apps with an Intents extension: %@"
+ "%s Use with Siri unavailable for %@: language %@ not supported (%@)"
+ "%s Use with Siri unavailable for %@: no SiriKit Intents extension among %lu candidates"
+ "%s Use with Siri unavailable for %@: the Intents app enumeration is unavailable"
+ "%s [rdar://178756283] AFConnection receive SAUIAddViews aceId=%@ views.count=%lu isInterstitial=%d"
+ "%s [rdar://178756283] AFConnection receive SAUIStreamChunk streamId=%@ streamStage=%@ aceId=%@ commands=%@"
+ "%s _AFPreferencesAnnouncementPlatformOverride: platform=%ld, isValidAndSpecified=%d"
+ "%s isMediaEntitySyncDisabled=true because Siri/disable_media_entity_sync FF is on"
+ "%s isMedocSupported = %d, deviceSupportsGenerativeModelSystems = %d, linwoodSupported = %d, isNLRouterFeatureEnabled = %d, deviceSupportsSAEByDeviceCapabilityAndFeatureFlags = %d"
+ "%s notifyAppLaunchWillBePresentedToUser: {_uufrID: %llu, _uufrIntervalEnded: %d}"
+ "%s passed invalid property list (%{public}@ %ld at %{public}@, %{public}@ with %lu keys): %{private}@"
+ "%s returning nil; passed invalid property list (%{public}@ %ld at %{public}@, %{public}@ with %lu keys): %{private}@"
+ "%s returning nil; unable to create associated data store from property list"
+ "%s siriAIEnabled=%{BOOL}d siriAIEverAvailable=%{BOOL}d optInStatusVersionMissing=%{BOOL}d → %{BOOL}d"
+ "%s utterance has %{public}lu interpretationIndices for %{public}lu phrases"
+ "%s utterance interpretationIndex (%{public}lu) is out of range of %{public}lu interpretations"
+ "%s visualIntelligenceRestricted = %d (no readable AFSiriAvailability, local policy only)"
+ "(dictionary) (%@)"
+ "(elided: not on the taskmaster queue)"
+ "(none)"
+ "+[AFCarPlayAnnouncementRequestCapabilityProvider provider]"
+ "+[AFHeadphonesAnnouncementRequestCapabilityProvider provider]"
+ "+[AFSiriAvailability fromPreferences]"
+ "+[AFSpeechRecognition tokenListFromUtterance:phrases:]"
+ "+[AFVoiceInfo(AFLocalizationAdditions) _allVoicesForSiriSessionLanguage:includeGatedVoices:]"
+ ", isReplyToSiriPrompt = %d"
+ ", myriadElectionIdentity = %@"
+ "-[AFConnection _connection]"
+ "-[AFConnection _endUsefulUserFacingResultsIntervalIfNeeded]"
+ "-[AFConnection _rejectsCallDuringDealloc:]"
+ "-[AFConnection acquireAudioSessionWithContext:completion:]_block_invoke_2"
+ "-[AFConnection notifyAppLaunchWillBePresentedToUser]"
+ "-[AFConnection scdaStandbyDidBegin]_block_invoke"
+ "-[AFConnection scdaStandbyDidEndAsWon:]_block_invoke"
+ "-[AFConnection siriDidBecomeEffectivelyActive]"
+ "-[AFConnection siriDidBecomeEffectivelyInactive]"
+ "-[AFConnection startRecordingAndGetContinueBlockForPendingSpeechRequestWithOptions:]_block_invoke_3"
+ "-[AFDeviceContextConnection _endUpdateLocalDeviceContextForGeneration:]"
+ "-[AFDeviceContextConnection _fetchLocalDeviceContextWithCompletion:]_block_invoke_2"
+ "-[AFDictationConnection forcedOfflineDictationIsAvailableForLanguage:synchronous:]"
+ "-[AFLocalization _loadInfoForVoicesWithLanguageCode:includeGatedVoices:]"
+ "-[AFLocalization _voicesFromVoiceMapWithLanguage:includeGatedVoices:]"
+ "-[AFMultiUserConnection isRecognizeMyVoiceEnabledForAnyUser:]"
+ "-[AFMultiUserConnection isRecognizeMyVoiceEnabledForAnyUser:]_block_invoke_2"
+ "-[AFPluginManager _loadBundlesIntoDomainKeyDictionary:]"
+ "-[AFPluginManager _registerBundle:inDomainKeyDictionary:]"
+ "-[AFSUPFunctionProvider _currentTime:]"
+ "-[AFSettingsConnection armAnnounceOverrideFollowUpText:reply:]_block_invoke"
+ "-[AFSettingsConnection fetchCompanionSiriAvailabilityForSetup:completion:]"
+ "-[AFSettingsConnection fetchCompanionSiriAvailabilityForSetup:completion:]_block_invoke_2"
+ "-[AFSettingsConnection forceWeeklyCloudKitSyncWithCompletion:]_block_invoke"
+ "-[AFSiriAnnounceWorkoutVoiceFeedbackRequest performRequestWithResultCompletion:]"
+ "-[AFSiriAvailability initWithDictionary:]"
+ "-[AFSiriTaskExecution start]_block_invoke_2"
+ "-[AFSiriTaskmaster handleSiriTaskUsageResult:fromRequest:]_block_invoke"
+ "-[AFSpeechRecognition nBestTokenListsFromSausage]"
+ "-[AFSpeechRecognition oneBestTokenList]"
+ "-[AFUserUtterance interpretationOfUtteranceAtIndex:]_block_invoke"
+ "-[SASRecognition(AFSpeechTokenAdditions) af_speechUtterances]"
+ "/System/Library/Frameworks/AVFAudio.framework/AVFAudio"
+ "/System/Library/PrivateFrameworks/AttentionAwareness.framework/AttentionAwareness"
+ "/System/Library/PrivateFrameworks/TCC.framework/TCC"
+ "<%@ aceId=%@>"
+ "<%@: %p; isAvailable: %@; siriLocale: %@; desiredOrchestrationMode: %@; desiredOrchestrationModeIfEnabled: %@; unavailabilityReasons: %@; linwoodEverAvailable: %@; bootUUID: %@; fromCurrentBoot: %@>"
+ "<SAUIAddViews aceId=%@ views.count=%lu>"
+ "@\"NSNumber\"24@?0@\"NSDictionary\"8@\"NSString\"16"
+ "@\"NSString\"16@?0@8"
+ "@16@?0Q8"
+ "AFClientConfiguration::carOwnsCommunication"
+ "AFCompanionDeviceInfo::buildVersion"
+ "AFCompanionDeviceInfo::ifpCapableDevice"
+ "AFCompanionDeviceInfo::linwoodCapableDevice"
+ "AFCompanionDeviceInfo::linwoodEnabled"
+ "AFCompanionDeviceInfo::siriAvailability"
+ "AFDaemonWillExitCleanlyNotification"
+ "AFDeviceSupportsMedoc"
+ "AFDictionarySchemaFailingKeyPath"
+ "AFIsAffectedBy2026Incident"
+ "AFLocalTurnStatusServiceErrorDomain"
+ "AFMeDeviceLinwoodEnablementDidChangeNotification"
+ "AFRemotePeerDeliveredCommand"
+ "AFSiriActivationOdeonProxyVoiceTrigger"
+ "AFSiriAvailability {\n  isAvailable: %@\n  siriLocale: %@\n  desiredOrchestrationMode: %@\n  desiredOrchestrationModeIfEnabled: %@\n  unavailabilityReasons: %@\n  linwoodEverAvailable: %@\n  bootUUID: %@\n  fromCurrentBoot: %@\n}"
+ "AFSpeechConnectionRequestContext::inputOrigin"
+ "AFUseWithSiriAvailableForApp"
+ "AFUseWithSiriAvailableForApp_block_invoke"
+ "AFUseWithSiriEnabledForApp"
+ "AFUseWithSiriSetEnabled"
+ "AFUserUtteranceInterpretationIndices"
+ "AFVisualIntelligenceCameraRestricted_block_invoke"
+ "AWAttentionAwarenessConfiguration"
+ "Announcement Platform Override"
+ "AppExclusions"
+ "AppleTV18,1"
+ "Assistant Enabled Before Restriction Version"
+ "AttentionAwarenessLibrary"
+ "Block %@ argument %lu is type '%s'; AFMultiArgumentSafetyBlock dispatches object arguments only."
+ "CompanionLinwoodCapableIgnoringUserSetting"
+ "Device Owner Twenty Four Hour Time Display"
+ "Emergency"
+ "Foundation"
+ "GMSEnabled"
+ "LSBundleProxy"
+ "LSSystemApplicationType"
+ "Linwood Enabled Me Device"
+ "LinwoodChinaMainland"
+ "Message Without Confirmation Home"
+ "NSLocaleLanguageSupport2"
+ "No connection to assistantd"
+ "Odeon Proxy Voice Trigger"
+ "Public Preferences Migrated"
+ "RISESSION_CLIENT_EVENT"
+ "RI_CLIENT_EVENT"
+ "Recognized Speaker Twenty Four Hour Time Display"
+ "Siri Apple TV Personal content setting"
+ "SiriAIDowngradeWithoutDataSharingV3Completed"
+ "Standby"
+ "TCCAccessCopyInformationForBundle"
+ "TCCAccessSetForBundle"
+ "TC_CLIENT_EVENT"
+ "[]"
+ "_AFPreferencesAnnouncementPlatformOverride"
+ "_AFPreferencesSetMessageWithoutConfirmationHomeEnabled"
+ "_AFPreferencesSetSiriPersonalContentSetting"
+ "_AFPreferencesSiriPersonalContentSetting"
+ "_AFPublicPreferencesBoolValueForKey"
+ "_AFSoftLinkOptionalClass"
+ "_applicationProcessIdentifier"
+ "_isReplyToSiriPrompt"
+ "_myriadElectionIdentity"
+ "allow"
+ "allow (logged)"
+ "audioInterrupted"
+ "carOwnsCommunication"
+ "ck_cache_mirrored_tokens"
+ "classAWAttentionAwarenessConfiguration"
+ "com.apple."
+ "com.apple.assistant.preferences.public-domain-migration"
+ "com.apple.assistant.public"
+ "com.apple.assistant.siri_settings_did_change"
+ "com.apple.gms.availability"
+ "com.apple.gms.enhancedSiri.wasEverAvailable"
+ "com.apple.siri.local-turn-status"
+ "com.apple.siri.personalcontent.setting.changed"
+ "continuous_conversation_homepod"
+ "daemonUnavailable"
+ "device_selection_shadow"
+ "disable_ace_sync"
+ "emergency_orchestration_mode"
+ "enablePebbleRecognitionWithVoiceProfile"
+ "granted"
+ "hi-Latn"
+ "homepod_asr_start_on_activation"
+ "homepod_pause_music_on_request"
+ "ifpCapableDevice"
+ "initAWAttentionAwarenessConfiguration_block_invoke"
+ "inopportune"
+ "kTCCInfoGranted"
+ "kTCCInfoService"
+ "kTCCServiceSiri"
+ "linwoodCapableDevice"
+ "linwoodEnabled"
+ "linwood_enabled_for_candidate_homepods"
+ "linwood_enabled_for_homepod_2ndgen"
+ "linwood_modality_connection_skip"
+ "muted"
+ "notificationsDisabled"
+ "odeonProxyVoiceTrigger"
+ "refuse"
+ "revoked"
+ "routeUnavailable"
+ "routing target standby began"
+ "routing target standby ended"
+ "selectsAll"
+ "serializationFailed"
+ "siriAvailability"
+ "siriBusy"
+ "siri_ai_prompt_from_siri_classic"
+ "siri_availability_over_xpc"
+ "siri_capabilities_settle_coalescing_disabled"
+ "timedOut"
+ "v16@?0@\"AFSiriAvailability\"8"
+ "v24@?0@\"AFSiriAvailability\"8@\"NSError\"16"
+ "v24@?0Q8@\"NSString\"16"
+ "\xf0\xf0\xf02"
- "%@ {accessibilityState = %@, deviceRingerSwitchState = %@, isDeviceInCarDNDMode = %@, isDeviceInStarkMode = %@, supportsCarPlayVehicleData = %@, isDeviceWatchAuthenticated = %@, areAnnouncementRequestsPermittedByPresentationWhileActive = %@, outputVolume = %f, tapToSiriAudioPlaybackRequest = %@, twoShotAudioPlaybackRequest = %@, deviceSetupFlowBeginDate = %@, deviceSetupFlowEndDate = %@, carOwnsMainAudio = %@, isEyesFreeDevice = %@}"
- "%@ {assistantID = %@, speechID = %@, idsIdentifier = %@, productPrefix = %@, aceHost = %@, syncMetadata = %@, syncMetadataCapability = %@, peerToPeerHandoffCapability = %@, muxSupportCapability = %@, meDevice = %@, siriLanguage = %@, companionName = %@}"
- "%@ {requestId = %@}"
- "%s Overriding SAE as enabled on device that is otherwise unsupported"
- "%s isMedocSupported = %d, deviceSupportsGenerativeModelSystems = %d, overrideEnabled = %d, isNLRouterFeatureEnabled = %d, deviceSupportsSAEByDeviceCapabilityAndFeatureFlags = %d"
- "%s passed invalid property list (%@): %{public}@"
- "%s returning nil; passed invalid property list (%@): %{public}@"
- "%s returning nil; passed invalid property list (%{public}@): %@"
- "%s returning nil; unable co create associated data store from property list %@"
- "+[AFSiriAvailability fromDictionary:]"
- "+[AFVoiceInfo(AFLocalizationAdditions) allVoicesForSiriSessionLanguage:]"
- "-[AFConnection acquireAudioSessionWithContext:completion:]_block_invoke"
- "-[AFConnection startRecordingAndGetContinueBlockForPendingSpeechRequestWithOptions:]_block_invoke_2"
- "-[AFLocalization _voicesFromVoiceMapWithLanguage:]"
- "-[AFLocalization loadInfoForVoicesWithLanguageCode:]"
- "-[AFPluginManager _registerBundle:]"
- "-[AFSiriAnnounceWorkoutVoiceFeedbackRequest performRequestWithCompletion:]"
- "-[AFSiriTaskExecution start]_block_invoke_3"
- "/System/Library/Frameworks/AVFoundation.framework/Frameworks/AVFAudio.framework/AVFAudio"
- "<%@: %p; isAvailable: %@; siriLocale: %@; desiredOrchestrationMode: %@; desiredOrchestrationModeIfEnabled: %@; unavailabilityReasons: %@; linwoodEverAvailable:%@; bootUUID:%@ fromCurrentBoot:%@>"
- "AFSiriAvailability {\n  isAvailable: %@\n  siriLocale: %@\n  desiredOrchestrationMode: %@\n  desiredOrchestrationModeIfEnabled: %@\n  unavailabilityReasons: %@\n  linwoodEverAvailable:%@  bootUUID: %@\n  fromCurrentBoot: %@\n}"
- "AVFAudioLibrary"
- "classAVAudioSession"
- "hints"
- "initAVAudioSession_block_invoke"
- "latency_response"
- "siriLatencyResponse"
```
