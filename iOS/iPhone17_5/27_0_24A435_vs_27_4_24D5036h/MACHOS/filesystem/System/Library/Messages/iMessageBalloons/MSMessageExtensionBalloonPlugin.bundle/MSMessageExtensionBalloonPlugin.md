## MSMessageExtensionBalloonPlugin

> `/System/Library/Messages/iMessageBalloons/MSMessageExtensionBalloonPlugin.bundle/MSMessageExtensionBalloonPlugin`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_typeref`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__swift5_proto`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-1491.100.1.2.25
-  __TEXT.__text: 0x2ae8c
-  __TEXT.__auth_stubs: 0xed0
-  __TEXT.__objc_stubs: 0x6b60
-  __TEXT.__objc_methlist: 0x2eec
-  __TEXT.__const: 0x494
-  __TEXT.__objc_methname: 0x8b3d
+1491.400.2.0.0
+  __TEXT.__text: 0x2c348
+  __TEXT.__auth_stubs: 0xf10
+  __TEXT.__objc_stubs: 0x6e20
+  __TEXT.__objc_methlist: 0x2fb4
+  __TEXT.__const: 0x4b4
+  __TEXT.__objc_methname: 0x900d
   __TEXT.__objc_classname: 0x6af
-  __TEXT.__cstring: 0x14ae
-  __TEXT.__objc_methtype: 0x1ede
-  __TEXT.__gcc_except_tab: 0x794
-  __TEXT.__oslogstring: 0x2cf4
+  __TEXT.__cstring: 0x169e
+  __TEXT.__objc_methtype: 0x1f39
+  __TEXT.__gcc_except_tab: 0x7ec
+  __TEXT.__oslogstring: 0x2ee4
   __TEXT.__swift5_typeref: 0x2c6
   __TEXT.__swift5_capture: 0x128
   __TEXT.__constg_swiftt: 0x2e4

   __TEXT.__swift_as_cont: 0x34
   __TEXT.__swift5_assocty: 0x28
   __TEXT.__swift5_proto: 0x10
-  __TEXT.__unwind_info: 0xc38
+  __TEXT.__unwind_info: 0xc88
   __TEXT.__eh_frame: 0x3d0
-  __DATA_CONST.__const: 0x1120
-  __DATA_CONST.__cfstring: 0x9e0
+  __DATA_CONST.__const: 0x1190
+  __DATA_CONST.__cfstring: 0xb80
   __DATA_CONST.__objc_classlist: 0xc0
   __DATA_CONST.__objc_protolist: 0xd8
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x20
   __DATA_CONST.__objc_superrefs: 0x70
-  __DATA_CONST.__objc_arraydata: 0x70
-  __DATA_CONST.__objc_arrayobj: 0x18
+  __DATA_CONST.__objc_arraydata: 0x90
+  __DATA_CONST.__objc_arrayobj: 0x48
   __DATA_CONST.__objc_intobj: 0x90
-  __DATA_CONST.__auth_got: 0x778
-  __DATA_CONST.__got: 0x668
+  __DATA_CONST.__auth_got: 0x798
+  __DATA_CONST.__got: 0x6a8
   __DATA_CONST.__auth_ptr: 0xf8
-  __DATA.__objc_const: 0x3718
-  __DATA.__objc_selrefs: 0x23a8
-  __DATA.__objc_ivar: 0x1e4
+  __DATA.__objc_const: 0x37b0
+  __DATA.__objc_selrefs: 0x2478
+  __DATA.__objc_ivar: 0x1f0
   __DATA.__objc_data: 0x998
   __DATA.__data: 0xc88
-  __DATA.__bss: 0x270
+  __DATA.__bss: 0x280
   - /System/Library/Frameworks/Contacts.framework/Contacts
   - /System/Library/Frameworks/ContactsUI.framework/ContactsUI
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 882890CF-8F99-36BF-9F03-5EA7A620CAB1
-  Functions: 1074
-  Symbols:   483
-  CStrings:  1934
+  UUID: AD1D6F98-6E8F-3A02-9F17-6AC8643E8483
+  Functions: 1091
+  Symbols:   495
+  CStrings:  1987
 
Symbols:
+ _IMBalloonBundleIdentifierAskTo
+ _IMBalloonBundleIdentifierLegacyAskToBuy
+ _IMBalloonPluginIdentifierIsReplyable
+ _IMIsRunningInMessages
+ _OBJC_CLASS_$_IMFeatureFlags
+ _OBJC_CLASS_$_IMLockdownManager
+ _OBJC_CLASS_$_IMTapToRadarDraft
+ _UIContentSizeCategoryExtraLarge
+ _UIFontTextStyleCaption1
+ _kCACornerCurveContinuous
+ _objc_retain_x9
+ _os_unfair_lock_lock
+ _os_unfair_lock_unlock
- _CGRectInset
CStrings:
+ "Encountered a message that can't be displayed"
+ "I Didn't Try"
+ "LiveBubble. Deferring remote view creation until on window. messageGUID: %@"
+ "LiveBubble. On window; retrying deferred remote view creation. messageGUID: %@"
+ "LiveBubble. Requesting remote view controller from extension for messageGUID: %@"
+ "LiveBubble. remoteProxy nil breakdown — remoteVC: %@ requestUUID: %@ hostContext: %@ auxConnection: %@"
+ "Mac"
+ "Message %{public}@ (balloonBundleID %{public}@) has an undecodable payload (%{private}lu bytes)"
+ "Messages"
+ "Messages found a message extension payload that could not be decoded. This radar was filed automatically.\n\nMessage GUID: %@\nBalloon bundle ID: %@\nPayload data: %lu bytes\nIs from me: %@\n\nRelated: rdar://185230399"
+ "POLL_UNAVAILABLE"
+ "Q24@0:8@16"
+ "Serious Bug"
+ "Staging app item as %@ in place of %@"
+ "T@\"NSString\",C,N,V_stagingPluginIdentifierOverride"
+ "T@\"UILabel\",&,N,V_unavailableLabel"
+ "Tap to file a radar"
+ "[Auto Capture] Undecodable message extension payload detected"
+ "_addRemoteViewControllerAndConfigureExtension %@ firstResponder: %@"
+ "_applyStagingPluginIdentifierOverride:toPayload:"
+ "_maxAppMessageURLengthForPluginIdentifier:"
+ "_needsRemoteViewCreationOnWindow"
+ "_preferredFontForTextStyle:maximumContentSizeCategory:"
+ "_reportUndecodablePluginPayloadIfNeeded"
+ "_shouldApplyMoveToWindowDeferral"
+ "_stageAppItem:replyingToMessage:skipShelf:completionHandler:"
+ "_stagePayload:skipShelf:completion:"
+ "_stagingPluginIdentifierOverride"
+ "_substituteNamesInAppItem:"
+ "_takeStagingPluginIdentifierOverride"
+ "_unavailableLabel"
+ "balloonTailInsets"
+ "com.apple.DiagnosticExtensions.IMDiagnosticExtension"
+ "com.apple.MobileSMS.UndecodablePluginPayload"
+ "didMoveToWindow"
+ "firstResponder"
+ "iMessageAppIconSizeSquare"
+ "iPad"
+ "iPhone"
+ "isAppleCashRepliesEnabled"
+ "isValidCustomAcknowledgementPayload:pluginIdentifier:"
+ "isValidMessagePayload:pluginIdentifier:"
+ "liveViewDidMoveToWindow:"
+ "originalPluginBundleID"
+ "pollsEntryViewCornerRadius"
+ "secondaryLabelColor"
+ "setCornerCurve:"
+ "setStagingPluginIdentifierOverride:"
+ "setThreadReferenceBalloonBundleID:"
+ "setThreadReferenceMessageGUID:"
+ "setUnavailableLabel:"
+ "sharedFeatureFlags"
+ "stageAppItem:replyingToMessage:skipShelf:completionHandler:"
+ "stagingPluginIdentifierOverride"
+ "submitAndOpenTapToRadarWithNotificationIdentifier:notificationTitle:notificationBody:draftTitle:problemDescription:attachments:deviceClasses:classification:reproducibility:diagnosticExtensionIdentifiers:rateLimitInterval:rateLimitKeySuffix:maxPostsPerInterval:version:"
+ "unavailableLabel"
+ "v44@0:8@\"MSMessage\"16@\"MSMessage\"24B32@?<v@?B@\"NSError\">36"
+ "v44@0:8@16@24B32@?36"
- "_addRemoteViewControllerAndConfigureExtension %@"
- "_maxAppMessageURLength"
- "isValidCustomAcknowledgementPayload:"
- "isValidMessagePayload:"
- "pluginBalloonInsetsForMessageFromMe:"
```
