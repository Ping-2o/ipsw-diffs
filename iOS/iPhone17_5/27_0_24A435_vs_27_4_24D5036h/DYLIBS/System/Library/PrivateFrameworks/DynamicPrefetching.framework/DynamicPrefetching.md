## DynamicPrefetching

> `/System/Library/PrivateFrameworks/DynamicPrefetching.framework/DynamicPrefetching`

```diff

-3.6.0.0.0
-  __TEXT.__text: 0x1b2c8
+4.80.2.0.0
+  __TEXT.__text: 0x1b404
   __TEXT.__objc_methlist: 0x29c
-  __TEXT.__const: 0x4f9
-  __TEXT.__gcc_except_tab: 0x1570
-  __TEXT.__cstring: 0x9e5
-  __TEXT.__oslogstring: 0x3019
+  __TEXT.__const: 0x4f8
+  __TEXT.__gcc_except_tab: 0x1580
+  __TEXT.__cstring: 0xa28
+  __TEXT.__oslogstring: 0x3001
   __TEXT.__unwind_info: 0x978
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: BBD3C19B-FC41-3973-95E6-A53AF18C12E3
-  Functions: 555
+  UUID: CF8999DC-D462-36AB-8C43-90FF0188576A
+  Functions: 554
   Symbols:   208
-  CStrings:  315
+  CStrings:  318
 
Symbols:
+ __ZN11Prefetching25detected_prefetch_io_tierEv
- __ZN11Prefetching26storage_controller_is_ans2Ev
CStrings:
+ "/System/Library/Caches/com.apple.dyld/"
+ "User default not set, %{public}s prefetching (platform default)"
+ "dyld_shared_cache_"
+ "enabling"
+ "end_scenario_internal: Prefetched profile with size %zd pages"
+ "fault_recorder: TELEMETRY_CMD_PAGEIN_SETUP failed (ret=%d, errno=%{darwin.errno}d, bufsize=%zu)"
+ "mmapped_profile: Tier-1 prefetch I/O %{public}s"
+ "storage_controller: no known NVMe controller generation matched; defaulting to unknown (non-ANS2)"
- "User default not set, disabling prefetching"
- "end_scenario_internal: Prefetched profile with size %zu pages"
- "fault_recorder: TELEMETRY_CMD_PAGEIN_SETUP resulted in error %{darwin.errno}d"
- "mmapped_profile: storage controller generation ans2=%{BOOL}d (Tier-1 prefetch I/O %{public}s)"
- "storage_controller: no known NVMe controller generation matched; defaulting to unknown (Tier-1 prefetch disabled)"
```
