## libKTLDynamic.dylib

> `/usr/lib/libKTLDynamic.dylib`

```diff

-1585.0.0.0.0
-  __TEXT.__text: 0x263f8
+1598.0.0.0.0
+  __TEXT.__text: 0x264d0
   __TEXT.__init_offsets: 0x4
   __TEXT.__const: 0x158
   __TEXT.__gcc_except_tab: 0x1a18
-  __TEXT.__cstring: 0x37b0
+  __TEXT.__cstring: 0x3759
   __TEXT.__oslogstring: 0x41
   __TEXT.__unwind_info: 0xc28
   __TEXT.__auth_stubs: 0x0

   - /usr/lib/libTelephonyCapabilities.dylib
   - /usr/lib/libTelephonyUtilDynamic.dylib
   - /usr/lib/libc++.1.dylib
-  UUID: 4F1AE43A-4FBA-3707-AA95-D77E6B443406
+  UUID: C8EA8109-84B8-3E6A-BB8B-F4C12B5305F3
   Functions: 440
   Symbols:   944
-  CStrings:  437
+  CStrings:  439
 
Functions:
~ __ZN3ktl16KTLReceivePacket24fetchARIMsgFromTransportEP10KTLOptions : 1228 -> 1272
~ __ZL22sFetchMessageRemainderP10KTLOptionsPN3ktl16KTLReceivePacketEj : 464 -> 552
~ __ZN3ktl16KTLReceivePacket6appendEjPh : 76 -> 160
CStrings:
+ "/^sdk/usr/local/include/ARI/ari_sdk_msg.h"
+ "Cannot append bytes. offset (%ld) + bufSize (%u) + appendSize (%u) > storageSize (%u)\n"
+ "append"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/local/include/ARI/ari_sdk_msg.h"
```
