## Moments

> `/System/Library/PrivateFrameworks/Moments.framework/Moments`

```diff

-502.0.8.0.0
-  __TEXT.__text: 0x79690
-  __TEXT.__objc_methlist: 0x6db4
-  __TEXT.__cstring: 0xe7fe
+504.0.8.0.0
+  __TEXT.__text: 0x79668
+  __TEXT.__objc_methlist: 0x6dac
+  __TEXT.__cstring: 0xe81e
   __TEXT.__const: 0x1048
-  __TEXT.__oslogstring: 0x5664
-  __TEXT.__gcc_except_tab: 0x430
+  __TEXT.__oslogstring: 0x54fa
+  __TEXT.__gcc_except_tab: 0x41c
   __TEXT.__swift5_typeref: 0x2fd
   __TEXT.__constg_swiftt: 0x410
   __TEXT.__swift5_reflstr: 0x4c0

   __TEXT.__swift5_types: 0x50
   __TEXT.__swift5_mpenum: 0x8
   __TEXT.__swift5_protos: 0x4
-  __TEXT.__unwind_info: 0x1a00
-  __TEXT.__eh_frame: 0xb10
+  __TEXT.__unwind_info: 0x1a08
+  __TEXT.__eh_frame: 0xb48
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x3470
-  __DATA_CONST.__objc_classlist: 0x328
+  __DATA_CONST.__const: 0x3508
+  __DATA_CONST.__objc_classlist: 0x320
   __DATA_CONST.__objc_catlist: 0x38
   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x34e8
+  __DATA_CONST.__objc_selrefs: 0x34f0
   __DATA_CONST.__objc_protorefs: 0x50
-  __DATA_CONST.__objc_superrefs: 0x288
+  __DATA_CONST.__objc_superrefs: 0x280
   __DATA_CONST.__objc_arraydata: 0x470
   __DATA_CONST.__got: 0x850
-  __AUTH_CONST.__const: 0x820
-  __AUTH_CONST.__cfstring: 0x10f00
-  __AUTH_CONST.__objc_const: 0xb8f0
+  __AUTH_CONST.__const: 0x880
+  __AUTH_CONST.__cfstring: 0x10e80
+  __AUTH_CONST.__objc_const: 0xb7d0
   __AUTH_CONST.__objc_arrayobj: 0xd8
-  __AUTH_CONST.__objc_intobj: 0x570
+  __AUTH_CONST.__objc_intobj: 0x540
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x968
-  __AUTH.__objc_data: 0x1a68
+  __AUTH_CONST.__auth_got: 0x940
+  __AUTH.__objc_data: 0x1a18
   __AUTH.__data: 0x2e0
-  __DATA.__objc_ivar: 0x844
-  __DATA.__data: 0xec8
+  __DATA.__objc_ivar: 0x830
+  __DATA.__data: 0xeb8
   __DATA.__bss: 0xc70
   __DATA.__common: 0x18
   __DATA_DIRTY.__objc_data: 0xaa0

   - /System/Library/PrivateFrameworks/HealthUI.framework/HealthUI
   - /System/Library/PrivateFrameworks/PersonalizationPortrait.framework/PersonalizationPortrait
   - /System/Library/PrivateFrameworks/RunningBoardServices.framework/RunningBoardServices
+  - /System/Library/PrivateFrameworks/TCC.framework/TCC
   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib

   - /usr/lib/swift/libswift_DarwinFoundation1.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 3071
-  Symbols:   6756
-  CStrings:  2702
+  Functions: 3068
+  Symbols:   6747
+  CStrings:  2695
 
Symbols:
+ +[MOEventBundleProcessor(LearnFromThisApp) _bundleIds:inDenyList:]
+ +[MOEventBundleProcessor(LearnFromThisApp) _learningFromAppDenyListWithAppExclusionsEnabled:tccReader:legacyReader:]
+ +[MOEventBundleProcessor(LearnFromThisApp) _normalizedBundleIdSet:]
+ +[MOEventBundleProcessor(LearnFromThisApp) _readLegacyLFTABlocklist]
+ +[MOEventBundleProcessor(LearnFromThisApp) _readTCCExclusionList]
+ -[MOEventBundle enrichmentConfidence]
+ -[MOEventBundle setEnrichmentConfidence:]
+ -[MOPromptManager fetchOriginalBundleForSourceSuggestionID:handler:]
+ GCC_except_table117
+ _$s7Moments22MODonationWriteSessionC20appendConfigSnapshotyyAA08MOConfigG0CKF
+ _$s7Moments22MODonationWriteSessionC20appendConfigSnapshotyyAA08MOConfigG0CKFTo
+ _OBJC_IVAR_$_MOEventBundle._enrichmentConfidence
+ _TCCAccessCopyBundleIdentifiersDisabledForService
+ ___66+[MOEventBundleProcessor(LearnFromThisApp) _bundleIds:inDenyList:]_block_invoke
+ ___68+[MOEventBundleProcessor(LearnFromThisApp) _learningFromAppDenyList]_block_invoke
+ ___68+[MOEventBundleProcessor(LearnFromThisApp) _learningFromAppDenyList]_block_invoke_2
+ ___68+[MOEventBundleProcessor(LearnFromThisApp) _learningFromAppDenyList]_block_invoke_3
+ ___68-[MOPromptManager fetchOriginalBundleForSourceSuggestionID:handler:]_block_invoke
+ ___68-[MOPromptManager fetchOriginalBundleForSourceSuggestionID:handler:]_block_invoke_2
+ ___68-[MOPromptManager fetchOriginalBundleForSourceSuggestionID:handler:]_block_invoke_3
+ ___block_descriptor_32_e14_"NSArray"8?0l
+ ___block_descriptor_32_e5_B8?0l
+ ___block_descriptor_40_e8_32s_e22_B24?0"NSString"8^B16ls32l8
+ ___block_descriptor_48_e8_32bs40bs_e35_v24?0"MOEventBundle"8"NSError"16ls32l8s40l8
+ __os_feature_enabled_impl
+ _kMOEnrichedInfoKeyConfidence
+ _kTCCServiceSiriAccess
- -[MOWatchDog .cxx_destruct]
- -[MOWatchDog _cancel]
- -[MOWatchDog _pet]
- -[MOWatchDog cancel]
- -[MOWatchDog dealloc]
- -[MOWatchDog getCadenceSeconds]
- -[MOWatchDog initWithName:cadenceInSeconds:andHandler:]
- -[MOWatchDog pet]
- -[MOWatchDog setCadenceSeconds:]
- GCC_except_table0
- GCC_except_table113
- GCC_except_table28
- _AnalyticsSendEvent
- _MOLogFacilityWatchDog
- _OBJC_CLASS_$_MOWatchDog
- _OBJC_IVAR_$_MOWatchDog._cadenceSeconds
- _OBJC_IVAR_$_MOWatchDog._failureCount
- _OBJC_IVAR_$_MOWatchDog._handler
- _OBJC_IVAR_$_MOWatchDog._name
- _OBJC_IVAR_$_MOWatchDog._queue
- _OBJC_IVAR_$_MOWatchDog._source
- _OBJC_METACLASS_$_MOWatchDog
- __OBJC_$_INSTANCE_METHODS_MOWatchDog
- __OBJC_$_INSTANCE_VARIABLES_MOWatchDog
- __OBJC_CLASS_RO_$_MOWatchDog
- __OBJC_METACLASS_RO_$_MOWatchDog
- ___17-[MOWatchDog pet]_block_invoke
- ___20-[MOWatchDog cancel]_block_invoke
- ___55-[MOWatchDog initWithName:cadenceInSeconds:andHandler:]_block_invoke
- __dispatch_source_type_timer
- _dispatch_resume
- _dispatch_source_cancel
- _dispatch_source_create
- _dispatch_source_set_event_handler
- _dispatch_source_set_timer
- _exit
CStrings:
+ "%@, format option, %@, output string, %{sensitive}@"
+ "@\"NSArray\"8@?0"
+ "AppExclusions"
+ "B24@?0@\"NSString\"8^B16"
+ "IntelligenceFlow"
+ "approvedForLearnFromThisApp,failed to read deny list, useTCC=%d"
+ "calling fetchOriginalBundleForSourceSuggestionID"
+ "enrichmentConfidence"
+ "v24@?0@\"MOEventBundle\"8@\"NSError\"16"
- "%@, format option, %@, output string, %@, AOI List, %@"
- "Fatal"
- "Invalid cadence value %f"
- "MOWatchDog:%@"
- "Name"
- "SuccessiveWarningCount"
- "WATCHDOG"
- "Watch dog [0x%p:%s] canceling check-in callback"
- "Watch dog [0x%p:%s] destructed"
- "Watch dog [0x%p:%s] destructing"
- "Watch dog [0x%p:%s] died of no petting - Exiting process!"
- "Watch dog [0x%p:%s] recovered from %i earlier failures!"
- "Watch dog [0x%p:%s] scheduling check-in callback (%f seconds timeout)"
- "Watch dog [0x%p:%s] was not petted on time; [%f] seconds elapsed, this happened %i time(s) before!"
- "approvedForLearnFromThisApp,failed to read deny list"
- "com.apple.Moments.DaemonWatchDog"
```
