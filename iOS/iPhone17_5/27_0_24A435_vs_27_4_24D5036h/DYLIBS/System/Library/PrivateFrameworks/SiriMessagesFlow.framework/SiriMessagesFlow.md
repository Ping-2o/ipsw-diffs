## SiriMessagesFlow

> `/System/Library/PrivateFrameworks/SiriMessagesFlow.framework/SiriMessagesFlow`

```diff

-3600.47.22.11.2
-  __TEXT.__text: 0x39826c
+3615.1.2.0.0
+  __TEXT.__text: 0x39efb8
   __TEXT.__objc_methlist: 0x304
-  __TEXT.__const: 0x147d4
-  __TEXT.__constg_swiftt: 0xd31c
-  __TEXT.__swift5_typeref: 0x6bb9
+  __TEXT.__const: 0x148f4
+  __TEXT.__constg_swiftt: 0xd3f4
+  __TEXT.__swift5_typeref: 0x6c19
   __TEXT.__swift5_builtin: 0x320
-  __TEXT.__swift5_reflstr: 0x848b
+  __TEXT.__swift5_reflstr: 0x84fb
   __TEXT.__swift5_assocty: 0x1100
-  __TEXT.__cstring: 0x8b53
-  __TEXT.__swift5_fieldmd: 0x9c50
+  __TEXT.__cstring: 0x8c03
+  __TEXT.__swift5_fieldmd: 0x9efc
   __TEXT.__swift5_proto: 0xb24
   __TEXT.__swift5_types: 0x6a4
-  __TEXT.__oslogstring: 0x2638f
-  __TEXT.__swift5_capture: 0x4928
-  __TEXT.__swift_as_entry: 0x10c8
-  __TEXT.__swift_as_ret: 0x1614
-  __TEXT.__swift_as_cont: 0x1e88
+  __TEXT.__oslogstring: 0x26a3f
+  __TEXT.__swift5_capture: 0x4578
+  __TEXT.__swift_as_entry: 0x10d8
+  __TEXT.__swift_as_ret: 0x1658
+  __TEXT.__swift_as_cont: 0x1ef4
   __TEXT.__swift5_protos: 0x15c
   __TEXT.__swift5_mpenum: 0xb0
-  __TEXT.__unwind_info: 0xc6a8
-  __TEXT.__eh_frame: 0x25240
+  __TEXT.__unwind_info: 0xcc58
+  __TEXT.__eh_frame: 0x25a38
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_classlist: 0x588
   __DATA_CONST.__objc_protolist: 0xf0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x15e8
+  __DATA_CONST.__objc_selrefs: 0x1610
   __DATA_CONST.__objc_protorefs: 0x78
   __DATA_CONST.__got: 0x0
-  __AUTH_CONST.__const: 0x153e1
-  __AUTH_CONST.__objc_const: 0xc550
-  __AUTH_CONST.__auth_got: 0x47f8
+  __AUTH_CONST.__const: 0x14ae1
+  __AUTH_CONST.__objc_const: 0xc590
+  __AUTH_CONST.__auth_got: 0x48c8
   __AUTH.__objc_data: 0x1ff8
-  __AUTH.__data: 0x11d90
-  __DATA.__data: 0x4b60
+  __AUTH.__data: 0x11e90
+  __DATA.__data: 0x4bd0
   __DATA.__bss: 0x12e00
   __DATA.__common: 0xb40
   __DATA_DIRTY.__data: 0x88
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
+  - /System/Library/Frameworks/AppIntents.framework/AppIntents
   - /System/Library/Frameworks/Contacts.framework/Contacts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreMedia.framework/CoreMedia

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 3D6C2768-2C79-3C24-9BFE-363B9B6900E4
-  Functions: 18365
-  Symbols:   3861
-  CStrings:  3091
+  UUID: BC4BF5EA-A3DE-3528-B3C5-2DD2C0BC02CB
+  Functions: 18443
+  Symbols:   3871
+  CStrings:  3116
 
Symbols:
+ _OBJC_CLASS_$_SAUIHideSiriOverlay
+ _OUTLINED_FUNCTION_651
+ _OUTLINED_FUNCTION_652
+ _OUTLINED_FUNCTION_653
+ _OUTLINED_FUNCTION_654
+ ___swift_closure_destructor.16Tm
+ ___swift_closure_destructor.41Tm
+ ___swift_get_extra_inhabitant_index.201Tm
+ ___swift_get_extra_inhabitant_index.84Tm
+ ___swift_store_extra_inhabitant_index.202Tm
+ ___swift_store_extra_inhabitant_index.85Tm
+ _symbolic So19NSMutableDictionaryCSg
+ _symbolic _____Sg 10AppIntents12IntentPersonV
+ _symbolic _____Sg 10Foundation6LocaleV6ScriptV
+ _symbolic _____Sg 12SiriOntology9UsoEntityC
+ _symbolic _____Sg 18AppIntentsServices0A20IntentPerformOptionsV
+ _symbolic _____Sg 20SiriMessagesUICommon13SnippetLayoutO
+ _symbolic _____Sg 20SiriMessagesUICommon25UpdateMessageDraftSnippetV
+ _symbolic _____ySo17INSpeakableStringCSgG s23_ContiguousArrayStorageC
+ _symbolic _____ySo19NSMutableDictionaryCSgG s23_ContiguousArrayStorageC
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 10AppIntents12IntentPersonV
+ _symbolic _____y_____SgG s23_ContiguousArrayStorageC 12SiriOntology9UsoEntityC
- ___swift_closure_destructor.117Tm
- ___swift_closure_destructor.20Tm
- ___swift_closure_destructor.39Tm
- ___swift_closure_destructor.64Tm
- ___swift_get_extra_inhabitant_index.198Tm
- ___swift_get_extra_inhabitant_index.81Tm
- ___swift_store_extra_inhabitant_index.199Tm
- ___swift_store_extra_inhabitant_index.82Tm
- _symbolic SaySo29AFSiriUserNotificationSummaryCG
- _symbolic SaySo8INPersonCGIegr_
- _symbolic _____ 20SiriMessagesUICommon12DirectButtonO
- _symbolic _____Sg 18AppIntentsServices0bC0O14InterfaceIdiomO
CStrings:
+ "#EditMessageFlow intent for %s already includes a message identifier, sending it to the app without filling one from the sent message context"
+ "#EditMessageFlow sent message context belongs to %s, not requested app %s"
+ "#EditMessageFlow sent message context for %s has no message identifier"
+ "#FirstTurnReadingDialogGenerator CAT link generation failed: %@"
+ "#SearchForMessagesFlow executeAppIntent on conversation: %s"
+ "#SearchForMessagesFlow failed %@"
+ "#SendMessageBaseFlowStrategy: appended SAUIHideSiriOverlay to manifest"
+ "#SendMessageBaseFlowStrategy: set additionalCommands to SAUIHideSiriOverlay"
+ "#SendMessageConfirmIntentFlowStrategy Siri AI enabled, sending a new snippet instead of updating in place"
+ "#SendMessageConfirmIntentFlowStrategy completed app intent"
+ "#SendMessageConfirmIntentFlowStrategy performing open conversation app intent"
+ "#SendMessageConfirmIntentFlowStrategy returning output for home with identifier for persons : %s"
+ "#SendMessageConfirmIntentFlowStrategy: Error while awaiting final value from execution: %@"
+ "#SendMessageConfirmIntentFlowStrategy: awaiting final value from execution"
+ "#SendMessageHandleIntentFlowStrategy snippet has no renderable content, falling back to printed dialog"
+ "#UnsendMessagesFlow intent for %s already includes message identifiers, sending them to the app without filling them from the sent message context"
+ "#UnsendMessagesFlow sent message context for %s has no message identifiers"
+ "#UnsendMessagesFlow: Sent message context belongs to %s, not requested app %s"
+ "SendMessage#ConfirmEmojiTapback"
+ "SendMessage#MessageScheduled"
+ "SendSupportCheck# Unsupported request because screenshots are not allowed on this device"
+ "com.apple.InputUI"
+ "editMessage"
+ "repeatAssociatedEntitiesData"
+ "skipAssociatedEntitiesData"
```
