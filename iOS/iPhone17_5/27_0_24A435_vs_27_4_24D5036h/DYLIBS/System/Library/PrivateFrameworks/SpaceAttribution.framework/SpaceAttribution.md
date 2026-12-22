## SpaceAttribution

> `/System/Library/PrivateFrameworks/SpaceAttribution.framework/SpaceAttribution`

```diff

-496.0.1.0.0
-  __TEXT.__text: 0x13810
-  __TEXT.__objc_methlist: 0x14b0
-  __TEXT.__const: 0x160
-  __TEXT.__cstring: 0x1367
-  __TEXT.__oslogstring: 0x13e1
-  __TEXT.__gcc_except_tab: 0x6d0
-  __TEXT.__unwind_info: 0x650
+499.80.3.0.0
+  __TEXT.__text: 0x13d18
+  __TEXT.__objc_methlist: 0x14f8
+  __TEXT.__const: 0x170
+  __TEXT.__cstring: 0x13cf
+  __TEXT.__oslogstring: 0x147e
+  __TEXT.__gcc_except_tab: 0x6f8
+  __TEXT.__unwind_info: 0x668
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_classlist: 0xb0
   __DATA_CONST.__objc_protolist: 0x20
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xe08
+  __DATA_CONST.__objc_selrefs: 0xe38
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x68
   __DATA_CONST.__objc_arraydata: 0x138
   __DATA_CONST.__got: 0x168
   __AUTH_CONST.__const: 0x140
-  __AUTH_CONST.__cfstring: 0x1420
-  __AUTH_CONST.__objc_const: 0x1ec8
+  __AUTH_CONST.__cfstring: 0x1460
+  __AUTH_CONST.__objc_const: 0x1f28
   __AUTH_CONST.__objc_intobj: 0x60
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__objc_arrayobj: 0x90
   __AUTH_CONST.__auth_got: 0x0
-  __DATA.__objc_ivar: 0x140
+  __DATA.__objc_ivar: 0x148
   __DATA.__data: 0x180
   __DATA.__bss: 0x68
   __DATA_DIRTY.__objc_data: 0x6e0

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 48F5AB99-6C75-3DC9-B53B-38A97AD02033
-  Functions: 598
-  Symbols:   966
-  CStrings:  328
+  UUID: 5D52E8C7-16E9-39D3-B8A9-BAE5F9396A01
+  Functions: 607
+  Symbols:   975
+  CStrings:  334
 
Symbols:
+ +[SASupport getAtimeUpdateCountersForPath:info:]
+ -[SAAppSize setUnbilledCloneSize:]
+ -[SAAppSize unbilledCloneSize]
+ -[SAAppSizerResults addToVCCDetails:key:]
+ -[SAAppSizerResults setVccDetails:]
+ -[SAAppSizerResults vccDetails]
+ GCC_except_table102
+ GCC_except_table103
+ GCC_except_table104
+ GCC_except_table108
+ GCC_except_table115
+ GCC_except_table50
+ GCC_except_table88
+ GCC_except_table92
+ GCC_except_table93
+ GCC_except_table99
+ _OBJC_IVAR_$_SAAppSize._unbilledCloneSize
+ _OBJC_IVAR_$_SAAppSizerResults._vccDetails
- GCC_except_table100
- GCC_except_table101
- GCC_except_table105
- GCC_except_table112
- GCC_except_table49
- GCC_except_table86
- GCC_except_table89
- GCC_except_table90
- GCC_except_table97
CStrings:
+ "%s: %@\nfixed size: %llu\ndata size: %llu\nclone size: %llu\nunbilled clone size: %llu\npurgeable size: %llu\n\n"
+ "%s: No counters output pointer was provided"
+ "%s: No path was provided"
+ "+[SASupport getAtimeUpdateCountersForPath:info:]"
+ "<%@ fixedSize = %llu, stagedSize = %llu, dataSize = %llu, cloneSize = %llu, unbilledCloneSize = %llu, purgeableSize = %llu>"
+ "Failed to GET atime update counters for %s with error %d (%s)"
+ "q"
+ "unbilledCloneSize"
+ "vccDetails"
- "%s: %@\nfixed size: %llu\ndata size: %llu\nclone size: %llu\npurgeable size: %llu\n\n"
- "<%@ fixedSize = %llu, stagedSize = %llu, dataSize = %llu, cloneSize = %llu, purgeableSize = %llu>"
- "a"
```
