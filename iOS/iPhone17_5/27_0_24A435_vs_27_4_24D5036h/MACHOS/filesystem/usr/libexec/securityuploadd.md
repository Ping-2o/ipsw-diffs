## securityuploadd

> `/usr/libexec/securityuploadd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_typeref`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_types`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-62460.2.3.0.0
-  __TEXT.__text: 0x13224
+62460.80.43.0.0
+  __TEXT.__text: 0x1323c
   __TEXT.__auth_stubs: 0xf50
   __TEXT.__objc_stubs: 0x1f80
   __TEXT.__objc_methlist: 0x8fc

   __TEXT.__swift5_fieldmd: 0xfc
   __TEXT.__oslogstring: 0xe38
   __TEXT.__swift5_capture: 0xf0
-  __TEXT.__cstring: 0x1086
+  __TEXT.__cstring: 0x1080
   __TEXT.__swift5_proto: 0x10
   __TEXT.__swift5_types: 0xc
   __TEXT.__gcc_except_tab: 0x290

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: AB97C937-5DAC-3A47-AC2F-359292E9A6C7
+  UUID: 054C914C-E76D-3313-8184-C417B22AD7FD
   Functions: 331
   Symbols:   400
   CStrings:  779
Functions:
~ sub_100002a60 : 1188 -> 1172
~ sub_100011ac0 -> sub_100011ab0 : 480 -> 508
~ sub_1000120f8 -> sub_100012104 : 116 -> 128
CStrings:
+ "62460.80.43"
+ "DevicePercentageSeed"
+ "SecondsBetweenUploadsSeed"
- "62460.2.3"
- "DevicePercentageCustomer"
- "SecondsBetweenUploadsCustomer"
```
