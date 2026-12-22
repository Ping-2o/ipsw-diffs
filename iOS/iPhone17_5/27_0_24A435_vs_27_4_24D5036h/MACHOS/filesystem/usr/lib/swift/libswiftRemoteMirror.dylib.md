## libswiftRemoteMirror.dylib

> `/usr/lib/swift/libswiftRemoteMirror.dylib`

### Sections with Same Size but Changed Content

- `__TEXT.__init_offsets`
- `__DATA_CONST.__const`
- `__AUTH_CONST.__const`

```diff

-6.4.0.31.5
-  __TEXT.__text: 0xdccf0
+6.4.4.3.15
+  __TEXT.__text: 0xdd070
   __TEXT.__init_offsets: 0x4
-  __TEXT.__cstring: 0x7148
-  __TEXT.__const: 0x7f8
-  __TEXT.__unwind_info: 0x1518
+  __TEXT.__cstring: 0x717f
+  __TEXT.__const: 0x808
+  __TEXT.__unwind_info: 0x1520
   __TEXT.__auth_stubs: 0x490
   __DATA_CONST.__const: 0xe68
   __DATA_CONST.__weak_got: 0x8

   __DATA.__common: 0x10
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
-  UUID: 633F6527-C1AD-32E2-8412-D4881040DB09
-  Functions: 2093
-  Symbols:   2528
-  CStrings:  1644
+  UUID: B0E6BE38-D603-351E-BAEC-3D11301419FC
+  Functions: 2097
+  Symbols:   2532
+  CStrings:  1645
 
Symbols:
+ __ZN20DemanglingForTypeRef25visitPackExpansionTypeRefEPKN5swift10reflection20PackExpansionTypeRefE
+ __ZN20DemanglingForTypeRef27substituteParentIntoContextEPN5swift8Demangle9__runtime4NodeES4_
+ __ZN20DemanglingForTypeRef29visitBuiltinFixedArrayTypeRefEPKN5swift10reflection24BuiltinFixedArrayTypeRefE
+ __ZN5swift8Demangle9__runtime11TypeDecoderINS_10reflection14TypeRefBuilderEE22isValueGenericArgumentEPNS1_4NodeE
CStrings:
+ "type where a Builtin.FixedArray count is required"
+ "unresolved Builtin.FixedArray element type"
- "@objc existential with witness tables"
```
