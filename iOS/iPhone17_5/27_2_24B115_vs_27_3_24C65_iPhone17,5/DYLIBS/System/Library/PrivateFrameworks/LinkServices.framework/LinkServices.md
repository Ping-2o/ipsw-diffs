## LinkServices

> `/System/Library/PrivateFrameworks/LinkServices.framework/LinkServices`

```diff

-301.1.16.0.0
-  __TEXT.__text: 0x15011c
+301.2.12.2.0
+  __TEXT.__text: 0x155a1c
   __TEXT.__lazy_helpers: 0xa8
-  __TEXT.__objc_methlist: 0xb3b0
-  __TEXT.__dlopen_cstrs: 0x5cd
-  __TEXT.__const: 0x78d8
-  __TEXT.__constg_swiftt: 0x1b40
-  __TEXT.__swift5_typeref: 0x2efa
+  __TEXT.__objc_methlist: 0xb538
+  __TEXT.__dlopen_cstrs: 0x618
+  __TEXT.__const: 0x7978
+  __TEXT.__constg_swiftt: 0x1bdc
+  __TEXT.__swift5_typeref: 0x2f98
   __TEXT.__swift5_builtin: 0x258
-  __TEXT.__swift5_reflstr: 0xe7c
-  __TEXT.__swift5_fieldmd: 0x11dc
+  __TEXT.__swift5_reflstr: 0xedc
+  __TEXT.__swift5_fieldmd: 0x1250
   __TEXT.__swift5_assocty: 0x2b8
-  __TEXT.__cstring: 0xc975
+  __TEXT.__cstring: 0xcc42
   __TEXT.__swift5_proto: 0x284
-  __TEXT.__swift5_types: 0x1a4
-  __TEXT.__swift5_protos: 0x44
-  __TEXT.__swift5_capture: 0x1318
-  __TEXT.__oslogstring: 0xa16e
+  __TEXT.__swift5_types: 0x1a8
+  __TEXT.__swift5_capture: 0x1330
+  __TEXT.__oslogstring: 0xa40d
   __TEXT.__swift_as_entry: 0x11c
   __TEXT.__swift_as_ret: 0x13c
   __TEXT.__swift_as_cont: 0x1d8
+  __TEXT.__swift5_protos: 0x44
   __TEXT.__swift5_mpenum: 0x68
-  __TEXT.__gcc_except_tab: 0x208c
-  __TEXT.__unwind_info: 0x5c90
-  __TEXT.__eh_frame: 0x4cc0
+  __TEXT.__gcc_except_tab: 0x20cc
+  __TEXT.__unwind_info: 0x5da0
+  __TEXT.__eh_frame: 0x4d60
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2a38
-  __DATA_CONST.__objc_classlist: 0x888
+  __DATA_CONST.__const: 0x2b10
+  __DATA_CONST.__objc_classlist: 0x890
   __DATA_CONST.__objc_catlist: 0x138
   __DATA_CONST.__objc_protolist: 0x1e8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5548
+  __DATA_CONST.__objc_selrefs: 0x5658
   __DATA_CONST.__objc_protorefs: 0x100
   __DATA_CONST.__objc_superrefs: 0x608
   __DATA_CONST.__objc_arraydata: 0x8
-  __DATA_CONST.__got: 0x19e8
-  __AUTH_CONST.__const: 0x64e0
-  __AUTH_CONST.__cfstring: 0x8ee0
-  __AUTH_CONST.__objc_const: 0x16fb0
+  __DATA_CONST.__got: 0x1aa0
+  __AUTH_CONST.__const: 0x6538
+  __AUTH_CONST.__cfstring: 0x92c0
+  __AUTH_CONST.__objc_const: 0x17388
   __AUTH_CONST.__lazy_load_got: 0x10
   __AUTH_CONST.__objc_intobj: 0x78
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0x18b8
-  __AUTH.__objc_data: 0x3dc8
-  __AUTH.__data: 0x1388
-  __DATA.__objc_ivar: 0xb10
-  __DATA.__data: 0x2934
-  __DATA.__bss: 0x4828
+  __AUTH_CONST.__auth_got: 0x19a8
+  __AUTH.__objc_data: 0x3e70
+  __AUTH.__data: 0x1410
+  __DATA.__objc_ivar: 0xb3c
+  __DATA.__data: 0x29bc
+  __DATA.__bss: 0x4848
   __DATA.__common: 0x78
-  __DATA_DIRTY.__objc_data: 0x2440
+  __DATA_DIRTY.__objc_data: 0x23f0
   __DATA_DIRTY.__data: 0x78
   __DATA_DIRTY.__bss: 0x2a8
   - /System/Library/Frameworks/AppIntentsTypeSupport.framework/AppIntentsTypeSupport

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 8890
-  Symbols:   9290
-  CStrings:  2280
+  Functions: 8982
+  Symbols:   9371
+  CStrings:  2326
 
Symbols:
+ +[LNFeatureFlags isSideEffectConfirmationSPIEnabled]
+ +[LNFeatureFlags resetSideEffectConfirmationSPIOverride]
+ +[LNFeatureFlags setIsSideEffectConfirmationSPIEnabled:]
+ +[LNSnippetContentMargins supportsSecureCoding]
+ +[LNSnippetTextStyleSpecification supportsSecureCoding]
+ -[LNActionExecutor linkUndoManagerToMainAppIfNecessary:undoToken:completionHandler:]
+ -[LNActionExecutorOptions setSideEffectConfirmationDeferredToApp:]
+ -[LNActionExecutorOptions sideEffectConfirmationDeferredToApp]
+ -[LNMetadataProvider bundlesWithSkillsWithError:]
+ -[LNMetadataProvider skillForBundleIdentifier:skillName:error:]
+ -[LNMetadataProvider skillsForBundleIdentifier:error:]
+ -[LNPerformActionConnectionOperation actionGrantingColorBundleAccessToRecipient]
+ -[LNRegisteredBundleMetadata codeSignatureValidationCategory]
+ -[LNRegisteredBundleMetadata initWithBundleIdentifier:installIdentifier:codeSignatureValidationCategory:]
+ -[LNRegisteredBundleMetadata initWithBundleIdentifier:installIdentifier:codeSignatureValidationCategory:quarantineStatus:]
+ -[LNRegisteredBundleMetadata quarantineStatus]
+ -[LNSnippetContentMargins bottom]
+ -[LNSnippetContentMargins encodeWithCoder:]
+ -[LNSnippetContentMargins hash]
+ -[LNSnippetContentMargins initWithCoder:]
+ -[LNSnippetContentMargins initWithTop:leading:bottom:trailing:]
+ -[LNSnippetContentMargins isEqual:]
+ -[LNSnippetContentMargins leading]
+ -[LNSnippetContentMargins top]
+ -[LNSnippetContentMargins trailing]
+ -[LNSnippetEnvironment contentMargins]
+ -[LNSnippetEnvironment initWithSize:locale:dynamicTypeSize:legibilityWeight:layoutDirection:colorScheme:colorSchemeContrast:displayScale:displayGamut:accessibilityDifferentiateWithoutColor:accessibilityInvertColors:accessibilityReduceMotion:accessibilityReduceTransparency:supportsContentLayers:]
+ -[LNSnippetEnvironment initWithSize:locale:dynamicTypeSize:legibilityWeight:layoutDirection:colorScheme:colorSchemeContrast:displayScale:displayGamut:accessibilityDifferentiateWithoutColor:accessibilityInvertColors:accessibilityReduceMotion:accessibilityReduceTransparency:supportsContentLayers:interfaceIdiom:]
+ -[LNSnippetEnvironment initWithSize:locale:dynamicTypeSize:legibilityWeight:layoutDirection:colorScheme:colorSchemeContrast:displayScale:displayGamut:accessibilityDifferentiateWithoutColor:accessibilityInvertColors:accessibilityReduceMotion:accessibilityReduceTransparency:supportsContentLayers:interfaceIdiom:textStyles:]
+ -[LNSnippetEnvironment initWithSize:locale:dynamicTypeSize:legibilityWeight:layoutDirection:colorScheme:colorSchemeContrast:displayScale:displayGamut:accessibilityDifferentiateWithoutColor:accessibilityInvertColors:accessibilityReduceMotion:accessibilityReduceTransparency:supportsContentLayers:interfaceIdiom:textStyles:contentMargins:]
+ -[LNSnippetEnvironment interfaceIdiom]
+ -[LNSnippetEnvironment supportsContentLayers]
+ -[LNSnippetEnvironment textStyles]
+ -[LNSnippetTextStyleSpecification .cxx_destruct]
+ -[LNSnippetTextStyleSpecification baseTextStyle]
+ -[LNSnippetTextStyleSpecification encodeWithCoder:]
+ -[LNSnippetTextStyleSpecification hash]
+ -[LNSnippetTextStyleSpecification initWithCoder:]
+ -[LNSnippetTextStyleSpecification initWithSize:weight:lineHeight:]
+ -[LNSnippetTextStyleSpecification initWithSize:weight:lineHeight:baseTextStyle:tightLeading:]
+ -[LNSnippetTextStyleSpecification isEqual:]
+ -[LNSnippetTextStyleSpecification lineHeight]
+ -[LNSnippetTextStyleSpecification size]
+ -[LNSnippetTextStyleSpecification tightLeading]
+ -[LNSnippetTextStyleSpecification weight]
+ -[LNSpotlightCascadeTranslator createMessageAttributesFromAttributeSet:options:error:]
+ -[LNSpotlightCascadeTranslator createSpotlightDefinedAttributesFromAttributeSet:options:error:]
+ -[LNSpotlightCascadeTranslator translateSpotlightPersonWithAttributeKey:fromAttributeSet:options:error:]
+ GCC_except_table1009
+ GCC_except_table1015
+ GCC_except_table1017
+ GCC_except_table1035
+ GCC_except_table1101
+ GCC_except_table1103
+ GCC_except_table1105
+ GCC_except_table1115
+ GCC_except_table1116
+ GCC_except_table1126
+ GCC_except_table1152
+ GCC_except_table1168
+ GCC_except_table1171
+ GCC_except_table1172
+ GCC_except_table1200
+ GCC_except_table1207
+ GCC_except_table1210
+ GCC_except_table1235
+ GCC_except_table1236
+ GCC_except_table1237
+ GCC_except_table1244
+ GCC_except_table1255
+ GCC_except_table1259
+ GCC_except_table1266
+ GCC_except_table1272
+ GCC_except_table1296
+ GCC_except_table1302
+ GCC_except_table1304
+ GCC_except_table1313
+ GCC_except_table1322
+ GCC_except_table1323
+ GCC_except_table1324
+ GCC_except_table1325
+ GCC_except_table1340
+ GCC_except_table1360
+ GCC_except_table1369
+ GCC_except_table1374
+ GCC_except_table1384
+ GCC_except_table1396
+ GCC_except_table1419
+ GCC_except_table1423
+ GCC_except_table1605
+ GCC_except_table1750
+ GCC_except_table1761
+ GCC_except_table1777
+ GCC_except_table1779
+ GCC_except_table1784
+ GCC_except_table1785
+ GCC_except_table1788
+ GCC_except_table1791
+ GCC_except_table1792
+ GCC_except_table1930
+ GCC_except_table1951
+ GCC_except_table1962
+ GCC_except_table1971
+ GCC_except_table1989
+ GCC_except_table2011
+ GCC_except_table2023
+ GCC_except_table2039
+ GCC_except_table2094
+ GCC_except_table2099
+ GCC_except_table2136
+ GCC_except_table2138
+ GCC_except_table2140
+ GCC_except_table2152
+ GCC_except_table2164
+ GCC_except_table2176
+ GCC_except_table2188
+ GCC_except_table2204
+ GCC_except_table2215
+ GCC_except_table2227
+ GCC_except_table2251
+ GCC_except_table2261
+ GCC_except_table2285
+ GCC_except_table2297
+ GCC_except_table2324
+ GCC_except_table2338
+ GCC_except_table2349
+ GCC_except_table2361
+ GCC_except_table2376
+ GCC_except_table2387
+ GCC_except_table2388
+ GCC_except_table2399
+ GCC_except_table2690
+ GCC_except_table3158
+ GCC_except_table3161
+ GCC_except_table3217
+ GCC_except_table3313
+ GCC_except_table3325
+ GCC_except_table3375
+ GCC_except_table3380
+ GCC_except_table3384
+ GCC_except_table3397
+ GCC_except_table3421
+ GCC_except_table3425
+ GCC_except_table3559
+ GCC_except_table3574
+ GCC_except_table616
+ GCC_except_table637
+ GCC_except_table638
+ GCC_except_table643
+ GCC_except_table647
+ GCC_except_table648
+ GCC_except_table670
+ GCC_except_table671
+ GCC_except_table675
+ GCC_except_table676
+ GCC_except_table680
+ GCC_except_table685
+ GCC_except_table686
+ GCC_except_table690
+ GCC_except_table695
+ GCC_except_table700
+ GCC_except_table705
+ GCC_except_table710
+ GCC_except_table714
+ GCC_except_table737
+ GCC_except_table768
+ GCC_except_table776
+ GCC_except_table781
+ GCC_except_table785
+ GCC_except_table786
+ GCC_except_table790
+ GCC_except_table791
+ GCC_except_table795
+ GCC_except_table796
+ GCC_except_table800
+ GCC_except_table805
+ GCC_except_table806
+ GCC_except_table810
+ GCC_except_table815
+ GCC_except_table816
+ GCC_except_table820
+ GCC_except_table821
+ GCC_except_table825
+ GCC_except_table826
+ GCC_except_table830
+ GCC_except_table831
+ GCC_except_table835
+ GCC_except_table840
+ GCC_except_table845
+ GCC_except_table850
+ GCC_except_table855
+ _LNSnippetTextStyleBody
+ _LNSnippetTextStyleCallout
+ _LNSnippetTextStyleCaption
+ _LNSnippetTextStyleCaption2
+ _LNSnippetTextStyleFootnote
+ _LNSnippetTextStyleHeadline
+ _LNSnippetTextStyleLargeTitle
+ _LNSnippetTextStyleSubheadline
+ _LNSnippetTextStyleTitle
+ _LNSnippetTextStyleTitle2
+ _LNSnippetTextStyleTitle3
+ _LNSpotlightAppEntityKeyDisplayRepresentationImageColorization
+ _LNStaticDefaultValueForColor
+ _MDItemMessageRead
+ _NSSelectorFromString
+ _OBJC_CLASS_$_LNColor
+ _OBJC_CLASS_$_LNRecurrenceRuleBridge
+ _OBJC_CLASS_$_LNSkillMetadata
+ _OBJC_CLASS_$_LNSnippetContentMargins
+ _OBJC_CLASS_$_LNSnippetTextStyleSpecification
+ _OBJC_IVAR_$_LNActionExecutorOptions._sideEffectConfirmationDeferredToApp
+ _OBJC_IVAR_$_LNRegisteredBundleMetadata._codeSignatureValidationCategory
+ _OBJC_IVAR_$_LNRegisteredBundleMetadata._quarantineStatus
+ _OBJC_IVAR_$_LNSnippetContentMargins._bottom
+ _OBJC_IVAR_$_LNSnippetContentMargins._leading
+ _OBJC_IVAR_$_LNSnippetContentMargins._top
+ _OBJC_IVAR_$_LNSnippetContentMargins._trailing
+ _OBJC_IVAR_$_LNSnippetEnvironment._contentMargins
+ _OBJC_IVAR_$_LNSnippetEnvironment._interfaceIdiom
+ _OBJC_IVAR_$_LNSnippetEnvironment._supportsContentLayers
+ _OBJC_IVAR_$_LNSnippetEnvironment._textStyles
+ _OBJC_IVAR_$_LNSnippetTextStyleSpecification._baseTextStyle
+ _OBJC_IVAR_$_LNSnippetTextStyleSpecification._lineHeight
+ _OBJC_IVAR_$_LNSnippetTextStyleSpecification._size
+ _OBJC_IVAR_$_LNSnippetTextStyleSpecification._tightLeading
+ _OBJC_IVAR_$_LNSnippetTextStyleSpecification._weight
+ _OBJC_METACLASS_$_LNSnippetContentMargins
+ _OBJC_METACLASS_$_LNSnippetTextStyleSpecification
+ __DATA__TtCO12LinkServices27LNRecurrenceRuleDescriptionP33_03FA4C28A8965BB29D54C9498E01DB302__
+ __METACLASS_DATA__TtCO12LinkServices27LNRecurrenceRuleDescriptionP33_03FA4C28A8965BB29D54C9498E01DB302__
+ __OBJC_$_CLASS_METHODS_LNSnippetContentMargins
+ __OBJC_$_CLASS_METHODS_LNSnippetTextStyleSpecification
+ __OBJC_$_CLASS_PROP_LIST_LNSnippetContentMargins
+ __OBJC_$_CLASS_PROP_LIST_LNSnippetTextStyleSpecification
+ __OBJC_$_INSTANCE_METHODS_LNSnippetContentMargins
+ __OBJC_$_INSTANCE_METHODS_LNSnippetTextStyleSpecification
+ __OBJC_$_INSTANCE_VARIABLES_LNSnippetContentMargins
+ __OBJC_$_INSTANCE_VARIABLES_LNSnippetTextStyleSpecification
+ __OBJC_$_PROP_LIST_LNSnippetContentMargins
+ __OBJC_$_PROP_LIST_LNSnippetTextStyleSpecification
+ __OBJC_CLASS_PROTOCOLS_$_LNSnippetContentMargins
+ __OBJC_CLASS_PROTOCOLS_$_LNSnippetTextStyleSpecification
+ __OBJC_CLASS_RO_$_LNSnippetContentMargins
+ __OBJC_CLASS_RO_$_LNSnippetTextStyleSpecification
+ __OBJC_METACLASS_RO_$_LNSnippetContentMargins
+ __OBJC_METACLASS_RO_$_LNSnippetTextStyleSpecification
+ ___49-[LNMetadataProvider bundlesWithSkillsWithError:]_block_invoke
+ ___49-[LNMetadataProvider bundlesWithSkillsWithError:]_block_invoke_2
+ ___49-[LNMetadataProvider bundlesWithSkillsWithError:]_block_invoke_3
+ ___49-[LNMetadataProvider bundlesWithSkillsWithError:]_block_invoke_4
+ ___54-[LNMetadataProvider skillsForBundleIdentifier:error:]_block_invoke
+ ___54-[LNMetadataProvider skillsForBundleIdentifier:error:]_block_invoke_2
+ ___54-[LNMetadataProvider skillsForBundleIdentifier:error:]_block_invoke_3
+ ___54-[LNMetadataProvider skillsForBundleIdentifier:error:]_block_invoke_4
+ ___63-[LNMetadataProvider skillForBundleIdentifier:skillName:error:]_block_invoke
+ ___63-[LNMetadataProvider skillForBundleIdentifier:skillName:error:]_block_invoke_2
+ ___63-[LNMetadataProvider skillForBundleIdentifier:skillName:error:]_block_invoke_3
+ ___63-[LNMetadataProvider skillForBundleIdentifier:skillName:error:]_block_invoke_4
+ ___80-[LNPerformActionConnectionOperation actionGrantingColorBundleAccessToRecipient]_block_invoke
+ ___84-[LNActionExecutor linkUndoManagerToMainAppIfNecessary:undoToken:completionHandler:]_block_invoke
+ ___block_descriptor_48_e8_32r40r_e37_v24?0"LNSkillMetadata"8"NSError"16lr32l8r40l8
+ ___block_descriptor_72_e8_32s40s48s56r64r_e5_v8?0lr56l8r64l8s32l8s40l8s48l8
+ ___block_descriptor_90_e8_32s40s48s56s64s72s80s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ _actionGrantingColorBundleAccessToRecipient.grantSelector
+ _actionGrantingColorBundleAccessToRecipient.onceToken
+ _isSideEffectConfirmationSPIOverride
+ _swift_stdlib_random
+ _symbolic SDySSSo8LNEntityCG16hydratedEntities_t
+ _symbolic So20LNSnippetEnvironmentCSg
+ _symbolic _____ 12LinkServices27LNRecurrenceRuleDescriptionO
+ _symbolic _____ 12LinkServices27LNRecurrenceRuleDescriptionO2__33_03FA4C28A8965BB29D54C9498E01DB30LLC
+ _symbolic _____Sg 10Foundation8CalendarV14RecurrenceRuleV
+ _symbolic _____ySiG 15Synchronization5MutexVAARi_zrlE
+ _symbolic _____y_____SaySSGG 10Foundation15ListFormatStyleV AA06StringD0V
+ _symbolic _____y_____SaySSG_G 10Foundation15ListFormatStyleV0B4TypeO AA06StringD0V
+ _symbolic _____y_____SaySSG_G 10Foundation15ListFormatStyleV5WidthO AA06StringD0V
- +[LNIntentEnablement disabledWithReason:]
- +[LNIntentEnablement enabled]
- +[LNIntentEnablement supportsSecureCoding]
- -[LNActionExecutor linkUndoManagerToMainAppIfNecessary:completionHandler:]
- -[LNFetchAppIntentStateConnectionOperation .cxx_destruct]
- -[LNFetchAppIntentStateConnectionOperation appIntentIdentifiers]
- -[LNFetchAppIntentStateConnectionOperation completionHandler]
- -[LNFetchAppIntentStateConnectionOperation finishWithError:]
- -[LNFetchAppIntentStateConnectionOperation initWithConnectionInterface:appIntentIdentifiers:queue:completionHandler:]
- -[LNFetchAppIntentStateConnectionOperation results]
- -[LNFetchAppIntentStateConnectionOperation setAppIntentIdentifiers:]
- -[LNFetchAppIntentStateConnectionOperation setCompletionHandler:]
- -[LNFetchAppIntentStateConnectionOperation setResults:]
- -[LNFetchAppIntentStateConnectionOperation start]
- -[LNIntentEnablement .cxx_destruct]
- -[LNIntentEnablement copyWithZone:]
- -[LNIntentEnablement description]
- -[LNIntentEnablement disabledReason]
- -[LNIntentEnablement encodeWithCoder:]
- -[LNIntentEnablement hash]
- -[LNIntentEnablement initWithCoder:]
- -[LNIntentEnablement initWithValue:disabledReason:]
- -[LNIntentEnablement isEqual:]
- -[LNIntentEnablement value]
- -[LNSpotlightCascadeTranslator createMessageAttributesFromAttributeSet:error:]
- -[LNSpotlightCascadeTranslator createSpotlightDefinedAttributesFromAttributeSet:error:]
- -[LNSpotlightCascadeTranslator translateSpotlightPersonWithAttributeKey:fromAttributeSet:error:]
- GCC_except_table1002
- GCC_except_table1068
- GCC_except_table1070
- GCC_except_table1072
- GCC_except_table1082
- GCC_except_table1083
- GCC_except_table1086
- GCC_except_table1093
- GCC_except_table1135
- GCC_except_table1137
- GCC_except_table1138
- GCC_except_table1139
- GCC_except_table1167
- GCC_except_table1174
- GCC_except_table1177
- GCC_except_table1202
- GCC_except_table1204
- GCC_except_table1211
- GCC_except_table1222
- GCC_except_table1226
- GCC_except_table1233
- GCC_except_table1239
- GCC_except_table1263
- GCC_except_table1269
- GCC_except_table1271
- GCC_except_table1280
- GCC_except_table1289
- GCC_except_table1290
- GCC_except_table1291
- GCC_except_table1292
- GCC_except_table1307
- GCC_except_table1327
- GCC_except_table1336
- GCC_except_table1341
- GCC_except_table1351
- GCC_except_table1363
- GCC_except_table1386
- GCC_except_table1390
- GCC_except_table1572
- GCC_except_table1684
- GCC_except_table1695
- GCC_except_table1744
- GCC_except_table1746
- GCC_except_table1751
- GCC_except_table1752
- GCC_except_table1755
- GCC_except_table1758
- GCC_except_table1759
- GCC_except_table1895
- GCC_except_table1916
- GCC_except_table1927
- GCC_except_table1936
- GCC_except_table1954
- GCC_except_table1976
- GCC_except_table1988
- GCC_except_table2004
- GCC_except_table2060
- GCC_except_table2065
- GCC_except_table2096
- GCC_except_table2102
- GCC_except_table2104
- GCC_except_table2106
- GCC_except_table2118
- GCC_except_table2142
- GCC_except_table2154
- GCC_except_table2166
- GCC_except_table2182
- GCC_except_table2193
- GCC_except_table2205
- GCC_except_table2217
- GCC_except_table2229
- GCC_except_table2253
- GCC_except_table2263
- GCC_except_table2300
- GCC_except_table2314
- GCC_except_table2325
- GCC_except_table2337
- GCC_except_table2351
- GCC_except_table2352
- GCC_except_table2363
- GCC_except_table2364
- GCC_except_table2664
- GCC_except_table3132
- GCC_except_table3135
- GCC_except_table3187
- GCC_except_table3283
- GCC_except_table3295
- GCC_except_table3345
- GCC_except_table3350
- GCC_except_table3354
- GCC_except_table3367
- GCC_except_table3391
- GCC_except_table3395
- GCC_except_table3526
- GCC_except_table3541
- GCC_except_table585
- GCC_except_table607
- GCC_except_table611
- GCC_except_table619
- GCC_except_table620
- GCC_except_table630
- GCC_except_table634
- GCC_except_table635
- GCC_except_table639
- GCC_except_table640
- GCC_except_table644
- GCC_except_table645
- GCC_except_table667
- GCC_except_table668
- GCC_except_table672
- GCC_except_table677
- GCC_except_table704
- GCC_except_table716
- GCC_except_table725
- GCC_except_table730
- GCC_except_table735
- GCC_except_table739
- GCC_except_table743
- GCC_except_table744
- GCC_except_table748
- GCC_except_table752
- GCC_except_table753
- GCC_except_table757
- GCC_except_table762
- GCC_except_table767
- GCC_except_table773
- GCC_except_table783
- GCC_except_table787
- GCC_except_table788
- GCC_except_table792
- GCC_except_table793
- GCC_except_table797
- GCC_except_table798
- GCC_except_table802
- GCC_except_table807
- GCC_except_table812
- GCC_except_table817
- GCC_except_table822
- GCC_except_table976
- GCC_except_table982
- GCC_except_table984
- _OBJC_CLASS_$_LNFetchAppIntentStateConnectionOperation
- _OBJC_CLASS_$_LNIntentEnablement
- _OBJC_IVAR_$_LNFetchAppIntentStateConnectionOperation._appIntentIdentifiers
- _OBJC_IVAR_$_LNFetchAppIntentStateConnectionOperation._completionHandler
- _OBJC_IVAR_$_LNFetchAppIntentStateConnectionOperation._results
- _OBJC_IVAR_$_LNIntentEnablement._disabledReason
- _OBJC_IVAR_$_LNIntentEnablement._value
- _OBJC_METACLASS_$_LNFetchAppIntentStateConnectionOperation
- _OBJC_METACLASS_$_LNIntentEnablement
- __OBJC_$_CLASS_METHODS_LNIntentEnablement
- __OBJC_$_CLASS_PROP_LIST_LNIntentEnablement
- __OBJC_$_INSTANCE_METHODS_LNFetchAppIntentStateConnectionOperation
- __OBJC_$_INSTANCE_METHODS_LNIntentEnablement
- __OBJC_$_INSTANCE_VARIABLES_LNFetchAppIntentStateConnectionOperation
- __OBJC_$_INSTANCE_VARIABLES_LNIntentEnablement
- __OBJC_$_PROP_LIST_LNFetchAppIntentStateConnectionOperation
- __OBJC_$_PROP_LIST_LNIntentEnablement
- __OBJC_CLASS_PROTOCOLS_$_LNIntentEnablement
- __OBJC_CLASS_RO_$_LNFetchAppIntentStateConnectionOperation
- __OBJC_CLASS_RO_$_LNIntentEnablement
- __OBJC_METACLASS_RO_$_LNFetchAppIntentStateConnectionOperation
- __OBJC_METACLASS_RO_$_LNIntentEnablement
- ___117-[LNFetchAppIntentStateConnectionOperation initWithConnectionInterface:appIntentIdentifiers:queue:completionHandler:]_block_invoke
- ___49-[LNFetchAppIntentStateConnectionOperation start]_block_invoke
- ___74-[LNActionExecutor linkUndoManagerToMainAppIfNecessary:completionHandler:]_block_invoke
- ___89-[LNConnection(FetchAppIntentState) fetchStateForAppIntentIdentifiers:completionHandler:]_block_invoke
- ___block_descriptor_72_e8_32s40s48s56r64r_e5_v8?0lr56l8s32l8s40l8s48l8r64l8
- ___block_descriptor_89_e8_32s40s48s56s64s72s80s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
CStrings:
+ "#"
+ "-[LNMetadataProvider bundlesWithSkillsWithError:]_block_invoke"
+ "-[LNMetadataProvider skillForBundleIdentifier:skillName:error:]_block_invoke"
+ "-[LNMetadataProvider skillsForBundleIdentifier:error:]_block_invoke"
+ "<%@: %p, bundleIdentifier: %@, installIdentifier: %@, codeSignatureValidationCategory: %@, quarantineStatus: %@>"
+ "Granted bundle access for %lu color parameter(s) of `%{public}@`"
+ "Pre-confirmation for action %{public}s: metadataBundleIdentifier=%{public}s sourceBundleIdentifier=%{public}s"
+ "Pre-confirmation hydration incomplete for action %{public}s: %{public}ld of %{public}ld entity parameter(s) unresolved (%{public}s)"
+ "Pre-confirmation: deferring to the app's confirmation closure"
+ "Pre-confirmation: deferring to the confirmation closure of action %{public}s in the app"
+ "Pre-confirmation: skipping shared-entity confirmation for action %{public}s without full hydration. Reasons: %{public}s"
+ "Reached the limit of %ld execution events for this process"
+ "Recurrence rule has no dialog description"
+ "Side Effect Confirmation SPI"
+ "[%{public}@]: Opened %{public}@ but no process was returned to connect to"
+ "_kMDItemAppEntityDisplayRepresentationImageColorization"
+ "ad-hoc"
+ "appintents:fetch bundles with skills"
+ "appintents:fetch skill for bundle"
+ "appintents:fetch skills for bundle"
+ "baseTextStyle"
+ "body"
+ "bottom"
+ "callout"
+ "caption"
+ "caption2"
+ "codeSignatureValidationCategory"
+ "com.apple.generativeassistanttools."
+ "contentMargins"
+ "deferToApp"
+ "development"
+ "footnote"
+ "headline"
+ "largeTitle"
+ "leading"
+ "lineHeight"
+ "ln_valueGrantingColorBundleAccessToRecipient:"
+ "not quarantined"
+ "platform"
+ "quarantineStatus"
+ "quarantined"
+ "sideEffectConfirmationDeferredToApp"
+ "sideEffectConfirmationSPI"
+ "softlink:o:path:/System/Library/Frameworks/AppIntents.framework/AppIntents"
+ "subheadline"
+ "supportsContentLayers"
+ "testflight"
+ "textStyles"
+ "tightLeading"
+ "title2"
+ "title3"
+ "top"
+ "trailing"
+ "unverified"
+ "v24@?0@\"LNSkillMetadata\"8@\"NSError\"16"
+ "weight"
- "<%@: %p, bundleIdentifier: %@, installIdentifier: %@>"
- "<%@: %p, value: %ld, disabledReason: %@>"
- "Conditionally Enabled Intents"
- "Fetching intent state"
- "LNFetchAppIntentStateConnectionOperation.m"
- "Pre-confirmation hydration incomplete for action %{public}s: %{public}ld of %{public}ld entity parameter(s) unresolved (%{public}s); confirming with the generic dialog"
- "appIntentIdentifiers"
- "appintents:fetch intent state"
- "conditionallyEnabledIntents"
- "disabledReason"
```
