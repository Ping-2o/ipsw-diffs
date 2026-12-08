## PhotoLibraryServices

> `/System/Library/PrivateFrameworks/PhotoLibraryServices.framework/PhotoLibraryServices`

```diff

 925.0.101.0.0
-  __TEXT.__text: 0x7c3ee0
+  __TEXT.__text: 0x7c4624
   __TEXT.__delay_stubs: 0x40
   __TEXT.__delay_helper: 0xa4
   __TEXT.__objc_methlist: 0x45a04

   __TEXT.__swift5_assocty: 0xd8
   __TEXT.__swift5_proto: 0xa4
   __TEXT.__swift5_types: 0x54
-  __TEXT.__cstring: 0x6def5
+  __TEXT.__cstring: 0x6df29
   __TEXT.__swift5_capture: 0x188c
-  __TEXT.__oslogstring: 0x98cfe
+  __TEXT.__oslogstring: 0x98e1a
   __TEXT.__swift5_mpenum: 0x10
-  __TEXT.__gcc_except_tab: 0x22488
+  __TEXT.__gcc_except_tab: 0x224b4
   __TEXT.__ustring: 0xa3a
-  __TEXT.__unwind_info: 0x16ab0
+  __TEXT.__unwind_info: 0x16ab8
   __TEXT.__eh_frame: 0x11c8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_arraydata: 0x1e50
   __DATA_CONST.__got: 0x5320
   __AUTH_CONST.__const: 0x1da90
-  __AUTH_CONST.__cfstring: 0x534c0
+  __AUTH_CONST.__cfstring: 0x534e0
   __AUTH_CONST.__objc_const: 0x715f8
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__objc_intobj: 0x55c8

   __AUTH_CONST.__objc_doubleobj: 0x190
   __AUTH_CONST.__objc_dictobj: 0x320
   __AUTH_CONST.__objc_floatobj: 0x40
-  __AUTH_CONST.__auth_got: 0x2ba8
+  __AUTH_CONST.__auth_got: 0x2bb0
   __AUTH.__objc_data: 0x8ae8
   __AUTH.__data: 0x330
   __DATA.__objc_ivar: 0x3ef4

   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
   Functions: 29679
-  Symbols:   48536
-  CStrings:  22087
+  Symbols:   48537
+  CStrings:  22091
 
Symbols:
+ _PLIsCanonicalUUIDString
Functions:
~ -[PLAssetsdResourceService updateInternalResourcePath:objectURI:sandboxExtension:reply:] : 1368 -> 1620
~ +[PLAssetsdResourceService(Internal) reconnectResource:atURL:error:] : 508 -> 776
~ _PLModelMigrationActionRegistration_27 : 2420 -> 2432
~ -[PLModelMigrationAction_RelocateUBFOriginalResourceTypes relocateResource:] : 3512 -> 4840
CStrings:
+ "%{public}sOpening %@ for reconnect failed with error %@"
+ "%{public}sRefusing to bind a resource to a path the client can't read"
+ "%{public}sRelocateUBFOriginalResourceTypes: skipping resource whose move would escape the library on asset %{public}@"
+ "%{public}sRelocateUBFOriginalResourceTypes: skipping resource with non-canonical asset uuid"
+ "Reconnect attempt failed because path is not a file"
- "%{public}sGet file size for %@ failed with error %@"
```
