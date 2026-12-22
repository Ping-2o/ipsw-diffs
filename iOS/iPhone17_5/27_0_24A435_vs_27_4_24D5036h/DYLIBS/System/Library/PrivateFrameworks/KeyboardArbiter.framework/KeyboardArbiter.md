## KeyboardArbiter

> `/System/Library/PrivateFrameworks/KeyboardArbiter.framework/KeyboardArbiter`

```diff

-9127.0.84.1.116
-  __TEXT.__text: 0x1f8e4
-  __TEXT.__objc_methlist: 0x1944
+9127.3.1.101.0
+  __TEXT.__text: 0x1fa84
+  __TEXT.__objc_methlist: 0x19b0
   __TEXT.__const: 0x110
-  __TEXT.__cstring: 0x19bf
-  __TEXT.__oslogstring: 0x2404
+  __TEXT.__cstring: 0x1b16
+  __TEXT.__oslogstring: 0x2455
   __TEXT.__gcc_except_tab: 0x994
-  __TEXT.__unwind_info: 0x708
+  __TEXT.__unwind_info: 0x728
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x978
-  __DATA_CONST.__objc_classlist: 0xc8
+  __DATA_CONST.__const: 0x9a0
+  __DATA_CONST.__objc_classlist: 0xd0
   __DATA_CONST.__objc_protolist: 0xa8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1278
+  __DATA_CONST.__objc_selrefs: 0x1290
   __DATA_CONST.__objc_protorefs: 0x30
-  __DATA_CONST.__objc_superrefs: 0x90
+  __DATA_CONST.__objc_superrefs: 0x98
   __DATA_CONST.__objc_arraydata: 0x80
-  __DATA_CONST.__got: 0x2e8
-  __AUTH_CONST.__const: 0x2a0
+  __DATA_CONST.__got: 0x2e0
+  __AUTH_CONST.__const: 0x2c0
   __AUTH_CONST.__cfstring: 0xe40
-  __AUTH_CONST.__objc_const: 0x2bb8
+  __AUTH_CONST.__objc_const: 0x2d18
   __AUTH_CONST.__objc_intobj: 0x60
   __AUTH_CONST.__objc_dictobj: 0x78
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0xf0
-  __DATA.__objc_ivar: 0x1cc
+  __AUTH.__objc_data: 0x140
+  __DATA.__objc_ivar: 0x1dc
   __DATA.__data: 0x7e0
   __DATA.__bss: 0x38
   __DATA_DIRTY.__objc_data: 0x6e0

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: CCDCE730-D1AE-33FD-BD63-0666B3512AB9
-  Functions: 486
-  Symbols:   1198
-  CStrings:  349
+  UUID: 1F1A9154-E1BD-3B90-BC60-D5287A223287
+  Functions: 496
+  Symbols:   1218
+  CStrings:  355
 
Symbols:
+ -[_UIKeyboardArbiterCachedWindowContext .cxx_destruct]
+ -[_UIKeyboardArbiterCachedWindowContext contextID]
+ -[_UIKeyboardArbiterCachedWindowContext focusContext]
+ -[_UIKeyboardArbiterCachedWindowContext initWithContextID:focusContext:level:]
+ -[_UIKeyboardArbiterCachedWindowContext level]
+ -[_UIKeyboardArbiterClientHandle releaseProcessAssertionWithQueue:]
+ -[_UIKeyboardArbiterClientHandle requestDismissalOfFocusedKeyboard]
+ GCC_except_table133
+ GCC_except_table139
+ GCC_except_table175
+ GCC_except_table181
+ GCC_except_table200
+ GCC_except_table201
+ GCC_except_table97
+ _OBJC_CLASS_$__UIKeyboardArbiterCachedWindowContext
+ _OBJC_IVAR_$__UIKeyboardArbiterCachedWindowContext._contextID
+ _OBJC_IVAR_$__UIKeyboardArbiterCachedWindowContext._focusContext
+ _OBJC_IVAR_$__UIKeyboardArbiterCachedWindowContext._level
+ _OBJC_IVAR_$__UIKeyboardArbiterClientHandle._remoteKeepAliveLingerGeneration
+ _OBJC_METACLASS_$__UIKeyboardArbiterCachedWindowContext
+ __OBJC_$_INSTANCE_METHODS__UIKeyboardArbiterCachedWindowContext
+ __OBJC_$_INSTANCE_VARIABLES__UIKeyboardArbiterCachedWindowContext
+ __OBJC_$_PROP_LIST__UIKeyboardArbiterCachedWindowContext
+ __OBJC_CLASS_RO_$__UIKeyboardArbiterCachedWindowContext
+ __OBJC_METACLASS_RO_$__UIKeyboardArbiterCachedWindowContext
+ ___58-[_UIKeyboardArbiter processWithPID:foreground:suspended:]_block_invoke_3
+ ___58-[_UIKeyboardArbiter processWithPID:foreground:suspended:]_block_invoke_4
+ ___67-[_UIKeyboardArbiterClientHandle releaseProcessAssertionWithQueue:]_block_invoke
+ ___67-[_UIKeyboardArbiterClientHandle requestDismissalOfFocusedKeyboard]_block_invoke
+ ___block_descriptor_48_e8_32s_e5_v8?0ls32l8
+ ___block_descriptor_52_e8_32s_e17_v16?0"NSError"8ls32l8
+ _kCBTelemetryTriggers_block_invoke.__s_category
- -[_UIKeyboardArbiterClientHandle releaseProcessAssertion]
- GCC_except_table131
- GCC_except_table137
- GCC_except_table173
- GCC_except_table177
- GCC_except_table198
- GCC_except_table199
- GCC_except_table95
- _OBJC_CLASS_$_NSNull
- ___block_descriptor_48_e8_32s_e17_v16?0"NSError"8ls32l8
- _kCoreBrightnessDisplayInfoDisplayBuiltIn_block_invoke.__s_category
- _objc_retain_x26
CStrings:
+ "%s  [%@] released process assertion (count=%lu)"
+ "%s  [%@] requested process assertion (count=%lu)"
+ "%s  runOperations: %s for %@"
+ "-[_UIKeyboardArbiter processWithPID:foreground:suspended:]_block_invoke_2"
+ "-[_UIKeyboardArbiter runOperations:onHandler:fromFunction:]"
+ "-[_UIKeyboardArbiterClientHandle releaseProcessAssertionWithQueue:]"
+ "-[_UIKeyboardArbiterClientHandle requestDismissalOfFocusedKeyboard]"
+ "-[_UIKeyboardArbiterClientHandle takeProcessAssertionOnRemoteWithQueue:]"
+ "Activating client handle: %{public}@(%d) lockState:%d focusContext:%@, sceneLayer:%@"
+ "RX %{public}@(%d) requestDismissalOfFocusedKeyboard"
+ "runOperations: %s Failed to access %@(%d) remote service: %@"
- "Activating client handle: %{public}@(%d) focusContext:%@, sceneLayer:%@"
- "[%@] released process assertion (count=%lu)"
- "[%@] requested process assertion (count=%lu)"
- "runOperations: %s Failed to access %@ remote service: %@"
- "runOperations: %s for %@"
```
