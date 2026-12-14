## com.apple.driver.AppleOLYHAL

> `com.apple.driver.AppleOLYHAL`

```diff

-536.5.0.0.0
+538.1.0.0.0
   __TEXT.__const: 0x1f88
-  __TEXT.__cstring: 0x4f28
-  __TEXT_EXEC.__text: 0x1e044
+  __TEXT.__cstring: 0x4f2a
+  __TEXT_EXEC.__text: 0x1e174
   __TEXT_EXEC.__auth_stubs: 0x710
   __DATA.__data: 0x18c
   __DATA.__common: 0x170
Functions:
~ __ZN32AppleOLYHALPortInterfacePCIeAMFM22resetPortActionHandlerEv : 1648 -> 1632
~ __ZN32AppleOLYHALPortInterfacePCIeAMFM11enableGatedEb39AppleOLYHALPortInterfacePowerActionType : 2204 -> 2340
~ __ZN32AppleOLYHALPortInterfacePCIeAMFM23processAMFMMessageGatedEjPvm : 6572 -> 6688
~ ____ZN32AppleOLYHALPortInterfacePCIeAMFM16requestChipResetEb_block_invoke.cold.1 : 672 -> 740
CStrings:
+ "%s::%s: Sleeping to allow AMFM state machine to idle\n"
- "%s::%s: Sleeping until AMFM state machine is stuck\n"
```
