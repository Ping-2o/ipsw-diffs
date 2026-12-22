## libdispatch.dylib

> `/usr/lib/system/introspection/libdispatch.dylib`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_selrefs`
- `__AUTH_CONST.__const`
- `__AUTH_CONST.__objc_const`
- `__AUTH_CONST.__auth_got`
- `__AUTH.__data`
- `__DATA.__data`
- `__DATA_DIRTY.__objc_data`
- `__DATA_DIRTY.__data`

```diff

-1605.0.2.0.0
-  __TEXT.__text: 0x433c8
+1605.80.2.0.0
+  __TEXT.__text: 0x4349c
   __TEXT.__objc_methlist: 0x684
   __TEXT.__const: 0x820
   __TEXT.__cstring: 0x6483

   - /usr/lib/system/libsystem_platform.dylib
   - /usr/lib/system/libsystem_pthread.dylib
   - /usr/lib/system/libunwind.dylib
-  UUID: C9B351DE-765C-3DF0-965A-8FF296AB9302
+  UUID: E8900EDC-955B-3357-B164-68D1A65A4A37
   Functions: 1479
   Symbols:   1887
   CStrings:  643
Functions:
~ _firehose_client_reconnect : 968 -> 1020
~ __dispatch_stream_handler : 740 -> 752
~ _dispatch_data_create_with_transform : 296 -> 308
~ ____dispatch_transform_from_base32_with_table_block_invoke : 572 -> 592
~ ____dispatch_transform_from_base64_block_invoke : 480 -> 500
~ ____dispatch_transform_from_utf16_block_invoke : 900 -> 992
~ ____dispatch_transform_to_utf16_block_invoke : 696 -> 700
```
