## CoreUI

> `/System/Library/PrivateFrameworks/CoreUI.framework/CoreUI`

```diff

-1011.4.0.0.0
-  __TEXT.__text: 0xe4ae8
+1011.5.0.0.0
+  __TEXT.__text: 0xe4ce0
   __TEXT.__delay_stubs: 0x100
   __TEXT.__delay_helper: 0x148
   __TEXT.__objc_methlist: 0xa420
   __TEXT.__const: 0x64d8
   __TEXT.__gcc_except_tab: 0x2ca0
-  __TEXT.__cstring: 0x262db
+  __TEXT.__cstring: 0x2647b
   __TEXT.__oslogstring: 0x200
   __TEXT.__constg_swiftt: 0x2fc
   __TEXT.__swift5_typeref: 0x38e

   __TEXT.__swift5_capture: 0x168
   __TEXT.__swift5_proto: 0x20
   __TEXT.__swift5_assocty: 0x58
-  __TEXT.__unwind_info: 0x4188
+  __TEXT.__unwind_info: 0x4190
   __TEXT.__eh_frame: 0x120
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
   - /usr/lib/xr/libRuntimeSupport.dylib
-  Functions: 5866
-  Symbols:   9243
-  CStrings:  5528
+  Functions: 5868
+  Symbols:   9247
+  CStrings:  5533
 
Symbols:
+ GCC_except_table101
+ GCC_except_table104
+ ___CSIBitmapIsInsideData
+ ___blockFormatForASTCBlockSize
Functions:
~ _CUIExpandATECompressedDataIntoBuffer : 1204 -> 1120
+ ___blockFormatForASTCBlockSize
~ _CUIATECompressedDataFromBuffer : 2416 -> 2516
~ -[_CSIRenditionBlockData expandCSIBitmapData:fromSlice:makeReadOnly:] : 1716 -> 1720
~ -[_CUIThemeTextureImageRendition _initWithCSIHeader:version:] : 792 -> 880
+ ___CSIBitmapIsInsideData
~ -[_CUIThemePixelRendition _initWithCSIHeader:version:] : 3160 -> 3192
~ ___csiCopyImageTextureDataWithOptions : 588 -> 600
~ ___csiTextureDataLockData : 56 -> 80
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
