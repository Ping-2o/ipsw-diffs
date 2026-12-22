## libdispatch_debug.dylib

> `/System/DriverKit/usr/lib/system/libdispatch_debug.dylib`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__dof_dispatch`
- `__TEXT.__dof_voucher`
- `__DATA_CONST.__const`
- `__AUTH_CONST.__const`
- `__AUTH_CONST.__auth_got`
- `__AUTH.__data`

```diff

-1605.0.2.0.0
-  __TEXT.__text: 0xbb96c
+1605.80.2.0.0
+  __TEXT.__text: 0xbbc38
   __TEXT.__const: 0x54b
   __TEXT.__cstring: 0x8a15
   __TEXT.__dof_dispatch: 0x288c
   __TEXT.__dof_voucher: 0x9b5
-  __TEXT.__unwind_info: 0x8c8
+  __TEXT.__unwind_info: 0x8d0
   __TEXT.__auth_stubs: 0xbb0
   __DATA_CONST.__const: 0x6f8
   __DATA_CONST.__got: 0x48

   - /System/DriverKit/usr/lib/system/libsystem_malloc.dylib
   - /System/DriverKit/usr/lib/system/libsystem_platform.dylib
   - /System/DriverKit/usr/lib/system/libsystem_pthread.dylib
-  UUID: 871D2213-098D-3AB8-A6B9-D8356E7303ED
-  Functions: 1170
-  Symbols:   1582
+  UUID: 1B782898-F8C8-3B39-A188-1BE72C80EACE
+  Functions: 1171
+  Symbols:   1583
   CStrings:  793
 
Symbols:
+ _firehose_mach_port_allocate_connection_port
Functions:
~ _firehose_client_reconnect : 3004 -> 3048
+ _firehose_mach_port_allocate_connection_port
~ __dispatch_stream_handler : 904 -> 900
~ __dispatch_stream_source : 536 -> 608
~ _dispatch_data_create_with_transform : 400 -> 416
~ ____dispatch_transform_from_base32_with_table_block_invoke : 1108 -> 1172
~ ____dispatch_transform_from_base64_block_invoke : 948 -> 1012
~ ____dispatch_transform_from_utf16_block_invoke : 2188 -> 2380
~ ____dispatch_transform_to_utf16_block_invoke : 1456 -> 1480
```
