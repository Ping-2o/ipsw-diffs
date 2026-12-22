## CoreImage

> `/System/Library/Frameworks/CoreImage.framework/CoreImage`

```diff

-1667.22.1.0.0
-  __TEXT.__text: 0x3497a0
-  __TEXT.__objc_methlist: 0x159b0
+1667.60.3.0.0
+  __TEXT.__text: 0x34ddb4
+  __TEXT.__objc_methlist: 0x15a10
   __TEXT.__const: 0xe198
-  __TEXT.__gcc_except_tab: 0xa868
-  __TEXT.__cstring: 0x1049a8
-  __TEXT.__oslogstring: 0xb283
-  __TEXT.__dlopen_cstrs: 0x3fd
+  __TEXT.__gcc_except_tab: 0xa934
+  __TEXT.__cstring: 0x104c88
+  __TEXT.__oslogstring: 0xb51f
+  __TEXT.__dlopen_cstrs: 0x445
   __TEXT.__runtimeheader: 0x15aa4
   __TEXT.__cikl2metal_pre: 0x54b
   __TEXT.__grain: 0x105040
-  __TEXT.__unwind_info: 0xa8a8
+  __TEXT.__unwind_info: 0xa960
   __TEXT.__eh_frame: 0x350
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x64d8
+  __DATA_CONST.__const: 0x65b8
   __DATA_CONST.__objc_classlist: 0x1078
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x88
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x8e50
+  __DATA_CONST.__objc_selrefs: 0x8ea0
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x360
   __DATA_CONST.__objc_arraydata: 0x1488
-  __DATA_CONST.__got: 0xaf8
+  __DATA_CONST.__got: 0xb28
   __AUTH_CONST.__const: 0xde40
-  __AUTH_CONST.__cfstring: 0x1dba0
-  __AUTH_CONST.__objc_const: 0x2b4c0
+  __AUTH_CONST.__cfstring: 0x1dd00
+  __AUTH_CONST.__objc_const: 0x2b500
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__objc_intobj: 0xdc8
   __AUTH_CONST.__objc_dictobj: 0x410
   __AUTH_CONST.__objc_doubleobj: 0x2a40
   __AUTH_CONST.__objc_floatobj: 0x2e0
   __AUTH_CONST.__objc_arrayobj: 0x198
-  __AUTH_CONST.__auth_got: 0x1858
-  __AUTH.__objc_data: 0x9dd0
+  __AUTH_CONST.__auth_got: 0x1898
+  __AUTH.__objc_data: 0x9a88
   __AUTH.__data: 0x278a0
-  __DATA.__objc_ivar: 0x1fc0
+  __DATA.__objc_ivar: 0x1fc4
   __DATA.__data: 0x67a8
-  __DATA.__bss: 0x3ae8
+  __DATA.__bss: 0x3af0
   __DATA.__common: 0x38
-  __DATA_DIRTY.__objc_data: 0x6e0
+  __DATA_DIRTY.__objc_data: 0xa28
   __DATA_DIRTY.__data: 0x4
   __DATA_DIRTY.__crash_info: 0x148
-  __DATA_DIRTY.__bss: 0x688
+  __DATA_DIRTY.__bss: 0x6a0
   __DATA_DIRTY.__common: 0x22c
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/ColorSync.framework/ColorSync

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 360E3550-7C29-3ACF-80A2-1E444390BA52
-  Functions: 15164
-  Symbols:   26333
-  CStrings:  8881
+  UUID: 119DC912-5035-33C3-9F5A-0A35F4EB947C
+  Functions: 15209
+  Symbols:   26396
+  CStrings:  8904
 
Symbols:
+ +[CIContextCache currentEntryCount]
+ +[CIContextCache peakEntryCount]
+ +[CIRAWFilter downloadAllResourcesWithTimeout:completionHandler:]
+ -[CIImage isMonochrome]
+ -[CIKernelLibrary fallbackLibraryForFunctionName:]
+ -[CIKernelLibrary sliceLibraries]
+ -[CIKernelLibrary stitchableLibraryForFunctionName:]
+ -[CIRAWFilterImpl rawSensorPattern]
+ GCC_except_table156
+ GCC_except_table159
+ GCC_except_table164
+ GCC_except_table175
+ GCC_except_table178
+ GCC_except_table186
+ GCC_except_table198
+ GCC_except_table211
+ GCC_except_table221
+ GCC_except_table228
+ GCC_except_table280
+ GCC_except_table285
+ GCC_except_table331
+ GCC_except_table341
+ GCC_except_table400
+ GCC_except_table409
+ GCC_except_table486
+ _CGColorSpaceContainsISO5Metadata
+ _CGColorSpaceCopyColorSyncProfile
+ _CGColorSpaceGetISO5Headroom
+ _CIMetalDeviceSupportsDynamicLibraries
+ _CIMetalFunctionImportsCoreImageDylib
+ _CIRAWFilterDownloadNotNeeded
+ _CIRAWFilterStartDownload
+ _CI_SIMULATE_NO_METAL_DYLIB_SUPPORT
+ _ColorSyncProfileCopyData
+ _ColorSyncProfileCreate
+ _ColorSyncProfileCreateCopyWithISO5Metadata
+ _ColorSyncProfileGetCICPInfo
+ _ColorSyncProfileGetISO5AverageLightLevel
+ _GetSurfaceCacheEntryCount
+ _GetSurfaceCachePeakEntryCount
+ _OBJC_CLASS_$_NSLock
+ _OBJC_IVAR_$_CIKernelLibrary._slice_libraries
+ _RawCameraLibraryCore
+ _RawCameraLibraryCore.frameworkLibrary
+ __ZGVZ34CI_SIMULATE_NO_METAL_DYLIB_SUPPORTE1v
+ __ZL19CreateNewMTLTexturePU19objcproto9MTLDevice11objc_objectP11__IOSurfacej
+ __ZL21CCPortraitLibraryCorePPc
+ __ZL25applyMetalUserAnnotationsP15CIKernelLibraryPKcRjRN2CI11PixelFormatE
+ __ZN18CIKernelReflection38reflectLegacyWithStitchableAnnotationsEP15CIKernelLibraryS1_PKcPP7NSError
+ __ZN2CI44ColorSpaceCreateCopyWithISO5HeadroomMetadataEP12CGColorSpaceff
+ __ZN2CI6CGNode15restore_cgimageENS_10ImageIndexENS_22ImageLeafContentDigestEP7CGImageS4_PU28objcproto17OS_dispatch_queue8NSObject
+ __ZN2CI6CGNodeC1EiNS_10ImageIndexEP7CGImageS3_NS_22ImageLeafContentDigestEPU28objcproto17OS_dispatch_queue8NSObjectNS_11PixelFormatENS_8EdgeModeEbb
+ __ZN2CI6CGNodeC2EiNS_10ImageIndexEP7CGImageS3_NS_22ImageLeafContentDigestEPU28objcproto17OS_dispatch_queue8NSObjectNS_11PixelFormatENS_8EdgeModeEbb
+ __ZN2CI7CGImage18updateDecodedImageEv
+ __ZN2CIL22subdivide_program_roisEPNS_7ContextEmPNS_4NodeE6CGRectPNSt3__13mapIPKS2_NS_13useCountDepthENS5_4lessIS8_EENS5_9allocatorINS5_4pairIKS8_S9_EEEEEEbRKNS5_6vectorIS8_NSC_IS8_EEEERNS5_5dequeIPKNS_11ProgramNodeENSC_ISR_EEEERSL_Rm
+ __ZN2CIL25fillBlockFromDataProviderEP14CGDataProvidermP11__IOSurface
+ __ZN2CIL27pqOrExtendedRangeLightlevelEP12CGColorSpace
+ __ZN2CIL29gather_rois_for_program_graphEPNS_7ContextEPKcPNS_11ProgramNodeE6CGRectRKNSt3__16vectorIS6_NS7_9allocatorIS6_EEEERmm
+ __ZNK2CI18TagColorSpaceImage10lightlevelEv
+ __ZNSt3__111__introsortINS_17_ClassicAlgPolicyERZL21fatMetalLibrarySlicesP6NSDataE3$_0P20FatMetalLibrarySliceLb0EEEvT1_S8_T0_NS_15iterator_traitsIS8_E15difference_typeEb
+ __ZNSt3__119__allocate_at_leastB9fqn220106INS_9allocatorI20FatMetalLibrarySliceEENS_16allocator_traitsIS3_EEEENS_19__allocation_resultINT0_7pointerENS7_9size_typeEEERT_m
+ __ZNSt3__127__insertion_sort_incompleteB9fqn220106INS_17_ClassicAlgPolicyERZL21fatMetalLibrarySlicesP6NSDataE3$_0P20FatMetalLibrarySliceEEbT1_S8_T0_
+ __ZNSt3__16vectorI20FatMetalLibrarySliceNS_9allocatorIS1_EEE20__throw_length_errorB9fqn220106Ev
+ __ZNSt3__16vectorI20FatMetalLibrarySliceNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRKS1_EEEPS1_DpOT_
+ __ZNSt3__17__sort5B9fqn220106INS_17_ClassicAlgPolicyERZL21fatMetalLibrarySlicesP6NSDataE3$_0P20FatMetalLibrarySliceLi0EEEvT1_S8_S8_S8_S8_T0_
+ __ZZ34CI_SIMULATE_NO_METAL_DYLIB_SUPPORTE1v
+ __ZZN2CI7CGImage18updateDecodedImageEvEN3$_08__invokeEPvPKvm
+ __ZZN2CI7CGImage18updateDecodedImageEvEN3$_18__invokeEPvPKvm
+ __ZZN2CIL21rebuild_and_subdivideEPNS_7ContextEPNS_11ProgramNodeE6CGRectRKNSt3__13mapIPKNS_4NodeENS_13useCountDepthENS5_4lessIS9_EENS5_9allocatorINS5_4pairIKS9_SA_EEEEEERKNS5_6vectorIS9_NSD_IS9_EEEERNS5_5dequeIPKS2_NSD_ISS_EEEERSN_RmRKNSL_IS4_NSD_IS4_EEEEmEN13SignpostTimerD1Ev
+ __ZZN2CIL29gather_rois_for_program_graphEPNS_7ContextEPKcPNS_11ProgramNodeE6CGRectRKNSt3__16vectorIS6_NS7_9allocatorIS6_EEEERmmEN13SignpostTimerD1Ev
+ ___102-[CIContext(ImageRepresentation) _addGainMap:session:imageHandle:containerFormat:options:orientation:]_block_invoke
+ ___CIRAWFilterDownloadNotNeeded_block_invoke
+ ___CIRAWFilterStartDownload_block_invoke
+ ___CIRAWFilterStartDownload_block_invoke_2
+ ___CIRAWFilterStartDownload_block_invoke_3
+ ___GetSurfaceCacheEntryCount_block_invoke
+ ___GetSurfaceCachePeakEntryCount_block_invoke
+ ___RawCameraLibraryCore_block_invoke
+ ____ZL14getFlexMapInfoPK15CGImageMetadata_block_invoke
+ ____ZN2CIL21rebuild_and_subdivideEPNS_7ContextEPNS_11ProgramNodeE6CGRectRKNSt3__13mapIPKNS_4NodeENS_13useCountDepthENS5_4lessIS9_EENS5_9allocatorINS5_4pairIKS9_SA_EEEEEERKNS5_6vectorIS9_NSD_IS9_EEEERNS5_5dequeIPKS2_NSD_ISS_EEEERSN_RmRKNSL_IS4_NSD_IS4_EEEEm_block_invoke
+ ____ZN2CIL21rebuild_and_subdivideEPNS_7ContextEPNS_11ProgramNodeE6CGRectRKNSt3__13mapIPKNS_4NodeENS_13useCountDepthENS5_4lessIS9_EENS5_9allocatorINS5_4pairIKS9_SA_EEEEEERKNS5_6vectorIS9_NSD_IS9_EEEERNS5_5dequeIPKS2_NSD_ISS_EEEERSN_RmRKNSL_IS4_NSD_IS4_EEEEm_block_invoke_2
+ ____ZN2CIL25fillBlockFromDataProviderEP14CGDataProvidermP11__IOSurface_block_invoke
+ ___block_descriptor_48_e8_32o40b_e5_v8?0ls40l8s32l8
+ ___block_descriptor_48_e8_32o40b_e8_v12?0B8ls40l8s32l8
+ ___block_descriptor_56_e8_32o40b48r_e17_v16?0"NSError"8ls32l8r48l8s40l8
+ ___block_descriptor_76_e23_v16?0r^{__IOSurface=}8l
+ ___getRCModelDownloadStartSymbolLoc_block_invoke
+ _audit_stringRawCamera
+ _getRCModelDownloadStartSymbolLoc
+ _getRCModelDownloadStartSymbolLoc.ptr
+ _kColorSyncAverageLightLevel
+ _kColorSyncCLLInfo
+ _kColorSyncMaxLightLevel
+ _kColorSyncPrimaries
+ _kColorSyncReferenceWhite
- GCC_except_table157
- GCC_except_table161
- GCC_except_table165
- GCC_except_table172
- GCC_except_table185
- GCC_except_table187
- GCC_except_table203
- GCC_except_table213
- GCC_except_table219
- GCC_except_table223
- GCC_except_table279
- GCC_except_table318
- GCC_except_table342
- GCC_except_table352
- GCC_except_table398
- GCC_except_table407
- GCC_except_table484
- __ZL27_cgImageProviderGetPropertyP15CGImageProviderPK10__CFString
- __ZN2CI6CGNode15restore_cgimageENS_10ImageIndexENS_22ImageLeafContentDigestEP7CGImagePU28objcproto17OS_dispatch_queue8NSObject
- __ZN2CI6CGNodeC1EiNS_10ImageIndexEP7CGImageNS_22ImageLeafContentDigestEPU28objcproto17OS_dispatch_queue8NSObjectNS_11PixelFormatENS_8EdgeModeEbb
- __ZN2CI6CGNodeC2EiNS_10ImageIndexEP7CGImageNS_22ImageLeafContentDigestEPU28objcproto17OS_dispatch_queue8NSObjectNS_11PixelFormatENS_8EdgeModeEbb
- __ZN2CIL22subdivide_program_roisEPNS_7ContextEPNS_4NodeE6CGRectPNSt3__13mapIPKS2_NS_13useCountDepthENS5_4lessIS8_EENS5_9allocatorINS5_4pairIKS8_S9_EEEEEEbRKNS5_6vectorIS8_NSC_IS8_EEEERNS5_5dequeIPKNS_11ProgramNodeENSC_ISR_EEEERSL_Rm
- __ZN2CIL29gather_rois_for_program_graphEPNS_7ContextEPKcPNS_11ProgramNodeE6CGRectRKNSt3__16vectorIS6_NS7_9allocatorIS6_EEEERm
- __ZNSt3__15dequeIPN2CI17SurfaceCacheEntryENS_9allocatorIS3_EEE26__maybe_remove_front_spareB9fqn220106Eb
- __ZNSt3__15dequeIPN2CI17SurfaceCacheEntryENS_9allocatorIS3_EEE9pop_frontEv
- __ZZN2CIL21rebuild_and_subdivideEPNS_7ContextEPNS_11ProgramNodeE6CGRectRKNSt3__13mapIPKNS_4NodeENS_13useCountDepthENS5_4lessIS9_EENS5_9allocatorINS5_4pairIKS9_SA_EEEEEERKNS5_6vectorIS9_NSD_IS9_EEEERNS5_5dequeIPKS2_NSD_ISS_EEEERSN_RmRKNSL_IS4_NSD_IS4_EEEEEN13SignpostTimerD1Ev
- __ZZN2CIL29gather_rois_for_program_graphEPNS_7ContextEPKcPNS_11ProgramNodeE6CGRectRKNSt3__16vectorIS6_NS7_9allocatorIS6_EEEERmEN13SignpostTimerD1Ev
- ___62-[CIRAWFilter downloadResourcesWithTimeout:completionHandler:]_block_invoke
- ____ZN2CIL21rebuild_and_subdivideEPNS_7ContextEPNS_11ProgramNodeE6CGRectRKNSt3__13mapIPKNS_4NodeENS_13useCountDepthENS5_4lessIS9_EENS5_9allocatorINS5_4pairIKS9_SA_EEEEEERKNS5_6vectorIS9_NSD_IS9_EEEERNS5_5dequeIPKS2_NSD_ISS_EEEERSN_RmRKNSL_IS4_NSD_IS4_EEEE_block_invoke
- ____ZN2CIL21rebuild_and_subdivideEPNS_7ContextEPNS_11ProgramNodeE6CGRectRKNSt3__13mapIPKNS_4NodeENS_13useCountDepthENS5_4lessIS9_EENS5_9allocatorINS5_4pairIKS9_SA_EEEEEERKNS5_6vectorIS9_NSD_IS9_EEEERNS5_5dequeIPKS2_NSD_ISS_EEEERSN_RmRKNSL_IS4_NSD_IS4_EEEE_block_invoke_2
- ___block_descriptor_60_e23_v16?0r^{__IOSurface=}8l
- _kCIImageRepresentationSemanticSegmentationSkyMatteImage_block_invoke
CStrings:
+ "%{public}s Raw demosaic filter produced no image; the decoder's on-demand resources may be unavailable."
+ "%{public}s RawCamera is not available on this platform."
+ "%{public}s Unable to soft link RCModelDownloadStart from RawCamera."
+ "+[CIRAWFilter downloadAllResourcesWithTimeout:completionHandler:]"
+ "-[CIRAWFilter downloadResourcesWithTimeout:completionHandler:]"
+ "1667.60.3"
+ "CGImage base address (%p) is not aligned to its pixel size (%lu bytes)!\n"
+ "CIRAWFilter.m"
+ "CIRAWFilterErrorDomain"
+ "CI_SIMULATE_NO_METAL_DYLIB_SUPPORT"
+ "Cannot get the provider from a CGImage.\n"
+ "Failed to access data provider bytes."
+ "Failed to download %@."
+ "Failed to load CoreImage.metallib from %{public}@: %{public}@\n"
+ "Failed to serialize CoreImage.metallib from %{public}@ to %{public}@: %{public}@\n"
+ "Kernel '%{public}s' links CoreImage.metallib but this device does not support dynamic libraries."
+ "Kernel '%{public}s' links CoreImage.metallib which this device does not support. Using the non-stitchable version of the function from another slice of the library."
+ "Kernel '%{public}s': the non-stitchable version in another slice of the library does not have the same signature as the stitchable one, so it is not used."
+ "Kernel links the Core Image Metal dynamic library, which is not supported on this GPU, and its non-stitchable version has a different signature."
+ "Kernel links the Core Image Metal dynamic library, which is not supported on this GPU."
+ "NSProgress *CI_RCModelDownloadStart(uint32_t, int, void (^)(BOOL))"
+ "RCModelDownloadStart"
+ "Source data provider is nil."
+ "Timed out downloading %@."
+ "inputPattern"
+ "softlink:o:path:/System/Library/CoreServices/RawCamera.bundle/RawCamera"
+ "softlink:o:path:/System/Library/VideoProcessors/CCPortrait.bundle/CCPortrait"
+ "the RAW decoder resources"
+ "the resources required to decode this image"
+ "v16@?0@\"NSError\"8"
+ "void *RawCameraLibrary(void)"
+ "workingformat=%s "
- "\noutputFormat=%s"
- "\nthreadgroupsPerGrid=(%d,%d,%d)"
- "\nthreadsPerGroup=(%d,%d,%d)"
- "%{public}s a CIImageProcessorInput with a empty region cannot be accessed via its base address."
- "1667.22.1"
- "Failed loading CoreImage.metallib from %{public}@: %{public}@\n"
- "Source image provider is nil."
- "_inputImage != nil"
- "softlink:r:path:/System/Library/VideoProcessors/CCPortrait.bundle/CCPortrait"
```
