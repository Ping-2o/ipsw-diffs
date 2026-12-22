## AXRuntime

> `/System/Library/PrivateFrameworks/AXRuntime.framework/AXRuntime`

```diff

-3240.9.0.0.0
-  __TEXT.__text: 0x4e6dc
-  __TEXT.__objc_methlist: 0x3954
-  __TEXT.__const: 0x458
-  __TEXT.__dlopen_cstrs: 0x31a
-  __TEXT.__gcc_except_tab: 0xba0
-  __TEXT.__oslogstring: 0x16f9
-  __TEXT.__cstring: 0x5dc3
+3245.8.25.0.0
+  __TEXT.__text: 0x4f938
+  __TEXT.__objc_methlist: 0x39b8
+  __TEXT.__const: 0x468
+  __TEXT.__dlopen_cstrs: 0x303
+  __TEXT.__gcc_except_tab: 0xc20
+  __TEXT.__oslogstring: 0x1854
+  __TEXT.__cstring: 0x5db7
   __TEXT.__ustring: 0x4
-  __TEXT.__unwind_info: 0x1390
+  __TEXT.__unwind_info: 0x13f8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1298
+  __DATA_CONST.__const: 0x12e8
   __DATA_CONST.__objc_classlist: 0xe8
   __DATA_CONST.__objc_catlist: 0x48
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2440
+  __DATA_CONST.__objc_selrefs: 0x2480
   __DATA_CONST.__objc_superrefs: 0xa8
-  __DATA_CONST.__objc_arraydata: 0xc0
+  __DATA_CONST.__objc_arraydata: 0xc8
   __DATA_CONST.__got: 0x2e8
-  __AUTH_CONST.__const: 0xbc8
-  __AUTH_CONST.__cfstring: 0x5120
-  __AUTH_CONST.__objc_const: 0x3a28
-  __AUTH_CONST.__objc_intobj: 0x1650
-  __AUTH_CONST.__objc_arrayobj: 0x90
+  __AUTH_CONST.__const: 0xbe8
+  __AUTH_CONST.__cfstring: 0x5160
+  __AUTH_CONST.__objc_const: 0x3a30
+  __AUTH_CONST.__objc_intobj: 0x1698
+  __AUTH_CONST.__objc_arrayobj: 0xa8
   __AUTH_CONST.__objc_doubleobj: 0x20
-  __AUTH_CONST.__auth_got: 0xab0
+  __AUTH_CONST.__auth_got: 0xae8
   __AUTH.__objc_data: 0x640
   __DATA.__objc_ivar: 0x240
-  __DATA.__data: 0x8c0
-  __DATA.__bss: 0x308
+  __DATA.__data: 0x8d0
+  __DATA.__bss: 0x350
   __DATA.__common: 0x30
   __DATA_DIRTY.__objc_data: 0x2d0
   __DATA_DIRTY.__data: 0x50
-  __DATA_DIRTY.__bss: 0x2f8
+  __DATA_DIRTY.__bss: 0x2d8
   __DATA_DIRTY.__common: 0x10
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libAccessibility.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 6A0D8F1C-E84D-3040-90DC-881A282774AF
-  Functions: 1652
-  Symbols:   3258
-  CStrings:  952
+  UUID: 670DA0E7-5283-3A69-A39C-716F83C77F94
+  Functions: 1670
+  Symbols:   3291
+  CStrings:  969
 
Symbols:
+ +[AXClientSideValueTransformer displayIdForSystemDisplayIdentifier:]
+ +[AXUIElement _uiElementAtCoordinate:forApplication:contextId:displayId:allowSameProcess:coordinateIsInHostedCoordinates:hitTestType:prefetchAttributes:]
+ +[AXUIElement uiApplicationAtCoordinate:displayId:]
+ +[AXUIElement uiElementAtCoordinate:displayId:allowSameProcess:prefetchAttributes:]
+ +[AXUIElement uiElementAtCoordinate:forApplication:contextId:displayId:allowSameProcess:coordinateIsInHostedCoordinates:hitTestType:]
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
+ GCC_except_table178
+ GCC_except_table184
+ GCC_except_table186
+ GCC_except_table188
+ GCC_except_table190
+ GCC_except_table192
+ GCC_except_table194
+ GCC_except_table249
+ GCC_except_table250
+ GCC_except_table269
+ GCC_except_table273
+ GCC_except_table286
+ GCC_except_table356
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
+ GCC_except_table793
+ GCC_except_table794
+ GCC_except_table795
+ GCC_except_table796
+ GCC_except_table852
+ GCC_except_table858
+ GCC_except_table933
+ GCC_except_table936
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
+ _QuartzCoreLibraryCore.frameworkLibrary
+ __AXCurrentProcessName.onceToken
+ __AXCurrentProcessName.processName
+ __AXIPCToPidTimedOut
+ __AXPushNotificationToSystemForBroadcast.broadcast_queue
+ __AXPushNotificationToSystemForBroadcast.registerOnce
+ __AXResolvePairedDisplayId
+ ___42-[AXElementFetcher disableEventManagement]_block_invoke
+ ___55-[AXElement convertPath:frame:fromContextId:displayId:]_block_invoke
+ ___55-[AXElement convertPath:frame:fromContextId:displayId:]_block_invoke_2
+ ___AXRuntimeLogAttributeCacheTracing_block_invoke
+ ___AXUIElementRegisterForApplicationDeath_block_invoke_2
+ ___QuartzCoreLibraryCore_block_invoke
+ ____AXCurrentProcessName_block_invoke
+ ____AXPushNotificationToSystemForBroadcast_block_invoke
+ ____AXPushNotificationToSystemForBroadcast_block_invoke_2
+ ___block_descriptor_40_e8_32bs_e32_B32?0"AXRemoteElement"8Q16^B24ls32l8
+ ___block_descriptor_40_e8_32s_e33_v44?0i8^{CGPoint=dd}12Q20Q28^B36ls32l8
+ ___block_descriptor_44_e8_32r_e5_v8?0lr32l8
+ ___block_descriptor_56_e8_32r_e33_v44?0i8^{CGPoint=dd}12Q20Q28^B36lr32l8
+ ___getCADisplayClass_block_invoke
+ _audit_stringQuartzCore
+ _displayIdForSystemDisplayIdentifier:.DisplayIDsBySystemDisplayIdentifier
+ _displayIdForSystemDisplayIdentifier:.DisplayIDsLock
+ _gAXApplicationDeathLock
+ _getCADisplayClass.softClass
+ _getprogname
+ _kAXProcessNameKey
+ _kAXSenderPidKey
+ _os_log_create
+ _os_signpost_id_generate
- GCC_except_table1178
- GCC_except_table1330
- GCC_except_table1333
- GCC_except_table1362
- GCC_except_table1379
- GCC_except_table1393
- GCC_except_table1471
- GCC_except_table1499
- GCC_except_table1546
- GCC_except_table1607
- GCC_except_table1615
- GCC_except_table166
- GCC_except_table169
- GCC_except_table177
- GCC_except_table179
- GCC_except_table181
- GCC_except_table183
- GCC_except_table185
- GCC_except_table240
- GCC_except_table241
- GCC_except_table259
- GCC_except_table260
- GCC_except_table264
- GCC_except_table347
- GCC_except_table349
- GCC_except_table351
- GCC_except_table365
- GCC_except_table453
- GCC_except_table459
- GCC_except_table524
- GCC_except_table545
- GCC_except_table59
- GCC_except_table672
- GCC_except_table678
- GCC_except_table765
- GCC_except_table769
- GCC_except_table773
- GCC_except_table784
- GCC_except_table785
- GCC_except_table786
- GCC_except_table830
- GCC_except_table838
- GCC_except_table919
- GCC_except_table922
- GCC_except_table926
- GCC_except_table930
- GCC_except_table932
- GCC_except_table956
- GCC_except_table992
- _AXPushNotificationToSystemForBroadcast.broadcast_queue
- _AXPushNotificationToSystemForBroadcast.registerOnce
- _FrontBoardServicesLibraryCore.frameworkLibrary
- _NSInternalInconsistencyException
- ___49-[AXElement convertPath:fromContextId:displayId:]_block_invoke
- ___AXPushNotificationToSystemForBroadcast_block_invoke
- ___AXPushNotificationToSystemForBroadcast_block_invoke_2
- ___FrontBoardServicesLibraryCore_block_invoke
- ____displayMonitor_block_invoke
- ___block_descriptor_40_e8_32bs_e15_B32?08Q16^B24ls32l8
- ___block_descriptor_56_e8_32s_e33_v44?0i8^{CGPoint=dd}12Q20Q28^B36ls32l8
- ___getFBSDisplayMonitorClass_block_invoke
- __displayMonitor.DisplayMonitor
- __displayMonitor.onceToken
- _audit_stringFrontBoardServices
- _getFBSDisplayMonitorClass.softClass
CStrings:
+ "!1"
+ "AXAttributeCacheLookup"
+ "AXBatchAttributeIPC"
+ "AXIPCTimeoutToApp"
+ "AXSingleAttributeIPC"
+ "Batched point conversion unavailable for context %u, converting %zu points individually"
+ "CADisplay"
+ "Class getCADisplayClass(void)_block_invoke"
+ "DynamicTracing"
+ "System display identifier %{public}@ is display %u"
+ "Unable to resolve system display identifier %{public}@"
+ "attr=%ld"
+ "attr=%ld result=%{public}s"
+ "cachedNull"
+ "count=%ld"
+ "hit"
+ "miss"
+ "pid=%d reason=IPCTimeout"
+ "processName"
+ "senderPid"
+ "softlink:r:path:/System/Library/Frameworks/QuartzCore.framework/QuartzCore"
+ "void *QuartzCoreLibrary(void)"
- "Class getFBSDisplayMonitorClass(void)_block_invoke"
- "FBSDisplayMonitor"
- "attributedString: range offset bsize math error"
- "softlink:r:path:/System/Library/PrivateFrameworks/FrontBoardServices.framework/FrontBoardServices"
- "void *FrontBoardServicesLibrary(void)"
```
