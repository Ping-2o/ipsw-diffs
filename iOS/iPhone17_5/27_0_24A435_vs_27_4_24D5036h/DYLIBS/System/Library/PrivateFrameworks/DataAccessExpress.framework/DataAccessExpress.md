## DataAccessExpress

> `/System/Library/PrivateFrameworks/DataAccessExpress.framework/DataAccessExpress`

```diff

-2708.0.0.0.0
-  __TEXT.__text: 0x2869c
-  __TEXT.__objc_methlist: 0x2094
+2708.4.1.0.0
+  __TEXT.__text: 0x28a20
+  __TEXT.__objc_methlist: 0x20cc
   __TEXT.__gcc_except_tab: 0xcc0
-  __TEXT.__cstring: 0x3642
+  __TEXT.__cstring: 0x378d
   __TEXT.__const: 0xc0
   __TEXT.__oslogstring: 0x2edb
   __TEXT.__dlopen_cstrs: 0x64
-  __TEXT.__unwind_info: 0x9a0
+  __TEXT.__unwind_info: 0x9a8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x10e8
+  __DATA_CONST.__const: 0x1128
   __DATA_CONST.__objc_classlist: 0x120
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1560
+  __DATA_CONST.__objc_selrefs: 0x1580
   __DATA_CONST.__objc_superrefs: 0xe0
   __DATA_CONST.__objc_arraydata: 0x40
   __DATA_CONST.__got: 0x318
   __AUTH_CONST.__const: 0x500
-  __AUTH_CONST.__cfstring: 0x3f40
+  __AUTH_CONST.__cfstring: 0x4060
   __AUTH_CONST.__objc_const: 0x41a0
   __AUTH_CONST.__objc_intobj: 0x90
   __AUTH_CONST.__objc_arrayobj: 0x48
   __AUTH_CONST.__auth_got: 0x0
   __DATA.__objc_ivar: 0x324
-  __DATA.__data: 0x1f1
-  __DATA.__bss: 0x254
+  __DATA.__data: 0x29
+  __DATA.__bss: 0x25c
   __DATA_DIRTY.__objc_data: 0xb40
-  __DATA_DIRTY.__data: 0x10
-  __DATA_DIRTY.__bss: 0x1a0
+  __DATA_DIRTY.__data: 0x1d0
+  __DATA_DIRTY.__bss: 0x198
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: B36CFE4F-1714-3A44-93EF-4B3B936CC11F
-  Functions: 946
-  Symbols:   2149
-  CStrings:  805
+  UUID: F2C7A03F-C487-306E-94A3-818859F34EE2
+  Functions: 950
+  Symbols:   2165
+  CStrings:  814
 
Symbols:
+ +[DABehaviorOptions suppressSyncTokenChangeNotifications]
+ -[DADConnection _sendCalDAVServerSimulatorResourceAction:name:contents:collection:username:hostname:]
+ -[DADConnection contentsOfCalDAVServerSimulatorResourceNamed:inCollection:forUsername:hostname:]
+ -[DADConnection putCalDAVServerSimulatorResourceNamed:contents:inCollection:forUsername:hostname:]
+ _kDAEServerSimulatorActionFetchResource
+ _kDAEServerSimulatorActionPutResource
+ _kDAEServerSimulatorCollectionDefaultCalendar
+ _kDAEServerSimulatorCollectionInbox
+ _kDAEServerSimulatorCollectionKey
+ _kDAEServerSimulatorResourceContentsKey
+ _kDAEServerSimulatorResourceNameKey
+ _kDAEServerSimulatorUsernameKey
+ _objc_retain_x7
+ _suppressSyncTokenChangeNotifications.__haveCheckedSuppressSyncTokenChangeNotifications
+ _suppressSyncTokenChangeNotifications.__lastToken
+ _suppressSyncTokenChangeNotifications.__suppressSyncTokenChangeNotifications
CStrings:
+ "SuppressSyncTokenChangeNotifications"
+ "kDAEServerSimulatorActionFetchResource"
+ "kDAEServerSimulatorActionPutResource"
+ "kDAEServerSimulatorCollectionDefaultCalendar"
+ "kDAEServerSimulatorCollectionInbox"
+ "kDAEServerSimulatorCollectionKey"
+ "kDAEServerSimulatorResourceContentsKey"
+ "kDAEServerSimulatorResourceNameKey"
+ "kDAEServerSimulatorUsernameKey"
```
