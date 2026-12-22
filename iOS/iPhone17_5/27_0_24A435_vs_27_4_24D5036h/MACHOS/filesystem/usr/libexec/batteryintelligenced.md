## batteryintelligenced

> `/usr/libexec/batteryintelligenced`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__gcc_except_tab`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__auth_got`

```diff

-222.0.1.0.0
-  __TEXT.__text: 0x48b40
+238.80.2.0.0
+  __TEXT.__text: 0x480b8
   __TEXT.__auth_stubs: 0xb10
-  __TEXT.__objc_stubs: 0x5460
-  __TEXT.__objc_methlist: 0x3854
-  __TEXT.__cstring: 0x3986
-  __TEXT.__objc_classname: 0x8f6
-  __TEXT.__objc_methname: 0x70ca
-  __TEXT.__objc_methtype: 0x1601
+  __TEXT.__objc_stubs: 0x5740
+  __TEXT.__objc_methlist: 0x36fc
+  __TEXT.__cstring: 0x3a06
+  __TEXT.__objc_classname: 0x803
+  __TEXT.__objc_methname: 0x73e5
+  __TEXT.__objc_methtype: 0x1697
   __TEXT.__const: 0x3f0
-  __TEXT.__oslogstring: 0x8e23
+  __TEXT.__oslogstring: 0x8fdd
   __TEXT.__gcc_except_tab: 0x38c
-  __TEXT.__unwind_info: 0xdb8
-  __DATA_CONST.__const: 0xd40
-  __DATA_CONST.__cfstring: 0x4380
-  __DATA_CONST.__objc_classlist: 0x228
-  __DATA_CONST.__objc_protolist: 0x60
+  __TEXT.__unwind_info: 0xd48
+  __DATA_CONST.__const: 0xd60
+  __DATA_CONST.__cfstring: 0x4460
+  __DATA_CONST.__objc_classlist: 0x1f8
+  __DATA_CONST.__objc_protolist: 0x68
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x28
-  __DATA_CONST.__objc_superrefs: 0x208
-  __DATA_CONST.__objc_arraydata: 0xef8
-  __DATA_CONST.__objc_arrayobj: 0x5e8
-  __DATA_CONST.__objc_intobj: 0xf00
-  __DATA_CONST.__objc_doubleobj: 0xd0
+  __DATA_CONST.__objc_superrefs: 0x1d8
+  __DATA_CONST.__objc_arraydata: 0xde8
+  __DATA_CONST.__objc_arrayobj: 0x558
+  __DATA_CONST.__objc_intobj: 0xf90
+  __DATA_CONST.__objc_doubleobj: 0x120
   __DATA_CONST.__objc_dictobj: 0x50
   __DATA_CONST.__auth_got: 0x598
-  __DATA_CONST.__got: 0x358
+  __DATA_CONST.__got: 0x348
   __DATA_CONST.__auth_ptr: 0x8
-  __DATA.__objc_const: 0x84f0
-  __DATA.__objc_selrefs: 0x1b00
-  __DATA.__objc_ivar: 0x3c8
-  __DATA.__objc_data: 0x1590
-  __DATA.__data: 0x528
-  __DATA.__bss: 0x270
+  __DATA.__objc_const: 0x82b0
+  __DATA.__objc_selrefs: 0x1bd0
+  __DATA.__objc_ivar: 0x3bc
+  __DATA.__objc_data: 0x13b0
+  __DATA.__data: 0x588
+  __DATA.__bss: 0x280
   - /AppleInternal/Library/Frameworks/PerformanceControlKitInternal.framework/PerformanceControlKitInternal
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreML.framework/CoreML

   - /usr/lib/libSMC.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: ABCA3191-40F9-3CCF-BF84-B35DE78C8AE9
-  Functions: 1695
+  UUID: D5F3DA63-A889-3563-82EE-B8F37FD30C0E
+  Functions: 1662
   Symbols:   283
-  CStrings:  2773
+  CStrings:  2819
 
CStrings:
+ "@\"<SMCAccessing>\""
+ "@\"NSData\"28@0:8@\"NSString\"16I24"
+ "@\"NSNumber\"24@0:8@\"NSString\"16"
+ "B24@0:8@\"NSString\"16"
+ "B28@0:8@\"NSString\"16I24"
+ "B28@0:8@\"NSString\"16f24"
+ "BATTERYINTELLIGENCE_TLC"
+ "Could not load battery_analysis_tt80_model_bp4eym645b.mlmodelc in the bundle resource"
+ "Error reading battery virtual temp from ASBM. Returning kInvalidValue %ld"
+ "Lookup table prediction: SOC=%.2f in bucket [%@-%@] threshold=%.2f°C, temp=%.2f°C, willHitTLC=%d, confidence=%.2f"
+ "Lookup table prediction: SOC=%.2f is not covered by any bucket, willHitTLC=0, confidence=%.2f"
+ "ML model not loaded, falling back to the lookup table"
+ "No %@ from trial, using default %.2f°C"
+ "No predictionMethod from trial, using method %ld"
+ "Notifying %lu registered clients of prediction update"
+ "Plugged in at SOC %u, caching a prediction"
+ "SMCAccessing"
+ "Sending TLC update to client: willHitTLC=%d, confidence=%.2f, error=%{public}@"
+ "T@\"<SMCAccessing>\",&,N,V_smcManager"
+ "T@\"NSDictionary\",C,N,V_trialLookupThresholds"
+ "TLCLookupTableThreshold60To64"
+ "TLCLookupTableThreshold65To69"
+ "TLCLookupTableThreshold70To74"
+ "TLCLookupTableThreshold75To79"
+ "TLCLookupTableThreshold80To99"
+ "Tq,N,V_predictionMethod"
+ "Trial %@ of %.2f°C is outside [%.1f, %.1f]°C, using default %.2f°C"
+ "Trial predictionMethod %lld is not a supported method, using method %ld"
+ "Using %@ = %.2f°C from trial"
+ "Using predictionMethod %ld from trial"
+ "_predictionMethod"
+ "_trialLookupThresholds"
+ "batteryChargerData"
+ "battery_analysis_tt80_model_bp4eym645b"
+ "battery_analysis_tt80_model_bp4eym645bInput"
+ "battery_analysis_tt80_model_bp4eym645bOutput"
+ "bp4eym645b"
+ "currentUISOC"
+ "defaultModelVersionForTarget:"
+ "hashTableWithOptions:"
+ "isCurrentlyDrawingUnlimitedPower"
+ "isModelLoaded"
+ "loadLookupThresholds"
+ "loadPredictionMethod"
+ "longValue"
+ "lookupBucketForSOC:"
+ "lookupBuckets"
+ "lookupConfidenceForMargin:"
+ "maxSOC"
+ "maxTempC"
+ "minSOC"
+ "persistentDomainForName:"
+ "predictionMethod"
+ "rawBatteryVirtualTemperatureCentiC"
+ "rawNominalChargeCapacityMah"
+ "removePersistentDomainForName:"
+ "restorePersistedDefaultsForTesting:"
+ "runLookupTableWithInputs:"
+ "runModelPrediction:error:"
+ "setInterface:forSelector:argumentIndex:ofReply:"
+ "setPersistentDomain:forName:"
+ "setPredictionMethod:"
+ "setTrialLookupThresholds:"
+ "snapshotPersistedDefaultsForTesting"
+ "strongToStrongObjectsMapTable"
+ "supportedModelVersionsWithFeatures"
+ "trialFactor"
+ "trialLookupThresholds"
+ "willHitTLC"
- ")"
- "6t6qz674si"
- "BatteryTemperatureReader returning value %@"
- "Could not load battery_analysis_tt80_model_6t6qz674si.mlmodelc in the bundle resource"
- "Could not load battery_analysis_tt80_model_bkwqiw7f79.mlmodelc in the bundle resource"
- "Could not load battery_analysis_tt80_model_xtgs7ejyqa.mlmodelc in the bundle resource"
- "ML model not loaded, cannot run prediction"
- "Unable to get battery properties: %d"
- "Using fallback prediction: willHitTLC=%d, confidence=%.2f, method=Fallback"
- "battery_analysis_tt80_model_6t6qz674si"
- "battery_analysis_tt80_model_6t6qz674siInput"
- "battery_analysis_tt80_model_6t6qz674siOutput"
- "battery_analysis_tt80_model_bkwqiw7f79"
- "battery_analysis_tt80_model_bkwqiw7f79Input"
- "battery_analysis_tt80_model_bkwqiw7f79Output"
- "battery_analysis_tt80_model_xtgs7ejyqa"
- "battery_analysis_tt80_model_xtgs7ejyqaInput"
- "battery_analysis_tt80_model_xtgs7ejyqaOutput"
- "bkwqiw7f79"
- "fallbackPredictionWithInputs:"
- "weakObjectsHashTable"
- "weakToWeakObjectsMapTable"
- "xtgs7ejyqa"
```
