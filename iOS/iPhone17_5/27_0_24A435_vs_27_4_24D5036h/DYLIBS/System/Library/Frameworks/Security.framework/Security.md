## Security

> `/System/Library/Frameworks/Security.framework/Security`

```diff

-62460.2.3.0.0
-  __TEXT.__text: 0x1815bc
+62460.80.43.0.0
+  __TEXT.__text: 0x18594c
   __TEXT.__lazy_helpers: 0x54
-  __TEXT.__objc_methlist: 0x67bc
-  __TEXT.__const: 0x1b9d0
+  __TEXT.__objc_methlist: 0x695c
+  __TEXT.__const: 0x1ba30
   __TEXT.__dlopen_cstrs: 0xbc
-  __TEXT.__cstring: 0x19482
-  __TEXT.__gcc_except_tab: 0x7d8c
-  __TEXT.__oslogstring: 0xf8d9
+  __TEXT.__cstring: 0x19ce4
+  __TEXT.__gcc_except_tab: 0x7ea0
+  __TEXT.__oslogstring: 0xf978
   __TEXT.__ustring: 0x406
   __TEXT.__dof_codesign: 0x1f2c
   __TEXT.__dof_security_: 0x325
-  __TEXT.__unwind_info: 0x5fd8
+  __TEXT.__unwind_info: 0x60a8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x15360
-  __DATA_CONST.__objc_classlist: 0x350
+  __DATA_CONST.__const: 0x15468
+  __DATA_CONST.__objc_classlist: 0x360
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x100
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0x34c8
+  __DATA_CONST.__objc_selrefs: 0x35f8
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
+  __AUTH_CONST.__cfstring: 0x18280
+  __AUTH_CONST.__objc_const: 0xaa58
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__lazy_load_got: 0x8
-  __AUTH_CONST.__objc_arrayobj: 0x120
+  __AUTH_CONST.__objc_arrayobj: 0x168
   __AUTH_CONST.__objc_intobj: 0x168
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x1ff8
-  __AUTH.__objc_data: 0x1f90
+  __AUTH_CONST.__auth_got: 0x2028
+  __AUTH.__objc_data: 0x2030
   __AUTH.__data: 0x1488
-  __AUTH.__thread_vars: 0x30
-  __AUTH.__thread_bss: 0x48
-  __DATA.__objc_ivar: 0x670
+  __DATA.__objc_ivar: 0x6c4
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
-  UUID: 390737C4-C925-307C-9FE0-2790DEF425F2
-  Functions: 7134
-  Symbols:   13668
-  CStrings:  5755
+  UUID: C94BE69B-FF81-3180-82BF-02109BB339B1
+  Functions: 7197
+  Symbols:   13800
+  CStrings:  5856
 
Symbols:
+ +[SecAnalyticsAllowlist currentProcessIsPlatformBinary]
+ +[SecAnalyticsAllowlist sharedAllowlist]
+ +[SecAnalyticsAllowlistFile fileAtURL:kind:platform:error:]
+ +[TPMIDStableTrustedDeviceID supportsSecureCoding]
+ -[OTMetricsSessionData idMSTDLNotificationFlowID]
+ -[OTMetricsSessionData initWithFlowID:deviceSessionID:idMSTDLNotificationFlowID:]
+ -[SFAnalyticsSQLiteStore initWithPath:schema:]
+ -[SFSQLite allowsAttach]
+ -[SFSQLite setAllowsAttach:]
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
+ GCC_except_table1017
+ GCC_except_table1018
+ GCC_except_table1045
+ GCC_except_table133
+ GCC_except_table1441
+ GCC_except_table1447
+ GCC_except_table1450
+ GCC_except_table1453
+ GCC_except_table1456
+ GCC_except_table1459
+ GCC_except_table1462
+ GCC_except_table1465
+ GCC_except_table1930
+ GCC_except_table1932
+ GCC_except_table1934
+ GCC_except_table1936
+ GCC_except_table1940
+ GCC_except_table1945
+ GCC_except_table1949
+ GCC_except_table1987
+ GCC_except_table2023
+ GCC_except_table2025
+ GCC_except_table2031
+ GCC_except_table2036
+ GCC_except_table2126
+ GCC_except_table2144
+ GCC_except_table2270
+ GCC_except_table2274
+ GCC_except_table2278
+ GCC_except_table2280
+ GCC_except_table2282
+ GCC_except_table2296
+ GCC_except_table2298
+ GCC_except_table2304
+ GCC_except_table2306
+ GCC_except_table231
+ GCC_except_table2314
+ GCC_except_table2319
+ GCC_except_table2325
+ GCC_except_table2331
+ GCC_except_table2336
+ GCC_except_table2342
+ GCC_except_table2344
+ GCC_except_table2346
+ GCC_except_table2348
+ GCC_except_table2350
+ GCC_except_table2352
+ GCC_except_table2354
+ GCC_except_table2356
+ GCC_except_table2358
+ GCC_except_table2360
+ GCC_except_table2362
+ GCC_except_table2364
+ GCC_except_table2366
+ GCC_except_table2368
+ GCC_except_table2374
+ GCC_except_table2377
+ GCC_except_table2379
+ GCC_except_table2428
+ GCC_except_table2429
+ GCC_except_table2430
+ GCC_except_table2431
+ GCC_except_table2699
+ GCC_except_table2722
+ GCC_except_table2727
+ GCC_except_table2728
+ GCC_except_table297
+ GCC_except_table3068
+ GCC_except_table3097
+ GCC_except_table3161
+ GCC_except_table3164
+ GCC_except_table3171
+ GCC_except_table3174
+ GCC_except_table3279
+ GCC_except_table3281
+ GCC_except_table3301
+ GCC_except_table3304
+ GCC_except_table3308
+ GCC_except_table3311
+ GCC_except_table3584
+ GCC_except_table3635
+ GCC_except_table3640
+ GCC_except_table3656
+ GCC_except_table3664
+ GCC_except_table3671
+ GCC_except_table3683
+ GCC_except_table3717
+ GCC_except_table3729
+ GCC_except_table3745
+ GCC_except_table3749
+ GCC_except_table3753
+ GCC_except_table3768
+ GCC_except_table3781
+ GCC_except_table3782
+ GCC_except_table3887
+ GCC_except_table3890
+ GCC_except_table3953
+ GCC_except_table3958
+ GCC_except_table3964
+ GCC_except_table3965
+ GCC_except_table3989
+ GCC_except_table3990
+ GCC_except_table424
+ GCC_except_table4462
+ GCC_except_table4466
+ GCC_except_table4485
+ GCC_except_table4489
+ GCC_except_table4490
+ GCC_except_table4514
+ GCC_except_table4516
+ GCC_except_table4523
+ GCC_except_table4529
+ GCC_except_table4533
+ GCC_except_table4542
+ GCC_except_table4545
+ GCC_except_table4548
+ GCC_except_table4550
+ GCC_except_table4554
+ GCC_except_table4557
+ GCC_except_table4562
+ GCC_except_table4565
+ GCC_except_table4567
+ GCC_except_table4571
+ GCC_except_table4574
+ GCC_except_table4577
+ GCC_except_table4650
+ GCC_except_table4663
+ GCC_except_table4666
+ GCC_except_table4667
+ GCC_except_table4689
+ GCC_except_table4693
+ GCC_except_table4696
+ GCC_except_table4700
+ GCC_except_table4705
+ GCC_except_table4721
+ GCC_except_table4722
+ GCC_except_table4723
+ GCC_except_table4724
+ GCC_except_table4725
+ GCC_except_table4726
+ GCC_except_table4727
+ GCC_except_table4728
+ GCC_except_table4799
+ GCC_except_table4811
+ GCC_except_table4815
+ GCC_except_table491
+ GCC_except_table4926
+ GCC_except_table5050
+ GCC_except_table5051
+ GCC_except_table5057
+ GCC_except_table5062
+ GCC_except_table5064
+ GCC_except_table5066
+ GCC_except_table5068
+ GCC_except_table5070
+ GCC_except_table5072
+ GCC_except_table5074
+ GCC_except_table5203
+ GCC_except_table5206
+ GCC_except_table5208
+ GCC_except_table5210
+ GCC_except_table5213
+ GCC_except_table5216
+ GCC_except_table5218
+ GCC_except_table5430
+ GCC_except_table5433
+ GCC_except_table571
+ GCC_except_table5950
+ GCC_except_table5959
+ GCC_except_table5961
+ GCC_except_table5963
+ GCC_except_table5965
+ GCC_except_table6102
+ GCC_except_table6108
+ GCC_except_table6123
+ GCC_except_table6126
+ GCC_except_table6128
+ GCC_except_table6137
+ GCC_except_table6139
+ GCC_except_table6140
+ GCC_except_table615
+ GCC_except_table6152
+ GCC_except_table6153
+ GCC_except_table6154
+ GCC_except_table6155
+ GCC_except_table6156
+ GCC_except_table6160
+ GCC_except_table6161
+ GCC_except_table6181
+ GCC_except_table6203
+ GCC_except_table6205
+ GCC_except_table6206
+ GCC_except_table6208
+ GCC_except_table6209
+ GCC_except_table6210
+ GCC_except_table6225
+ GCC_except_table6226
+ GCC_except_table6227
+ GCC_except_table6239
+ GCC_except_table6242
+ GCC_except_table6244
+ GCC_except_table6246
+ GCC_except_table6247
+ GCC_except_table6248
+ GCC_except_table6249
+ GCC_except_table6250
+ GCC_except_table6267
+ GCC_except_table6274
+ GCC_except_table6277
+ GCC_except_table6280
+ GCC_except_table6282
+ GCC_except_table6285
+ GCC_except_table6287
+ GCC_except_table6342
+ GCC_except_table6349
+ GCC_except_table6355
+ GCC_except_table6362
+ GCC_except_table6363
+ GCC_except_table6366
+ GCC_except_table6369
+ GCC_except_table6370
+ GCC_except_table6371
+ GCC_except_table6375
+ GCC_except_table6376
+ GCC_except_table6377
+ GCC_except_table6378
+ GCC_except_table6380
+ GCC_except_table6385
+ GCC_except_table6386
+ GCC_except_table6387
+ GCC_except_table6391
+ GCC_except_table6394
+ GCC_except_table6395
+ GCC_except_table6396
+ GCC_except_table6400
+ GCC_except_table6401
+ GCC_except_table6407
+ GCC_except_table6408
+ GCC_except_table6409
+ GCC_except_table6410
+ GCC_except_table6411
+ GCC_except_table6427
+ GCC_except_table6428
+ GCC_except_table6442
+ GCC_except_table6452
+ GCC_except_table6453
+ GCC_except_table6461
+ GCC_except_table6462
+ GCC_except_table6469
+ GCC_except_table6476
+ GCC_except_table6477
+ GCC_except_table6478
+ GCC_except_table6479
+ GCC_except_table6489
+ GCC_except_table6544
+ GCC_except_table6545
+ GCC_except_table6546
+ GCC_except_table6547
+ GCC_except_table6549
+ GCC_except_table6550
+ GCC_except_table6553
+ GCC_except_table6555
+ GCC_except_table6556
+ GCC_except_table6557
+ GCC_except_table6558
+ GCC_except_table6560
+ GCC_except_table6561
+ GCC_except_table6562
+ GCC_except_table6563
+ GCC_except_table6564
+ GCC_except_table6567
+ GCC_except_table6575
+ GCC_except_table6580
+ GCC_except_table6593
+ GCC_except_table6594
+ GCC_except_table6631
+ GCC_except_table6632
+ GCC_except_table6636
+ GCC_except_table6637
+ GCC_except_table6640
+ GCC_except_table6641
+ GCC_except_table6644
+ GCC_except_table6645
+ GCC_except_table6646
+ GCC_except_table6647
+ GCC_except_table6648
+ GCC_except_table6649
+ GCC_except_table6650
+ GCC_except_table6665
+ GCC_except_table6668
+ GCC_except_table6674
+ GCC_except_table6680
+ GCC_except_table6683
+ GCC_except_table6687
+ GCC_except_table6692
+ GCC_except_table6696
+ GCC_except_table6698
+ GCC_except_table6702
+ GCC_except_table6705
+ GCC_except_table6721
+ GCC_except_table6722
+ GCC_except_table6723
+ GCC_except_table6733
+ GCC_except_table6751
+ GCC_except_table6760
+ GCC_except_table6766
+ GCC_except_table6769
+ GCC_except_table6773
+ GCC_except_table6789
+ GCC_except_table6790
+ GCC_except_table6793
+ GCC_except_table6797
+ GCC_except_table6798
+ GCC_except_table6799
+ GCC_except_table6801
+ GCC_except_table6803
+ GCC_except_table6806
+ GCC_except_table6808
+ GCC_except_table6809
+ GCC_except_table6811
+ GCC_except_table6812
+ GCC_except_table6819
+ GCC_except_table6820
+ GCC_except_table6821
+ GCC_except_table6825
+ GCC_except_table6830
+ GCC_except_table6835
+ GCC_except_table6838
+ GCC_except_table6839
+ GCC_except_table6843
+ GCC_except_table6844
+ GCC_except_table6855
+ GCC_except_table6857
+ GCC_except_table6858
+ GCC_except_table6859
+ GCC_except_table6863
+ GCC_except_table6868
+ GCC_except_table6870
+ GCC_except_table6879
+ GCC_except_table6881
+ GCC_except_table6885
+ GCC_except_table6889
+ GCC_except_table6904
+ GCC_except_table6913
+ GCC_except_table6932
+ GCC_except_table6936
+ GCC_except_table6941
+ GCC_except_table6955
+ GCC_except_table6958
+ GCC_except_table6959
+ GCC_except_table6960
+ GCC_except_table6963
+ GCC_except_table6964
+ GCC_except_table6966
+ GCC_except_table6971
+ GCC_except_table6972
+ GCC_except_table6973
+ GCC_except_table6974
+ GCC_except_table6975
+ GCC_except_table6978
+ GCC_except_table6979
+ GCC_except_table6983
+ GCC_except_table6988
+ GCC_except_table6993
+ GCC_except_table6997
+ GCC_except_table6998
+ GCC_except_table7000
+ GCC_except_table7001
+ GCC_except_table7002
+ GCC_except_table7003
+ GCC_except_table7006
+ GCC_except_table7007
+ GCC_except_table7009
+ GCC_except_table7010
+ GCC_except_table7012
+ GCC_except_table7013
+ GCC_except_table7014
+ GCC_except_table7015
+ GCC_except_table7016
+ GCC_except_table7017
+ GCC_except_table7019
+ GCC_except_table7020
+ GCC_except_table7025
+ GCC_except_table7028
+ GCC_except_table7031
+ GCC_except_table7032
+ GCC_except_table7047
+ GCC_except_table7048
+ GCC_except_table7053
+ GCC_except_table733
+ GCC_except_table743
+ GCC_except_table744
+ GCC_except_table745
+ GCC_except_table746
+ GCC_except_table765
+ GCC_except_table775
+ GCC_except_table802
+ GCC_except_table804
+ GCC_except_table813
+ GCC_except_table814
+ GCC_except_table815
+ GCC_except_table896
+ GCC_except_table921
+ GCC_except_table971
+ GCC_except_table990
+ _CFStringCreateByCombiningStrings
+ _CreateQWACBindingError
+ _DERNumRSAPubKeyPKCS1ItemSpecs
+ _DERRSAPubKeyPKCS1ItemSpecs
+ _OBJC_CLASS_$_JOSEHeader
+ _OBJC_CLASS_$_JOSEUnverifiedJWS
+ _OBJC_CLASS_$_SecAnalyticsAllowlist
+ _OBJC_CLASS_$_SecAnalyticsAllowlistFile
+ _OBJC_CLASS_$_TPMIDStableTrustedDeviceID
+ _OBJC_IVAR_$_OTMetricsSessionData._idMSTDLNotificationFlowID
+ _OBJC_IVAR_$_SFSQLite._allowsAttach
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
+ _SFSQLiteDenyAttachAuthorizer
+ _SecAnalyticsAllowlistCodeSignStatusIsPlatformBinary
+ _SecAnalyticsAllowlistCurrentPlatform
+ _SecAnalyticsAllowlistSystemDirectory
+ _SecCertificateCopyPWSPublicKeyIdentifier
+ _SecCreateSignedCertificateTimestampsArrayFromSerializedSCTList
+ _SecDecodeSignedCertificateTimestamp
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
+ _copySignedCertificateTimestampsFromExtensionValue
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
+ _sqlite3_free
+ _sqlite3_mprintf
+ _sqlite3_set_authorizer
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
- GCC_except_table130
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
- GCC_except_table1927
- GCC_except_table1929
- GCC_except_table1931
- GCC_except_table1933
- GCC_except_table1942
- GCC_except_table1980
- GCC_except_table2016
- GCC_except_table2018
- GCC_except_table2024
- GCC_except_table2029
- GCC_except_table2119
- GCC_except_table2137
- GCC_except_table2263
- GCC_except_table2267
- GCC_except_table2271
- GCC_except_table2273
- GCC_except_table2275
- GCC_except_table228
- GCC_except_table2289
- GCC_except_table2291
- GCC_except_table2295
- GCC_except_table2297
- GCC_except_table2299
- GCC_except_table2312
- GCC_except_table2318
- GCC_except_table2322
- GCC_except_table2324
- GCC_except_table2335
- GCC_except_table2337
- GCC_except_table2339
- GCC_except_table2341
- GCC_except_table2343
- GCC_except_table2345
- GCC_except_table2347
- GCC_except_table2349
- GCC_except_table2351
- GCC_except_table2353
- GCC_except_table2355
- GCC_except_table2357
- GCC_except_table2359
- GCC_except_table2361
- GCC_except_table2363
- GCC_except_table2365
- GCC_except_table2367
- GCC_except_table2420
- GCC_except_table2421
- GCC_except_table2422
- GCC_except_table2423
- GCC_except_table2691
- GCC_except_table2711
- GCC_except_table2714
- GCC_except_table2720
- GCC_except_table294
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
- GCC_except_table3300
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
- GCC_except_table421
- GCC_except_table4418
- GCC_except_table4422
- GCC_except_table4428
- GCC_except_table4435
- GCC_except_table4441
- GCC_except_table4445
- GCC_except_table4446
- GCC_except_table4457
- GCC_except_table4470
- GCC_except_table4476
- GCC_except_table4486
- GCC_except_table4495
- GCC_except_table4498
- GCC_except_table4503
- GCC_except_table4507
- GCC_except_table4510
- GCC_except_table4515
- GCC_except_table4518
- GCC_except_table4524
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
- GCC_except_table4658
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
- GCC_except_table6095
- GCC_except_table6096
- GCC_except_table6100
- GCC_except_table6101
- GCC_except_table6105
- GCC_except_table6106
- GCC_except_table611
- GCC_except_table6119
- GCC_except_table6143
- GCC_except_table6144
- GCC_except_table6145
- GCC_except_table6149
- GCC_except_table6150
- GCC_except_table6151
- GCC_except_table6167
- GCC_except_table6182
- GCC_except_table6184
- GCC_except_table6186
- GCC_except_table6187
- GCC_except_table6188
- GCC_except_table6189
- GCC_except_table6190
- GCC_except_table6212
- GCC_except_table6214
- GCC_except_table6217
- GCC_except_table6219
- GCC_except_table6222
- GCC_except_table6223
- GCC_except_table6224
- GCC_except_table6229
- GCC_except_table6237
- GCC_except_table6240
- GCC_except_table6243
- GCC_except_table6270
- GCC_except_table6279
- GCC_except_table6288
- GCC_except_table6299
- GCC_except_table6301
- GCC_except_table6302
- GCC_except_table6305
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
- GCC_except_table6326
- GCC_except_table6328
- GCC_except_table6331
- GCC_except_table6332
- GCC_except_table6337
- GCC_except_table6344
- GCC_except_table6345
- GCC_except_table6346
- GCC_except_table6347
- GCC_except_table6348
- GCC_except_table6356
- GCC_except_table6379
- GCC_except_table6382
- GCC_except_table6383
- GCC_except_table6390
- GCC_except_table6398
- GCC_except_table6399
- GCC_except_table6406
- GCC_except_table6413
- GCC_except_table6415
- GCC_except_table6416
- GCC_except_table6418
- GCC_except_table6426
- GCC_except_table6429
- GCC_except_table6430
- GCC_except_table6434
- GCC_except_table6438
- GCC_except_table6439
- GCC_except_table6440
- GCC_except_table6443
- GCC_except_table6449
- GCC_except_table6455
- GCC_except_table6460
- GCC_except_table6483
- GCC_except_table6484
- GCC_except_table6486
- GCC_except_table6487
- GCC_except_table6488
- GCC_except_table6490
- GCC_except_table6495
- GCC_except_table6498
- GCC_except_table6499
- GCC_except_table6500
- GCC_except_table6504
- GCC_except_table6505
- GCC_except_table6507
- GCC_except_table6510
- GCC_except_table6511
- GCC_except_table6513
- GCC_except_table6515
- GCC_except_table6516
- GCC_except_table6517
- GCC_except_table6520
- GCC_except_table6521
- GCC_except_table6530
- GCC_except_table6531
- GCC_except_table6582
- GCC_except_table6585
- GCC_except_table6587
- GCC_except_table6588
- GCC_except_table6602
- GCC_except_table6605
- GCC_except_table6607
- GCC_except_table6611
- GCC_except_table6617
- GCC_except_table6620
- GCC_except_table6624
- GCC_except_table6625
- GCC_except_table6643
- GCC_except_table6658
- GCC_except_table6659
- GCC_except_table6660
- GCC_except_table6667
- GCC_except_table6669
- GCC_except_table6682
- GCC_except_table6685
- GCC_except_table6693
- GCC_except_table6695
- GCC_except_table6703
- GCC_except_table6709
- GCC_except_table6710
- GCC_except_table6713
- GCC_except_table6715
- GCC_except_table6717
- GCC_except_table6718
- GCC_except_table6726
- GCC_except_table6727
- GCC_except_table6734
- GCC_except_table6735
- GCC_except_table6736
- GCC_except_table6737
- GCC_except_table6738
- GCC_except_table6743
- GCC_except_table6746
- GCC_except_table6749
- GCC_except_table6752
- GCC_except_table6755
- GCC_except_table6757
- GCC_except_table6762
- GCC_except_table6763
- GCC_except_table6767
- GCC_except_table6775
- GCC_except_table6784
- GCC_except_table6785
- GCC_except_table6787
- GCC_except_table6792
- GCC_except_table6794
- GCC_except_table6796
- GCC_except_table6805
- GCC_except_table6807
- GCC_except_table6813
- GCC_except_table6816
- GCC_except_table6822
- GCC_except_table6842
- GCC_except_table6845
- GCC_except_table6846
- GCC_except_table6862
- GCC_except_table6867
- GCC_except_table6869
- GCC_except_table6873
- GCC_except_table6883
- GCC_except_table6886
- GCC_except_table6890
- GCC_except_table6891
- GCC_except_table6892
- GCC_except_table6894
- GCC_except_table6895
- GCC_except_table6896
- GCC_except_table6897
- GCC_except_table6899
- GCC_except_table6900
- GCC_except_table6901
- GCC_except_table6902
- GCC_except_table6906
- GCC_except_table6907
- GCC_except_table6914
- GCC_except_table6915
- GCC_except_table6919
- GCC_except_table6934
- GCC_except_table6935
- GCC_except_table6937
- GCC_except_table6938
- GCC_except_table6940
- GCC_except_table6944
- GCC_except_table6947
- GCC_except_table6950
- GCC_except_table6951
- GCC_except_table6952
- GCC_except_table6956
- GCC_except_table6984
- GCC_except_table6985
- GCC_except_table6990
- GCC_except_table729
- GCC_except_table735
- GCC_except_table736
- GCC_except_table741
- GCC_except_table742
- GCC_except_table760
- GCC_except_table761
- GCC_except_table762
- GCC_except_table771
- GCC_except_table809
- GCC_except_table810
- GCC_except_table811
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
+ "DSA"
+ "ECDSA"
+ "ES384"
+ "ES512"
+ "Exponent"
+ "Log Key ID"
+ "Log Operator"
+ "MetricSessionInfo"
+ "Modulus"
+ "PWSMessageKey"
+ "QWACTLSBinding"
+ "RS256"
+ "RS384"
+ "RS512"
+ "RSA"
+ "SCT Version"
+ "SecAccessGroupsSetCurrent releasing thread local access groups"
+ "SecItemCountAllWithAccessGroups"
+ "SecPolicyErrorMissingProperties"
+ "Skipping excluded subtrees after the first %d"
+ "Skipping permitted subtrees after the first %d"
+ "TLS-Certificate-Binding-v1"
+ "Timestamp"
+ "accessGroups must not be NULL"
+ "app identifier"
+ "bad magic"
+ "com.apple.security.analytics-allowlist"
+ "com.apple.security.qwac-tls-binding"
+ "com.apple.security.qwac-tls-binding.verify"
+ "com.apple.trustd.asset-updated"
+ "crit"
+ "domain list must have platform 0"
+ "drop table \"%w\""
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
+ "hash=%u sig=%u"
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
+ "operator"
+ "policy \"%@\" could not be created from the given properties"
+ "policy \"%@\" is missing required properties: %@"
+ "policy \"%@\" is unsupported or requires additional inputs"
+ "policy \"%@\" requires a string value for the %@ property"
+ "policy identifier is not a string"
+ "reserved field is not zero"
+ "sfsqlite: Out of memory dropping table"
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
+ "v1"
+ "wrong kind"
+ "wrong platform"
+ "x5t#S256"
- "<MIDStableIDPair: machineID=%@, stableID=%@>"
- "NSNumber *getkSecurityRTCEventCategoryAccountDataAccessRecovery(void)"
- "SecAccessGroupsSetCurrent releasing threadLocalClient access groups"
- "drop table %@"
- "kSecurityRTCEventCategoryAccountDataAccessRecovery"
```
