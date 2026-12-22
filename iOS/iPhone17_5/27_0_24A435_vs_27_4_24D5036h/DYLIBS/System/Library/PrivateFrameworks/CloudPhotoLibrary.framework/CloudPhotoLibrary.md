## CloudPhotoLibrary

> `/System/Library/PrivateFrameworks/CloudPhotoLibrary.framework/CloudPhotoLibrary`

```diff

-912.0.235.0.0
-  __TEXT.__text: 0x1cbee8
-  __TEXT.__objc_methlist: 0x15d54
-  __TEXT.__const: 0x328
-  __TEXT.__gcc_except_tab: 0x4d78
-  __TEXT.__oslogstring: 0x16d40
-  __TEXT.__cstring: 0x181b9
-  __TEXT.__unwind_info: 0x6d60
+930.0.120.0.0
+  __TEXT.__text: 0x1cc514
+  __TEXT.__objc_methlist: 0x15cdc
+  __TEXT.__const: 0x338
+  __TEXT.__gcc_except_tab: 0x4d4c
+  __TEXT.__oslogstring: 0x16e1c
+  __TEXT.__cstring: 0x182af
+  __TEXT.__ustring: 0xc
+  __TEXT.__unwind_info: 0x6d30
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_catlist: 0x90
   __DATA_CONST.__objc_protolist: 0x1b8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x9318
+  __DATA_CONST.__objc_selrefs: 0x92f8
   __DATA_CONST.__objc_protorefs: 0x38
   __DATA_CONST.__objc_superrefs: 0x940
-  __DATA_CONST.__objc_arraydata: 0x1448
+  __DATA_CONST.__objc_arraydata: 0x14c8
   __DATA_CONST.__got: 0xb48
   __AUTH_CONST.__const: 0x2cc0
-  __AUTH_CONST.__cfstring: 0x17d60
-  __AUTH_CONST.__objc_const: 0x239e8
-  __AUTH_CONST.__objc_intobj: 0x798
+  __AUTH_CONST.__cfstring: 0x17ee0
+  __AUTH_CONST.__objc_const: 0x23aa8
+  __AUTH_CONST.__objc_dictobj: 0x190
+  __AUTH_CONST.__objc_intobj: 0x7e0
   __AUTH_CONST.__objc_arrayobj: 0x78
-  __AUTH_CONST.__objc_dictobj: 0x140
   __AUTH_CONST.__objc_floatobj: 0x50
-  __AUTH_CONST.__auth_got: 0x7a8
-  __AUTH.__objc_data: 0x50
-  __DATA.__objc_ivar: 0x1c28
-  __DATA.__data: 0x1680
-  __DATA.__bss: 0xc98
-  __DATA.__common: 0x30
-  __DATA_DIRTY.__objc_data: 0x62c0
-  __DATA_DIRTY.__bss: 0x390
+  __AUTH_CONST.__auth_got: 0x7a0
+  __DATA.__objc_ivar: 0x1c3c
+  __DATA.__data: 0x138
+  __DATA.__bss: 0xc88
+  __DATA.__common: 0x20
+  __DATA_DIRTY.__objc_data: 0x6310
+  __DATA_DIRTY.__data: 0x1550
+  __DATA_DIRTY.__bss: 0x3a0
   __DATA_DIRTY.__common: 0x8
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libcupolicy.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 4DD6E7BF-7B78-3E33-B8B3-541C44B3B2A3
-  Functions: 9798
-  Symbols:   15566
-  CStrings:  5153
+  UUID: FA9C4A60-5DA3-3173-BCFF-0CE2C9EC7A14
+  Functions: 9800
+  Symbols:   15574
+  CStrings:  5166
 
Symbols:
+ +[CPLShare scopeTypeForShareURL:]
+ -[CPLEngineLibrary containerHasBeenWipedDueToEncryptedDataReset]
+ -[CPLEngineLibrary setContainerHasBeenWipedDueToEncryptedDataReset:]
+ -[CPLEngineScheduler _disableSynchronizationBecauseContainerHasBeenWipedDueToEncryptedDataResetLocked]
+ -[CPLEngineScheduler noteContainerHasBeenWipedDueToEncryptedDataReset]
+ -[CPLNetworkState isSufficientlyDifferentFromNetworkState:]
+ -[CPLPostChange lastUserEditedDate]
+ -[CPLPostChange setLastUserEditedDate:]
+ -[CPLPushToTransportScopeTask _contributorsUpdatesInTransaction:localChanges:]
+ -[CPLPushToTransportScopeTask _updateContributors:localChanges:]
+ -[CPLStatus containerHasBeenWipedDueToEncryptedDataReset]
+ -[CPLStatus setContainerHasBeenWipedDueToEncryptedDataReset:]
+ -[CPLSyncSession report:]
+ -[CPLSyncSession reportCount:direction:]
+ -[CPLTextCommentChange lastUserEditedDate]
+ -[CPLTextCommentChange setLastUserEditedDate:]
+ -[CPLUploadPushedChangesTask _setScopeHasChangesToPullFromTransportInTransaction:]
+ GCC_except_table1127
+ GCC_except_table1128
+ GCC_except_table1131
+ GCC_except_table1138
+ GCC_except_table1142
+ GCC_except_table1169
+ GCC_except_table1176
+ GCC_except_table1186
+ GCC_except_table1189
+ GCC_except_table1264
+ GCC_except_table1278
+ GCC_except_table1281
+ GCC_except_table1304
+ GCC_except_table1380
+ GCC_except_table1384
+ GCC_except_table1386
+ GCC_except_table1466
+ GCC_except_table1484
+ GCC_except_table1486
+ GCC_except_table1604
+ GCC_except_table1607
+ GCC_except_table1705
+ GCC_except_table1725
+ GCC_except_table1751
+ GCC_except_table1762
+ GCC_except_table1783
+ GCC_except_table1803
+ GCC_except_table1807
+ GCC_except_table1833
+ GCC_except_table184
+ GCC_except_table1865
+ GCC_except_table1905
+ GCC_except_table191
+ GCC_except_table1970
+ GCC_except_table1996
+ GCC_except_table2000
+ GCC_except_table2009
+ GCC_except_table2027
+ GCC_except_table2040
+ GCC_except_table2045
+ GCC_except_table2053
+ GCC_except_table2054
+ GCC_except_table2173
+ GCC_except_table2196
+ GCC_except_table2202
+ GCC_except_table2210
+ GCC_except_table2216
+ GCC_except_table2220
+ GCC_except_table2228
+ GCC_except_table2231
+ GCC_except_table2283
+ GCC_except_table2418
+ GCC_except_table2426
+ GCC_except_table2428
+ GCC_except_table2439
+ GCC_except_table2446
+ GCC_except_table2461
+ GCC_except_table2557
+ GCC_except_table2568
+ GCC_except_table2623
+ GCC_except_table2625
+ GCC_except_table2747
+ GCC_except_table2896
+ GCC_except_table2943
+ GCC_except_table3011
+ GCC_except_table3034
+ GCC_except_table3184
+ GCC_except_table3195
+ GCC_except_table3268
+ GCC_except_table3272
+ GCC_except_table3288
+ GCC_except_table3310
+ GCC_except_table3327
+ GCC_except_table3328
+ GCC_except_table3338
+ GCC_except_table3369
+ GCC_except_table3446
+ GCC_except_table3477
+ GCC_except_table3488
+ GCC_except_table3508
+ GCC_except_table3511
+ GCC_except_table3513
+ GCC_except_table3515
+ GCC_except_table3546
+ GCC_except_table3603
+ GCC_except_table3605
+ GCC_except_table3621
+ GCC_except_table3644
+ GCC_except_table3660
+ GCC_except_table3662
+ GCC_except_table3759
+ GCC_except_table3785
+ GCC_except_table4078
+ GCC_except_table4273
+ GCC_except_table4326
+ GCC_except_table4330
+ GCC_except_table4332
+ GCC_except_table4337
+ GCC_except_table4339
+ GCC_except_table4347
+ GCC_except_table4349
+ GCC_except_table435
+ GCC_except_table4356
+ GCC_except_table4359
+ GCC_except_table4362
+ GCC_except_table4368
+ GCC_except_table437
+ GCC_except_table4370
+ GCC_except_table4372
+ GCC_except_table4374
+ GCC_except_table4389
+ GCC_except_table4455
+ GCC_except_table4457
+ GCC_except_table4489
+ GCC_except_table4497
+ GCC_except_table451
+ GCC_except_table4561
+ GCC_except_table4567
+ GCC_except_table4571
+ GCC_except_table491
+ GCC_except_table4910
+ GCC_except_table494
+ GCC_except_table4944
+ GCC_except_table4946
+ GCC_except_table4972
+ GCC_except_table498
+ GCC_except_table502
+ GCC_except_table5030
+ GCC_except_table5270
+ GCC_except_table5274
+ GCC_except_table5276
+ GCC_except_table5278
+ GCC_except_table5282
+ GCC_except_table5294
+ GCC_except_table5298
+ GCC_except_table5304
+ GCC_except_table5311
+ GCC_except_table5326
+ GCC_except_table5327
+ GCC_except_table5333
+ GCC_except_table5380
+ GCC_except_table544
+ GCC_except_table552
+ GCC_except_table5634
+ GCC_except_table5640
+ GCC_except_table5667
+ GCC_except_table5730
+ GCC_except_table5739
+ GCC_except_table5760
+ GCC_except_table5774
+ GCC_except_table5784
+ GCC_except_table5789
+ GCC_except_table5849
+ GCC_except_table5921
+ GCC_except_table5949
+ GCC_except_table5969
+ GCC_except_table6000
+ GCC_except_table6018
+ GCC_except_table6025
+ GCC_except_table6033
+ GCC_except_table6035
+ GCC_except_table6049
+ GCC_except_table6051
+ GCC_except_table6054
+ GCC_except_table6168
+ GCC_except_table6320
+ GCC_except_table6362
+ GCC_except_table6372
+ GCC_except_table6373
+ GCC_except_table658
+ GCC_except_table6630
+ GCC_except_table6734
+ GCC_except_table6744
+ GCC_except_table6848
+ GCC_except_table6862
+ GCC_except_table700
+ GCC_except_table704
+ GCC_except_table7054
+ GCC_except_table706
+ GCC_except_table731
+ GCC_except_table7537
+ GCC_except_table7852
+ GCC_except_table7856
+ GCC_except_table7861
+ GCC_except_table7863
+ GCC_except_table7868
+ GCC_except_table7872
+ GCC_except_table7874
+ GCC_except_table7883
+ GCC_except_table7885
+ GCC_except_table7887
+ GCC_except_table7895
+ GCC_except_table7897
+ GCC_except_table7899
+ GCC_except_table7901
+ GCC_except_table7903
+ GCC_except_table7905
+ GCC_except_table7913
+ GCC_except_table7915
+ GCC_except_table7917
+ GCC_except_table7919
+ GCC_except_table7921
+ GCC_except_table7932
+ GCC_except_table7934
+ GCC_except_table7936
+ GCC_except_table7938
+ GCC_except_table7940
+ GCC_except_table7942
+ GCC_except_table7944
+ GCC_except_table7946
+ GCC_except_table7948
+ GCC_except_table7950
+ GCC_except_table7952
+ GCC_except_table7983
+ GCC_except_table7999
+ GCC_except_table8005
+ GCC_except_table8008
+ GCC_except_table8010
+ GCC_except_table8012
+ GCC_except_table8088
+ GCC_except_table8090
+ GCC_except_table8179
+ GCC_except_table8208
+ GCC_except_table8213
+ GCC_except_table8215
+ GCC_except_table8217
+ GCC_except_table8219
+ GCC_except_table8221
+ GCC_except_table8223
+ GCC_except_table8225
+ GCC_except_table8228
+ GCC_except_table8233
+ GCC_except_table8235
+ GCC_except_table8237
+ GCC_except_table8238
+ GCC_except_table8240
+ GCC_except_table8374
+ GCC_except_table8388
+ GCC_except_table8439
+ GCC_except_table847
+ GCC_except_table8558
+ GCC_except_table8612
+ GCC_except_table8617
+ GCC_except_table8745
+ GCC_except_table8751
+ GCC_except_table8760
+ GCC_except_table8769
+ GCC_except_table8781
+ GCC_except_table8841
+ GCC_except_table8850
+ GCC_except_table8864
+ GCC_except_table8883
+ GCC_except_table8904
+ GCC_except_table8929
+ GCC_except_table8932
+ GCC_except_table8983
+ GCC_except_table8986
+ GCC_except_table919
+ GCC_except_table927
+ GCC_except_table957
+ GCC_except_table982
+ _CPLRecordModificationDatePrecision
+ _OBJC_IVAR_$_CPLEngineScheduler._lastSessionFailedBecauseOfNetwork
+ _OBJC_IVAR_$_CPLPostChange._lastUserEditedDate
+ _OBJC_IVAR_$_CPLPushToTransportScopeTask._cloudCache
+ _OBJC_IVAR_$_CPLPushToTransportScopeTask._idMapping
+ _OBJC_IVAR_$_CPLTextCommentChange._lastUserEditedDate
+ _OBJC_IVAR_$_CPLUploadPushedChangesTask._hasNotedScopeNeedsToPullFromTransport
+ __OBJC_$_CATEGORY_CLASS_METHODS_NSKeyedUnarchiver_$_CPLSafeArchiving
+ __OBJC_$_CATEGORY_NSKeyedUnarchiver_$_CPLSafeArchiving
+ __OBJC_$_CLASS_METHODS_CPLAlbumChange(CPLIDMapping|CPLPlaceholderRecord|CPLPushSessionTracker|CPLNSCoding)
+ __OBJC_$_CLASS_METHODS_CPLAssetChange(DefaultsSupport|CPLClientCacheView|CPLIDMapping|CPLPlaceholderRecord|CPLPushSessionTracker|CPLNSCoding)
+ __OBJC_$_CLASS_METHODS_CPLContainerRelationChange(CPLClientCacheView|CPLIDMapping|CPLPlaceholderRecord)
+ __OBJC_$_CLASS_METHODS_CPLMemoryChange(CPLIDMapping|CPLNSCoding)
+ __OBJC_$_CLASS_METHODS_CPLPersonChange(DefaultsSupport|CPLPlaceholderRecord|CPLPushSessionTracker|CPLNSCoding)
+ __OBJC_$_CLASS_METHODS_CPLPersonReference(CPLArchiver|CPLNSCoding)
+ __OBJC_$_CLASS_METHODS_CPLRecordChange(CPLArchiver|CPLClientCacheView|CPLIDMapping|CPLPlaceholderRecord|CPLPushSessionTracker|CPLNSCoding|CPLRecordView)
+ __OBJC_$_CLASS_METHODS_CPLResource(CPLArchiver|CPLNSCoding)
+ __OBJC_$_CLASS_METHODS_CPLSocialGroupChange(CPLIDMapping|CPLPlaceholderRecord|CPLNSCoding)
+ __OBJC_$_CLASS_METHODS_CPLSuggestionChange(CPLIDMapping|CPLNSCoding)
+ __OBJC_$_INSTANCE_METHODS_CPLAlbumChange(CPLIDMapping|CPLPlaceholderRecord|CPLPushSessionTracker|CPLNSCoding)
+ __OBJC_$_INSTANCE_METHODS_CPLAssetChange(DefaultsSupport|CPLClientCacheView|CPLIDMapping|CPLPlaceholderRecord|CPLPushSessionTracker|CPLNSCoding)
+ __OBJC_$_INSTANCE_METHODS_CPLCommentChange(CPLPlaceholderRecord|CPLPushSessionTracker)
+ __OBJC_$_INSTANCE_METHODS_CPLContainerRelationChange(CPLClientCacheView|CPLIDMapping|CPLPlaceholderRecord)
+ __OBJC_$_INSTANCE_METHODS_CPLEngineUIObservationCenter(CPLUIRecordObservedSource|CPLUIScopeObservedSource|CPLUISyncActivityObservedSource|CPLUITestObservedSource)
+ __OBJC_$_INSTANCE_METHODS_CPLMemoryChange(CPLIDMapping|CPLNSCoding)
+ __OBJC_$_INSTANCE_METHODS_CPLPersonChange(DefaultsSupport|CPLPlaceholderRecord|CPLPushSessionTracker|CPLNSCoding)
+ __OBJC_$_INSTANCE_METHODS_CPLPersonReference(CPLArchiver|CPLNSCoding)
+ __OBJC_$_INSTANCE_METHODS_CPLRecordChange(CPLArchiver|CPLClientCacheView|CPLIDMapping|CPLPlaceholderRecord|CPLPushSessionTracker|CPLNSCoding|CPLRecordView)
+ __OBJC_$_INSTANCE_METHODS_CPLResource(CPLArchiver|CPLNSCoding)
+ __OBJC_$_INSTANCE_METHODS_CPLSocialGroupChange(CPLIDMapping|CPLPlaceholderRecord|CPLNSCoding)
+ __OBJC_$_INSTANCE_METHODS_CPLSuggestionChange(CPLIDMapping|CPLNSCoding)
+ __OBJC_$_INSTANCE_METHODS_NSKeyedUnarchiver(CPLSafeArchiving|CPLCodingProxy)
+ __OBJC_CLASS_PROTOCOLS_$_CPLAlbumChange(CPLIDMapping|CPLPlaceholderRecord|CPLPushSessionTracker|CPLNSCoding)
+ __OBJC_CLASS_PROTOCOLS_$_CPLEngineUIObservationCenter(CPLUIRecordObservedSource|CPLUIScopeObservedSource|CPLUISyncActivityObservedSource|CPLUITestObservedSource)
+ __OBJC_CLASS_PROTOCOLS_$_CPLPersonChange(DefaultsSupport|CPLPlaceholderRecord|CPLPushSessionTracker|CPLNSCoding)
+ __OBJC_CLASS_PROTOCOLS_$_CPLPersonReference(CPLArchiver|CPLNSCoding)
+ __OBJC_CLASS_PROTOCOLS_$_CPLRecordChange(CPLArchiver|CPLClientCacheView|CPLIDMapping|CPLPlaceholderRecord|CPLPushSessionTracker|CPLNSCoding|CPLRecordView)
+ __OBJC_CLASS_PROTOCOLS_$_CPLResource(CPLArchiver|CPLNSCoding)
+ __OBJC_CLASS_PROTOCOLS_$_CPLSocialGroupChange(CPLIDMapping|CPLPlaceholderRecord|CPLNSCoding)
+ ___57-[CPLStatus containerHasBeenWipedDueToEncryptedDataReset]_block_invoke
+ ___61-[CPLStatus setContainerHasBeenWipedDueToEncryptedDataReset:]_block_invoke
+ ___64-[CPLPushToTransportScopeTask _updateContributors:localChanges:]_block_invoke
+ ___64-[CPLPushToTransportScopeTask _updateContributors:localChanges:]_block_invoke_2
+ ___70-[CPLEngineScheduler noteContainerHasBeenWipedDueToEncryptedDataReset]_block_invoke
+ ___78-[CPLPushToTransportScopeTask _contributorsUpdatesInTransaction:localChanges:]_block_invoke
+ ___82-[CPLUploadPushedChangesTask _setScopeHasChangesToPullFromTransportInTransaction:]_block_invoke
+ ___82-[CPLUploadPushedChangesTask _setScopeHasChangesToPullFromTransportInTransaction:]_block_invoke_2
+ ___block_descriptor_56_e8_32s40bs48bs_e5_v8?0ls40l8s48l8s32l8
+ ___block_descriptor_56_e8_32s40r48r_e5_v8?0ls32l8r40l8r48l8
+ ___block_descriptor_56_e8_32s40s48bs_e35_v16?0"CPLEngineStoreTransaction"8ls32l8s48l8s40l8
+ ___block_descriptor_56_e8_32s40s48r_e35_v16?0"CPLEngineStoreTransaction"8ls32l8r48l8s40l8
+ ___block_descriptor_64_e8_32s40s48bs56r_e5_v8?0lr56l8s32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40r48r56r64r_e35_v16?0"CPLEngineStoreTransaction"8ls32l8r40l8r48l8r56l8r64l8
+ ___block_descriptor_72_e8_32s40s48s56bs64r_e5_v8?0lr64l8s32l8s40l8s48l8s56l8
+ ___block_descriptor_72_e8_32s40s48s56r64r_e35_v16?0"CPLEngineStoreTransaction"8ls32l8s40l8s48l8r56l8r64l8
+ ___block_descriptor_72_e8_32s40s48s56r64r_e9_B16?0^8ls32l8s40l8r56l8s48l8r64l8
+ ___block_descriptor_80_e8_32s40s48r56r64r72r_e35_v16?0"CPLEngineStoreTransaction"8ls32l8s40l8r48l8r56l8r64l8r72l8
+ ___block_descriptor_80_e8_32s40s48r56r64r72r_e5_v8?0ls32l8s40l8r48l8r56l8r64l8r72l8
+ ___block_descriptor_88_e8_32s40s48s56r64r72r80r_e35_v16?0"CPLEngineStoreTransaction"8ls32l8s40l8s48l8r56l8r64l8r72l8r80l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72bs_e5_v8?0ls32l8s72l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72r80r_e5_v8?0ls32l8s40l8s48l8r72l8r80l8s56l8s64l8
- -[CPLEngineLibrary containerHasBeenWiped]
- -[CPLEngineLibrary setContainerHasBeenWiped:]
- -[CPLEngineScheduler _disableSynchronizationBecauseContainerHasBeenWipedLocked]
- -[CPLEngineScheduler noteContainerHasBeenWiped]
- -[CPLNetworkState isSufficentlyDifferentFromNetworkState:]
- -[CPLPushToTransportScopeTask _contributorsUpdatesInTransaction:]
- -[CPLPushToTransportScopeTask _updateContributors:]
- -[CPLReshareScopeTask _bumpIgnoredDatesOfRejectedRecords:]
- -[CPLStatus containerHasBeenWiped]
- -[CPLStatus setContainerHasBeenWiped:]
- -[CPLUploadPushedChangesTask _canUseOverQuotaRule]
- -[CPLUploadPushedChangesTask _checkForRecordExistence]
- -[CPLUploadPushedChangesTask _copyResourceChangeFromChange:toChange:fingerprintScheme:error:]
- -[CPLUploadPushedChangesTask _noteSuccessfulUpdateInTransaction:]
- -[CPLUploadPushedChangesTask _reenqueueExtractedBatchWithRejectedRecords:extractedBatch:error:]
- GCC_except_table1123
- GCC_except_table1206
- GCC_except_table1260
- GCC_except_table1265
- GCC_except_table1311
- GCC_except_table1329
- GCC_except_table1331
- GCC_except_table1505
- GCC_except_table1554
- GCC_except_table1558
- GCC_except_table1560
- GCC_except_table1565
- GCC_except_table1567
- GCC_except_table1575
- GCC_except_table1577
- GCC_except_table1584
- GCC_except_table1587
- GCC_except_table1590
- GCC_except_table1602
- GCC_except_table1684
- GCC_except_table172
- GCC_except_table1772
- GCC_except_table180
- GCC_except_table182
- GCC_except_table19
- GCC_except_table193
- GCC_except_table200
- GCC_except_table2024
- GCC_except_table2032
- GCC_except_table215
- GCC_except_table2258
- GCC_except_table2259
- GCC_except_table2262
- GCC_except_table2269
- GCC_except_table2273
- GCC_except_table2300
- GCC_except_table2317
- GCC_except_table2320
- GCC_except_table240
- GCC_except_table2509
- GCC_except_table256
- GCC_except_table2608
- GCC_except_table262
- GCC_except_table265
- GCC_except_table267
- GCC_except_table2674
- GCC_except_table2682
- GCC_except_table269
- GCC_except_table2723
- GCC_except_table2815
- GCC_except_table2822
- GCC_except_table2975
- GCC_except_table299
- GCC_except_table3064
- GCC_except_table3354
- GCC_except_table3461
- GCC_except_table3472
- GCC_except_table3527
- GCC_except_table3529
- GCC_except_table3642
- GCC_except_table3666
- GCC_except_table3748
- GCC_except_table3752
- GCC_except_table3754
- GCC_except_table3756
- GCC_except_table3760
- GCC_except_table378
- GCC_except_table3921
- GCC_except_table3968
- GCC_except_table4213
- GCC_except_table428
- GCC_except_table4289
- GCC_except_table4293
- GCC_except_table4295
- GCC_except_table4304
- GCC_except_table4509
- GCC_except_table4523
- GCC_except_table4681
- GCC_except_table4711
- GCC_except_table4742
- GCC_except_table4760
- GCC_except_table4767
- GCC_except_table4775
- GCC_except_table4777
- GCC_except_table4791
- GCC_except_table4793
- GCC_except_table4796
- GCC_except_table512
- GCC_except_table516
- GCC_except_table5170
- GCC_except_table5204
- GCC_except_table5206
- GCC_except_table5232
- GCC_except_table532
- GCC_except_table5366
- GCC_except_table5376
- GCC_except_table5433
- GCC_except_table5436
- GCC_except_table554
- GCC_except_table5622
- GCC_except_table571
- GCC_except_table5712
- GCC_except_table5716
- GCC_except_table572
- GCC_except_table5722
- GCC_except_table5729
- GCC_except_table5745
- GCC_except_table5751
- GCC_except_table5797
- GCC_except_table58
- GCC_except_table5803
- GCC_except_table5807
- GCC_except_table582
- GCC_except_table5833
- GCC_except_table5838
- GCC_except_table5840
- GCC_except_table5842
- GCC_except_table5844
- GCC_except_table5846
- GCC_except_table5848
- GCC_except_table5850
- GCC_except_table5853
- GCC_except_table5858
- GCC_except_table5860
- GCC_except_table5862
- GCC_except_table5863
- GCC_except_table5865
- GCC_except_table5910
- GCC_except_table5912
- GCC_except_table5914
- GCC_except_table5926
- GCC_except_table600
- GCC_except_table6076
- GCC_except_table6118
- GCC_except_table6128
- GCC_except_table6129
- GCC_except_table613
- GCC_except_table6188
- GCC_except_table6191
- GCC_except_table6276
- GCC_except_table6278
- GCC_except_table6294
- GCC_except_table6317
- GCC_except_table6333
- GCC_except_table6335
- GCC_except_table6495
- GCC_except_table6523
- GCC_except_table6566
- GCC_except_table6586
- GCC_except_table6612
- GCC_except_table6623
- GCC_except_table6644
- GCC_except_table6664
- GCC_except_table6668
- GCC_except_table6694
- GCC_except_table6726
- GCC_except_table6766
- GCC_except_table6831
- GCC_except_table6857
- GCC_except_table6861
- GCC_except_table6870
- GCC_except_table6888
- GCC_except_table6901
- GCC_except_table6906
- GCC_except_table6914
- GCC_except_table6915
- GCC_except_table6929
- GCC_except_table6984
- GCC_except_table7123
- GCC_except_table7126
- GCC_except_table723
- GCC_except_table7253
- GCC_except_table7255
- GCC_except_table7257
- GCC_except_table7261
- GCC_except_table7264
- GCC_except_table729
- GCC_except_table764
- GCC_except_table7641
- GCC_except_table768
- GCC_except_table7683
- GCC_except_table7687
- GCC_except_table7689
- GCC_except_table7704
- GCC_except_table771
- GCC_except_table7710
- GCC_except_table7718
- GCC_except_table7724
- GCC_except_table7728
- GCC_except_table7736
- GCC_except_table7739
- GCC_except_table7759
- GCC_except_table776
- GCC_except_table7766
- GCC_except_table778
- GCC_except_table7789
- GCC_except_table782
- GCC_except_table7824
- GCC_except_table784
- GCC_except_table7855
- GCC_except_table7886
- GCC_except_table7924
- GCC_except_table793
- GCC_except_table795
- GCC_except_table797
- GCC_except_table7975
- GCC_except_table799
- GCC_except_table801
- GCC_except_table803
- GCC_except_table805
- GCC_except_table807
- GCC_except_table809
- GCC_except_table811
- GCC_except_table8119
- GCC_except_table813
- GCC_except_table815
- GCC_except_table8175
- GCC_except_table823
- GCC_except_table825
- GCC_except_table827
- GCC_except_table829
- GCC_except_table831
- GCC_except_table8332
- GCC_except_table8334
- GCC_except_table8364
- GCC_except_table8373
- GCC_except_table8378
- GCC_except_table8394
- GCC_except_table8408
- GCC_except_table8418
- GCC_except_table842
- GCC_except_table8423
- GCC_except_table844
- GCC_except_table846
- GCC_except_table848
- GCC_except_table850
- GCC_except_table8507
- GCC_except_table852
- GCC_except_table854
- GCC_except_table856
- GCC_except_table858
- GCC_except_table8594
- GCC_except_table860
- GCC_except_table862
- GCC_except_table8653
- GCC_except_table8731
- GCC_except_table8746
- GCC_except_table8768
- GCC_except_table8774
- GCC_except_table8793
- GCC_except_table8803
- GCC_except_table882
- GCC_except_table8845
- GCC_except_table8848
- GCC_except_table8852
- GCC_except_table8856
- GCC_except_table888
- GCC_except_table8936
- GCC_except_table897
- GCC_except_table906
- GCC_except_table918
- _OBJC_IVAR_$_CPLUploadPushedChangesTask._hasPushedSomeChanges
- __OBJC_$_CATEGORY_INSTANCE_METHODS_NSKeyedUnarchiver_$_CPLCodingProxy
- __OBJC_$_CATEGORY_NSKeyedUnarchiver_$_CPLCodingProxy
- __OBJC_$_CLASS_METHODS_CPLAlbumChange(CPLNSCoding|CPLIDMapping|CPLPushSessionTracker|CPLPlaceholderRecord)
- __OBJC_$_CLASS_METHODS_CPLAssetChange(CPLNSCoding|CPLIDMapping|CPLClientCacheView|CPLPushSessionTracker|DefaultsSupport|CPLPlaceholderRecord)
- __OBJC_$_CLASS_METHODS_CPLContainerRelationChange(CPLIDMapping|CPLClientCacheView|CPLPlaceholderRecord)
- __OBJC_$_CLASS_METHODS_CPLMemoryChange(CPLNSCoding|CPLIDMapping)
- __OBJC_$_CLASS_METHODS_CPLPersonChange(CPLNSCoding|DefaultsSupport|CPLPushSessionTracker|CPLPlaceholderRecord)
- __OBJC_$_CLASS_METHODS_CPLPersonReference(CPLNSCoding|CPLArchiver)
- __OBJC_$_CLASS_METHODS_CPLRecordChange(CPLNSCoding|CPLArchiver|CPLIDMapping|CPLClientCacheView|CPLRecordView|CPLPushSessionTracker|CPLPlaceholderRecord)
- __OBJC_$_CLASS_METHODS_CPLResource(CPLNSCoding|CPLArchiver)
- __OBJC_$_CLASS_METHODS_CPLSocialGroupChange(CPLNSCoding|CPLIDMapping|CPLPlaceholderRecord)
- __OBJC_$_CLASS_METHODS_CPLSuggestionChange(CPLNSCoding|CPLIDMapping)
- __OBJC_$_CLASS_METHODS_NSKeyedUnarchiver(CPLCodingProxy|CPLSafeArchiving)
- __OBJC_$_INSTANCE_METHODS_CPLAlbumChange(CPLNSCoding|CPLIDMapping|CPLPushSessionTracker|CPLPlaceholderRecord)
- __OBJC_$_INSTANCE_METHODS_CPLAssetChange(CPLNSCoding|CPLIDMapping|CPLClientCacheView|CPLPushSessionTracker|DefaultsSupport|CPLPlaceholderRecord)
- __OBJC_$_INSTANCE_METHODS_CPLCommentChange(CPLPushSessionTracker|CPLPlaceholderRecord)
- __OBJC_$_INSTANCE_METHODS_CPLContainerRelationChange(CPLIDMapping|CPLClientCacheView|CPLPlaceholderRecord)
- __OBJC_$_INSTANCE_METHODS_CPLEngineUIObservationCenter(CPLUIScopeObservedSource|CPLUITestObservedSource|CPLUIRecordObservedSource|CPLUISyncActivityObservedSource)
- __OBJC_$_INSTANCE_METHODS_CPLMemoryChange(CPLNSCoding|CPLIDMapping)
- __OBJC_$_INSTANCE_METHODS_CPLPersonChange(CPLNSCoding|DefaultsSupport|CPLPushSessionTracker|CPLPlaceholderRecord)
- __OBJC_$_INSTANCE_METHODS_CPLPersonReference(CPLNSCoding|CPLArchiver)
- __OBJC_$_INSTANCE_METHODS_CPLRecordChange(CPLNSCoding|CPLArchiver|CPLIDMapping|CPLClientCacheView|CPLRecordView|CPLPushSessionTracker|CPLPlaceholderRecord)
- __OBJC_$_INSTANCE_METHODS_CPLResource(CPLNSCoding|CPLArchiver)
- __OBJC_$_INSTANCE_METHODS_CPLSocialGroupChange(CPLNSCoding|CPLIDMapping|CPLPlaceholderRecord)
- __OBJC_$_INSTANCE_METHODS_CPLSuggestionChange(CPLNSCoding|CPLIDMapping)
- __OBJC_CLASS_PROTOCOLS_$_CPLAlbumChange(CPLNSCoding|CPLIDMapping|CPLPushSessionTracker|CPLPlaceholderRecord)
- __OBJC_CLASS_PROTOCOLS_$_CPLEngineUIObservationCenter(CPLUIScopeObservedSource|CPLUITestObservedSource|CPLUIRecordObservedSource|CPLUISyncActivityObservedSource)
- __OBJC_CLASS_PROTOCOLS_$_CPLPersonChange(CPLNSCoding|DefaultsSupport|CPLPushSessionTracker|CPLPlaceholderRecord)
- __OBJC_CLASS_PROTOCOLS_$_CPLPersonReference(CPLNSCoding|CPLArchiver)
- __OBJC_CLASS_PROTOCOLS_$_CPLRecordChange(CPLNSCoding|CPLArchiver|CPLIDMapping|CPLClientCacheView|CPLRecordView|CPLPushSessionTracker|CPLPlaceholderRecord)
- __OBJC_CLASS_PROTOCOLS_$_CPLResource(CPLNSCoding|CPLArchiver)
- __OBJC_CLASS_PROTOCOLS_$_CPLSocialGroupChange(CPLNSCoding|CPLIDMapping|CPLPlaceholderRecord)
- ___34-[CPLStatus containerHasBeenWiped]_block_invoke
- ___38-[CPLStatus setContainerHasBeenWiped:]_block_invoke
- ___47-[CPLEngineScheduler noteContainerHasBeenWiped]_block_invoke
- ___51-[CPLPushToTransportScopeTask _updateContributors:]_block_invoke
- ___51-[CPLPushToTransportScopeTask _updateContributors:]_block_invoke_2
- ___65-[CPLPushToTransportScopeTask _contributorsUpdatesInTransaction:]_block_invoke
- ___93-[CPLUploadPushedChangesTask _copyResourceChangeFromChange:toChange:fingerprintScheme:error:]_block_invoke
- ___block_descriptor_56_e8_32s40bs48bs_e5_v8?0ls40l8s32l8s48l8
- ___block_descriptor_56_e8_32s40r48r_e5_v8?0lr40l8s32l8r48l8
- ___block_descriptor_56_e8_32s40s48bs_e35_v16?0"CPLEngineStoreTransaction"8ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s48r_e35_v16?0"CPLEngineStoreTransaction"8ls32l8s40l8r48l8
- ___block_descriptor_64_e8_32s40r48r56r_e35_v16?0"CPLEngineStoreTransaction"8ls32l8r40l8r48l8r56l8
- ___block_descriptor_64_e8_32s40s48bs56r_e5_v8?0ls32l8r56l8s40l8s48l8
- ___block_descriptor_72_e8_32s40s48r56r64r_e35_v16?0"CPLEngineStoreTransaction"8ls32l8s40l8r48l8r56l8r64l8
- ___block_descriptor_72_e8_32s40s48s56bs64r_e5_v8?0lr64l8s32l8s56l8s40l8s48l8
- ___block_descriptor_72_e8_32s40s48s56r64r_e35_v16?0"CPLEngineStoreTransaction"8ls32l8s40l8r56l8s48l8r64l8
- ___block_descriptor_72_e8_32s40s48s56r64r_e64_B48?0"CPLRecordChange"8"CPLRecordChange"16"NSString"24:32:40lr56l8s32l8r64l8s40l8s48l8
- ___block_descriptor_72_e8_32s40s48s56r64r_e9_B16?0^8ls32l8s40l8s48l8r56l8r64l8
- ___block_descriptor_80_e8_32s40s48s56r64r72r_e35_v16?0"CPLEngineStoreTransaction"8ls32l8s40l8s48l8r56l8r64l8r72l8
- ___block_descriptor_88_e8_32s40s48s56s64s72bs_e5_v8?0ls32l8s40l8s72l8s48l8s56l8s64l8
- ___block_descriptor_88_e8_32s40s48s56s64s72r80r_e5_v8?0lr72l8s32l8s40l8s48l8s56l8s64l8r80l8
- __os_feature_enabled_impl
CStrings:
+ " - expiringState: %@, expiryDate: %@, viewingMode: %@, keyAsset: %@, thumbnailImageDataLength: %lu"
+ " - expiringState: %@, viewingMode: %@, keyAsset: %@, thumbnailImageDataLength: %lu"
+ "All eligible ignored records have been processed"
+ "CloudPhotoLibrary-930.0.120"
+ "Failed to reshare %lu records because the scope is over %@. Will still continue synchronizing: %@"
+ "Ignoring contributors update %@"
+ "Notified that network state did change but last session did not fail because of network"
+ "album"
+ "container has been wiped due to encrypted data reset"
+ "containerHasBeenWipedDueToEncryptedDataReset"
+ "lastUserEditedDate"
+ "lued"
+ "photos"
+ "photos.icloud.com"
+ "photos_links"
+ "photos_sharedcollections"
+ "photos_sharing"
+ "shared"
+ "shared_library"
+ "⬆️"
+ "⬇️"
- " - expiringState: %@, expiryDate: %@, viewingMode: %@"
- " - expiringState: %@, viewingMode: %@"
- "All eligible ignored records have been process"
- "CloudPhotoLibrary-912.0.235"
- "Photos"
- "SharedCollections"
- "container has been wiped"
- "containerHasBeenWiped"
```
