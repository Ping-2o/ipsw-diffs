## libAppleEXR.dylib

> `/usr/lib/libAppleEXR.dylib`

```diff

-1006.0.0.0.0
-  __TEXT.__text: 0xa02ec
+1012.0.0.0.0
+  __TEXT.__text: 0xa1798
   __TEXT.__objc_methlist: 0x254
   __TEXT.__const: 0x211bc
-  __TEXT.__gcc_except_tab: 0x4e0
-  __TEXT.__cstring: 0x456f
+  __TEXT.__gcc_except_tab: 0x4e4
+  __TEXT.__cstring: 0x46b7
   __TEXT.__oslogstring: 0x3
-  __TEXT.__unwind_info: 0x828
+  __TEXT.__unwind_info: 0x830
   __TEXT.__eh_frame: 0x130
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __AUTH_CONST.__cfstring: 0x400
   __AUTH_CONST.__objc_const: 0x610
   __AUTH_CONST.__weak_auth_got: 0x28
-  __AUTH_CONST.__auth_got: 0x208
+  __AUTH_CONST.__auth_got: 0x210
   __AUTH.__objc_data: 0x190
   __DATA.__data: 0x240
   __DATA.__bss: 0x20

   __DATA_DIRTY.__common: 0x1
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
+  - /System/Library/PrivateFrameworks/ASRKit.framework/ASRKit
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  UUID: ACFFBB07-8DA4-3812-8077-C992FD9ABAE3
-  Functions: 730
-  Symbols:   936
-  CStrings:  450
+  UUID: D91B645B-7598-3F3F-9067-AECFE4229538
+  Functions: 733
+  Symbols:   940
+  CStrings:  453
 
Symbols:
+ __ZN14AXRChunkHeader11GetMipLevelE11ChunkLayout
+ __ZN4Part11InitOffsetsEPKvmRmm11axr_flags_t
+ __ZNK15TileDecoder_B4426HasSubsampledPartialBlocksEv
+ __ZNK4Part20CheckChunkPartNumberEPKvmmm11axr_flags_t
+ __ZZN4Part11InitOffsetsEPKvmRmm11axr_flags_tE13kRowSizeProcs
+ _asr_check_parser
- __ZN4Part11InitOffsetsEPKvmRm11axr_flags_t
- __ZZN4Part11InitOffsetsEPKvmRm11axr_flags_tE13kRowSizeProcs
CStrings:
+ "%s error: expected rowBytes for channel size (%lu) x RGBA channel count (%lu) x width (%u) = %lu bytes\n\tThe provided destination row bytes is only %lu and the data will not fit.\n\tSkipping operation."
+ "EXR File corrupted: chunk appears in the offset table for part %lu, but reports it belongs to part %d"
+ "com.apple.appleexr.openexr"
```
