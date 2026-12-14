## fsck_hfs

> `/System/Library/Filesystems/hfs.fs/fsck_hfs`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-753.42.1.0.0
-  __TEXT.__text: 0x34ddc
+753.60.5.0.0
+  __TEXT.__text: 0x3506c
   __TEXT.__auth_stubs: 0x7b0
   __TEXT.__const: 0x10b4
-  __TEXT.__cstring: 0x6f24
+  __TEXT.__cstring: 0x7089
   __TEXT.__unwind_info: 0x540
   __DATA_CONST.__const: 0x370
   __DATA_CONST.__cfstring: 0x40

   - /usr/lib/libSystem.B.dylib
   Functions: 485
   Symbols:   138
-  CStrings:  790
+  CStrings:  797
 
Functions:
~ sub_100005cd4 : 1132 -> 1232
~ sub_100006c94 -> sub_100006cf8 : 904 -> 928
~ sub_10000da94 -> sub_10000db10 : 1124 -> 1176
~ sub_100011b48 -> sub_100011bf8 : 7060 -> 7404
~ sub_100015f74 -> sub_10001617c : 692 -> 828
CStrings:
+ "\tfirst link EA attrData has an invalid attribute size of %u for dirinode=%u\n"
+ "has extra space"
+ "hfs_swap_BTNode: header node has %d records, should be 3\n"
+ "hfs_swap_BTNode: map node has %d records, should be 1\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog file record #%d has extra space\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog folder record #%d %s\n"
+ "hfs_swap_HFSPlusBTInternalNode: catalog thread record #%d has extra space\n"
+ "too big"
- "hfs_swap_HFSPlusBTInternalNode: catalog folder record #%d too big\n"
```
