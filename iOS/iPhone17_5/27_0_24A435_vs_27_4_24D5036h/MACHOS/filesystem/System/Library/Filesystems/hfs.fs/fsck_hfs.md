## fsck_hfs

> `/System/Library/Filesystems/hfs.fs/fsck_hfs`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-751.0.0.0.0
-  __TEXT.__text: 0x34bbc
+753.80.3.0.0
+  __TEXT.__text: 0x3506c
   __TEXT.__auth_stubs: 0x7b0
   __TEXT.__const: 0x10b4
-  __TEXT.__cstring: 0x6e74
+  __TEXT.__cstring: 0x7089
   __TEXT.__unwind_info: 0x540
   __DATA_CONST.__const: 0x370
   __DATA_CONST.__cfstring: 0x40

   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit
   - /System/Library/PrivateFrameworks/FSKit.framework/FSKit
   - /usr/lib/libSystem.B.dylib
-  UUID: 723AEC64-DB5A-3710-886F-7A21B7449698
+  UUID: 2D4B729C-F225-345D-B3B6-92C4AB5BFD2B
   Functions: 485
   Symbols:   138
-  CStrings:  785
+  CStrings:  797
 
Functions:
~ sub_100005cd4 : 1132 -> 1232
~ sub_100006c94 -> sub_100006cf8 : 904 -> 928
~ sub_100007e94 -> sub_100007f10 : 308 -> 412
~ sub_100007fc8 -> sub_1000080ac : 160 -> 276
~ sub_1000093b4 -> sub_10000950c : 1908 -> 1916
~ sub_100009b28 -> sub_100009c88 : 1088 -> 1120
~ sub_10000d990 -> sub_10000db10 : 1124 -> 1176
~ sub_100011a44 -> sub_100011bf8 : 6912 -> 7404
~ sub_100015ddc -> sub_10001617c : 692 -> 828
~ sub_1000196e4 -> sub_100019b0c : 1176 -> 1312
CStrings:
+ "\tfirst link EA attrData has an invalid attribute size of %u for dirinode=%u\n"
+ "%s(%d):  index %u >= numRecords %u\n"
+ "DeleteOffset"
+ "DeleteRecord"
+ "has extra space"
+ "hfs_UNswap_BTNode: initial record at bad offset (0x%04X)\n"
+ "hfs_swap_BTNode: header node has %d records, should be 3\n"
+ "hfs_swap_BTNode: initial record at bad offset (0x%04X)\n"
+ "hfs_swap_BTNode: map node has %d records, should be 1\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog file record #%d has extra space\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog folder record #%d %s\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog thread record #%d has extra space\n"
+ "too big"
- "hfs_swap_HFSPlusBTInternalNode: catalog folder record #%d too big\n"
```
