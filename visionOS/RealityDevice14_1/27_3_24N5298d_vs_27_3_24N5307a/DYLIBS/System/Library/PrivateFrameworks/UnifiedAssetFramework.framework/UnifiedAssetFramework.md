## UnifiedAssetFramework

> `/System/Library/PrivateFrameworks/UnifiedAssetFramework.framework/UnifiedAssetFramework`

```diff

-3610.12.1.0.0
-  __TEXT.__text: 0x7b610
-  __TEXT.__objc_methlist: 0x36e8
+3610.12.3.0.0
+  __TEXT.__text: 0x7b92c
+  __TEXT.__objc_methlist: 0x3700
   __TEXT.__const: 0x1a8
   __TEXT.__constg_swiftt: 0x48
   __TEXT.__swift5_typeref: 0x67
   __TEXT.__swift5_reflstr: 0x9
   __TEXT.__swift5_fieldmd: 0x1c
-  __TEXT.__cstring: 0xb6e2
-  __TEXT.__oslogstring: 0xf19a
+  __TEXT.__cstring: 0xb741
+  __TEXT.__oslogstring: 0xf204
   __TEXT.__swift5_types: 0x4
   __TEXT.__gcc_except_tab: 0xe08
-  __TEXT.__unwind_info: 0x1230
+  __TEXT.__unwind_info: 0x1238
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_classlist: 0x1b0
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2668
+  __DATA_CONST.__objc_selrefs: 0x2678
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0xf0
   __DATA_CONST.__objc_arraydata: 0x128

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  Functions: 1525
-  Symbols:   2793
-  CStrings:  2156
+  Functions: 1527
+  Symbols:   2795
+  CStrings:  2160
 
Symbols:
+ +[UAFCommonUtilities acquireRunningBoardAssertion:]
+ +[UAFCommonUtilities releaseRunningBoardAssertion:]
CStrings:
+ "%s Error invalidating RB assertion: %{public}@"
+ "%s Unable to acquire RB assertion '%{public}@': %{public}@"
+ "+[UAFCommonUtilities acquireRunningBoardAssertion:]"
+ "+[UAFCommonUtilities releaseRunningBoardAssertion:]"
+ "UAF asset set lock"
+ "UAFAssetAccess"
- "FinishTaskUninterruptable"
- "com.apple.common"
```
