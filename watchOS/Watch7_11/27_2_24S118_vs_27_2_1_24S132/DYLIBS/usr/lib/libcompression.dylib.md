## libcompression.dylib

> `/usr/lib/libcompression.dylib`

```diff

-212.40.2.0.0
-  __TEXT.__text: 0x65204
+212.44.1.0.0
+  __TEXT.__text: 0x6524c
   __TEXT.__const: 0x76ec1
-  __TEXT.__cstring: 0x2ec
+  __TEXT.__cstring: 0x2f9
   __TEXT.__unwind_info: 0x6f8
   __TEXT.__eh_frame: 0x450
   __TEXT.__auth_stubs: 0x0

   - /usr/lib/liblzma.5.dylib
   Functions: 548
   Symbols:   720
-  CStrings:  49
+  CStrings:  50
 
Functions:
~ _ProcessCommands : 2540 -> 2616
~ _SafeProcessCommands : 2828 -> 2808
~ _lz4_encode_buffer : 468 -> 460
~ _lzfseEncodeBase : 844 -> 796
~ _SafeDecodeCommandBlockSwitch : 800 -> 812
~ _DecodeCommandBlockSwitch : 444 -> 456
~ _SafeDecodeLiteralBlockSwitch : 880 -> 892
~ _DecodeLiteralBlockSwitch : 520 -> 532
~ _SafeDecodeDistanceBlockSwitch : 824 -> 836
~ _DecodeDistanceBlockSwitch : 468 -> 480
CStrings:
+ "BLOCK_SWITCH"
```
