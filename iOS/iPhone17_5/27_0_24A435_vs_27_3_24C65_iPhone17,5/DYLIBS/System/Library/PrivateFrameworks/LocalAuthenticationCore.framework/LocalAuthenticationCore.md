## LocalAuthenticationCore

> `/System/Library/PrivateFrameworks/LocalAuthenticationCore.framework/LocalAuthenticationCore`

```diff

-2319.0.63.0.0
-  __TEXT.__text: 0x195984
-  __TEXT.__objc_methlist: 0xd410
-  __TEXT.__const: 0xae4c
-  __TEXT.__gcc_except_tab: 0x1790
-  __TEXT.__oslogstring: 0xb0c5
-  __TEXT.__cstring: 0x109d8
+2319.60.22.0.0
+  __TEXT.__text: 0x19a0a8
+  __TEXT.__objc_methlist: 0xd5d8
+  __TEXT.__const: 0xafbc
+  __TEXT.__gcc_except_tab: 0x17c0
+  __TEXT.__oslogstring: 0xb2ac
+  __TEXT.__cstring: 0x10c10
   __TEXT.__dlopen_cstrs: 0x705
-  __TEXT.__swift5_typeref: 0x40f8
-  __TEXT.__swift5_reflstr: 0x206e
+  __TEXT.__swift5_typeref: 0x4124
+  __TEXT.__swift5_reflstr: 0x208e
   __TEXT.__swift5_assocty: 0x600
-  __TEXT.__constg_swiftt: 0x2eb8
-  __TEXT.__swift5_fieldmd: 0x282c
+  __TEXT.__constg_swiftt: 0x2f1c
+  __TEXT.__swift5_fieldmd: 0x2864
   __TEXT.__swift5_builtin: 0x258
   __TEXT.__swift5_protos: 0xc0
-  __TEXT.__swift5_proto: 0x444
-  __TEXT.__swift5_types: 0x2c0
-  __TEXT.__swift5_capture: 0x1ad0
+  __TEXT.__swift5_proto: 0x448
+  __TEXT.__swift5_types: 0x2c8
+  __TEXT.__swift5_capture: 0x1b20
   __TEXT.__swift_as_entry: 0x144
   __TEXT.__swift_as_cont: 0x1f4
   __TEXT.__swift_as_ret: 0x138
   __TEXT.__swift5_mpenum: 0x2c
-  __TEXT.__unwind_info: 0x6b00
-  __TEXT.__eh_frame: 0x3200
+  __TEXT.__unwind_info: 0x6c00
+  __TEXT.__eh_frame: 0x3238
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x5618
-  __DATA_CONST.__objc_classlist: 0xc28
-  __DATA_CONST.__objc_protolist: 0xa50
+  __DATA_CONST.__const: 0x5630
+  __DATA_CONST.__objc_classlist: 0xc40
+  __DATA_CONST.__objc_protolist: 0xa58
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x49f0
+  __DATA_CONST.__objc_selrefs: 0x4a80
   __DATA_CONST.__objc_protorefs: 0x4d0
-  __DATA_CONST.__objc_superrefs: 0x528
+  __DATA_CONST.__objc_superrefs: 0x530
   __DATA_CONST.__objc_arraydata: 0x40
-  __DATA_CONST.__got: 0xd28
-  __AUTH_CONST.__const: 0x8998
-  __AUTH_CONST.__cfstring: 0x76c0
-  __AUTH_CONST.__objc_const: 0x595b0
-  __AUTH_CONST.__objc_intobj: 0x360
+  __DATA_CONST.__got: 0xd80
+  __AUTH_CONST.__const: 0x8aa8
+  __AUTH_CONST.__cfstring: 0x7960
+  __AUTH_CONST.__objc_const: 0x5a428
+  __AUTH_CONST.__objc_intobj: 0x390
   __AUTH_CONST.__objc_arrayobj: 0x78
-  __AUTH_CONST.__auth_got: 0x1578
-  __AUTH.__objc_data: 0x76c0
-  __AUTH.__data: 0x24b0
-  __DATA.__objc_ivar: 0x8ac
-  __DATA.__data: 0x7730
-  __DATA.__bss: 0x71a1
-  __DATA.__common: 0x38
-  __DATA_DIRTY.__objc_data: 0xe38
-  __DATA_DIRTY.__data: 0x1938
-  __DATA_DIRTY.__bss: 0x218
-  __DATA_DIRTY.__common: 0x80
+  __AUTH_CONST.__auth_got: 0x15b0
+  __AUTH.__objc_data: 0x130
+  __AUTH.__data: 0x58
+  __DATA.__objc_ivar: 0x8b4
+  __DATA.__data: 0x2300
+  __DATA.__bss: 0x71e1
+  __DATA.__common: 0x58
+  __DATA_DIRTY.__objc_data: 0x8568
+  __DATA_DIRTY.__data: 0x9398
+  __DATA_DIRTY.__bss: 0x208
+  __DATA_DIRTY.__common: 0x60
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  Functions: 10894
-  Symbols:   21968
-  CStrings:  3123
+  Functions: 10994
+  Symbols:   22150
+  CStrings:  3154
 
Symbols:
+ +[LACMobileGestalt _rectFromAnswer:]
+ +[LACMobileGestalt deviceHasTouchIDSensorRequiringReachabilityMonitoring]
+ +[LACMobileGestalt isMultiSurfaceDevice]
+ +[LACMobileGestalt isPhoneDuoDevice]
+ +[LACMobileGestalt userIntentPhysicalButtonNormalizedRectForDisplayAtIndex:]
+ +[LACMobileGestalt userIntentPhysicalButtonNormalizedRect]
+ +[LACParamChecker _checkPushButtonOrder:]
+ -[LACDTOLostModeProviderAKAdapter _analyticsOutcomeForError:]
+ -[LACDTOLostModeProviderAKAdapter initWithWorkQueue:deviceInfo:telemetry:]
+ -[LACDTOTelemetryReporter .cxx_destruct]
+ -[LACDTOTelemetryReporter initWithAnalyticsReporter:]
+ -[LACDTOTelemetryReporter sendFallbackEligibility:mechanism:collapsed:biometryFailureAge:]
+ -[LACDTOTelemetryReporter sendLostModeQueryResult:lost:confirmed:durationMs:]
+ -[LACDTOTelemetryReporter sendRatchetConfigAnomaly:secondsSinceBoot:]
+ -[LACFlags featureFlagSystemApertureTouchIDEnabled]
+ -[LACFlags flagOptionOverridesKey]
+ -[LACFlags valueForFlagOptionOverrides]
+ -[LACNWPathMonitorAdapter dealloc]
+ _$s10Foundation4DateV2geoiySbAC_ACtFZ
+ _$s10Foundation4DateVACs23CustomStringConvertibleAAWlTm
+ _$s23LocalAuthenticationCore18LACContinuousClockV16startMeasurements8DurationVycyFAFycfU_Tm
+ _$s23LocalAuthenticationCore18LACContinuousClockVMaTm
+ _$s23LocalAuthenticationCore18LACContinuousClockVMrTm
+ _$s23LocalAuthenticationCore18LACContinuousClockVWObTm
+ _$s23LocalAuthenticationCore18LACSuspendingClockV16startMeasurements8DurationVycyF
+ _$s23LocalAuthenticationCore18LACSuspendingClockV16startMeasurements8DurationVycyFAFycfU_
+ _$s23LocalAuthenticationCore18LACSuspendingClockV16startMeasurements8DurationVycyFAFycfU_TA
+ _$s23LocalAuthenticationCore18LACSuspendingClockV16startMeasurements8DurationVycyFAFycfU_TATm
+ _$s23LocalAuthenticationCore18LACSuspendingClockVAA8LACClockA2aDP16startMeasurements8DurationVycyFTW
+ _$s23LocalAuthenticationCore18LACSuspendingClockVAA8LACClockAAMc
+ _$s23LocalAuthenticationCore18LACSuspendingClockVAA8LACClockAAWP
+ _$s23LocalAuthenticationCore18LACSuspendingClockVACycfC
+ _$s23LocalAuthenticationCore18LACSuspendingClockVMF
+ _$s23LocalAuthenticationCore18LACSuspendingClockVMa
+ _$s23LocalAuthenticationCore18LACSuspendingClockVMf
+ _$s23LocalAuthenticationCore18LACSuspendingClockVMl
+ _$s23LocalAuthenticationCore18LACSuspendingClockVMn
+ _$s23LocalAuthenticationCore18LACSuspendingClockVMr
+ _$s23LocalAuthenticationCore18LACSuspendingClockVN
+ _$s23LocalAuthenticationCore18LACSuspendingClockVWOb
+ _$s23LocalAuthenticationCore18LACSuspendingClockVWOc
+ _$s23LocalAuthenticationCore18LACSuspendingClockVWV
+ _$s23LocalAuthenticationCore18LACSuspendingClockVwet
+ _$s23LocalAuthenticationCore18LACSuspendingClockVwst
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
+ _$sSMsSkRzrlE4sort2byySb7ElementSTQz_ADtKXE_tKFySryADGzKXEfU_s15ContiguousArrayVySSG_Tg5
+ _$sSo12LACStopwatchC23LocalAuthenticationCoreE11readElapsed33_E1BC965FF3CDA4CADCD474FFAAE20AE2LLs8DurationVycvpWvd
+ _$sSo12LACStopwatchC23LocalAuthenticationCoreE19elapsedMillisecondsSivg
+ _$sSo12LACStopwatchC23LocalAuthenticationCoreE19elapsedMillisecondsSivgTo
+ _$sSo12LACStopwatchC23LocalAuthenticationCoreE19elapsedMillisecondsSivpMV
+ _$sSo12LACStopwatchC23LocalAuthenticationCoreE5clock33_E1BC965FF3CDA4CADCD474FFAAE20AE2LLAC18LACSuspendingClockVvpZ
+ _$sSo12LACStopwatchC23LocalAuthenticationCoreE5clock33_E1BC965FF3CDA4CADCD474FFAAE20AE2LL_WZ
+ _$sSo12LACStopwatchC23LocalAuthenticationCoreE5clock33_E1BC965FF3CDA4CADCD474FFAAE20AE2LL_Wz
+ _$sSo12LACStopwatchC23LocalAuthenticationCoreEABycfC
+ _$sSo12LACStopwatchC23LocalAuthenticationCoreEABycfc
+ _$sSo12LACStopwatchC23LocalAuthenticationCoreEABycfcTo
+ _$sSo12LACStopwatchCML
+ _$sSo12LACStopwatchCMa
+ _$sSo12LACStopwatchCfETo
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
+ _$ss15SuspendingClockV3nowAB7InstantVvg
+ _$ss15SuspendingClockV7InstantV8duration2tos8DurationVAD_tF
+ _$ss15SuspendingClockV7InstantVMa
+ _$ss15SuspendingClockV7InstantVMn
+ _$ss15SuspendingClockVABycfC
+ _$ss15SuspendingClockVMa
+ _$ss15SuspendingClockVMn
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntF10Foundation4UUIDV_23LocalAuthenticationCore012LACCompanionM14PendingRequest33_7C23A2E67F893FA563A4E1A97AE88CD3LLCTg5
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntF10Foundation4UUIDV_23LocalAuthenticationCore012LACCompanionM24ControllerPendingRequestCTg5
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntFSS_23LocalAuthenticationCore23LACBackgroundTaskEngineC14PendingHandlerVTg5
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntFSS_23LocalAuthenticationCore36LACDTOMutablePendingPolicyEvaluationCTg5
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntFSS_Say23LocalAuthenticationCore37LACConcurrentEvaluationManagedRequest33_53C4CF2605483CE5CE76F1EC3A4D036FLLCGTg5
+ _$ss17_NativeDictionaryV7_insert2at3key5valueys10_HashTableV6BucketV_xnq_ntFSo20LACEligibilityDomaina_SbTg5
+ _LACDTOAnalyticsRatchetConfigAnomalyReasonForLength
+ _LACDisplayIndexFromLACSurfaceType
+ _LACPolicyOptionDisableAutomaticPasscodeFallback
+ _LACPolicyOptionPushButtonOrder
+ _LACPushButtonOrderDefault
+ _LACPushButtonOrderFromOptions
+ _LACPushButtonOrderParallel
+ _LACPushButtonOrderSerial
+ _MGCopyAnswerForDisplayAtIndex
+ _MGGetLogicalDeviceDisplayCount
+ _MGIsDeviceOfType
+ _NSStringFromLACPushButtonOrder
+ _OBJC_CLASS_$_LACOptionOverrideProcessor
+ _OBJC_CLASS_$_LACStopwatch
+ _OBJC_CLASS_$__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ _OBJC_IVAR_$_LACDTOLostModeProviderAKAdapter._telemetry
+ _OBJC_IVAR_$_LACDTOTelemetryReporter._analyticsReporter
+ _OBJC_IVAR_$_LACNWPathMonitorAdapter._isForwarding
+ _OBJC_METACLASS_$_LACOptionOverrideProcessor
+ _OBJC_METACLASS_$_LACStopwatch
+ _OBJC_METACLASS_$__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ __DATA_LACOptionOverrideProcessor
+ __DATA_LACStopwatch
+ __DATA__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ __INSTANCE_METHODS_LACOptionOverrideProcessor
+ __INSTANCE_METHODS_LACStopwatch
+ __INSTANCE_METHODS__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ __IVARS_LACOptionOverrideProcessor
+ __IVARS_LACStopwatch
+ __IVARS__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ __METACLASS_DATA_LACOptionOverrideProcessor
+ __METACLASS_DATA_LACStopwatch
+ __METACLASS_DATA__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ __OBJC_$_INSTANCE_VARIABLES_LACDTOTelemetryReporter
+ __OBJC_$_PROP_LIST_LACDomainFlagsProviderOptionOverrides
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_LACDomainFlagsProviderOptionOverrides
+ __OBJC_$_PROTOCOL_METHOD_TYPES_LACDomainFlagsProviderOptionOverrides
+ __OBJC_$_PROTOCOL_REFS_LACDomainFlagsProviderOptionOverrides
+ __OBJC_LABEL_PROTOCOL_$_LACDomainFlagsProviderOptionOverrides
+ __OBJC_PROTOCOL_$_LACDomainFlagsProviderOptionOverrides
+ __PROPERTIES_LACStopwatch
+ __PROTOCOLS_LACOptionOverrideProcessor
+ __PROTOCOLS__TtC23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibility
+ ___36+[LACMobileGestalt isPhoneDuoDevice]_block_invoke
+ ___39-[LACFlags valueForFlagOptionOverrides]_block_invoke
+ ___40+[LACMobileGestalt isMultiSurfaceDevice]_block_invoke
+ ___41+[LACParamChecker _checkPushButtonOrder:]_block_invoke
+ ___73+[LACMobileGestalt deviceHasTouchIDSensorRequiringReachabilityMonitoring]_block_invoke
+ ___block_descriptor_56_e8_32s40bs48w_e33_v16?0"LACBackgroundTaskResult"8lw48l8s32l8s40l8
+ ___block_descriptor_56_e8_32s40bs48w_e41_v24?0"LACDTOLostModeState"8"NSError"16ls32l8w48l8s40l8
+ ___block_descriptor_72_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___der_key_expert_tbm_support
+ ___der_key_state_abs_last_mesa_auth
+ ___der_key_state_abs_last_mesa_unlock
+ ___der_key_state_abs_last_passcode_auth
+ ___der_key_state_abs_last_passcode_unlock
+ ___der_key_state_abs_lock_time
+ ___swift_assign_boxed_opaque_existential_0
+ ___swift_get_extra_inhabitant_indexTm
+ ___swift_store_extra_inhabitant_indexTm
+ __checkPushButtonOrder:.onceToken
+ __checkPushButtonOrder:.orders
+ _der_key_expert_tbm_support
+ _der_key_state_abs_last_mesa_auth
+ _der_key_state_abs_last_mesa_unlock
+ _der_key_state_abs_last_passcode_auth
+ _der_key_state_abs_last_passcode_unlock
+ _der_key_state_abs_lock_time
+ _deviceHasTouchIDSensorRequiringReachabilityMonitoring.onceToken
+ _deviceHasTouchIDSensorRequiringReachabilityMonitoring.requiresMonitoring
+ _isMultiSurfaceDevice.multiSurfaceDevice
+ _isMultiSurfaceDevice.onceToken
+ _isPhoneDuoDevice.isPhoneDuo
+ _isPhoneDuoDevice.onceToken
+ _kMGDisplayIndexedQueryUserIntentPhysicalButtonNormalizedCGRect
+ _symbolic _____ 23LocalAuthenticationCore18LACSuspendingClockV
+ _symbolic _____ 23LocalAuthenticationCore42LACDTOAnalyticsReporterFallbackEligibilityC
+ _symbolic _____ s15SuspendingClockV
+ _symbolic _____ s15SuspendingClockV7InstantV
+ _symbolic _____3key_yp5valuet s11AnyHashableV
- -[LACDTOLostModeProviderAKAdapter initWithWorkQueue:deviceInfo:]
- _$s23LocalAuthenticationCore18LACContinuousClockV16startMeasurements8DurationVycyFAFycfU_
- _$s23LocalAuthenticationCore18LACContinuousClockVWOb
- _$s23LocalAuthenticationCore18LACContinuousClockVWOc
- _$s23LocalAuthenticationCore41LACDTOAnalyticsReporterCollapseEvaluationC9mechanism33_0DE24F6C74C7BAA3DC3332A943B749AELL4from6resultSo0dB9MechanismVSo20LACEvaluationRequest_p_So0U6ResultCtFTf4dnd_n
- _$sSr15_stableSortImpl2byySbx_xtKXE_tKFSS_Tg5
- _OBJC_IVAR_$_LACNWPathMonitorAdapter._isMonitoring
- ___118-[LACDTOTelemetryReporter sendRatchetEvaluationResult:ratchetOperationAbandoned:ratchetStateBefore:ratchetStateAfter:]_block_invoke
- ___146-[LACDTOTelemetryReporter sendFeatureEnablementResult:strictModeEnabled:extendedPolicyProtectionEnabled:source:isAutoEnablement:success:liveness:]_block_invoke
- ___50-[LACDTOTelemetryReporter sendSecurityDelayEvent:]_block_invoke
- ___52-[LACDTOTelemetryReporter sendSecurityDelayUIEvent:]_block_invoke
- ___66-[LACDTOTelemetryReporter sendAutoEnablementCheckResult:liveness:]_block_invoke
- ___66-[LACDTOTelemetryReporter sendCollapseEvaluationResult:mechanism:]_block_invoke
- ___block_descriptor_40_e8_32s_e19_"NSDictionary"8?0ls32l8
- ___block_descriptor_48_e8_32bs40w_e41_v24?0"LACDTOLostModeState"8"NSError"16lw40l8s32l8
- ___block_descriptor_64_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s56l8s48l8
CStrings:
+ "Device list request failed"
+ "Forced options: %{public}s rid: %u"
+ "Ignoring option override with an invalid option: %{public}s"
+ "Ignoring option overrides %{public}s: %{public}s rid: %u"
+ "LA.evaluation.optionOverrides"
+ "LocalAuthenticationCore.LACDTOAnalyticsReporterFallbackEligibility"
+ "LocalAuthenticationCore.LACOptionOverrideProcessor"
+ "Parallel"
+ "Paused network monitoring"
+ "Push button order is not a number, using the default order"
+ "Ratchet config-and-status payload anomaly (reason=%ld, secondsSinceBoot=%ld)"
+ "Resumed network monitoring"
+ "Serial"
+ "TargetSubType"
+ "TouchIDSpinner"
+ "Unknown push button order %{public}@, using the default order"
+ "UserIntentPhysicalButtonNormalizedCGRect"
+ "V68"
+ "biometryFailureAgeSeconds"
+ "com.apple.LocalAuthentication.DTO.FallbackEligibility"
+ "com.apple.LocalAuthentication.DTO.LostModeQueryResult"
+ "com.apple.LocalAuthentication.DTO.RatchetConfigAnomaly"
+ "confirmed"
+ "durationMs"
+ "isCollapsed"
+ "location"
+ "lost"
+ "no user intent physical button rect for display %ld (error %d)"
+ "outcome"
+ "push button order"
+ "reason"
+ "secondsSinceBoot"
+ "unexpected rect answer: %{public}@"
+ "unknown order: %d"
- "@\"NSDictionary\"8@?0"
- "Sent event: %s, payload: %@"
- "Stopped network monitoring"
```
