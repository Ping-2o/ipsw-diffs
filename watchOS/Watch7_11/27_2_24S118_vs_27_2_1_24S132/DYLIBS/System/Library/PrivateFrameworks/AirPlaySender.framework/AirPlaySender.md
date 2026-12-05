## AirPlaySender

> `/System/Library/PrivateFrameworks/AirPlaySender.framework/AirPlaySender`

```diff

-1005.13.1.0.0
-  __TEXT.__text: 0x1d5da0
+1005.13.3.1.0
+  __TEXT.__text: 0x1d5dc0
   __TEXT.__objc_methlist: 0x33c
-  __TEXT.__cstring: 0x6edaa
+  __TEXT.__cstring: 0x6edbe
   __TEXT.__const: 0x5ec0
   __TEXT.__gcc_except_tab: 0x568
   __TEXT.__dlopen_cstrs: 0x21e
Functions:
~ _coreUtilsPairing_PerformSetup : 496 -> 488
~ _coreUtilsPairing_createAirPlayPairingSession : 636 -> 660
~ _OUTLINED_FUNCTION_7 : 20 -> 32
~ _OUTLINED_FUNCTION_8 : 32 -> 20
~ _coreUtilsPairing_IsPeerKnown : 236 -> 240
~ _coreUtilsPairing_PerformVerification : 3008 -> 3012
~ _coreUtilsPairing_performSetupInternal : 1468 -> 1476
CStrings:
+ "1005.13.3.1"
+ "OSStatus coreUtilsPairing_createAirPlayPairingSession(APPairingClientRef, PairingSessionType, Boolean, Boolean, Boolean, PairingSessionRef *)"
+ "OSStatus coreUtilsPairing_performSetupInternal(APPairingClientRef, const CFStringRef, APPairingType, Boolean, Boolean, Boolean, CFStringRef, CFStringRef *, CFDataRef *, CFDataRef *, CFTypeRef *, CFDictionaryRef *)"
- "1005.13.1"
- "OSStatus coreUtilsPairing_createAirPlayPairingSession(APPairingClientRef, PairingSessionType, Boolean, Boolean, PairingSessionRef *)"
- "OSStatus coreUtilsPairing_performSetupInternal(APPairingClientRef, const CFStringRef, APPairingType, Boolean, Boolean, CFStringRef, CFStringRef *, CFDataRef *, CFDataRef *, CFTypeRef *, CFDictionaryRef *)"
```
