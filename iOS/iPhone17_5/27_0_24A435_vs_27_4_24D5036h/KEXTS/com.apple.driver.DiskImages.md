## com.apple.driver.DiskImages

> `com.apple.driver.DiskImages`

```diff

-704.0.0.0.0
-  __TEXT.__cstring: 0xda8
-  __TEXT_EXEC.__text: 0x9648
+710.80.3.0.0
+  __TEXT.__cstring: 0xe76
+  __TEXT_EXEC.__text: 0x96a4
   __TEXT_EXEC.__auth_stubs: 0x470
   __DATA.__data: 0xc8
   __DATA.__common: 0x128

   __DATA_CONST.__kalloc_var: 0xa0
   __DATA_CONST.__auth_got: 0x238
   __DATA_CONST.__got: 0xa0
-  UUID: 15D230D8-E018-31E4-9184-63C315B9C57F
+  UUID: 8CAE6BFE-675B-3F90-8533-E33AEFE7BD63
   Functions: 265
   Symbols:   0
-  CStrings:  153
+  CStrings:  155
 
Functions:
~ __ZN13IOHDIXHDDrive19processPropertyListEv : 924 -> 1016
CStrings:
+ "710.80.3"
+ "IOHDIXHDDrive::processPropertyList: rejecting attach, bad block-size multiple %llu (rdar://185717528)\n"
+ "IOHDIXHDDrive::processPropertyList: rejecting attach, non-512 block size %lld (rdar://185717528)\n"
- "704"
```
