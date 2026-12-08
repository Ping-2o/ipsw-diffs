## com.apple.driver.AppleSMCWirelessCharger

> `com.apple.driver.AppleSMCWirelessCharger`

```diff

-155.2.2.0.0
+155.60.4.0.0
   __TEXT.__const: 0x8c
-  __TEXT.__cstring: 0x3838
+  __TEXT.__cstring: 0x38a0
   __TEXT.__os_log: 0x5f0
-  __TEXT_EXEC.__text: 0x115e0
+  __TEXT_EXEC.__text: 0x11758
   __TEXT_EXEC.__auth_stubs: 0x5e0
   __DATA.__data: 0xcd
   __DATA.__common: 0x90
   __DATA.__bss: 0x8c
   __DATA_CONST.__mod_init_func: 0x8
   __DATA_CONST.__mod_term_func: 0x8
-  __DATA_CONST.__const: 0x1048
+  __DATA_CONST.__const: 0x1050
   __DATA_CONST.__kalloc_type: 0xc0
   __DATA_CONST.__kalloc_var: 0x1e0
   __DATA_CONST.__auth_got: 0x2f0

   __DATA_CONST.__auth_ptr: 0x8
   Functions: 212
   Symbols:   0
-  CStrings:  469
+  CStrings:  472
 
Functions:
~ sub_fffffff009667288 -> sub_fffffff0096dfd28 : 5668 -> 5804
~ sub_fffffff00966a670 -> sub_fffffff0096e3198 : 1960 -> 1996
~ sub_fffffff009677210 -> sub_fffffff0096efd5c : 2136 -> 2336
~ sub_fffffff009677a68 -> sub_fffffff0096f067c : 112 -> 116
CStrings:
+ "%s: FOD already passed\n"
+ "%s: Failed to set WAEQ to %d (ret=%d)\n"
+ "chg-disable-inductive-fw-reload-on-crash"
```
