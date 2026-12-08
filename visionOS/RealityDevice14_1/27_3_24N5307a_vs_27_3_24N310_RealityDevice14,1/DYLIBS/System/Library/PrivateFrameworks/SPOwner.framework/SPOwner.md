## SPOwner

> `/System/Library/PrivateFrameworks/SPOwner.framework/SPOwner`

```diff

 449.62.9.13.11
-  __TEXT.__text: 0x79efc
-  __TEXT.__objc_methlist: 0xbd04
+  __TEXT.__text: 0x7aba0
+  __TEXT.__objc_methlist: 0xbf8c
   __TEXT.__const: 0x618
-  __TEXT.__gcc_except_tab: 0x15a0
-  __TEXT.__cstring: 0x6c89
+  __TEXT.__gcc_except_tab: 0x15b4
+  __TEXT.__cstring: 0x6d59
   __TEXT.__oslogstring: 0x7ef8
   __TEXT.__dlopen_cstrs: 0x5a
   __TEXT.__constg_swiftt: 0x168

   __TEXT.__swift_as_entry: 0x1c
   __TEXT.__swift_as_ret: 0x18
   __TEXT.__swift_as_cont: 0x8
-  __TEXT.__unwind_info: 0x27c8
+  __TEXT.__unwind_info: 0x27f8
   __TEXT.__eh_frame: 0x330
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
   __DATA_CONST.__const: 0x8e0
-  __DATA_CONST.__objc_classlist: 0x458
+  __DATA_CONST.__objc_classlist: 0x468
   __DATA_CONST.__objc_protolist: 0x1c8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3e58
+  __DATA_CONST.__objc_selrefs: 0x3f20
   __DATA_CONST.__objc_protorefs: 0xc8
   __DATA_CONST.__objc_superrefs: 0x388
   __DATA_CONST.__objc_arraydata: 0x18
-  __DATA_CONST.__got: 0x608
-  __AUTH_CONST.__const: 0x2468
-  __AUTH_CONST.__cfstring: 0x6020
-  __AUTH_CONST.__objc_const: 0x145c8
+  __DATA_CONST.__got: 0x618
+  __AUTH_CONST.__const: 0x2498
+  __AUTH_CONST.__cfstring: 0x61a0
+  __AUTH_CONST.__objc_const: 0x14b18
   __AUTH_CONST.__objc_intobj: 0xa8
   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__auth_got: 0x698
-  __AUTH.__objc_data: 0xe8
-  __DATA.__objc_ivar: 0xf34
+  __AUTH.__objc_data: 0x188
+  __DATA.__objc_ivar: 0xf80
   __DATA.__data: 0x15c8
   __DATA.__bss: 0x7f0
   __DATA.__common: 0x20

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  Functions: 4484
-  Symbols:   7384
-  CStrings:  1595
+  Functions: 4534
+  Symbols:   7478
+  CStrings:  1607
 
Symbols:
+ +[SPAccessoryHardwareFault supportsSecureCoding]
+ +[SPAccessoryHardwareFaultTemplate supportsSecureCoding]
+ -[SPAccessoryHardwareFault .cxx_destruct]
+ -[SPAccessoryHardwareFault copyWithZone:]
+ -[SPAccessoryHardwareFault encodeWithCoder:]
+ -[SPAccessoryHardwareFault faultIdentifier]
+ -[SPAccessoryHardwareFault faultType]
+ -[SPAccessoryHardwareFault initWithCoder:]
+ -[SPAccessoryHardwareFault isFatal]
+ -[SPAccessoryHardwareFault partName]
+ -[SPAccessoryHardwareFault setFaultIdentifier:]
+ -[SPAccessoryHardwareFault setFaultType:]
+ -[SPAccessoryHardwareFault setIsFatal:]
+ -[SPAccessoryHardwareFault setPartName:]
+ -[SPAccessoryHardwareFaultTemplate .cxx_destruct]
+ -[SPAccessoryHardwareFaultTemplate copyWithZone:]
+ -[SPAccessoryHardwareFaultTemplate detailedSubtitle]
+ -[SPAccessoryHardwareFaultTemplate encodeWithCoder:]
+ -[SPAccessoryHardwareFaultTemplate faults]
+ -[SPAccessoryHardwareFaultTemplate initWithCoder:]
+ -[SPAccessoryHardwareFaultTemplate setDetailedSubtitle:]
+ -[SPAccessoryHardwareFaultTemplate setFaults:]
+ -[SPAccessoryHardwareFaultTemplate setSubtitle:]
+ -[SPAccessoryHardwareFaultTemplate setTitle:]
+ -[SPAccessoryHardwareFaultTemplate subtitle]
+ -[SPAccessoryHardwareFaultTemplate title]
+ -[SPApplicationBeacon hardwareFaultDetailedSubtitle]
+ -[SPApplicationBeacon hardwareFaultState2]
+ -[SPApplicationBeacon hardwareFaultStatus]
+ -[SPApplicationBeacon hardwareFaultSubtitle]
+ -[SPApplicationBeacon hardwareFaultTitle]
+ -[SPApplicationBeacon setHardwareFaultDetailedSubtitle:]
+ -[SPApplicationBeacon setHardwareFaultState2:]
+ -[SPApplicationBeacon setHardwareFaultStatus:]
+ -[SPApplicationBeacon setHardwareFaultSubtitle:]
+ -[SPApplicationBeacon setHardwareFaultTitle:]
+ -[SPDiscoveredAccessoryProductInformation hardwareFaultTemplate]
+ -[SPDiscoveredAccessoryProductInformation setHardwareFaultTemplate:]
+ -[SPInternalSimpleBeacon hardwareFaultDetailedSubtitle]
+ -[SPInternalSimpleBeacon hardwareFaultState2]
+ -[SPInternalSimpleBeacon hardwareFaultStatus]
+ -[SPInternalSimpleBeacon hardwareFaultSubtitle]
+ -[SPInternalSimpleBeacon hardwareFaultTitle]
+ -[SPInternalSimpleBeacon setHardwareFaultDetailedSubtitle:]
+ -[SPInternalSimpleBeacon setHardwareFaultState2:]
+ -[SPInternalSimpleBeacon setHardwareFaultStatus:]
+ -[SPInternalSimpleBeacon setHardwareFaultSubtitle:]
+ -[SPInternalSimpleBeacon setHardwareFaultTitle:]
+ -[SPOwnerSession simulateHardwareFault:onBeacon:state2:completion:]
+ GCC_except_table121
+ GCC_except_table124
+ GCC_except_table140
+ GCC_except_table141
+ GCC_except_table171
+ GCC_except_table179
+ GCC_except_table183
+ GCC_except_table189
+ GCC_except_table190
+ GCC_except_table196
+ GCC_except_table199
+ GCC_except_table202
+ GCC_except_table205
+ GCC_except_table208
+ GCC_except_table213
+ GCC_except_table226
+ GCC_except_table231
+ GCC_except_table236
+ GCC_except_table241
+ GCC_except_table91
+ _OBJC_CLASS_$_SPAccessoryHardwareFault
+ _OBJC_CLASS_$_SPAccessoryHardwareFaultTemplate
+ _OBJC_IVAR_$_SPAccessoryHardwareFault._faultIdentifier
+ _OBJC_IVAR_$_SPAccessoryHardwareFault._faultType
+ _OBJC_IVAR_$_SPAccessoryHardwareFault._isFatal
+ _OBJC_IVAR_$_SPAccessoryHardwareFault._partName
+ _OBJC_IVAR_$_SPAccessoryHardwareFaultTemplate._detailedSubtitle
+ _OBJC_IVAR_$_SPAccessoryHardwareFaultTemplate._faults
+ _OBJC_IVAR_$_SPAccessoryHardwareFaultTemplate._subtitle
+ _OBJC_IVAR_$_SPAccessoryHardwareFaultTemplate._title
+ _OBJC_IVAR_$_SPApplicationBeacon._hardwareFaultDetailedSubtitle
+ _OBJC_IVAR_$_SPApplicationBeacon._hardwareFaultState2
+ _OBJC_IVAR_$_SPApplicationBeacon._hardwareFaultStatus
+ _OBJC_IVAR_$_SPApplicationBeacon._hardwareFaultSubtitle
+ _OBJC_IVAR_$_SPApplicationBeacon._hardwareFaultTitle
+ _OBJC_IVAR_$_SPDiscoveredAccessoryProductInformation._hardwareFaultTemplate
+ _OBJC_IVAR_$_SPInternalSimpleBeacon._hardwareFaultDetailedSubtitle
+ _OBJC_IVAR_$_SPInternalSimpleBeacon._hardwareFaultState2
+ _OBJC_IVAR_$_SPInternalSimpleBeacon._hardwareFaultStatus
+ _OBJC_IVAR_$_SPInternalSimpleBeacon._hardwareFaultSubtitle
+ _OBJC_IVAR_$_SPInternalSimpleBeacon._hardwareFaultTitle
+ _OBJC_METACLASS_$_SPAccessoryHardwareFault
+ _OBJC_METACLASS_$_SPAccessoryHardwareFaultTemplate
+ __OBJC_$_CLASS_METHODS_SPAccessoryHardwareFault
+ __OBJC_$_CLASS_METHODS_SPAccessoryHardwareFaultTemplate
+ __OBJC_$_CLASS_PROP_LIST_SPAccessoryHardwareFault
+ __OBJC_$_CLASS_PROP_LIST_SPAccessoryHardwareFaultTemplate
+ __OBJC_$_INSTANCE_METHODS_SPAccessoryHardwareFault
+ __OBJC_$_INSTANCE_METHODS_SPAccessoryHardwareFaultTemplate
+ __OBJC_$_INSTANCE_VARIABLES_SPAccessoryHardwareFault
+ __OBJC_$_INSTANCE_VARIABLES_SPAccessoryHardwareFaultTemplate
+ __OBJC_$_PROP_LIST_SPAccessoryHardwareFault
+ __OBJC_$_PROP_LIST_SPAccessoryHardwareFaultTemplate
+ __OBJC_CLASS_PROTOCOLS_$_SPAccessoryHardwareFault
+ __OBJC_CLASS_PROTOCOLS_$_SPAccessoryHardwareFaultTemplate
+ __OBJC_CLASS_RO_$_SPAccessoryHardwareFault
+ __OBJC_CLASS_RO_$_SPAccessoryHardwareFaultTemplate
+ __OBJC_METACLASS_RO_$_SPAccessoryHardwareFault
+ __OBJC_METACLASS_RO_$_SPAccessoryHardwareFaultTemplate
+ ___67-[SPOwnerSession simulateHardwareFault:onBeacon:state2:completion:]_block_invoke
+ ___block_descriptor_61_e8_32s40bs48w_e5_v8?0l
- GCC_except_table135
- GCC_except_table155
- GCC_except_table177
- GCC_except_table181
- GCC_except_table185
- GCC_except_table188
- GCC_except_table192
- GCC_except_table197
- GCC_except_table200
- GCC_except_table203
- GCC_except_table206
- GCC_except_table209
- GCC_except_table224
- GCC_except_table229
- GCC_except_table234
- GCC_except_table239
CStrings:
+ "+:"
+ "detailedSubtitle"
+ "faultIdentifier"
+ "faultType"
+ "faults"
+ "hardwareFaultDetailedSubtitle"
+ "hardwareFaultState2"
+ "hardwareFaultStatus"
+ "hardwareFaultSubtitle"
+ "hardwareFaultTemplate"
+ "hardwareFaultTitle"
+ "isFatal"
+ "subtitle"
- "+9"
```
