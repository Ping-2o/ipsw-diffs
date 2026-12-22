## CoreSpeechExclave

> `/System/Library/PrivateFrameworks/CoreSpeechExclave.framework/CoreSpeechExclave`

```diff

-3600.70.47.11.1
-  __TEXT.__text: 0x23d50
-  __TEXT.__objc_methlist: 0x440
-  __TEXT.__const: 0x2108
+3615.1.4.0.0
+  __TEXT.__text: 0x244d0
+  __TEXT.__objc_methlist: 0x470
+  __TEXT.__const: 0x2290
   __TEXT.__dlopen_cstrs: 0x66
-  __TEXT.__cstring: 0xbd5
-  __TEXT.__constg_swiftt: 0x970
-  __TEXT.__swift5_typeref: 0x8e2
+  __TEXT.__cstring: 0xc5d
+  __TEXT.__constg_swiftt: 0x9d0
+  __TEXT.__swift5_typeref: 0x942
   __TEXT.__swift5_builtin: 0x8c
-  __TEXT.__swift5_reflstr: 0xa59
-  __TEXT.__swift5_fieldmd: 0xb60
+  __TEXT.__swift5_reflstr: 0xa99
+  __TEXT.__swift5_fieldmd: 0xb68
   __TEXT.__swift5_types: 0xa0
-  __TEXT.__oslogstring: 0xdcc
+  __TEXT.__oslogstring: 0xedc
   __TEXT.__swift5_capture: 0x114
   __TEXT.__swift5_mpenum: 0x44
-  __TEXT.__swift5_proto: 0x188
-  __TEXT.__swift5_protos: 0x54
+  __TEXT.__swift5_proto: 0x1a4
+  __TEXT.__swift5_protos: 0x5c
   __TEXT.__gcc_except_tab: 0x160
-  __TEXT.__unwind_info: 0xb08
-  __TEXT.__eh_frame: 0x1d40
+  __TEXT.__unwind_info: 0xb50
+  __TEXT.__eh_frame: 0x1c68
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__const: 0x238
   __DATA_CONST.__objc_classlist: 0x30
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1f0
+  __DATA_CONST.__objc_selrefs: 0x200
   __DATA_CONST.__objc_superrefs: 0x8
-  __DATA_CONST.__got: 0xe8
-  __AUTH_CONST.__const: 0x16a8
+  __DATA_CONST.__got: 0xf0
+  __AUTH_CONST.__const: 0x16e0
   __AUTH_CONST.__cfstring: 0x600
   __AUTH_CONST.__objc_const: 0x540
-  __AUTH_CONST.__auth_got: 0x6c8
+  __AUTH_CONST.__auth_got: 0x6c0
   __AUTH.__objc_data: 0x48
   __DATA.__objc_ivar: 0xc
-  __DATA.__data: 0x248
+  __DATA.__data: 0x258
   __DATA.__common: 0x18
-  __DATA.__bss: 0x2700
+  __DATA.__bss: 0x2980
   __DATA_DIRTY.__objc_data: 0x78
   __DATA_DIRTY.__data: 0x2d0
   __DATA_DIRTY.__bss: 0x28

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: C7188E17-C519-3590-B249-DCDF1A8CF4EF
-  Functions: 812
-  Symbols:   448
-  CStrings:  172
+  UUID: 83AC04AB-530D-3DBA-82B7-1A835B8AC402
+  Functions: 844
+  Symbols:   444
+  CStrings:  178
 
Symbols:
+ -[CSSecureSiriAudioProvidingProxy setRaiseToSpeakDeviceOrientation:]
+ -[CSSecureSiriAudioProvidingProxy skipProcessingRaiseToSpeakAOE:]
+ GCC_except_table47
+ GCC_except_table61
+ GCC_except_table65
+ GCC_except_table68
+ ___block_descriptor_40_e8_32bs_e229_v56?0{corespeechexclave_raisetospeakresultprivate_s=Q(?={?={corespeechexclave_raisetospeakpolicydecisionprivate_s=B{corespeechexclave_raisetospeakconfidenceprivate_s=Q}d{corespeechexclave_raisetospeakconfidenceprivate_s=Q}d}})}8ls32l8
+ _associated conformance 17CoreSpeechExclave22RaiseToSpeakConfidenceOSHAASQ
+ _associated conformance 17CoreSpeechExclave29RaiseToSpeakDeviceOrientationOSHAASQ
+ _symbolic $s17CoreSpeechExclave42RaiseToSpeakConfidencePrivateRepresentableP
+ _symbolic $s17CoreSpeechExclave49RaiseToSpeakDeviceOrientationPrivateRepresentableP
+ _symbolic _____ 17CoreSpeechExclave22RaiseToSpeakConfidenceO
+ _symbolic _____ 17CoreSpeechExclave29RaiseToSpeakDeviceOrientationO
- GCC_except_table41
- GCC_except_table59
- GCC_except_table63
- GCC_except_table66
- ___block_descriptor_40_e8_32bs_e125_v48?0{corespeechexclave_raisetospeakresultprivate_s=Q(?={?={corespeechexclave_raisetospeakpolicydecisionprivate_s=Bfdfd}})}8ls32l8
- ___swift_memcpy40_8
- _symbolic Say_____G 17CoreSpeechExclave27SecureRTSAccelSamplePrivateV
- _symbolic Say_____G s5Int16V
- _symbolic Sf
- _symbolic _____ 17CoreSpeechExclave26SecureRTSReplayDataPrivateV
- _symbolic _____ 17CoreSpeechExclave27SecureRTSAccelSamplePrivateV
- _symbolic _____ySiG s23_ContiguousArrayStorageC
- _symbolic _____y_____G s23_ContiguousArrayStorageC 17CoreSpeechExclave27SecureRTSAccelSamplePrivateV
- _symbolic _____y_____G s23_ContiguousArrayStorageC s5Int16V
- _tb_message_raw_decode_f32
- _type_layout_string 17CoreSpeechExclave26SecureRTSReplayDataPrivateV
- _type_layout_string 17CoreSpeechExclave27SecureRTSAccelSamplePrivateV
CStrings:
+ "Failed to set RaiseToSpeak device orientation with error: %@"
+ "Failed to set skip RaiseToSpeak processing with error: %@"
+ "RaiseToSpeak device orientation set to %s"
+ "RaiseToSpeak skip processing set to %{bool}d"
+ "Unknown RaiseToSpeak device orientation %lu"
+ "mediumConfidence"
+ "v56@?0{corespeechexclave_raisetospeakresultprivate_s=Q(?={?={corespeechexclave_raisetospeakpolicydecisionprivate_s=B{corespeechexclave_raisetospeakconfidenceprivate_s=Q}d{corespeechexclave_raisetospeakconfidenceprivate_s=Q}d}})}8"
- "v48@?0{corespeechexclave_raisetospeakresultprivate_s=Q(?={?={corespeechexclave_raisetospeakpolicydecisionprivate_s=Bfdfd}})}8"
```
