## backboardd

> `/usr/libexec/backboardd`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__auth_ptr`

```diff

-877.0.0.0.0
-  __TEXT.__text: 0x58a64
-  __TEXT.__auth_stubs: 0x1550
-  __TEXT.__objc_stubs: 0x9e80
-  __TEXT.__objc_methlist: 0x4a0c
+877.3.10.0.0
+  __TEXT.__text: 0x5b220
+  __TEXT.__auth_stubs: 0x15a0
+  __TEXT.__objc_stubs: 0xa0e0
+  __TEXT.__objc_methlist: 0x4b64
   __TEXT.__const: 0x320
   __TEXT.__dlopen_cstrs: 0x62
-  __TEXT.__gcc_except_tab: 0x770
-  __TEXT.__objc_methname: 0xdbe8
-  __TEXT.__objc_classname: 0x13c1
-  __TEXT.__cstring: 0x4cd3
-  __TEXT.__objc_methtype: 0x2ed7
-  __TEXT.__oslogstring: 0x7144
-  __TEXT.__unwind_info: 0x15e0
-  __DATA_CONST.__const: 0x3318
-  __DATA_CONST.__cfstring: 0x5000
-  __DATA_CONST.__objc_classlist: 0x338
-  __DATA_CONST.__objc_protolist: 0x240
+  __TEXT.__gcc_except_tab: 0x760
+  __TEXT.__objc_methname: 0xde08
+  __TEXT.__objc_classname: 0x13fd
+  __TEXT.__cstring: 0x4d5e
+  __TEXT.__objc_methtype: 0x2ec3
+  __TEXT.__oslogstring: 0x74a3
+  __TEXT.__unwind_info: 0x1658
+  __DATA_CONST.__const: 0x3398
+  __DATA_CONST.__cfstring: 0x5080
+  __DATA_CONST.__objc_classlist: 0x340
+  __DATA_CONST.__objc_protolist: 0x248
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x98
-  __DATA_CONST.__objc_superrefs: 0x270
+  __DATA_CONST.__objc_superrefs: 0x278
   __DATA_CONST.__linkguard: 0x18
   __DATA_CONST.__objc_doubleobj: 0x40
-  __DATA_CONST.__objc_intobj: 0x1f8
+  __DATA_CONST.__objc_intobj: 0x228
   __DATA_CONST.__objc_arraydata: 0x20
   __DATA_CONST.__objc_dictobj: 0x28
-  __DATA_CONST.__auth_got: 0xab8
-  __DATA_CONST.__got: 0x898
+  __DATA_CONST.__auth_got: 0xae0
+  __DATA_CONST.__got: 0x8a0
   __DATA_CONST.__auth_ptr: 0x10
-  __DATA.__objc_const: 0xaf20
-  __DATA.__objc_selrefs: 0x30e8
-  __DATA.__objc_ivar: 0x7fc
-  __DATA.__objc_data: 0x2030
-  __DATA.__data: 0x1b88
+  __DATA.__objc_const: 0xb1a0
+  __DATA.__objc_selrefs: 0x3158
+  __DATA.__objc_ivar: 0x814
+  __DATA.__objc_data: 0x2080
+  __DATA.__data: 0x1be8
   __DATA.__bss: 0x340
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/liblockdown.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsp.dylib
-  UUID: BFD04CD7-A5F5-314C-9470-3494B9177E03
-  Functions: 1904
-  Symbols:   618
-  CStrings:  4091
+  UUID: F6B22414-E1AD-30C0-9E70-24639CD120B4
+  Functions: 1943
+  Symbols:   623
+  CStrings:  4133
 
Symbols:
+ _IOHIDServiceGetRegistryID
+ _NSStringFromBKSHIDUISensorDisplayState
+ __os_feature_enabled_impl
+ _dispatch_get_specific
+ _dispatch_queue_set_specific
CStrings:
+ "%{public}@ blanked: %{BOOL}u (UI sensor display state: %{public}@)"
+ "%{public}@: ignoring display state %{public}@ from non-shell mode: %{public}@"
+ "@\"<BKDisplayRenderOverlayPresentable>\""
+ "@16@?0@\"BKHIDUISensorController\"8"
+ "Apple Logo for display %{public}@ (%{public}@) is laid out for the legacy main display: PUIProgressWindow can't target other displays"
+ "Apple Logo for display %{public}@ (%{public}@): %{public}@"
+ "BKDisplayRenderOverlayPresentable"
+ "BKDisplayRenderOverlaySet"
+ "Current bootUI for display %{public}@ is an Apple Logo, level %g"
+ "Current bootUI for display %{public}@ is the spinny, level %g"
+ "Current bootUI for display %{public}@ is the spinny: it is not the legacy main display and the Apple Logo is not supported on multiple displays, level %g"
+ "RouteDoubleTapForVI"
+ "SpringBoard"
+ "T@\"NSArray\",R,N"
+ "TB,R,N,GisEmpty"
+ "Using %{public}@ for %{public}@"
+ "Using default display for %{public}@"
+ "_blankedLock"
+ "_blankedLock_litDisplayUUIDKeys"
+ "_capsLockStateExpirationInterval"
+ "_displaysForBootUI"
+ "_isSqueezeRoutingOwnedBySpringBoard"
+ "_lock_allKeyboardsBySenderID"
+ "_lock_countOfKeyboardsRequiringAllSmartCoverHESDisengagedForOpen"
+ "_lock_downModifierKeys"
+ "_lock_eventRecognizers"
+ "_lock_expireCapsLockStateForProductIdentifier:generation:"
+ "_lock_globalActiveModifiers"
+ "_lock_keyCommandsToAuthenticate"
+ "_lock_keyDownToEventSequence"
+ "_lock_keyboardGeneration"
+ "_lock_keyboardLayout"
+ "_lock_keyboardObserverAssertion"
+ "_lock_primaryKeyboardInfo"
+ "_lock_productIdentifierWithCapsLockActiveToGeneration"
+ "_lock_senderIDToKeysDown"
+ "_lock_senderIDsWithModifiersOnly"
+ "_lock_usableKeyboards"
+ "_members"
+ "_overlayForDisplays:level:"
+ "_queue_appendDescriptionToStream:"
+ "_sensorDisplayUUIDKeys"
+ "_sensorObservations"
+ "addOverlay(%d-%{public}@): Adding the overlay: %{public}@"
+ "addOverlay(%d-%{public}@): no displays to add the overlay to"
+ "addUnderlay: Adding the underlay: %{public}@"
+ "addUnderlay: no displays to add the underlay to"
+ "allDisplaysAreBlanked"
+ "appendCollection:withName:itemBlock:"
+ "arrayWithCapacity:"
+ "dismissWhenUnsustained"
+ "errorDescription"
+ "expiring caps lock state for keyboard %{public}@"
+ "initWithOptions:contextLevel:appearance:targetDisplayUniqueId:"
+ "initWithOverlays:"
+ "initial ringer state:%{public}@ service:0x%llX"
+ "instancesRespondToSelector:"
+ "isEmpty"
+ "isSupportedOnMultipleDisplays"
+ "no ringer switch state from %lu matching services"
+ "overlaySustained"
+ "overlays"
+ "screenOwner"
+ "screenOwnerPID"
+ "setDisplayState:"
+ "setInterstitial:"
+ "setWithOverlays:"
+ "targetDisplayUniqueIdForDisplay:"
- "@\"BKDisplayRenderOverlay\""
- "Current bootUI is an Apple Logo"
- "Current bootUI is the spinny, level %@"
- "T@\"BKDisplayRenderOverlay\",&,N,V_overlay"
- "T@\"BKDisplayRenderOverlay\",&,N,V_underlay"
- "_allKeyboardsBySenderID"
- "_countOfKeyboardsRequiringAllSmartCoverHESDisengagedForOpen"
- "_downModifierKeys"
- "_eventRecognizers"
- "_globalActiveModifiers"
- "_keyCommandsToAuthenticate"
- "_keyDownToEventSequence"
- "_keyboardGeneration"
- "_keyboardObserverAssertion"
- "_primaryKeyboardInfo"
- "_probeCoverSensorsFromContext:deviceUsagePage:deviceUsage:available:engaged:attached:unknownState:"
- "_productIdentifierWithCapsLockActiveToGeneration"
- "_senderIDToKeysDown"
- "_senderIDsWithModifiersOnly"
- "_usableKeyboards"
- "addOverlay(%d-%{public}@): Adding the overlay"
- "addUnderlay:  Adding the underlay"
- "initial ringer state:%{public}@"
- "setOverlay:"
- "setUnderlay:"
- "v64@0:8@16I24I28^Q32^Q40^B48^B56"
```
