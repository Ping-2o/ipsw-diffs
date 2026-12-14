## carkitd

> `/usr/libexec/carkitd`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__swift5_typeref`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_proto`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-807.4.1.0.0
-  __TEXT.__text: 0x95abc
+808.9.1.0.0
+  __TEXT.__text: 0x980c0
   __TEXT.__auth_stubs: 0x18f0
-  __TEXT.__objc_stubs: 0x118a0
-  __TEXT.__objc_methlist: 0x7cac
+  __TEXT.__objc_stubs: 0x11e40
+  __TEXT.__objc_methlist: 0x7e2c
   __TEXT.__const: 0x712
-  __TEXT.__gcc_except_tab: 0x19fc
-  __TEXT.__cstring: 0x6912
-  __TEXT.__objc_methname: 0x18de4
-  __TEXT.__oslogstring: 0x11a11
+  __TEXT.__gcc_except_tab: 0x1a60
+  __TEXT.__cstring: 0x6b42
+  __TEXT.__objc_methname: 0x19694
+  __TEXT.__oslogstring: 0x11dc1
   __TEXT.__objc_classname: 0x112b
-  __TEXT.__objc_methtype: 0x49be
+  __TEXT.__objc_methtype: 0x4ace
   __TEXT.__dlopen_cstrs: 0x16e
   __TEXT.__swift5_typeref: 0x1ca
   __TEXT.__constg_swiftt: 0x14c

   __TEXT.__swift5_proto: 0xc
   __TEXT.__swift5_types: 0x14
   __TEXT.__swift5_capture: 0x110
-  __TEXT.__unwind_info: 0x2200
-  __DATA_CONST.__const: 0x36f8
-  __DATA_CONST.__cfstring: 0x80a0
+  __TEXT.__unwind_info: 0x2290
+  __DATA_CONST.__const: 0x3758
+  __DATA_CONST.__cfstring: 0x8280
   __DATA_CONST.__objc_classlist: 0x2b0
   __DATA_CONST.__objc_catlist: 0x30
   __DATA_CONST.__objc_protolist: 0x280

   __DATA_CONST.__objc_floatobj: 0x10
   __DATA_CONST.__objc_dictobj: 0x78
   __DATA_CONST.__auth_got: 0xc88
-  __DATA_CONST.__got: 0x9a8
+  __DATA_CONST.__got: 0x9d0
   __DATA_CONST.__auth_ptr: 0xc0
-  __DATA.__objc_const: 0x14990
-  __DATA.__objc_selrefs: 0x5168
-  __DATA.__objc_ivar: 0x7e0
+  __DATA.__objc_const: 0x14a88
+  __DATA.__objc_selrefs: 0x52d8
+  __DATA.__objc_ivar: 0x7f0
   __DATA.__objc_data: 0x1d58
   __DATA.__data: 0x1e70
   __DATA.__bss: 0x340

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 3447
-  Symbols:   748
-  CStrings:  6881
+  Functions: 3485
+  Symbols:   753
+  CStrings:  6966
 
Symbols:
+ _CAFAccessoryTypeApps
+ _CAFCharacteristicTypeVehicleHandling
+ _CAFCharacteristicTypeVehicleHandlingWithAI
+ _CAFServiceTypeMessages
+ _OBJC_CLASS_$_CRVehicleMessagingSupport
CStrings:
+ "\""
+ "@\"CRVehicleMessagingSupport\""
+ "@\"CRVehicleMessagingSupport\"32@0:8@\"CRPairingPromptFlowController\"16@\"CRPairingAirPlaySessionInfo\"24"
+ "@72@0:8B16@20@28B36B40B44B48B52B56B60B64B68"
+ "BT_KEY_MAP_ENABLED"
+ "BT_KEY_MAP_GROUP_MESSAGING_ENABLED"
+ "BT_VALUE_MAP_DISABLED"
+ "BT_VALUE_MAP_ENABLED"
+ "BT_VALUE_MAP_GROUP_MESSAGING_DISABLED"
+ "BT_VALUE_MAP_GROUP_MESSAGING_ENABLED"
+ "CarPlay onboarding/welcome confirmed with response: %lu"
+ "T@\"CRVehicleMessagingSupport\",&,N,V_presentedVehicleMessagingSupport"
+ "TB,N,V_awaitingVehicleMessagingAIPrompt"
+ "TB,R,N,V_supportsVehicleHandlesMessaging"
+ "TB,R,N,V_supportsVehicleHandlesMessagingWithAI"
+ "_awaitingVehicleMessagingAIPrompt"
+ "_finalizeMessagingStatusesForPromptFlow:"
+ "_finishVehicleMessagingWithSelection:acceptedAIPrompt:"
+ "_hasAcceptedVehicleMessagingAIPrompt"
+ "_hasMoreIntegrationOptions"
+ "_nextStepAfterIntegrationOptions"
+ "_presentVehicleHandlesMessagingPromptWithCompletion:"
+ "_presentVehicleHandlesMessagingWithAIPromptWithCompletion:"
+ "_presentedVehicleMessagingSupport"
+ "_setVehicleMessagingSelection:acceptedAIPrompt:forPromptFlow:"
+ "_shouldOfferCarKeySetup"
+ "_supportsVehicleHandlesMessaging"
+ "_supportsVehicleHandlesMessagingWithAI"
+ "_updateContactsSyncStatusFromBluetoothForVehicle:"
+ "_updateMessageAccessForVehicle:previousVehicleHandlesMessagingStatus:"
+ "_vehicleMessagingSupport"
+ "appIntegrationOptions"
+ "appIntegrationOptionsMode"
+ "awaitingVehicleMessagingAIPrompt"
+ "builtInSelection"
+ "contactsSyncEnabledForBluetoothAddress:"
+ "contactsSyncStatus"
+ "declining unanswered messaging prompts for %@"
+ "failed to find the device (%{private, mask.hash}@) to read contacts sync settings"
+ "hasAcceptedVehicleHandlesMessagingWithAIPrompt"
+ "hasAccessory:service:characteristic:"
+ "initWithSupportsRouteSharing:userVisibleReason:brand:supportsVideoPlayback:supportsLodWidgets:supportsSiriMixable:supportsEnhancedSiriVoice:supportsDolbyAtmos:supportsSpatialAudio:supportsLiveActivities:supportsVehicleHandlesMessaging:supportsVehicleHandlesMessagingWithAI:"
+ "isAIOptional"
+ "isVehicleHandlingMessagesForCertificateSerial:reply:"
+ "offersAI"
+ "offersBuiltIn"
+ "pairingPromptFlow:receivedVehicleMessagingSelection:acceptedAIPrompt:"
+ "presentVehicleHandlesMessagingPromptForVehicleBrand:needsAIConsent:responseHandler:"
+ "presentVehicleHandlesMessagingWithAIPromptForVehicleBrand:responseHandler:"
+ "presentedVehicleMessagingSupport"
+ "received response for vehicle handles messaging prompt: %{public}@"
+ "received response for vehicle handles messaging with AI prompt: %{public}@"
+ "selectionForAIPromptAccepted:"
+ "set group messaging access enabled: %{public}@ for device (%{private, mask.hash}@)"
+ "set message access enabled: %{public}@ for device (%{private, mask.hash}@)"
+ "setAppIntegrationOptionsMode:"
+ "setAwaitingVehicleMessagingAIPrompt:"
+ "setContactsSyncStatus:"
+ "setHasAcceptedVehicleHandlesMessagingWithAIPrompt:"
+ "setMessageAccessEnabled:includingInterimGroupMessaging:forBluetoothAddress:"
+ "setPresentedVehicleMessagingSupport:"
+ "setServiceSetting:key:value:"
+ "setSupportsVehicleHandlesMessaging:"
+ "setSupportsVehicleHandlesMessagingWithAI:"
+ "setVehicleHandlesMessagingStatus:"
+ "setVehicleHandlesMessagingWithAIStatus:"
+ "setVehicleMessagingSelection:"
+ "setting MAP to: %{public}@"
+ "setting contacts sync status from Bluetooth: %{public}@"
+ "setting group messaging access enabled: %{public}@ for device (%{private, mask.hash}@)"
+ "setting message access enabled: %{public}@ for device (%{private, mask.hash}@)"
+ "supportWithHandling:handlingWithAI:"
+ "supportsRouteSharing: %@, supportsVideoPlayback: %@, supportsLodWidgets: %@, supportsSiriMixable:%@, supportsEnhancedSiriVoice: %@, supportsDolbyAtmos: %@, supportsSpatialAudio: %@, supportsLiveActivities: %@, supportsVehicleHandlesMessaging: %@, supportsVehicleHandlesMessagingWithAI: %@"
+ "supportsVehicleHandlesMessaging"
+ "supportsVehicleHandlesMessagingWithAI"
+ "updated vehicle handles messaging status for %@"
+ "v28@0:8Q16B24"
+ "v32@0:8B16B20@24"
+ "v36@0:8@\"CRPairingPromptFlowController\"16Q24B32"
+ "v36@0:8@\"NSString\"16B24@?<v@?B>28"
+ "v36@0:8@16Q24B32"
+ "v36@0:8Q16B24@28"
+ "v48@0:8@\"NSString\"16Q24@\"NSArray\"32@?<v@?Q>40"
+ "vehicle handles messaging permission"
+ "vehicle handles messaging prompt received response: %{public}@"
+ "vehicle handles messaging with AI permission"
+ "vehicle handles messaging with AI prompt received response: %{public}@"
+ "vehicle messaging selection: %lu, accepted AI prompt: %{public}@"
+ "vehicleHandlesMessagingStatus"
+ "vehicleHandlesMessagingWithAIStatus"
+ "vehicleMessagingSupportForPairingPromptFlow:sessionInfo:"
- "@64@0:8B16@20@28B36B40B44B48B52B56B60"
- "CarPlay onboarding/welcome confirmed"
- "initWithSupportsRouteSharing:userVisibleReason:brand:supportsVideoPlayback:supportsLodWidgets:supportsSiriMixable:supportsEnhancedSiriVoice:supportsDolbyAtmos:supportsSpatialAudio:supportsLiveActivities:"
- "routeSharingUserVisibleBrand"
- "supportsRouteSharing: %@, supportsVideoPlayback: %@, supportsLodWidgets: %@, supportsSiriMixable:%@, supportsEnhancedSiriVoice: %@, supportsDolbyAtmos: %@, supportsSpatialAudio: %@, supportsLiveActivities: %@"
- "v48@0:8@\"NSString\"16Q24@\"NSArray\"32@?<v@?B>40"
```
