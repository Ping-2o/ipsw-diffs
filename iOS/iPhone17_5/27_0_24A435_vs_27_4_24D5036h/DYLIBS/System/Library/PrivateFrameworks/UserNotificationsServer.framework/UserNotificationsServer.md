## UserNotificationsServer

> `/System/Library/PrivateFrameworks/UserNotificationsServer.framework/UserNotificationsServer`

```diff

-720.0.0.0.0
-  __TEXT.__text: 0x3c3c0
-  __TEXT.__objc_methlist: 0x24d4
-  __TEXT.__const: 0x4e4
-  __TEXT.__gcc_except_tab: 0x654
-  __TEXT.__cstring: 0x16b8
-  __TEXT.__oslogstring: 0x6865
+720.4.4.0.0
+  __TEXT.__text: 0x3d338
+  __TEXT.__objc_methlist: 0x250c
+  __TEXT.__const: 0x514
+  __TEXT.__gcc_except_tab: 0x65c
+  __TEXT.__cstring: 0x1808
+  __TEXT.__oslogstring: 0x6a45
   __TEXT.__constg_swiftt: 0x278
   __TEXT.__swift5_typeref: 0x43c
   __TEXT.__swift5_capture: 0x12c

   __TEXT.__swift_as_entry: 0xc
   __TEXT.__swift_as_ret: 0xc
   __TEXT.__swift_as_cont: 0xc
-  __TEXT.__unwind_info: 0xdf8
+  __TEXT.__unwind_info: 0xe30
   __TEXT.__eh_frame: 0x270
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x12b0
+  __DATA_CONST.__const: 0x1330
   __DATA_CONST.__objc_classlist: 0x108
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0x110
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2c10
+  __DATA_CONST.__objc_selrefs: 0x2c48
   __DATA_CONST.__objc_protorefs: 0x30
   __DATA_CONST.__objc_superrefs: 0x90
   __DATA_CONST.__objc_arraydata: 0x8
-  __DATA_CONST.__got: 0x988
-  __AUTH_CONST.__const: 0x778
-  __AUTH_CONST.__cfstring: 0xdc0
-  __AUTH_CONST.__objc_const: 0x5f28
+  __DATA_CONST.__got: 0x998
+  __AUTH_CONST.__const: 0x7b8
+  __AUTH_CONST.__cfstring: 0xee0
+  __AUTH_CONST.__objc_const: 0x5f30
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0xa30
-  __AUTH.__objc_data: 0x170
+  __AUTH_CONST.__auth_got: 0xa38
+  __AUTH.__objc_data: 0x120
   __AUTH.__data: 0x98
   __DATA.__objc_ivar: 0x23c
   __DATA.__data: 0xcd0
   __DATA.__bss: 0x1
   __DATA.__common: 0x18
-  __DATA_DIRTY.__objc_data: 0x7d0
+  __DATA_DIRTY.__objc_data: 0x820
   __DATA_DIRTY.__data: 0x5a8
   __DATA_DIRTY.__bss: 0xf0
   __DATA_DIRTY.__common: 0x30

   - /System/Library/PrivateFrameworks/BulletinBoard.framework/BulletinBoard
   - /System/Library/PrivateFrameworks/CarKit.framework/CarKit
   - /System/Library/PrivateFrameworks/ClipServices.framework/ClipServices
+  - /System/Library/PrivateFrameworks/CoreAnalytics.framework/CoreAnalytics
   - /System/Library/PrivateFrameworks/DuetActivityScheduler.framework/DuetActivityScheduler
   - /System/Library/PrivateFrameworks/FrontBoardServices.framework/FrontBoardServices
   - /System/Library/PrivateFrameworks/ManagedConfiguration.framework/ManagedConfiguration

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: E5E2F963-0956-3851-BE00-A5A2E9B47BB0
-  Functions: 1138
-  Symbols:   2035
-  CStrings:  527
+  UUID: AA08CFC7-7305-3D57-A025-3EFF27033FD5
+  Functions: 1153
+  Symbols:   2058
+  CStrings:  543
 
Symbols:
+ -[UNSDefaultDataProviderFactory _queue_setCriticalAlertAuthorization:forNotificationSourceDescription:settingSource:completionHandler:]
+ -[UNSDefaultDataProviderFactory _queue_setSectionInfo:forBundleIdentifier:settingSource:]
+ -[UNSDefaultDataProviderFactory _queue_updateSettingsWithAuthorizationStatus:options:scheduledDeliveryEnabled:expirationDate:lastUserGrantDate:forNotificationSourceDescription:settingSource:completionHandler:]
+ -[UNSDefaultDataProviderFactory _queue_updateSettingsWithAuthorizationStatus:options:scheduledDeliveryEnabled:forNotificationSourceDescription:settingSource:completionHandler:]
+ -[UNSDefaultDataProviderFactory requestAuthorizationStatus:withOptions:scheduledDeliveryEnabled:expirationDate:lastUserGrantDate:forNotificationSourceDescription:settingSource:completionHandler:]
+ -[UNSDefaultDataProviderFactory requestAuthorizationStatus:withOptions:scheduledDeliveryEnabled:forNotificationSourceDescription:settingSource:completionHandler:]
+ -[UNSDefaultDataProviderFactory setCriticalAlertAuthorization:forNotificationSourceDescription:settingSource:completionHandler:]
+ -[UNSDefaultDataProviderFactory updateAuthorizationWithOptions:scheduledDeliveryEnabled:forNotificationSourceDescription:settingSource:completionHandler:]
+ -[UNSNotificationAuthorizationService _queue_requestAuthorizationWithOptions:requestedOptions:forNotificationSourceDescription:withExpirationDate:completionHandler:]
+ -[UNSNotificationSettingsService copyNotificationSettingsFromSourceIdentifier:toSourceIdentifier:withCompletionHandler:]
+ -[UNSSettingsGateway copySectionSettingsFromSectionID:toSectionID:destinationCapabilities:withCompletion:]
+ -[UNSSettingsGateway setSectionInfo:forSectionID:source:]
+ -[UNSUserNotificationServerSettingsConnectionListener copyNotificationSettingsFromSourceIdentifier:toSourceIdentifier:withCompletionHandler:]
+ GCC_except_table22
+ GCC_except_table25
+ GCC_except_table30
+ GCC_except_table35
+ GCC_except_table40
+ GCC_except_table41
+ GCC_except_table43
+ _AnalyticsSendEventLazy
+ _BBBulletinContentTypeActiveCall
+ _BBSectionSettingsCapabilitiesFromUNCNotificationSourceDescription
+ _BBSettingSourceFromUNSSettingSource
+ _UNSLocalizedJ490StringForKey
+ __UNNotificationContentTypeActiveCall
+ ___106-[UNSSettingsGateway copySectionSettingsFromSectionID:toSectionID:destinationCapabilities:withCompletion:]_block_invoke
+ ___114-[UNSUserNotificationServerConnectionListener getDeliveredNotificationsForBundleIdentifier:withCompletionHandler:]_block_invoke_3
+ ___119-[UNSUserNotificationServerConnectionListener getPendingNotificationRequestsForBundleIdentifier:withCompletionHandler:]_block_invoke_2
+ ___120-[UNSNotificationSettingsService copyNotificationSettingsFromSourceIdentifier:toSourceIdentifier:withCompletionHandler:]_block_invoke
+ ___128-[UNSDefaultDataProviderFactory setCriticalAlertAuthorization:forNotificationSourceDescription:settingSource:completionHandler:]_block_invoke
+ ___128-[UNSDefaultDataProviderFactory setCriticalAlertAuthorization:forNotificationSourceDescription:settingSource:completionHandler:]_block_invoke_2
+ ___135-[UNSDefaultDataProviderFactory _queue_setCriticalAlertAuthorization:forNotificationSourceDescription:settingSource:completionHandler:]_block_invoke
+ ___154-[UNSDefaultDataProviderFactory updateAuthorizationWithOptions:scheduledDeliveryEnabled:forNotificationSourceDescription:settingSource:completionHandler:]_block_invoke
+ ___154-[UNSDefaultDataProviderFactory updateAuthorizationWithOptions:scheduledDeliveryEnabled:forNotificationSourceDescription:settingSource:completionHandler:]_block_invoke_2
+ ___162-[UNSDefaultDataProviderFactory requestAuthorizationStatus:withOptions:scheduledDeliveryEnabled:forNotificationSourceDescription:settingSource:completionHandler:]_block_invoke
+ ___162-[UNSDefaultDataProviderFactory requestAuthorizationStatus:withOptions:scheduledDeliveryEnabled:forNotificationSourceDescription:settingSource:completionHandler:]_block_invoke_2
+ ___165-[UNSNotificationAuthorizationService _queue_requestAuthorizationWithOptions:requestedOptions:forNotificationSourceDescription:withExpirationDate:completionHandler:]_block_invoke
+ ___195-[UNSDefaultDataProviderFactory requestAuthorizationStatus:withOptions:scheduledDeliveryEnabled:expirationDate:lastUserGrantDate:forNotificationSourceDescription:settingSource:completionHandler:]_block_invoke
+ ___195-[UNSDefaultDataProviderFactory requestAuthorizationStatus:withOptions:scheduledDeliveryEnabled:expirationDate:lastUserGrantDate:forNotificationSourceDescription:settingSource:completionHandler:]_block_invoke_2
+ ___209-[UNSDefaultDataProviderFactory _queue_updateSettingsWithAuthorizationStatus:options:scheduledDeliveryEnabled:expirationDate:lastUserGrantDate:forNotificationSourceDescription:settingSource:completionHandler:]_block_invoke
+ ___57-[UNSSettingsGateway setSectionInfo:forSectionID:source:]_block_invoke
+ ___UNSSendAuthorizationPromptAnalytics_block_invoke
+ ___block_descriptor_105_e8_32s40s48s56s64s72bs_e32_v16?0"UNSDefaultDataProvider"8ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_105_e8_32s40s48s56s64s72bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_32_e40_"UNNotification"16?0"UNNotification"8l
+ ___block_descriptor_32_e54_"UNNotificationRequest"16?0"UNNotificationRequest"8l
+ ___block_descriptor_40_e8_32bs_e8_v12?0B8ls32l8
+ ___block_descriptor_58_e19_"NSDictionary"8?0l
+ ___block_descriptor_64_e8_32s40s48s56bs_e8_v16?0q8ls32l8s40l8s56l8s48l8
+ ___block_descriptor_64_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_65_e8_32s40s48bs_e32_v16?0"UNSDefaultDataProvider"8ls32l8s40l8s48l8
+ ___block_descriptor_65_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_89_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_89_e8_32s40s48s56s64bs_e8_v16?0q8ls32l8s40l8s48l8s56l8s64l8
- -[UNSDefaultDataProviderFactory _queue_setCriticalAlertAuthorization:forNotificationSourceDescription:completionHandler:]
- -[UNSDefaultDataProviderFactory _queue_setSectionInfo:forBundleIdentifier:]
- -[UNSDefaultDataProviderFactory _queue_updateSettingsWithAuthorizationStatus:options:scheduledDeliveryEnabled:expirationDate:lastUserGrantDate:forNotificationSourceDescription:completionHandler:]
- -[UNSDefaultDataProviderFactory _queue_updateSettingsWithAuthorizationStatus:options:scheduledDeliveryEnabled:forNotificationSourceDescription:completionHandler:]
- -[UNSDefaultDataProviderFactory requestAuthorizationStatus:withOptions:scheduledDeliveryEnabled:expirationDate:lastUserGrantDate:forNotificationSourceDescription:completionHandler:]
- -[UNSDefaultDataProviderFactory setCriticalAlertAuthorization:forNotificationSourceDescription:completionHandler:]
- -[UNSDefaultDataProviderFactory updateAuthorizationWithOptions:scheduledDeliveryEnabled:forNotificationSourceDescription:completionHandler:]
- -[UNSNotificationAuthorizationService _queue_requestAuthorizationWithOptions:forNotificationSourceDescription:withExpirationDate:completionHandler:]
- GCC_except_table21
- GCC_except_table23
- GCC_except_table28
- GCC_except_table34
- GCC_except_table39
- GCC_except_table42
- ___114-[UNSDefaultDataProviderFactory setCriticalAlertAuthorization:forNotificationSourceDescription:completionHandler:]_block_invoke
- ___114-[UNSDefaultDataProviderFactory setCriticalAlertAuthorization:forNotificationSourceDescription:completionHandler:]_block_invoke_2
- ___121-[UNSDefaultDataProviderFactory _queue_setCriticalAlertAuthorization:forNotificationSourceDescription:completionHandler:]_block_invoke
- ___140-[UNSDefaultDataProviderFactory updateAuthorizationWithOptions:scheduledDeliveryEnabled:forNotificationSourceDescription:completionHandler:]_block_invoke
- ___140-[UNSDefaultDataProviderFactory updateAuthorizationWithOptions:scheduledDeliveryEnabled:forNotificationSourceDescription:completionHandler:]_block_invoke_2
- ___148-[UNSDefaultDataProviderFactory requestAuthorizationStatus:withOptions:scheduledDeliveryEnabled:forNotificationSourceDescription:completionHandler:]_block_invoke
- ___148-[UNSDefaultDataProviderFactory requestAuthorizationStatus:withOptions:scheduledDeliveryEnabled:forNotificationSourceDescription:completionHandler:]_block_invoke_2
- ___148-[UNSNotificationAuthorizationService _queue_requestAuthorizationWithOptions:forNotificationSourceDescription:withExpirationDate:completionHandler:]_block_invoke
- ___181-[UNSDefaultDataProviderFactory requestAuthorizationStatus:withOptions:scheduledDeliveryEnabled:expirationDate:lastUserGrantDate:forNotificationSourceDescription:completionHandler:]_block_invoke
- ___181-[UNSDefaultDataProviderFactory requestAuthorizationStatus:withOptions:scheduledDeliveryEnabled:expirationDate:lastUserGrantDate:forNotificationSourceDescription:completionHandler:]_block_invoke_2
- ___195-[UNSDefaultDataProviderFactory _queue_updateSettingsWithAuthorizationStatus:options:scheduledDeliveryEnabled:expirationDate:lastUserGrantDate:forNotificationSourceDescription:completionHandler:]_block_invoke
- ___block_descriptor_57_e8_32s40s48bs_e32_v16?0"UNSDefaultDataProvider"8ls32l8s40l8s48l8
- ___block_descriptor_57_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
- ___block_descriptor_64_e8_32s40s48s56bs_e8_v16?0q8ls32l8s40l8s48l8s56l8
- ___block_descriptor_72_e8_32s40s48s56bs_e8_v16?0q8ls32l8s40l8s48l8s56l8
- ___block_descriptor_73_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
- ___block_descriptor_97_e8_32s40s48s56s64s72bs_e32_v16?0"UNSDefaultDataProvider"8ls32l8s40l8s48l8s56l8s64l8s72l8
- ___block_descriptor_97_e8_32s40s48s56s64s72bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
CStrings:
+ "@\"NSDictionary\"8@?0"
+ "@\"UNNotification\"16@?0@\"UNNotification\"8"
+ "@\"UNNotificationRequest\"16@?0@\"UNNotificationRequest\"8"
+ "CRITICAL_ALERT_PERMISSION_ALERT_BODY_J490"
+ "Localizable-J490"
+ "UNSNotificationSettingsService [%{public}@] Copying notification settings from %{public}@"
+ "UNSNotificationSettingsService [%{public}@] Destination capabilities 0x%lx [ allowCriticalAlerts: %{BOOL}d, allowTimeSensitive: %{BOOL}d, supportsTimeSensitive: %{BOOL}d, allowMessages: %{BOOL}d ]"
+ "[%{public}@] BBSettingsGateway does not support setSectionInfo:forSectionID:source:. Writing without setting source"
+ "[%{public}@] No response to critical alert prompt. Leaving the setting untouched"
+ "com.apple.usernotifications.settings.authorizationPrompt"
+ "hasUsageDescription"
+ "numRequestedOptions"
+ "outcome"
+ "promptKind"
+ "requestedOptions"
+ "showedDeliveryOptions"
```
