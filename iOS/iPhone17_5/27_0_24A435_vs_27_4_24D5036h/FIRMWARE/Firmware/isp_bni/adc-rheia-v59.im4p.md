## adc-rheia-v59.im4p

> `Firmware/isp_bni/adc-rheia-v59.im4p`

### Sections with Same Size but Changed Content

- `__TEXT.__eh_frame`
- `__DATA.__data`
- `__DATA._rtk_power`
- `__DATA._rtk_patchbay`
- `__DATA.__data_copy`
- `__DATA._fwinfo`
- `__DATA._rtk_smp_main`
- `__DATA._rtk_mtab`
- `__DATA.__chain_starts`

```diff

-  __TEXT.__text: 0x9e7d44
-  __TEXT.__const: 0x95b570
-  __TEXT.__cstring: 0x94dc1
+  __TEXT.__text: 0x9ea08c
+  __TEXT.__const: 0x95b710
+  __TEXT.__cstring: 0x95765
   __TEXT.text_env: 0x4f1a4
   __TEXT.__constructor: 0x0
   __TEXT.__init_offsets: 0x0
   __TEXT.__eh_frame: 0x20c
-  __DATA.__const: 0x4c540
+  __DATA.__const: 0x4c628
   __DATA._rtk_heap: 0x1000
   __DATA.__data: 0xde8e0
   __DATA._rtk_power: 0x3f8

   __DATA.__chain_starts: 0x24
   __DATA.__mod_init_func: 0x0
   __DATA._rtk_threads: 0x0
-  __DATA.__zerofill: 0x7028f8
-  UUID: 6BD80499-0594-3E35-BE31-F270A8BCF365
-  Functions: 8348
+  __DATA.__zerofill: 0x6fe8f8
+  UUID: 742C9094-845B-3A3E-BEAE-B99F987243F7
+  Functions: 8356
   Symbols:   0
-  CStrings:  16230
+  CStrings:  16279
 
CStrings:
+ "%s %s GMC inject 0x%08x ignored: no Pearl calibration on this device"
+ "%s: SharedRawBufferPoolInfoGet: chBitMask 0x%x has no WIDE/TELE/SWIDE channel"
+ "19:50:41"
+ "CISP_CMD_APPLE_MULTI_CHS_COMBINED_AF_WINDOW_PARAM_SET: Invalid chBitMask 0x%x, chTot %zu\n"
+ "CISP_CMD_APPLE_MULTI_CHS_COMBINED_AF_WINDOW_PARAM_SET: Invalid totalNumAFParamWin %u, max allowed %d\n"
+ "CISP_CMD_CH_MULTICAM_AE_WINDOW_PARAM_SET: Invalid chId %u at %u, chTot %zu\n"
+ "CISP_CMD_CH_MULTICAM_CAMERA_CONTROL_ROI_SET: Invalid chId %u at %u, chTot %zu\n"
+ "CISP_CMD_CH_MULTICAM_COMBINED_AF_WINDOW_PARAM_SET: Invalid chId %u numWin %u at %u, chTot %zu\n"
+ "CRT: CPCECalibManagerIR.cpp:%d [DSI] GMC inject: calibration restored\n"
+ "CRT: CPCECalibManagerIR.cpp:%d [DSI] GMC inject: projector rot%c %+d urad\n"
+ "Ch[%lu]: VIO INPUTDUMP section [offset %u size %u] exceeds cvdBufOut size %lu; dropping frame"
+ "Ch[%lu]: blobOutSize %u exceeds max %u, rejecting"
+ "Ch[%lu]: reserveOutSize %u / inputDumpSize %u exceeds max %u, rejecting"
+ "IC[%zu] frameSkip set to 1 at ic stopping\n"
+ "Invalid LTM gamma curve 0x%08x\n"
+ "MULTICAM_MASTER_SLAVE_PARAMS_SET: totalSlaves %u exceeds MAX_CH_PER_SYNCGROUP %d, rejecting\n"
+ "MULTICAM_MASTER_SLAVE_PARAMS_SET: totalSlaves=%u previewMasterCh=%u statsMasterCh=%u out of range (chTot=%zu)\n"
+ "NVM header revision invalid %d - off %d\n"
+ "Quark isn't ready for start %llu, %u, pending %u, waited %llu us, serviced %u"
+ "StatsMasterSet: chId %d out of range (0..%d)"
+ "[%lu]: VIO LACC-match config alloc failed (%u)"
+ "[%lu]: VIO action config alloc failed (%u)"
+ "[%lu]: VIO config channel out of range"
+ "[%lu]: VIO operation config alloc failed (%u)"
+ "[%s] CH = 0x%zx VIO config size %u inconsistent with insize %u, rejecting"
+ "[%s] CMD = %#04x [%s]: chId %u mode %d out of range\n"
+ "[DSI] GMC inject 0x%08x: unknown field %u, ignored"
+ "[DSI] GMC inject: distortion-center injection needs GMC-DC, not in this firmware, ignored"
+ "bvc8"
+ "byc8"
+ "ch %zu: DUAL_PRIME pool drain timeout (%zu/%zu)"
+ "ch %zu: DUAL_PRIME_STILL pool drain timeout (%zu/%zu)"
+ "ch %zu: SLAVE_SHARE pool drain timeout (%zu/%zu)"
+ "ch %zu: forced ProcessStopped() after %u SIF errors in IC_STOPPING"
+ "ch %zu: raw pool drain timeout (%zu/%zu)"
+ "ch %zu: still raw pool drain timeout (%zu/%zu)"
+ "ch%zu wasPaused %d now %f RVsync %f FVsync %f\n"
+ "craw"
+ "pWinSet->winID >= CISP_APPLE_AE_WIN_0"
+ "raw10"
+ "raw12"
+ "raw14"
+ "raw16"
+ "raw8"
+ "rgp0"
+ "transition_mode019_to_mode550_revert_step0"
+ "transition_mode019_to_mode550_revert_step1"
+ "transition_mode019_to_mode550_step0"
+ "transition_mode019_to_mode550_step1"
+ "transition_mode019_to_mode650_revert_step0"
+ "transition_mode019_to_mode650_revert_step1"
+ "transition_mode019_to_mode650_step0"
+ "transition_mode019_to_mode650_step1"
- "22:01:29"
- "NVM header revision invalid\n"
- "Quark isn't ready for start %llu, %u"
- "ch %zu FC: %d Full Res Host Meta Data buffer not available"
```
