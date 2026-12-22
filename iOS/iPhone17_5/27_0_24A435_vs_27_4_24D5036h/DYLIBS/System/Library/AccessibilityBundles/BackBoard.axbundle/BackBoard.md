## BackBoard

> `/System/Library/AccessibilityBundles/BackBoard.axbundle/BackBoard`

```diff

-3048.0.0.0.0
-  __TEXT.__text: 0x281ec
-  __TEXT.__objc_methlist: 0x232c
+3050.3.23.0.0
+  __TEXT.__text: 0x2a4a0
+  __TEXT.__objc_methlist: 0x2474
   __TEXT.__dlopen_cstrs: 0x2d9
-  __TEXT.__const: 0x500
-  __TEXT.__cstring: 0x2369
-  __TEXT.__oslogstring: 0x1fc0
-  __TEXT.__constg_swiftt: 0x2e0
-  __TEXT.__swift5_typeref: 0x17e
+  __TEXT.__const: 0x530
+  __TEXT.__cstring: 0x2513
+  __TEXT.__oslogstring: 0x265f
+  __TEXT.__constg_swiftt: 0x2e8
+  __TEXT.__swift5_typeref: 0x18a
   __TEXT.__swift5_reflstr: 0x115
   __TEXT.__swift5_fieldmd: 0x108
   __TEXT.__swift5_builtin: 0x28

   __TEXT.__swift_as_entry: 0x18
   __TEXT.__swift_as_ret: 0x14
   __TEXT.__swift_as_cont: 0x18
-  __TEXT.__gcc_except_tab: 0x698
-  __TEXT.__unwind_info: 0xd10
+  __TEXT.__gcc_except_tab: 0x638
+  __TEXT.__unwind_info: 0xd48
   __TEXT.__eh_frame: 0x218
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x8f8
-  __DATA_CONST.__objc_classlist: 0x158
+  __DATA_CONST.__const: 0x920
+  __DATA_CONST.__objc_classlist: 0x170
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x50
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1c08
+  __DATA_CONST.__objc_selrefs: 0x1cd0
   __DATA_CONST.__objc_protorefs: 0x18
-  __DATA_CONST.__objc_superrefs: 0xc0
+  __DATA_CONST.__objc_superrefs: 0xd0
   __DATA_CONST.__objc_arraydata: 0x80
-  __DATA_CONST.__got: 0x6a8
-  __AUTH_CONST.__const: 0xfc0
-  __AUTH_CONST.__cfstring: 0x1da0
-  __AUTH_CONST.__objc_const: 0x3098
+  __DATA_CONST.__got: 0x6d8
+  __AUTH_CONST.__const: 0x1020
+  __AUTH_CONST.__cfstring: 0x1fa0
+  __AUTH_CONST.__objc_const: 0x32f8
   __AUTH_CONST.__objc_intobj: 0x1c8
   __AUTH_CONST.__objc_doubleobj: 0x20
   __AUTH_CONST.__objc_dictobj: 0xa0
   __AUTH_CONST.__objc_arrayobj: 0x48
-  __AUTH_CONST.__auth_got: 0xc68
-  __AUTH.__objc_data: 0x260
-  __DATA.__objc_ivar: 0x160
-  __DATA.__data: 0x3b8
-  __DATA.__bss: 0x510
-  __DATA_DIRTY.__objc_data: 0xdd8
+  __AUTH_CONST.__auth_got: 0xd10
+  __AUTH.__objc_data: 0x350
+  __DATA.__objc_ivar: 0x170
+  __DATA.__data: 0x3c8
+  __DATA.__bss: 0x540
+  __DATA_DIRTY.__objc_data: 0xde0
   __DATA_DIRTY.__data: 0x138
   __DATA_DIRTY.__bss: 0x208
   __DATA_DIRTY.__common: 0x20

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: A344C187-960E-3191-9721-342E4CA80C0A
-  Functions: 1027
-  Symbols:   2106
-  CStrings:  492
+  UUID: CA0CC7F7-3C2D-33C1-91F5-F27323EE2624
+  Functions: 1062
+  Symbols:   2174
+  CStrings:  528
 
Symbols:
+ +[AXBKeyboardAttachmentManager canObservePrimaryKeyboardChanges]
+ +[AXBKeyboardAttachmentManager sharedManager]
+ +[BKKeyboardHIDEventProcessorAccessibility _accessibilityPerformValidations:]
+ +[BKKeyboardHIDEventProcessorAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[BKKeyboardHIDEventProcessorAccessibility(SafeCategory) safeCategoryTargetClassName]
+ -[AXBDisplayFilterManager _reconcileGrayscaleCacheWithColorFilters]
+ -[AXBDisplayWakeManager _setupBuddyCompletionMonitoring]
+ -[AXBDisplayWakeManager _suppressAccessibilityHelpBannerIfFeatureEnabledDuringSetup]
+ -[AXBEventManager _hitTestOverrideKeyForDisplayId:]
+ -[AXBEventManager hitTestOverrideContextIdForPoint:displayId:]
+ -[AXBEventManager setHitTestOverrideFrame:contextId:displayId:]
+ -[AXBKeyboardAttachmentManager .cxx_destruct]
+ -[AXBKeyboardAttachmentManager _lock_applyAction:trigger:]
+ -[AXBKeyboardAttachmentManager _processDidExit:]
+ -[AXBKeyboardAttachmentManager enableWithInitialStateFromBackBoard]
+ -[AXBKeyboardAttachmentManager init]
+ -[AXBKeyboardAttachmentManager performPrimaryKeyboardChangeToPresent:backBoardUpdate:]
+ -[AXBKeyboardAttachmentManager setReason:active:forPID:]
+ -[AXBackBoardGlue setHitTestOverrideFrame:contextId:displayId:]
+ -[AXBackBoardServerInstance _handleSetHardwareKeyboardAttachmentReason:]
+ -[AXBackBoardServerInstance _handleSetHitTestOverrideRegion:]
+ -[BKKeyboardHIDEventProcessorAccessibility _lock_setPrimaryKeyboard:]
+ GCC_except_table244
+ GCC_except_table263
+ GCC_except_table306
+ GCC_except_table351
+ GCC_except_table353
+ GCC_except_table403
+ GCC_except_table408
+ GCC_except_table424
+ GCC_except_table432
+ GCC_except_table468
+ GCC_except_table486
+ GCC_except_table537
+ GCC_except_table583
+ GCC_except_table612
+ GCC_except_table632
+ GCC_except_table645
+ GCC_except_table657
+ GCC_except_table671
+ GCC_except_table674
+ GCC_except_table707
+ GCC_except_table745
+ GCC_except_table759
+ GCC_except_table835
+ _AXBShiftLeftEdgeEnabled.onceToken
+ _AXDeviceIsViridian
+ _AXHardwareKeyboardAttachmentReasonDescription
+ _AXHardwareKeyboardAttachmentReasonsResetNotification
+ _CFPreferencesGetAppBooleanValue
+ _CGRectContainsPoint
+ _CGRectIsEmpty
+ _CGRectIsNull
+ _GSEventIsHardwareKeyboardAttached
+ _GSEventSetHardwareKeyboardAttached
+ _MADisplayFilterPrefGetType
+ _MADisplayFilterPrefSetCategoryEnabled
+ _MADisplayFilterPrefSetType
+ _OBJC_CLASS_$_AXBKeyboardAttachmentManager
+ _OBJC_CLASS_$_AXHardwareKeyboardAttachmentState
+ _OBJC_CLASS_$_BKKeyboardHIDEventProcessorAccessibility
+ _OBJC_CLASS_$_BSAuditToken
+ _OBJC_CLASS_$___BKKeyboardHIDEventProcessorAccessibility_super
+ _OBJC_IVAR_$_AXBKeyboardAttachmentManager._deathWatchersByPID
+ _OBJC_IVAR_$_AXBKeyboardAttachmentManager._enabled
+ _OBJC_IVAR_$_AXBKeyboardAttachmentManager._lock
+ _OBJC_IVAR_$_AXBKeyboardAttachmentManager._state
+ _OBJC_METACLASS_$_AXBKeyboardAttachmentManager
+ _OBJC_METACLASS_$_BKKeyboardHIDEventProcessorAccessibility
+ _OBJC_METACLASS_$___BKKeyboardHIDEventProcessorAccessibility_super
+ __AXHitTestOverrides
+ __AXHitTestOverridesLock
+ __AXSUpdateGrayscaleEnabledCache
+ __OBJC_$_CLASS_METHODS_AXBKeyboardAttachmentManager
+ __OBJC_$_CLASS_METHODS_BKKeyboardHIDEventProcessorAccessibility(SafeCategory)
+ __OBJC_$_INSTANCE_METHODS_AXBKeyboardAttachmentManager
+ __OBJC_$_INSTANCE_METHODS_BKKeyboardHIDEventProcessorAccessibility
+ __OBJC_$_INSTANCE_VARIABLES_AXBKeyboardAttachmentManager
+ __OBJC_CLASS_RO_$_AXBKeyboardAttachmentManager
+ __OBJC_CLASS_RO_$_BKKeyboardHIDEventProcessorAccessibility
+ __OBJC_CLASS_RO_$___BKKeyboardHIDEventProcessorAccessibility_super
+ __OBJC_METACLASS_RO_$_AXBKeyboardAttachmentManager
+ __OBJC_METACLASS_RO_$_BKKeyboardHIDEventProcessorAccessibility
+ __OBJC_METACLASS_RO_$___BKKeyboardHIDEventProcessorAccessibility_super
+ __PROPERTIES_AXBBackTapSettingsMonitor
+ ___45+[AXBKeyboardAttachmentManager sharedManager]_block_invoke
+ ___56-[AXBKeyboardAttachmentManager setReason:active:forPID:]_block_invoke
+ ___67-[AXBKeyboardAttachmentManager enableWithInitialStateFromBackBoard]_block_invoke
+ ___69-[BKKeyboardHIDEventProcessorAccessibility _lock_setPrimaryKeyboard:]_block_invoke
+ ___AXBShiftLeftEdgeEnabled_block_invoke
+ ___AXBShiftLeftEdgeEnabled_block_invoke_2
+ ___block_descriptor_44_e8_32w_e5_v8?0lw32l8
+ __buddySetupDidComplete
+ _notify_post
+ _os_unfair_lock_assert_owner
+ _os_unfair_lock_lock
+ _os_unfair_lock_unlock
+ _sAXBShiftLeftEdgeEnabled
+ _symbolic _____Sg_ABt 26AccessibilitySharedSupport0A6ActionO
- GCC_except_table229
- GCC_except_table23
- GCC_except_table237
- GCC_except_table245
- GCC_except_table247
- GCC_except_table256
- GCC_except_table257
- GCC_except_table300
- GCC_except_table33
- GCC_except_table344
- GCC_except_table346
- GCC_except_table35
- GCC_except_table36
- GCC_except_table37
- GCC_except_table396
- GCC_except_table401
- GCC_except_table417
- GCC_except_table425
- GCC_except_table461
- GCC_except_table479
- GCC_except_table530
- GCC_except_table576
- GCC_except_table605
- GCC_except_table622
- GCC_except_table635
- GCC_except_table647
- GCC_except_table680
- GCC_except_table718
- GCC_except_table732
- GCC_except_table806
- _OBJC_CLASS_$_AXVoiceOverServer
CStrings:
+ "#"
+ "%@-colorfilter-toggle-testing"
+ "AXKEYBOARD: %{public}@ -> no write needed [%{public}@]"
+ "AXKEYBOARD: %{public}@ -> writing hardware keyboard attached=%d [%{public}@]"
+ "AXKEYBOARD: asking clients to resend reasons"
+ "AXKEYBOARD: backboardd primary keyboard changes can't be observed; accessibility keyboard reasons are disabled"
+ "AXKEYBOARD: enabled, backboardd reports real keyboard present=%d [%{public}@]"
+ "AXKEYBOARD: ignoring %{public}@ because primary keyboard changes can't be observed"
+ "AXKEYBOARD: malformed reason message: %{public}@"
+ "Accessibility feature was enabled during device setup, help banner will not be shown: VoiceOver=%{BOOL}d, SwitchControl=%{BOOL}d, TouchAccommodations=%{BOOL}d"
+ "BKHIDEventProcessorRegistry"
+ "BKKeyboardHIDEventProcessor"
+ "BKKeyboardHIDEventProcessorAccessibility"
+ "Buddy running: %{BOOL}d (Buddy pid: %d, setup complete: %{BOOL}d)"
+ "Denying request to set Guided Access enabled=%i: no bundle identifier for sender pid %d (process is gone, or is not bundled)."
+ "Device setup is in progress, not showing accessibility help banner"
+ "EdgeSwipeBandExpansionEnabled"
+ "Home click controller init: setup complete: %{BOOL}d, triple click options: %@"
+ "Home click controller transition %d %d %d (was %d %d %d), triple click options: %@"
+ "Home click controller transition deferred, setup is not complete yet. Retrying in 2s"
+ "Received request to set Guided Access enabled=%i from %{public}@ (pid %d), but GAXBackboard was nil."
+ "Removing Buddy triple click option left behind after setup completed"
+ "Updating Buddy VoiceOver status: requires Buddy triple click: %{BOOL}d, triple click options: %@, VoiceOver: %{BOOL}d"
+ "_appTransition entry: buddy=%{BOOL}d setupComplete=%{BOOL}d loginUI=%{BOOL}d setupAdj=%{BOOL}d checkerBoardScenario=%{BOOL}d voEnabled=%{BOOL}d"
+ "_lock_setPrimaryKeyboard:"
+ "_startVoiceOverSequence: VO already enabled, toggling"
+ "_startVoiceOverSequence: voEnabled=%{BOOL}d checkerBoardScenario=%{BOOL}d buddy=%{BOOL}d"
+ "_toggleVoiceOver entry: voEnabled(before)=%{BOOL}d usageConfirmed=%{BOOL}d"
+ "active"
+ "allUsableDeviceProperties"
+ "backboardd primary keyboard present %d->%d"
+ "com.apple.backboardd"
+ "com.apple.purplebuddy.setupdone"
+ "eventProcessorOfClass:"
+ "pid %d exited"
+ "reason"
+ "reason %@ active=%d from pid %d"
+ "reconciling with system attached=%d"
- "Home click controller transition %d %d %d"
- "Received request to set Guided Access enabled=%i, but GAXBackboard was nil."
```
