## com.apple.driver.AppleM2ScalerCSCDriver

> `com.apple.driver.AppleM2ScalerCSCDriver`

```diff

-200.75.0.0.0
+200.80.0.0.0
   __TEXT.__const: 0xc31d0
-  __TEXT.__cstring: 0x2595b
-  __TEXT_EXEC.__text: 0x142870
+  __TEXT.__cstring: 0x259f3
+  __TEXT_EXEC.__text: 0x142cc8
   __TEXT_EXEC.__auth_stubs: 0xbf0
   __DATA.__data: 0x22388
   __DATA.__common: 0x2738
   __DATA.__bss: 0x2134
   __DATA_CONST.__mod_init_func: 0x698
   __DATA_CONST.__mod_term_func: 0x670
-  __DATA_CONST.__const: 0x2ad60
+  __DATA_CONST.__const: 0x2ae30
   __DATA_CONST.__kalloc_type: 0x4e80
   __DATA_CONST.__kalloc_var: 0x13b0
   __DATA_CONST.__auth_got: 0x5f8
   __DATA_CONST.__got: 0xb8
   __DATA_CONST.__auth_ptr: 0x88
-  Functions: 10311
+  Functions: 10338
   Symbols:   0
-  CStrings:  3739
+  CStrings:  3742
 
Functions:
+ sub_fffffff009174d48
+ sub_fffffff009179850
+ sub_fffffff00917aee8
+ sub_fffffff00918b628
+ sub_fffffff0091a05d0
~ __ZN23AppleM2ScalerCSCHalMSR824validateAddressingFormatEP18M2ScalerCSCRequest : 2124 -> 2668
+ sub_fffffff0091a2bac
+ sub_fffffff0091a6168
+ sub_fffffff0091aff20
+ sub_fffffff0091ba554
+ sub_fffffff0091c7d68
+ sub_fffffff0091ca5d8
+ sub_fffffff0091d7b94
+ sub_fffffff0091de3b0
+ sub_fffffff0091e3028
~ __ZNK19AppleM2ScalerCSCHal18validateDimensionsE19DestinationOrSourceP18M2ScalerCSCRequest : 936 -> 1124
+ sub_fffffff0091eb3a8
+ sub_fffffff0091edfc8
+ sub_fffffff0091f3c54
+ sub_fffffff00921fedc
+ sub_fffffff009226fb4
+ sub_fffffff00922d9e4
+ sub_fffffff0092482c8
+ sub_fffffff009258d28
+ sub_fffffff00925fad8
+ sub_fffffff00926d48c
+ sub_fffffff009276240
+ sub_fffffff009276a74
+ __ZN23AppleM2ScalerCSCHalMSR824validateAddressingFormatEP18M2ScalerCSCRequest.cold.1
CStrings:
+ "%s %s DMA stride %llu exceeds %u\n"
+ "%s pitch exceeds the %u byte DMA stride register: luma=%u chroma=%u alpha=%u\n"
+ "Pix Format %s not supported for tiling\n"
```
