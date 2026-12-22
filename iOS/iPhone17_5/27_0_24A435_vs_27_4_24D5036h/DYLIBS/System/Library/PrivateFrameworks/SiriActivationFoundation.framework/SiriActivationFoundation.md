## SiriActivationFoundation

> `/System/Library/PrivateFrameworks/SiriActivationFoundation.framework/SiriActivationFoundation`

```diff

-3600.55.37.11.4
-  __TEXT.__text: 0x3aec8
-  __TEXT.__objc_methlist: 0x2834
+3615.1.2.0.0
+  __TEXT.__text: 0x3b5b4
+  __TEXT.__objc_methlist: 0x2934
   __TEXT.__const: 0x205c
-  __TEXT.__cstring: 0x450b
+  __TEXT.__cstring: 0x475b
   __TEXT.__oslogstring: 0xb8a
   __TEXT.__constg_swiftt: 0xc58
   __TEXT.__swift5_typeref: 0x1616

   __TEXT.__swift_as_cont: 0xfc
   __TEXT.__swift5_protos: 0x2c
   __TEXT.__swift5_mpenum: 0x24
-  __TEXT.__unwind_info: 0x11f0
+  __TEXT.__unwind_info: 0x1200
   __TEXT.__eh_frame: 0x16d0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x8a8
+  __DATA_CONST.__const: 0x8b8
   __DATA_CONST.__objc_classlist: 0x1b0
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x130
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1100
+  __DATA_CONST.__objc_selrefs: 0x1160
   __DATA_CONST.__objc_protorefs: 0x68
   __DATA_CONST.__objc_superrefs: 0x128
   __DATA_CONST.__objc_arraydata: 0x560
   __DATA_CONST.__got: 0x3e8
   __AUTH_CONST.__const: 0x2c08
-  __AUTH_CONST.__cfstring: 0x3bc0
-  __AUTH_CONST.__objc_const: 0x5a70
+  __AUTH_CONST.__cfstring: 0x3d40
+  __AUTH_CONST.__objc_const: 0x5c48
   __AUTH_CONST.__objc_intobj: 0x810
   __AUTH_CONST.__objc_dictobj: 0xf0
-  __AUTH_CONST.__auth_got: 0x950
+  __AUTH_CONST.__auth_got: 0x958
   __AUTH.__objc_data: 0x1f8
   __AUTH.__data: 0x138
-  __DATA.__objc_ivar: 0x360
-  __DATA.__data: 0xe70
+  __DATA.__objc_ivar: 0x384
+  __DATA.__data: 0xe60
   __DATA.__bss: 0x1220
   __DATA_DIRTY.__objc_data: 0xfa0
-  __DATA_DIRTY.__data: 0xda0
+  __DATA_DIRTY.__data: 0xde0
   __DATA_DIRTY.__common: 0x60
   __DATA_DIRTY.__bss: 0x300
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: F8042F55-8FB0-36AA-9762-67CC411D39D9
-  Functions: 1908
-  Symbols:   2090
-  CStrings:  606
+  UUID: EFDAD68E-B452-35BD-978D-014DE76C6AC3
+  Functions: 1929
+  Symbols:   2120
+  CStrings:  618
 
Symbols:
+ -[SAFRequestOptions carOwnsCommunication]
+ -[SAFRequestOptions isOdeonProxyVoiceTrigger]
+ -[SAFRequestOptions setCarOwnsCommunication:]
+ -[SAFRequestOptions setIsOdeonProxyVoiceTrigger:]
+ -[SAFRequestOptions setTriggerDuration:]
+ -[SAFRequestOptions setTriggeredPhrase:]
+ -[SAFRequestOptions setTwoShotFeedbackDelay:]
+ -[SAFRequestOptions triggerDuration]
+ -[SAFRequestOptions triggeredPhrase]
+ -[SAFRequestOptions twoShotFeedbackDelay]
+ -[SAFTVLongPressButtonContext copyWithZone:]
+ -[SAFTVLongPressButtonContext isOdeonProxyVoiceTrigger]
+ -[SAFTVLongPressButtonContext setIsOdeonProxyVoiceTrigger:]
+ -[SAFTVLongPressButtonContext setTriggerDuration:]
+ -[SAFTVLongPressButtonContext setTriggeredPhrase:]
+ -[SAFTVLongPressButtonContext setTwoShotFeedbackDelay:]
+ -[SAFTVLongPressButtonContext triggerDuration]
+ -[SAFTVLongPressButtonContext triggeredPhrase]
+ -[SAFTVLongPressButtonContext twoShotFeedbackDelay]
+ _AFIsATVOnly
+ _OBJC_IVAR_$_SAFRequestOptions._carOwnsCommunication
+ _OBJC_IVAR_$_SAFRequestOptions._isOdeonProxyVoiceTrigger
+ _OBJC_IVAR_$_SAFRequestOptions._triggerDuration
+ _OBJC_IVAR_$_SAFRequestOptions._triggeredPhrase
+ _OBJC_IVAR_$_SAFRequestOptions._twoShotFeedbackDelay
+ _OBJC_IVAR_$_SAFTVLongPressButtonContext._isOdeonProxyVoiceTrigger
+ _OBJC_IVAR_$_SAFTVLongPressButtonContext._triggerDuration
+ _OBJC_IVAR_$_SAFTVLongPressButtonContext._triggeredPhrase
+ _OBJC_IVAR_$_SAFTVLongPressButtonContext._twoShotFeedbackDelay
+ __PROPERTIES_SAFSiriUnavailabilityStatus
CStrings:
+ ";is(speech=%i; textInput=%i;stark=%i;CPconnected=%i;dnd=%i;rightHandDrive=%i;isForBluetoothCar=%i);carDNDStatus=%@;remotePresentationBringUp=%i;supportsCarPlayVehicleData=%i;carOwnsMainAudio=%i;carOwnsCommunication=%i"
+ ";isOdeonProxyVoiceTrigger=%i;triggerDuration=%.3f;twoShotFeedbackDelay=%.3f;triggeredPhrase=%@"
+ "<SiriTVLongPressButtonContext contextOverride:%@ buttonDownTimestamp:%@,activeDeviceBluetoothIdentifier:%@,remoteType:%@,isListening:%d,isSourcePTTEligible:%d,isOdeonProxyVoiceTrigger:%d,triggerDuration:%f,twoShotFeedbackDelay:%f,triggeredPhrase:%@>"
+ "SAFPresentationActivationCancelReasonSiriNotReady"
+ "SAFRequestOptionsCarOwnsCommunicationCodingKey"
+ "SAFRequestOptionsIsOdeonProxyVoiceTriggerCodingKey"
+ "SAFRequestOptionsTriggerDurationCodingKey"
+ "SAFRequestOptionsTriggeredPhraseCodingKey"
+ "SAFRequestOptionsTwoShotFeedbackDelayCodingKey"
+ "SAFTVRemoteTypeSiriRemote2026"
+ "isOdeonProxyVoiceTrigger"
+ "triggerDuration"
+ "triggeredPhrase"
+ "twoShotFeedbackDelay"
- ";is(speech=%i; textInput=%i;stark=%i;CPconnected=%i;dnd=%i;rightHandDrive=%i;isForBluetoothCar=%i);carDNDStatus=%@;remotePresentationBringUp=%i;supportsCarPlayVehicleData=%i;carOwnsMainAudio=%i"
- "<SiriTVLongPressButtonContext contextOverride:%@ buttonDownTimestamp:%@,activeDeviceBluetoothIdentifier:%@,remoteType:%@,isListening:%d,isSourcePTTEligible:%d>"
```
