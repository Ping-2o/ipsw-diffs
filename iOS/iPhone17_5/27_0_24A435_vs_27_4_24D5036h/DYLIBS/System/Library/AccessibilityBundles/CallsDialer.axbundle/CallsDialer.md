## CallsDialer

> `/System/Library/AccessibilityBundles/CallsDialer.axbundle/CallsDialer`

```diff

-3048.0.0.0.0
-  __TEXT.__text: 0x2e3c
+3050.3.23.0.0
+  __TEXT.__text: 0x2e20
   __TEXT.__objc_methlist: 0x500
   __TEXT.__const: 0x18
   __TEXT.__gcc_except_tab: 0x8c
   __TEXT.__cstring: 0x970
   __TEXT.__ustring: 0x72
-  __TEXT.__unwind_info: 0x1a8
+  __TEXT.__unwind_info: 0x1a0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__const: 0x1c0
   __DATA_CONST.__objc_classlist: 0xa8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x370
+  __DATA_CONST.__objc_selrefs: 0x378
   __DATA_CONST.__objc_superrefs: 0x48
   __DATA_CONST.__got: 0x110
   __AUTH_CONST.__const: 0xc0

   - /usr/lib/libAXSafeCategoryBundle.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: BF2BBCF2-8EE1-3E7E-8E43-116AAC8B75A5
+  UUID: DBA3DA35-914F-3D6D-A902-1D04C1E0CF22
   Functions: 109
   Symbols:   323
   CStrings:  121
Symbols:
+ -[PHHandsetDialerResizableButtonAccessibility accessibilityHint]
+ -[PHHandsetDialerViewAccessibility _axAnnotateCallButton:]
+ ___58-[PHHandsetDialerViewAccessibility _axAnnotateCallButton:]_block_invoke
+ ___64-[PHHandsetDialerResizableButtonAccessibility accessibilityHint]_block_invoke
- -[PHHandsetDialerResizableButtonAccessibility accessibilityValue]
- -[PHHandsetDialerViewAccessibility _axAnnotateCallButton]
- ___57-[PHHandsetDialerViewAccessibility _axAnnotateCallButton]_block_invoke
- ___65-[PHHandsetDialerResizableButtonAccessibility accessibilityValue]_block_invoke
Functions:
~ -[PHHandsetDialerViewAccessibility _accessibilityLoadAccessibilityInformation] : 76 -> 108
~ -[PHHandsetDialerViewAccessibility newCallButton] : 84 -> 88
~ -[PHHandsetDialerViewAccessibility _axAnnotateCallButton] -> -[PHHandsetDialerViewAccessibility _axAnnotateCallButton:] : 80 -> 16
```
