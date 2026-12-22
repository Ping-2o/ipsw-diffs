## PCCAgentClientExtension

> `/System/Library/ExtensionKit/Extensions/PCCAgentClientExtension.appex/PCCAgentClientExtension`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_entry`
- `__TEXT.__swift5_protos`
- `__DATA_CONST.__objc_classlist`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`

```diff

-55.2.1.0.0
-  __TEXT.__text: 0x32d70
-  __TEXT.__auth_stubs: 0x1500
+72.0.0.0.0
+  __TEXT.__text: 0x409b4
+  __TEXT.__auth_stubs: 0x1fb0
   __TEXT.__objc_stubs: 0x120
-  __TEXT.__const: 0xd60
-  __TEXT.__swift5_typeref: 0x461
-  __TEXT.__cstring: 0x85d
-  __TEXT.__oslogstring: 0x1c83
-  __TEXT.__swift5_reflstr: 0x238
+  __TEXT.__const: 0x1704
+  __TEXT.__swift5_typeref: 0x534
+  __TEXT.__oslogstring: 0x22e3
+  __TEXT.__cstring: 0xac5
+  __TEXT.__swift5_reflstr: 0x28c
   __TEXT.__swift5_assocty: 0x90
-  __TEXT.__constg_swiftt: 0x3c0
-  __TEXT.__swift5_fieldmd: 0x28c
+  __TEXT.__constg_swiftt: 0x470
+  __TEXT.__swift5_fieldmd: 0x2f4
   __TEXT.__swift5_proto: 0x5c
-  __TEXT.__swift5_types: 0x30
-  __TEXT.__swift_as_entry: 0xb8
-  __TEXT.__swift_as_ret: 0xbc
-  __TEXT.__swift_as_cont: 0x220
+  __TEXT.__swift5_types: 0x38
+  __TEXT.__swift_as_entry: 0xd0
+  __TEXT.__swift_as_ret: 0xd4
+  __TEXT.__swift_as_cont: 0x264
   __TEXT.__objc_classname: 0x1dd
-  __TEXT.__objc_methname: 0x1cb
+  __TEXT.__objc_methname: 0x201
   __TEXT.__objc_methtype: 0x1
-  __TEXT.__swift5_capture: 0x114
+  __TEXT.__swift5_capture: 0x168
   __TEXT.__swift5_entry: 0x8
   __TEXT.__swift5_protos: 0x4
-  __TEXT.__unwind_info: 0x9e8
-  __TEXT.__eh_frame: 0x2480
-  __DATA_CONST.__const: 0x550
+  __TEXT.__unwind_info: 0xbb0
+  __TEXT.__eh_frame: 0x2900
+  __DATA_CONST.__const: 0x698
   __DATA_CONST.__objc_classlist: 0x30
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__auth_got: 0xa88
-  __DATA_CONST.__got: 0x2d0
-  __DATA_CONST.__auth_ptr: 0x398
-  __DATA.__objc_const: 0x660
+  __DATA_CONST.__auth_got: 0xfe0
+  __DATA_CONST.__got: 0x578
+  __DATA_CONST.__auth_ptr: 0x570
+  __DATA.__objc_const: 0x6c0
   __DATA.__objc_selrefs: 0x48
   __DATA.__objc_data: 0x138
-  __DATA.__data: 0xab0
-  __DATA.__bss: 0xa80
+  __DATA.__data: 0xc28
+  __DATA.__bss: 0xbe0
   __DATA.__common: 0x18
   - /System/Library/Frameworks/ExtensionFoundation.framework/ExtensionFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 31026CDC-6C8C-3000-A60D-334218BFE67E
-  Functions: 499
-  Symbols:   141
-  CStrings:  210
+  UUID: 78335D78-DBCD-3F8D-A951-14C136D93A5B
+  Functions: 632
+  Symbols:   150
+  CStrings:  251
 
Symbols:
+ __os_feature_enabled_impl
+ _objc_release_x28
+ _swift_arrayInitWithTakeBackToFront
+ _swift_arrayInitWithTakeFrontToBack
+ _swift_getAtKeyPath
+ _swift_getKeyPath
+ _swift_weakDestroy
+ _swift_weakInit
+ _swift_weakLoadStrong
CStrings:
+ "AIR inference report. requestID=%{public}s succeeded=%{bool,public}d latencySeconds=%{public}f"
+ "Cancelling the background connection task immediately; reason=%s."
+ "Client info request completed. elapsed=%s"
+ "Closing LongLivedConnection; teardown=%s previousState=%s. elapsed=%s"
+ "Connection completed and streams finished"
+ "Emitted AIR inference event. requestID=%{public}s"
+ "Emitted InferenceEnvironmentResponse diagnostics"
+ "Failed to append VGF environment info. error=%@"
+ "Failed to emit AppleIntelligence inference event: %@"
+ "Failed to initialize AppleIntelligenceReporting.EventReporter: %@"
+ "FoundationModels"
+ "Fresh connection went terminal before it could be claimed. session=%s"
+ "InferenceEnvironmentResponse"
+ "LongLivedConnection close() finished. elapsed=%s"
+ "PCC request already wound down before close(); nothing to cancel."
+ "PCC request already wound down before close(); nothing to watch."
+ "PCC request did not wind down within the grace period after close(); cancelling the background task as a last resort. This surfaces as cancellationReason=frameworkCancellation in PCC telemetry."
+ "PCC request wound down after close(). elapsed=%s"
+ "PCC request wound down on its own; no cancellation needed."
+ "PCCAgent prewarmHint: expired unused connection for session=%s after=%s"
+ "PCCMetering"
+ "PCCMetering is unavailable, reporting not rate limited."
+ "Request one shot is a client info request."
+ "Server-side metering is disabled, reporting not rate limited."
+ "alpha_mask_decoder"
+ "anfr_encoder_stylized"
+ "backgroundWorkFinished"
+ "baseModel=%{public}s/%{public}s adapter=%{public}s/%{public}s draftModel=%{public}s/%{public}s tokenizer=%{public}s/%{public}s cloudosVersion=%{public}s cloudosEnvironment=%{public}s routingReason=%{public}s"
+ "convertToTieServiceRequest: VGF bundle received native ClientInfoRequest"
+ "didSendRequest"
+ "diffusion_adapter"
+ "diffusion_image_tokenizer"
+ "diffusion_tokenizer"
+ "personalization_stylized_adapter"
+ "safety_adapter_misc_safety"
+ "safety_adapter_multimodal_input"
+ "safety_adapter_prompt_rewrite"
+ "safety_base_model"
+ "safety_image_tokenizer"
+ "safety_postprocessor_adapter"
+ "safety_preprocessor_adapter"
+ "safety_tokenizer"
+ "teardownWatchdog"
+ "text_encoder_adapter"
- "Cancelling background connection task (if any)..."
- "Closing LongLivedConnection... currentState=%s"
- "LongLivedConnection closed successfully. elapsed=%s"
```
