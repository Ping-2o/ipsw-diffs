## Bom

> `/System/Library/PrivateFrameworks/Bom.framework/Bom`

```diff

-279.0.0.0.0
-  __TEXT.__text: 0x5b4f0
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
   __AUTH_CONST.__const: 0x180
   __AUTH_CONST.__cfstring: 0x11c0
   __AUTH_CONST.__auth_got: 0xc68
-  __AUTH.__data: 0x160
   __DATA.__data: 0x168
   __DATA.__bss: 0x8dc
+  __DATA_DIRTY.__data: 0x160
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/PrivateFrameworks/AppleFSCompression.framework/AppleFSCompression
   - /usr/lib/libAppleArchive.dylib

   - /usr/lib/libarchive.2.dylib
   - /usr/lib/libbz2.1.0.dylib
   - /usr/lib/libz.1.dylib
-  UUID: DF6D6FD8-38A9-36A8-BC9C-AF350EB5E07A
-  Functions: 1100
-  Symbols:   1561
-  CStrings:  2392
+  UUID: E17066D0-1BDF-384D-A869-93672F13B4AA
+  Functions: 1103
+  Symbols:   1564
+  CStrings:  2395
 
Symbols:
+ _BOMStreamWriteUInt64
+ __BOMCopierSanitizePath
+ __verifyPathIsEncapsulated
+ _path_is_within_root
- __copyDataFork
Functions:
+ sub_26114da28
~ __BOMFileDirectRead : 948 -> 972
~ _parse_entry_pkzip : 5468 -> 5596
~ _BOMCopierDestinationNew : 9252 -> 9260
~ _create_entry_filesystem : 6900 -> 7184
~ _BOMCopierCopySourceEntryToDestinationSet : 4068 -> 4004
+ _path_is_within_root
~ _BOMBomHLIndexGet : 236 -> 276
~ __resetCopier : 780 -> 784
~ __prepareCopierState : 604 -> 636
~ __BOMCopierCopyFromPKZip : 2252 -> 2216
~ __copyFromDirToDir : 2956 -> 3220
~ __copyExtendedAttributes : 936 -> 940
~ __checkForDestinationConflict : 700 -> 876
~ __copyFile : 2304 -> 9472
+ __verifyPathIsEncapsulated
- __copyDataFork
~ __copyFromCPIO : 1908 -> 1888
- sub_25630c414
~ _BOMStorageOpenWithSys : 1276 -> 1292
~ __ReadBlockTable : 348 -> 404
~ _BOMStorageCopyFromBlock : 240 -> 288
~ _BOMStorageCopyFromBlockRange : 664 -> 712
+ _BOMStreamWriteUInt16
~ _BOMCPIOReadHeader : 564 -> 576
~ _BOMCPIOSeek : 260 -> 264
~ _BOMPKZipFree : 192 -> 208
~ _BOMPKZipReadLocalHeader : 1104 -> 1124
~ _BOMPKZipWriteLocalHeader : 944 -> 1072
~ __squirrelAwayInfo : 344 -> 364
~ _BOMPKZipWriteDataDescriptor : 272 -> 340
~ _BOMPKZipReadCentralHeader : 728 -> 748
~ _BOMPKZipWriteCentralDirectory : 768 -> 1488
~ __sanitizePath : 716 -> 4
+ __BOMCopierSanitizePath
~ _BOMCopierCopyWithOptions2 : 6640 -> 6632
~ _parse_copier_options : 12160 -> 12200
CStrings:
+ "BOMStorageCopyFromBlock: bid >= storage->blockTableCount"
+ "BOMStorageCopyRangeFromBlockRange: bad block (bid >= storage->blockTableCount)"
+ "Dec  2 2026"
+ "PKZip file name contains an embedded NUL"
- "Aug  8 2026"
```
