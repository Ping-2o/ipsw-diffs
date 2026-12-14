## com.apple.driver.AppleH16CameraInterface

> `com.apple.driver.AppleH16CameraInterface`

```diff

-6.104.0.0.0
+6.203.1.0.0
   __TEXT.__const: 0xa1b0
-  __TEXT.__cstring: 0x19ff7
-  __TEXT.__os_log: 0x15c13
-  __TEXT_EXEC.__text: 0x9dcf8
+  __TEXT.__cstring: 0x1a07e
+  __TEXT.__os_log: 0x15cb0
+  __TEXT_EXEC.__text: 0x9df34
   __TEXT_EXEC.__auth_stubs: 0x10e0
   __DATA.__data: 0x2a8
   __DATA.__common: 0x4f0

   __DATA_CONST.__auth_ptr: 0x18
   Functions: 1822
   Symbols:   0
-  CStrings:  2399
+  CStrings:  2403
 
Functions:
~ __ZN13AppleH16CamIn21ISP_SendBuffers_gatedEP26H16ISPSendBufferArgsStructjP12IOUserClientPy : 3344 -> 3396
~ sub_fffffff008df26e8 -> __ZN13AppleH16CamIn43ISP_CompleteFirmwareWorkProcessorItem_gatedEPyPvjP4task : 2052 -> 2208
~ __ZN13AppleH16CamIn26ISP_InitialSensorDetectionEv : 12352 -> 12468
~ sub_fffffff008e1d8e8 -> sub_fffffff008e52b1c : 36 -> 24
~ __ZN23AppleH16CamInUserClient4initEP4taskP12OSDictionary : 1148 -> 1228
~ sub_fffffff008e1ee08 -> sub_fffffff008e54080 : 24 -> 204
CStrings:
+ "AppleH16CamIn:%s - numWorkItemsInProgress underflow guarded for wakePort=%p\n"
+ "AppleH16CamInUserClient:%s - Process %s (pid %d) not permitted to load setfile\n"
+ "ISP_LoadSetfile"
+ "com.apple.private.camera.isp-setfile-load"
```
