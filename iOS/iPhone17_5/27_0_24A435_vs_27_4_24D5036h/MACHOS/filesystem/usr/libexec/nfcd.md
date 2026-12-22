## nfcd

> `/usr/libexec/nfcd`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__data`

```diff

-370.42.1.0.0
-  __TEXT.__text: 0x1edfa8
-  __TEXT.__auth_stubs: 0x1920
+373.2.1.0.0
+  __TEXT.__text: 0x1ee66c
+  __TEXT.__auth_stubs: 0x1940
   __TEXT.__delay_stubs: 0x540
-  __TEXT.__delay_helper: 0x1878
-  __TEXT.__objc_stubs: 0xe3c0
-  __TEXT.__objc_methlist: 0x9f4c
-  __TEXT.__const: 0x144c
-  __TEXT.__cstring: 0x23238
-  __TEXT.__oslogstring: 0x20c81
-  __TEXT.__objc_classname: 0x1d83
-  __TEXT.__objc_methname: 0x15f91
-  __TEXT.__objc_methtype: 0x4e81
-  __TEXT.__unwind_info: 0x2cf8
-  __DATA_CONST.__const: 0x9ae0
-  __DATA_CONST.__cfstring: 0x11920
-  __DATA_CONST.__objc_classlist: 0x658
+  __TEXT.__delay_helper: 0x1760
+  __TEXT.__objc_stubs: 0xe3a0
+  __TEXT.__objc_methlist: 0xa014
+  __TEXT.__const: 0x143c
+  __TEXT.__cstring: 0x23143
+  __TEXT.__oslogstring: 0x20c95
+  __TEXT.__objc_classname: 0x1d9b
+  __TEXT.__objc_methname: 0x15fb1
+  __TEXT.__objc_methtype: 0x4e60
+  __TEXT.__unwind_info: 0x2d38
+  __DATA_CONST.__const: 0x9b40
+  __DATA_CONST.__cfstring: 0x11820
+  __DATA_CONST.__objc_classlist: 0x660
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x390
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x1d8
-  __DATA_CONST.__objc_superrefs: 0x488
-  __DATA_CONST.__objc_intobj: 0x7db8
+  __DATA_CONST.__objc_superrefs: 0x490
+  __DATA_CONST.__objc_intobj: 0x7de8
   __DATA_CONST.__objc_arraydata: 0x1ea0
   __DATA_CONST.__objc_dictobj: 0x1090
   __DATA_CONST.__objc_arrayobj: 0x378
-  __DATA_CONST.__auth_got: 0xd40
-  __DATA_CONST.__got: 0xa18
+  __DATA_CONST.__auth_got: 0xd50
+  __DATA_CONST.__got: 0x9e8
   __DATA_CONST.__auth_ptr: 0x18
-  __DATA.__objc_const: 0x15238
-  __DATA.__objc_selrefs: 0x4cf8
-  __DATA.__objc_ivar: 0x1180
-  __DATA.__objc_data: 0x3f70
+  __DATA.__objc_const: 0x15370
+  __DATA.__objc_selrefs: 0x4d00
+  __DATA.__objc_ivar: 0x1194
+  __DATA.__objc_data: 0x3fc0
   __DATA.__data: 0x2ba0
-  __DATA.__bss: 0x2d0
+  __DATA.__bss: 0x2e0
   __DATA.__common: 0x18
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreMotion.framework/CoreMotion

   - /usr/lib/libTelephonyBasebandDynamic.dylib
   - /usr/lib/libnfshared.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: C78947F3-C584-3CCC-915B-1DE944C35B9D
-  Functions: 4334
-  Symbols:   686
-  CStrings:  11583
+  UUID: 1A1E3F41-99A8-344C-B547-885C83027279
+  Functions: 4354
+  Symbols:   684
+  CStrings:  11579
 
Symbols:
+ _NFProductSupportsBackgroundTagRead
+ _NFUseUnrestrictedThermalMonitor
+ _OBJC_CLASS_$_NFAutoBugCapture
- _kSymptomDiagnosticKeyPayloadPath
- _kSymptomDiagnosticReplyRateLimitExpiresIn
- _kSymptomDiagnosticReplyReason
- _kSymptomDiagnosticReplyReasonString
- _kSymptomDiagnosticReplySuccess
CStrings:
+ "%@/Library/Logs/nfcd_lpcd_false-detect-v2.plist"
+ "%{public}s:%i Dropping express capable field notification: expActive=%{public}d, sessionRequestedDrop=%{public}d, expDelayOrPaused=%{public}d"
+ "%{public}s:%i Queue error %{public}@"
+ "%{public}s:%i Session requires reader mode"
+ "%{public}s:%i Thermal pressure is moderate but cooloff already running."
+ "%{public}s:%i Touch service 0x%llx ready=%d, anyReady=%d"
+ "%{public}s:%i Touch service 0x%llx stopped, available=%d, ready=%d"
+ "%{public}s:%i Touch service not available"
+ "%{public}s:%i Using unrestricted mechanism"
+ "%{public}s:%i eUICC OS reset."
+ "-[NFSMCInterface open]"
+ "-[NFSMCInterface setReaderModeActive:]"
+ "-[NFSMCInterface updateSMC]"
+ "-[NFTouchSensorMonitor _setRemovalHandlerForService:]_block_invoke"
+ "-[NFTouchSensorMonitor _updateReady:forService:]"
+ "-[NFUnrestrictedReaderRestrictor initWithThermalMonitor:delegate:]"
+ "-[_NFHardwareManager(SessionQueue) queueSession:errorHandler:]_block_invoke"
+ "@\"NFSMCInterface\""
+ "@56@0:8@16@24@32Q40@48"
+ "LogL1DPC"
+ "NFCD built from (B&I) Stockholm_Base-373.2.1"
+ "NFSMCInterface"
+ "NFUnrestrictedReaderRestrictor"
+ "_currentPower"
+ "_currentTemperature"
+ "_serviceReadyStates"
+ "_smcInterface"
+ "_uiVersion"
+ "getSupportedFeatures"
+ "initWithRemoteObject:workQueue:whitelist:serviceType:sessionConfig:"
+ "initWithVersion:"
+ "profileConnectionDidReceiveAllowCloudSyncChangedNotification:userInfo:"
+ "q24@?0@\"NSString\"8@\"NSString\"16"
+ "queueSession:errorHandler:"
+ "removeItemAtPath:error:"
+ "requestSnapshotWithType:subType:subTypeContext:detectedProcess:attachments:preferencesDomain:queue:completion:"
+ "serviceID"
+ "sortUsingComparator:"
+ "supportsBackgroundTagReading"
+ "updateSMC"
+ "v32@?0@8Q16^B24"
+ "\xf0Q\x81"
- "%{public}s:%i ABC Request submitted successfully"
- "%{public}s:%i ABC Request was rejected. Reason Code: %ld"
- "%{public}s:%i ABC is prohibited until %{public}@"
- "%{public}s:%i Dropping express capable field notification"
- "%{public}s:%i Ignoring ABC callback with no error subtype context."
- "%{public}s:%i Ignoring ABC callback with no error subtype."
- "%{public}s:%i Ignoring ABC callback with no error type."
- "%{public}s:%i Invoking TTR for %d 0x%x"
- "%{public}s:%i Requesting Auto Bug Capture!"
- "%{public}s:%i Touch service stopped"
- "-[NFBugCapture _checkRateLimitForType:subType:]"
- "-[NFBugCapture _sync_requestAutoBugCapture:subType:subTypeContext:attachments:completion:]"
- "-[NFBugCapture _sync_requestAutoBugCapture:subType:subTypeContext:attachments:completion:]_block_invoke"
- "-[NFBugCapture _sync_requestAutoBugCapture:subType:subTypeContext:attachments:completion:]_block_invoke_3"
- "-[NFTemperatureReporter open]"
- "-[NFTemperatureReporter setReaderModeActive:]"
- "-[NFTemperatureReporter updateTemperature:]"
- "-[_NFSeshatSession maybeTTR:appletResult:]"
- "@\"NFTemperatureReporter\""
- "@80@0:8@16@24@32Q40Q48Q56@64B72B76"
- "Invalid subType"
- "Invalid subTypeContext"
- "Invalid type"
- "NFABCProhibitRequestsUntil"
- "NFC/SE"
- "NFCD built from (B&I) Stockholm_Base-370.42.1"
- "NFTemperatureReporter"
- "Result: %d Applet Result: %d"
- "Seshat Failure!"
- "T:%@_S:%@"
- "Time limited"
- "Unknown reason"
- "_checkRateLimitForType:subType:"
- "_temperatureReporter"
- "descriptionWithLocale:"
- "eUICC OS reset"
- "initWithQueue:"
- "initWithRemoteObject:workQueue:whitelist:serviceType:showSharingUI:coreNFCSessionType:scanText:delayConnectionHandoverRestart:isCNFCDevTestMode:"
- "maybeTTR:appletResult:"
- "queueSession:"
- "setIsDevTestMode:"
- "signatureWithDomain:type:subType:subtypeContext:detectedProcess:triggerThresholdValues:"
- "snapshotWithSignature:delay:events:payload:actions:reply:"
- "updateTemperature:"
- "v24@0:8I16S20"
- "\xf0Qa"
```
