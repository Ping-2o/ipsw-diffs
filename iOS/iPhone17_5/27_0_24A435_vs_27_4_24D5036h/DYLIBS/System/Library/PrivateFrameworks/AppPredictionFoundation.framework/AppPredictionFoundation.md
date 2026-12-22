## AppPredictionFoundation

> `/System/Library/PrivateFrameworks/AppPredictionFoundation.framework/AppPredictionFoundation`

```diff

-671.0.2.0.1
-  __TEXT.__text: 0x1e938
-  __TEXT.__objc_methlist: 0x1ff4
+678.2.6.0.2
+  __TEXT.__text: 0x1e9bc
+  __TEXT.__objc_methlist: 0x201c
   __TEXT.__const: 0x430
   __TEXT.__gcc_except_tab: 0x474
-  __TEXT.__cstring: 0x2566
+  __TEXT.__cstring: 0x2580
   __TEXT.__oslogstring: 0x1fed
   __TEXT.__unwind_info: 0x9f0
   __TEXT.__objc_stubs: 0x0

   __DATA_CONST.__objc_catlist: 0x60
   __DATA_CONST.__objc_protolist: 0x50
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x14d0
+  __DATA_CONST.__objc_selrefs: 0x14e8
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0xf8
   __DATA_CONST.__objc_arraydata: 0x20
   __DATA_CONST.__got: 0x318
   __AUTH_CONST.__const: 0x9c0
   __AUTH_CONST.__cfstring: 0x2380
-  __AUTH_CONST.__objc_const: 0x9080
+  __AUTH_CONST.__objc_const: 0x90a0
   __AUTH_CONST.__objc_intobj: 0x48
   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__objc_dictobj: 0x50

   - /System/Library/PrivateFrameworks/ProtocolBuffer.framework/ProtocolBuffer
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 7ABF185F-F1D3-3778-864C-7EF077B5B85B
-  Functions: 1018
-  Symbols:   1795
-  CStrings:  533
+  UUID: 71AA1986-02E7-3753-BA92-E2A8267502D7
+  Functions: 1021
+  Symbols:   1798
+  CStrings:  535
 
Symbols:
+ +[ATXFeatureFlags isAppExclusionsEnabled]
+ +[ATXFeatureFlags isZKWCommuteEnabled]
+ +[ATXPaths appPredictionCacheDirectoryForClientWithIdentifier:]
Functions:
+ +[ATXPaths contextualActionsModelDirectory]
+ +[ATXFeatureFlags isRecentAppsHeuristicEnabled]
+ +[ATXFeatureFlags isAppExclusionsEnabled]
CStrings:
+ "AppExclusions"
+ "zkw_commute"
```
