## IntelligenceFlowContextRuntime

> `/System/Library/PrivateFrameworks/IntelligenceFlowContextRuntime.framework/IntelligenceFlowContextRuntime`

```diff

-3610.25.4.557.2
-  __TEXT.__text: 0x11d130
-  __TEXT.__objc_methlist: 0x6d4
-  __TEXT.__const: 0x4ff0
-  __TEXT.__swift5_typeref: 0x2ed6
-  __TEXT.__swift5_fieldmd: 0x13cc
-  __TEXT.__constg_swiftt: 0x1cd8
+3610.25.5.507.9
+  __TEXT.__text: 0x1235bc
+  __TEXT.__objc_methlist: 0x6e4
+  __TEXT.__const: 0x5150
+  __TEXT.__swift5_typeref: 0x2f3c
+  __TEXT.__swift5_fieldmd: 0x13f4
+  __TEXT.__constg_swiftt: 0x1d34
   __TEXT.__swift5_builtin: 0xdc
-  __TEXT.__swift5_reflstr: 0xe30
+  __TEXT.__swift5_reflstr: 0xe50
   __TEXT.__swift5_assocty: 0x220
   __TEXT.__swift5_protos: 0x48
-  __TEXT.__swift5_proto: 0x21c
-  __TEXT.__swift5_types: 0x210
-  __TEXT.__cstring: 0x20bc
-  __TEXT.__oslogstring: 0x4992
-  __TEXT.__swift_as_entry: 0x3d0
-  __TEXT.__swift_as_ret: 0x438
-  __TEXT.__swift_as_cont: 0x714
-  __TEXT.__swift5_capture: 0x1830
+  __TEXT.__swift5_proto: 0x224
+  __TEXT.__swift5_types: 0x214
+  __TEXT.__cstring: 0x218c
+  __TEXT.__oslogstring: 0x4d12
+  __TEXT.__swift_as_entry: 0x400
+  __TEXT.__swift_as_ret: 0x46c
+  __TEXT.__swift_as_cont: 0x75c
+  __TEXT.__swift5_capture: 0x189c
   __TEXT.__swift5_mpenum: 0x18
-  __TEXT.__unwind_info: 0x35d0
-  __TEXT.__eh_frame: 0x94f8
+  __TEXT.__unwind_info: 0x3770
+  __TEXT.__eh_frame: 0x9c10
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
   __DATA_CONST.__const: 0x180
-  __DATA_CONST.__objc_classlist: 0x110
-  __DATA_CONST.__objc_protolist: 0x98
+  __DATA_CONST.__objc_classlist: 0x118
+  __DATA_CONST.__objc_protolist: 0xa8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xb20
-  __DATA_CONST.__objc_protorefs: 0x58
-  __DATA_CONST.__got: 0x1178
-  __AUTH_CONST.__const: 0x5970
+  __DATA_CONST.__objc_selrefs: 0xb30
+  __DATA_CONST.__objc_protorefs: 0x60
+  __DATA_CONST.__got: 0x11c8
+  __AUTH_CONST.__const: 0x5a88
   __AUTH_CONST.__cfstring: 0xc0
-  __AUTH_CONST.__objc_const: 0x2038
-  __AUTH_CONST.__auth_got: 0x2940
+  __AUTH_CONST.__objc_const: 0x2130
+  __AUTH_CONST.__auth_got: 0x2a40
   __AUTH.__objc_data: 0x288
   __AUTH.__data: 0x790
-  __DATA.__data: 0xe28
+  __DATA.__data: 0xea8
   __DATA.__bss: 0x1680
   __DATA.__common: 0x40
   __DATA_DIRTY.__objc_data: 0x5b0
-  __DATA_DIRTY.__data: 0x3380
-  __DATA_DIRTY.__bss: 0xe80
+  __DATA_DIRTY.__data: 0x3498
+  __DATA_DIRTY.__bss: 0xf80
   __DATA_DIRTY.__common: 0x90
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/AppIntents.framework/AppIntents

   - /System/Library/Frameworks/CoreVideo.framework/CoreVideo
   - /System/Library/Frameworks/EventKit.framework/EventKit
   - /System/Library/Frameworks/Foundation.framework/Foundation
+  - /System/Library/Frameworks/HomeKit.framework/HomeKit
   - /System/Library/Frameworks/IOSurface.framework/IOSurface
   - /System/Library/Frameworks/Intents.framework/Intents
   - /System/Library/Frameworks/NaturalLanguage.framework/NaturalLanguage

   - /System/Library/PrivateFrameworks/IntelligenceFlowProto.framework/IntelligenceFlowProto
   - /System/Library/PrivateFrameworks/IntelligenceFlowShared.framework/IntelligenceFlowShared
   - /System/Library/PrivateFrameworks/IntelligencePlatformLibrary.framework/IntelligencePlatformLibrary
+  - /System/Library/PrivateFrameworks/InternalSwiftProtobuf.framework/InternalSwiftProtobuf
   - /System/Library/PrivateFrameworks/LinkMetadata.framework/LinkMetadata
   - /System/Library/PrivateFrameworks/LinkServices.framework/LinkServices
   - /System/Library/PrivateFrameworks/MediaRemote.framework/MediaRemote

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 5527
-  Symbols:   342
-  CStrings:  448
+  Functions: 5633
+  Symbols:   346
+  CStrings:  473
 
Symbols:
+ _OBJC_CLASS_$_HMClientConnection
+ _os_transaction_create
+ _xpc_dictionary_get_string
+ _xpc_set_event_stream_handler
CStrings:
+ "Connected to HomeKit"
+ "Disconnected from HomeKit"
+ "Entity feeds update notification processed successfully in %f"
+ "EntityFeedsUpdated"
+ "Failed to get live app entity items for %{public}s: %{sensitive}@"
+ "Failed to process entity feeds update: %{public}s"
+ "Feed '%s' has %ld entities"
+ "Feed '%s' has only excluded entities — not advertising"
+ "No feeds to publish, stopping publishing"
+ "Processing entity feeds update notification"
+ "Publish completed successfully"
+ "Publishing %ld bytes"
+ "RemoteContextSync"
+ "Retrieved %ld remote context(s)"
+ "Retrieving remote contexts"
+ "Serialized %ld feed(s) to protobuf (%ld bytes)"
+ "Shutting down connection to HomeKit"
+ "Stop publishing failed: %@"
+ "Stopped publishing"
+ "Stopping publishing"
+ "com.apple.intelligencecontextd.entity-feeds-updated"
+ "com.apple.intelligenceflow.context"
+ "com.apple.notifyd.matching"
+ "liveAppEntityItems completed %{public}s - Returned %ld entities"
+ "liveAppEntityItems starting for %{public}s"
```
