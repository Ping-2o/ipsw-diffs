## AVD.videodecoder

> `/System/Library/VideoDecoders/AVD.videodecoder`

```diff

-993.1.0.0.0
-  __TEXT.__text: 0x18f7dc
+996.0.0.0.0
+  __TEXT.__text: 0x190b38
   __TEXT.__objc_methlist: 0x1fc
   __TEXT.__const: 0xc4cf
-  __TEXT.__oslogstring: 0x161a6
-  __TEXT.__cstring: 0x5625
+  __TEXT.__oslogstring: 0x1683b
+  __TEXT.__cstring: 0x571a
   __TEXT.__gcc_except_tab: 0xe74
-  __TEXT.__unwind_info: 0x2098
+  __TEXT.__unwind_info: 0x20a0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_superrefs: 0x18
   __DATA_CONST.__got: 0x0
   __AUTH_CONST.__const: 0x5940
-  __AUTH_CONST.__cfstring: 0x800
+  __AUTH_CONST.__cfstring: 0x820
   __AUTH_CONST.__objc_const: 0x6e0
   __AUTH_CONST.__weak_auth_got: 0x38
   __AUTH_CONST.__objc_intobj: 0x48
-  __AUTH_CONST.__auth_got: 0x8b8
-  __AUTH.__objc_data: 0x50
+  __AUTH_CONST.__auth_got: 0x8c0
   __DATA.__objc_ivar: 0x70
   __DATA.__common: 0x30
-  __DATA_DIRTY.__objc_data: 0x140
+  __DATA_DIRTY.__objc_data: 0x190
   __DATA_DIRTY.__data: 0x78
   __DATA_DIRTY.__bss: 0x50
   __DATA_DIRTY.__common: 0x18

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 4D0A16AC-8F8E-3585-9D33-E426E99E5E1F
-  Functions: 4380
-  Symbols:   3657
-  CStrings:  2066
+  UUID: 066CD032-2118-3F2C-8B5F-A1A2140B1845
+  Functions: 4414
+  Symbols:   3663
+  CStrings:  2091
 
Symbols:
+ _OUTLINED_FUNCTION_27
+ _SetStrictBitstreamValidation
+ _SetStrictBitstreamValidationProperty
+ __ZNK6CAHDec25strictBitstreamValidationEv
+ _arc4random_buf
+ _kVTDecompressionPropertyKey_EnableStrictBitstreamValidation
CStrings:
+ "18:51:38"
+ "18:51:39"
+ "18:51:40"
+ "AVD_EnableStrictBitstreamValidation"
+ "AppleAVD: ERROR: %{public}s(): %u reference pictures already marked, cannot add another\n\n"
+ "AppleAVD: ERROR: %{public}s(): AppleAVDSetParameter call for kAppleAVDSetStrictBitstreamValidation returned ERROR\n\n"
+ "AppleAVD: ERROR: %{public}s(): AppleAVD_HEVCVideoDecoder ERROR: Could not enable multiview decoding\n"
+ "AppleAVD: ERROR: %{public}s(): [pred] rps->NumDeltaPocs >= HEVC_MAX_DPB, is %d\n"
+ "AppleAVD: ERROR: %{public}s(): [pred] rps->NumNegativePics >= HEVC_MAX_DPB, is %d\n"
+ "AppleAVD: ERROR: %{public}s(): [pred] rps->NumPositivePics >= HEVC_MAX_DPB, is %d\n"
+ "AppleAVD: ERROR: %{public}s(): bad index %u\n"
+ "AppleAVD: ERROR: %{public}s(): calcLayersToDecodeFromDisplayLayersList ERROR: numLayersToDecode %d exceeds supported 2\n"
+ "AppleAVD: ERROR: %{public}s(): kVTDecompressionPropertyKey_RequestedMVHEVCVideoLayerIDs cannot be changed after decoding has started (frame# %d)\n"
+ "AppleAVD: ERROR: %{public}s(): kVTDecompressionPropertyKey_RequestedMVHEVCVideoLayerIDs error: invalid layer id at index %d\n"
+ "AppleAVD: ERROR: %{public}s(): kVTDecompressionPropertyKey_RequestedMVHEVCVideoLayerIDs error: videoLayerID %d not declared in VPS at index %d\n"
+ "AppleAVD: ERROR: %{public}s(): kVTDecompressionPropertyKey_RequestedMVHEVCVideoLayerIDs error: videoLayerID %d out of range [0, %d) at index %d\n"
+ "AppleAVD: ERROR: %{public}s(): propertyValue (%p) is invalid!\n\n"
+ "AppleAVD: ERROR: %{public}s(): rps->NumNegativePics >= HEVC_MAX_DPB, is %d\n"
+ "AppleAVD: ERROR: %{public}s(): rps->NumPositivePics >= HEVC_MAX_DPB, is %d\n"
+ "AppleAVD: INFO: %{public}s(): cfg4: %d %d\n"
+ "AppleAVD: INFO: %{public}s(): tile %u size header past buffer end\n\n"
+ "AppleAVD: WARNING: %{public}s(): trying to set kAppleAVDSetStrictBitstreamValidation before videoContext was created!\n\n"
+ "Dec 11 2026"
+ "SetStrictBitstreamValidation"
+ "SetStrictBitstreamValidationProperty"
+ "calcLayersToDecodeFromDisplayLayersList"
+ "m_avc_max_slices"
+ "reference count exceeds AvcRefPrms bound"
+ "slice->short_term_ref_pic_set_idx"
+ "too many slices!"
- "21:36:59"
- "21:37:00"
- "AVC_MAX_SLICES"
- "AppleAVD: INFO: %{public}s(): cfg4: %d\n"
- "Aug 13 2026"
```
