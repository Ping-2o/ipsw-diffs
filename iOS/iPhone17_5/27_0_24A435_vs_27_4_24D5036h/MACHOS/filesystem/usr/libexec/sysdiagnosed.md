## sysdiagnosed

> `/usr/libexec/sysdiagnosed`

### Sections with Same Size but Changed Content

- `__TEXT.__gcc_except_tab`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-1598.0.6.0.0
-  __TEXT.__text: 0x6132c
+1598.80.2.0.0
+  __TEXT.__text: 0x61798
   __TEXT.__auth_stubs: 0x1700
-  __TEXT.__objc_stubs: 0x9400
-  __TEXT.__objc_methlist: 0x3f6c
-  __TEXT.__const: 0x1cc
-  __TEXT.__cstring: 0x10cc9
+  __TEXT.__objc_stubs: 0x9440
+  __TEXT.__objc_methlist: 0x3f74
+  __TEXT.__const: 0x1d4
+  __TEXT.__cstring: 0x10dcc
   __TEXT.__objc_classname: 0x38b
   __TEXT.__objc_methtype: 0x183c
   __TEXT.__gcc_except_tab: 0xda8
-  __TEXT.__objc_methname: 0xa78d
-  __TEXT.__oslogstring: 0x8111
+  __TEXT.__objc_methname: 0xa7d1
+  __TEXT.__oslogstring: 0x8177
   __TEXT.__ustring: 0x4e8
-  __TEXT.__unwind_info: 0x1198
-  __DATA_CONST.__const: 0x13c0
-  __DATA_CONST.__cfstring: 0x11720
+  __TEXT.__unwind_info: 0x11a8
+  __DATA_CONST.__const: 0x13e0
+  __DATA_CONST.__cfstring: 0x118e0
   __DATA_CONST.__objc_classlist: 0x130
   __DATA_CONST.__objc_protolist: 0x48
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x90
-  __DATA_CONST.__objc_arraydata: 0xec0
+  __DATA_CONST.__objc_arraydata: 0xed0
   __DATA_CONST.__objc_arrayobj: 0x1428
   __DATA_CONST.__objc_intobj: 0x300
   __DATA_CONST.__objc_floatobj: 0x10
   __DATA_CONST.__auth_got: 0xb90
-  __DATA_CONST.__got: 0x470
+  __DATA_CONST.__got: 0x468
   __DATA_CONST.__auth_ptr: 0x60
   __DATA.__objc_const: 0x53b8
-  __DATA.__objc_selrefs: 0x2a00
+  __DATA.__objc_selrefs: 0x2a10
   __DATA.__objc_ivar: 0x478
   __DATA.__objc_data: 0xbe0
   __DATA.__data: 0x3a0
-  __DATA.__bss: 0x280
+  __DATA.__bss: 0x290
   - /AppleInternal/Library/Frameworks/TapToRadarKit.framework/TapToRadarKit
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsysdiagnose.dylib
   - /usr/lib/libtailspin.dylib
-  UUID: C723E5B8-7143-35ED-B666-621F5A54D5B6
-  Functions: 1775
+  UUID: 9B60AA30-DB52-3954-AC7A-55ED933C6976
+  Functions: 1780
   Symbols:   505
-  CStrings:  4866
+  CStrings:  4884
 
CStrings:
+ "--output"
+ "/.nofollow"
+ "/.nofollow/"
+ "/.resolve/"
+ "/private/var/db/com.apple.countryd/countryCodeCache.plist"
+ "/private/var/mobile/Library/SecureElementService/Ledger"
+ "/usr/bin/triagectl"
+ "Allowing remote invocation because on apple packet bridge"
+ "Country"
+ "DeviceConfiguration"
+ "Got result %d for apple packet bridge check"
+ "IsComputePacketBridge"
+ "RegionalSafetyAnalysisAssetVersion"
+ "TASK_TYPE_DEVICE_CONFIGURATION"
+ "_copySecureElementServiceLogsContainer"
+ "defaultContactlessApp.log"
+ "endpoint.log"
+ "logs/Country"
+ "logs/DeviceConfiguration"
+ "logs/RegionalSafetyAnalysis"
+ "rangeOfString:options:range:"
- "/private/var/mobile/Library/SecureElementService/Ledger/endpoint.log"
- "/private/var/mobile/tmp/com.apple.audiomxd/"
- "/usr/local/bin/triagectl"
```
