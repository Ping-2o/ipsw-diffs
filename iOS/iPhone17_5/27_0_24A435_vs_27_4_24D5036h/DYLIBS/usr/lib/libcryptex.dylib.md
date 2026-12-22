## libcryptex.dylib

> `/usr/lib/libcryptex.dylib`

```diff

-761.2.1.0.0
-  __TEXT.__text: 0x25c70
-  __TEXT.__objc_methlist: 0x4b0
+761.80.8.0.0
+  __TEXT.__text: 0x25dd4
+  __TEXT.__objc_methlist: 0x480
   __TEXT.__const: 0x828
   __TEXT.__gcc_except_tab: 0xcd4
-  __TEXT.__cstring: 0x1ff6
-  __TEXT.__oslogstring: 0x425a
+  __TEXT.__cstring: 0x1ff9
+  __TEXT.__oslogstring: 0x42c7
   __TEXT.__unwind_info: 0x600
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_classlist: 0x78
   __DATA_CONST.__objc_nlclslist: 0x30
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2e0
+  __DATA_CONST.__objc_selrefs: 0x2c0
   __DATA_CONST.__objc_superrefs: 0x78
-  __DATA_CONST.__got: 0x1e0
+  __DATA_CONST.__got: 0x1e8
   __AUTH_CONST.__const: 0x160
   __AUTH_CONST.__cfstring: 0x1a0
-  __AUTH_CONST.__objc_const: 0xe78
+  __AUTH_CONST.__objc_const: 0xe18
   __AUTH_CONST.__objc_intobj: 0x78
-  __AUTH_CONST.__auth_got: 0xa28
+  __AUTH_CONST.__auth_got: 0xa30
   __AUTH.__objc_data: 0x280
-  __DATA.__objc_ivar: 0x74
+  __DATA.__objc_ivar: 0x6c
   __DATA.__data: 0x30
   __DATA.__bss: 0x60
   __DATA_DIRTY.__objc_data: 0x230

   - /usr/lib/libcryptex_interface.dylib
   - /usr/lib/libimage4.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 3901027B-2A4A-3F7D-92E6-2A7CB7C2C18D
-  Functions: 512
-  Symbols:   1006
-  CStrings:  663
+  UUID: D5334200-44B0-3931-AC3D-DA5020CAE56A
+  Functions: 514
+  Symbols:   1003
+  CStrings:  666
 
Symbols:
+ __cryptex_msm_copy_list_lossy
+ __os_log_debug_impl
+ __xpc_error_connection_invalid
- -[Collation client_con]
- -[Collation endpoint]
- -[Collation setClient_con:]
- -[Collation setEndpoint:]
- _OBJC_IVAR_$_Collation._client_con
- _OBJC_IVAR_$_Collation._endpoint
CStrings:
+ "761.80.8"
+ "@(#)VERSION:Darwin Cryptex Interface Version 2.0.0: Wed Dec  2 03:38:05 PST 2026; root:libcryptex-761.80.8~45/libcryptex/RELEASE_ARM64E"
+ "Client connection invalidated"
+ "Collation request failed for user %u: %s"
+ "Darwin Cryptex Interface Version 2.0.0: Wed Dec  2 03:38:05 PST 2026; root:libcryptex-761.80.8~45/libcryptex/RELEASE_ARM64E"
+ "No collation in reply for user %u: %@"
+ "No endpoint for user %u"
- "761.2.1"
- "@(#)VERSION:Darwin Cryptex Interface Version 2.0.0: Sat Aug  8 15:42:38 PDT 2026; root:libcryptex-761.2.1~13/libcryptex/RELEASE_ARM64E"
- "Darwin Cryptex Interface Version 2.0.0: Sat Aug  8 15:42:38 PDT 2026; root:libcryptex-761.2.1~13/libcryptex/RELEASE_ARM64E"
- "No endpoint for user %d"
```
