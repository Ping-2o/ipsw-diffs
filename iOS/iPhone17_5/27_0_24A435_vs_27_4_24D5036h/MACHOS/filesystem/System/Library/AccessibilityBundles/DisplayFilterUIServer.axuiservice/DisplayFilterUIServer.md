## DisplayFilterUIServer

> `/System/Library/AccessibilityBundles/DisplayFilterUIServer.axuiservice/DisplayFilterUIServer`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA.__objc_data`

```diff

-3240.9.0.0.0
-  __TEXT.__text: 0x1d24
-  __TEXT.__auth_stubs: 0x2c0
-  __TEXT.__objc_stubs: 0x960
-  __TEXT.__objc_methlist: 0x43c
-  __TEXT.__const: 0x18
-  __TEXT.__cstring: 0x15f
-  __TEXT.__oslogstring: 0xb
-  __TEXT.__objc_classname: 0x8d
-  __TEXT.__objc_methname: 0xe53
-  __TEXT.__objc_methtype: 0x439
-  __TEXT.__unwind_info: 0xf8
-  __DATA_CONST.__const: 0x110
-  __DATA_CONST.__cfstring: 0x180
+3245.8.25.0.0
+  __TEXT.__text: 0x3390
+  __TEXT.__auth_stubs: 0x440
+  __TEXT.__objc_stubs: 0x1000
+  __TEXT.__objc_methlist: 0x56c
+  __TEXT.__const: 0x28
+  __TEXT.__cstring: 0x2b3
+  __TEXT.__objc_methname: 0x1481
+  __TEXT.__oslogstring: 0x80
+  __TEXT.__objc_classname: 0xaf
+  __TEXT.__objc_methtype: 0x4f4
+  __TEXT.__unwind_info: 0x140
+  __DATA_CONST.__const: 0x160
+  __DATA_CONST.__cfstring: 0x280
   __DATA_CONST.__objc_classlist: 0x18
-  __DATA_CONST.__objc_protolist: 0x18
+  __DATA_CONST.__objc_protolist: 0x20
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_superrefs: 0x8
-  __DATA_CONST.__objc_arraydata: 0x18
+  __DATA_CONST.__objc_superrefs: 0x18
+  __DATA_CONST.__objc_arraydata: 0x20
   __DATA_CONST.__objc_arrayobj: 0x18
-  __DATA_CONST.__auth_got: 0x168
-  __DATA_CONST.__got: 0xb0
-  __DATA.__objc_const: 0x588
-  __DATA.__objc_selrefs: 0x3e0
-  __DATA.__objc_ivar: 0x1c
+  __DATA_CONST.__auth_got: 0x228
+  __DATA_CONST.__got: 0x108
+  __DATA.__objc_const: 0x730
+  __DATA.__objc_selrefs: 0x5b8
+  __DATA.__objc_ivar: 0x38
   __DATA.__objc_data: 0xf0
-  __DATA.__data: 0x120
+  __DATA.__data: 0x180
   __DATA.__bss: 0x10
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libAccessibility.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 0BA5D220-17BC-3CFE-9384-C35195AEBAEB
-  Functions: 47
-  Symbols:   82
-  CStrings:  212
+  UUID: DCFCF582-731A-3128-8EA6-D59902677528
+  Functions: 71
+  Symbols:   117
+  CStrings:  302
 
Symbols:
+ _AXInvertColorsSettingsEventFeatureClassicInvert
+ _AXInvertColorsSettingsEventFeatureSmartInvert
+ _AXLogDisplayFilters
+ _CFAbsoluteTimeGetCurrent
+ _CGPathAddPath
+ _CGPathAddRect
+ _CGPathCreateMutable
+ _CGPathGetBoundingBox
+ _CGPathRelease
+ _CGRectIsEmpty
+ _CGRectIsNull
+ _CGRectNull
+ _CGRectUnion
+ _NSStringFromCGRect
+ _NSStringFromClass
+ _OBJC_CLASS_$_CAShapeLayer
+ _OBJC_CLASS_$_NSHashTable
+ _OBJC_CLASS_$_NSMapTable
+ _OBJC_CLASS_$_NSMutableSet
+ _OBJC_CLASS_$_SBSSystemApertureLayoutMonitor
+ _OBJC_CLASS_$_UIApplication
+ _OBJC_CLASS_$_UIBezierPath
+ __AXSInvertColorsSetEnabled
+ _kCAFillRuleEvenOdd
+ _objc_opt_class
+ _objc_opt_new
+ _objc_release_x27
+ _objc_release_x28
+ _objc_retainAutorelease
+ _objc_retainBlock
+ _objc_retain_x1
+ _objc_retain_x21
+ _objc_retain_x22
+ _objc_retain_x23
+ _objc_retain_x4
+ _objc_setProperty_nonatomic_copy
- _objc_retain
CStrings:
+ "@\"NSHashTable\""
+ "@\"NSMapTable\""
+ "@\"NSMutableArray\""
+ "@\"SBSSystemApertureLayoutMonitor\""
+ "Adding display filter overlay %p to scene %p (activationState: %ld)"
+ "B"
+ "B16@?0@\"UIWindowScene\"8"
+ "CGPath"
+ "CGRectValue"
+ "Mask fully opaque; applying invert colors change"
+ "Removing display filter overlay %p from scene %p"
+ "SBSSystemApertureLayoutMonitoring"
+ "System aperture frames %@ -> exclusion %@"
+ "T@\"NSArray\",C,N,V__filters"
+ "T@\"NSHashTable\",&,N,V__windowScenes"
+ "T@\"NSMapTable\",&,N,V__filterOverlayControllers"
+ "T@\"NSMutableArray\",&,N,V__pendingInvertColorsChanges"
+ "TB,N,V__invertColorsChangeInFlight"
+ "Transition mask state: rootView=%@ maskView=%@ alpha=%.2f hidden=%d aperture=%@ maskPathBounds=%@ window=%@ windowHidden=%d windowAlpha=%.2f windowLevel=%f"
+ "__filterOverlayControllers"
+ "__filters"
+ "__invertColorsChangeInFlight"
+ "__pendingInvertColorsChanges"
+ "__windowScenes"
+ "_apertureFrame"
+ "_applyInvertColorsChangeIsSmart:value:source:"
+ "_filterOverlayControllers"
+ "_invertColorsChangeInFlight"
+ "_layoutMonitor"
+ "_logMaskState"
+ "_pendingInvertColorsChanges"
+ "_processNextInvertColorsChangeIfNeeded"
+ "_removeFilterOverlayForWindowScene:"
+ "_shouldUseScenes"
+ "_updateFilterOverlays"
+ "_updateMaskViewApertureExclusion"
+ "_updateSceneLessFilterOverlayWithFilters:"
+ "_windowScenes"
+ "activationState"
+ "addContentViewController:withUserInteractionEnabled:forService:context:userInterfaceStyle:forWindowScene:completion:"
+ "addObserver:"
+ "allObjects"
+ "alpha"
+ "animationDuration"
+ "bezierPathWithRoundedRect:cornerRadius:"
+ "com.apple.ClarityBoard"
+ "connectedScenes"
+ "containsObject:"
+ "dealloc"
+ "doubleValue"
+ "firstObject"
+ "frame"
+ "init"
+ "isHidden"
+ "isSmartInvert"
+ "keyEnumerator"
+ "layoutIfNeeded"
+ "mask"
+ "objectForKeyedSubscript:"
+ "path"
+ "registerInvertColorsSettingsEventWithFeature:state:source:"
+ "removeObject:"
+ "removeObjectAtIndex:"
+ "removeObjectForKey:"
+ "removeObserver:"
+ "requestScenesForService:atPreferredSceneLevel:forSceneClientIdentifier:"
+ "screen"
+ "set"
+ "setClassicInvertColors:"
+ "setFillRule:"
+ "setLastSmartInvertColorsEnablement:"
+ "setMask:"
+ "setObject:forKey:"
+ "setPath:"
+ "set_filterOverlayControllers:"
+ "set_filters:"
+ "set_invertColorsChangeInFlight:"
+ "set_pendingInvertColorsChanges:"
+ "set_windowScenes:"
+ "sharedApplication"
+ "source"
+ "systemApertureLayoutDidChange:"
+ "v20@0:8B16"
+ "v24@0:8@\"NSArray\"16"
+ "v32@0:8B16B20@24"
+ "value"
+ "viewDidLayoutSubviews"
+ "weakObjectsHashTable"
+ "weakToStrongObjectsMapTable"
+ "window"
+ "windowLevel"
+ "{CGRect=\"origin\"{CGPoint=\"x\"d\"y\"d}\"size\"{CGSize=\"width\"d\"height\"d}}"
- "_fadeDisplayForSmartInvertStartWithMaskOpaqueCompletion:"
- "v24@0:8@?16"
```
