## MechTouchId

> `/System/Library/Frameworks/LocalAuthentication.framework/Support/MechanismPlugins/MechTouchId.bundle/MechTouchId`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_const`
- `__DATA.__objc_ivar`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-2319.0.63.0.0
-  __TEXT.__text: 0x3d18
-  __TEXT.__auth_stubs: 0x2c0
-  __TEXT.__objc_stubs: 0x1080
-  __TEXT.__objc_methlist: 0x334
-  __TEXT.__const: 0x88
-  __TEXT.__gcc_except_tab: 0xf4
-  __TEXT.__cstring: 0x127
-  __TEXT.__objc_methname: 0xfa3
-  __TEXT.__oslogstring: 0x33b
+2319.80.15.0.0
+  __TEXT.__text: 0x41a0
+  __TEXT.__auth_stubs: 0x2e0
+  __TEXT.__objc_stubs: 0x1180
+  __TEXT.__objc_methlist: 0x364
+  __TEXT.__const: 0x80
+  __TEXT.__gcc_except_tab: 0xe8
+  __TEXT.__cstring: 0x149
+  __TEXT.__objc_methname: 0x1094
+  __TEXT.__oslogstring: 0x416
   __TEXT.__objc_classname: 0x8d
   __TEXT.__objc_methtype: 0x261
-  __TEXT.__unwind_info: 0x170
-  __DATA_CONST.__const: 0x260
+  __TEXT.__unwind_info: 0x180
+  __DATA_CONST.__const: 0x2a0
   __DATA_CONST.__cfstring: 0x1c0
   __DATA_CONST.__objc_classlist: 0x8
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_superrefs: 0x8
   __DATA_CONST.__objc_intobj: 0x30
-  __DATA_CONST.__auth_got: 0x170
-  __DATA_CONST.__got: 0x1d0
+  __DATA_CONST.__auth_got: 0x180
+  __DATA_CONST.__got: 0x1e8
   __DATA.__objc_const: 0x3e0
-  __DATA.__objc_selrefs: 0x550
+  __DATA.__objc_selrefs: 0x590
   __DATA.__objc_ivar: 0x2c
   __DATA.__objc_data: 0x50
   __DATA.__data: 0x1e0

   - /System/Library/PrivateFrameworks/LocalAuthenticationCore.framework/LocalAuthenticationCore
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 123AF0B6-60C2-31BD-A4C2-0BBD98CAF6E6
-  Functions: 56
-  Symbols:   112
-  CStrings:  267
+  UUID: FAC4E703-1346-32E6-8EDC-306BFD6980DA
+  Functions: 62
+  Symbols:   117
+  CStrings:  280
 
Symbols:
+ _LACLightweightUIModeFromOptions
+ _LACLightweightUIModeNone
+ _LACPushButtonOrderFromOptions
+ _LACPushButtonOrderParallel
+ _OBJC_CLASS_$_LACDevice
CStrings:
+ "%{public}@ will arm biometry alongside the double press"
+ "%{public}@ will not arm biometry alongside the double press, biometry is %{public}s"
+ "%{public}@ will use the biometric match already present in the context"
+ "_addBiometryDatabaseHashForUser:toResult:"
+ "_allowsParallelPushButton"
+ "_cacheExistingMatchIfAvailable"
+ "_requiresFingerOffByDefault"
+ "_usesLightweightSystemApertureUI"
+ "already running"
+ "already satisfied"
+ "failed to get hash for matched user %{public}@: %{public}@"
+ "featureFlagSystemApertureTouchIDEnabled"
+ "isDynamicIslandAvailable"
+ "requirementSatisfied"
+ "updateConstraintOffset"
- "_hasDoublePressPrecondition"
- "failed to get hash for matched user %u: %{public}@"
```
