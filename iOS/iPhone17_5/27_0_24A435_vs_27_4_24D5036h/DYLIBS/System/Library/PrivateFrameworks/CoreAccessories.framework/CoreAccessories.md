## CoreAccessories

> `/System/Library/PrivateFrameworks/CoreAccessories.framework/CoreAccessories`

```diff

-1216.2.2.0.0
-  __TEXT.__text: 0x26e4c
-  __TEXT.__objc_methlist: 0x19bc
-  __TEXT.__const: 0x150
-  __TEXT.__cstring: 0x3dbf
-  __TEXT.__oslogstring: 0x4146
+1219.80.7.0.0
+  __TEXT.__text: 0x2974c
+  __TEXT.__objc_methlist: 0x1a64
+  __TEXT.__const: 0x168
+  __TEXT.__cstring: 0x428d
+  __TEXT.__oslogstring: 0x4326
   __TEXT.__gcc_except_tab: 0x820
   __TEXT.__ustring: 0xa
-  __TEXT.__unwind_info: 0xa60
+  __TEXT.__unwind_info: 0xac0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2038
+  __DATA_CONST.__const: 0x21e8
   __DATA_CONST.__objc_classlist: 0x50
   __DATA_CONST.__objc_protolist: 0x68
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xf58
+  __DATA_CONST.__objc_selrefs: 0xfb8
   __DATA_CONST.__objc_protorefs: 0x50
   __DATA_CONST.__objc_superrefs: 0x48
   __DATA_CONST.__objc_arraydata: 0xd8
-  __DATA_CONST.__got: 0x140
-  __AUTH_CONST.__const: 0xb40
-  __AUTH_CONST.__cfstring: 0x3c00
-  __AUTH_CONST.__objc_const: 0x2368
+  __DATA_CONST.__got: 0x148
+  __AUTH_CONST.__const: 0xb60
+  __AUTH_CONST.__cfstring: 0x3ce0
+  __AUTH_CONST.__objc_const: 0x23c8
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__objc_intobj: 0x30
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__auth_got: 0x0
-  __DATA.__objc_ivar: 0xdc
+  __DATA.__objc_ivar: 0xe0
   __DATA.__data: 0x760
-  __DATA.__bss: 0x148
+  __DATA.__bss: 0x158
   __DATA_DIRTY.__objc_data: 0x320
   __DATA_DIRTY.__data: 0x138
   __DATA_DIRTY.__bss: 0x68

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 3438AA60-5926-353C-8648-17FE56BAB53A
-  Functions: 832
-  Symbols:   1897
-  CStrings:  879
+  UUID: A1C46239-7161-3E0E-9AE4-A28BD0F652D2
+  Functions: 876
+  Symbols:   1948
+  CStrings:  913
 
Symbols:
+ -[ACCHWComponentAuth displayAuthCloseSession:completionHandler:]
+ -[ACCHWComponentAuth displayAuthOpenSession:intermediateCertificate:key:completionHandler:]
+ -[ACCHWComponentAuth displayAuthRefreshAccessState:completionHandler:]
+ -[ACCHWComponentAuth displayAuthUserNVMRead:key:completionHandler:]
+ -[ACCHWComponentAuth displayAuthUserNVMWrite:key:value:completionHandler:]
+ -[ACCHWComponentAuth signTouchControllerChallenge:completionHandler:componentIndex:]
+ -[_ACCExternalAccessoryInfo ppidVersionUID]
+ -[_ACCExternalAccessoryInfo setPpidVersionUID:]
+ GCC_except_table58
+ GCC_except_table97
+ _CC_SHA256
+ _DailyNSUUIDFromString
+ _OBJC_CLASS_$_NSError
+ _OBJC_IVAR_$__ACCExternalAccessoryInfo._ppidVersionUID
+ ___64-[ACCHWComponentAuth displayAuthCloseSession:completionHandler:]_block_invoke
+ ___64-[ACCHWComponentAuth displayAuthCloseSession:completionHandler:]_block_invoke_2
+ ___67-[ACCHWComponentAuth displayAuthUserNVMRead:key:completionHandler:]_block_invoke
+ ___67-[ACCHWComponentAuth displayAuthUserNVMRead:key:completionHandler:]_block_invoke_2
+ ___70-[ACCHWComponentAuth displayAuthRefreshAccessState:completionHandler:]_block_invoke
+ ___70-[ACCHWComponentAuth displayAuthRefreshAccessState:completionHandler:]_block_invoke_2
+ ___74-[ACCHWComponentAuth displayAuthUserNVMWrite:key:value:completionHandler:]_block_invoke
+ ___74-[ACCHWComponentAuth displayAuthUserNVMWrite:key:value:completionHandler:]_block_invoke_2
+ ___84-[ACCHWComponentAuth signTouchControllerChallenge:completionHandler:componentIndex:]_block_invoke
+ ___84-[ACCHWComponentAuth signTouchControllerChallenge:completionHandler:componentIndex:]_block_invoke_2
+ ___91-[ACCHWComponentAuth displayAuthOpenSession:intermediateCertificate:key:completionHandler:]_block_invoke
+ ___91-[ACCHWComponentAuth displayAuthOpenSession:intermediateCertificate:key:completionHandler:]_block_invoke_2
+ ___acc_internalSettings_isInternalBuild_block_invoke
+ ___block_descriptor_48_e8_32s40bs_e17_v16?0"NSError"8ls40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e23_v28?0Q8B16"NSError"20ls40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e28_v24?0"NSData"8"NSError"16ls40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e28_v24?0"NSUUID"8"NSError"16ls40l8s32l8
+ ___block_descriptor_56_e8_32s40bs_e5_v8?0ls32l8s40l8
+ ___block_descriptor_58_e8_32s40bs_e5_v8?0ls32l8s40l8
+ ___block_descriptor_66_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
+ ___block_descriptor_72_e8_32s40s48s56s64bs_e5_v8?0ls32l8s64l8s40l8s48l8s56l8
+ _acc_internalSettings_boolForKey
+ _acc_internalSettings_integerForKey
+ _acc_internalSettings_isInternalBuild
+ _acc_internalSettings_isInternalBuild.isInternalBuild
+ _acc_internalSettings_isInternalBuild.onceToken
+ _dispatch_semaphore_create
+ _dispatch_semaphore_signal
+ _dispatch_semaphore_wait
+ _dispatch_time
+ _kACCExternalAccessoryPPIDVersionUIDKey
+ _kACCInfo_PPIDVersionUID
+ _kACCProperties_Connection_CreateTimestampMs
+ _kACCProperties_Endpoint_CreateTimestampMs
+ _kACCProperties_Endpoint_NFC_ShowEdgeCompensationAlert
+ _kCFACCExternalAccessoryPPIDVersionUIDKey
+ _kCFACCInfo_PPIDVersionUID
+ _kCFACCProperties_Connection_CreateTimestampMs
+ _kCFACCProperties_Endpoint_CreateTimestampMs
+ _kCFACCProperties_Endpoint_NFC_ShowEdgeCompensationAlert
- GCC_except_table38
- GCC_except_table42
- GCC_except_table51
CStrings:
+ "%@|%ld"
+ "%s"
+ "%s: authError %@"
+ "%s: can't invoke remote object %@"
+ "%s: no completion handler"
+ "%s: sessionRef:%d authError %@"
+ "%s: timed out"
+ "-[ACCHWComponentAuth displayAuthCloseSession:completionHandler:]"
+ "-[ACCHWComponentAuth displayAuthCloseSession:completionHandler:]_block_invoke"
+ "-[ACCHWComponentAuth displayAuthCloseSession:completionHandler:]_block_invoke_2"
+ "-[ACCHWComponentAuth displayAuthOpenSession:intermediateCertificate:key:completionHandler:]"
+ "-[ACCHWComponentAuth displayAuthOpenSession:intermediateCertificate:key:completionHandler:]_block_invoke"
+ "-[ACCHWComponentAuth displayAuthOpenSession:intermediateCertificate:key:completionHandler:]_block_invoke_2"
+ "-[ACCHWComponentAuth displayAuthRefreshAccessState:completionHandler:]"
+ "-[ACCHWComponentAuth displayAuthRefreshAccessState:completionHandler:]_block_invoke"
+ "-[ACCHWComponentAuth displayAuthUserNVMRead:key:completionHandler:]"
+ "-[ACCHWComponentAuth displayAuthUserNVMRead:key:completionHandler:]_block_invoke"
+ "-[ACCHWComponentAuth displayAuthUserNVMWrite:key:value:completionHandler:]"
+ "-[ACCHWComponentAuth displayAuthUserNVMWrite:key:value:completionHandler:]_block_invoke"
+ "<_ACCExternalAccessoryInfo>[%@ name='%@' manu='%@' model='%@' serial='%@' fw(active)='%@', fw(pending)='%@', hw='%@' ppid='%@' ppidVersionUID='%@']"
+ "ACCExternalAccessoryPPIDVersionUIDKey"
+ "ACCHWComponentAuth"
+ "ConnectionCreateTimestampMs"
+ "EndpointCreateTimestampMs"
+ "NFC_ShowEdgeCompensationAlert"
+ "PPIDVersionUID"
+ "Signing touch controller challenge... (completionHandler: %s)"
+ "acc_internalSettings: internal-only setting %{public}@ active"
+ "acc_internalSettings: internal-only setting %{public}@ active (%ld)"
+ "displayAuthRefreshAccessState authError %@"
+ "displayAuthUserNVMRead authError %@"
+ "displayAuthUserNVMWrite authError %@"
+ "signed touch controller challenge authError %d"
+ "v24@?0@\"NSUUID\"8@\"NSError\"16"
+ "v28@?0Q8B16@\"NSError\"20"
- "<_ACCExternalAccessoryInfo>[%@ name='%@' manu='%@' model='%@' serial='%@' fw(active)='%@', fw(pending)='%@', hw='%@' ppid='%@']"
```
