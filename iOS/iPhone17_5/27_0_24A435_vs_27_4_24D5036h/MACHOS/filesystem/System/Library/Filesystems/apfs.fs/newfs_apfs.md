## newfs_apfs

> `/System/Library/Filesystems/apfs.fs/newfs_apfs`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__data`

```diff

-3288.2.1.0.0
-  __TEXT.__text: 0x51b00
-  __TEXT.__auth_stubs: 0x8d0
-  __TEXT.__cstring: 0xfa1e
+3288.80.7.0.0
+  __TEXT.__text: 0x51eac
+  __TEXT.__auth_stubs: 0x8e0
+  __TEXT.__cstring: 0xfab1
   __TEXT.__const: 0x8480
-  __TEXT.__unwind_info: 0x848
+  __TEXT.__unwind_info: 0x870
   __DATA_CONST.__const: 0x570
-  __DATA_CONST.__cfstring: 0x140
-  __DATA_CONST.__auth_got: 0x468
+  __DATA_CONST.__cfstring: 0x180
+  __DATA_CONST.__auth_got: 0x470
   __DATA_CONST.__got: 0x58
   __DATA_CONST.__auth_ptr: 0x28
   __DATA.__data: 0x148

   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libutil.dylib
-  UUID: 664D8718-6539-311D-B8E8-B52A82C46AE2
-  Functions: 715
-  Symbols:   156
-  CStrings:  1318
+  UUID: 3E97ACA1-D53F-3FC4-B9BB-56D301CF9E94
+  Functions: 720
+  Symbols:   157
+  CStrings:  1323
 
Symbols:
+ _IORegistryEntryCreateCFProperty
CStrings:
+ "%s:%d: %s error: chunk info index %u out of range for cib %u chunk info count %u\n"
+ "3288.80.7"
+ "IOMatchCategory"
+ "btree_level_count"
+ "btree_node_compact"
+ "mount_apfs"
- "3288.2.1"
```
