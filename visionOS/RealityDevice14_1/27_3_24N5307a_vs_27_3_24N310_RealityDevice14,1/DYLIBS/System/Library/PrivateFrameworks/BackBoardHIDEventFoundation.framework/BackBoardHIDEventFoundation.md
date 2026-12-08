## BackBoardHIDEventFoundation

> `/System/Library/PrivateFrameworks/BackBoardHIDEventFoundation.framework/BackBoardHIDEventFoundation`

```diff

 877.3.10.0.0
-  __TEXT.__text: 0x3edb8
+  __TEXT.__text: 0x3f5c0
   __TEXT.__objc_methlist: 0x22f8
   __TEXT.__const: 0x68c
   __TEXT.__constg_swiftt: 0x1b0

   __TEXT.__swift5_reflstr: 0x12c
   __TEXT.__swift5_fieldmd: 0x1b0
   __TEXT.__swift5_builtin: 0x28
-  __TEXT.__cstring: 0x3471
+  __TEXT.__cstring: 0x3494
   __TEXT.__swift5_types: 0x24
   __TEXT.__swift5_proto: 0x24
   __TEXT.__swift5_mpenum: 0x8
   __TEXT.__swift5_assocty: 0x18
-  __TEXT.__gcc_except_tab: 0x490
-  __TEXT.__oslogstring: 0x34a8
-  __TEXT.__unwind_info: 0xbc8
+  __TEXT.__gcc_except_tab: 0x488
+  __TEXT.__oslogstring: 0x356d
+  __TEXT.__unwind_info: 0xbd0
   __TEXT.__eh_frame: 0x158
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x748
+  __DATA_CONST.__const: 0x768
   __DATA_CONST.__objc_classlist: 0x1b8
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x108

   __DATA_CONST.__objc_superrefs: 0x118
   __DATA_CONST.__objc_arraydata: 0x290
   __DATA_CONST.__got: 0x408
-  __AUTH_CONST.__const: 0x1d28
+  __AUTH_CONST.__const: 0x1d08
   __AUTH_CONST.__cfstring: 0x2b80
   __AUTH_CONST.__objc_const: 0x6100
   __AUTH_CONST.__objc_intobj: 0x3d8

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 1129
-  Symbols:   2447
-  CStrings:  696
+  Functions: 1132
+  Symbols:   2450
+  CStrings:  699
 
Symbols:
+ -[BKEventDeferringEnvironmentGraph _constraintSourcePIDsForPredicateTarget:]
+ -[BKEventDeferringEnvironmentGraph _constraintsForPredicateTarget:selectionPath:]
+ GCC_except_table262
+ GCC_except_table302
+ GCC_except_table359
+ GCC_except_table419
+ GCC_except_table432
+ GCC_except_table437
+ GCC_except_table444
+ GCC_except_table448
+ GCC_except_table695
+ GCC_except_table698
+ GCC_except_table735
+ GCC_except_table784
+ GCC_except_table846
+ GCC_except_table862
+ GCC_except_table896
+ ___block_descriptor_36_e34_B16?0"BKSHIDEventDeferringRule"8l
+ ___block_descriptor_36_e47_B16?0"BKSHIDEventDeferringModalityAssertion"8l
- GCC_except_table261
- GCC_except_table301
- GCC_except_table358
- GCC_except_table418
- GCC_except_table431
- GCC_except_table436
- GCC_except_table443
- GCC_except_table447
- GCC_except_table694
- GCC_except_table697
- GCC_except_table734
- GCC_except_table783
- GCC_except_table845
- GCC_except_table861
- GCC_except_table893
- ___block_descriptor_32_e47_B16?0"BKSHIDEventDeferringModalityAssertion"8l
Functions:
~ -[BKEventDeferringRuleNode sourceTarget] : 172 -> 144
~ -[BKHIDEventDeliveryManager _lock_setDeferringRules:forClientWithPID:] : 208 -> 312
~ -[BKHIDEventDeliveryManager setModalityAssertions:forClientWithPID:] : 184 -> 248
~ ___68-[BKHIDEventDeliveryManager setModalityAssertions:forClientWithPID:]_block_invoke : 560 -> 744
~ -[BKHIDEventDeliveryManager _deferringTargetsForChainPath:] : 628 -> 600
~ ___70-[BKHIDEventDeliveryManager _lock_setDeferringRules:forClientWithPID:]_block_invoke : 660 -> 236
+ ___70-[BKHIDEventDeliveryManager _lock_setDeferringRules:forClientWithPID:]_block_invoke.371
~ ___66-[BKEventDeferringGraph requestSelectionChanges:forClientWithPID:]_block_invoke : 3576 -> 3512
~ -[BKEventDeferringEnvironmentGraph deferringPathForPID:dispatchTarget:returnModalities:returnConstraints:] : 1336 -> 1340
~ -[BKEventDeferringEnvironmentGraph _choosePredicateNodeFromSet:forSelectionPath:] : 1088 -> 1104
~ ___94-[BKEventDeferringEnvironmentGraph _applyConstraintDrivenSelectionForPID:previousConstraints:]_block_invoke.136 : 4400 -> 4408
~ -[BKEventDeferringEnvironmentGraph _latestConstrainedSiblingTargetForTarget:siblingTargets:siblingNodes:predicateTargets:selectionPath:] : 868 -> 1436
~ ___78-[BKEventDeferringEnvironmentGraph _revalidateSelectionAfterRuleChangeForPID:]_block_invoke_2 : 1664 -> 1688
~ -[BKEventDeferringEnvironmentGraph _nodeIsReachableFromSupernode:selectionPath:] : 1668 -> 1660
+ -[BKEventDeferringEnvironmentGraph _constraintsForPredicateTarget:selectionPath:]
~ -[BKEventDeferringEnvironmentGraph _derivedPathForTreeContainingNode:selectionPath:] : 360 -> 364
+ -[BKEventDeferringEnvironmentGraph _constraintSourcePIDsForPredicateTarget:]
CStrings:
+ "B16@?0@\"BKSHIDEventDeferringRule\"8"
+ "constraint %{public}@ ignored: not from pids %{public}@"
+ "latestConstrainedSiblingTargetForTarget: ignoring constraint %{public}@ on %{public}@: not from pids %{public}@"
+ "latestConstrainedSiblingTargetForTarget:%{public}@ (filtered) returning %{public}@"
+ "setDeferringRules: dropping rule with identity pid:%d from pid:%d: %{public}@"
+ "setModalityAssertions: target not owned by submitting pid(%d): %{public}@"
- "  sibling=%{public}@ constraints=%{public}@"
- "latestConstrainedSiblingTargetForTarget: returning %{public}@"
- "latestConstrainedSiblingTargetForTarget: targetTarget=%{public}@ siblings=%{public}@ map=%{public}@"
```
