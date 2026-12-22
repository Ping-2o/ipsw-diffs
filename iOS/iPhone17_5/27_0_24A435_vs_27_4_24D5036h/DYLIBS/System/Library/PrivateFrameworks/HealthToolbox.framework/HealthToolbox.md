## HealthToolbox

> `/System/Library/PrivateFrameworks/HealthToolbox.framework/HealthToolbox`

```diff

-7027.0.72.2.7
-  __TEXT.__text: 0x62eec
-  __TEXT.__objc_methlist: 0x6f18
-  __TEXT.__cstring: 0x7881
-  __TEXT.__const: 0x1a6
-  __TEXT.__oslogstring: 0x18c2
-  __TEXT.__gcc_except_tab: 0xc00
+7027.3.6.0.0
+  __TEXT.__text: 0x69598
+  __TEXT.__objc_methlist: 0x7078
+  __TEXT.__cstring: 0x8359
+  __TEXT.__const: 0x1f4
+  __TEXT.__oslogstring: 0x1d1d
+  __TEXT.__gcc_except_tab: 0xc3c
   __TEXT.__dlopen_cstrs: 0x4b
   __TEXT.__ustring: 0x38
-  __TEXT.__constg_swiftt: 0x8c
-  __TEXT.__swift5_typeref: 0xc
-  __TEXT.__swift5_fieldmd: 0x20
-  __TEXT.__swift5_types: 0x8
-  __TEXT.__unwind_info: 0x19d8
-  __TEXT.__eh_frame: 0xb0
+  __TEXT.__constg_swiftt: 0xb8
+  __TEXT.__swift5_typeref: 0x30
+  __TEXT.__swift5_fieldmd: 0x30
+  __TEXT.__swift5_types: 0xc
+  __TEXT.__unwind_info: 0x1ad0
+  __TEXT.__eh_frame: 0x25c
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
   __DATA_CONST.__const: 0x1938
-  __DATA_CONST.__objc_classlist: 0x3e8
+  __DATA_CONST.__objc_classlist: 0x3f8
   __DATA_CONST.__objc_catlist: 0x58
   __DATA_CONST.__objc_protolist: 0x150
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x4830
+  __DATA_CONST.__objc_selrefs: 0x4890
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x288
-  __DATA_CONST.__objc_arraydata: 0x290
-  __DATA_CONST.__got: 0xc70
+  __DATA_CONST.__objc_arraydata: 0x2a8
+  __DATA_CONST.__got: 0xd00
   __AUTH_CONST.__const: 0x360
-  __AUTH_CONST.__cfstring: 0x5440
-  __AUTH_CONST.__objc_const: 0xb050
+  __AUTH_CONST.__cfstring: 0x5940
+  __AUTH_CONST.__objc_const: 0xb2d8
   __AUTH_CONST.__objc_intobj: 0x3a8
-  __AUTH_CONST.__objc_arrayobj: 0x1f8
+  __AUTH_CONST.__objc_arrayobj: 0x210
   __AUTH_CONST.__objc_floatobj: 0x70
   __AUTH_CONST.__objc_dictobj: 0x78
-  __AUTH_CONST.__auth_got: 0x710
-  __AUTH.__objc_data: 0x2300
-  __AUTH.__data: 0x130
-  __DATA.__objc_ivar: 0x68c
-  __DATA.__data: 0xff0
-  __DATA.__bss: 0x68
+  __AUTH_CONST.__auth_got: 0x988
+  __AUTH.__objc_data: 0x2400
+  __AUTH.__data: 0x158
+  __DATA.__objc_ivar: 0x6c0
+  __DATA.__data: 0x1040
+  __DATA.__bss: 0x60
   __DATA_DIRTY.__objc_data: 0x370
-  __DATA_DIRTY.__bss: 0x10
+  __DATA_DIRTY.__bss: 0x18
   - /System/Library/Frameworks/Contacts.framework/Contacts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /System/Library/Frameworks/PDFKit.framework/PDFKit
   - /System/Library/Frameworks/QuartzCore.framework/QuartzCore
   - /System/Library/Frameworks/UIKit.framework/UIKit
-  - /System/Library/PrivateFrameworks/ActivityRingsUI.framework/ActivityRingsUI
   - /System/Library/PrivateFrameworks/AppSupport.framework/AppSupport
   - /System/Library/PrivateFrameworks/AppleAccountUI.framework/AppleAccountUI
   - /System/Library/PrivateFrameworks/AssistantServices.framework/AssistantServices
   - /System/Library/PrivateFrameworks/AudioDataAnalysis.framework/AudioDataAnalysis
   - /System/Library/PrivateFrameworks/FeatureFlagsSupport.framework/FeatureFlagsSupport
-  - /System/Library/PrivateFrameworks/FitnessUI.framework/FitnessUI
   - /System/Library/PrivateFrameworks/HealthAppServices.framework/HealthAppServices
+  - /System/Library/PrivateFrameworks/HealthFoundationUI.framework/HealthFoundationUI
   - /System/Library/PrivateFrameworks/HealthMenstrualCycles.framework/HealthMenstrualCycles
   - /System/Library/PrivateFrameworks/HealthUI.framework/HealthUI
   - /System/Library/PrivateFrameworks/HeartRhythmUI.framework/HeartRhythmUI

   - /usr/lib/swift/libswiftUniformTypeIdentifiers.dylib
   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
+  - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: C19647DF-B0CE-30D9-9751-9D33CAFC018A
-  Functions: 2350
-  Symbols:   4517
-  CStrings:  1069
+  UUID: 5E8F6CD3-A273-3640-A67E-C4C086A6067E
+  Functions: 2435
+  Symbols:   4566
+  CStrings:  1132
 
Symbols:
+ -[WDAtrialFibrillationEventOverviewViewController initWithDisplayType:profile:mode:isDashboardEnabledProvider:]
+ -[WDAtrialFibrillationEventOverviewViewController isDashboardEnabledProvider]
+ -[WDBuddyFlowUserInfo _createWheelchairUseEntryItem]
+ -[WDBuddyFlowUserInfo setWheelchairUse:]
+ -[WDBuddyFlowUserInfo wheelchairUse]
+ -[WDBuddyFlowUserInfoViewController _dataEntryItemIndexForIndexPath:]
+ -[WDBuddyFlowUserInfoViewController _indexPathForDataEntryItemIndex:]
+ -[WDBuddyFlowUserInfoViewController _wheelchairFooterTitle]
+ -[WDBuddyFlowUserInfoViewController _wheelchairUseItemIndex]
+ -[WDBuddyFlowUserInfoViewController buddyFlowUserInfoDidUpdateValue:]
+ -[WDBuddyFlowUserInfoViewController numberOfSectionsInTableView:]
+ -[WDBuddyFlowUserInfoViewController tableView:titleForFooterInSection:]
+ -[WDDisplayTypeDataSourcesTableViewController _createHeaderView]
+ -[WDDisplayTypeDataSourcesTableViewController _sizeHeaderViewToFit]
+ -[WDDisplayTypeDataSourcesTableViewController viewDidLayoutSubviews]
+ -[WDElectrocardiogramOverviewViewController initWithDisplayType:profile:mode:isDashboardEnabledProvider:]
+ -[WDElectrocardiogramOverviewViewController isDashboardEnabledProvider]
+ -[WDExportManager _writeXMLWorkoutStrengthTraining:]
+ -[WDExportManager exportError]
+ -[WDExportManager setExportError:]
+ -[WDHealthReportListDataProvider sampleTypes]
+ -[WDHealthReportListDataProvider textForObject:]
+ -[WDOverheadSquatListDataProvider sampleTypes]
+ -[WDOverheadSquatListDataProvider textForObject:]
+ -[WDProfileTableViewCell _setupDescriptionConstraints]
+ -[WDProfileTableViewCell _syncDisplayValueText]
+ -[WDProfileTableViewCell _updateDescriptionLayout]
+ -[WDProfileTableViewCell descriptionText]
+ -[WDProfileTableViewCell setDescriptionText:]
+ -[WDStoredDataByCategoryViewController _displayType:matchesCapturedSampleType:]
+ GCC_except_table20
+ GCC_except_table34
+ GCC_except_table38
+ GCC_except_table44
+ GCC_except_table51
+ GCC_except_table65
+ GCC_except_table72
+ GCC_except_table86
+ GCC_except_table87
+ GCC_except_table98
+ _HKUIDeviceSpecificLocStr
+ _HKWheelchairUseDisplayName
+ _OBJC_CLASS_$_HKBilateralQuantitySample
+ _OBJC_CLASS_$_HKBilateralQuantityType
+ _OBJC_CLASS_$_HKHealthFactSampleType
+ _OBJC_CLASS_$_HKStaticDecimalPrecisionRule
+ _OBJC_CLASS_$_WDBilateralQuantityListDataProvider
+ _OBJC_CLASS_$_WDHealthReportListDataProvider
+ _OBJC_CLASS_$_WDOverheadSquatListDataProvider
+ _OBJC_IVAR_$_WDAtrialFibrillationEventOverviewViewController._isDashboardEnabledProvider
+ _OBJC_IVAR_$_WDBuddyFlowUserInfo._wheelchairUse
+ _OBJC_IVAR_$_WDDisplayTypeDataSourcesTableViewController._lastHeaderSizingMargins
+ _OBJC_IVAR_$_WDDisplayTypeDataSourcesTableViewController._lastHeaderSizingWidth
+ _OBJC_IVAR_$_WDElectrocardiogramOverviewViewController._isDashboardEnabledProvider
+ _OBJC_IVAR_$_WDExportManager._exportError
+ _OBJC_IVAR_$_WDProfileTableViewCell._accessibilitySizeDescriptionConstraints
+ _OBJC_IVAR_$_WDProfileTableViewCell._activeDescriptionConstraints
+ _OBJC_IVAR_$_WDProfileTableViewCell._descriptionLabel
+ _OBJC_IVAR_$_WDProfileTableViewCell._descriptionText
+ _OBJC_IVAR_$_WDProfileTableViewCell._displayNameCenterYConstraint
+ _OBJC_IVAR_$_WDProfileTableViewCell._displayValueCenterYConstraint
+ _OBJC_IVAR_$_WDProfileTableViewCell._normalSizeDescriptionConstraints
+ _OBJC_METACLASS_$_WDBilateralQuantityListDataProvider
+ _OBJC_METACLASS_$_WDHealthReportListDataProvider
+ _OBJC_METACLASS_$_WDOverheadSquatListDataProvider
+ __DATA_WDBilateralQuantityListDataProvider
+ __INSTANCE_METHODS_WDBilateralQuantityListDataProvider
+ __METACLASS_DATA_WDBilateralQuantityListDataProvider
+ __OBJC_$_INSTANCE_METHODS_WDExportManager(HealthToolbox|HealthToolbox1)
+ __OBJC_$_INSTANCE_METHODS_WDHealthReportListDataProvider
+ __OBJC_$_INSTANCE_METHODS_WDOverheadSquatListDataProvider
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_WDBuddyFlowUserInfoDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_WDBuddyFlowUserInfoDelegate
+ __OBJC_$_PROTOCOL_REFS_WDBuddyFlowUserInfoDelegate
+ __OBJC_CLASS_RO_$_WDHealthReportListDataProvider
+ __OBJC_CLASS_RO_$_WDOverheadSquatListDataProvider
+ __OBJC_LABEL_PROTOCOL_$_WDBuddyFlowUserInfoDelegate
+ __OBJC_METACLASS_RO_$_WDHealthReportListDataProvider
+ __OBJC_METACLASS_RO_$_WDOverheadSquatListDataProvider
+ __OBJC_PROTOCOL_$_WDBuddyFlowUserInfoDelegate
+ ___61-[WDBuddyFlowUserInfoViewController _saveDataWithCompletion:]_block_invoke_3
+ ___block_descriptor_56_e8_32s40s48s_e56_v36?0"HKWorkoutRouteQuery"8"NSArray"16B24"NSError"28ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40r48r56r_e47_v32?0"HKSampleQuery"8"NSArray"16"NSError"24lr40l8r48l8r56l8s32l8
+ ___block_descriptor_64_e8_32s40s48s56s_e28_v24?0"NSData"8"NSError"16ls32l8s40l8s48l8s56l8
+ ___swift_destroy_boxed_opaque_existential_0
+ __swiftEmptyArrayStorage
+ __swift_stdlib_malloc_size
+ __swift_stdlib_reportUnimplementedInitializer
+ _malloc_size
+ _memcpy
+ _memmove
+ _objc_allocWithZone
+ _os_unfair_recursive_lock_lock
+ _swift_arrayInitWithCopy
+ _swift_dynamicCastObjCClass
+ _swift_getObjectType
+ _swift_isUniquelyReferenced_nonNull_native
+ _swift_release_x19
+ _swift_release_x21
+ _swift_release_x25
+ _swift_release_x8
+ _swift_task_isCurrentExecutor
+ _swift_task_reportUnexpectedExecutor
+ _swift_unknownObjectRetain
+ _symbolic So24WDSampleListDataProviderC
+ _symbolic _____ 13HealthToolbox35WDBilateralQuantityListDataProviderC
- +[HBXFitnessManager divingFitnessNonGradientTextColor]
- +[HBXFitnessManager fitnessIconFor:]
- +[HBXFitnessManager fitnessNonGradientTextColor]
- -[WDAtrialFibrillationEventOverviewViewController initWithDisplayType:profile:mode:]
- -[WDBuddyFlowUserInfoViewController _keyboardWillChangeFrame:]
- -[WDBuddyFlowUserInfoViewController supportedInterfaceOrientations]
- -[WDElectrocardiogramDataMetadataViewController supportedInterfaceOrientations]
- -[WDElectrocardiogramOverviewViewController initWithDisplayType:profile:mode:]
- -[WDElectrocardiogramPDFViewController overrideMask]
- GCC_except_table16
- GCC_except_table19
- GCC_except_table33
- GCC_except_table35
- GCC_except_table40
- GCC_except_table52
- GCC_except_table62
- GCC_except_table68
- GCC_except_table83
- GCC_except_table84
- GCC_except_table95
- _CGRectIntersection
- _CGRectIsNull
- _FIUIStaticWorkoutIconImage
- _OBJC_CLASS_$_ARUIMetricColors
- _OBJC_CLASS_$_FIUIWorkoutActivityType
- _OBJC_CLASS_$_HBXFitnessManager
- _OBJC_METACLASS_$_HBXFitnessManager
- _OUTLINED_FUNCTION_5
- _UIKeyboardAnimationCurveUserInfoKey
- _UIKeyboardAnimationDurationUserInfoKey
- _UIKeyboardFrameEndUserInfoKey
- _UIKeyboardWillChangeFrameNotification
- __OBJC_$_CLASS_METHODS_HBXFitnessManager
- __OBJC_$_INSTANCE_METHODS_WDExportManager(HealthToolbox)
- __OBJC_$_PROTOCOL_INSTANCE_METHODS_UIInterfaceOrientationMaskOverride
- __OBJC_$_PROTOCOL_METHOD_TYPES_UIInterfaceOrientationMaskOverride
- __OBJC_$_PROTOCOL_REFS_UIInterfaceOrientationMaskOverride
- __OBJC_CLASS_PROTOCOLS_$_WDElectrocardiogramPDFViewController
- __OBJC_CLASS_RO_$_HBXFitnessManager
- __OBJC_LABEL_PROTOCOL_$_UIInterfaceOrientationMaskOverride
- __OBJC_METACLASS_RO_$_HBXFitnessManager
- __OBJC_PROTOCOL_$_UIInterfaceOrientationMaskOverride
- ___36-[WDExportManager _writeWorkoutType]_block_invoke_2
- ___38-[WDExportManager _writeAudiogramType]_block_invoke_2
- ___38-[WDExportManager _writeCategoryType:]_block_invoke_2
- ___40-[WDExportManager _writeDataForVisionRx]_block_invoke_2
- ___41-[WDExportManager _writeCorrelationType:]_block_invoke_2
- ___41-[WDExportManager _writeHRVAndTachograms]_block_invoke_2
- ___41-[WDExportManager _writePrescriptionType]_block_invoke_2
- ___42-[WDExportManager _writeActivitySummaries]_block_invoke_2
- ___58-[WDExportManager _writeWorkoutRouteForWorkout:semaphore:]_block_invoke_2
- ___62-[WDBuddyFlowUserInfoViewController _keyboardWillChangeFrame:]_block_invoke
- ___block_descriptor_48_e8_32s40s_e56_v36?0"HKWorkoutRouteQuery"8"NSArray"16B24"NSError"28ls32l8s40l8
- ___block_descriptor_56_e8_32s40r48r_e47_v32?0"HKSampleQuery"8"NSArray"16"NSError"24lr40l8r48l8s32l8
- ___block_descriptor_56_e8_32s40s48s_e28_v24?0"NSData"8"NSError"16ls32l8s40l8s48l8
- _os_unfair_recursive_lock_lock_with_options
- _swift_release_x23
CStrings:
+ "\n<!-- HealthKit Export Version: 17 -->\n<!ELEMENT HealthData (ExportDate,Me,(Record|Correlation|Workout|ActivitySummary|ClinicalRecord|Audiogram|VisionPrescription)*)>\n<!ATTLIST HealthData\n  locale CDATA #REQUIRED\n>\n<!ELEMENT ExportDate EMPTY>\n<!ATTLIST ExportDate\n  value CDATA #REQUIRED\n>\n<!ELEMENT Me EMPTY>\n<!ATTLIST Me\n  HKCharacteristicTypeIdentifierDateOfBirth                   CDATA #REQUIRED\n  HKCharacteristicTypeIdentifierBiologicalSex                 CDATA #REQUIRED\n  HKCharacteristicTypeIdentifierBloodType                     CDATA #REQUIRED\n  HKCharacteristicTypeIdentifierFitzpatrickSkinType           CDATA #REQUIRED\n  HKCharacteristicTypeIdentifierCardioFitnessMedicationsUse   CDATA #REQUIRED\n>\n<!ELEMENT Record ((MetadataEntry|HeartRateVariabilityMetadataList)*)>\n<!ATTLIST Record\n  type          CDATA #REQUIRED\n  unit          CDATA #IMPLIED\n  value         CDATA #IMPLIED\n  sourceName    CDATA #REQUIRED\n  sourceVersion CDATA #IMPLIED\n  device        CDATA #IMPLIED\n  creationDate  CDATA #IMPLIED\n  startDate     CDATA #REQUIRED\n  endDate       CDATA #REQUIRED\n>\n<!-- Note: Any Records that appear as children of a correlation also appear as top-level records in this document. -->\n<!ELEMENT Correlation ((MetadataEntry|Record)*)>\n<!ATTLIST Correlation\n  type          CDATA #REQUIRED\n  sourceName    CDATA #REQUIRED\n  sourceVersion CDATA #IMPLIED\n  device        CDATA #IMPLIED\n  creationDate  CDATA #IMPLIED\n  startDate     CDATA #REQUIRED\n  endDate       CDATA #REQUIRED\n>\n<!-- Note: Any Records that appear as children of a Workout also appear as top-level records in this document. -->\n<!ELEMENT Workout ((MetadataEntry|WorkoutEvent|WorkoutRoute|WorkoutStatistics|WorkoutActivity|WorkoutZoneGroup|WorkoutStrengthTraining|Record)*)>\n<!ATTLIST Workout\n  workoutActivityType   CDATA #REQUIRED\n  duration              CDATA #IMPLIED\n  durationUnit          CDATA #IMPLIED\n  totalDistance         CDATA #IMPLIED\n  totalDistanceUnit     CDATA #IMPLIED\n  totalEnergyBurned     CDATA #IMPLIED\n  totalEnergyBurnedUnit CDATA #IMPLIED\n  sourceName            CDATA #REQUIRED\n  sourceVersion         CDATA #IMPLIED\n  device                CDATA #IMPLIED\n  creationDate          CDATA #IMPLIED\n  startDate             CDATA #REQUIRED\n  endDate               CDATA #REQUIRED\n>\n<!ELEMENT WorkoutActivity ((MetadataEntry|WorkoutEvent|WorkoutStatistics|WorkoutZoneGroup)*)>\n<!ATTLIST WorkoutActivity\n  uuid                 CDATA #REQUIRED\n  startDate            CDATA #REQUIRED\n  endDate              CDATA #IMPLIED\n  duration             CDATA #IMPLIED\n  durationUnit         CDATA #IMPLIED\n>\n<!ELEMENT WorkoutEvent ((MetadataEntry)*)>\n<!ATTLIST WorkoutEvent\n  type                 CDATA #REQUIRED\n  date                 CDATA #REQUIRED\n  duration             CDATA #IMPLIED\n  durationUnit         CDATA #IMPLIED\n>\n<!ELEMENT WorkoutStatistics EMPTY>\n<!ATTLIST WorkoutStatistics\n  type                 CDATA #REQUIRED\n  startDate            CDATA #REQUIRED\n  endDate              CDATA #REQUIRED\n  average              CDATA #IMPLIED\n  minimum              CDATA #IMPLIED\n  maximum              CDATA #IMPLIED\n  sum                  CDATA #IMPLIED\n  unit                 CDATA #IMPLIED\n>\n<!ELEMENT WorkoutRoute ((MetadataEntry|FileReference)*)>\n<!ATTLIST WorkoutRoute\n  sourceName    CDATA #REQUIRED\n  sourceVersion CDATA #IMPLIED\n  device        CDATA #IMPLIED\n  creationDate  CDATA #IMPLIED\n  startDate     CDATA #REQUIRED\n  endDate       CDATA #REQUIRED\n>\n<!ELEMENT WorkoutZoneGroup ((WorkoutZone)*)>\n<!ATTLIST WorkoutZoneGroup\n  type              CDATA #REQUIRED\n  source            CDATA #REQUIRED\n  unit              CDATA #REQUIRED\n>\n<!ELEMENT WorkoutZone EMPTY>\n<!ATTLIST WorkoutZone\n  minimum      CDATA #IMPLIED\n  maximum      CDATA #IMPLIED\n  duration     CDATA #REQUIRED\n  durationUnit CDATA #REQUIRED\n>\n<!ELEMENT WorkoutStrengthTraining ((StrengthExercise|Rest)*)>\n<!ELEMENT StrengthExercise ((StrengthSet|Rest)*)>\n<!ATTLIST StrengthExercise\n  type         CDATA #REQUIRED\n  startDate    CDATA #REQUIRED\n  endDate      CDATA #IMPLIED\n  muscleGroups CDATA #IMPLIED\n>\n<!ELEMENT StrengthSet ((StrengthMetric)*)>\n<!ATTLIST StrengthSet\n  duration     CDATA #IMPLIED\n  durationUnit CDATA #IMPLIED\n>\n<!ELEMENT StrengthMetric EMPTY>\n<!ATTLIST StrengthMetric\n  side         CDATA #REQUIRED\n  repCount     CDATA #REQUIRED\n  weight       CDATA #IMPLIED\n  weightUnit   CDATA #IMPLIED\n  equipment    CDATA #IMPLIED\n>\n<!ELEMENT Rest EMPTY>\n<!ATTLIST Rest\n  side         CDATA #REQUIRED\n  startDate    CDATA #REQUIRED\n  endDate      CDATA #IMPLIED\n>\n<!ELEMENT FileReference EMPTY>\n<!ATTLIST FileReference\n  path CDATA #REQUIRED\n>\n<!ELEMENT ActivitySummary EMPTY>\n<!ATTLIST ActivitySummary\n  dateComponents           CDATA #IMPLIED\n  activeEnergyBurned       CDATA #IMPLIED\n  activeEnergyBurnedGoal   CDATA #IMPLIED\n  activeEnergyBurnedUnit   CDATA #IMPLIED\n  appleMoveTime            CDATA #IMPLIED\n  appleMoveTimeGoal        CDATA #IMPLIED\n  appleExerciseTime        CDATA #IMPLIED\n  appleExerciseTimeGoal    CDATA #IMPLIED\n  appleStandHours          CDATA #IMPLIED\n  appleStandHoursGoal      CDATA #IMPLIED\n>\n<!ELEMENT MetadataEntry EMPTY>\n<!ATTLIST MetadataEntry\n  key   CDATA #REQUIRED\n  value CDATA #REQUIRED\n>\n<!-- Note: Heart Rate Variability records captured by Apple Watch may include an associated list of instantaneous beats-per-minute readings. -->\n<!ELEMENT HeartRateVariabilityMetadataList (InstantaneousBeatsPerMinute*)>\n<!ELEMENT InstantaneousBeatsPerMinute EMPTY>\n<!ATTLIST InstantaneousBeatsPerMinute\n  bpm  CDATA #REQUIRED\n  time CDATA #REQUIRED\n>\n<!ELEMENT ClinicalRecord EMPTY>\n<!ATTLIST ClinicalRecord\n  type              CDATA #REQUIRED\n  identifier        CDATA #REQUIRED\n  sourceName        CDATA #REQUIRED\n  sourceURL         CDATA #REQUIRED\n  fhirVersion       CDATA #REQUIRED\n  receivedDate      CDATA #REQUIRED\n  resourceFilePath  CDATA #REQUIRED\n>\n<!ELEMENT Audiogram ((MetadataEntry|SensitivityPoint)*)>\n<!ATTLIST Audiogram\n  type          CDATA #REQUIRED\n  sourceName    CDATA #REQUIRED\n  sourceVersion CDATA #IMPLIED\n  device        CDATA #IMPLIED\n  creationDate  CDATA #IMPLIED\n  startDate     CDATA #REQUIRED\n  endDate       CDATA #REQUIRED\n>\n<!ELEMENT SensitivityPoint EMPTY>\n<!ATTLIST SensitivityPoint\n  frequencyValue   CDATA #REQUIRED\n  frequencyUnit    CDATA #REQUIRED\n  leftEarValue     CDATA #IMPLIED\n  leftEarUnit      CDATA #IMPLIED\n  leftEarMasked      CDATA #IMPLIED\n  leftEarClampingRangeLowerBound   CDATA #IMPLIED\n  leftEarClampingRangeUpperBound   CDATA #IMPLIED\n  rightEarValue    CDATA #IMPLIED\n  rightEarUnit     CDATA #IMPLIED\n  rightEarMasked      CDATA #IMPLIED\n  rightEarClampingRangeLowerBound  CDATA #IMPLIED\n  rightEarClampingRangeUpperBound  CDATA #IMPLIED\n>\n<!ELEMENT VisionPrescription ((RightEye|LeftEye|Attachment|MetadataEntry)*)>\n<!ATTLIST VisionPrescription\n  type             CDATA #REQUIRED\n  dateIssued       CDATA #REQUIRED\n  expirationDate   CDATA #IMPLIED\n  brand            CDATA #IMPLIED\n>\n<!ELEMENT RightEye EMPTY>\n<!ATTLIST RightEye\n  sphere           CDATA #IMPLIED\n  sphereUnit       CDATA #IMPLIED\n  cylinder         CDATA #IMPLIED\n  cylinderUnit     CDATA #IMPLIED\n  axis             CDATA #IMPLIED\n  axisUnit         CDATA #IMPLIED\n  add              CDATA #IMPLIED\n  addUnit          CDATA #IMPLIED\n  vertex           CDATA #IMPLIED\n  vertexUnit       CDATA #IMPLIED\n  prismAmount      CDATA #IMPLIED\n  prismAmountUnit  CDATA #IMPLIED\n  prismAngle       CDATA #IMPLIED\n  prismAngleUnit   CDATA #IMPLIED\n  farPD            CDATA #IMPLIED\n  farPDUnit        CDATA #IMPLIED\n  nearPD           CDATA #IMPLIED\n  nearPDUnit       CDATA #IMPLIED\n  baseCurve        CDATA #IMPLIED\n  baseCurveUnit    CDATA #IMPLIED\n  diameter         CDATA #IMPLIED\n  diameterUnit     CDATA #IMPLIED\n>\n<!ELEMENT LeftEye EMPTY>\n<!ATTLIST LeftEye\n  sphere           CDATA #IMPLIED\n  sphereUnit       CDATA #IMPLIED\n  cylinder         CDATA #IMPLIED\n  cylinderUnit     CDATA #IMPLIED\n  axis             CDATA #IMPLIED\n  axisUnit         CDATA #IMPLIED\n  add              CDATA #IMPLIED\n  addUnit          CDATA #IMPLIED\n  vertex           CDATA #IMPLIED\n  vertexUnit       CDATA #IMPLIED\n  prismAmount      CDATA #IMPLIED\n  prismAmountUnit  CDATA #IMPLIED\n  prismAngle       CDATA #IMPLIED\n  prismAngleUnit   CDATA #IMPLIED\n  farPD            CDATA #IMPLIED\n  farPDUnit        CDATA #IMPLIED\n  nearPD           CDATA #IMPLIED\n  nearPDUnit       CDATA #IMPLIED\n  baseCurve        CDATA #IMPLIED\n  baseCurveUnit    CDATA #IMPLIED\n  diameter         CDATA #IMPLIED\n  diameterUnit     CDATA #IMPLIED\n>\n<!ELEMENT Attachment EMPTY>\n<!ATTLIST Attachment\n  identifier       CDATA #IMPLIED\n>\n"
+ "BILATERAL_NO_DATA"
+ "BILATERAL_RIGHT_"
+ "Error appending workout route locations to GPX: %{public}@"
+ "Failed to close archive for export data: %{public}@"
+ "Failed to fetch attachments for vision prescription: %{public}@"
+ "Failed to fetch data for vision prescription attachment %{public}@: %{public}@"
+ "Failed to generate archive for export data: %{public}@"
+ "Failed to save wheelchair use in buddy: %@"
+ "Failed to write vision prescription attachment data to file: %{public}@"
+ "HealthRecords.healthplugin"
+ "HealthToolbox.WDBilateralQuantityListDataProvider"
+ "HealthToolbox/WDBilateralQuantityListDataProvider.swift"
+ "HealthUI-Localizable-Assessments"
+ "PRESENCE_NOT_PRESENT"
+ "PRESENCE_PRESENT"
+ "Query for activity summaries failed during export attempt: %{public}@"
+ "Query for audiogram samples failed during export attempt: %{public}@"
+ "Query for category type %{public}@ failed during export attempt: %{public}@"
+ "Query for correlation type %{public}@ failed during export attempt: %{public}@"
+ "Query for heart rate variability samples failed during export attempt: %{public}@"
+ "Query for vision prescription samples failed during export attempt: %{public}@"
+ "Query for workout effort score samples failed during export attempt: %{public}@"
+ "Query for workout route samples failed during export attempt: %{public}@"
+ "Query for workout samples failed during export attempt: %{public}@"
+ "StrengthExercise"
+ "SurveyKitAppPlugin.healthplugin"
+ "Unable to write health record document to file."
+ "Unable to write health record document to file: %{public}@"
+ "Unable to write vision prescription attachment data to file."
+ "WDAtrialFibrillationEventOverviewViewController:recomputeTotalSampleCount"
+ "WDDisplayTypeDataSourcesTableViewController:_fetchDataSourcesForSampleType"
+ "WDDocumentListDataProvider:createQueryForSampleType"
+ "WDDocumentListDataProvider:refineSamplesWithCompletion"
+ "WDDocumentOverviewViewController:_recomputeTotalReportCount"
+ "WDElectrocardiogramFilterDataProvider:_countQueryForType"
+ "WDExertionDataFetcher:start"
+ "WDExportManager:_exportElectrocardiogramsWithName"
+ "WDExportManager:_exportHealthRecords"
+ "WDExportManager:_queryForSamplesOfType"
+ "WDExportManager:_writeActivitySummaries"
+ "WDExportManager:_writeAudiogramType"
+ "WDExportManager:_writeCategoryType"
+ "WDExportManager:_writeCorrelationType"
+ "WDExportManager:_writeDataForWorkoutRoutes"
+ "WDExportManager:_writeEffortScoresForWorkout"
+ "WDExportManager:_writeHRVAndTachograms"
+ "WDExportManager:_writeMedicalRecords"
+ "WDExportManager:_writePrescriptionType"
+ "WDExportManager:_writeWorkoutRouteForWorkout"
+ "WDExportManager:_writeWorkoutType"
+ "WDHeartEventListDataProvider:associatedHeartRatePerEvent"
+ "WDHeartEventListDataProvider:events:%@"
+ "WDHeartbeatSequenceListDataProvider:createQueryForSampleType"
+ "WDSampleListDataProvider:createQueryForSampleType:%@"
+ "WDSampleListStatisticsDataProvider:complete:%@"
+ "WDSampleListStatisticsDataProvider:partial:%@"
+ "WDWorkoutRouteListDataProvider:createQueryForSampleType"
+ "WHEELCHAIR_USE"
+ "WHEELCHAIR_USE_COREMOTION_TEXT"
+ "WHEELCHAIR_USE_COREMOTION_TEXT_TINKER_%@"
+ "WheelchairUseEntry"
+ "WorkoutStrengthTraining"
+ "init()"
+ "wheelchairUse"
- "\n<!-- HealthKit Export Version: 17 -->\n<!ELEMENT HealthData (ExportDate,Me,(Record|Correlation|Workout|ActivitySummary|ClinicalRecord|Audiogram|VisionPrescription)*)>\n<!ATTLIST HealthData\n  locale CDATA #REQUIRED\n>\n<!ELEMENT ExportDate EMPTY>\n<!ATTLIST ExportDate\n  value CDATA #REQUIRED\n>\n<!ELEMENT Me EMPTY>\n<!ATTLIST Me\n  HKCharacteristicTypeIdentifierDateOfBirth                   CDATA #REQUIRED\n  HKCharacteristicTypeIdentifierBiologicalSex                 CDATA #REQUIRED\n  HKCharacteristicTypeIdentifierBloodType                     CDATA #REQUIRED\n  HKCharacteristicTypeIdentifierFitzpatrickSkinType           CDATA #REQUIRED\n  HKCharacteristicTypeIdentifierCardioFitnessMedicationsUse   CDATA #REQUIRED\n>\n<!ELEMENT Record ((MetadataEntry|HeartRateVariabilityMetadataList)*)>\n<!ATTLIST Record\n  type          CDATA #REQUIRED\n  unit          CDATA #IMPLIED\n  value         CDATA #IMPLIED\n  sourceName    CDATA #REQUIRED\n  sourceVersion CDATA #IMPLIED\n  device        CDATA #IMPLIED\n  creationDate  CDATA #IMPLIED\n  startDate     CDATA #REQUIRED\n  endDate       CDATA #REQUIRED\n>\n<!-- Note: Any Records that appear as children of a correlation also appear as top-level records in this document. -->\n<!ELEMENT Correlation ((MetadataEntry|Record)*)>\n<!ATTLIST Correlation\n  type          CDATA #REQUIRED\n  sourceName    CDATA #REQUIRED\n  sourceVersion CDATA #IMPLIED\n  device        CDATA #IMPLIED\n  creationDate  CDATA #IMPLIED\n  startDate     CDATA #REQUIRED\n  endDate       CDATA #REQUIRED\n>\n<!-- Note: Any Records that appear as children of a Workout also appear as top-level records in this document. -->\n<!ELEMENT Workout ((MetadataEntry|WorkoutEvent|WorkoutRoute|WorkoutStatistics|WorkoutActivity|WorkoutZoneGroup|Record)*)>\n<!ATTLIST Workout\n  workoutActivityType   CDATA #REQUIRED\n  duration              CDATA #IMPLIED\n  durationUnit          CDATA #IMPLIED\n  totalDistance         CDATA #IMPLIED\n  totalDistanceUnit     CDATA #IMPLIED\n  totalEnergyBurned     CDATA #IMPLIED\n  totalEnergyBurnedUnit CDATA #IMPLIED\n  sourceName            CDATA #REQUIRED\n  sourceVersion         CDATA #IMPLIED\n  device                CDATA #IMPLIED\n  creationDate          CDATA #IMPLIED\n  startDate             CDATA #REQUIRED\n  endDate               CDATA #REQUIRED\n>\n<!ELEMENT WorkoutActivity ((MetadataEntry|WorkoutEvent|WorkoutStatistics|WorkoutZoneGroup)*)>\n<!ATTLIST WorkoutActivity\n  uuid                 CDATA #REQUIRED\n  startDate            CDATA #REQUIRED\n  endDate              CDATA #IMPLIED\n  duration             CDATA #IMPLIED\n  durationUnit         CDATA #IMPLIED\n>\n<!ELEMENT WorkoutEvent ((MetadataEntry)*)>\n<!ATTLIST WorkoutEvent\n  type                 CDATA #REQUIRED\n  date                 CDATA #REQUIRED\n  duration             CDATA #IMPLIED\n  durationUnit         CDATA #IMPLIED\n>\n<!ELEMENT WorkoutStatistics EMPTY>\n<!ATTLIST WorkoutStatistics\n  type                 CDATA #REQUIRED\n  startDate            CDATA #REQUIRED\n  endDate              CDATA #REQUIRED\n  average              CDATA #IMPLIED\n  minimum              CDATA #IMPLIED\n  maximum              CDATA #IMPLIED\n  sum                  CDATA #IMPLIED\n  unit                 CDATA #IMPLIED\n>\n<!ELEMENT WorkoutRoute ((MetadataEntry|FileReference)*)>\n<!ATTLIST WorkoutRoute\n  sourceName    CDATA #REQUIRED\n  sourceVersion CDATA #IMPLIED\n  device        CDATA #IMPLIED\n  creationDate  CDATA #IMPLIED\n  startDate     CDATA #REQUIRED\n  endDate       CDATA #REQUIRED\n>\n<!ELEMENT WorkoutZoneGroup ((WorkoutZone)*)>\n<!ATTLIST WorkoutZoneGroup\n  type              CDATA #REQUIRED\n  source            CDATA #REQUIRED\n  unit              CDATA #REQUIRED\n>\n<!ELEMENT WorkoutZone EMPTY>\n<!ATTLIST WorkoutZone\n  minimum      CDATA #IMPLIED\n  maximum      CDATA #IMPLIED\n  duration     CDATA #REQUIRED\n  durationUnit CDATA #REQUIRED\n>\n<!ELEMENT FileReference EMPTY>\n<!ATTLIST FileReference\n  path CDATA #REQUIRED\n>\n<!ELEMENT ActivitySummary EMPTY>\n<!ATTLIST ActivitySummary\n  dateComponents           CDATA #IMPLIED\n  activeEnergyBurned       CDATA #IMPLIED\n  activeEnergyBurnedGoal   CDATA #IMPLIED\n  activeEnergyBurnedUnit   CDATA #IMPLIED\n  appleMoveTime            CDATA #IMPLIED\n  appleMoveTimeGoal        CDATA #IMPLIED\n  appleExerciseTime        CDATA #IMPLIED\n  appleExerciseTimeGoal    CDATA #IMPLIED\n  appleStandHours          CDATA #IMPLIED\n  appleStandHoursGoal      CDATA #IMPLIED\n>\n<!ELEMENT MetadataEntry EMPTY>\n<!ATTLIST MetadataEntry\n  key   CDATA #REQUIRED\n  value CDATA #REQUIRED\n>\n<!-- Note: Heart Rate Variability records captured by Apple Watch may include an associated list of instantaneous beats-per-minute readings. -->\n<!ELEMENT HeartRateVariabilityMetadataList (InstantaneousBeatsPerMinute*)>\n<!ELEMENT InstantaneousBeatsPerMinute EMPTY>\n<!ATTLIST InstantaneousBeatsPerMinute\n  bpm  CDATA #REQUIRED\n  time CDATA #REQUIRED\n>\n<!ELEMENT ClinicalRecord EMPTY>\n<!ATTLIST ClinicalRecord\n  type              CDATA #REQUIRED\n  identifier        CDATA #REQUIRED\n  sourceName        CDATA #REQUIRED\n  sourceURL         CDATA #REQUIRED\n  fhirVersion       CDATA #REQUIRED\n  receivedDate      CDATA #REQUIRED\n  resourceFilePath  CDATA #REQUIRED\n>\n<!ELEMENT Audiogram ((MetadataEntry|SensitivityPoint)*)>\n<!ATTLIST Audiogram\n  type          CDATA #REQUIRED\n  sourceName    CDATA #REQUIRED\n  sourceVersion CDATA #IMPLIED\n  device        CDATA #IMPLIED\n  creationDate  CDATA #IMPLIED\n  startDate     CDATA #REQUIRED\n  endDate       CDATA #REQUIRED\n>\n<!ELEMENT SensitivityPoint EMPTY>\n<!ATTLIST SensitivityPoint\n  frequencyValue   CDATA #REQUIRED\n  frequencyUnit    CDATA #REQUIRED\n  leftEarValue     CDATA #IMPLIED\n  leftEarUnit      CDATA #IMPLIED\n  leftEarMasked      CDATA #IMPLIED\n  leftEarClampingRangeLowerBound   CDATA #IMPLIED\n  leftEarClampingRangeUpperBound   CDATA #IMPLIED\n  rightEarValue    CDATA #IMPLIED\n  rightEarUnit     CDATA #IMPLIED\n  rightEarMasked      CDATA #IMPLIED\n  rightEarClampingRangeLowerBound  CDATA #IMPLIED\n  rightEarClampingRangeUpperBound  CDATA #IMPLIED\n>\n<!ELEMENT VisionPrescription ((RightEye|LeftEye|Attachment|MetadataEntry)*)>\n<!ATTLIST VisionPrescription\n  type             CDATA #REQUIRED\n  dateIssued       CDATA #REQUIRED\n  expirationDate   CDATA #IMPLIED\n  brand            CDATA #IMPLIED\n>\n<!ELEMENT RightEye EMPTY>\n<!ATTLIST RightEye\n  sphere           CDATA #IMPLIED\n  sphereUnit       CDATA #IMPLIED\n  cylinder         CDATA #IMPLIED\n  cylinderUnit     CDATA #IMPLIED\n  axis             CDATA #IMPLIED\n  axisUnit         CDATA #IMPLIED\n  add              CDATA #IMPLIED\n  addUnit          CDATA #IMPLIED\n  vertex           CDATA #IMPLIED\n  vertexUnit       CDATA #IMPLIED\n  prismAmount      CDATA #IMPLIED\n  prismAmountUnit  CDATA #IMPLIED\n  prismAngle       CDATA #IMPLIED\n  prismAngleUnit   CDATA #IMPLIED\n  farPD            CDATA #IMPLIED\n  farPDUnit        CDATA #IMPLIED\n  nearPD           CDATA #IMPLIED\n  nearPDUnit       CDATA #IMPLIED\n  baseCurve        CDATA #IMPLIED\n  baseCurveUnit    CDATA #IMPLIED\n  diameter         CDATA #IMPLIED\n  diameterUnit     CDATA #IMPLIED\n>\n<!ELEMENT LeftEye EMPTY>\n<!ATTLIST LeftEye\n  sphere           CDATA #IMPLIED\n  sphereUnit       CDATA #IMPLIED\n  cylinder         CDATA #IMPLIED\n  cylinderUnit     CDATA #IMPLIED\n  axis             CDATA #IMPLIED\n  axisUnit         CDATA #IMPLIED\n  add              CDATA #IMPLIED\n  addUnit          CDATA #IMPLIED\n  vertex           CDATA #IMPLIED\n  vertexUnit       CDATA #IMPLIED\n  prismAmount      CDATA #IMPLIED\n  prismAmountUnit  CDATA #IMPLIED\n  prismAngle       CDATA #IMPLIED\n  prismAngleUnit   CDATA #IMPLIED\n  farPD            CDATA #IMPLIED\n  farPDUnit        CDATA #IMPLIED\n  nearPD           CDATA #IMPLIED\n  nearPDUnit       CDATA #IMPLIED\n  baseCurve        CDATA #IMPLIED\n  baseCurveUnit    CDATA #IMPLIED\n  diameter         CDATA #IMPLIED\n  diameterUnit     CDATA #IMPLIED\n>\n<!ELEMENT Attachment EMPTY>\n<!ATTLIST Attachment\n  identifier       CDATA #IMPLIED\n>\n"
- "!)"
```
