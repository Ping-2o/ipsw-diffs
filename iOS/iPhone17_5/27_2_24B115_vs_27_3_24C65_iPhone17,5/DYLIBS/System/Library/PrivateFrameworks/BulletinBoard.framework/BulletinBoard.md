## BulletinBoard

> `/System/Library/PrivateFrameworks/BulletinBoard.framework/BulletinBoard`

```diff

-955.2.2.0.0
-  __TEXT.__text: 0x7e13c
-  __TEXT.__objc_methlist: 0x87e4
+955.3.9.200.0
+  __TEXT.__text: 0x7ef40
+  __TEXT.__objc_methlist: 0x88b4
   __TEXT.__const: 0x1c0
-  __TEXT.__cstring: 0x6d92
-  __TEXT.__gcc_except_tab: 0x9b8
-  __TEXT.__oslogstring: 0x68c9
+  __TEXT.__cstring: 0x6ea0
+  __TEXT.__gcc_except_tab: 0xa30
+  __TEXT.__oslogstring: 0x6aca
   __TEXT.__dlopen_cstrs: 0x19c
-  __TEXT.__unwind_info: 0x2130
+  __TEXT.__unwind_info: 0x2188
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x21a0
+  __DATA_CONST.__const: 0x21d0
   __DATA_CONST.__objc_classlist: 0x280
   __DATA_CONST.__objc_catlist: 0x28
-  __DATA_CONST.__objc_protolist: 0x130
+  __DATA_CONST.__objc_protolist: 0x138
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x40f8
+  __DATA_CONST.__objc_selrefs: 0x41b8
   __DATA_CONST.__objc_protorefs: 0x68
   __DATA_CONST.__objc_superrefs: 0x210
   __DATA_CONST.__objc_arraydata: 0x190
-  __DATA_CONST.__got: 0x648
+  __DATA_CONST.__got: 0x650
   __AUTH_CONST.__const: 0xb40
-  __AUTH_CONST.__cfstring: 0x79e0
-  __AUTH_CONST.__objc_const: 0x10cc8
+  __AUTH_CONST.__cfstring: 0x7a00
+  __AUTH_CONST.__objc_const: 0x10d70
   __AUTH_CONST.__objc_arrayobj: 0x48
   __AUTH_CONST.__objc_intobj: 0x108
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__auth_got: 0x0
-  __DATA.__objc_ivar: 0x8d4
-  __DATA.__data: 0xe60
-  __DATA.__bss: 0x88
+  __DATA.__objc_ivar: 0x8e0
+  __DATA.__data: 0xec0
+  __DATA.__bss: 0xa0
   __DATA_DIRTY.__objc_data: 0x1900
   __DATA_DIRTY.__data: 0x14
   __DATA_DIRTY.__bss: 0x1c8

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 3416
-  Symbols:   5262
-  CStrings:  1545
+  Functions: 3438
+  Symbols:   5298
+  CStrings:  1560
 
Symbols:
+ +[BBSettingsAnalytics _consumeSnapshotGateWithDefaults:atDate:]
+ +[BBSettingsAnalytics _deviceSnapshotPayloadWithSectionInfo:rawSectionInfo:bulletinCountsBySectionID:globalSettings:archetypeBySectionID:deliveredQuietlyBySectionID:]
+ +[BBSettingsAnalytics _emitSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:categoriesByBundleID:error:]
+ +[BBSettingsAnalytics _isEventUsed:]
+ +[BBSettingsAnalytics _sendEvent:payload:]
+ +[BBSettingsAnalytics _sendSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:]
+ +[BBSettingsAnalytics _shouldDiscardBulletinCountsAtDate:lastSentDate:]
+ +[BBSettingsAnalytics shouldDiscardBulletinCountsWithDefaults:]
+ -[BBServer _carPlayAppPolicyShowsNotificationsForSectionID:]
+ -[BBServer _isCarPlaySessionConnected]
+ -[BBServer _isV68Device]
+ -[BBServer _resumeConnectionWhenRunning:]
+ -[BBServer sessionDidConnect:]
+ -[BBServer sessionDidDisconnect:]
+ GCC_except_table179
+ GCC_except_table211
+ GCC_except_table220
+ GCC_except_table221
+ GCC_except_table24
+ GCC_except_table360
+ GCC_except_table75
+ GCC_except_table93
+ _BBBulletinContentTypeActiveCall
+ _CarKitLibrary
+ _MGGetProductType
+ _OBJC_IVAR_$_BBServer._carPlayAppPolicyEvaluator
+ _OBJC_IVAR_$_BBServer._carPlaySessionConnected
+ _OBJC_IVAR_$_BBServer._carPlaySessionStatus
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_CARSessionObserving
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CARSessionObserving
+ __OBJC_$_PROTOCOL_REFS_CARSessionObserving
+ __OBJC_LABEL_PROTOCOL_$_CARSessionObserving
+ __OBJC_PROTOCOL_$_CARSessionObserving
+ ___156+[BBSettingsAnalytics _sendSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:]_block_invoke
+ ___156+[BBSettingsAnalytics _sendSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:]_block_invoke_2
+ ___183+[BBSettingsAnalytics _emitSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:categoriesByBundleID:error:]_block_invoke
+ ___183+[BBSettingsAnalytics _emitSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:categoriesByBundleID:error:]_block_invoke_2
+ ___30-[BBServer sessionDidConnect:]_block_invoke
+ ___33-[BBServer sessionDidDisconnect:]_block_invoke
+ ___41-[BBServer _resumeConnectionWhenRunning:]_block_invoke
+ ___block_descriptor_105_e8_32s40s48s56s64s72s80s88r_e34_v24?0"NSDictionary"8"NSError"16ls32l8r88l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___block_descriptor_56_e8_32s40s_e36_v32?0"NSMutableDictionary"8Q16^B24ls32l8s40l8
+ ___getCARSessionStatusClass_block_invoke
+ ___getCRCarPlayAppDeclarationClass_block_invoke
+ ___getCRCarPlayAppPolicyEvaluatorClass_block_invoke
+ _getCARSessionStatusClass.softClass
+ _getCRCarPlayAppDeclarationClass.softClass
+ _getCRCarPlayAppPolicyEvaluatorClass.softClass
- +[BBSettingsAnalytics _sendSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:defaults:]
- -[BBServer _addSuspendedConnection:]
- GCC_except_table161
- GCC_except_table208
- GCC_except_table213
- GCC_except_table214
- GCC_except_table91
- _BBSettingsAnalyticsArchetypeForSection
- ___165+[BBSettingsAnalytics _sendSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:defaults:]_block_invoke
- ___165+[BBSettingsAnalytics _sendSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:defaults:]_block_invoke_2
- ___36-[BBServer _addSuspendedConnection:]_block_invoke
- ___block_descriptor_89_e8_32s40s48s56s64s72s_e34_v24?0"NSDictionary"8"NSError"16ls32l8s40l8s48l8s56l8s64l8s72l8
CStrings:
+ "BBBulletinContentTypeActiveCall"
+ "BBServer: CarPlay app policy suppresses car feed for bulletin %{public}@ in section %{public}@"
+ "BBSettingsAnalytics: Category lookup completion ran more than once, ignoring the repeat"
+ "BBSettingsAnalytics: No archetype recorded for a counted section, reporting it as NeverAsked"
+ "CARSessionStatus"
+ "CRCarPlayAppDeclaration"
+ "CRCarPlayAppPolicyEvaluator"
+ "CarPlay session did connect: %{public}@"
+ "CarPlay session did disconnect: %{public}@"
+ "Class getCARSessionStatusClass(void)_block_invoke"
+ "Class getCRCarPlayAppDeclarationClass(void)_block_invoke"
+ "Class getCRCarPlayAppPolicyEvaluatorClass(void)_block_invoke"
+ "Configured section settings for data provider %{public}@"
+ "Data provider <%{public}@> performed settings migration."
+ "[%{public}@] %{public}@: read from disk"
```
