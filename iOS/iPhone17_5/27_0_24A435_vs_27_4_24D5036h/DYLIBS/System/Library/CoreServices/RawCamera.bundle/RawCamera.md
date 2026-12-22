## RawCamera

> `/System/Library/CoreServices/RawCamera.bundle/RawCamera`

```diff

-1821.22.1.0.0
-  __TEXT.__text: 0x22c298
-  __TEXT.__objc_methlist: 0x2424
-  __TEXT.__const: 0x18634
-  __TEXT.__gcc_except_tab: 0x31a18
-  __TEXT.__oslogstring: 0x2880
-  __TEXT.__cstring: 0x12431
+1821.80.6.0.0
+  __TEXT.__text: 0x236700
+  __TEXT.__objc_methlist: 0x261c
+  __TEXT.__const: 0x18864
+  __TEXT.__gcc_except_tab: 0x32b0c
+  __TEXT.__oslogstring: 0x2fe3
+  __TEXT.__cstring: 0x12de1
   __TEXT.__ustring: 0x4b6
   __TEXT.__constg_swiftt: 0xa14
   __TEXT.__swift5_typeref: 0x5bf

   __TEXT.__swift5_types: 0xd8
   __TEXT.__swift5_capture: 0x4c
   __TEXT.__dof_RawCamera: 0x8f7
-  __TEXT.__unwind_info: 0xc6b0
-  __TEXT.__eh_frame: 0x13b8
+  __TEXT.__unwind_info: 0xca60
+  __TEXT.__eh_frame: 0x13e8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2c30
-  __DATA_CONST.__objc_classlist: 0x240
+  __DATA_CONST.__const: 0x2f38
+  __DATA_CONST.__objc_classlist: 0x248
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0x16e8
-  __DATA_CONST.__objc_superrefs: 0x130
-  __DATA_CONST.__objc_arraydata: 0x3b50
-  __DATA_CONST.__got: 0xad8
-  __AUTH_CONST.__const: 0x3c5a8
-  __AUTH_CONST.__cfstring: 0x1ae60
-  __AUTH_CONST.__objc_const: 0x6de8
+  __DATA_CONST.__objc_selrefs: 0x1880
+  __DATA_CONST.__objc_superrefs: 0x138
+  __DATA_CONST.__objc_arraydata: 0x3b68
+  __DATA_CONST.__got: 0xaf8
+  __AUTH_CONST.__const: 0x3c8c8
+  __AUTH_CONST.__cfstring: 0x1b420
+  __AUTH_CONST.__objc_const: 0x70b8
   __AUTH_CONST.__weak_auth_got: 0x30
   __AUTH_CONST.__objc_arrayobj: 0x5e8
   __AUTH_CONST.__objc_intobj: 0x3b58
   __AUTH_CONST.__objc_doubleobj: 0x4e0
   __AUTH_CONST.__objc_dictobj: 0x4d58
   __AUTH_CONST.__objc_floatobj: 0xd0
-  __AUTH_CONST.__auth_got: 0x12a0
-  __AUTH.__objc_data: 0x12c0
-  __AUTH.__data: 0x7a8
+  __AUTH_CONST.__auth_got: 0x12c0
+  __AUTH.__objc_data: 0x50
   __AUTH.__thread_vars: 0x30
   __AUTH.__thread_bss: 0x18
-  __DATA.__objc_ivar: 0x5e8
-  __DATA.__data: 0x20e68
-  __DATA.__bss: 0x72e0
+  __DATA.__objc_ivar: 0x61c
+  __DATA.__data: 0x206a0
+  __DATA.__bss: 0x7320
   __DATA.__common: 0x4
-  __DATA_DIRTY.__objc_data: 0xf0
-  __DATA_DIRTY.__data: 0x8
-  __DATA_DIRTY.__bss: 0x248
+  __DATA_DIRTY.__objc_data: 0x13b0
+  __DATA_DIRTY.__data: 0xf78
+  __DATA_DIRTY.__bss: 0x260
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 2E69A09F-FE44-3835-8FFB-20592C6AB688
-  Functions: 7753
-  Symbols:   984
-  CStrings:  4228
+  UUID: 5CDA5A44-B587-3BB2-ACE8-A900E66B4E91
+  Functions: 7903
+  Symbols:   991
+  CStrings:  4340
 
Symbols:
+ _OBJC_CLASS_$_NSMutableSet
+ _OBJC_CLASS_$_NSProgress
+ _RCModelDownloadStart
+ _dispatch_after
+ _dispatch_group_enter
+ _dispatch_group_leave
+ _objc_retain_x6
CStrings:
+ "\n"
+ " (no model directory was resolved)"
+ "%@_v%d"
+ "%ld_v%d"
+ "%{public}s   raw MADownloadResult = %ld (%s)"
+ "%{public}s All V9 model assets: %s."
+ "%{public}s Downloading ALL V9 model assets (%lu CFA families x %lu decoder versions)."
+ "%{public}s Exception in tile processing for tile %u: %s"
+ "%{public}s Failed to download V9 model asset for CFA class %ld (Err: %d)"
+ "%{public}s Failed to download model MobileAsset catalog (Err: %d)"
+ "%{public}s Failed to load the V9 ML demosaic model%s after waiting up to %.0fs for the Mobile Asset download; requesting decoder version 9 without it available."
+ "%{public}s Model MobileAsset catalog download successful"
+ "%{public}s Model MobileAsset catalog fetch never reported back — no longer waiting on it."
+ "%{public}s Model MobileAsset catalog loaded after download."
+ "%{public}s Model MobileAsset catalog was updated."
+ "%{public}s Model MobileAsset query unsuccessful"
+ "%{public}s Prefetching V9 model asset for CFA class %ld"
+ "%{public}s RCMAAssetAttachProgress: MobileAsset not available or nil asset"
+ "%{public}s RCMAAssetQueryMetaDataSync: Result = %d (%s), raw MAQueryResult = %ld (%s)"
+ "%{public}s RCMAAssetStartDownload: Download completed with result %d (%s), raw %ld (%s)"
+ "%{public}s The camera catalog has not loaded after %lld ms: not waiting for mobileassetd, using the preinstalled cameras"
+ "%{public}s Unknown exception in tile processing for tile %u"
+ "%{public}s V9 model asset download successful for CFA class %ld"
+ "%{public}s V9 model for %@ not present on disk — %s, waiting up to %.0fs."
+ "%{public}s V9 model for %@: a download has been in flight for %llds without installing — giving up on it. It may be a stalled task from an earlier run; `asutil --malist-tasks` / `--maclean-tasks` clears those."
+ "%{public}s V9 model for %@: a download is already in flight; watching it instead of starting a second one."
+ "%{public}s V9 model for %@: asset download failed — using fallback."
+ "%{public}s V9 model for %@: download complete — model now available."
+ "%{public}s V9 model for %@: download did not complete within %.0fs — using fallback."
+ "%{public}s V9 model for %@: the in-flight download ended without installing (state=%d)."
+ "%{public}s V9 model for %@: using BUILT-IN bundled model"
+ "%{public}s V9 model for %@: using MOBILE ASSET model (%@)"
+ "+[RAWDemosaicProcessorV9 getModelForCFAPattern:useQuarterRes:useAltModel:useMPSGraph:modelDirectory:]"
+ "-[CRawModelAssetManager ensureModelDownloadedForClass:timeout:]"
+ "-[CRawModelAssetManager installedModelDirectoryForClass:]"
+ "-[CRawModelAssetManager prefetchModelForClass:]_block_invoke"
+ "-[CRawModelAssetManager startAssetDownloadForClass:version:inCatalog:]_block_invoke"
+ "-[CRawModelAssetManager startDownloadForAllModelsWithCompletion:]"
+ "-[CRawModelAssetManager startDownloadForAllModelsWithCompletion:]_block_invoke"
+ "-[CRawModelAssetManager watchInFlightDownloadForClass:version:asset:deadline:]_block_invoke"
+ "/%@.mil"
+ "/%@_model.mil"
+ "@\"CIImage\"64@?0@\"CIImage\"8d16d24d32d40Q48Q56"
+ "ASRId"
+ "Bayer"
+ "DNGLosslessJpegUnpacker: AppleJPEG failed to decode tile"
+ "GetMobileAssetCatalog"
+ "GetMobileAssetCatalog_block_invoke_4"
+ "GetModelAssetCatalog_block_invoke"
+ "GetModelAssetCatalog_block_invoke_2"
+ "MADownloadAssetAlreadyInstalled"
+ "MADownloadSuccessful"
+ "MADownloadTimedOutBecameStalled"
+ "MADownloadTimedOutFrequentStalls"
+ "MADownloadTimedOutNoContent"
+ "MADownloadTimedOutSlowDownload"
+ "MAQueryBeforeFirstUnlock"
+ "MAQueryCannotCreateMessage"
+ "MAQueryCatalogNotDownloaded"
+ "MAQueryDaemonExit"
+ "MAQueryFailed"
+ "MAQueryNilAssetType"
+ "MAQueryNotEntitled"
+ "MAQueryParamsEncodeFailure"
+ "MAQuerySuccessful"
+ "MAQueryXpcError"
+ "ModelDirectory"
+ "ModelGroup"
+ "Quadra"
+ "RAWRecoverHighlightsV3"
+ "RCMAAssetAttachProgress"
+ "RawCamera_Catalog_Initial_Load_Queue"
+ "RawCamera_ModelAsset_Prefetch_Queue"
+ "RawCamera_ModelCatalog_Access_Queue"
+ "XTrans"
+ "_ContentVersion"
+ "_DownloadSize"
+ "_model"
+ "_quarter_res_model"
+ "already downloading"
+ "bayer"
+ "com.apple.MobileAsset.RawCamera.MLModel"
+ "com.apple.MobileAsset.RawCamera.MLModel.ma.cached-metadata-updated"
+ "com.apple.rawcamera.adobedng"
+ "com.apple.rawcamera.canoncr2"
+ "com.apple.rawcamera.canoncr3"
+ "com.apple.rawcamera.canontiff"
+ "com.apple.rawcamera.ciff"
+ "com.apple.rawcamera.epson"
+ "com.apple.rawcamera.fujiraf"
+ "com.apple.rawcamera.hasselblad3fr"
+ "com.apple.rawcamera.hasselbladfff"
+ "com.apple.rawcamera.kodakdcr"
+ "com.apple.rawcamera.leafmos"
+ "com.apple.rawcamera.leicapanasonic"
+ "com.apple.rawcamera.minoltamrw"
+ "com.apple.rawcamera.nikon"
+ "com.apple.rawcamera.olympusorf"
+ "com.apple.rawcamera.olympusorfor"
+ "com.apple.rawcamera.olympusorfsr"
+ "com.apple.rawcamera.pentaxpef"
+ "com.apple.rawcamera.phaseone"
+ "com.apple.rawcamera.samsungsrw"
+ "com.apple.rawcamera.sonyarw"
+ "com.apple.rawcamera.sonysr2"
+ "com.apple.rawcamera.sonysrf"
+ "downloading now"
+ "every model is present"
+ "inputModelDirectory"
+ "inputModelDownloadTimeout"
+ "one or more did NOT download"
+ "quadra"
+ "see MADownloadResult in MAClientComms.h"
+ "srSCCDBoxH"
+ "srSCCDBoxV"
+ "srSCCDCombine"
+ "srSCCDDefringe"
+ "srSCCDDiff"
+ "srSCCDGreen"
+ "unknown"
+ "v12@?0B8"
+ "v16@?0@\"MAProgressNotification\"8"
+ "v16@?0@\"NSArray\"8"
+ "v36@?0q8q16B24d28"
+ "xtrans"
- "%{public}s Exception in tile coordinate calculation for tile %u: %s"
- "%{public}s Exception in tile processing: %s"
- "%{public}s Exception in unpackSensorData: %s"
- "%{public}s Failed to load the model."
- "%{public}s RCMAAssetQueryMetaDataSync: Result = %d (%s)"
- "%{public}s RCMAAssetStartDownload: Download completed with result %d (%s)"
- "%{public}s Unknown exception in tile processing"
- "+[RAWDemosaicProcessorV9 getModelForCFAPattern:useQuarterRes:useAltModel:useMPSGraph:]"
- "RAWRecoverHighlightsV2"
- "deSuperCCDSR_v8"
- "deXtrans_draft"
- "deXtrans_v7_8bit"
- "rawcamera_sfd_v9_archive"
```
