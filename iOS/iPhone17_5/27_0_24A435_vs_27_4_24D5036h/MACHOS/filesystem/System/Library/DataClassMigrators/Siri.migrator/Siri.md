## Siri

> `/System/Library/DataClassMigrators/Siri.migrator/Siri`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_const`
- `__DATA.__objc_data`

```diff

-3600.68.61.11.11
-  __TEXT.__text: 0x3f80
-  __TEXT.__auth_stubs: 0x470
-  __TEXT.__objc_stubs: 0xbc0
-  __TEXT.__objc_methlist: 0x1d0
+3615.1.3.0.0
+  __TEXT.__text: 0x4850
+  __TEXT.__auth_stubs: 0x4e0
+  __TEXT.__objc_stubs: 0xd80
+  __TEXT.__objc_methlist: 0x22c
   __TEXT.__const: 0x34
-  __TEXT.__cstring: 0x90c
-  __TEXT.__oslogstring: 0xa79
+  __TEXT.__cstring: 0xa85
+  __TEXT.__oslogstring: 0xf14
   __TEXT.__objc_classname: 0xd
-  __TEXT.__objc_methname: 0x9d3
-  __TEXT.__objc_methtype: 0x47
-  __TEXT.__unwind_info: 0xd8
+  __TEXT.__objc_methname: 0xd24
+  __TEXT.__objc_methtype: 0x90
+  __TEXT.__unwind_info: 0xf0
   __DATA_CONST.__const: 0x10
-  __DATA_CONST.__cfstring: 0x680
+  __DATA_CONST.__cfstring: 0x7c0
   __DATA_CONST.__objc_classlist: 0x8
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_intobj: 0x48
-  __DATA_CONST.__auth_got: 0x240
-  __DATA_CONST.__got: 0x130
+  __DATA_CONST.__auth_got: 0x278
+  __DATA_CONST.__got: 0x148
   __DATA.__objc_const: 0x90
-  __DATA.__objc_selrefs: 0x318
+  __DATA.__objc_selrefs: 0x388
   __DATA.__objc_data: 0x50
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 3CF8D926-AC9C-31C2-984C-E8EDD30FCA8C
-  Functions: 40
-  Symbols:   121
-  CStrings:  234
+  UUID: 499F6CE4-F57C-35E9-82DE-4ACBA86EE7A2
+  Functions: 48
+  Symbols:   130
+  CStrings:  273
 
Symbols:
+ _AFBuildVersion
+ _AFIsAffectedBy2026Incident
+ _AFIsHomePod
+ _AFIsLinwoodEnabled
+ _AFPublicPreferencesSynchronize
+ _OBJC_CLASS_$_NSDate
+ _OBJC_CLASS_$_NSMutableDictionary
+ _TCCAccessReset
+ __AFPublicPreferencesBoolValueForKey
+ _objc_release_x26
+ _objc_release_x27
+ _objc_release_x28
+ _objc_retain_x27
+ _objc_retain_x5
- _AFIsHorseman
- _AFIsLinwoodFFEnabled
- __AFSupportPreferencesBoolValueForKey
- _objc_release_x25
- _objc_retain_x25
CStrings:
+ "%s App Access exclusion list migration has already been performed (isRestorePass=%{BOOL}d). Skipping."
+ "%s App Clips: \"Learn from App Clips\" is OFF — adding com.apple.app-clips to deny set."
+ "%s App Clips: \"Learn from App Clips\" is ON (or unset/default) — not adding from this signal."
+ "%s Failed to reset kTCCServiceSiriAccess entries. Proceeding with migration anyway (writes are idempotent)."
+ "%s Failed to set TCC denial for bundle %@. [sources: LFTA=%@, ShowContent=%@, ShowApp=%@]"
+ "%s Marked %@ as denied in kTCCServiceSiriAccess. [sources: LFTA=%@, ShowContent=%@, ShowApp=%@]"
+ "%s Marking restore-pass App Access exclusion list migration as complete."
+ "%s No 3.0 data sharing answer. Setting Siri Classic."
+ "%s Not affected — does not apply."
+ "%s Not recording the backed-up App Access exclusion list marker (disposition=0x%lx, alreadyPresent=%{BOOL}d)."
+ "%s Pre-migration reset check: hasV1Flag=%{BOOL}d, isLinwoodEnabled=%{BOOL}d, isRestorePass=%{BOOL}d"
+ "%s Recording the backed-up App Access exclusion list marker so a restore from this device skips re-derivation."
+ "%s Resetting all kTCCServiceSiriAccess entries."
+ "%s Restore-from-backup pass (restoredBackupBuildVersion=%@, backedUpMigratedMarker=%{BOOL}d) — the backup already carries a curated exclusion list. Leaving the restored kTCCServiceSiriAccess records alone."
+ "%s Restore-from-backup pass (restoredBackupBuildVersion=%@, backedUpMigratedMarker=%{BOOL}d) — the backup predates the exclusion list. Re-deriving even though the standard one-shot flag may be set."
+ "%s Source counts — LFTA-off: %lu, Show-Content-off: %lu, Show-App-off: %lu, Locked (excluded): %lu, AppClips-Learn-off: %@, union to migrate: %lu."
+ "%s Successfully reset kTCCServiceSiriAccess entries."
+ "%s completion=%{public}@ disposition=0x%lx — already performed, or nothing on disk to migrate yet. Skipping."
+ "(unknown)"
+ "-[SiriMigrator _markAppAccessExclusionListMigratedInBackedUpDomainForDisposition:]"
+ "-[SiriMigrator performSiriAIDowngradeWithoutDataSharingV3IfNeeded]"
+ "AppAccessExclusionListMigrated"
+ "AppAccessExclusionListMigrationPerformedV2"
+ "AppAccessExclusionListRestoreMigrationPerformed"
+ "B24@0:8@16"
+ "B24@0:8I16B20"
+ "B28@0:8@16B24"
+ "Build Version"
+ "Date"
+ "SiriAIDowngradeWithoutDataSharingV3"
+ "SiriAIDowngradeWithoutDataSharingV3Completed"
+ "SuggestionsLearnFromAppClips"
+ "_appAccessExclusionListMigrationActionForRestorePass:restoreMigrationAlreadyPerformed:migrationAlreadyPerformed:restoredBackupBuildVersion:hasBackedUpMigratedMarker:"
+ "_backupBuildVersionPredatesAppAccessExclusionList:"
+ "_markAppAccessExclusionListMigratedInBackedUpDomain"
+ "_markAppAccessExclusionListMigratedInBackedUpDomainForDisposition:"
+ "_markAppAccessExclusionListRestoreMigrationPerformed"
+ "_shouldRederiveAppAccessExclusionListForRestoredBackupBuildVersion:hasBackedUpMigratedMarker:"
+ "_shouldWriteBackedUpAppAccessExclusionListMarkerForDisposition:markerAlreadyPresent:"
+ "appendToSiriDataSharingOptInStatusHistory:previousOptInStatus:statusChangeSource:reason:"
+ "characterAtIndex:"
+ "com.apple.app-clips"
+ "com.apple.gms.availability"
+ "com.apple.gms.enhancedSiri.wasEverAvailable"
+ "date"
+ "dictionary"
+ "isEnabledForDataclass:"
+ "length"
+ "markSiriAIDowngradeWithoutDataSharingV3Performed"
+ "performSiriAIDowngradeWithoutDataSharingV3IfNeeded"
+ "q40@0:8B16B20B24@28B36"
+ "removeAppleIntelligenceFallback"
+ "removeObjectForKey:"
+ "setObject:forKeyedSubscript:"
+ "shouldEvaluateSiriAIDowngradeWithoutDataSharingV3ForDisposition:alreadyPerformed:"
+ "siriDataSharingOptInStatus"
+ "uppercaseString"
+ "v20@0:8I16"
- "%s Device is not an internal install. Skipping."
- "%s Failed to set TCC denial for bundle %@. [sources: LFTA=%@, ShowContent=%@, ShowApp=%@, Locked=%@]"
- "%s Feature is not enabled. Skipping."
- "%s Marked %@ as denied in kTCCServiceSiriAccess. [sources: LFTA=%@, ShowContent=%@, ShowApp=%@, Locked=%@]"
- "%s Marking one-time reset as complete."
- "%s One-time App Access exclusion list migration has already been performed. Skipping."
- "%s One-time reset has already been performed. Skipping."
- "%s Setting opt-in value to unspecified."
- "%s Source counts — LFTA-off: %lu, Show-Content-off: %lu, Show-App-off: %lu, Locked: %lu, Hidden (excluded): %lu, union to migrate: %lu."
- "-[SiriMigrator _performInternalSiriDataSharingResetIfNeeded]"
- "InternalSiriDataSharingResetPerformed"
- "SiriMigratorInternalReset"
- "_bundleIdsWithHiddenApps"
- "_performInternalSiriDataSharingResetIfNeeded"
- "cloudSyncEnabled"
- "hiddenAppBundleIdentifiers"
- "saveAccount:withCompletionHandler:"
- "set"
- "setEnabled:forDataclass:"
```
