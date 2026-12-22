## CoreUtils

> `/System/Library/PrivateFrameworks/CoreUtils.framework/CoreUtils`

```diff

-900.58.0.0.0
-  __TEXT.__text: 0x117568
-  __TEXT.__objc_methlist: 0xa040
-  __TEXT.__cstring: 0x1d6f7
-  __TEXT.__const: 0x229c
-  __TEXT.__gcc_except_tab: 0x1ba0
-  __TEXT.__oslogstring: 0x49b7
-  __TEXT.__unwind_info: 0x39d8
+930.2.0.0.0
+  __TEXT.__text: 0x119b9c
+  __TEXT.__objc_methlist: 0xa168
+  __TEXT.__cstring: 0x1db1a
+  __TEXT.__const: 0x22ac
+  __TEXT.__gcc_except_tab: 0x1be0
+  __TEXT.__oslogstring: 0x4ac2
+  __TEXT.__unwind_info: 0x3a88
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x29c0
+  __DATA_CONST.__const: 0x2a80
   __DATA_CONST.__objc_classlist: 0x350
   __DATA_CONST.__objc_catlist: 0x48
   __DATA_CONST.__objc_protolist: 0x158
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5120
+  __DATA_CONST.__objc_selrefs: 0x5208
   __DATA_CONST.__objc_protorefs: 0x20
   __DATA_CONST.__objc_superrefs: 0x240
   __DATA_CONST.__objc_arraydata: 0x8
-  __DATA_CONST.__got: 0x6c0
-  __AUTH_CONST.__const: 0x2828
-  __AUTH_CONST.__cfstring: 0x4540
-  __AUTH_CONST.__objc_const: 0x13c40
+  __DATA_CONST.__got: 0x6c8
+  __AUTH_CONST.__const: 0x28a8
+  __AUTH_CONST.__cfstring: 0x45c0
+  __AUTH_CONST.__objc_const: 0x13d20
   __AUTH_CONST.__objc_intobj: 0x258
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0x1858
+  __AUTH_CONST.__auth_got: 0x1870
   __AUTH.__objc_data: 0x2030
   __AUTH.__data: 0xa00
-  __DATA.__objc_ivar: 0x1510
+  __DATA.__objc_ivar: 0x151c
   __DATA.__data: 0x2f50
-  __DATA.__bss: 0x13f8
+  __DATA.__bss: 0x1420
   __DATA.__common: 0x2a
   __DATA_DIRTY.__objc_data: 0xf0
   __DATA_DIRTY.__data: 0x88

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  UUID: 364444CA-D8B8-3A37-98B3-3B012AB1A517
-  Functions: 5789
-  Symbols:   10202
-  CStrings:  4852
+  UUID: 342FB8D5-FE4B-3034-93E3-3C1B4BB25D84
+  Functions: 5836
+  Symbols:   10262
+  CStrings:  4889
 
Symbols:
+ +[CUFile deletePath:dispatchQueue:completionHandler:]
+ +[CUFile deletePath:error:]
+ +[CUFile renameWithOldPath:newPath:dispatchQueue:completionHandler:]
+ +[CUFile renameWithOldPath:newPath:error:]
+ +[CUFile validatedFilename:error:]
+ +[CUOPACK encodeObjectAsDispatchData:flags:error:]
+ -[CUHomeKitManager homeManagerDidUpdateCurrentHome:]
+ -[CUHomeKitManager homeManagerDidUpdatePrimaryHome:]
+ -[CUNANDataSession _scheduleWFAStopTimeout]
+ -[CUNANDataSession _scheduleWFAStop]
+ -[CUPairingSession appInfoPostAuth]
+ -[CUPairingSession setAppInfoPostAuth:]
+ -[CUSystemMonitor systemNameSync]
+ -[CUUserNotificationSession _addRequestWithResultBlock:error:]
+ -[CUUserNotificationSession mockPostCount]
+ -[CUUserNotificationSession repost]
+ GCC_except_table1032
+ GCC_except_table1351
+ GCC_except_table1386
+ GCC_except_table1391
+ GCC_except_table1392
+ GCC_except_table1395
+ GCC_except_table1442
+ GCC_except_table1443
+ GCC_except_table1474
+ GCC_except_table1477
+ GCC_except_table1483
+ GCC_except_table1488
+ GCC_except_table1491
+ GCC_except_table1539
+ GCC_except_table1540
+ GCC_except_table2293
+ GCC_except_table2294
+ GCC_except_table2317
+ GCC_except_table2362
+ GCC_except_table2446
+ GCC_except_table2470
+ GCC_except_table2507
+ GCC_except_table2511
+ GCC_except_table2578
+ GCC_except_table2579
+ GCC_except_table2581
+ GCC_except_table2582
+ GCC_except_table2584
+ GCC_except_table2589
+ GCC_except_table2593
+ GCC_except_table2596
+ GCC_except_table2599
+ GCC_except_table2602
+ GCC_except_table2609
+ GCC_except_table2612
+ GCC_except_table2626
+ GCC_except_table2687
+ GCC_except_table3021
+ GCC_except_table3022
+ GCC_except_table3110
+ GCC_except_table3132
+ GCC_except_table3166
+ GCC_except_table3170
+ GCC_except_table3217
+ GCC_except_table3218
+ GCC_except_table3220
+ GCC_except_table3242
+ GCC_except_table3250
+ GCC_except_table3255
+ GCC_except_table3261
+ GCC_except_table3534
+ GCC_except_table3590
+ GCC_except_table3964
+ GCC_except_table4012
+ GCC_except_table4284
+ GCC_except_table4342
+ GCC_except_table4349
+ GCC_except_table4357
+ GCC_except_table4472
+ GCC_except_table4499
+ GCC_except_table4500
+ GCC_except_table4562
+ GCC_except_table4566
+ GCC_except_table4568
+ GCC_except_table4570
+ GCC_except_table4593
+ GCC_except_table4668
+ GCC_except_table4684
+ GCC_except_table4703
+ GCC_except_table4717
+ GCC_except_table4726
+ GCC_except_table4728
+ GCC_except_table4729
+ GCC_except_table4732
+ GCC_except_table4733
+ GCC_except_table4734
+ GCC_except_table4735
+ GCC_except_table4736
+ GCC_except_table4737
+ GCC_except_table4738
+ GCC_except_table4740
+ GCC_except_table4741
+ GCC_except_table4742
+ GCC_except_table4743
+ GCC_except_table4744
+ GCC_except_table4745
+ GCC_except_table4746
+ GCC_except_table4747
+ GCC_except_table4748
+ GCC_except_table4749
+ GCC_except_table4750
+ GCC_except_table4751
+ GCC_except_table4752
+ GCC_except_table4754
+ GCC_except_table4755
+ GCC_except_table4756
+ GCC_except_table4758
+ GCC_except_table5306
+ GCC_except_table5319
+ GCC_except_table5388
+ GCC_except_table5392
+ GCC_except_table5397
+ GCC_except_table5418
+ GCC_except_table5429
+ GCC_except_table5678
+ GCC_except_table5679
+ GCC_except_table5692
+ GCC_except_table704
+ GCC_except_table811
+ GCC_except_table826
+ GCC_except_table828
+ GCC_except_table831
+ _CFDataSetLength
+ _OBJC_IVAR_$_CUHomeKitManager._bestUserID
+ _OBJC_IVAR_$_CUPairingSession._appInfoPostAuth
+ _OBJC_IVAR_$_CUUserNotificationSession._mockPostCount
+ _OPACKEncoderCreateDispatchData
+ __BonjourAdvertiserApplyString
+ __GlobalInitialize
+ __OPACKEncodeRoot
+ __OPACKEncoderDispatchDataCallback
+ __OPACKEncoderDispatchDataFlushScratch
+ __PairingResetThrottleBucket
+ __PairingSessionFindPeerKeychain
+ __PairingSessionLimitPeerInfo
+ __PairingThrottleDelayLocked
+ __SetupServerSetupCodeVerified
+ ___35-[CUUserNotificationSession repost]_block_invoke
+ ___35-[CUUserNotificationSession repost]_block_invoke_2
+ ___35-[CUUserNotificationSession repost]_block_invoke_3
+ ___36-[CUNANDataSession _scheduleWFAStop]_block_invoke
+ ___52-[CUHomeKitManager homeManagerDidUpdateCurrentHome:]_block_invoke
+ ___52-[CUHomeKitManager homeManagerDidUpdatePrimaryHome:]_block_invoke
+ ___53+[CUFile deletePath:dispatchQueue:completionHandler:]_block_invoke
+ ___62-[CUUserNotificationSession _addRequestWithResultBlock:error:]_block_invoke
+ ___68+[CUFile renameWithOldPath:newPath:dispatchQueue:completionHandler:]_block_invoke
+ ___BonjourAdvertiserSetDomain_block_invoke
+ ___BonjourAdvertiserSetFlags_block_invoke
+ ___BonjourAdvertiserSetInterfaceIndex_block_invoke
+ ___BonjourAdvertiserSetInterfaceName_block_invoke
+ ___BonjourAdvertiserSetName_block_invoke
+ ___BonjourAdvertiserSetP2P_block_invoke
+ ___BonjourAdvertiserSetPort_block_invoke
+ ___BonjourAdvertiserSetServiceType_block_invoke
+ ___BonjourAdvertiserSetTXTRecord_block_invoke
+ ___BonjourAdvertiserSetTrafficFlags_block_invoke
+ ____BonjourAdvertiserApplyString_block_invoke
+ ____OPACKEncoderDispatchDataCallback_block_invoke
+ ___block_descriptor_32_e142_v24?0^{BonjourAdvertiserPrivate={__CFRuntimeBase=QAQ}^{LogCategory}^{_DNSServiceRef_t}I^{__CFData}?^{__CFString}qIQC*QI[17c]*Ci**SCI}8*16l
+ ___block_descriptor_41_e5_v8?0l
+ ___block_descriptor_48_e8_32s40bs_e17_v16?0"NSError"8ls40l8s32l8
+ ___block_descriptor_56_e5_v8?0l
+ ___block_descriptor_57_e8_32b_e5_v8?0ls32l8
+ __dispatch_data_empty
+ _dispatch_data_create
+ _dispatch_data_create_concat
+ _gGlobalInitOnce
+ _gPairingThrottle
- GCC_except_table1020
- GCC_except_table1339
- GCC_except_table1374
- GCC_except_table1379
- GCC_except_table1380
- GCC_except_table1383
- GCC_except_table1430
- GCC_except_table1431
- GCC_except_table1462
- GCC_except_table1465
- GCC_except_table1471
- GCC_except_table1476
- GCC_except_table1479
- GCC_except_table1527
- GCC_except_table1528
- GCC_except_table2267
- GCC_except_table2268
- GCC_except_table2291
- GCC_except_table2336
- GCC_except_table2420
- GCC_except_table2444
- GCC_except_table2481
- GCC_except_table2485
- GCC_except_table2552
- GCC_except_table2553
- GCC_except_table2555
- GCC_except_table2556
- GCC_except_table2558
- GCC_except_table2563
- GCC_except_table2567
- GCC_except_table2570
- GCC_except_table2573
- GCC_except_table2576
- GCC_except_table2583
- GCC_except_table2586
- GCC_except_table2600
- GCC_except_table2661
- GCC_except_table2993
- GCC_except_table2994
- GCC_except_table3082
- GCC_except_table3104
- GCC_except_table3138
- GCC_except_table3142
- GCC_except_table3186
- GCC_except_table3189
- GCC_except_table3190
- GCC_except_table3192
- GCC_except_table3222
- GCC_except_table3227
- GCC_except_table3233
- GCC_except_table3506
- GCC_except_table3562
- GCC_except_table3935
- GCC_except_table3983
- GCC_except_table4248
- GCC_except_table4306
- GCC_except_table4313
- GCC_except_table4321
- GCC_except_table4436
- GCC_except_table4463
- GCC_except_table4464
- GCC_except_table4526
- GCC_except_table4530
- GCC_except_table4532
- GCC_except_table4534
- GCC_except_table4557
- GCC_except_table4631
- GCC_except_table4632
- GCC_except_table4633
- GCC_except_table4634
- GCC_except_table4636
- GCC_except_table4638
- GCC_except_table4640
- GCC_except_table4642
- GCC_except_table4646
- GCC_except_table4648
- GCC_except_table4660
- GCC_except_table4673
- GCC_except_table4677
- GCC_except_table4679
- GCC_except_table4681
- GCC_except_table4683
- GCC_except_table4690
- GCC_except_table4692
- GCC_except_table4693
- GCC_except_table4697
- GCC_except_table4698
- GCC_except_table4699
- GCC_except_table4700
- GCC_except_table4701
- GCC_except_table4702
- GCC_except_table4704
- GCC_except_table4707
- GCC_except_table4711
- GCC_except_table4716
- GCC_except_table4720
- GCC_except_table4722
- GCC_except_table5346
- GCC_except_table5350
- GCC_except_table5355
- GCC_except_table5373
- GCC_except_table5382
- GCC_except_table5631
- GCC_except_table5632
- GCC_except_table5645
- GCC_except_table692
- GCC_except_table799
- GCC_except_table814
- GCC_except_table816
- GCC_except_table819
- __GlobalEnsureInitialized
- _gPairingThrottleCounter
- _gPairingThrottleNextTicks
- _gPairingTries
CStrings:
+ "### Clear TXT record failed: %#m\n"
+ "### Limit excessive MAC addresses: count=%d, max=%d"
+ "### Limit excessive MAC addresses: peer=%@, count=%d, max=%d"
+ "### Reject key change for existing peer: %.*s"
+ "### Reject key change for existing peer: %@"
+ "### Repost failed: %{error}\n"
+ "### WFA DataSession stop timeout: %d seconds, id=%@"
+ "%.1H\n"
+ "%s%{text}%s"
+ "%{text}%s"
+ "-[CUHomeKitManager homeManagerDidUpdateCurrentHome:]_block_invoke"
+ "-[CUHomeKitManager homeManagerDidUpdatePrimaryHome:]_block_invoke"
+ "-[CUUserNotificationSession _addRequestWithResultBlock:error:]"
+ "-[CUUserNotificationSession repost]_block_invoke"
+ "-[CUUserNotificationSession repost]_block_invoke_3"
+ ".."
+ "<< BINARY DATA >>\n"
+ "Bad new path"
+ "Bad old path"
+ "Best user changed: %@ -> %@"
+ "Empty filename: %@"
+ "Evicting stale TXT record for %s.%s%s%%%u: %#{txt}"
+ "Failed"
+ "HomeAccessory"
+ "HomeManagerDidUpdateCurrentHome"
+ "HomeManagerDidUpdatePrimaryHome"
+ "OSStatus PairingSessionSavePeer(PairingSessionRef, const void *, size_t, const uint8_t *)"
+ "Remove failed: path=%@"
+ "Rename failed: %@ -> %@"
+ "Replacing key for existing peer: %@"
+ "Repost ignored: %s\n"
+ "Repost: %@\n"
+ "Reposted: %@, %{error}\n"
+ "Succeeded"
+ "Unsafe filename: %@"
+ "[%llu] MeDevice unchanged: fml=<%@>, ids=<%@>, name='%@', isThisDevice=%s"
+ "appInfoPostAuth"
+ "macAddrs"
+ "v24@?0^{BonjourAdvertiserPrivate={__CFRuntimeBase=QAQ}^{LogCategory}@^{_DNSServiceRef_t}I^{__CFData}@?^{__CFString}q@I@QC*QI[17c]*Ci**SCI}8*16"
+ "void _PairingSessionLimitPeerInfo(PairingSessionRef)"
- "%s%{text}%{text}%s"
- "%s%{text}<< BINARY DATA >>\n%.1H\n"
- "-[CUUserNotificationSession _runRequestAddStart:]"
```
