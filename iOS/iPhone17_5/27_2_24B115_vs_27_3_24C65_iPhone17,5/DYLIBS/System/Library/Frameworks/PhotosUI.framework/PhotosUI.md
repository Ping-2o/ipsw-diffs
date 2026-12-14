## PhotosUI

> `/System/Library/Frameworks/PhotosUI.framework/PhotosUI`

```diff

-916.57.153.0.0
-  __TEXT.__text: 0x46b90
-  __TEXT.__objc_methlist: 0x401c
-  __TEXT.__const: 0x30c8
-  __TEXT.__constg_swiftt: 0xe04
-  __TEXT.__swift5_typeref: 0xd1a
-  __TEXT.__swift5_reflstr: 0xbe1
-  __TEXT.__swift5_fieldmd: 0xcc0
-  __TEXT.__swift5_builtin: 0x168
-  __TEXT.__swift5_assocty: 0x348
-  __TEXT.__cstring: 0x4d63
-  __TEXT.__oslogstring: 0x1449
-  __TEXT.__swift5_capture: 0x5a0
-  __TEXT.__swift5_proto: 0x1a0
-  __TEXT.__swift5_types: 0x128
-  __TEXT.__swift_as_entry: 0x34
-  __TEXT.__swift_as_cont: 0x3c
+922.0.105.0.0
+  __TEXT.__text: 0x49938
+  __TEXT.__objc_methlist: 0x41cc
+  __TEXT.__const: 0x2fa8
+  __TEXT.__constg_swiftt: 0xe5c
+  __TEXT.__swift5_typeref: 0xd66
+  __TEXT.__swift5_builtin: 0x140
+  __TEXT.__swift5_reflstr: 0xce6
+  __TEXT.__swift5_fieldmd: 0xd60
+  __TEXT.__swift5_assocty: 0x300
+  __TEXT.__swift5_proto: 0x184
+  __TEXT.__swift5_types: 0x124
+  __TEXT.__cstring: 0x5095
+  __TEXT.__oslogstring: 0x1665
+  __TEXT.__swift5_capture: 0x608
+  __TEXT.__swift_as_entry: 0x38
+  __TEXT.__swift_as_ret: 0xc
+  __TEXT.__swift_as_cont: 0x40
   __TEXT.__swift5_protos: 0xc
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__swift_as_ret: 0xc
-  __TEXT.__gcc_except_tab: 0x290
-  __TEXT.__unwind_info: 0x1a58
-  __TEXT.__eh_frame: 0x8b4
+  __TEXT.__gcc_except_tab: 0x294
+  __TEXT.__unwind_info: 0x1b98
+  __TEXT.__eh_frame: 0x974
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xd70
-  __DATA_CONST.__objc_classlist: 0x238
+  __DATA_CONST.__const: 0xe38
+  __DATA_CONST.__objc_classlist: 0x240
   __DATA_CONST.__objc_catlist: 0x18
-  __DATA_CONST.__objc_protolist: 0x250
+  __DATA_CONST.__objc_protolist: 0x240
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2248
-  __DATA_CONST.__objc_protorefs: 0x108
-  __DATA_CONST.__objc_superrefs: 0x100
+  __DATA_CONST.__objc_selrefs: 0x22f8
+  __DATA_CONST.__objc_protorefs: 0x100
+  __DATA_CONST.__objc_superrefs: 0x108
   __DATA_CONST.__objc_arraydata: 0x20
   __DATA_CONST.__got: 0x688
-  __AUTH_CONST.__const: 0x2358
-  __AUTH_CONST.__cfstring: 0x22e0
-  __AUTH_CONST.__objc_const: 0x7368
+  __AUTH_CONST.__const: 0x24b0
+  __AUTH_CONST.__cfstring: 0x23a0
+  __AUTH_CONST.__objc_const: 0x7608
   __AUTH_CONST.__objc_intobj: 0x60
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0xb98
-  __AUTH.__objc_data: 0x2110
+  __AUTH_CONST.__auth_got: 0xbd0
+  __AUTH.__objc_data: 0x2200
   __AUTH.__data: 0x808
-  __DATA.__objc_ivar: 0x33c
-  __DATA.__data: 0x1d68
+  __DATA.__objc_ivar: 0x350
+  __DATA.__data: 0x1d80
+  __DATA.__bss: 0x2eb0
   __DATA.__common: 0x241
-  __DATA.__bss: 0x3230
   __DATA_DIRTY.__objc_data: 0x1e0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/swift/libswift_DarwinFoundation1.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 3096
-  Symbols:   3042
-  CStrings:  574
+  Functions: 3257
+  Symbols:   3103
+  CStrings:  600
 
Symbols:
+ +[PHPickerAspectRatio deviceAspectRatio]
+ +[PHPickerAspectRatio supportsSecureCoding]
+ +[PHPickerFilter landscapeAspectRatioFilter]
+ +[PHPickerFilter portraitAspectRatioFilter]
+ -[PHPickerAspectRatio _aspectRatio]
+ -[PHPickerAspectRatio _initWithAspectRatio:]
+ -[PHPickerAspectRatio copyWithZone:]
+ -[PHPickerAspectRatio encodeWithCoder:]
+ -[PHPickerAspectRatio hash]
+ -[PHPickerAspectRatio initWithAspectRatio:]
+ -[PHPickerAspectRatio initWithCoder:]
+ -[PHPickerAspectRatio init]
+ -[PHPickerAspectRatio isEqual:]
+ -[PHPickerConfiguration _setTertiaryButtonType:]
+ -[PHPickerConfiguration _tertiaryButtonType]
+ -[PHPickerConfiguration aspectRatio]
+ -[PHPickerConfiguration containerIdentifier]
+ -[PHPickerConfiguration primaryButtonType]
+ -[PHPickerConfiguration secondaryButtonType]
+ -[PHPickerConfiguration setAspectRatio:]
+ -[PHPickerConfiguration setContainerIdentifier:]
+ -[PHPickerConfiguration setPrimaryButtonType:]
+ -[PHPickerConfiguration setSecondaryButtonType:]
+ -[PHPickerResult requestThumbnailImageURLForPreferredSize:resultHandler:]
+ -[PHPickerSearchText prefersAutomaticFocus]
+ -[PHPickerSearchText setPrefersAutomaticFocus:]
+ -[PHPickerUpdateConfiguration _didSetTertiaryButtonType]
+ -[PHPickerUpdateConfiguration _setTertiaryButtonType:]
+ -[PHPickerUpdateConfiguration _tertiaryButtonType]
+ -[PHPickerUpdateConfiguration containerIdentifier]
+ -[PHPickerUpdateConfiguration primaryButtonType]
+ -[PHPickerUpdateConfiguration secondaryButtonType]
+ -[PHPickerUpdateConfiguration setContainerIdentifier:]
+ -[PHPickerUpdateConfiguration setPrimaryButtonType:]
+ -[PHPickerUpdateConfiguration setSecondaryButtonType:]
+ GCC_except_table100
+ GCC_except_table19
+ GCC_except_table3
+ GCC_except_table519
+ GCC_except_table52
+ GCC_except_table529
+ GCC_except_table532
+ GCC_except_table534
+ GCC_except_table701
+ GCC_except_table792
+ GCC_except_table797
+ GCC_except_table801
+ GCC_except_table805
+ GCC_except_table982
+ _OBJC_CLASS_$_PHPickerAspectRatio
+ _OBJC_IVAR_$_PHPickerAspectRatio.__aspectRatio
+ _OBJC_IVAR_$_PHPickerConfiguration.__tertiaryButtonType
+ _OBJC_IVAR_$_PHPickerConfiguration._aspectRatio
+ _OBJC_IVAR_$_PHPickerConfiguration._containerIdentifier
+ _OBJC_IVAR_$_PHPickerConfiguration._primaryButtonType
+ _OBJC_IVAR_$_PHPickerConfiguration._secondaryButtonType
+ _OBJC_IVAR_$_PHPickerSearchText._prefersAutomaticFocus
+ _OBJC_IVAR_$_PHPickerUpdateConfiguration.__didSetTertiaryButtonType
+ _OBJC_IVAR_$_PHPickerUpdateConfiguration.__tertiaryButtonType
+ _OBJC_IVAR_$_PHPickerUpdateConfiguration._containerIdentifier
+ _OBJC_IVAR_$_PHPickerUpdateConfiguration._primaryButtonType
+ _OBJC_IVAR_$_PHPickerUpdateConfiguration._secondaryButtonType
+ _OBJC_METACLASS_$_PHPickerAspectRatio
+ _OUTLINED_FUNCTION_100
+ _OUTLINED_FUNCTION_91
+ _OUTLINED_FUNCTION_92
+ _OUTLINED_FUNCTION_93
+ _OUTLINED_FUNCTION_94
+ _OUTLINED_FUNCTION_95
+ _OUTLINED_FUNCTION_96
+ _OUTLINED_FUNCTION_97
+ _OUTLINED_FUNCTION_98
+ _OUTLINED_FUNCTION_99
+ _PHPhotosUIErrorDomain
+ _PLCurrentLibraryLogTag
+ __INSTANCE_METHODS__TtC8PhotosUIP33_E2E20DF4EAC1FCE07E5336962A6E0BEF23_PHPickerOverlayStorage
+ __OBJC_$_CLASS_METHODS_PHPickerAspectRatio
+ __OBJC_$_CLASS_PROP_LIST_PHPickerAspectRatio
+ __OBJC_$_INSTANCE_METHODS_PHPickerAspectRatio
+ __OBJC_$_INSTANCE_VARIABLES_PHPickerAspectRatio
+ __OBJC_$_PROP_LIST_PHPickerAspectRatio
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_PHPickerViewControllerDelegate
+ __OBJC_CLASS_PROTOCOLS_$_PHPickerAspectRatio
+ __OBJC_CLASS_RO_$_PHPickerAspectRatio
+ __OBJC_METACLASS_RO_$_PHPickerAspectRatio
+ __PROTOCOLS__TtC8PhotosUIP33_E2E20DF4EAC1FCE07E5336962A6E0BEF23_PHPickerOverlayStorage
+ ___73-[PHPickerResult requestThumbnailImageURLForPreferredSize:resultHandler:]_block_invoke
+ ___swift_memcpy137_8
+ ___swift_memcpy608_8
+ __swiftEmptyDictionarySingleton
+ _associated conformance 8PhotosUI19PHPickerAspectRatioVSHAASQ
+ _dynamic_cast_existential_1_conditional
+ _swift_conformsToProtocol2
+ _symbolic SiSgSg
+ _symbolic So19PHPickerAspectRatioC
+ _symbolic _____ 8PhotosUI19PHPickerAspectRatioV
+ _symbolic _____ 8PhotosUI23_PHPickerOverlayStorage33_E2E20DF4EAC1FCE07E5336962A6E0BEFLLC15PrivateDelegateV
+ _symbolic _____Sg 8PhotosUI23_PHPickerOverlayStorage33_E2E20DF4EAC1FCE07E5336962A6E0BEFLLC15PrivateDelegateV
+ _symbolic _____yS2SG s18_DictionaryStorageC
+ _symbolic _____ySS_SSSgtG s23_ContiguousArrayStorageC
+ _symbolic _____ySSypG s18_DictionaryStorageC
+ _symbolic ySo22PHPickerViewControllerCScMYcc
+ _symbolic yXlSgXw
+ _type_layout_string 8PhotosUI19PHPickerAspectRatioV
+ _type_layout_string 8PhotosUI23_PHPickerOverlayStorage33_E2E20DF4EAC1FCE07E5336962A6E0BEFLLC15PrivateDelegateV
- +[_PHPickerAspectRatio supportsSecureCoding]
- -[_PHPickerAspectRatio encodeWithCoder:]
- -[_PHPickerAspectRatio initWithCoder:]
- GCC_except_table157
- GCC_except_table368
- GCC_except_table399
- GCC_except_table404
- GCC_except_table408
- GCC_except_table412
- GCC_except_table430
- GCC_except_table500
- GCC_except_table523
- GCC_except_table880
- GCC_except_table890
- GCC_except_table893
- GCC_except_table895
- GCC_except_table974
- _OBJC_IVAR_$_PHPickerConfiguration.__aspectRatio
- _OBJC_IVAR_$_PHPickerConfiguration.__containerIdentifier
- _OBJC_IVAR_$_PHPickerConfiguration.__primaryButtonType
- _OBJC_IVAR_$_PHPickerConfiguration.__secondaryButtonType
- _OBJC_IVAR_$_PHPickerUpdateConfiguration.__containerIdentifier
- _OBJC_IVAR_$_PHPickerUpdateConfiguration.__primaryButtonType
- _OBJC_IVAR_$_PHPickerUpdateConfiguration.__secondaryButtonType
- _PHLocalIdentifiersErrorKey
- __OBJC_$_INSTANCE_METHODS__TtC8PhotosUIP33_E2E20DF4EAC1FCE07E5336962A6E0BEF23_PHPickerOverlayStorage(PhotosUI)
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_PHPickerViewControllerDelegate_Private
- __OBJC_$_PROTOCOL_METHOD_TYPES_PHPickerViewControllerDelegate_Private
- __OBJC_$_PROTOCOL_REFS_PHPickerViewControllerDelegate_Private
- __OBJC_CLASS_PROTOCOLS_$__TtC8PhotosUIP33_E2E20DF4EAC1FCE07E5336962A6E0BEF23_PHPickerOverlayStorage(PhotosUI)
- __OBJC_LABEL_PROTOCOL_$_PHPickerViewControllerDelegate_Private
- __OBJC_PROTOCOL_$_PHPickerViewControllerDelegate_Private
- ___74-[PHPickerResult _requestThumbnailImageURLForPreferredSize:resultHandler:]_block_invoke
- ___swift_memcpy144_8
- ___swift_memcpy632_8
- _associated conformance 8PhotosUI8PVSErrorO18SanitizedErrorCodeOSHAASQ
- _associated conformance So26_PHPickerPrimaryButtonTypeVSHSCSQ
- _associated conformance So28_PHPickerSecondaryButtonTypeVSHSCSQ
- _symbolic _____ 8PhotosUI8PVSErrorO18SanitizedErrorCodeO
- _symbolic _____ So26_PHPickerPrimaryButtonTypeV
- _symbolic _____ So28_PHPickerSecondaryButtonTypeV
- _symbolic _____Sg So26_PHPickerPrimaryButtonTypeV
- _symbolic _____Sg So28_PHPickerSecondaryButtonTypeV
- _symbolic _____ySSypG s17_NativeDictionaryV
CStrings:
+ "%K < %K"
+ "%{public}s%s Error %@"
+ "%{public}s%s Unable to copy data with error: %@"
+ "%{public}s%s Unable to copy from %@ to %@ %@"
+ "%{public}s%s Unable to create crop rect %@"
+ "%{public}s%s Unable to create debug sidecar files %@"
+ "%{public}s%s Unable to create edited image %@"
+ "%{public}s%s Unable to create fullScreenImage %@"
+ "%{public}s%s Unable to create image %@"
+ "%{public}s%s Unable to create live photo - %@"
+ "%{public}sCan't find item provider representation for the progress URL."
+ "%{public}sCan't find progress URL or its sandbox extension token."
+ "%{public}sCopied to URL (%@) (loadInPlaceFileRepresentationForTypeIdentifier:)"
+ "%{public}sCopying URL (%@) because (old SDK: %ld, explicit: %ld) (loadInPlaceFileRepresentationForTypeIdentifier:)"
+ "%{public}sCouldn't present cloud sync controls; view controller is nil."
+ "%{public}sError getting synchronous remote object proxy: %@"
+ "%{public}sFailed to access application key window, unable to present library picker"
+ "%{public}sFailed to access application top most view controller, unable to present library picker"
+ "%{public}sFailed to determine root view controller"
+ "%{public}sIgnored progress updates for local progress (%@) because it's already cancelled."
+ "%{public}sLimited library picker done"
+ "%{public}sLimited library picker requires PHAuthorizationStatusLimited"
+ "%{public}sNo matching local progress is found for remote progress (%@) with UUID (%@)."
+ "%{public}sPHPickerViewControllerDelegate doesn't respond to picker:didFinishPicking:"
+ "%{public}sPUPhotosFileProviderItemProvider: loadDataRepresentationForTypeIdentifier: %@"
+ "%{public}sPUPhotosFileProviderItemProvider: loadFileRepresentationForTypeIdentifier: %@"
+ "%{public}sPUPhotosFileProviderItemProvider: loadInPlaceFileRepresentationForTypeIdentifier: %@"
+ "%{public}sPUPhotosFileProviderItemProvider: loadObjectOfClass: %@"
+ "%{public}sPUPickerAssetMediaSubtypeFilter: invalid filter type: %ld"
+ "%{public}sPUPickerAssetMediaTypeFilter: invalid media type: %ld"
+ "%{public}sPUPickerAssetPlaybackStyleFilter: invalid playback style: %ld"
+ "%{public}sPUPickerCompoundFilter: invalid filter type: %ld"
+ "%{public}sPUPickerCompoundFilter: invalid subfilter: %@"
+ "%{public}sPUPickerCompoundFilter: invalid subfilters count: %lu"
+ "%{public}sPUPickerGroupsPeopleQuantityFilter: invalid member count range: [%ld, %ld]"
+ "%{public}sPUPickerItemIdentifiersFilter: invalid asset identifier count: %ld"
+ "%{public}sPUPickerOtherFilter: invalid filter type: %ld"
+ "%{public}sPreparing to show limited library picker"
+ "%{public}sPresented limited library dismissed"
+ "%{public}sPresented limited library picker"
+ "%{public}sReceived invalid object (%@) or keypath (%@) for the progress context."
+ "%{public}sShowing picker unavailable UI (reason: %@) with error: %@"
+ "%{public}sShowing picker unavailable UI (updated) (reason: %@) with error: %@"
+ "%{public}s[Limited Library Picker] picker: %@ didFinishPicking: %@"
+ "%{public}s[Limited Library Picker] presentationControllerDidDismiss: %@"
+ "%{public}sloadInPlaceFileRepresentationForTypeIdentifier: is not supported. Use loadFileRepresentationForTypeIdentifier: instead."
+ "%{public}slower selection limit is negative"
+ "%{public}sprimary button type is negative"
+ "%{public}ssecondary button type is negative"
+ "%{public}sselection limit is negative"
+ "%{public}stertiary button type is negative"
+ "-[PHPickerAspectRatio initWithAspectRatio:]"
+ "-[PHPickerAspectRatio init]"
+ "-[PHPickerAspectRatio isEqual:]"
+ "-[PHPickerResult requestThumbnailImageURLForPreferredSize:resultHandler:]"
+ "PHOTOSUI_ERROR_ASSET_COLLECTION_CREATION_FAILED"
+ "PHOTOSUI_ERROR_ASSET_COLLECTION_NOT_FOUND"
+ "PHOTOSUI_ERROR_ASSET_COLLECTION_NOT_WRITABLE"
+ "PHOTOSUI_ERROR_ICLOUD_PHOTOS_NOT_ENABLED"
+ "PHOTOSUI_ERROR_SHARED_ALBUM_MIGRATION_IN_PROGRESS"
+ "PHPhotosUIErrorDomain"
+ "PHPickerConfigurationCoderTertiaryButtonTypeKey"
+ "PHPickerSearchTextPrefersAutomaticFocusKey"
+ "PHPickerUpdateConfigurationCoderDidSetTertiaryButtonTypeKey"
+ "PHPickerUpdateConfigurationCoderTertiaryButtonTypeKey"
+ "S\""
+ "aA(3"
+ "collectionCreationFailed"
+ "collectionIsMigrating("
+ "collectionNotFound("
+ "collectionNotWritable("
+ "com.apple.PhotosUIPrivate"
+ "configuration._tertiaryButtonType >= 0"
+ "configuration.primaryButtonType >= 0"
+ "configuration.secondaryButtonType >= 0"
+ "iCloudPhotosNotEnabled"
+ "nilAssetCollectionType"
+ "nilPhotoKitObject("
+ "presenting the scene failed: "
+ "unavailableSystemPhotoLibrary"
+ "unknownAssetCollectionType"
+ "unsupportedPlatform"
- "%s Error %@"
- "%s Unable to copy data with error: %@"
- "%s Unable to copy from %@ to %@ %@"
- "%s Unable to create crop rect %@"
- "%s Unable to create debug sidecar files %@"
- "%s Unable to create edited image %@"
- "%s Unable to create fullScreenImage %@"
- "%s Unable to create image %@"
- "%s Unable to create live photo - %@"
- "-[PHPickerResult _requestThumbnailImageURLForPreferredSize:resultHandler:]"
- "CFBundleDisplayName"
- "Can't find item provider representation for the progress URL."
- "Can't find progress URL or its sandbox extension token."
- "Copied to URL (%@) (loadInPlaceFileRepresentationForTypeIdentifier:)"
- "Copying URL (%@) because (old SDK: %ld, explicit: %ld) (loadInPlaceFileRepresentationForTypeIdentifier:)"
- "Couldn't present cloud sync controls; view controller is nil."
- "Error getting synchronous remote object proxy: %@"
- "Failed to access application key window, unable to present library picker"
- "Failed to access application top most view controller, unable to present library picker"
- "Failed to determine root view controller"
- "Ignored progress updates for local progress (%@) because it's already cancelled."
- "Limited library picker done"
- "Limited library picker requires PHAuthorizationStatusLimited"
- "No matching local progress is found for remote progress (%@) with UUID (%@)."
- "PHPickerViewControllerDelegate doesn't respond to picker:didFinishPicking:"
- "PUPhotosFileProviderItemProvider: loadDataRepresentationForTypeIdentifier: %@"
- "PUPhotosFileProviderItemProvider: loadFileRepresentationForTypeIdentifier: %@"
- "PUPhotosFileProviderItemProvider: loadInPlaceFileRepresentationForTypeIdentifier: %@"
- "PUPhotosFileProviderItemProvider: loadObjectOfClass: %@"
- "PUPickerAssetMediaSubtypeFilter: invalid filter type: %ld"
- "PUPickerAssetMediaTypeFilter: invalid media type: %ld"
- "PUPickerAssetPlaybackStyleFilter: invalid playback style: %ld"
- "PUPickerCompoundFilter: invalid filter type: %ld"
- "PUPickerCompoundFilter: invalid subfilter: %@"
- "PUPickerCompoundFilter: invalid subfilters count: %lu"
- "PUPickerGroupsPeopleQuantityFilter: invalid member count range: [%ld, %ld]"
- "PUPickerItemIdentifiersFilter: invalid asset identifier count: %ld"
- "PUPickerOtherFilter: invalid filter type: %ld"
- "Preparing to show limited library picker"
- "Presented limited library dismissed"
- "Presented limited library picker"
- "QEW"
- "Received invalid object (%@) or keypath (%@) for the progress context."
- "Showing picker unavailable UI (reason: %@) with error: %@"
- "Showing picker unavailable UI (updated) (reason: %@) with error: %@"
- "The target shared album is currently migrating. Operation not allowed."
- "User does not have permission to add content to the shared album with identifier: "
- "[Limited Library Picker] picker: %@ didFinishPicking: %@"
- "[Limited Library Picker] presentationControllerDidDismiss: %@"
- "configuration._primaryButtonType >= 0"
- "configuration._secondaryButtonType >= 0"
- "loadInPlaceFileRepresentationForTypeIdentifier: is not supported. Use loadFileRepresentationForTypeIdentifier: instead."
- "lower selection limit is negative"
- "primary button type is negative"
- "secondary button type is negative"
- "selection limit is negative"
```
