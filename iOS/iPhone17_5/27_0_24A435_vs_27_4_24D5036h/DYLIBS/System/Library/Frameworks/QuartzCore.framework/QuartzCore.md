## QuartzCore

> `/System/Library/Frameworks/QuartzCore.framework/QuartzCore`

```diff

-1223.0.18.0.0
-  __TEXT.__text: 0x3faa60
-  __TEXT.__objc_methlist: 0xbbdc
-  __TEXT.__const: 0x19ba0
-  __TEXT.__dlopen_cstrs: 0xe0
-  __TEXT.__cstring: 0x29aff
-  __TEXT.__gcc_except_tab: 0x9fa4
-  __TEXT.__oslogstring: 0x132a1
-  __TEXT.__unwind_info: 0x9498
+1223.30.8.0.0
+  __TEXT.__text: 0x409a88
+  __TEXT.__objc_methlist: 0xbc54
+  __TEXT.__const: 0x19c20
+  __TEXT.__dlopen_cstrs: 0x129
+  __TEXT.__cstring: 0x2a05f
+  __TEXT.__gcc_except_tab: 0xa178
+  __TEXT.__oslogstring: 0x14132
+  __TEXT.__unwind_info: 0x95f0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x10c50
+  __DATA_CONST.__const: 0x11830
   __DATA_CONST.__objc_classlist: 0x468
   __DATA_CONST.__objc_catlist: 0x60
   __DATA_CONST.__objc_protolist: 0xd8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x5d18
+  __DATA_CONST.__objc_selrefs: 0x5d90
   __DATA_CONST.__objc_protorefs: 0x18
-  __DATA_CONST.__objc_superrefs: 0x4e8
+  __DATA_CONST.__objc_superrefs: 0x4d8
   __DATA_CONST.__objc_arraydata: 0x3d00
-  __DATA_CONST.__got: 0xdd0
-  __AUTH_CONST.__const: 0x185c0
-  __AUTH_CONST.__cfstring: 0x18b80
-  __AUTH_CONST.__objc_const: 0xee38
+  __DATA_CONST.__got: 0xdd8
+  __AUTH_CONST.__const: 0x18c00
+  __AUTH_CONST.__cfstring: 0x18e00
+  __AUTH_CONST.__objc_const: 0xeeb8
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__objc_floatobj: 0x20
   __AUTH_CONST.__objc_doubleobj: 0x150
   __AUTH_CONST.__objc_intobj: 0x49b0
   __AUTH_CONST.__objc_dictobj: 0x348
   __AUTH_CONST.__objc_arrayobj: 0x30
-  __AUTH_CONST.__auth_got: 0x2b78
-  __AUTH.__objc_data: 0x1450
+  __AUTH_CONST.__auth_got: 0x2b68
+  __AUTH.__objc_data: 0x1388
   __AUTH.__data: 0x60
-  __DATA.__objc_ivar: 0x754
+  __DATA.__objc_ivar: 0x750
   __DATA.__data: 0x1450
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0x4680
+  __DATA.__bss: 0x46c8
   __DATA.__common: 0x10
-  __DATA_DIRTY.__objc_data: 0x17c0
+  __DATA_DIRTY.__objc_data: 0x1888
   __DATA_DIRTY.__data: 0x620
-  __DATA_DIRTY.__bss: 0x69a0
+  __DATA_DIRTY.__bss: 0x6ad8
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libxml2.2.dylib
-  UUID: 76CE2A6E-DBA4-335D-A5AC-77A1C1B286A6
-  Functions: 12783
-  Symbols:   19904
-  CStrings:  8601
+  UUID: 43FE1E05-7ECC-36B2-8D2C-78FAB0B58918
+  Functions: 12878
+  Symbols:   20032
+  CStrings:  8718
 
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
+ GCC_except_table1001
+ GCC_except_table1004
+ GCC_except_table1005
+ GCC_except_table1006
+ GCC_except_table10070
+ GCC_except_table10072
+ GCC_except_table10091
+ GCC_except_table10093
+ GCC_except_table1021
+ GCC_except_table1023
+ GCC_except_table10237
+ GCC_except_table10276
+ GCC_except_table10432
+ GCC_except_table10603
+ GCC_except_table10647
+ GCC_except_table10686
+ GCC_except_table10852
+ GCC_except_table10855
+ GCC_except_table10856
+ GCC_except_table10860
+ GCC_except_table10925
+ GCC_except_table11178
+ GCC_except_table11179
+ GCC_except_table11180
+ GCC_except_table11182
+ GCC_except_table11201
+ GCC_except_table11461
+ GCC_except_table11495
+ GCC_except_table11500
+ GCC_except_table11649
+ GCC_except_table11651
+ GCC_except_table11654
+ GCC_except_table11675
+ GCC_except_table12067
+ GCC_except_table12089
+ GCC_except_table12133
+ GCC_except_table12368
+ GCC_except_table12390
+ GCC_except_table12392
+ GCC_except_table12417
+ GCC_except_table12429
+ GCC_except_table12430
+ GCC_except_table12465
+ GCC_except_table12496
+ GCC_except_table12498
+ GCC_except_table12500
+ GCC_except_table12502
+ GCC_except_table12508
+ GCC_except_table12514
+ GCC_except_table12518
+ GCC_except_table12521
+ GCC_except_table12579
+ GCC_except_table12631
+ GCC_except_table12632
+ GCC_except_table12668
+ GCC_except_table12673
+ GCC_except_table12686
+ GCC_except_table12851
+ GCC_except_table12857
+ GCC_except_table12861
+ GCC_except_table12868
+ GCC_except_table12914
+ GCC_except_table12943
+ GCC_except_table12963
+ GCC_except_table13054
+ GCC_except_table13055
+ GCC_except_table13059
+ GCC_except_table13063
+ GCC_except_table1401
+ GCC_except_table1441
+ GCC_except_table1446
+ GCC_except_table1455
+ GCC_except_table1483
+ GCC_except_table1484
+ GCC_except_table1491
+ GCC_except_table1493
+ GCC_except_table1494
+ GCC_except_table1627
+ GCC_except_table1633
+ GCC_except_table1745
+ GCC_except_table1806
+ GCC_except_table1812
+ GCC_except_table1828
+ GCC_except_table1831
+ GCC_except_table2069
+ GCC_except_table2263
+ GCC_except_table2301
+ GCC_except_table2302
+ GCC_except_table2366
+ GCC_except_table244
+ GCC_except_table2480
+ GCC_except_table2483
+ GCC_except_table2485
+ GCC_except_table2489
+ GCC_except_table2495
+ GCC_except_table2499
+ GCC_except_table2503
+ GCC_except_table2542
+ GCC_except_table2545
+ GCC_except_table2546
+ GCC_except_table2547
+ GCC_except_table2548
+ GCC_except_table2550
+ GCC_except_table2553
+ GCC_except_table2586
+ GCC_except_table2608
+ GCC_except_table2619
+ GCC_except_table2634
+ GCC_except_table2639
+ GCC_except_table2652
+ GCC_except_table2654
+ GCC_except_table2674
+ GCC_except_table2679
+ GCC_except_table2691
+ GCC_except_table2693
+ GCC_except_table270
+ GCC_except_table2704
+ GCC_except_table2715
+ GCC_except_table2735
+ GCC_except_table2740
+ GCC_except_table2752
+ GCC_except_table2754
+ GCC_except_table2764
+ GCC_except_table2770
+ GCC_except_table2789
+ GCC_except_table2794
+ GCC_except_table2806
+ GCC_except_table2808
+ GCC_except_table2819
+ GCC_except_table2838
+ GCC_except_table2843
+ GCC_except_table2855
+ GCC_except_table2858
+ GCC_except_table2918
+ GCC_except_table2972
+ GCC_except_table2981
+ GCC_except_table2984
+ GCC_except_table2988
+ GCC_except_table3009
+ GCC_except_table3012
+ GCC_except_table3027
+ GCC_except_table3030
+ GCC_except_table3039
+ GCC_except_table305
+ GCC_except_table3053
+ GCC_except_table3056
+ GCC_except_table3065
+ GCC_except_table3068
+ GCC_except_table3078
+ GCC_except_table308
+ GCC_except_table3081
+ GCC_except_table3108
+ GCC_except_table311
+ GCC_except_table3111
+ GCC_except_table3124
+ GCC_except_table3127
+ GCC_except_table3131
+ GCC_except_table3154
+ GCC_except_table317
+ GCC_except_table320
+ GCC_except_table323
+ GCC_except_table326
+ GCC_except_table3606
+ GCC_except_table3611
+ GCC_except_table3670
+ GCC_except_table388
+ GCC_except_table3974
+ GCC_except_table4113
+ GCC_except_table4137
+ GCC_except_table4138
+ GCC_except_table4280
+ GCC_except_table4281
+ GCC_except_table4283
+ GCC_except_table4285
+ GCC_except_table4367
+ GCC_except_table4380
+ GCC_except_table4382
+ GCC_except_table4386
+ GCC_except_table4387
+ GCC_except_table4390
+ GCC_except_table4391
+ GCC_except_table4395
+ GCC_except_table4403
+ GCC_except_table4525
+ GCC_except_table4788
+ GCC_except_table4928
+ GCC_except_table4930
+ GCC_except_table4937
+ GCC_except_table4938
+ GCC_except_table4939
+ GCC_except_table4940
+ GCC_except_table4949
+ GCC_except_table4961
+ GCC_except_table4972
+ GCC_except_table4976
+ GCC_except_table4981
+ GCC_except_table4983
+ GCC_except_table499
+ GCC_except_table4992
+ GCC_except_table4998
+ GCC_except_table500
+ GCC_except_table5000
+ GCC_except_table5001
+ GCC_except_table5003
+ GCC_except_table5006
+ GCC_except_table5007
+ GCC_except_table5008
+ GCC_except_table5009
+ GCC_except_table5011
+ GCC_except_table5019
+ GCC_except_table5020
+ GCC_except_table5024
+ GCC_except_table5026
+ GCC_except_table503
+ GCC_except_table512
+ GCC_except_table514
+ GCC_except_table518
+ GCC_except_table5186
+ GCC_except_table5189
+ GCC_except_table5207
+ GCC_except_table5209
+ GCC_except_table521
+ GCC_except_table5216
+ GCC_except_table5217
+ GCC_except_table528
+ GCC_except_table530
+ GCC_except_table537
+ GCC_except_table538
+ GCC_except_table543
+ GCC_except_table554
+ GCC_except_table555
+ GCC_except_table561
+ GCC_except_table5610
+ GCC_except_table5612
+ GCC_except_table5613
+ GCC_except_table5615
+ GCC_except_table562
+ GCC_except_table5625
+ GCC_except_table564
+ GCC_except_table5640
+ GCC_except_table5642
+ GCC_except_table5644
+ GCC_except_table5647
+ GCC_except_table5661
+ GCC_except_table5662
+ GCC_except_table5666
+ GCC_except_table5671
+ GCC_except_table5692
+ GCC_except_table5702
+ GCC_except_table5706
+ GCC_except_table5715
+ GCC_except_table5717
+ GCC_except_table5721
+ GCC_except_table5737
+ GCC_except_table5738
+ GCC_except_table5739
+ GCC_except_table574
+ GCC_except_table5744
+ GCC_except_table5746
+ GCC_except_table5748
+ GCC_except_table5750
+ GCC_except_table5751
+ GCC_except_table5815
+ GCC_except_table5817
+ GCC_except_table5876
+ GCC_except_table5877
+ GCC_except_table5880
+ GCC_except_table5881
+ GCC_except_table5883
+ GCC_except_table5890
+ GCC_except_table613
+ GCC_except_table6130
+ GCC_except_table615
+ GCC_except_table618
+ GCC_except_table6196
+ GCC_except_table620
+ GCC_except_table6206
+ GCC_except_table6210
+ GCC_except_table6211
+ GCC_except_table6216
+ GCC_except_table6219
+ GCC_except_table622
+ GCC_except_table6224
+ GCC_except_table623
+ GCC_except_table6235
+ GCC_except_table6251
+ GCC_except_table6255
+ GCC_except_table6275
+ GCC_except_table6330
+ GCC_except_table6354
+ GCC_except_table6355
+ GCC_except_table6372
+ GCC_except_table6391
+ GCC_except_table6397
+ GCC_except_table6417
+ GCC_except_table6423
+ GCC_except_table6430
+ GCC_except_table6431
+ GCC_except_table6477
+ GCC_except_table6483
+ GCC_except_table6486
+ GCC_except_table6526
+ GCC_except_table6535
+ GCC_except_table6547
+ GCC_except_table658
+ GCC_except_table676
+ GCC_except_table679
+ GCC_except_table6864
+ GCC_except_table6867
+ GCC_except_table6869
+ GCC_except_table6896
+ GCC_except_table6898
+ GCC_except_table6902
+ GCC_except_table6903
+ GCC_except_table6907
+ GCC_except_table6909
+ GCC_except_table6928
+ GCC_except_table6935
+ GCC_except_table6936
+ GCC_except_table6943
+ GCC_except_table7007
+ GCC_except_table7008
+ GCC_except_table7012
+ GCC_except_table7159
+ GCC_except_table735
+ GCC_except_table736
+ GCC_except_table737
+ GCC_except_table738
+ GCC_except_table747
+ GCC_except_table748
+ GCC_except_table752
+ GCC_except_table757
+ GCC_except_table760
+ GCC_except_table7618
+ GCC_except_table762
+ GCC_except_table7626
+ GCC_except_table7630
+ GCC_except_table7631
+ GCC_except_table7632
+ GCC_except_table7633
+ GCC_except_table7636
+ GCC_except_table7645
+ GCC_except_table7651
+ GCC_except_table7657
+ GCC_except_table7659
+ GCC_except_table7665
+ GCC_except_table7686
+ GCC_except_table7693
+ GCC_except_table7694
+ GCC_except_table7696
+ GCC_except_table7698
+ GCC_except_table7703
+ GCC_except_table7707
+ GCC_except_table7708
+ GCC_except_table7709
+ GCC_except_table7711
+ GCC_except_table7719
+ GCC_except_table7723
+ GCC_except_table7725
+ GCC_except_table7727
+ GCC_except_table773
+ GCC_except_table7747
+ GCC_except_table7748
+ GCC_except_table777
+ GCC_except_table778
+ GCC_except_table7931
+ GCC_except_table7933
+ GCC_except_table805
+ GCC_except_table810
+ GCC_except_table813
+ GCC_except_table815
+ GCC_except_table8154
+ GCC_except_table8159
+ GCC_except_table8160
+ GCC_except_table8165
+ GCC_except_table8179
+ GCC_except_table8180
+ GCC_except_table826
+ GCC_except_table828
+ GCC_except_table8299
+ GCC_except_table830
+ GCC_except_table8303
+ GCC_except_table8307
+ GCC_except_table8345
+ GCC_except_table8349
+ GCC_except_table8355
+ GCC_except_table8357
+ GCC_except_table8358
+ GCC_except_table8359
+ GCC_except_table8362
+ GCC_except_table8371
+ GCC_except_table8373
+ GCC_except_table8374
+ GCC_except_table8375
+ GCC_except_table8376
+ GCC_except_table8382
+ GCC_except_table839
+ GCC_except_table840
+ GCC_except_table8409
+ GCC_except_table8413
+ GCC_except_table8414
+ GCC_except_table8415
+ GCC_except_table848
+ GCC_except_table851
+ GCC_except_table8534
+ GCC_except_table8535
+ GCC_except_table8536
+ GCC_except_table8547
+ GCC_except_table8549
+ GCC_except_table8555
+ GCC_except_table8562
+ GCC_except_table8565
+ GCC_except_table857
+ GCC_except_table8575
+ GCC_except_table8577
+ GCC_except_table8583
+ GCC_except_table8585
+ GCC_except_table8587
+ GCC_except_table8588
+ GCC_except_table8589
+ GCC_except_table8592
+ GCC_except_table8599
+ GCC_except_table8600
+ GCC_except_table8606
+ GCC_except_table8607
+ GCC_except_table8609
+ GCC_except_table861
+ GCC_except_table8612
+ GCC_except_table8613
+ GCC_except_table8614
+ GCC_except_table8617
+ GCC_except_table8618
+ GCC_except_table8619
+ GCC_except_table8622
+ GCC_except_table8624
+ GCC_except_table8625
+ GCC_except_table8633
+ GCC_except_table8651
+ GCC_except_table8654
+ GCC_except_table8661
+ GCC_except_table8662
+ GCC_except_table8664
+ GCC_except_table8668
+ GCC_except_table8680
+ GCC_except_table8688
+ GCC_except_table8689
+ GCC_except_table8691
+ GCC_except_table8694
+ GCC_except_table8695
+ GCC_except_table8697
+ GCC_except_table870
+ GCC_except_table8705
+ GCC_except_table8707
+ GCC_except_table8709
+ GCC_except_table8713
+ GCC_except_table8715
+ GCC_except_table8716
+ GCC_except_table8717
+ GCC_except_table8718
+ GCC_except_table8720
+ GCC_except_table8735
+ GCC_except_table875
+ GCC_except_table8817
+ GCC_except_table8819
+ GCC_except_table8826
+ GCC_except_table8827
+ GCC_except_table8828
+ GCC_except_table8829
+ GCC_except_table8830
+ GCC_except_table8831
+ GCC_except_table8832
+ GCC_except_table8838
+ GCC_except_table8842
+ GCC_except_table8843
+ GCC_except_table8846
+ GCC_except_table8851
+ GCC_except_table8853
+ GCC_except_table8854
+ GCC_except_table8863
+ GCC_except_table8865
+ GCC_except_table8867
+ GCC_except_table8957
+ GCC_except_table8958
+ GCC_except_table8959
+ GCC_except_table8960
+ GCC_except_table8963
+ GCC_except_table8964
+ GCC_except_table8968
+ GCC_except_table8969
+ GCC_except_table8974
+ GCC_except_table8976
+ GCC_except_table8982
+ GCC_except_table8986
+ GCC_except_table8988
+ GCC_except_table9033
+ GCC_except_table9038
+ GCC_except_table9040
+ GCC_except_table9041
+ GCC_except_table921
+ GCC_except_table924
+ GCC_except_table927
+ GCC_except_table9369
+ GCC_except_table9378
+ GCC_except_table9381
+ GCC_except_table9382
+ GCC_except_table9383
+ GCC_except_table9384
+ GCC_except_table9385
+ GCC_except_table9389
+ GCC_except_table9390
+ GCC_except_table9393
+ GCC_except_table944
+ GCC_except_table945
+ GCC_except_table9522
+ GCC_except_table9529
+ GCC_except_table9530
+ GCC_except_table9551
+ GCC_except_table9562
+ GCC_except_table9625
+ GCC_except_table9626
+ GCC_except_table9631
+ GCC_except_table9632
+ GCC_except_table9633
+ GCC_except_table9634
+ GCC_except_table9661
+ GCC_except_table9689
+ GCC_except_table9702
+ GCC_except_table9706
+ GCC_except_table9732
+ GCC_except_table9733
+ GCC_except_table9734
+ GCC_except_table9736
+ GCC_except_table9738
+ GCC_except_table9740
+ GCC_except_table9741
+ GCC_except_table9745
+ GCC_except_table9747
+ GCC_except_table9751
+ GCC_except_table9753
+ GCC_except_table9754
+ GCC_except_table9755
+ GCC_except_table9757
+ GCC_except_table9761
+ GCC_except_table9773
+ GCC_except_table9775
+ GCC_except_table978
+ GCC_except_table9785
+ GCC_except_table9787
+ GCC_except_table9788
+ GCC_except_table979
+ GCC_except_table9790
+ GCC_except_table9792
+ GCC_except_table9809
+ GCC_except_table985
+ GCC_except_table9854
+ GCC_except_table9876
+ GCC_except_table9877
+ GCC_except_table9879
+ GCC_except_table9881
+ GCC_except_table989
+ GCC_except_table9959
+ _CADeviceScaleCanvasUsingMSR
+ _CADisplayGetServerCompatQuantaMode
+ _CADisplayGetServerFrameInterval
+ _CARenderDeserializerClearLastError
+ _CARenderDeserializerGetLastError
+ _CARenderServerDebugHeadroomLimit
+ _CA_CFDictionaryGetBoolIfExists
+ _CFAutorelease
+ _CGColorSpaceCreateExtendedLinearized
+ _OBJC_IVAR_$_CASecureFlipBookLayer._validDynamicPositions
+ _OBJC_IVAR_$_CASecureFlipBookLayer._validPositions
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
+ __ZL16ColorSyncLibraryv
+ __ZL21audit_stringColorSync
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
+ __ZN2CA12WindowServer12IOMFBDisplay44update_display_color_space_from_chromaticityEv
+ __ZN2CA12WindowServer17read_color_pointsEPK14__CFDictionaryS3_PNS_6Render12ChromaticityE
+ __ZN2CA12WindowServer6SILMgr15end_swap_regionEPbdbbPNS0_16SILCommittedSwapE
+ __ZN2CA12WindowServer6SILMgr20turn_off_all_regionsEbPNSt3__15arrayINS1_11RegionStateELm4EEEPbPNS0_16SILCommittedSwapE
+ __ZN2CA12WindowServer6SILMgr9set_powerEbbbPb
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
+ __ZNSt3__119__allocate_at_leastB9fqn220106INS_9allocatorIPN2CA6Render6HandleEEENS_16allocator_traitsIS6_EEEENS_19__allocation_resultINT0_7pointerENSA_9size_typeEEERT_m
+ __ZNSt3__127__insertion_sort_incompleteB9fqn220106INS_17_ClassicAlgPolicyERZN2CA3OGL9LayerNode33cull_contained_sdf_element_layersEPNS3_5LayerEPKNS2_6Render8SDFLayerEE3$_0PZNS4_33cull_contained_sdf_element_layersES6_SA_E12ElementFrameEEbT1_SF_T0_
+ __ZNSt3__16__treeIN11flatbuffers6OffsetINS1_6StringEEENS1_17FlatBufferBuilder19StringOffsetCompareENS_9allocatorIS4_EEE12__find_equalB9fqn220106IS4_EENS_4pairIPNS_15__tree_end_nodeIPNS_16__tree_node_baseIPvEEEERSG_EERKT_
+ __ZNSt3__16vectorI22CAFrameIntervalRequestNS_9allocatorIS1_EEE6insertENS_11__wrap_iterIPKS1_EERS6_
+ __ZNSt3__16vectorIPN2CA6Render6HandleENS_9allocatorIS4_EEE12emplace_backIJRKS4_EEERS4_DpOT_
+ __ZNSt3__17__sort3B9fqn220106INS_17_ClassicAlgPolicyERZN2CA6Render13BackdropGroup15finalize_updateEjbPvE3$_0PNS4_4ItemELi0EEEbT1_SA_SA_T0_
+ __ZNSt3__17__sort5B9fqn220106INS_17_ClassicAlgPolicyERZN2CA3OGL9LayerNode33cull_contained_sdf_element_layersEPNS3_5LayerEPKNS2_6Render8SDFLayerEE3$_0PZNS4_33cull_contained_sdf_element_layersES6_SA_E12ElementFrameLi0EEEvT1_SF_SF_SF_SF_T0_
+ __ZTVN2CA6Render12_GLOBAL__N_122ResizeAnchorDependenceE
+ __ZZ27CADeviceUseDisplayInfoShmemE1b
+ __ZZ27CADeviceUseDisplayInfoShmemE4once
+ __ZZ28CADeviceNeedsFBISILOnPowerOnE1b
+ __ZZ28CADeviceNeedsFBISILOnPowerOnE4once
+ __ZZL20ColorSyncLibraryCorePPcE16frameworkLibrary
+ __ZZL28sil_mgr_instance_start_asynchPvjbE18cleanup_registered
+ __ZZL32getColorSyncMakeProfileSymbolLocvE3ptr
+ __ZZL36getColorSyncProfileCopyDataSymbolLocvE3ptr
+ __ZZL48CASecureIndicatorLayerSteadyDeadlineForIndicatorP8NSStringP9CADisplay35CASecureIndicatorSteadyDeadlineKindE7_before
+ __ZZN2CA12WindowServer12IOMFBDisplay14render_sil_gpuEjRKNS_6Render6Update15SecureIndicatorERKNS1_14SILSwapContextENS1_13SILRenderSeedEbE16warned_no_device
+ __ZZN2CA12WindowServer12IOMFBDisplay20create_scl_iosurfaceEjjE9scl_align
+ __ZZN2CA12WindowServer28render_sil_appearance_to_sclEPvP11__IOSurfaceRKNS0_16SILRenderRequestES1_yRNS0_15SILRendererSlotEbPbE6s_once
+ __ZZN2CA12WindowServer28render_sil_appearance_to_sclEPvP11__IOSurfaceRKNS0_16SILRenderRequestES1_yRNS0_15SILRendererSlotEbPbE7s_queue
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
+ ____ZL20ColorSyncLibraryCorePPc_block_invoke
+ ____ZL21layer_private_presentP20_CAMetalLayerPrivateP15CAMetalDrawableddj_block_invoke_2
+ ____ZL32getColorSyncMakeProfileSymbolLocv_block_invoke
+ ____ZL36getColorSyncProfileCopyDataSymbolLocv_block_invoke
+ ____ZN2CA12WindowServer12IOMFBDisplay14render_sil_gpuEjRKNS_6Render6Update15SecureIndicatorERKNS1_14SILSwapContextENS1_13SILRenderSeedEb_block_invoke
+ ____ZN2CA12WindowServer18DebugHeadroomLimitEjfPKc_block_invoke
+ ____ZN2CA12WindowServer28render_sil_appearance_to_sclEPvP11__IOSurfaceRKNS0_16SILRenderRequestES1_yRNS0_15SILRendererSlotEbPb_block_invoke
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
- +[CASecureFlipBookLayer CA_automaticallyNotifiesObservers:]
- +[CASecureFlipBookLayer _hasRenderLayerSubclass]
- -[CAFrameRateRangeGroup initWithHeartbeatRate:minimumFrameDuration:supportsVRR:compatQuantaMode:serverCompatQuantaMode:]
- -[CASecureFlipBookLayer _copyRenderLayer:layerFlags:commitFlags:]
- -[CASecureFlipBookLayer dealloc]
- -[CAWindowServerDisplay setSCLCursorFill:g:b:a:]
- -[CAWindowServerDisplay setSCLCursorName:]
- -[CAWindowServerDisplay setSCLCursorOutline:g:b:a:]
- -[CAWindowServerDisplay setSCLCursorResolution:]
- -[CAWindowServerDisplay setSCLCursorScale:]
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
- GCC_except_table12431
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
- GCC_except_table1478
- GCC_except_table1479
- GCC_except_table1612
- GCC_except_table1618
- GCC_except_table1728
- GCC_except_table1780
- GCC_except_table1789
- GCC_except_table1795
- GCC_except_table1811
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
- GCC_except_table2494
- GCC_except_table2532
- GCC_except_table2533
- GCC_except_table2536
- GCC_except_table2537
- GCC_except_table2538
- GCC_except_table2539
- GCC_except_table2544
- GCC_except_table2577
- GCC_except_table2599
- GCC_except_table2610
- GCC_except_table2625
- GCC_except_table2630
- GCC_except_table2643
- GCC_except_table2645
- GCC_except_table2665
- GCC_except_table2670
- GCC_except_table268
- GCC_except_table2682
- GCC_except_table2684
- GCC_except_table2695
- GCC_except_table2706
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
- GCC_except_table3054
- GCC_except_table3057
- GCC_except_table306
- GCC_except_table3067
- GCC_except_table3070
- GCC_except_table309
- GCC_except_table3097
- GCC_except_table3100
- GCC_except_table3113
- GCC_except_table3116
- GCC_except_table3120
- GCC_except_table3143
- GCC_except_table315
- GCC_except_table318
- GCC_except_table321
- GCC_except_table324
- GCC_except_table3594
- GCC_except_table3599
- GCC_except_table3658
- GCC_except_table3663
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
- GCC_except_table4941
- GCC_except_table4942
- GCC_except_table4957
- GCC_except_table4959
- GCC_except_table496
- GCC_except_table4960
- GCC_except_table4962
- GCC_except_table4965
- GCC_except_table4966
- GCC_except_table4967
- GCC_except_table4968
- GCC_except_table497
- GCC_except_table4970
- GCC_except_table4977
- GCC_except_table4978
- GCC_except_table4984
- GCC_except_table507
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
- GCC_except_table520
- GCC_except_table525
- GCC_except_table533
- GCC_except_table535
- GCC_except_table541
- GCC_except_table546
- GCC_except_table550
- GCC_except_table5567
- GCC_except_table5569
- GCC_except_table557
- GCC_except_table5570
- GCC_except_table5571
- GCC_except_table5582
- GCC_except_table559
- GCC_except_table5597
- GCC_except_table5600
- GCC_except_table5602
- GCC_except_table5605
- GCC_except_table5618
- GCC_except_table5619
- GCC_except_table5623
- GCC_except_table5628
- GCC_except_table5649
- GCC_except_table5651
- GCC_except_table5658
- GCC_except_table5659
- GCC_except_table5663
- GCC_except_table567
- GCC_except_table5672
- GCC_except_table5674
- GCC_except_table5678
- GCC_except_table5695
- GCC_except_table5696
- GCC_except_table5703
- GCC_except_table5705
- GCC_except_table5707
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
- GCC_except_table612
- GCC_except_table6149
- GCC_except_table6159
- GCC_except_table616
- GCC_except_table6163
- GCC_except_table6164
- GCC_except_table6169
- GCC_except_table617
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
- GCC_except_table6343
- GCC_except_table6349
- GCC_except_table6375
- GCC_except_table6382
- GCC_except_table6383
- GCC_except_table6429
- GCC_except_table6435
- GCC_except_table6438
- GCC_except_table6478
- GCC_except_table6487
- GCC_except_table6499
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
- GCC_except_table6956
- GCC_except_table6960
- GCC_except_table7106
- GCC_except_table724
- GCC_except_table729
- GCC_except_table731
- GCC_except_table732
- GCC_except_table740
- GCC_except_table741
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
- GCC_except_table7639
- GCC_except_table7644
- GCC_except_table7648
- GCC_except_table7649
- GCC_except_table766
- GCC_except_table7664
- GCC_except_table7666
- GCC_except_table7668
- GCC_except_table7688
- GCC_except_table7689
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
- GCC_except_table814
- GCC_except_table819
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
- GCC_except_table8298
- GCC_except_table8301
- GCC_except_table8310
- GCC_except_table8312
- GCC_except_table8313
- GCC_except_table8314
- GCC_except_table8315
- GCC_except_table832
- GCC_except_table8321
- GCC_except_table833
- GCC_except_table834
- GCC_except_table8353
- GCC_except_table844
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
- GCC_except_table8538
- GCC_except_table854
- GCC_except_table8543
- GCC_except_table8546
- GCC_except_table8548
- GCC_except_table8551
- GCC_except_table8553
- GCC_except_table8556
- GCC_except_table8557
- GCC_except_table8561
- GCC_except_table8563
- GCC_except_table8564
- GCC_except_table8568
- GCC_except_table8570
- GCC_except_table8591
- GCC_except_table8594
- GCC_except_table8602
- GCC_except_table8608
- GCC_except_table8628
- GCC_except_table863
- GCC_except_table8635
- GCC_except_table8637
- GCC_except_table8645
- GCC_except_table8647
- GCC_except_table8649
- GCC_except_table8653
- GCC_except_table8655
- GCC_except_table8656
- GCC_except_table8657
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
- GCC_except_table8970
- GCC_except_table8978
- GCC_except_table910
- GCC_except_table914
- GCC_except_table915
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
- GCC_except_table9574
- GCC_except_table9575
- GCC_except_table958
- GCC_except_table9602
- GCC_except_table9628
- GCC_except_table9630
- GCC_except_table9643
- GCC_except_table9647
- GCC_except_table9672
- GCC_except_table9673
- GCC_except_table9674
- GCC_except_table9676
- GCC_except_table9678
- GCC_except_table9680
- GCC_except_table9681
- GCC_except_table9685
- GCC_except_table9686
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
- GCC_except_table980
- GCC_except_table9813
- GCC_except_table9814
- GCC_except_table9816
- GCC_except_table9818
- GCC_except_table986
- GCC_except_table987
- GCC_except_table9896
- GCC_except_table991
- GCC_except_table992
- GCC_except_table997
- _NSStringFromSelector
- _OBJC_IVAR_$_CASecureFlipBookLayer._commitedFrame
- _OBJC_IVAR_$_CASecureFlipBookLayer._currentFrame
- _OBJC_IVAR_$_CASecureFlipBookLayer._machine
- _SILManagerIndicatorFrameIsInsecure
- _SILManagerIndicatorGetFrameData
- _SILManagerIndicatorUserInfo
- _SILStateMachineCreate
- _SILStateMachineForceTransitionToState
- _SILStateMachineRelease
- _SILStateMachineStateList
- _SILStateMachineTick
- _SILStateMachineTransitionSupported
- _SILStateMachineTransitionToState
- __ZN12_GLOBAL__N_118retain_slot_bufferEj
- __ZN1X3RefIN2CA7Display11DisplayLinkEED2Ev
- __ZN2CA11Transaction5LevelD2Ev
- __ZN2CA12WindowServer11IOMFBServer24remove_privacy_indicatorEv
- __ZN2CA12WindowServer11IOMFBServer27forward_frame_info_callbackEjPK14__CFDictionaryRKNS0_12IOMFBDisplay9FrameInfoEyy
- __ZN2CA12WindowServer11IOMFBServer29set_privacy_indicator_surfaceEP11__IOSurfaceNS_4Vec2IdEE
- __ZN2CA12WindowServer11IOMFBServer33set_privacy_indicator_enable_hintEv
- __ZN2CA12WindowServer12IOMFBDisplay25secure_indicator_swap_endEPbdb
- __ZN2CA12WindowServer12IOMFBDisplay38recompute_server_frame_interval_lockedEv
- __ZN2CA12WindowServer6SILMgr15end_swap_regionEPbdb
- __ZN2CA12WindowServer6SILMgr15turn_on_regionsERKNSt3__15arrayINS1_11RegionStateELm4EEE
- __ZN2CA12WindowServer6SILMgr20turn_off_all_regionsEbPNSt3__15arrayINS1_11RegionStateELm4EEEPb
- __ZN2CA12WindowServer6SILMgr9set_powerEbb
- __ZN2CA12WindowServer6Server19set_scl_cursor_fillENS_4Vec4IfEE
- __ZN2CA12WindowServer6Server19set_scl_cursor_nameEPK10__CFString
- __ZN2CA12WindowServer6Server20set_scl_cursor_scaleEf
- __ZN2CA12WindowServer6Server22set_scl_cursor_outlineENS_4Vec4IfEE
- __ZN2CA12WindowServer6Server23set_frame_info_callbackEU13block_pointerFvjjyyyyjbbbfffyjbyyfE
- __ZN2CA12WindowServer6Server24remove_privacy_indicatorEv
- __ZN2CA12WindowServer6Server25set_scl_cursor_resolutionEi
- __ZN2CA12WindowServer6Server29set_privacy_indicator_surfaceEP11__IOSurfaceNS_4Vec2IdEE
- __ZN2CA12WindowServer6Server33set_privacy_indicator_enable_hintEv
- __ZN2CA12WindowServer7Display24remove_privacy_indicatorEv
- __ZN2CA12WindowServer7Display29set_privacy_indicator_surfaceEP11__IOSurfaceNS_4Vec2IdEE
- __ZN2CA12WindowServer7Display33set_privacy_indicator_enable_hintEv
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
- __ZN2CA6Render7Context34set_resize_anchor_content_layer_idEm
- __ZN2CA7Context3refEv
- __ZN2CA7Display11DisplayLink11remove_itemEPNS0_15DisplayLinkItemE
- __ZN2CA7Display15DisplayLinkItem11update_linkEP11__CFRunLoop
- __ZN2CA7Display21DisplayTimingsControl21server_frame_intervalEy
- __ZN2CA7Display21DisplayTimingsControl25server_compat_quanta_modeEy
- __ZN2CA7Display21DisplayTimingsControl31server_low_latency_eligible_pidEy
- __ZNK2CA12WindowServer12AppleDisplay28iomfb_scl_cursor_swap_failedEv
- __ZNK2CA12WindowServer7Display28iomfb_scl_cursor_swap_failedEv
- __ZNK2CA6Render10ImageQueue12is_protectedEv
- __ZNSt3__110__function12__value_funcIFvjPN2CA11KTraceEntryEEED2B9fqn220106Ev
- __ZNSt3__114__split_bufferI22CAFrameIntervalRequestRNS_9allocatorIS1_EEE12emplace_backIJRKS1_EEEvDpOT_
- __ZNSt3__16vectorI22CAFrameIntervalRequestNS_9allocatorIS1_EEE26__swap_out_circular_bufferERNS_14__split_bufferIS1_RS3_EEPS1_
- __ZZL28sil_mgr_instance_start_asynchPvjE18cleanup_registered
- ___block_descriptor_40_e8_32o_e32_v16?0r^{?=IIQQQQIBBBfffQIBQQf}8ls32l8
- ___block_descriptor_40_e8_32o_e65_v112?0I8I12Q16Q24Q32Q40I48B52B56B60f64f68f72Q76I84B88Q92Q100f108ls32l8
- _kSILStateMachineCreationInfoIndicatorID
CStrings:
+ "  %x: display %u; pid %d [%s]"
+ "  %x: level %g; display %u; pid %d [%s]"
+ "  name 0x%lx = object %p "
+ "  visible region %u: indicator %u"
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
+ "24D5035s"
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
+ "ColorSyncMakeProfile"
+ "ColorSyncProfileCopyData"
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
+ "Display %u: could not synthesize a display colorspace from chromaticity R(%.4f,%.4f) G(%.4f,%.4f) B(%.4f,%.4f) W(%.4f,%.4f)"
+ "Display ID %u: SIL FBI triggered on power-on, %s"
+ "Display ID %u: SIL pipe not ready, allowing NULL gain map in Unknown state"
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
+ "SILMgr::set_power %u sync : %u signal_no_indicators : %u"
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
+ "displayRGB"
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
+ "phosphorBx"
+ "phosphorBy"
+ "phosphorGx"
+ "phosphorGy"
+ "phosphorRx"
+ "phosphorRy"
+ "pinned"
+ "profileType"
+ "re-tagged linear"
+ "region < SCL_REGION_COUNT"
+ "register commit batch failed: %x\n"
+ "sRGBGamma"
+ "scl-surface"
+ "set_power: display powering off; delivering SecureIndicatorActiveCount=0 (silmgr %u, visible %u, fbi_active %d)"
+ "sil-type%u-frame%u-cpu"
+ "sil-type%u-frame%u-gpu"
+ "sil-type%u-stage1-gpu"
+ "softlink:r:path:/System/Library/Frameworks/ColorSync.framework/ColorSync"
+ "swap_end"
+ "tcon-update"
+ "turn_off"
+ "turn_on"
+ "v116@?0I8I12Q16Q24Q32Q40I48B52B56B60f64f68f72Q76I84B88Q92Q100f108B112"
+ "v16@?0r^{?=IIQQQQIBBBfffQIBQQfB}8"
+ "whitePointx"
+ "whitePointy"
- "\nFrame Rate Reasons %ld\n"
- "  %x: level %g; pid %d [%s]"
- "  %x: pid %d [%s]"
- "  name 0x%lx = object 0x%lx "
- "!pending.empty ()"
- "%s[%d]: %u %u %u %s%s\n"
- "%sarbitration among %ld clients yields min:%u max:%u preferred:%u\n%s"
- "(frame-number %hu)"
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
- "CA_DISABLE_PRIVACY_INDICATOR"
- "Display %u layer[%u] '%s' mode=%s bounds=(%g,%g,%g,%g) radius=%g curve=%s disable_res_transition=%d res_transition_strength=%g maskable=%d intersects_contents=%d pinned=%d"
- "Display ID %u: dropping out-of-bounds SIL swap for region %u: center [%f %f] half-extent %f"
- "Display ID %u: no indicator in update, hiding sil"
- "FaceID"
- "Failed to get secure indicator data (%u, %u)"
- "IOMFBDisplay::update_power_state display_id=%u current_power_state=%i target_power_state=%i new_target_power_state=%i sync=%i raw_power_state=%i power_assertions=%i"
- "IOMFBSCLCursorSwapFailedKey"
- "Invalid Secure Flipbook type %@"
- "Invalid Secure Flipbook type '%s'"
- "Invalid secure indicator,frame (%u, %u)"
- "SILManager flipbook size (%u, %u) mismatched provided size (%f, %f)"
- "SILMgr::set_power %u sync : %u"
- "SILMgr::swap_region id:%llu region: %u indicator %u pos: [%f %f] opacity: %f rotation: %f glyph: %f"
- "SILStateMachine finished transition %s"
- "display %u failed to prepare swap surface, error %x, reason %u"
- "no (already linear)"
- "non-detached render failed with can_update_status 0x%x, render_status 0x%x, finish_update retry_reason 0x%llx, clone_retry_status 0x%x"
- "v112@?0I8I12Q16Q24Q32Q40I48B52B56B60f64f68f72Q76I84B88Q92Q100f108"
- "v16@?0r^{?=IIQQQQIBBBfffQIBQQf}8"
```
