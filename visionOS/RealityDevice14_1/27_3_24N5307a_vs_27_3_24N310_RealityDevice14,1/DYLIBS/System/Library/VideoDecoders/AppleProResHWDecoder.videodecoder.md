## AppleProResHWDecoder.videodecoder

> `/System/Library/VideoDecoders/AppleProResHWDecoder.videodecoder`

```diff

 602.0.0.0.0
-  __TEXT.__text: 0x2032c
+  __TEXT.__text: 0x2065c
   __TEXT.__const: 0x743e0
-  __TEXT.__gcc_except_tab: 0x484
-  __TEXT.__cstring: 0x1171
-  __TEXT.__oslogstring: 0x4639
-  __TEXT.__unwind_info: 0x418
+  __TEXT.__gcc_except_tab: 0x488
+  __TEXT.__cstring: 0x119b
+  __TEXT.__oslogstring: 0x47cf
+  __TEXT.__unwind_info: 0x420
   __TEXT.__auth_stubs: 0x0
   __DATA_CONST.__weak_got: 0x8
   __DATA_CONST.__got: 0x0

   - /System/Library/PrivateFrameworks/CoreAnalytics.framework/CoreAnalytics
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
-  Functions: 526
+  Functions: 530
   Symbols:   546
-  CStrings:  398
+  CStrings:  404
 
CStrings:
+ "ERROR AppleProResHW (0x%x): %d: %s(): GetDecodeChunkInfo failed (%d) for RAW\n"
+ "ERROR AppleProResHW (0x%x): %d: %s(): GetSubFrameSliceInfo failed (%d) for YCbCr\n"
+ "ERROR AppleProResHW (0x%x): %d: %s(): Slice data for subframe %d picture %d exceeds frameSize %u\n"
+ "ERROR AppleProResHW (0x%x): %d: %s(): number of subframes (%d) exceeds maximum limit\n"
+ "ERROR AppleProResHW: %d: %s(): failed to make subframe Id=%d\n"
+ "ProResDecoder_GetSubFramePictureSliceInfo"
```
