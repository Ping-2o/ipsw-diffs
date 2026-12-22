## SensitiveContentAnalysisML

> `/System/Library/PrivateFrameworks/SensitiveContentAnalysisML.framework/SensitiveContentAnalysisML`

```diff

-165.2.0.0.0
-  __TEXT.__text: 0xf830c
-  __TEXT.__objc_methlist: 0x1e54
-  __TEXT.__const: 0x1156c
-  __TEXT.__gcc_except_tab: 0x4460
-  __TEXT.__cstring: 0x3d76
-  __TEXT.__oslogstring: 0x1ee3
+165.5.0.0.0
+  __TEXT.__text: 0xffa90
+  __TEXT.__objc_methlist: 0x1fcc
+  __TEXT.__const: 0x1191c
+  __TEXT.__gcc_except_tab: 0x4614
+  __TEXT.__cstring: 0x3fc6
+  __TEXT.__oslogstring: 0x2193
   __TEXT.__dlopen_cstrs: 0xb0
-  __TEXT.__swift5_typeref: 0x29a7
-  __TEXT.__swift5_fieldmd: 0x2570
-  __TEXT.__constg_swiftt: 0x2bbc
-  __TEXT.__swift5_reflstr: 0x1149
-  __TEXT.__swift5_builtin: 0xb4
+  __TEXT.__swift5_typeref: 0x2a81
+  __TEXT.__swift5_fieldmd: 0x2698
+  __TEXT.__constg_swiftt: 0x2da4
+  __TEXT.__swift5_reflstr: 0x1259
+  __TEXT.__swift5_builtin: 0xdc
   __TEXT.__swift5_assocty: 0x4c8
-  __TEXT.__swift5_protos: 0x20
-  __TEXT.__swift5_proto: 0x1010
-  __TEXT.__swift5_types: 0x420
-  __TEXT.__swift_as_entry: 0x190
-  __TEXT.__swift_as_ret: 0x228
-  __TEXT.__swift_as_cont: 0x574
-  __TEXT.__swift5_capture: 0x43c
+  __TEXT.__swift5_protos: 0x24
+  __TEXT.__swift5_proto: 0x101c
+  __TEXT.__swift5_types: 0x444
+  __TEXT.__swift_as_entry: 0x1b8
+  __TEXT.__swift_as_ret: 0x250
+  __TEXT.__swift_as_cont: 0x5ac
+  __TEXT.__swift5_capture: 0x4cc
   __TEXT.__swift5_mpenum: 0x10
-  __TEXT.__unwind_info: 0x50d0
-  __TEXT.__eh_frame: 0x8c98
+  __TEXT.__unwind_info: 0x5348
+  __TEXT.__eh_frame: 0x9318
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x7c8
-  __DATA_CONST.__objc_classlist: 0x258
+  __DATA_CONST.__const: 0x8d0
+  __DATA_CONST.__objc_classlist: 0x288
   __DATA_CONST.__objc_protolist: 0x20
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0x1168
+  __DATA_CONST.__objc_selrefs: 0x11e8
   __DATA_CONST.__objc_protorefs: 0x10
-  __DATA_CONST.__objc_superrefs: 0x120
+  __DATA_CONST.__objc_superrefs: 0x128
   __DATA_CONST.__objc_arraydata: 0x1f8
-  __DATA_CONST.__got: 0x8e0
-  __AUTH_CONST.__const: 0xa5b8
-  __AUTH_CONST.__cfstring: 0x1b00
-  __AUTH_CONST.__objc_const: 0x5628
+  __DATA_CONST.__got: 0x950
+  __AUTH_CONST.__const: 0xa840
+  __AUTH_CONST.__cfstring: 0x1b20
+  __AUTH_CONST.__objc_const: 0x5b28
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__objc_intobj: 0x138
   __AUTH_CONST.__objc_arrayobj: 0xf0
-  __AUTH_CONST.__auth_got: 0x19c0
-  __AUTH.__objc_data: 0x2d0
-  __AUTH.__data: 0x4a8
-  __DATA.__objc_ivar: 0x2f4
-  __DATA.__data: 0x27e0
+  __AUTH_CONST.__auth_got: 0x1aa0
+  __DATA.__objc_ivar: 0x31c
+  __DATA.__data: 0x2530
   __DATA.__bss: 0x1e6f0
   __DATA.__common: 0x98
-  __DATA_DIRTY.__objc_data: 0x1740
-  __DATA_DIRTY.__data: 0x1f68
+  __DATA_DIRTY.__objc_data: 0x1d40
+  __DATA_DIRTY.__data: 0x29b8
   __DATA_DIRTY.__bss: 0x16f0
   __DATA_DIRTY.__common: 0xb0
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation

   - /System/Library/PrivateFrameworks/ModelCatalog.framework/ModelCatalog
   - /System/Library/PrivateFrameworks/ModelManagerServices.framework/ModelManagerServices
   - /System/Library/PrivateFrameworks/PromptKit.framework/PromptKit
+  - /System/Library/PrivateFrameworks/RegionalSafetyAnalysis.framework/RegionalSafetyAnalysis
   - /System/Library/PrivateFrameworks/SoftLinking.framework/SoftLinking
   - /System/Library/PrivateFrameworks/TokenGeneration.framework/TokenGeneration
   - /System/Library/PrivateFrameworks/TokenGenerationCore.framework/TokenGenerationCore

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: C7991B3C-91C2-3DA6-83E7-6EA1006F1D9E
-  Functions: 6252
-  Symbols:   3885
-  CStrings:  795
+  UUID: A7CE07FF-FEBC-32D9-81DB-E21184CFE71C
+  Functions: 6398
+  Symbols:   3998
+  CStrings:  822
 
Symbols:
+ -[SCMLImageSanitization forceNonRegionalSafe:]
+ -[SCMLImageSanitization hasUnsafeNonRegionalSignal]
+ -[SCMLImageSanitization setHasUnsafeNonRegionalSignal:]
+ -[SCMLImageSanitizationSignal isChinaPolicySignal]
+ -[SCMLImageSanitizationSignal setIsChinaPolicySignal:]
+ -[SCMLImageSanitizerConfiguration regionalSafetyImplFactory]
+ -[SCMLImageSanitizerConfiguration setRegionalSafetyImplFactory:]
+ -[SCMLTextSanitization forceNonRegionalSafe:]
+ -[SCMLTextSanitization hasUnsafeNonRegionalSignal]
+ -[SCMLTextSanitization rawAdapterViolationLabels]
+ -[SCMLTextSanitization setHasUnsafeNonRegionalSignal:]
+ -[SCMLTextSanitization setRawAdapterViolationLabels:]
+ -[SCMLTextSanitizationRawLabel .cxx_destruct]
+ -[SCMLTextSanitizationRawLabel category]
+ -[SCMLTextSanitizationRawLabel initWithCategory:severity:]
+ -[SCMLTextSanitizationRawLabel severity]
+ -[SCMLTextSanitizerConfiguration regionalSafetyImplFactory]
+ -[SCMLTextSanitizerConfiguration setRegionalSafetyImplFactory:]
+ GCC_except_table117
+ GCC_except_table118
+ GCC_except_table119
+ GCC_except_table56
+ GCC_except_table75
+ GCC_except_table76
+ GCC_except_table77
+ GCC_except_table89
+ GCC_except_table94
+ _OBJC_CLASS_$_SCMLTextSanitizationRawLabel
+ _OBJC_CLASS_$__TtC26SensitiveContentAnalysisML18BiomeEventsDonator
+ _OBJC_CLASS_$__TtC26SensitiveContentAnalysisML24SCMLRegionalErrorUtility
+ _OBJC_CLASS_$__TtC26SensitiveContentAnalysisML29SCMLRegionalSafetyImplFactory
+ _OBJC_IVAR_$_SCMLImageSanitization._hasUnsafeNonRegionalSignal
+ _OBJC_IVAR_$_SCMLImageSanitizationSignal._isChinaPolicySignal
+ _OBJC_IVAR_$_SCMLImageSanitizer._biomeEventsDonator
+ _OBJC_IVAR_$_SCMLImageSanitizerConfiguration._regionalSafetyImplFactory
+ _OBJC_IVAR_$_SCMLTextSanitization._hasUnsafeNonRegionalSignal
+ _OBJC_IVAR_$_SCMLTextSanitization._rawAdapterViolationLabels
+ _OBJC_IVAR_$_SCMLTextSanitizationRawLabel._category
+ _OBJC_IVAR_$_SCMLTextSanitizationRawLabel._severity
+ _OBJC_IVAR_$_SCMLTextSanitizer._biomeEventsDonator
+ _OBJC_IVAR_$_SCMLTextSanitizerConfiguration._regionalSafetyImplFactory
+ _OBJC_METACLASS_$_SCMLTextSanitizationRawLabel
+ _OBJC_METACLASS_$__TtC26SensitiveContentAnalysisML18BiomeEventsDonator
+ _OBJC_METACLASS_$__TtC26SensitiveContentAnalysisML24SCMLRegionalErrorUtility
+ _OBJC_METACLASS_$__TtC26SensitiveContentAnalysisML29SCMLRegionalSafetyImplFactory
+ __CLASS_METHODS__TtC26SensitiveContentAnalysisML24SCMLRegionalErrorUtility
+ __DATA__TtC26SensitiveContentAnalysisML18BiomeEventsDonator
+ __DATA__TtC26SensitiveContentAnalysisML21RegionalTextSanitizer
+ __DATA__TtC26SensitiveContentAnalysisML22RegionalImageSanitizer
+ __DATA__TtC26SensitiveContentAnalysisML24SCMLRegionalErrorUtility
+ __DATA__TtC26SensitiveContentAnalysisML29SCMLRegionalSafetyImplFactory
+ __INSTANCE_METHODS__TtC26SensitiveContentAnalysisML18BiomeEventsDonator
+ __INSTANCE_METHODS__TtC26SensitiveContentAnalysisML24SCMLRegionalErrorUtility
+ __INSTANCE_METHODS__TtC26SensitiveContentAnalysisML29SCMLRegionalSafetyImplFactory
+ __IVARS__TtC26SensitiveContentAnalysisML18BiomeEventsDonator
+ __IVARS__TtC26SensitiveContentAnalysisML21RegionalTextSanitizer
+ __IVARS__TtC26SensitiveContentAnalysisML22RegionalImageSanitizer
+ __METACLASS_DATA__TtC26SensitiveContentAnalysisML18BiomeEventsDonator
+ __METACLASS_DATA__TtC26SensitiveContentAnalysisML21RegionalTextSanitizer
+ __METACLASS_DATA__TtC26SensitiveContentAnalysisML22RegionalImageSanitizer
+ __METACLASS_DATA__TtC26SensitiveContentAnalysisML24SCMLRegionalErrorUtility
+ __METACLASS_DATA__TtC26SensitiveContentAnalysisML29SCMLRegionalSafetyImplFactory
+ __OBJC_$_INSTANCE_METHODS_SCMLTextSanitizationRawLabel
+ __OBJC_$_INSTANCE_VARIABLES_SCMLTextSanitizationRawLabel
+ __OBJC_$_PROP_LIST_SCMLTextSanitizationRawLabel
+ __OBJC_CLASS_RO_$_SCMLTextSanitizationRawLabel
+ __OBJC_METACLASS_RO_$_SCMLTextSanitizationRawLabel
+ __ZNKSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEE11target_typeEv
+ __ZNKSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEE6targetERKSt9type_info
+ __ZNKSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEE7__cloneEPNS0_6__baseIS3_EE
+ __ZNKSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEE7__cloneEv
+ __ZNKSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEE11target_typeEv
+ __ZNKSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEE6targetERKSt9type_info
+ __ZNKSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEE7__cloneEPNS0_6__baseIS3_EE
+ __ZNKSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEE7__cloneEv
+ __ZNSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEE18destroy_deallocateEv
+ __ZNSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEE7destroyEv
+ __ZNSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEED0Ev
+ __ZNSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEED1Ev
+ __ZNSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEEclEv
+ __ZNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEE18destroy_deallocateEv
+ __ZNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEE7destroyEv
+ __ZNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEED0Ev
+ __ZNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEED1Ev
+ __ZNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEEclEv
+ __ZTINSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEEE
+ __ZTINSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEEE
+ __ZTIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1
+ __ZTIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2
+ __ZTSNSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEEE
+ __ZTSNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEEE
+ __ZTSZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1
+ __ZTSZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2
+ __ZTVNSt3__110__function6__funcIZ49-[SCMLTextSanitizer initWithConfiguration:error:]E3$_1FvvEEE
+ __ZTVNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_2FvvEEE
+ ___69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]_block_invoke_2
+ ___70-[SCMLImageSanitizer sanitizeRequestAsynchronously:completionHandler:]_block_invoke_2
+ ___block_descriptor_56_ea8_32s40s48bs_e17_v16?0"NSError"8ls48l8s32l8s40l8
+ ___block_descriptor_56_ea8_32s40s48bs_e42_v24?0"SCMLTextSanitization"8"NSError"16ls32l8s40l8s48l8
+ ___block_descriptor_56_ea8_32s40s48bs_e43_v24?0"SCMLImageSanitization"8"NSError"16ls32l8s40l8s48l8
+ ___swift_assignWithCopy_strong
+ ___swift_assignWithTake_strong
+ ___swift_closure_destructorTm
+ ___swift_destroy_strong
+ ___swift_initWithCopy_strong
+ ___swift_memcpy42_8
+ _kSCMLImageSanitizationSignalChinaSanitizer
+ _kSCMLTextSanitizationSignalChinaSanitizer
+ _objc_sync_enter
+ _objc_sync_exit
+ _swift_release_x9
+ _symbolic $s26SensitiveContentAnalysisML18RegionalSafetyImplP
+ _symbolic SaySo28SCMLTextSanitizationRawLabelCG
+ _symbolic So6NSUUIDCSg
+ _symbolic _____ 10ObjectiveC8ObjCBoolV
+ _symbolic _____ 12ModelCatalog0B6ClientC
+ _symbolic _____ 22RegionalSafetyAnalysis0abC14SendableClientC
+ _symbolic _____ 22RegionalSafetyAnalysis8SeverityO
+ _symbolic _____ 26SensitiveContentAnalysisML018SCMLRegionalSafetyC8ResponseV
+ _symbolic _____ 26SensitiveContentAnalysisML18BiomeEventsDonatorC
+ _symbolic _____ 26SensitiveContentAnalysisML21RegionalTextSanitizerC
+ _symbolic _____ 26SensitiveContentAnalysisML22RealRegionalSafetyImplV
+ _symbolic _____ 26SensitiveContentAnalysisML22RegionalImageSanitizerC
+ _symbolic _____ 26SensitiveContentAnalysisML24SCMLRegionalErrorUtilityC
+ _symbolic _____ 26SensitiveContentAnalysisML29SCMLRegionalSafetyImplFactoryC
+ _symbolic _____ So26SCMLTextSanitizerTextStyleV
+ _symbolic _____ So28SCMLImageSanitizerImageStyleV
+ _symbolic _____Sg 10Foundation4UUIDV
+ _symbolic _____Sg 22RegionalSafetyAnalysis0abC14SendableClientC0E5ErrorO
+ _symbolic _____Sg_ABt 22RegionalSafetyAnalysis0abC14SendableClientC0E5ErrorO
+ _symbolic ______p 26SensitiveContentAnalysisML18RegionalSafetyImplP
+ _type_layout_string 26SensitiveContentAnalysisML22RealRegionalSafetyImplV
- GCC_except_table113
- GCC_except_table49
- GCC_except_table51
- GCC_except_table73
- __ZNKSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEE11target_typeEv
- __ZNKSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEE6targetERKSt9type_info
- __ZNKSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEE7__cloneEPNS0_6__baseIS3_EE
- __ZNKSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEE7__cloneEv
- __ZNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEE18destroy_deallocateEv
- __ZNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEE7destroyEv
- __ZNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEED0Ev
- __ZNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEED1Ev
- __ZNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEEclEv
- __ZTINSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEEE
- __ZTIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1
- __ZTSNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEEE
- __ZTSZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1
- __ZTVNSt3__110__function6__funcIZZ69-[SCMLTextSanitizer sanitizeRequestAsynchronously:completionHandler:]EUb_E3$_1FvvEEE
- ___swift_memcpy34_8
CStrings:
+ "B"
+ "Begin RegionalTextSanitizer.sanitize override = %{bool}d"
+ "End RegionalImageSanitizer.sanitize"
+ "End RegionalTextSanitizer.sanitize"
+ "End RegionalTextSanitizer.sanitize result has been overridden to safe=%{bool}d sensitive=%{bool}d, severity=%s"
+ "Make combined text sanitizer backend failed"
+ "RegionalImageSanitizer %s"
+ "RegionalTextSanitizer %s"
+ "Request style: %u"
+ "SCMLImageSanitizer result has been overridden to safe=%{bool}d"
+ "SCMLTextSanitizer result has been overridden to safe=%{bool}d"
+ "SCMLTextSanitizer.init.regional"
+ "Safety config useCase=%{public}s matchedPattern=%{public}s label=%{sensitive}s level=%{sensitive}s"
+ "SensitiveContentAnalysisML.BiomeEventsDonator"
+ "dijob.tbojujafs"
+ "failed to donate 1P guardrail result: %@"
+ "imageSanitizer.override.nonRegional.input.safe"
+ "imageSanitizer.override.nonRegional.output.safe"
+ "init(configuration:)"
+ "nil (no matching entry had this label)"
+ "regionalImageAnalyzer"
+ "regionalTextAnalyzer"
+ "regionalsafety.text.override"
+ "regionalsafety.text.safe"
+ "regionalsafety.text.sensitive"
+ "regionalsafety.text.severity"
+ "textSanitizer.override.nonRegional.input.safe"
+ "textSanitizer.override.nonRegional.output.safe"
- "A"
```
