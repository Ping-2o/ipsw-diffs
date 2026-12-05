## linkd

> `/usr/libexec/linkd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__swift5_entry`
- `__TEXT.__const`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_typeref`
- `__TEXT.__swift5_capture`
- `__TEXT.__oslogstring`
- `__TEXT.__swift5_protos`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_cont`
- `__TEXT.__swift_as_ret`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-301.1.16.0.0
-  __TEXT.__text: 0xb7560
+301.1.16.1.301
+  __TEXT.__text: 0xb75e4
   __TEXT.__auth_stubs: 0x27d0
   __TEXT.__objc_stubs: 0x2720
   __TEXT.__objc_methlist: 0xdb4

   __TEXT.__objc_methname: 0x3dbd
   __TEXT.__objc_methtype: 0x180b
   __TEXT.__swift5_mpenum: 0x18
-  __TEXT.__cstring: 0x1ad0
+  __TEXT.__cstring: 0x1b00
   __TEXT.__swift5_capture: 0x298c
   __TEXT.__oslogstring: 0x4931
   __TEXT.__swift5_protos: 0x68

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 5073
+  Functions: 5074
   Symbols:   1124
-  CStrings:  1180
+  CStrings:  1181
 
Functions:
~ sub_1000042cc : 40 -> 24
+ sub_1000042e4
- sub_100027624
~ sub_100027fcc : 1088 -> 1200
+ sub_10002853c
CStrings:
+ "com.apple.frontboard.launchapplications"
```
