## PFLNightingaleD

> `/System/Library/ExtensionKit/Extensions/PFLNightingaleD.appex/PFLNightingaleD`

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
- `__DATA.__objc_selrefs`

```diff

-42.0.0.0.0
-  __TEXT.__text: 0xdd4
+56.0.0.0.0
+  __TEXT.__text: 0xdf8
   __TEXT.__auth_stubs: 0x270
   __TEXT.__objc_stubs: 0x40
   __TEXT.__const: 0x11a

   __TEXT.__objc_methname: 0x1c
   __TEXT.__unwind_info: 0xb8
   __TEXT.__eh_frame: 0xd0
-  __DATA_CONST.__const: 0xe8
+  __DATA_CONST.__const: 0xf8
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__auth_got: 0x140
   __DATA_CONST.__got: 0x60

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
-  UUID: 11958AB3-ABFB-3EE4-9458-6114AAE26A15
+  UUID: 63A2297C-D993-3DDA-960C-BADDCB106015
   Functions: 24
-  Symbols:   51
+  Symbols:   53
   CStrings:  2
 
Symbols:
+ __swift_FORCE_LOAD_$_swiftMetalKit
+ __swift_FORCE_LOAD_$_swiftModelIO
+ _objc_release_x19
+ _swift_retain_x21
- _objc_release_x28
- _swift_retain_x19
Functions:
~ sub_100001dec -> sub_100001e7c : 884 -> 920
```
