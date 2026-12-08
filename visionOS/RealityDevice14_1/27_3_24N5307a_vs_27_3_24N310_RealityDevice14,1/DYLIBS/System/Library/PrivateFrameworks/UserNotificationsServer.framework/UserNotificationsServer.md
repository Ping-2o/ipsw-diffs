## UserNotificationsServer

> `/System/Library/PrivateFrameworks/UserNotificationsServer.framework/UserNotificationsServer`

```diff

 720.3.13.0.0
-  __TEXT.__text: 0x3ceb4
+  __TEXT.__text: 0x3cf1c
   __TEXT.__objc_methlist: 0x24f4
   __TEXT.__const: 0x504
   __TEXT.__gcc_except_tab: 0x56c
-  __TEXT.__cstring: 0x1678
+  __TEXT.__cstring: 0x16d8
   __TEXT.__oslogstring: 0x68c5
   __TEXT.__constg_swiftt: 0x278
   __TEXT.__swift5_typeref: 0x43c

   __TEXT.__swift_as_entry: 0xc
   __TEXT.__swift_as_ret: 0xc
   __TEXT.__swift_as_cont: 0xc
-  __TEXT.__unwind_info: 0xe70
+  __TEXT.__unwind_info: 0xe78
   __TEXT.__eh_frame: 0x270
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2a0
+  __DATA_CONST.__const: 0x2e0
   __DATA_CONST.__objc_classlist: 0x108
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0x110
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2b70
+  __DATA_CONST.__objc_selrefs: 0x2b80
   __DATA_CONST.__objc_protorefs: 0x30
   __DATA_CONST.__objc_superrefs: 0x90
   __DATA_CONST.__objc_arraydata: 0x8
   __DATA_CONST.__got: 0x968
-  __AUTH_CONST.__const: 0x18b8
+  __AUTH_CONST.__const: 0x18f8
   __AUTH_CONST.__cfstring: 0xe20
   __AUTH_CONST.__objc_const: 0x5f30
   __AUTH_CONST.__objc_intobj: 0x18

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 1203
-  Symbols:   2062
-  CStrings:  526
+  Functions: 1205
+  Symbols:   2066
+  CStrings:  528
 
Symbols:
+ GCC_except_table44
+ GCC_except_table50
+ ___114-[UNSUserNotificationServerConnectionListener getDeliveredNotificationsForBundleIdentifier:withCompletionHandler:]_block_invoke_3
+ ___119-[UNSUserNotificationServerConnectionListener getPendingNotificationRequestsForBundleIdentifier:withCompletionHandler:]_block_invoke_2
+ ___block_descriptor_32_e40_"UNNotification"16?0"UNNotification"8l
+ ___block_descriptor_32_e54_"UNNotificationRequest"16?0"UNNotificationRequest"8l
- GCC_except_table43
- GCC_except_table48
Functions:
~ -[UNSApplicationLauncher _queue_willPresentNotification:forBundleIdentifier:withCompletionHandler:] : 1244 -> 1268
~ ___119-[UNSUserNotificationServerConnectionListener getPendingNotificationRequestsForBundleIdentifier:withCompletionHandler:]_block_invoke : 112 -> 140
+ ___119-[UNSUserNotificationServerConnectionListener getPendingNotificationRequestsForBundleIdentifier:withCompletionHandler:]_block_invoke_2
~ ___114-[UNSUserNotificationServerConnectionListener getDeliveredNotificationsForBundleIdentifier:withCompletionHandler:]_block_invoke : 140 -> 176
+ ___114-[UNSUserNotificationServerConnectionListener getDeliveredNotificationsForBundleIdentifier:withCompletionHandler:]_block_invoke_3
CStrings:
+ "@\"UNNotification\"16@?0@\"UNNotification\"8"
+ "@\"UNNotificationRequest\"16@?0@\"UNNotificationRequest\"8"
```
