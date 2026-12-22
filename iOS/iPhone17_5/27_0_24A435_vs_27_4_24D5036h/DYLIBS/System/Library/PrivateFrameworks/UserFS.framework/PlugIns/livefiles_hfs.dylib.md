## livefiles_hfs.dylib

> `/System/Library/PrivateFrameworks/UserFS.framework/PlugIns/livefiles_hfs.dylib`

```diff

-751.0.0.0.0
-  __TEXT.__text: 0x3d4d8
-  __TEXT.__const: 0x4e60
-  __TEXT.__oslogstring: 0x5ed7
-  __TEXT.__cstring: 0x270a
+753.80.3.0.0
+  __TEXT.__text: 0x3e34c
+  __TEXT.__const: 0x4e70
+  __TEXT.__oslogstring: 0x61b2
+  __TEXT.__cstring: 0x2743
   __TEXT.__unwind_info: 0x6d8
   __TEXT.__auth_stubs: 0x0
   __DATA_CONST.__weak_got: 0x8

   __DATA.__common: 0x100
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /usr/lib/libSystem.B.dylib
-  UUID: 575CBBC7-2D79-369F-9D1F-9339C0047979
-  Functions: 677
+  UUID: 298DC659-2078-3D06-806F-1647612D7681
+  Functions: 678
   Symbols:   646
-  CStrings:  751
+  CStrings:  767
 
Functions:
~ _GetBTreeBlock : 396 -> 424
~ _BTIterateRecord : 1396 -> 1868
~ _BTIterateRecords : 1432 -> 2144
~ _BTReloadData : 196 -> 244
~ _builddesc : 296 -> 312
~ _cat_rename : 1504 -> 1536
~ _ExtendBTree : 868 -> 884
~ _VerifyHeader : 212 -> 224
~ _hfs_swap_BTNode : 3168 -> 3696
~ _hfs_swap_HFSPlusBTInternalNode : 4888 -> 5244
~ _hfs_vnop_setxattr : 3008 -> 3616
~ _journal_open : 3816 -> 3916
~ _size_up_tbuffer : 356 -> 376
~ _journal_modify_block_end : 1408 -> 1456
~ _FindExtentRecord : 488 -> 708
~ _RotateLeft : 960 -> 992
~ _InsertKeyRecord : 420 -> 484
~ _DeleteRecord : 284 -> 380
~ _DeleteOffset : 88 -> 268
~ _hfs_swap_HFSPlusBTInternalNode.cold.20 : 232 -> 112
~ _hfs_swap_HFSPlusBTInternalNode.cold.21 : 112 -> 232
+ _hfs_swap_HFSPlusBTInternalNode.cold.23
CStrings:
+ "%s() found mismatched sibling node on volume %s: found kind=%d, height=%u; expected kind=%d, height=%u\n"
+ "BTIterateRecord"
+ "BTIterateRecords"
+ "DeleteOffset: index %u >= numRecords %u."
+ "DeleteRecord: index %u >= numRecords %u."
+ "FindExtentRecord: invalid extent (startBlock %u, blockCount %u, totalBlocks %u)\n"
+ "has extra space"
+ "hfs_UNswap_BTNode: initial record at bad offset (0x%04X)\n"
+ "hfs_setxattr: orphan overflow attr record vol=%s %d,%s\n"
+ "hfs_swap_BTNode: header node has %d records, should be 3\n"
+ "hfs_swap_BTNode: initial record at bad offset (0x%04X)\n"
+ "hfs_swap_BTNode: map node has %d records, should be 1\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog file record #%d has extra space\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog folder record #%d %s\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog thread record #%d has extra space\n"
+ "jnl: open: jhdr_size looks bad (%d) \n"
+ "too big"
- "hfs_swap_HFSPlusBTInternalNode: catalog folder record #%d too big\n"
```
