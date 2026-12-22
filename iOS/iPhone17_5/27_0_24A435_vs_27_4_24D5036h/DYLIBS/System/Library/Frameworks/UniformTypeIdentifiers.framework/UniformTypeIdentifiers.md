## UniformTypeIdentifiers

> `/System/Library/Frameworks/UniformTypeIdentifiers.framework/UniformTypeIdentifiers`

```diff

-919.0.1.102.0
-  __TEXT.__text: 0xc2d4
+919.2.5.0.0
+  __TEXT.__text: 0xc2e0
   __TEXT.__objc_methlist: 0x804
   __TEXT.__const: 0x160
   __TEXT.__gcc_except_tab: 0x13c8
-  __TEXT.__cstring: 0x24cd
+  __TEXT.__cstring: 0x24da
   __TEXT.__oslogstring: 0x4fb
   __TEXT.__unwind_info: 0x6a0
   __TEXT.__objc_stubs: 0x0

   __AUTH_CONST.__auth_got: 0x0
   __AUTH.__objc_data: 0xf0
   __DATA.__objc_ivar: 0xc
-  __DATA.__data: 0x128
+  __DATA.__data: 0x124
   __DATA.__common: 0x6
   __DATA_DIRTY.__objc_data: 0xf0
   __DATA_DIRTY.__data: 0x1be0

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 9CC9556F-8CF2-35A0-A252-99AED98769A0
+  UUID: 46DF53F2-CD67-3598-81D6-86999FC33FDE
   Functions: 232
   Symbols:   815
-  CStrings:  413
+  CStrings:  414
 
Symbols:
+ _os_unfair_recursive_lock_lock
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ -[_UTConstantType _typeRecord] : 268 -> 264
~ __UTCoreTypesConstantSetTypeRecordIfNil : 104 -> 100
~ +[UTType(Accessory) _typeWithBluetoothProductID:vendorID:] : 1432 -> 1460
~ -[_UTConstantType _isRealized] : 72 -> 68
~ -[_UTConstantType _unrealize] : 84 -> 80
CStrings:
+ "ATVRemote1,5"
```
