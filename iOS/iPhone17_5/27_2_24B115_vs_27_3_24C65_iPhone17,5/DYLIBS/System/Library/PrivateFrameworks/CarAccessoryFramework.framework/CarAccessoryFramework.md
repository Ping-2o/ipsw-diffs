## CarAccessoryFramework

> `/System/Library/PrivateFrameworks/CarAccessoryFramework.framework/CarAccessoryFramework`

```diff

-552.7.1.0.0
-  __TEXT.__text: 0x111e00
-  __TEXT.__objc_methlist: 0x19694
+553.14.1.0.0
+  __TEXT.__text: 0x108a90
+  __TEXT.__objc_methlist: 0x19ddc
   __TEXT.__const: 0x1b8
+  __TEXT.__cstring: 0x8318
+  __TEXT.__oslogstring: 0x3e53
   __TEXT.__gcc_except_tab: 0x53c
-  __TEXT.__oslogstring: 0x3e3a
-  __TEXT.__cstring: 0x80cb
   __TEXT.__ustring: 0x38
-  __TEXT.__unwind_info: 0x3cc8
+  __TEXT.__unwind_info: 0x3fc0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x27f0
-  __DATA_CONST.__objc_classlist: 0xe08
+  __DATA_CONST.__const: 0x2880
+  __DATA_CONST.__objc_classlist: 0xe50
   __DATA_CONST.__objc_catlist: 0x40
-  __DATA_CONST.__objc_protolist: 0x630
+  __DATA_CONST.__objc_protolist: 0x670
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x7fa8
-  __DATA_CONST.__objc_protorefs: 0x5d0
-  __DATA_CONST.__objc_superrefs: 0x810
-  __DATA_CONST.__objc_arraydata: 0xc578
-  __DATA_CONST.__got: 0xf40
-  __AUTH_CONST.__const: 0xae0
-  __AUTH_CONST.__cfstring: 0xe220
-  __AUTH_CONST.__objc_const: 0x51288
-  __AUTH_CONST.__objc_arrayobj: 0x120
-  __AUTH_CONST.__objc_dictobj: 0x6860
-  __AUTH_CONST.__objc_intobj: 0x690
+  __DATA_CONST.__objc_selrefs: 0x81e0
+  __DATA_CONST.__objc_protorefs: 0x600
+  __DATA_CONST.__objc_superrefs: 0x848
+  __DATA_CONST.__objc_arraydata: 0xc9c8
+  __DATA_CONST.__got: 0xf98
+  __AUTH_CONST.__const: 0xb20
+  __AUTH_CONST.__cfstring: 0xe620
+  __AUTH_CONST.__objc_const: 0x550d0
   __AUTH_CONST.__objc_floatobj: 0x20
+  __AUTH_CONST.__objc_intobj: 0x6a8
+  __AUTH_CONST.__objc_dictobj: 0x6cc0
+  __AUTH_CONST.__objc_arrayobj: 0x120
   __AUTH_CONST.__objc_doubleobj: 0x30
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x320
-  __DATA.__objc_ivar: 0x6a4
-  __DATA.__data: 0x4a60
-  __DATA.__bss: 0x3e0
+  __AUTH.__objc_data: 0x5f0
+  __DATA.__objc_ivar: 0x6e0
+  __DATA.__data: 0x4d60
+  __DATA.__bss: 0x400
   __DATA_DIRTY.__objc_data: 0x8930
   __DATA_DIRTY.__bss: 0x128
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/GraphicsServices.framework/GraphicsServices
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 7890
-  Symbols:   13385
-  CStrings:  2217
+  Functions: 8024
+  Symbols:   13669
+  CStrings:  2253
 
Symbols:
+ +[CAFASCAvailability all]
+ +[CAFASCAvailability availabilityWithAccessory:defaultsEnabled:denyIdentifier:capabilityMode:]
+ +[CAFASCAvailability availabilityWithAccessory:service:characteristic:defaultsEnabled:denyIdentifier:capabilityMode:]
+ +[CAFASCAvailability availabilityWithAccessory:service:defaultsEnabled:denyIdentifier:capabilityMode:]
+ +[CAFASCTree _removePath:fromDictionary:]
+ +[CAFApps accessoryIdentifier]
+ +[CAFApps observerProtocol]
+ +[CAFContacts observerProtocol]
+ +[CAFContacts serviceIdentifier]
+ +[CAFDeviceLocale observerProtocol]
+ +[CAFDeviceLocale serviceIdentifier]
+ +[CAFDeviceSettings accessoryIdentifier]
+ +[CAFDeviceSettings observerProtocol]
+ +[CAFIncomingCallPresentationCharacteristic primaryCharacteristicFormat]
+ +[CAFIncomingCallPresentationCharacteristic secondaryCharacteristicFormats]
+ +[CAFMessages observerProtocol]
+ +[CAFMessages serviceIdentifier]
+ +[CAFPhone observerProtocol]
+ +[CAFPhone serviceIdentifier]
+ +[CAFUserAuthorizationCharacteristic primaryCharacteristicFormat]
+ +[CAFUserAuthorizationCharacteristic secondaryCharacteristicFormats]
+ -[CAFASCAvailability .cxx_destruct]
+ -[CAFASCAvailability _initWithPath:defaultsEnabled:denyIdentifier:capabilityMode:]
+ -[CAFASCAvailability capabilityMode]
+ -[CAFASCAvailability defaultsEnabled]
+ -[CAFASCAvailability denyIdentifier]
+ -[CAFASCAvailability isDisabledForSessionConfig:featureDenyList:]
+ -[CAFASCAvailability path]
+ -[CAFASCTree userVisibleBrand]
+ -[CAFAccessory carManager]
+ -[CAFApps addObserver:]
+ -[CAFApps contactsService]
+ -[CAFApps contacts]
+ -[CAFApps messagesService]
+ -[CAFApps messages]
+ -[CAFApps phoneService]
+ -[CAFApps phone]
+ -[CAFApps registerObserver:]
+ -[CAFApps removeObserver:]
+ -[CAFApps unregisterObserver:]
+ -[CAFAutomakerSetting(Localization) localizedUserVisibleLabel]
+ -[CAFCar(Accessories) apps]
+ -[CAFCar(Accessories) deviceSettings]
+ -[CAFCharacteristic carManager]
+ -[CAFContacts _characteristicDidUpdate:fromGroupUpdate:]
+ -[CAFContacts addObserver:]
+ -[CAFContacts hasSyncContacts]
+ -[CAFContacts name]
+ -[CAFContacts registerObserver:]
+ -[CAFContacts registeredForSyncContacts]
+ -[CAFContacts removeObserver:]
+ -[CAFContacts setSyncContacts:]
+ -[CAFContacts syncContactsCharacteristic]
+ -[CAFContacts syncContacts]
+ -[CAFContacts unregisterObserver:]
+ -[CAFControl carManager]
+ -[CAFDeviceLocale _characteristicDidUpdate:fromGroupUpdate:]
+ -[CAFDeviceLocale addObserver:]
+ -[CAFDeviceLocale name]
+ -[CAFDeviceLocale preferredLanguagesCharacteristic]
+ -[CAFDeviceLocale preferredLanguages]
+ -[CAFDeviceLocale registerObserver:]
+ -[CAFDeviceLocale registeredForPreferredLanguages]
+ -[CAFDeviceLocale removeObserver:]
+ -[CAFDeviceLocale setPreferredLanguages:]
+ -[CAFDeviceLocale unregisterObserver:]
+ -[CAFDeviceSettings addObserver:]
+ -[CAFDeviceSettings deviceLocaleService]
+ -[CAFDeviceSettings deviceLocale]
+ -[CAFDeviceSettings registerObserver:]
+ -[CAFDeviceSettings removeObserver:]
+ -[CAFDeviceSettings unregisterObserver:]
+ -[CAFDimensionManager vehicleEnergyUnit]
+ -[CAFIncomingCallPresentationCharacteristic formattedValue]
+ -[CAFIncomingCallPresentationCharacteristic incomingCallPresentationValue]
+ -[CAFIncomingCallPresentationCharacteristic setIncomingCallPresentationValue:]
+ -[CAFMessages _characteristicDidUpdate:fromGroupUpdate:]
+ -[CAFMessages addObserver:]
+ -[CAFMessages hasVehicleHandlingWithAI]
+ -[CAFMessages hasVehicleHandling]
+ -[CAFMessages name]
+ -[CAFMessages registerObserver:]
+ -[CAFMessages registeredForVehicleHandlingWithAI]
+ -[CAFMessages registeredForVehicleHandling]
+ -[CAFMessages removeObserver:]
+ -[CAFMessages setVehicleHandling:]
+ -[CAFMessages setVehicleHandlingWithAI:]
+ -[CAFMessages unregisterObserver:]
+ -[CAFMessages vehicleHandlingCharacteristic]
+ -[CAFMessages vehicleHandlingWithAICharacteristic]
+ -[CAFMessages vehicleHandlingWithAI]
+ -[CAFMessages vehicleHandling]
+ -[CAFPhone _characteristicDidUpdate:fromGroupUpdate:]
+ -[CAFPhone addObserver:]
+ -[CAFPhone hasIncomingCallPresentation]
+ -[CAFPhone incomingCallPresentationCharacteristic]
+ -[CAFPhone incomingCallPresentation]
+ -[CAFPhone name]
+ -[CAFPhone registerObserver:]
+ -[CAFPhone registeredForIncomingCallPresentation]
+ -[CAFPhone removeObserver:]
+ -[CAFPhone unregisterObserver:]
+ -[CAFPresetEntry hidden]
+ -[CAFPresetEntry initWithDisabled:hidden:imageIdentifier:symbolName:userVisibleDescription:userVisibleLabel:]
+ -[CAFProminenceInformation(Localization) localizedUserVisibleLabel]
+ -[CAFRecirculation currentIndexCharacteristic]
+ -[CAFRecirculation currentIndexDisabled]
+ -[CAFRecirculation currentIndexInvalid]
+ -[CAFRecirculation currentIndexRange]
+ -[CAFRecirculation currentIndexRestricted]
+ -[CAFRecirculation currentIndex]
+ -[CAFRecirculation hasCurrentIndex]
+ -[CAFRecirculation hasModes]
+ -[CAFRecirculation hasOn]
+ -[CAFRecirculation modesCharacteristic]
+ -[CAFRecirculation modes]
+ -[CAFRecirculation registeredForCurrentIndex]
+ -[CAFRecirculation registeredForRecirculationModes]
+ -[CAFRecirculation setCurrentIndex:]
+ -[CAFService accessoryIdentifier]
+ -[CAFService carManager]
+ -[CAFUserAuthorizationCharacteristic formattedValue]
+ -[CAFUserAuthorizationCharacteristic setUserAuthorizationValue:]
+ -[CAFUserAuthorizationCharacteristic userAuthorizationValue]
+ -[CAFVehicleInformation hasUserVisibleVehicleBrand]
+ -[CAFVehicleInformation hasVehicleUserVisibleLabel]
+ -[CAFVehicleInformation registeredForUserVisibleVehicleBrand]
+ -[CAFVehicleInformation userVisibleVehicleBrandCharacteristic]
+ -[CAFVehicleInformation userVisibleVehicleBrand]
+ GCC_except_table18
+ GCC_except_table21
+ GCC_except_table33
+ GCC_except_table50
+ _CAFASCAvailabilityLogging
+ _CAFASCAvailabilityLogging.facility
+ _CAFASCAvailabilityLogging.onceToken
+ _CAFAccessoryTypeApps
+ _CAFAccessoryTypeDeviceSettings
+ _CAFCharacteristicTypeIncomingCallPresentation
+ _CAFCharacteristicTypePreferredLanguages
+ _CAFCharacteristicTypeRecirculationModes
+ _CAFCharacteristicTypeSyncContacts
+ _CAFCharacteristicTypeVehicleHandling
+ _CAFCharacteristicTypeVehicleHandlingWithAI
+ _CAFServiceTypeContacts
+ _CAFServiceTypeDeviceLocale
+ _CAFServiceTypeMessages
+ _CAFServiceTypePhone
+ _CARPKeyPresetEntryHidden
+ _NSStringFromIncomingCallPresentation
+ _NSStringFromUserAuthorization
+ _OBJC_CLASS_$_CAFASCAvailability
+ _OBJC_CLASS_$_CAFApps
+ _OBJC_CLASS_$_CAFContacts
+ _OBJC_CLASS_$_CAFDeviceLocale
+ _OBJC_CLASS_$_CAFDeviceSettings
+ _OBJC_CLASS_$_CAFIncomingCallPresentationCharacteristic
+ _OBJC_CLASS_$_CAFMessages
+ _OBJC_CLASS_$_CAFPhone
+ _OBJC_CLASS_$_CAFUserAuthorizationCharacteristic
+ _OBJC_CLASS_$_CRCarPlayFeatureDenyList
+ _OBJC_CLASS_$_CRCarPlayPreferences
+ _OBJC_IVAR_$_CAFASCAvailability._capabilityMode
+ _OBJC_IVAR_$_CAFASCAvailability._defaultsEnabled
+ _OBJC_IVAR_$_CAFASCAvailability._denyIdentifier
+ _OBJC_IVAR_$_CAFASCAvailability._path
+ _OBJC_IVAR_$_CAFASCTree._userVisibleBrand
+ _OBJC_IVAR_$_CAFAccessory._carManager
+ _OBJC_IVAR_$_CAFCharacteristic._accessory
+ _OBJC_IVAR_$_CAFCharacteristic._car
+ _OBJC_IVAR_$_CAFCharacteristic._carManager
+ _OBJC_IVAR_$_CAFControl._accessory
+ _OBJC_IVAR_$_CAFControl._car
+ _OBJC_IVAR_$_CAFControl._carManager
+ _OBJC_IVAR_$_CAFPresetEntry._hidden
+ _OBJC_IVAR_$_CAFService._accessoryIdentifier
+ _OBJC_IVAR_$_CAFService._car
+ _OBJC_IVAR_$_CAFService._carManager
+ _OBJC_METACLASS_$_CAFASCAvailability
+ _OBJC_METACLASS_$_CAFApps
+ _OBJC_METACLASS_$_CAFContacts
+ _OBJC_METACLASS_$_CAFDeviceLocale
+ _OBJC_METACLASS_$_CAFDeviceSettings
+ _OBJC_METACLASS_$_CAFIncomingCallPresentationCharacteristic
+ _OBJC_METACLASS_$_CAFMessages
+ _OBJC_METACLASS_$_CAFPhone
+ _OBJC_METACLASS_$_CAFUserAuthorizationCharacteristic
+ __OBJC_$_CLASS_METHODS_CAFASCAvailability
+ __OBJC_$_CLASS_METHODS_CAFApps
+ __OBJC_$_CLASS_METHODS_CAFContacts
+ __OBJC_$_CLASS_METHODS_CAFDeviceLocale
+ __OBJC_$_CLASS_METHODS_CAFDeviceSettings
+ __OBJC_$_CLASS_METHODS_CAFIncomingCallPresentationCharacteristic
+ __OBJC_$_CLASS_METHODS_CAFMessages
+ __OBJC_$_CLASS_METHODS_CAFPhone
+ __OBJC_$_CLASS_METHODS_CAFUserAuthorizationCharacteristic
+ __OBJC_$_CLASS_PROP_LIST_CAFASCAvailability
+ __OBJC_$_INSTANCE_METHODS_CAFASCAvailability
+ __OBJC_$_INSTANCE_METHODS_CAFApps
+ __OBJC_$_INSTANCE_METHODS_CAFAutomakerSetting(Localization)
+ __OBJC_$_INSTANCE_METHODS_CAFContacts
+ __OBJC_$_INSTANCE_METHODS_CAFDeviceLocale
+ __OBJC_$_INSTANCE_METHODS_CAFDeviceSettings
+ __OBJC_$_INSTANCE_METHODS_CAFIncomingCallPresentationCharacteristic
+ __OBJC_$_INSTANCE_METHODS_CAFMessages
+ __OBJC_$_INSTANCE_METHODS_CAFPhone
+ __OBJC_$_INSTANCE_METHODS_CAFProminenceInformation(Localization)
+ __OBJC_$_INSTANCE_METHODS_CAFUserAuthorizationCharacteristic
+ __OBJC_$_INSTANCE_VARIABLES_CAFASCAvailability
+ __OBJC_$_PROP_LIST_CAFASCAvailability
+ __OBJC_$_PROP_LIST_CAFApps
+ __OBJC_$_PROP_LIST_CAFContacts
+ __OBJC_$_PROP_LIST_CAFDeviceLocale
+ __OBJC_$_PROP_LIST_CAFDeviceSettings
+ __OBJC_$_PROP_LIST_CAFIncomingCallPresentationCharacteristic
+ __OBJC_$_PROP_LIST_CAFMessages
+ __OBJC_$_PROP_LIST_CAFPhone
+ __OBJC_$_PROP_LIST_CAFPositioned_Internal
+ __OBJC_$_PROP_LIST_CAFPositioned_Private
+ __OBJC_$_PROP_LIST_CAFUserAuthorizationCharacteristic
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CAFContactsObserver
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CAFDeviceLocaleObserver
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CAFMessagesObserver
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CAFPhoneObserver
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CAFPositioned_Internal
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CAFPositioned_Private
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CAFContactsObserver
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CAFDeviceLocaleObserver
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CAFMessagesObserver
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CAFPhoneObserver
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CAFPositioned_Internal
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CAFPositioned_Private
+ __OBJC_$_PROTOCOL_REFS_CAFAppsObserver
+ __OBJC_$_PROTOCOL_REFS_CAFContactsObserver
+ __OBJC_$_PROTOCOL_REFS_CAFDeviceLocaleObserver
+ __OBJC_$_PROTOCOL_REFS_CAFDeviceSettingsObserver
+ __OBJC_$_PROTOCOL_REFS_CAFMessagesObserver
+ __OBJC_$_PROTOCOL_REFS_CAFPhoneObserver
+ __OBJC_$_PROTOCOL_REFS_CAFPositioned_Internal
+ __OBJC_$_PROTOCOL_REFS_CAFPositioned_Private
+ __OBJC_CLASS_PROTOCOLS_$_CAFBooleanSetting
+ __OBJC_CLASS_PROTOCOLS_$_CAFButtonSetting
+ __OBJC_CLASS_PROTOCOLS_$_CAFDeepLinkSetting
+ __OBJC_CLASS_PROTOCOLS_$_CAFFloatSetting
+ __OBJC_CLASS_PROTOCOLS_$_CAFIntegerSetting
+ __OBJC_CLASS_PROTOCOLS_$_CAFMultipleSelectImageSetting
+ __OBJC_CLASS_PROTOCOLS_$_CAFMultipleSelectSetting
+ __OBJC_CLASS_PROTOCOLS_$_CAFSingleSelectImageSetting
+ __OBJC_CLASS_PROTOCOLS_$_CAFSingleSelectSetting
+ __OBJC_CLASS_PROTOCOLS_$_CAFStaticSetting
+ __OBJC_CLASS_RO_$_CAFASCAvailability
+ __OBJC_CLASS_RO_$_CAFApps
+ __OBJC_CLASS_RO_$_CAFContacts
+ __OBJC_CLASS_RO_$_CAFDeviceLocale
+ __OBJC_CLASS_RO_$_CAFDeviceSettings
+ __OBJC_CLASS_RO_$_CAFIncomingCallPresentationCharacteristic
+ __OBJC_CLASS_RO_$_CAFMessages
+ __OBJC_CLASS_RO_$_CAFPhone
+ __OBJC_CLASS_RO_$_CAFUserAuthorizationCharacteristic
+ __OBJC_LABEL_PROTOCOL_$_CAFAppsObserver
+ __OBJC_LABEL_PROTOCOL_$_CAFContactsObserver
+ __OBJC_LABEL_PROTOCOL_$_CAFDeviceLocaleObserver
+ __OBJC_LABEL_PROTOCOL_$_CAFDeviceSettingsObserver
+ __OBJC_LABEL_PROTOCOL_$_CAFMessagesObserver
+ __OBJC_LABEL_PROTOCOL_$_CAFPhoneObserver
+ __OBJC_LABEL_PROTOCOL_$_CAFPositioned_Internal
+ __OBJC_LABEL_PROTOCOL_$_CAFPositioned_Private
+ __OBJC_METACLASS_RO_$_CAFASCAvailability
+ __OBJC_METACLASS_RO_$_CAFApps
+ __OBJC_METACLASS_RO_$_CAFContacts
+ __OBJC_METACLASS_RO_$_CAFDeviceLocale
+ __OBJC_METACLASS_RO_$_CAFDeviceSettings
+ __OBJC_METACLASS_RO_$_CAFIncomingCallPresentationCharacteristic
+ __OBJC_METACLASS_RO_$_CAFMessages
+ __OBJC_METACLASS_RO_$_CAFPhone
+ __OBJC_METACLASS_RO_$_CAFUserAuthorizationCharacteristic
+ __OBJC_PROTOCOL_$_CAFAppsObserver
+ __OBJC_PROTOCOL_$_CAFContactsObserver
+ __OBJC_PROTOCOL_$_CAFDeviceLocaleObserver
+ __OBJC_PROTOCOL_$_CAFDeviceSettingsObserver
+ __OBJC_PROTOCOL_$_CAFMessagesObserver
+ __OBJC_PROTOCOL_$_CAFPhoneObserver
+ __OBJC_PROTOCOL_$_CAFPositioned_Internal
+ __OBJC_PROTOCOL_$_CAFPositioned_Private
+ __OBJC_PROTOCOL_REFERENCE_$_CAFAppsObserver
+ __OBJC_PROTOCOL_REFERENCE_$_CAFContactsObserver
+ __OBJC_PROTOCOL_REFERENCE_$_CAFDeviceLocaleObserver
+ __OBJC_PROTOCOL_REFERENCE_$_CAFDeviceSettingsObserver
+ __OBJC_PROTOCOL_REFERENCE_$_CAFMessagesObserver
+ __OBJC_PROTOCOL_REFERENCE_$_CAFPhoneObserver
+ ___25+[CAFASCAvailability all]_block_invoke
+ ___CAFASCAvailabilityLogging_block_invoke
+ _all.all
+ _all.onceToken
- -[CAFASCTree routeSharingUserVisibleBrand]
- -[CAFPresetEntry initWithDisabled:imageIdentifier:symbolName:userVisibleDescription:userVisibleLabel:]
- GCC_except_table22
- GCC_except_table37
- GCC_except_table49
- _OBJC_IVAR_$_CAFASCTree._routeSharingUserVisibleBrand
- __OBJC_$_INSTANCE_METHODS_CAFAutomakerSetting
- __OBJC_$_INSTANCE_METHODS_CAFProminenceInformation
- __OBJC_$_PROP_LIST_CAFAutomakerSetting
- __OBJC_$_PROP_LIST_CAFProminenceInformation
CStrings:
+ "#!"
+ "%s %@ defaultsDisabled=%@ denyListDisabled=%@ capabilityMode=%ld"
+ "-[CAFASCAvailability isDisabledForSessionConfig:featureDenyList:]"
+ "."
+ "0x0000000001A00001"
+ "0x0000000001B00001"
+ "0x0000000026000001"
+ "0x0000000026000002"
+ "0x0000000026000003"
+ "0x0000000027000002"
+ "0x0000000031000033"
+ "0x0000000046000014"
+ "0x0000000053000001"
+ "0x0000000053000005"
+ "0x0000000053000006"
+ "0x0000000053000007"
+ "4"
+ "<%@: %p { %@: %d, %@: %d, %@: %@, %@: %@, %@: %@, %@: %@ }>"
+ "Accepted"
+ "Apps"
+ "BalanceAndFade"
+ "CAFASCAvailability"
+ "Contacts"
+ "Declined"
+ "DeviceLocale"
+ "DeviceSettings"
+ "IncomingCallPresentation"
+ "Localizable"
+ "Messages"
+ "Phone"
+ "PreferredLanguages"
+ "RecirculationModes"
+ "SyncContacts"
+ "UserAuthorization"
+ "VehicleHandling"
+ "VehicleHandlingWithAI"
+ "VisibleSystem"
+ "hidden"
+ "\x82A"
- "%s %@ routeSharing mode=%ld disabled=%@"
- "<%@: %p { %@: %d, %@: %@, %@: %@, %@: %@, %@: %@ }>"
- "\x81"
```
