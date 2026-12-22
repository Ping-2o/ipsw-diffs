## UserProfilesCore

> `/System/Library/PrivateFrameworks/UserProfilesCore.framework/UserProfilesCore`

```diff

-299.0.11.0.0
-  __TEXT.__text: 0xb48c
-  __TEXT.__objc_methlist: 0xe34
+299.30.3.0.0
+  __TEXT.__text: 0xb344
+  __TEXT.__objc_methlist: 0xe24
   __TEXT.__const: 0x2b6
-  __TEXT.__cstring: 0x9d7
-  __TEXT.__oslogstring: 0x9e0
-  __TEXT.__gcc_except_tab: 0xc8
+  __TEXT.__cstring: 0xa47
+  __TEXT.__oslogstring: 0x890
+  __TEXT.__gcc_except_tab: 0xa4
   __TEXT.__swift5_typeref: 0x150
   __TEXT.__swift5_fieldmd: 0xc4
   __TEXT.__constg_swiftt: 0x1b4

   __TEXT.__swift5_assocty: 0x18
   __TEXT.__swift5_proto: 0x4
   __TEXT.__swift5_types: 0x8
-  __TEXT.__unwind_info: 0x498
+  __TEXT.__unwind_info: 0x488
   __TEXT.__eh_frame: 0x40
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_catlist: 0x58
   __DATA_CONST.__objc_protolist: 0x58
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x998
+  __DATA_CONST.__objc_selrefs: 0x988
   __DATA_CONST.__objc_superrefs: 0x60
-  __DATA_CONST.__got: 0x1a8
+  __DATA_CONST.__got: 0x1b8
   __AUTH_CONST.__const: 0x278
   __AUTH_CONST.__cfstring: 0xb40
   __AUTH_CONST.__objc_const: 0x3320

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 026CE9DB-0708-38E5-8F98-98BC756A2541
-  Functions: 419
-  Symbols:   819
+  UUID: 165C9140-0B49-341B-A603-4DDD2D110A13
+  Functions: 415
+  Symbols:   822
   CStrings:  144
 
Symbols:
+ +[UPPersistentContainer _loadPersistentStoreWithPersistentContainerDescription:model:logObject:]
+ -[UPPersistentContainer initWithPersistentContainerDescription:]
+ GCC_except_table8
+ _NSSQLiteErrorDomain
+ _OBJC_CLASS_$_NSError
+ _UPErrorUnderlyingError
+ _UPPersistentContainerLogStoreError
+ ___96+[UPPersistentContainer _loadPersistentStoreWithPersistentContainerDescription:model:logObject:]_block_invoke
+ ___block_descriptor_64_e8_32s40s48r_e50_v24?0"NSPersistentStoreDescription"8"NSError"16ls32l8r48l8s40l8
- +[UPPersistentContainer _loadPersistentStoreWithPersistentContainerDescription:model:logObject:recreateStoreOnLoadFailure:]
- +[UPPersistentContainer persistentContainerWithDescription:]
- -[UPPersistentContainer initWithPersistentContainerDescription:recreateStoreOnLoadFailure:]
- GCC_except_table9
- ___123+[UPPersistentContainer _loadPersistentStoreWithPersistentContainerDescription:model:logObject:recreateStoreOnLoadFailure:]_block_invoke
- ___block_descriptor_65_e8_32s40s48r_e50_v24?0"NSPersistentStoreDescription"8"NSError"16ls32l8r48l8s40l8
CStrings:
+ "%{public}s. URL=%{public}@, errorDomain=%{public}@, errorCode=%ld, sqliteErrorCode=%{public}@, underlyingErrorDomain=%{public}@, underlyingErrorCode=%ld, error=%@"
+ "Error loading persistent store."
+ "Unable to create a new empty persistent store."
+ "Unable to destroy old persistent store."
- "Error loading persistent store. URL=%{public}@, errorDomain=%{public}@, errorCode=%lu, errorLocalizedDescription=%@"
- "Failed to load UserProfiles Store. THIS IS A BUG. PLEASE FILE A RADAR TO \"Apple TV | UserProfiles\" AND INCLUDE THE STORE FILES AT %@"
- "Unable to create a new empty persistent store. URL=%{public}@, errorDomain=%{public}@, errorCode=%lu, errorLocalizedDescription=%@"
- "Unable to destroy old persistent store. URL=%{public}@,errorDomain=%{public}@, errorCode=%lu, errorLocalizedDescription=%@"
```
