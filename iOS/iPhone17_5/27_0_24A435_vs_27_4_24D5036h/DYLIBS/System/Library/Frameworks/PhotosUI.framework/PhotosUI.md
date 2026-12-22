## PhotosUI

> `/System/Library/Frameworks/PhotosUI.framework/PhotosUI`

```diff

-912.0.235.0.0
-  __TEXT.__text: 0x432a0
-  __TEXT.__objc_methlist: 0x3ec4
-  __TEXT.__const: 0x3018
-  __TEXT.__constg_swiftt: 0xd8c
-  __TEXT.__swift5_typeref: 0xc28
-  __TEXT.__swift5_reflstr: 0xb71
-  __TEXT.__swift5_fieldmd: 0xc40
-  __TEXT.__swift5_builtin: 0x168
-  __TEXT.__swift5_assocty: 0x348
-  __TEXT.__cstring: 0x4cc4
-  __TEXT.__oslogstring: 0x120c
-  __TEXT.__swift5_capture: 0x4c0
-  __TEXT.__swift5_proto: 0x1a0
-  __TEXT.__swift5_types: 0x120
-  __TEXT.__swift_as_entry: 0x2c
-  __TEXT.__swift_as_cont: 0x28
+930.0.120.0.0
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
-  __TEXT.__swift_as_ret: 0x4
-  __TEXT.__gcc_except_tab: 0x290
-  __TEXT.__unwind_info: 0x1980
-  __TEXT.__eh_frame: 0x73c
+  __TEXT.__gcc_except_tab: 0x294
+  __TEXT.__unwind_info: 0x1b98
+  __TEXT.__eh_frame: 0x974
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xd70
-  __DATA_CONST.__objc_classlist: 0x228
+  __DATA_CONST.__const: 0xe38
+  __DATA_CONST.__objc_classlist: 0x240
   __DATA_CONST.__objc_catlist: 0x18
-  __DATA_CONST.__objc_protolist: 0x238
+  __DATA_CONST.__objc_protolist: 0x240
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2160
+  __DATA_CONST.__objc_selrefs: 0x22f8
   __DATA_CONST.__objc_protorefs: 0x100
-  __DATA_CONST.__objc_superrefs: 0xf8
+  __DATA_CONST.__objc_superrefs: 0x108
   __DATA_CONST.__objc_arraydata: 0x20
-  __DATA_CONST.__got: 0x620
-  __AUTH_CONST.__const: 0x2180
-  __AUTH_CONST.__cfstring: 0x2240
-  __AUTH_CONST.__objc_const: 0x6fb8
+  __DATA_CONST.__got: 0x688
+  __AUTH_CONST.__const: 0x24b0
+  __AUTH_CONST.__cfstring: 0x23a0
+  __AUTH_CONST.__objc_const: 0x7608
   __AUTH_CONST.__objc_intobj: 0x60
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0xa40
-  __AUTH.__objc_data: 0x20a8
-  __AUTH.__data: 0x738
-  __DATA.__objc_ivar: 0x31c
-  __DATA.__data: 0x1bf8
+  __AUTH_CONST.__auth_got: 0xbd0
+  __AUTH.__objc_data: 0x2200
+  __AUTH.__data: 0x808
+  __DATA.__objc_ivar: 0x350
+  __DATA.__data: 0x1d80
+  __DATA.__bss: 0x2eb0
   __DATA.__common: 0x241
-  __DATA.__bss: 0x3220
-  __DATA_DIRTY.__objc_data: 0xf0
+  __DATA_DIRTY.__objc_data: 0x1e0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics
   - /System/Library/Frameworks/CoreLocation.framework/CoreLocation
   - /System/Library/Frameworks/CoreMedia.framework/CoreMedia
   - /System/Library/Frameworks/CoreServices.framework/CoreServices
   - /System/Library/Frameworks/Foundation.framework/Foundation
+  - /System/Library/Frameworks/IOSurface.framework/IOSurface
   - /System/Library/Frameworks/ImageIO.framework/ImageIO
   - /System/Library/Frameworks/Photos.framework/Photos
   - /System/Library/Frameworks/QuartzCore.framework/QuartzCore
+  - /System/Library/Frameworks/SwiftUI.framework/SwiftUI
   - /System/Library/Frameworks/UIKit.framework/UIKit
   - /System/Library/Frameworks/UniformTypeIdentifiers.framework/UniformTypeIdentifiers
   - /System/Library/Frameworks/_LocationEssentials.framework/_LocationEssentials

   - /usr/lib/swift/libswift_DarwinFoundation1.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 5D96FFB5-C0F5-3B5E-A108-A7FC32011CE8
-  Functions: 3007
-  Symbols:   2945
-  CStrings:  559
+  UUID: FBEAC73A-09B1-3270-B599-F45EFB76DBDD
+  Functions: 3257
+  Symbols:   3103
+  CStrings:  600
 
Symbols:
+ +[PHPickerAspectRatio deviceAspectRatio]
+ +[PHPickerAspectRatio supportsSecureCoding]
+ +[PHPickerFilter landscapeAspectRatioFilter]
+ +[PHPickerFilter portraitAspectRatioFilter]
+ +[PVSAdjustedImageSurface supportsBSXPCSecureCoding]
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
+ -[PVSAdjustedImageSurface .cxx_destruct]
+ -[PVSAdjustedImageSurface allocationSize]
+ -[PVSAdjustedImageSurface createImage]
+ -[PVSAdjustedImageSurface dealloc]
+ -[PVSAdjustedImageSurface encodeWithBSXPCCoder:]
+ -[PVSAdjustedImageSurface height]
+ -[PVSAdjustedImageSurface holdSurfaceInUse]
+ -[PVSAdjustedImageSurface initWithBSXPCCoder:]
+ -[PVSAdjustedImageSurface initWithImage:]
+ -[PVSAdjustedImageSurface initWithSurface:width:height:bitsPerComponent:bitsPerPixel:bitmapInfo:colorSpaceData:]
+ -[PVSAdjustedImageSurface width]
+ -[_PHPickerSuggestionGroup sortsAssetsByCaptureDate]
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
+ _CGColorSpaceCopyPropertyList
+ _CGColorSpaceCreateWithPropertyList
+ _CGColorSpaceRelease
+ _CGContextRelease
+ _CGIOSurfaceContextCreate
+ _CGIOSurfaceContextCreateImageReference
+ _CGImageGetBitmapInfo
+ _CGImageGetBitsPerComponent
+ _CGImageGetBitsPerPixel
+ _CGImageGetColorSpace
+ _CGImageGetHeight
+ _CGImageGetImageProvider
+ _CGImageGetProperty
+ _CGImageGetWidth
+ _CGImageProviderCopyIOSurface
+ _IOSurfaceCreateXPCObject
+ _IOSurfaceGetAllocSize
+ _IOSurfaceGetBytesPerElement
+ _IOSurfaceGetHeight
+ _IOSurfaceGetPlaneCount
+ _IOSurfaceGetWidth
+ _IOSurfaceLookupFromXPCObject
+ _OBJC_CLASS_$_NSPropertyListSerialization
+ _OBJC_CLASS_$_PHAssetCollection
+ _OBJC_CLASS_$_PHPickerAspectRatio
+ _OBJC_CLASS_$_PVSAdjustedImageSurface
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
+ _OBJC_IVAR_$_PVSAdjustedImageSurface._bitmapInfo
+ _OBJC_IVAR_$_PVSAdjustedImageSurface._bitsPerComponent
+ _OBJC_IVAR_$_PVSAdjustedImageSurface._bitsPerPixel
+ _OBJC_IVAR_$_PVSAdjustedImageSurface._colorSpaceData
+ _OBJC_IVAR_$_PVSAdjustedImageSurface._height
+ _OBJC_IVAR_$_PVSAdjustedImageSurface._holdsUseCount
+ _OBJC_IVAR_$_PVSAdjustedImageSurface._surface
+ _OBJC_IVAR_$_PVSAdjustedImageSurface._width
+ _OBJC_METACLASS_$_PHPickerAspectRatio
+ _OBJC_METACLASS_$_PVSAdjustedImageSurface
+ _OBJC_METACLASS_$__TtC8PhotosUIP33_86A8A7AFB2E6C51099EC2C34AF71B0F629SceneHostingDelegateForwarder
+ _OUTLINED_FUNCTION_100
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
+ _PVSAdjustedImageSurfaceLog
+ _PVSAdjustedImageSurfaceLog.log
+ _PVSAdjustedImageSurfaceLog.onceToken
+ __DATA__TtC8PhotosUIP33_86A8A7AFB2E6C51099EC2C34AF71B0F629SceneHostingDelegateForwarder
+ __INSTANCE_METHODS__TtC8PhotosUIP33_86A8A7AFB2E6C51099EC2C34AF71B0F629SceneHostingDelegateForwarder
+ __INSTANCE_METHODS__TtC8PhotosUIP33_E2E20DF4EAC1FCE07E5336962A6E0BEF23_PHPickerOverlayStorage
+ __IVARS__TtC8PhotosUIP33_86A8A7AFB2E6C51099EC2C34AF71B0F629SceneHostingDelegateForwarder
+ __METACLASS_DATA__TtC8PhotosUIP33_86A8A7AFB2E6C51099EC2C34AF71B0F629SceneHostingDelegateForwarder
+ __OBJC_$_CLASS_METHODS_PHPickerAspectRatio
+ __OBJC_$_CLASS_METHODS_PVSAdjustedImageSurface
+ __OBJC_$_CLASS_PROP_LIST_PHPickerAspectRatio
+ __OBJC_$_INSTANCE_METHODS_PHPickerAspectRatio
+ __OBJC_$_INSTANCE_METHODS_PVSAdjustedImageSurface
+ __OBJC_$_INSTANCE_VARIABLES_PHPickerAspectRatio
+ __OBJC_$_INSTANCE_VARIABLES_PVSAdjustedImageSurface
+ __OBJC_$_PROP_LIST_PHPickerAspectRatio
+ __OBJC_$_PROP_LIST_PVSAdjustedImageSurface
+ __OBJC_$_PROTOCOL_CLASS_METHODS_BSXPCSecureCoding
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_BSXPCSecureCoding
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_PHPickerViewControllerDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT__UISceneHostingControllerDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_BSXPCSecureCoding
+ __OBJC_$_PROTOCOL_METHOD_TYPES__UISceneHostingControllerDelegate
+ __OBJC_$_PROTOCOL_REFS_BSXPCSecureCoding
+ __OBJC_$_PROTOCOL_REFS__UISceneHostingControllerDelegate
+ __OBJC_CLASS_PROTOCOLS_$_PHPickerAspectRatio
+ __OBJC_CLASS_PROTOCOLS_$_PVSAdjustedImageSurface
+ __OBJC_CLASS_RO_$_PHPickerAspectRatio
+ __OBJC_CLASS_RO_$_PVSAdjustedImageSurface
+ __OBJC_LABEL_PROTOCOL_$_BSXPCSecureCoding
+ __OBJC_LABEL_PROTOCOL_$__UISceneHostingControllerDelegate
+ __OBJC_METACLASS_RO_$_PHPickerAspectRatio
+ __OBJC_METACLASS_RO_$_PVSAdjustedImageSurface
+ __OBJC_PROTOCOL_$_BSXPCSecureCoding
+ __OBJC_PROTOCOL_$__UISceneHostingControllerDelegate
+ __PROTOCOLS__TtC8PhotosUIP33_86A8A7AFB2E6C51099EC2C34AF71B0F629SceneHostingDelegateForwarder
+ __PROTOCOLS__TtC8PhotosUIP33_E2E20DF4EAC1FCE07E5336962A6E0BEF23_PHPickerOverlayStorage
+ ___73-[PHPickerResult requestThumbnailImageURLForPreferredSize:resultHandler:]_block_invoke
+ ___PVSAdjustedImageSurfaceLog_block_invoke
+ ___swift_closure_destructor.9Tm
+ ___swift_memcpy137_8
+ ___swift_memcpy608_8
+ __os_log_debug_impl
+ __swiftEmptyDictionarySingleton
+ __xpc_type_mach_send
+ _associated conformance 8PhotosUI19PHPickerAspectRatioVSHAASQ
+ _dynamic_cast_existential_1_conditional
+ _kCGImagePropertyIOSurface
+ _os_log_create
+ _swift_conformsToProtocol2
+ _swift_getEnumTagSinglePayloadGeneric
+ _swift_release_x9
+ _swift_retain_x24
+ _swift_storeEnumTagSinglePayloadGeneric
+ _symbolic Ieg_Sg
+ _symbolic Ig_
+ _symbolic ScTyyt_____GSg s5NeverO
+ _symbolic SiSgSg
+ _symbolic So19PHPickerAspectRatioC
+ _symbolic _____ 8PhotosUI19PHPickerAspectRatioV
+ _symbolic _____ 8PhotosUI22PVSAlbumConcreteClientC8AckState33_B69548FE8D3ECA73A31C3AFCE4B16FC0LLV
+ _symbolic _____ 8PhotosUI23_PHPickerOverlayStorage33_E2E20DF4EAC1FCE07E5336962A6E0BEFLLC15PrivateDelegateV
+ _symbolic _____ 8PhotosUI29SceneHostingDelegateForwarder33_86A8A7AFB2E6C51099EC2C34AF71B0F6LLC
+ _symbolic _____Sg 10Foundation4UUIDV
+ _symbolic _____Sg 8PhotosUI17PVSConcreteClientC
+ _symbolic _____Sg 8PhotosUI23_PHPickerOverlayStorage33_E2E20DF4EAC1FCE07E5336962A6E0BEFLLC15PrivateDelegateV
+ _symbolic _____SgXw 8PhotosUI17PVSConcreteClientC
+ _symbolic _____XDXMT 8PhotosUI23PVSClientViewControllerC
+ _symbolic _____yAAy_____y_____ACG_____G_____y_____GG 7SwiftUI15ModifiedContentV AA12ProgressViewV AA05EmptyF0V AA16_FlexFrameLayoutV AA24_BackgroundStyleModifierV AA5ColorV
+ _symbolic _____yS2SG s18_DictionaryStorageC
+ _symbolic _____ySS_SSSgtG s23_ContiguousArrayStorageC
+ _symbolic _____ySS_yptG s23_ContiguousArrayStorageC
+ _symbolic _____ySSypG s18_DictionaryStorageC
+ _symbolic _____y_____G 2os21OSAllocatedUnfairLockV 8PhotosUI22PVSAlbumConcreteClientC8AckState33_B69548FE8D3ECA73A31C3AFCE4B16FC0LLV
+ _symbolic _____y__________G s13ManagedBufferCsRi__rlE 8PhotosUI22PVSAlbumConcreteClientC8AckState33_B69548FE8D3ECA73A31C3AFCE4B16FC0LLV So16os_unfair_lock_sV
+ _symbolic _____y_____yABy_____y_____ADG_____G_____y_____GGG 7SwiftUI19UIHostingControllerC AA15ModifiedContentV AA12ProgressViewV AA05EmptyH0V AA16_FlexFrameLayoutV AA24_BackgroundStyleModifierV AA5ColorV
+ _symbolic _____y_____y_____ACG_____G 7SwiftUI15ModifiedContentV AA12ProgressViewV AA05EmptyF0V AA16_FlexFrameLayoutV
+ _symbolic ySo22PHPickerViewControllerCScMYcc
+ _symbolic yXlSgXw
+ _type_layout_string 8PhotosUI19PHPickerAspectRatioV
+ _type_layout_string 8PhotosUI23_PHPickerOverlayStorage33_E2E20DF4EAC1FCE07E5336962A6E0BEFLLC15PrivateDelegateV
- +[_PHPickerAspectRatio supportsSecureCoding]
- -[_PHPickerAspectRatio encodeWithCoder:]
- -[_PHPickerAspectRatio initWithCoder:]
- GCC_except_table157
- GCC_except_table354
- GCC_except_table385
- GCC_except_table390
- GCC_except_table394
- GCC_except_table398
- GCC_except_table416
- GCC_except_table486
- GCC_except_table509
- GCC_except_table865
- GCC_except_table875
- GCC_except_table878
- GCC_except_table880
- GCC_except_table959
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
- _symbolic Sd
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
+ "Adjusted image has no IOSurface behind it."
+ "Adjusted image has no color space that can be flattened for transport."
+ "Adjusted image is %ld bits per pixel but its surface is %zu bytes per element."
+ "Adjusted image is %ldx%ld but its surface is %zux%zu."
+ "Adjusted image reports %ld bits per component and %ld per pixel."
+ "Adjusted image's color space didn't survive transport."
+ "Adjusted image's surface has %zu planes."
+ "CoreGraphics won't read a %ldx%ld surface as %ld bits per pixel with bitmap info %u."
+ "Ignoring completion for already-dismissed album view content: %s."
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
+ "bitmapInfo"
+ "bitsPerComponent"
+ "bitsPerPixel"
+ "collectionCreationFailed"
+ "collectionIsMigrating("
+ "collectionNotFound("
+ "collectionNotWritable("
+ "colorSpace"
+ "com.apple.PhotosUIPrivate"
+ "configuration._tertiaryButtonType >= 0"
+ "configuration.primaryButtonType >= 0"
+ "configuration.secondaryButtonType >= 0"
+ "iCloudPhotosNotEnabled"
+ "nilAssetCollectionType"
+ "nilPhotoKitObject("
+ "presenting the scene failed: "
+ "surface"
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
