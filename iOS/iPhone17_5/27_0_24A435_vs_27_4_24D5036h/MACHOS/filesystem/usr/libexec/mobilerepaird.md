## mobilerepaird

> `/usr/libexec/mobilerepaird`

### Sections with Same Size but Changed Content

- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_typeref`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__auth_ptr`

```diff

-1307.2.4.0.0
-  __TEXT.__text: 0x1cea4
-  __TEXT.__auth_stubs: 0x980
-  __TEXT.__objc_stubs: 0x3660
-  __TEXT.__objc_methlist: 0x17fc
-  __TEXT.__const: 0x152
-  __TEXT.__gcc_except_tab: 0x988
-  __TEXT.__objc_methname: 0x3f4a
-  __TEXT.__cstring: 0x3de6
-  __TEXT.__oslogstring: 0x2ad9
-  __TEXT.__objc_classname: 0x55f
-  __TEXT.__objc_methtype: 0xce2
+1307.80.9.0.0
+  __TEXT.__text: 0x25be0
+  __TEXT.__auth_stubs: 0xa00
+  __TEXT.__objc_stubs: 0x44e0
+  __TEXT.__objc_methlist: 0x1d44
+  __TEXT.__const: 0x1a2
+  __TEXT.__gcc_except_tab: 0xca0
+  __TEXT.__objc_methname: 0x528a
+  __TEXT.__cstring: 0x4692
+  __TEXT.__oslogstring: 0x4e4a
+  __TEXT.__objc_classname: 0x5cf
+  __TEXT.__objc_methtype: 0xf0f
   __TEXT.__ustring: 0x12a
   __TEXT.__constg_swiftt: 0x38
   __TEXT.__swift5_typeref: 0x3b
   __TEXT.__swift5_fieldmd: 0x10
   __TEXT.__swift5_capture: 0x20
   __TEXT.__swift5_types: 0x4
-  __TEXT.__unwind_info: 0x718
-  __DATA_CONST.__const: 0xbc0
-  __DATA_CONST.__cfstring: 0x3e40
-  __DATA_CONST.__objc_classlist: 0x160
-  __DATA_CONST.__objc_protolist: 0x58
+  __TEXT.__unwind_info: 0x980
+  __DATA_CONST.__const: 0x10c0
+  __DATA_CONST.__cfstring: 0x43e0
+  __DATA_CONST.__objc_classlist: 0x178
+  __DATA_CONST.__objc_protolist: 0x60
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x18
-  __DATA_CONST.__objc_superrefs: 0x118
+  __DATA_CONST.__objc_superrefs: 0x120
   __DATA_CONST.__objc_intobj: 0x48
-  __DATA_CONST.__auth_got: 0x4d0
-  __DATA_CONST.__got: 0x490
+  __DATA_CONST.__auth_got: 0x510
+  __DATA_CONST.__got: 0x4f0
   __DATA_CONST.__auth_ptr: 0x8
-  __DATA.__objc_const: 0x2e28
-  __DATA.__objc_selrefs: 0x1058
-  __DATA.__objc_ivar: 0x12c
-  __DATA.__objc_data: 0xe20
-  __DATA.__data: 0x458
-  __DATA.__bss: 0x210
+  __DATA.__objc_const: 0x33b0
+  __DATA.__objc_selrefs: 0x1460
+  __DATA.__objc_ivar: 0x170
+  __DATA.__objc_data: 0xf10
+  __DATA.__data: 0x4c0
+  __DATA.__bss: 0x268
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /System/Library/Frameworks/Security.framework/Security
   - /System/Library/Frameworks/UserNotifications.framework/UserNotifications
   - /System/Library/PrivateFrameworks/AppleDeviceQuerySupport.framework/AppleDeviceQuerySupport
+  - /System/Library/PrivateFrameworks/BackgroundSystemTasks.framework/BackgroundSystemTasks
   - /System/Library/PrivateFrameworks/BatteryDischarge.framework/BatteryDischarge
   - /System/Library/PrivateFrameworks/CoreAnalytics.framework/CoreAnalytics
   - /System/Library/PrivateFrameworks/CoreFollowUp.framework/CoreFollowUp
   - /System/Library/PrivateFrameworks/CoreRepairCore.framework/CoreRepairCore
   - /System/Library/PrivateFrameworks/CoreRepairKit.framework/CoreRepairKit
   - /System/Library/PrivateFrameworks/DataMigration.framework/DataMigration
+  - /System/Library/PrivateFrameworks/DeviceConfiguration.framework/DeviceConfiguration
   - /System/Library/PrivateFrameworks/DeviceIdentity.framework/DeviceIdentity
   - /System/Library/PrivateFrameworks/EmbeddedDataReset.framework/EmbeddedDataReset
   - /System/Library/PrivateFrameworks/MSUDataAccessor.framework/MSUDataAccessor

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 24E78609-2009-3427-8FD0-CF674D07AC53
-  Functions: 594
-  Symbols:   292
-  CStrings:  1549
+  UUID: A4F99EDE-04F7-3E7A-B005-4E28AB10E017
+  Functions: 793
+  Symbols:   309
+  CStrings:  1901
 
Symbols:
+ _NSClassFromString
+ _OBJC_CLASS_$_BGNonRepeatingSystemTaskRequest
+ _OBJC_CLASS_$_BGSystemTaskScheduler
+ _OBJC_CLASS_$_CRShipModeServerNotifier
+ _OBJC_CLASS_$_CRUtils
+ _OBJC_CLASS_$_DCSystemConsumer
+ _OBJC_CLASS_$_NSThread
+ __dispatch_source_type_timer
+ _dispatch_resume
+ _dispatch_source_cancel
+ _dispatch_source_create
+ _dispatch_source_set_event_handler
+ _dispatch_source_set_timer
+ _kCRNetworkRetryDelaySeconds
+ _kCRNetworkRetryMaxAttempts
+ _objc_retain_x6
+ _objc_retain_x9
CStrings:
+ ""
+ " — at the deadline"
+ " — capped, will re-derive"
+ "%@ request failed"
+ "%s: ship-charge-limit state unreadable; treating ship mode as unavailable (will retry)"
+ "%s: ship-status publish not permitted: not in trade-in ship mode (marker=%d viaTradeIn=%d)"
+ "+[CRShipModeHelper mayPublishShipModeStatus]"
+ "+[MRFinishRepairAlert alertShownKeyForFollowUpClientID:]"
+ "+[MRFinishRepairAlert composedMessageWithFormat:finishRepairMessage:]"
+ "+[MRFinishRepairAlert shouldPresentAlertWithTitle:message:displayFollowup:alreadyShown:]"
+ "-[MRBaseComponentHandler popUpFinishRepairAlert]"
+ "-[MRBaseComponentHandler sendFinishRepairAlertShownAnalytics]_block_invoke"
+ "-[MRBaseComponentHandler sendFinishRepairNotificationShownAnalytics]_block_invoke"
+ "-[MRComponentHealthHandler sendDailyAnalyticsForModuleType:eventType:]_block_invoke"
+ "@\"<CRShipModeStepProviders>\""
+ "@\"DCSubscriptionToken\""
+ "@\"NSData\""
+ "@\"NSError\"40@0:8@\"NSString\"16@\"NSString\"24@\"NSString\"32"
+ "@\"NSNumber\""
+ "@\"NSObject<OS_dispatch_source>\""
+ "@20@0:8B16"
+ "@24@0:8^@16"
+ "@40@0:8@16@24@32"
+ "@48@0:8@16@24@32@40"
+ "@?16@0:8"
+ "Attempt:     %lu/%lu\n"
+ "B40@0:8@16@24B32B36"
+ "B56@0:8Q16d24@32@40@?48"
+ "B60@0:8@16@24@32@40B48Q52"
+ "CRShipModeBatteryDischargeDriver: ignoring backend seam on a non-internal build"
+ "CRShipModeDefaultStepProviders"
+ "CRShipModeDeviceConfigurationConsumer"
+ "CRShipModeDeviceConfigurationConsumer: %@ changed"
+ "CRShipModeDeviceConfigurationConsumer: a ship-mode action did not finish within %.0fs; releasing it so later declaration changes are not blocked"
+ "CRShipModeDeviceConfigurationConsumer: a ship-mode action is still running; the latest declared value will be applied when it finishes"
+ "CRShipModeDeviceConfigurationConsumer: activateShipMode: already in ship mode with partner claim %{public}@; cannot ship unclaimed — leaving state unchanged"
+ "CRShipModeDeviceConfigurationConsumer: activateShipMode: claim check timed out after %.0fs; shipping without a claim check"
+ "CRShipModeDeviceConfigurationConsumer: activateShipMode: clearing partner claim %{public}@ before shipping unclaimed"
+ "CRShipModeDeviceConfigurationConsumer: activateShipMode: marker says already in ship mode; nothing to do (no server contact)"
+ "CRShipModeDeviceConfigurationConsumer: activateShipMode: server already reports in ship mode (no claim); nothing to do"
+ "CRShipModeDeviceConfigurationConsumer: activateShipMode: status fetch failed (%{public}@); shipping without a claim check"
+ "CRShipModeDeviceConfigurationConsumer: applying ship-mode=%{public}@"
+ "CRShipModeDeviceConfigurationConsumer: applying the declaration change that arrived meanwhile"
+ "CRShipModeDeviceConfigurationConsumer: armed in-process undo retry (in %.0fs)"
+ "CRShipModeDeviceConfigurationConsumer: armed undo-retry task (in %.0fs)"
+ "CRShipModeDeviceConfigurationConsumer: cannot undo — active partner claim %{public}@"
+ "CRShipModeDeviceConfigurationConsumer: clearing partner claim failed: %{public}@"
+ "CRShipModeDeviceConfigurationConsumer: deactivateShipMode: marker says not in ship mode; releasing any local lock only (no server contact)"
+ "CRShipModeDeviceConfigurationConsumer: deactivateShipMode: marker unknown and the battery is not derated; nothing to undo (no server contact)"
+ "CRShipModeDeviceConfigurationConsumer: disarmed undo-retry task"
+ "CRShipModeDeviceConfigurationConsumer: disengageBatteryShipChargeLimit failed: %{public}@"
+ "CRShipModeDeviceConfigurationConsumer: failed to register undo-retry task"
+ "CRShipModeDeviceConfigurationConsumer: failed to subscribe to %@: %{public}@"
+ "CRShipModeDeviceConfigurationConsumer: fetchShipModeStatus failed: %{public}@"
+ "CRShipModeDeviceConfigurationConsumer: getConfigurationSyncFor failed: %{public}@"
+ "CRShipModeDeviceConfigurationConsumer: in-process undo retry already pending"
+ "CRShipModeDeviceConfigurationConsumer: in-process undo retry firing"
+ "CRShipModeDeviceConfigurationConsumer: in-process undo retry skipped; task attempt running"
+ "CRShipModeDeviceConfigurationConsumer: marker is not in-ship-mode but the lock is still engaged; finishing the undo (marker %{public}s)"
+ "CRShipModeDeviceConfigurationConsumer: no shipModeDesiredState set; leaving current ship-mode state unchanged"
+ "CRShipModeDeviceConfigurationConsumer: retrying pending undo"
+ "CRShipModeDeviceConfigurationConsumer: server already reports not in ship mode; skipping the disable notify"
+ "CRShipModeDeviceConfigurationConsumer: server declined undo (will retry): %{public}@"
+ "CRShipModeDeviceConfigurationConsumer: server reports in ship mode; setting the marker to TRUE"
+ "CRShipModeDeviceConfigurationConsumer: server reports not in ship mode; setting the marker to FALSE"
+ "CRShipModeDeviceConfigurationConsumer: setTaskExpiredWithRetryAfter %.0fs failed: %{public}@; completing instead"
+ "CRShipModeDeviceConfigurationConsumer: submitDischarge failed: %{public}@"
+ "CRShipModeDeviceConfigurationConsumer: undo retry in %.0fs (deadline already passed; server refused anyway)"
+ "CRShipModeDeviceConfigurationConsumer: undo retry in %.0fs (no anchor or no server timer)"
+ "CRShipModeDeviceConfigurationConsumer: undo retry in %.0fs (server timer %.0fs, remaining %.0fs%s)"
+ "CRShipModeDeviceConfigurationConsumer: undo retry skipped; a ship-mode action is already running"
+ "CRShipModeDeviceConfigurationConsumer: undo retry task backed off %.0fs"
+ "CRShipModeDeviceConfigurationConsumer: undo retry task expired"
+ "CRShipModeDeviceConfigurationConsumer: undo still pending; task will back off %.0fs"
+ "CRShipModeDeviceConfigurationConsumer: undo-retry %{public}s failed: %{public}@"
+ "CRShipModeDeviceConfigurationConsumer: undo-retry cancel failed: %{public}@"
+ "CRShipModeDeviceConfigurationConsumer: unexpected type for %@: %@"
+ "CRShipModeDeviceConfigurationConsumer: unknown ShipModeTimerUnit %{public}@"
+ "CRShipModeDeviceConfigurationConsumer: unknown ship-mode value %{public}@"
+ "CRShipModeHelper: cleared ship lock marker (device-error latch reset, pending device-error report activity cancelled)"
+ "CRShipModeHelper: fetchShipModeResumeState → %{public}s (eligible=%d marker=%d)"
+ "CRShipModeHelper: fetchShipModeUndoInProgress → %d"
+ "CRShipModeHelper: ignoring battery-trust seam on a non-internal build"
+ "CRShipModeHelper: ignoring flags-reader seam on a non-internal build"
+ "CRShipModeHelper: set ship lock marker (viaTradeIn=%d, wasPresent=%d, device-error latch reset=%d)"
+ "CRShipModeHelper: ship lock marker cleared, keeping the session's entry timestamp/provenance (outcome of a server request not known)"
+ "CRShipModeHelper: ship lock marker set to IN ship mode (server confirmed TRUE, or definitely refused the request)"
+ "CRShipModeHelper: ship lock marker set to NOT in ship mode"
+ "CRShipModeHelper: undo in progress = %d"
+ "CRShipModeLockMarkerWrittenAt"
+ "CRShipModeNotifyEngine: overrideCertificatePEM set without overrideSignature; ignoring it rather than signing with a NULL key"
+ "CRShipModeNotifyEngine: refusing to install the %{public}s seam outside a test process"
+ "CRShipModeOperationScheduler: DG9 report already delivered this session; skipping for %{public}@"
+ "CRShipModeOperationScheduler: DG9 report for %{public}@ delivered"
+ "CRShipModeOperationScheduler: DG9 report for %{public}@ failed: %{public}@; will retry on the next attempt"
+ "CRShipModeOperationScheduler: bare notify for %{public}@ confirmed disabled; recording FALSE"
+ "CRShipModeOperationScheduler: bare notify for %{public}@ confirmed enabled; recording TRUE"
+ "CRShipModeOperationScheduler: cancel disengage of ship-charge limit failed: 0x%08x (%@); lock left engaged"
+ "CRShipModeOperationScheduler: cancelled operation %{public}@ at its enable notify; the server's ship-mode bit is no longer known"
+ "CRShipModeOperationScheduler: disable notify for %{public}@ definitely failed; restoring the confirmed in-ship-mode marker cleared before the POST"
+ "CRShipModeOperationScheduler: ignoring compliance-cadence seam on a non-internal build"
+ "CRShipModeOperationScheduler: ignoring injected step providers outside a test process"
+ "CRShipModeOperationScheduler: ignoring injected store outside a test process"
+ "CRShipModeOperationScheduler: lost request did not change the server; recording FALSE"
+ "CRShipModeOperationScheduler: lost request left the server in ship mode with the lock off; recording TRUE"
+ "CRShipModeOperationScheduler: network available; verifying the outcome of a lost ship-mode request"
+ "CRShipModeOperationScheduler: notify failed for %{public}@; releasing ship-charge limit"
+ "CRShipModeOperationScheduler: notify for %{public}@ abandoned: ship-mode authorization revoked before the POST"
+ "CRShipModeOperationScheduler: notify for %{public}@ abandoned: the operation was cancelled or replaced before the POST"
+ "CRShipModeOperationScheduler: notify for %{public}@ failed ambiguously (the server may have applied it); verifying live"
+ "CRShipModeOperationScheduler: refusing DG9 report for %{public}@: operation carries no server notify"
+ "CRShipModeOperationScheduler: released ship-charge limit after failed notify"
+ "CRShipModeOperationScheduler: released ship-charge limit latched by cancelled discharge"
+ "CRShipModeOperationScheduler: reporting DG9 device error for %{public}@ (untrusted battery at lock attempt)"
+ "CRShipModeOperationScheduler: ship-charge limit release failed (ioReturn=0x%08x, error=%{public}@); lock left engaged"
+ "CRShipModeOperationScheduler: status check did not get a reply within %lus"
+ "CRShipModeOperationScheduler: status check failed: %{public}@"
+ "CRShipModeStepProviders"
+ "CRShipModeUndoInProgress"
+ "CoreAnalyticsEvent: ModuleType(%@), EventType(FinishRepairAlertShown)"
+ "CoreAnalyticsEvent: ModuleType(%@), EventType(FinishRepairNotificationShown)"
+ "CoreAnalyticsEvent: ModuleType(%{public}@), Event(%{public}@)"
+ "DailyPendingRepair"
+ "FALSE: locally"
+ "FINISH_CAMERA_CONTROL_REPAIR_DESC"
+ "FINISH_CAMERA_CONTROL_REPAIR_TITLE"
+ "FINISH_LATER"
+ "FINISH_REPAIR_ALERT_MESSAGE"
+ "FINISH_REPAIR_ALERT_SHOWN"
+ "FINISH_REPAIR_NOTIFICATION_MESSAGE"
+ "FinishRepairAlertShown"
+ "FinishRepairNotificationShown"
+ "MRFinishRepairAlert"
+ "No response for %@ notification, not acting on it ERROR:%d"
+ "Non-HTTP response to %@ request"
+ "None"
+ "NotifyServerAbandoned"
+ "NotifyServerFailure"
+ "NotifyServerSuccess"
+ "OperationScheduled_"
+ "PART_CAMERA_CONTROL"
+ "Q"
+ "Q20@0:8B16"
+ "Q24@0:8Q16"
+ "ReachedShipModeOther"
+ "ReachedShipModeTradeIn"
+ "Ship-mode authorization was revoked before the notify POST"
+ "ShipMode"
+ "ShipModeNotify: %{public}@ HTTP %ld"
+ "ShipModeNotify: %{public}@ non-HTTP response"
+ "ShipModeNotify: %{public}@ transport failure on attempt %{public}lu/%{public}lu (code=%{public}ld), retrying in %{public}.0fs"
+ "ShipModeNotify: %{public}@ transport failure: %{private}@"
+ "ShipModeNotify: BAA issuance transport failure on attempt %{public}lu/%{public}lu (code=%{public}ld), retrying in %{public}.0fs: %{private}@"
+ "ShipModeNotify: authorization revoked during BAA issuance; abandoning POST"
+ "StepFailedDischarge"
+ "StepFailedErase"
+ "T@\"<CRShipModeStepProviders>\",&,N,V_providers"
+ "T@\"DCSubscriptionToken\",&,N,V_subscriptionToken"
+ "T@\"NSData\",C,N,V_overrideSignature"
+ "T@\"NSError\",C,N,V_overrideCredentialError"
+ "T@\"NSNumber\",C,N,V_internalBuildOverride"
+ "T@\"NSObject<OS_dispatch_source>\",&,N,V_undoRetryTimer"
+ "T@\"NSObject<OS_os_transaction>\",&,N,V_undoRetryTransaction"
+ "T@\"NSString\",C,N,V_overrideCertificatePEM"
+ "T@?,C,N,V_exclusiveWatchdogReport"
+ "T@?,C,N,V_transport"
+ "TB,N,V_exclusiveInFlight"
+ "TB,N,V_exclusivePending"
+ "TB,N,V_notifyAuthorizationRevoked"
+ "TB,N,V_notifyWasShipModeTransition"
+ "TB,N,V_undoRetryInTaskContext"
+ "TQ,N,V_exclusiveGeneration"
+ "Td,N,V_pendingUndoRetryDelay"
+ "XCTestCase"
+ "[%s] Finish Repair alert already shown for this repair, skipping"
+ "[%s] Finish Repair alert never reached the screen, re-arming it"
+ "[%s] could not build the Finish Repair alert body, skipping"
+ "[%s] could not build the Finish Repair notification body, falling back to %@"
+ "[%s] follow-up UI disabled, skipping Finish Repair alert"
+ "[%s] message format unusable, falling back to the Finish Repair message: %{public}@"
+ "[%s] no Finish Repair message to build the body from"
+ "[%s] no Finish Repair title or message, skipping Finish Repair alert"
+ "[%s] no follow-up client ID, cannot track the Finish Repair alert"
+ "[%s] popups disabled, skipping Finish Repair alert"
+ "[%s] presenting Finish Repair alert outside the handler lock"
+ "[%s] presenting one-time Finish Repair alert"
+ "_armInProcessUndoRetryAfter:"
+ "_armUndoRetryWithServerResponse:"
+ "_beginExclusiveQueueingIfBusy:"
+ "_clearReadyToShipFollowUp"
+ "_disarmUndoRetry"
+ "_dumpRequestIfEnabled:command:attempt:responseBody:httpResponse:transportError:"
+ "_endExclusive:"
+ "_exclusiveGeneration"
+ "_exclusiveInFlight"
+ "_exclusivePending"
+ "_exclusiveWatchdogReport"
+ "_failureForResponse:data:transportError:command:"
+ "_internalBuildOverride"
+ "_invalidateShipModeStateAfterAmbiguousNotifyFor:"
+ "_issueBAAOnce:certificatePEM:error:"
+ "_issueCredentials:certificatePEM:error:"
+ "_notifyAuthorizationRevoked"
+ "_notifyWasShipModeTransition"
+ "_overrideCertificatePEM"
+ "_overrideCredentialError"
+ "_overrideSignature"
+ "_parseBodyAndReply:replyOnce:"
+ "_pendingUndoRetryDelay"
+ "_performRequest:baseURL:enabled:deviceError:partnerID:attempt:startedAtClock:replyOnce:"
+ "_performStatusRequest:statusURL:attempt:startedAtClock:replyOnce:"
+ "_postReadyToShipFollowUpViaTradeIn:"
+ "_providers"
+ "_recordServerShipModeTruth:"
+ "_registerUndoRetryTask"
+ "_releaseShipChargeLimitForDroppedDischarge"
+ "_releaseShipLockAfterFailedNotifyFor:stateUncertain:"
+ "_reportDG9DeviceErrorForFailedLatch:"
+ "_runWithEnabled:deviceError:partnerID:stillAuthorized:replyOnce:"
+ "_scheduleLostOutcomeVerificationActivity"
+ "_scheduleRetryForAttempt:startedAtClock:label:transportError:retry:"
+ "_sendNotifyPOSTForOp:opID:authorizedByShipMode:transition:"
+ "_sendRequest:endpointURL:completion:"
+ "_submitShipModeDischargeThen:"
+ "_subscriptionToken"
+ "_tearDownDischargeAfterCancel"
+ "_transport"
+ "_undoRetryDelayForServerResponse:"
+ "_undoRetryInTaskContext"
+ "_undoRetryTimer"
+ "_undoRetryTransaction"
+ "_verifyLostOutcomeViaServer:"
+ "actionResponseForButtonStyle:"
+ "activateShipMode"
+ "activateShipModeWithCompletion:"
+ "alertShownKeyForFollowUpClientID:"
+ "applyCurrentConfiguration"
+ "cancelTaskRequestWithIdentifier:error:"
+ "chainFailedWithReply:"
+ "checkShipModeStatusAndReconcileEnabled:disabled:indeterminate:activity:"
+ "clearFollowUpItemWithUniqueID:"
+ "clearShipModeLockMarkerKeepingSession"
+ "com.apple.CoreRepair"
+ "com.apple.mobilerepair.shipmode.desiredstate"
+ "com.apple.mobilerepaird.shipmode.status-check.arbiter"
+ "com.apple.mobilerepaird.shipmode.undo-retry"
+ "com.apple.mobilerepaird.shipmode.verify-outcome"
+ "composedMessageWithFormat:finishRepairMessage:"
+ "currentDesiredStateWithError:"
+ "d24@0:8@16"
+ "dateWithTimeIntervalSince1970:"
+ "day"
+ "deactivateShipMode"
+ "deactivateShipModeWithCompletion:"
+ "device.power.battery-ship-mode.notification"
+ "doubleValue"
+ "exclusiveGeneration"
+ "exclusiveInFlight"
+ "exclusivePending"
+ "exclusiveWatchdogReport"
+ "fetchShipModeStatusWithCompletion:"
+ "fetchShipModeUndoInProgressWithReply:"
+ "getConfigurationSyncFor returned nil with no error"
+ "getConfigurationSyncFor:error:"
+ "getInnermostNSError:"
+ "hasPrefix:"
+ "hour"
+ "initWithFileURL:"
+ "initWithIdentifier:"
+ "initWithStore:providers:"
+ "internalBuildOverride"
+ "isShipModeUndoInProgress"
+ "marker-not-in-ship-mode"
+ "mayPublishShipModeStatus"
+ "minute"
+ "networkRetryClock"
+ "normal"
+ "notifyAuthorizationRevoked"
+ "notifyErrorLeavesServerStateUncertain:"
+ "notifyWasShipModeTransition"
+ "objectForKey:"
+ "overrideCertificatePEM"
+ "overrideCredentialError"
+ "overrideSignature"
+ "partsAndServiceHistoryURL"
+ "pendingUndoRetryDelay"
+ "performEraseWithCompletion:"
+ "popUpFinishRepairAlert"
+ "popUpNotificationNowWithMessage:title:openSensitiveURL:componentName:legacyPopup:buttonStyle:"
+ "postFollowUpItemWithUniqueID:title:informativeText:"
+ "postShipModeDDMStatusChangedNotification"
+ "providers"
+ "reconcileUncertainShipModeStateIfNeeded"
+ "recordInShipModeViaTradeIn:"
+ "recordNotInShipMode"
+ "registerForTaskWithIdentifier:usingQueue:launchHandler:"
+ "resetShipModeAvailabilityCacheForTesting"
+ "restoreInShipMode"
+ "retryUndoIfPending"
+ "retryUndoIfPendingWithCompletion:"
+ "second"
+ "sendDailyAnalyticsForModuleType:eventType:"
+ "sendFinishRepairAlertShownAnalytics"
+ "sendFinishRepairNotificationShownAnalytics"
+ "setBatteryTrustReaderForTesting:"
+ "setComplianceCheckIntervalSecondsForTesting:"
+ "setExclusiveGeneration:"
+ "setExclusiveInFlight:"
+ "setExclusivePending:"
+ "setExclusiveWatchdogReport:"
+ "setExpirationHandler:"
+ "setInternalBuildOverride:"
+ "setNotifyAuthorizationRevoked:"
+ "setNotifyWasShipModeTransition:"
+ "setOverrideCertificatePEM:"
+ "setOverrideCredentialError:"
+ "setOverrideSignature:"
+ "setPendingUndoRetryDelay:"
+ "setProviders:"
+ "setScheduleAfter:"
+ "setShipChargeLimitFlagsReaderForTesting:"
+ "setShipModeUndoInProgress:"
+ "setShouldWakeDevice:"
+ "setSubscriptionToken:"
+ "setTaskCompleted"
+ "setTaskExpiredWithRetryAfter:error:"
+ "setTransport:"
+ "setTrySchedulingBefore:"
+ "setUndoRetryInTaskContext:"
+ "setUndoRetryTimer:"
+ "setUndoRetryTransaction:"
+ "sharedConsumer"
+ "sharedNotifier"
+ "shipModeDesiredState"
+ "shipModeDesiredState was not a string"
+ "shipModeLocalState"
+ "shipModeLockMarkerWrittenAt"
+ "shipModeTimerDuration"
+ "shipModeTimerUnit"
+ "shiplock-eval(daemon-start): lock engaged and a Prepare to Ship operation is in flight; it resumes on its own — not treating the lock as orphaned"
+ "shiplock-eval(daemon-start): marker present but cannot ship (enabled=%d compliant=%d trusted=%d); clearing Ready to Ship followup"
+ "shiplock-eval(daemon-start): marker says not in ship mode but lock engaged; releasing locally (no server query)"
+ "shiplock-eval(daemon-start): scheduling network-gated device-error report"
+ "shiplock-eval: no longer in trade-in ship mode; abandoning the device-error report"
+ "shiplock-eval: server reports ship mode disabled but a Prepare to Ship operation is in flight; it owns the lock — leaving it engaged"
+ "shipmode-%@-%@-attempt%lu.log"
+ "shippable"
+ "shouldPresentAlertWithTitle:message:displayFollowup:alreadyShown:"
+ "shouldRetryNetworkError:attempt:startedAtClock:"
+ "sleepForTimeInterval:"
+ "start"
+ "stringByReplacingOccurrencesOfString:withString:"
+ "submit"
+ "submitNotifyWithEnabled:deviceError:partnerID:stillAuthorized:completion:"
+ "submitShipModeNotificationWithEnabled:deviceError:partnerID:completion:"
+ "submitShipModeNotificationWithEnabled:deviceError:partnerID:markUnknownBeforeSend:reply:"
+ "submitTaskRequest:error:"
+ "submitWithEnabled:deviceError:partnerID:stillAuthorized:completion:"
+ "subscribeToChangesFor:error:changeHandler:"
+ "subscriptionToken"
+ "taskRequestForIdentifier:"
+ "timeIntervalSinceNow"
+ "transport"
+ "undoRetryInTaskContext"
+ "undoRetryTimer"
+ "undoRetryTransaction"
+ "unknown: via the server"
+ "update"
+ "updateTaskRequest:error:"
+ "v16@?0@\"BGSystemTask\"8"
+ "v16@?0@\"NSSet\"8"
+ "v24@0:8@\"NSString\"16"
+ "v24@0:8@?<v@?B@\"NSString\">16"
+ "v28@0:8@16B24"
+ "v32@?0@\"NSData\"8@\"NSHTTPURLResponse\"16@\"NSError\"24"
+ "v40@0:8@16@24B32B36"
+ "v44@0:8B16B20@24B32@?36"
+ "v48@0:8@?16@?24@?32@40"
+ "v48@0:8B16B20@\"NSString\"24@?<B@?>32@?<v@?@\"NSError\">40"
+ "v48@0:8B16B20@24@?32@?40"
+ "v56@0:8@16@24Q32d40@?48"
+ "v64@0:8@16@24Q32@40@48@56"
+ "v72@0:8@16@24B32B36@40Q48d56@?64"
- "%s: IOPSShippingChargeLimitGetState failed (0x%08x); treating ship mode as unavailable (will retry)"
- "-[MRComponentHealthHandler sendDailyAnalyticsForModuleType:]_block_invoke"
- "CRShipModeHelper: cleared ship lock marker"
- "CRShipModeHelper: fetchShipModeResumeState → None (eligible=%d marker=%d)"
- "CRShipModeHelper: set ship lock marker (viaTradeIn=%d)"
- "Network request failed"
- "Non-HTTP response"
- "Non-HTTP response to status request"
- "ShipModeNotify: HTTP %ld"
- "ShipModeNotify: status HTTP %ld"
- "ShipModeNotify: status transport failure: %{private}@"
- "ShipModeNotify: transport failure: %{private}@"
- "Status request failed"
- "T@\"CRShipModeNotifyEngine\",R,N,V_engine"
- "_dumpRequestIfEnabled:command:responseBody:httpResponse:transportError:"
- "_performRequest:baseURL:enabled:deviceError:partnerID:replyOnce:"
- "_performStatusRequest:statusURL:replyOnce:"
- "_runWithEnabled:deviceError:partnerID:replyOnce:"
- "com.apple.mobilerepaird.shipmode.server-check.arbiter"
- "engine"
- "isShipModeLockMarkerPresent"
- "popUpNotificationNowWithMessage:title:openSensitiveURL:componentName:legacyPopup:"
- "recordShipModeLockMarkerPresentViaTradeIn:"
- "sendDailyAnalyticsForModuleType:"
- "shiplock-eval(daemon-start): marker present but cannot ship (enabled=%d compliant=%d trusted=%d); clearing Ready to Ship followup and scheduling network-gated device-error report"
- "shiplock-eval: server status query failed: %{public}@; deferring for XPC retry"
- "shiplock-eval: server status query reply did not arrive within %lus; deferring for XPC retry"
- "submitWithEnabled:deviceError:partnerID:completion:"
- "v52@0:8@16@24@32@40B48"
- "v56@0:8@16@24@32@40@48"
- "v56@0:8@16@24B32B36@40@?48"
```
