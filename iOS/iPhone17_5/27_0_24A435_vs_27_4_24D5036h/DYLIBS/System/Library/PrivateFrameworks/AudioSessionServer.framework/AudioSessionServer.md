## AudioSessionServer

> `/System/Library/PrivateFrameworks/AudioSessionServer.framework/AudioSessionServer`

```diff

-449.107.0.0.0
-  __TEXT.__text: 0x6f484
-  __TEXT.__realtime: 0x49c
+449.306.0.0.0
+  __TEXT.__text: 0x6fa74
+  __TEXT.__realtime: 0x4b4
   __TEXT.__objc_methlist: 0xc4c
-  __TEXT.__gcc_except_tab: 0xa638
+  __TEXT.__gcc_except_tab: 0xa704
   __TEXT.__const: 0xbd0
-  __TEXT.__cstring: 0x490c
-  __TEXT.__oslogstring: 0x547e
+  __TEXT.__cstring: 0x492f
+  __TEXT.__oslogstring: 0x5583
   __TEXT.__dlopen_cstrs: 0x5a
-  __TEXT.__unwind_info: 0x2d48
+  __TEXT.__unwind_info: 0x2d50
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_selrefs: 0x8a0
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x38
-  __DATA_CONST.__got: 0x4e0
+  __DATA_CONST.__got: 0x4e8
   __AUTH_CONST.__const: 0x1188
-  __AUTH_CONST.__cfstring: 0xf40
+  __AUTH_CONST.__cfstring: 0xf60
   __AUTH_CONST.__objc_const: 0xe00
   __AUTH_CONST.__weak_auth_got: 0x30
   __AUTH_CONST.__objc_intobj: 0x138

   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 3F9C1F72-69CA-305B-BE88-296AB9274C3D
-  Functions: 1673
-  Symbols:   2596
-  CStrings:  1014
+  UUID: BC913B85-22BF-3714-AE84-575515383A8A
+  Functions: 1675
+  Symbols:   2606
+  CStrings:  1018
 
Symbols:
+ GCC_except_table114
+ GCC_except_table118
+ GCC_except_table129
+ GCC_except_table133
+ GCC_except_table134
+ GCC_except_table137
+ GCC_except_table143
+ GCC_except_table169
+ GCC_except_table235
+ GCC_except_table242
+ GCC_except_table243
+ _SecTaskGetCodeSignStatus
+ __ZN4avas6server20LegacySessionManager27FindSourceSessionForSiblingERK13audit_token_tS4_jPU39objcproto28AVAudioSessionServerDelegate11objc_object
+ ___block_descriptor_56_ea8_40c69_ZTSNSt3__110shared_ptrIN4avas6server18DeviceTimeObserver8TimeInfoEEE_e53_v16?0r^{AudioTimeStamp=dQdQ{SMPTETime=ssIIIssss}II}8l
+ ___copy_helper_block_ea8_40c69_ZTSNSt3__110shared_ptrIN4avas6server18DeviceTimeObserver8TimeInfoEEE
+ ___destroy_helper_block_ea8_40c69_ZTSNSt3__110shared_ptrIN4avas6server18DeviceTimeObserver8TimeInfoEEE
+ _kAudioSessionNotification_InterruptionInfoKey_EndInterruptionLikelyToBeResumable
- GCC_except_table113
- GCC_except_table131
- GCC_except_table232
- GCC_except_table233
- GCC_except_table239
- __ZN4avas6server20LegacySessionManager27FindSourceSessionForSiblingERK13audit_token_tjPU39objcproto28AVAudioSessionServerDelegate11objc_object
- ___block_descriptor_56_ea8_32c69_ZTSNSt3__110shared_ptrIN4avas6server18DeviceTimeObserver8TimeInfoEEE_e53_v16?0r^{AudioTimeStamp=dQdQ{SMPTETime=ssIIIssss}II}8l
Functions:
~ __ZZNK4avas6server20LegacySessionManager33FindSessionAndVerifyOwnershipPrivINS0_17SessionCollection25SessionPresentingIteratorEEET_S5_S5_jRKNS0_15ProcessIdentityERKNSt3__18optionalINS1_24EntitlementExceptionTypeEEEENKUlRKS5_E_clINS9_4pairIjNS9_10shared_ptrINS0_18ISessionPresentingEEEEEEEDaSG_ : 440 -> 424
~ ____ZN4avas6server18DeviceTimeObserver10DeviceSlot15timestampWriterEv_block_invoke : 296 -> 284
~ __ZNK5caulk10concurrent12atomic_valueINSt3__18optionalIN4avas6server18DeviceTimeObserver10AnchorInfoEEELi2ELi6EE4loadEv : 156 -> 164
~ -[AVAudioSessionRemoteXPCClient createSession:reply:] : 3036 -> 3040
~ ___101-[AVAudioSessionRemoteXPCClient setProperties:values:MXProperties:batchStrategy:genericMXPipe:reply:]_block_invoke : 2724 -> 3276
- __ZN4avas6server20LegacySessionManager27FindSourceSessionForSiblingERK13audit_token_tjPU39objcproto28AVAudioSessionServerDelegate11objc_object
~ __ZZNK4avas6server20LegacySessionManager33FindSessionAndVerifyOwnershipPrivINSt3__120__map_const_iteratorINS3_21__tree_const_iteratorINS3_12__value_typeIjNS3_10shared_ptrINS0_16AudioSessionInfoEEEEEPNS3_11__tree_nodeISA_PvEElEEEEEET_SH_SH_jRKNS0_15ProcessIdentityERKNS3_8optionalINS1_24EntitlementExceptionTypeEEEENKUlRKSH_E_clINS3_4pairIKjS9_EEEEDaSR_ : 440 -> 424
+ ___copy_helper_block_ea8_40c69_ZTSNSt3__110shared_ptrIN4avas6server18DeviceTimeObserver8TimeInfoEEE
+ ___destroy_helper_block_ea8_40c69_ZTSNSt3__110shared_ptrIN4avas6server18DeviceTimeObserver8TimeInfoEEE
~ __ZN4avas6server18DeviceTimeObserver12createDeviceENS1_9DeviceKeyEyb : 1216 -> 1220
~ -[AVAudioSessionRemoteXPCClient setSessionPlayState:playState:playerType:playerRef:modes:reply:] : 348 -> 492
~ -[AVAudioSessionRemoteXPCClient setMXPropertyOnAllSessions:clientID:MXProperty:values:reply:] : 276 -> 516
~ -[AVAudioSessionRemoteXPCClient setIONode:playState:modes:reply:] : 688 -> 856
~ ____ZN12_GLOBAL__N_130HandleInterruptionNotificationEjP12NSDictionary_block_invoke : 2444 -> 2592
~ ____ZN4avas6server18DeviceTimeObserver10DeviceSlot20timestampWriterBTPtsEv_block_invoke : 740 -> 752
~ __ZN4avas6server18DeviceTimeObserver28sessionsObservingDeviceEventEj24AVAudioIOControllerEventbNSt3__18optionalIjEES5_ : 1528 -> 1676
~ __ZNSt3__14pairIN4avas6server18DeviceTimeObserver9DeviceKeyENS3_10DeviceInfoEEC2B9fqe220106INS_25__check_pair_constructionIS4_S5_EELi0EEEv : 208 -> 212
+ __ZN4avas6server20LegacySessionManager27FindSourceSessionForSiblingERK13audit_token_tS4_jPU39objcproto28AVAudioSessionServerDelegate11objc_object
~ __ZN4avas6server18DeviceTimeObserver10DeviceSlot22updateMinimalTimestampERNS_16MinimalTimeStampERKNSt3__110shared_ptrINS1_8TimeInfoEEEyyybd : 328 -> 348
~ __ZN5caulk10concurrent12atomic_valueINSt3__18optionalIN4avas6server18DeviceTimeObserver10AnchorInfoEEELi2ELi6EE5storeERKS8_ : 164 -> 168
CStrings:
+ "%25s:%-5d IONodeSession privileged play state modes (0x%lx) are not permitted over XPC"
+ "%25s:%-5d Rejected MX property %@ on all sessions (caller pid: %d)"
+ "%25s:%-5d dto stopping stale BT presentation time poller on start, a stop event was missed (device ID: %u)"
+ "EndInterruptionLikelyToBeResumable"
```
