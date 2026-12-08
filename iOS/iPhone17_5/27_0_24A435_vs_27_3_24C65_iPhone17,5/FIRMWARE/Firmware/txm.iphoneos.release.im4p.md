## txm.iphoneos.release.im4p

> `Firmware/txm.iphoneos.release.im4p`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__auth_ptr`
- `__TEXT_BOOT_EXEC.__text`
- `__TEXT_BOOT_EXEC.__bootcode`
- `__DATA.__data`

```diff

-217.0.2.0.0
-  __TEXT.__cstring: 0x6516
+217.60.3.0.0
+  __TEXT.__cstring: 0x6626
   __TEXT.__const: 0x12338
   __TEXT.__binname: 0x40
   __TEXT.__chain_starts: 0x14
-  __DATA_CONST.__const: 0xd5a0
+  __DATA_CONST.__const: 0xd5c8
   __DATA_CONST.__auth_ptr: 0x70
-  __TEXT_EXEC.__text: 0x49a90
+  __TEXT_EXEC.__text: 0x49d98
   __TEXT_EXEC.__exc: 0x8a0
   __TEXT_BOOT_EXEC.__text: 0x4060
   __TEXT_BOOT_EXEC.__bootcode: 0x278
   __DATA.__data: 0x2d0
   __DATA.__common: 0xf80
   __DATA.__bss: 0x598
-  Functions: 1091
+  Functions: 1092
   Symbols:   1
-  CStrings:  736
+  CStrings:  742
 
CStrings:
+ "@(#)VERSION:Code Signing Monitor Image4 Module Version 7.0.0: Sat Nov 14 15:58:09 PST 2026; root:AppleImage4_txm-374~9389/libimage4_TXM/RELEASE_ARM64E"
+ "Code Signing Monitor Image4 Module Version 7.0.0: Sat Nov 14 15:58:09 PST 2026; root:AppleImage4_txm-374~9389/libimage4_TXM/RELEASE_ARM64E"
+ "developer mode enabled due to QA automation"
+ "enqa"
+ "invalid length for QA automation property: %u"
+ "system manifest is configured with QA automation"
+ "txm.iphoneos.release.TrustedExecutionMonitor_Guarded-217.60.3"
+ "unable to find /chosen/manifest-properties in device tree"
+ "unable to find QA automation property in /chosen/manifest-properties"
- "@(#)VERSION:Code Signing Monitor Image4 Module Version 7.0.0: Sat Aug  8 13:15:17 PDT 2026; root:AppleImage4_txm-374~7022/libimage4_TXM/RELEASE_ARM64E"
- "Code Signing Monitor Image4 Module Version 7.0.0: Sat Aug  8 13:15:17 PDT 2026; root:AppleImage4_txm-374~7022/libimage4_TXM/RELEASE_ARM64E"
- "txm.iphoneos.release.TrustedExecutionMonitor_Guarded-217.0.2"
```
