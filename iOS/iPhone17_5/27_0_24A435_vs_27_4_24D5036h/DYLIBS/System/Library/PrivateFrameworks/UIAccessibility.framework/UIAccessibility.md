## UIAccessibility

> `/System/Library/PrivateFrameworks/UIAccessibility.framework/UIAccessibility`

```diff

-3240.9.0.0.0
-  __TEXT.__text: 0x6d22c
-  __TEXT.__objc_methlist: 0x6bf4
-  __TEXT.__const: 0x278
+3245.8.25.0.0
+  __TEXT.__text: 0x6d4c8
+  __TEXT.__objc_methlist: 0x6c74
+  __TEXT.__const: 0x288
   __TEXT.__dlopen_cstrs: 0x266
-  __TEXT.__gcc_except_tab: 0xd94
-  __TEXT.__cstring: 0x7101
-  __TEXT.__oslogstring: 0x2ce3
+  __TEXT.__gcc_except_tab: 0xdc0
+  __TEXT.__cstring: 0x71b9
+  __TEXT.__oslogstring: 0x2e5a
   __TEXT.__ustring: 0x14
-  __TEXT.__unwind_info: 0x1b48
+  __TEXT.__unwind_info: 0x1b88
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x15c8
+  __DATA_CONST.__const: 0x15f0
   __DATA_CONST.__objc_classlist: 0x1e8
   __DATA_CONST.__objc_catlist: 0xa8
   __DATA_CONST.__objc_protolist: 0x88
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5738
+  __DATA_CONST.__objc_selrefs: 0x57a8
   __DATA_CONST.__objc_protorefs: 0x28
   __DATA_CONST.__objc_superrefs: 0x110
   __DATA_CONST.__objc_arraydata: 0x128
-  __DATA_CONST.__got: 0xd50
-  __AUTH_CONST.__const: 0x1268
-  __AUTH_CONST.__cfstring: 0x64e0
+  __DATA_CONST.__got: 0xd58
+  __AUTH_CONST.__const: 0x1248
+  __AUTH_CONST.__cfstring: 0x6560
   __AUTH_CONST.__objc_const: 0x4a10
   __AUTH_CONST.__objc_intobj: 0x4c8
   __AUTH_CONST.__objc_dictobj: 0x78
   __AUTH_CONST.__objc_arrayobj: 0x48
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0xe60
+  __AUTH.__objc_data: 0xe10
   __DATA.__objc_ivar: 0x184
   __DATA.__data: 0x748
-  __DATA.__bss: 0x4d0
+  __DATA.__bss: 0x4c8
   __DATA.__common: 0x18
-  __DATA_DIRTY.__objc_data: 0x4b0
-  __DATA_DIRTY.__bss: 0x238
+  __DATA_DIRTY.__objc_data: 0x500
+  __DATA_DIRTY.__bss: 0x240
   __DATA_DIRTY.__common: 0x264
   - /System/Library/Frameworks/Accessibility.framework/Accessibility
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: A6B3716C-8C01-3104-87F6-18F7F7B1D819
-  Functions: 2622
-  Symbols:   4586
-  CStrings:  1186
+  UUID: 078A2AC4-DEB9-3799-816C-C3BD52196107
+  Functions: 2634
+  Symbols:   4606
+  CStrings:  1195
 
Symbols:
+ -[NSObject(AXAutoscrolling) _accessibilityShouldRetryScrollToBottom]
+ -[NSObject(AXPrivCategory) _accessibilityHintIsInstructional]
+ -[NSObject(AXPrivCategory) _accessibilityOverridesKeyboardObscuring]
+ -[NSObject(AXPrivCategory) _accessibilitySetOverridesKeyboardObscuring:]
+ -[NSObject(AXPrivCategory) _accessibilitySetWatchFaceIdentifier:]
+ -[NSObject(AXPrivCategory) _accessibilityStatusBarIsVerticalAlongWindowEdge]
+ -[NSObject(AXPrivCategory) _accessibilitySystemDisplayIdentifier]
+ -[NSObject(AXPrivCategory) _accessibilityWatchFaceIdentifier]
+ -[UIAccessibilityAutoscrollManager _bottomContentOffset]
+ -[UIAccessibilityAutoscrollManager _scrollToBottomWithRetriesRemaining:]
+ -[UIWindowScene(UIAccessibilityElementTraversal) _accessibilityChildrenByAddingMultitaskingElements:]
+ GCC_except_table1014
+ GCC_except_table1025
+ GCC_except_table1060
+ GCC_except_table1068
+ GCC_except_table1073
+ GCC_except_table1109
+ GCC_except_table1127
+ GCC_except_table1234
+ GCC_except_table1338
+ GCC_except_table1346
+ GCC_except_table1348
+ GCC_except_table1350
+ GCC_except_table1361
+ GCC_except_table1373
+ GCC_except_table1406
+ GCC_except_table1415
+ GCC_except_table1416
+ GCC_except_table1418
+ GCC_except_table1493
+ GCC_except_table1496
+ GCC_except_table1561
+ GCC_except_table1564
+ GCC_except_table1587
+ GCC_except_table1627
+ GCC_except_table1639
+ GCC_except_table1642
+ GCC_except_table1656
+ GCC_except_table1692
+ GCC_except_table1722
+ GCC_except_table1734
+ GCC_except_table1736
+ GCC_except_table1740
+ GCC_except_table1744
+ GCC_except_table1766
+ GCC_except_table1771
+ GCC_except_table1779
+ GCC_except_table1783
+ GCC_except_table1880
+ GCC_except_table1942
+ GCC_except_table1997
+ GCC_except_table2015
+ GCC_except_table2169
+ GCC_except_table2216
+ GCC_except_table2230
+ GCC_except_table2231
+ GCC_except_table2448
+ GCC_except_table2467
+ GCC_except_table249
+ GCC_except_table2557
+ GCC_except_table2568
+ GCC_except_table276
+ GCC_except_table279
+ GCC_except_table294
+ GCC_except_table338
+ GCC_except_table352
+ GCC_except_table374
+ GCC_except_table382
+ GCC_except_table550
+ GCC_except_table677
+ GCC_except_table784
+ GCC_except_table949
+ GCC_except_table983
+ _AXProcessIsWidgetRendererSnapshots
+ _AXUIKeyboardVisibleInputScreenFrame
+ _NSStringFromUIEdgeInsets
+ ___72-[UIAccessibilityAutoscrollManager _scrollToBottomWithRetriesRemaining:]_block_invoke
+ ___NSObjectAccessibility___accessibilityWatchFaceIdentifier
+ ____elementMatchesSearchType_block_invoke
+ ___block_descriptor_40_e8_32s_e5_Q8?0ls32l8
+ ___block_descriptor_72_e8_32s40s_e5_v8?0ls32l8s40l8
+ _class_getImageName
+ _class_getMethodImplementation
+ _kAXMathEquationTrait
- GCC_except_table1013
- GCC_except_table1024
- GCC_except_table1057
- GCC_except_table1065
- GCC_except_table1070
- GCC_except_table1106
- GCC_except_table1123
- GCC_except_table1230
- GCC_except_table1333
- GCC_except_table1341
- GCC_except_table1343
- GCC_except_table1345
- GCC_except_table1356
- GCC_except_table1368
- GCC_except_table1401
- GCC_except_table1410
- GCC_except_table1411
- GCC_except_table1413
- GCC_except_table1488
- GCC_except_table1491
- GCC_except_table1556
- GCC_except_table1559
- GCC_except_table1581
- GCC_except_table1620
- GCC_except_table1632
- GCC_except_table1635
- GCC_except_table1649
- GCC_except_table1685
- GCC_except_table1715
- GCC_except_table1727
- GCC_except_table1729
- GCC_except_table1733
- GCC_except_table1737
- GCC_except_table1759
- GCC_except_table1762
- GCC_except_table1764
- GCC_except_table1772
- GCC_except_table1871
- GCC_except_table1933
- GCC_except_table1988
- GCC_except_table2006
- GCC_except_table2160
- GCC_except_table2207
- GCC_except_table2213
- GCC_except_table2221
- GCC_except_table2436
- GCC_except_table2455
- GCC_except_table248
- GCC_except_table2545
- GCC_except_table2556
- GCC_except_table275
- GCC_except_table278
- GCC_except_table293
- GCC_except_table337
- GCC_except_table351
- GCC_except_table373
- GCC_except_table381
- GCC_except_table549
- GCC_except_table676
- GCC_except_table783
- GCC_except_table948
- GCC_except_table982
- ___64-[NSObject(AXPrivCategory) _accessibilityWatchAutoSpeakElements]_block_invoke
- ___block_descriptor_48_e8_32bs_e8_B16?08ls32l8
CStrings:
+ "%p-_axCustomActions"
+ "(none)"
+ "Failed to install NSObjectAccessibility; accessibility bundles will call missing NSObject methods. Resolved class: %{public}@ image: %{public}s"
+ "Hit testing for Dwell Control, so only elements it can highlight are eligible"
+ "Q8@?0"
+ "UIAccessibilityStorageKeyOverridesKeyboardObscuring"
+ "_renderingEnvironment.systemDisplayIdentifier"
+ "autoscroll reached end in direction %lu at %{public}@, inset %{public}@: %@"
+ "cannot scroll to bottom, no autoscroll target was set"
+ "id  _Nullable UIAccessibilityGetKeyboardLayoutStar(void)"
+ "id  _Nullable _massageNotificationDataBeforePost(UIAccessibilityNotifications, __strong id _Nullable)"
+ "scrolling to bottom %{public}@ from %{public}@, content size %{public}@, %ld retries left: %@"
+ "statusBarOrientation"
- "auto speak element at slot: %@, face: %@"
- "id UIAccessibilityGetKeyboardLayoutStar(void)"
- "id _massageNotificationDataBeforePost(UIAccessibilityNotifications, __strong id)"
- "total auto speak elements: %@"
```
