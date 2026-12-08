## UIKitCore

> `/System/Library/PrivateFrameworks/UIKitCore.framework/UIKitCore`

```diff

 9127.2.11.0.0
-  __TEXT.__text: 0x1c8d6e0
+  __TEXT.__text: 0x1c8be1c
   __TEXT.__delay_helper: 0x1bc
   __TEXT.__init_offsets: 0x4
   __TEXT.__objc_methlist: 0x1a5810

   __TEXT.__swift5_protos: 0x260
   __TEXT.__swift5_proto: 0x27e0
   __TEXT.__swift5_types: 0x1d64
-  __TEXT.__cstring: 0x100ec2
-  __TEXT.__oslogstring: 0x566db
+  __TEXT.__cstring: 0x100e57
+  __TEXT.__oslogstring: 0x5663a
   __TEXT.__swift_as_entry: 0x2a4
   __TEXT.__swift_as_ret: 0x228
   __TEXT.__swift_as_cont: 0x4e4

   __TEXT.__swift5_types2: 0x4
   __TEXT.__gcc_except_tab: 0x27f04
   __TEXT.__ustring: 0x2a1c
-  __TEXT.__unwind_info: 0x6ffd0
+  __TEXT.__unwind_info: 0x6ffc8
   __TEXT.__eh_frame: 0xc4cc
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_selrefs: 0x97a18
   __DATA_CONST.__objc_protorefs: 0xe28
   __DATA_CONST.__objc_superrefs: 0x7618
-  __DATA_CONST.__objc_arraydata: 0x4570
+  __DATA_CONST.__objc_arraydata: 0x4548
   __DATA_CONST.__got: 0x9390
   __AUTH_CONST.__const: 0x85510
-  __AUTH_CONST.__cfstring: 0xb47a0
+  __AUTH_CONST.__cfstring: 0xb4740
   __AUTH_CONST.__objc_const: 0x281698
   __AUTH_CONST.__weak_auth_got: 0x18
-  __AUTH_CONST.__objc_arrayobj: 0x3048
+  __AUTH_CONST.__objc_arrayobj: 0x3030
   __AUTH_CONST.__objc_doubleobj: 0x13d0
   __AUTH_CONST.__objc_intobj: 0x5058
   __AUTH_CONST.__objc_dictobj: 0x730
   __AUTH_CONST.__objc_floatobj: 0x60
-  __AUTH_CONST.__auth_got: 0x8aa8
+  __AUTH_CONST.__auth_got: 0x8a98
   __AUTH.__objc_data: 0x51b10
   __AUTH.__data: 0xb708
   __DATA.__objc_ivar: 0x11f54

   __DATA.__objc_stublist: 0x28
   __DATA.__crash_info: 0x148
   __DATA.__common: 0x3940
-  __DATA.__bss: 0x41900
+  __DATA.__bss: 0x41788
   __DATA_DIRTY.__objc_ivar: 0x8a3c
   __DATA_DIRTY.__objc_data: 0x34ea8
   __DATA_DIRTY.__uikit_ip: 0x13e0
   __DATA_DIRTY.__data: 0xb990
-  __DATA_DIRTY.__bss: 0x17338
+  __DATA_DIRTY.__bss: 0x17410
   __DATA_DIRTY.__common: 0x688
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/Accessibility.framework/Accessibility

   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
   - /usr/lib/xr/libRuntimeSupport.dylib
-  Functions: 185342
-  Symbols:   229570
-  CStrings:  34084
+  Functions: 185341
+  Symbols:   229551
+  CStrings:  34078
 
Symbols:
+ _activeKeyboard
- __UIKBHTVerifyFrameworkDepth
- __verifyClient.didReport
- _acceptAutocorrection._UIKBHT_hit
- _activeKeyboardSceneDelegate._UIKBHT_hit
- _addSubview:._UIKBHT_hit
- _autocorrectionController._UIKBHT_hit
- _candidateController._UIKBHT_hit
- _candidateViewController._UIKBHT_hit
- _compatibilityViewController._UIKBHT_hit
- _inlineTextCompletionController._UIKBHT_hit
- _inputManager._UIKBHT_hit
- _predictionViewController._UIKBHT_hit
- _predictiveViewController._UIKBHT_hit
- _remoteKeyboardWindowForScene:create:._UIKBHT_hit
- _remoteTextInputPartner._UIKBHT_hit
- _rootViewController._UIKBHT_hit
- _sharedInstance._UIKBHT_hit
- _strncmp
- _thread_stack_pcs
- _window._UIKBHT_hit
Functions:
~ -[_UIKeyboardStateManager setSuggestions:] : 584 -> 384
~ -[_UIKeyboardStateManager inputManager] : 280 -> 72
~ -[_UIKeyboardStateManager autocorrectionController] : 248 -> 8
~ -[_UIKeyboardStateManager remoteTextInputPartner] : 384 -> 184
~ -[_UIKeyboardStateManager inlineTextCompletionController] : 248 -> 8
~ +[_UIKeyboardArbiterClient automaticSharedArbiterClient] : 288 -> 72
~ -[UISystemInputAssistantViewController predictiveViewController] : 260 -> 20
~ -[UISystemInputAssistantViewController predictionViewController] : 384 -> 180
~ -[UISystemInputAssistantViewController candidateViewController] : 324 -> 120
~ -[UISystemInputAssistantViewController compatibilityViewController] : 324 -> 120
~ +[UIKeyboardViewController _verifyClient] : 320 -> 4
~ +[UIKeyboardSceneDelegate activeKeyboardSceneDelegate] : 288 -> 80
~ -[UIInputSetContainerView addSubview:] : 292 -> 56
~ -[UIKeyboard window] : 280 -> 68
~ +[UIKeyboard activeKeyboard] : 248 -> 12
~ -[UIKeyboard acceptAutocorrection] : 352 -> 148
~ ___44+[UIKeyboard usingEndInputSessionCompletion]_block_invoke : 424 -> 420
~ +[UIKeyboard isMajelEnabled] : 144 -> 148
~ +[UIKeyboardImpl sharedInstance] : 264 -> 8
~ +[UIKeyboardImpl activeInstance] : 248 -> 12
~ -[UIKeyboardImpl window] : 280 -> 68
~ -[UIKeyboardImpl candidateController] : 260 -> 20
~ -[UIKeyboardImpl autocorrectionController] : 272 -> 20
~ -[UIKeyboardImpl inlineTextCompletionController] : 272 -> 20
~ -[_UIRemoteKeyboards remoteKeyboardWindowForScene:create:] : 1084 -> 892
~ +[_UIRemoteKeyboards sharedRemoteKeyboards] : 384 -> 180
~ +[_UISmartReplyFeedbackManager showReportConcernUI] : 8 -> 68
~ -[UITrackingWindowView addSubview:] : 292 -> 56
- __UIKBHTVerifyFrameworkDepth
~ -[UITextEffectsWindow rootViewController] : 280 -> 68
~ -[UITextEffectsWindow addSubview:] : 428 -> 236
CStrings:
+ "FeedbackFCSBehavior"
- "%{public}@ Called into an unapproved SPI."
- "/System/Library/"
- "Unknown UIKeyboardViewController client (bundleID=%@)"
- "Verify UIKeyboardViewController client (bundleID=%@, isKnown=%s)"
- "com.apple.ContactsUI.MonogramPosterExtension"
- "com.apple.QuickboardViewService"
- "keyboard_spi_caller_verification"
```
