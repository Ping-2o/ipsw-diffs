## CoreUI

> `/System/Library/PrivateFrameworks/CoreUI.framework/CoreUI`

```diff

-1011.4.0.0.0
-  __TEXT.__text: 0xe6554
+1011.5.0.0.0
+  __TEXT.__text: 0xe6968
   __TEXT.__delay_stubs: 0x40
   __TEXT.__delay_helper: 0xa4
   __TEXT.__objc_methlist: 0xa420
   __TEXT.__const: 0x64d8
   __TEXT.__gcc_except_tab: 0x2cac
-  __TEXT.__cstring: 0x26071
+  __TEXT.__cstring: 0x26211
   __TEXT.__oslogstring: 0x200
   __TEXT.__constg_swiftt: 0x2fc
   __TEXT.__swift5_typeref: 0x38e

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 5830
-  Symbols:   9218
-  CStrings:  5518
+  Functions: 5832
+  Symbols:   9220
+  CStrings:  5523
 
Symbols:
+ ___CSIBitmapIsInsideData
+ ___blockFormatForASTCBlockSize
CStrings:
+ "CFDataRef CUIATECompressedDataFromBuffer(const u_int8_t *, int, uint32_t *, uint32_t *, uint32_t *, uint32_t *, uint32_t *, CFBooleanRef *, u_int32_t)"
+ "CoreUI: %s buffer (%u bytes) is too small for the ATE data header"
+ "CoreUI: %s declared sizes (compressed %u, uncompressed %u) do not fit in the buffer (%zu bytes)"
+ "CoreUI: %s embedded image width (%u) exceeds allocated buffer (%zu rowbytes)"
+ "CoreUI: CSI image index %u (offset %u) or its data is outside the rendition data: '%@'"
+ "CoreUI: CSI image index %u or its data is outside the rendition data: '%@'"
+ "_Bool CUIExpandATECompressedDataIntoBuffer(const u_int8_t *, _Bool, u_int8_t *, enum CSIPixelFormat, size_t, u_int32_t, u_int32_t)"
- "CFDataRef CUIATECompressedDataFromBuffer(const u_int8_t *, int, uint32_t *, uint32_t *, uint32_t *, uint32_t *, uint32_t *, CFBooleanRef *)"
- "_Bool CUIExpandATECompressedDataIntoBuffer(const u_int8_t *, _Bool, u_int8_t *, enum CSIPixelFormat, size_t, u_int32_t)"
```
