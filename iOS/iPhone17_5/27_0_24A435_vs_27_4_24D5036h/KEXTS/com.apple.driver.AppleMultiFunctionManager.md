## com.apple.driver.AppleMultiFunctionManager

> `com.apple.driver.AppleMultiFunctionManager`

```diff

-77.0.0.0.0
+80.0.0.0.0
   __TEXT.__const: 0x19
-  __TEXT.__cstring: 0x25e9
-  __TEXT_EXEC.__text: 0xafe0
+  __TEXT.__cstring: 0x26c8
+  __TEXT_EXEC.__text: 0xb118
   __TEXT_EXEC.__auth_stubs: 0x530
   __DATA.__data: 0x1d8
   __DATA.__common: 0x108

   __DATA_CONST.__kalloc_type: 0x300
   __DATA_CONST.__auth_got: 0x298
   __DATA_CONST.__got: 0xc8
-  UUID: 9B37F5ED-D142-3EA3-B981-AE6C9998F952
-  Functions: 266
+  UUID: C3156BAB-6375-340D-BB8F-DBA2BA8CD80F
+  Functions: 267
   Symbols:   0
-  CStrings:  350
+  CStrings:  354
 
Functions:
~ __ZN25AppleMultiFunctionManager18setPowerStateGatedEmP9IOService : 1956 -> 2048
~ __ZN25AppleMultiFunctionManager13functionResetEPv : 756 -> 788
~ __ZN25AppleMultiFunctionManager9chipResetEbb : 1176 -> 1248
~ __ZN25AppleMultiFunctionManager10portEnableEbb : 756 -> 780
~ __ZN25AppleMultiFunctionManager15pciErrorHandlerE25AMFMPCIEErrorHandlerEventP6OSData : 836 -> 880
- sub_fffffff00922ba68
+ sub_fffffff009343660
CStrings:
+ "\"!fDriverState.fields.fCompletionTimeoutInProgress\" @%s:%d"
+ "\"!fDriverState.fields.fLinkDownInProgress\" @%s:%d"
+ "\"WiFi/BT PCIe hardware completion timeout (%u)\" @%s:%d"
+ "%s:Driver state disallows port on at wakeup (0x%08x)\n"
+ "%s:Driver state disallows port on during FCR (0x%08x)\n"
- "\"WiFi/BT PCIe hardware completion timeout\" @%s:%d"
```
