## cameraispd

> `/usr/libexec/cameraispd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`

```diff

-20.77.0.0.0
-  __TEXT.__text: 0x7e754
-  __TEXT.__auth_stubs: 0x1f90
+20.306.2.0.0
+  __TEXT.__text: 0x84550
+  __TEXT.__auth_stubs: 0x1ff0
   __TEXT.__objc_stubs: 0x11e0
   __TEXT.__objc_methlist: 0x270
-  __TEXT.__gcc_except_tab: 0x1a2c
-  __TEXT.__const: 0x2c18
-  __TEXT.__cstring: 0x7c83
-  __TEXT.__oslogstring: 0x5fd3
+  __TEXT.__gcc_except_tab: 0x1bb4
+  __TEXT.__const: 0x2c88
+  __TEXT.__cstring: 0x820b
+  __TEXT.__oslogstring: 0x62bc
   __TEXT.__objc_methname: 0x13f2
   __TEXT.__objc_classname: 0x88
-  __TEXT.__objc_methtype: 0x1067
-  __TEXT.__unwind_info: 0x12c0
-  __DATA_CONST.__const: 0x9ac0
-  __DATA_CONST.__cfstring: 0x3060
+  __TEXT.__objc_methtype: 0x10ca
+  __TEXT.__unwind_info: 0x1360
+  __DATA_CONST.__const: 0x9b20
+  __DATA_CONST.__cfstring: 0x3100
   __DATA_CONST.__objc_classlist: 0x18
   __DATA_CONST.__objc_protolist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8

   __DATA_CONST.__objc_intobj: 0x78
   __DATA_CONST.__objc_arraydata: 0x10
   __DATA_CONST.__objc_arrayobj: 0x30
-  __DATA_CONST.__auth_got: 0xfd8
-  __DATA_CONST.__got: 0xcd8
-  __DATA_CONST.__auth_ptr: 0x50
+  __DATA_CONST.__auth_got: 0x1008
+  __DATA_CONST.__got: 0xce0
+  __DATA_CONST.__auth_ptr: 0x48
   __DATA.__objc_const: 0x5c8
   __DATA.__objc_selrefs: 0x590
   __DATA.__objc_ivar: 0x38
   __DATA.__objc_data: 0xf0
-  __DATA.__data: 0x3be2c0
+  __DATA.__data: 0x5ad550
   __DATA.__common: 0x10
   __DATA.__bss: 0x8c
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libamsupport.dylib
+  - /usr/lib/libbsm.0.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libtailspin.dylib
   - /usr/lib/libz.1.dylib
-  UUID: ED28C4FC-B872-3C28-B4D6-47B6DB1FE6F4
-  Functions: 1578
-  Symbols:   933
-  CStrings:  1916
+  UUID: A93C54B1-AD9E-34CB-9045-D64F080124D1
+  Functions: 1626
+  Symbols:   940
+  CStrings:  1966
 
Symbols:
+ _audit_token_to_pid
+ _dispatch_group_async
+ _dispatch_time
+ _kFigCaptureStreamMetadata_SmartTapAlgorithmMetadata
+ _kill
+ _localtime_r
+ _sandbox_check_by_audit_token
CStrings:
+ "%s - ABDNet: frame %d, id %d \n"
+ "%s - DumpGmc: cannot open %s\n"
+ "%s - DumpGmc: dump directory does not fit in %zu bytes, not dumping this run\n"
+ "%s - Error reading kernel config cache - chan: %d, res: 0x%08X\n"
+ "%s - GMC cache ready: projector version %d\n"
+ "%s - GMC controller failed, status: %d\n"
+ "%s - GMC controller succeeded, running ISF...\n"
+ "%s - GMC post-ISF distortion center offset: %.9f, %.9f\n"
+ "%s - GMC: projector info refresh did not complete in %d msec\n"
+ "%s - GMC_RAW_RESULT ts=%s status=%d statusStr=\"%s\" rotAng=[%.9g %.9g %.9g] (mrad) EFL=%.9g (IR px) eflUm=%.9g dcRan=%d dcx=%.9g dcy=%.9g (IR px) dcApplied=%d dcoffx=%.9g dcoffy=%.9g (mm) dopDc=%.9g dopEfl=%.9g coverage=%.9g gmsPoints=%u durationMs=%d\n"
+ "%s - channel configs not valid - exiting\n"
+ "%s - kernel config count %d != firmware %d - chan: %d\n"
+ "%s - procName:%s / audit_token:0x%08x/0x%08x/0x%08x/0x%08x/0x%08x/0x%08x/0x%08x/0x%08x\n"
+ "%s%s-GMC-%u%s"
+ "%s: CloseInterfaceToSavageCam without a matching open\n"
+ ".bin"
+ ".out.bin"
+ "/usr/local/share/firmware/isp/2027_01XX.dat"
+ "/usr/local/share/firmware/isp/2327_01XX.dat"
+ "/usr/local/share/firmware/isp/2327_02XX.dat"
+ "/usr/local/share/firmware/isp/2727_01XX.dat"
+ "/usr/local/share/firmware/isp/3527_02XX.dat"
+ "/usr/local/share/firmware/isp/3527_03XX.dat"
+ "/usr/local/share/firmware/isp/4227_01XX.dat"
+ "/usr/local/share/firmware/isp/4427_01XX.dat"
+ "/usr/local/share/firmware/isp/7127_02XX.dat"
+ "/usr/local/share/firmware/isp/7327_01XX.dat"
+ "/usr/local/share/firmware/isp/7327_02XX.dat"
+ "/var/mobile/Media/DCIM/"
+ "20.306.2"
+ "@36@0:8^{ISPDevice={ISPDeviceCachedConfigs=IB{sCIspCmdConfigGet=ISSIIIII}^{ISPDeviceCachedConfigChannel}^{ISPModuleParams}}^{ISPDeviceController}I^{__CFDictionary}I^{ISPMotionManager}^{ISPDeviceImpactManager}^{ISPServicesRemote}^{ISPExclaveDebugService}^{SystemStatus}I[4096c]{?=[8I]}{?=[8I]}B^{ISPFirmwareWorkProcessor}BBII^{ISPPlatformInfoStruct}i^v^{__CFRunLoopSource}III{_opaque_pthread_mutex_t=q[56c]}B[7{ISPNotification=*Bi}][7{ISPNotification=*Bi}]{ISPNotification=*Bi}{ISPNotification=*Bi}{ISPNotification=*Bi}II{os_unfair_lock_s=I}^?^v^{__CFDictionary}[7B]{DCSAudioAccelClientConfigStruct=Q@?^?@?^?}^{DCSAudioAccelManager}}16I24^{ISPServicesRemote=@@^?^v*}28"
+ "AH_angle_camPort"
+ "AH_angle_delta"
+ "AH_angle_max"
+ "AH_angle_min"
+ "AH_angle_sessionDuration"
+ "AH_angle_start"
+ "AH_angle_stop"
+ "B24@0:8^{ISPDevice={ISPDeviceCachedConfigs=IB{sCIspCmdConfigGet=ISSIIIII}^{ISPDeviceCachedConfigChannel}^{ISPModuleParams}}^{ISPDeviceController}I^{__CFDictionary}I^{ISPMotionManager}^{ISPDeviceImpactManager}^{ISPServicesRemote}^{ISPExclaveDebugService}^{SystemStatus}I[4096c]{?=[8I]}{?=[8I]}B^{ISPFirmwareWorkProcessor}BBII^{ISPPlatformInfoStruct}i^v^{__CFRunLoopSource}III{_opaque_pthread_mutex_t=q[56c]}B[7{ISPNotification=*Bi}][7{ISPNotification=*Bi}]{ISPNotification=*Bi}{ISPNotification=*Bi}{ISPNotification=*Bi}II{os_unfair_lock_s=I}^?^v^{__CFDictionary}[7B]{DCSAudioAccelClientConfigStruct=Q@?^?@?^?}^{DCSAudioAccelManager}}16"
+ "CacheChannelConfigs"
+ "Could not find %s as %s (errno: %d)"
+ "DcEstimateX"
+ "DcEstimateY"
+ "DopDc"
+ "DopEfl"
+ "DumpGmcDir"
+ "Error: GMC-DC offset is not finite."
+ "Failed to report the ISP Hinge Angle metrics to analyticsd: %08X\n\n"
+ "Found %s at %s."
+ "GMC Fail: DC fit still trimming after the last fit"
+ "GMC Fail: DC solve DOP_DC too large"
+ "GMC Fail: DC solve DOP_EFL too large"
+ "GMC Fail: DC solve failed"
+ "GMC Fail: Distortion center out of tolerance"
+ "GMC Fail: Not enough points after DC outlier rejection"
+ "GMC_DCDopTest, DOP_DC: %lf, DOP_EFL: %lf, thresholds: (%lf, %lf)\n"
+ "GMC_DCToleranceTest, offset: (%lf, %lf) mm, tolerance: %lf mm\n"
+ "GMC_DC_DIAG dcx=%.6f dcy=%.6f sigx=%.6f sigy=%.6f dopdc=%.6f dopefl=%.6f resid=%.6e n=%u status=%d\n"
+ "GMC_DC_OUTLIERS n=%u valid=%u kept=%u rejected=%u sigma_anchored=%.6f sigma_fit=%.6f fits=%u still_trimmed=%u status=%d lmeds_samples=%u anchored_rounds=%u\n"
+ "ISF: History does not contain enough active records (%d of %d < %d) to give a reliable result."
+ "ISF: New calculated distortion center: x=%.9f, y=%.9f"
+ "RefreshOnPowerThread"
+ "Unexpected client Get data length=%zu expected=%zu (pid %{private}d)\n"
+ "Unexpected client Set data length=%zu expected=%zu (pid %{private}d)\n"
+ "Will use ISP references"
+ "Will use SEP references"
+ "^{ISPDevice={ISPDeviceCachedConfigs=IB{sCIspCmdConfigGet=ISSIIIII}^{ISPDeviceCachedConfigChannel}^{ISPModuleParams}}^{ISPDeviceController}I^{__CFDictionary}I^{ISPMotionManager}^{ISPDeviceImpactManager}^{ISPServicesRemote}^{ISPExclaveDebugService}^{SystemStatus}I[4096c]{?=[8I]}{?=[8I]}B^{ISPFirmwareWorkProcessor}BBII^{ISPPlatformInfoStruct}i^v^{__CFRunLoopSource}III{_opaque_pthread_mutex_t=q[56c]}B[7{ISPNotification=*Bi}][7{ISPNotification=*Bi}]{ISPNotification=*Bi}{ISPNotification=*Bi}{ISPNotification=*Bi}II{os_unfair_lock_s=I}^?^v^{__CFDictionary}[7B]{DCSAudioAccelClientConfigStruct=Q@?^?@?^?}^{DCSAudioAccelManager}}"
+ "cameracaptured"
+ "com.apple.applecamerad.AHAngleMetrics"
+ "com.apple.gmc.refresh"
+ "gmcDumpWrite"
+ "sparse reference plist"
+ "sparseLP reference plist"
- "%s - Error getting LSC polynomial - chan: %d, res: 0x%08X\n"
- "%s - Error getting camera config - chan: %d, res: 0x%08X\n"
- "%s - Front camera supports auto-focus: %d\n"
- "%s - GMC controller succeeded and front camera supports auto-focus, running ISF...\n"
- "%s - procNameForCIL:%s / audit_token:0x%08x/0x%08x/0x%08x/0x%08x/0x%08x/0x%08x/0x%08x/0x%08x\n"
- "%s%d.bin"
- "/var/mobile/Media/DCIM/%s-GMC-"
- "20.77"
- "@36@0:8^{ISPDevice={ISPDeviceCachedConfigs=IB{sCIspCmdConfigGet=ISSIIIII}^{ISPDeviceCachedConfigChannel}^{ISPModuleParams}}^?^v^{ISPDeviceController}I^{__CFDictionary}I^{ISPMotionManager}^{ISPDeviceImpactManager}^{ISPServicesRemote}^{ISPExclaveDebugService}^{SystemStatus}I[4096c]{?=[8I]}^{ISPFirmwareWorkProcessor}BBII^{ISPPlatformInfoStruct}i^v^{__CFRunLoopSource}III{_opaque_pthread_mutex_t=q[56c]}B[7{ISPNotification=*Bi}][7{ISPNotification=*Bi}]{ISPNotification=*Bi}{ISPNotification=*Bi}{ISPNotification=*Bi}II^{__CFDictionary}{DCSAudioAccelClientConfigStruct=Q@?^?@?^?}^{DCSAudioAccelManager}}16I24^{ISPServicesRemote=@@^?^v*}28"
- "B24@0:8^{ISPDevice={ISPDeviceCachedConfigs=IB{sCIspCmdConfigGet=ISSIIIII}^{ISPDeviceCachedConfigChannel}^{ISPModuleParams}}^?^v^{ISPDeviceController}I^{__CFDictionary}I^{ISPMotionManager}^{ISPDeviceImpactManager}^{ISPServicesRemote}^{ISPExclaveDebugService}^{SystemStatus}I[4096c]{?=[8I]}^{ISPFirmwareWorkProcessor}BBII^{ISPPlatformInfoStruct}i^v^{__CFRunLoopSource}III{_opaque_pthread_mutex_t=q[56c]}B[7{ISPNotification=*Bi}][7{ISPNotification=*Bi}]{ISPNotification=*Bi}{ISPNotification=*Bi}{ISPNotification=*Bi}II^{__CFDictionary}{DCSAudioAccelClientConfigStruct=Q@?^?@?^?}^{DCSAudioAccelManager}}16"
- "BufferInUseHighWaterMark"
- "Could not find reference plist at %s (errno: %d). Will use ISP references"
- "Found reference plist at %s. Will use SEP references"
- "ISP still in use by another session; keeping shared interface open\n"
- "ROI_BottomLeft"
- "ROI_TopLeft"
- "ROI_TopMid"
- "SmartTapAlgorithmMetadata"
- "TotalBuffersInPool"
- "TotalFaceIDAttempts"
- "^{ISPDevice={ISPDeviceCachedConfigs=IB{sCIspCmdConfigGet=ISSIIIII}^{ISPDeviceCachedConfigChannel}^{ISPModuleParams}}^?^v^{ISPDeviceController}I^{__CFDictionary}I^{ISPMotionManager}^{ISPDeviceImpactManager}^{ISPServicesRemote}^{ISPExclaveDebugService}^{SystemStatus}I[4096c]{?=[8I]}^{ISPFirmwareWorkProcessor}BBII^{ISPPlatformInfoStruct}i^v^{__CFRunLoopSource}III{_opaque_pthread_mutex_t=q[56c]}B[7{ISPNotification=*Bi}][7{ISPNotification=*Bi}]{ISPNotification=*Bi}{ISPNotification=*Bi}{ISPNotification=*Bi}II^{__CFDictionary}{DCSAudioAccelClientConfigStruct=Q@?^?@?^?}^{DCSAudioAccelManager}}"
- "com.apple.applecamerad.PearlMemoryUsage"
- "com.apple.applecamerad.PearlStrayLightCompute"
```
