## PersonalizationPortraitInternals

> `/System/Library/PrivateFrameworks/PersonalizationPortraitInternals.framework/PersonalizationPortraitInternals`

```diff

-1346.0.1.0.0
-  __TEXT.__text: 0x19554c
-  __TEXT.__objc_methlist: 0x143ec
-  __TEXT.__const: 0xdc6
+1354.3.15.0.0
+  __TEXT.__text: 0x19795c
+  __TEXT.__objc_methlist: 0x14564
+  __TEXT.__const: 0xdd6
   __TEXT.__dlopen_cstrs: 0x302
   __TEXT.__constg_swiftt: 0x454
   __TEXT.__swift5_typeref: 0x5fa
   __TEXT.__swift5_fieldmd: 0x160
-  __TEXT.__cstring: 0x16d42
+  __TEXT.__cstring: 0x16d8b
   __TEXT.__swift5_capture: 0x14c
-  __TEXT.__oslogstring: 0x1aa6e
+  __TEXT.__oslogstring: 0x1ae69
   __TEXT.__swift5_types: 0x24
   __TEXT.__swift5_reflstr: 0x102
   __TEXT.__swift5_protos: 0x10

   __TEXT.__swift_as_entry: 0x14
   __TEXT.__swift_as_ret: 0x10
   __TEXT.__swift_as_cont: 0x4
-  __TEXT.__gcc_except_tab: 0x888c
+  __TEXT.__gcc_except_tab: 0x8a40
   __TEXT.__ustring: 0x1e
-  __TEXT.__unwind_info: 0x5678
-  __TEXT.__eh_frame: 0x2c8
+  __TEXT.__unwind_info: 0x56d8
+  __TEXT.__eh_frame: 0x300
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x8838
-  __DATA_CONST.__objc_classlist: 0xa60
+  __DATA_CONST.__const: 0x88d0
+  __DATA_CONST.__objc_classlist: 0xa70
   __DATA_CONST.__objc_catlist: 0x10
-  __DATA_CONST.__objc_protolist: 0x218
+  __DATA_CONST.__objc_protolist: 0x220
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0xae68
+  __DATA_CONST.__objc_selrefs: 0xaf68
   __DATA_CONST.__objc_protorefs: 0x130
-  __DATA_CONST.__objc_superrefs: 0x718
+  __DATA_CONST.__objc_superrefs: 0x720
   __DATA_CONST.__objc_arraydata: 0x870
-  __DATA_CONST.__got: 0x1978
-  __AUTH_CONST.__const: 0x3708
-  __AUTH_CONST.__cfstring: 0x104a0
-  __AUTH_CONST.__objc_const: 0x1adf8
+  __DATA_CONST.__got: 0x19b0
+  __AUTH_CONST.__const: 0x3748
+  __AUTH_CONST.__cfstring: 0x10480
+  __AUTH_CONST.__objc_const: 0x1b1a0
   __AUTH_CONST.__weak_auth_got: 0x18
   __AUTH_CONST.__objc_intobj: 0x17a0
   __AUTH_CONST.__objc_arrayobj: 0xb58
   __AUTH_CONST.__objc_dictobj: 0x258
   __AUTH_CONST.__objc_doubleobj: 0xd0
-  __AUTH_CONST.__auth_got: 0xf20
-  __AUTH.__objc_data: 0x1370
-  __DATA.__objc_ivar: 0x1268
-  __DATA.__data: 0x1780
-  __DATA.__bss: 0x2f8
+  __AUTH_CONST.__auth_got: 0xf28
+  __AUTH.__objc_data: 0x1410
+  __DATA.__objc_ivar: 0x12a0
+  __DATA.__data: 0x1890
+  __DATA.__bss: 0x448
   __DATA_DIRTY.__objc_data: 0x5ae8
-  __DATA_DIRTY.__data: 0x4a8
-  __DATA_DIRTY.__bss: 0x740
+  __DATA_DIRTY.__data: 0x3e8
+  __DATA_DIRTY.__bss: 0x638
   __DATA_DIRTY.__common: 0x30
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/Accounts.framework/Accounts

   - /System/Library/Frameworks/NaturalLanguage.framework/NaturalLanguage
   - /System/Library/Frameworks/UniformTypeIdentifiers.framework/UniformTypeIdentifiers
   - /System/Library/Frameworks/_LocationEssentials.framework/_LocationEssentials
+  - /System/Library/PrivateFrameworks/AppProtection.framework/AppProtection
   - /System/Library/PrivateFrameworks/BiomeLibrary.framework/BiomeLibrary
   - /System/Library/PrivateFrameworks/BiomePubSub.framework/BiomePubSub
   - /System/Library/PrivateFrameworks/BiomeStorage.framework/BiomeStorage

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 2C6126FC-6E4E-38DB-9047-3C31031DF132
-  Functions: 8855
-  Symbols:   14433
-  CStrings:  4415
+  UUID: A9690A3D-89DC-3850-95CD-62E03B1BF7A2
+  Functions: 8902
+  Symbols:   14532
+  CStrings:  4428
 
Symbols:
+ +[PPDefaultBrowserCheck sharedCheck]
+ +[PPHarvestingUtils effectiveRetentionWindowForDataSource:]
+ +[PPHarvestingUtils effectiveRetentionWindowForDataSource:deletionPolicy:]
+ +[PPHarvestingUtils shouldAdmitByAgeForBundleIdentifier:groupIdentifier:date:]
+ +[PPHarvestingUtils shouldAdmitByAgeForBundleIdentifier:groupIdentifier:date:deletionPolicy:]
+ +[PPHarvestingUtils shouldAdmitByAgeForBundleIdentifier:groupIdentifier:date:deletionPolicy:asOfDate:]
+ -[PPDefaultBrowserCheck .cxx_destruct]
+ -[PPDefaultBrowserCheck _currentDefaultBrowserBundleID]
+ -[PPDefaultBrowserCheck currentDefaultBrowserBundleID]
+ -[PPDefaultBrowserCheck initWithApplicationWorkspace:]
+ -[PPDefaultBrowserCheck initWithDefaultApplicationWorkspace]
+ -[PPDefaultBrowserCheck invalidateCachedDefaultBrowser]
+ -[PPDefaultBrowserCheck isBundleIDCurrentDefaultBrowser:]
+ -[PPLocalSocialHighlightStore invalidateSocialHighlightCacheForClient:]
+ -[PPSettings _cloudKitDisabledBundleIds]
+ -[PPSettings _refreshCloudKitDisabledBundleIdsRefreshingAccounts:refreshingTCC:]
+ -[PPSettings _triggerDelayedOperationWithCoalescingToken:delaySeconds:operation:]
+ -[PPSocialHighlightDefaultBrowserObserver observerDidObserveDatabaseChange:]
+ -[PPSocialHighlightServerRequestHandler _rankedHighlightsWithLimit:client:variant:queryId:requestQoS:additionalIdentifiers:]
+ -[PPSocialHighlightServerRequestHandler accessValue]
+ -[PPSocialHighlightServerRequestHandler applicationIdentifiersForCurrentRequest]
+ -[PPSocialHighlightServerRequestHandler clientBundleID]
+ -[PPSocialHighlightServerRequestHandler clientIsWebBrowser]
+ -[PPSocialHighlightServerRequestHandler externalEntitlement]
+ -[PPSocialHighlightServerRequestHandler internalEntitlement]
+ -[PPSocialHighlightServerRequestHandler setAccessValue:]
+ -[PPSocialHighlightServerRequestHandler setClientBundleID:]
+ -[PPSocialHighlightServerRequestHandler setClientIsWebBrowser:]
+ -[PPSocialHighlightServerRequestHandler setExternalEntitlement:]
+ -[PPSocialHighlightServerRequestHandler setInternalEntitlement:]
+ -[PPTTLDeletionPolicy effectiveMaxAgeForBundleIdentifier:groupIdentifier:]
+ GCC_except_table1000
+ GCC_except_table1001
+ GCC_except_table1027
+ GCC_except_table1028
+ GCC_except_table1029
+ GCC_except_table1031
+ GCC_except_table1033
+ GCC_except_table1034
+ GCC_except_table1047
+ GCC_except_table1048
+ GCC_except_table1081
+ GCC_except_table1087
+ GCC_except_table1089
+ GCC_except_table1096
+ GCC_except_table1109
+ GCC_except_table1128
+ GCC_except_table1130
+ GCC_except_table1132
+ GCC_except_table1134
+ GCC_except_table1136
+ GCC_except_table1138
+ GCC_except_table1147
+ GCC_except_table1159
+ GCC_except_table1176
+ GCC_except_table1185
+ GCC_except_table1189
+ GCC_except_table1190
+ GCC_except_table1196
+ GCC_except_table1198
+ GCC_except_table1206
+ GCC_except_table1224
+ GCC_except_table1229
+ GCC_except_table1232
+ GCC_except_table1238
+ GCC_except_table1241
+ GCC_except_table1243
+ GCC_except_table1245
+ GCC_except_table1260
+ GCC_except_table1261
+ GCC_except_table1271
+ GCC_except_table1272
+ GCC_except_table1278
+ GCC_except_table1287
+ GCC_except_table1289
+ GCC_except_table1294
+ GCC_except_table1297
+ GCC_except_table1314
+ GCC_except_table1388
+ GCC_except_table1398
+ GCC_except_table1502
+ GCC_except_table1503
+ GCC_except_table1504
+ GCC_except_table1509
+ GCC_except_table1515
+ GCC_except_table1517
+ GCC_except_table1518
+ GCC_except_table1519
+ GCC_except_table1520
+ GCC_except_table1523
+ GCC_except_table1556
+ GCC_except_table1583
+ GCC_except_table1674
+ GCC_except_table1680
+ GCC_except_table1684
+ GCC_except_table1688
+ GCC_except_table1692
+ GCC_except_table1695
+ GCC_except_table1706
+ GCC_except_table1710
+ GCC_except_table173
+ GCC_except_table1743
+ GCC_except_table1777
+ GCC_except_table1783
+ GCC_except_table1787
+ GCC_except_table1792
+ GCC_except_table1801
+ GCC_except_table1814
+ GCC_except_table1817
+ GCC_except_table1822
+ GCC_except_table1908
+ GCC_except_table1919
+ GCC_except_table1930
+ GCC_except_table1939
+ GCC_except_table1959
+ GCC_except_table1963
+ GCC_except_table1966
+ GCC_except_table1990
+ GCC_except_table1992
+ GCC_except_table1997
+ GCC_except_table1999
+ GCC_except_table2015
+ GCC_except_table2021
+ GCC_except_table2028
+ GCC_except_table2074
+ GCC_except_table2119
+ GCC_except_table2123
+ GCC_except_table2144
+ GCC_except_table2150
+ GCC_except_table2157
+ GCC_except_table2164
+ GCC_except_table2237
+ GCC_except_table276
+ GCC_except_table336
+ GCC_except_table337
+ GCC_except_table353
+ GCC_except_table371
+ GCC_except_table424
+ GCC_except_table4262
+ GCC_except_table4268
+ GCC_except_table428
+ GCC_except_table4360
+ GCC_except_table4361
+ GCC_except_table4362
+ GCC_except_table4363
+ GCC_except_table4364
+ GCC_except_table4365
+ GCC_except_table4366
+ GCC_except_table4370
+ GCC_except_table4371
+ GCC_except_table4374
+ GCC_except_table4375
+ GCC_except_table4377
+ GCC_except_table438
+ GCC_except_table4380
+ GCC_except_table4381
+ GCC_except_table4386
+ GCC_except_table4397
+ GCC_except_table4426
+ GCC_except_table4427
+ GCC_except_table4428
+ GCC_except_table4432
+ GCC_except_table4435
+ GCC_except_table4439
+ GCC_except_table4493
+ GCC_except_table4498
+ GCC_except_table4510
+ GCC_except_table4516
+ GCC_except_table4528
+ GCC_except_table4536
+ GCC_except_table4540
+ GCC_except_table4546
+ GCC_except_table4548
+ GCC_except_table4578
+ GCC_except_table4585
+ GCC_except_table4589
+ GCC_except_table4592
+ GCC_except_table4594
+ GCC_except_table4596
+ GCC_except_table4597
+ GCC_except_table4612
+ GCC_except_table4639
+ GCC_except_table4649
+ GCC_except_table4651
+ GCC_except_table4656
+ GCC_except_table4660
+ GCC_except_table471
+ GCC_except_table4744
+ GCC_except_table4752
+ GCC_except_table4758
+ GCC_except_table4884
+ GCC_except_table5007
+ GCC_except_table5023
+ GCC_except_table5034
+ GCC_except_table5048
+ GCC_except_table506
+ GCC_except_table5125
+ GCC_except_table5135
+ GCC_except_table5138
+ GCC_except_table5181
+ GCC_except_table5298
+ GCC_except_table5302
+ GCC_except_table5304
+ GCC_except_table5305
+ GCC_except_table5311
+ GCC_except_table5318
+ GCC_except_table5320
+ GCC_except_table5353
+ GCC_except_table5362
+ GCC_except_table5363
+ GCC_except_table5364
+ GCC_except_table5366
+ GCC_except_table5369
+ GCC_except_table5385
+ GCC_except_table5388
+ GCC_except_table5402
+ GCC_except_table5405
+ GCC_except_table5407
+ GCC_except_table5408
+ GCC_except_table5409
+ GCC_except_table5411
+ GCC_except_table5420
+ GCC_except_table5424
+ GCC_except_table5425
+ GCC_except_table5426
+ GCC_except_table5427
+ GCC_except_table5428
+ GCC_except_table5431
+ GCC_except_table5458
+ GCC_except_table5511
+ GCC_except_table5624
+ GCC_except_table5632
+ GCC_except_table5639
+ GCC_except_table5647
+ GCC_except_table5665
+ GCC_except_table5670
+ GCC_except_table5672
+ GCC_except_table5674
+ GCC_except_table5678
+ GCC_except_table5689
+ GCC_except_table5774
+ GCC_except_table5781
+ GCC_except_table5807
+ GCC_except_table5811
+ GCC_except_table5813
+ GCC_except_table5862
+ GCC_except_table5869
+ GCC_except_table5880
+ GCC_except_table5882
+ GCC_except_table5893
+ GCC_except_table6043
+ GCC_except_table6052
+ GCC_except_table6062
+ GCC_except_table6073
+ GCC_except_table6077
+ GCC_except_table6092
+ GCC_except_table6099
+ GCC_except_table6120
+ GCC_except_table6160
+ GCC_except_table6174
+ GCC_except_table6185
+ GCC_except_table6197
+ GCC_except_table6204
+ GCC_except_table6211
+ GCC_except_table6236
+ GCC_except_table6241
+ GCC_except_table6244
+ GCC_except_table6247
+ GCC_except_table6250
+ GCC_except_table6253
+ GCC_except_table6257
+ GCC_except_table6260
+ GCC_except_table6263
+ GCC_except_table6266
+ GCC_except_table6269
+ GCC_except_table6274
+ GCC_except_table6277
+ GCC_except_table6304
+ GCC_except_table6308
+ GCC_except_table6309
+ GCC_except_table6314
+ GCC_except_table6317
+ GCC_except_table6328
+ GCC_except_table6427
+ GCC_except_table6451
+ GCC_except_table6460
+ GCC_except_table6474
+ GCC_except_table6476
+ GCC_except_table6484
+ GCC_except_table6494
+ GCC_except_table6500
+ GCC_except_table6506
+ GCC_except_table6507
+ GCC_except_table6517
+ GCC_except_table6522
+ GCC_except_table6567
+ GCC_except_table6580
+ GCC_except_table6588
+ GCC_except_table6591
+ GCC_except_table6593
+ GCC_except_table6706
+ GCC_except_table6725
+ GCC_except_table6733
+ GCC_except_table6739
+ GCC_except_table6741
+ GCC_except_table6824
+ GCC_except_table6831
+ GCC_except_table6837
+ GCC_except_table6844
+ GCC_except_table6851
+ GCC_except_table6888
+ GCC_except_table6896
+ GCC_except_table6904
+ GCC_except_table6910
+ GCC_except_table6913
+ GCC_except_table6948
+ GCC_except_table6981
+ GCC_except_table7004
+ GCC_except_table7023
+ GCC_except_table7029
+ GCC_except_table7032
+ GCC_except_table7038
+ GCC_except_table7039
+ GCC_except_table7040
+ GCC_except_table7041
+ GCC_except_table7095
+ GCC_except_table7111
+ GCC_except_table7118
+ GCC_except_table7172
+ GCC_except_table7205
+ GCC_except_table7207
+ GCC_except_table7209
+ GCC_except_table7211
+ GCC_except_table7213
+ GCC_except_table7217
+ GCC_except_table7219
+ GCC_except_table7221
+ GCC_except_table7223
+ GCC_except_table7225
+ GCC_except_table7227
+ GCC_except_table7234
+ GCC_except_table7245
+ GCC_except_table7262
+ GCC_except_table7271
+ GCC_except_table730
+ GCC_except_table731
+ GCC_except_table733
+ GCC_except_table7339
+ GCC_except_table734
+ GCC_except_table7343
+ GCC_except_table7346
+ GCC_except_table7349
+ GCC_except_table7352
+ GCC_except_table7357
+ GCC_except_table7363
+ GCC_except_table7374
+ GCC_except_table7375
+ GCC_except_table738
+ GCC_except_table739
+ GCC_except_table7402
+ GCC_except_table7413
+ GCC_except_table7416
+ GCC_except_table7421
+ GCC_except_table7426
+ GCC_except_table7433
+ GCC_except_table7436
+ GCC_except_table744
+ GCC_except_table7450
+ GCC_except_table7473
+ GCC_except_table7481
+ GCC_except_table7522
+ GCC_except_table7554
+ GCC_except_table7666
+ GCC_except_table7676
+ GCC_except_table7685
+ GCC_except_table7691
+ GCC_except_table7699
+ GCC_except_table7701
+ GCC_except_table7720
+ GCC_except_table7727
+ GCC_except_table7736
+ GCC_except_table7797
+ GCC_except_table7944
+ GCC_except_table7946
+ GCC_except_table7948
+ GCC_except_table7950
+ GCC_except_table7968
+ GCC_except_table7970
+ GCC_except_table7972
+ GCC_except_table7975
+ GCC_except_table7982
+ GCC_except_table7984
+ GCC_except_table7986
+ GCC_except_table7988
+ GCC_except_table7990
+ GCC_except_table7992
+ GCC_except_table7994
+ GCC_except_table7996
+ GCC_except_table8025
+ GCC_except_table8075
+ GCC_except_table8190
+ GCC_except_table8275
+ GCC_except_table8322
+ GCC_except_table8345
+ GCC_except_table8347
+ GCC_except_table8349
+ GCC_except_table8351
+ GCC_except_table8353
+ GCC_except_table8358
+ GCC_except_table8373
+ GCC_except_table8390
+ GCC_except_table923
+ GCC_except_table924
+ GCC_except_table928
+ GCC_except_table929
+ GCC_except_table930
+ GCC_except_table931
+ GCC_except_table934
+ GCC_except_table935
+ GCC_except_table938
+ GCC_except_table964
+ GCC_except_table970
+ GCC_except_table971
+ GCC_except_table982
+ GCC_except_table989
+ GCC_except_table990
+ GCC_except_table991
+ GCC_except_table992
+ GCC_except_table993
+ GCC_except_table996
+ GCC_except_table997
+ GCC_except_table998
+ GCC_except_table999
+ _APHiddenAppsChangedNotificationCStr
+ _APLockedAppsChangedNotificationCStr
+ _OBJC_CLASS_$_APApplication
+ _OBJC_CLASS_$_LSObserver
+ _OBJC_CLASS_$_PPDefaultBrowserCheck
+ _OBJC_CLASS_$_PPSocialHighlightDefaultBrowserObserver
+ _OBJC_IVAR_$_PPDefaultBrowserCheck._cachedDefaultBrowserBundleID
+ _OBJC_IVAR_$_PPDefaultBrowserCheck._generation
+ _OBJC_IVAR_$_PPDefaultBrowserCheck._hasCachedDefaultBrowser
+ _OBJC_IVAR_$_PPDefaultBrowserCheck._lock
+ _OBJC_IVAR_$_PPDefaultBrowserCheck._workspace
+ _OBJC_IVAR_$_PPSettings._cloudKitRewriteEnabled
+ _OBJC_IVAR_$_PPSettingsGuardedData._accountsCloudKitDisabledBundleIdentifiers
+ _OBJC_IVAR_$_PPSettingsGuardedData._hasLoadedDonationDisabledBundleIdentifiers
+ _OBJC_IVAR_$_PPSettingsGuardedData._purgeHandlerRegistered
+ _OBJC_IVAR_$_PPSettingsGuardedData._tccCloudKitDisabledBundleIdentifiers
+ _OBJC_IVAR_$_PPSocialHighlightServerRequestHandler._accessValue
+ _OBJC_IVAR_$_PPSocialHighlightServerRequestHandler._clientBundleID
+ _OBJC_IVAR_$_PPSocialHighlightServerRequestHandler._clientIsWebBrowser
+ _OBJC_IVAR_$_PPSocialHighlightServerRequestHandler._externalEntitlement
+ _OBJC_IVAR_$_PPSocialHighlightServerRequestHandler._internalEntitlement
+ _OBJC_METACLASS_$_PPDefaultBrowserCheck
+ _OBJC_METACLASS_$_PPSocialHighlightDefaultBrowserObserver
+ _OUTLINED_FUNCTION_46
+ _OUTLINED_FUNCTION_47
+ _OUTLINED_FUNCTION_48
+ _OUTLINED_FUNCTION_49
+ _OUTLINED_FUNCTION_50
+ _OUTLINED_FUNCTION_51
+ _OUTLINED_FUNCTION_52
+ _OUTLINED_FUNCTION_53
+ _OUTLINED_FUNCTION_54
+ _OUTLINED_FUNCTION_55
+ _OUTLINED_FUNCTION_56
+ _OUTLINED_FUNCTION_57
+ _PPBuildApplicationIdentifiers
+ _PPSocialHighlightHandleDefaultBrowserChange
+ _PPSocialHighlightResetDefaultBrowserChangeTrackingForTesting
+ __OBJC_$_CLASS_METHODS_PPDefaultBrowserCheck
+ __OBJC_$_INSTANCE_METHODS_PPDefaultBrowserCheck
+ __OBJC_$_INSTANCE_METHODS_PPSocialHighlightDefaultBrowserObserver
+ __OBJC_$_INSTANCE_VARIABLES_PPDefaultBrowserCheck
+ __OBJC_$_PROP_LIST_PPSocialHighlightDefaultBrowserObserver
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_LSObserverDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_LSObserverDelegate
+ __OBJC_$_PROTOCOL_REFS_LSObserverDelegate
+ __OBJC_CLASS_PROTOCOLS_$_PPSocialHighlightDefaultBrowserObserver
+ __OBJC_CLASS_RO_$_PPDefaultBrowserCheck
+ __OBJC_CLASS_RO_$_PPSocialHighlightDefaultBrowserObserver
+ __OBJC_LABEL_PROTOCOL_$_LSObserverDelegate
+ __OBJC_METACLASS_RO_$_PPDefaultBrowserCheck
+ __OBJC_METACLASS_RO_$_PPSocialHighlightDefaultBrowserObserver
+ __OBJC_PROTOCOL_$_LSObserverDelegate
+ __PPCachedDefaultTTLPolicy
+ __PPCachedDefaultTTLPolicy.cachedPolicy
+ __PPCachedDefaultTTLPolicy.cachedPolicyLock
+ ___124-[PPSocialHighlightServerRequestHandler _rankedHighlightsWithLimit:client:variant:queryId:requestQoS:additionalIdentifiers:]_block_invoke
+ ___124-[PPSocialHighlightServerRequestHandler _rankedHighlightsWithLimit:client:variant:queryId:requestQoS:additionalIdentifiers:]_block_invoke_2
+ ___124-[PPSocialHighlightServerRequestHandler _rankedHighlightsWithLimit:client:variant:queryId:requestQoS:additionalIdentifiers:]_block_invoke_3
+ ___124-[PPSocialHighlightServerRequestHandler _rankedHighlightsWithLimit:client:variant:queryId:requestQoS:additionalIdentifiers:]_block_invoke_4
+ ___124-[PPSocialHighlightServerRequestHandler _rankedHighlightsWithLimit:client:variant:queryId:requestQoS:additionalIdentifiers:]_block_invoke_5
+ ___18-[PPSettings init]_block_invoke_5
+ ___36+[PPDefaultBrowserCheck sharedCheck]_block_invoke
+ ___39-[PPSocialHighlightServerDelegate init]_block_invoke
+ ___60-[PPSettings registerCloudKitDisabledBundleIdRewriteHandler]_block_invoke_4
+ ___60-[PPSettings registerCloudKitDisabledBundleIdRewriteHandler]_block_invoke_5
+ ___80-[PPSettings _refreshCloudKitDisabledBundleIdsRefreshingAccounts:refreshingTCC:]_block_invoke
+ ___81-[PPSettings _triggerDelayedOperationWithCoalescingToken:delaySeconds:operation:]_block_invoke
+ ___81-[PPSettings _triggerDelayedOperationWithCoalescingToken:delaySeconds:operation:]_block_invoke_2
+ ___block_descriptor_32_e31_v16?0"PPSettingsGuardedData"8l
+ ___block_descriptor_48_e8_32r40r_e31_v16?0"PPSettingsGuardedData"8lr32l8r40l8
+ ___block_descriptor_48_e8_32s40r_e31_v16?0"PPSettingsGuardedData"8lr40l8s32l8
+ ___block_descriptor_48_e8_32s40w_e24_v16?0"NSNotification"8ls32l8w40l8
+ ___block_descriptor_72_e8_32s40s48r56r64r_e31_v16?0"PPSettingsGuardedData"8ls32l8s40l8r48l8r56l8r64l8
+ ___block_descriptor_73_e8_32s40s48r56r64r_e31_v16?0"PPSettingsGuardedData"8ls32l8r48l8r56l8s40l8r64l8
+ ___block_descriptor_73_e8_32s40s48s56s_e48_v16?0"PPConnectionsScoredLocationGuardedData"8ls32l8s40l8s48l8s56l8
+ __handleCloudStorageDeletedByUser._pasOnceToken17
+ __os_feature_enabled_simple_impl
+ __rankedHighlightsWithLimit:client:variant:queryId:requestQoS:additionalIdentifiers:._pasExprOnceResult
+ __rankedHighlightsWithLimit:client:variant:queryId:requestQoS:additionalIdentifiers:._pasOnceToken3
+ __triggerDelayedOperationWithCoalescingToken:delaySeconds:operation:._pasExprOnceResult
+ __triggerDelayedOperationWithCoalescingToken:delaySeconds:operation:._pasOnceToken33
+ _init.lsObserver
+ _init.observer
+ _init.onceToken
+ _init.pendingTCCRequests
+ _kPPCanLearnFromAppKey_block_invoke._pasOnceToken26
+ _kPPCanLearnFromAppKey_block_invoke.pendingAccountRequests
+ _kTCCServiceSiriAccess
+ _sHasHandledBrowserChange
+ _sLastHandledBrowserBundleID
+ _sLastHandledBrowserLock
+ _sharedCheck.onceToken
+ _sharedCheck.sharedCheck
- -[PPSettings _donationDisabledBundleIds]
- -[PPSettings _invokeChangeHandlersAsync]
- -[PPSettings _refreshCloudKitDisabledBundleIds]
- -[PPSettings _triggerDelayedBundleIdPurge]
- -[PPSettings _triggerDelayedOperationWithCoalescingToken:operation:]
- -[PPSocialHighlightServerRequestHandler applicationIdentifiers]
- -[PPSocialHighlightServerRequestHandler setApplicationIdentifiers:]
- GCC_except_table1009
- GCC_except_table1023
- GCC_except_table1024
- GCC_except_table1057
- GCC_except_table1061
- GCC_except_table1063
- GCC_except_table1065
- GCC_except_table1072
- GCC_except_table1104
- GCC_except_table1106
- GCC_except_table1108
- GCC_except_table1110
- GCC_except_table1112
- GCC_except_table1114
- GCC_except_table1123
- GCC_except_table1135
- GCC_except_table1152
- GCC_except_table1161
- GCC_except_table1165
- GCC_except_table1166
- GCC_except_table1172
- GCC_except_table1174
- GCC_except_table1182
- GCC_except_table1200
- GCC_except_table1204
- GCC_except_table1207
- GCC_except_table1210
- GCC_except_table1212
- GCC_except_table1214
- GCC_except_table1228
- GCC_except_table1242
- GCC_except_table1259
- GCC_except_table1268
- GCC_except_table1270
- GCC_except_table1275
- GCC_except_table1292
- GCC_except_table1344
- GCC_except_table1376
- GCC_except_table1479
- GCC_except_table1480
- GCC_except_table1481
- GCC_except_table1482
- GCC_except_table1487
- GCC_except_table1493
- GCC_except_table1495
- GCC_except_table1496
- GCC_except_table1497
- GCC_except_table1498
- GCC_except_table1528
- GCC_except_table1555
- GCC_except_table157
- GCC_except_table1646
- GCC_except_table1652
- GCC_except_table1656
- GCC_except_table1660
- GCC_except_table1664
- GCC_except_table1667
- GCC_except_table1678
- GCC_except_table1682
- GCC_except_table1715
- GCC_except_table1749
- GCC_except_table1755
- GCC_except_table1758
- GCC_except_table1759
- GCC_except_table1764
- GCC_except_table1773
- GCC_except_table1789
- GCC_except_table1794
- GCC_except_table1880
- GCC_except_table1891
- GCC_except_table1902
- GCC_except_table1910
- GCC_except_table1911
- GCC_except_table1931
- GCC_except_table1935
- GCC_except_table1962
- GCC_except_table1964
- GCC_except_table1969
- GCC_except_table1971
- GCC_except_table1987
- GCC_except_table1993
- GCC_except_table2000
- GCC_except_table2046
- GCC_except_table2091
- GCC_except_table2095
- GCC_except_table2116
- GCC_except_table2122
- GCC_except_table2129
- GCC_except_table2136
- GCC_except_table2209
- GCC_except_table252
- GCC_except_table312
- GCC_except_table313
- GCC_except_table329
- GCC_except_table347
- GCC_except_table400
- GCC_except_table404
- GCC_except_table414
- GCC_except_table4234
- GCC_except_table4240
- GCC_except_table4332
- GCC_except_table4333
- GCC_except_table4334
- GCC_except_table4335
- GCC_except_table4336
- GCC_except_table4337
- GCC_except_table4338
- GCC_except_table4342
- GCC_except_table4343
- GCC_except_table4346
- GCC_except_table4347
- GCC_except_table4349
- GCC_except_table4352
- GCC_except_table4353
- GCC_except_table4358
- GCC_except_table4369
- GCC_except_table4398
- GCC_except_table4399
- GCC_except_table4400
- GCC_except_table4404
- GCC_except_table4407
- GCC_except_table4411
- GCC_except_table4465
- GCC_except_table447
- GCC_except_table4470
- GCC_except_table4472
- GCC_except_table4482
- GCC_except_table4488
- GCC_except_table4492
- GCC_except_table4508
- GCC_except_table4512
- GCC_except_table4518
- GCC_except_table4537
- GCC_except_table4550
- GCC_except_table4557
- GCC_except_table4561
- GCC_except_table4564
- GCC_except_table4566
- GCC_except_table4568
- GCC_except_table4569
- GCC_except_table4584
- GCC_except_table4611
- GCC_except_table4623
- GCC_except_table4628
- GCC_except_table4632
- GCC_except_table4716
- GCC_except_table4724
- GCC_except_table4730
- GCC_except_table482
- GCC_except_table4856
- GCC_except_table4979
- GCC_except_table4992
- GCC_except_table4995
- GCC_except_table5006
- GCC_except_table5097
- GCC_except_table5107
- GCC_except_table5110
- GCC_except_table5153
- GCC_except_table5270
- GCC_except_table5274
- GCC_except_table5276
- GCC_except_table5277
- GCC_except_table5283
- GCC_except_table5290
- GCC_except_table5292
- GCC_except_table5325
- GCC_except_table5334
- GCC_except_table5335
- GCC_except_table5336
- GCC_except_table5338
- GCC_except_table5341
- GCC_except_table5357
- GCC_except_table5360
- GCC_except_table5374
- GCC_except_table5377
- GCC_except_table5379
- GCC_except_table5380
- GCC_except_table5381
- GCC_except_table5383
- GCC_except_table5392
- GCC_except_table5396
- GCC_except_table5397
- GCC_except_table5398
- GCC_except_table5399
- GCC_except_table5400
- GCC_except_table5403
- GCC_except_table5430
- GCC_except_table5483
- GCC_except_table5595
- GCC_except_table5603
- GCC_except_table5610
- GCC_except_table5618
- GCC_except_table5636
- GCC_except_table5641
- GCC_except_table5643
- GCC_except_table5645
- GCC_except_table5649
- GCC_except_table5660
- GCC_except_table5745
- GCC_except_table5752
- GCC_except_table5778
- GCC_except_table5782
- GCC_except_table5784
- GCC_except_table5833
- GCC_except_table5840
- GCC_except_table5851
- GCC_except_table5853
- GCC_except_table5864
- GCC_except_table6014
- GCC_except_table6019
- GCC_except_table6023
- GCC_except_table6033
- GCC_except_table6044
- GCC_except_table6063
- GCC_except_table6070
- GCC_except_table6091
- GCC_except_table6131
- GCC_except_table6145
- GCC_except_table6156
- GCC_except_table6168
- GCC_except_table6175
- GCC_except_table6182
- GCC_except_table6189
- GCC_except_table6207
- GCC_except_table6208
- GCC_except_table6212
- GCC_except_table6215
- GCC_except_table6221
- GCC_except_table6224
- GCC_except_table6228
- GCC_except_table6231
- GCC_except_table6234
- GCC_except_table6240
- GCC_except_table6245
- GCC_except_table6248
- GCC_except_table6251
- GCC_except_table6270
- GCC_except_table6275
- GCC_except_table6279
- GCC_except_table6285
- GCC_except_table6288
- GCC_except_table6398
- GCC_except_table6422
- GCC_except_table6431
- GCC_except_table6445
- GCC_except_table6447
- GCC_except_table6455
- GCC_except_table6459
- GCC_except_table6465
- GCC_except_table6471
- GCC_except_table6477
- GCC_except_table6478
- GCC_except_table6493
- GCC_except_table6537
- GCC_except_table6550
- GCC_except_table6558
- GCC_except_table6561
- GCC_except_table6563
- GCC_except_table6676
- GCC_except_table6695
- GCC_except_table6703
- GCC_except_table6709
- GCC_except_table6711
- GCC_except_table6794
- GCC_except_table6801
- GCC_except_table6807
- GCC_except_table6814
- GCC_except_table6821
- GCC_except_table6858
- GCC_except_table6866
- GCC_except_table6874
- GCC_except_table6880
- GCC_except_table6883
- GCC_except_table6918
- GCC_except_table6951
- GCC_except_table6963
- GCC_except_table6974
- GCC_except_table6978
- GCC_except_table6999
- GCC_except_table7002
- GCC_except_table7009
- GCC_except_table7010
- GCC_except_table7011
- GCC_except_table706
- GCC_except_table7065
- GCC_except_table707
- GCC_except_table7081
- GCC_except_table7088
- GCC_except_table709
- GCC_except_table710
- GCC_except_table714
- GCC_except_table7142
- GCC_except_table715
- GCC_except_table7157
- GCC_except_table7175
- GCC_except_table7177
- GCC_except_table7179
- GCC_except_table7181
- GCC_except_table7183
- GCC_except_table7185
- GCC_except_table7189
- GCC_except_table7191
- GCC_except_table7193
- GCC_except_table7195
- GCC_except_table7197
- GCC_except_table720
- GCC_except_table7204
- GCC_except_table7232
- GCC_except_table7241
- GCC_except_table7309
- GCC_except_table7313
- GCC_except_table7316
- GCC_except_table7319
- GCC_except_table7322
- GCC_except_table7327
- GCC_except_table7333
- GCC_except_table7342
- GCC_except_table7344
- GCC_except_table7345
- GCC_except_table7373
- GCC_except_table7383
- GCC_except_table7386
- GCC_except_table7391
- GCC_except_table7396
- GCC_except_table7406
- GCC_except_table7420
- GCC_except_table7443
- GCC_except_table7451
- GCC_except_table7492
- GCC_except_table7524
- GCC_except_table7606
- GCC_except_table7625
- GCC_except_table7639
- GCC_except_table7641
- GCC_except_table7646
- GCC_except_table7661
- GCC_except_table7667
- GCC_except_table7690
- GCC_except_table7706
- GCC_except_table7767
- GCC_except_table7778
- GCC_except_table7782
- GCC_except_table7784
- GCC_except_table7786
- GCC_except_table7788
- GCC_except_table7790
- GCC_except_table7792
- GCC_except_table7794
- GCC_except_table7796
- GCC_except_table7798
- GCC_except_table7800
- GCC_except_table7802
- GCC_except_table7804
- GCC_except_table7806
- GCC_except_table7810
- GCC_except_table7945
- GCC_except_table7995
- GCC_except_table8045
- GCC_except_table8160
- GCC_except_table8245
- GCC_except_table8292
- GCC_except_table8315
- GCC_except_table8317
- GCC_except_table8319
- GCC_except_table8321
- GCC_except_table8323
- GCC_except_table8328
- GCC_except_table8343
- GCC_except_table8360
- GCC_except_table899
- GCC_except_table900
- GCC_except_table904
- GCC_except_table905
- GCC_except_table906
- GCC_except_table907
- GCC_except_table910
- GCC_except_table911
- GCC_except_table914
- GCC_except_table940
- GCC_except_table942
- GCC_except_table943
- GCC_except_table946
- GCC_except_table947
- GCC_except_table949
- GCC_except_table950
- GCC_except_table956
- GCC_except_table958
- GCC_except_table962
- GCC_except_table965
- GCC_except_table968
- GCC_except_table969
- GCC_except_table972
- GCC_except_table975
- GCC_except_table976
- GCC_except_table977
- GCC_except_table979
- GCC_except_table981
- GCC_except_table983
- _OBJC_IVAR_$_PPSocialHighlightServerRequestHandler._applicationIdentifiers
- ___101-[PPSocialHighlightServerRequestHandler rankedHighlightsWithLimit:client:variant:queryId:requestQoS:]_block_invoke
- ___101-[PPSocialHighlightServerRequestHandler rankedHighlightsWithLimit:client:variant:queryId:requestQoS:]_block_invoke_2
- ___101-[PPSocialHighlightServerRequestHandler rankedHighlightsWithLimit:client:variant:queryId:requestQoS:]_block_invoke_3
- ___101-[PPSocialHighlightServerRequestHandler rankedHighlightsWithLimit:client:variant:queryId:requestQoS:]_block_invoke_4
- ___101-[PPSocialHighlightServerRequestHandler rankedHighlightsWithLimit:client:variant:queryId:requestQoS:]_block_invoke_5
- ___47-[PPSettings _refreshCloudKitDisabledBundleIds]_block_invoke
- ___50-[PPSettings registerDisabledBundleIdPurgeHandler]_block_invoke_3
- ___50-[PPSettings registerDisabledBundleIdPurgeHandler]_block_invoke_4
- ___51-[PPSettings bundleIdentifierIsEnabledForCloudKit:]_block_invoke_2
- ___68-[PPSettings _triggerDelayedOperationWithCoalescingToken:operation:]_block_invoke
- ___68-[PPSettings _triggerDelayedOperationWithCoalescingToken:operation:]_block_invoke_2
- ___block_descriptor_48_e8_32s40bs_e8_v12?0i8ls40l8s32l8
- ___block_descriptor_56_e8_32s40s48bs_e24_v16?0"NSNotification"8ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s_e48_v16?0"PPConnectionsScoredLocationGuardedData"8ls32l8s40l8
- __handleCloudStorageDeletedByUser._pasOnceToken15
- __triggerDelayedOperationWithCoalescingToken:operation:._pasExprOnceResult
- __triggerDelayedOperationWithCoalescingToken:operation:._pasOnceToken33
- _kPPCanLearnFromAppKey_block_invoke._pasOnceToken24
- _rankedHighlightsWithLimit:client:variant:queryId:requestQoS:._pasExprOnceResult
- _rankedHighlightsWithLimit:client:variant:queryId:requestQoS:._pasOnceToken3
- _registerDisabledBundleIdPurgeHandler._purgeObserver
- _registerDisabledBundleIdPurgeHandler.prevDisabledBundleIds
CStrings:
+ "AppExclusions"
+ "IntelligenceFlow"
+ "PPDefaultBrowserCheck: no application workspace; not treating %{public}@ as default browser"
+ "PPDefaultBrowserCheck: no client bundle identifier; not treating client as default browser"
+ "PPDefaultBrowserCheck: no current default browser (%{public}@)"
+ "PPHarvestingUtils: age gate fail-open for bundle %@ group %@ (date=%@)"
+ "PPHarvestingUtils: age gate skip bundle %@ group %@ age=%.0fs window=%.0fs"
+ "PPLocalSocialHighlightStore: invalidateSocialHighlightCacheForClient: %@"
+ "PPSettings TCC disabled for Ubiquity: %@ Liverpool: %@"
+ "PPSettings failed to load bundleIds disabled for SiriAccess."
+ "PPSettings failed to register AppProtection change handler."
+ "PPSettings failed to register TCC access change handler."
+ "PPSocialHighlightServer: default browser changed from %{public}@ to %{public}@, invalidating cache for those clients only"
+ "PPSocialHighlightServer: granting all-links wildcard to current default browser %{public}@"
+ "PPSocialHighlightServer: observed LaunchServices database change"
+ "PPSocialHighlightServer: rankedHighlightsForSyncedItems applicationIdentifiers: %@"
+ "PPSocialHighlightServer: rankedHighlightsWithLimit applicationIdentifiers: %@"
+ "PPSocialHighlightServer: validateConnection clientBundleID: %@ accessValue: %@ internal: %d external: %d webBrowser: %d"
+ "PPSocialHighlightServer: withholding all-links wildcard from browser client %{public}@ (not the current default browser)"
+ "ThirdPartyBrowserSyndication"
+ "com.apple.proactive.PersonalizationPortrait.SocialHighlight.defaultBrowserDidChange"
- "PPSettings TCC disabled for Liverpool: %@"
- "PPSettings TCC disabled for Ubiquity: %@"
- "PPSettings failed to associate bundleId purge handler with notification %s ."
- "PPSettings failed to register for notification: %s"
- "PPSettings invalidating client caches due to %lu newly disabled bundleId(s)."
- "PPSocialHighlightServer: validateConnection applicationIdentifiers: %@"
- "com.apple.suggestions.pp.disabled-bundleid-update-notification"
- "purgeObserver"
```
