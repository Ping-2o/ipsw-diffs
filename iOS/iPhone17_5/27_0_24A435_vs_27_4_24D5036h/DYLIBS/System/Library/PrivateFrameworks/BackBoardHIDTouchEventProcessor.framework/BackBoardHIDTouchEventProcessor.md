## BackBoardHIDTouchEventProcessor

> `/System/Library/PrivateFrameworks/BackBoardHIDTouchEventProcessor.framework/BackBoardHIDTouchEventProcessor`

```diff

-877.0.0.0.0
-  __TEXT.__text: 0x5b860
-  __TEXT.__objc_methlist: 0x3a08
+877.3.10.0.0
+  __TEXT.__text: 0x5c944
+  __TEXT.__objc_methlist: 0x3a10
   __TEXT.__const: 0x480
   __TEXT.__constg_swiftt: 0x124
   __TEXT.__swift5_typeref: 0x164

   __TEXT.__swift5_fieldmd: 0xf0
   __TEXT.__swift5_builtin: 0x28
   __TEXT.__swift5_capture: 0x20
-  __TEXT.__cstring: 0x34fd
+  __TEXT.__cstring: 0x3514
   __TEXT.__swift5_types: 0x14
   __TEXT.__swift5_protos: 0x4
-  __TEXT.__gcc_except_tab: 0x562c
-  __TEXT.__oslogstring: 0x47a1
+  __TEXT.__gcc_except_tab: 0x5898
+  __TEXT.__oslogstring: 0x4873
   __TEXT.__ustring: 0xc
-  __TEXT.__unwind_info: 0x1b38
+  __TEXT.__unwind_info: 0x1b88
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1c30
+  __DATA_CONST.__const: 0x1c88
   __DATA_CONST.__objc_classlist: 0x2f8
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x158
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2708
+  __DATA_CONST.__objc_selrefs: 0x2718
   __DATA_CONST.__objc_protorefs: 0x40
   __DATA_CONST.__objc_superrefs: 0x218
   __DATA_CONST.__objc_arraydata: 0x10
   __DATA_CONST.__got: 0x780
-  __AUTH_CONST.__const: 0x860
-  __AUTH_CONST.__cfstring: 0x3ea0
-  __AUTH_CONST.__objc_const: 0xa9c0
+  __AUTH_CONST.__const: 0x880
+  __AUTH_CONST.__cfstring: 0x3ec0
+  __AUTH_CONST.__objc_const: 0xa9e0
   __AUTH_CONST.__objc_intobj: 0x1f8
   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__auth_got: 0x9b8
-  __AUTH.__objc_data: 0xc58
+  __AUTH.__objc_data: 0xc08
   __AUTH.__data: 0xb8
-  __DATA.__objc_ivar: 0x94c
+  __DATA.__objc_ivar: 0x950
   __DATA.__data: 0x1028
   __DATA.__bss: 0x100
   __DATA.__common: 0x1
-  __DATA_DIRTY.__objc_data: 0x11d0
+  __DATA_DIRTY.__objc_data: 0x1220
   __DATA_DIRTY.__bss: 0x50
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 5D6AA00E-BA6B-382A-B5FC-0F6C673B0F19
-  Functions: 1596
-  Symbols:   3993
-  CStrings:  983
+  UUID: 14D8F9B6-5AB0-3841-83EE-73ACEF1BABBB
+  Functions: 1605
+  Symbols:   4010
+  CStrings:  986
 
Symbols:
+ -[BKDirectTouchState _cancelContacts:destinationPredicate:preserveHitTestPolicy:excludingContextIDs:preserveDestinations:]
+ -[BKDirectTouchState _detachedPathLocationsToDeliverThroughTouchDeliveryPolicyCancel:destination:]
+ -[BKDirectTouchState _touchIdentifiersToCancelForTouchDeliveryPolicyInDestination:]
+ -[BKHIDDirectTouchEventProcessor gestureCancelTouchesWithIdentifiers:]
+ -[BKMousePointerController _locked_anyInternalDisplayIsUnblanked]
+ -[BKTouchContactSet contactSetByAddingContactsFromSet:]
+ GCC_except_table1065
+ GCC_except_table1071
+ GCC_except_table1095
+ GCC_except_table1097
+ GCC_except_table1123
+ GCC_except_table1131
+ GCC_except_table1132
+ GCC_except_table1139
+ GCC_except_table1142
+ GCC_except_table1144
+ GCC_except_table1147
+ GCC_except_table1153
+ GCC_except_table1159
+ GCC_except_table1164
+ GCC_except_table1170
+ GCC_except_table1176
+ GCC_except_table1178
+ GCC_except_table1181
+ GCC_except_table1182
+ GCC_except_table1183
+ GCC_except_table1202
+ GCC_except_table1266
+ GCC_except_table1267
+ GCC_except_table1268
+ GCC_except_table1270
+ GCC_except_table1271
+ GCC_except_table1272
+ GCC_except_table1273
+ GCC_except_table1277
+ GCC_except_table1347
+ GCC_except_table1351
+ GCC_except_table1376
+ GCC_except_table1395
+ GCC_except_table1396
+ GCC_except_table1477
+ GCC_except_table1480
+ GCC_except_table1481
+ GCC_except_table1482
+ GCC_except_table1483
+ GCC_except_table1485
+ GCC_except_table1501
+ GCC_except_table169
+ GCC_except_table176
+ GCC_except_table193
+ GCC_except_table198
+ GCC_except_table218
+ GCC_except_table224
+ GCC_except_table228
+ GCC_except_table244
+ GCC_except_table345
+ GCC_except_table386
+ GCC_except_table396
+ GCC_except_table403
+ GCC_except_table413
+ GCC_except_table415
+ GCC_except_table422
+ GCC_except_table424
+ GCC_except_table430
+ GCC_except_table432
+ GCC_except_table442
+ GCC_except_table444
+ GCC_except_table447
+ GCC_except_table520
+ GCC_except_table523
+ GCC_except_table531
+ GCC_except_table539
+ GCC_except_table546
+ GCC_except_table556
+ GCC_except_table558
+ GCC_except_table569
+ GCC_except_table571
+ GCC_except_table580
+ GCC_except_table582
+ GCC_except_table635
+ GCC_except_table650
+ GCC_except_table653
+ GCC_except_table656
+ GCC_except_table663
+ GCC_except_table674
+ GCC_except_table678
+ GCC_except_table682
+ GCC_except_table684
+ GCC_except_table688
+ GCC_except_table692
+ GCC_except_table695
+ GCC_except_table703
+ GCC_except_table706
+ GCC_except_table708
+ GCC_except_table712
+ GCC_except_table720
+ GCC_except_table723
+ GCC_except_table726
+ GCC_except_table729
+ GCC_except_table732
+ GCC_except_table735
+ GCC_except_table737
+ GCC_except_table740
+ GCC_except_table742
+ GCC_except_table745
+ GCC_except_table748
+ GCC_except_table752
+ GCC_except_table757
+ GCC_except_table759
+ GCC_except_table760
+ GCC_except_table767
+ GCC_except_table773
+ GCC_except_table776
+ GCC_except_table778
+ GCC_except_table784
+ GCC_except_table785
+ GCC_except_table787
+ GCC_except_table856
+ GCC_except_table909
+ GCC_except_table936
+ GCC_except_table957
+ GCC_except_table959
+ GCC_except_table961
+ GCC_except_table962
+ GCC_except_table964
+ GCC_except_table982
+ _OBJC_IVAR_$_BKTouchContact._alwaysSendDestinationsNotFoundByHitTest
+ ___140-[BKDirectTouchState _appendSubsetOfHIDCollection:forDestination:toEventPoster:systemGestureIsPossible:pathLocations:initialTouchTimestamp:]_block_invoke
+ ___64-[BKDirectTouchState gestureCancelTouchesWithIdentifiers:count:]_block_invoke
+ ___70-[BKHIDDirectTouchEventProcessor gestureCancelTouchesWithIdentifiers:]_block_invoke
+ ___70-[BKHIDDirectTouchEventProcessor gestureCancelTouchesWithIdentifiers:]_block_invoke_2
+ ___block_descriptor_40_ea8_32s_e24_B16?0"BKTouchContact"8ls32l8
+ ___block_descriptor_48_ea8_32s40s_e17_v16?0"NSArray"8ls32l8s40l8
- -[BKDirectTouchState _cancelContacts:destinationPredicate:preserveHitTestPolicy:excludingContextIDs:]
- GCC_except_table1061
- GCC_except_table1067
- GCC_except_table1091
- GCC_except_table1093
- GCC_except_table1118
- GCC_except_table1119
- GCC_except_table1120
- GCC_except_table1121
- GCC_except_table1127
- GCC_except_table1135
- GCC_except_table1136
- GCC_except_table1143
- GCC_except_table1146
- GCC_except_table1151
- GCC_except_table1152
- GCC_except_table1157
- GCC_except_table1166
- GCC_except_table1171
- GCC_except_table1194
- GCC_except_table1256
- GCC_except_table1257
- GCC_except_table1258
- GCC_except_table1259
- GCC_except_table1260
- GCC_except_table1261
- GCC_except_table1262
- GCC_except_table1263
- GCC_except_table1339
- GCC_except_table1343
- GCC_except_table1368
- GCC_except_table1387
- GCC_except_table1388
- GCC_except_table1463
- GCC_except_table1468
- GCC_except_table1471
- GCC_except_table1473
- GCC_except_table1474
- GCC_except_table1476
- GCC_except_table1492
- GCC_except_table167
- GCC_except_table175
- GCC_except_table192
- GCC_except_table197
- GCC_except_table217
- GCC_except_table223
- GCC_except_table227
- GCC_except_table243
- GCC_except_table344
- GCC_except_table385
- GCC_except_table387
- GCC_except_table397
- GCC_except_table405
- GCC_except_table414
- GCC_except_table420
- GCC_except_table423
- GCC_except_table428
- GCC_except_table431
- GCC_except_table441
- GCC_except_table443
- GCC_except_table445
- GCC_except_table516
- GCC_except_table522
- GCC_except_table526
- GCC_except_table532
- GCC_except_table540
- GCC_except_table554
- GCC_except_table557
- GCC_except_table568
- GCC_except_table570
- GCC_except_table575
- GCC_except_table581
- GCC_except_table633
- GCC_except_table641
- GCC_except_table651
- GCC_except_table655
- GCC_except_table662
- GCC_except_table664
- GCC_except_table676
- GCC_except_table679
- GCC_except_table683
- GCC_except_table686
- GCC_except_table691
- GCC_except_table694
- GCC_except_table696
- GCC_except_table704
- GCC_except_table707
- GCC_except_table709
- GCC_except_table718
- GCC_except_table722
- GCC_except_table724
- GCC_except_table727
- GCC_except_table731
- GCC_except_table733
- GCC_except_table736
- GCC_except_table738
- GCC_except_table741
- GCC_except_table743
- GCC_except_table746
- GCC_except_table751
- GCC_except_table755
- GCC_except_table763
- GCC_except_table764
- GCC_except_table765
- GCC_except_table766
- GCC_except_table777
- GCC_except_table779
- GCC_except_table780
- GCC_except_table852
- GCC_except_table905
- GCC_except_table932
- GCC_except_table946
- GCC_except_table947
- GCC_except_table949
- GCC_except_table952
- GCC_except_table978
CStrings:
+ "(Synth) TDPS said this context should cancel: %{public}@ (touches %{public}@)"
+ "Filtering pathIndex:%d from ctx:%{public}@ because it was cancelled by a gesture"
+ "SystemGestureProcessor"
+ "TDPS said this context should cancel: %{public}@ (touches %{public}@)"
+ "gesture cancel touches with identifiers: %{public}@"
+ "too many touch identifiers passed to GestureCancelTouchesWithIdentifiers (%d)"
- "(Synth) TDPS said this context should cancel: %{public}@"
- "TDPS said this context should cancel: %{public}@"
- "gesture cancelled contact for pathIndex:%d"
```
