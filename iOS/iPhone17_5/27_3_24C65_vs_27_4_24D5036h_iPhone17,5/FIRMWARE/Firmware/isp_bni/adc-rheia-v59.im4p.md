## adc-rheia-v59.im4p

> `Firmware/isp_bni/adc-rheia-v59.im4p`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__eh_frame`
- `__DATA.__const`
- `__DATA.__data`
- `__DATA.__data_copy`
- `__DATA._rtk_smp_main`
- `__DATA._rtk_mtab`

```diff

-  __TEXT.__text: 0x9e9a90
+  __TEXT.__text: 0x9ea08c
   __TEXT.__const: 0x95b710
-  __TEXT.__cstring: 0x95529
+  __TEXT.__cstring: 0x95765
   __TEXT.text_env: 0x4f1a4
   __TEXT.__constructor: 0x0
   __TEXT.__init_offsets: 0x0

   __DATA.__mod_init_func: 0x0
   __DATA._rtk_threads: 0x0
   __DATA.__zerofill: 0x6fe8f8
-  Functions: 8352
+  Functions: 8356
   Symbols:   0
-  CStrings:  16271
+  CStrings:  16279
 
CStrings:
+ "%s %s GMC inject 0x%08x ignored: no Pearl calibration on this device"
+ "19:50:41"
+ "CRT: CPCECalibManagerIR.cpp:%d [DSI] GMC inject: calibration restored\n"
+ "CRT: CPCECalibManagerIR.cpp:%d [DSI] GMC inject: projector rot%c %+d urad\n"
+ "Ch[%lu]: VIO INPUTDUMP section [offset %u size %u] exceeds cvdBufOut size %lu; dropping frame"
+ "Ch[%lu]: blobOutSize %u exceeds max %u, rejecting"
+ "Ch[%lu]: reserveOutSize %u / inputDumpSize %u exceeds max %u, rejecting"
+ "[DSI] GMC inject 0x%08x: unknown field %u, ignored"
+ "[DSI] GMC inject: distortion-center injection needs GMC-DC, not in this firmware, ignored"
- "21:50:18"
```
