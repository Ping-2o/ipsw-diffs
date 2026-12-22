## MOVStreamIO

> `/System/Library/PrivateFrameworks/MOVStreamIO.framework/MOVStreamIO`

```diff

-3.39.5.0.0
-  __TEXT.__text: 0x8df3c
+3.40.3.0.0
+  __TEXT.__text: 0x904a4
   __TEXT.__delay_stubs: 0x240
   __TEXT.__delay_helper: 0xa4
-  __TEXT.__objc_methlist: 0x6c08
-  __TEXT.__const: 0x3c12
-  __TEXT.__cstring: 0x8d4d
-  __TEXT.__oslogstring: 0x3cc0
-  __TEXT.__gcc_except_tab: 0xe850
+  __TEXT.__objc_methlist: 0x6c98
+  __TEXT.__const: 0x3c40
+  __TEXT.__cstring: 0x8da8
+  __TEXT.__oslogstring: 0x3cf6
+  __TEXT.__gcc_except_tab: 0xe8ec
   __TEXT.__ustring: 0x64a
-  __TEXT.__swift5_typeref: 0x127
-  __TEXT.__swift5_reflstr: 0x124
+  __TEXT.__swift5_typeref: 0x13e
+  __TEXT.__swift5_reflstr: 0x154
   __TEXT.__swift5_assocty: 0x30
   __TEXT.__constg_swiftt: 0xd0
-  __TEXT.__swift5_fieldmd: 0x1d8
+  __TEXT.__swift5_fieldmd: 0x1e4
   __TEXT.__swift5_proto: 0x30
   __TEXT.__swift5_types: 0x1c
-  __TEXT.__unwind_info: 0x32d0
-  __TEXT.__eh_frame: 0xb8
+  __TEXT.__unwind_info: 0x3330
+  __TEXT.__eh_frame: 0x168
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xb90
+  __DATA_CONST.__const: 0xba8
   __DATA_CONST.__objc_classlist: 0x3a8
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0xd8
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x33d0
+  __DATA_CONST.__objc_selrefs: 0x3430
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x200
   __DATA_CONST.__objc_arraydata: 0x338
-  __DATA_CONST.__got: 0x8a8
-  __AUTH_CONST.__const: 0x1130
-  __AUTH_CONST.__cfstring: 0x6220
-  __AUTH_CONST.__objc_const: 0xf430
+  __DATA_CONST.__got: 0x8d0
+  __AUTH_CONST.__const: 0x12c0
+  __AUTH_CONST.__cfstring: 0x6260
+  __AUTH_CONST.__objc_const: 0xf480
   __AUTH_CONST.__weak_auth_got: 0x18
-  __AUTH_CONST.__objc_intobj: 0xa68
+  __AUTH_CONST.__objc_intobj: 0xab0
   __AUTH_CONST.__objc_doubleobj: 0xa0
   __AUTH_CONST.__objc_arrayobj: 0x48
   __AUTH_CONST.__objc_dictobj: 0x78
-  __AUTH_CONST.__auth_got: 0xbd8
-  __AUTH.__objc_data: 0x90
-  __DATA.__objc_ivar: 0x674
-  __DATA.__data: 0xb6c
-  __DATA.__bss: 0x7b8
+  __AUTH_CONST.__auth_got: 0xc80
+  __DATA.__objc_ivar: 0x678
+  __DATA.__data: 0xec
+  __DATA.__bss: 0x7c0
   __DATA.__common: 0x28
-  __DATA_DIRTY.__objc_data: 0x2440
-  __DATA_DIRTY.__data: 0x50
+  __DATA_DIRTY.__objc_data: 0x24d0
+  __DATA_DIRTY.__data: 0xae8
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: D6C3CF50-FBFD-39A4-8BE4-1BDDC8D6D608
-  Functions: 2555
-  Symbols:   4751
-  CStrings:  1286
+  UUID: E2EE8528-0168-3375-BE84-B0518DFAA13B
+  Functions: 2587
+  Symbols:   4766
+  CStrings:  1289
 
Symbols:
+ +[MOVStreamIOUtility isSlimTrack:withCompressionFormat:]
+ +[MOVStreamIOUtility isSlimYZipEncodedTrack:]
+ +[MOVStreamIOUtility slimYZipEncoderConfig]
+ +[MOVStreamIOUtility(Private) mappedPlaybackPixelFormatForPixelFormat:]
+ +[MOVStreamOutputSettings slimCompressionFormatForConfiguration:]
+ -[MIOWriter finishWarning]
+ -[MIOWriter finishWithCompletionHandler:finishWarningHandler:]
+ -[MIOWriter finishWithTimeout:endTime:completionHandler:finishWarningHandler:]
+ -[MIOWriter setFinishWarning:]
+ -[MOVStreamReader grabNextMetadataForStream:timeRange:error:]
+ -[MOVStreamReader lastAVError]
+ _OBJC_IVAR_$_MIOWriter._finishWarning
+ __ZGVZ71+[MOVStreamIOUtility(Private) mappedPlaybackPixelFormatForPixelFormat:]E18formatMappingTable
+ __ZZ71+[MOVStreamIOUtility(Private) mappedPlaybackPixelFormatForPixelFormat:]E18formatMappingTable
+ ___78-[MIOWriter finishWithTimeout:endTime:completionHandler:finishWarningHandler:]_block_invoke
+ ___block_descriptor_56_e8_32s40bs48bs_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_88_e8_32bs40bs48w_e5_v8?0lw48l8s32l8s40l8
+ ___swift_memcpy33_8
+ _bzero
+ _kMIOUseSlimYZipCompression
+ _kSlim_kVTCompressionPropertyKey_Format
+ _swift_release_x21
+ _symbolic Say_____G s5UInt8V
+ _symbolic _____y_____G s11_SetStorageC s6UInt32V
+ _symbolic _____y______pG s23_ContiguousArrayStorageC s7CVarArgP
- GCC_except_table85
- __ZGVZ76+[MOVStreamIOUtility(Private) detectPixelFormatForAsset:videoTrackId:error:]E18formatMappingTable
- __ZZ76+[MOVStreamIOUtility(Private) detectPixelFormatForAsset:videoTrackId:error:]E18formatMappingTable
- ___57-[MIOWriter finishWithTimeout:endTime:completionHandler:]_block_invoke
- ___block_descriptor_56_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
- ___block_descriptor_88_e8_32s40bs48w_e5_v8?0lw48l8s40l8s32l8
- ___swift_memcpy32_8
- _kSlim_kVTCompressionPropertyKey_SlimXFormat
- _symbolic SaySJG
- _symbolic _____ySJG s23_ContiguousArrayStorageC
CStrings:
+ "3.40.3"
+ "End of metadata stream."
+ "Malformed FourCC string \"%@\"; using 0"
+ "Plain 'slim' encoding is deprecated. Use slimX (kMIOUseSlimXCompression) or another encoder instead."
+ "UseSlimYZipCompression"
- "3.39.5"
- "Error on saving session start time: %{public}@"
```
