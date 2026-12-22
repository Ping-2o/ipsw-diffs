## ManagedSettingsAgent

> `/System/Library/Frameworks/ManagedSettings.framework/ManagedSettingsAgent`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_entry`
- `__TEXT.__swift5_typeref`
- `__TEXT.__swift5_fieldmd`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_types`
- `__TEXT.__swift5_protos`
- `__TEXT.__swift5_capture`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`

```diff

-304.2.7.0.0
-  __TEXT.__text: 0x72a74
-  __TEXT.__auth_stubs: 0x1f80
+322.60.4.0.0
+  __TEXT.__text: 0x76c24
+  __TEXT.__auth_stubs: 0x20a0
   __TEXT.__objc_stubs: 0xb60
-  __TEXT.__objc_methlist: 0x680
-  __TEXT.__const: 0x1c7c
+  __TEXT.__objc_methlist: 0x6a0
+  __TEXT.__const: 0x1c8c
   __TEXT.__objc_classname: 0x76c
-  __TEXT.__objc_methtype: 0xb92
-  __TEXT.__objc_methname: 0x19c5
-  __TEXT.__cstring: 0x7d5
+  __TEXT.__objc_methtype: 0xbd2
+  __TEXT.__objc_methname: 0x1a19
+  __TEXT.__cstring: 0x865
   __TEXT.__swift5_entry: 0x8
-  __TEXT.__constg_swiftt: 0x1068
+  __TEXT.__constg_swiftt: 0x10b0
   __TEXT.__swift5_typeref: 0x102f
   __TEXT.__swift5_builtin: 0x14
-  __TEXT.__swift5_reflstr: 0xb65
+  __TEXT.__swift5_reflstr: 0xb55
   __TEXT.__swift5_fieldmd: 0x9e8
   __TEXT.__swift5_assocty: 0xa8
   __TEXT.__swift5_proto: 0x128
   __TEXT.__swift5_types: 0x90
-  __TEXT.__oslogstring: 0x2fb2
+  __TEXT.__oslogstring: 0x3122
   __TEXT.__swift5_protos: 0x34
   __TEXT.__swift5_capture: 0x430
-  __TEXT.__unwind_info: 0xd08
-  __TEXT.__eh_frame: 0x1d38
+  __TEXT.__unwind_info: 0xd58
+  __TEXT.__eh_frame: 0x1ea8
   __DATA_CONST.__const: 0x1eb0
   __DATA_CONST.__objc_classlist: 0xa8
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0xb8
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x78
-  __DATA_CONST.__auth_got: 0xfc8
-  __DATA_CONST.__got: 0x490
+  __DATA_CONST.__auth_got: 0x1058
+  __DATA_CONST.__got: 0x498
   __DATA_CONST.__auth_ptr: 0x400
-  __DATA.__objc_const: 0x1e68
-  __DATA.__objc_selrefs: 0x428
+  __DATA.__objc_const: 0x1e70
+  __DATA.__objc_selrefs: 0x430
   __DATA.__objc_data: 0x2b8
-  __DATA.__data: 0x1f50
+  __DATA.__data: 0x1f98
   __DATA.__bss: 0x1a90
   __DATA.__common: 0x50
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 7F199BED-5718-343F-9688-F867FC63A691
-  Functions: 1113
-  Symbols:   752
-  CStrings:  554
+  UUID: 81BF90EB-80CB-3ED2-A3FD-647A0879DB46
+  Functions: 1128
+  Symbols:   771
+  CStrings:  566
 
Symbols:
+ _$s15ManagedSettings15enableTelemetrys12StaticStringVvg
+ _$s2os12OSSignpostIDV3logACSo03OS_a1_D0C_tcfC
+ _$s2os12OSSignpostIDV8rawValues6UInt64Vvg
+ _$s2os12OSSignpostIDVMa
+ _$s2os12OSSignposterV15ManagedSettingsE5agentACvgZ
+ _$s2os12OSSignposterV9logHandleSo03OS_a1_C0Cvg
+ _$s2os12OSSignposterVMa
+ _$s2os15OSSignpostErrorO9doubleEndyA2CmFWC
+ _$s2os15OSSignpostErrorOMa
+ _$s2os23OSSignpostIntervalStateC10signpostIDAA0bF0Vvg
+ _$s2os23OSSignpostIntervalStateC2id6isOpenAcA0B2IDV_Sbtcfc
+ _$s2os23OSSignpostIntervalStateCMa
+ _$s2os28checkForErrorAndConsumeState5stateAA010OSSignpostD0OAA0i8IntervalG0C_tF
+ _$s2os6LoggerV15ManagedSettingsE16appDataMigrationACvgZ
+ _$sSo18os_signpost_type_ta0A0E3endABvgZ
+ _$sSo18os_signpost_type_ta0A0E5beginABvgZ
+ _$sSo9OS_os_logC0B0E16signpostsEnabledSbvg
+ _$ss12StaticStringV11descriptionSSvg
+ __os_signpost_emit_with_name_impl
CStrings:
+ "%{public}s"
+ "Migrated record %{public}s from %{public}s to %{public}s"
+ "Migrating app data from %{public}s to %{public}s"
+ "No data to migrate for %{public}s"
+ "Not migrating data from unauthorized %{public}s"
+ "Not migrating data to %{public}s, which already has its own data"
+ "Not migrating data to unauthorized %{public}s"
+ "[Error] Interval already ended"
+ "com.apple.private.managed-settings.app-data-migration"
+ "managedsettings-agent-updateStore"
+ "migrateAppDataFromBundleIdentifier:toBundleIdentifier:replyHandler:"
+ "v40@0:8@\"NSString\"16@\"NSString\"24@?<v@?@\"NSError\">32"
```
