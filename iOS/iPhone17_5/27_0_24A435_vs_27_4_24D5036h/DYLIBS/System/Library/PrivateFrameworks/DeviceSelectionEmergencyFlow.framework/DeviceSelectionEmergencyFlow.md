## DeviceSelectionEmergencyFlow

> `/System/Library/PrivateFrameworks/DeviceSelectionEmergencyFlow.framework/DeviceSelectionEmergencyFlow`

```diff

-3600.49.15.0.0
-  __TEXT.__text: 0x18de4
-  __TEXT.__objc_methlist: 0x374
+3610.15.1.0.0
+  __TEXT.__text: 0x19518
+  __TEXT.__objc_methlist: 0x39c
   __TEXT.__dlopen_cstrs: 0x60
-  __TEXT.__const: 0x1208
+  __TEXT.__const: 0x1218
   __TEXT.__swift5_typeref: 0x5a0
   __TEXT.__swift5_fieldmd: 0x624
   __TEXT.__constg_swiftt: 0x78c

   __TEXT.__swift5_reflstr: 0x6bc
   __TEXT.__swift5_assocty: 0x30
   __TEXT.__swift5_capture: 0x264
-  __TEXT.__cstring: 0x4c2
+  __TEXT.__cstring: 0x4ed
   __TEXT.__oslogstring: 0x7e9
   __TEXT.__swift5_protos: 0x20
   __TEXT.__swift5_proto: 0xc8

   __TEXT.__swift_as_entry: 0xc0
   __TEXT.__swift_as_ret: 0xb8
   __TEXT.__swift_as_cont: 0x160
-  __TEXT.__gcc_except_tab: 0x30
-  __TEXT.__unwind_info: 0xa68
+  __TEXT.__gcc_except_tab: 0x38
+  __TEXT.__unwind_info: 0xab0
   __TEXT.__eh_frame: 0x178c
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_classlist: 0x70
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x290
+  __DATA_CONST.__objc_selrefs: 0x2c8
   __DATA_CONST.__objc_superrefs: 0x20
-  __DATA_CONST.__got: 0x168
+  __DATA_CONST.__got: 0x188
   __AUTH_CONST.__const: 0x14a8
-  __AUTH_CONST.__objc_const: 0x1078
-  __AUTH_CONST.__auth_got: 0x688
+  __AUTH_CONST.__objc_const: 0x10d8
+  __AUTH_CONST.__auth_got: 0x6c0
   __AUTH.__data: 0xa0
-  __DATA.__objc_ivar: 0x38
+  __DATA.__objc_ivar: 0x40
   __DATA.__data: 0x2a8
-  __DATA.__bss: 0x1290
+  __DATA.__bss: 0x12a0
   __DATA_DIRTY.__objc_data: 0x190
   __DATA_DIRTY.__data: 0x7c8
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 9ED0C1B0-172D-3D21-ADF4-FB60ECC93D65
-  Functions: 928
-  Symbols:   536
-  CStrings:  74
+  UUID: 51AE34E6-80F4-3BE8-B475-CC5DAE1512A7
+  Functions: 940
+  Symbols:   562
+  CStrings:  76
 
Symbols:
+ -[WiProxAdvertiserAdapter startAdvertisingWithPayload:additionalInfo:]
+ -[WiProxDeviceInfo idsDeviceID]
+ -[WiProxDeviceInfo initWithDeviceUUID:deviceAddress:idsDeviceID:observedAtAbsoluteTime:heySiriPerceptualHash:heySiriSNR:heySiriConfidence:heySiriDeviceGroup:heySiriDeviceClass:heySiriRandom:heySiriProductType:]
+ -[WiProxDeviceInfo observedAtAbsoluteTime]
+ -[WiProxDiscoveryAdapter startScanningAndAdvertisingWithPayload:]
+ GCC_except_table30
+ GCC_except_table31
+ GCC_except_table42
+ _OBJC_CLASS_$_NSNumber
+ _OBJC_CLASS_$_NSString
+ _OBJC_IVAR_$_WiProxDeviceInfo._idsDeviceID
+ _OBJC_IVAR_$_WiProxDeviceInfo._observedAtAbsoluteTime
+ _WPHeySiriKeyDeviceTime
+ _WiProxMakeHeySiriPayload
+ _WirelessProximityLibrary
+ ___65-[WiProxDiscoveryAdapter startScanningAndAdvertisingWithPayload:]_block_invoke
+ ___70-[WiProxAdvertiserAdapter startAdvertisingWithPayload:additionalInfo:]_block_invoke
+ ___getWPHeySiriNeedsIdentitySymbolLoc_block_invoke
+ ___getWPHeySiriRPIdentitySymbolLoc_block_invoke
+ ___kCFBooleanTrue
+ _getWPHeySiriAdvertisingData
+ _getWPHeySiriNeedsIdentity
+ _getWPHeySiriNeedsIdentitySymbolLoc.ptr
+ _getWPHeySiriRPIdentitySymbolLoc.ptr
+ _objc_autoreleaseReturnValue
+ _objc_opt_class
+ _objc_opt_isKindOfClass
+ _objc_release_x28
+ _objc_retainAutoreleaseReturnValue
+ _objc_retain_x21
+ _objc_retain_x24
+ _objc_retain_x27
- -[WiProxAdvertiserAdapter startAdvertisingWithPhash:snr:random:confidence:additionalInfo:]
- -[WiProxDeviceInfo initWithDeviceUUID:deviceAddress:heySiriPerceptualHash:heySiriSNR:heySiriConfidence:heySiriDeviceGroup:heySiriDeviceClass:heySiriRandom:heySiriProductType:]
- GCC_except_table27
- ___90-[WiProxAdvertiserAdapter startAdvertisingWithPhash:snr:random:confidence:additionalInfo:]_block_invoke
- _objc_retain_x25
- _objc_retain_x6
CStrings:
+ "WPHeySiriNeedsIdentity"
+ "WPHeySiriRPIdentity"
```
