## backupd

> `/System/Library/PrivateFrameworks/MobileBackup.framework/backupd`

### Sections with Same Size but Changed Content

- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_fieldmd`
- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_types`
- `__TEXT.__swift5_capture`
- `__TEXT.__swift5_protos`
- `__TEXT.__swift5_mpenum`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__got`
- `__DATA.__objc_data`

```diff

-3039.2.2.0.0
-  __TEXT.__text: 0x247be4
+3039.80.2.0.0
+  __TEXT.__text: 0x24899c
   __TEXT.__auth_stubs: 0x32a0
-  __TEXT.__objc_stubs: 0x28100
-  __TEXT.__objc_methlist: 0x15ea4
-  __TEXT.__const: 0x1820
-  __TEXT.__objc_classname: 0x2140
-  __TEXT.__objc_methname: 0x3776a
-  __TEXT.__objc_methtype: 0x65e6
+  __TEXT.__objc_stubs: 0x28200
+  __TEXT.__objc_methlist: 0x15ef4
+  __TEXT.__const: 0x1830
+  __TEXT.__objc_classname: 0x2156
+  __TEXT.__objc_methname: 0x3784a
+  __TEXT.__objc_methtype: 0x65c4
   __TEXT.__constg_swiftt: 0x7ec
-  __TEXT.__swift5_typeref: 0xcfa
+  __TEXT.__swift5_typeref: 0xd08
   __TEXT.__swift5_reflstr: 0xeb2
   __TEXT.__swift5_fieldmd: 0xca0
   __TEXT.__swift5_builtin: 0xf0
   __TEXT.__swift5_assocty: 0x90
-  __TEXT.__cstring: 0x687bb
+  __TEXT.__cstring: 0x68afb
   __TEXT.__swift5_proto: 0x98
   __TEXT.__swift5_types: 0xa4
   __TEXT.__swift5_capture: 0x3cc
   __TEXT.__swift5_protos: 0x8
   __TEXT.__swift5_mpenum: 0x1c
-  __TEXT.__oslogstring: 0x313eb
-  __TEXT.__gcc_except_tab: 0x9d54
+  __TEXT.__oslogstring: 0x316e0
+  __TEXT.__gcc_except_tab: 0xa0cc
   __TEXT.__ustring: 0x4
-  __TEXT.__unwind_info: 0x6200
+  __TEXT.__unwind_info: 0x6208
   __TEXT.__eh_frame: 0x1cd8
-  __DATA_CONST.__const: 0x7dc0
+  __DATA_CONST.__const: 0x7de8
   __DATA_CONST.__cfstring: 0x1aee0
   __DATA_CONST.__objc_classlist: 0x990
-  __DATA_CONST.__objc_catlist: 0xd0
+  __DATA_CONST.__objc_catlist: 0xd8
   __DATA_CONST.__objc_protolist: 0x270
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0xe0
   __DATA_CONST.__objc_superrefs: 0x6a0
   __DATA_CONST.__objc_intobj: 0x3d8
-  __DATA_CONST.__objc_arraydata: 0xca0
+  __DATA_CONST.__objc_arraydata: 0xca8
   __DATA_CONST.__objc_dictobj: 0x230
   __DATA_CONST.__objc_arrayobj: 0x540
   __DATA_CONST.__auth_got: 0x1960
   __DATA_CONST.__got: 0xf30
-  __DATA_CONST.__auth_ptr: 0x298
-  __DATA.__objc_const: 0x23780
-  __DATA.__objc_selrefs: 0xb7b8
+  __DATA_CONST.__auth_ptr: 0x2a0
+  __DATA.__objc_const: 0x237b8
+  __DATA.__objc_selrefs: 0xb7e0
   __DATA.__objc_ivar: 0x19a0
   __DATA.__objc_data: 0x6b30
-  __DATA.__data: 0x2378
+  __DATA.__data: 0x2388
   __DATA.__bss: 0x1938
   __DATA.__common: 0x48
   - /System/Library/Frameworks/Accounts.framework/Accounts

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: CDE21034-5010-32BF-841C-90F864D80C8C
-  Functions: 8928
+  UUID: DD4E4990-F346-384F-B908-95DD4423AB4A
+  Functions: 8933
   Symbols:   1316
-  CStrings:  18402
+  CStrings:  18423
 
CStrings:
+ "-[NSString(MBFollowUpNameSpacing) mb_fetchFollowUpIdentifier:accountIdentifier:]"
+ "=ck-account= uuid:%@ device:%@"
+ "=ckrestore-engine= Failed to fetch app for bundleID %@: %@"
+ "=ckrestore-engine= No app to uninstall for %@"
+ "=ckrestore-engine= Not installing app for %@ as it doesn't reside on the intended volume"
+ "=diag= Aborting directory node enumeration, too many dirents under %{public}s"
+ "=diag= Aborting readdir_r, too many dirents under %{public}s"
+ "=diag= Failed to enumerate directory nodes under %{public}s"
+ "=diag= Failed to find the file using getattrlistbulk (%u)"
+ "=diag= getattrlistbulk found file entry (%u) for %@: %@"
+ "=drive-domain-delegate= Not creating safe harbour for %@ with invalid container type (%@)"
+ "=pc= open_dprotected_np could not open file at %s: %{errno}d"
+ "=scheduler= No device record found:%@ (dateOfLastBackup): %@"
+ "=scheduler= Not rescheduling the next WiFi backup at %@ because there is already a DAS backup scheduled at %@"
+ "=scheduler= Not rescheduling the next battery backup at %@ because there is already a DAS backup scheduled at %@"
+ "=scheduler= Not rescheduling the next cellular backup at %@ because there is already a DAS backup scheduled at %@"
+ "Creating the sync zone for account %{public}@(%{public}@) id:%{public}@ gid:%{public}@ gn:%{public}@"
+ "MBFollowUpNameSpacing"
+ "Unexpected attempt summary plist root: %@"
+ "canReuseActivityScheduledFor:"
+ "getattrlist"
+ "logFetchedDevices"
+ "mb_fetchFollowUpIdentifier:accountIdentifier:"
+ "mb_followUpItemWithFollowUpIdentifier:account:"
+ "mb_nameSpacedIdentifierForFollowUpIdentifier:accountIdentifier:"
+ "outAccountIdentifier"
+ "outFollowUpIdentifier"
+ "repairedDomainCount"
+ "setTimeoutIntervalForResource:"
+ "v32@0:8^@16^@24"
- "=ckrestore-engine= Failed to find user app %@: %@"
- "=scheduler= Not scheduling the next WiFi backup at %@ because there is already a DAS backup scheduled at %@"
- "=scheduler= Not scheduling the next battery backup at %@ because there is already a DAS backup scheduled at %@"
- "=scheduler= Not scheduling the next cellular backup at %@ because there is a DAS backup scheduled at %@"
- "Creating the sync zone for account %{public}@(%{public}@)"
- "MB_PREBUDDY_PERCENT_BACKED_UP_DISABLED_CATEGORIES"
- "MB_PREBUDDY_PERCENT_BACKED_UP_DISABLED_CATEGORIES_ETA"
- "runEncodingTask:reply:"
- "v32@0:8@\"MBFileEncodingTask\"16@?<v@?@\"NSError\">24"
```
