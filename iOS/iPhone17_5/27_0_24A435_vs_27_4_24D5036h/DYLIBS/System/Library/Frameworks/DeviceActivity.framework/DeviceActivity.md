## DeviceActivity

> `/System/Library/Frameworks/DeviceActivity.framework/DeviceActivity`

```diff

-407.0.0.0.0
-  __TEXT.__text: 0x95478
-  __TEXT.__objc_methlist: 0x4b0
-  __TEXT.__const: 0x3ac8
-  __TEXT.__constg_swiftt: 0xe5c
-  __TEXT.__swift5_typeref: 0x1436
-  __TEXT.__swift5_builtin: 0x78
-  __TEXT.__swift5_reflstr: 0x9e1
-  __TEXT.__swift5_fieldmd: 0xfd0
-  __TEXT.__swift5_assocty: 0x1e8
-  __TEXT.__swift5_proto: 0x2f0
-  __TEXT.__swift5_types: 0x118
+407.2.3.0.0
+  __TEXT.__text: 0x97174
+  __TEXT.__objc_methlist: 0x4b8
+  __TEXT.__const: 0x3c48
+  __TEXT.__constg_swiftt: 0xe98
+  __TEXT.__swift5_typeref: 0x14b2
+  __TEXT.__swift5_builtin: 0x8c
+  __TEXT.__swift5_reflstr: 0xa01
+  __TEXT.__swift5_fieldmd: 0x1014
+  __TEXT.__swift5_assocty: 0x200
+  __TEXT.__swift5_proto: 0x304
+  __TEXT.__swift5_types: 0x120
   __TEXT.__swift5_protos: 0x34
-  __TEXT.__cstring: 0xaee
-  __TEXT.__swift5_capture: 0x588
-  __TEXT.__oslogstring: 0x14ab
+  __TEXT.__cstring: 0xb1e
+  __TEXT.__swift5_capture: 0x5f0
+  __TEXT.__oslogstring: 0x157b
   __TEXT.__swift_as_entry: 0x3c
   __TEXT.__swift_as_ret: 0x50
   __TEXT.__swift_as_cont: 0x98
-  __TEXT.__unwind_info: 0x1a48
-  __TEXT.__eh_frame: 0x2e18
+  __TEXT.__unwind_info: 0x1ab8
+  __TEXT.__eh_frame: 0x2f08
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x100
+  __DATA_CONST.__const: 0x110
   __DATA_CONST.__objc_classlist: 0x28
   __DATA_CONST.__objc_protolist: 0x70
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x7f8
+  __DATA_CONST.__objc_selrefs: 0x818
   __DATA_CONST.__objc_protorefs: 0x40
   __DATA_CONST.__got: 0x0
-  __AUTH_CONST.__const: 0x3020
+  __AUTH_CONST.__const: 0x32c0
   __AUTH_CONST.__cfstring: 0x40
-  __AUTH_CONST.__objc_const: 0xd20
-  __AUTH_CONST.__auth_got: 0xcd0
+  __AUTH_CONST.__objc_const: 0xd48
+  __AUTH_CONST.__auth_got: 0xd08
   __AUTH.__objc_data: 0x120
   __AUTH.__data: 0x600
-  __DATA.__data: 0x908
-  __DATA.__bss: 0x4100
+  __DATA.__data: 0x958
+  __DATA.__bss: 0x4300
   __DATA.__common: 0x30
   __DATA_DIRTY.__objc_data: 0x280
-  __DATA_DIRTY.__data: 0x10e8
-  __DATA_DIRTY.__bss: 0x1480
-  __DATA_DIRTY.__common: 0xa0
+  __DATA_DIRTY.__data: 0x1118
+  __DATA_DIRTY.__bss: 0x1500
+  __DATA_DIRTY.__common: 0xd0
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: A56ECFA7-2C94-3F32-87EA-A3701025E0D7
-  Functions: 2452
-  Symbols:   789
-  CStrings:  175
+  UUID: CDEC95B6-515C-3964-BED3-1EB064F1AB68
+  Functions: 2510
+  Symbols:   804
+  CStrings:  182
 
Symbols:
+ ___swift_closure_destructor.65Tm
+ ___swift_memcpy4_4
+ _associated conformance 14DeviceActivity12EventStreamsV5BiomeV6SourceOSHAASQ
+ _os_unfair_lock_lock
+ _os_unfair_lock_unlock
+ _swift_retain_x8
+ _symbolic SDySS_____G 14DeviceActivity12EventStreamsV5BiomeV6SourceO
+ _symbolic SS______t 14DeviceActivity12EventStreamsV5BiomeV6SourceO
+ _symbolic _____ 14DeviceActivity12EventStreamsV5BiomeV6SourceO
+ _symbolic _____ So16os_unfair_lock_sV
+ _symbolic _____ s6UInt32V
+ _symbolic _____ySS_____G s18_DictionaryStorageC 14DeviceActivity12EventStreamsV5BiomeV6SourceO
+ _symbolic _____ySS______tG s23_ContiguousArrayStorageC 14DeviceActivity12EventStreamsV5BiomeV6SourceO
+ _symbolic _____ySo8_DKEventCSgG s23_ContiguousArrayStorageC
+ _symbolic _____y_____Sg_____G s13ManagedBufferCsRi__rlE 14DeviceActivity12EventStreamsV5BiomeV6SourceO So16os_unfair_lock_sV
+ _type_layout_string So16os_unfair_lock_sV
- ___swift_closure_destructor.244Tm
CStrings:
+ "BiomeSource.plist"
+ "Failed to read the Biome source: %{public}s"
+ "Failed to write the Biome source %{public}s: %{public}s"
+ "Refreshing all activity due to queryStart (%{public}s) being after now (%{public}s)"
+ "Set the Biome source to %{public}s"
+ "The Biome source is missing from %{public}s"
+ "demo"
+ "production"
- "Skipping refresh because query start: %{public}s, is out of bounds: %{public}s - %{public}s"
```
