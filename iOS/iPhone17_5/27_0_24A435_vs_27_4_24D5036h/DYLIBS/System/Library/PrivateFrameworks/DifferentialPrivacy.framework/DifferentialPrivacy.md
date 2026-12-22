## DifferentialPrivacy

> `/System/Library/PrivateFrameworks/DifferentialPrivacy.framework/DifferentialPrivacy`

```diff

-796.0.0.0.0
-  __TEXT.__text: 0x499d0
-  __TEXT.__objc_methlist: 0x39d4
-  __TEXT.__const: 0x898
-  __TEXT.__cstring: 0x430c
-  __TEXT.__oslogstring: 0x2faa
+800.80.4.0.2
+  __TEXT.__text: 0x4a214
+  __TEXT.__objc_methlist: 0x3a9c
+  __TEXT.__const: 0x8d8
+  __TEXT.__cstring: 0x454c
+  __TEXT.__oslogstring: 0x2f8d
   __TEXT.__gcc_except_tab: 0xaac
   __TEXT.__ustring: 0x96
   __TEXT.__constg_swiftt: 0x334
-  __TEXT.__swift5_typeref: 0x2b5
-  __TEXT.__swift5_fieldmd: 0x400
-  __TEXT.__swift5_reflstr: 0x3b7
+  __TEXT.__swift5_typeref: 0x321
+  __TEXT.__swift5_fieldmd: 0x430
+  __TEXT.__swift5_reflstr: 0x437
   __TEXT.__swift5_types: 0x48
   __TEXT.__swift5_assocty: 0x30
   __TEXT.__swift5_builtin: 0x50
   __TEXT.__swift5_proto: 0x28
   __TEXT.__swift5_mpenum: 0x10
   __TEXT.__swift5_capture: 0x28
-  __TEXT.__unwind_info: 0x1128
-  __TEXT.__eh_frame: 0x508
+  __TEXT.__unwind_info: 0x1178
+  __TEXT.__eh_frame: 0x618
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
   __DATA_CONST.__const: 0x1098
-  __DATA_CONST.__objc_classlist: 0x338
+  __DATA_CONST.__objc_classlist: 0x348
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x90
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1d50
+  __DATA_CONST.__objc_selrefs: 0x1d78
   __DATA_CONST.__objc_protorefs: 0x20
-  __DATA_CONST.__objc_superrefs: 0x1e8
+  __DATA_CONST.__objc_superrefs: 0x200
   __DATA_CONST.__objc_arraydata: 0x78
-  __DATA_CONST.__got: 0x620
+  __DATA_CONST.__got: 0x678
   __AUTH_CONST.__const: 0x7d0
-  __AUTH_CONST.__cfstring: 0x3ac0
-  __AUTH_CONST.__objc_const: 0x7490
+  __AUTH_CONST.__cfstring: 0x3ba0
+  __AUTH_CONST.__objc_const: 0x77f8
   __AUTH_CONST.__objc_doubleobj: 0x240
   __AUTH_CONST.__objc_arrayobj: 0x90
   __AUTH_CONST.__objc_intobj: 0x240
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x8c8
-  __AUTH.__objc_data: 0x360
-  __DATA.__objc_ivar: 0x338
-  __DATA.__data: 0x9f8
+  __AUTH_CONST.__auth_got: 0x9a0
+  __AUTH.__objc_data: 0xa0
+  __DATA.__objc_ivar: 0x360
+  __DATA.__data: 0x308
   __DATA.__bss: 0x670
-  __DATA_DIRTY.__objc_data: 0x22e8
-  __DATA_DIRTY.__data: 0x1f0
+  __DATA_DIRTY.__objc_data: 0x2648
+  __DATA_DIRTY.__data: 0x900
   __DATA_DIRTY.__bss: 0x138
   - /System/Library/Frameworks/CloudKit.framework/CloudKit
   - /System/Library/Frameworks/CoreData.framework/CoreData

   - /System/Library/Frameworks/Security.framework/Security
   - /System/Library/PrivateFrameworks/CoreAnalytics.framework/CoreAnalytics
   - /System/Library/PrivateFrameworks/CrashReporterSupport.framework/CrashReporterSupport
+  - /System/Library/PrivateFrameworks/GenerativeFunctionsInstrumentation.framework/GenerativeFunctionsInstrumentation
+  - /System/Library/PrivateFrameworks/IntelligencePlatformLibrary.framework/IntelligencePlatformLibrary
   - /System/Library/PrivateFrameworks/MobileKeyBag.framework/MobileKeyBag
   - /System/Library/PrivateFrameworks/VDAF.framework/VDAF
   - /usr/lib/libMobileGestalt.dylib

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 6B03B78C-AAEA-3C7B-BA4A-E3FD19A93B7F
-  Functions: 1743
-  Symbols:   2886
-  CStrings:  788
+  UUID: 3A086241-C078-3D3E-BC89-F4D564F2A131
+  Functions: 1766
+  Symbols:   2932
+  CStrings:  796
 
Symbols:
+ -[NSData(OneHotValidation) isValidZeroOrOneHotVectorReturningIndex:error:]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis .cxx_destruct]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis blockSize]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis cohortAnalysis]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis cohortSigma]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis dimension]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis exceedApproximateDPBudget:error:]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis initWithCohortSigma:sigmaLocal:squaredL2Sensitivity:blockSize:dimension:minBatchSize:error:]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis initWithCohortSigma:sigmaLocal:squaredL2Sensitivity:blockSize:numKeptBlocks:dimension:minBatchSize:error:]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis minBatchSize]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis numKeptBlocks]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis numLeafNodes]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis paddedDimension]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis sigmaLocal]
+ -[_DPPreambleProofOneHotBlockBudgetAnalysis squaredL2Sensitivity]
+ -[_DPPreambleProofOneHotBlockBudgetAuditor initWithMetadata:plistParameters:error:]
+ _OBJC_CLASS_$__DPPreambleProofOneHotBlockBudgetAnalysis
+ _OBJC_CLASS_$__DPPreambleProofOneHotBlockBudgetAuditor
+ _OBJC_IVAR_$__DPPreambleProofOneHotBlockBudgetAnalysis._blockSize
+ _OBJC_IVAR_$__DPPreambleProofOneHotBlockBudgetAnalysis._cohortAnalysis
+ _OBJC_IVAR_$__DPPreambleProofOneHotBlockBudgetAnalysis._cohortSigma
+ _OBJC_IVAR_$__DPPreambleProofOneHotBlockBudgetAnalysis._dimension
+ _OBJC_IVAR_$__DPPreambleProofOneHotBlockBudgetAnalysis._minBatchSize
+ _OBJC_IVAR_$__DPPreambleProofOneHotBlockBudgetAnalysis._numKeptBlocks
+ _OBJC_IVAR_$__DPPreambleProofOneHotBlockBudgetAnalysis._numLeafNodes
+ _OBJC_IVAR_$__DPPreambleProofOneHotBlockBudgetAnalysis._paddedDimension
+ _OBJC_IVAR_$__DPPreambleProofOneHotBlockBudgetAnalysis._sigmaLocal
+ _OBJC_IVAR_$__DPPreambleProofOneHotBlockBudgetAnalysis._squaredL2Sensitivity
+ _OBJC_METACLASS_$__DPPreambleProofOneHotBlockBudgetAnalysis
+ _OBJC_METACLASS_$__DPPreambleProofOneHotBlockBudgetAuditor
+ __OBJC_$_INSTANCE_METHODS__DPPreambleProofOneHotBlockBudgetAnalysis
+ __OBJC_$_INSTANCE_METHODS__DPPreambleProofOneHotBlockBudgetAuditor
+ __OBJC_$_INSTANCE_VARIABLES__DPPreambleProofOneHotBlockBudgetAnalysis
+ __OBJC_$_PROP_LIST__DPPreambleProofOneHotBlockBudgetAnalysis
+ __OBJC_CLASS_PROTOCOLS_$__DPPreambleProofOneHotBlockBudgetAnalysis
+ __OBJC_CLASS_RO_$__DPPreambleProofOneHotBlockBudgetAnalysis
+ __OBJC_CLASS_RO_$__DPPreambleProofOneHotBlockBudgetAuditor
+ __OBJC_METACLASS_RO_$__DPPreambleProofOneHotBlockBudgetAnalysis
+ __OBJC_METACLASS_RO_$__DPPreambleProofOneHotBlockBudgetAuditor
+ _geteuid
+ _kDPZeroHotBitValue
+ _symbolic Sd10noiseSigma_Sd5limitt
+ _symbolic Si11measurement_t
+ _symbolic _____13scalingFactor_AA5limitt s6UInt64V
+ _symbolic _____Sg 27IntelligencePlatformLibrary05AppleA29ReportFedStatsTransparencyLogV10TaskConfigV
+ _symbolic _____Sg 27IntelligencePlatformLibrary05AppleA29ReportFedStatsTransparencyLogV10TaskConfigV02DpK0V
+ _symbolic _____Sg 27IntelligencePlatformLibrary05AppleA29ReportFedStatsTransparencyLogV10TaskConfigV8FeaturesV
+ _symbolic _____Sg 27IntelligencePlatformLibrary05AppleA29ReportFedStatsTransparencyLogV16DonationMetadataV
- -[NSData(OneHotValidation) isValidOneHotVectorReturningIndex:error:]
- _swift_release_x24
CStrings:
+ " exceeds maximum allowed integer limit "
+ " is below the minimum "
+ " is negative, index must be >= 0."
+ " required for distributed rounding"
+ "Failed to initialize one-hot-block budget analysis from metadata parameters:"
+ "Noise standard deviation "
+ "Vector is empty or not one-hot or zero-hot, contains %lu bits"
+ "blockSize must not be zero."
+ "cohortSigma must be finite, not NAN, and greater than 0.0."
+ "numKeptBlocks must not be zero."
+ "samplesNeeded < 1: fewer than one client would add noise per block."
+ "sigmaLocal = %.17g and minBatchSize = %u achieve actualCohortSigma = %.17g which is lower than the target cohortSigma = %.17g when sampling rate is 100%%."
+ "sigmaLocal must be finite, not NAN, and greater than 0.0."
- " because it is outside the representable range"
- " value cannot be converted to "
- "Not supported for this build"
- "Swift/Integers.swift"
- "Vector is not one-hot contains %lu 1 bits"
```
