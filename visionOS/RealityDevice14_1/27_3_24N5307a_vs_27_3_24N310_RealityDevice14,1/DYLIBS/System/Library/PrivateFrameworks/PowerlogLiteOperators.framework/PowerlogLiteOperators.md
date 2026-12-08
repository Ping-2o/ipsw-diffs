## PowerlogLiteOperators

> `/System/Library/PrivateFrameworks/PowerlogLiteOperators.framework/PowerlogLiteOperators`

```diff

 3486.60.47.0.0
-  __TEXT.__text: 0x4f8760
-  __TEXT.__objc_methlist: 0x2ebcc
+  __TEXT.__text: 0x4fbc54
+  __TEXT.__objc_methlist: 0x2eecc
   __TEXT.__const: 0x2da0
   __TEXT.__swift5_typeref: 0x710
   __TEXT.__constg_swiftt: 0x544

   __TEXT.__swift5_types: 0x54
   __TEXT.__swift5_assocty: 0x30
   __TEXT.__swift5_builtin: 0x3c
-  __TEXT.__cstring: 0x5e4c4
+  __TEXT.__cstring: 0x5e667
   __TEXT.__swift5_capture: 0x73c
   __TEXT.__swift5_protos: 0xc
   __TEXT.__swift_as_entry: 0x64
   __TEXT.__swift_as_ret: 0x6c
   __TEXT.__swift_as_cont: 0xd0
-  __TEXT.__oslogstring: 0x141ad
+  __TEXT.__oslogstring: 0x14bee
   __TEXT.__swift5_mpenum: 0x10
-  __TEXT.__gcc_except_tab: 0x24f4
+  __TEXT.__gcc_except_tab: 0x251c
   __TEXT.__ustring: 0x22
-  __TEXT.__unwind_info: 0x8068
+  __TEXT.__unwind_info: 0x80d0
   __TEXT.__eh_frame: 0x16d8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x78b0
+  __DATA_CONST.__const: 0x7910
   __DATA_CONST.__objc_classlist: 0xa60
   __DATA_CONST.__objc_nlclslist: 0x270
   __DATA_CONST.__objc_catlist: 0x8
-  __DATA_CONST.__objc_protolist: 0x88
+  __DATA_CONST.__objc_protolist: 0x90
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x14428
+  __DATA_CONST.__objc_selrefs: 0x14600
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0xb40
   __DATA_CONST.__objc_arraydata: 0x16a58
-  __DATA_CONST.__got: 0x19f8
-  __AUTH_CONST.__const: 0x4b98
-  __AUTH_CONST.__cfstring: 0x74da0
-  __AUTH_CONST.__objc_const: 0x37b20
+  __DATA_CONST.__got: 0x1a38
+  __AUTH_CONST.__const: 0x4c28
+  __AUTH_CONST.__cfstring: 0x75020
+  __AUTH_CONST.__objc_const: 0x37fc8
   __AUTH_CONST.__weak_auth_got: 0x18
-  __AUTH_CONST.__objc_intobj: 0x6d08
+  __AUTH_CONST.__objc_intobj: 0x6d20
   __AUTH_CONST.__objc_dictobj: 0x4dd0
   __AUTH_CONST.__objc_arrayobj: 0x3090
-  __AUTH_CONST.__objc_doubleobj: 0x12e0
-  __AUTH_CONST.__auth_got: 0x1920
+  __AUTH_CONST.__objc_doubleobj: 0x12f0
+  __AUTH_CONST.__auth_got: 0x1930
   __AUTH.__objc_data: 0x2c10
   __AUTH.__data: 0x668
-  __DATA.__objc_ivar: 0x1f44
-  __DATA.__data: 0xfd8
+  __DATA.__objc_ivar: 0x1f68
+  __DATA.__data: 0x1038
   __DATA.__common: 0x1f8
   __DATA.__bss: 0x26f0
-  __DATA_DIRTY.__objc_ivar: 0x12c8
+  __DATA_DIRTY.__objc_ivar: 0x12fc
   __DATA_DIRTY.__objc_data: 0x3e68
   __DATA_DIRTY.__data: 0x728
-  __DATA_DIRTY.__bss: 0x4678
+  __DATA_DIRTY.__bss: 0x4688
   __DATA_DIRTY.__common: 0xb4
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CloudKit.framework/CloudKit

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  Functions: 19617
-  Symbols:   25472
-  CStrings:  19216
+  Functions: 19690
+  Symbols:   25572
+  CStrings:  19304
 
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
+ GCC_except_table28
+ _CFUserNotificationCreate
+ _CFUserNotificationReceiveResponse
+ _OBJC_CLASS_$_PTTraceConfig
+ _OBJC_CLASS_$_PTTraceSession
+ _OBJC_IVAR_$_PLEnergyIssuesService._currentPPBR
+ _OBJC_IVAR_$_PLEnergyIssuesService._currentSDPP
+ _OBJC_IVAR_$_PLEnergyIssuesService._currentmldF
+ _OBJC_IVAR_$_PLEnergyIssuesService._duration
+ _OBJC_IVAR_$_PLEnergyIssuesService._lastCycleSample
+ _OBJC_IVAR_$_PLEnergyIssuesService._lastSDPPCycleSample
+ _OBJC_IVAR_$_PLEnergyIssuesService._poppedUp
+ _OBJC_IVAR_$_PLEnergyIssuesService._screenIsOn
+ _OBJC_IVAR_$_PLEnergyIssuesService._throttleDisplayed
+ _PLLogEnergyIssuesService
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
+ _kPLHPDConfigPath
+ _kPLHighPowerNotification
+ _kPLIntervalStart
+ _kPLSysdiagnoseStartNotification
+ _kPLSystemPower
+ _kPLThermalCapacity
CStrings:
+ "%@=%@"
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
+ "SFBSIconSystemName"
+ "SFBSPresentationStyle"
+ "ThermalCapacity"
+ "alert"
+ "bolt.fill"
+ "closing interval due to reset"
+ "com.apple.highPowerNotifications"
+ "com.apple.highpower.force"
+ "com.apple.power.highPowerIndicator"
+ "failed to create TTR pop up %d"
+ "header"
+ "high_power_detector"
+ "invalid configuration"
+ "message"
+ "radar"
+ "v32@?0@\"NSString\"8@\"NSString\"16^B24"
```
