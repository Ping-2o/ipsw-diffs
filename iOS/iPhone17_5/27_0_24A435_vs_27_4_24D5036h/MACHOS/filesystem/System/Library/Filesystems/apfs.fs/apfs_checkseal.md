## apfs_checkseal

> `/System/Library/Filesystems/apfs.fs/apfs_checkseal`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-3288.2.1.0.0
-  __TEXT.__text: 0x4fef8
+3288.80.7.0.0
+  __TEXT.__text: 0x501f0
   __TEXT.__auth_stubs: 0x760
   __TEXT.__const: 0x4c0
-  __TEXT.__cstring: 0x10104
-  __TEXT.__unwind_info: 0x900
+  __TEXT.__cstring: 0x1017b
+  __TEXT.__unwind_info: 0x920
   __DATA_CONST.__const: 0x7b8
   __DATA_CONST.__cfstring: 0x160
   __DATA_CONST.__auth_got: 0x3b0

   - /System/Library/PrivateFrameworks/AppleFSCompression.framework/AppleFSCompression
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libutil.dylib
-  UUID: A6CDAFAF-F797-3C11-9E3E-5E53031C7766
-  Functions: 747
+  UUID: A0A94526-CADC-3874-8566-4F3330728CC7
+  Functions: 751
   Symbols:   133
-  CStrings:  1294
+  CStrings:  1297
 
CStrings:
+ "%s:%d: %s error: chunk info index %u out of range for cib %u chunk info count %u\n"
+ "btree_level_count"
+ "btree_node_compact"
```
