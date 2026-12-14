## AVD.videodecoder

> `/System/Library/VideoDecoders/AVD.videodecoder`

```diff

-995.0.0.0.0
-  __TEXT.__text: 0x18fbec
+996.0.0.0.0
+  __TEXT.__text: 0x190b38
   __TEXT.__objc_methlist: 0x1fc
   __TEXT.__const: 0xc4cf
-  __TEXT.__oslogstring: 0x164b3
-  __TEXT.__cstring: 0x5669
+  __TEXT.__oslogstring: 0x1683b
+  __TEXT.__cstring: 0x5711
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

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 4388
-  Symbols:   3658
-  CStrings:  2075
+  Functions: 4414
+  Symbols:   3663
+  CStrings:  2090
 
Symbols:
+ _OUTLINED_FUNCTION_27
+ _SetStrictBitstreamValidation
+ _SetStrictBitstreamValidationProperty
+ __ZNK6CAHDec25strictBitstreamValidationEv
+ _kVTDecompressionPropertyKey_EnableStrictBitstreamValidation
CStrings:
+ "20:50:25"
+ "20:50:26"
+ "AVD_EnableStrictBitstreamValidation"
+ "AppleAVD: ERROR: %{public}s(): %u reference pictures already marked, cannot add another\n\n"
+ "AppleAVD: ERROR: %{public}s(): AppleAVDSetParameter call for kAppleAVDSetStrictBitstreamValidation returned ERROR\n\n"
+ "AppleAVD: ERROR: %{public}s(): [pred] rps->NumDeltaPocs >= HEVC_MAX_DPB, is %d\n"
+ "AppleAVD: ERROR: %{public}s(): [pred] rps->NumNegativePics >= HEVC_MAX_DPB, is %d\n"
+ "AppleAVD: ERROR: %{public}s(): [pred] rps->NumPositivePics >= HEVC_MAX_DPB, is %d\n"
+ "AppleAVD: ERROR: %{public}s(): bad index %u\n"
+ "AppleAVD: ERROR: %{public}s(): propertyValue (%p) is invalid!\n\n"
+ "AppleAVD: ERROR: %{public}s(): rps->NumNegativePics >= HEVC_MAX_DPB, is %d\n"
+ "AppleAVD: ERROR: %{public}s(): rps->NumPositivePics >= HEVC_MAX_DPB, is %d\n"
+ "AppleAVD: INFO: %{public}s(): cfg4: %d %d\n"
+ "AppleAVD: INFO: %{public}s(): tile %u size header past buffer end\n\n"
+ "AppleAVD: WARNING: %{public}s(): trying to set kAppleAVDSetStrictBitstreamValidation before videoContext was created!\n\n"
+ "Nov 17 2026"
+ "SetStrictBitstreamValidation"
+ "SetStrictBitstreamValidationProperty"
+ "reference count exceeds AvcRefPrms bound"
+ "slice->short_term_ref_pic_set_idx"
- "21:08:44"
- "21:08:45"
- "21:08:46"
- "AppleAVD: INFO: %{public}s(): cfg4: %d\n"
- "Oct 13 2026"
```
