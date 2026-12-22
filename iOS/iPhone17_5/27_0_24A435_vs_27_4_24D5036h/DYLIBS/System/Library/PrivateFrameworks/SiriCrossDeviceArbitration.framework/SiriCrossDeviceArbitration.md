## SiriCrossDeviceArbitration

> `/System/Library/PrivateFrameworks/SiriCrossDeviceArbitration.framework/SiriCrossDeviceArbitration`

```diff

-3600.49.15.0.0
-  __TEXT.__text: 0x2f934
-  __TEXT.__objc_methlist: 0x310c
-  __TEXT.__const: 0x1a8
-  __TEXT.__dlopen_cstrs: 0x118
-  __TEXT.__gcc_except_tab: 0x3ac
-  __TEXT.__oslogstring: 0x55b0
-  __TEXT.__cstring: 0x5dd1
-  __TEXT.__unwind_info: 0xe30
+3610.15.1.0.0
+  __TEXT.__text: 0x66ed4
+  __TEXT.__objc_methlist: 0x435c
+  __TEXT.__const: 0x2098
+  __TEXT.__dlopen_cstrs: 0x15c
+  __TEXT.__swift5_typeref: 0x969
+  __TEXT.__cstring: 0x7e35
+  __TEXT.__swift5_reflstr: 0x474
+  __TEXT.__swift5_assocty: 0xc0
+  __TEXT.__constg_swiftt: 0x790
+  __TEXT.__swift5_fieldmd: 0x778
+  __TEXT.__swift5_builtin: 0x3c
+  __TEXT.__swift5_proto: 0x198
+  __TEXT.__swift5_types: 0xa4
+  __TEXT.__oslogstring: 0x8fb3
+  __TEXT.__swift5_capture: 0x290
+  __TEXT.__swift_as_entry: 0x60
+  __TEXT.__swift_as_ret: 0x6c
+  __TEXT.__swift_as_cont: 0x90
+  __TEXT.__swift5_mpenum: 0x8
+  __TEXT.__swift5_protos: 0xc
+  __TEXT.__gcc_except_tab: 0x510
+  __TEXT.__unwind_info: 0x2020
+  __TEXT.__eh_frame: 0x19b8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1068
-  __DATA_CONST.__objc_classlist: 0x148
-  __DATA_CONST.__objc_protolist: 0x78
+  __DATA_CONST.__const: 0x16d0
+  __DATA_CONST.__objc_classlist: 0x210
+  __DATA_CONST.__objc_protolist: 0xd8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1e10
-  __DATA_CONST.__objc_superrefs: 0x128
+  __DATA_CONST.__objc_selrefs: 0x2750
+  __DATA_CONST.__objc_protorefs: 0x30
+  __DATA_CONST.__objc_superrefs: 0x1a0
   __DATA_CONST.__objc_arraydata: 0x60
-  __DATA_CONST.__got: 0x2e8
-  __AUTH_CONST.__const: 0x2c0
-  __AUTH_CONST.__cfstring: 0x2ea0
-  __AUTH_CONST.__objc_const: 0x5338
-  __AUTH_CONST.__objc_intobj: 0x108
+  __DATA_CONST.__got: 0x4f0
+  __AUTH_CONST.__const: 0x1b38
+  __AUTH_CONST.__cfstring: 0x3a60
+  __AUTH_CONST.__objc_const: 0x79d0
+  __AUTH_CONST.__objc_intobj: 0x120
   __AUTH_CONST.__objc_dictobj: 0x78
-  __AUTH_CONST.__auth_got: 0x438
-  __DATA.__objc_ivar: 0x4fc
-  __DATA.__data: 0x5d0
-  __DATA.__bss: 0x1b0
-  __DATA_DIRTY.__objc_data: 0xcd0
-  __DATA_DIRTY.__bss: 0x8
+  __AUTH_CONST.__auth_got: 0xa78
+  __AUTH.__objc_data: 0x398
+  __AUTH.__data: 0x850
+  __DATA.__objc_ivar: 0x6b8
+  __DATA.__data: 0x838
+  __DATA.__bss: 0x3520
+  __DATA.__common: 0x48
+  __DATA_DIRTY.__objc_data: 0x11d0
+  __DATA_DIRTY.__data: 0x750
+  __DATA_DIRTY.__bss: 0x18
   __DATA_DIRTY.__common: 0x10
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit
+  - /System/Library/Frameworks/Security.framework/Security
   - /System/Library/PrivateFrameworks/AssistantServices.framework/AssistantServices
   - /System/Library/PrivateFrameworks/SiriAnalytics.framework/SiriAnalytics
   - /System/Library/PrivateFrameworks/SiriCrossDeviceArbitrationFeedback.framework/SiriCrossDeviceArbitrationFeedback

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/swift/libswiftAccelerate.dylib
+  - /usr/lib/swift/libswiftCore.dylib
   - /usr/lib/swift/libswiftCoreFoundation.dylib
   - /usr/lib/swift/libswiftDispatch.dylib
   - /usr/lib/swift/libswiftMetal.dylib

   - /usr/lib/swift/libswiftUniformTypeIdentifiers.dylib
   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
+  - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 437E37B5-5EF2-3C9B-BC01-6A242AB44672
-  Functions: 1241
-  Symbols:   2314
-  CStrings:  1054
+  UUID: E5F2B83E-2BFC-30C1-9317-63851DC3E28B
+  Functions: 3002
+  Symbols:   3708
+  CStrings:  1438
 
Symbols:
+ +[SCDACoordinator(ElectionLedger) mintElectionIdentity]
+ +[SCDADeviceRoutingPriority bestSiriDeviceRoutingTargetInCandidates:winnerDeviceClass:domain:]
+ +[SCDADeviceRoutingPriority canDeviceClass:holdForWinnerClass:]
+ +[SCDADeviceRoutingPriority canLocalStandByForWinnerInCandidates:]
+ +[SCDADeviceRoutingPriority eligibleStandbyIdsInCandidates:winnerDeviceClass:]
+ +[SCDADeviceRoutingPriority isLocalEligibleRoutingTargetInCandidates:]
+ +[SCDADeviceRoutingPriority isWinnerDecidedLocallyWithoutElectionInCandidates:]
+ +[SCDADeviceRoutingPriority standbyCapablePeersInCandidates:]
+ +[SCDAElectionCandidate candidatesFromReplies:]
+ +[SCDAElectionCandidate candidatesFromReplies:nameResolver:]
+ +[SCDAElectionCandidate candidatesFromReplies:nameResolver:localDeviceWon:]
+ +[SCDAElectionCandidate candidatesFromResults:]
+ +[SCDAElectionCandidate deviceClassesInCandidates:]
+ +[SCDAElectionCandidate supportsSecureCoding]
+ +[SCDAElectionCandidate winnerIdsIdentifierInCandidates:]
+ +[SCDAElectionDataPublisher clearPublishedElectionData]
+ +[SCDAElectionIdentity identityWithRawValue:]
+ +[SCDAElectionIdentity supportsSecureCoding]
+ +[SCDAElectionLedger sharedLedger]
+ +[SCDAElectionLedgerPublisher initialize]
+ +[SCDAElectionLedgerPublisher startWithEndpointForTesting:]
+ +[SCDAElectionLedgerPublisher start]
+ +[SCDAElectionLedgerReceiver _startWithLedger:listener:requiresPeerEntitlement:]
+ +[SCDAElectionLedgerReceiver initialize]
+ +[SCDAElectionLedgerReceiver startAnonymousReceiverWithLedgerForTesting:]
+ +[SCDAElectionLedgerReceiver startWithLedger:]
+ +[SCDAElectionOutcome supportsSecureCoding]
+ +[SCDAFeatureFlags isDeviceSelectionEnabled]
+ +[SCDAFeatureFlags isDeviceSelectionShadowModeEnabled]
+ +[SCDAFeatureFlags isElectionLedgerEnabled]
+ +[SCDAFeatureFlags isMonitorDataSiriDeviceRoutingEnabled]
+ +[SCDAFeatureFlags isSiriDeviceRoutingCapabilitiesEnabled]
+ +[SCDAFeatureFlags isWatchBoostRebalanceEnabled]
+ +[SCDAFeatureFlags setDeviceSelectionEnabledOverride:]
+ +[SCDAFeatureFlags setDeviceSelectionShadowModeEnabledOverride:]
+ +[SCDAFeatureFlags setElectionLedgerEnabledOverride:]
+ +[SCDAFeatureFlags setMonitorDataSiriDeviceRoutingEnabledOverride:]
+ +[SCDAFeatureFlags setSiriDeviceRoutingCapabilitiesEnabledOverride:]
+ +[SCDAFeatureFlags setWatchBoostRebalanceEnabledOverride:]
+ +[SCDAMonitor deviceClassesFromElectionData:]
+ +[SCDAStandbyObserver sharedObserver]
+ +[SCDAUtilities isLocalStandbyTarget]
+ +[SCDAUtilities setIsATVOverride:]
+ +[SCDAUtilities setIsCommunalOverride:]
+ +[SCDAUtilities setIsHorsemanOverride:]
+ +[SCDAUtilities setSiriDeviceRoutingModeOverride:]
+ +[SCDAUtilities shouldAdvertiseEmergencyContinuationInOdeonGroup:]
+ +[SCDAUtilities siriDeviceRoutingMode]
+ +[SCDAUtilities standbyFollowsAssistantd]
+ +[SCDAVoiceTriggerCalculation calculateRepeatVoiceTrigger:withOldRecord:device:adjustment:constantGoodness:evaluator:andContext:mediaPlaying:]
+ -[SCDAAssistantPreferences nextCapabilityLaunchSequence]
+ -[SCDACoordinator _clearEmergencyContinuationDecision]
+ -[SCDACoordinator _decideEmergencyContinuationIfNeeded]
+ -[SCDACoordinator _initiateEmergencyCall]
+ -[SCDACoordinator _maybeEngageRoutingTargetStandby]
+ -[SCDACoordinator _shouldAdvertiseEmergencyContinuation]
+ -[SCDACoordinator init]
+ -[SCDACoordinator setRepliesForTesting:]
+ -[SCDACoordinator(ElectionLedger) _expireProvisionalOutcomeInLedger]
+ -[SCDACoordinator(ElectionLedger) _ledgerPublisher]
+ -[SCDACoordinator(ElectionLedger) _publishElectionOutcomeWithDidWin:provisional:]
+ -[SCDACoordinator(ElectionLedger) _publishProvisionalResolutionWithLost:]
+ -[SCDACoordinator(ElectionLedger) _resolveCurrentElectionIdentityAsLostWithReason:]
+ -[SCDACoordinator(ElectionLedger) _tagElectionWithIdentity:origin:]
+ -[SCDACoordinator(ElectionLedger) _useElectionLedgerPublisher:electionIdentity:]
+ -[SCDACoordinator(ElectionLedger) currentElectionIdentity]
+ -[SCDACoordinator(ElectionLedger) electionLedger]
+ -[SCDACoordinator(ElectionLedger) setElectionLedger:]
+ -[SCDACoordinator(ElectionLedger) startAdvertisingFromAlertFiringVoiceTriggerWithContext:electionIdentity:]
+ -[SCDACoordinator(ElectionLedger) startAdvertisingFromDirectTriggerWithContext:electionIdentity:]
+ -[SCDACoordinator(ElectionLedger) startAdvertisingFromInTaskVoiceTriggerWithContext:electionIdentity:]
+ -[SCDACoordinator(ElectionLedger) startAdvertisingFromVoiceTriggerAdjusted:withContext:electionIdentity:]
+ -[SCDACoordinator(ElectionLedger) startAdvertisingFromVoiceTriggerWithContext:electionIdentity:]
+ -[SCDACoordinator(ElectionLedger) startAdvertisingFromVoiceTriggerWithGoodnessScoreContext:withContext:electionIdentity:]
+ -[SCDACoordinator(ElectionLedger) startWatchAdvertisingFromDirectTriggerWithContext:electionIdentity:]
+ -[SCDACoordinator(ElectionLedger) startWatchAdvertisingFromVoiceTriggerWithContext:electionIdentity:]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _abandonPendingStandbyToAssistantd]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _announceStandbyBeginUnlessLedgerAnnounces]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _announceStandbyEndIfOwnedWithReason:]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _awaitStandbyAnswer]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _cancelStandbyAnswerTimer]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _clearPendingStandby]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _endPendingStandbyForNewDecision]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _endPendingStandby]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _engageRoutingTargetStandbyForGeneration:]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _ledgerAnnouncesStandby]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _resolvePendingStandbyAsWon:]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) _standbyAnswerDeadlinePassedForGeneration:]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) handleRoutingTargetHoldEngagedForGeneration:]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) handleRoutingTargetReleaseWithLost:generation:]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) setStandbyAnswerDeadline:]
+ -[SCDACoordinator(SiriDeviceRoutingStandby) standbyAnswerDeadline]
+ -[SCDADevice idsDeviceID]
+ -[SCDADevice setIdsDeviceID:]
+ -[SCDADeviceNameInfo .cxx_destruct]
+ -[SCDADeviceNameInfo description]
+ -[SCDADeviceNameInfo deviceName]
+ -[SCDADeviceNameInfo initWithRoomName:deviceName:]
+ -[SCDADeviceNameInfo roomName]
+ -[SCDAEarlyHoldConfirmation .cxx_destruct]
+ -[SCDAEarlyHoldConfirmation confirmedPHash]
+ -[SCDAEarlyHoldConfirmation initWithStandbyVersion:confirmedPHash:launchIdentifier:senderIdsId:]
+ -[SCDAEarlyHoldConfirmation launchIdentifier]
+ -[SCDAEarlyHoldConfirmation senderIdsId]
+ -[SCDAEarlyHoldConfirmation standbyVersion]
+ -[SCDAElectionCandidate .cxx_destruct]
+ -[SCDAElectionCandidate copyWithZone:]
+ -[SCDAElectionCandidate deviceClass]
+ -[SCDAElectionCandidate deviceGroup]
+ -[SCDAElectionCandidate deviceName]
+ -[SCDAElectionCandidate encodeWithCoder:]
+ -[SCDAElectionCandidate goodnessScore]
+ -[SCDAElectionCandidate hash]
+ -[SCDAElectionCandidate idsIdentifier]
+ -[SCDAElectionCandidate initWithCoder:]
+ -[SCDAElectionCandidate initWithDictionary:]
+ -[SCDAElectionCandidate initWithIdsIdentifier:goodnessScore:deviceClass:productType:isWinner:isLocalDevice:deviceGroup:userConfidence:pHash:deviceName:]
+ -[SCDAElectionCandidate initWithIdsIdentifier:goodnessScore:deviceClass:productType:isWinner:isLocalDevice:deviceGroup:userConfidence:pHash:deviceName:electionId:]
+ -[SCDAElectionCandidate initWithIdsIdentifier:goodnessScore:deviceClass:productType:isWinner:isLocalDevice:deviceGroup:userConfidence:pHash:deviceName:roomName:]
+ -[SCDAElectionCandidate isEqual:]
+ -[SCDAElectionCandidate isLocalDevice]
+ -[SCDAElectionCandidate isWinner]
+ -[SCDAElectionCandidate pHash]
+ -[SCDAElectionCandidate productType]
+ -[SCDAElectionCandidate roomName]
+ -[SCDAElectionCandidate toDictionary]
+ -[SCDAElectionCandidate userConfidence]
+ -[SCDAElectionDataPublisher publishElectionDataFromReplies:generation:localDeviceWon:]
+ -[SCDAElectionIdentity copyWithZone:]
+ -[SCDAElectionIdentity description]
+ -[SCDAElectionIdentity encodeWithCoder:]
+ -[SCDAElectionIdentity hash]
+ -[SCDAElectionIdentity initWithCoder:]
+ -[SCDAElectionIdentity initWithRawValue:]
+ -[SCDAElectionIdentity init]
+ -[SCDAElectionIdentity isEqual:]
+ -[SCDAElectionIdentity rawValue]
+ -[SCDAElectionLedger .cxx_destruct]
+ -[SCDAElectionLedger _armTimeoutTimer]
+ -[SCDAElectionLedger _deliverDecision:on:identity:didWin:outcome:source:reason:detail:registeredAt:]
+ -[SCDAElectionLedger _entryForIdentity:]
+ -[SCDAElectionLedger _evaluateTimeouts]
+ -[SCDAElectionLedger _evictEntry:]
+ -[SCDAElectionLedger _parkWaiter:forIdentity:existingEntry:]
+ -[SCDAElectionLedger _parkWaiterForIdentity:entry:reason:detail:deliverOn:completion:]
+ -[SCDAElectionLedger _pruneActivationKinds]
+ -[SCDAElectionLedger _pruneHistory]
+ -[SCDAElectionLedger _registerActivationKind:forIdentity:]
+ -[SCDAElectionLedger _resolveEntry:withOutcome:didWin:observed:]
+ -[SCDAElectionLedger _resolveEntry:withOutcome:didWin:observed:source:]
+ -[SCDAElectionLedger _resolveEntry:withOutcome:didWin:observed:source:standbyEndReason:]
+ -[SCDAElectionLedger _resolveProvisionalEntry:withResult:]
+ -[SCDAElectionLedger _stateSnapshot]
+ -[SCDAElectionLedger dealloc]
+ -[SCDAElectionLedger debugDescription]
+ -[SCDAElectionLedger decisionForElection:reason:detail:deliverOn:completion:]
+ -[SCDAElectionLedger entryCount]
+ -[SCDAElectionLedger evaluateTimeouts]
+ -[SCDAElectionLedger initWithClock:decisionTimeout:promotionWindow:]
+ -[SCDAElectionLedger invalidate]
+ -[SCDAElectionLedger outstandingWaiterCount]
+ -[SCDAElectionLedger recordOutcome:]
+ -[SCDAElectionLedger recordProvisionalOutcome:]
+ -[SCDAElectionLedger registeredActivationKindCount]
+ -[SCDAElectionLedger resolveProvisionalOutcomeForElectionId:result:]
+ -[SCDAElectionLedger setActivationKind:forElection:]
+ -[SCDAElectionLedger standbyAnnouncer]
+ -[SCDAElectionLedgerEntry .cxx_destruct]
+ -[SCDAElectionLedgerEntry deadlineContinuousNanos]
+ -[SCDAElectionLedgerEntry identity]
+ -[SCDAElectionLedgerEntry initWithIdentity:]
+ -[SCDAElectionLedgerEntry outcome]
+ -[SCDAElectionLedgerEntry resolvedAtContinuousNanos]
+ -[SCDAElectionLedgerEntry setDeadlineContinuousNanos:]
+ -[SCDAElectionLedgerEntry setIdentity:]
+ -[SCDAElectionLedgerEntry setOutcome:]
+ -[SCDAElectionLedgerEntry setResolvedAtContinuousNanos:]
+ -[SCDAElectionLedgerEntry setState:]
+ -[SCDAElectionLedgerEntry setWaiters:]
+ -[SCDAElectionLedgerEntry state]
+ -[SCDAElectionLedgerEntry waiters]
+ -[SCDAElectionLedgerPublisher .cxx_destruct]
+ -[SCDAElectionLedgerPublisher _configureConnection:]
+ -[SCDAElectionLedgerPublisher _initWithConnection:requiresPeerVerification:]
+ -[SCDAElectionLedgerPublisher _receiver]
+ -[SCDAElectionLedgerPublisher _verifyPeer:]
+ -[SCDAElectionLedgerPublisher flushPendingPublishes]
+ -[SCDAElectionLedgerPublisher invalidate]
+ -[SCDAElectionLedgerPublisher publishOutcome:provisional:]
+ -[SCDAElectionLedgerPublisher publishProvisionalResolutionForElectionId:result:]
+ -[SCDAElectionLedgerPublisher reconnectToEndpointForTesting:]
+ -[SCDAElectionLedgerPublisher replayRetainedOutcomesWithReply:]
+ -[SCDAElectionLedgerReceiver .cxx_destruct]
+ -[SCDAElectionLedgerReceiver _initWithLedger:listener:requiresPeerEntitlement:]
+ -[SCDAElectionLedgerReceiver _isTornDownSynchronized]
+ -[SCDAElectionLedgerReceiver _requestReplayOverConnection:]
+ -[SCDAElectionLedgerReceiver connectedPublisherCount]
+ -[SCDAElectionLedgerReceiver deliverOutcome:provisional:]
+ -[SCDAElectionLedgerReceiver endpoint]
+ -[SCDAElectionLedgerReceiver invalidate]
+ -[SCDAElectionLedgerReceiver listener:shouldAcceptNewConnection:]
+ -[SCDAElectionLedgerReceiver resolveProvisionalOutcomeForElectionId:holdResult:]
+ -[SCDAElectionLedgerReceiver waitForDeliveredOutcomes]
+ -[SCDAElectionLedgerWaiter .cxx_destruct]
+ -[SCDAElectionLedgerWaiter decisionBlock]
+ -[SCDAElectionLedgerWaiter deliveryQueue]
+ -[SCDAElectionLedgerWaiter detail]
+ -[SCDAElectionLedgerWaiter reason]
+ -[SCDAElectionLedgerWaiter registeredAtContinuousNanos]
+ -[SCDAElectionLedgerWaiter setDecisionBlock:]
+ -[SCDAElectionLedgerWaiter setDeliveryQueue:]
+ -[SCDAElectionLedgerWaiter setDetail:]
+ -[SCDAElectionLedgerWaiter setReason:]
+ -[SCDAElectionLedgerWaiter setRegisteredAtContinuousNanos:]
+ -[SCDAElectionOutcome .cxx_destruct]
+ -[SCDAElectionOutcome candidates]
+ -[SCDAElectionOutcome copyWithZone:]
+ -[SCDAElectionOutcome description]
+ -[SCDAElectionOutcome didWin]
+ -[SCDAElectionOutcome electionId]
+ -[SCDAElectionOutcome encodeWithCoder:]
+ -[SCDAElectionOutcome hash]
+ -[SCDAElectionOutcome identity]
+ -[SCDAElectionOutcome initWithCoder:]
+ -[SCDAElectionOutcome initWithIdentity:electionId:didWin:candidates:resolvedAtContinuousNanos:]
+ -[SCDAElectionOutcome isEqual:]
+ -[SCDAElectionOutcome participatingDeviceClasses]
+ -[SCDAElectionOutcome resolvedAtContinuousNanos]
+ -[SCDAGoodnessScoreEvaluator isInOdeonGroup]
+ -[SCDAGoodnessScoreEvaluator signedAdjustedBoostForGoodnessScoreContext:]
+ -[SCDAHoldController .cxx_destruct]
+ -[SCDAHoldController _cancelConfirmationTimerOnQueue]
+ -[SCDAHoldController _releaseOnQueue:ending:suppressNotification:]
+ -[SCDAHoldController _startConfirmationTimerOnQueueWithMatcher:]
+ -[SCDAHoldController _startWatchdogOnQueue]
+ -[SCDAHoldController confirmHoldWithStandbyVersion:confirmedPHash:launchIdentifier:fromSenderIdsId:]
+ -[SCDAHoldController confirmationDeadline]
+ -[SCDAHoldController confirmationMatcher]
+ -[SCDAHoldController confirmationTimer]
+ -[SCDAHoldController currentGeneration]
+ -[SCDAHoldController dealloc]
+ -[SCDAHoldController electionPHash]
+ -[SCDAHoldController endingHandler]
+ -[SCDAHoldController evaluateAndHoldIfNeededWithEligibility:generation:expectedSenderIdsId:confirmationMatcher:electionPHash:onRelease:]
+ -[SCDAHoldController evaluateAndHoldIfNeededWithEligibility:generation:expectedSenderIdsId:onRelease:]
+ -[SCDAHoldController expectedSenderIdsId]
+ -[SCDAHoldController holdWatchdogTimeout]
+ -[SCDAHoldController init]
+ -[SCDAHoldController isAwaitingConfirmation]
+ -[SCDAHoldController isHolding]
+ -[SCDAHoldController onRelease]
+ -[SCDAHoldController postDeclineForGeneration:]
+ -[SCDAHoldController postEngagedForGeneration:]
+ -[SCDAHoldController queue]
+ -[SCDAHoldController releaseHoldLocallyForGeneration:]
+ -[SCDAHoldController releaseHoldLocallyWithResult:]
+ -[SCDAHoldController releaseHoldWithResult:fromSenderIdsId:]
+ -[SCDAHoldController setConfirmationDeadline:]
+ -[SCDAHoldController setConfirmationMatcher:]
+ -[SCDAHoldController setConfirmationTimer:]
+ -[SCDAHoldController setCurrentGeneration:]
+ -[SCDAHoldController setElectionPHash:]
+ -[SCDAHoldController setEndingHandler:]
+ -[SCDAHoldController setExpectedSenderIdsId:]
+ -[SCDAHoldController setHoldWatchdogTimeout:]
+ -[SCDAHoldController setOnRelease:]
+ -[SCDAHoldController setQueue:]
+ -[SCDAHoldController setWatchdog:]
+ -[SCDAHoldController watchdog]
+ -[SCDAInstrumentation logCDAElectionDecisionMade:withDecision:withPreviousDecision:timeSincePreviousDecision:withWinningDevice:withThisDevice:withParticipants:withRawScore:withConfidence:withBoost:withCdaId:currentRequestId:withTimestamp:]
+ -[SCDAMonitor _acknowledgeHoldConfirmationFromSenderIdsId:electionPHash:]
+ -[SCDAMonitor _engageRoutingTargetHoldIfEligible]
+ -[SCDAMonitor _enterPendingIfBeginIsInFlight]
+ -[SCDAMonitor _init]
+ -[SCDAMonitor _observeNotHolding]
+ -[SCDAMonitor _postedBeginGeneration]
+ -[SCDAMonitor _readsPublishedElectionData]
+ -[SCDAMonitor _replayEarlyConfirmations:]
+ -[SCDAMonitor _replayEarlyReleases:]
+ -[SCDAMonitor _resultsSeen:generation:fromNotification:]
+ -[SCDAMonitor _runSyncOnMonitorQueue:]
+ -[SCDAMonitor capabilityDecider]
+ -[SCDAMonitor confirmRoutingTargetHoldWithStandbyVersion:confirmedPHash:launchIdentifier:fromSenderIdsId:]
+ -[SCDAMonitor deviceClassesInMostRecentElection]
+ -[SCDAMonitor deviceNameResolver]
+ -[SCDAMonitor holdAcknowledger]
+ -[SCDAMonitor initForTestingWithHoldCoordinator:]
+ -[SCDAMonitor releaseRoutingTargetHoldAsWon:fromSenderIdsId:]
+ -[SCDAMonitor setCapabilityDecider:]
+ -[SCDAMonitor setDeviceNameResolver:]
+ -[SCDAMonitor setHoldAcknowledger:]
+ -[SCDAMonitor setStandbyAbandonedObserver:]
+ -[SCDAMonitor standbyAbandonedObserver]
+ -[SCDANotifyObserver postedStateOnQueue]
+ -[SCDARecord generateAirPodsConfidence]
+ -[SCDARecord generateAirPodsMediaPlayingConfidence]
+ -[SCDARecord idsDeviceID]
+ -[SCDARecord isInEarMediaPlayingTrump]
+ -[SCDARecord setIdsDeviceID:]
+ -[SCDARecord(InternalDebug) debugDeviceDescription]
+ -[SCDARoutingTargetReleaseObserver .cxx_destruct]
+ -[SCDARoutingTargetReleaseObserver callbackQueue]
+ -[SCDARoutingTargetReleaseObserver dealloc]
+ -[SCDARoutingTargetReleaseObserver delegate]
+ -[SCDARoutingTargetReleaseObserver initWithDelegate:]
+ -[SCDARoutingTargetReleaseObserver observing]
+ -[SCDARoutingTargetReleaseObserver setCallbackQueue:]
+ -[SCDARoutingTargetReleaseObserver setObserving:]
+ -[SCDARoutingTargetReleaseObserver startObserving]
+ -[SCDARoutingTargetReleaseObserver stopObserving]
+ -[SCDAStandbyAnnouncer .cxx_destruct]
+ -[SCDAStandbyAnnouncer _enqueueLocked:]
+ -[SCDAStandbyAnnouncer _isCurrentGeneration:]
+ -[SCDAStandbyAnnouncer _releaseOrphanedQueueLocked]
+ -[SCDAStandbyAnnouncer init]
+ -[SCDAStandbyAnnouncer isListening]
+ -[SCDAStandbyAnnouncer notifyStandbyDidBeginForElection:]
+ -[SCDAStandbyAnnouncer notifyStandbyDidEndForElection:reason:]
+ -[SCDAStandbyAnnouncer openStandbyIdentity]
+ -[SCDAStandbyAnnouncer removeListener:]
+ -[SCDAStandbyAnnouncer setListener:deliverOn:]
+ -[SCDAStandbyHoldCoordinator .cxx_destruct]
+ -[SCDAStandbyHoldCoordinator _observeHoldEndings]
+ -[SCDAStandbyHoldCoordinator answerLossWithHoldEngaged:generation:]
+ -[SCDAStandbyHoldCoordinator cancelAnyHold]
+ -[SCDAStandbyHoldCoordinator cancelHoldForGeneration:]
+ -[SCDAStandbyHoldCoordinator capabilityDecider]
+ -[SCDAStandbyHoldCoordinator confirmHoldWithStandbyVersion:confirmedPHash:launchIdentifier:fromSenderIdsId:]
+ -[SCDAStandbyHoldCoordinator engageHoldIfEligibleInCandidates:generation:onRelease:]
+ -[SCDAStandbyHoldCoordinator initWithHoldController:]
+ -[SCDAStandbyHoldCoordinator init]
+ -[SCDAStandbyHoldCoordinator isHolding]
+ -[SCDAStandbyHoldCoordinator notHoldingHandler]
+ -[SCDAStandbyHoldCoordinator releaseHoldAsWon:fromSenderIdsId:]
+ -[SCDAStandbyHoldCoordinator setCapabilityDecider:]
+ -[SCDAStandbyHoldCoordinator setNotHoldingHandler:]
+ -[SCDAStandbyHoldDecision .cxx_destruct]
+ -[SCDAStandbyHoldDecision action]
+ -[SCDAStandbyHoldDecision confirmationMatcher]
+ -[SCDAStandbyHoldDecision initWithAction:confirmationMatcher:]
+ -[SCDAStandbyObserver .cxx_destruct]
+ -[SCDAStandbyObserver _initWithAnnouncer:]
+ -[SCDAStandbyObserver _listener]
+ -[SCDAStandbyObserver deliveryQueueForTesting]
+ -[SCDAStandbyObserver initForTestingWithAnnouncer:]
+ -[SCDAStandbyObserver removeListener:]
+ -[SCDAStandbyObserver scdaStandbyDidBeginForElection:]
+ -[SCDAStandbyObserver scdaStandbyDidEndForElection:reason:]
+ -[SCDAStandbyObserver setListener:]
+ GCC_except_table1000
+ GCC_except_table1003
+ GCC_except_table1029
+ GCC_except_table1039
+ GCC_except_table1080
+ GCC_except_table1171
+ GCC_except_table1227
+ GCC_except_table1231
+ GCC_except_table1236
+ GCC_except_table1263
+ GCC_except_table1307
+ GCC_except_table1327
+ GCC_except_table1348
+ GCC_except_table1415
+ GCC_except_table1416
+ GCC_except_table1533
+ GCC_except_table1536
+ GCC_except_table1548
+ GCC_except_table1581
+ GCC_except_table1585
+ GCC_except_table1589
+ GCC_except_table1675
+ GCC_except_table1676
+ GCC_except_table1682
+ GCC_except_table249
+ GCC_except_table255
+ GCC_except_table520
+ GCC_except_table62
+ GCC_except_table756
+ GCC_except_table765
+ GCC_except_table946
+ GCC_except_table991
+ GCC_except_table995
+ _CFBooleanGetTypeID
+ _CFBooleanGetValue
+ _CFGetTypeID
+ _CFNotificationCenterRemoveEveryObserver
+ _CFRelease
+ _IDSLibraryCore.frameworkLibrary
+ _OBJC_CLASS_$_NSMutableOrderedSet
+ _OBJC_CLASS_$_NSXPCConnection
+ _OBJC_CLASS_$_NSXPCInterface
+ _OBJC_CLASS_$_NSXPCListener
+ _OBJC_CLASS_$_OS_dispatch_queue
+ _OBJC_CLASS_$_SCDACapabilityHoldAcknowledger
+ _OBJC_CLASS_$_SCDACapabilityHoldDecider
+ _OBJC_CLASS_$_SCDADeviceNameInfo
+ _OBJC_CLASS_$_SCDADeviceRoutingPriority
+ _OBJC_CLASS_$_SCDAEarlyHoldConfirmation
+ _OBJC_CLASS_$_SCDAElectionCandidate
+ _OBJC_CLASS_$_SCDAElectionDataPublisher
+ _OBJC_CLASS_$_SCDAElectionIdentity
+ _OBJC_CLASS_$_SCDAElectionLedger
+ _OBJC_CLASS_$_SCDAElectionLedgerEntry
+ _OBJC_CLASS_$_SCDAElectionLedgerPublisher
+ _OBJC_CLASS_$_SCDAElectionLedgerReceiver
+ _OBJC_CLASS_$_SCDAElectionLedgerWaiter
+ _OBJC_CLASS_$_SCDAElectionOutcome
+ _OBJC_CLASS_$_SCDAFeatureFlags
+ _OBJC_CLASS_$_SCDAHoldConfirmationMatcher
+ _OBJC_CLASS_$_SCDAHoldController
+ _OBJC_CLASS_$_SCDARoutingTargetReleaseObserver
+ _OBJC_CLASS_$_SCDAStandbyAnnouncer
+ _OBJC_CLASS_$_SCDAStandbyHoldCoordinator
+ _OBJC_CLASS_$_SCDAStandbyHoldDecision
+ _OBJC_CLASS_$_SCDAStandbyObserver
+ _OBJC_CLASS_$__TtCs12_SwiftObject
+ _OBJC_IVAR_$_SCDACoordinator._advertisesEmergencyContinuation
+ _OBJC_IVAR_$_SCDACoordinator._coordinatorStandbyIdentity
+ _OBJC_IVAR_$_SCDACoordinator._currentElectionIdentity
+ _OBJC_IVAR_$_SCDACoordinator._electionDataPublisher
+ _OBJC_IVAR_$_SCDACoordinator._electionLedgerOverride
+ _OBJC_IVAR_$_SCDACoordinator._electionLedgerPublisher
+ _OBJC_IVAR_$_SCDACoordinator._hasDecidedEmergencyContinuation
+ _OBJC_IVAR_$_SCDACoordinator._incomingMediaPlaying
+ _OBJC_IVAR_$_SCDACoordinator._isElectionIdentityHeldForStandby
+ _OBJC_IVAR_$_SCDACoordinator._pendingLedgerElectionId
+ _OBJC_IVAR_$_SCDACoordinator._pendingStandbyAnswerTimer
+ _OBJC_IVAR_$_SCDACoordinator._pendingStandbyGeneration
+ _OBJC_IVAR_$_SCDACoordinator._pendingStandbyTimer
+ _OBJC_IVAR_$_SCDACoordinator._routingTargetReleaseObserver
+ _OBJC_IVAR_$_SCDACoordinator._standbyAnswerDeadline
+ _OBJC_IVAR_$_SCDADevice._idsDeviceID
+ _OBJC_IVAR_$_SCDADeviceNameInfo._deviceName
+ _OBJC_IVAR_$_SCDADeviceNameInfo._roomName
+ _OBJC_IVAR_$_SCDAEarlyHoldConfirmation._confirmedPHash
+ _OBJC_IVAR_$_SCDAEarlyHoldConfirmation._launchIdentifier
+ _OBJC_IVAR_$_SCDAEarlyHoldConfirmation._senderIdsId
+ _OBJC_IVAR_$_SCDAEarlyHoldConfirmation._standbyVersion
+ _OBJC_IVAR_$_SCDAElectionCandidate._deviceClass
+ _OBJC_IVAR_$_SCDAElectionCandidate._deviceGroup
+ _OBJC_IVAR_$_SCDAElectionCandidate._deviceName
+ _OBJC_IVAR_$_SCDAElectionCandidate._goodnessScore
+ _OBJC_IVAR_$_SCDAElectionCandidate._idsIdentifier
+ _OBJC_IVAR_$_SCDAElectionCandidate._isLocalDevice
+ _OBJC_IVAR_$_SCDAElectionCandidate._isWinner
+ _OBJC_IVAR_$_SCDAElectionCandidate._pHash
+ _OBJC_IVAR_$_SCDAElectionCandidate._productType
+ _OBJC_IVAR_$_SCDAElectionCandidate._roomName
+ _OBJC_IVAR_$_SCDAElectionCandidate._userConfidence
+ _OBJC_IVAR_$_SCDAElectionIdentity._rawValue
+ _OBJC_IVAR_$_SCDAElectionLedger._activationKindOrder
+ _OBJC_IVAR_$_SCDAElectionLedger._activationKinds
+ _OBJC_IVAR_$_SCDAElectionLedger._clock
+ _OBJC_IVAR_$_SCDAElectionLedger._decisionTimeout
+ _OBJC_IVAR_$_SCDAElectionLedger._entries
+ _OBJC_IVAR_$_SCDAElectionLedger._evictedIdentities
+ _OBJC_IVAR_$_SCDAElectionLedger._isInvalidated
+ _OBJC_IVAR_$_SCDAElectionLedger._promotionWindow
+ _OBJC_IVAR_$_SCDAElectionLedger._provisionalIdentity
+ _OBJC_IVAR_$_SCDAElectionLedger._standbyAnnouncer
+ _OBJC_IVAR_$_SCDAElectionLedger._stateQueue
+ _OBJC_IVAR_$_SCDAElectionLedger._timer
+ _OBJC_IVAR_$_SCDAElectionLedgerEntry._deadlineContinuousNanos
+ _OBJC_IVAR_$_SCDAElectionLedgerEntry._identity
+ _OBJC_IVAR_$_SCDAElectionLedgerEntry._outcome
+ _OBJC_IVAR_$_SCDAElectionLedgerEntry._resolvedAtContinuousNanos
+ _OBJC_IVAR_$_SCDAElectionLedgerEntry._state
+ _OBJC_IVAR_$_SCDAElectionLedgerEntry._waiters
+ _OBJC_IVAR_$_SCDAElectionLedgerPublisher._connection
+ _OBJC_IVAR_$_SCDAElectionLedgerPublisher._replayHistory
+ _OBJC_IVAR_$_SCDAElectionLedgerPublisher._requiresPeerVerification
+ _OBJC_IVAR_$_SCDAElectionLedgerPublisher._stateQueue
+ _OBJC_IVAR_$_SCDAElectionLedgerReceiver._connections
+ _OBJC_IVAR_$_SCDAElectionLedgerReceiver._deliveryQueue
+ _OBJC_IVAR_$_SCDAElectionLedgerReceiver._isTornDown
+ _OBJC_IVAR_$_SCDAElectionLedgerReceiver._ledger
+ _OBJC_IVAR_$_SCDAElectionLedgerReceiver._listener
+ _OBJC_IVAR_$_SCDAElectionLedgerReceiver._requiresPeerEntitlement
+ _OBJC_IVAR_$_SCDAElectionLedgerReceiver._stateQueue
+ _OBJC_IVAR_$_SCDAElectionLedgerWaiter._decisionBlock
+ _OBJC_IVAR_$_SCDAElectionLedgerWaiter._deliveryQueue
+ _OBJC_IVAR_$_SCDAElectionLedgerWaiter._detail
+ _OBJC_IVAR_$_SCDAElectionLedgerWaiter._reason
+ _OBJC_IVAR_$_SCDAElectionLedgerWaiter._registeredAtContinuousNanos
+ _OBJC_IVAR_$_SCDAElectionOutcome._candidates
+ _OBJC_IVAR_$_SCDAElectionOutcome._didWin
+ _OBJC_IVAR_$_SCDAElectionOutcome._electionId
+ _OBJC_IVAR_$_SCDAElectionOutcome._identity
+ _OBJC_IVAR_$_SCDAElectionOutcome._resolvedAtContinuousNanos
+ _OBJC_IVAR_$_SCDAHoldController._confirmationDeadline
+ _OBJC_IVAR_$_SCDAHoldController._confirmationMatcher
+ _OBJC_IVAR_$_SCDAHoldController._confirmationTimer
+ _OBJC_IVAR_$_SCDAHoldController._currentGeneration
+ _OBJC_IVAR_$_SCDAHoldController._electionPHash
+ _OBJC_IVAR_$_SCDAHoldController._endingHandler
+ _OBJC_IVAR_$_SCDAHoldController._expectedSenderIdsId
+ _OBJC_IVAR_$_SCDAHoldController._holdWatchdogTimeout
+ _OBJC_IVAR_$_SCDAHoldController._onRelease
+ _OBJC_IVAR_$_SCDAHoldController._queue
+ _OBJC_IVAR_$_SCDAHoldController._watchdog
+ _OBJC_IVAR_$_SCDAMonitor._deviceNameResolver
+ _OBJC_IVAR_$_SCDAMonitor._earlyConfirmations
+ _OBJC_IVAR_$_SCDAMonitor._earlyReleasesBySender
+ _OBJC_IVAR_$_SCDAMonitor._holdAcknowledger
+ _OBJC_IVAR_$_SCDAMonitor._holdCoordinator
+ _OBJC_IVAR_$_SCDAMonitor._lastBeginGeneration
+ _OBJC_IVAR_$_SCDAMonitor._mostRecentElectionData
+ _OBJC_IVAR_$_SCDAMonitor._standbyAbandonedObserver
+ _OBJC_IVAR_$_SCDARecord._idsDeviceID
+ _OBJC_IVAR_$_SCDARoutingTargetReleaseObserver._callbackQueue
+ _OBJC_IVAR_$_SCDARoutingTargetReleaseObserver._delegate
+ _OBJC_IVAR_$_SCDARoutingTargetReleaseObserver._observing
+ _OBJC_IVAR_$_SCDAStandbyAnnouncer._deliveryQueue
+ _OBJC_IVAR_$_SCDAStandbyAnnouncer._generation
+ _OBJC_IVAR_$_SCDAStandbyAnnouncer._listener
+ _OBJC_IVAR_$_SCDAStandbyAnnouncer._lock
+ _OBJC_IVAR_$_SCDAStandbyAnnouncer._openIdentity
+ _OBJC_IVAR_$_SCDAStandbyHoldCoordinator._capabilityDecider
+ _OBJC_IVAR_$_SCDAStandbyHoldCoordinator._decidedGeneration
+ _OBJC_IVAR_$_SCDAStandbyHoldCoordinator._decidedWinnerIdsId
+ _OBJC_IVAR_$_SCDAStandbyHoldCoordinator._holdController
+ _OBJC_IVAR_$_SCDAStandbyHoldCoordinator._notHoldingHandler
+ _OBJC_IVAR_$_SCDAStandbyHoldDecision._action
+ _OBJC_IVAR_$_SCDAStandbyHoldDecision._confirmationMatcher
+ _OBJC_IVAR_$_SCDAStandbyObserver._announcer
+ _OBJC_IVAR_$_SCDAStandbyObserver._deliveryQueue
+ _OBJC_IVAR_$_SCDAStandbyObserver._listener
+ _OBJC_METACLASS_$_SCDACapabilityHoldAcknowledger
+ _OBJC_METACLASS_$_SCDACapabilityHoldDecider
+ _OBJC_METACLASS_$_SCDADeviceNameInfo
+ _OBJC_METACLASS_$_SCDADeviceRoutingPriority
+ _OBJC_METACLASS_$_SCDAEarlyHoldConfirmation
+ _OBJC_METACLASS_$_SCDAElectionCandidate
+ _OBJC_METACLASS_$_SCDAElectionDataPublisher
+ _OBJC_METACLASS_$_SCDAElectionIdentity
+ _OBJC_METACLASS_$_SCDAElectionLedger
+ _OBJC_METACLASS_$_SCDAElectionLedgerEntry
+ _OBJC_METACLASS_$_SCDAElectionLedgerPublisher
+ _OBJC_METACLASS_$_SCDAElectionLedgerReceiver
+ _OBJC_METACLASS_$_SCDAElectionLedgerWaiter
+ _OBJC_METACLASS_$_SCDAElectionOutcome
+ _OBJC_METACLASS_$_SCDAFeatureFlags
+ _OBJC_METACLASS_$_SCDAHoldConfirmationMatcher
+ _OBJC_METACLASS_$_SCDAHoldController
+ _OBJC_METACLASS_$_SCDARoutingTargetReleaseObserver
+ _OBJC_METACLASS_$_SCDAStandbyAnnouncer
+ _OBJC_METACLASS_$_SCDAStandbyHoldCoordinator
+ _OBJC_METACLASS_$_SCDAStandbyHoldDecision
+ _OBJC_METACLASS_$_SCDAStandbyObserver
+ _OBJC_METACLASS_$__TtCs12_SwiftObject
+ _OUTLINED_FUNCTION_0
+ _OUTLINED_FUNCTION_1
+ _OUTLINED_FUNCTION_10
+ _OUTLINED_FUNCTION_100
+ _OUTLINED_FUNCTION_101
+ _OUTLINED_FUNCTION_102
+ _OUTLINED_FUNCTION_103
+ _OUTLINED_FUNCTION_104
+ _OUTLINED_FUNCTION_105
+ _OUTLINED_FUNCTION_106
+ _OUTLINED_FUNCTION_107
+ _OUTLINED_FUNCTION_108
+ _OUTLINED_FUNCTION_109
+ _OUTLINED_FUNCTION_11
+ _OUTLINED_FUNCTION_110
+ _OUTLINED_FUNCTION_111
+ _OUTLINED_FUNCTION_112
+ _OUTLINED_FUNCTION_113
+ _OUTLINED_FUNCTION_114
+ _OUTLINED_FUNCTION_115
+ _OUTLINED_FUNCTION_116
+ _OUTLINED_FUNCTION_117
+ _OUTLINED_FUNCTION_118
+ _OUTLINED_FUNCTION_119
+ _OUTLINED_FUNCTION_12
+ _OUTLINED_FUNCTION_120
+ _OUTLINED_FUNCTION_121
+ _OUTLINED_FUNCTION_122
+ _OUTLINED_FUNCTION_123
+ _OUTLINED_FUNCTION_124
+ _OUTLINED_FUNCTION_125
+ _OUTLINED_FUNCTION_126
+ _OUTLINED_FUNCTION_127
+ _OUTLINED_FUNCTION_128
+ _OUTLINED_FUNCTION_129
+ _OUTLINED_FUNCTION_13
+ _OUTLINED_FUNCTION_130
+ _OUTLINED_FUNCTION_131
+ _OUTLINED_FUNCTION_132
+ _OUTLINED_FUNCTION_133
+ _OUTLINED_FUNCTION_134
+ _OUTLINED_FUNCTION_135
+ _OUTLINED_FUNCTION_136
+ _OUTLINED_FUNCTION_137
+ _OUTLINED_FUNCTION_138
+ _OUTLINED_FUNCTION_139
+ _OUTLINED_FUNCTION_14
+ _OUTLINED_FUNCTION_140
+ _OUTLINED_FUNCTION_141
+ _OUTLINED_FUNCTION_142
+ _OUTLINED_FUNCTION_143
+ _OUTLINED_FUNCTION_144
+ _OUTLINED_FUNCTION_145
+ _OUTLINED_FUNCTION_146
+ _OUTLINED_FUNCTION_147
+ _OUTLINED_FUNCTION_148
+ _OUTLINED_FUNCTION_149
+ _OUTLINED_FUNCTION_15
+ _OUTLINED_FUNCTION_150
+ _OUTLINED_FUNCTION_151
+ _OUTLINED_FUNCTION_152
+ _OUTLINED_FUNCTION_153
+ _OUTLINED_FUNCTION_154
+ _OUTLINED_FUNCTION_155
+ _OUTLINED_FUNCTION_156
+ _OUTLINED_FUNCTION_157
+ _OUTLINED_FUNCTION_158
+ _OUTLINED_FUNCTION_159
+ _OUTLINED_FUNCTION_16
+ _OUTLINED_FUNCTION_160
+ _OUTLINED_FUNCTION_17
+ _OUTLINED_FUNCTION_18
+ _OUTLINED_FUNCTION_19
+ _OUTLINED_FUNCTION_2
+ _OUTLINED_FUNCTION_20
+ _OUTLINED_FUNCTION_21
+ _OUTLINED_FUNCTION_22
+ _OUTLINED_FUNCTION_23
+ _OUTLINED_FUNCTION_24
+ _OUTLINED_FUNCTION_25
+ _OUTLINED_FUNCTION_26
+ _OUTLINED_FUNCTION_27
+ _OUTLINED_FUNCTION_28
+ _OUTLINED_FUNCTION_29
+ _OUTLINED_FUNCTION_3
+ _OUTLINED_FUNCTION_30
+ _OUTLINED_FUNCTION_31
+ _OUTLINED_FUNCTION_32
+ _OUTLINED_FUNCTION_33
+ _OUTLINED_FUNCTION_34
+ _OUTLINED_FUNCTION_35
+ _OUTLINED_FUNCTION_36
+ _OUTLINED_FUNCTION_37
+ _OUTLINED_FUNCTION_38
+ _OUTLINED_FUNCTION_39
+ _OUTLINED_FUNCTION_4
+ _OUTLINED_FUNCTION_40
+ _OUTLINED_FUNCTION_41
+ _OUTLINED_FUNCTION_42
+ _OUTLINED_FUNCTION_43
+ _OUTLINED_FUNCTION_44
+ _OUTLINED_FUNCTION_45
+ _OUTLINED_FUNCTION_46
+ _OUTLINED_FUNCTION_47
+ _OUTLINED_FUNCTION_48
+ _OUTLINED_FUNCTION_49
+ _OUTLINED_FUNCTION_5
+ _OUTLINED_FUNCTION_50
+ _OUTLINED_FUNCTION_51
+ _OUTLINED_FUNCTION_52
+ _OUTLINED_FUNCTION_53
+ _OUTLINED_FUNCTION_54
+ _OUTLINED_FUNCTION_55
+ _OUTLINED_FUNCTION_56
+ _OUTLINED_FUNCTION_57
+ _OUTLINED_FUNCTION_58
+ _OUTLINED_FUNCTION_59
+ _OUTLINED_FUNCTION_6
+ _OUTLINED_FUNCTION_60
+ _OUTLINED_FUNCTION_61
+ _OUTLINED_FUNCTION_62
+ _OUTLINED_FUNCTION_63
+ _OUTLINED_FUNCTION_64
+ _OUTLINED_FUNCTION_65
+ _OUTLINED_FUNCTION_66
+ _OUTLINED_FUNCTION_67
+ _OUTLINED_FUNCTION_68
+ _OUTLINED_FUNCTION_69
+ _OUTLINED_FUNCTION_7
+ _OUTLINED_FUNCTION_70
+ _OUTLINED_FUNCTION_71
+ _OUTLINED_FUNCTION_72
+ _OUTLINED_FUNCTION_73
+ _OUTLINED_FUNCTION_74
+ _OUTLINED_FUNCTION_75
+ _OUTLINED_FUNCTION_76
+ _OUTLINED_FUNCTION_77
+ _OUTLINED_FUNCTION_78
+ _OUTLINED_FUNCTION_79
+ _OUTLINED_FUNCTION_8
+ _OUTLINED_FUNCTION_80
+ _OUTLINED_FUNCTION_81
+ _OUTLINED_FUNCTION_82
+ _OUTLINED_FUNCTION_83
+ _OUTLINED_FUNCTION_84
+ _OUTLINED_FUNCTION_85
+ _OUTLINED_FUNCTION_86
+ _OUTLINED_FUNCTION_87
+ _OUTLINED_FUNCTION_88
+ _OUTLINED_FUNCTION_89
+ _OUTLINED_FUNCTION_9
+ _OUTLINED_FUNCTION_90
+ _OUTLINED_FUNCTION_91
+ _OUTLINED_FUNCTION_92
+ _OUTLINED_FUNCTION_93
+ _OUTLINED_FUNCTION_94
+ _OUTLINED_FUNCTION_95
+ _OUTLINED_FUNCTION_96
+ _OUTLINED_FUNCTION_97
+ _OUTLINED_FUNCTION_98
+ _OUTLINED_FUNCTION_99
+ _SCDACanHandleEmergencyFlow
+ _SCDACanHostCarPlaySession
+ _SCDADecodeBoundedInt
+ _SCDADeviceClassDisplayName
+ _SCDADeviceRoutingDomainIdentifier
+ _SCDAElectionActivationKindArbitrates
+ _SCDAElectionActivationKindConflict
+ _SCDAElectionActivationKindDescription
+ _SCDAElectionActivationKindMissing
+ _SCDAElectionActivationKindSetConflictHandlerForTesting
+ _SCDAElectionDataKeyGeneration
+ _SCDAElectionDataKeyResults
+ _SCDAElectionEntryKeyDeviceClass
+ _SCDAElectionEntryKeyDeviceGroup
+ _SCDAElectionEntryKeyDeviceName
+ _SCDAElectionEntryKeyGoodness
+ _SCDAElectionEntryKeyIdsIdentifier
+ _SCDAElectionEntryKeyIsLocalDevice
+ _SCDAElectionEntryKeyIsWinner
+ _SCDAElectionEntryKeyPHash
+ _SCDAElectionEntryKeyProductType
+ _SCDAElectionEntryKeyRoomName
+ _SCDAElectionEntryKeyUserConfidence
+ _SCDAElectionIdentityMissing
+ _SCDAElectionIdentityReplaced
+ _SCDAElectionIdentitySetMissingHandlerForTesting
+ _SCDAElectionIdentitySetReplacedHandlerForTesting
+ _SCDAElectionLedgerAllowEntitlement
+ _SCDAElectionLedgerContinuousNanos
+ _SCDAElectionLedgerContinuousNanos.onceToken
+ _SCDAElectionLedgerContinuousNanos.timebase
+ _SCDAElectionLedgerDefaultDecisionTimeout
+ _SCDAElectionLedgerDefaultPromotionWindow
+ _SCDAElectionLedgerHistoryMaxAge
+ _SCDAElectionLedgerHistoryMaxCount
+ _SCDAElectionLedgerMachServiceName
+ _SCDAElectionLedgerPeerHasEntitlement
+ _SCDAElectionLedgerPublisherReplayHistoryMaxCount
+ _SCDAElectionLedgerTransportAllowedClasses
+ _SCDAElectionOriginDescription
+ _SCDAElectionWaitReasonDescription
+ _SCDAFeatureFlagSetOverride
+ _SCDAFeatureFlagValue
+ _SCDAHoldDefaultWatchdogTimeout
+ _SCDAHoldResultDescription
+ _SCDALiveReceivers
+ _SCDALiveReceivers.liveReceivers
+ _SCDALiveReceivers.onceToken
+ _SCDALivenessOutcome
+ _SCDAPostRoutingTargetRelease
+ _SCDAPostRoutingTargetRelease.lostToken
+ _SCDAPostRoutingTargetRelease.onceToken
+ _SCDAPostRoutingTargetRelease.wonToken
+ _SCDAPostStandbyAbandoned
+ _SCDAPostStandbyAbandoned.abandonedToken
+ _SCDAPostStandbyAbandoned.onceToken
+ _SCDARoutingTargetHoldEngagedGeneration
+ _SCDARoutingTargetHoldEngagedGeneration.engagedToken
+ _SCDARoutingTargetHoldEngagedGeneration.onceToken
+ _SCDARoutingTargetReleaseGeneration
+ _SCDARoutingTargetReleaseGeneration.lostToken
+ _SCDARoutingTargetReleaseGeneration.onceToken
+ _SCDARoutingTargetReleaseGeneration.wonToken
+ _SCDAStandbyEndReasonDescription
+ _SecTaskCopyValueForEntitlement
+ _SecTaskCreateWithAuditToken
+ __Block_copy
+ __Block_release
+ __DATA_SCDACapabilityHoldAcknowledger
+ __DATA_SCDACapabilityHoldDecider
+ __DATA_SCDAHoldConfirmationMatcher
+ __DATA__TtC26SiriCrossDeviceArbitration18CapabilityExchange
+ __DATA__TtC26SiriCrossDeviceArbitration19CapabilityPeerStore
+ __DATA__TtC26SiriCrossDeviceArbitration24LocalCapabilityPublisher
+ __INSTANCE_METHODS_SCDACapabilityHoldAcknowledger
+ __INSTANCE_METHODS_SCDACapabilityHoldDecider
+ __INSTANCE_METHODS_SCDAHoldConfirmationMatcher
+ __IVARS_SCDACapabilityHoldAcknowledger
+ __IVARS_SCDACapabilityHoldDecider
+ __IVARS_SCDAHoldConfirmationMatcher
+ __IVARS__TtC26SiriCrossDeviceArbitration18CapabilityExchange
+ __IVARS__TtC26SiriCrossDeviceArbitration19CapabilityPeerStore
+ __IVARS__TtC26SiriCrossDeviceArbitration24LocalCapabilityPublisher
+ __METACLASS_DATA_SCDACapabilityHoldAcknowledger
+ __METACLASS_DATA_SCDACapabilityHoldDecider
+ __METACLASS_DATA_SCDAHoldConfirmationMatcher
+ __METACLASS_DATA__TtC26SiriCrossDeviceArbitration18CapabilityExchange
+ __METACLASS_DATA__TtC26SiriCrossDeviceArbitration19CapabilityPeerStore
+ __METACLASS_DATA__TtC26SiriCrossDeviceArbitration24LocalCapabilityPublisher
+ __OBJC_$_CLASS_METHODS_SCDACoordinator(ElectionLedger|SiriDeviceRoutingStandby)
+ __OBJC_$_CLASS_METHODS_SCDADeviceRoutingPriority
+ __OBJC_$_CLASS_METHODS_SCDAElectionCandidate
+ __OBJC_$_CLASS_METHODS_SCDAElectionDataPublisher
+ __OBJC_$_CLASS_METHODS_SCDAElectionIdentity
+ __OBJC_$_CLASS_METHODS_SCDAElectionLedger
+ __OBJC_$_CLASS_METHODS_SCDAElectionLedgerPublisher
+ __OBJC_$_CLASS_METHODS_SCDAElectionLedgerReceiver
+ __OBJC_$_CLASS_METHODS_SCDAElectionOutcome
+ __OBJC_$_CLASS_METHODS_SCDAFeatureFlags
+ __OBJC_$_CLASS_METHODS_SCDAStandbyObserver
+ __OBJC_$_CLASS_PROP_LIST_SCDAElectionCandidate
+ __OBJC_$_CLASS_PROP_LIST_SCDAElectionIdentity
+ __OBJC_$_CLASS_PROP_LIST_SCDAElectionOutcome
+ __OBJC_$_INSTANCE_METHODS_SCDACoordinator(ElectionLedger|SiriDeviceRoutingStandby)
+ __OBJC_$_INSTANCE_METHODS_SCDADeviceNameInfo
+ __OBJC_$_INSTANCE_METHODS_SCDAEarlyHoldConfirmation
+ __OBJC_$_INSTANCE_METHODS_SCDAElectionCandidate
+ __OBJC_$_INSTANCE_METHODS_SCDAElectionDataPublisher
+ __OBJC_$_INSTANCE_METHODS_SCDAElectionIdentity
+ __OBJC_$_INSTANCE_METHODS_SCDAElectionLedger
+ __OBJC_$_INSTANCE_METHODS_SCDAElectionLedgerEntry
+ __OBJC_$_INSTANCE_METHODS_SCDAElectionLedgerPublisher
+ __OBJC_$_INSTANCE_METHODS_SCDAElectionLedgerReceiver
+ __OBJC_$_INSTANCE_METHODS_SCDAElectionLedgerWaiter
+ __OBJC_$_INSTANCE_METHODS_SCDAElectionOutcome
+ __OBJC_$_INSTANCE_METHODS_SCDAHoldController
+ __OBJC_$_INSTANCE_METHODS_SCDARoutingTargetReleaseObserver
+ __OBJC_$_INSTANCE_METHODS_SCDAStandbyAnnouncer
+ __OBJC_$_INSTANCE_METHODS_SCDAStandbyHoldCoordinator
+ __OBJC_$_INSTANCE_METHODS_SCDAStandbyHoldDecision
+ __OBJC_$_INSTANCE_METHODS_SCDAStandbyObserver
+ __OBJC_$_INSTANCE_VARIABLES_SCDADeviceNameInfo
+ __OBJC_$_INSTANCE_VARIABLES_SCDAEarlyHoldConfirmation
+ __OBJC_$_INSTANCE_VARIABLES_SCDAElectionCandidate
+ __OBJC_$_INSTANCE_VARIABLES_SCDAElectionIdentity
+ __OBJC_$_INSTANCE_VARIABLES_SCDAElectionLedger
+ __OBJC_$_INSTANCE_VARIABLES_SCDAElectionLedgerEntry
+ __OBJC_$_INSTANCE_VARIABLES_SCDAElectionLedgerPublisher
+ __OBJC_$_INSTANCE_VARIABLES_SCDAElectionLedgerReceiver
+ __OBJC_$_INSTANCE_VARIABLES_SCDAElectionLedgerWaiter
+ __OBJC_$_INSTANCE_VARIABLES_SCDAElectionOutcome
+ __OBJC_$_INSTANCE_VARIABLES_SCDAHoldController
+ __OBJC_$_INSTANCE_VARIABLES_SCDARoutingTargetReleaseObserver
+ __OBJC_$_INSTANCE_VARIABLES_SCDAStandbyAnnouncer
+ __OBJC_$_INSTANCE_VARIABLES_SCDAStandbyHoldCoordinator
+ __OBJC_$_INSTANCE_VARIABLES_SCDAStandbyHoldDecision
+ __OBJC_$_INSTANCE_VARIABLES_SCDAStandbyObserver
+ __OBJC_$_PROP_LIST_SCDADeviceNameInfo
+ __OBJC_$_PROP_LIST_SCDAEarlyHoldConfirmation
+ __OBJC_$_PROP_LIST_SCDAElectionCandidate
+ __OBJC_$_PROP_LIST_SCDAElectionIdentity
+ __OBJC_$_PROP_LIST_SCDAElectionLedger
+ __OBJC_$_PROP_LIST_SCDAElectionLedgerEntry
+ __OBJC_$_PROP_LIST_SCDAElectionLedgerPublisher
+ __OBJC_$_PROP_LIST_SCDAElectionLedgerReceiver
+ __OBJC_$_PROP_LIST_SCDAElectionLedgerWaiter
+ __OBJC_$_PROP_LIST_SCDAElectionOutcome
+ __OBJC_$_PROP_LIST_SCDAHoldController
+ __OBJC_$_PROP_LIST_SCDARoutingTargetReleaseObserver
+ __OBJC_$_PROP_LIST_SCDAStandbyAnnouncer
+ __OBJC_$_PROP_LIST_SCDAStandbyHoldCoordinator
+ __OBJC_$_PROP_LIST_SCDAStandbyHoldDecision
+ __OBJC_$_PROP_LIST_SCDAStandbyObserver
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_NSXPCListenerDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_SCDAStandbyAnnouncerListening
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SCDAElectionLedgerPublisherProtocol
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SCDAElectionLedgerReceiverProtocol
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SCDAHoldAcknowledging
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SCDAHoldConfirmationMatching
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SCDARoutingTargetReleaseHandling
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SCDAStandbyHoldDeciding
+ __OBJC_$_PROTOCOL_METHOD_TYPES_NSXPCListenerDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SCDAElectionLedgerPublisherProtocol
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SCDAElectionLedgerReceiverProtocol
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SCDAHoldAcknowledging
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SCDAHoldConfirmationMatching
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SCDARoutingTargetReleaseHandling
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SCDAStandbyAnnouncerListening
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SCDAStandbyHoldDeciding
+ __OBJC_$_PROTOCOL_REFS_NSXPCListenerDelegate
+ __OBJC_$_PROTOCOL_REFS_SCDAElectionLedgerPublisherProtocol
+ __OBJC_$_PROTOCOL_REFS_SCDAElectionLedgerReceiverProtocol
+ __OBJC_$_PROTOCOL_REFS_SCDAHoldAcknowledging
+ __OBJC_$_PROTOCOL_REFS_SCDAHoldConfirmationMatching
+ __OBJC_$_PROTOCOL_REFS_SCDARoutingTargetReleaseHandling
+ __OBJC_$_PROTOCOL_REFS_SCDAStandbyAnnouncerListening
+ __OBJC_$_PROTOCOL_REFS_SCDAStandbyHoldDeciding
+ __OBJC_CLASS_PROTOCOLS_$_SCDACoordinator(ElectionLedger|SiriDeviceRoutingStandby)
+ __OBJC_CLASS_PROTOCOLS_$_SCDAElectionCandidate
+ __OBJC_CLASS_PROTOCOLS_$_SCDAElectionIdentity
+ __OBJC_CLASS_PROTOCOLS_$_SCDAElectionLedgerPublisher
+ __OBJC_CLASS_PROTOCOLS_$_SCDAElectionLedgerReceiver
+ __OBJC_CLASS_PROTOCOLS_$_SCDAElectionOutcome
+ __OBJC_CLASS_PROTOCOLS_$_SCDAStandbyObserver
+ __OBJC_CLASS_RO_$_SCDADeviceNameInfo
+ __OBJC_CLASS_RO_$_SCDADeviceRoutingPriority
+ __OBJC_CLASS_RO_$_SCDAEarlyHoldConfirmation
+ __OBJC_CLASS_RO_$_SCDAElectionCandidate
+ __OBJC_CLASS_RO_$_SCDAElectionDataPublisher
+ __OBJC_CLASS_RO_$_SCDAElectionIdentity
+ __OBJC_CLASS_RO_$_SCDAElectionLedger
+ __OBJC_CLASS_RO_$_SCDAElectionLedgerEntry
+ __OBJC_CLASS_RO_$_SCDAElectionLedgerPublisher
+ __OBJC_CLASS_RO_$_SCDAElectionLedgerReceiver
+ __OBJC_CLASS_RO_$_SCDAElectionLedgerWaiter
+ __OBJC_CLASS_RO_$_SCDAElectionOutcome
+ __OBJC_CLASS_RO_$_SCDAFeatureFlags
+ __OBJC_CLASS_RO_$_SCDAHoldController
+ __OBJC_CLASS_RO_$_SCDARoutingTargetReleaseObserver
+ __OBJC_CLASS_RO_$_SCDAStandbyAnnouncer
+ __OBJC_CLASS_RO_$_SCDAStandbyHoldCoordinator
+ __OBJC_CLASS_RO_$_SCDAStandbyHoldDecision
+ __OBJC_CLASS_RO_$_SCDAStandbyObserver
+ __OBJC_LABEL_PROTOCOL_$_NSXPCListenerDelegate
+ __OBJC_LABEL_PROTOCOL_$_SCDAElectionLedgerPublisherProtocol
+ __OBJC_LABEL_PROTOCOL_$_SCDAElectionLedgerReceiverProtocol
+ __OBJC_LABEL_PROTOCOL_$_SCDAHoldAcknowledging
+ __OBJC_LABEL_PROTOCOL_$_SCDAHoldConfirmationMatching
+ __OBJC_LABEL_PROTOCOL_$_SCDARoutingTargetReleaseHandling
+ __OBJC_LABEL_PROTOCOL_$_SCDAStandbyAnnouncerListening
+ __OBJC_LABEL_PROTOCOL_$_SCDAStandbyHoldDeciding
+ __OBJC_METACLASS_RO_$_SCDADeviceNameInfo
+ __OBJC_METACLASS_RO_$_SCDADeviceRoutingPriority
+ __OBJC_METACLASS_RO_$_SCDAEarlyHoldConfirmation
+ __OBJC_METACLASS_RO_$_SCDAElectionCandidate
+ __OBJC_METACLASS_RO_$_SCDAElectionDataPublisher
+ __OBJC_METACLASS_RO_$_SCDAElectionIdentity
+ __OBJC_METACLASS_RO_$_SCDAElectionLedger
+ __OBJC_METACLASS_RO_$_SCDAElectionLedgerEntry
+ __OBJC_METACLASS_RO_$_SCDAElectionLedgerPublisher
+ __OBJC_METACLASS_RO_$_SCDAElectionLedgerReceiver
+ __OBJC_METACLASS_RO_$_SCDAElectionLedgerWaiter
+ __OBJC_METACLASS_RO_$_SCDAElectionOutcome
+ __OBJC_METACLASS_RO_$_SCDAFeatureFlags
+ __OBJC_METACLASS_RO_$_SCDAHoldController
+ __OBJC_METACLASS_RO_$_SCDARoutingTargetReleaseObserver
+ __OBJC_METACLASS_RO_$_SCDAStandbyAnnouncer
+ __OBJC_METACLASS_RO_$_SCDAStandbyHoldCoordinator
+ __OBJC_METACLASS_RO_$_SCDAStandbyHoldDecision
+ __OBJC_METACLASS_RO_$_SCDAStandbyObserver
+ __OBJC_PROTOCOL_$_NSXPCListenerDelegate
+ __OBJC_PROTOCOL_$_SCDAElectionLedgerPublisherProtocol
+ __OBJC_PROTOCOL_$_SCDAElectionLedgerReceiverProtocol
+ __OBJC_PROTOCOL_$_SCDAHoldAcknowledging
+ __OBJC_PROTOCOL_$_SCDAHoldConfirmationMatching
+ __OBJC_PROTOCOL_$_SCDARoutingTargetReleaseHandling
+ __OBJC_PROTOCOL_$_SCDAStandbyAnnouncerListening
+ __OBJC_PROTOCOL_$_SCDAStandbyHoldDeciding
+ __OBJC_PROTOCOL_REFERENCE_$_SCDAElectionLedgerPublisherProtocol
+ __OBJC_PROTOCOL_REFERENCE_$_SCDAElectionLedgerReceiverProtocol
+ __PROTOCOLS_SCDACapabilityHoldAcknowledger
+ __PROTOCOLS_SCDACapabilityHoldDecider
+ __PROTOCOLS_SCDAHoldConfirmationMatcher
+ __SCDABestIdsIdMatching
+ __SCDABestRoutingTargetIdsId
+ __SCDAHoldEngagedCallback
+ __SCDAReleaseLostCallback
+ __SCDAReleaseWonCallback
+ ___100-[SCDAElectionLedger _deliverDecision:on:identity:didWin:outcome:source:reason:detail:registeredAt:]_block_invoke
+ ___100-[SCDAHoldController confirmHoldWithStandbyVersion:confirmedPHash:launchIdentifier:fromSenderIdsId:]_block_invoke
+ ___106-[SCDAMonitor confirmRoutingTargetHoldWithStandbyVersion:confirmedPHash:launchIdentifier:fromSenderIdsId:]_block_invoke
+ ___136-[SCDAHoldController evaluateAndHoldIfNeededWithEligibility:generation:expectedSenderIdsId:confirmationMatcher:electionPHash:onRelease:]_block_invoke
+ ___239-[SCDAInstrumentation logCDAElectionDecisionMade:withDecision:withPreviousDecision:timeSincePreviousDecision:withWinningDevice:withThisDevice:withParticipants:withRawScore:withConfidence:withBoost:withCdaId:currentRequestId:withTimestamp:]_block_invoke
+ ___29-[SCDAElectionLedger dealloc]_block_invoke
+ ___31-[SCDAHoldController isHolding]_block_invoke
+ ___32-[SCDAElectionLedger entryCount]_block_invoke
+ ___32-[SCDAElectionLedger invalidate]_block_invoke
+ ___33-[SCDAMonitor _observeNotHolding]_block_invoke
+ ___34+[SCDAElectionLedger sharedLedger]_block_invoke
+ ___35-[SCDAElectionLedger _pruneHistory]_block_invoke
+ ___36-[SCDACoordinator initWithDelegate:]_block_invoke_2
+ ___36-[SCDAElectionLedger recordOutcome:]_block_invoke
+ ___36-[SCDAMonitor _replayEarlyReleases:]_block_invoke
+ ___37+[SCDAStandbyObserver sharedObserver]_block_invoke
+ ___38-[SCDAElectionLedger debugDescription]_block_invoke
+ ___38-[SCDAElectionLedger evaluateTimeouts]_block_invoke
+ ___39-[SCDAMonitor _registerForMyriadEvents]_block_invoke
+ ___39-[SCDAStandbyAnnouncer _enqueueLocked:]_block_invoke
+ ___40-[SCDAElectionLedgerPublisher _receiver]_block_invoke
+ ___40-[SCDAElectionLedgerReceiver invalidate]_block_invoke
+ ___41-[SCDAElectionLedgerPublisher invalidate]_block_invoke
+ ___43-[SCDAHoldController _startWatchdogOnQueue]_block_invoke
+ ___44-[SCDAElectionLedger outstandingWaiterCount]_block_invoke
+ ___44-[SCDAHoldController isAwaitingConfirmation]_block_invoke
+ ___46-[SCDAStandbyAnnouncer setListener:deliverOn:]_block_invoke
+ ___47-[SCDAElectionLedger recordProvisionalOutcome:]_block_invoke
+ ___47-[SCDAHoldController postDeclineForGeneration:]_block_invoke
+ ___47-[SCDAHoldController postEngagedForGeneration:]_block_invoke
+ ___48-[SCDAMonitor deviceClassesInMostRecentElection]_block_invoke
+ ___49-[SCDAMonitor _engageRoutingTargetHoldIfEligible]_block_invoke
+ ___49-[SCDAStandbyHoldCoordinator _observeHoldEndings]_block_invoke
+ ___51-[SCDAElectionLedger registeredActivationKindCount]_block_invoke
+ ___51-[SCDAHoldController releaseHoldLocallyWithResult:]_block_invoke
+ ___52-[SCDAElectionLedger setActivationKind:forElection:]_block_invoke
+ ___52-[SCDAElectionLedgerPublisher _configureConnection:]_block_invoke
+ ___52-[SCDAElectionLedgerPublisher flushPendingPublishes]_block_invoke
+ ___53-[SCDAElectionLedgerReceiver _isTornDownSynchronized]_block_invoke
+ ___53-[SCDAElectionLedgerReceiver connectedPublisherCount]_block_invoke
+ ___54-[SCDAElectionLedgerReceiver waitForDeliveredOutcomes]_block_invoke
+ ___54-[SCDAHoldController releaseHoldLocallyForGeneration:]_block_invoke
+ ___56-[SCDAAssistantPreferences nextCapabilityLaunchSequence]_block_invoke
+ ___57-[SCDAElectionLedgerReceiver deliverOutcome:provisional:]_block_invoke
+ ___57-[SCDAStandbyAnnouncer notifyStandbyDidBeginForElection:]_block_invoke
+ ___58-[SCDAElectionLedgerPublisher publishOutcome:provisional:]_block_invoke
+ ___59-[SCDAElectionLedgerReceiver _requestReplayOverConnection:]_block_invoke
+ ___59-[SCDAElectionLedgerReceiver _requestReplayOverConnection:]_block_invoke_2
+ ___60-[SCDAHoldController releaseHoldWithResult:fromSenderIdsId:]_block_invoke
+ ___61-[SCDAElectionLedgerPublisher reconnectToEndpointForTesting:]_block_invoke
+ ___61-[SCDAMonitor releaseRoutingTargetHoldAsWon:fromSenderIdsId:]_block_invoke
+ ___62-[SCDAStandbyAnnouncer notifyStandbyDidEndForElection:reason:]_block_invoke
+ ___63-[SCDAElectionLedgerPublisher replayRetainedOutcomesWithReply:]_block_invoke
+ ___64-[SCDACoordinator(SiriDeviceRoutingStandby) _awaitStandbyAnswer]_block_invoke
+ ___64-[SCDAHoldController _startConfirmationTimerOnQueueWithMatcher:]_block_invoke
+ ___65-[SCDAElectionLedgerReceiver listener:shouldAcceptNewConnection:]_block_invoke
+ ___65-[SCDAElectionLedgerReceiver listener:shouldAcceptNewConnection:]_block_invoke_2
+ ___65-[SCDAElectionLedgerReceiver listener:shouldAcceptNewConnection:]_block_invoke_3
+ ___65-[SCDAElectionLedgerReceiver listener:shouldAcceptNewConnection:]_block_invoke_4
+ ___68-[SCDAElectionLedger initWithClock:decisionTimeout:promotionWindow:]_block_invoke
+ ___68-[SCDAElectionLedger initWithClock:decisionTimeout:promotionWindow:]_block_invoke_2
+ ___68-[SCDAElectionLedger resolveProvisionalOutcomeForElectionId:result:]_block_invoke
+ ___75+[SCDAElectionCandidate candidatesFromReplies:nameResolver:localDeviceWon:]_block_invoke
+ ___77-[SCDAElectionLedger decisionForElection:reason:detail:deliverOn:completion:]_block_invoke
+ ___80-[SCDAElectionLedgerPublisher publishProvisionalResolutionForElectionId:result:]_block_invoke
+ ___80-[SCDAElectionLedgerReceiver resolveProvisionalOutcomeForElectionId:holdResult:]_block_invoke
+ ___84-[SCDAStandbyHoldCoordinator engageHoldIfEligibleInCandidates:generation:onRelease:]_block_invoke
+ ___86-[SCDACoordinator(SiriDeviceRoutingStandby) _engageRoutingTargetStandbyForGeneration:]_block_invoke
+ ___89-[SCDACoordinator(SiriDeviceRoutingStandby) handleRoutingTargetHoldEngagedForGeneration:]_block_invoke
+ ___91-[SCDACoordinator(SiriDeviceRoutingStandby) handleRoutingTargetReleaseWithLost:generation:]_block_invoke
+ ___IDSLibraryCore_block_invoke
+ ___SCDAElectionLedgerContinuousNanos_block_invoke
+ ___SCDALiveReceivers_block_invoke
+ ___SCDAPostRoutingTargetRelease_block_invoke
+ ___SCDAPostStandbyAbandoned_block_invoke
+ ___SCDARoutingTargetHoldEngagedGeneration_block_invoke
+ ___SCDARoutingTargetReleaseGeneration_block_invoke
+ ____SCDABestRoutingTargetIdsId_block_invoke
+ ____SCDAEmergencyCapableIdsId_block_invoke
+ ____SCDAHoldEngagedCallback_block_invoke
+ ____SCDAReleaseLostCallback_block_invoke
+ ____SCDAReleaseWonCallback_block_invoke
+ ___block_descriptor_128_e8_32s40s48s56s64s72s80s88s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8
+ ___block_descriptor_32_e31_B16?0"SCDAElectionCandidate"8l
+ ___block_descriptor_32_e5_Q8?0l
+ ___block_descriptor_32_e61_q24?0"SCDAElectionLedgerEntry"8"SCDAElectionLedgerEntry"16l
+ ___block_descriptor_33_e31_B16?0"SCDAElectionCandidate"8l
+ ___block_descriptor_40_e8_32bs_e8_v16?0q8ls32l8
+ ___block_descriptor_40_e8_32s_e41_v16?0"<SCDAStandbyAnnouncerListening>"8ls32l8
+ ___block_descriptor_40_e8_32s_e42_B32?0"SCDAEarlyHoldConfirmation"8Q16^B24ls32l8
+ ___block_descriptor_40_e8_32w_e17_v16?0"NSArray"8lw32l8
+ ___block_descriptor_40_e8_32w_e21_v20?0"NSString"8S16lw32l8
+ ___block_descriptor_40_e8_32w_e24_v28?0"NSString"8S16q20lw32l8
+ ___block_descriptor_41_e8_32w_e5_v8?0lw32l8
+ ___block_descriptor_48_e8_32s40r_e35_v32?0"NSString"8"NSNumber"16^B24ls32l8r40l8
+ ___block_descriptor_48_e8_32s_e41_v16?0"<SCDAStandbyAnnouncerListening>"8ls32l8
+ ___block_descriptor_48_e8_32w40w_e5_v8?0lw32l8w40l8
+ ___block_descriptor_48_e8_32w_e8_v16?0q8lw32l8
+ ___block_descriptor_49_e8_32s40bs_e5_v8?0ls40l8s32l8
+ ___block_descriptor_49_e8_32s40s_e5_v8?0ls32l8s40l8
+ ___block_descriptor_49_e8_32s_e5_v8?0ls32l8
+ ___block_descriptor_56_e8_32s40s48r_e5_v8?0ls32l8s40l8r48l8
+ ___block_descriptor_56_e8_32s_e5_v8?0ls32l8
+ ___block_descriptor_57_e8_32s40s48r_e5_v8?0ls32l8s40l8r48l8
+ ___block_descriptor_64_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
+ ___block_descriptor_64_e8_32s40s48r_e5_v8?0ls32l8s40l8r48l8
+ ___block_descriptor_70_e8_32s40s48s56r_e5_v8?0ls32l8s40l8s48l8r56l8
+ ___block_descriptor_73_e8_32r40r48r56r64r_e27_v32?0"SCDARecord"8Q16^B24lr32l8r40l8r48l8r56l8r64l8
+ ___block_descriptor_80_e8_32s40s48s56bs_e5_v8?0ls32l8s56l8s40l8s48l8
+ ___block_descriptor_83_e8_32s40s48s56bs64r_e5_v8?0lr64l8s32l8s40l8s56l8s48l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___getIDSCopyLocalDeviceUniqueIDSymbolLoc_block_invoke
+ ___getWPHeySiriNeedsIdentitySymbolLoc_block_invoke
+ ___getWPHeySiriRPIdentitySymbolLoc_block_invoke
+ ___kCFBooleanTrue
+ ___swift_allocate_boxed_opaque_existential_1
+ ___swift_allocate_value_buffer
+ ___swift_async_cont_functlets
+ ___swift_async_entry_functlets
+ ___swift_async_ret_functlets
+ ___swift_closure_destructor
+ ___swift_closure_destructorTm
+ ___swift_destroy_boxed_opaque_existential_1
+ ___swift_destroy_boxed_opaque_existential_1Tm
+ ___swift_getEnumTagSinglePayload
+ ___swift_instantiateConcreteTypeFromMangledNameAbstractV2
+ ___swift_instantiateConcreteTypeFromMangledNameV2
+ ___swift_instantiateGenericMetadata
+ ___swift_memcpy0_1
+ ___swift_memcpy16_8
+ ___swift_memcpy1_1
+ ___swift_memcpy48_8
+ ___swift_memcpy4_4
+ ___swift_memcpy5_4
+ ___swift_memcpy8_4
+ ___swift_memcpy8_8
+ ___swift_mutable_project_boxed_opaque_existential_1
+ ___swift_noop_void_return
+ ___swift_project_boxed_opaque_existential_1
+ ___swift_project_value_buffer
+ ___swift_storeEnumTagSinglePayload
+ __activationKindConflictHandler
+ __deviceSelectionEnabledOverride
+ __deviceSelectionShadowModeEnabledOverride
+ __electionLedgerEnabledOverride
+ __isATVOverride
+ __isCommunalOverride
+ __isHorsemanOverride
+ __liveReceiversLock
+ __missingIdentityHandler
+ __monitorDataSiriDeviceRoutingEnabledOverride
+ __os_log_fault_impl
+ __overrideLock
+ __replacedIdentityHandler
+ __siriDeviceRoutingCapabilitiesEnabledOverride
+ __siriDeviceRoutingModeOverride
+ __swiftEmptyArrayStorage
+ __swiftEmptyDictionarySingleton
+ __swiftEmptySetSingleton
+ __swiftImmortalRefCount
+ __swift_stdlib_bridgeErrorToNSError
+ __swift_stdlib_malloc_size
+ __swift_stdlib_reportUnimplementedInitializer
+ _associated conformance 26SiriCrossDeviceArbitration010CapabilityA13ConfigurationVSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration11HoldDeclineV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLOSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration11HoldDeclineV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLOs0G3KeyAAs23CustomStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration11HoldDeclineV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLOs0G3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration11HoldDeclineVSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration14CapabilityRoleVSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration15CapabilityEntryV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLOSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration15CapabilityEntryV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLOs0G3KeyAAs23CustomStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration15CapabilityEntryV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLOs0G3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration15CapabilityEntryVSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration16HoldConfirmationV10CodingKeys33_D35BD9C8EBE7E93F54E9D5214DF69C10LLOSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration16HoldConfirmationV10CodingKeys33_D35BD9C8EBE7E93F54E9D5214DF69C10LLOs0G3KeyAAs23CustomStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration16HoldConfirmationV10CodingKeys33_D35BD9C8EBE7E93F54E9D5214DF69C10LLOs0G3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration16HoldConfirmationVSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration17CapabilityFeatureVSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration17NegotiatedRoutingOSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration18CapabilityDocumentV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLOSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration18CapabilityDocumentV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLOs0G3KeyAAs23CustomStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration18CapabilityDocumentV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLOs0G3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration18CapabilityDocumentVSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration19CapabilityAgreementOSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration19HoldAcknowledgementV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLOSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration19HoldAcknowledgementV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLOs0G3KeyAAs23CustomStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration19HoldAcknowledgementV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLOs0G3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration19HoldAcknowledgementVSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration21CapabilityMessageKindOSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration21LocalCapabilityInputsVSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration22CapabilityVersionRangeV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLOSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration22CapabilityVersionRangeV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLOs0H3KeyAAs23CustomStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration22CapabilityVersionRangeV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLOs0H3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26SiriCrossDeviceArbitration22CapabilityVersionRangeVSHAASQ
+ _associated conformance 26SiriCrossDeviceArbitration27HoldConfirmationExpectationVSHAASQ
+ _associated conformance So23SCDADeviceRoutingDomainVs12CaseIterable26SiriCrossDeviceArbitration8AllCasessACP_Sl
+ _audit_stringIDS
+ _block_copy_helper
+ _block_descriptor
+ _block_destroy_helper
+ _dispatch_get_specific
+ _dispatch_queue_set_specific
+ _getIDSCopyLocalDeviceUniqueIDSymbolLoc.ptr
+ _getWPHeySiriNeedsIdentity
+ _getWPHeySiriNeedsIdentitySymbolLoc.ptr
+ _getWPHeySiriRPIdentitySymbolLoc.ptr
+ _init.lastMinted
+ _kSCDAHoldQueueKey
+ _kSCDAMonitorQueueKey
+ _mach_continuous_time
+ _malloc_size
+ _memmove
+ _objc_allocWithZone
+ _objc_opt_self
+ _objc_retain_x7
+ _objc_setProperty_atomic
+ _objc_setProperty_atomic_copy
+ _postEngagedForGeneration:.engagedToken
+ _postEngagedForGeneration:.onceToken
+ _sharedLedger.onceToken
+ _sharedLedger.sharedLedger
+ _sharedObserver.onceToken
+ _sharedObserver.sharedObserver
+ _swift_allocBox
+ _swift_allocError
+ _swift_allocObject
+ _swift_arrayDestroy
+ _swift_arrayInitWithCopy
+ _swift_arrayInitWithTakeBackToFront
+ _swift_arrayInitWithTakeFrontToBack
+ _swift_beginAccess
+ _swift_bridgeObjectRelease
+ _swift_bridgeObjectRelease_n
+ _swift_bridgeObjectRetain
+ _swift_bridgeObjectRetain_n
+ _swift_continuation_await
+ _swift_continuation_init
+ _swift_coroFrameAlloc
+ _swift_cvw_allocateGenericValueMetadataWithLayoutString
+ _swift_cvw_assignWithCopy
+ _swift_cvw_assignWithTake
+ _swift_cvw_destroy
+ _swift_cvw_initEnumMetadataSinglePayloadWithLayoutString
+ _swift_cvw_initStructMetadataWithLayoutString
+ _swift_cvw_initWithCopy
+ _swift_cvw_initWithTake
+ _swift_cvw_initializeBufferWithCopyOfBuffer
+ _swift_cvw_singlePayloadEnumGeneric_destructiveInjectEnumTag
+ _swift_cvw_singlePayloadEnumGeneric_getEnumTag
+ _swift_deallocClassInstance
+ _swift_deallocObject
+ _swift_defaultActor_deallocate
+ _swift_defaultActor_destroy
+ _swift_defaultActor_initialize
+ _swift_deletedAsyncMethodErrorTu
+ _swift_deletedMethodError
+ _swift_dynamicCastClass
+ _swift_endAccess
+ _swift_errorRelease
+ _swift_errorRetain
+ _swift_getEnumTagSinglePayloadGeneric
+ _swift_getForeignTypeMetadata
+ _swift_getGenericMetadata
+ _swift_getObjCClassMetadata
+ _swift_getObjectType
+ _swift_getSingletonMetadata
+ _swift_getTypeByMangledNameInContext2
+ _swift_getTypeByMangledNameInContextInMetadataState2
+ _swift_getWitnessTable
+ _swift_initStackObject
+ _swift_isUniquelyReferenced_nonNull_native
+ _swift_lookUpClassMethod
+ _swift_makeBoxUnique
+ _swift_once
+ _swift_release
+ _swift_release_n
+ _swift_release_x1
+ _swift_release_x19
+ _swift_release_x20
+ _swift_release_x21
+ _swift_release_x23
+ _swift_release_x24
+ _swift_release_x25
+ _swift_release_x27
+ _swift_release_x8
+ _swift_retain
+ _swift_retain_n
+ _swift_retain_x1
+ _swift_retain_x19
+ _swift_retain_x2
+ _swift_retain_x20
+ _swift_retain_x21
+ _swift_retain_x22
+ _swift_retain_x23
+ _swift_retain_x24
+ _swift_retain_x25
+ _swift_retain_x26
+ _swift_retain_x27
+ _swift_retain_x8
+ _swift_retain_x9
+ _swift_setDeallocating
+ _swift_slowAlloc
+ _swift_slowDealloc
+ _swift_storeEnumTagSinglePayloadGeneric
+ _swift_task_alloc
+ _swift_task_create
+ _swift_task_dealloc
+ _swift_task_switch
+ _swift_unknownObjectRelease
+ _swift_unknownObjectRetain
+ _swift_updateClassMetadata2
+ _swift_willThrow
+ _symbolic $s26SiriCrossDeviceArbitration17CapabilityPayloadP
+ _symbolic $s26SiriCrossDeviceArbitration19CapabilityTransportP
+ _symbolic $s26SiriCrossDeviceArbitration25HoldConfirmationReceivingP
+ _symbolic $sSY
+ _symbolic $ss12CaseIterableP
+ _symbolic BD
+ _symbolic S2SYbc
+ _symbolic SDySSSay_____13electionPHash______10identifiertGG s6UInt16V 10Foundation4UUIDV
+ _symbolic SDySS_____G 26SiriCrossDeviceArbitration15CapabilityEntryV
+ _symbolic SDySS_____G 26SiriCrossDeviceArbitration20HoldAcknowledgements33_6500384B9112AD06390C586B436E31ADLLV8ElectionV
+ _symbolic SDySS_____G 26SiriCrossDeviceArbitration22CapabilityVersionRangeV
+ _symbolic SDySS_____y_____GG 26SiriCrossDeviceArbitration7Lenient33_FB0D29737306A279F1ECA6DC28FA873FLLV AA15CapabilityEntryV
+ _symbolic SDySS_____y_____GG 26SiriCrossDeviceArbitration7Lenient33_FB0D29737306A279F1ECA6DC28FA873FLLV AA22CapabilityVersionRangeV
+ _symbolic SDy__________G 26SiriCrossDeviceArbitration14CapabilityRoleV AA0E12VersionRangeV
+ _symbolic SDy__________G 26SiriCrossDeviceArbitration17CapabilityFeatureV AA0E12VersionRangeV
+ _symbolic SDy__________G 26SiriCrossDeviceArbitration17CapabilityFeatureV AA0E5EntryV
+ _symbolic SS
+ _symbolic SSIego_
+ _symbolic SSSg
+ _symbolic SS_____Ieghgy_ s6UInt16V
+ _symbolic SS______Sgt 26SiriCrossDeviceArbitration16HoldConfirmationV
+ _symbolic SS______t 26SiriCrossDeviceArbitration15CapabilityEntryV
+ _symbolic SS______t 26SiriCrossDeviceArbitration16HoldConfirmationV
+ _symbolic SS______t 26SiriCrossDeviceArbitration22CapabilityVersionRangeV
+ _symbolic SS_____ytIeghnnr_ s6UInt16V
+ _symbolic SaySS______tG 26SiriCrossDeviceArbitration16HoldConfirmationV
+ _symbolic Say_____13electionPHash______10identifiertG s6UInt16V 10Foundation4UUIDV
+ _symbolic Say_____G So23SCDADeviceRoutingDomainV
+ _symbolic Sb
+ _symbolic Sb11shouldReply_t
+ _symbolic SbIegd_
+ _symbolic ScA_pSg
+ _symbolic ScCy__________G 26SiriCrossDeviceArbitration22MyriadElectionDecisionV s5NeverO
+ _symbolic ScPSg
+ _symbolic ShySSG
+ _symbolic Si9byteCount_t
+ _symbolic So19SCDAElectionOutcomeC
+ _symbolic So8NSObjectC
+ _symbolic So8NSObjectCSg
+ _symbolic _____ 10Foundation4UUIDV
+ _symbolic _____ 26SiriCrossDeviceArbitration010CapabilityA13ConfigurationV
+ _symbolic _____ 26SiriCrossDeviceArbitration11HoldDeclineV
+ _symbolic _____ 26SiriCrossDeviceArbitration11HoldDeclineV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLO
+ _symbolic _____ 26SiriCrossDeviceArbitration14CapabilityRoleV
+ _symbolic _____ 26SiriCrossDeviceArbitration15CapabilityEntryV
+ _symbolic _____ 26SiriCrossDeviceArbitration15CapabilityEntryV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLO
+ _symbolic _____ 26SiriCrossDeviceArbitration16HoldConfirmationV
+ _symbolic _____ 26SiriCrossDeviceArbitration16HoldConfirmationV10CodingKeys33_D35BD9C8EBE7E93F54E9D5214DF69C10LLO
+ _symbolic _____ 26SiriCrossDeviceArbitration17CapabilityFeatureV
+ _symbolic _____ 26SiriCrossDeviceArbitration17CapabilityReceiptO
+ _symbolic _____ 26SiriCrossDeviceArbitration17CapabilitySupportO
+ _symbolic _____ 26SiriCrossDeviceArbitration17NegotiatedRoutingO
+ _symbolic _____ 26SiriCrossDeviceArbitration17StandbyHoldPolicyO
+ _symbolic _____ 26SiriCrossDeviceArbitration18CapabilityDocumentV
+ _symbolic _____ 26SiriCrossDeviceArbitration18CapabilityDocumentV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLO
+ _symbolic _____ 26SiriCrossDeviceArbitration18CapabilityExchangeC
+ _symbolic _____ 26SiriCrossDeviceArbitration18StandbyHoldVerdictO
+ _symbolic _____ 26SiriCrossDeviceArbitration19CapabilityAgreementO
+ _symbolic _____ 26SiriCrossDeviceArbitration19CapabilityPeerStateO
+ _symbolic _____ 26SiriCrossDeviceArbitration19CapabilityPeerStoreC
+ _symbolic _____ 26SiriCrossDeviceArbitration19CapabilityPeerStoreC0F033_1408B2D48BCCFEEC914417E1F9EFFB50LLV
+ _symbolic _____ 26SiriCrossDeviceArbitration19HoldAcknowledgementV
+ _symbolic _____ 26SiriCrossDeviceArbitration19HoldAcknowledgementV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLO
+ _symbolic _____ 26SiriCrossDeviceArbitration20HoldAcknowledgements33_6500384B9112AD06390C586B436E31ADLLV
+ _symbolic _____ 26SiriCrossDeviceArbitration20HoldAcknowledgements33_6500384B9112AD06390C586B436E31ADLLV8ElectionV
+ _symbolic _____ 26SiriCrossDeviceArbitration21CapabilityHoldDeciderC
+ _symbolic _____ 26SiriCrossDeviceArbitration21CapabilityMessageKindO
+ _symbolic _____ 26SiriCrossDeviceArbitration21CapabilityNegotiationO
+ _symbolic _____ 26SiriCrossDeviceArbitration21LocalCapabilityInputsV
+ _symbolic _____ 26SiriCrossDeviceArbitration22CapabilityPayloadErrorO
+ _symbolic _____ 26SiriCrossDeviceArbitration22CapabilityVersionRangeV
+ _symbolic _____ 26SiriCrossDeviceArbitration22CapabilityVersionRangeV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLO
+ _symbolic _____ 26SiriCrossDeviceArbitration22MyriadElectionDecisionV
+ _symbolic _____ 26SiriCrossDeviceArbitration23HoldConfirmationMatcherC
+ _symbolic _____ 26SiriCrossDeviceArbitration24LocalCapabilityPublisherC
+ _symbolic _____ 26SiriCrossDeviceArbitration24MonitorHoldConfirmationsV
+ _symbolic _____ 26SiriCrossDeviceArbitration26CapabilityHoldAcknowledgerC
+ _symbolic _____ 26SiriCrossDeviceArbitration27HoldConfirmationExpectationV
+ _symbolic _____ 26SiriCrossDeviceArbitration7Lenient33_FB0D29737306A279F1ECA6DC28FA873FLLV
+ _symbolic _____ So16os_unfair_lock_sV
+ _symbolic _____ So23SCDADeviceRoutingDomainV
+ _symbolic _____ s15ContinuousClockV7InstantV
+ _symbolic _____ s6UInt16V
+ _symbolic _____ s6UInt32V
+ _symbolic _____ s6UInt64V
+ _symbolic _____13electionPHash______10identifiert s6UInt16V 10Foundation4UUIDV
+ _symbolic _____13electionPHash______10identifiertSg s6UInt16V 10Foundation4UUIDV
+ _symbolic _____5state_Sb11isOnChannelt 26SiriCrossDeviceArbitration19CapabilityPeerStateO
+ _symbolic _____5state_Sb11isOnChanneltSg 26SiriCrossDeviceArbitration19CapabilityPeerStateO
+ _symbolic _____7version_t s6UInt32V
+ _symbolic _____Iegd_ s5Int32V
+ _symbolic _____Iegd_ s6UInt32V
+ _symbolic _____Iegr_ s5Int32V
+ _symbolic _____Iegr_ s6UInt32V
+ _symbolic _____Sg 10Foundation4UUIDV
+ _symbolic _____Sg 26SiriCrossDeviceArbitration010CapabilityA13ConfigurationV
+ _symbolic _____Sg 26SiriCrossDeviceArbitration18CapabilityDocumentV
+ _symbolic _____Sg 26SiriCrossDeviceArbitration19CapabilityPeerStoreC0F033_1408B2D48BCCFEEC914417E1F9EFFB50LLV
+ _symbolic _____Sg 26SiriCrossDeviceArbitration20HoldAcknowledgements33_6500384B9112AD06390C586B436E31ADLLV8ElectionV
+ _symbolic _____Sg 26SiriCrossDeviceArbitration22CapabilityVersionRangeV
+ _symbolic _____Sg_ABt 10Foundation4UUIDV
+ _symbolic _____Sg_ABt 26SiriCrossDeviceArbitration18CapabilityDocumentV
+ _symbolic ______AAt 26SiriCrossDeviceArbitration18StandbyHoldVerdictO
+ _symbolic ______AAt 26SiriCrossDeviceArbitration19CapabilityPeerStateO
+ _symbolic ______Sbt 26SiriCrossDeviceArbitration19CapabilityPeerStateO
+ _symbolic ______p 26SiriCrossDeviceArbitration19CapabilityTransportP
+ _symbolic ______p 26SiriCrossDeviceArbitration25HoldConfirmationReceivingP
+ _symbolic _____ySDySS_____GG 2os21OSAllocatedUnfairLockV 26SiriCrossDeviceArbitration19CapabilityPeerStoreC0J033_1408B2D48BCCFEEC914417E1F9EFFB50LLV
+ _symbolic _____ySDySS_____G_____G s13ManagedBufferCsRi__rlE 26SiriCrossDeviceArbitration19CapabilityPeerStoreC0H033_1408B2D48BCCFEEC914417E1F9EFFB50LLV So16os_unfair_lock_sV
+ _symbolic _____ySSG s11_SetStorageC
+ _symbolic _____ySSG s23_ContiguousArrayStorageC
+ _symbolic _____ySSSay_____13electionPHash______10identifiertGG s17_NativeDictionaryV s6UInt16V 10Foundation4UUIDV
+ _symbolic _____ySS_____G s17_NativeDictionaryV 26SiriCrossDeviceArbitration15CapabilityEntryV
+ _symbolic _____ySS_____G s17_NativeDictionaryV 26SiriCrossDeviceArbitration19CapabilityPeerStoreC0H033_1408B2D48BCCFEEC914417E1F9EFFB50LLV
+ _symbolic _____ySS_____G s17_NativeDictionaryV 26SiriCrossDeviceArbitration20HoldAcknowledgements33_6500384B9112AD06390C586B436E31ADLLV8ElectionV
+ _symbolic _____ySS_____G s17_NativeDictionaryV 26SiriCrossDeviceArbitration22CapabilityVersionRangeV
+ _symbolic _____ySS______SgtG s23_ContiguousArrayStorageC 26SiriCrossDeviceArbitration16HoldConfirmationV
+ _symbolic _____ySS______tG s23_ContiguousArrayStorageC 26SiriCrossDeviceArbitration15CapabilityEntryV
+ _symbolic _____ySS______tG s23_ContiguousArrayStorageC 26SiriCrossDeviceArbitration16HoldConfirmationV
+ _symbolic _____ySS______tG s23_ContiguousArrayStorageC 26SiriCrossDeviceArbitration22CapabilityVersionRangeV
+ _symbolic _____ySnySiGG s23_ContiguousArrayStorageC
+ _symbolic _____yYbc s15ContinuousClockV7InstantV
+ _symbolic _____y_____13electionPHash______10identifiertG s23_ContiguousArrayStorageC s6UInt16V 10Foundation4UUIDV
+ _symbolic _____y_____G 26SiriCrossDeviceArbitration7Lenient33_FB0D29737306A279F1ECA6DC28FA873FLLV AA15CapabilityEntryV
+ _symbolic _____y_____G 26SiriCrossDeviceArbitration7Lenient33_FB0D29737306A279F1ECA6DC28FA873FLLV AA22CapabilityVersionRangeV
+ _symbolic _____y_____G 2os21OSAllocatedUnfairLockV 26SiriCrossDeviceArbitration18CapabilityDocumentV
+ _symbolic _____y_____G 2os21OSAllocatedUnfairLockV 26SiriCrossDeviceArbitration20HoldAcknowledgements33_6500384B9112AD06390C586B436E31ADLLV
+ _symbolic _____y_____G s11_SetStorageC 26SiriCrossDeviceArbitration17CapabilityFeatureV
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26SiriCrossDeviceArbitration11HoldDeclineV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26SiriCrossDeviceArbitration15CapabilityEntryV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26SiriCrossDeviceArbitration16HoldConfirmationV10CodingKeys33_D35BD9C8EBE7E93F54E9D5214DF69C10LLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26SiriCrossDeviceArbitration18CapabilityDocumentV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26SiriCrossDeviceArbitration19HoldAcknowledgementV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26SiriCrossDeviceArbitration22CapabilityVersionRangeV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26SiriCrossDeviceArbitration11HoldDeclineV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26SiriCrossDeviceArbitration15CapabilityEntryV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26SiriCrossDeviceArbitration16HoldConfirmationV10CodingKeys33_D35BD9C8EBE7E93F54E9D5214DF69C10LLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26SiriCrossDeviceArbitration18CapabilityDocumentV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26SiriCrossDeviceArbitration19HoldAcknowledgementV10CodingKeys33_829D6C0B374602DC71FEB78299A619FDLLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26SiriCrossDeviceArbitration22CapabilityVersionRangeV10CodingKeys33_FB0D29737306A279F1ECA6DC28FA873FLLO
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 26SiriCrossDeviceArbitration17CapabilityFeatureV
+ _symbolic _____y_____G s23_ContiguousArrayStorageC s5UInt8V
+ _symbolic _____y_____Sg_____G s13ManagedBufferCsRi__rlE 26SiriCrossDeviceArbitration18CapabilityExchangeC So16os_unfair_lock_sV
+ _symbolic _____y__________G s13ManagedBufferCsRi__rlE 26SiriCrossDeviceArbitration18CapabilityDocumentV So16os_unfair_lock_sV
+ _symbolic _____y__________G s13ManagedBufferCsRi__rlE 26SiriCrossDeviceArbitration20HoldAcknowledgements33_6500384B9112AD06390C586B436E31ADLLV So16os_unfair_lock_sV
+ _symbolic _____y__________G s17_NativeDictionaryV 26SiriCrossDeviceArbitration14CapabilityRoleV AC0G12VersionRangeV
+ _symbolic _____y__________G s17_NativeDictionaryV 26SiriCrossDeviceArbitration17CapabilityFeatureV AC0G5EntryV
+ _symbolic _____y___________tG s23_ContiguousArrayStorageC 26SiriCrossDeviceArbitration17CapabilityFeatureV AC0H12VersionRangeV
+ _symbolic _____y___________tG s23_ContiguousArrayStorageC 26SiriCrossDeviceArbitration17CapabilityFeatureV AC0H5EntryV
+ _symbolic _____yySS______tYbcSgG 2os21OSAllocatedUnfairLockV s6UInt16V
+ _symbolic _____yySS______tYbcSg_____G s13ManagedBufferCsRi__rlE s6UInt16V So16os_unfair_lock_sV
+ _symbolic _____yySpy_____Gz_SpySo8NSObjectCSgGSgzSpyypGSgztcG s23_ContiguousArrayStorageC s5UInt8V
+ _symbolic x
+ _symbolic xSg
+ _symbolic y_____YaYbKc s8DurationV
+ _symbolic ytIeAgHr_
+ _symbolic yyc
+ _type_layout_string 26SiriCrossDeviceArbitration15CapabilityEntryV
+ _type_layout_string 26SiriCrossDeviceArbitration17CapabilityFeatureV
+ _type_layout_string 26SiriCrossDeviceArbitration20HoldAcknowledgements33_6500384B9112AD06390C586B436E31ADLLV
+ _type_layout_string 26SiriCrossDeviceArbitration21LocalCapabilityInputsV
+ _type_layout_string 26SiriCrossDeviceArbitration22CapabilityVersionRangeV
+ _type_layout_string 26SiriCrossDeviceArbitration22MyriadElectionDecisionV
+ _type_layout_string So16os_unfair_lock_sV
- +[SCDAUtilities isWatchBoostRebalanceEnabled]
- +[SCDAUtilities setWatchBoostRebalanceEnabledOverride:]
- -[SCDACoordinator _writeElectionDataToDefaults]
- -[SCDACoordinator injectAdvertisementForTesting:forDevice:]
- -[SCDACoordinator myriadSession:]
- -[SCDACoordinator resetMyriadCoordinator:]
- -[SCDACoordinator startAdvertisingEmergencySignal]
- -[SCDACoordinator startListeningToEmergencySignal]
- -[SCDACoordinator stateAsString:]
- -[SCDACoordinator updateRepliesWith:id:data:]
- -[SCDAInstrumentation logCDAElectionDecisionMade:withDecision:withPreviousDecision:timeSincePreviousDecision:withWinningDevice:withThisDevice:withParticipants:withRawScore:withBoost:withCdaId:currentRequestId:withTimestamp:]
- -[SCDARecord(InternalDebug) deviceName]
- GCC_except_table1013
- GCC_except_table1126
- GCC_except_table1129
- GCC_except_table1141
- GCC_except_table1217
- GCC_except_table1218
- GCC_except_table241
- GCC_except_table247
- GCC_except_table505
- GCC_except_table61
- GCC_except_table734
- GCC_except_table780
- GCC_except_table849
- GCC_except_table864
- GCC_except_table912
- GCC_except_table915
- GCC_except_table922
- GCC_except_table949
- GCC_except_table993
- __OBJC_$_CLASS_METHODS_SCDACoordinator
- __OBJC_$_INSTANCE_METHODS_SCDACoordinator
- __OBJC_$_PROP_LIST_SCDACoordinator
- __OBJC_CLASS_PROTOCOLS_$_SCDACoordinator
- ___224-[SCDAInstrumentation logCDAElectionDecisionMade:withDecision:withPreviousDecision:timeSincePreviousDecision:withWinningDevice:withThisDevice:withParticipants:withRawScore:withBoost:withCdaId:currentRequestId:withTimestamp:]_block_invoke
- ___42-[SCDACoordinator resetMyriadCoordinator:]_block_invoke
- ___block_descriptor_120_e8_32s40s48s56s64s72s80s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
- ___block_descriptor_65_e8_32r40r48r56r_e27_v32?0"SCDARecord"8Q16^B24lr32l8r40l8r48l8r56l8
- ___block_descriptor_80_e8_32s40s48s56s64s72s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
- _getWPHeySiriKeyManufacturerData
CStrings:
+ "\n    waiting: %@ for %llums"
+ "\n  identity=%llu state=%@"
+ " deadlineIn=%lldms"
+ " didWin=%d candidates=%lu"
+ " entries=%lu invalidated=%d"
+ " for another winner"
+ " is empty or starts at 0."
+ " waiters=%lu"
+ "\""
+ "#"
+ "%@ activation started with no electionIdentity"
+ "%@ query on unregistered identity %llu"
+ "%@ query with no identity"
+ "%@%@:%@"
+ "%s #scda BTLE foundDevice callback entered at: %lld from: %@"
+ "%s #scda BTLE processing advert in state: %@ from: %@ BTLE address= %@ record= %@ advData= %@ queueHop= %lld ms"
+ "%s #scda adjustedScoreOverride was set: %d"
+ "%s #scda adjustment took goodness below zero (%d %+d); flooring to 0"
+ "%s #scda attention record is already a trump, advertising unchanged: %@"
+ "%s BTLE notify myriad loss, identity %{public}@"
+ "%s BTLE notify myriad won, identity %{public}@"
+ "%s Clear suppressed — routing target hold is active for %lu completion(s); hold will resolve them"
+ "%s Election begin generation %llu posted but not yet delivered (last %llu); treating the decision as pending instead of %@"
+ "%s Myriad Delay Monitor Begin (%@, generation %llu)"
+ "%s Myriad Delay Monitor Begin (%@, generation %llu) already pending"
+ "%s Myriad decision had %d block(s) waiting (signal = %zd, forceLost = %{BOOL}d)"
+ "%s Myriad monitor safety timer fired but a routing target hold is active — ignoring; hold owns the wait"
+ "%s Parking command on the standby routing target hold queue (reason = %@, depth will be %lu)."
+ "%s Queueing command waiting for Myriad decision: %@ (reason = %@, depth will be %lu)."
+ "%s Releasing after %f seconds for Myriad decision (reason = %@) and dequeue signal %zd."
+ "%s Releasing command immediately for Myriad decision: %@ (reason = %@, begin generation %llu)."
+ "%s a second SCDAStandbyObserver listener registered; the earlier one stops receiving standby announcements"
+ "%s candidatesFromResults couldn't read results, returning without parsing"
+ "%s cdaId: %@, state: %@, withDecision: %@, withPreviousDecision: %@, timeSincePreviousDecision: %llu, withWinningDevice: %@ (score: %d), withThisDevice: %@ (score: %d), withParticipants: %@, withRawScore:%u, withConfidence:%{public}@, withBoost:%@, withTrumpReason:%@"
+ "%s decisionForElection called without a completion or delivery queue, reason %{public}@"
+ "%s dequeueBlocksWaitingForMyriadDecision suppressed — routing target hold is active; %lu completion(s) will release when hold resolves"
+ "%s deviceClassesInMostRecentElection received no election data"
+ "%s election activation kind conflict: %{public}@. One request has one activation kind. The first registration stands, because a waiter may already have been answered against it."
+ "%s election activation kind not registered: %{public}@. The answer is unaffected; a non-arbitrating activation pays one decision timeout of latency and reports source=timeout."
+ "%s election candidate: refusing a decoded %{public}@ of %d, outside 0...%d"
+ "%s election identity %llu replaced by %llu while still outstanding: %{public}@. The displaced request has no outcome to match, so its waiters time out into a win they did not earn."
+ "%s election identity missing where one is required: %{public}@. Treating it as a loss: the outcome cannot be matched to its request, and answering a win would let a device act on an election it may have lost."
+ "%s election identity: refusing to wrap a zero raw value; the caller has lost its identity"
+ "%s election ledger transport: Device Selection owns %{public}@, not checking in"
+ "%s election ledger transport: accepted a publisher connection"
+ "%s election ledger transport: connection interrupted; replay will repopulate on reconnect"
+ "%s election ledger transport: connection invalidated; outcomes can no longer be published"
+ "%s election ledger transport: electionLedger off, not checking in"
+ "%s election ledger transport: entitlement lookup for %{public}@ failed"
+ "%s election ledger transport: no audit token for peer, rejecting"
+ "%s election ledger transport: publish failed: %{public}@"
+ "%s election ledger transport: publisher connected to %{public}@ (peer verification %d)"
+ "%s election ledger transport: publishing identity %{public}@ didWin=%d provisional=%d"
+ "%s election ledger transport: publishing provisional resolution %ld for electionId %{public}@"
+ "%s election ledger transport: receiver listening (entitlement required %d)"
+ "%s election ledger transport: recording %lu replayed outcome(s)"
+ "%s election ledger transport: refusing a connection accepted during teardown"
+ "%s election ledger transport: rejecting connection without %{public}@"
+ "%s election ledger transport: replay peer lacks %{public}@, refusing"
+ "%s election ledger transport: replay request failed: %{public}@"
+ "%s election ledger transport: replaying %lu outcome(s)"
+ "%s election ledger: %{public}@ activation supersedes outstanding identity %{public}@"
+ "%s election ledger: answered identity=%llu didWin=%d inferred=1 source=dealloc reason=%{public}@"
+ "%s election ledger: answered identity=%llu electionId=%{public}@ didWin=%d inferred=%d source=%{public}@ waited=%llums candidates=%lu reason=%{public}@ detail=%{private}@"
+ "%s election ledger: deallocated with %lu waiter(s) on identity %llu; answering didWin=%d. Invalidate first. %{public}@"
+ "%s election ledger: deallocated with identity %llu still provisional; announcing standby end"
+ "%s election ledger: decision timeout configured to %f"
+ "%s election ledger: election resolved didWin=%d with no identity; not published"
+ "%s election ledger: expiring the standby hold for identity %{public}@ on teardown"
+ "%s election ledger: identity %llu activated by %{public}@ (arbitrates=%d)"
+ "%s election ledger: identity %llu already resolved, ignoring duplicate outcome"
+ "%s election ledger: identity %llu already resolved, ignoring provisional outcome"
+ "%s election ledger: identity %llu preempts the hold on identity %llu"
+ "%s election ledger: identity %llu promoted to a win"
+ "%s election ledger: identity %llu promotion window expired"
+ "%s election ledger: identity %llu provisional (electionId %{public}@), %lu waiter(s) parked for up to %.1fs"
+ "%s election ledger: identity %llu registered %{public}@ after %lu waiter(s) parked; answering no-election"
+ "%s election ledger: identity %llu registered %{public}@ in state %{public}@; nothing to release"
+ "%s election ledger: identity %llu resolved as a loss (hold result %ld)"
+ "%s election ledger: identity %llu timed out with no decision, answering the liveness default"
+ "%s election ledger: identity %{public}@ left outstanding (%{public}@); a standby hold owns it"
+ "%s election ledger: identity %{public}@ resolved as lost (%{public}@); its election reached no decision"
+ "%s election ledger: ignoring a configured decision timeout of %f; keeping %f"
+ "%s election ledger: invalidating with identity %llu outstanding"
+ "%s election ledger: invalidating with identity %llu provisional; resolving as the observed loss"
+ "%s election ledger: no provisional outcome to resolve for electionId %{public}@"
+ "%s election ledger: parked %{public}@ on identity %llu (%lu waiter(s)) detail=%{private}@"
+ "%s election ledger: provisional outcome with no identity cannot be resolved, dropping"
+ "%s election ledger: publishing identity %{public}@ didWin=%d provisional=%d candidates=%lu"
+ "%s election ledger: publishing provisional resolution for identity %{public}@ lost=%d"
+ "%s election ledger: recording identity %llu didWin=%d electionId=%{public}@ candidates=%lu"
+ "%s election ledger: resolved identity %llu didWin=%d observed=%d source=%{public}@ waiters=%lu"
+ "%s election ledger: resolving provisional identity %llu (electionId %{public}@) from signal naming %{public}@"
+ "%s election ledger: tagging this %{public}@ election with identity %{public}@"
+ "%s election ledger: unkeyed outcome (electionId %{public}@, didWin %d) matches no waiter"
+ "%s routing target hold engaged for election generation %llu, but no standby for it is pending (pending %llu); abandoning it."
+ "%s routing target hold engaged with no election generation ignored."
+ "%s routing target release for election generation %llu ignored — standby is pending for generation %llu."
+ "%s routing target standby for election generation %llu abandoned, but assistantd couldn't be told."
+ "%s routing target standby for election generation %llu ended — a newer election was decided."
+ "%s routing target standby for election generation %llu had no answer from assistantd within %.1f s; taking the ordinary loss"
+ "%s routing target standby for election generation %llu kept at the answer deadline — assistantd already said it holds."
+ "%s routing target standby for election generation %llu kept — assistantd holds for it"
+ "%s routing target standby for election generation %llu resolved Won at the answer deadline — the release was already posted."
+ "%s routing target standby resolved Lost for election generation %llu; running deferred abort delegate"
+ "%s routing target standby resolved Won for election generation %llu; UI will be retained for the promoted session"
+ "%s routing target standby safety timer fired for election generation %llu; running deferred abort"
+ "%s siriDeviceRouting standby engaged for election generation %llu%s; suppressing abort delegate"
+ "%s siriDeviceRouting standby for election generation %llu announced by the coordinator as identity %{public}@; the ledger does not record it"
+ "%s siriDeviceRouting standby for election generation %llu keeps the begin announced as identity %{public}@"
+ "%s siriDeviceRouting standby not engaged — no election generation has been published."
+ "%s siriDeviceRouting: %s arrived while the Myriad decision is pending — keeping it until the hold engages."
+ "%s siriDeviceRouting: %s release ignored — no hold is active."
+ "%s siriDeviceRouting: %s release rejected for election generation %llu — sender is not this election's winner (senderIdsId=%s)."
+ "%s siriDeviceRouting: abandoned standby for election generation %llu ignored — the hold is for %llu."
+ "%s siriDeviceRouting: already holding for election generation %llu — re-engaging, keeping the original release callback."
+ "%s siriDeviceRouting: cancelling the hold for election generation %llu — the coordinator's process couldn't be told of it."
+ "%s siriDeviceRouting: confirmed the hold with the confirmation that arrived before it engaged."
+ "%s siriDeviceRouting: could not tag the %s release with election generation %llu."
+ "%s siriDeviceRouting: could not tag the hold engaged signal with election generation %llu; not posting it."
+ "%s siriDeviceRouting: declined the hold for election generation %llu — releasing the coordinator's standby."
+ "%s siriDeviceRouting: discarding %lu signal(s) and %lu hold confirmation(s) kept while pending — no hold engaged."
+ "%s siriDeviceRouting: election generation %llu candidates — %@"
+ "%s siriDeviceRouting: hold confirmation arrived while the Myriad decision is pending — keeping it until the hold engages."
+ "%s siriDeviceRouting: hold confirmation for election generation %llu %s — the hold isn't waiting for one."
+ "%s siriDeviceRouting: hold confirmation for standby v%u ignored — no hold is active."
+ "%s siriDeviceRouting: hold confirmation rejected for election generation %llu — it is for another election, launch or standby version (v%u)."
+ "%s siriDeviceRouting: hold confirmation rejected for election generation %llu — sender is not this election's winner (senderIdsId=%s)."
+ "%s siriDeviceRouting: hold confirmed for election generation %llu at standby v%u."
+ "%s siriDeviceRouting: hold watchdog fired after %.1fs — neither Continue nor Dismiss arrived."
+ "%s siriDeviceRouting: holding for election generation %llu — telling the coordinator's process to keep its standby."
+ "%s siriDeviceRouting: holding for election generation %llu — watchdog %.1fs, releaseCallback=%{BOOL}d, expectedSender=hasIdsId."
+ "%s siriDeviceRouting: local %@ with winner %@ — %@ routing target (TV→accessory policy)"
+ "%s siriDeviceRouting: local %s release ignored — no hold is active."
+ "%s siriDeviceRouting: no hold confirmation within %.1fs for election generation %llu — the winner can't release this hold."
+ "%s siriDeviceRouting: no identifier for routing domain %u — not a declared domain"
+ "%s siriDeviceRouting: none of the %lu signal(s) kept while pending came from the winner."
+ "%s siriDeviceRouting: not engaging standby — generation 0 identifies no election."
+ "%s siriDeviceRouting: not holding for election generation %llu — no winner IDS identity to which to attribute a Continue or Dismiss."
+ "%s siriDeviceRouting: not holding for election generation %llu — this device is not an eligible routing target."
+ "%s siriDeviceRouting: not holding — generation 0 identifies no election."
+ "%s siriDeviceRouting: not standing by; the winner forced a local decision without completing an election"
+ "%s siriDeviceRouting: preempting the hold for election generation %llu — generation %llu arrived%s."
+ "%s siriDeviceRouting: released the hold with the %s that arrived before it engaged."
+ "%s siriDeviceRouting: releasing the hold for election generation %llu — result=%s, notify=%{BOOL}d, callback=%{BOOL}d."
+ "%s siriDeviceRouting: releasing the hold for election generation %llu — the coordinator's process abandoned its standby."
+ "%s siriDeviceRouting: revoking routing eligibility for election generation %llu — a confirmation was required without a matcher."
+ "%s siriDeviceRouting: revoking routing eligibility for election generation %llu — no capability decider is installed yet."
+ "%s siriDeviceRouting: revoking routing eligibility for election generation %llu — no election candidates."
+ "%s siriDeviceRouting: revoking routing eligibility for election generation %llu — the winner forced a local decision without completing an election."
+ "%s siriDeviceRouting: revoking routing eligibility for election generation %llu — the winner's capabilities don't support standby with this device."
+ "%s siriDeviceRouting: revoking routing eligibility for election generation %llu — this device is not an eligible routing target for the winner."
+ "%s siriDeviceRouting: standby engaged for election generation %llu"
+ "%s siriDeviceRouting: standby routing target hold released → flushing %lu queued completion(s) result=%s didWin=%d (generation=%llu)"
+ "%s standby announcer: a second listener registered; the earlier one stops receiving announcements"
+ "%s standby announcer: begin identity=%llu listening=%d"
+ "%s standby announcer: end identity=%llu reason=%{public}@ listening=%d"
+ "%s standby announcer: registration with no delivery queue, dropping"
+ "%s standby announcer: registration with no listener, dropping"
+ "%s standby announcer: replaying open standby begin identity=%llu to a listener registering mid-hold"
+ "%s stopMonitoring while holding — cancelling routing target hold so completions drain"
+ "(winner)"
+ "+[SCDADeviceRoutingPriority canLocalStandByForWinnerInCandidates:]"
+ "+[SCDAElectionCandidate candidatesFromResults:]"
+ "+[SCDAElectionIdentity identityWithRawValue:]"
+ "+[SCDAElectionLedgerReceiver _startWithLedger:listener:requiresPeerEntitlement:]"
+ "+[SCDAElectionLedgerReceiver startWithLedger:]"
+ "+[SCDAVoiceTriggerCalculation calculateRepeatVoiceTrigger:withOldRecord:device:adjustment:constantGoodness:evaluator:andContext:mediaPlaying:]"
+ ", "
+ ", pending assistantd's answer"
+ ",ids=%@"
+ "-[SCDACoordinator _maybeEngageRoutingTargetStandby]"
+ "-[SCDACoordinator(ElectionLedger) _expireProvisionalOutcomeInLedger]"
+ "-[SCDACoordinator(ElectionLedger) _publishElectionOutcomeWithDidWin:provisional:]"
+ "-[SCDACoordinator(ElectionLedger) _publishProvisionalResolutionWithLost:]"
+ "-[SCDACoordinator(ElectionLedger) _resolveCurrentElectionIdentityAsLostWithReason:]"
+ "-[SCDACoordinator(ElectionLedger) _tagElectionWithIdentity:origin:]"
+ "-[SCDACoordinator(SiriDeviceRoutingStandby) _announceStandbyBeginUnlessLedgerAnnounces]"
+ "-[SCDACoordinator(SiriDeviceRoutingStandby) _endPendingStandbyForNewDecision]"
+ "-[SCDACoordinator(SiriDeviceRoutingStandby) _engageRoutingTargetStandbyForGeneration:]_block_invoke"
+ "-[SCDACoordinator(SiriDeviceRoutingStandby) _resolvePendingStandbyAsWon:]"
+ "-[SCDACoordinator(SiriDeviceRoutingStandby) _standbyAnswerDeadlinePassedForGeneration:]"
+ "-[SCDACoordinator(SiriDeviceRoutingStandby) handleRoutingTargetHoldEngagedForGeneration:]_block_invoke"
+ "-[SCDACoordinator(SiriDeviceRoutingStandby) handleRoutingTargetReleaseWithLost:generation:]_block_invoke"
+ "-[SCDAElectionDataPublisher publishElectionDataFromReplies:generation:localDeviceWon:]"
+ "-[SCDAElectionLedger _deliverDecision:on:identity:didWin:outcome:source:reason:detail:registeredAt:]"
+ "-[SCDAElectionLedger _evaluateTimeouts]"
+ "-[SCDAElectionLedger _parkWaiter:forIdentity:existingEntry:]"
+ "-[SCDAElectionLedger _registerActivationKind:forIdentity:]"
+ "-[SCDAElectionLedger _resolveEntry:withOutcome:didWin:observed:source:standbyEndReason:]"
+ "-[SCDAElectionLedger _resolveProvisionalEntry:withResult:]"
+ "-[SCDAElectionLedger dealloc]"
+ "-[SCDAElectionLedger decisionForElection:reason:detail:deliverOn:completion:]"
+ "-[SCDAElectionLedger invalidate]_block_invoke"
+ "-[SCDAElectionLedger recordOutcome:]"
+ "-[SCDAElectionLedger recordOutcome:]_block_invoke"
+ "-[SCDAElectionLedger recordProvisionalOutcome:]_block_invoke"
+ "-[SCDAElectionLedger resolveProvisionalOutcomeForElectionId:result:]_block_invoke"
+ "-[SCDAElectionLedgerPublisher _configureConnection:]_block_invoke"
+ "-[SCDAElectionLedgerPublisher _initWithConnection:requiresPeerVerification:]"
+ "-[SCDAElectionLedgerPublisher _receiver]_block_invoke"
+ "-[SCDAElectionLedgerPublisher _verifyPeer:]"
+ "-[SCDAElectionLedgerPublisher publishOutcome:provisional:]_block_invoke"
+ "-[SCDAElectionLedgerPublisher publishProvisionalResolutionForElectionId:result:]_block_invoke"
+ "-[SCDAElectionLedgerPublisher replayRetainedOutcomesWithReply:]_block_invoke"
+ "-[SCDAElectionLedgerReceiver _requestReplayOverConnection:]_block_invoke"
+ "-[SCDAElectionLedgerReceiver _requestReplayOverConnection:]_block_invoke_2"
+ "-[SCDAElectionLedgerReceiver listener:shouldAcceptNewConnection:]"
+ "-[SCDAGoodnessScoreEvaluator signedAdjustedBoostForGoodnessScoreContext:]"
+ "-[SCDAHoldController _releaseOnQueue:ending:suppressNotification:]"
+ "-[SCDAHoldController _startConfirmationTimerOnQueueWithMatcher:]_block_invoke"
+ "-[SCDAHoldController _startWatchdogOnQueue]_block_invoke"
+ "-[SCDAHoldController confirmHoldWithStandbyVersion:confirmedPHash:launchIdentifier:fromSenderIdsId:]_block_invoke"
+ "-[SCDAHoldController evaluateAndHoldIfNeededWithEligibility:generation:expectedSenderIdsId:confirmationMatcher:electionPHash:onRelease:]_block_invoke"
+ "-[SCDAHoldController postDeclineForGeneration:]"
+ "-[SCDAHoldController postEngagedForGeneration:]"
+ "-[SCDAHoldController releaseHoldLocallyForGeneration:]_block_invoke"
+ "-[SCDAHoldController releaseHoldLocallyWithResult:]_block_invoke"
+ "-[SCDAHoldController releaseHoldWithResult:fromSenderIdsId:]_block_invoke"
+ "-[SCDAInstrumentation logCDAElectionDecisionMade:withDecision:withPreviousDecision:timeSincePreviousDecision:withWinningDevice:withThisDevice:withParticipants:withRawScore:withConfidence:withBoost:withCdaId:currentRequestId:withTimestamp:]_block_invoke"
+ "-[SCDAMonitor _engageRoutingTargetHoldIfEligible]_block_invoke"
+ "-[SCDAMonitor _enterPendingIfBeginIsInFlight]"
+ "-[SCDAMonitor _replayEarlyConfirmations:]"
+ "-[SCDAMonitor _replayEarlyReleases:]"
+ "-[SCDAMonitor _replayEarlyReleases:]_block_invoke"
+ "-[SCDAMonitor _resultsSeen:generation:fromNotification:]"
+ "-[SCDAMonitor confirmRoutingTargetHoldWithStandbyVersion:confirmedPHash:launchIdentifier:fromSenderIdsId:]_block_invoke"
+ "-[SCDAMonitor deviceClassesInMostRecentElection]"
+ "-[SCDAMonitor releaseRoutingTargetHoldAsWon:fromSenderIdsId:]_block_invoke"
+ "-[SCDAMonitor stopMonitoring]_block_invoke"
+ "-[SCDAStandbyAnnouncer notifyStandbyDidBeginForElection:]"
+ "-[SCDAStandbyAnnouncer notifyStandbyDidEndForElection:reason:]"
+ "-[SCDAStandbyAnnouncer setListener:deliverOn:]"
+ "-[SCDAStandbyHoldCoordinator answerLossWithHoldEngaged:generation:]"
+ "-[SCDAStandbyHoldCoordinator engageHoldIfEligibleInCandidates:generation:onRelease:]"
+ "-[SCDAStandbyObserver setListener:]"
+ "<%@ %llu>"
+ "<%@ %p"
+ "<%@ %p identity=%@ electionId=%@ didWin=%d candidates=%lu>"
+ "<SCDADeviceNameInfo: room=%@ name=%@>"
+ ">"
+ "Apple Vision Pro"
+ "Apple Watch"
+ "AudioDonation"
+ "B16@?0@\"SCDAElectionCandidate\"8"
+ "B32@?0@\"SCDAEarlyHoldConfirmation\"8Q16^B24"
+ "BackChannelPrompt"
+ "Capability Launch Sequence"
+ "CommandDispatch"
+ "Continue"
+ "ContinuousVoiceTrigger"
+ "Direct"
+ "Dismiss"
+ "Dismissed"
+ "ElectionParticipation"
+ "ErrorDialog"
+ "Expired"
+ "IDSCopyLocalDeviceUniqueID"
+ "In-Ear Override (media playing)"
+ "LocalTurn"
+ "Mac"
+ "MultiUserState"
+ "NO-IDS-ID"
+ "Other"
+ "Promoted"
+ "Q8@?0"
+ "RaiseToSpeak"
+ "RecordingStopAlert"
+ "SCDADecodeBoundedInt"
+ "SCDADeviceRoutingDomainIdentifier"
+ "SCDAElectionActivationKindConflict"
+ "SCDAElectionActivationKindMissing"
+ "SCDAElectionIdentityMissing"
+ "SCDAElectionIdentityReplaced"
+ "SCDAElectionLedgerDecisionTimeout"
+ "SCDAElectionLedgerPeerHasEntitlement"
+ "SCDAPostRoutingTargetRelease"
+ "SCDAPostStandbyAbandoned"
+ "Siri"
+ "SiriCrossDeviceArbitration.CapabilityHoldAcknowledger"
+ "SiriCrossDeviceArbitration.CapabilityHoldDecider"
+ "SiriCrossDeviceArbitration.HoldConfirmationMatcher"
+ "SpeechRequest"
+ "TimedOut"
+ "TwoShotFeedback"
+ "TwoShotPrompt"
+ "Unknown(%ld)"
+ "UtteranceGrading"
+ "WPHeySiriNeedsIdentity"
+ "WPHeySiriRPIdentity"
+ "[SiriDeviceRouting] Generation mismatch: expected %llu, got %llu. Discarding stale data."
+ "[SiriDeviceRouting] No election data found in defaults."
+ "[SiriDeviceRouting] Read election data: %lu results, generation: %llu"
+ "[SiriDeviceRouting] Wrote election data: %lu results, generation: %llu"
+ "_SCDAIsLocalEligibleRoutingTarget"
+ "absent"
+ "accepted a hold confirmation from %{private}s that this exchange didn't receive; not acknowledged"
+ "acknowledged"
+ "activation kind %@ registered with no identity"
+ "adjusted voice trigger"
+ "alarm"
+ "alert firing voice trigger"
+ "an untagged election resolved while an identity was held for standby"
+ "ask"
+ "candidates"
+ "cc=%d epId=%@ MyriadRecord: hash=%#06X,good=%03d,conf=%d,dc=%@,pt=%d,tb=%d,isMe=%@,g=%d%@"
+ "com.apple.scda.routingTargetReleaseObserver"
+ "com.apple.siri.crossdevicearbitration.electionledger"
+ "com.apple.siri.crossdevicearbitration.electionledger.receiver"
+ "com.apple.siri.crossdevicearbitration.electionledger.receiver.delivery"
+ "com.apple.siri.crossdevicearbitration.standbyobserver.delivery"
+ "com.apple.siri.deviceselection"
+ "com.apple.siri.deviceselection.allow"
+ "com.apple.siri.myriad.runner_up.hold.engaged"
+ "com.apple.siri.myriad.runner_up.release.lost"
+ "com.apple.siri.myriad.runner_up.release.won"
+ "com.apple.siri.myriad.runner_up.standby.abandoned"
+ "com.apple.siri.scda.electionledger.publisher"
+ "com.apple.siri.scda.siriDeviceRouting-hold"
+ "configurationGeneration"
+ "confirmationIdentifier"
+ "couldn't ask %{private}s for its document: %{private}@"
+ "couldn't encode a %{public}s for %{private}s: %{private}@"
+ "couldn't send a %{public}s to %{private}s (attempt %ld of %ld): %{private}@"
+ "couldn't send the local document to %{private}s: %{private}@"
+ "dealloc"
+ "decision(for:reason:detail:)"
+ "device"
+ "device_selection"
+ "device_selection_shadow"
+ "didWin"
+ "direct trigger"
+ "document"
+ "document from %{private}s: %{public}s"
+ "documentRequest"
+ "electionId"
+ "electionLedger"
+ "eligible"
+ "emergencyFallback"
+ "evicted"
+ "exchange already started; returning it rather than starting a second"
+ "exchange started, launch %llu, standby target=%{bool}d, source declared=%{bool}d"
+ "features"
+ "goodness score voice trigger"
+ "hasIdsId"
+ "history"
+ "hold acknowledgement from %{private}s recorded=%{bool}d"
+ "hold confirmation v%u from %{private}s accepted=%{bool}d"
+ "hold decline from %{private}s recorded=%{bool}d"
+ "holdAcknowledgement"
+ "holdConfirmation"
+ "holdDecline"
+ "identity"
+ "identity %llu registered %@, then %@"
+ "identity-missing"
+ "in-task voice trigger"
+ "init()"
+ "intercom"
+ "launchIdentifier"
+ "launchSequence"
+ "maximum"
+ "minimum"
+ "monitorDataSiriDeviceRouting"
+ "no-election"
+ "not"
+ "not holding for a winner with no document that isn't on the capability channel: it can't release this device"
+ "observed"
+ "pending"
+ "present"
+ "provisional"
+ "q24@?0@\"SCDAElectionLedgerEntry\"8@\"SCDAElectionLedgerEntry\"16"
+ "rawValue"
+ "rejected as another election's"
+ "resolved"
+ "resolvedAt"
+ "roles"
+ "roomName"
+ "set"
+ "siriConfiguration"
+ "siriDeviceRouting"
+ "siriDeviceRoutingCapabilities"
+ "siriDeviceRoutingRemoteExecution"
+ "softlink:r:path:/System/Library/PrivateFrameworks/IDS.framework/IDS"
+ "standby begin announced with no identity"
+ "standby end announced with no identity"
+ "state machine returned to no activity"
+ "superseded by a %@ activation"
+ "teardown"
+ "timeout"
+ "timer"
+ "undecodable hold acknowledgement from %{private}s"
+ "undecodable hold confirmation from %{private}s"
+ "undecodable hold decline from %{private}s"
+ "unknown"
+ "v16@?0@\"<SCDAStandbyAnnouncerListening>\"8"
+ "v16@?0@\"NSArray\"8"
+ "v20@?0@\"NSString\"8S16"
+ "v28@?0@\"NSString\"8S16q20"
+ "v32@?0@\"NSString\"8@\"NSNumber\"16^B24"
+ "voice trigger"
+ "watch direct trigger"
+ "watch voice trigger"
+ "won with a fixed trigger hash; no hold confirmations sent, since none could be told apart from another election's"
+ "won, but this device doesn't claim the standby source role; no hold confirmations sent"
+ "won: loser %ld negotiates %{public}s"
- "%s #scda BTLE processing advert in state: %@ from: %@ BTLE address= %@ record= %@ advData= %@"
- "%s #scda adjustedScoreOverride was set: %du"
- "%s BTLE notify myriad loss"
- "%s BTLE notify myriad won"
- "%s Dequeueing command for Myriad decision: %@ (reason = %@)."
- "%s Dequeuing after %f seconds for Myriad decision (reason = %@) and dequeue signal %zd."
- "%s Myriad Delay Monitor Begin (%@)"
- "%s Myriad decision had %d block(s) waiting"
- "%s Queueing command waiting for Myriad decision: %@ (reason = %@)."
- "%s cdaId: %@, state: %@, withDecision: %@, withPreviousDecision: %@, timeSincePreviousDecision: %llu, withWinningDevice: %@ (score: %d), withThisDevice: %@ (score: %d), withParticipants: %@, withRawScore:%u, withBoost:%@, withTrumpReason:%@"
- "+[SCDAVoiceTriggerCalculation calculateRepeatVoiceTrigger:withOldRecord:device:adjustment:constantGoodness:evaluator:andContext:]"
- "-[SCDAGoodnessScoreEvaluator getMyriadAdjustedBoostForGoodnessScoreContext:]"
- "-[SCDAInstrumentation logCDAElectionDecisionMade:withDecision:withPreviousDecision:timeSincePreviousDecision:withWinningDevice:withThisDevice:withParticipants:withRawScore:withBoost:withCdaId:currentRequestId:withTimestamp:]_block_invoke"
- "-[SCDAMonitor _resultsSeen:generation:]"
- "[MultiStage] Generation mismatch: expected %llu, got %llu. Discarding stale data."
- "[MultiStage] No election data found in defaults."
- "[MultiStage] Read election data: %lu results, generation: %llu"
- "[MultiStage] Wrote election data: %lu results, generation: %llu"
- "cc=%d epId=%@ MyriadRecord: hash=%#06X,good=%03d,conf=%d,dc=%@,pt=%d,tb=%d,isMe=%@,g=%d"
- "monitorDataHandoff"
- "\x91"
```
