## PowerlogHelperdOperators

> `/System/Library/PrivateFrameworks/PowerlogHelperdOperators.framework/PowerlogHelperdOperators`

```diff

 3486.60.47.0.0
-  __TEXT.__text: 0x1e7274
-  __TEXT.__objc_methlist: 0x10860
-  __TEXT.__const: 0x730
-  __TEXT.__cstring: 0x260e2
-  __TEXT.__oslogstring: 0x151f7
-  __TEXT.__gcc_except_tab: 0x2480
+  __TEXT.__text: 0x1eab6c
+  __TEXT.__objc_methlist: 0x10b60
+  __TEXT.__const: 0x740
+  __TEXT.__cstring: 0x262d9
+  __TEXT.__oslogstring: 0x15c38
+  __TEXT.__gcc_except_tab: 0x24a8
   __TEXT.__ustring: 0x10
-  __TEXT.__unwind_info: 0x3b90
+  __TEXT.__unwind_info: 0x3c30
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2a60
+  __DATA_CONST.__const: 0x2ac0
   __DATA_CONST.__objc_classlist: 0x3a0
   __DATA_CONST.__objc_nlclslist: 0x108
-  __DATA_CONST.__objc_protolist: 0x60
+  __DATA_CONST.__objc_protolist: 0x68
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0xa8e0
+  __DATA_CONST.__objc_selrefs: 0xaae0
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x2c8
   __DATA_CONST.__objc_arraydata: 0x16448
-  __DATA_CONST.__got: 0xe80
-  __AUTH_CONST.__const: 0x39c0
-  __AUTH_CONST.__cfstring: 0x32e60
-  __AUTH_CONST.__objc_const: 0x159d0
+  __DATA_CONST.__got: 0xeb8
+  __AUTH_CONST.__const: 0x3a50
+  __AUTH_CONST.__cfstring: 0x330c0
+  __AUTH_CONST.__objc_const: 0x15e78
   __AUTH_CONST.__weak_auth_got: 0x18
-  __AUTH_CONST.__objc_intobj: 0x2958
+  __AUTH_CONST.__objc_intobj: 0x2970
   __AUTH_CONST.__objc_dictobj: 0x3ae8
-  __AUTH_CONST.__objc_doubleobj: 0xbc0
+  __AUTH_CONST.__objc_doubleobj: 0xbd0
   __AUTH_CONST.__objc_arrayobj: 0x2fe8
-  __AUTH_CONST.__auth_got: 0xe30
+  __AUTH_CONST.__auth_got: 0xe40
   __AUTH.__objc_data: 0xc08
-  __DATA.__objc_ivar: 0x1594
-  __DATA.__data: 0x4c0
-  __DATA.__bss: 0x20d0
+  __DATA.__objc_ivar: 0x15ec
+  __DATA.__data: 0x520
+  __DATA.__bss: 0x20e0
   __DATA.__common: 0x74
   __DATA_DIRTY.__objc_data: 0x1838
   __DATA_DIRTY.__data: 0x10

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  Functions: 8590
-  Symbols:   11622
-  CStrings:  8857
+  Functions: 8712
+  Symbols:   11737
+  CStrings:  8945
 
Symbols:
+ -[PLEnergyIssuesService allowHighPowerDetection]
+ -[PLEnergyIssuesService checkForHighPowerWithStartDate:with:]
+ -[PLEnergyIssuesService currentPPBR]
+ -[PLEnergyIssuesService currentSDPP]
+ -[PLEnergyIssuesService currentmldF]
+ -[PLEnergyIssuesService debugNotification]
+ -[PLEnergyIssuesService displayOffNotification]
+ -[PLEnergyIssuesService displayOnNotification]
+ -[PLEnergyIssuesService duration]
+ -[PLEnergyIssuesService handleNewFanValue:]
+ -[PLEnergyIssuesService handleNewPower:]
+ -[PLEnergyIssuesService hpdConfig]
+ -[PLEnergyIssuesService initializeHighPowerDetection]
+ -[PLEnergyIssuesService intervalStartDate]
+ -[PLEnergyIssuesService isFrozenAtDate:]
+ -[PLEnergyIssuesService lastCycleSample]
+ -[PLEnergyIssuesService lastSDPPCycleSample]
+ -[PLEnergyIssuesService logHighPowerDetectionWith:withTCap:withPPBR:withDate:]
+ -[PLEnergyIssuesService monotonicCooldownDate]
+ -[PLEnergyIssuesService notificationQueue]
+ -[PLEnergyIssuesService notifyToken]
+ -[PLEnergyIssuesService openDiagnosticsAtDate:andAttachments:]
+ -[PLEnergyIssuesService performanceTraceDidComplete:withToken:withError:]
+ -[PLEnergyIssuesService performanceTraceDidStart:]
+ -[PLEnergyIssuesService performanceTraceDidStop:]
+ -[PLEnergyIssuesService poppedUp]
+ -[PLEnergyIssuesService powerMonitorListener]
+ -[PLEnergyIssuesService resetMonitoring]
+ -[PLEnergyIssuesService screenIsOn]
+ -[PLEnergyIssuesService setCurrentPPBR:]
+ -[PLEnergyIssuesService setCurrentSDPP:]
+ -[PLEnergyIssuesService setCurrentmldF:]
+ -[PLEnergyIssuesService setDebugNotification:]
+ -[PLEnergyIssuesService setDisplayOffNotification:]
+ -[PLEnergyIssuesService setDisplayOnNotification:]
+ -[PLEnergyIssuesService setDuration:]
+ -[PLEnergyIssuesService setHpdConfig:]
+ -[PLEnergyIssuesService setIntervalStartDate:]
+ -[PLEnergyIssuesService setLastCycleSample:]
+ -[PLEnergyIssuesService setLastSDPPCycleSample:]
+ -[PLEnergyIssuesService setMonotonicCooldownDate:]
+ -[PLEnergyIssuesService setNotificationQueue:]
+ -[PLEnergyIssuesService setNotifyToken:]
+ -[PLEnergyIssuesService setPoppedUp:]
+ -[PLEnergyIssuesService setPowerMonitorListener:]
+ -[PLEnergyIssuesService setScreenIsOn:]
+ -[PLEnergyIssuesService setStateTracker:]
+ -[PLEnergyIssuesService setSysdiagnoseNotification:]
+ -[PLEnergyIssuesService setThermalMonitorListener:]
+ -[PLEnergyIssuesService setThrottleDisplayed:]
+ -[PLEnergyIssuesService setWakeNotification:]
+ -[PLEnergyIssuesService shouldPopUpWithStartDate:withEntryDate:]
+ -[PLEnergyIssuesService showNotificationWithDate:andAttachments:]
+ -[PLEnergyIssuesService startTrace]
+ -[PLEnergyIssuesService stateTracker]
+ -[PLEnergyIssuesService sysdiagnoseNotification]
+ -[PLEnergyIssuesService thermalMonitorListener]
+ -[PLEnergyIssuesService throttleDisplayed]
+ -[PLEnergyIssuesService updateIndicator:]
+ -[PLEnergyIssuesService wakeNotification]
+ GCC_except_table30
+ _CFUserNotificationCreate
+ _CFUserNotificationReceiveResponse
+ _OBJC_CLASS_$_NSMutableString
+ _OBJC_CLASS_$_PTTraceConfig
+ _OBJC_CLASS_$_PTTraceSession
+ _OBJC_IVAR_$_PLEnergyIssuesService._currentPPBR
+ _OBJC_IVAR_$_PLEnergyIssuesService._currentSDPP
+ _OBJC_IVAR_$_PLEnergyIssuesService._currentmldF
+ _OBJC_IVAR_$_PLEnergyIssuesService._debugNotification
+ _OBJC_IVAR_$_PLEnergyIssuesService._displayOffNotification
+ _OBJC_IVAR_$_PLEnergyIssuesService._displayOnNotification
+ _OBJC_IVAR_$_PLEnergyIssuesService._duration
+ _OBJC_IVAR_$_PLEnergyIssuesService._hpdConfig
+ _OBJC_IVAR_$_PLEnergyIssuesService._intervalStartDate
+ _OBJC_IVAR_$_PLEnergyIssuesService._lastCycleSample
+ _OBJC_IVAR_$_PLEnergyIssuesService._lastSDPPCycleSample
+ _OBJC_IVAR_$_PLEnergyIssuesService._monotonicCooldownDate
+ _OBJC_IVAR_$_PLEnergyIssuesService._notificationQueue
+ _OBJC_IVAR_$_PLEnergyIssuesService._notifyToken
+ _OBJC_IVAR_$_PLEnergyIssuesService._poppedUp
+ _OBJC_IVAR_$_PLEnergyIssuesService._powerMonitorListener
+ _OBJC_IVAR_$_PLEnergyIssuesService._screenIsOn
+ _OBJC_IVAR_$_PLEnergyIssuesService._stateTracker
+ _OBJC_IVAR_$_PLEnergyIssuesService._sysdiagnoseNotification
+ _OBJC_IVAR_$_PLEnergyIssuesService._thermalMonitorListener
+ _OBJC_IVAR_$_PLEnergyIssuesService._throttleDisplayed
+ _OBJC_IVAR_$_PLEnergyIssuesService._wakeNotification
+ _PLLogEnergyIssuesService
+ _PLLogEnergyIssuesService.__logObj
+ _PLLogEnergyIssuesService.onceToken
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_PTTraceSessionDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_PTTraceSessionDelegate
+ __OBJC_$_PROTOCOL_REFS_PTTraceSessionDelegate
+ __OBJC_CLASS_PROTOCOLS_$_PLEnergyIssuesService
+ __OBJC_LABEL_PROTOCOL_$_PTTraceSessionDelegate
+ __OBJC_PROTOCOL_$_PTTraceSessionDelegate
+ ___53-[PLEnergyIssuesService initializeHighPowerDetection]_block_invoke
+ ___62-[PLEnergyIssuesService openDiagnosticsAtDate:andAttachments:]_block_invoke
+ ___65-[PLEnergyIssuesService showNotificationWithDate:andAttachments:]_block_invoke
+ ___PLLogEnergyIssuesService_block_invoke
+ ___block_descriptor_32_e34_v24?0"NSDictionary"8"NSError"16l
+ ___block_descriptor_48_e8_32s40r_e35_v32?0"NSString"8"NSString"16^B24l
+ _kCFUserNotificationAlertHeaderKey
+ _kCFUserNotificationAlertMessageKey
+ _kCFUserNotificationAlternateButtonTitleKey
+ _kCFUserNotificationDefaultButtonTitleKey
+ _kPLDefaultForceHighPowerDetector
+ _kPLDefaultHighPowerOncePerBuild
+ _kPLEnergyIssuesServiceEventForwardHighPowerDetection
+ _kPLHighPowerNotification
+ _kPLIntervalStart
+ _kPLSysdiagnoseStartNotification
+ _kPLSystemPower
+ _kPLThermalCapacity
CStrings:
+ "CycleCountDiff"
+ "DeleteOnDetach"
+ "Dismiss"
+ "EnergyIssuesService"
+ "ForceHighPowerDetector"
+ "HighPowerDetection"
+ "HighPowerDetectorBuild"
+ "HighPowerDetectorDuration"
+ "IntervalStart"
+ "Missing configuration"
+ "Open Tap-to-Radar"
+ "PowerDetection: Automated Device Group %@"
+ "PowerDetection: CONFIG PERFORMANCE TRACE"
+ "PowerDetection: Cooling down for %.2f seconds"
+ "PowerDetection: Encountered error %@"
+ "PowerDetection: Error, invalid fan value"
+ "PowerDetection: Error, missing or invalid Power metrics"
+ "PowerDetection: Error, missing thermal metric"
+ "PowerDetection: Exit High power region"
+ "PowerDetection: FINISHED PERFORMANCE TRACE url=%@ token=%@ error=%@ start=%@ iStart=%@"
+ "PowerDetection: Failed to gather trace %@"
+ "PowerDetection: Failed to gather trace stop %@"
+ "PowerDetection: Failed to initialize token for %s"
+ "PowerDetection: High power detection disabled"
+ "PowerDetection: Ignore, no TTR"
+ "PowerDetection: Invalid configuration"
+ "PowerDetection: Invalid configuration for trace"
+ "PowerDetection: Invalid cycleCountDiff, reset logic"
+ "PowerDetection: Invalid power value, reset logic"
+ "PowerDetection: Invalid session"
+ "PowerDetection: Opened TTR"
+ "PowerDetection: Opening TTR"
+ "PowerDetection: POP UP"
+ "PowerDetection: Performance Trace started"
+ "PowerDetection: Power value: %@"
+ "PowerDetection: START PERFORMANCE TRACE %@"
+ "PowerDetection: SUCCEESSFUL TRACE %@"
+ "PowerDetection: We haven't exited the cooldown period yet"
+ "PowerDetection: adg check fail"
+ "PowerDetection: already popped up"
+ "PowerDetection: already popped up this build"
+ "PowerDetection: begin high power interval"
+ "PowerDetection: calculated thermal capacity %@"
+ "PowerDetection: checking freeze with display=%d"
+ "PowerDetection: created TTR pop up"
+ "PowerDetection: exit Date %@"
+ "PowerDetection: failed to post %s"
+ "PowerDetection: failed to update %s to %llu (ret=%u)"
+ "PowerDetection: feature flag check fail"
+ "PowerDetection: force notification to be shown"
+ "PowerDetection: forcing allow behavior"
+ "PowerDetection: frozen- ignoring power entry"
+ "PowerDetection: frozen- ignoring thermal entry"
+ "PowerDetection: internal build check fail"
+ "PowerDetection: interval trigger duration %f"
+ "PowerDetection: reset logic"
+ "PowerDetection: resetting exit cooldown"
+ "PowerDetection: resetting logic on Display Off"
+ "PowerDetection: resetting logic on Display On"
+ "PowerDetection: resetting logic on Wake"
+ "PowerDetection: resetting on init"
+ "PowerDetection: responseFlags %lu"
+ "PowerDetection: screen is off, we're always frozen"
+ "PowerDetection: setting screen is on to no"
+ "PowerDetection: setting screen is on to yes"
+ "PowerDetection: start interval Date %@"
+ "PowerDetection: thermal metric:%@"
+ "PowerDetection: time since interval start %f"
+ "PowerDetection: timeDeltaInSeconds: %@"
+ "PowerDetection: updated %s to %llu"
+ "PowerDetection: urlString: %@"
+ "PowerDetection:Tap to Radar"
+ "PowerEntryNotification"
+ "SFBSIconSystemName"
+ "SFBSPresentationStyle"
+ "ThermalCapacity"
+ "ThermalEntryNotification"
+ "TimestampEnd"
+ "bolt.fill"
+ "closing interval due to reset"
+ "com.apple.highPowerNotifications"
+ "com.apple.highpower.force"
+ "com.apple.power.highPowerIndicator"
+ "com.apple.sysdiagnose.sysdiagnoseStarted"
+ "failed to create TTR pop up %d"
+ "high_power_detector"
+ "invalid configuration"
+ "v32@?0@\"NSString\"8@\"NSString\"16^B24"
```
