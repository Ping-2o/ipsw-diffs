## SiriUIFoundation

> `/System/Library/PrivateFrameworks/SiriUIFoundation.framework/SiriUIFoundation`

```diff

-3600.55.37.11.4
-  __TEXT.__text: 0x9195c
-  __TEXT.__objc_methlist: 0x4748
-  __TEXT.__const: 0x387c
-  __TEXT.__cstring: 0x6676
-  __TEXT.__oslogstring: 0x6fab
-  __TEXT.__gcc_except_tab: 0x984
+3615.1.2.0.0
+  __TEXT.__text: 0x9374c
+  __TEXT.__objc_methlist: 0x4890
+  __TEXT.__const: 0x38fc
+  __TEXT.__cstring: 0x6846
+  __TEXT.__oslogstring: 0x70bb
+  __TEXT.__gcc_except_tab: 0xa28
   __TEXT.__ustring: 0x22
   __TEXT.__dlopen_cstrs: 0x58
-  __TEXT.__swift5_typeref: 0x1594
-  __TEXT.__swift5_capture: 0x734
+  __TEXT.__swift5_typeref: 0x15ba
+  __TEXT.__swift5_capture: 0x78c
   __TEXT.__constg_swiftt: 0x14d4
-  __TEXT.__swift5_reflstr: 0x10fa
-  __TEXT.__swift5_fieldmd: 0xf7c
+  __TEXT.__swift5_reflstr: 0x116a
+  __TEXT.__swift5_fieldmd: 0xfb8
   __TEXT.__swift5_builtin: 0x64
   __TEXT.__swift5_proto: 0x254
   __TEXT.__swift5_types: 0x130
-  __TEXT.__swift_as_entry: 0xe8
+  __TEXT.__swift_as_entry: 0xec
   __TEXT.__swift_as_ret: 0xfc
-  __TEXT.__swift_as_cont: 0x180
+  __TEXT.__swift_as_cont: 0x194
   __TEXT.__swift5_protos: 0x28
-  __TEXT.__swift5_assocty: 0x228
   __TEXT.__swift5_mpenum: 0x1c
-  __TEXT.__unwind_info: 0x2738
-  __TEXT.__eh_frame: 0x23c8
+  __TEXT.__swift5_assocty: 0x228
+  __TEXT.__unwind_info: 0x27f0
+  __TEXT.__eh_frame: 0x24a0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x19b0
-  __DATA_CONST.__objc_classlist: 0x330
+  __DATA_CONST.__const: 0x19d8
+  __DATA_CONST.__objc_classlist: 0x340
   __DATA_CONST.__objc_catlist: 0x160
   __DATA_CONST.__objc_protolist: 0x160
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2fa8
+  __DATA_CONST.__objc_selrefs: 0x30b8
   __DATA_CONST.__objc_protorefs: 0x78
-  __DATA_CONST.__objc_superrefs: 0x178
+  __DATA_CONST.__objc_superrefs: 0x188
   __DATA_CONST.__objc_arraydata: 0x30
-  __DATA_CONST.__got: 0xa98
-  __AUTH_CONST.__const: 0x3aa1
-  __AUTH_CONST.__cfstring: 0x23c0
-  __AUTH_CONST.__objc_const: 0x9080
+  __DATA_CONST.__got: 0xab0
+  __AUTH_CONST.__const: 0x3b41
+  __AUTH_CONST.__cfstring: 0x2420
+  __AUTH_CONST.__objc_const: 0x92e0
   __AUTH_CONST.__objc_intobj: 0x120
   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0xf40
-  __AUTH.__objc_data: 0x1170
+  __AUTH_CONST.__auth_got: 0xf28
+  __AUTH.__objc_data: 0x1210
   __AUTH.__data: 0xc28
-  __DATA.__objc_ivar: 0x438
-  __DATA.__data: 0x1750
+  __DATA.__objc_ivar: 0x454
+  __DATA.__data: 0x1738
   __DATA.__bss: 0x4670
   __DATA.__common: 0x48
   __DATA_DIRTY.__objc_data: 0xf48

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 5E7A98A7-46D0-368D-AAE1-7A1B03082B98
-  Functions: 3376
-  Symbols:   3746
-  CStrings:  1129
+  UUID: 3DDAFC98-DC8D-3F38-ACD8-44277DFB4055
+  Functions: 3424
+  Symbols:   3806
+  CStrings:  1149
 
Symbols:
+ +[SRUIFIntelligenceFlowFeatureFlag(SWEFeatureFlags) isAnnounceCampoEnabled]
+ +[SRUIFIntelligenceFlowFeatureFlag(SWEFeatureFlags) isDashboardCampoEnabled]
+ +[SRUIFIntelligenceFlowFeatureFlag(SWEFeatureFlags) isIntercomPlannerToolsEnabled]
+ +[SRUIFSiriFeatureFlag(SWEFeatureFlags) isContinuousConversationHomepodEnabled]
+ +[SRUIFSiriUIFeatureFlag(SWEFeatureFlags) isDisplayTransitionCallEnabled]
+ -[SRUIFInstrumentationManager _isLoggableLinkTappedURL:]
+ -[SRUIFInstrumentationManager _weblinkMetadataForDetails:]
+ -[SRUIFInstrumentationManager emitLinkTappedWithType:isPersonalEntity:opensExternally:URL:]
+ -[SRUIFInstrumentationManager emitLinkTappedWithType:isPersonalEntity:opensExternally:details:]
+ -[SRUIFInstrumentationManager emitResponseScrolledWithReachedLastLine:]
+ -[SRUIFLinkTapDetails .cxx_destruct]
+ -[SRUIFLinkTapDetails URL]
+ -[SRUIFLinkTapDetails initWithURL:weblink:]
+ -[SRUIFLinkTapDetails weblink]
+ -[SRUIFLocalization _localizedStringIfAvailableForLanguageCode:key:]
+ -[SRUIFLocalization localizedStringIfAvailableWithSiriLanguageForKey:]
+ -[SRUIFUIBridgeClient _considerTTSPrewarmForProgressUpdate:]
+ -[SRUIFUIBridgeClient _discardPendingTTSPrewarmWithReason:]
+ -[SRUIFUIBridgeClient _firePendingTTSPrewarmIfThinking:]
+ -[SRUIFUIBridgeClient discardPendingTTSPrewarm]
+ -[SRUIFUIBridgeClient scheduleTTSPrewarm:]
+ -[SRUIFWeblinkTapDetails .cxx_destruct]
+ -[SRUIFWeblinkTapDetails initWithPosition:openSource:]
+ -[SRUIFWeblinkTapDetails openSource]
+ -[SRUIFWeblinkTapDetails position]
+ GCC_except_table106
+ GCC_except_table108
+ GCC_except_table110
+ GCC_except_table117
+ _AFIsHomePod
+ _AFIsHorseman
+ _OBJC_CLASS_$_SISchemaUEIResponseScrolled
+ _OBJC_CLASS_$_SISchemaUEIWeblinkMetadata
+ _OBJC_CLASS_$_SRUIFLinkTapDetails
+ _OBJC_CLASS_$_SRUIFWeblinkTapDetails
+ _OBJC_IVAR_$_SRUIFAceCommandRecords._recordsQueue
+ _OBJC_IVAR_$_SRUIFLinkTapDetails._URL
+ _OBJC_IVAR_$_SRUIFLinkTapDetails._weblink
+ _OBJC_IVAR_$_SRUIFUIBridgeClient._pendingTTSPrewarm
+ _OBJC_IVAR_$_SRUIFUIBridgeClient._ttsPrewarmLock
+ _OBJC_IVAR_$_SRUIFWeblinkTapDetails._openSource
+ _OBJC_IVAR_$_SRUIFWeblinkTapDetails._position
+ _OBJC_METACLASS_$_SRUIFLinkTapDetails
+ _OBJC_METACLASS_$_SRUIFWeblinkTapDetails
+ __OBJC_$_INSTANCE_METHODS_SRUIFLinkTapDetails
+ __OBJC_$_INSTANCE_METHODS_SRUIFWeblinkTapDetails
+ __OBJC_$_INSTANCE_VARIABLES_SRUIFLinkTapDetails
+ __OBJC_$_INSTANCE_VARIABLES_SRUIFWeblinkTapDetails
+ __OBJC_$_PROP_LIST_SRUIFLinkTapDetails
+ __OBJC_$_PROP_LIST_SRUIFWeblinkTapDetails
+ __OBJC_CLASS_RO_$_SRUIFLinkTapDetails
+ __OBJC_CLASS_RO_$_SRUIFWeblinkTapDetails
+ __OBJC_METACLASS_RO_$_SRUIFLinkTapDetails
+ __OBJC_METACLASS_RO_$_SRUIFWeblinkTapDetails
+ ___47-[SRUIFAceCommandRecords _recordForAceCommand:]_block_invoke
+ ___51-[SRUIFAceCommandRecords aceCommandWithIdentifier:]_block_invoke
+ ___56-[SRUIFAceCommandRecords registerAceCommand:completion:]_block_invoke
+ ___71-[SRUIFInstrumentationManager emitResponseScrolledWithReachedLastLine:]_block_invoke
+ ___95-[SRUIFInstrumentationManager emitLinkTappedWithType:isPersonalEntity:opensExternally:details:]_block_invoke
+ ___block_descriptor_49_e8_32s40bs_e5_v8?0ls40l8s32l8
+ ___block_descriptor_56_e8_32s40s48r_e5_v8?0lr48l8s32l8s40l8
+ ___block_descriptor_70_e8_32s40s48w_e5_v8?0lw48l8s32l8s40l8
+ ___block_descriptor_72_e8_32s40s48s56bs64r_e5_v8?0ls32l8s40l8s48l8s56l8r64l8
+ ___swift_closure_destructor.64Tm
+ __dispatch_queue_attr_concurrent
+ _dispatch_barrier_sync
+ _symbolic ScCySb______pG s5ErrorP
+ _symbolic So8NSStringC
+ _symbolic So8NSStringCSg
- GCC_except_table102
- GCC_except_table104
- GCC_except_table111
- ___87-[SRUIFInstrumentationManager emitLinkTappedWithType:isPersonalEntity:opensExternally:]_block_invoke
- ___block_descriptor_48_e8_32s40s_e48_v32?0"NSString"8"SRUIFAceCommandRecord"16^B24ls32l8s40l8
- ___block_descriptor_49_e8_32bs40w_e5_v8?0lw40l8s32l8
- ___block_descriptor_61_e8_32s40w_e5_v8?0lw40l8s32l8
- ___swift_closure_destructor.57Tm
- _symbolic _____Sg 18AppIntentsServices0bC0O14InterfaceIdiomO
CStrings:
+ "%s #aceCommandRecord Ace command was previously marked as succeeded. Ignoring request to increment completed actions."
+ "%s #ttsprewarm deferral disabled, prewarming now"
+ "%s #ttsprewarm dropped: %s"
+ "%s #ttsprewarm fired at thinking"
+ "%s #ttsprewarm scheduled (replaced pending: %d)"
+ "-[SRUIFAceCommandRecords registerAceCommand:completion:]_block_invoke"
+ "-[SRUIFLocalization _localizedStringIfAvailableForLanguageCode:key:]"
+ "-[SRUIFUIBridgeClient _discardPendingTTSPrewarmWithReason:]"
+ "-[SRUIFUIBridgeClient _firePendingTTSPrewarmIfThinking:]"
+ "-[SRUIFUIBridgeClient scheduleTTSPrewarm:]"
+ "AnnounceCampo"
+ "DashboardCampo"
+ "IntercomPlannerTools"
+ "Siri ended"
+ "SiriTTSPrewarmDeferralDisabled"
+ "com.apple.siriui.SRUIFAceCommandRecords"
+ "continuous_conversation_homepod"
+ "display_transition_call"
+ "http"
+ "https"
+ "request ended"
+ "requestSpeech(_:dialogPhase:)"
- "-[SRUIFLocalization localizedStringForLanguageCode:key:]"
- "v32@?0@\"NSString\"8@\"SRUIFAceCommandRecord\"16^B24"
```
