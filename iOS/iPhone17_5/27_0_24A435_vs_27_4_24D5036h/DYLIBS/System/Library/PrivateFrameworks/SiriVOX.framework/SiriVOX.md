## SiriVOX

> `/System/Library/PrivateFrameworks/SiriVOX.framework/SiriVOX`

```diff

-3600.52.7.0.0
-  __TEXT.__text: 0x84418
-  __TEXT.__objc_methlist: 0x8b58
-  __TEXT.__const: 0x124
-  __TEXT.__constg_swiftt: 0x8c
-  __TEXT.__swift5_typeref: 0x97
-  __TEXT.__swift5_fieldmd: 0x38
-  __TEXT.__swift5_types: 0x8
-  __TEXT.__cstring: 0x11850
+3610.18.1.0.0
+  __TEXT.__text: 0x8d408
+  __TEXT.__objc_methlist: 0x92c4
+  __TEXT.__const: 0x180
+  __TEXT.__constg_swiftt: 0xc8
+  __TEXT.__swift5_typeref: 0x10b
+  __TEXT.__swift5_fieldmd: 0x70
+  __TEXT.__swift5_types: 0xc
+  __TEXT.__cstring: 0x12441
   __TEXT.__swift5_capture: 0x78
-  __TEXT.__swift5_reflstr: 0x16
-  __TEXT.__gcc_except_tab: 0x57c
-  __TEXT.__oslogstring: 0x89be
+  __TEXT.__swift5_reflstr: 0x28
+  __TEXT.__oslogstring: 0x9a18
+  __TEXT.__gcc_except_tab: 0x710
   __TEXT.__dlopen_cstrs: 0xda
-  __TEXT.__unwind_info: 0x23c8
+  __TEXT.__unwind_info: 0x2690
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2be8
-  __DATA_CONST.__objc_classlist: 0x668
+  __DATA_CONST.__const: 0x2eb0
+  __DATA_CONST.__objc_classlist: 0x6a0
   __DATA_CONST.__objc_catlist: 0x48
-  __DATA_CONST.__objc_protolist: 0x2d8
+  __DATA_CONST.__objc_protolist: 0x2f0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3d70
-  __DATA_CONST.__objc_protorefs: 0x48
-  __DATA_CONST.__objc_superrefs: 0x498
-  __DATA_CONST.__objc_arraydata: 0x980
-  __DATA_CONST.__got: 0x788
-  __AUTH_CONST.__const: 0xc28
-  __AUTH_CONST.__cfstring: 0x5fe0
-  __AUTH_CONST.__objc_const: 0x13688
+  __DATA_CONST.__objc_selrefs: 0x4230
+  __DATA_CONST.__objc_protorefs: 0x50
+  __DATA_CONST.__objc_superrefs: 0x4c8
+  __DATA_CONST.__objc_arraydata: 0x990
+  __DATA_CONST.__got: 0x800
+  __AUTH_CONST.__const: 0xd10
+  __AUTH_CONST.__cfstring: 0x63e0
+  __AUTH_CONST.__objc_const: 0x145d0
   __AUTH_CONST.__objc_arrayobj: 0x78
-  __AUTH_CONST.__objc_intobj: 0xe58
+  __AUTH_CONST.__objc_intobj: 0xe70
   __AUTH_CONST.__objc_dictobj: 0x348
-  __AUTH_CONST.__auth_got: 0x6d8
-  __AUTH.__objc_data: 0x40b0
-  __AUTH.__data: 0x38
-  __DATA.__objc_ivar: 0xca8
-  __DATA.__data: 0x2260
-  __DATA.__bss: 0x268
+  __AUTH_CONST.__auth_got: 0x7e8
+  __AUTH.__objc_data: 0x4358
+  __AUTH.__data: 0x60
+  __DATA.__objc_ivar: 0xdb4
+  __DATA.__data: 0x2340
+  __DATA.__bss: 0x280
+  __DATA.__common: 0x18
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 093117F2-7CB7-3656-AEDF-08911F2E816A
-  Functions: 3142
-  Symbols:   6675
-  CStrings:  2252
+  UUID: 8D759155-7153-31FE-8B5D-0080EDF26099
+  Functions: 3381
+  Symbols:   7068
+  CStrings:  2393
 
Symbols:
+ -[SVXAFUtilitiesWrapper af_IsLinwoodEnabled]
+ -[SVXAceViewHandler _chunkHasSpeakableText:]
+ -[SVXAceViewHandler _endStreamWithIdentifier:error:]
+ -[SVXAceViewHandler _firstProducedSpeechDidStartForStreamIdentifier:]
+ -[SVXAceViewHandler _speakAceView:speakableText:speakableStreamId:isFollowUpQuestion:isExpository:taskTracker:completion:]
+ -[SVXAceViewHandler _speakableStreamerForStreamIdentifier:]
+ -[SVXAceViewHandler _usesSpeakableStreamer]
+ -[SVXAceViewHandler setSpeakableFragmentContexts:]
+ -[SVXAceViewHandler setSpeakableStreamers:]
+ -[SVXAceViewHandler setStreamsAwaitingFirstSpeech:]
+ -[SVXAceViewHandler setStreamsAwaitingFollowUpSpeech:]
+ -[SVXAceViewHandler setStreamsWithDeferredStop:]
+ -[SVXAceViewHandler setStreamsWithProducedSpeech:]
+ -[SVXAceViewHandler speakableFragmentContexts]
+ -[SVXAceViewHandler speakableStreamer:didProduceSpeakableText:]
+ -[SVXAceViewHandler speakableStreamerDidDetectFollowUp:]
+ -[SVXAceViewHandler speakableStreamers]
+ -[SVXAceViewHandler streamsAwaitingFirstSpeech]
+ -[SVXAceViewHandler streamsAwaitingFollowUpSpeech]
+ -[SVXAceViewHandler streamsWithDeferredStop]
+ -[SVXAceViewHandler streamsWithProducedSpeech]
+ -[SVXHomePodUIBridgeClientDelegate _handleDirectedSpeechDetected]
+ -[SVXHomePodUIBridgeClientDelegate _handleDirectedSpeechSelected]
+ -[SVXHomePodUIBridgeClientDelegate _handleSpeechMitigated]
+ -[SVXHomePodUIBridgeClientDelegate _openFollowUpWindow]
+ -[SVXHomePodUIBridgeClientDelegate _resetLASWindowState]
+ -[SVXHomePodUIBridgeClientDelegate _sendPrompt]
+ -[SVXHomePodUIBridgeClientDelegate _tearDownForDismissal]
+ -[SVXHomePodUIBridgeClientDelegate _tearDownLASWindow]
+ -[SVXHomePodUIBridgeClientDelegate _unduckTTSIfNeeded]
+ -[SVXHomePodUIBridgeClientDelegate attendingStatusChanged:]
+ -[SVXHomePodUIBridgeClientDelegate cancelPendingFollowUpActivation]
+ -[SVXHomePodUIBridgeClientDelegate didDetectSameUserSpeech]
+ -[SVXHomePodUIBridgeClientDelegate didDetectUserSpeech]
+ -[SVXHomePodUIBridgeClientDelegate didDuckTTS]
+ -[SVXHomePodUIBridgeClientDelegate didFinishPlayback]
+ -[SVXHomePodUIBridgeClientDelegate discardPendingTTSPrewarm]
+ -[SVXHomePodUIBridgeClientDelegate duckTTSToVolume:rampTime:completion:]
+ -[SVXHomePodUIBridgeClientDelegate lasAttendingTimeoutSeconds]
+ -[SVXHomePodUIBridgeClientDelegate orchestrationDidPresentResponseFullyInApp]
+ -[SVXHomePodUIBridgeClientDelegate pauseTTS]
+ -[SVXHomePodUIBridgeClientDelegate playbackFinished]
+ -[SVXHomePodUIBridgeClientDelegate promptPending]
+ -[SVXHomePodUIBridgeClientDelegate resumeTTS]
+ -[SVXHomePodUIBridgeClientDelegate scheduleTTSPrewarm:]
+ -[SVXHomePodUIBridgeClientDelegate sessionDismissed]
+ -[SVXHomePodUIBridgeClientDelegate sessionStateHandler:didTransitionFromState:toState:forEvent:machAbsoluteTime:]
+ -[SVXHomePodUIBridgeClientDelegate sessionStateHandler]
+ -[SVXHomePodUIBridgeClientDelegate setDidDuckTTS:]
+ -[SVXHomePodUIBridgeClientDelegate setLasAttendingTimeoutSeconds:]
+ -[SVXHomePodUIBridgeClientDelegate setPlaybackFinished:]
+ -[SVXHomePodUIBridgeClientDelegate setPromptPending:]
+ -[SVXHomePodUIBridgeClientDelegate setSessionDismissed:]
+ -[SVXHomePodUIBridgeClientDelegate setSessionStateHandler:]
+ -[SVXHomePodUIBridgeClientDelegate setSpeculativeLASActivationContext:]
+ -[SVXHomePodUIBridgeClientDelegate setSruifClient:]
+ -[SVXHomePodUIBridgeClientDelegate showAssetsDownloadNotificationPrompt]
+ -[SVXHomePodUIBridgeClientDelegate siriDismissedForRelaunch]
+ -[SVXHomePodUIBridgeClientDelegate siriDismissed]
+ -[SVXHomePodUIBridgeClientDelegate speculativeLASActivationContext]
+ -[SVXHomePodUIBridgeClientDelegate sruifClient]
+ -[SVXHomePodUIBridgeClientDelegate willStartPlayback]
+ -[SVXMissingAssetActivationDecision .cxx_destruct]
+ -[SVXMissingAssetActivationDecision declineError]
+ -[SVXMissingAssetActivationDecision initWithDeclineError:promptLocalizationKey:]
+ -[SVXMissingAssetActivationDecision promptLocalizationKey]
+ -[SVXMissingAssetActivationGuard .cxx_destruct]
+ -[SVXMissingAssetActivationGuard _refreshSiriAvailability]
+ -[SVXMissingAssetActivationGuard _siriAvailabilityChanged]
+ -[SVXMissingAssetActivationGuard dealloc]
+ -[SVXMissingAssetActivationGuard decisionForActivationIdentifier:]
+ -[SVXMissingAssetActivationGuard initWithAvailabilityReporter:siriAvailabilityProvider:instrumentationUtils:]
+ -[SVXMissingAssetActivationGuard init]
+ -[SVXMissingAssetActivationGuard setSiriAvailability:]
+ -[SVXMissingAssetActivationGuard siriAvailability]
+ -[SVXMyriadDeviceManager startAdvertising:withSCDAGoodnessScoreContext:withSCDAAudioContext:electionIdentity:completion:]
+ -[SVXMyriadHostDevice startAdvertising:withSCDAGoodnessScoreContext:withSCDAAudioContext:electionIdentity:completion:]
+ -[SVXSession _deactivateAfterLASAttendingStopped]
+ -[SVXSession _electionLedger]
+ -[SVXSession _handleStartListenAfterSpeaking:record:taskTracker:atEndOfSpeech:]
+ -[SVXSession _isContinuousConversationActive]
+ -[SVXSession _isRootRequestHoldToTalk]
+ -[SVXSession _releaseAudioSessionForFollowUpWindowIfRequestEnded]
+ -[SVXSession _shouldIgnoreUnscopedCloseAssistant:]
+ -[SVXSession _showListeningIfFollowUpWindowOpen]
+ -[SVXSession _useElectionLedger:]
+ -[SVXSession _waitForLedgerDecisionForElection:usingHandler:]
+ -[SVXSession beginElectionWithIdentity:]
+ -[SVXSession currentActivationContext]
+ -[SVXSession endContinuousConversation]
+ -[SVXSession fireIdleTimerForTesting]
+ -[SVXSession releaseAudioSessionIfIdleForReason:]
+ -[SVXSession speechSynthesizerDidFailStreamWithError:taskTracker:]
+ -[SVXSession speechSynthesizerDidFinishPlaybackWithTaskTracker:queueIsEmpty:]
+ -[SVXSession uiBridgeClientDidOpenFollowUpWindow]
+ -[SVXSession uiBridgeClientDidRestoreFollowUpWindow]
+ -[SVXSessionIdleTimer fireSessionIdleTimersNow]
+ -[SVXSessionManager _currentOrchestrationMode]
+ -[SVXSessionManager _handleEndSessionTestHook]
+ -[SVXSessionManager _handleSiriCapabilitiesChanged]
+ -[SVXSessionManager _invalidateStaleSessionForOrchestrationModeChange]
+ -[SVXSessionManager _isDeviceSelectionShadowMode]
+ -[SVXSessionManager _refreshOrchestrationMode]
+ -[SVXSessionManager _registerEndSessionTestHook]
+ -[SVXSessionManager _siriCapabilitiesDidChange]
+ -[SVXSessionManager dealloc]
+ -[SVXSessionManager myriadSessionDidStartWithCdaId:]
+ -[SVXSessionUtils isUserInitiatedDeviceActivationWithContext:]
+ -[SVXShadowComparisonLogger .cxx_destruct]
+ -[SVXShadowComparisonLogger _scoreBoostsFrom:]
+ -[SVXShadowComparisonLogger electionBegan]
+ -[SVXShadowComparisonLogger initWithEmit:]
+ -[SVXShadowComparisonLogger init]
+ -[SVXShadowComparisonLogger myriadReported]
+ -[SVXShadowComparisonLogger myriadSessionDidStartWithCdaId:]
+ -[SVXShadowComparisonLogger recordAnswerForElection:won:localScore:error:machDuration:]
+ -[SVXShadowLocalScore .cxx_destruct]
+ -[SVXShadowLocalScore audioOrderDeviceCount]
+ -[SVXShadowLocalScore audioOrderPosition]
+ -[SVXShadowLocalScore boostsApplied]
+ -[SVXShadowLocalScore confidence]
+ -[SVXShadowLocalScore deviceClass]
+ -[SVXShadowLocalScore deviceGroup]
+ -[SVXShadowLocalScore goodness]
+ -[SVXShadowLocalScore initWithGoodness:confidence:deviceGroup:deviceClass:productType:boostsApplied:audioOrderPosition:audioOrderDeviceCount:]
+ -[SVXShadowLocalScore productType]
+ -[SVXShadowRecencyDonor .cxx_destruct]
+ -[SVXShadowRecencyDonor activationBegan]
+ -[SVXShadowRecencyDonor initWithNow:continuousUptime:donate:]
+ -[SVXShadowRecencyDonor init]
+ -[SVXShadowRecencyDonor myriadWon]
+ -[SVXSiriActivationListenerDelegate initWithSiriActivationListener:mainQueuePerformer:siriActivationSupportPredicate:virtualDeviceManager:instrumentationUtils:activationUtils:]
+ -[SVXSpeakableFragmentContext .cxx_destruct]
+ -[SVXSpeakableFragmentContext aceView]
+ -[SVXSpeakableFragmentContext initWithAceView:isExpository:taskTracker:]
+ -[SVXSpeakableFragmentContext isExpository]
+ -[SVXSpeakableFragmentContext taskTracker]
+ -[SVXSpeechSynthesisUtils isPhaticPrompt:]
+ -[SVXSpeechSynthesizer _handleContextFailedBeforeStreamStart:error:]
+ -[SVXSpeechSynthesizer _handleSpeakingContextFinishedWithoutAudio:]
+ -[SVXSpeechSynthesizer _holdAudioSessionAssertion:forStreamId:]
+ -[SVXSpeechSynthesizer _releaseAllStreamAudioSessionAssertions]
+ -[SVXSpeechSynthesizer _releaseAudioSessionAssertionForStreamId:]
+ -[SVXSpeechSynthesizer hasStreamWithStreamId:]
+ GCC_except_table1174
+ GCC_except_table1191
+ GCC_except_table1192
+ GCC_except_table1248
+ GCC_except_table1520
+ GCC_except_table1662
+ GCC_except_table1663
+ GCC_except_table1702
+ GCC_except_table1708
+ GCC_except_table1709
+ GCC_except_table1741
+ GCC_except_table1763
+ GCC_except_table1764
+ GCC_except_table1851
+ GCC_except_table1853
+ GCC_except_table1854
+ GCC_except_table1967
+ GCC_except_table2032
+ GCC_except_table2033
+ GCC_except_table2167
+ GCC_except_table2178
+ GCC_except_table2180
+ GCC_except_table2185
+ GCC_except_table2198
+ GCC_except_table2200
+ GCC_except_table2364
+ GCC_except_table2489
+ GCC_except_table2492
+ GCC_except_table2496
+ GCC_except_table2498
+ GCC_except_table2500
+ GCC_except_table2502
+ GCC_except_table2519
+ GCC_except_table2520
+ GCC_except_table2556
+ GCC_except_table2649
+ GCC_except_table2653
+ GCC_except_table2655
+ GCC_except_table2658
+ GCC_except_table2968
+ GCC_except_table3123
+ GCC_except_table3198
+ GCC_except_table525
+ GCC_except_table537
+ GCC_except_table547
+ GCC_except_table779
+ _AFDeviceSelectionParticipating
+ _CFNotificationCenterRemoveObserver
+ _NSDebugDescriptionErrorKey
+ _NSSelectorFromString
+ _NSStringFromAFSiriOrchestrationMode
+ _NSStringFromAFSiriUnavailabilityReasons
+ _OBJC_CLASS_$_AFDialogPhase
+ _OBJC_CLASS_$_CDASchemaCDAClientEvent
+ _OBJC_CLASS_$_CDASchemaCDAClientEventMetadata
+ _OBJC_CLASS_$_CDASchemaCDADeviceSelectionDecisionMade
+ _OBJC_CLASS_$_CDASchemaCDADeviceSelectionScoreBoosts
+ _OBJC_CLASS_$_DeviceSelectionSignalDonation
+ _OBJC_CLASS_$_SCDADevice
+ _OBJC_CLASS_$_SCDAElectionLedger
+ _OBJC_CLASS_$_SISchemaErrorInfo
+ _OBJC_CLASS_$_SISchemaUEIUUFRReady
+ _OBJC_CLASS_$_SRUIFSiriSessionStateHandler
+ _OBJC_CLASS_$_SRUIFUIBridgeClient
+ _OBJC_CLASS_$_SVXMissingAssetActivationDecision
+ _OBJC_CLASS_$_SVXMissingAssetActivationGuard
+ _OBJC_CLASS_$_SVXShadowComparisonLogger
+ _OBJC_CLASS_$_SVXShadowLocalScore
+ _OBJC_CLASS_$_SVXShadowRecencyDonor
+ _OBJC_CLASS_$_SVXSpeakableFragmentContext
+ _OBJC_CLASS_$__TtC7SiriVOX20SVXSpeakableStreamer
+ _OBJC_IVAR_$_SVXAceViewHandler._speakableFragmentContexts
+ _OBJC_IVAR_$_SVXAceViewHandler._speakableStreamers
+ _OBJC_IVAR_$_SVXAceViewHandler._streamsAwaitingFirstSpeech
+ _OBJC_IVAR_$_SVXAceViewHandler._streamsAwaitingFollowUpSpeech
+ _OBJC_IVAR_$_SVXAceViewHandler._streamsWithDeferredStop
+ _OBJC_IVAR_$_SVXAceViewHandler._streamsWithProducedSpeech
+ _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._attendingStateQueue
+ _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._didDuckTTS
+ _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._lasAttendingTimeoutSeconds
+ _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._playbackFinished
+ _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._promptPending
+ _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._sessionDismissed
+ _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._sessionStateHandler
+ _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._speculativeLASActivationContext
+ _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._sruifClient
+ _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._sruifDelegateQueue
+ _OBJC_IVAR_$_SVXMissingAssetActivationDecision._declineError
+ _OBJC_IVAR_$_SVXMissingAssetActivationDecision._promptLocalizationKey
+ _OBJC_IVAR_$_SVXMissingAssetActivationGuard._availabilityReporter
+ _OBJC_IVAR_$_SVXMissingAssetActivationGuard._instrumentationUtils
+ _OBJC_IVAR_$_SVXMissingAssetActivationGuard._refreshLock
+ _OBJC_IVAR_$_SVXMissingAssetActivationGuard._siriAvailability
+ _OBJC_IVAR_$_SVXMissingAssetActivationGuard._siriAvailabilityProvider
+ _OBJC_IVAR_$_SVXSession._electionIdentity
+ _OBJC_IVAR_$_SVXSession._electionLedgerOverride
+ _OBJC_IVAR_$_SVXSession._hasEndedContinuousConversation
+ _OBJC_IVAR_$_SVXSession._isAwaitingFollowUpActivation
+ _OBJC_IVAR_$_SVXSession._isFollowUpQuestionPending
+ _OBJC_IVAR_$_SVXSession._isLASFollowUpWindowOpen
+ _OBJC_IVAR_$_SVXSession._isLASFollowUpWindowReleasePending
+ _OBJC_IVAR_$_SVXSession._launchSignpostIsButton
+ _OBJC_IVAR_$_SVXSession._ledgerDeliveryQueue
+ _OBJC_IVAR_$_SVXSession._rootRequestWasHoldToTalk
+ _OBJC_IVAR_$_SVXSessionManager._contextOrchestrationMode
+ _OBJC_IVAR_$_SVXSessionManager._currentSessionNeedsRebuild
+ _OBJC_IVAR_$_SVXSessionManager._currentSessionOrchestrationMode
+ _OBJC_IVAR_$_SVXSessionManager._endSessionNotifyToken
+ _OBJC_IVAR_$_SVXSessionManager._hasLoggedDeferredTeardown
+ _OBJC_IVAR_$_SVXSessionManager._missingAssetGuard
+ _OBJC_IVAR_$_SVXSessionManager._orchestrationMode
+ _OBJC_IVAR_$_SVXSessionManager._sessionUtils
+ _OBJC_IVAR_$_SVXSessionManager._shadowComparisonLogger
+ _OBJC_IVAR_$_SVXSessionManager._shadowRecencyDonor
+ _OBJC_IVAR_$_SVXShadowComparisonLogger._answeredElectionToken
+ _OBJC_IVAR_$_SVXShadowComparisonLogger._decisionLatencyMs
+ _OBJC_IVAR_$_SVXShadowComparisonLogger._deviceSelectionWon
+ _OBJC_IVAR_$_SVXShadowComparisonLogger._electionCdaId
+ _OBJC_IVAR_$_SVXShadowComparisonLogger._emit
+ _OBJC_IVAR_$_SVXShadowComparisonLogger._latestElectionToken
+ _OBJC_IVAR_$_SVXShadowComparisonLogger._localScore
+ _OBJC_IVAR_$_SVXShadowComparisonLogger._loggedCdaId
+ _OBJC_IVAR_$_SVXShadowComparisonLogger._myriadCdaId
+ _OBJC_IVAR_$_SVXShadowComparisonLogger._selectionError
+ _OBJC_IVAR_$_SVXShadowLocalScore._audioOrderDeviceCount
+ _OBJC_IVAR_$_SVXShadowLocalScore._audioOrderPosition
+ _OBJC_IVAR_$_SVXShadowLocalScore._boostsApplied
+ _OBJC_IVAR_$_SVXShadowLocalScore._confidence
+ _OBJC_IVAR_$_SVXShadowLocalScore._deviceClass
+ _OBJC_IVAR_$_SVXShadowLocalScore._deviceGroup
+ _OBJC_IVAR_$_SVXShadowLocalScore._goodness
+ _OBJC_IVAR_$_SVXShadowLocalScore._productType
+ _OBJC_IVAR_$_SVXShadowRecencyDonor._continuousUptime
+ _OBJC_IVAR_$_SVXShadowRecencyDonor._donate
+ _OBJC_IVAR_$_SVXShadowRecencyDonor._now
+ _OBJC_IVAR_$_SVXShadowRecencyDonor._pendingActivationDate
+ _OBJC_IVAR_$_SVXShadowRecencyDonor._pendingActivationUptime
+ _OBJC_IVAR_$_SVXSpeakableFragmentContext._aceView
+ _OBJC_IVAR_$_SVXSpeakableFragmentContext._isExpository
+ _OBJC_IVAR_$_SVXSpeakableFragmentContext._taskTracker
+ _OBJC_IVAR_$_SVXSpeechSynthesizer._streamAudioSessionAssertions
+ _OBJC_IVAR_$_SVXSpeechSynthesizer._streamTaskTrackers
+ _OBJC_IVAR_$_SVXSpeechSynthesizer._streamsWithFinishedPlayback
+ _OBJC_METACLASS_$_SVXMissingAssetActivationDecision
+ _OBJC_METACLASS_$_SVXMissingAssetActivationGuard
+ _OBJC_METACLASS_$_SVXShadowComparisonLogger
+ _OBJC_METACLASS_$_SVXShadowLocalScore
+ _OBJC_METACLASS_$_SVXShadowRecencyDonor
+ _OBJC_METACLASS_$_SVXSpeakableFragmentContext
+ _OBJC_METACLASS_$__TtC7SiriVOX20SVXSpeakableStreamer
+ _SCDAToSISchemaUUID
+ _SVXDeclineErrorForSiriStatus
+ _SVXMillisecondsFromMachDuration.once
+ _SVXMillisecondsFromMachDuration.timebase
+ __CLASS_METHODS__TtC7SiriVOX20SVXSpeakableStreamer
+ __CLASS_PROPERTIES__TtC7SiriVOX20SVXSpeakableStreamer
+ __DATA__TtC7SiriVOX20SVXSpeakableStreamer
+ __INSTANCE_METHODS__TtC7SiriVOX20SVXSpeakableStreamer
+ __IVARS__TtC7SiriVOX20SVXSpeakableStreamer
+ __METACLASS_DATA__TtC7SiriVOX20SVXSpeakableStreamer
+ __OBJC_$_INSTANCE_METHODS_SVXMissingAssetActivationDecision
+ __OBJC_$_INSTANCE_METHODS_SVXMissingAssetActivationGuard
+ __OBJC_$_INSTANCE_METHODS_SVXShadowComparisonLogger
+ __OBJC_$_INSTANCE_METHODS_SVXShadowLocalScore
+ __OBJC_$_INSTANCE_METHODS_SVXShadowRecencyDonor
+ __OBJC_$_INSTANCE_METHODS_SVXSpeakableFragmentContext
+ __OBJC_$_INSTANCE_VARIABLES_SVXMissingAssetActivationDecision
+ __OBJC_$_INSTANCE_VARIABLES_SVXMissingAssetActivationGuard
+ __OBJC_$_INSTANCE_VARIABLES_SVXShadowComparisonLogger
+ __OBJC_$_INSTANCE_VARIABLES_SVXShadowLocalScore
+ __OBJC_$_INSTANCE_VARIABLES_SVXShadowRecencyDonor
+ __OBJC_$_INSTANCE_VARIABLES_SVXSpeakableFragmentContext
+ __OBJC_$_PROP_LIST_SVXMissingAssetActivationDecision
+ __OBJC_$_PROP_LIST_SVXMissingAssetActivationGuard
+ __OBJC_$_PROP_LIST_SVXShadowLocalScore
+ __OBJC_$_PROP_LIST_SVXSpeakableFragmentContext
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_SRUIFUIBridgeClientDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_SVXMyriadResponseDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_SVXSpeechSynthesisListening
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT__TtP7SiriVOX28SVXSpeakableStreamerDelegate_
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SRUIFSiriSessionStateHandlerDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SRUIFUIBridgeClientDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS__TtP7SiriVOX28SVXSpeakableStreamerDelegate_
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SRUIFSiriSessionStateHandlerDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SRUIFUIBridgeClientDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES__TtP7SiriVOX28SVXSpeakableStreamerDelegate_
+ __OBJC_$_PROTOCOL_REFS_SRUIFSiriSessionStateHandlerDelegate
+ __OBJC_$_PROTOCOL_REFS_SRUIFUIBridgeClientDelegate
+ __OBJC_CLASS_RO_$_SVXMissingAssetActivationDecision
+ __OBJC_CLASS_RO_$_SVXMissingAssetActivationGuard
+ __OBJC_CLASS_RO_$_SVXShadowComparisonLogger
+ __OBJC_CLASS_RO_$_SVXShadowLocalScore
+ __OBJC_CLASS_RO_$_SVXShadowRecencyDonor
+ __OBJC_CLASS_RO_$_SVXSpeakableFragmentContext
+ __OBJC_LABEL_PROTOCOL_$_SRUIFSiriSessionStateHandlerDelegate
+ __OBJC_LABEL_PROTOCOL_$_SRUIFUIBridgeClientDelegate
+ __OBJC_LABEL_PROTOCOL_$__TtP7SiriVOX28SVXSpeakableStreamerDelegate_
+ __OBJC_METACLASS_RO_$_SVXMissingAssetActivationDecision
+ __OBJC_METACLASS_RO_$_SVXMissingAssetActivationGuard
+ __OBJC_METACLASS_RO_$_SVXShadowComparisonLogger
+ __OBJC_METACLASS_RO_$_SVXShadowLocalScore
+ __OBJC_METACLASS_RO_$_SVXShadowRecencyDonor
+ __OBJC_METACLASS_RO_$_SVXSpeakableFragmentContext
+ __OBJC_PROTOCOL_$_SRUIFSiriSessionStateHandlerDelegate
+ __OBJC_PROTOCOL_$_SRUIFUIBridgeClientDelegate
+ __OBJC_PROTOCOL_$__TtP7SiriVOX28SVXSpeakableStreamerDelegate_
+ __PROPERTIES__TtC7SiriVOX20SVXSpeakableStreamer
+ __PROTOCOL_INSTANCE_METHODS_OPT__TtP7SiriVOX28SVXSpeakableStreamerDelegate_
+ __PROTOCOL_INSTANCE_METHODS__TtP7SiriVOX28SVXSpeakableStreamerDelegate_
+ __PROTOCOL_METHOD_TYPES__TtP7SiriVOX28SVXSpeakableStreamerDelegate_
+ __PROTOCOL__TtP7SiriVOX28SVXSpeakableStreamerDelegate_
+ __SVXSessionGetRecentSpeechSynthesisEndTimestamp
+ __SVXStoreDemoGetLocalizationKeyForStyle2
+ ___108-[SVXAceViewHandler streamingConsumerRequestsExecution:command:shouldWaitForAnimationCompletion:completion:]_block_invoke_4
+ ___118-[SVXMyriadHostDevice startAdvertising:withSCDAGoodnessScoreContext:withSCDAAudioContext:electionIdentity:completion:]_block_invoke
+ ___122-[SVXAceViewHandler _speakAceView:speakableText:speakableStreamId:isFollowUpQuestion:isExpository:taskTracker:completion:]_block_invoke
+ ___27-[SVXSession allTimersIdle]_block_invoke_2
+ ___29-[SVXShadowRecencyDonor init]_block_invoke
+ ___29-[SVXShadowRecencyDonor init]_block_invoke_2
+ ___29-[SVXShadowRecencyDonor init]_block_invoke_3
+ ___29-[SVXShadowRecencyDonor init]_block_invoke_4
+ ___33-[SVXShadowComparisonLogger init]_block_invoke
+ ___37-[SVXSession fireIdleTimerForTesting]_block_invoke
+ ___38-[SVXMissingAssetActivationGuard init]_block_invoke
+ ___39-[SVXSession endContinuousConversation]_block_invoke
+ ___39-[SVXSessionManager initiateEmergency:]_block_invoke
+ ___46-[SVXHomePodUIBridgeClientDelegate invalidate]_block_invoke
+ ___47-[SVXSessionIdleTimer fireSessionIdleTimersNow]_block_invoke
+ ___47-[SVXSessionManager _siriCapabilitiesDidChange]_block_invoke
+ ___48-[SVXMyriadHostDevice scdaWillStartWithSession:]_block_invoke
+ ___48-[SVXSessionManager _registerEndSessionTestHook]_block_invoke
+ ___48-[SVXSessionManager _registerEndSessionTestHook]_block_invoke_2
+ ___49-[SVXSession releaseAudioSessionIfIdleForReason:]_block_invoke
+ ___49-[SVXSession uiBridgeClientDidOpenFollowUpWindow]_block_invoke
+ ___52-[SVXAceViewHandler _endStreamWithIdentifier:error:]_block_invoke
+ ___52-[SVXSession uiBridgeClientDidRestoreFollowUpWindow]_block_invoke
+ ___52-[SVXSessionManager myriadSessionDidStartWithCdaId:]_block_invoke
+ ___53-[SVXHomePodUIBridgeClientDelegate didFinishPlayback]_block_invoke
+ ___53-[SVXHomePodUIBridgeClientDelegate willStartPlayback]_block_invoke
+ ___54-[SVXHomePodUIBridgeClientDelegate _unduckTTSIfNeeded]_block_invoke
+ ___57-[SVXHomePodUIBridgeClientDelegate _tearDownForDismissal]_block_invoke
+ ___58-[SVXHomePodUIBridgeClientDelegate _handleSpeechMitigated]_block_invoke
+ ___59-[SVXHomePodUIBridgeClientDelegate attendingStatusChanged:]_block_invoke
+ ___60-[SVXSession _handleSpeechRecordingDidBeginOnAVRecordRoute:]_block_invoke
+ ___60-[SVXSession uiBridgeClientShouldActivateForLASWithContext:]_block_invoke
+ ___61-[SVXSession _waitForLedgerDecisionForElection:usingHandler:]_block_invoke
+ ___61-[SVXSession _waitForLedgerDecisionForElection:usingHandler:]_block_invoke_2
+ ___61-[SVXSession uiBridgeClientDidStopAttendingWithoutActivation]_block_invoke
+ ___61-[SVXSessionIdleTimer startSessionIdleTimerWithTimeInterval:]_block_invoke_2
+ ___63-[SVXAceViewHandler speakableStreamer:didProduceSpeakableText:]_block_invoke
+ ___63-[SVXAceViewHandler speakableStreamer:didProduceSpeakableText:]_block_invoke_2
+ ___65-[SVXHomePodUIBridgeClientDelegate _handleDirectedSpeechDetected]_block_invoke
+ ___65-[SVXHomePodUIBridgeClientDelegate _handleDirectedSpeechSelected]_block_invoke
+ ___65-[SVXSession taskTrackingCenter:didBeginTrackingTaskWithContext:]_block_invoke
+ ___66-[SVXMissingAssetActivationGuard decisionForActivationIdentifier:]_block_invoke
+ ___66-[SVXSession speechSynthesizerDidFailStreamWithError:taskTracker:]_block_invoke
+ ___67-[SVXHomePodUIBridgeClientDelegate cancelPendingFollowUpActivation]_block_invoke
+ ___67-[SVXHomePodUIBridgeClientDelegate didPromptListeningAfterSpeaking]_block_invoke
+ ___67-[SVXSessionManager _activateWithContext:activityState:completion:]_block_invoke
+ ___67-[SVXSessionManager _activateWithContext:activityState:completion:]_block_invoke_2
+ ___70-[SVXSessionManager _invalidateStaleSessionForOrchestrationModeChange]_block_invoke
+ ___73-[SVXHomePodUIBridgeClientDelegate beginAttendingForFollowUpWithContext:]_block_invoke
+ ___77-[SVXSession speechSynthesizerDidFinishPlaybackWithTaskTracker:queueIsEmpty:]_block_invoke
+ ___79-[SVXSession _handleStartListenAfterSpeaking:record:taskTracker:atEndOfSpeech:]_block_invoke
+ ___88-[SVXSessionManager _handleSession:didResignActiveWithDeactivationContext:activityUUID:]_block_invoke_2
+ ___93-[SVXAceViewHandler streamingConsumerDidFinishStreamingWithIdentifier:error:attributionData:]_block_invoke
+ ___SVXMillisecondsFromMachDuration_block_invoke
+ ___block_descriptor_32_e13_"NSDate"8?0l
+ ___block_descriptor_32_e16_v16?0"NSDate"8l
+ ___block_descriptor_32_e28_"<SVXSiriAvailability>"8?0l
+ ___block_descriptor_32_e33_v16?0"CDASchemaCDAClientEvent"8l
+ ___block_descriptor_32_e5_d8?0l
+ ___block_descriptor_40_e8_32bs_e73_v32?0"DeviceSelectionDevice"8"DeviceSelectionLocalScore"16"NSError"24ls32l8
+ ___block_descriptor_48_e8_32s40s_e8_v16?0q8ls32l8s40l8
+ ___block_descriptor_48_e8_32s40w_e8_v12?0i8ls32l8w40l8
+ ___block_descriptor_49_e8_32s40bs_e5_v8?0ls32l8s40l8
+ ___block_descriptor_56_e8_32s40r48r_e5_v8?0ls32l8r40l8r48l8
+ ___block_descriptor_56_e8_32s40s48bs_e32_v20?0B8"SCDAElectionOutcome"12ls32l8s40l8s48l8
+ ___block_descriptor_57_e8_32s40s48w_e33_v16?0"SVXServiceCommandResult"8ls32l8w48l8s40l8
+ ___block_descriptor_57_e8_32s40s_e67_v32?0"DeviceSelectionDevice"8"SVXShadowLocalScore"16"NSError"24ls32l8s40l8
+ ___block_descriptor_64_e8_32s40s48bs56r_e5_v8?0ls32l8r56l8s48l8s40l8
+ ___block_descriptor_64_e8_32s40s48w_e5_v8?0ls32l8s40l8w48l8
+ ___block_descriptor_65_e8_32s40s48s_e34_v16?0"<SVXTaskContextMutating>"8ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48bs_e17_v16?0"NSError"8ls32l8s40l8s48l8
+ ___block_descriptor_80_e8_32s40s48s56s64bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_82_e8_32s40s48s56s64s72s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___swift_allocate_value_buffer
+ ___swift_destroy_boxed_opaque_existential_0
+ ___swift_project_value_buffer
+ __siriCapabilitiesDidChange
+ __swiftImmortalRefCount
+ __swift_stdlib_malloc_size
+ __swift_stdlib_reportUnimplementedInitializer
+ _flat unique 7SiriVOX28SVXSpeakableStreamerDelegate_p
+ _malloc_size
+ _memcpy
+ _notify_cancel
+ _notify_register_dispatch
+ _objc_release_x3
+ _objc_setProperty_atomic
+ _os_variant_has_internal_content
+ _swift_bridgeObjectRelease_n
+ _swift_coroFrameAlloc
+ _swift_getObjectType
+ _swift_slowDealloc
+ _swift_unknownObjectRelease
+ _swift_unknownObjectRetain
+ _swift_unknownObjectWeakAssign
+ _swift_unknownObjectWeakDestroy
+ _swift_unknownObjectWeakInit
+ _swift_unknownObjectWeakLoadStrong
+ _symbolic $s7SiriVOX28SVXSpeakableStreamerDelegateP
+ _symbolic _____ 7SiriVOX20SVXSpeakableStreamerC
+ _symbolic ______pSgXw 7SiriVOX28SVXSpeakableStreamerDelegateP
+ _symbolic _____y_____G s23_ContiguousArrayStorageC s5UInt8V
- -[SVXHomePodUIBridgeClientDelegate currentUserTurnID]
- -[SVXHomePodUIBridgeClientDelegate isAttending]
- -[SVXHomePodUIBridgeClientDelegate setCurrentUserTurnID:]
- -[SVXHomePodUIBridgeClientDelegate setIsAttending:]
- -[SVXHomePodUIBridgeClientDelegate setUiBridgeClient:]
- -[SVXHomePodUIBridgeClientDelegate uiBridgeClient]
- -[SVXHomePodUIBridgeClientDelegate uiBridgeServiceDetectedSpeechStart:]
- -[SVXHomePodUIBridgeClientDelegate uiBridgeServiceDidDetectUserSpeechWithContext:]
- -[SVXHomePodUIBridgeClientDelegate uiBridgeServiceDidFinalizeUserTurnWithContext:]
- -[SVXHomePodUIBridgeClientDelegate uiBridgeServiceDidStartAttending]
- -[SVXHomePodUIBridgeClientDelegate uiBridgeServiceDidStopAttendingUnexpectedlyWithReason:]
- -[SVXHomePodUIBridgeClientDelegate uiBridgeServiceReceivedSpeechMitigationResult:]
- -[SVXHomePodUIBridgeClientDelegate uiBridgeServiceWillStartAttending]
- -[SVXHomePodUIBridgeClientDelegate willPromptListeningAfterSpeaking]
- -[SVXMyriadDeviceManager startAdvertising:withSCDAGoodnessScoreContext:withSCDAAudioContext:completion:]
- -[SVXMyriadHostDevice startAdvertising:withSCDAGoodnessScoreContext:withSCDAAudioContext:completion:]
- -[SVXSiriActivationListenerDelegate _siriAvailabilityChanged]
- -[SVXSiriActivationListenerDelegate initWithSiriActivationListener:mainQueuePerformer:siriActivationSupportPredicate:virtualDeviceManager:instrumentationUtils:activationUtils:siriAvailability:availabilityReporter:]
- GCC_except_table1158
- GCC_except_table1173
- GCC_except_table1229
- GCC_except_table1500
- GCC_except_table1642
- GCC_except_table1643
- GCC_except_table1673
- GCC_except_table1679
- GCC_except_table1680
- GCC_except_table1811
- GCC_except_table1813
- GCC_except_table1814
- GCC_except_table1921
- GCC_except_table2081
- GCC_except_table2214
- GCC_except_table2337
- GCC_except_table2352
- GCC_except_table2353
- GCC_except_table2472
- GCC_except_table2476
- GCC_except_table2478
- GCC_except_table2481
- GCC_except_table2783
- GCC_except_table2938
- GCC_except_table3013
- GCC_except_table524
- GCC_except_table536
- GCC_except_table546
- GCC_except_table783
- _OBJC_CLASS_$_SUIBUIBridgeClient
- _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._currentUserTurnID
- _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._isAttending
- _OBJC_IVAR_$_SVXHomePodUIBridgeClientDelegate._uiBridgeClient
- _OBJC_IVAR_$_SVXSiriActivationListenerDelegate._availabilityReporter
- _OBJC_IVAR_$_SVXSiriActivationListenerDelegate._siriAvailability
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_SUIBUIBridgeServiceDelegate
- __OBJC_$_PROTOCOL_METHOD_TYPES_SUIBUIBridgeServiceDelegate
- __OBJC_$_PROTOCOL_REFS_SUIBUIBridgeServiceDelegate
- __OBJC_LABEL_PROTOCOL_$_SUIBUIBridgeServiceDelegate
- __OBJC_PROTOCOL_$_SUIBUIBridgeServiceDelegate
- ___101-[SVXMyriadHostDevice startAdvertising:withSCDAGoodnessScoreContext:withSCDAAudioContext:completion:]_block_invoke
- ___38-[SVXAceViewHandler invalidateStreams]_block_invoke
- ___65-[SVXSession _handleStartListenAfterSpeaking:record:taskTracker:]_block_invoke
- ___71-[SVXAceViewHandler handleAceView:isExpository:taskTracker:completion:]_block_invoke
- ___block_descriptor_40_e8_32s_e43_v24?0"DeviceSelectionDevice"8"NSError"16ls32l8
- ___block_descriptor_40_e8_32s_e47_v32?0?<v?"SVXServiceCommandResult">8Q16^B24ls32l8
- ___block_descriptor_64_e8_32s40s48s_e34_v16?0"<SVXTaskContextMutating>"8ls32l8s40l8s48l8
- _swift_retain_x21
CStrings:
+ "#Choreography Attending stopped, discarding pending LAS activation"
+ "#Choreography Created SRUIFUIBridgeClient"
+ "#Choreography Directed speech detected during LAS attending, activating follow-up"
+ "#Choreography Ignoring follow-up barrier after dismissal"
+ "#Choreography More audio starting — pausing follow-up window"
+ "#Choreography New activation — cancelling stale LAS timer"
+ "#Choreography Playback already finished — starting follow-up window"
+ "#Choreography Sending SiriPrompted: rootRequestId=%{public}@"
+ "#Choreography Speech mitigated, restoring follow-up window"
+ "#Choreography attendingStatusChanged: %d"
+ "#Choreography didDetectUserSpeech (not the invoking user), ignoring for LAS"
+ "#Choreography didFinishPlayback — starting follow-up window"
+ "#Choreography didPromptListeningAfterSpeaking: rootRequestId=%{public}@"
+ "#Choreography duckTTSToVolume: %f"
+ "#Choreography failed to unduck TTS: %{public}@"
+ "#Choreography orchestrationDidPresentResponseFullyInApp: no HomePod UI, ignoring"
+ "#Choreography showAssetsDownloadNotificationPrompt: no HomePod UI, ignoring"
+ "#Choreography siriDismissed: rootRequestId=%{public}@"
+ "#Choreography unducking TTS"
+ "#Choreography verdict: directed speech selected"
+ "#Choreography verdict: speech mitigated"
+ "#SpeakableStreamer created for stream %{public}s"
+ "%@ (reasons: %@)"
+ "%s #SVXInstrumentation - Emit UUFR ready event (aceCommandClass: %@)"
+ "%s #activation Anchoring recording to speech synthesis end %lf s ago"
+ "%s #activation No usable speech synthesis end time (begin %llu, end %llu, now %llu)"
+ "%s #activation Speech synthesis ended %lf s ago, too old to anchor recording"
+ "%s #deviceSelection #shadow Logged %{public}@ under cdaId %@."
+ "%s #deviceSelection #shadow Myriad won; donating recency."
+ "%s #deviceSelection #shadow No cdaId for this election; not logging the comparison."
+ "%s #deviceSelection #shadow No column for boost %{public}@; omitted."
+ "%s #deviceSelection #shadow Recency donation failed: %{public}@"
+ "%s #deviceSelection #shadow recorded %{public}s; Myriad decides."
+ "%s #missingAssets - Declined activation timeout elapsed"
+ "%s #missingAssets - Declining activation for source %@ (promptKey = %@, error = %{public}@)"
+ "%s #missingAssets - Finishing declined activation"
+ "%s #missingAssets - Re-read Siri Availability before declining: %@"
+ "%s #myriad queueAdvertisementType:%lu, context=%@, goodnessScoreContext=%@, electionIdentity=%@"
+ "%s #tts Empty first piece for streamId %@; starting the stream without text."
+ "%s #tts Speakable streamer produced text with no fragment to speak it for stream %@"
+ "%s %@ preferred voice %@ (%@) for %@, isLinwoodEnabled = %d"
+ "%s A question that nothing listens after was queued; the mic opens when the speech ends."
+ "%s Blocking listeningAfterSpeaking activation because the last Siri request resulted in an error dialog (isErrorDialogPhase = %d)"
+ "%s Election ledger answered identity %@ with didWin=%d."
+ "%s Ending continuous conversation after the current request"
+ "%s Ending continuous conversation — deactivating session"
+ "%s Hold-to-talk stop: set blockAttending=YES."
+ "%s Ignored %@ because it has no refId and the current request's answer is still being presented."
+ "%s Ignored because the stream does not belong to the current request. (_currentRequestUUID = %@, streamRequestUUID = %@)"
+ "%s Ignored failure of an unregistered stream. (streamId = %@, error = %@)"
+ "%s Ignoring playback end from an earlier request. (_currentRequestUUID = %@, playbackRequestUUID = %@)"
+ "%s LAS attending stopped without activation while request %@ is active — waiting for it to end"
+ "%s LAS follow-up window open and request ended, showing listening"
+ "%s LAS follow-up window open, waiting for the request to end before releasing the audio session"
+ "%s LAS follow-up window open, waiting for the request to end before showing listening"
+ "%s LAS follow-up window restored after mitigation"
+ "%s No connection; cannot release audio session. (reason = %@)"
+ "%s Not acquiring audio ducking coordination assertion: another device ducks this speaker."
+ "%s Not arming listen-after-speaking for a device setup scene"
+ "%s Not arming listen-after-speaking for the two-shot phatic prompt"
+ "%s Orchestration mode changed %@ -> %@ (rebuild = %d), invalidating session"
+ "%s Orchestration mode changed %@ -> %@ since the last context clear, clearing context"
+ "%s Orchestration mode changed mid-request, deferring session invalidation"
+ "%s Playback ended but more synthesis is queued; the response is not over."
+ "%s Rejecting %@ continuous-conversation activation — session originated from hold-to-talk."
+ "%s Relaunch deactivation: not telling UIBridge the session ended"
+ "%s Released audio session if idle. (reason = %@)"
+ "%s Releasing audio session if idle (reason = %@, activityState = %lu)"
+ "%s Releasing the audio session held for a stream. (streamId = %@, assertion = %@)"
+ "%s Request election identity %@."
+ "%s Response stream failed; ending the abandoned request. (_currentRequestUUID = %@, error = %@)"
+ "%s Skipping Myriad for a server command re-arm."
+ "%s Speaking context finished without audio; reporting the audio end. (context = %@)"
+ "%s Stopping TTS for the active request with no current speaking context... (ttsSession = %@, activeTTSRequest = %@)"
+ "%s Stream errored after its audio finished; reporting success. (streamId = %@, error = %@)"
+ "%s Stream never started; reporting its end here. (streamId = %@, error = %@)"
+ "%s Test hook: firing the session idle timer now"
+ "%s Test hook: ignored, no current session"
+ "%s Test hook: no session idle timer is pending."
+ "%s Waiting on the election ledger for identity %@."
+ "%s _electionIdentity (%@ -> %@)"
+ "%s error = %@, taskTracker = %@"
+ "%s taskTracker = %@, queueIsEmpty = %d"
+ "-[SVXAceViewHandler _speakAceView:speakableText:speakableStreamId:isFollowUpQuestion:isExpository:taskTracker:completion:]"
+ "-[SVXAceViewHandler _speakAceView:speakableText:speakableStreamId:isFollowUpQuestion:isExpository:taskTracker:completion:]_block_invoke"
+ "-[SVXAceViewHandler speakableStreamer:didProduceSpeakableText:]"
+ "-[SVXMissingAssetActivationGuard _siriAvailabilityChanged]"
+ "-[SVXMissingAssetActivationGuard decisionForActivationIdentifier:]"
+ "-[SVXMyriadDeviceManager startAdvertising:withSCDAGoodnessScoreContext:withSCDAAudioContext:electionIdentity:completion:]"
+ "-[SVXMyriadHostDevice startAdvertising:withSCDAGoodnessScoreContext:withSCDAAudioContext:electionIdentity:completion:]_block_invoke"
+ "-[SVXSession _handleStartListenAfterSpeaking:record:taskTracker:atEndOfSpeech:]"
+ "-[SVXSession _releaseAudioSessionForFollowUpWindowIfRequestEnded]"
+ "-[SVXSession _showListeningIfFollowUpWindowOpen]"
+ "-[SVXSession _waitForLedgerDecisionForElection:usingHandler:]"
+ "-[SVXSession _waitForLedgerDecisionForElection:usingHandler:]_block_invoke_2"
+ "-[SVXSession allTimersIdle]_block_invoke_2"
+ "-[SVXSession beginElectionWithIdentity:]"
+ "-[SVXSession endContinuousConversation]_block_invoke"
+ "-[SVXSession fireIdleTimerForTesting]_block_invoke"
+ "-[SVXSession releaseAudioSessionIfIdleForReason:]_block_invoke"
+ "-[SVXSession speechSynthesizerDidFailStreamWithError:taskTracker:]"
+ "-[SVXSession speechSynthesizerDidFailStreamWithError:taskTracker:]_block_invoke"
+ "-[SVXSession speechSynthesizerDidFinishPlaybackWithTaskTracker:queueIsEmpty:]"
+ "-[SVXSession speechSynthesizerDidFinishPlaybackWithTaskTracker:queueIsEmpty:]_block_invoke"
+ "-[SVXSession taskTrackingCenter:didBeginTrackingTaskWithContext:]_block_invoke"
+ "-[SVXSession uiBridgeClientDidRestoreFollowUpWindow]_block_invoke"
+ "-[SVXSession uiBridgeClientDidStopAttendingWithoutActivation]_block_invoke"
+ "-[SVXSession uiBridgeClientShouldActivateForLASWithContext:]_block_invoke"
+ "-[SVXSessionIdleTimer fireSessionIdleTimersNow]_block_invoke"
+ "-[SVXSessionManager _activateWithContext:activityState:completion:]_block_invoke_2"
+ "-[SVXSessionManager _handleEndSessionTestHook]"
+ "-[SVXSessionManager _invalidateStaleSessionForOrchestrationModeChange]_block_invoke"
+ "-[SVXSessionManager _performedDeviceSelectionWithRequestInfo:isVoiceTrigger:]_block_invoke_2"
+ "-[SVXShadowComparisonLogger _scoreBoostsFrom:]"
+ "-[SVXShadowComparisonLogger myriadReported]"
+ "-[SVXShadowRecencyDonor init]_block_invoke_4"
+ "-[SVXShadowRecencyDonor myriadWon]"
+ "-[SVXSpeechSynthesizer _handleContextFailedBeforeStreamStart:error:]"
+ "-[SVXSpeechSynthesizer _handleSpeakingContextFinishedWithoutAudio:]"
+ "-[SVXSpeechSynthesizer _releaseAudioSessionAssertionForStreamId:]"
+ "2"
+ "@\"<SVXSiriAvailability>\"8@?0"
+ "@\"NSDate\"8@?0"
+ "CDADEVICESELECTIONOUTCOME_CANCELED"
+ "CDADEVICESELECTIONOUTCOME_DECIDED"
+ "CDADEVICESELECTIONOUTCOME_ERRORED"
+ "CDADEVICESELECTIONOUTCOME_NOT_RUN"
+ "CDADEVICESELECTIONOUTCOME_TIMED_OUT"
+ "CDADEVICESELECTIONOUTCOME_UNKNOWN"
+ "Follow-up Window Opened"
+ "Ignoring"
+ "Missing Assets Prompt Finished"
+ "SVXInstrumentationEmitUUFRReady"
+ "Siri is on but unavailable"
+ "Siri is restricted by a policy"
+ "Siri is turned off in Settings"
+ "SiriVOX.SVXSpeakableStreamer"
+ "Using"
+ "_SVXSessionGetRecentSpeechSynthesisEndTimestamp"
+ "activity %@"
+ "alarmOrTimerFiring"
+ "assistantDisabled"
+ "attention"
+ "audioOrderPosition"
+ "buttonLaunch"
+ "com.apple.siri.SVXHomePodUIBridgeClientDelegate.attending"
+ "com.apple.siri.SVXHomePodUIBridgeClientDelegate.sruif"
+ "com.apple.siri.vox.session.electionledger"
+ "com.apple.siridebug.endsession"
+ "d8@?0"
+ "deviceAdjustment"
+ "errored"
+ "inEar"
+ "init()"
+ "liftTimeBoost"
+ "lost"
+ "mediaPlaybackActive"
+ "mediaPlaybackRecentPlayback"
+ "perception"
+ "platformBoost"
+ "raiseToWake"
+ "recencyBoost"
+ "relaunch"
+ "unlockTimeBoost"
+ "v12@?0i8"
+ "v16@?0@\"CDASchemaCDAClientEvent\"8"
+ "v16@?0@\"NSDate\"8"
+ "v20@?0B8@\"SCDAElectionOutcome\"12"
+ "v32@?0@\"DeviceSelectionDevice\"8@\"DeviceSelectionLocalScore\"16@\"NSError\"24"
+ "v32@?0@\"DeviceSelectionDevice\"8@\"SVXShadowLocalScore\"16@\"NSError\"24"
+ "watchGesture"
+ "watchLoudnessThreshold"
+ "won"
+ "\xf0\xf1\xf0\xf01"
- "#Choreography - UUID mismatch, skipping resume"
- "#Choreography Attending stopped unexpectedly — discarding pending LAS activation and deactivating session"
- "#Choreography Created SUIBUIBridgeClient"
- "#Choreography Directed speech detected during LAS attending — activating follow-up"
- "#Choreography SUIBUIBridgeServiceDelegate: uiBridgeServiceDidStartAttending"
- "#Choreography SUIBUIBridgeServiceDelegate: uiBridgeServiceDidStopAttendingUnexpectedly reason=%ld, hasPendingLAS=%d"
- "#Choreography SUIBUIBridgeServiceDelegate: uiBridgeServiceWillStartAttending"
- "#Choreography uiBridgeServiceDetectedSpeechStart: shouldDuckTTS=%d"
- "#Choreography uiBridgeServiceDidDetectUserSpeechWithContext: isInvocationUser=%d, hasPendingLAS=%d"
- "#Choreography uiBridgeServiceDidFinalizeUserTurnWithContext: decision=%ld"
- "#Choreography uiBridgeServiceReceivedSpeechMitigationResult: mitigationResult=%ld"
- "#Choreography willPromptListeningAfterSpeaking: rootRequestId=%{public}@"
- "%s #Availability - Queued unavailability prompt"
- "%s #Availability - Received Virtual Device for unavailability prompt"
- "%s #missingAssets - Queued Speech Request"
- "%s #missingAssets - Received Virtual Device"
- "%s #myriad queueAdvertisementType:%lu, context=%@, goodnessScoreContext=%@"
- "%s Blocking listeningAfterSpeaking activation because the last Siri request resulted in an error dialog"
- "%s Stopping stream because final chunk has been appended to stream."
- "-[SVXAceViewHandler handleAceView:isExpository:taskTracker:completion:]"
- "-[SVXAceViewHandler handleAceView:isExpository:taskTracker:completion:]_block_invoke"
- "-[SVXAceViewHandler streamingConsumerRequestsExecution:command:shouldWaitForAnimationCompletion:completion:]_block_invoke_3"
- "-[SVXMyriadDeviceManager startAdvertising:withSCDAGoodnessScoreContext:withSCDAAudioContext:completion:]"
- "-[SVXMyriadHostDevice startAdvertising:withSCDAGoodnessScoreContext:withSCDAAudioContext:completion:]_block_invoke"
- "-[SVXSession _handleStartListenAfterSpeaking:record:taskTracker:]"
- "-[SVXSession uiBridgeClientDidStopAttendingWithoutActivation]"
- "-[SVXSession uiBridgeClientShouldActivateForLASWithContext:]"
- "-[SVXSiriActivationListenerDelegate _siriAvailabilityChanged]"
- "5"
- "continuous_conversation"
- "v24@?0@\"DeviceSelectionDevice\"8@\"NSError\"16"
- "v32@?0@?<v@?@\"SVXServiceCommandResult\">8Q16^B24"
- "\xf0\xe1\xf0\xf1"
```
