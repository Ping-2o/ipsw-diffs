## FrontBoard

> `/System/Library/PrivateFrameworks/FrontBoard.framework/FrontBoard`

```diff

-1153.2.2.0.0
-  __TEXT.__text: 0x84508
-  __TEXT.__objc_methlist: 0x5af0
-  __TEXT.__const: 0x2cc
-  __TEXT.__cstring: 0xb4e1
-  __TEXT.__oslogstring: 0x6176
-  __TEXT.__gcc_except_tab: 0xd8c
+1153.3.2.0.0
+  __TEXT.__text: 0x85900
+  __TEXT.__objc_methlist: 0x5b20
+  __TEXT.__const: 0x2dc
+  __TEXT.__cstring: 0xb70c
+  __TEXT.__oslogstring: 0x63ae
+  __TEXT.__gcc_except_tab: 0xda0
   __TEXT.__dlopen_cstrs: 0x20a
-  __TEXT.__unwind_info: 0x2020
+  __TEXT.__unwind_info: 0x2038
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2848
+  __DATA_CONST.__const: 0x2880
   __DATA_CONST.__objc_classlist: 0x2b0
   __DATA_CONST.__objc_catlist: 0x30
   __DATA_CONST.__objc_protolist: 0x270
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3848
+  __DATA_CONST.__objc_selrefs: 0x3860
   __DATA_CONST.__objc_protorefs: 0x8
-  __DATA_CONST.__objc_superrefs: 0x220
+  __DATA_CONST.__objc_superrefs: 0x228
   __DATA_CONST.__objc_arraydata: 0x20
-  __DATA_CONST.__got: 0x908
+  __DATA_CONST.__got: 0x910
   __AUTH_CONST.__const: 0x8a0
-  __AUTH_CONST.__cfstring: 0x8ee0
-  __AUTH_CONST.__objc_const: 0xb6f8
+  __AUTH_CONST.__cfstring: 0x90c0
+  __AUTH_CONST.__objc_const: 0xb728
   __AUTH_CONST.__objc_intobj: 0x48
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__auth_got: 0x0
   __AUTH.__objc_data: 0xc30
-  __DATA.__objc_ivar: 0x95c
+  __DATA.__objc_ivar: 0x960
   __DATA.__data: 0x1d40
   __DATA.__bss: 0x1d8
   __DATA_DIRTY.__objc_data: 0xeb0

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 3174
-  Symbols:   4772
-  CStrings:  1775
+  Functions: 3189
+  Symbols:   4782
+  CStrings:  1803
 
Symbols:
+ +[FBProcessWatchdogEventContext contextForEvent:visibility:settings:transitionContext:]
+ -[FBProcessWatchdogEventContext _initWithEvent:visibility:settings:transitionContext:]
+ -[FBProcessWatchdogEventContext visibility]
+ -[FBSystemService _isTrustedRequest:forCaller:fromClient:forBundleInfo:withOptions:shouldLogResult:fatalError:]
+ -[FBSystemService _vetActionsInOptions:withMode:reason:]
+ _FBProcessWatchdogEventVisibilityIsValid
+ _FBSOpenApplicationOptionKeyActions
+ _NSStringFromProcessWatchdogEventVisibility
+ _OBJC_IVAR_$_FBProcessWatchdogEventContext._visibility
+ ___BSSafeCast
+ __os_feature_enabled_impl
+ _os_unfair_recursive_lock_lock
- -[FBSystemService _isTrustedRequest:forCaller:fromClient:forBundleInfo:withOptions:fatalError:]
- _os_unfair_recursive_lock_lock_with_options
CStrings:
+ "Actions with replies are disallowed for %s."
+ "Disallowed action for %s."
+ "FBProcessWatchdogEvents.m"
+ "Invalid action for %s."
+ "Invalid actions for %s."
+ "UIKit"
+ "Un-trusted clients may no longer open view-service apps."
+ "[FBSystemService][%{public}@] Allowing un-trusted request from %{public}@ for validated URL."
+ "[FBSystemService][%{public}@] Allowing un-trusted request from %{public}@ for validated open-document URL."
+ "[FBSystemService][%{public}@] Allowing un-trusted request from %{public}@ for validated payload."
+ "[FBSystemService][%{public}@] Allowing un-trusted request from %{public}@ for validated user activity."
+ "[FBSystemService][%{public}@] Trusting open request from %{public}@ for allow-listed background activation."
+ "[FBSystemService][%{public}@] Trusting open request from %{public}@ for debugging."
+ "[FBSystemService][%{public}@] Trusting open request from %{public}@ for entitlement."
+ "[FBSystemService][%{public}@] Trusting open request from %{public}@ for legacy sensitive URL request."
+ "[FBSystemService][%{public}@] Trusting open request from %{public}@ for view-service background activation."
+ "allow-listed background activation"
+ "app_viewservices_independence"
+ "bg"
+ "fg"
+ "fg->bg"
+ "invalid event: %@"
+ "invalid visibility: %@"
+ "legacy sensitive URL request"
+ "notSet"
+ "outError != ((void *)0)"
+ "reason != ((void*)0)"
+ "reason cannot be zero length"
+ "validated URL"
+ "validated open-document URL"
+ "validated payload"
+ "validated user activity"
+ "view-service background activation"
- "!"
- "[FBSystemService][%{public}@] Allowing un-trusted request from %{public}@."
- "[FBSystemService][%{public}@] Trusting allow-listed background activation from %{public}@."
- "[FBSystemService][%{public}@] Trusting entitled client %{public}@."
- "[FBSystemService][%{public}@] Trusting legacy sensitive URL request from %{public}@."
```
