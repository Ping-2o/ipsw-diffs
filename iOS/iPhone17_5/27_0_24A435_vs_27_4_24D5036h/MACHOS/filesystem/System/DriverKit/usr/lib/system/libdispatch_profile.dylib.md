## libdispatch_profile.dylib

> `/System/DriverKit/usr/lib/system/libdispatch_profile.dylib`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__dof_dispatch`
- `__TEXT.__dof_voucher`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__AUTH_CONST.__const`
- `__AUTH_CONST.__auth_got`
- `__AUTH.__data`

```diff

-1605.0.2.0.0
-  __TEXT.__text: 0x4973c
+1605.80.2.0.0
+  __TEXT.__text: 0x49810
   __TEXT.__const: 0x7a0
   __TEXT.__cstring: 0x6493
   __TEXT.__dof_dispatch: 0x4712

   - /System/DriverKit/usr/lib/system/libsystem_malloc.dylib
   - /System/DriverKit/usr/lib/system/libsystem_platform.dylib
   - /System/DriverKit/usr/lib/system/libsystem_pthread.dylib
-  UUID: 442CEB75-DFE8-39C6-86A5-27A99FC9E680
+  UUID: CEA40C28-0B8D-3E4C-B911-60B39191D15D
   Functions: 1367
   Symbols:   1386
   CStrings:  517
Functions:
~ _firehose_client_reconnect : 972 -> 1024
~ __dispatch_stream_handler : 780 -> 792
~ _dispatch_data_create_with_transform : 304 -> 316
~ ____dispatch_transform_from_base32_with_table_block_invoke : 572 -> 592
~ ____dispatch_transform_from_base64_block_invoke : 480 -> 500
~ ____dispatch_transform_from_utf16_block_invoke : 900 -> 992
~ ____dispatch_transform_to_utf16_block_invoke : 696 -> 700
```
