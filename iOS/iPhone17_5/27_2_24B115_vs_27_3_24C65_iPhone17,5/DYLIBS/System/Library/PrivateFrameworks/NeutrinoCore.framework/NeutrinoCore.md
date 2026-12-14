## NeutrinoCore

> `/System/Library/PrivateFrameworks/NeutrinoCore.framework/NeutrinoCore`

```diff

-916.57.153.0.0
-  __TEXT.__text: 0x32e478
-  __TEXT.__objc_methlist: 0x216fc
-  __TEXT.__const: 0x27a8
+922.0.105.0.0
+  __TEXT.__text: 0x33b394
+  __TEXT.__objc_methlist: 0x22224
+  __TEXT.__const: 0x2980
   __TEXT.__dlopen_cstrs: 0x45
-  __TEXT.__swift5_typeref: 0x52b
+  __TEXT.__constg_swiftt: 0x178
+  __TEXT.__swift5_typeref: 0x569
+  __TEXT.__swift5_builtin: 0xdc
   __TEXT.__swift5_reflstr: 0x93
-  __TEXT.__swift5_assocty: 0x78
-  __TEXT.__constg_swiftt: 0x158
-  __TEXT.__swift5_builtin: 0xc8
-  __TEXT.__swift5_fieldmd: 0x15c
-  __TEXT.__swift5_proto: 0x64
-  __TEXT.__swift5_types: 0x28
-  __TEXT.__cstring: 0x3f687
-  __TEXT.__swift5_capture: 0x350
-  __TEXT.__gcc_except_tab: 0x8170
-  __TEXT.__oslogstring: 0x58cd
-  __TEXT.__ustring: 0x2e
-  __TEXT.__unwind_info: 0x8880
-  __TEXT.__eh_frame: 0x678
+  __TEXT.__swift5_fieldmd: 0x178
+  __TEXT.__swift5_assocty: 0xc0
+  __TEXT.__swift5_proto: 0x84
+  __TEXT.__swift5_types: 0x2c
+  __TEXT.__cstring: 0x4068e
+  __TEXT.__swift5_capture: 0x390
+  __TEXT.__gcc_except_tab: 0x8200
+  __TEXT.__oslogstring: 0x5941
+  __TEXT.__ustring: 0x3e
+  __TEXT.__unwind_info: 0x8ad8
+  __TEXT.__eh_frame: 0x700
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x40e8
-  __DATA_CONST.__objc_classlist: 0x1618
+  __DATA_CONST.__const: 0x41b8
+  __DATA_CONST.__objc_classlist: 0x1640
   __DATA_CONST.__objc_catlist: 0xa8
-  __DATA_CONST.__objc_protolist: 0x4e0
+  __DATA_CONST.__objc_protolist: 0x4f0
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0xb860
-  __DATA_CONST.__objc_protorefs: 0x68
-  __DATA_CONST.__objc_superrefs: 0x1028
-  __DATA_CONST.__objc_arraydata: 0xaf0
-  __DATA_CONST.__got: 0x22d8
-  __AUTH_CONST.__const: 0x5468
-  __AUTH_CONST.__cfstring: 0x1d4e0
-  __AUTH_CONST.__objc_const: 0x37ed0
+  __DATA_CONST.__objc_selrefs: 0xbab8
+  __DATA_CONST.__objc_protorefs: 0x60
+  __DATA_CONST.__objc_superrefs: 0x1048
+  __DATA_CONST.__objc_arraydata: 0xb30
+  __DATA_CONST.__got: 0x2308
+  __AUTH_CONST.__const: 0x55c0
+  __AUTH_CONST.__cfstring: 0x1de40
+  __AUTH_CONST.__objc_const: 0x38820
   __AUTH_CONST.__weak_auth_got: 0x18
-  __AUTH_CONST.__objc_intobj: 0x8e8
   __AUTH_CONST.__objc_dictobj: 0x370
-  __AUTH_CONST.__objc_doubleobj: 0x210
-  __AUTH_CONST.__objc_floatobj: 0x70
-  __AUTH_CONST.__objc_arrayobj: 0xf0
+  __AUTH_CONST.__objc_intobj: 0x9a8
+  __AUTH_CONST.__objc_doubleobj: 0x1f0
+  __AUTH_CONST.__objc_arrayobj: 0x108
+  __AUTH_CONST.__objc_floatobj: 0x50
   __AUTH_CONST.__auth_got: 0x10f0
-  __AUTH.__objc_data: 0x190
-  __DATA.__objc_ivar: 0x1aa8
-  __DATA.__data: 0x248
+  __AUTH.__objc_data: 0x370
+  __DATA.__objc_ivar: 0x1ae4
+  __DATA.__data: 0x350
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0x1030
-  __DATA_DIRTY.__objc_data: 0xdb60
+  __DATA.__bss: 0x1420
+  __DATA_DIRTY.__objc_data: 0xdb10
   __DATA_DIRTY.__data: 0x3780
   __DATA_DIRTY.__bss: 0x168
   __DATA_DIRTY.__common: 0x40

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 12140
-  Symbols:   21069
-  CStrings:  7379
+  Functions: 12389
+  Symbols:   21384
+  CStrings:  7494
 
Symbols:
+ +[CIVector(NUControlDataRepresentable) nu_valueFromControlData:error:]
+ +[NSArray(NUControlDataRepresentable) nu_valueFromControlData:error:]
+ +[NSDictionary(NUControlDataRepresentable) nu_valueFromControlData:error:]
+ +[NSNumber(NUControlDataRepresentable) nu_valueFromControlData:error:]
+ +[NSString(NUControlDataRepresentable) nu_valueFromControlData:error:]
+ +[NUAssetCapability capabilityMarkerFormat]
+ +[NUAssetCapability(NURawDecode) rawDecode]
+ +[NUChannelControlData opaqueDataWithValue:identifier:]
+ +[NUChannelControlFormat opaqueFormat:]
+ +[NUChannelData opaque:identifier:]
+ +[NUChannelData orientation:]
+ +[NUChannelExpression forceUnwrap:]
+ +[NUChannelPortRef parseLocation:pipelinePath:portMatching:isInput:isConnectedInput:isUnwrapped:error:]
+ +[NUEnumDescriptor orientationDescriptor]
+ +[NUEnumDescriptor orientationIdentifier]
+ +[NUOptionalDescriptor requiredOptionalWithDescriptor:]
+ +[NUOptionalDescriptor unavailableOptionalWithDescriptor:]
+ +[NUOptionalDescriptor unavailableOptionalWithDescriptor:defaultValue:]
+ +[NUPipelineFactory selectorPipelineWithFormat:]
+ +[NUPipelineProcessor identifier]
+ +[NUStyleTransferPipeline colorSpaceFormat]
+ +[_NUMediaGeometry geometryDescriptor]
+ +[_NUMediaGeometry geometryIdentifier]
+ +[_NURawDecodeCapability rawDecodeCapabilityFormat]
+ +[_NUStyleEngineMemoryResource usingSharedMemoryResourceForMetalCommandQueue:withDescriptor:perform:]
+ -[NSArray(NUControlDataRepresentable) nu_convertedFromFormat:toFormat:error:]
+ -[NSDictionary(NUControlDataRepresentable) nu_convertedFromFormat:toFormat:error:]
+ -[NSNull(NUControlDataRepresentable) nu_subdataForKey:format:error:]
+ -[NSObject(NUControlDataRepresentable) nu_checkDigestibility:]
+ -[NUArrayDescriptor descriptorWithValueType:]
+ -[NUArrayDescriptor hash]
+ -[NUArrayDescriptor initWithElement:min:max:valueType:]
+ -[NUArrayDescriptor initWithValueType:]
+ -[NUAssetCapability format]
+ -[NUChannel nonOptionalChannel]
+ -[NUChannel optionalChannel]
+ -[NUChannel unwrappedSubchannel]
+ -[NUChannelArrayData _untypedValue]
+ -[NUChannelConstantExpression nu_checkDigestibility:]
+ -[NUChannelContainerMediaFormat componentsDescription]
+ -[NUChannelContainsExpression compactDescription]
+ -[NUChannelContainsExpression description]
+ -[NUChannelContainsExpression evaluateWithLeftData:rightData:outputFormat:error:]
+ -[NUChannelContainsExpression formatWithLeftData:rightData:error:]
+ -[NUChannelContainsExpression hash]
+ -[NUChannelContainsExpression isEqualToContainsExpression:]
+ -[NUChannelContainsExpression isEqualToExpression:]
+ -[NUChannelControlData _untypedValue]
+ -[NUChannelControlData dataWithFormat:error:]
+ -[NUChannelControlData opaqueValue]
+ -[NUChannelControlData valueOfType:]
+ -[NUChannelControlFormat descriptor]
+ -[NUChannelControlFormat shortDescription]
+ -[NUChannelControlFormat unwrappedChannel]
+ -[NUChannelData _opaqueValueOfClass:]
+ -[NUChannelData _untypedValue]
+ -[NUChannelData arrayValue]
+ -[NUChannelData checkDigestibility:]
+ -[NUChannelData dataWithFormat:error:]
+ -[NUChannelData dictionaryValue]
+ -[NUChannelData geometryValue]
+ -[NUChannelData mediaValue]
+ -[NUChannelData metadataValue]
+ -[NUChannelData nu_updateDigest:]
+ -[NUChannelData numberValue]
+ -[NUChannelData opaqueArrayValue]
+ -[NUChannelData opaqueDataValue]
+ -[NUChannelData opaqueDictionaryValue]
+ -[NUChannelData opaqueStringValue]
+ -[NUChannelData opaqueValue]
+ -[NUChannelData rectangleValue]
+ -[NUChannelData stringEnumValue]
+ -[NUChannelData timeValue]
+ -[NUChannelData valueOfType:]
+ -[NUChannelElementData _untypedValue]
+ -[NUChannelElementFormat nonOptionalFormat]
+ -[NUChannelElementFormat optionalFormat]
+ -[NUChannelExpression contains:]
+ -[NUChannelExpression nu_checkDigestibility:]
+ -[NUChannelExpressionData _untypedValue]
+ -[NUChannelForceUnwrapExpression compactDescription]
+ -[NUChannelForceUnwrapExpression description]
+ -[NUChannelForceUnwrapExpression evaluateWithData:outputFormat:error:]
+ -[NUChannelForceUnwrapExpression formatWithData:error:]
+ -[NUChannelForceUnwrapExpression hash]
+ -[NUChannelForceUnwrapExpression isEqualToExpression:]
+ -[NUChannelForceUnwrapExpression subexpressionForKey:]
+ -[NUChannelFormat canAcceptOptionalDataWithFormat:]
+ -[NUChannelFormat compactDescription]
+ -[NUChannelFormat shortDescription]
+ -[NUChannelFormat unwrappedChannel]
+ -[NUChannelMediaData _untypedValue]
+ -[NUChannelMediaData dataWithFormat:error:]
+ -[NUChannelMediaData mediaValue]
+ -[NUChannelMediaFormat componentMediaType]
+ -[NUChannelMetadata _untypedValue]
+ -[NUChannelMetadata metadataValue]
+ -[NUChannelNilCoalesceExpression compactDescription]
+ -[NUChannelNilCoalesceExpression description]
+ -[NUChannelNilCoalesceExpression evaluateWithLeftData:rightData:outputFormat:error:]
+ -[NUChannelNilCoalesceExpression formatWithLeftData:rightData:error:]
+ -[NUChannelNilCoalesceExpression hash]
+ -[NUChannelNilCoalesceExpression isEqualToExpression:]
+ -[NUChannelNilCoalesceExpression isEqualToNilCoalesceExpression:]
+ -[NUChannelNilCoalesceExpression subexpressionForKey:]
+ -[NUChannelNullData _untypedValue]
+ -[NUChannelOptionalFormat unwrappedChannel]
+ -[NUChannelPortRef isUnwrapped]
+ -[NUChannelPortRef unwrappedRef]
+ -[NUChannelStaticExpression nu_checkDigestibility:]
+ -[NUChannelUnwrappedFormat .cxx_destruct]
+ -[NUChannelUnwrappedFormat arrayItemFormat]
+ -[NUChannelUnwrappedFormat canAcceptDataWithFormat:]
+ -[NUChannelUnwrappedFormat canSpecializeFormat:]
+ -[NUChannelUnwrappedFormat channelType]
+ -[NUChannelUnwrappedFormat compactDescription]
+ -[NUChannelUnwrappedFormat debugDescription]
+ -[NUChannelUnwrappedFormat description]
+ -[NUChannelUnwrappedFormat elementChannel]
+ -[NUChannelUnwrappedFormat genericFormat]
+ -[NUChannelUnwrappedFormat hash]
+ -[NUChannelUnwrappedFormat initWithOptionalFormat:]
+ -[NUChannelUnwrappedFormat init]
+ -[NUChannelUnwrappedFormat isArray]
+ -[NUChannelUnwrappedFormat isComparableToChannelFormat:]
+ -[NUChannelUnwrappedFormat isComputedData]
+ -[NUChannelUnwrappedFormat isEqualToChannelFormat:]
+ -[NUChannelUnwrappedFormat isEqualToUnwrappedFormat:]
+ -[NUChannelUnwrappedFormat isGeneric]
+ -[NUChannelUnwrappedFormat isOptional]
+ -[NUChannelUnwrappedFormat nonOptionalFormat]
+ -[NUChannelUnwrappedFormat optionalFormat]
+ -[NUChannelUnwrappedFormat specializedWithFormat:]
+ -[NUChannelUnwrappedFormat subchannelFormatForKey:]
+ -[NUChannelUnwrappedFormat subchannelKeys]
+ -[NUCompoundDescriptor descriptorWithValueType:]
+ -[NUCompoundDescriptor hash]
+ -[NUCompoundDescriptor identifier]
+ -[NUCompoundDescriptor initWithProperties:identifier:]
+ -[NUCompoundDescriptor initWithProperties:identifier:buildable:]
+ -[NUCompoundDescriptor initWithProperties:identifier:valueType:buildable:]
+ -[NUCompoundDescriptor initWithValueType:]
+ -[NUCompoundDescriptor isBuildable]
+ -[NUCompoundDescriptor shortDescription]
+ -[NUCompoundDescriptor subdescriptorForKey:]
+ -[NUCompoundDescriptor subvalueForKey:value:]
+ -[NUControlDescriptor defaultValue]
+ -[NUControlDescriptor descriptorWithObjectType:]
+ -[NUControlDescriptor descriptorWithValueType:]
+ -[NUControlDescriptor enforceValidValue:]
+ -[NUControlDescriptor initWithValueType:]
+ -[NUControlDescriptor isValue:equalToValue:]
+ -[NUControlDescriptor shortDescription]
+ -[NUControlDescriptor subdescriptorForKey:]
+ -[NUControlDescriptor subvalueForKey:value:]
+ -[NUControlDescriptor validate:error:]
+ -[NUControlDescriptor valueType]
+ -[NUCoreImageFilterPipelineProcessor identifier]
+ -[NUEnumDescriptor debugDescription]
+ -[NUEnumDescriptor descriptorWithValueType:]
+ -[NUEnumDescriptor enumValueType]
+ -[NUEnumDescriptor hash]
+ -[NUEnumDescriptor identifier]
+ -[NUEnumDescriptor initWithEnumValueType:values:identifier:valueType:]
+ -[NUEnumDescriptor initWithIntegerValues:identifier:]
+ -[NUEnumDescriptor initWithStringValues:identifier:]
+ -[NUEnumDescriptor initWithValueType:]
+ -[NUEnumDescriptor initWithValues:valueType:]
+ -[NUEnumDescriptor isEqualToEnumDescriptor:]
+ -[NUGlobalSettings rendererContextUseMemoryLimit]
+ -[NUGlobalSettings setRendererContextUseMemoryLimit:]
+ -[NUGlobalSettings setStandardPreviewSizeInMegapixels:]
+ -[NUGlobalSettings standardPreviewSizeInMegapixels]
+ -[NULivePhotoExportRequest setVideoOutputSettings:]
+ -[NULivePhotoExportRequest videoOutputSettings]
+ -[NUNumberDescriptor descriptorWithValueType:]
+ -[NUNumberDescriptor enforceValidValue:]
+ -[NUNumberDescriptor hash]
+ -[NUNumberDescriptor initWithNumberType:min:max:precision:]
+ -[NUNumberDescriptor initWithNumberType:min:max:precision:valueType:]
+ -[NUNumberDescriptor initWithValueType:]
+ -[NUNumberDescriptor isValue:equalToValue:]
+ -[NUNumberDescriptor precision]
+ -[NUNumberDescriptor validBoolValue:]
+ -[NUNumberDescriptor validDoubleValue:]
+ -[NUNumberDescriptor validIntegerValue:]
+ -[NUOpaqueDescriptor canAcceptDataWithDescriptor:]
+ -[NUOpaqueDescriptor descriptorWithValueType:]
+ -[NUOpaqueDescriptor hash]
+ -[NUOpaqueDescriptor initWithIdentifier:valueType:]
+ -[NUOpaqueDescriptor initWithValueType:]
+ -[NUOptionalDescriptor availability]
+ -[NUOptionalDescriptor canAcceptDataWithNonOptionalDescriptor:]
+ -[NUOptionalDescriptor canAcceptDataWithOptionalDescriptor:]
+ -[NUOptionalDescriptor descriptorWithValueType:]
+ -[NUOptionalDescriptor enforceValidValue:]
+ -[NUOptionalDescriptor hash]
+ -[NUOptionalDescriptor initWithDescriptor:availability:validatedDefaultValue:]
+ -[NUOptionalDescriptor initWithValueType:]
+ -[NUOptionalDescriptor subdescriptorForKey:]
+ -[NUOptionalDescriptor subvalueForKey:value:]
+ -[NUOptionalDescriptor valueType]
+ -[NUPipelineProcessor identifier]
+ -[NURectDescriptor descriptorWithValueType:]
+ -[NURectDescriptor hash]
+ -[NURectDescriptor subdescriptorForKey:]
+ -[NURunQueue synchronize:]
+ -[NURunQueueLane synchronize:]
+ -[NUStandardPreviewScalePolicy .cxx_destruct]
+ -[NUStandardPreviewScalePolicy init]
+ -[NUStandardPreviewScalePolicy scaleForImageGeometry:]
+ -[NUStandardPreviewScalePolicy scaleForImageSize:]
+ -[NUTimeDescriptor descriptorWithValueType:]
+ -[NUTimeDescriptor hash]
+ -[NUVectorDescriptor descriptorWithValueType:]
+ -[NUVectorDescriptor hash]
+ -[NUVectorDescriptor initWithElement:size:valueType:]
+ -[NUVectorDescriptor initWithValueType:]
+ -[_NUAsset addCapability:value:]
+ -[_NUAssetPipeline assetMediaWithOriginalStyle:]
+ -[_NUAssetPipeline containerMediaWithOriginalStyle:error:]
+ -[_NUAssetPipeline primaryMediaWithOriginalStyle:deltaMedia:metadataMedia:revertToOriginalStyle:error:]
+ -[_NUAuxiliaryMetadata formatIdentifier]
+ -[_NUAuxiliaryMetadata metadataWithIdentifier:]
+ -[_NUAuxiliaryMetadata nu_updateDigest:]
+ -[_NUCachedComputedMedia mediaWithFormat:error:]
+ -[_NUCachedMedia initWithBaseMedia:cacheNode:format:]
+ -[_NUChannelPort _elementSubportWithChannel:]
+ -[_NUChannelPort isUnwrapped]
+ -[_NUChannelPort nonOptionalElementSubport]
+ -[_NUChannelPort optionalElementSubport]
+ -[_NUChannelPort unwrappedSubport]
+ -[_NUCompositeMedia mediaWithFormat:error:]
+ -[_NUComputedMedia mediaWithFormat:error:]
+ -[_NUContainerPipeline .cxx_destruct]
+ -[_NUContainerPipeline componentFormat]
+ -[_NUContainerPipeline componentInputPort]
+ -[_NUContainerPipeline componentOutputPort]
+ -[_NUContainerPipeline initWithContainerFormat:componentFormat:]
+ -[_NUCropPipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUCropPipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUHDRColorVolumePipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUHDRColorVolumePipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUHDRGainMapComputePipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUHDRGainMapComputePipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUHDRToneMapApplyPipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUHDRToneMapApplyPipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUHDRToneMapLearnPipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUHDRToneMapLearnPipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUImageMetadata formatIdentifier]
+ -[_NUImageMetadata metadataWithIdentifier:]
+ -[_NUImageMetadata nu_updateDigest:]
+ -[_NULivePhotoRenderResult image]
+ -[_NULivePhotoRenderResult setImage:]
+ -[_NUMedia mediaWithFormat:error:]
+ -[_NUMediaGeometry valueForKey:]
+ -[_NUOrientationPipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUOrientationPipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUPipeline addContainerPipelineWithContainerFormat:componentFormat:block:]
+ -[_NUPipeline addContainerPipelineWithContainerFormat:componentFormat:block:error:]
+ -[_NUPipeline insertContainerMapAt:containerFormat:componentFormat:block:error:]
+ -[_NUPipeline insertContainerMapAt:input:componentFormat:block:error:]
+ -[_NUPipeline processContainer:componentFormat:forEachComponent:error:]
+ -[_NUPipeline processContainerPort:componentFormat:forEachComponentPort:error:]
+ -[_NURawDecodeCapability format]
+ -[_NURawDecodePipeline rawForceDraftModeWithOptions:]
+ -[_NURenderMedia mediaWithFormat:error:]
+ -[_NURenderNodePipeline _formatForInput:]
+ -[_NUStyleEngineMemoryResource metalCommandQueue]
+ -[_NUStyleEngineMemoryResource setMetalCommandQueue:]
+ -[_NUVideoMetadata formatIdentifier]
+ -[_NUVideoMetadata metadataWithIdentifier:]
+ -[_NUVideoMetadata nu_updateDigest:]
+ GCC_except_table10033
+ GCC_except_table10095
+ GCC_except_table10102
+ GCC_except_table10107
+ GCC_except_table10109
+ GCC_except_table10227
+ GCC_except_table10466
+ GCC_except_table10473
+ GCC_except_table1066
+ GCC_except_table10721
+ GCC_except_table10725
+ GCC_except_table10943
+ GCC_except_table11223
+ GCC_except_table11226
+ GCC_except_table11381
+ GCC_except_table11389
+ GCC_except_table1139
+ GCC_except_table11390
+ GCC_except_table11395
+ GCC_except_table11400
+ GCC_except_table11405
+ GCC_except_table11425
+ GCC_except_table11432
+ GCC_except_table11433
+ GCC_except_table11434
+ GCC_except_table11435
+ GCC_except_table11650
+ GCC_except_table11653
+ GCC_except_table11658
+ GCC_except_table11674
+ GCC_except_table11692
+ GCC_except_table11695
+ GCC_except_table11696
+ GCC_except_table11700
+ GCC_except_table11701
+ GCC_except_table11811
+ GCC_except_table11836
+ GCC_except_table11838
+ GCC_except_table11863
+ GCC_except_table11934
+ GCC_except_table11936
+ GCC_except_table11938
+ GCC_except_table11943
+ GCC_except_table11952
+ GCC_except_table11953
+ GCC_except_table1302
+ GCC_except_table132
+ GCC_except_table18
+ GCC_except_table19
+ GCC_except_table190
+ GCC_except_table193
+ GCC_except_table195
+ GCC_except_table2054
+ GCC_except_table2169
+ GCC_except_table232
+ GCC_except_table2389
+ GCC_except_table24
+ GCC_except_table2540
+ GCC_except_table2556
+ GCC_except_table2570
+ GCC_except_table2573
+ GCC_except_table2583
+ GCC_except_table2595
+ GCC_except_table26
+ GCC_except_table2600
+ GCC_except_table2618
+ GCC_except_table2620
+ GCC_except_table2621
+ GCC_except_table2626
+ GCC_except_table2627
+ GCC_except_table2629
+ GCC_except_table2630
+ GCC_except_table2641
+ GCC_except_table2645
+ GCC_except_table2647
+ GCC_except_table2667
+ GCC_except_table2670
+ GCC_except_table2675
+ GCC_except_table2678
+ GCC_except_table2680
+ GCC_except_table2685
+ GCC_except_table2699
+ GCC_except_table2701
+ GCC_except_table2702
+ GCC_except_table2707
+ GCC_except_table2708
+ GCC_except_table2954
+ GCC_except_table2955
+ GCC_except_table2957
+ GCC_except_table2958
+ GCC_except_table2960
+ GCC_except_table2962
+ GCC_except_table2977
+ GCC_except_table2978
+ GCC_except_table2979
+ GCC_except_table2992
+ GCC_except_table2993
+ GCC_except_table2994
+ GCC_except_table2995
+ GCC_except_table3010
+ GCC_except_table3011
+ GCC_except_table3025
+ GCC_except_table3026
+ GCC_except_table3031
+ GCC_except_table3071
+ GCC_except_table3100
+ GCC_except_table3101
+ GCC_except_table32
+ GCC_except_table33
+ GCC_except_table35
+ GCC_except_table36
+ GCC_except_table3882
+ GCC_except_table3883
+ GCC_except_table3887
+ GCC_except_table3888
+ GCC_except_table3889
+ GCC_except_table3890
+ GCC_except_table3898
+ GCC_except_table3907
+ GCC_except_table3917
+ GCC_except_table3923
+ GCC_except_table3924
+ GCC_except_table3925
+ GCC_except_table3928
+ GCC_except_table3930
+ GCC_except_table3933
+ GCC_except_table3934
+ GCC_except_table3935
+ GCC_except_table3951
+ GCC_except_table3953
+ GCC_except_table3971
+ GCC_except_table4023
+ GCC_except_table4027
+ GCC_except_table4055
+ GCC_except_table4173
+ GCC_except_table4263
+ GCC_except_table4271
+ GCC_except_table4348
+ GCC_except_table4349
+ GCC_except_table4352
+ GCC_except_table4353
+ GCC_except_table4354
+ GCC_except_table4355
+ GCC_except_table4356
+ GCC_except_table4357
+ GCC_except_table4359
+ GCC_except_table4362
+ GCC_except_table4363
+ GCC_except_table4365
+ GCC_except_table4366
+ GCC_except_table4367
+ GCC_except_table4369
+ GCC_except_table4370
+ GCC_except_table4380
+ GCC_except_table4381
+ GCC_except_table4386
+ GCC_except_table4387
+ GCC_except_table4388
+ GCC_except_table4389
+ GCC_except_table4391
+ GCC_except_table4392
+ GCC_except_table4393
+ GCC_except_table4394
+ GCC_except_table4396
+ GCC_except_table4397
+ GCC_except_table4398
+ GCC_except_table4399
+ GCC_except_table4400
+ GCC_except_table4401
+ GCC_except_table4402
+ GCC_except_table4405
+ GCC_except_table4406
+ GCC_except_table4409
+ GCC_except_table4410
+ GCC_except_table4411
+ GCC_except_table4417
+ GCC_except_table4418
+ GCC_except_table4419
+ GCC_except_table4421
+ GCC_except_table4422
+ GCC_except_table4423
+ GCC_except_table4425
+ GCC_except_table4427
+ GCC_except_table4428
+ GCC_except_table4429
+ GCC_except_table4434
+ GCC_except_table4435
+ GCC_except_table4440
+ GCC_except_table4444
+ GCC_except_table4445
+ GCC_except_table4446
+ GCC_except_table4447
+ GCC_except_table4452
+ GCC_except_table4453
+ GCC_except_table4454
+ GCC_except_table4511
+ GCC_except_table4533
+ GCC_except_table4534
+ GCC_except_table4537
+ GCC_except_table4538
+ GCC_except_table4547
+ GCC_except_table4548
+ GCC_except_table4551
+ GCC_except_table4552
+ GCC_except_table4565
+ GCC_except_table4569
+ GCC_except_table4570
+ GCC_except_table4573
+ GCC_except_table4580
+ GCC_except_table4582
+ GCC_except_table4583
+ GCC_except_table4634
+ GCC_except_table4635
+ GCC_except_table472
+ GCC_except_table4833
+ GCC_except_table491
+ GCC_except_table4912
+ GCC_except_table4913
+ GCC_except_table4917
+ GCC_except_table4919
+ GCC_except_table492
+ GCC_except_table4923
+ GCC_except_table4925
+ GCC_except_table4927
+ GCC_except_table4928
+ GCC_except_table493
+ GCC_except_table4932
+ GCC_except_table4936
+ GCC_except_table4937
+ GCC_except_table4938
+ GCC_except_table4939
+ GCC_except_table4940
+ GCC_except_table4942
+ GCC_except_table4943
+ GCC_except_table4945
+ GCC_except_table4946
+ GCC_except_table4956
+ GCC_except_table4958
+ GCC_except_table496
+ GCC_except_table497
+ GCC_except_table498
+ GCC_except_table4984
+ GCC_except_table4987
+ GCC_except_table4988
+ GCC_except_table4989
+ GCC_except_table4990
+ GCC_except_table4991
+ GCC_except_table4992
+ GCC_except_table4993
+ GCC_except_table4994
+ GCC_except_table4995
+ GCC_except_table4997
+ GCC_except_table4998
+ GCC_except_table4999
+ GCC_except_table5000
+ GCC_except_table5001
+ GCC_except_table5002
+ GCC_except_table5003
+ GCC_except_table5004
+ GCC_except_table5005
+ GCC_except_table5006
+ GCC_except_table5007
+ GCC_except_table5008
+ GCC_except_table5009
+ GCC_except_table5014
+ GCC_except_table5015
+ GCC_except_table5021
+ GCC_except_table5022
+ GCC_except_table5027
+ GCC_except_table5028
+ GCC_except_table5029
+ GCC_except_table5031
+ GCC_except_table5032
+ GCC_except_table5033
+ GCC_except_table5034
+ GCC_except_table5035
+ GCC_except_table5040
+ GCC_except_table5041
+ GCC_except_table5042
+ GCC_except_table5043
+ GCC_except_table5045
+ GCC_except_table5046
+ GCC_except_table5050
+ GCC_except_table5051
+ GCC_except_table5052
+ GCC_except_table5053
+ GCC_except_table5054
+ GCC_except_table5055
+ GCC_except_table5056
+ GCC_except_table5057
+ GCC_except_table5059
+ GCC_except_table5061
+ GCC_except_table5064
+ GCC_except_table5065
+ GCC_except_table5066
+ GCC_except_table5067
+ GCC_except_table5068
+ GCC_except_table5070
+ GCC_except_table5072
+ GCC_except_table5073
+ GCC_except_table5074
+ GCC_except_table5075
+ GCC_except_table5083
+ GCC_except_table515
+ GCC_except_table516
+ GCC_except_table517
+ GCC_except_table5177
+ GCC_except_table520
+ GCC_except_table521
+ GCC_except_table522
+ GCC_except_table5268
+ GCC_except_table527
+ GCC_except_table529
+ GCC_except_table534
+ GCC_except_table535
+ GCC_except_table536
+ GCC_except_table538
+ GCC_except_table540
+ GCC_except_table5506
+ GCC_except_table5521
+ GCC_except_table5533
+ GCC_except_table5557
+ GCC_except_table5569
+ GCC_except_table5574
+ GCC_except_table5665
+ GCC_except_table5668
+ GCC_except_table5677
+ GCC_except_table5702
+ GCC_except_table576
+ GCC_except_table5768
+ GCC_except_table5776
+ GCC_except_table5791
+ GCC_except_table5899
+ GCC_except_table5906
+ GCC_except_table5907
+ GCC_except_table5909
+ GCC_except_table5910
+ GCC_except_table5913
+ GCC_except_table5914
+ GCC_except_table5917
+ GCC_except_table5920
+ GCC_except_table5921
+ GCC_except_table5923
+ GCC_except_table5926
+ GCC_except_table5927
+ GCC_except_table5928
+ GCC_except_table5929
+ GCC_except_table5930
+ GCC_except_table5931
+ GCC_except_table5932
+ GCC_except_table5933
+ GCC_except_table5941
+ GCC_except_table5942
+ GCC_except_table5947
+ GCC_except_table5954
+ GCC_except_table5970
+ GCC_except_table5971
+ GCC_except_table5976
+ GCC_except_table5977
+ GCC_except_table5979
+ GCC_except_table5982
+ GCC_except_table5983
+ GCC_except_table5987
+ GCC_except_table5990
+ GCC_except_table5991
+ GCC_except_table5993
+ GCC_except_table5994
+ GCC_except_table5997
+ GCC_except_table5999
+ GCC_except_table6001
+ GCC_except_table6002
+ GCC_except_table6003
+ GCC_except_table6004
+ GCC_except_table6005
+ GCC_except_table6009
+ GCC_except_table6015
+ GCC_except_table6218
+ GCC_except_table643
+ GCC_except_table65
+ GCC_except_table652
+ GCC_except_table672
+ GCC_except_table6811
+ GCC_except_table689
+ GCC_except_table7124
+ GCC_except_table7132
+ GCC_except_table7137
+ GCC_except_table7138
+ GCC_except_table7142
+ GCC_except_table7212
+ GCC_except_table7241
+ GCC_except_table7247
+ GCC_except_table7260
+ GCC_except_table7315
+ GCC_except_table7383
+ GCC_except_table7393
+ GCC_except_table7420
+ GCC_except_table7471
+ GCC_except_table763
+ GCC_except_table7636
+ GCC_except_table7670
+ GCC_except_table7679
+ GCC_except_table7702
+ GCC_except_table7706
+ GCC_except_table7708
+ GCC_except_table7709
+ GCC_except_table7710
+ GCC_except_table7734
+ GCC_except_table7785
+ GCC_except_table7786
+ GCC_except_table7787
+ GCC_except_table7788
+ GCC_except_table7793
+ GCC_except_table7799
+ GCC_except_table7800
+ GCC_except_table7807
+ GCC_except_table7810
+ GCC_except_table7817
+ GCC_except_table7819
+ GCC_except_table7820
+ GCC_except_table7822
+ GCC_except_table7823
+ GCC_except_table7824
+ GCC_except_table7825
+ GCC_except_table7830
+ GCC_except_table7832
+ GCC_except_table7833
+ GCC_except_table7834
+ GCC_except_table7835
+ GCC_except_table7839
+ GCC_except_table7840
+ GCC_except_table7842
+ GCC_except_table7844
+ GCC_except_table7846
+ GCC_except_table7848
+ GCC_except_table7854
+ GCC_except_table7857
+ GCC_except_table7861
+ GCC_except_table7862
+ GCC_except_table7864
+ GCC_except_table7865
+ GCC_except_table7866
+ GCC_except_table7867
+ GCC_except_table7868
+ GCC_except_table7870
+ GCC_except_table7871
+ GCC_except_table7872
+ GCC_except_table7873
+ GCC_except_table7874
+ GCC_except_table7875
+ GCC_except_table7876
+ GCC_except_table7877
+ GCC_except_table7878
+ GCC_except_table7879
+ GCC_except_table7880
+ GCC_except_table7881
+ GCC_except_table7882
+ GCC_except_table7883
+ GCC_except_table7884
+ GCC_except_table7885
+ GCC_except_table7886
+ GCC_except_table7887
+ GCC_except_table7987
+ GCC_except_table8016
+ GCC_except_table8101
+ GCC_except_table8295
+ GCC_except_table8310
+ GCC_except_table8347
+ GCC_except_table8354
+ GCC_except_table8405
+ GCC_except_table8450
+ GCC_except_table8594
+ GCC_except_table8599
+ GCC_except_table8602
+ GCC_except_table8625
+ GCC_except_table8669
+ GCC_except_table8966
+ GCC_except_table8970
+ GCC_except_table9006
+ GCC_except_table9010
+ GCC_except_table9012
+ GCC_except_table9073
+ GCC_except_table9087
+ GCC_except_table9127
+ GCC_except_table9142
+ GCC_except_table9160
+ GCC_except_table9161
+ GCC_except_table9229
+ GCC_except_table9418
+ GCC_except_table9428
+ GCC_except_table9429
+ GCC_except_table9431
+ GCC_except_table9432
+ GCC_except_table9593
+ GCC_except_table9620
+ GCC_except_table9644
+ GCC_except_table9652
+ GCC_except_table9776
+ GCC_except_table9815
+ _NUAssetPipelineOptionRawDecodeDraftMode
+ _NUControlAvailabilityDescription
+ _NUEnumValueClassForValueType
+ _NUEnumValueTypeDescription
+ _NUMediaMetadataFormatIdentifierAuxiliary
+ _NUMediaMetadataFormatIdentifierImage
+ _NUMediaMetadataFormatIdentifierVideo
+ _NURawDecodeDraftModeAuto
+ _NURawDecodeDraftModeDisabled
+ _NURawDecodeDraftModeEnabled
+ _NUSanitizedRenderDestinationLabel
+ _OBJC_CLASS_$_NUChannelContainsExpression
+ _OBJC_CLASS_$_NUChannelForceUnwrapExpression
+ _OBJC_CLASS_$_NUChannelNilCoalesceExpression
+ _OBJC_CLASS_$_NUChannelUnwrappedFormat
+ _OBJC_CLASS_$_NUStandardPreviewScalePolicy
+ _OBJC_CLASS_$__NURawDecodeCapability
+ _OBJC_IVAR_$_NUChannelControlFormat._descriptor
+ _OBJC_IVAR_$_NUChannelPortRef._isUnwrapped
+ _OBJC_IVAR_$_NUChannelUnwrappedFormat._optionalFormat
+ _OBJC_IVAR_$_NUCompoundDescriptor._identifier
+ _OBJC_IVAR_$_NUCompoundDescriptor._isBuildable
+ _OBJC_IVAR_$_NUControlDescriptor._valueType
+ _OBJC_IVAR_$_NUEnumDescriptor._enumValueType
+ _OBJC_IVAR_$_NUEnumDescriptor._identifier
+ _OBJC_IVAR_$_NULivePhotoExportRequest._videoOutputSettings
+ _OBJC_IVAR_$_NUNumberDescriptor._precision
+ _OBJC_IVAR_$_NUOptionalDescriptor._availability
+ _OBJC_IVAR_$_NUOptionalDescriptor._defaultValue
+ _OBJC_IVAR_$_NUStandardPreviewScalePolicy._actualPolicy
+ _OBJC_IVAR_$__NUContainerPipeline._componentFormat
+ _OBJC_IVAR_$__NUContainerPipeline._componentInputPort
+ _OBJC_IVAR_$__NUContainerPipeline._componentOutputPort
+ _OBJC_IVAR_$__NULivePhotoRenderResult._image
+ _OBJC_IVAR_$__NUStyleEngineMemoryResource._metalCommandQueue
+ _OBJC_METACLASS_$_NUChannelContainsExpression
+ _OBJC_METACLASS_$_NUChannelForceUnwrapExpression
+ _OBJC_METACLASS_$_NUChannelNilCoalesceExpression
+ _OBJC_METACLASS_$_NUChannelUnwrappedFormat
+ _OBJC_METACLASS_$_NUStandardPreviewScalePolicy
+ _OBJC_METACLASS_$__NURawDecodeCapability
+ _OUTLINED_FUNCTION_38
+ __OBJC_$_CATEGORY_CIVector_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_CLASS_METHODS_CIVector_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_CLASS_METHODS_NSArray_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_CLASS_METHODS_NSDictionary_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_CLASS_METHODS_NSNumber_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_CLASS_METHODS_NSString_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_NSArray_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_NSDictionary_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_NSNull_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_NSNumber_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_NSObject_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_NSString_$_NUControlDataRepresentable
+ __OBJC_$_CATEGORY_NSValue_$_NUControlDataRepresentable
+ __OBJC_$_CLASS_METHODS_NSObject(NUControlDataRepresentable|NUDigest|NURenderPipelineFunction|NUUtilities)
+ __OBJC_$_CLASS_METHODS_NSValue(NUControlDataRepresentable|NUDigest|NUGeometryExtensions)
+ __OBJC_$_CLASS_METHODS_NUAssetCapability(NURawDecode)
+ __OBJC_$_CLASS_METHODS_NUEnumDescriptor
+ __OBJC_$_CLASS_METHODS__NUMediaGeometry
+ __OBJC_$_CLASS_METHODS__NURawDecodeCapability
+ __OBJC_$_CLASS_PROP_LIST_NUEnumDescriptor
+ __OBJC_$_CLASS_PROP_LIST__NUMediaGeometry
+ __OBJC_$_INSTANCE_METHODS_CIVector(NUControlDataRepresentable|NUDigest)
+ __OBJC_$_INSTANCE_METHODS_NSArray(NUControlDataRepresentable|NUDigest|NURenderPipelineFunction)
+ __OBJC_$_INSTANCE_METHODS_NSDictionary(NUControlDataRepresentable|NUDigest|NURenderPipelineFunction)
+ __OBJC_$_INSTANCE_METHODS_NSNull(NUControlDataRepresentable|NUDigest)
+ __OBJC_$_INSTANCE_METHODS_NSNumber(NUControlDataRepresentable|NUEnumValueRepresentable|NUSchemaAdditions)
+ __OBJC_$_INSTANCE_METHODS_NSObject(NUControlDataRepresentable|NUDigest|NURenderPipelineFunction|NUUtilities)
+ __OBJC_$_INSTANCE_METHODS_NSString(NUControlDataRepresentable|NUEnumValueRepresentable|NUDigest)
+ __OBJC_$_INSTANCE_METHODS_NSValue(NUControlDataRepresentable|NUDigest|NUGeometryExtensions)
+ __OBJC_$_INSTANCE_METHODS_NUCIImageSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS_NUChannelContainsExpression
+ __OBJC_$_INSTANCE_METHODS_NUChannelData
+ __OBJC_$_INSTANCE_METHODS_NUChannelForceUnwrapExpression
+ __OBJC_$_INSTANCE_METHODS_NUChannelNilCoalesceExpression
+ __OBJC_$_INSTANCE_METHODS_NUChannelUnwrappedFormat
+ __OBJC_$_INSTANCE_METHODS_NUFileSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS_NULivePhotoSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS_NUMultipleSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS_NURenderJob(DebugAdditions|Media|RendererSupport)
+ __OBJC_$_INSTANCE_METHODS_NUSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS_NUStandardPreviewScalePolicy
+ __OBJC_$_INSTANCE_METHODS_NUVideoDataSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS__NURawDecodeCapability
+ __OBJC_$_INSTANCE_VARIABLES_NUChannelUnwrappedFormat
+ __OBJC_$_INSTANCE_VARIABLES_NUStandardPreviewScalePolicy
+ __OBJC_$_INSTANCE_VARIABLES__NUContainerPipeline
+ __OBJC_$_PROP_LIST_NSObject_$_NUControlDataRepresentable
+ __OBJC_$_PROP_LIST_NUMediaMetadataPrivate
+ __OBJC_$_PROP_LIST_NUStandardPreviewScalePolicy
+ __OBJC_$_PROP_LIST__NUContainerPipeline
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_NUMediaMetadataPrivate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_NUMediaMetadataPrivate
+ __OBJC_$_PROTOCOL_REFS_NUEnumValueRepresentable
+ __OBJC_$_PROTOCOL_REFS_NUMediaMetadataPrivate
+ __OBJC_CATEGORY_PROTOCOLS_$_NSObject_$_NUControlDataRepresentable
+ __OBJC_CLASS_PROTOCOLS_$_NSNumber(NUControlDataRepresentable|NUEnumValueRepresentable|NUSchemaAdditions)
+ __OBJC_CLASS_PROTOCOLS_$_NSString(NUControlDataRepresentable|NUEnumValueRepresentable|NUDigest)
+ __OBJC_CLASS_PROTOCOLS_$_NUStandardPreviewScalePolicy
+ __OBJC_CLASS_RO_$_NUChannelContainsExpression
+ __OBJC_CLASS_RO_$_NUChannelForceUnwrapExpression
+ __OBJC_CLASS_RO_$_NUChannelNilCoalesceExpression
+ __OBJC_CLASS_RO_$_NUChannelUnwrappedFormat
+ __OBJC_CLASS_RO_$_NUStandardPreviewScalePolicy
+ __OBJC_CLASS_RO_$__NURawDecodeCapability
+ __OBJC_LABEL_PROTOCOL_$_NUEnumValueRepresentable
+ __OBJC_LABEL_PROTOCOL_$_NUMediaMetadataPrivate
+ __OBJC_METACLASS_RO_$_NUChannelContainsExpression
+ __OBJC_METACLASS_RO_$_NUChannelForceUnwrapExpression
+ __OBJC_METACLASS_RO_$_NUChannelNilCoalesceExpression
+ __OBJC_METACLASS_RO_$_NUChannelUnwrappedFormat
+ __OBJC_METACLASS_RO_$_NUStandardPreviewScalePolicy
+ __OBJC_METACLASS_RO_$__NURawDecodeCapability
+ __OBJC_PROTOCOL_$_NUEnumValueRepresentable
+ __OBJC_PROTOCOL_$_NUMediaMetadataPrivate
+ ___101+[_NUStyleEngineMemoryResource usingSharedMemoryResourceForMetalCommandQueue:withDescriptor:perform:]_block_invoke
+ ___26-[NURunQueue synchronize:]_block_invoke
+ ___34-[_NUChannelPort unwrappedSubport]_block_invoke
+ ___41-[NURenderContext _dequeueRateLimitedJob]_block_invoke
+ ___45-[NUChannelExpression nu_checkDigestibility:]_block_invoke
+ ___45-[_NUChannelPort _elementSubportWithChannel:]_block_invoke
+ ___49-[NUGlobalSettings rendererContextUseMemoryLimit]_block_invoke
+ ___51-[NUGlobalSettings standardPreviewSizeInMegapixels]_block_invoke
+ ___51-[_NURawProfilePipeline_v0 buildWithOptions:error:]_block_invoke_2
+ ___51-[_NURawProfilePipeline_v1 buildWithOptions:error:]_block_invoke_2
+ ___54-[NUChannelContainerMediaFormat componentsDescription]_block_invoke
+ ___67-[_NUHDRToneMapLearnPipeline _genericInputPortsMatchingOutputPort:]_block_invoke
+ ___67-[_NUHDRToneMapLearnPipeline _genericOutputPortsMatchingInputPort:]_block_invoke
+ ___70-[NUEnumDescriptor initWithEnumValueType:values:identifier:valueType:]_block_invoke
+ ___71-[_NUPipeline processContainer:componentFormat:forEachComponent:error:]_block_invoke
+ ___77-[_NUPipeline addContainerPipelineWithContainerFormat:componentFormat:block:]_block_invoke
+ ___79-[_NUPipeline processContainerPort:componentFormat:forEachComponentPort:error:]_block_invoke
+ ___block_descriptor_32_e28_B32?0"NURenderJob"8Q16^B24l
+ ___block_descriptor_40_e29_B16?0"NUChannelExpression"8l
+ ___block_descriptor_40_e8_32bs_e73_"NUChannelPortRef"32?0"_NUContainerPipeline"8"NUChannelPortRef"16^24ls32l8
+ ___block_descriptor_40_e8_32s_e35_"_NUChannelPort"16?0"NUChannel"8ls32l8
+ ___block_descriptor_40_e8_32s_e42_v32?0"NSString"8"NUChannelFormat"16^B24ls32l8
+ ___block_descriptor_40_e8_B16?08lu32l8
+ ___block_descriptor_48_e8_32s40r_e42_v32?0"NSString"8"NUChannelFormat"16^B24ls32l8r40l8
+ ___block_descriptor_56_e8_32s40r48r_e42_v32?0"NSString"8"NUChannelFormat"16^B24lr40l8r48l8s32l8
+ ___block_descriptor_56_e8_32s40r48r_e5_v8?0lr40l8s32l8r48l8
+ ___block_descriptor_56_e8_32s40r_e5_v8?0lr40l8s32l8
+ ___block_descriptor_56_e8_32s40s48r_e5_v8?0lr48l8s32l8s40l8
+ ___block_descriptor_64_e8_32s40s48s56r_e5_v8?0lr56l8s32l8s40l8s48l8
+ _associated conformance So20NURawDecodeDraftModeaSHSCSQ
+ _associated conformance So20NURawDecodeDraftModeas12CaseIterable12NeutrinoCore8AllCasessACP_Sl
+ _associated conformance So20NURawDecodeDraftModeas20_SwiftNewtypeWrapperSCSY
+ _associated conformance So20NURawDecodeDraftModeas20_SwiftNewtypeWrapperSCs35_HasCustomAnyHashableRepresentation
+ _kCMMetadataBaseDataType_ISOLatin1
+ _kCMMetadataBaseDataType_MacRoman
+ _kCMMetadataBaseDataType_RawData
+ _kCMMetadataBaseDataType_UTF16
+ _kCMMetadataBaseDataType_UTF8
+ _symbolic Say_____G So20NURawDecodeDraftModea
+ _symbolic _____ So20NURawDecodeDraftModea
+ _symbolic _____y_____G s23_ContiguousArrayStorageC So20NURawDecodeDraftModea
+ _type_layout_string So20NURawDecodeDraftModea
+ _type_layout_string So7NUScalea
- +[NUAssetCapability rawDecodeCapabilityFormat]
- +[NUAssetCapability rawDecode]
- +[NUChannel controlChannelWithSchema:]
- +[NUChannel controlChannelWithSchema:name:]
- +[NUChannel controlChannelWithSetting:name:]
- +[NUChannelControlData controlDataWithAdjustment:]
- +[NUChannelControlData controlDataWithComposition:]
- +[NUChannelControlData controlDataWithSetting:value:]
- +[NUChannelControlData controlDataWithSource:]
- +[NUChannelControlFormat controlFormatWithSchema:]
- +[NUChannelControlFormat controlFormatWithSetting:]
- +[NUChannelData adjustment:]
- +[NUChannelData composition:]
- +[NUChannelPortRef parseLocation:pipelinePath:portMatching:isInput:isConnectedInput:error:]
- +[NUGlobalSettings rendererContextUseMemoryLimit]
- +[NUGlobalSettings setRendererContextUseMemoryLimit:]
- +[NUMediaGeometryExpression geometryDescriptor]
- +[_NUStyleEngineMemoryResource usingSharedMemoryResourceForDevice:withDescriptor:perform:]
- -[NUChannelArrayData value]
- -[NUChannelControlData initWithData:schema:]
- -[NUChannelControlData initWithSetting:value:]
- -[NUChannelControlData value]
- -[NUChannelControlFormat controlType]
- -[NUChannelControlFormat dataModel]
- -[NUChannelControlFormat descriptor:canAcceptSetting:]
- -[NUChannelControlFormat initWithControlType:dataModel:]
- -[NUChannelControlFormat initWithControlType:dataModel:valueType:]
- -[NUChannelControlFormat setting:canAcceptDescriptor:]
- -[NUChannelData value]
- -[NUChannelData(NUDigest) nu_updateDigest:]
- -[NUChannelElementData value]
- -[NUChannelExpressionData value]
- -[NUChannelMediaData value]
- -[NUChannelMetadata value]
- -[NUChannelNullData value]
- -[NUCompoundDescriptor descriptorForKey:]
- -[NUCompoundDescriptor valueForKey:data:]
- -[NUControlDescriptor descriptorForKey:]
- -[NUControlDescriptor initWithAttributes:]
- -[NUControlDescriptor valueForKey:data:]
- -[NUMediaGeometryDescriptor initWithProperties:]
- -[NUMediaGeometryDescriptor init]
- -[NUMediaGeometryDescriptor valueForKey:data:]
- -[NUOptionalDescriptor descriptorDefault]
- -[NUOptionalDescriptor descriptorForKey:]
- -[NUOptionalDescriptor valueForKey:data:]
- -[NURectDescriptor descriptorForKey:]
- -[_NUAsset addCapability:data:]
- -[_NUContainerPipeline init]
- -[_NUPipeline addContainerPipeline:]
- -[_NUPipeline addContainerPipeline:error:]
- -[_NUPipeline processContainer:forEachComponent:error:]
- -[_NUPipeline processContainerPort:forEachComponentPort:error:]
- -[_NUStyleRevertPipeline buildWithOptions:error:]
- -[_NUStyleRevertPipeline containerMediaWithOriginalStyle:error:]
- -[_NUStyleRevertPipeline primaryMediaWithOriginalStyle:deltaMedia:metadataMedia:revertToOriginalStyle:error:]
- GCC_except_table10053
- GCC_except_table10101
- GCC_except_table10125
- GCC_except_table10126
- GCC_except_table10130
- GCC_except_table10131
- GCC_except_table10132
- GCC_except_table10133
- GCC_except_table10141
- GCC_except_table10150
- GCC_except_table10160
- GCC_except_table10166
- GCC_except_table10167
- GCC_except_table10168
- GCC_except_table10171
- GCC_except_table10173
- GCC_except_table10176
- GCC_except_table10177
- GCC_except_table10178
- GCC_except_table10252
- GCC_except_table10262
- GCC_except_table10477
- GCC_except_table10478
- GCC_except_table10484
- GCC_except_table10485
- GCC_except_table10487
- GCC_except_table10488
- GCC_except_table105
- GCC_except_table10585
- GCC_except_table10586
- GCC_except_table10589
- GCC_except_table10590
- GCC_except_table10591
- GCC_except_table10592
- GCC_except_table10593
- GCC_except_table10594
- GCC_except_table10596
- GCC_except_table10599
- GCC_except_table106
- GCC_except_table10600
- GCC_except_table10602
- GCC_except_table10603
- GCC_except_table10604
- GCC_except_table10606
- GCC_except_table10607
- GCC_except_table10617
- GCC_except_table10618
- GCC_except_table10623
- GCC_except_table10624
- GCC_except_table10625
- GCC_except_table10626
- GCC_except_table10628
- GCC_except_table10629
- GCC_except_table10630
- GCC_except_table10631
- GCC_except_table10633
- GCC_except_table10634
- GCC_except_table10635
- GCC_except_table10636
- GCC_except_table10637
- GCC_except_table10638
- GCC_except_table10639
- GCC_except_table10642
- GCC_except_table10643
- GCC_except_table10646
- GCC_except_table10647
- GCC_except_table10648
- GCC_except_table10654
- GCC_except_table10655
- GCC_except_table10656
- GCC_except_table10657
- GCC_except_table10658
- GCC_except_table10659
- GCC_except_table10661
- GCC_except_table10663
- GCC_except_table10664
- GCC_except_table10665
- GCC_except_table10670
- GCC_except_table10671
- GCC_except_table10672
- GCC_except_table10673
- GCC_except_table10674
- GCC_except_table10676
- GCC_except_table10677
- GCC_except_table10678
- GCC_except_table10679
- GCC_except_table10680
- GCC_except_table10681
- GCC_except_table10682
- GCC_except_table10688
- GCC_except_table10689
- GCC_except_table10690
- GCC_except_table10691
- GCC_except_table10692
- GCC_except_table10693
- GCC_except_table10739
- GCC_except_table10790
- GCC_except_table108
- GCC_except_table1083
- GCC_except_table10867
- GCC_except_table10871
- GCC_except_table109
- GCC_except_table11377
- GCC_except_table11538
- GCC_except_table11540
- GCC_except_table11586
- GCC_except_table11646
- GCC_except_table11651
- GCC_except_table11652
- GCC_except_table11656
- GCC_except_table1278
- GCC_except_table1282
- GCC_except_table1290
- GCC_except_table1291
- GCC_except_table1292
- GCC_except_table1295
- GCC_except_table1296
- GCC_except_table1297
- GCC_except_table1318
- GCC_except_table1327
- GCC_except_table1350
- GCC_except_table1354
- GCC_except_table1356
- GCC_except_table1357
- GCC_except_table1358
- GCC_except_table1368
- GCC_except_table1418
- GCC_except_table1420
- GCC_except_table1638
- GCC_except_table1652
- GCC_except_table1664
- GCC_except_table1687
- GCC_except_table1699
- GCC_except_table1704
- GCC_except_table173
- GCC_except_table1794
- GCC_except_table1797
- GCC_except_table1806
- GCC_except_table1831
- GCC_except_table1856
- GCC_except_table1857
- GCC_except_table1923
- GCC_except_table2049
- GCC_except_table2050
- GCC_except_table2051
- GCC_except_table2052
- GCC_except_table2053
- GCC_except_table2055
- GCC_except_table2080
- GCC_except_table2133
- GCC_except_table2243
- GCC_except_table2244
- GCC_except_table2800
- GCC_except_table2944
- GCC_except_table3119
- GCC_except_table3266
- GCC_except_table3346
- GCC_except_table335
- GCC_except_table3353
- GCC_except_table3354
- GCC_except_table3355
- GCC_except_table3356
- GCC_except_table3357
- GCC_except_table3360
- GCC_except_table3361
- GCC_except_table3364
- GCC_except_table3367
- GCC_except_table3368
- GCC_except_table3370
- GCC_except_table3373
- GCC_except_table3374
- GCC_except_table3375
- GCC_except_table3376
- GCC_except_table3377
- GCC_except_table3378
- GCC_except_table3379
- GCC_except_table3380
- GCC_except_table3388
- GCC_except_table3391
- GCC_except_table3392
- GCC_except_table3397
- GCC_except_table3404
- GCC_except_table3420
- GCC_except_table3421
- GCC_except_table3426
- GCC_except_table3427
- GCC_except_table3429
- GCC_except_table343
- GCC_except_table3432
- GCC_except_table3433
- GCC_except_table3437
- GCC_except_table3440
- GCC_except_table3441
- GCC_except_table3443
- GCC_except_table3444
- GCC_except_table3447
- GCC_except_table3449
- GCC_except_table3451
- GCC_except_table3452
- GCC_except_table3453
- GCC_except_table3454
- GCC_except_table3455
- GCC_except_table3459
- GCC_except_table3465
- GCC_except_table358
- GCC_except_table398
- GCC_except_table4031
- GCC_except_table4102
- GCC_except_table4106
- GCC_except_table4108
- GCC_except_table4248
- GCC_except_table4256
- GCC_except_table426
- GCC_except_table4262
- GCC_except_table4267
- GCC_except_table4272
- GCC_except_table4295
- GCC_except_table4302
- GCC_except_table4307
- GCC_except_table4309
- GCC_except_table432
- GCC_except_table4448
- GCC_except_table4450
- GCC_except_table4459
- GCC_except_table4461
- GCC_except_table4476
- GCC_except_table4478
- GCC_except_table4503
- GCC_except_table4539
- GCC_except_table4540
- GCC_except_table4554
- GCC_except_table4556
- GCC_except_table4557
- GCC_except_table4558
- GCC_except_table4559
- GCC_except_table4567
- GCC_except_table4575
- GCC_except_table4576
- GCC_except_table4577
- GCC_except_table4579
- GCC_except_table4586
- GCC_except_table4588
- GCC_except_table4589
- GCC_except_table4664
- GCC_except_table479
- GCC_except_table4982
- GCC_except_table5098
- GCC_except_table5104
- GCC_except_table5107
- GCC_except_table5117
- GCC_except_table5121
- GCC_except_table5122
- GCC_except_table5136
- GCC_except_table5245
- GCC_except_table5347
- GCC_except_table5350
- GCC_except_table5352
- GCC_except_table5389
- GCC_except_table5471
- GCC_except_table566
- GCC_except_table5763
- GCC_except_table5867
- GCC_except_table593
- GCC_except_table5944
- GCC_except_table5946
- GCC_except_table5948
- GCC_except_table5953
- GCC_except_table5962
- GCC_except_table5963
- GCC_except_table5967
- GCC_except_table6013
- GCC_except_table6034
- GCC_except_table6055
- GCC_except_table6060
- GCC_except_table6079
- GCC_except_table6081
- GCC_except_table6082
- GCC_except_table6087
- GCC_except_table6088
- GCC_except_table6090
- GCC_except_table6091
- GCC_except_table6105
- GCC_except_table6118
- GCC_except_table6121
- GCC_except_table6122
- GCC_except_table6123
- GCC_except_table6124
- GCC_except_table6125
- GCC_except_table6126
- GCC_except_table6127
- GCC_except_table6128
- GCC_except_table6129
- GCC_except_table6131
- GCC_except_table6132
- GCC_except_table6133
- GCC_except_table6134
- GCC_except_table6135
- GCC_except_table6136
- GCC_except_table6137
- GCC_except_table6138
- GCC_except_table6139
- GCC_except_table6140
- GCC_except_table6141
- GCC_except_table6142
- GCC_except_table6143
- GCC_except_table6148
- GCC_except_table6149
- GCC_except_table6155
- GCC_except_table6156
- GCC_except_table6161
- GCC_except_table6162
- GCC_except_table6163
- GCC_except_table6165
- GCC_except_table6166
- GCC_except_table6167
- GCC_except_table6168
- GCC_except_table6169
- GCC_except_table617
- GCC_except_table6174
- GCC_except_table6175
- GCC_except_table6176
- GCC_except_table6177
- GCC_except_table6179
- GCC_except_table6180
- GCC_except_table6184
- GCC_except_table6185
- GCC_except_table6186
- GCC_except_table6187
- GCC_except_table6188
- GCC_except_table6189
- GCC_except_table6190
- GCC_except_table6191
- GCC_except_table6193
- GCC_except_table6195
- GCC_except_table6198
- GCC_except_table6199
- GCC_except_table6200
- GCC_except_table6201
- GCC_except_table6202
- GCC_except_table6204
- GCC_except_table6206
- GCC_except_table6207
- GCC_except_table6209
- GCC_except_table6210
- GCC_except_table625
- GCC_except_table6318
- GCC_except_table6322
- GCC_except_table6382
- GCC_except_table6414
- GCC_except_table6415
- GCC_except_table6453
- GCC_except_table6459
- GCC_except_table6467
- GCC_except_table6492
- GCC_except_table6572
- GCC_except_table6584
- GCC_except_table6587
- GCC_except_table6592
- GCC_except_table6608
- GCC_except_table6626
- GCC_except_table6629
- GCC_except_table6630
- GCC_except_table6634
- GCC_except_table6635
- GCC_except_table6739
- GCC_except_table6748
- GCC_except_table6768
- GCC_except_table6785
- GCC_except_table6859
- GCC_except_table6925
- GCC_except_table6930
- GCC_except_table6933
- GCC_except_table6956
- GCC_except_table7000
- GCC_except_table7143
- GCC_except_table7219
- GCC_except_table7234
- GCC_except_table7235
- GCC_except_table7236
- GCC_except_table7249
- GCC_except_table7250
- GCC_except_table7251
- GCC_except_table7252
- GCC_except_table7267
- GCC_except_table7268
- GCC_except_table7282
- GCC_except_table7283
- GCC_except_table7288
- GCC_except_table7328
- GCC_except_table7401
- GCC_except_table7402
- GCC_except_table7406
- GCC_except_table7408
- GCC_except_table7412
- GCC_except_table7414
- GCC_except_table7416
- GCC_except_table7417
- GCC_except_table7425
- GCC_except_table7426
- GCC_except_table7427
- GCC_except_table7428
- GCC_except_table7429
- GCC_except_table7431
- GCC_except_table7432
- GCC_except_table7434
- GCC_except_table7435
- GCC_except_table7505
- GCC_except_table7540
- GCC_except_table7577
- GCC_except_table7578
- GCC_except_table7628
- GCC_except_table8338
- GCC_except_table8341
- GCC_except_table8409
- GCC_except_table8548
- GCC_except_table8551
- GCC_except_table8556
- GCC_except_table8559
- GCC_except_table8561
- GCC_except_table8566
- GCC_except_table8580
- GCC_except_table8582
- GCC_except_table8583
- GCC_except_table8588
- GCC_except_table8589
- GCC_except_table8609
- GCC_except_table8616
- GCC_except_table8617
- GCC_except_table8618
- GCC_except_table8619
- GCC_except_table8632
- GCC_except_table8820
- GCC_except_table8867
- GCC_except_table9246
- GCC_except_table9340
- GCC_except_table95
- GCC_except_table9518
- GCC_except_table9712
- GCC_except_table9727
- GCC_except_table9764
- GCC_except_table9771
- GCC_except_table9809
- GCC_except_table9810
- GCC_except_table9811
- GCC_except_table9812
- GCC_except_table9817
- GCC_except_table9823
- GCC_except_table9824
- GCC_except_table9831
- GCC_except_table9834
- GCC_except_table9841
- GCC_except_table9843
- GCC_except_table9844
- GCC_except_table9846
- GCC_except_table9847
- GCC_except_table9848
- GCC_except_table9849
- GCC_except_table9854
- GCC_except_table9856
- GCC_except_table9857
- GCC_except_table9858
- GCC_except_table9859
- GCC_except_table9863
- GCC_except_table9864
- GCC_except_table9866
- GCC_except_table9868
- GCC_except_table9870
- GCC_except_table9872
- GCC_except_table9878
- GCC_except_table9881
- GCC_except_table9885
- GCC_except_table9886
- GCC_except_table9888
- GCC_except_table9889
- GCC_except_table9890
- GCC_except_table9891
- GCC_except_table9892
- GCC_except_table9894
- GCC_except_table9895
- GCC_except_table9896
- GCC_except_table9897
- GCC_except_table9898
- GCC_except_table9899
- GCC_except_table9900
- GCC_except_table9901
- GCC_except_table9902
- GCC_except_table9903
- GCC_except_table9904
- GCC_except_table9905
- GCC_except_table9906
- GCC_except_table9907
- GCC_except_table9908
- GCC_except_table9909
- GCC_except_table9910
- GCC_except_table9911
- GCC_except_table9968
- GCC_except_table9975
- _NUChannelControlTypeDescription
- _OBJC_CLASS_$_NSOrderedSet
- _OBJC_CLASS_$_NUMediaGeometryDescriptor
- _OBJC_IVAR_$_NUChannelControlFormat._controlType
- _OBJC_IVAR_$_NUChannelControlFormat._dataModel
- _OBJC_IVAR_$_NUOptionalDescriptor._descriptorDefault
- _OBJC_METACLASS_$_NUMediaGeometryDescriptor
- __OBJC_$_CATEGORY_CIVector_$_NUDigest
- __OBJC_$_CATEGORY_INSTANCE_METHODS_CIVector_$_NUDigest
- __OBJC_$_CATEGORY_INSTANCE_METHODS_NSNumber_$_NUSchemaAdditions
- __OBJC_$_CATEGORY_INSTANCE_METHODS_NSString_$_NUDigest
- __OBJC_$_CATEGORY_NSArray_$_NUDigest
- __OBJC_$_CATEGORY_NSDictionary_$_NUDigest
- __OBJC_$_CATEGORY_NSNull_$_NUDigest
- __OBJC_$_CATEGORY_NSNumber_$_NUSchemaAdditions
- __OBJC_$_CATEGORY_NSObject_$_NUDigest
- __OBJC_$_CATEGORY_NSString_$_NUDigest
- __OBJC_$_CATEGORY_NSValue_$_NUDigest
- __OBJC_$_CLASS_METHODS_NSObject(NUDigest|NURenderPipelineFunction|NUControlDataRepresentable|NUUtilities)
- __OBJC_$_CLASS_METHODS_NSValue(NUDigest|NUGeometryExtensions|NUControlDataRepresentable)
- __OBJC_$_CLASS_METHODS_NUAssetCapability
- __OBJC_$_CLASS_METHODS_NUMediaGeometryExpression
- __OBJC_$_CLASS_PROP_LIST_NUAssetCapability
- __OBJC_$_INSTANCE_METHODS_NSArray(NUDigest|NURenderPipelineFunction|NUControlDataRepresentable)
- __OBJC_$_INSTANCE_METHODS_NSDictionary(NUDigest|NURenderPipelineFunction)
- __OBJC_$_INSTANCE_METHODS_NSNull(NUDigest|NUControlDataRepresentable)
- __OBJC_$_INSTANCE_METHODS_NSObject(NUDigest|NURenderPipelineFunction|NUControlDataRepresentable|NUUtilities)
- __OBJC_$_INSTANCE_METHODS_NSValue(NUDigest|NUGeometryExtensions|NUControlDataRepresentable)
- __OBJC_$_INSTANCE_METHODS_NUCIImageSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_$_INSTANCE_METHODS_NUChannelData(NUDigest)
- __OBJC_$_INSTANCE_METHODS_NUFileSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_$_INSTANCE_METHODS_NULivePhotoSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_$_INSTANCE_METHODS_NUMediaGeometryDescriptor
- __OBJC_$_INSTANCE_METHODS_NUMultipleSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_$_INSTANCE_METHODS_NURenderJob(Media|RendererSupport|DebugAdditions)
- __OBJC_$_INSTANCE_METHODS_NUSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_$_INSTANCE_METHODS_NUVideoDataSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_CLASS_PROTOCOLS_$_NSObject(NUDigest|NURenderPipelineFunction|NUControlDataRepresentable|NUUtilities)
- __OBJC_CLASS_RO_$_NUMediaGeometryDescriptor
- __OBJC_METACLASS_RO_$_NUMediaGeometryDescriptor
- __OBJC_PROTOCOL_REFERENCE_$_NUMediaGeometry
- ___32-[_NUChannelPort elementSubport]_block_invoke
- ___36-[_NUPipeline addContainerPipeline:]_block_invoke
- ___44-[NUChannelContainerMediaFormat description]_block_invoke
- ___46+[NUAssetCapability rawDecodeCapabilityFormat]_block_invoke
- ___49+[NUGlobalSettings rendererContextUseMemoryLimit]_block_invoke
- ___54-[NUChannelControlFormat setting:canAcceptDescriptor:]_block_invoke
- ___55-[_NUPipeline processContainer:forEachComponent:error:]_block_invoke
- ___63-[_NUPipeline processContainerPort:forEachComponentPort:error:]_block_invoke
- ___90+[_NUStyleEngineMemoryResource usingSharedMemoryResourceForDevice:withDescriptor:perform:]_block_invoke
- ___block_descriptor_32_e36_24?0"NSString"8"NUChannelData"16l
- ___block_descriptor_40_e8_32r_e47_v32?0"NSString"8"NUChannelMediaFormat"16^B24lr32l8
- ___block_descriptor_48_e8_32s40r_e47_v32?0"NSString"8"NUChannelMediaFormat"16^B24ls32l8r40l8
- ___block_descriptor_56_e8_32s40r48r_e5_v8?0ls32l8r40l8r48l8
- ___block_descriptor_56_ea8_32s40r_e5_v8?0lr40l8s32l8
- ___block_descriptor_56_ea8_32s40s48r_e5_v8?0ls32l8s40l8r48l8
- ___block_descriptor_64_e8_32s40s48s56r_e5_v8?0ls32l8s40l8r56l8s48l8
- ___block_descriptor_72_e8_32s40s48s56r64r_e42_v32?0"NSString"8"NUChannelFormat"16^B24lr56l8r64l8s32l8s40l8s48l8
- _rawDecodeCapabilityFormat.format
- _rawDecodeCapabilityFormat.onceToken
- _type_layout_string So12NUPixelPointa
- _type_layout_string So13NUChannelNamea
CStrings:
+ "%@!"
+ "%@(%@, default:%@)"
+ "(%@!)"
+ "(%@??%@)"
+ "(%@∋%@)"
+ "+[CIVector(NUControlDataRepresentable) nu_valueFromControlData:error:]"
+ "+[NSArray(NUControlDataRepresentable) nu_valueFromControlData:error:]"
+ "+[NSDictionary(NUControlDataRepresentable) nu_valueFromControlData:error:]"
+ "+[NSNumber(NUControlDataRepresentable) nu_valueFromControlData:error:]"
+ "+[NSObject(NUControlDataRepresentable) nu_valueFromControlData:error:]"
+ "+[NSString(NUControlDataRepresentable) nu_valueFromControlData:error:]"
+ "+[NSValue(NUControlDataRepresentable) nu_valueFromControlData:error:]"
+ "+[NUChannelControlData opaqueDataWithValue:identifier:]"
+ "+[NUChannelData orientation:]"
+ "+[NUChannelExpression forceUnwrap:]"
+ "+[NUOptionalDescriptor unavailableOptionalWithDescriptor:defaultValue:]"
+ "-[NUArrayDescriptor initWithElement:min:max:valueType:]"
+ "-[NUArrayDescriptor initWithValueType:]"
+ "-[NUChannelContainsExpression evaluateWithLeftData:rightData:outputFormat:error:]"
+ "-[NUChannelControlData dataWithFormat:error:]"
+ "-[NUChannelControlData valueOfType:]"
+ "-[NUChannelControlFormat initWithDescriptor:valueType:]"
+ "-[NUChannelData _untypedValue]"
+ "-[NUChannelData dataWithFormat:error:]"
+ "-[NUChannelData valueOfType:]"
+ "-[NUChannelFormat canAcceptOptionalDataWithFormat:]"
+ "-[NUChannelMediaData dataWithFormat:error:]"
+ "-[NUChannelStaticExpression nu_checkDigestibility:]"
+ "-[NUChannelStaticExpression nu_updateDigest:]"
+ "-[NUChannelUnwrappedFormat canAcceptDataWithFormat:]"
+ "-[NUChannelUnwrappedFormat initWithOptionalFormat:]"
+ "-[NUChannelUnwrappedFormat init]"
+ "-[NUCompoundDescriptor initWithProperties:identifier:valueType:buildable:]"
+ "-[NUCompoundDescriptor initWithValueType:]"
+ "-[NUCompoundDescriptor subdescriptorForKey:]"
+ "-[NUControlDescriptor descriptorWithValueType:]"
+ "-[NUControlDescriptor validate:error:]"
+ "-[NUEnumDescriptor initWithEnumValueType:values:identifier:valueType:]"
+ "-[NUEnumDescriptor initWithValueType:]"
+ "-[NUNumberDescriptor initWithNumberType:min:max:precision:valueType:]"
+ "-[NUNumberDescriptor initWithValueType:]"
+ "-[NUNumberDescriptor isValue:equalToValue:]"
+ "-[NUOpaqueDescriptor initWithIdentifier:valueType:]"
+ "-[NUOpaqueDescriptor initWithValueType:]"
+ "-[NUOptionalDescriptor initWithDescriptor:availability:validatedDefaultValue:]"
+ "-[NUOptionalDescriptor initWithValueType:]"
+ "-[NURenderSession waitForTermination]_block_invoke"
+ "-[NUVectorDescriptor initWithElement:size:valueType:]"
+ "-[NUVectorDescriptor initWithValueType:]"
+ "-[_NUAssetPipeline primaryMediaWithOriginalStyle:deltaMedia:metadataMedia:revertToOriginalStyle:error:]"
+ "-[_NUCachedComputedMedia mediaWithFormat:error:]"
+ "-[_NUCachedMedia initWithBaseMedia:cacheNode:format:]"
+ "-[_NUChannelPort _elementSubportWithChannel:]"
+ "-[_NUCompositeMedia mediaWithFormat:error:]"
+ "-[_NUComputedMedia mediaWithFormat:error:]"
+ "-[_NUContainerPipeline _addInputChannel:]"
+ "-[_NUContainerPipeline _addOutputChannel:]"
+ "-[_NUContainerPipeline initWithContainerFormat:componentFormat:]"
+ "-[_NUPipeline addContainerPipelineWithContainerFormat:componentFormat:block:]"
+ "-[_NUPipeline insertContainerMapAt:containerFormat:componentFormat:block:error:]"
+ "-[_NUPipeline insertContainerMapAt:input:componentFormat:block:error:]"
+ "-[_NUPipeline processContainer:componentFormat:forEachComponent:error:]"
+ "-[_NUPipeline processContainerPort:componentFormat:forEachComponentPort:error:]"
+ "-[_NURenderMedia mediaWithFormat:error:]"
+ "<%@: %p identifier: %@ properties: %@>"
+ "<%@: %p identifier: %@ type: %@ values: %@>"
+ "<%@:%p descriptor:%@>"
+ "<%@:%p unwrapped:%@>"
+ "@\"NUChannelPortRef\"32@?0@\"_NUContainerPipeline\"8@\"NUChannelPortRef\"16^@24"
+ "@\"_NUChannelPort\"16@?0@\"NUChannel\"8"
+ "A descriptor is required"
+ "AVCameraCalibrationData"
+ "AVMetadataItems"
+ "Abstract descriptor"
+ "Array elements cannot be compared with right data"
+ "AuxiliaryMetadata"
+ "B32@?0@\"NURenderJob\"8Q16^B24"
+ "CGColorSpace"
+ "CGImageMetadata"
+ "CGImageProperties"
+ "CGImagePropertyOrientation"
+ "CLAP %@ should be contained in scaled extent size %@"
+ "CVPixelFormatType"
+ "CancellationCheck"
+ "Cannot add input channels to a container pipeline"
+ "Cannot add output channels to a container pipeline"
+ "Cannot convert control data"
+ "Cannot read %{public}@ as %{public}@: %{public}@"
+ "Cannot read %{public}@ as an opaque value: %{public}@"
+ "Cannot read %{public}@ as an opaque value: its descriptor describes %{public}@"
+ "Control data is not digestible"
+ "Converted %@ is not a %@"
+ "Converted value is not an instance of the specified value type"
+ "Data"
+ "Descriptor does not describe a number"
+ "Descriptor does not describe a value type"
+ "Descriptor does not describe a vector"
+ "Descriptor does not describe an enum"
+ "Dictionary"
+ "Element subport already exists with another format: %@"
+ "Every value must be distinct"
+ "Every value must match the enumeration type"
+ "Expected container media input"
+ "Expression format is not compatible"
+ "Failed to connect container pipeline contents"
+ "Failed to convert array element"
+ "Failed to convert compound property"
+ "Failed to convert control data"
+ "Failed to convert property value"
+ "Failed to format media component"
+ "Failed to format output data"
+ "Failed to get value for key"
+ "Failed to read array element"
+ "Failed to read compound property"
+ "Failed to revert asset style, using the plain asset media: %{public}@"
+ "Generic"
+ "ImageMetadata"
+ "Incompatible computed media format"
+ "Incompatible enum value type"
+ "Incompatible left input format, expected an array"
+ "Input array is optional"
+ "Invalid processor result"
+ "Invalid value (unavailable)"
+ "MediaGeometry"
+ "Missing data for input channel: %@"
+ "Missing gainMap input"
+ "Missing required value"
+ "NUAuxiliaryMetadata<"
+ "NUImageMetadata<"
+ "NUVideoMetadata<"
+ "NU_STANDARD_PREVIEW_SIZE"
+ "Optional primary component"
+ "Port is not optional"
+ "Session is not terminating"
+ "Session was terminated"
+ "Static expressions are not digestible"
+ "String"
+ "Target format cannot accept a null described by the source format"
+ "Transform"
+ "Unexpectedly found nil while unwrapping an optional value"
+ "Unwrapped data is nil"
+ "Value is not a dictionary"
+ "Value is not a number"
+ "Value is not a string"
+ "Value is not a value type"
+ "Value is not a vector"
+ "Value is not an array"
+ "Value must be nil"
+ "Vector does not have the expected number of components"
+ "Vector must have 4 components (rect)"
+ "VideoMetadata"
+ "`"
+ "add<%@,%@>"
+ "array<%@>"
+ "array[%@..%@]<%@>"
+ "array[%@..]<%@>"
+ "array[%@]<%@>"
+ "array[..%@]<%@>"
+ "availableVersions"
+ "com.apple.coreimage:"
+ "componentFormat != nil"
+ "componentFormat.componentMediaType != NUChannelMediaTypeUnspecified || componentFormat.temporality != NUChannelMediaTemporalityUnspecified"
+ "componentFormat.mediaType != NUChannelMediaTypeContainer"
+ "compound(%@)"
+ "compound(%@)=%@"
+ "containerFormat != nil"
+ "containerFormat.mediaType == NUChannelMediaTypeContainer"
+ "contains<%@,%@>"
+ "defaultValue != nil"
+ "defaultValue == nil || availability != NUControlAvailabilityRequired"
+ "disabled"
+ "enabled"
+ "enum:%@(%@)"
+ "expressionFormat"
+ "forceDraftMode"
+ "forceUnwrap<%@>"
+ "format.descriptor.controlType == NUControlTypeOptional"
+ "integer"
+ "media!"
+ "nilCoalesce<%@,%@>"
+ "number:%@"
+ "number:%@[%@..%@]"
+ "number:%@[%@..]"
+ "number:%@[..%@]"
+ "opaque(%@)"
+ "optionalExpression != nil"
+ "optionalFormat != nil"
+ "optionalFormat.isOptional"
+ "otherValue != nil"
+ "otherwise"
+ "precision == nil || numberType == NUNumberTypeReal"
+ "rawDecodeDraftMode"
+ "resultData"
+ "sourceFormat"
+ "string"
+ "targetFormat"
+ "unavailable"
+ "unwrapped"
+ "value!"
+ "valueType != Nil"
+ "vector%lu[%@]"
- "%@[%@]"
- "((NUControlDescriptor *)format.dataModel).isOptional"
- ")<"
- "+[NUChannel controlChannelWithSchema:]"
- "+[NUChannel controlChannelWithSchema:name:]"
- "+[NUChannel controlChannelWithSetting:name:]"
- "+[NUChannelControlData controlDataWithAdjustment:]"
- "+[NUChannelControlData controlDataWithComposition:]"
- "+[NUChannelControlData controlDataWithSetting:value:]"
- "+[NUChannelControlData controlDataWithSource:]"
- "-[NUArrayDescriptor initWithElement:min:max:]"
- "-[NUChannelControlData initWithData:schema:]"
- "-[NUChannelControlData initWithSetting:value:]"
- "-[NUChannelControlFormat initWithControlType:dataModel:valueType:]"
- "-[NUChannelData value]"
- "-[NUCompoundDescriptor descriptorForKey:]"
- "-[NUCompoundDescriptor initWithProperties:]"
- "-[NUControlDescriptor initWithAttributes:]"
- "-[NUEnumDescriptor initWithValues:]"
- "-[NUMediaGeometryDescriptor initWithProperties:]"
- "-[NUMediaGeometryDescriptor valueForKey:data:]"
- "-[NUNumberDescriptor initWithNumberType:min:max:]"
- "-[NUOpaqueDescriptor initWithIdentifier:]"
- "-[NUOptionalDescriptor initWithDescriptor:validatedDefaultValue:]"
- "-[NUVectorDescriptor initWithElement:size:]"
- "-[_NUChannelPort specializeWithInputFormat:]"
- "-[_NUChannelPort specializeWithOutputFormat:]"
- "-[_NUPipeline addContainerPipeline:]"
- "-[_NUPipeline addContainerPipeline:error:]"
- "-[_NUPipeline processContainer:forEachComponent:error:]"
- "-[_NUPipeline processContainerPort:forEachComponentPort:error:]"
- "-[_NUStyleRevertPipeline primaryMediaWithOriginalStyle:deltaMedia:metadataMedia:revertToOriginalStyle:error:]"
- "<%@: %p properties: %@>"
- "<%@:%p type:%@ model:%@>"
- "??"
- "Cannot expose computed media as control data"
- "Data format is not compatible"
- "Either a descriptor or a setting is required"
- "Failed to add RAW output channels"
- "Failed to connect RAW output channel"
- "Failed to convert subkey"
- "Failed to read intensity channel data"
- "Failed to revert asset style"
- "Incompatible output format"
- "Invalid control format"
- "Invalid value is not of type string"
- "Missing crop rect input"
- "Missing end data"
- "Missing start data"
- "Mixed control formats"
- "Multiple inputs matching output component"
- "NUChannelData("
- "Object is not of a supported rect type"
- "Unsupported media geometry key: '%@'"
- "Unsupported subchannel format %@:%@"
- "[format.dataModel isKindOfClass:NUControlDescriptor.class]"
- "add(%@,%@>"
- "cleanApertureRect"
- "dataModel != nil"
- "descriptor:%@"
- "descriptor:%@[%@..%@]"
- "descriptor:%@[%@..]"
- "descriptor:%@[..%@]"
- "descriptor:array"
- "descriptor:compound"
- "descriptor:enum%@"
- "descriptor:opaque(%@)"
- "descriptor:optional"
- "descriptor:rect"
- "descriptor:time"
- "descriptor:unknown"
- "descriptor:unknownNumber"
- "descriptor:vector[%@, %lu]"
- "faces"
- "inputFactor"
- "inputFormat != nil"
- "numberType != NUNumberTypeUnknown"
- "outputFormat != nil"
- "scheduler '%{public}@' coalescing job #%llu (stage: WaitDependencies, older of two)"
- "schema"
- "schema:%@"
- "session '%{public}@' terminated"
- "setting != nil"
- "setting:%@"
- "useCleanRect"
- "v32@?0@\"NSString\"8@\"NUChannelMediaFormat\"16^B24"
```
