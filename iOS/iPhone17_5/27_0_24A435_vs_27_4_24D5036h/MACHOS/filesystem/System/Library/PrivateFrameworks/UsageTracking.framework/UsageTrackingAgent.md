## UsageTrackingAgent

> `/System/Library/PrivateFrameworks/UsageTracking.framework/UsageTrackingAgent`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_typeref`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-407.0.0.0.0
-  __TEXT.__text: 0x73878
-  __TEXT.__auth_stubs: 0x2420
-  __TEXT.__objc_stubs: 0x47e0
-  __TEXT.__objc_methlist: 0x12a0
+407.2.3.0.0
+  __TEXT.__text: 0x75248
+  __TEXT.__auth_stubs: 0x2450
+  __TEXT.__objc_stubs: 0x4880
+  __TEXT.__objc_methlist: 0x12c8
   __TEXT.__const: 0x1eee
-  __TEXT.__cstring: 0x18d4
+  __TEXT.__cstring: 0x18e4
   __TEXT.__objc_classname: 0x455
-  __TEXT.__objc_methname: 0x5f41
-  __TEXT.__objc_methtype: 0x137e
+  __TEXT.__objc_methname: 0x6041
+  __TEXT.__objc_methtype: 0x13ae
   __TEXT.__gcc_except_tab: 0x514
-  __TEXT.__oslogstring: 0x5a86
+  __TEXT.__oslogstring: 0x5d86
   __TEXT.__constg_swiftt: 0x1150
   __TEXT.__swift5_typeref: 0x1de6
   __TEXT.__swift5_fieldmd: 0x55c

   __TEXT.__swift_as_ret: 0x80
   __TEXT.__swift_as_cont: 0xcc
   __TEXT.__swift5_protos: 0x80
-  __TEXT.__unwind_info: 0x1078
-  __TEXT.__eh_frame: 0x1090
-  __DATA_CONST.__const: 0x2838
-  __DATA_CONST.__cfstring: 0xe60
+  __TEXT.__unwind_info: 0x10c0
+  __TEXT.__eh_frame: 0x10b8
+  __DATA_CONST.__const: 0x2860
+  __DATA_CONST.__cfstring: 0xe80
   __DATA_CONST.__objc_classlist: 0xd0
   __DATA_CONST.__objc_protolist: 0x70
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x30
   __DATA_CONST.__objc_superrefs: 0x20
   __DATA_CONST.__objc_intobj: 0x48
-  __DATA_CONST.__auth_got: 0x1220
-  __DATA_CONST.__got: 0x858
+  __DATA_CONST.__auth_got: 0x1238
+  __DATA_CONST.__got: 0x848
   __DATA_CONST.__auth_ptr: 0x4d8
-  __DATA.__objc_const: 0x3150
-  __DATA.__objc_selrefs: 0x14e8
+  __DATA.__objc_const: 0x3168
+  __DATA.__objc_selrefs: 0x1518
   __DATA.__objc_ivar: 0x98
   __DATA.__objc_data: 0xd38
   __DATA.__data: 0x12d8

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: CAE493F4-0E8F-3669-9CC8-0859BA4ECF86
-  Functions: 1514
+  UUID: 9B6E87AB-A555-31E4-AE1F-4F1A4E145770
+  Functions: 1523
   Symbols:   953
-  CStrings:  1484
+  CStrings:  1501
 
Symbols:
+ _$s14DeviceActivity12EventStreamsV5BiomeV6SourceO4demoyA2GmFWC
+ _$s14DeviceActivity12EventStreamsV5BiomeV6SourceOMa
+ _$s14DeviceActivity12EventStreamsV5BiomeV6SourceOSQAAMc
+ _$s14DeviceActivity12EventStreamsV5BiomeV6sourceAE6SourceOvgZ
+ _$sSo13os_log_type_ta0A0E4infoABvgZ
- _BMAppMediaUsageIdentifier
- _BMAppWebUsageIdentifier
- _BMIntelligenceUsageIdentifier
- _BMMediaNowPlayingIdentifier
- _BMScreenTimeAppUsageIdentifier
CStrings:
+ "%K IN %@"
+ "Demo"
+ "Failed to fetch device activity budgets for migrating from %{public}@ to %{public}@: %{public}@"
+ "Failed to get the application identifier for the destination application %{public}@: %{public}@"
+ "Failed to get the application identifier for the source application %{public}@: %{public}@"
+ "Failed to save device activity budgets migrated from %{public}@ to %{public}@: %{public}@"
+ "Last refresh was within a minute of now, skipping refresh."
+ "Migrated %lu device activity budgets from %{public}@ to %{public}@"
+ "Minutes since last refresh: %{public}ld"
+ "Not matching budgets by application identifier for %{public}@: %{public}@"
+ "Not migrating device activity budgets from %{public}@ because %{public}@ already has its own"
+ "Not migrating device activity budgets from %{public}@ because %{public}@ isn't authorized to use Device Activity"
+ "bundleRecordWithBundleIdentifier:allowPlaceholder:error:"
+ "migrateAppDataFromBundleIdentifier:toBundleIdentifier:replyHandler:"
+ "migrateDeviceActivityBudgetsFromBundleIdentifier:toBundleIdentifier:completionHandler:"
+ "setWithArray:"
+ "useDemoBiomeStreams"
+ "v40@0:8@\"NSString\"16@\"NSString\"24@?<v@?@\"NSError\">32"
- "Last refresh was less than one minute ago, skipping refresh."
```
