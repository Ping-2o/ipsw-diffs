## apfs_iosd

> `/System/Library/Filesystems/apfs.fs/apfs_iosd`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__data`

```diff

-3288.2.1.0.0
-  __TEXT.__text: 0x33eac
-  __TEXT.__auth_stubs: 0xa90
-  __TEXT.__cstring: 0x67af
+3288.80.7.0.0
+  __TEXT.__text: 0x342bc
+  __TEXT.__auth_stubs: 0xaa0
+  __TEXT.__cstring: 0x6841
   __TEXT.__const: 0x350
   __TEXT.__oslogstring: 0x13e0
-  __TEXT.__unwind_info: 0x650
+  __TEXT.__unwind_info: 0x660
   __DATA_CONST.__const: 0x708
-  __DATA_CONST.__cfstring: 0xc80
-  __DATA_CONST.__auth_got: 0x548
+  __DATA_CONST.__cfstring: 0xcc0
+  __DATA_CONST.__auth_got: 0x550
   __DATA_CONST.__got: 0xb8
   __DATA_CONST.__auth_ptr: 0x20
   __DATA.__data: 0x9c

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libutil.dylib
-  UUID: 4FFD6630-EF47-3AE9-A139-F4BE7DAED646
-  Functions: 562
-  Symbols:   197
-  CStrings:  752
+  UUID: 05191C5B-8FFD-3D92-ABC7-719CE6987DD5
+  Functions: 565
+  Symbols:   198
+  CStrings:  757
 
Symbols:
+ _CFEqual
CStrings:
+ "%s:%d: %s error: chunk info index %u out of range for cib %u chunk info count %u\n"
+ "IOMatchCategory"
+ "btree_level_count"
+ "btree_node_compact"
+ "mount_apfs"
```
