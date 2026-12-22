## AGXMetalG17P

> `/System/Library/Extensions/AGXMetalG17P.bundle/AGXMetalG17P`

```diff

-360.34.5.1.0
-  __TEXT.__text: 0x8e8020
+364.3.0.0.0
+  __TEXT.__text: 0x8e8158
   __TEXT.__objc_methlist: 0xb55c
   __TEXT.__const: 0x2160d0
-  __TEXT.__gcc_except_tab: 0x13adc
-  __TEXT.__cstring: 0xd35e
+  __TEXT.__gcc_except_tab: 0x13ad8
+  __TEXT.__cstring: 0xd394
   __TEXT.__oslogstring: 0x28a2
   __TEXT.__unwind_info: 0x7868
   __TEXT.__eh_frame: 0x20c

   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x4a78
+  __DATA_CONST.__const: 0x4a90
   __DATA_CONST.__objc_classlist: 0x270
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x278

   __DATA_CONST.__objc_arraydata: 0x58
   __DATA_CONST.__got: 0x740
   __AUTH_CONST.__const: 0x81a8
-  __AUTH_CONST.__cfstring: 0x4b00
-  __AUTH_CONST.__objc_const: 0xf6c8
+  __AUTH_CONST.__cfstring: 0x4b60
+  __AUTH_CONST.__objc_const: 0xf6e8
   __AUTH_CONST.__weak_auth_got: 0x38
   __AUTH_CONST.__objc_intobj: 0x78
   __AUTH_CONST.__objc_dictobj: 0x50

   __AUTH_CONST.__auth_got: 0xaf8
   __AUTH.__objc_data: 0x1860
   __AUTH.__data: 0x28
-  __DATA.__objc_ivar: 0x3c0
+  __DATA.__objc_ivar: 0x3c4
   __DATA.__data: 0x20a8
   __DATA.__bss: 0x3f88
   __DATA.__common: 0x1a0

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 94F326E4-399E-3045-B85A-B87EE42FD4FD
+  UUID: BBBEFFED-F95F-30B8-8400-B13AB5B18F10
   Functions: 8950
-  Symbols:   14655
-  CStrings:  1925
+  Symbols:   14656
+  CStrings:  1928
 
Symbols:
+ _OBJC_IVAR_$_AGXG17FamilyCommandQueue_mtlnext._telemetryInternalClientMask
Functions:
~ ____ZN3AGX6DeviceINS_6HAL2008EncodersENS1_7ClassesENS1_10ObjClassesEE13setupDeferredEP18AGXG17FamilyDevice_block_invoke : 224 -> 228
~ __ZN3AGX22FragmentProgramVariantINS_6HAL2008EncodersENS1_7ClassesEEC2ERK28FragmentProgramVariantParamsIS2_S3_E : 16124 -> 16112
~ __ZN3AGX14ProgramVariantINS_6HAL2008EncodersENS1_7ClassesENS1_29UserVertexArgumentTableLayoutELb1ELb1ENS_31CombinedUserDriverArgumentTableIS3_NS_25VertexDriverArgumentTableIS3_EEEEEC2ERNS1_6DeviceERK20AGCDeserializedReplyRKNSt3__112basic_stringIcNSF_11char_traitsIcEENSF_9allocatorIcEEEERKNS_19ProgramBindingRemapIS2_S3_EEPKPKNS1_22IndirectArgumentLayoutEbbbb : 10236 -> 10224
~ __ZN3AGX21ComputeProgramVariantINS_6HAL2008EncodersENS1_7ClassesEEC2ERK27ComputeProgramVariantParamsIS2_S3_E : 21392 -> 21372
~ __ZN3AGX30BackgroundObjectProgramVariantINS_6HAL2008EncodersENS1_7ClassesEEC2ERNS1_6DeviceERK20AGCDeserializedReplyRKNS_19ProgramBindingRemapIS2_S3_EERKNS_26BackgroundObjectProgramKeyE : 14152 -> 14136
~ __ZN3AGX6DeviceINS_6HAL2008EncodersENS1_7ClassesENS1_10ObjClassesEE11purgeDeviceEfb : 704 -> 724
~ -[AGXG17FamilyCommandBuffer blitCommandEncoderCommon:] : 696 -> 752
~ __ZN3AGX35ClearVisibilityVertexProgramVariantINS_6HAL2008EncodersENS1_7ClassesEEC2ERNS1_6DeviceERK20AGCDeserializedReplyRKNS_19ProgramBindingRemapIS2_S3_EERKNS1_13VsStateConfigE : 14056 -> 14044
~ -[AGXG17FamilyDevice _purgeDevice] : 96 -> 100
~ ____ZN3AGX6DeviceINS_6HAL2008EncodersENS1_7ClassesENS1_10ObjClassesEE13setupDeferredEP18AGXG17FamilyDevice_block_invoke_2 : 252 -> 256
~ -[AGXG17FamilyCommandBuffer_mtlnext commitEncoder] : 256 -> 236
~ -[AGXG17FamilyCommandQueue_mtlnext initWithDevice:descriptor:isDriverInternal:] : 248 -> 328
~ -[AGXG17FamilyCommandQueue_mtlnext commit:count:] : 176 -> 252
~ -[AGXG17FamilyCommandQueue_mtlnext commit:count:options:] : 176 -> 252
~ -[AGXG17FamilyMLContext endEncoding] : 352 -> 416
~ -[AGXG17FamilyMLContext endEncodingWithSignalEvent:waitEvent:signalValue:waitValue:] : 200 -> 264
~ __ZN3AGX20ObjectProgramVariantINS_6HAL2008EncodersENS1_7ClassesEEC2ERK26ObjectProgramVariantParamsIS2_S3_E : 20776 -> 20756
~ __ZN3AGX18MeshProgramVariantINS_6HAL2008EncodersENS1_7ClassesEEC2ERK24MeshProgramVariantParamsIS2_S3_E : 23808 -> 23792
~ __ZN3AGX26BlitFragmentProgramVariantINS_6HAL2008EncodersENS1_7ClassesEEC2ERNS1_6DeviceERK20AGCDeserializedReplyRKNS_19ProgramBindingRemapIS2_S3_EERKNS_22BlitFragmentProgramKeyE : 17732 -> 17720
~ __ZN3AGX24BlitVertexProgramVariantINS_6HAL2008EncodersENS1_7ClassesEEC2ERNS1_6DeviceERK20AGCDeserializedReplyRKNS_19ProgramBindingRemapIS2_S3_EERKNS1_13VsStateConfigERKNS_20BlitVertexProgramKeyE : 14576 -> 14564
~ __ZN3AGX33BlitVertexFastClearProgramVariantINS_6HAL2008EncodersENS1_7ClassesEEC2ERNS1_6DeviceERK20AGCDeserializedReplyRKNS_19ProgramBindingRemapIS2_S3_EERKNS1_13VsStateConfigE : 14188 -> 14180
~ __ZN3AGX32TileDispatchVertexProgramVariantINS_6HAL2008EncodersENS1_7ClassesEEC2ERNS1_6DeviceERK20AGCDeserializedReplyRKNS_19ProgramBindingRemapIS2_S3_EERKNS1_13VsStateConfigE : 13608 -> 13596
~ __ZN3AGX26IntersectionProgramVariantINS_6HAL2008EncodersENS1_7ClassesEEC2ERNS1_6DeviceERK20AGCDeserializedReplyRKNS_19ProgramBindingRemapIS2_S3_EEPKPKNS1_22IndirectArgumentLayoutEbPU27objcproto16OS_dispatch_data8NSObject : 11020 -> 11008
~ __ZN3AGX14ProgramVariantINS_6HAL2008EncodersENS1_7ClassesENS1_24BlitComputeArgumentTableELb0ELb0ENS_33NoCombinedUserDriverArgumentTableEEC2ERNS1_6DeviceERK20AGCDeserializedReplyRKNSt3__112basic_stringIcNSC_11char_traitsIcEENSC_9allocatorIcEEEERKNS_19ProgramBindingRemapIS2_S3_EEPKPKNS1_22IndirectArgumentLayoutEbbbb : 12304 -> 12292
~ __ZN17ADSCommandEncoder8setBytesEPKvmm : 184 -> 156
~ __ZN17ADSCommandEncoder8setBytesEPKvmm : 156 -> 184
~ __ZN3AGX14RenderPipelineINS_6HAL20010ObjClassesENS1_7ClassesENS1_8EncodersEE18linkSpecializationEP18AGXG17FamilyDeviceb : 2580 -> 2656
~ ____ZN3AGX21UserTileShaderFactoryINS_6HAL2008EncodersENS1_7ClassesENS1_10ObjClassesEE24createTileProgramVariantEP31MTLTileRenderPipelineDescriptorP18AGXG17FamilyDevicemP25AGXG17FamilyBinaryArchivePKNS_17UserShaderFactoryIS2_S3_S4_E17ArchiveLookupInfoEP7NSArrayPNS1_11TileProgramEbPU27objcproto16MTL4CompilerTask11objc_objectU13block_pointerFvPNS1_18TileProgramVariantE13ReflectionKeyP19NSMutableDictionary16MTLCompilerErrorP8NSStringE_block_invoke : 12096 -> 12080
CStrings:
+ "MachineLearning"
+ "MachineLearningANE"
+ "MachineLearningGPU"
```
