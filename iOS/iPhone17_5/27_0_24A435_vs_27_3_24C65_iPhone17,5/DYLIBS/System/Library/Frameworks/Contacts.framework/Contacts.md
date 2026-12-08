## Contacts

> `/System/Library/Frameworks/Contacts.framework/Contacts`

```diff

-3844.100.1.0.0
-  __TEXT.__text: 0x2216f8
-  __TEXT.__objc_methlist: 0x1be70
+3846.300.54.0.0
+  __TEXT.__text: 0x2240bc
+  __TEXT.__objc_methlist: 0x1bf18
   __TEXT.__const: 0x4c60
-  __TEXT.__gcc_except_tab: 0x3c2c
-  __TEXT.__cstring: 0xcc19
-  __TEXT.__dlopen_cstrs: 0x91e
-  __TEXT.__oslogstring: 0xf75a
+  __TEXT.__gcc_except_tab: 0x3d80
+  __TEXT.__cstring: 0xcc69
+  __TEXT.__dlopen_cstrs: 0x97e
+  __TEXT.__oslogstring: 0xf97a
   __TEXT.__ustring: 0x12
   __TEXT.__constg_swiftt: 0x16d4
-  __TEXT.__swift5_typeref: 0x1b0b
+  __TEXT.__swift5_typeref: 0x1b0f
   __TEXT.__swift5_reflstr: 0x1172
   __TEXT.__swift5_fieldmd: 0x135c
   __TEXT.__swift5_builtin: 0xc8

   __TEXT.__swift_as_entry: 0xb8
   __TEXT.__swift_as_ret: 0xe0
   __TEXT.__swift_as_cont: 0x158
-  __TEXT.__unwind_info: 0x9248
+  __TEXT.__unwind_info: 0x92c8
   __TEXT.__eh_frame: 0x3ff0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x66f0
+  __DATA_CONST.__const: 0x6758
   __DATA_CONST.__objc_classlist: 0x11b0
   __DATA_CONST.__objc_catlist: 0x48
   __DATA_CONST.__objc_protolist: 0x308
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x9d70
+  __DATA_CONST.__objc_selrefs: 0x9dc0
   __DATA_CONST.__objc_protorefs: 0xe0
   __DATA_CONST.__objc_superrefs: 0xa20
   __DATA_CONST.__objc_arraydata: 0x268
-  __DATA_CONST.__got: 0x1db8
-  __AUTH_CONST.__const: 0x9211
-  __AUTH_CONST.__cfstring: 0xdfc0
-  __AUTH_CONST.__objc_const: 0x2dbe0
+  __DATA_CONST.__got: 0x1dc8
+  __AUTH_CONST.__const: 0x92d8
+  __AUTH_CONST.__cfstring: 0xdfe0
+  __AUTH_CONST.__objc_const: 0x2dce8
   __AUTH_CONST.__objc_intobj: 0x5e8
   __AUTH_CONST.__objc_arrayobj: 0x1c8
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x1de8
-  __AUTH.__objc_data: 0x6b50
-  __AUTH.__data: 0x8b0
-  __DATA.__objc_ivar: 0x1330
-  __DATA.__data: 0x3ab8
-  __DATA.__bss: 0x6090
+  __AUTH_CONST.__auth_got: 0x1df0
+  __AUTH.__objc_data: 0x5e00
+  __AUTH.__data: 0x860
+  __DATA.__objc_ivar: 0x1348
+  __DATA.__data: 0x3ac8
+  __DATA.__bss: 0x60c0
   __DATA.__common: 0xa0
-  __DATA_DIRTY.__objc_data: 0x5618
-  __DATA_DIRTY.__data: 0x20
-  __DATA_DIRTY.__bss: 0x1128
+  __DATA_DIRTY.__objc_data: 0x6368
+  __DATA_DIRTY.__data: 0x58
+  __DATA_DIRTY.__bss: 0x1148
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/ClassKit.framework/ClassKit

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 14232
-  Symbols:   20167
-  CStrings:  3452
+  Functions: 14268
+  Symbols:   20213
+  CStrings:  3461
 
Symbols:
+ +[CNSharedProfileStateOracle shouldHideSharedProfileMenuInContacts]
+ +[CNiOSContactFetcher contactsForFetchRequest:matchInfos:inAddressBook:environment:managedConfiguration:authorizationContext:error:]
+ +[CNiOSContactFetcher os_log]
+ +[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:matchInfos:options:addressBook:authorizationContext:environment:error:]
+ +[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:options:addressBook:authorizationContext:progressiveResults:completion:environment:]
+ +[CNiOSPersonFetchRequest(CNConversion) fetchRequestFromCNFetchRequest:managedConfiguration:authorizationContext:error:]
+ +[_CNABPredicateObservable observableWithPredicates:sortOrdering:options:addressBook:authorizationContext:environment:]
+ +[_ExistingItemUpdater isRenderablePosterData:watchPosterImageData:]
+ -[CNContactsAPIServiceAuthorizationCheck requireClientsAllowedToUseSPI]
+ -[CNContactsAPIServiceAuthorizationCheck setRequireClientsAllowedToUseSPI:]
+ -[CNNicknameProvider contactWithImageSafeForSharing:]
+ -[CNSharedProfileStateOracle contactIdentifier]
+ -[CNSharedProfileStateOracle setContactIdentifier:]
+ -[CNiOSABFullTextSearchContactPredicate _predicatesWithAddressBook:fetchRequest:environment:]
+ -[CNiOSABFullTextSearchContactPredicate cn_handlesLimitedAccessAtSQLLevel]
+ -[CNiOSABPredicateRunner searchPeopleWithPredicate:sortOrder:ranked:authorizationContext:inAddressBook:withDelegate:]
+ -[CNiOSAddressBookDataMapper limitedAccessPermitsSaveRequest:saveContext:authorizationContext:error:]
+ -[CNiOSContactFetcher _filterPeopleForLimitedAccess:]
+ -[CNiOSContactFetcher _matchInfos:forPeople:]
+ -[CNiOSContactFetcher initWithFetchRequest:addressBook:environment:managedConfiguration:authorizationContext:]
+ -[CNiOSPersonFetchRequest authorizationContext]
+ -[CNiOSPersonFetchRequest initWithPredicate:keysToFetch:shouldSort:sortOrder:unifiedFetch:batchSize:managedConfiguration:options:authorizationContext:]
+ -[_CNABPredicateObservable initWithPredicate:sortOrdering:options:addressBook:authorizationContext:environment:]
+ -[_CNContactsAPIServiceAuthorizationChecker isConnectionAllowedToUseSPI]
+ -[_CNContactsAPIServiceAuthorizationChecker requireClientsAllowedToUseSPI]
+ -[_CNContactsAPIServiceAuthorizationChecker setRequireClientsAllowedToUseSPI:]
+ -[_ExistingItemUpdater insertPoster:shouldBeCurrent:]
+ -[_ExistingItemUpdater updateExistingPostersWithPoster:shouldBeCurrent:]
+ GCC_except_table128
+ GCC_except_table142
+ GCC_except_table143
+ GCC_except_table157
+ GCC_except_table159
+ GCC_except_table167
+ GCC_except_table174
+ GCC_except_table179
+ GCC_except_table190
+ GCC_except_table197
+ GCC_except_table202
+ GCC_except_table204
+ GCC_except_table209
+ GCC_except_table214
+ GCC_except_table224
+ GCC_except_table226
+ GCC_except_table234
+ GCC_except_table236
+ GCC_except_table238
+ GCC_except_table240
+ GCC_except_table247
+ GCC_except_table249
+ GCC_except_table251
+ GCC_except_table253
+ GCC_except_table255
+ GCC_except_table257
+ GCC_except_table259
+ GCC_except_table261
+ GCC_except_table263
+ GCC_except_table265
+ GCC_except_table269
+ GCC_except_table46
+ GCC_except_table74
+ GCC_except_table83
+ GCC_except_table84
+ GCC_except_table92
+ _CGImageSourceCreateThumbnailAtIndex
+ _CNImageUtilsCreateImageFromData
+ _CNImageUtilsIsImageDataAcceptableForSharedAvatar
+ _CNImageUtilsSharedAvatarDataFromImageData
+ _CNPosterDataPropertyDescriptionLog.cn_once_object_0
+ _CNPosterDataPropertyDescriptionLog.cn_once_token_0
+ _OBJC_CLASS_$_ABPredicateSearchOptions
+ _OBJC_IVAR_$_CNContactsAPIServiceAuthorizationCheck._requireClientsAllowedToUseSPI
+ _OBJC_IVAR_$_CNSharedProfileStateOracle._contactIdentifier
+ _OBJC_IVAR_$_CNiOSContactFetcher._authorizationContext
+ _OBJC_IVAR_$_CNiOSPersonFetchRequest._authorizationContext
+ _OBJC_IVAR_$__CNABPredicateObservable._authorizationContext
+ _OBJC_IVAR_$__CNContactsAPIServiceAuthorizationChecker._requireClientsAllowedToUseSPI
+ _OUTLINED_FUNCTION_102
+ __OBJC_$_CLASS_METHODS__ExistingItemUpdater
+ ___101-[CNiOSAddressBookDataMapper limitedAccessPermitsSaveRequest:saveContext:authorizationContext:error:]_block_invoke
+ ___119+[_CNABPredicateObservable observableWithPredicates:sortOrdering:options:addressBook:authorizationContext:environment:]_block_invoke
+ ___133+[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:matchInfos:options:addressBook:authorizationContext:environment:error:]_block_invoke
+ ___133+[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:matchInfos:options:addressBook:authorizationContext:environment:error:]_block_invoke_2
+ ___146+[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:options:addressBook:authorizationContext:progressiveResults:completion:environment:]_block_invoke
+ ___146+[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:options:addressBook:authorizationContext:progressiveResults:completion:environment:]_block_invoke_2
+ ___146+[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:options:addressBook:authorizationContext:progressiveResults:completion:environment:]_block_invoke_3
+ ___29+[CNiOSContactFetcher os_log]_block_invoke
+ ___36-[_ExistingItemUpdater visitPoster:]_block_invoke_2
+ ___53-[CNiOSContactFetcher _filterPeopleForLimitedAccess:]_block_invoke
+ ___93-[CNiOSABFullTextSearchContactPredicate _predicatesWithAddressBook:fetchRequest:environment:]_block_invoke
+ ___93-[CNiOSABFullTextSearchContactPredicate _predicatesWithAddressBook:fetchRequest:environment:]_block_invoke_2
+ ___93-[CNiOSABFullTextSearchContactPredicate _predicatesWithAddressBook:fetchRequest:environment:]_block_invoke_3
+ ___CNPosterDataPropertyDescriptionLog_block_invoke
+ ___CNiOSContactFetcherShouldLogUnoptimizedLimitedAccessPredicate_block_invoke
+ ___CNiOSContactFetcherShouldLogUnoptimizedLimitedAccessPredicate_block_invoke_2
+ ___CNiOSContactFetcherShouldLogUnoptimizedLimitedAccessPredicate_block_invoke_3
+ ___block_descriptor_32_e38_B16?0"CNContactPosterManagedObject"8l
+ ___block_descriptor_48_e8_32s40r_e8_v16?08ls32l8r40l8
+ ___block_descriptor_48_e8_32s_e15_"NSNumber"8?0lu40l8s32l8
+ ___block_descriptor_69_e8_32s40s48s_e21_v16?0"ABPredicate"8ls32l8s40l8s48l8
+ ___block_descriptor_76_e8_32s40s_e47_"_CNABPredicateObservable"16?0"NSPredicate"8ls32l8s40l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72r80r_e9_v16?0^v8ls32l8s40l8s48l8r72l8r80l8s56l8s64l8
+ ___initializeThumbnailProperties
+ ___thumbnailProperties
+ ___thumbnailPropertiesOnce
+ __shouldFetchAvatarDataGivenRequestedKeys:.cn_once_object_8
+ __shouldFetchAvatarDataGivenRequestedKeys:.cn_once_token_8
+ __shouldFetchPosterDataGivenRequestedKeys:.cn_once_object_7
+ __shouldFetchPosterDataGivenRequestedKeys:.cn_once_token_7
+ _kCGImageSourceCreateThumbnailFromImageAlways
+ _kCGImageSourceCreateThumbnailWithTransform
+ _linkedPeopleComparator.cn_once_object_3
+ _linkedPeopleComparator.cn_once_token_3
+ _pthread_once
+ _sharableImageWhenResizeFails
- +[CNiOSContactFetcher contactsForFetchRequest:matchInfos:inAddressBook:environment:managedConfiguration:error:]
- +[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:matchInfos:options:addressBook:environment:error:]
- +[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:options:addressBook:progressiveResults:completion:environment:]
- +[CNiOSPersonFetchRequest(CNConversion) fetchRequestFromCNFetchRequest:managedConfiguration:error:]
- +[_CNABPredicateObservable observableWithPredicates:sortOrdering:options:addressBook:environment:]
- -[CNiOSABFullTextSearchContactPredicate _predicatesWithAddressBook:environment:]
- -[CNiOSABPredicateRunner searchPeopleWithPredicate:sortOrder:ranked:inAddressBook:withDelegate:]
- -[CNiOSContactFetcher initWithFetchRequest:addressBook:environment:managedConfiguration:]
- -[CNiOSPersonFetchRequest initWithPredicate:keysToFetch:shouldSort:sortOrder:unifiedFetch:batchSize:managedConfiguration:options:]
- -[_CNABPredicateObservable initWithPredicate:sortOrdering:options:addressBook:environment:]
- -[_ExistingItemUpdater insertPoster:]
- -[_ExistingItemUpdater updateExistingPostersWithPoster:]
- GCC_except_table125
- GCC_except_table140
- GCC_except_table154
- GCC_except_table156
- GCC_except_table164
- GCC_except_table168
- GCC_except_table187
- GCC_except_table196
- GCC_except_table201
- GCC_except_table206
- GCC_except_table211
- GCC_except_table221
- GCC_except_table223
- GCC_except_table228
- GCC_except_table233
- GCC_except_table235
- GCC_except_table237
- GCC_except_table239
- GCC_except_table244
- GCC_except_table246
- GCC_except_table248
- GCC_except_table250
- GCC_except_table252
- GCC_except_table254
- GCC_except_table256
- GCC_except_table258
- GCC_except_table260
- GCC_except_table262
- GCC_except_table266
- GCC_except_table38
- GCC_except_table80
- _CGImageSourceGetType
- _CNImageUtilsIsImageDataInHEICFormat
- _CNImageUtilsIsImageDataOfFormatInUTIs
- _CNImageUtilsJPEGDataFromImageData
- _CNImageUtilsUTIFormatForImageData
- _UTTypeHEIC
- ___112+[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:matchInfos:options:addressBook:environment:error:]_block_invoke
- ___112+[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:matchInfos:options:addressBook:environment:error:]_block_invoke_2
- ___125+[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:options:addressBook:progressiveResults:completion:environment:]_block_invoke
- ___125+[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:options:addressBook:progressiveResults:completion:environment:]_block_invoke_2
- ___125+[CNiOSFetchExecution contactsMatchingPredicates:sortOrdering:options:addressBook:progressiveResults:completion:environment:]_block_invoke_3
- ___80-[CNiOSABFullTextSearchContactPredicate _predicatesWithAddressBook:environment:]_block_invoke
- ___80-[CNiOSABFullTextSearchContactPredicate _predicatesWithAddressBook:environment:]_block_invoke_2
- ___80-[CNiOSABFullTextSearchContactPredicate _predicatesWithAddressBook:environment:]_block_invoke_3
- ___98+[_CNABPredicateObservable observableWithPredicates:sortOrdering:options:addressBook:environment:]_block_invoke
- ___CNImageUtilsIsImageDataOfFormatInUTIs_block_invoke
- ___block_descriptor_40_e18_B16?0"NSString"8l
- ___block_descriptor_61_e8_32s40s_e21_v16?0"ABPredicate"8ls32l8s40l8
- ___block_descriptor_68_e8_32s_e47_"_CNABPredicateObservable"16?0"NSPredicate"8ls32l8
- ___block_descriptor_80_e8_32s40s48s56s64r72r_e9_v16?0^v8ls32l8s40l8s48l8r64l8r72l8s56l8
- __shouldFetchAvatarDataGivenRequestedKeys:.cn_once_object_4
- __shouldFetchAvatarDataGivenRequestedKeys:.cn_once_token_4
- __shouldFetchPosterDataGivenRequestedKeys:.cn_once_object_3
- __shouldFetchPosterDataGivenRequestedKeys:.cn_once_token_3
- _linkedPeopleComparator.cn_once_object_0
- _linkedPeopleComparator.cn_once_token_0
CStrings:
+ "CNiOSContactFetcher"
+ "Could not make the image acceptable for sharing, dropping image data to avoid BlastDoor rejection"
+ "Could not make the personal nickname image acceptable for sharing, dropping it to avoid BlastDoor rejection"
+ "Could not make the scaled image acceptable for sharing, dropping image data to avoid BlastDoor rejection"
+ "Ignoring wallpaper with empty posterArchiveData for contact identifier: %{public}@ (metadata: %{public}s, sharedToMe: %{public}s, sensitive: %{public}s)"
+ "Not saving poster/image for contact identifier: %{public}@, error: %@"
+ "Rejecting save request: it references %lu contact(s) outside the Limited Access grant (Client: %@)"
+ "Resizing failed for an image BlastDoor would reject, dropping image data"
+ "This process is using a %@ predicate, which has not been optimized for Limited Access."
+ "kMDItemRole ==\"*\" && _kMDItemIsZombie != 1"
+ "no"
+ "not allowed to use SPI"
+ "yes"
- "HEIC to JPEG conversion failed, dropping image data to avoid BlastDoor rejection"
- "Post-scale HEIC to JPEG conversion failed, dropping image data to avoid BlastDoor rejection"
- "Scaling failed for HEIC input, dropping image data to avoid BlastDoor rejection"
- "kMDItemRole ==\"*\""
```
