## libcommonCrypto.dylib

> `/usr/lib/system/libcommonCrypto.dylib`

```diff

-600041.0.0.0.0
-  __TEXT.__text: 0xb434
+600041.60.3.0.0
+  __TEXT.__text: 0xb518
   __TEXT.__cstring: 0x2fc
   __TEXT.__const: 0x24c
   __TEXT.__oslogstring: 0x19

   - /usr/lib/system/libsystem_malloc.dylib
   - /usr/lib/system/libsystem_platform.dylib
   - /usr/lib/system/libsystem_trace.dylib
-  UUID: 72C44002-5BB2-380B-88D0-8C2E5D79E68E
-  Functions: 357
+  UUID: 42BB1451-8BE0-33FD-BF9D-6BA81DA4DB48
+  Functions: 358
   Symbols:   699
   CStrings:  52
 
Functions:
~ _CCCryptorUpdate : 816 -> 824
~ _CCECCryptorImportKey : 384 -> 372
~ _CCCryptorAddParameter : 452 -> 480
~ _CCCryptorGetParameter : 132 -> 148
~ _CCECCryptorExportKey : 256 -> 276
~ _CCECCryptorSignHash : 128 -> 140
~ _CCECCryptorComputeSharedSecret : 120 -> 140
~ _CCECCryptorTwinDiversifyKey : 272 -> 288
~ _CCECCryptorH2C : 192 -> 200
~ _CCECCryptorBlind : 108 -> 116
~ _CCECCryptorUnblind : 108 -> 116
~ _CCRSACryptorDecrypt : 208 -> 220
~ _CCRSACryptorSign : 216 -> 228
~ _CCECCryptorGetPublicKeyFromPrivateKey : 132 -> 148
+ _CCECCryptorImportKey.cold.1
```
