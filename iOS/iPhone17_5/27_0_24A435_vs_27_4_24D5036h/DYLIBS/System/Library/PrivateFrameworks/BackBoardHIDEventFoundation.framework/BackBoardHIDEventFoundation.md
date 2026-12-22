## BackBoardHIDEventFoundation

> `/System/Library/PrivateFrameworks/BackBoardHIDEventFoundation.framework/BackBoardHIDEventFoundation`

```diff

-877.0.0.0.0
-  __TEXT.__text: 0x3cf8c
-  __TEXT.__objc_methlist: 0x22e8
-  __TEXT.__const: 0x68c
+877.3.10.0.0
+  __TEXT.__text: 0x3e6f4
+  __TEXT.__objc_methlist: 0x22f8
+  __TEXT.__const: 0x684
   __TEXT.__constg_swiftt: 0x1b0
   __TEXT.__swift5_typeref: 0x225
   __TEXT.__swift5_reflstr: 0x12c
   __TEXT.__swift5_fieldmd: 0x1b0
   __TEXT.__swift5_builtin: 0x28
-  __TEXT.__cstring: 0x33af
+  __TEXT.__cstring: 0x3496
   __TEXT.__swift5_types: 0x24
   __TEXT.__swift5_proto: 0x24
   __TEXT.__swift5_mpenum: 0x8
   __TEXT.__swift5_assocty: 0x18
-  __TEXT.__gcc_except_tab: 0x3bc
-  __TEXT.__oslogstring: 0x3308
-  __TEXT.__unwind_info: 0xc30
+  __TEXT.__gcc_except_tab: 0x484
+  __TEXT.__oslogstring: 0x356d
+  __TEXT.__unwind_info: 0xc50
   __TEXT.__eh_frame: 0x158
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x15f8
+  __DATA_CONST.__const: 0x1640
   __DATA_CONST.__objc_classlist: 0x1b8
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x108
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x14a0
+  __DATA_CONST.__objc_selrefs: 0x14c8
   __DATA_CONST.__objc_protorefs: 0x28
   __DATA_CONST.__objc_superrefs: 0x118
   __DATA_CONST.__objc_arraydata: 0x290
   __DATA_CONST.__got: 0x408
-  __AUTH_CONST.__const: 0xb58
-  __AUTH_CONST.__cfstring: 0x2b40
+  __AUTH_CONST.__const: 0xb38
+  __AUTH_CONST.__cfstring: 0x2b80
   __AUTH_CONST.__objc_const: 0x6100
   __AUTH_CONST.__objc_intobj: 0x3d8
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__auth_got: 0x8e8
-  __AUTH.__objc_data: 0x400
+  __AUTH.__objc_data: 0x360
   __AUTH.__data: 0x148
   __DATA.__objc_ivar: 0x468
-  __DATA.__data: 0xca8
-  __DATA.__bss: 0x460
-  __DATA_DIRTY.__objc_data: 0xd70
-  __DATA_DIRTY.__data: 0x118
-  __DATA_DIRTY.__bss: 0x1a0
+  __DATA.__data: 0xca0
+  __DATA.__bss: 0x450
+  __DATA_DIRTY.__objc_data: 0xe10
+  __DATA_DIRTY.__data: 0x120
+  __DATA_DIRTY.__bss: 0x1b0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: E40614A8-22FD-371B-B81F-6CD4A20550AB
-  Functions: 1089
-  Symbols:   2426
-  CStrings:  688
+  UUID: 84EE4534-2E59-31BE-9E5E-05E05897AC4E
+  Functions: 1099
+  Symbols:   2437
+  CStrings:  699
 
Symbols:
+ -[BKEventDeferringEnvironmentGraph _constraintSourcePIDsForPredicateTarget:]
+ -[BKEventDeferringEnvironmentGraph _constraintsForPredicateTarget:selectionPath:]
+ -[BKEventDeferringEnvironmentGraph _derivedPathForTreeContainingNode:selectionPath:]
+ -[BKEventDeferringEnvironmentGraph _grantAuthorizesSelectionForPID:toNode:onSelectionPath:derivedTargets:coveringGrantor:]
+ -[BKEventDeferringEnvironmentGraph _latestConstrainedSiblingTargetForTarget:siblingTargets:siblingNodes:predicateTargets:selectionPath:]
+ -[BKEventDeferringEnvironmentGraph _publishSelectionChangesForReason:]
+ -[BKEventDeferringEnvironmentGraph _targetIsEffectivelySelected:selectionPath:pathIdentifier:derivedTargets:visited:]
+ -[BKEventDeferringEnvironmentGraph _targetsOnPath:]
+ -[BKEventDeferringSelectionPathContainer _assertion:isFromSourcePIDs:]
+ -[BKEventDeferringSelectionPathContainer recordSelectionHistoryForTarget:parentTarget:]
+ GCC_except_table243
+ GCC_except_table283
+ GCC_except_table338
+ GCC_except_table396
+ GCC_except_table409
+ GCC_except_table412
+ GCC_except_table418
+ GCC_except_table421
+ GCC_except_table666
+ GCC_except_table669
+ GCC_except_table704
+ GCC_except_table753
+ GCC_except_table815
+ GCC_except_table831
+ GCC_except_table865
+ ___64-[BKEventDeferringEnvironmentGraph _requestsSortedByGraphDepth:]_block_invoke
+ ___66-[BKEventDeferringGraph requestSelectionChanges:forClientWithPID:]_block_invoke
+ ___76-[BKHIDEventDeliveryManager _lock_requestSelectionChanges:forClientWithPID:]_block_invoke_2
+ ___block_descriptor_36_e34_B16?0"BKSHIDEventDeferringRule"8l
+ ___block_descriptor_36_e47_B16?0"BKSHIDEventDeferringModalityAssertion"8l
+ ___block_descriptor_40_e8_32s_e99_q24?0"BKSHIDEventDeferringSelectionChangeRequest"8"BKSHIDEventDeferringSelectionChangeRequest"16ls32l8
+ ___block_descriptor_44_e8_32s_e52_B16?0"BKSHIDEventDeferringSelectionChangeRequest"8ls32l8
+ ___block_descriptor_77_e8_32s40s48s56r64r_e48_v16?0"BKEventDeferringSelectionPathContainer"8lr56l8s32l8s40l8s48l8r64l8
- -[BKEventDeferringEnvironmentGraph _grantAuthorizesSelectionForPID:toNode:onSelectionPath:]
- -[BKEventDeferringEnvironmentGraph _targetIsEffectivelySelected:selectionPath:pathIdentifier:visited:]
- -[BKEventDeferringSelectionPathContainer latestConstrainedSiblingTargetForTarget:siblingTargets:]
- GCC_except_table241
- GCC_except_table281
- GCC_except_table336
- GCC_except_table394
- GCC_except_table407
- GCC_except_table410
- GCC_except_table416
- GCC_except_table419
- GCC_except_table664
- GCC_except_table667
- GCC_except_table702
- GCC_except_table751
- GCC_except_table812
- GCC_except_table824
- GCC_except_table856
- ___65-[BKEventDeferringGraph requestSelectionChange:forClientWithPID:]_block_invoke
- ___block_descriptor_32_e47_B16?0"BKSHIDEventDeferringModalityAssertion"8l
- ___block_descriptor_44_e8_32s_e54_v24?0"BKEventDeferringEnvironmentGraph"8"NSArray"16ls32l8
- ___block_descriptor_61_e8_32s40s48s_e48_v16?0"BKEventDeferringSelectionPathContainer"8ls32l8s40l8s48l8
CStrings:
+ "B16@?0@\"BKSHIDEventDeferringRule\"8"
+ "[%{public}@ %p] admitted on %lu of %lu selection path(s) (%{public}@)"
+ "[%{public}@ %p] admitted on all %lu selection path(s) (%{public}@)"
+ "[%{public}@ %p] changeSelectionPath(%{public}@) reason:%{public}@  -> %{public}@ -- %{public}@"
+ "[%{public}@ %p] changeSelectionPath(%{public}@) recorded intent below grantor %{public}@ for %{public}@"
+ "[%{public}@ %p] no selection path matched (%{public}@)"
+ "[%{public}@ %p] rejected on all %lu selection path(s) (%{public}@)"
+ "[%{public}@ %p] selection recorded reason:%{public}@ generation: %ld -- deferring chains resolve from this"
+ "constraint %{public}@ ignored: not from pids %{public}@"
+ "latestConstrainedSiblingTargetForTarget: ignoring constraint %{public}@ on %{public}@: not from pids %{public}@"
+ "latestConstrainedSiblingTargetForTarget:%{public}@ (filtered) returning %{public}@"
+ "q24@?0@\"BKSHIDEventDeferringSelectionChangeRequest\"8@\"BKSHIDEventDeferringSelectionChangeRequest\"16"
+ "selection recorded"
+ "selection recorded: target was already selected"
+ "selectionTransaction(%lu request(s))"
+ "setDeferringRules: dropping rule with identity pid:%d from pid:%d: %{public}@"
+ "setModalityAssertions: target not owned by submitting pid(%d): %{public}@"
- "  sibling=%{public}@ constraints=%{public}@"
- "[%{public}@ %p] changeSelectionPath(%{public}@) reason:%{public}@  -> %{public}@ generation: %ld -- %{public}@"
- "[%{public}@ %p] selected (%{public}@)"
- "latestConstrainedSiblingTargetForTarget: returning %{public}@"
- "latestConstrainedSiblingTargetForTarget: targetTarget=%{public}@ siblings=%{public}@ map=%{public}@"
- "success"
```
