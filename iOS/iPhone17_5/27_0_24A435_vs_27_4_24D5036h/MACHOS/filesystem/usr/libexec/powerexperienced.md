## powerexperienced

> `/usr/libexec/powerexperienced`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA.__objc_data`

```diff

-176.0.0.0.0
-  __TEXT.__text: 0x1c2cc
-  __TEXT.__auth_stubs: 0x730
-  __TEXT.__objc_stubs: 0x3ca0
-  __TEXT.__objc_methlist: 0x25c4
+182.80.2.0.0
+  __TEXT.__text: 0x1d8dc
+  __TEXT.__auth_stubs: 0x720
+  __TEXT.__objc_stubs: 0x4020
+  __TEXT.__objc_methlist: 0x2744
   __TEXT.__const: 0x158
-  __TEXT.__cstring: 0x13e4
-  __TEXT.__objc_methname: 0x4508
-  __TEXT.__oslogstring: 0x3455
-  __TEXT.__objc_classname: 0x442
-  __TEXT.__objc_methtype: 0x8eb
-  __TEXT.__gcc_except_tab: 0x5c
-  __TEXT.__dlopen_cstrs: 0x8d
-  __TEXT.__unwind_info: 0x7d0
-  __DATA_CONST.__const: 0x940
-  __DATA_CONST.__cfstring: 0x1400
+  __TEXT.__cstring: 0x1524
+  __TEXT.__objc_methname: 0x48ad
+  __TEXT.__oslogstring: 0x37a4
+  __TEXT.__objc_classname: 0x45e
+  __TEXT.__objc_methtype: 0x954
+  __TEXT.__gcc_except_tab: 0x74
+  __TEXT.__dlopen_cstrs: 0xb0
+  __TEXT.__unwind_info: 0x810
+  __DATA_CONST.__const: 0x9b0
+  __DATA_CONST.__cfstring: 0x15e0
   __DATA_CONST.__objc_classlist: 0xf0
-  __DATA_CONST.__objc_protolist: 0x88
+  __DATA_CONST.__objc_protolist: 0x90
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x48
   __DATA_CONST.__objc_superrefs: 0xe0
   __DATA_CONST.__objc_intobj: 0x108
   __DATA_CONST.__objc_floatobj: 0x10
-  __DATA_CONST.__auth_got: 0x3a8
+  __DATA_CONST.__auth_got: 0x3a0
   __DATA_CONST.__got: 0x1a0
-  __DATA.__objc_const: 0x5a40
-  __DATA.__objc_selrefs: 0x1260
-  __DATA.__objc_ivar: 0x290
+  __DATA.__objc_const: 0x5c18
+  __DATA.__objc_selrefs: 0x1348
+  __DATA.__objc_ivar: 0x2b4
   __DATA.__objc_data: 0x960
-  __DATA.__data: 0x660
-  __DATA.__bss: 0x290
+  __DATA.__data: 0x6c0
+  __DATA.__bss: 0x2a8
   __DATA.__common: 0x80
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreMotion.framework/CoreMotion

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: CACB18A6-FF32-3D01-B3B9-8B490854267D
-  Functions: 889
-  Symbols:   178
-  CStrings:  1502
+  UUID: 218AC63D-16E4-37EE-A759-E12A96969677
+  Functions: 925
+  Symbols:   177
+  CStrings:  1587
 
Symbols:
+ _objc_retainAutorelease
- _dlopen_preflight
- _objc_retain_x9
CStrings:
+ "@\"BIThermalPredictionClient\""
+ "@\"PowerUISmartChargeClient\""
+ "AssertionTimeout"
+ "AssistantMode changing from %@ to %@ (siriRemoteSession=%d, siriLocalSession=%d, assistantUI=%d, nanoSiriX=%d)"
+ "BIThermalPredictionClient"
+ "BIThermalPredictionDelegate"
+ "Battery %d reached charge limit %d, TLC mitigation is ignored"
+ "BatteryIntelligence unavailable; TLC predicted package power limits are off"
+ "Charging, not in use and TLC engaged"
+ "Charging, not in use and TLC predicted"
+ "HardwarePlatform"
+ "HomeAcc"
+ "HomeAccessory"
+ "Listening for TLC predictions"
+ "MCL limit changed to %d"
+ "NanoSiriX"
+ "Overriding InBoxUpdateMode Assertion with defaults timeout value %ld"
+ "PowerUISmartChargeClient"
+ "Q20@0:8i16"
+ "Q24@0:8Q16"
+ "Resetting TLC Mitigation Background and Utility Power Budgets"
+ "RestrictedPerfModeEntryDelay"
+ "Seeding TLC prediction"
+ "Setting TLC Mitigation Background and Utility Power Budgets %.2f and %.2f"
+ "T@\"BIThermalPredictionClient\",&,N,V_predictionClient"
+ "T@\"PowerUISmartChargeClient\",&,N,V_smartChargeClient"
+ "TB,V_tlcEnabled"
+ "TB,V_tlcPredicted"
+ "TLC prediction changed to %d"
+ "TLC prediction error %@"
+ "TLC prediction update willHitTLC=%d"
+ "TLC seed prediction failed: %@"
+ "TLC seed prediction willHitTLC=%d"
+ "TLCMitigationHighSOC"
+ "TLCMitigationHighSOCPackagePowerTarget"
+ "TLCMitigationLowSOC"
+ "TLCMitigationLowSOCPackagePowerTarget"
+ "TLCMitigationSOCThreshold"
+ "TLCMitigationsEnabled"
+ "TQ,V_tlcHighSOCPowerOption"
+ "TQ,V_tlcLowSOCPowerOption"
+ "Tf,V_tlcBgPowerTarget"
+ "Tf,V_tlcUtilityPowerTarget"
+ "Ti,V_mclLimit"
+ "Ti,V_tlcSOCThreshold"
+ "Trial: Setting TrialID: %lld with CLPC"
+ "Trial: TLC Mitigation High SOC Package Power Target = %lld"
+ "Trial: TLC Mitigation Low SOC Package Power Target = %lld"
+ "Trial: TLC Mitigation SOC Threshold = %lld"
+ "Trial: TLC Mitigations Enabled = %d"
+ "Trial:Error setting clpc trial value %@"
+ "Trial:No trial value for TLC Mitigation High SOC Package Power Target"
+ "Trial:No trial value for TLC Mitigation Low SOC Package Power Target"
+ "Trial:No trial value for TLC Mitigation SOC Threshold"
+ "Trial:No trial value for TLC Mitigations Enabled"
+ "_mclLimit"
+ "_predictionClient"
+ "_smartChargeClient"
+ "_tlcBgPowerTarget"
+ "_tlcEnabled"
+ "_tlcHighSOCPowerOption"
+ "_tlcLowSOCPowerOption"
+ "_tlcPredicted"
+ "_tlcSOCThreshold"
+ "_tlcUtilityPowerTarget"
+ "assertionTimeout"
+ "c\"s"
+ "chargeLimit"
+ "com.apple.powerexperienced.inboxupdatemode"
+ "com.apple.powerexperienced.tlcPredictionSeed"
+ "didUpdateTLCPrediction:error:"
+ "evaluatePowerMode: %@: %d display %d, carPlaySession %d, nFCSession %d, audioSession %d, sleepInProgress %d, wakeInProgress %d, onenessSession %d, siriAudio %d, siriRemoteSession %d, siriLocalSession %d, assistantUI %d, nanoSiriX %d, fitnessIntelligence %d, dataMigrationInProgress %d, dischargeInProgress %d, usbDeviceMode %d, pluggedIn %d (allowOnCharger: %d)"
+ "getMCLLimitWithHandler:"
+ "initWithClientName:"
+ "isTLCEngaged"
+ "isTLCPredictedOrTLCEngaged"
+ "kHardwarePlatformContext"
+ "mclLimit"
+ "predictTLCWithError:"
+ "predictionClient"
+ "resetForTesting"
+ "setMclLimit:"
+ "setPredictionClient:"
+ "setSmartChargeClient:"
+ "setTlcBgPowerTarget:"
+ "setTlcEnabled:"
+ "setTlcHighSOCPowerOption:"
+ "setTlcLowSOCPowerOption:"
+ "setTlcPredicted:"
+ "setTlcSOCThreshold:"
+ "setTlcUtilityPowerTarget:"
+ "setUpTLCPrediction"
+ "smartChargeClient"
+ "softlink:r:path:/System/Library/PrivateFrameworks/BatteryIntelligence.framework/BatteryIntelligence"
+ "softlink:r:path:/System/Library/PrivateFrameworks/PowerUI.framework/PowerUI"
+ "tlcBgPowerTarget"
+ "tlcEnabled"
+ "tlcHighSOCPowerOption"
+ "tlcLowSOCPowerOption"
+ "tlcMitigationForBatteryLevel:"
+ "tlcPackagePowerOptionForMitigation:"
+ "tlcPredicted"
+ "tlcSOCThreshold"
+ "tlcUtilityPowerTarget"
+ "updateTLCBGUtilityPowerTargets:"
+ "updateTLCPrediction:"
+ "v20@?0C8@\"NSError\"12"
+ "v32@0:8@\"BIThermalPredictionOutput\"16@\"NSError\"24"
+ "waitForPendingEvaluation"
+ "willHitTLC"
- "/AppleInternal/Library/Frameworks/PerformanceControlKitInternal.framework/PerformanceControlKitInternal"
- "@\"<CLPCInternalAccess>\""
- "AssistantMode changing from %@ to %@ (siriRemoteSession=%d, siriLocalSession=%d, assistantUI=%d, siriAudio=%d)"
- "C!R"
- "CLPCInternalInterface"
- "Charging, not in use and TP Light. ChargingTPLight"
- "Error creating CLPC Internal User Client %@"
- "Error setting clpc trial value %@"
- "Initialized internal CLPC Policy Interface"
- "PerformanceControlKitInternal not available"
- "T@\"<CLPCInternalAccess>\",&,V_clpcInternalAccessClient"
- "TB,V_isInternal"
- "Trial:No trial value for CLPC tuning option. Resetting to default"
- "Updating CLPCInternal client RPC buffer size to 16k"
- "_clpcInternalAccessClient"
- "_isInternal"
- "clpcInternalAccessClient"
- "evaluatePowerMode: %@: %d display %d, carPlaySession %d, nFCSession %d, audioSession %d, sleepInProgress %d, wakeInProgress %d, onenessSession %d, siriAudio %d, siriRemoteSession %d, siriLocalSession %d, assistantUI %d, fitnessIntelligence %d, dataMigrationInProgress %d, dischargeInProgress %d, usbDeviceMode %d, pluggedIn %d (allowOnCharger: %d)"
- "isChargingTPLite"
- "isInternal"
- "numberWithUnsignedInt:"
- "setClpcInternalAccessClient:"
- "setIsInternal:"
- "setRPCBufferSize:"
- "softlink:o:path:/System/Library/../../AppleInternal/Library/Frameworks/PerformanceControlKitInternal.framework/PerformanceControlKitInternal"
```
