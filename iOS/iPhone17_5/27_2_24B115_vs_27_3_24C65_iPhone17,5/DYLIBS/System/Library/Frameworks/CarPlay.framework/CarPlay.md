## CarPlay

> `/System/Library/Frameworks/CarPlay.framework/CarPlay`

```diff

-552.7.1.0.0
-  __TEXT.__text: 0x70dbc
-  __TEXT.__objc_methlist: 0x9b48
+553.14.1.0.0
+  __TEXT.__text: 0x71a8c
+  __TEXT.__objc_methlist: 0x9be8
   __TEXT.__const: 0x562
-  __TEXT.__cstring: 0x5be6
-  __TEXT.__oslogstring: 0x3786
+  __TEXT.__cstring: 0x5cc6
+  __TEXT.__oslogstring: 0x37f6
   __TEXT.__gcc_except_tab: 0x934
   __TEXT.__constg_swiftt: 0x1f8
   __TEXT.__swift5_typeref: 0x13d

   __TEXT.__swift5_proto: 0x18
   __TEXT.__swift5_types: 0x14
   __TEXT.__swift5_fieldmd: 0x7c
-  __TEXT.__unwind_info: 0x1fa8
+  __TEXT.__unwind_info: 0x1fd8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1f50
+  __DATA_CONST.__const: 0x2010
   __DATA_CONST.__objc_classlist: 0x3e8
   __DATA_CONST.__objc_catlist: 0x48
   __DATA_CONST.__objc_protolist: 0x2f8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x4448
+  __DATA_CONST.__objc_selrefs: 0x4498
   __DATA_CONST.__objc_protorefs: 0x168
   __DATA_CONST.__objc_superrefs: 0x350
-  __DATA_CONST.__got: 0x878
-  __AUTH_CONST.__const: 0xbe8
-  __AUTH_CONST.__cfstring: 0x5840
-  __AUTH_CONST.__objc_const: 0x218a0
+  __DATA_CONST.__got: 0x888
+  __AUTH_CONST.__const: 0xc28
+  __AUTH_CONST.__cfstring: 0x58c0
+  __AUTH_CONST.__objc_const: 0x218f8
   __AUTH_CONST.__objc_intobj: 0xd8
   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__auth_got: 0x7b8
   __AUTH.__objc_data: 0x98
-  __DATA.__objc_ivar: 0xa44
-  __DATA.__data: 0x2110
-  __DATA.__bss: 0x5e0
+  __DATA.__objc_ivar: 0xa48
+  __DATA.__data: 0x2120
+  __DATA.__bss: 0x610
   __DATA.__common: 0x18
   __DATA_DIRTY.__objc_data: 0x2698
   __DATA_DIRTY.__data: 0x248

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 3401
-  Symbols:   6397
-  CStrings:  1120
+  Functions: 3422
+  Symbols:   6423
+  CStrings:  1129
 
Symbols:
+ +[CPListImageRowItemCondensedElement _setMaximumImageSize:]
+ +[CPListImageRowItemGridElement _setMaximumImageSize:]
+ +[CPListImageRowItemImageGridElement _setMaximumImageSize:]
+ +[CPListTemplate _setSupportsPlaybackConfirmationBlock:]
+ +[CPSessionConfiguration _setHostSupportsVideoPlayback:]
+ -[CPBarButton isSymbolImage]
+ -[CPBarButton setIsSymbolImage:]
+ -[CPNavigationManager _showRouteSharingPopoverIfNecessary]
+ -[CPTemplateApplicationDashboardScene _safeAreaInsetsForInterfaceOrientation:statusBarHidden:statusBarAxis:]
+ -[CPTemplateApplicationInstrumentClusterScene _safeAreaInsetsForInterfaceOrientation:statusBarHidden:statusBarAxis:]
+ -[CPTemplateApplicationScene _safeAreaInsetsForInterfaceOrientation:statusBarHidden:statusBarAxis:]
+ GCC_except_table108
+ GCC_except_table126
+ GCC_except_table140
+ GCC_except_table32
+ GCC_except_table40
+ GCC_except_table53
+ GCC_except_table62
+ GCC_except_table82
+ _CPAssertIfCurrentProcessHasMisconfiguredEntitlements
+ _OBJC_IVAR_$_CPBarButton._isSymbolImage
+ __OBJC_$_CLASS_METHODS_CPSessionConfiguration
+ ___58-[CPNavigationManager _showRouteSharingPopoverIfNecessary]_block_invoke
+ ___58-[CPNavigationManager _showRouteSharingPopoverIfNecessary]_block_invoke_2
+ ___66-[CPInterfaceController _configureTemplateProviderWithCompletion:]_block_invoke_11
+ ___66-[CPInterfaceController _configureTemplateProviderWithCompletion:]_block_invoke_12
+ ___66-[CPInterfaceController _configureTemplateProviderWithCompletion:]_block_invoke_13
+ ___95-[CPListTemplate listTemplateWithIdentifier:didSelectListItemWithIdentifier:completionHandler:]_block_invoke_2
+ ___96-[CPListTemplate listTemplateWithIdentifier:didSelectImageAtIndex:inImageRowItemWithIdentifier:]_block_invoke_2
+ ___96-[CPListTemplate listTemplateWithIdentifier:didSelectImageAtIndex:inImageRowItemWithIdentifier:]_block_invoke_3
+ ___block_descriptor_32_e8_v12?0B8l
+ ___block_descriptor_40_e8_32s_e19_B16?0"CRVehicle"8ls32l8
+ ___block_descriptor_48_e8_32bs40bs_e8_v12?0B8ls32l8s40l8
+ ___block_descriptor_48_e8_32s40s_e29_v24?0"NSArray"8"NSError"16ls32l8s40l8
+ ___block_descriptor_56_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
+ __hostSupportsVideoPlayback
+ __supportsPlaybackConfirmationBlock
- -[CPNavigationManager _showRouteSharingPopoverIfNecessaryForVehicle:]
- -[CPTemplateApplicationDashboardScene _safeAreaInsetsForInterfaceOrientation:statusBarHidden:]
- -[CPTemplateApplicationInstrumentClusterScene _safeAreaInsetsForInterfaceOrientation:statusBarHidden:]
- -[CPTemplateApplicationScene _safeAreaInsetsForInterfaceOrientation:statusBarHidden:]
- GCC_except_table105
- GCC_except_table120
- GCC_except_table135
- GCC_except_table28
- GCC_except_table31
- GCC_except_table52
- GCC_except_table61
CStrings:
+ "-[CPNavigationManager _showRouteSharingPopoverIfNecessary]_block_invoke_2"
+ "B16@?0@\"CRVehicle\"8"
+ "CPBarButtonIsSymbolImage"
+ "Error fetching vehicles for route sharing popover: %@"
+ "Server %@ playback confirmation block"
+ "Server %@ video playback"
+ "The combination of \"com.apple.developer.carplay-audio\" and \"com.apple.developer.carplay-video\" entitlements is no longer supported."
+ "does not support"
+ "supports"
+ "v24@?0@\"NSArray\"8@\"NSError\"16"
- "-[CPNavigationManager _showRouteSharingPopoverIfNecessaryForVehicle:]"
```
