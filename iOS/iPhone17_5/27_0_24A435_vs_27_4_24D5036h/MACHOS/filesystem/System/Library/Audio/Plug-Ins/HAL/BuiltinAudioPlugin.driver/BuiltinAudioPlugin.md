## BuiltinAudioPlugin

> `/System/Library/Audio/Plug-Ins/HAL/BuiltinAudioPlugin.driver/BuiltinAudioPlugin`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`

```diff

-200.17.0.0.0
-  __TEXT.__text: 0x12dc
+220.2.0.0.0
+  __TEXT.__text: 0x1304
   __TEXT.__auth_stubs: 0x1f0
   __TEXT.__objc_stubs: 0x260
   __TEXT.__init_offsets: 0x4
   __TEXT.__objc_methlist: 0x44
-  __TEXT.__cstring: 0x261
+  __TEXT.__cstring: 0x260
   __TEXT.__const: 0x20
   __TEXT.__oslogstring: 0x74
-  __TEXT.__gcc_except_tab: 0x1a4
+  __TEXT.__gcc_except_tab: 0x1a8
   __TEXT.__objc_classname: 0x26
   __TEXT.__objc_methtype: 0x8
   __TEXT.__objc_methname: 0x13d

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: F874D545-4343-3590-8B96-331BF71868BD
+  UUID: 2A2EAA7E-D66D-394B-999F-62A75412777C
   Functions: 9
   Symbols:   88
   CStrings:  56
Functions:
~ sub_1178 : 3280 -> 3320
CStrings:
+ "220.2"
- "200.17"
```
