## Bom

> `/System/Library/PrivateFrameworks/Bom.framework/Bom`

```diff

 282.0.0.0.0
-  __TEXT.__text: 0x5b1e0
-  __TEXT.__cstring: 0x12a6b
+  __TEXT.__text: 0x5b818
+  __TEXT.__cstring: 0x12a94
   __TEXT.__const: 0x1728
   __TEXT.__oslogstring: 0x103e
   __TEXT.__unwind_info: 0xae0

   - /usr/lib/libarchive.2.dylib
   - /usr/lib/libbz2.1.0.dylib
   - /usr/lib/libz.1.dylib
-  Functions: 1103
-  Symbols:   1565
-  CStrings:  2394
+  Functions: 1105
+  Symbols:   1567
+  CStrings:  2395
 
Symbols:
+ __verifyPathIsEncapsulated
+ _path_is_within_root
Functions:
~ __BOMFileDirectRead : 948 -> 972
~ _parse_entry_pkzip : 5468 -> 5596
~ _create_entry_filesystem : 6916 -> 7184
+ _path_is_within_root
~ _BOMBomHLIndexGet : 236 -> 276
~ __BOMCopierCopyFromPKZip : 2252 -> 2216
~ __checkForDestinationConflict : 688 -> 876
~ __copyFile : 9080 -> 9472
+ __verifyPathIsEncapsulated
~ _BOMCPIOReadHeader : 564 -> 576
~ _BOMCPIOSeek : 248 -> 252
~ _BOMPKZipReadLocalHeader : 1104 -> 1124
~ _BOMPKZipReadCentralHeader : 728 -> 748
~ _parse_copier_options : 12160 -> 12200
CStrings:
+ "Nov  9 2026"
+ "PKZip file name contains an embedded NUL"
- "Nov 17 2026"
```
