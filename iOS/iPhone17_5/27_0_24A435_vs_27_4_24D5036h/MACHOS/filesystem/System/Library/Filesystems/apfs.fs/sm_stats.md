## sm_stats

> `/System/Library/Filesystems/apfs.fs/sm_stats`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__data`

```diff

-3288.2.1.0.0
-  __TEXT.__text: 0x441c0
-  __TEXT.__auth_stubs: 0x720
-  __TEXT.__cstring: 0xce18
+3288.80.7.0.0
+  __TEXT.__text: 0x445b0
+  __TEXT.__auth_stubs: 0x730
+  __TEXT.__cstring: 0xceaa
   __TEXT.__const: 0x1c8
-  __TEXT.__unwind_info: 0x720
+  __TEXT.__unwind_info: 0x730
   __DATA_CONST.__const: 0x6f8
-  __DATA_CONST.__cfstring: 0x120
-  __DATA_CONST.__auth_got: 0x390
+  __DATA_CONST.__cfstring: 0x160
+  __DATA_CONST.__auth_got: 0x398
   __DATA_CONST.__got: 0x50
   __DATA_CONST.__auth_ptr: 0x18
   __DATA.__data: 0x210

   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libutil.dylib
-  UUID: 1B19C193-9038-327D-8F1C-106A21C7768C
-  Functions: 595
-  Symbols:   129
-  CStrings:  1051
+  UUID: 81CA0888-5139-3B69-B2B0-F538F1A091C0
+  Functions: 597
+  Symbols:   130
+  CStrings:  1056
 
Symbols:
+ _IORegistryEntryCreateCFProperty
CStrings:
+ "%s:%d: %s error: chunk info index %u out of range for cib %u chunk info count %u\n"
+ "IOMatchCategory"
+ "btree_level_count"
+ "btree_node_compact"
+ "mount_apfs"
```
