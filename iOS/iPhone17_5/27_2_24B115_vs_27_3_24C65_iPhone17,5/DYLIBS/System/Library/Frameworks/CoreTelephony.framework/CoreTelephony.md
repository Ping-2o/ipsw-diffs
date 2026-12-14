## CoreTelephony

> `/System/Library/Frameworks/CoreTelephony.framework/CoreTelephony`

```diff

-13499.0.0.0.0
-  __TEXT.__text: 0x1d0e64
-  __TEXT.__objc_methlist: 0x1f8b4
-  __TEXT.__const: 0x1736
-  __TEXT.__gcc_except_tab: 0x256b0
-  __TEXT.__cstring: 0x21ec8
-  __TEXT.__oslogstring: 0x50a6
+13508.2.0.0.0
+  __TEXT.__text: 0x1d2228
+  __TEXT.__objc_methlist: 0x1f91c
+  __TEXT.__const: 0x1746
+  __TEXT.__gcc_except_tab: 0x25764
+  __TEXT.__cstring: 0x222a8
+  __TEXT.__oslogstring: 0x5106
   __TEXT.__swift5_typeref: 0x2b4
   __TEXT.__constg_swiftt: 0x140
   __TEXT.__swift5_builtin: 0x3c

   __TEXT.__swift_as_entry: 0x10
   __TEXT.__swift_as_ret: 0x10
   __TEXT.__swift_as_cont: 0x30
-  __TEXT.__unwind_info: 0x10ec0
+  __TEXT.__unwind_info: 0x10f30
   __TEXT.__eh_frame: 0x370
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x7858
-  __DATA_CONST.__objc_classlist: 0x1960
+  __DATA_CONST.__const: 0x7870
+  __DATA_CONST.__objc_classlist: 0x1968
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x288
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x88a8
+  __DATA_CONST.__objc_selrefs: 0x88c8
   __DATA_CONST.__objc_protorefs: 0x48
-  __DATA_CONST.__objc_superrefs: 0x1d48
+  __DATA_CONST.__objc_superrefs: 0x1d58
   __DATA_CONST.__objc_arraydata: 0x30
   __DATA_CONST.__got: 0xc38
   __AUTH_CONST.__const: 0x2718
-  __AUTH_CONST.__cfstring: 0x20ba0
-  __AUTH_CONST.__objc_const: 0x37130
+  __AUTH_CONST.__cfstring: 0x20be0
+  __AUTH_CONST.__objc_const: 0x371d8
   __AUTH_CONST.__weak_auth_got: 0x28
-  __AUTH_CONST.__objc_intobj: 0x30
+  __AUTH_CONST.__objc_intobj: 0x48
   __AUTH_CONST.__objc_arrayobj: 0x48
   __AUTH_CONST.__auth_got: 0xf70
-  __AUTH.__objc_data: 0xcfa8
+  __AUTH.__objc_data: 0xcff8
   __AUTH.__data: 0xb0
   __DATA.__objc_ivar: 0x16ac
   __DATA.__data: 0x2360

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  Functions: 13037
-  Symbols:   24083
-  CStrings:  6487
+  Functions: 13053
+  Symbols:   24106
+  CStrings:  6520
 
Symbols:
+ +[CTXPCLazuliDiagnosticCommandRequest allowedClassesForArguments]
+ -[CTXPCLazuliDiagnosticCommandRequest command]
+ -[CTXPCLazuliDiagnosticCommandRequest ct_shortName]
+ -[CTXPCLazuliDiagnosticCommandRequest initWithCommand:]
+ -[CTXPCLazuliDiagnosticCommandRequest performRequestWithHandler:completionHandler:]
+ -[CTXPCLazuliDiagnosticCommandRequest requiredEntitlement]
+ -[CoreTelephonyClient(Lazuli) runLazuliDiagnosticCommand:withError:]
+ GCC_except_table384
+ _OBJC_CLASS_$_CTXPCLazuliDiagnosticCommandRequest
+ _OBJC_METACLASS_$_CTXPCLazuliDiagnosticCommandRequest
+ _OUTLINED_FUNCTION_9
+ __CTServerConnectionClearPWSState
+ __CTServerConnectionReloadPWSCertificates
+ __CTServerConnectionSetPWSRevocationTimer
+ __CTServerConnectionShowPWSSupplementalInfo
+ __OBJC_$_CLASS_METHODS_CTXPCLazuliDiagnosticCommandRequest
+ __OBJC_$_INSTANCE_METHODS_CTXPCLazuliDiagnosticCommandRequest
+ __OBJC_$_PROP_LIST_CTXPCLazuliDiagnosticCommandRequest
+ __OBJC_CLASS_RO_$_CTXPCLazuliDiagnosticCommandRequest
+ __OBJC_METACLASS_RO_$_CTXPCLazuliDiagnosticCommandRequest
+ ___68-[CoreTelephonyClient(Lazuli) runLazuliDiagnosticCommand:withError:]_block_invoke
+ ___68-[CoreTelephonyClient(Lazuli) runLazuliDiagnosticCommand:withError:]_block_invoke_2
+ ___83-[CTXPCLazuliDiagnosticCommandRequest performRequestWithHandler:completionHandler:]_block_invoke
CStrings:
+ "13508.2"
+ "13508.2~1"
+ "LazuliDiagnosticCommandRequest"
+ "command"
+ "fanOutWithMsgRefNeedsMMSRelay"
+ "fanOutWithoutMsgRefNeedsMMSRelay"
+ "kClearPWSState"
+ "kClearPWSStateDeadlineWasPending"
+ "kClearPWSStateResult"
+ "kClearPWSStateRevokedRemoved"
+ "kListPWSPublicKeysExpiry"
+ "kReloadPWSCertificates"
+ "kReloadPWSCertificatesContentAvailable"
+ "kReloadPWSCertificatesContentPath"
+ "kReloadPWSCertificatesDirectory"
+ "kReloadPWSCertificatesKeysInstalled"
+ "kReloadPWSCertificatesResult"
+ "kReloadPWSCertificatesSubscribed"
+ "kSetPWSPublicKeyPath"
+ "kSetPWSRevocationTimer"
+ "kSetPWSRevocationTimerAction"
+ "kSetPWSRevocationTimerDeadline"
+ "kSetPWSRevocationTimerEffectiveMaxDelay"
+ "kSetPWSRevocationTimerMaxDelay"
+ "kSetPWSRevocationTimerResult"
+ "kSetPWSRevocationTimerWasPending"
+ "kShowPWSSupplementalInfo"
+ "kShowPWSSupplementalInfoContentAvailable"
+ "kShowPWSSupplementalInfoContentIsPreinstalled"
+ "kShowPWSSupplementalInfoContentPath"
+ "kShowPWSSupplementalInfoRevocationDeadline"
+ "kShowPWSSupplementalInfoRevocationMaxDelay"
+ "kShowPWSSupplementalInfoRevokedIds"
+ "kShowPWSSupplementalInfoSubscribed"
+ "messagesAppNotInstalled"
+ "multipart/alternative part %u nested too deeply (depth %u, max %u), not decoding sub-parts"
- "13499"
- "13499~205"
- "kSetPWSPublicKeyData"
```
