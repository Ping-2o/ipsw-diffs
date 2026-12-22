## apfs_condenser

> `/System/Library/Filesystems/apfs.fs/apfs_condenser`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-3288.2.1.0.0
-  __TEXT.__text: 0x4d0ac
+3288.80.7.0.0
+  __TEXT.__text: 0x4d3ac
   __TEXT.__auth_stubs: 0x780
-  __TEXT.__cstring: 0xf7b0
+  __TEXT.__cstring: 0xf828
   __TEXT.__const: 0x220
-  __TEXT.__unwind_info: 0x828
+  __TEXT.__unwind_info: 0x850
   __DATA_CONST.__const: 0x8f8
   __DATA_CONST.__cfstring: 0x120
   __DATA_CONST.__auth_got: 0x3c0

   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libutil.dylib
-  UUID: ECC30EEB-956D-3B60-81BE-9035F6AFD3F9
-  Functions: 681
+  UUID: BC3EAA9D-9674-3FC4-8BB2-CB76E5650116
+  Functions: 685
   Symbols:   134
-  CStrings:  1265
+  CStrings:  1268
 
CStrings:
+ "%s:%d: %s error: chunk info index %u out of range for cib %u chunk info count %u\n"
+ "3288.80.7"
+ "btree_level_count"
+ "btree_node_compact"
- "3288.2.1"
```
