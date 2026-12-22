## com.apple.driver.AppleT8140MCC

> `com.apple.driver.AppleT8140MCC`

```diff

-127.0.3.0.0
+127.60.2.0.1
   __TEXT.__const: 0x50
-  __TEXT.__cstring: 0x5ba5
-  __TEXT.__os_log: 0x266f
-  __TEXT_EXEC.__text: 0x16f88
+  __TEXT.__cstring: 0x5c11
+  __TEXT.__os_log: 0x26cb
+  __TEXT_EXEC.__text: 0x170ac
   __TEXT_EXEC.__auth_stubs: 0x5b0
   __DATA.__data: 0x83e8
   __DATA.__common: 0x1f0

   __DATA_CONST.__kalloc_var: 0x140
   __DATA_CONST.__auth_got: 0x2d8
   __DATA_CONST.__got: 0xc0
-  UUID: 0DF15331-E404-3E21-923E-963B3698D8A5
+  UUID: 4CE259E2-61B0-32BC-8A72-7AC6C85843DF
   Functions: 573
   Symbols:   0
-  CStrings:  926
+  CStrings:  930
 
Functions:
~ sub_fffffff00980b288 -> sub_fffffff00992b988 : 304 -> 340
~ ____ZN25AppleMemCacheControllerV230getDataCollectionMemDescriptorEv_block_invoke : 248 -> 404
~ __ZN20AppleMCCUserClientV219clientMemoryForTypeEjPjPP18IOMemoryDescriptor : 600 -> 700
CStrings:
+ "%s:%d: Failed to create mem descriptor for shared data queue\n\n"
+ "%s:%d: No data collection buffer available\n\n"
+ "Failed to create mem descriptor for shared data queue\n"
+ "No data collection buffer available\n"
```
