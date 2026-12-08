## GPUToolsReplay

> `/System/Library/PrivateFrameworks/GPUToolsReplay.framework/GPUToolsReplay`

```diff

-2027.0.37.0.0
-  __TEXT.__text: 0x41e660
+2027.2.5.0.0
+  __TEXT.__text: 0x422c18
   __TEXT.__init_offsets: 0x10
-  __TEXT.__objc_methlist: 0x7c74
-  __TEXT.__const: 0xa560
-  __TEXT.__oslogstring: 0x184f
-  __TEXT.__cstring: 0x10df32
-  __TEXT.__gcc_except_tab: 0x16acc
+  __TEXT.__objc_methlist: 0x7bcc
+  __TEXT.__const: 0xa610
+  __TEXT.__oslogstring: 0x1884
+  __TEXT.__cstring: 0x10e258
+  __TEXT.__gcc_except_tab: 0x173d4
   __TEXT.__ustring: 0x4f6
-  __TEXT.__unwind_info: 0x5a20
+  __TEXT.__unwind_info: 0x5958
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x33deb0
-  __DATA_CONST.__objc_classlist: 0x298
+  __DATA_CONST.__const: 0x33de70
+  __DATA_CONST.__objc_classlist: 0x290
   __DATA_CONST.__objc_catlist: 0x30
-  __DATA_CONST.__objc_protolist: 0x190
+  __DATA_CONST.__objc_protolist: 0x188
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x6860
+  __DATA_CONST.__objc_selrefs: 0x6970
   __DATA_CONST.__objc_protorefs: 0xc0
-  __DATA_CONST.__objc_superrefs: 0x270
+  __DATA_CONST.__objc_superrefs: 0x268
   __DATA_CONST.__objc_arraydata: 0xba0
-  __DATA_CONST.__got: 0x978
+  __DATA_CONST.__got: 0x990
   __AUTH_CONST.__const: 0x1a48
-  __AUTH_CONST.__cfstring: 0xf940
-  __AUTH_CONST.__objc_const: 0xbfb8
+  __AUTH_CONST.__cfstring: 0xfa40
+  __AUTH_CONST.__objc_const: 0xbf98
   __AUTH_CONST.__weak_auth_got: 0x28
-  __AUTH_CONST.__objc_intobj: 0x720
+  __AUTH_CONST.__objc_intobj: 0x738
   __AUTH_CONST.__objc_arrayobj: 0x270
   __AUTH_CONST.__objc_dictobj: 0x820
   __AUTH_CONST.__objc_doubleobj: 0x10
-  __AUTH_CONST.__auth_got: 0xe70
-  __AUTH.__objc_data: 0x19f0
+  __AUTH_CONST.__auth_got: 0xe78
+  __AUTH.__objc_data: 0x19a0
   __AUTH.__thread_vars: 0x78
   __AUTH.__thread_bss: 0x1088
-  __DATA.__objc_ivar: 0x790
-  __DATA.__data: 0x25a8
+  __DATA.__objc_ivar: 0x7a0
+  __DATA.__data: 0x2548
   __DATA.__bss: 0x1528
   __DATA.__common: 0x51
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  Functions: 7371
-  Symbols:   9290
-  CStrings:  18408
+  Functions: 7326
+  Symbols:   9241
+  CStrings:  18424
 
Symbols:
+ +[GTReplayMTLFXFrameInterpolator wrapperWithDevice:descriptor:]
+ -[GTMTLReplayObjectMap attachResidencySetsToMTL4Queue:count:]
+ -[GTMTLReplayObjectMap attachResidencySetsToQueue:count:]
+ -[GTMTLReplayObjectMap detachAllResidencySets]
+ -[GTMTLReplayObjectMap detachResidencySetsFromMTL4Queue:count:]
+ -[GTMTLReplayObjectMap detachResidencySetsFromQueue:count:]
+ -[GTMTLReplayObjectMap fullyDetachResidencySetFromMTL4Queue:]
+ -[GTMTLReplayObjectMap fullyDetachResidencySetFromQueue:]
+ -[GTMTLReplayObjectMap mtl4CounterHeapForKey:]
+ -[GTMTLReplayObjectMap removeMTL4CounterHeapForKey:]
+ -[GTMTLReplayObjectMap setMTL4CounterHeap:forKey:]
+ -[GTMTLReplaySharedBufferRange scalesPlaneTensorAlias:dataPlaneOffset:]
+ -[GTReplayMTLFXFrameInterpolator aspectRatio]
+ -[GTReplayMTLFXFrameInterpolator colorTextureFormat]
+ -[GTReplayMTLFXFrameInterpolator colorTextureUsage]
+ -[GTReplayMTLFXFrameInterpolator colorTexture]
+ -[GTReplayMTLFXFrameInterpolator compositedUITexture]
+ -[GTReplayMTLFXFrameInterpolator contentHeight]
+ -[GTReplayMTLFXFrameInterpolator contentWidth]
+ -[GTReplayMTLFXFrameInterpolator debugTexture]
+ -[GTReplayMTLFXFrameInterpolator deltaTime]
+ -[GTReplayMTLFXFrameInterpolator depthContentOffsetX]
+ -[GTReplayMTLFXFrameInterpolator depthContentOffsetY]
+ -[GTReplayMTLFXFrameInterpolator depthTextureFormat]
+ -[GTReplayMTLFXFrameInterpolator depthTextureUsage]
+ -[GTReplayMTLFXFrameInterpolator depthTexture]
+ -[GTReplayMTLFXFrameInterpolator distortionHeight]
+ -[GTReplayMTLFXFrameInterpolator distortionOffsetX]
+ -[GTReplayMTLFXFrameInterpolator distortionOffsetY]
+ -[GTReplayMTLFXFrameInterpolator distortionTexture]
+ -[GTReplayMTLFXFrameInterpolator distortionWidth]
+ -[GTReplayMTLFXFrameInterpolator encodeToCommandBuffer:]
+ -[GTReplayMTLFXFrameInterpolator encodeToCommandQueue:]
+ -[GTReplayMTLFXFrameInterpolator farPlane]
+ -[GTReplayMTLFXFrameInterpolator fence]
+ -[GTReplayMTLFXFrameInterpolator fieldOfView]
+ -[GTReplayMTLFXFrameInterpolator height]
+ -[GTReplayMTLFXFrameInterpolator initWithDevice:descriptor:]
+ -[GTReplayMTLFXFrameInterpolator inputHeight]
+ -[GTReplayMTLFXFrameInterpolator inputWidth]
+ -[GTReplayMTLFXFrameInterpolator isDepthReversed]
+ -[GTReplayMTLFXFrameInterpolator isUITextureComposited]
+ -[GTReplayMTLFXFrameInterpolator jitterOffsetX]
+ -[GTReplayMTLFXFrameInterpolator jitterOffsetY]
+ -[GTReplayMTLFXFrameInterpolator motionContentOffsetX]
+ -[GTReplayMTLFXFrameInterpolator motionContentOffsetY]
+ -[GTReplayMTLFXFrameInterpolator motionTextureFormat]
+ -[GTReplayMTLFXFrameInterpolator motionTextureUsage]
+ -[GTReplayMTLFXFrameInterpolator motionTexture]
+ -[GTReplayMTLFXFrameInterpolator motionVectorScaleX]
+ -[GTReplayMTLFXFrameInterpolator motionVectorScaleY]
+ -[GTReplayMTLFXFrameInterpolator nearPlane]
+ -[GTReplayMTLFXFrameInterpolator outputHeight]
+ -[GTReplayMTLFXFrameInterpolator outputOffsetX]
+ -[GTReplayMTLFXFrameInterpolator outputOffsetY]
+ -[GTReplayMTLFXFrameInterpolator outputTextureFormat]
+ -[GTReplayMTLFXFrameInterpolator outputTextureUsage]
+ -[GTReplayMTLFXFrameInterpolator outputTexture]
+ -[GTReplayMTLFXFrameInterpolator outputWidth]
+ -[GTReplayMTLFXFrameInterpolator prevColorTexture]
+ -[GTReplayMTLFXFrameInterpolator reset]
+ -[GTReplayMTLFXFrameInterpolator setAspectRatio:]
+ -[GTReplayMTLFXFrameInterpolator setColorTexture:]
+ -[GTReplayMTLFXFrameInterpolator setCompositedUITexture:]
+ -[GTReplayMTLFXFrameInterpolator setContentHeight:]
+ -[GTReplayMTLFXFrameInterpolator setContentWidth:]
+ -[GTReplayMTLFXFrameInterpolator setDebugTexture:]
+ -[GTReplayMTLFXFrameInterpolator setDeltaTime:]
+ -[GTReplayMTLFXFrameInterpolator setDepthContentOffsetX:]
+ -[GTReplayMTLFXFrameInterpolator setDepthContentOffsetY:]
+ -[GTReplayMTLFXFrameInterpolator setDepthReversed:]
+ -[GTReplayMTLFXFrameInterpolator setDepthTexture:]
+ -[GTReplayMTLFXFrameInterpolator setDistortionHeight:]
+ -[GTReplayMTLFXFrameInterpolator setDistortionOffsetX:]
+ -[GTReplayMTLFXFrameInterpolator setDistortionOffsetY:]
+ -[GTReplayMTLFXFrameInterpolator setDistortionTexture:]
+ -[GTReplayMTLFXFrameInterpolator setDistortionWidth:]
+ -[GTReplayMTLFXFrameInterpolator setFarPlane:]
+ -[GTReplayMTLFXFrameInterpolator setFence:]
+ -[GTReplayMTLFXFrameInterpolator setFieldOfView:]
+ -[GTReplayMTLFXFrameInterpolator setHeight:]
+ -[GTReplayMTLFXFrameInterpolator setIsUITextureComposited:]
+ -[GTReplayMTLFXFrameInterpolator setJitterOffsetX:]
+ -[GTReplayMTLFXFrameInterpolator setJitterOffsetY:]
+ -[GTReplayMTLFXFrameInterpolator setMotionContentOffsetX:]
+ -[GTReplayMTLFXFrameInterpolator setMotionContentOffsetY:]
+ -[GTReplayMTLFXFrameInterpolator setMotionTexture:]
+ -[GTReplayMTLFXFrameInterpolator setMotionVectorScaleX:]
+ -[GTReplayMTLFXFrameInterpolator setMotionVectorScaleY:]
+ -[GTReplayMTLFXFrameInterpolator setNearPlane:]
+ -[GTReplayMTLFXFrameInterpolator setOutputOffsetX:]
+ -[GTReplayMTLFXFrameInterpolator setOutputOffsetY:]
+ -[GTReplayMTLFXFrameInterpolator setOutputTexture:]
+ -[GTReplayMTLFXFrameInterpolator setPrevColorTexture:]
+ -[GTReplayMTLFXFrameInterpolator setReset:]
+ -[GTReplayMTLFXFrameInterpolator setShouldResetHistory:]
+ -[GTReplayMTLFXFrameInterpolator setUITexture:]
+ -[GTReplayMTLFXFrameInterpolator setViewToClipMatrix:]
+ -[GTReplayMTLFXFrameInterpolator setWidth:]
+ -[GTReplayMTLFXFrameInterpolator setWorldToViewMatrix:]
+ -[GTReplayMTLFXFrameInterpolator shouldResetHistory]
+ -[GTReplayMTLFXFrameInterpolator uiTextureFormat]
+ -[GTReplayMTLFXFrameInterpolator uiTextureUsage]
+ -[GTReplayMTLFXFrameInterpolator uiTexture]
+ -[GTReplayMTLFXFrameInterpolator viewToClipMatrix]
+ -[GTReplayMTLFXFrameInterpolator width]
+ -[GTReplayMTLFXFrameInterpolator worldToViewMatrix]
+ GCC_except_table1000
+ GCC_except_table1001
+ GCC_except_table1156
+ GCC_except_table1159
+ GCC_except_table1162
+ GCC_except_table1164
+ GCC_except_table1189
+ GCC_except_table1191
+ GCC_except_table1192
+ GCC_except_table1195
+ GCC_except_table1204
+ GCC_except_table1210
+ GCC_except_table1216
+ GCC_except_table1229
+ GCC_except_table1237
+ GCC_except_table1238
+ GCC_except_table1239
+ GCC_except_table1240
+ GCC_except_table1245
+ GCC_except_table1250
+ GCC_except_table1254
+ GCC_except_table1255
+ GCC_except_table1256
+ GCC_except_table1268
+ GCC_except_table1273
+ GCC_except_table1276
+ GCC_except_table1279
+ GCC_except_table1280
+ GCC_except_table1284
+ GCC_except_table1285
+ GCC_except_table1291
+ GCC_except_table1297
+ GCC_except_table1298
+ GCC_except_table1300
+ GCC_except_table1303
+ GCC_except_table1304
+ GCC_except_table1305
+ GCC_except_table1306
+ GCC_except_table1307
+ GCC_except_table1308
+ GCC_except_table1310
+ GCC_except_table1314
+ GCC_except_table1319
+ GCC_except_table1327
+ GCC_except_table1328
+ GCC_except_table1329
+ GCC_except_table1330
+ GCC_except_table1333
+ GCC_except_table1334
+ GCC_except_table1335
+ GCC_except_table1337
+ GCC_except_table1356
+ GCC_except_table1360
+ GCC_except_table1361
+ GCC_except_table1362
+ GCC_except_table1368
+ GCC_except_table1369
+ GCC_except_table1374
+ GCC_except_table1387
+ GCC_except_table1395
+ GCC_except_table1397
+ GCC_except_table1398
+ GCC_except_table1399
+ GCC_except_table1406
+ GCC_except_table1435
+ GCC_except_table1524
+ GCC_except_table1637
+ GCC_except_table1659
+ GCC_except_table1660
+ GCC_except_table1715
+ GCC_except_table1740
+ GCC_except_table1771
+ GCC_except_table1772
+ GCC_except_table1773
+ GCC_except_table1774
+ GCC_except_table1775
+ GCC_except_table1776
+ GCC_except_table1777
+ GCC_except_table1778
+ GCC_except_table1780
+ GCC_except_table1792
+ GCC_except_table1794
+ GCC_except_table1796
+ GCC_except_table1798
+ GCC_except_table1800
+ GCC_except_table1809
+ GCC_except_table1836
+ GCC_except_table1837
+ GCC_except_table1838
+ GCC_except_table1841
+ GCC_except_table1843
+ GCC_except_table1949
+ GCC_except_table1952
+ GCC_except_table1954
+ GCC_except_table1955
+ GCC_except_table1956
+ GCC_except_table1957
+ GCC_except_table1962
+ GCC_except_table1963
+ GCC_except_table1967
+ GCC_except_table1973
+ GCC_except_table1974
+ GCC_except_table1975
+ GCC_except_table1976
+ GCC_except_table1978
+ GCC_except_table1980
+ GCC_except_table1981
+ GCC_except_table1982
+ GCC_except_table1983
+ GCC_except_table1985
+ GCC_except_table1990
+ GCC_except_table2027
+ GCC_except_table2050
+ GCC_except_table2051
+ GCC_except_table2052
+ GCC_except_table2054
+ GCC_except_table2057
+ GCC_except_table2125
+ GCC_except_table2141
+ GCC_except_table2142
+ GCC_except_table2163
+ GCC_except_table2164
+ GCC_except_table2182
+ GCC_except_table2183
+ GCC_except_table2184
+ GCC_except_table2185
+ GCC_except_table2186
+ GCC_except_table2191
+ GCC_except_table2193
+ GCC_except_table2194
+ GCC_except_table2205
+ GCC_except_table2206
+ GCC_except_table2209
+ GCC_except_table2210
+ GCC_except_table2212
+ GCC_except_table2213
+ GCC_except_table2214
+ GCC_except_table2215
+ GCC_except_table222
+ GCC_except_table2260
+ GCC_except_table2262
+ GCC_except_table2269
+ GCC_except_table2270
+ GCC_except_table2271
+ GCC_except_table2274
+ GCC_except_table2284
+ GCC_except_table2300
+ GCC_except_table2312
+ GCC_except_table2321
+ GCC_except_table2324
+ GCC_except_table2326
+ GCC_except_table2331
+ GCC_except_table2334
+ GCC_except_table2341
+ GCC_except_table2343
+ GCC_except_table2345
+ GCC_except_table2357
+ GCC_except_table2363
+ GCC_except_table2364
+ GCC_except_table2369
+ GCC_except_table2379
+ GCC_except_table2380
+ GCC_except_table2381
+ GCC_except_table2383
+ GCC_except_table2384
+ GCC_except_table2388
+ GCC_except_table2389
+ GCC_except_table2390
+ GCC_except_table2391
+ GCC_except_table2392
+ GCC_except_table2393
+ GCC_except_table2395
+ GCC_except_table2396
+ GCC_except_table2397
+ GCC_except_table2399
+ GCC_except_table2402
+ GCC_except_table2403
+ GCC_except_table2406
+ GCC_except_table2410
+ GCC_except_table2411
+ GCC_except_table2412
+ GCC_except_table2413
+ GCC_except_table2415
+ GCC_except_table2418
+ GCC_except_table2419
+ GCC_except_table2425
+ GCC_except_table2429
+ GCC_except_table2430
+ GCC_except_table2432
+ GCC_except_table2441
+ GCC_except_table2448
+ GCC_except_table2449
+ GCC_except_table2450
+ GCC_except_table2453
+ GCC_except_table2454
+ GCC_except_table2455
+ GCC_except_table2457
+ GCC_except_table2458
+ GCC_except_table2459
+ GCC_except_table2801
+ GCC_except_table2806
+ GCC_except_table2878
+ GCC_except_table2882
+ GCC_except_table2886
+ GCC_except_table2888
+ GCC_except_table2905
+ GCC_except_table2912
+ GCC_except_table2921
+ GCC_except_table2923
+ GCC_except_table2925
+ GCC_except_table2927
+ GCC_except_table2928
+ GCC_except_table2929
+ GCC_except_table2930
+ GCC_except_table2931
+ GCC_except_table2932
+ GCC_except_table2933
+ GCC_except_table2935
+ GCC_except_table2947
+ GCC_except_table2962
+ GCC_except_table2963
+ GCC_except_table2972
+ GCC_except_table2980
+ GCC_except_table2986
+ GCC_except_table3009
+ GCC_except_table3019
+ GCC_except_table3021
+ GCC_except_table3022
+ GCC_except_table3023
+ GCC_except_table3044
+ GCC_except_table3045
+ GCC_except_table3047
+ GCC_except_table3048
+ GCC_except_table3049
+ GCC_except_table3050
+ GCC_except_table3060
+ GCC_except_table3061
+ GCC_except_table3062
+ GCC_except_table3095
+ GCC_except_table3096
+ GCC_except_table3097
+ GCC_except_table3098
+ GCC_except_table3099
+ GCC_except_table3100
+ GCC_except_table3107
+ GCC_except_table3114
+ GCC_except_table3152
+ GCC_except_table3157
+ GCC_except_table3158
+ GCC_except_table3290
+ GCC_except_table415
+ GCC_except_table417
+ GCC_except_table418
+ GCC_except_table419
+ GCC_except_table420
+ GCC_except_table421
+ GCC_except_table422
+ GCC_except_table429
+ GCC_except_table436
+ GCC_except_table437
+ GCC_except_table438
+ GCC_except_table440
+ GCC_except_table444
+ GCC_except_table453
+ GCC_except_table464
+ GCC_except_table476
+ GCC_except_table477
+ GCC_except_table479
+ GCC_except_table482
+ GCC_except_table486
+ GCC_except_table488
+ GCC_except_table498
+ GCC_except_table514
+ GCC_except_table522
+ GCC_except_table532
+ GCC_except_table539
+ GCC_except_table549
+ GCC_except_table571
+ GCC_except_table576
+ GCC_except_table577
+ GCC_except_table578
+ GCC_except_table582
+ GCC_except_table613
+ GCC_except_table624
+ GCC_except_table631
+ GCC_except_table633
+ GCC_except_table653
+ GCC_except_table660
+ GCC_except_table666
+ GCC_except_table702
+ GCC_except_table706
+ GCC_except_table707
+ GCC_except_table708
+ GCC_except_table709
+ GCC_except_table712
+ GCC_except_table714
+ GCC_except_table715
+ GCC_except_table719
+ GCC_except_table721
+ GCC_except_table722
+ GCC_except_table723
+ GCC_except_table728
+ GCC_except_table730
+ GCC_except_table732
+ GCC_except_table733
+ GCC_except_table734
+ GCC_except_table741
+ GCC_except_table743
+ GCC_except_table744
+ GCC_except_table745
+ GCC_except_table746
+ GCC_except_table751
+ GCC_except_table752
+ GCC_except_table754
+ GCC_except_table760
+ GCC_except_table761
+ GCC_except_table762
+ GCC_except_table765
+ GCC_except_table769
+ GCC_except_table772
+ GCC_except_table776
+ GCC_except_table777
+ GCC_except_table780
+ GCC_except_table782
+ GCC_except_table811
+ GCC_except_table812
+ GCC_except_table823
+ GCC_except_table824
+ GCC_except_table825
+ GCC_except_table826
+ GCC_except_table829
+ GCC_except_table837
+ GCC_except_table850
+ GCC_except_table851
+ GCC_except_table853
+ GCC_except_table855
+ GCC_except_table862
+ GCC_except_table866
+ GCC_except_table868
+ GCC_except_table871
+ GCC_except_table873
+ GCC_except_table875
+ GCC_except_table886
+ GCC_except_table887
+ GCC_except_table888
+ GCC_except_table890
+ GCC_except_table892
+ GCC_except_table897
+ GCC_except_table903
+ GCC_except_table904
+ GCC_except_table905
+ GCC_except_table909
+ GCC_except_table917
+ GCC_except_table920
+ GCC_except_table931
+ GCC_except_table932
+ GCC_except_table933
+ GCC_except_table941
+ GCC_except_table951
+ GCC_except_table952
+ GCC_except_table954
+ GCC_except_table956
+ GCC_except_table957
+ GCC_except_table959
+ GCC_except_table963
+ GCC_except_table965
+ GCC_except_table966
+ GCC_except_table968
+ GCC_except_table970
+ GCC_except_table982
+ GCC_except_table983
+ GCC_except_table994
+ _ApplyMTL4ColorAttachmentSpecialization
+ _CompareArgumentTableUse
+ _DYTraceDecode_MTL4CommandBuffer_resolveCounterHeap_withRange_intoBuffer_atOffset_waitFence_updateFence
+ _DYTraceDecode_MTL4CommandBuffer_resolveCounterHeap_withRange_intoBuffer_waitFence_updateFence
+ _DYTraceDecode_MTL4CommandBuffer_writeTimestampIntoHeap_atIndex
+ _DYTraceDecode_MTL4Compiler_newRenderPipelineStateBySpecializationWithDescriptor_pipeline_completionHandler
+ _DYTraceDecode_MTL4Compiler_newRenderPipelineStateBySpecializationWithDescriptor_pipeline_error
+ _DYTraceDecode_MTL4ComputeCommandEncoder_writeTimestampWithGranularity_intoHeap_atIndex
+ _DYTraceDecode_MTL4CounterHeap_dealloc
+ _DYTraceDecode_MTL4CounterHeap_invalidateCounterRange
+ _DYTraceDecode_MTL4CounterHeap_resolveCounterRange
+ _DYTraceDecode_MTL4CounterHeap_setLabel
+ _DYTraceDecode_MTL4RenderCommandEncoder_writeTimestampWithGranularity_afterStage_intoHeap_atIndex
+ _DYTraceDecode_MTLDevice_newCounterHeapWithDescriptor_error
+ _DecodeDYMTL4CounterHeapDescriptor
+ _GTCaptureArchive_openSeparateFile
+ _GTSMMTL4Context_getFrameInterpolators
+ _GTSMMTL4Context_getSpatialScalers
+ _GTSMMTL4Context_getTemporalDenoisedScalers
+ _GTSMMTL4Context_getTemporalScalers
+ _GTSMMTL4CounterHeap_init
+ _GTSMMTL4CounterHeap_processTraceFuncWithMap
+ _GTSMMTLBuilder_mtl4CounterHeap
+ _GTSMMTLContext_getMTL4CounterHeaps
+ _GTSMMTLRenderPipelineStateResolved_hasFragmentFunction
+ _GTSMMTLRenderPipelineStateResolved_hasObjectFunction
+ _GTSMMTLRenderPipelineStateResolved_mtl4MeshRender
+ _GTSMMTLRenderPipelineStateResolved_mtl4Render
+ _GTSMMTLRenderPipelineStateResolved_rasterSampleCount
+ _GTSMMTLRenderPipelineState_MTL4TilePipelineDescriptor
+ _GTSMMTLRenderPipelineState_resolve
+ _GTTraceContext_cleanup
+ _MTL4CommandQueue_addResidencySet
+ _MTL4CommandQueue_removeResidencySet
+ _MTLCommandQueue_addResidencySet
+ _MTLCommandQueue_removeResidencySet
+ _MakeMTL4CounterHeapDescriptor
+ _MakeScratchTensorDescriptor
+ _OBJC_CLASS_$_GTReplayFetchCounterHeap
+ _OBJC_CLASS_$_GTReplayMTLFXFrameInterpolator
+ _OBJC_CLASS_$_MTL4CounterHeapDescriptor
+ _OBJC_CLASS_$_NSCountedSet
+ _OBJC_IVAR_$_GTMTLReplayObjectMap._attachedResidencySets
+ _OBJC_IVAR_$_GTMTLReplayObjectMap._attachedResidencySets4
+ _OBJC_IVAR_$_GTMTLReplayObjectMap._mtl4CounterHeaps
+ _OBJC_IVAR_$_GTResourceBindingProvider._lastFetchedDirectBindingsOnly
+ _OBJC_METACLASS_$_GTReplayMTLFXFrameInterpolator
+ _ResolveMTL4ColorAttachmentDefaults
+ _StoreMTL4CounterHeapDescriptorUsingDecode
+ __OBJC_$_CLASS_METHODS_GTReplayMTLFXFrameInterpolator
+ __OBJC_$_INSTANCE_METHODS_GTReplayMTLFXFrameInterpolator
+ __OBJC_$_PROP_LIST_GTReplayMTLFXFrameInterpolator
+ __OBJC_$_PROP_LIST_MTLFXFrameInterpolatorBase
+ __OBJC_$_PROP_LIST_MTLFXFrameInterpolatorSPI
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_MTLFXFrameInterpolator
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_MTLFXFrameInterpolatorBase
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_MTLFXFrameInterpolatorSPI
+ __OBJC_$_PROTOCOL_METHOD_TYPES_MTLFXFrameInterpolator
+ __OBJC_$_PROTOCOL_METHOD_TYPES_MTLFXFrameInterpolatorBase
+ __OBJC_$_PROTOCOL_METHOD_TYPES_MTLFXFrameInterpolatorSPI
+ __OBJC_$_PROTOCOL_REFS_MTLFXFrameInterpolator
+ __OBJC_$_PROTOCOL_REFS_MTLFXFrameInterpolatorBase
+ __OBJC_$_PROTOCOL_REFS_MTLFXFrameInterpolatorSPI
+ __OBJC_CLASS_PROTOCOLS_$_GTReplayMTLFXFrameInterpolator
+ __OBJC_CLASS_RO_$_GTReplayMTLFXFrameInterpolator
+ __OBJC_LABEL_PROTOCOL_$_MTLFXFrameInterpolator
+ __OBJC_LABEL_PROTOCOL_$_MTLFXFrameInterpolatorBase
+ __OBJC_LABEL_PROTOCOL_$_MTLFXFrameInterpolatorSPI
+ __OBJC_METACLASS_RO_$_GTReplayMTLFXFrameInterpolator
+ __OBJC_PROTOCOL_$_MTLFXFrameInterpolator
+ __OBJC_PROTOCOL_$_MTLFXFrameInterpolatorBase
+ __OBJC_PROTOCOL_$_MTLFXFrameInterpolatorSPI
+ __ZL29ShouldInstrumentFragmentStageP21GTMTLReplayControllerRK22GTMTLIndirectResourcesPK11GTTraceFuncyP10apr_pool_t
+ __ZL30ShouldInstrumentICBObjectStageP21GTMTLReplayControllerPK11GTTraceFuncyP10apr_pool_t
+ ___NewResourceData_block_invoke_5
+ _openat
- +[GTReplayMTL4FXTemporalDenoisedScaler wrapperWithDevice:descriptor:compiler:]
- +[GTReplayMTL4FXTemporalScaler wrapperWithDevice:descriptor:compiler:]
- -[GTReplayMTL4FXTemporalDenoisedScaler colorTextureBarrierStages]
- -[GTReplayMTL4FXTemporalDenoisedScaler colorTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler colorTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler colorTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler debugTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler denoiseStrengthMaskTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler denoiseStrengthMaskTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler denoiseStrengthMaskTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler depthTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler depthTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler depthTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler diffuseAlbedoTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler diffuseAlbedoTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler diffuseAlbedoTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler dilatedMotionVectors]
- -[GTReplayMTL4FXTemporalDenoisedScaler encodeToCommandBuffer:]
- -[GTReplayMTL4FXTemporalDenoisedScaler exposureTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler fence]
- -[GTReplayMTL4FXTemporalDenoisedScaler initWithDevice:descriptor:compiler:]
- -[GTReplayMTL4FXTemporalDenoisedScaler inputContentHeight]
- -[GTReplayMTL4FXTemporalDenoisedScaler inputContentMaxScale]
- -[GTReplayMTL4FXTemporalDenoisedScaler inputContentMinScale]
- -[GTReplayMTL4FXTemporalDenoisedScaler inputContentWidth]
- -[GTReplayMTL4FXTemporalDenoisedScaler inputHeight]
- -[GTReplayMTL4FXTemporalDenoisedScaler inputWidth]
- -[GTReplayMTL4FXTemporalDenoisedScaler isDepthReversed]
- -[GTReplayMTL4FXTemporalDenoisedScaler jitterOffsetX]
- -[GTReplayMTL4FXTemporalDenoisedScaler jitterOffsetY]
- -[GTReplayMTL4FXTemporalDenoisedScaler motionTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler motionTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler motionTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler motionVectorScaleX]
- -[GTReplayMTL4FXTemporalDenoisedScaler motionVectorScaleY]
- -[GTReplayMTL4FXTemporalDenoisedScaler normalTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler normalTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler normalTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler outputHeight]
- -[GTReplayMTL4FXTemporalDenoisedScaler outputTextureBarrierStages]
- -[GTReplayMTL4FXTemporalDenoisedScaler outputTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler outputTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler outputTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler outputWidth]
- -[GTReplayMTL4FXTemporalDenoisedScaler preExposure]
- -[GTReplayMTL4FXTemporalDenoisedScaler reactiveMaskTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler reactiveMaskTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler reactiveMaskTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler reactiveTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler reset]
- -[GTReplayMTL4FXTemporalDenoisedScaler roughnessTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler roughnessTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler roughnessTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler setColorTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setColorTextureBarrierStages:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setDebugTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setDenoiseStrengthMaskTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setDepthReversed:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setDepthTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setDiffuseAlbedoTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setExposureTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setFence:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setInputContentHeight:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setInputContentWidth:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setJitterOffsetX:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setJitterOffsetY:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setMotionTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setMotionVectorScaleX:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setMotionVectorScaleY:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setNormalTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setOutputTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setPreExposure:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setReactiveMaskTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setReset:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setRoughnessTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setShouldResetHistory:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setSpecularAlbedoTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setSpecularHitDistanceTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setTransparencyOverlayTexture:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setViewToClipMatrix:]
- -[GTReplayMTL4FXTemporalDenoisedScaler setWorldToViewMatrix:]
- -[GTReplayMTL4FXTemporalDenoisedScaler shouldResetHistory]
- -[GTReplayMTL4FXTemporalDenoisedScaler specularAlbedoTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler specularAlbedoTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler specularAlbedoTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler specularHitDistanceTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler specularHitDistanceTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler specularHitDistanceTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler transparencyOverlayTextureFormat]
- -[GTReplayMTL4FXTemporalDenoisedScaler transparencyOverlayTextureUsage]
- -[GTReplayMTL4FXTemporalDenoisedScaler transparencyOverlayTexture]
- -[GTReplayMTL4FXTemporalDenoisedScaler viewToClipMatrix]
- -[GTReplayMTL4FXTemporalDenoisedScaler worldToViewMatrix]
- -[GTReplayMTL4FXTemporalScaler colorContentOffsetX]
- -[GTReplayMTL4FXTemporalScaler colorContentOffsetY]
- -[GTReplayMTL4FXTemporalScaler colorTextureBarrierStages]
- -[GTReplayMTL4FXTemporalScaler colorTextureFormat]
- -[GTReplayMTL4FXTemporalScaler colorTextureUsage]
- -[GTReplayMTL4FXTemporalScaler colorTexture]
- -[GTReplayMTL4FXTemporalScaler currentViewToClipMatrix]
- -[GTReplayMTL4FXTemporalScaler currentWorldToViewMatrix]
- -[GTReplayMTL4FXTemporalScaler debugTexture]
- -[GTReplayMTL4FXTemporalScaler depthContentOffsetX]
- -[GTReplayMTL4FXTemporalScaler depthContentOffsetY]
- -[GTReplayMTL4FXTemporalScaler depthTextureFormat]
- -[GTReplayMTL4FXTemporalScaler depthTextureUsage]
- -[GTReplayMTL4FXTemporalScaler depthTexture]
- -[GTReplayMTL4FXTemporalScaler dilatedMotionVectors]
- -[GTReplayMTL4FXTemporalScaler encodeToCommandBuffer:]
- -[GTReplayMTL4FXTemporalScaler exposureTexture]
- -[GTReplayMTL4FXTemporalScaler fence]
- -[GTReplayMTL4FXTemporalScaler initWithDevice:descriptor:compiler:]
- -[GTReplayMTL4FXTemporalScaler inputContentHeight]
- -[GTReplayMTL4FXTemporalScaler inputContentMaxScale]
- -[GTReplayMTL4FXTemporalScaler inputContentMinScale]
- -[GTReplayMTL4FXTemporalScaler inputContentWidth]
- -[GTReplayMTL4FXTemporalScaler inputHeight]
- -[GTReplayMTL4FXTemporalScaler inputWidth]
- -[GTReplayMTL4FXTemporalScaler isDepthReversed]
- -[GTReplayMTL4FXTemporalScaler jitterOffsetX]
- -[GTReplayMTL4FXTemporalScaler jitterOffsetY]
- -[GTReplayMTL4FXTemporalScaler motionContentOffsetX]
- -[GTReplayMTL4FXTemporalScaler motionContentOffsetY]
- -[GTReplayMTL4FXTemporalScaler motionTextureFormat]
- -[GTReplayMTL4FXTemporalScaler motionTextureUsage]
- -[GTReplayMTL4FXTemporalScaler motionTexture]
- -[GTReplayMTL4FXTemporalScaler motionVectorScaleX]
- -[GTReplayMTL4FXTemporalScaler motionVectorScaleY]
- -[GTReplayMTL4FXTemporalScaler outputHeight]
- -[GTReplayMTL4FXTemporalScaler outputOffsetX]
- -[GTReplayMTL4FXTemporalScaler outputOffsetY]
- -[GTReplayMTL4FXTemporalScaler outputTextureBarrierStages]
- -[GTReplayMTL4FXTemporalScaler outputTextureFormat]
- -[GTReplayMTL4FXTemporalScaler outputTextureUsage]
- -[GTReplayMTL4FXTemporalScaler outputTexture]
- -[GTReplayMTL4FXTemporalScaler outputWidth]
- -[GTReplayMTL4FXTemporalScaler preExposure]
- -[GTReplayMTL4FXTemporalScaler previousJitterOffset]
- -[GTReplayMTL4FXTemporalScaler previousViewToClipMatrix]
- -[GTReplayMTL4FXTemporalScaler previousWorldToViewMatrix]
- -[GTReplayMTL4FXTemporalScaler reactiveMaskContentOffsetX]
- -[GTReplayMTL4FXTemporalScaler reactiveMaskContentOffsetY]
- -[GTReplayMTL4FXTemporalScaler reactiveMaskTextureFormat]
- -[GTReplayMTL4FXTemporalScaler reactiveMaskTextureUsage]
- -[GTReplayMTL4FXTemporalScaler reactiveMaskTexture]
- -[GTReplayMTL4FXTemporalScaler reactiveTextureUsage]
- -[GTReplayMTL4FXTemporalScaler reset]
- -[GTReplayMTL4FXTemporalScaler setColorContentOffsetX:]
- -[GTReplayMTL4FXTemporalScaler setColorContentOffsetY:]
- -[GTReplayMTL4FXTemporalScaler setColorTexture:]
- -[GTReplayMTL4FXTemporalScaler setColorTextureBarrierStages:]
- -[GTReplayMTL4FXTemporalScaler setCurrentViewToClipMatrix:]
- -[GTReplayMTL4FXTemporalScaler setCurrentWorldToViewMatrix:]
- -[GTReplayMTL4FXTemporalScaler setDebugTexture:]
- -[GTReplayMTL4FXTemporalScaler setDepthContentOffsetX:]
- -[GTReplayMTL4FXTemporalScaler setDepthContentOffsetY:]
- -[GTReplayMTL4FXTemporalScaler setDepthReversed:]
- -[GTReplayMTL4FXTemporalScaler setDepthTexture:]
- -[GTReplayMTL4FXTemporalScaler setExposureTexture:]
- -[GTReplayMTL4FXTemporalScaler setFence:]
- -[GTReplayMTL4FXTemporalScaler setInputContentHeight:]
- -[GTReplayMTL4FXTemporalScaler setInputContentWidth:]
- -[GTReplayMTL4FXTemporalScaler setJitterOffsetX:]
- -[GTReplayMTL4FXTemporalScaler setJitterOffsetY:]
- -[GTReplayMTL4FXTemporalScaler setMotionContentOffsetX:]
- -[GTReplayMTL4FXTemporalScaler setMotionContentOffsetY:]
- -[GTReplayMTL4FXTemporalScaler setMotionTexture:]
- -[GTReplayMTL4FXTemporalScaler setMotionVectorScaleX:]
- -[GTReplayMTL4FXTemporalScaler setMotionVectorScaleY:]
- -[GTReplayMTL4FXTemporalScaler setOutputOffsetX:]
- -[GTReplayMTL4FXTemporalScaler setOutputOffsetY:]
- -[GTReplayMTL4FXTemporalScaler setOutputTexture:]
- -[GTReplayMTL4FXTemporalScaler setPreExposure:]
- -[GTReplayMTL4FXTemporalScaler setPreviousJitterOffset:]
- -[GTReplayMTL4FXTemporalScaler setPreviousViewToClipMatrix:]
- -[GTReplayMTL4FXTemporalScaler setPreviousWorldToViewMatrix:]
- -[GTReplayMTL4FXTemporalScaler setReactiveMaskContentOffsetX:]
- -[GTReplayMTL4FXTemporalScaler setReactiveMaskContentOffsetY:]
- -[GTReplayMTL4FXTemporalScaler setReactiveMaskTexture:]
- -[GTReplayMTL4FXTemporalScaler setReset:]
- -[GTShaderProfilerStreamData dealloc]
- GCC_except_table1003
- GCC_except_table1004
- GCC_except_table1007
- GCC_except_table1019
- GCC_except_table1020
- GCC_except_table1024
- GCC_except_table1025
- GCC_except_table1026
- GCC_except_table1028
- GCC_except_table1029
- GCC_except_table1037
- GCC_except_table1038
- GCC_except_table1039
- GCC_except_table1041
- GCC_except_table1043
- GCC_except_table1044
- GCC_except_table1046
- GCC_except_table1050
- GCC_except_table1052
- GCC_except_table1053
- GCC_except_table1055
- GCC_except_table1057
- GCC_except_table1060
- GCC_except_table1069
- GCC_except_table1070
- GCC_except_table1081
- GCC_except_table1087
- GCC_except_table1088
- GCC_except_table1105
- GCC_except_table1243
- GCC_except_table1249
- GCC_except_table1251
- GCC_except_table1275
- GCC_except_table1296
- GCC_except_table1323
- GCC_except_table1324
- GCC_except_table1325
- GCC_except_table1326
- GCC_except_table1336
- GCC_except_table1340
- GCC_except_table1342
- GCC_except_table1354
- GCC_except_table1365
- GCC_except_table1367
- GCC_except_table1370
- GCC_except_table1371
- GCC_except_table1376
- GCC_except_table1377
- GCC_except_table1383
- GCC_except_table1384
- GCC_except_table1386
- GCC_except_table1390
- GCC_except_table1391
- GCC_except_table1405
- GCC_except_table1413
- GCC_except_table1414
- GCC_except_table1415
- GCC_except_table1416
- GCC_except_table1417
- GCC_except_table1418
- GCC_except_table1419
- GCC_except_table1420
- GCC_except_table1421
- GCC_except_table1423
- GCC_except_table1427
- GCC_except_table1442
- GCC_except_table1445
- GCC_except_table1446
- GCC_except_table1447
- GCC_except_table1449
- GCC_except_table1450
- GCC_except_table1454
- GCC_except_table1455
- GCC_except_table1473
- GCC_except_table1474
- GCC_except_table1475
- GCC_except_table1478
- GCC_except_table1479
- GCC_except_table1480
- GCC_except_table1481
- GCC_except_table1482
- GCC_except_table1483
- GCC_except_table1484
- GCC_except_table1485
- GCC_except_table1486
- GCC_except_table1487
- GCC_except_table1492
- GCC_except_table1521
- GCC_except_table1534
- GCC_except_table1538
- GCC_except_table1546
- GCC_except_table1610
- GCC_except_table1723
- GCC_except_table1745
- GCC_except_table1746
- GCC_except_table1801
- GCC_except_table1826
- GCC_except_table1857
- GCC_except_table1858
- GCC_except_table1859
- GCC_except_table1860
- GCC_except_table1861
- GCC_except_table1862
- GCC_except_table1863
- GCC_except_table1864
- GCC_except_table1866
- GCC_except_table1878
- GCC_except_table1880
- GCC_except_table1882
- GCC_except_table1884
- GCC_except_table1886
- GCC_except_table1895
- GCC_except_table1922
- GCC_except_table1923
- GCC_except_table1924
- GCC_except_table1927
- GCC_except_table1929
- GCC_except_table2035
- GCC_except_table2038
- GCC_except_table2040
- GCC_except_table2041
- GCC_except_table2042
- GCC_except_table2043
- GCC_except_table2048
- GCC_except_table2059
- GCC_except_table2060
- GCC_except_table2061
- GCC_except_table2062
- GCC_except_table2064
- GCC_except_table2066
- GCC_except_table2067
- GCC_except_table2068
- GCC_except_table2069
- GCC_except_table2071
- GCC_except_table2076
- GCC_except_table2113
- GCC_except_table2135
- GCC_except_table2136
- GCC_except_table2137
- GCC_except_table2138
- GCC_except_table2143
- GCC_except_table2222
- GCC_except_table2223
- GCC_except_table223
- GCC_except_table2245
- GCC_except_table2246
- GCC_except_table2275
- GCC_except_table2276
- GCC_except_table2287
- GCC_except_table2288
- GCC_except_table2291
- GCC_except_table2292
- GCC_except_table2293
- GCC_except_table2294
- GCC_except_table2295
- GCC_except_table2296
- GCC_except_table2297
- GCC_except_table2306
- GCC_except_table2342
- GCC_except_table2346
- GCC_except_table2347
- GCC_except_table2348
- GCC_except_table2349
- GCC_except_table2356
- GCC_except_table2366
- GCC_except_table2382
- GCC_except_table2385
- GCC_except_table2398
- GCC_except_table2407
- GCC_except_table2409
- GCC_except_table2426
- GCC_except_table2427
- GCC_except_table2428
- GCC_except_table2433
- GCC_except_table2436
- GCC_except_table2438
- GCC_except_table2440
- GCC_except_table2446
- GCC_except_table2462
- GCC_except_table2463
- GCC_except_table2464
- GCC_except_table2467
- GCC_except_table2471
- GCC_except_table2472
- GCC_except_table2473
- GCC_except_table2474
- GCC_except_table2475
- GCC_except_table2476
- GCC_except_table2477
- GCC_except_table2478
- GCC_except_table2479
- GCC_except_table2480
- GCC_except_table2482
- GCC_except_table2485
- GCC_except_table2486
- GCC_except_table2487
- GCC_except_table2489
- GCC_except_table2493
- GCC_except_table2494
- GCC_except_table2495
- GCC_except_table2496
- GCC_except_table2497
- GCC_except_table2498
- GCC_except_table2500
- GCC_except_table2501
- GCC_except_table2502
- GCC_except_table2507
- GCC_except_table2508
- GCC_except_table2512
- GCC_except_table2513
- GCC_except_table2515
- GCC_except_table2517
- GCC_except_table2518
- GCC_except_table2524
- GCC_except_table2530
- GCC_except_table2531
- GCC_except_table2532
- GCC_except_table2533
- GCC_except_table2535
- GCC_except_table2536
- GCC_except_table2537
- GCC_except_table2538
- GCC_except_table2540
- GCC_except_table2541
- GCC_except_table2542
- GCC_except_table2549
- GCC_except_table2949
- GCC_except_table2953
- GCC_except_table2957
- GCC_except_table2959
- GCC_except_table2976
- GCC_except_table2983
- GCC_except_table2992
- GCC_except_table2994
- GCC_except_table2996
- GCC_except_table2998
- GCC_except_table2999
- GCC_except_table3000
- GCC_except_table3001
- GCC_except_table3002
- GCC_except_table3003
- GCC_except_table3004
- GCC_except_table3006
- GCC_except_table3033
- GCC_except_table3034
- GCC_except_table3051
- GCC_except_table3057
- GCC_except_table3080
- GCC_except_table3089
- GCC_except_table3090
- GCC_except_table3093
- GCC_except_table3094
- GCC_except_table3115
- GCC_except_table3116
- GCC_except_table3118
- GCC_except_table3120
- GCC_except_table3121
- GCC_except_table3131
- GCC_except_table3132
- GCC_except_table3133
- GCC_except_table3163
- GCC_except_table3166
- GCC_except_table3167
- GCC_except_table3168
- GCC_except_table3169
- GCC_except_table3170
- GCC_except_table3171
- GCC_except_table3178
- GCC_except_table3185
- GCC_except_table3190
- GCC_except_table3223
- GCC_except_table3228
- GCC_except_table3229
- GCC_except_table3361
- GCC_except_table502
- GCC_except_table504
- GCC_except_table505
- GCC_except_table506
- GCC_except_table508
- GCC_except_table509
- GCC_except_table516
- GCC_except_table523
- GCC_except_table531
- GCC_except_table540
- GCC_except_table551
- GCC_except_table563
- GCC_except_table564
- GCC_except_table566
- GCC_except_table569
- GCC_except_table573
- GCC_except_table575
- GCC_except_table585
- GCC_except_table594
- GCC_except_table601
- GCC_except_table611
- GCC_except_table612
- GCC_except_table619
- GCC_except_table636
- GCC_except_table658
- GCC_except_table663
- GCC_except_table664
- GCC_except_table665
- GCC_except_table669
- GCC_except_table696
- GCC_except_table700
- GCC_except_table713
- GCC_except_table788
- GCC_except_table789
- GCC_except_table793
- GCC_except_table794
- GCC_except_table795
- GCC_except_table796
- GCC_except_table798
- GCC_except_table799
- GCC_except_table801
- GCC_except_table805
- GCC_except_table806
- GCC_except_table807
- GCC_except_table808
- GCC_except_table809
- GCC_except_table810
- GCC_except_table815
- GCC_except_table817
- GCC_except_table828
- GCC_except_table830
- GCC_except_table831
- GCC_except_table832
- GCC_except_table833
- GCC_except_table834
- GCC_except_table839
- GCC_except_table840
- GCC_except_table841
- GCC_except_table849
- GCC_except_table856
- GCC_except_table859
- GCC_except_table864
- GCC_except_table867
- GCC_except_table869
- GCC_except_table889
- GCC_except_table899
- GCC_except_table906
- GCC_except_table907
- GCC_except_table908
- GCC_except_table911
- GCC_except_table912
- GCC_except_table913
- GCC_except_table914
- GCC_except_table924
- GCC_except_table925
- GCC_except_table934
- GCC_except_table935
- GCC_except_table940
- GCC_except_table953
- GCC_except_table955
- GCC_except_table958
- GCC_except_table960
- GCC_except_table962
- GCC_except_table974
- GCC_except_table975
- GCC_except_table977
- GCC_except_table979
- GCC_except_table984
- GCC_except_table985
- GCC_except_table990
- GCC_except_table991
- GCC_except_table992
- GCC_except_table996
- GCC_except_table997
- _DYTraceDecode_MTL4FXTemporalScaler_executionMode
- _GTCaptureArchive_confinedSeparateFilePath
- _GTFenum_isSetArgumentTable
- _GTFileSystem_open
- _GTSMMTLRenderPipelineState_fragmentFunction
- _GTSMMTLRenderPipelineState_rasterSampleCount
- _GTTraceDispatch_createArgumentTableStateMapFromParams
- _GTTraceDispatch_reconstructArgumentTableState
- _GTTraceDispatch_setArgumentTableStateForGPUCommandStage
- _OBJC_CLASS_$_GTReplayMTL4FXTemporalDenoisedScaler
- _OBJC_CLASS_$_GTReplayMTL4FXTemporalScaler
- _OBJC_METACLASS_$_GTReplayMTL4FXTemporalDenoisedScaler
- _OBJC_METACLASS_$_GTReplayMTL4FXTemporalScaler
- __OBJC_$_CLASS_METHODS_GTReplayMTL4FXTemporalDenoisedScaler
- __OBJC_$_CLASS_METHODS_GTReplayMTL4FXTemporalScaler
- __OBJC_$_INSTANCE_METHODS_GTReplayMTL4FXTemporalDenoisedScaler
- __OBJC_$_INSTANCE_METHODS_GTReplayMTL4FXTemporalScaler
- __OBJC_$_PROP_LIST_GTReplayMTL4FXTemporalDenoisedScaler
- __OBJC_$_PROP_LIST_GTReplayMTL4FXTemporalScaler
- __OBJC_$_PROP_LIST_MTL4FXTemporalDenoisedScalerSPI
- __OBJC_$_PROP_LIST_MTL4FXTemporalScalerSPI
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_MTL4FXTemporalDenoisedScaler
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_MTL4FXTemporalDenoisedScalerSPI
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_MTL4FXTemporalScaler
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_MTL4FXTemporalScalerSPI
- __OBJC_$_PROTOCOL_METHOD_TYPES_MTL4FXTemporalDenoisedScaler
- __OBJC_$_PROTOCOL_METHOD_TYPES_MTL4FXTemporalDenoisedScalerSPI
- __OBJC_$_PROTOCOL_METHOD_TYPES_MTL4FXTemporalScaler
- __OBJC_$_PROTOCOL_METHOD_TYPES_MTL4FXTemporalScalerSPI
- __OBJC_$_PROTOCOL_REFS_MTL4FXTemporalDenoisedScaler
- __OBJC_$_PROTOCOL_REFS_MTL4FXTemporalDenoisedScalerSPI
- __OBJC_$_PROTOCOL_REFS_MTL4FXTemporalScaler
- __OBJC_$_PROTOCOL_REFS_MTL4FXTemporalScalerSPI
- __OBJC_CLASS_PROTOCOLS_$_GTReplayMTL4FXTemporalDenoisedScaler
- __OBJC_CLASS_PROTOCOLS_$_GTReplayMTL4FXTemporalScaler
- __OBJC_CLASS_RO_$_GTReplayMTL4FXTemporalDenoisedScaler
- __OBJC_CLASS_RO_$_GTReplayMTL4FXTemporalScaler
- __OBJC_LABEL_PROTOCOL_$_MTL4FXTemporalDenoisedScaler
- __OBJC_LABEL_PROTOCOL_$_MTL4FXTemporalDenoisedScalerSPI
- __OBJC_LABEL_PROTOCOL_$_MTL4FXTemporalScaler
- __OBJC_LABEL_PROTOCOL_$_MTL4FXTemporalScalerSPI
- __OBJC_METACLASS_RO_$_GTReplayMTL4FXTemporalDenoisedScaler
- __OBJC_METACLASS_RO_$_GTReplayMTL4FXTemporalScaler
- __OBJC_PROTOCOL_$_MTL4FXTemporalDenoisedScaler
- __OBJC_PROTOCOL_$_MTL4FXTemporalDenoisedScalerSPI
- __OBJC_PROTOCOL_$_MTL4FXTemporalScaler
- __OBJC_PROTOCOL_$_MTL4FXTemporalScalerSPI
- __ZL29ShouldInstrumentFragmentStageP21GTMTLReplayControllerRK22GTMTLIndirectResourcesPK11GTTraceFuncy
- __ZL30ShouldInstrumentICBObjectStageP21GTMTLReplayControllerPK11GTTraceFuncy
- ___67-[GTReplayMTL4FXTemporalScaler initWithDevice:descriptor:compiler:]_block_invoke
- ___75-[GTReplayMTL4FXTemporalDenoisedScaler initWithDevice:descriptor:compiler:]_block_invoke
- ___block_descriptor_56_e8_32s40s48s_e29_"<MTL4FXTemporalScaler>"8?0ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s48s_e37_"<MTL4FXTemporalDenoisedScaler>"8?0ls32l8s40l8s48l8
- _apr_pool_terminate
- _apr_terminate
CStrings:
+ "-TimestampFrequency"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GPUToolsDevice/data_source/GTDataSource_load.m:724"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GPUToolsDevice/data_source/GTDataSource_load.m:745"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GPUToolsDevice/data_source/GTDataSource_restores.c:310"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/net/GTCaptureArchive.c:283"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/net/GTCaptureArchive.c:413"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/net/GTCaptureArchive.c:712"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_accessTracking.mm:6984"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_accessTracking.mm:7007"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_argumentBuffers.m:2102"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_loadArchive.m:2478"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_shaderDebugger_internal.m:2184"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_shaderDebugger_internal.m:5991"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func.c:1140"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func.c:1562"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func.c:479"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10030"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10074"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10085"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10107"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10140"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10184"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10195"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10217"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10459"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10492"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10525"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10536"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10558"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10580"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10690"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10701"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10745"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10778"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10789"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10811"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10833"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10932"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10943"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10976"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10987"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:11278"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:11345"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2519"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2541"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2936"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2958"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2980"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:3002"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:3041"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:3063"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:3085"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:3107"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4260"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4517"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4550"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4610"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:471"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4710"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:482"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:493"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4959"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5069"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5080"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5146"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5196"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5207"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5262"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5328"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5372"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5394"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:549"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:571"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:6800"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:8611"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:8633"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9551"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9826"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9859"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9892"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9903"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9936"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9958"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/sm/GTSMMTLBuilder.c:2657"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/sm/GTSMMTLRenderPipelineStateResolved.c:28"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/trace/GTTraceContext.c:170"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/trackers/GTResourceBinding.m:158"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/trackers/GTResourceBinding.m:3013"
+ "Counter heap not found"
+ "Counter heap resolve returned nil"
+ "Harvest heap"
+ "Harvesting counter heap %llu (%s) range: %llu - %llu"
+ "MTL4CounterHeap"
+ "MTL4CounterHeap-0x%llx-Fetch"
+ "Pre-play for profiling"
+ "Rewind for profiling"
+ "file.fd >= 0"
+ "kDYFEMTL4CounterHeap_dealloc"
+ "kDYFEMTL4CounterHeap_invalidateCounterRange"
+ "kDYFEMTL4CounterHeap_resolveCounterRange"
+ "kDYFEMTL4CounterHeap_setLabel"
+ "memcmp((const char*)bytes + offset, (\"CUtt\"), sizeof(\"CUtt\")) == 0"
+ "memcmp((const char*)bytes + offset, (\"Ct@2ul@2ultt\"), sizeof(\"Ct@2ul@2ultt\")) == 0"
+ "memcmp((const char*)bytes + offset, (\"Ct@2ultultt\"), sizeof(\"Ct@2ultultt\")) == 0"
+ "memcmp((const char*)bytes + offset, (\"Culultul\"), sizeof(\"Culultul\")) == 0"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GPUToolsDevice/data_source/GTDataSource_load.m:726"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GPUToolsDevice/data_source/GTDataSource_load.m:747"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GPUToolsDevice/data_source/GTDataSource_restores.c:314"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/net/GTCaptureArchive.c:278"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/net/GTCaptureArchive.c:408"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/net/GTCaptureArchive.c:719"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_accessTracking.mm:7100"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_accessTracking.mm:7123"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_argumentBuffers.m:2083"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_loadArchive.m:2452"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_shaderDebugger_internal.m:2183"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTMTLReplay_shaderDebugger_internal.m:5986"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func.c:1137"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func.c:1559"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func.c:478"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10043"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10054"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10076"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10318"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10351"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10384"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10395"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10417"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10439"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10549"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10560"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10604"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10637"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10648"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10670"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10692"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10791"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10802"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10835"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:10846"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:11137"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:11204"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2389"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2411"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2806"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2828"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2850"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2872"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2911"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2933"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2955"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:2977"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:394"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4130"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:438"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4387"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4420"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4480"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4580"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:460"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4829"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4939"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:4950"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5016"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5066"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5077"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5132"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:516"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5198"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5242"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:5264"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:538"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:6659"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:8470"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:8492"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9410"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9685"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9718"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9751"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9762"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9795"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9817"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9889"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9933"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9944"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9966"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/replayer/GTTraceFbuf2Func_mtl.c.inl:9999"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/sm/GTSMMTLBuilder.c:2613"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/trace/GTTraceContext.c:162"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/trackers/GTResourceBinding.m:157"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/GPUToolsDevice/GPUTools/GTMTLCapture/trackers/GTResourceBinding.m:3012"
- "@\"<MTL4FXTemporalDenoisedScaler>\"8@?0"
- "@\"<MTL4FXTemporalScaler>\"8@?0"
- "fd > 0"
```
