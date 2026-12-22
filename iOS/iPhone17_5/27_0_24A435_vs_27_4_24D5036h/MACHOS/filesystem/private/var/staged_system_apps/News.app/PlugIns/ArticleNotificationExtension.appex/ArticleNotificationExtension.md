## ArticleNotificationExtension

> `/private/var/staged_system_apps/News.app/PlugIns/ArticleNotificationExtension.appex/ArticleNotificationExtension`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-5934.3.0.0.0
-  __TEXT.__text: 0x1fd4
-  __TEXT.__auth_stubs: 0x340
+6013.0.0.0.0
+  __TEXT.__text: 0x2088
+  __TEXT.__auth_stubs: 0x350
   __TEXT.__objc_stubs: 0xaa0
-  __TEXT.__objc_methlist: 0x374
+  __TEXT.__objc_methlist: 0x364
   __TEXT.__const: 0x20
   __TEXT.__gcc_except_tab: 0xb4
-  __TEXT.__cstring: 0x356
+  __TEXT.__cstring: 0x354
   __TEXT.__oslogstring: 0xa9
-  __TEXT.__objc_methname: 0xfa6
+  __TEXT.__objc_methname: 0xfab
   __TEXT.__objc_classname: 0x8f
-  __TEXT.__objc_methtype: 0x272
-  __TEXT.__unwind_info: 0x118
-  __DATA_CONST.__const: 0x118
+  __TEXT.__objc_methtype: 0x25c
+  __TEXT.__unwind_info: 0x128
+  __DATA_CONST.__const: 0x140
   __DATA_CONST.__cfstring: 0xa0
   __DATA_CONST.__objc_classlist: 0x20
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_superrefs: 0x20
-  __DATA_CONST.__auth_got: 0x1b0
-  __DATA_CONST.__got: 0xc8
-  __DATA.__objc_const: 0x778
-  __DATA.__objc_selrefs: 0x420
-  __DATA.__objc_ivar: 0x40
+  __DATA_CONST.__auth_got: 0x1b8
+  __DATA_CONST.__got: 0xc0
+  __DATA.__objc_const: 0x758
+  __DATA.__objc_selrefs: 0x418
+  __DATA.__objc_ivar: 0x3c
   __DATA.__objc_data: 0x140
   __DATA.__data: 0xc0
+  __DATA.__bss: 0x10
   - /System/Library/Frameworks/CloudKit.framework/CloudKit
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /System/Library/Frameworks/UserNotificationsUI.framework/UserNotificationsUI
   - /System/Library/PrivateFrameworks/AppSupport.framework/AppSupport
   - /System/Library/PrivateFrameworks/NewsCore.framework/NewsCore
+  - /System/Library/PrivateFrameworks/NewsFoundation.framework/NewsFoundation
   - /System/Library/PrivateFrameworks/NewsServicesInternal.framework/NewsServicesInternal
   - /System/Library/PrivateFrameworks/Silex.framework/Silex
   - /System/Library/PrivateFrameworks/WebKitLegacy.framework/WebKitLegacy
   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: B7F60E25-4FB3-36EC-9E8A-952552D382DB
+  UUID: 78E5A753-A13D-3893-B90F-0747C0F3C769
   Functions: 59
   Symbols:   95
-  CStrings:  231
+  CStrings:  228
 
Symbols:
+ _dispatch_once
- _OBJC_CLASS_$_FCExcerptURLProtocol
Functions:
~ sub_100001210 -> sub_1000012c8 : 80 -> 184
~ sub_100001260 -> sub_100001380 : 184 -> 148
~ sub_100001318 -> sub_100001414 : 368 -> 352
~ sub_100001e20 -> sub_100001f0c : 12 -> 8
~ sub_100001e4c -> sub_100001f34 : 8 -> 12
~ sub_100001e54 -> sub_100001f40 : 12 -> 80
~ sub_100001e60 -> sub_100001f90 : 92 -> 36
~ sub_100001ee0 -> sub_100001fd8 : 36 -> 428
~ sub_100001f04 -> sub_100002184 : 428 -> 132
~ sub_1000020b0 -> sub_100002208 : 132 -> 84
~ sub_100002134 -> sub_10000225c : 84 -> 152
CStrings:
+ "T@\"<FCContentContext>\",R,N"
+ "preferredContentSize"
+ "preferredContentSizeDidChangeForChildContentContainer:"
- "@\"<FCContentContext>\""
- "T@\"<FCContentContext>\",&,N,V_contentContext"
- "_contentContext"
- "dealloc"
- "setContentContext:"
- "unregister"
```
