## ReminderKit

> `/System/Library/PrivateFrameworks/ReminderKit.framework/ReminderKit`

```diff

-4046.11.0.0.0
-  __TEXT.__text: 0x13bfac
-  __TEXT.__objc_methlist: 0x15c10
+4122.11.0.0.0
+  __TEXT.__text: 0x13cfcc
+  __TEXT.__objc_methlist: 0x15dc8
   __TEXT.__const: 0x1717
   __TEXT.__oslogstring: 0x11bbc
-  __TEXT.__cstring: 0xe51d
-  __TEXT.__gcc_except_tab: 0x80c0
+  __TEXT.__cstring: 0xe665
+  __TEXT.__gcc_except_tab: 0x809c
   __TEXT.__ustring: 0x2aa
   __TEXT.__dlopen_cstrs: 0xb4
-  __TEXT.__unwind_info: 0x6af0
+  __TEXT.__unwind_info: 0x6b60
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2a40
+  __DATA_CONST.__const: 0x2a98
   __DATA_CONST.__objc_classlist: 0xc28
   __DATA_CONST.__objc_catlist: 0xa8
   __DATA_CONST.__objc_protolist: 0x228
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x7bb0
+  __DATA_CONST.__objc_selrefs: 0x7c98
   __DATA_CONST.__objc_protorefs: 0x68
-  __DATA_CONST.__objc_superrefs: 0xa50
+  __DATA_CONST.__objc_superrefs: 0xa58
   __DATA_CONST.__objc_arraydata: 0x9a8
-  __DATA_CONST.__got: 0xf88
-  __AUTH_CONST.__const: 0x2d00
-  __AUTH_CONST.__cfstring: 0xe660
-  __AUTH_CONST.__objc_const: 0x24820
+  __DATA_CONST.__got: 0xf98
+  __AUTH_CONST.__const: 0x2d60
+  __AUTH_CONST.__cfstring: 0xe760
+  __AUTH_CONST.__objc_const: 0x249d0
   __AUTH_CONST.__weak_auth_got: 0x30
   __AUTH_CONST.__objc_arrayobj: 0x228
   __AUTH_CONST.__objc_intobj: 0xf0
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x4830
+  __AUTH.__objc_data: 0x47e0
   __AUTH.__data: 0x8
-  __DATA.__objc_ivar: 0x1158
+  __DATA.__objc_ivar: 0x1170
   __DATA.__data: 0x1aa4
-  __DATA.__bss: 0x574
+  __DATA.__bss: 0x55c
   __DATA.__common: 0x28
-  __DATA_DIRTY.__objc_data: 0x3160
+  __DATA_DIRTY.__objc_data: 0x31b0
   __DATA_DIRTY.__data: 0x8
-  __DATA_DIRTY.__bss: 0x210
+  __DATA_DIRTY.__bss: 0x220
   __DATA_DIRTY.__common: 0x180
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CloudKit.framework/CloudKit

   - /usr/lib/libicucore.A.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  UUID: CB26A53D-D71F-38DE-9163-629FDAF97955
-  Functions: 8808
-  Symbols:   14307
-  CStrings:  2973
+  UUID: 5A1D3294-4602-3EDD-BE09-AF86071012FA
+  Functions: 8844
+  Symbols:   14357
+  CStrings:  2983
 
Symbols:
+ +[REMRecurrenceRuleFormatter _symbolsCache]
+ +[REMRecurrenceRuleFormatter supportsSecureCoding]
+ -[REMAutoCategorizationActivity allReminderIDs]
+ -[REMDaemonUserDefaults disableWindowStateRestoration]
+ -[REMDaemonUserDefaults setDisableWindowStateRestoration:]
+ -[REMRecurrenceRuleFormatter .cxx_destruct]
+ -[REMRecurrenceRuleFormatter _andDaysOfWeekString:]
+ -[REMRecurrenceRuleFormatter _byDayOfWeekOrdinalStrings]
+ -[REMRecurrenceRuleFormatter _customByDayItemFormatLocalizedString]
+ -[REMRecurrenceRuleFormatter _customDayCombinationDescription:]
+ -[REMRecurrenceRuleFormatter _dayOfMonthAsString:]
+ -[REMRecurrenceRuleFormatter _fullDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:weeksOfTheYear:daysOfTheYear:setPositions:startDate:]
+ -[REMRecurrenceRuleFormatter _localizedOfMonthStringForMonth:]
+ -[REMRecurrenceRuleFormatter _localizedStringForKey:value:table:]
+ -[REMRecurrenceRuleFormatter _numberedWeekDayString:]
+ -[REMRecurrenceRuleFormatter _orDaysOfWeekString:]
+ -[REMRecurrenceRuleFormatter _readableMonths]
+ -[REMRecurrenceRuleFormatter _readableWeekDays]
+ -[REMRecurrenceRuleFormatter _shortDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:setPositions:date:]
+ -[REMRecurrenceRuleFormatter _stringForByDayOfWeek:setPositions:]
+ -[REMRecurrenceRuleFormatter _stringForDayOfWeek:]
+ -[REMRecurrenceRuleFormatter _stringForMonthNumber:]
+ -[REMRecurrenceRuleFormatter _stringWithFormat:]
+ -[REMRecurrenceRuleFormatter _symbols:fromCalendar:]
+ -[REMRecurrenceRuleFormatter _weekDayPositionAsString:]
+ -[REMRecurrenceRuleFormatter copyWithZone:]
+ -[REMRecurrenceRuleFormatter encodeWithCoder:]
+ -[REMRecurrenceRuleFormatter formattingContext]
+ -[REMRecurrenceRuleFormatter getObjectValue:forString:errorDescription:]
+ -[REMRecurrenceRuleFormatter initWithCoder:]
+ -[REMRecurrenceRuleFormatter locale]
+ -[REMRecurrenceRuleFormatter localizationBundle]
+ -[REMRecurrenceRuleFormatter referenceDate]
+ -[REMRecurrenceRuleFormatter setFormattingContext:]
+ -[REMRecurrenceRuleFormatter setLocale:]
+ -[REMRecurrenceRuleFormatter setLocalizationBundle:]
+ -[REMRecurrenceRuleFormatter setReferenceDate:]
+ -[REMRecurrenceRuleFormatter setStyle:]
+ -[REMRecurrenceRuleFormatter setTimeZone:]
+ -[REMRecurrenceRuleFormatter stringForObjectValue:]
+ -[REMRecurrenceRuleFormatter stringFromRecurrenceRule:referenceDate:]
+ -[REMRecurrenceRuleFormatter stringFromRepeatType:]
+ -[REMRecurrenceRuleFormatter style]
+ -[REMRecurrenceRuleFormatter timeZone]
+ -[REMXPCDaemonControllerExportedObject autoCategorizationDidFailForListID:reason:]
+ _OBJC_CLASS_$_NSCache
+ _OBJC_CLASS_$_NSFormatter
+ _OBJC_IVAR_$_REMRecurrenceRuleFormatter._formattingContext
+ _OBJC_IVAR_$_REMRecurrenceRuleFormatter._locale
+ _OBJC_IVAR_$_REMRecurrenceRuleFormatter._localizationBundle
+ _OBJC_IVAR_$_REMRecurrenceRuleFormatter._referenceDate
+ _OBJC_IVAR_$_REMRecurrenceRuleFormatter._style
+ _OBJC_IVAR_$_REMRecurrenceRuleFormatter._timeZone
+ _OBJC_METACLASS_$_NSFormatter
+ _RDGrocerySectionCoalesceOperationAuthor
+ _RDStoreControllerCoalesceGrocerySectionsMigrationAuthor
+ __OBJC_$_CLASS_PROP_LIST_REMRecurrenceRuleFormatter
+ __OBJC_$_INSTANCE_METHODS_REMRecurrenceRuleFormatter
+ __OBJC_$_INSTANCE_VARIABLES_REMRecurrenceRuleFormatter
+ __OBJC_$_PROP_LIST_REMRecurrenceRuleFormatter
+ __OBJC_CLASS_PROTOCOLS_$_REMRecurrenceRuleFormatter
+ ___132-[REMRecurrenceRuleFormatter _shortDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:setPositions:date:]_block_invoke
+ ___43+[REMRecurrenceRuleFormatter _symbolsCache]_block_invoke
+ ___45-[REMRecurrenceRuleFormatter _readableMonths]_block_invoke
+ ___47-[REMRecurrenceRuleFormatter _readableWeekDays]_block_invoke
+ ___79-[REMReminderDueDateDeltaAlertContextChangeItem _addOrUpdateDueDateDeltaAlert:]_block_invoke
+ ___block_descriptor_32_e29_"NSArray"16?0"NSCalendar"8l
+ ___block_descriptor_40_e8_32s_e37_B32?0"REMDueDateDeltaAlert"8Q16^B24ls32l8
+ __shortDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:setPositions:date:.__WeekdaysByDayArray
+ __shortDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:setPositions:date:.__WeekendsByDayArray
+ __shortDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:setPositions:date:.onceToken
+ __symbolsCache.cache
+ __symbolsCache.onceToken
+ _recurrenceCalendar
- +[REMRecurrenceRuleFormatter _andDaysOfWeekString:]
- +[REMRecurrenceRuleFormatter _byDayOfWeekOrdinalStrings]
- +[REMRecurrenceRuleFormatter _customByDayItemFormatLocalizedString]
- +[REMRecurrenceRuleFormatter _customDayCombinationDescription:]
- +[REMRecurrenceRuleFormatter _dayOfMonthAsString:]
- +[REMRecurrenceRuleFormatter _daysOfWeek]
- +[REMRecurrenceRuleFormatter _localizedOfMonthStringForMonth:]
- +[REMRecurrenceRuleFormatter _numberedWeekDayString:]
- +[REMRecurrenceRuleFormatter _orDaysOfWeekString:]
- +[REMRecurrenceRuleFormatter _readableMonths]
- +[REMRecurrenceRuleFormatter _readableWeekDays]
- +[REMRecurrenceRuleFormatter _stringForByDayOfWeek:setPositions:]
- +[REMRecurrenceRuleFormatter _stringForDayOfWeek:]
- +[REMRecurrenceRuleFormatter _stringForMonthNumber:]
- +[REMRecurrenceRuleFormatter _weekDayPositionAsString:]
- ___165+[REMRecurrenceRuleFormatter shortNaturalLanguageDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:setPositions:date:timeZone:lowercase:]_block_invoke
- __daysOfWeek.sDaysOfWeek
- _naturalLanguageDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:weeksOfTheYear:daysOfTheYear:setPositions:end:withStartDate:.readableMonthArray
- _naturalLanguageDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:weeksOfTheYear:daysOfTheYear:setPositions:end:withStartDate:.readableWeekDayArray
- _objc_sync_enter
- _objc_sync_exit
- _shortNaturalLanguageDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:setPositions:date:timeZone:lowercase:.__WeekdaysByDayArray
- _shortNaturalLanguageDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:setPositions:date:timeZone:lowercase:.__WeekendsByDayArray
- _shortNaturalLanguageDescriptionForFrequency:interval:daysOfTheWeek:daysOfTheMonth:monthsOfTheYear:setPositions:date:timeZone:lowercase:.onceToken
CStrings:
+ "-[NSCalendar standaloneMonthSymbols] invalid, reverting to US dates"
+ "-[NSCalendar standaloneWeekdaySymbols] invalid, reverting to US dates"
+ "@\"NSArray\"16@?0@\"NSCalendar\"8"
+ "B32@?0@\"REMDueDateDeltaAlert\"8Q16^B24"
+ "com.apple.remindd.RDGrocerySectionCoalesceOperation.author"
+ "com.apple.remindd.RDStoreController.CoalesceGrocerySectionsMigrationAuthor"
+ "disableWindowStateRestoration"
+ "formattingContext"
+ "referenceDate"
+ "standaloneMonthSymbols"
+ "standaloneWeekdaySymbols"
+ "style"
- "-[NSDateFormatter monthSymbols] invalid, reverting to US dates"
- "-[NSDateFormatter weekdaySymbols] invalid, reverting to US dates"
```
