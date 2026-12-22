## com.apple.driver.ApplePPMCPMS

> `com.apple.driver.ApplePPMCPMS`

```diff

-1191.0.37.0.0
+1191.80.6.0.0
   __TEXT.__const: 0x1150
-  __TEXT.__cstring: 0xf888
-  __TEXT.__os_log: 0x3e7e
-  __TEXT_EXEC.__text: 0x54698
-  __TEXT_EXEC.__auth_stubs: 0x7b0
-  __DATA.__data: 0x164
+  __TEXT.__cstring: 0xf917
+  __TEXT.__os_log: 0x404b
+  __TEXT_EXEC.__text: 0x54d70
+  __TEXT_EXEC.__auth_stubs: 0x7c0
+  __DATA.__data: 0x168
   __DATA.__common: 0x500
-  __DATA.__bss: 0x1c8
+  __DATA.__bss: 0x1c0
   __DATA_CONST.__mod_init_func: 0xe0
   __DATA_CONST.__mod_term_func: 0xb0
-  __DATA_CONST.__const: 0x5b00
+  __DATA_CONST.__const: 0x5b70
   __DATA_CONST.__kalloc_type: 0x900
   __DATA_CONST.__kalloc_var: 0x140
-  __DATA_CONST.__auth_got: 0x3d8
+  __DATA_CONST.__auth_got: 0x3e0
   __DATA_CONST.__got: 0xe0
   __DATA_CONST.__auth_ptr: 0x10
-  UUID: A23A3DEB-8EF7-3954-8BB8-193EF06E58E5
-  Functions: 2170
+  UUID: 7E517211-4E5F-3B8D-A6EA-D0D392E69C12
+  Functions: 2185
   Symbols:   0
-  CStrings:  1857
+  CStrings:  1869
 
CStrings:
+ "%s::%s:Error: calculateRCImpedance failed for DOD %d temp %d\n\n"
+ "%s::%s:PPM: readBatteryMissingFromASB: failed to find AppleSmartBatteryPack for battery index %d\n\n"
+ "%s::%s:failed to get array entry for bank %u from key kBankBatteryDataDict\n"
+ "%s::%s:failed to get array entry for bank %u from key kLPEMDict\n"
+ "%s::%s:failed to get array entry from key gPPMBatteryKey_Soc1Vcut\n"
+ "%s::%s:failed to get number from key gPPMBatteryKey_AlgoTemperature\n"
+ "%s::%s:failed to get number from key gPPMBatteryKey_Soc1Vcut\n"
+ "%s::%s:function-btm-vthr callFunction failed with error 0x%08x\n\n"
+ "12111112122212121111111111111212"
+ "12222112222222222112222222222222222222222222222222222221111222222122112"
+ "12222112222222222112222222222222222222222222222222222221111222222122112111212211122212222222211"
+ "OverrideSoc1Voltage"
+ "UseOverrideSoc1Voltage"
+ "_trailingBudgetFlushTimer"
+ "getTemperatureFromBatteryDict"
+ "kPPMOutImpdDataR4"
+ "kPPMOutImpdDataRFreq4"
+ "updatePMUVoltageThreshold"
- "%s::%s:failed to get array from key kBankBatteryDataDict\n"
- "%s::%s:failed to get array from key kLPEMDict\n"
- "1211111212221212111111111111121211"
- "1222211222222222211222222222222222222222222222222222221111222222122112"
- "1222211222222222211222222222222222222222222222222222221111222222122112111212211122212222222211"
- "kPPMOutImpdDataRFreq0"
```
