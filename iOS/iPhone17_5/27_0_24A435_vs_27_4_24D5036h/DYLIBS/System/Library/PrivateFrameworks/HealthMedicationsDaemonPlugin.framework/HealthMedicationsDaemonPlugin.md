## HealthMedicationsDaemonPlugin

> `/System/Library/PrivateFrameworks/HealthMedicationsDaemonPlugin.framework/HealthMedicationsDaemonPlugin`

```diff

-7027.0.72.2.7
-  __TEXT.__text: 0x55c90
-  __TEXT.__objc_methlist: 0x4604
-  __TEXT.__const: 0x192
-  __TEXT.__cstring: 0x6610
+7027.3.6.0.0
+  __TEXT.__text: 0x6b34c
+  __TEXT.__delay_stubs: 0x40
+  __TEXT.__delay_helper: 0xa4
+  __TEXT.__objc_methlist: 0x470c
+  __TEXT.__const: 0x5d0
+  __TEXT.__cstring: 0x6750
   __TEXT.__gcc_except_tab: 0xa10
-  __TEXT.__oslogstring: 0x66c0
+  __TEXT.__oslogstring: 0x679c
   __TEXT.__dlopen_cstrs: 0x5a
-  __TEXT.__unwind_info: 0x1420
+  __TEXT.__constg_swiftt: 0xb4
+  __TEXT.__swift5_typeref: 0x10a
+  __TEXT.__swift5_reflstr: 0x59
+  __TEXT.__swift5_fieldmd: 0xa8
+  __TEXT.__swift5_proto: 0x24
+  __TEXT.__swift5_types: 0x18
+  __TEXT.__swift5_capture: 0x24
+  __TEXT.__swift5_assocty: 0x78
+  __TEXT.__swift_as_entry: 0x28
+  __TEXT.__swift_as_ret: 0x14
+  __TEXT.__swift_as_cont: 0x14
+  __TEXT.__unwind_info: 0x1818
+  __TEXT.__eh_frame: 0xbd0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1d50
-  __DATA_CONST.__objc_classlist: 0x2b8
+  __DATA_CONST.__const: 0x1da0
+  __DATA_CONST.__objc_classlist: 0x2c0
   __DATA_CONST.__objc_catlist: 0x60
   __DATA_CONST.__objc_protolist: 0x170
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3000
+  __DATA_CONST.__objc_selrefs: 0x3120
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x190
   __DATA_CONST.__objc_arraydata: 0x2d8
-  __DATA_CONST.__got: 0x840
-  __AUTH_CONST.__const: 0x480
-  __AUTH_CONST.__cfstring: 0x34c0
-  __AUTH_CONST.__objc_const: 0x7968
+  __DATA_CONST.__got: 0x978
+  __AUTH_CONST.__const: 0x808
+  __AUTH_CONST.__cfstring: 0x3520
+  __AUTH_CONST.__objc_const: 0x7a80
   __AUTH_CONST.__objc_intobj: 0x4b0
   __AUTH_CONST.__objc_arrayobj: 0x2a0
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__objc_doubleobj: 0x10
-  __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x370
-  __DATA.__objc_ivar: 0x39c
-  __DATA.__data: 0x1140
-  __DATA.__bss: 0x10
+  __AUTH_CONST.__auth_got: 0xaf0
+  __AUTH.__objc_data: 0x3e0
+  __AUTH.__data: 0x28
+  __DATA.__objc_ivar: 0x3a0
+  __DATA.__data: 0x12f4
+  __DATA.__bss: 0x190
   __DATA_DIRTY.__objc_data: 0x17c0
-  __DATA_DIRTY.__bss: 0x10
+  __DATA_DIRTY.__data: 0x88
+  __DATA_DIRTY.__bss: 0x310
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/HealthKit.framework/HealthKit

   - /System/Library/PrivateFrameworks/AssistantServices.framework/AssistantServices
   - /System/Library/PrivateFrameworks/HealthDaemon.framework/HealthDaemon
   - /System/Library/PrivateFrameworks/HealthDaemonFoundation.framework/HealthDaemonFoundation
+  - /System/Library/PrivateFrameworks/HealthDomains.framework/HealthDomains
   - /System/Library/PrivateFrameworks/HealthMedications.framework/HealthMedications
   - /System/Library/PrivateFrameworks/HealthMenstrualCycles.framework/HealthMenstrualCycles
   - /System/Library/PrivateFrameworks/HealthOntologyDaemon.framework/HealthOntologyDaemon
-  - /System/Library/PrivateFrameworks/HealthTopics.framework/HealthTopics
+  - /System/Library/PrivateFrameworks/HealthReport.framework/HealthReport
   - /System/Library/PrivateFrameworks/HealthTopicsCore.framework/HealthTopicsCore
   - /System/Library/PrivateFrameworks/Koa.framework/Koa
   - /System/Library/PrivateFrameworks/ProtocolBuffer.framework/ProtocolBuffer

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
   - /usr/lib/swift/libswiftCompression.dylib
+  - /usr/lib/swift/libswiftCore.dylib
   - /usr/lib/swift/libswiftCoreAudio.dylib
   - /usr/lib/swift/libswiftCoreFoundation.dylib
   - /usr/lib/swift/libswiftCoreLocation.dylib

   - /usr/lib/swift/libswiftUniformTypeIdentifiers.dylib
   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
+  - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: D77E0C78-7CB6-373E-AED7-1EDD73052A82
-  Functions: 1938
-  Symbols:   3534
-  CStrings:  856
+  UUID: 8E503DE2-40D9-3ADC-80E2-75C913019B7C
+  Functions: 2204
+  Symbols:   3665
+  CStrings:  866
 
Symbols:
+ +[HDKeyValueDomain(Medications) hdmd_siriDonationDomainWithProfile:]
+ -[HDMedicationDataDonator _donateWithReason:onlyIfChanged:]
+ -[HDMedicationDataDonator _donationDigestForActiveMedications:profile:]
+ -[HDMedicationDataDonator _itemIdentifierForConcept:]
+ -[HDMedicationDataDonator _lastDonationRecordForProfile:]
+ -[HDMedicationDataDonator _nameForConcept:]
+ -[HDMedicationDataDonator _performDataDonationForProfile:onlyIfChanged:completion:]
+ -[HDMedicationDataDonator _requireUnconditionalDonationOnNextUnlock]
+ -[HDMedicationDataDonator _saveLastDonationWithDigest:osBuild:profile:]
+ -[HDMedicationDataDonator _takeUnconditionalDonationRequiredOnNextUnlock]
+ -[HDMedicationDataDonator unitTesting_performDataDonationIfNeededForProfile:completion:]
+ _AFDeviceSupportsSiriUOD$delayInitStub
+ _HKCategoryTypeIdentifierPregnancy
+ _OBJC_CLASS_$_HDMedicationDonationRecord
+ _OBJC_CLASS_$_NSNull
+ _OBJC_IVAR_$_HDMedicationDataDonator._unconditionalDonationRequiredOnNextUnlock
+ _OBJC_METACLASS_$_HDMedicationDonationRecord
+ __Block_copy
+ __Block_release
+ __CLASS_METHODS_HDMedicationDonationRecord
+ __DATA_HDMedicationDonationRecord
+ __INSTANCE_METHODS_HDMedicationDonationRecord
+ __IVARS_HDMedicationDonationRecord
+ __METACLASS_DATA_HDMedicationDonationRecord
+ __PROPERTIES_HDMedicationDonationRecord
+ ___59-[HDMedicationDataDonator _donateWithReason:onlyIfChanged:]_block_invoke
+ ___83-[HDMedicationDataDonator _performDataDonationForProfile:onlyIfChanged:completion:]_block_invoke
+ ___block_descriptor_41_e8_32s_e20_v20?0B8"NSError"12ls32l8
+ ___block_descriptor_72_e8_32s40s48s56s64bs_e20_v20?0B8"NSError"12ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_80_e8_32s40s48s56s64s72bs_e47_v24?0"<HDMedicationsDataStream>"8"NSError"16ls32l8s72l8s40l8s48l8s56l8s64l8
+ ___chkstk_darwin
+ ___swift_allocate_boxed_opaque_existential_0
+ ___swift_allocate_boxed_opaque_existential_1
+ ___swift_async_cont_functlets
+ ___swift_async_entry_functlets
+ ___swift_async_ret_functlets
+ ___swift_closure_destructor
+ ___swift_memcpy0_1
+ ___swift_noop_void_return
+ __swiftEmptyArrayStorage
+ __swiftEmptyDictionarySingleton
+ __swiftEmptySetSingleton
+ __swift_stdlib_malloc_size
+ __swift_stdlib_reportUnimplementedInitializer
+ _associated conformance 29HealthMedicationsDaemonPlugin28MedicationLactationEscalatorV0A6Report20EscalationEvaluatingAA5ModelAdEP_0A7Domains0I10Evaluation
+ _associated conformance 29HealthMedicationsDaemonPlugin28MedicationPregnancyEscalatorV0A6Report20EscalationEvaluatingAA5ModelAdEP_0A7Domains0I10Evaluation
+ _associated conformance 29HealthMedicationsDaemonPlugin36MedicationInteractionSevereEscalatorV0A6Report20EscalationEvaluatingAA5ModelAdEP_0A7Domains0J10Evaluation
+ _associated conformance 29HealthMedicationsDaemonPlugin38MedicationInteractionCriticalEscalatorV0A6Report20EscalationEvaluatingAA5ModelAdEP_0A7Domains0J10Evaluation
+ _associated conformance 29HealthMedicationsDaemonPlugin38MedicationInteractionModerateEscalatorV0A6Report20EscalationEvaluatingAA5ModelAdEP_0A7Domains0J10Evaluation
+ _associated conformance 29HealthMedicationsDaemonPlugin5ErrorOSHAASQ
+ _block_copy_helper
+ _block_descriptor
+ _block_destroy_helper
+ _bzero
+ _dlopen
+ _dlopenHelper$AssistantServices
+ _dlopenHelperFlag$AssistantServices
+ _malloc_size
+ _memcmp
+ _memcpy
+ _memmove
+ _objc_allocWithZone
+ _objc_retain_x9
+ _swift_allocBox
+ _swift_allocError
+ _swift_allocObject
+ _swift_arrayDestroy
+ _swift_arrayInitWithCopy
+ _swift_arrayInitWithTakeBackToFront
+ _swift_arrayInitWithTakeFrontToBack
+ _swift_bridgeObjectRelease
+ _swift_bridgeObjectRetain
+ _swift_cvw_assignWithCopy
+ _swift_cvw_assignWithTake
+ _swift_cvw_destroy
+ _swift_cvw_initWithCopy
+ _swift_cvw_initWithTake
+ _swift_cvw_initializeBufferWithCopyOfBuffer
+ _swift_deallocObject
+ _swift_dynamicCast
+ _swift_dynamicCastObjCClass
+ _swift_getExistentialTypeMetadata
+ _swift_getObjCClassFromMetadata
+ _swift_getObjCClassMetadata
+ _swift_getTupleTypeMetadata2
+ _swift_getTupleTypeMetadata3
+ _swift_getWitnessTable
+ _swift_initStackObject
+ _swift_isEscapingClosureAtFileLocation
+ _swift_isUniquelyReferenced_nonNull_native
+ _swift_release
+ _swift_release_x12
+ _swift_release_x19
+ _swift_release_x20
+ _swift_release_x21
+ _swift_release_x22
+ _swift_release_x23
+ _swift_release_x24
+ _swift_release_x25
+ _swift_release_x26
+ _swift_release_x27
+ _swift_release_x8
+ _swift_retain
+ _swift_retain_x19
+ _swift_retain_x2
+ _swift_retain_x20
+ _swift_retain_x24
+ _swift_setDeallocating
+ _swift_slowAlloc
+ _swift_slowDealloc
+ _swift_task_alloc
+ _swift_task_dealloc
+ _swift_task_switch
+ _swift_unknownObjectRelease
+ _swift_unknownObjectRetain
+ _swift_unknownObjectWeakInit
+ _swift_unknownObjectWeakLoadStrong
+ _swift_willThrow
+ _symbolic $s12HealthReport20EscalationEvaluatingP
+ _symbolic ShySo29HKMedicationUserDomainConceptCG
+ _symbolic So19HKUserDomainConceptC_____SAySo7NSErrorCSgGSgSbIggyyd_ s5Int64V
+ _symbolic So7NSErrorCSg
+ _symbolic So9HDProfileCSgXw
+ _symbolic _____ 13HealthDomains31MedicationsEscalationEvaluationV
+ _symbolic _____ 13HealthDomains42MedicationInteractionsEscalationEvaluationV
+ _symbolic _____ 29HealthMedicationsDaemonPlugin28MedicationLactationEscalatorV
+ _symbolic _____ 29HealthMedicationsDaemonPlugin28MedicationPregnancyEscalatorV
+ _symbolic _____ 29HealthMedicationsDaemonPlugin36MedicationInteractionSevereEscalatorV
+ _symbolic _____ 29HealthMedicationsDaemonPlugin38MedicationInteractionCriticalEscalatorV
+ _symbolic _____ 29HealthMedicationsDaemonPlugin38MedicationInteractionModerateEscalatorV
+ _symbolic _____ 29HealthMedicationsDaemonPlugin5ErrorO
+ _type_layout_string 29HealthMedicationsDaemonPlugin28MedicationLactationEscalatorV
+ _type_layout_string 29HealthMedicationsDaemonPlugin28MedicationPregnancyEscalatorV
+ _type_layout_string 29HealthMedicationsDaemonPlugin36MedicationInteractionSevereEscalatorV
+ _type_layout_string 29HealthMedicationsDaemonPlugin38MedicationInteractionCriticalEscalatorV
+ _type_layout_string 29HealthMedicationsDaemonPlugin38MedicationInteractionModerateEscalatorV
- -[HDMedicationDataDonator _donateWithReason:]
- -[HDMedicationDataDonator _performDataDonationForProfile:completion:]
- ___45-[HDMedicationDataDonator _donateWithReason:]_block_invoke
- ___69-[HDMedicationDataDonator _performDataDonationForProfile:completion:]_block_invoke
- ___block_descriptor_56_e8_32s40s48bs_e47_v24?0"<HDMedicationsDataStream>"8"NSError"16ls32l8s48l8s40l8
CStrings:
+ "/System/Library/PrivateFrameworks/AssistantServices.framework/AssistantServices"
+ "HDMedicationDataDonatorDonationRequestToken"
+ "HealthMedicationsDaemonPlugin.HDMedicationDonationRecord"
+ "MedicationsLastSiriDonation"
+ "[%{public}@] Medications are unchanged since the last donation. Skipping data donation."
+ "[%{public}@] [Error] Failed to read the last donation: %{public}@"
+ "[%{public}@] [Error] Failed to save the last donation: %{public}@"
+ "com.apple.health.medications.siri-donation"
+ "init()"
+ "pair title details "
```
