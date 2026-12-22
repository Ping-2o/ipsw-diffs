## NetworkExtension

> `/System/Library/Frameworks/NetworkExtension.framework/NetworkExtension`

```diff

-2340.0.0.0.4
-  __TEXT.__text: 0x2100d4
-  __TEXT.__objc_methlist: 0xf4d8
-  __TEXT.__const: 0x36a4
-  __TEXT.__swift5_typeref: 0xdda
-  __TEXT.__swift5_capture: 0x1030
+2365.80.5.502.1
+  __TEXT.__text: 0x21391c
+  __TEXT.__objc_methlist: 0xf598
+  __TEXT.__const: 0x36c4
+  __TEXT.__swift5_typeref: 0xdf0
+  __TEXT.__swift5_capture: 0x1038
   __TEXT.__constg_swiftt: 0xc7c
   __TEXT.__swift5_builtin: 0x8c
   __TEXT.__swift5_reflstr: 0x4e5

   __TEXT.__swift_as_cont: 0x1f4
   __TEXT.__swift5_fieldmd: 0x680
   __TEXT.__swift5_protos: 0x14
-  __TEXT.__cstring: 0x1963b
-  __TEXT.__oslogstring: 0x24dc0
-  __TEXT.__gcc_except_tab: 0x4ff4
-  __TEXT.__unwind_info: 0x56e8
-  __TEXT.__eh_frame: 0x2bc0
+  __TEXT.__cstring: 0x19822
+  __TEXT.__oslogstring: 0x2513f
+  __TEXT.__gcc_except_tab: 0x5034
+  __TEXT.__unwind_info: 0x5748
+  __TEXT.__eh_frame: 0x2bc8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x6448
+  __DATA_CONST.__const: 0x6538
   __DATA_CONST.__objc_classlist: 0xb40
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x268
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x53a8
+  __DATA_CONST.__objc_selrefs: 0x5408
   __DATA_CONST.__objc_protorefs: 0x158
   __DATA_CONST.__objc_superrefs: 0x728
   __DATA_CONST.__objc_arraydata: 0x138
   __DATA_CONST.__got: 0x17f8
   __AUTH_CONST.__const: 0x4aa0
-  __AUTH_CONST.__cfstring: 0x19260
-  __AUTH_CONST.__objc_const: 0x233f0
-  __AUTH_CONST.__objc_intobj: 0x3a8
+  __AUTH_CONST.__cfstring: 0x194e0
+  __AUTH_CONST.__objc_const: 0x23490
+  __AUTH_CONST.__objc_intobj: 0x3d8
   __AUTH_CONST.__objc_arrayobj: 0x168
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x24c0
-  __AUTH.__objc_data: 0x3bc0
-  __AUTH.__data: 0x128
-  __DATA.__objc_ivar: 0x1c48
-  __DATA.__data: 0x1e70
-  __DATA.__bss: 0x1660
-  __DATA.__common: 0x188
-  __DATA_DIRTY.__objc_data: 0x3a98
-  __DATA_DIRTY.__data: 0xc20
-  __DATA_DIRTY.__bss: 0x78
-  __DATA_DIRTY.__common: 0x38
+  __AUTH_CONST.__auth_got: 0x24b8
+  __DATA.__objc_ivar: 0x1c58
+  __DATA.__data: 0x640
+  __DATA.__bss: 0x1680
+  __DATA.__common: 0x190
+  __DATA_DIRTY.__objc_data: 0x7658
+  __DATA_DIRTY.__data: 0x2580
+  __DATA_DIRTY.__bss: 0x58
+  __DATA_DIRTY.__common: 0x30
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices
   - /System/Library/Frameworks/CryptoKit.framework/CryptoKit

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: B9A56844-8A75-3A14-88A3-5B1574600C0F
-  Functions: 8316
-  Symbols:   14395
-  CStrings:  7220
+  UUID: F2A6F558-1382-3A33-B9D1-40DEE41B3931
+  Functions: 8346
+  Symbols:   14445
+  CStrings:  7260
 
Symbols:
+ +[NEPolicyResult scopeSocketToInterfaceNameWithFlags:flags:]
+ +[NEPolicyResult tunnelIPToInterfaceNameWithFlags:secondaryResultType:flags:]
+ +[NERelayConfiguration fqdnOverlap:otherRelay:overlapDescription:]
+ -[NEAppProxyProviderContainer removeGuardProxyFlow:]
+ -[NEAppPush replaceProviderBundleIdentifier:with:]
+ -[NEAppRule setMatchSigningIdentifier:]
+ -[NEConfiguration replaceProviderBundleIdentifier:with:]
+ -[NEConfigurationManager handleAppReplacementFromBundleID:toBundleID:sourcePersona:destinationPersona:completionQueue:handler:]
+ -[NEContentFilter replaceProviderBundleIdentifier:with:]
+ -[NEDNSProxy replaceProviderBundleIdentifier:with:]
+ -[NEDeclarationInstaller dictionaryForVPNConfiguration:]
+ -[NEDeclarationInstaller dnsSettingsExternalRepresentation:forVPN:]
+ -[NEHotspot replaceProviderBundleIdentifier:with:]
+ -[NEIKEv2Packet hasValidIKESAInitHeader]
+ -[NEIKEv2Session rejectRequestBeforeIKEAuth:]
+ -[NEPathController replaceProviderBundleIdentifier:with:]
+ -[NEPolicyResult appendInterfaceNameAndResultFlagsToData:]
+ -[NERelayConfiguration overlapsWithRelayConfiguration:overlapDescription:]
+ -[NEURLFilterConfiguration infoPlistPIRServerURL]
+ -[NEURLFilterConfiguration infoPlistPrivacyPassIssuerURL]
+ -[NEURLFilterConfiguration setInfoPlistPIRServerURL:]
+ -[NEURLFilterConfiguration setInfoPlistPrivacyPassIssuerURL:]
+ -[NEVPN replaceProviderBundleIdentifier:with:]
+ -[NEVPNApp replaceProviderBundleIdentifier:with:]
+ GCC_except_table1000
+ GCC_except_table1001
+ GCC_except_table1002
+ GCC_except_table1003
+ GCC_except_table1004
+ GCC_except_table1006
+ GCC_except_table1007
+ GCC_except_table1008
+ GCC_except_table1009
+ GCC_except_table1058
+ GCC_except_table1147
+ GCC_except_table117
+ GCC_except_table1206
+ GCC_except_table1207
+ GCC_except_table1212
+ GCC_except_table1213
+ GCC_except_table1214
+ GCC_except_table135
+ GCC_except_table1382
+ GCC_except_table1383
+ GCC_except_table1386
+ GCC_except_table1387
+ GCC_except_table1388
+ GCC_except_table1389
+ GCC_except_table1392
+ GCC_except_table1393
+ GCC_except_table1394
+ GCC_except_table1400
+ GCC_except_table1405
+ GCC_except_table1406
+ GCC_except_table1419
+ GCC_except_table1430
+ GCC_except_table1431
+ GCC_except_table154
+ GCC_except_table1557
+ GCC_except_table1682
+ GCC_except_table1683
+ GCC_except_table1688
+ GCC_except_table1691
+ GCC_except_table1738
+ GCC_except_table1739
+ GCC_except_table1740
+ GCC_except_table1741
+ GCC_except_table1743
+ GCC_except_table1744
+ GCC_except_table1745
+ GCC_except_table1747
+ GCC_except_table1748
+ GCC_except_table1750
+ GCC_except_table1751
+ GCC_except_table1752
+ GCC_except_table1757
+ GCC_except_table1761
+ GCC_except_table1764
+ GCC_except_table1770
+ GCC_except_table1771
+ GCC_except_table1778
+ GCC_except_table1803
+ GCC_except_table1829
+ GCC_except_table2043
+ GCC_except_table281
+ GCC_except_table2956
+ GCC_except_table3202
+ GCC_except_table3207
+ GCC_except_table3213
+ GCC_except_table3232
+ GCC_except_table3233
+ GCC_except_table3248
+ GCC_except_table3262
+ GCC_except_table3263
+ GCC_except_table3305
+ GCC_except_table3309
+ GCC_except_table3355
+ GCC_except_table3406
+ GCC_except_table3466
+ GCC_except_table3485
+ GCC_except_table3494
+ GCC_except_table3496
+ GCC_except_table3519
+ GCC_except_table3520
+ GCC_except_table3521
+ GCC_except_table3531
+ GCC_except_table3545
+ GCC_except_table3584
+ GCC_except_table3590
+ GCC_except_table3592
+ GCC_except_table3627
+ GCC_except_table3629
+ GCC_except_table3630
+ GCC_except_table3719
+ GCC_except_table3747
+ GCC_except_table3990
+ GCC_except_table3997
+ GCC_except_table3998
+ GCC_except_table3999
+ GCC_except_table4000
+ GCC_except_table4002
+ GCC_except_table4094
+ GCC_except_table411
+ GCC_except_table413
+ GCC_except_table4261
+ GCC_except_table4272
+ GCC_except_table4293
+ GCC_except_table4294
+ GCC_except_table4295
+ GCC_except_table4296
+ GCC_except_table4298
+ GCC_except_table4299
+ GCC_except_table4300
+ GCC_except_table4301
+ GCC_except_table4310
+ GCC_except_table4311
+ GCC_except_table4317
+ GCC_except_table4324
+ GCC_except_table4325
+ GCC_except_table4397
+ GCC_except_table4398
+ GCC_except_table4406
+ GCC_except_table4502
+ GCC_except_table4503
+ GCC_except_table4504
+ GCC_except_table4505
+ GCC_except_table4506
+ GCC_except_table4507
+ GCC_except_table4509
+ GCC_except_table4605
+ GCC_except_table4787
+ GCC_except_table479
+ GCC_except_table4792
+ GCC_except_table4799
+ GCC_except_table4830
+ GCC_except_table4840
+ GCC_except_table4844
+ GCC_except_table4856
+ GCC_except_table4876
+ GCC_except_table4878
+ GCC_except_table4884
+ GCC_except_table4886
+ GCC_except_table4979
+ GCC_except_table5051
+ GCC_except_table5071
+ GCC_except_table5075
+ GCC_except_table5088
+ GCC_except_table5187
+ GCC_except_table5192
+ GCC_except_table5233
+ GCC_except_table5279
+ GCC_except_table5281
+ GCC_except_table5347
+ GCC_except_table5350
+ GCC_except_table5386
+ GCC_except_table5406
+ GCC_except_table5408
+ GCC_except_table5410
+ GCC_except_table5418
+ GCC_except_table5458
+ GCC_except_table5459
+ GCC_except_table5461
+ GCC_except_table5463
+ GCC_except_table5466
+ GCC_except_table5510
+ GCC_except_table5532
+ GCC_except_table5535
+ GCC_except_table5630
+ GCC_except_table5961
+ GCC_except_table6000
+ GCC_except_table6001
+ GCC_except_table6004
+ GCC_except_table6069
+ GCC_except_table6075
+ GCC_except_table6076
+ GCC_except_table6097
+ GCC_except_table6112
+ GCC_except_table6113
+ GCC_except_table6115
+ GCC_except_table6116
+ GCC_except_table6117
+ GCC_except_table6119
+ GCC_except_table6122
+ GCC_except_table6123
+ GCC_except_table6124
+ GCC_except_table6131
+ GCC_except_table6140
+ GCC_except_table6143
+ GCC_except_table6147
+ GCC_except_table6225
+ GCC_except_table6226
+ GCC_except_table6359
+ GCC_except_table6360
+ GCC_except_table6361
+ GCC_except_table6362
+ GCC_except_table6366
+ GCC_except_table6367
+ GCC_except_table6368
+ GCC_except_table6369
+ GCC_except_table6371
+ GCC_except_table6372
+ GCC_except_table6373
+ GCC_except_table6374
+ GCC_except_table6375
+ GCC_except_table6376
+ GCC_except_table6377
+ GCC_except_table6378
+ GCC_except_table6387
+ GCC_except_table6392
+ GCC_except_table6393
+ GCC_except_table6394
+ GCC_except_table6399
+ GCC_except_table6425
+ GCC_except_table649
+ GCC_except_table650
+ GCC_except_table6504
+ GCC_except_table6505
+ GCC_except_table6506
+ GCC_except_table6507
+ GCC_except_table651
+ GCC_except_table654
+ GCC_except_table655
+ GCC_except_table661
+ GCC_except_table666
+ GCC_except_table674
+ GCC_except_table681
+ GCC_except_table682
+ GCC_except_table779
+ GCC_except_table846
+ GCC_except_table851
+ GCC_except_table900
+ GCC_except_table905
+ GCC_except_table923
+ GCC_except_table929
+ GCC_except_table930
+ GCC_except_table931
+ GCC_except_table932
+ GCC_except_table960
+ GCC_except_table999
+ _NEDomainIsSubdomainOf
+ _NEIPSecIKENotifyCodeForError
+ _OBJC_IVAR_$_NEIKEv2IKESA._ikeAuthCompleted
+ _OBJC_IVAR_$_NEPolicyResult._resultFlags
+ _OBJC_IVAR_$_NEURLFilterConfiguration._infoPlistPIRServerURL
+ _OBJC_IVAR_$_NEURLFilterConfiguration._infoPlistPrivacyPassIssuerURL
+ ___127-[NEConfigurationManager handleAppReplacementFromBundleID:toBundleID:sourcePersona:destinationPersona:completionQueue:handler:]_block_invoke
+ ___67-[NEAppProxyProviderContainer flowDivertNewFlow:completionHandler:]_block_invoke
+ ___block_descriptor_40_e22_B24?0"NSNumber"8^B16l
+ ___block_descriptor_40_e25_B32?0"NSNumber"816^B24l
+ ___block_descriptor_44_e8_32w_e10_v16?0r^v8lw32l8
+ ___block_descriptor_60_e8_32s40s48bs_e5_v8?0ls48l8s32l8s40l8
+ ___block_descriptor_60_e8_32s40s_e5_v8?0ls32l8s40l8
+ ___block_descriptor_72_e8_32s40s48s56s64bs_e39_v28?0B8q12"NSObject<OS_xpc_object>"20ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_84_e8_32s40s48s56r_e5_v8?0lr56l8s32l8s40l8s48l8
+ __oidAppleExtendedKeyUsageSWUpdateSigning
+ _kNEDDMDNSSettingsDomainNameKey
+ _kNEDDMDNSSettingsSearchDomainsKey
+ _kNEDDMDNSSettingsSupplementalMatchDomainsNoSearchKey
+ _kNEDDMVPNProxiesAutoConfigEnableKey
+ _kNEDDMVPNProxiesAutoConfigURLStringKey
+ _kNEDDMVPNProxiesAutoDiscoveryEnableKey
+ _kNEDDMVPNProxiesHTTPEnableKey
+ _kNEDDMVPNProxiesHTTPPortKey
+ _kNEDDMVPNProxiesHTTPProxyKey
+ _kNEDDMVPNProxiesHTTPProxyPasswordKey
+ _kNEDDMVPNProxiesHTTPProxyUsernameKey
+ _kNEDDMVPNProxiesHTTPSEnableKey
+ _kNEDDMVPNProxiesHTTPSPortKey
+ _kNEDDMVPNProxiesHTTPSProxyKey
+ _kNEDDMVPNProxiesSupplementalMatchDomainsKey
+ _oidAppleExtendedKeyUsageSWUpdateSigning
+ _symbolic So15NSXPCConnectionC
- +[NERelayConfiguration fqdnOverlap:otherRelay:]
- -[NERelayConfiguration overlapsWithRelayConfiguration:]
- GCC_except_table1043
- GCC_except_table1132
- GCC_except_table1191
- GCC_except_table1192
- GCC_except_table1197
- GCC_except_table1198
- GCC_except_table1199
- GCC_except_table133
- GCC_except_table1367
- GCC_except_table1368
- GCC_except_table1371
- GCC_except_table1372
- GCC_except_table1373
- GCC_except_table1374
- GCC_except_table1375
- GCC_except_table1376
- GCC_except_table1377
- GCC_except_table1378
- GCC_except_table1379
- GCC_except_table1385
- GCC_except_table1404
- GCC_except_table1415
- GCC_except_table1416
- GCC_except_table152
- GCC_except_table1542
- GCC_except_table1667
- GCC_except_table1668
- GCC_except_table1673
- GCC_except_table1676
- GCC_except_table1721
- GCC_except_table1722
- GCC_except_table1723
- GCC_except_table1724
- GCC_except_table1725
- GCC_except_table1726
- GCC_except_table1727
- GCC_except_table1728
- GCC_except_table1729
- GCC_except_table1730
- GCC_except_table1731
- GCC_except_table1732
- GCC_except_table1733
- GCC_except_table1734
- GCC_except_table1735
- GCC_except_table1755
- GCC_except_table1756
- GCC_except_table1763
- GCC_except_table1788
- GCC_except_table1814
- GCC_except_table2028
- GCC_except_table277
- GCC_except_table2940
- GCC_except_table3185
- GCC_except_table3190
- GCC_except_table3196
- GCC_except_table3199
- GCC_except_table3214
- GCC_except_table3215
- GCC_except_table3245
- GCC_except_table3246
- GCC_except_table3288
- GCC_except_table3292
- GCC_except_table3338
- GCC_except_table3389
- GCC_except_table3449
- GCC_except_table3468
- GCC_except_table3477
- GCC_except_table3479
- GCC_except_table3502
- GCC_except_table3503
- GCC_except_table3504
- GCC_except_table3514
- GCC_except_table3528
- GCC_except_table3566
- GCC_except_table3572
- GCC_except_table3574
- GCC_except_table3609
- GCC_except_table3611
- GCC_except_table3612
- GCC_except_table3701
- GCC_except_table3729
- GCC_except_table3971
- GCC_except_table3978
- GCC_except_table3979
- GCC_except_table3980
- GCC_except_table3981
- GCC_except_table3983
- GCC_except_table402
- GCC_except_table404
- GCC_except_table4075
- GCC_except_table4241
- GCC_except_table4252
- GCC_except_table4258
- GCC_except_table4273
- GCC_except_table4274
- GCC_except_table4275
- GCC_except_table4276
- GCC_except_table4277
- GCC_except_table4279
- GCC_except_table4280
- GCC_except_table4281
- GCC_except_table4285
- GCC_except_table4290
- GCC_except_table4291
- GCC_except_table4304
- GCC_except_table4377
- GCC_except_table4378
- GCC_except_table4386
- GCC_except_table4482
- GCC_except_table4483
- GCC_except_table4484
- GCC_except_table4485
- GCC_except_table4486
- GCC_except_table4487
- GCC_except_table4489
- GCC_except_table4584
- GCC_except_table471
- GCC_except_table4764
- GCC_except_table4769
- GCC_except_table4776
- GCC_except_table4807
- GCC_except_table4817
- GCC_except_table4821
- GCC_except_table4833
- GCC_except_table4853
- GCC_except_table4855
- GCC_except_table4861
- GCC_except_table4863
- GCC_except_table4955
- GCC_except_table5025
- GCC_except_table5045
- GCC_except_table5049
- GCC_except_table5062
- GCC_except_table5161
- GCC_except_table5166
- GCC_except_table5207
- GCC_except_table5253
- GCC_except_table5255
- GCC_except_table5321
- GCC_except_table5324
- GCC_except_table5360
- GCC_except_table5380
- GCC_except_table5382
- GCC_except_table5384
- GCC_except_table5392
- GCC_except_table5432
- GCC_except_table5433
- GCC_except_table5435
- GCC_except_table5437
- GCC_except_table5440
- GCC_except_table5484
- GCC_except_table5506
- GCC_except_table5509
- GCC_except_table5604
- GCC_except_table5933
- GCC_except_table5971
- GCC_except_table5972
- GCC_except_table5975
- GCC_except_table6040
- GCC_except_table6046
- GCC_except_table6047
- GCC_except_table6055
- GCC_except_table6058
- GCC_except_table6068
- GCC_except_table6083
- GCC_except_table6085
- GCC_except_table6086
- GCC_except_table6088
- GCC_except_table6089
- GCC_except_table6090
- GCC_except_table6093
- GCC_except_table6094
- GCC_except_table6095
- GCC_except_table6102
- GCC_except_table6111
- GCC_except_table6196
- GCC_except_table6197
- GCC_except_table6329
- GCC_except_table6330
- GCC_except_table6331
- GCC_except_table6332
- GCC_except_table6333
- GCC_except_table6334
- GCC_except_table6335
- GCC_except_table6336
- GCC_except_table6337
- GCC_except_table6338
- GCC_except_table6339
- GCC_except_table6340
- GCC_except_table6341
- GCC_except_table6342
- GCC_except_table6343
- GCC_except_table6344
- GCC_except_table6345
- GCC_except_table6346
- GCC_except_table6347
- GCC_except_table6348
- GCC_except_table6349
- GCC_except_table635
- GCC_except_table636
- GCC_except_table637
- GCC_except_table638
- GCC_except_table639
- GCC_except_table6396
- GCC_except_table640
- GCC_except_table641
- GCC_except_table647
- GCC_except_table6475
- GCC_except_table6476
- GCC_except_table6477
- GCC_except_table6478
- GCC_except_table660
- GCC_except_table668
- GCC_except_table765
- GCC_except_table832
- GCC_except_table837
- GCC_except_table886
- GCC_except_table891
- GCC_except_table909
- GCC_except_table915
- GCC_except_table916
- GCC_except_table917
- GCC_except_table918
- GCC_except_table946
- GCC_except_table985
- GCC_except_table986
- GCC_except_table987
- GCC_except_table988
- GCC_except_table989
- GCC_except_table990
- GCC_except_table992
- GCC_except_table993
- GCC_except_table994
- GCC_except_table995
- ___block_descriptor_36_e22_B24?0"NSNumber"8^B16l
- ___block_descriptor_36_e25_B32?0"NSNumber"816^B24l
- ___block_descriptor_56_e8_32s40s_e5_v8?0ls32l8s40l8
- ___block_descriptor_60_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
- ___block_descriptor_80_e8_32s40s48s56r_e5_v8?0lr56l8s32l8s40l8s48l8
- _swift_release_x28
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
+ "%@: Cannot handle app replacement without both bundle identifiers"
+ "%@: Failed to handle app replacement from %@ to %@: %@"
+ "%@: Processing app replacement from %@ to %@"
+ "%@: Successfully handled app replacement from %@ to %@"
+ "%@: fetched %lu declaration keys for type [%@]"
+ "%@: removed guard proxy flow %u (%lu remaining)"
+ "DropFlags"
+ "FQDN %@ matches FQDN %@"
+ "FQDN %@ matches domain %@"
+ "G"
+ "HTTPEnable"
+ "HTTPPort"
+ "HTTPProxy"
+ "HTTPSEnable"
+ "HTTPSPort"
+ "HTTPSProxy"
+ "ProxyAutoConfigEnable"
+ "ProxyAutoConfigURLString"
+ "ProxyAutoDiscoveryEnable"
+ "Relay %@ overlaps with relay %@ (%@), disabling %@"
+ "SupplementalMatchDomainsNoSearch"
+ "[%@ %s %s%lld %@-%@]"
+ "apps overlap"
+ "destination-bundle-id"
+ "destination-persona"
+ "domain %@ matches domain %@"
+ "e"
+ "infoPlistPIRPrivacyPassIssuerURL"
+ "infoPlistPirServerURL"
+ "refusal before IKE_AUTH"
+ "result-flags"
+ "source-bundle-id"
+ "source-persona"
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
