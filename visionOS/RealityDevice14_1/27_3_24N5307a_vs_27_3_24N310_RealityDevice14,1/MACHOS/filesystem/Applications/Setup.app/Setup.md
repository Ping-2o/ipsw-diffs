## Setup

> `/Applications/Setup.app/Setup`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__swift5_typeref`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_fieldmd`
- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_capture`
- `__TEXT.__cstring`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_types`
- `__TEXT.__swift5_protos`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__gcc_except_tab`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__vfx_script_tby`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

 5412.2.5.0.0
-  __TEXT.__text: 0x24d1c0
+  __TEXT.__text: 0x24d250
   __TEXT.__auth_stubs: 0x2d60
-  __TEXT.__objc_stubs: 0x28e20
+  __TEXT.__objc_stubs: 0x28e40
   __TEXT.__objc_methlist: 0x1cb68
   __TEXT.__dlopen_cstrs: 0x1558
   __TEXT.__const: 0x3b40
   __TEXT.__swift5_typeref: 0x22de
   __TEXT.__objc_classname: 0x51f1
-  __TEXT.__objc_methname: 0x3f922
+  __TEXT.__objc_methname: 0x3f962
   __TEXT.__objc_methtype: 0xc4f9
   __TEXT.__constg_swiftt: 0x2f58
   __TEXT.__swift5_reflstr: 0x1c79

   __TEXT.__swift5_builtin: 0x12c
   __TEXT.__swift5_assocty: 0x2d8
   __TEXT.__swift5_capture: 0xe00
-  __TEXT.__oslogstring: 0x142e0
+  __TEXT.__oslogstring: 0x142b6
   __TEXT.__cstring: 0xfe31
   __TEXT.__swift5_proto: 0x1d4
   __TEXT.__swift5_types: 0x1bc

   __DATA_CONST.__objc_doubleobj: 0x10
   __DATA_CONST.__objc_floatobj: 0x10
   __DATA_CONST.__auth_got: 0x16c8
-  __DATA_CONST.__got: 0x1c10
+  __DATA_CONST.__got: 0x1c20
   __DATA_CONST.__auth_ptr: 0x568
   __DATA.__objc_const: 0x45988
-  __DATA.__objc_selrefs: 0xcbb8
+  __DATA.__objc_selrefs: 0xcbc0
   __DATA.__objc_ivar: 0x1ce4
   __DATA.__objc_data: 0xae90
   __DATA.__data: 0x6ee0

   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
   Functions: 12116
-  Symbols:   1632
+  Symbols:   1634
   CStrings:  14700
 
Symbols:
+ _BYPrivacySubscriptionBundleIdentifier
+ _OBJC_CLASS_$_AMSAcknowledgePrivacyTask
Functions:
~ sub_1000049e8 : 24 -> 328
~ sub_10012000c -> sub_10012013c : 764 -> 612
~ sub_100165a40 -> sub_100165ad8 : 348 -> 340
CStrings:
+ "Nov  9 2026"
+ "acknowledgementNeededForPrivacyIdentifier:account:"
+ "ams_isBundleOwner"
- "Enabling D&U submission for seed build..."
- "Nov 17 2026"
- "setBoolValue:forSetting:"
```
