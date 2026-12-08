## com.apple.driver.AppleSCDriver

> `com.apple.driver.AppleSCDriver`

```diff

 40.12.0.0.0
-  __TEXT.__cstring: 0x4169
-  __TEXT.__os_log: 0x7cf9
+  __TEXT.__cstring: 0x423b
+  __TEXT.__os_log: 0x7da4
   __TEXT.__const: 0xf8
-  __TEXT_EXEC.__text: 0x22b4c
+  __TEXT_EXEC.__text: 0x22ee0
   __TEXT_EXEC.__auth_stubs: 0x6b0
   __DATA.__data: 0x22d8
   __DATA.__common: 0x210

   __DATA_CONST.__got: 0x110
   Functions: 613
   Symbols:   0
-  CStrings:  979
+  CStrings:  991
 
Functions:
~ sub_fffffe000971d98c -> _ACE_Log_Set : 44 -> 260
~ sub_fffffe000971da70 -> _ACE_Log_SetLevel : 56 -> 272
~ sub_fffffe000971dad0 -> _ACE_Log_UpdateCfg : 148 -> 344
~ sub_fffffe000971dbbc -> sub_fffffe0009718390 : 52 -> 56
~ sub_fffffe000971dbf0 -> sub_fffffe00097183c8 : 80 -> 108
~ sub_fffffe000971dc40 -> _ACE_Log_PresetCfg : 368 -> 624
CStrings:
+ "%lld %d ACE %s: %s:%d %d 0x%llx"
+ "%lld %d ACE %s: %s:%d %d 0x%llx\n"
+ "%lld %d ACE %s: %s:%d %d 0x%x"
+ "%lld %d ACE %s: %s:%d %d 0x%x\n"
+ "%lld %d ACE %s: %s:%d %lld %lld %lld\n"
+ "%lld %d ACE %s: %s:%d %lld %lld %lld\n\n"
+ "%lld %d ACE %s: log id array exceeded %d"
+ "%lld %d ACE %s: log id array exceeded %d\n"
+ "20:30:31"
+ "20:30:33"
+ "20:30:36"
+ "20:30:39"
+ "ACE_Log_PresetCfg"
+ "ACE_Log_Set"
+ "ACE_Log_SetLevel"
+ "ACE_Log_UpdateCfg"
+ "Nov 12 2026"
- "19:06:49"
- "19:06:50"
- "19:06:53"
- "19:06:56"
- "Nov 17 2026"
```
