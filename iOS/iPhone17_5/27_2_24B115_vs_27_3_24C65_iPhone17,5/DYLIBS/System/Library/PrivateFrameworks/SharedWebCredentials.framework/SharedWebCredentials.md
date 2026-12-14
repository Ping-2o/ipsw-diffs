## SharedWebCredentials

> `/System/Library/PrivateFrameworks/SharedWebCredentials.framework/SharedWebCredentials`

```diff

-1036.2.0.0.0
-  __TEXT.__text: 0x14a14
+1040.2.0.0.0
+  __TEXT.__text: 0x14a2c
   __TEXT.__objc_methlist: 0xf8c
   __TEXT.__const: 0xc0
-  __TEXT.__gcc_except_tab: 0x2450
+  __TEXT.__gcc_except_tab: 0x2458
   __TEXT.__cstring: 0x1531
   __TEXT.__oslogstring: 0x7e9
   __TEXT.__ustring: 0x4

   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xa98
+  __DATA_CONST.__objc_selrefs: 0xaa0
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x60
   __DATA_CONST.__objc_arraydata: 0x60
Symbols:
+ _os_unfair_recursive_lock_lock
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ -[_SWCChatterboxResolver resolveWithCompletionHandler:] : 884 -> 880
~ +[_SWCChatterboxResolver(Private) _session] : 264 -> 260
~ +[_SWCChatterboxResolver(Private) _resolverForTask:] : 160 -> 156
~ +[_SWCChatterboxResolver(Private) _setResolver:forTask:] : 228 -> 224
~ +[_SWCChatterboxResolver(Private) _invokeCompletionHandlerForTask:result:error:] : 628 -> 624
~ -[_SWCApplicationIdentifier(LSInterop) initForBundleRecord:] : 204 -> 248
```
