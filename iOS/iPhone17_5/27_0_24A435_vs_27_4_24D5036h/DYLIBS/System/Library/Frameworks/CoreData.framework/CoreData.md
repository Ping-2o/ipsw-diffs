## CoreData

> `/System/Library/Frameworks/CoreData.framework/CoreData`

```diff

-1629.1.0.0.0
-  __TEXT.__text: 0x3318bc
-  __TEXT.__objc_methlist: 0x108f8
-  __TEXT.__const: 0x2e30
+1635.3.0.0.0
+  __TEXT.__text: 0x33a480
+  __TEXT.__objc_methlist: 0x10a18
+  __TEXT.__const: 0x2e60
   __TEXT.__constg_swiftt: 0x9d8
-  __TEXT.__swift5_typeref: 0x12d0
+  __TEXT.__swift5_typeref: 0x12e8
   __TEXT.__swift5_builtin: 0x12c
-  __TEXT.__swift5_reflstr: 0x777
-  __TEXT.__swift5_fieldmd: 0xc30
+  __TEXT.__swift5_reflstr: 0x7e7
+  __TEXT.__swift5_fieldmd: 0xc6c
   __TEXT.__swift5_assocty: 0x230
   __TEXT.__swift5_proto: 0xc0
   __TEXT.__swift5_types: 0xd4
   __TEXT.__swift5_types2: 0x8
   __TEXT.__swift5_capture: 0x340
-  __TEXT.__cstring: 0x3bf73
+  __TEXT.__cstring: 0x3ca04
   __TEXT.__swift_as_entry: 0xc
   __TEXT.__swift_as_ret: 0xc
   __TEXT.__swift_as_cont: 0x2c
   __TEXT.__swift5_mpenum: 0x4c
   __TEXT.__swift5_protos: 0x8
-  __TEXT.__gcc_except_tab: 0x1883c
-  __TEXT.__oslogstring: 0x36900
-  __TEXT.__unwind_info: 0x7808
+  __TEXT.__gcc_except_tab: 0x18eac
+  __TEXT.__oslogstring: 0x378da
+  __TEXT.__unwind_info: 0x7918
   __TEXT.__eh_frame: 0x9d0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x4c38
-  __DATA_CONST.__objc_classlist: 0xed8
+  __DATA_CONST.__const: 0x4de8
+  __DATA_CONST.__objc_classlist: 0xee0
   __DATA_CONST.__objc_catlist: 0x70
   __DATA_CONST.__objc_protolist: 0x138
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x6258
+  __DATA_CONST.__objc_selrefs: 0x62e8
   __DATA_CONST.__objc_protorefs: 0x38
-  __DATA_CONST.__objc_superrefs: 0xbb8
-  __DATA_CONST.__objc_arraydata: 0x8860
+  __DATA_CONST.__objc_superrefs: 0xbc0
+  __DATA_CONST.__objc_arraydata: 0x8890
   __DATA_CONST.__got: 0xca0
-  __AUTH_CONST.__const: 0x2dd8
-  __AUTH_CONST.__cfstring: 0x1fdc0
-  __AUTH_CONST.__objc_const: 0x25df8
-  __AUTH_CONST.__objc_dictobj: 0x2698
+  __AUTH_CONST.__const: 0x2e40
+  __AUTH_CONST.__cfstring: 0x20180
+  __AUTH_CONST.__objc_const: 0x25fd0
+  __AUTH_CONST.__objc_dictobj: 0x26c0
   __AUTH_CONST.__objc_intobj: 0x570
-  __AUTH_CONST.__objc_arrayobj: 0x8f88
+  __AUTH_CONST.__objc_arrayobj: 0x8fa0
   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__auth_got: 0x17d8
-  __AUTH.__objc_data: 0x32d8
-  __AUTH.__data: 0x238
-  __DATA.__objc_ivar: 0x189c
-  __DATA.__data: 0x1660
-  __DATA.__bss: 0x16d0
-  __DATA.__common: 0x650
-  __DATA_DIRTY.__objc_ivar: 0x514
-  __DATA_DIRTY.__objc_data: 0x63c8
-  __DATA_DIRTY.__data: 0x5a0
-  __DATA_DIRTY.__bss: 0x6c0
+  __AUTH.__objc_data: 0x2ec8
+  __AUTH.__data: 0x1f8
+  __DATA.__objc_ivar: 0x18c4
+  __DATA.__data: 0x1670
+  __DATA.__bss: 0x16b0
+  __DATA.__common: 0x658
+  __DATA_DIRTY.__objc_ivar: 0x508
+  __DATA_DIRTY.__objc_data: 0x6828
+  __DATA_DIRTY.__data: 0x5c0
+  __DATA_DIRTY.__bss: 0x700
   __DATA_DIRTY.__common: 0x178
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 0930254E-071E-3D30-8D40-55F94849AAC0
-  Functions: 9344
-  Symbols:   17622
-  CStrings:  8340
+  UUID: EC6A1D63-0749-3999-93C3-6728AF8915E1
+  Functions: 9412
+  Symbols:   17729
+  CStrings:  8430
 
Symbols:
+ +[NSPersistentCloudKitContainer decodeAudienceIdentifiersOnShare:error:]
+ +[PFCloudKitSerializer getValueFromRecord:forKey:isEncrypted:]
+ -[NSCloudKitMirroringDelegate _finishedDeletingShareRecordForRequest:context:withDeletedRecordIDs:error:]
+ -[NSCloudKitMirroringDelegate _performStopShareRequest:]
+ -[NSCloudKitMirroringDelegate newActivityWithIdentifier:earliestStartDate:andVoucher:]
+ -[NSCloudKitMirroringDelegateOptions setUseManagedSharing:]
+ -[NSCloudKitMirroringDelegateOptions useManagedSharing]
+ -[NSCloudKitMirroringStopSharingRequest copyWithZone:]
+ -[NSCloudKitMirroringStopSharingRequest dealloc]
+ -[NSCloudKitMirroringStopSharingRequest initWithOptions:completionBlock:]
+ -[NSCloudKitMirroringStopSharingRequest setZonesToStopSharing:]
+ -[NSCloudKitMirroringStopSharingRequest zonesToStopSharing]
+ -[NSManagedObjectContext(_NSInternalAdditions) returnFaultErrors]
+ -[NSManagedObjectContext(_NSInternalAdditions) setReturnFaultErrors:]
+ -[NSPersistentCloudKitContainer _doPurgeForObjectsAndRecordsInZoneWithID:inPersistentStore:withContext:error:]
+ -[NSPersistentCloudKitContainer _shareManagedObjects:toShare:orZoneWithID:forAudiences:completion:]
+ -[NSPersistentCloudKitContainer shareManagedObjects:toRecordZoneWithID:forAudiences:completion:]
+ -[NSPersistentCloudKitContainer stopSharingObjectsInSharedZoneWithID:completion:]
+ -[NSPersistentCloudKitContainerActivity copyWithZone:]
+ -[NSPersistentCloudKitContainerActivity initAsCopyOfActivity:]
+ -[NSPersistentCloudKitContainerEvent initWithCKEvent:originalError:]
+ -[NSPersistentCloudKitContainerEventActivity copyWithZone:]
+ -[NSPersistentCloudKitContainerOptions setUseManagedSharing:]
+ -[NSPersistentCloudKitContainerOptions useManagedSharing]
+ -[NSPersistentCloudKitContainerSetupPhaseActivity copyWithZone:]
+ -[NSSQLEntity isReadOnlyFetchEntity]
+ -[NSSQLFetchRequestContext fetchPlan]
+ -[PFCloudKitArchivingUtilities decodeAudienceIDs:error:]
+ -[PFCloudKitArchivingUtilities encodeAudienceIDs:error:]
+ -[PFCloudKitContainerProvider createShareManagerForContainer:]
+ -[PFCloudKitExporter _setUpShare:withManager:archivingUtilities:]
+ -[PFCloudKitExporter updateManagedSharesIfNecessary]
+ -[PFCloudKitSerializer setValue:forKey:onRecord:]
+ -[PFCloudKitSetupAssistant shareManager]
+ -[_PFFetchPlanHeader statement_entity]
+ GCC_except_table114
+ GCC_except_table244
+ GCC_except_table245
+ GCC_except_table249
+ GCC_except_table262
+ GCC_except_table270
+ GCC_except_table291
+ GCC_except_table292
+ GCC_except_table299
+ GCC_except_table304
+ GCC_except_table305
+ GCC_except_table314
+ GCC_except_table319
+ GCC_except_table80
+ _$s8CoreData09KnownKeysC15TypesDictionaryC5indexxSgSi_tcluisSDySSypG_Tg5
+ _$s8CoreData09KnownKeysC15TypesDictionaryC5indexxSgSi_tcluisSd_Tg5
+ _$s8CoreData12parseOIDSets33_CD39D8E76975166D59535179C10A3A85LLySDySo17NSManagedObjectIDCSayAEGGSayypGSgF
+ _$s8CoreData13CDSwiftResultV14AttributeValueO9unfetchedyA2EmFWC
+ _$s8CoreData13CDSwiftResultV17ToOneRelationshipO9unfetchedyA2EmFWC
+ _$s8CoreData13CDSwiftResultV4make9resultSet14requestContext15objectIDFactorySayAA01_cD0CGSpySo05FetchdG0aG_So017NSSQLFetchRequestI0CSo17NSManagedObjectIDCs5Int64VcSo11NSSQLEntityCcSgtFZAqScAUcyKXEfu2_AqScAUcfU1_
+ _$s8CoreData13CDSwiftResultV4make9resultSet14requestContext15objectIDFactorySayAA01_cD0CGSpySo05FetchdG0aG_So017NSSQLFetchRequestI0CSo17NSManagedObjectIDCs5Int64VcSo11NSSQLEntityCcSgtFZAqScAUcyKXEfu2_AqScAUcfU1_TA
+ _$s8CoreData13CDSwiftResultV5ValueOWOb
+ _$s8CoreData13CDSwiftResultV5ValueOWOd
+ _$s8CoreData13CDSwiftResultV8populate4from5using14columnMetadata14requestContext11moidFactory03oidM021usesVirtualPrimaryKey0lM8EntityID22fetchedPropertyIndicesySo18FetchResultsRow_stVz_So0xS4PlanazSayAA06ColumnI0VGSo017NSSQLFetchRequestK0CSo015NSManagedObjectT0Cs5Int64VXEAxZcSo11NSSQLEntityCXESbs6UInt32VSgShySiGSgtF49$ss5Int64VSo17NSManagedObjectIDCIegnr_AbDIegyo_TRAzXIegnr_105$sSo11NSSQLEntityCxq_Ri_zRi0_zRi__Ri0__r0_lys5Int64VSo17NSManagedObjectIDCIsegnr_Iegnr_AbdFIegyo_Ieggo_TRA0_xq_Ri_zRi0_zRi__Ri0__r0_lyAzXIsegnr_Iegnr_Tf1nnnnEEnnnn_n
+ _$s8CoreData24precomputeColumnMetadata4plan15mappingStrategySayAA0dE0VGSo15FetchEntityPlanaz_AA09KnownKeysL15TypesDictionaryC07MappingH0CtFys4SpanVySo0idK0aGXEfU_
+ _$s8CoreData25flattenedPrefetchKeyPaths33_CD39D8E76975166D59535179C10A3A85LLySaySSGSS_SDySSypGtF
+ _$sSD11removeValue6forKeyq_Sgx_tFSi_s5Int32VTg5
+ _$sSD11removeValue6forKeyq_Sgx_tFSi_s5Int64VTg5
+ _$sSD8IteratorV8_VariantOySSSo21NSPropertyDescriptionC__GWOe
+ _$sSDyq_SgxcisSi_s5Int64VTg5
+ _$sSS3key_yp5valuetMR
+ _$sSS3key_yp5valuetMd
+ _$sSpySo15FetchEntityPlanaG4plan_Say8CoreData14ColumnMetadataVG8metadatas5Int64VSo17NSManagedObjectIDCIegyo_7factorySayAE017TransientPropertyH0VG09transientH0tSgWOe
+ _$ss17_NativeDictionaryV20_copyOrMoveAndResize8capacity12moveElementsySi_SbtFSi_s5Int32VTg5
+ _$ss17_NativeDictionaryV20_copyOrMoveAndResize8capacity12moveElementsySi_SbtFSo17NSManagedObjectIDC_8CoreData13CDSwiftResultV5ValueOTg5
+ _$ss17_NativeDictionaryV7_delete2atys10_HashTableV6BucketV_tFSi_s5Int32VTg5
+ _$ss18_DictionaryStorageCySis5Int32VGMR
+ _$ss18_DictionaryStorageCySis5Int32VGMd
+ _$ss18_DictionaryStorageCySo17NSManagedObjectIDC8CoreData13CDSwiftResultV5ValueOGMR
+ _$ss18_DictionaryStorageCySo17NSManagedObjectIDC8CoreData13CDSwiftResultV5ValueOGMd
+ _CloudKitSharingManagementCKSMAudienceIdentifierFunction
+ _CloudKitSharingManagementCKSMShareManagerFunction
+ _LoadCloudKitSharingManagement.frameworkLibrary
+ _NSPersistentCloudKitContainerUsesManagedSharingKey
+ _OBJC_CLASS_$_NSCloudKitMirroringStopSharingRequest
+ _OBJC_IVAR_$_NSCloudKitMirroringDelegate._shareManager
+ _OBJC_IVAR_$_NSCloudKitMirroringDelegateOptions._useManagedSharing
+ _OBJC_IVAR_$_NSCloudKitMirroringRequestManager._pendingStopShareRequest
+ _OBJC_IVAR_$_NSCloudKitMirroringStopSharingRequest._zonesToStopSharing
+ _OBJC_IVAR_$_NSPersistentCloudKitContainerOptions._useManagedSharing
+ _OBJC_IVAR_$_NSSQLForeignEntityKey._foreignKey
+ _OBJC_IVAR_$_NSSQLForeignEntityKey._name
+ _OBJC_IVAR_$_NSSQLForeignOrderKey._foreignKey
+ _OBJC_IVAR_$_NSSQLForeignOrderKey._name
+ _OBJC_IVAR_$_PFCloudKitSetupAssistant._shareManager
+ _OBJC_METACLASS_$_NSCloudKitMirroringStopSharingRequest
+ __OBJC_$_INSTANCE_METHODS_NSCloudKitMirroringStopSharingRequest
+ __OBJC_$_INSTANCE_VARIABLES_NSCloudKitMirroringStopSharingRequest
+ __OBJC_$_PROP_LIST_NSCloudKitMirroringStopSharingRequest
+ __OBJC_CLASS_PROTOCOLS_$_NSPersistentCloudKitContainerActivity
+ __OBJC_CLASS_RO_$_NSCloudKitMirroringStopSharingRequest
+ __OBJC_METACLASS_RO_$_NSCloudKitMirroringStopSharingRequest
+ ___105-[NSCloudKitMirroringDelegate _finishedDeletingShareRecordForRequest:context:withDeletedRecordIDs:error:]_block_invoke
+ ___52-[PFCloudKitExporter updateManagedSharesIfNecessary]_block_invoke
+ ___52-[PFCloudKitExporter updateManagedSharesIfNecessary]_block_invoke_2
+ ___56-[NSCloudKitMirroringDelegate _performStopShareRequest:]_block_invoke
+ ___56-[NSCloudKitMirroringDelegate _performStopShareRequest:]_block_invoke_2
+ ___56-[NSCloudKitMirroringDelegate _performStopShareRequest:]_block_invoke_3
+ ___60-[NSCloudKitMirroringDelegate _performMetadataResetRequest:]_block_invoke_2
+ ___60-[PFCloudKitExporter _stopSharingSharesInZones:withManager:]_block_invoke
+ ___62-[PFCloudKitExporter _setUpShareFinishedWithShare:setUpError:]_block_invoke
+ ___62-[PFCloudKitExporter _setUpShareFinishedWithShare:setUpError:]_block_invoke_2
+ ___65-[PFCloudKitExporter _setUpShare:withManager:archivingUtilities:]_block_invoke
+ ___65-[PFCloudKitExporter _setUpShare:withManager:archivingUtilities:]_block_invoke_2
+ ___81-[NSPersistentCloudKitContainer stopSharingObjectsInSharedZoneWithID:completion:]_block_invoke
+ ___95-[NSPersistentCloudKitContainer _doStopShareForZoneWithID:inPersistentStore:withContext:error:]_block_invoke
+ ___99-[NSPersistentCloudKitContainer _shareManagedObjects:toShare:orZoneWithID:forAudiences:completion:]_block_invoke
+ ___99-[NSPersistentCloudKitContainer _shareManagedObjects:toShare:orZoneWithID:forAudiences:completion:]_block_invoke_2
+ ___99-[NSPersistentCloudKitContainer _shareManagedObjects:toShare:orZoneWithID:forAudiences:completion:]_block_invoke_3
+ ___LoadCloudKitSharingManagement_block_invoke
+ ___block_descriptor_112_e8_32o40o48o56o64r72r80r88r96r104r_e5_v8?0ls32l8s40l8s48l8r64l8r72l8r80l8r88l8r96l8s56l8r104l8
+ ___block_descriptor_113_e8_32o40o48o56o64o72o80r88r96r_e32_v16?0"NSManagedObjectContext"8lr80l8s32l8s40l8s48l8s56l8r88l8r96l8s64l8s72l8
+ ___block_descriptor_32_e36_v24?0"CKRecordZoneID"8"NSError"16l
+ ___block_descriptor_32_e41_v32?0"NSArray"8"NSArray"16"NSError"24l
+ ___block_descriptor_40_e8_32w_e29_v24?0"CKShare"8"NSError"16lw32l8
+ ___block_descriptor_56_e8_32o40o48w_e36_v24?0"CKRecordZoneID"8"NSError"16lw48l8s32l8s40l8
+ ___block_descriptor_72_e8_32o40o48o56o64w_e41_v32?0"NSArray"8"NSArray"16"NSError"24lw64l8s32l8s40l8s48l8s56l8
+ ___block_descriptor_72_e8_32o40o48o56r64r_e41_v32?0"NSArray"8"NSArray"16"NSError"24lr56l8r64l8s32l8s40l8s48l8
+ ___block_descriptor_72_e8_32o40o48o56r_e5_v8?0ls32l8s40l8r56l8s48l8
+ ___block_descriptor_80_e8_32o40o48o56o64r_e5_v8?0ls32l8s40l8s48l8r64l8s56l8
+ ___block_descriptor_88_e8_32o40o48o56o64o72o80o_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___block_descriptor_96_e8_32o40o48r56r64r72r80r88r_e5_v8?0ls32l8s40l8r48l8r56l8r64l8r72l8r80l8r88l8
+ ___swift_memcpy40_8
+ _getCloudKitSharingManagementCKSMAudienceIdentifierClass
+ _getCloudKitSharingManagementCKSMShareManagerClass
+ _initCloudKitSharingManagementCKSMAudienceIdentifier
+ _initCloudKitSharingManagementCKSMShareManager
+ _objc_release_x12
+ _symbolic SS3key_yp5valuet
+ _symbolic ShySiGSg
+ _symbolic _____ySi_____G s18_DictionaryStorageC s5Int32V
+ _symbolic _____ySo17NSManagedObjectIDC_____G s18_DictionaryStorageC 8CoreData13CDSwiftResultV5ValueO
- -[NSCloudKitMirroringDelegate newActivityWithIdentifier:andVoucher:]
- GCC_except_table122
- GCC_except_table242
- GCC_except_table243
- GCC_except_table247
- GCC_except_table260
- GCC_except_table268
- GCC_except_table289
- GCC_except_table290
- GCC_except_table296
- GCC_except_table297
- GCC_except_table303
- GCC_except_table312
- GCC_except_table317
- _$s8CoreData13CDSwiftResultV26storeAttributeValueByIndex33_6D56DE323D41B8CD66E137E3BDD67219LL_08propertyI0yAC0fG0On_SitF
- _$s8CoreData13CDSwiftResultV4make9resultSet14requestContext15objectIDFactorySayAA01_cD0CGSpySo05FetchdG0aG_So017NSSQLFetchRequestI0CSo17NSManagedObjectIDCs5Int64VcSo11NSSQLEntityCcSgtFZAqScAUcyKXEfu1_AqScAUcfU1_
- _$s8CoreData13CDSwiftResultV4make9resultSet14requestContext15objectIDFactorySayAA01_cD0CGSpySo05FetchdG0aG_So017NSSQLFetchRequestI0CSo17NSManagedObjectIDCs5Int64VcSo11NSSQLEntityCcSgtFZAqScAUcyKXEfu1_AqScAUcfU1_TA
- _$s8CoreData13CDSwiftResultV8populate4from5using14columnMetadata16compositeIndices14requestContext11moidFactory03oidO0ySo18FetchResultsRow_stVz_So0Q10EntityPlanazSayAA06ColumnI0VGs15ContiguousArrayVySiGSo017NSSQLFetchRequestM0CSo17NSManagedObjectIDCs5Int64VXEAYA_cSo11NSSQLEntityCXEtF49$ss5Int64VSo17NSManagedObjectIDCIegnr_AbDIegyo_TRA_AYIegnr_105$sSo11NSSQLEntityCxq_Ri_zRi0_zRi__Ri0__r0_lys5Int64VSo17NSManagedObjectIDCIsegnr_Iegnr_AbdFIegyo_Ieggo_TRA1_xq_Ri_zRi0_zRi__Ri0__r0_lyA_AYIsegnr_Iegnr_Tf1nnnnnEEn_n
- _$s8CoreData13CDSwiftResultV8populate4from5using14columnMetadata16compositeIndices14requestContext11moidFactory03oidO0ySo18FetchResultsRow_stVz_So0Q10EntityPlanazSayAA06ColumnI0VGs15ContiguousArrayVySiGSo017NSSQLFetchRequestM0CSo17NSManagedObjectIDCs5Int64VXEAYA_cSo11NSSQLEntityCXEtFys4SpanVySo0qwV0aGXEfU_
- _$s8CoreData20EncodedCodableFutureVWOh
- _$s8CoreData24precomputeColumnMetadata4plan15mappingStrategySayAA0dE0VGSo15FetchEntityPlanaz_AA09KnownKeysL15TypesDictionaryC07MappingH0CtF
- _$sSTsE21_copySequenceContents12initializing8IteratorQz_SitSry7ElementQzG_tFShySiG_Tg5
- _$sSo11NSSQLEntityCxq_Ri_zRi0_zRi__Ri0__r0_lys5Int64VSo17NSManagedObjectIDCIsegnr_Iegnr_AbdFIegyo_Ieggo_TRTA
- _$ss22_ContiguousArrayBufferV19_uninitializedCount15minimumCapacityAByxGSi_SitcfCSi_Tt1g5
- ___72-[NSPersistentCloudKitContainer shareManagedObjects:toShare:completion:]_block_invoke
- ___72-[NSPersistentCloudKitContainer shareManagedObjects:toShare:completion:]_block_invoke_2
- ___79-[NSCloudKitMirroringDelegate _createSchemaForStore:withMonitor:options:error:]_block_invoke_3
- ___block_descriptor_104_e8_32o40o48o56o64o72r80r88r_e32_v16?0"NSManagedObjectContext"8lr72l8s32l8s40l8s48l8s56l8r80l8r88l8s64l8
- _swift_release_n
- _symbolic So11NSSQLEntityC_____So17NSManagedObjectIDCIegnr_Iegnr_ s5Int64V
CStrings:
+ " useManagedSharing:%@"
+ "### Failed to Soft Link: /System/Library/PrivateFrameworks/CloudKitSharingManagement.framework/CloudKitSharingManagement\n%s"
+ "-[NSCloudKitMirroringDelegate _performMetadataResetRequest:]_block_invoke_2"
+ "-[NSCloudKitMirroringDelegate _performStopShareRequest:]_block_invoke"
+ "-[NSPersistentCloudKitContainer _shareManagedObjects:toShare:orZoneWithID:forAudiences:completion:]"
+ "-[NSPersistentCloudKitContainer _shareManagedObjects:toShare:orZoneWithID:forAudiences:completion:]_block_invoke"
+ "-[NSPersistentCloudKitContainer _shareManagedObjects:toShare:orZoneWithID:forAudiences:completion:]_block_invoke_3"
+ "-[NSPersistentCloudKitContainer shareManagedObjects:toRecordZoneWithID:forAudiences:completion:] cannot be used unless 'NSPersistentCloudKitContainerOptions.useManagedSharing' is set."
+ "-[PFCloudKitExporter _setUpShare:withManager:archivingUtilities:]"
+ "-[PFCloudKitExporter _setUpShare:withManager:archivingUtilities:]_block_invoke_2"
+ "-[PFCloudKitExporter _setUpShareFinishedWithShare:setUpError:]"
+ "-[PFCloudKitExporter updateManagedSharesIfNecessary]_block_invoke"
+ "-[PFCloudKitExporter updateManagedSharesIfNecessary]_block_invoke_2"
+ "-[PFCloudKitSchemaGenerator newRepresentativeRecords:]_block_invoke_2"
+ "/System/Library/PrivateFrameworks/CloudKitSharingManagement.framework/CloudKitSharingManagement"
+ "CD_audienceIDs"
+ "CD_audienceIDs_ckAsset"
+ "CD_usesManagedSharing"
+ "CKSMAudienceIdentifier"
+ "CKSMShareManager"
+ "CoreData+CloudKit: %s(%d): %@: Asked to stop sharing zone: %@"
+ "CoreData+CloudKit: %s(%d): %@: Asking share manager to update share: %@"
+ "CoreData+CloudKit: %s(%d): %@: Exporting unsaved managed share: %@"
+ "CoreData+CloudKit: %s(%d): %@: Failed to generate a representative record for this managed object: %@\n%@"
+ "CoreData+CloudKit: %s(%d): %@: Failed to update share '%@' due to error: %@"
+ "CoreData+CloudKit: %s(%d): %@: Fatal exception trying to update managed shares: %@"
+ "CoreData+CloudKit: %s(%d): %@: Finished export of unsaved managed share: %@\n%@"
+ "CoreData+CloudKit: %s(%d): %@: Share manager finished updating share: %@"
+ "CoreData: A share is marked for mutation and using managed sharing but has lost its audience. This needs client recovery to re-assign the audience. %@"
+ "CoreData: Both of these should not be set. shareToStart has primacy."
+ "CoreData: Can only stop sharing one zone at a time with managed sharing."
+ "CoreData: CloudKit Stop Share"
+ "CoreData: Failed: %@"
+ "CoreData: Illegal stop sharing request, no zones were specified. %@"
+ "CoreData: Invalid move receipt found. Its record metadata is missing its record name: %@. Please file a bug and attach the store files for: %@"
+ "CoreData: Modify record zones operation succeeded but did not delete the schema generator's zone? %@\n%@"
+ "CoreData: Modify record zones operation succeeded but did not save the schema generator's zone? %@\n%@"
+ "CoreData: Persistent store has no mirroring delegate, this should have been validated before invoking this method: %@"
+ "CoreData: Should handle success and errors here."
+ "CoreData: This is weird... why are both the share and zoneID set? One should be set for managed shares and the other for traditional calls to shareManagedObjects..."
+ "CoreData: This needs to be merged with the pending request (zoneIDs need to be combined so that multiple stop share requestes are made, also... test that..."
+ "CoreData: This should have been set."
+ "CoreData: When did the schema generator start making more than one shared zone? %@\n%@"
+ "CoreData: Why are we here. This metadata was returned but not dirty? %@"
+ "CoreData: Woohoo. Update the metadata and nuke the encoded share blob."
+ "CoreData: Wtf... saved more than one record for a single record? %@"
+ "CoreData: XPC: Failed to fetch source object %@ for relationship fault: %@\n"
+ "CoreData: XPC: Internal error decoding fetch results (row/oid allocation failed)"
+ "CoreData: XPC: Suspect response from server (retCode %llu)"
+ "CoreData: error: Failed to fetch source object %@ for relationship fault: %@\n"
+ "CoreData: error: Unhandled error (%@, %ld) occurred during faulting and was ignored: %@\n"
+ "CoreData: fault: A share is marked for mutation and using managed sharing but has lost its audience. This needs client recovery to re-assign the audience. %@\n"
+ "CoreData: fault: Both of these should not be set. shareToStart has primacy.\n"
+ "CoreData: fault: Can only stop sharing one zone at a time with managed sharing.\n"
+ "CoreData: fault: Failed: %@\n"
+ "CoreData: fault: Illegal stop sharing request, no zones were specified. %@\n"
+ "CoreData: fault: Invalid move receipt found. Its record metadata is missing its record name: %@. Please file a bug and attach the store files for: %@\n"
+ "CoreData: fault: Modify record zones operation succeeded but did not delete the schema generator's zone? %@\n%@\n"
+ "CoreData: fault: Modify record zones operation succeeded but did not save the schema generator's zone? %@\n%@\n"
+ "CoreData: fault: Persistent store has no mirroring delegate, this should have been validated before invoking this method: %@\n"
+ "CoreData: fault: Should handle success and errors here.\n"
+ "CoreData: fault: This is weird... why are both the share and zoneID set? One should be set for managed shares and the other for traditional calls to shareManagedObjects...\n"
+ "CoreData: fault: This needs to be merged with the pending request (zoneIDs need to be combined so that multiple stop share requestes are made, also... test that...\n"
+ "CoreData: fault: This should have been set.\n"
+ "CoreData: fault: When did the schema generator start making more than one shared zone? %@\n%@\n"
+ "CoreData: fault: Why are we here. This metadata was returned but not dirty? %@\n"
+ "CoreData: fault: Woohoo. Update the metadata and nuke the encoded share blob.\n"
+ "CoreData: fault: Wtf... saved more than one record for a single record? %@\n"
+ "Failed to fetch source object %@ for relationship fault: %@"
+ "Failed to fetch source object."
+ "Managed sharing cannot be used with the public database (it does not support custom zones, or sharing)."
+ "Mismatch on the value store for %@"
+ "SELF IN $sources"
+ "Source object does not match restricting predicate."
+ "This 'NSPersistentCloudKitContainer' has been configured to use managed shares but -[NSPersistentCloudKitContainer %@] was called with an empty audience identifier array."
+ "This request tried to save a single share but received multiple records back in response."
+ "Threw evaluating restricting predicate for %@"
+ "Unhandled error (%@, %ld) occurred during faulting and was ignored: %@"
+ "Unknown reason, the XPC server returned no results for the object"
+ "WITH VTABS AS (SELECT NAME FROM SQLITE_MASTER WHERE TYPE = \"table\" AND SQL LIKE 'CREATE VIRTUAL TABLE%') SELECT TBL_NAME, SQL FROM SQLITE_MASTER WHERE TYPE = \"table\" AND SQL NOT LIKE 'CREATE VIRTUAL TABLE%' AND NOT EXISTS (SELECT 1 FROM VTABS WHERE TBL_NAME LIKE VTABS.NAME || '\\_%' ESCAPE '\\')"
+ "XPC server returned no results for fault of object with ID %@."
+ "Zone-StopShare-Export"
+ "com.apple.coredata.cloudkit.share.stop"
+ "com.apple.coredata.schemagenerator.zone"
+ "managedObjectIDs"
+ "operationID"
+ "options"
+ "recordMetadata.ckRecordName"
+ "recordMetadata.recordZone.ckOwnerName"
+ "recordMetadata.recordZone.ckRecordZoneName"
+ "savedRecords"
+ "searchMapping is missing or invalid"
+ "sharedZoneID"
+ "v24@?0@\"CKRecordZoneID\"8@\"NSError\"16"
+ "v24@?0@\"CKShare\"8@\"NSError\"16"
- "-[NSPersistentCloudKitContainer shareManagedObjects:toShare:completion:]"
- "-[NSPersistentCloudKitContainer shareManagedObjects:toShare:completion:]_block_invoke"
- "-[NSPersistentCloudKitContainer shareManagedObjects:toShare:completion:]_block_invoke_2"
- "CoreData: Unhandled error (%@, %ld) occurred during faulting and was ignored: %@"
- "CoreData: fault: Unhandled error (%@, %ld) occurred during faulting and was ignored: %@\n"
```
