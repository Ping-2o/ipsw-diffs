## QuartzCore

> `/System/Library/Frameworks/QuartzCore.framework/QuartzCore`

```diff

-1223.0.18.0.0
-  __TEXT.__text: 0x3faa60
-  __TEXT.__objc_methlist: 0xbbdc
-  __TEXT.__const: 0x19ba0
+1223.20.10.0.0
+  __TEXT.__text: 0x40a0e8
+  __TEXT.__objc_methlist: 0xbcc4
+  __TEXT.__const: 0x19da0
   __TEXT.__dlopen_cstrs: 0xe0
-  __TEXT.__cstring: 0x29aff
-  __TEXT.__gcc_except_tab: 0x9fa4
-  __TEXT.__oslogstring: 0x132a1
-  __TEXT.__unwind_info: 0x9498
+  __TEXT.__cstring: 0x2a006
+  __TEXT.__gcc_except_tab: 0xa150
+  __TEXT.__oslogstring: 0x14172
+  __TEXT.__unwind_info: 0x9610
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x10c50
+  __DATA_CONST.__const: 0x11740
   __DATA_CONST.__objc_classlist: 0x468
   __DATA_CONST.__objc_catlist: 0x60
   __DATA_CONST.__objc_protolist: 0xd8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5d18
+  __DATA_CONST.__objc_selrefs: 0x5db0
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x4e8
   __DATA_CONST.__objc_arraydata: 0x3d00
-  __DATA_CONST.__got: 0xdd0
-  __AUTH_CONST.__const: 0x185c0
-  __AUTH_CONST.__cfstring: 0x18b80
-  __AUTH_CONST.__objc_const: 0xee38
+  __DATA_CONST.__got: 0xde0
+  __AUTH_CONST.__const: 0x18db0
+  __AUTH_CONST.__cfstring: 0x18ce0
+  __AUTH_CONST.__objc_const: 0xeed8
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__objc_floatobj: 0x20
   __AUTH_CONST.__objc_doubleobj: 0x150
   __AUTH_CONST.__objc_intobj: 0x49b0
   __AUTH_CONST.__objc_dictobj: 0x348
   __AUTH_CONST.__objc_arrayobj: 0x30
-  __AUTH_CONST.__auth_got: 0x2b78
-  __AUTH.__objc_data: 0x1450
+  __AUTH_CONST.__auth_got: 0x2bc0
+  __AUTH.__objc_data: 0x1388
   __AUTH.__data: 0x60
   __DATA.__objc_ivar: 0x754
   __DATA.__data: 0x1450
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0x4680
+  __DATA.__bss: 0x46e8
   __DATA.__common: 0x10
-  __DATA_DIRTY.__objc_data: 0x17c0
+  __DATA_DIRTY.__objc_data: 0x1888
   __DATA_DIRTY.__data: 0x620
-  __DATA_DIRTY.__bss: 0x69a0
+  __DATA_DIRTY.__bss: 0x6a98
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libxml2.2.dylib
-  Functions: 12783
-  Symbols:   19904
-  CStrings:  8601
+  Functions: 12894
+  Symbols:   20057
+  CStrings:  8712
 
Symbols:
+ +[CATransaction(CATransactionPrivate) batchAsynchronously]
+ -[CAContext resizeAnchorContentLayerContextId]
+ -[CAContext resizeAnchorContentLayerRenderId]
+ -[CAContext setDisplayIdChangeHandler:queue:]
+ -[CAContext setResizeAnchorContentLayerContextId:]
+ -[CAContext setResizeAnchorContentLayerRenderId:]
+ -[CADisplay _getSecureIndicatorSteadyDeadlineForType:kind:deadline:]
+ -[CAFrameRateRangeGroup initWithDisplayId:heartbeatRate:minimumFrameDuration:supportsVRR:compatQuantaMode:serverCompatQuantaMode:]
+ -[CALayer(CALayerPrivate) colorMatchSkipPremultiply]
+ -[CALayer(CALayerPrivate) setColorMatchSkipPremultiply:]
+ -[CASDFLayer experimentalCulling]
+ -[CASDFLayer setExperimentalCulling:]
+ -[CASecureIndicatorLayer remainingTimeAsSteadyForDisplay:]
+ -[CASecureIndicatorLayer remainingTimeToSteadyForDisplay:]
+ -[CAWindowServerDisplay apertureRect]
+ -[CAWindowServerDisplay frame]
+ -[CAWindowServerDisplay setApertureRect:]
+ -[CAWindowServerDisplay supportsSILVerificationOnly]
+ -[_CADisplayLinkOverrideAssertion _recordOverriddenLink:]
+ -[_CADisplayLinkOverrideAssertion _restoreDisplayIfInvalidated]
+ GCC_except_table1000
+ GCC_except_table1004
+ GCC_except_table1005
+ GCC_except_table1008
+ GCC_except_table10087
+ GCC_except_table10089
+ GCC_except_table1009
+ GCC_except_table1010
+ GCC_except_table10108
+ GCC_except_table10110
+ GCC_except_table1025
+ GCC_except_table10254
+ GCC_except_table1027
+ GCC_except_table10293
+ GCC_except_table10449
+ GCC_except_table10620
+ GCC_except_table10667
+ GCC_except_table10706
+ GCC_except_table10872
+ GCC_except_table10875
+ GCC_except_table10876
+ GCC_except_table10880
+ GCC_except_table10945
+ GCC_except_table11198
+ GCC_except_table11199
+ GCC_except_table11200
+ GCC_except_table11202
+ GCC_except_table11221
+ GCC_except_table11481
+ GCC_except_table11515
+ GCC_except_table11520
+ GCC_except_table11669
+ GCC_except_table11671
+ GCC_except_table11674
+ GCC_except_table11695
+ GCC_except_table12087
+ GCC_except_table12147
+ GCC_except_table12382
+ GCC_except_table12404
+ GCC_except_table12406
+ GCC_except_table12443
+ GCC_except_table12444
+ GCC_except_table12481
+ GCC_except_table12512
+ GCC_except_table12514
+ GCC_except_table12516
+ GCC_except_table12518
+ GCC_except_table12524
+ GCC_except_table12530
+ GCC_except_table12534
+ GCC_except_table12537
+ GCC_except_table12595
+ GCC_except_table12647
+ GCC_except_table12648
+ GCC_except_table12684
+ GCC_except_table12689
+ GCC_except_table12702
+ GCC_except_table12867
+ GCC_except_table12873
+ GCC_except_table12877
+ GCC_except_table12884
+ GCC_except_table12886
+ GCC_except_table12930
+ GCC_except_table12959
+ GCC_except_table12979
+ GCC_except_table13070
+ GCC_except_table13071
+ GCC_except_table13075
+ GCC_except_table13079
+ GCC_except_table1406
+ GCC_except_table1446
+ GCC_except_table1451
+ GCC_except_table1460
+ GCC_except_table1481
+ GCC_except_table1488
+ GCC_except_table1489
+ GCC_except_table1496
+ GCC_except_table1498
+ GCC_except_table1499
+ GCC_except_table1632
+ GCC_except_table1638
+ GCC_except_table1750
+ GCC_except_table1802
+ GCC_except_table1817
+ GCC_except_table1819
+ GCC_except_table1833
+ GCC_except_table1836
+ GCC_except_table2082
+ GCC_except_table2276
+ GCC_except_table2314
+ GCC_except_table2315
+ GCC_except_table2379
+ GCC_except_table248
+ GCC_except_table2493
+ GCC_except_table2496
+ GCC_except_table2498
+ GCC_except_table2502
+ GCC_except_table2503
+ GCC_except_table2508
+ GCC_except_table2512
+ GCC_except_table2516
+ GCC_except_table2554
+ GCC_except_table2555
+ GCC_except_table2558
+ GCC_except_table2559
+ GCC_except_table2560
+ GCC_except_table2561
+ GCC_except_table2563
+ GCC_except_table2566
+ GCC_except_table2621
+ GCC_except_table2632
+ GCC_except_table2647
+ GCC_except_table2652
+ GCC_except_table2667
+ GCC_except_table2687
+ GCC_except_table2692
+ GCC_except_table2704
+ GCC_except_table2717
+ GCC_except_table2728
+ GCC_except_table274
+ GCC_except_table2748
+ GCC_except_table2753
+ GCC_except_table2765
+ GCC_except_table2767
+ GCC_except_table2777
+ GCC_except_table2783
+ GCC_except_table2802
+ GCC_except_table2807
+ GCC_except_table2819
+ GCC_except_table2821
+ GCC_except_table2832
+ GCC_except_table2851
+ GCC_except_table2856
+ GCC_except_table2868
+ GCC_except_table2871
+ GCC_except_table2931
+ GCC_except_table2985
+ GCC_except_table2994
+ GCC_except_table2997
+ GCC_except_table3001
+ GCC_except_table3022
+ GCC_except_table3025
+ GCC_except_table3040
+ GCC_except_table3052
+ GCC_except_table3056
+ GCC_except_table3059
+ GCC_except_table3066
+ GCC_except_table3069
+ GCC_except_table3078
+ GCC_except_table3081
+ GCC_except_table3091
+ GCC_except_table3094
+ GCC_except_table312
+ GCC_except_table3121
+ GCC_except_table3124
+ GCC_except_table3137
+ GCC_except_table3140
+ GCC_except_table3144
+ GCC_except_table3167
+ GCC_except_table327
+ GCC_except_table330
+ GCC_except_table3619
+ GCC_except_table3624
+ GCC_except_table3683
+ GCC_except_table3691
+ GCC_except_table3706
+ GCC_except_table392
+ GCC_except_table3987
+ GCC_except_table4126
+ GCC_except_table4150
+ GCC_except_table4151
+ GCC_except_table4293
+ GCC_except_table4294
+ GCC_except_table4296
+ GCC_except_table4298
+ GCC_except_table4380
+ GCC_except_table4393
+ GCC_except_table4395
+ GCC_except_table4399
+ GCC_except_table4400
+ GCC_except_table4403
+ GCC_except_table4404
+ GCC_except_table4408
+ GCC_except_table4416
+ GCC_except_table4538
+ GCC_except_table4801
+ GCC_except_table4950
+ GCC_except_table4952
+ GCC_except_table4953
+ GCC_except_table4956
+ GCC_except_table4964
+ GCC_except_table4974
+ GCC_except_table4985
+ GCC_except_table4989
+ GCC_except_table4994
+ GCC_except_table4995
+ GCC_except_table4996
+ GCC_except_table5005
+ GCC_except_table5011
+ GCC_except_table5013
+ GCC_except_table5014
+ GCC_except_table5016
+ GCC_except_table5019
+ GCC_except_table5020
+ GCC_except_table5021
+ GCC_except_table5022
+ GCC_except_table5024
+ GCC_except_table503
+ GCC_except_table5032
+ GCC_except_table5033
+ GCC_except_table5037
+ GCC_except_table5039
+ GCC_except_table504
+ GCC_except_table518
+ GCC_except_table5199
+ GCC_except_table5202
+ GCC_except_table5220
+ GCC_except_table5222
+ GCC_except_table5229
+ GCC_except_table5230
+ GCC_except_table530
+ GCC_except_table534
+ GCC_except_table536
+ GCC_except_table542
+ GCC_except_table547
+ GCC_except_table553
+ GCC_except_table558
+ GCC_except_table560
+ GCC_except_table5625
+ GCC_except_table5626
+ GCC_except_table5638
+ GCC_except_table565
+ GCC_except_table5653
+ GCC_except_table5655
+ GCC_except_table5657
+ GCC_except_table566
+ GCC_except_table5660
+ GCC_except_table5675
+ GCC_except_table5679
+ GCC_except_table568
+ GCC_except_table5684
+ GCC_except_table5714
+ GCC_except_table5715
+ GCC_except_table5719
+ GCC_except_table5728
+ GCC_except_table5730
+ GCC_except_table5734
+ GCC_except_table5750
+ GCC_except_table5751
+ GCC_except_table5752
+ GCC_except_table5757
+ GCC_except_table5759
+ GCC_except_table5761
+ GCC_except_table5763
+ GCC_except_table5764
+ GCC_except_table578
+ GCC_except_table5828
+ GCC_except_table5830
+ GCC_except_table5889
+ GCC_except_table5890
+ GCC_except_table5893
+ GCC_except_table5894
+ GCC_except_table5896
+ GCC_except_table5903
+ GCC_except_table613
+ GCC_except_table6143
+ GCC_except_table618
+ GCC_except_table619
+ GCC_except_table6209
+ GCC_except_table6219
+ GCC_except_table622
+ GCC_except_table6223
+ GCC_except_table6224
+ GCC_except_table6229
+ GCC_except_table6232
+ GCC_except_table6237
+ GCC_except_table624
+ GCC_except_table6248
+ GCC_except_table626
+ GCC_except_table6264
+ GCC_except_table6268
+ GCC_except_table627
+ GCC_except_table6288
+ GCC_except_table6367
+ GCC_except_table6368
+ GCC_except_table6385
+ GCC_except_table6404
+ GCC_except_table6410
+ GCC_except_table6430
+ GCC_except_table6436
+ GCC_except_table6443
+ GCC_except_table6444
+ GCC_except_table6490
+ GCC_except_table6496
+ GCC_except_table6539
+ GCC_except_table6548
+ GCC_except_table6560
+ GCC_except_table662
+ GCC_except_table680
+ GCC_except_table683
+ GCC_except_table6877
+ GCC_except_table6880
+ GCC_except_table6882
+ GCC_except_table6909
+ GCC_except_table6911
+ GCC_except_table6915
+ GCC_except_table6916
+ GCC_except_table6920
+ GCC_except_table6922
+ GCC_except_table6941
+ GCC_except_table6948
+ GCC_except_table6949
+ GCC_except_table7020
+ GCC_except_table7021
+ GCC_except_table7025
+ GCC_except_table7172
+ GCC_except_table734
+ GCC_except_table739
+ GCC_except_table742
+ GCC_except_table751
+ GCC_except_table752
+ GCC_except_table756
+ GCC_except_table761
+ GCC_except_table7631
+ GCC_except_table764
+ GCC_except_table7643
+ GCC_except_table7645
+ GCC_except_table7646
+ GCC_except_table7658
+ GCC_except_table7663
+ GCC_except_table7665
+ GCC_except_table7670
+ GCC_except_table7672
+ GCC_except_table7673
+ GCC_except_table7678
+ GCC_except_table7699
+ GCC_except_table7706
+ GCC_except_table7707
+ GCC_except_table7709
+ GCC_except_table7711
+ GCC_except_table7716
+ GCC_except_table7720
+ GCC_except_table7721
+ GCC_except_table7722
+ GCC_except_table7724
+ GCC_except_table7732
+ GCC_except_table7736
+ GCC_except_table7738
+ GCC_except_table774
+ GCC_except_table7740
+ GCC_except_table7760
+ GCC_except_table7761
+ GCC_except_table777
+ GCC_except_table781
+ GCC_except_table782
+ GCC_except_table7944
+ GCC_except_table7946
+ GCC_except_table809
+ GCC_except_table8167
+ GCC_except_table817
+ GCC_except_table8172
+ GCC_except_table8173
+ GCC_except_table8178
+ GCC_except_table8192
+ GCC_except_table8193
+ GCC_except_table825
+ GCC_except_table830
+ GCC_except_table8309
+ GCC_except_table8311
+ GCC_except_table8319
+ GCC_except_table8357
+ GCC_except_table8360
+ GCC_except_table8361
+ GCC_except_table8364
+ GCC_except_table8366
+ GCC_except_table8367
+ GCC_except_table8369
+ GCC_except_table8370
+ GCC_except_table8371
+ GCC_except_table8374
+ GCC_except_table8383
+ GCC_except_table8385
+ GCC_except_table8386
+ GCC_except_table8387
+ GCC_except_table8388
+ GCC_except_table8394
+ GCC_except_table8421
+ GCC_except_table8425
+ GCC_except_table8426
+ GCC_except_table8427
+ GCC_except_table843
+ GCC_except_table845
+ GCC_except_table852
+ GCC_except_table8547
+ GCC_except_table8549
+ GCC_except_table855
+ GCC_except_table8567
+ GCC_except_table8571
+ GCC_except_table8577
+ GCC_except_table8584
+ GCC_except_table8586
+ GCC_except_table8587
+ GCC_except_table8589
+ GCC_except_table8595
+ GCC_except_table8597
+ GCC_except_table8599
+ GCC_except_table8600
+ GCC_except_table861
+ GCC_except_table8610
+ GCC_except_table8611
+ GCC_except_table8612
+ GCC_except_table8613
+ GCC_except_table8616
+ GCC_except_table8618
+ GCC_except_table8619
+ GCC_except_table8621
+ GCC_except_table8624
+ GCC_except_table8625
+ GCC_except_table8626
+ GCC_except_table8630
+ GCC_except_table8632
+ GCC_except_table8636
+ GCC_except_table8641
+ GCC_except_table8643
+ GCC_except_table8646
+ GCC_except_table865
+ GCC_except_table8663
+ GCC_except_table8666
+ GCC_except_table8670
+ GCC_except_table8673
+ GCC_except_table8674
+ GCC_except_table8676
+ GCC_except_table8680
+ GCC_except_table8692
+ GCC_except_table8700
+ GCC_except_table8701
+ GCC_except_table8703
+ GCC_except_table8706
+ GCC_except_table8707
+ GCC_except_table8709
+ GCC_except_table8717
+ GCC_except_table8719
+ GCC_except_table8721
+ GCC_except_table8725
+ GCC_except_table8727
+ GCC_except_table8728
+ GCC_except_table8729
+ GCC_except_table8730
+ GCC_except_table8732
+ GCC_except_table874
+ GCC_except_table8747
+ GCC_except_table879
+ GCC_except_table8829
+ GCC_except_table8831
+ GCC_except_table8838
+ GCC_except_table8839
+ GCC_except_table8840
+ GCC_except_table8841
+ GCC_except_table8842
+ GCC_except_table8843
+ GCC_except_table8844
+ GCC_except_table8850
+ GCC_except_table8854
+ GCC_except_table8855
+ GCC_except_table8858
+ GCC_except_table8863
+ GCC_except_table8865
+ GCC_except_table8866
+ GCC_except_table8875
+ GCC_except_table8877
+ GCC_except_table8879
+ GCC_except_table8969
+ GCC_except_table8971
+ GCC_except_table8972
+ GCC_except_table8976
+ GCC_except_table8980
+ GCC_except_table8981
+ GCC_except_table8986
+ GCC_except_table8987
+ GCC_except_table8988
+ GCC_except_table8989
+ GCC_except_table8994
+ GCC_except_table8998
+ GCC_except_table9000
+ GCC_except_table9045
+ GCC_except_table9050
+ GCC_except_table9052
+ GCC_except_table9053
+ GCC_except_table921
+ GCC_except_table925
+ GCC_except_table928
+ GCC_except_table931
+ GCC_except_table9381
+ GCC_except_table9390
+ GCC_except_table9393
+ GCC_except_table9394
+ GCC_except_table9395
+ GCC_except_table9396
+ GCC_except_table9397
+ GCC_except_table9401
+ GCC_except_table9402
+ GCC_except_table9405
+ GCC_except_table948
+ GCC_except_table949
+ GCC_except_table9534
+ GCC_except_table9541
+ GCC_except_table9542
+ GCC_except_table9563
+ GCC_except_table9642
+ GCC_except_table9648
+ GCC_except_table9649
+ GCC_except_table9650
+ GCC_except_table9651
+ GCC_except_table9704
+ GCC_except_table9706
+ GCC_except_table971
+ GCC_except_table9719
+ GCC_except_table9723
+ GCC_except_table9749
+ GCC_except_table9750
+ GCC_except_table9751
+ GCC_except_table9753
+ GCC_except_table9755
+ GCC_except_table9757
+ GCC_except_table9758
+ GCC_except_table9762
+ GCC_except_table9763
+ GCC_except_table9764
+ GCC_except_table9768
+ GCC_except_table9770
+ GCC_except_table9771
+ GCC_except_table9772
+ GCC_except_table9774
+ GCC_except_table9778
+ GCC_except_table9790
+ GCC_except_table9792
+ GCC_except_table9802
+ GCC_except_table9804
+ GCC_except_table9805
+ GCC_except_table9807
+ GCC_except_table9808
+ GCC_except_table9809
+ GCC_except_table982
+ GCC_except_table9826
+ GCC_except_table983
+ GCC_except_table9871
+ GCC_except_table989
+ GCC_except_table9893
+ GCC_except_table9894
+ GCC_except_table9898
+ GCC_except_table993
+ GCC_except_table9976
+ GCC_except_table999
+ _CADisplayGetServerCompatQuantaMode
+ _CADisplayGetServerFrameInterval
+ _CARenderDeserializerClearLastError
+ _CARenderDeserializerGetLastError
+ _CARenderServerDebugHeadroomLimit
+ _CA_CFDictionaryGetBoolIfExists
+ _CFAutorelease
+ _CGColorSpaceCreateExtendedLinearized
+ _SILManagerIndicatorRemainingTimeAsSteadyForDisplay
+ _SILManagerIndicatorRemainingTimeToSteadyForDisplay
+ _SILManagerRenderIndicatorToIOSurface
+ _SILManagerSwapEndGetCommitted
+ __XDebugHeadroomLimit
+ __XGetDisplayInfoShmem
+ __XGetSecureIndicatorSteadyDeadline
+ __XRegisterCommitBatch
+ __Z5x_newIN2CA6Render5Fence9BatchInfoEEPT_v
+ __Z5x_newIN2CA7Context14DeferredCommitEEPT_v
+ __ZL22iomfb_pbl_event_wait_f
+ __ZL24iomfb_pbl_event_signal_f
+ __ZL33iomfb_swap_set_post_blend_layer_f
+ __ZL48CASecureIndicatorLayerSteadyDeadlineForIndicatorP8NSStringP9CADisplay35CASecureIndicatorSteadyDeadlineKind
+ __ZN11flatbuffers17FlatBufferBuilder10AddElementItEEvtT_S2_
+ __ZN12_GLOBAL__N_118retain_slot_bufferEjRj
+ __ZN2CA11Transaction18foreach_deleted_idEPFvmjPvEjS1_
+ __ZN2CA11Transaction5FenceD2Ev
+ __ZN2CA11Transaction5Level11free_levelsEPS1_
+ __ZN2CA12WindowServer11IOMFBServer27forward_frame_info_callbackEjPK14__CFDictionaryRKNS0_12IOMFBDisplay9FrameInfoEyyb
+ __ZN2CA12WindowServer12IOMFBDisplay11turn_on_silERKNSt3__15arrayINS0_6SILMgr11RegionStateELm4EEENS1_13SILRenderSeedE
+ __ZN2CA12WindowServer12IOMFBDisplay16fbi_sil_callbackEdPv
+ __ZN2CA12WindowServer12IOMFBDisplay16turn_off_all_silEbPNSt3__15arrayINS0_6SILMgr11RegionStateELm4EEEPbj
+ __ZN2CA12WindowServer12IOMFBDisplay18disable_region_sclEjNS1_13SILSwapReasonE
+ __ZN2CA12WindowServer12IOMFBDisplay18update_framebufferEj
+ __ZN2CA12WindowServer12IOMFBDisplay21update_sil_power_holdEv
+ __ZN2CA12WindowServer12IOMFBDisplay23present_committed_swapsERKNSt3__15arrayINS0_16SILCommittedSwapELm4EEENS1_13SILRenderSeedENS1_13SILSwapReasonE
+ __ZN2CA12WindowServer12IOMFBDisplay23sil_power_hold_callbackEdPv
+ __ZN2CA12WindowServer12IOMFBDisplay25secure_indicator_swap_endEPbdbj
+ __ZN2CA12WindowServer12IOMFBDisplay26acquire_scl_render_surfaceEjjjNS1_13SILRenderSeedE
+ __ZN2CA12WindowServer12IOMFBDisplay28disable_indicator_brightnessEv
+ __ZN2CA12WindowServer12IOMFBDisplay31recompute_server_frame_intervalEv
+ __ZN2CA12WindowServer12IOMFBDisplay38recompute_server_frame_interval_lockedEPKc
+ __ZN2CA12WindowServer6SILMgr15end_swap_regionEPbdbbPNS0_16SILCommittedSwapE
+ __ZN2CA12WindowServer6SILMgr20turn_off_all_regionsEbPNSt3__15arrayINS1_11RegionStateELm4EEEPbPNS0_16SILCommittedSwapEb
+ __ZN2CA12WindowServer6Server22get_display_info_shmemEPNS_6Render6ObjectEPvS5_
+ __ZN2CA12WindowServer6Server23set_frame_info_callbackEU13block_pointerFvjjyyyyjbbbfffyjbyyfbE
+ __ZN2CA12WindowServer6Server36get_secure_indicator_steady_deadlineEPNS_6Render6ObjectEPvS5_
+ __ZN2CA12WindowServer7Display20end_publish_deferralEv
+ __ZN2CA12WindowServer7Display21update_sil_power_holdEv
+ __ZN2CA12WindowServer7Display22begin_publish_deferralEv
+ __ZN2CA12WindowServer7Display23build_display_info_dataERNS0_15DisplayInfoDataE
+ __ZN2CA12WindowServer7Display23set_current_mode_forcedEv
+ __ZN2CA12WindowServer7Display26publish_display_info_stateEv
+ __ZN2CA12WindowServer7Display27set_cursor_behind_indicatorEb
+ __ZN2CA12WindowServerL21release_scl_iosurfaceERP11__IOSurfacejj
+ __ZN2CA19FrameRateArbitrator9arbitrateERNSt3__16vectorI20CAFrameIntervalRangeNS1_9allocatorIS3_EEEEjPKcS9_
+ __ZN2CA19IOMobileFramebuffer12swap_set_sclEjP11__IOSurface6CGRectS3_y
+ __ZN2CA2CG17AccelDataProvider20retain_image_textureERNS0_8RendererEP7CGImage
+ __ZN2CA2CGL11clipped_dodERKNS0_6DrawOpE
+ __ZN2CA2FB11DecoderImpl16intern_atom_nameEPKc
+ __ZN2CA3OGL12MetalContext32create_variable_blur_mip_surfaceEPNS0_7SurfaceENS_6BoundsENS_4RectEjjfbNS0_15VarBlurEdgeModeEbbbb
+ __ZN2CA3OGL3$_48__invokeERNS_4RectEPv
+ __ZN2CA3OGL32compute_variable_blur_parametersEjjRKNS_6BoundsEfffbb
+ __ZN2CA3OGL7Context32create_variable_blur_mip_surfaceEPNS0_7SurfaceENS_6BoundsENS_4RectEjjfbNS0_15VarBlurEdgeModeEbbbb
+ __ZN2CA3OGLL17merge_end_alignedEffffffRKNS_4Vec2IfEES4_S4_S4_jjf
+ __ZN2CA6Render10ImageQueue22discard_snapshot_cacheEv
+ __ZN2CA6Render12_GLOBAL__N_122ResizeAnchorDependence3runEPNS0_6UpdateEdPNS0_6HandleEb
+ __ZN2CA6Render12_GLOBAL__N_122ResizeAnchorDependenceD0Ev
+ __ZN2CA6Render12_GLOBAL__N_122ResizeAnchorDependenceD1Ev
+ __ZN2CA6Render12_GLOBAL__N_134tear_down_resize_anchor_dependenceEPNS0_6Handle10DependenceE
+ __ZN2CA6Render13BackdropGroup10invalidateEPKNS_5ShapeE
+ __ZN2CA6Render21encode_add_input_timeEPNS0_7EncoderEd
+ __ZN2CA6Render33encode_add_remote_input_mach_timeEPNS0_7EncoderEy
+ __ZN2CA6Render41encode_set_resize_anchor_content_layer_idEPNS0_7EncoderEjm
+ __ZN2CA6Render5Fence18_gated_batch_countE
+ __ZN2CA6Render5Shmem9new_shmemEmj
+ __ZN2CA6Render6Server15remove_callbackEPFvdPvES2_
+ __ZN2CA6Render6Update18fullfill_backdropsEPKNS_5ShapeES4_
+ __ZN2CA6Render7Context27schedule_dependence_removalEPNS0_6Handle10DependenceE
+ __ZN2CA6Render7Context31set_resize_anchor_content_layerEjm
+ __ZN2CA6Render7Context35resolve_resize_anchor_content_layerEPS1_mRN1X3RefINS0_6HandleEEE
+ __ZN2CA6Render7UpdaterL20place_hosted_contentERNS1_11GlobalStateERKNS1_11LocalState0EPNS0_9LayerNodeEPKNS0_9LayerHostEPKNS0_5LayerERKNS_4RectEbRNS_4Vec2IdEEPKNS_4Mat4IdEERSE_
+ __ZN2CA6Render7UpdaterL21content_frame_in_nodeEPNS0_9LayerNodeES3_
+ __ZN2CA6Render7UpdaterL39rebake_container_child_frame_transformsEPNS0_9LayerNodeEbPKNS_4Mat4IdEE
+ __ZN2CA7Context12is_deferringEv
+ __ZN2CA7Context17update_display_idEj
+ __ZN2CA7Context29render_ctx_display_id_changedEPNS_6Render6ObjectEPvS4_
+ __ZN2CA7Context29set_display_id_change_handlerEU13block_pointerFvP9CAContextjEPU28objcproto17OS_dispatch_queue8NSObject
+ __ZN2CA7Context39send_resize_anchor_content_layer_lockedEv
+ __ZN2CA7Display11DisplayLink12should_deferEyyb
+ __ZN2CA7Display15DisplayLinkItem11update_linkEP11__CFRunLoopNS1_14UpdateLinkWaitE
+ __ZN2CA7Display22DisplayInfoStateHolder22new_display_info_stateEjPb
+ __ZN2CA7Display22DisplayInfoStateHolder4readERNS_12WindowServer15DisplayInfoDataE
+ __ZN2CA7Display7Display32timing_server_compat_quanta_modeEv
+ __ZNK2CA12WindowServer12IOMFBDisplay22last_submitted_swap_idEv
+ __ZNK2CA12WindowServer12IOMFBDisplay24sil_needs_blanked_renderEv
+ __ZNK2CA12WindowServer12IOMFBDisplay30supports_sil_verification_onlyEv
+ __ZNK2CA12WindowServer12IOMFBDisplay32secure_indicator_steady_deadlineEj35CASecureIndicatorSteadyDeadlineKindPy
+ __ZNK2CA12WindowServer12IOMFBDisplay7latencyEv
+ __ZNK2CA12WindowServer7Display22last_submitted_swap_idEv
+ __ZNK2CA12WindowServer7Display24sil_needs_blanked_renderEv
+ __ZNK2CA12WindowServer7Display30supports_sil_verification_onlyEv
+ __ZNK2CA12WindowServer7Display32secure_indicator_steady_deadlineEj35CASecureIndicatorSteadyDeadlineKindPy
+ __ZNK2CA12WindowServer7Display7latencyEv
+ __ZNK2CA12WindowServer7Display9is_hdr_vmEv
+ __ZNK2CA2CG11ShadowStyle21expand_content_marginERNS_4RectE
+ __ZNK2CA2CG5Style21expand_content_marginERNS_4RectE
+ __ZNK2CA6Render10ImageQueue12is_protectedEPKNS0_6UpdateE
+ __ZNK2CA6Render10ImageQueue13current_imageEPKNS0_6UpdateE
+ __ZNK2CA6Render9LayerHost19lock_hosted_contextEv
+ __ZNK2CA6Render9LayerHost19observe_hosted_infoEv
+ __ZNK2CA6Render9LayerHost22observe_hosted_contextEv
+ __ZNSt3__111__introsortINS_17_ClassicAlgPolicyERZN2CA3OGL9LayerNode33cull_contained_sdf_element_layersEPNS3_5LayerEPKNS2_6Render8SDFLayerEE3$_0PZNS4_33cull_contained_sdf_element_layersES6_SA_E12ElementFrameLb0EEEvT1_SF_T0_NS_15iterator_traitsISF_E15difference_typeEb
+ __ZNSt3__111__sort_implB9fqn220106INS_17_ClassicAlgPolicyENS_11__wrap_iterIP22CAFrameIntervalRequestEEPFbRKS3_S7_EEEvT0_SA_RT1_
+ __ZNSt3__112__hash_tableINS_17__hash_value_typeIN2CA2FB10ResourceIDEN1X3RefINS2_6Render6ObjectEEEEENS_22__unordered_map_hasherIS4_NS_4pairIKS4_S9_EENS3_14ResourceIDHashENS_8equal_toIS4_EEEENS_21__unordered_map_equalIS4_SE_SH_SF_EENS_9allocatorISE_EEE22__deallocate_node_listB9fqn220106EPNS_16__hash_node_baseIPNS_11__hash_nodeISA_PvEEEE
+ __ZNSt3__127__insertion_sort_incompleteB9fqn220106INS_17_ClassicAlgPolicyERZN2CA3OGL9LayerNode33cull_contained_sdf_element_layersEPNS3_5LayerEPKNS2_6Render8SDFLayerEE3$_0PZNS4_33cull_contained_sdf_element_layersES6_SA_E12ElementFrameEEbT1_SF_T0_
+ __ZNSt3__16__treeIN11flatbuffers6OffsetINS1_6StringEEENS1_17FlatBufferBuilder19StringOffsetCompareENS_9allocatorIS4_EEE12__find_equalB9fqn220106IS4_EENS_4pairIPNS_15__tree_end_nodeIPNS_16__tree_node_baseIPvEEEERSG_EERKT_
+ __ZNSt3__16vectorI22CAFrameIntervalRequestNS_9allocatorIS1_EEE6insertENS_11__wrap_iterIPKS1_EERS6_
+ __ZNSt3__16vectorIPN2CA6Render6HandleENS_9allocatorIS4_EEE9push_backB9fqn220106EOS4_
+ __ZNSt3__17__sort3B9fqn220106INS_17_ClassicAlgPolicyERZN2CA6Render13BackdropGroup15finalize_updateEjbPvE3$_0PNS4_4ItemELi0EEEbT1_SA_SA_T0_
+ __ZNSt3__17__sort5B9fqn220106INS_17_ClassicAlgPolicyERZN2CA3OGL9LayerNode33cull_contained_sdf_element_layersEPNS3_5LayerEPKNS2_6Render8SDFLayerEE3$_0PZNS4_33cull_contained_sdf_element_layersES6_SA_E12ElementFrameLi0EEEvT1_SF_SF_SF_SF_T0_
+ __ZTVN2CA6Render12_GLOBAL__N_122ResizeAnchorDependenceE
+ __ZZ27CADeviceUseDisplayInfoShmemE1b
+ __ZZ27CADeviceUseDisplayInfoShmemE4once
+ __ZZ28CADeviceNeedsFBISILOnPowerOnE1b
+ __ZZ28CADeviceNeedsFBISILOnPowerOnE4once
+ __ZZL28sil_mgr_instance_start_asynchPvjbE18cleanup_registered
+ __ZZL48CASecureIndicatorLayerSteadyDeadlineForIndicatorP8NSStringP9CADisplay35CASecureIndicatorSteadyDeadlineKindE7_before
+ __ZZN2CA12WindowServer12IOMFBDisplay14render_sil_gpuEjRKNS_6Render6Update15SecureIndicatorERKNS1_14SILSwapContextENS1_13SILRenderSeedEbE16warned_no_device
+ __ZZN2CA12WindowServer12IOMFBDisplay20create_scl_iosurfaceEjjE9scl_align
+ __ZZN2CA12WindowServer28render_sil_appearance_to_sclEPvP11__IOSurfaceRKNS0_16SILRenderRequestES1_ybPbE6s_once
+ __ZZN2CA12WindowServer28render_sil_appearance_to_sclEPvP11__IOSurfaceRKNS0_16SILRenderRequestES1_ybPbE7s_queue
+ __ZZN2CA2FB11DecoderImpl16intern_atom_nameEPKcE7_before
+ __ZZN2CA3OGL12MetalContext14FragmentShader4Spec5Image14decode_segmentEPPKcEN4$_128__invokeEPvi
+ __ZZN2CA3OGL13RenderSurface8set_destEfjE7_before
+ __ZZN2CA3OGL9LayerNode33cull_contained_sdf_element_layersEPNS0_5LayerEPKNS_6Render8SDFLayerEENK3$_1clIS8_EEvS3_RT_
+ __ZZN2CA6Render6Update26apply_pending_50hz_cadenceEvE7pattern
+ __ZZNK2CA12WindowServer12IOMFBDisplay32secure_indicator_steady_deadlineEj35CASecureIndicatorSteadyDeadlineKindPyE7_before
+ __ZZNK2CA12WindowServer6SILMgr15steady_deadlineEjjPyE7_before
+ __ZZNK2CA7Display7Display32secure_indicator_steady_deadlineEj35CASecureIndicatorSteadyDeadlineKindPyE7_before
+ __ZZNK2CA7Display7Display32secure_indicator_steady_deadlineEj35CASecureIndicatorSteadyDeadlineKindPyE7_before_0
+ __ZZZ20get_setters_for_typeIN2CA6Render5LayerEERKDavENKUlvE_clEvENUlP7CALayerPKS2_SA_RKNSt3__112basic_stringIcNSB_11char_traitsIcEENSB_9allocatorIcEEEER25ReverseSerializationStateE134_8__invokeES8_SA_SA_SJ_SL_
+ __ZZZ20get_setters_for_typeIN2CA6Render8SDFLayerEERKDavEUb_ENUlP10CASDFLayerPKS2_PKNS1_5LayerERKNSt3__112basic_stringIcNSD_11char_traitsIcEENSD_9allocatorIcEEEER25ReverseSerializationStateE4_8__invokeES7_S9_SC_SL_SN_
+ ___CADeviceNeedsFBISILOnPowerOn_block_invoke
+ ___CADeviceUseDisplayInfoShmem_block_invoke
+ ____ZL21layer_private_presentP20_CAMetalLayerPrivateP15CAMetalDrawableddj_block_invoke_2
+ ____ZN2CA12WindowServer12IOMFBDisplay14render_sil_gpuEjRKNS_6Render6Update15SecureIndicatorERKNS1_14SILSwapContextENS1_13SILRenderSeedEb_block_invoke
+ ____ZN2CA12WindowServer18DebugHeadroomLimitEjfPKc_block_invoke
+ ____ZN2CA12WindowServer28render_sil_appearance_to_sclEPvP11__IOSurfaceRKNS0_16SILRenderRequestES1_ybPb_block_invoke
+ ____ZN2CA12WindowServer6SILMgr34set_first_swap_opacity_forced_zeroEb_block_invoke
+ ____ZN2CA7Context17update_display_idEj_block_invoke
+ ___block_descriptor_40_e8_32o_e33_v16?0r^{?=IIQQQQIBBBfffQIBQQfB}8ls32l8
+ ___block_descriptor_40_e8_32o_e69_v116?0I8I12Q16Q24Q32Q40I48B52B56B60f64f68f72Q76I84B88Q92Q100f108B112ls32l8
+ ___block_descriptor_64_e8_32c66_ZTSNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE_e5_v8?0l
+ ___copy_helper_block_e8_32c66_ZTSNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE
+ ___destroy_helper_block_e8_32c66_ZTSNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE
+ _kCAFilterInputZeroFillEdges
+ _kCASnapshotAlternateLayout
+ _kSILManagerCreationInfoCompositedSILEnabled
+ _objc_retain_x26
+ _os_sync_wait_on_address
+ _os_sync_wake_by_address_all
- -[CAFrameRateRangeGroup initWithHeartbeatRate:minimumFrameDuration:supportsVRR:compatQuantaMode:serverCompatQuantaMode:]
- GCC_except_table10007
- GCC_except_table10009
- GCC_except_table10028
- GCC_except_table10030
- GCC_except_table1013
- GCC_except_table1015
- GCC_except_table10174
- GCC_except_table10213
- GCC_except_table10369
- GCC_except_table10538
- GCC_except_table10585
- GCC_except_table10624
- GCC_except_table10790
- GCC_except_table10793
- GCC_except_table10794
- GCC_except_table10798
- GCC_except_table10862
- GCC_except_table11114
- GCC_except_table11115
- GCC_except_table11116
- GCC_except_table11118
- GCC_except_table11135
- GCC_except_table11394
- GCC_except_table11428
- GCC_except_table11433
- GCC_except_table11582
- GCC_except_table11584
- GCC_except_table11587
- GCC_except_table11608
- GCC_except_table11998
- GCC_except_table12048
- GCC_except_table12281
- GCC_except_table12303
- GCC_except_table12305
- GCC_except_table12330
- GCC_except_table12342
- GCC_except_table12343
- GCC_except_table12380
- GCC_except_table12410
- GCC_except_table12412
- GCC_except_table12418
- GCC_except_table12424
- GCC_except_table12428
- GCC_except_table12489
- GCC_except_table12541
- GCC_except_table12542
- GCC_except_table12578
- GCC_except_table12583
- GCC_except_table12596
- GCC_except_table12761
- GCC_except_table12767
- GCC_except_table12771
- GCC_except_table12778
- GCC_except_table12780
- GCC_except_table12824
- GCC_except_table12870
- GCC_except_table12960
- GCC_except_table12961
- GCC_except_table12965
- GCC_except_table12969
- GCC_except_table1386
- GCC_except_table1426
- GCC_except_table1431
- GCC_except_table1440
- GCC_except_table1461
- GCC_except_table1468
- GCC_except_table1469
- GCC_except_table1476
- GCC_except_table1478
- GCC_except_table1479
- GCC_except_table1612
- GCC_except_table1618
- GCC_except_table1728
- GCC_except_table1780
- GCC_except_table1789
- GCC_except_table1795
- GCC_except_table1797
- GCC_except_table1814
- GCC_except_table2060
- GCC_except_table2254
- GCC_except_table2292
- GCC_except_table2293
- GCC_except_table2357
- GCC_except_table242
- GCC_except_table2471
- GCC_except_table2474
- GCC_except_table2476
- GCC_except_table2481
- GCC_except_table2486
- GCC_except_table2490
- GCC_except_table2494
- GCC_except_table2532
- GCC_except_table2533
- GCC_except_table2536
- GCC_except_table2537
- GCC_except_table2538
- GCC_except_table2539
- GCC_except_table2541
- GCC_except_table2544
- GCC_except_table2577
- GCC_except_table2610
- GCC_except_table2625
- GCC_except_table2630
- GCC_except_table2643
- GCC_except_table2645
- GCC_except_table2670
- GCC_except_table268
- GCC_except_table2682
- GCC_except_table2684
- GCC_except_table2695
- GCC_except_table2726
- GCC_except_table2731
- GCC_except_table2743
- GCC_except_table2745
- GCC_except_table2755
- GCC_except_table2761
- GCC_except_table2780
- GCC_except_table2785
- GCC_except_table2797
- GCC_except_table2799
- GCC_except_table2810
- GCC_except_table2829
- GCC_except_table2834
- GCC_except_table2846
- GCC_except_table2849
- GCC_except_table2908
- GCC_except_table2962
- GCC_except_table2971
- GCC_except_table2974
- GCC_except_table2978
- GCC_except_table2999
- GCC_except_table3002
- GCC_except_table3017
- GCC_except_table3020
- GCC_except_table3029
- GCC_except_table303
- GCC_except_table3033
- GCC_except_table3036
- GCC_except_table3046
- GCC_except_table3054
- GCC_except_table3057
- GCC_except_table306
- GCC_except_table3067
- GCC_except_table3070
- GCC_except_table3097
- GCC_except_table3100
- GCC_except_table3113
- GCC_except_table3116
- GCC_except_table3120
- GCC_except_table3143
- GCC_except_table318
- GCC_except_table3594
- GCC_except_table3599
- GCC_except_table3658
- GCC_except_table3663
- GCC_except_table3678
- GCC_except_table386
- GCC_except_table3952
- GCC_except_table4087
- GCC_except_table4111
- GCC_except_table4112
- GCC_except_table4251
- GCC_except_table4252
- GCC_except_table4254
- GCC_except_table4335
- GCC_except_table4348
- GCC_except_table4350
- GCC_except_table4354
- GCC_except_table4355
- GCC_except_table4358
- GCC_except_table4359
- GCC_except_table4363
- GCC_except_table4368
- GCC_except_table4492
- GCC_except_table4752
- GCC_except_table4892
- GCC_except_table4894
- GCC_except_table4901
- GCC_except_table4902
- GCC_except_table4903
- GCC_except_table4909
- GCC_except_table4911
- GCC_except_table4921
- GCC_except_table4931
- GCC_except_table4936
- GCC_except_table4942
- GCC_except_table4957
- GCC_except_table4959
- GCC_except_table496
- GCC_except_table4960
- GCC_except_table4965
- GCC_except_table4966
- GCC_except_table4967
- GCC_except_table4968
- GCC_except_table497
- GCC_except_table4970
- GCC_except_table4977
- GCC_except_table4978
- GCC_except_table4982
- GCC_except_table4984
- GCC_except_table509
- GCC_except_table511
- GCC_except_table513
- GCC_except_table5144
- GCC_except_table5147
- GCC_except_table5165
- GCC_except_table5167
- GCC_except_table517
- GCC_except_table5174
- GCC_except_table5175
- GCC_except_table533
- GCC_except_table535
- GCC_except_table546
- GCC_except_table549
- GCC_except_table550
- GCC_except_table556
- GCC_except_table5567
- GCC_except_table5569
- GCC_except_table557
- GCC_except_table5570
- GCC_except_table5571
- GCC_except_table5582
- GCC_except_table5597
- GCC_except_table5600
- GCC_except_table5602
- GCC_except_table5605
- GCC_except_table5618
- GCC_except_table5619
- GCC_except_table5649
- GCC_except_table5651
- GCC_except_table5658
- GCC_except_table5659
- GCC_except_table5663
- GCC_except_table567
- GCC_except_table5672
- GCC_except_table5678
- GCC_except_table5694
- GCC_except_table5695
- GCC_except_table5696
- GCC_except_table5701
- GCC_except_table5703
- GCC_except_table5708
- GCC_except_table5772
- GCC_except_table5774
- GCC_except_table5831
- GCC_except_table5832
- GCC_except_table5835
- GCC_except_table5836
- GCC_except_table5838
- GCC_except_table5845
- GCC_except_table603
- GCC_except_table607
- GCC_except_table608
- GCC_except_table6083
- GCC_except_table609
- GCC_except_table612
- GCC_except_table614
- GCC_except_table6149
- GCC_except_table6159
- GCC_except_table616
- GCC_except_table6163
- GCC_except_table6164
- GCC_except_table6169
- GCC_except_table6172
- GCC_except_table6177
- GCC_except_table6188
- GCC_except_table6204
- GCC_except_table6208
- GCC_except_table6228
- GCC_except_table6282
- GCC_except_table6306
- GCC_except_table6307
- GCC_except_table6321
- GCC_except_table6324
- GCC_except_table6349
- GCC_except_table6369
- GCC_except_table6375
- GCC_except_table6383
- GCC_except_table6429
- GCC_except_table6435
- GCC_except_table6438
- GCC_except_table6478
- GCC_except_table6487
- GCC_except_table652
- GCC_except_table670
- GCC_except_table673
- GCC_except_table6812
- GCC_except_table6815
- GCC_except_table6817
- GCC_except_table6844
- GCC_except_table6846
- GCC_except_table6850
- GCC_except_table6851
- GCC_except_table6855
- GCC_except_table6857
- GCC_except_table6876
- GCC_except_table6883
- GCC_except_table6884
- GCC_except_table6891
- GCC_except_table6955
- GCC_except_table6960
- GCC_except_table7106
- GCC_except_table724
- GCC_except_table729
- GCC_except_table730
- GCC_except_table731
- GCC_except_table732
- GCC_except_table745
- GCC_except_table750
- GCC_except_table753
- GCC_except_table755
- GCC_except_table7560
- GCC_except_table7567
- GCC_except_table7571
- GCC_except_table7572
- GCC_except_table7573
- GCC_except_table7574
- GCC_except_table7577
- GCC_except_table7586
- GCC_except_table7591
- GCC_except_table7592
- GCC_except_table7593
- GCC_except_table7598
- GCC_except_table7600
- GCC_except_table7601
- GCC_except_table7606
- GCC_except_table7627
- GCC_except_table763
- GCC_except_table7634
- GCC_except_table7635
- GCC_except_table7637
- GCC_except_table7648
- GCC_except_table7650
- GCC_except_table7652
- GCC_except_table7660
- GCC_except_table7666
- GCC_except_table7668
- GCC_except_table7688
- GCC_except_table7689
- GCC_except_table770
- GCC_except_table771
- GCC_except_table7872
- GCC_except_table7874
- GCC_except_table798
- GCC_except_table803
- GCC_except_table806
- GCC_except_table808
- GCC_except_table8096
- GCC_except_table8101
- GCC_except_table8102
- GCC_except_table8107
- GCC_except_table8121
- GCC_except_table8122
- GCC_except_table821
- GCC_except_table823
- GCC_except_table8236
- GCC_except_table8238
- GCC_except_table8242
- GCC_except_table8246
- GCC_except_table8284
- GCC_except_table8287
- GCC_except_table8288
- GCC_except_table8291
- GCC_except_table8293
- GCC_except_table8294
- GCC_except_table8296
- GCC_except_table8297
- GCC_except_table8298
- GCC_except_table8301
- GCC_except_table8310
- GCC_except_table8312
- GCC_except_table8313
- GCC_except_table8314
- GCC_except_table8321
- GCC_except_table833
- GCC_except_table8348
- GCC_except_table8352
- GCC_except_table8353
- GCC_except_table8354
- GCC_except_table841
- GCC_except_table8473
- GCC_except_table8474
- GCC_except_table8475
- GCC_except_table8476
- GCC_except_table8478
- GCC_except_table8479
- GCC_except_table8484
- GCC_except_table8486
- GCC_except_table8488
- GCC_except_table8491
- GCC_except_table8494
- GCC_except_table8497
- GCC_except_table8498
- GCC_except_table850
- GCC_except_table8501
- GCC_except_table8504
- GCC_except_table8511
- GCC_except_table8513
- GCC_except_table8514
- GCC_except_table8516
- GCC_except_table8522
- GCC_except_table8524
- GCC_except_table8526
- GCC_except_table8527
- GCC_except_table8528
- GCC_except_table8531
- GCC_except_table8537
- GCC_except_table8538
- GCC_except_table8539
- GCC_except_table854
- GCC_except_table8540
- GCC_except_table8543
- GCC_except_table8545
- GCC_except_table8553
- GCC_except_table8556
- GCC_except_table8558
- GCC_except_table8563
- GCC_except_table8568
- GCC_except_table8572
- GCC_except_table8591
- GCC_except_table8594
- GCC_except_table8598
- GCC_except_table8602
- GCC_except_table8608
- GCC_except_table8620
- GCC_except_table8628
- GCC_except_table863
- GCC_except_table8635
- GCC_except_table8647
- GCC_except_table8649
- GCC_except_table8653
- GCC_except_table8655
- GCC_except_table8656
- GCC_except_table8657
- GCC_except_table8658
- GCC_except_table8660
- GCC_except_table8675
- GCC_except_table868
- GCC_except_table8755
- GCC_except_table8757
- GCC_except_table8764
- GCC_except_table8765
- GCC_except_table8766
- GCC_except_table8767
- GCC_except_table8768
- GCC_except_table8769
- GCC_except_table8770
- GCC_except_table8776
- GCC_except_table8780
- GCC_except_table8781
- GCC_except_table8784
- GCC_except_table8789
- GCC_except_table8791
- GCC_except_table8792
- GCC_except_table8801
- GCC_except_table8803
- GCC_except_table8805
- GCC_except_table8894
- GCC_except_table8895
- GCC_except_table8896
- GCC_except_table8897
- GCC_except_table8900
- GCC_except_table8901
- GCC_except_table8905
- GCC_except_table8906
- GCC_except_table8911
- GCC_except_table8912
- GCC_except_table8913
- GCC_except_table8914
- GCC_except_table8919
- GCC_except_table8923
- GCC_except_table8925
- GCC_except_table8977
- GCC_except_table8978
- GCC_except_table910
- GCC_except_table914
- GCC_except_table915
- GCC_except_table917
- GCC_except_table9305
- GCC_except_table9314
- GCC_except_table9317
- GCC_except_table9318
- GCC_except_table9319
- GCC_except_table9320
- GCC_except_table9321
- GCC_except_table9325
- GCC_except_table9326
- GCC_except_table9329
- GCC_except_table935
- GCC_except_table936
- GCC_except_table9458
- GCC_except_table9465
- GCC_except_table9466
- GCC_except_table9487
- GCC_except_table9498
- GCC_except_table9566
- GCC_except_table9567
- GCC_except_table9572
- GCC_except_table9573
- GCC_except_table9575
- GCC_except_table958
- GCC_except_table9602
- GCC_except_table9628
- GCC_except_table9630
- GCC_except_table9647
- GCC_except_table967
- GCC_except_table9672
- GCC_except_table9673
- GCC_except_table9674
- GCC_except_table9676
- GCC_except_table9680
- GCC_except_table9681
- GCC_except_table9685
- GCC_except_table9686
- GCC_except_table9687
- GCC_except_table969
- GCC_except_table9691
- GCC_except_table9693
- GCC_except_table9694
- GCC_except_table9695
- GCC_except_table9697
- GCC_except_table970
- GCC_except_table9710
- GCC_except_table9712
- GCC_except_table9722
- GCC_except_table9724
- GCC_except_table9725
- GCC_except_table9727
- GCC_except_table9728
- GCC_except_table9729
- GCC_except_table9746
- GCC_except_table976
- GCC_except_table9791
- GCC_except_table9813
- GCC_except_table9814
- GCC_except_table9816
- GCC_except_table9818
- GCC_except_table986
- GCC_except_table987
- GCC_except_table991
- GCC_except_table992
- GCC_except_table995
- GCC_except_table996
- GCC_except_table997
- __ZN12_GLOBAL__N_118retain_slot_bufferEj
- __ZN1X3RefIN2CA7Display11DisplayLinkEED2Ev
- __ZN2CA11Transaction5LevelD2Ev
- __ZN2CA12WindowServer11IOMFBServer27forward_frame_info_callbackEjPK14__CFDictionaryRKNS0_12IOMFBDisplay9FrameInfoEyy
- __ZN2CA12WindowServer12IOMFBDisplay25secure_indicator_swap_endEPbdb
- __ZN2CA12WindowServer12IOMFBDisplay38recompute_server_frame_interval_lockedEv
- __ZN2CA12WindowServer6SILMgr15end_swap_regionEPbdb
- __ZN2CA12WindowServer6SILMgr15turn_on_regionsERKNSt3__15arrayINS1_11RegionStateELm4EEE
- __ZN2CA12WindowServer6SILMgr20turn_off_all_regionsEbPNSt3__15arrayINS1_11RegionStateELm4EEEPb
- __ZN2CA12WindowServer6Server23set_frame_info_callbackEU13block_pointerFvjjyyyyjbbbfffyjbyyfE
- __ZN2CA19FrameRateArbitrator9arbitrateERNSt3__16vectorI20CAFrameIntervalRangeNS1_9allocatorIS3_EEEEPKc
- __ZN2CA3OGL12MetalContext32create_variable_blur_mip_surfaceEPNS0_7SurfaceENS_6BoundsENS_4RectEjjfbNS0_15VarBlurEdgeModeEbbb
- __ZN2CA3OGL3$_28__invokeERNS_4RectEPv
- __ZN2CA3OGL32compute_variable_blur_parametersEjjRKNS_6BoundsEfffb
- __ZN2CA3OGL7Context32create_variable_blur_mip_surfaceEPNS0_7SurfaceENS_6BoundsENS_4RectEjjfbNS0_15VarBlurEdgeModeEbbb
- __ZN2CA6Render21encode_add_begin_timeEPNS0_7EncoderEd
- __ZN2CA6Render27encode_set_transaction_seedEPNS0_7EncoderEjb
- __ZN2CA6Render41encode_set_resize_anchor_content_layer_idEPNS0_7EncoderEm
- __ZN2CA6Render5Fence11Transaction8Observer17activate_and_waitERNSt3__113unordered_setIyNS4_4hashIyEENS4_8equal_toIyEENS4_9allocatorIyEEEERNS5_IjNS6_IjEENS8_IjEENSA_IjEEEE
- __ZN2CA6Render5Shmem9new_shmemEm
- __ZN2CA6Render6Update18fullfill_backdropsEPKNS_5ShapeE
- __ZN2CA6Render7Context22schedule_handle_updateEPNS0_6HandleE
- __ZN2CA6Render7Context34set_resize_anchor_content_layer_idEm
- __ZN2CA7Context3refEv
- __ZN2CA7Display11DisplayLink11remove_itemEPNS0_15DisplayLinkItemE
- __ZN2CA7Display15DisplayLinkItem11update_linkEP11__CFRunLoop
- __ZN2CA7Display21DisplayTimingsControl21server_frame_intervalEy
- __ZN2CA7Display21DisplayTimingsControl25server_compat_quanta_modeEy
- __ZN2CA7Display21DisplayTimingsControl31server_low_latency_eligible_pidEy
- __ZNK2CA6Render10ImageQueue12is_protectedEv
- __ZNSt3__110__function12__value_funcIFvjPN2CA11KTraceEntryEEED2B9fqn220106Ev
- __ZNSt3__114__split_bufferI22CAFrameIntervalRequestRNS_9allocatorIS1_EEE12emplace_backIJRKS1_EEEvDpOT_
- __ZNSt3__16vectorI22CAFrameIntervalRequestNS_9allocatorIS1_EEE26__swap_out_circular_bufferERNS_14__split_bufferIS1_RS3_EEPS1_
- __ZZL28sil_mgr_instance_start_asynchPvjE18cleanup_registered
- ___block_descriptor_40_e8_32o_e32_v16?0r^{?=IIQQQQIBBBfffQIBQQf}8ls32l8
- ___block_descriptor_40_e8_32o_e65_v112?0I8I12Q16Q24Q32Q40I48B52B56B60f64f68f72Q76I84B88Q92Q100f108ls32l8
CStrings:
+ "  %x: display %u; pid %d [%s]"
+ "  %x: level %g; display %u; pid %d [%s]"
+ "  name 0x%lx = object %p "
+ "  stranded region %u: indicator %u"
+ " (exceeds maximum surface size)"
+ " triggered by process-state(pid=%d)"
+ " triggered by register(pid=%d)"
+ "%s - unexpected filter tag %u"
+ "%s[%d]: %u %u %u%s%s\n"
+ "%s[display %u]: arbitration%s among %ld clients yields min:%u max:%u preferred:%u\n%s"
+ "(%@ "
+ "(colorMatchSkipPremultiply true)"
+ "(experimental-culling)"
+ "(merge-elements)"
+ "(none)"
+ ", maxBandwidth:%llu"
+ "0123456789abcdef"
+ "24C53"
+ "CACoding: IOSurface %zux%zu '%c%c%c%c' -> CGImage surface '%c%c%c%c' (convert=%s)"
+ "CACoding: NOT archiving %zux%zu bpc=%zu components=%s non-color image as EXR: cannot re-tag or convert to linear, keeping PNG (src-colorspace=%@)"
+ "CACoding: archiving %zux%zu src-bpc=%zu src-components=%s non-color image as EXR (%s, src-colorspace=%@)"
+ "CAExternalFrameInfo Display %u\n    APCE:               %f\n    RTPLC Triggered:    %d\n    RTPLC Capping:      %d\n    Nominal Brightness: %f\n    Brightness Scale:   %f\n    Has EDR:            %s\n    Swap Stalled:       %s\n"
+ "CARP: atom reference %u is not described by this recording's atom_table; the property it names was dropped"
+ "CARP: atom_table names %zu atom(s) this process had not interned; they were interned as dynamic atoms and cannot match a layer property"
+ "CARP: stopping commit at payload %u: %s"
+ "CARP: this recording has introduced %zu previously-unknown names, at the %zu limit for one decoder; no further names will be interned and the properties they name are lost"
+ "CA_DISABLE_709_AS_SRGB"
+ "CA_DISABLE_DISPLAY_INFO_SHMEM"
+ "CA_DISABLE_INLINE_SDF_CONTAINMENT_CULL"
+ "CA_DISABLE_VARIABLE_BLUR_ZERO_FILL_EDGES"
+ "CA_DUMP_SECURE_INDICATORS"
+ "CA_ENABLE_50HZ_CADENCE"
+ "CA_FORCE_ALTERNATE_LAYOUT_SNAPSHOT"
+ "CA_FORCE_DISPLAY_INFO_SHMEM"
+ "CA_SIL_RENDER"
+ "ClearSCL[%s]: dpy=%u reg=%u res=%#x"
+ "Client"
+ "Client[display %u]: pid %i register to server %u %u %u"
+ "Client[display %u]: register %u %u %u"
+ "Client[display %u]: registration failed: 0x%x"
+ "Client[display %u]: request_frame_phase_shift failed: 0x%x"
+ "Client[display %u]: unregister %u %u %u"
+ "Client[display %u]: update %u %u %u to %u %u %u"
+ "Debug Headroom Limit Display %u\n    Requested:  %g (%s)\n    Effective:  %g\n"
+ "Display %u Canvas Scaling Req[%.2f, %.2f] over Limit[%.2f, %.2f] DownScaleLimit[DISP:%.2f MSR:%.2f]"
+ "Display %u holding brightness %.3f - latched while flipbook owned the display"
+ "Display %u ignoring forced brightness control while in flipbook"
+ "Display %u layer[%u] '%s' mode=%s bounds=(%g,%g,%g,%g) radius=%g curve=%s disable_res_transition=%d res_transition_strength=%g maskable=%d intersects_contents=%d pinned=%d safe_aperture_positioning=%d"
+ "Display %u power ON while SIL active, resetting cached indicator brightness"
+ "Display %u releasing brightness hold, fresh value %.3f"
+ "Display %u: IOMFBSupportsVerificationOnlyKey is true but the IOMobileFramebufferSwapSetPostBlendLayer API or one of its shared event APIs was not found, falling back to legacy SIL path"
+ "Display %u: IOMFBSupportsVerificationOnlyKey property not found"
+ "Display %u: composited SIL rendering enabled"
+ "Display ID %u: SIL FBI triggered on power-on, %s"
+ "Display ID %u: SIL power hold armed, client died with SIL power assertion held, holding display power for %gs"
+ "Display ID %u: SIL power hold released (%s, %+.0fms vs deadline)"
+ "Display ID %u: no indicator in update (no_sil_in_update=%d dbg_disabled=%d dbg_remove_all=%d)"
+ "FAILED (surface not copied)"
+ "FlipBook::_exit from suspended, skip cancel (swapped %zu)"
+ "Frame Rate Reasons %ld\n"
+ "IOMFBDisplay::update_power_state display_id=%u current_power_state=%i target_power_state=%i new_target_power_state=%i sync=%i raw_power_state=%i power_assertions=%i sil_power_hold=%i"
+ "IOMFBSupportsVerificationOnlyKey"
+ "IOMobileFramebufferSwapSetPostBlendLayer"
+ "IOMobileFramebufferSwapSetPostBlendLayerEventSignal"
+ "IOMobileFramebufferSwapSetPostBlendLayerEventWait"
+ "MaskSCL[%s]: dpy=%u active %#x -> %#x seed=%u"
+ "PresentSIL[%s]: dpy=%u no open swap transaction, dropping present seed=%u"
+ "RPRotateTouches"
+ "RangeGroup"
+ "RenderSIL: b3a8 texture create failed"
+ "RenderSIL: dpy=%u cpu render failed reg=%u ind=%u sz=[%g %g] blur=%g rot=%g opacity=%g pos=[%g %g] dst=[%d %d]"
+ "RenderSIL: dpy=%u dumped GPU rendered SIL to %s"
+ "RenderSIL: dpy=%u dumped rendered secure indicator to %s"
+ "RenderSIL: dpy=%u gpu render failed reg=%u ind=%u"
+ "RenderSIL: dpy=%u no metal device"
+ "RenderSIL: dpy=%u no render event reg=%u"
+ "RenderSIL: dpy=%u no surf reg=%u"
+ "RenderSIL: dpy=%u reg=%u ind=%u sz=%g pos=[%g %g] surf=(%d,%d) ext=%u"
+ "RenderSIL: dump wait timed out"
+ "SCLSurf: dpy=%u Create reg=%u slot=%u surf=%#x sz=[%u %u] seed=%u"
+ "SCLSurf: dpy=%u acquire failed reg=%u ext=%u"
+ "SCLSurf: dpy=%u all slots on-glass reg=%u, reusing oldest slot=%u val=%llu"
+ "SCLSurf: released reg=%u slot=%u surf=%#x"
+ "SIL cannot determine the steady deadline for indicator %u kind %u."
+ "SIL cannot query the steady deadline for indicator '%s' on display %p"
+ "SIL failed to query indicator %u remaining steady time for kind %u on display %u: 0x%x"
+ "SIL failed to reach the render server for indicator %u remaining steady time for kind %u"
+ "SIL has no usable manager on display %u, cannot determine the steady deadline for indicator %u\n"
+ "SIL power assertion held"
+ "SILMgr %u fbi_active %d -> %d (swap end 0x%x, client swapped %d)"
+ "SILMgr::swap_region id:%llu region: %u indicator %u pos: [%f %f] size: [%f %f] opacity: %f rotation: %f glyph: %f"
+ "Server"
+ "Server too many reasons."
+ "Server: too many requests!"
+ "Server[display %u]: enqueuing server frame interval %u at %llu. Now is %llu"
+ "Server[display %u]: invalid interval (from pid %d)"
+ "Server[display %u]: monitored process %d[%s] running: %d, suspended: %d"
+ "Server[display %u]: post_frame_rate_log (reasons)\n%s"
+ "Server[display %u]: post_frame_rate_log (requests)\n%sserver_source_compat_quanta_mode: %i"
+ "Server[display %u]: register_frame_interval_range %u %u %u (%d) from %d[%s]\n%s"
+ "Server[display %u]:%s\n"
+ "SwapSCL EventSignal failed: dpy=%u reg=%u res=%#x"
+ "SwapSCL EventWait failed: dpy=%u reg=%u res=%#x, swapping unsynchronized"
+ "SwapSCL failed: dpy=%u reg=%u res=%#x"
+ "SwapSCL[%s]: dpy=%u armed offglass reg=%u slot=%u surf=%#x val=%llu"
+ "SwapSCL[%s]: dpy=%u reg=%u ind=%u pos=[%f %f] sz=[%f %f] o=%f rot=%f glyph=%f sb_sz=%f sb_o=%f seed=%u surf=%#x dst=(%d,%d %ux%u) bpr0=%zu bpr1=%zu evt=%p val=%llu"
+ "TCONUpdate"
+ "Trying to swap stale swap_id - this can lead to lost swaps."
+ "Unsupported override pixel format: %c%c%c%c"
+ "acquire_scl_render_surface"
+ "already linear"
+ "alternateLayout"
+ "client returned"
+ "colorMatchSkipPremultiply"
+ "color_match_skip_premultiply"
+ "converted to fp16"
+ "cursor"
+ "dirty-new-soft"
+ "dirty-old-soft"
+ "disable_all"
+ "displayInfoShmem"
+ "elapsed"
+ "experimentalCulling"
+ "experimental_culling"
+ "failed to create %d x %d ImageOffscreen for layer %p%s\n"
+ "fc_color_match_skip_premultiply%d"
+ "flattening-below"
+ "float"
+ "inputZeroFillEdges"
+ "intersectsContents"
+ "maskableByExclusionLayers"
+ "mint commit batch port failed (client=0x%x) [0x%x %s]"
+ "no SIL power assertion"
+ "non-detached render failed with can_update_status 0x%x, render_status 0x%x"
+ "pass-through"
+ "pinned"
+ "re-tagged linear"
+ "region < SCL_REGION_COUNT"
+ "register commit batch failed: %x\n"
+ "scl-surface"
+ "sil-type%u-frame%u-cpu"
+ "sil-type%u-frame%u-gpu"
+ "sil-type%u-stage1-gpu"
+ "swap_end"
+ "tcon-update"
+ "turn_off"
+ "turn_off_all_regions: swap-end failed during teardown; delivering SecureIndicatorActiveCount=0 (silmgr %u, stranded_visible %u, swap_id %llu)"
+ "turn_on"
+ "v116@?0I8I12Q16Q24Q32Q40I48B52B56B60f64f68f72Q76I84B88Q92Q100f108B112"
+ "v16@?0r^{?=IIQQQQIBBBfffQIBQQfB}8"
- "\nFrame Rate Reasons %ld\n"
- "  %x: level %g; pid %d [%s]"
- "  %x: pid %d [%s]"
- "  name 0x%lx = object 0x%lx "
- "!pending.empty ()"
- "%s[%d]: %u %u %u %s%s\n"
- "%sarbitration among %ld clients yields min:%u max:%u preferred:%u\n%s"
- "(merge-elements %g)"
- ", maxBandwidth:%d"
- "24A415"
- "CACoding: archiving %zux%zu bpc=%zu non-color image as EXR (retagged-to-linear=%s)"
- "CAExternalFrameInfo Display %u\n    APCE:               %f\n    RTPLC Triggered:    %d\n    RTPLC Capping:      %d\n    Nominal Brightness: %f\n    Brightness Scale:   %f\n    Has EDR:            %s\n"
- "CAFrameRateClient: "
- "CAFrameRateClient: pid %i register to server %u %u %u for display %u"
- "CAFrameRateClient: register %u %u %u for display %u"
- "CAFrameRateClient: registration failed"
- "CAFrameRateClient: request_frame_phase_shift failed"
- "CAFrameRateClient: unregister %u %u %u for display %u"
- "CAFrameRateClient: update %u %u %u to %u %u %u for display %u"
- "CAFrameRateServer too many reasons."
- "CAFrameRateServer: "
- "CAFrameRateServer: %s\n"
- "CAFrameRateServer: enqueing server frame interval %u for %llu. Now is %llu"
- "CAFrameRateServer: invalid interval"
- "CAFrameRateServer: monitored process %u[%s] running: %d, suspended: %d"
- "CAFrameRateServer: post_frame_rate_log\n%s\nserver_source_compat_quanta_mode: %i\n"
- "CAFrameRateServer: receiving registration %u %u %u%s from %d[%s] for display %u"
- "CAFrameRateServer: register_frame_interval_range %u %u %u (%d) from %d\n%s"
- "CAFrameRateServer: too many requests!"
- "Display %u layer[%u] '%s' mode=%s bounds=(%g,%g,%g,%g) radius=%g curve=%s disable_res_transition=%d res_transition_strength=%g maskable=%d intersects_contents=%d pinned=%d"
- "Display ID %u: dropping out-of-bounds SIL swap for region %u: center [%f %f] half-extent %f"
- "Display ID %u: no indicator in update, hiding sil"
- "IOMFBDisplay::update_power_state display_id=%u current_power_state=%i target_power_state=%i new_target_power_state=%i sync=%i raw_power_state=%i power_assertions=%i"
- "SILMgr::swap_region id:%llu region: %u indicator %u pos: [%f %f] opacity: %f rotation: %f glyph: %f"
- "display %u failed to prepare swap surface, error %x, reason %u"
- "no (already linear)"
- "non-detached render failed with can_update_status 0x%x, render_status 0x%x, finish_update retry_reason 0x%llx, clone_retry_status 0x%x"
- "v112@?0I8I12Q16Q24Q32Q40I48B52B56B60f64f68f72Q76I84B88Q92Q100f108"
- "v16@?0r^{?=IIQQQQIBBBfffQIBQQf}8"
```
