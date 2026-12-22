## SPOwner

> `/System/Library/PrivateFrameworks/SPOwner.framework/SPOwner`

```diff

-449.30.6.14.26
-  __TEXT.__text: 0x77958
-  __TEXT.__objc_methlist: 0xbc0c
-  __TEXT.__const: 0x5b8
-  __TEXT.__gcc_except_tab: 0x15a0
-  __TEXT.__cstring: 0x6ac9
-  __TEXT.__oslogstring: 0x7fa8
+449.32.9.13.11
+  __TEXT.__text: 0x79b78
+  __TEXT.__objc_methlist: 0xbfdc
+  __TEXT.__const: 0x608
+  __TEXT.__gcc_except_tab: 0x15b4
+  __TEXT.__cstring: 0x6d79
+  __TEXT.__oslogstring: 0x81d8
   __TEXT.__dlopen_cstrs: 0x5a
-  __TEXT.__constg_swiftt: 0x148
-  __TEXT.__swift5_typeref: 0x133
-  __TEXT.__swift5_builtin: 0x28
+  __TEXT.__constg_swiftt: 0x168
+  __TEXT.__swift5_typeref: 0x139
+  __TEXT.__swift5_fieldmd: 0xfc
+  __TEXT.__swift5_builtin: 0x3c
   __TEXT.__swift5_reflstr: 0x85
   __TEXT.__swift5_assocty: 0x30
-  __TEXT.__swift5_proto: 0x40
-  __TEXT.__swift5_types: 0x1c
-  __TEXT.__swift5_fieldmd: 0xfc
   __TEXT.__swift5_capture: 0x60
+  __TEXT.__swift5_proto: 0x44
+  __TEXT.__swift5_types: 0x20
   __TEXT.__swift_as_entry: 0x1c
   __TEXT.__swift_as_ret: 0x18
   __TEXT.__swift_as_cont: 0x8
-  __TEXT.__unwind_info: 0x2760
+  __TEXT.__unwind_info: 0x27f0
   __TEXT.__eh_frame: 0x330
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2190
-  __DATA_CONST.__objc_classlist: 0x450
+  __DATA_CONST.__const: 0x2208
+  __DATA_CONST.__objc_classlist: 0x468
   __DATA_CONST.__objc_protolist: 0x1c8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3df8
+  __DATA_CONST.__objc_selrefs: 0x3f48
   __DATA_CONST.__objc_protorefs: 0xc8
-  __DATA_CONST.__objc_superrefs: 0x380
+  __DATA_CONST.__objc_superrefs: 0x388
   __DATA_CONST.__objc_arraydata: 0x18
-  __DATA_CONST.__got: 0x600
-  __AUTH_CONST.__const: 0xbd8
-  __AUTH_CONST.__cfstring: 0x5f00
-  __AUTH_CONST.__objc_const: 0x14370
+  __DATA_CONST.__got: 0x618
+  __AUTH_CONST.__const: 0xbf8
+  __AUTH_CONST.__cfstring: 0x61a0
+  __AUTH_CONST.__objc_const: 0x14b30
   __AUTH_CONST.__objc_intobj: 0xa8
   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__auth_got: 0x698
-  __AUTH.__objc_data: 0x98
-  __DATA.__objc_ivar: 0xf14
-  __DATA.__data: 0x15c0
-  __DATA.__bss: 0x800
+  __AUTH.__objc_data: 0x188
+  __DATA.__objc_ivar: 0xf80
+  __DATA.__data: 0x15c8
+  __DATA.__bss: 0x880
   __DATA.__common: 0x20
   __DATA_DIRTY.__objc_data: 0x2a98
   __DATA_DIRTY.__data: 0x1a8

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: A627B09A-CA8E-3FF4-823A-B361BD0B8A3E
-  Functions: 4411
-  Symbols:   7356
-  CStrings:  1577
+  UUID: 66AB45AE-36F8-3ECF-92F5-392972D41B00
+  Functions: 4504
+  Symbols:   7503
+  CStrings:  1618
 
Symbols:
+ +[SPAccessoryHardwareFault supportsSecureCoding]
+ +[SPAccessoryHardwareFaultTemplate supportsSecureCoding]
+ +[SPCommand disableBTCSReflectorWithBeaconUUID:]
+ +[SPCommand enableBTCSReflectorWithBeaconUUID:withOptions:]
+ +[SPFindingSessionEvent supportsSecureCoding]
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
+ -[SPBTFindingSession didUpdateAccessoryStateCallback]
+ -[SPBTFindingSession setDidUpdateAccessoryStateCallback:]
+ -[SPBTFindingSession startBTCSForBeacon:completion:]
+ -[SPBTFindingSession stopBTCSForBeacon:completion:]
+ -[SPBTFindingSession updateAccessoryEvent:]
+ -[SPBeaconManager submitDeviceEvent:source:timestamp:attachedTo:completion:]
+ -[SPCommand antennaSelectionOption]
+ -[SPCommand initWithBeaconUUID:type:expiration:duration:playSoundContext:playSoundOptions:handle:lostModeEmail:lostModeMessage:lostModePhoneNumber:obfuscatedIdentifier:identifier:enableLostMode:antennaSelectionOptions:lockModePasscode:emailUpdates:]
+ -[SPCommand setAntennaSelectionOption:]
+ -[SPDiscoveredAccessoryProductInformation hardwareFaultTemplate]
+ -[SPDiscoveredAccessoryProductInformation setHardwareFaultTemplate:]
+ -[SPFindingSessionEvent .cxx_destruct]
+ -[SPFindingSessionEvent beaconID]
+ -[SPFindingSessionEvent copyWithZone:]
+ -[SPFindingSessionEvent description]
+ -[SPFindingSessionEvent encodeWithCoder:]
+ -[SPFindingSessionEvent event]
+ -[SPFindingSessionEvent initWithBeaconID:event:peripheralID:motionState:]
+ -[SPFindingSessionEvent initWithCoder:]
+ -[SPFindingSessionEvent motionState]
+ -[SPFindingSessionEvent peripheralID]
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
+ -[SPOwnerSessionLocationFetch callbackQueue]
+ -[SPOwnerSessionLocationFetch queue]
+ GCC_except_table116
+ GCC_except_table148
+ GCC_except_table152
+ GCC_except_table158
+ GCC_except_table159
+ GCC_except_table165
+ GCC_except_table168
+ GCC_except_table171
+ GCC_except_table174
+ GCC_except_table177
+ GCC_except_table182
+ GCC_except_table195
+ GCC_except_table200
+ GCC_except_table205
+ GCC_except_table210
+ GCC_except_table75
+ GCC_except_table96
+ GCC_except_table99
+ _OBJC_CLASS_$_SPAccessoryHardwareFault
+ _OBJC_CLASS_$_SPAccessoryHardwareFaultTemplate
+ _OBJC_CLASS_$_SPFindingSessionEvent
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
+ _OBJC_IVAR_$_SPBTFindingSession._didUpdateAccessoryStateCallback
+ _OBJC_IVAR_$_SPCommand._antennaSelectionOption
+ _OBJC_IVAR_$_SPDiscoveredAccessoryProductInformation._hardwareFaultTemplate
+ _OBJC_IVAR_$_SPFindingSessionEvent._beaconID
+ _OBJC_IVAR_$_SPFindingSessionEvent._event
+ _OBJC_IVAR_$_SPFindingSessionEvent._motionState
+ _OBJC_IVAR_$_SPFindingSessionEvent._peripheralID
+ _OBJC_IVAR_$_SPInternalSimpleBeacon._hardwareFaultDetailedSubtitle
+ _OBJC_IVAR_$_SPInternalSimpleBeacon._hardwareFaultState2
+ _OBJC_IVAR_$_SPInternalSimpleBeacon._hardwareFaultStatus
+ _OBJC_IVAR_$_SPInternalSimpleBeacon._hardwareFaultSubtitle
+ _OBJC_IVAR_$_SPInternalSimpleBeacon._hardwareFaultTitle
+ _OBJC_IVAR_$_SPOwnerSessionLocationFetch._callbackQueue
+ _OBJC_IVAR_$_SPOwnerSessionLocationFetch._queue
+ _OBJC_METACLASS_$_SPAccessoryHardwareFault
+ _OBJC_METACLASS_$_SPAccessoryHardwareFaultTemplate
+ _OBJC_METACLASS_$_SPFindingSessionEvent
+ _OUTLINED_FUNCTION_4
+ _SPBeaconTaskNameBTChannelSounding
+ _SPBeaconTaskNameDisableBTCSReflector
+ _SPBeaconTaskNameEnableBTCSReflector
+ __OBJC_$_CLASS_METHODS_SPAccessoryHardwareFault
+ __OBJC_$_CLASS_METHODS_SPAccessoryHardwareFaultTemplate
+ __OBJC_$_CLASS_METHODS_SPFindingSessionEvent
+ __OBJC_$_CLASS_PROP_LIST_SPAccessoryHardwareFault
+ __OBJC_$_CLASS_PROP_LIST_SPAccessoryHardwareFaultTemplate
+ __OBJC_$_CLASS_PROP_LIST_SPFindingSessionEvent
+ __OBJC_$_INSTANCE_METHODS_SPAccessoryHardwareFault
+ __OBJC_$_INSTANCE_METHODS_SPAccessoryHardwareFaultTemplate
+ __OBJC_$_INSTANCE_METHODS_SPFindingSessionEvent
+ __OBJC_$_INSTANCE_VARIABLES_SPAccessoryHardwareFault
+ __OBJC_$_INSTANCE_VARIABLES_SPAccessoryHardwareFaultTemplate
+ __OBJC_$_INSTANCE_VARIABLES_SPFindingSessionEvent
+ __OBJC_$_PROP_LIST_SPAccessoryHardwareFault
+ __OBJC_$_PROP_LIST_SPAccessoryHardwareFaultTemplate
+ __OBJC_$_PROP_LIST_SPFindingSessionEvent
+ __OBJC_CLASS_PROTOCOLS_$_SPAccessoryHardwareFault
+ __OBJC_CLASS_PROTOCOLS_$_SPAccessoryHardwareFaultTemplate
+ __OBJC_CLASS_PROTOCOLS_$_SPFindingSessionEvent
+ __OBJC_CLASS_RO_$_SPAccessoryHardwareFault
+ __OBJC_CLASS_RO_$_SPAccessoryHardwareFaultTemplate
+ __OBJC_CLASS_RO_$_SPFindingSessionEvent
+ __OBJC_METACLASS_RO_$_SPAccessoryHardwareFault
+ __OBJC_METACLASS_RO_$_SPAccessoryHardwareFaultTemplate
+ __OBJC_METACLASS_RO_$_SPFindingSessionEvent
+ ___43-[SPBTFindingSession updateAccessoryEvent:]_block_invoke
+ ___51-[SPBTFindingSession stopBTCSForBeacon:completion:]_block_invoke
+ ___51-[SPBTFindingSession stopBTCSForBeacon:completion:]_block_invoke_2
+ ___51-[SPOwnerSessionLocationFetch invalidationHandler:]_block_invoke
+ ___52-[SPBTFindingSession startBTCSForBeacon:completion:]_block_invoke
+ ___52-[SPBTFindingSession startBTCSForBeacon:completion:]_block_invoke_2
+ ___61-[SPOwnerSessionLocationFetch locationForContext:completion:]_block_invoke_2
+ ___67-[SPOwnerSession simulateHardwareFault:onBeacon:state2:completion:]_block_invoke
+ ___72-[SPOwnerSessionLocationFetch unsubscribeLocationUpdatesWithCompletion:]_block_invoke
+ ___76-[SPBeaconManager submitDeviceEvent:source:timestamp:attachedTo:completion:]_block_invoke
+ ___78-[SPOwnerSessionLocationFetch subscribeAndFetchLocationForContext:completion:]_block_invoke_3
+ ___block_descriptor_61_e8_32s40bs48w_e5_v8?0lw48l8s32l8s40l8
+ ___block_descriptor_64_e8_32s40s48bs56w_e5_v8?0ls32l8s40l8s48l8w56l8
+ ___block_descriptor_76_e8_32s40s48s56s64bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8
+ ___swift_closure_destructor.8Tm
+ _symbolic _____ So25SPFindingSessionEventTypeV
- -[SPBeaconManager submitDeviceEvent:source:attachedTo:completion:]
- -[SPCommand initWithBeaconUUID:type:expiration:duration:playSoundContext:playSoundOptions:handle:lostModeEmail:lostModeMessage:lostModePhoneNumber:obfuscatedIdentifier:identifier:enableLostMode:lockModePasscode:emailUpdates:]
- GCC_except_table146
- GCC_except_table150
- GCC_except_table154
- GCC_except_table157
- GCC_except_table161
- GCC_except_table166
- GCC_except_table169
- GCC_except_table172
- GCC_except_table175
- GCC_except_table178
- GCC_except_table19
- GCC_except_table193
- GCC_except_table198
- GCC_except_table203
- GCC_except_table208
- GCC_except_table94
- ___66-[SPBeaconManager submitDeviceEvent:source:attachedTo:completion:]_block_invoke
- ___block_descriptor_68_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
- ___swift_closure_destructor.6Tm
CStrings:
+ "\t"
+ "\r"
+ "+:"
+ "-[SPBTCSFindingSession start]"
+ "-[SPBTCSFindingSession start] completion"
+ "-[SPBTCSFindingSession start] completion. Error %{public}@"
+ "-[SPBTCSFindingSession stop]"
+ "-[SPBTCSFindingSession stop] completion)"
+ "-[SPBTCSFindingSession stop] completion. Error %{public}@"
+ ".accessoryConnectedToCompanion"
+ ".accessoryInitiatedDisconnect"
+ ".motionStateUpdated"
+ ".peripheralConnected"
+ "<%@ %p: event: %d>"
+ "NVRAM data (length %lu) failed to deserialize as a property list: %@"
+ "NVRAM data deserialized to %@ instead of NSDictionary (data length %lu) - treating as absent"
+ "No NVRAM data present for fm-spkeys"
+ "SPBTCSFindingSession.start"
+ "SPBTCSFindingSession.stop"
+ "antennaSelectionOption"
+ "beaconID"
+ "com.apple.icloud.searchpartyd.SPOwnerSessionLocationFetch"
+ "com.apple.icloud.searchpartyd.SPOwnerSessionLocationFetch.callback"
+ "com.apple.icloud.spowner.task.btChannelSounding"
+ "com.apple.icloud.spowner.task.disableBTCSReflector"
+ "com.apple.icloud.spowner.task.enableBTCSReflector"
+ "detailedSubtitle"
+ "event"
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
+ "motionState"
+ "peripheralID"
+ "subtitle"
+ "updateAccessoryEvent() called from daemon"
- "+9"
```
