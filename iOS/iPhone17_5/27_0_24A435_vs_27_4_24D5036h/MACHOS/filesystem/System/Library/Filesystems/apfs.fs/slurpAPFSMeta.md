## slurpAPFSMeta

> `/System/Library/Filesystems/apfs.fs/slurpAPFSMeta`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA.__data`

```diff

-3288.2.1.0.0
-  __TEXT.__text: 0x37f98
+3288.80.7.0.0
+  __TEXT.__text: 0x38390
   __TEXT.__auth_stubs: 0x830
-  __TEXT.__cstring: 0x911a
+  __TEXT.__cstring: 0x91ac
   __TEXT.__const: 0x1b0
-  __TEXT.__unwind_info: 0x6a8
+  __TEXT.__unwind_info: 0x6b8
   __DATA_CONST.__const: 0x470
-  __DATA_CONST.__cfstring: 0x140
+  __DATA_CONST.__cfstring: 0x180
   __DATA_CONST.__auth_got: 0x418
   __DATA_CONST.__got: 0x48
   __DATA_CONST.__auth_ptr: 0x20

   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit
   - /System/Library/PrivateFrameworks/APFS.framework/APFS
   - /usr/lib/libSystem.B.dylib
-  UUID: 54D7B924-B09A-3F8E-95F5-644CB96A465C
-  Functions: 534
+  UUID: C8EA70CD-E414-35A3-9D30-6058E0708157
+  Functions: 536
   Symbols:   144
-  CStrings:  778
+  CStrings:  783
 
CStrings:
+ "%s:%d: %s error: chunk info index %u out of range for cib %u chunk info count %u\n"
+ "IOMatchCategory"
+ "btree_level_count"
+ "btree_node_compact"
+ "mount_apfs"
```
