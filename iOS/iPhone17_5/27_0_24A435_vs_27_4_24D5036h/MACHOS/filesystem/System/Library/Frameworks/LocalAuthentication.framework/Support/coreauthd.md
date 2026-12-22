## coreauthd

> `/System/Library/Frameworks/LocalAuthentication.framework/Support/coreauthd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methtype`
- `__TEXT.__gcc_except_tab`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`

```diff

-2319.0.63.0.0
-  __TEXT.__text: 0x38640
+2319.80.15.0.0
+  __TEXT.__text: 0x3866c
   __TEXT.__auth_stubs: 0xe50
-  __TEXT.__objc_stubs: 0x36a0
-  __TEXT.__objc_methlist: 0x19ac
-  __TEXT.__const: 0x14b8
-  __TEXT.__objc_methname: 0x47b8
-  __TEXT.__cstring: 0x508c
+  __TEXT.__objc_stubs: 0x36e0
+  __TEXT.__objc_methlist: 0x1994
+  __TEXT.__const: 0x1518
+  __TEXT.__objc_methname: 0x4819
+  __TEXT.__cstring: 0x50aa
   __TEXT.__objc_classname: 0x6d4
   __TEXT.__objc_methtype: 0x1f44
   __TEXT.__gcc_except_tab: 0x19c
-  __TEXT.__oslogstring: 0x1699
-  __TEXT.__unwind_info: 0xd30
-  __DATA_CONST.__const: 0x20c8
+  __TEXT.__oslogstring: 0x1614
+  __TEXT.__unwind_info: 0xd28
+  __DATA_CONST.__const: 0x20f0
   __DATA_CONST.__cfstring: 0xd60
   __DATA_CONST.__objc_classlist: 0xf8
   __DATA_CONST.__objc_protolist: 0x180

   __DATA_CONST.__objc_superrefs: 0xa0
   __DATA_CONST.__objc_intobj: 0x30
   __DATA_CONST.__auth_got: 0x738
-  __DATA_CONST.__got: 0x5e0
+  __DATA_CONST.__got: 0x5e8
   __DATA_CONST.__auth_ptr: 0x30
-  __DATA.__objc_const: 0x7990
-  __DATA.__objc_selrefs: 0x1178
+  __DATA.__objc_const: 0x7988
+  __DATA.__objc_selrefs: 0x1188
   __DATA.__objc_ivar: 0x174
   __DATA.__objc_data: 0x9b0
-  __DATA.__data: 0x1b90
+  __DATA.__data: 0x1bc0
   __DATA.__bss: 0x150
   __DATA.__common: 0x20
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/SoftLinking.framework/SoftLinking
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 7EF9C106-F607-3577-AD40-E67312AABECF
-  Functions: 1564
-  Symbols:   427
-  CStrings:  1839
+  UUID: 6936310E-10A7-3993-9D73-CF6A4A790E14
+  Functions: 1562
+  Symbols:   428
+  CStrings:  1840
 
Symbols:
+ _OBJC_CLASS_$_LACOptionOverrideProcessor
CStrings:
+ "@\"LACDTOAnalyticsService\"8@?0"
+ "initForStatusMonitoringWithEnvironment:device:locationServicesProvider:workQueue:"
+ "initWithFlags:"
+ "initWithTelemetryReporter:kvStore:ratchetStateMonitor:persistentStore:workQueue:"
+ "initWithWorkQueue:deviceInfo:telemetry:"
+ "makeNotBackedUpPersistentStore"
- "initForStatusMonitoringWithEnvironment:device:workQueue:"
- "initWithTelemetryReporter:kvStore:ratchetStateMonitor:workQueue:"
- "initWithWorkQueue:deviceInfo:"
- "verifyFileVaultUser rid:%u returned %{public}@"
- "verifyFileVaultUser:%{public}@ volumeUuid:%{public}@, options:%u on %{public}@ rid:%u"
```
