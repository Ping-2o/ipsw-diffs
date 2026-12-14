## BiometricSupport

> `/System/Library/PrivateFrameworks/BiometricSupport.framework/BiometricSupport`

```diff

-578.40.7.0.0
-  __TEXT.__text: 0x4ec20
+578.60.14.0.2
+  __TEXT.__text: 0x4ec4c
   __TEXT.__objc_methlist: 0x294c
-  __TEXT.__const: 0x1444
-  __TEXT.__cstring: 0x6fd1
-  __TEXT.__oslogstring: 0x377b
+  __TEXT.__const: 0x1454
+  __TEXT.__cstring: 0x7005
+  __TEXT.__oslogstring: 0x3780
   __TEXT.__gcc_except_tab: 0x1074
   __TEXT.__unwind_info: 0x1098
   __TEXT.__objc_stubs: 0x0

   __DATA_CONST.__objc_superrefs: 0xb8
   __DATA_CONST.__got: 0x338
   __AUTH_CONST.__const: 0x1b0
-  __AUTH_CONST.__cfstring: 0x2160
+  __AUTH_CONST.__cfstring: 0x2180
   __AUTH_CONST.__objc_const: 0x3f70
   __AUTH_CONST.__objc_intobj: 0xcd8
   __AUTH_CONST.__auth_got: 0x828
   __AUTH.__objc_data: 0xf0
   __DATA.__objc_ivar: 0x288
-  __DATA.__data: 0xc58
+  __DATA.__data: 0xc60
   __DATA.__common: 0x28
   __DATA.__bss: 0x51
   __DATA_DIRTY.__objc_data: 0x820

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
   Functions: 2028
-  Symbols:   2771
-  CStrings:  1232
+  Symbols:   2773
+  CStrings:  1233
 
Symbols:
+ ___der_key_expert_tbm_support
+ _der_key_expert_tbm_support
Functions:
~ -[BiometricKitXPCServer listener:shouldAcceptNewConnection:] : 2524 -> 2596
~ -[BiometricKitXPCServer updateExpressModeStateWithEnrollmentCount:] : 304 -> 288
~ _aks_drain_backup_keys_info : 292 -> 280
CStrings:
+ "AssertMacros: %s (value = 0x%lx), version: BiometricKit-578.60.14.0.2~103, %s file: %s, line: %d\n\n"
+ "com.apple.private.biometrickit.allow-bioconvenience"
- "AssertMacros: %s (value = 0x%lx), version: BiometricKit-578.40.7~685, %s file: %s, line: %d\n\n"
```
