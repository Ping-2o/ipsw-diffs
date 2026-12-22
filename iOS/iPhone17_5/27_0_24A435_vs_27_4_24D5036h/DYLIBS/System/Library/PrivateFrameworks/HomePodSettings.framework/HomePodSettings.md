## HomePodSettings

> `/System/Library/PrivateFrameworks/HomePodSettings.framework/HomePodSettings`

```diff

-346.0.11.0.0
-  __TEXT.__text: 0x716f4
-  __TEXT.__objc_methlist: 0x1f7c
-  __TEXT.__const: 0x5250
-  __TEXT.__cstring: 0x2bb1
+346.30.10.0.0
+  __TEXT.__text: 0x74058
+  __TEXT.__objc_methlist: 0x210c
+  __TEXT.__const: 0x5430
+  __TEXT.__cstring: 0x2f91
   __TEXT.__oslogstring: 0x1119
   __TEXT.__ustring: 0x4
-  __TEXT.__gcc_except_tab: 0x1b0
-  __TEXT.__constg_swiftt: 0x175c
-  __TEXT.__swift5_typeref: 0x1b7b
-  __TEXT.__swift5_builtin: 0x28
-  __TEXT.__swift5_types: 0x170
+  __TEXT.__gcc_except_tab: 0x1c0
+  __TEXT.__constg_swiftt: 0x177c
+  __TEXT.__swift5_typeref: 0x1c0b
+  __TEXT.__swift5_builtin: 0x3c
+  __TEXT.__swift5_reflstr: 0xdf0
+  __TEXT.__swift5_fieldmd: 0x1618
+  __TEXT.__swift5_assocty: 0x3b8
+  __TEXT.__swift5_proto: 0x384
+  __TEXT.__swift5_types: 0x174
   __TEXT.__swift5_capture: 0xb08
-  __TEXT.__swift5_reflstr: 0xdc0
-  __TEXT.__swift5_assocty: 0x388
-  __TEXT.__swift5_fieldmd: 0x15fc
   __TEXT.__swift5_protos: 0x1c
-  __TEXT.__swift5_proto: 0x36c
   __TEXT.__swift_as_entry: 0x198
   __TEXT.__swift_as_ret: 0x170
   __TEXT.__swift_as_cont: 0x3cc
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__unwind_info: 0x2ad0
-  __TEXT.__eh_frame: 0x4900
+  __TEXT.__unwind_info: 0x2ba8
+  __TEXT.__eh_frame: 0x4970
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xa60
-  __DATA_CONST.__objc_classlist: 0x1c8
+  __DATA_CONST.__const: 0xb20
+  __DATA_CONST.__objc_classlist: 0x1d8
   __DATA_CONST.__objc_catlist: 0x18
-  __DATA_CONST.__objc_protolist: 0xd8
+  __DATA_CONST.__objc_protolist: 0xe0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xb20
-  __DATA_CONST.__objc_protorefs: 0x88
-  __DATA_CONST.__objc_superrefs: 0xa8
+  __DATA_CONST.__objc_selrefs: 0xbf0
+  __DATA_CONST.__objc_protorefs: 0x90
+  __DATA_CONST.__objc_superrefs: 0xb8
   __DATA_CONST.__objc_arraydata: 0x18
-  __DATA_CONST.__got: 0x4a8
-  __AUTH_CONST.__const: 0x3a78
-  __AUTH_CONST.__cfstring: 0x1220
-  __AUTH_CONST.__objc_const: 0x64b0
-  __AUTH_CONST.__objc_intobj: 0x90
+  __DATA_CONST.__got: 0x4c0
+  __AUTH_CONST.__const: 0x3aa0
+  __AUTH_CONST.__cfstring: 0x14c0
+  __AUTH_CONST.__objc_const: 0x6b48
+  __AUTH_CONST.__objc_intobj: 0xa8
   __AUTH_CONST.__objc_doubleobj: 0x60
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0xfc0
-  __AUTH.__objc_data: 0x1e20
+  __AUTH_CONST.__auth_got: 0xff0
+  __AUTH.__objc_data: 0x1ec0
   __AUTH.__data: 0xd68
-  __DATA.__objc_ivar: 0xc8
-  __DATA.__data: 0x1b58
-  __DATA.__bss: 0x6c10
+  __DATA.__objc_ivar: 0xe8
+  __DATA.__data: 0x1c18
+  __DATA.__bss: 0x6f10
   __DATA.__common: 0xb0
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 0B5CD699-C66A-3590-B6E4-E2FCA727ED63
-  Functions: 4057
-  Symbols:   2276
-  CStrings:  404
+  UUID: CF10E447-D1A6-3D1F-B83A-A60E7F258F24
+  Functions: 4138
+  Symbols:   2357
+  CStrings:  427
 
Symbols:
+ +[HPSFeatureStatus isHomePodSiriRestrictionsEnabled]
+ +[HPSHomeKitSettingHelper compatibleReadResult:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper compatibleReadResults:forClientKeyPaths:]
+ +[HPSHomeKitSettingHelper compatibleReadSetting:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper compatibleWriteSetting:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper fixUpAppleIntelligenceReportDuration:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper fixUpAssistantEnabled:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper fixUpAutoAdjustSiriVolumeEnabled:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper fixUpDisplayMediaVisualizerDefaultColor:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper fixUpDisplayMediaVisualizerVisualization:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper fixUpHoldDuration:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper fixUpIgnoreRepeat:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper fixUpSiriEnabled:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper fixUpSpeakingRate:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper fixUpTapAssistanceSelection:forClientKeyPath:]
+ +[HPSHomeKitSettingHelper fixUpTimeoutInterval:forClientKeyPath:]
+ +[HPSSiriRestrictions supportsSecureCoding]
+ -[HPSSiriRestrictions allowsBroadWorldKnowledge]
+ -[HPSSiriRestrictions allowsExplicitContent]
+ -[HPSSiriRestrictions allowsMathAssistance]
+ -[HPSSiriRestrictions allowsSafari]
+ -[HPSSiriRestrictions allowsWritingAssistance]
+ -[HPSSiriRestrictions description]
+ -[HPSSiriRestrictions encodeWithCoder:]
+ -[HPSSiriRestrictions initWithAllowsBroadWorldKnowledge:allowsWritingAssistance:allowsMathAssistance:reducesSensitiveContent:allowsExplicitContent:allowsSafari:limitsAdultWebsites:]
+ -[HPSSiriRestrictions initWithCoder:]
+ -[HPSSiriRestrictions limitsAdultWebsites]
+ -[HPSSiriRestrictions reducesSensitiveContent]
+ -[HPSSiriRestrictionsSession .cxx_destruct]
+ -[HPSSiriRestrictionsSession applySiriRestrictions:completionHandler:]
+ -[HPSSiriRestrictionsSession connection]
+ -[HPSSiriRestrictionsSession dealloc]
+ -[HPSSiriRestrictionsSession init]
+ -[HPSSiriRestrictionsSession setConnection:]
+ GCC_except_table53
+ GCC_except_table58
+ GCC_except_table67
+ GCC_except_table70
+ GCC_except_table73
+ GCC_except_table76
+ GCC_except_table95
+ _HPSKeyPathGroupRenderingMode
+ _HPSKeyPathMediaUI
+ _HPSKeyPathMediaUIDefaultColor
+ _HPSKeyPathPersonalSiriEnabled
+ _HPSKeyPathRearVolumeTrim
+ _HPSKeyPathSiriEnabled
+ _HPSKeyPathSpatializeStereoMedia
+ _HPSKeyPathSpatializeStereoMusic
+ _HPSKeyPathTouchEnabled
+ _HPSSiriRestrictionsConfigureXPCInterface
+ _OBJC_CLASS_$_HPSSiriRestrictions
+ _OBJC_CLASS_$_HPSSiriRestrictionsSession
+ _OBJC_IVAR_$_HPSSiriRestrictions._allowsBroadWorldKnowledge
+ _OBJC_IVAR_$_HPSSiriRestrictions._allowsExplicitContent
+ _OBJC_IVAR_$_HPSSiriRestrictions._allowsMathAssistance
+ _OBJC_IVAR_$_HPSSiriRestrictions._allowsSafari
+ _OBJC_IVAR_$_HPSSiriRestrictions._allowsWritingAssistance
+ _OBJC_IVAR_$_HPSSiriRestrictions._limitsAdultWebsites
+ _OBJC_IVAR_$_HPSSiriRestrictions._reducesSensitiveContent
+ _OBJC_IVAR_$_HPSSiriRestrictionsSession._connection
+ _OBJC_METACLASS_$_HPSSiriRestrictions
+ _OBJC_METACLASS_$_HPSSiriRestrictionsSession
+ __OBJC_$_CLASS_METHODS_HPSHomeKitSettingHelper(HomePodSettings)
+ __OBJC_$_CLASS_METHODS_HPSSiriRestrictions
+ __OBJC_$_CLASS_PROP_LIST_HPSSiriRestrictions
+ __OBJC_$_INSTANCE_METHODS_HPSSiriRestrictions
+ __OBJC_$_INSTANCE_METHODS_HPSSiriRestrictionsSession
+ __OBJC_$_INSTANCE_VARIABLES_HPSSiriRestrictions
+ __OBJC_$_INSTANCE_VARIABLES_HPSSiriRestrictionsSession
+ __OBJC_$_PROP_LIST_HPSSiriRestrictions
+ __OBJC_$_PROP_LIST_HPSSiriRestrictionsSession
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_HPSSiriRestrictionsProtocol
+ __OBJC_$_PROTOCOL_METHOD_TYPES_HPSSiriRestrictionsProtocol
+ __OBJC_$_PROTOCOL_REFS_HPSSiriRestrictionsProtocol
+ __OBJC_CLASS_PROTOCOLS_$_HPSSiriRestrictions
+ __OBJC_CLASS_RO_$_HPSSiriRestrictions
+ __OBJC_CLASS_RO_$_HPSSiriRestrictionsSession
+ __OBJC_LABEL_PROTOCOL_$_HPSSiriRestrictionsProtocol
+ __OBJC_METACLASS_RO_$_HPSSiriRestrictions
+ __OBJC_METACLASS_RO_$_HPSSiriRestrictionsSession
+ __OBJC_PROTOCOL_$_HPSSiriRestrictionsProtocol
+ __OBJC_PROTOCOL_REFERENCE_$_HPSSiriRestrictionsProtocol
+ ___67+[HPSHomeKitSettingHelper compatibleReadResults:forClientKeyPaths:]_block_invoke
+ ___70-[HPSSiriRestrictionsSession applySiriRestrictions:completionHandler:]_block_invoke
+ ___block_descriptor_48_e8_32s40bs_e17_v16?0"NSArray"8ls32l8s40l8
+ ___block_descriptor_48_e8_32s40bs_e17_v16?0"NSArray"8ls40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e17_v16?0"NSError"8ls32l8s40l8
+ ___block_descriptor_48_e8_32s40bs_e29_v24?0"NSArray"8"NSError"16ls40l8s32l8
+ ___block_descriptor_48_e8_32s40r_e32_v24?0"HPSSetting"8"NSError"16lr40l8s32l8
+ ___block_descriptor_64_e8_32s40s48r_e26_v32?0"HPSResult"8Q16^B24ls32l8r48l8s40l8
+ _associated conformance So10HPSKeyPathaSHSCSQ
+ _associated conformance So10HPSKeyPathas20_SwiftNewtypeWrapperSCSY
+ _associated conformance So10HPSKeyPathas20_SwiftNewtypeWrapperSCs35_HasCustomAnyHashableRepresentation
+ _objc_retainBlock
+ _swift_bridgeObjectRetain_n
+ _symbolic $ss21_ObjectiveCBridgeableP
+ _symbolic Say_____G So10HPSKeyPatha
+ _symbolic So10HPSSettingCm
+ _symbolic _____ So10HPSKeyPatha
+ _symbolic _____y_____G s23_ContiguousArrayStorageC So10HPSKeyPatha
+ _symbolic _____y_____SayABGG s18_DictionaryStorageC So10HPSKeyPatha
+ _symbolic _____y_____SbG s17_NativeDictionaryV So10HPSKeyPatha
+ _type_layout_string So10HPSKeyPatha
- +[HPSHomeKitSettingHelper compatibleReadResult:]
- +[HPSHomeKitSettingHelper compatibleReadResults:]
- +[HPSHomeKitSettingHelper compatibleReadSetting:]
- +[HPSHomeKitSettingHelper compatibleWriteSetting:]
- +[HPSHomeKitSettingHelper fixUpAppleIntelligenceReportDuration:]
- +[HPSHomeKitSettingHelper fixUpAutoAdjustSiriVolumeEnabled:]
- +[HPSHomeKitSettingHelper fixUpHoldDuration:]
- +[HPSHomeKitSettingHelper fixUpIgnoreRepeat:]
- +[HPSHomeKitSettingHelper fixUpSpeakingRate:]
- +[HPSHomeKitSettingHelper fixUpTapAssistanceSelection:]
- +[HPSHomeKitSettingHelper fixUpTimeoutInterval:]
- GCC_except_table51
- GCC_except_table56
- GCC_except_table65
- GCC_except_table68
- GCC_except_table71
- GCC_except_table74
- GCC_except_table93
- __OBJC_$_CLASS_METHODS_HPSHomeKitSettingHelper
- ___49+[HPSHomeKitSettingHelper compatibleReadResults:]_block_invoke
- ___block_descriptor_40_e8_32bs_e17_v16?0"NSArray"8ls32l8
- ___block_descriptor_40_e8_32r_e32_v24?0"HPSSetting"8"NSError"16lr32l8
- ___block_descriptor_56_e8_32s40r_e26_v32?0"HPSResult"8Q16^B24lr40l8s32l8
CStrings:
+ " should not be a "
+ "+[HPSHomeKitSettingHelper compatibleReadSetting:forClientKeyPath:]"
+ "+[HPSHomeKitSettingHelper compatibleWriteSetting:forClientKeyPath:]"
+ "<%@: worldKnowledge=%d writing=%d math=%d reduceSensitive=%d explicit=%d safari=%d limitAdult=%d>"
+ "HomePodSiriRestrictions"
+ "allowsBroadWorldKnowledge"
+ "allowsExplicitContent"
+ "allowsMathAssistance"
+ "allowsSafari"
+ "allowsWritingAssistance"
+ "audio.GroupRenderingMode"
+ "audio.RearVolumeTrim"
+ "audio.spatializeStereoMedia"
+ "audio.spatializeStereoMusic"
+ "fixUpAppleIntelligenceReportDuration:forClientKeyPath:"
+ "fixUpAssistantEnabled:forClientKeyPath:"
+ "fixUpAutoAdjustSiriVolumeEnabled:forClientKeyPath:"
+ "fixUpDisplayMediaVisualizerDefaultColor:forClientKeyPath:"
+ "fixUpDisplayMediaVisualizerVisualization:forClientKeyPath:"
+ "fixUpHoldDuration:forClientKeyPath:"
+ "fixUpIgnoreRepeat:forClientKeyPath:"
+ "fixUpSiriEnabled:forClientKeyPath:"
+ "fixUpSpeakingRate:forClientKeyPath:"
+ "fixUpTapAssistanceSelection:forClientKeyPath:"
+ "fixUpTimeoutInterval:forClientKeyPath:"
+ "limitsAdultWebsites"
+ "reducesSensitiveContent"
+ "root.display.touchAndVisualization.interaction.touchEnabled"
+ "root.display.touchAndVisualization.mediaVisualizer.defaultColor"
+ "root.display.touchAndVisualization.mediaVisualizer.visualization"
+ "root.siri.personalSiriEnabled"
+ "root.siri.siriEnabled"
- "+[HPSHomeKitSettingHelper compatibleReadSetting:]"
- "+[HPSHomeKitSettingHelper compatibleWriteSetting:]"
- "fixUpAppleIntelligenceReportDuration:"
- "fixUpAutoAdjustSiriVolumeEnabled:"
- "fixUpHoldDuration:"
- "fixUpIgnoreRepeat:"
- "fixUpSpeakingRate:"
- "fixUpTapAssistanceSelection:"
- "fixUpTimeoutInterval:"
```
