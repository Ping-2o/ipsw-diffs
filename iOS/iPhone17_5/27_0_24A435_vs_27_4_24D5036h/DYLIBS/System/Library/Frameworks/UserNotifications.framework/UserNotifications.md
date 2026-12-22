## UserNotifications

> `/System/Library/Frameworks/UserNotifications.framework/UserNotifications`

```diff

-720.0.0.0.0
-  __TEXT.__text: 0x2f830
-  __TEXT.__objc_methlist: 0x37f8
-  __TEXT.__cstring: 0x3661
+720.4.4.0.0
+  __TEXT.__text: 0x2fddc
+  __TEXT.__objc_methlist: 0x3848
+  __TEXT.__cstring: 0x3697
   __TEXT.__const: 0xd0
   __TEXT.__gcc_except_tab: 0x224
   __TEXT.__oslogstring: 0x2118
   __TEXT.__dlopen_cstrs: 0x8a
-  __TEXT.__unwind_info: 0xd80
+  __TEXT.__unwind_info: 0xd98
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xb80
+  __DATA_CONST.__const: 0xb88
   __DATA_CONST.__objc_classlist: 0x1a8
   __DATA_CONST.__objc_catlist: 0x68
   __DATA_CONST.__objc_protolist: 0xb0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1ca8
+  __DATA_CONST.__objc_selrefs: 0x1ce0
   __DATA_CONST.__objc_protorefs: 0x38
   __DATA_CONST.__objc_superrefs: 0x138
   __DATA_CONST.__got: 0x3b8
   __AUTH_CONST.__const: 0x3a0
-  __AUTH_CONST.__cfstring: 0x35a0
+  __AUTH_CONST.__cfstring: 0x35c0
   __AUTH_CONST.__objc_const: 0xa7d8
   __AUTH_CONST.__objc_intobj: 0x18
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x690
+  __AUTH.__objc_data: 0x410
   __DATA.__objc_ivar: 0x358
   __DATA.__data: 0x848
   __DATA.__bss: 0x88
-  __DATA_DIRTY.__objc_data: 0xa00
+  __DATA_DIRTY.__objc_data: 0xc80
   __DATA_DIRTY.__bss: 0x98
   __DATA_DIRTY.__common: 0xb0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/SoftLinking.framework/SoftLinking
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 313E441D-D660-3862-9484-09B8CBF95B9C
-  Functions: 1369
-  Symbols:   2327
-  CStrings:  646
+  UUID: D3B0B8CD-0A1F-38D5-B2F2-89F4DD3219A5
+  Functions: 1376
+  Symbols:   2335
+  CStrings:  648
 
Symbols:
+ -[UNNotification(ClientSanitization) clientSanitizedNotification]
+ -[UNNotificationContent(ClientSanitization) clientSanitizedContent]
+ -[UNNotificationRequest(ClientSanitization) clientSanitizedRequest]
+ -[_UNNotificationCommunicationContext(ClientSanitization) clientSanitizedCommunicationContext]
+ -[_UNNotificationContact(ClientSanitization) clientSanitizedContact]
+ -[_UNNotificationContact(ClientSanitization) hasResolvedContactProperties]
+ _UNCOnenessAvatarSync
+ __OBJC_$_CLASS_METHODS__UNNotificationContact(Private|ClientSanitization|UserNotifications_INPerson)
+ __OBJC_$_INSTANCE_METHODS_UNNotification(ClientSanitization)
+ __OBJC_$_INSTANCE_METHODS_UNNotificationContent(ClientSanitization|UserNotifications_INStartCallIntentIntent|UserNotifications_INSendMessageIntent|UserNotifications_INStartCallIntentIntent|UserNotifications_UNNotificationAttributedMessageContext)
+ __OBJC_$_INSTANCE_METHODS_UNNotificationRequest(ClientSanitization)
+ __OBJC_$_INSTANCE_METHODS__UNNotificationCommunicationContext(ClientSanitization|DEPRECATED)
+ __OBJC_$_INSTANCE_METHODS__UNNotificationContact(Private|ClientSanitization|UserNotifications_INPerson)
+ __UNNotificationContentTypeActiveCall
- __OBJC_$_CLASS_METHODS__UNNotificationContact(Private|UserNotifications_INPerson)
- __OBJC_$_INSTANCE_METHODS_UNNotification
- __OBJC_$_INSTANCE_METHODS_UNNotificationContent(UserNotifications_INStartCallIntentIntent|UserNotifications_INSendMessageIntent|UserNotifications_INStartCallIntentIntent|UserNotifications_UNNotificationAttributedMessageContext)
- __OBJC_$_INSTANCE_METHODS_UNNotificationRequest
- __OBJC_$_INSTANCE_METHODS__UNNotificationCommunicationContext(DEPRECATED)
- __OBJC_$_INSTANCE_METHODS__UNNotificationContact(Private|UserNotifications_INPerson)
CStrings:
+ "OnenessAvatarSync"
+ "UNNotificationContentTypeActiveCall"
```
