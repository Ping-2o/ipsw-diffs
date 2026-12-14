## PebblePlayCore

> `/System/Library/PrivateFrameworks/PebblePlayCore.framework/PebblePlayCore`

```diff

-164.2.4.0.0
-  __TEXT.__text: 0x186424
-  __TEXT.__objc_methlist: 0x1a3c
-  __TEXT.__const: 0x10910
-  __TEXT.__cstring: 0x5a22
-  __TEXT.__oslogstring: 0x1b65
+178.3.8.0.0
+  __TEXT.__text: 0x1a53c0
+  __TEXT.__objc_methlist: 0x1ca4
+  __TEXT.__const: 0x116f0
+  __TEXT.__cstring: 0x66c2
+  __TEXT.__oslogstring: 0x2195
   __TEXT.__gcc_except_tab: 0x34
-  __TEXT.__constg_swiftt: 0x39fc
-  __TEXT.__swift5_typeref: 0x42dc
-  __TEXT.__swift5_builtin: 0xdc
-  __TEXT.__swift5_reflstr: 0x1f33
-  __TEXT.__swift5_fieldmd: 0x2024
-  __TEXT.__swift5_assocty: 0x600
-  __TEXT.__swift5_proto: 0x69c
-  __TEXT.__swift5_types: 0x26c
-  __TEXT.__swift5_capture: 0x2888
-  __TEXT.__swift_as_entry: 0x944
-  __TEXT.__swift_as_cont: 0x1738
+  __TEXT.__constg_swiftt: 0x3d80
+  __TEXT.__swift5_typeref: 0x4574
+  __TEXT.__swift5_builtin: 0xf0
+  __TEXT.__swift5_reflstr: 0x2473
+  __TEXT.__swift5_fieldmd: 0x2434
+  __TEXT.__swift5_assocty: 0x6c0
+  __TEXT.__swift5_proto: 0x724
+  __TEXT.__swift5_types: 0x29c
+  __TEXT.__swift5_capture: 0x2a40
+  __TEXT.__swift_as_entry: 0x9a4
+  __TEXT.__swift_as_cont: 0x17bc
   __TEXT.__swift5_protos: 0x1c
-  __TEXT.__swift5_acfuncs: 0xc80
-  __TEXT.__swift_as_ret: 0x910
+  __TEXT.__swift5_acfuncs: 0xca8
+  __TEXT.__swift_as_ret: 0x960
   __TEXT.__swift5_mpenum: 0x18
-  __TEXT.__unwind_info: 0x6e50
-  __TEXT.__eh_frame: 0x15424
+  __TEXT.__unwind_info: 0x7390
+  __TEXT.__eh_frame: 0x16284
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x280
-  __DATA_CONST.__objc_classlist: 0x210
+  __DATA_CONST.__const: 0x300
+  __DATA_CONST.__objc_classlist: 0x230
   __DATA_CONST.__objc_catlist: 0x10
-  __DATA_CONST.__objc_protolist: 0x218
+  __DATA_CONST.__objc_protolist: 0x220
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xaf8
-  __DATA_CONST.__objc_protorefs: 0x110
+  __DATA_CONST.__objc_selrefs: 0xc38
+  __DATA_CONST.__objc_protorefs: 0x118
   __DATA_CONST.__objc_superrefs: 0x8
-  __DATA_CONST.__got: 0x710
-  __AUTH_CONST.__const: 0x7890
-  __AUTH_CONST.__cfstring: 0x120
-  __AUTH_CONST.__objc_const: 0x4d20
-  __AUTH_CONST.__auth_got: 0x1250
-  __AUTH.__objc_data: 0x2bd8
-  __AUTH.__data: 0x3668
+  __DATA_CONST.__got: 0x7f0
+  __AUTH_CONST.__const: 0x8480
+  __AUTH_CONST.__cfstring: 0x240
+  __AUTH_CONST.__objc_const: 0x5330
+  __AUTH_CONST.__auth_got: 0x12e0
+  __AUTH.__objc_data: 0x2d28
+  __AUTH.__data: 0x39a8
   __DATA.__objc_ivar: 0x34
-  __DATA.__data: 0x3a50
-  __DATA.__bss: 0xd3b0
+  __DATA.__data: 0x3d70
+  __DATA.__bss: 0xe4d0
   __DATA.__common: 0x130
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/AVRouting.framework/AVRouting

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 6741
-  Symbols:   2121
-  CStrings:  702
+  Functions: 7110
+  Symbols:   2250
+  CStrings:  811
 
Symbols:
+ +[SPAVRoute remoteDeviceControlIsAllowed]
+ -[SPAVRoute _handleCallIsActiveChanged:]
+ -[SPAVRoute _handleCarPlayIsConnectedChanged:]
+ -[SPAVRoute _handleDeviceIsBeingObservedRemotelyChanged:]
+ -[SPAVRoute _handlePreferredExternalRouteChanged:]
+ -[SPAVRoute _handleRemoteDeviceControlIsAllowedChanged:]
+ -[SPAVRoute _handleSomeClientIsActiveChanged:]
+ -[SPAVRoute _handleSomeSessionIsPlayingChanged:]
+ -[SPAVRoute _handleVideoStreamsChanged:]
+ -[SPAVRoute airPlayBidirectionalAudioSessionID]
+ -[SPAVRoute airPlayServerConnectionInfo]
+ -[SPAVRoute deregisterForProxySessionNotifications]
+ -[SPAVRoute registerProxySessionNotificationsFor:]
+ -[SPAVRoute setHostProcessAttribution:]
+ -[SPAVRoute setSessionMuteState:]
+ _AVSystemController_CallIsActiveDidChangeNotification
+ _AVSystemController_CallIsActiveNotificationParameter
+ _AVSystemController_CallIsHighPriorityNotificationParameter
+ _AVSystemController_CarPlayIsConnectedDidChangeNotification
+ _AVSystemController_CarPlayIsConnectedNotificationParameter
+ _AVSystemController_DeviceIsBeingObservedRemotelyDidChangeNotification
+ _AVSystemController_DeviceIsBeingObservedRemotelyDidChangeNotificationParameter
+ _AVSystemController_PreferredExternalRouteDidChangeNotification
+ _AVSystemController_RemoteDeviceControlIsAllowedDidChangeNotification
+ _AVSystemController_RemoteDeviceControlIsAllowedDidChangeNotificationParameter_Reason
+ _AVSystemController_SomeClientIsActiveDidChangeNotification
+ _AVSystemController_SomeClientIsActiveDidChangeNotificationParameter_AudioCategory
+ _AVSystemController_SomeClientIsActiveDidChangeNotificationParameter_AudioSessionID
+ _AVSystemController_SomeClientIsActiveDidChangeNotificationParameter_IsActive
+ _AVSystemController_SomeSessionIsPlayingDidChangeNotification
+ _AVSystemController_SomeSessionIsPlayingDidChangeNotificationParameter_Sessions
+ _AVSystemController_VideoStreamsDidChangeNotification
+ _AVSystemController_VideoStreamsDidChangeNotificationParameter_BundleID
+ _AVSystemController_VideoStreamsDidChangeNotificationParameter_RouteNames
+ _CGSizeMake
+ _CPListItemIdentifier
+ _OBJC_CLASS_$_CPPlaybackItemIdentifier
+ _OBJC_CLASS_$_IXPromisedInMemoryDictionary
+ _OBJC_CLASS_$_MRDeviceInfoRequest
+ _PPStringFromRemoteDeviceControlDisallowedReason
+ __DATA__TtC14PebblePlayCore17SessionMilestones
+ __DATA__TtC14PebblePlayCore25ConversationSessionMetric
+ __DATA__TtCC14PebblePlayCore33PPListTemplateProvidingLocalProxy17LatestTemplateBox
+ __IVARS__TtC14PebblePlayCore17SessionMilestones
+ __IVARS__TtC14PebblePlayCore23PPTabBarTemplateWrapper
+ __IVARS__TtC14PebblePlayCore25ConversationSessionMetric
+ __IVARS__TtCC14PebblePlayCore33PPListTemplateProvidingLocalProxy17LatestTemplateBox
+ __METACLASS_DATA__TtC14PebblePlayCore17SessionMilestones
+ __METACLASS_DATA__TtC14PebblePlayCore25ConversationSessionMetric
+ __METACLASS_DATA__TtCC14PebblePlayCore33PPListTemplateProvidingLocalProxy17LatestTemplateBox
+ __NSConcreteGlobalBlock
+ __OBJC_$_CLASS_METHODS_SPAVRoute
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CPListItemPrivate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CPListItemPrivate
+ __OBJC_$_PROTOCOL_REFS_CPListItemPrivate
+ __OBJC_LABEL_PROTOCOL_$_CPListItemPrivate
+ __OBJC_PROTOCOL_$_CPListItemPrivate
+ __OBJC_PROTOCOL_REFERENCE_$_CPListItemPrivate
+ ___41+[SPAVRoute remoteDeviceControlIsAllowed]_block_invoke
+ ___46-[SPAVRoute _handleCarPlayIsConnectedChanged:]_block_invoke
+ ___56-[SPAVRoute _handleRemoteDeviceControlIsAllowedChanged:]_block_invoke
+ ___ConversationalApps_isAvailable
+ ___block_descriptor_32_e5_v8?0l
+ ___block_literal_global
+ ___swift_closure_destructor.100Tm
+ ___swift_closure_destructor.1196Tm
+ ___swift_closure_destructor.1206Tm
+ ___swift_closure_destructor.139Tm
+ ___swift_closure_destructor.17Tm
+ ___swift_closure_destructor.189Tm
+ ___swift_closure_destructor.236Tm
+ ___swift_closure_destructor.256Tm
+ ___swift_closure_destructor.265Tm
+ ___swift_closure_destructor.277Tm
+ ___swift_closure_destructor.322Tm
+ ___swift_closure_destructor.398Tm
+ ___swift_closure_destructor.416Tm
+ ___swift_closure_destructor.428Tm
+ ___swift_closure_destructor.52Tm
+ ___swift_closure_destructor.640Tm
+ ___swift_closure_destructor.672Tm
+ ___swift_closure_destructor.687Tm
+ ___swift_closure_destructor.795Tm
+ ___swift_closure_destructor.886Tm
+ ___unnamed_15
+ __os_feature_enabled_impl
+ __os_log_error_impl
+ _associated conformance 14PebblePlayCore13AppExitReasonOSHAASQ
+ _associated conformance 14PebblePlayCore13SessionMetricC0D12LengthBucketOSHAASQ
+ _associated conformance 14PebblePlayCore13SessionMetricC0D12LengthBucketOs12CaseIterableAA8AllCasessAFP_Sl
+ _associated conformance 14PebblePlayCore13SessionMetricC5PhaseOSHAASQ
+ _associated conformance 14PebblePlayCore13SessionMetricC5PhaseOs12CaseIterableAA8AllCasessAFP_Sl
+ _associated conformance 14PebblePlayCore17SessionMilestonesC9MilestoneOSHAASQ
+ _associated conformance 14PebblePlayCore23PPTabBarTemplateWrapperC10CodingKeys33_E3D2AB688428DA8C45A97A9DD91F5282LLOSHAASQ
+ _associated conformance 14PebblePlayCore23PPTabBarTemplateWrapperC10CodingKeys33_E3D2AB688428DA8C45A97A9DD91F5282LLOs0H3KeyAAs23CustomStringConvertible
+ _associated conformance 14PebblePlayCore23PPTabBarTemplateWrapperC10CodingKeys33_E3D2AB688428DA8C45A97A9DD91F5282LLOs0H3KeyAAs28CustomDebugStringConvertible
+ _associated conformance 14PebblePlayCore25ConversationSessionMetricC9EndReasonOSHAASQ
+ _associated conformance 14PebblePlayCore9PPNWErrorV9ErrorTypeO39RemoteDeviceControlNotAllowedCodingKeys33_E9B1E7106FF08891BAB510A5076C89EFLLOSHAASQ
+ _associated conformance 14PebblePlayCore9PPNWErrorV9ErrorTypeO39RemoteDeviceControlNotAllowedCodingKeys33_E9B1E7106FF08891BAB510A5076C89EFLLOs0L3KeyAAs23CustomStringConvertible
+ _associated conformance 14PebblePlayCore9PPNWErrorV9ErrorTypeO39RemoteDeviceControlNotAllowedCodingKeys33_E9B1E7106FF08891BAB510A5076C89EFLLOs0L3KeyAAs28CustomDebugStringConvertible
+ _dispatch_once
+ _objc_opt_isKindOfClass
+ _objc_retain_x9
+ _remoteDeviceControlIsAllowed.classLogger
+ _remoteDeviceControlIsAllowed.onceToken
+ _sCurrentRouteIsCApp
+ _swift_isUniquelyReferenced_nonNull_bridgeObject
+ _swift_release_x1
+ _swift_retain_x1
+ _symbolic SDy_____SdG 14PebblePlayCore17SessionMilestonesC9MilestoneO
+ _symbolic SDy__________G 14PebblePlayCore17SessionMilestonesC9MilestoneO 10Foundation4DateV
+ _symbolic SS________________pIetMHgTnTgzo_ 14PebblePlayCore13AppExitReasonO AA011ApplicationE18ProviderActorProxyC s5ErrorP
+ _symbolic Say_____G 14PebblePlayCore13SessionMetricC0D12LengthBucketO
+ _symbolic Say_____G 14PebblePlayCore13SessionMetricC5PhaseO
+ _symbolic ScCySb_____G s5NeverO
+ _symbolic So24CPPlaybackItemIdentifierC
+ _symbolic So25CPListImageRowItemElementC7element_So7UIImageCSg8originalSS3keyt
+ _symbolic _____ 14PebblePlayCore13AppExitReasonO
+ _symbolic _____ 14PebblePlayCore13SessionMetricC0D12LengthBucketO
+ _symbolic _____ 14PebblePlayCore13SessionMetricC5PhaseO
+ _symbolic _____ 14PebblePlayCore17SessionMilestonesC
+ _symbolic _____ 14PebblePlayCore17SessionMilestonesC5State33_BC01AC94FA9C51C6DD9744B79CD0B0F7LLV
+ _symbolic _____ 14PebblePlayCore17SessionMilestonesC9MilestoneO
+ _symbolic _____ 14PebblePlayCore23PPTabBarTemplateWrapperC10CodingKeys33_E3D2AB688428DA8C45A97A9DD91F5282LLO
+ _symbolic _____ 14PebblePlayCore25ConversationSessionMetricC
+ _symbolic _____ 14PebblePlayCore25ConversationSessionMetricC9EndReasonO
+ _symbolic _____ 14PebblePlayCore33PPListTemplateProvidingLocalProxyC06LatestE3BoxC
+ _symbolic _____ 14PebblePlayCore9PPNWErrorV9ErrorTypeO39RemoteDeviceControlNotAllowedCodingKeys33_E9B1E7106FF08891BAB510A5076C89EFLLO
+ _symbolic _____ So22CPPlaybackPresentationV
+ _symbolic _____SSSi_____Sb______pIetMHnTgTyTgdzo_ 10Foundation4UUIDV 14PebblePlayCore33PPListClientTemplateDelegateActorC s5ErrorP
+ _symbolic _____Sg 14PebblePlayCore33PPListTemplateProvidingLocalProxyC06LatestE3BoxC
+ _symbolic _____Sg_ABt 10Foundation4UUIDV
+ _symbolic _____Sg______SiSgtYaYbcSg So22CPPlaybackPresentationV 10Foundation4UUIDV
+ _symbolic _____XDXMT 14PebblePlayCore33PPListClientTemplateDelegateActorC
+ _symbolic ___________t 14PebblePlayCore13SessionMetricC5PhaseO 10Foundation4DateV
+ _symbolic ___________t 14PebblePlayCore17SessionMilestonesC9MilestoneO 10Foundation4DateV
+ _symbolic _____ySDy__________GG 2os21OSAllocatedUnfairLockV 14PebblePlayCore13SessionMetricC5PhaseO 10Foundation4DateV
+ _symbolic _____ySDy__________G_____G s13ManagedBufferCsRi__rlE 14PebblePlayCore13SessionMetricC5PhaseO 10Foundation4DateV So16os_unfair_lock_sV
+ _symbolic _____ySnySiGG s23_ContiguousArrayStorageC
+ _symbolic _____ySo14CPListTemplateCSgG 2os21OSAllocatedUnfairLockV
+ _symbolic _____ySo14CPListTemplateCSg_____G s13ManagedBufferCsRi__rlE So16os_unfair_lock_sV
+ _symbolic _____ySo25CPListImageRowItemElementC7element_So7UIImageCSg8originalSS3keytG s23_ContiguousArrayStorageC
+ _symbolic _____y_____G 11Distributed18RemoteCallArgumentV 14PebblePlayCore13AppExitReasonO
+ _symbolic _____y_____G 2os21OSAllocatedUnfairLockV 14PebblePlayCore17SessionMilestonesC5State33_BC01AC94FA9C51C6DD9744B79CD0B0F7LLV
+ _symbolic _____y_____G s22KeyedDecodingContainerV 14PebblePlayCore23PPTabBarTemplateWrapperC10CodingKeys33_E3D2AB688428DA8C45A97A9DD91F5282LLO
+ _symbolic _____y_____G s22KeyedDecodingContainerV 14PebblePlayCore9PPNWErrorV9ErrorTypeO39RemoteDeviceControlNotAllowedCodingKeys33_E9B1E7106FF08891BAB510A5076C89EFLLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 14PebblePlayCore23PPTabBarTemplateWrapperC10CodingKeys33_E3D2AB688428DA8C45A97A9DD91F5282LLO
+ _symbolic _____y_____G s22KeyedEncodingContainerV 14PebblePlayCore9PPNWErrorV9ErrorTypeO39RemoteDeviceControlNotAllowedCodingKeys33_E9B1E7106FF08891BAB510A5076C89EFLLO
+ _symbolic _____y_____SdG s18_DictionaryStorageC 14PebblePlayCore17SessionMilestonesC9MilestoneO
+ _symbolic _____y_____SiG s18_DictionaryStorageC 14PebblePlayCore13SessionMetricC5PhaseO
+ _symbolic _____y__________G s13ManagedBufferCsRi__rlE 14PebblePlayCore17SessionMilestonesC5State33_BC01AC94FA9C51C6DD9744B79CD0B0F7LLV So16os_unfair_lock_sV
+ _symbolic _____y__________G s18_DictionaryStorageC 14PebblePlayCore13SessionMetricC5PhaseO 10Foundation4DateV
+ _symbolic _____y__________G s18_DictionaryStorageC 14PebblePlayCore17SessionMilestonesC9MilestoneO 10Foundation4DateV
+ _symbolic _____y_____ypG s18_DictionaryStorageC s11AnyHashableV
+ _symbolic _____yc 10Foundation4DateV
+ _type_layout_string 14PebblePlayCore17SessionMilestonesC5State33_BC01AC94FA9C51C6DD9744B79CD0B0F7LLV
- ___swift_closure_destructor.1107Tm
- ___swift_closure_destructor.1117Tm
- ___swift_closure_destructor.121Tm
- ___swift_closure_destructor.185Tm
- ___swift_closure_destructor.232Tm
- ___swift_closure_destructor.252Tm
- ___swift_closure_destructor.261Tm
- ___swift_closure_destructor.273Tm
- ___swift_closure_destructor.318Tm
- ___swift_closure_destructor.37Tm
- ___swift_closure_destructor.394Tm
- ___swift_closure_destructor.412Tm
- ___swift_closure_destructor.424Tm
- ___swift_closure_destructor.48Tm
- ___swift_closure_destructor.626Tm
- ___swift_closure_destructor.658Tm
- ___swift_closure_destructor.673Tm
- ___swift_closure_destructor.781Tm
- ___swift_closure_destructor.82Tm
- ___swift_closure_destructor.872Tm
- ___swift_closure_destructor.96Tm
- ___unnamed_17
- _symbolic So25CPListImageRowItemElementC7element_So7UIImageCSg8originalt
- _symbolic _____ySo16CPTabBarTemplateCG 14PebblePlayCore9PPWrapperC
- _symbolic _____ySo16CPTabBarTemplateC_G 14PebblePlayCore9PPWrapperC10CodingKeys33_E3D2AB688428DA8C45A97A9DD91F5282LLO
- _symbolic _____ySo25CPListImageRowItemElementC7element_So7UIImageCSg8originaltG s23_ContiguousArrayStorageC
- _symbolic _____y_____ySo16CPTabBarTemplateC_GG s22KeyedDecodingContainerV 14PebblePlayCore9PPWrapperC10CodingKeys33_E3D2AB688428DA8C45A97A9DD91F5282LLO
CStrings:
+ " (not CPListImageRowItem) - contuining"
+ " - confirming without prompt"
+ " - proceeding without entitlements"
+ " cardsExtracted="
+ " cardsMissingId="
+ " does not respond to setImageSet:; falling back to image setter"
+ " nonCardsExtracted="
+ "%@ AVSystemController CarPlay connected changed - connected: %@"
+ "%@ AVSystemController call active changed - active: %@, highPriority: %@"
+ "%@ AVSystemController device being observed remotely changed - observed: %@"
+ "%@ AVSystemController preferred external route changed"
+ "%@ AVSystemController remote device control allowed changed - reason: %@ (%u)"
+ "%@ AVSystemController some client active changed - active: %@, sessionID: %@, category: %@, userInfo: %@"
+ "%@ AVSystemController some session playing changed - sessions: %@"
+ "%@ AVSystemController video streams changed - bundleID: %@, routes: %@"
+ "%@ Remote device control disallowed (%@) — conversational app interrupted"
+ "%s:%s %s took: %s seconds"
+ "); returning unique sentinel"
+ ", squareWithTitles: "
+ "1.8.12"
+ "1.8.16"
+ "1.8.17"
+ "1.8.18"
+ "; not confirming"
+ "ActivePhoneCallInProgress"
+ "AirPlay bidirectional audio session ID from MR: %@"
+ "AirPlay server connection info from MR: %@"
+ "Allowed"
+ "AssistantIsActive"
+ "Conversational Apps"
+ "ConversationalAppInterrupted"
+ "ConversationalApps"
+ "CurrentRouteIsNotBuiltIn"
+ "Delegate does not implement requestPlaybackConfirmation; falling back to didSelect for list item "
+ "Delegate does not implement requestPlaybackConfirmation; no didSelect fallback for details header "
+ "Delegate does not implement requestPlaybackConfirmation; no didSelect fallback for image-row element "
+ "Disallowed"
+ "Entitlements config for "
+ "Entitlements for "
+ "Entitlements for %s: keys=%s; associated-domains present: %{bool}d"
+ "Failed to create IXPromisedInMemoryDictionary for entitlements for "
+ "Failing presentVoiceTemplate — remote device control not allowed"
+ "Failing pushVoiceControlTemplate — remote device control not allowed"
+ "Failure sanitizing bundle: "
+ "Getting entitlements"
+ "Identified embedded directory %s - deleting"
+ "MRDeviceInfo airPlayBidirectionalAudioSessionID is not a number: %@"
+ "MRDeviceInfo does not expose airPlayBidirectionalAudioSessionID"
+ "MRDeviceInfo does not expose airPlayServerConnectionInfo"
+ "MicrophoneIsBeingUsed"
+ "No PlaceholderEntitlements.plist for %s"
+ "PPListTemplateItemWrapper: extraction returned nil skeleton, falling back to legacy"
+ "PPListTemplateItemWrapper: skeleton unarchive returned nil"
+ "PPListTemplateItemWrapper: skeleton unarchive threw: "
+ "PPTabBarTemplateWrapper dedupHash: encode failed ("
+ "PPTabBarTemplateWrapper legacy unarchive: "
+ "PPTabBarTemplateWrapper: extraction returned nil skeleton, falling back to legacy"
+ "PPTabBarTemplateWrapper: no data fields populated"
+ "PPTabBarTemplateWrapper: skeleton unarchive returned nil"
+ "PPTabBarTemplateWrapper: skeleton unarchive threw: "
+ "Peer %s playback confirmation block"
+ "Placeholder path for %s: legacy (no serialized placeholder data - entitlements will not be transferred)"
+ "Placeholder path for %s: packaged (bundle available)"
+ "PlaceholderEntitlements.plist"
+ "Playback confirmation for %s#%ld: %{bool}d"
+ "Read %ld entitlements from PlaceholderEntitlements.plist for %s"
+ "Remote device control not allowed - reason: %@ (%u)"
+ "Reporting video playback as supported"
+ "SEND/tabBar listItem ["
+ "SEND/template listItem ["
+ "Selected item %s element %s presentation: %s"
+ "Set entitlements in placeholder %@"
+ "Setting preferredImageRowCondensedElementMaximumImageSize to %fx%f"
+ "Setting preferredImageRowGridElementMaximumImageSize to %fx%f"
+ "Setting preferredImageRowImageGridElementMaximumImageSize to %fx%f"
+ "Skipping reload for trimmed element "
+ "Submitting ConversationSessionMetric: %s"
+ "Trimmed CPListImageRowItem elements: "
+ "Trimming mult-list image row items:"
+ "Unknown"
+ "User tapped action button, controlIdentifier: %s"
+ "User tapped album-artist button"
+ "User tapped alert action, identifier: %s"
+ "User tapped up-next button"
+ "] listTemplate requestPlaybackConfirmation ["
+ "]: no thumbnail in payload (image-less element)"
+ "airPlayBidirectionalAudioSessionID"
+ "appDismissed"
+ "appLaunchTime"
+ "bucketedSessionLength"
+ "carPlayConnected"
+ "com.apple.PP.ConversationSession"
+ "com.apple.developer.associated-domains"
+ "com.apple.private.pebbleplay-placeholder"
+ "connectionTime"
+ "conversationAppInterrupted"
+ "does not support"
+ "error"
+ "extractAndArchive(root:id:rows:peerSupportsThumbnailJPEG:)"
+ "fetchClientTime"
+ "firstImageTime"
+ "firstTemplateSizeKB"
+ "firstTemplateTime"
+ "hostedAppConnectTime"
+ "interrupted"
+ "lastUpdateTime"
+ "listTemplate(withIdentifier:requestPlaybackConfirmationForMatching:)"
+ "listTemplate: %s - requestPlaybackConfirmation: %s#%ld"
+ "longestListening"
+ "numThrottles"
+ "ppReinjectElementImage(_:from:)"
+ "ppReinjectElementImage: "
+ "reinject(rows:sidecar:id:)"
+ "remoteDeviceControlNotAllowed"
+ "requestPlaybackConfirmation failed: "
+ "requestPlaybackConfirmation(withListIdentifier:itemIdentifier:elementIndex:)"
+ "skipped duplicate, sizeKB: "
+ "stateChangeCount"
+ "userEnded"
+ "withListIdentifier"
- "%s:%s %s took: %s"
- "ElementImageExtractor.unwrapAndReinject [%s]: no thumbnail in payload (image-less element)"
- "ElementImageExtractor.unwrapAndReinject [%s]: reinjected"
- "Failure santizing bundle: "
- "Identified PlugIns directory %s - deleting"
- "Skipping reload for trimmed element %s"
- "Trimmed CPListImageRowItem elements: %ld -> %ld"
- "Trimming mult-list image row items:%ld, landscape: %ld, portrait: %ld, square: %ld, squareWithTitles: %ld, multiLine: %ld"
- "Type is %s (not CPListImageRowItem) - contuining"
- "extractAndArchive [%s]: cards=%ld cardsExtracted=%ld cardsMissingId=%ld nonCards=%ld nonCardsExtracted=%ld"
- "extractAndArchive(template:peerSupportsThumbnailJPEG:)"
```
