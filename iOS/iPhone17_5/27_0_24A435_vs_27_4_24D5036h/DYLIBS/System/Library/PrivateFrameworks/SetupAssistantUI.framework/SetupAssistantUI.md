## SetupAssistantUI

> `/System/Library/PrivateFrameworks/SetupAssistantUI.framework/SetupAssistantUI`

```diff

-5411.101.0.0.0
-  __TEXT.__text: 0x237f8
-  __TEXT.__objc_methlist: 0x36a0
+5412.2.6.0.0
+  __TEXT.__text: 0x23e4c
+  __TEXT.__objc_methlist: 0x3738
   __TEXT.__const: 0x334
-  __TEXT.__cstring: 0x8c7
+  __TEXT.__cstring: 0x907
   __TEXT.__gcc_except_tab: 0x2a8
-  __TEXT.__oslogstring: 0x1248
+  __TEXT.__oslogstring: 0x12c8
   __TEXT.__dlopen_cstrs: 0x37f
   __TEXT.__constg_swiftt: 0xc8
   __TEXT.__swift5_typeref: 0x138

   __TEXT.__swift_as_entry: 0x14
   __TEXT.__swift_as_ret: 0x14
   __TEXT.__swift_as_cont: 0xc
-  __TEXT.__unwind_info: 0xa40
+  __TEXT.__unwind_info: 0xa48
   __TEXT.__eh_frame: 0x168
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
   __DATA_CONST.__const: 0x768
-  __DATA_CONST.__objc_classlist: 0x180
+  __DATA_CONST.__objc_classlist: 0x190
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x138
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2428
+  __DATA_CONST.__objc_selrefs: 0x24b0
   __DATA_CONST.__objc_protorefs: 0x38
   __DATA_CONST.__objc_superrefs: 0x118
-  __DATA_CONST.__got: 0x488
+  __DATA_CONST.__got: 0x498
   __AUTH_CONST.__const: 0x2d8
-  __AUTH_CONST.__cfstring: 0x7c0
-  __AUTH_CONST.__objc_const: 0x59a8
+  __AUTH_CONST.__cfstring: 0x820
+  __AUTH_CONST.__objc_const: 0x5bd0
   __AUTH_CONST.__objc_intobj: 0x60
   __AUTH_CONST.__auth_got: 0x640
-  __AUTH.__objc_data: 0xea8
+  __AUTH.__objc_data: 0xf48
   __AUTH.__data: 0xe8
-  __DATA.__objc_ivar: 0x2a0
+  __DATA.__objc_ivar: 0x2b0
   __DATA.__data: 0xd68
   __DATA.__bss: 0x130
   __DATA_DIRTY.__objc_data: 0xa0

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 80D10898-8F90-34F0-B371-02F80621E835
-  Functions: 928
-  Symbols:   1977
-  CStrings:  209
+  UUID: 21F977C7-BC84-3F6B-B11C-E921D18DED36
+  Functions: 938
+  Symbols:   2004
+  CStrings:  213
 
Symbols:
+ +[BFFPasscodeNextButton configureNextButtonForNavigationItem:visible:title:target:action:animated:]
+ -[BFFFaceIDViewController _detailText]
+ -[BFFFaceIDViewController setShowsAdultAgeVerificationDetail:]
+ -[BFFFaceIDViewController showsAdultAgeVerificationDetail]
+ -[BFFFinishSetupAdaptiveModalPresentationControllerDelegate adaptivePresentationStyleForPresentationController:traitCollection:]
+ -[BFFFinishSetupModalNavigationController presentation]
+ -[BFFFinishSetupModalNavigationController setPresentation:]
+ -[BFFFinishSetupModalNavigationController viewDidLayoutSubviews]
+ -[BFFFinishSetupTouchIDViewController hasBlackBackground]
+ -[BFFFinishSetupViewController _presentationMode]
+ -[BFFFinishSetupViewController adaptiveModalPresentationControllerDelegate]
+ -[BFFFinishSetupViewController setAdaptiveModalPresentationControllerDelegate:]
+ GCC_except_table27
+ GCC_except_table30
+ _OBJC_CLASS_$_BFFFinishSetupAdaptiveModalPresentationControllerDelegate
+ _OBJC_CLASS_$_BFFPasscodeNextButton
+ _OBJC_CLASS_$_UIBarButtonItemGroup
+ _OBJC_IVAR_$_BFFFaceIDViewController._showsAdultAgeVerificationDetail
+ _OBJC_IVAR_$_BFFFinishSetupModalNavigationController._presentation
+ _OBJC_IVAR_$_BFFFinishSetupViewController._adaptiveModalPresentationControllerDelegate
+ _OBJC_IVAR_$_BFFNavBarSpinnerManager._savedPinnedTrailingGroups
+ _OBJC_IVAR_$_BFFPasscodeViewController._nextButton
+ _OBJC_METACLASS_$_BFFFinishSetupAdaptiveModalPresentationControllerDelegate
+ _OBJC_METACLASS_$_BFFPasscodeNextButton
+ __OBJC_$_CLASS_METHODS_BFFPasscodeNextButton
+ __OBJC_$_INSTANCE_METHODS_BFFFinishSetupAdaptiveModalPresentationControllerDelegate
+ __OBJC_$_PROP_LIST_BFFFinishSetupAdaptiveModalPresentationControllerDelegate
+ __OBJC_CLASS_PROTOCOLS_$_BFFFinishSetupAdaptiveModalPresentationControllerDelegate
+ __OBJC_CLASS_RO_$_BFFFinishSetupAdaptiveModalPresentationControllerDelegate
+ __OBJC_CLASS_RO_$_BFFPasscodeNextButton
+ __OBJC_METACLASS_RO_$_BFFFinishSetupAdaptiveModalPresentationControllerDelegate
+ __OBJC_METACLASS_RO_$_BFFPasscodeNextButton
- -[BFFFinishSetupModalNavigationController isPad]
- -[BFFFinishSetupModalNavigationController setIsPad:]
- GCC_except_table26
- GCC_except_table29
- _OBJC_IVAR_$_BFFFinishSetupModalNavigationController._isPad
CStrings:
+ "%@\n\n%@"
+ "FACE_ID_ADULT_AGE_VERIFICATION_DETAIL"
+ "Finish setup adaptive presentation style for horizontal size class %@ vertical size class %@ => %@"
+ "chevron.forward"
+ "did create _navigationController: %@ presentation: %lu"
- "did create _navigationController: %@"
```
