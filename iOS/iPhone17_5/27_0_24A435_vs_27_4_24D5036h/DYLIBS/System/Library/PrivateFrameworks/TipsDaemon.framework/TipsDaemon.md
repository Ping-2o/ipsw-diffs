## TipsDaemon

> `/System/Library/PrivateFrameworks/TipsDaemon.framework/TipsDaemon`

```diff

-866.0.0.0.0
-  __TEXT.__text: 0xa0878
-  __TEXT.__objc_methlist: 0x3898
-  __TEXT.__const: 0x3258
-  __TEXT.__oslogstring: 0x2474
-  __TEXT.__cstring: 0x428c
-  __TEXT.__gcc_except_tab: 0x1484
-  __TEXT.__swift5_typeref: 0x1182
-  __TEXT.__swift5_fieldmd: 0x988
-  __TEXT.__constg_swiftt: 0xeac
+866.4.2.0.0
+  __TEXT.__text: 0xa6ab8
+  __TEXT.__objc_methlist: 0x3b30
+  __TEXT.__const: 0x3408
+  __TEXT.__oslogstring: 0x2599
+  __TEXT.__cstring: 0x463c
+  __TEXT.__gcc_except_tab: 0x1608
+  __TEXT.__swift5_typeref: 0x11d2
+  __TEXT.__swift5_fieldmd: 0xa64
+  __TEXT.__constg_swiftt: 0x1038
   __TEXT.__swift5_builtin: 0xf0
-  __TEXT.__swift5_reflstr: 0x66e
+  __TEXT.__swift5_reflstr: 0x70e
   __TEXT.__swift5_assocty: 0x218
   __TEXT.__swift5_protos: 0xc
   __TEXT.__swift5_proto: 0x1dc
-  __TEXT.__swift5_types: 0x114
-  __TEXT.__swift5_capture: 0x740
-  __TEXT.__swift_as_entry: 0x140
-  __TEXT.__swift_as_ret: 0x208
-  __TEXT.__swift_as_cont: 0x430
+  __TEXT.__swift5_types: 0x130
+  __TEXT.__swift5_capture: 0x794
+  __TEXT.__swift_as_entry: 0x144
+  __TEXT.__swift_as_ret: 0x20c
+  __TEXT.__swift_as_cont: 0x43c
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__unwind_info: 0x2d30
-  __TEXT.__eh_frame: 0x4cd8
+  __TEXT.__unwind_info: 0x2ef0
+  __TEXT.__eh_frame: 0x4e48
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1eb0
-  __DATA_CONST.__objc_classlist: 0x530
+  __DATA_CONST.__const: 0x2020
+  __DATA_CONST.__objc_classlist: 0x580
   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2688
+  __DATA_CONST.__objc_selrefs: 0x27a0
   __DATA_CONST.__objc_protorefs: 0x18
-  __DATA_CONST.__objc_superrefs: 0x1b8
+  __DATA_CONST.__objc_superrefs: 0x1c0
   __DATA_CONST.__objc_arraydata: 0x78
-  __DATA_CONST.__got: 0xd18
-  __AUTH_CONST.__const: 0x2838
-  __AUTH_CONST.__cfstring: 0x2a40
-  __AUTH_CONST.__objc_const: 0x80f8
+  __DATA_CONST.__got: 0xd38
+  __AUTH_CONST.__const: 0x2968
+  __AUTH_CONST.__cfstring: 0x2c20
+  __AUTH_CONST.__objc_const: 0x8610
   __AUTH_CONST.__objc_intobj: 0x1c8
   __AUTH_CONST.__objc_arrayobj: 0xa8
-  __AUTH_CONST.__auth_got: 0x1238
-  __AUTH.__objc_data: 0xf00
-  __AUTH.__data: 0x50
-  __DATA.__objc_ivar: 0x220
-  __DATA.__data: 0x8b0
-  __DATA.__bss: 0x1d40
+  __AUTH_CONST.__auth_got: 0x1260
+  __AUTH.__objc_data: 0x14d0
+  __AUTH.__data: 0x140
+  __DATA.__objc_ivar: 0x224
+  __DATA.__data: 0x8d0
+  __DATA.__bss: 0x1d60
   __DATA.__common: 0x8
-  __DATA_DIRTY.__objc_data: 0x3420
-  __DATA_DIRTY.__data: 0x10c0
-  __DATA_DIRTY.__bss: 0x1d10
+  __DATA_DIRTY.__objc_data: 0x3428
+  __DATA_DIRTY.__data: 0x10b0
+  __DATA_DIRTY.__bss: 0x1d20
   __DATA_DIRTY.__common: 0x18
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/AppIntents.framework/AppIntents

   - /System/Library/PrivateFrameworks/BluetoothManager.framework/BluetoothManager
   - /System/Library/PrivateFrameworks/CarKit.framework/CarKit
   - /System/Library/PrivateFrameworks/CellularPlanManager.framework/CellularPlanManager
+  - /System/Library/PrivateFrameworks/EligibilityQuorum.framework/EligibilityQuorum
   - /System/Library/PrivateFrameworks/FamilyCircle.framework/FamilyCircle
   - /System/Library/PrivateFrameworks/FindMyDevice.framework/FindMyDevice
   - /System/Library/PrivateFrameworks/GenerativeModels.framework/GenerativeModels

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 6EB1E21D-0761-3347-95A9-3C5A8F66339F
-  Functions: 3315
-  Symbols:   3458
-  CStrings:  809
+  UUID: EEBB5C65-749F-3A4A-A272-4A19D1968311
+  Functions: 3459
+  Symbols:   3590
+  CStrings:  844
 
Symbols:
+ +[TPSCloudDeviceValidation homeViewDeviceInfoUsingDataSource:]
+ +[TPSRegulatoryImageInfoStore _createStoreDirectory]
+ +[TPSRegulatoryImageInfoStore _storeDirectoryURL]
+ +[TPSRegulatoryImageInfoStore loadImageInfos]
+ +[TPSRegulatoryImageInfoStore removeImageInfos]
+ +[TPSRegulatoryImageInfoStore saveImageInfos:]
+ +[TPSRegulatoryImageManager fetchAllDocumentsWithContentMapHash:documentsMap:deliveryInfoMap:standardELabelOnly:sessionIdentifier:completionHandler:]
+ +[TPSRegulatoryImageManager fetchELabelURLsForAccessoryModel:completion:]
+ +[TPSRegulatoryImageManager fetchMetaFromNetworkWithCompletion:]
+ +[TPSRegulatoryImageManager updateCachedStandardELabelInfos:]
+ +[TPSRegulatoryOnDemandFetcher _completeFetchGeneration:lightURL:darkURL:error:]
+ +[TPSRegulatoryOnDemandFetcher _errorWithCode:]
+ +[TPSRegulatoryOnDemandFetcher _fileURLInResults:interfaceStyle:]
+ +[TPSRegulatoryOnDemandFetcher _isCurrentFetchGeneration:]
+ +[TPSRegulatoryOnDemandFetcher _timeOutRequest:]
+ +[TPSRegulatoryOnDemandFetcher fetchLatestELabelURLsForCurrentDeviceWithTimeout:completion:]
+ +[TPSRegulatoryOnDemandFetcher initialize]
+ -[TPSBundleIdsCondition .cxx_destruct]
+ -[TPSBundleIdsCondition init]
+ -[TPSBundleIdsCondition requestingBundleId]
+ -[TPSBundleIdsCondition setRequestingBundleId:]
+ -[TPSBundleIdsCondition targetingValidations]
+ -[TPSDeliveryPrecondition applyRequestingBundleId:]
+ -[TPSPairedHomeAccessoryValidation validateWithCompletion:]
+ -[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:requestingBundleId:bgTaskEvent:completionHandler:]
+ -[TPSTipsManager processClientConditions:requestingBundleId:targetingCache:completionHandler:]
+ -[TPSTipsManager welcomeCollectionOverrideFromContentPackage:]
+ GCC_except_table123
+ GCC_except_table25
+ GCC_except_table37
+ GCC_except_table49
+ GCC_except_table58
+ GCC_except_table60
+ GCC_except_table63
+ GCC_except_table68
+ _HMHomeManagerHomeAccessoryAddedNotification
+ _NSURLIsExcludedFromBackupKey
+ _OBJC_CLASS_$_AFSiriAvailability
+ _OBJC_CLASS_$_NSKeyedArchiver
+ _OBJC_CLASS_$_TPSAudioIntelligenceEligibilityValidation
+ _OBJC_CLASS_$_TPSBundleIdsCondition
+ _OBJC_CLASS_$_TPSBundleIdsValidation
+ _OBJC_CLASS_$_TPSLiveRewindEligibilityValidation
+ _OBJC_CLASS_$_TPSPairedHomeAccessoryValidation
+ _OBJC_CLASS_$_TPSRegulatoryImageInfoStore
+ _OBJC_CLASS_$_TPSRegulatoryOnDemandFetcher
+ _OBJC_CLASS_$_TPSRolloutPercentageValidation
+ _OBJC_CLASS_$_TPSSiriAIWasEverAvailableValidation
+ _OBJC_CLASS_$_TPSSiriNotesEligibilityValidation
+ _OBJC_IVAR_$_TPSBundleIdsCondition._requestingBundleId
+ _OBJC_METACLASS_$_TPSAudioIntelligenceEligibilityValidation
+ _OBJC_METACLASS_$_TPSBundleIdsCondition
+ _OBJC_METACLASS_$_TPSBundleIdsValidation
+ _OBJC_METACLASS_$_TPSLiveRewindEligibilityValidation
+ _OBJC_METACLASS_$_TPSPairedHomeAccessoryValidation
+ _OBJC_METACLASS_$_TPSRegulatoryImageInfoStore
+ _OBJC_METACLASS_$_TPSRegulatoryOnDemandFetcher
+ _OBJC_METACLASS_$_TPSRolloutPercentageValidation
+ _OBJC_METACLASS_$_TPSSiriAIWasEverAvailableValidation
+ _OBJC_METACLASS_$_TPSSiriNotesEligibilityValidation
+ _TPSCloudDeviceIdentifierHomeView
+ _TPSCommonDefinesCollectionNameHardware
+ _TPSCommonDefinesCollectionOverrideMajorVersion
+ _TPSHMManagerHomeAccessoryAddedNotificationString
+ __DATA_TPSAudioIntelligenceEligibilityValidation
+ __DATA_TPSBundleIdsValidation
+ __DATA_TPSLiveRewindEligibilityValidation
+ __DATA_TPSRolloutPercentageValidation
+ __DATA_TPSSiriAIWasEverAvailableValidation
+ __DATA_TPSSiriNotesEligibilityValidation
+ __INSTANCE_METHODS_TPSAudioIntelligenceEligibilityValidation
+ __INSTANCE_METHODS_TPSBundleIdsValidation
+ __INSTANCE_METHODS_TPSLiveRewindEligibilityValidation
+ __INSTANCE_METHODS_TPSRolloutPercentageValidation
+ __INSTANCE_METHODS_TPSSiriAIWasEverAvailableValidation
+ __INSTANCE_METHODS_TPSSiriNotesEligibilityValidation
+ __IVARS_TPSAudioIntelligenceEligibilityValidation
+ __IVARS_TPSBundleIdsValidation
+ __IVARS_TPSRolloutPercentageValidation
+ __METACLASS_DATA_TPSAudioIntelligenceEligibilityValidation
+ __METACLASS_DATA_TPSBundleIdsValidation
+ __METACLASS_DATA_TPSLiveRewindEligibilityValidation
+ __METACLASS_DATA_TPSRolloutPercentageValidation
+ __METACLASS_DATA_TPSSiriAIWasEverAvailableValidation
+ __METACLASS_DATA_TPSSiriNotesEligibilityValidation
+ __OBJC_$_CLASS_METHODS_TPSRegulatoryImageInfoStore
+ __OBJC_$_CLASS_METHODS_TPSRegulatoryOnDemandFetcher
+ __OBJC_$_INSTANCE_METHODS_TPSBundleIdsCondition
+ __OBJC_$_INSTANCE_METHODS_TPSPairedHomeAccessoryValidation
+ __OBJC_$_INSTANCE_VARIABLES_TPSBundleIdsCondition
+ __OBJC_$_PROP_LIST_TPSBundleIdsCondition
+ __OBJC_CLASS_RO_$_TPSBundleIdsCondition
+ __OBJC_CLASS_RO_$_TPSPairedHomeAccessoryValidation
+ __OBJC_CLASS_RO_$_TPSRegulatoryImageInfoStore
+ __OBJC_CLASS_RO_$_TPSRegulatoryOnDemandFetcher
+ __OBJC_METACLASS_RO_$_TPSBundleIdsCondition
+ __OBJC_METACLASS_RO_$_TPSPairedHomeAccessoryValidation
+ __OBJC_METACLASS_RO_$_TPSRegulatoryImageInfoStore
+ __OBJC_METACLASS_RO_$_TPSRegulatoryOnDemandFetcher
+ ___149+[TPSRegulatoryImageManager fetchAllDocumentsWithContentMapHash:documentsMap:deliveryInfoMap:standardELabelOnly:sessionIdentifier:completionHandler:]_block_invoke
+ ___149+[TPSRegulatoryImageManager fetchAllDocumentsWithContentMapHash:documentsMap:deliveryInfoMap:standardELabelOnly:sessionIdentifier:completionHandler:]_block_invoke_2
+ ___149+[TPSRegulatoryImageManager fetchAllDocumentsWithContentMapHash:documentsMap:deliveryInfoMap:standardELabelOnly:sessionIdentifier:completionHandler:]_block_invoke_3
+ ___149+[TPSRegulatoryImageManager fetchAllDocumentsWithContentMapHash:documentsMap:deliveryInfoMap:standardELabelOnly:sessionIdentifier:completionHandler:]_block_invoke_4
+ ___252-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:requestingBundleId:bgTaskEvent:completionHandler:]_block_invoke
+ ___252-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:requestingBundleId:bgTaskEvent:completionHandler:]_block_invoke_2
+ ___252-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:requestingBundleId:bgTaskEvent:completionHandler:]_block_invoke_3
+ ___252-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:requestingBundleId:bgTaskEvent:completionHandler:]_block_invoke_4
+ ___252-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:requestingBundleId:bgTaskEvent:completionHandler:]_block_invoke_5
+ ___252-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:requestingBundleId:bgTaskEvent:completionHandler:]_block_invoke_6
+ ___45+[TPSRegulatoryImageInfoStore loadImageInfos]_block_invoke
+ ___45-[TPSBundleIdsCondition targetingValidations]_block_invoke
+ ___48+[TPSRegulatoryOnDemandFetcher _timeOutRequest:]_block_invoke
+ ___58+[TPSRegulatoryOnDemandFetcher _isCurrentFetchGeneration:]_block_invoke
+ ___59+[TPSRegulatoryImageManager removeCachedRegulatoryMetadata]_block_invoke
+ ___61+[TPSRegulatoryImageManager updateCachedStandardELabelInfos:]_block_invoke
+ ___64+[TPSRegulatoryImageManager fetchMetaFromNetworkWithCompletion:]_block_invoke
+ ___64+[TPSRegulatoryImageManager fetchMetaFromNetworkWithCompletion:]_block_invoke_2
+ ___64+[TPSRegulatoryImageManager fetchMetaFromNetworkWithCompletion:]_block_invoke_3
+ ___80+[TPSRegulatoryOnDemandFetcher _completeFetchGeneration:lightURL:darkURL:error:]_block_invoke
+ ___92+[TPSRegulatoryOnDemandFetcher fetchLatestELabelURLsForCurrentDeviceWithTimeout:completion:]_block_invoke
+ ___92+[TPSRegulatoryOnDemandFetcher fetchLatestELabelURLsForCurrentDeviceWithTimeout:completion:]_block_invoke_2
+ ___92+[TPSRegulatoryOnDemandFetcher fetchLatestELabelURLsForCurrentDeviceWithTimeout:completion:]_block_invoke_3
+ ___92+[TPSRegulatoryOnDemandFetcher fetchLatestELabelURLsForCurrentDeviceWithTimeout:completion:]_block_invoke_4
+ ___92+[TPSRegulatoryOnDemandFetcher fetchLatestELabelURLsForCurrentDeviceWithTimeout:completion:]_block_invoke_5
+ ___94-[TPSTipsManager processClientConditions:requestingBundleId:targetingCache:completionHandler:]_block_invoke
+ ___94-[TPSTipsManager processClientConditions:requestingBundleId:targetingCache:completionHandler:]_block_invoke_2
+ ___94-[TPSTipsManager processClientConditions:requestingBundleId:targetingCache:completionHandler:]_block_invoke_3
+ ___block_descriptor_112_e8_32s40s48s56s64r72r80r88r96r104w_e24_v16?0?<v?"NSError">8lw104l8s32l8s40l8s48l8r64l8r72l8r80l8s56l8r88l8r96l8
+ ___block_descriptor_32_e49_B24?0"TPSRegulatoryImageInfo"8"NSDictionary"16l
+ ___block_descriptor_48_e8_32r_e29_v24?0"NSArray"8"NSError"16lr32l8
+ ___block_descriptor_48_e8_32r_e47_v44?08"NSData"16B24"NSString"28"NSError"36lr32l8
+ ___block_descriptor_48_e8_32r_e5_v8?0lr32l8
+ ___block_descriptor_48_e8_32r_e64_v40?0"NSDictionary"8"NSDictionary"16"NSString"24"NSError"32lr32l8
+ ___block_descriptor_48_e8_32s40s_e35_v32?0"TPSInclusivityInfo"8Q16^B24ls32l8s40l8
+ ___block_descriptor_56_e8_32r40r_e5_v8?0lr32l8r40l8
+ ___block_descriptor_57_e8_32s40bs_e47_v44?08"NSData"16B24"NSString"28"NSError"36ls32l8s40l8
+ ___block_descriptor_64_e8_32bs40r48r56r_e5_v8?0lr40l8s32l8r48l8r56l8
+ ___block_descriptor_64_e8_32s40s48r_e5_v8?0lr48l8s32l8s40l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72s80w_e39_v32?0"NSString"8"NSDictionary"16^B24ls32l8w80l8s40l8s48l8s56l8s64l8s72l8
+ ___swift_memcpy8_8
+ __fetchGeneration
+ __lastRequestID
+ __onDemandQueue
+ __pendingCompletions
+ __transaction
+ _dispatch_after
+ _get_enum_tag_for_layout_string 10TipsDaemon38AudioIntelligenceEligibilityValidationC10QueryState025_A1BA30F774D3ACB411B24854L6CD00F8LLO
+ _kTPSCapabilityLiveRewindEligibility
+ _kTPSCapabilityRolloutPercentage
+ _kTPSCapabilitySiriAIWasEverAvailable
+ _kTPSCapabilitySiriNotesEligibility
+ _objc_retain_x7
+ _symbolic ScTyyt_____G s5NeverO
+ _symbolic SiSg
+ _symbolic _____ 10TipsDaemon19BundleIdsValidationC
+ _symbolic _____ 10TipsDaemon27RolloutPercentageValidationC
+ _symbolic _____ 10TipsDaemon30SiriNotesEligibilityValidationC
+ _symbolic _____ 10TipsDaemon31LiveRewindEligibilityValidationC
+ _symbolic _____ 10TipsDaemon32SiriAIWasEverAvailableValidationC
+ _symbolic _____ 10TipsDaemon38AudioIntelligenceEligibilityValidationC
+ _symbolic _____ 10TipsDaemon38AudioIntelligenceEligibilityValidationC10QueryState025_A1BA30F774D3ACB411B24854L6CD00F8LLO
+ _symbolic _____XDXMT 10TipsDaemon38AudioIntelligenceEligibilityValidationC
+ _symbolic _____y_____G 15Synchronization5MutexVAARi_zrlE 10TipsDaemon38AudioIntelligenceEligibilityValidationC10QueryState025_A1BA30F774D3ACB411B24854N6CD00F8LLO
+ _type_layout_string 10TipsDaemon38AudioIntelligenceEligibilityValidationC10QueryState025_A1BA30F774D3ACB411B24854L6CD00F8LLO
- +[TPSRegulatoryImageManager fetchAllDocumentsWithContentMapHash:documentsMap:deliveryInfoMap:completionHandler:]
- -[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:bgTaskEvent:completionHandler:]
- -[TPSTipsManager processClientConditions:targetingCache:completionHandler:]
- GCC_except_table10
- GCC_except_table122
- GCC_except_table22
- GCC_except_table33
- GCC_except_table35
- GCC_except_table45
- GCC_except_table53
- GCC_except_table61
- ___112+[TPSRegulatoryImageManager fetchAllDocumentsWithContentMapHash:documentsMap:deliveryInfoMap:completionHandler:]_block_invoke
- ___112+[TPSRegulatoryImageManager fetchAllDocumentsWithContentMapHash:documentsMap:deliveryInfoMap:completionHandler:]_block_invoke_2
- ___112+[TPSRegulatoryImageManager fetchAllDocumentsWithContentMapHash:documentsMap:deliveryInfoMap:completionHandler:]_block_invoke_3
- ___112+[TPSRegulatoryImageManager fetchAllDocumentsWithContentMapHash:documentsMap:deliveryInfoMap:completionHandler:]_block_invoke_4
- ___233-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:bgTaskEvent:completionHandler:]_block_invoke
- ___233-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:bgTaskEvent:completionHandler:]_block_invoke_2
- ___233-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:bgTaskEvent:completionHandler:]_block_invoke_3
- ___233-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:bgTaskEvent:completionHandler:]_block_invoke_4
- ___233-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:bgTaskEvent:completionHandler:]_block_invoke_5
- ___233-[TPSTipsManager contentWithMetaDictionary:documentsDictionary:processTipKitContent:contextualEligibility:widgetEligibility:notificationEligibility:userGuideEligibility:preferredNotificationIdentifiers:bgTaskEvent:completionHandler:]_block_invoke_6
- ___53+[TPSRegulatoryImageManager fetchMetaWithCompletion:]_block_invoke
- ___53+[TPSRegulatoryImageManager fetchMetaWithCompletion:]_block_invoke_2
- ___53+[TPSRegulatoryImageManager fetchMetaWithCompletion:]_block_invoke_3
- ___75-[TPSTipsManager processClientConditions:targetingCache:completionHandler:]_block_invoke
- ___75-[TPSTipsManager processClientConditions:targetingCache:completionHandler:]_block_invoke_2
- ___75-[TPSTipsManager processClientConditions:targetingCache:completionHandler:]_block_invoke_3
- ___block_descriptor_104_e8_32s40s48s56r64r72r80r88r96w_e24_v16?0?<v?"NSError">8lw96l8s32l8s40l8r56l8r64l8r72l8s48l8r80l8r88l8
- ___block_descriptor_40_e47_v44?08"NSData"16B24"NSString"28"NSError"36l
- ___block_descriptor_48_e8_32bs_e47_v44?08"NSData"16B24"NSString"28"NSError"36ls32l8
- ___block_descriptor_80_e8_32s40s48s56s64s72w_e39_v32?0"NSString"8"NSDictionary"16^B24lw72l8s32l8s40l8s48l8s56l8s64l8
- _symbolic _____Sg 18AppIntentsServices0bC0O14InterfaceIdiomO
CStrings:
+ " - No rollout bucket assigned. Validation failed."
+ " - checking requesting bundle id: "
+ " - eligibility query failed: "
+ " - no requesting bundle id; condition does not match."
+ " featureID not specified."
+ "-%@"
+ "2ecc1f192df558b678006ecc3b568f16bdea6293"
+ "51b1973014923ee0f66d37bbf33d74c526c4d29b"
+ "B24@?0@\"TPSRegulatoryImageInfo\"8@\"NSDictionary\"16"
+ "Failed to copy regulatory image %@: %@"
+ "Failed to create regulatory store directory: %@"
+ "Failed to load regulatory image infos: %@"
+ "Failed to save regulatory image infos: %@"
+ "HomeAccessory"
+ "HomeView"
+ "Library/Application Support"
+ "Regulatory"
+ "Siri availability unavailable. Treating as not eligible."
+ "Timed out fetching meta after %.0f seconds"
+ "TipsDaemon.BundleIdsValidation"
+ "Welcome collection override not found %@"
+ "Welcome collection override set to %@"
+ "apple-homeview"
+ "bundleIds"
+ "c2e221480bb009189d3913ffd6ebf9ee443e266d"
+ "com.apple.AudioIntelligence"
+ "com.apple.assistant.public"
+ "com.apple.conversation-intelligence.ambient"
+ "com.apple.conversation-intelligence.live-rewind"
+ "com.apple.tips.regulatory-on-demand"
+ "com.apple.tipsd.regulatory-on-demand"
+ "dbb8362d72833dd8579c3ddfeacf64829e7cecf0"
+ "eLabelType != %@"
+ "homeaccessory"
+ "homeview"
+ "ineligible - system: "
+ "regulatory-documents-on-demand"
+ "regulatory-image-%@-%@"
+ "regulatory-image-infos"
- "27"
- "Hardware"
- "com.apple.assistant.support"
- "regulatory-image-%@"
```
