## livefiles_hfs.dylib

> `/System/Library/PrivateFrameworks/UserFS.framework/PlugIns/livefiles_hfs.dylib`

```diff

-753.42.1.0.0
-  __TEXT.__text: 0x3d9a4
-  __TEXT.__const: 0x4e60
-  __TEXT.__oslogstring: 0x5fd3
-  __TEXT.__cstring: 0x270a
+753.60.5.0.0
+  __TEXT.__text: 0x3e288
+  __TEXT.__const: 0x4e70
+  __TEXT.__oslogstring: 0x618c
+  __TEXT.__cstring: 0x2743
   __TEXT.__unwind_info: 0x6d8
   __TEXT.__auth_stubs: 0x0
   __DATA_CONST.__weak_got: 0x8

   __DATA.__common: 0x100
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /usr/lib/libSystem.B.dylib
-  Functions: 677
+  Functions: 678
   Symbols:   646
-  CStrings:  756
+  CStrings:  766
 
Functions:
~ _BTIterateRecord : 1396 -> 1868
~ _BTIterateRecords : 1432 -> 2144
~ _BTReloadData : 196 -> 244
~ _builddesc : 296 -> 312
~ _cat_rename : 1504 -> 1536
~ _ExtendBTree : 868 -> 884
~ _hfs_swap_BTNode : 3444 -> 3696
~ _hfs_swap_HFSPlusBTInternalNode : 4912 -> 5244
~ _FindExtentRecord : 488 -> 708
~ _InsertKeyRecord : 420 -> 484
~ _hfs_swap_HFSPlusBTInternalNode.cold.20 : 232 -> 112
~ _hfs_swap_HFSPlusBTInternalNode.cold.21 : 112 -> 232
+ _hfs_swap_HFSPlusBTInternalNode.cold.23
CStrings:
+ "%s() found mismatched sibling node on volume %s: found kind=%d, height=%u; expected kind=%d, height=%u\n"
+ "BTIterateRecord"
+ "BTIterateRecords"
+ "FindExtentRecord: invalid extent (startBlock %u, blockCount %u, totalBlocks %u)\n"
+ "has extra space"
+ "hfs_swap_BTNode: header node has %d records, should be 3\n"
+ "hfs_swap_BTNode: map node has %d records, should be 1\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog file record #%d has extra space\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog folder record #%d %s\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog thread record #%d has extra space\n"
+ "too big"
- "hfs_swap_HFSPlusBTInternalNode: catalog folder record #%d too big\n"
```
