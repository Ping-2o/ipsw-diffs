## WebBookmarks

> `/System/Library/PrivateFrameworks/WebBookmarks.framework/WebBookmarks`

```diff

-625.1.29.10.29
-  __TEXT.__text: 0xf1258
-  __TEXT.__objc_methlist: 0x8b80
-  __TEXT.__const: 0x2048
-  __TEXT.__gcc_except_tab: 0xc370
-  __TEXT.__cstring: 0x10160
-  __TEXT.__oslogstring: 0xb38c
+626.2.3.10.3
+  __TEXT.__text: 0xfa918
+  __TEXT.__objc_methlist: 0x8db8
+  __TEXT.__const: 0x22e0
+  __TEXT.__gcc_except_tab: 0xc9c4
+  __TEXT.__cstring: 0x103eb
+  __TEXT.__oslogstring: 0xbf04
   __TEXT.__dlopen_cstrs: 0xb2
-  __TEXT.__constg_swiftt: 0xadc
-  __TEXT.__swift5_typeref: 0xf5e
-  __TEXT.__swift5_reflstr: 0x5c3
-  __TEXT.__swift5_fieldmd: 0x5c8
+  __TEXT.__constg_swiftt: 0xd20
+  __TEXT.__swift5_typeref: 0x1162
+  __TEXT.__swift5_reflstr: 0x77f
+  __TEXT.__swift5_fieldmd: 0x6a8
   __TEXT.__swift5_builtin: 0x3c
-  __TEXT.__swift5_types: 0x6c
-  __TEXT.__swift5_capture: 0x7bc
-  __TEXT.__swift5_proto: 0xe4
-  __TEXT.__swift_as_entry: 0x184
+  __TEXT.__swift5_types: 0x74
+  __TEXT.__swift5_capture: 0x7e4
+  __TEXT.__swift5_proto: 0xec
+  __TEXT.__swift_as_entry: 0x188
   __TEXT.__swift_as_ret: 0x198
-  __TEXT.__swift_as_cont: 0x43c
-  __TEXT.__swift5_protos: 0x8
+  __TEXT.__swift_as_cont: 0x474
   __TEXT.__swift5_assocty: 0xa0
+  __TEXT.__swift5_protos: 0x8
   __TEXT.__swift5_mpenum: 0x1c
-  __TEXT.__unwind_info: 0x5980
-  __TEXT.__eh_frame: 0x3d68
+  __TEXT.__unwind_info: 0x5cc0
+  __TEXT.__eh_frame: 0x4098
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x3280
-  __DATA_CONST.__objc_classlist: 0x260
+  __DATA_CONST.__const: 0x3448
+  __DATA_CONST.__objc_classlist: 0x270
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0x120
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5130
+  __DATA_CONST.__objc_selrefs: 0x5260
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x1f0
   __DATA_CONST.__objc_arraydata: 0x370
-  __DATA_CONST.__got: 0xa20
-  __AUTH_CONST.__const: 0x2be8
-  __AUTH_CONST.__cfstring: 0x6500
-  __AUTH_CONST.__objc_const: 0xa828
+  __DATA_CONST.__got: 0xa80
+  __AUTH_CONST.__const: 0x2cd8
+  __AUTH_CONST.__cfstring: 0x6600
+  __AUTH_CONST.__objc_const: 0xaca8
   __AUTH_CONST.__weak_auth_got: 0x10
   __AUTH_CONST.__objc_intobj: 0x3c0
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__objc_arrayobj: 0xd8
-  __AUTH_CONST.__auth_got: 0xf80
-  __AUTH.__objc_data: 0x168
-  __AUTH.__data: 0x460
-  __DATA.__objc_ivar: 0x638
-  __DATA.__data: 0x1b38
-  __DATA.__bss: 0x1d00
-  __DATA_DIRTY.__objc_data: 0x1590
-  __DATA_DIRTY.__data: 0xc8
-  __DATA_DIRTY.__bss: 0x218
+  __AUTH_CONST.__auth_got: 0x1010
+  __AUTH.__objc_data: 0x158
+  __AUTH.__data: 0x358
+  __DATA.__objc_ivar: 0x65c
+  __DATA.__data: 0x1c88
+  __DATA.__bss: 0x1de0
+  __DATA.__common: 0x10
+  __DATA_DIRTY.__objc_data: 0x1670
+  __DATA_DIRTY.__data: 0x478
+  __DATA_DIRTY.__bss: 0x238
   - /System/Library/Frameworks/CloudKit.framework/CloudKit
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: BCC6452B-96A8-3B8C-860E-3BD821271B18
-  Functions: 4938
-  Symbols:   6597
-  CStrings:  2188
+  UUID: 23E80CFC-D5B7-31EE-9773-C5ACB14D1156
+  Functions: 5092
+  Symbols:   6746
+  CStrings:  2237
 
Symbols:
+ -[WBBookmarkDBAccess item:isDescendantOfFolderWithType:]
+ -[WBLocalTabAttributes cloudTabPosition]
+ -[WBLocalTabAttributes initWithVersion:safeToLoadWebPage:lastVisitTime:sessionStateData:ancestorTabUUIDs:dateClosed:tabIndex:windowUUID:disposable:pinned:pinnedPageURL:pinnedPageTitle:muted:queuedNavigation:displayingStandaloneImage:readerViewTopScrollOffset:readingListBookmarkID:openedFromLink:showingReader:webClipIDString:pageContext:clusterID:cloudTabPosition:lastAccessDate:selectedStartPageSegment:]
+ -[WBLocalTabAttributes setCloudTabPosition:]
+ -[WBMutableTab setCloudTabPosition:]
+ -[WBMutableTab setContentModified:]
+ -[WBParticipantPresenceCoordinator connectionManager]
+ -[WBParticipantPresenceCoordinator initWithConnectionManager:]
+ -[WBParticipantPresenceCoordinator moveCurrentParticipantToTabIdentifier:inTabGroupIdentifier:]
+ -[WBSettingsSyncEngineAccess _updateAutoDarkModeEnabledWithRecord:]
+ -[WBTab cloudTabPosition]
+ -[WBTab wasContentModified]
+ -[WBTabCollection deletePebblePinnedSuggestions]
+ -[WBTabCollection localTabGroupWithUUID:]
+ -[WBTabCollection migratePebblePinnedSuggestionsToBookmarkCollection:]
+ -[WBTabCollection pebblePinnedSuggestionsFolderIDIfExists]
+ -[WBTabCollection pebblePinnedSuggestionsFolder]
+ -[WBTabCollection pebblePinnedSuggestions]
+ -[WBTabCyclerCommandHandler _clearServerChangeTokensForFullSyncDown]
+ -[WBTabGroupManager closeAllTabsInProfilesWithIdentifiers:completionHandler:]
+ -[WBTabGroupManager localTabGroupWithUUID:]
+ -[WBTabGroupManager updateTabsInTabGroupWithUUID:options:usingBlock:completionHandler:]
+ -[WBTabGroupManager userIdentityRecordIDDidUpdate:]
+ -[WBTabGroupSyncAgentProxy userIdentityRecordIDDidUpdate:]
+ -[WBWindowState initWithUUID:localTabGroup:sceneID:]
+ -[WebBookmarkCollection _bookmarksOrderedForBatchDeletion:]
+ -[WebBookmarkCollection _cleanUpAfterDeletingBookmark:]
+ -[WebBookmarkCollection _deleteBookmarksInOpenTransaction:]
+ -[WebBookmarkCollection _deleteBookmarksOneAtATime:postChangeNotification:]
+ -[WebBookmarkCollection _finishDeletingBookmarks:postChangeNotification:]
+ -[WebBookmarkCollection _shouldWaitForLockForVersionUpgradeMigrations]
+ -[WebBookmarkCollection _specialIDOfBookmarkWithID:]
+ -[WebBookmarkCollection _tryPerformDatabaseUpdatesWithApplyInMemoryChanges:secureDelete:shouldWaitForLock:updates:]
+ -[WebBookmarkCollection doesBookmark:haveAncestorWithSpecialID:]
+ -[WebBookmarkCollection enumerateBookmarks:andReadingListItems:andPinnedSuggestions:matchingString:usingBlock:]
+ -[WebBookmarkCollection firstPebblePinnedSuggestionWithURLMatchingString:]
+ -[WebBookmarkCollection isBookmarkPebblePinnedSuggestion:]
+ -[WebBookmarkCollection migratePebblePinnedSuggestionsToBookmarkCollection:]
+ -[WebBookmarkCollection pebblePinnedSuggestionsFolder]
+ -[WebBookmarkCollection pebblePinnedSuggestions]
+ -[WebBookmarkCollection(Sync) setUserRecordID:]
+ -[WebBookmarkCollection(Sync) userRecordID]
+ -[WebBookmarkReadonlyCollection enumerateBookmarks:andReadingListItems:andPinnedSuggestions:matchingString:usingBlock:]
+ -[WebBookmarkReadonlyCollection isBookmarkPebblePinnedSuggestion:]
+ -[WebBookmarkTabCollection _localTabGroupWithUUID:]
+ GCC_except_table136
+ GCC_except_table224
+ GCC_except_table235
+ GCC_except_table246
+ GCC_except_table249
+ GCC_except_table253
+ GCC_except_table254
+ GCC_except_table263
+ GCC_except_table265
+ GCC_except_table276
+ GCC_except_table278
+ GCC_except_table279
+ GCC_except_table288
+ GCC_except_table304
+ GCC_except_table314
+ GCC_except_table315
+ GCC_except_table318
+ GCC_except_table322
+ GCC_except_table327
+ GCC_except_table330
+ GCC_except_table333
+ GCC_except_table345
+ GCC_except_table363
+ GCC_except_table373
+ GCC_except_table374
+ GCC_except_table379
+ GCC_except_table381
+ GCC_except_table383
+ GCC_except_table384
+ GCC_except_table386
+ GCC_except_table387
+ GCC_except_table389
+ GCC_except_table395
+ GCC_except_table410
+ GCC_except_table415
+ GCC_except_table424
+ GCC_except_table428
+ GCC_except_table429
+ GCC_except_table430
+ GCC_except_table431
+ GCC_except_table436
+ GCC_except_table442
+ GCC_except_table443
+ GCC_except_table450
+ GCC_except_table451
+ GCC_except_table452
+ GCC_except_table454
+ GCC_except_table472
+ GCC_except_table473
+ GCC_except_table476
+ GCC_except_table478
+ GCC_except_table479
+ GCC_except_table481
+ GCC_except_table485
+ GCC_except_table501
+ GCC_except_table503
+ GCC_except_table504
+ GCC_except_table508
+ GCC_except_table519
+ GCC_except_table523
+ GCC_except_table524
+ GCC_except_table526
+ GCC_except_table527
+ GCC_except_table550
+ GCC_except_table551
+ GCC_except_table561
+ GCC_except_table563
+ GCC_except_table564
+ GCC_except_table565
+ GCC_except_table573
+ GCC_except_table576
+ GCC_except_table579
+ GCC_except_table594
+ GCC_except_table595
+ GCC_except_table597
+ GCC_except_table598
+ GCC_except_table599
+ GCC_except_table601
+ GCC_except_table602
+ GCC_except_table603
+ GCC_except_table604
+ GCC_except_table605
+ GCC_except_table606
+ GCC_except_table610
+ GCC_except_table617
+ GCC_except_table624
+ GCC_except_table625
+ GCC_except_table626
+ _BookmarksPebblePinnedSuggestionsSpecialID
+ _CKBAFolderTypeForBookmark
+ _OBJC_CLASS_$_WBPersonalDeviceFastSyncConnectionManager
+ _OBJC_CLASS_$_WBSAutoDarkModePreferenceManager
+ _OBJC_IVAR_$_WBLocalTabAttributes._cloudTabPosition
+ _OBJC_IVAR_$_WBParticipantPresenceCoordinator._connectionManager
+ _OBJC_IVAR_$_WBTab._contentModified
+ _OBJC_IVAR_$_WBTabGroupManager._cloudTabOrderIndexesSnapshot
+ _OBJC_IVAR_$_WBTabGroupManager._cloudTabOrderSnapshot
+ _OBJC_IVAR_$_WBTabGroupManager._cloudTabPositionGenerator
+ _OBJC_IVAR_$_WBTabGroupManager._cloudTabPositionGeneratorDelegate
+ _OBJC_IVAR_$_WBTabGroupManager._connectionManager
+ _OBJC_IVAR_$_WebBookmarkCollection._didRequestDatabaseInterrupt
+ _OBJC_METACLASS_$_WBPersonalDeviceFastSyncConnectionManager
+ _WBBoundedTransactionLockWaitMilliseconds
+ _WBCKUserIdentifierRecordKey
+ _WBDatabaseBusyTimeoutMilliseconds
+ _WBSAutoDarkModeEnabledKey
+ _WBSCloudBookmarkListRecordNamePinnedSuggestions
+ _WBSMTESafeComparePointers
+ _WBSOSLogFastSync
+ _WBSPerSitePreferenceNameAutoDarkMode
+ _WBSSafariSettingsAutoDarkModeKey
+ _WBTabCloudTabPositionLocalAttributeKey
+ __DATA_WBPersonalDeviceFastSyncConnectionManager
+ __DATA__TtC12WebBookmarks32PersonalDeviceFastSyncConnection
+ __INSTANCE_METHODS_WBPersonalDeviceFastSyncConnectionManager
+ __IVARS_WBPersonalDeviceFastSyncConnectionManager
+ __IVARS__TtC12WebBookmarks32PersonalDeviceFastSyncConnection
+ __METACLASS_DATA_WBPersonalDeviceFastSyncConnectionManager
+ __METACLASS_DATA__TtC12WebBookmarks32PersonalDeviceFastSyncConnection
+ __PROPERTIES_WBPersonalDeviceFastSyncConnectionManager
+ __ZN12WebBookmarks26BookmarkSQLReadTransactionC1EP7sqlite3PKNSt3__16atomicIbEE
+ __ZN12WebBookmarks26BookmarkSQLReadTransactionC2EP7sqlite3PKNSt3__16atomicIbEE
+ __ZN12WebBookmarks27BookmarkSQLWriteTransactionC1EP7sqlite3NS0_17ShouldWaitForLockEPKNSt3__16atomicIbEE
+ __ZN12WebBookmarks27BookmarkSQLWriteTransactionC2EP7sqlite3NS0_17ShouldWaitForLockEPKNSt3__16atomicIbEE
+ ___111-[WebBookmarkCollection _updateDatabaseIfNewerVersion:wasLaunchedForSyncStringKey:upgradeSelector:versionType:]_block_invoke_2
+ ___115-[WebBookmarkCollection _tryPerformDatabaseUpdatesWithApplyInMemoryChanges:secureDelete:shouldWaitForLock:updates:]_block_invoke
+ ___119-[WebBookmarkReadonlyCollection enumerateBookmarks:andReadingListItems:andPinnedSuggestions:matchingString:usingBlock:]_block_invoke
+ ___41-[WBTabCollection localTabGroupWithUUID:]_block_invoke
+ ___42-[WBTabCollection pebblePinnedSuggestions]_block_invoke
+ ___42-[WBTabCollection pebblePinnedSuggestions]_block_invoke_2
+ ___48-[WBTabCollection deletePebblePinnedSuggestions]_block_invoke
+ ___48-[WBTabCollection deletePebblePinnedSuggestions]_block_invoke_2
+ ___48-[WBTabCollection pebblePinnedSuggestionsFolder]_block_invoke
+ ___48-[WBTabCollection pebblePinnedSuggestionsFolder]_block_invoke_2
+ ___51-[WebBookmark _mergeFields:withFields:forBookmark:]_block_invoke_3
+ ___58-[WBSettingsSyncEngineAccess didDeleteRemoteRecordWithID:]_block_invoke_2
+ ___58-[WBTabCollection pebblePinnedSuggestionsFolderIDIfExists]_block_invoke
+ ___58-[WBTabCollection pebblePinnedSuggestionsFolderIDIfExists]_block_invoke_2
+ ___58-[WBTabCollection updateTabsInTabGroup:completionHandler:]_block_invoke_2
+ ___58-[WBTabCollection updateTabsInTabGroup:completionHandler:]_block_invoke_3
+ ___58-[WBTabGroupSyncAgentProxy userIdentityRecordIDDidUpdate:]_block_invoke
+ ___59-[WebBookmarkCollection _bookmarksOrderedForBatchDeletion:]_block_invoke
+ ___64-[WebBookmarkCollection deleteBookmarks:postChangeNotification:]_block_invoke
+ ___66-[WebBookmarkReadonlyCollection isBookmarkPebblePinnedSuggestion:]_block_invoke
+ ___70-[WBTabCollection migratePebblePinnedSuggestionsToBookmarkCollection:]_block_invoke
+ ___77-[WBTabGroupManager closeAllTabsInProfilesWithIdentifiers:completionHandler:]_block_invoke
+ ___77-[WBTabGroupManager closeAllTabsInProfilesWithIdentifiers:completionHandler:]_block_invoke_2
+ ___81-[WBSettingsSyncEngineAccess _updatePerSiteSettingsWithRecord:completionHandler:]_block_invoke_2
+ ___87-[WBTabGroupManager updateTabsInTabGroupWithUUID:options:usingBlock:completionHandler:]_block_invoke
+ ___87-[WBTabGroupManager updateTabsInTabGroupWithUUID:options:usingBlock:completionHandler:]_block_invoke_2
+ ___block_descriptor_40_ea8_32s_e14_"NSArray"8?0ls32l8
+ ___block_descriptor_40_ea8_32s_e18_"WebBookmark"8?0ls32l8
+ ___block_descriptor_40_ea8_32s_e37_q24?0"WebBookmark"8"WebBookmark"16ls32l8
+ ___block_descriptor_40_ea8_32s_e5_i8?0ls32l8
+ ___block_descriptor_41_ea8_32bs_e8_v12?0B8ls32l8
+ ___block_descriptor_57_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_59_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_64_ea8_32s40s48s56r_e5_v8?0ls32l8s40l8r56l8s48l8
+ ___block_descriptor_65_ea8_32s40s48s56s_e29_v32?0"WBMutableTab"8Q16^B24ls32l8s40l8s48l8s56l8
+ ___block_descriptor_68_ea8_32s40s48s56s_e5_B8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72r80r_e5_v8?0ls32l8s40l8s48l8r72l8r80l8s56l8s64l8
+ ___swift_closure_destructor.239Tm
+ ___swift_closure_destructor.248Tm
+ ___swift_closure_destructor.299Tm
+ ___swift_closure_destructor.314Tm
+ ___swift_closure_destructor.428Tm
+ ___swift_closure_destructor.43Tm
+ ___swift_closure_destructor.52Tm
+ ___swift_closure_destructor.99Tm
+ ___unnamed_14
+ __swift_stdlib_reportUnimplementedInitializer
+ _associated conformance 12WebBookmarks16WBCRDTGenerationVSLAASQ
+ _associated conformance 12WebBookmarks27CKShareGroupSessionProviderCyxG0D10Activities08PresencedeF0AaE0deF0
+ _dispatch_group_create
+ _dispatch_group_enter
+ _dispatch_group_leave
+ _dispatch_group_notify
+ _os_unfair_recursive_lock_lock
+ _swift_getSingletonMetadata
+ _swift_updateClassMetadata2
+ _symbolic $s12WebBookmarks14WBFastSyncableP
+ _symbolic SayScCySo10CKRecordIDC_____GG s5NeverO
+ _symbolic Say_____y______yShy_____GGGG 12WebBookmarks32PersonalDeviceFastSyncConnectionC13WeakContainer33_8E7344B3F244470CA6CB19807985A124LLV AA18AsyncBufferedQueueC 15GroupActivities11ParticipantV
+ _symbolic Say_____y______y_____y_____GSgGGG 12WebBookmarks32PersonalDeviceFastSyncConnectionC13WeakContainer33_8E7344B3F244470CA6CB19807985A124LLV AA18AsyncBufferedQueueC 15GroupActivities0S7SessionC AA0cD20CoordinationActivityV
+ _symbolic ScCySo10CKRecordIDC_____G s5NeverO
+ _symbolic ScSy_____y_____GSgG 15GroupActivities0A7SessionC 12WebBookmarks34PersonalDeviceCoordinationActivityV
+ _symbolic So10CKRecordIDC
+ _symbolic So10CKRecordIDCSg
+ _symbolic So17OS_dispatch_queueC
+ _symbolic So41WBPersonalDeviceFastSyncConnectionManagerC
+ _symbolic _____ 12WebBookmarks16WBCRDTGenerationV
+ _symbolic _____ 12WebBookmarks32PersonalDeviceFastSyncConnectionC
+ _symbolic _____ 12WebBookmarks32PersonalDeviceFastSyncConnectionC13WeakContainer33_8E7344B3F244470CA6CB19807985A124LLV
+ _symbolic _____yScCySo10CKRecordIDC_____GG s23_ContiguousArrayStorageC s5NeverO
+ _symbolic _____y_____GSg 15GroupActivities0A7SessionC 12WebBookmarks34PersonalDeviceCoordinationActivityV
+ _symbolic _____y_______GSg ScS12ContinuationV11YieldResultO 12WebBookmarks21PresenceUpdateMessageV
+ _symbolic _____y__________G 7Combine19CurrentValueSubjectC 15GroupActivities19PresenceSessionInfoV s5NeverO
+ _symbolic _____y__________GSg 12WebBookmarks31GroupSessionMessengerControllerC AA34PersonalDeviceCoordinationActivityV AA21PresenceUpdateMessageV
+ _symbolic _____y__________yABGGSg 12WebBookmarks20FastSyncStateMachineV AA34PersonalDeviceCoordinationActivityV 15GroupActivities0gK15SessionProviderC
+ _symbolic _____y______yShy_____GGG 12WebBookmarks32PersonalDeviceFastSyncConnectionC13WeakContainer33_8E7344B3F244470CA6CB19807985A124LLV AA18AsyncBufferedQueueC 15GroupActivities11ParticipantV
+ _symbolic _____y______y_____y_____GSgGG 12WebBookmarks32PersonalDeviceFastSyncConnectionC13WeakContainer33_8E7344B3F244470CA6CB19807985A124LLV AA18AsyncBufferedQueueC 15GroupActivities0S7SessionC AA0cD20CoordinationActivityV
+ _symbolic _____y_____y_____GSgG 12WebBookmarks18AsyncBufferedQueueC 15GroupActivities0F7SessionC AA34PersonalDeviceCoordinationActivityV
+ _symbolic _____y_____y_____GSg_G ScS12ContinuationV 15GroupActivities0B7SessionC 12WebBookmarks34PersonalDeviceCoordinationActivityV
+ _symbolic _____y_____y_____GSg_G ScS8IteratorV 15GroupActivities0B7SessionC 12WebBookmarks34PersonalDeviceCoordinationActivityV
+ _symbolic _____y_____y_____GSg_GSg ScS12ContinuationV 15GroupActivities0B7SessionC 12WebBookmarks34PersonalDeviceCoordinationActivityV
+ _symbolic _____y_____y_____GSg__G ScS12ContinuationV11YieldResultO 15GroupActivities0D7SessionC 12WebBookmarks34PersonalDeviceCoordinationActivityV
+ _symbolic _____y_____y_____GSg__G ScS12ContinuationV15BufferingPolicyO 15GroupActivities0D7SessionC 12WebBookmarks34PersonalDeviceCoordinationActivityV
+ _symbolic _____y_____y______yShy_____GGGG s23_ContiguousArrayStorageC 12WebBookmarks32PersonalDeviceFastSyncConnectionC13WeakContainer33_8E7344B3F244470CA6CB19807985A124LLV AC18AsyncBufferedQueueC 15GroupActivities11ParticipantV
+ _symbolic _____y_____y______y_____y_____GSgGGG s23_ContiguousArrayStorageC 12WebBookmarks32PersonalDeviceFastSyncConnectionC13WeakContainer33_8E7344B3F244470CA6CB19807985A124LLV AC18AsyncBufferedQueueC 15GroupActivities0V7SessionC AC0fG20CoordinationActivityV
+ _symbolic xSgXw
+ _type_layout_string 12WebBookmarks16WBCRDTGenerationV
+ _type_layout_string RlzCl12WebBookmarks32PersonalDeviceFastSyncConnectionC13WeakContainer33_8E7344B3F244470CA6CB19807985A124LLVy_xG
+ _type_layout_string s23CustomStringConvertibleRzs8SendableRz12ActivityTypeQy_Rsz12WebBookmarks0D20GroupSessionProviderR_AE14WBFastSyncableR0_Rld__Cr1__lAE30CollaborationConnectionManagerC13WeakContainer33_6B66ADCD97034074DFF2F301074CBFA2LLVyxq_q0__qd__G
- -[WBLocalTabAttributes initWithVersion:safeToLoadWebPage:lastVisitTime:sessionStateData:ancestorTabUUIDs:dateClosed:tabIndex:windowUUID:disposable:pinned:pinnedPageURL:pinnedPageTitle:muted:queuedNavigation:displayingStandaloneImage:readerViewTopScrollOffset:readingListBookmarkID:openedFromLink:showingReader:webClipIDString:pageContext:clusterID:lastAccessDate:selectedStartPageSegment:]
- -[WBParticipantPresenceCoordinator init]
- -[WBParticipantPresenceCoordinator moveCurrentParticipantToTabIdentifier:inTabGroupIdentifier:withDeviceIdentifier:]
- -[WBTabGroupManager deviceIdentifier]
- -[WebBookmarkCollection enumerateBookmarks:andReadingListItems:matchingString:usingBlock:]
- -[WebBookmarkReadonlyCollection enumerateBookmarks:andReadingListItems:matchingString:usingBlock:]
- GCC_except_table111
- GCC_except_table113
- GCC_except_table199
- GCC_except_table205
- GCC_except_table241
- GCC_except_table257
- GCC_except_table258
- GCC_except_table266
- GCC_except_table270
- GCC_except_table271
- GCC_except_table280
- GCC_except_table293
- GCC_except_table294
- GCC_except_table319
- GCC_except_table335
- GCC_except_table342
- GCC_except_table344
- GCC_except_table347
- GCC_except_table348
- GCC_except_table349
- GCC_except_table356
- GCC_except_table362
- GCC_except_table367
- GCC_except_table380
- GCC_except_table391
- GCC_except_table398
- GCC_except_table400
- GCC_except_table401
- GCC_except_table403
- GCC_except_table404
- GCC_except_table406
- GCC_except_table407
- GCC_except_table412
- GCC_except_table413
- GCC_except_table441
- GCC_except_table444
- GCC_except_table445
- GCC_except_table446
- GCC_except_table459
- GCC_except_table460
- GCC_except_table464
- GCC_except_table465
- GCC_except_table466
- GCC_except_table468
- GCC_except_table469
- GCC_except_table470
- GCC_except_table484
- GCC_except_table488
- GCC_except_table489
- GCC_except_table490
- GCC_except_table493
- GCC_except_table495
- GCC_except_table496
- GCC_except_table498
- GCC_except_table502
- GCC_except_table518
- GCC_except_table521
- GCC_except_table536
- GCC_except_table537
- GCC_except_table540
- GCC_except_table542
- GCC_except_table543
- GCC_except_table544
- GCC_except_table558
- GCC_except_table567
- GCC_except_table568
- GCC_except_table578
- GCC_except_table580
- GCC_except_table581
- GCC_except_table582
- GCC_except_table590
- GCC_except_table593
- __ZN12WebBookmarks26BookmarkSQLReadTransactionC1EP7sqlite3
- __ZN12WebBookmarks26BookmarkSQLReadTransactionC2EP7sqlite3
- __ZN12WebBookmarks27BookmarkSQLWriteTransactionC1EP7sqlite3
- __ZN12WebBookmarks27BookmarkSQLWriteTransactionC2EP7sqlite3
- ___43-[WBTabGroupManager insertUnnamedTabGroup:]_block_invoke_3
- ___59-[WBTabGroupManager closeAllTabsInProfilesWithIdentifiers:]_block_invoke
- ___69-[WBTabGroupManager updateTabsInTabGroupWithUUID:options:usingBlock:]_block_invoke
- ___69-[WBTabGroupManager updateTabsInTabGroupWithUUID:options:usingBlock:]_block_invoke_2
- ___97-[WebBookmarkCollection performDatabaseUpdatesWithTransaction:applyInMemoryChanges:secureDelete:]_block_invoke
- ___98-[WebBookmarkReadonlyCollection enumerateBookmarks:andReadingListItems:matchingString:usingBlock:]_block_invoke
- ___block_descriptor_57_ea8_32s40s48s_e29_v32?0"WBMutableTab"8Q16^B24ls32l8s40l8s48l8
- ___block_descriptor_58_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
- ___swift_closure_destructor.236Tm
- ___swift_closure_destructor.245Tm
- ___swift_closure_destructor.302Tm
- ___swift_closure_destructor.320Tm
- ___swift_closure_destructor.335Tm
- ___swift_closure_destructor.359Tm
- ___swift_closure_destructor.388Tm
- ___swift_closure_destructor.433Tm
- _associated conformance 12WebBookmarks14CRDTGenerationVSLAASQ
- _objc_release_x10
- _os_unfair_recursive_lock_lock_with_options
- _symbolic $s12WebBookmarks15FastSyncMessageP
- _symbolic _____ 12WebBookmarks14CRDTGenerationV
- _symbolic _____y__________yABG_____G 12WebBookmarks30CollaborationConnectionManagerC AA34PersonalDeviceCoordinationActivityV 15GroupActivities0fJ15SessionProviderC AA21PresenceUpdateMessageV
- _symbolic _____y__________yABG_____GSg 12WebBookmarks30CollaborationConnectionManagerC AA34PersonalDeviceCoordinationActivityV 15GroupActivities0fJ15SessionProviderC AA21PresenceUpdateMessageV
- _symbolic _____y__________yABG___________yShy_____GGG 12WebBookmarks30CollaborationConnectionManagerC13WeakContainer33_6B66ADCD97034074DFF2F301074CBFA2LLV AA34PersonalDeviceCoordinationActivityV 15GroupActivities0mQ15SessionProviderC AA21PresenceUpdateMessageV AA18AsyncBufferedQueueC AI11ParticipantV
- _symbolic _____y_____y__________yACG___________yShy_____GGGG s23_ContiguousArrayStorageC 12WebBookmarks30CollaborationConnectionManagerC13WeakContainer33_6B66ADCD97034074DFF2F301074CBFA2LLV AC34PersonalDeviceCoordinationActivityV 15GroupActivities0pT15SessionProviderC AC21PresenceUpdateMessageV AC18AsyncBufferedQueueC AK11ParticipantV
- _type_layout_string 12WebBookmarks14CRDTGenerationV
- _type_layout_string s23CustomStringConvertibleRzs8SendableRz12ActivityTypeQy_Rsz12WebBookmarks0D20GroupSessionProviderR_AE15FastSyncMessageR0_Rld__Cr1__lAE30CollaborationConnectionManagerC13WeakContainer33_6B66ADCD97034074DFF2F301074CBFA2LLVyxq_q0__qd__G
CStrings:
+ " AND parent NOT IN (SELECT id FROM bookmarks WHERE special_id = %ld)"
+ "AND parent NOT IN (SELECT id FROM bookmarks WHERE special_id = %ld)"
+ "Abandoning a freshly opened write transaction; interrupted for suspension."
+ "Batch deletion of %zu bookmarks did not complete, transaction result %ld"
+ "Batch deletion of %zu bookmarks failed, deleting them one at a time"
+ "CKUserIdentifier"
+ "Could not lock sync to clear server change tokens; sync down may return zero records"
+ "Deferring the %{public}@ upgrade; another process already holds the database write lock."
+ "Deferring the %{public}@ upgrade; interrupted for suspension."
+ "Device coordination was never established, nothing to pause"
+ "Did attach to shared personal device connection"
+ "Did detach from shared personal device connection"
+ "Did finish receiving messages in personal device connection"
+ "Did received updated user identity record ID from sync agent"
+ "Failed to attach personal device connection with error %@"
+ "Failed to check whether tab group %d is claimed by an open window"
+ "Failed to clear last server change tokens; sync down may return zero records"
+ "Failed to unpause shared connections with error %@"
+ "Has persisted user identity record ID on disk: %{public}@"
+ "No tab groups found, clearing server change tokens for a full sync down and starting migration"
+ "Not opening a write transaction; the database was interrupted for suspension."
+ "PersonalDeviceFastSyncConnection: attach() called, attachedConsumerCount %{public}ld, userIdentityRecordID already set: %{bool,public}d"
+ "PersonalDeviceFastSyncConnection: detached while waiting for user identity, not starting activity"
+ "PersonalDeviceFastSyncConnection: did join provider"
+ "PersonalDeviceFastSyncConnection: failed to join, error: %@"
+ "PersonalDeviceFastSyncConnection: failed to leave, error: %@"
+ "PersonalDeviceFastSyncConnection: provider.sessions sequence ended"
+ "PersonalDeviceFastSyncConnection: session %{public}s active participants now %{public}s"
+ "PersonalDeviceFastSyncConnection: session %{public}s became available"
+ "PersonalDeviceFastSyncConnection: session %{public}s did join"
+ "PersonalDeviceFastSyncConnection: session %{public}s failed to join with error %@"
+ "PersonalDeviceFastSyncConnection: session %{public}s local participant handle %{public}s"
+ "PersonalDeviceFastSyncConnection: session %{public}s will join"
+ "PersonalDeviceFastSyncConnection: session failed, retrying: %@"
+ "PersonalDeviceFastSyncConnection: setUserIdentityRecordID(_:) called with unchanged value, ignoring"
+ "PersonalDeviceFastSyncConnection: setUserIdentityRecordID(_:) called, had a value already: %{bool,public}d"
+ "PersonalDeviceFastSyncConnection: stateMachine.startActivity returned %{bool,public}d"
+ "PersonalDeviceFastSyncConnection: waiting for user identity before starting activity"
+ "PersonalDeviceFastSyncConnection: will join provider"
+ "PersonalDeviceFastSyncConnection: will wait for group sessions"
+ "Pinned Suggestions"
+ "Rolling back a write transaction interrupted for suspension, reverting %zu bookmark state changes"
+ "SELECT 1 FROM windows WHERE date_closed IS NULL AND (local_tab_group_id = %d OR private_tab_group_id = %d)"
+ "SELECT special_id FROM bookmarks WHERE id = %d"
+ "Updating the Auto Dark Mode setting"
+ "WebBookmarks could not start a bounded-wait immediate transaction. Result code was: %d"
+ "WebBookmarks did not start a deferred transaction; interrupted for suspension. Result code was: %d"
+ "WebBookmarks did not start an immediate transaction; interrupted for suspension. Result code was: %d"
+ "WebBookmarks.ParticipantPresenceCoordinator"
+ "com.apple.WebBookmarks.group-activities.personal-device-join-leave-session"
+ "com.apple.bookmarks.CloudTabPosition"
+ "i8@?0"
+ "init()"
+ "userIdentifierRecordID"
+ "waitForUserIdentityRecordID()"
- "Did begin personal device connection activity"
- "Did finnish receiving messages in personal device connection"
- "Did leave personal device connection activity"
- "Failed to leave activity"
- "Failed to start activity with error %@"
- "No tab groups found, clearing tab sync data and starting migration"
```
