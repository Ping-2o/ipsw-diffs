## FedStatsPlugin

> `/System/Library/PrivateFrameworks/FedStatsPlugin.framework/FedStatsPlugin`

```diff

-42.0.0.0.0
-  __TEXT.__text: 0x32834
+54.0.0.0.0
+  __TEXT.__text: 0x3300c
   __TEXT.__objc_methlist: 0x20
   __TEXT.__const: 0xf98
   __TEXT.__constg_swiftt: 0x6a0
-  __TEXT.__swift5_typeref: 0x674
+  __TEXT.__swift5_typeref: 0x678
   __TEXT.__swift5_fieldmd: 0x624
   __TEXT.__swift5_builtin: 0x28
   __TEXT.__swift5_reflstr: 0x8c2
   __TEXT.__swift5_assocty: 0x30
   __TEXT.__swift5_proto: 0x48
   __TEXT.__swift5_types: 0x58
-  __TEXT.__oslogstring: 0x18cc
-  __TEXT.__cstring: 0xb83
-  __TEXT.__swift5_capture: 0xa4
+  __TEXT.__oslogstring: 0x198c
+  __TEXT.__cstring: 0xc23
+  __TEXT.__swift5_capture: 0xb4
   __TEXT.__swift5_protos: 0xc
   __TEXT.__swift5_mpenum: 0x8
   __TEXT.__swift_as_entry: 0x30
   __TEXT.__swift_as_ret: 0x28
   __TEXT.__swift_as_cont: 0x2c
-  __TEXT.__unwind_info: 0x7c0
-  __TEXT.__eh_frame: 0x1358
+  __TEXT.__unwind_info: 0x7e0
+  __TEXT.__eh_frame: 0x1378
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x108
+  __DATA_CONST.__const: 0x118
   __DATA_CONST.__objc_classlist: 0x80
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x138
-  __DATA_CONST.__got: 0x340
-  __AUTH_CONST.__const: 0xb80
+  __DATA_CONST.__objc_selrefs: 0x140
+  __DATA_CONST.__got: 0x348
+  __AUTH_CONST.__const: 0xbd8
   __AUTH_CONST.__objc_const: 0xd80
-  __AUTH_CONST.__auth_got: 0xb80
+  __AUTH_CONST.__auth_got: 0xb88
   __AUTH.__objc_data: 0xf0
   __AUTH.__data: 0xb90
-  __DATA.__data: 0x598
+  __DATA.__data: 0x5a0
   __DATA.__bss: 0x700
   __DATA.__common: 0xe0
   __DATA_DIRTY.__data: 0x208

   - /usr/lib/swift/libswiftIntents.dylib
   - /usr/lib/swift/libswiftMLCompute.dylib
   - /usr/lib/swift/libswiftMetal.dylib
+  - /usr/lib/swift/libswiftMetalKit.dylib
+  - /usr/lib/swift/libswiftModelIO.dylib
   - /usr/lib/swift/libswiftNaturalLanguage.dylib
   - /usr/lib/swift/libswiftOSLog.dylib
   - /usr/lib/swift/libswiftObjectiveC.dylib

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 534
-  Symbols:   448
-  CStrings:  197
+  Functions: 541
+  Symbols:   455
+  CStrings:  203
 
Symbols:
+ _OBJC_CLASS_$_GMAvailabilityWrapper
+ __swift_FORCE_LOAD_$_swiftMetalKit
+ __swift_FORCE_LOAD_$_swiftMetalKit_$_FedStatsPlugin
+ __swift_FORCE_LOAD_$_swiftModelIO
+ __swift_FORCE_LOAD_$_swiftModelIO_$_FedStatsPlugin
+ _swift_release_x10
+ _symbolic Sb
CStrings:
+ "Apple Intelligence is turned off."
+ "Device is China AI eligible."
+ "Device is not China AI eligible."
+ "GMAvailabilityStatus = %ld, isChinaPartOfAdditonalPolicyOptions = %{bool}d"
+ "SELECT eventTimestamp from 'RegionalSafetyAnalysis.GuardrailResult' ORDER BY eventTimestamp DESC LIMIT 1"
+ "The device has used China AI."
+ "com.apple.Settings.AppleIntelligence"
- "Feature is not available in this build."
```
