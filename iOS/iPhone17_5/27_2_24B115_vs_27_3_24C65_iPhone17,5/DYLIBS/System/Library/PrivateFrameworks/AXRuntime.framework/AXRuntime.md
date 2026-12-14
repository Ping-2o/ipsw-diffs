## AXRuntime

> `/System/Library/PrivateFrameworks/AXRuntime.framework/AXRuntime`

```diff

-3245.8.9.0.0
-  __TEXT.__text: 0x4ea24
-  __TEXT.__objc_methlist: 0x396c
-  __TEXT.__const: 0x458
+3245.8.25.0.0
+  __TEXT.__text: 0x4f938
+  __TEXT.__objc_methlist: 0x39b8
+  __TEXT.__const: 0x468
   __TEXT.__dlopen_cstrs: 0x303
-  __TEXT.__gcc_except_tab: 0xbbc
-  __TEXT.__oslogstring: 0x1792
-  __TEXT.__cstring: 0x5d92
+  __TEXT.__gcc_except_tab: 0xc20
+  __TEXT.__oslogstring: 0x1854
+  __TEXT.__cstring: 0x5db7
   __TEXT.__ustring: 0x4
-  __TEXT.__unwind_info: 0x13c8
+  __TEXT.__unwind_info: 0x13f8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x12c0
+  __DATA_CONST.__const: 0x12e8
   __DATA_CONST.__objc_classlist: 0xe8
   __DATA_CONST.__objc_catlist: 0x48
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2448
+  __DATA_CONST.__objc_selrefs: 0x2480
   __DATA_CONST.__objc_superrefs: 0xa8
-  __DATA_CONST.__objc_arraydata: 0xc0
-  __DATA_CONST.__got: 0x2e0
-  __AUTH_CONST.__const: 0xba8
-  __AUTH_CONST.__cfstring: 0x5120
-  __AUTH_CONST.__objc_const: 0x3a28
-  __AUTH_CONST.__objc_intobj: 0x1668
-  __AUTH_CONST.__objc_arrayobj: 0x90
+  __DATA_CONST.__objc_arraydata: 0xc8
+  __DATA_CONST.__got: 0x2e8
+  __AUTH_CONST.__const: 0xbe8
+  __AUTH_CONST.__cfstring: 0x5160
+  __AUTH_CONST.__objc_const: 0x3a30
+  __AUTH_CONST.__objc_intobj: 0x1698
+  __AUTH_CONST.__objc_arrayobj: 0xa8
   __AUTH_CONST.__objc_doubleobj: 0x20
-  __AUTH_CONST.__auth_got: 0xab8
+  __AUTH_CONST.__auth_got: 0xae8
   __AUTH.__objc_data: 0x640
   __DATA.__objc_ivar: 0x240
-  __DATA.__data: 0x880
-  __DATA.__bss: 0x310
+  __DATA.__data: 0x8d0
+  __DATA.__bss: 0x350
   __DATA.__common: 0x30
   __DATA_DIRTY.__objc_data: 0x2d0
-  __DATA_DIRTY.__data: 0x90
-  __DATA_DIRTY.__bss: 0x2e8
+  __DATA_DIRTY.__data: 0x50
+  __DATA_DIRTY.__bss: 0x2d8
   __DATA_DIRTY.__common: 0x10
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libAccessibility.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 1659
-  Symbols:   3263
-  CStrings:  963
+  Functions: 1670
+  Symbols:   3291
+  CStrings:  969
 
Symbols:
+ +[AXClientSideValueTransformer displayIdForSystemDisplayIdentifier:]
+ +[AXUIElement _uiElementAtCoordinate:forApplication:contextId:displayId:allowSameProcess:coordinateIsInHostedCoordinates:hitTestType:prefetchAttributes:]
+ +[AXUIElement uiElementAtCoordinate:displayId:allowSameProcess:prefetchAttributes:]
+ -[AXElement convertPath:frame:fromContextId:displayId:]
+ -[AXUIElement prefetchCachedAttributes]
+ GCC_except_table1006
+ GCC_except_table1190
+ GCC_except_table1192
+ GCC_except_table1346
+ GCC_except_table1349
+ GCC_except_table1378
+ GCC_except_table1395
+ GCC_except_table1410
+ GCC_except_table1488
+ GCC_except_table1516
+ GCC_except_table1563
+ GCC_except_table1624
+ GCC_except_table1633
+ GCC_except_table175
+ GCC_except_table178
+ GCC_except_table192
+ GCC_except_table194
+ GCC_except_table249
+ GCC_except_table250
+ GCC_except_table268
+ GCC_except_table277
+ GCC_except_table286
+ GCC_except_table358
+ GCC_except_table360
+ GCC_except_table374
+ GCC_except_table462
+ GCC_except_table468
+ GCC_except_table533
+ GCC_except_table553
+ GCC_except_table60
+ GCC_except_table680
+ GCC_except_table686
+ GCC_except_table76
+ GCC_except_table774
+ GCC_except_table779
+ GCC_except_table783
+ GCC_except_table793
+ GCC_except_table794
+ GCC_except_table795
+ GCC_except_table796
+ GCC_except_table852
+ GCC_except_table858
+ GCC_except_table933
+ GCC_except_table940
+ GCC_except_table944
+ GCC_except_table946
+ GCC_except_table970
+ _AXBoundingRectForPoints
+ _AXConvertPointsFromHostedCoordinates
+ _AXLogSubsystem
+ _AXRuntimeLogAttributeCacheTracing.log
+ _AXRuntimeLogAttributeCacheTracing.onceToken
+ _CFArrayGetFirstIndexOfValue
+ _CFDictionaryContainsKey
+ _CFDictionaryCreateMutableCopy
+ _CFStringCreateWithCString
+ __AXCurrentProcessName.onceToken
+ __AXCurrentProcessName.processName
+ __AXPushNotificationToSystemForBroadcast.broadcast_queue
+ __AXPushNotificationToSystemForBroadcast.registerOnce
+ __AXResolvePairedDisplayId
+ ___55-[AXElement convertPath:frame:fromContextId:displayId:]_block_invoke
+ ___55-[AXElement convertPath:frame:fromContextId:displayId:]_block_invoke_2
+ ___AXRuntimeLogAttributeCacheTracing_block_invoke
+ ____AXCurrentProcessName_block_invoke
+ ____AXPushNotificationToSystemForBroadcast_block_invoke
+ ____AXPushNotificationToSystemForBroadcast_block_invoke_2
+ ___block_descriptor_40_e8_32bs_e32_B32?0"AXRemoteElement"8Q16^B24ls32l8
+ ___block_descriptor_40_e8_32s_e33_v44?0i8^{CGPoint=dd}12Q20Q28^B36ls32l8
+ ___block_descriptor_56_e8_32r_e33_v44?0i8^{CGPoint=dd}12Q20Q28^B36lr32l8
+ _displayIdForSystemDisplayIdentifier:.DisplayIDsBySystemDisplayIdentifier
+ _displayIdForSystemDisplayIdentifier:.DisplayIDsLock
+ _getprogname
+ _kAXProcessNameKey
+ _kAXSenderPidKey
+ _os_log_create
- GCC_except_table1184
- GCC_except_table1336
- GCC_except_table1339
- GCC_except_table1368
- GCC_except_table1385
- GCC_except_table1400
- GCC_except_table1478
- GCC_except_table1506
- GCC_except_table1553
- GCC_except_table1614
- GCC_except_table1622
- GCC_except_table171
- GCC_except_table174
- GCC_except_table180
- GCC_except_table182
- GCC_except_table245
- GCC_except_table246
- GCC_except_table264
- GCC_except_table265
- GCC_except_table282
- GCC_except_table352
- GCC_except_table354
- GCC_except_table370
- GCC_except_table458
- GCC_except_table464
- GCC_except_table529
- GCC_except_table549
- GCC_except_table59
- GCC_except_table676
- GCC_except_table682
- GCC_except_table75
- GCC_except_table769
- GCC_except_table773
- GCC_except_table777
- GCC_except_table787
- GCC_except_table788
- GCC_except_table789
- GCC_except_table790
- GCC_except_table836
- GCC_except_table850
- GCC_except_table925
- GCC_except_table928
- GCC_except_table932
- GCC_except_table938
- GCC_except_table962
- GCC_except_table998
- _AXPushNotificationToSystemForBroadcast.broadcast_queue
- _AXPushNotificationToSystemForBroadcast.registerOnce
- ___49-[AXElement convertPath:fromContextId:displayId:]_block_invoke
- ___AXPushNotificationToSystemForBroadcast_block_invoke
- ___AXPushNotificationToSystemForBroadcast_block_invoke_2
- ___block_descriptor_40_e8_32bs_e15_B32?08Q16^B24ls32l8
- ___block_descriptor_56_e8_32s_e33_v44?0i8^{CGPoint=dd}12Q20Q28^B36ls32l8
CStrings:
+ "Batched point conversion unavailable for context %u, converting %zu points individually"
+ "DynamicTracing"
+ "System display identifier %{public}@ is display %u"
+ "Unable to resolve system display identifier %{public}@"
+ "processName"
+ "senderPid"
```
