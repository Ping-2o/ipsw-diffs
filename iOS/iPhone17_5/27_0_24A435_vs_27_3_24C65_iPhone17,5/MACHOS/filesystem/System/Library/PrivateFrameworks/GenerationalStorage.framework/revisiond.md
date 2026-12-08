## revisiond

> `/System/Library/PrivateFrameworks/GenerationalStorage.framework/revisiond`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-405.0.0.0.1
-  __TEXT.__text: 0x291d8
-  __TEXT.__auth_stubs: 0xf40
-  __TEXT.__objc_stubs: 0x3420
-  __TEXT.__objc_methlist: 0x136c
+413.60.8.0.0
+  __TEXT.__text: 0x2a01c
+  __TEXT.__auth_stubs: 0xf00
+  __TEXT.__objc_stubs: 0x3500
+  __TEXT.__objc_methlist: 0x1374
   __TEXT.__const: 0x250
   __TEXT.__gcc_except_tab: 0x544
-  __TEXT.__cstring: 0x5268
-  __TEXT.__objc_methname: 0x3add
-  __TEXT.__oslogstring: 0x2a8a
+  __TEXT.__cstring: 0x5317
+  __TEXT.__objc_methname: 0x3bca
+  __TEXT.__oslogstring: 0x2bf7
   __TEXT.__objc_classname: 0x188
   __TEXT.__objc_methtype: 0x1333
-  __TEXT.__unwind_info: 0x900
-  __DATA_CONST.__const: 0x1030
-  __DATA_CONST.__cfstring: 0x2720
+  __TEXT.__unwind_info: 0x910
+  __DATA_CONST.__const: 0x1088
+  __DATA_CONST.__cfstring: 0x2760
   __DATA_CONST.__objc_classlist: 0x78
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x50

   __DATA_CONST.__objc_arraydata: 0x18
   __DATA_CONST.__objc_arrayobj: 0x18
   __DATA_CONST.__objc_dictobj: 0x28
-  __DATA_CONST.__auth_got: 0x7b0
-  __DATA_CONST.__got: 0x2a0
-  __DATA.__objc_const: 0x2e80
-  __DATA.__objc_selrefs: 0x1030
-  __DATA.__objc_ivar: 0x1ac
+  __DATA_CONST.__auth_got: 0x790
+  __DATA_CONST.__got: 0x2b0
+  __DATA.__objc_const: 0x2ea0
+  __DATA.__objc_selrefs: 0x1068
+  __DATA.__objc_ivar: 0x1b0
   __DATA.__objc_data: 0x4b0
   __DATA.__data: 0x490
   __DATA.__bss: 0xf8

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libprequelite.dylib
   - /usr/lib/libsqlite3.dylib
-  Functions: 871
-  Symbols:   339
-  CStrings:  1572
+  Functions: 878
+  Symbols:   337
+  CStrings:  1587
 
Symbols:
+ _OBJC_CLASS_$_NSPredicate
+ ___NSDictionary0__struct
- _objc_release_x3
- _objc_retain_x27
- _snprintf
- _unlink
CStrings:
+ "\"%s\" is not owned by the caller"
+ "18:13:09"
+ "B24@?0@\"NSDictionary\"8@\"NSDictionary\"16"
+ "Nov 14 2026"
+ "T@\"NSNumber\",&,N,V_doArchiveWithOwnerUID"
+ "[ERROR] _livePathsAmong:locatedUnderPath: couldn't canonicalize scope path %@: %@"
+ "[ERROR] _livePathsAmong:locatedUnderPath: couldn't resolve storageID %@ (inode %llu) on device %x: %@"
+ "[ERROR] _livePathsAmong:locatedUnderPath: couldn't stat scope path %@: %d (%s)"
+ "[ERROR] _livePathsAmong:locatedUnderPath: scope path %@ is on device %x, not this library's device %x"
+ "_canUseICDFPFSMigrationPathAPIs"
+ "_doArchiveWithOwnerUID"
+ "_livePathsAmong:locatedUnderPath:"
+ "arrayWithObject:"
+ "com.apple.genstore.fp_provider_cver"
+ "com.apple.private.genstore.icd-fpfs-migration"
+ "dictionaryWithCapacity:"
+ "doArchiveWithOwnerUID"
+ "filteredArrayUsingPredicate:"
+ "gsarchive-XXXXXXXX"
+ "missing com.apple.private.genstore.icd-fpfs-migration entitlement"
+ "predicateWithBlock:"
+ "set"
+ "setDoArchiveWithOwnerUID:"
+ "unsignedIntValue"
+ "v32@?0@\"NSNumber\"8@\"NSArray\"16^B24"
- "%s_XXXXXX"
- "15:33:35"
- "Aug  8 2026"
- "TB,N,V_doArchive"
- "_doArchive"
- "com.apple.genstore.fp_provider_cver#C"
- "doArchive"
- "setDoArchive:"
- "stat(%s) failed"
- "temporary path \"%s_XXXXXX\" too long"
```
