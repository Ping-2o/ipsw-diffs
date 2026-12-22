## MessageAccountNotificationPlugin

> `/System/Library/Accounts/Notification/MessageAccountNotificationPlugin.bundle/MessageAccountNotificationPlugin`

```diff

-3901.100.1.2.14
+3901.400.22.0.0
   __TEXT.__text: 0x1a1c
   __TEXT.__objc_methlist: 0x234
   __TEXT.__const: 0x30

   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/PrivateFrameworks/AccountsDaemon.framework/AccountsDaemon
   - /System/Library/PrivateFrameworks/Email.framework/Email
+  - /System/Library/PrivateFrameworks/EmailDaemon.framework/EmailDaemon
   - /System/Library/PrivateFrameworks/EmailFoundation.framework/EmailFoundation
   - /System/Library/PrivateFrameworks/MailServices.framework/MailServices
   - /System/Library/PrivateFrameworks/Message.framework/MailServices/IMAP.framework/IMAP

   - /System/Library/PrivateFrameworks/MessageSupport.framework/MessageSupport
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: E0F5AA59-2537-3146-97C0-3BC74A95C7A0
+  UUID: E1679FDF-0DD6-36EF-8963-E4061A7B5FDB
   Functions: 25
   Symbols:   73
   CStrings:  15
Symbols:
+ _OBJC_CLASS_$_EDAccountAuthentication
- _OBJC_CLASS_$_EMAccountAuthentication
```
