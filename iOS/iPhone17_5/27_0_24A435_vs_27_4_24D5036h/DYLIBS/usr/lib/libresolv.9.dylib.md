## libresolv.9.dylib

> `/usr/lib/libresolv.9.dylib`

```diff

-96.0.0.0.0
-  __TEXT.__text: 0x18ab0
+101.80.2.0.0
+  __TEXT.__text: 0x18ae0
   __TEXT.__const: 0x3fa
-  __TEXT.__cstring: 0x21c7
+  __TEXT.__cstring: 0x21fd
   __TEXT.__unwind_info: 0x328
   __TEXT.__auth_stubs: 0x0
   __DATA_CONST.__const: 0xac8
   __DATA_CONST.__got: 0x0
   __AUTH_CONST.__auth_got: 0x410
-  __DATA.__data: 0x1d4
+  __DATA.__data: 0x14c
   __DATA.__bss: 0x9c0
   __DATA.__common: 0x500
-  __DATA_DIRTY.__data: 0x14
+  __DATA_DIRTY.__data: 0xa0
   __DATA_DIRTY.__bss: 0x10
   - /usr/lib/libSystem.B.dylib
-  UUID: 9076D621-D03F-3AE5-ADA4-EA8368228B8F
-  Functions: 244
+  UUID: E8CAC833-9F8B-3F37-9F0A-2F52DB05550A
+  Functions: 245
   Symbols:   423
-  CStrings:  602
+  CStrings:  605
 
Functions:
~ _res_build : 1648 -> 1628
~ _res_9_ns_name_unpack2 : 416 -> 440
CStrings:
+ "consumed < sizeof(res->defdname)"
+ "res_build"
+ "res_init.c"
```
