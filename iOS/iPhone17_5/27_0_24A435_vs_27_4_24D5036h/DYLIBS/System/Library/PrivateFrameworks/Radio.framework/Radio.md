## Radio

> `/System/Library/PrivateFrameworks/Radio.framework/Radio`

```diff

-4026.100.51.0.0
-  __TEXT.__text: 0x219ac
-  __TEXT.__objc_methlist: 0x1b38
+4026.400.9.0.0
+  __TEXT.__text: 0x21994
+  __TEXT.__objc_methlist: 0x1b40
   __TEXT.__cstring: 0x165b
   __TEXT.__const: 0x65
   __TEXT.__gcc_except_tab: 0x898

   __DATA_CONST.__objc_catlist: 0x30
   __DATA_CONST.__objc_protolist: 0x40
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x13a8
+  __DATA_CONST.__objc_selrefs: 0x13b0
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x80
   __DATA_CONST.__objc_arraydata: 0xb8
   __DATA_CONST.__got: 0x378
   __AUTH_CONST.__const: 0x180
   __AUTH_CONST.__cfstring: 0x2040
-  __AUTH_CONST.__objc_const: 0x3178
+  __AUTH_CONST.__objc_const: 0x3180
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__objc_arrayobj: 0x78
   __AUTH_CONST.__auth_got: 0x0

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 1A9D8B17-52E6-3D1F-9C4A-A592AA78701D
+  UUID: CE62A7F3-EBCB-3409-9013-FCAD245860B0
   Functions: 690
   Symbols:   1425
   CStrings:  360
Symbols:
+ _os_unfair_recursive_lock_lock
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ -[RadioAvailabilityController isRadioAvailable] : 60 -> 56
~ ___95-[RadioAvailabilityController _updateRadioAvailabilityWithStoreURLBag:error:completionHandler:]_block_invoke : 368 -> 364
~ -[RadioAvailabilityController environmentMonitorDidChangeNetworkReachability:] : 108 -> 104
~ -[RadioAvailabilityController hasLoadedRadioAvailability] : 68 -> 64
~ -[RadioAvailabilityController getRadioAvailabilityWithCompletionHandler:] : 236 -> 232
~ ___54-[RadioAvailabilityController _reloadRadioRestriction]_block_invoke : 116 -> 112
```
