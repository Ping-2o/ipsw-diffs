## SiriUIActivation

> `/System/Library/PrivateFrameworks/SiriUIActivation.framework/SiriUIActivation`

```diff

-3600.55.37.11.4
-  __TEXT.__text: 0x2f470
-  __TEXT.__objc_methlist: 0x26e8
-  __TEXT.__const: 0x8dc
-  __TEXT.__gcc_except_tab: 0x6d0
-  __TEXT.__cstring: 0x4c5b
-  __TEXT.__oslogstring: 0x4e2b
+3615.1.2.0.0
+  __TEXT.__text: 0x30474
+  __TEXT.__objc_methlist: 0x2780
+  __TEXT.__const: 0x8ec
+  __TEXT.__gcc_except_tab: 0x73c
+  __TEXT.__cstring: 0x4f0b
+  __TEXT.__oslogstring: 0x52eb
   __TEXT.__swift5_typeref: 0x51e
   __TEXT.__constg_swiftt: 0x468
   __TEXT.__swift5_reflstr: 0x342

   __TEXT.__swift_as_entry: 0x3c
   __TEXT.__swift_as_ret: 0x40
   __TEXT.__swift_as_cont: 0x34
-  __TEXT.__unwind_info: 0xde0
+  __TEXT.__unwind_info: 0xe38
   __TEXT.__eh_frame: 0x668
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xc08
+  __DATA_CONST.__const: 0xc58
   __DATA_CONST.__objc_classlist: 0x80
   __DATA_CONST.__objc_protolist: 0x108
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1fe8
+  __DATA_CONST.__objc_selrefs: 0x2098
   __DATA_CONST.__objc_protorefs: 0x68
-  __DATA_CONST.__objc_superrefs: 0x48
+  __DATA_CONST.__objc_superrefs: 0x50
   __DATA_CONST.__objc_arraydata: 0x20
-  __DATA_CONST.__got: 0x5d0
+  __DATA_CONST.__got: 0x5e8
   __AUTH_CONST.__const: 0xd40
-  __AUTH_CONST.__cfstring: 0x8e0
-  __AUTH_CONST.__objc_const: 0x2938
+  __AUTH_CONST.__cfstring: 0x920
+  __AUTH_CONST.__objc_const: 0x2990
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__objc_intobj: 0x30
-  __AUTH_CONST.__auth_got: 0xab0
+  __AUTH_CONST.__auth_got: 0xab8
   __AUTH.__objc_data: 0x268
   __AUTH.__data: 0xf0
-  __DATA.__objc_ivar: 0x1bc
+  __DATA.__objc_ivar: 0x1c4
   __DATA.__data: 0xa10
   __DATA.__bss: 0x280
   __DATA.__common: 0x18

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: DF04FFC0-4577-346A-9705-45032737C3A3
-  Functions: 1077
-  Symbols:   1659
-  CStrings:  623
+  UUID: D8D9A1AA-1F95-3F42-8B60-92207F0B4E71
+  Functions: 1097
+  Symbols:   1689
+  CStrings:  648
 
Symbols:
+ -[SASUICampoSessionCoordinator initWithResumptionGracePeriod:]
+ -[SASUICampoSessionCoordinator init]
+ -[SASUICampoSessionCoordinator resumptionGracePeriod]
+ -[SiriPresentationViewController _isForPreprocessedCarPlayBannerTap:newSiriRequestOptions:]
+ -[SiriPresentationViewController _performAfterSAEAvailabilityIsCurrentForSiriSetup:]
+ -[SiriPresentationViewController _presentSiriForSiriSetup]
+ -[SiriPresentationViewController _shouldPresentEffectsForRequestOptions:]
+ -[SiriPresentationViewController _updateSnippetWantsDisplayTransition:]
+ -[SiriPresentationViewController noteWillBeginTearDownForDismissalReason:withOriginalDismissalOptions:]
+ -[SiriPresentationViewController setSnippetWantsDisplayTransition:]
+ -[SiriPresentationViewController willTransitionToDisplayIdentity:]
+ -[SiriPresentationViewController(SUIC) _shouldPrewarmEdgeLight]
+ GCC_except_table103
+ GCC_except_table108
+ GCC_except_table111
+ GCC_except_table12
+ GCC_except_table123
+ GCC_except_table124
+ GCC_except_table125
+ GCC_except_table136
+ GCC_except_table138
+ GCC_except_table140
+ GCC_except_table142
+ GCC_except_table144
+ GCC_except_table150
+ GCC_except_table159
+ GCC_except_table179
+ GCC_except_table198
+ GCC_except_table200
+ GCC_except_table222
+ GCC_except_table224
+ GCC_except_table225
+ GCC_except_table233
+ GCC_except_table234
+ GCC_except_table25
+ GCC_except_table254
+ GCC_except_table280
+ GCC_except_table281
+ GCC_except_table289
+ GCC_except_table291
+ GCC_except_table301
+ GCC_except_table309
+ GCC_except_table316
+ GCC_except_table318
+ GCC_except_table320
+ GCC_except_table328
+ GCC_except_table39
+ GCC_except_table46
+ GCC_except_table48
+ GCC_except_table56
+ GCC_except_table61
+ GCC_except_table64
+ GCC_except_table66
+ GCC_except_table67
+ GCC_except_table77
+ GCC_except_table80
+ GCC_except_table85
+ GCC_except_table96
+ GCC_except_table98
+ _AFSystemAssistantExperienceAvailabilityDidChangeNotificationName
+ _OBJC_CLASS_$_NSOperationQueue
+ _OBJC_CLASS_$_SISchemaUEICarPlayBannerPreprocessedTapped
+ _OBJC_IVAR_$_SASUICampoSessionCoordinator._resumptionGracePeriod
+ _OBJC_IVAR_$_SiriPresentationViewController._snippetWantsDisplayTransition
+ _SiriUIDeviceIsV68
+ ___58-[SiriPresentationViewController _presentSiriForSiriSetup]_block_invoke
+ ___66-[SiriPresentationViewController willTransitionToDisplayIdentity:]_block_invoke
+ ___67-[SiriPresentationViewController setSnippetWantsDisplayTransition:]_block_invoke
+ ___84-[SiriPresentationViewController _performAfterSAEAvailabilityIsCurrentForSiriSetup:]_block_invoke
+ ___84-[SiriPresentationViewController _performAfterSAEAvailabilityIsCurrentForSiriSetup:]_block_invoke_2
+ ___Block_byref_object_copy_
+ ___Block_byref_object_dispose_
+ ___block_descriptor_40_e8_32bs_e24_v16?0"NSNotification"8ls32l8
+ ___block_descriptor_64_e8_32s40bs48r56r_e5_v8?0lr48l8s32l8r56l8s40l8
+ ___block_descriptor_65_e8_32s40s48s56w_e20_v20?0B8"NSError"12lw56l8s32l8s40l8s48l8
- GCC_except_table104
- GCC_except_table106
- GCC_except_table118
- GCC_except_table119
- GCC_except_table120
- GCC_except_table126
- GCC_except_table13
- GCC_except_table130
- GCC_except_table133
- GCC_except_table137
- GCC_except_table139
- GCC_except_table145
- GCC_except_table154
- GCC_except_table169
- GCC_except_table193
- GCC_except_table195
- GCC_except_table217
- GCC_except_table219
- GCC_except_table220
- GCC_except_table228
- GCC_except_table229
- GCC_except_table23
- GCC_except_table249
- GCC_except_table275
- GCC_except_table276
- GCC_except_table283
- GCC_except_table300
- GCC_except_table302
- GCC_except_table304
- GCC_except_table312
- GCC_except_table33
- GCC_except_table43
- GCC_except_table45
- GCC_except_table52
- GCC_except_table57
- GCC_except_table59
- GCC_except_table60
- GCC_except_table62
- GCC_except_table72
- GCC_except_table73
- GCC_except_table81
- GCC_except_table90
- GCC_except_table92
- GCC_except_table99
- ___block_descriptor_49_e8_32s40w_e20_v20?0B8"NSError"12lw40l8s32l8
CStrings:
+ "%s #Campo Resumption grace period is %f seconds"
+ "%s #Preprocessing #CarPlay emitting preprocessed banner tapped event."
+ "%s #Preprocessing #CarPlay isForPreprocessedCarPlayBannerTap %d"
+ "%s #activation #carPlay #carDnd #eyesFree isForStark: %@, carDNDStatus: %@, eyesFree: %@, supportsCarPlayVehicleData: %@, carOwnsMainAudio: %@, carOwnsCommunication: %@"
+ "%s #activation #odeonProxy Not stopping requests for Odeon voice trigger"
+ "%s #activation #quickTypeGate presentation requested for quick type gesture while on lock screen -> allowing while unlocked"
+ "%s #activation #quickTypeGate presentation requested for quick type gesture while on lock screen -> rejecting due to passcode lock"
+ "%s #activation #quickTypeGate skipping preheating for quick type-to-Siri gesture since device doesn't support FaceID or is not on lock screen"
+ "%s #activation Siri setup: SAE availability cache is not current, waiting for update before presenting"
+ "%s #activation Siri setup: presenting with saeAvailable: %d"
+ "%s #displayTransition Ignoring snippetWantsDisplayTransition YES with no Siri view controller"
+ "%s #displayTransition No Siri view controller, ignoring display transition"
+ "%s #displayTransition Snippet doesn't need display transition, dismissing Siri"
+ "%s #displayTransition Snippet wants display transition, notifying Siri"
+ "%s #displayTransition Updating snippetWantsDisplayTransition to %d"
+ "%s SiriPresentationViewController #activation hint glow was never promoted by an earlier request; presenting effects"
+ "-[SASUICampoSessionCoordinator initWithResumptionGracePeriod:]"
+ "-[SiriPresentationViewController _isForPreprocessedCarPlayBannerTap:newSiriRequestOptions:]"
+ "-[SiriPresentationViewController _performAfterSAEAvailabilityIsCurrentForSiriSetup:]"
+ "-[SiriPresentationViewController _performAfterSAEAvailabilityIsCurrentForSiriSetup:]_block_invoke"
+ "-[SiriPresentationViewController _shouldPresentEffectsForRequestOptions:]"
+ "-[SiriPresentationViewController _startRequestWithOptions:]_block_invoke_2"
+ "-[SiriPresentationViewController _updateSnippetWantsDisplayTransition:]"
+ "-[SiriPresentationViewController willTransitionToDisplayIdentity:]_block_invoke"
+ "com.apple.campo"
+ "sessionResumptionTimeout"
+ "v16@?0@\"NSNotification\"8"
- "%s #activation #carPlay #carDnd #eyesFree isForStark: %@, carDNDStatus: %@, eyesFree: %@, supportsCarPlayVehicleData: %@, carOwnsMainAudio: %@"
- "%s #activation #quickTypeGate skipping preheating for quick type-to-Siri gesture since device is iPad or not on lock screen"
```
