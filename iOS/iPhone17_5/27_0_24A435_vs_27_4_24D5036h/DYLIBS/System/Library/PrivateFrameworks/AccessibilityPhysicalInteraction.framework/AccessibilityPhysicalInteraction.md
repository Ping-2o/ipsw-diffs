## AccessibilityPhysicalInteraction

> `/System/Library/PrivateFrameworks/AccessibilityPhysicalInteraction.framework/AccessibilityPhysicalInteraction`

```diff

-3240.9.0.0.0
-  __TEXT.__text: 0x1e5d4
-  __TEXT.__objc_methlist: 0x20f4
-  __TEXT.__const: 0x6ed
+3245.8.25.0.0
+  __TEXT.__text: 0x1f860
+  __TEXT.__objc_methlist: 0x216c
+  __TEXT.__const: 0x73d
   __TEXT.__dlopen_cstrs: 0xb6
   __TEXT.__constg_swiftt: 0x8c
-  __TEXT.__swift5_typeref: 0xc0
+  __TEXT.__swift5_typeref: 0xda
   __TEXT.__swift5_builtin: 0x14
   __TEXT.__swift5_types: 0x10
+  __TEXT.__cstring: 0xa15
   __TEXT.__swift5_fieldmd: 0x30
   __TEXT.__swift5_proto: 0x30
-  __TEXT.__swift_as_entry: 0x68
-  __TEXT.__swift_as_cont: 0x70
-  __TEXT.__cstring: 0x931
-  __TEXT.__oslogstring: 0x654
-  __TEXT.__swift5_capture: 0xa8
-  __TEXT.__swift_as_ret: 0x10
-  __TEXT.__gcc_except_tab: 0x230
-  __TEXT.__unwind_info: 0xad0
-  __TEXT.__eh_frame: 0x5d0
+  __TEXT.__swift_as_entry: 0x74
+  __TEXT.__swift_as_cont: 0x7c
+  __TEXT.__oslogstring: 0x903
+  __TEXT.__swift5_capture: 0xc8
+  __TEXT.__swift_as_ret: 0x18
+  __TEXT.__gcc_except_tab: 0x1e8
+  __TEXT.__unwind_info: 0xb38
+  __TEXT.__eh_frame: 0x6e8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x38
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x18b8
+  __DATA_CONST.__objc_selrefs: 0x1950
   __DATA_CONST.__objc_superrefs: 0x90
   __DATA_CONST.__objc_arraydata: 0x58
-  __DATA_CONST.__got: 0x588
-  __AUTH_CONST.__const: 0x660
-  __AUTH_CONST.__cfstring: 0x7c0
-  __AUTH_CONST.__objc_const: 0x28d0
+  __DATA_CONST.__got: 0x5c0
+  __AUTH_CONST.__const: 0x6b0
+  __AUTH_CONST.__cfstring: 0x7e0
+  __AUTH_CONST.__objc_const: 0x2900
   __AUTH_CONST.__objc_intobj: 0x48
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__objc_doubleobj: 0x50
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0x878
+  __AUTH_CONST.__auth_got: 0x8d0
   __AUTH.__objc_data: 0x730
-  __DATA.__objc_ivar: 0x1e0
-  __DATA.__data: 0x338
+  __DATA.__objc_ivar: 0x1e4
+  __DATA.__data: 0x340
   __DATA.__bss: 0x6b0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: C8CF8D54-D16F-3C69-9F39-5862DDDD0B51
-  Functions: 973
-  Symbols:   1638
-  CStrings:  142
+  UUID: F8E6A1EC-13E0-3E3C-966B-DB35A895722E
+  Functions: 1003
+  Symbols:   1661
+  CStrings:  157
 
Symbols:
+ -[AXPISystemActionHelper _backEscapeTargetInApplication:]
+ -[AXPISystemActionHelper _performScrollAction:onDisplay:]
+ -[AXPISystemActionHelper performActionButtonItemRecognitionAction]
+ -[AXPISystemActionHelper performBack]
+ -[AXPISystemActionHelper scrollDownOnDisplay:]
+ -[AXPISystemActionHelper scrollUpOnDisplay:]
+ -[AXPISystemActionHelper toggleLiveRecognition]
+ -[AXPISystemActionHelper toggleReachabilityLeft]
+ -[AXPISystemActionHelper toggleReachabilityRight]
+ -[AXPISystemActionHelper usesSilentModeForMute]
+ GCC_except_table246
+ GCC_except_table268
+ GCC_except_table330
+ GCC_except_table394
+ GCC_except_table723
+ GCC_except_table750
+ _AXAssistiveTouchIconTypeTypingFeedback
+ _AXDeviceIsRingerSwitchAvailable
+ _AXUIDisplayConfigurationForDisplayID
+ _AXUIScreenForDisplayIDWithFallback
+ _CGRectIsEmpty
+ _OBJC_CLASS_$_NSThread
+ _OBJC_IVAR_$_AXPISystemActionHelper._fingerControllerDisplayID
+ __AXSApplicationAccessibilityEnabled
+ __AXSSetAccessibilityEnabled
+ ___57-[AXPISystemActionHelper _performScrollAction:onDisplay:]_block_invoke
+ _kAXBackButtonTrait
+ _swift_release_x21
+ _swift_release_x24
+ _symbolic SbIeAgHr_
+ _symbolic _____y______pG s23_ContiguousArrayStorageC s7CVarArgP
- -[AXPISystemActionHelper _performScrollAction:]
- GCC_except_table245
- GCC_except_table267
- GCC_except_table326
- GCC_except_table385
- GCC_except_table714
- GCC_except_table741
- ___47-[AXPISystemActionHelper _performScrollAction:]_block_invoke
CStrings:
+ "AA: StartFlow - AssistiveAccess feature action handled; attempting to enter ClarityBoard."
+ "AA: StartFlow - toggleAssistiveAccess called (AssistiveTouch/Back Tap/Action Button); attempting to enter ClarityBoard."
+ "Action Button Image Recognition command failed to reach VoiceOver — VoiceOver may not be running."
+ "Back: enabling application accessibility"
+ "Back: nothing to go back from in %{public}@"
+ "Back: performed escape on %{public}@"
+ "Back: pressed back button in %{public}@: %d"
+ "Error occurred trying to toggle live recognition: %s"
+ "Head Tracking feature action handled; requesting enabled: %{bool}d"
+ "Mute action: setting Silent Mode to %{public}d"
+ "Reader is already frontmost - No op"
+ "Scrolling %{public}s on display %u (requested %u), orientation %d, screen rect {%.0f, %.0f, %.0f, %.0f}"
+ "Skipping scroll: empty screen rect for display %u"
+ "com.apple.accessibility.AccessibilityReader"
+ "down"
+ "up"
- "3"
```
