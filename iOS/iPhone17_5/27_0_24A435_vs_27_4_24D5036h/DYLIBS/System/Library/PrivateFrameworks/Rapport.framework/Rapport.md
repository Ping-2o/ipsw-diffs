## Rapport

> `/System/Library/PrivateFrameworks/Rapport.framework/Rapport`

```diff

-751.100.2.0.0
-  __TEXT.__text: 0xd9624
-  __TEXT.__objc_methlist: 0x9f48
-  __TEXT.__cstring: 0x144ac
-  __TEXT.__const: 0x3f68
-  __TEXT.__gcc_except_tab: 0x14c4
-  __TEXT.__oslogstring: 0x242d
-  __TEXT.__swift5_typeref: 0xbd5
-  __TEXT.__swift5_capture: 0x890
-  __TEXT.__swift5_fieldmd: 0xb28
-  __TEXT.__constg_swiftt: 0xd94
-  __TEXT.__swift5_reflstr: 0x91c
-  __TEXT.__swift5_proto: 0x144
-  __TEXT.__swift5_types: 0xb0
+751.400.1.0.0
+  __TEXT.__text: 0xe5bd0
+  __TEXT.__objc_methlist: 0xa290
+  __TEXT.__cstring: 0x1515c
+  __TEXT.__const: 0x4338
+  __TEXT.__gcc_except_tab: 0x1530
+  __TEXT.__oslogstring: 0x273d
+  __TEXT.__swift5_typeref: 0xce3
+  __TEXT.__swift5_capture: 0x978
+  __TEXT.__swift5_fieldmd: 0xc7c
+  __TEXT.__constg_swiftt: 0xec0
+  __TEXT.__swift5_reflstr: 0xa7c
+  __TEXT.__swift5_proto: 0x150
+  __TEXT.__swift5_types: 0xc0
   __TEXT.__swift_as_entry: 0x14
   __TEXT.__swift_as_ret: 0x10
   __TEXT.__swift_as_cont: 0x1c

   __TEXT.__swift5_builtin: 0x50
   __TEXT.__swift5_mpenum: 0x8
   __TEXT.__swift5_protos: 0x4
-  __TEXT.__unwind_info: 0x2ed0
-  __TEXT.__eh_frame: 0x960
+  __TEXT.__unwind_info: 0x3070
+  __TEXT.__eh_frame: 0x92c
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x27e8
-  __DATA_CONST.__objc_classlist: 0x2c8
+  __DATA_CONST.__const: 0x2950
+  __DATA_CONST.__objc_classlist: 0x2e0
   __DATA_CONST.__objc_catlist: 0x20
-  __DATA_CONST.__objc_protolist: 0x150
+  __DATA_CONST.__objc_protolist: 0x160
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x44e0
-  __DATA_CONST.__objc_protorefs: 0xe0
-  __DATA_CONST.__objc_superrefs: 0x1f0
+  __DATA_CONST.__objc_selrefs: 0x46b8
+  __DATA_CONST.__objc_protorefs: 0xf0
+  __DATA_CONST.__objc_superrefs: 0x1f8
   __DATA_CONST.__objc_arraydata: 0xb0
-  __DATA_CONST.__got: 0x4d0
-  __AUTH_CONST.__const: 0x2658
+  __DATA_CONST.__got: 0x4f0
+  __AUTH_CONST.__const: 0x2e20
   __AUTH_CONST.__cfstring: 0x60a0
-  __AUTH_CONST.__objc_const: 0x112f8
-  __AUTH_CONST.__objc_intobj: 0x240
+  __AUTH_CONST.__objc_const: 0x118f0
+  __AUTH_CONST.__objc_intobj: 0x270
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__objc_dictobj: 0x78
-  __AUTH_CONST.__auth_got: 0x1140
-  __AUTH.__objc_data: 0x1280
-  __AUTH.__data: 0x538
-  __DATA.__objc_ivar: 0x10f4
-  __DATA.__data: 0x20d8
-  __DATA.__bss: 0x2ea0
+  __AUTH_CONST.__auth_got: 0x1188
+  __AUTH.__objc_data: 0x50
+  __AUTH.__data: 0x170
+  __DATA.__objc_ivar: 0x1124
+  __DATA.__data: 0x6b8
+  __DATA.__bss: 0x3030
   __DATA.__common: 0x68
-  __DATA_DIRTY.__objc_data: 0x1318
-  __DATA_DIRTY.__data: 0x588
-  __DATA_DIRTY.__bss: 0xc8
+  __DATA_DIRTY.__objc_data: 0x2680
+  __DATA_DIRTY.__data: 0x2660
+  __DATA_DIRTY.__bss: 0xd8
   __DATA_DIRTY.__common: 0x28
   - /System/Library/Frameworks/CFNetwork.framework/CFNetwork
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 6A9F332C-4CF8-3C77-B672-BB79BDD92AFE
-  Functions: 5746
-  Symbols:   6761
-  CStrings:  3009
+  UUID: 4731941F-A30B-3CC7-A22A-ABEF5AB6DEDB
+  Functions: 5977
+  Symbols:   6916
+  CStrings:  3096
 
Symbols:
+ +[RPNWTXTUtils statusFlagsForEndpoint:]
+ +[RPNWTXTUtils statusFlagsForTXTRecord:]
+ +[RPNWTXTUtils updateStatusFlags:onEndpoint:operation:]
+ +[RPNWTXTUtils updateStatusFlags:onTXTRecord:operation:]
+ -[RPAccessPolicyClient .cxx_destruct]
+ -[RPAccessPolicyClient _activateWithPolicy:forService:completion:]
+ -[RPAccessPolicyClient _invalidate]
+ -[RPAccessPolicyClient _invalidated]
+ -[RPAccessPolicyClient _updateState:]
+ -[RPAccessPolicyClient _xpcActivate:completion:]
+ -[RPAccessPolicyClient _xpcInterrupted]
+ -[RPAccessPolicyClient _xpcInvalidated]
+ -[RPAccessPolicyClient _xpcSetup]
+ -[RPAccessPolicyClient accessPermittedHandler]
+ -[RPAccessPolicyClient accessPolicyUpdatedDevices:]
+ -[RPAccessPolicyClient accessRevokedHandler]
+ -[RPAccessPolicyClient activateWithPolicy:forService:completion:]
+ -[RPAccessPolicyClient devices]
+ -[RPAccessPolicyClient dispatchQueue]
+ -[RPAccessPolicyClient init]
+ -[RPAccessPolicyClient invalidate]
+ -[RPAccessPolicyClient invalidationHandler]
+ -[RPAccessPolicyClient policy]
+ -[RPAccessPolicyClient serviceName]
+ -[RPAccessPolicyClient setAccessPermittedHandler:]
+ -[RPAccessPolicyClient setAccessRevokedHandler:]
+ -[RPAccessPolicyClient setDevices:]
+ -[RPAccessPolicyClient setDispatchQueue:]
+ -[RPAccessPolicyClient setInvalidationHandler:]
+ -[RPAccessPolicyClient setState:]
+ -[RPAccessPolicyClient setXpcConnection:]
+ -[RPAccessPolicyClient state]
+ -[RPAccessPolicyClient xpcConnection]
+ -[RPClient endpointContextForService:trustCircles:completion:]
+ -[RPClient endpointContextForService:trustCircles:parameters:completion:]
+ -[RPClient updateEndpointAttributes:forService:usingContext:completion:]
+ -[RPCompanionLinkDevice updateMultiUserDeviceWithPeer:]
+ -[RPConnection _identityDaemonGetPairingIdentityFromHomeWithAccessory:completion:]
+ -[RPConnection _identityProofsVerifyHomeKitSignature:identifier:peerAltDSID:]
+ -[RPConnection _identityProofsVerifyHomeKitSignatureOwnerOnly:peerAltDSID:]
+ -[RPConnection _multiUserDeviceWithIdentifier:]
+ -[RPConnection _requestIDIsHighVolume:messageIsChatty:]
+ -[RPConnection _reverifyCachedHomeKitProofWithPeerAltDSID:]
+ -[RPConnection _reverifyCachedHomeKitProof]
+ -[RPConnection _statusFlagsSameHomeAuthenticatedMask]
+ -[RPConnection localAccountAltDSIDUpdated]
+ -[RPConnection multiUserDevices]
+ -[RPConnection setMultiUserDevices:]
+ -[RPConnection verifyIdentityProof:statedAccountAltDSID:]
+ -[RPConnection verifyMUHomeKitIdentityProof:identifier:accountAltDSID:completion:]
+ -[RPSession sessionStartFailed]
+ -[RPSession setSessionStartFailed:]
+ -[RPSiriSession _triggerInfoRequest]
+ -[RPSiriSession setTriggerDurationMs:]
+ -[RPSiriSession setTriggeredPhrase:]
+ -[RPSiriSession setTwoShotFeedbackDelaySec:]
+ -[RPSiriSession triggerDurationMs]
+ -[RPSiriSession triggeredPhrase]
+ -[RPSiriSession twoShotFeedbackDelaySec]
+ GCC_except_table10
+ GCC_except_table277
+ GCC_except_table290
+ GCC_except_table74
+ GCC_except_table76
+ GCC_except_table95
+ _OBJC_CLASS_$_NSScanner
+ _OBJC_CLASS_$_RPAccessPolicyClient
+ _OBJC_CLASS_$_RPNWTXTUtils
+ _OBJC_CLASS_$__TtCs12_SwiftObject
+ _OBJC_IVAR_$_RPAccessPolicyClient._accessPermittedHandler
+ _OBJC_IVAR_$_RPAccessPolicyClient._accessRevokedHandler
+ _OBJC_IVAR_$_RPAccessPolicyClient._devices
+ _OBJC_IVAR_$_RPAccessPolicyClient._dispatchQueue
+ _OBJC_IVAR_$_RPAccessPolicyClient._invalidationHandler
+ _OBJC_IVAR_$_RPAccessPolicyClient._policy
+ _OBJC_IVAR_$_RPAccessPolicyClient._serviceName
+ _OBJC_IVAR_$_RPAccessPolicyClient._state
+ _OBJC_IVAR_$_RPAccessPolicyClient._xpcConnection
+ _OBJC_IVAR_$_RPConnection._multiUserDevices
+ _OBJC_IVAR_$_RPSession._sessionStartFailed
+ _OBJC_IVAR_$_RPSiriSession._triggerDurationMs
+ _OBJC_IVAR_$_RPSiriSession._triggeredPhrase
+ _OBJC_IVAR_$_RPSiriSession._twoShotFeedbackDelaySec
+ _OBJC_METACLASS_$_RPAccessPolicyClient
+ _OBJC_METACLASS_$_RPNWTXTUtils
+ _RPOptionMultiUserDeviceID
+ __DATA__TtC7Rapport18RPPairingPAKEStore
+ __IVARS__TtC7Rapport18RPPairingPAKEStore
+ __METACLASS_DATA__TtC7Rapport18RPPairingPAKEStore
+ __OBJC_$_CLASS_METHODS_RPNWTXTUtils
+ __OBJC_$_INSTANCE_METHODS_RPAccessPolicyClient
+ __OBJC_$_INSTANCE_VARIABLES_RPAccessPolicyClient
+ __OBJC_$_PROP_LIST_RPAccessPolicyClient
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_RPAccessPolicyXPCClientInterface
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_RPAccessPolicyXPCServerInterface
+ __OBJC_$_PROTOCOL_METHOD_TYPES_RPAccessPolicyXPCClientInterface
+ __OBJC_$_PROTOCOL_METHOD_TYPES_RPAccessPolicyXPCServerInterface
+ __OBJC_CLASS_PROTOCOLS_$_RPAccessPolicyClient
+ __OBJC_CLASS_RO_$_RPAccessPolicyClient
+ __OBJC_CLASS_RO_$_RPNWTXTUtils
+ __OBJC_LABEL_PROTOCOL_$_RPAccessPolicyXPCClientInterface
+ __OBJC_LABEL_PROTOCOL_$_RPAccessPolicyXPCServerInterface
+ __OBJC_METACLASS_RO_$_RPAccessPolicyClient
+ __OBJC_METACLASS_RO_$_RPNWTXTUtils
+ __OBJC_PROTOCOL_$_RPAccessPolicyXPCClientInterface
+ __OBJC_PROTOCOL_$_RPAccessPolicyXPCServerInterface
+ __OBJC_PROTOCOL_REFERENCE_$_RPAccessPolicyXPCClientInterface
+ __OBJC_PROTOCOL_REFERENCE_$_RPAccessPolicyXPCServerInterface
+ ___33-[RPAccessPolicyClient _xpcSetup]_block_invoke
+ ___33-[RPAccessPolicyClient _xpcSetup]_block_invoke_2
+ ___34-[RPAccessPolicyClient invalidate]_block_invoke
+ ___40+[RPNWTXTUtils statusFlagsForTXTRecord:]_block_invoke
+ ___48-[RPAccessPolicyClient _xpcActivate:completion:]_block_invoke
+ ___48-[RPAccessPolicyClient _xpcActivate:completion:]_block_invoke_2
+ ___62-[RPClient endpointContextForService:trustCircles:completion:]_block_invoke
+ ___62-[RPClient endpointContextForService:trustCircles:completion:]_block_invoke_2
+ ___65-[RPAccessPolicyClient activateWithPolicy:forService:completion:]_block_invoke
+ ___72-[RPClient updateEndpointAttributes:forService:usingContext:completion:]_block_invoke
+ ___72-[RPClient updateEndpointAttributes:forService:usingContext:completion:]_block_invoke_2
+ ___72-[RPClient updateEndpointAttributes:forService:usingContext:completion:]_block_invoke_3
+ ___73-[RPClient endpointContextForService:trustCircles:parameters:completion:]_block_invoke
+ ___73-[RPClient endpointContextForService:trustCircles:parameters:completion:]_block_invoke_2
+ ___75-[RPConnection _identityProofsVerifyHomeKitSignatureOwnerOnly:peerAltDSID:]_block_invoke
+ ___77-[RPConnection _identityProofsVerifyHomeKitSignature:identifier:peerAltDSID:]_block_invoke
+ ___82-[RPConnection verifyMUHomeKitIdentityProof:identifier:accountAltDSID:completion:]_block_invoke
+ ___82-[RPConnection verifyMUHomeKitIdentityProof:identifier:accountAltDSID:completion:]_block_invoke_2
+ ___block_descriptor_40_e8_32r_e19_B36?0r*8i16r*20Q28lr32l8
+ ___block_descriptor_48_e8_32s40s_e23_v20?0B8"RPIdentity"12ls32l8s40l8
+ ___block_descriptor_49_e8_32s40bs_e27_v24?0"NSSet"8"NSError"16ls32l8s40l8
+ ___block_descriptor_56_e8_32s40s48bs_e45_v24?0"NSObject<OS_xpc_object>"8"NSError"16ls48l8s32l8s40l8
+ ___block_descriptor_60_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
+ ___block_descriptor_65_e8_32s40s48bs56r_e25_v20?0B8"CUPairedPeer"12ls32l8s40l8r56l8s48l8
+ ___block_descriptor_72_e8_32s40s48s56bs_e5_v8?0ls32l8s56l8s40l8s48l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72bs80r_e23_v20?0B8"RPIdentity"12ls32l8s40l8s48l8s56l8s64l8r80l8s72l8
+ ___swift_closure_destructor.115Tm
+ ___swift_closure_destructor.144Tm
+ ___swift_closure_destructor.156Tm
+ ___swift_closure_destructor.188Tm
+ ___swift_closure_destructor.255Tm
+ ___swift_memcpy24_8
+ __sepBackedIdentityEnabled.enabled
+ __xpc_type_dictionary
+ _associated conformance 7Rapport8AuthTierOSHAASQ
+ _associated conformance 7Rapport8AuthTierOSLAASQ
+ _gLogCategory_RPAccessPolicyClient
+ _nw_endpoint_copy_dictionary
+ _nw_endpoint_copy_txt_record
+ _nw_endpoint_create_from_dictionary
+ _nw_endpoint_set_txt_record
+ _nw_parameters_copy_dictionary
+ _nw_txt_record_access_key
+ _nw_txt_record_create_dictionary
+ _nw_txt_record_set_key
+ _swift_deletedMethodError
+ _swift_retain_x28
+ _symbolic SDySS_____G 7Rapport18RPPairingPAKEStoreC5Entry33_4096031F76CFA760152ED9A42AB523CELLV
+ _symbolic SS______t 7Rapport18RPPairingPAKEStoreC5Entry33_4096031F76CFA760152ED9A42AB523CELLV
+ _symbolic Say_____GIeghg_ 7Rapport16RPPairingPINInfoC
+ _symbolic So10RPIdentityC
+ _symbolic So10RPIdentityCSgIeghg_
+ _symbolic So16CUPairingSessionCSgXw
+ _symbolic So16CUPairingSessionCSgXwz_Xx
+ _symbolic _____ 7Rapport18RPPairingPAKEStoreC
+ _symbolic _____ 7Rapport18RPPairingPAKEStoreC5Entry33_4096031F76CFA760152ED9A42AB523CELLV
+ _symbolic _____ 7Rapport18RPPairingPAKEStoreC5State33_4096031F76CFA760152ED9A42AB523CELLV
+ _symbolic _____ 7Rapport8AuthTierO
+ _symbolic _____SgXw 7Rapport18RPPairingPAKEStoreC
+ _symbolic _____ySS_____G s18_DictionaryStorageC 7Rapport18RPPairingPAKEStoreC5Entry33_4096031F76CFA760152ED9A42AB523CELLV
+ _symbolic _____y_____G 7Rapport12RPThreadSafeC AA18RPPairingPAKEStoreC5State33_4096031F76CFA760152ED9A42AB523CELLV
+ _symbolic _____yc 10Foundation4DateV
+ _symbolic _____yySay_____GYbcSgG 7Rapport12RPThreadSafeC AA16RPPairingPINInfoC
+ _symbolic ySd_yyYbctYbc
+ _symbolic yySo10RPIdentityCSgYbccSg
+ _type_layout_string 7Rapport18RPPairingPAKEStoreC5State33_4096031F76CFA760152ED9A42AB523CELLV
- -[RPConnection _requestIDLogLevel:chatty:]
- -[RPConnection identifierOverride]
- -[RPConnection setIdentifierOverride:]
- GCC_except_table278
- GCC_except_table39
- GCC_except_table68
- GCC_except_table70
- GCC_except_table91
- _OBJC_IVAR_$_RPConnection._identifierOverride
- _OBJC_IVAR_$_RPConnection._identityVerified
- ___65-[RPConnection _identityProofsVerifyHomeKitSignature:identifier:]_block_invoke
- ___65-[RPConnection _identityProofsVerifyHomeKitSignature:identifier:]_block_invoke_2
- ___block_descriptor_40_e8_32s_e23_v20?0B8"RPIdentity"12ls32l8
- ___swift_closure_destructor.113Tm
- ___swift_closure_destructor.143Tm
- ___swift_closure_destructor.175Tm
- ___swift_closure_destructor.242Tm
- ___swift_closure_destructor.250Tm
- _swift_dynamicCastClass
- _symbolic Say_____GIego_ 7Rapport23SPAKE2PlusConfigurationV
CStrings:
+ "### Failed to obtain local account for multi-user HK verify\n"
+ "### Specifying the trust flags using RPOptionStatusFlags for registering message '%@' is required."
+ "-[RPAccessPolicyClient _activateWithPolicy:forService:completion:]"
+ "-[RPAccessPolicyClient _invalidate]"
+ "-[RPAccessPolicyClient _invalidated]"
+ "-[RPAccessPolicyClient _updateState:]"
+ "-[RPAccessPolicyClient _xpcActivate:completion:]"
+ "-[RPAccessPolicyClient _xpcActivate:completion:]_block_invoke"
+ "-[RPAccessPolicyClient _xpcActivate:completion:]_block_invoke_2"
+ "-[RPAccessPolicyClient _xpcInterrupted]"
+ "-[RPAccessPolicyClient _xpcInvalidated]"
+ "-[RPAccessPolicyClient _xpcSetup]"
+ "-[RPAccessPolicyClient accessPolicyUpdatedDevices:]"
+ "-[RPAccessPolicyClient setDevices:]"
+ "-[RPClient endpointContextForService:trustCircles:completion:]"
+ "-[RPClient endpointContextForService:trustCircles:parameters:completion:]"
+ "-[RPClient endpointContextForService:trustCircles:parameters:completion:]_block_invoke"
+ "-[RPClient updateEndpointAttributes:forService:usingContext:completion:]"
+ "-[RPClient updateEndpointAttributes:forService:usingContext:completion:]_block_invoke"
+ "-[RPClient updateEndpointAttributes:forService:usingContext:completion:]_block_invoke_3"
+ "-[RPConnection _identityProofsVerifyHomeKitSignatureOwnerOnly:peerAltDSID:]_block_invoke"
+ "-[RPConnection verifyMUHomeKitIdentityProof:identifier:accountAltDSID:completion:]"
+ "Access permitted for %@ for %@"
+ "Access permitted for %~@ for %@"
+ "Access revoked for %@ for %@"
+ "Access revoked for %~@ for %@"
+ "Activating with policy %u for %@"
+ "Activation complete for %@ (%lu existing devices)"
+ "Activation failed for %@: %{error}"
+ "B36@?0r*8i16r*20Q28"
+ "Capture"
+ "Cockpit"
+ "Devices changed (%lu -> %lu) for %@: %lu added, %lu removed, %lu unchanged"
+ "Error updating state to %u: %{error}"
+ "Failed to decode endpoint"
+ "Failed to encode endpoint"
+ "Failed to encode parameters"
+ "Failed to encode parameters %@ for %@: %{error}"
+ "Failed to resolve client HomeKit pairing identity for %s: %@"
+ "Failed to update attributes of endpoint %@ for %@: %{error}"
+ "FindMyProxyOptedIn"
+ "HK Identity Update: PHKUI %{mask}@ -> %{mask}@\n"
+ "HK Identity Update: PHKUI unchanged\n"
+ "Identity daemon not available"
+ "IdentityProofsVerify HKO: not adding Owner, AltDSID mismatch or missing (local %{mask}@, peer %{mask}@)\n"
+ "Ignoring device update (%lu devices) for %@ from daemon in state %u"
+ "Invalid policy %u"
+ "Invalid service name '%@'"
+ "Invalid state transition %u -> %u"
+ "Invalidating"
+ "MusicHandoffScan"
+ "No change in devices: "
+ "No context provided"
+ "No endpoint provided"
+ "Owner pairing AltDSIDs match, adding Owner"
+ "PairVerify activate client"
+ "PairVerify activate client: session no longer current, ignoring"
+ "PairVerify client identity resolution result nil, will use default"
+ "PairVerify client identity resolution: session no longer current, ignoring"
+ "PairVerify client ignoring resolved identity %@, handler already set"
+ "PairVerify client will use resolved identity %@"
+ "PairVerify prepare client: AT %{public}s, CF %{public}s, FL %{public}s, PWT %{public}s"
+ "PairVerify will resolve client identity before activation"
+ "Peer OS version changed: %s -> %s"
+ "ProximityServiceThirdPartyHomeSetup"
+ "RPAccessPolicyClient"
+ "Reactivation complete for %@ (%lu existing devices)"
+ "Reactivation failed for %@: %{error}"
+ "Received device update (%lu devices) for %@ from daemon"
+ "Requesting endpoint context for %@ with %#ll{flags}\n"
+ "Requesting endpoint context for %@ with %@ and %#ll{flags}\n"
+ "Resolving client HomeKit pairing identity for %s"
+ "SEPBackedIdentity"
+ "Send AltDSID update: %{public}s"
+ "SpeakerGroupSetup"
+ "SpeakerGroupSetupDemoApp"
+ "Starting in invalid state %u"
+ "StatusFlags"
+ "Successfully resolved client HomeKit pairing identity for %s to %@"
+ "Successfully updated attributes of endpoint %@ for %@: %@"
+ "Unable to activate for %@ with XPC error %{error}"
+ "Unable to activate for %@: %{error}"
+ "Unable to activate: %{error}"
+ "Unable to reactivate for %@ with XPC error %{error}"
+ "Unable to reactivate for %@: %{error}"
+ "Unable to resolve client HomeKit pairing identity for %s"
+ "Unable to setup XPC in state %u"
+ "Unexpected state %u"
+ "Updating endpoint %@ for %@ with context (%lu bytes)\n"
+ "Updating state: %u -> %u"
+ "XPC connection interrupted"
+ "_accAltDSID"
+ "_vtDurMs"
+ "_vtPhrase"
+ "_vtTwoShotSec"
+ "com.apple.health.RemoteHeartRateStreamService"
+ "com.apple.rapport.AccessPolicy"
+ "iCrowd"
+ "missingFlag.MultiUser"
+ "multiUserDevID"
+ "tutool"
+ "v24@?0@\"NSObject<OS_xpc_object>\"8@\"NSError\"16"
+ "v24@?0@\"NSSet\"8@\"NSError\"16"
- "### Specifying the trust flags using RPOptionStatusFlags for registering message '%@' is required. Please file a radar in 'Rapport | All' to get more information."
- "FaceTimeAgent"
- "GeneralKnowledgeAgent"
- "HomeKitAgent"
- "HomepodSystemAgent"
- "IMSHPApp"
- "IMSTVApp"
- "MediaAgent"
- "PairVerify start client: AT %{public}s, CF %{public}s, FL %{public}s, PWT %{public}s"
- "PhotosAgent"
- "ScreenSaverAgent"
- "SearchAgent"
- "SystemAgent"
- "idacd"
- "idactool"
- "imsutil"
```
