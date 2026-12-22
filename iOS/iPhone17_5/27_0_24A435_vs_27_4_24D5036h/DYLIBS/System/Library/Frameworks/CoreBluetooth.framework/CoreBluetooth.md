## CoreBluetooth

> `/System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth`

```diff

-2700.51.1.3.0
-  __TEXT.__text: 0xd81d8
-  __TEXT.__objc_methlist: 0xd6a4
-  __TEXT.__const: 0x2d49
+2703.1.0.0.0
+  __TEXT.__text: 0xda0e8
+  __TEXT.__objc_methlist: 0xd7c4
+  __TEXT.__const: 0x2da5
   __TEXT.__oslogstring: 0x320b
-  __TEXT.__cstring: 0x1af09
+  __TEXT.__cstring: 0x1b006
   __TEXT.__gcc_except_tab: 0x25f8
   __TEXT.__ustring: 0x82
-  __TEXT.__unwind_info: 0x29e8
+  __TEXT.__unwind_info: 0x2a18
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x6a78
+  __DATA_CONST.__const: 0x6b08
   __DATA_CONST.__objc_classlist: 0x358
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0xf8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5cc8
+  __DATA_CONST.__objc_selrefs: 0x5d48
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x1a0
   __DATA_CONST.__objc_arraydata: 0x140
   __DATA_CONST.__got: 0x420
   __AUTH_CONST.__const: 0x5e0
-  __AUTH_CONST.__cfstring: 0x11260
-  __AUTH_CONST.__objc_const: 0x1c580
-  __AUTH_CONST.__objc_intobj: 0x900
+  __AUTH_CONST.__cfstring: 0x112e0
+  __AUTH_CONST.__objc_const: 0x1c710
+  __AUTH_CONST.__objc_intobj: 0x930
   __AUTH_CONST.__objc_dictobj: 0x118
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__auth_got: 0xa30
-  __AUTH.__objc_data: 0xa00
-  __DATA.__objc_ivar: 0x1374
-  __DATA.__data: 0xf98
+  __AUTH.__objc_data: 0x50
+  __DATA.__objc_ivar: 0x1390
+  __DATA.__data: 0xcf8
   __DATA.__common: 0x8
-  __DATA_DIRTY.__objc_data: 0x1770
-  __DATA_DIRTY.__data: 0x1d0
+  __DATA_DIRTY.__objc_data: 0x2120
+  __DATA_DIRTY.__data: 0x470
   __DATA_DIRTY.__bss: 0x240
   __DATA_DIRTY.__common: 0x10
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: DEDB2DF8-3F1C-3D7D-ACC8-7958CF63CDFD
-  Functions: 5534
-  Symbols:   8433
-  CStrings:  5124
+  UUID: 54A7EE0A-855F-3CAC-BC07-B2562B850945
+  Functions: 5562
+  Symbols:   8464
+  CStrings:  5144
 
Symbols:
+ -[CBChannelSoundingProcedureTonesData phyDebugData]
+ -[CBChannelSoundingProcedureTonesData phyDebugNumSteps]
+ -[CBDevice _clearFindMyProxyServiceData]
+ -[CBDevice _clearProximityServiceAccessoryCategory]
+ -[CBDevice _clearProximityServiceColorCode]
+ -[CBDevice _clearProximityServiceProductKitBackoffTicks]
+ -[CBDevice findMyProxyServiceData]
+ -[CBDevice proximityServiceAccessoryCategory]
+ -[CBDevice proximityServiceColorCode]
+ -[CBDevice proximityServiceProductKitBackoffTicks]
+ -[CBDevice setFindMyProxyServiceData:]
+ -[CBDevice setProximityServiceAccessoryCategory:]
+ -[CBDevice setProximityServiceColorCode:]
+ -[CBDevice setProximityServiceProductKitBackoffTicks:]
+ -[CBDeviceDataProximityService proximityServiceAccessoryCategory]
+ -[CBDeviceDataProximityService proximityServiceColorCode]
+ -[CBDeviceDataProximityService proximityServiceProductKitBackoffTicks]
+ -[CBDeviceDataProximityService setProximityServiceAccessoryCategory:]
+ -[CBDeviceDataProximityService setProximityServiceColorCode:]
+ -[CBDeviceDataProximityService setProximityServiceProductKitBackoffTicks:]
+ -[CBHomeKitProxAccessoryMetadata accessoryCategory]
+ -[CBHomeKitProxAccessoryMetadata setAccessoryCategory:]
+ -[CBWPDaemonAdvertisingData advertisingUseCase]
+ -[CBWPDaemonAdvertisingData setAdvertisingUseCase:]
+ GCC_except_table539
+ GCC_except_table544
+ GCC_except_table559
+ GCC_except_table622
+ _CBAdvReportMetricHeySiri
+ _OBJC_IVAR_$_CBChannelSoundingProcedureTonesData._phyDebugData
+ _OBJC_IVAR_$_CBChannelSoundingProcedureTonesData._phyDebugNumSteps
+ _OBJC_IVAR_$_CBDeviceDataProximityService._proximityServiceAccessoryCategory
+ _OBJC_IVAR_$_CBDeviceDataProximityService._proximityServiceColorCode
+ _OBJC_IVAR_$_CBDeviceDataProximityService._proximityServiceProductKitBackoffTicks
+ _OBJC_IVAR_$_CBHomeKitProxAccessoryMetadata._accessoryCategory
+ _OBJC_IVAR_$_CBWPDaemonAdvertisingData._advertisingUseCase
- GCC_except_table527
- GCC_except_table532
- GCC_except_table547
- GCC_except_table610
- _CBManagerIsIOBluetoothShim
CStrings:
+ "\v"
+ ", %s %llu"
+ ", fmpSD <%@>"
+ ", fmpSD <private>"
+ ", useCase: %s"
+ "5!"
+ "ATVRemote1,5"
+ "FindMyProxy"
+ "FindMyProxyOptedIn"
+ "HomeAccessory"
+ "J490Setup"
+ "J491Setup"
+ "MobileBluetooth-2703.1"
+ "MusicHandoffScan"
+ "ProximityServiceThirdPartyHomeSetup"
+ "SharedTVUser"
+ "fmpSD"
+ "kCBAdvReportMetricHeySiri"
+ "kCBCSPhyDebugData"
+ "kCBCSPhyDebugNumSteps"
+ "psAC"
+ "psBT"
+ "psCC"
- "\t"
- "MobileBluetooth-2700.51.1.3"
- "kCBManagerIsIOBluetoothShim"
```
