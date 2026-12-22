## CategoriesService

> `/System/Library/PrivateFrameworks/Categories.framework/XPCServices/CategoriesService.xpc/CategoriesService`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA.__objc_data`

```diff

-58.0.1.0.0
-  __TEXT.__text: 0x50b4
-  __TEXT.__auth_stubs: 0x410
-  __TEXT.__objc_stubs: 0xec0
-  __TEXT.__objc_methlist: 0x3cc
+58.3.3.0.0
+  __TEXT.__text: 0x5e48
+  __TEXT.__auth_stubs: 0x430
+  __TEXT.__objc_stubs: 0x1240
+  __TEXT.__objc_methlist: 0x4c4
   __TEXT.__const: 0xc0
-  __TEXT.__objc_methname: 0xf12
-  __TEXT.__oslogstring: 0x62c
-  __TEXT.__cstring: 0x61c
+  __TEXT.__objc_methname: 0x12e8
+  __TEXT.__oslogstring: 0x75e
+  __TEXT.__cstring: 0x696
   __TEXT.__objc_classname: 0xbb
-  __TEXT.__objc_methtype: 0x2ce
-  __TEXT.__gcc_except_tab: 0x100
-  __TEXT.__unwind_info: 0x188
-  __DATA_CONST.__const: 0x2c0
-  __DATA_CONST.__cfstring: 0xac0
+  __TEXT.__objc_methtype: 0x39b
+  __TEXT.__gcc_except_tab: 0xe8
+  __TEXT.__unwind_info: 0x1e0
+  __DATA_CONST.__const: 0x338
+  __DATA_CONST.__cfstring: 0xba0
   __DATA_CONST.__objc_classlist: 0x30
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x18

   __DATA_CONST.__objc_arraydata: 0x58
   __DATA_CONST.__objc_dictobj: 0x50
   __DATA_CONST.__objc_arrayobj: 0x18
-  __DATA_CONST.__auth_got: 0x218
-  __DATA_CONST.__got: 0x1b8
-  __DATA.__objc_const: 0x7c0
-  __DATA.__objc_selrefs: 0x490
-  __DATA.__objc_ivar: 0x28
+  __DATA_CONST.__auth_got: 0x228
+  __DATA_CONST.__got: 0x1d8
+  __DATA.__objc_const: 0x818
+  __DATA.__objc_selrefs: 0x590
+  __DATA.__objc_ivar: 0x2c
   __DATA.__objc_data: 0x1e0
-  __DATA.__data: 0x120
-  __DATA.__bss: 0x48
+  __DATA.__data: 0x128
+  __DATA.__bss: 0x78
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: D1A9F28D-1F0E-332D-824B-8E2BE04D4D2F
-  Functions: 88
-  Symbols:   146
-  CStrings:  356
+  UUID: 6146C15E-A8FD-3FD8-BA47-AA3A64D26905
+  Functions: 115
+  Symbols:   151
+  CStrings:  411
 
Symbols:
+ _OBJC_CLASS_$_AMSBag
+ _OBJC_CLASS_$_AMSEphemeralDefaults
+ _OBJC_CLASS_$_NSDate
+ _objc_retain_x4
+ _objc_sync_enter
+ _objc_sync_exit
- _objc_retain_x25
CStrings:
+ "%@|%@"
+ "%lu|%@"
+ "(none)"
+ "-[Categories_Service appStoreCategoriesForBundleIDs:platform:origin:replyHandler:]"
+ "-[Categories_Service appStoreCategoriesForBundleIDs:platform:origin:replyHandler:]_block_invoke"
+ "@24@0:8Q16"
+ "@32@0:8@16Q24"
+ "@32@0:8@16q24"
+ "AMSHTTPStatusCode"
+ "App Store has no result for: %{private}@"
+ "B32@0:8@?16@24"
+ "CategoriesServiceD"
+ "Media API lookup already in flight. Waiting for its result: %{private}@"
+ "START: Media API lookup on behalf of %{private}@ (proxy: %{private}@): %{private}@"
+ "_clientIsExcludedFromMediaAPILookup:"
+ "_lookupAppStoreUsing: Media API lookup failed: %{public}@ HTTP %{public}@"
+ "_lookupAppStoreUsing: skipping Media API lookup for %@"
+ "_lookupAppStoreUsing:platform:clientApplication:origin:withCompletionHandler:"
+ "_origin"
+ "_storeDeviceFamilyForPlatform:"
+ "addObjectsFromArray:"
+ "appStoreCategoriesForBundleIDs:platform:origin:replyHandler:"
+ "bagForProfile:profileVersion:"
+ "com.apple.mobilesafari"
+ "com.apple.osanalyticshelper"
+ "compare:"
+ "containsObject:"
+ "d16@0:8"
+ "dateWithTimeIntervalSinceNow:"
+ "dictionaryWithCapacity:"
+ "enqueueCompletionHandler:forPendingRequestKey:"
+ "initWithCallingProcess:origin:"
+ "initWithPrimary:secondary:"
+ "isBundleIDKnownNotFound:platform:"
+ "mediaPlatformsForDeviceFamily:"
+ "notFoundCacheLifetime"
+ "notFoundExpirationByKey"
+ "notFoundKeyForBundleID:platform:"
+ "pendingHandlersByKey"
+ "pendingRequestKeyForBundleIDs:deviceFamily:"
+ "platform is nil. Calling completionHandler"
+ "proxyAppBundleID"
+ "rememberNotFoundAmongBundleIDs:results:platform:"
+ "removeAllObjects"
+ "removeObjectForKey:"
+ "resetNotFoundCache"
+ "responseStatusCode"
+ "sendMediaAPIQueryForBundleIDs:mediaPlatforms:finishBlock:"
+ "setHTTPAlternativeServicesStorageDisabled:"
+ "setNotFoundCacheLifetime:"
+ "setProxyAppBundleID:"
+ "setSuppressEngagement:"
+ "setWithCapacity:"
+ "sortedArrayUsingSelector:"
+ "storePlatformForDeviceFamily:"
+ "takeCompletionHandlersForPendingRequestKey:"
+ "timeIntervalSinceNow"
+ "userInfo"
+ "v24@0:8d16"
+ "v40@0:8@16@24@32"
+ "v48@0:8@\"NSArray\"16@\"NSString\"24q32@?<v@?@\"NSDictionary\"@\"NSError\">40"
+ "v48@0:8@16@24q32@?40"
+ "v56@0:8@16@24@32q40@?48"
- "-[Categories_Service appStoreCategoriesForBundleIDs:platform:replyHandler:]"
- "-[Categories_Service appStoreCategoriesForBundleIDs:platform:replyHandler:]_block_invoke"
- "START: Media API lookup on behalf of %{private}@: %{private}@"
- "_lookupAppStoreUsing:platform:clientApplication:withCompletionHandler:"
- "allKeys"
- "arrayWithObjects:count:"
- "createBagForSubProfile"
- "minusSet:"
```
