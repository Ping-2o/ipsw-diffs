## CallsAppUI

> `/System/Library/AccessibilityBundles/CallsAppUI.axbundle/CallsAppUI`

```diff

-3048.0.0.0.0
-  __TEXT.__text: 0x39c
-  __TEXT.__objc_methlist: 0x74
-  __TEXT.__cstring: 0xe5
-  __TEXT.__unwind_info: 0x80
+3050.3.23.0.0
+  __TEXT.__text: 0x570
+  __TEXT.__objc_methlist: 0xd4
+  __TEXT.__cstring: 0x1b4
+  __TEXT.__unwind_info: 0x98
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
   __DATA_CONST.__const: 0x40
-  __DATA_CONST.__objc_classlist: 0x18
+  __DATA_CONST.__objc_classlist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xa0
-  __DATA_CONST.__objc_superrefs: 0x8
+  __DATA_CONST.__objc_selrefs: 0xc8
+  __DATA_CONST.__objc_superrefs: 0x10
   __DATA_CONST.__got: 0x28
   __AUTH_CONST.__const: 0x60
-  __AUTH_CONST.__cfstring: 0x120
-  __AUTH_CONST.__objc_const: 0x1b0
+  __AUTH_CONST.__cfstring: 0x1e0
+  __AUTH_CONST.__objc_const: 0x2d0
   __AUTH_CONST.__auth_got: 0x0
+  __AUTH.__objc_data: 0xa0
   __DATA_DIRTY.__objc_data: 0xf0
   __DATA_DIRTY.__bss: 0x10
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libAXSafeCategoryBundle.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 748A5F73-56FC-3909-8C5D-AC916AF29CCD
-  Functions: 11
-  Symbols:   60
-  CStrings:  13
+  UUID: 4E7AA774-77A0-306D-91BF-340EBBDC59D0
+  Functions: 17
+  Symbols:   76
+  CStrings:  20
 
Symbols:
+ +[SectionnedCollectionViewControllerAccessibility _accessibilityPerformValidations:]
+ +[SectionnedCollectionViewControllerAccessibility(SafeCategory) safeCategoryBaseClass]
+ +[SectionnedCollectionViewControllerAccessibility(SafeCategory) safeCategoryTargetClassName]
+ -[SectionnedCollectionViewControllerAccessibility _accessibilityLoadAccessibilityInformation]
+ -[SectionnedCollectionViewControllerAccessibility _axAllowContentBehindContentUnavailableView]
+ -[SectionnedCollectionViewControllerAccessibility setContentUnavailableConfiguration:]
+ _OBJC_CLASS_$_SectionnedCollectionViewControllerAccessibility
+ _OBJC_CLASS_$___SectionnedCollectionViewControllerAccessibility_super
+ _OBJC_METACLASS_$_SectionnedCollectionViewControllerAccessibility
+ _OBJC_METACLASS_$___SectionnedCollectionViewControllerAccessibility_super
+ __OBJC_$_CLASS_METHODS_SectionnedCollectionViewControllerAccessibility(SafeCategory)
+ __OBJC_$_INSTANCE_METHODS_SectionnedCollectionViewControllerAccessibility
+ __OBJC_CLASS_RO_$_SectionnedCollectionViewControllerAccessibility
+ __OBJC_CLASS_RO_$___SectionnedCollectionViewControllerAccessibility_super
+ __OBJC_METACLASS_RO_$_SectionnedCollectionViewControllerAccessibility
+ __OBJC_METACLASS_RO_$___SectionnedCollectionViewControllerAccessibility_super
Functions:
~ ___49+[AXCallsAppUIGlue accessibilityInitializeBundle]_block_invoke_3 : 20 -> 92
~ +[RecentsViewControllerAccessibility _accessibilityPerformValidations:] : 124 -> 148
CStrings:
+ "@"
+ "CallsAppUI.SectionnedCollectionViewController"
+ "SectionnedCollectionViewControllerAccessibility"
+ "UICollectionViewController"
+ "UIViewController"
+ "_contentUnavailableWrapperView"
+ "setContentUnavailableConfiguration:"
```
