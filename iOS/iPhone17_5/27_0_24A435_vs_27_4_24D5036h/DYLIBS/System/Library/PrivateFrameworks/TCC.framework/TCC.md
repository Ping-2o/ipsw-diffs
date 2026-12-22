## TCC

> `/System/Library/PrivateFrameworks/TCC.framework/TCC`

```diff

-913.0.1.0.0
-  __TEXT.__text: 0x15c74
+926.0.2.0.0
+  __TEXT.__text: 0x188d0
   __TEXT.__objc_methlist: 0x11c
-  __TEXT.__cstring: 0x3389
-  __TEXT.__oslogstring: 0x1665
-  __TEXT.__const: 0x398
-  __TEXT.__unwind_info: 0x618
+  __TEXT.__cstring: 0x39a3
+  __TEXT.__oslogstring: 0x1a27
+  __TEXT.__const: 0x3a8
+  __TEXT.__unwind_info: 0x690
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1870
+  __DATA_CONST.__const: 0x1a58
   __DATA_CONST.__objc_classlist: 0x70
   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_selrefs: 0xa8
   __DATA_CONST.__objc_superrefs: 0x8
   __DATA_CONST.__got: 0x0
-  __AUTH_CONST.__const: 0x2d8
-  __AUTH_CONST.__cfstring: 0x1720
+  __AUTH_CONST.__const: 0x348
+  __AUTH_CONST.__cfstring: 0x1800
   __AUTH_CONST.__objc_const: 0xf58
   __AUTH_CONST.__auth_got: 0x0
   __AUTH.__objc_data: 0x190
   __AUTH.__data: 0x208
-  __DATA.__data: 0x958
-  __DATA.__bss: 0x70
+  __DATA.__data: 0x978
+  __DATA.__bss: 0x90
   __DATA_DIRTY.__objc_data: 0x2d0
   __DATA_DIRTY.__bss: 0x90
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 4EF9DA9D-438D-3577-8223-0EB7CFDD81D0
-  Functions: 598
-  Symbols:   962
-  CStrings:  611
+  UUID: 61CA5E77-4F95-3701-86E1-30BFAB0A57DB
+  Functions: 661
+  Symbols:   1020
+  CStrings:  673
 
Symbols:
+ _CFDictionaryApplyFunction
+ _OUTLINED_FUNCTION_12
+ _TCCAccessCopyAuthorizationsFromBundleId
+ _TCCCopyIconIdentifierForService
+ ___TCCAccessCopyAuthorizationsFromBundleId_block_invoke
+ ___TCCAccessCopyAuthorizationsFromBundleId_block_invoke_2
+ ___TCCCopyIconIdentifierForService_block_invoke
+ ___TCCCopyIconIdentifierForService_block_invoke_2
+ ____tcc_indirect_auth_cache_max_size_block_invoke
+ ____tcc_server_send_get_fine_grained_status_block_invoke
+ ____tcc_server_send_get_fine_grained_status_block_invoke_2
+ ___tcc_authorization_bundle_identifier_report_use_block_invoke
+ ___tcc_authorization_get_fine_grained_status_block_invoke
+ ___tcc_authorization_notify_live_activity_of_access_block_invoke
+ __tcc_indirect_auth_cache_entry_release
+ __tcc_indirect_auth_cache_max_size.large_max_size
+ __tcc_indirect_auth_cache_max_size.once
+ __tcc_indirect_auth_cache_service_release
+ __tcc_live_activity_find_oldest
+ __xpc_type_bool
+ _clock_gettime_nsec_np
+ _kTCCAccessCheckOptionNotifyLiveActivity
+ _kTCCIndirectAuthCacheEntryValueCallBacks
+ _kTCCIndirectAuthCacheServiceValueCallBacks
+ _kTCCServiceAccessoryWorker
+ _kTCCServiceAccessoryWorkerGPU
+ _kTCCServiceMotionSensors
+ _live_activity_lock
+ _live_activity_reported_at
+ _sysctlbyname
+ _tcc_authorization_bundle_identifier_report_use
+ _tcc_authorization_cache_indirect_auth_clear
+ _tcc_authorization_cache_indirect_auth_copy
+ _tcc_authorization_cache_indirect_auth_get_generation
+ _tcc_authorization_cache_indirect_auth_set
+ _tcc_authorization_get_fine_grained_status
+ _tcc_authorization_notify_live_activity_of_access
+ _tcc_authorization_record_get_eligible_for_reprompt
+ _tcc_authorization_record_set_eligible_for_reprompt
+ _tcc_credential_get_audit_token
+ _tcc_indirect_object_create_with_private_folder_path
+ _tcc_indirect_object_create_with_target_app_audit_token
+ _tcc_indirect_object_create_with_target_app_bundle_identifier
+ _tcc_indirect_object_get_indirect_object_bundle_path
+ _tcc_indirect_object_get_indirect_object_identity_type
+ _tcc_indirect_object_get_target_app_attribution_method
+ _tcc_indirect_object_get_target_app_audit_token
+ _tcc_indirect_object_set_indirect_object_bundle_path
+ _tcc_indirect_object_set_indirect_object_identity_type
+ _tcc_indirect_object_set_target_app_attribution_method
+ _tcc_message_options_get_notify_live_activity
+ _tcc_message_options_set_attributed_bundle_identifier
+ _tcc_message_options_set_notify_live_activity
+ _tcc_server_message_get_fine_grained_status
+ _tcc_service_get_indirect_auth_cache_max_size
+ _xpc_bool_get_value
+ _xpc_copy_entitlement_for_self
+ _xpc_dictionary_get_dictionary
CStrings:
+ "%s: CFDataCreate failed"
+ "%s: calloc failed"
+ "%s: error creating a UTF-8 string from the attributed bundle identifier, reporting use unattributed"
+ "%{public}s Requesting icon identifier for %s"
+ "%{public}s(%{public}s) fails: %{public}@"
+ "%{public}s: %{public}@ for subject pid %d"
+ "%{public}s: %{public}@ for subject pid %d, target pid %d"
+ "%{public}s: both source and destination bundle identifiers are required"
+ "%{public}s: failed to convert bundle identifiers"
+ "%{public}s: identifier for %{public}s return NULL"
+ "%{public}s: the indirect object for %{public}@ is not a target app named by an audit token"
+ "%{public}s: unknown service %{public}@"
+ "(audit token)"
+ "Allowed For Session Time"
+ "Eligible For Reprompt, "
+ "GET: (%{public}s, subject pid %d, target pid %d) -> %{public}s"
+ "REMOVE: least recently used entry of %{public}s"
+ "SET: (%{public}s, subject pid %d, target pid %d)"
+ "SET: dropped for %{public}s, generation moved"
+ "TCCAccessCopyAuthorizations"
+ "TCCAccessCopyAuthorizationsFromBundleId"
+ "TCCAccessCopyAuthorizationsFromBundleId() IPC"
+ "TCCAccessCopyAuthorizationsFromBundleId_block_invoke_2"
+ "TCCAccessGetFineGrainedStatus"
+ "TCCCopyIconIdentifierForService"
+ "TCCCopyIconIdentifierForService() Sync IPC"
+ "TCCCopyIconIdentifierForService_block_invoke"
+ "TCCCopyIconIdentifierForService_block_invoke_2"
+ "TCCD_MSG_HAS_FINE_GRAINED_RECORD_KEY"
+ "TCCD_MSG_HAS_MAIN_RECORD_KEY"
+ "TCCD_MSG_HAS_RECORD_WITH_RIGHT_KEY"
+ "TCCD_MSG_MESSAGE_ELIGIBLE_FOR_REPROMPT"
+ "TCCD_MSG_MESSAGE_OPTION_ATTRIBUTED_BUNDLE_IDENTIFIER_KEY"
+ "TCCD_MSG_MESSAGE_OPTION_NOTIFY_LIVE_ACTIVITY_KEY"
+ "TCCD_MSG_QUERY_AUTHORIZATION_RIGHT_KEY"
+ "_tcc_authorization_cache_locked_indirect_auth_set"
+ "_tcc_server_send_get_fine_grained_status_block_invoke_2"
+ "authorization_indirect_object"
+ "com.apple.private.tcc.large-indirect-auth-cache"
+ "destination_bundle_id"
+ "hit"
+ "iconIdentifier"
+ "indirect_object_audit_token"
+ "indirect_object_bundle_path"
+ "indirect_object_target_app_attribution_method"
+ "kTCCAccessCheckOptionNotifyLiveActivity"
+ "kTCCServiceAccessoryWorker"
+ "kTCCServiceAccessoryWorkerGPU"
+ "kTCCServiceMotionSensors"
+ "kern.maxproc"
+ "miss"
+ "source_bundle_id"
+ "tcc_authorization_bundle_identifier_report_use_block_invoke"
+ "tcc_authorization_cache_indirect_auth_copy"
+ "tcc_authorization_cache_indirect_auth_set"
+ "tcc_authorization_get_fine_grained_status_block_invoke"
+ "tcc_authorization_notify_live_activity_of_access"
+ "tcc_authorization_notify_live_activity_of_access_block_invoke"
+ "tcc_send_get_fine_grained_status() IPC"
+ "tccd could not answer the request"
+ "tccd did not say which subject it evaluated"
+ "v48@?0{?=BBBQ^{tcc_service_s}^{tcc_identity_s}}8^{__CFError=}40"
```
