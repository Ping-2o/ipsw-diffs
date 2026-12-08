## threadradiod

> `/System/Library/PrivateFrameworks/CoreThreadRadio.framework/threadradiod`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_typeref`
- `__TEXT.__swift5_fieldmd`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_types`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-442.0.0.0.0
-  __TEXT.__text: 0x41cb24
-  __TEXT.__auth_stubs: 0x12bd0
-  __TEXT.__objc_stubs: 0xa100
-  __TEXT.__init_offsets: 0xb4
-  __TEXT.__objc_methlist: 0x6aa4
-  __TEXT.__gcc_except_tab: 0x2a39c
-  __TEXT.__const: 0x8664
-  __TEXT.__oslogstring: 0x28004
-  __TEXT.__cstring: 0x37256
-  __TEXT.__objc_classname: 0x6eb
-  __TEXT.__objc_methname: 0xf7d7
-  __TEXT.__objc_methtype: 0x4451
+447.0.2.0.0
+  __TEXT.__text: 0x422084
+  __TEXT.__auth_stubs: 0x12c00
+  __TEXT.__objc_stubs: 0xa280
+  __TEXT.__init_offsets: 0xbc
+  __TEXT.__objc_methlist: 0x6b14
+  __TEXT.__gcc_except_tab: 0x2ad28
+  __TEXT.__const: 0x86c4
+  __TEXT.__oslogstring: 0x2907b
+  __TEXT.__cstring: 0x37873
+  __TEXT.__objc_classname: 0x70b
+  __TEXT.__objc_methname: 0xf9d1
+  __TEXT.__objc_methtype: 0x4486
   __TEXT.__swift5_typeref: 0x572
   __TEXT.__swift5_capture: 0x60c
   __TEXT.__swift5_fieldmd: 0x130

   __TEXT.__swift_as_entry: 0xac
   __TEXT.__swift_as_ret: 0x88
   __TEXT.__swift_as_cont: 0x1dc
-  __TEXT.__unwind_info: 0x126a0
-  __TEXT.__eh_frame: 0x1f60
+  __TEXT.__unwind_info: 0x127a8
+  __TEXT.__eh_frame: 0x1f70
   __DATA_CONST.__const: 0xdcc8
-  __DATA_CONST.__cfstring: 0x6ce0
+  __DATA_CONST.__cfstring: 0x7060
   __DATA_CONST.__objc_classlist: 0x190
   __DATA_CONST.__objc_catlist: 0x28
   __DATA_CONST.__objc_protolist: 0x68
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x140
-  __DATA_CONST.__auth_got: 0x9600
+  __DATA_CONST.__auth_got: 0x9618
   __DATA_CONST.__got: 0xbc0
   __DATA_CONST.__auth_ptr: 0x240
-  __DATA.__objc_const: 0x8b38
-  __DATA.__objc_selrefs: 0x3890
-  __DATA.__objc_ivar: 0x558
+  __DATA.__objc_const: 0x8b68
+  __DATA.__objc_selrefs: 0x38f8
+  __DATA.__objc_ivar: 0x55c
   __DATA.__objc_data: 0x1060
   __DATA.__data: 0xa39
   __DATA.__common: 0x3eec0

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  Functions: 18296
-  Symbols:   23468
-  CStrings:  13489
+  Functions: 18329
+  Symbols:   23509
+  CStrings:  13613
 
Symbols:
+ -[THThreadNetworkCredentialsKeychainBackingStore getActiveRecords:matchPolicy:]
+ -[THThreadNetworkCredentialsStoreLocalClient isValidTLVType:length:value:availableLength:]
+ -[THThreadNetworkCredentialsStoreLocalClient validateDataSetStructure:]
+ -[ThreadNetworkManagerInstance aodIntegrityPreviousCheckPending]
+ -[ThreadNetworkManagerInstance credentialTlvMaskForDataSet:]
+ -[ThreadNetworkManagerInstance dataSet:retainsTlvsOf:]
+ -[ThreadNetworkManagerInstance getActiveTimestampFromDataSet:]
+ -[ThreadNetworkManagerInstance saveThreadConfigurationAOD:passPhrase:uuid:]
+ -[ThreadNetworkManagerInstance setAodIntegrityPreviousCheckPending:]
+ -[ThreadNetworkManagerInstance(MB_extension) performMeshCoPBrowse:]
+ -[ThreadNetworkManagerInstance(TimeSyncMetrics) deserializeTimeSyncAggregatedFromByteStream:intoDictionary:]
+ -[ThreadNetworkManagerInstance(TimeSyncMetrics) deserializeTimeSyncMetricsFromByteStreamPerRecord:intoDictionary:]
+ -[ThreadNetworkManagerInstance(TimeSyncMetrics) getTimeSyncMetrics]
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreThreadRadio/install/Symbols/BuiltProducts/libopenthread-ftd.a(heap-9d2f149dc563d995a81f6ae9aa3dcae1.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreThreadRadio/install/Symbols/BuiltProducts/libopenthread-ftd.a(heap-d51a653a47b875fda89294a0608cb0aa.o)
+ GCC_except_table343
+ _$s7Network9NWBrowserC10DescriptorO7OptionsV10DeviceTypeV13homeAccessoryAIvgZ
+ _OBJC_IVAR_$_ThreadNetworkManagerInstance._aodIntegrityPreviousCheckPending
+ _OUTLINED_FUNCTION_38
+ _THDataSetIsValidTlv
+ _THIsValidChannelTlv
+ _THIsValidFixedLengthTlv
+ __GLOBAL__sub_I_ThreadNetworkManagerInstance_MB_extension.mm
+ __GLOBAL__sub_I_ThreadNetworkManagerInstance_TimeSyncMetrics_extension.mm
+ __OBJC_$_INSTANCE_METHODS_ThreadNetworkManagerInstance(MB_extension|SM_extension|TimeSyncMetrics|syslog_extension|RCP2CAMetrics_extension)
+ __ZL11hexFromDataP6NSData
+ __ZL11strFromDataP6NSData
+ __ZN20Ctr_NCPNetworkInfo_tD1Ev
+ __ZN2ot10KeyManager8ClearKekEv
+ __ZN5boost8any_castIKNSt3__16vectorIhNS1_9allocatorIhEEEEEEPT_PNS_3anyE
+ __ZN5boost8any_castIRKNSt3__16vectorIhNS1_9allocatorIhEEEEEET_RNS_3anyE
+ __ZNK2ot10KeyManager8IsKekSetEv
+ __ZZ67-[ThreadNetworkManagerInstance(MB_extension) performMeshCoPBrowse:]ENK3$_0clEPKcP8NSString
+ ___150-[THThreadNetworkCredentialsStoreLocalClient storeThreadNetworkCredentialActiveDataSet:network:credentials:credentialsDataSet:waitForSync:completion:]_block_invoke_3
+ ___67-[ThreadNetworkManagerInstance(MB_extension) performMeshCoPBrowse:]_block_invoke
+ ___67-[ThreadNetworkManagerInstance(TimeSyncMetrics) getTimeSyncMetrics]_block_invoke
+ ___67-[ThreadNetworkManagerInstance(TimeSyncMetrics) getTimeSyncMetrics]_block_invoke_2
+ ___75-[ThreadNetworkManagerInstance saveThreadConfigurationAOD:passPhrase:uuid:]_block_invoke
+ _objc_msgSend$BAFinder
+ _objc_msgSend$credentialTlvMaskForDataSet:
+ _objc_msgSend$dataSet:retainsTlvsOf:
+ _objc_msgSend$deserializeTimeSyncAggregatedFromByteStream:intoDictionary:
+ _objc_msgSend$deserializeTimeSyncMetricsFromByteStreamPerRecord:intoDictionary:
+ _objc_msgSend$getActiveRecords:matchPolicy:
+ _objc_msgSend$getActiveTimestampFromDataSet:
+ _objc_msgSend$isValidTLVType:length:value:availableLength:
+ _objc_msgSend$numberWithLongLong:
+ _objc_msgSend$numberWithShort:
+ _objc_msgSend$numberWithUnsignedChar:
+ _objc_msgSend$performMeshCoPBrowse:
+ _objc_msgSend$saveThreadConfigurationAOD:passPhrase:uuid:
+ _objc_msgSend$setBAFinder:
+ _objc_msgSend$validateDataSetStructure:
+ _objc_opt_respondsToSelector
+ _thInspectDataSet
- -[THThreadNetworkCredentialsKeychainBackingStore getActiveRecords:]
- -[THThreadNetworkCredentialsKeychainBackingStore parsedChannelFromData:len:currentPos:debugDescription:error:]
- -[THThreadNetworkCredentialsStoreLocalClient parsedChannelFromData:len:currentPos:debugDescription:error:]
- -[ThreadNetworkManagerInstance saveThreadConfigurationAOD:passPhrase:]
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreThreadRadio/install/Symbols/BuiltProducts/libopenthread-ftd.a(heap-907cf6985676bcfa85796b69de7a3ca2.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreThreadRadio/install/Symbols/BuiltProducts/libopenthread-ftd.a(heap-e09d5eb68d8170f36b42857da0a1dc1e.o)
- GCC_except_table307
- GCC_except_table323
- GCC_except_table547
- __OBJC_$_INSTANCE_METHODS_ThreadNetworkManagerInstance(SM_extension|syslog_extension|RCP2CAMetrics_extension)
- ___70-[ThreadNetworkManagerInstance saveThreadConfigurationAOD:passPhrase:]_block_invoke
- _objc_msgSend$getActiveRecords:
- _objc_msgSend$parsedChannelFromData:len:currentPos:debugDescription:error:
- _objc_msgSend$saveThreadConfigurationAOD:passPhrase:
CStrings:
+ " %s:%d Existing preferred network has no usable Active Timestamp, preferring the NCP dataset and continuing with the update"
+ " %s:%d Incoming dataset drops Mesh-Local Prefix / PSKc / Security Policy present in the preferred network, skipping update"
+ " %s:%d Incoming dataset has no usable Active Timestamp while the existing preferred network does, skipping update"
+ " %s:%d Incoming dataset is not fresher than existing, skipping update"
+ " ActiveTimestamp"
+ " Channel"
+ " Morty_Version: V0.447.0.2"
+ " NetworkKey"
+ " NetworkName"
+ " PANID"
+ " XPANID"
+ "%s : %d : creds_active_timestamp : 0x%llX (%lld), cfg_active_timestamp : 0x%llX"
+ "%s : %d : creds_dataSetArray : %{sensitive}s"
+ "%s : %d : creds_ml_prefix : %@, cfg_ml_prefix : %s"
+ "%s : %d : incoming_active_timestamp : 0x%llX (%lld), existing_active_timestamp : 0x%llX (%lld)"
+ "%s : %d : incoming_dataSetArray : %{sensitive}s"
+ "%s : %d : lastKnownJoined_dataSetArray : %{sensitive}s"
+ "%s : %d : ncp_dataSetArray : %{sensitive}s"
+ "%s : %d : preferred_dataSetArray : %{sensitive}s"
+ "%s : %d: malformed xp key in TXT record for server :%@, expected %d bytes but got %lu, skipping."
+ "%s : %d: network name :%@ matches with mdns record :%@, but xpanid :%@ differs from :%@"
+ "%s : %d: no xp key in TXT record for server :%@, continue to next network if available."
+ "%s : %d: xpanid :%@ matches with mdns record :%@"
+ "%s : %s arrived as unexpected type \"%s\" (non-fatal)"
+ "%s : Active Timestamp: %llu"
+ "%s : Failed to get %s (non-fatal) = %s, Error Info: %s"
+ "%s : ML Prefix: %s"
+ "%s : MeshCoP browse found %ld border agents"
+ "%s : MeshCoP browse started..."
+ "%s : MeshCoP browse timed out"
+ "%s : Must not be called on main thread"
+ "%s : [%ld] name=%@, nn=%@, xp=%@, xa=%@"
+ "%s : performMeshCoPBrowse failed with ret=%d"
+ "%s: #MOS : ==> Dataset is nil or empty, Line : %d"
+ "%s: #MOS : ==> Decoded TLV, format is invalid, cannot read length, Line : %d"
+ "%s: #MOS : ==> Duplicate type is detected : %d, Line : %d"
+ "%s: #MOS : ==> Invalid dataset length %d, max is %d, Line : %d"
+ "%s: #MOS : ==> Invalid dataset length %lu, max is %d, Line : %d"
+ "%s: #MOS : Channel Mask : %@"
+ "%s: #MOS : Mesh Local Prefix : %@"
+ "%s: #MOS : Security Policy : %@"
+ "%s: %d: Dataset carries no PSKc; accepting it, since PSKc is only needed to authenticate an external commissioner"
+ "%s: %d: Rejecting dataset, missing required TLVs:%s%s%s%s%s%s"
+ "%s: %d: Warning : dataset is incomplete : ml_prefix : %@, sec_policy : %@, channel_mask : %@"
+ "%s: Active Timestamp TLV holds OpenThread's invalid encoding (all ones), treating as absent"
+ "%s:%d: Active Timestamp TLV holds OpenThread's invalid encoding (all ones), reporting as no usable timestamp"
+ "%s:%d: Entered. Matching records (%lu) with Mdns records, policy :%lu"
+ "%s:%d: Failed to allocate matchedRecords"
+ "%s:%d: Incoming record supersedes the preferred network, allowing the store"
+ "%s:%d: Preferred network %s, upgrading it from the NCP's dataset"
+ "%s:%d: Preferred network already carries a dataset (%lu bytes), nothing to upgrade"
+ "%s:%d: Rejecting store - %{public}@"
+ "%s:%d: This preferred network entry has a record associated with it, record name : %@, dataset length : %lu, dataset : %{sensitive}s, check if it is frozen or not"
+ "%s:%d: incoming TLV mask 0x%x would drop 0x%x from stored mask 0x%x"
+ "%s:%d: precedence check skipped - dataset could not be parsed (stored:%d incoming:%d)"
+ "%s:%d: record for network %@ already matched by earlier border router, skipping"
+ "%s_%s"
+ "(empty)"
+ "-[THThreadNetworkCredentialsKeychainBackingStore areValidDataSetTLVs:creds:updateATS:isATSAppended:]"
+ "-[THThreadNetworkCredentialsKeychainBackingStore getActiveRecords:matchPolicy:]"
+ "-[THThreadNetworkCredentialsStoreLocalClient validateDataSetStructure:]"
+ "-[ThreadNetworkManagerInstance dataSet:retainsTlvsOf:]"
+ "-[ThreadNetworkManagerInstance getActiveTimestampFromDataSet:]"
+ "-[ThreadNetworkManagerInstance saveThreadConfigurationAOD:passPhrase:uuid:]"
+ "-[ThreadNetworkManagerInstance(MB_extension) performMeshCoPBrowse:]"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/__hash_table:1855: libc++ Hardening assertion __p != end() failed: unordered container::erase(iterator) called with a non-dereferenceable iterator\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/__hash_table:242: libc++ Hardening assertion __node_ != nullptr failed: Attempted to dereference a non-dereferenceable unordered container iterator\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/__hash_table:248: libc++ Hardening assertion __node_ != nullptr failed: Attempted to dereference a non-dereferenceable unordered container iterator\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/__hash_table:254: libc++ Hardening assertion __node_ != nullptr failed: Attempted to increment a non-incrementable unordered container iterator\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/__memory/construct_at.h:47: libc++ Hardening assertion __location != nullptr failed: null pointer given to construct_at\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/__memory/construct_at.h:59: libc++ Hardening assertion __loc != nullptr failed: null pointer given to destroy_at\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/__memory/unique_ptr.h:583: libc++ Hardening assertion __checker_.__in_bounds<deleter_type>(std::__to_address(__ptr_), __i) failed: unique_ptr<T[]>::operator[](index): index out of range\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/deque:1565: libc++ Hardening assertion !empty() failed: deque::front called on an empty deque\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/deque:2199: libc++ Hardening assertion !empty() failed: deque::pop_front called on an empty deque\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/streambuf:301: libc++ Hardening assertion std::__is_valid_range(__gbeg, __gnext) failed: [gbeg, gnext) must be a valid range\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/streambuf:302: libc++ Hardening assertion std::__is_valid_range(__gbeg, __gend) failed: [gbeg, gend) must be a valid range\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/streambuf:303: libc++ Hardening assertion std::__is_valid_range(__gnext, __gend) failed: [gnext, gend) must be a valid range\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/streambuf:319: libc++ Hardening assertion std::__is_valid_range(__pbeg, __pend) failed: [pbeg, pend) must be a valid range\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/string:1074: libc++ Hardening assertion __s != nullptr failed: basic_string(const char*) detected nullptr\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/string:2219: libc++ Hardening assertion __s < __min_cap failed: __s should never be greater than or equal to the short string capacity\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/string:2226: libc++ Hardening assertion !__rep_.__s.__is_long_ failed: String has to be short when trying to get the short size\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/string:2235: libc++ Hardening assertion __rep_.__l.__is_long_ failed: String has to be long when trying to get the long size\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/string:2247: libc++ Hardening assertion __rep_.__l.__is_long_ failed: String has to be long when trying to get the long capacity\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/string:2252: libc++ Hardening assertion __rep_.__l.__is_long_ failed: String has to be long when trying to get the long pointer\n"
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/string:2257: libc++ Hardening assertion __rep_.__l.__is_long_ failed: String has to be long when trying to get the long pointer\n"
+ "==> Invalid dataset length %d, max is %d"
+ "@32@0:8@16Q24"
+ "Active Operational Dataset is invalid or incomplete"
+ "Active Timestamp TLV not present in Active Dataset"
+ "B32@0:8r*16@24"
+ "B40@0:8C16C20r*24Q32"
+ "BOOL thInspectDataSet(NSData * _Nonnull __strong, THDataSetTlvFlags * _Nonnull, BOOL * _Nonnull, uint64_t * _Nonnull)"
+ "DSTR:%s channel high byte is not zero:%d"
+ "DSTR:%s is out of range:%d"
+ "DSTR:%s page is not zero:%d"
+ "DSTR:Channel Mask entry format is invalid"
+ "DSTR:Channel Mask entry length is not 4:%d"
+ "DSTR:Channel Mask page is neither 0 nor 2:%d"
+ "DSTR:Invalid %s length:%d"
+ "DSTR:Invalid Mesh Local Prefix length:%d"
+ "DSTR:Invalid Mesh Local Prefix, first byte is 0x%02x, expected 0x%02x"
+ "DSTR:Invalid Network Name length:%d"
+ "DSTR:Invalid PAN ID length:%d"
+ "DSTR:Invalid PAN ID, broadcast value is not allowed"
+ "DSTR:Invalid Security Policy length:%d"
+ "DSTR:Invalid Security Policy rotation time of zero"
+ "DSTR:TLV type %d declares length %d but only %zu bytes available"
+ "Dropped %lu of %lu stored active data set record(s) that could not be deserialized"
+ "Error : No nearby records found"
+ "HI:PG0:%s: Active Timestamp TLV holds the invalid encoding (all ones), reporting as absent"
+ "HI:PG0:%s: truncated TLV at offset %u (type %u len %u, dataset len %u)"
+ "HI:PG0:%s=0x%016llX (seconds=%llu ticks=%u authoritative=%d)"
+ "HI:PG0:%s=Active Timestamp TLV not present in Active Dataset"
+ "I24@0:8@16"
+ "Incoming dataset has an older Active Timestamp than the preferred network"
+ "Incoming dataset has no usable Active Timestamp"
+ "Incoming dataset is missing TLVs the preferred network carries"
+ "MB_extension"
+ "MeshCoPBrowse"
+ "No active border router records found"
+ "No credentials stored for this border agent"
+ "No credentials stored for this extended PAN ID"
+ "No credentials stored for this unique identifier"
+ "No nearby active border router records found"
+ "Retrieved %lu stored active data set record(s) but none could be deserialized"
+ "Stored active data set records could not be deserialized"
+ "TB,V_aodIntegrityPreviousCheckPending"
+ "TNCKBS:Failed to fetch active dataset records for borderAgent %@:err=%@"
+ "TNCKBS:No stored record for UUID %@"
+ "TNCKBS:No stored record for borderAgent %@"
+ "TNM:Checking for Preferred network availability to join"
+ "TNM:Checking to see if already on preferred network or not from check preferred timer handler"
+ "TNM:PeriodicCaCollectionMeshcop is Running , So skipping checkPreferredThreadNetworkTimerHandler functionality"
+ "TNM:TimeSync: error processing metrics: %s"
+ "TNM:TimeSync: failed to get kWPANTUNDProperty_TimeSyncMetrics: %s(%d)"
+ "TNM:TimeSync: no activity this window, deferred"
+ "TNM:TimeSync: stream is %zu bytes, expected at least %zu"
+ "TNM:TimeSync: submitted aggregated event plus %lu of %u records"
+ "TNM:check preferred thread network timer handler"
+ "TNM:check preferred thread network timer handler Done"
+ "TimeSyncMetrics"
+ "_aodIntegrityPreviousCheckPending"
+ "aodIntegrityPreviousCheckPending"
+ "ba_%ld"
+ "border_agent_count"
+ "carries no dataset (pre-TLV format)"
+ "com.apple.Flagstone.flagstoneTimeSyncAggregatedMetrics"
+ "com.apple.Flagstone.flagstoneTimeSyncClientInfoMetrics"
+ "credentialTlvMaskForDataSet:"
+ "dataSet:retainsTlvsOf:"
+ "deserializeTimeSyncAggregatedFromByteStream:intoDictionary:"
+ "deserializeTimeSyncMetricsFromByteStreamPerRecord:intoDictionary:"
+ "extended pan id"
+ "getActiveRecords:matchPolicy:"
+ "getActiveTimestampFromDataSet:"
+ "getTimeSyncMetrics"
+ "incoming dataset drops TLVs the stored preferred network carries (dropped mask 0x%x)"
+ "incoming dataset has an older Active Timestamp than the stored preferred network"
+ "incoming dataset has no usable Active Timestamp while the stored preferred network does"
+ "isValidTLVType:length:value:availableLength:"
+ "kWPANTUNDEvent_ThreadNetwork_ActiveDataSetChanged setEventHandler in state %s \n"
+ "mn"
+ "network key"
+ "not found"
+ "numberWithLongLong:"
+ "numberWithShort:"
+ "numberWithUnsignedChar:"
+ "performMeshCoPBrowse:"
+ "precedence check - stored{parsed:%d ts:%d/0x%llX tlv:0x%x} incoming{parsed:%d ts:%d/0x%llX tlv:0x%x}"
+ "q24@0:8@16"
+ "saveThreadConfigurationAOD:passPhrase:uuid:"
+ "setAodIntegrityPreviousCheckPending:"
+ "timeSync_client_publish_totalAcksSent"
+ "timeSync_client_publish_totalRequestsSent"
+ "timeSync_client_publish_totalResponsesReceived"
+ "timeSync_server_publish_clientInfo_clientToServerDirtyBit"
+ "timeSync_server_publish_clientInfo_driftPpm"
+ "timeSync_server_publish_clientInfo_e2eDelayUs"
+ "timeSync_server_publish_clientInfo_e2eErrorUs"
+ "timeSync_server_publish_clientInfo_numHops"
+ "timeSync_server_publish_clientInfo_serverToClientDirtyBit"
+ "timeSync_server_publish_totalAcksReceived"
+ "timeSync_server_publish_totalDurationMs"
+ "timeSync_server_publish_totalRequestsReceived"
+ "timeSync_server_publish_totalResponsesSent"
+ "validateDataSetStructure:"
- " Morty_Version: V0.442"
- "%s : #MOS : %s Page is not Zero : %d"
- "%s : #MOS : %s is not in the range : %d"
- "%s is not in the range : %d"
- "%s: #MOS : ==> Decoded %s Len : %d"
- "%s: %d: Can not parse dataset tlvs"
- "%s:%d: Checking for Preferred network availability to join"
- "%s:%d: Checking to see if already on preferred network or not from check preferred timer handler"
- "%s:%d: Entered. Matching records (%lu) with Mdns records"
- "%s:%d: Failed to allocate recordList"
- "%s:%d: PeriodicCaCollectionMeshcop is Running , So skipping checkPreferredThreadNetworkTimerHandler functionality"
- "%s:%d: This preferred network entry has a record associated with it, record name : %@, dataset : %@, check if it is frozen or not"
- "%s:%d: check preferred thread network timer handler"
- "%s:%d: check preferred thread network timer handler Done"
- "-[THThreadNetworkCredentialsKeychainBackingStore getActiveRecords:]"
- "-[THThreadNetworkCredentialsKeychainBackingStore parsedChannelFromData:len:currentPos:debugDescription:error:]"
- "-[THThreadNetworkCredentialsStoreLocalClient parsedChannelFromData:len:currentPos:debugDescription:error:]"
- "-[ThreadNetworkManagerInstance checkPreferredThreadNetworkTimerHandler]"
- "-[ThreadNetworkManagerInstance saveThreadConfigurationAOD:passPhrase:]"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/__hash_table:1855: libc++ Hardening assertion __p != end() failed: unordered container::erase(iterator) called with a non-dereferenceable iterator\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/__hash_table:242: libc++ Hardening assertion __node_ != nullptr failed: Attempted to dereference a non-dereferenceable unordered container iterator\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/__hash_table:248: libc++ Hardening assertion __node_ != nullptr failed: Attempted to dereference a non-dereferenceable unordered container iterator\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/__hash_table:254: libc++ Hardening assertion __node_ != nullptr failed: Attempted to increment a non-incrementable unordered container iterator\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/__memory/construct_at.h:47: libc++ Hardening assertion __location != nullptr failed: null pointer given to construct_at\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/__memory/construct_at.h:59: libc++ Hardening assertion __loc != nullptr failed: null pointer given to destroy_at\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/__memory/unique_ptr.h:583: libc++ Hardening assertion __checker_.__in_bounds<deleter_type>(std::__to_address(__ptr_), __i) failed: unique_ptr<T[]>::operator[](index): index out of range\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/deque:1565: libc++ Hardening assertion !empty() failed: deque::front called on an empty deque\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/deque:2199: libc++ Hardening assertion !empty() failed: deque::pop_front called on an empty deque\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/streambuf:301: libc++ Hardening assertion std::__is_valid_range(__gbeg, __gnext) failed: [gbeg, gnext) must be a valid range\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/streambuf:302: libc++ Hardening assertion std::__is_valid_range(__gbeg, __gend) failed: [gbeg, gend) must be a valid range\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/streambuf:303: libc++ Hardening assertion std::__is_valid_range(__gnext, __gend) failed: [gnext, gend) must be a valid range\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/streambuf:319: libc++ Hardening assertion std::__is_valid_range(__pbeg, __pend) failed: [pbeg, pend) must be a valid range\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/string:1074: libc++ Hardening assertion __s != nullptr failed: basic_string(const char*) detected nullptr\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/string:2219: libc++ Hardening assertion __s < __min_cap failed: __s should never be greater than or equal to the short string capacity\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/string:2226: libc++ Hardening assertion !__rep_.__s.__is_long_ failed: String has to be short when trying to get the short size\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/string:2235: libc++ Hardening assertion __rep_.__l.__is_long_ failed: String has to be long when trying to get the long size\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/string:2247: libc++ Hardening assertion __rep_.__l.__is_long_ failed: String has to be long when trying to get the long capacity\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/string:2252: libc++ Hardening assertion __rep_.__l.__is_long_ failed: String has to be long when trying to get the long pointer\n"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/string:2257: libc++ Hardening assertion __rep_.__l.__is_long_ failed: String has to be long when trying to get the long pointer\n"
- "==> Decoded %s Len : %d"
- "==> Decoded Channel Mask TLV"
- "==> Decoded Channel mask, mask entry format is invalid"
- "==> Invalid Mesh local prefix length %d"
- "==> Invalid Security Policy length %d"
- "==> Invalid extended pan id length %d"
- "==> Invalid network key length %d"
- "==> Invalid pan id length %d"
- "==> Invalid pskc length %d,  "
- "==> Invalid rotation time"
- "==> error : Decoded Channel page is neither zero nor 2"
- "==> error : Decoded entry length is not matching"
- "C48@0:8r*16C24I28r*32^@40"
- "Failed to retrieve all active border router records"
- "Failed to run mdns check; Unable to parse the Active Operational Data Set"
- "OT_ERROR_PARSE <<frame_unpack>>"
- "OT_ERROR_PARSE <<mac_data_unpack>>"
- "OT_ERROR_PARSE <<receiveError>>"
- "OT_ERROR_PARSE <<receiveErrorOutOfRange>>"
- "getActiveRecords:"
- "kWPANTUNDEvent_ThreadNetwork_ActiveDataSetChanged setEventHandler \n"
- "parsedChannelFromData:len:currentPos:debugDescription:error:"
- "saveThreadConfigurationAOD:passPhrase:"
```
