## HMFoundation

> `/System/Library/PrivateFrameworks/HMFoundation.framework/HMFoundation`

```diff

-1493.1.5.1.1
-  __TEXT.__text: 0x98a7c
+1535.4.8.0.0
+  __TEXT.__text: 0xa2f94
   __TEXT.__delay_stubs: 0x400
   __TEXT.__delay_helper: 0x294
-  __TEXT.__objc_methlist: 0x79c4
-  __TEXT.__const: 0x3100
+  __TEXT.__objc_methlist: 0x7b34
+  __TEXT.__const: 0x3440
   __TEXT.__dlopen_cstrs: 0xf8
-  __TEXT.__swift5_typeref: 0xb6e
-  __TEXT.__swift5_reflstr: 0x42a
-  __TEXT.__swift5_assocty: 0x88
-  __TEXT.__constg_swiftt: 0xe10
-  __TEXT.__swift5_fieldmd: 0x7c4
-  __TEXT.__swift5_proto: 0x6c
-  __TEXT.__swift5_types: 0xb4
-  __TEXT.__cstring: 0x31c7
-  __TEXT.__swift5_capture: 0x670
-  __TEXT.__swift_as_entry: 0x19c
-  __TEXT.__swift_as_ret: 0x1c4
-  __TEXT.__swift_as_cont: 0x228
+  __TEXT.__swift5_typeref: 0xc73
+  __TEXT.__cstring: 0x323a
+  __TEXT.__constg_swiftt: 0xf5c
+  __TEXT.__swift5_reflstr: 0x488
+  __TEXT.__swift5_fieldmd: 0x890
+  __TEXT.__swift5_capture: 0x6b4
+  __TEXT.__swift5_proto: 0x7c
+  __TEXT.__swift5_types: 0xc8
+  __TEXT.__swift_as_entry: 0x1cc
+  __TEXT.__swift_as_ret: 0x1f8
+  __TEXT.__swift_as_cont: 0x274
+  __TEXT.__swift5_types2: 0x4
+  __TEXT.__oslogstring: 0x80d7
   __TEXT.__swift5_protos: 0x20
-  __TEXT.__oslogstring: 0x8109
-  __TEXT.__gcc_except_tab: 0x1a9c
+  __TEXT.__swift5_assocty: 0x88
+  __TEXT.__gcc_except_tab: 0x1b68
   __TEXT.__ustring: 0x8
-  __TEXT.__unwind_info: 0x31f8
-  __TEXT.__eh_frame: 0x3278
+  __TEXT.__unwind_info: 0x3518
+  __TEXT.__eh_frame: 0x3a38
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1638
-  __DATA_CONST.__objc_classlist: 0x478
-  __DATA_CONST.__objc_catlist: 0xa8
-  __DATA_CONST.__objc_protolist: 0x1d8
+  __DATA_CONST.__const: 0x1640
+  __DATA_CONST.__objc_classlist: 0x480
+  __DATA_CONST.__objc_catlist: 0xb0
+  __DATA_CONST.__objc_protolist: 0x1e0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3148
+  __DATA_CONST.__objc_selrefs: 0x31a8
   __DATA_CONST.__objc_protorefs: 0x40
-  __DATA_CONST.__objc_superrefs: 0x388
+  __DATA_CONST.__objc_superrefs: 0x390
   __DATA_CONST.__objc_arraydata: 0x20
-  __DATA_CONST.__got: 0x820
-  __AUTH_CONST.__const: 0x2338
-  __AUTH_CONST.__cfstring: 0x4b80
-  __AUTH_CONST.__objc_const: 0xe6b8
+  __DATA_CONST.__got: 0x860
+  __AUTH_CONST.__const: 0x2710
+  __AUTH_CONST.__cfstring: 0x4bc0
+  __AUTH_CONST.__objc_const: 0xe998
   __AUTH_CONST.__objc_intobj: 0x60
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0x1390
-  __AUTH.__objc_data: 0x1b80
+  __AUTH_CONST.__auth_got: 0x1470
+  __AUTH.__objc_data: 0x1bd0
   __AUTH.__data: 0x310
   __AUTH.__thread_vars: 0x18
   __AUTH.__thread_bss: 0x8
   __DATA.__objc_ivar: 0x1b0
-  __DATA.__data: 0x27cc
-  __DATA.__bss: 0xaa0
-  __DATA_DIRTY.__objc_ivar: 0x5ac
+  __DATA.__data: 0x2a34
+  __DATA.__bss: 0xcc0
+  __DATA_DIRTY.__objc_ivar: 0x5bc
   __DATA_DIRTY.__objc_data: 0x1090
   __DATA_DIRTY.__bss: 0x538
   - /System/Library/Frameworks/CFNetwork.framework/CFNetwork

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 7C335F0B-17B9-302A-8D5D-E73EB03DE9AC
-  Functions: 3668
-  Symbols:   5519
-  CStrings:  1427
+  UUID: 02F58536-BC59-3DDB-88CD-2B7816E6AD4E
+  Functions: 3846
+  Symbols:   5611
+  CStrings:  1430
 
Symbols:
+ +[HMFFlow flowWithPropagatedUUID:]
+ +[HMFNetMonitor monitorWithNetAddress:queue:]
+ +[HMFSystemDefaultNetworkPathMonitor logCategory]
+ +[HMFSystemDefaultNetworkPathMonitor shared]
+ -[HMFNetMonitor _notifyReachabilityDidChange:]
+ -[HMFOperationBudget initWithLimit:rate:timerProvider:]
+ -[HMFScheduler initWithOperationQueue:]
+ -[HMFScheduler operationQueue]
+ -[HMFSystemDefaultNetworkPathMonitor .cxx_destruct]
+ -[HMFSystemDefaultNetworkPathMonitor _applyInitialPath:]
+ -[HMFSystemDefaultNetworkPathMonitor _handlePathUpdate:]
+ -[HMFSystemDefaultNetworkPathMonitor _notifyReachabilityDidChange:]
+ -[HMFSystemDefaultNetworkPathMonitor addObserver:]
+ -[HMFSystemDefaultNetworkPathMonitor currentPath]
+ -[HMFSystemDefaultNetworkPathMonitor dealloc]
+ -[HMFSystemDefaultNetworkPathMonitor initWithQueue:]
+ -[HMFSystemDefaultNetworkPathMonitor logIdentifier]
+ -[HMFSystemDefaultNetworkPathMonitor observers]
+ -[HMFSystemDefaultNetworkPathMonitor pathMonitor]
+ -[HMFSystemDefaultNetworkPathMonitor queue]
+ -[HMFSystemDefaultNetworkPathMonitor reachabilityPath]
+ -[HMFSystemDefaultNetworkPathMonitor removeObserver:]
+ -[HMFSystemDefaultNetworkPathMonitor setCurrentPath:]
+ -[__HMFNetAddressMonitor _applyInitialPath:]
+ -[__HMFNetAddressMonitor initWithNetAddress:queue:]
+ -[__HMFNetAddressMonitor queue]
+ _HMFProductInfoEclipseCOSVersion
+ _HMFProductInfoFizzCOSVersion
+ _HMFProductInfoLotusCOSVersion
+ _HMFProductInfoOrchidCOSVersion
+ _HMFProductInfoRaveCOSVersion
+ _OBJC_CLASS_$_HMFSystemDefaultNetworkPathMonitor
+ _OBJC_METACLASS_$_HMFSystemDefaultNetworkPathMonitor
+ __IVARS__TtC12HMFoundation23CancellableContinuation
+ __OBJC_$_CATEGORY_CLASS_METHODS_NSArray_$_HMFoundation
+ __OBJC_$_CATEGORY_NSArray_$_HMFoundation
+ __OBJC_$_CATEGORY_NSData_$_HMFZeroing
+ __OBJC_$_CATEGORY_NSOperation_$_HMFScheduler
+ __OBJC_$_CLASS_METHODS_HMFFuture(Combinators|Convenience|NSOperation|Timeout|Waiting)
+ __OBJC_$_CLASS_METHODS_HMFSystemDefaultNetworkPathMonitor
+ __OBJC_$_CLASS_METHODS_NSData(HMFZeroing|HMFCalendarCreation|HMFoundation|FastEncoding|MemoryMapping|HMFTimeZoneCreation)
+ __OBJC_$_CLASS_PROP_LIST_HMFSystemDefaultNetworkPathMonitor
+ __OBJC_$_INSTANCE_METHODS_HMFFuture(Combinators|Convenience|NSOperation|Timeout|Waiting)
+ __OBJC_$_INSTANCE_METHODS_HMFSystemDefaultNetworkPathMonitor
+ __OBJC_$_INSTANCE_METHODS_NSArray(HMFoundation|HMFDeprecated|KeyPathLookup)
+ __OBJC_$_INSTANCE_METHODS_NSData(HMFZeroing|HMFCalendarCreation|HMFoundation|FastEncoding|MemoryMapping|HMFTimeZoneCreation)
+ __OBJC_$_INSTANCE_VARIABLES_HMFSystemDefaultNetworkPathMonitor
+ __OBJC_$_PROP_LIST_HMFNetworkPathMonitoring
+ __OBJC_$_PROP_LIST_HMFScheduler
+ __OBJC_$_PROP_LIST_HMFSystemDefaultNetworkPathMonitor
+ __OBJC_$_PROP_LIST_NSArray_$_HMFoundation
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_HMFNetworkPathMonitoring
+ __OBJC_$_PROTOCOL_METHOD_TYPES_HMFNetworkPathMonitoring
+ __OBJC_$_PROTOCOL_REFS_HMFNetworkPathMonitoring
+ __OBJC_CATEGORY_PROTOCOLS_$_NSArray_$_HMFoundation
+ __OBJC_CATEGORY_PROTOCOLS_$_NSOperation_$_HMFScheduler
+ __OBJC_CLASS_PROTOCOLS_$_HMFSystemDefaultNetworkPathMonitor
+ __OBJC_CLASS_PROTOCOLS_$_NSData(HMFZeroing|HMFCalendarCreation|HMFoundation|FastEncoding|MemoryMapping|HMFTimeZoneCreation)
+ __OBJC_CLASS_RO_$_HMFSystemDefaultNetworkPathMonitor
+ __OBJC_LABEL_PROTOCOL_$_HMFNetworkPathMonitoring
+ __OBJC_METACLASS_RO_$_HMFSystemDefaultNetworkPathMonitor
+ __OBJC_PROTOCOL_$_HMFNetworkPathMonitoring
+ ___44+[HMFSystemDefaultNetworkPathMonitor shared]_block_invoke
+ ___49+[HMFSystemDefaultNetworkPathMonitor logCategory]_block_invoke
+ ___51-[__HMFNetAddressMonitor initWithNetAddress:queue:]_block_invoke
+ ___52-[HMFSystemDefaultNetworkPathMonitor initWithQueue:]_block_invoke
+ ___HMFNetMonitorNotify
+ ___HMFNetPathCopyDefault
+ ___HMFNetPathMonitorCreate
+ ___HMFNetPathReachabilityPath
+ ___swift_assignWithCopy_strong
+ ___swift_assignWithTake_strong
+ ___swift_assign_boxed_opaque_existential_0
+ ___swift_cannot_copy_noncopyable_type
+ ___swift_destroy_strong
+ ___swift_initWithCopy_strong
+ ___swift_memcpy8_8
+ ___unnamed_3
+ __os_feature_enabled_impl
+ _dispatch_queue_create_with_target$V2
+ _nw_path_create_default_evaluator
+ _swift_initEnumMetadataMultiPayload
+ _swift_release_x9
+ _symbolic SDySSypGSg
+ _symbolic SS3key_t
+ _symbolic ScCySDySSypGSg______pG s5ErrorP
+ _symbolic ScCySDySSypGSg______pGSg s5ErrorP
+ _symbolic ScCyxq_G
+ _symbolic _____ 12HMFoundation17HMFMessagePayloadO
+ _symbolic _____ 12HMFoundation17HMFMessagePayloadO0C5ErrorO
+ _symbolic _____ 12HMFoundation23CancellableContinuationC
+ _symbolic _____ 12HMFoundation23CancellableContinuationC12ResumeHandleV
+ _symbolic _____ 12HMFoundation23CancellableContinuationC5State33_BC72CE195F1A792348A6ADCE471D45B6LLO
+ _symbolic _____ 12HMFoundation3HMFO12TimeoutErrorV
+ _symbolic _____ySDySSypGSg______pG 12HMFoundation23CancellableContinuationC s5ErrorP
+ _symbolic _____ySDySSypGSg______p_G 12HMFoundation23CancellableContinuationC5State33_BC72CE195F1A792348A6ADCE471D45B6LLO s5ErrorP
+ _symbolic _____ySSG s23_ContiguousArrayStorageC
+ _symbolic _____ySsG s23_ContiguousArrayStorageC
+ _symbolic _____y_____ySDySSypGSg______p_GG 15Synchronization5MutexVAARi_zrlE 12HMFoundation23CancellableContinuationC5State33_BC72CE195F1A792348A6ADCE471D45B6LLO s5ErrorP
+ _symbolic _____y_____yxq__GG 15Synchronization5MutexVAARi_zrlE 12HMFoundation23CancellableContinuationC5State33_BC72CE195F1A792348A6ADCE471D45B6LLO
+ _symbolic _____yxq_G 12HMFoundation23CancellableContinuationC
+ _symbolic _____yxq_G s6ResultOsRi_zRi0_zrlE
+ _symbolic ypSg
+ _type_layout_string 12HMFoundation17HMFMessagePayloadO0C5ErrorO
+ _type_layout_string 12HMFoundation3HMFO12TimeoutErrorV
+ _type_layout_string s8SendableRzs5ErrorR_r0_l12HMFoundation23CancellableContinuationC12ResumeHandleVyxq__G
- -[HMFScheduler initWithQueue:]
- __OBJC_$_CATEGORY_NSArray_$_KeyPathLookup
- __OBJC_$_CATEGORY_NSData_$_HMFCalendarCreation
- __OBJC_$_CLASS_METHODS_HMFFuture(Timeout|Convenience|Waiting|Combinators|NSOperation)
- __OBJC_$_CLASS_METHODS_NSArray(KeyPathLookup|HMFoundation|HMFDeprecated)
- __OBJC_$_CLASS_METHODS_NSData(HMFCalendarCreation|HMFZeroing|HMFoundation|FastEncoding|MemoryMapping|HMFTimeZoneCreation)
- __OBJC_$_INSTANCE_METHODS_HMFFuture(Timeout|Convenience|Waiting|Combinators|NSOperation)
- __OBJC_$_INSTANCE_METHODS_NSArray(KeyPathLookup|HMFoundation|HMFDeprecated)
- __OBJC_$_INSTANCE_METHODS_NSData(HMFCalendarCreation|HMFZeroing|HMFoundation|FastEncoding|MemoryMapping|HMFTimeZoneCreation)
- __OBJC_CLASS_PROTOCOLS_$_NSArray(KeyPathLookup|HMFoundation|HMFDeprecated)
- __OBJC_CLASS_PROTOCOLS_$_NSData(HMFCalendarCreation|HMFZeroing|HMFoundation|FastEncoding|MemoryMapping|HMFTimeZoneCreation)
- ___45-[__HMFNetAddressMonitor initWithNetAddress:]_block_invoke
- ___block_descriptor_48_e8_32s40w_e5_v8?0lw40l8s32l8
- _inet_ntoa
CStrings:
+ "HMFCodablePropagatedFlowUUID"
+ "HomeAccessory"
+ "InternalErrorMarker"
+ "Operation timed out after "
+ "[%{public}@] inet_ntop() failed with '%s' (%d) for sockaddr_in6: %@"
+ "[%{public}@] inet_ntop() failed with '%s' (%d) for sockaddr_in: %@"
+ "defaultPathNetMonitor"
+ "inet_ntop() failed with '%s' (%d) for sockaddr_in6: %@"
+ "inet_ntop() failed with '%s' (%d) for sockaddr_in: %@"
- "Notifying delegate address is reachable"
- "Notifying delegate address is unreachable"
- "[%{public}@] Notifying delegate address is reachable"
- "[%{public}@] Notifying delegate address is unreachable"
- "[%{public}@] inet_ntop() failed  with '%s' (%d) for sockaddr_in6: %@"
- "inet_ntop() failed  with '%s' (%d) for sockaddr_in6: %@"
```
