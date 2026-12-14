## libBasebandCommandDriversMIPC.dylib

> `/usr/lib/libBasebandCommandDriversMIPC.dylib`

### Sections with Same Size but Changed Content

- `__TEXT.__cstring`

```diff

-1594.0.0.0.0
-  __TEXT.__text: 0x83f48
+1597.0.0.0.0
+  __TEXT.__text: 0x83f30
   __TEXT.__init_offsets: 0x18
   __TEXT.__const: 0xa3f0
-  __TEXT.__gcc_except_tab: 0x7598
+  __TEXT.__gcc_except_tab: 0x75a4
   __TEXT.__cstring: 0x1a63
   __TEXT.__oslogstring: 0x1f15
-  __TEXT.__unwind_info: 0x2238
+  __TEXT.__unwind_info: 0x2240
   __TEXT.__auth_stubs: 0x0
   __DATA_CONST.__const: 0x4e0
   __DATA_CONST.__objc_imageinfo: 0x8

   - /usr/lib/libTelephonyUtilDynamic.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 1497
-  Symbols:   3212
+  Functions: 1498
+  Symbols:   3216
   CStrings:  549
 
Symbols:
+ GCC_except_table102
+ GCC_except_table110
+ GCC_except_table137
+ GCC_except_table155
+ GCC_except_table164
+ GCC_except_table182
+ GCC_except_table79
+ __ZN3ctu2os11OSSharedRefI8os_log_sED2Ev
+ _os_release
+ _os_retain
- GCC_except_table118
- GCC_except_table127
- GCC_except_table172
- GCC_except_table181
- GCC_except_table80
- GCC_except_table87
Functions:
~ __ZZN8dispatch5asyncIZNK3ctu20SharedSynchronizableIN3awd16AwdCommandDriverEE15execute_wrappedIZNKS3_17MipcCommandDriver20sendAddConfigurationENSt3__110shared_ptrINS3_10AppContextEEENS3_11PayloadTypeERKNS8_6vectorIhNS8_9allocatorIhEEEENS_5blockIU13block_pointerFvbEEEE3$_0EEvOT_EUlvE_EEvP16dispatch_queue_sNS8_10unique_ptrISO_NS8_14default_deleteISO_EEEEENUlPvE_8__invokeESX_ : 2808 -> 2868
~ __ZZZNK3awd17MipcCommandDriver20sendAddConfigurationENSt3__110shared_ptrINS_10AppContextEEENS_11PayloadTypeERKNS1_6vectorIhNS1_9allocatorIhEEEEN8dispatch5blockIU13block_pointerFvbEEEENK3$_0clEvENUlvE_D1Ev : 208 -> 224
~ __ZNSt3__110unique_ptrIZZNK3awd17MipcCommandDriver20sendAddConfigurationENS_10shared_ptrINS1_10AppContextEEENS1_11PayloadTypeERKNS_6vectorIhNS_9allocatorIhEEEEN8dispatch5blockIU13block_pointerFvbEEEENK3$_0clEvEUlvE_NS_14default_deleteISJ_EEED1B9fqe220106Ev : 220 -> 68
+ __ZN3ctu2os11OSSharedRefI8os_log_sED2Ev
CStrings:
+ "AppleBasebandManager-AppleBasebandServices_Manager-1597"
- "AppleBasebandManager-AppleBasebandServices_Manager-1594"
```
