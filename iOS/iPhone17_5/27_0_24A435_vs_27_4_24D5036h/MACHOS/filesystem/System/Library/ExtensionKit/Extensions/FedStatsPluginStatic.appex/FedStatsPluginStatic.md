## FedStatsPluginStatic

> `/System/Library/ExtensionKit/Extensions/FedStatsPluginStatic.appex/FedStatsPluginStatic`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__swift5_typeref`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`

```diff

-42.0.0.0.0
-  __TEXT.__text: 0x9a0
+56.0.0.0.0
+  __TEXT.__text: 0x9a4
   __TEXT.__auth_stubs: 0x200
   __TEXT.__const: 0x112
   __TEXT.__swift5_entry: 0x8

   __TEXT.__swift_as_cont: 0x8
   __TEXT.__unwind_info: 0xa8
   __TEXT.__eh_frame: 0xd0
-  __DATA_CONST.__const: 0xe8
+  __DATA_CONST.__const: 0xf8
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__auth_got: 0x100
   __DATA_CONST.__got: 0x20

   - /usr/lib/swift/libswiftIntents.dylib
   - /usr/lib/swift/libswiftMLCompute.dylib
   - /usr/lib/swift/libswiftMetal.dylib
+  - /usr/lib/swift/libswiftMetalKit.dylib
+  - /usr/lib/swift/libswiftModelIO.dylib
   - /usr/lib/swift/libswiftNaturalLanguage.dylib
   - /usr/lib/swift/libswiftOSLog.dylib
   - /usr/lib/swift/libswiftObjectiveC.dylib

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: F8EB1081-CF0D-3274-A0D2-54350940E8D4
+  UUID: AEC6AAC3-4D91-381B-A06D-EC1FF21D673A
   Functions: 19
-  Symbols:   41
+  Symbols:   43
   CStrings:  1
 
Symbols:
+ __swift_FORCE_LOAD_$_swiftMetalKit
+ __swift_FORCE_LOAD_$_swiftModelIO
Functions:
~ sub_100001ba0 -> sub_100001c30 : 436 -> 440
```
