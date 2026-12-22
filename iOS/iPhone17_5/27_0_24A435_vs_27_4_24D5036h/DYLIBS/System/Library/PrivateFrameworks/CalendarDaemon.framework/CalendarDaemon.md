## CalendarDaemon

> `/System/Library/PrivateFrameworks/CalendarDaemon.framework/CalendarDaemon`

### Sections with Same Size but Changed Content

- `__TEXT.__cstring`

```diff

-1246.0.0.0.0
-  __TEXT.__text: 0x76ebc
-  __TEXT.__objc_methlist: 0x6954
+1246.3.4.0.0
+  __TEXT.__text: 0x7815c
+  __TEXT.__objc_methlist: 0x69cc
   __TEXT.__cstring: 0x7520
-  __TEXT.__const: 0x190
-  __TEXT.__oslogstring: 0x8da3
-  __TEXT.__gcc_except_tab: 0x1b20
+  __TEXT.__const: 0x1a0
+  __TEXT.__oslogstring: 0x8de5
+  __TEXT.__gcc_except_tab: 0x1c00
   __TEXT.__dlopen_cstrs: 0xc0
   __TEXT.__ustring: 0x4
-  __TEXT.__unwind_info: 0x1d48
+  __TEXT.__unwind_info: 0x1d78
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2200
+  __DATA_CONST.__const: 0x22a0
   __DATA_CONST.__objc_classlist: 0x420
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x1c8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3538
+  __DATA_CONST.__objc_selrefs: 0x3588
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x2d0
   __DATA_CONST.__objc_arraydata: 0x350
-  __DATA_CONST.__got: 0xa70
+  __DATA_CONST.__got: 0xa98
   __AUTH_CONST.__const: 0x8c0
   __AUTH_CONST.__cfstring: 0x7e60
-  __AUTH_CONST.__objc_const: 0xce80
+  __AUTH_CONST.__objc_const: 0xcee0
   __AUTH_CONST.__objc_intobj: 0x498
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0x1c68
-  __AUTH.__objc_data: 0x1b80
+  __AUTH_CONST.__auth_got: 0x1c98
+  __AUTH.__objc_data: 0x8c0
   __AUTH.__data: 0xa50
-  __DATA.__objc_ivar: 0x860
+  __DATA.__objc_ivar: 0x86c
   __DATA.__data: 0x1728
   __DATA.__bss: 0x220
   __DATA.__common: 0x18
-  __DATA_DIRTY.__objc_data: 0xdc0
+  __DATA_DIRTY.__objc_data: 0x2080
   __DATA_DIRTY.__bss: 0xd8
   __DATA_DIRTY.__common: 0x18
   - /System/Library/Frameworks/Accounts.framework/Accounts

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
   - /usr/lib/libz.1.dylib
-  UUID: D5D1DB12-E44C-312A-AD7B-5C44634F7ADB
-  Functions: 2347
-  Symbols:   5599
-  CStrings:  1818
+  UUID: 46E93B8C-84D8-3BDC-BF96-E2FB487E3EB6
+  Functions: 2361
+  Symbols:   5635
+  CStrings:  1819
 
Symbols:
+ +[CADOperationGroupUtil _defaultCalendarIDForNewEventsInStoreWithID:connection:inDatabase:updateDefaultIfNeeded:defaultExists:]
+ +[CADSpotlightIndexer _mainOccurrenceExistsForEvent:isRecurring:]
+ -[CADInMemoryChangeTimestamp hash]
+ -[CADInMemoryChangeTimestamp isEqual:]
+ -[CADSpotlightIndexer _isJunkOrMaybeJunkEvent:]
+ -[CADSpotlightIndexer _performContinueReindexWithState:]
+ -[CADSpotlightIndexer _performIncrementalUpdate]
+ -[CADSpotlightIndexer _reindexEventsWithUUIDs:calendarsWithUUIDs:requestedItemCount:]
+ -[CADSpotlightIndexer _shouldPermitOrganizerWithEmail:phoneNumber:]
+ -[CADSpotlightIndexer _withOrganizerPermitCache:]
+ -[CADStatsCalendars accountTypeForStore:]
+ -[CADStatsReminders eventDictionaries]
+ -[CADXPCImplementation(CADDatabaseOperationGroup) insert:deletes:updates:insertedObjectIDMap:inDatabase:selfTimestamp:]
+ GCC_except_table113
+ GCC_except_table44
+ GCC_except_table46
+ GCC_except_table53
+ GCC_except_table55
+ GCC_except_table68
+ GCC_except_table99
+ _ACAccountTypeIdentifierAppleAccount
+ _ACAccountTypeIdentifierExchange
+ _ACAccountTypeIdentifierGmail
+ _ACAccountTypeIdentifierYahoo
+ _CalCalendarItemCopyExceptionDatesForRecurrences
+ _CalDatabaseClearDefaultCalendarIfDefaultIsInAuxDatabaseWithID
+ _CalDatabaseCopyAttendeeWithUID
+ _CalDatabaseCopyOrCreateDefaultCalendarForNewEventsUpdateIfNeeded
+ _CalDatabaseSaveWithOptionsAndOutSelfTimestamp
+ _CalEventCopySelfAttendee
+ _OBJC_IVAR_$_CADSpotlightIndexer._organizerPermitCache
+ _OBJC_IVAR_$_CADStatsCalendarInfo._accountType
+ _OBJC_IVAR_$_CADStatsCalendarInfo._storeType
+ ___48-[CADSpotlightIndexer _performIncrementalUpdate]_block_invoke
+ ___56-[CADSpotlightIndexer _performContinueReindexWithState:]_block_invoke
+ ___67-[CADSpotlightIndexer _shouldPermitOrganizerWithEmail:phoneNumber:]_block_invoke
+ ___85-[CADSpotlightIndexer _reindexEventsWithUUIDs:calendarsWithUUIDs:requestedItemCount:]_block_invoke
+ ___block_descriptor_112_e8_32s40s48s56s64s72s80s88s96s104r_e340_v20?0i8^{CalDatabase={__CFRuntimeBase=QAQ}Q^{CPRecordStore}^{CalEventOccurrenceCache}^{CalScheduledTaskCache}^v^v^{__CFDictionary}^{__CFDictionary}{os_unfair_lock_s=I}II^{__CFArray}^{__CFString}^{__CFArray}ii^{__CFString}^{__CFURL}^{__CFString}^{__CFString}Qiii?{_opaque_pthread_mutex_t=q[56c]}B^{__CFArray}B^{__CFSet}*IIiQBBBBBBB}12lr104l8s32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8s96l8
+ ___block_descriptor_112_e8_32s40s48s56s64s72s80s88s96s104r_e340_v20?0i8^{CalDatabase={__CFRuntimeBase=QAQ}Q^{CPRecordStore}^{CalEventOccurrenceCache}^{CalScheduledTaskCache}^v^v^{__CFDictionary}^{__CFDictionary}{os_unfair_lock_s=I}II^{__CFArray}^{__CFString}^{__CFArray}ii^{__CFString}^{__CFURL}^{__CFString}^{__CFString}Qiii?{_opaque_pthread_mutex_t=q[56c]}B^{__CFArray}B^{__CFSet}*IIiQBBBBBBB}12ls32l8s40l8s48l8s56l8r104l8s64l8s72l8s80l8s88l8s96l8
+ ___block_descriptor_56_e8_32s40s48r_e344_v28?0i8^{CalDatabase={__CFRuntimeBase=QAQ}Q^{CPRecordStore}^{CalEventOccurrenceCache}^{CalScheduledTaskCache}^v^v^{__CFDictionary}^{__CFDictionary}{os_unfair_lock_s=I}II^{__CFArray}^{__CFString}^{__CFArray}ii^{__CFString}^{__CFURL}^{__CFString}^{__CFString}Qiii?{_opaque_pthread_mutex_t=q[56c]}B^{__CFArray}B^{__CFSet}*IIiQBBBBBBB}12^B20ls32l8r48l8s40l8
+ ___block_descriptor_64_e8_32s40s48r56r_e352_v28?0i8"NSArray"12^{CalDatabase={__CFRuntimeBase=QAQ}Q^{CPRecordStore}^{CalEventOccurrenceCache}^{CalScheduledTaskCache}^v^v^{__CFDictionary}^{__CFDictionary}{os_unfair_lock_s=I}II^{__CFArray}^{__CFString}^{__CFArray}ii^{__CFString}^{__CFURL}^{__CFString}^{__CFString}Qiii?{_opaque_pthread_mutex_t=q[56c]}B^{__CFArray}B^{__CFSet}*IIiQBBBBBBB}20ls32l8s40l8r48l8r56l8
+ ___block_descriptor_64_e8_32s40s48s56s_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_64_e8_32s40s48s_e344_v28?0i8^{CalDatabase={__CFRuntimeBase=QAQ}Q^{CPRecordStore}^{CalEventOccurrenceCache}^{CalScheduledTaskCache}^v^v^{__CFDictionary}^{__CFDictionary}{os_unfair_lock_s=I}II^{__CFArray}^{__CFString}^{__CFArray}ii^{__CFString}^{__CFURL}^{__CFString}^{__CFString}Qiii?{_opaque_pthread_mutex_t=q[56c]}B^{__CFArray}B^{__CFSet}*IIiQBBBBBBB}12^B20ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48s56s64r_e340_v20?0i8^{CalDatabase={__CFRuntimeBase=QAQ}Q^{CPRecordStore}^{CalEventOccurrenceCache}^{CalScheduledTaskCache}^v^v^{__CFDictionary}^{__CFDictionary}{os_unfair_lock_s=I}II^{__CFArray}^{__CFString}^{__CFArray}ii^{__CFString}^{__CFURL}^{__CFString}^{__CFString}Qiii?{_opaque_pthread_mutex_t=q[56c]}B^{__CFArray}B^{__CFSet}*IIiQBBBBBBB}12ls32l8r64l8s40l8s48l8s56l8
+ ___block_descriptor_80_e8_32s40r48r56r64r72r_e76_v40?0i8"NSDictionary"12"NSDictionary"20"CADInMemoryChangeTimestamp"28B36lr40l8r48l8r56l8r64l8s32l8r72l8
+ ___block_descriptor_80_e8_32s40s48s56s_e8_B12?0B8ls32l8s40l8s48l8s56l8
+ ___block_descriptor_92_e8_32s40s48s56s64s72s80r_e340_v20?0i8^{CalDatabase={__CFRuntimeBase=QAQ}Q^{CPRecordStore}^{CalEventOccurrenceCache}^{CalScheduledTaskCache}^v^v^{__CFDictionary}^{__CFDictionary}{os_unfair_lock_s=I}II^{__CFArray}^{__CFString}^{__CFArray}ii^{__CFString}^{__CFURL}^{__CFString}^{__CFString}Qiii?{_opaque_pthread_mutex_t=q[56c]}B^{__CFArray}B^{__CFSet}*IIiQBBBBBBB}12lr80l8s32l8s40l8s48l8s56l8s64l8s72l8
+ _kCADSpotlightIndexerMediumReindexRetryInterval
+ _kCalDatabaseSaveOptionsDefaultOptions
- +[CADOperationGroupUtil defaultCalendarIDForNewEventsInStoreWithID:connection:inDatabase:defaultExists:]
- -[CADStatsReminders reminderDictionaries]
- -[CADXPCImplementation(CADDatabaseOperationGroup) insert:deletes:updates:insertedObjectIDMap:inDatabase:]
- GCC_except_table102
- GCC_except_table30
- GCC_except_table45
- GCC_except_table88
- ___block_descriptor_104_e8_32s40s48s56s64s72s80s88s96r_e340_v20?0i8^{CalDatabase={__CFRuntimeBase=QAQ}Q^{CPRecordStore}^{CalEventOccurrenceCache}^{CalScheduledTaskCache}^v^v^{__CFDictionary}^{__CFDictionary}{os_unfair_lock_s=I}II^{__CFArray}^{__CFString}^{__CFArray}ii^{__CFString}^{__CFURL}^{__CFString}^{__CFString}Qiii?{_opaque_pthread_mutex_t=q[56c]}B^{__CFArray}B^{__CFSet}*IIiQBBBBBBB}12lr96l8s32l8s40l8s48l8s56l8s64l8s72l8s80l8s88l8
- ___block_descriptor_104_e8_32s40s48s56s64s72s80s88s96r_e340_v20?0i8^{CalDatabase={__CFRuntimeBase=QAQ}Q^{CPRecordStore}^{CalEventOccurrenceCache}^{CalScheduledTaskCache}^v^v^{__CFDictionary}^{__CFDictionary}{os_unfair_lock_s=I}II^{__CFArray}^{__CFString}^{__CFArray}ii^{__CFString}^{__CFURL}^{__CFString}^{__CFString}Qiii?{_opaque_pthread_mutex_t=q[56c]}B^{__CFArray}B^{__CFSet}*IIiQBBBBBBB}12ls32l8s40l8s48l8s56l8r96l8s64l8s72l8s80l8s88l8
- ___block_descriptor_64_e8_32r40r48r56r_e76_v40?0i8"NSDictionary"12"NSDictionary"20"CADInMemoryChangeTimestamp"28B36lr32l8r40l8r48l8r56l8
- ___block_descriptor_64_e8_32s40s48s56s_e344_v28?0i8^{CalDatabase={__CFRuntimeBase=QAQ}Q^{CPRecordStore}^{CalEventOccurrenceCache}^{CalScheduledTaskCache}^v^v^{__CFDictionary}^{__CFDictionary}{os_unfair_lock_s=I}II^{__CFArray}^{__CFString}^{__CFArray}ii^{__CFString}^{__CFURL}^{__CFString}^{__CFString}Qiii?{_opaque_pthread_mutex_t=q[56c]}B^{__CFArray}B^{__CFSet}*IIiQBBBBBBB}12^B20ls32l8s40l8s48l8s56l8
- ___block_descriptor_80_e8_32s40s48s56s64s72r_e340_v20?0i8^{CalDatabase={__CFRuntimeBase=QAQ}Q^{CPRecordStore}^{CalEventOccurrenceCache}^{CalScheduledTaskCache}^v^v^{__CFDictionary}^{__CFDictionary}{os_unfair_lock_s=I}II^{__CFArray}^{__CFString}^{__CFArray}ii^{__CFString}^{__CFURL}^{__CFString}^{__CFString}Qiii?{_opaque_pthread_mutex_t=q[56c]}B^{__CFArray}B^{__CFSet}*IIiQBBBBBBB}12lr72l8s32l8s40l8s48l8s56l8s64l8
- ___block_descriptor_80_e8_32s40s48s56s64s_e8_B12?0B8ls32l8s40l8s48l8s56l8s64l8
CStrings:
+ "Failed to get container info for account %{public}@: %@"
+ "Skip indexing event that is or could be junk"
+ "integration:reminders"
- "Skip indexing event marked as junk"
- "integration.reminders"
```
