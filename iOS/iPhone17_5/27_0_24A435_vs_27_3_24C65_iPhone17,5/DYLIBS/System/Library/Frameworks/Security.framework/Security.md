## Security

> `/System/Library/Frameworks/Security.framework/Security`

```diff

-62460.2.3.0.0
-  __TEXT.__text: 0x1815bc
+62460.62.3.0.0
+  __TEXT.__text: 0x185020
   __TEXT.__lazy_helpers: 0x54
-  __TEXT.__objc_methlist: 0x67bc
-  __TEXT.__const: 0x1b9d0
+  __TEXT.__objc_methlist: 0x693c
+  __TEXT.__const: 0x1ba00
   __TEXT.__dlopen_cstrs: 0xbc
-  __TEXT.__cstring: 0x19482
-  __TEXT.__gcc_except_tab: 0x7d8c
-  __TEXT.__oslogstring: 0xf8d9
+  __TEXT.__cstring: 0x19c7a
+  __TEXT.__gcc_except_tab: 0x7e7c
+  __TEXT.__oslogstring: 0xf8f4
   __TEXT.__ustring: 0x406
   __TEXT.__dof_codesign: 0x1f2c
   __TEXT.__dof_security_: 0x325
-  __TEXT.__unwind_info: 0x5fd8
+  __TEXT.__unwind_info: 0x6098
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x15360
-  __DATA_CONST.__objc_classlist: 0x350
+  __DATA_CONST.__const: 0x15420
+  __DATA_CONST.__objc_classlist: 0x360
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x100
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0x34c8
+  __DATA_CONST.__objc_selrefs: 0x35e8
   __DATA_CONST.__objc_protorefs: 0x60
-  __DATA_CONST.__objc_superrefs: 0x2f0
-  __DATA_CONST.__objc_arraydata: 0x100
-  __DATA_CONST.__got: 0x770
-  __AUTH_CONST.__const: 0x3f80
-  __AUTH_CONST.__cfstring: 0x17800
-  __AUTH_CONST.__objc_const: 0xa5f8
+  __DATA_CONST.__objc_superrefs: 0x300
+  __DATA_CONST.__objc_arraydata: 0x158
+  __DATA_CONST.__got: 0x790
+  __AUTH_CONST.__const: 0x3ff8
+  __AUTH_CONST.__cfstring: 0x180a0
+  __AUTH_CONST.__objc_const: 0xaa28
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__lazy_load_got: 0x8
-  __AUTH_CONST.__objc_arrayobj: 0x120
+  __AUTH_CONST.__objc_arrayobj: 0x168
   __AUTH_CONST.__objc_intobj: 0x168
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x1ff8
-  __AUTH.__objc_data: 0x1f90
+  __AUTH_CONST.__auth_got: 0x2010
+  __AUTH.__objc_data: 0x2030
   __AUTH.__data: 0x1488
-  __AUTH.__thread_vars: 0x30
-  __AUTH.__thread_bss: 0x48
-  __DATA.__objc_ivar: 0x670
+  __DATA.__objc_ivar: 0x6c0
   __DATA.__data: 0x2180
-  __DATA.__bss: 0xa40
+  __DATA.__bss: 0xa70
   __DATA.__common: 0x18
   __DATA_DIRTY.__objc_data: 0x190
   __DATA_DIRTY.__data: 0x40
-  __DATA_DIRTY.__bss: 0x280
+  __DATA_DIRTY.__bss: 0x288
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit
-  - /System/Library/Frameworks/MobileCoreServices.framework/MobileCoreServices
   - /System/Library/PrivateFrameworks/AppleKeyStore.framework/AppleKeyStore
   - /System/Library/PrivateFrameworks/CoreAnalytics.framework/CoreAnalytics
   - /System/Library/PrivateFrameworks/CoreTime.framework/CoreTime

   - /System/Library/PrivateFrameworks/MobileKeyBag.framework/MobileKeyBag
   - /System/Library/PrivateFrameworks/ProtocolBuffer.framework/ProtocolBuffer
   - /System/Library/PrivateFrameworks/SoftLinking.framework/SoftLinking
+  - /System/Library/PrivateFrameworks/SwiftJOSE.framework/SwiftJOSE
   - /System/Library/PrivateFrameworks/SymptomDiagnosticReporter.framework/SymptomDiagnosticReporter
   - /usr/lib/libCoreEntitlements.dylib
   - /usr/lib/libMobileGestalt.dylib

   - /usr/lib/libcoretls_cfhelpers.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
-  Functions: 7134
-  Symbols:   13668
-  CStrings:  5755
+  Functions: 7190
+  Symbols:   13787
+  CStrings:  5841
 
Symbols:
+ +[SecAnalyticsAllowlist currentProcessIsPlatformBinary]
+ +[SecAnalyticsAllowlist sharedAllowlist]
+ +[SecAnalyticsAllowlistFile fileAtURL:kind:platform:error:]
+ +[TPMIDStableTrustedDeviceID supportsSecureCoding]
+ -[OTMetricsSessionData idMSTDLNotificationFlowID]
+ -[OTMetricsSessionData initWithFlowID:deviceSessionID:idMSTDLNotificationFlowID:]
+ -[SecAnalyticsAllowlist .cxx_destruct]
+ -[SecAnalyticsAllowlist contentVersionForKind:]
+ -[SecAnalyticsAllowlist currentFileForKind:]
+ -[SecAnalyticsAllowlist dealloc]
+ -[SecAnalyticsAllowlist entriesForKind:]
+ -[SecAnalyticsAllowlist fileURLForKind:]
+ -[SecAnalyticsAllowlist initWithSystemDirectory:publishedDirectory:]
+ -[SecAnalyticsAllowlist isReportableAppIdentifier:platformBinary:]
+ -[SecAnalyticsAllowlist loadAll]
+ -[SecAnalyticsAllowlist loadKind:]
+ -[SecAnalyticsAllowlist refreshLocked]
+ -[SecAnalyticsAllowlist reportableDomainForHostname:]
+ -[SecAnalyticsAllowlist sourceForKind:]
+ -[SecAnalyticsAllowlistFile containsEntry:]
+ -[SecAnalyticsAllowlistFile contentVersion]
+ -[SecAnalyticsAllowlistFile count]
+ -[SecAnalyticsAllowlistFile dealloc]
+ -[SecAnalyticsAllowlistFile entryAtIndex:]
+ -[SecAnalyticsAllowlistFile initWithBase:size:descriptor:header:]
+ -[SecAnalyticsAllowlistFile isReplaced]
+ -[SecAnalyticsAllowlistFile kind]
+ -[SecAnalyticsAllowlistFile matchDomain:]
+ -[SecAnalyticsAllowlistFile platform]
+ -[SecAnalyticsAllowlistFile verify:]
+ -[TPMIDStableTrustedDeviceID .cxx_destruct]
+ -[TPMIDStableTrustedDeviceID compare:]
+ -[TPMIDStableTrustedDeviceID description]
+ -[TPMIDStableTrustedDeviceID encodeWithCoder:]
+ -[TPMIDStableTrustedDeviceID hash]
+ -[TPMIDStableTrustedDeviceID initWithCoder:]
+ -[TPMIDStableTrustedDeviceID initWithMachineID:stableID:]
+ -[TPMIDStableTrustedDeviceID isEqual:]
+ -[TPMIDStableTrustedDeviceID isEqualToMIDStableTrustedDeviceID:]
+ -[TPMIDStableTrustedDeviceID machineID]
+ -[TPMIDStableTrustedDeviceID stableID]
+ GCC_except_table1014
+ GCC_except_table1015
+ GCC_except_table1042
+ GCC_except_table1438
+ GCC_except_table1444
+ GCC_except_table1447
+ GCC_except_table1450
+ GCC_except_table1453
+ GCC_except_table1456
+ GCC_except_table1459
+ GCC_except_table1462
+ GCC_except_table1935
+ GCC_except_table1937
+ GCC_except_table1946
+ GCC_except_table1984
+ GCC_except_table2020
+ GCC_except_table2022
+ GCC_except_table2028
+ GCC_except_table2033
+ GCC_except_table2123
+ GCC_except_table2141
+ GCC_except_table2277
+ GCC_except_table2279
+ GCC_except_table2293
+ GCC_except_table2301
+ GCC_except_table2303
+ GCC_except_table2304
+ GCC_except_table2311
+ GCC_except_table2316
+ GCC_except_table2326
+ GCC_except_table2328
+ GCC_except_table2333
+ GCC_except_table2369
+ GCC_except_table2371
+ GCC_except_table2374
+ GCC_except_table2376
+ GCC_except_table2424
+ GCC_except_table2425
+ GCC_except_table2426
+ GCC_except_table2427
+ GCC_except_table2695
+ GCC_except_table2715
+ GCC_except_table2718
+ GCC_except_table2723
+ GCC_except_table2724
+ GCC_except_table3064
+ GCC_except_table3093
+ GCC_except_table3157
+ GCC_except_table3160
+ GCC_except_table3167
+ GCC_except_table3170
+ GCC_except_table3275
+ GCC_except_table3277
+ GCC_except_table3297
+ GCC_except_table3304
+ GCC_except_table3307
+ GCC_except_table3580
+ GCC_except_table3631
+ GCC_except_table3636
+ GCC_except_table3652
+ GCC_except_table3660
+ GCC_except_table3667
+ GCC_except_table3679
+ GCC_except_table3713
+ GCC_except_table3725
+ GCC_except_table3741
+ GCC_except_table3745
+ GCC_except_table3749
+ GCC_except_table3764
+ GCC_except_table3777
+ GCC_except_table3778
+ GCC_except_table3883
+ GCC_except_table3886
+ GCC_except_table3949
+ GCC_except_table3954
+ GCC_except_table3960
+ GCC_except_table3961
+ GCC_except_table3985
+ GCC_except_table3986
+ GCC_except_table4461
+ GCC_except_table4467
+ GCC_except_table4474
+ GCC_except_table4480
+ GCC_except_table4484
+ GCC_except_table4485
+ GCC_except_table4496
+ GCC_except_table4509
+ GCC_except_table4511
+ GCC_except_table4528
+ GCC_except_table4537
+ GCC_except_table4540
+ GCC_except_table4543
+ GCC_except_table4545
+ GCC_except_table4549
+ GCC_except_table4552
+ GCC_except_table4557
+ GCC_except_table4560
+ GCC_except_table4562
+ GCC_except_table4566
+ GCC_except_table4569
+ GCC_except_table4572
+ GCC_except_table4645
+ GCC_except_table4661
+ GCC_except_table4662
+ GCC_except_table4684
+ GCC_except_table4688
+ GCC_except_table4691
+ GCC_except_table4695
+ GCC_except_table4700
+ GCC_except_table4716
+ GCC_except_table4717
+ GCC_except_table4718
+ GCC_except_table4719
+ GCC_except_table4720
+ GCC_except_table4721
+ GCC_except_table4722
+ GCC_except_table4723
+ GCC_except_table4794
+ GCC_except_table4806
+ GCC_except_table4810
+ GCC_except_table488
+ GCC_except_table4921
+ GCC_except_table5045
+ GCC_except_table5046
+ GCC_except_table5052
+ GCC_except_table5057
+ GCC_except_table5059
+ GCC_except_table5061
+ GCC_except_table5063
+ GCC_except_table5065
+ GCC_except_table5067
+ GCC_except_table5069
+ GCC_except_table5198
+ GCC_except_table5201
+ GCC_except_table5203
+ GCC_except_table5205
+ GCC_except_table5208
+ GCC_except_table5211
+ GCC_except_table5213
+ GCC_except_table5425
+ GCC_except_table5428
+ GCC_except_table568
+ GCC_except_table5945
+ GCC_except_table5954
+ GCC_except_table5956
+ GCC_except_table5958
+ GCC_except_table5960
+ GCC_except_table6087
+ GCC_except_table6114
+ GCC_except_table6116
+ GCC_except_table612
+ GCC_except_table6130
+ GCC_except_table6132
+ GCC_except_table6133
+ GCC_except_table6139
+ GCC_except_table6141
+ GCC_except_table6147
+ GCC_except_table6153
+ GCC_except_table6154
+ GCC_except_table6158
+ GCC_except_table6159
+ GCC_except_table6172
+ GCC_except_table6174
+ GCC_except_table6196
+ GCC_except_table6197
+ GCC_except_table6198
+ GCC_except_table6199
+ GCC_except_table6201
+ GCC_except_table6202
+ GCC_except_table6203
+ GCC_except_table6218
+ GCC_except_table6220
+ GCC_except_table6232
+ GCC_except_table6235
+ GCC_except_table6239
+ GCC_except_table6241
+ GCC_except_table6242
+ GCC_except_table6260
+ GCC_except_table6267
+ GCC_except_table6268
+ GCC_except_table6273
+ GCC_except_table6278
+ GCC_except_table6280
+ GCC_except_table6285
+ GCC_except_table6293
+ GCC_except_table6296
+ GCC_except_table6335
+ GCC_except_table6342
+ GCC_except_table6355
+ GCC_except_table6357
+ GCC_except_table6358
+ GCC_except_table6359
+ GCC_except_table6361
+ GCC_except_table6362
+ GCC_except_table6363
+ GCC_except_table6369
+ GCC_except_table6370
+ GCC_except_table6371
+ GCC_except_table6373
+ GCC_except_table6378
+ GCC_except_table6380
+ GCC_except_table6381
+ GCC_except_table6384
+ GCC_except_table6387
+ GCC_except_table6393
+ GCC_except_table6394
+ GCC_except_table6400
+ GCC_except_table6401
+ GCC_except_table6402
+ GCC_except_table6403
+ GCC_except_table6404
+ GCC_except_table6407
+ GCC_except_table6412
+ GCC_except_table6420
+ GCC_except_table6421
+ GCC_except_table6424
+ GCC_except_table6435
+ GCC_except_table6444
+ GCC_except_table6454
+ GCC_except_table6462
+ GCC_except_table6469
+ GCC_except_table6470
+ GCC_except_table6471
+ GCC_except_table6472
+ GCC_except_table6474
+ GCC_except_table6475
+ GCC_except_table6485
+ GCC_except_table6496
+ GCC_except_table6537
+ GCC_except_table6538
+ GCC_except_table6539
+ GCC_except_table6540
+ GCC_except_table6542
+ GCC_except_table6543
+ GCC_except_table6544
+ GCC_except_table6546
+ GCC_except_table6548
+ GCC_except_table6549
+ GCC_except_table6550
+ GCC_except_table6553
+ GCC_except_table6554
+ GCC_except_table6555
+ GCC_except_table6556
+ GCC_except_table6557
+ GCC_except_table6558
+ GCC_except_table6559
+ GCC_except_table6560
+ GCC_except_table6561
+ GCC_except_table6562
+ GCC_except_table6563
+ GCC_except_table6564
+ GCC_except_table6567
+ GCC_except_table6621
+ GCC_except_table6622
+ GCC_except_table6626
+ GCC_except_table6627
+ GCC_except_table6630
+ GCC_except_table6632
+ GCC_except_table6637
+ GCC_except_table6638
+ GCC_except_table6640
+ GCC_except_table6641
+ GCC_except_table6644
+ GCC_except_table6661
+ GCC_except_table6663
+ GCC_except_table6673
+ GCC_except_table6676
+ GCC_except_table6680
+ GCC_except_table6681
+ GCC_except_table6684
+ GCC_except_table6689
+ GCC_except_table6690
+ GCC_except_table6698
+ GCC_except_table6699
+ GCC_except_table6707
+ GCC_except_table6716
+ GCC_except_table6723
+ GCC_except_table6725
+ GCC_except_table6733
+ GCC_except_table6741
+ GCC_except_table6744
+ GCC_except_table6747
+ GCC_except_table6751
+ GCC_except_table6753
+ GCC_except_table6759
+ GCC_except_table6765
+ GCC_except_table6766
+ GCC_except_table6769
+ GCC_except_table6770
+ GCC_except_table6771
+ GCC_except_table6773
+ GCC_except_table6774
+ GCC_except_table6782
+ GCC_except_table6783
+ GCC_except_table6786
+ GCC_except_table6788
+ GCC_except_table6790
+ GCC_except_table6791
+ GCC_except_table6793
+ GCC_except_table6799
+ GCC_except_table6801
+ GCC_except_table6802
+ GCC_except_table6804
+ GCC_except_table6808
+ GCC_except_table6810
+ GCC_except_table6811
+ GCC_except_table6812
+ GCC_except_table6814
+ GCC_except_table6819
+ GCC_except_table6823
+ GCC_except_table6828
+ GCC_except_table6831
+ GCC_except_table6832
+ GCC_except_table6833
+ GCC_except_table6834
+ GCC_except_table6836
+ GCC_except_table6837
+ GCC_except_table6843
+ GCC_except_table6851
+ GCC_except_table6852
+ GCC_except_table6856
+ GCC_except_table6861
+ GCC_except_table6863
+ GCC_except_table6871
+ GCC_except_table6872
+ GCC_except_table6874
+ GCC_except_table6882
+ GCC_except_table6898
+ GCC_except_table6904
+ GCC_except_table6918
+ GCC_except_table6923
+ GCC_except_table6929
+ GCC_except_table6932
+ GCC_except_table6936
+ GCC_except_table6942
+ GCC_except_table6948
+ GCC_except_table6955
+ GCC_except_table6958
+ GCC_except_table6959
+ GCC_except_table6961
+ GCC_except_table6963
+ GCC_except_table6964
+ GCC_except_table6966
+ GCC_except_table6967
+ GCC_except_table6970
+ GCC_except_table6971
+ GCC_except_table6975
+ GCC_except_table6981
+ GCC_except_table6986
+ GCC_except_table6991
+ GCC_except_table6993
+ GCC_except_table6994
+ GCC_except_table6995
+ GCC_except_table6996
+ GCC_except_table6999
+ GCC_except_table7000
+ GCC_except_table7002
+ GCC_except_table7003
+ GCC_except_table7005
+ GCC_except_table7006
+ GCC_except_table7007
+ GCC_except_table7008
+ GCC_except_table7009
+ GCC_except_table7010
+ GCC_except_table7012
+ GCC_except_table7013
+ GCC_except_table7018
+ GCC_except_table7021
+ GCC_except_table7024
+ GCC_except_table7025
+ GCC_except_table7040
+ GCC_except_table7041
+ GCC_except_table7046
+ GCC_except_table730
+ GCC_except_table737
+ GCC_except_table743
+ GCC_except_table763
+ GCC_except_table765
+ GCC_except_table767
+ GCC_except_table769
+ GCC_except_table773
+ GCC_except_table775
+ GCC_except_table777
+ GCC_except_table779
+ GCC_except_table781
+ GCC_except_table783
+ GCC_except_table785
+ GCC_except_table787
+ GCC_except_table789
+ GCC_except_table791
+ GCC_except_table793
+ GCC_except_table795
+ GCC_except_table797
+ GCC_except_table799
+ GCC_except_table801
+ GCC_except_table812
+ GCC_except_table893
+ GCC_except_table918
+ GCC_except_table968
+ GCC_except_table987
+ _CFStringCreateByCombiningStrings
+ _CreateQWACBindingError
+ _OBJC_CLASS_$_JOSEHeader
+ _OBJC_CLASS_$_JOSEUnverifiedJWS
+ _OBJC_CLASS_$_SecAnalyticsAllowlist
+ _OBJC_CLASS_$_SecAnalyticsAllowlistFile
+ _OBJC_CLASS_$_TPMIDStableTrustedDeviceID
+ _OBJC_IVAR_$_OTMetricsSessionData._idMSTDLNotificationFlowID
+ _OBJC_IVAR_$_SecAnalyticsAllowlist._callsSinceReplacedCheck
+ _OBJC_IVAR_$_SecAnalyticsAllowlist._files
+ _OBJC_IVAR_$_SecAnalyticsAllowlist._loaded
+ _OBJC_IVAR_$_SecAnalyticsAllowlist._lock
+ _OBJC_IVAR_$_SecAnalyticsAllowlist._notifyToken
+ _OBJC_IVAR_$_SecAnalyticsAllowlist._publishedDirectory
+ _OBJC_IVAR_$_SecAnalyticsAllowlist._sources
+ _OBJC_IVAR_$_SecAnalyticsAllowlist._systemDirectory
+ _OBJC_IVAR_$_SecAnalyticsAllowlist._urls
+ _OBJC_IVAR_$_SecAnalyticsAllowlistFile._base
+ _OBJC_IVAR_$_SecAnalyticsAllowlistFile._contentVersion
+ _OBJC_IVAR_$_SecAnalyticsAllowlistFile._count
+ _OBJC_IVAR_$_SecAnalyticsAllowlistFile._fd
+ _OBJC_IVAR_$_SecAnalyticsAllowlistFile._kind
+ _OBJC_IVAR_$_SecAnalyticsAllowlistFile._offsets
+ _OBJC_IVAR_$_SecAnalyticsAllowlistFile._platform
+ _OBJC_IVAR_$_SecAnalyticsAllowlistFile._size
+ _OBJC_IVAR_$_SecAnalyticsAllowlistFile._strings
+ _OBJC_IVAR_$_SecAnalyticsAllowlistFile._stringsSize
+ _OBJC_IVAR_$_TPMIDStableTrustedDeviceID._machineID
+ _OBJC_IVAR_$_TPMIDStableTrustedDeviceID._stableID
+ _OBJC_METACLASS_$_SecAnalyticsAllowlist
+ _OBJC_METACLASS_$_SecAnalyticsAllowlistFile
+ _OBJC_METACLASS_$_TPMIDStableTrustedDeviceID
+ _SecAnalyticsAllowlistCodeSignStatusIsPlatformBinary
+ _SecAnalyticsAllowlistCurrentPlatform
+ _SecAnalyticsAllowlistSystemDirectory
+ _SecCertificateCopyPWSPublicKeyIdentifier
+ _SecItemCountAllWithAccessGroups
+ _SecKeyCopySystemKey.gsmakObjectIDBytes
+ _SecPolicyCreateEAPWithCompliancePolicy
+ _SecPolicyCreatePWSMessageKey
+ _SecPolicyCreateQWACTLSBinding
+ _SecPolicyCreateWithPropertiesWithError
+ _SecPolicyErrorMissingProperties
+ _SecPolicyRequiresName
+ _SecTrustCreateAndVerifyQWACTLSBinding
+ _SecTrustCreateAndVerifyQWACTLSBindingInternal
+ _SecTrustCreateAndVerifyQWACTLSBindingWithParameters
+ _ValidateJadesSignature
+ __OBJC_$_CLASS_METHODS_SecAnalyticsAllowlist
+ __OBJC_$_CLASS_METHODS_SecAnalyticsAllowlistFile
+ __OBJC_$_CLASS_METHODS_TPMIDStableTrustedDeviceID
+ __OBJC_$_CLASS_PROP_LIST_SecAnalyticsAllowlist
+ __OBJC_$_CLASS_PROP_LIST_TPMIDStableTrustedDeviceID
+ __OBJC_$_INSTANCE_METHODS_SecAnalyticsAllowlist
+ __OBJC_$_INSTANCE_METHODS_SecAnalyticsAllowlistFile
+ __OBJC_$_INSTANCE_METHODS_TPMIDStableTrustedDeviceID
+ __OBJC_$_INSTANCE_VARIABLES_SecAnalyticsAllowlist
+ __OBJC_$_INSTANCE_VARIABLES_SecAnalyticsAllowlistFile
+ __OBJC_$_INSTANCE_VARIABLES_TPMIDStableTrustedDeviceID
+ __OBJC_$_PROP_LIST_SecAnalyticsAllowlistFile
+ __OBJC_$_PROP_LIST_TPMIDStableTrustedDeviceID
+ __OBJC_CLASS_PROTOCOLS_$_TPMIDStableTrustedDeviceID
+ __OBJC_CLASS_RO_$_SecAnalyticsAllowlist
+ __OBJC_CLASS_RO_$_SecAnalyticsAllowlistFile
+ __OBJC_CLASS_RO_$_TPMIDStableTrustedDeviceID
+ __OBJC_METACLASS_RO_$_SecAnalyticsAllowlist
+ __OBJC_METACLASS_RO_$_SecAnalyticsAllowlistFile
+ __OBJC_METACLASS_RO_$_TPMIDStableTrustedDeviceID
+ __SecTrustQWACValidationEnabled.QWACValidationEnabled
+ __SecTrustQWACValidationEnabled.onceToken
+ __SecTrustShowFeatureStatus
+ __ZN8Security14MainMachOImageC2Ev
+ __ZN8Security14MainMachOImageD0Ev
+ __ZN8Security14MainMachOImageD1Ev
+ __ZN8Security9MachOBase12initCommandsEPK12load_command
+ __ZTIN8Security14MainMachOImageE
+ __ZTSN8Security14MainMachOImageE
+ __ZTVN8Security14MainMachOImageE
+ ___40+[SecAnalyticsAllowlist sharedAllowlist]_block_invoke
+ ___SecTrustCreateAndVerifyQWACTLSBinding_block_invoke
+ ____SecTrustQWACValidationEnabled_block_invoke
+ ___block_descriptor_65_e8_32s_e19_"NSDictionary"8?0ls32l8
+ ___count_all_with_access_groups_request_block_invoke
+ ___count_all_with_access_groups_request_block_invoke_2
+ ___getMetricSessionInfoClass_block_invoke
+ ___getThreadLocalClientKey_block_invoke
+ __oidAppleExtendedKeyUsageCodeSigningDev
+ _find_entry
+ _getMetricSessionInfoClass
+ _getMetricSessionInfoClass.softClass
+ _getThreadLocalClientKey.haveKey
+ _getThreadLocalClientKey.key
+ _getThreadLocalClientKey.onceToken
+ _has_valid_labels
+ _kSecItemCountNonSyncableLive
+ _kSecItemCountNonSyncableTombstone
+ _kSecItemCountSyncableLive
+ _kSecItemCountSyncableTombstone
+ _kSecPolicyApplePWSMessageKey
+ _kSecPolicyAppleQWACTLSBinding
+ _kSecPolicyCheckQWACTLSBinding
+ _kSecPolicyErrorMissingProperties
+ _kSecQWACTLSBindingErrorDomain
+ _notify_check
+ _objc_terminate
+ _oidAppleExtendedKeyUsageCodeSigningDev
+ _pwsPublicKeyNumber
+ _releaseThreadLocalClient
+ _set_error
+ _sharedAllowlist.once
+ _sharedAllowlist.shared
- +[TPMIDStableTrustedDeviceIDPair supportsSecureCoding]
- -[OTMetricsSessionData initWithFlowID:deviceSessionID:]
- -[TPMIDStableTrustedDeviceIDPair .cxx_destruct]
- -[TPMIDStableTrustedDeviceIDPair compare:]
- -[TPMIDStableTrustedDeviceIDPair description]
- -[TPMIDStableTrustedDeviceIDPair encodeWithCoder:]
- -[TPMIDStableTrustedDeviceIDPair hash]
- -[TPMIDStableTrustedDeviceIDPair initWithCoder:]
- -[TPMIDStableTrustedDeviceIDPair initWithMachineID:stableID:]
- -[TPMIDStableTrustedDeviceIDPair isEqual:]
- -[TPMIDStableTrustedDeviceIDPair isEqualToMIDStableTrustedDeviceIDPair:]
- -[TPMIDStableTrustedDeviceIDPair machineID]
- -[TPMIDStableTrustedDeviceIDPair stableID]
- GCC_except_table1012
- GCC_except_table1013
- GCC_except_table1040
- GCC_except_table1434
- GCC_except_table1440
- GCC_except_table1443
- GCC_except_table1446
- GCC_except_table1449
- GCC_except_table1452
- GCC_except_table1455
- GCC_except_table1458
- GCC_except_table1923
- GCC_except_table1925
- GCC_except_table1938
- GCC_except_table1980
- GCC_except_table2016
- GCC_except_table2018
- GCC_except_table2024
- GCC_except_table2029
- GCC_except_table2119
- GCC_except_table2137
- GCC_except_table2263
- GCC_except_table2273
- GCC_except_table2289
- GCC_except_table2291
- GCC_except_table2297
- GCC_except_table2302
- GCC_except_table2307
- GCC_except_table2312
- GCC_except_table2318
- GCC_except_table2324
- GCC_except_table2329
- GCC_except_table2335
- GCC_except_table2337
- GCC_except_table2370
- GCC_except_table2372
- GCC_except_table2420
- GCC_except_table2421
- GCC_except_table2422
- GCC_except_table2423
- GCC_except_table2691
- GCC_except_table2711
- GCC_except_table2714
- GCC_except_table2719
- GCC_except_table2720
- GCC_except_table3060
- GCC_except_table3089
- GCC_except_table3153
- GCC_except_table3156
- GCC_except_table3163
- GCC_except_table3166
- GCC_except_table3271
- GCC_except_table3273
- GCC_except_table3293
- GCC_except_table3296
- GCC_except_table3303
- GCC_except_table3542
- GCC_except_table3593
- GCC_except_table3598
- GCC_except_table3614
- GCC_except_table3622
- GCC_except_table3629
- GCC_except_table3641
- GCC_except_table3675
- GCC_except_table3687
- GCC_except_table3703
- GCC_except_table3707
- GCC_except_table3711
- GCC_except_table3726
- GCC_except_table3739
- GCC_except_table3740
- GCC_except_table3845
- GCC_except_table3848
- GCC_except_table3911
- GCC_except_table3916
- GCC_except_table3922
- GCC_except_table3923
- GCC_except_table3947
- GCC_except_table3948
- GCC_except_table4418
- GCC_except_table4422
- GCC_except_table4428
- GCC_except_table4435
- GCC_except_table4441
- GCC_except_table4445
- GCC_except_table4446
- GCC_except_table4470
- GCC_except_table4472
- GCC_except_table4476
- GCC_except_table4479
- GCC_except_table4486
- GCC_except_table4495
- GCC_except_table4498
- GCC_except_table4501
- GCC_except_table4503
- GCC_except_table4507
- GCC_except_table4510
- GCC_except_table4520
- GCC_except_table4527
- GCC_except_table4530
- GCC_except_table4603
- GCC_except_table4616
- GCC_except_table4619
- GCC_except_table4620
- GCC_except_table4642
- GCC_except_table4646
- GCC_except_table4649
- GCC_except_table4653
- GCC_except_table4674
- GCC_except_table4675
- GCC_except_table4676
- GCC_except_table4677
- GCC_except_table4678
- GCC_except_table4679
- GCC_except_table4680
- GCC_except_table4681
- GCC_except_table4752
- GCC_except_table4764
- GCC_except_table4768
- GCC_except_table487
- GCC_except_table4879
- GCC_except_table5003
- GCC_except_table5004
- GCC_except_table5010
- GCC_except_table5015
- GCC_except_table5017
- GCC_except_table5019
- GCC_except_table5021
- GCC_except_table5023
- GCC_except_table5025
- GCC_except_table5027
- GCC_except_table5156
- GCC_except_table5159
- GCC_except_table5161
- GCC_except_table5163
- GCC_except_table5166
- GCC_except_table5169
- GCC_except_table5171
- GCC_except_table567
- GCC_except_table5892
- GCC_except_table5901
- GCC_except_table5903
- GCC_except_table5905
- GCC_except_table5907
- GCC_except_table6034
- GCC_except_table6042
- GCC_except_table6048
- GCC_except_table6061
- GCC_except_table6063
- GCC_except_table6066
- GCC_except_table6068
- GCC_except_table6077
- GCC_except_table6079
- GCC_except_table6080
- GCC_except_table6086
- GCC_except_table6088
- GCC_except_table6092
- GCC_except_table6093
- GCC_except_table6094
- GCC_except_table6096
- GCC_except_table6100
- GCC_except_table6105
- GCC_except_table6106
- GCC_except_table611
- GCC_except_table6143
- GCC_except_table6144
- GCC_except_table6150
- GCC_except_table6151
- GCC_except_table6165
- GCC_except_table6166
- GCC_except_table6167
- GCC_except_table6179
- GCC_except_table6182
- GCC_except_table6184
- GCC_except_table6186
- GCC_except_table6187
- GCC_except_table6188
- GCC_except_table6189
- GCC_except_table6190
- GCC_except_table6211
- GCC_except_table6212
- GCC_except_table6214
- GCC_except_table6217
- GCC_except_table6222
- GCC_except_table6223
- GCC_except_table6224
- GCC_except_table6229
- GCC_except_table6286
- GCC_except_table6288
- GCC_except_table6292
- GCC_except_table6300
- GCC_except_table6301
- GCC_except_table6302
- GCC_except_table6303
- GCC_except_table6305
- GCC_except_table6306
- GCC_except_table6307
- GCC_except_table6308
- GCC_except_table6312
- GCC_except_table6313
- GCC_except_table6314
- GCC_except_table6315
- GCC_except_table6317
- GCC_except_table6322
- GCC_except_table6323
- GCC_except_table6324
- GCC_except_table6325
- GCC_except_table6328
- GCC_except_table6332
- GCC_except_table6333
- GCC_except_table6337
- GCC_except_table6338
- GCC_except_table6345
- GCC_except_table6346
- GCC_except_table6347
- GCC_except_table6351
- GCC_except_table6365
- GCC_except_table6383
- GCC_except_table6390
- GCC_except_table6398
- GCC_except_table6399
- GCC_except_table6406
- GCC_except_table6413
- GCC_except_table6414
- GCC_except_table6415
- GCC_except_table6416
- GCC_except_table6418
- GCC_except_table6419
- GCC_except_table6426
- GCC_except_table6429
- GCC_except_table6430
- GCC_except_table6431
- GCC_except_table6434
- GCC_except_table6440
- GCC_except_table6443
- GCC_except_table6449
- GCC_except_table6451
- GCC_except_table6460
- GCC_except_table6481
- GCC_except_table6483
- GCC_except_table6484
- GCC_except_table6488
- GCC_except_table6492
- GCC_except_table6493
- GCC_except_table6497
- GCC_except_table6498
- GCC_except_table6500
- GCC_except_table6503
- GCC_except_table6504
- GCC_except_table6506
- GCC_except_table6508
- GCC_except_table6509
- GCC_except_table6510
- GCC_except_table6512
- GCC_except_table6513
- GCC_except_table6514
- GCC_except_table6515
- GCC_except_table6517
- GCC_except_table6518
- GCC_except_table6520
- GCC_except_table6521
- GCC_except_table6523
- GCC_except_table6530
- GCC_except_table6531
- GCC_except_table6578
- GCC_except_table6581
- GCC_except_table6582
- GCC_except_table6583
- GCC_except_table6584
- GCC_except_table6585
- GCC_except_table6588
- GCC_except_table6602
- GCC_except_table6605
- GCC_except_table6611
- GCC_except_table6614
- GCC_except_table6617
- GCC_except_table6620
- GCC_except_table6651
- GCC_except_table6659
- GCC_except_table6660
- GCC_except_table6669
- GCC_except_table6677
- GCC_except_table6682
- GCC_except_table6688
- GCC_except_table6693
- GCC_except_table6697
- GCC_except_table6703
- GCC_except_table6706
- GCC_except_table6709
- GCC_except_table6710
- GCC_except_table6713
- GCC_except_table6717
- GCC_except_table6718
- GCC_except_table6727
- GCC_except_table6730
- GCC_except_table6732
- GCC_except_table6734
- GCC_except_table6735
- GCC_except_table6736
- GCC_except_table6737
- GCC_except_table6740
- GCC_except_table6743
- GCC_except_table6745
- GCC_except_table6746
- GCC_except_table6748
- GCC_except_table6752
- GCC_except_table6754
- GCC_except_table6755
- GCC_except_table6756
- GCC_except_table6757
- GCC_except_table6758
- GCC_except_table6763
- GCC_except_table6767
- GCC_except_table6772
- GCC_except_table6775
- GCC_except_table6776
- GCC_except_table6777
- GCC_except_table6778
- GCC_except_table6780
- GCC_except_table6781
- GCC_except_table6784
- GCC_except_table6785
- GCC_except_table6787
- GCC_except_table6795
- GCC_except_table6800
- GCC_except_table6807
- GCC_except_table6815
- GCC_except_table6816
- GCC_except_table6817
- GCC_except_table6822
- GCC_except_table6826
- GCC_except_table6842
- GCC_except_table6845
- GCC_except_table6846
- GCC_except_table6847
- GCC_except_table6862
- GCC_except_table6867
- GCC_except_table6876
- GCC_except_table6880
- GCC_except_table6883
- GCC_except_table6886
- GCC_except_table6890
- GCC_except_table6891
- GCC_except_table6892
- GCC_except_table6894
- GCC_except_table6895
- GCC_except_table6899
- GCC_except_table6900
- GCC_except_table6905
- GCC_except_table6907
- GCC_except_table6908
- GCC_except_table6909
- GCC_except_table6910
- GCC_except_table6911
- GCC_except_table6914
- GCC_except_table6915
- GCC_except_table6919
- GCC_except_table6930
- GCC_except_table6935
- GCC_except_table6937
- GCC_except_table6938
- GCC_except_table6940
- GCC_except_table6943
- GCC_except_table6944
- GCC_except_table6949
- GCC_except_table6954
- GCC_except_table6968
- GCC_except_table6969
- GCC_except_table6984
- GCC_except_table6985
- GCC_except_table729
- GCC_except_table735
- GCC_except_table739
- GCC_except_table760
- GCC_except_table764
- GCC_except_table766
- GCC_except_table768
- GCC_except_table770
- GCC_except_table774
- GCC_except_table776
- GCC_except_table778
- GCC_except_table780
- GCC_except_table782
- GCC_except_table784
- GCC_except_table786
- GCC_except_table788
- GCC_except_table790
- GCC_except_table792
- GCC_except_table794
- GCC_except_table796
- GCC_except_table798
- GCC_except_table800
- GCC_except_table809
- GCC_except_table891
- GCC_except_table916
- GCC_except_table966
- GCC_except_table985
- _OBJC_CLASS_$_TPMIDStableTrustedDeviceIDPair
- _OBJC_IVAR_$_TPMIDStableTrustedDeviceIDPair._machineID
- _OBJC_IVAR_$_TPMIDStableTrustedDeviceIDPair._stableID
- _OBJC_METACLASS_$_TPMIDStableTrustedDeviceIDPair
- _SecPolicyCreateQWAC
- _SecSecurityClientGet.onceTokenThreadLocalClient
- _SecSecurityClientGet.onceTokenThreadLocalClient$tlv$init
- __OBJC_$_CLASS_METHODS_TPMIDStableTrustedDeviceIDPair
- __OBJC_$_CLASS_PROP_LIST_TPMIDStableTrustedDeviceIDPair
- __OBJC_$_INSTANCE_METHODS_TPMIDStableTrustedDeviceIDPair
- __OBJC_$_INSTANCE_VARIABLES_TPMIDStableTrustedDeviceIDPair
- __OBJC_$_PROP_LIST_TPMIDStableTrustedDeviceIDPair
- __OBJC_CLASS_PROTOCOLS_$_TPMIDStableTrustedDeviceIDPair
- __OBJC_CLASS_RO_$_TPMIDStableTrustedDeviceIDPair
- __OBJC_METACLASS_RO_$_TPMIDStableTrustedDeviceIDPair
- __ZN8Security12Architecture5localEv
- ___SecSecurityClientGet_block_invoke_2
- ___getkSecurityRTCEventCategoryAccountDataAccessRecoverySymbolLoc_block_invoke
- __tlv_bootstrap
- _getkSecurityRTCEventCategoryAccountDataAccessRecovery
- _getkSecurityRTCEventCategoryAccountDataAccessRecoverySymbolLoc.ptr
- _threadLocalClient
- _threadLocalClient$tlv$init
CStrings:
+ "%s has an invalid size"
+ "%s is not a regular file"
+ "/System/Library/Security/Certificates.bundle"
+ "/private/var/protected/trustd/SharedAssets"
+ "0.4.0.194112.1.6"
+ "0.4.0.194115.1.0"
+ "1.2.840.113635.100.1.133"
+ "1.2.840.113635.100.1.136"
+ "1.2.840.113635.100.4.1.2"
+ "1.2.840.113635.100.6.1.29.1"
+ "1.2.840.113635.100.6.1.29.2"
+ "1.2.840.113635.100.6.1.29.3"
+ "2.5.29.2026.11"
+ "<MIDStableTrustedDeviceID: machineID=%@, stableID=%@>"
+ "AnalyticsAllowlist_Apps.bin"
+ "AnalyticsAllowlist_Apps_%@.bin"
+ "AnalyticsAllowlist_Domains.bin"
+ "Certificate is not a qualified web certificate for TLS certificate binding"
+ "Class getMetricSessionInfoClass(void)_block_invoke"
+ "ES384"
+ "ES512"
+ "MetricSessionInfo"
+ "PWSMessageKey"
+ "QWACTLSBinding"
+ "RS256"
+ "RS384"
+ "RS512"
+ "SecAccessGroupsSetCurrent releasing thread local access groups"
+ "SecItemCountAllWithAccessGroups"
+ "SecPolicyErrorMissingProperties"
+ "TLS-Certificate-Binding-v1"
+ "accessGroups must not be NULL"
+ "app identifier"
+ "bad magic"
+ "com.apple.security.analytics-allowlist"
+ "com.apple.security.qwac-tls-binding"
+ "com.apple.security.qwac-tls-binding.verify"
+ "com.apple.trustd.asset-updated"
+ "crit"
+ "domain list must have platform 0"
+ "elapsed_ms"
+ "empty list has strings"
+ "entries cover %u bytes, string area is %u"
+ "entries without strings"
+ "entry %u: not a valid %s"
+ "entry %u: not greater than the entry before it"
+ "entry %u: not terminated inside the string area"
+ "entry %u: offset is %u, expected %u"
+ "error_code"
+ "exp"
+ "file size does not match header"
+ "fstat %s failed"
+ "iOS"
+ "iat"
+ "idMSTDLNotificationFlowID"
+ "invalid crit header"
+ "invalid cty header"
+ "invalid header formats"
+ "invalid header names"
+ "mmap %s failed"
+ "no usable public key"
+ "nonSyncableLive"
+ "nonSyncableTombstone"
+ "not a file URL"
+ "open %s failed"
+ "policy \"%@\" could not be created from the given properties"
+ "policy \"%@\" is missing required properties: %@"
+ "policy \"%@\" is unsupported or requires additional inputs"
+ "policy \"%@\" requires a string value for the %@ property"
+ "policy identifier is not a string"
+ "reserved field is not zero"
+ "sigD"
+ "signature verification failed"
+ "string area is not terminated"
+ "string area too large"
+ "syncableLive"
+ "syncableTombstone"
+ "tlsTrust is missing hostname"
+ "too many entries"
+ "unable to parse JWS"
+ "unable to parse certificate"
+ "underlying_error_code"
+ "underlying_error_domain"
+ "unknown kind requested"
+ "unknown platform"
+ "unsupported format version"
+ "unsupported or incompatible alg"
+ "wrong kind"
+ "wrong platform"
+ "x5t#S256"
- "<MIDStableIDPair: machineID=%@, stableID=%@>"
- "NSNumber *getkSecurityRTCEventCategoryAccountDataAccessRecovery(void)"
- "SecAccessGroupsSetCurrent releasing threadLocalClient access groups"
- "kSecurityRTCEventCategoryAccountDataAccessRecovery"
```
