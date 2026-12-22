## WPDaemon

> `/System/Library/PrivateFrameworks/WPDaemon.framework/WPDaemon`

```diff

-2700.51.1.3.0
-  __TEXT.__text: 0x5e514
-  __TEXT.__objc_methlist: 0x45a4
-  __TEXT.__cstring: 0x4a6d
+2703.1.0.0.0
+  __TEXT.__text: 0x5ffd4
+  __TEXT.__objc_methlist: 0x4654
+  __TEXT.__cstring: 0x4c26
   __TEXT.__const: 0x290
-  __TEXT.__oslogstring: 0xaf97
-  __TEXT.__gcc_except_tab: 0x1294
-  __TEXT.__unwind_info: 0x2060
+  __TEXT.__oslogstring: 0xb02f
+  __TEXT.__gcc_except_tab: 0x12cc
+  __TEXT.__unwind_info: 0x20c0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x12f8
+  __DATA_CONST.__const: 0x1320
   __DATA_CONST.__objc_classlist: 0xf8
   __DATA_CONST.__objc_protolist: 0x80
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x28b0
+  __DATA_CONST.__objc_selrefs: 0x2950
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0xe0
-  __DATA_CONST.__objc_arraydata: 0x2d0
-  __DATA_CONST.__got: 0x4b8
-  __AUTH_CONST.__const: 0x6e08
-  __AUTH_CONST.__cfstring: 0x3860
-  __AUTH_CONST.__objc_const: 0x8a88
+  __DATA_CONST.__objc_arraydata: 0x2d8
+  __DATA_CONST.__got: 0x4d0
+  __AUTH_CONST.__const: 0x6f28
+  __AUTH_CONST.__cfstring: 0x3a60
+  __AUTH_CONST.__objc_const: 0x8b98
   __AUTH_CONST.__weak_auth_got: 0x18
-  __AUTH_CONST.__objc_intobj: 0x180
+  __AUTH_CONST.__objc_intobj: 0x198
   __AUTH_CONST.__objc_arrayobj: 0x48
-  __AUTH_CONST.__auth_got: 0x510
-  __DATA.__objc_ivar: 0x578
+  __AUTH_CONST.__auth_got: 0x540
+  __DATA.__objc_ivar: 0x598
   __DATA.__data: 0x600
   __DATA.__bss: 0x4
   __DATA_DIRTY.__objc_data: 0x9b0
-  __DATA_DIRTY.__bss: 0x108
+  __DATA_DIRTY.__bss: 0x110
   __DATA_DIRTY.__common: 0x10
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: B9264988-D23B-3CDB-A176-9B316C728C7B
-  Functions: 3595
-  Symbols:   2974
-  CStrings:  1559
+  UUID: 66415CCA-E4D5-3019-8A7C-109A0C237FA5
+  Functions: 3637
+  Symbols:   3013
+  CStrings:  1583
 
Symbols:
+ +[LeAdvertisingMetric getAdvReportDictFromXPC:]
+ -[LeAdvertisingMetric getAdvReportMetricCBv1]
+ -[LeAdvertisingMetric getAdvReportTimestamps]
+ -[LeAdvertisingMetric getAdvReportXPCRepresentation]
+ -[LeAdvertisingMetric setAdvReportTimestamps:]
+ -[LeAdvertisingMetric setDaemonXPCSendAt]
+ -[LeAdvertisingMetric setGapRxAt:]
+ -[LeAdvertisingMetric setHciRxAt:]
+ -[LeAdvertisingMetric setObserverRxAt]
+ -[LeAdvertisingMetric setPreNotifyAt]
+ -[LeAdvertisingMetric setScanMgrRxAt]
+ -[LeAdvertisingMetric setWPDClientAt]
+ -[WPDClient advReportMetricSet]
+ -[WPDClient setAdvReportMetricSet:]
+ -[WPDStatsManager sendStatsToCoreAnalytics:stats:]
+ GCC_except_table110
+ GCC_except_table120
+ GCC_except_table140
+ GCC_except_table30
+ GCC_except_table43
+ _CBAdvReportMetricHeySiri
+ _NSCocoaErrorDomain
+ _OBJC_IVAR_$_LeAdvertisingMetric.daemonXPCSendAt
+ _OBJC_IVAR_$_LeAdvertisingMetric.gapRxAt
+ _OBJC_IVAR_$_LeAdvertisingMetric.hciRxAt
+ _OBJC_IVAR_$_LeAdvertisingMetric.observerRxAt
+ _OBJC_IVAR_$_LeAdvertisingMetric.preNotifyAt
+ _OBJC_IVAR_$_LeAdvertisingMetric.scanMgrRxAt
+ _OBJC_IVAR_$_LeAdvertisingMetric.wpdClientAt
+ _OBJC_IVAR_$_WPDClient._advReportMetricSet
+ ___32-[WPDStatsManager reportPLStats]_block_invoke_3
+ ___45-[LeAdvertisingMetric getAdvReportMetricCBv1]_block_invoke
+ ___47+[LeAdvertisingMetric getAdvReportDictFromXPC:]_block_invoke
+ ___50-[WPDStatsManager sendStatsToCoreAnalytics:stats:]_block_invoke
+ ___50-[WPDStatsManager sendStatsToCoreAnalytics:stats:]_block_invoke_2
+ ___block_descriptor_56_e8_32r_e37_B24?0r*8"NSObject<OS_xpc_object>"16lr32l8
+ __xpc_type_dictionary
+ _objc_release_x10
+ _reportPLStats.onceToken
+ _xpc_dictionary_apply
+ _xpc_dictionary_get_count
+ _xpc_dictionary_set_uint64
+ _xpc_get_type
+ _xpc_uint64_get_value
- GCC_except_table109
- GCC_except_table139
- GCC_except_table33
- GCC_except_table35
- ___sendWPStatsToCoreAnalytics_block_invoke
CStrings:
+ "B24@?0r*8@\"NSObject<OS_xpc_object>\"16"
+ "BreadBoard"
+ "DaemonXPCToScanMgr"
+ "FindMyProxyOptedIn"
+ "GapRxToObserver"
+ "GapToObserver"
+ "HCIToGap"
+ "HeySiriAdvReportDurationWiProx"
+ "MusicHandoffScan"
+ "ObserverToPreNotify"
+ "PreNotifyToDaemonXPC"
+ "ProximityServiceThirdPartyHomeSetup"
+ "RPIdentity: skipping refresh, HeySiri adv missing auth tag flag"
+ "RPIdentity: skipping refresh, unexpected HeySiri adv length %lu (expected %lu)"
+ "ScanMgrToWPDClient"
+ "W!f$"
+ "WPDaemon iOS 27.4 (24D5036g) (WirelessProximity-2703.1) (Release) built on 2026-12-11 18:36:04"
+ "WPScanRequest blob value exceeds maximum length"
+ "WPScanRequest mask value exceeds maximum length"
+ "[LeAdvMetric] getAdvReportMetricCBv1 (ms) %@"
+ "[LeAdvMetric] inXPC not a dict"
+ "com.apple.Bluetooth.%@"
+ "daemonXPCSendAt"
+ "gapRxAt"
+ "hciRxAt"
+ "observerRxAt"
+ "preNotifyAt"
+ "scanMgrRxAt"
+ "wpdClientAt"
- "%@%@"
- "RPIdentity: skipping refresh, unexpected HeySiri adv length %lu"
- "W!f#"
- "WPDaemon iOS 27.0 (24A425) (WirelessProximity-2700.51.1.3) (Release) built on 2026-08-21 20:41:23"
- "com.apple.Bluetooth."
```
