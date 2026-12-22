## UserNotificationsUIKit

> `/System/Library/AccessibilityBundles/UserNotificationsUIKit.axbundle/UserNotificationsUIKit`

```diff

-3048.0.0.0.0
-  __TEXT.__text: 0xe0e8
-  __TEXT.__objc_methlist: 0x1354
+3050.3.23.0.0
+  __TEXT.__text: 0xe9e8
+  __TEXT.__objc_methlist: 0x137c
   __TEXT.__const: 0x38
-  __TEXT.__gcc_except_tab: 0x288
-  __TEXT.__cstring: 0x2916
-  __TEXT.__oslogstring: 0xb9
-  __TEXT.__unwind_info: 0x5d8
+  __TEXT.__gcc_except_tab: 0x2d4
+  __TEXT.__cstring: 0x29ff
+  __TEXT.__oslogstring: 0x1b0
+  __TEXT.__unwind_info: 0x608
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x488
+  __DATA_CONST.__const: 0x4d8
   __DATA_CONST.__objc_classlist: 0x260
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x8b0
+  __DATA_CONST.__objc_selrefs: 0x900
   __DATA_CONST.__objc_superrefs: 0xc0
-  __DATA_CONST.__got: 0x170
+  __DATA_CONST.__got: 0x178
   __AUTH_CONST.__const: 0x2e0
-  __AUTH_CONST.__cfstring: 0x2ee0
+  __AUTH_CONST.__cfstring: 0x2fa0
   __AUTH_CONST.__objc_const: 0x2b00
   __AUTH_CONST.__objc_intobj: 0x90
   __AUTH_CONST.__auth_got: 0x0

   - /usr/lib/libAccessibility.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: CDECA35F-A537-35DF-A1BA-EC75E6277F1F
-  Functions: 423
-  Symbols:   1012
-  CStrings:  415
+  UUID: E4FB37B4-A888-3BB4-9B67-EFA50E6CA4C5
+  Functions: 433
+  Symbols:   1027
+  CStrings:  424
 
Symbols:
+ -[NCNotificationListCellAccessibility _axActionPresentsOptionsMenu:]
+ -[NCNotificationListCellAccessibility _axHintedOpenAction]
+ -[NCNotificationListCellAccessibility _axNotificationContentLabel]
+ -[NCNotificationListCellAccessibility _axPresentOptionsMenuForAction:]
+ GCC_except_table180
+ GCC_except_table185
+ GCC_except_table196
+ GCC_except_table208
+ GCC_except_table246
+ GCC_except_table248
+ GCC_except_table327
+ GCC_except_table330
+ GCC_except_table333
+ GCC_except_table353
+ GCC_except_table366
+ GCC_except_table368
+ GCC_except_table390
+ _OBJC_CLASS_$_UIAction
+ ___57-[NCNotificationListCellAccessibility accessibilityLabel]_block_invoke
+ ___58-[NCNotificationListCellAccessibility _axHintedOpenAction]_block_invoke
+ ___58-[NCNotificationListCellAccessibility _axHintedOpenAction]_block_invoke_2
+ ___65-[NCNotificationListCellAccessibility axCustomActionsForActions:]_block_invoke_4
+ ___65-[NCNotificationListCellAccessibility axCustomActionsForActions:]_block_invoke_5
+ ___70-[NCNotificationListCellAccessibility _axPresentOptionsMenuForAction:]_block_invoke
+ ___70-[NCNotificationListCellAccessibility _axPresentOptionsMenuForAction:]_block_invoke_2
+ ___block_descriptor_48_e8_32s40s_e37_B16?0"UIAccessibilityCustomAction"8ls32l8s40l8
+ ___block_descriptor_48_e8_32s40w_e5_v8?0lw40l8s32l8
+ __os_log_error_impl
+ _kAXForceUpdateChangeToken
- -[NCNotificationListCellAccessibility _accessibilityOpenAction]
- GCC_except_table190
- GCC_except_table192
- GCC_except_table236
- GCC_except_table238
- GCC_except_table317
- GCC_except_table320
- GCC_except_table323
- GCC_except_table343
- GCC_except_table348
- GCC_except_table356
- GCC_except_table380
- _OBJC_CLASS_$_UIControl
- ___63-[NCNotificationListCellAccessibility _accessibilityOpenAction]_block_invoke
CStrings:
+ "Notification cell activate: performing hinted Open action"
+ "Notification cell label empty on read; forcing static content setup"
+ "VoiceOver could not locate the notification options menu button after revealing supplementary actions; hiding them again"
+ "_nc_menuDescriptor"
+ "_staticContentProviderLoadingIfNecessary"
+ "hideActionButtonsAnimated:fastAnimation:completion:"
+ "revealSupplementaryActionsWithCompletion:"
+ "senderForActionWithIdentifier:"
+ "shouldShowDefaultActionForNotificationListCell:"
```
