## CoreServices

> `/System/Library/Frameworks/CoreServices.framework/CoreServices`

```diff

-1517.0.1.0.0
-  __TEXT.__text: 0x1c7974
+1517.3.2.0.0
+  __TEXT.__text: 0x1ceb78
   __TEXT.__delay_helper: 0x1b8
   __TEXT.__lazy_helpers: 0xa8
-  __TEXT.__objc_methlist: 0xe1fc
-  __TEXT.__const: 0x9b0
-  __TEXT.__cstring: 0x28c90
-  __TEXT.__oslogstring: 0x1667b
-  __TEXT.__gcc_except_tab: 0x29618
+  __TEXT.__objc_methlist: 0xe36c
+  __TEXT.__const: 0x9f0
+  __TEXT.__cstring: 0x2967f
+  __TEXT.__oslogstring: 0x16db0
+  __TEXT.__gcc_except_tab: 0x2a3d0
   __TEXT.__ustring: 0x23c
-  __TEXT.__unwind_info: 0xc630
+  __TEXT.__unwind_info: 0xc800
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x7478
+  __DATA_CONST.__const: 0x7598
   __DATA_CONST.__objc_classlist: 0x7b0
   __DATA_CONST.__objc_catlist: 0x78
   __DATA_CONST.__objc_protolist: 0x180
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x6548
+  __DATA_CONST.__objc_selrefs: 0x6648
   __DATA_CONST.__objc_protorefs: 0x90
   __DATA_CONST.__objc_superrefs: 0x640
   __DATA_CONST.__objc_arraydata: 0x990
   __DATA_CONST.__got: 0xbb8
-  __AUTH_CONST.__const: 0x3bb0
-  __AUTH_CONST.__cfstring: 0x17a60
-  __AUTH_CONST.__objc_const: 0x156e8
+  __AUTH_CONST.__const: 0x3c00
+  __AUTH_CONST.__cfstring: 0x17da0
+  __AUTH_CONST.__objc_const: 0x15780
   __AUTH_CONST.__weak_auth_got: 0x18
   __AUTH_CONST.__lazy_load_got: 0x10
-  __AUTH_CONST.__objc_intobj: 0x7f8
+  __AUTH_CONST.__objc_intobj: 0x7e0
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__objc_arrayobj: 0x150
-  __AUTH_CONST.__auth_got: 0x1968
-  __AUTH.__objc_data: 0x33b8
+  __AUTH_CONST.__auth_got: 0x1970
+  __AUTH.__objc_data: 0x3368
   __AUTH.__data: 0x318
-  __DATA.__objc_ivar: 0xbf0
-  __DATA.__data: 0x15c4
-  __DATA.__bss: 0xf40
+  __DATA.__objc_ivar: 0xbf8
+  __DATA.__data: 0x15bc
+  __DATA.__bss: 0xf18
   __DATA.__common: 0x40
-  __DATA_DIRTY.__objc_data: 0x1928
+  __DATA_DIRTY.__objc_data: 0x1978
   __DATA_DIRTY.__data: 0x58
   __DATA_DIRTY.__crash_info: 0x148
-  __DATA_DIRTY.__bss: 0x948
+  __DATA_DIRTY.__bss: 0x970
   __DATA_DIRTY.__common: 0x8
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/libicucore.A.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
-  UUID: 442CFA22-8FF3-3609-964D-1D249D804AE5
-  Functions: 9545
-  Symbols:   14243
-  CStrings:  6050
+  UUID: A02AE4CD-FD43-321B-9FA9-A8D7F173D50E
+  Functions: 9635
+  Symbols:   14331
+  CStrings:  6127
 
Symbols:
+ +[LSApplicationIdentity(Conveniences) applicationIdentityForJobLabel:error:]
+ +[LSApplicationRecord(AppReplacement) applicationRecordForPotentiallyReplacedBundleIdentifier:fetchingPlaceholder:error:]
+ +[LSBundleRecord _bundleRecordForApplicationIdentifier:fetchingPlaceholder:context:pluginFindOptions:error:]
+ +[LSBundleRecord bundleRecordForApplicationIdentifier:error:]
+ +[LSBundleRecord bundleRecordForApplicationIdentifier:fetchingPlaceholder:error:]
+ -[FSNode isExecutableModeFileMaskedByHFSType]
+ -[ICLBundleRecord(LSExtensions) ls_applicationIdentifier]
+ -[LSApplicationRecord _LSRecord_resolve_jobLabel]
+ -[LSApplicationRecord initWithJobLabel:error:]
+ -[LSApplicationRecord isPebblePlayPlaceholder]
+ -[LSApplicationRecord jobLabelWithContext:tableID:unitID:unitBytes:]
+ -[LSApplicationRecord(MobileInstall) isInstallationHoldActive]
+ -[LSApplicationRestrictionsManager clearCachedValues]
+ -[LSApplicationRestrictionsManager isApplicationRestricted:checkBundleFlags:stateProvider:]
+ -[LSApplicationWorkspace setAppReplacementSourceBundleIdentifier:forApplicationWithBundleIdentifier:operationUUID:requestContext:saveObserver:error:]
+ -[LSApplicationWorkspace setDatabaseSystemBuildVersion:error:]
+ -[LSApplicationWorkspace setInstallationHoldActive:onApplicationWithBundleIdentifier:operationUUID:requestContext:saveObserver:error:]
+ -[LSApplicationWorkspace(Migration) migrateApplicationPreferencesFromIdentity:toIdentity:error:]
+ -[LSBundleRecord _LSRecord_resolve_applicationIdentifier]
+ -[LSBundleRecord _LSRecord_resolve_associatedDomains]
+ -[LSBundleRecord applicationIdentifierWithContext:tableID:unitID:unitBytes:]
+ -[LSBundleRecord associatedDomainsWithContext:tableID:unitID:unitBytes:]
+ -[LSBundleRecord associatedDomains]
+ -[LSBundleRecordBuilder appReplacementSourceID]
+ -[LSBundleRecordBuilder launchDLabel]
+ -[LSBundleRecordBuilder setAppReplacementSourceID:]
+ -[LSBundleRecordBuilder shouldBeAlwaysAvailable]
+ -[LSBundleRecordUpdater rollPluginUUIDs]
+ -[LSBundleRecordUpdater setAppReplacementSourceBundleIdentifier:]
+ -[LSBundleRecordUpdater setInstallationHoldActive:]
+ -[LSMarketplacesPreferences migrateBundleIdentifier:toBundleIdentifier:]
+ -[_LSCoreTypesRecordProxy associatedDomains]
+ -[_LSDModifyClient migratePreferencesFromBundleIdentifier:toBundleIdentifier:destinationBundleVersion:completionHandler:]
+ -[_LSDModifyClient setAppReplacementSourceBundleIdentifier:forApplicationWithBundleIdentifier:operationUUID:reply:]
+ -[_LSDModifyClient setInstallationHoldActive:onApplicationWithBundleIdentifier:operationUUID:reply:]
+ -[_LSDModifyClient setSystemBuildVersion:completionHandler:]
+ GCC_except_table135
+ GCC_except_table155
+ GCC_except_table186
+ GCC_except_table188
+ GCC_except_table203
+ GCC_except_table209
+ GCC_except_table210
+ GCC_except_table219
+ GCC_except_table220
+ GCC_except_table222
+ GCC_except_table225
+ GCC_except_table234
+ GCC_except_table237
+ GCC_except_table238
+ GCC_except_table246
+ GCC_except_table248
+ GCC_except_table257
+ GCC_except_table258
+ GCC_except_table260
+ GCC_except_table261
+ GCC_except_table270
+ GCC_except_table273
+ GCC_except_table275
+ GCC_except_table282
+ GCC_except_table283
+ GCC_except_table287
+ GCC_except_table290
+ GCC_except_table291
+ GCC_except_table294
+ GCC_except_table295
+ GCC_except_table298
+ GCC_except_table303
+ GCC_except_table312
+ GCC_except_table315
+ GCC_except_table317
+ GCC_except_table320
+ GCC_except_table331
+ GCC_except_table332
+ GCC_except_table333
+ GCC_except_table346
+ GCC_except_table355
+ GCC_except_table366
+ GCC_except_table370
+ GCC_except_table377
+ GCC_except_table380
+ GCC_except_table383
+ GCC_except_table392
+ GCC_except_table400
+ GCC_except_table401
+ GCC_except_table402
+ GCC_except_table403
+ GCC_except_table405
+ GCC_except_table406
+ GCC_except_table407
+ GCC_except_table408
+ GCC_except_table420
+ GCC_except_table426
+ GCC_except_table431
+ GCC_except_table435
+ GCC_except_table463
+ GCC_except_table481
+ GCC_except_table483
+ GCC_except_table487
+ GCC_except_table488
+ GCC_except_table489
+ GCC_except_table504
+ GCC_except_table524
+ GCC_except_table525
+ GCC_except_table528
+ GCC_except_table531
+ GCC_except_table533
+ GCC_except_table534
+ GCC_except_table544
+ GCC_except_table568
+ _OBJC_IVAR_$_LSBundleRecordBuilder._appReplacementSourceID
+ _OBJC_IVAR_$_LSBundleRecordBuilder._launchDLabel
+ __LSBundleFindWithJobLabel
+ __LSBundleSearchOrderEnumerate
+ __LSBundleSearchOrderForPlaceholderFetchBehavior
+ __LSDatabaseSetSeededSystemBuildVersion
+ __LSGetApplicationIdentifierEntitlementKeys
+ __LSGetApplicationIdentifierFromEntitlements
+ __LSGetAssociatedDomains
+ __LSServer_IsForbiddenBackgroundLaunch
+ __LSServer_LSHandlerPrefMigrateBundleID
+ __LSServer_SetDatabaseSystemBuildVersion
+ __OBJC_$_CATEGORY_INSTANCE_METHODS_ICLBundleRecord_$_LSExtensions
+ __OBJC_$_CLASS_METHODS_LSApplicationRecord(Containers|iTunesMetadata|UniqueIdentifiers|InfoPlistRarities|Localization|AlternateIconsInternal|AlternateIcons|IconServices|Intents|UserActivity|Gaming|AppWrappers|MobileInstall|watchOS|InstallMachineryPrivate|Transitional|Identities|DefaultApps|BUIPrivate|ForRunningBoardOnly|JournalApp|AppReplacement|Redaction|Diagnostic|Enumeration)
+ __OBJC_$_CLASS_METHODS_LSApplicationWorkspace(DeprecatedEnumeration|DefaultApps|Marketplaces|Migration|URLQueries|DeprecatedURLQueries|OpenAdditions|LSURLOverride|PersonaNiceties)
+ __OBJC_$_INSTANCE_METHODS_LSApplicationRecord(Containers|iTunesMetadata|UniqueIdentifiers|InfoPlistRarities|Localization|AlternateIconsInternal|AlternateIcons|IconServices|Intents|UserActivity|Gaming|AppWrappers|MobileInstall|watchOS|InstallMachineryPrivate|Transitional|Identities|DefaultApps|BUIPrivate|ForRunningBoardOnly|JournalApp|AppReplacement|Redaction|Diagnostic|Enumeration)
+ __OBJC_$_INSTANCE_METHODS_LSApplicationWorkspace(DeprecatedEnumeration|DefaultApps|Marketplaces|Migration|URLQueries|DeprecatedURLQueries|OpenAdditions|LSURLOverride|PersonaNiceties)
+ __ZL24_LSPluginIsInPlaceholderP11_LSDatabasePK12LSPluginData
+ __ZL35appAndPlaceholderUnitsForIdentifierP9LSContextP8NSString
+ __ZL51_FSNodeGetTypeCodeOfExtensionlessExecutableModeFileP6FSNodePj
+ __ZN13LSHandlerPref35MigrateRoleHandlersMatchingBundleIDEP11_LSDatabasejj15LSVersionNumber
+ __ZN14LaunchServices16BindingEvaluator18CreateWithJobLabelEP8NSStringb
+ __ZN14LaunchServices16BindingEvaluator31CreateWithApplicationIdentifierEP8NSStringbb
+ __ZN14LaunchServicesL31bbtm2DescriptionFlavorAvailableEv
+ __ZNK14LaunchServices16BindingEvaluator14getBestBindingEP9LSContext
+ __ZNSt3__115__expected_baseI9LSBindingU8__strongP7NSErrorE6__repr22__destroy_union_memberB9fqn220106Ev
+ __ZNSt3__116__if_likely_elseB9fqn220106IZNS_6vectorINS_4pairIjhEENS_9allocatorIS3_EEE12emplace_backIJRjS8_EEERS3_DpOT_EUlvE_ZNS7_IJS8_S8_EEES9_SC_EUlvE0_EEvbT_T0_
+ __ZNSt3__123__optional_storage_baseIU8__strongP12NSDictionaryLb0EE13__assign_fromB9fqn220106INS_27__optional_move_assign_baseIS3_Lb0EEEEEvOT_
+ __ZNSt3__16vectorINS_4pairIjhEENS_9allocatorIS2_EEE20__throw_length_errorB9fqn220106Ev
+ __ZNSt3__16vectorINS_4pairIjhEENS_9allocatorIS2_EEE24__emplace_back_slow_pathIJRjS7_EEEPS2_DpOT_
+ __ZNSt3__18expectedI9LSBindingU8__strongP7NSErrorEaSB9fqn220106EOS5_
+ __ZNSt3__19allocatorINS_4pairIjhEEE17allocate_at_leastB9fqn220106Em
+ __ZZ42_LSGetApplicationIdentifierEntitlementKeysE5sOnce
+ __ZZ42_LSGetApplicationIdentifierEntitlementKeysE7sResult
+ __ZZ48+[LSBundleRecord _getBundleRecordFinderForNode:]EN3$_48__invokeERN14LaunchServices8Database7ContextEP6FSNodePU15__autoreleasingP7NSError
+ ___100-[_LSDModifyClient setInstallationHoldActive:onApplicationWithBundleIdentifier:operationUUID:reply:]_block_invoke
+ ___108+[LSBundleRecord _bundleRecordForApplicationIdentifier:fetchingPlaceholder:context:pluginFindOptions:error:]_block_invoke
+ ___108+[LSBundleRecord _bundleRecordForApplicationIdentifier:fetchingPlaceholder:context:pluginFindOptions:error:]_block_invoke_2
+ ___115-[_LSDModifyClient setAppReplacementSourceBundleIdentifier:forApplicationWithBundleIdentifier:operationUUID:reply:]_block_invoke
+ ___121-[_LSDModifyClient migratePreferencesFromBundleIdentifier:toBundleIdentifier:destinationBundleVersion:completionHandler:]_block_invoke
+ ___121-[_LSDModifyClient migratePreferencesFromBundleIdentifier:toBundleIdentifier:destinationBundleVersion:completionHandler:]_block_invoke_2
+ ___134-[LSApplicationWorkspace setInstallationHoldActive:onApplicationWithBundleIdentifier:operationUUID:requestContext:saveObserver:error:]_block_invoke
+ ___134-[LSApplicationWorkspace setInstallationHoldActive:onApplicationWithBundleIdentifier:operationUUID:requestContext:saveObserver:error:]_block_invoke_2
+ ___136-[LSApplicationRecord _initWithNode:bundleIdentifier:placeholderBehavior:systemPlaceholder:itemID:forceInBundleContainer:context:error:]_block_invoke_4
+ ___149-[LSApplicationWorkspace setAppReplacementSourceBundleIdentifier:forApplicationWithBundleIdentifier:operationUUID:requestContext:saveObserver:error:]_block_invoke
+ ___149-[LSApplicationWorkspace setAppReplacementSourceBundleIdentifier:forApplicationWithBundleIdentifier:operationUUID:requestContext:saveObserver:error:]_block_invoke_2
+ ___40-[LSBundleRecordUpdater rollPluginUUIDs]_block_invoke
+ ___46-[LSApplicationRecord initWithJobLabel:error:]_block_invoke
+ ___60-[_LSDModifyClient setSystemBuildVersion:completionHandler:]_block_invoke
+ ___62-[LSApplicationWorkspace setDatabaseSystemBuildVersion:error:]_block_invoke
+ ___62-[LSApplicationWorkspace setDatabaseSystemBuildVersion:error:]_block_invoke_2
+ ___96-[LSApplicationWorkspace(Migration) migrateApplicationPreferencesFromIdentity:toIdentity:error:]_block_invoke
+ ___96-[LSApplicationWorkspace(Migration) migrateApplicationPreferencesFromIdentity:toIdentity:error:]_block_invoke_2
+ ____LSGetApplicationIdentifierEntitlementKeys_block_invoke
+ ____ZL24pluginUnitsForBundleDataP9LSContextPK12LSBundleData_block_invoke
+ ____ZL30getReplacementAppForIdentifierP9LSContextP8NSString26LSPlaceholderFetchBehavior_block_invoke
+ ____ZN13LSHandlerPref35MigrateRoleHandlersMatchingBundleIDEP11_LSDatabasejj15LSVersionNumber_block_invoke
+ ___block_descriptor_244_ea8_32r48c40_ZTSN14LaunchServices16BindingEvaluatorE_e380_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}12*20l
+ ___block_descriptor_256_ea8_32s40r48r64c59_ZTSNSt3__18optionalIN14LaunchServices16BindingEvaluatorEEE_e33_B16?0r^{?=IIIIiII[8I]IIIIIIIII}8l
+ ___block_descriptor_32_e393_B28?0^{LSContext=}8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20l
+ ___block_descriptor_40_ea8_32s_e393_B28?0"_LSDatabase"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20ls32l8
+ ___block_descriptor_40_ea8_32s_e393_B28?0^{LSContext=}8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20ls32l8
+ ___block_descriptor_44_e393_B28?0"_LSDatabase"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20l
+ ___block_descriptor_44_ea8_32s_e61_B24?0^{LSContext=}8r^{LSBinding=I^{LSBundleData}I^{?}Q}16ls32l8
+ ___block_descriptor_48_e8_32s40s_e393_v28?0"_LSDatabase"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20ls32l8s40l8
+ ___block_descriptor_48_ea8_32bs_e199_v28?0"NSString"8I16r^{LSPluginData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IIIII{LSVersionNumber=[32C]}IIII}20ls32l8
+ ___block_descriptor_48_ea8_32bs_e390_v28?0"NSString"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20ls32l8
+ ___block_descriptor_48_ea8_32s40s_e35_v16?0"LSMarketplacesPreferences"8ls32l8s40l8
+ ___block_descriptor_52_e8_32s40n6_8_8_s0_e393_v28?0"_LSDatabase"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20l
+ ___block_descriptor_56_ea8_32bs40bs_e380_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}12*20ls32l8s40l8
+ ___block_descriptor_56_ea8_32r40r_e380_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}12*20lr32l8r40l8
+ ___block_descriptor_56_ea8_32r_e12_v24?0Q8^B16lr32l8
+ ___block_descriptor_56_ea8_32s40bs_e380_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}12*20ls32l8s40l8
+ ___block_descriptor_588_ea8_32s40r48r56r64r72r_e14_v24?0I8I12*16ls32l8r40l8r48l8r56l8r64l8r72l8
+ ___block_descriptor_648_ea8_32s_e19_v32?0I8r^v12I20*24ls32l8
+ ___block_descriptor_648_ea8_32s_e37_v40?0q8"NSString"16"NSString"24*32ls32l8
+ ___block_descriptor_64_ea8_32s40r48r_e5_v8?0ls32l8r40l8r48l8
+ ___block_descriptor_68_ea8_32s40s48s_e380_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}12*20ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32bs40r48r_e380_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}12*20ls32l8r40l8r48l8
+ ___block_descriptor_72_ea8_32s40s48r_e380_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}12*20ls32l8s40l8r48l8
+ ___block_descriptor_73_ea8_32s40r48r56r_e12_v24?0Q8^B16lr40l8s32l8r48l8r56l8
+ ___block_descriptor_73_ea8_32s40r48r56r_e5_v8?0lr40l8s32l8r48l8r56l8
+ ___block_descriptor_73_ea8_32s40s48s56r64r_e42_v24?0"LSDBExecutionContext"8"NSError"16ls32l8s40l8s48l8r56l8r64l8
+ ___block_descriptor_78_ea8_32s40s48r56r_e19_v32?0I8r^v12I20*24ls32l8s40l8r48l8r56l8
+ ___block_descriptor_80_e8_32s40s48s56s64n6_8_8_s0_e393_v28?0"_LSDatabase"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20l
+ ___block_descriptor_80_ea8_32s40s48s56s64r72r_e42_v24?0"LSDBExecutionContext"8"NSError"16ls32l8s40l8s48l8s56l8r64l8r72l8
+ ___block_descriptor_96_ea8_32s40s48r56r_e42_v24?0"LSDBExecutionContext"8"NSError"16ls32l8s40l8r48l8r56l8
+ ___block_descriptor_96_ea8_32s40s48s56bs64r72r_e12_v24?0Q8^B16lr64l8s32l8s40l8s48l8s56l8r72l8
+ ___copy_helper_block_ea8_48c40_ZTSN14LaunchServices16BindingEvaluatorE
+ ___destroy_helper_block_ea8_48c40_ZTSN14LaunchServices16BindingEvaluatorE
+ _kLSCanMigrateApplicationPreferencesEntitlement
+ _kLSCanSetSystemBuildVersionEntitlement
+ _os_unfair_recursive_lock_lock
+ _os_variant_has_internal_content
- -[ICLBundleRecord(LSTransitional) ls_associatedPersonasIfAvailable]
- -[_LSDModifyClient registerExtensionPoint:platform:declaringURL:withInfo:completionHandler:]
- -[_LSDModifyClient unregisterExtensionPoint:platform:withVersion:parentBundleUnit:completionHandler:]
- GCC_except_table173
- GCC_except_table176
- GCC_except_table180
- GCC_except_table181
- GCC_except_table192
- GCC_except_table197
- GCC_except_table214
- GCC_except_table215
- GCC_except_table226
- GCC_except_table228
- GCC_except_table231
- GCC_except_table235
- GCC_except_table249
- GCC_except_table251
- GCC_except_table252
- GCC_except_table254
- GCC_except_table264
- GCC_except_table267
- GCC_except_table269
- GCC_except_table271
- GCC_except_table274
- GCC_except_table278
- GCC_except_table279
- GCC_except_table281
- GCC_except_table288
- GCC_except_table289
- GCC_except_table297
- GCC_except_table299
- GCC_except_table300
- GCC_except_table309
- GCC_except_table314
- GCC_except_table321
- GCC_except_table322
- GCC_except_table325
- GCC_except_table340
- GCC_except_table343
- GCC_except_table359
- GCC_except_table361
- GCC_except_table368
- GCC_except_table371
- GCC_except_table374
- GCC_except_table378
- GCC_except_table379
- GCC_except_table381
- GCC_except_table387
- GCC_except_table389
- GCC_except_table390
- GCC_except_table395
- GCC_except_table398
- GCC_except_table412
- GCC_except_table413
- GCC_except_table417
- GCC_except_table451
- GCC_except_table459
- GCC_except_table465
- GCC_except_table469
- GCC_except_table475
- GCC_except_table476
- GCC_except_table480
- GCC_except_table512
- GCC_except_table513
- GCC_except_table516
- GCC_except_table519
- GCC_except_table521
- GCC_except_table522
- GCC_except_table532
- GCC_except_table556
- __LSRegisterExtensionPointClient
- __LSUnregisterExtensionPoint
- __LSUnregisterExtensionPointClient
- __OBJC_$_CLASS_METHODS_LSApplicationRecord(Containers|iTunesMetadata|UniqueIdentifiers|InfoPlistRarities|Localization|AlternateIconsInternal|AlternateIcons|IconServices|Intents|UserActivity|Gaming|AppWrappers|MobileInstall|watchOS|InstallMachineryPrivate|Transitional|Identities|DefaultApps|BUIPrivate|ForRunningBoardOnly|JournalApp|Redaction|Diagnostic|Enumeration)
- __OBJC_$_CLASS_METHODS_LSApplicationWorkspace(DeprecatedEnumeration|DefaultApps|Marketplaces|URLQueries|DeprecatedURLQueries|OpenAdditions|LSURLOverride|PersonaNiceties)
- __OBJC_$_INSTANCE_METHODS_ICLBundleRecord(LSExtensions|LSTransitional)
- __OBJC_$_INSTANCE_METHODS_LSApplicationRecord(Containers|iTunesMetadata|UniqueIdentifiers|InfoPlistRarities|Localization|AlternateIconsInternal|AlternateIcons|IconServices|Intents|UserActivity|Gaming|AppWrappers|MobileInstall|watchOS|InstallMachineryPrivate|Transitional|Identities|DefaultApps|BUIPrivate|ForRunningBoardOnly|JournalApp|Redaction|Diagnostic|Enumeration)
- __OBJC_$_INSTANCE_METHODS_LSApplicationWorkspace(DeprecatedEnumeration|DefaultApps|Marketplaces|URLQueries|DeprecatedURLQueries|OpenAdditions|LSURLOverride|PersonaNiceties)
- __ZN14LaunchServices16BindingEvaluator31CreateWithApplicationIdentifierEP8NSStringb
- __ZZ48+[LSBundleRecord _getBundleRecordFinderForNode:]EN3$_18__invokeERN14LaunchServices8Database7ContextEP6FSNodePU15__autoreleasingP7NSError
- ___101-[_LSDModifyClient unregisterExtensionPoint:platform:withVersion:parentBundleUnit:completionHandler:]_block_invoke
- ___45-[LSBundleRecordUpdater parsePersonas:error:]_block_invoke
- ___67-[ICLBundleRecord(LSTransitional) ls_associatedPersonasIfAvailable]_block_invoke
- ___92-[_LSDModifyClient registerExtensionPoint:platform:declaringURL:withInfo:completionHandler:]_block_invoke
- ____LSRegisterExtensionPointClient_block_invoke
- ____LSRegisterExtensionPointClient_block_invoke_2
- ____LSServer_OpenApplication_block_invoke
- ____LSUnregisterExtensionPointClient_block_invoke
- ____LSUnregisterExtensionPointClient_block_invoke_2
- ___block_descriptor_248_ea8_32s40r48r64c59_ZTSNSt3__18optionalIN14LaunchServices16BindingEvaluatorEEE_e33_B16?0r^{?=IIIIiII[8I]IIIIIIIII}8l
- ___block_descriptor_32_e387_B28?0^{LSContext=}8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20l
- ___block_descriptor_40_ea8_32s_e387_B28?0"_LSDatabase"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20ls32l8
- ___block_descriptor_40_ea8_32s_e387_B28?0^{LSContext=}8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20ls32l8
- ___block_descriptor_415_ea8_32s40r48r56r64r72r_e14_v24?0I8I12*16ls32l8r40l8r48l8r56l8r64l8r72l8
- ___block_descriptor_44_e387_B28?0"_LSDatabase"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20l
- ___block_descriptor_48_e8_32s40s_e387_v28?0"_LSDatabase"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20ls32l8s40l8
- ___block_descriptor_48_ea8_32bs_e197_v28?0"NSString"8I16r^{LSPluginData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IIIII{LSVersionNumber=[32C]}IIII}20ls32l8
- ___block_descriptor_48_ea8_32bs_e384_v28?0"NSString"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20ls32l8
- ___block_descriptor_48_ea8_32s40s_e61_B24?0^{LSContext=}8r^{LSBinding=I^{LSBundleData}I^{?}Q}16ls32l8s40l8
- ___block_descriptor_52_e8_32s40n6_8_8_s0_e387_v28?0"_LSDatabase"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20l
- ___block_descriptor_56_ea8_32bs40bs_e374_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}12*20ls32l8s40l8
- ___block_descriptor_56_ea8_32r40r_e374_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}12*20lr32l8r40l8
- ___block_descriptor_56_ea8_32s40bs_e374_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}12*20ls32l8s40l8
- ___block_descriptor_632_ea8_32s_e19_v32?0I8r^v12I20*24ls32l8
- ___block_descriptor_632_ea8_32s_e37_v40?0q8"NSString"16"NSString"24*32ls32l8
- ___block_descriptor_64_ea8_32s40s48bs_e42_v24?0"LSDBExecutionContext"8"NSError"16ls32l8s40l8s48l8
- ___block_descriptor_64_ea8_32s40s48s56bs_e20_v20?0B8"NSError"12ls32l8s40l8s48l8s56l8
- ___block_descriptor_68_ea8_32s40s48s56bs_e42_v24?0"LSDBExecutionContext"8"NSError"16ls32l8s40l8s48l8s56l8
- ___block_descriptor_68_ea8_32s40s48s_e374_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}12*20ls32l8s40l8s48l8
- ___block_descriptor_69_ea8_32s40s48r56r_e19_v32?0I8r^v12I20*24ls32l8s40l8r48l8r56l8
- ___block_descriptor_72_e8_32bs40r48r_e374_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}12*20ls32l8r40l8r48l8
- ___block_descriptor_72_ea8_32s40s48r_e374_v28?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}12*20ls32l8s40l8r48l8
- ___block_descriptor_80_e8_32s40s48s56s64n6_8_8_s0_e387_v28?0"_LSDatabase"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20l
- _ls_associatedPersonasIfAvailable.onceToken
- _ls_associatedPersonasIfAvailable.responds
- _os_unfair_recursive_lock_lock_with_options
CStrings:
+ " 5#1%4#0\"2"
+ "#BreadBoardTestMode2"
+ "#LSAppRestrictionsManager clearing all values"
+ "#LSAppRestrictionsManager force-clear all values"
+ "%{public}s: cached node not found, registering new node for bundle %#x; container %#x, volume 0x%llx file 0x%llx, node %{private}@"
+ "+[LSApplicationIdentity(Conveniences) applicationIdentityForJobLabel:error:]"
+ "+[LSApplicationRecord(AppReplacement) applicationRecordForPotentiallyReplacedBundleIdentifier:fetchingPlaceholder:error:]"
+ "+[LSBundleRecord _bundleRecordForApplicationIdentifier:fetchingPlaceholder:context:pluginFindOptions:error:]"
+ "-[LSApplicationRecord initWithJobLabel:error:]"
+ "-[LSApplicationWorkspace(Migration) migrateApplicationPreferencesFromIdentity:toIdentity:error:]"
+ "-[_LSDModifyClient migratePreferencesFromBundleIdentifier:toBundleIdentifier:destinationBundleVersion:completionHandler:]"
+ "-[_LSDModifyClient setAppReplacementSourceBundleIdentifier:forApplicationWithBundleIdentifier:operationUUID:reply:]"
+ "-[_LSDModifyClient setAppReplacementSourceBundleIdentifier:forApplicationWithBundleIdentifier:operationUUID:reply:]_block_invoke"
+ "-[_LSDModifyClient setInstallationHoldActive:onApplicationWithBundleIdentifier:operationUUID:reply:]"
+ "-[_LSDModifyClient setInstallationHoldActive:onApplicationWithBundleIdentifier:operationUUID:reply:]_block_invoke"
+ "-[_LSDModifyClient setSystemBuildVersion:completionHandler:]"
+ "@ 5#1%4"
+ "AppID"
+ "AppIDBinding"
+ "B28@?0@\"_LSDatabase\"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20"
+ "B28@?0^{LSContext=@}8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20"
+ "BOOL _LSDatabaseSetSeededSystemBuildVersion(_LSDatabase *__unsafe_unretained, NSString *__strong, NSError *__autoreleasing *)"
+ "BOOL _LSServer_LSHandlerPrefMigrateBundleID(LSContext *, NSString *__strong, NSString *__strong, LSVersionNumber, NSError *__autoreleasing *)"
+ "BOOL _LSServer_SetDatabaseSystemBuildVersion(NSString *__strong, NSError *__autoreleasing *)"
+ "BreadBoard"
+ "Build version %{public}s is too long to store in the database header."
+ "Creating binding evaluator for job label %@"
+ "Found unit %llx for job label %@ but found no bundle data for it"
+ "JobLabelBinding"
+ "LSPlaceholderFetchBehaviorAlwaysRemote is not a valid input to %s"
+ "No installed application with bundle identifier %@"
+ "Overriding database system build version %{public}s with %{public}s (the OS really is %{public}s)."
+ "Parent app has an active installation hold"
+ "PluginAppIDBinding"
+ "TestMode2"
+ "UTTypeBreadBoardTestMode2Description"
+ "Unable to create string for bundleID %{public}@ while migrating handler prefs from %@"
+ "_LSDatabaseSetSeededSystemBuildVersion"
+ "_LSServer_IsForbiddenBackgroundLaunch"
+ "_LSServer_LSHandlerPrefMigrateBundleID"
+ "appID"
+ "associated domains"
+ "auto LSBundleRecord::_bundleRecordForApplicationIdentifier:fetchingPlaceholder:context:pluginFindOptions:error:::(anonymous class)::operator()(LSBundleType) const"
+ "buildVersion != nil"
+ "cannot register extension points from a LS client"
+ "com.apple.Home.HomeExtension"
+ "com.apple.LaunchServices.UTTypeDisplayNameFlavor"
+ "com.apple.private.coreservices.appmigration.write"
+ "com.apple.private.coreservices.can-set-system-build-version"
+ "const LSPluginData *_LSPluginFindWithPlatformInfo(__strong LSDatabaseRef, CFStringRef, CFStringRef, CFStringRef, LSPluginFindOptions, FSNode *__strong, dyld_platform_t, LSPluginID *, NSError *__autoreleasing *)"
+ "couldn't find parent app %#llx for plugin unit %#llx"
+ "denying open request from pid %d: it cannot map the LS database and provided the launch option FBSOpenApplicationOptionKeyActivateSuspended"
+ "getReplacementAppForIdentifier"
+ "inBuildVersion != nil"
+ "installation-hold"
+ "invalid system build version"
+ "jobLabel"
+ "jobLabel != nil"
+ "need bundleID"
+ "need job label to bind by job label"
+ "no version available for destination %@ while migrating preferences: %@"
+ "operation %@ attempting to %{public}s installation hold on %@ from pid %ld"
+ "operation %@ attempting to set app replacement source %@ for %@ from pid %ld"
+ "operation %@: Not all app-replacement-source updates were successful, but some were, so arming save timer"
+ "operation %@: Not all installation-hold updates were successful, but some were, so arming save timer"
+ "operation %@: Save after setting app replacement source for %@ attempted: %d save error: %@"
+ "operation %@: Save after updating installation hold on %@ attempted: %d save error: %@"
+ "operation %@: app-replacement-source update succeeded"
+ "operation %@: bundle unit %llx for %@ went missing after we just found it"
+ "operation %@: could not %{public}s installation hold on %@ (bundle unit %llx): %@"
+ "operation %@: could not set app replacement source %@ for %@ (bundle unit %llx): %@"
+ "operation %@: installation hold on %@ is already %{public}s; nothing to do"
+ "operation %@: installation-hold update succeeded"
+ "pid %ld error migrating preferences from %@ to %@: %@"
+ "pid %ld migrated preferences from %@ to %@"
+ "rejected placeholder"
+ "release"
+ "released"
+ "replacement source ID"
+ "set"
+ "setting database system build version to %{public}@ from pid %d"
+ "source %@ and destination %@ mapped to the same bundleID, nothing to do"
+ "sourceBundleID and destBundleID must differ"
+ "sourceBundleID/destBundleID"
+ "sourceBundleIdentifier"
+ "sourceIdentity and destinationIdentity must have different bundle identifiers"
+ "static BindingEvaluator LaunchServices::BindingEvaluator::CreateWithJobLabel(NSString *const __strong _Nonnull, BOOL)"
+ "static NSInteger LaunchServices::PrefsStorage::_GetIndexOfValueInPrefsArrayWithPredicate(NSArray *__strong, const Pred &) [Pred = (lambda at /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/CoreServices/LaunchServices.subprj/Source/LaunchServices/Info/LSPrefs.mm:1587:63)]"
+ "unentitled attempt to set the system build version from pid %d"
+ "unexpected bundle type %d"
+ "v24@?0Q8^B16"
+ "v28@?0@\"NSString\"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20"
+ "v28@?0@\"NSString\"8I16r^{LSPluginData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IIIII{LSVersionNumber=[32C]}IIII}20"
+ "v28@?0@\"_LSDatabase\"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}20"
+ "v28@?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiIII}12*20"
+ "void _LSBundleSearchOrderEnumerate(LSBundlePlaceholderSearchOrder, void (^const __strong _Nonnull)(LSBundleType, BOOL *))"
- " 5#0%4#0\"2"
- "%s: cached node not found, registering new node %@"
- "-[_LSDModifyClient registerExtensionPoint:platform:declaringURL:withInfo:completionHandler:]"
- "-[_LSDModifyClient registerExtensionPoint:platform:declaringURL:withInfo:completionHandler:]_block_invoke"
- "-[_LSDModifyClient unregisterExtensionPoint:platform:withVersion:parentBundleUnit:completionHandler:]"
- "-[_LSDModifyClient unregisterExtensionPoint:platform:withVersion:parentBundleUnit:completionHandler:]_block_invoke"
- "B28@?0@\"_LSDatabase\"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20"
- "B28@?0^{LSContext=@}8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20"
- "LSApplicationRestrictionsManager clearing all values"
- "const LSPluginData *_LSPluginFindWithPlatformInfo(__strong LSDatabaseRef, CFStringRef, CFStringRef, LSPluginFindOptions, FSNode *__strong, dyld_platform_t, LSPluginID *, NSError *__autoreleasing *)"
- "error opening %@ is being swallowed for pid %d because it cannot map the LS database and provided the launch option FBSOpenApplicationOptionKeyActivateSuspended: %@"
- "invalid extensionPoint SDK dictionary"
- "invalid extensionPoint identifier"
- "launch-with-label"
- "static NSInteger LaunchServices::PrefsStorage::_GetIndexOfValueInPrefsArrayWithPredicate(NSArray *__strong, const Pred &) [Pred = (lambda at /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/CoreServices/LaunchServices.subprj/Source/LaunchServices/Info/LSPrefs.mm:1498:63)]"
- "v28@?0@\"NSString\"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20"
- "v28@?0@\"NSString\"8I16r^{LSPluginData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IIIII{LSVersionNumber=[32C]}IIII}20"
- "v28@?0@\"_LSDatabase\"8I16r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}20"
- "v28@?0I8r^{LSBundleData={LSBundleBaseData=IIIIIIIii{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IIIIIIIIIIIICCIII{LSBundleBaseFlags=b1b1b1b1b1b1b1}}IQIIC{LSBundleMoreFlags=b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1b1}II{LSVersionNumber=[32C]}{LSVersionNumber=[32C]}IQQQIIIIIIIIIIQIIQQQQIQQIIIQIQQIIIQIIIIIIIIIIIIIIIICCC[1I]II{LSAppClipFields=I}iIIIIIIIiII}12*20"
```
