## nsurlsessiond

> `/usr/libexec/nsurlsessiond`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__objc_arrayobj`

```diff

-3896.100.1.2.1
-  __TEXT.__text: 0x82eb8
-  __TEXT.__auth_stubs: 0x11d0
+3896.400.1.0.0
+  __TEXT.__text: 0x86260
+  __TEXT.__auth_stubs: 0x1220
   __TEXT.__lazy_helpers: 0xfc
-  __TEXT.__objc_stubs: 0xa940
-  __TEXT.__objc_methlist: 0x61bc
+  __TEXT.__objc_stubs: 0xaca0
+  __TEXT.__objc_methlist: 0x63b4
   __TEXT.__const: 0x270
-  __TEXT.__gcc_except_tab: 0xe5d4
-  __TEXT.__cstring: 0x3a89
-  __TEXT.__objc_methname: 0xf03c
-  __TEXT.__objc_classname: 0xb94
-  __TEXT.__objc_methtype: 0x2f57
-  __TEXT.__oslogstring: 0xf76e
-  __TEXT.__unwind_info: 0x2df0
-  __DATA_CONST.__const: 0x15c0
-  __DATA_CONST.__cfstring: 0x1dc0
-  __DATA_CONST.__objc_classlist: 0x238
+  __TEXT.__gcc_except_tab: 0xeb08
+  __TEXT.__cstring: 0x4345
+  __TEXT.__objc_methname: 0xf717
+  __TEXT.__objc_classname: 0xbd1
+  __TEXT.__objc_methtype: 0x2fbd
+  __TEXT.__oslogstring: 0x100b4
+  __TEXT.__unwind_info: 0x2f20
+  __DATA_CONST.__const: 0x1898
+  __DATA_CONST.__cfstring: 0x20e0
+  __DATA_CONST.__objc_classlist: 0x240
   __DATA_CONST.__objc_catlist: 0x38
-  __DATA_CONST.__objc_protolist: 0x130
+  __DATA_CONST.__objc_protolist: 0x138
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x228

   __DATA_CONST.__objc_arraydata: 0x18
   __DATA_CONST.__objc_dictobj: 0x28
   __DATA_CONST.__objc_arrayobj: 0x18
-  __DATA_CONST.__auth_got: 0x900
-  __DATA_CONST.__got: 0x7a0
+  __DATA_CONST.__auth_got: 0x928
+  __DATA_CONST.__got: 0x7b0
   __DATA_CONST.__auth_ptr: 0x8
-  __DATA.__objc_const: 0x8cf8
-  __DATA.__objc_selrefs: 0x3718
-  __DATA.__objc_ivar: 0x6d0
-  __DATA.__objc_data: 0x1630
+  __DATA.__objc_const: 0x9000
+  __DATA.__objc_selrefs: 0x3820
+  __DATA.__objc_ivar: 0x6f0
+  __DATA.__objc_data: 0x1680
   __DATA.__lazy_load_got: 0x18
-  __DATA.__data: 0xe4c
-  __DATA.__bss: 0x138
+  __DATA.__data: 0xeac
+  __DATA.__bss: 0x148
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/CFNetwork.framework/CFNetwork
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
-  UUID: C75AA48B-BC77-3862-A87B-7742348C58E9
-  Functions: 2074
-  Symbols:   516
-  CStrings:  3843
+  UUID: 58FE94F6-B40C-3438-9B00-AE807AF9AA79
+  Functions: 2121
+  Symbols:   523
+  CStrings:  3999
 
Symbols:
+ _AnalyticsSendEventLazy
+ _NSCocoaErrorDomain
+ _OBJC_CLASS_$_AVAssetDownloadLiveActivity
+ _SecTaskGetCodeSignStatus
+ _SecTaskGetValidationCategory
+ __CFN_isForegroundOnlyAVAssetDownloadIdentifier
+ _sysctlbyname
CStrings:
+ "\t"
+ "%{public}@ cancelling foreground-only AVAssetDownload: client disconnected"
+ "%{public}@ eligible for a Live Activity"
+ "%{public}@ no Live Activity: %{public}s"
+ "%{public}@ no Live Activity: foreground-only session"
+ "0x%08x (%@)"
+ "@\"NDAVBackgroundSession\""
+ "@\"NSDictionary\"8@?0"
+ "AVAssetDownloadFailOnRetryableError"
+ "AVAssetDownloadLiveActivityDownload"
+ "AVAssetDownloadTaskLiveActivityEnabledKey"
+ "B40@0:8@16^i24^B32"
+ "B60@0:8{?=[8I]}16@48B56"
+ "CREATE INDEX IF NOT EXISTS idx_session_tasks_session_bundle ON session_tasks(session_id, bundle_id);"
+ "CREATE TABLE IF NOT EXISTS clients ( bundle_id text NOT NULL, identity_tier int NOT NULL, ls_tracked int NOT NULL, last_seen real, UNIQUE(bundle_id));"
+ "CS_ADHOC"
+ "CS_CHECK_EXPIRATION"
+ "CS_DATAVAULT_CONTROLLER"
+ "CS_DEBUGGED"
+ "CS_DEV_CODE"
+ "CS_ENFORCEMENT"
+ "CS_ENTITLEMENTS_VALIDATED"
+ "CS_EXEC_INHERIT_SIP"
+ "CS_EXEC_SET_ENFORCEMENT"
+ "CS_EXEC_SET_HARD"
+ "CS_EXEC_SET_KILL"
+ "CS_FORCED_LV"
+ "CS_GET_TASK_ALLOW"
+ "CS_HARD"
+ "CS_INSTALLER"
+ "CS_INVALID_ALLOWED"
+ "CS_KILL"
+ "CS_KILLED"
+ "CS_LINKER_SIGNED"
+ "CS_NO_UNTRUSTED_HELPERS"
+ "CS_NVRAM_UNRESTRICTED"
+ "CS_PLATFORM_BINARY"
+ "CS_PLATFORM_PATH"
+ "CS_REQUIRE_LV"
+ "CS_RESTRICT"
+ "CS_RUNTIME"
+ "CS_SIGNED"
+ "CS_VALID"
+ "CS_VALIDATION_CATEGORY_APP_STORE"
+ "CS_VALIDATION_CATEGORY_DEVELOPER_ID"
+ "CS_VALIDATION_CATEGORY_DEVELOPMENT"
+ "CS_VALIDATION_CATEGORY_ENTERPRISE"
+ "CS_VALIDATION_CATEGORY_INVALID"
+ "CS_VALIDATION_CATEGORY_LOCAL_SIGNING"
+ "CS_VALIDATION_CATEGORY_NONE"
+ "CS_VALIDATION_CATEGORY_OOPJIT"
+ "CS_VALIDATION_CATEGORY_PLATFORM"
+ "CS_VALIDATION_CATEGORY_ROSETTA"
+ "CS_VALIDATION_CATEGORY_TESTFLIGHT"
+ "Cancelling task %lu because the user dismissed its Live Activity"
+ "Cleaning up foreground-only session <%{public}@>.<%{public}@>: last task completed"
+ "Client %{public}@ (pid %d) validation category %{public}@, csFlags %{public}@"
+ "Client at identity tier %d took over bundle ID %{public}@ (previously tier %d), discarding inherited state"
+ "Code signing configuration 0x%08x relaxes trust evaluation. Not enforcing identity tiers"
+ "DELETE FROM clients"
+ "DELETE from session_tasks WHERE bundle_id = ?"
+ "Discarding background session state for bundle ID %{public}@"
+ "Failed to bind client identity params for bundleID (%{public}@) to the replace statement"
+ "Failed to bind session limit params to the insert statement"
+ "Failed to create clients schema"
+ "Failed to create secure task to read identity tier. Treating client as unsigned"
+ "Failed to create session_tasks index"
+ "Failed to delete entries from clients table of DB: %s"
+ "Failed to execute task deletion for bundleID (%{public}@). Error = %s"
+ "Failed to init the _countStateStmt statement for bundleID: %{public}@"
+ "Failed to init the _deleteAllTasksForBundleIDStmt statement for bundleID: %{public}@"
+ "Failed to init the _replaceClientStmt statement for bundleID: %{public}@"
+ "Failed to init the _selectClientStmt statement for bundleID: %{public}@"
+ "Failed to migrate to version 4"
+ "Failed to migrate to version 5"
+ "Failed to read code signing configuration, errno: %{darwin.errno}d. Enforcing identity tiers"
+ "Failed to read validation category for %@, error: %d. Treating client as unsigned"
+ "Failed to record identity for bundleID (%{public}@). Error = %s"
+ "NDAVLiveActivityDownload"
+ "NDNWSession <%{public}@> Client tried to set an SZExtractor but is not a platform binary and is missing the %@ entitlement"
+ "NDSession <%{public}@> Client tried to set an SZExtractor but is not a platform binary and is missing the %@ entitlement"
+ "REPLACE INTO clients (bundle_id, identity_tier, ls_tracked, last_seen) VALUES (?, ?, ?, ?)"
+ "REPLACE INTO sessions (bundle_id, session_id, configuration, options) \tSELECT ?, ?, ?, (SELECT options FROM sessions WHERE bundle_id = ? AND session_id = ?) \tWHERE EXISTS (SELECT 1 FROM sessions WHERE bundle_id = ? AND session_id = ?) \t\tOR (SELECT COUNT(*) FROM sessions WHERE bundle_id = ?) < ?"
+ "REPLACE INTO sessions (bundle_id, session_id, options, configuration) \tSELECT ?, ?, ?, (SELECT configuration FROM sessions WHERE bundle_id = ? AND session_id = ?) \tWHERE EXISTS (SELECT 1 FROM sessions WHERE bundle_id = ? AND session_id = ?) \t\tOR (SELECT COUNT(*) FROM sessions WHERE bundle_id = ?) < ?"
+ "Refused to persist session %@ for bundle %{public}@: session limit (%d) reached"
+ "Refusing connection from client at identity tier %d claiming bundle ID %{public}@, which belongs to a client at tier %d"
+ "Rejecting pid %d pretending to be %{public}@"
+ "SELECT EXISTS (SELECT 1 FROM session_tasks WHERE bundle_id = ?) \t\tOR EXISTS (SELECT 1 FROM sessions WHERE bundle_id = ?)"
+ "SELECT identity_tier, ls_tracked from clients WHERE bundle_id = ? LIMIT 1"
+ "T@\"NDAVBackgroundSession\",W,N,V_session"
+ "T@\"NSString\",C,N,V_liveActivityAssetTitle"
+ "T@\"NSString\",C,N,V_liveActivityClientBundleIdentifier"
+ "T@\"NSString\",C,N,V_liveActivityDownloadIdentifier"
+ "T@\"NSString\",R,C,N"
+ "Tq,N,V_liveActivityBytesExpectedToWrite"
+ "Tq,N,V_liveActivityBytesWritten"
+ "Tq,R,N"
+ "UNKNOWN(%u)"
+ "UNKNOWN(0x%08x)"
+ "_deleteAllStateForBundleID:"
+ "_deleteAllTasksForBundleID: %{public}@"
+ "_getClientIdentityForBundleID: %{public}@"
+ "_getClientIdentityForBundleID:tier:trackedByLaunchServices:"
+ "_hasAnyStateForBundleID:"
+ "_hasAnyStateForBundleID: %{public}@"
+ "_identifiersToLiveActivityDownloads"
+ "_liveActivityAssetTitle"
+ "_liveActivityBytesExpectedToWrite"
+ "_liveActivityBytesWritten"
+ "_liveActivityClientBundleIdentifier"
+ "_liveActivityDownloadIdentifier"
+ "_onqueue_deleteAllTasksForBundleID:"
+ "_onqueue_getClientIdentityForBundleID:tier:trackedByLaunchServices:"
+ "_onqueue_hasAnyStateForBundleID:"
+ "_onqueue_updateClientIdentityForBundleID:tier:trackedByLaunchServices:"
+ "_updateClientIdentityForBundleID: %{public}@ tier: %d"
+ "_updateClientIdentityForBundleID:tier:trackedByLaunchServices:"
+ "com.apple.CFNetwork.nsurlsessiond-identity-tier-mismatch"
+ "com.apple.MobileAsset.DownloadService"
+ "com.apple.MobileAsset.DownloadService.Backported"
+ "com.apple.MobileAsset.DownloadService.Builtin"
+ "com.apple.private.nsurlsession.custom-extractor"
+ "discardStateForBundleID:"
+ "discretionary at first resume"
+ "downloadDidEnterRetry:"
+ "isLiveActivityEligibleTaskInfo:"
+ "isLiveActivityEnabled"
+ "liveActivityAssetTitle"
+ "liveActivityBytesExpectedToWrite"
+ "liveActivityBytesWritten"
+ "liveActivityClientBundleIdentifier"
+ "liveActivityDownloadForTaskIdentifier:"
+ "liveActivityDownloadIdentifier"
+ "liveActivityRequestsCancellation"
+ "liveActivityRequestsCancellationOfTaskWithIdentifier:"
+ "liveActivityTerminalStatusForClientError:"
+ "none"
+ "notifyProgress:"
+ "opted out by download configuration"
+ "opted out by legacy option"
+ "process"
+ "recordedTier"
+ "registerDownload:"
+ "security.codesigning.config"
+ "setLiveActivityAssetTitle:"
+ "setLiveActivityBytesExpectedToWrite:"
+ "setLiveActivityBytesWritten:"
+ "setLiveActivityClientBundleIdentifier:"
+ "setLiveActivityDownloadIdentifier:"
+ "startedUserInitiated not set"
+ "tier"
+ "unregisterDownload:terminalStatus:error:"
+ "unregisterLiveActivityForTaskWithIdentifier:terminalStatus:error:"
+ "updateLiveActivityForResumedTaskWithIdentifier:"
+ "updateLiveActivityForRetryingTaskWithIdentifier:"
+ "updateWorkState"
+ "v32@0:8@16i24B28"
+ "v40@0:8Q16q24@32"
+ "validateIdentityForClientWithAuditToken:bundleID:trackedByLaunchServices:"
- "REPLACE INTO sessions (bundle_id, session_id, configuration, options)  values (?, ?, ?, (SELECT options FROM sessions WHERE bundle_id = ? AND session_id = ?))"
- "REPLACE INTO sessions (bundle_id, session_id, options, configuration) \tvalues (?, ?, ?, (SELECT configuration FROM sessions WHERE bundle_id = ? AND session_id = ?))"
- "setWorkState"
```
