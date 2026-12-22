## AddressBookLegacy

> `/System/Library/PrivateFrameworks/AddressBookLegacy.framework/AddressBookLegacy`

```diff

-12877.100.1.0.0
-  __TEXT.__text: 0x78770
-  __TEXT.__objc_methlist: 0x307c
-  __TEXT.__const: 0x371
-  __TEXT.__cstring: 0x26ff0
-  __TEXT.__oslogstring: 0x2eff
+12880.400.1.0.0
+  __TEXT.__text: 0x79870
+  __TEXT.__objc_methlist: 0x30f4
+  __TEXT.__const: 0x381
+  __TEXT.__cstring: 0x2759f
+  __TEXT.__oslogstring: 0x32b2
   __TEXT.__gcc_except_tab: 0x644
   __TEXT.__dlopen_cstrs: 0xb8
   __TEXT.__ustring: 0x24c
-  __TEXT.__unwind_info: 0x1aa8
+  __TEXT.__unwind_info: 0x1ae0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
   __DATA_CONST.__const: 0x2880
-  __DATA_CONST.__objc_classlist: 0x198
+  __DATA_CONST.__objc_classlist: 0x1a0
   __DATA_CONST.__objc_catlist: 0x38
   __DATA_CONST.__objc_protolist: 0x20
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2580
-  __DATA_CONST.__objc_superrefs: 0x100
+  __DATA_CONST.__objc_selrefs: 0x25a8
+  __DATA_CONST.__objc_superrefs: 0x108
   __DATA_CONST.__objc_arraydata: 0x48
-  __DATA_CONST.__got: 0x5d8
-  __AUTH_CONST.__const: 0xf00
-  __AUTH_CONST.__cfstring: 0xde40
-  __AUTH_CONST.__objc_const: 0x4cb0
+  __DATA_CONST.__got: 0x5e0
+  __AUTH_CONST.__const: 0xf20
+  __AUTH_CONST.__cfstring: 0xe020
+  __AUTH_CONST.__objc_const: 0x4e40
   __AUTH_CONST.__objc_doubleobj: 0x60
   __AUTH_CONST.__objc_intobj: 0x120
   __AUTH_CONST.__objc_arrayobj: 0x48
-  __AUTH_CONST.__auth_got: 0x1148
-  __AUTH.__objc_data: 0xbe0
-  __DATA.__objc_ivar: 0x400
-  __DATA.__data: 0x2c8
+  __AUTH_CONST.__auth_got: 0x1170
+  __AUTH.__objc_data: 0xa50
+  __DATA.__objc_ivar: 0x414
+  __DATA.__data: 0x2c9
   __DATA.__common: 0x4
-  __DATA.__bss: 0x3b0
-  __DATA_DIRTY.__objc_data: 0x410
+  __DATA.__bss: 0x3c8
+  __DATA_DIRTY.__objc_data: 0x5f0
   __DATA_DIRTY.__data: 0x168
-  __DATA_DIRTY.__bss: 0x108
+  __DATA_DIRTY.__bss: 0x110
   __DATA_DIRTY.__common: 0x398
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libicucore.A.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
-  UUID: 664E059D-33CE-3F9C-A158-0473D53D40DD
-  Functions: 2633
-  Symbols:   4442
-  CStrings:  2552
+  UUID: FCB70563-6746-3AB1-A71C-4459F338C092
+  Functions: 2663
+  Symbols:   4481
+  CStrings:  2584
 
Symbols:
+ +[ABPredicate searchPeopleWithPredicate:options:withDelegate:]
+ -[ABNamePredicate authorizationContext]
+ -[ABNamePredicate setAuthorizationContext:]
+ -[ABPredicateSearchOptions addressBook]
+ -[ABPredicateSearchOptions authorizationContext]
+ -[ABPredicateSearchOptions dealloc]
+ -[ABPredicateSearchOptions initWithSortOrder:ranked:addressBook:authorizationContext:]
+ -[ABPredicateSearchOptions ranked]
+ -[ABPredicateSearchOptions sortOrder]
+ GCC_except_table114
+ GCC_except_table43
+ _ABCDBContextIsMissingPersonIndexStatistics
+ _ABCopyROWIDsForPeopleWithStorePrefixedGUIDs
+ _ABLimitedAccessContactIdentifierActiveState
+ _ABMigrationGateBegin
+ _ABMigrationGateEnd
+ _ABMigrationGateRenew
+ _ABMigrationGateTimeNow
+ _ABMigrationGateTimeNow.timebase_info
+ _ABMigrationGateWaitIfNeeded
+ _OBJC_CLASS_$_ABPredicateSearchOptions
+ _OBJC_IVAR_$_ABNamePredicate._authorizationContext
+ _OBJC_IVAR_$_ABPredicateSearchOptions._addressBook
+ _OBJC_IVAR_$_ABPredicateSearchOptions._authorizationContext
+ _OBJC_IVAR_$_ABPredicateSearchOptions._ranked
+ _OBJC_IVAR_$_ABPredicateSearchOptions._sortOrder
+ _OBJC_METACLASS_$_ABPredicateSearchOptions
+ __ABCDBContextIntegerResultForStatisticsQuery
+ __ABMigrationGateIsActive
+ __ABMigrationGateSetExpiry
+ __ABMigrationGateToken.once
+ __ABMigrationGateToken.token
+ __OBJC_$_INSTANCE_METHODS_ABPredicateSearchOptions
+ __OBJC_$_INSTANCE_VARIABLES_ABPredicateSearchOptions
+ __OBJC_$_PROP_LIST_ABPredicateSearchOptions
+ __OBJC_CLASS_RO_$_ABPredicateSearchOptions
+ __OBJC_METACLASS_RO_$_ABPredicateSearchOptions
+ ___ABIsMigratorProcess
+ ____ABMigrationGateToken_block_invoke
+ _mach_continuous_time
+ _mach_timebase_info
+ _notify_post
+ _notify_register_check
+ _notify_set_state
- GCC_except_table112
- GCC_except_table36
- _OUTLINED_FUNCTION_18
- _OUTLINED_FUNCTION_19
- _OUTLINED_FUNCTION_20
CStrings:
+ " ), all_person_ids(rowid, PersonLink%@) AS MATERIALIZED (SELECT pm.rowid, pm.PersonLink%@ FROM preferredmatched pm WHERE pm.PersonLink = -1 UNION ALL SELECT abp.rowid, abp.PersonLink%@ FROM preferredmatched pm JOIN ABPerson abp ON abp.PersonLink = pm.PersonLink WHERE pm.PersonLink != -1 %@) "
+ " AND guid IN (SELECT guid FROM LimitedAccess WHERE BundleID = ? AND IsActive = %d)"
+ " INNER JOIN LimitedAccess LimitedAccess_%d ON LimitedAccess_%d.guid = abp.guid AND LimitedAccess_%d.BundleID = ? AND LimitedAccess_%d.IsActive = %d "
+ "AB Migration - claimed database gate; clients will wait"
+ "AB Migration - database gate cleared after %llus"
+ "AB Migration - deferring database access until migration completes"
+ "AB Migration - failed to get database gate token"
+ "AB Migration - gate wait timed out after %.0fs; proceeding"
+ "AB Migration - released database gate"
+ "AB Migration - renewed claim on database gate"
+ "CFArrayRef ABAddressBookCopyPeopleWithLinkIdentifiers(ABAddressBookRef, CFArrayRef, CFStringRef)"
+ "Failed to check statistics: No database connection available"
+ "Failed to prepare statistics query: (%d) %{public}s, sql: %{public}@"
+ "Failed to run statistics query: (%d) %{public}s, sql: %{public}@"
+ "ORDER BY 2, 1 "
+ "ORDER BY 3, 4, 5, 2, 1 "
+ "Person indexes are missing statistics. Should analyze database."
+ "RepairedStorePrefixedGUIDs"
+ "SELECT EXISTS (SELECT 1 FROM ABPerson);"
+ "SELECT count() FROM sqlite_master AS m WHERE m.type = 'index' AND m.tbl_name = 'ABPerson' AND NOT EXISTS (SELECT 1 FROM sqlite_stat1 AS s WHERE s.idx = m.name);"
+ "SELECT count() FROM sqlite_master WHERE type = 'table' AND name = 'sqlite_stat1';"
+ "_Bool _repairStorePrefixedGUIDs(ABAddressBookRef)"
+ "all_person_ids.PersonLink, all_person_ids.rowid "
+ "com.apple.AddressBook.migration-in-progress"
+ "create temp table ABRepairedGUIDs as select ROWID as record_id, guid as old_guid, ab_generate_guid() as new_guid from ABPerson where guid like '%://%';"
+ "drop table if exists temp.ABRepairedGUIDs;"
+ "failed to begin store-prefixed guid repair (error %d)"
+ "failed to commit store-prefixed guid repair (error %d)"
+ "failed to repair %ld people with store-prefixed guids; marking repair as done so the database doctor is not relaunched for it"
+ "failed to update store-prefixed guids (error %d)"
+ "repaired %ld people with store-prefixed guids"
+ "select ROWID from ABPerson where guid like '%://%';"
+ "shouldRebuildSortKeysOOP = %@, shouldRebuildLinkDataOOP = %@, shouldRepairStorePrefixedGUIDsOOP = %@"
+ "store-prefixed guid repair database busy, retrying in %d seconds (attempt %d of %d)"
+ "update ABPerson set guid = (select new_guid from ABRepairedGUIDs where record_id = ABPerson.ROWID) where ROWID in (select record_id from ABRepairedGUIDs);"
+ "update LimitedAccess set guid = (select new_guid from ABRepairedGUIDs where old_guid = LimitedAccess.guid) where guid in (select old_guid from ABRepairedGUIDs);"
- " ), all_person_ids(rowid%@) AS NOT MATERIALIZED (SELECT pm.rowid%@ FROM preferredmatched pm WHERE pm.PersonLink = -1 UNION ALL SELECT abp.rowid%@ FROM preferredmatched pm JOIN ABPerson abp ON abp.PersonLink = pm.PersonLink WHERE pm.PersonLink != -1 ) "
- "CFArrayRef ABAddressBookCopyPeopleWithLinkIdentifiers(ABAddressBookRef, CFArrayRef)"
- "abp.PersonLink "
- "shouldRebuildSortKeysOOP = %@, shouldRebuildLinkDataOOP = %@"
```
