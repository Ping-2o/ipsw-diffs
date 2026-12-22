## SecureSessionManagement

> `/System/Library/PrivateFrameworks/SecureSessionManagement.framework/SecureSessionManagement`

```diff

-217.11.0.0.0
-  __TEXT.__text: 0x37828
-  __TEXT.__const: 0x12c8
-  __TEXT.__cstring: 0x2bb
-  __TEXT.__constg_swiftt: 0x7ec
-  __TEXT.__swift5_typeref: 0x6b4
+262.2.0.0.0
+  __TEXT.__text: 0x3b670
+  __TEXT.__const: 0x1478
+  __TEXT.__swift5_typeref: 0x776
+  __TEXT.__swift5_fieldmd: 0x764
+  __TEXT.__constg_swiftt: 0x938
   __TEXT.__swift5_builtin: 0x64
-  __TEXT.__swift5_reflstr: 0x4d0
-  __TEXT.__swift5_fieldmd: 0x6c0
-  __TEXT.__swift5_types: 0x60
-  __TEXT.__oslogstring: 0x876
-  __TEXT.__swift5_capture: 0x1ec
-  __TEXT.__swift5_proto: 0x6c
-  __TEXT.__swift_as_entry: 0xa4
-  __TEXT.__swift_as_ret: 0x134
-  __TEXT.__swift_as_cont: 0x1ec
+  __TEXT.__swift5_reflstr: 0x580
+  __TEXT.__swift5_protos: 0x2c
+  __TEXT.__swift5_proto: 0x74
+  __TEXT.__swift5_types: 0x6c
+  __TEXT.__cstring: 0x31b
+  __TEXT.__oslogstring: 0xb96
+  __TEXT.__swift5_capture: 0x1fc
+  __TEXT.__swift_as_entry: 0xc0
+  __TEXT.__swift_as_ret: 0x178
+  __TEXT.__swift_as_cont: 0x254
   __TEXT.__swift5_mpenum: 0x10
-  __TEXT.__swift5_protos: 0x24
   __TEXT.__swift5_assocty: 0x18
-  __TEXT.__unwind_info: 0xb80
-  __TEXT.__eh_frame: 0x26e0
+  __TEXT.__unwind_info: 0xd38
+  __TEXT.__eh_frame: 0x2d78
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_selrefs: 0x18
   __DATA_CONST.__got: 0x0
-  __AUTH_CONST.__const: 0xc30
-  __AUTH_CONST.__objc_const: 0x620
-  __AUTH_CONST.__auth_got: 0x690
-  __AUTH.__objc_data: 0x140
-  __AUTH.__data: 0x850
-  __DATA.__data: 0x3d8
-  __DATA.__common: 0x78
+  __AUTH_CONST.__const: 0xe10
+  __AUTH_CONST.__objc_const: 0x6a0
+  __AUTH_CONST.__auth_got: 0x728
+  __AUTH.__objc_data: 0xa0
+  __AUTH.__data: 0x3e8
+  __DATA.__data: 0x320
+  __DATA.__common: 0x60
   __DATA.__bss: 0xb90
+  __DATA_DIRTY.__objc_data: 0xa0
+  __DATA_DIRTY.__data: 0x650
+  __DATA_DIRTY.__common: 0x18
+  __DATA_DIRTY.__bss: 0x80
   - /System/Library/Frameworks/Foundation.framework/Foundation
+  - /System/Library/PrivateFrameworks/MobileKeyBag.framework/MobileKeyBag
   - /System/Library/PrivateFrameworks/PairedDeviceRegistry.framework/PairedDeviceRegistry
   - /System/Library/PrivateFrameworks/SecurePairing.framework/SecurePairing
   - /System/Library/PrivateFrameworks/SecurePairingSession.framework/SecurePairingSession

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: C0DA3EB2-901A-359D-9B46-7E013BD7004D
-  Functions: 706
-  Symbols:   324
-  CStrings:  51
+  UUID: D6B83F36-E4E2-3B29-BFEF-552F13A13F5B
+  Functions: 796
+  Symbols:   352
+  CStrings:  66
 
Symbols:
+ _MKBDeviceUnlockedSinceBoot
+ _OBJC_CLASS_$_OS_dispatch_queue
+ __Block_copy
+ __Block_release
+ __NSConcreteStackBlock
+ ___swift_closure_destructor.180Tm
+ ___swift_destroy_boxed_opaque_existential_0Tm
+ _block_copy_helper
+ _block_descriptor
+ _block_destroy_helper
+ _swift_continuation_await
+ _swift_continuation_init
+ _swift_dynamicCast
+ _swift_getErrorValue
+ _swift_getObjCClassMetadata
+ _swift_retain_x2
+ _symbolic $s23SecureSessionManagement17KeyRecordOrderingP
+ _symbolic $s23SecureSessionManagement19FirstUnlockCheckingP
+ _symbolic Say_____G 8Dispatch0A13WorkItemFlagsV
+ _symbolic Sb
+ _symbolic ScCySb_____G s5NeverO
+ _symbolic _____ 23SecureSessionManagement08FollowerB7ManagerC22CaptureAlreadyInFlightV
+ _symbolic _____ 23SecureSessionManagement0A18PairingStatusQueryO
+ _symbolic _____ 23SecureSessionManagement24DeviceFirstUnlockCheckerV
+ _symbolic _____SgyYaYbcSg s6UInt64V
+ _symbolic ______p 23SecureSessionManagement17KeyRecordOrderingP
+ _symbolic ______p 23SecureSessionManagement18KeyRecordProvidingP
+ _symbolic ______p 23SecureSessionManagement19FirstUnlockCheckingP
+ _symbolic ______pSg 23SecureSessionManagement17KeyRecordOrderingP
- ___swift_closure_destructor.146Tm
CStrings:
+ "Attempted to remove tag=%llu while in-flight"
+ "Debug tag %llu in use; %s"
+ "Holding rotated-out tag=%llu — capture in flight"
+ "Key generation request skipped: lead can't answer it"
+ "Removed secure session tag=%llu"
+ "SecurePairingStatusQuery: isPaired failed: %{public}s"
+ "SecurePairingStatusQuery: isPaired=%{bool,public}d"
+ "SecurePairingStatusQuery: no active paired device"
+ "commitSecureSessionIndex: failed to advance tag=%llu from=%ld: %@"
+ "isActivePeerSecurePaired()"
+ "nextSecureSessionIndex called on key store that doesn't provide ordering"
+ "nextSecureSessionIndex: a capture is already in flight for tag=%llu"
+ "nextSecureSessionIndex: active tag=%llu has no backing record; clearing stale cache and requesting a new session"
+ "no active session"
+ "overriding active session"
```
