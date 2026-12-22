## com.apple.driver.AppleOLYHAL

> `com.apple.driver.AppleOLYHAL`

```diff

-530.9.4.2.0
+538.1.0.0.0
   __TEXT.__const: 0x1f88
-  __TEXT.__cstring: 0x4ee4
-  __TEXT_EXEC.__text: 0x1e000
+  __TEXT.__cstring: 0x4f2a
+  __TEXT_EXEC.__text: 0x1e168
   __TEXT_EXEC.__auth_stubs: 0x710
   __DATA.__data: 0x18c
   __DATA.__common: 0x170

   __DATA_CONST.__kalloc_type: 0x600
   __DATA_CONST.__auth_got: 0x388
   __DATA_CONST.__got: 0xf0
-  UUID: 178636F5-838F-3213-AA91-C7B169625254
+  UUID: F51EAACA-1A9A-3A02-A849-6B9D8723F01D
   Functions: 585
   Symbols:   0
-  CStrings:  531
+  CStrings:  532
 
CStrings:
+ "%s::%s: Dext is unavailable. skip PreparePCIeError\n"
+ "%s::%s: Recovering dext crash (FLR: %u, 0x%08x, %p)\n"
+ "%s::%s: Sleeping to allow AMFM state machine to idle\n"
+ "%s::%s: allowing external full reset to proceed with missing wifi dext\n"
- "%s::%s: Dext recovery is paused. skip PreparePCIeError\n"
- "%s::%s: Recovering dext crash (FLR: %u, 0x%08x, %p\n)"
- "%s::%s: Sleeping until AMFM state machine is stuck\n"
```
