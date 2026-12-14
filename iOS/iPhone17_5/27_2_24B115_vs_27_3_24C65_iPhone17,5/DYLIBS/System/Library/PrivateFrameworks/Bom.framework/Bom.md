## Bom

> `/System/Library/PrivateFrameworks/Bom.framework/Bom`

```diff

-280.0.0.0.0
-  __TEXT.__text: 0x5bad8
-  __TEXT.__cstring: 0x129e3
+282.0.0.0.0
+  __TEXT.__text: 0x5c140
+  __TEXT.__cstring: 0x12a94
   __TEXT.__const: 0x1728
   __TEXT.__oslogstring: 0x103e
-  __TEXT.__unwind_info: 0xad8
+  __TEXT.__unwind_info: 0xae0
   __TEXT.__auth_stubs: 0x0
   __DATA_CONST.__const: 0x9c0
   __DATA_CONST.__got: 0x0

   - /usr/lib/libarchive.2.dylib
   - /usr/lib/libbz2.1.0.dylib
   - /usr/lib/libz.1.dylib
-  Functions: 1101
-  Symbols:   1562
-  CStrings:  2392
+  Functions: 1103
+  Symbols:   1564
+  CStrings:  2395
 
Symbols:
+ __verifyPathIsEncapsulated
+ _path_is_within_root
Functions:
~ __BOMFileDirectRead : 948 -> 972
~ _parse_entry_pkzip : 5468 -> 5596
~ _create_entry_filesystem : 6900 -> 7184
~ _BOMCopierCopySourceEntryToDestinationSet : 4068 -> 4004
+ _path_is_within_root
~ _BOMBomHLIndexGet : 236 -> 276
~ __BOMCopierCopyFromPKZip : 2252 -> 2216
~ __checkForDestinationConflict : 700 -> 876
~ __copyFile : 9068 -> 9472
+ __verifyPathIsEncapsulated
~ _BOMStorageCopyFromBlock : 240 -> 288
~ _BOMStorageCopyFromBlockRange : 664 -> 712
~ _BOMCPIOReadHeader : 564 -> 576
~ _BOMCPIOSeek : 260 -> 264
~ _BOMPKZipReadLocalHeader : 1104 -> 1124
~ _BOMPKZipReadCentralHeader : 728 -> 748
~ _parse_copier_options : 12160 -> 12200
CStrings:
+ "BOMStorageCopyFromBlock: bid >= storage->blockTableCount"
+ "BOMStorageCopyRangeFromBlockRange: bad block (bid >= storage->blockTableCount)"
+ "Nov 14 2026"
+ "PKZip file name contains an embedded NUL"
- "Oct  3 2026"
```
