## com.apple.driver.AppleAVD

> `com.apple.driver.AppleAVD`

```diff

-995.0.0.0.0
-  __TEXT.__os_log: 0x1d318
+996.0.0.0.0
+  __TEXT.__os_log: 0x1d452
   __TEXT.__cstring: 0x8588
   __TEXT.__const: 0xf53cc
-  __TEXT_EXEC.__text: 0x68a1c
+  __TEXT_EXEC.__text: 0x68cb4
   __TEXT_EXEC.__auth_stubs: 0x6f0
   __DATA.__data: 0x1334
   __DATA.__common: 0x78

   __DATA_CONST.__auth_ptr: 0x10
   Functions: 2328
   Symbols:   0
-  CStrings:  1794
+  CStrings:  1796
 
Functions:
~ __ZN10CAvdApComm14validateFieldsEPhj : 324 -> 464
~ __ZN13PriorityQueue24insertDecodeFrameCommandEP8sPQEntry : 604 -> 672
~ sub_fffffff0086bbef8 -> sub_fffffff0086d2508 : 716 -> 832
~ sub_fffffff0086bcc70 -> sub_fffffff0086d32f4 : 400 -> 508
~ sub_fffffff0086c5e1c -> sub_fffffff0086dc50c : 716 -> 832
~ __ZN15CAvdApCommViola18patchSliceDataSizeEPh28_DecryptSliceDataSizePatcherj : 716 -> 832
CStrings:
+ "AppleAVD: ERROR: %s(): Invalid workOffset=%u, numWorks=%u\n"
+ "AppleAVD: ERROR: %s(): Validation failed - buffer codec %u, session codec %u\n"
```
