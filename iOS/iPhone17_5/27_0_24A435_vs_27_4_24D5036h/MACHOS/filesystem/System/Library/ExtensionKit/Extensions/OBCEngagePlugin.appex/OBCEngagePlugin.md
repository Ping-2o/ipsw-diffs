## OBCEngagePlugin

> `/System/Library/ExtensionKit/Extensions/OBCEngagePlugin.appex/OBCEngagePlugin`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__swift5_entry`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_typeref`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__auth_got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__data`

```diff

-42.0.0.0.0
-  __TEXT.__text: 0x11a88
+56.0.0.0.0
+  __TEXT.__text: 0x11be4
   __TEXT.__auth_stubs: 0xe90
   __TEXT.__objc_stubs: 0x220
   __TEXT.__const: 0xca8

   __TEXT.__objc_methname: 0x143
   __TEXT.__unwind_info: 0x458
   __TEXT.__eh_frame: 0x9f8
-  __DATA_CONST.__const: 0x7d8
+  __DATA_CONST.__const: 0x7e8
   __DATA_CONST.__objc_classlist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__auth_got: 0x750
-  __DATA_CONST.__got: 0x198
+  __DATA_CONST.__got: 0x1a0
   __DATA_CONST.__auth_ptr: 0x280
   __DATA.__objc_const: 0x190
   __DATA.__objc_selrefs: 0x88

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
-  UUID: 3B8EB69A-CF2D-3433-9EF7-F86C9CF48F83
+  UUID: 43D6018A-8984-304B-A516-F8A6C9306942
   Functions: 300
-  Symbols:   134
+  Symbols:   135
   CStrings:  91
 
Symbols:
+ __swift_FORCE_LOAD_$_swiftMetalKit
+ __swift_FORCE_LOAD_$_swiftModelIO
- _swift_retain_x25
Functions:
~ sub_1000023f4 -> sub_100002484 : 424 -> 516
~ sub_10000259c -> sub_100002688 : 1256 -> 1352
~ sub_100002b68 -> sub_100002cb4 : 240 -> 252
~ sub_100002e3c -> sub_100002f94 : 1308 -> 1336
~ sub_10000cefc -> sub_10000d070 : 260 -> 284
~ sub_10000d000 -> sub_10000d18c : 324 -> 360
~ sub_10000d59c -> sub_10000d74c : 116 -> 128
~ sub_10000d724 -> sub_10000d8e0 : 256 -> 280
~ sub_10000ea9c -> sub_10000ec70 : 132 -> 156
```
