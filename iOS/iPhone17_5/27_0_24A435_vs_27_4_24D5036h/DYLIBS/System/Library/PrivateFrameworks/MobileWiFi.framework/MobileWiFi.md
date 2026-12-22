## MobileWiFi

> `/System/Library/PrivateFrameworks/MobileWiFi.framework/MobileWiFi`

```diff

-2027.32.0.0.0
-  __TEXT.__text: 0x2f9dc
+2031.5.0.0.0
+  __TEXT.__text: 0x2fa78
   __TEXT.__objc_methlist: 0x94
-  __TEXT.__cstring: 0x46cd
+  __TEXT.__cstring: 0x46d5
   __TEXT.__const: 0x710
   __TEXT.__oslogstring: 0x9cf
   __TEXT.__gcc_except_tab: 0x118

   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x768
+  __DATA_CONST.__objc_selrefs: 0x770
   __DATA_CONST.__objc_superrefs: 0x8
   __DATA_CONST.__got: 0x0
   __AUTH_CONST.__const: 0x450
   __AUTH_CONST.__cfstring: 0x5b20
   __AUTH_CONST.__objc_const: 0x160
   __AUTH_CONST.__objc_intobj: 0x6f0
-  __AUTH_CONST.__auth_got: 0x788
-  __AUTH.__objc_data: 0x28
+  __AUTH_CONST.__auth_got: 0x798
   __DATA.__objc_ivar: 0xc
   __DATA.__data: 0xf8
   __DATA.__bss: 0x70
-  __DATA_DIRTY.__objc_data: 0x28
+  __DATA_DIRTY.__objc_data: 0x50
   __DATA_DIRTY.__data: 0x80
   __DATA_DIRTY.__bss: 0x40
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 797113F8-76A1-3301-9A6A-DF159EF06910
-  Functions: 1211
-  Symbols:   1876
-  CStrings:  882
+  UUID: 98386B84-156A-3AB7-8FCC-E1B271438C22
+  Functions: 1212
+  Symbols:   1879
+  CStrings:  883
 
Symbols:
+ _WiFiNetworkHasConnectivityAssistPreference
+ _objc_retain_x23
+ _os_unfair_recursive_lock_lock
+ _strcmp
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ _WiFiManagerClientGetDevice : 124 -> 120
- _OUTLINED_FUNCTION_5
~ ___WiFiManagerClientGetOrReconnectServerPort : 1028 -> 1024
~ ___WiFiManagerClientAddDevice : 408 -> 404
~ _WiFiManagerClientCopyDevices : 312 -> 308
~ _OUTLINED_FUNCTION_5 : 20 -> 12
~ _OUTLINED_FUNCTION_5 : 16 -> 20
~ _OUTLINED_FUNCTION_5 : 20 -> 16
+ _OUTLINED_FUNCTION_5
~ ___WiFiNetworkCreateCoreWiFiNetworkProfile : 6672 -> 6684
~ ___WiFiManagerClientGetRootDevice : 224 -> 220
~ _WiFiManagerClientRemoveNetworkWithReason : 116 -> 164
~ _WiFiManagerClientCopyInterfaces : 260 -> 256
~ _WiFiManagerClientRemoveDevice : 312 -> 308
~ ___WiFiManagerClientClearDevicePorts : 256 -> 252
+ _WiFiNetworkHasConnectivityAssistPreference
~ ___WiFiNetworkCreateFromCoreWiFiNetworkProfile : 7656 -> 7716
CStrings:
+ "configd"
```
