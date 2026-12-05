## RealitySystemSupport

> `/System/Library/PrivateFrameworks/RealitySystemSupport.framework/RealitySystemSupport`

```diff

-448.60.1.0.0
-  __TEXT.__text: 0x212398
+448.67.1.0.0
+  __TEXT.__text: 0x2125e8
   __TEXT.__objc_methlist: 0x389c
   __TEXT.__const: 0xeb98
   __TEXT.__gcc_except_tab: 0x23910
-  __TEXT.__cstring: 0xe9f5
+  __TEXT.__cstring: 0xe9f6
   __TEXT.__oslogstring: 0x15c89
   __TEXT.__dlopen_cstrs: 0x223
   __TEXT.__ustring: 0x36e
-  __TEXT.__unwind_info: 0xe808
+  __TEXT.__unwind_info: 0xe810
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__got: 0x660
   __AUTH_CONST.__const: 0xba80
   __AUTH_CONST.__cfstring: 0x4260
-  __AUTH_CONST.__objc_const: 0xfa30
+  __AUTH_CONST.__objc_const: 0xfa90
   __AUTH_CONST.__weak_auth_got: 0x18
   __AUTH_CONST.__objc_doubleobj: 0x20
   __AUTH_CONST.__objc_arrayobj: 0x48

   __AUTH.__objc_data: 0x1f40
   __AUTH.__thread_vars: 0x30
   __AUTH.__thread_bss: 0x10
-  __DATA.__objc_ivar: 0xb74
+  __DATA.__objc_ivar: 0xb80
   __DATA.__data: 0x1ea8
   __DATA.__bss: 0xb80
   __DATA.__common: 0x18

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 11798
-  Symbols:   18377
+  Functions: 11801
+  Symbols:   18382
   CStrings:  3547
 
Symbols:
+ -[RCPBillboardEffectApplicator _updateCameraFollowingWithRotation:time:]
+ _OBJC_IVAR_$_RCPBillboardEffectApplicator._isFollowingCamera
+ _OBJC_IVAR_$_RCPBillboardEffectApplicator._settleRotation
+ _OBJC_IVAR_$_RCPBillboardEffectApplicator._settleStartTime
+ __ZL25RCPRotation3DAngleBetween12SPRotation3DS_
Functions:
~ -[RCPBillboardEffectApplicator initWithEffect:] : 256 -> 272
~ -[RCPBillboardEffectApplicator _updateModelValueWithContext:] : 764 -> 808
~ -[RCPBillboardEffectApplicator cameraPositionUpdateOperation] : 252 -> 260
+ __ZL25RCPRotation3DAngleBetween12SPRotation3DS_
+ _OUTLINED_FUNCTION_1
+ -[RCPBillboardEffectApplicator _updateCameraFollowingWithRotation:time:]
CStrings:
+ "\xf0\xf01"
- "\xf0\xc1"
```
