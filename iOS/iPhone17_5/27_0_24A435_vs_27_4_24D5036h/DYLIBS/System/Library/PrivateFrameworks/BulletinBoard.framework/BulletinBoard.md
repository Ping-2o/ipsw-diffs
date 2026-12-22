## BulletinBoard

> `/System/Library/PrivateFrameworks/BulletinBoard.framework/BulletinBoard`

```diff

-955.0.0.0.0
-  __TEXT.__text: 0x786f0
-  __TEXT.__objc_methlist: 0x862c
-  __TEXT.__const: 0x188
-  __TEXT.__cstring: 0x6426
-  __TEXT.__gcc_except_tab: 0x9b8
-  __TEXT.__oslogstring: 0x65f7
+955.3.9.200.0
+  __TEXT.__text: 0x7ef40
+  __TEXT.__objc_methlist: 0x88b4
+  __TEXT.__const: 0x1c0
+  __TEXT.__cstring: 0x6ea0
+  __TEXT.__gcc_except_tab: 0xa30
+  __TEXT.__oslogstring: 0x6aca
   __TEXT.__dlopen_cstrs: 0x19c
-  __TEXT.__unwind_info: 0x20b0
+  __TEXT.__unwind_info: 0x2188
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2038
-  __DATA_CONST.__objc_classlist: 0x278
+  __DATA_CONST.__const: 0x21d0
+  __DATA_CONST.__objc_classlist: 0x280
   __DATA_CONST.__objc_catlist: 0x28
-  __DATA_CONST.__objc_protolist: 0x128
+  __DATA_CONST.__objc_protolist: 0x138
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3fc0
+  __DATA_CONST.__objc_selrefs: 0x41b8
   __DATA_CONST.__objc_protorefs: 0x68
   __DATA_CONST.__objc_superrefs: 0x210
-  __DATA_CONST.__objc_arraydata: 0x170
-  __DATA_CONST.__got: 0x5b8
-  __AUTH_CONST.__const: 0xae0
-  __AUTH_CONST.__cfstring: 0x6be0
-  __AUTH_CONST.__objc_const: 0x107b8
-  __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__objc_intobj: 0xd8
+  __DATA_CONST.__objc_arraydata: 0x190
+  __DATA_CONST.__got: 0x650
+  __AUTH_CONST.__const: 0xb40
+  __AUTH_CONST.__cfstring: 0x7a00
+  __AUTH_CONST.__objc_const: 0x10d70
+  __AUTH_CONST.__objc_arrayobj: 0x48
+  __AUTH_CONST.__objc_intobj: 0x108
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__auth_got: 0x0
-  __DATA.__objc_ivar: 0x8c4
-  __DATA.__data: 0xe00
-  __DATA.__bss: 0x88
-  __DATA_DIRTY.__objc_data: 0x18b0
+  __DATA.__objc_ivar: 0x8e0
+  __DATA.__data: 0xec0
+  __DATA.__bss: 0xa0
+  __DATA_DIRTY.__objc_data: 0x1900
   __DATA_DIRTY.__data: 0x14
-  __DATA_DIRTY.__bss: 0x1a8
+  __DATA_DIRTY.__bss: 0x1c8
   __DATA_DIRTY.__common: 0x70
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices

   - /System/Library/PrivateFrameworks/BaseBoard.framework/BaseBoard
   - /System/Library/PrivateFrameworks/BiomeStreams.framework/BiomeStreams
   - /System/Library/PrivateFrameworks/Categories.framework/Categories
+  - /System/Library/PrivateFrameworks/CoreAnalytics.framework/CoreAnalytics
   - /System/Library/PrivateFrameworks/CrashReporterSupport.framework/CrashReporterSupport
   - /System/Library/PrivateFrameworks/DoNotDisturb.framework/DoNotDisturb
   - /System/Library/PrivateFrameworks/FrontBoardServices.framework/FrontBoardServices

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 5B4E4952-7A5F-317D-A251-9935E75FF111
-  Functions: 3365
-  Symbols:   5172
-  CStrings:  1431
+  UUID: 210BAC62-CCE7-3204-978A-7EC6658C2029
+  Functions: 3438
+  Symbols:   5298
+  CStrings:  1560
 
Symbols:
+ +[BBSettingsAnalytics _appRowDimensionKeys]
+ +[BBSettingsAnalytics _appRowPayloadForSection:archetype:isDeliveredQuietly:]
+ +[BBSettingsAnalytics _categoryCountsWithSilenced:categoryIndexBySectionID:]
+ +[BBSettingsAnalytics _consumeSnapshotGateWithDefaults:atDate:]
+ +[BBSettingsAnalytics _deviceSnapshotPayloadWithSectionInfo:rawSectionInfo:bulletinCountsBySectionID:globalSettings:]
+ +[BBSettingsAnalytics _deviceSnapshotPayloadWithSectionInfo:rawSectionInfo:bulletinCountsBySectionID:globalSettings:archetypeBySectionID:deliveredQuietlyBySectionID:]
+ +[BBSettingsAnalytics _emitSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:categoriesByBundleID:error:]
+ +[BBSettingsAnalytics _explicitChoiceCountsWithRawSectionInfo:]
+ +[BBSettingsAnalytics _groupedAppRows:minimumAppsPerCell:]
+ +[BBSettingsAnalytics _isEventUsed:]
+ +[BBSettingsAnalytics _sendEvent:payload:]
+ +[BBSettingsAnalytics _sendSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:]
+ +[BBSettingsAnalytics _shouldDiscardBulletinCountsAtDate:lastSentDate:]
+ +[BBSettingsAnalytics _shouldSendSnapshotAtDate:lastSentDate:]
+ +[BBSettingsAnalytics _topicRowPayloadForTopic:parentAllowsNotifications:]
+ +[BBSettingsAnalytics _volumeBucketForCount:]
+ +[BBSettingsAnalytics isCollectingAnySettingsEvent]
+ +[BBSettingsAnalytics sendDeviceSnapshotIfNeededWithSectionInfo:rawSectionInfo:bulletinCountsBySectionID:globalSettings:defaults:]
+ +[BBSettingsAnalytics shouldDiscardBulletinCountsWithDefaults:]
+ +[BBSettingsAnalytics shouldSendDeviceSnapshotWithDefaults:]
+ -[BBSectionInfo _applyDestinationCapabilities:]
+ -[BBSectionInfo _applyUserSettingsFromSectionInfo:]
+ -[BBSectionInfo _userSettingsCopyForSectionID:]
+ -[BBSectionInfo hasEverBeenUserChanged]
+ -[BBSectionInfo lastSettingChangeDate]
+ -[BBSectionInfo lastSettingSource]
+ -[BBSectionInfo setHasEverBeenUserChanged:]
+ -[BBSectionInfo setLastSettingChangeDate:]
+ -[BBSectionInfo setLastSettingSource:]
+ -[BBServer _carPlayAppPolicyShowsNotificationsForSectionID:]
+ -[BBServer _copySectionSettingsFromSectionID:toSectionID:destinationCapabilities:]
+ -[BBServer _inferredSettingSourceForCurrentConnection]
+ -[BBServer _isCarPlaySessionConnected]
+ -[BBServer _isV68Device]
+ -[BBServer _queue_sendSettingsAnalyticsIfNeeded]
+ -[BBServer _resumeConnectionWhenRunning:]
+ -[BBServer _setSectionInfo:forSectionID:source:]
+ -[BBServer _setSectionInfoNoteSettingsChanged:forSectionID:source:]
+ -[BBServer copySectionSettingsFromSectionID:toSectionID:destinationCapabilities:withHandler:]
+ -[BBServer sessionDidConnect:]
+ -[BBServer sessionDidDisconnect:]
+ -[BBServer setSectionInfo:forSectionID:source:withHandler:]
+ -[BBSettingsGateway copySectionSettingsFromSectionID:toSectionID:destinationCapabilities:withCompletion:]
+ -[BBSettingsGateway setSectionInfo:forSectionID:source:]
+ GCC_except_table104
+ GCC_except_table113
+ GCC_except_table122
+ GCC_except_table131
+ GCC_except_table140
+ GCC_except_table149
+ GCC_except_table163
+ GCC_except_table165
+ GCC_except_table167
+ GCC_except_table169
+ GCC_except_table171
+ GCC_except_table173
+ GCC_except_table175
+ GCC_except_table177
+ GCC_except_table179
+ GCC_except_table211
+ GCC_except_table220
+ GCC_except_table221
+ GCC_except_table24
+ GCC_except_table360
+ GCC_except_table82
+ GCC_except_table93
+ GCC_except_table95
+ _AnalyticsIsEventUsed
+ _AnalyticsSendEvent
+ _BBBulletinContentTypeActiveCall
+ _BBSettingsAnalyticsCategoryFromIdentifier
+ _BBSettingsAnalyticsChangeWindowDays
+ _BBSettingsAnalyticsShouldCountSection
+ _CTCategoryIdentifierCreativity
+ _CTCategoryIdentifierEducation
+ _CTCategoryIdentifierEntertainment
+ _CTCategoryIdentifierGames
+ _CTCategoryIdentifierHealthAndFitness
+ _CTCategoryIdentifierOther
+ _CTCategoryIdentifierProductivity
+ _CTCategoryIdentifierReadingAndReference
+ _CTCategoryIdentifierShoppingAndFood
+ _CTCategoryIdentifierSocialNetworking
+ _CTCategoryIdentifierSystemBlockable
+ _CTCategoryIdentifierSystemHidden
+ _CTCategoryIdentifierSystemUnblockable
+ _CTCategoryIdentifierTravel
+ _CTCategoryIdentifierUtilities
+ _CarKitLibrary
+ _MGGetProductType
+ _NSCalendarIdentifierGregorian
+ _OBJC_CLASS_$_BBSettingsAnalytics
+ _OBJC_CLASS_$_LSBundleRecord
+ _OBJC_IVAR_$_BBSectionInfo._hasEverBeenUserChanged
+ _OBJC_IVAR_$_BBSectionInfo._lastSettingChangeDate
+ _OBJC_IVAR_$_BBSectionInfo._lastSettingSource
+ _OBJC_IVAR_$_BBServer._bulletinCountsBySectionID
+ _OBJC_IVAR_$_BBServer._carPlayAppPolicyEvaluator
+ _OBJC_IVAR_$_BBServer._carPlaySessionConnected
+ _OBJC_IVAR_$_BBServer._carPlaySessionStatus
+ _OBJC_METACLASS_$_BBSettingsAnalytics
+ __OBJC_$_CLASS_METHODS_BBSettingsAnalytics
+ __OBJC_$_PROP_LIST_BBAnalyticsSnapshotGate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_BBAnalyticsSnapshotGate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_CARSessionObserving
+ __OBJC_$_PROTOCOL_METHOD_TYPES_BBAnalyticsSnapshotGate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CARSessionObserving
+ __OBJC_$_PROTOCOL_REFS_BBAnalyticsSnapshotGate
+ __OBJC_$_PROTOCOL_REFS_CARSessionObserving
+ __OBJC_CLASS_PROTOCOLS_$_BBBulletinBoardDefaults
+ __OBJC_CLASS_RO_$_BBSettingsAnalytics
+ __OBJC_LABEL_PROTOCOL_$_BBAnalyticsSnapshotGate
+ __OBJC_LABEL_PROTOCOL_$_CARSessionObserving
+ __OBJC_METACLASS_RO_$_BBSettingsAnalytics
+ __OBJC_PROTOCOL_$_BBAnalyticsSnapshotGate
+ __OBJC_PROTOCOL_$_CARSessionObserving
+ ___105-[BBSettingsGateway copySectionSettingsFromSectionID:toSectionID:destinationCapabilities:withCompletion:]_block_invoke
+ ___105-[BBSettingsGateway copySectionSettingsFromSectionID:toSectionID:destinationCapabilities:withCompletion:]_block_invoke_2
+ ___156+[BBSettingsAnalytics _sendSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:]_block_invoke
+ ___156+[BBSettingsAnalytics _sendSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:]_block_invoke_2
+ ___183+[BBSettingsAnalytics _emitSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:categoriesByBundleID:error:]_block_invoke
+ ___183+[BBSettingsAnalytics _emitSnapshotWithBasePayload:silencedBySectionID:appRowSectionIDs:appRowPayloads:topicRowSectionIDs:topicRowPayloads:deviceEventUsed:categoriesByBundleID:error:]_block_invoke_2
+ ___30-[BBServer sessionDidConnect:]_block_invoke
+ ___33-[BBServer sessionDidDisconnect:]_block_invoke
+ ___41-[BBServer _resumeConnectionWhenRunning:]_block_invoke
+ ___54-[BBServer _inferredSettingSourceForCurrentConnection]_block_invoke
+ ___56-[BBSettingsGateway setSectionInfo:forSectionID:source:]_block_invoke
+ ___59-[BBServer setSectionInfo:forSectionID:source:withHandler:]_block_invoke
+ ___62+[BBSettingsAnalytics _shouldSendSnapshotAtDate:lastSentDate:]_block_invoke
+ ___93-[BBServer copySectionSettingsFromSectionID:toSectionID:destinationCapabilities:withHandler:]_block_invoke
+ ___block_descriptor_105_e8_32s40s48s56s64s72s80s88r_e34_v24?0"NSDictionary"8"NSError"16ls32l8r88l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___block_descriptor_41_e8_32bs_e5_v8?0ls32l8
+ ___block_descriptor_48_e8_32s40bs_e8_v12?0B8ls40l8s32l8
+ ___block_descriptor_48_e8_32s40s_e36_v32?0"NSMutableDictionary"8Q16^B24ls32l8s40l8
+ ___block_descriptor_56_e8_32s40s48bs_e17_v16?0"NSError"8ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48bs_e8_v12?0B8ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s_e36_v32?0"NSMutableDictionary"8Q16^B24ls32l8s40l8
+ ___block_descriptor_72_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_97_e8_32s40s48s56s64s72s80s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___getCARSessionStatusClass_block_invoke
+ ___getCRCarPlayAppDeclarationClass_block_invoke
+ ___getCRCarPlayAppPolicyEvaluatorClass_block_invoke
+ __inferredSettingSourceForCurrentConnection.onceToken
+ __inferredSettingSourceForCurrentConnection.userFacingClients
+ __shouldSendSnapshotAtDate:lastSentDate:.calendar
+ __shouldSendSnapshotAtDate:lastSentDate:.calendarOnce
+ _getCARSessionStatusClass.softClass
+ _getCRCarPlayAppDeclarationClass.softClass
+ _getCRCarPlayAppPolicyEvaluatorClass.softClass
- -[BBServer _addSuspendedConnection:]
- GCC_except_table106
- GCC_except_table115
- GCC_except_table124
- GCC_except_table133
- GCC_except_table142
- GCC_except_table151
- GCC_except_table156
- GCC_except_table160
- GCC_except_table162
- GCC_except_table164
- GCC_except_table166
- GCC_except_table168
- GCC_except_table170
- GCC_except_table172
- GCC_except_table203
- GCC_except_table208
- GCC_except_table209
- GCC_except_table86
- GCC_except_table88
- GCC_except_table97
- ___36-[BBServer _addSuspendedConnection:]_block_invoke
- ___52-[BBServer setSectionInfo:forSectionID:withHandler:]_block_invoke
CStrings:
+ "%@=%@;"
+ "BBBulletinContentTypeActiveCall"
+ "BBLastAnalyticsSnapshotDate"
+ "BBServer: CarPlay app policy suppresses car feed for bulletin %{public}@ in section %{public}@"
+ "BBSettingsAnalytics: Category lookup completion ran more than once, ignoring the repeat"
+ "BBSettingsAnalytics: Category lookup failed, reporting without categories: %{public}@"
+ "BBSettingsAnalytics: Emitting daily notification settings snapshot"
+ "BBSettingsAnalytics: No archetype recorded for a counted section, reporting it as NeverAsked"
+ "CARSessionStatus"
+ "CRCarPlayAppDeclaration"
+ "CRCarPlayAppPolicyEvaluator"
+ "CarPlay session did connect: %{public}@"
+ "CarPlay session did disconnect: %{public}@"
+ "Class getCARSessionStatusClass(void)_block_invoke"
+ "Class getCRCarPlayAppDeclarationClass(void)_block_invoke"
+ "Class getCRCarPlayAppPolicyEvaluatorClass(void)_block_invoke"
+ "Communication"
+ "Configured section settings for data provider %{public}@"
+ "Copying section settings from %{public}@ to %{public}@ [ destinationCapabilities: 0x%lx ]"
+ "Data provider <%{public}@> performed settings migration."
+ "Leisure"
+ "Not copying section settings from %{public}@ to %{public}@, no saved section info for the source"
+ "Not copying section settings, invalid section IDs: '%{public}@' -> '%{public}@'"
+ "Other"
+ "System"
+ "Utility"
+ "[%{public}@] %{public}@: read from disk"
+ "[%{public}@] Copied section settings from %{public}@ [ success: %{BOOL}d ]"
+ "[%{public}@] Copying section settings from %{public}@"
+ "[%{public}@] Copying section settings from %{public}@ failed with error %{public}@"
+ "[%{public}@] Not applying user settings for subsection %{public}@, no matching subsection"
+ "archetype"
+ "category"
+ "com.apple."
+ "com.apple.NotificationsSettingsExtension"
+ "com.apple.Preferences"
+ "com.apple.usernotifications.settings.appConfiguration"
+ "com.apple.usernotifications.settings.deviceSnapshot"
+ "com.apple.usernotifications.settings.topicConfiguration"
+ "daysSinceLastSettingChangeBucket"
+ "effectiveGlobalHighlightsSetting"
+ "effectiveGlobalSummarizationSetting"
+ "hasEverBeenUserChanged"
+ "isDeliveredQuietly"
+ "isFirstParty"
+ "isSuppressedResidual"
+ "lastAnalyticsSnapshotDate"
+ "lastSettingChangeDate"
+ "lastSettingSource"
+ "numAlertsOff"
+ "numAlertsOffAmongAllowed"
+ "numAlertsSupportedAmongAllowed"
+ "numAllowed"
+ "numAnnounceOff"
+ "numApps"
+ "numAppsSuper"
+ "numArchetypeDeliveredQuietly"
+ "numArchetypeFullyOn"
+ "numArchetypeNeverAsked"
+ "numArchetypeNotificationsOff"
+ "numArchetypePartiallySuppressed"
+ "numArchetypeSummaryRouted"
+ "numAuthorized"
+ "numBadgesOff"
+ "numBadgesOffAmongAllowed"
+ "numBadgesSupportedAmongAllowed"
+ "numChangedLast%luDays"
+ "numCriticalAlertEnabled"
+ "numDeliveredQuietly"
+ "numDenied"
+ "numEverChangedByUser"
+ "numExplicitAnnounceOff"
+ "numExplicitInScheduledSummary"
+ "numExplicitPreviewsNever"
+ "numExplicitPrioritizationOff"
+ "numExplicitSummarizationOff"
+ "numGroupingOff"
+ "numHighVolumeApps"
+ "numInScheduledSummary"
+ "numLastChangedByRemote"
+ "numLastChangedBySystem"
+ "numLastChangedByUnknown"
+ "numLastChangedByUser"
+ "numLockScreenOff"
+ "numLockScreenOffAmongAllowed"
+ "numLockScreenSupportedAmongAllowed"
+ "numLowVolumeApps"
+ "numManaged"
+ "numNotDetermined"
+ "numNotificationCenterOff"
+ "numNotificationCenterOffAmongAllowed"
+ "numNotificationCenterSupportedAmongAllowed"
+ "numNotificationsOff"
+ "numOffAndLastChangedByUser"
+ "numPreviewsNever"
+ "numPrioritizationNotSupported"
+ "numPrioritizationOff"
+ "numProvisional"
+ "numRestricted"
+ "numScheduledDeliveryTimes"
+ "numSections"
+ "numSilencedAmongHighVolume"
+ "numSilencedAmongLowVolume"
+ "numSilencedSuper"
+ "numSoundsOff"
+ "numSoundsOffAmongAllowed"
+ "numSoundsSupportedAmongAllowed"
+ "numSubsections"
+ "numSubsectionsInheriting"
+ "numSubsectionsMutedExplicitly"
+ "numSummarizationNotSupported"
+ "numSummarizationOff"
+ "numSuppressedCells"
+ "numTemporary"
+ "numTimeSensitiveOff"
+ "numTimeSensitiveOffAmongAllowed"
+ "numTimeSensitiveSupportedAmongAllowed"
+ "numUserConfiguredTimeSensitive"
+ "numWithAnyExplicitChoice"
+ "numWithChangeDate"
+ "numWithSubsections"
+ "parentAllowsNotifications"
+ "parentCategory"
+ "storedContentPreviewSetting"
+ "storedPrioritizationSetting"
+ "storedScheduledDeliverySetting"
+ "storedSummarizationSetting"
+ "usesManagedSettings"
+ "v32@?0@\"NSMutableDictionary\"8Q16^B24"
```
