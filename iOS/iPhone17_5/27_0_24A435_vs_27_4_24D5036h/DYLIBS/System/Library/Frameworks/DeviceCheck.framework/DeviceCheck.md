## DeviceCheck

> `/System/Library/Frameworks/DeviceCheck.framework/DeviceCheck`

```diff

-156.0.0.0.0
-  __TEXT.__text: 0xa4a4
-  __TEXT.__objc_methlist: 0x674
+162.3.0.0.0
+  __TEXT.__text: 0xa450
+  __TEXT.__objc_methlist: 0x65c
   __TEXT.__const: 0xa8
   __TEXT.__cstring: 0x9c0
   __TEXT.__gcc_except_tab: 0x468

   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x468
+  __DATA_CONST.__objc_selrefs: 0x450
   __DATA_CONST.__objc_protorefs: 0x8
-  __DATA_CONST.__objc_superrefs: 0x18
+  __DATA_CONST.__objc_superrefs: 0x38
   __DATA_CONST.__got: 0x160
   __AUTH_CONST.__const: 0x1a0
   __AUTH_CONST.__cfstring: 0x640

   __AUTH_CONST.__objc_intobj: 0x18
   __AUTH_CONST.__auth_got: 0x290
   __DATA.__objc_ivar: 0x30
-  __DATA.__data: 0xc0
   __DATA_DIRTY.__objc_data: 0x320
+  __DATA_DIRTY.__data: 0xc0
   __DATA_DIRTY.__bss: 0xd0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 1010297B-E472-32B1-89E9-6569ECF3C0C2
-  Functions: 186
-  Symbols:   427
+  UUID: C090B7CB-DA56-3434-9431-979A83552A8F
+  Functions: 184
+  Symbols:   426
   CStrings:  129
 
Symbols:
+ -[DCAppAttestDeviceService init]
+ -[DCAppAttestService init]
+ -[DCAppAttestServicePriv init]
+ -[DCAppAttestWebAuthService init]
+ GCC_except_table11
+ GCC_except_table19
+ GCC_except_table23
+ GCC_except_table28
+ GCC_except_table3
+ GCC_except_table34
+ GCC_except_table41
- -[DCAppAttestController setLegacyUserDefaults:]
- -[DCAppAttestController setUserDefaults:]
- -[DCAppAttestDeviceService setAppAttestController:]
- -[DCAppAttestService setAppAttestController:]
- -[DCAppAttestServicePriv setAppAttestController:]
- -[DCAppAttestWebAuthService setAppAttestController:]
- GCC_except_table13
- GCC_except_table21
- GCC_except_table25
- GCC_except_table30
- GCC_except_table36
- GCC_except_table43
```
