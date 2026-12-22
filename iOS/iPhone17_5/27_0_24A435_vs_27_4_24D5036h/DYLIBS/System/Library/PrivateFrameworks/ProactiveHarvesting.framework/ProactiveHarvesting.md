## ProactiveHarvesting

> `/System/Library/PrivateFrameworks/ProactiveHarvesting.framework/ProactiveHarvesting`

```diff

-1346.0.1.0.0
-  __TEXT.__text: 0x3be70
-  __TEXT.__objc_methlist: 0x7b94
-  __TEXT.__const: 0x19c
-  __TEXT.__gcc_except_tab: 0x844
-  __TEXT.__cstring: 0x2556
-  __TEXT.__oslogstring: 0x44f7
-  __TEXT.__unwind_info: 0xb40
+1354.3.15.0.0
+  __TEXT.__text: 0x3cfb4
+  __TEXT.__objc_methlist: 0x7bb4
+  __TEXT.__const: 0x1a4
+  __TEXT.__gcc_except_tab: 0x8bc
+  __TEXT.__cstring: 0x25cb
+  __TEXT.__oslogstring: 0x4872
+  __TEXT.__unwind_info: 0xb80
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x13d8
+  __DATA_CONST.__const: 0x1448
   __DATA_CONST.__objc_classlist: 0x198
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0x60
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5528
+  __DATA_CONST.__objc_selrefs: 0x5560
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x118
   __DATA_CONST.__objc_arraydata: 0x18
-  __DATA_CONST.__got: 0x520
-  __AUTH_CONST.__const: 0x5c0
+  __DATA_CONST.__got: 0x540
+  __AUTH_CONST.__const: 0x580
   __AUTH_CONST.__cfstring: 0x2880
-  __AUTH_CONST.__objc_const: 0x40b8
+  __AUTH_CONST.__objc_const: 0x40d8
   __AUTH_CONST.__objc_intobj: 0x30
   __AUTH_CONST.__objc_doubleobj: 0x20
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0x548
+  __AUTH_CONST.__auth_got: 0x558
   __AUTH.__objc_data: 0x280
   __AUTH.__data: 0x100
-  __DATA.__objc_ivar: 0x2c4
+  __DATA.__objc_ivar: 0x2c8
   __DATA.__data: 0x480
   __DATA.__common: 0x10
-  __DATA.__bss: 0x48
+  __DATA.__bss: 0x70
   __DATA_DIRTY.__objc_data: 0xd70
-  __DATA_DIRTY.__bss: 0x140
+  __DATA_DIRTY.__bss: 0x118
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreSpotlight.framework/CoreSpotlight
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit
   - /System/Library/Frameworks/UniformTypeIdentifiers.framework/UniformTypeIdentifiers
+  - /System/Library/PrivateFrameworks/AppProtection.framework/AppProtection
   - /System/Library/PrivateFrameworks/BiomeLibrary.framework/BiomeLibrary
   - /System/Library/PrivateFrameworks/BiomeStreams.framework/BiomeStreams
   - /System/Library/PrivateFrameworks/DuetActivityScheduler.framework/DuetActivityScheduler
   - /System/Library/PrivateFrameworks/ProactiveSupport.framework/ProactiveSupport
   - /System/Library/PrivateFrameworks/ProtocolBuffer.framework/ProtocolBuffer
+  - /System/Library/PrivateFrameworks/TCC.framework/TCC
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libxml2.2.dylib
-  UUID: 4D33E06C-F536-341F-AE91-043056F2BD85
-  Functions: 2809
-  Symbols:   3982
-  CStrings:  675
+  UUID: 3FD23C58-0047-383F-B9BC-CA6ACAA22BC8
+  Functions: 2819
+  Symbols:   4003
+  CStrings:  688
 
Symbols:
+ +[HVConsumerCoordinator maxContentAgeForDataSource:]
+ +[HVHarvestEligibility _admitContentByAgeWithCreationDate:maxContentAge:bundleId:itemId:eligibleExceptForAge:]
+ +[HVHarvestEligibility supportedFirstPartyItemEligibleBlock]
+ -[HVConsumerCoordinator maxContentAgeForDataSource:]
+ -[HVConsumerCoordinator registerMaxContentAge:oneDataSource:]
+ GCC_except_table148
+ GCC_except_table160
+ GCC_except_table171
+ GCC_except_table175
+ GCC_except_table246
+ GCC_except_table2716
+ GCC_except_table2741
+ GCC_except_table2744
+ GCC_except_table277
+ GCC_except_table316
+ GCC_except_table322
+ GCC_except_table326
+ GCC_except_table328
+ GCC_except_table340
+ GCC_except_table411
+ GCC_except_table413
+ GCC_except_table417
+ GCC_except_table424
+ GCC_except_table436
+ GCC_except_table455
+ GCC_except_table457
+ GCC_except_table461
+ GCC_except_table466
+ GCC_except_table473
+ GCC_except_table487
+ GCC_except_table492
+ GCC_except_table502
+ GCC_except_table507
+ GCC_except_table509
+ GCC_except_table519
+ GCC_except_table535
+ GCC_except_table616
+ GCC_except_table618
+ GCC_except_table620
+ GCC_except_table622
+ GCC_except_table624
+ GCC_except_table665
+ GCC_except_table695
+ _APHiddenAppsChangedNotificationCStr
+ _APLockedAppsChangedNotificationCStr
+ _CFAbsoluteTimeGetCurrent
+ _OBJC_CLASS_$_APApplication
+ _OBJC_IVAR_$_HVConsumerCoordinatorGuardedData._maxContentAgeByDataSource
+ _TCCAccessCopyBundleIdentifiersDisabledForService
+ ___47-[HVContentAdmission _refreshDisabledBundleIds]_block_invoke
+ ___52-[HVConsumerCoordinator maxContentAgeForDataSource:]_block_invoke
+ ___61-[HVConsumerCoordinator registerMaxContentAge:oneDataSource:]_block_invoke
+ ___block_descriptor_40_e71_"HVEligibilityCheckResult"24?0?<"CSSearchableItem"?>8"NSString"16l
+ ___block_descriptor_40_e8_32bs_e8_v12?0i8ls32l8
+ ___block_descriptor_52_e8_32s40r_e42_v16?0"HVConsumerCoordinatorGuardedData"8ls32l8r40l8
+ __migrateIfNeededWithCompletion:._pasOnceToken15
+ __os_feature_enabled_impl
+ _kTCCServiceSiriAccess
+ _sharedInstance._pasOnceToken5
- GCC_except_table155
- GCC_except_table165
- GCC_except_table172
- GCC_except_table243
- GCC_except_table2706
- GCC_except_table2731
- GCC_except_table2734
- GCC_except_table309
- GCC_except_table314
- GCC_except_table315
- GCC_except_table319
- GCC_except_table332
- GCC_except_table403
- GCC_except_table405
- GCC_except_table409
- GCC_except_table416
- GCC_except_table428
- GCC_except_table447
- GCC_except_table449
- GCC_except_table453
- GCC_except_table458
- GCC_except_table465
- GCC_except_table479
- GCC_except_table483
- GCC_except_table484
- GCC_except_table486
- GCC_except_table493
- GCC_except_table511
- GCC_except_table527
- GCC_except_table594
- GCC_except_table598
- GCC_except_table600
- GCC_except_table602
- GCC_except_table606
- GCC_except_table655
- GCC_except_table685
- __migrateIfNeededWithCompletion:._pasOnceToken12
- _objc_retain_x28
CStrings:
+ "AppExclusions"
+ "HVConsumerCoordinator: _consumeAllContentFromOneDataSource<%{public}@>: dropped %tu over-age items via drain-time guard"
+ "HVConsumerCoordinator: _consumeOneContentFromOneDataSource: age gate fail-open for %@ dataSource %{public}@ (absoluteTimestamp=%f, now=%f)"
+ "HVConsumerCoordinator: _consumeOneContentFromOneDataSource: dropping over-age content %@ from bundle %@ dataSource %{public}@ (age=%.0fs, window=%.0fs)"
+ "HVConsumerCoordinator: registerMaxContentAge: %f oneDataSource: %{public}@ (stored: %f)"
+ "HVContentAdmission failed to load bundleIds disabled for SiriAccess."
+ "HVContentAdmission failed to register AppProtection change handler for %s."
+ "HVContentAdmission failed to register TCC access change handler."
+ "HVHarvestEligibility: age gate fail-open for item %@ from bundle %@ (contentCreationDate=%@)"
+ "HVHarvestEligibility: age gate rejecting item %@ from bundle %@ (age=%.0fs, window=%.0fs)"
+ "IntelligenceFlow"
+ "com.apple.proactive.HVContentAdmission.notificationQueue"
+ "com.apple.tcc.access.changed"
```
