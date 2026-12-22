## NPKCompanionAgent

> `/System/Library/PrivateFrameworks/NanoPassKit.framework/NPKCompanionAgent`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-1347.0.0.0.0
-  __TEXT.__text: 0x425b4
-  __TEXT.__auth_stubs: 0xd70
-  __TEXT.__objc_stubs: 0x7c60
-  __TEXT.__objc_methlist: 0x3580
+1355.2.7.0.0
+  __TEXT.__text: 0x444c8
+  __TEXT.__auth_stubs: 0xd90
+  __TEXT.__objc_stubs: 0x7f80
+  __TEXT.__objc_methlist: 0x3668
   __TEXT.__const: 0x128
-  __TEXT.__gcc_except_tab: 0x1054
-  __TEXT.__cstring: 0x28ba
-  __TEXT.__objc_methname: 0xc547
-  __TEXT.__oslogstring: 0x9c0c
+  __TEXT.__gcc_except_tab: 0x10b0
+  __TEXT.__cstring: 0x292c
+  __TEXT.__objc_methname: 0xca03
+  __TEXT.__oslogstring: 0xa1ce
   __TEXT.__objc_classname: 0x6c3
-  __TEXT.__objc_methtype: 0x3606
+  __TEXT.__objc_methtype: 0x36ad
   __TEXT.__dlopen_cstrs: 0x56
-  __TEXT.__unwind_info: 0xe78
-  __DATA_CONST.__const: 0x1f48
-  __DATA_CONST.__cfstring: 0x1200
+  __TEXT.__unwind_info: 0xed8
+  __DATA_CONST.__const: 0x1fc0
+  __DATA_CONST.__cfstring: 0x1220
   __DATA_CONST.__objc_classlist: 0x98
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x108
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_superrefs: 0x88
   __DATA_CONST.__objc_intobj: 0x30
-  __DATA_CONST.__objc_doubleobj: 0x10
-  __DATA_CONST.__auth_got: 0x6c8
-  __DATA_CONST.__got: 0x6e8
-  __DATA.__objc_const: 0x5c20
-  __DATA.__objc_selrefs: 0x28c8
-  __DATA.__objc_ivar: 0x1bc
+  __DATA_CONST.__auth_got: 0x6d8
+  __DATA_CONST.__got: 0x6f8
+  __DATA.__objc_const: 0x5cd0
+  __DATA.__objc_selrefs: 0x2990
+  __DATA.__objc_ivar: 0x1cc
   __DATA.__objc_data: 0x5f0
   __DATA.__data: 0xc68
   __DATA.__bss: 0x30

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: DC5485D7-7722-3579-9EE5-0E5235816F33
-  Functions: 1155
-  Symbols:   450
-  CStrings:  2746
+  UUID: 026C7CC0-DB16-3D24-A9AB-0FAC797C46AF
+  Functions: 1183
+  Symbols:   453
+  CStrings:  2796
 
Symbols:
+ _NPKPaymentWebServiceBackgroundContextPathForDevice
+ _NPKPeerPaymentAccountPathForDevice
+ _NPKPeerPaymentWebServiceContextPathForDevice
+ _NPKShouldUseStandaloneSyncForPassWithPairedDevice
+ _NPKStorePathForPaymentPassWithUniqueIDForDevice
+ _OBJC_CLASS_$_NPKPassSignatureValidationCache
+ _OBJC_CLASS_$_NPKProtoCompanionPrearmTrustKeyMaterialResponse
- _NPKHomeDirectoryPath
- _NPKShouldUseStandaloneSyncForPass
- _NPKStorePathForPaymentPassWithUniqueID
- _OBJC_CLASS_$_NSConstantDoubleNumber
CStrings:
+ "@\"NPKPassSignatureValidationCache\""
+ "@\"NSString\"24@0:8@\"NPDCompanionMaintenanceService\"16"
+ "@40@0:8@16@24d32"
+ "Error: Not creating pass sync service: no initialized device"
+ "Error: Pass %@ in the gizmo database is missing its pass type identifier; rebuilding it from the companion payment pass database"
+ "Error: Unable to rebuild gizmo database pass %@: companion payment pass database has no usable copy (found pass?: %@)"
+ "Error: [BarcodeEvent] Failed to send metadataResponse"
+ "Error: [CompanionPrearmTrust] Failed to send pre-arm trust response for response identifier %@"
+ "Error: [CompanionPrearmTrust] No active remote device ID; cannot generate pre-arm trust key material"
+ "No active paired device session"
+ "Notice: No peer payment account path (no active paired device); skipping peer payment account lookup."
+ "Notice: No peer payment account path (no active paired device); skipping peer payment account write."
+ "Notice: Rebuilt gizmo database pass %@ from the companion payment pass database"
+ "Notice: [BarcodeEvent] No pending transactions cache path (no active paired device); skipping archive."
+ "Notice: [BarcodeEvent] No pending transactions cache path (no active paired device); skipping fetch."
+ "Notice: [CompanionPrearmTrust] Received pre-arm trust key material request for response identifier %@"
+ "Notice: [CompanionPrearmTrust] Requesting pre-arm trust key material from passd"
+ "Notice: [CompanionPrearmTrust] Resolved deviceID %{private}@ for response identifier %@"
+ "Notice: [CompanionPrearmTrust] Sending pre-arm trust response for response identifier %@. Key material: %lu bytes, error: %@"
+ "T@\"NSObject<OS_dispatch_queue>\",&,N,V_companionPassQueue"
+ "T@\"NSObject<OS_dispatch_queue>\",R,N,V_queue"
+ "Warning: No secure element identifiers available; not requesting associated data for pass with uniqueID: %@"
+ "_addPassToDatabaseAndPrepareForTransmissionToGizmo:isUpdate:preservingDeviceOwnedSettings:withCompletion:"
+ "_companionPassQueue"
+ "_handleCompanionPrearmTrustKeyMaterialRequest:"
+ "_paymentWebServiceBackgroundContextPath"
+ "_paymentWebServiceBackgroundContextPathForDevice:"
+ "_paymentWebServiceContextPath"
+ "_paymentWebServiceContextPathForDevice:"
+ "_peerPaymentAccountPath"
+ "_peerPaymentAccountPathForDevice:"
+ "_peerPaymentWebServiceContextPath"
+ "_peerPaymentWebServiceContextPathForDevice:"
+ "_rebuildGizmoDatabasePassWithUniqueID:settings:completion:"
+ "_sendMaintenanceResponseWithData:incomingProtobuf:timeout:"
+ "_signatureValidationCache"
+ "com.apple.NPKCompanionAgent.companionPass"
+ "companionMaintenanceServiceRemoteDeviceID:"
+ "companionPassQueue"
+ "generateIdentityPrearmTrustKeyMaterialForDeviceID:completion:"
+ "getPassLocalizedStringsForKeys:uniqueID:handler:"
+ "initWithCompanionPaymentPassDatabase:pairedDevice:"
+ "initWithCompanionPaymentPassDatabase:queue:"
+ "initWithDevice:"
+ "initWithPassSyncEngineRole:pairedDevice:"
+ "initWithPasses:device:signatureValidationCache:"
+ "invalidatePassWithUniqueID:"
+ "keyMaterialData"
+ "localizedStrings:completion:"
+ "npkPassWithUniqueID:queue:completion:"
+ "npkPassesOfType:queue:completion:"
+ "npkSanitizePass:queue:completion:"
+ "remoteDeviceID"
+ "setCompanionPassQueue:"
+ "setKeyMaterialData:"
+ "setSettingsWithoutUpdatingDataAccessor:"
+ "v16@?0@\"NSDictionary\"8"
+ "v24@?0@\"PKAuxiliaryCapabilityRequirementKeyMaterial\"8@\"NSError\"16"
+ "v40@0:8@\"NSSet\"16@\"NSString\"24@?<v@?@\"NSDictionary\">32"
+ "v40@0:8Q16@24@?32"
- "@24@0:8Q16"
- "Error: [BarcodeEvent] Failed to send message with identifier %@ due to %@"
- "_sendBarcodeEventResponseWithData:incomingProtobuf:"
- "initWithPassSyncEngineRole:"
- "localizedString:"
- "npkPassWithUniqueID:"
- "npkPassesOfType:"
- "npkSanitizePass:"
- "v24@?0@\"PKBeacon\"8^B16"
- "v32@?0@\"PKLocation\"8Q16^B24"
```
