## NetworkRelay

> `/System/Library/PrivateFrameworks/NetworkRelay.framework/NetworkRelay`

```diff

-914.0.34.0.4
-  __TEXT.__text: 0x7b6f4
-  __TEXT.__objc_methlist: 0x1fc4
+914.80.5.0.0
+  __TEXT.__text: 0x7e51c
+  __TEXT.__objc_methlist: 0x21ac
   __TEXT.__const: 0x240
-  __TEXT.__gcc_except_tab: 0xb60
-  __TEXT.__cstring: 0x104d4
+  __TEXT.__gcc_except_tab: 0xbb0
+  __TEXT.__cstring: 0x10b8e
   __TEXT.__oslogstring: 0x13a9
-  __TEXT.__unwind_info: 0xa10
+  __TEXT.__unwind_info: 0xa88
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xd70
-  __DATA_CONST.__objc_classlist: 0x130
+  __DATA_CONST.__const: 0xdd0
+  __DATA_CONST.__objc_classlist: 0x138
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x10e0
-  __DATA_CONST.__objc_superrefs: 0x130
+  __DATA_CONST.__objc_selrefs: 0x11e0
+  __DATA_CONST.__objc_superrefs: 0x138
   __DATA_CONST.__objc_arraydata: 0x1f8
-  __DATA_CONST.__got: 0x280
-  __AUTH_CONST.__const: 0x630
-  __AUTH_CONST.__cfstring: 0x51e0
-  __AUTH_CONST.__objc_const: 0x5200
+  __DATA_CONST.__got: 0x288
+  __AUTH_CONST.__const: 0x670
+  __AUTH_CONST.__cfstring: 0x5400
+  __AUTH_CONST.__objc_const: 0x55c8
   __AUTH_CONST.__objc_intobj: 0x2d0
   __AUTH_CONST.__objc_arrayobj: 0x120
   __AUTH_CONST.__objc_dictobj: 0x50
-  __AUTH_CONST.__auth_got: 0x7a0
-  __DATA.__objc_ivar: 0x560
-  __DATA.__data: 0x1f8
+  __AUTH_CONST.__auth_got: 0x7b8
+  __AUTH.__objc_data: 0x50
+  __DATA.__objc_ivar: 0x5a0
+  __DATA.__data: 0x18
   __DATA.__crash_info: 0x148
   __DATA.__bss: 0x270
   __DATA_DIRTY.__objc_data: 0xbe0
-  __DATA_DIRTY.__data: 0x20
-  __DATA_DIRTY.__bss: 0xf0
+  __DATA_DIRTY.__data: 0x200
+  __DATA_DIRTY.__bss: 0x110
   __DATA_DIRTY.__common: 0x2
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /System/Library/PrivateFrameworks/CoreWiFi.framework/CoreWiFi
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: F98C9048-8A32-3F02-9118-ED16A2C04D4A
-  Functions: 1064
-  Symbols:   2287
-  CStrings:  1997
+  UUID: 60AB117E-04F2-3031-95C8-E842C1227F26
+  Functions: 1115
+  Symbols:   2376
+  CStrings:  2038
 
Symbols:
+ +[NRMeshTerminusLinkInfo supportsSecureCoding]
+ -[NRDeviceMeshParticipantInfo activeMeshLinks]
+ -[NRDeviceMeshParticipantInfo buildVersion]
+ -[NRDeviceMeshParticipantInfo productType]
+ -[NRDeviceMeshParticipantInfo respondedWithinTimeout]
+ -[NRDeviceMeshParticipantInfo roomName]
+ -[NRDeviceMeshParticipantInfo setActiveMeshLinks:]
+ -[NRDeviceMeshParticipantInfo setBuildVersion:]
+ -[NRDeviceMeshParticipantInfo setProductType:]
+ -[NRDeviceMeshParticipantInfo setRespondedWithinTimeout:]
+ -[NRDeviceMeshParticipantInfo setRoomName:]
+ -[NRDeviceOperationalProperties setUsesPSKForMASQUE:]
+ -[NRDeviceOperationalProperties usesPSKForMASQUE]
+ -[NRDevicePairingManager checkAdditionalData:]
+ -[NRDevicePairingManager startPairingDevice:additionalData:withCompletion:resultBlock:]
+ -[NRDevicePairingManager updateAdditionalData:withCompletion:]
+ -[NRDevicePairingManagerMux startPairingForPairingManager:pairingTarget:additionalData:withCompletion:]
+ -[NRDevicePairingManagerMux updateAdditionalDataForPairingManager:additionalData:withCompletion:]
+ -[NRDevicePreferences reportBTLinkUpgradeSymptomLocked:]
+ -[NRMeshMonitor initiateQueryForDirectLinks]
+ -[NRMeshTerminusLinkInfo .cxx_destruct]
+ -[NRMeshTerminusLinkInfo copyWithZone:]
+ -[NRMeshTerminusLinkInfo description]
+ -[NRMeshTerminusLinkInfo encodeWithCoder:]
+ -[NRMeshTerminusLinkInfo initWithCoder:]
+ -[NRMeshTerminusLinkInfo isLinkWithDistributee]
+ -[NRMeshTerminusLinkInfo isLinkWithPrimaryAssistDevice]
+ -[NRMeshTerminusLinkInfo linkSubtype]
+ -[NRMeshTerminusLinkInfo linkType]
+ -[NRMeshTerminusLinkInfo peerApplicationIdentifier]
+ -[NRMeshTerminusLinkInfo peerDeviceIdentifier]
+ -[NRMeshTerminusLinkInfo peerName]
+ -[NRMeshTerminusLinkInfo setIsLinkWithDistributee:]
+ -[NRMeshTerminusLinkInfo setIsLinkWithPrimaryAssistDevice:]
+ -[NRMeshTerminusLinkInfo setLinkSubtype:]
+ -[NRMeshTerminusLinkInfo setLinkType:]
+ -[NRMeshTerminusLinkInfo setPeerApplicationIdentifier:]
+ -[NRMeshTerminusLinkInfo setPeerDeviceIdentifier:]
+ -[NRMeshTerminusLinkInfo setPeerName:]
+ -[NRMeshTerminusLinkInfo setWifiAwareRSSI:]
+ -[NRMeshTerminusLinkInfo wifiAwareRSSI]
+ -[NRPairedDevice additionalData]
+ -[NRPairedDevice setAdditionalData:]
+ GCC_except_table131
+ GCC_except_table141
+ GCC_except_table143
+ GCC_except_table280
+ GCC_except_table335
+ GCC_except_table360
+ GCC_except_table491
+ GCC_except_table502
+ GCC_except_table750
+ GCC_except_table755
+ GCC_except_table759
+ GCC_except_table764
+ GCC_except_table771
+ GCC_except_table789
+ GCC_except_table810
+ GCC_except_table813
+ GCC_except_table817
+ GCC_except_table822
+ GCC_except_table824
+ GCC_except_table826
+ GCC_except_table828
+ GCC_except_table830
+ GCC_except_table833
+ GCC_except_table835
+ GCC_except_table837
+ GCC_except_table895
+ GCC_except_table897
+ GCC_except_table912
+ _NRDevicePreferencesCopySharedSymptomReporter.onceToken
+ _NRDevicePreferencesCopySharedSymptomReporter.sharedSymptomReporter
+ _NRDevicePreferencesIsIDSD.isIDSD
+ _NRDevicePreferencesIsIDSD.onceToken
+ _OBJC_CLASS_$_NRMeshTerminusLinkInfo
+ _OBJC_IVAR_$_NRDeviceMeshParticipantInfo._activeMeshLinks
+ _OBJC_IVAR_$_NRDeviceMeshParticipantInfo._buildVersion
+ _OBJC_IVAR_$_NRDeviceMeshParticipantInfo._productType
+ _OBJC_IVAR_$_NRDeviceMeshParticipantInfo._respondedWithinTimeout
+ _OBJC_IVAR_$_NRDeviceMeshParticipantInfo._roomName
+ _OBJC_IVAR_$_NRDevicePreferences._hasReportedBTLinkUpgradeSymptom
+ _OBJC_IVAR_$_NRMeshPreferences._cancelled
+ _OBJC_IVAR_$_NRMeshTerminusLinkInfo._isLinkWithDistributee
+ _OBJC_IVAR_$_NRMeshTerminusLinkInfo._isLinkWithPrimaryAssistDevice
+ _OBJC_IVAR_$_NRMeshTerminusLinkInfo._linkSubtype
+ _OBJC_IVAR_$_NRMeshTerminusLinkInfo._linkType
+ _OBJC_IVAR_$_NRMeshTerminusLinkInfo._peerApplicationIdentifier
+ _OBJC_IVAR_$_NRMeshTerminusLinkInfo._peerDeviceIdentifier
+ _OBJC_IVAR_$_NRMeshTerminusLinkInfo._peerName
+ _OBJC_IVAR_$_NRMeshTerminusLinkInfo._wifiAwareRSSI
+ _OBJC_IVAR_$_NRPairedDevice._additionalData
+ _OBJC_METACLASS_$_NRMeshTerminusLinkInfo
+ __OBJC_$_CLASS_METHODS_NRMeshTerminusLinkInfo
+ __OBJC_$_CLASS_PROP_LIST_NRMeshTerminusLinkInfo
+ __OBJC_$_INSTANCE_METHODS_NRMeshTerminusLinkInfo
+ __OBJC_$_INSTANCE_VARIABLES_NRMeshTerminusLinkInfo
+ __OBJC_$_PROP_LIST_NRMeshTerminusLinkInfo
+ __OBJC_CLASS_PROTOCOLS_$_NRMeshTerminusLinkInfo
+ __OBJC_CLASS_RO_$_NRMeshTerminusLinkInfo
+ __OBJC_METACLASS_RO_$_NRMeshTerminusLinkInfo
+ ___103-[NRDevicePairingManagerMux startPairingForPairingManager:pairingTarget:additionalData:withCompletion:]_block_invoke
+ ___44-[NRMeshMonitor initiateQueryForDirectLinks]_block_invoke
+ ___62-[NRDevicePairingManager updateAdditionalData:withCompletion:]_block_invoke
+ ___62-[NRDevicePairingManager updateAdditionalData:withCompletion:]_block_invoke_2
+ ___62-[NRDevicePairingManager updateAdditionalData:withCompletion:]_block_invoke_3
+ ___87-[NRDevicePairingManager startPairingDevice:additionalData:withCompletion:resultBlock:]_block_invoke
+ ___87-[NRDevicePairingManager startPairingDevice:additionalData:withCompletion:resultBlock:]_block_invoke_2
+ ___87-[NRDevicePairingManager startPairingDevice:additionalData:withCompletion:resultBlock:]_block_invoke_3
+ ___97-[NRDevicePairingManagerMux updateAdditionalDataForPairingManager:additionalData:withCompletion:]_block_invoke
+ ___NRDevicePreferencesCopySharedSymptomReporter_block_invoke
+ ___NRDevicePreferencesIsIDSD_block_invoke
+ ___block_descriptor_40_e8_32s_e32_v24?0"NSError"8"NRMeshInfo"16ls32l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___nrXPCQueryActiveMeshLinks_block_invoke
+ _nrXPCEntitlementMeshMonitor_block_invoke_3.sNRXPCConnection
+ _nrXPCKeyAdditionalData
+ _nrXPCQueryActiveMeshLinks
+ _symptom_framework_init
+ _symptom_new
+ _symptom_send
- -[NRDevicePairingManagerMux startPairingForPairingManager:pairingTarget:withCompletion:]
- GCC_except_table125
- GCC_except_table138
- GCC_except_table140
- GCC_except_table277
- GCC_except_table332
- GCC_except_table357
- GCC_except_table456
- GCC_except_table467
- GCC_except_table703
- GCC_except_table711
- GCC_except_table716
- GCC_except_table720
- GCC_except_table724
- GCC_except_table730
- GCC_except_table734
- GCC_except_table738
- GCC_except_table765
- GCC_except_table768
- GCC_except_table772
- GCC_except_table779
- GCC_except_table783
- GCC_except_table788
- GCC_except_table790
- GCC_except_table846
- GCC_except_table848
- GCC_except_table863
- ___72-[NRDevicePairingManager startPairingDevice:withCompletion:resultBlock:]_block_invoke
- ___72-[NRDevicePairingManager startPairingDevice:withCompletion:resultBlock:]_block_invoke_2
- ___72-[NRDevicePairingManager startPairingDevice:withCompletion:resultBlock:]_block_invoke_3
- ___88-[NRDevicePairingManagerMux startPairingForPairingManager:pairingTarget:withCompletion:]_block_invoke
- _nrXPCEntitlementMeshMonitor_block_invoke_2.sNRXPCConnection
CStrings:
+ "%@: additionalData length %lu exceeds maximum of %lu bytes"
+ "%s%.30s:%-4d %@ cancelling connection because preferences were cancelled"
+ "%s%.30s:%-4d %@ failed to send BT-classic link upgrade %s symptom: %d"
+ "%s%.30s:%-4d %@ sent BT-classic link upgrade %s symptom"
+ "%s%.30s:%-4d Mesh delegate does not implement didCompleteQueryForDirectLinks:error:meshMonitor:"
+ "%s%.30s:%-4d Update additional data could not deliver message %@, error %@"
+ "%s%.30s:%-4d Update additional data received unexpected XPC object: %@"
+ "%s%.30s:%-4d Update additional data request with no XPC connection"
+ "-[NRDevicePairingManager startPairingDevice:additionalData:withCompletion:resultBlock:]"
+ "-[NRDevicePairingManager startPairingDevice:additionalData:withCompletion:resultBlock:]_block_invoke_2"
+ "-[NRDevicePairingManager updateAdditionalData:withCompletion:]"
+ "-[NRDevicePairingManagerMux startPairingForPairingManager:pairingTarget:additionalData:withCompletion:]"
+ "-[NRDevicePairingManagerMux startPairingForPairingManager:pairingTarget:additionalData:withCompletion:]_block_invoke"
+ "-[NRDevicePairingManagerMux updateAdditionalDataForPairingManager:additionalData:withCompletion:]"
+ "-[NRDevicePairingManagerMux updateAdditionalDataForPairingManager:additionalData:withCompletion:]_block_invoke"
+ "-[NRDevicePreferences reportBTLinkUpgradeSymptomLocked:]"
+ "-[NRMeshMonitor initiateQueryForDirectLinks]_block_invoke"
+ "-[NRMeshTerminusLinkInfo initWithCoder:]"
+ "AdditionalData"
+ "HomeAccessory"
+ "MeshMonitorQueryActiveLinks"
+ "Missing mesh info in XPC response"
+ "NRMeshParticipantInfo[appID=%@ primaryAssistCapable=%@ selectedAsPrimaryAssist=%@ currentRouteThroughPrimaryAssist=%@ responded=%@ product=%@ build=%@ room=%@ activeMeshLinks=%@]"
+ "NRMeshTerminusLinkInfo[peer=%@ name=%@ appID=%@ link=%@(%@) rssi=%@ withPA=%@ withDistributee=%@]"
+ "Update additional data received unexpected XPC object"
+ "Update additional data response missing or invalid result"
+ "activeMeshLinks"
+ "additionalData"
+ "buildVersion"
+ "identityservicesd"
+ "isLinkWithDistributee"
+ "isLinkWithPrimaryAssistDevice"
+ "linkSubtype"
+ "linkType"
+ "nrXPCQueryActiveMeshLinks"
+ "nrXPCQueryActiveMeshLinks_block_invoke"
+ "peerApplicationIdentifier"
+ "peerDeviceIdentifier"
+ "peerName"
+ "productType"
+ "released"
+ "requested"
+ "respondedWithinTimeout"
+ "roomName"
+ "symptom_new failed"
+ "v24@?0@\"NSError\"8@\"NRMeshInfo\"16"
+ "wifiAwareRSSI"
- "%s%.30s:%-4d %@ cancelling connection because multicastAddress list is empty"
- "-[NRDevicePairingManager startPairingDevice:withCompletion:resultBlock:]"
- "-[NRDevicePairingManager startPairingDevice:withCompletion:resultBlock:]_block_invoke_2"
- "-[NRDevicePairingManagerMux startPairingForPairingManager:pairingTarget:withCompletion:]"
- "-[NRDevicePairingManagerMux startPairingForPairingManager:pairingTarget:withCompletion:]_block_invoke"
- "NRMeshParticipantInfo[appID=%@ primaryAssistCapable=%@ selectedAsPrimaryAssist=%@ currentRouteThroughPrimaryAssist=%@]"
```
