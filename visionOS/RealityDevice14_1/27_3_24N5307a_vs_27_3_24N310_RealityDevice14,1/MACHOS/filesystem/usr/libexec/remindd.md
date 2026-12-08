## remindd

> `/usr/libexec/remindd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__gcc_except_tab`
- `__TEXT.__swift5_entry`
- `__TEXT.__swift5_typeref`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`
- `__DATA.__objc_stublist`

```diff

 4112.0.0.0.0
-  __TEXT.__text: 0x803768
+  __TEXT.__text: 0x80384c
   __TEXT.__auth_stubs: 0x8ba0
-  __TEXT.__objc_stubs: 0x1bf80
+  __TEXT.__objc_stubs: 0x1bfa0
   __TEXT.__objc_methlist: 0xacc0
   __TEXT.__const: 0x29538
-  __TEXT.__objc_methname: 0x28931
+  __TEXT.__objc_methname: 0x28941
   __TEXT.__objc_classname: 0x63f6
   __TEXT.__cstring: 0x18ec7
   __TEXT.__objc_methtype: 0x4377
   __TEXT.__gcc_except_tab: 0x2140
-  __TEXT.__oslogstring: 0x62360
+  __TEXT.__oslogstring: 0x623a0
   __TEXT.__swift5_entry: 0x8
   __TEXT.__swift5_typeref: 0x144aa
   __TEXT.__swift5_fieldmd: 0xa8b4

   __DATA_CONST.__got: 0x3528
   __DATA_CONST.__auth_ptr: 0x28c0
   __DATA.__objc_const: 0x1dfc8
-  __DATA.__objc_selrefs: 0x7dd0
+  __DATA.__objc_selrefs: 0x7dd8
   __DATA.__objc_ivar: 0x490
   __DATA.__objc_data: 0x87e8
   __DATA.__data: 0x1f670

   - /usr/lib/swift/libswiftsimd.dylib
   Functions: 22983
   Symbols:   4266
-  CStrings:  11900
+  CStrings:  11902
 
Functions:
~ sub_1000d56ac : 352 -> 364
~ sub_1000d580c -> sub_1000d5818 : 1124 -> 1340
CStrings:
+ "RDFeedbackProvider: Survey is not enabled for non-seed builds."
+ "enableGroceryFeedbackSurvey"
```
