## DumpPanic

> `/usr/libexec/DumpPanic`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__gcc_except_tab`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_typeref`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA.__objc_data`

```diff

   __TEXT.__swift5_assocty: 0x18
   __TEXT.__swift5_proto: 0xc
   __TEXT.__swift5_types: 0x8
-  __TEXT.__unwind_info: 0x940
+  __TEXT.__unwind_info: 0x948
   __TEXT.__eh_frame: 0xa0
   __DATA_CONST.__const: 0x7d8
   __DATA_CONST.__cfstring: 0x24a0
Functions:
~ sub_100015ca0 : 3100 -> 3116
~ sub_1000168bc -> sub_1000168cc : 68 -> 20
~ sub_100020e40 -> sub_100020e20 : 128 -> 160
```
