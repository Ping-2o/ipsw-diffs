## AccessibilitySharedSupport

> `/System/Library/PrivateFrameworks/AccessibilitySharedSupport.framework/AccessibilitySharedSupport`

```diff

-591.4.5.0.0
-  __TEXT.__text: 0x17e4f4
-  __TEXT.__objc_methlist: 0x5734
-  __TEXT.__const: 0x206d8
-  __TEXT.__dlopen_cstrs: 0x211
-  __TEXT.__swift5_typeref: 0x69ea
-  __TEXT.__constg_swiftt: 0x600c
-  __TEXT.__swift5_reflstr: 0x2de6
-  __TEXT.__swift5_fieldmd: 0x5898
+591.4.24.0.0
+  __TEXT.__text: 0x18c1b0
+  __TEXT.__objc_methlist: 0x58bc
+  __TEXT.__const: 0x21298
+  __TEXT.__dlopen_cstrs: 0x25c
+  __TEXT.__swift5_typeref: 0x6d0e
+  __TEXT.__constg_swiftt: 0x6308
+  __TEXT.__swift5_reflstr: 0x2ec6
+  __TEXT.__swift5_fieldmd: 0x5aa8
   __TEXT.__swift5_builtin: 0x230
   __TEXT.__swift5_assocty: 0x528
-  __TEXT.__swift5_proto: 0x1e54
-  __TEXT.__swift5_types: 0x9c4
-  __TEXT.__cstring: 0x897f
+  __TEXT.__swift5_proto: 0x1edc
+  __TEXT.__swift5_types: 0xa10
+  __TEXT.__cstring: 0x8d40
   __TEXT.__swift5_protos: 0x88
-  __TEXT.__swift_as_entry: 0x20c
-  __TEXT.__swift_as_ret: 0x4f0
-  __TEXT.__swift_as_cont: 0x724
-  __TEXT.__swift5_capture: 0xbac
-  __TEXT.__oslogstring: 0x51c5
+  __TEXT.__swift_as_entry: 0x22c
+  __TEXT.__swift_as_ret: 0x52c
+  __TEXT.__swift_as_cont: 0x764
+  __TEXT.__swift5_capture: 0xcb0
+  __TEXT.__oslogstring: 0x54dc
   __TEXT.__swift5_mpenum: 0xc8
-  __TEXT.__gcc_except_tab: 0x116c
+  __TEXT.__gcc_except_tab: 0x11f4
   __TEXT.__ustring: 0x182
-  __TEXT.__unwind_info: 0x6b00
-  __TEXT.__eh_frame: 0x9014
+  __TEXT.__unwind_info: 0x6f00
+  __TEXT.__eh_frame: 0x9564
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x17f8
-  __DATA_CONST.__objc_classlist: 0x300
+  __DATA_CONST.__const: 0x18b0
+  __DATA_CONST.__objc_classlist: 0x318
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0x108
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3b08
+  __DATA_CONST.__objc_selrefs: 0x3c98
   __DATA_CONST.__objc_protorefs: 0x58
-  __DATA_CONST.__objc_superrefs: 0x188
-  __DATA_CONST.__objc_arraydata: 0x478
-  __DATA_CONST.__got: 0xd58
-  __AUTH_CONST.__const: 0x18108
-  __AUTH_CONST.__cfstring: 0x4d40
-  __AUTH_CONST.__objc_const: 0x9ce0
-  __AUTH_CONST.__objc_arrayobj: 0x1b0
-  __AUTH_CONST.__objc_intobj: 0xa20
+  __DATA_CONST.__objc_superrefs: 0x190
+  __DATA_CONST.__objc_arraydata: 0x440
+  __DATA_CONST.__got: 0xd78
+  __AUTH_CONST.__const: 0x19318
+  __AUTH_CONST.__cfstring: 0x4e40
+  __AUTH_CONST.__objc_const: 0xa078
+  __AUTH_CONST.__objc_arrayobj: 0x198
+  __AUTH_CONST.__objc_intobj: 0x978
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__objc_floatobj: 0x1c0
-  __AUTH_CONST.__auth_got: 0x1b58
-  __AUTH.__objc_data: 0x1b80
-  __AUTH.__data: 0x1820
-  __DATA.__objc_ivar: 0x580
-  __DATA.__data: 0x6580
-  __DATA.__bss: 0x3cfc0
+  __AUTH_CONST.__auth_got: 0x1b78
+  __AUTH.__objc_data: 0x1bd0
+  __AUTH.__data: 0x1960
+  __DATA.__objc_ivar: 0x5a4
+  __DATA.__data: 0x6790
+  __DATA.__bss: 0x3e110
   __DATA.__common: 0x30
   __DATA_DIRTY.__objc_data: 0xc8
-  __DATA_DIRTY.__data: 0x50
+  __DATA_DIRTY.__data: 0x40
   __DATA_DIRTY.__common: 0x18
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 12134
-  Symbols:   6763
-  CStrings:  1645
+  Functions: 12493
+  Symbols:   6940
+  CStrings:  1693
 
Symbols:
+ +[AXHingePoseMonitor isAvailable]
+ +[AXHingePoseMonitor sharedMonitor]
+ -[AXHingePoseMonitor .cxx_destruct]
+ -[AXHingePoseMonitor _angleDidUpdate:]
+ -[AXHingePoseMonitor _deliverAngle:]
+ -[AXHingePoseMonitor _deliverMagicPose:toObservers:]
+ -[AXHingePoseMonitor _deliverPosture:]
+ -[AXHingePoseMonitor _init]
+ -[AXHingePoseMonitor _isMonitoringForTesting]
+ -[AXHingePoseMonitor _isObserving:]
+ -[AXHingePoseMonitor _magicPoseDidUpdate:error:]
+ -[AXHingePoseMonitor _notifyObservers:usingBlock:]
+ -[AXHingePoseMonitor _observersRespondingToSelector:]
+ -[AXHingePoseMonitor _observersSnapshot]
+ -[AXHingePoseMonitor _recalculateMagicPose]
+ -[AXHingePoseMonitor _resetInitialPose]
+ -[AXHingePoseMonitor _resolveInitialPose:posture:]
+ -[AXHingePoseMonitor _startSourceUpdates]
+ -[AXHingePoseMonitor _startUpdates]
+ -[AXHingePoseMonitor _stopSourceUpdates]
+ -[AXHingePoseMonitor _stopUpdatesIfUnobserved]
+ -[AXHingePoseMonitor _stopUpdates]
+ -[AXHingePoseMonitor _updateWithAngleDegrees:]
+ -[AXHingePoseMonitor _updateWithHingePosture:tabletopPose:tabletopPoseKnown:deviceOrientationPose:]
+ -[AXHingePoseMonitor addObserver:]
+ -[AXHingePoseMonitor angleDegrees]
+ -[AXHingePoseMonitor currentMagicPose]
+ -[AXHingePoseMonitor currentPosture]
+ -[AXHingePoseMonitor isAngleValid]
+ -[AXHingePoseMonitor removeObserver:]
+ -[AXSSDialectMap hash]
+ GCC_except_table1005
+ GCC_except_table1033
+ GCC_except_table1048
+ GCC_except_table1056
+ GCC_except_table1058
+ GCC_except_table1069
+ GCC_except_table1071
+ GCC_except_table1075
+ GCC_except_table1077
+ GCC_except_table1087
+ GCC_except_table1109
+ GCC_except_table1110
+ GCC_except_table1123
+ GCC_except_table1132
+ GCC_except_table1133
+ GCC_except_table1142
+ GCC_except_table1146
+ GCC_except_table1148
+ GCC_except_table1223
+ GCC_except_table1500
+ GCC_except_table1542
+ GCC_except_table1546
+ GCC_except_table1630
+ GCC_except_table1660
+ GCC_except_table1761
+ GCC_except_table1762
+ GCC_except_table1764
+ GCC_except_table1900
+ GCC_except_table1909
+ GCC_except_table1913
+ GCC_except_table1920
+ GCC_except_table1933
+ GCC_except_table1941
+ GCC_except_table1963
+ GCC_except_table642
+ GCC_except_table665
+ GCC_except_table687
+ GCC_except_table689
+ GCC_except_table693
+ GCC_except_table697
+ GCC_except_table858
+ GCC_except_table892
+ GCC_except_table898
+ GCC_except_table900
+ GCC_except_table988
+ _AXHingeFoldAxisForMagicPose
+ _AXSSDeviceHasTouchID
+ _AXSSDeviceIsPebble
+ _AXSSDeviceSiriUsesIntelligenceMode
+ _AXSSResolvedDeviceSymbolName
+ _AXSSSymbolNameOfCurrentDeviceForState
+ _AXSSSymbolNameOfCurrentDeviceForState._alternateSymbolName
+ _AXSSSymbolNameOfCurrentDeviceForState._defaultSymbolName
+ _AXSSSymbolNameOfCurrentDeviceForState.alternateOnceToken
+ _AXSSSymbolNameOfCurrentDeviceForState.defaultOnceToken
+ _AXSSTypeOfCurrentDevice._type
+ _AXSSTypeOfCurrentDevice.onceToken
+ _AXSSUncachedSymbolNameOfCurrentDeviceForState
+ _CoreMotionLibraryCore.frameworkLibrary
+ _MGGetStringAnswer
+ _OBJC_CLASS_$_AXHingePoseMonitor
+ _OBJC_CLASS_$_AXMVisionAnalysisOptions
+ _OBJC_CLASS_$_AXMVoiceOverVisionEngine
+ _OBJC_CLASS_$_NSOperationQueue
+ _OBJC_IVAR_$_AXHingePoseMonitor._angleManager
+ _OBJC_IVAR_$_AXHingePoseMonitor._currentMagicPose
+ _OBJC_IVAR_$_AXHingePoseMonitor._fusionInput
+ _OBJC_IVAR_$_AXHingePoseMonitor._hasResolvedPose
+ _OBJC_IVAR_$_AXHingePoseMonitor._isMonitoring
+ _OBJC_IVAR_$_AXHingePoseMonitor._magicPoseManager
+ _OBJC_IVAR_$_AXHingePoseMonitor._observers
+ _OBJC_IVAR_$_AXHingePoseMonitor._observersAwaitingInitialPose
+ _OBJC_IVAR_$_AXHingePoseMonitor._observersLock
+ _OBJC_METACLASS_$_AXHingePoseMonitor
+ __AXHingeFuseMagicPose
+ __DATA__TtC26AccessibilitySharedSupport21AXNamedPeopleDetector
+ __DATA__TtCC26AccessibilitySharedSupport21AXNamedPeopleDetector12PendingNames
+ __IVARS__TtC26AccessibilitySharedSupport21AXNamedPeopleDetector
+ __IVARS__TtCC26AccessibilitySharedSupport21AXNamedPeopleDetector12PendingNames
+ __METACLASS_DATA__TtC26AccessibilitySharedSupport21AXNamedPeopleDetector
+ __METACLASS_DATA__TtCC26AccessibilitySharedSupport21AXNamedPeopleDetector12PendingNames
+ __OBJC_$_CLASS_METHODS_AXHingePoseMonitor
+ __OBJC_$_CLASS_PROP_LIST_AXHingePoseMonitor
+ __OBJC_$_INSTANCE_METHODS_AXHingePoseMonitor
+ __OBJC_$_INSTANCE_VARIABLES_AXHingePoseMonitor
+ __OBJC_$_PROP_LIST_AXHingePoseMonitor
+ __OBJC_CLASS_RO_$_AXHingePoseMonitor
+ __OBJC_METACLASS_RO_$_AXHingePoseMonitor
+ ___34-[AXHingePoseMonitor addObserver:]_block_invoke
+ ___35+[AXHingePoseMonitor sharedMonitor]_block_invoke
+ ___36-[AXHingePoseMonitor _deliverAngle:]_block_invoke
+ ___37-[AXHingePoseMonitor removeObserver:]_block_invoke
+ ___38-[AXHingePoseMonitor _deliverPosture:]_block_invoke
+ ___41-[AXHingePoseMonitor _startSourceUpdates]_block_invoke
+ ___41-[AXHingePoseMonitor _startSourceUpdates]_block_invoke_2
+ ___50-[AXHingePoseMonitor _notifyObservers:usingBlock:]_block_invoke
+ ___52-[AXHingePoseMonitor _deliverMagicPose:toObservers:]_block_invoke
+ ___AXSSSymbolNameOfCurrentDeviceForState_block_invoke
+ ___AXSSSymbolNameOfCurrentDeviceForState_block_invoke_2
+ ___AXSSTypeOfCurrentDevice_block_invoke
+ ___CoreMotionLibraryCore_block_invoke
+ ___block_descriptor_40_e8_32w_e17_v16?0"CMAngle"8lw32l8
+ ___block_descriptor_40_e8_32w_e38_v24?0"CMMagicPoseEvent"8"NSError"16lw32l8
+ ___block_descriptor_48_e8_32s_e31_v16?0"<AXHingePoseObserver>"8ls32l8
+ ___getAXDeviceSiriUsesIntelligenceModeSymbolLoc_block_invoke
+ ___getAXDeviceSupportsReachabilitySymbolLoc_block_invoke
+ ___getCMAngleManagerClass_block_invoke
+ ___getCMMagicPoseManagerClass_block_invoke
+ ___swift_closure_destructor.213Tm
+ ___swift_closure_destructor.375Tm
+ ___swift_closure_destructor.411Tm
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO015AppSwitcherLeftF0VSHAASQ
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO015AppSwitcherLeftF10CodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLOs0I3KeyAAs23CustomStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO015AppSwitcherLeftF10CodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLOs0I3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO016AppSwitcherRightF0VSHAASQ
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO016AppSwitcherRightF10CodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLOs0I3KeyAAs23CustomStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO016AppSwitcherRightF10CodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLOs0I3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO14BackCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLOs0G3KeyAAs23CustomStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO14BackCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLOs0G3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO16ReachabilityLeftVSHAASQ
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO17ReachabilityRightVSHAASQ
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO26ReachabilityLeftCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLOs0H3KeyAAs23CustomStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO26ReachabilityLeftCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLOs0H3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO27ReachabilityRightCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLOs0H3KeyAAs23CustomStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO27ReachabilityRightCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLOs0H3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A12SystemActionO4BackVSHAASQ
+ _associated conformance 26AccessibilitySharedSupport0A13FeatureActionO12HeadTrackingVSHAASQ
+ _associated conformance 26AccessibilitySharedSupport0A13FeatureActionO14TypingFeedbackVSHAASQ
+ _associated conformance 26AccessibilitySharedSupport0A13FeatureActionO22HeadTrackingCodingKeys33_7A566DE212540C966677D3839125655FLLOs0H3KeyAAs23CustomStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A13FeatureActionO22HeadTrackingCodingKeys33_7A566DE212540C966677D3839125655FLLOs0H3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A13FeatureActionO24TypingFeedbackCodingKeys33_7A566DE212540C966677D3839125655FLLOs0H3KeyAAs23CustomStringConvertible
+ _associated conformance 26AccessibilitySharedSupport0A13FeatureActionO24TypingFeedbackCodingKeys33_7A566DE212540C966677D3839125655FLLOs0H3KeyAAs28CustomDebugStringConvertible
+ _audit_stringCoreMotion
+ _getAXDeviceSiriUsesIntelligenceModeSymbolLoc.ptr
+ _getAXDeviceSupportsReachabilitySymbolLoc.ptr
+ _getCMAngleManagerClass
+ _getCMAngleManagerClass.softClass
+ _getCMMagicPoseManagerClass
+ _getCMMagicPoseManagerClass.softClass
+ _sharedMonitor.monitor
+ _sharedMonitor.onceToken
+ _swift_release_x3
+ _swift_task_isCancelledWithFlags
+ _symbolic $s26AccessibilitySharedSupport0A20AssistiveTouchActionO04MenuF0O6DeviceV13ResolvedStateP
+ _symbolic SDySS_____G 26AccessibilitySharedSupport0A12ShortcutInfoV
+ _symbolic ScCySo15AXMVisionResultCSg_____G s5NeverO
+ _symbolic ScTySo15AXMVisionResultCSg_____G s5NeverO
+ _symbolic ScTyyt_____G s5NeverO
+ _symbolic ShySSG
+ _symbolic So15AXMVisionResultCSg
+ _symbolic So15AXMVisionResultCSgIeAgHr_
+ _symbolic So24AXMVisionAnalysisOptionsC
+ _symbolic So24AXMVoiceOverVisionEngineC
+ _symbolic So7CIImageC
+ _symbolic _____ 26AccessibilitySharedSupport0A12SystemActionO015AppSwitcherLeftF0V
+ _symbolic _____ 26AccessibilitySharedSupport0A12SystemActionO015AppSwitcherLeftF10CodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____ 26AccessibilitySharedSupport0A12SystemActionO016AppSwitcherRightF0V
+ _symbolic _____ 26AccessibilitySharedSupport0A12SystemActionO016AppSwitcherRightF10CodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____ 26AccessibilitySharedSupport0A12SystemActionO14BackCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____ 26AccessibilitySharedSupport0A12SystemActionO16ReachabilityLeftV
+ _symbolic _____ 26AccessibilitySharedSupport0A12SystemActionO17ReachabilityRightV
+ _symbolic _____ 26AccessibilitySharedSupport0A12SystemActionO26ReachabilityLeftCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____ 26AccessibilitySharedSupport0A12SystemActionO27ReachabilityRightCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____ 26AccessibilitySharedSupport0A12SystemActionO4BackV
+ _symbolic _____ 26AccessibilitySharedSupport0A13FeatureActionO12HeadTrackingV
+ _symbolic _____ 26AccessibilitySharedSupport0A13FeatureActionO14TypingFeedbackV
+ _symbolic _____ 26AccessibilitySharedSupport0A13FeatureActionO22HeadTrackingCodingKeys33_7A566DE212540C966677D3839125655FLLO
+ _symbolic _____ 26AccessibilitySharedSupport0A13FeatureActionO24TypingFeedbackCodingKeys33_7A566DE212540C966677D3839125655FLLO
+ _symbolic _____ 26AccessibilitySharedSupport0A15ShortcutChangesV
+ _symbolic _____ 26AccessibilitySharedSupport0A15ShortcutTrackerV
+ _symbolic _____ 26AccessibilitySharedSupport21AXNamedPeopleDetectorC
+ _symbolic _____ 26AccessibilitySharedSupport21AXNamedPeopleDetectorC12PendingNamesC
+ _symbolic _____ So11CVBufferRefa
+ _symbolic _____Iegn_ 26AccessibilitySharedSupport0A15ShortcutChangesV
+ _symbolic _____XDXMT 26AccessibilitySharedSupport21AXNamedPeopleDetectorC
+ _symbolic ______p 26AccessibilitySharedSupport0A20AssistiveTouchActionO04MenuF0O6DeviceV13ResolvedStateP
+ _symbolic ______pSg 26AccessibilitySharedSupport0A20AssistiveTouchActionO04MenuF0O6DeviceV13ResolvedStateP
+ _symbolic _____ySS______tG s23_ContiguousArrayStorageC 26AccessibilitySharedSupport0D12ShortcutInfoV
+ _symbolic _____ySbG 2os21OSAllocatedUnfairLockV
+ _symbolic _____ySb_____G s13ManagedBufferCsRi__rlE So16os_unfair_lock_sV
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26AccessibilitySharedSupport0D12SystemActionO015AppSwitcherLeftI10CodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26AccessibilitySharedSupport0D12SystemActionO016AppSwitcherRightI10CodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26AccessibilitySharedSupport0D12SystemActionO14BackCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26AccessibilitySharedSupport0D12SystemActionO26ReachabilityLeftCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26AccessibilitySharedSupport0D12SystemActionO27ReachabilityRightCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26AccessibilitySharedSupport0D13FeatureActionO22HeadTrackingCodingKeys33_7A566DE212540C966677D3839125655FLLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 26AccessibilitySharedSupport0D13FeatureActionO24TypingFeedbackCodingKeys33_7A566DE212540C966677D3839125655FLLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26AccessibilitySharedSupport0D12SystemActionO015AppSwitcherLeftI10CodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26AccessibilitySharedSupport0D12SystemActionO016AppSwitcherRightI10CodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26AccessibilitySharedSupport0D12SystemActionO14BackCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26AccessibilitySharedSupport0D12SystemActionO26ReachabilityLeftCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26AccessibilitySharedSupport0D12SystemActionO27ReachabilityRightCodingKeys33_3BD9F8F3A30BDD71BA99D49F4E197118LLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26AccessibilitySharedSupport0D13FeatureActionO22HeadTrackingCodingKeys33_7A566DE212540C966677D3839125655FLLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 26AccessibilitySharedSupport0D13FeatureActionO24TypingFeedbackCodingKeys33_7A566DE212540C966677D3839125655FLLO
+ _symbolic _____ytIegnr_ 26AccessibilitySharedSupport0A15ShortcutChangesV
+ _symbolic _____yy_____ScMYccSg_____G s13ManagedBufferCsRi__rlE 26AccessibilitySharedSupport0C15ShortcutChangesV So16os_unfair_lock_sV
+ _type_layout_string 26AccessibilitySharedSupport0A15ShortcutChangesV
+ _type_layout_string 26AccessibilitySharedSupport0A15ShortcutTrackerV
+ _type_layout_string 26AccessibilitySharedSupport0A20AssistiveTouchActionO04MenuF0O6DeviceV
- GCC_except_table1004
- GCC_except_table1032
- GCC_except_table1047
- GCC_except_table1063
- GCC_except_table1065
- GCC_except_table1070
- GCC_except_table1072
- GCC_except_table1076
- GCC_except_table1098
- GCC_except_table1099
- GCC_except_table1100
- GCC_except_table1101
- GCC_except_table1121
- GCC_except_table1131
- GCC_except_table1135
- GCC_except_table1137
- GCC_except_table1212
- GCC_except_table1489
- GCC_except_table1531
- GCC_except_table1535
- GCC_except_table1619
- GCC_except_table1649
- GCC_except_table1843
- GCC_except_table1852
- GCC_except_table1856
- GCC_except_table1863
- GCC_except_table1876
- GCC_except_table1884
- GCC_except_table1906
- GCC_except_table641
- GCC_except_table664
- GCC_except_table686
- GCC_except_table688
- GCC_except_table692
- GCC_except_table696
- GCC_except_table857
- GCC_except_table891
- GCC_except_table897
- GCC_except_table899
- GCC_except_table987
- _AXAccessibilityBundlesDirectory
- _AXSSArrangementGestures.arrangementGestures
- _AXSSArrangementGestures.onceToken
- _AXSSSymbolNameOfCurrentDevice._symbolName
- ___AXSSArrangementGestures_block_invoke
- ___swift_closure_destructor.212Tm
- ___swift_closure_destructor.371Tm
- ___swift_closure_destructor.410Tm
- _symbolic $s26AccessibilitySharedSupport03PopA14ResolvedActionP
- _symbolic Say_____GIegg_ 26AccessibilitySharedSupport0A12ShortcutInfoV
- _symbolic Say_____GytIegnr_ 26AccessibilitySharedSupport0A12ShortcutInfoV
- _symbolic _____yySay_____GScMYccSg_____G s13ManagedBufferCsRi__rlE 26AccessibilitySharedSupport0C12ShortcutInfoV So16os_unfair_lock_sV
- _type_layout_string 26AccessibilitySharedSupport0A20AssistiveTouchActionO04MenuF0O24ToggleNubbitPositionLockV
CStrings:
+ " recognizedTextIdle="
+ "ARRANGEMENT_APP_SWITCHER_LEFT"
+ "ARRANGEMENT_APP_SWITCHER_RIGHT"
+ "AXDeviceSiriUsesIntelligenceMode"
+ "AXDeviceSupportsReachability"
+ "AXHingePoseMonitor"
+ "Automatic endpoint did fire. Ending transcription. %{public}s"
+ "CMAngleManager"
+ "CMMagicPoseManager"
+ "Hinge pose changed: %{public}@ -> %{public}@ (angle %.1f, posture %ld)"
+ "Hinge pose monitoring started (angle: %{public}@, MagicPose: %{public}@)"
+ "Hinge pose monitoring stopped"
+ "Hinge pose observer added: %{public}@ (%lu observers)"
+ "Hinge pose observer removed (%lu observers)"
+ "Hinge pose resolved: %{public}@ (angle %.1f, posture %ld)"
+ "MagicPose update failed: %{public}@"
+ "Named-people: detection timed out after %fs; describing without names."
+ "Named-people: detection trigger error: %@"
+ "Named-people: engine has no image node."
+ "Named-people: no photo library URL; skipping."
+ "ProductType"
+ "REACHABILITY_LEFT"
+ "REACHABILITY_RIGHT"
+ "ThinningProductType"
+ "[DeviceIcon] productType=%{public}@ thinningProductType=%{public}@ -> %{public}@"
+ "[DeviceIcon] resolved device symbol for state=%ld: %{public}@"
+ "ambiguous"
+ "appSwitcherLeftApp"
+ "appSwitcherRightApp"
+ "apps.iphone.duo.assistive.access"
+ "axaction.device.upsidedown.duo"
+ "book.upsidedown"
+ "camera.viewfinder"
+ "character.cursor.ibeam"
+ "chevron.backward"
+ "iphone.app.switcher"
+ "iphone.duo.closed.landscape.left"
+ "iphone.duo.closed.landscape.right"
+ "laptop"
+ "laptop.upsidedown"
+ "reachabilityLeft"
+ "reachabilityRight"
+ "rectangle.lefthalf.inset.filled.arrow.left"
+ "rectangle.portrait.lefthalf.inset.filled"
+ "rectangle.portrait.righthalf.inset.filled"
+ "rectangle.righthalf.inset.filled.arrow.right"
+ "softlink:o:path:/System/Library/Frameworks/CoreMotion.framework/CoreMotion"
+ "tent"
+ "touch-id"
+ "v16@?0@\"<AXHingePoseObserver>\"8"
+ "v16@?0@\"CMAngle\"8"
+ "v24@?0@\"CMMagicPoseEvent\"8@\"NSError\"16"
- "/SpringBoardPopFramework.axbundle"
- "UIReachability"
- "axaction.device.screenshot"
- "axaction.system.app.switcher"
```
