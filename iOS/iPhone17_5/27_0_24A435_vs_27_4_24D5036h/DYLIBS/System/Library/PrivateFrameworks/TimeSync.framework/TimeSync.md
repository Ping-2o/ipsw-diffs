## TimeSync

> `/System/Library/PrivateFrameworks/TimeSync.framework/TimeSync`

```diff

-1501.6.0.0.0
-  __TEXT.__text: 0x59b3c
-  __TEXT.__objc_methlist: 0x6e64
-  __TEXT.__const: 0x2b0
-  __TEXT.__oslogstring: 0x4bd7
+1530.1.0.0.0
+  __TEXT.__text: 0x5a1c4
+  __TEXT.__objc_methlist: 0x6e5c
+  __TEXT.__const: 0x2a0
+  __TEXT.__oslogstring: 0x4ca2
   __TEXT.__cstring: 0x83d8
-  __TEXT.__gcc_except_tab: 0xfc0
-  __TEXT.__unwind_info: 0x1af0
+  __TEXT.__gcc_except_tab: 0x1038
+  __TEXT.__unwind_info: 0x1b10
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1170
+  __DATA_CONST.__const: 0x11e8
   __DATA_CONST.__objc_classlist: 0x380
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0xa0

   __AUTH_CONST.__objc_const: 0xde08
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__objc_intobj: 0x30
-  __AUTH_CONST.__auth_got: 0x4e8
+  __AUTH_CONST.__auth_got: 0x4e0
   __DATA.__objc_ivar: 0x964
-  __DATA.__data: 0x788
+  __DATA.__data: 0x1
   __DATA.__bss: 0x98
   __DATA_DIRTY.__objc_data: 0x2300
+  __DATA_DIRTY.__data: 0x780
   __DATA_DIRTY.__bss: 0x130
   __DATA_DIRTY.__common: 0x4
   - /System/Library/Frameworks/Accelerate.framework/Accelerate

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 9A245028-A496-3C38-AB14-FF2E4C7D219E
-  Functions: 2925
-  Symbols:   4473
-  CStrings:  1264
+  UUID: 450CB3A3-8A5F-3C92-8B75-381269170F9C
+  Functions: 2928
+  Symbols:   4474
+  CStrings:  1268
 
Symbols:
+ -[TSDCgPTPClock portWithPortNumber:waitForRegistration:]
+ -[TSDCgPTPClock waitForRegistrationOfPortNumber:]
+ -[TSgPTPClock portWithPortNumber:waitForRegistration:]
+ -[TSgPTPClock waitForPortRegistration:]
+ -[_TSF_TSDgPTPClock portWithPortNumber:waitForRegistration:]
+ -[_TSF_TSDgPTPClock waitForRegistrationOfPortNumber:]
+ GCC_except_table47
+ GCC_except_table50
+ GCC_except_table63
+ ___block_descriptor_48_e8_32s40r_e16_v16?0"NSUUID"8ls32l8r40l8
+ ___block_descriptor_48_e8_32s40r_e20_v20?0B8"NSError"12ls32l8r40l8
+ ___block_descriptor_48_e8_32s40r_e20_v20?0S8"NSError"12ls32l8r40l8
+ ___block_descriptor_48_e8_32s40r_e20_v20?0i8"NSError"12ls32l8r40l8
+ ___block_descriptor_48_e8_32s40r_e28_v24?0"NSUUID"8"NSError"16ls32l8r40l8
+ ___block_descriptor_48_e8_32s40r_e5_v8?0lr40l8s32l8
+ ___block_descriptor_56_e8_32r40r_e20_v20?0i8"NSError"12lr32l8r40l8
+ __waitForPortServiceWithNumber
- -[TSgPTPManager dockReplayTimestamps:]
- -[TSgPTPManager startReplayTimestamps:]
- -[TSgPTPManager stopReplayTimestamps:]
- -[_TSF_TSDgPTPManager dockReplayTimestamps:]
- -[_TSF_TSDgPTPManager startReplayTimestamps:]
- -[_TSF_TSDgPTPManager stopReplayTimestamps:]
- GCC_except_table45
- GCC_except_table57
- GCC_except_table60
- GCC_except_table66
- ___32+[TSSyncEntity createWithProxy:]_block_invoke_3
- ___block_descriptor_40_e8_32r_e20_v20?0i8"NSError"12lr32l8
- ___block_descriptor_40_e8_32s_e20_v20?0S8"NSError"12ls32l8
- ___block_descriptor_40_e8_32s_e20_v20?0i8"NSError"12ls32l8
- ___block_descriptor_40_e8_32s_e28_v24?0"NSUUID"8"NSError"16ls32l8
- _objc_retain_x10
CStrings:
+ "%@: %s error during call. UUID is nil."
+ "%@: %s failed to create sync entity (registered: %d, queriedSyncState: %d)."
+ "%@: %s failed to query sync entity type."
+ "%@: Failed to create sync entity for UUID: %@\n"
```
