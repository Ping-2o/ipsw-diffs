## NetworkExtension

> `/System/Library/Frameworks/NetworkExtension.framework/NetworkExtension`

```diff

-2365.40.3.0.2
-  __TEXT.__text: 0x2126d8
-  __TEXT.__objc_methlist: 0xf578
-  __TEXT.__const: 0x36b4
+2365.60.13.0.1
+  __TEXT.__text: 0x213a34
+  __TEXT.__objc_methlist: 0xf5a8
+  __TEXT.__const: 0x36c4
   __TEXT.__swift5_typeref: 0xdf0
   __TEXT.__swift5_capture: 0x1038
   __TEXT.__constg_swiftt: 0xc7c

   __TEXT.__swift_as_cont: 0x1f4
   __TEXT.__swift5_fieldmd: 0x680
   __TEXT.__swift5_protos: 0x14
-  __TEXT.__cstring: 0x197c9
-  __TEXT.__oslogstring: 0x24eff
+  __TEXT.__cstring: 0x19822
+  __TEXT.__oslogstring: 0x2512c
   __TEXT.__gcc_except_tab: 0x5008
-  __TEXT.__unwind_info: 0x5718
+  __TEXT.__unwind_info: 0x5738
   __TEXT.__eh_frame: 0x2bc8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x268
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x53e8
+  __DATA_CONST.__objc_selrefs: 0x5408
   __DATA_CONST.__objc_protorefs: 0x158
   __DATA_CONST.__objc_superrefs: 0x728
   __DATA_CONST.__objc_arraydata: 0x138
   __DATA_CONST.__got: 0x17f8
   __AUTH_CONST.__const: 0x4aa0
-  __AUTH_CONST.__cfstring: 0x19480
-  __AUTH_CONST.__objc_const: 0x23450
+  __AUTH_CONST.__cfstring: 0x194e0
+  __AUTH_CONST.__objc_const: 0x23490
   __AUTH_CONST.__objc_intobj: 0x3d8
   __AUTH_CONST.__objc_arrayobj: 0x168
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__auth_got: 0x24b8
-  __DATA.__objc_ivar: 0x1c50
+  __DATA.__objc_ivar: 0x1c58
   __DATA.__data: 0x640
   __DATA.__bss: 0x1680
   __DATA.__common: 0x190

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 8335
-  Symbols:   14432
-  CStrings:  7247
+  Functions: 8345
+  Symbols:   14442
+  CStrings:  7260
 
Symbols:
+ +[NEPolicyResult scopeSocketToInterfaceNameWithFlags:flags:]
+ +[NEPolicyResult tunnelIPToInterfaceNameWithFlags:secondaryResultType:flags:]
+ -[NEAppRule setMatchSigningIdentifier:]
+ -[NEIKEv2Packet hasValidIKESAInitHeader]
+ -[NEIKEv2Session rejectRequestBeforeIKEAuth:]
+ -[NEPathController updateAppRulesForUID:]
+ -[NEPolicyResult appendInterfaceNameAndResultFlagsToData:]
+ GCC_except_table1002
+ GCC_except_table1007
+ GCC_except_table1056
+ GCC_except_table1145
+ GCC_except_table1205
+ GCC_except_table1212
+ GCC_except_table1381
+ GCC_except_table1392
+ GCC_except_table1398
+ GCC_except_table1404
+ GCC_except_table1417
+ GCC_except_table1429
+ GCC_except_table1555
+ GCC_except_table1681
+ GCC_except_table1686
+ GCC_except_table1689
+ GCC_except_table1750
+ GCC_except_table1755
+ GCC_except_table1759
+ GCC_except_table1762
+ GCC_except_table1769
+ GCC_except_table1776
+ GCC_except_table1801
+ GCC_except_table1827
+ GCC_except_table2041
+ GCC_except_table279
+ GCC_except_table2954
+ GCC_except_table3200
+ GCC_except_table3205
+ GCC_except_table3214
+ GCC_except_table3229
+ GCC_except_table3230
+ GCC_except_table3231
+ GCC_except_table3246
+ GCC_except_table3260
+ GCC_except_table3261
+ GCC_except_table3303
+ GCC_except_table3307
+ GCC_except_table3353
+ GCC_except_table3404
+ GCC_except_table3464
+ GCC_except_table3483
+ GCC_except_table3492
+ GCC_except_table3494
+ GCC_except_table3517
+ GCC_except_table3518
+ GCC_except_table3519
+ GCC_except_table3529
+ GCC_except_table3543
+ GCC_except_table3582
+ GCC_except_table3588
+ GCC_except_table3590
+ GCC_except_table3625
+ GCC_except_table3627
+ GCC_except_table3628
+ GCC_except_table3717
+ GCC_except_table3745
+ GCC_except_table3988
+ GCC_except_table3996
+ GCC_except_table3997
+ GCC_except_table3998
+ GCC_except_table4000
+ GCC_except_table409
+ GCC_except_table4092
+ GCC_except_table411
+ GCC_except_table4259
+ GCC_except_table4270
+ GCC_except_table4276
+ GCC_except_table4295
+ GCC_except_table4296
+ GCC_except_table4297
+ GCC_except_table4299
+ GCC_except_table4308
+ GCC_except_table4309
+ GCC_except_table4315
+ GCC_except_table4322
+ GCC_except_table4323
+ GCC_except_table4395
+ GCC_except_table4396
+ GCC_except_table4404
+ GCC_except_table4501
+ GCC_except_table4503
+ GCC_except_table4504
+ GCC_except_table4505
+ GCC_except_table4507
+ GCC_except_table4604
+ GCC_except_table477
+ GCC_except_table4786
+ GCC_except_table4791
+ GCC_except_table4798
+ GCC_except_table4829
+ GCC_except_table4839
+ GCC_except_table4843
+ GCC_except_table4855
+ GCC_except_table4875
+ GCC_except_table4883
+ GCC_except_table4885
+ GCC_except_table4978
+ GCC_except_table5050
+ GCC_except_table5070
+ GCC_except_table5074
+ GCC_except_table5087
+ GCC_except_table5186
+ GCC_except_table5191
+ GCC_except_table5232
+ GCC_except_table5278
+ GCC_except_table5280
+ GCC_except_table5346
+ GCC_except_table5349
+ GCC_except_table5385
+ GCC_except_table5405
+ GCC_except_table5407
+ GCC_except_table5409
+ GCC_except_table5417
+ GCC_except_table5457
+ GCC_except_table5458
+ GCC_except_table5460
+ GCC_except_table5462
+ GCC_except_table5465
+ GCC_except_table5509
+ GCC_except_table5531
+ GCC_except_table5534
+ GCC_except_table5629
+ GCC_except_table5960
+ GCC_except_table5999
+ GCC_except_table6000
+ GCC_except_table6003
+ GCC_except_table6068
+ GCC_except_table6075
+ GCC_except_table6083
+ GCC_except_table6086
+ GCC_except_table6096
+ GCC_except_table6111
+ GCC_except_table6115
+ GCC_except_table6116
+ GCC_except_table6117
+ GCC_except_table6118
+ GCC_except_table6122
+ GCC_except_table6123
+ GCC_except_table6139
+ GCC_except_table6142
+ GCC_except_table6146
+ GCC_except_table6224
+ GCC_except_table6225
+ GCC_except_table6369
+ GCC_except_table6370
+ GCC_except_table6371
+ GCC_except_table6372
+ GCC_except_table6373
+ GCC_except_table6374
+ GCC_except_table6375
+ GCC_except_table6376
+ GCC_except_table6386
+ GCC_except_table6391
+ GCC_except_table6392
+ GCC_except_table6393
+ GCC_except_table6398
+ GCC_except_table6424
+ GCC_except_table6503
+ GCC_except_table6504
+ GCC_except_table6505
+ GCC_except_table6506
+ GCC_except_table653
+ GCC_except_table659
+ GCC_except_table665
+ GCC_except_table672
+ GCC_except_table680
+ GCC_except_table777
+ GCC_except_table844
+ GCC_except_table849
+ GCC_except_table898
+ GCC_except_table903
+ GCC_except_table921
+ GCC_except_table930
+ GCC_except_table958
+ _NEIPSecIKENotifyCodeForError
+ _OBJC_IVAR_$_NEIKEv2IKESA._ikeAuthCompleted
+ _OBJC_IVAR_$_NEPolicyResult._resultFlags
+ ___block_descriptor_40_e22_B24?0"NSNumber"8^B16l
+ ___block_descriptor_40_e25_B32?0"NSNumber"816^B24l
+ ___block_descriptor_60_e8_32s40s48bs_e5_v8?0ls48l8s32l8s40l8
+ ___block_descriptor_60_e8_32s40s_e5_v8?0ls32l8s40l8
+ ___block_descriptor_84_e8_32s40s48s56r_e5_v8?0lr56l8s32l8s40l8s48l8
- GCC_except_table1003
- GCC_except_table1055
- GCC_except_table1144
- GCC_except_table1203
- GCC_except_table1209
- GCC_except_table1379
- GCC_except_table1383
- GCC_except_table1397
- GCC_except_table1402
- GCC_except_table1416
- GCC_except_table1427
- GCC_except_table1554
- GCC_except_table1679
- GCC_except_table1685
- GCC_except_table1688
- GCC_except_table1733
- GCC_except_table1754
- GCC_except_table1758
- GCC_except_table1761
- GCC_except_table1767
- GCC_except_table1775
- GCC_except_table1800
- GCC_except_table1826
- GCC_except_table2040
- GCC_except_table278
- GCC_except_table2952
- GCC_except_table3197
- GCC_except_table3202
- GCC_except_table3208
- GCC_except_table3226
- GCC_except_table3227
- GCC_except_table3228
- GCC_except_table3243
- GCC_except_table3257
- GCC_except_table3258
- GCC_except_table3300
- GCC_except_table3304
- GCC_except_table3350
- GCC_except_table3401
- GCC_except_table3461
- GCC_except_table3480
- GCC_except_table3489
- GCC_except_table3491
- GCC_except_table3514
- GCC_except_table3515
- GCC_except_table3516
- GCC_except_table3526
- GCC_except_table3540
- GCC_except_table3578
- GCC_except_table3584
- GCC_except_table3586
- GCC_except_table3621
- GCC_except_table3623
- GCC_except_table3624
- GCC_except_table3713
- GCC_except_table3741
- GCC_except_table3983
- GCC_except_table3990
- GCC_except_table3991
- GCC_except_table3992
- GCC_except_table3993
- GCC_except_table408
- GCC_except_table4087
- GCC_except_table410
- GCC_except_table4254
- GCC_except_table4265
- GCC_except_table4271
- GCC_except_table4286
- GCC_except_table4287
- GCC_except_table4288
- GCC_except_table4289
- GCC_except_table4290
- GCC_except_table4304
- GCC_except_table4310
- GCC_except_table4317
- GCC_except_table4318
- GCC_except_table4390
- GCC_except_table4391
- GCC_except_table4399
- GCC_except_table4495
- GCC_except_table4496
- GCC_except_table4497
- GCC_except_table4498
- GCC_except_table4499
- GCC_except_table4598
- GCC_except_table476
- GCC_except_table4780
- GCC_except_table4785
- GCC_except_table4792
- GCC_except_table4823
- GCC_except_table4833
- GCC_except_table4837
- GCC_except_table4849
- GCC_except_table4869
- GCC_except_table4871
- GCC_except_table4879
- GCC_except_table4971
- GCC_except_table5041
- GCC_except_table5061
- GCC_except_table5065
- GCC_except_table5078
- GCC_except_table5177
- GCC_except_table5182
- GCC_except_table5223
- GCC_except_table5269
- GCC_except_table5271
- GCC_except_table5337
- GCC_except_table5340
- GCC_except_table5376
- GCC_except_table5396
- GCC_except_table5398
- GCC_except_table5400
- GCC_except_table5408
- GCC_except_table5448
- GCC_except_table5449
- GCC_except_table5451
- GCC_except_table5453
- GCC_except_table5456
- GCC_except_table5500
- GCC_except_table5522
- GCC_except_table5525
- GCC_except_table5620
- GCC_except_table5951
- GCC_except_table5990
- GCC_except_table5991
- GCC_except_table5994
- GCC_except_table6059
- GCC_except_table6065
- GCC_except_table6066
- GCC_except_table6077
- GCC_except_table6087
- GCC_except_table6102
- GCC_except_table6103
- GCC_except_table6104
- GCC_except_table6105
- GCC_except_table6106
- GCC_except_table6107
- GCC_except_table6108
- GCC_except_table6109
- GCC_except_table6133
- GCC_except_table6137
- GCC_except_table6215
- GCC_except_table6216
- GCC_except_table6348
- GCC_except_table6349
- GCC_except_table6350
- GCC_except_table6351
- GCC_except_table6352
- GCC_except_table6353
- GCC_except_table6354
- GCC_except_table6355
- GCC_except_table6356
- GCC_except_table6382
- GCC_except_table6383
- GCC_except_table6384
- GCC_except_table6389
- GCC_except_table6415
- GCC_except_table646
- GCC_except_table6494
- GCC_except_table6495
- GCC_except_table6496
- GCC_except_table6497
- GCC_except_table658
- GCC_except_table663
- GCC_except_table671
- GCC_except_table678
- GCC_except_table776
- GCC_except_table843
- GCC_except_table848
- GCC_except_table897
- GCC_except_table902
- GCC_except_table920
- GCC_except_table926
- GCC_except_table957
- GCC_except_table996
- ___block_descriptor_36_e22_B24?0"NSNumber"8^B16l
- ___block_descriptor_36_e25_B32?0"NSNumber"816^B24l
- ___block_descriptor_56_e8_32s40s_e5_v8?0ls32l8s40l8
- ___block_descriptor_60_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
- ___block_descriptor_80_e8_32s40s48s56r_e5_v8?0lr56l8s32l8s40l8s48l8
CStrings:
+ "%@ Already sent reply %lld, skipping new reply"
+ "%@ Failed to create refusal before IKE_AUTH"
+ "%@ Fragment count %u exceeds maximum %u"
+ "%@ Hit max send retries (%u) for request %lld, closing"
+ "%@ Hit max send retries (%u) for request %lld, trying TCP encapsulation"
+ "%@ IKE_SA_INIT has no initiator SPI"
+ "%@ IKE_SA_INIT has wrong message ID %lld"
+ "%@ IKE_SA_INIT reply has the initiator flag set"
+ "%@ IKE_SA_INIT request has the wrong initiator flag or a responder SPI"
+ "%@ Ignoring old retransmission with message ID %lld (lower edge %lld)"
+ "%@ Message IDs exhausted, cannot send request"
+ "%@ Processing response for message %lld"
+ "%@ Re-sending message ID %lld"
+ "%@ Received %@ request, which is forbidden before IKE_AUTH is done"
+ "%@ Received all %u fragments for message ID %lld"
+ "%@ Received duplicate for message %lld, re-sending reply"
+ "%@ Received duplicate fragment %u for message %lld"
+ "%@ Receiving %@ %s%s, length %u, ID %lld (%@->%@)"
+ "%@ Rejecting reply with message ID %lld beyond last request %lld"
+ "%@ Rejecting request with message ID %lld beyond window (last received %lld)"
+ "%@ Rejecting stale reply with message ID %lld (current request %lld)"
+ "%@ Retry sending request %lld (%u/%u), closing"
+ "%@ Saving MOBIKE request (message %lld) %@\n"
+ "%@ Sending reply fragment %u/%u of length %zu with ID %lld on %@\n"
+ "%@ Sending reply of length %zu with ID %lld on %@\n"
+ "%@ Sending request fragment %u/%u of length %zu with ID %lld on %@\n"
+ "%@ Sending request of length %zu with ID %lld on %@\n"
+ "%@ Sent %@ with message ID %lld"
+ "%@ Skipping sending reply %lld on invalidated session"
+ "%@ dictionaryForVPNConfiguration unsupported protocol type %ld"
+ "%@ found DDM sourced persistent reference [%@] for the password"
+ "%@ request is forbidden before IKE_AUTH is done"
+ "%@, bad request message ID old %lld new %lld"
+ "%@, response message ID(%lld) != request message ID(%lld)"
+ "Adding %lu plugin path rules"
+ "G"
+ "[%@ %s %s%lld %@-%@]"
+ "e"
+ "refusal before IKE_AUTH"
+ "result-flags"
- "%@ Already sent reply %u, skipping new reply"
- "%@ Dropping IKE_SA_INIT with wrong message ID %d"
- "%@ Hit max send retries (%u) for request %u, closing"
- "%@ Hit max send retries (%u) for request %u, trying TCP encapsulation"
- "%@ Ignoring old retransmission with message ID %u (lower edge %u)"
- "%@ Processing response for message %u"
- "%@ Re-sending message ID %u"
- "%@ Received all %u fragments for message ID %d"
- "%@ Received duplicate for message %d, re-sending reply"
- "%@ Received duplicate fragment %u for message %d"
- "%@ Receiving %@ %s%s, length %u, ID %u (%@->%@)"
- "%@ Rejecting reply with message ID %u beyond last request %u"
- "%@ Rejecting stale reply with message ID %u (current request %u)"
- "%@ Retry sending request %u (%u/%u), closing"
- "%@ Saving MOBIKE request (message %u) %@\n"
- "%@ Sending reply fragment %u/%u of length %zu with ID %u on %@\n"
- "%@ Sending reply of length %zu with ID %u on %@\n"
- "%@ Sending request fragment %u/%u of length %zu with ID %u on %@\n"
- "%@ Sending request of length %zu with ID %u on %@\n"
- "%@ Sent %@ with message ID %d"
- "%@ Skipping sending reply %d on invalidated session"
- "%@ dictionaryForVPNConfiguration failed to find protocol object for ipsec"
- "%@, bad request message ID old %u new %u"
- "%@, response message ID(%u) != request message ID(%u)"
- "7"
- "U"
- "[%@ %s %s%d %@-%@]"
```
