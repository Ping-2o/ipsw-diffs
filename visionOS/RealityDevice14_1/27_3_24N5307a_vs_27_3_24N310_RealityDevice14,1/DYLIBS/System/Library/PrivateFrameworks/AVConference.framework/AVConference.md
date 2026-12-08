## AVConference

> `/System/Library/PrivateFrameworks/AVConference.framework/AVConference`

```diff

 2265.5.2.0.0
-  __TEXT.__text: 0x7e2724
-  __TEXT.__objc_methlist: 0x3abc0
+  __TEXT.__text: 0x7e2d20
+  __TEXT.__objc_methlist: 0x3abe8
   __TEXT.__const: 0xcb60
-  __TEXT.__cstring: 0xa1e35
-  __TEXT.__oslogstring: 0x142ad6
-  __TEXT.__gcc_except_tab: 0x2e78
+  __TEXT.__cstring: 0xa1e97
+  __TEXT.__oslogstring: 0x142b6d
+  __TEXT.__gcc_except_tab: 0x2e9c
   __TEXT.__dlopen_cstrs: 0x108
   __TEXT.__ustring: 0x2d4
-  __TEXT.__unwind_info: 0x12680
+  __TEXT.__unwind_info: 0x126a0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_protolist: 0x4f0
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x18c98
+  __DATA_CONST.__objc_selrefs: 0x18cb0
   __DATA_CONST.__objc_protorefs: 0x48
   __DATA_CONST.__objc_superrefs: 0x1258
   __DATA_CONST.__objc_arraydata: 0x27a0
   __DATA_CONST.__got: 0x1c70
-  __AUTH_CONST.__const: 0x86b8
+  __AUTH_CONST.__const: 0x86e8
   __AUTH_CONST.__cfstring: 0x29ec0
   __AUTH_CONST.__objc_const: 0x6d238
   __AUTH_CONST.__weak_auth_got: 0x28

   - /usr/lib/libspindump.dylib
   - /usr/lib/libtailspin.dylib
   - /usr/lib/libz.1.dylib
-  Functions: 35784
-  Symbols:   42185
-  CStrings:  34212
+  Functions: 35790
+  Symbols:   42193
+  CStrings:  34215
 
Symbols:
+ -[VCMediaStreamManager isStreamToken:ownedByClientPID:]
+ -[VCRemoteVideoManager isClientAuthorizedToInitializeWithArguments:auditToken:entitlementStatus:]
+ -[VCVideoCaptureServer sendMessageToCameraPreviewClients:arguments:]
+ GCC_except_table124
+ GCC_except_table139
+ GCC_except_table187
+ GCC_except_table237
+ GCC_except_table239
+ GCC_except_table255
+ GCC_except_table280
+ GCC_except_table289
+ GCC_except_table292
+ GCC_except_table295
+ GCC_except_table338
+ GCC_except_table75
+ ___55-[VCMediaStreamManager isStreamToken:ownedByClientPID:]_block_invoke
+ ___68-[VCVideoCaptureServer sendMessageToCameraPreviewClients:arguments:]_block_invoke
+ ___block_descriptor_40_e8_32o_e39_B64?0"NSDictionary"8{?=[8I]}16q48^56l
- GCC_except_table120
- GCC_except_table183
- GCC_except_table231
- GCC_except_table233
- GCC_except_table253
- GCC_except_table278
- GCC_except_table287
- GCC_except_table290
- GCC_except_table293
- GCC_except_table336
CStrings:
+ " [%s] %s:%d %@(%p) Public client does not own stream. streamToken=%ld clientPID=%d"
+ " [%s] %s:%d Public client does not own stream. streamToken=%ld clientPID=%d"
+ " [%s] %s:%d SwitchManager: Non-seed build - using master local switch: %08X"
+ "-[VCRemoteVideoManager isClientAuthorizedToInitializeWithArguments:auditToken:entitlementStatus:]"
- " [%s] %s:%d SwitchManager: A/B testing turned off - using master local switch: %08X"
```
