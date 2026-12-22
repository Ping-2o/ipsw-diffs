## AppStoreDaemon

> `/System/Library/PrivateFrameworks/AppStoreDaemon.framework/AppStoreDaemon`

```diff

-13.0.52.2.1
-  __TEXT.__text: 0x8a8ac
-  __TEXT.__objc_methlist: 0xb494
-  __TEXT.__const: 0x12a8
+13.3.5.2.1
+  __TEXT.__text: 0x8ae88
+  __TEXT.__objc_methlist: 0xb4f4
+  __TEXT.__const: 0x12b8
   __TEXT.__dlopen_cstrs: 0x5b
   __TEXT.__constg_swiftt: 0x1d4
   __TEXT.__swift5_typeref: 0x338
   __TEXT.__swift5_builtin: 0x3c
-  __TEXT.__swift5_reflstr: 0x10b
+  __TEXT.__swift5_reflstr: 0x12b
   __TEXT.__swift5_assocty: 0x18
-  __TEXT.__cstring: 0x58cd
+  __TEXT.__cstring: 0x5937
   __TEXT.__swift5_mpenum: 0x10
-  __TEXT.__swift5_fieldmd: 0x278
+  __TEXT.__swift5_fieldmd: 0x284
   __TEXT.__swift5_proto: 0xfc
   __TEXT.__swift5_types: 0x3c
-  __TEXT.__oslogstring: 0x4d41
-  __TEXT.__gcc_except_tab: 0xb60
-  __TEXT.__unwind_info: 0x2a20
+  __TEXT.__oslogstring: 0x4d70
+  __TEXT.__gcc_except_tab: 0xb6c
+  __TEXT.__unwind_info: 0x2a30
   __TEXT.__eh_frame: 0xa8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x26d8
+  __DATA_CONST.__const: 0x26e0
   __DATA_CONST.__objc_classlist: 0x608
   __DATA_CONST.__objc_catlist: 0x50
   __DATA_CONST.__objc_protolist: 0x210
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x4638
+  __DATA_CONST.__objc_selrefs: 0x4650
   __DATA_CONST.__objc_protorefs: 0x158
   __DATA_CONST.__objc_superrefs: 0x4a8
   __DATA_CONST.__objc_arraydata: 0xc8
   __DATA_CONST.__got: 0x698
   __AUTH_CONST.__const: 0xf68
-  __AUTH_CONST.__cfstring: 0x6cc0
-  __AUTH_CONST.__objc_const: 0x16560
+  __AUTH_CONST.__cfstring: 0x6d60
+  __AUTH_CONST.__objc_const: 0x16630
   __AUTH_CONST.__objc_intobj: 0xc0
   __AUTH_CONST.__objc_dictobj: 0x78
   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__auth_got: 0x7e8
-  __AUTH.__objc_data: 0x16f0
-  __AUTH.__data: 0x28
-  __DATA.__objc_ivar: 0xe00
-  __DATA.__data: 0x1bc8
-  __DATA.__bss: 0x1f90
+  __DATA.__objc_ivar: 0xe10
+  __DATA.__data: 0x198
+  __DATA.__bss: 0xe90
   __DATA_DIRTY.__objc_ivar: 0x18c
-  __DATA_DIRTY.__objc_data: 0x2580
-  __DATA_DIRTY.__data: 0x50
-  __DATA_DIRTY.__bss: 0x290
+  __DATA_DIRTY.__objc_data: 0x3c70
+  __DATA_DIRTY.__data: 0x1aa8
+  __DATA_DIRTY.__bss: 0x1390
   __DATA_DIRTY.__common: 0x168
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: D9C75E75-60BA-3B1B-9C09-FB6E768C83FA
-  Functions: 4702
-  Symbols:   7922
-  CStrings:  1422
+  UUID: 28C563B4-C168-368B-B7CE-F2962C722886
+  Functions: 4714
+  Symbols:   7939
+  CStrings:  1429
 
Symbols:
+ -[ASDApp isHidden]
+ -[ASDAppLedgerItem initWithBundleID:bundleVersion:itemID:versionID:installDate:lastLaunchDate:wasFactoryInstall:]
+ -[ASDAppLedgerItem wasFactoryInstall]
+ -[ASDAppLedgerQuery bundleID]
+ -[ASDAppLedgerQuery itemID]
+ -[ASDAppLedgerQuery setBundleID:]
+ -[ASDAppLedgerQuery setItemID:]
+ -[ASDExtensionRequest _endRequestWithCancelCall:error:]
+ -[ASDExtensionRequest cancelRequestWithError:]
+ -[ASDUpdatePollMetrics evidForBundleID]
+ -[ASDUpdatePollMetrics setEvidForBundleID:]
+ GCC_except_table25
+ GCC_except_table31
+ GCC_except_table35
+ GCC_except_table39
+ GCC_except_table45
+ GCC_except_table49
+ GCC_except_table54
+ GCC_except_table66
+ _ASDUpdateItemMetricsBlockReason
+ _OBJC_IVAR_$_ASDAppLedgerItem._wasFactoryInstall
+ _OBJC_IVAR_$_ASDAppLedgerQuery._bundleID
+ _OBJC_IVAR_$_ASDAppLedgerQuery._itemID
+ _OBJC_IVAR_$_ASDUpdatePollMetrics._evidForBundleID
+ ___55-[ASDExtensionRequest _endRequestWithCancelCall:error:]_block_invoke
+ ___64-[ASDExtensionRequest _onRunQueue_tearDownWithCancelCall:error:]_block_invoke
- -[ASDAppLedgerItem initWithBundleID:bundleVersion:itemID:versionID:installDate:lastLaunchDate:]
- -[ASDExtensionRequest _endRequestWithCancelCall:]
- GCC_except_table24
- GCC_except_table30
- GCC_except_table38
- GCC_except_table44
- GCC_except_table48
- GCC_except_table65
- ___49-[ASDExtensionRequest _endRequestWithCancelCall:]_block_invoke
CStrings:
+ "<%@: %p> bundleID=%@ bundleVersion=%@ itemID=%@ versionID=%@ installDate=%@ lastLaunchDate=%@ wasFactoryInstall=%@"
+ "ASDExtensionRequest cancel request: %{public}@"
+ "DownloadLiveActivity"
+ "FI"
+ "autoUpdateEnabled = %d"
+ "br"
+ "evids"
+ "hidden = 1"
+ "itemID = %@"
+ "{ %@: %@, %@: %@, %@ : [%@], %@ : %@ }"
- "<%@: %p> bundleID=%@ bundleVersion=%@ itemID=%@ versionID=%@ installDate=%@ lastLaunchDate=%@"
- "CrashReporter"
- "{ %@: %@, %@: %@, %@ : [%@] }"
```
