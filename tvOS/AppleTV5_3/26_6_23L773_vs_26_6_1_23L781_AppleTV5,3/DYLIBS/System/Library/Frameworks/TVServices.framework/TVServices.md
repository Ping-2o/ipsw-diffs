## TVServices

> `/System/Library/Frameworks/TVServices.framework/TVServices`

```diff

-1256.60.3.0.0
-  __TEXT.__text: 0x6eb10
+1256.62.1.0.0
+  __TEXT.__text: 0x6ec74
   __TEXT.__stubs: 0xf0c
   __TEXT.__objc_methlist: 0x7d34
-  __TEXT.__const: 0x4d0
-  __TEXT.__cstring: 0x7ac7
-  __TEXT.__gcc_except_tab: 0x13d0
-  __TEXT.__oslogstring: 0x87d7
+  __TEXT.__const: 0x4d8
+  __TEXT.__cstring: 0x7ad6
+  __TEXT.__gcc_except_tab: 0x13f0
+  __TEXT.__oslogstring: 0x882f
   __TEXT.__ustring: 0xc
   __TEXT.__unwind_info: 0x2240
   __TEXT.__objc_classname: 0xf8d
-  __TEXT.__objc_methname: 0x12912
+  __TEXT.__objc_methname: 0x1291f
   __TEXT.__objc_methtype: 0x2894
   __TEXT.__objc_stubs: 0xcc40
-  __DATA_CONST.__got: 0x1370
-  __DATA_CONST.__const: 0x2a80
-  __DATA_CONST.__cfstring: 0x7b00
+  __DATA_CONST.__got: 0x1368
+  __DATA_CONST.__const: 0x2a88
+  __DATA_CONST.__cfstring: 0x7b20
   __DATA_CONST.__objc_classlist: 0x368
   __DATA_CONST.__objc_catlist: 0xc8
   __DATA_CONST.__objc_protolist: 0x120

   __DATA_CONST.__objc_selrefs: 0x4928
   __DATA_CONST.__objc_protorefs: 0x30
   __DATA_CONST.__objc_superrefs: 0x2d0
-  __DATA_CONST.__objc_intobj: 0x3a8
-  __DATA_CONST.__objc_arraydata: 0x1a8
+  __DATA_CONST.__objc_intobj: 0x3c0
+  __DATA_CONST.__objc_arraydata: 0x1b0
   __DATA_CONST.__objc_dictobj: 0x140
   __DATA_CONST.__objc_arrayobj: 0x78
   __DATA.__objc_ivar: 0x714

   - /usr/lib/libdpfu.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libutil.dylib
-  Functions: 3165
-  Symbols:   7164
-  CStrings:  5251
+  Functions: 3167
+  Symbols:   7163
+  CStrings:  5255
 
Symbols:
+ _OBJC_CLASS_$_CBDiscovery
+ _objc_msgSend$devicesWithDiscoveryFlags:error:
- _CBAdvertisementDataProximityLevelKey
- _CBCentralManagerScanOptionProximityThresholdKey
- _objc_msgSend$initWithDictionary:
CStrings:
+ "Failed to fetch connected devices: %{public}@"
+ "Getting firmware version for remote %{public}@ via CB"
+ "No connected remotes found with name: %{public}@"
+ "Prox adjusted RSSI (%4f)"
+ "Prox original RSSI (%4f)"
+ "SiriRemote2026"
+ "devicesWithDiscoveryFlags:error:"
- "Overriding prox level: %ld with: %ld because adjusted/original RSSI (%4f | %4f) > -40db"
- "Prox Adjusted RSSI: %f"
- "initWithDictionary:"
```
