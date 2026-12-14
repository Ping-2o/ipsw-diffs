## ModelCatalogRuntime

> `/System/Library/PrivateFrameworks/ModelCatalogRuntime.framework/ModelCatalogRuntime`

```diff

-308.12.0.0.0
-  __TEXT.__text: 0x97a54
-  __TEXT.__objc_methlist: 0x664
-  __TEXT.__const: 0x39a8
-  __TEXT.__swift5_typeref: 0x1f22
-  __TEXT.__swift5_capture: 0x1798
-  __TEXT.__cstring: 0x1a3e
-  __TEXT.__constg_swiftt: 0x14d0
-  __TEXT.__swift5_builtin: 0x64
-  __TEXT.__swift5_reflstr: 0xc03
-  __TEXT.__swift5_fieldmd: 0xe64
+308.15.9.0.100
+  __TEXT.__text: 0x9cfd4
+  __TEXT.__objc_methlist: 0x694
+  __TEXT.__const: 0x3d08
+  __TEXT.__swift5_typeref: 0x2096
+  __TEXT.__swift5_capture: 0x17f0
+  __TEXT.__cstring: 0x1aac
+  __TEXT.__constg_swiftt: 0x15f4
+  __TEXT.__swift5_builtin: 0x8c
+  __TEXT.__swift5_reflstr: 0xd13
+  __TEXT.__swift5_fieldmd: 0xfd4
   __TEXT.__swift5_assocty: 0x220
-  __TEXT.__oslogstring: 0x4aaa
-  __TEXT.__swift5_proto: 0x1d8
-  __TEXT.__swift5_types: 0x144
-  __TEXT.__swift_as_entry: 0x170
+  __TEXT.__oslogstring: 0x4e83
+  __TEXT.__swift5_proto: 0x1e4
+  __TEXT.__swift5_types: 0x160
+  __TEXT.__swift_as_entry: 0x174
   __TEXT.__swift_as_ret: 0x180
-  __TEXT.__swift_as_cont: 0x328
-  __TEXT.__swift5_protos: 0x58
+  __TEXT.__swift_as_cont: 0x32c
+  __TEXT.__swift5_protos: 0x5c
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__unwind_info: 0x21d8
-  __TEXT.__eh_frame: 0x4f1c
+  __TEXT.__unwind_info: 0x22d8
+  __TEXT.__eh_frame: 0x5124
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xc8
-  __DATA_CONST.__objc_classlist: 0xc8
+  __DATA_CONST.__const: 0xf0
+  __DATA_CONST.__objc_classlist: 0xd8
   __DATA_CONST.__objc_protolist: 0xa0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x578
+  __DATA_CONST.__objc_selrefs: 0x588
   __DATA_CONST.__objc_protorefs: 0x58
   __DATA_CONST.__got: 0x0
-  __AUTH_CONST.__const: 0x5310
-  __AUTH_CONST.__objc_const: 0x1858
-  __AUTH_CONST.__auth_got: 0x16a8
+  __AUTH_CONST.__const: 0x5658
+  __AUTH_CONST.__objc_const: 0x1a78
+  __AUTH_CONST.__auth_got: 0x17a0
   __AUTH.__objc_data: 0x120
-  __AUTH.__data: 0x610
-  __DATA.__data: 0xb78
-  __DATA.__bss: 0x2210
+  __AUTH.__data: 0x770
+  __DATA.__data: 0xbe0
+  __DATA.__bss: 0x2310
   __DATA.__common: 0x20
-  __DATA_DIRTY.__objc_data: 0x410
-  __DATA_DIRTY.__data: 0x16d8
+  __DATA_DIRTY.__objc_data: 0x418
+  __DATA_DIRTY.__data: 0x1728
   __DATA_DIRTY.__common: 0x408
   __DATA_DIRTY.__bss: 0xc80
   - /System/Library/Frameworks/Combine.framework/Combine

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 3591
-  Symbols:   275
-  CStrings:  398
+  Functions: 3686
+  Symbols:   282
+  CStrings:  413
 
Symbols:
+ _notify_cancel
+ _notify_check
+ _notify_register_check
+ _os_unfair_lock_lock
+ _os_unfair_lock_unlock
+ _swift_unknownObjectRelease_n
+ _swift_unknownObjectRetain_n
CStrings:
+ "DarwinNotificationChangeChecker: failed to register for %{public}s with status %u; every check will report a change"
+ "DarwinNotificationChangeChecker: notify_check for %{public}s failed with status %u"
+ "Duplicate values for key: '"
+ "EURegulatoryRegionEvaluator: %{public}s -> %{public}s (prionus answer: %{public}s)"
+ "EURegulatoryRegionEvaluator: unknown use case identifier %{public}s"
+ "SensitiveRegionEvaluator: rejecting arguments for use case %{public}s because isMainlandChina is 'false' on a sensitive region device"
+ "Swift/NativeDictionary.swift"
+ "TemporaryGuardrailHelpers: isChinaMode %{bool}d"
+ "TemporaryGuardrailHelpers: osEligibility.status for %s is %s"
+ "com.apple.os-eligibility-domain.change."
+ "donateGenerativeGuardrailResult is not in China mode, forfeit donation."
+ "donateGenerativeGuardrailResult is not triggered becease the UseCaseIdentifier initialization of %s is null"
+ "donateGenerativeGuardrailResult is not triggered by user actively, forfeit donation."
+ "donateGenerativeGuardrailResult: error while donating regional guardrail result: %@"
+ "prionus"
+ "send GenerativeExperiencesGuardrailResult event"
- "Skip requesting resource bundle for %s: bundle policy gated_by_use_case_access not yet granted."
```
