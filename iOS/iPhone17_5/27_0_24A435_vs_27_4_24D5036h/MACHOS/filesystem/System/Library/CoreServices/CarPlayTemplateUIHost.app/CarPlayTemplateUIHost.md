## CarPlayTemplateUIHost

> `/System/Library/CoreServices/CarPlayTemplateUIHost.app/CarPlayTemplateUIHost`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_protolist`
- `__DATA.__objc_ivar`
- `__DATA.__data`

```diff

-581.7.2.0.0
-  __TEXT.__text: 0xb2c8
-  __TEXT.__auth_stubs: 0x3e0
-  __TEXT.__objc_stubs: 0x26a0
-  __TEXT.__objc_methlist: 0x110c
-  __TEXT.__const: 0x38
-  __TEXT.__gcc_except_tab: 0x254
-  __TEXT.__objc_methname: 0x35ca
-  __TEXT.__oslogstring: 0xc52
-  __TEXT.__cstring: 0x5bf
-  __TEXT.__objc_classname: 0x29a
-  __TEXT.__objc_methtype: 0xbb2
-  __TEXT.__unwind_info: 0x308
-  __DATA_CONST.__const: 0x410
-  __DATA_CONST.__cfstring: 0x320
-  __DATA_CONST.__objc_classlist: 0x48
+593.2.0.0.0
+  __TEXT.__text: 0xb1c8
+  __TEXT.__auth_stubs: 0x3d0
+  __TEXT.__objc_stubs: 0x2880
+  __TEXT.__objc_methlist: 0x1224
+  __TEXT.__cstring: 0x59a
+  __TEXT.__const: 0x30
+  __TEXT.__objc_methname: 0x37d9
+  __TEXT.__oslogstring: 0xda9
+  __TEXT.__objc_classname: 0x2ed
+  __TEXT.__objc_methtype: 0xcd6
+  __TEXT.__gcc_except_tab: 0x1b8
+  __TEXT.__unwind_info: 0x300
+  __DATA_CONST.__const: 0x3c0
+  __DATA_CONST.__cfstring: 0x380
+  __DATA_CONST.__objc_classlist: 0x58
+  __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x70
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_protorefs: 0x18
-  __DATA_CONST.__objc_superrefs: 0x40
-  __DATA_CONST.__auth_got: 0x200
-  __DATA_CONST.__got: 0x1a8
-  __DATA.__objc_const: 0x3128
-  __DATA.__objc_selrefs: 0xd28
+  __DATA_CONST.__objc_superrefs: 0x48
+  __DATA_CONST.__auth_got: 0x1f8
+  __DATA_CONST.__got: 0x1b0
+  __DATA.__objc_const: 0x38f8
+  __DATA.__objc_selrefs: 0xdc0
   __DATA.__objc_ivar: 0x10c
-  __DATA.__objc_data: 0x2d0
+  __DATA.__objc_data: 0x370
   __DATA.__data: 0x540
-  __DATA.__bss: 0x108
+  __DATA.__bss: 0x11c
   - /System/Library/Frameworks/CarPlay.framework/CarPlay
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /System/Library/PrivateFrameworks/SpringBoardUIServices.framework/SpringBoardUIServices
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 272A811F-7E0C-3C30-B5CD-46A56F86805C
-  Functions: 323
-  Symbols:   129
-  CStrings:  802
+  UUID: E8854674-4C13-3BDA-9C8A-616042DAE588
+  Functions: 330
+  Symbols:   134
+  CStrings:  839
 
Symbols:
+ _CGRectGetHeight
+ _NSStringFromUIEdgeInsets
+ _OBJC_CLASS_$_CRSUIDashboardWidgetSceneSettings
+ _OBJC_CLASS_$_CRSUIProxyApplicationSceneSpecification
+ _OBJC_CLASS_$_CRSUITemplateInstrumentClusterSceneSpecification
+ _OBJC_CLASS_$_FBSSceneComponent
+ _OBJC_CLASS_$_FBSSceneExtension
+ _OBJC_CLASS_$_UIScene
+ _OBJC_METACLASS_$_FBSSceneComponent
+ _OBJC_METACLASS_$_FBSSceneExtension
+ _UIEdgeInsetsZero
- _OBJC_CLASS_$_CRSUIApplicationSceneSettingsDiffInspector
- _OBJC_CLASS_$_CRSUIProxyApplicationSceneSettings
- _UISceneDidDisconnectNotification
- __Block_object_dispose
- _objc_opt_new
- _objc_retain_x26
CStrings:
+ ","
+ "@\"CARTemplateUIAppEnvironment\""
+ "@\"CPSNavigationCardViewController\""
+ "@\"NSSet\"32@0:8@\"FBSScene\"16@\"NSSet\"24"
+ "@28@0:8@16B24"
+ "CARTemplateUIAppEnvironmentClientSceneComponent"
+ "CARTemplateUIAppEnvironmentDelegate"
+ "CARTemplateUIAppEnvironmentSceneExtension"
+ "CPSLayoutHelperViewDelegate"
+ "FBSSceneObserver"
+ "Failed to obtain environment for %{public}@"
+ "Map widget overlay insets: %{public}@ for %{public}@"
+ "No"
+ "Nothing playing, but %{public}@ has no overlay view controller to pop"
+ "Nothing playing; popping %{public}@ to its root template"
+ "Received scene without proxied application bundle identifier %@"
+ "Requesting now playing template for %{public}@"
+ "Should show map widget turn card: %{public}@ (view height: %{public}.1f)"
+ "T@\"<CARTemplateUIAppEnvironmentDelegate>\",&,N"
+ "T@\"CARTemplateUIAppEnvironment\",R,N"
+ "T@\"CARTemplateUIAppEnvironment\",R,N,V_environment"
+ "T@\"CPSNavigationCardViewController\",&,N,V_guidanceCardViewController"
+ "T{UIEdgeInsets=dddd},N,V_reportedOverlayInsets"
+ "Unable to install map widget turn card: no card for display %{public}@ on %{public}@"
+ "Unable to install map widget turn card: no display identifier for %{public}@"
+ "Yes"
+ "_environment"
+ "_guidanceCardMaximumHeight"
+ "_installMapWidgetGuidanceCard"
+ "_invalidateEnvironmentForBundleIdentifier:"
+ "_removeMapWidgetGuidanceCard"
+ "_reportedOverlayInsets"
+ "_sceneForFBSScene:"
+ "_sceneFrame"
+ "_updateMapWidgetGuidanceCardAvailableHeight"
+ "_updateMapWidgetOverlayInsetsForcingUpdate:"
+ "addLocalExtensions:"
+ "appEnvironmentDidActivate"
+ "appEnvironmentDidDeactivate"
+ "attachEstimatesViewController"
+ "availableHeightChangedTo:"
+ "clientComponents"
+ "clientScene"
+ "componentForExtension:ofClass:"
+ "constraintEqualToAnchor:constant:"
+ "crsui_proxiedApplicationBundleIdentifier"
+ "d16@0:8"
+ "delegate"
+ "didChangeLayout:"
+ "environment"
+ "environmentForBundleIdentifier:createIfNecessary:"
+ "insertSubview:belowSubview:"
+ "isViewLoaded"
+ "layoutHelperView"
+ "layoutIfNeeded"
+ "leadingAnchor"
+ "mapWidgetNavigationCardViewControllerForHardwareIdentifier:"
+ "mapWidgetScene"
+ "navigationCardHidden"
+ "parentViewController"
+ "popToRootTemplateAnimated:completion:"
+ "reportedOverlayInsets"
+ "safeAreaLayoutGuide"
+ "scene:didUpdateHostHandle:"
+ "sceneSettingsDidChange:"
+ "sceneWillInvalidate:"
+ "setInterfaceOrientationMode:"
+ "setLayoutDelegate:"
+ "setMapWidgetOverlayInsets:"
+ "setReportedOverlayInsets:"
+ "show-root"
+ "specification"
+ "templateAppEnvironment"
+ "trailingAnchor"
+ "v24@0:8@\"CPSLayoutHelperView\"16"
+ "v24@0:8@\"FBSScene\"16"
+ "v32@0:8@\"FBSScene\"16@\"FBSSceneHostHandle\"24"
+ "v32@0:8@\"FBSScene\"16@\"FBSSceneUpdate\"24"
+ "v48@0:8{UIEdgeInsets=dddd}16"
+ "viewWillAppear:"
+ "windowSceneDisconnected:"
+ "{CGRect={CGPoint=dd}{CGSize=dd}}16@0:8"
+ "{UIEdgeInsets=\"top\"d\"left\"d\"bottom\"d\"right\"d}"
+ "\xf1"
- "-"
- "@\"CRSUIApplicationSceneSettingsDiffInspector\""
- "@\"NSNumber\"16@0:8"
- "CRSUIFrameRateLimitProviding"
- "CRSUIMapStyleProviding"
- "CRSUIMutableFrameRateLimitProviding"
- "Environment %{public}@ will invalidate windowScene: %{public}@"
- "Scene did disconnect for identifier: %@, env: %@"
- "T@\"CRSUIApplicationSceneSettingsDiffInspector\",&,N,V_appSettingsDiffInspector"
- "T@\"NSMutableDictionary\",&,N,V_identifierToEnvironmentMap"
- "T@\"NSNumber\",N"
- "T@\"NSNumber\",R,N"
- "Tq,R,N"
- "Updating frameRateLimit on template app scene"
- "Updating frameRateLimit on template scene"
- "Updating running assertion"
- "_appSettingsDiffInspector"
- "_environmentForIdentifierCreateIfNecessary:"
- "_frameRateLimit"
- "_identifierToEnvironmentMap"
- "_invalidateEnvironmentForIdentifierIfNecessary:"
- "_mapStyle"
- "_sceneDidDisconnect:"
- "_sceneSettings"
- "_updateRunningAssertionIfNecessary"
- "addObserver:selector:name:object:"
- "appSettingsDiffInspector"
- "bs_addChildViewController:animated:transitionBlock:"
- "didConnectScene:options:"
- "frameRateLimit"
- "identifierToEnvironmentMap"
- "invalidateWindowScene:"
- "mapStyle"
- "object"
- "objectForKeyedSubscript:"
- "observeFrameRateLimitWithBlock:"
- "observeMapStyleWithBlock:"
- "ownsWindowScene:"
- "proxiedApplicationBundleIdentifier"
- "setAppSettingsDiffInspector:"
- "setFrameRateLimit:"
- "setIdentifierToEnvironmentMap:"
- "setMapStyle:"
- "setObject:forKeyedSubscript:"
- "sharedApplication"
- "v24@0:8@\"NSNumber\"16"
- "v32@?0@\"NSString\"8@\"CARTemplateUIAppEnvironment\"16^B24"
```
