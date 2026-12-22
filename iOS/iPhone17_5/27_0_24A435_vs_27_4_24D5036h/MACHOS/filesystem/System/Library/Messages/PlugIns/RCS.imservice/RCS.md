## RCS

> `/System/Library/Messages/PlugIns/RCS.imservice/RCS`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_types`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift5_mpenum`
- `__TEXT.__swift5_protos`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`

```diff

-1491.100.1.2.25
-  __TEXT.__text: 0x1119e8
-  __TEXT.__auth_stubs: 0x1fe0
-  __TEXT.__objc_stubs: 0x5980
-  __TEXT.__objc_methlist: 0x9c0
-  __TEXT.__const: 0x6448
+1491.400.2.0.0
+  __TEXT.__text: 0x112648
+  __TEXT.__auth_stubs: 0x1ff0
+  __TEXT.__objc_stubs: 0x59e0
+  __TEXT.__objc_methlist: 0x9a8
+  __TEXT.__const: 0x6440
   __TEXT.__objc_classname: 0x49f
-  __TEXT.__objc_methtype: 0x14ef
-  __TEXT.__swift5_typeref: 0x2243
-  __TEXT.__constg_swiftt: 0x2454
+  __TEXT.__objc_methtype: 0x149b
+  __TEXT.__swift5_typeref: 0x223d
+  __TEXT.__constg_swiftt: 0x248c
   __TEXT.__swift5_builtin: 0x1e0
-  __TEXT.__swift5_reflstr: 0x16c4
+  __TEXT.__swift5_reflstr: 0x171a
   __TEXT.__swift5_assocty: 0x310
-  __TEXT.__oslogstring: 0x6a98
-  __TEXT.__swift5_fieldmd: 0x1a50
-  __TEXT.__swift5_proto: 0x354
+  __TEXT.__oslogstring: 0x6cf8
+  __TEXT.__swift5_fieldmd: 0x1a8c
+  __TEXT.__swift5_proto: 0x358
   __TEXT.__swift5_types: 0x1e8
-  __TEXT.__swift_as_entry: 0x2c0
+  __TEXT.__swift_as_entry: 0x2c4
   __TEXT.__swift_as_ret: 0x340
-  __TEXT.__swift_as_cont: 0x9b0
-  __TEXT.__swift5_capture: 0xcc8
-  __TEXT.__cstring: 0x2913
+  __TEXT.__swift_as_cont: 0x8e4
+  __TEXT.__swift5_capture: 0xce0
+  __TEXT.__cstring: 0x29e3
   __TEXT.__swift5_mpenum: 0xd4
-  __TEXT.__objc_methname: 0x6163
+  __TEXT.__objc_methname: 0x6263
   __TEXT.__swift5_protos: 0x54
-  __TEXT.__unwind_info: 0x3c28
-  __TEXT.__eh_frame: 0xa9d8
+  __TEXT.__unwind_info: 0x3b10
+  __TEXT.__eh_frame: 0xa4f0
   __DATA_CONST.__const: 0x50e0
   __DATA_CONST.__objc_classlist: 0xa8
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x70
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x38
-  __DATA_CONST.__auth_got: 0xff8
-  __DATA_CONST.__got: 0x9d0
-  __DATA_CONST.__auth_ptr: 0x1588
-  __DATA.__objc_const: 0x23b8
-  __DATA.__objc_selrefs: 0x1958
-  __DATA.__objc_data: 0x6a8
-  __DATA.__data: 0x3cd8
-  __DATA.__bss: 0x5480
-  __DATA.__common: 0xe8
+  __DATA_CONST.__auth_got: 0x1000
+  __DATA_CONST.__got: 0x9e0
+  __DATA_CONST.__auth_ptr: 0x1598
+  __DATA.__objc_const: 0x23b0
+  __DATA.__objc_selrefs: 0x1970
+  __DATA.__objc_data: 0x6b8
+  __DATA.__data: 0x3d40
+  __DATA.__bss: 0x5500
+  __DATA.__common: 0xf0
   - /System/Library/Frameworks/Contacts.framework/Contacts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreTelephony.framework/CoreTelephony

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 375151BF-69BE-3DC0-BC36-414B8CFE31F6
-  Functions: 3898
-  Symbols:   493
-  CStrings:  1693
+  UUID: 36D7C6F1-A2DB-3A3C-A753-AC5B4DC9F1AC
+  Functions: 3857
+  Symbols:   491
+  CStrings:  1708
 
Symbols:
+ _IMSupportsRCSRelayTypingIndicators
- _IDSRegistrationPropertySupportsRBMChatBot
- _IMDCreateIMMessageItemFromIMDMessageRecordRef
- _objc_release_x10
CStrings:
+ "@32@0:8@16@24"
+ "Discarding metric submissions for messageGUID %s since isDelivered is %{bool}d"
+ "Error while sending message %s: %s"
+ "Failed to build message %s with error %@"
+ "Not firing ABC, isDelivered:%{bool}d, fzError: %u)"
+ "Not relaying cancel typing indicator -- messageGUID: %s, chatGUID: %s, shouldRelay: %{bool}d, supportsRCSRelayTypingIndicators: %{bool}d."
+ "Not relaying typing indicator -- messageGUID: %s, chatGUID: %s, supportsRCSRelayTypingIndicators: %{bool}d."
+ "RCSIgnoreRelayTypingIndicatorsCapability"
+ "Relaying cancelled typing indicator for %s"
+ "Relaying typing indicator for %s"
+ "Required capabilities to relay received message: %s"
+ "badChatIdentifier"
+ "cleanupFailedBuildForParts:"
+ "createIMMessageItemFromIMDMessageRecordRef:inputHandleString:useAttachmentCache:"
+ "didReceiveError:forMessageID:forceError:submitMetric:"
+ "failedToDecryptMessageHasInvalidEncryption"
+ "generatePreviewForTransfer:attachmentPath:balloonBundleID:senderContext:senderID:replaceExistingPreview:completionBlock:"
+ "isRCSRelayTypingIndicatorsEnabled"
+ "messageStatus"
+ "recipientHandleNotFound"
+ "requiredRelayCapabilitiesForMessage:chat:"
+ "sendDuration"
+ "supports-rcs-relay-typing-indicators"
+ "v24@0:8@\"NSArray\"16"
+ "v24@0:8@?<v@?@\"IMMessageItem\"B@\"NSArray\">16"
+ "v28@?0@\"IMMessageItem\"8B16@\"NSArray\"20"
- "Error while sending message %s, %@"
- "cleanupFailedBuildWithError:forParts:"
- "didReceiveError:forMessageID:forceError:"
- "generatePreviewForTransfer:attachmentPath:balloonBundleID:senderContext:senderID:completionBlock:"
- "maxChatParticipantsForContext:"
- "q24@0:8@\"IMServiceReachabilityContext\"16"
- "q24@0:8@16"
- "v24@0:8@?<v@?@\"IMMessageItem\"B@\"NSArray\"I>16"
- "v28@0:8I16@\"NSArray\"20"
- "v28@0:8I16@20"
- "v32@?0@\"IMMessageItem\"8B16@\"NSArray\"20I28"
```
