## ImageIO

> `/System/Library/Frameworks/ImageIO.framework/ImageIO`

```diff

-2851.0.0.0.0
-  __TEXT.__text: 0x5035b4
-  __TEXT.__objc_methlist: 0xd58
-  __TEXT.__const: 0x49ed0
-  __TEXT.__gcc_except_tab: 0x229c0
-  __TEXT.__cstring: 0xa6a6d
+2851.2.5.0.0
+  __TEXT.__text: 0x50aca0
+  __TEXT.__objc_methlist: 0xd68
+  __TEXT.__const: 0x4a070
+  __TEXT.__gcc_except_tab: 0x22ca8
+  __TEXT.__cstring: 0xa7bbd
   __TEXT.__oslogstring: 0x17
   __TEXT.__constg_swiftt: 0x26a4
   __TEXT.__swift5_typeref: 0x3d88

   __TEXT.__swift_as_cont: 0x10
   __TEXT.__swift5_mpenum: 0x8
   __TEXT.__ustring: 0x30
-  __TEXT.__unwind_info: 0x13890
-  __TEXT.__eh_frame: 0x921c
+  __TEXT.__unwind_info: 0x139c0
+  __TEXT.__eh_frame: 0x925c
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x4b818
+  __DATA_CONST.__const: 0x4b898
   __DATA_CONST.__objc_classlist: 0x60
   __DATA_CONST.__objc_protolist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8

   __DATA_CONST.__objc_selrefs: 0xb48
   __DATA_CONST.__objc_superrefs: 0x40
   __DATA_CONST.__objc_arraydata: 0x470
-  __DATA_CONST.__got: 0xaa8
-  __AUTH_CONST.__const: 0x4f290
-  __AUTH_CONST.__cfstring: 0x36000
+  __DATA_CONST.__got: 0xb18
+  __AUTH_CONST.__const: 0x4f498
+  __AUTH_CONST.__cfstring: 0x36120
   __AUTH_CONST.__objc_const: 0x11d0
   __AUTH_CONST.__weak_auth_got: 0x30
   __AUTH_CONST.__objc_doubleobj: 0x20
   __AUTH_CONST.__objc_intobj: 0x6d8
   __AUTH_CONST.__objc_floatobj: 0x10
   __AUTH_CONST.__objc_dictobj: 0x78
-  __AUTH_CONST.__auth_got: 0x2f78
+  __AUTH_CONST.__auth_got: 0x2fe0
   __AUTH.__objc_data: 0x370
-  __AUTH.__data: 0x15d8
+  __AUTH.__data: 0x15c8
   __AUTH.__thread_vars: 0x18
   __AUTH.__thread_bss: 0x1
   __DATA.__objc_ivar: 0xa4
-  __DATA.__data: 0x65f0
-  __DATA.__bss: 0x30e40
-  __DATA.__common: 0x2270
-  __DATA_DIRTY.__data: 0x3b0
+  __DATA.__data: 0x6790
+  __DATA.__bss: 0x30a50
+  __DATA.__common: 0x2268
+  __DATA_DIRTY.__data: 0x3c0
   __DATA_DIRTY.__crash_info: 0x148
-  __DATA_DIRTY.__bss: 0xbe8
-  __DATA_DIRTY.__common: 0xff0
+  __DATA_DIRTY.__bss: 0x1058
+  __DATA_DIRTY.__common: 0xff8
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/ColorSync.framework/ColorSync
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/Frameworks/IOSurface.framework/IOSurface
   - /System/Library/Frameworks/Metal.framework/Metal
   - /System/Library/Frameworks/Security.framework/Security
+  - /System/Library/PrivateFrameworks/ASRKit.framework/ASRKit
   - /System/Library/PrivateFrameworks/AppleJPEG.framework/AppleJPEG
   - /System/Library/PrivateFrameworks/CollectionsInternal.framework/CollectionsInternal
   - /System/Library/PrivateFrameworks/CoreAnalytics.framework/CoreAnalytics

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswift_StringProcessing.dylib
-  Functions: 23179
-  Symbols:   24417
-  CStrings:  18247
+  Functions: 23269
+  Symbols:   24528
+  CStrings:  18358
 
Symbols:
+ -[IIO_CXMLParser dealloc]
+ GCC_except_table179
+ GCC_except_table217
+ _CGColorSpaceContainsISO5Metadata
+ _CGColorSpaceCreateWithCopyOfDataAndMetadata
+ _CGImageCopyColorSyncISO5Metadata
+ _CGImageGetContentAverageLightLevelNits
+ _ColorSyncProfileCopyISO5Metadata
+ _ColorSyncProfileCreateCopyWithISO5Metadata
+ _ColorSyncProfileGetContentHeadroom
+ _ColorSyncProfileGetISO5AverageLightLevel
+ _IIOImageIsHDR
+ _IIO_ColorSpaceCreateWithICCDataAndISO5Metadata
+ _IIO_CreateColorSpaceCopyWithColorSyncISO5Metadata
+ _IIO_CreateISO5MetadataInfo
+ _IIO_CreateImageCopyWithColorSyncISO5Metadata
+ _IIO_CreateMergedISO5Metadata
+ _IIO_FloatsMatch
+ _IIO_GetCLLFromISO5Dict
+ _IIO_GetClientAuditToken
+ _IIO_GetMDCVLuminanceFromISO5Dict
+ __Z18IIOAsrAllowsParserPKc
+ __Z21CreateReader_DDS_ASTCv
+ __Z22CreateReader_RawCameraP13IIODictionary
+ __ZL17gClientAuditToken
+ __ZL18IIO_GetFloatForKeyPK14__CFDictionaryPK10__CFString
+ __ZL19DDSDXGIFormatIsASTCj
+ __ZL20gHasClientAuditToken
+ __ZL21IIO_ApplyCheckNonZeroPKvS0_Pv
+ __ZL21gClientAuditTokenLock
+ __ZL21sourceAuxGainMapTypesP14IIOImageSourcemPbS1_
+ __ZL24IIO_CreateNeutralISO5KeyPK10__CFString
+ __ZL25IIO_ApplyNeutralISO5EntryPKvS0_Pv
+ __ZL26IIO_ISO5CategoryDictsMatchPK14__CFDictionaryS1_PKPK10__CFStringj
+ __ZL29HEIFCopyColorSyncISO5MetadataP7CGImage
+ __ZL29IIO_ApplyNeutralISO5KeyRenamePKvS0_Pv
+ __ZL31dds_dx9_packed_format_for_masksjjjjj
+ __ZN10IIO_Reader14isAllowedByAsrEv
+ __ZN10IIO_Reader19updateImageAVLLNitsEP7CGImageP19IIOImageReadSessionP12CGColorSpace20CGImageComponentTypej
+ __ZN10IIO_ReaderC2EPKPK10__CFStringPKcjS6_mm
+ __ZN11OFDDocument5closeEv
+ __ZN11OFDTemplate5closeEv
+ __ZN11OutOfBoundsD0Ev
+ __ZN11OutOfBoundsD1Ev
+ __ZN12BCReadPlugin21decode1010102toRGBA16EP19IIOImageReadSessionP13vImage_Buffer
+ __ZN12BCReadPlugin22decodePacked16toRGBA16EP19IIOImageReadSessionP13vImage_Bufferj
+ __ZN12BCReadPlugin24decodeUncompressedToRGBAEP19IIOImageReadSessionP13vImage_Buffer
+ __ZN12OFDContainer20adoptNestedContainerEPS_
+ __ZN12OFDContainerC1EPK8__CFData
+ __ZN12OFDContainerC2EPK8__CFData
+ __ZN13GlobalPNGInfo10fcTLResizeEm
+ __ZN13GlobalPNGInfo15fcTLBeginUpdateEm
+ __ZN13GlobalPNGInfo7getPrivEM13GlobalPNGDataj
+ __ZN13GlobalPNGInfo7setPrivEM13GlobalPNGDatajj
+ __ZN13GlobalPNGInfo9fcTLSetAtEmRK10fcTL_CHUNK
+ __ZN13HEIFMainImage23getMaxContentLightLevelEv
+ __ZN13HEIFMainImage28hasISO5ContentLightLevelInfoEv
+ __ZN13HEIFMainImage34getISO5MasteringDisplayColorVolumeEv
+ __ZN13HEIFMainImage34hasISO5MasteringDisplayColorVolumeEv
+ __ZN13IIOReadPlugin14isAllowedByAsrEv
+ __ZN13IIOReadPlugin29willApplyOrientationTransformEv
+ __ZN13IIOReadPluginC2EP11CGImagePlusjxjPKc
+ __ZN13IIOReadPluginC2EP18ReadPluginInitDatajPKc
+ __ZN14ASTCTextureImp24MetalFormatForDXGIFormatEj
+ __ZN14HEIFReadPlugin29willApplyOrientationTransformEv
+ __ZN14IIOImageSource13setHintReaderE13IIOSnifferRef
+ __ZN14IIO_Reader_RAD27hasCustomCompareOptionsProcEv
+ __ZN14JPEGReadPluginC2EP11CGImagePlusjmmbjPvjPKc
+ __ZN14JPEGReadPluginC2EP18ReadPluginInitDatajPKc
+ __ZN15IIO_Reader_HEIF19updateImageAVLLNitsEP7CGImageP19IIOImageReadSessionP12CGColorSpace20CGImageComponentTypej
+ __ZN17IIO_ReaderHandler12lookupReaderEPK10__CFStringjb
+ __ZN17IIO_ReaderHandler14snifferForTypeEj
+ __ZN17IIO_ReaderHandler16snifferForUTTypeEPK10__CFString
+ __ZN17IIO_ReaderHandler22preferredTypeForUTTypeEPK10__CFStringj
+ __ZN17IIO_ReaderHandler23snifferForPathExtensionEPK10__CFString
+ __ZN20CommonASTCReadPluginC2EP11CGImagePlusjxjPKc
+ __ZN20CommonASTCReadPluginC2EP18ReadPluginInitDatajPKc
+ __ZN20IIOPixelConverterRGBC1E13IIO_PixelTypehhhhhS0_hhPKcbb
+ __ZN20IIOPixelConverterRGBC2E13IIO_PixelTypehhhhhS0_hhPKcbb
+ __ZN6_APP13C2EPhm
+ __ZN7GPSCopy13checkCapacityEPhm
+ __ZN7GPSCopy15pointerToOffsetEm
+ __ZN7GPSCopy15read32UncheckedEPh
+ __ZN7GPSCopy22checkInitializedLengthEPhm
+ __ZN9_JPEGFile19preserveAIMarkerBoxEv
+ __ZNK13GlobalPNGInfo12fcTLSnapshotEv
+ __ZNK13GlobalPNGInfo6fcTLAtEmR10fcTL_CHUNK
+ __ZNK13GlobalPNGInfo9fcTLCountEv
+ __ZNKSt9exception4whatEv
+ __ZNSt3__16__treeINS_12__value_typeItZN9_JPEGFile19preserveAIMarkerBoxEvE3BoxEENS_19__map_value_compareItNS_4pairIKtS3_EENS_4lessItEEEENS_9allocatorIS8_EEE14__tree_deleterclB9fqe220106EPNS_11__tree_nodeIS4_PvEE
+ __ZNSt3__16vectorI10fcTL_CHUNKNS_9allocatorIS1_EEE11__vallocateB9fqe220106Em
+ __ZNSt3__16vectorI10fcTL_CHUNKNS_9allocatorIS1_EEE16__init_with_sizeB9fqe220106IPS1_S6_EEvT_T0_m
+ __ZNSt3__16vectorI10fcTL_CHUNKNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRKS1_EEEPS1_DpOT_
+ __ZNSt3__16vectorIP12OFDContainerNS_9allocatorIS2_EEE20__throw_length_errorB9fqe220106Ev
+ __ZNSt3__16vectorIP12OFDContainerNS_9allocatorIS2_EEE24__emplace_back_slow_pathIJRKS2_EEEPS2_DpOT_
+ __ZNSt3__16vectorIZN9_JPEGFile19preserveAIMarkerBoxEvE7SegmentNS_9allocatorIS2_EEE20__throw_length_errorB9fqe220106Ev
+ __ZNSt3__19allocatorIP12OFDContainerE17allocate_at_leastB9fqe220106Em
+ __ZNSt9exceptionD2Ev
+ __ZTI11OutOfBounds
+ __ZTS11OutOfBounds
+ __ZTV11OutOfBounds
+ __ZZL16DDSASTCBlockDimsjPhS_E4dims
+ __ZZN14ASTCTextureImp24MetalFormatForDXGIFormatEjE3hdr
+ __ZZN14ASTCTextureImp24MetalFormatForDXGIFormatEjE3ldr
+ __ZZN14ASTCTextureImp24MetalFormatForDXGIFormatEjE4srgb
+ __ZZNSt3__16vectorIZN9_JPEGFile19preserveAIMarkerBoxEvE7SegmentNS_9allocatorIS2_EEE12emplace_backIJS2_EEERS2_DpOT_ENKUlvE0_clEv
+ _asr_check_parser
+ _asr_check_parser_for_token
+ _iptc_AIPromptInformation
+ _iptc_AIPromptWriterName
+ _kCGColorSpaceExtendedRange
+ _kCGImagePropertyIPTCExtAIPromptInformation
+ _kCGImagePropertyIPTCExtAIPromptWriterName
+ _kColorSyncAverageLightLevel
+ _kColorSyncAverageLuminance
+ _kColorSyncCCVInfo
+ _kColorSyncCLLInfo
+ _kColorSyncCRWLInfo
+ _kColorSyncDerivedISO5Metadata
+ _kColorSyncMDCVInfo
+ _kColorSyncMaxLightLevel
+ _kColorSyncMaxLuminance
+ _kColorSyncMinLuminance
+ _kColorSyncPrimaries
+ _kColorSyncReferenceWhite
+ _kIIOICCISO5MetadataPropertyKey
+ _kIIOPluginAsrId
+ _sandbox_get_container_expected
+ _sniffDDS
+ _unzClose
+ _vImageConvert_RGBFFFtoRGBAFFFF
+ _xpc_connection_get_audit_token
- GCC_except_table181
- GCC_except_table185
- GCC_except_table215
- __ZN10IIO_ReaderC2EPKPK10__CFStringPKcjmm
- __ZN12OFDContainerC1EPhj
- __ZN12OFDContainerC2EPhj
- __ZN13IIOReadPluginC2EP11CGImagePlusjxj
- __ZN13IIOReadPluginC2EP18ReadPluginInitDataj
- __ZN14IIOImageSource13setHintReaderEP10IIO_Reader
- __ZN14JPEGReadPluginC2EP11CGImagePlusjmmbjPvj
- __ZN14JPEGReadPluginC2EP18ReadPluginInitDataj
- __ZN17IIO_ReaderHandler22readerForPathExtensionEPK10__CFString
- __ZN17IIO_ReaderHandler24readerForUTTypeAndOSTypeEPK10__CFStringj
- __ZN19IIOReader_RawCameraC1EP13IIODictionary
- __ZN20CommonASTCReadPluginC2EP11CGImagePlusjxj
- __ZN20CommonASTCReadPluginC2EP18ReadPluginInitDataj
- __ZN20IIOPixelConverterRGBC1E13IIO_PixelTypehhhhhS0_hhPKc
- __ZN20IIOPixelConverterRGBC2E13IIO_PixelTypehhhhhS0_hhPKc
- __ZN7GPSCopy6read32EPh
- _sniffBC
- _sniffOlympusRaw
CStrings:
+ "       : opacity=%d flags=0x%02x%s\n"
+ " (hidden)"
+ "*** BC - no compressed data for level %d\n"
+ "*** BMP - writePrefix failed, not writing pixel data\n"
+ "*** CMPhotoDecompressionContainerCopyXMPForIndexWithOptions returned noErr with no XMP data\n"
+ "*** Can't access image data [%llu/%llu] (%dx%d)\n"
+ "*** DDS/ASTC: image dimensions overflow\n"
+ "*** ERROR: BC (KTX) no complete miplevel in file\n"
+ "*** ERROR: CFURLCreateWithFileSystemPath returned nil.\n"
+ "*** ERROR: CGImagePluginInitThumbJPEGAtOffsetWithOptions offset (%ld) + size (%ld) out of range (%zu)\n"
+ "*** ERROR: CGImageReadCreateWithURL returned nil.\n"
+ "*** ERROR: PHOTOMETRIC_PALETTE with samplesPerPixel %d at %d bpc is not supported\n"
+ "*** ERROR: TIFFSetDirectory failed\n"
+ "*** ERROR: could not create the image reader for the given path.\n"
+ "*** ERROR: decodeStripPlanar destination row is %u bytes, the scatter needs %llu\n"
+ "*** ERROR: decodeTilePlanar destination row is %u bytes, the scatter needs %llu\n"
+ "*** ERROR: extractImageInfo: thumbnail offset (%llu) + length (%llu) out of range (%zu)\n"
+ "*** ERROR: failed to allocte temp (%zu bytes)\n"
+ "*** ERROR: failed to read %zu bytes of pixel data for 420f\n"
+ "*** ERROR: iio_vImageBuffer_InitWithCGImage failed: %ld\n"
+ "*** ERROR: initThumbnail: thumbnail offset (%zu) + length (%zu) out of range (%zu)\n"
+ "*** ERROR: marker 0x%04X is out of bounds (offset %llu, length %u, size %zd) - skipping\n"
+ "*** ERROR: markerLength too big: %u  max: %zd\n"
+ "*** ERROR: no XMP could be reassembled from the extended XMP blocks\n"
+ "*** ERROR: no client audit token for ASR check of '%s' - denying\n"
+ "*** ERROR: short read for tag %d, count: %d\n"
+ "*** ERROR: tag data [%zu + %u] extends past the end of the data [%zu]"
+ "*** ERROR: updateTiffStruct failed after the codec data format was set\n"
+ "*** ERRROR: could not allocate rlebuf - size=%llu\n"
+ "*** ERRROR: unsupported height (%llu)\n"
+ "*** ERRROR: unsupported width (%llu)\n"
+ "*** ImageIO OOP: container present (expected: %s), XPC look-up %s\n"
+ "*** NOTE: layer#%u has %u channels; cannot apply opacity %u\n"
+ "*** NOTE: skipping hidden layer#%u\n"
+ "*** RGBX coverage?  bitMask: %08X\n"
+ "*** TIFFReadEncodedStrip(%d) failed - strip %d is zero-filled\n"
+ "*** _bitsPerPixel %d is too small for 4 channels of %d bits [%d-%d-%d-%d]\n"
+ "*** bad 'fcTL' chunk size at offset %ld: %u - expected frames: %ld  found: %ld\n"
+ "*** bad ATX 'ASTC' data: %llu bytes at %llu, expected %llu bytes\n"
+ "*** bad DDS/ASTC data: expected %llu bytes\n"
+ "*** bad DDS/ASTC height %u\n"
+ "*** bad DDS/ASTC width %u\n"
+ "*** bad KTX: [%ldx%ld]  srcBpp: %lld  fileSize: %d\n"
+ "*** bad packed KTX: [%ldx%ld] fileSize: %d\n"
+ "*** can't write KTX - failed to read %zu bytes of pixel data\n"
+ "*** can't write KTX - unsupported image size (%u x %u, rowBytes %zu)\n"
+ "*** can't write KTX2 - bad image size (%zu x %zu)\n"
+ "*** can't write KTX2 - failed to read %zu bytes of pixel data\n"
+ "*** could not create ASTC encoder\n"
+ "*** decode buffer is too small for the SDR conversion\n"
+ "*** decode buffer too small: need %zu bytes (%zu x %zu), have %zu\n"
+ "*** failed to read %zu bytes of pixel data\n"
+ "*** frame[%ld] rect {%d, %d, %d, %d} does not fit the %d x %d destination\n"
+ "*** truncated 'fcTL' chunk at offset %ld - expected frames: %ld  found: %ld\n"
+ "*** truncated chunk header at offset %ld - expected frames: %ld  found: %ld\n"
+ "+++ setCachedImageBlockData %s new key: %p:   data: %12p key: %s  (size=%ld) \n"
+ "8BIMiOpa"
+ "AIPromptInformation"
+ "AIPromptWriterName"
+ "ASRId"
+ "AverageLightLevelNits"
+ "ColorPrimaries"
+ "IIOAsrAllowsParser"
+ "MetadataDisplayName"
+ "Primaries"
+ "TIFFReadDirEntryFloatArray"
+ "TIFFReadDirEntryIfd8Array"
+ "TIFFReadDirEntryLong8ArrayWithLimit"
+ "TIFFReadDirEntryLongArray"
+ "TIFFReadDirEntryShortArray"
+ "TIFFReadDirEntrySlong8Array"
+ "TIFFReadDirEntrySlongArray"
+ "TIFFReadDirEntrySshortArray"
+ "adding"
+ "allowed"
+ "com.apple.cmm."
+ "com.apple.imageio.ai"
+ "com.apple.imageio.applejpeg"
+ "com.apple.imageio.astc"
+ "com.apple.imageio.atx"
+ "com.apple.imageio.bc"
+ "com.apple.imageio.bmp"
+ "com.apple.imageio.cmphoto"
+ "com.apple.imageio.cur"
+ "com.apple.imageio.etc"
+ "com.apple.imageio.gif"
+ "com.apple.imageio.icns"
+ "com.apple.imageio.ico"
+ "com.apple.imageio.jp2"
+ "com.apple.imageio.ktx"
+ "com.apple.imageio.ktx2"
+ "com.apple.imageio.libjpeg"
+ "com.apple.imageio.mpo"
+ "com.apple.imageio.openexr"
+ "com.apple.imageio.pbm"
+ "com.apple.imageio.pdf"
+ "com.apple.imageio.png"
+ "com.apple.imageio.psd"
+ "com.apple.imageio.pvrtc"
+ "com.apple.imageio.radiance"
+ "com.apple.imageio.rawcamera"
+ "com.apple.imageio.tga"
+ "com.apple.imageio.tiff"
+ "com.apple.imageio.webp"
+ "decodeStripChunky"
+ "decodeStripPlanar"
+ "denied"
+ "ico image %zu: %zu bytes is too small for a BITMAPINFOHEADER\n"
+ "ico image %zu: header %u + pixels %zu + mask %zu exceeds %zu bytes\n"
+ "isHighlySandboxedProcess"
+ "loadTIFFStructure"
+ "replacing with"
+ "updateImageAVLLNits"
+ "write420fData"
+ "{ICC ISO-5}"
+ "☀️  %s - failed to update image avll: %d  [colorspace: '%s']\n"
+ "☀️  %s - not setting image avll: %d for SDR [colorspace: '%s']\n"
+ "☀️  %s - updating image AVLL: %d [colorspace: '%s']\n"
- "*** Can't access image data [%ld/%ld] (%dx%d)\n"
- "*** ERROR: failed to allocte temp (%d bytes)\n"
- "*** ERRROR: could not allocate rlebuf - size=%d\n"
- "*** WARNING: check markerLength: %d - expected max: %zd\n"
- "*** bad KTX: [%ldx%ld]  channels: %ld  fileSize: %d\n"
- "+++ setCachedImageBlockData adding new key: %p:   data: %12p key: %s  (size=%ld) \n"
- "CGImageReadCreateWithURL returned nil.\n"
```
