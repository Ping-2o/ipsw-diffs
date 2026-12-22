## AppleNeuralEngine

> `/System/Library/PrivateFrameworks/AppleNeuralEngine.framework/AppleNeuralEngine`

```diff

-382.15.1.0.0
-  __TEXT.__text: 0x59670
-  __TEXT.__objc_methlist: 0x2c3c
-  __TEXT.__const: 0x2b8
-  __TEXT.__oslogstring: 0xba7b
-  __TEXT.__cstring: 0x3a7f
-  __TEXT.__gcc_except_tab: 0x6b7c
+382.200.3.0.0
+  __TEXT.__text: 0x5efc0
+  __TEXT.__objc_methlist: 0x2ee4
+  __TEXT.__const: 0x2d0
+  __TEXT.__oslogstring: 0xc941
+  __TEXT.__cstring: 0x3d42
+  __TEXT.__gcc_except_tab: 0x7298
   __TEXT.__ustring: 0xb76
-  __TEXT.__unwind_info: 0x1620
+  __TEXT.__unwind_info: 0x1758
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xad0
-  __DATA_CONST.__objc_classlist: 0x138
+  __DATA_CONST.__const: 0xb20
+  __DATA_CONST.__objc_classlist: 0x158
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0x1a88
+  __DATA_CONST.__objc_selrefs: 0x1bd0
   __DATA_CONST.__objc_protorefs: 0x10
-  __DATA_CONST.__objc_superrefs: 0xd8
+  __DATA_CONST.__objc_superrefs: 0xe0
   __DATA_CONST.__objc_arraydata: 0x128
-  __DATA_CONST.__got: 0x2f8
-  __AUTH_CONST.__const: 0x4f0
-  __AUTH_CONST.__cfstring: 0x5060
-  __AUTH_CONST.__objc_const: 0x3d88
+  __DATA_CONST.__got: 0x320
+  __AUTH_CONST.__const: 0x530
+  __AUTH_CONST.__cfstring: 0x5340
+  __AUTH_CONST.__objc_const: 0x41d0
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__objc_intobj: 0x30
   __AUTH_CONST.__objc_arrayobj: 0x78
-  __AUTH_CONST.__auth_got: 0x688
-  __AUTH.__objc_data: 0x500
-  __DATA.__objc_ivar: 0x23c
-  __DATA.__data: 0x720
-  __DATA.__bss: 0x190
-  __DATA_DIRTY.__objc_data: 0x730
+  __AUTH_CONST.__auth_got: 0x6f0
+  __AUTH.__objc_data: 0x2d0
+  __DATA.__objc_ivar: 0x268
+  __DATA.__data: 0x728
+  __DATA.__bss: 0x1b0
+  __DATA_DIRTY.__objc_data: 0xaa0
   __DATA_DIRTY.__data: 0x10
   __DATA_DIRTY.__bss: 0xf8
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsandbox.1.dylib
-  UUID: C3AF2DE2-4248-31BF-B770-04EFE1E14487
-  Functions: 1751
-  Symbols:   2289
-  CStrings:  1487
+  UUID: 05821AA1-7F4F-349D-A721-22831104DFAA
+  Functions: 1854
+  Symbols:   2418
+  CStrings:  1574
 
Symbols:
+ +[_ANEAtomicPublish publishDirectory:to:label:]
+ +[_ANEAtomicPublish publishDirectory:to:label:renameExcl:rename:]
+ +[_ANECacheMaintenance accessTimeForPath:]
+ +[_ANECacheMaintenance isPath:safelyWithinDirectory:]
+ +[_ANECacheMaintenance removeEntriesAtPath:notAccessedFor:]
+ +[_ANECacheMaintenance setAccessTime:forPath:]
+ +[_ANECacheMaintenance updateAccessTimeForPath:]
+ +[_ANECloneHelper cloneIfWritable:isEncryptedModel:cloneDirectory:useClone:]
+ +[_ANECloneHelper stageFileAtPath:toPath:]
+ +[_ANEDeviceInfo hostBuildVersionStr]
+ +[_ANEDeviceInfo negotiatedCapabilityMask]
+ +[_ANEDeviceInfo negotiatedDataInterfaceVersion]
+ +[_ANEHashEncoding assetDigestForFileDigests:emptyDirectories:]
+ +[_ANEStrings disableCacheEquivalenceBootArg]
+ +[_ANEStrings equivalenceIndexName]
+ +[_ANEVirtualClient assetTransferLockForUUID:]
+ +[_ANEVirtualClient canSendScratchPadPath:fittingLength:toHostInterfaceVersion:]
+ +[_ANEVirtualClient fingerprintForFilesAtPaths:]
+ +[_ANEVirtualClient hostFileNameForWeightFilePath:]
+ +[_ANEVirtualClient scratchPadPath:fittingLength:]
+ -[_ANEIncrementalHash .cxx_destruct]
+ -[_ANEIncrementalHash hexString]
+ -[_ANEIncrementalHash init]
+ -[_ANEIncrementalHash reset]
+ -[_ANEIncrementalHash updateWithBytes:length:]
+ -[_ANEIncrementalHash updateWithData:]
+ -[_ANEModel loadedStateForSharedUnload]
+ -[_ANEModel restoreLoadedState:]
+ -[_ANEModelLoadedState .cxx_destruct]
+ -[_ANEModelLoadedState intermediateBufferHandle]
+ -[_ANEModelLoadedState mapper]
+ -[_ANEModelLoadedState modelAttributes]
+ -[_ANEModelLoadedState numInputs]
+ -[_ANEModelLoadedState numOutputs]
+ -[_ANEModelLoadedState programHandle]
+ -[_ANEModelLoadedState program]
+ -[_ANEModelLoadedState queueDepth]
+ -[_ANEModelLoadedState setIntermediateBufferHandle:]
+ -[_ANEModelLoadedState setMapper:]
+ -[_ANEModelLoadedState setModelAttributes:]
+ -[_ANEModelLoadedState setNumInputs:]
+ -[_ANEModelLoadedState setNumOutputs:]
+ -[_ANEModelLoadedState setProgram:]
+ -[_ANEModelLoadedState setProgramHandle:]
+ -[_ANEModelLoadedState setQueueDepth:]
+ -[_ANEModelLoadedState setState:]
+ -[_ANEModelLoadedState state]
+ -[_ANEProgramForEvaluation validateRequest:model:method:error:]
+ -[_ANEVirtualClient assetLookupKeyForFilePaths:relativePaths:emptyDirectories:withUUID:]
+ -[_ANEVirtualClient collectAssetsAtPath:modelType:fileAbsolutePaths:fileRelativePaths:fileSizes:emptyDirectories:shareable:]
+ -[_ANEVirtualClient isSharedAssetCacheEnabled]
+ -[_ANEVirtualClient transferAssetManifestToHost:fileSizes:emptyDirectories:withUUID:]
+ -[_ANEVirtualClient transferAssetsToHostAtPath:withUUID:modelType:didTransfer:]
+ -[_ANEVirtualClient transferAssetsToHostAtPathUnlocked:withUUID:modelType:]
+ -[_ANEVirtualClient transferAssetsToHostForModel:assetDirectory:options:didTransfer:]
+ GCC_except_table111
+ GCC_except_table138
+ GCC_except_table141
+ GCC_except_table142
+ GCC_except_table143
+ GCC_except_table144
+ GCC_except_table165
+ GCC_except_table166
+ GCC_except_table167
+ GCC_except_table168
+ GCC_except_table169
+ GCC_except_table170
+ GCC_except_table172
+ GCC_except_table174
+ GCC_except_table178
+ GCC_except_table179
+ GCC_except_table184
+ GCC_except_table191
+ GCC_except_table195
+ GCC_except_table196
+ GCC_except_table197
+ GCC_except_table205
+ GCC_except_table44
+ GCC_except_table64
+ GCC_except_table66
+ GCC_except_table72
+ GCC_except_table73
+ GCC_except_table86
+ GCC_except_table90
+ GCC_except_table91
+ GCC_except_table96
+ GCC_except_table97
+ GCC_except_table98
+ _ANEStandardizedPath
+ _CFDictionaryGetTypeID
+ _CFErrorCopyDescription
+ _OBJC_CLASS_$_NSLock
+ _OBJC_CLASS_$__ANEAtomicPublish
+ _OBJC_CLASS_$__ANECacheMaintenance
+ _OBJC_CLASS_$__ANEIncrementalHash
+ _OBJC_CLASS_$__ANEModelLoadedState
+ _OBJC_IVAR_$__ANEIncrementalHash._ctx
+ _OBJC_IVAR_$__ANEIncrementalHash._finalizedHexString
+ _OBJC_IVAR_$__ANEModelLoadedState._intermediateBufferHandle
+ _OBJC_IVAR_$__ANEModelLoadedState._mapper
+ _OBJC_IVAR_$__ANEModelLoadedState._modelAttributes
+ _OBJC_IVAR_$__ANEModelLoadedState._numInputs
+ _OBJC_IVAR_$__ANEModelLoadedState._numOutputs
+ _OBJC_IVAR_$__ANEModelLoadedState._program
+ _OBJC_IVAR_$__ANEModelLoadedState._programHandle
+ _OBJC_IVAR_$__ANEModelLoadedState._queueDepth
+ _OBJC_IVAR_$__ANEModelLoadedState._state
+ _OBJC_METACLASS_$__ANEAtomicPublish
+ _OBJC_METACLASS_$__ANECacheMaintenance
+ _OBJC_METACLASS_$__ANEIncrementalHash
+ _OBJC_METACLASS_$__ANEModelLoadedState
+ _OUTLINED_FUNCTION_40
+ _OUTLINED_FUNCTION_41
+ __OBJC_$_CLASS_METHODS__ANEAtomicPublish
+ __OBJC_$_CLASS_METHODS__ANECacheMaintenance
+ __OBJC_$_INSTANCE_METHODS__ANEIncrementalHash
+ __OBJC_$_INSTANCE_METHODS__ANEModelLoadedState
+ __OBJC_$_INSTANCE_VARIABLES__ANEIncrementalHash
+ __OBJC_$_INSTANCE_VARIABLES__ANEModelLoadedState
+ __OBJC_$_PROP_LIST__ANEModelLoadedState
+ __OBJC_CLASS_RO_$__ANEAtomicPublish
+ __OBJC_CLASS_RO_$__ANECacheMaintenance
+ __OBJC_CLASS_RO_$__ANEIncrementalHash
+ __OBJC_CLASS_RO_$__ANEModelLoadedState
+ __OBJC_METACLASS_RO_$__ANEAtomicPublish
+ __OBJC_METACLASS_RO_$__ANECacheMaintenance
+ __OBJC_METACLASS_RO_$__ANEIncrementalHash
+ __OBJC_METACLASS_RO_$__ANEModelLoadedState
+ __ZL18copyBoundedCStringPcmP8NSString
+ __ZTISt9exception
+ __ZZ46+[_ANEVirtualClient assetTransferLockForUUID:]E10locksGuard
+ __ZZ46+[_ANEVirtualClient assetTransferLockForUUID:]E5locks
+ __ZZ46+[_ANEVirtualClient assetTransferLockForUUID:]E9onceToken
+ __ZZ64+[_ANEVirtualClient createCFDictionaryFromIOSurface:dataLength:]E17kBinaryPlistMagic
+ ___124-[_ANEVirtualClient collectAssetsAtPath:modelType:fileAbsolutePaths:fileRelativePaths:fileSizes:emptyDirectories:shareable:]_block_invoke
+ ___46+[_ANEVirtualClient assetTransferLockForUUID:]_block_invoke
+ ___61+[_ANEVirtualClient updateError:errorLength:errorCode:error:]_block_invoke
+ ___63+[_ANEHashEncoding assetDigestForFileDigests:emptyDirectories:]_block_invoke
+ ___75-[_ANEVirtualClient transferAssetsToHostAtPathUnlocked:withUUID:modelType:]_block_invoke
+ ___85-[_ANEVirtualClient transferAssetManifestToHost:fileSizes:emptyDirectories:withUUID:]_block_invoke
+ ___block_descriptor_32_e31_q24?0"NSString"8"NSString"16l
+ ___block_descriptor_40_e28_"NSString"16?0"NSString"8l
+ ___block_descriptor_56_ea8_32s_e28_"NSString"16?0"NSString"8ls32l8
+ ___block_descriptor_64_ea8_32s40bs48bs_e18_B16?0"NSString"8ls32l8s40l8s48l8
+ ___block_descriptor_64_ea8_32s40bs48r56w_e33_v24?0"IOSurfaceSharedEvent"8Q16lr48l8w56l8s40l8s32l8
+ ___block_descriptor_88_ea8_32s40s48s56s64bs_e18_B16?0"NSString"8ls64l8s32l8s40l8s48l8s56l8
+ ___block_descriptor_92_ea8_32s40s48s56s64s72r80r_e5_v8?0lr72l8s32l8s40l8s48l8s56l8s64l8r80l8
+ ___cxa_end_catch
+ __os_log_fault_impl
+ _cloneIfWritable:isEncryptedModel:cloneDirectory:useClone:.s_tb
+ _getxattr
+ _kANECacheTrashDirectoryName
+ _kANEFModelMutableClusterIndexKey
+ _mach_timebase_info
+ _objc_copyWeak
+ _objc_destroyWeak
+ _objc_initWeak
+ _objc_loadWeakRetained
+ _proc_pid_rusage
+ _rename
+ _renamex_np
+ _setxattr
- +[_ANECloneHelper cloneIfWritable:isEncryptedModel:cloneDirectory:]
- -[_ANEVirtualClient transferAssetsToHostAtPath:withUUID:modelType:]
- GCC_except_table106
- GCC_except_table107
- GCC_except_table109
- GCC_except_table122
- GCC_except_table123
- GCC_except_table124
- GCC_except_table127
- GCC_except_table130
- GCC_except_table131
- GCC_except_table132
- GCC_except_table133
- GCC_except_table159
- GCC_except_table177
- GCC_except_table185
- GCC_except_table43
- GCC_except_table53
- GCC_except_table58
- GCC_except_table59
- GCC_except_table70
- GCC_except_table79
- GCC_except_table80
- GCC_except_table82
- GCC_except_table84
- GCC_except_table94
- ___67-[_ANEVirtualClient transferAssetsToHostAtPath:withUUID:modelType:]_block_invoke
- ___67-[_ANEVirtualClient transferAssetsToHostAtPath:withUUID:modelType:]_block_invoke_2
- ___block_descriptor_48_ea8_32s_e28_"NSString"16?0"NSString"8ls32l8
- ___block_descriptor_56_ea8_32s40s48bs_e33_v24?0"IOSurfaceSharedEvent"8Q16ls48l8s32l8s40l8
- ___block_descriptor_72_ea8_32s40s48bs56bs_e18_B16?0"NSString"8ls48l8s56l8s32l8s40l8
- ___block_descriptor_72_ea8_32s40s48bs56r_e18_B16?0"NSString"8ls48l8s32l8s40l8r56l8
- ___block_descriptor_84_ea8_32s40s48s56s64s72r_e5_v8?0lr72l8s32l8s40l8s48l8s56l8s64l8
CStrings:
+ "\n"
+ "!2"
+ "%@ (enqueue failed, ret=0x%x)"
+ "%@ (evaluate failed, ret=0x%x)"
+ "%@ (inputIndexArray[%u]=%u out of range, numInputs=%u)"
+ "%@ (outputIndexArray[%u]=%u out of range, numOutputs=%u)"
+ "%@ (request failed validation)"
+ "%@-%@"
+ "%@: BEGIN assetExistsOnHost lookupKey=%@"
+ "%@: Created shared IOSurface with ioSID=%u (size=%u) for all file transfers at path=%@"
+ "%@: ERROR : BAD_ARGUMENT : manifest has no entries!"
+ "%@: ERROR : BAD_ARGUMENT : relativeFilePaths.count=%lu does not match fileSizes.count=%lu"
+ "%@: ERROR : BAD_ARGUMENT : weightFilePath is nil or empty!"
+ "%@: ERROR Failed to call assetExistsOnHost, could not write lookup key to input buffer"
+ "%@: ERROR Failed to collect asset, could not get attributes for path=%@ with error=%@"
+ "%@: ERROR asset at path=%@ changed during transfer"
+ "%@: ERROR asset file at path=%@ has no unique name under %@; asset will not be shared"
+ "%@: ERROR asset has %lu entries, exceeding the manifest limit of %u"
+ "%@: ERROR bad arguments for label=%@"
+ "%@: ERROR could not derive host file name from path=%@!"
+ "%@: ERROR could not get complete name of .asset directory in path=%@!"
+ "%@: ERROR failed to copy the asset manifest to an IOSurface"
+ "%@: ERROR failed to transfer asset manifest to host! Could not get csIdentity"
+ "%@: ERROR failed to transfer asset manifest to host! Could not populate UUID"
+ "%@: ERROR failed to transfer asset manifest, host reported an error"
+ "%@: ERROR failed to transferAssetsForModel, could not collect directory at path=%@"
+ "%@: ERROR failed to transferAssetsForModel, could not collect file at path=%@"
+ "%@: ERROR failed to transferAssetsForModel, could not transfer asset manifest for path=%@"
+ "%@: ERROR failed to transferAssetsForModel, no assets found at path=%@"
+ "%@: ERROR loadModel failed, could not transfer assets to host model.modelURL.path=%@ modelFileParentDirectory=%@"
+ "%@: ERROR loadModelNewInstance failed, could not derive host file name for path=%@!"
+ "%@: ERROR loadModelNewInstance failed, could not transfer asset manifest"
+ "%@: ERROR rename() fallback failed for label=%@ with errno=%d (%s)"
+ "%@: ERROR renamex_np failed for label=%@ with errno=%d (%s)"
+ "%@: ERROR symlinks inside model assets are not supported: %@"
+ "%@: ERROR: inputPath '%@' is not under parent directory '%@'; asset will not be shared"
+ "%@: For procedure=%u weight=%u weight file already collected at path=%@"
+ "%@: RENAME_EXCL unsupported on this volume, falling back to rename() for label=%@"
+ "%@: Skipping update for path=%@"
+ "%@: Transferring asset manifest with fileCount=%lu emptyDirectoryCount=%lu uuid=%@"
+ "%@: Transferring weight file with size=%@ as name=%@ at path=%@"
+ "%@: asset at path=%@ cannot be named file by file; skipping the shared cache, sending privately"
+ "%@: asset at path=%@ changed while hashing; not trusting key=%@, sending"
+ "%@: asset has %lu files, %lu empty dirs, key=%@-%@"
+ "%@: asset label=%@ already published, discarding staged copy"
+ "%@: async submit failed"
+ "%@: async submit failed: %@"
+ "%@: copyfile DONE useClone=%d flags=0x%x elapsed_ms=%llu bytes_written=%llu src=%s"
+ "%@: could not fold %lu file digests into an asset digest"
+ "%@: could not hash %@"
+ "%@: could not move %@ to trash : errno=%d"
+ "%@: could not remove %@ : error=%@"
+ "%@: could not stat or hash the asset at path=%@; skipping the shared cache, sending privately"
+ "%@: createDirectoryAtPath ok=%d elapsed_ms=%llu path=%@"
+ "%@: errorIOSurface is nil!"
+ "%@: errorLength is 0!"
+ "%@: evaluating a model with programHandle=0 numInputs=%u numOutputs=%u attrs=%lu -- it looks unloaded"
+ "%@: getxattr(%@, %@) failed : errno=%d"
+ "%@: getxattr(%@, %@) missing attribute"
+ "%@: inputIndexArray[%u]=%u >= model.numInputs=%u"
+ "%@: lookupKey is nil or empty!"
+ "%@: nothing to reclaim at %@ : error=%@"
+ "%@: outputIndexArray[%u]=%u >= model.numOutputs=%u"
+ "%@: removeItemAtPath existed=%d ok=%d elapsed_ms=%llu path=%@"
+ "%@: removed %lu of %lu entries from %@"
+ "%@: request failed validation r=%@"
+ "%@: scratchPadPath (%zu bytes) exceeds %zu, sending %@"
+ "%@: scratchPadPath (%zu bytes) is too long and host interface 0x%x cannot survive an unparseable program; not sending"
+ "%@: setxattr(%@, %@) failed : errno=%d"
+ "%@: shared cache hit key=%@, not sending"
+ "%@: shared cache miss key=%@, sending"
+ "%@: staging and published directories are on different file systems, asset transfer cannot be published atomically. staging=%@ published=%@"
+ "%@: uuid, function or scratchPadPath too long for the VM interface: uuid=%@ function=%@ scratchPadPath=%@"
+ "%@: waiting for in-flight transfer of assetTransferUUID=%@"
+ "%llu:%lld:%ld.%ld:%ld.%ld|"
+ "%s:%d MIL parse threw a non-standard exception"
+ "%s:%d MIL parse threw: %{public}s"
+ ".bundle"
+ ".trash"
+ "ANEFModelMutableClusterIndex"
+ "D"
+ "F"
+ "Program declares more inputs or outputs than the driver supports"
+ "Unable to get validationResult from host"
+ "_ANEIncrementalHash: update after hexString, ignoring %lu bytes"
+ "_ANEVirtualClient createCFDictionaryFromIOSurface : Couldn't create property list object : %{public}@"
+ "_ANEVirtualClient createCFDictionaryFromIOSurface : data (length %llu) is not a binary plist"
+ "_ANEVirtualClient createCFDictionaryFromIOSurface : dataLength %llu exceeds IOSurface alloc size %llu"
+ "_ANEVirtualClient createCFDictionaryFromIOSurface : dataLength is 0"
+ "_ANEVirtualClient createCFDictionaryFromIOSurface : parsed plist is not a dictionary"
+ "ane_disable_cache_equivalence"
+ "assetDigestForFileDigests: no digest for %@"
+ "assetManifestEmptyDirectories"
+ "assetManifestFiles"
+ "could not read error surface"
+ "could not unarchive error string: %@"
+ "equivalence.plist"
+ "error string decoded to nil"
+ "host reported evaluate failure (code %ld): %@"
+ "host wrote no error string"
+ "kANEAccessSeconds"
+ "no error surface provided"
+ "q24@?0@\"NSString\"8@\"NSString\"16"
+ "\xd1"
- "%@: BAD_ARGUMENT errorIOSurface is nil!"
- "%@: BAD_ARGUMENT errorLength is 0!"
- "%@: BEGIN assetExistsOnHost assetTransferUUID=%@"
- "%@: ERROR Failed to call assetExistsOnHost, could not write UUID to input buffer"
- "%@: ERROR failed to transferAssetsForModel, could not transfer directory at path=%@"
- "%@: ERROR failed to transferAssetsForModel, could not transfer file at path=%@"
- "%@: ERROR loadModelNewInstance failed, could not get complete name of .asset directory in path=%@!"
- "%@: ERROR loadModelNewInstance failed, get overWriteFileName from path=%@!"
- "%@: ERROR: inputPath '%@' is not under parent directory '%@'"
- "%@: For procedure=%u transferring weight=%u transferring weight file with size=%@ at path=%@"
- "%@: For procedure=%u weight=%u weight file already transferred at path=%@"
- "%@: Successfully transferred assets at path=%@"
- "%@: assetTransferUUID is nil!"
- "%@: inputIndexArray[%u]=%u >= lModel.numInputs=%u"
- "%@: outputIndexArray[%u]=%u >= lModel.numOutputs=%u"
- "Unable to get validationResult (host might be too old)"
- "_ANEVirtualClient createCFDictionaryFromIOSurface : Couldn't create CFDictionaryRef object"
```
