## CoreAIDelegates

> `/System/Library/SubFrameworks/CoreAIDelegates.framework/CoreAIDelegates`

```diff

-3600.83.2.11.1
-  __TEXT.__text: 0x393cc
-  __TEXT.__const: 0x1de4
-  __TEXT.__constg_swiftt: 0x534
-  __TEXT.__swift5_typeref: 0x660
+3610.5.4.0.0
+  __TEXT.__text: 0x3ce84
+  __TEXT.__const: 0x1e44
+  __TEXT.__constg_swiftt: 0x548
+  __TEXT.__swift5_typeref: 0x684
   __TEXT.__swift5_builtin: 0x3c
-  __TEXT.__swift5_reflstr: 0x72e
-  __TEXT.__swift5_fieldmd: 0x848
+  __TEXT.__swift5_reflstr: 0x74e
+  __TEXT.__swift5_fieldmd: 0x86c
   __TEXT.__swift5_assocty: 0x180
   __TEXT.__swift5_proto: 0x164
   __TEXT.__swift5_types: 0x84
-  __TEXT.__cstring: 0x176d
+  __TEXT.__cstring: 0x1a36
   __TEXT.__swift5_mpenum: 0x8
   __TEXT.__swift5_types2: 0x4
   __TEXT.__swift_as_entry: 0x28
   __TEXT.__swift_as_ret: 0x28
   __TEXT.__swift_as_cont: 0x78
   __TEXT.__oslogstring: 0x10f
-  __TEXT.__swift5_capture: 0x24
+  __TEXT.__swift5_capture: 0x28
   __TEXT.__swift5_protos: 0x4
-  __TEXT.__unwind_info: 0xab8
-  __TEXT.__eh_frame: 0x18f0
+  __TEXT.__unwind_info: 0xb00
+  __TEXT.__eh_frame: 0x1a68
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_classlist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_selrefs: 0x88
-  __DATA_CONST.__got: 0x2f0
-  __AUTH_CONST.__const: 0x26c8
-  __AUTH_CONST.__objc_const: 0x238
-  __AUTH_CONST.__auth_got: 0xce0
-  __AUTH.__objc_data: 0xa0
-  __AUTH.__data: 0x448
-  __DATA.__data: 0x718
+  __DATA_CONST.__got: 0x318
+  __AUTH_CONST.__const: 0x2778
+  __AUTH_CONST.__objc_const: 0x250
+  __AUTH_CONST.__auth_got: 0xd88
+  __AUTH.__objc_data: 0xf0
+  __AUTH.__data: 0x468
+  __DATA.__data: 0x758
   __DATA.__bss: 0x2c00
-  __DATA.__common: 0xb8
+  __DATA.__common: 0xe0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CryptoKit.framework/CryptoKit
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit
   - /System/Library/Frameworks/MetalPerformanceShadersGraph.framework/MetalPerformanceShadersGraph
   - /System/Library/PrivateFrameworks/BNNSCoreAIDelegate.framework/BNNSCoreAIDelegate
+  - /System/Library/PrivateFrameworks/ParavirtualizedCoreAI.framework/ParavirtualizedCoreAI
   - /System/Library/SubFrameworks/CoreAIAsset.framework/CoreAIAsset
   - /System/Library/SubFrameworks/CoreAICache.framework/CoreAICache
   - /System/Library/SubFrameworks/CoreAICommon.framework/CoreAICommon

   - /usr/lib/swift/libswift_DarwinFoundation1.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 12B40A95-ECCC-38AC-9667-E86EBC3001EB
-  Functions: 862
-  Symbols:   157
-  CStrings:  168
+  UUID: 6F279DC6-58B5-301F-9B7D-A8C929624C37
+  Functions: 875
+  Symbols:   161
+  CStrings:  179
 
Symbols:
+ _objc_retain_x24
+ _swift_release_x26
+ _swift_retain_x24
+ _swift_retain_x25
+ _swift_retain_x27
- _swift_unexpectedError
CStrings:
+ " encountered error fetching delegate resource: "
+ " missing host-side assets."
+ "COREAI_FORCE_DEBUG_OPTIONS override active — forcing debuggable configuration"
+ "Could not settle policy discrepancy, unable to resolve non-purgeable cache destination"
+ "Could not settle policy discrepancy, unable to resolve non-purgeable cached asset"
+ "Failed to create cache directory "
+ "Failed to remove host-side resource via context "
+ "Failed to resolve cache directory"
+ "Failed to resolve cache directory, asked for non-purgeable cache but directory was nil"
+ "Incurred error creating AIModelCache with default directories: "
+ "PVCoreAI context is active but PVCoreAIDelegate(resourcesURL:) failed; falling back to MPSGraph delegate. Resources: "
+ "Specialization at "
+ "preferredCompute="
+ "preferredCompute=GPU"
+ "preferredCompute=NeuralEngine"
- "COREAI_FORCE_DEBUG_OPTIONS override active — ignoring caller-supplied debugConfiguration"
- "Failed to create cache directory"
- "preferredDevice=GPU"
- "preferredDevice=NeuralEngine"
```
