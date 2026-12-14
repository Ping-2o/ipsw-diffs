## AXSpringBoardServerInstance

> `/System/Library/PrivateFrameworks/AXSpringBoardServerInstance.framework/AXSpringBoardServerInstance`

```diff

-3245.8.9.0.0
-  __TEXT.__text: 0x40670
-  __TEXT.__objc_methlist: 0x34ec
-  __TEXT.__const: 0x5c0
+3245.8.25.0.0
+  __TEXT.__text: 0x445b0
+  __TEXT.__objc_methlist: 0x3624
+  __TEXT.__const: 0x5f0
   __TEXT.__dlopen_cstrs: 0x3ae
   __TEXT.__swift5_typeref: 0x188
   __TEXT.__constg_swiftt: 0x1e8

   __TEXT.__swift5_reflstr: 0x34
   __TEXT.__swift5_assocty: 0x18
   __TEXT.__swift5_capture: 0x98
-  __TEXT.__cstring: 0x692b
-  __TEXT.__oslogstring: 0x1e8d
+  __TEXT.__cstring: 0x7072
+  __TEXT.__oslogstring: 0x25a2
   __TEXT.__swift5_proto: 0x34
   __TEXT.__swift5_types: 0x20
   __TEXT.__swift_as_entry: 0x24
   __TEXT.__swift_as_ret: 0x24
   __TEXT.__swift_as_cont: 0x20
-  __TEXT.__gcc_except_tab: 0xbe4
-  __TEXT.__unwind_info: 0x12b8
+  __TEXT.__gcc_except_tab: 0xc30
+  __TEXT.__unwind_info: 0x1380
   __TEXT.__eh_frame: 0x320
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1170
+  __DATA_CONST.__const: 0x1398
   __DATA_CONST.__objc_classlist: 0x210
   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2a60
+  __DATA_CONST.__objc_selrefs: 0x2b98
   __DATA_CONST.__objc_superrefs: 0x108
-  __DATA_CONST.__objc_arraydata: 0x140
-  __DATA_CONST.__got: 0x870
-  __AUTH_CONST.__const: 0xcc0
-  __AUTH_CONST.__cfstring: 0x6d40
-  __AUTH_CONST.__objc_const: 0x3b98
+  __DATA_CONST.__objc_arraydata: 0x160
+  __DATA_CONST.__got: 0x898
+  __AUTH_CONST.__const: 0xc60
+  __AUTH_CONST.__cfstring: 0x74a0
+  __AUTH_CONST.__objc_const: 0x3b88
   __AUTH_CONST.__objc_doubleobj: 0x10
-  __AUTH_CONST.__objc_intobj: 0x528
-  __AUTH_CONST.__objc_arrayobj: 0x60
-  __AUTH_CONST.__objc_dictobj: 0x1e0
-  __AUTH_CONST.__auth_got: 0xbf0
+  __AUTH_CONST.__objc_intobj: 0x618
+  __AUTH_CONST.__objc_arrayobj: 0x78
+  __AUTH_CONST.__objc_dictobj: 0x208
+  __AUTH_CONST.__auth_got: 0xc00
   __AUTH.__objc_data: 0x3e0
   __AUTH.__data: 0x250
-  __DATA.__objc_ivar: 0x110
+  __DATA.__objc_ivar: 0x10c
   __DATA.__data: 0x688
-  __DATA.__bss: 0x818
+  __DATA.__bss: 0x828
   __DATA.__common: 0x10
   __DATA_DIRTY.__objc_data: 0x1090
   __DATA_DIRTY.__bss: 0xf8

   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics
   - /System/Library/Frameworks/CoreHaptics.framework/CoreHaptics
+  - /System/Library/Frameworks/CoreMotion.framework/CoreMotion
   - /System/Library/Frameworks/CoreServices.framework/CoreServices
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 1403
-  Symbols:   2756
-  CStrings:  1154
+  Functions: 1449
+  Symbols:   2822
+  CStrings:  1244
 
Symbols:
+ -[AXSpringBoardServerHelper serverInstance:arrangementScreenRegionForHomeGestureAtLocationX:]
+ -[AXSpringBoardServerHelper serverInstance:showArrangementDestination:inScreenRegion:]
+ -[AXSpringBoardServerHelper setReachabilityActive:direction:]
+ -[AXSpringBoardServerHelper volumeLevelWithServerInstance:completion:]
+ -[AXSpringBoardServerSideAppManager _axAppsRegionModel]
+ -[AXSpringBoardServerSideAppManager _axArrangementAvailableOnActiveDisplay]
+ -[AXSpringBoardServerSideAppManager _axBundleIdentifierForLayout:]
+ -[AXSpringBoardServerSideAppManager _axIsArrangementSplitBetweenTwoApps]
+ -[AXSpringBoardServerSideAppManager _axIsInCallServiceOnStage]
+ -[AXSpringBoardServerSideAppManager _axIsStronglyPaired]
+ -[AXSpringBoardServerSideAppManager _axLayoutAttributesForLayoutRole:splitRole:]
+ -[AXSpringBoardServerSideAppManager _axLayoutRoleForBundleIdentifier:]
+ -[AXSpringBoardServerSideAppManager _axLeftBundleIdentifier]
+ -[AXSpringBoardServerSideAppManager _axRightBundleIdentifier]
+ -[AXSpringBoardServerSideAppManager _axUnlockedEnvironmentStateFromState:settingMode:leading:]
+ -[AXSpringBoardServerSideAppManager _axUnlockedEnvironmentStateWithLeadingMode:trailingMode:]
+ -[AXSpringBoardServerSideAppManager _performArrangementAppSwitcherGesture:]
+ -[AXSpringBoardServerSideAppManager _performArrangementDismissGesture:]
+ -[AXSpringBoardServerSideAppManager _performArrangementSwapGesture]
+ -[AXSpringBoardServerSideAppManager _performArrangementTogglePinnedPair]
+ -[AXSpringBoardServerSideAppManager _requestArrangementTransitionWithLeftBundleIdentifier:rightBundleIdentifier:]
+ -[AXSpringBoardServerSideAppManager arrangementScreenRegionForHomeGestureAtLocationX:]
+ -[AXSpringBoardServerSideAppManager showArrangementDestination:inScreenRegion:]
+ -[_AXSpringBoardServerInstance _arrangementScreenRegionForHomeGesture:]
+ -[_AXSpringBoardServerInstance _showArrangementDestination:]
+ -[_AXSpringBoardServerInstance _volumeLevel:completion:]
+ GCC_except_table1004
+ GCC_except_table1009
+ GCC_except_table1011
+ GCC_except_table1082
+ GCC_except_table1087
+ GCC_except_table1091
+ GCC_except_table1099
+ GCC_except_table1117
+ GCC_except_table1129
+ GCC_except_table1133
+ GCC_except_table1165
+ GCC_except_table1173
+ GCC_except_table1185
+ GCC_except_table1203
+ GCC_except_table1238
+ GCC_except_table474
+ GCC_except_table480
+ GCC_except_table483
+ GCC_except_table486
+ GCC_except_table489
+ GCC_except_table490
+ GCC_except_table509
+ GCC_except_table518
+ GCC_except_table521
+ GCC_except_table540
+ GCC_except_table545
+ GCC_except_table549
+ GCC_except_table558
+ GCC_except_table563
+ GCC_except_table573
+ GCC_except_table581
+ GCC_except_table585
+ GCC_except_table592
+ GCC_except_table595
+ GCC_except_table598
+ GCC_except_table602
+ GCC_except_table611
+ GCC_except_table614
+ GCC_except_table629
+ GCC_except_table653
+ GCC_except_table655
+ GCC_except_table662
+ GCC_except_table666
+ GCC_except_table683
+ GCC_except_table702
+ GCC_except_table760
+ GCC_except_table814
+ GCC_except_table835
+ GCC_except_table863
+ GCC_except_table960
+ GCC_except_table964
+ _AXDeviceIsViridian
+ _AXFrontBoardFocusedAppProcesses
+ _AXSpringBoardActionKeyVolumeLevel
+ _AXSpringBoardAlertDataDisableSwitchControlOnConfirm
+ _OBJC_CLASS_$_CMMagicPoseManager
+ _OBJC_CLASS_$_FBSOpenApplicationOptions
+ _OBJC_CLASS_$_FBSOpenApplicationService
+ _OBJC_IVAR_$___AXSpringBoardServerSideAppManager.__SBDisplayItemSplitConfiguration__
+ __AXLastFocusedAppPIDs
+ __AXLastFocusedAppPIDs_block_invoke.SBVoiceControlOverlayClass
+ __AXReportAppTransition
+ __AXSBActiveDisplayOrientationLockManager
+ ___106-[AXSpringBoardServerSideAppManager performArrangementSplitForLeftBundleIdentifier:rightBundleIdentifier:]_block_invoke
+ ___106-[AXSpringBoardServerSideAppManager performArrangementSplitForLeftBundleIdentifier:rightBundleIdentifier:]_block_invoke_2
+ ___113-[AXSpringBoardServerSideAppManager _requestArrangementTransitionWithLeftBundleIdentifier:rightBundleIdentifier:]_block_invoke
+ ___113-[AXSpringBoardServerSideAppManager _requestArrangementTransitionWithLeftBundleIdentifier:rightBundleIdentifier:]_block_invoke_2
+ ___113-[AXSpringBoardServerSideAppManager _requestArrangementTransitionWithLeftBundleIdentifier:rightBundleIdentifier:]_block_invoke_3
+ ___56-[_AXSpringBoardServerInstance _volumeLevel:completion:]_block_invoke
+ ___59-[AXSpringBoardServerHelper serverInstance:setOrientation:]_block_invoke
+ ___59-[AXSpringBoardServerHelper serverInstance:setOrientation:]_block_invoke_2
+ ___61-[AXSpringBoardServerHelper setReachabilityActive:direction:]_block_invoke
+ ___70-[AXSpringBoardServerHelper volumeLevelWithServerInstance:completion:]_block_invoke
+ ___70-[AXSpringBoardServerHelper volumeLevelWithServerInstance:completion:]_block_invoke_2
+ ___70-[AXSpringBoardServerHelper volumeLevelWithServerInstance:completion:]_block_invoke_3
+ ___72-[AXSpringBoardServerSideAppManager _performArrangementTogglePinnedPair]_block_invoke
+ ___74-[AXSpringBoardServerSideAppManager _performArrangementFullScreenGesture:]_block_invoke
+ ___75-[AXSpringBoardServerSideAppManager _performArrangementAppSwitcherGesture:]_block_invoke
+ ___75-[AXSpringBoardServerSideAppManager _performArrangementAppSwitcherGesture:]_block_invoke_2
+ ___75-[AXSpringBoardServerSideAppManager _performArrangementAppSwitcherGesture:]_block_invoke_3
+ ___75-[AXSpringBoardServerSideAppManager _performArrangementAppSwitcherGesture:]_block_invoke_4
+ ___79-[AXSpringBoardServerSideAppManager showArrangementDestination:inScreenRegion:]_block_invoke
+ ___79-[AXSpringBoardServerSideAppManager showArrangementDestination:inScreenRegion:]_block_invoke_2
+ ___80-[AXSpringBoardServerSideAppManager _axLayoutAttributesForLayoutRole:splitRole:]_block_invoke
+ ___93-[AXSpringBoardServerSideAppManager _axUnlockedEnvironmentStateWithLeadingMode:trailingMode:]_block_invoke
+ ___ax_verbose_encode_with_type_encoding_group_class
+ ___block_descriptor_32_e37_v24?0"BSProcessHandle"8"NSError"16l
+ ___block_descriptor_40_e8_32bs_e8_v16?0d8ls32l8
+ ___block_descriptor_40_e8_32bs_e8_v16?0q8ls32l8
+ ___block_descriptor_41_e8_32s_e44_v16?0"<SBMainWorkspaceTransitionMethods>"8ls32l8
+ ___block_descriptor_41_e8_32s_e8_v16?08ls32l8
+ ___block_descriptor_48_e337_{?=qqq{?=Bdq{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}Bdddddd}{?=Bqqdqdd}{?=ffffBd}{?=qqqqqBqqdBd}{?=BB}{?=BBBBBdddddddd}{?=BBBBBBBdddddd}{?=qdqqBqdd}}656?0{?=qqq{?=Bdq{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}Bdddddd}{?=Bqqdqdd}{?=ffffBd}{?=qqqqqBqqdBd}{?=BB}{?=BBBBBdddddddd}{?=BBBBBBBdddddd}{?=qdqqBqdd}}8l
+ ___block_descriptor_48_e8_32r40r_e5_v8?0lr32l8r40l8
+ ___block_descriptor_49_e8_32s40s_e44_v16?0"<SBMainWorkspaceTransitionMethods>"8ls32l8s40l8
+ ___block_descriptor_49_e8_32s40s_e5_v8?0ls32l8s40l8
+ ___block_descriptor_56_e8_32r_e5_v8?0lr32l8
+ ___block_descriptor_64_e8_32s40r_e5_v8?0ls32l8r40l8
+ ___block_descriptor_73_e8_32s40s48s56s64r_e5_v8?0ls32l8s40l8r64l8s48l8s56l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72s80s_e44_v16?0"<SBMainWorkspaceTransitionMethods>"8ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72s80s_e8_v16?08ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___block_descriptor_99_e8_32s40s48s56s64s72s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
+ _volumeLevelWithServerInstance:completion:.onceToken
+ _volumeLevelWithServerInstance:completion:.queue
- -[AXSpringBoardServerHelper volumeLevelWithServerInstance:]
- -[_AXSpringBoardServerInstance _volumeLevel:]
- GCC_except_table1067
- GCC_except_table1072
- GCC_except_table1076
- GCC_except_table1084
- GCC_except_table1104
- GCC_except_table1123
- GCC_except_table1135
- GCC_except_table1153
- GCC_except_table1192
- GCC_except_table472
- GCC_except_table476
- GCC_except_table479
- GCC_except_table482
- GCC_except_table485
- GCC_except_table488
- GCC_except_table505
- GCC_except_table512
- GCC_except_table519
- GCC_except_table530
- GCC_except_table543
- GCC_except_table547
- GCC_except_table550
- GCC_except_table559
- GCC_except_table569
- GCC_except_table575
- GCC_except_table583
- GCC_except_table586
- GCC_except_table593
- GCC_except_table596
- GCC_except_table600
- GCC_except_table609
- GCC_except_table612
- GCC_except_table625
- GCC_except_table647
- GCC_except_table649
- GCC_except_table654
- GCC_except_table656
- GCC_except_table672
- GCC_except_table690
- GCC_except_table748
- GCC_except_table800
- GCC_except_table821
- GCC_except_table849
- GCC_except_table945
- GCC_except_table949
- GCC_except_table989
- GCC_except_table994
- GCC_except_table996
- _OBJC_CLASS_$_AXImageCaptionAssetManagerWrapper
- _OBJC_IVAR_$_AXSBSettingsLoader._assetManager
- _OBJC_IVAR_$___AXSpringBoardServerSideAppManager.__CGRect__
- __UIActionSheetDismissDuration_block_invoke.SBVoiceControlOverlayClass
- ___26-[AXSBSettingsLoader init]_block_invoke_3
- ___26-[AXSBSettingsLoader init]_block_invoke_4
- ___26-[AXSBSettingsLoader init]_block_invoke_5
- ___26-[AXSBSettingsLoader init]_block_invoke_6
- ___51-[AXSpringBoardServerHelper setReachabilityActive:]_block_invoke
- ___59-[AXSpringBoardServerHelper volumeLevelWithServerInstance:]_block_invoke
- ___65-[AXSpringBoardServerHelper serverInstance:setOrientationLocked:]_block_invoke_2
- ___block_descriptor_32_e5_B8?0l
- __os_feature_enabled_impl
CStrings:
+ "%{public}s with unchanged focused apps %{public}@; not reporting an app transition"
+ "%{public}s; reporting an app transition, focused apps now %{public}@"
+ "AXSBSwitcherTransitionToHomeOrAppSwitcherNotification"
+ "Accessibility Rotate Screen"
+ "AccessibilityArrangementAppSwitcher"
+ "AccessibilityArrangementHomeScreen"
+ "Arrangement app switcher - %{public}@ can't set requestedUnlockedEnvironmentState"
+ "Arrangement app switcher - leading: %d - from: %{public}@ - to: %{public}@"
+ "Arrangement destination - %{public}@ in %{public}@ half - state: %{public}@"
+ "Arrangement destination failed - state: %{public}@ - app layout: %{public}@ - switcher: %{public}@"
+ "Arrangement fullscreen failed: %{public}@"
+ "Arrangement multitasking - left: %{public}@ - right: %{public}@ - singleAppFullScreen: %d"
+ "Arrangement split failed: %{public}@"
+ "Arrangement via workspace - leading: %{public}@ (role %ld) - trailing: %{public}@ (role %ld)"
+ "Arrangement via workspace failed - leading role: %ld - trailing role: %ld"
+ "Arrangement via workspace skipped - app not on stage - leading: %{public}@ - trailing: %{public}@"
+ "Disabling Switch Control after confirmation"
+ "Fetching active category volume took %.2fs"
+ "Menu button press"
+ "Orientation lock: no per-scene manager on active display; using shared SBOrientationLockManager"
+ "Orientation lock: setting locked=%{public}d via %{public}@"
+ "Rotate Screen: applied magicPose orientation %{public}ld to surface %{public}ld (hinge %{public}ld -> %{public}ld, physical tabletop %{public}ld not applied)"
+ "Rotate Screen: device-pose provider unavailable; cannot apply orientation %{public}ld"
+ "Rotate Screen: no active display surface to rotate (scene %{public}@, surfaceType %{public}ld)"
+ "Rotate Screen: requested AXDeviceOrientation %{public}ld; applying via device-pose update"
+ "SBDisplayItemLayoutAttributes"
+ "SBFSyntheticMagicPoseEvent"
+ "SBHomeGestureDomain"
+ "SBHomeGestureSettings"
+ "SBMutableSwitcherTransitionRequest"
+ "SBUnlockedEnvironmentState"
+ "SBWindowSceneOrientationLockManager"
+ "Substantial transition"
+ "__Arrangement"
+ "__LaunchBundleIdentifiers"
+ "__SBDisplayItemSplitConfiguration__"
+ "_isInButterflyStrongPairConfiguration"
+ "_leadingEnvironmentMode"
+ "_reachabilityAxis"
+ "_splitConfiguration"
+ "_trailingEnvironmentMode"
+ "activateHomeScreenWithSource:animated:"
+ "activateReachabilityOnScreenEdgeIfPossible:"
+ "activating reachability on screen edge %lu"
+ "app switcher"
+ "appsRegionModel"
+ "butterflyCenterRegionWidthPercentage"
+ "canActivateReachability"
+ "com.apple.accessibility.SpringBoard"
+ "continuousExposeIdentifier"
+ "currentLeftAppLayout"
+ "currentRightAppLayout"
+ "destination"
+ "devicePoseProvider"
+ "direction"
+ "fullscreen"
+ "handleTapSplitViewHandle"
+ "home"
+ "home screen"
+ "horizontal"
+ "horizontalScale"
+ "layoutAttributesForElement:"
+ "leadingEnvironmentMode"
+ "left"
+ "locationX"
+ "orientationLockManager"
+ "performing arrangement - left: %{public}@ - right: %{public}@"
+ "previousLayoutState"
+ "reachability can't be activated right now, doing nothing"
+ "reachability on screen edge %lu unavailable, toggling instead"
+ "reachabilityOffset"
+ "requestedUnlockedEnvironmentState"
+ "right"
+ "sbui_systemArbitratedInterfaceOrientation"
+ "scale"
+ "screenRegion"
+ "setAppLayout:"
+ "setRequestedLayoutAttributes:forEntity:"
+ "setRequestedUnlockedEnvironmentState:"
+ "setUnlockedEnvironmentState:"
+ "split"
+ "splitConfiguration"
+ "surfaceType"
+ "trailingEnvironmentMode"
+ "translationX"
+ "translationY"
+ "unlockedEnvironmentState"
+ "v16@?0d8"
+ "v24@?0@\"BSProcessHandle\"8@\"NSError\"16"
+ "volume-retrieval-ax-queue"
+ "{?=qqq{?=Bdq{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}Bdddddd}{?=Bqqdqdd}{?=ffffBd}{?=qqqqqBqqdBd}{?=BB}{?=BBBBBdddddddd}{?=BBBBBBBdddddd}{?=qdqqBqdd}}656@?0{?=qqq{?=Bdq{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}{?=ddBB}Bdddddd}{?=Bqqdqdd}{?=ffffBd}{?=qqqqqBqqdBd}{?=BB}{?=BBBBBdddddddd}{?=BBBBBBBdddddd}{?=qdqqBqdd}}8"
+ "{CGPoint=dd}"
+ "{SBDisplayItemSplitConfiguration=qB}"
- "B8@?0"
- "ImageExplorer"
- "com.apple.private.kernel.jetsam"
```
