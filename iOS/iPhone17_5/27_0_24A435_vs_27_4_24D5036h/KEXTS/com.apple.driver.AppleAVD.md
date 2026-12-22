## com.apple.driver.AppleAVD

> `com.apple.driver.AppleAVD`

```diff

-993.1.0.0.0
-  __TEXT.__os_log: 0x1d318
+996.0.0.0.0
+  __TEXT.__os_log: 0x1d452
   __TEXT.__cstring: 0x8588
   __TEXT.__const: 0xf53cc
-  __TEXT_EXEC.__text: 0x68a14
+  __TEXT_EXEC.__text: 0x68cb4
   __TEXT_EXEC.__auth_stubs: 0x6f0
   __DATA.__data: 0x1334
   __DATA.__common: 0x78

   __DATA_CONST.__auth_got: 0x378
   __DATA_CONST.__got: 0xd0
   __DATA_CONST.__auth_ptr: 0x10
-  UUID: EDA27FE2-8F73-3497-B582-07ADE8035B5C
+  UUID: 752174CF-C3E6-3F8F-855B-0F44962722A5
   Functions: 2328
   Symbols:   0
-  CStrings:  1794
+  CStrings:  1796
 
Functions:
~ __ZN10CAvdApComm14validateFieldsEPhj : 324 -> 464
~ __ZN13PriorityQueue24insertDecodeFrameCommandEP8sPQEntry : 604 -> 672
~ sub_fffffff008691958 -> sub_fffffff00873a568 : 716 -> 832
~ sub_fffffff0086926d0 -> sub_fffffff00873b354 : 400 -> 508
~ sub_fffffff00869b87c -> sub_fffffff00874456c : 716 -> 832
~ __ZN15CAvdApCommViola18patchSliceDataSizeEPh28_DecryptSliceDataSizePatcherj : 716 -> 832
~ __ZN18AppleAVDUserClient16processFrameDoneEjiijP16DecProfileParams : 1088 -> 1176
~ sub_fffffff0086acc90 -> sub_fffffff008755ac0 : 140 -> 56
~ __ZN22AppleAVDCommandPatcher19addFrameRefToMemoryEP22_userspaceMappedMemoryj : 320 -> 324
CStrings:
+ "AppleAVD: ERROR: %s(): Invalid workOffset=%u, numWorks=%u\n"
+ "AppleAVD: ERROR: %s(): Validation failed - buffer codec %u, session codec %u\n"
```
