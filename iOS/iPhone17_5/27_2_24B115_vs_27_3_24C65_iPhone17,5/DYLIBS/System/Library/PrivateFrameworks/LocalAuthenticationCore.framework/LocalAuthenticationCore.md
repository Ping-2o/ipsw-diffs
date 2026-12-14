## LocalAuthenticationCore

> `/System/Library/PrivateFrameworks/LocalAuthenticationCore.framework/LocalAuthenticationCore`

```diff

-2319.42.1.0.0
-  __TEXT.__text: 0x197044
-  __TEXT.__objc_methlist: 0xd4d0
-  __TEXT.__const: 0xaf24
+2319.60.22.0.0
+  __TEXT.__text: 0x19a0a8
+  __TEXT.__objc_methlist: 0xd5d8
+  __TEXT.__const: 0xafbc
   __TEXT.__gcc_except_tab: 0x17c0
-  __TEXT.__oslogstring: 0xb115
-  __TEXT.__cstring: 0x10aa8
+  __TEXT.__oslogstring: 0xb2ac
+  __TEXT.__cstring: 0x10c10
   __TEXT.__dlopen_cstrs: 0x705
-  __TEXT.__swift5_typeref: 0x410a
-  __TEXT.__swift5_reflstr: 0x206e
+  __TEXT.__swift5_typeref: 0x4124
+  __TEXT.__swift5_reflstr: 0x208e
   __TEXT.__swift5_assocty: 0x600
-  __TEXT.__constg_swiftt: 0x2ee0
-  __TEXT.__swift5_fieldmd: 0x2848
+  __TEXT.__constg_swiftt: 0x2f1c
+  __TEXT.__swift5_fieldmd: 0x2864
   __TEXT.__swift5_builtin: 0x258
   __TEXT.__swift5_protos: 0xc0
   __TEXT.__swift5_proto: 0x448
-  __TEXT.__swift5_types: 0x2c4
+  __TEXT.__swift5_types: 0x2c8
   __TEXT.__swift5_capture: 0x1b20
   __TEXT.__swift_as_entry: 0x144
   __TEXT.__swift_as_cont: 0x1f4
   __TEXT.__swift_as_ret: 0x138
   __TEXT.__swift5_mpenum: 0x2c
-  __TEXT.__unwind_info: 0x6b60
+  __TEXT.__unwind_info: 0x6c00
   __TEXT.__eh_frame: 0x3238
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x5618
-  __DATA_CONST.__objc_classlist: 0xc30
-  __DATA_CONST.__objc_protolist: 0xa50
+  __DATA_CONST.__const: 0x5630
+  __DATA_CONST.__objc_classlist: 0xc40
+  __DATA_CONST.__objc_protolist: 0xa58
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x4a30
+  __DATA_CONST.__objc_selrefs: 0x4a80
   __DATA_CONST.__objc_protorefs: 0x4d0
   __DATA_CONST.__objc_superrefs: 0x530
   __DATA_CONST.__objc_arraydata: 0x40
-  __DATA_CONST.__got: 0xd70
-  __AUTH_CONST.__const: 0x8a68
-  __AUTH_CONST.__cfstring: 0x7820
-  __AUTH_CONST.__objc_const: 0x59890
-  __AUTH_CONST.__objc_intobj: 0x360
+  __DATA_CONST.__got: 0xd80
+  __AUTH_CONST.__const: 0x8aa8
+  __AUTH_CONST.__cfstring: 0x7960
+  __AUTH_CONST.__objc_const: 0x5a428
+  __AUTH_CONST.__objc_intobj: 0x390
   __AUTH_CONST.__objc_arrayobj: 0x78
-  __AUTH_CONST.__auth_got: 0x1598
+  __AUTH_CONST.__auth_got: 0x15b0
+  __AUTH.__objc_data: 0x130
+  __AUTH.__data: 0x58
   __DATA.__objc_ivar: 0x8b4
-  __DATA.__data: 0x2280
-  __DATA.__bss: 0x71b1
+  __DATA.__data: 0x2300
+  __DATA.__bss: 0x71e1
   __DATA.__common: 0x58
   __DATA_DIRTY.__objc_data: 0x8568
   __DATA_DIRTY.__data: 0x9398

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  Functions: 10933
-  Symbols:   22044
-  CStrings:  3135
+  Functions: 10994
+  Symbols:   22150
+  CStrings:  3154
 
Symbols:
+ +[LACMobileGestalt _rectFromAnswer:]
+ +[LACMobileGestalt isMultiSurfaceDevice]
+ +[LACMobileGestalt isPhoneDuoDevice]
+ +[LACMobileGestalt userIntentPhysicalButtonNormalizedRectForDisplayAtIndex:]
+ +[LACMobileGestalt userIntentPhysicalButtonNormalizedRect]
+ +[LACParamChecker _checkPushButtonOrder:]
+ -[LACDTOTelemetryReporter sendFallbackEligibility:mechanism:collapsed:biometryFailureAge:]
+ -[LACFlags featureFlagSystemApertureTouchIDEnabled]
+ -[LACFlags flagOptionOverridesKey]
+ -[LACFlags valueForFlagOptionOverrides]
+ _$s23LocalAuthenticationCore41LACDTOAnalyticsReporterCollapseEvaluationC014isFallbackToNoB9Requested33_0DE24F6C74C7BAA3DC3332A943B749AELL2inSbSo20LACEvaluationRequest_p_tFTf4nd_n
+ _$s23LocalAuthenticationCore41LACDTOAnalyticsReporterCollapseEvaluationC9mechanism33_0DE24F6C74C7BAA3DC3332A943B749AELL4from6resultSo0dB9MechanismVSo20LACEvaluationRequest_p_So0U6ResultCtFTf4nnd_n
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityC02isf4ToNoB9Requested33_FE18D25BB44F3F39A0F62D87BA053DC6LL2inSbSo20LACEvaluationRequest_p_tFTf4nd_n
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityC09telemetryE033_FE18D25BB44F3F39A0F62D87BA053DC6LLSo24LACDTOTelemetryReporting_pvpWvd
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityC09telemetryE0ACSo24LACDTOTelemetryReporting_p_tcfC
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityC09telemetryE0ACSo24LACDTOTelemetryReporting_p_tcfCTj
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityC09telemetryE0ACSo24LACDTOTelemetryReporting_p_tcfCTq
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityC09telemetryE0ACSo24LACDTOTelemetryReporting_p_tcfc
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityC11reportEventyySo0dI0CF
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityC11reportEventyySo0dI0CFTo
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityC9mechanism33_FE18D25BB44F3F39A0F62D87BA053DC6LL4from6resultSo0dB9MechanismVSo20LACEvaluationRequest_p_So0V6ResultCtFTf4nnd_n
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCACycfC
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCACycfc
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCACycfcTo
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCMF
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCMa
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCMf
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCMn
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCMo
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCMu
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCN
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCfD
+ _$s23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityCfETo
+ _$s2os18OSLogInterpolationV06appendC0_5align7privacyyxyXA_AA0B15StringAlignmentVAA0B7PrivacyVts06CustomG11ConvertibleRzlFSSycfu_SDySiypG_Tg5
+ _$s2os18OSLogInterpolationV06appendC0_5align7privacyyxyXA_AA0B15StringAlignmentVAA0B7PrivacyVts06CustomG11ConvertibleRzlFSSycfu_SDys11AnyHashableVypG_Tg5Tm
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE14processRequest_13configuration10completionySo013LACEvaluationH0_p_So26LACProcessingConfigurationCySo0K6ResultCYbctF
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE14processRequest_13configuration10completionySo013LACEvaluationH0_p_So26LACProcessingConfigurationCySo0K6ResultCYbctF06$sSo19kN18CIeyBhy_ABIeghg_TRAKIeyBhy_Tf1nnEn_nTf4ndnn_n
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE14processRequest_13configuration10completionySo013LACEvaluationH0_p_So26LACProcessingConfigurationCySo0K6ResultCYbctFSDys11AnyHashableVypGyXEfU_
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE14processRequest_13configuration10completionySo013LACEvaluationH0_p_So26LACProcessingConfigurationCySo0K6ResultCYbctFTo
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE17canProcessRequestySbSo013LACEvaluationI0_pF
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE17canProcessRequestySbSo013LACEvaluationI0_pFTf4dn_n
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE17canProcessRequestySbSo013LACEvaluationI0_pFTo
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE5flags33_A1A6444E4E8E3960804341806DF8D6F7LLSo37LACDomainFlagsProviderOptionOverrides_pvpWvd
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE5flagsABSo37LACDomainFlagsProviderOptionOverrides_p_tcfC
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE5flagsABSo37LACDomainFlagsProviderOptionOverrides_p_tcfc
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE5flagsABSo37LACDomainFlagsProviderOptionOverrides_p_tcfcTo
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreE9overrides33_A1A6444E4E8E3960804341806DF8D6F7LLSDySiypGvg
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreEABycfC
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreEABycfc
+ _$sSo26LACOptionOverrideProcessorC23LocalAuthenticationCoreEABycfcTo
+ _$sSo26LACOptionOverrideProcessorCML
+ _$sSo26LACOptionOverrideProcessorCMa
+ _$sSo26LACOptionOverrideProcessorCfETo
+ _$ss11AnyHashableV11descriptionSSvg
+ _$ss11AnyHashableV3key_yp5valuetMR
+ _$ss11AnyHashableV3key_yp5valuetMd
+ _$ss11AnyHashableV3key_yp5valuetWOh
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntF10Foundation4UUIDV_23LocalAuthenticationCore012LACCompanionM14PendingRequest33_7C23A2E67F893FA563A4E1A97AE88CD3LLCTg5
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntF10Foundation4UUIDV_23LocalAuthenticationCore012LACCompanionM24ControllerPendingRequestCTg5
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntFSS_23LocalAuthenticationCore23LACBackgroundTaskEngineC14PendingHandlerVTg5
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntFSS_23LocalAuthenticationCore36LACDTOMutablePendingPolicyEvaluationCTg5
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntFSS_Say23LocalAuthenticationCore37LACConcurrentEvaluationManagedRequest33_53C4CF2605483CE5CE76F1EC3A4D036FLLCGTg5
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntFSo20LACEligibilityDomaina_SbTg5
+ _LACDisplayIndexFromLACSurfaceType
+ _LACPolicyOptionPushButtonOrder
+ _LACPushButtonOrderDefault
+ _LACPushButtonOrderFromOptions
+ _LACPushButtonOrderParallel
+ _LACPushButtonOrderSerial
+ _MGCopyAnswerForDisplayAtIndex
+ _MGGetLogicalDeviceDisplayCount
+ _NSStringFromLACPushButtonOrder
+ _OBJC_CLASS_$_LACOptionOverrideProcessor
+ _OBJC_CLASS_$__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ _OBJC_METACLASS_$_LACOptionOverrideProcessor
+ _OBJC_METACLASS_$__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ __DATA_LACOptionOverrideProcessor
+ __DATA__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ __INSTANCE_METHODS_LACOptionOverrideProcessor
+ __INSTANCE_METHODS__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ __IVARS_LACOptionOverrideProcessor
+ __IVARS__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ __METACLASS_DATA_LACOptionOverrideProcessor
+ __METACLASS_DATA__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ __OBJC_$_PROP_LIST_LACDomainFlagsProviderOptionOverrides
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_LACDomainFlagsProviderOptionOverrides
+ __OBJC_$_PROTOCOL_METHOD_TYPES_LACDomainFlagsProviderOptionOverrides
+ __OBJC_$_PROTOCOL_REFS_LACDomainFlagsProviderOptionOverrides
+ __OBJC_LABEL_PROTOCOL_$_LACDomainFlagsProviderOptionOverrides
+ __OBJC_PROTOCOL_$_LACDomainFlagsProviderOptionOverrides
+ __PROTOCOLS_LACOptionOverrideProcessor
+ __PROTOCOLS__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ ___36+[LACMobileGestalt isPhoneDuoDevice]_block_invoke
+ ___39-[LACFlags valueForFlagOptionOverrides]_block_invoke
+ ___40+[LACMobileGestalt isMultiSurfaceDevice]_block_invoke
+ ___41+[LACParamChecker _checkPushButtonOrder:]_block_invoke
+ ___der_key_expert_tbm_support
+ ___swift_assign_boxed_opaque_existential_0
+ __checkPushButtonOrder:.onceToken
+ __checkPushButtonOrder:.orders
+ _der_key_expert_tbm_support
+ _isMultiSurfaceDevice.multiSurfaceDevice
+ _isMultiSurfaceDevice.onceToken
+ _isPhoneDuoDevice.isPhoneDuo
+ _isPhoneDuoDevice.onceToken
+ _kMGDisplayIndexedQueryUserIntentPhysicalButtonNormalizedCGRect
+ _symbolic _____ 23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityC
+ _symbolic _____3key_yp5valuet s11AnyHashableV
- -[LACFlags featureFlagLightweightTouchIDEnabled]
- _$s23LocalAuthenticationCore41LACDTOAnalyticsReporterCollapseEvaluationC9mechanism33_0DE24F6C74C7BAA3DC3332A943B749AELL4from6resultSo0dB9MechanismVSo20LACEvaluationRequest_p_So0U6ResultCtFTf4dnd_n
CStrings:
+ "Forced options: %{public}s rid: %u"
+ "Ignoring option override with an invalid option: %{public}s"
+ "Ignoring option overrides %{public}s: %{public}s rid: %u"
+ "LA.evaluation.optionOverrides"
+ "LocalAuthenticationCore.LACDTOAnalyticsReporterFallbackEligibility"
+ "LocalAuthenticationCore.LACOptionOverrideProcessor"
+ "Parallel"
+ "Push button order is not a number, using the default order"
+ "Serial"
+ "Unknown push button order %{public}@, using the default order"
+ "UserIntentPhysicalButtonNormalizedCGRect"
+ "biometryFailureAgeSeconds"
+ "com.apple.LocalAuthentication.DTO.FallbackEligibility"
+ "isCollapsed"
+ "location"
+ "no user intent physical button rect for display %ld (error %d)"
+ "push button order"
+ "unexpected rect answer: %{public}@"
+ "unknown order: %d"
```
