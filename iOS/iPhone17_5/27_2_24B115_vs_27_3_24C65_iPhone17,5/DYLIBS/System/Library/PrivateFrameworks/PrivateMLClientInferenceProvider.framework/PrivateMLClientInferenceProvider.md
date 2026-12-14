## PrivateMLClientInferenceProvider

> `/System/Library/PrivateFrameworks/PrivateMLClientInferenceProvider.framework/PrivateMLClientInferenceProvider`

```diff

-218.9.4.0.0
-  __TEXT.__text: 0x9ef70
-  __TEXT.__const: 0x1ff4
+218.13.7.0.0
+  __TEXT.__text: 0xa1c04
+  __TEXT.__const: 0x2034
   __TEXT.__constg_swiftt: 0x68c
-  __TEXT.__swift5_typeref: 0xbc7
+  __TEXT.__swift5_typeref: 0xc21
   __TEXT.__swift5_builtin: 0x3c
   __TEXT.__swift5_mpenum: 0x18
   __TEXT.__swift5_reflstr: 0xc1c
   __TEXT.__swift5_fieldmd: 0x938
   __TEXT.__swift5_proto: 0xfc
   __TEXT.__swift5_types: 0x78
-  __TEXT.__cstring: 0xf07
-  __TEXT.__oslogstring: 0x3f09
+  __TEXT.__cstring: 0xf57
+  __TEXT.__oslogstring: 0x40b9
   __TEXT.__swift5_protos: 0x8
   __TEXT.__swift5_assocty: 0x138
   __TEXT.__swift_as_entry: 0x108
   __TEXT.__swift_as_ret: 0x124
   __TEXT.__swift_as_cont: 0x26c
   __TEXT.__swift5_capture: 0x764
-  __TEXT.__unwind_info: 0xf00
-  __TEXT.__eh_frame: 0x2e80
+  __TEXT.__unwind_info: 0xf48
+  __TEXT.__eh_frame: 0x2ff8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__got: 0x0
   __AUTH_CONST.__const: 0x19b9
   __AUTH_CONST.__objc_const: 0x720
-  __AUTH_CONST.__auth_got: 0x1cd0
+  __AUTH_CONST.__auth_got: 0x1db8
   __AUTH.__objc_data: 0xf0
   __AUTH.__data: 0x578
-  __DATA.__data: 0x560
+  __DATA.__data: 0x5b0
   __DATA.__bss: 0x1700
   __DATA.__common: 0x8
   __DATA_DIRTY.__objc_data: 0x50

   - /System/Library/Frameworks/CoreServices.framework/CoreServices
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/Network.framework/Network
+  - /System/Library/Frameworks/Security.framework/Security
   - /System/Library/PrivateFrameworks/AppleIntelligenceReporting.framework/AppleIntelligenceReporting
   - /System/Library/PrivateFrameworks/CloudTelemetry.framework/CloudTelemetry
   - /System/Library/PrivateFrameworks/GenerativeFunctionsFoundation.framework/GenerativeFunctionsFoundation

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 1034
-  Symbols:   528
-  CStrings:  394
+  Functions: 1047
+  Symbols:   538
+  CStrings:  400
 
Symbols:
+ _SecTaskCopyValueForEntitlement
+ _SecTaskCreateWithAuditToken
+ _symbolic SS3key______5valuet 19TokenGenerationCore16RoutingHintValueO
+ _symbolic SS______t 15PrivateMLClient25Tie_CloudRoutingHintValueV
+ _symbolic _____Sg 15PrivateMLClient15RateLimitStatusV18PrivilegedMetadataV
+ _symbolic _____Sg 15PrivateMLClient25Tie_CloudRoutingHintValueV
+ _symbolic _____Sg 15TokenGeneration30CurrentRateLimitStatusResponseV18PrivilegedMetadataV
+ _symbolic ___________t 29GenerativeFunctionsFoundation0A5ErrorV06PromptD0V0D4TypeO023ThoughtDecryptionFailedD4InfoV 15TokenGeneration0klD0O7ContextV
+ _symbolic _____ySS_____G s18_DictionaryStorageC 15PrivateMLClient25Tie_CloudRoutingHintValueV
+ _symbolic yXlSg
CStrings:
+ "%{private}s failed due to thought decryption failure"
+ "Component: %{public, signpost.description=attribute,public}s, OperationName: %{public, signpost.description=attribute,public}s, ID: %{public, signpost.description=attribute,public}s, ServerOSVersion: %{public, signpost.description=attribute,public}s, StartTime: %{public, signpost.description=attribute,public}llu, EndTime: %{public, signpost.description=attribute,public}llu, RequestIdentifier: %{public, signpost.description=attribute,public}s, UseCaseIdentifier: %{public, signpost.description=attribute,public}s"
+ "PCC usage entitlement check: no audit token or SecTask"
+ "PCC usage entitlement check: pid=%d value=%{public}s entitled=%{bool}d"
+ "Thought decryption failed: "
+ "cloudRoutingHints: unrecognized routing hint value type, dropping hint"
+ "com.apple.privatecloudcompute.usage"
+ "sessionHint NetworkStatus failed for sessionID:%s"
- "Component: %{public, signpost.description=attribute,public}s, OperationName: %{public, signpost.description=attribute,public}s, ID: %{public, signpost.description=attribute,public}s, ServerOSVersion: %{public, signpost.description=attribute,public}s, StartTime: %{public, signpost.description=attribute,public}llu, EndTime: %{public, signpost.description=attribute,public}llu"
- "sessionHint NetworkStatus failed for sessionID:%s "
```
