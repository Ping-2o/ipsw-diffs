## PrivacyAccounting

> `/System/Library/PrivateFrameworks/PrivacyAccounting.framework/PrivacyAccounting`

```diff

-149.0.0.0.0
-  __TEXT.__text: 0x1c6b8
-  __TEXT.__objc_methlist: 0x2114
-  __TEXT.__const: 0x690
-  __TEXT.__cstring: 0x10fc
-  __TEXT.__oslogstring: 0x9dc
-  __TEXT.__gcc_except_tab: 0x574
+150.0.1.0.0
+  __TEXT.__text: 0x1d908
+  __TEXT.__objc_methlist: 0x212c
+  __TEXT.__const: 0x6c0
+  __TEXT.__cstring: 0x116c
+  __TEXT.__oslogstring: 0xb4f
+  __TEXT.__gcc_except_tab: 0x590
   __TEXT.__constg_swiftt: 0x26c
-  __TEXT.__swift5_typeref: 0x1fd
+  __TEXT.__swift5_typeref: 0x213
   __TEXT.__swift5_fieldmd: 0x14c
   __TEXT.__swift5_builtin: 0x14
   __TEXT.__swift5_reflstr: 0xbd

   __TEXT.__swift5_types: 0x28
   __TEXT.__swift5_capture: 0x10
   __TEXT.__swift5_protos: 0x4
-  __TEXT.__unwind_info: 0xaa0
+  __TEXT.__unwind_info: 0xae0
   __TEXT.__eh_frame: 0x1f8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0xd8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xe10
+  __DATA_CONST.__objc_selrefs: 0xe20
   __DATA_CONST.__objc_protorefs: 0x40
   __DATA_CONST.__objc_superrefs: 0x140
-  __DATA_CONST.__got: 0x308
-  __AUTH_CONST.__const: 0x600
+  __DATA_CONST.__got: 0x330
+  __AUTH_CONST.__const: 0x628
   __AUTH_CONST.__cfstring: 0xe00
   __AUTH_CONST.__objc_const: 0x4640
   __AUTH_CONST.__objc_intobj: 0x78
-  __AUTH_CONST.__auth_got: 0x760
-  __AUTH.__objc_data: 0xc00
+  __AUTH_CONST.__auth_got: 0x800
+  __AUTH.__objc_data: 0x930
   __AUTH.__data: 0x188
   __DATA.__objc_ivar: 0x228
-  __DATA.__data: 0xa50
+  __DATA.__data: 0xa70
   __DATA.__bss: 0x5c8
-  __DATA_DIRTY.__objc_data: 0x430
+  __DATA_DIRTY.__objc_data: 0x700
   __DATA_DIRTY.__data: 0x30
   __DATA_DIRTY.__bss: 0xd8
-  __DATA_DIRTY.__common: 0x8
+  __DATA_DIRTY.__common: 0x18
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /System/Library/PrivateFrameworks/BiomePubSub.framework/BiomePubSub
   - /System/Library/PrivateFrameworks/BiomeStorage.framework/BiomeStorage
   - /System/Library/PrivateFrameworks/BiomeStreams.framework/BiomeStreams
+  - /System/Library/PrivateFrameworks/OSEligibility.framework/OSEligibility
   - /System/Library/PrivateFrameworks/ProtocolBuffer.framework/ProtocolBuffer
   - /System/Library/PrivateFrameworks/RunningBoardServices.framework/RunningBoardServices
   - /System/Library/PrivateFrameworks/TCC.framework/TCC

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 92E5390F-A548-3F05-A4AC-D53D119183FC
-  Functions: 873
-  Symbols:   1738
-  CStrings:  206
+  UUID: 7846D3F4-7BE0-355A-B418-F80AD5DC77B0
+  Functions: 888
+  Symbols:   1751
+  CStrings:  215
 
Symbols:
+ -[PAAccessLogger refreshLoggingOptions]
+ -[PAAccessLogger startObservingEligibilityChanges]
+ GCC_except_table23
+ GCC_except_table31
+ GCC_except_table37
+ GCC_except_table38
+ GCC_except_table46
+ GCC_except_table57
+ _OBJC_IVAR_$_PAAccessLogger._eligibilityChangedNotificationToken
+ ___50-[PAAccessLogger startObservingEligibilityChanges]_block_invoke
+ ___swift_allocate_value_buffer
+ ___swift_destroy_boxed_opaque_existential_0
+ ___swift_project_value_buffer
+ __swiftImmortalRefCount
+ _swift_arrayDestroy
+ _swift_errorRetain
+ _swift_getObjectType
+ _swift_slowAlloc
+ _swift_slowDealloc
+ _symbolic ______p s5ErrorP
+ _symbolic _____y_____G s23_ContiguousArrayStorageC s5UInt8V
- GCC_except_table20
- GCC_except_table25
- GCC_except_table27
- GCC_except_table42
- GCC_except_table54
- _MobileGestalt_get_current_device
- _MobileGestalt_get_greenTeaDeviceCapability
- _OBJC_IVAR_$_PACoalescingIntervalTracker._loggingOptions
CStrings:
+ "Eligibility changed; contacts access counts within minute: %{bool}d -> %{bool}d"
+ "Failed to read eligibility for %{public}s: %{public}s"
+ "Failed to register for eligibility changed notifications with code=%u"
+ "OSEligibility result%{public}s"
+ "OSEligibilityClient"
+ "Received eligibility changed notification with token=%d"
+ "Registered for eligibility changed notifications with token=%d"
+ "com.apple.os-eligibility-domain.change.oganesson"
+ "com.apple.privacyaccounting"
```
