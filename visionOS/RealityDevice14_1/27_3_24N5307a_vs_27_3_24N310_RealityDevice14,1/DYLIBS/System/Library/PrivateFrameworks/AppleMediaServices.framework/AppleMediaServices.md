## AppleMediaServices

> `/System/Library/PrivateFrameworks/AppleMediaServices.framework/AppleMediaServices`

```diff

 10.2.18.0.0
-  __TEXT.__text: 0x82f9bc
+  __TEXT.__text: 0x82fa28
   __TEXT.__lazy_helpers: 0x3b10
   __TEXT.__objc_methlist: 0x26074
   __TEXT.__const: 0x5b950
   __TEXT.__dlopen_cstrs: 0x9aa
-  __TEXT.__cstring: 0x2ef94
+  __TEXT.__cstring: 0x2ef99
   __TEXT.__swift5_typeref: 0x833b
   __TEXT.__swift5_reflstr: 0x4e8e
   __TEXT.__swift5_assocty: 0x11a0

   __TEXT.__oslogstring: 0x3488a
   __TEXT.__gcc_except_tab: 0x5380
   __TEXT.__ustring: 0x204
-  __TEXT.__unwind_info: 0x14360
+  __TEXT.__unwind_info: 0x14368
   __TEXT.__eh_frame: 0x199ec
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
Functions:
~ -[AMSDelegateAction description] : 176 -> 192
~ -[AMSDialogAction description] : 284 -> 312
~ -[AMSDialogRequest description] : 216 -> 232
~ ___67-[AMSMediaTokenService _tokenRequestPromiseWithPrivateAccessToken:]_block_invoke : 1064 -> 1052
~ +[AMSPaymentSheetPerformanceMetrics _clientBuildType] : 12 -> 56
~ ___44-[AMSPaymentSheetTask _performInProcessTask]_block_invoke : 900 -> 904
~ -[AMSPaymentSheetTask _recordAuthenticationTimingEventWithMethod:startTime:endTime:challengeRenderTime:success:] : 1804 -> 1800
~ ___34-[AMSPurchaseTask performPurchase]_block_invoke : 2636 -> 2644
~ -[AMSURLProtocolHandler _handleResponse:task:] : 2156 -> 2176
~ sub_1b761b9dc -> sub_1b7657a54 : 88 -> 76
CStrings:
+ "<private>"
- "seed"
```
