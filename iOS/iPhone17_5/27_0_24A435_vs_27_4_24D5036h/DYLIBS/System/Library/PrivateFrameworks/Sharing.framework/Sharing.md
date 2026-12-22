## Sharing

> `/System/Library/PrivateFrameworks/Sharing.framework/Sharing`

```diff

-2131.10.1.2.11
-  __TEXT.__text: 0x39906c
-  __TEXT.__objc_methlist: 0x1521c
-  __TEXT.__const: 0x25634
-  __TEXT.__cstring: 0x3b535
-  __TEXT.__gcc_except_tab: 0x35f0
-  __TEXT.__oslogstring: 0xc2d3
+2131.40.1.0.0
+  __TEXT.__text: 0x3add68
+  __TEXT.__objc_methlist: 0x15524
+  __TEXT.__const: 0x266f4
+  __TEXT.__cstring: 0x3bda5
+  __TEXT.__gcc_except_tab: 0x3690
+  __TEXT.__oslogstring: 0xcd6b
   __TEXT.__dlopen_cstrs: 0x687
   __TEXT.__ustring: 0xf0
-  __TEXT.__swift5_typeref: 0x97bc
-  __TEXT.__constg_swiftt: 0x81cc
-  __TEXT.__swift5_reflstr: 0x43e2
-  __TEXT.__swift5_fieldmd: 0x7b08
+  __TEXT.__swift5_typeref: 0x9b8e
+  __TEXT.__constg_swiftt: 0x84ec
+  __TEXT.__swift5_reflstr: 0x4a02
+  __TEXT.__swift5_fieldmd: 0x7fc4
   __TEXT.__swift5_builtin: 0x230
-  __TEXT.__swift5_assocty: 0x1280
-  __TEXT.__swift5_capture: 0x32f8
-  __TEXT.__swift5_protos: 0x28
-  __TEXT.__swift5_proto: 0x1f44
-  __TEXT.__swift5_types: 0xa8c
-  __TEXT.__swift_as_entry: 0x4b8
-  __TEXT.__swift_as_ret: 0x498
-  __TEXT.__swift_as_cont: 0xcc8
+  __TEXT.__swift5_assocty: 0x1410
+  __TEXT.__swift5_capture: 0x33e8
+  __TEXT.__swift5_protos: 0x2c
+  __TEXT.__swift5_proto: 0x2030
+  __TEXT.__swift5_types: 0xad0
+  __TEXT.__swift_as_entry: 0x4c8
+  __TEXT.__swift_as_ret: 0x4a8
+  __TEXT.__swift_as_cont: 0xd00
   __TEXT.__swift5_mpenum: 0xd0
-  __TEXT.__unwind_info: 0xf0a0
-  __TEXT.__eh_frame: 0x1033c
+  __TEXT.__unwind_info: 0xf6d0
+  __TEXT.__eh_frame: 0x10664
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x7998
-  __DATA_CONST.__objc_classlist: 0x9d0
+  __DATA_CONST.__const: 0x7cc8
+  __DATA_CONST.__objc_classlist: 0x9f0
   __DATA_CONST.__objc_catlist: 0x30
   __DATA_CONST.__objc_protolist: 0x420
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x9b98
+  __DATA_CONST.__objc_selrefs: 0x9d68
   __DATA_CONST.__objc_protorefs: 0x208
   __DATA_CONST.__objc_classrefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x558
   __DATA_CONST.__objc_arraydata: 0x448
-  __DATA_CONST.__got: 0x13f0
-  __AUTH_CONST.__const: 0x1c2e8
-  __AUTH_CONST.__cfstring: 0x137a0
-  __AUTH_CONST.__objc_const: 0x3c840
+  __DATA_CONST.__got: 0x1438
+  __AUTH_CONST.__const: 0x1d1e8
+  __AUTH_CONST.__cfstring: 0x13b20
+  __AUTH_CONST.__objc_const: 0x3d230
   __AUTH_CONST.__weak_auth_got: 0x10
   __AUTH_CONST.__objc_intobj: 0x660
   __AUTH_CONST.__objc_dictobj: 0x5c8
   __AUTH_CONST.__objc_arrayobj: 0xc0
-  __AUTH_CONST.__auth_got: 0x2c08
-  __AUTH.__objc_data: 0x7940
-  __AUTH.__data: 0x4ee0
-  __DATA.__objc_ivar: 0x25b4
-  __DATA.__data: 0xd210
-  __DATA.__bss: 0x3fbd0
+  __AUTH_CONST.__auth_got: 0x2cd0
+  __AUTH.__objc_data: 0x3f60
+  __AUTH.__data: 0x3c78
+  __DATA.__objc_ivar: 0x25ec
+  __DATA.__data: 0xd540
+  __DATA.__bss: 0x41480
   __DATA.__common: 0x160
-  __DATA_DIRTY.__objc_data: 0x1080
-  __DATA_DIRTY.__data: 0x300
+  __DATA_DIRTY.__objc_data: 0x4c80
+  __DATA_DIRTY.__data: 0x1940
   __DATA_DIRTY.__bss: 0xc8
   __DATA_DIRTY.__common: 0x60
   - /System/Library/Frameworks/Accounts.framework/Accounts

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: C23528B4-BE89-32FB-A2F2-ED7F910656F3
-  Functions: 24869
-  Symbols:   20537
-  CStrings:  8974
+  UUID: D52AEAE8-8CF7-333A-8EF9-8FB236DF9329
+  Functions: 25530
+  Symbols:   20754
+  CStrings:  9102
 
Symbols:
+ +[SFCollaborationRouteEvent eventName]
+ +[SFCollaborationRouteEvent routeCodeForActivityType:]
+ +[SFCollaborationUtilities _applyScreeningDisclosureFooterToShareOptions:]
+ +[SFCollaborationUtilities _resolveShareOptionsForSWCollaborationShareOptions:itemProvider:completionHandler:]
+ +[SFCollaborationUtilities addParticipantsAllowedForURL:share:auditToken:completionHandler:]
+ +[SFCollaborationUtilities applyScreeningDisclosureToShareOptions:forFileURL:completionHandler:]
+ +[SFCollaborationUtilities requiresScreeningDisclosureForShare:inContainerID:]
+ -[NSURL(Sharing) sf_hasSchemeIn:]
+ -[SFAutoUnlockManager _enableAutoUnlockWithDevice:passcode:passcodeRef:]
+ -[SFAutoUnlockManager _releasePairingContextForDevice:]
+ -[SFAutoUnlockManager enableAutoUnlockWithDevice:passcodeRef:]
+ -[SFAutoUnlockManager pairingLAContexts]
+ -[SFAutoUnlockNotificationModel authToken]
+ -[SFAutoUnlockNotificationModel setAuthToken:]
+ -[SFCollaborationCloudSharingRequest auditToken]
+ -[SFCollaborationCloudSharingRequest privacyChangeSource]
+ -[SFCollaborationCloudSharingRequest setAuditToken:]
+ -[SFCollaborationCloudSharingRequest setPrivacyChangeSource:]
+ -[SFCollaborationItem optionsChangedFromPopup]
+ -[SFCollaborationItem setOptionsChangedFromPopup:]
+ -[SFCollaborationPerformer _failIfMetadataLoadFailed]
+ -[SFCollaborationPerformer _isOptionsLoadInFlightForItem:]
+ -[SFCollaborationPerformer _performAfterOptionsCheck]
+ -[SFCollaborationPerformer _requiresScreeningDisclosureForShare:]
+ -[SFCollaborationPerformer _stopForHandOff]
+ -[SFCollaborationPerformer _stopWaitingForOptionsLoad]
+ -[SFCollaborationPerformer _submitRouteEventIfNeededWithOutcome:error:]
+ -[SFCollaborationPerformer _suppressRouteEvent]
+ -[SFCollaborationPerformer dealloc]
+ -[SFCollaborationPerformer didReportRouteEvent]
+ -[SFCollaborationPerformer isWaitingForOptionsLoad]
+ -[SFCollaborationPerformer observable:didChange:]
+ -[SFCollaborationPerformer performStartTicks]
+ -[SFCollaborationPerformer reportCreationFailureWithError:]
+ -[SFCollaborationPerformer routeItemType]
+ -[SFCollaborationPerformer setDidReportRouteEvent:]
+ -[SFCollaborationPerformer setIsWaitingForOptionsLoad:]
+ -[SFCollaborationPerformer setPerformStartTicks:]
+ -[SFCollaborationPerformer setRouteItemType:]
+ -[SFCollaborationRouteEvent .cxx_destruct]
+ -[SFCollaborationRouteEvent activityType]
+ -[SFCollaborationRouteEvent errorCode]
+ -[SFCollaborationRouteEvent errorDomain]
+ -[SFCollaborationRouteEvent eventPayload]
+ -[SFCollaborationRouteEvent hostAppBundleID]
+ -[SFCollaborationRouteEvent itemType]
+ -[SFCollaborationRouteEvent outcome]
+ -[SFCollaborationRouteEvent setActivityType:]
+ -[SFCollaborationRouteEvent setErrorCode:]
+ -[SFCollaborationRouteEvent setErrorDomain:]
+ -[SFCollaborationRouteEvent setHostAppBundleID:]
+ -[SFCollaborationRouteEvent setItemType:]
+ -[SFCollaborationRouteEvent setOutcome:]
+ -[SFCollaborationRouteEvent setWaitMs:]
+ -[SFCollaborationRouteEvent submitEvent]
+ -[SFCollaborationRouteEvent waitMs]
+ -[SFCompanionManager currentRendezvousName]
+ GCC_except_table117
+ GCC_except_table118
+ GCC_except_table119
+ GCC_except_table124
+ GCC_except_table126
+ GCC_except_table128
+ GCC_except_table173
+ GCC_except_table182
+ GCC_except_table183
+ GCC_except_table184
+ GCC_except_table191
+ GCC_except_table192
+ GCC_except_table58
+ GCC_except_table62
+ GCC_except_table71
+ GCC_except_table72
+ GCC_except_table77
+ GCC_except_table90
+ GCC_except_table93
+ GCC_except_table95
+ GCC_except_table97
+ _NSSelectorFromString
+ _OBJC_CLASS_$_SFAirDropInvocationsFetchTTRInactivityNudgeOptOut
+ _OBJC_CLASS_$_SFAirDropInvocationsSetTTRInactivityNudgeOptOut
+ _OBJC_CLASS_$_SFCollaborationRouteEvent
+ _OBJC_IVAR_$_SFAutoUnlockManager._pairingLAContexts
+ _OBJC_IVAR_$_SFAutoUnlockNotificationModel._authToken
+ _OBJC_IVAR_$_SFCollaborationCloudSharingRequest._auditToken
+ _OBJC_IVAR_$_SFCollaborationCloudSharingRequest._privacyChangeSource
+ _OBJC_IVAR_$_SFCollaborationItem._optionsChangedFromPopup
+ _OBJC_IVAR_$_SFCollaborationPerformer._didReportRouteEvent
+ _OBJC_IVAR_$_SFCollaborationPerformer._isWaitingForOptionsLoad
+ _OBJC_IVAR_$_SFCollaborationPerformer._performStartTicks
+ _OBJC_IVAR_$_SFCollaborationPerformer._routeItemType
+ _OBJC_IVAR_$_SFCollaborationRouteEvent._activityType
+ _OBJC_IVAR_$_SFCollaborationRouteEvent._errorCode
+ _OBJC_IVAR_$_SFCollaborationRouteEvent._errorDomain
+ _OBJC_IVAR_$_SFCollaborationRouteEvent._hostAppBundleID
+ _OBJC_IVAR_$_SFCollaborationRouteEvent._itemType
+ _OBJC_IVAR_$_SFCollaborationRouteEvent._outcome
+ _OBJC_IVAR_$_SFCollaborationRouteEvent._waitMs
+ _OBJC_METACLASS_$_SFAirDropInvocationsFetchTTRInactivityNudgeOptOut
+ _OBJC_METACLASS_$_SFAirDropInvocationsSetTTRInactivityNudgeOptOut
+ _OBJC_METACLASS_$_SFCollaborationRouteEvent
+ _SFCloudSharingPrivacyChangeSourceClass
+ _SFCompleteShare
+ _SFDeviceIsIPhoneDuoDevice
+ _SFIsDeviceHomeAccessory
+ _SFIsDeviceHomeAccessory.onceToken
+ _SFIsDeviceHomeAccessory.result
+ _SFShouldPrintSensitiveData
+ _SFShouldPrintSensitiveData.onceToken
+ _SFShouldPrintSensitiveData.sensitive
+ _SFStringForSensitiveData
+ _SFStringsForSensitiveData
+ __CLASS_METHODS_SFAirDropInvocationsFetchTTRInactivityNudgeOptOut
+ __CLASS_METHODS_SFAirDropInvocationsSetTTRInactivityNudgeOptOut
+ __CLASS_PROPERTIES_SFAirDropInvocationsFetchTTRInactivityNudgeOptOut
+ __CLASS_PROPERTIES_SFAirDropInvocationsSetTTRInactivityNudgeOptOut
+ __DATA_SFAirDropInvocationsFetchTTRInactivityNudgeOptOut
+ __DATA_SFAirDropInvocationsSetTTRInactivityNudgeOptOut
+ __DATA__TtC7Sharing19SFAccessReportStore
+ __INSTANCE_METHODS_SFAirDropInvocationsFetchTTRInactivityNudgeOptOut
+ __INSTANCE_METHODS_SFAirDropInvocationsSetTTRInactivityNudgeOptOut
+ __IVARS__TtC7Sharing19SFAccessReportStore
+ __METACLASS_DATA_SFAirDropInvocationsFetchTTRInactivityNudgeOptOut
+ __METACLASS_DATA_SFAirDropInvocationsSetTTRInactivityNudgeOptOut
+ __METACLASS_DATA__TtC7Sharing19SFAccessReportStore
+ __OBJC_$_CLASS_METHODS_SFCollaborationRouteEvent
+ __OBJC_$_CLASS_PROP_LIST_SFCollaborationRouteEvent
+ __OBJC_$_INSTANCE_METHODS_SFCollaborationRouteEvent
+ __OBJC_$_INSTANCE_VARIABLES_SFCollaborationRouteEvent
+ __OBJC_$_PROP_LIST_SFCollaborationRouteEvent
+ __OBJC_CLASS_PROTOCOLS_$_SFCollaborationPerformer
+ __OBJC_CLASS_PROTOCOLS_$_SFCollaborationRouteEvent
+ __OBJC_CLASS_RO_$_SFCollaborationRouteEvent
+ __OBJC_METACLASS_RO_$_SFCollaborationRouteEvent
+ ___110+[SFCollaborationUtilities _resolveShareOptionsForSWCollaborationShareOptions:itemProvider:completionHandler:]_block_invoke
+ ___110+[SFCollaborationUtilities _resolveShareOptionsForSWCollaborationShareOptions:itemProvider:completionHandler:]_block_invoke_2
+ ___43-[SFCompanionManager currentRendezvousName]_block_invoke
+ ___52-[_SFFPShareCollaborationItem _loadMetadataIfNeeded]_block_invoke_4
+ ___52-[_SFFPShareCollaborationItem _loadMetadataIfNeeded]_block_invoke_5
+ ___53-[SFCollaborationPerformer _performAfterOptionsCheck]_block_invoke
+ ___53-[SFCollaborationPerformer _performAfterOptionsCheck]_block_invoke_2
+ ___54-[SFCollaborationPerformer _stopWaitingForOptionsLoad]_block_invoke
+ ___72-[SFAutoUnlockManager _enableAutoUnlockWithDevice:passcode:passcodeRef:]_block_invoke
+ ___72-[SFAutoUnlockManager _enableAutoUnlockWithDevice:passcode:passcodeRef:]_block_invoke_2
+ ___72-[SFAutoUnlockManager _enableAutoUnlockWithDevice:passcode:passcodeRef:]_block_invoke_3
+ ___72-[SFAutoUnlockManager _enableAutoUnlockWithDevice:passcode:passcodeRef:]_block_invoke_4
+ ___72-[SFAutoUnlockManager _enableAutoUnlockWithDevice:passcode:passcodeRef:]_block_invoke_5
+ ___74+[SFCollaborationUtilities _applyScreeningDisclosureFooterToShareOptions:]_block_invoke
+ ___92+[SFCollaborationUtilities addParticipantsAllowedForURL:share:auditToken:completionHandler:]_block_invoke
+ ___96+[SFCollaborationUtilities applyScreeningDisclosureToShareOptions:forFileURL:completionHandler:]_block_invoke
+ ___SFIsDeviceHomeAccessory_block_invoke
+ ___SFShouldPrintSensitiveData_block_invoke
+ ___block_descriptor_40_e8_32bs_e30_v16?0"CKContainerSetupInfo"8ls32l8
+ ___block_descriptor_40_e8_32bs_e83_v40?0"<SFCompanionServiceManagerProtocol>"8"NSString"16"NSString"24"NSError"32ls32l8
+ ___block_descriptor_40_e8_32s_e39_B32?0"_SWCollaborationOption"8Q16^B24ls32l8
+ ___block_descriptor_40_e8_32s_e83_v40?0"<SFCompanionServiceManagerProtocol>"8"NSString"16"NSString"24"NSError"32ls32l8
+ ___block_descriptor_48_e8_32s40r_e18_v16?0"NSString"8lr40l8s32l8
+ ___block_descriptor_48_e8_32s40s_e45_v24?0"SFCollaborationMetadata"8"NSError"16ls32l8s40l8
+ ___block_descriptor_56_e8_32s40bs_e29_v24?0"CKShare"8"NSError"16ls32l8s40l8
+ ___block_descriptor_56_e8_32s40bs_e42_v24?0"CKShare"8"CKContainerSetupInfo"16ls32l8s40l8
+ ___block_descriptor_56_e8_32s40bs_e5_v8?0ls40l8s32l8
+ ___block_descriptor_64_e8_32s40s48bs_e5_v8?0ls48l8s32l8s40l8
+ ___block_descriptor_65_e8_32s40s48s_e20_v20?0B8"NSError"12ls32l8s40l8s48l8
+ ___block_descriptor_65_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48bs_e45_v24?0"<NSItemProviderReading>"8"NSError"16ls32l8s40l8s48l8
+ ___swift__destructor.448Tm
+ ___swift_closure_destructor.1067Tm
+ ___swift_closure_destructor.323Tm
+ ___swift_closure_destructor.663Tm
+ ___unnamed_72
+ __xpc_type_array
+ _associated conformance 7Sharing14SFAccessReportV10CodingKeys33_3BDD3C3E45FF7210A0FA925F88A08251LLOSHAASQ
+ _associated conformance 7Sharing14SFAccessReportV10CodingKeys33_3BDD3C3E45FF7210A0FA925F88A08251LLOs0D3KeyAAs23CustomStringConvertible
+ _associated conformance 7Sharing14SFAccessReportV10CodingKeys33_3BDD3C3E45FF7210A0FA925F88A08251LLOs0D3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 7Sharing14SFAccessReportVSHAASQ
+ _associated conformance 7Sharing14SFAccessReportVSLAASQ
+ _associated conformance 7Sharing15TapToRadarDraftV0bcD5ErrorO10Foundation09LocalizedF0AAs0F0
+ _associated conformance 7Sharing15TapToRadarDraftV0bcD5ErrorOSHAASQ
+ _associated conformance 7Sharing15TapToRadarDraftV11DeviceClassOSHAASQ
+ _associated conformance 7Sharing15TapToRadarDraftV14ClassificationOSHAASQ
+ _associated conformance 7Sharing15TapToRadarDraftV15AutoDiagnosticsOSHAASQ
+ _associated conformance 7Sharing15TapToRadarDraftV15ReproducibilityOSHAASQ
+ _associated conformance 7Sharing15TapToRadarDraftV22RemoteDeviceSelectionsVSHAASQ
+ _associated conformance 7Sharing15TapToRadarDraftV22RemoteDeviceSelectionsVs10SetAlgebraAASQ
+ _associated conformance 7Sharing15TapToRadarDraftV22RemoteDeviceSelectionsVs10SetAlgebraAAs25ExpressibleByArrayLiteral
+ _associated conformance 7Sharing15TapToRadarDraftV22RemoteDeviceSelectionsVs9OptionSetAASY
+ _associated conformance 7Sharing15TapToRadarDraftV22RemoteDeviceSelectionsVs9OptionSetAAs0J7Algebra
+ _associated conformance 7Sharing15TapToRadarDraftV9ComponentVSHAASQ
+ _associated conformance 7Sharing19SFClientAccessLevelV10CapabilityOSHAASQ
+ _associated conformance 7Sharing19SFClientAccessLevelV10CapabilityOs12CaseIterableAA8AllCasessAFP_Sl
+ _associated conformance 7Sharing20SFAirDropInvocationsO27SetTTRInactivityNudgeOptOutCAA22SFXPCInvocableProtocolAA10ParametersAaFP_SE
+ _associated conformance 7Sharing20SFAirDropInvocationsO27SetTTRInactivityNudgeOptOutCAA22SFXPCInvocableProtocolAA10ParametersAaFP_Se
+ _associated conformance 7Sharing20SFAirDropInvocationsO27SetTTRInactivityNudgeOptOutCAA22SFXPCInvocableProtocolAA8ResponseAaFP_SE
+ _associated conformance 7Sharing20SFAirDropInvocationsO27SetTTRInactivityNudgeOptOutCAA22SFXPCInvocableProtocolAA8ResponseAaFP_Se
+ _associated conformance 7Sharing20SFAirDropInvocationsO29FetchTTRInactivityNudgeOptOutCAA22SFXPCInvocableProtocolAA10ParametersAaFP_SE
+ _associated conformance 7Sharing20SFAirDropInvocationsO29FetchTTRInactivityNudgeOptOutCAA22SFXPCInvocableProtocolAA10ParametersAaFP_Se
+ _associated conformance 7Sharing20SFAirDropInvocationsO29FetchTTRInactivityNudgeOptOutCAA22SFXPCInvocableProtocolAA8ResponseAaFP_SE
+ _associated conformance 7Sharing20SFAirDropInvocationsO29FetchTTRInactivityNudgeOptOutCAA22SFXPCInvocableProtocolAA8ResponseAaFP_Se
+ _associated conformance 7Sharing9URLSchemeVSHAASQ
+ _associated conformance 7Sharing9URLSchemeVs26ExpressibleByStringLiteralAA0eF4TypesADP_s01_cd7BuiltineF0
+ _associated conformance 7Sharing9URLSchemeVs26ExpressibleByStringLiteralAAs0cd23ExtendedGraphemeClusterF0
+ _associated conformance 7Sharing9URLSchemeVs33ExpressibleByUnicodeScalarLiteralAA0efG4TypesADP_s01_cd7BuiltinefG0
+ _associated conformance 7Sharing9URLSchemeVs43ExpressibleByExtendedGraphemeClusterLiteralAA0efgH4TypesADP_s01_cd7BuiltinefgH0
+ _associated conformance 7Sharing9URLSchemeVs43ExpressibleByExtendedGraphemeClusterLiteralAAs0cd13UnicodeScalarH0
+ _generic environment 7Sharing21URLParameterEncodableRzl
+ _keypath_set.118Tm
+ _os_variant_has_internal_content
+ _swift_getAtKeyPath
+ _symbolic $s7Sharing21URLParameterEncodableP
+ _symbolic $ss26ExpressibleByStringLiteralP
+ _symbolic $ss33ExpressibleByUnicodeScalarLiteralP
+ _symbolic $ss43ExpressibleByExtendedGraphemeClusterLiteralP
+ _symbolic SDySSShy_____GG 7Sharing14SFAccessReportV
+ _symbolic SaySiG
+ _symbolic Say_____G 7Sharing15TapToRadarDraftV11DeviceClassO
+ _symbolic Say_____G 7Sharing19SFClientAccessLevelV10CapabilityO
+ _symbolic Shy_____G 7Sharing14SFAccessReportV
+ _symbolic _____ 7Sharing12URLParameterV
+ _symbolic _____ 7Sharing14SFAccessReportV
+ _symbolic _____ 7Sharing14SFAccessReportV10CodingKeys33_3BDD3C3E45FF7210A0FA925F88A08251LLO
+ _symbolic _____ 7Sharing15TapToRadarDraftV
+ _symbolic _____ 7Sharing15TapToRadarDraftV0bcD5ErrorO
+ _symbolic _____ 7Sharing15TapToRadarDraftV11DeviceClassO
+ _symbolic _____ 7Sharing15TapToRadarDraftV14ClassificationO
+ _symbolic _____ 7Sharing15TapToRadarDraftV15AutoDiagnosticsO
+ _symbolic _____ 7Sharing15TapToRadarDraftV15ReproducibilityO
+ _symbolic _____ 7Sharing15TapToRadarDraftV22RemoteDeviceSelectionsV
+ _symbolic _____ 7Sharing15TapToRadarDraftV9ComponentV
+ _symbolic _____ 7Sharing19SFAccessReportStoreC
+ _symbolic _____ 7Sharing19SFClientAccessLevelV10CapabilityO
+ _symbolic _____ 7Sharing20SFAirDropInvocationsO27SetTTRInactivityNudgeOptOutC
+ _symbolic _____ 7Sharing20SFAirDropInvocationsO29FetchTTRInactivityNudgeOptOutC
+ _symbolic _____ 7Sharing9SFAirDropO17SenderDiagnosticsO
+ _symbolic _____ 7Sharing9URLSchemeV
+ _symbolic _____Sg 10Foundation12URLQueryItemV
+ _symbolic _____Sg 7Sharing15TapToRadarDraftV14ClassificationO
+ _symbolic _____Sg 7Sharing15TapToRadarDraftV15ReproducibilityO
+ _symbolic _____Sg 7Sharing15TapToRadarDraftV9ComponentV
+ _symbolic _____ySSG s11_SetStorageC
+ _symbolic _____ySSSgG 7Sharing12URLParameterV
+ _symbolic _____ySSShy_____GG s18_DictionaryStorageC 7Sharing14SFAccessReportV
+ _symbolic _____ySaySSGG 7Sharing12URLParameterV
+ _symbolic _____ySaySiGG 7Sharing12URLParameterV
+ _symbolic _____ySay_____GG 7Sharing12URLParameterV 10Foundation3URLV
+ _symbolic _____ySay_____GG 7Sharing12URLParameterV AA15TapToRadarDraftV11DeviceClassO
+ _symbolic _____ySbG 7Sharing12URLParameterV
+ _symbolic _____ySdG 7Sharing13SFUserDefaultC
+ _symbolic _____ySdG 7Sharing18AirDropUserDefaultC
+ _symbolic _____ySdSg_____G 7Combine19CurrentValueSubjectC s5NeverO
+ _symbolic _____y_____G 7Sharing12URLParameterV AA15TapToRadarDraftV15AutoDiagnosticsO
+ _symbolic _____y_____G 7Sharing12URLParameterV AA15TapToRadarDraftV22RemoteDeviceSelectionsV
+ _symbolic _____y_____G s11_SetStorageC 7Sharing14SFAccessReportV
+ _symbolic _____y_____G s22KeyedDecodingContainerV 7Sharing14SFAccessReportV10CodingKeys33_3BDD3C3E45FF7210A0FA925F88A08251LLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 7Sharing14SFAccessReportV10CodingKeys33_3BDD3C3E45FF7210A0FA925F88A08251LLO
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 10Foundation12URLQueryItemV
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 7Sharing19SFClientAccessLevelV10CapabilityO
+ _symbolic _____y_____G s23_ContiguousArrayStorageC s4Int8V
+ _symbolic _____y_____SgG 7Sharing12URLParameterV 10Foundation4DateV
+ _symbolic _____y_____SgG 7Sharing12URLParameterV AA15TapToRadarDraftV14ClassificationO
+ _symbolic _____y_____SgG 7Sharing12URLParameterV AA15TapToRadarDraftV15ReproducibilityO
+ _sysctlbyname
+ _type_layout_string 7Sharing14SFAccessReportV
+ _type_layout_string 7Sharing15TapToRadarDraftV22RemoteDeviceSelectionsV
+ _type_layout_string 7Sharing15TapToRadarDraftV9ComponentV
+ _type_layout_string 7Sharing9URLSchemeV
+ _xpc_type_get_name
- +[SFCollaborationUtilities addParticipantsAllowedForURL:share:completionHandler:]
- +[SFCompanionService serviceFromDictionary:]
- -[SFCompanionManager deviceName]
- -[SFCompanionManager setDeviceName:]
- -[SFCompanionService deviceName]
- -[SFCompanionService setDeviceName:]
- GCC_except_table105
- GCC_except_table106
- GCC_except_table107
- GCC_except_table112
- GCC_except_table114
- GCC_except_table115
- GCC_except_table116
- GCC_except_table166
- GCC_except_table168
- GCC_except_table170
- GCC_except_table171
- GCC_except_table178
- GCC_except_table179
- GCC_except_table38
- GCC_except_table44
- GCC_except_table54
- GCC_except_table56
- GCC_except_table73
- GCC_except_table81
- GCC_except_table84
- GCC_except_table88
- _OBJC_IVAR_$_SFCompanionManager._deviceName
- _OBJC_IVAR_$_SFCompanionService._deviceName
- ___59-[SFAutoUnlockManager enableAutoUnlockWithDevice:passcode:]_block_invoke
- ___59-[SFAutoUnlockManager enableAutoUnlockWithDevice:passcode:]_block_invoke_2
- ___59-[SFAutoUnlockManager enableAutoUnlockWithDevice:passcode:]_block_invoke_3
- ___59-[SFAutoUnlockManager enableAutoUnlockWithDevice:passcode:]_block_invoke_4
- ___59-[SFAutoUnlockManager enableAutoUnlockWithDevice:passcode:]_block_invoke_5
- ___59-[SFAutoUnlockManager enableAutoUnlockWithDevice:passcode:]_block_invoke_6
- ___63-[SFCollaborationPerformer _performWithAddParticipantsAllowed:]_block_invoke
- ___63-[SFCollaborationPerformer _performWithAddParticipantsAllowed:]_block_invoke_2
- ___81+[SFCollaborationUtilities addParticipantsAllowedForURL:share:completionHandler:]_block_invoke
- ___block_descriptor_40_e8_32bs_e96_v48?0"<SFCompanionServiceManagerProtocol>"8"NSString"16"NSString"24"NSString"32"NSError"40ls32l8
- ___block_descriptor_40_e8_32s_e45_v24?0"SFCollaborationMetadata"8"NSError"16ls32l8
- ___block_descriptor_40_e8_32s_e96_v48?0"<SFCompanionServiceManagerProtocol>"8"NSString"16"NSString"24"NSString"32"NSError"40ls32l8
- ___block_descriptor_56_e8_32s40bs_e45_v24?0"<NSItemProviderReading>"8"NSError"16ls32l8s40l8
- ___swift__destructor.431Tm
- ___swift_closure_destructor.1003Tm
- ___swift_closure_destructor.254Tm
- ___swift_closure_destructor.599Tm
- ___unnamed_68
- _kSFCompanionServiceDeviceNameKey
- _keypath_set.105Tm
CStrings:
+ " - pinPairingRequired "
+ "### Ignoring CLI mode / forced PIN from unauthenticated PreAuth on non-internal build\n"
+ "%@: cannot set allowsAccessRequests:%s, share options have not loaded"
+ "%@: cannot set isPublicCollaboration:%s, share options have not loaded"
+ "%{public}@ advertisement request for %{public}@ succeeded"
+ "%{public}@ dispatching advertisement request for %{public}@ failed (%@)"
+ "%{public}@ dispatching request to advertise %{public}@"
+ "%~@"
+ "(null)"
+ "-1"
+ "Access report store was already empty"
+ "AccessReports.plist"
+ "Add item not allowed, collaboration is public"
+ "AirDropTTRInactivityNudgeOptOut"
+ "AudioAccessory11,1"
+ "B32@?0@\"_SWCollaborationOption\"8Q16^B24"
+ "B525"
+ "B525ish"
+ "CallbackIdentifier"
+ "Cannot create sharing URL because calling process %@ has no access to file %@"
+ "Cannot request sharing URL because calling process %@ has no access to file %@"
+ "Cannot request whether add participants is allowed because calling process %@ has no access to file %@"
+ "Cleared the access report store"
+ "CloudKit"
+ "Collaboration Performer for item %@ resuming after options loaded"
+ "Collaboration Performer for item %@ resuming without options after loading finished"
+ "Collaboration Performer for item %@ waiting for options to load before performing"
+ "Collaboration: error fetching existing share for screening disclosure, error:%@"
+ "Collaboration: privacyChangeSource:%ld selectorSupported:%d selector:%@"
+ "Collaboration: transport warning gate shouldShowAlert:%d transportSupportsAddingParticipants:%d addParticipantsAllowed:%d canShowShareOptions:%d sharingExp:%d activityType:%@"
+ "CollaborationContactHandles"
+ "CollaborationGroupChatID"
+ "ComponentVersion"
+ "Crash/Hang/Data Loss"
+ "ERROR_MESSAGE_FILE_NO_ACCESS"
+ "Enhancement"
+ "Error retrieving proxy object. Returned values (proxy = %@, deviceID = %@, deviceIP = %@, error = %@)"
+ "ExtensionIdentifiers"
+ "Failed to clear the access report store {error: %@}"
+ "Failed to launch Tap-to-Radar"
+ "Failed to persist the access report store {error: %@}"
+ "Failed to read the access report store -- starting empty {error: %@}"
+ "Feature (New)"
+ "FindMyProxyOptedIn"
+ "Handing off to Manage Share, not reporting a collaboration route"
+ "HomeAccessory"
+ "HomeKitPrimaryResident"
+ "I Didn't Try"
+ "IncludeDevicePrefixInTitle"
+ "J510"
+ "K114"
+ "K116"
+ "LiveActivitiesQFA"
+ "Loaded the access report store {entitlements: %ld}"
+ "Mac17,10"
+ "Mac17,11"
+ "Mac17,12"
+ "Mac17,13"
+ "Mac17,5"
+ "Mac18,1"
+ "Mac18,2"
+ "Mac18,3"
+ "Mac18,4"
+ "MacBookNeo"
+ "MenuBar"
+ "MusicHandoffScan"
+ "No Sharing container -- this report will be filed again after a restart"
+ "No access report store yet -- starting empty"
+ "No manager proxy when asking for rendezvous name"
+ "Not Applicable"
+ "Options group:%@ has no options left after removing anyone-with-link"
+ "Other Bug"
+ "Performance"
+ "Power"
+ "ProximityServiceThirdPartyHomeSetup"
+ "QUICHTTPPerf server is internal-only; refusing to start listener on a customer build"
+ "QUICHTTPPerf server is not available on this build"
+ "Rarely"
+ "RemoteAttachments"
+ "Removing anyone-with-link option from options group:%@"
+ "Report collaboration route: %{public}@"
+ "SFCompanionService (serviceType = %@, deviceID = %@, managerID = %@, identifier = %@)"
+ "SHARE_OPTIONS_ANYONE_WITH_LINK_FOOTER"
+ "SHARE_OPTIONS_ANYONE_WITH_LINK_FOOTER_LEARN_MORE"
+ "Screening disclosure %{public}s for share %@ (isNewShare: %d, hasBeenScreened: %d)"
+ "Screening disclosure not required for share %@: container %{public}@ does not support screening"
+ "Screening disclosure not required for share %@: sharing compliance is disabled"
+ "Security"
+ "Serious Bug"
+ "Sometimes"
+ "Stop Collaboration creation for collaboration item %@ to hand off to Manage Share"
+ "Tap-to-Radar isn't supported on this platform"
+ "Task"
+ "Timed out asking for rendezvous name"
+ "UI/Usability"
+ "Unable"
+ "Unable to construct URL from query items"
+ "Vision"
+ "WarpShockwaveEffectDuration_connectionHint"
+ "WarpShockwaveEffectDuration_shockwave"
+ "WarpShockwaveEffectTransitionSpeed"
+ "[%{public}@] Did send payload to %{public}@ for activity identifier %@. Handled: %{public}@"
+ "[%{public}@] Dispatching payload request to %{public}@ for %{public}@"
+ "[%{public}@] Found device %{public}@. Handled:%{public}@"
+ "[%{public}@] Lost device %{public}@. Handled:%{public}@"
+ "[%{public}@] Received advertisement %{public}@. Handled:%{public}@"
+ "[%{public}@] Received payload request from %{public}@ for %{public}@"
+ "[%{public}@] Received payload request from %{public}@ for %{public}@. Handled: %{public}@"
+ "all"
+ "allowRestrictedBoop"
+ "canShowShareOptions:no, the share options are read-only"
+ "com.apple.clouddocs"
+ "com.apple.private.airdrop.client"
+ "com.apple.private.airdrop.internal"
+ "com.apple.private.airdrop.settings"
+ "com.apple.private.sharing.account-state"
+ "com.apple.private.sharing.continuity-streams"
+ "com.apple.private.sharing.hotspot"
+ "com.apple.sharing.collaborationRoute"
+ "continuityStreams"
+ "createSFNodeKindsFromXPCArray: expected an XPC array, got %{public}s"
+ "createSFNodeKindsFromXPCArray: skipping unknown kind %ld at array index %ld"
+ "footerLinkText"
+ "footerLinkURL"
+ "footerVisibleOptionIdentifiers"
+ "full-log-archive"
+ "getSFNodeKindForIndex: index %ld out of range (count %ld)"
+ "https://support.apple.com/149168?cid=mc-ols-icloud-article_149168-ios_ipados-62028290"
+ "hw.machine"
+ "iCloudSharingCompliance"
+ "iPad19,1"
+ "iPad19,2"
+ "iPhone18Pro"
+ "iPhone19,4"
+ "iPhoneDuo"
+ "itemType"
+ "kern.osversion"
+ "log-archive-only"
+ "not required"
+ "outcome"
+ "privacyChangeSource"
+ "privateLoggingEnabled"
+ "required"
+ "route"
+ "setFooterLinkText:"
+ "setFooterLinkURL:"
+ "setFooterVisibleOptionIdentifiers:"
+ "skips-local-sysdiagnose-only"
+ "sysdiagnose-only"
+ "v40@?0@\"<SFCompanionServiceManagerProtocol>\"8@\"NSString\"16@\"NSString\"24@\"NSError\"32"
+ "waitMs"
+ "yyyy.MM.dd_HH-mm-ss"
- " - receiverTLSCertDigest "
- " - senderTLSCertDigest "
- "%@ advertisement request for %@ succeeded"
- "%@ dispatching advertisement request for %@ failed (%@)"
- "%@ dispatching request to advertise %@"
- "DeviceID"
- "Error retrieving proxy object. Returned values (proxy = %@, deviceName = %@, deviceID = %@, deviceIP = %@, error = %@)"
- "IPAddress"
- "ManagerID"
- "SFCompanionService (serviceType = %@, deviceName = %@, deviceID = %@, managerID = %@, identifier = %@)"
- "ServiceIdentifier"
- "V63"
- "V64"
- "[%@] Did send payload to %@ for activity identifier %@. Handled: %@"
- "[%@] Dispatching payload request to %@ for %@"
- "[%@] Found device %@. Handled:%@"
- "[%@] Lost device %@. Handled:%@"
- "[%@] Received advertisement %@. Handled:%@"
- "[%@] Received payload request from %@ for %@"
- "[%@] Received payload request from %@ for %@. Handled: %@"
- "device_name"
- "receiverTLSCertDigest"
- "senderTLSCertDigest"
- "v48@?0@\"<SFCompanionServiceManagerProtocol>\"8@\"NSString\"16@\"NSString\"24@\"NSString\"32@\"NSError\"40"
```
