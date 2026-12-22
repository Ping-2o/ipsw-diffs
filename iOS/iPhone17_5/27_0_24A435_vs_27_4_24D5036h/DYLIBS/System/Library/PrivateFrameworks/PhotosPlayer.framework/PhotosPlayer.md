## PhotosPlayer

> `/System/Library/PrivateFrameworks/PhotosPlayer.framework/PhotosPlayer`

```diff

-912.0.235.0.0
-  __TEXT.__text: 0x2bce0
-  __TEXT.__objc_methlist: 0x42cc
-  __TEXT.__const: 0x1c0
+930.0.120.0.0
+  __TEXT.__text: 0x2b338
+  __TEXT.__objc_methlist: 0x423c
+  __TEXT.__const: 0x180
   __TEXT.__gcc_except_tab: 0x99c
-  __TEXT.__cstring: 0x1087
+  __TEXT.__cstring: 0x104f
   __TEXT.__oslogstring: 0x963
   __TEXT.__ustring: 0x62
-  __TEXT.__unwind_info: 0x1298
+  __TEXT.__unwind_info: 0x1268
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xe80
-  __DATA_CONST.__objc_classlist: 0x1d0
+  __DATA_CONST.__const: 0xe38
+  __DATA_CONST.__objc_classlist: 0x1c0
   __DATA_CONST.__objc_catlist: 0x28
   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2708
+  __DATA_CONST.__objc_selrefs: 0x2688
   __DATA_CONST.__objc_superrefs: 0x188
   __DATA_CONST.__objc_arraydata: 0x168
-  __DATA_CONST.__got: 0x3e8
-  __AUTH_CONST.__const: 0x3c0
-  __AUTH_CONST.__cfstring: 0x14c0
-  __AUTH_CONST.__objc_const: 0x75a0
+  __DATA_CONST.__got: 0x3d8
+  __AUTH_CONST.__const: 0x380
+  __AUTH_CONST.__cfstring: 0x1400
+  __AUTH_CONST.__objc_const: 0x7480
   __AUTH_CONST.__objc_intobj: 0x108
   __AUTH_CONST.__objc_arrayobj: 0x168
   __AUTH_CONST.__objc_doubleobj: 0x20
   __AUTH_CONST.__auth_got: 0x0
   __DATA.__objc_ivar: 0x658
   __DATA.__data: 0x600
-  __DATA.__bss: 0x38
-  __DATA_DIRTY.__objc_data: 0x1220
-  __DATA_DIRTY.__bss: 0x118
+  __DATA.__bss: 0x28
+  __DATA_DIRTY.__objc_data: 0x1180
+  __DATA_DIRTY.__bss: 0x110
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/AVKit.framework/AVKit

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: C91CE1B3-BB9F-3A93-990C-5F6AD49D6D26
-  Functions: 1624
-  Symbols:   3028
-  CStrings:  260
+  UUID: 8CC6B703-80F6-3856-9CF8-E64E1D7BB9E4
+  Functions: 1601
+  Symbols:   2988
+  CStrings:  254
 
Symbols:
+ GCC_except_table1149
+ GCC_except_table1178
+ GCC_except_table1185
+ GCC_except_table1188
+ GCC_except_table1192
+ GCC_except_table1196
+ GCC_except_table1441
+ GCC_except_table1443
+ GCC_except_table1445
+ GCC_except_table1448
+ GCC_except_table1450
+ GCC_except_table1452
+ GCC_except_table1456
+ GCC_except_table1460
+ GCC_except_table1462
+ GCC_except_table1464
+ GCC_except_table1466
+ GCC_except_table1468
+ GCC_except_table1470
+ GCC_except_table1472
+ GCC_except_table1474
+ GCC_except_table1476
+ GCC_except_table1478
+ GCC_except_table1480
+ GCC_except_table1482
+ GCC_except_table1486
+ GCC_except_table1544
+ GCC_except_table1577
+ GCC_except_table1581
+ GCC_except_table1593
+ GCC_except_table186
+ GCC_except_table211
+ GCC_except_table212
+ GCC_except_table216
+ GCC_except_table225
+ GCC_except_table230
+ GCC_except_table251
+ GCC_except_table26
+ GCC_except_table301
+ GCC_except_table320
+ GCC_except_table440
+ GCC_except_table443
+ GCC_except_table450
+ GCC_except_table518
+ GCC_except_table520
+ GCC_except_table557
+ GCC_except_table579
+ GCC_except_table587
+ GCC_except_table644
+ GCC_except_table655
+ GCC_except_table658
+ GCC_except_table688
+ GCC_except_table689
+ GCC_except_table692
+ GCC_except_table696
+ GCC_except_table720
+ GCC_except_table730
+ GCC_except_table740
+ GCC_except_table796
+ GCC_except_table801
+ GCC_except_table806
+ GCC_except_table814
+ GCC_except_table823
+ GCC_except_table825
+ GCC_except_table833
+ GCC_except_table841
+ GCC_except_table846
+ GCC_except_table851
+ GCC_except_table856
+ GCC_except_table863
+ GCC_except_table868
+ GCC_except_table872
+ GCC_except_table874
+ GCC_except_table882
+ GCC_except_table887
+ GCC_except_table891
+ GCC_except_table895
+ GCC_except_table902
+ GCC_except_table913
+ GCC_except_table919
+ GCC_except_table924
+ GCC_except_table962
- +[ISAsset assetForURL:error:]
- +[ISPlayerView setAllowPlayerReuse:]
- +[ISWrappedAVAudioSession sharedPhotosOneUpInstanceWithLoadHandler:]
- +[ISWrappedAVAudioSession sharedPhotosOneUpInstance]
- -[ISVitalityFilter performOutputChanges:]
- -[ISWrappedAVAudioSession setCategory:options:error:]
- -[ISWrappedAVAudioSession unregisterVolumeObserver:]
- -[ISWrappedAVPlayer setDimensionsOfReservedVideoMemory:]
- -[ISWrappedAVPlayer setItemBlendsVideoFrames:]
- -[UIView(PhotosPlayer) is_actionForKey:]
- GCC_except_table1171
- GCC_except_table1221
- GCC_except_table1228
- GCC_except_table1231
- GCC_except_table1235
- GCC_except_table1239
- GCC_except_table14
- GCC_except_table1494
- GCC_except_table1496
- GCC_except_table1498
- GCC_except_table150
- GCC_except_table1501
- GCC_except_table1503
- GCC_except_table1505
- GCC_except_table1509
- GCC_except_table1513
- GCC_except_table1515
- GCC_except_table1517
- GCC_except_table1519
- GCC_except_table1521
- GCC_except_table1523
- GCC_except_table1527
- GCC_except_table1529
- GCC_except_table1531
- GCC_except_table1533
- GCC_except_table1535
- GCC_except_table1539
- GCC_except_table1578
- GCC_except_table1599
- GCC_except_table175
- GCC_except_table176
- GCC_except_table179
- GCC_except_table18
- GCC_except_table180
- GCC_except_table189
- GCC_except_table194
- GCC_except_table265
- GCC_except_table284
- GCC_except_table30
- GCC_except_table411
- GCC_except_table414
- GCC_except_table421
- GCC_except_table489
- GCC_except_table491
- GCC_except_table528
- GCC_except_table550
- GCC_except_table558
- GCC_except_table59
- GCC_except_table615
- GCC_except_table626
- GCC_except_table629
- GCC_except_table630
- GCC_except_table660
- GCC_except_table662
- GCC_except_table663
- GCC_except_table667
- GCC_except_table727
- GCC_except_table737
- GCC_except_table793
- GCC_except_table798
- GCC_except_table803
- GCC_except_table811
- GCC_except_table820
- GCC_except_table822
- GCC_except_table827
- GCC_except_table838
- GCC_except_table840
- GCC_except_table848
- GCC_except_table853
- GCC_except_table860
- GCC_except_table865
- GCC_except_table869
- GCC_except_table871
- GCC_except_table879
- GCC_except_table884
- GCC_except_table888
- GCC_except_table892
- GCC_except_table899
- GCC_except_table910
- GCC_except_table916
- GCC_except_table921
- GCC_except_table960
- _ISCircularEaseOut
- _ISCubicEaseOut
- _ISQuadraticEaseOut
- _ISQuarticEaseOut
- _ISQuinticEaseOut
- _ISSineEaseOut
- _ISStringFromPlaybackState
- _ISStringFromPlayerItemLoadingTarget
- _OBJC_CLASS_$_ISAnimatedImage
- _OBJC_CLASS_$_ISVitalityConstantFilter
- _OBJC_CLASS_$_NSURL
- _OBJC_CLASS_$_PFAnimatedImage
- _OBJC_CLASS_$_PFVideoComplement
- _OBJC_METACLASS_$_ISAnimatedImage
- _OBJC_METACLASS_$_ISVitalityConstantFilter
- _OBJC_METACLASS_$_PFAnimatedImage
- __OBJC_$_CLASS_METHODS_ISAsset
- __OBJC_$_CLASS_METHODS_ISPlayerView
- __OBJC_CLASS_RO_$_ISAnimatedImage
- __OBJC_CLASS_RO_$_ISVitalityConstantFilter
- __OBJC_METACLASS_RO_$_ISAnimatedImage
- __OBJC_METACLASS_RO_$_ISVitalityConstantFilter
- ___46-[ISWrappedAVPlayer setItemBlendsVideoFrames:]_block_invoke
- ___52+[ISWrappedAVAudioSession sharedPhotosOneUpInstance]_block_invoke
- ___52-[ISWrappedAVAudioSession unregisterVolumeObserver:]_block_invoke
- ___68+[ISWrappedAVAudioSession sharedPhotosOneUpInstanceWithLoadHandler:]_block_invoke
- _mainQueue_ISWrappedAVAudioSessionDidLoadOneUpInstance
- _sharedPhotosOneUpInstance.onceToken
- _sharedPhotosOneUpInstance.sharedVideoPlaybackInstance
- _sin
CStrings:
- "Hinting"
- "Hinting Vitality"
- "None"
- "Playback"
- "Playing"
- "Settling"
```
