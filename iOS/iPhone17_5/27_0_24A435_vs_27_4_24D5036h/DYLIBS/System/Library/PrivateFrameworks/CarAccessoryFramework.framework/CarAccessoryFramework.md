## CarAccessoryFramework

> `/System/Library/PrivateFrameworks/CarAccessoryFramework.framework/CarAccessoryFramework`

```diff

-542.7.0.0.0
-  __TEXT.__text: 0x10ec40
-  __TEXT.__objc_methlist: 0x1930c
+554.3.0.0.0
+  __TEXT.__text: 0x10933c
+  __TEXT.__objc_methlist: 0x19e7c
   __TEXT.__const: 0x1b8
+  __TEXT.__cstring: 0x82f1
+  __TEXT.__oslogstring: 0x3e72
   __TEXT.__gcc_except_tab: 0x53c
-  __TEXT.__oslogstring: 0x3d35
-  __TEXT.__cstring: 0x7f7f
   __TEXT.__ustring: 0x38
-  __TEXT.__unwind_info: 0x3c30
+  __TEXT.__unwind_info: 0x3fe8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2740
-  __DATA_CONST.__objc_classlist: 0xde0
+  __DATA_CONST.__const: 0x2898
+  __DATA_CONST.__objc_classlist: 0xe58
   __DATA_CONST.__objc_catlist: 0x40
-  __DATA_CONST.__objc_protolist: 0x630
+  __DATA_CONST.__objc_protolist: 0x670
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x7e50
-  __DATA_CONST.__objc_protorefs: 0x5d0
-  __DATA_CONST.__objc_superrefs: 0x800
-  __DATA_CONST.__objc_arraydata: 0xc4c8
-  __DATA_CONST.__got: 0xf20
-  __AUTH_CONST.__const: 0xac0
-  __AUTH_CONST.__cfstring: 0xe020
-  __AUTH_CONST.__objc_const: 0x50bf0
-  __AUTH_CONST.__objc_arrayobj: 0x120
+  __DATA_CONST.__objc_selrefs: 0x8228
+  __DATA_CONST.__objc_protorefs: 0x600
+  __DATA_CONST.__objc_superrefs: 0x848
+  __DATA_CONST.__objc_arraydata: 0xca28
+  __DATA_CONST.__got: 0xfa0
+  __AUTH_CONST.__const: 0xb20
+  __AUTH_CONST.__cfstring: 0xe6a0
+  __AUTH_CONST.__objc_const: 0x551c8
   __AUTH_CONST.__objc_floatobj: 0x20
-  __AUTH_CONST.__objc_intobj: 0x690
+  __AUTH_CONST.__objc_intobj: 0x6a8
   __AUTH_CONST.__objc_doubleobj: 0x30
-  __AUTH_CONST.__objc_dictobj: 0x6860
+  __AUTH_CONST.__objc_dictobj: 0x6cc0
+  __AUTH_CONST.__objc_arrayobj: 0x120
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x190
-  __DATA.__objc_ivar: 0x684
-  __DATA.__data: 0x4a60
-  __DATA.__bss: 0x3d0
+  __AUTH.__objc_data: 0x640
+  __DATA.__objc_ivar: 0x6e4
+  __DATA.__data: 0x4d60
+  __DATA.__bss: 0x400
   __DATA_DIRTY.__objc_data: 0x8930
   __DATA_DIRTY.__bss: 0x128
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/GraphicsServices.framework/GraphicsServices
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: DC950ED0-E759-3FF1-9DBF-D156578262C5
-  Functions: 7815
-  Symbols:   13253
-  CStrings:  2196
+  UUID: 883F6D86-E48E-34D6-B981-0D1AB09DB3B3
+  Functions: 8035
+  Symbols:   13692
+  CStrings:  2256
 
Symbols:
+ +[CAFASCAvailability all]
+ +[CAFASCAvailability availabilityWithAccessory:defaultsEnabled:denyIdentifier:capabilityMode:]
+ +[CAFASCAvailability availabilityWithAccessory:service:characteristic:defaultsEnabled:denyIdentifier:capabilityMode:]
+ +[CAFASCAvailability availabilityWithAccessory:service:defaultsEnabled:denyIdentifier:capabilityMode:]
+ +[CAFASCTree _removePath:fromDictionary:]
+ +[CAFAccessoryTypes handlerPriorityForType:]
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
+ +[CAFPresetEntryCharacteristic primaryCharacteristicFormat]
+ +[CAFPresetEntryCharacteristic secondaryCharacteristicFormats]
+ +[CAFPresetEntryList presetEntryListWithArray:]
+ +[CAFPresetEntryList presetEntryListWithPresetEntrys:]
+ +[CAFPresetEntryListCharacteristic primaryCharacteristicFormat]
+ +[CAFPresetEntryListCharacteristic secondaryCharacteristicFormats]
+ +[CAFRetrieveMediaItemImagesControl controlIdentifier]
+ +[CAFSeekToPositionControl controlIdentifier]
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
+ -[CAFCar accessoriesForCategory:sortedByHandlerPriority:]
+ -[CAFCar accessoryForCategory:withHandlerPriority:]
+ -[CAFCar(Accessories) apps]
+ -[CAFCar(Accessories) deviceSettings]
+ -[CAFCarConfiguration _mergePluginConfigs:]
+ -[CAFCarConfiguration pluginConfigsLock]
+ -[CAFCarConfiguration setPluginConfigsLock:]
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
+ -[CAFDimensionManager displayUnitsService]
+ -[CAFDimensionManager setDisplayUnitsService:]
+ -[CAFDimensionManager vehicleEnergyUnit]
+ -[CAFDriveMode hasUserVisibleLabels]
+ -[CAFDriveMode registeredForUserVisibleLabels]
+ -[CAFDriveMode userVisibleLabelsCharacteristic]
+ -[CAFDriveMode userVisibleLabels]
+ -[CAFEqualizer valueDisabled]
+ -[CAFEqualizer valueHidden]
+ -[CAFEqualizerPresets presetEntryListCharacteristic]
+ -[CAFEqualizerPresets presetEntryList]
+ -[CAFEqualizerPresets registeredForPresetEntryList]
+ -[CAFEqualizerPresets registeredForSelectedPresetEntryIndex]
+ -[CAFEqualizerPresets selectedPresetEntryIndexCharacteristic]
+ -[CAFEqualizerPresets selectedPresetEntryIndexRange]
+ -[CAFEqualizerPresets selectedPresetEntryIndex]
+ -[CAFEqualizerPresets setSelectedPresetEntryIndex:]
+ -[CAFIncomingCallPresentationCharacteristic formattedValue]
+ -[CAFIncomingCallPresentationCharacteristic incomingCallPresentationValue]
+ -[CAFIncomingCallPresentationCharacteristic setIncomingCallPresentationValue:]
+ -[CAFMediaSource _controlDidUpdate:]
+ -[CAFMediaSource hasRetrieveMediaItemImages]
+ -[CAFMediaSource registeredForRetrieveMediaItemImages]
+ -[CAFMediaSource retrieveMediaItemImagesControl]
+ -[CAFMediaSource retrieveMediaItemImagesDisabled]
+ -[CAFMediaSource retrieveMediaItemImagesWithIdentifiers:completion:]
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
+ -[CAFNowPlaying durationCharacteristic]
+ -[CAFNowPlaying durationInvalid]
+ -[CAFNowPlaying durationMeasurementRange]
+ -[CAFNowPlaying durationRange]
+ -[CAFNowPlaying duration]
+ -[CAFNowPlaying elapsedTimeCharacteristic]
+ -[CAFNowPlaying elapsedTimeInvalid]
+ -[CAFNowPlaying elapsedTimeMeasurementRange]
+ -[CAFNowPlaying elapsedTimeRange]
+ -[CAFNowPlaying elapsedTime]
+ -[CAFNowPlaying hasDuration]
+ -[CAFNowPlaying hasElapsedTime]
+ -[CAFNowPlaying hasPlaybackRate]
+ -[CAFNowPlaying hasSeekToPosition]
+ -[CAFNowPlaying playbackRateCharacteristic]
+ -[CAFNowPlaying playbackRateInvalid]
+ -[CAFNowPlaying playbackRateRange]
+ -[CAFNowPlaying playbackRate]
+ -[CAFNowPlaying registeredForDuration]
+ -[CAFNowPlaying registeredForElapsedTime]
+ -[CAFNowPlaying registeredForPlaybackRate]
+ -[CAFNowPlaying registeredForSeekToPosition]
+ -[CAFNowPlaying seekToPosition:completion:]
+ -[CAFNowPlaying seekToPositionControl]
+ -[CAFNowPlaying seekToPositionDisabled]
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
+ -[CAFPresetEntry .cxx_destruct]
+ -[CAFPresetEntry description]
+ -[CAFPresetEntry dictionaryRepresentation]
+ -[CAFPresetEntry disabled]
+ -[CAFPresetEntry hidden]
+ -[CAFPresetEntry imageIdentifier]
+ -[CAFPresetEntry initWithDictionary:]
+ -[CAFPresetEntry initWithDisabled:hidden:imageIdentifier:symbolName:userVisibleDescription:userVisibleLabel:]
+ -[CAFPresetEntry symbolName]
+ -[CAFPresetEntry userVisibleDescription]
+ -[CAFPresetEntry userVisibleLabel]
+ -[CAFPresetEntryCharacteristic formattedValue]
+ -[CAFPresetEntryCharacteristic presetEntryValue]
+ -[CAFPresetEntryCharacteristic setPresetEntryValue:]
+ -[CAFPresetEntryList .cxx_destruct]
+ -[CAFPresetEntryList arrayRepresentation]
+ -[CAFPresetEntryList countByEnumeratingWithState:objects:count:]
+ -[CAFPresetEntryList formattedValue]
+ -[CAFPresetEntryList initWithArray:]
+ -[CAFPresetEntryList initWithPresetEntrys:]
+ -[CAFPresetEntryList objectAtIndex:]
+ -[CAFPresetEntryList objectAtIndexedSubscript:]
+ -[CAFPresetEntryList parseError]
+ -[CAFPresetEntryList presetEntrys]
+ -[CAFPresetEntryListCharacteristic formattedValue]
+ -[CAFPresetEntryListCharacteristic presetEntryListValue]
+ -[CAFPresetEntryListCharacteristic setPresetEntryListValue:]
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
+ -[CAFRetrieveMediaItemImagesControl retrieveMediaItemImagesWithIdentifiers:completion:]
+ -[CAFSeekToPositionControl seekToPosition:completion:]
+ -[CAFService accessoryIdentifier]
+ -[CAFService carManager]
+ -[CAFSoundDistribution balanceDisabled]
+ -[CAFSoundDistribution balanceHidden]
+ -[CAFSoundDistribution fadeDisabled]
+ -[CAFSoundDistribution fadeHidden]
+ -[CAFSoundDistributionPresets presetEntryListCharacteristic]
+ -[CAFSoundDistributionPresets presetEntryList]
+ -[CAFSoundDistributionPresets registeredForPresetEntryList]
+ -[CAFSoundDistributionPresets registeredForSelectedPresetEntryIndex]
+ -[CAFSoundDistributionPresets selectedPresetEntryIndexCharacteristic]
+ -[CAFSoundDistributionPresets selectedPresetEntryIndexRange]
+ -[CAFSoundDistributionPresets selectedPresetEntryIndex]
+ -[CAFSoundDistributionPresets setSelectedPresetEntryIndex:]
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
+ _CAFCharacteristicTypePlaybackRate
+ _CAFCharacteristicTypePreferredLanguages
+ _CAFCharacteristicTypePresetEntryList
+ _CAFCharacteristicTypeRecirculationModes
+ _CAFCharacteristicTypeSelectedPresetEntryIndex
+ _CAFCharacteristicTypeSyncContacts
+ _CAFCharacteristicTypeUserVisibleLabels
+ _CAFCharacteristicTypeVehicleHandling
+ _CAFCharacteristicTypeVehicleHandlingWithAI
+ _CAFControlTypeRetrieveMediaItemImages
+ _CAFControlTypeSeekToPosition
+ _CAFServiceTypeContacts
+ _CAFServiceTypeDeviceLocale
+ _CAFServiceTypeMessages
+ _CAFServiceTypePhone
+ _CARPKeyPresetEntryDisabled
+ _CARPKeyPresetEntryHidden
+ _CARPKeyPresetEntryImageIdentifier
+ _CARPKeyPresetEntrySymbolName
+ _CARPKeyPresetEntryUserVisibleDescription
+ _CARPKeyPresetEntryUserVisibleLabel
+ _CARPKeyRetrieveMediaItemImagesIdentifiers
+ _CARPKeyRetrieveMediaItemImagesImages
+ _CARPKeySeekToPositionPosition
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
+ _OBJC_CLASS_$_CAFPresetEntry
+ _OBJC_CLASS_$_CAFPresetEntryCharacteristic
+ _OBJC_CLASS_$_CAFPresetEntryList
+ _OBJC_CLASS_$_CAFPresetEntryListCharacteristic
+ _OBJC_CLASS_$_CAFRetrieveMediaItemImagesControl
+ _OBJC_CLASS_$_CAFSeekToPositionControl
+ _OBJC_CLASS_$_CAFUserAuthorizationCharacteristic
+ _OBJC_CLASS_$_CRCarPlayFeatureDenyList
+ _OBJC_CLASS_$_CRCarPlayPreferences
+ _OBJC_IVAR_$_CAFASCAvailability._capabilityMode
+ _OBJC_IVAR_$_CAFASCAvailability._defaultsEnabled
+ _OBJC_IVAR_$_CAFASCAvailability._denyIdentifier
+ _OBJC_IVAR_$_CAFASCAvailability._path
+ _OBJC_IVAR_$_CAFASCTree._userVisibleBrand
+ _OBJC_IVAR_$_CAFAccessory._carManager
+ _OBJC_IVAR_$_CAFCarConfiguration._pluginConfigsLock
+ _OBJC_IVAR_$_CAFCharacteristic._accessory
+ _OBJC_IVAR_$_CAFCharacteristic._car
+ _OBJC_IVAR_$_CAFCharacteristic._carManager
+ _OBJC_IVAR_$_CAFControl._accessory
+ _OBJC_IVAR_$_CAFControl._car
+ _OBJC_IVAR_$_CAFControl._carManager
+ _OBJC_IVAR_$_CAFDimensionManager._displayUnitsService
+ _OBJC_IVAR_$_CAFPresetEntry._disabled
+ _OBJC_IVAR_$_CAFPresetEntry._hidden
+ _OBJC_IVAR_$_CAFPresetEntry._imageIdentifier
+ _OBJC_IVAR_$_CAFPresetEntry._symbolName
+ _OBJC_IVAR_$_CAFPresetEntry._userVisibleDescription
+ _OBJC_IVAR_$_CAFPresetEntry._userVisibleLabel
+ _OBJC_IVAR_$_CAFPresetEntryList._parseError
+ _OBJC_IVAR_$_CAFPresetEntryList._presetEntrys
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
+ _OBJC_METACLASS_$_CAFPresetEntry
+ _OBJC_METACLASS_$_CAFPresetEntryCharacteristic
+ _OBJC_METACLASS_$_CAFPresetEntryList
+ _OBJC_METACLASS_$_CAFPresetEntryListCharacteristic
+ _OBJC_METACLASS_$_CAFRetrieveMediaItemImagesControl
+ _OBJC_METACLASS_$_CAFSeekToPositionControl
+ _OBJC_METACLASS_$_CAFUserAuthorizationCharacteristic
+ __OBJC_$_CLASS_METHODS_CAFASCAvailability
+ __OBJC_$_CLASS_METHODS_CAFApps
+ __OBJC_$_CLASS_METHODS_CAFContacts
+ __OBJC_$_CLASS_METHODS_CAFDeviceLocale
+ __OBJC_$_CLASS_METHODS_CAFDeviceSettings
+ __OBJC_$_CLASS_METHODS_CAFIncomingCallPresentationCharacteristic
+ __OBJC_$_CLASS_METHODS_CAFMessages
+ __OBJC_$_CLASS_METHODS_CAFPhone
+ __OBJC_$_CLASS_METHODS_CAFPresetEntryCharacteristic
+ __OBJC_$_CLASS_METHODS_CAFPresetEntryList
+ __OBJC_$_CLASS_METHODS_CAFPresetEntryListCharacteristic
+ __OBJC_$_CLASS_METHODS_CAFRetrieveMediaItemImagesControl
+ __OBJC_$_CLASS_METHODS_CAFSeekToPositionControl
+ __OBJC_$_CLASS_METHODS_CAFUserAuthorizationCharacteristic
+ __OBJC_$_CLASS_PROP_LIST_CAFASCAvailability
+ __OBJC_$_INSTANCE_METHODS_CAFASCAvailability
+ __OBJC_$_INSTANCE_METHODS_CAFApps
+ __OBJC_$_INSTANCE_METHODS_CAFAutomakerSetting(Localization)
+ __OBJC_$_INSTANCE_METHODS_CAFCar(Accessories|CAFNowPlaying)
+ __OBJC_$_INSTANCE_METHODS_CAFContacts
+ __OBJC_$_INSTANCE_METHODS_CAFDeviceLocale
+ __OBJC_$_INSTANCE_METHODS_CAFDeviceSettings
+ __OBJC_$_INSTANCE_METHODS_CAFIncomingCallPresentationCharacteristic
+ __OBJC_$_INSTANCE_METHODS_CAFMessages
+ __OBJC_$_INSTANCE_METHODS_CAFPhone
+ __OBJC_$_INSTANCE_METHODS_CAFPresetEntry
+ __OBJC_$_INSTANCE_METHODS_CAFPresetEntryCharacteristic
+ __OBJC_$_INSTANCE_METHODS_CAFPresetEntryList
+ __OBJC_$_INSTANCE_METHODS_CAFPresetEntryListCharacteristic
+ __OBJC_$_INSTANCE_METHODS_CAFProminenceInformation(Localization)
+ __OBJC_$_INSTANCE_METHODS_CAFRetrieveMediaItemImagesControl
+ __OBJC_$_INSTANCE_METHODS_CAFSeekToPositionControl
+ __OBJC_$_INSTANCE_METHODS_CAFUserAuthorizationCharacteristic
+ __OBJC_$_INSTANCE_VARIABLES_CAFASCAvailability
+ __OBJC_$_INSTANCE_VARIABLES_CAFPresetEntry
+ __OBJC_$_INSTANCE_VARIABLES_CAFPresetEntryList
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
+ __OBJC_$_PROP_LIST_CAFPresetEntry
+ __OBJC_$_PROP_LIST_CAFPresetEntryCharacteristic
+ __OBJC_$_PROP_LIST_CAFPresetEntryList
+ __OBJC_$_PROP_LIST_CAFPresetEntryListCharacteristic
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
+ __OBJC_CLASS_PROTOCOLS_$_CAFPresetEntryList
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
+ __OBJC_CLASS_RO_$_CAFPresetEntry
+ __OBJC_CLASS_RO_$_CAFPresetEntryCharacteristic
+ __OBJC_CLASS_RO_$_CAFPresetEntryList
+ __OBJC_CLASS_RO_$_CAFPresetEntryListCharacteristic
+ __OBJC_CLASS_RO_$_CAFRetrieveMediaItemImagesControl
+ __OBJC_CLASS_RO_$_CAFSeekToPositionControl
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
+ __OBJC_METACLASS_RO_$_CAFPresetEntry
+ __OBJC_METACLASS_RO_$_CAFPresetEntryCharacteristic
+ __OBJC_METACLASS_RO_$_CAFPresetEntryList
+ __OBJC_METACLASS_RO_$_CAFPresetEntryListCharacteristic
+ __OBJC_METACLASS_RO_$_CAFRetrieveMediaItemImagesControl
+ __OBJC_METACLASS_RO_$_CAFSeekToPositionControl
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
+ ___36-[CAFPresetEntryList initWithArray:]_block_invoke
+ ___43-[CAFNowPlaying seekToPosition:completion:]_block_invoke
+ ___44+[CAFAccessoryTypes handlerPriorityForType:]_block_invoke
+ ___54-[CAFSeekToPositionControl seekToPosition:completion:]_block_invoke
+ ___57-[CAFCar accessoriesForCategory:sortedByHandlerPriority:]_block_invoke
+ ___68-[CAFMediaSource retrieveMediaItemImagesWithIdentifiers:completion:]_block_invoke
+ ___87-[CAFRetrieveMediaItemImagesControl retrieveMediaItemImagesWithIdentifiers:completion:]_block_invoke
+ ___CAFASCAvailabilityLogging_block_invoke
+ ___block_descriptor_40_e8_32s_e39_q24?0"CAFAccessory"8"CAFAccessory"16ls32l8
+ _all.all
+ _all.onceToken
+ _handlerPriorityForType:._handlerPriorityForType
+ _handlerPriorityForType:.onceToken
+ _kCarDataProtocolHandlerNameCenterDP
+ _kCarDataProtocolHandlerNameClusterDP
+ _kCarDataProtocolHandlerNameCommunicationPlugin
+ _kCarDataProtocolHandlerNamePassengerDP
+ _kCarDataProtocolHandlerNameSecondaryClusterDP
- -[CAFASCTree routeSharingUserVisibleBrand]
- -[CAFEqualizerPresets hasPresetLabel]
- -[CAFEqualizerPresets presetLabelCharacteristic]
- -[CAFEqualizerPresets presetLabel]
- -[CAFEqualizerPresets registeredForPresetLabel]
- -[CAFEqualizerPresets registeredForSelectSettingEntryList]
- -[CAFEqualizerPresets registeredForSelectedEntryIndex]
- -[CAFEqualizerPresets selectSettingEntryListCharacteristic]
- -[CAFEqualizerPresets selectSettingEntryList]
- -[CAFEqualizerPresets selectedEntryIndexCharacteristic]
- -[CAFEqualizerPresets selectedEntryIndexRange]
- -[CAFEqualizerPresets selectedEntryIndex]
- -[CAFEqualizerPresets setSelectedEntryIndex:]
- -[CAFSoundDistributionPresets hasPresetLabel]
- -[CAFSoundDistributionPresets presetLabelCharacteristic]
- -[CAFSoundDistributionPresets presetLabel]
- -[CAFSoundDistributionPresets registeredForPresetLabel]
- -[CAFSoundDistributionPresets registeredForSelectSettingEntryList]
- -[CAFSoundDistributionPresets registeredForSelectedEntryIndex]
- -[CAFSoundDistributionPresets selectSettingEntryListCharacteristic]
- -[CAFSoundDistributionPresets selectSettingEntryList]
- -[CAFSoundDistributionPresets selectedEntryIndexCharacteristic]
- -[CAFSoundDistributionPresets selectedEntryIndexRange]
- -[CAFSoundDistributionPresets selectedEntryIndex]
- -[CAFSoundDistributionPresets setSelectedEntryIndex:]
- GCC_except_table16
- GCC_except_table22
- GCC_except_table37
- GCC_except_table49
- _CAFCharacteristicTypePresetLabel
- _OBJC_IVAR_$_CAFASCTree._routeSharingUserVisibleBrand
- __OBJC_$_INSTANCE_METHODS_CAFAutomakerSetting
- __OBJC_$_INSTANCE_METHODS_CAFCar(CAFNowPlaying|Accessories)
- __OBJC_$_INSTANCE_METHODS_CAFProminenceInformation
- __OBJC_$_PROP_LIST_CAFAutomakerSetting
- __OBJC_$_PROP_LIST_CAFProminenceInformation
CStrings:
+ "!1"
+ "#!"
+ "%s %@ defaultsDisabled=%@ denyListDisabled=%@ capabilityMode=%ld"
+ "%s %@ plugin configs unchanged"
+ "%{public}@ %s observing DisplayUnits on %{public}@ (%{public}@)"
+ "%{public}@ has no %{public}@ accessory on any preferred handler %{public}@, falling back to the accessory on %{public}@"
+ "%{public}@: Error parsing dictionary from PresetEntryList array - %{public}@"
+ "-[CAFASCAvailability isDisabledForSessionConfig:featureDenyList:]"
+ "-[CAFCarConfiguration _mergePluginConfigs:]"
+ "."
+ "0x0000000001A00001"
+ "0x0000000001B00001"
+ "0x000000000F00004F"
+ "0x0000000026000001"
+ "0x0000000026000002"
+ "0x0000000026000003"
+ "0x0000000027000002"
+ "0x0000000031000033"
+ "0x0000000032000036"
+ "0x000000003200003A"
+ "0x0000000033000012"
+ "0x0000000033000013"
+ "0x0000000041000026"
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
+ "Center_Display"
+ "Contacts"
+ "Declined"
+ "DeviceLocale"
+ "DeviceSettings"
+ "Homescreen"
+ "IncomingCallPresentation"
+ "Localizable"
+ "Messages"
+ "Passenger_Display"
+ "Phone"
+ "PlaybackRate"
+ "PreferredLanguages"
+ "PresetEntry"
+ "PresetEntryList"
+ "RecirculationModes"
+ "RetrieveMediaItemImages"
+ "SeekToPosition"
+ "SelectedPresetEntryIndex"
+ "Siri"
+ "SyncContacts"
+ "UserAuthorization"
+ "UserVisibleLabels"
+ "VehicleHandling"
+ "VehicleHandlingWithAI"
+ "VisibleSystem"
+ "hidden"
+ "identifiers"
+ "imageIdentifier"
+ "images"
+ "position"
+ "q24@?0@\"CAFAccessory\"8@\"CAFAccessory\"16"
+ "\x82A"
- "%s %@ routeSharing mode=%ld disabled=%@"
- "-[CAFCarConfiguration updateConfiguration:]"
- "-[CAFCarConfiguration updateConfiguration:pluginConfig:]"
- "-[CAFCarConfiguration updatePluginConfigs:]"
- "0x0000000033000010"
- "PresetLabel"
- "\x81"
```
