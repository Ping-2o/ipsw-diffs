## IntentsCore

> `/System/Library/PrivateFrameworks/IntentsCore.framework/IntentsCore`

```diff

-4016.0.51.1.102
-  __TEXT.__text: 0x174d4
-  __TEXT.__objc_methlist: 0x10e4
+4016.2.11.0.0
+  __TEXT.__text: 0x17c34
+  __TEXT.__objc_methlist: 0x1124
   __TEXT.__const: 0xa8
   __TEXT.__dlopen_cstrs: 0x4e4
   __TEXT.__gcc_except_tab: 0x564
-  __TEXT.__cstring: 0x234a
+  __TEXT.__cstring: 0x23a2
   __TEXT.__oslogstring: 0x2175
-  __TEXT.__unwind_info: 0x668
+  __TEXT.__unwind_info: 0x678
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xc70
+  __DATA_CONST.__const: 0xc98
   __DATA_CONST.__objc_classlist: 0xd0
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x58
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1158
+  __DATA_CONST.__objc_selrefs: 0x11b0
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x88
   __DATA_CONST.__objc_arraydata: 0x18
-  __DATA_CONST.__got: 0x420
+  __DATA_CONST.__got: 0x430
   __AUTH_CONST.__const: 0xc0
   __AUTH_CONST.__cfstring: 0x640
-  __AUTH_CONST.__objc_const: 0x2350
+  __AUTH_CONST.__objc_const: 0x2380
   __AUTH_CONST.__objc_intobj: 0x18
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__auth_got: 0x0
-  __DATA.__objc_ivar: 0x14c
-  __DATA.__data: 0x420
-  __DATA.__bss: 0xd8
+  __DATA.__objc_ivar: 0x150
+  __DATA.__bss: 0xf0
   __DATA_DIRTY.__objc_data: 0x820
-  __DATA_DIRTY.__bss: 0xa0
+  __DATA_DIRTY.__data: 0x420
+  __DATA_DIRTY.__bss: 0x88
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /System/Library/PrivateFrameworks/SpringBoardServices.framework/SpringBoardServices
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 68075BB3-7409-3A14-B591-500CE10BFD39
-  Functions: 448
-  Symbols:   1127
-  CStrings:  348
+  UUID: FE62F661-12EC-3695-BDE3-238A15DEEC68
+  Functions: 455
+  Symbols:   1141
+  CStrings:  349
 
Symbols:
+ -[INCExtensionConnection _appProtectionBundleIdentifiersForIntent:appInfo:]
+ -[INCExtensionConnection _isAppProtectionChallengeRequiredForBundleIdentifiers:index:completion:]
+ -[INCExtensionProxy _extensionAuditTokenData]
+ -[INCExtensionTransaction _updateCurrentUserActivityForType:intent:intentResponse:intentResponseSenderAuditTokenData:]
+ -[INCExtensionTransactionState initWithType:intent:intentResponse:intentResponseSenderAuditTokenData:userActivities:]
+ -[INCExtensionTransactionState intentResponseSenderAuditTokenData]
+ GCC_except_table196
+ GCC_except_table213
+ GCC_except_table216
+ GCC_except_table239
+ GCC_except_table257
+ GCC_except_table258
+ GCC_except_table265
+ GCC_except_table269
+ GCC_except_table273
+ GCC_except_table280
+ GCC_except_table283
+ GCC_except_table284
+ GCC_except_table286
+ GCC_except_table287
+ GCC_except_table300
+ GCC_except_table319
+ GCC_except_table395
+ GCC_except_table400
+ GCC_except_table403
+ GCC_except_table404
+ GCC_except_table417
+ GCC_except_table440
+ GCC_except_table445
+ _INIsHomeAccessory
+ _OBJC_CLASS_$_NSMutableOrderedSet
+ _OBJC_CLASS_$_NSProcessInfo
+ _OBJC_IVAR_$_INCExtensionTransactionState._intentResponseSenderAuditTokenData
+ ___118-[INCExtensionTransaction _updateCurrentUserActivityForType:intent:intentResponse:intentResponseSenderAuditTokenData:]_block_invoke
+ ___72-[INCIntentDefaultValueProvider loadDefaultValuesWithCompletionHandler:]_block_invoke_6
+ ___97-[INCExtensionConnection _isAppProtectionChallengeRequiredForBundleIdentifiers:index:completion:]_block_invoke
+ ___97-[INCExtensionConnection _isAppProtectionChallengeRequiredForBundleIdentifiers:index:completion:]_block_invoke_2
+ ___block_descriptor_48_e8_32bs40bs_e8_v12?0B8ls32l8s40l8
+ ___block_descriptor_56_e8_32s40s48bs_e41_v24?0"<INCExtensionProxy>"8"NSError"16ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48bs_e30_v24?0"NSNumber"8"NSError"16ls32l8s48l8s40l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e47_v32?0"INIntentResponse"8"NSData"16"NSSet"24ls32l8s40l8s48l8s56l8
+ ___block_descriptor_72_e8_32s40s48s56bs_e5_v8?0ls32l8s56l8s40l8s48l8
+ _class_getSuperclass
+ _object_getClass
- -[INCExtensionTransaction _updateCurrentUserActivityForType:intent:intentResponse:]
- GCC_except_table194
- GCC_except_table207
- GCC_except_table210
- GCC_except_table234
- GCC_except_table252
- GCC_except_table253
- GCC_except_table260
- GCC_except_table264
- GCC_except_table268
- GCC_except_table272
- GCC_except_table275
- GCC_except_table278
- GCC_except_table279
- GCC_except_table281
- GCC_except_table295
- GCC_except_table309
- GCC_except_table388
- GCC_except_table393
- GCC_except_table396
- GCC_except_table397
- GCC_except_table410
- GCC_except_table433
- GCC_except_table438
- ___54-[INCExtensionConnection resumeWithCompletionHandler:]_block_invoke_3
- ___83-[INCExtensionTransaction _updateCurrentUserActivityForType:intent:intentResponse:]_block_invoke
- ___block_descriptor_56_e8_32s40bs48bs_e30_v24?0"NSNumber"8"NSError"16ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40bs48bs_e5_v8?0ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s48bs_e41_v24?0"<INCExtensionProxy>"8"NSError"16ls48l8s32l8s40l8
- ___block_descriptor_64_e8_32s40s48s56bs_e36_v24?0"INIntentResponse"8"NSSet"16ls32l8s40l8s48l8s56l8
CStrings:
+ "-[INCExtensionTransaction _updateCurrentUserActivityForType:intent:intentResponse:intentResponseSenderAuditTokenData:]"
+ "-[INCExtensionTransaction _updateCurrentUserActivityForType:intent:intentResponse:intentResponseSenderAuditTokenData:]_block_invoke"
+ "v12@?0B8"
+ "v32@?0@\"INIntentResponse\"8@\"NSData\"16@\"NSSet\"24"
- "-[INCExtensionTransaction _updateCurrentUserActivityForType:intent:intentResponse:]"
- "-[INCExtensionTransaction _updateCurrentUserActivityForType:intent:intentResponse:]_block_invoke"
- "v24@?0@\"INIntentResponse\"8@\"NSSet\"16"
```
