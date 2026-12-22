## modelcatalogdump

> `/usr/bin/modelcatalogdump`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__swift5_entry`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_fieldmd`
- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_types`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__swift5_capture`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_selrefs`

```diff

-302.6.0.3.0
-  __TEXT.__text: 0x1ae88
-  __TEXT.__auth_stubs: 0x1250
+308.15.12.0.0
+  __TEXT.__text: 0x1b5c0
+  __TEXT.__auth_stubs: 0x1280
   __TEXT.__objc_stubs: 0x120
   __TEXT.__const: 0x5e4
   __TEXT.__swift5_entry: 0x8
   __TEXT.__constg_swiftt: 0xa0
-  __TEXT.__swift5_typeref: 0x3e7
+  __TEXT.__swift5_typeref: 0x3f1
   __TEXT.__swift5_fieldmd: 0xc0
-  __TEXT.__cstring: 0x942
+  __TEXT.__cstring: 0x962
   __TEXT.__swift5_builtin: 0x14
   __TEXT.__swift5_proto: 0x34
   __TEXT.__swift5_types: 0x10

   __TEXT.__objc_methtype: 0xf
   __TEXT.__swift5_reflstr: 0x70
   __TEXT.__objc_methname: 0x9e
-  __TEXT.__unwind_info: 0x570
-  __TEXT.__eh_frame: 0x10a8
-  __DATA_CONST.__const: 0x3c0
+  __TEXT.__unwind_info: 0x580
+  __TEXT.__eh_frame: 0x10b0
+  __DATA_CONST.__const: 0x3c8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__auth_got: 0x930
+  __DATA_CONST.__auth_got: 0x948
   __DATA_CONST.__got: 0x1a0
   __DATA_CONST.__auth_ptr: 0x228
   __DATA.__objc_selrefs: 0x48
-  __DATA.__data: 0x388
+  __DATA.__data: 0x390
   __DATA.__bss: 0x680
   __DATA.__common: 0x18
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswiftCoreAudio.dylib
   - /usr/lib/swift/libswiftCoreFoundation.dylib
   - /usr/lib/swift/libswiftCoreLocation.dylib
+  - /usr/lib/swift/libswiftCoreMIDI.dylib
   - /usr/lib/swift/libswiftDispatch.dylib
   - /usr/lib/swift/libswiftIntents.dylib
   - /usr/lib/swift/libswiftMetal.dylib

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswift_DarwinFoundation1.dylib
+  - /usr/lib/swift/libswift_DarwinFoundation2.dylib
   - /usr/lib/swift/libswift_DarwinFoundation3.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: AD4D6193-1BDA-3B9C-8A6E-34AAC6F3493A
+  UUID: A0C7E8A3-4847-32A4-8CCB-12A92983CC75
   Functions: 543
-  Symbols:   124
+  Symbols:   126
   CStrings:  54
 
Symbols:
+ __swift_FORCE_LOAD_$_swiftCoreMIDI
+ _setvbuf
CStrings:
+ "Asset Availability will be displayed for each combination of (<language>, <isMainlandChina>) parameters relevant to the current device"
- "Asset Availability will be displayed for each <language> parameter relevant to the current device"
```
