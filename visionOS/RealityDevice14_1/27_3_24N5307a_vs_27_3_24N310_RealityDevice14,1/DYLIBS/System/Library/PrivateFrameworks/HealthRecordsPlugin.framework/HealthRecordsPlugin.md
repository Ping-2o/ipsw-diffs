## HealthRecordsPlugin

> `/System/Library/PrivateFrameworks/HealthRecordsPlugin.framework/HealthRecordsPlugin`

```diff

-7027.2.19.5.2
-  __TEXT.__text: 0xd5f48
-  __TEXT.__objc_methlist: 0x7a9c
+7027.2.19.5.3
+  __TEXT.__text: 0xd65f0
+  __TEXT.__objc_methlist: 0x7ab4
   __TEXT.__const: 0xfb0
   __TEXT.__cstring: 0x9cdf
-  __TEXT.__oslogstring: 0x10ae7
+  __TEXT.__oslogstring: 0x10be7
   __TEXT.__gcc_except_tab: 0x1970
   __TEXT.__ustring: 0x7e
   __TEXT.__swift5_typeref: 0x7b9

   __TEXT.__swift_as_ret: 0x60
   __TEXT.__swift_as_cont: 0xc4
   __TEXT.__swift5_protos: 0x18
-  __TEXT.__unwind_info: 0x2f20
-  __TEXT.__eh_frame: 0x1458
+  __TEXT.__unwind_info: 0x2f10
+  __TEXT.__eh_frame: 0x13f8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x9f8
+  __DATA_CONST.__const: 0x9d8
   __DATA_CONST.__objc_classlist: 0x468
   __DATA_CONST.__objc_catlist: 0x120
   __DATA_CONST.__objc_protolist: 0x138
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5480
+  __DATA_CONST.__objc_selrefs: 0x5490
   __DATA_CONST.__objc_protorefs: 0x30
   __DATA_CONST.__objc_superrefs: 0x2d8
   __DATA_CONST.__objc_arraydata: 0x150
   __DATA_CONST.__got: 0x1468
-  __AUTH_CONST.__const: 0x4628
+  __AUTH_CONST.__const: 0x4658
   __AUTH_CONST.__cfstring: 0x6940
   __AUTH_CONST.__objc_const: 0xbb48
-  __AUTH_CONST.__objc_intobj: 0x4f8
+  __AUTH_CONST.__objc_intobj: 0x510
   __AUTH_CONST.__objc_doubleobj: 0x20
   __AUTH_CONST.__objc_arrayobj: 0x108
   __AUTH_CONST.__objc_dictobj: 0x50

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 4016
-  Symbols:   5707
-  CStrings:  1847
+  Functions: 4018
+  Symbols:   5710
+  CStrings:  1850
 
Symbols:
+ +[HDClinicalDeletedAccountSyncEntity _isOlderVersionTombstone:]
+ +[HDClinicalDeletedAccountSyncEntity _resetExtractionStateForAccountsWithSyncIdentifiers:profile:]
+ ___98+[HDClinicalDeletedAccountSyncEntity _resetExtractionStateForAccountsWithSyncIdentifiers:profile:]_block_invoke
+ ___block_descriptor_48_e8_32s_e25_B16?0"<HDSyncCodable>"8l
- ___block_descriptor_40_e25_B16?0"<HDSyncCodable>"8l
CStrings:
+ "%{public}@ failed to look up accounts after ignoring tombstones: %{public}@"
+ "%{public}@ failed to reset extracted row ID for account %{public}@: %{public}@"
+ "%{public}@ ignoring tombstone from older build (version %d, reason %ld) for sync identifier %{public}@"
```
