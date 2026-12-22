## EXSurface

> `/System/Library/PrivateFrameworks/EXSurface.framework/EXSurface`

```diff

-16.0.15.0.0
-  __TEXT.__text: 0x4300
-  __TEXT.__objc_methlist: 0xa5c
+16.2.0.0.0
+  __TEXT.__text: 0x4364
+  __TEXT.__objc_methlist: 0xaa4
   __TEXT.__cstring: 0x689
   __TEXT.__gcc_except_tab: 0x4c
   __TEXT.__swift5_typeref: 0xfa

   __TEXT.__swift5_fieldmd: 0xbc
   __TEXT.__swift5_proto: 0x8
   __TEXT.__swift5_types: 0x8
-  __TEXT.__unwind_info: 0x1e8
+  __TEXT.__unwind_info: 0x1f0
   __TEXT.__eh_frame: 0x78
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_classlist: 0x68
   __DATA_CONST.__objc_protolist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2c8
+  __DATA_CONST.__objc_selrefs: 0x2f8
   __DATA_CONST.__objc_superrefs: 0x60
   __DATA_CONST.__got: 0x130
   __AUTH_CONST.__const: 0x120

   __AUTH_CONST.__objc_const: 0x15f8
   __AUTH_CONST.__auth_got: 0x2d0
   __DATA.__objc_ivar: 0xc8
-  __DATA.__data: 0x140
+  __DATA.__data: 0x20
   __DATA.__bss: 0x110
   __DATA_DIRTY.__objc_data: 0x410
+  __DATA_DIRTY.__data: 0x120
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/IOSurface.framework/IOSurface

   - /usr/lib/swift/libswiftObjectiveC.dylib
   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
-  UUID: 4B10500B-C4E4-3301-8DCD-7E61F39D32F0
-  Functions: 247
-  Symbols:   515
+  UUID: DC7D03B3-264E-36AD-A394-D8FC2F49A10D
+  Functions: 253
+  Symbols:   521
   CStrings:  35
 
Symbols:
+ -[EXSurfaceMemoryRegion(Private) _isMapGrowingOffset:size:]
+ -[EXSurfaceMemoryRegion(Private) _shrinkMappedToMinimum]
+ -[EXSurfaceMemoryRegion(Private) lockRegion]
+ -[EXSurfaceMemoryRegion(Private) maxMappedSize]
+ -[EXSurfaceMemoryRegion(Private) numAllocated]
+ -[EXSurfaceMemoryRegion(Private) unlockRegion]
```
