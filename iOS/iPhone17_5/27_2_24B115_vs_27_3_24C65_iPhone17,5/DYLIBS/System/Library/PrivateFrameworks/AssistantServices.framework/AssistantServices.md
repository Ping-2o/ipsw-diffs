## AssistantServices

> `/System/Library/PrivateFrameworks/AssistantServices.framework/AssistantServices`

```diff

-3605.31.1.11.2
-  __TEXT.__text: 0x1a35d8
-  __TEXT.__objc_methlist: 0x1f544
-  __TEXT.__const: 0x3d0
+3610.19.4.11.1
+  __TEXT.__text: 0x1a9808
+  __TEXT.__objc_methlist: 0x1f79c
+  __TEXT.__const: 0x3e0
   __TEXT.__dlopen_cstrs: 0x538
-  __TEXT.__gcc_except_tab: 0x21e0
-  __TEXT.__cstring: 0x3ded9
-  __TEXT.__oslogstring: 0xfd05
+  __TEXT.__gcc_except_tab: 0x2334
+  __TEXT.__cstring: 0x3e891
+  __TEXT.__oslogstring: 0x10709
   __TEXT.__ustring: 0x2ac
-  __TEXT.__unwind_info: 0x82a0
+  __TEXT.__unwind_info: 0x8418
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x87c0
+  __DATA_CONST.__const: 0x88e8
   __DATA_CONST.__objc_classlist: 0xf00
   __DATA_CONST.__objc_catlist: 0x2a8
   __DATA_CONST.__objc_protolist: 0x608
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xc320
+  __DATA_CONST.__objc_selrefs: 0xc4b0
   __DATA_CONST.__objc_protorefs: 0x178
   __DATA_CONST.__objc_superrefs: 0xf18
-  __DATA_CONST.__objc_arraydata: 0x2450
-  __DATA_CONST.__got: 0x1700
-  __AUTH_CONST.__const: 0x3e00
-  __AUTH_CONST.__cfstring: 0x28a40
-  __AUTH_CONST.__objc_const: 0x368c8
+  __DATA_CONST.__objc_arraydata: 0x2308
+  __DATA_CONST.__got: 0x1838
+  __AUTH_CONST.__const: 0x3ee0
+  __AUTH_CONST.__cfstring: 0x28d60
+  __AUTH_CONST.__objc_const: 0x36b48
   __AUTH_CONST.__objc_intobj: 0x2730
   __AUTH_CONST.__objc_dictobj: 0xd20
-  __AUTH_CONST.__objc_arrayobj: 0x5d0
+  __AUTH_CONST.__objc_arrayobj: 0x5b8
   __AUTH_CONST.__objc_doubleobj: 0x40
-  __AUTH_CONST.__auth_got: 0xae0
+  __AUTH_CONST.__auth_got: 0xb00
   __AUTH.__objc_data: 0x84f8
   __AUTH.__data: 0x280
-  __DATA.__objc_ivar: 0x25c8
+  __AUTH.__thread_vars: 0x30
+  __AUTH.__thread_bss: 0x10
+  __DATA.__objc_ivar: 0x2604
   __DATA.__data: 0x4988
-  __DATA.__bss: 0x1480
+  __DATA.__bss: 0x14f0
   __DATA.__common: 0x18
   __DATA_DIRTY.__objc_data: 0x1108
   __DATA_DIRTY.__data: 0x18
-  __DATA_DIRTY.__bss: 0x1c8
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
-  Functions: 12257
-  Symbols:   22458
-  CStrings:  8715
+  Functions: 12375
+  Symbols:   22664
+  CStrings:  8813
 
Symbols:
+ +[AFFeatureFlags(SWEFeatureFlags) emergencyOrchestrationModeEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isDeviceSelectionShadowModeEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isHomePodASRStartOnActivationEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isHomePodPauseMusicOnRequestEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isPebbleFutureLocaleWavesEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isPebbleRecognitionWithVoiceProfileEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) isPebbleVoiceIdMUDownloadEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) linwoodEnabledForCandidateHomePods]
+ +[AFFeatureFlags(SWEFeatureFlags) linwoodEnabledForHomePod2ndGen]
+ +[AFFeatureFlags(SWEFeatureFlags) siriAIPromptFromSiriClassicEnabled]
+ +[AFFeatureFlags(SWEFeatureFlags) visualStandbyEnabled]
+ -[AFClientConfiguration carOwnsCommunication]
+ -[AFClientConfiguration initWithAccessibilityState:deviceRingerSwitchState:isDeviceInCarDNDMode:isDeviceInStarkMode:supportsCarPlayVehicleData:isDeviceWatchAuthenticated:areAnnouncementRequestsPermittedByPresentationWhileActive:outputVolume:tapToSiriAudioPlaybackRequest:twoShotAudioPlaybackRequest:deviceSetupFlowBeginDate:deviceSetupFlowEndDate:carOwnsMainAudio:isEyesFreeDevice:carOwnsCommunication:]
+ -[AFConnection _exchangeInputAudioPowerUpdater:]
+ -[AFConnection _inputAudioPowerUpdaterForPolling]
+ -[AFConnection _rejectsCallDuringDealloc:]
+ -[AFConnection _removeSharedObserverListeners]
+ -[AFConnection setCarOwnsCommunication:]
+ -[AFDeviceContextConnection _endUpdateLocalDeviceContextForGeneration:]
+ -[AFDictationConnection _exchangeInputAudioPowerUpdater:]
+ -[AFDictationConnection _homeAccessoryDictationIsAvailableForLanguage:offlineDictationStatus:]
+ -[AFDictationConnection _inputAudioPowerUpdaterForPolling]
+ -[AFPluginManager _factoryInstanceForPlugin:]
+ -[AFPluginManager _loadBundlesIntoDomainKeyDictionary:]
+ -[AFPluginManager _publishDomainKeyDictionary:]
+ -[AFPluginManager _registerBundle:inDomainKeyDictionary:]
+ -[AFPreferences _AFPublicPreferencesSetValue:forKey:]
+ -[AFPreferences _AFPublicPreferencesValueForKey:]
+ -[AFPreferences getMessageWithoutConfirmationHomeEnabled]
+ -[AFPreferences setMessageWithoutConfirmationHomeEnabled:]
+ -[AFPreferences(Accessibility) companionLinwoodCapableIgnoringUserSetting]
+ -[AFPreferences(Accessibility) setCompanionLinwoodCapableIgnoringUserSetting:]
+ -[AFSettingsConnection fetchCompanionSiriAvailabilityForSetup:completion:]
+ -[AFSiriAvailability isLinwoodCapableIgnoringUserSettingWithCompanionSiriAvailability:]
+ -[AFSpeakableUtteranceParser _currentDateForFunctions]
+ -[AFSpeakableUtteranceParser _setCurrentDateForTesting:]
+ -[AFSpeechConnectionRequestContext initWithRequestId:inputOrigin:]
+ -[AFSpeechConnectionRequestContext inputOrigin]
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
+ -[_AFSpeechConnectionRequestContextMutation getInputOrigin]
+ -[_AFSpeechConnectionRequestContextMutation setInputOrigin:]
+ GCC_except_table10032
+ GCC_except_table10037
+ GCC_except_table10167
+ GCC_except_table10377
+ GCC_except_table10417
+ GCC_except_table10448
+ GCC_except_table10453
+ GCC_except_table10454
+ GCC_except_table10458
+ GCC_except_table10647
+ GCC_except_table10818
+ GCC_except_table10847
+ GCC_except_table10944
+ GCC_except_table10948
+ GCC_except_table10952
+ GCC_except_table10981
+ GCC_except_table1131
+ GCC_except_table11335
+ GCC_except_table11337
+ GCC_except_table11340
+ GCC_except_table11352
+ GCC_except_table11423
+ GCC_except_table11444
+ GCC_except_table11469
+ GCC_except_table11475
+ GCC_except_table11634
+ GCC_except_table11638
+ GCC_except_table11640
+ GCC_except_table11643
+ GCC_except_table11649
+ GCC_except_table11653
+ GCC_except_table11659
+ GCC_except_table11866
+ GCC_except_table1197
+ GCC_except_table1203
+ GCC_except_table12190
+ GCC_except_table12324
+ GCC_except_table12327
+ GCC_except_table12329
+ GCC_except_table1324
+ GCC_except_table1327
+ GCC_except_table1509
+ GCC_except_table1552
+ GCC_except_table1558
+ GCC_except_table1578
+ GCC_except_table1584
+ GCC_except_table1587
+ GCC_except_table1953
+ GCC_except_table2067
+ GCC_except_table2200
+ GCC_except_table2336
+ GCC_except_table2337
+ GCC_except_table2349
+ GCC_except_table2356
+ GCC_except_table2357
+ GCC_except_table2360
+ GCC_except_table2366
+ GCC_except_table2413
+ GCC_except_table2415
+ GCC_except_table2417
+ GCC_except_table2435
+ GCC_except_table2441
+ GCC_except_table2484
+ GCC_except_table2496
+ GCC_except_table2645
+ GCC_except_table265
+ GCC_except_table2734
+ GCC_except_table2788
+ GCC_except_table3025
+ GCC_except_table3028
+ GCC_except_table3029
+ GCC_except_table3229
+ GCC_except_table3288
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
+ GCC_except_table3695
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
+ GCC_except_table5917
+ GCC_except_table603
+ GCC_except_table6282
+ GCC_except_table6289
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
+ GCC_except_table6426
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
+ GCC_except_table7034
+ GCC_except_table7182
+ GCC_except_table7327
+ GCC_except_table7565
+ GCC_except_table7574
+ GCC_except_table7592
+ GCC_except_table7967
+ GCC_except_table7971
+ GCC_except_table8016
+ GCC_except_table8022
+ GCC_except_table8047
+ GCC_except_table8053
+ GCC_except_table8279
+ GCC_except_table8388
+ GCC_except_table8399
+ GCC_except_table8432
+ GCC_except_table8435
+ GCC_except_table8512
+ GCC_except_table8516
+ GCC_except_table8526
+ GCC_except_table8537
+ GCC_except_table8550
+ GCC_except_table858
+ GCC_except_table8635
+ GCC_except_table8637
+ GCC_except_table865
+ GCC_except_table8661
+ GCC_except_table8784
+ GCC_except_table8847
+ GCC_except_table8850
+ GCC_except_table8854
+ GCC_except_table8871
+ GCC_except_table8885
+ GCC_except_table8962
+ GCC_except_table9020
+ GCC_except_table9046
+ GCC_except_table9073
+ GCC_except_table9337
+ GCC_except_table9483
+ GCC_except_table9497
+ GCC_except_table9542
+ GCC_except_table9639
+ GCC_except_table9743
+ GCC_except_table9843
+ GCC_except_table996
+ _AFAttentionAwarenessSupportsFaceDetect
+ _AFCDAFaceDetectionHelper
+ _AFDeviceIsLinwoodCapableWithAsrOnServer
+ _AFDeviceSelectionExcludedHomePod
+ _AFDeviceSelectionParticipating
+ _AFDictionarySchemaFailingKeyPath
+ _AFIsAppleDictationClientSigningIdentity
+ _AFIsHomeAccessory
+ _AFIsHomePod2ndGen
+ _AFIsIPad.isiPad
+ _AFIsLinwoodCandidateHomePod
+ _AFIsLinwoodCandidateHomePodWithoutLinwood
+ _AFIsSiriAvailabilityFrameworkLoaded
+ _AFIsSiriAvailabilityFrameworkLoaded.isLoaded
+ _AFIsSiriAvailabilityFrameworkLoaded.onceToken
+ _AFIsSupportedHomePodForLinwood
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
+ _AFSUPPrefersTwentyFourHourTime
+ _AFSetPendingDictationContinuationDrainedHandlerForTesting
+ _AFSetSiriTaskDeliveryTimeoutForTesting
+ _AFSettingsServiceXPCInterface.__onceToken
+ _AFSettingsServiceXPCInterface.interface
+ _AFSiriTaskmasterQueueKey
+ _AFSpeakableUtteranceParserNestingDepth
+ _AFSpeakableUtteranceParserNestingDepth$tlv$init
+ _AFSpeechRecognitionArrayHash
+ _AFSpeechRecognitionArrayOfClass
+ _AFSpeechTokenArrayOfClass
+ _AFUserUtteranceInterpretationIndices
+ _AFUsesRecognizedSpeakerTwentyFourHourTime
+ _AWAttentionAwarenessConfigurationFunction
+ _AttentionAwarenessLibrary.frameworkLibrary
+ _OBJC_CLASS_$_GMAvailabilityWrapper
+ _OBJC_CLASS_$_SODeviceDescriptor
+ _OBJC_CLASS_$_SOHomePodDescriptor
+ _OBJC_IVAR_$_AFAudioPowerUpdater._providerLock
+ _OBJC_IVAR_$_AFClientConfiguration._carOwnsCommunication
+ _OBJC_IVAR_$_AFConnection._deallocInProgress
+ _OBJC_IVAR_$_AFConnection._inputAudioPowerUpdaterLock
+ _OBJC_IVAR_$_AFDeviceContextConnection._localDeviceContextUpdateGeneration
+ _OBJC_IVAR_$_AFDictationConnection._didLogUnreadableOfflineDictationStatus
+ _OBJC_IVAR_$_AFDictationConnection._inputAudioPowerUpdaterLock
+ _OBJC_IVAR_$_AFPluginManager._bundlesLock
+ _OBJC_IVAR_$_AFPluginManager._factoryInstanceLock
+ _OBJC_IVAR_$_AFSiriTaskExecution._taskDeliveryWatchdogTimer
+ _OBJC_IVAR_$_AFSpeakableUtteranceParser._currentDateForTesting
+ _OBJC_IVAR_$_AFSpeechConnectionRequestContext._inputOrigin
+ _OBJC_IVAR_$_AFSystemAssistantExperienceStatusManager._availabilityProviderForTesting
+ _OBJC_IVAR_$__AFClientConfigurationMutation._carOwnsCommunication
+ _OBJC_IVAR_$__AFSpeechConnectionRequestContextMutation._inputOrigin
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
+ __AFAVFAudioFrameworkPath
+ __AFAceDictionaryHasGroupAndClass
+ __AFGetAVAudioSessionClass
+ __AFMigratedPreferencesQueue
+ __AFMigratedPreferencesQueue.onceToken
+ __AFMigratedPreferencesQueue.queue
+ __AFPreferencesGetMessageWithoutConfirmationHomeEnabled
+ __AFPreferencesInvalidateLanguageCaches
+ __AFPreferencesLanguageObserverRegistrationAttemptsForTesting
+ __AFPreferencesLongLivedIdentifierUploadingEnabledWithPreferences
+ __AFPreferencesMigrateToPublicDomainIfNeeded
+ __AFPreferencesResolveUseDeviceSpeakerForTTS
+ __AFPreferencesSetLanguageBackedUpReaderForTesting
+ __AFPreferencesSetLanguageBackedUpSynchronizerForTesting
+ __AFPreferencesSetLanguageIsInternalInstallOverrideForTesting
+ __AFPreferencesSetMessageWithoutConfirmationHomeEnabled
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
+ __OBJC_$_CLASS_METHODS_NSString(AFSecurityDigestibleChunksProvider|AFSiriRequest|AFPreferences|AssistantServices|ShortDescription)
+ __OBJC_$_CLASS_METHODS_NSURL(AFSecurityDigestibleChunksProvider|STSiriMessage|AFBundleResourceSupport|AMOSExtensions)
+ __OBJC_$_INSTANCE_METHODS_AFClockAlarmSnapshot(AFClockAlarmSnapshotMutability|Utility|ShortDescription|ContextSnapshot)
+ __OBJC_$_INSTANCE_METHODS_AFClockTimerSnapshot(AFClockTimerSnapshotMutability|Utility|ShortDescription|ContextSnapshot)
+ __OBJC_$_INSTANCE_METHODS_AFLocationSnapshot(AFLocationSnapshotMutability|Ace|ShortDescription|ContextSnapshot)
+ __OBJC_$_INSTANCE_METHODS_NSString(AFSecurityDigestibleChunksProvider|AFSiriRequest|AFPreferences|AssistantServices|ShortDescription)
+ __OBJC_$_INSTANCE_METHODS_NSURL(AFSecurityDigestibleChunksProvider|STSiriMessage|AFBundleResourceSupport|AMOSExtensions)
+ __OBJC_CLASS_PROTOCOLS_$_AFClockAlarmSnapshot(AFClockAlarmSnapshotMutability|Utility|ShortDescription|ContextSnapshot)
+ __OBJC_CLASS_PROTOCOLS_$_AFClockTimerSnapshot(AFClockTimerSnapshotMutability|Utility|ShortDescription|ContextSnapshot)
+ __OBJC_CLASS_PROTOCOLS_$_AFLocationSnapshot(AFLocationSnapshotMutability|Ace|ShortDescription|ContextSnapshot)
+ __OBJC_CLASS_PROTOCOLS_$_NSURL(AFSecurityDigestibleChunksProvider|STSiriMessage|AFBundleResourceSupport|AMOSExtensions)
+ ___118-[AFDeviceContextConnection donateSerializedContextMapByPrivacyClass:withMetadataMap:forType:pushToRemote:completion:]_block_invoke_2
+ ___40-[AFConnection setCarOwnsCommunication:]_block_invoke
+ ___403-[AFClientConfiguration initWithAccessibilityState:deviceRingerSwitchState:isDeviceInCarDNDMode:isDeviceInStarkMode:supportsCarPlayVehicleData:isDeviceWatchAuthenticated:areAnnouncementRequestsPermittedByPresentationWhileActive:outputVolume:tapToSiriAudioPlaybackRequest:twoShotAudioPlaybackRequest:deviceSetupFlowBeginDate:deviceSetupFlowEndDate:carOwnsMainAudio:isEyesFreeDevice:carOwnsCommunication:]_block_invoke
+ ___41-[AFSiriAvailability initWithDictionary:]_block_invoke
+ ___48-[AFDeviceContextMetadata initWithBackingStore:]_block_invoke
+ ___58-[AFSiriTaskmaster handleSiriTaskUsageResult:fromRequest:]_block_invoke
+ ___66-[AFSpeechConnectionRequestContext initWithRequestId:inputOrigin:]_block_invoke
+ ___68-[AFDeviceContextConnection _fetchLocalDeviceContextWithCompletion:]_block_invoke_2
+ ___74-[AFSettingsConnection fetchCompanionSiriAvailabilityForSetup:completion:]_block_invoke
+ ___74-[AFSettingsConnection fetchCompanionSiriAvailabilityForSetup:completion:]_block_invoke_2
+ ___AFIsSiriAvailabilityFrameworkLoaded_block_invoke
+ ___AFSettingsServiceXPCInterface_block_invoke
+ ____AFMigratedPreferencesQueue_block_invoke
+ ____AFPreferencesMigrateToPublicDomainIfNeeded_block_invoke
+ ____AFPreferencesSyncMigratedDefaultsToPublicDomain_block_invoke
+ ____AFRemotePeerAllowedCommands_block_invoke
+ ____AFRemotePeerRefusedGroups_block_invoke
+ ____AFSetAudioSessionActiveResultCreateDeallocated_block_invoke
+ ___block_descriptor_32_e18_"NSString"16?08l
+ ___block_descriptor_40_e8_32s_e45_"NSNumber"24?0"NSDictionary"8"NSString"16ls32l8
+ ___block_descriptor_48_e8_32bs40w_e5_v8?0lw40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e20_v20?0B8"NSError"12ls40l8s32l8
+ ___block_descriptor_48_e8_32s40s_e52_v16?0"<AFSpeechConnectionRequestContextMutating>"8ls32l8s40l8
+ ___block_descriptor_48_e8_32w_e17_v16?0"NSError"8lw32l8
+ ___block_descriptor_56_e8_32s40r48r_e40_v24?0"AFSiriAvailability"8"NSError"16lr40l8r48l8s32l8
+ ___block_descriptor_56_e8_32s40r48w_e25_v16?0"AFDeviceContext"8lw48l8r40l8s32l8
+ ___block_descriptor_56_e8_32s40s48r_e25_v32?0"NSNumber"8Q16^B24ls32l8r48l8s40l8
+ ___block_descriptor_56_e8_32s40s48r_e31_v16?0"NSXPCListenerEndpoint"8ls32l8r48l8s40l8
+ ___block_descriptor_64_e8_32bs40r48r56r_e8_v16?0q8ls32l8r40l8r48l8r56l8
+ ___block_descriptor_92_e8_32s40s48s56s64s_e41_v16?0"<AFClientConfigurationMutating>"8ls32l8s40l8s48l8s56l8s64l8
+ ___initAWAttentionAwarenessConfiguration_block_invoke
+ __tlv_bootstrap
+ _classAWAttentionAwarenessConfiguration
+ _dispatch_get_specific
+ _dispatch_queue_set_specific
+ _getAWAttentionAwarenessConfigurationClass
+ _initAWAttentionAwarenessConfiguration
+ _initAWAttentionAwarenessConfiguration.sOnce
+ _kAFAppleIntelligenceFallbackEnabledKey
+ _kAFDictationSLSEnabledKey
+ _kAFDictationSLSLanguagesEnabledKey
+ _kAFDisplayedLowStorageNotificationStatus
+ _kAFMessageWithoutConfirmationHomeKey
+ _kAFOfflineDictationStatusKey
+ _kAFPublicPreferencesMigratedKey
+ _kAFRemotePeerDeliveredCommandKey
+ _kAFRemotePeerDeliveredCommandValue
+ _kAssistantPublicPreferenceDomain
+ _objc_setProperty_atomic_copy
+ _sAFPendingDictationContinuationDrainedHandler
+ _sLanguageBackedUpReaderForTesting
+ _sLanguageBackedUpSynchronizerForTesting
+ _sLanguageIsInternalInstallOverrideForTesting
+ _sLanguageObserverRegistrationAttemptsForTesting
+ _s_deliveryTimeoutOverride
- -[AFClientConfiguration initWithAccessibilityState:deviceRingerSwitchState:isDeviceInCarDNDMode:isDeviceInStarkMode:supportsCarPlayVehicleData:isDeviceWatchAuthenticated:areAnnouncementRequestsPermittedByPresentationWhileActive:outputVolume:tapToSiriAudioPlaybackRequest:twoShotAudioPlaybackRequest:deviceSetupFlowBeginDate:deviceSetupFlowEndDate:carOwnsMainAudio:isEyesFreeDevice:]
- -[AFPluginManager _registerBundle:]
- -[AFSpeechConnectionRequestContext initWithRequestId:]
- GCC_except_table10058
- GCC_except_table10266
- GCC_except_table10306
- GCC_except_table10337
- GCC_except_table10342
- GCC_except_table10343
- GCC_except_table10347
- GCC_except_table10536
- GCC_except_table10707
- GCC_except_table10736
- GCC_except_table10833
- GCC_except_table10837
- GCC_except_table10841
- GCC_except_table10870
- GCC_except_table1121
- GCC_except_table11224
- GCC_except_table11226
- GCC_except_table11229
- GCC_except_table11238
- GCC_except_table11304
- GCC_except_table11325
- GCC_except_table11350
- GCC_except_table11356
- GCC_except_table11515
- GCC_except_table11519
- GCC_except_table11521
- GCC_except_table11524
- GCC_except_table11530
- GCC_except_table11534
- GCC_except_table11540
- GCC_except_table11747
- GCC_except_table1187
- GCC_except_table1193
- GCC_except_table12071
- GCC_except_table12205
- GCC_except_table12208
- GCC_except_table12210
- GCC_except_table1314
- GCC_except_table1316
- GCC_except_table1497
- GCC_except_table1534
- GCC_except_table1540
- GCC_except_table1566
- GCC_except_table1572
- GCC_except_table1575
- GCC_except_table1941
- GCC_except_table2055
- GCC_except_table2186
- GCC_except_table2309
- GCC_except_table2322
- GCC_except_table2335
- GCC_except_table2342
- GCC_except_table2343
- GCC_except_table2346
- GCC_except_table2352
- GCC_except_table2399
- GCC_except_table2401
- GCC_except_table2403
- GCC_except_table2421
- GCC_except_table2427
- GCC_except_table2470
- GCC_except_table2482
- GCC_except_table264
- GCC_except_table2725
- GCC_except_table2738
- GCC_except_table2742
- GCC_except_table2754
- GCC_except_table2758
- GCC_except_table2871
- GCC_except_table2873
- GCC_except_table2951
- GCC_except_table2995
- GCC_except_table3361
- GCC_except_table3368
- GCC_except_table3374
- GCC_except_table3376
- GCC_except_table3378
- GCC_except_table3423
- GCC_except_table3425
- GCC_except_table3431
- GCC_except_table3437
- GCC_except_table3441
- GCC_except_table3447
- GCC_except_table3454
- GCC_except_table3456
- GCC_except_table3461
- GCC_except_table3463
- GCC_except_table3468
- GCC_except_table3480
- GCC_except_table3483
- GCC_except_table3497
- GCC_except_table3499
- GCC_except_table3501
- GCC_except_table3505
- GCC_except_table3507
- GCC_except_table3509
- GCC_except_table3555
- GCC_except_table3581
- GCC_except_table3638
- GCC_except_table366
- GCC_except_table3674
- GCC_except_table385
- GCC_except_table389
- GCC_except_table4079
- GCC_except_table4368
- GCC_except_table4569
- GCC_except_table4577
- GCC_except_table4635
- GCC_except_table5011
- GCC_except_table5015
- GCC_except_table5060
- GCC_except_table5066
- GCC_except_table5091
- GCC_except_table5097
- GCC_except_table5312
- GCC_except_table5421
- GCC_except_table5432
- GCC_except_table5465
- GCC_except_table5468
- GCC_except_table5545
- GCC_except_table5549
- GCC_except_table5559
- GCC_except_table5570
- GCC_except_table5583
- GCC_except_table5668
- GCC_except_table5670
- GCC_except_table5694
- GCC_except_table5810
- GCC_except_table5876
- GCC_except_table5880
- GCC_except_table5897
- GCC_except_table5911
- GCC_except_table593
- GCC_except_table5985
- GCC_except_table6043
- GCC_except_table6069
- GCC_except_table6348
- GCC_except_table644
- GCC_except_table6494
- GCC_except_table6507
- GCC_except_table6552
- GCC_except_table6646
- GCC_except_table6831
- GCC_except_table6917
- GCC_except_table6971
- GCC_except_table7207
- GCC_except_table7210
- GCC_except_table7211
- GCC_except_table7408
- GCC_except_table7467
- GCC_except_table7681
- GCC_except_table7684
- GCC_except_table7696
- GCC_except_table7697
- GCC_except_table7710
- GCC_except_table7711
- GCC_except_table7712
- GCC_except_table7718
- GCC_except_table7756
- GCC_except_table7762
- GCC_except_table7768
- GCC_except_table7836
- GCC_except_table7838
- GCC_except_table7873
- GCC_except_table7876
- GCC_except_table7987
- GCC_except_table8050
- GCC_except_table8052
- GCC_except_table8054
- GCC_except_table8056
- GCC_except_table8070
- GCC_except_table8076
- GCC_except_table8201
- GCC_except_table8205
- GCC_except_table8210
- GCC_except_table845
- GCC_except_table848
- GCC_except_table8587
- GCC_except_table8602
- GCC_except_table8609
- GCC_except_table8625
- GCC_except_table8694
- GCC_except_table8703
- GCC_except_table8733
- GCC_except_table8771
- GCC_except_table8772
- GCC_except_table8773
- GCC_except_table8798
- GCC_except_table8822
- GCC_except_table9182
- GCC_except_table9187
- GCC_except_table9190
- GCC_except_table9193
- GCC_except_table9196
- GCC_except_table9199
- GCC_except_table9202
- GCC_except_table9205
- GCC_except_table9208
- GCC_except_table9211
- GCC_except_table9384
- GCC_except_table9387
- GCC_except_table9448
- GCC_except_table9456
- GCC_except_table9461
- GCC_except_table9474
- GCC_except_table9634
- GCC_except_table9734
- GCC_except_table986
- GCC_except_table9923
- GCC_except_table9928
- _AFIsIPad.isIPad
- _AFLocaleIdentifierSupportsSAE.once
- _AFLocaleIdentifierSupportsSAE.supportedGlobalLocalesWave2
- _AFLocaleIdentifierSupportsSAE.supportedLocales
- _AVAudioSessionFunction
- _AVFAudioLibrary.frameworkLibrary
- __OBJC_$_CLASS_METHODS_NSString(AFSecurityDigestibleChunksProvider|AFPreferences|AssistantServices|AFSiriRequest|ShortDescription)
- __OBJC_$_CLASS_METHODS_NSURL(AFSecurityDigestibleChunksProvider|AFBundleResourceSupport|AMOSExtensions|STSiriMessage)
- __OBJC_$_INSTANCE_METHODS_AFClockAlarmSnapshot(Utility|AFClockAlarmSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_$_INSTANCE_METHODS_AFClockTimerSnapshot(Utility|AFClockTimerSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_$_INSTANCE_METHODS_AFLocationSnapshot(Ace|AFLocationSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_$_INSTANCE_METHODS_NSString(AFSecurityDigestibleChunksProvider|AFPreferences|AssistantServices|AFSiriRequest|ShortDescription)
- __OBJC_$_INSTANCE_METHODS_NSURL(AFSecurityDigestibleChunksProvider|AFBundleResourceSupport|AMOSExtensions|STSiriMessage)
- __OBJC_CLASS_PROTOCOLS_$_AFClockAlarmSnapshot(Utility|AFClockAlarmSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_CLASS_PROTOCOLS_$_AFClockTimerSnapshot(Utility|AFClockTimerSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_CLASS_PROTOCOLS_$_AFLocationSnapshot(Ace|AFLocationSnapshotMutability|ShortDescription|ContextSnapshot)
- __OBJC_CLASS_PROTOCOLS_$_NSURL(AFSecurityDigestibleChunksProvider|AFBundleResourceSupport|AMOSExtensions|STSiriMessage)
- ___28-[AFSiriTaskExecution start]_block_invoke_3
- ___382-[AFClientConfiguration initWithAccessibilityState:deviceRingerSwitchState:isDeviceInCarDNDMode:isDeviceInStarkMode:supportsCarPlayVehicleData:isDeviceWatchAuthenticated:areAnnouncementRequestsPermittedByPresentationWhileActive:outputVolume:tapToSiriAudioPlaybackRequest:twoShotAudioPlaybackRequest:deviceSetupFlowBeginDate:deviceSetupFlowEndDate:carOwnsMainAudio:isEyesFreeDevice:]_block_invoke
- ___54-[AFSpeechConnectionRequestContext initWithRequestId:]_block_invoke
- ___65+[AFFeatureFlags(SWEFeatureFlags) isSiriUODAvailableForLanguage:]_block_invoke
- ___82-[AFDictationConnection forcedOfflineDictationIsAvailableForLanguage:synchronous:]_block_invoke_2
- ___83+[SASSpeechPartialResult(AFSpeechTokenAdditions) createUsingPhrases:andUtterances:]_block_invoke
- ___AFLocaleIdentifierSupportsSAE_block_invoke
- ___block_descriptor_40_e8_32s_e52_v16?0"<AFSpeechConnectionRequestContextMutating>"8ls32l8
- ___block_descriptor_48_e8_32bs40w_e25_v16?0"AFDeviceContext"8lw40l8s32l8
- ___block_descriptor_48_e8_32bs40w_e5_v8?0ls32l8w40l8
- ___block_descriptor_48_e8_32r40r_e15_v32?08Q16^B24lr32l8r40l8
- ___block_descriptor_48_e8_32s40bs_e20_v20?0B8"NSError"12ls32l8s40l8
- ___block_descriptor_48_e8_32s40s_e25_v32?0"NSNumber"8Q16^B24ls32l8s40l8
- ___block_descriptor_56_e8_32s40s48r_e31_v16?0"NSXPCListenerEndpoint"8lr48l8s32l8s40l8
- ___block_descriptor_91_e8_32s40s48s56s64s_e41_v16?0"<AFClientConfigurationMutating>"8ls32l8s40l8s48l8s56l8s64l8
- ___initAVAudioSession_block_invoke
- _classAVAudioSession
- _getAVAudioSessionClass
- _initAVAudioSession
- _initAVAudioSession.sOnce
- _isSiriUODAvailableForLanguage:.bottomLocales
- _isSiriUODAvailableForLanguage:.once
- _isSiriUODAvailableForLanguage:.top13Locales
CStrings:
+ "$class"
+ "$group"
+ "%@ (%@)"
+ "%@ {accessibilityState = %@, deviceRingerSwitchState = %@, isDeviceInCarDNDMode = %@, isDeviceInStarkMode = %@, supportsCarPlayVehicleData = %@, isDeviceWatchAuthenticated = %@, areAnnouncementRequestsPermittedByPresentationWhileActive = %@, outputVolume = %f, tapToSiriAudioPlaybackRequest = %@, twoShotAudioPlaybackRequest = %@, deviceSetupFlowBeginDate = %@, deviceSetupFlowEndDate = %@, carOwnsMainAudio = %@, isEyesFreeDevice = %@, carOwnsCommunication = %@}"
+ "%@ {requestId = %@, inputOrigin = %@}"
+ "%s #Montara restrictions in China, mdm: false, AFMontaraRestricted: false."
+ "%s #SiriAvailability fetching Siri availability for setup with the companion's: %{public}@"
+ "%s #SiriAvailability ignored %lu wrong-typed value(s): %{public}@"
+ "%s %p Ignored because generation %lu is not the current one (%lu)."
+ "%s %p No offline dictation status; reporting unavailable, will retry"
+ "%s %p generation = %lu"
+ "%s %p ignoring %{public}@ during dealloc"
+ "%s %p not creating a connection during dealloc"
+ "%s %{public}lu of %{public}lu server utterances have interpretation indices that do not fit the %{public}lu phrases; they are left out"
+ "%s %{public}s has no class %{public}s"
+ "%s +provider called on %@ but the shared instance is a %@"
+ "%s 24-hour time: %d (speaker %@, owner %@)"
+ "%s Called back while loading bundles from \"%@\"; no bundles are available yet"
+ "%s Could not load %{public}s for %{public}s: %{public}s"
+ "%s Delivery of %@ timed out after %{public}.2f seconds"
+ "%s Dropping punchout outcome: result=%@ has description %@, request=%@ has name %@"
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
+ "%s No delegate on %@; punchout outcome %@ is being discarded"
+ "%s No plugin bundles at path \"%@\":%@"
+ "%s Not treating %{public}@ as an Apple client: code sign status 0x%x is not a valid platform binary, or the identifier does not start with com.apple."
+ "%s Pending dictation request was refused; there is nothing to continue"
+ "%s Siri plugin %@ has a non-array %@ entry, ignoring it"
+ "%s Siri plugin %@ has a non-string %@ identifier, ignoring it"
+ "%s passed invalid property list (%{public}@ %ld at %{public}@, %{public}@ with %lu keys): %{private}@"
+ "%s returning nil; passed invalid property list (%{public}@ %ld at %{public}@, %{public}@ with %lu keys): %{private}@"
+ "%s returning nil; unable to create associated data store from property list"
+ "%s utterance has %{public}lu interpretationIndices for %{public}lu phrases"
+ "%s utterance interpretationIndex (%{public}lu) is out of range of %{public}lu interpretations"
+ "(dictionary) (%@)"
+ "(elided: not on the taskmaster queue)"
+ "(none)"
+ "+[AFCarPlayAnnouncementRequestCapabilityProvider provider]"
+ "+[AFHeadphonesAnnouncementRequestCapabilityProvider provider]"
+ "+[AFSpeechRecognition tokenListFromUtterance:phrases:]"
+ "-[AFConnection _connection]"
+ "-[AFConnection _rejectsCallDuringDealloc:]"
+ "-[AFConnection acquireAudioSessionWithContext:completion:]_block_invoke_2"
+ "-[AFConnection startRecordingAndGetContinueBlockForPendingSpeechRequestWithOptions:]_block_invoke_3"
+ "-[AFDeviceContextConnection _endUpdateLocalDeviceContextForGeneration:]"
+ "-[AFDeviceContextConnection _fetchLocalDeviceContextWithCompletion:]_block_invoke_2"
+ "-[AFDictationConnection forcedOfflineDictationIsAvailableForLanguage:synchronous:]"
+ "-[AFPluginManager _loadBundlesIntoDomainKeyDictionary:]"
+ "-[AFPluginManager _registerBundle:inDomainKeyDictionary:]"
+ "-[AFSUPFunctionProvider _currentTime:]"
+ "-[AFSettingsConnection fetchCompanionSiriAvailabilityForSetup:completion:]"
+ "-[AFSettingsConnection fetchCompanionSiriAvailabilityForSetup:completion:]_block_invoke_2"
+ "-[AFSiriAvailability initWithDictionary:]"
+ "-[AFSiriTaskExecution start]_block_invoke_2"
+ "-[AFSiriTaskmaster handleSiriTaskUsageResult:fromRequest:]_block_invoke"
+ "-[AFSpeechRecognition nBestTokenListsFromSausage]"
+ "-[AFSpeechRecognition oneBestTokenList]"
+ "-[AFUserUtterance interpretationOfUtteranceAtIndex:]_block_invoke"
+ "-[SASRecognition(AFSpeechTokenAdditions) af_speechUtterances]"
+ "/System/Library/Frameworks/AVFAudio.framework/AVFAudio"
+ "/System/Library/PrivateFrameworks/AttentionAwareness.framework/AttentionAwareness"
+ "@\"NSNumber\"24@?0@\"NSDictionary\"8@\"NSString\"16"
+ "@\"NSString\"16@?0@8"
+ "AFClientConfiguration::carOwnsCommunication"
+ "AFDictionarySchemaFailingKeyPath"
+ "AFRemotePeerDeliveredCommand"
+ "AFSpeechConnectionRequestContext::inputOrigin"
+ "AFUserUtteranceInterpretationIndices"
+ "AWAttentionAwarenessConfiguration"
+ "AttentionAwarenessLibrary"
+ "CompanionLinwoodCapableIgnoringUserSetting"
+ "Device Owner Twenty Four Hour Time Display"
+ "Emergency"
+ "Foundation"
+ "LinwoodChinaMainland"
+ "Message Without Confirmation Home"
+ "NSLocaleLanguageSupport2"
+ "No connection to assistantd"
+ "Public Preferences Migrated"
+ "Recognized Speaker Twenty Four Hour Time Display"
+ "Standby"
+ "_AFPreferencesSetMessageWithoutConfirmationHomeEnabled"
+ "_AFPublicPreferencesBoolValueForKey"
+ "_AFSoftLinkOptionalClass"
+ "allow"
+ "allow (logged)"
+ "carOwnsCommunication"
+ "classAWAttentionAwarenessConfiguration"
+ "com.apple."
+ "com.apple.assistant.preferences.public-domain-migration"
+ "com.apple.assistant.public"
+ "device_selection_shadow"
+ "emergency_orchestration_mode"
+ "enablePebbleRecognitionWithVoiceProfile"
+ "hi-Latn"
+ "homepod_asr_start_on_activation"
+ "homepod_pause_music_on_request"
+ "initAWAttentionAwarenessConfiguration_block_invoke"
+ "linwood_enabled_for_candidate_homepods"
+ "linwood_enabled_for_homepod_2ndgen"
+ "refuse"
+ "siri_ai_prompt_from_siri_classic"
+ "v24@?0@\"AFSiriAvailability\"8@\"NSError\"16"
+ "\xf0\xf0\xf02"
- "%@ {accessibilityState = %@, deviceRingerSwitchState = %@, isDeviceInCarDNDMode = %@, isDeviceInStarkMode = %@, supportsCarPlayVehicleData = %@, isDeviceWatchAuthenticated = %@, areAnnouncementRequestsPermittedByPresentationWhileActive = %@, outputVolume = %f, tapToSiriAudioPlaybackRequest = %@, twoShotAudioPlaybackRequest = %@, deviceSetupFlowBeginDate = %@, deviceSetupFlowEndDate = %@, carOwnsMainAudio = %@, isEyesFreeDevice = %@}"
- "%@ {requestId = %@}"
- "%s passed invalid property list (%@): %{public}@"
- "%s returning nil; passed invalid property list (%@): %{public}@"
- "%s returning nil; passed invalid property list (%{public}@): %@"
- "%s returning nil; unable co create associated data store from property list %@"
- "-[AFConnection acquireAudioSessionWithContext:completion:]_block_invoke"
- "-[AFConnection startRecordingAndGetContinueBlockForPendingSpeechRequestWithOptions:]_block_invoke_2"
- "-[AFPluginManager _registerBundle:]"
- "-[AFSiriTaskExecution start]_block_invoke_3"
- "/System/Library/Frameworks/AVFoundation.framework/Frameworks/AVFAudio.framework/AVFAudio"
- "AVFAudioLibrary"
- "classAVAudioSession"
- "initAVAudioSession_block_invoke"
- "\xf0\xf0\xf0\""
```
