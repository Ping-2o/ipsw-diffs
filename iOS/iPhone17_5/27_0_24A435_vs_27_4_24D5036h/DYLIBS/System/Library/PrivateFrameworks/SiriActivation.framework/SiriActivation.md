## SiriActivation

> `/System/Library/PrivateFrameworks/SiriActivation.framework/SiriActivation`

```diff

-3600.55.37.11.4
-  __TEXT.__text: 0x74408
-  __TEXT.__objc_methlist: 0x6fa4
-  __TEXT.__const: 0x11dc
-  __TEXT.__cstring: 0xcc42
-  __TEXT.__oslogstring: 0x934c
-  __TEXT.__gcc_except_tab: 0xc8c
+3615.1.2.0.0
+  __TEXT.__text: 0x7c008
+  __TEXT.__objc_methlist: 0x777c
+  __TEXT.__const: 0x1328
+  __TEXT.__cstring: 0xdaa6
+  __TEXT.__oslogstring: 0x9f95
+  __TEXT.__gcc_except_tab: 0xdf0
   __TEXT.__dlopen_cstrs: 0x1bc
-  __TEXT.__swift5_typeref: 0x77a
-  __TEXT.__constg_swiftt: 0x42c
-  __TEXT.__swift5_reflstr: 0x241
-  __TEXT.__swift5_fieldmd: 0x1b0
-  __TEXT.__swift5_builtin: 0x50
-  __TEXT.__swift5_types: 0x28
+  __TEXT.__swift5_typeref: 0x822
+  __TEXT.__constg_swiftt: 0x49c
+  __TEXT.__swift5_reflstr: 0x290
+  __TEXT.__swift5_fieldmd: 0x21c
+  __TEXT.__swift5_builtin: 0x64
+  __TEXT.__swift5_types: 0x34
   __TEXT.__swift5_assocty: 0x30
-  __TEXT.__swift5_capture: 0x508
+  __TEXT.__swift5_capture: 0x534
   __TEXT.__swift5_proto: 0x2c
   __TEXT.__swift_as_entry: 0x78
   __TEXT.__swift_as_ret: 0x6c
   __TEXT.__swift5_protos: 0xc
   __TEXT.__swift5_mpenum: 0x14
   __TEXT.__swift_as_cont: 0x8c
-  __TEXT.__unwind_info: 0x1ea8
+  __TEXT.__unwind_info: 0x20e8
   __TEXT.__eh_frame: 0xf58
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1808
-  __DATA_CONST.__objc_classlist: 0x390
+  __DATA_CONST.__const: 0x19f0
+  __DATA_CONST.__objc_classlist: 0x3c0
   __DATA_CONST.__objc_catlist: 0x18
-  __DATA_CONST.__objc_protolist: 0x1d8
+  __DATA_CONST.__objc_protolist: 0x1f0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3528
-  __DATA_CONST.__objc_protorefs: 0x68
-  __DATA_CONST.__objc_superrefs: 0x2c8
+  __DATA_CONST.__objc_selrefs: 0x3988
+  __DATA_CONST.__objc_protorefs: 0x70
+  __DATA_CONST.__objc_superrefs: 0x2f8
   __DATA_CONST.__objc_arraydata: 0x510
-  __DATA_CONST.__got: 0xa80
-  __AUTH_CONST.__const: 0x14b0
-  __AUTH_CONST.__cfstring: 0x5000
-  __AUTH_CONST.__objc_const: 0xb188
+  __DATA_CONST.__got: 0xb00
+  __AUTH_CONST.__const: 0x16b0
+  __AUTH_CONST.__cfstring: 0x5560
+  __AUTH_CONST.__objc_const: 0xbef8
   __AUTH_CONST.__objc_intobj: 0x978
   __AUTH_CONST.__objc_dictobj: 0x118
-  __AUTH_CONST.__objc_doubleobj: 0x10
-  __AUTH_CONST.__auth_got: 0xbd8
-  __AUTH.__objc_data: 0x20a0
-  __AUTH.__data: 0x118
-  __DATA.__objc_ivar: 0x720
-  __DATA.__data: 0x16a0
-  __DATA.__bss: 0x648
+  __AUTH_CONST.__auth_got: 0xc60
+  __AUTH.__objc_data: 0x22e8
+  __AUTH.__data: 0x148
+  __DATA.__objc_ivar: 0x7c4
+  __DATA.__data: 0x17e0
+  __DATA.__bss: 0x668
   __DATA.__common: 0x270
   __DATA_DIRTY.__objc_data: 0x5f0
   __DATA_DIRTY.__bss: 0x10

   - /System/Library/PrivateFrameworks/IAP.framework/IAP
   - /System/Library/PrivateFrameworks/MediaExperience.framework/MediaExperience
   - /System/Library/PrivateFrameworks/MobileBluetooth.framework/MobileBluetooth
+  - /System/Library/PrivateFrameworks/MobileStoreDemoKit.framework/MobileStoreDemoKit
   - /System/Library/PrivateFrameworks/PowerLog.framework/PowerLog
   - /System/Library/PrivateFrameworks/ProtocolBuffer.framework/ProtocolBuffer
   - /System/Library/PrivateFrameworks/SAObjects.framework/SAObjects

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: A7CE6BE7-6141-3D3F-8F90-5916FC0AC443
-  Functions: 2906
-  Symbols:   4644
-  CStrings:  1806
+  UUID: B72E1CD6-5C78-37DE-857C-D6328DE8F278
+  Functions: 3129
+  Symbols:   4972
+  CStrings:  1949
 
Symbols:
+ +[SASActivationDecision missingAssetsNotificationForCondition:handler:]
+ +[SASActivationDecision shouldContinueActivationForCondition:errorNotification:activationDeclinedHandler:]
+ +[SASDeviceSelectionController _resetSignalObserverSetupForTesting]
+ +[SASDeviceSelectionController setupSignalObservers]
+ +[SASDeviceSelectionShadowController comparisonOutcomeWhenAsked:hasAnswered:hasError:isWin:]
+ +[SRUIFIntelligenceFlowFeatureFlag(SWEFeatureFlags) isAnnounceCampoEnabled]
+ +[SRUIFIntelligenceFlowFeatureFlag(SWEFeatureFlags) isCampoEnabled]
+ +[SRUIFIntelligenceFlowFeatureFlag(SWEFeatureFlags) isCrossSessionContinuityEnabled]
+ +[SRUIFIntelligenceFlowFeatureFlag(SWEFeatureFlags) isDashboardCampoEnabled]
+ +[SRUIFIntelligenceFlowFeatureFlag(SWEFeatureFlags) isIntercomPlannerToolsEnabled]
+ +[SRUIFIntelligenceFlowFeatureFlag(SWEFeatureFlags) isLinwoodEnabled]
+ +[SRUIFIntelligenceFlowFeatureFlag(SWEFeatureFlags) isThirdPartyAppModelsEnabled]
+ +[SRUIFSiriFeatureFlag(SWEFeatureFlags) isContinuousConversationHomepodEnabled]
+ +[SRUIFSiriUIFeatureFlag(SWEFeatureFlags) isDisplayTransitionCallEnabled]
+ +[SiriActivationService _shouldReportAvailability]
+ +[SiriDirectActionContext isIntercomPlannerToolsEnabled]
+ -[SASActivationCondition setUserNotificationPresenter:]
+ -[SASActivationCondition userNotificationPresenter]
+ -[SASActivationRequest isAutoPromptRequest]
+ -[SASDeviceSelectionController .cxx_destruct]
+ -[SASDeviceSelectionController _isDeviceSelectionParticipating]
+ -[SASDeviceSelectionController _selectDeviceWithSignals:completion:]
+ -[SASDeviceSelectionController _triggerSignalForActivationRequest:isSiriDisplayed:isSiriSpeaking:]
+ -[SASDeviceSelectionController _triggerTypeForActivationRequest:]
+ -[SASDeviceSelectionController activateForInTaskRequest:isVisible:]
+ -[SASDeviceSelectionController activateForRequest:visible:]
+ -[SASDeviceSelectionController activateForRequest:withTimeout:visible:]
+ -[SASDeviceSelectionController activateForRequest:withTimeout:visible:idleAndQuiet:]
+ -[SASDeviceSelectionController activateForRequest:withTimeout:visible:idleAndQuiet:electionGeneration:]
+ -[SASDeviceSelectionController canceledByMyriad]
+ -[SASDeviceSelectionController initWithDelegate:]
+ -[SASDeviceSelectionController lastAnsweredElectionGeneration]
+ -[SASDeviceSelectionController lastAnsweredElectionIsWin]
+ -[SASDeviceSelectionController lastLocalScore]
+ -[SASDeviceSelectionController lastSelectionError]
+ -[SASDeviceSelectionShadowController .cxx_destruct]
+ -[SASDeviceSelectionShadowController _askDeviceSelection:withTimeout:visible:idleAndQuiet:generation:]
+ -[SASDeviceSelectionShadowController _beginActivation]
+ -[SASDeviceSelectionShadowController _deviceSelectionObserverForTesting]
+ -[SASDeviceSelectionShadowController _donateRecencyForActivationDate:]
+ -[SASDeviceSelectionShadowController _logShadowComparison]
+ -[SASDeviceSelectionShadowController _myriadObserverForTesting]
+ -[SASDeviceSelectionShadowController _recordDeviceSelectionOutcome:]
+ -[SASDeviceSelectionShadowController _recordMyriadOutcome:]
+ -[SASDeviceSelectionShadowController _relayMyriadOutcome:]
+ -[SASDeviceSelectionShadowController _setNowForTesting:]
+ -[SASDeviceSelectionShadowController _shadowScoreBoostsFrom:]
+ -[SASDeviceSelectionShadowController activateForInTaskRequest:isVisible:]
+ -[SASDeviceSelectionShadowController activateForRequest:visible:]
+ -[SASDeviceSelectionShadowController activateForRequest:withTimeout:visible:]
+ -[SASDeviceSelectionShadowController activateForRequest:withTimeout:visible:idleAndQuiet:]
+ -[SASDeviceSelectionShadowController canceledByMyriad]
+ -[SASDeviceSelectionShadowController initWithDelegate:]
+ -[SASDeviceSelectionShadowController initWithDelegate:myriadChild:deviceSelectionChild:]
+ -[SASHeater _replacePreheatBlock:]
+ -[SASHeater _scheduleBlockAfterTimeInterval:]
+ -[SASHeater init]
+ -[SASHeater preheatQueue]
+ -[SASHeater prepareForUseAfterTimeInterval:buttonDownTimestamp:]
+ -[SASHeater setPreheatQueue:]
+ -[SASMyriadController _applyFetchedAlarms:]
+ -[SASMyriadController _applyFetchedTimers:]
+ -[SASMyriadController _fetchAlarms]
+ -[SASMyriadController _fetchTimers]
+ -[SASMyriadController _forgetRemovedAlarms:]
+ -[SASMyriadController _forgetRemovedTimers:]
+ -[SASMyriadController _goodnessScoreContextWithTimerFiring:alarmFiring:]
+ -[SASMyriadController _primeMTAlarmManagerState]
+ -[SASMyriadController _primeMTTimerManagerState]
+ -[SASMyriadController _refetchFiringAlarms]
+ -[SASMyriadController _refetchFiringTimers]
+ -[SASMyriadController _runOnMyriadWorkQueueWithSelf:]
+ -[SASMyriadController activateForRequest:withTimeout:visible:idleAndQuiet:]
+ -[SASMyriadController alarmsRemoved:]
+ -[SASMyriadController myriadCdaId]
+ -[SASMyriadController scdaWillStartWithSession:]
+ -[SASMyriadController timersRemoved:]
+ -[SASMyriadWatchController activateForRequest:withTimeout:visible:idleAndQuiet:]
+ -[SASPresentationManager _presentationsLock_cancelPrewarmCancellationTimer]
+ -[SASPresentationManager _presentationsLock_startPrewarmCancellationTimer]
+ -[SASPresentationManager prewarmCancellationBlock]
+ -[SASPresentationManager setPrewarmCancellationBlock:]
+ -[SASPresentationManager unregisterSiriPresentation:withIdentifier:]
+ -[SASRequestOptions carOwnsCommunication]
+ -[SASRequestOptions isOdeonProxyVoiceTrigger]
+ -[SASRequestOptions setCarOwnsCommunication:]
+ -[SASRequestOptions setIsOdeonProxyVoiceTrigger:]
+ -[SASRequestOptions setTriggerDuration:]
+ -[SASRequestOptions setTriggeredPhrase:]
+ -[SASRequestOptions setTwoShotFeedbackDelay:]
+ -[SASRequestOptions triggerDuration]
+ -[SASRequestOptions triggeredPhrase]
+ -[SASRequestOptions twoShotFeedbackDelay]
+ -[SASShadowChildObserver .cxx_destruct]
+ -[SASShadowChildObserver handler]
+ -[SASShadowChildObserver initWithHandler:]
+ -[SASShadowChildObserver scdaShouldAbort:]
+ -[SASShadowChildObserver scdaShouldContinue:]
+ -[SASSignalServer prewarmFromButtonIdentifier:longPressInterval:buttonDownTimestamp:]
+ -[SASSignalServer registerActivationOutcomeListenerWithIdentifier:]
+ -[SASSignalServer unregisterActivationOutcomeListenerWithIdentifier:]
+ -[SASSystemState _demoModeIsSupported]
+ -[SASSystemState _inNanoPressDemoMode]
+ -[SASSystemState _inSecureDemoModeWithError:]
+ -[SASSystemState _inStoreDemoMode]
+ -[SASSystemState _shouldShowDemoSiriAI]
+ -[SASSystemState _updateCarOwnsCommunication]
+ -[SASSystemState _vehicleHandlesMessagesChanged:]
+ -[SASSystemState carOwnsCommunicationOverrideDefaults]
+ -[SASSystemState carOwnsCommunication]
+ -[SASSystemState hasMultipleLogicalDisplays]
+ -[SASSystemState isInDemoMode]
+ -[SASSystemState isOnMainDisplay]
+ -[SASSystemState onMainDisplay]
+ -[SASSystemState setCarOwnsCommunication:]
+ -[SASSystemState setCarOwnsCommunicationOverrideDefaults:]
+ -[SASSystemState setOnMainDisplay:]
+ -[SiriActivationOutcomeListener .cxx_destruct]
+ -[SiriActivationOutcomeListener activationSourceDidReceiveDeclinedActivation]
+ -[SiriActivationOutcomeListener dealloc]
+ -[SiriActivationOutcomeListener delegate]
+ -[SiriActivationOutcomeListener dispatchDelegateCallbacksOnMainQueue]
+ -[SiriActivationOutcomeListener initWithDelegate:dispatchCallbacksOnMainQueue:]
+ -[SiriActivationOutcomeListener invalidate]
+ -[SiriActivationOutcomeListener setDelegate:]
+ -[SiriActivationOutcomeListener setDispatchDelegateCallbacksOnMainQueue:]
+ -[SiriActivationOutcomeListener setSource:]
+ -[SiriActivationOutcomeListener source]
+ -[SiriActivationService _notifyListenersOfDeclinedActivation]
+ -[SiriActivationService activationOutcomeListeners]
+ -[SiriActivationService prewarmFromButtonIdentifier:longPressInterval:buttonDownTimestamp:]
+ -[SiriActivationService registerActivationOutcomeListenerServer:identifier:]
+ -[SiriActivationService setActivationOutcomeListeners:]
+ -[SiriActivationService unregisterActivationOutcomeListenerWithIdentifier:]
+ -[SiriActivationService unregisterSiriPresentation:withIdentifier:]
+ -[SiriActivationSource siriActivationDeclined]
+ -[SiriSimpleActivationSource .cxx_destruct]
+ -[SiriSimpleActivationSource initAsOutcomeReceiverWithDelegate:]
+ -[SiriSimpleActivationSource siriActivationDeclined]
+ -[SiriTVActivationSource _clearOdeonProxyVoiceTriggerState]
+ -[SiriTVActivationSource didRecognizeButtonSinglePressUp]
+ -[SiriTVActivationSource didRecognizeLongPressInteraction:]
+ -[SiriTVActivationSource setIsOdeonProxyVoiceTrigger:]
+ -[SiriTVActivationSource setTriggerDuration:]
+ -[SiriTVActivationSource setTriggeredPhrase:]
+ -[SiriTVActivationSource setTwoShotFeedbackDelay:]
+ -[SiriTVActivationSource speechInteractionActivityWithTimestamp:]
+ -[SiriTVLongPressButtonContext SAFLongPressButtonContext]
+ -[SiriTVLongPressButtonContext isOdeonProxyVoiceTrigger]
+ -[SiriTVLongPressButtonContext setIsOdeonProxyVoiceTrigger:]
+ -[SiriTVLongPressButtonContext setTriggerDuration:]
+ -[SiriTVLongPressButtonContext setTriggeredPhrase:]
+ -[SiriTVLongPressButtonContext setTwoShotFeedbackDelay:]
+ -[SiriTVLongPressButtonContext triggerDuration]
+ -[SiriTVLongPressButtonContext triggeredPhrase]
+ -[SiriTVLongPressButtonContext twoShotFeedbackDelay]
+ GCC_except_table10
+ GCC_except_table107
+ GCC_except_table112
+ GCC_except_table113
+ GCC_except_table16
+ GCC_except_table23
+ GCC_except_table29
+ GCC_except_table30
+ GCC_except_table36
+ GCC_except_table38
+ GCC_except_table41
+ GCC_except_table43
+ GCC_except_table46
+ GCC_except_table48
+ GCC_except_table49
+ GCC_except_table52
+ GCC_except_table56
+ GCC_except_table60
+ GCC_except_table61
+ GCC_except_table62
+ GCC_except_table66
+ GCC_except_table70
+ GCC_except_table71
+ GCC_except_table77
+ GCC_except_table85
+ GCC_except_table87
+ _AFDeviceSelectionParticipating
+ _AFIsATVOnly
+ _CARSessionVehicleHandlesMessagesChangedNotification
+ _CFPreferencesGetAppBooleanValue
+ _MGGetLogicalDeviceDisplayCount
+ _NSStringFromAFSiriUnavailabilityReasons
+ _OBJC_CLASS_$_CDASchemaCDAClientEvent
+ _OBJC_CLASS_$_CDASchemaCDAClientEventMetadata
+ _OBJC_CLASS_$_CDASchemaCDADeviceSelectionDecisionMade
+ _OBJC_CLASS_$_CDASchemaCDADeviceSelectionScoreBoosts
+ _OBJC_CLASS_$_DeviceSelectionSiriSessionSignal
+ _OBJC_CLASS_$_DeviceSelectionTriggerSignal
+ _OBJC_CLASS_$_MSDKDemoState
+ _OBJC_CLASS_$_SAFTVLongPressButtonContext
+ _OBJC_CLASS_$_SASDeviceSelectionController
+ _OBJC_CLASS_$_SASDeviceSelectionShadowController
+ _OBJC_CLASS_$_SASRequestTransactionController
+ _OBJC_CLASS_$_SASShadowChildObserver
+ _OBJC_CLASS_$_SCDADevice
+ _OBJC_CLASS_$_SISchemaErrorInfo
+ _OBJC_CLASS_$_SRUIFIntelligenceFlowFeatureFlag
+ _OBJC_CLASS_$_SiriActivationOutcomeListener
+ _OBJC_IVAR_$_SASActivationCondition._userNotificationPresenter
+ _OBJC_IVAR_$_SASDeviceSelectionController._canceledByMyriad
+ _OBJC_IVAR_$_SASDeviceSelectionController._delegate
+ _OBJC_IVAR_$_SASDeviceSelectionController._lastAnsweredElectionGeneration
+ _OBJC_IVAR_$_SASDeviceSelectionController._lastAnsweredElectionIsWin
+ _OBJC_IVAR_$_SASDeviceSelectionController._lastLocalScore
+ _OBJC_IVAR_$_SASDeviceSelectionController._lastSelectionError
+ _OBJC_IVAR_$_SASDeviceSelectionShadowController._activationGeneration
+ _OBJC_IVAR_$_SASDeviceSelectionShadowController._delegate
+ _OBJC_IVAR_$_SASDeviceSelectionShadowController._deviceSelection
+ _OBJC_IVAR_$_SASDeviceSelectionShadowController._deviceSelectionAskedGeneration
+ _OBJC_IVAR_$_SASDeviceSelectionShadowController._deviceSelectionObserver
+ _OBJC_IVAR_$_SASDeviceSelectionShadowController._generationLock
+ _OBJC_IVAR_$_SASDeviceSelectionShadowController._loggedGeneration
+ _OBJC_IVAR_$_SASDeviceSelectionShadowController._myriad
+ _OBJC_IVAR_$_SASDeviceSelectionShadowController._myriadObserver
+ _OBJC_IVAR_$_SASDeviceSelectionShadowController._now
+ _OBJC_IVAR_$_SASDeviceSelectionShadowController._pendingActivationDate
+ _OBJC_IVAR_$_SASHeater._lock
+ _OBJC_IVAR_$_SASHeater._preheatBlock
+ _OBJC_IVAR_$_SASHeater._preheatQueue
+ _OBJC_IVAR_$_SASMyriadController._myriadCdaId
+ _OBJC_IVAR_$_SASPresentationManager._prewarmCancellationBlock
+ _OBJC_IVAR_$_SASRequestOptions._carOwnsCommunication
+ _OBJC_IVAR_$_SASRequestOptions._isOdeonProxyVoiceTrigger
+ _OBJC_IVAR_$_SASRequestOptions._triggerDuration
+ _OBJC_IVAR_$_SASRequestOptions._triggeredPhrase
+ _OBJC_IVAR_$_SASRequestOptions._twoShotFeedbackDelay
+ _OBJC_IVAR_$_SASShadowChildObserver._handler
+ _OBJC_IVAR_$_SASSystemState._carOwnsCommunication
+ _OBJC_IVAR_$_SASSystemState._carOwnsCommunicationOverrideDefaults
+ _OBJC_IVAR_$_SASSystemState._onMainDisplay
+ _OBJC_IVAR_$_SiriActivationOutcomeListener._delegate
+ _OBJC_IVAR_$_SiriActivationOutcomeListener._dispatchDelegateCallbacksOnMainQueue
+ _OBJC_IVAR_$_SiriActivationOutcomeListener._source
+ _OBJC_IVAR_$_SiriActivationService._activationOutcomeListeners
+ _OBJC_IVAR_$_SiriSimpleActivationSource._isOutcomeReceiver
+ _OBJC_IVAR_$_SiriSimpleActivationSource._outcomeDelegate
+ _OBJC_IVAR_$_SiriTVLongPressButtonContext._isOdeonProxyVoiceTrigger
+ _OBJC_IVAR_$_SiriTVLongPressButtonContext._triggerDuration
+ _OBJC_IVAR_$_SiriTVLongPressButtonContext._triggeredPhrase
+ _OBJC_IVAR_$_SiriTVLongPressButtonContext._twoShotFeedbackDelay
+ _OBJC_METACLASS_$_SASDeviceSelectionController
+ _OBJC_METACLASS_$_SASDeviceSelectionShadowController
+ _OBJC_METACLASS_$_SASRequestTransactionController
+ _OBJC_METACLASS_$_SASShadowChildObserver
+ _OBJC_METACLASS_$_SRUIFIntelligenceFlowFeatureFlag
+ _OBJC_METACLASS_$_SiriActivationOutcomeListener
+ _SAFTVRemoteTypeFromSiriTVRemoteType
+ _SASDeviceSelectionSignalObserverLock
+ _SASDeviceSelectionSignalObserversAreSetUp
+ _SCDAToSISchemaUUID
+ __DATA_SASRequestTransactionController
+ __INSTANCE_METHODS_SASRequestTransactionController
+ __IVARS_SASRequestTransactionController
+ __METACLASS_DATA_SASRequestTransactionController
+ __OBJC_$_CLASS_METHODS_SASDeviceSelectionController
+ __OBJC_$_CLASS_METHODS_SASDeviceSelectionShadowController
+ __OBJC_$_CLASS_METHODS_SRUIFIntelligenceFlowFeatureFlag(SWEFeatureFlags)
+ __OBJC_$_INSTANCE_METHODS_SASDeviceSelectionController
+ __OBJC_$_INSTANCE_METHODS_SASDeviceSelectionShadowController
+ __OBJC_$_INSTANCE_METHODS_SASShadowChildObserver
+ __OBJC_$_INSTANCE_METHODS_SiriActivationOutcomeListener
+ __OBJC_$_INSTANCE_VARIABLES_SASDeviceSelectionController
+ __OBJC_$_INSTANCE_VARIABLES_SASDeviceSelectionShadowController
+ __OBJC_$_INSTANCE_VARIABLES_SASShadowChildObserver
+ __OBJC_$_INSTANCE_VARIABLES_SiriActivationOutcomeListener
+ __OBJC_$_INSTANCE_VARIABLES_SiriSimpleActivationSource
+ __OBJC_$_PROP_LIST_SASDeviceSelectionController
+ __OBJC_$_PROP_LIST_SASDeviceSelectionShadowController
+ __OBJC_$_PROP_LIST_SASShadowChildObserver
+ __OBJC_$_PROP_LIST_SiriActivationOutcomeListener
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_SASMyriadControlling
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_SiriSimpleActivationSourceOutcomeDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_SiriSimpleActivationSourceOutcomeDelegate
+ __OBJC_$_PROTOCOL_REFS_OS_os_transaction
+ __OBJC_$_PROTOCOL_REFS_SiriSimpleActivationSourceOutcomeDelegate
+ __OBJC_CLASS_PROTOCOLS_$_SASDeviceSelectionController
+ __OBJC_CLASS_PROTOCOLS_$_SASDeviceSelectionShadowController
+ __OBJC_CLASS_PROTOCOLS_$_SASShadowChildObserver
+ __OBJC_CLASS_PROTOCOLS_$_SiriActivationOutcomeListener
+ __OBJC_CLASS_RO_$_SASDeviceSelectionController
+ __OBJC_CLASS_RO_$_SASDeviceSelectionShadowController
+ __OBJC_CLASS_RO_$_SASShadowChildObserver
+ __OBJC_CLASS_RO_$_SRUIFIntelligenceFlowFeatureFlag
+ __OBJC_CLASS_RO_$_SiriActivationOutcomeListener
+ __OBJC_LABEL_PROTOCOL_$_OS_os_transaction
+ __OBJC_LABEL_PROTOCOL_$_SiriSimpleActivationSourceOutcomeDelegate
+ __OBJC_METACLASS_RO_$_SASDeviceSelectionController
+ __OBJC_METACLASS_RO_$_SASDeviceSelectionShadowController
+ __OBJC_METACLASS_RO_$_SASShadowChildObserver
+ __OBJC_METACLASS_RO_$_SRUIFIntelligenceFlowFeatureFlag
+ __OBJC_METACLASS_RO_$_SiriActivationOutcomeListener
+ __OBJC_PROTOCOL_$_OS_os_transaction
+ __OBJC_PROTOCOL_$_SiriSimpleActivationSourceOutcomeDelegate
+ ___103-[SASDeviceSelectionController activateForRequest:withTimeout:visible:idleAndQuiet:electionGeneration:]_block_invoke
+ ___103-[SASDeviceSelectionController activateForRequest:withTimeout:visible:idleAndQuiet:electionGeneration:]_block_invoke_2
+ ___106+[SASActivationDecision shouldContinueActivationForCondition:errorNotification:activationDeclinedHandler:]_block_invoke
+ ___37-[SASMyriadController alarmsRemoved:]_block_invoke
+ ___37-[SASMyriadController timersRemoved:]_block_invoke
+ ___43-[SASMyriadController _refetchFiringAlarms]_block_invoke
+ ___43-[SASMyriadController _refetchFiringAlarms]_block_invoke_2
+ ___43-[SASMyriadController _refetchFiringTimers]_block_invoke
+ ___43-[SASMyriadController _refetchFiringTimers]_block_invoke_2
+ ___45-[SASHeater _scheduleBlockAfterTimeInterval:]_block_invoke
+ ___45-[SASHeater _scheduleBlockAfterTimeInterval:]_block_invoke_2
+ ___47+[SASPresentationServer _unregisterConnection:]_block_invoke
+ ___48-[SASMyriadController _primeMTAlarmManagerState]_block_invoke
+ ___48-[SASMyriadController _primeMTTimerManagerState]_block_invoke
+ ___48-[SASMyriadController scdaWillStartWithSession:]_block_invoke
+ ___52+[SASDeviceSelectionController setupSignalObservers]_block_invoke
+ ___53-[SASMyriadController _runOnMyriadWorkQueueWithSelf:]_block_invoke
+ ___54-[SASDeviceSelectionShadowController _beginActivation]_block_invoke
+ ___61-[SiriActivationService _notifyListenersOfDeclinedActivation]_block_invoke
+ ___61-[SiriActivationService handleActivationRequest:systemState:]_block_invoke_2
+ ___70-[SASDeviceSelectionShadowController _donateRecencyForActivationDate:]_block_invoke
+ ___75-[SASMyriadController activateForRequest:withTimeout:visible:idleAndQuiet:]_block_invoke
+ ___77-[SiriActivationOutcomeListener activationSourceDidReceiveDeclinedActivation]_block_invoke
+ ___88-[SASDeviceSelectionShadowController initWithDelegate:myriadChild:deviceSelectionChild:]_block_invoke
+ ___88-[SASDeviceSelectionShadowController initWithDelegate:myriadChild:deviceSelectionChild:]_block_invoke_2
+ ___88-[SASDeviceSelectionShadowController initWithDelegate:myriadChild:deviceSelectionChild:]_block_invoke_3
+ ___88-[SASDeviceSelectionShadowController initWithDelegate:myriadChild:deviceSelectionChild:]_block_invoke_4
+ ___88-[SASDeviceSelectionShadowController initWithDelegate:myriadChild:deviceSelectionChild:]_block_invoke_5
+ ___block_descriptor_32_e13_"NSDate"8?0l
+ ___block_descriptor_32_e29_v16?0"SASMyriadController"8l
+ ___block_descriptor_32_e42_v32?0"NSString"8"SASSignalServer"16^B24l
+ ___block_descriptor_40_e8_32w_e8_v16?0Q8lw32l8
+ ___block_descriptor_41_e8_32s_e29_v16?0"BSServiceConnection"8ls32l8
+ ___block_descriptor_41_e8_32w_e42_v16?0"<BSServiceConnectionConfiguring>"8lw32l8
+ ___block_descriptor_48_e8_32w_e29_v24?0"NSArray"8"NSError"16lw32l8
+ ___block_descriptor_48_e8_32w_e73_v32?0"DeviceSelectionDevice"8"DeviceSelectionLocalScore"16"NSError"24lw32l8
+ ___block_descriptor_49_e8_32s40w_e29_v16?0"BSServiceConnection"8lw40l8s32l8
+ ___block_descriptor_56_e8_32s40s_e29_v16?0"SASMyriadController"8ls32l8s40l8
+ ___block_descriptor_72_e8_32s40s48s56w_e5_v8?0lw56l8s32l8s40l8s48l8
+ ___destructor_8_s0_s8_s16_s24_s32_s40_s48_s56
+ ___getMTAlarmManagerAlarmsRemovedSymbolLoc_block_invoke
+ ___getMTTimerManagerTimersRemovedSymbolLoc_block_invoke
+ ___swift_memcpy24_8
+ ___swift_memcpy4_4
+ ___swift_noop_void_return
+ _activationOutcomeListenerLock
+ _dispatch_block_cancel
+ _flat unique So17OS_os_transaction_p
+ _getMTAlarmManagerAlarmsKey
+ _getMTAlarmManagerAlarmsRemoved
+ _getMTAlarmManagerAlarmsRemovedSymbolLoc.ptr
+ _getMTTimerManagerTimersKey
+ _getMTTimerManagerTimersRemoved
+ _getMTTimerManagerTimersRemovedSymbolLoc.ptr
+ _os_transaction_create
+ _shouldContinueActivationForCondition:errorNotification:activationDeclinedHandler:.log
+ _shouldContinueActivationForCondition:errorNotification:activationDeclinedHandler:.once
+ _swift_getObjCClassFromMetadata
+ _symbolic SDySSSuG
+ _symbolic Su
+ _symbolic _____ 14SiriActivation28RequestTransactionControllerC
+ _symbolic _____ 14SiriActivation28RequestTransactionControllerC5State33_D28766290E5C2D6875A33E455727B990LLV
+ _symbolic _____ So16os_unfair_lock_sV
+ _symbolic _____ s6UInt32V
+ _symbolic _____SgXw 14SiriActivation28RequestTransactionControllerC
+ _symbolic _____SgXwz_Xx 14SiriActivation28RequestTransactionControllerC
+ _symbolic _____XDXMT 14SiriActivation28RequestTransactionControllerC
+ _symbolic ______pSg So17OS_os_transactionP
+ _symbolic _____ySSSuG s18_DictionaryStorageC
+ _symbolic _____y_____G 2os21OSAllocatedUnfairLockV 14SiriActivation28RequestTransactionControllerC5State33_D28766290E5C2D6875A33E455727B990LLV
+ _symbolic _____y__________G s13ManagedBufferCsRi__rlE 14SiriActivation28RequestTransactionControllerC5State33_D28766290E5C2D6875A33E455727B990LLV So16os_unfair_lock_sV
+ _symbolic _____y______pG s23_ContiguousArrayStorageC s7CVarArgP
+ _type_layout_string 14SiriActivation28RequestTransactionControllerC5State33_D28766290E5C2D6875A33E455727B990LLV
+ _type_layout_string So16os_unfair_lock_sV
- +[SASActivationDecision shouldContinueActivationForCondition:errorNotification:]
- -[SASHeater preheatTimer]
- -[SASHeater setPreheatTimer:]
- -[SASMyriadController activateForRequest:withTimeout:visible:quiet:]
- -[SASMyriadWatchController activateForRequest:withTimeout:visible:quiet:]
- -[SASPresentationManager unregisterSiriPresentationWithIdentifier:]
- -[SiriActivationService _performDeviceSelectionWithActivation:withSystemState:withOptions:]
- -[SiriActivationService _performLegacyDeviceSelectionActivation:withSystemState:presentationIdentifier:]
- -[SiriActivationService _sendActivationTriggerToDeviceSelection:withSystemState:]
- -[SiriActivationService _setupDeviceSelectionSignalObservers]
- -[SiriActivationService unregisterSiriPresentationIdentifier:]
- GCC_except_table100
- GCC_except_table105
- GCC_except_table106
- GCC_except_table15
- GCC_except_table26
- GCC_except_table27
- GCC_except_table34
- GCC_except_table35
- GCC_except_table39
- GCC_except_table40
- GCC_except_table42
- GCC_except_table44
- GCC_except_table67
- GCC_except_table76
- GCC_except_table79
- _OBJC_CLASS_$_DeviceSelectionContext
- _OBJC_CLASS_$_DeviceSelectionTriggerSource
- _OBJC_CLASS_$_NSConstantDoubleNumber
- _OBJC_IVAR_$_SASHeater._preheatTimer
- ___31-[SASHeater _cancelPreparation]_block_invoke
- ___32-[SASRemoteRequestManager _init]_block_invoke_6
- ___32-[SASRemoteRequestManager _init]_block_invoke_7
- ___32-[SASRemoteRequestManager _init]_block_invoke_8
- ___32-[SASRemoteRequestManager _init]_block_invoke_9
- ___44-[SASHeater prepareForUseAfterTimeInterval:]_block_invoke
- ___61-[SiriActivationService _setupDeviceSelectionSignalObservers]_block_invoke
- ___68-[SASMyriadController activateForRequest:withTimeout:visible:quiet:]_block_invoke
- ___80+[SASActivationDecision shouldContinueActivationForCondition:errorNotification:]_block_invoke
- ___81-[SiriActivationService _sendActivationTriggerToDeviceSelection:withSystemState:]_block_invoke
- ___91-[SiriActivationService _performDeviceSelectionWithActivation:withSystemState:withOptions:]_block_invoke
- ___block_descriptor_40_e8_32s_e43_v24?0"DeviceSelectionDevice"8"NSError"16ls32l8
- ___destructor_8_s0_s8_s16_s24_s32_s40
- _shouldContinueActivationForCondition:errorNotification:.log
- _shouldContinueActivationForCondition:errorNotification:.once
CStrings:
+ "#activation holding request transaction (%{public}@)"
+ "#activation released request transaction (%{public}@)"
+ "%s #Availability #activation NO: Siri is unavailable and nothing will serve the request { reasons: %@, source: %@ }"
+ "%s #CarPlay Car owns communication: %@"
+ "%s #CarPlay Vehicle handles messages changed"
+ "%s #activation #locks #noisy activationOutcomeListenerLock about to lock with qos: %zd"
+ "%s #activation #locks #noisy activationOutcomeListenerLock successfully locked"
+ "%s #activation #locks #noisy activationOutcomeListenerLock unlocked"
+ "%s #activation #staleUnregister Ignoring unregister of '%@' from a presentation server that no longer owns it."
+ "%s #activation Allowing the lock button press to fall through to SpringBoard for an announce call"
+ "%s #activation Registering activation outcome listener with Id - '%@'"
+ "%s #activation Registration of '%@' outcome listener when it is already present. Removing"
+ "%s #activation Relaying declined activation from '%@'"
+ "%s #activation Unregister outcome listener for '%@' when it is not registered."
+ "%s #activation Unregistering activation outcome listener '%@'"
+ "%s #activation activateFromSource: on a source created as an outcome receiver. Ignoring."
+ "%s #activation registerActivationOutcomeListenerWithIdentifier:%@"
+ "%s #activation unregisterActivationOutcomeListenerWithIdentifier:%@"
+ "%s #activation: Smart Cover is closed, but it isn't covering the display in use, so ignoring Smart Cover state"
+ "%s #deviceSelection #shadow Device Selection reported %{public}@."
+ "%s #deviceSelection #shadow Logged %{public}@ under cdaId %@."
+ "%s #deviceSelection #shadow Myriad %{public}@."
+ "%s #deviceSelection #shadow No cdaId for this election; not logging the comparison."
+ "%s #deviceSelection #shadow No column for boost %{public}@; omitted."
+ "%s #deviceSelection #shadow Recency donation failed: %{public}@"
+ "%s #deviceSelection #shadow Shadow controller installed. Myriad decides; Device Selection is recorded."
+ "%s #deviceSelection Creating trigger signal with type(%@), isConnectedToCarPlay %d, isSiriDisplayed %d, isSiriSpeaking %d"
+ "%s #deviceSelection Device selection not participating, skipping arbitration"
+ "%s #deviceSelection Donating signals: session start and trigger"
+ "%s #deviceSelection Error: %@"
+ "%s #deviceSelection Ignoring legacy Myriad timeout of %@ ms"
+ "%s #deviceSelection In-task activation is not donated to device selection - isVoiceTrigger: %d, isVisible: %d"
+ "%s #deviceSelection Signal observers already set up, ignoring duplicate request"
+ "%s #deviceSelection Unexpected activation type %ld, defaulting to Button Press"
+ "%s #modes Device is not on main display setOnMainDisplay:NO"
+ "%s #modes Device on main display setOnMainDisplay:YES"
+ "%s #myriad alarms fetch failed, keeping firing state: %@"
+ "%s #myriad ignoring alarm notifications %@, %@, %@"
+ "%s #myriad ignoring stale alarms fetch"
+ "%s #myriad ignoring stale timers fetch"
+ "%s #myriad ignoring timer notifications %@, %@, %@"
+ "%s #myriad observing alarm notifications: %@, %@, %@"
+ "%s #myriad observing timer notifications: %@, %@, %@"
+ "%s #myriad priming MTAlarmManager"
+ "%s #myriad priming MTTimerManager"
+ "%s #myriad timers fetch failed, keeping firing state: %@"
+ "%s #myriad unenumerated siriContext type: %@, resolved speechRequestOptions generically"
+ "%s #settings #demomode Checking for demo mode"
+ "%s #settings #demomode Demo mode isn't supported on this platform"
+ "%s #settings #demomode Either not in Store demo mode, or we don't have the Carousel default set"
+ "%s #settings #demomode Failed to check for secure demo mode: %@"
+ "%s #settings #demomode Not in Press demo mode"
+ "%s #settings #demomode Not in secure demo mode"
+ "%s #settings #demomode Press demo mode detected"
+ "%s #settings #demomode Secure Store demo mode detected and Carousel's ShowDemoSiriAI=true. Using demo mode."
+ "%s Scheduling preheat for %fs from now"
+ "+[SASActivationDecision shouldContinueActivationForCondition:errorNotification:activationDeclinedHandler:]"
+ "+[SASDeviceSelectionController setupSignalObservers]"
+ "+[SASDeviceSelectionController setupSignalObservers]_block_invoke"
+ "-[SASDeviceSelectionController _triggerSignalForActivationRequest:isSiriDisplayed:isSiriSpeaking:]"
+ "-[SASDeviceSelectionController _triggerTypeForActivationRequest:]"
+ "-[SASDeviceSelectionController activateForInTaskRequest:isVisible:]"
+ "-[SASDeviceSelectionController activateForRequest:withTimeout:visible:idleAndQuiet:electionGeneration:]"
+ "-[SASDeviceSelectionController activateForRequest:withTimeout:visible:idleAndQuiet:electionGeneration:]_block_invoke"
+ "-[SASDeviceSelectionController activateForRequest:withTimeout:visible:idleAndQuiet:electionGeneration:]_block_invoke_2"
+ "-[SASDeviceSelectionShadowController _donateRecencyForActivationDate:]_block_invoke"
+ "-[SASDeviceSelectionShadowController _logShadowComparison]"
+ "-[SASDeviceSelectionShadowController _recordDeviceSelectionOutcome:]"
+ "-[SASDeviceSelectionShadowController _recordMyriadOutcome:]"
+ "-[SASDeviceSelectionShadowController _shadowScoreBoostsFrom:]"
+ "-[SASDeviceSelectionShadowController initWithDelegate:myriadChild:deviceSelectionChild:]"
+ "-[SASHeater prepareForUseAfterTimeInterval:buttonDownTimestamp:]"
+ "-[SASMyriadController _primeMTAlarmManagerState]_block_invoke"
+ "-[SASMyriadController _primeMTTimerManagerState]_block_invoke"
+ "-[SASMyriadController _refetchFiringAlarms]_block_invoke"
+ "-[SASMyriadController _refetchFiringAlarms]_block_invoke_2"
+ "-[SASMyriadController _refetchFiringTimers]_block_invoke"
+ "-[SASMyriadController _refetchFiringTimers]_block_invoke_2"
+ "-[SASMyriadController activateForRequest:withTimeout:visible:idleAndQuiet:]"
+ "-[SASMyriadController activateForRequest:withTimeout:visible:idleAndQuiet:]_block_invoke"
+ "-[SASMyriadController alarmsRemoved:]"
+ "-[SASMyriadController timersRemoved:]"
+ "-[SASMyriadWatchController activateForRequest:withTimeout:visible:idleAndQuiet:]"
+ "-[SASPresentationManager unregisterSiriPresentation:withIdentifier:]"
+ "-[SASRemoteRequestManager _init]_block_invoke_5"
+ "-[SASSignalServer prewarmFromButtonIdentifier:longPressInterval:buttonDownTimestamp:]"
+ "-[SASSignalServer registerActivationOutcomeListenerWithIdentifier:]"
+ "-[SASSignalServer unregisterActivationOutcomeListenerWithIdentifier:]"
+ "-[SASSystemState _updateCarOwnsCommunication]"
+ "-[SASSystemState _vehicleHandlesMessagesChanged:]"
+ "-[SASSystemState isInDemoMode]"
+ "-[SiriActivationService _notifyListenersOfDeclinedActivation]"
+ "-[SiriActivationService prewarmFromButtonIdentifier:longPressInterval:buttonDownTimestamp:]"
+ "-[SiriActivationService registerActivationOutcomeListenerServer:identifier:]"
+ "-[SiriActivationService unregisterActivationOutcomeListenerWithIdentifier:]"
+ "-[SiriSimpleActivationSource activateFromSource:]"
+ "-[SiriSimpleActivationSource siriActivationDeclined]"
+ ";is(speech=%i; textInput=%i;stark=%i;CPconnected=%i;dnd=%i;rightHandDrive=%i;isForBluetoothCar=%i);carDNDStatus=%@;remotePresentationBringUp=%i;supportsCarPlayVehicleData=%i;carOwnsMainAudio=%i;carOwnsCommunication=%i"
+ ";isOdeonProxyVoiceTrigger=%i;triggerDuration=%.3f;twoShotFeedbackDelay=%.3f;triggeredPhrase=%@"
+ "<SiriTVLongPressButtonContext contextOverride:%@ buttonDownTimestamp:%@,activeDeviceBluetoothIdentifier:%@,remoteType:%@,isListening:%d,isSourcePTTEligible:%d,isOdeonProxyVoiceTrigger:%d,triggerDuration:%f,twoShotFeedbackDelay:%f,triggeredPhrase:%@>"
+ "@\"NSDate\"8@?0"
+ "AnnounceCampo"
+ "ButtonDown"
+ "ButtonLongPress"
+ "ButtonUp"
+ "CDADEVICESELECTIONOUTCOME_CANCELED"
+ "CDADEVICESELECTIONOUTCOME_DECIDED"
+ "CDADEVICESELECTIONOUTCOME_ERRORED"
+ "CDADEVICESELECTIONOUTCOME_NOT_RUN"
+ "CDADEVICESELECTIONOUTCOME_TIMED_OUT"
+ "CDADEVICESELECTIONOUTCOME_UNKNOWN"
+ "CarOwnsCommunicationOverride"
+ "Created Intercom Read PrescribedAction with tool ID: "
+ "CrossSessionContinuity"
+ "DashboardCampo"
+ "Intercom.ReadAnnouncement"
+ "IntercomPlannerTools"
+ "Linwood"
+ "MTAlarmManagerAlarmsRemoved"
+ "MTTimerManagerTimersRemoved"
+ "RemoteRequestManagerReceivedActivation"
+ "RemoteRequestManagerReceivedDismissal"
+ "RemoteRequestManagerReceivedPrewarm"
+ "SASRequestOptionsCarOwnsCommunicationCodingKey"
+ "SASRequestOptionsIsOdeonProxyVoiceTriggerCodingKey"
+ "SASRequestOptionsTriggerDurationCodingKey"
+ "SASRequestOptionsTriggeredPhraseCodingKey"
+ "SASRequestOptionsTwoShotFeedbackDelayCodingKey"
+ "ShowDemoSiriAI"
+ "SiriPresentationActivationCancelReasonSiriNotReady"
+ "SiriTVRemoteTypeSiriRemote2026"
+ "StoreDemoMode"
+ "ThirdPartyAppModels"
+ "abort"
+ "alarmOrTimerFiring"
+ "attention"
+ "carOwnsCommunication"
+ "com.apple.Carousel"
+ "com.apple.announced"
+ "com.apple.demo-settings"
+ "com.apple.siri.SASHeater.preheat"
+ "com.apple.siri.activation.request"
+ "com.apple.siri.systemstate"
+ "continue"
+ "continuous_conversation_homepod"
+ "deviceAdjustment"
+ "display_transition_call"
+ "inEar"
+ "intercomReadAction()"
+ "isOdeonProxyVoiceTrigger"
+ "liftTimeBoost"
+ "mediaPlaybackActive"
+ "mediaPlaybackRecentPlayback"
+ "none"
+ "perception"
+ "platformBoost"
+ "raiseToWake"
+ "recencyBoost"
+ "triggerDuration"
+ "triggeredPhrase"
+ "twoShotFeedbackDelay"
+ "unknown"
+ "unlockTimeBoost"
+ "v16@?0@\"SASMyriadController\"8"
+ "v16@?0Q8"
+ "v24@?0@\"NSArray\"8@\"NSError\"16"
+ "v32@?0@\"DeviceSelectionDevice\"8@\"DeviceSelectionLocalScore\"16@\"NSError\"24"
+ "watchGesture"
+ "watchLoudnessThreshold"
- "%s #activation Voice request on CarPlay, delaying Myriad decision by %@ ms"
- "%s #deviceSelection Donating activation with type(%@), isConnectedToCarPlay %d, isSiriDisplayed %d, isSiriSpeaking %d"
- "%s #deviceSelection Failed to donate Siri activation trigger source: %@"
- "%s #deviceSelection Successfully donated Siri activation trigger source."
- "%s #deviceSelection trigger selectDevice not using turn identifier - new session ID generated."
- "%s #deviceSelection trigger selectDevice using request info turn identifier: %@"
- "%s #myriad ignoring alarm notifications %@, %@"
- "%s #myriad ignoring timer notifications %@, %@"
- "%s #myriad observing alarm notifications: %@, %@"
- "%s #myriad observing timer notifications: %@, %@"
- "+[SASActivationDecision shouldContinueActivationForCondition:errorNotification:]"
- "-[SASMyriadController activateForRequest:withTimeout:visible:quiet:]"
- "-[SASMyriadController activateForRequest:withTimeout:visible:quiet:]_block_invoke"
- "-[SASMyriadWatchController activateForRequest:withTimeout:visible:quiet:]"
- "-[SASPresentationManager unregisterSiriPresentationWithIdentifier:]"
- "-[SASRemoteRequestManager _init]_block_invoke_9"
- "-[SiriActivationService _performDeviceSelectionWithActivation:withSystemState:withOptions:]"
- "-[SiriActivationService _performDeviceSelectionWithActivation:withSystemState:withOptions:]_block_invoke"
- "-[SiriActivationService _performLegacyDeviceSelectionActivation:withSystemState:presentationIdentifier:]"
- "-[SiriActivationService _sendActivationTriggerToDeviceSelection:withSystemState:]"
- "-[SiriActivationService _sendActivationTriggerToDeviceSelection:withSystemState:]_block_invoke"
- "-[SiriActivationService _setupDeviceSelectionSignalObservers]_block_invoke"
- "-[SiriActivationService prewarmFromButtonIdentifier:longPressInterval:]"
- ";is(speech=%i; textInput=%i;stark=%i;CPconnected=%i;dnd=%i;rightHandDrive=%i;isForBluetoothCar=%i);carDNDStatus=%@;remotePresentationBringUp=%i;supportsCarPlayVehicleData=%i;carOwnsMainAudio=%i"
- "<SiriTVLongPressButtonContext contextOverride:%@ buttonDownTimestamp:%@,activeDeviceBluetoothIdentifier:%@,remoteType:%@,isListening:%d,isSourcePTTEligible:%d>"
- "v24@?0@\"DeviceSelectionDevice\"8@\"NSError\"16"
```
