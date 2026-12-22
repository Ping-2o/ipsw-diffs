## DeviceIdentity

> `/System/Library/PrivateFrameworks/DeviceIdentity.framework/DeviceIdentity`

```diff

-1145.0.1.0.1
-  __TEXT.__text: 0x1d9f0
-  __TEXT.__objc_methlist: 0x504
-  __TEXT.__cstring: 0x42a1
+1145.60.6.0.1
+  __TEXT.__text: 0x1da78
+  __TEXT.__objc_methlist: 0x514
+  __TEXT.__cstring: 0x42de
   __TEXT.__gcc_except_tab: 0xaa0
   __TEXT.__const: 0x1054a
   __TEXT.__ustring: 0x4

   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x6b0
+  __DATA_CONST.__objc_selrefs: 0x6b8
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x8
-  __DATA_CONST.__objc_arraydata: 0x5f8
+  __DATA_CONST.__objc_arraydata: 0x608
   __DATA_CONST.__got: 0x248
   __AUTH_CONST.__const: 0x100
-  __AUTH_CONST.__cfstring: 0x4860
-  __AUTH_CONST.__objc_const: 0x7b0
+  __AUTH_CONST.__cfstring: 0x48c0
+  __AUTH_CONST.__objc_const: 0x7e0
   __AUTH_CONST.__objc_arrayobj: 0x90
   __AUTH_CONST.__objc_intobj: 0x1f8
-  __AUTH_CONST.__auth_got: 0x4a0
-  __DATA.__objc_ivar: 0x54
-  __DATA.__data: 0xd4
+  __AUTH_CONST.__auth_got: 0x4a8
+  __DATA.__objc_ivar: 0x58
+  __DATA.__data: 0x4
   __DATA.__bss: 0x90
   __DATA_DIRTY.__objc_data: 0xa0
-  __DATA_DIRTY.__data: 0x20
+  __DATA_DIRTY.__data: 0xf0
   __DATA_DIRTY.__bss: 0x58
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CryptoTokenKit.framework/CryptoTokenKit

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 59CBE2C1-6A68-35EC-886C-04F799EB2601
-  Functions: 288
-  Symbols:   1010
-  CStrings:  696
+  UUID: 0BC7DB41-CBEF-34D4-A7EF-1F58BA444594
+  Functions: 289
+  Symbols:   1013
+  CStrings:  699
 
Symbols:
+ -[DeviceTypeDeviceIdentity is_home_accessory]
+ _OBJC_IVAR_$_DeviceTypeDeviceIdentity._is_home_accessory
+ _memcpy
Functions:
~ _X509ExtensionParseBasicConstraints : 208 -> 212
~ -[DeviceTypeDeviceIdentity init] : 1956 -> 1976
+ -[DeviceTypeDeviceIdentity ucrt_enforced]
~ _CTEvaluateBAASystemTestRoot : 156 -> 168
~ _CTEvaluateBAAUserTestRoot : 156 -> 168
~ _CTEvaluateCertsForPolicy : 732 -> 788
~ _X509ChainBuildPathPartial : 488 -> 500
~ _X509ChainCheckPathWithOptions : 1584 -> 1596
CStrings:
+ "ACCHWComponentAuthService"
+ "HomeAccessory"
+ "diagnosticscheckupd"
+ "iOS Device Activator (MobileActivation-1145.60.6.0.1)"
- "iOS Device Activator (MobileActivation-1145.0.1.0.1)"
```
