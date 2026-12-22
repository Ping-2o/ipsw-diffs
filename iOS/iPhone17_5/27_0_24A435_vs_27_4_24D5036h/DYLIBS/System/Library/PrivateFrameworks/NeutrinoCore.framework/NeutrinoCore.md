## NeutrinoCore

> `/System/Library/PrivateFrameworks/NeutrinoCore.framework/NeutrinoCore`

```diff

-912.0.235.0.0
-  __TEXT.__text: 0x314798
-  __TEXT.__objc_methlist: 0x2083c
-  __TEXT.__const: 0x2918
+930.0.120.0.0
+  __TEXT.__text: 0x33b394
+  __TEXT.__objc_methlist: 0x22224
+  __TEXT.__const: 0x2980
   __TEXT.__dlopen_cstrs: 0x45
-  __TEXT.__swift5_typeref: 0x3e7
-  __TEXT.__swift5_reflstr: 0x93
-  __TEXT.__swift5_assocty: 0xa8
   __TEXT.__constg_swiftt: 0x178
+  __TEXT.__swift5_typeref: 0x569
   __TEXT.__swift5_builtin: 0xdc
+  __TEXT.__swift5_reflstr: 0x93
   __TEXT.__swift5_fieldmd: 0x178
-  __TEXT.__swift5_proto: 0x7c
+  __TEXT.__swift5_assocty: 0xc0
+  __TEXT.__swift5_proto: 0x84
   __TEXT.__swift5_types: 0x2c
-  __TEXT.__cstring: 0x3e181
-  __TEXT.__swift5_capture: 0x210
-  __TEXT.__gcc_except_tab: 0x8004
-  __TEXT.__oslogstring: 0x5741
-  __TEXT.__ustring: 0x2e
-  __TEXT.__unwind_info: 0x8538
-  __TEXT.__eh_frame: 0x448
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
-  __DATA_CONST.__const: 0x3fc0
-  __DATA_CONST.__objc_classlist: 0x15c8
+  __DATA_CONST.__const: 0x41b8
+  __DATA_CONST.__objc_classlist: 0x1640
   __DATA_CONST.__objc_catlist: 0xa8
-  __DATA_CONST.__objc_protolist: 0x500
+  __DATA_CONST.__objc_protolist: 0x4f0
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0xb488
-  __DATA_CONST.__objc_protorefs: 0x98
-  __DATA_CONST.__objc_superrefs: 0xfe8
-  __DATA_CONST.__objc_arraydata: 0xae0
-  __DATA_CONST.__got: 0x2220
-  __AUTH_CONST.__const: 0x4e80
-  __AUTH_CONST.__cfstring: 0x1cf00
-  __AUTH_CONST.__objc_const: 0x36938
+  __DATA_CONST.__objc_selrefs: 0xbab8
+  __DATA_CONST.__objc_protorefs: 0x60
+  __DATA_CONST.__objc_superrefs: 0x1048
+  __DATA_CONST.__objc_arraydata: 0xb30
+  __DATA_CONST.__got: 0x2308
+  __AUTH_CONST.__const: 0x55c0
+  __AUTH_CONST.__cfstring: 0x1de40
+  __AUTH_CONST.__objc_const: 0x38820
   __AUTH_CONST.__weak_auth_got: 0x18
-  __AUTH_CONST.__objc_intobj: 0x8d0
-  __AUTH_CONST.__objc_dictobj: 0x348
-  __AUTH_CONST.__objc_doubleobj: 0x210
-  __AUTH_CONST.__objc_floatobj: 0x70
-  __AUTH_CONST.__objc_arrayobj: 0xf0
-  __AUTH_CONST.__auth_got: 0x10e0
-  __AUTH.__objc_data: 0xf0
-  __DATA.__objc_ivar: 0x19c8
-  __DATA.__data: 0x3958
+  __AUTH_CONST.__objc_dictobj: 0x370
+  __AUTH_CONST.__objc_intobj: 0x9a8
+  __AUTH_CONST.__objc_doubleobj: 0x1f0
+  __AUTH_CONST.__objc_arrayobj: 0x108
+  __AUTH_CONST.__objc_floatobj: 0x50
+  __AUTH_CONST.__auth_got: 0x10f0
+  __AUTH.__objc_data: 0x370
+  __DATA.__objc_ivar: 0x1ae4
+  __DATA.__data: 0x350
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0x1290
-  __DATA_DIRTY.__objc_data: 0xd8e0
-  __DATA_DIRTY.__data: 0x8
-  __DATA_DIRTY.__bss: 0x1f8
+  __DATA.__bss: 0x1420
+  __DATA_DIRTY.__objc_data: 0xdb10
+  __DATA_DIRTY.__data: 0x3780
+  __DATA_DIRTY.__bss: 0x168
   __DATA_DIRTY.__common: 0x40
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: ED112C7C-0A15-3F74-B195-E72E01FB227A
-  Functions: 11773
-  Symbols:   20580
-  CStrings:  7240
+  UUID: F3947B24-2857-378B-A506-2B81D3B37D7C
+  Functions: 12389
+  Symbols:   21384
+  CStrings:  7494
 
Symbols:
+ +[CIVector(NUControlDataRepresentable) nu_valueFromControlData:error:]
+ +[NSArray(NUControlDataRepresentable) nu_valueFromControlData:error:]
+ +[NSDictionary(NUControlDataRepresentable) nu_valueFromControlData:error:]
+ +[NSNumber(NUControlDataRepresentable) nu_valueFromControlData:error:]
+ +[NSString(NUControlDataRepresentable) nu_valueFromControlData:error:]
+ +[NUAssetCapability HDR]
+ +[NUAssetCapability audio]
+ +[NUAssetCapability capabilityMarkerFormat]
+ +[NUAssetCapability hdrGainMap]
+ +[NUAssetCapability(NURawDecode) rawDecode]
+ +[NUChannelControlData nullDataWithOptionalFormat:]
+ +[NUChannelControlData opaqueDataWithValue:identifier:]
+ +[NUChannelControlFormat opaqueFormat:]
+ +[NUChannelData nullDataWithOptionalFormat:]
+ +[NUChannelData opaque:identifier:]
+ +[NUChannelData orientation:]
+ +[NUChannelExpression forceUnwrap:]
+ +[NUChannelPortRef parseLocation:pipelinePath:portMatching:isInput:isConnectedInput:isUnwrapped:error:]
+ +[NUEnumDescriptor orientationDescriptor]
+ +[NUEnumDescriptor orientationIdentifier]
+ +[NULivePhotoExportFormat heic]
+ +[NULivePhotoExportFormat jpeg]
+ +[NUOptionalDescriptor requiredOptionalWithDescriptor:]
+ +[NUOptionalDescriptor unavailableOptionalWithDescriptor:]
+ +[NUOptionalDescriptor unavailableOptionalWithDescriptor:defaultValue:]
+ +[NUPipelineFactory buildPipelineWithBuilder:]
+ +[NUPipelineFactory computePipelineWithProcessorName:bundleIdentifier:error:]
+ +[NUPipelineFactory metadataPipelineWithProcessorName:bundleIdentifier:error:]
+ +[NUPipelineFactory optionalSelectorPipelineWithFormat:includeFallback:]
+ +[NUPipelineFactory renderPipelineWithProcessorName:bundleIdentifier:error:]
+ +[NUPipelineFactory selectorPipelineWithFormat:]
+ +[NUPipelineProcessor processorWithName:bundleIdentifier:error:]
+ +[NUPixelFormat YCC8f420]
+ +[NUPixelFormat YCC8v420]
+ +[NUStyleTransferPipeline colorSpaceFormat]
+ +[_NUMediaGeometry geometryDescriptor]
+ +[_NUMediaGeometry geometryIdentifier]
+ +[_NUPipeline defaultPipelineNameFromTypeName:]
+ +[_NURawDecodeCapability rawDecodeCapabilityFormat]
+ +[_NUStyleEngineMemoryResource usingSharedMemoryResourceForMetalCommandQueue:withDescriptor:perform:]
+ -[NSArray(NUControlDataRepresentable) nu_cardinality]
+ -[NSArray(NUControlDataRepresentable) nu_convertedFromFormat:toFormat:error:]
+ -[NSArray(NUControlDataRepresentable) nu_subdataAtIndex:format:error:]
+ -[NSDictionary(NUControlDataRepresentable) nu_convertedFromFormat:toFormat:error:]
+ -[NSNull(NUControlDataRepresentable) nu_convertedFromFormat:toFormat:error:]
+ -[NSNull(NUControlDataRepresentable) nu_subdataForKey:format:error:]
+ -[NSObject(NUControlDataRepresentable) nu_cardinality]
+ -[NSObject(NUControlDataRepresentable) nu_checkDigestibility:]
+ -[NSObject(NUControlDataRepresentable) nu_subdataAtIndex:format:error:]
+ -[NSObject(NUControlDataRepresentable) nu_subdataForKey:format:error:]
+ -[NUArrayDescriptor canAcceptDataWithNonOptionalDescriptor:]
+ -[NUArrayDescriptor defaultValueType]
+ -[NUArrayDescriptor descriptorWithValueType:]
+ -[NUArrayDescriptor hash]
+ -[NUArrayDescriptor initWithElement:min:max:valueType:]
+ -[NUArrayDescriptor initWithValueType:]
+ -[NUAssetCapability .cxx_destruct]
+ -[NUAssetCapability description]
+ -[NUAssetCapability evaluateForAsset:]
+ -[NUAssetCapability format]
+ -[NUAssetCapability initWithName:]
+ -[NUAssetCapability name]
+ -[NUAuxiliaryImageRenderRequest setTargetPixelFormat:]
+ -[NUAuxiliaryImageRenderRequest targetPixelFormat]
+ -[NUBrushStrokeMaskIntersector initWithBrushMask:mask:strokeScale:ciContext:]
+ -[NUChannel nonOptionalChannel]
+ -[NUChannel optionalChannel]
+ -[NUChannel unwrappedSubchannel]
+ -[NUChannelArrayData _untypedValue]
+ -[NUChannelArrayFormat genericFormat]
+ -[NUChannelAudioMediaFormat genericFormat]
+ -[NUChannelComponentMediaFormat genericFormat]
+ -[NUChannelComputedDataMediaFormat genericFormat]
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
+ -[NUChannelControlData isNull]
+ -[NUChannelControlData opaqueValue]
+ -[NUChannelControlData valueOfType:]
+ -[NUChannelControlFormat descriptor]
+ -[NUChannelControlFormat isOptional]
+ -[NUChannelControlFormat nonOptionalFormat]
+ -[NUChannelControlFormat optionalFormat]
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
+ -[NUChannelElementFormat arrayItemFormat]
+ -[NUChannelElementFormat elementChannel]
+ -[NUChannelElementFormat genericFormat]
+ -[NUChannelElementFormat isArray]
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
+ -[NUChannelFormat genericFormat]
+ -[NUChannelFormat isOptional]
+ -[NUChannelFormat isUnknown]
+ -[NUChannelFormat nonOptionalFormat]
+ -[NUChannelFormat optionalFormat]
+ -[NUChannelFormat shortDescription]
+ -[NUChannelFormat unwrappedChannel]
+ -[NUChannelGenericMediaFormat genericFormat]
+ -[NUChannelImageMediaFormat genericFormat]
+ -[NUChannelMediaData _untypedValue]
+ -[NUChannelMediaData dataWithFormat:error:]
+ -[NUChannelMediaData mediaValue]
+ -[NUChannelMediaFormat componentMediaType]
+ -[NUChannelMetadata _untypedValue]
+ -[NUChannelMetadata metadataValue]
+ -[NUChannelMetadataMediaFormat genericFormat]
+ -[NUChannelNilCoalesceExpression compactDescription]
+ -[NUChannelNilCoalesceExpression description]
+ -[NUChannelNilCoalesceExpression evaluateWithLeftData:rightData:outputFormat:error:]
+ -[NUChannelNilCoalesceExpression formatWithLeftData:rightData:error:]
+ -[NUChannelNilCoalesceExpression hash]
+ -[NUChannelNilCoalesceExpression isEqualToExpression:]
+ -[NUChannelNilCoalesceExpression isEqualToNilCoalesceExpression:]
+ -[NUChannelNilCoalesceExpression subexpressionForKey:]
+ -[NUChannelNullData _untypedValue]
+ -[NUChannelNullData isNull]
+ -[NUChannelOptionalFormat .cxx_destruct]
+ -[NUChannelOptionalFormat arrayItemFormat]
+ -[NUChannelOptionalFormat canAcceptDataWithFormat:]
+ -[NUChannelOptionalFormat canSpecializeFormat:]
+ -[NUChannelOptionalFormat channelType]
+ -[NUChannelOptionalFormat debugDescription]
+ -[NUChannelOptionalFormat description]
+ -[NUChannelOptionalFormat elementChannel]
+ -[NUChannelOptionalFormat genericFormat]
+ -[NUChannelOptionalFormat hash]
+ -[NUChannelOptionalFormat initWithWrappedFormat:]
+ -[NUChannelOptionalFormat init]
+ -[NUChannelOptionalFormat isArray]
+ -[NUChannelOptionalFormat isComparableToChannelFormat:]
+ -[NUChannelOptionalFormat isComputedData]
+ -[NUChannelOptionalFormat isEqualToChannelFormat:]
+ -[NUChannelOptionalFormat isEqualToOptionalFormat:]
+ -[NUChannelOptionalFormat isGeneric]
+ -[NUChannelOptionalFormat isOptional]
+ -[NUChannelOptionalFormat nonOptionalFormat]
+ -[NUChannelOptionalFormat optionalFormat]
+ -[NUChannelOptionalFormat requiresSubchannelDataForKey:]
+ -[NUChannelOptionalFormat specializedWithFormat:]
+ -[NUChannelOptionalFormat subchannelFormatForKey:]
+ -[NUChannelOptionalFormat subchannelKeys]
+ -[NUChannelOptionalFormat unwrappedChannel]
+ -[NUChannelOptionalFormat wrappedFormat]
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
+ -[NUClosureExpression .cxx_destruct]
+ -[NUClosureExpression compactDescription]
+ -[NUClosureExpression copyWithArguments:]
+ -[NUClosureExpression description]
+ -[NUClosureExpression evaluateWithArgumentData:format:error:]
+ -[NUClosureExpression formatWithArgumentData:error:]
+ -[NUClosureExpression hash]
+ -[NUClosureExpression initWithName:format:arguments:evaluate:]
+ -[NUClosureExpression isEqualToExpression:]
+ -[NUClosureExpression name]
+ -[NUClosureExpression nu_updateDigest:]
+ -[NUClosureExpression resultFormat]
+ -[NUCompoundDescriptor canAcceptDataWithNonOptionalDescriptor:]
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
+ -[NUControlDescriptor canAcceptDataWithNonOptionalDescriptor:]
+ -[NUControlDescriptor defaultValue]
+ -[NUControlDescriptor descriptorWithObjectType:]
+ -[NUControlDescriptor descriptorWithValueType:]
+ -[NUControlDescriptor enforceValidValue:]
+ -[NUControlDescriptor initWithValueType:]
+ -[NUControlDescriptor isOptional]
+ -[NUControlDescriptor isValue:equalToValue:]
+ -[NUControlDescriptor nonOptionalDescriptor]
+ -[NUControlDescriptor shortDescription]
+ -[NUControlDescriptor subdescriptorForKey:]
+ -[NUControlDescriptor subvalueForKey:value:]
+ -[NUControlDescriptor validate:error:]
+ -[NUControlDescriptor valueType]
+ -[NUCoreImageFilterPipelineProcessor copyWithZone:]
+ -[NUCropModel cropRectFittingSize:nearCenter:]
+ -[NUEnumDescriptor canAcceptDataWithNonOptionalDescriptor:]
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
+ -[NUExpressionComputeProcessor copyWithZone:]
+ -[NUFaceDetectionPipelineProcessor copyWithZone:]
+ -[NUFactory _evictVisionSessionIfUsed]
+ -[NUFixedRegionPolicy initWithRect:scale:]
+ -[NUFixedRegionPolicy initWithRegion:scale:]
+ -[NUGainMapExportOptions .cxx_destruct]
+ -[NUGainMapExportOptions copyWithZone:]
+ -[NUGainMapExportOptions flexRangeProperties]
+ -[NUGainMapExportOptions forceGainMapGeneration]
+ -[NUGainMapExportOptions init]
+ -[NUGainMapExportOptions pixelFormat]
+ -[NUGainMapExportOptions scale]
+ -[NUGainMapExportOptions setFlexRangeProperties:]
+ -[NUGainMapExportOptions setForceGainMapGeneration:]
+ -[NUGainMapExportOptions setPixelFormat:]
+ -[NUGainMapExportOptions setScale:]
+ -[NUGlobalSettings rendererContextUseMemoryLimit]
+ -[NUGlobalSettings setRendererContextUseMemoryLimit:]
+ -[NUGlobalSettings setStandardPreviewSizeInMegapixels:]
+ -[NUGlobalSettings standardPreviewSizeInMegapixels]
+ -[NUHistogramCalculator .cxx_destruct]
+ -[NUHistogramCalculator ciContext]
+ -[NUHistogramCalculator setCiContext:]
+ -[NUHistogramRenderJob mediaToRender:error:]
+ -[NUHistogramRenderJob targetHeadroom]
+ -[NUImageExportJob _defaultGainMapExportOptions:]
+ -[NUImageExportJob _requestedAuxiliaryOptions]
+ -[NUImageExportJob auxErrors]
+ -[NUImageExportJob auxiliaryImageOptions]
+ -[NUImageExportJob setAuxiliaryImageOptions:]
+ -[NUImageExportRequest _commonInit]
+ -[NUImageExportRequest auxiliaryImageOptions]
+ -[NUImageExportRequest gainMapExportOptions]
+ -[NUImageExportRequest progress]
+ -[NUImageExportRequest setAuxiliaryImageOptions:]
+ -[NUImageExportRequest setGainMapExportOptions:]
+ -[NULivePhotoExportFormat .cxx_destruct]
+ -[NULivePhotoExportFormat copyWithZone:]
+ -[NULivePhotoExportFormat imageFormat]
+ -[NULivePhotoExportFormat initWithImageFormat:videoCodecType:]
+ -[NULivePhotoExportFormat init]
+ -[NULivePhotoExportFormat videoCodecType]
+ -[NULivePhotoExportJob .cxx_destruct]
+ -[NULivePhotoExportJob _captureImageResponse:]
+ -[NULivePhotoExportJob _captureVideoResponse:]
+ -[NULivePhotoExportJob complete:]
+ -[NULivePhotoExportJob evaluateRenderDependencies:]
+ -[NULivePhotoExportJob initWithExportRequest:]
+ -[NULivePhotoExportJob initWithLivePhotoExportRequest:]
+ -[NULivePhotoExportJob initWithRequest:]
+ -[NULivePhotoExportJob livePhotoRequest]
+ -[NULivePhotoExportJob result]
+ -[NULivePhotoExportJob wantsCompleteStage]
+ -[NULivePhotoExportJob wantsPrepareNodeCached]
+ -[NULivePhotoExportJob wantsRenderNodeCached]
+ -[NULivePhotoExportJob wantsRenderStage]
+ -[NULivePhotoExportRequest .cxx_destruct]
+ -[NULivePhotoExportRequest _commonInit]
+ -[NULivePhotoExportRequest _renderContextWithName:]
+ -[NULivePhotoExportRequest applyImageOrientationAsMetadata]
+ -[NULivePhotoExportRequest applyVideoOrientationAsMetadata]
+ -[NULivePhotoExportRequest auxiliaryImageOptions]
+ -[NULivePhotoExportRequest copyWithZone:]
+ -[NULivePhotoExportRequest format]
+ -[NULivePhotoExportRequest gainMapExportOptions]
+ -[NULivePhotoExportRequest imageColorSpace]
+ -[NULivePhotoExportRequest imageProperties]
+ -[NULivePhotoExportRequest imageRequest]
+ -[NULivePhotoExportRequest initWithComposition:]
+ -[NULivePhotoExportRequest initWithComposition:destinationURL:]
+ -[NULivePhotoExportRequest initWithMedia:destinationURL:]
+ -[NULivePhotoExportRequest initWithMedia:destinationURL:videoComplementURL:]
+ -[NULivePhotoExportRequest initWithRequest:]
+ -[NULivePhotoExportRequest mediaComponentType]
+ -[NULivePhotoExportRequest newRenderJob]
+ -[NULivePhotoExportRequest pairingIdentifier]
+ -[NULivePhotoExportRequest progress]
+ -[NULivePhotoExportRequest setApplyImageOrientationAsMetadata:]
+ -[NULivePhotoExportRequest setApplyVideoOrientationAsMetadata:]
+ -[NULivePhotoExportRequest setAuxiliaryImageOptions:]
+ -[NULivePhotoExportRequest setFormat:]
+ -[NULivePhotoExportRequest setGainMapExportOptions:]
+ -[NULivePhotoExportRequest setImageColorSpace:]
+ -[NULivePhotoExportRequest setImageProperties:]
+ -[NULivePhotoExportRequest setPairingIdentifier:]
+ -[NULivePhotoExportRequest setTargetHeadroom:]
+ -[NULivePhotoExportRequest setVideoColorSpace:]
+ -[NULivePhotoExportRequest setVideoComplementURL:]
+ -[NULivePhotoExportRequest setVideoOutputSettings:]
+ -[NULivePhotoExportRequest submit:]
+ -[NULivePhotoExportRequest targetHeadroom]
+ -[NULivePhotoExportRequest videoColorSpace]
+ -[NULivePhotoExportRequest videoComplementURL]
+ -[NULivePhotoExportRequest videoOutputSettings]
+ -[NULivePhotoExportRequest videoRequest]
+ -[NUNumberDescriptor canAcceptDataWithNonOptionalDescriptor:]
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
+ -[NUOptionalDescriptor initWithDescriptor:validatedDefaultValue:]
+ -[NUOptionalDescriptor initWithValueType:]
+ -[NUOptionalDescriptor isOptional]
+ -[NUOptionalDescriptor nonOptionalDescriptor]
+ -[NUOptionalDescriptor subdescriptorForKey:]
+ -[NUOptionalDescriptor subvalueForKey:value:]
+ -[NUOptionalDescriptor valueType]
+ -[NUPipelineOutputNode contentHeadroom]
+ -[NUPipelineOutputNode targetHeadroom]
+ -[NUPipelineProcessor copyWithZone:]
+ -[NUPipelineProcessorCache processorForConfiguration:processor:controlData:error:]
+ -[NURectDescriptor descriptorWithValueType:]
+ -[NURectDescriptor hash]
+ -[NURectDescriptor subdescriptorForKey:]
+ -[NURenderJob(Media) alternateMediaForMedia:targetHeadroom:error:]
+ -[NURenderJob(Media) containerMediaForMedia:]
+ -[NURenderJob(Media) gainMapMediaFromBaseMedia:alternateMedia:scale:flexRangeProperties:error:]
+ -[NURenderJob(Media) hdrMediaFromBaseMedia:gainMap:targetHeadroom:error:]
+ -[NURenderJob(Media) mixMedia:alternate:targetHeadroom:error:]
+ -[NURenderJob(Media) toneMapHDRMedia:targetHeadroom:error:]
+ -[NURunQueue synchronize:]
+ -[NURunQueueLane synchronize:]
+ -[NUStandardPreviewScalePolicy .cxx_destruct]
+ -[NUStandardPreviewScalePolicy init]
+ -[NUStandardPreviewScalePolicy scaleForImageGeometry:]
+ -[NUStandardPreviewScalePolicy scaleForImageSize:]
+ -[NUStyleTransferPipeline initWithName:opaque:]
+ -[NUTimeDescriptor descriptorWithValueType:]
+ -[NUTimeDescriptor hash]
+ -[NUUnknownChannelFormat canAcceptDataWithFormat:]
+ -[NUUnknownChannelFormat canSpecializeFormat:]
+ -[NUUnknownChannelFormat channelType]
+ -[NUUnknownChannelFormat hash]
+ -[NUUnknownChannelFormat isComparableToChannelFormat:]
+ -[NUUnknownChannelFormat isEqualToChannelFormat:]
+ -[NUUnknownChannelFormat isGeneric]
+ -[NUUnknownChannelFormat isUnknown]
+ -[NUUnknownChannelFormat specializedWithFormat:]
+ -[NUVectorDescriptor canAcceptDataWithNonOptionalDescriptor:]
+ -[NUVectorDescriptor defaultValueType]
+ -[NUVectorDescriptor descriptorWithValueType:]
+ -[NUVectorDescriptor hash]
+ -[NUVectorDescriptor initWithElement:size:valueType:]
+ -[NUVectorDescriptor initWithValueType:]
+ -[NUVideoCompositor maximumPendingVideoCompositionRequests]
+ -[NUVideoCompositor setMaximumPendingVideoCompositionRequests:]
+ -[NUVideoExportRequest audioMode]
+ -[NUVideoExportRequest audioOutputSettings]
+ -[NUVideoExportRequest maximumPendingVideoCompositionRequests]
+ -[NUVideoExportRequest setAudioMode:]
+ -[NUVideoExportRequest setAudioOutputSettings:]
+ -[NUVideoExportRequest setMaximumPendingVideoCompositionRequests:]
+ -[NUVideoExporterTrack maximumPendingVideoCompositionRequests]
+ -[NUVideoExporterTrack setMaximumPendingVideoCompositionRequests:]
+ -[_NUAsset _evaluateCapability:]
+ -[_NUAsset addCapability:value:]
+ -[_NUAsset dataForCapability:]
+ -[_NUAssetPipeline assetMediaWithOriginalStyle:]
+ -[_NUAssetPipeline containerMediaWithOriginalStyle:error:]
+ -[_NUAssetPipeline initWithAsset:name:]
+ -[_NUAssetPipeline initWithName:opaque:]
+ -[_NUAssetPipeline primaryMediaWithOriginalStyle:deltaMedia:metadataMedia:revertToOriginalStyle:error:]
+ -[_NUAuxiliaryMetadata formatIdentifier]
+ -[_NUAuxiliaryMetadata metadataWithIdentifier:]
+ -[_NUAuxiliaryMetadata nu_updateDigest:]
+ -[_NUCachePipeline initWithName:opaque:]
+ -[_NUCachedComputedMedia mediaWithFormat:error:]
+ -[_NUCachedMedia initWithBaseMedia:cacheNode:format:]
+ -[_NUChannelPort _elementSubportWithChannel:]
+ -[_NUChannelPort clearData]
+ -[_NUChannelPort isElement]
+ -[_NUChannelPort isUnwrapped]
+ -[_NUChannelPort nonOptionalElementSubport]
+ -[_NUChannelPort optionalElementSubport]
+ -[_NUChannelPort unwrappedSubport]
+ -[_NUComposedMedia colorSpace]
+ -[_NUComposedMedia contentHeadroom]
+ -[_NUCompositeMedia mediaWithFormat:error:]
+ -[_NUComputedMedia mediaWithFormat:error:]
+ -[_NUConstantPipeline initWithName:opaque:]
+ -[_NUContainerMedia colorSpace]
+ -[_NUContainerMedia contentHeadroom]
+ -[_NUContainerMedia isContainer]
+ -[_NUContainerPipeline .cxx_destruct]
+ -[_NUContainerPipeline componentFormat]
+ -[_NUContainerPipeline componentInputPort]
+ -[_NUContainerPipeline componentOutputPort]
+ -[_NUContainerPipeline initWithContainerFormat:componentFormat:]
+ -[_NUContainerPipeline initWithName:opaque:]
+ -[_NUCropPipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUCropPipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUCropPipeline initWithName:opaque:]
+ -[_NUEDRHeadroomUpdatePipeline initWithName:opaque:]
+ -[_NUGroupPipeline initWithName:opaque:]
+ -[_NUHDRColorVolumePipeline .cxx_destruct]
+ -[_NUHDRColorVolumePipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUHDRColorVolumePipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUHDRColorVolumePipeline build:]
+ -[_NUHDRColorVolumePipeline initWithName:opaque:]
+ -[_NUHDRGainMapApplyPipeline .cxx_destruct]
+ -[_NUHDRGainMapApplyPipeline initWithName:opaque:]
+ -[_NUHDRGainMapComputePipeline .cxx_destruct]
+ -[_NUHDRGainMapComputePipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUHDRGainMapComputePipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUHDRGainMapComputePipeline build:]
+ -[_NUHDRGainMapComputePipeline initWithName:opaque:]
+ -[_NUHDRToneMapApplyPipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUHDRToneMapApplyPipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUHDRToneMapApplyPipeline initWithName:opaque:]
+ -[_NUHDRToneMapLearnPipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUHDRToneMapLearnPipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUHDRToneMapLearnPipeline initWithName:opaque:]
+ -[_NUHDRToneMapPipeline initWithName:opaque:]
+ -[_NUImageMetadata formatIdentifier]
+ -[_NUImageMetadata metadataWithIdentifier:]
+ -[_NUImageMetadata nu_updateDigest:]
+ -[_NUKeyFramePipeline initWithName:opaque:]
+ -[_NULivePhotoExportResult .cxx_destruct]
+ -[_NULivePhotoExportResult destinationURL]
+ -[_NULivePhotoExportResult pairingIdentifier]
+ -[_NULivePhotoExportResult setDestinationURL:]
+ -[_NULivePhotoExportResult setPairingIdentifier:]
+ -[_NULivePhotoExportResult setVideoComplementURL:]
+ -[_NULivePhotoExportResult videoComplementURL]
+ -[_NULivePhotoRenderResult image]
+ -[_NULivePhotoRenderResult setImage:]
+ -[_NUMapPipeline .cxx_destruct]
+ -[_NUMapPipeline addElementOutputFormat:]
+ -[_NUMapPipeline elementInputPort]
+ -[_NUMapPipeline initWithArrayFormat:]
+ -[_NUMapPipeline initWithName:opaque:]
+ -[_NUMedia colorSpace]
+ -[_NUMedia isContainer]
+ -[_NUMedia mediaWithFormat:error:]
+ -[_NUMediaGeometry valueForKey:]
+ -[_NUOptionalSelectorPipeline _evaluateInputsWithContext:error:]
+ -[_NUOptionalSelectorPipeline _evaluateOutputPort:context:error:]
+ -[_NUOptionalSelectorPipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUOptionalSelectorPipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUOptionalSelectorPipeline alias]
+ -[_NUOptionalSelectorPipeline initWithChannelFormat:]
+ -[_NUOptionalSelectorPipeline initWithChannelFormat:includeFallback:]
+ -[_NUOptionalSelectorPipeline initWithName:opaque:]
+ -[_NUOptionalSelectorPipeline isInline]
+ -[_NUOrientationPipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUOrientationPipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUOrientationPipeline initWithName:opaque:]
+ -[_NUPipeline _addOptionalSelectorWithInput:fallback:error:]
+ -[_NUPipeline _clearInputPort:error:]
+ -[_NUPipeline addContainerPipelineWithContainerFormat:componentFormat:block:]
+ -[_NUPipeline addContainerPipelineWithContainerFormat:componentFormat:block:error:]
+ -[_NUPipeline addPipelineWithBuilder:]
+ -[_NUPipeline clearInputChannel:error:]
+ -[_NUPipeline ifNotNil:else:]
+ -[_NUPipeline ifNotNil:else:error:]
+ -[_NUPipeline initWithName:opaque:]
+ -[_NUPipeline insertContainerMapAt:containerFormat:componentFormat:block:error:]
+ -[_NUPipeline insertContainerMapAt:input:componentFormat:block:error:]
+ -[_NUPipeline insertMap:at:block:error:]
+ -[_NUPipeline insertMapAt:format:block:error:]
+ -[_NUPipeline insertMapAt:input:block:error:]
+ -[_NUPipeline insertMapWithFormat:at:block:error:]
+ -[_NUPipeline insertReduce:with:at:block:error:]
+ -[_NUPipeline insertReduceAt:arrayFormat:resultFormat:block:error:]
+ -[_NUPipeline insertReduceAt:input:initialResult:block:error:]
+ -[_NUPipeline insertReduceWithArrayFormat:resultFormat:at:block:error:]
+ -[_NUPipeline insertSwitchAt:format:unwrappingChannels:block:error:]
+ -[_NUPipeline insertSwitchAt:on:with:block:error:]
+ -[_NUPipeline insertSwitchAt:on:with:unwrappingChannels:block:error:]
+ -[_NUPipeline insertSwitchAt:on:with:unwrappingPorts:block:error:]
+ -[_NUPipeline insertUnwrapAt:withBlock:error:]
+ -[_NUPipeline mapInput:block:error:]
+ -[_NUPipeline processContainer:componentFormat:forEachComponent:error:]
+ -[_NUPipeline processContainerPort:componentFormat:forEachComponentPort:error:]
+ -[_NUPipeline shouldShowContents]
+ -[_NUPipeline switchOn:with:unwrappingPorts:block:]
+ -[_NUPipeline switchOn:with:unwrappingPorts:block:error:]
+ -[_NUPipeline unwrapInputs:block:]
+ -[_NUPipeline unwrapInputs:block:error:]
+ -[_NUPipeline unwrapOptional:]
+ -[_NUPipeline unwrapOptional:error:]
+ -[_NUPipeline updateInputChannels:error:]
+ -[_NUPipeline updateOutputChannels:error:]
+ -[_NUPlaybackRatePipeline initWithName:opaque:]
+ -[_NUProcessorPipeline initWithName:opaque:]
+ -[_NURawAssetPipeline initWithAsset:name:]
+ -[_NURawAssetPipeline initWithAsset:version:name:]
+ -[_NURawDecodeCapability format]
+ -[_NURawDecodePipeline rawForceDraftModeWithOptions:]
+ -[_NUReducePipeline .cxx_destruct]
+ -[_NUReducePipeline elementInputPort]
+ -[_NUReducePipeline initWithArrayFormat:resultFormat:]
+ -[_NUReducePipeline initWithName:opaque:]
+ -[_NUReducePipeline resultInputPort]
+ -[_NUReducePipeline resultOutputPort]
+ -[_NURenderMedia mediaWithFormat:error:]
+ -[_NURenderNodePipeline _formatForInput:]
+ -[_NURenderNodePipeline initWithName:opaque:]
+ -[_NURenderNodePipeline initWithRenderNodeClass:baseSettings:name:]
+ -[_NUSelectorPipeline initWithName:opaque:]
+ -[_NUStraightenPipeline initWithName:opaque:]
+ -[_NUStyleEngineMemoryResource metalCommandQueue]
+ -[_NUStyleEngineMemoryResource setMetalCommandQueue:]
+ -[_NUSwitchPipeline _addOptionalInputChannel:]
+ -[_NUSwitchPipeline _evaluateOutputPort:context:error:]
+ -[_NUSwitchPipeline initWithName:opaque:]
+ -[_NUSwitchPipeline initWithSingleChannelMode:]
+ -[_NUSwitchPipeline isDynamic]
+ -[_NUTagPipeline _genericInputPortsMatchingOutputPort:]
+ -[_NUTagPipeline _genericOutputPortsMatchingInputPort:]
+ -[_NUTagPipeline initWithName:opaque:]
+ -[_NUTrimPipeline initWithName:opaque:]
+ -[_NUUnwrapPipeline _addInputChannel:]
+ -[_NUUnwrapPipeline _addOutputChannel:]
+ -[_NUUnwrapPipeline _evaluateOutputPort:context:error:]
+ -[_NUUnwrapPipeline alias]
+ -[_NUUnwrapPipeline initWithName:opaque:]
+ -[_NUUnwrapPipeline init]
+ -[_NUUnwrapPipeline isDynamic]
+ -[_NUUnwrapPipeline isInline]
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
+ GCC_except_table10683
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
+ GCC_except_table11638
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
+ GCC_except_table2720
+ GCC_except_table2954
+ GCC_except_table2955
+ GCC_except_table2956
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
+ GCC_except_table4257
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
+ GCC_except_table4363
+ GCC_except_table4365
+ GCC_except_table4366
+ GCC_except_table4367
+ GCC_except_table4369
+ GCC_except_table4370
+ GCC_except_table4380
+ GCC_except_table4381
+ GCC_except_table4386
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
+ GCC_except_table4425
+ GCC_except_table4429
+ GCC_except_table4435
+ GCC_except_table4436
+ GCC_except_table4444
+ GCC_except_table4446
+ GCC_except_table4447
+ GCC_except_table4452
+ GCC_except_table4453
+ GCC_except_table4454
+ GCC_except_table4456
+ GCC_except_table4457
+ GCC_except_table4511
+ GCC_except_table4533
+ GCC_except_table4534
+ GCC_except_table4537
+ GCC_except_table4538
+ GCC_except_table4543
+ GCC_except_table4544
+ GCC_except_table4547
+ GCC_except_table4549
+ GCC_except_table4550
+ GCC_except_table4551
+ GCC_except_table4552
+ GCC_except_table4553
+ GCC_except_table4555
+ GCC_except_table4561
+ GCC_except_table4565
+ GCC_except_table4569
+ GCC_except_table4570
+ GCC_except_table4571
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
+ GCC_except_table5906
+ GCC_except_table5907
+ GCC_except_table5908
+ GCC_except_table5909
+ GCC_except_table5910
+ GCC_except_table5913
+ GCC_except_table5914
+ GCC_except_table5917
+ GCC_except_table5920
+ GCC_except_table5921
+ GCC_except_table5927
+ GCC_except_table5928
+ GCC_except_table5929
+ GCC_except_table5930
+ GCC_except_table5933
+ GCC_except_table5941
+ GCC_except_table5942
+ GCC_except_table5970
+ GCC_except_table5971
+ GCC_except_table5976
+ GCC_except_table5977
+ GCC_except_table5979
+ GCC_except_table5983
+ GCC_except_table5990
+ GCC_except_table5997
+ GCC_except_table5999
+ GCC_except_table6004
+ GCC_except_table6009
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
+ GCC_except_table7260
+ GCC_except_table7315
+ GCC_except_table7383
+ GCC_except_table7393
+ GCC_except_table7420
+ GCC_except_table7421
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
+ GCC_except_table9644
+ GCC_except_table9776
+ GCC_except_table9815
+ _AVAppleMakerNote_AssetIdentifier
+ _AVMetadataIdentifierQuickTimeMetadataContentIdentifier
+ _CIRAWDecoderVersion6
+ _CIRAWDecoderVersion6DNG
+ _CIRAWDecoderVersion7
+ _CIRAWDecoderVersion7DNG
+ _CIRAWDecoderVersion8
+ _CIRAWDecoderVersion8DNG
+ _CIRAWDecoderVersion9
+ _CIRAWDecoderVersion9DNG
+ _NUAssetOptionUseOriginalExtent
+ _NUAssetPipelineOptionRawDecodeDraftMode
+ _NUAuxiliaryImageExportOptionAuxiliaryType
+ _NUAuxiliaryImageExportOptionChannelName
+ _NUAuxiliaryImageExportOptionPixelFormat
+ _NUAuxiliaryImageExportOptionRequired
+ _NUChannelNameAlternate
+ _NUChannelNameCondition
+ _NUChannelNameFallback
+ _NUChannelNameInput
+ _NUChannelNameOutput
+ _NUChannelNameResult
+ _NUControlAvailabilityDescription
+ _NUEnumValueClassForValueType
+ _NUEnumValueTypeDescription
+ _NUGainMapComputePipelineOptionMeteorPlusCompatible
+ _NUGainMapComputePipelineOptionScale
+ _NUGainMapComputePipelineOptionUseMeteorPlus
+ _NUMediaAttachmentKeyPixelFormat
+ _NUMediaMetadataFormatIdentifierAuxiliary
+ _NUMediaMetadataFormatIdentifierImage
+ _NUMediaMetadataFormatIdentifierVideo
+ _NURawDecodeDraftModeAuto
+ _NURawDecodeDraftModeDisabled
+ _NURawDecodeDraftModeEnabled
+ _NUSanitizedRenderDestinationLabel
+ _OBJC_CLASS_$_AVMutableMetadataItem
+ _OBJC_CLASS_$_NUAssetCapability
+ _OBJC_CLASS_$_NUChannelContainsExpression
+ _OBJC_CLASS_$_NUChannelForceUnwrapExpression
+ _OBJC_CLASS_$_NUChannelNilCoalesceExpression
+ _OBJC_CLASS_$_NUChannelOptionalFormat
+ _OBJC_CLASS_$_NUChannelUnwrappedFormat
+ _OBJC_CLASS_$_NUClosureExpression
+ _OBJC_CLASS_$_NUGainMapExportOptions
+ _OBJC_CLASS_$_NULivePhotoExportFormat
+ _OBJC_CLASS_$_NULivePhotoExportJob
+ _OBJC_CLASS_$_NULivePhotoExportRequest
+ _OBJC_CLASS_$_NUStandardPreviewScalePolicy
+ _OBJC_CLASS_$_NUUnknownChannelFormat
+ _OBJC_CLASS_$__NULivePhotoExportResult
+ _OBJC_CLASS_$__NUOptionalSelectorPipeline
+ _OBJC_CLASS_$__NURawDecodeCapability
+ _OBJC_CLASS_$__NUUnwrapPipeline
+ _OBJC_IVAR_$_NUAssetCapability._name
+ _OBJC_IVAR_$_NUAuxiliaryImageRenderRequest._targetPixelFormat
+ _OBJC_IVAR_$_NUChannelControlFormat._descriptor
+ _OBJC_IVAR_$_NUChannelOptionalFormat._wrappedFormat
+ _OBJC_IVAR_$_NUChannelPortRef._isUnwrapped
+ _OBJC_IVAR_$_NUChannelUnwrappedFormat._optionalFormat
+ _OBJC_IVAR_$_NUClosureExpression._evaluate
+ _OBJC_IVAR_$_NUClosureExpression._name
+ _OBJC_IVAR_$_NUClosureExpression._resultFormat
+ _OBJC_IVAR_$_NUCompoundDescriptor._identifier
+ _OBJC_IVAR_$_NUCompoundDescriptor._isBuildable
+ _OBJC_IVAR_$_NUControlDescriptor._valueType
+ _OBJC_IVAR_$_NUEnumDescriptor._enumValueType
+ _OBJC_IVAR_$_NUEnumDescriptor._identifier
+ _OBJC_IVAR_$_NUGainMapExportOptions._flexRangeProperties
+ _OBJC_IVAR_$_NUGainMapExportOptions._forceGainMapGeneration
+ _OBJC_IVAR_$_NUGainMapExportOptions._pixelFormat
+ _OBJC_IVAR_$_NUGainMapExportOptions._scale
+ _OBJC_IVAR_$_NUHistogramCalculator._ciContext
+ _OBJC_IVAR_$_NUImageExportJob._auxErrors
+ _OBJC_IVAR_$_NUImageExportJob._auxiliaryImageOptions
+ _OBJC_IVAR_$_NUImageExportRequest._auxiliaryImageOptions
+ _OBJC_IVAR_$_NUImageExportRequest._gainMapExportOptions
+ _OBJC_IVAR_$_NUImageExportRequest._progress
+ _OBJC_IVAR_$_NULivePhotoExportFormat._imageFormat
+ _OBJC_IVAR_$_NULivePhotoExportFormat._videoCodecType
+ _OBJC_IVAR_$_NULivePhotoExportJob._dependentResponseQueue
+ _OBJC_IVAR_$_NULivePhotoExportJob._imageResponse
+ _OBJC_IVAR_$_NULivePhotoExportJob._videoResponse
+ _OBJC_IVAR_$_NULivePhotoExportRequest._applyImageOrientationAsMetadata
+ _OBJC_IVAR_$_NULivePhotoExportRequest._applyVideoOrientationAsMetadata
+ _OBJC_IVAR_$_NULivePhotoExportRequest._auxiliaryImageOptions
+ _OBJC_IVAR_$_NULivePhotoExportRequest._format
+ _OBJC_IVAR_$_NULivePhotoExportRequest._gainMapExportOptions
+ _OBJC_IVAR_$_NULivePhotoExportRequest._imageColorSpace
+ _OBJC_IVAR_$_NULivePhotoExportRequest._imageProperties
+ _OBJC_IVAR_$_NULivePhotoExportRequest._pairingIdentifier
+ _OBJC_IVAR_$_NULivePhotoExportRequest._progress
+ _OBJC_IVAR_$_NULivePhotoExportRequest._targetHeadroom
+ _OBJC_IVAR_$_NULivePhotoExportRequest._videoColorSpace
+ _OBJC_IVAR_$_NULivePhotoExportRequest._videoComplementURL
+ _OBJC_IVAR_$_NULivePhotoExportRequest._videoOutputSettings
+ _OBJC_IVAR_$_NUNumberDescriptor._precision
+ _OBJC_IVAR_$_NUOptionalDescriptor._availability
+ _OBJC_IVAR_$_NUOptionalDescriptor._defaultValue
+ _OBJC_IVAR_$_NUStandardPreviewScalePolicy._actualPolicy
+ _OBJC_IVAR_$_NUVideoCompositor._maximumPendingVideoCompositionRequests
+ _OBJC_IVAR_$_NUVideoExportRequest._audioMode
+ _OBJC_IVAR_$_NUVideoExportRequest._audioOutputSettings
+ _OBJC_IVAR_$_NUVideoExportRequest._maximumPendingVideoCompositionRequests
+ _OBJC_IVAR_$_NUVideoExporterTrack._maximumPendingVideoCompositionRequests
+ _OBJC_IVAR_$__NUContainerPipeline._componentFormat
+ _OBJC_IVAR_$__NUContainerPipeline._componentInputPort
+ _OBJC_IVAR_$__NUContainerPipeline._componentOutputPort
+ _OBJC_IVAR_$__NUHDRColorVolumePipeline._filterProcessor
+ _OBJC_IVAR_$__NUHDRGainMapApplyPipeline._filterProcessor
+ _OBJC_IVAR_$__NUHDRGainMapComputePipeline._compatibleWithMeteorPlus
+ _OBJC_IVAR_$__NUHDRGainMapComputePipeline._filterProcessor
+ _OBJC_IVAR_$__NUHDRGainMapComputePipeline._gainMapScale
+ _OBJC_IVAR_$__NUHDRGainMapComputePipeline._useMeteorPlus
+ _OBJC_IVAR_$__NULivePhotoExportResult._destinationURL
+ _OBJC_IVAR_$__NULivePhotoExportResult._pairingIdentifier
+ _OBJC_IVAR_$__NULivePhotoExportResult._videoComplementURL
+ _OBJC_IVAR_$__NULivePhotoRenderResult._image
+ _OBJC_IVAR_$__NUMapPipeline._arrayChannel
+ _OBJC_IVAR_$__NUMapPipeline._elementInputPort
+ _OBJC_IVAR_$__NUOptionalSelectorPipeline._fallback
+ _OBJC_IVAR_$__NUPipeline._isOpaque
+ _OBJC_IVAR_$__NUReducePipeline._arrayChannel
+ _OBJC_IVAR_$__NUReducePipeline._elementInputPort
+ _OBJC_IVAR_$__NUReducePipeline._resultChannel
+ _OBJC_IVAR_$__NUReducePipeline._resultInputPort
+ _OBJC_IVAR_$__NUReducePipeline._resultOutputPort
+ _OBJC_IVAR_$__NUStyleEngineMemoryResource._metalCommandQueue
+ _OBJC_IVAR_$__NUSwitchPipeline._singleMode
+ _OBJC_METACLASS_$_NUAssetCapability
+ _OBJC_METACLASS_$_NUChannelContainsExpression
+ _OBJC_METACLASS_$_NUChannelForceUnwrapExpression
+ _OBJC_METACLASS_$_NUChannelNilCoalesceExpression
+ _OBJC_METACLASS_$_NUChannelOptionalFormat
+ _OBJC_METACLASS_$_NUChannelUnwrappedFormat
+ _OBJC_METACLASS_$_NUClosureExpression
+ _OBJC_METACLASS_$_NUGainMapExportOptions
+ _OBJC_METACLASS_$_NULivePhotoExportFormat
+ _OBJC_METACLASS_$_NULivePhotoExportJob
+ _OBJC_METACLASS_$_NULivePhotoExportRequest
+ _OBJC_METACLASS_$_NUStandardPreviewScalePolicy
+ _OBJC_METACLASS_$_NUUnknownChannelFormat
+ _OBJC_METACLASS_$__NULivePhotoExportResult
+ _OBJC_METACLASS_$__NUOptionalSelectorPipeline
+ _OBJC_METACLASS_$__NURawDecodeCapability
+ _OBJC_METACLASS_$__NUUnwrapPipeline
+ _OUTLINED_FUNCTION_24
+ _OUTLINED_FUNCTION_25
+ _OUTLINED_FUNCTION_26
+ _OUTLINED_FUNCTION_27
+ _OUTLINED_FUNCTION_28
+ _OUTLINED_FUNCTION_29
+ _OUTLINED_FUNCTION_30
+ _OUTLINED_FUNCTION_31
+ _OUTLINED_FUNCTION_32
+ _OUTLINED_FUNCTION_33
+ _OUTLINED_FUNCTION_34
+ _OUTLINED_FUNCTION_35
+ _OUTLINED_FUNCTION_36
+ _OUTLINED_FUNCTION_37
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
+ __OBJC_$_CLASS_METHODS_NULivePhotoExportFormat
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
+ __OBJC_$_INSTANCE_METHODS_NUAssetCapability
+ __OBJC_$_INSTANCE_METHODS_NUCIImageSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS_NUChannelContainsExpression
+ __OBJC_$_INSTANCE_METHODS_NUChannelData
+ __OBJC_$_INSTANCE_METHODS_NUChannelForceUnwrapExpression
+ __OBJC_$_INSTANCE_METHODS_NUChannelNilCoalesceExpression
+ __OBJC_$_INSTANCE_METHODS_NUChannelOptionalFormat
+ __OBJC_$_INSTANCE_METHODS_NUChannelUnwrappedFormat
+ __OBJC_$_INSTANCE_METHODS_NUClosureExpression
+ __OBJC_$_INSTANCE_METHODS_NUFileSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS_NUGainMapExportOptions
+ __OBJC_$_INSTANCE_METHODS_NULivePhotoExportFormat
+ __OBJC_$_INSTANCE_METHODS_NULivePhotoExportJob
+ __OBJC_$_INSTANCE_METHODS_NULivePhotoExportRequest
+ __OBJC_$_INSTANCE_METHODS_NULivePhotoSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS_NUMultipleSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS_NURenderJob(DebugAdditions|Media|RendererSupport)
+ __OBJC_$_INSTANCE_METHODS_NUSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS_NUStandardPreviewScalePolicy
+ __OBJC_$_INSTANCE_METHODS_NUUnknownChannelFormat
+ __OBJC_$_INSTANCE_METHODS_NUVideoDataSourceDefinition(NUAssetLoader|NodeProvider)
+ __OBJC_$_INSTANCE_METHODS__NULivePhotoExportResult
+ __OBJC_$_INSTANCE_METHODS__NUOptionalSelectorPipeline
+ __OBJC_$_INSTANCE_METHODS__NURawDecodeCapability
+ __OBJC_$_INSTANCE_METHODS__NUUnwrapPipeline
+ __OBJC_$_INSTANCE_VARIABLES_NUAssetCapability
+ __OBJC_$_INSTANCE_VARIABLES_NUChannelOptionalFormat
+ __OBJC_$_INSTANCE_VARIABLES_NUChannelUnwrappedFormat
+ __OBJC_$_INSTANCE_VARIABLES_NUClosureExpression
+ __OBJC_$_INSTANCE_VARIABLES_NUGainMapExportOptions
+ __OBJC_$_INSTANCE_VARIABLES_NULivePhotoExportFormat
+ __OBJC_$_INSTANCE_VARIABLES_NULivePhotoExportJob
+ __OBJC_$_INSTANCE_VARIABLES_NULivePhotoExportRequest
+ __OBJC_$_INSTANCE_VARIABLES_NUStandardPreviewScalePolicy
+ __OBJC_$_INSTANCE_VARIABLES__NUContainerPipeline
+ __OBJC_$_INSTANCE_VARIABLES__NUHDRColorVolumePipeline
+ __OBJC_$_INSTANCE_VARIABLES__NUHDRGainMapApplyPipeline
+ __OBJC_$_INSTANCE_VARIABLES__NULivePhotoExportResult
+ __OBJC_$_INSTANCE_VARIABLES__NUMapPipeline
+ __OBJC_$_INSTANCE_VARIABLES__NUOptionalSelectorPipeline
+ __OBJC_$_INSTANCE_VARIABLES__NUReducePipeline
+ __OBJC_$_PROP_LIST_AVVideoCompositingPrivate
+ __OBJC_$_PROP_LIST_NSObject_$_NUControlDataRepresentable
+ __OBJC_$_PROP_LIST_NUAssetCapability
+ __OBJC_$_PROP_LIST_NUChannelOptionalFormat
+ __OBJC_$_PROP_LIST_NUClosureExpression
+ __OBJC_$_PROP_LIST_NUGainMapExportOptions
+ __OBJC_$_PROP_LIST_NULivePhotoExportFormat
+ __OBJC_$_PROP_LIST_NULivePhotoExportJob
+ __OBJC_$_PROP_LIST_NULivePhotoExportRequest
+ __OBJC_$_PROP_LIST_NULivePhotoExportResult
+ __OBJC_$_PROP_LIST_NUMediaMetadataPrivate
+ __OBJC_$_PROP_LIST_NUStandardPreviewScalePolicy
+ __OBJC_$_PROP_LIST__NUContainerPipeline
+ __OBJC_$_PROP_LIST__NULivePhotoExportResult
+ __OBJC_$_PROP_LIST__NUMapPipeline
+ __OBJC_$_PROP_LIST__NUReducePipeline
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_AVVideoCompositingPrivate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_NULivePhotoExportResult
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_NUMediaMetadataPrivate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_AVVideoCompositingPrivate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_NULivePhotoExportResult
+ __OBJC_$_PROTOCOL_METHOD_TYPES_NUMediaMetadataPrivate
+ __OBJC_$_PROTOCOL_REFS_AVVideoCompositingPrivate
+ __OBJC_$_PROTOCOL_REFS_NUEnumValueRepresentable
+ __OBJC_$_PROTOCOL_REFS_NULivePhotoExportResult
+ __OBJC_$_PROTOCOL_REFS_NUMediaMetadataPrivate
+ __OBJC_CATEGORY_PROTOCOLS_$_NSObject_$_NUControlDataRepresentable
+ __OBJC_CLASS_PROTOCOLS_$_NSNumber(NUControlDataRepresentable|NUEnumValueRepresentable|NUSchemaAdditions)
+ __OBJC_CLASS_PROTOCOLS_$_NSString(NUControlDataRepresentable|NUEnumValueRepresentable|NUDigest)
+ __OBJC_CLASS_PROTOCOLS_$_NUGainMapExportOptions
+ __OBJC_CLASS_PROTOCOLS_$_NULivePhotoExportFormat
+ __OBJC_CLASS_PROTOCOLS_$_NULivePhotoExportRequest
+ __OBJC_CLASS_PROTOCOLS_$_NUPipelineProcessor
+ __OBJC_CLASS_PROTOCOLS_$_NUStandardPreviewScalePolicy
+ __OBJC_CLASS_PROTOCOLS_$__NULivePhotoExportResult
+ __OBJC_CLASS_RO_$_NUAssetCapability
+ __OBJC_CLASS_RO_$_NUChannelContainsExpression
+ __OBJC_CLASS_RO_$_NUChannelForceUnwrapExpression
+ __OBJC_CLASS_RO_$_NUChannelNilCoalesceExpression
+ __OBJC_CLASS_RO_$_NUChannelOptionalFormat
+ __OBJC_CLASS_RO_$_NUChannelUnwrappedFormat
+ __OBJC_CLASS_RO_$_NUClosureExpression
+ __OBJC_CLASS_RO_$_NUGainMapExportOptions
+ __OBJC_CLASS_RO_$_NULivePhotoExportFormat
+ __OBJC_CLASS_RO_$_NULivePhotoExportJob
+ __OBJC_CLASS_RO_$_NULivePhotoExportRequest
+ __OBJC_CLASS_RO_$_NUStandardPreviewScalePolicy
+ __OBJC_CLASS_RO_$_NUUnknownChannelFormat
+ __OBJC_CLASS_RO_$__NULivePhotoExportResult
+ __OBJC_CLASS_RO_$__NUOptionalSelectorPipeline
+ __OBJC_CLASS_RO_$__NURawDecodeCapability
+ __OBJC_CLASS_RO_$__NUUnwrapPipeline
+ __OBJC_LABEL_PROTOCOL_$_AVVideoCompositingPrivate
+ __OBJC_LABEL_PROTOCOL_$_NUEnumValueRepresentable
+ __OBJC_LABEL_PROTOCOL_$_NULivePhotoExportResult
+ __OBJC_LABEL_PROTOCOL_$_NUMediaMetadataPrivate
+ __OBJC_METACLASS_RO_$_NUAssetCapability
+ __OBJC_METACLASS_RO_$_NUChannelContainsExpression
+ __OBJC_METACLASS_RO_$_NUChannelForceUnwrapExpression
+ __OBJC_METACLASS_RO_$_NUChannelNilCoalesceExpression
+ __OBJC_METACLASS_RO_$_NUChannelOptionalFormat
+ __OBJC_METACLASS_RO_$_NUChannelUnwrappedFormat
+ __OBJC_METACLASS_RO_$_NUClosureExpression
+ __OBJC_METACLASS_RO_$_NUGainMapExportOptions
+ __OBJC_METACLASS_RO_$_NULivePhotoExportFormat
+ __OBJC_METACLASS_RO_$_NULivePhotoExportJob
+ __OBJC_METACLASS_RO_$_NULivePhotoExportRequest
+ __OBJC_METACLASS_RO_$_NUStandardPreviewScalePolicy
+ __OBJC_METACLASS_RO_$_NUUnknownChannelFormat
+ __OBJC_METACLASS_RO_$__NULivePhotoExportResult
+ __OBJC_METACLASS_RO_$__NUOptionalSelectorPipeline
+ __OBJC_METACLASS_RO_$__NURawDecodeCapability
+ __OBJC_METACLASS_RO_$__NUUnwrapPipeline
+ __OBJC_PROTOCOL_$_AVVideoCompositingPrivate
+ __OBJC_PROTOCOL_$_NUEnumValueRepresentable
+ __OBJC_PROTOCOL_$_NULivePhotoExportResult
+ __OBJC_PROTOCOL_$_NUMediaMetadataPrivate
+ __ZL19NUCropClosestCenterPK15NUCropHalfPlaneDv2_dPS2_
+ ___101+[_NUStyleEngineMemoryResource usingSharedMemoryResourceForMetalCommandQueue:withDescriptor:perform:]_block_invoke
+ ___26-[NURunQueue synchronize:]_block_invoke
+ ___29-[NUImageExportJob auxErrors]_block_invoke
+ ___34-[NUClosureExpression description]_block_invoke
+ ___34-[_NUChannelPort unwrappedSubport]_block_invoke
+ ___34-[_NUPipeline unwrapInputs:block:]_block_invoke
+ ___40-[_NUPipeline unwrapInputs:block:error:]_block_invoke
+ ___41-[NUClosureExpression compactDescription]_block_invoke
+ ___41-[NURenderContext _dequeueRateLimitedJob]_block_invoke
+ ___41-[_NUPipeline updateInputChannels:error:]_block_invoke
+ ___42-[_NUPipeline updateOutputChannels:error:]_block_invoke
+ ___44-[NUFactory _applicationWillBecomeInactive:]_block_invoke
+ ___45-[NUChannelExpression nu_checkDigestibility:]_block_invoke
+ ___45-[_NUChannelPort _elementSubportWithChannel:]_block_invoke
+ ___45-[_NUPipeline insertMapAt:input:block:error:]_block_invoke
+ ___46-[_NUPipeline insertMapAt:format:block:error:]_block_invoke
+ ___49-[NUGlobalSettings rendererContextUseMemoryLimit]_block_invoke
+ ___50-[_NUPipeline insertSwitchAt:on:with:block:error:]_block_invoke
+ ___51-[NUGlobalSettings standardPreviewSizeInMegapixels]_block_invoke
+ ___51-[NULivePhotoExportJob evaluateRenderDependencies:]_block_invoke
+ ___51-[NULivePhotoExportJob evaluateRenderDependencies:]_block_invoke_2
+ ___51-[_NUPipeline switchOn:with:unwrappingPorts:block:]_block_invoke
+ ___51-[_NURawProfilePipeline_v0 buildWithOptions:error:]_block_invoke_2
+ ___51-[_NURawProfilePipeline_v1 buildWithOptions:error:]_block_invoke_2
+ ___54-[NUChannelContainerMediaFormat componentsDescription]_block_invoke
+ ___62+[_NURawAssetPipeline rawDecodeVersionForAsset:options:error:]_block_invoke_2
+ ___62+[_NURawAssetPipeline rawDecodeVersionForAsset:options:error:]_block_invoke_3
+ ___62+[_NURawAssetPipeline rawDecodeVersionForAsset:options:error:]_block_invoke_4
+ ___62-[_NUPipeline insertReduceAt:input:initialResult:block:error:]_block_invoke
+ ___64+[NUPipelineProcessor processorWithName:bundleIdentifier:error:]_block_invoke
+ ___66-[_NUPipeline insertSwitchAt:on:with:unwrappingPorts:block:error:]_block_invoke
+ ___67-[_NUHDRToneMapLearnPipeline _genericInputPortsMatchingOutputPort:]_block_invoke
+ ___67-[_NUHDRToneMapLearnPipeline _genericOutputPortsMatchingInputPort:]_block_invoke
+ ___67-[_NUPipeline insertReduceAt:arrayFormat:resultFormat:block:error:]_block_invoke
+ ___70-[NUEnumDescriptor initWithEnumValueType:values:identifier:valueType:]_block_invoke
+ ___71-[_NUPipeline processContainer:componentFormat:forEachComponent:error:]_block_invoke
+ ___77-[_NUPipeline addContainerPipelineWithContainerFormat:componentFormat:block:]_block_invoke
+ ___79-[_NUPipeline processContainerPort:componentFormat:forEachComponentPort:error:]_block_invoke
+ ___82-[NUPipelineProcessorCache processorForConfiguration:processor:controlData:error:]_block_invoke
+ ___block_descriptor_32_e28_B32?0"NURenderJob"8Q16^B24l
+ ___block_descriptor_40_e29_B16?0"NUChannelExpression"8l
+ ___block_descriptor_40_e8_32bs_e64_"NSDictionary"32?0"<NUMutablePipeline>"8"NSDictionary"16^24ls32l8
+ ___block_descriptor_40_e8_32bs_e73_"NUChannelPortRef"32?0"_NUContainerPipeline"8"NUChannelPortRef"16^24ls32l8
+ ___block_descriptor_40_e8_32bs_e84_"NUChannelPortRef"40?0"<NUMutablePipeline>"8"NUChannelPortRef"16"NSArray"24^32ls32l8
+ ___block_descriptor_40_e8_32s_e26_B32?0"NUChannel"8Q16^B24ls32l8
+ ___block_descriptor_40_e8_32s_e35_"_NUChannelPort"16?0"NUChannel"8ls32l8
+ ___block_descriptor_40_e8_32s_e42_v32?0"NSString"8"NUChannelFormat"16^B24ls32l8
+ ___block_descriptor_40_e8_B16?08lu32l8
+ ___block_descriptor_48_e8_32s40bs_e82_"<NUChannelOutputPort>"32?0"<NUMutablePipeline>"8"<NUChannelOutputPort>"16^24ls40l8s32l8
+ ___block_descriptor_48_e8_32s40r_e42_v32?0"NSString"8"NUChannelFormat"16^B24ls32l8r40l8
+ ___block_descriptor_56_e8_32s40r48r_e42_v32?0"NSString"8"NUChannelFormat"16^B24lr40l8r48l8s32l8
+ ___block_descriptor_56_e8_32s40r48r_e5_v8?0lr40l8s32l8r48l8
+ ___block_descriptor_56_e8_32s40r_e5_v8?0lr40l8s32l8
+ ___block_descriptor_56_e8_32s40s48r_e5_v8?0lr48l8s32l8s40l8
+ ___block_descriptor_56_e8_32s40s48s_e20_v16?0"NUResponse"8ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48s_e26_v32?0"NUChannel"8Q16^B24ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e33_B24?0"<NUMutablePipeline>"8^16ls32l8s40l8s56l8s48l8
+ ___block_descriptor_64_e8_32s40s48s56r_e5_v8?0lr56l8s32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48s56s_e36_v32?0"NSString"8"<NUMedia>"16^B24ls32l8s40l8s48l8s56l8
+ _associated conformance So20NURawDecodeDraftModeaSHSCSQ
+ _associated conformance So20NURawDecodeDraftModeas12CaseIterable12NeutrinoCore8AllCasessACP_Sl
+ _associated conformance So20NURawDecodeDraftModeas20_SwiftNewtypeWrapperSCSY
+ _associated conformance So20NURawDecodeDraftModeas20_SwiftNewtypeWrapperSCs35_HasCustomAnyHashableRepresentation
+ _kCGImagePropertyColorModel
+ _kCGImagePropertyProfileName
+ _kCIFormat420f
+ _kCIFormat420v
+ _kCMMetadataBaseDataType_ISOLatin1
+ _kCMMetadataBaseDataType_MacRoman
+ _kCMMetadataBaseDataType_RawData
+ _kCMMetadataBaseDataType_UTF16
+ _kCMMetadataBaseDataType_UTF8
+ _swift_release_x28
+ _swift_retain_x26
+ _swift_retain_x27
+ _symbolic Say_____G So20NURawDecodeDraftModea
+ _symbolic _____ So20NURawDecodeDraftModea
+ _symbolic ______pSDy_____So16NUChannelPortRefCGAE______pIgggozo_ So17NUMutablePipelineP So13NUChannelNamea s5ErrorP
+ _symbolic ______pSDy_____So16NUChannelPortRefCGSAySo7NSErrorCSgGSgAESgIgggyo_ So17NUMutablePipelineP So13NUChannelNamea
+ _symbolic ______pSo16NUChannelPortRefCA2C______pIggggozo_ So17NUMutablePipelineP s5ErrorP
+ _symbolic ______pSo16NUChannelPortRefCACSAySo7NSErrorCSgGSgACSgIggggyo_ So17NUMutablePipelineP
+ _symbolic ______pSo16NUChannelPortRefCSayACGAC______pIggggozo_ So17NUMutablePipelineP s5ErrorP
+ _symbolic ______pSo16NUChannelPortRefCSayACGSAySo7NSErrorCSgGSgACSgIggggyo_ So17NUMutablePipelineP
+ _symbolic _____y_____G s23_ContiguousArrayStorageC So20NURawDecodeDraftModea
+ _type_layout_string So20NURawDecodeDraftModea
+ _type_layout_string So7NUScalea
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
- +[NUChannelFormat null]
- +[NUChannelPortRef parseLocation:pipelinePath:portMatching:isInput:isConnectedInput:error:]
- +[NUGlobalSettings rendererContextUseMemoryLimit]
- +[NUGlobalSettings setRendererContextUseMemoryLimit:]
- +[NUMediaGeometryExpression geometryDescriptor]
- +[NUPipelineFactory computePipelineWithProcessorIdentifier:error:]
- +[NUPipelineFactory metadataPipelineWithProcessorIdentifier:error:]
- +[NUPipelineFactory renderPipelineWithProcessorIdentifier:error:]
- +[NUPipelineProcessor processorWithIdentifier:error:]
- +[_NUPipeline defaultPipelineNameWithIdentifier:]
- +[_NUStyleEngineMemoryResource usingSharedMemoryResourceForDevice:withDescriptor:perform:]
- -[NSObject(NUControlDataRepresentable) nu_valueForKey:format:error:]
- -[NUArrayDescriptor canAcceptDataWithDescriptor:]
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
- -[NUChannelFormat isNull]
- -[NUChannelMediaData value]
- -[NUChannelMetadata value]
- -[NUChannelNullData initWithFormat:]
- -[NUChannelNullData value]
- -[NUChannelNullFormat canAcceptDataWithFormat:]
- -[NUChannelNullFormat channelType]
- -[NUChannelNullFormat hash]
- -[NUChannelNullFormat isComparableToChannelFormat:]
- -[NUChannelNullFormat isEqualToChannelFormat:]
- -[NUChannelNullFormat isNull]
- -[NUCompoundDescriptor canAcceptDataWithDescriptor:]
- -[NUCompoundDescriptor descriptorForKey:]
- -[NUCompoundDescriptor valueForKey:data:]
- -[NUControlDescriptor descriptorForKey:]
- -[NUControlDescriptor initWithAttributes:]
- -[NUControlDescriptor valueForKey:data:]
- -[NUEnumDescriptor canAcceptDataWithDescriptor:]
- -[NUFixedRegionPolicy setScale:]
- -[NUImageExportJob auxiliaryImageTypes]
- -[NUMediaGeometryDescriptor initWithProperties:]
- -[NUMediaGeometryDescriptor init]
- -[NUMediaGeometryDescriptor valueForKey:data:]
- -[NUNumberDescriptor canAcceptDataWithDescriptor:]
- -[NUOptionalDescriptor descriptorDefault]
- -[NUPipelineProcessorCache processorForConfiguration:identifier:controlData:error:]
- -[NURectDescriptor descriptorForKey:]
- -[NUStyleTransferPipeline initWithIdentifier:]
- -[NUVectorDescriptor canAcceptDataWithDescriptor:]
- -[NUVideoExportRequest setProgress:]
- -[_NUAssetPipeline initWithAsset:identifier:]
- -[_NUAssetPipeline initWithIdentifier:]
- -[_NUCachePipeline initWithIdentifier:]
- -[_NUConstantPipeline initWithIdentifier:]
- -[_NUContainerPipeline initWithIdentifier:]
- -[_NUContainerPipeline init]
- -[_NUCropPipeline initWithIdentifier:]
- -[_NUEDRHeadroomUpdatePipeline initWithIdentifier:]
- -[_NUGroupPipeline initWithIdentifier:]
- -[_NUHDRColorVolumePipeline initWithIdentifier:]
- -[_NUHDRGainMapApplyPipeline initWithIdentifier:]
- -[_NUHDRGainMapComputePipeline initWithIdentifier:]
- -[_NUHDRToneMapApplyPipeline initWithIdentifier:]
- -[_NUHDRToneMapLearnPipeline initWithIdentifier:]
- -[_NUHDRToneMapPipeline initWithIdentifier:]
- -[_NUKeyFramePipeline initWithIdentifier:]
- -[_NUMapPipeline _addInputChannel:]
- -[_NUMapPipeline _addOutputChannel:]
- -[_NUMapPipeline initWithIdentifier:]
- -[_NUMapPipeline init]
- -[_NUOrientationPipeline initWithIdentifier:]
- -[_NUPipeline addContainerPipeline:]
- -[_NUPipeline addContainerPipeline:error:]
- -[_NUPipeline addMapPipeline:error:]
- -[_NUPipeline addReducePipeline:error:]
- -[_NUPipeline identifier]
- -[_NUPipeline initWithIdentifier:]
- -[_NUPipeline processContainer:forEachComponent:error:]
- -[_NUPipeline processContainerPort:forEachComponentPort:error:]
- -[_NUPlaybackRatePipeline initWithIdentifier:]
- -[_NUPrimitivePipeline isOpaque]
- -[_NUProcessorPipeline initWithIdentifier:]
- -[_NURawAssetPipeline initWithAsset:identifier:]
- -[_NURawAssetPipeline initWithAsset:version:identifier:]
- -[_NUReducePipeline _addInputChannel:]
- -[_NUReducePipeline initWithIdentifier:]
- -[_NUReducePipeline init]
- -[_NURenderNodePipeline initWithIdentifier:]
- -[_NURenderNodePipeline initWithRenderNodeClass:baseSettings:identifier:]
- -[_NUSelectorPipeline initWithIdentifier:]
- -[_NUStraightenPipeline initWithIdentifier:]
- -[_NUStyleRevertPipeline buildWithOptions:error:]
- -[_NUStyleRevertPipeline containerMediaWithOriginalStyle:error:]
- -[_NUStyleRevertPipeline primaryMediaWithOriginalStyle:deltaMedia:metadataMedia:revertToOriginalStyle:error:]
- -[_NUSwitchPipeline initWithIdentifier:]
- -[_NUTagPipeline initWithIdentifier:]
- -[_NUTrimPipeline initWithIdentifier:]
- GCC_except_table10016
- GCC_except_table10026
- GCC_except_table10241
- GCC_except_table10242
- GCC_except_table10248
- GCC_except_table10249
- GCC_except_table10251
- GCC_except_table10252
- GCC_except_table10349
- GCC_except_table10350
- GCC_except_table10353
- GCC_except_table10354
- GCC_except_table10355
- GCC_except_table10356
- GCC_except_table10357
- GCC_except_table10358
- GCC_except_table10360
- GCC_except_table10363
- GCC_except_table10364
- GCC_except_table10366
- GCC_except_table10367
- GCC_except_table10368
- GCC_except_table10370
- GCC_except_table10371
- GCC_except_table10381
- GCC_except_table10382
- GCC_except_table10387
- GCC_except_table10388
- GCC_except_table10389
- GCC_except_table10390
- GCC_except_table10392
- GCC_except_table10393
- GCC_except_table10394
- GCC_except_table10395
- GCC_except_table10397
- GCC_except_table10398
- GCC_except_table10399
- GCC_except_table10400
- GCC_except_table10401
- GCC_except_table10402
- GCC_except_table10403
- GCC_except_table10406
- GCC_except_table10407
- GCC_except_table10410
- GCC_except_table10411
- GCC_except_table10412
- GCC_except_table10418
- GCC_except_table10419
- GCC_except_table10420
- GCC_except_table10421
- GCC_except_table10422
- GCC_except_table10423
- GCC_except_table10425
- GCC_except_table10427
- GCC_except_table10428
- GCC_except_table10429
- GCC_except_table10434
- GCC_except_table10435
- GCC_except_table10436
- GCC_except_table10437
- GCC_except_table10438
- GCC_except_table10440
- GCC_except_table10441
- GCC_except_table10442
- GCC_except_table10443
- GCC_except_table10444
- GCC_except_table10445
- GCC_except_table10446
- GCC_except_table10447
- GCC_except_table10452
- GCC_except_table10453
- GCC_except_table10454
- GCC_except_table10455
- GCC_except_table10456
- GCC_except_table10457
- GCC_except_table105
- GCC_except_table10503
- GCC_except_table10554
- GCC_except_table106
- GCC_except_table10631
- GCC_except_table10635
- GCC_except_table1071
- GCC_except_table108
- GCC_except_table109
- GCC_except_table11077
- GCC_except_table11238
- GCC_except_table11240
- GCC_except_table11286
- GCC_except_table11338
- GCC_except_table11346
- GCC_except_table11351
- GCC_except_table11352
- GCC_except_table11356
- GCC_except_table1266
- GCC_except_table1270
- GCC_except_table1278
- GCC_except_table1279
- GCC_except_table1280
- GCC_except_table1283
- GCC_except_table1284
- GCC_except_table1285
- GCC_except_table1306
- GCC_except_table1315
- GCC_except_table1338
- GCC_except_table1342
- GCC_except_table1344
- GCC_except_table1345
- GCC_except_table1346
- GCC_except_table1356
- GCC_except_table1404
- GCC_except_table1406
- GCC_except_table1620
- GCC_except_table1634
- GCC_except_table1646
- GCC_except_table1669
- GCC_except_table1681
- GCC_except_table1686
- GCC_except_table170
- GCC_except_table1775
- GCC_except_table1778
- GCC_except_table1787
- GCC_except_table1809
- GCC_except_table1834
- GCC_except_table1835
- GCC_except_table1901
- GCC_except_table2025
- GCC_except_table2026
- GCC_except_table2027
- GCC_except_table2028
- GCC_except_table2029
- GCC_except_table2031
- GCC_except_table2056
- GCC_except_table2110
- GCC_except_table2219
- GCC_except_table2220
- GCC_except_table2757
- GCC_except_table2822
- GCC_except_table2870
- GCC_except_table2882
- GCC_except_table3041
- GCC_except_table3188
- GCC_except_table324
- GCC_except_table3268
- GCC_except_table3275
- GCC_except_table3276
- GCC_except_table3277
- GCC_except_table3278
- GCC_except_table3279
- GCC_except_table3282
- GCC_except_table3283
- GCC_except_table3286
- GCC_except_table3289
- GCC_except_table3290
- GCC_except_table3292
- GCC_except_table3295
- GCC_except_table3296
- GCC_except_table3297
- GCC_except_table3298
- GCC_except_table3299
- GCC_except_table3300
- GCC_except_table3301
- GCC_except_table3302
- GCC_except_table3310
- GCC_except_table3313
- GCC_except_table3314
- GCC_except_table3319
- GCC_except_table332
- GCC_except_table3326
- GCC_except_table3342
- GCC_except_table3343
- GCC_except_table3348
- GCC_except_table3349
- GCC_except_table3351
- GCC_except_table3354
- GCC_except_table3355
- GCC_except_table3359
- GCC_except_table3362
- GCC_except_table3363
- GCC_except_table3365
- GCC_except_table3366
- GCC_except_table3369
- GCC_except_table3371
- GCC_except_table3373
- GCC_except_table3374
- GCC_except_table3375
- GCC_except_table3376
- GCC_except_table3377
- GCC_except_table3381
- GCC_except_table3387
- GCC_except_table347
- GCC_except_table3739
- GCC_except_table388
- GCC_except_table3919
- GCC_except_table3988
- GCC_except_table3992
- GCC_except_table3994
- GCC_except_table4131
- GCC_except_table4139
- GCC_except_table4140
- GCC_except_table4145
- GCC_except_table4151
- GCC_except_table4156
- GCC_except_table416
- GCC_except_table4179
- GCC_except_table4186
- GCC_except_table4191
- GCC_except_table4193
- GCC_except_table422
- GCC_except_table4320
- GCC_except_table4321
- GCC_except_table4322
- GCC_except_table4325
- GCC_except_table4326
- GCC_except_table4327
- GCC_except_table4332
- GCC_except_table4334
- GCC_except_table4339
- GCC_except_table4340
- GCC_except_table4341
- GCC_except_table4343
- GCC_except_table4345
- GCC_except_table4360
- GCC_except_table4424
- GCC_except_table4433
- GCC_except_table4439
- GCC_except_table4451
- GCC_except_table4459
- GCC_except_table4460
- GCC_except_table4461
- GCC_except_table4463
- GCC_except_table4470
- GCC_except_table4472
- GCC_except_table4473
- GCC_except_table469
- GCC_except_table4849
- GCC_except_table4960
- GCC_except_table4966
- GCC_except_table4969
- GCC_except_table4979
- GCC_except_table4983
- GCC_except_table5107
- GCC_except_table5237
- GCC_except_table5319
- GCC_except_table556
- GCC_except_table5611
- GCC_except_table5713
- GCC_except_table5754
- GCC_except_table5790
- GCC_except_table5792
- GCC_except_table5794
- GCC_except_table5799
- GCC_except_table5808
- GCC_except_table5809
- GCC_except_table5813
- GCC_except_table583
- GCC_except_table5859
- GCC_except_table5878
- GCC_except_table5904
- GCC_except_table5925
- GCC_except_table5934
- GCC_except_table5935
- GCC_except_table5944
- GCC_except_table5948
- GCC_except_table5949
- GCC_except_table5950
- GCC_except_table5951
- GCC_except_table5952
- GCC_except_table5953
- GCC_except_table5955
- GCC_except_table5957
- GCC_except_table5958
- GCC_except_table5959
- GCC_except_table5960
- GCC_except_table5961
- GCC_except_table5962
- GCC_except_table5963
- GCC_except_table5964
- GCC_except_table5965
- GCC_except_table5966
- GCC_except_table5967
- GCC_except_table5968
- GCC_except_table5969
- GCC_except_table5974
- GCC_except_table5975
- GCC_except_table5981
- GCC_except_table5988
- GCC_except_table5989
- GCC_except_table5992
- GCC_except_table5995
- GCC_except_table6000
- GCC_except_table6006
- GCC_except_table6010
- GCC_except_table6011
- GCC_except_table6012
- GCC_except_table6013
- GCC_except_table6014
- GCC_except_table6016
- GCC_except_table6017
- GCC_except_table6019
- GCC_except_table6021
- GCC_except_table6024
- GCC_except_table6025
- GCC_except_table6026
- GCC_except_table6027
- GCC_except_table6028
- GCC_except_table6030
- GCC_except_table6032
- GCC_except_table6033
- GCC_except_table6035
- GCC_except_table6036
- GCC_except_table607
- GCC_except_table6144
- GCC_except_table6148
- GCC_except_table615
- GCC_except_table6208
- GCC_except_table6240
- GCC_except_table6241
- GCC_except_table6278
- GCC_except_table6284
- GCC_except_table6292
- GCC_except_table6313
- GCC_except_table6393
- GCC_except_table6405
- GCC_except_table6408
- GCC_except_table6413
- GCC_except_table6429
- GCC_except_table6447
- GCC_except_table6450
- GCC_except_table6451
- GCC_except_table6455
- GCC_except_table6456
- GCC_except_table6559
- GCC_except_table6568
- GCC_except_table6588
- GCC_except_table6605
- GCC_except_table6679
- GCC_except_table6745
- GCC_except_table6750
- GCC_except_table6753
- GCC_except_table6776
- GCC_except_table6820
- GCC_except_table6963
- GCC_except_table7038
- GCC_except_table7053
- GCC_except_table7054
- GCC_except_table7055
- GCC_except_table7068
- GCC_except_table7069
- GCC_except_table7070
- GCC_except_table7071
- GCC_except_table7086
- GCC_except_table7087
- GCC_except_table7101
- GCC_except_table7102
- GCC_except_table7107
- GCC_except_table7147
- GCC_except_table7220
- GCC_except_table7221
- GCC_except_table7225
- GCC_except_table7227
- GCC_except_table7231
- GCC_except_table7233
- GCC_except_table7235
- GCC_except_table7236
- GCC_except_table7240
- GCC_except_table7244
- GCC_except_table7245
- GCC_except_table7246
- GCC_except_table7248
- GCC_except_table7250
- GCC_except_table7251
- GCC_except_table7253
- GCC_except_table7254
- GCC_except_table7324
- GCC_except_table7359
- GCC_except_table7396
- GCC_except_table7397
- GCC_except_table7447
- GCC_except_table8140
- GCC_except_table8143
- GCC_except_table8209
- GCC_except_table8348
- GCC_except_table8351
- GCC_except_table8356
- GCC_except_table8359
- GCC_except_table8361
- GCC_except_table8366
- GCC_except_table8380
- GCC_except_table8382
- GCC_except_table8383
- GCC_except_table8388
- GCC_except_table8389
- GCC_except_table8409
- GCC_except_table8416
- GCC_except_table8417
- GCC_except_table8418
- GCC_except_table8419
- GCC_except_table8432
- GCC_except_table8620
- GCC_except_table8667
- GCC_except_table9104
- GCC_except_table9282
- GCC_except_table9476
- GCC_except_table9491
- GCC_except_table95
- GCC_except_table9528
- GCC_except_table9535
- GCC_except_table9573
- GCC_except_table9574
- GCC_except_table9575
- GCC_except_table9576
- GCC_except_table9581
- GCC_except_table9587
- GCC_except_table9588
- GCC_except_table9595
- GCC_except_table9598
- GCC_except_table9605
- GCC_except_table9607
- GCC_except_table9608
- GCC_except_table9610
- GCC_except_table9611
- GCC_except_table9612
- GCC_except_table9613
- GCC_except_table9618
- GCC_except_table9621
- GCC_except_table9622
- GCC_except_table9623
- GCC_except_table9627
- GCC_except_table9628
- GCC_except_table9630
- GCC_except_table9632
- GCC_except_table9634
- GCC_except_table9636
- GCC_except_table9642
- GCC_except_table9645
- GCC_except_table9649
- GCC_except_table9650
- GCC_except_table9653
- GCC_except_table9654
- GCC_except_table9655
- GCC_except_table9656
- GCC_except_table9658
- GCC_except_table9659
- GCC_except_table9660
- GCC_except_table9661
- GCC_except_table9662
- GCC_except_table9663
- GCC_except_table9664
- GCC_except_table9665
- GCC_except_table9666
- GCC_except_table9667
- GCC_except_table9668
- GCC_except_table9669
- GCC_except_table9670
- GCC_except_table9671
- GCC_except_table9672
- GCC_except_table9673
- GCC_except_table9674
- GCC_except_table9675
- GCC_except_table9732
- GCC_except_table9739
- GCC_except_table9817
- GCC_except_table9865
- GCC_except_table9889
- GCC_except_table9890
- GCC_except_table9894
- GCC_except_table9895
- GCC_except_table9896
- GCC_except_table9897
- GCC_except_table9905
- GCC_except_table9914
- GCC_except_table9924
- GCC_except_table9930
- GCC_except_table9931
- GCC_except_table9932
- GCC_except_table9935
- GCC_except_table9937
- GCC_except_table9940
- GCC_except_table9941
- GCC_except_table9942
- _NUAssetCapabilityAudio
- _NUAssetCapabilityHDR
- _NUAssetCapabilityHDRGainMap
- _NUAssetCapabilityRawDecode
- _NUAssetCapabilityRawDecode_v6
- _NUAssetCapabilityRawDecode_v7
- _NUAssetCapabilityRawDecode_v8
- _NUAssetCapabilityRawDecode_v9
- _NUChannelControlTypeDescription
- _OBJC_CLASS_$_NSOrderedSet
- _OBJC_CLASS_$_NUChannelNullFormat
- _OBJC_CLASS_$_NUMediaGeometryDescriptor
- _OBJC_IVAR_$_NUChannelControlFormat._controlType
- _OBJC_IVAR_$_NUChannelControlFormat._dataModel
- _OBJC_IVAR_$_NUOptionalDescriptor._descriptorDefault
- _OBJC_IVAR_$__NUPipeline._identifier
- _OBJC_METACLASS_$_NUChannelNullFormat
- _OBJC_METACLASS_$_NUMediaGeometryDescriptor
- __OBJC_$_CATEGORY_CIVector_$_NUDigest
- __OBJC_$_CATEGORY_INSTANCE_METHODS_CIVector_$_NUDigest
- __OBJC_$_CATEGORY_INSTANCE_METHODS_NSNull_$_NUDigest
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
- __OBJC_$_CLASS_METHODS_NUChannelFormat
- __OBJC_$_CLASS_METHODS_NUMediaGeometryExpression
- __OBJC_$_CLASS_PROP_LIST_NUChannelFormat
- __OBJC_$_INSTANCE_METHODS_NSArray(NUDigest|NURenderPipelineFunction)
- __OBJC_$_INSTANCE_METHODS_NSDictionary(NUDigest|NURenderPipelineFunction)
- __OBJC_$_INSTANCE_METHODS_NSObject(NUDigest|NURenderPipelineFunction|NUControlDataRepresentable|NUUtilities)
- __OBJC_$_INSTANCE_METHODS_NSValue(NUDigest|NUGeometryExtensions|NUControlDataRepresentable)
- __OBJC_$_INSTANCE_METHODS_NUCIImageSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_$_INSTANCE_METHODS_NUChannelData(NUDigest)
- __OBJC_$_INSTANCE_METHODS_NUChannelNullFormat
- __OBJC_$_INSTANCE_METHODS_NUFileSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_$_INSTANCE_METHODS_NULivePhotoSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_$_INSTANCE_METHODS_NUMediaGeometryDescriptor
- __OBJC_$_INSTANCE_METHODS_NUMultipleSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_$_INSTANCE_METHODS_NURenderJob(RendererSupport|DebugAdditions)
- __OBJC_$_INSTANCE_METHODS_NUSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_$_INSTANCE_METHODS_NUVideoDataSourceDefinition(NodeProvider|NUAssetLoader)
- __OBJC_CLASS_PROTOCOLS_$_NSObject(NUDigest|NURenderPipelineFunction|NUControlDataRepresentable|NUUtilities)
- __OBJC_CLASS_RO_$_NUChannelNullFormat
- __OBJC_CLASS_RO_$_NUMediaGeometryDescriptor
- __OBJC_METACLASS_RO_$_NUChannelNullFormat
- __OBJC_METACLASS_RO_$_NUMediaGeometryDescriptor
- __OBJC_PROTOCOL_REFERENCE_$_NUMediaGeometry
- ___31-[_NUPipeline map:block:error:]_block_invoke
- ___32-[_NUChannelPort elementSubport]_block_invoke
- ___36-[_NUPipeline addContainerPipeline:]_block_invoke
- ___39-[_NUPipeline reduce:with:block:error:]_block_invoke
- ___44-[NUChannelContainerMediaFormat description]_block_invoke
- ___44-[_NUPipeline reduce:withInput:block:error:]_block_invoke
- ___49+[NUGlobalSettings rendererContextUseMemoryLimit]_block_invoke
- ___53+[NUPipelineProcessor processorWithIdentifier:error:]_block_invoke
- ___54-[NUChannelControlFormat setting:canAcceptDescriptor:]_block_invoke
- ___55-[_NUPipeline processContainer:forEachComponent:error:]_block_invoke
- ___63-[_NUPipeline processContainerPort:forEachComponentPort:error:]_block_invoke
- ___83-[NUPipelineProcessorCache processorForConfiguration:identifier:controlData:error:]_block_invoke
- ___90+[_NUStyleEngineMemoryResource usingSharedMemoryResourceForDevice:withDescriptor:perform:]_block_invoke
- ___block_descriptor_32_e36_24?0"NSString"8"NUChannelData"16l
- ___block_descriptor_40_e18_B16?0"NSString"8l
- ___block_descriptor_40_e8_32r_e47_v32?0"NSString"8"NUChannelMediaFormat"16^B24lr32l8
- ___block_descriptor_48_e8_32s40r_e47_v32?0"NSString"8"NUChannelMediaFormat"16^B24ls32l8r40l8
- ___block_descriptor_56_e8_32s40bs48r_e25_B24?0"_NUPipeline"8^16ls32l8s40l8r48l8
- ___block_descriptor_56_e8_32s40r48r_e5_v8?0ls32l8r40l8r48l8
- ___block_descriptor_56_e8_32s40s48bs_e25_B24?0"_NUPipeline"8^16ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s48s_e36_v32?0"NSString"8"<NUMedia>"16^B24ls32l8s40l8s48l8
- ___block_descriptor_56_ea8_32s40r_e5_v8?0lr40l8s32l8
- ___block_descriptor_56_ea8_32s40s48r_e5_v8?0ls32l8s40l8r48l8
- ___block_descriptor_64_e8_32s40s48s56r_e5_v8?0ls32l8s40l8r56l8s48l8
- ___block_descriptor_72_e8_32s40s48s56r64r_e42_v32?0"NSString"8"NUChannelFormat"16^B24lr56l8r64l8s32l8s40l8s48l8
- __os_feature_enabled_impl
- _associated conformance So20NUMediaAttachmentKeyaSHSCSQ
- _associated conformance So20NUMediaAttachmentKeyas20_SwiftNewtypeWrapperSCSY
- _associated conformance So20NUMediaAttachmentKeyas20_SwiftNewtypeWrapperSCs35_HasCustomAnyHashableRepresentation
- _swift_dynamicCastObjCProtocolUnconditional
- _symbolic _____ So20NUMediaAttachmentKeya
- _type_layout_string So12NUPixelPointa
- _type_layout_string So13NUChannelNamea
CStrings:
+ "$some"
+ "%@!"
+ "%@(%@, default:%@)"
+ "%@.image"
+ "%@.video"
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
+ "+[NUChannelControlData nullDataWithOptionalFormat:]"
+ "+[NUChannelControlData opaqueDataWithValue:identifier:]"
+ "+[NUChannelData nullDataWithOptionalFormat:]"
+ "+[NUChannelData orientation:]"
+ "+[NUChannelExpression forceUnwrap:]"
+ "+[NUOptionalDescriptor unavailableOptionalWithDescriptor:defaultValue:]"
+ "+[NUPipelineFactory buildPipelineWithBuilder:]"
+ "+[NUPipelineFactory colorVolumePipeline]"
+ "+[NUPipelineFactory computePipelineWithProcessorName:bundleIdentifier:error:]"
+ "+[NUPipelineFactory gainMapComputePipelineWithOptions:]"
+ "+[NUPipelineFactory metadataPipelineWithProcessorName:bundleIdentifier:error:]"
+ "+[NUPipelineFactory renderPipelineWithProcessorName:bundleIdentifier:error:]"
+ "+[NUPipelineProcessor processorWithName:bundleIdentifier:error:]"
+ "-[NUArrayDescriptor initWithElement:min:max:valueType:]"
+ "-[NUArrayDescriptor initWithValueType:]"
+ "-[NUAssetCapability initWithName:]"
+ "-[NUChannelContainsExpression evaluateWithLeftData:rightData:outputFormat:error:]"
+ "-[NUChannelControlData dataWithFormat:error:]"
+ "-[NUChannelControlData valueOfType:]"
+ "-[NUChannelControlFormat initWithDescriptor:valueType:]"
+ "-[NUChannelData _untypedValue]"
+ "-[NUChannelData dataWithFormat:error:]"
+ "-[NUChannelData valueOfType:]"
+ "-[NUChannelFormat canAcceptOptionalDataWithFormat:]"
+ "-[NUChannelMediaData dataWithFormat:error:]"
+ "-[NUChannelOptionalFormat canAcceptDataWithFormat:]"
+ "-[NUChannelOptionalFormat initWithWrappedFormat:]"
+ "-[NUChannelOptionalFormat init]"
+ "-[NUChannelStaticExpression nu_checkDigestibility:]"
+ "-[NUChannelStaticExpression nu_updateDigest:]"
+ "-[NUChannelUnwrappedFormat canAcceptDataWithFormat:]"
+ "-[NUChannelUnwrappedFormat initWithOptionalFormat:]"
+ "-[NUChannelUnwrappedFormat init]"
+ "-[NUClosureExpression initWithName:format:arguments:evaluate:]"
+ "-[NUCompoundDescriptor initWithProperties:identifier:valueType:buildable:]"
+ "-[NUCompoundDescriptor initWithValueType:]"
+ "-[NUCompoundDescriptor subdescriptorForKey:]"
+ "-[NUCompoundDescriptor validate:error:]"
+ "-[NUControlDescriptor canAcceptDataWithDescriptor:]"
+ "-[NUControlDescriptor descriptorWithValueType:]"
+ "-[NUControlDescriptor validate:error:]"
+ "-[NUEnumDescriptor initWithEnumValueType:values:identifier:valueType:]"
+ "-[NUEnumDescriptor initWithValueType:]"
+ "-[NUFixedRegionPolicy initWithRegion:scale:]"
+ "-[NULivePhotoExportFormat init]"
+ "-[NULivePhotoExportJob initWithExportRequest:]"
+ "-[NULivePhotoExportJob initWithRequest:]"
+ "-[NULivePhotoExportRequest initWithComposition:]"
+ "-[NULivePhotoExportRequest initWithComposition:destinationURL:]"
+ "-[NULivePhotoExportRequest initWithMedia:destinationURL:]"
+ "-[NULivePhotoExportRequest initWithMedia:destinationURL:videoComplementURL:]"
+ "-[NULivePhotoExportRequest initWithRequest:]"
+ "-[NUNumberDescriptor initWithNumberType:min:max:precision:valueType:]"
+ "-[NUNumberDescriptor initWithValueType:]"
+ "-[NUNumberDescriptor isValue:equalToValue:]"
+ "-[NUOpaqueDescriptor initWithIdentifier:valueType:]"
+ "-[NUOpaqueDescriptor initWithValueType:]"
+ "-[NUOpaqueDescriptor validate:error:]"
+ "-[NUOptionalDescriptor canAcceptDataWithDescriptor:]"
+ "-[NUOptionalDescriptor initWithDescriptor:availability:validatedDefaultValue:]"
+ "-[NUOptionalDescriptor initWithValueType:]"
+ "-[NUPipelineProcessorCache processorForConfiguration:processor:controlData:error:]"
+ "-[NURenderJob(Media) alternateMediaForMedia:targetHeadroom:error:]"
+ "-[NURenderJob(Media) hdrMediaFromBaseMedia:gainMap:targetHeadroom:error:]"
+ "-[NURenderJob(Media) mixMedia:alternate:targetHeadroom:error:]"
+ "-[NURenderJob(Media) toneMapHDRMedia:targetHeadroom:error:]"
+ "-[NURenderSession waitForTermination]_block_invoke"
+ "-[NUStyleTransferPipeline initWithName:opaque:]"
+ "-[NUUnknownChannelFormat canSpecializeFormat:]"
+ "-[NUUnknownChannelFormat specializedWithFormat:]"
+ "-[NUVectorDescriptor initWithElement:size:valueType:]"
+ "-[NUVectorDescriptor initWithValueType:]"
+ "-[_NUAssetPipeline initWithAsset:name:]"
+ "-[_NUAssetPipeline initWithName:opaque:]"
+ "-[_NUAssetPipeline primaryMediaWithOriginalStyle:deltaMedia:metadataMedia:revertToOriginalStyle:error:]"
+ "-[_NUCachePipeline initWithName:opaque:]"
+ "-[_NUCachedComputedMedia mediaWithFormat:error:]"
+ "-[_NUCachedMedia initWithBaseMedia:cacheNode:format:]"
+ "-[_NUChannelPort _elementSubportWithChannel:]"
+ "-[_NUCompositeMedia mediaWithFormat:error:]"
+ "-[_NUComputedMedia mediaWithFormat:error:]"
+ "-[_NUConstantPipeline initWithName:opaque:]"
+ "-[_NUContainerPipeline _addInputChannel:]"
+ "-[_NUContainerPipeline _addOutputChannel:]"
+ "-[_NUContainerPipeline initWithContainerFormat:componentFormat:]"
+ "-[_NUContainerPipeline initWithName:opaque:]"
+ "-[_NUCropPipeline initWithName:opaque:]"
+ "-[_NUEDRHeadroomUpdatePipeline initWithName:opaque:]"
+ "-[_NUGroupPipeline initWithName:opaque:]"
+ "-[_NUHDRColorVolumePipeline initWithName:opaque:]"
+ "-[_NUHDRGainMapApplyPipeline initWithName:opaque:]"
+ "-[_NUHDRGainMapComputePipeline initWithName:opaque:]"
+ "-[_NUHDRToneMapApplyPipeline initWithName:opaque:]"
+ "-[_NUHDRToneMapLearnPipeline initWithName:opaque:]"
+ "-[_NUHDRToneMapPipeline initWithName:opaque:]"
+ "-[_NUKeyFramePipeline initWithName:opaque:]"
+ "-[_NUMapPipeline addElementOutputFormat:]"
+ "-[_NUMapPipeline initWithArrayFormat:]"
+ "-[_NUMapPipeline initWithName:opaque:]"
+ "-[_NUMedia colorSpace]"
+ "-[_NUOptionalSelectorPipeline initWithChannelFormat:includeFallback:]"
+ "-[_NUOptionalSelectorPipeline initWithName:opaque:]"
+ "-[_NUOrientationPipeline initWithName:opaque:]"
+ "-[_NUPipeline addContainerPipelineWithContainerFormat:componentFormat:block:]"
+ "-[_NUPipeline addPipelineWithBuilder:]"
+ "-[_NUPipeline clearInputChannel:error:]"
+ "-[_NUPipeline ifNotNil:else:]"
+ "-[_NUPipeline ifNotNil:else:error:]"
+ "-[_NUPipeline initWithName:opaque:]"
+ "-[_NUPipeline insertContainerMapAt:containerFormat:componentFormat:block:error:]"
+ "-[_NUPipeline insertContainerMapAt:input:componentFormat:block:error:]"
+ "-[_NUPipeline insertMap:at:block:error:]"
+ "-[_NUPipeline insertMapAt:input:block:error:]"
+ "-[_NUPipeline insertMapWithFormat:at:block:error:]"
+ "-[_NUPipeline insertReduce:with:at:block:error:]"
+ "-[_NUPipeline insertReduceWithArrayFormat:resultFormat:at:block:error:]"
+ "-[_NUPipeline insertSwitchAt:format:unwrappingChannels:block:error:]"
+ "-[_NUPipeline insertSwitchAt:on:with:block:error:]"
+ "-[_NUPipeline insertSwitchAt:on:with:unwrappingChannels:block:error:]"
+ "-[_NUPipeline insertSwitchAt:on:with:unwrappingPorts:block:error:]"
+ "-[_NUPipeline insertUnwrapAt:withBlock:error:]"
+ "-[_NUPipeline processContainer:componentFormat:forEachComponent:error:]"
+ "-[_NUPipeline processContainerPort:componentFormat:forEachComponentPort:error:]"
+ "-[_NUPipeline switchOn:with:unwrappingPorts:block:]"
+ "-[_NUPipeline unwrapInputs:block:]"
+ "-[_NUPipeline unwrapInputs:block:error:]"
+ "-[_NUPipeline unwrapOptional:]"
+ "-[_NUPipeline unwrapOptional:error:]"
+ "-[_NUPipeline updateInputChannels:error:]"
+ "-[_NUPipeline updateOutputChannels:error:]"
+ "-[_NUPlaybackRatePipeline initWithName:opaque:]"
+ "-[_NUProcessorPipeline initWithName:opaque:]"
+ "-[_NURawAssetPipeline initWithAsset:name:]"
+ "-[_NURawAssetPipeline initWithAsset:version:name:]"
+ "-[_NUReducePipeline initWithArrayFormat:resultFormat:]"
+ "-[_NUReducePipeline initWithName:opaque:]"
+ "-[_NURenderMedia mediaWithFormat:error:]"
+ "-[_NURenderNodePipeline initWithName:opaque:]"
+ "-[_NURenderNodePipeline initWithRenderNodeClass:baseSettings:name:]"
+ "-[_NUSelectorPipeline initWithName:opaque:]"
+ "-[_NUStraightenPipeline initWithName:opaque:]"
+ "-[_NUSwitchPipeline _addOptionalInputChannel:]"
+ "-[_NUSwitchPipeline _evaluateOutputPort:context:error:]"
+ "-[_NUSwitchPipeline initWithName:opaque:]"
+ "-[_NUTagPipeline initWithName:opaque:]"
+ "-[_NUTrimPipeline initWithName:opaque:]"
+ "-[_NUUnwrapPipeline _evaluateOutputPort:context:error:]"
+ "-[_NUUnwrapPipeline initWithName:opaque:]"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/Photos/workspaces/neutrino/Core/LivePhoto/NULivePhotoExportJob.m"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/Photos/workspaces/neutrino/Core/LivePhoto/NULivePhotoExportRequest.m"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/Photos/workspaces/neutrino/Core/Render/NURenderJob+Media.m"
+ "8"
+ "<%@: %p identifier: %@ properties: %@>"
+ "<%@: %p identifier: %@ type: %@ values: %@>"
+ "<%@:%p descriptor:%@>"
+ "<%@:%p optional:%@>"
+ "<%@:%p unwrapped:%@>"
+ "@\"NSDictionary\"32@?0@\"<NUMutablePipeline>\"8@\"NSDictionary\"16^@24"
+ "@\"NUChannelPortRef\"32@?0@\"_NUContainerPipeline\"8@\"NUChannelPortRef\"16^@24"
+ "@\"NUChannelPortRef\"40@?0@\"<NUMutablePipeline>\"8@\"NUChannelPortRef\"16@\"NSArray\"24^@32"
+ "@\"_NUChannelPort\"16@?0@\"NUChannel\"8"
+ "A descriptor is required"
+ "AVCameraCalibrationData"
+ "AVMetadataItems"
+ "Abstract descriptor"
+ "Array elements cannot be compared with right data"
+ "Auxiliary image option missing ChannelName or AuxiliaryType"
+ "AuxiliaryMetadata"
+ "B32@?0@\"NURenderJob\"8Q16^B24"
+ "CGColorSpace"
+ "CGImageMetadata"
+ "CGImageProperties"
+ "CGImagePropertyOrientation"
+ "CLAP %@ should be contained in scaled extent size %@"
+ "CVPixelFormatType"
+ "CancellationCheck"
+ "Cannot add an element input channel"
+ "Cannot add an element output channel"
+ "Cannot add input channels to a container pipeline"
+ "Cannot add output channels to a container pipeline"
+ "Cannot convert control data"
+ "Cannot read %{public}@ as %{public}@: %{public}@"
+ "Cannot read %{public}@ as an opaque value: %{public}@"
+ "Cannot read %{public}@ as an opaque value: its descriptor describes %{public}@"
+ "Cannot unwrap a channel named after the switch's own"
+ "Control data is not digestible"
+ "Converted %@ is not a %@"
+ "Converted value is not an instance of the specified value type"
+ "Crop rect should be known at evaluation time"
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
+ "Failed to add ifNotNil/else pipeline: %@"
+ "Failed to add switch input"
+ "Failed to add switch output"
+ "Failed to add switch unwrapped input"
+ "Failed to add unwrap input"
+ "Failed to add unwrap pipeline: %@"
+ "Failed to add unwrapOptional pipeline: %@"
+ "Failed to build colorVolumePipeline: %@"
+ "Failed to build gainMapComputePipeline: %@"
+ "Failed to build pipeline"
+ "Failed to build unwrap pipeline"
+ "Failed to connect container pipeline contents"
+ "Failed to connect optional selector pipeline"
+ "Failed to connect unwrap input"
+ "Failed to convert array element"
+ "Failed to convert compound property"
+ "Failed to convert control data"
+ "Failed to convert property value"
+ "Failed to copy the processor instance"
+ "Failed to evaluate fallback input"
+ "Failed to evaluate optional input"
+ "Failed to format media component"
+ "Failed to format output data"
+ "Failed to get value for key"
+ "Failed to insert map pipeline"
+ "Failed to insert reduce pipeline"
+ "Failed to insert switch pipeline"
+ "Failed to insert unwrap pipeline"
+ "Failed to look up metadata processor by name"
+ "Failed to look up processor by name"
+ "Failed to read array element"
+ "Failed to read compound property"
+ "Failed to render auxiliary image"
+ "Failed to resolve port to unwrap"
+ "Failed to resolve unwrap input"
+ "Failed to revert asset style, using the plain asset media: %{public}@"
+ "Failed to unwrap optional input"
+ "Fallback input is null"
+ "Gain-map generation requested but source has no HDR alternate; exporting without gain map"
+ "Generic"
+ "HDR colorspace (%{public}@) is incompatible with format (%{public}@)"
+ "ImageMetadata"
+ "Incompatible computed media format"
+ "Incompatible enum value type"
+ "Incompatible left input format, expected an array"
+ "Input array is optional"
+ "Invalid colorSpace data: %@"
+ "Invalid compound value"
+ "Invalid default value: %@, error: %@"
+ "Invalid processor result"
+ "Invalid value (unavailable)"
+ "LivePhotoExportJob: emitting dependents pairingIdentifier=%{public}@"
+ "MediaGeometry"
+ "Missing data for input channel: %@"
+ "Missing gainMap input"
+ "Missing required auxiliary image"
+ "Missing required value"
+ "Missing switch input port"
+ "Missing unwrap input port"
+ "Missing unwrapped input port"
+ "Missing value for key"
+ "NUAuxiliaryMetadata<"
+ "NUHistogramCalculator"
+ "NUImageMetadata<"
+ "NULivePhotoExportJob.dependents"
+ "NULivePhotoExportRequest requires a videoComplementURL for the current format"
+ "NUVideoMetadata<"
+ "NU_STANDARD_PREVIEW_SIZE"
+ "No spatial audio track"
+ "Not an array format"
+ "Not an image media"
+ "Optional primary component"
+ "Output channel cannot be optional"
+ "Port is not optional"
+ "RGBGainMap"
+ "Session is not terminating"
+ "Session was terminated"
+ "Static expressions are not digestible"
+ "String"
+ "Target format cannot accept a null described by the source format"
+ "Transform"
+ "Unexpected custom compositor %{public}@, leaving the composition request depth alone"
+ "Unexpectedly found nil while unwrapping an optional value"
+ "Unwrap has no input to unwrap"
+ "Unwrap input is not optional"
+ "Unwrapped data is nil"
+ "Value is not a collection"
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
+ "Warning: output track ID has changed (%i -> %i) for source track %@"
+ "XDR colorspace (%{public}@) is incompatible with format (%{public}@)"
+ "YCC8f420"
+ "YCC8v420"
+ "[channel.name isEqualToString:NUChannelNameOutput]"
+ "`"
+ "add<%@,%@>"
+ "alternate != nil"
+ "array<%@>"
+ "arrayFormat != nil"
+ "arrayFormat.isArray"
+ "arrayFormat.isOptional == NO"
+ "array[%@..%@]<%@>"
+ "array[%@..]<%@>"
+ "array[%@]<%@>"
+ "array[..%@]<%@>"
+ "auxiliaryType"
+ "availableVersions"
+ "channelName"
+ "closure"
+ "closure<%@,%@>"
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
+ "elementFormat != nil"
+ "enabled"
+ "enum:%@(%@)"
+ "evaluate != nil"
+ "expressionFormat"
+ "failed to allocate pixel buffer"
+ "fallback"
+ "fallback != nil"
+ "forceDraftMode"
+ "forceUnwrap<%@>"
+ "format.descriptor.controlType == NUControlTypeOptional"
+ "format.isOptional"
+ "gainMapMedia != nil"
+ "hdrMedia != nil"
+ "headroom > 0.f"
+ "headroom >= 1.0f"
+ "initialInput != nil"
+ "integer"
+ "media!"
+ "meteorPlusCompatible"
+ "newChannels != nil"
+ "nilCoalesce<%@,%@>"
+ "number:%@"
+ "number:%@[%@..%@]"
+ "number:%@[%@..]"
+ "number:%@[..%@]"
+ "opaque(%@)"
+ "optionalExpression != nil"
+ "optionalFormat != nil"
+ "optionalFormat.isOptional"
+ "optionalInput != nil"
+ "optionalInputs != nil"
+ "optionalSelector"
+ "otherValue != nil"
+ "otherwise"
+ "ports != nil"
+ "precision == nil || numberType == NUNumberTypeReal"
+ "primary != nil"
+ "property"
+ "rawDecodeDraftMode"
+ "result"
+ "resultData"
+ "resultFormat != nil"
+ "s!"
+ "s?"
+ "sourceFormat"
+ "string"
+ "styleTransfer"
+ "targetFormat"
+ "targetHeadroom > 0.f"
+ "u"
+ "unavailable"
+ "unwrap"
+ "unwrapped"
+ "unwrapped%lu"
+ "useMeteorPlus"
+ "v32@?0@\"NUChannel\"8Q16^B24"
+ "value!"
+ "valueType != Nil"
+ "vector%lu[%@]"
+ "videoComplementURL != nil"
- "%@[%@]"
- ")<"
- "+[NUChannel controlChannelWithSchema:]"
- "+[NUChannel controlChannelWithSchema:name:]"
- "+[NUChannel controlChannelWithSetting:name:]"
- "+[NUChannelControlData controlDataWithAdjustment:]"
- "+[NUChannelControlData controlDataWithComposition:]"
- "+[NUChannelControlData controlDataWithSetting:value:]"
- "+[NUChannelControlData controlDataWithSource:]"
- "+[NUPipelineFactory computePipelineWithProcessorIdentifier:error:]"
- "+[NUPipelineFactory metadataPipelineWithProcessorIdentifier:error:]"
- "+[NUPipelineFactory renderPipelineWithProcessorIdentifier:error:]"
- "+[NUPipelineProcessor processorWithIdentifier:error:]"
- "-[NUArrayDescriptor initWithElement:min:max:]"
- "-[NUChannelControlData initWithData:schema:]"
- "-[NUChannelControlData initWithSetting:value:]"
- "-[NUChannelControlFormat initWithControlType:dataModel:valueType:]"
- "-[NUChannelData value]"
- "-[NUChannelNullData initWithFormat:]"
- "-[NUCompoundDescriptor descriptorForKey:]"
- "-[NUCompoundDescriptor initWithProperties:]"
- "-[NUControlDescriptor initWithAttributes:]"
- "-[NUEnumDescriptor initWithValues:]"
- "-[NUFixedRegionPolicy initWithRegion:]"
- "-[NUMediaGeometryDescriptor initWithProperties:]"
- "-[NUMediaGeometryDescriptor valueForKey:data:]"
- "-[NUNumberDescriptor initWithNumberType:min:max:]"
- "-[NUOpaqueDescriptor initWithIdentifier:]"
- "-[NUPipelineProcessorCache processorForConfiguration:identifier:controlData:error:]"
- "-[NURenderJob(RendererSupport) renderImage:into:colorSpace:roi:alpha:error:]_block_invoke"
- "-[NUStyleTransferPipeline initWithIdentifier:]"
- "-[NUVectorDescriptor initWithElement:size:]"
- "-[_NUAssetPipeline initWithAsset:identifier:]"
- "-[_NUAssetPipeline initWithIdentifier:]"
- "-[_NUCachePipeline initWithIdentifier:]"
- "-[_NUChannelPort specializeWithInputFormat:]"
- "-[_NUChannelPort specializeWithOutputFormat:]"
- "-[_NUConstantPipeline initWithIdentifier:]"
- "-[_NUContainerPipeline initWithIdentifier:]"
- "-[_NUCropPipeline initWithIdentifier:]"
- "-[_NUEDRHeadroomUpdatePipeline initWithIdentifier:]"
- "-[_NUGroupPipeline initWithIdentifier:]"
- "-[_NUHDRColorVolumePipeline initWithIdentifier:]"
- "-[_NUHDRGainMapApplyPipeline initWithIdentifier:]"
- "-[_NUHDRGainMapComputePipeline initWithIdentifier:]"
- "-[_NUHDRToneMapApplyPipeline initWithIdentifier:]"
- "-[_NUHDRToneMapLearnPipeline initWithIdentifier:]"
- "-[_NUHDRToneMapPipeline initWithIdentifier:]"
- "-[_NUKeyFramePipeline initWithIdentifier:]"
- "-[_NUMapPipeline initWithIdentifier:]"
- "-[_NUOrientationPipeline initWithIdentifier:]"
- "-[_NUPipeline addContainerPipeline:]"
- "-[_NUPipeline addContainerPipeline:error:]"
- "-[_NUPipeline initWithIdentifier:]"
- "-[_NUPipeline map:block:error:]"
- "-[_NUPipeline processContainer:forEachComponent:error:]"
- "-[_NUPipeline processContainerPort:forEachComponentPort:error:]"
- "-[_NUPipeline reduce:with:block:error:]"
- "-[_NUPlaybackRatePipeline initWithIdentifier:]"
- "-[_NUProcessorPipeline initWithIdentifier:]"
- "-[_NURawAssetPipeline initWithAsset:identifier:]"
- "-[_NURawAssetPipeline initWithAsset:version:identifier:]"
- "-[_NUReducePipeline initWithIdentifier:]"
- "-[_NURenderNodePipeline initWithIdentifier:]"
- "-[_NURenderNodePipeline initWithRenderNodeClass:baseSettings:identifier:]"
- "-[_NUSelectorPipeline initWithIdentifier:]"
- "-[_NUStraightenPipeline initWithIdentifier:]"
- "-[_NUStyleRevertPipeline primaryMediaWithOriginalStyle:deltaMedia:metadataMedia:revertToOriginalStyle:error:]"
- "-[_NUSwitchPipeline initWithIdentifier:]"
- "-[_NUTagPipeline initWithIdentifier:]"
- "-[_NUTrimPipeline initWithIdentifier:]"
- "<%@: %p properties: %@>"
- "<%@:%p type:%@ model:%@>"
- "??"
- "Cannot expose computed media as control data"
- "Cardinality mismatch"
- "Data format is not compatible"
- "Duplicate input name"
- "Either a descriptor or a setting is required"
- "Failed to add RAW output channels"
- "Failed to connect RAW output channel"
- "Failed to create the processor instance"
- "Failed to look up metadata processor by identifier"
- "Failed to look up processor by identifier"
- "Failed to read intensity channel data"
- "Failed to reduce"
- "Failed to revert asset style"
- "HDR colorspace (%@) is incompatible with format (%@)"
- "Incompatible output format"
- "Initial value should not be an array"
- "Invalid control format"
- "Invalid object"
- "Invalid value is not of type string"
- "Missing crop rect input"
- "Missing end data"
- "Missing input (initial value) channel for output channel"
- "Missing start data"
- "Mixed control formats"
- "Multiple inputs matching output component"
- "NUChannelData("
- "Nothing to map"
- "Nothing to reduce"
- "Object is not of a supported rect type"
- "Photos"
- "PhotosPipeline"
- "RGB"
- "ResumableVideoExport"
- "StyleTransfer"
- "Unsupported RAW decoder version: %{public}@, ignored."
- "Unsupported media geometry key: '%@'"
- "Unsupported subchannel format %@:%@"
- "XDR colorspace (%@) is incompatible with format (%@)"
- "add(%@,%@>"
- "channel"
- "cleanApertureRect"
- "com.apple.coreimage"
- "com.apple.neutrino"
- "com.apple.neutrino.main"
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
- "failed to allocate buffer for depth"
- "inputFactor"
- "inputFormat != nil"
- "numberType != NUNumberTypeUnknown"
- "object"
- "outputFormat != nil"
- "rawDecode_v6"
- "rawDecode_v7"
- "rawDecode_v8"
- "rawDecode_v9"
- "scheduler '%{public}@' coalescing job #%llu (stage: WaitDependencies, older of two)"
- "schema"
- "schema:%@"
- "session '%{public}@' terminated"
- "setting != nil"
- "setting:%@"
- "useCleanRect"
- "v32@?0@\"NSString\"8@\"NUChannelMediaFormat\"16^B24"
```
