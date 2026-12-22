## logd

> `/usr/libexec/logd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`
- `__DATA.__os_assumes_log`

```diff

-1966.2.1.0.0
-  __TEXT.__text: 0x276a4
-  __TEXT.__auth_stubs: 0x1bc0
+1966.80.4.0.0
+  __TEXT.__text: 0x28204
+  __TEXT.__auth_stubs: 0x1bd0
   __TEXT.__objc_stubs: 0x640
   __TEXT.__objc_methlist: 0x44
-  __TEXT.__const: 0x2a8
-  __TEXT.__cstring: 0x4a0a
+  __TEXT.__const: 0x2c8
+  __TEXT.__cstring: 0x4c1b
   __TEXT.__objc_methname: 0x428
   __TEXT.__objc_classname: 0x2b
   __TEXT.__objc_methtype: 0x10
-  __TEXT.__unwind_info: 0x698
-  __DATA_CONST.__const: 0x2398
+  __TEXT.__unwind_info: 0x6b0
+  __DATA_CONST.__const: 0x23e8
   __DATA_CONST.__cfstring: 0x4a0
   __DATA_CONST.__objc_classlist: 0x10
   __DATA_CONST.__objc_nlclslist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_superrefs: 0x10
   __DATA_CONST.__objc_intobj: 0x30
-  __DATA_CONST.__auth_got: 0xde8
+  __DATA_CONST.__auth_got: 0xdf0
   __DATA_CONST.__got: 0x168
   __DATA_CONST.__auth_ptr: 0x20
   __DATA.__objc_const: 0x120

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
   - /usr/lib/libz.1.dylib
-  UUID: EFAF0EB5-58E3-3D75-98CB-A93A064AF511
-  Functions: 515
-  Symbols:   500
-  CStrings:  633
+  UUID: CCB5556F-5258-3745-9629-E57CFD6ED8FD
+  Functions: 521
+  Symbols:   501
+  CStrings:  649
 
Symbols:
+ _getenv_copy_np
CStrings:
+ "%s.%s"
+ ", stopped at a bad record"
+ ", the kernel's copy is incomplete"
+ "Client attempted realtime logging connection but was not trusted. PID: %d"
+ "LIBTRACE_DEBUG_LOGD_SERVICE"
+ "admin"
+ "com.apple.private.logging.realtime"
+ "events"
+ "failed to check in to %s (0x%x)"
+ "images"
+ "kern.oslog_metadata_version"
+ "kernel metadata: %s not restored: %d (%s)"
+ "kernel metadata: restored %u of %u %s%s%s"
+ "logd_session_service_name: per-session service name too long"
+ "realtime"
+ "unprivileged logd: LIBTRACE_DEBUG_LOGD_SERVICE not set"
+ "v16@?0r^{firehose_subsystem_record_s=SSCCS[0c]}8"
+ "v16@?0r^{firehose_uuid_record_s=SSC[3C][16C]QQ[0c]}8"
- "failed to allocate mach port"
- "failed to checkin to com.apple.logd"
```
