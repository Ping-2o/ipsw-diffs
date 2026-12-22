## com.apple.driver.AppleSPURose

> `com.apple.driver.AppleSPURose`

```diff

-1087.0.5.0.0
+1087.60.3.0.0
   __TEXT.__const: 0x30
-  __TEXT.__cstring: 0x23e8
-  __TEXT.__os_log: 0x1d58
-  __TEXT_EXEC.__text: 0x18050
+  __TEXT.__cstring: 0x2598
+  __TEXT.__os_log: 0x1dfa
+  __TEXT_EXEC.__text: 0x18440
   __TEXT_EXEC.__auth_stubs: 0x500
   __DATA.__data: 0x248
   __DATA.__common: 0x268
   __DATA.__bss: 0x2
   __DATA_CONST.__mod_init_func: 0x78
   __DATA_CONST.__mod_term_func: 0x78
-  __DATA_CONST.__const: 0x3300
+  __DATA_CONST.__const: 0x3308
   __DATA_CONST.__kalloc_type: 0x3c0
   __DATA_CONST.__auth_got: 0x280
   __DATA_CONST.__got: 0xd0
-  UUID: 2BB001FB-1731-3420-B133-DF900B1CD3C7
-  Functions: 670
+  UUID: D5D43BC3-4C9C-3E2E-AB2D-5A17BBE4AD29
+  Functions: 678
   Symbols:   0
-  CStrings:  378
+  CStrings:  386
 
CStrings:
+ "arguments->structureOutputDescriptorSize >= sizeof(RTKitCrashlogInfo)"
+ "arguments->structureOutputDescriptorSize >= sizeof(RoseCoredumpDescriptor)"
+ "arguments->structureOutputSize >= sizeof(RTKitCrashlogInfo)"
+ "arguments->structureOutputSize >= sizeof(RoseCoredumpDescriptor)"
+ "payload != nullptr"
+ "size >= (hdrSize + sizeof(RoseRxPacketHeader))"
+ "size >= sizeof(RTKitOSRxPacketHeader)"
+ "size >= sizeof(RoseErrorReportHeader)"
+ "size >= sizeof(RoseRxPacketHeader)"
- "hdr != nullptr"
```
