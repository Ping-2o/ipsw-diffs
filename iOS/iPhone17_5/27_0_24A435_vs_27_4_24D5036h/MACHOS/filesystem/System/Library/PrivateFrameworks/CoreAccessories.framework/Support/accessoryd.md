## accessoryd

> `/System/Library/PrivateFrameworks/CoreAccessories.framework/Support/accessoryd`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-1216.2.2.0.0
-  __TEXT.__text: 0x19fdb0
+1219.80.7.0.0
+  __TEXT.__text: 0x1a21f0
   __TEXT.__auth_stubs: 0x1890
-  __TEXT.__objc_stubs: 0x95c0
-  __TEXT.__objc_methlist: 0x6eac
-  __TEXT.__const: 0x2110
-  __TEXT.__gcc_except_tab: 0x2110
+  __TEXT.__objc_stubs: 0x9620
+  __TEXT.__objc_methlist: 0x6edc
+  __TEXT.__const: 0x2120
+  __TEXT.__gcc_except_tab: 0x20ec
   __TEXT.__objc_classname: 0xfd3
-  __TEXT.__objc_methname: 0xfed6
-  __TEXT.__objc_methtype: 0x324c
-  __TEXT.__cstring: 0xe5f5
-  __TEXT.__oslogstring: 0x390eb
+  __TEXT.__objc_methname: 0xff4a
+  __TEXT.__objc_methtype: 0x3259
+  __TEXT.__cstring: 0xe841
+  __TEXT.__oslogstring: 0x39786
   __TEXT.__ustring: 0x232
-  __TEXT.__unwind_info: 0x4830
-  __DATA_CONST.__const: 0xa2d8
-  __DATA_CONST.__cfstring: 0x73c0
+  __TEXT.__unwind_info: 0x48a0
+  __DATA_CONST.__const: 0xa4f0
+  __DATA_CONST.__cfstring: 0x74e0
   __DATA_CONST.__objc_classlist: 0x318
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x178

   __DATA_CONST.__objc_arrayobj: 0xd8
   __DATA_CONST.__objc_intobj: 0x108
   __DATA_CONST.__auth_got: 0xc58
-  __DATA_CONST.__got: 0xef8
+  __DATA_CONST.__got: 0xf20
   __DATA_CONST.__auth_ptr: 0x98
-  __DATA.__objc_const: 0xb080
-  __DATA.__objc_selrefs: 0x33c0
-  __DATA.__objc_ivar: 0x7a0
+  __DATA.__objc_const: 0xb0b0
+  __DATA.__objc_selrefs: 0x33d8
+  __DATA.__objc_ivar: 0x7a4
   __DATA.__objc_data: 0x1ef0
   __DATA.__data: 0x1940
-  __DATA.__bss: 0x1618
+  __DATA.__bss: 0x1648
   __DATA.__common: 0x28
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
   - /usr/lib/libsysdiagnose.dylib
-  UUID: B3F36577-C4A2-3960-85AB-9D801B3F2C73
-  Functions: 8706
-  Symbols:   10778
-  CStrings:  8722
+  UUID: DE3EA35E-D1E3-332F-B222-92127DE14CFB
+  Functions: 8748
+  Symbols:   10821
+  CStrings:  8765
 
Symbols:
+ -[ACCExternalAccessory EAPPIDVersionUID]
+ -[ACCTransportServer isConnectionEntitled:]
+ -[ACCTransportServer shouldAcceptConnection:]
+ -[NSXPCConnection(Entitlements) hasBooleanEntitlement:]
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(acc_internal_settings.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccm-decrypt-a743f6c270a661be261310702d8ada56.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccm-encrypt-57dded5dde4464e52b7380b304745703.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_add-06501c45a4a8ecc09bb3f7ffe3b0d8a4.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_add-54dbe889508d5a7726af39a60317abd0.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_cmp-6e87016f3e25b67a4b36ad0fe13641ba.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_mul-297a86c3e4167a9553ec991343b3bead.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_mul-2d27330c33ad933aa064006391fb407b.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_n-06e8135360b8e7165b6c107dfe745bfe.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_set-8d5406fab7d02bf558028c2a7d63e197.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_shift_right-912b07affd6acd8185a75e7d09e486a4.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_shift_right-e59557599180d99fbfb1d24a0ab0e2da.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_sub-8464328db5e5a6bdf4361bec51cbd51b.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_sub-d2a9eb5874abc7bcaf6754e0c0a900fc.o)
+ /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_sub1-338db95c3cbf4c864838e80f6ce4b892.o)
+ GCC_except_table27
+ _ACCBLEPairingConnectionCreateTimestampMsKey
+ _ACCBLEPairingEndpointCreateTimestampMsKey
+ _OBJC_IVAR_$_ACCExternalAccessory._EAPPIDVersionUID
+ ___54-[ACCAppLinksManager removeCarPlayAppLinksSubscriber:]_block_invoke
+ ____applyCarPlayPaired_block_invoke
+ ____applyCarPlayPaired_block_invoke_2
+ ____genericMFi_appLaunch_setDialogActive_block_invoke
+ ____genericMFi_appLaunch_setDialogActive_block_invoke_2
+ ____sendCarPlayAppLinksUpdate_block_invoke
+ ____sendCarPlayAppLinksUpdate_block_invoke_2
+ ___acc_internalSettings_isInternalBuild_block_invoke
+ ___block_descriptor_66_e8_32s40s48s56w_e5_v8?0lw56l8s32l8s40l8s48l8
+ ___iap2_deviceNotifications_wirelessCarPlayAvailabilityDidChangeHandler_block_invoke
+ ___iap2_deviceNotifications_wirelessCarPlayAvailabilityDidChangeHandler_block_invoke_2
+ ___iap2_endpoint_performPlatformQueryAsync_block_invoke
+ ___iap2_endpoint_performPlatformQueryAsync_block_invoke_2
+ ___iap2_endpoint_performPlatformQueryAsync_block_invoke_3
+ __acc_properties_isReadOnlyKey
+ __acc_properties_setValueIfWritable
+ __audioProductCerts_endpoint_copyBoolValue
+ __audioProductCerts_endpoint_copyValidCertificateInfoType
+ __createError
+ __createFeature.sInstanceID
+ __genericMFi_appLaunch_setDialogActive
+ _acc_connection2_getCreationTimestampMS
+ _acc_endpoint2_getCreationTimestampMS
+ _acc_internalSettings_boolForKey
+ _acc_internalSettings_isInternalBuild.isInternalBuild
+ _acc_internalSettings_isInternalBuild.onceToken
+ _iap2_endpoint_performPlatformQueryAsync
+ _kACCExternalAccessoryPPIDVersionUIDKey
+ _kCFACCInfo_PPIDVersionUID
+ _kCFACCProperties_Connection_CreateTimestampMs
+ _kCFACCProperties_Endpoint_CreateTimestampMs
+ _kCFACCUserDefaultsKey_AllowACCAuthProtocolOnAllTransport
+ _kCFACCUserDefaultsKey_AllowMFi4DevCertsOnProdDevice
+ _kCFACCUserDefaultsKey_DisableACCAuthProtocolOnInductive
+ _kCFACCUserDefaultsKey_EnableACCAuthProtocolOnNFC
+ _kCFErrorUnderlyingErrorKey
+ _objc_msgSend$EAPPIDVersionUID
+ _objc_msgSend$hasBooleanEntitlement:
+ _objc_msgSend$isConnectionEntitled:
+ acc_internal_settings.c
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccm-decrypt-019ae603d8dc1916f3f174dbee15c627.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccm-encrypt-9e7ae0279713610c45dd45353c559a7e.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_add-3ddfda8a63119859f5b14b3f1b605f6c.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_add-b63500f7e934b6af4db0708ea018a493.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_cmp-80c32cc5c01954b7c782c8d4a2058b8f.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_mul-19ad6d8be147053e768386ae23119c7a.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_mul-6ab91b4ee8a78c8edf57750bf9d931d4.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_n-85618de6e74bd8ca5a62508d02e09c6a.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_set-f463c0553cb4abcbc5e87cd3c4e2078d.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_shift_right-21bd53e832b4d5d2c14dc98f2899be5f.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_shift_right-f0c64433c05768d694ca1414363320cd.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_sub-8c74001941e320c1fd60df76badb29da.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_sub-a4e2ec8b55a562dca16e81f81fcd042e.o)
- /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Binaries/CoreAccessories/install/Symbols/BuiltProducts/libAccessoryCore.a(ccn_sub1-4fecf7636e482b76ad79003cfdd0d64e.o)
- _ACCUserDefaultsKey_AllowACCAuthProtocolOnAllTransport
- _ACCUserDefaultsKey_AllowMFi4DevCertsOnProdDevice
- _ACCUserDefaultsKey_DisableACCAuthProtocolOnInductive
- _ACCUserDefaultsKey_EnableACCAuthProtocolOnNFC
- ____genericMFi_appLaunch_RequestUserForAppLaunch_block_invoke_2
- ____genericMFi_appLaunch_RequestUserForAppLaunch_block_invoke_3
CStrings:
+ "%s: !sendOutgoingHandler"
+ "%s: %@ is not installed - no dialog to present"
+ "%s: %@, AuthResponse[0] is not a dictionary !!!"
+ "%s: %@, malformed AuthResponse type, refusing to complete auth!"
+ "%s: %@, no currentAuthChallenge to compare against!"
+ "%s: %@, requestAppLaunch: unknown launchMethod %d - treating as WithUserAlert"
+ "%s: AuthResponse Serial %@ is not a string, reject"
+ "%s: AuthResponse Type %@ is not in [0, %d), reject"
+ "%s: AuthResponse is not an array!"
+ "%s: AuthResponse[0] is not a dictionary!"
+ "%s: No connection for endpoint %@ - dialogActive not updated"
+ "%s: No dialog presented for %@ (appName %@) - clearing dialogActive"
+ "%s: authSession(%d), keepOpen %d, error %d"
+ "(user approved)"
+ "Adding accessory info: name %@, model %@, manufacturer %@, serial %@, firmware revision (active) %@, firmware revision (pending) %@, hardware revision %@, ppid %@, ppidVersionUID: %@, regionCode %@, hideFromUI: %s"
+ "B32@?0^v8^{iAP2Msg_t_st=*III**^?^vB^?}16^^{__CFError}24"
+ "EAPPIDVersionUID"
+ "IAPAppBTPairingConnectionCreateTimestampMs"
+ "IAPAppBTPairingEndpointCreateTimestampMs"
+ "Invalid message length."
+ "Message exceeds buffer size."
+ "PPIDVersionUID"
+ "PropertiesDidchange: %@, AuthSupported[%ld] is not a Type in [0, %d), ignore: %@"
+ "Rejecting XPC connection from pid %d! (Missing entitlement: '%@')! (API: ACCTransportClient / acc_transport_client)"
+ "T@\"NSString\",R,N,V_EAPPIDVersionUID"
+ "[#Accessory Properties] Ignoring removal of read-only property %@"
+ "[#Accessory Properties] Ignoring set of read-only property %@"
+ "_CFArrayApplierFunction_handleCertList: certificate Type %@ is not in [0, %d), not eligible for auth"
+ "_EAPPIDVersionUID"
+ "_genericMFi_appLaunch_setDialogActive"
+ "acc_internalSettings: internal-only setting %{public}@ active"
+ "authSetupStart: initMessage_RequestAuthSetup failed: %d"
+ "blePairing accessoryAttached: %@, blePairingUUID %@ accInfoDict=%@ supportedPairTypes=%@ createTimestampMS conn=%llu endpoint=%llu"
+ "com.apple.mfi4Auth.decrypt"
+ "com.apple.mfi4Auth.encrypt"
+ "com.apple.mfi4Auth.process"
+ "com.apple.mfi4Auth.protocol"
+ "com.apple.mfi4Auth.receive"
+ "com.apple.mfi4Auth.send"
+ "com.apple.private.accessories.transport-client"
+ "decryptIncomingData: decryptPayload rc=%d"
+ "decryptIncomingData: failed: %d"
+ "encryptOutgoingData: encryptPayload rc=%d"
+ "failed to handle refresh access state response"
+ "hasBooleanEntitlement:"
+ "isConnectionEntitled:"
+ "mfi4Auth_protocol_handle_AuthCert: Accessory did NOT provide PrivacyPrefix!"
+ "mfi4Auth_protocol_processIncomingMessage: error: %d"
+ "mfi4Auth_protocol_processIncomingMessageExtra: error: %d"
+ "processIncomingMessageExtra: non-Extra message id 0x%04x — falling through to relay"
+ "processIncomingMessageRelay: error: %d"
+ "processIncomingMessageRelay: non-relay message id 0x%04x — no relay action"
+ "processOutgoingSecureTunnelDataForClient: sendOutgoingData failed"
+ "receiveIncomingData: sendOutgoingData failed"
+ "v16@?0^{?=^{ACCEndpoint2_s}^{__CFString}^{__CFString}^{dispatch_queue_s}BB^{iAP2LinkRunLoop_st}{iAP2PacketSYNData_st=CCCCSSSCCS[5C][5C]C[5C][5{?=CCCB}]}iB^{iAP2Packet_st}^{iAP2MsgParser_st}{iAP2Msg_t_st=*III**^?^vB^?}*[29^v]^vB^vd}8"
+ "v24@?0^v8B16i20"
+ "v32@0:8^{?=^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFArray}^{__CFNumber}^{__CFNumber}^{__CFNumber}{_opaque_pthread_mutex_t=q[56c]}}16Q24"
- "%s: authSession(%d), keepOpen %d"
- "Adding accessory info: name %@, model %@, manufacturer %@, serial %@, firmware revision (active) %@, firmware revision (pending) %@, hardware revision %@, ppid %@, regionCode %@, hideFromUI: %s"
- "Data not passed in"
- "_setStateForSubFeature"
- "blePairing accessoryAttached: %@, blePairingUUID %@ accInfoDict=%@ supportedPairTypes=%@"
- "decryptIncomingData: failed"
- "encryptOutgoingData: encryptPayload: error: %d"
- "failed to handle auth failed"
- "mfi4Auth_protocol_processIncomingMessage: error"
- "mfi4Auth_protocol_processIncomingMessageExtra: error"
- "processIncomingMessageRelay: error"
- "v20@?0^v8B16"
- "v24@?0^v8^{iAP2Msg_t_st=*III**^?^vB^?}16"
- "v32@0:8^{?=^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFString}^{__CFArray}^{__CFNumber}^{__CFNumber}^{__CFNumber}{_opaque_pthread_mutex_t=q[56c]}}16Q24"
```
