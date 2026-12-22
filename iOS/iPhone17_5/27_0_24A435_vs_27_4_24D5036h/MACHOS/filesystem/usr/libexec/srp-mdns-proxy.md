## srp-mdns-proxy

> `/usr/libexec/srp-mdns-proxy`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-3111.0.5.0.1
-  __TEXT.__text: 0x8b500
-  __TEXT.__auth_stubs: 0x15f0
+3111.80.3.0.0
+  __TEXT.__text: 0x8bb98
+  __TEXT.__auth_stubs: 0x1600
   __TEXT.__objc_stubs: 0x180
   __TEXT.__objc_methlist: 0x22c
   __TEXT.__const: 0x2e5
-  __TEXT.__cstring: 0x8e75
-  __TEXT.__oslogstring: 0x141ca
+  __TEXT.__cstring: 0x8fe0
+  __TEXT.__oslogstring: 0x144a4
   __TEXT.__objc_methname: 0x506
   __TEXT.__objc_classname: 0x35
   __TEXT.__objc_methtype: 0x237
-  __TEXT.__unwind_info: 0x638
+  __TEXT.__unwind_info: 0x648
   __TEXT.__eh_frame: 0x7c
   __DATA_CONST.__const: 0x958
   __DATA_CONST.__cfstring: 0x140

   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_superrefs: 0x8
-  __DATA_CONST.__auth_got: 0xb00
+  __DATA_CONST.__auth_got: 0xb08
   __DATA_CONST.__got: 0x218
   __DATA_CONST.__auth_ptr: 0x18
   __DATA.__objc_const: 0x2d0

   - /usr/lib/libmrc.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
-  UUID: C0F94CE4-7D33-3C67-85AA-B717565CCC37
-  Functions: 489
-  Symbols:   1178
-  CStrings:  2700
+  UUID: 7D635446-D835-3212-BC9F-BC2E90C87922
+  Functions: 493
+  Symbols:   1183
+  CStrings:  2713
 
Symbols:
+ _strcspn
+ _thread_netdata_decode_6lowpan_id_payload
+ _thread_netdata_decode_prefix_payload
+ _thread_netdata_decode_server_payload
+ _thread_netdata_decode_service_payload
+ _thread_service_note_function
- _thread_service_note
CStrings:
+ "%"
+ "%{public}s: TLV length %zu exceeds the %d byte maximum"
+ "%{public}s: could not parse u32 (%u bytes were available)"
+ "%{public}s: dns_concatenate_name_to_wire: called at %{public}s:%d with both prefix and labels_prefix non-NULL (labels_prefix = %p, prefix = %p, suffix = %p)"
+ "%{public}s: dns_concatenate_name_to_wire: called at %{public}s:%d with both suffix and labels_prefix including a terminal label (labels_prefix = %p, prefix = %p, suffix = %p)"
+ "%{public}s: dns_concatenate_name_to_wire: called at %{public}s:%d with no way to terminate the name (labels_prefix = %p, prefix = %p, suffix = %p)"
+ "%{public}s: forgetting previous sdref %p on %{public}s %p %{private, mask.hash}s instance %{private, mask.hash}s . %{private, mask.hash}s"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/mDNSResponderExtras/ServiceRegistration/wireutils.c"
+ "18:22:17"
+ "Dec  2 2026"
+ "dns_concatenate_name_to_wire_"
+ "dnssd_client_service_unpublish"
+ "service_publisher_anycast_service_present"
+ "service_publisher_have_competing_unicast_service"
+ "service_publisher_stale_service_present"
+ "service_tracker_thread_service_note"
- "18:55:30"
- "Aug  8 2026"
- "thread_service_note"
```
