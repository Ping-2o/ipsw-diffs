## mDNSResponder

> `/usr/sbin/mDNSResponder`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-3111.0.5.0.1
-  __TEXT.__text: 0x10abd4
+3111.80.3.0.0
+  __TEXT.__text: 0x10ba70
   __TEXT.__auth_stubs: 0x2fc0
   __TEXT.__objc_stubs: 0x20c0
   __TEXT.__objc_methlist: 0x694
-  __TEXT.__cstring: 0x17aed
-  __TEXT.__const: 0x14bc
-  __TEXT.__gcc_except_tab: 0x37c
-  __TEXT.__oslogstring: 0x210ca
+  __TEXT.__cstring: 0x17b9f
+  __TEXT.__const: 0x14f4
+  __TEXT.__gcc_except_tab: 0x3a8
+  __TEXT.__oslogstring: 0x2129e
   __TEXT.__objc_classname: 0x646
   __TEXT.__objc_methname: 0x1e32
   __TEXT.__objc_methtype: 0x64d
-  __TEXT.__unwind_info: 0x16e0
+  __TEXT.__unwind_info: 0x16f0
   __TEXT.__eh_frame: 0x7c
   __DATA_CONST.__const: 0x6238
   __DATA_CONST.__cfstring: 0x1200

   __DATA.__objc_ivar: 0x44
   __DATA.__objc_data: 0x1270
   __DATA.__data: 0x4330
-  __DATA.__bss: 0x16e38
+  __DATA.__bss: 0x16e40
   - /System/Library/Frameworks/CFNetwork.framework/CFNetwork
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices

   - /usr/lib/libnetworkextension.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libxml2.2.dylib
-  UUID: 2F3083E3-0A1E-33A9-8062-3D2FD0DE3BA5
-  Functions: 1872
-  Symbols:   4125
-  CStrings:  4778
+  UUID: 504355AE-B513-3EE1-9D26-0938169D369B
+  Functions: 1879
+  Symbols:   4133
+  CStrings:  4789
 
Symbols:
+ GCC_except_table1125
+ GCC_except_table1262
+ GCC_except_table1425
+ GCC_except_table1608
+ GCC_except_table1841
+ GCC_except_table492
+ _AddOrUpdateTSRForCacheGroup
+ _CacheRecordDecrementIneligibleForRecycling
+ _CacheRecordIncrementIneligibleForRecycling
+ _NegativeResponseHistoryFind
+ ___block_descriptor_56_e8_32s40bs48r_e8_v12?0B8ls32l8r48l8s40l8
+ __resolved_cache_update_tracking
+ _domain_name_labels_length_with_limit
+ _mDNSGetLiveTSRForCacheGroup
+ _regRecordAddTSRRecord
- GCC_except_table1250
- GCC_except_table1419
- GCC_except_table1602
- GCC_except_table1835
- GCC_except_table487
- ___block_descriptor_48_e8_32s40bs_e8_v12?0B8ls32l8s40l8
- _add_record_to_service
CStrings:
+ "!limit || ((limit - label) >= label_byte_count)"
+ "!limit || (label < limit)"
+ "!limit || (labels < limit)"
+ "Immediate cache flush for TXT record %{sensitive, mdnsresponder:domain_name}.*P %{mdns:dn_hash}u"
+ "NEConfigurationManager showLocalNetworkAlertForApp scheduled handler more than once"
+ "Purging orphaned cached TSR -- %{sensitive}s %{mdns:s_hash}u"
+ "SetRData: Malformed NAPTR rdlength %d, rr->rdlength %d, savelen %d, name %##s"
+ "SetRData: Malformed TSIG/TKEY rdlength %d, rr->rdlength %d, rlen %d, name %##s"
+ "[R%u->Q%u] Unexpected rrtype %{mdns:rrtype}d for tracker IP address reporting"
+ "[R%u] Get Tracker TLV value: %{mdns:yesno}d"
+ "ineligibleForRecycling overflow - %{sensitive, mdnsresponder:domain_name}.*P %{mdns:dn_hash}u"
+ "ineligibleForRecycling underflow - %{sensitive, mdnsresponder:domain_name}.*P %{mdns:dn_hash}u"
+ "mDNSResponder-3111.80.3"
+ "putRData: invalid NSEC length %d"
+ "putRData: invalid NSEC window length %d, avail %d"
- "Purging cached TSR record that matches orphaned TSR -- %{sensitive}s %{mdns:s_hash}u"
- "SetRData: Malformed NAPTR rdlength %d, rr->rdlength %d, bmaplen %d, name %##s"
- "SetRData: Malformed TSIG/TKEY rdlength %d, rr->rdlength %d, bmaplen %d, name %##s"
- "mDNSResponder-3111.0.5.0.1"
```
