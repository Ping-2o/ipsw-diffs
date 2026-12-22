## SiriInstrumentationEx

> `/System/Library/PrivateFrameworks/SiriInstrumentationEx.framework/SiriInstrumentationEx`

```diff

-3600.85.1.0.0
-  __TEXT.__text: 0x240920
-  __TEXT.__objc_methlist: 0x1bc7c
-  __TEXT.__const: 0x588a4
+3615.2.1.0.0
+  __TEXT.__text: 0x2bbf10
+  __TEXT.__objc_methlist: 0x25394
+  __TEXT.__const: 0x5c494
   __TEXT.__constg_swiftt: 0xc
-  __TEXT.__swift5_proto: 0x33f0
+  __TEXT.__swift5_proto: 0x362c
   __TEXT.__swift5_typeref: 0xa
-  __TEXT.__cstring: 0x665e
-  __TEXT.__unwind_info: 0xa398
+  __TEXT.__cstring: 0xbd8b
+  __TEXT.__unwind_info: 0xc328
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xc20
-  __DATA_CONST.__objc_classlist: 0xe60
+  __DATA_CONST.__const: 0x1780
+  __DATA_CONST.__objc_classlist: 0x1228
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1cc68
-  __DATA_CONST.__objc_superrefs: 0xe60
-  __DATA_CONST.__got: 0x14c0
-  __AUTH_CONST.__cfstring: 0x7440
-  __AUTH_CONST.__objc_const: 0x29600
-  __AUTH_CONST.__auth_got: 0x250
-  __AUTH.__objc_data: 0x8fc0
-  __DATA.__objc_ivar: 0x1c10
-  __DATA.__data: 0xaf8
-  __DATA.__bss: 0x67e00
+  __DATA_CONST.__objc_selrefs: 0x1f650
+  __DATA_CONST.__objc_superrefs: 0x1228
+  __DATA_CONST.__got: 0x17a0
+  __AUTH_CONST.__cfstring: 0xc820
+  __AUTH_CONST.__objc_const: 0x36780
+  __AUTH_CONST.__auth_got: 0x260
+  __AUTH.__objc_data: 0xb590
+  __DATA.__objc_ivar: 0x25ac
+  __DATA.__data: 0xb68
+  __DATA.__bss: 0x6c580
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/PrivateFrameworks/ProtocolBuffer.framework/ProtocolBuffer

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: CAD740B0-AD82-3D55-9252-A179BEE8CF53
-  Functions: 16256
-  Symbols:   14526
-  CStrings:  935
+  UUID: 78F90683-37C1-3E56-8F29-1DAF21000851
+  Functions: 19690
+  Symbols:   19114
+  CStrings:  1608
 
Symbols:
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated deleteOutcome]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated deleteThermalLevel]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated dictionaryRepresentation]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated hasOutcome]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated hasThermalLevel]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated hash]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated initWithDictionary:]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated initWithJSON:]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated isEqual:]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated jsonData]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated outcome]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated readFrom:]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated setHasOutcome:]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated setHasThermalLevel:]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated setOutcome:]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated setThermalLevel:]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated thermalLevel]
+ -[APCTSchemaAPCTODMDevicePressureGateEvaluated writeTo:]
+ -[APCTSchemaAPCTODMDevicePressureSignals deleteThermalLevel]
+ -[APCTSchemaAPCTODMDevicePressureSignals dictionaryRepresentation]
+ -[APCTSchemaAPCTODMDevicePressureSignals hasThermalLevel]
+ -[APCTSchemaAPCTODMDevicePressureSignals hash]
+ -[APCTSchemaAPCTODMDevicePressureSignals initWithDictionary:]
+ -[APCTSchemaAPCTODMDevicePressureSignals initWithJSON:]
+ -[APCTSchemaAPCTODMDevicePressureSignals isEqual:]
+ -[APCTSchemaAPCTODMDevicePressureSignals jsonData]
+ -[APCTSchemaAPCTODMDevicePressureSignals readFrom:]
+ -[APCTSchemaAPCTODMDevicePressureSignals setHasThermalLevel:]
+ -[APCTSchemaAPCTODMDevicePressureSignals setThermalLevel:]
+ -[APCTSchemaAPCTODMDevicePressureSignals thermalLevel]
+ -[APCTSchemaAPCTODMDevicePressureSignals writeTo:]
+ -[CDASchemaCDADeviceSelectionDecisionMade .cxx_destruct]
+ -[CDASchemaCDADeviceSelectionDecisionMade audioOrderDeviceCount]
+ -[CDASchemaCDADeviceSelectionDecisionMade audioOrderPosition]
+ -[CDASchemaCDADeviceSelectionDecisionMade confidence]
+ -[CDASchemaCDADeviceSelectionDecisionMade decisionLatencyInMs]
+ -[CDASchemaCDADeviceSelectionDecisionMade decision]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteAudioOrderDeviceCount]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteAudioOrderPosition]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteConfidence]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteDecisionLatencyInMs]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteDecision]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteDeviceClass]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteDeviceGroup]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteError]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteGoodnessScoreBoosts]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteGoodness]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteOutcome]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteProductType]
+ -[CDASchemaCDADeviceSelectionDecisionMade deleteRawLoudness]
+ -[CDASchemaCDADeviceSelectionDecisionMade deviceClass]
+ -[CDASchemaCDADeviceSelectionDecisionMade deviceGroup]
+ -[CDASchemaCDADeviceSelectionDecisionMade dictionaryRepresentation]
+ -[CDASchemaCDADeviceSelectionDecisionMade error]
+ -[CDASchemaCDADeviceSelectionDecisionMade goodnessScoreBoosts]
+ -[CDASchemaCDADeviceSelectionDecisionMade goodness]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasAudioOrderDeviceCount]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasAudioOrderPosition]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasConfidence]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasDecisionLatencyInMs]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasDecision]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasDeviceClass]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasDeviceGroup]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasError]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasGoodnessScoreBoosts]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasGoodness]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasOutcome]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasProductType]
+ -[CDASchemaCDADeviceSelectionDecisionMade hasRawLoudness]
+ -[CDASchemaCDADeviceSelectionDecisionMade hash]
+ -[CDASchemaCDADeviceSelectionDecisionMade initWithDictionary:]
+ -[CDASchemaCDADeviceSelectionDecisionMade initWithJSON:]
+ -[CDASchemaCDADeviceSelectionDecisionMade isEqual:]
+ -[CDASchemaCDADeviceSelectionDecisionMade jsonData]
+ -[CDASchemaCDADeviceSelectionDecisionMade outcome]
+ -[CDASchemaCDADeviceSelectionDecisionMade productType]
+ -[CDASchemaCDADeviceSelectionDecisionMade rawLoudness]
+ -[CDASchemaCDADeviceSelectionDecisionMade readFrom:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setAudioOrderDeviceCount:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setAudioOrderPosition:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setConfidence:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setDecision:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setDecisionLatencyInMs:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setDeviceClass:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setDeviceGroup:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setError:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setGoodness:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setGoodnessScoreBoosts:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasAudioOrderDeviceCount:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasAudioOrderPosition:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasConfidence:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasDecision:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasDecisionLatencyInMs:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasDeviceClass:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasDeviceGroup:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasError:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasGoodness:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasGoodnessScoreBoosts:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasOutcome:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasProductType:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setHasRawLoudness:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setOutcome:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setProductType:]
+ -[CDASchemaCDADeviceSelectionDecisionMade setRawLoudness:]
+ -[CDASchemaCDADeviceSelectionDecisionMade writeTo:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts alarmOrTimerFiringBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts attentionOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteAlarmOrTimerFiringBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteAttentionOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteDeviceAdjustmentBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteInEarOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteLiftTimeBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteMediaPlaybackActiveBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteMediaPlaybackRecentPlaybackBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deletePerceptionBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deletePerceptionOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deletePlatformBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteRaiseToWakeBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteRecencyBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteUnlockTimeBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteWatchGestureBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deleteWatchLoudnessThresholdOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts deviceAdjustmentBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts dictionaryRepresentation]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasAlarmOrTimerFiringBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasAttentionOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasDeviceAdjustmentBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasInEarOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasLiftTimeBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasMediaPlaybackActiveBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasMediaPlaybackRecentPlaybackBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasPerceptionBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasPerceptionOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasPlatformBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasRaiseToWakeBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasRecencyBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasUnlockTimeBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasWatchGestureBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hasWatchLoudnessThresholdOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts hash]
+ -[CDASchemaCDADeviceSelectionScoreBoosts inEarOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts initWithDictionary:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts initWithJSON:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts isEqual:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts jsonData]
+ -[CDASchemaCDADeviceSelectionScoreBoosts liftTimeBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts mediaPlaybackActiveBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts mediaPlaybackRecentPlaybackBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts perceptionBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts perceptionOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts platformBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts raiseToWakeBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts readFrom:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts recencyBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setAlarmOrTimerFiringBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setAttentionOverride:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setDeviceAdjustmentBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasAlarmOrTimerFiringBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasAttentionOverride:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasDeviceAdjustmentBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasInEarOverride:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasLiftTimeBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasMediaPlaybackActiveBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasMediaPlaybackRecentPlaybackBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasPerceptionBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasPerceptionOverride:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasPlatformBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasRaiseToWakeBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasRecencyBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasUnlockTimeBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasWatchGestureBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setHasWatchLoudnessThresholdOverride:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setInEarOverride:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setLiftTimeBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setMediaPlaybackActiveBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setMediaPlaybackRecentPlaybackBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setPerceptionBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setPerceptionOverride:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setPlatformBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setRaiseToWakeBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setRecencyBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setUnlockTimeBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setWatchGestureBoost:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts setWatchLoudnessThresholdOverride:]
+ -[CDASchemaCDADeviceSelectionScoreBoosts unlockTimeBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts watchGestureBoost]
+ -[CDASchemaCDADeviceSelectionScoreBoosts watchLoudnessThresholdOverride]
+ -[CDASchemaCDADeviceSelectionScoreBoosts writeTo:]
+ -[CHSchemaCHAgenticGradingInferenceGenerated .cxx_destruct]
+ -[CHSchemaCHAgenticGradingInferenceGenerated deleteEvaluatorMetadata]
+ -[CHSchemaCHAgenticGradingInferenceGenerated deleteGraderResult]
+ -[CHSchemaCHAgenticGradingInferenceGenerated deleteGraderType]
+ -[CHSchemaCHAgenticGradingInferenceGenerated dictionaryRepresentation]
+ -[CHSchemaCHAgenticGradingInferenceGenerated evaluatorMetadata]
+ -[CHSchemaCHAgenticGradingInferenceGenerated graderResult]
+ -[CHSchemaCHAgenticGradingInferenceGenerated graderType]
+ -[CHSchemaCHAgenticGradingInferenceGenerated hasEvaluatorMetadata]
+ -[CHSchemaCHAgenticGradingInferenceGenerated hasGraderResult]
+ -[CHSchemaCHAgenticGradingInferenceGenerated hasGraderType]
+ -[CHSchemaCHAgenticGradingInferenceGenerated hash]
+ -[CHSchemaCHAgenticGradingInferenceGenerated initWithDictionary:]
+ -[CHSchemaCHAgenticGradingInferenceGenerated initWithJSON:]
+ -[CHSchemaCHAgenticGradingInferenceGenerated isEqual:]
+ -[CHSchemaCHAgenticGradingInferenceGenerated jsonData]
+ -[CHSchemaCHAgenticGradingInferenceGenerated readFrom:]
+ -[CHSchemaCHAgenticGradingInferenceGenerated setEvaluatorMetadata:]
+ -[CHSchemaCHAgenticGradingInferenceGenerated setGraderResult:]
+ -[CHSchemaCHAgenticGradingInferenceGenerated setGraderType:]
+ -[CHSchemaCHAgenticGradingInferenceGenerated setHasEvaluatorMetadata:]
+ -[CHSchemaCHAgenticGradingInferenceGenerated setHasGraderResult:]
+ -[CHSchemaCHAgenticGradingInferenceGenerated setHasGraderType:]
+ -[CHSchemaCHAgenticGradingInferenceGenerated writeTo:]
+ -[CHSchemaCHGraderResult .cxx_destruct]
+ -[CHSchemaCHGraderResult deleteResponseRelevancyJudgeInferenceMetadata]
+ -[CHSchemaCHGraderResult deleteSpeechGradingInferenceMetadata]
+ -[CHSchemaCHGraderResult dictionaryRepresentation]
+ -[CHSchemaCHGraderResult hasResponseRelevancyJudgeInferenceMetadata]
+ -[CHSchemaCHGraderResult hasSpeechGradingInferenceMetadata]
+ -[CHSchemaCHGraderResult hash]
+ -[CHSchemaCHGraderResult initWithDictionary:]
+ -[CHSchemaCHGraderResult initWithJSON:]
+ -[CHSchemaCHGraderResult isEqual:]
+ -[CHSchemaCHGraderResult jsonData]
+ -[CHSchemaCHGraderResult readFrom:]
+ -[CHSchemaCHGraderResult responseRelevancyJudgeInferenceMetadata]
+ -[CHSchemaCHGraderResult setHasResponseRelevancyJudgeInferenceMetadata:]
+ -[CHSchemaCHGraderResult setHasSpeechGradingInferenceMetadata:]
+ -[CHSchemaCHGraderResult setResponseRelevancyJudgeInferenceMetadata:]
+ -[CHSchemaCHGraderResult setSpeechGradingInferenceMetadata:]
+ -[CHSchemaCHGraderResult speechGradingInferenceMetadata]
+ -[CHSchemaCHGraderResult whichGraderresult]
+ -[CHSchemaCHGraderResult writeTo:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata deleteEssentialConstraints]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata deleteGrade]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata deleteOutcomeCoverage]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata deleteQualifyingContent]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata deleteSupportedTask]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata dictionaryRepresentation]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata essentialConstraints]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata grade]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata hasEssentialConstraints]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata hasGrade]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata hasOutcomeCoverage]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata hasQualifyingContent]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata hasSupportedTask]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata hash]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata initWithDictionary:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata initWithJSON:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata isEqual:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata jsonData]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata outcomeCoverage]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata qualifyingContent]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata readFrom:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata setEssentialConstraints:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata setGrade:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata setHasEssentialConstraints:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata setHasGrade:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata setHasOutcomeCoverage:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata setHasQualifyingContent:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata setHasSupportedTask:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata setOutcomeCoverage:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata setQualifyingContent:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata setSupportedTask:]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata supportedTask]
+ -[CHSchemaCHResponseRelevancyJudgeInferenceMetadata writeTo:]
+ -[CHSchemaCHSpeechCriterionResult categoryScore]
+ -[CHSchemaCHSpeechCriterionResult criterionId]
+ -[CHSchemaCHSpeechCriterionResult deleteCategoryScore]
+ -[CHSchemaCHSpeechCriterionResult deleteCriterionId]
+ -[CHSchemaCHSpeechCriterionResult deleteEvidence]
+ -[CHSchemaCHSpeechCriterionResult deleteVerdict]
+ -[CHSchemaCHSpeechCriterionResult dictionaryRepresentation]
+ -[CHSchemaCHSpeechCriterionResult evidence]
+ -[CHSchemaCHSpeechCriterionResult hasCategoryScore]
+ -[CHSchemaCHSpeechCriterionResult hasCriterionId]
+ -[CHSchemaCHSpeechCriterionResult hasEvidence]
+ -[CHSchemaCHSpeechCriterionResult hasVerdict]
+ -[CHSchemaCHSpeechCriterionResult hash]
+ -[CHSchemaCHSpeechCriterionResult initWithDictionary:]
+ -[CHSchemaCHSpeechCriterionResult initWithJSON:]
+ -[CHSchemaCHSpeechCriterionResult isEqual:]
+ -[CHSchemaCHSpeechCriterionResult jsonData]
+ -[CHSchemaCHSpeechCriterionResult readFrom:]
+ -[CHSchemaCHSpeechCriterionResult setCategoryScore:]
+ -[CHSchemaCHSpeechCriterionResult setCriterionId:]
+ -[CHSchemaCHSpeechCriterionResult setEvidence:]
+ -[CHSchemaCHSpeechCriterionResult setHasCategoryScore:]
+ -[CHSchemaCHSpeechCriterionResult setHasCriterionId:]
+ -[CHSchemaCHSpeechCriterionResult setHasEvidence:]
+ -[CHSchemaCHSpeechCriterionResult setHasVerdict:]
+ -[CHSchemaCHSpeechCriterionResult setVerdict:]
+ -[CHSchemaCHSpeechCriterionResult verdict]
+ -[CHSchemaCHSpeechCriterionResult writeTo:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata .cxx_destruct]
+ -[CHSchemaCHSpeechGradingInferenceMetadata addCriterionResults:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata alternativesPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata applicableWeightMilliunits]
+ -[CHSchemaCHSpeechGradingInferenceMetadata asrRisk]
+ -[CHSchemaCHSpeechGradingInferenceMetadata backingSource]
+ -[CHSchemaCHSpeechGradingInferenceMetadata clearCriterionResults]
+ -[CHSchemaCHSpeechGradingInferenceMetadata confMarginBucket]
+ -[CHSchemaCHSpeechGradingInferenceMetadata criterionResultsAtIndex:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata criterionResultsCount]
+ -[CHSchemaCHSpeechGradingInferenceMetadata criterionResults]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteAlternativesPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteApplicableWeightMilliunits]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteAsrRisk]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteBackingSource]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteConfMarginBucket]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteCriterionResults]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteErrorClass]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteGated]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteJudged]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteLatencyBucket]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteMode]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteNBestPhrases]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteNotJudgedReason]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteNumInteractionsConsidered]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteNumInteractionsGraded]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteOnscreenOrLiveContextPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteOnscreenOrLiveContextUsed]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteParseOutcome]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deletePhrasesWithChoice]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deletePlannerResolution]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteProvider]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteQueryRewritten]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteRegrade]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteRetries]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteRubricVersion]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteRunId]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteRunSampleProbability]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteSampleAgreement]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteSamples]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteScore]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteSelectedHypothesisIndex]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteSelectionOutcome]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteThin]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteTopHypothesisConfBucket]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteTotalWeightMilliunits]
+ -[CHSchemaCHSpeechGradingInferenceMetadata dictionaryRepresentation]
+ -[CHSchemaCHSpeechGradingInferenceMetadata errorClass]
+ -[CHSchemaCHSpeechGradingInferenceMetadata gated]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasAlternativesPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasApplicableWeightMilliunits]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasAsrRisk]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasBackingSource]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasConfMarginBucket]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasErrorClass]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasGated]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasJudged]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasLatencyBucket]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasMode]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasNBestPhrases]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasNotJudgedReason]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasNumInteractionsConsidered]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasNumInteractionsGraded]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasOnscreenOrLiveContextPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasOnscreenOrLiveContextUsed]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasParseOutcome]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasPhrasesWithChoice]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasPlannerResolution]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasProvider]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasQueryRewritten]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasRegrade]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasRetries]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasRubricVersion]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasRunId]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasRunSampleProbability]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasSampleAgreement]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasSamples]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasScore]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasSelectedHypothesisIndex]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasSelectionOutcome]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasThin]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasTopHypothesisConfBucket]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasTotalWeightMilliunits]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hash]
+ -[CHSchemaCHSpeechGradingInferenceMetadata initWithDictionary:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata initWithJSON:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata isEqual:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata jsonData]
+ -[CHSchemaCHSpeechGradingInferenceMetadata judged]
+ -[CHSchemaCHSpeechGradingInferenceMetadata latencyBucket]
+ -[CHSchemaCHSpeechGradingInferenceMetadata mode]
+ -[CHSchemaCHSpeechGradingInferenceMetadata nBestPhrases]
+ -[CHSchemaCHSpeechGradingInferenceMetadata notJudgedReason]
+ -[CHSchemaCHSpeechGradingInferenceMetadata numInteractionsConsidered]
+ -[CHSchemaCHSpeechGradingInferenceMetadata numInteractionsGraded]
+ -[CHSchemaCHSpeechGradingInferenceMetadata onscreenOrLiveContextPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata onscreenOrLiveContextUsed]
+ -[CHSchemaCHSpeechGradingInferenceMetadata parseOutcome]
+ -[CHSchemaCHSpeechGradingInferenceMetadata phrasesWithChoice]
+ -[CHSchemaCHSpeechGradingInferenceMetadata plannerResolution]
+ -[CHSchemaCHSpeechGradingInferenceMetadata provider]
+ -[CHSchemaCHSpeechGradingInferenceMetadata queryRewritten]
+ -[CHSchemaCHSpeechGradingInferenceMetadata readFrom:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata regrade]
+ -[CHSchemaCHSpeechGradingInferenceMetadata retries]
+ -[CHSchemaCHSpeechGradingInferenceMetadata rubricVersion]
+ -[CHSchemaCHSpeechGradingInferenceMetadata runId]
+ -[CHSchemaCHSpeechGradingInferenceMetadata runSampleProbability]
+ -[CHSchemaCHSpeechGradingInferenceMetadata sampleAgreement]
+ -[CHSchemaCHSpeechGradingInferenceMetadata samples]
+ -[CHSchemaCHSpeechGradingInferenceMetadata score]
+ -[CHSchemaCHSpeechGradingInferenceMetadata selectedHypothesisIndex]
+ -[CHSchemaCHSpeechGradingInferenceMetadata selectionOutcome]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setAlternativesPresent:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setApplicableWeightMilliunits:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setAsrRisk:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setBackingSource:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setConfMarginBucket:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setCriterionResults:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setErrorClass:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setGated:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasAlternativesPresent:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasApplicableWeightMilliunits:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasAsrRisk:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasBackingSource:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasConfMarginBucket:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasErrorClass:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasGated:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasJudged:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasLatencyBucket:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasMode:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasNBestPhrases:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasNotJudgedReason:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasNumInteractionsConsidered:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasNumInteractionsGraded:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasOnscreenOrLiveContextPresent:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasOnscreenOrLiveContextUsed:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasParseOutcome:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasPhrasesWithChoice:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasPlannerResolution:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasProvider:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasQueryRewritten:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasRegrade:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasRetries:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasRubricVersion:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasRunId:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasRunSampleProbability:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasSampleAgreement:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasSamples:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasScore:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasSelectedHypothesisIndex:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasSelectionOutcome:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasThin:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasTopHypothesisConfBucket:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasTotalWeightMilliunits:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setJudged:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setLatencyBucket:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setMode:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setNBestPhrases:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setNotJudgedReason:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setNumInteractionsConsidered:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setNumInteractionsGraded:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setOnscreenOrLiveContextPresent:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setOnscreenOrLiveContextUsed:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setParseOutcome:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setPhrasesWithChoice:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setPlannerResolution:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setProvider:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setQueryRewritten:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setRegrade:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setRetries:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setRubricVersion:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setRunId:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setRunSampleProbability:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setSampleAgreement:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setSamples:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setScore:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setSelectedHypothesisIndex:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setSelectionOutcome:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setThin:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setTopHypothesisConfBucket:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setTotalWeightMilliunits:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata thin]
+ -[CHSchemaCHSpeechGradingInferenceMetadata topHypothesisConfBucket]
+ -[CHSchemaCHSpeechGradingInferenceMetadata totalWeightMilliunits]
+ -[CHSchemaCHSpeechGradingInferenceMetadata writeTo:]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted .cxx_destruct]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted deleteOutcome]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted deleteReason]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted dictionaryRepresentation]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted hasOutcome]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted hasReason]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted hash]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted initWithDictionary:]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted initWithJSON:]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted isEqual:]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted jsonData]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted outcome]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted readFrom:]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted reason]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted setHasOutcome:]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted setHasReason:]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted setOutcome:]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted setReason:]
+ -[CPRSchemaCPRActiveRuntimeSwitchAttempted writeTo:]
+ -[CPRSchemaCPRArchitectureUsed .cxx_destruct]
+ -[CPRSchemaCPRArchitectureUsed activeRuntimeAtRequestStart]
+ -[CPRSchemaCPRArchitectureUsed deleteActiveRuntimeAtRequestStart]
+ -[CPRSchemaCPRArchitectureUsed deleteRootIfSessionId]
+ -[CPRSchemaCPRArchitectureUsed dictionaryRepresentation]
+ -[CPRSchemaCPRArchitectureUsed hasActiveRuntimeAtRequestStart]
+ -[CPRSchemaCPRArchitectureUsed hasRootIfSessionId]
+ -[CPRSchemaCPRArchitectureUsed hash]
+ -[CPRSchemaCPRArchitectureUsed initWithDictionary:]
+ -[CPRSchemaCPRArchitectureUsed initWithJSON:]
+ -[CPRSchemaCPRArchitectureUsed isEqual:]
+ -[CPRSchemaCPRArchitectureUsed jsonData]
+ -[CPRSchemaCPRArchitectureUsed readFrom:]
+ -[CPRSchemaCPRArchitectureUsed rootIfSessionId]
+ -[CPRSchemaCPRArchitectureUsed setActiveRuntimeAtRequestStart:]
+ -[CPRSchemaCPRArchitectureUsed setHasActiveRuntimeAtRequestStart:]
+ -[CPRSchemaCPRArchitectureUsed setHasRootIfSessionId:]
+ -[CPRSchemaCPRArchitectureUsed setRootIfSessionId:]
+ -[CPRSchemaCPRArchitectureUsed writeTo:]
+ -[CPRSchemaCPRClientEvent activeRuntimeSwitchAttempted]
+ -[CPRSchemaCPRClientEvent architectureUsed]
+ -[CPRSchemaCPRClientEvent deleteActiveRuntimeSwitchAttempted]
+ -[CPRSchemaCPRClientEvent deleteArchitectureUsed]
+ -[CPRSchemaCPRClientEvent hasActiveRuntimeSwitchAttempted]
+ -[CPRSchemaCPRClientEvent hasArchitectureUsed]
+ -[CPRSchemaCPRClientEvent setActiveRuntimeSwitchAttempted:]
+ -[CPRSchemaCPRClientEvent setArchitectureUsed:]
+ -[CPRSchemaCPRClientEvent setHasActiveRuntimeSwitchAttempted:]
+ -[CPRSchemaCPRClientEvent setHasArchitectureUsed:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled deleteExists]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled dictionaryRepresentation]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled exists]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled hasExists]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled hash]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled initWithDictionary:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled initWithJSON:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled isEqual:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled jsonData]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled readFrom:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled setExists:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled setHasExists:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled writeTo:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext .cxx_destruct]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext appIntentSessionId]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext canceled]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext deleteAppIntentSessionId]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext deleteCanceled]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext deleteEnded]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext deleteFailed]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext deleteStartedOrChanged]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext dictionaryRepresentation]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext ended]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext failed]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext hasAppIntentSessionId]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext hasCanceled]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext hasEnded]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext hasFailed]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext hasStartedOrChanged]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext hash]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext initWithDictionary:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext initWithJSON:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext isEqual:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext jsonData]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext readFrom:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext setAppIntentSessionId:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext setCanceled:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext setEnded:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext setFailed:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext setHasAppIntentSessionId:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext setHasCanceled:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext setHasEnded:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext setHasFailed:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext setHasStartedOrChanged:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext setStartedOrChanged:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext startedOrChanged]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext whichContextevent]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext writeTo:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded classifierOutcome]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded deleteClassifierOutcome]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded deleteInputCharCount]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded dictionaryRepresentation]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded hasClassifierOutcome]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded hasInputCharCount]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded hash]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded initWithDictionary:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded initWithJSON:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded inputCharCount]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded isEqual:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded jsonData]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded readFrom:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded setClassifierOutcome:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded setHasClassifierOutcome:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded setHasInputCharCount:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded setInputCharCount:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded writeTo:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed .cxx_destruct]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed addErrors:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed clearErrors]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed deleteErrors]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed dictionaryRepresentation]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed errorsAtIndex:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed errorsCount]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed errors]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed hash]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed initWithDictionary:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed initWithJSON:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed isEqual:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed jsonData]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed readFrom:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed setErrors:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed writeTo:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted deleteExists]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted dictionaryRepresentation]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted exists]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted hasExists]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted hash]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted initWithDictionary:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted initWithJSON:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted isEqual:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted jsonData]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted readFrom:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted setExists:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted setHasExists:]
+ -[ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted writeTo:]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived deleteHasVoiceTrigger]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived deleteMilestone]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived deletePerceptionClassification]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived dictionaryRepresentation]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived hasHasVoiceTrigger]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived hasMilestone]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived hasPerceptionClassification]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived hasVoiceTrigger]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived hash]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived initWithDictionary:]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived initWithJSON:]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived isEqual:]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived jsonData]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived milestone]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived perceptionClassification]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived readFrom:]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived setHasHasVoiceTrigger:]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived setHasMilestone:]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived setHasPerceptionClassification:]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived setHasVoiceTrigger:]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived setMilestone:]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived setPerceptionClassification:]
+ -[IDENTITYSchemaIDENTITYSpeakerIdResultReceived writeTo:]
+ -[LRSchemaLRRedactionExclusionSignal .cxx_destruct]
+ -[LRSchemaLRRedactionExclusionSignal deleteExcludedScope]
+ -[LRSchemaLRRedactionExclusionSignal deleteReason]
+ -[LRSchemaLRRedactionExclusionSignal dictionaryRepresentation]
+ -[LRSchemaLRRedactionExclusionSignal excludedScope]
+ -[LRSchemaLRRedactionExclusionSignal hasExcludedScope]
+ -[LRSchemaLRRedactionExclusionSignal hasReason]
+ -[LRSchemaLRRedactionExclusionSignal hash]
+ -[LRSchemaLRRedactionExclusionSignal initWithDictionary:]
+ -[LRSchemaLRRedactionExclusionSignal initWithJSON:]
+ -[LRSchemaLRRedactionExclusionSignal isEqual:]
+ -[LRSchemaLRRedactionExclusionSignal jsonData]
+ -[LRSchemaLRRedactionExclusionSignal readFrom:]
+ -[LRSchemaLRRedactionExclusionSignal reason]
+ -[LRSchemaLRRedactionExclusionSignal setExcludedScope:]
+ -[LRSchemaLRRedactionExclusionSignal setHasExcludedScope:]
+ -[LRSchemaLRRedactionExclusionSignal setHasReason:]
+ -[LRSchemaLRRedactionExclusionSignal setReason:]
+ -[LRSchemaLRRedactionExclusionSignal writeTo:]
+ -[MHSchemaMHMutexRequested currentOwner]
+ -[MHSchemaMHMutexRequested deleteCurrentOwner]
+ -[MHSchemaMHMutexRequested deleteHoldTimeOfASRResourceInMs]
+ -[MHSchemaMHMutexRequested deleteHoldTimeOfAudioResourceInMs]
+ -[MHSchemaMHMutexRequested deleteHoldTimeOfUnspecifiedResourceInMs]
+ -[MHSchemaMHMutexRequested deleteRequestedResourceType]
+ -[MHSchemaMHMutexRequested deleteRequester]
+ -[MHSchemaMHMutexRequested deleteSuccessfullyAcquired]
+ -[MHSchemaMHMutexRequested dictionaryRepresentation]
+ -[MHSchemaMHMutexRequested hasCurrentOwner]
+ -[MHSchemaMHMutexRequested hasHoldTimeOfASRResourceInMs]
+ -[MHSchemaMHMutexRequested hasHoldTimeOfAudioResourceInMs]
+ -[MHSchemaMHMutexRequested hasHoldTimeOfUnspecifiedResourceInMs]
+ -[MHSchemaMHMutexRequested hasRequestedResourceType]
+ -[MHSchemaMHMutexRequested hasRequester]
+ -[MHSchemaMHMutexRequested hasSuccessfullyAcquired]
+ -[MHSchemaMHMutexRequested hash]
+ -[MHSchemaMHMutexRequested holdTimeOfASRResourceInMs]
+ -[MHSchemaMHMutexRequested holdTimeOfAudioResourceInMs]
+ -[MHSchemaMHMutexRequested holdTimeOfUnspecifiedResourceInMs]
+ -[MHSchemaMHMutexRequested initWithDictionary:]
+ -[MHSchemaMHMutexRequested initWithJSON:]
+ -[MHSchemaMHMutexRequested isEqual:]
+ -[MHSchemaMHMutexRequested jsonData]
+ -[MHSchemaMHMutexRequested readFrom:]
+ -[MHSchemaMHMutexRequested requestedResourceType]
+ -[MHSchemaMHMutexRequested requester]
+ -[MHSchemaMHMutexRequested setCurrentOwner:]
+ -[MHSchemaMHMutexRequested setHasCurrentOwner:]
+ -[MHSchemaMHMutexRequested setHasHoldTimeOfASRResourceInMs:]
+ -[MHSchemaMHMutexRequested setHasHoldTimeOfAudioResourceInMs:]
+ -[MHSchemaMHMutexRequested setHasHoldTimeOfUnspecifiedResourceInMs:]
+ -[MHSchemaMHMutexRequested setHasRequestedResourceType:]
+ -[MHSchemaMHMutexRequested setHasRequester:]
+ -[MHSchemaMHMutexRequested setHasSuccessfullyAcquired:]
+ -[MHSchemaMHMutexRequested setHoldTimeOfASRResourceInMs:]
+ -[MHSchemaMHMutexRequested setHoldTimeOfAudioResourceInMs:]
+ -[MHSchemaMHMutexRequested setHoldTimeOfUnspecifiedResourceInMs:]
+ -[MHSchemaMHMutexRequested setRequestedResourceType:]
+ -[MHSchemaMHMutexRequested setRequester:]
+ -[MHSchemaMHMutexRequested setSuccessfullyAcquired:]
+ -[MHSchemaMHMutexRequested successfullyAcquired]
+ -[MHSchemaMHMutexRequested writeTo:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest addTurnIds:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest clearTurnIds]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest deleteTurnIds]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest setTurnIds:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest turnIdsAtIndex:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest turnIdsCount]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest turnIds]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions deleteEventStreamResultType]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions deletePromptType]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions deleteProvider]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions eventStreamResultType]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions hasEventStreamResultType]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions hasPromptType]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions hasProvider]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions promptType]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions provider]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions setEventStreamResultType:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions setHasEventStreamResultType:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions setHasPromptType:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions setHasProvider:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions setPromptType:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDimensions setProvider:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts deleteInputTokenBucketOdm]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts deleteInputTokenBucketPcc]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts deleteOutputTokenBucketOdm]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts deleteOutputTokenBucketPcc]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts deleteTokenBucketScheme]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts deleteTotalTokenBucketOdm]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts deleteTotalTokenBucketPcc]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts dictionaryRepresentation]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts hasInputTokenBucketOdm]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts hasInputTokenBucketPcc]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts hasOutputTokenBucketOdm]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts hasOutputTokenBucketPcc]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts hasTokenBucketScheme]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts hasTotalTokenBucketOdm]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts hasTotalTokenBucketPcc]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts hash]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts initWithDictionary:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts initWithJSON:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts inputTokenBucketOdm]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts inputTokenBucketPcc]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts isEqual:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts jsonData]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts outputTokenBucketOdm]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts outputTokenBucketPcc]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts readFrom:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setHasInputTokenBucketOdm:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setHasInputTokenBucketPcc:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setHasOutputTokenBucketOdm:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setHasOutputTokenBucketPcc:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setHasTokenBucketScheme:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setHasTotalTokenBucketOdm:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setHasTotalTokenBucketPcc:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setInputTokenBucketOdm:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setInputTokenBucketPcc:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setOutputTokenBucketOdm:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setOutputTokenBucketPcc:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setTokenBucketScheme:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setTotalTokenBucketOdm:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts setTotalTokenBucketPcc:]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts tokenBucketScheme]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts totalTokenBucketOdm]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts totalTokenBucketPcc]
+ -[ODDSiriSchemaODDLLMSiriTokenCounts writeTo:]
+ -[ORCHSchemaORCHEmergencyModeCause .cxx_destruct]
+ -[ORCHSchemaORCHEmergencyModeCause addMissingAssets:]
+ -[ORCHSchemaORCHEmergencyModeCause clearMissingAssets]
+ -[ORCHSchemaORCHEmergencyModeCause deleteDesiredOrchestrationMode]
+ -[ORCHSchemaORCHEmergencyModeCause deleteMissingAssets]
+ -[ORCHSchemaORCHEmergencyModeCause desiredOrchestrationMode]
+ -[ORCHSchemaORCHEmergencyModeCause dictionaryRepresentation]
+ -[ORCHSchemaORCHEmergencyModeCause hasDesiredOrchestrationMode]
+ -[ORCHSchemaORCHEmergencyModeCause hash]
+ -[ORCHSchemaORCHEmergencyModeCause initWithDictionary:]
+ -[ORCHSchemaORCHEmergencyModeCause initWithJSON:]
+ -[ORCHSchemaORCHEmergencyModeCause isEqual:]
+ -[ORCHSchemaORCHEmergencyModeCause jsonData]
+ -[ORCHSchemaORCHEmergencyModeCause missingAssetsAtIndex:]
+ -[ORCHSchemaORCHEmergencyModeCause missingAssetsCount]
+ -[ORCHSchemaORCHEmergencyModeCause missingAssets]
+ -[ORCHSchemaORCHEmergencyModeCause readFrom:]
+ -[ORCHSchemaORCHEmergencyModeCause setDesiredOrchestrationMode:]
+ -[ORCHSchemaORCHEmergencyModeCause setHasDesiredOrchestrationMode:]
+ -[ORCHSchemaORCHEmergencyModeCause setMissingAssets:]
+ -[ORCHSchemaORCHEmergencyModeCause writeTo:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived .cxx_destruct]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived addIdentityAggressors:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived clearIdentityAggressors]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteDropReason]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteElapsedSinceActivationInMs]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteElapsedToForwardCompletedInMs]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteFailureReason]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteIdentityAggressors]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteIsEligibleForHighConfidenceUserSession]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteIsFinal]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteIsGuest]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteIsRecentlySeen]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteIsScoreOverridden]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deletePhase]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteResultOrdinal]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteTimeSinceLastSeenInSeconds]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteUserIdentityClassification]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteWasForwarded]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteWasIdentityTransition]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived dictionaryRepresentation]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived dropReason]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived elapsedSinceActivationInMs]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived elapsedToForwardCompletedInMs]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived failureReason]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasDropReason]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasElapsedSinceActivationInMs]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasElapsedToForwardCompletedInMs]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasFailureReason]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasIsEligibleForHighConfidenceUserSession]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasIsFinal]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasIsGuest]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasIsRecentlySeen]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasIsScoreOverridden]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasPhase]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasResultOrdinal]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasTimeSinceLastSeenInSeconds]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasUserIdentityClassification]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasWasForwarded]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasWasIdentityTransition]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hash]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived identityAggressorsAtIndex:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived identityAggressorsCount]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived identityAggressors]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived initWithDictionary:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived initWithJSON:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived isEligibleForHighConfidenceUserSession]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived isEqual:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived isFinal]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived isGuest]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived isRecentlySeen]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived isScoreOverridden]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived jsonData]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived phase]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived readFrom:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived resultOrdinal]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setDropReason:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setElapsedSinceActivationInMs:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setElapsedToForwardCompletedInMs:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setFailureReason:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasDropReason:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasElapsedSinceActivationInMs:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasElapsedToForwardCompletedInMs:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasFailureReason:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasIsEligibleForHighConfidenceUserSession:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasIsFinal:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasIsGuest:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasIsRecentlySeen:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasIsScoreOverridden:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasPhase:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasResultOrdinal:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasTimeSinceLastSeenInSeconds:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasUserIdentityClassification:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasWasForwarded:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasWasIdentityTransition:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setIdentityAggressors:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setIsEligibleForHighConfidenceUserSession:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setIsFinal:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setIsGuest:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setIsRecentlySeen:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setIsScoreOverridden:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setPhase:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setResultOrdinal:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setTimeSinceLastSeenInSeconds:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setUserIdentityClassification:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setWasForwarded:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setWasIdentityTransition:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived timeSinceLastSeenInSeconds]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived userIdentityClassification]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived wasForwarded]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived wasIdentityTransition]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived writeTo:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled deleteNumEnrolledMembers]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled deleteNumIdentityTransitions]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled deleteNumResultsReceived]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled deleteStateAtSettlement]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled dictionaryRepresentation]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled hasNumEnrolledMembers]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled hasNumIdentityTransitions]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled hasNumResultsReceived]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled hasStateAtSettlement]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled hash]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled initWithDictionary:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled initWithJSON:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled isEqual:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled jsonData]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled numEnrolledMembers]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled numIdentityTransitions]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled numResultsReceived]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled readFrom:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled setHasNumEnrolledMembers:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled setHasNumIdentityTransitions:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled setHasNumResultsReceived:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled setHasStateAtSettlement:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled setNumEnrolledMembers:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled setNumIdentityTransitions:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled setNumResultsReceived:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled setStateAtSettlement:]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled stateAtSettlement]
+ -[ORCHSchemaORCHSpeakerIdentificationSettled writeTo:]
+ -[PLANNERSchemaPLANNERDirectResponseReference .cxx_destruct]
+ -[PLANNERSchemaPLANNERDirectResponseReference deleteEntity]
+ -[PLANNERSchemaPLANNERDirectResponseReference deleteReferenceKind]
+ -[PLANNERSchemaPLANNERDirectResponseReference dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERDirectResponseReference entity]
+ -[PLANNERSchemaPLANNERDirectResponseReference hasEntity]
+ -[PLANNERSchemaPLANNERDirectResponseReference hasReferenceKind]
+ -[PLANNERSchemaPLANNERDirectResponseReference hash]
+ -[PLANNERSchemaPLANNERDirectResponseReference initWithDictionary:]
+ -[PLANNERSchemaPLANNERDirectResponseReference initWithJSON:]
+ -[PLANNERSchemaPLANNERDirectResponseReference isEqual:]
+ -[PLANNERSchemaPLANNERDirectResponseReference jsonData]
+ -[PLANNERSchemaPLANNERDirectResponseReference readFrom:]
+ -[PLANNERSchemaPLANNERDirectResponseReference referenceKind]
+ -[PLANNERSchemaPLANNERDirectResponseReference setEntity:]
+ -[PLANNERSchemaPLANNERDirectResponseReference setHasEntity:]
+ -[PLANNERSchemaPLANNERDirectResponseReference setHasReferenceKind:]
+ -[PLANNERSchemaPLANNERDirectResponseReference setReferenceKind:]
+ -[PLANNERSchemaPLANNERDirectResponseReference writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled deleteExists]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled exists]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled hasExists]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled hash]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled setExists:]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled setHasExists:]
+ -[PLANNERSchemaPLANNERPCCRoutingCanceled writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext .cxx_destruct]
+ -[PLANNERSchemaPLANNERPCCRoutingContext canceled]
+ -[PLANNERSchemaPLANNERPCCRoutingContext deleteCanceled]
+ -[PLANNERSchemaPLANNERPCCRoutingContext deleteEnded]
+ -[PLANNERSchemaPLANNERPCCRoutingContext deleteFailed]
+ -[PLANNERSchemaPLANNERPCCRoutingContext deleteStartedOrChanged]
+ -[PLANNERSchemaPLANNERPCCRoutingContext dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingContext ended]
+ -[PLANNERSchemaPLANNERPCCRoutingContext failed]
+ -[PLANNERSchemaPLANNERPCCRoutingContext hasCanceled]
+ -[PLANNERSchemaPLANNERPCCRoutingContext hasEnded]
+ -[PLANNERSchemaPLANNERPCCRoutingContext hasFailed]
+ -[PLANNERSchemaPLANNERPCCRoutingContext hasStartedOrChanged]
+ -[PLANNERSchemaPLANNERPCCRoutingContext hash]
+ -[PLANNERSchemaPLANNERPCCRoutingContext initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingContext readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext setCanceled:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext setEnded:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext setFailed:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext setHasCanceled:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext setHasEnded:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext setHasFailed:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext setHasStartedOrChanged:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext setStartedOrChanged:]
+ -[PLANNERSchemaPLANNERPCCRoutingContext startedOrChanged]
+ -[PLANNERSchemaPLANNERPCCRoutingContext whichContextevent]
+ -[PLANNERSchemaPLANNERPCCRoutingContext writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision deleteScoreLarge]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision deleteScoreMedium]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision deleteScoreSmall]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision deleteThresholdLarge]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision deleteThresholdMedium]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision deleteThresholdSmall]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision deleteTier]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision hasScoreLarge]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision hasScoreMedium]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision hasScoreSmall]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision hasThresholdLarge]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision hasThresholdMedium]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision hasThresholdSmall]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision hasTier]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision hash]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision scoreLarge]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision scoreMedium]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision scoreSmall]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setHasScoreLarge:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setHasScoreMedium:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setHasScoreSmall:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setHasThresholdLarge:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setHasThresholdMedium:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setHasThresholdSmall:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setHasTier:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setScoreLarge:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setScoreMedium:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setScoreSmall:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setThresholdLarge:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setThresholdMedium:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setThresholdSmall:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision setTier:]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision thresholdLarge]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision thresholdMedium]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision thresholdSmall]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision tier]
+ -[PLANNERSchemaPLANNERPCCRoutingDecision writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded .cxx_destruct]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded deleteInputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded deleteIsWaitBudgetExceeded]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded deleteOutputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded deleteQualityDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded hasInputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded hasIsWaitBudgetExceeded]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded hasOutputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded hasQualityDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded hash]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded inputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded isWaitBudgetExceeded]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded outputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded qualityDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded setHasInputEffortDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded setHasIsWaitBudgetExceeded:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded setHasOutputEffortDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded setHasQualityDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded setInputEffortDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded setIsWaitBudgetExceeded:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded setOutputEffortDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded setQualityDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingEnded writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed .cxx_destruct]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed addErrors:]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed clearErrors]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed deleteErrors]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed errorsAtIndex:]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed errorsCount]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed errors]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed hash]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed setErrors:]
+ -[PLANNERSchemaPLANNERPCCRoutingFailed writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext .cxx_destruct]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext deleteEnded]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext deleteFailed]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext deleteStartedOrChanged]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext ended]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext failed]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext hasEnded]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext hasFailed]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext hasStartedOrChanged]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext hash]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext setEnded:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext setFailed:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext setHasEnded:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext setHasFailed:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext setHasStartedOrChanged:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext setStartedOrChanged:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext startedOrChanged]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext whichContextevent]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadContext writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded .cxx_destruct]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded deleteModelVersion]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded hasModelVersion]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded hash]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded modelVersion]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded setHasModelVersion:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded setModelVersion:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadEnded writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed .cxx_destruct]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed addErrors:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed clearErrors]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed deleteErrors]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed errorsAtIndex:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed errorsCount]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed errors]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed hash]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed setErrors:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadFailed writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted deleteProducer]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted hasProducer]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted hash]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted producer]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted setHasProducer:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted setProducer:]
+ -[PLANNERSchemaPLANNERPCCRoutingModelLoadStarted writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext .cxx_destruct]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext deleteEnded]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext deleteFailed]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext deleteStartedOrChanged]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext ended]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext failed]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext hasEnded]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext hasFailed]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext hasStartedOrChanged]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext hash]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext setEnded:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext setFailed:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext setHasEnded:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext setHasFailed:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext setHasStartedOrChanged:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext setStartedOrChanged:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext startedOrChanged]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext whichContextevent]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineContext writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded .cxx_destruct]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded deleteInputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded deleteOutputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded deleteQualityDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded hasInputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded hasOutputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded hasQualityDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded hash]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded inputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded outputEffortDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded qualityDecision]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded setHasInputEffortDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded setHasOutputEffortDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded setHasQualityDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded setInputEffortDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded setOutputEffortDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded setQualityDecision:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineEnded writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed .cxx_destruct]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed addErrors:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed clearErrors]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed deleteErrors]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed errorsAtIndex:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed errorsCount]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed errors]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed hash]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed setErrors:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineFailed writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted .cxx_destruct]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted deleteModelVersion]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted deleteOriginalIfRequestId]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted deleteOriginalIfSessionId]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted deleteOriginalRequestId]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted hasModelVersion]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted hasOriginalIfRequestId]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted hasOriginalIfSessionId]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted hasOriginalRequestId]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted hash]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted modelVersion]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted originalIfRequestId]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted originalIfSessionId]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted originalRequestId]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted setHasModelVersion:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted setHasOriginalIfRequestId:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted setHasOriginalIfSessionId:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted setHasOriginalRequestId:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted setModelVersion:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted setOriginalIfRequestId:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted setOriginalIfSessionId:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted setOriginalRequestId:]
+ -[PLANNERSchemaPLANNERPCCRoutingOfflineStarted writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped deleteIsShadowMode]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped deleteSkipReason]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped hasIsShadowMode]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped hasSkipReason]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped hash]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped isShadowMode]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped setHasIsShadowMode:]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped setHasSkipReason:]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped setIsShadowMode:]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped setSkipReason:]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped skipReason]
+ -[PLANNERSchemaPLANNERPCCRoutingSkipped writeTo:]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted .cxx_destruct]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted deleteIsShadowMode]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted deleteModelVersion]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted hasIsShadowMode]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted hasModelVersion]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted hash]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted initWithDictionary:]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted initWithJSON:]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted isEqual:]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted isShadowMode]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted jsonData]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted modelVersion]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted readFrom:]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted setHasIsShadowMode:]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted setHasModelVersion:]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted setIsShadowMode:]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted setModelVersion:]
+ -[PLANNERSchemaPLANNERPCCRoutingStarted writeTo:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked deleteGate]
+ -[PLANNERSchemaPLANNERUserIdentityChecked deleteIsRecentlySeen]
+ -[PLANNERSchemaPLANNERUserIdentityChecked deleteOutcome]
+ -[PLANNERSchemaPLANNERUserIdentityChecked deleteUserClassification]
+ -[PLANNERSchemaPLANNERUserIdentityChecked dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERUserIdentityChecked gate]
+ -[PLANNERSchemaPLANNERUserIdentityChecked hasGate]
+ -[PLANNERSchemaPLANNERUserIdentityChecked hasIsRecentlySeen]
+ -[PLANNERSchemaPLANNERUserIdentityChecked hasOutcome]
+ -[PLANNERSchemaPLANNERUserIdentityChecked hasUserClassification]
+ -[PLANNERSchemaPLANNERUserIdentityChecked hash]
+ -[PLANNERSchemaPLANNERUserIdentityChecked initWithDictionary:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked initWithJSON:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked isEqual:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked isRecentlySeen]
+ -[PLANNERSchemaPLANNERUserIdentityChecked jsonData]
+ -[PLANNERSchemaPLANNERUserIdentityChecked outcome]
+ -[PLANNERSchemaPLANNERUserIdentityChecked readFrom:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked setGate:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked setHasGate:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked setHasIsRecentlySeen:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked setHasOutcome:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked setHasUserClassification:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked setIsRecentlySeen:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked setOutcome:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked setUserClassification:]
+ -[PLANNERSchemaPLANNERUserIdentityChecked userClassification]
+ -[PLANNERSchemaPLANNERUserIdentityChecked writeTo:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested deletePromptOrdinal]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested deleteUserClassification]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested hasPromptOrdinal]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested hasUserClassification]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested hash]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested initWithDictionary:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested initWithJSON:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested isEqual:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested jsonData]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested promptOrdinal]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested readFrom:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested setHasPromptOrdinal:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested setHasUserClassification:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested setPromptOrdinal:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested setUserClassification:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested userClassification]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationRequested writeTo:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved .cxx_destruct]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved deleteError]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved deleteOutcome]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved deletePromptOrdinal]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved dictionaryRepresentation]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved error]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved hasError]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved hasOutcome]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved hasPromptOrdinal]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved hash]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved initWithDictionary:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved initWithJSON:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved isEqual:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved jsonData]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved outcome]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved promptOrdinal]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved readFrom:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved setError:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved setHasError:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved setHasOutcome:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved setHasPromptOrdinal:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved setOutcome:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved setPromptOrdinal:]
+ -[PLANNERSchemaPLANNERUserIdentityConfirmationResolved writeTo:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo .cxx_destruct]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo addDrops:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo clearDrops]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo deleteDrops]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo dictionaryRepresentation]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo dropsAtIndex:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo dropsCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo drops]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo hash]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo initWithDictionary:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo initWithJSON:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo isEqual:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo jsonData]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo readFrom:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo setDrops:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo writeTo:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop deleteDroppedCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop deleteReason]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop dictionaryRepresentation]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop droppedCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop hasDroppedCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop hasReason]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop hash]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop initWithDictionary:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop initWithJSON:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop isEqual:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop jsonData]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop readFrom:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop reason]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop setDroppedCount:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop setHasDroppedCount:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop setHasReason:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop setReason:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop writeTo:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool deleteDescriptionCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool deleteNameCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool deleteParameterCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool descriptionCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool dictionaryRepresentation]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool hasDescriptionCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool hasNameCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool hasParameterCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool hash]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool initWithDictionary:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool initWithJSON:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool isEqual:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool jsonData]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool nameCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool parameterCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool readFrom:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool setDescriptionCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool setHasDescriptionCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool setHasNameCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool setHasParameterCount:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool setNameCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool setParameterCount:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool writeTo:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill bodyCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill deleteBodyCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill deleteDescriptionCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill deleteNameCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill descriptionCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill dictionaryRepresentation]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill hasBodyCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill hasDescriptionCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill hasNameCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill hash]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill initWithDictionary:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill initWithJSON:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill isEqual:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill jsonData]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill nameCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill readFrom:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill setBodyCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill setDescriptionCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill setHasBodyCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill setHasDescriptionCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill setHasNameCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill setNameCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSAppSkill writeTo:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef deleteProvenance]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef deleteRenderedCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef deleteSchemaKind]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef hasProvenance]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef hasRenderedCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef hasSchemaKind]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef provenance]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef renderedCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef schemaKind]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef setHasProvenance:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef setHasRenderedCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef setHasSchemaKind:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef setProvenance:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef setRenderedCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef setSchemaKind:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded deleteErrorResults]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded deleteGeneralResults]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded deleteSuccessResults]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded errorResults]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded generalResults]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded hasErrorResults]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded hasGeneralResults]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded hasSuccessResults]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded setErrorResults:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded setGeneralResults:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded setHasErrorResults:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded setHasGeneralResults:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded setHasSuccessResults:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded setSuccessResults:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded successResults]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded whichPlannertoolsresult]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult .cxx_destruct]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult addErrors:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult clearErrors]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult deleteErrorCode]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult deleteErrorKind]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult deleteErrors]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult dictionaryRepresentation]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult errorCode]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult errorKind]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult errorsAtIndex:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult errorsCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult errors]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult hasErrorCode]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult hasErrorKind]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult hash]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult initWithDictionary:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult initWithJSON:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult isEqual:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult jsonData]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult readFrom:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult setErrorCode:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult setErrorKind:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult setErrors:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult setHasErrorCode:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult setHasErrorKind:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult writeTo:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted addAppIntegrationGates:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted addInputEntities:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted appIntegrationGatesAtIndex:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted appIntegrationGatesCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted appIntegrationGates]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted appIntegrationSchemaSource]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted clearAppIntegrationGates]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted clearInputEntities]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted deleteAppIntegrationGates]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted deleteAppIntegrationSchemaSource]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted deleteGenerableEntityArgumentCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted deleteInputEntities]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted generableEntityArgumentCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted hasAppIntegrationSchemaSource]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted hasGenerableEntityArgumentCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted inputEntitiesAtIndex:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted inputEntitiesCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted inputEntities]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted setAppIntegrationGates:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted setAppIntegrationSchemaSource:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted setGenerableEntityArgumentCount:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted setHasAppIntegrationSchemaSource:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted setHasGenerableEntityArgumentCount:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted setInputEntities:]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated .cxx_destruct]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated deleteSamRequestId]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated deleteSearchTaggingResult]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated dictionaryRepresentation]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated hasSamRequestId]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated hasSearchTaggingResult]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated hash]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated initWithDictionary:]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated initWithJSON:]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated isEqual:]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated jsonData]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated readFrom:]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated samRequestId]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated searchTaggingResult]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated setHasSamRequestId:]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated setHasSearchTaggingResult:]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated setSamRequestId:]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated setSearchTaggingResult:]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated writeTo:]
+ -[SASchemaSARemoteSearchCanceled deleteExists]
+ -[SASchemaSARemoteSearchCanceled dictionaryRepresentation]
+ -[SASchemaSARemoteSearchCanceled exists]
+ -[SASchemaSARemoteSearchCanceled hasExists]
+ -[SASchemaSARemoteSearchCanceled hash]
+ -[SASchemaSARemoteSearchCanceled initWithDictionary:]
+ -[SASchemaSARemoteSearchCanceled initWithJSON:]
+ -[SASchemaSARemoteSearchCanceled isEqual:]
+ -[SASchemaSARemoteSearchCanceled jsonData]
+ -[SASchemaSARemoteSearchCanceled readFrom:]
+ -[SASchemaSARemoteSearchCanceled setExists:]
+ -[SASchemaSARemoteSearchCanceled setHasExists:]
+ -[SASchemaSARemoteSearchCanceled writeTo:]
+ -[SASchemaSARemoteSearchContext .cxx_destruct]
+ -[SASchemaSARemoteSearchContext canceled]
+ -[SASchemaSARemoteSearchContext deleteCanceled]
+ -[SASchemaSARemoteSearchContext deleteEnded]
+ -[SASchemaSARemoteSearchContext deleteFailed]
+ -[SASchemaSARemoteSearchContext deleteStartedOrChanged]
+ -[SASchemaSARemoteSearchContext dictionaryRepresentation]
+ -[SASchemaSARemoteSearchContext ended]
+ -[SASchemaSARemoteSearchContext failed]
+ -[SASchemaSARemoteSearchContext hasCanceled]
+ -[SASchemaSARemoteSearchContext hasEnded]
+ -[SASchemaSARemoteSearchContext hasFailed]
+ -[SASchemaSARemoteSearchContext hasStartedOrChanged]
+ -[SASchemaSARemoteSearchContext hash]
+ -[SASchemaSARemoteSearchContext initWithDictionary:]
+ -[SASchemaSARemoteSearchContext initWithJSON:]
+ -[SASchemaSARemoteSearchContext isEqual:]
+ -[SASchemaSARemoteSearchContext jsonData]
+ -[SASchemaSARemoteSearchContext readFrom:]
+ -[SASchemaSARemoteSearchContext setCanceled:]
+ -[SASchemaSARemoteSearchContext setEnded:]
+ -[SASchemaSARemoteSearchContext setFailed:]
+ -[SASchemaSARemoteSearchContext setHasCanceled:]
+ -[SASchemaSARemoteSearchContext setHasEnded:]
+ -[SASchemaSARemoteSearchContext setHasFailed:]
+ -[SASchemaSARemoteSearchContext setHasStartedOrChanged:]
+ -[SASchemaSARemoteSearchContext setStartedOrChanged:]
+ -[SASchemaSARemoteSearchContext startedOrChanged]
+ -[SASchemaSARemoteSearchContext whichContextevent]
+ -[SASchemaSARemoteSearchContext writeTo:]
+ -[SASchemaSARemoteSearchEnded deleteExists]
+ -[SASchemaSARemoteSearchEnded dictionaryRepresentation]
+ -[SASchemaSARemoteSearchEnded exists]
+ -[SASchemaSARemoteSearchEnded hasExists]
+ -[SASchemaSARemoteSearchEnded hash]
+ -[SASchemaSARemoteSearchEnded initWithDictionary:]
+ -[SASchemaSARemoteSearchEnded initWithJSON:]
+ -[SASchemaSARemoteSearchEnded isEqual:]
+ -[SASchemaSARemoteSearchEnded jsonData]
+ -[SASchemaSARemoteSearchEnded readFrom:]
+ -[SASchemaSARemoteSearchEnded setExists:]
+ -[SASchemaSARemoteSearchEnded setHasExists:]
+ -[SASchemaSARemoteSearchEnded writeTo:]
+ -[SASchemaSARemoteSearchFailed .cxx_destruct]
+ -[SASchemaSARemoteSearchFailed deleteError]
+ -[SASchemaSARemoteSearchFailed dictionaryRepresentation]
+ -[SASchemaSARemoteSearchFailed error]
+ -[SASchemaSARemoteSearchFailed hasError]
+ -[SASchemaSARemoteSearchFailed hash]
+ -[SASchemaSARemoteSearchFailed initWithDictionary:]
+ -[SASchemaSARemoteSearchFailed initWithJSON:]
+ -[SASchemaSARemoteSearchFailed isEqual:]
+ -[SASchemaSARemoteSearchFailed jsonData]
+ -[SASchemaSARemoteSearchFailed readFrom:]
+ -[SASchemaSARemoteSearchFailed setError:]
+ -[SASchemaSARemoteSearchFailed setHasError:]
+ -[SASchemaSARemoteSearchFailed writeTo:]
+ -[SASchemaSARemoteSearchStarted deleteExists]
+ -[SASchemaSARemoteSearchStarted dictionaryRepresentation]
+ -[SASchemaSARemoteSearchStarted exists]
+ -[SASchemaSARemoteSearchStarted hasExists]
+ -[SASchemaSARemoteSearchStarted hash]
+ -[SASchemaSARemoteSearchStarted initWithDictionary:]
+ -[SASchemaSARemoteSearchStarted initWithJSON:]
+ -[SASchemaSARemoteSearchStarted isEqual:]
+ -[SASchemaSARemoteSearchStarted jsonData]
+ -[SASchemaSARemoteSearchStarted readFrom:]
+ -[SASchemaSARemoteSearchStarted setExists:]
+ -[SASchemaSARemoteSearchStarted setHasExists:]
+ -[SASchemaSARemoteSearchStarted writeTo:]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped deleteExists]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped dictionaryRepresentation]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped exists]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped hasExists]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped hash]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped initWithDictionary:]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped initWithJSON:]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped isEqual:]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped jsonData]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped readFrom:]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped setExists:]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped setHasExists:]
+ -[SISchemaUEICarPlayBannerPreprocessedTapped writeTo:]
+ -[SISchemaUEIDisplayedWeblink .cxx_destruct]
+ -[SISchemaUEIDisplayedWeblink deletePosition]
+ -[SISchemaUEIDisplayedWeblink deleteTopic]
+ -[SISchemaUEIDisplayedWeblink deleteUrl]
+ -[SISchemaUEIDisplayedWeblink dictionaryRepresentation]
+ -[SISchemaUEIDisplayedWeblink hasPosition]
+ -[SISchemaUEIDisplayedWeblink hasTopic]
+ -[SISchemaUEIDisplayedWeblink hasUrl]
+ -[SISchemaUEIDisplayedWeblink hash]
+ -[SISchemaUEIDisplayedWeblink initWithDictionary:]
+ -[SISchemaUEIDisplayedWeblink initWithJSON:]
+ -[SISchemaUEIDisplayedWeblink isEqual:]
+ -[SISchemaUEIDisplayedWeblink jsonData]
+ -[SISchemaUEIDisplayedWeblink position]
+ -[SISchemaUEIDisplayedWeblink readFrom:]
+ -[SISchemaUEIDisplayedWeblink setHasPosition:]
+ -[SISchemaUEIDisplayedWeblink setHasTopic:]
+ -[SISchemaUEIDisplayedWeblink setHasUrl:]
+ -[SISchemaUEIDisplayedWeblink setPosition:]
+ -[SISchemaUEIDisplayedWeblink setTopic:]
+ -[SISchemaUEIDisplayedWeblink setUrl:]
+ -[SISchemaUEIDisplayedWeblink topic]
+ -[SISchemaUEIDisplayedWeblink url]
+ -[SISchemaUEIDisplayedWeblink writeTo:]
+ -[SISchemaUEILinkTapped .cxx_destruct]
+ -[SISchemaUEILinkTapped deleteUrl]
+ -[SISchemaUEILinkTapped deleteWeblinkMetadata]
+ -[SISchemaUEILinkTapped hasUrl]
+ -[SISchemaUEILinkTapped hasWeblinkMetadata]
+ -[SISchemaUEILinkTapped setHasUrl:]
+ -[SISchemaUEILinkTapped setHasWeblinkMetadata:]
+ -[SISchemaUEILinkTapped setUrl:]
+ -[SISchemaUEILinkTapped setWeblinkMetadata:]
+ -[SISchemaUEILinkTapped url]
+ -[SISchemaUEILinkTapped weblinkMetadata]
+ -[SISchemaUEIResponseAppLaunchCanceled deleteExists]
+ -[SISchemaUEIResponseAppLaunchCanceled dictionaryRepresentation]
+ -[SISchemaUEIResponseAppLaunchCanceled exists]
+ -[SISchemaUEIResponseAppLaunchCanceled hasExists]
+ -[SISchemaUEIResponseAppLaunchCanceled hash]
+ -[SISchemaUEIResponseAppLaunchCanceled initWithDictionary:]
+ -[SISchemaUEIResponseAppLaunchCanceled initWithJSON:]
+ -[SISchemaUEIResponseAppLaunchCanceled isEqual:]
+ -[SISchemaUEIResponseAppLaunchCanceled jsonData]
+ -[SISchemaUEIResponseAppLaunchCanceled readFrom:]
+ -[SISchemaUEIResponseAppLaunchCanceled setExists:]
+ -[SISchemaUEIResponseAppLaunchCanceled setHasExists:]
+ -[SISchemaUEIResponseAppLaunchCanceled writeTo:]
+ -[SISchemaUEIResponseAppLaunchContext .cxx_destruct]
+ -[SISchemaUEIResponseAppLaunchContext canceled]
+ -[SISchemaUEIResponseAppLaunchContext deleteCanceled]
+ -[SISchemaUEIResponseAppLaunchContext deleteEnded]
+ -[SISchemaUEIResponseAppLaunchContext deleteFailed]
+ -[SISchemaUEIResponseAppLaunchContext deleteStartedOrChanged]
+ -[SISchemaUEIResponseAppLaunchContext dictionaryRepresentation]
+ -[SISchemaUEIResponseAppLaunchContext ended]
+ -[SISchemaUEIResponseAppLaunchContext failed]
+ -[SISchemaUEIResponseAppLaunchContext hasCanceled]
+ -[SISchemaUEIResponseAppLaunchContext hasEnded]
+ -[SISchemaUEIResponseAppLaunchContext hasFailed]
+ -[SISchemaUEIResponseAppLaunchContext hasStartedOrChanged]
+ -[SISchemaUEIResponseAppLaunchContext hash]
+ -[SISchemaUEIResponseAppLaunchContext initWithDictionary:]
+ -[SISchemaUEIResponseAppLaunchContext initWithJSON:]
+ -[SISchemaUEIResponseAppLaunchContext isEqual:]
+ -[SISchemaUEIResponseAppLaunchContext jsonData]
+ -[SISchemaUEIResponseAppLaunchContext readFrom:]
+ -[SISchemaUEIResponseAppLaunchContext setCanceled:]
+ -[SISchemaUEIResponseAppLaunchContext setEnded:]
+ -[SISchemaUEIResponseAppLaunchContext setFailed:]
+ -[SISchemaUEIResponseAppLaunchContext setHasCanceled:]
+ -[SISchemaUEIResponseAppLaunchContext setHasEnded:]
+ -[SISchemaUEIResponseAppLaunchContext setHasFailed:]
+ -[SISchemaUEIResponseAppLaunchContext setHasStartedOrChanged:]
+ -[SISchemaUEIResponseAppLaunchContext setStartedOrChanged:]
+ -[SISchemaUEIResponseAppLaunchContext startedOrChanged]
+ -[SISchemaUEIResponseAppLaunchContext whichContextevent]
+ -[SISchemaUEIResponseAppLaunchContext writeTo:]
+ -[SISchemaUEIResponseAppLaunchEnded .cxx_destruct]
+ -[SISchemaUEIResponseAppLaunchEnded deleteExecutorAppIntentMetrics]
+ -[SISchemaUEIResponseAppLaunchEnded dictionaryRepresentation]
+ -[SISchemaUEIResponseAppLaunchEnded executorAppIntentMetrics]
+ -[SISchemaUEIResponseAppLaunchEnded hasExecutorAppIntentMetrics]
+ -[SISchemaUEIResponseAppLaunchEnded hash]
+ -[SISchemaUEIResponseAppLaunchEnded initWithDictionary:]
+ -[SISchemaUEIResponseAppLaunchEnded initWithJSON:]
+ -[SISchemaUEIResponseAppLaunchEnded isEqual:]
+ -[SISchemaUEIResponseAppLaunchEnded jsonData]
+ -[SISchemaUEIResponseAppLaunchEnded readFrom:]
+ -[SISchemaUEIResponseAppLaunchEnded setExecutorAppIntentMetrics:]
+ -[SISchemaUEIResponseAppLaunchEnded setHasExecutorAppIntentMetrics:]
+ -[SISchemaUEIResponseAppLaunchEnded writeTo:]
+ -[SISchemaUEIResponseAppLaunchFailed .cxx_destruct]
+ -[SISchemaUEIResponseAppLaunchFailed addErrors:]
+ -[SISchemaUEIResponseAppLaunchFailed clearErrors]
+ -[SISchemaUEIResponseAppLaunchFailed deleteErrors]
+ -[SISchemaUEIResponseAppLaunchFailed dictionaryRepresentation]
+ -[SISchemaUEIResponseAppLaunchFailed errorsAtIndex:]
+ -[SISchemaUEIResponseAppLaunchFailed errorsCount]
+ -[SISchemaUEIResponseAppLaunchFailed errors]
+ -[SISchemaUEIResponseAppLaunchFailed hash]
+ -[SISchemaUEIResponseAppLaunchFailed initWithDictionary:]
+ -[SISchemaUEIResponseAppLaunchFailed initWithJSON:]
+ -[SISchemaUEIResponseAppLaunchFailed isEqual:]
+ -[SISchemaUEIResponseAppLaunchFailed jsonData]
+ -[SISchemaUEIResponseAppLaunchFailed readFrom:]
+ -[SISchemaUEIResponseAppLaunchFailed setErrors:]
+ -[SISchemaUEIResponseAppLaunchFailed writeTo:]
+ -[SISchemaUEIResponseAppLaunchStarted deleteExists]
+ -[SISchemaUEIResponseAppLaunchStarted dictionaryRepresentation]
+ -[SISchemaUEIResponseAppLaunchStarted exists]
+ -[SISchemaUEIResponseAppLaunchStarted hasExists]
+ -[SISchemaUEIResponseAppLaunchStarted hash]
+ -[SISchemaUEIResponseAppLaunchStarted initWithDictionary:]
+ -[SISchemaUEIResponseAppLaunchStarted initWithJSON:]
+ -[SISchemaUEIResponseAppLaunchStarted isEqual:]
+ -[SISchemaUEIResponseAppLaunchStarted jsonData]
+ -[SISchemaUEIResponseAppLaunchStarted readFrom:]
+ -[SISchemaUEIResponseAppLaunchStarted setExists:]
+ -[SISchemaUEIResponseAppLaunchStarted setHasExists:]
+ -[SISchemaUEIResponseAppLaunchStarted writeTo:]
+ -[SISchemaUEIResponseScrolled deleteReachedLastLine]
+ -[SISchemaUEIResponseScrolled dictionaryRepresentation]
+ -[SISchemaUEIResponseScrolled hasReachedLastLine]
+ -[SISchemaUEIResponseScrolled hash]
+ -[SISchemaUEIResponseScrolled initWithDictionary:]
+ -[SISchemaUEIResponseScrolled initWithJSON:]
+ -[SISchemaUEIResponseScrolled isEqual:]
+ -[SISchemaUEIResponseScrolled jsonData]
+ -[SISchemaUEIResponseScrolled reachedLastLine]
+ -[SISchemaUEIResponseScrolled readFrom:]
+ -[SISchemaUEIResponseScrolled setHasReachedLastLine:]
+ -[SISchemaUEIResponseScrolled setReachedLastLine:]
+ -[SISchemaUEIResponseScrolled writeTo:]
+ -[SISchemaUEIUserFeedbackProvided deleteFeedbackType]
+ -[SISchemaUEIUserFeedbackProvided dictionaryRepresentation]
+ -[SISchemaUEIUserFeedbackProvided feedbackType]
+ -[SISchemaUEIUserFeedbackProvided hasFeedbackType]
+ -[SISchemaUEIUserFeedbackProvided hash]
+ -[SISchemaUEIUserFeedbackProvided initWithDictionary:]
+ -[SISchemaUEIUserFeedbackProvided initWithJSON:]
+ -[SISchemaUEIUserFeedbackProvided isEqual:]
+ -[SISchemaUEIUserFeedbackProvided jsonData]
+ -[SISchemaUEIUserFeedbackProvided readFrom:]
+ -[SISchemaUEIUserFeedbackProvided setFeedbackType:]
+ -[SISchemaUEIUserFeedbackProvided setHasFeedbackType:]
+ -[SISchemaUEIUserFeedbackProvided writeTo:]
+ -[SISchemaUEIWeblinkMetadata deleteOpenSource]
+ -[SISchemaUEIWeblinkMetadata deletePosition]
+ -[SISchemaUEIWeblinkMetadata dictionaryRepresentation]
+ -[SISchemaUEIWeblinkMetadata hasOpenSource]
+ -[SISchemaUEIWeblinkMetadata hasPosition]
+ -[SISchemaUEIWeblinkMetadata hash]
+ -[SISchemaUEIWeblinkMetadata initWithDictionary:]
+ -[SISchemaUEIWeblinkMetadata initWithJSON:]
+ -[SISchemaUEIWeblinkMetadata isEqual:]
+ -[SISchemaUEIWeblinkMetadata jsonData]
+ -[SISchemaUEIWeblinkMetadata openSource]
+ -[SISchemaUEIWeblinkMetadata position]
+ -[SISchemaUEIWeblinkMetadata readFrom:]
+ -[SISchemaUEIWeblinkMetadata setHasOpenSource:]
+ -[SISchemaUEIWeblinkMetadata setHasPosition:]
+ -[SISchemaUEIWeblinkMetadata setOpenSource:]
+ -[SISchemaUEIWeblinkMetadata setPosition:]
+ -[SISchemaUEIWeblinkMetadata writeTo:]
+ -[SISchemaUEIWeblinksDisplayed .cxx_destruct]
+ -[SISchemaUEIWeblinksDisplayed addWeblinks:]
+ -[SISchemaUEIWeblinksDisplayed clearWeblinks]
+ -[SISchemaUEIWeblinksDisplayed deleteIsSearchAllOffered]
+ -[SISchemaUEIWeblinksDisplayed deleteWeblinkCategory]
+ -[SISchemaUEIWeblinksDisplayed deleteWeblinks]
+ -[SISchemaUEIWeblinksDisplayed dictionaryRepresentation]
+ -[SISchemaUEIWeblinksDisplayed hasIsSearchAllOffered]
+ -[SISchemaUEIWeblinksDisplayed hasWeblinkCategory]
+ -[SISchemaUEIWeblinksDisplayed hash]
+ -[SISchemaUEIWeblinksDisplayed initWithDictionary:]
+ -[SISchemaUEIWeblinksDisplayed initWithJSON:]
+ -[SISchemaUEIWeblinksDisplayed isEqual:]
+ -[SISchemaUEIWeblinksDisplayed isSearchAllOffered]
+ -[SISchemaUEIWeblinksDisplayed jsonData]
+ -[SISchemaUEIWeblinksDisplayed readFrom:]
+ -[SISchemaUEIWeblinksDisplayed setHasIsSearchAllOffered:]
+ -[SISchemaUEIWeblinksDisplayed setHasWeblinkCategory:]
+ -[SISchemaUEIWeblinksDisplayed setIsSearchAllOffered:]
+ -[SISchemaUEIWeblinksDisplayed setWeblinkCategory:]
+ -[SISchemaUEIWeblinksDisplayed setWeblinks:]
+ -[SISchemaUEIWeblinksDisplayed weblinkCategory]
+ -[SISchemaUEIWeblinksDisplayed weblinksAtIndex:]
+ -[SISchemaUEIWeblinksDisplayed weblinksCount]
+ -[SISchemaUEIWeblinksDisplayed weblinks]
+ -[SISchemaUEIWeblinksDisplayed writeTo:]
+ -[STSchemaSTGlobalBatchSearchRequestEnded deletePegasusCallClientMetrics]
+ -[STSchemaSTGlobalBatchSearchRequestEnded hasPegasusCallClientMetrics]
+ -[STSchemaSTGlobalBatchSearchRequestEnded pegasusCallClientMetrics]
+ -[STSchemaSTGlobalBatchSearchRequestEnded setHasPegasusCallClientMetrics:]
+ -[STSchemaSTGlobalBatchSearchRequestEnded setPegasusCallClientMetrics:]
+ -[STSchemaSTGlobalBatchSearchRequestFailed deletePegasusCallClientMetrics]
+ -[STSchemaSTGlobalBatchSearchRequestFailed hasPegasusCallClientMetrics]
+ -[STSchemaSTGlobalBatchSearchRequestFailed pegasusCallClientMetrics]
+ -[STSchemaSTGlobalBatchSearchRequestFailed setHasPegasusCallClientMetrics:]
+ -[STSchemaSTGlobalBatchSearchRequestFailed setPegasusCallClientMetrics:]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled deleteExists]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled dictionaryRepresentation]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled exists]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled hasExists]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled hash]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled initWithDictionary:]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled initWithJSON:]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled isEqual:]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled jsonData]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled readFrom:]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled setExists:]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled setHasExists:]
+ -[STSchemaSTHomeKitHomeGraphLoadCanceled writeTo:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext .cxx_destruct]
+ -[STSchemaSTHomeKitHomeGraphLoadContext canceled]
+ -[STSchemaSTHomeKitHomeGraphLoadContext deleteCanceled]
+ -[STSchemaSTHomeKitHomeGraphLoadContext deleteEnded]
+ -[STSchemaSTHomeKitHomeGraphLoadContext deleteFailed]
+ -[STSchemaSTHomeKitHomeGraphLoadContext deleteStartedOrChanged]
+ -[STSchemaSTHomeKitHomeGraphLoadContext dictionaryRepresentation]
+ -[STSchemaSTHomeKitHomeGraphLoadContext ended]
+ -[STSchemaSTHomeKitHomeGraphLoadContext failed]
+ -[STSchemaSTHomeKitHomeGraphLoadContext hasCanceled]
+ -[STSchemaSTHomeKitHomeGraphLoadContext hasEnded]
+ -[STSchemaSTHomeKitHomeGraphLoadContext hasFailed]
+ -[STSchemaSTHomeKitHomeGraphLoadContext hasStartedOrChanged]
+ -[STSchemaSTHomeKitHomeGraphLoadContext hash]
+ -[STSchemaSTHomeKitHomeGraphLoadContext initWithDictionary:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext initWithJSON:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext isEqual:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext jsonData]
+ -[STSchemaSTHomeKitHomeGraphLoadContext readFrom:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext setCanceled:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext setEnded:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext setFailed:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext setHasCanceled:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext setHasEnded:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext setHasFailed:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext setHasStartedOrChanged:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext setStartedOrChanged:]
+ -[STSchemaSTHomeKitHomeGraphLoadContext startedOrChanged]
+ -[STSchemaSTHomeKitHomeGraphLoadContext whichContextevent]
+ -[STSchemaSTHomeKitHomeGraphLoadContext writeTo:]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded deleteHomeGraphSizeBucket]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded dictionaryRepresentation]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded hasHomeGraphSizeBucket]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded hash]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded homeGraphSizeBucket]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded initWithDictionary:]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded initWithJSON:]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded isEqual:]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded jsonData]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded readFrom:]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded setHasHomeGraphSizeBucket:]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded setHomeGraphSizeBucket:]
+ -[STSchemaSTHomeKitHomeGraphLoadEnded writeTo:]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed .cxx_destruct]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed addErrors:]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed clearErrors]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed deleteErrors]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed dictionaryRepresentation]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed errorsAtIndex:]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed errorsCount]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed errors]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed hash]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed initWithDictionary:]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed initWithJSON:]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed isEqual:]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed jsonData]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed readFrom:]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed setErrors:]
+ -[STSchemaSTHomeKitHomeGraphLoadFailed writeTo:]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted deleteLoadReason]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted dictionaryRepresentation]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted hasLoadReason]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted hash]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted initWithDictionary:]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted initWithJSON:]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted isEqual:]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted jsonData]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted loadReason]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted readFrom:]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted setHasLoadReason:]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted setLoadReason:]
+ -[STSchemaSTHomeKitHomeGraphLoadStarted writeTo:]
+ -[STSchemaSTHomeKitSearchCanceled deleteExists]
+ -[STSchemaSTHomeKitSearchCanceled dictionaryRepresentation]
+ -[STSchemaSTHomeKitSearchCanceled exists]
+ -[STSchemaSTHomeKitSearchCanceled hasExists]
+ -[STSchemaSTHomeKitSearchCanceled hash]
+ -[STSchemaSTHomeKitSearchCanceled initWithDictionary:]
+ -[STSchemaSTHomeKitSearchCanceled initWithJSON:]
+ -[STSchemaSTHomeKitSearchCanceled isEqual:]
+ -[STSchemaSTHomeKitSearchCanceled jsonData]
+ -[STSchemaSTHomeKitSearchCanceled readFrom:]
+ -[STSchemaSTHomeKitSearchCanceled setExists:]
+ -[STSchemaSTHomeKitSearchCanceled setHasExists:]
+ -[STSchemaSTHomeKitSearchCanceled writeTo:]
+ -[STSchemaSTHomeKitSearchContext .cxx_destruct]
+ -[STSchemaSTHomeKitSearchContext canceled]
+ -[STSchemaSTHomeKitSearchContext deleteCanceled]
+ -[STSchemaSTHomeKitSearchContext deleteEnded]
+ -[STSchemaSTHomeKitSearchContext deleteFailed]
+ -[STSchemaSTHomeKitSearchContext deleteStartedOrChanged]
+ -[STSchemaSTHomeKitSearchContext dictionaryRepresentation]
+ -[STSchemaSTHomeKitSearchContext ended]
+ -[STSchemaSTHomeKitSearchContext failed]
+ -[STSchemaSTHomeKitSearchContext hasCanceled]
+ -[STSchemaSTHomeKitSearchContext hasEnded]
+ -[STSchemaSTHomeKitSearchContext hasFailed]
+ -[STSchemaSTHomeKitSearchContext hasStartedOrChanged]
+ -[STSchemaSTHomeKitSearchContext hash]
+ -[STSchemaSTHomeKitSearchContext initWithDictionary:]
+ -[STSchemaSTHomeKitSearchContext initWithJSON:]
+ -[STSchemaSTHomeKitSearchContext isEqual:]
+ -[STSchemaSTHomeKitSearchContext jsonData]
+ -[STSchemaSTHomeKitSearchContext readFrom:]
+ -[STSchemaSTHomeKitSearchContext setCanceled:]
+ -[STSchemaSTHomeKitSearchContext setEnded:]
+ -[STSchemaSTHomeKitSearchContext setFailed:]
+ -[STSchemaSTHomeKitSearchContext setHasCanceled:]
+ -[STSchemaSTHomeKitSearchContext setHasEnded:]
+ -[STSchemaSTHomeKitSearchContext setHasFailed:]
+ -[STSchemaSTHomeKitSearchContext setHasStartedOrChanged:]
+ -[STSchemaSTHomeKitSearchContext setStartedOrChanged:]
+ -[STSchemaSTHomeKitSearchContext startedOrChanged]
+ -[STSchemaSTHomeKitSearchContext whichContextevent]
+ -[STSchemaSTHomeKitSearchContext writeTo:]
+ -[STSchemaSTHomeKitSearchEnded .cxx_destruct]
+ -[STSchemaSTHomeKitSearchEnded addResult:]
+ -[STSchemaSTHomeKitSearchEnded clearResult]
+ -[STSchemaSTHomeKitSearchEnded deleteEmptyResultReason]
+ -[STSchemaSTHomeKitSearchEnded deleteHomeGraphSizeBucket]
+ -[STSchemaSTHomeKitSearchEnded deleteResult]
+ -[STSchemaSTHomeKitSearchEnded dictionaryRepresentation]
+ -[STSchemaSTHomeKitSearchEnded emptyResultReason]
+ -[STSchemaSTHomeKitSearchEnded hasEmptyResultReason]
+ -[STSchemaSTHomeKitSearchEnded hasHomeGraphSizeBucket]
+ -[STSchemaSTHomeKitSearchEnded hash]
+ -[STSchemaSTHomeKitSearchEnded homeGraphSizeBucket]
+ -[STSchemaSTHomeKitSearchEnded initWithDictionary:]
+ -[STSchemaSTHomeKitSearchEnded initWithJSON:]
+ -[STSchemaSTHomeKitSearchEnded isEqual:]
+ -[STSchemaSTHomeKitSearchEnded jsonData]
+ -[STSchemaSTHomeKitSearchEnded readFrom:]
+ -[STSchemaSTHomeKitSearchEnded resultAtIndex:]
+ -[STSchemaSTHomeKitSearchEnded resultCount]
+ -[STSchemaSTHomeKitSearchEnded results]
+ -[STSchemaSTHomeKitSearchEnded setEmptyResultReason:]
+ -[STSchemaSTHomeKitSearchEnded setHasEmptyResultReason:]
+ -[STSchemaSTHomeKitSearchEnded setHasHomeGraphSizeBucket:]
+ -[STSchemaSTHomeKitSearchEnded setHomeGraphSizeBucket:]
+ -[STSchemaSTHomeKitSearchEnded setResults:]
+ -[STSchemaSTHomeKitSearchEnded writeTo:]
+ -[STSchemaSTHomeKitSearchFailed .cxx_destruct]
+ -[STSchemaSTHomeKitSearchFailed addErrors:]
+ -[STSchemaSTHomeKitSearchFailed clearErrors]
+ -[STSchemaSTHomeKitSearchFailed deleteErrors]
+ -[STSchemaSTHomeKitSearchFailed dictionaryRepresentation]
+ -[STSchemaSTHomeKitSearchFailed errorsAtIndex:]
+ -[STSchemaSTHomeKitSearchFailed errorsCount]
+ -[STSchemaSTHomeKitSearchFailed errors]
+ -[STSchemaSTHomeKitSearchFailed hash]
+ -[STSchemaSTHomeKitSearchFailed initWithDictionary:]
+ -[STSchemaSTHomeKitSearchFailed initWithJSON:]
+ -[STSchemaSTHomeKitSearchFailed isEqual:]
+ -[STSchemaSTHomeKitSearchFailed jsonData]
+ -[STSchemaSTHomeKitSearchFailed readFrom:]
+ -[STSchemaSTHomeKitSearchFailed setErrors:]
+ -[STSchemaSTHomeKitSearchFailed writeTo:]
+ -[STSchemaSTHomeKitSearchResult deleteEntityType]
+ -[STSchemaSTHomeKitSearchResult dictionaryRepresentation]
+ -[STSchemaSTHomeKitSearchResult entityType]
+ -[STSchemaSTHomeKitSearchResult hasEntityType]
+ -[STSchemaSTHomeKitSearchResult hash]
+ -[STSchemaSTHomeKitSearchResult initWithDictionary:]
+ -[STSchemaSTHomeKitSearchResult initWithJSON:]
+ -[STSchemaSTHomeKitSearchResult isEqual:]
+ -[STSchemaSTHomeKitSearchResult jsonData]
+ -[STSchemaSTHomeKitSearchResult readFrom:]
+ -[STSchemaSTHomeKitSearchResult setEntityType:]
+ -[STSchemaSTHomeKitSearchResult setHasEntityType:]
+ -[STSchemaSTHomeKitSearchResult writeTo:]
+ -[STSchemaSTHomeKitSearchStarted .cxx_destruct]
+ -[STSchemaSTHomeKitSearchStarted addRequestTypes:]
+ -[STSchemaSTHomeKitSearchStarted clearRequestTypes]
+ -[STSchemaSTHomeKitSearchStarted deleteHomeClauseCount]
+ -[STSchemaSTHomeKitSearchStarted deleteIsHomeGraphCached]
+ -[STSchemaSTHomeKitSearchStarted deleteRequestTypes]
+ -[STSchemaSTHomeKitSearchStarted dictionaryRepresentation]
+ -[STSchemaSTHomeKitSearchStarted hasHomeClauseCount]
+ -[STSchemaSTHomeKitSearchStarted hasIsHomeGraphCached]
+ -[STSchemaSTHomeKitSearchStarted hash]
+ -[STSchemaSTHomeKitSearchStarted homeClauseCount]
+ -[STSchemaSTHomeKitSearchStarted initWithDictionary:]
+ -[STSchemaSTHomeKitSearchStarted initWithJSON:]
+ -[STSchemaSTHomeKitSearchStarted isEqual:]
+ -[STSchemaSTHomeKitSearchStarted isHomeGraphCached]
+ -[STSchemaSTHomeKitSearchStarted jsonData]
+ -[STSchemaSTHomeKitSearchStarted readFrom:]
+ -[STSchemaSTHomeKitSearchStarted requestTypesAtIndex:]
+ -[STSchemaSTHomeKitSearchStarted requestTypesCount]
+ -[STSchemaSTHomeKitSearchStarted requestTypes]
+ -[STSchemaSTHomeKitSearchStarted setHasHomeClauseCount:]
+ -[STSchemaSTHomeKitSearchStarted setHasIsHomeGraphCached:]
+ -[STSchemaSTHomeKitSearchStarted setHomeClauseCount:]
+ -[STSchemaSTHomeKitSearchStarted setIsHomeGraphCached:]
+ -[STSchemaSTHomeKitSearchStarted setRequestTypes:]
+ -[STSchemaSTHomeKitSearchStarted writeTo:]
+ -[STSchemaSTHybridLocalSearchCanceled deleteExists]
+ -[STSchemaSTHybridLocalSearchCanceled dictionaryRepresentation]
+ -[STSchemaSTHybridLocalSearchCanceled exists]
+ -[STSchemaSTHybridLocalSearchCanceled hasExists]
+ -[STSchemaSTHybridLocalSearchCanceled hash]
+ -[STSchemaSTHybridLocalSearchCanceled initWithDictionary:]
+ -[STSchemaSTHybridLocalSearchCanceled initWithJSON:]
+ -[STSchemaSTHybridLocalSearchCanceled isEqual:]
+ -[STSchemaSTHybridLocalSearchCanceled jsonData]
+ -[STSchemaSTHybridLocalSearchCanceled readFrom:]
+ -[STSchemaSTHybridLocalSearchCanceled setExists:]
+ -[STSchemaSTHybridLocalSearchCanceled setHasExists:]
+ -[STSchemaSTHybridLocalSearchCanceled writeTo:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics .cxx_destruct]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics cascadeItemType]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics cascadeSetCount]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics deleteCascadeItemType]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics deleteCascadeSetCount]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics deleteDomainId]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics deleteItemsEnumeratedCount]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics deleteResultCount]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics dictionaryRepresentation]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics domainId]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics hasCascadeItemType]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics hasCascadeSetCount]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics hasDomainId]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics hasItemsEnumeratedCount]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics hasResultCount]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics hash]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics initWithDictionary:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics initWithJSON:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics isEqual:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics itemsEnumeratedCount]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics jsonData]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics readFrom:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics resultCount]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics setCascadeItemType:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics setCascadeSetCount:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics setDomainId:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics setHasCascadeItemType:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics setHasCascadeSetCount:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics setHasDomainId:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics setHasItemsEnumeratedCount:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics setHasResultCount:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics setItemsEnumeratedCount:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics setResultCount:]
+ -[STSchemaSTHybridLocalSearchCascadeDomainMetrics writeTo:]
+ -[STSchemaSTHybridLocalSearchContext .cxx_destruct]
+ -[STSchemaSTHybridLocalSearchContext canceled]
+ -[STSchemaSTHybridLocalSearchContext deleteCanceled]
+ -[STSchemaSTHybridLocalSearchContext deleteEnded]
+ -[STSchemaSTHybridLocalSearchContext deleteFailed]
+ -[STSchemaSTHybridLocalSearchContext deleteStartedOrChanged]
+ -[STSchemaSTHybridLocalSearchContext dictionaryRepresentation]
+ -[STSchemaSTHybridLocalSearchContext ended]
+ -[STSchemaSTHybridLocalSearchContext failed]
+ -[STSchemaSTHybridLocalSearchContext hasCanceled]
+ -[STSchemaSTHybridLocalSearchContext hasEnded]
+ -[STSchemaSTHybridLocalSearchContext hasFailed]
+ -[STSchemaSTHybridLocalSearchContext hasStartedOrChanged]
+ -[STSchemaSTHybridLocalSearchContext hash]
+ -[STSchemaSTHybridLocalSearchContext initWithDictionary:]
+ -[STSchemaSTHybridLocalSearchContext initWithJSON:]
+ -[STSchemaSTHybridLocalSearchContext isEqual:]
+ -[STSchemaSTHybridLocalSearchContext jsonData]
+ -[STSchemaSTHybridLocalSearchContext readFrom:]
+ -[STSchemaSTHybridLocalSearchContext setCanceled:]
+ -[STSchemaSTHybridLocalSearchContext setEnded:]
+ -[STSchemaSTHybridLocalSearchContext setFailed:]
+ -[STSchemaSTHybridLocalSearchContext setHasCanceled:]
+ -[STSchemaSTHybridLocalSearchContext setHasEnded:]
+ -[STSchemaSTHybridLocalSearchContext setHasFailed:]
+ -[STSchemaSTHybridLocalSearchContext setHasStartedOrChanged:]
+ -[STSchemaSTHybridLocalSearchContext setStartedOrChanged:]
+ -[STSchemaSTHybridLocalSearchContext startedOrChanged]
+ -[STSchemaSTHybridLocalSearchContext whichContextevent]
+ -[STSchemaSTHybridLocalSearchContext writeTo:]
+ -[STSchemaSTHybridLocalSearchEnded .cxx_destruct]
+ -[STSchemaSTHybridLocalSearchEnded addCascadeDomainMetrics:]
+ -[STSchemaSTHybridLocalSearchEnded addResult:]
+ -[STSchemaSTHybridLocalSearchEnded cascadeDomainMetricsAtIndex:]
+ -[STSchemaSTHybridLocalSearchEnded cascadeDomainMetricsCount]
+ -[STSchemaSTHybridLocalSearchEnded cascadeDomainMetrics]
+ -[STSchemaSTHybridLocalSearchEnded clearCascadeDomainMetrics]
+ -[STSchemaSTHybridLocalSearchEnded clearResult]
+ -[STSchemaSTHybridLocalSearchEnded deleteCascadeDomainMetrics]
+ -[STSchemaSTHybridLocalSearchEnded deleteResult]
+ -[STSchemaSTHybridLocalSearchEnded dictionaryRepresentation]
+ -[STSchemaSTHybridLocalSearchEnded hash]
+ -[STSchemaSTHybridLocalSearchEnded initWithDictionary:]
+ -[STSchemaSTHybridLocalSearchEnded initWithJSON:]
+ -[STSchemaSTHybridLocalSearchEnded isEqual:]
+ -[STSchemaSTHybridLocalSearchEnded jsonData]
+ -[STSchemaSTHybridLocalSearchEnded readFrom:]
+ -[STSchemaSTHybridLocalSearchEnded resultAtIndex:]
+ -[STSchemaSTHybridLocalSearchEnded resultCount]
+ -[STSchemaSTHybridLocalSearchEnded results]
+ -[STSchemaSTHybridLocalSearchEnded setCascadeDomainMetrics:]
+ -[STSchemaSTHybridLocalSearchEnded setResults:]
+ -[STSchemaSTHybridLocalSearchEnded writeTo:]
+ -[STSchemaSTHybridLocalSearchFailed .cxx_destruct]
+ -[STSchemaSTHybridLocalSearchFailed addErrors:]
+ -[STSchemaSTHybridLocalSearchFailed clearErrors]
+ -[STSchemaSTHybridLocalSearchFailed deleteErrors]
+ -[STSchemaSTHybridLocalSearchFailed dictionaryRepresentation]
+ -[STSchemaSTHybridLocalSearchFailed errorsAtIndex:]
+ -[STSchemaSTHybridLocalSearchFailed errorsCount]
+ -[STSchemaSTHybridLocalSearchFailed errors]
+ -[STSchemaSTHybridLocalSearchFailed hash]
+ -[STSchemaSTHybridLocalSearchFailed initWithDictionary:]
+ -[STSchemaSTHybridLocalSearchFailed initWithJSON:]
+ -[STSchemaSTHybridLocalSearchFailed isEqual:]
+ -[STSchemaSTHybridLocalSearchFailed jsonData]
+ -[STSchemaSTHybridLocalSearchFailed readFrom:]
+ -[STSchemaSTHybridLocalSearchFailed setErrors:]
+ -[STSchemaSTHybridLocalSearchFailed writeTo:]
+ -[STSchemaSTHybridLocalSearchResult .cxx_destruct]
+ -[STSchemaSTHybridLocalSearchResult bundleId]
+ -[STSchemaSTHybridLocalSearchResult deleteBundleId]
+ -[STSchemaSTHybridLocalSearchResult deleteFuzzyMatchScore]
+ -[STSchemaSTHybridLocalSearchResult deleteMatchedField]
+ -[STSchemaSTHybridLocalSearchResult deleteSource]
+ -[STSchemaSTHybridLocalSearchResult deleteStringMatchStrategy]
+ -[STSchemaSTHybridLocalSearchResult dictionaryRepresentation]
+ -[STSchemaSTHybridLocalSearchResult fuzzyMatchScore]
+ -[STSchemaSTHybridLocalSearchResult hasBundleId]
+ -[STSchemaSTHybridLocalSearchResult hasFuzzyMatchScore]
+ -[STSchemaSTHybridLocalSearchResult hasMatchedField]
+ -[STSchemaSTHybridLocalSearchResult hasSource]
+ -[STSchemaSTHybridLocalSearchResult hasStringMatchStrategy]
+ -[STSchemaSTHybridLocalSearchResult hash]
+ -[STSchemaSTHybridLocalSearchResult initWithDictionary:]
+ -[STSchemaSTHybridLocalSearchResult initWithJSON:]
+ -[STSchemaSTHybridLocalSearchResult isEqual:]
+ -[STSchemaSTHybridLocalSearchResult jsonData]
+ -[STSchemaSTHybridLocalSearchResult matchedField]
+ -[STSchemaSTHybridLocalSearchResult readFrom:]
+ -[STSchemaSTHybridLocalSearchResult setBundleId:]
+ -[STSchemaSTHybridLocalSearchResult setFuzzyMatchScore:]
+ -[STSchemaSTHybridLocalSearchResult setHasBundleId:]
+ -[STSchemaSTHybridLocalSearchResult setHasFuzzyMatchScore:]
+ -[STSchemaSTHybridLocalSearchResult setHasMatchedField:]
+ -[STSchemaSTHybridLocalSearchResult setHasSource:]
+ -[STSchemaSTHybridLocalSearchResult setHasStringMatchStrategy:]
+ -[STSchemaSTHybridLocalSearchResult setMatchedField:]
+ -[STSchemaSTHybridLocalSearchResult setSource:]
+ -[STSchemaSTHybridLocalSearchResult setStringMatchStrategy:]
+ -[STSchemaSTHybridLocalSearchResult source]
+ -[STSchemaSTHybridLocalSearchResult stringMatchStrategy]
+ -[STSchemaSTHybridLocalSearchResult writeTo:]
+ -[STSchemaSTHybridLocalSearchStarted deleteExists]
+ -[STSchemaSTHybridLocalSearchStarted dictionaryRepresentation]
+ -[STSchemaSTHybridLocalSearchStarted exists]
+ -[STSchemaSTHybridLocalSearchStarted hasExists]
+ -[STSchemaSTHybridLocalSearchStarted hash]
+ -[STSchemaSTHybridLocalSearchStarted initWithDictionary:]
+ -[STSchemaSTHybridLocalSearchStarted initWithJSON:]
+ -[STSchemaSTHybridLocalSearchStarted isEqual:]
+ -[STSchemaSTHybridLocalSearchStarted jsonData]
+ -[STSchemaSTHybridLocalSearchStarted readFrom:]
+ -[STSchemaSTHybridLocalSearchStarted setExists:]
+ -[STSchemaSTHybridLocalSearchStarted setHasExists:]
+ -[STSchemaSTHybridLocalSearchStarted writeTo:]
+ -[STSchemaSTMediaSearchCanceled deleteExists]
+ -[STSchemaSTMediaSearchCanceled dictionaryRepresentation]
+ -[STSchemaSTMediaSearchCanceled exists]
+ -[STSchemaSTMediaSearchCanceled hasExists]
+ -[STSchemaSTMediaSearchCanceled hash]
+ -[STSchemaSTMediaSearchCanceled initWithDictionary:]
+ -[STSchemaSTMediaSearchCanceled initWithJSON:]
+ -[STSchemaSTMediaSearchCanceled isEqual:]
+ -[STSchemaSTMediaSearchCanceled jsonData]
+ -[STSchemaSTMediaSearchCanceled readFrom:]
+ -[STSchemaSTMediaSearchCanceled setExists:]
+ -[STSchemaSTMediaSearchCanceled setHasExists:]
+ -[STSchemaSTMediaSearchCanceled writeTo:]
+ -[STSchemaSTMediaSearchContext .cxx_destruct]
+ -[STSchemaSTMediaSearchContext canceled]
+ -[STSchemaSTMediaSearchContext deleteCanceled]
+ -[STSchemaSTMediaSearchContext deleteEnded]
+ -[STSchemaSTMediaSearchContext deleteFailed]
+ -[STSchemaSTMediaSearchContext deleteStartedOrChanged]
+ -[STSchemaSTMediaSearchContext dictionaryRepresentation]
+ -[STSchemaSTMediaSearchContext ended]
+ -[STSchemaSTMediaSearchContext failed]
+ -[STSchemaSTMediaSearchContext hasCanceled]
+ -[STSchemaSTMediaSearchContext hasEnded]
+ -[STSchemaSTMediaSearchContext hasFailed]
+ -[STSchemaSTMediaSearchContext hasStartedOrChanged]
+ -[STSchemaSTMediaSearchContext hash]
+ -[STSchemaSTMediaSearchContext initWithDictionary:]
+ -[STSchemaSTMediaSearchContext initWithJSON:]
+ -[STSchemaSTMediaSearchContext isEqual:]
+ -[STSchemaSTMediaSearchContext jsonData]
+ -[STSchemaSTMediaSearchContext readFrom:]
+ -[STSchemaSTMediaSearchContext setCanceled:]
+ -[STSchemaSTMediaSearchContext setEnded:]
+ -[STSchemaSTMediaSearchContext setFailed:]
+ -[STSchemaSTMediaSearchContext setHasCanceled:]
+ -[STSchemaSTMediaSearchContext setHasEnded:]
+ -[STSchemaSTMediaSearchContext setHasFailed:]
+ -[STSchemaSTMediaSearchContext setHasStartedOrChanged:]
+ -[STSchemaSTMediaSearchContext setStartedOrChanged:]
+ -[STSchemaSTMediaSearchContext startedOrChanged]
+ -[STSchemaSTMediaSearchContext whichContextevent]
+ -[STSchemaSTMediaSearchContext writeTo:]
+ -[STSchemaSTMediaSearchEnded .cxx_destruct]
+ -[STSchemaSTMediaSearchEnded addResult:]
+ -[STSchemaSTMediaSearchEnded clearResult]
+ -[STSchemaSTMediaSearchEnded deleteResult]
+ -[STSchemaSTMediaSearchEnded deleteServerLatency]
+ -[STSchemaSTMediaSearchEnded dictionaryRepresentation]
+ -[STSchemaSTMediaSearchEnded hasServerLatency]
+ -[STSchemaSTMediaSearchEnded hash]
+ -[STSchemaSTMediaSearchEnded initWithDictionary:]
+ -[STSchemaSTMediaSearchEnded initWithJSON:]
+ -[STSchemaSTMediaSearchEnded isEqual:]
+ -[STSchemaSTMediaSearchEnded jsonData]
+ -[STSchemaSTMediaSearchEnded readFrom:]
+ -[STSchemaSTMediaSearchEnded resultAtIndex:]
+ -[STSchemaSTMediaSearchEnded resultCount]
+ -[STSchemaSTMediaSearchEnded results]
+ -[STSchemaSTMediaSearchEnded serverLatency]
+ -[STSchemaSTMediaSearchEnded setHasServerLatency:]
+ -[STSchemaSTMediaSearchEnded setResults:]
+ -[STSchemaSTMediaSearchEnded setServerLatency:]
+ -[STSchemaSTMediaSearchEnded writeTo:]
+ -[STSchemaSTMediaSearchFailed .cxx_destruct]
+ -[STSchemaSTMediaSearchFailed addErrors:]
+ -[STSchemaSTMediaSearchFailed clearErrors]
+ -[STSchemaSTMediaSearchFailed deleteErrors]
+ -[STSchemaSTMediaSearchFailed dictionaryRepresentation]
+ -[STSchemaSTMediaSearchFailed errorsAtIndex:]
+ -[STSchemaSTMediaSearchFailed errorsCount]
+ -[STSchemaSTMediaSearchFailed errors]
+ -[STSchemaSTMediaSearchFailed hash]
+ -[STSchemaSTMediaSearchFailed initWithDictionary:]
+ -[STSchemaSTMediaSearchFailed initWithJSON:]
+ -[STSchemaSTMediaSearchFailed isEqual:]
+ -[STSchemaSTMediaSearchFailed jsonData]
+ -[STSchemaSTMediaSearchFailed readFrom:]
+ -[STSchemaSTMediaSearchFailed setErrors:]
+ -[STSchemaSTMediaSearchFailed writeTo:]
+ -[STSchemaSTMediaSearchLatency averageTimeBetweenContentInMs]
+ -[STSchemaSTMediaSearchLatency contentEventCount]
+ -[STSchemaSTMediaSearchLatency contentStreamingDurationInMs]
+ -[STSchemaSTMediaSearchLatency deleteAverageTimeBetweenContentInMs]
+ -[STSchemaSTMediaSearchLatency deleteContentEventCount]
+ -[STSchemaSTMediaSearchLatency deleteContentStreamingDurationInMs]
+ -[STSchemaSTMediaSearchLatency deleteExecutorDurationInMs]
+ -[STSchemaSTMediaSearchLatency deleteExecutorModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency deleteLongestTimeBetweenContentInMs]
+ -[STSchemaSTMediaSearchLatency deletePlannerDurationInMs]
+ -[STSchemaSTMediaSearchLatency deletePlannerModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency deleteResponseGenerationDurationInMs]
+ -[STSchemaSTMediaSearchLatency deleteResponseGenerationModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency deleteSafetyDurationInMs]
+ -[STSchemaSTMediaSearchLatency deleteSafetyModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency deleteTimeToFirstContentInMs]
+ -[STSchemaSTMediaSearchLatency deleteTimeToResponseFinishInMs]
+ -[STSchemaSTMediaSearchLatency deleteTimeToResponseStartInMs]
+ -[STSchemaSTMediaSearchLatency deleteTotalRequestDurationInMs]
+ -[STSchemaSTMediaSearchLatency dictionaryRepresentation]
+ -[STSchemaSTMediaSearchLatency executorDurationInMs]
+ -[STSchemaSTMediaSearchLatency executorModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency hasAverageTimeBetweenContentInMs]
+ -[STSchemaSTMediaSearchLatency hasContentEventCount]
+ -[STSchemaSTMediaSearchLatency hasContentStreamingDurationInMs]
+ -[STSchemaSTMediaSearchLatency hasExecutorDurationInMs]
+ -[STSchemaSTMediaSearchLatency hasExecutorModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency hasLongestTimeBetweenContentInMs]
+ -[STSchemaSTMediaSearchLatency hasPlannerDurationInMs]
+ -[STSchemaSTMediaSearchLatency hasPlannerModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency hasResponseGenerationDurationInMs]
+ -[STSchemaSTMediaSearchLatency hasResponseGenerationModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency hasSafetyDurationInMs]
+ -[STSchemaSTMediaSearchLatency hasSafetyModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency hasTimeToFirstContentInMs]
+ -[STSchemaSTMediaSearchLatency hasTimeToResponseFinishInMs]
+ -[STSchemaSTMediaSearchLatency hasTimeToResponseStartInMs]
+ -[STSchemaSTMediaSearchLatency hasTotalRequestDurationInMs]
+ -[STSchemaSTMediaSearchLatency hash]
+ -[STSchemaSTMediaSearchLatency initWithDictionary:]
+ -[STSchemaSTMediaSearchLatency initWithJSON:]
+ -[STSchemaSTMediaSearchLatency isEqual:]
+ -[STSchemaSTMediaSearchLatency jsonData]
+ -[STSchemaSTMediaSearchLatency longestTimeBetweenContentInMs]
+ -[STSchemaSTMediaSearchLatency plannerDurationInMs]
+ -[STSchemaSTMediaSearchLatency plannerModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency readFrom:]
+ -[STSchemaSTMediaSearchLatency responseGenerationDurationInMs]
+ -[STSchemaSTMediaSearchLatency responseGenerationModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency safetyDurationInMs]
+ -[STSchemaSTMediaSearchLatency safetyModelDurationInMs]
+ -[STSchemaSTMediaSearchLatency setAverageTimeBetweenContentInMs:]
+ -[STSchemaSTMediaSearchLatency setContentEventCount:]
+ -[STSchemaSTMediaSearchLatency setContentStreamingDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setExecutorDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setExecutorModelDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setHasAverageTimeBetweenContentInMs:]
+ -[STSchemaSTMediaSearchLatency setHasContentEventCount:]
+ -[STSchemaSTMediaSearchLatency setHasContentStreamingDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setHasExecutorDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setHasExecutorModelDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setHasLongestTimeBetweenContentInMs:]
+ -[STSchemaSTMediaSearchLatency setHasPlannerDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setHasPlannerModelDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setHasResponseGenerationDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setHasResponseGenerationModelDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setHasSafetyDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setHasSafetyModelDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setHasTimeToFirstContentInMs:]
+ -[STSchemaSTMediaSearchLatency setHasTimeToResponseFinishInMs:]
+ -[STSchemaSTMediaSearchLatency setHasTimeToResponseStartInMs:]
+ -[STSchemaSTMediaSearchLatency setHasTotalRequestDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setLongestTimeBetweenContentInMs:]
+ -[STSchemaSTMediaSearchLatency setPlannerDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setPlannerModelDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setResponseGenerationDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setResponseGenerationModelDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setSafetyDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setSafetyModelDurationInMs:]
+ -[STSchemaSTMediaSearchLatency setTimeToFirstContentInMs:]
+ -[STSchemaSTMediaSearchLatency setTimeToResponseFinishInMs:]
+ -[STSchemaSTMediaSearchLatency setTimeToResponseStartInMs:]
+ -[STSchemaSTMediaSearchLatency setTotalRequestDurationInMs:]
+ -[STSchemaSTMediaSearchLatency timeToFirstContentInMs]
+ -[STSchemaSTMediaSearchLatency timeToResponseFinishInMs]
+ -[STSchemaSTMediaSearchLatency timeToResponseStartInMs]
+ -[STSchemaSTMediaSearchLatency totalRequestDurationInMs]
+ -[STSchemaSTMediaSearchLatency writeTo:]
+ -[STSchemaSTMediaSearchMergeCanceled deleteExists]
+ -[STSchemaSTMediaSearchMergeCanceled dictionaryRepresentation]
+ -[STSchemaSTMediaSearchMergeCanceled exists]
+ -[STSchemaSTMediaSearchMergeCanceled hasExists]
+ -[STSchemaSTMediaSearchMergeCanceled hash]
+ -[STSchemaSTMediaSearchMergeCanceled initWithDictionary:]
+ -[STSchemaSTMediaSearchMergeCanceled initWithJSON:]
+ -[STSchemaSTMediaSearchMergeCanceled isEqual:]
+ -[STSchemaSTMediaSearchMergeCanceled jsonData]
+ -[STSchemaSTMediaSearchMergeCanceled readFrom:]
+ -[STSchemaSTMediaSearchMergeCanceled setExists:]
+ -[STSchemaSTMediaSearchMergeCanceled setHasExists:]
+ -[STSchemaSTMediaSearchMergeCanceled writeTo:]
+ -[STSchemaSTMediaSearchMergeContext .cxx_destruct]
+ -[STSchemaSTMediaSearchMergeContext canceled]
+ -[STSchemaSTMediaSearchMergeContext deleteCanceled]
+ -[STSchemaSTMediaSearchMergeContext deleteEnded]
+ -[STSchemaSTMediaSearchMergeContext deleteFailed]
+ -[STSchemaSTMediaSearchMergeContext deleteStartedOrChanged]
+ -[STSchemaSTMediaSearchMergeContext dictionaryRepresentation]
+ -[STSchemaSTMediaSearchMergeContext ended]
+ -[STSchemaSTMediaSearchMergeContext failed]
+ -[STSchemaSTMediaSearchMergeContext hasCanceled]
+ -[STSchemaSTMediaSearchMergeContext hasEnded]
+ -[STSchemaSTMediaSearchMergeContext hasFailed]
+ -[STSchemaSTMediaSearchMergeContext hasStartedOrChanged]
+ -[STSchemaSTMediaSearchMergeContext hash]
+ -[STSchemaSTMediaSearchMergeContext initWithDictionary:]
+ -[STSchemaSTMediaSearchMergeContext initWithJSON:]
+ -[STSchemaSTMediaSearchMergeContext isEqual:]
+ -[STSchemaSTMediaSearchMergeContext jsonData]
+ -[STSchemaSTMediaSearchMergeContext readFrom:]
+ -[STSchemaSTMediaSearchMergeContext setCanceled:]
+ -[STSchemaSTMediaSearchMergeContext setEnded:]
+ -[STSchemaSTMediaSearchMergeContext setFailed:]
+ -[STSchemaSTMediaSearchMergeContext setHasCanceled:]
+ -[STSchemaSTMediaSearchMergeContext setHasEnded:]
+ -[STSchemaSTMediaSearchMergeContext setHasFailed:]
+ -[STSchemaSTMediaSearchMergeContext setHasStartedOrChanged:]
+ -[STSchemaSTMediaSearchMergeContext setStartedOrChanged:]
+ -[STSchemaSTMediaSearchMergeContext startedOrChanged]
+ -[STSchemaSTMediaSearchMergeContext whichContextevent]
+ -[STSchemaSTMediaSearchMergeContext writeTo:]
+ -[STSchemaSTMediaSearchMergeEnded .cxx_destruct]
+ -[STSchemaSTMediaSearchMergeEnded addResult:]
+ -[STSchemaSTMediaSearchMergeEnded clearResult]
+ -[STSchemaSTMediaSearchMergeEnded deleteMergeOutcome]
+ -[STSchemaSTMediaSearchMergeEnded deleteMergedItemCount]
+ -[STSchemaSTMediaSearchMergeEnded deletePegasusItemCount]
+ -[STSchemaSTMediaSearchMergeEnded deleteResult]
+ -[STSchemaSTMediaSearchMergeEnded dictionaryRepresentation]
+ -[STSchemaSTMediaSearchMergeEnded hasMergeOutcome]
+ -[STSchemaSTMediaSearchMergeEnded hasMergedItemCount]
+ -[STSchemaSTMediaSearchMergeEnded hasPegasusItemCount]
+ -[STSchemaSTMediaSearchMergeEnded hash]
+ -[STSchemaSTMediaSearchMergeEnded initWithDictionary:]
+ -[STSchemaSTMediaSearchMergeEnded initWithJSON:]
+ -[STSchemaSTMediaSearchMergeEnded isEqual:]
+ -[STSchemaSTMediaSearchMergeEnded jsonData]
+ -[STSchemaSTMediaSearchMergeEnded mergeOutcome]
+ -[STSchemaSTMediaSearchMergeEnded mergedItemCount]
+ -[STSchemaSTMediaSearchMergeEnded pegasusItemCount]
+ -[STSchemaSTMediaSearchMergeEnded readFrom:]
+ -[STSchemaSTMediaSearchMergeEnded resultAtIndex:]
+ -[STSchemaSTMediaSearchMergeEnded resultCount]
+ -[STSchemaSTMediaSearchMergeEnded results]
+ -[STSchemaSTMediaSearchMergeEnded setHasMergeOutcome:]
+ -[STSchemaSTMediaSearchMergeEnded setHasMergedItemCount:]
+ -[STSchemaSTMediaSearchMergeEnded setHasPegasusItemCount:]
+ -[STSchemaSTMediaSearchMergeEnded setMergeOutcome:]
+ -[STSchemaSTMediaSearchMergeEnded setMergedItemCount:]
+ -[STSchemaSTMediaSearchMergeEnded setPegasusItemCount:]
+ -[STSchemaSTMediaSearchMergeEnded setResults:]
+ -[STSchemaSTMediaSearchMergeEnded writeTo:]
+ -[STSchemaSTMediaSearchMergeFailed .cxx_destruct]
+ -[STSchemaSTMediaSearchMergeFailed addErrors:]
+ -[STSchemaSTMediaSearchMergeFailed clearErrors]
+ -[STSchemaSTMediaSearchMergeFailed deleteErrors]
+ -[STSchemaSTMediaSearchMergeFailed dictionaryRepresentation]
+ -[STSchemaSTMediaSearchMergeFailed errorsAtIndex:]
+ -[STSchemaSTMediaSearchMergeFailed errorsCount]
+ -[STSchemaSTMediaSearchMergeFailed errors]
+ -[STSchemaSTMediaSearchMergeFailed hash]
+ -[STSchemaSTMediaSearchMergeFailed initWithDictionary:]
+ -[STSchemaSTMediaSearchMergeFailed initWithJSON:]
+ -[STSchemaSTMediaSearchMergeFailed isEqual:]
+ -[STSchemaSTMediaSearchMergeFailed jsonData]
+ -[STSchemaSTMediaSearchMergeFailed readFrom:]
+ -[STSchemaSTMediaSearchMergeFailed setErrors:]
+ -[STSchemaSTMediaSearchMergeFailed writeTo:]
+ -[STSchemaSTMediaSearchMergeResult deleteMediaRank]
+ -[STSchemaSTMediaSearchMergeResult deleteMergedRank]
+ -[STSchemaSTMediaSearchMergeResult deleteWasAlsoReturnedByPegasus]
+ -[STSchemaSTMediaSearchMergeResult dictionaryRepresentation]
+ -[STSchemaSTMediaSearchMergeResult hasMediaRank]
+ -[STSchemaSTMediaSearchMergeResult hasMergedRank]
+ -[STSchemaSTMediaSearchMergeResult hasWasAlsoReturnedByPegasus]
+ -[STSchemaSTMediaSearchMergeResult hash]
+ -[STSchemaSTMediaSearchMergeResult initWithDictionary:]
+ -[STSchemaSTMediaSearchMergeResult initWithJSON:]
+ -[STSchemaSTMediaSearchMergeResult isEqual:]
+ -[STSchemaSTMediaSearchMergeResult jsonData]
+ -[STSchemaSTMediaSearchMergeResult mediaRank]
+ -[STSchemaSTMediaSearchMergeResult mergedRank]
+ -[STSchemaSTMediaSearchMergeResult readFrom:]
+ -[STSchemaSTMediaSearchMergeResult setHasMediaRank:]
+ -[STSchemaSTMediaSearchMergeResult setHasMergedRank:]
+ -[STSchemaSTMediaSearchMergeResult setHasWasAlsoReturnedByPegasus:]
+ -[STSchemaSTMediaSearchMergeResult setMediaRank:]
+ -[STSchemaSTMediaSearchMergeResult setMergedRank:]
+ -[STSchemaSTMediaSearchMergeResult setWasAlsoReturnedByPegasus:]
+ -[STSchemaSTMediaSearchMergeResult wasAlsoReturnedByPegasus]
+ -[STSchemaSTMediaSearchMergeResult writeTo:]
+ -[STSchemaSTMediaSearchMergeStarted deleteExists]
+ -[STSchemaSTMediaSearchMergeStarted dictionaryRepresentation]
+ -[STSchemaSTMediaSearchMergeStarted exists]
+ -[STSchemaSTMediaSearchMergeStarted hasExists]
+ -[STSchemaSTMediaSearchMergeStarted hash]
+ -[STSchemaSTMediaSearchMergeStarted initWithDictionary:]
+ -[STSchemaSTMediaSearchMergeStarted initWithJSON:]
+ -[STSchemaSTMediaSearchMergeStarted isEqual:]
+ -[STSchemaSTMediaSearchMergeStarted jsonData]
+ -[STSchemaSTMediaSearchMergeStarted readFrom:]
+ -[STSchemaSTMediaSearchMergeStarted setExists:]
+ -[STSchemaSTMediaSearchMergeStarted setHasExists:]
+ -[STSchemaSTMediaSearchMergeStarted writeTo:]
+ -[STSchemaSTMediaSearchResult deleteDomain]
+ -[STSchemaSTMediaSearchResult deleteMediaRank]
+ -[STSchemaSTMediaSearchResult deleteResultType]
+ -[STSchemaSTMediaSearchResult dictionaryRepresentation]
+ -[STSchemaSTMediaSearchResult domain]
+ -[STSchemaSTMediaSearchResult hasDomain]
+ -[STSchemaSTMediaSearchResult hasMediaRank]
+ -[STSchemaSTMediaSearchResult hasResultType]
+ -[STSchemaSTMediaSearchResult hash]
+ -[STSchemaSTMediaSearchResult initWithDictionary:]
+ -[STSchemaSTMediaSearchResult initWithJSON:]
+ -[STSchemaSTMediaSearchResult isEqual:]
+ -[STSchemaSTMediaSearchResult jsonData]
+ -[STSchemaSTMediaSearchResult mediaRank]
+ -[STSchemaSTMediaSearchResult readFrom:]
+ -[STSchemaSTMediaSearchResult resultType]
+ -[STSchemaSTMediaSearchResult setDomain:]
+ -[STSchemaSTMediaSearchResult setHasDomain:]
+ -[STSchemaSTMediaSearchResult setHasMediaRank:]
+ -[STSchemaSTMediaSearchResult setHasResultType:]
+ -[STSchemaSTMediaSearchResult setMediaRank:]
+ -[STSchemaSTMediaSearchResult setResultType:]
+ -[STSchemaSTMediaSearchResult writeTo:]
+ -[STSchemaSTMediaSearchStarted .cxx_destruct]
+ -[STSchemaSTMediaSearchStarted addRequestedDomain:]
+ -[STSchemaSTMediaSearchStarted clearRequestedDomain]
+ -[STSchemaSTMediaSearchStarted deleteIsConversationContinuation]
+ -[STSchemaSTMediaSearchStarted deleteRequestedDomain]
+ -[STSchemaSTMediaSearchStarted dictionaryRepresentation]
+ -[STSchemaSTMediaSearchStarted hasIsConversationContinuation]
+ -[STSchemaSTMediaSearchStarted hash]
+ -[STSchemaSTMediaSearchStarted initWithDictionary:]
+ -[STSchemaSTMediaSearchStarted initWithJSON:]
+ -[STSchemaSTMediaSearchStarted isConversationContinuation]
+ -[STSchemaSTMediaSearchStarted isEqual:]
+ -[STSchemaSTMediaSearchStarted jsonData]
+ -[STSchemaSTMediaSearchStarted readFrom:]
+ -[STSchemaSTMediaSearchStarted requestedDomainAtIndex:]
+ -[STSchemaSTMediaSearchStarted requestedDomainCount]
+ -[STSchemaSTMediaSearchStarted requestedDomains]
+ -[STSchemaSTMediaSearchStarted setHasIsConversationContinuation:]
+ -[STSchemaSTMediaSearchStarted setIsConversationContinuation:]
+ -[STSchemaSTMediaSearchStarted setRequestedDomains:]
+ -[STSchemaSTMediaSearchStarted writeTo:]
+ -[STSchemaSTPegasusCallClientConnectivity .cxx_destruct]
+ -[STSchemaSTPegasusCallClientConnectivity deleteFinalStateOffsetMs]
+ -[STSchemaSTPegasusCallClientConnectivity deleteFinalState]
+ -[STSchemaSTPegasusCallClientConnectivity deleteInitialState]
+ -[STSchemaSTPegasusCallClientConnectivity dictionaryRepresentation]
+ -[STSchemaSTPegasusCallClientConnectivity finalStateOffsetMs]
+ -[STSchemaSTPegasusCallClientConnectivity finalState]
+ -[STSchemaSTPegasusCallClientConnectivity hasFinalStateOffsetMs]
+ -[STSchemaSTPegasusCallClientConnectivity hasFinalState]
+ -[STSchemaSTPegasusCallClientConnectivity hasInitialState]
+ -[STSchemaSTPegasusCallClientConnectivity hash]
+ -[STSchemaSTPegasusCallClientConnectivity initWithDictionary:]
+ -[STSchemaSTPegasusCallClientConnectivity initWithJSON:]
+ -[STSchemaSTPegasusCallClientConnectivity initialState]
+ -[STSchemaSTPegasusCallClientConnectivity isEqual:]
+ -[STSchemaSTPegasusCallClientConnectivity jsonData]
+ -[STSchemaSTPegasusCallClientConnectivity readFrom:]
+ -[STSchemaSTPegasusCallClientConnectivity setFinalState:]
+ -[STSchemaSTPegasusCallClientConnectivity setFinalStateOffsetMs:]
+ -[STSchemaSTPegasusCallClientConnectivity setHasFinalState:]
+ -[STSchemaSTPegasusCallClientConnectivity setHasFinalStateOffsetMs:]
+ -[STSchemaSTPegasusCallClientConnectivity setHasInitialState:]
+ -[STSchemaSTPegasusCallClientConnectivity setInitialState:]
+ -[STSchemaSTPegasusCallClientConnectivity writeTo:]
+ -[STSchemaSTPegasusCallClientContextFetch deleteEndOffsetMs]
+ -[STSchemaSTPegasusCallClientContextFetch deleteEngagementState]
+ -[STSchemaSTPegasusCallClientContextFetch deleteFailureReason]
+ -[STSchemaSTPegasusCallClientContextFetch deleteStartOffsetMs]
+ -[STSchemaSTPegasusCallClientContextFetch dictionaryRepresentation]
+ -[STSchemaSTPegasusCallClientContextFetch endOffsetMs]
+ -[STSchemaSTPegasusCallClientContextFetch engagementState]
+ -[STSchemaSTPegasusCallClientContextFetch failureReason]
+ -[STSchemaSTPegasusCallClientContextFetch hasEndOffsetMs]
+ -[STSchemaSTPegasusCallClientContextFetch hasEngagementState]
+ -[STSchemaSTPegasusCallClientContextFetch hasFailureReason]
+ -[STSchemaSTPegasusCallClientContextFetch hasStartOffsetMs]
+ -[STSchemaSTPegasusCallClientContextFetch hash]
+ -[STSchemaSTPegasusCallClientContextFetch initWithDictionary:]
+ -[STSchemaSTPegasusCallClientContextFetch initWithJSON:]
+ -[STSchemaSTPegasusCallClientContextFetch isEqual:]
+ -[STSchemaSTPegasusCallClientContextFetch jsonData]
+ -[STSchemaSTPegasusCallClientContextFetch readFrom:]
+ -[STSchemaSTPegasusCallClientContextFetch setEndOffsetMs:]
+ -[STSchemaSTPegasusCallClientContextFetch setEngagementState:]
+ -[STSchemaSTPegasusCallClientContextFetch setFailureReason:]
+ -[STSchemaSTPegasusCallClientContextFetch setHasEndOffsetMs:]
+ -[STSchemaSTPegasusCallClientContextFetch setHasEngagementState:]
+ -[STSchemaSTPegasusCallClientContextFetch setHasFailureReason:]
+ -[STSchemaSTPegasusCallClientContextFetch setHasStartOffsetMs:]
+ -[STSchemaSTPegasusCallClientContextFetch setStartOffsetMs:]
+ -[STSchemaSTPegasusCallClientContextFetch startOffsetMs]
+ -[STSchemaSTPegasusCallClientContextFetch writeTo:]
+ -[STSchemaSTPegasusCallClientMetrics .cxx_destruct]
+ -[STSchemaSTPegasusCallClientMetrics contextFetch]
+ -[STSchemaSTPegasusCallClientMetrics deleteContextFetch]
+ -[STSchemaSTPegasusCallClientMetrics deleteNetwork]
+ -[STSchemaSTPegasusCallClientMetrics deletePatFetch]
+ -[STSchemaSTPegasusCallClientMetrics deleteSetup]
+ -[STSchemaSTPegasusCallClientMetrics dictionaryRepresentation]
+ -[STSchemaSTPegasusCallClientMetrics hasContextFetch]
+ -[STSchemaSTPegasusCallClientMetrics hasNetwork]
+ -[STSchemaSTPegasusCallClientMetrics hasPatFetch]
+ -[STSchemaSTPegasusCallClientMetrics hasSetup]
+ -[STSchemaSTPegasusCallClientMetrics hash]
+ -[STSchemaSTPegasusCallClientMetrics initWithDictionary:]
+ -[STSchemaSTPegasusCallClientMetrics initWithJSON:]
+ -[STSchemaSTPegasusCallClientMetrics isEqual:]
+ -[STSchemaSTPegasusCallClientMetrics jsonData]
+ -[STSchemaSTPegasusCallClientMetrics network]
+ -[STSchemaSTPegasusCallClientMetrics patFetch]
+ -[STSchemaSTPegasusCallClientMetrics readFrom:]
+ -[STSchemaSTPegasusCallClientMetrics setContextFetch:]
+ -[STSchemaSTPegasusCallClientMetrics setHasContextFetch:]
+ -[STSchemaSTPegasusCallClientMetrics setHasNetwork:]
+ -[STSchemaSTPegasusCallClientMetrics setHasPatFetch:]
+ -[STSchemaSTPegasusCallClientMetrics setHasSetup:]
+ -[STSchemaSTPegasusCallClientMetrics setNetwork:]
+ -[STSchemaSTPegasusCallClientMetrics setPatFetch:]
+ -[STSchemaSTPegasusCallClientMetrics setSetup:]
+ -[STSchemaSTPegasusCallClientMetrics setup]
+ -[STSchemaSTPegasusCallClientMetrics writeTo:]
+ -[STSchemaSTPegasusCallClientNetwork .cxx_destruct]
+ -[STSchemaSTPegasusCallClientNetwork connectivity]
+ -[STSchemaSTPegasusCallClientNetwork deleteConnectivity]
+ -[STSchemaSTPegasusCallClientNetwork deleteEndOffsetMs]
+ -[STSchemaSTPegasusCallClientNetwork deleteEngagementState]
+ -[STSchemaSTPegasusCallClientNetwork deleteFailureReason]
+ -[STSchemaSTPegasusCallClientNetwork deleteStartOffsetMs]
+ -[STSchemaSTPegasusCallClientNetwork deleteStream]
+ -[STSchemaSTPegasusCallClientNetwork dictionaryRepresentation]
+ -[STSchemaSTPegasusCallClientNetwork endOffsetMs]
+ -[STSchemaSTPegasusCallClientNetwork engagementState]
+ -[STSchemaSTPegasusCallClientNetwork failureReason]
+ -[STSchemaSTPegasusCallClientNetwork hasConnectivity]
+ -[STSchemaSTPegasusCallClientNetwork hasEndOffsetMs]
+ -[STSchemaSTPegasusCallClientNetwork hasEngagementState]
+ -[STSchemaSTPegasusCallClientNetwork hasFailureReason]
+ -[STSchemaSTPegasusCallClientNetwork hasStartOffsetMs]
+ -[STSchemaSTPegasusCallClientNetwork hasStream]
+ -[STSchemaSTPegasusCallClientNetwork hash]
+ -[STSchemaSTPegasusCallClientNetwork initWithDictionary:]
+ -[STSchemaSTPegasusCallClientNetwork initWithJSON:]
+ -[STSchemaSTPegasusCallClientNetwork isEqual:]
+ -[STSchemaSTPegasusCallClientNetwork jsonData]
+ -[STSchemaSTPegasusCallClientNetwork readFrom:]
+ -[STSchemaSTPegasusCallClientNetwork setConnectivity:]
+ -[STSchemaSTPegasusCallClientNetwork setEndOffsetMs:]
+ -[STSchemaSTPegasusCallClientNetwork setEngagementState:]
+ -[STSchemaSTPegasusCallClientNetwork setFailureReason:]
+ -[STSchemaSTPegasusCallClientNetwork setHasConnectivity:]
+ -[STSchemaSTPegasusCallClientNetwork setHasEndOffsetMs:]
+ -[STSchemaSTPegasusCallClientNetwork setHasEngagementState:]
+ -[STSchemaSTPegasusCallClientNetwork setHasFailureReason:]
+ -[STSchemaSTPegasusCallClientNetwork setHasStartOffsetMs:]
+ -[STSchemaSTPegasusCallClientNetwork setHasStream:]
+ -[STSchemaSTPegasusCallClientNetwork setStartOffsetMs:]
+ -[STSchemaSTPegasusCallClientNetwork setStream:]
+ -[STSchemaSTPegasusCallClientNetwork startOffsetMs]
+ -[STSchemaSTPegasusCallClientNetwork stream]
+ -[STSchemaSTPegasusCallClientNetwork writeTo:]
+ -[STSchemaSTPegasusCallClientNetworkState deleteIsConstrained]
+ -[STSchemaSTPegasusCallClientNetworkState deleteIsExpensive]
+ -[STSchemaSTPegasusCallClientNetworkState deleteIsUltraConstrained]
+ -[STSchemaSTPegasusCallClientNetworkState deleteLinkQuality]
+ -[STSchemaSTPegasusCallClientNetworkState deletePrimaryInterfaceType]
+ -[STSchemaSTPegasusCallClientNetworkState deleteStatus]
+ -[STSchemaSTPegasusCallClientNetworkState deleteUnsatisfiedReason]
+ -[STSchemaSTPegasusCallClientNetworkState dictionaryRepresentation]
+ -[STSchemaSTPegasusCallClientNetworkState hasIsConstrained]
+ -[STSchemaSTPegasusCallClientNetworkState hasIsExpensive]
+ -[STSchemaSTPegasusCallClientNetworkState hasIsUltraConstrained]
+ -[STSchemaSTPegasusCallClientNetworkState hasLinkQuality]
+ -[STSchemaSTPegasusCallClientNetworkState hasPrimaryInterfaceType]
+ -[STSchemaSTPegasusCallClientNetworkState hasStatus]
+ -[STSchemaSTPegasusCallClientNetworkState hasUnsatisfiedReason]
+ -[STSchemaSTPegasusCallClientNetworkState hash]
+ -[STSchemaSTPegasusCallClientNetworkState initWithDictionary:]
+ -[STSchemaSTPegasusCallClientNetworkState initWithJSON:]
+ -[STSchemaSTPegasusCallClientNetworkState isConstrained]
+ -[STSchemaSTPegasusCallClientNetworkState isEqual:]
+ -[STSchemaSTPegasusCallClientNetworkState isExpensive]
+ -[STSchemaSTPegasusCallClientNetworkState isUltraConstrained]
+ -[STSchemaSTPegasusCallClientNetworkState jsonData]
+ -[STSchemaSTPegasusCallClientNetworkState linkQuality]
+ -[STSchemaSTPegasusCallClientNetworkState primaryInterfaceType]
+ -[STSchemaSTPegasusCallClientNetworkState readFrom:]
+ -[STSchemaSTPegasusCallClientNetworkState setHasIsConstrained:]
+ -[STSchemaSTPegasusCallClientNetworkState setHasIsExpensive:]
+ -[STSchemaSTPegasusCallClientNetworkState setHasIsUltraConstrained:]
+ -[STSchemaSTPegasusCallClientNetworkState setHasLinkQuality:]
+ -[STSchemaSTPegasusCallClientNetworkState setHasPrimaryInterfaceType:]
+ -[STSchemaSTPegasusCallClientNetworkState setHasStatus:]
+ -[STSchemaSTPegasusCallClientNetworkState setHasUnsatisfiedReason:]
+ -[STSchemaSTPegasusCallClientNetworkState setIsConstrained:]
+ -[STSchemaSTPegasusCallClientNetworkState setIsExpensive:]
+ -[STSchemaSTPegasusCallClientNetworkState setIsUltraConstrained:]
+ -[STSchemaSTPegasusCallClientNetworkState setLinkQuality:]
+ -[STSchemaSTPegasusCallClientNetworkState setPrimaryInterfaceType:]
+ -[STSchemaSTPegasusCallClientNetworkState setStatus:]
+ -[STSchemaSTPegasusCallClientNetworkState setUnsatisfiedReason:]
+ -[STSchemaSTPegasusCallClientNetworkState status]
+ -[STSchemaSTPegasusCallClientNetworkState unsatisfiedReason]
+ -[STSchemaSTPegasusCallClientNetworkState writeTo:]
+ -[STSchemaSTPegasusCallClientNetworkStream chunkCount]
+ -[STSchemaSTPegasusCallClientNetworkStream deleteChunkCount]
+ -[STSchemaSTPegasusCallClientNetworkStream deleteDownloadedKilobytes]
+ -[STSchemaSTPegasusCallClientNetworkStream deleteFirstChunkOffsetMs]
+ -[STSchemaSTPegasusCallClientNetworkStream dictionaryRepresentation]
+ -[STSchemaSTPegasusCallClientNetworkStream downloadedKilobytes]
+ -[STSchemaSTPegasusCallClientNetworkStream firstChunkOffsetMs]
+ -[STSchemaSTPegasusCallClientNetworkStream hasChunkCount]
+ -[STSchemaSTPegasusCallClientNetworkStream hasDownloadedKilobytes]
+ -[STSchemaSTPegasusCallClientNetworkStream hasFirstChunkOffsetMs]
+ -[STSchemaSTPegasusCallClientNetworkStream hash]
+ -[STSchemaSTPegasusCallClientNetworkStream initWithDictionary:]
+ -[STSchemaSTPegasusCallClientNetworkStream initWithJSON:]
+ -[STSchemaSTPegasusCallClientNetworkStream isEqual:]
+ -[STSchemaSTPegasusCallClientNetworkStream jsonData]
+ -[STSchemaSTPegasusCallClientNetworkStream readFrom:]
+ -[STSchemaSTPegasusCallClientNetworkStream setChunkCount:]
+ -[STSchemaSTPegasusCallClientNetworkStream setDownloadedKilobytes:]
+ -[STSchemaSTPegasusCallClientNetworkStream setFirstChunkOffsetMs:]
+ -[STSchemaSTPegasusCallClientNetworkStream setHasChunkCount:]
+ -[STSchemaSTPegasusCallClientNetworkStream setHasDownloadedKilobytes:]
+ -[STSchemaSTPegasusCallClientNetworkStream setHasFirstChunkOffsetMs:]
+ -[STSchemaSTPegasusCallClientNetworkStream writeTo:]
+ -[STSchemaSTPegasusCallClientPatFetch deleteEndOffsetMs]
+ -[STSchemaSTPegasusCallClientPatFetch deleteEngagementState]
+ -[STSchemaSTPegasusCallClientPatFetch deleteFailureReason]
+ -[STSchemaSTPegasusCallClientPatFetch deleteStartOffsetMs]
+ -[STSchemaSTPegasusCallClientPatFetch dictionaryRepresentation]
+ -[STSchemaSTPegasusCallClientPatFetch endOffsetMs]
+ -[STSchemaSTPegasusCallClientPatFetch engagementState]
+ -[STSchemaSTPegasusCallClientPatFetch failureReason]
+ -[STSchemaSTPegasusCallClientPatFetch hasEndOffsetMs]
+ -[STSchemaSTPegasusCallClientPatFetch hasEngagementState]
+ -[STSchemaSTPegasusCallClientPatFetch hasFailureReason]
+ -[STSchemaSTPegasusCallClientPatFetch hasStartOffsetMs]
+ -[STSchemaSTPegasusCallClientPatFetch hash]
+ -[STSchemaSTPegasusCallClientPatFetch initWithDictionary:]
+ -[STSchemaSTPegasusCallClientPatFetch initWithJSON:]
+ -[STSchemaSTPegasusCallClientPatFetch isEqual:]
+ -[STSchemaSTPegasusCallClientPatFetch jsonData]
+ -[STSchemaSTPegasusCallClientPatFetch readFrom:]
+ -[STSchemaSTPegasusCallClientPatFetch setEndOffsetMs:]
+ -[STSchemaSTPegasusCallClientPatFetch setEngagementState:]
+ -[STSchemaSTPegasusCallClientPatFetch setFailureReason:]
+ -[STSchemaSTPegasusCallClientPatFetch setHasEndOffsetMs:]
+ -[STSchemaSTPegasusCallClientPatFetch setHasEngagementState:]
+ -[STSchemaSTPegasusCallClientPatFetch setHasFailureReason:]
+ -[STSchemaSTPegasusCallClientPatFetch setHasStartOffsetMs:]
+ -[STSchemaSTPegasusCallClientPatFetch setStartOffsetMs:]
+ -[STSchemaSTPegasusCallClientPatFetch startOffsetMs]
+ -[STSchemaSTPegasusCallClientPatFetch writeTo:]
+ -[STSchemaSTPegasusCallClientSetup deleteEndOffsetMs]
+ -[STSchemaSTPegasusCallClientSetup deleteEngagementState]
+ -[STSchemaSTPegasusCallClientSetup deleteStartOffsetMs]
+ -[STSchemaSTPegasusCallClientSetup dictionaryRepresentation]
+ -[STSchemaSTPegasusCallClientSetup endOffsetMs]
+ -[STSchemaSTPegasusCallClientSetup engagementState]
+ -[STSchemaSTPegasusCallClientSetup hasEndOffsetMs]
+ -[STSchemaSTPegasusCallClientSetup hasEngagementState]
+ -[STSchemaSTPegasusCallClientSetup hasStartOffsetMs]
+ -[STSchemaSTPegasusCallClientSetup hash]
+ -[STSchemaSTPegasusCallClientSetup initWithDictionary:]
+ -[STSchemaSTPegasusCallClientSetup initWithJSON:]
+ -[STSchemaSTPegasusCallClientSetup isEqual:]
+ -[STSchemaSTPegasusCallClientSetup jsonData]
+ -[STSchemaSTPegasusCallClientSetup readFrom:]
+ -[STSchemaSTPegasusCallClientSetup setEndOffsetMs:]
+ -[STSchemaSTPegasusCallClientSetup setEngagementState:]
+ -[STSchemaSTPegasusCallClientSetup setHasEndOffsetMs:]
+ -[STSchemaSTPegasusCallClientSetup setHasEngagementState:]
+ -[STSchemaSTPegasusCallClientSetup setHasStartOffsetMs:]
+ -[STSchemaSTPegasusCallClientSetup setStartOffsetMs:]
+ -[STSchemaSTPegasusCallClientSetup startOffsetMs]
+ -[STSchemaSTPegasusCallClientSetup writeTo:]
+ -[TCSchemaTCClassifyCanceled deleteExists]
+ -[TCSchemaTCClassifyCanceled dictionaryRepresentation]
+ -[TCSchemaTCClassifyCanceled exists]
+ -[TCSchemaTCClassifyCanceled hasExists]
+ -[TCSchemaTCClassifyCanceled hash]
+ -[TCSchemaTCClassifyCanceled initWithDictionary:]
+ -[TCSchemaTCClassifyCanceled initWithJSON:]
+ -[TCSchemaTCClassifyCanceled isEqual:]
+ -[TCSchemaTCClassifyCanceled jsonData]
+ -[TCSchemaTCClassifyCanceled readFrom:]
+ -[TCSchemaTCClassifyCanceled setExists:]
+ -[TCSchemaTCClassifyCanceled setHasExists:]
+ -[TCSchemaTCClassifyCanceled writeTo:]
+ -[TCSchemaTCClassifyContext .cxx_destruct]
+ -[TCSchemaTCClassifyContext canceled]
+ -[TCSchemaTCClassifyContext deleteCanceled]
+ -[TCSchemaTCClassifyContext deleteEnded]
+ -[TCSchemaTCClassifyContext deleteFailed]
+ -[TCSchemaTCClassifyContext deleteStartedOrChanged]
+ -[TCSchemaTCClassifyContext dictionaryRepresentation]
+ -[TCSchemaTCClassifyContext ended]
+ -[TCSchemaTCClassifyContext failed]
+ -[TCSchemaTCClassifyContext hasCanceled]
+ -[TCSchemaTCClassifyContext hasEnded]
+ -[TCSchemaTCClassifyContext hasFailed]
+ -[TCSchemaTCClassifyContext hasStartedOrChanged]
+ -[TCSchemaTCClassifyContext hash]
+ -[TCSchemaTCClassifyContext initWithDictionary:]
+ -[TCSchemaTCClassifyContext initWithJSON:]
+ -[TCSchemaTCClassifyContext isEqual:]
+ -[TCSchemaTCClassifyContext jsonData]
+ -[TCSchemaTCClassifyContext readFrom:]
+ -[TCSchemaTCClassifyContext setCanceled:]
+ -[TCSchemaTCClassifyContext setEnded:]
+ -[TCSchemaTCClassifyContext setFailed:]
+ -[TCSchemaTCClassifyContext setHasCanceled:]
+ -[TCSchemaTCClassifyContext setHasEnded:]
+ -[TCSchemaTCClassifyContext setHasFailed:]
+ -[TCSchemaTCClassifyContext setHasStartedOrChanged:]
+ -[TCSchemaTCClassifyContext setStartedOrChanged:]
+ -[TCSchemaTCClassifyContext startedOrChanged]
+ -[TCSchemaTCClassifyContext whichContextevent]
+ -[TCSchemaTCClassifyContext writeTo:]
+ -[TCSchemaTCClassifyEnded decision]
+ -[TCSchemaTCClassifyEnded deleteDecision]
+ -[TCSchemaTCClassifyEnded deleteOdmThreshold]
+ -[TCSchemaTCClassifyEnded deletePegasusThreshold]
+ -[TCSchemaTCClassifyEnded deleteScoreOdm]
+ -[TCSchemaTCClassifyEnded deleteScorePcc]
+ -[TCSchemaTCClassifyEnded deleteScorePegasus]
+ -[TCSchemaTCClassifyEnded dictionaryRepresentation]
+ -[TCSchemaTCClassifyEnded hasDecision]
+ -[TCSchemaTCClassifyEnded hasOdmThreshold]
+ -[TCSchemaTCClassifyEnded hasPegasusThreshold]
+ -[TCSchemaTCClassifyEnded hasScoreOdm]
+ -[TCSchemaTCClassifyEnded hasScorePcc]
+ -[TCSchemaTCClassifyEnded hasScorePegasus]
+ -[TCSchemaTCClassifyEnded hash]
+ -[TCSchemaTCClassifyEnded initWithDictionary:]
+ -[TCSchemaTCClassifyEnded initWithJSON:]
+ -[TCSchemaTCClassifyEnded isEqual:]
+ -[TCSchemaTCClassifyEnded jsonData]
+ -[TCSchemaTCClassifyEnded odmThreshold]
+ -[TCSchemaTCClassifyEnded pegasusThreshold]
+ -[TCSchemaTCClassifyEnded readFrom:]
+ -[TCSchemaTCClassifyEnded scoreOdm]
+ -[TCSchemaTCClassifyEnded scorePcc]
+ -[TCSchemaTCClassifyEnded scorePegasus]
+ -[TCSchemaTCClassifyEnded setDecision:]
+ -[TCSchemaTCClassifyEnded setHasDecision:]
+ -[TCSchemaTCClassifyEnded setHasOdmThreshold:]
+ -[TCSchemaTCClassifyEnded setHasPegasusThreshold:]
+ -[TCSchemaTCClassifyEnded setHasScoreOdm:]
+ -[TCSchemaTCClassifyEnded setHasScorePcc:]
+ -[TCSchemaTCClassifyEnded setHasScorePegasus:]
+ -[TCSchemaTCClassifyEnded setOdmThreshold:]
+ -[TCSchemaTCClassifyEnded setPegasusThreshold:]
+ -[TCSchemaTCClassifyEnded setScoreOdm:]
+ -[TCSchemaTCClassifyEnded setScorePcc:]
+ -[TCSchemaTCClassifyEnded setScorePegasus:]
+ -[TCSchemaTCClassifyEnded writeTo:]
+ -[TCSchemaTCClassifyFailed .cxx_destruct]
+ -[TCSchemaTCClassifyFailed addErrors:]
+ -[TCSchemaTCClassifyFailed clearErrors]
+ -[TCSchemaTCClassifyFailed deleteErrors]
+ -[TCSchemaTCClassifyFailed dictionaryRepresentation]
+ -[TCSchemaTCClassifyFailed errorsAtIndex:]
+ -[TCSchemaTCClassifyFailed errorsCount]
+ -[TCSchemaTCClassifyFailed errors]
+ -[TCSchemaTCClassifyFailed hash]
+ -[TCSchemaTCClassifyFailed initWithDictionary:]
+ -[TCSchemaTCClassifyFailed initWithJSON:]
+ -[TCSchemaTCClassifyFailed isEqual:]
+ -[TCSchemaTCClassifyFailed jsonData]
+ -[TCSchemaTCClassifyFailed readFrom:]
+ -[TCSchemaTCClassifyFailed setErrors:]
+ -[TCSchemaTCClassifyFailed writeTo:]
+ -[TCSchemaTCClassifyStarted deleteIsShadowMode]
+ -[TCSchemaTCClassifyStarted dictionaryRepresentation]
+ -[TCSchemaTCClassifyStarted hasIsShadowMode]
+ -[TCSchemaTCClassifyStarted hash]
+ -[TCSchemaTCClassifyStarted initWithDictionary:]
+ -[TCSchemaTCClassifyStarted initWithJSON:]
+ -[TCSchemaTCClassifyStarted isEqual:]
+ -[TCSchemaTCClassifyStarted isShadowMode]
+ -[TCSchemaTCClassifyStarted jsonData]
+ -[TCSchemaTCClassifyStarted readFrom:]
+ -[TCSchemaTCClassifyStarted setHasIsShadowMode:]
+ -[TCSchemaTCClassifyStarted setIsShadowMode:]
+ -[TCSchemaTCClassifyStarted writeTo:]
+ -[TCSchemaTCClientEvent .cxx_destruct]
+ -[TCSchemaTCClientEvent classifyContext]
+ -[TCSchemaTCClientEvent deleteClassifyContext]
+ -[TCSchemaTCClientEvent deleteEventMetadata]
+ -[TCSchemaTCClientEvent deleteLoadContext]
+ -[TCSchemaTCClientEvent deleteUserGroundingContext]
+ -[TCSchemaTCClientEvent dictionaryRepresentation]
+ -[TCSchemaTCClientEvent eventMetadata]
+ -[TCSchemaTCClientEvent hasClassifyContext]
+ -[TCSchemaTCClientEvent hasEventMetadata]
+ -[TCSchemaTCClientEvent hasLoadContext]
+ -[TCSchemaTCClientEvent hasUserGroundingContext]
+ -[TCSchemaTCClientEvent hash]
+ -[TCSchemaTCClientEvent initWithDictionary:]
+ -[TCSchemaTCClientEvent initWithJSON:]
+ -[TCSchemaTCClientEvent isEqual:]
+ -[TCSchemaTCClientEvent jsonData]
+ -[TCSchemaTCClientEvent loadContext]
+ -[TCSchemaTCClientEvent qualifiedMessageName]
+ -[TCSchemaTCClientEvent readFrom:]
+ -[TCSchemaTCClientEvent setClassifyContext:]
+ -[TCSchemaTCClientEvent setEventMetadata:]
+ -[TCSchemaTCClientEvent setHasClassifyContext:]
+ -[TCSchemaTCClientEvent setHasEventMetadata:]
+ -[TCSchemaTCClientEvent setHasLoadContext:]
+ -[TCSchemaTCClientEvent setHasUserGroundingContext:]
+ -[TCSchemaTCClientEvent setLoadContext:]
+ -[TCSchemaTCClientEvent setUserGroundingContext:]
+ -[TCSchemaTCClientEvent userGroundingContext]
+ -[TCSchemaTCClientEvent whichEvent_Type]
+ -[TCSchemaTCClientEvent writeTo:]
+ -[TCSchemaTCClientEvent(InstrumentationAdditions) getAnyEventType]
+ -[TCSchemaTCClientEventMetadata .cxx_destruct]
+ -[TCSchemaTCClientEventMetadata deleteTcId]
+ -[TCSchemaTCClientEventMetadata dictionaryRepresentation]
+ -[TCSchemaTCClientEventMetadata hasTcId]
+ -[TCSchemaTCClientEventMetadata hash]
+ -[TCSchemaTCClientEventMetadata initWithDictionary:]
+ -[TCSchemaTCClientEventMetadata initWithJSON:]
+ -[TCSchemaTCClientEventMetadata isEqual:]
+ -[TCSchemaTCClientEventMetadata jsonData]
+ -[TCSchemaTCClientEventMetadata readFrom:]
+ -[TCSchemaTCClientEventMetadata setHasTcId:]
+ -[TCSchemaTCClientEventMetadata setTcId:]
+ -[TCSchemaTCClientEventMetadata tcId]
+ -[TCSchemaTCClientEventMetadata writeTo:]
+ -[TCSchemaTCLoadCanceled deleteExists]
+ -[TCSchemaTCLoadCanceled dictionaryRepresentation]
+ -[TCSchemaTCLoadCanceled exists]
+ -[TCSchemaTCLoadCanceled hasExists]
+ -[TCSchemaTCLoadCanceled hash]
+ -[TCSchemaTCLoadCanceled initWithDictionary:]
+ -[TCSchemaTCLoadCanceled initWithJSON:]
+ -[TCSchemaTCLoadCanceled isEqual:]
+ -[TCSchemaTCLoadCanceled jsonData]
+ -[TCSchemaTCLoadCanceled readFrom:]
+ -[TCSchemaTCLoadCanceled setExists:]
+ -[TCSchemaTCLoadCanceled setHasExists:]
+ -[TCSchemaTCLoadCanceled writeTo:]
+ -[TCSchemaTCLoadContext .cxx_destruct]
+ -[TCSchemaTCLoadContext canceled]
+ -[TCSchemaTCLoadContext deleteCanceled]
+ -[TCSchemaTCLoadContext deleteEnded]
+ -[TCSchemaTCLoadContext deleteFailed]
+ -[TCSchemaTCLoadContext deleteStartedOrChanged]
+ -[TCSchemaTCLoadContext dictionaryRepresentation]
+ -[TCSchemaTCLoadContext ended]
+ -[TCSchemaTCLoadContext failed]
+ -[TCSchemaTCLoadContext hasCanceled]
+ -[TCSchemaTCLoadContext hasEnded]
+ -[TCSchemaTCLoadContext hasFailed]
+ -[TCSchemaTCLoadContext hasStartedOrChanged]
+ -[TCSchemaTCLoadContext hash]
+ -[TCSchemaTCLoadContext initWithDictionary:]
+ -[TCSchemaTCLoadContext initWithJSON:]
+ -[TCSchemaTCLoadContext isEqual:]
+ -[TCSchemaTCLoadContext jsonData]
+ -[TCSchemaTCLoadContext readFrom:]
+ -[TCSchemaTCLoadContext setCanceled:]
+ -[TCSchemaTCLoadContext setEnded:]
+ -[TCSchemaTCLoadContext setFailed:]
+ -[TCSchemaTCLoadContext setHasCanceled:]
+ -[TCSchemaTCLoadContext setHasEnded:]
+ -[TCSchemaTCLoadContext setHasFailed:]
+ -[TCSchemaTCLoadContext setHasStartedOrChanged:]
+ -[TCSchemaTCLoadContext setStartedOrChanged:]
+ -[TCSchemaTCLoadContext startedOrChanged]
+ -[TCSchemaTCLoadContext whichContextevent]
+ -[TCSchemaTCLoadContext writeTo:]
+ -[TCSchemaTCLoadEnded deleteExists]
+ -[TCSchemaTCLoadEnded dictionaryRepresentation]
+ -[TCSchemaTCLoadEnded exists]
+ -[TCSchemaTCLoadEnded hasExists]
+ -[TCSchemaTCLoadEnded hash]
+ -[TCSchemaTCLoadEnded initWithDictionary:]
+ -[TCSchemaTCLoadEnded initWithJSON:]
+ -[TCSchemaTCLoadEnded isEqual:]
+ -[TCSchemaTCLoadEnded jsonData]
+ -[TCSchemaTCLoadEnded readFrom:]
+ -[TCSchemaTCLoadEnded setExists:]
+ -[TCSchemaTCLoadEnded setHasExists:]
+ -[TCSchemaTCLoadEnded writeTo:]
+ -[TCSchemaTCLoadFailed .cxx_destruct]
+ -[TCSchemaTCLoadFailed addErrors:]
+ -[TCSchemaTCLoadFailed clearErrors]
+ -[TCSchemaTCLoadFailed deleteErrors]
+ -[TCSchemaTCLoadFailed dictionaryRepresentation]
+ -[TCSchemaTCLoadFailed errorsAtIndex:]
+ -[TCSchemaTCLoadFailed errorsCount]
+ -[TCSchemaTCLoadFailed errors]
+ -[TCSchemaTCLoadFailed hash]
+ -[TCSchemaTCLoadFailed initWithDictionary:]
+ -[TCSchemaTCLoadFailed initWithJSON:]
+ -[TCSchemaTCLoadFailed isEqual:]
+ -[TCSchemaTCLoadFailed jsonData]
+ -[TCSchemaTCLoadFailed readFrom:]
+ -[TCSchemaTCLoadFailed setErrors:]
+ -[TCSchemaTCLoadFailed writeTo:]
+ -[TCSchemaTCLoadStarted deleteExists]
+ -[TCSchemaTCLoadStarted dictionaryRepresentation]
+ -[TCSchemaTCLoadStarted exists]
+ -[TCSchemaTCLoadStarted hasExists]
+ -[TCSchemaTCLoadStarted hash]
+ -[TCSchemaTCLoadStarted initWithDictionary:]
+ -[TCSchemaTCLoadStarted initWithJSON:]
+ -[TCSchemaTCLoadStarted isEqual:]
+ -[TCSchemaTCLoadStarted jsonData]
+ -[TCSchemaTCLoadStarted readFrom:]
+ -[TCSchemaTCLoadStarted setExists:]
+ -[TCSchemaTCLoadStarted setHasExists:]
+ -[TCSchemaTCLoadStarted writeTo:]
+ -[TCSchemaTCUserGroundingCanceled deleteExists]
+ -[TCSchemaTCUserGroundingCanceled dictionaryRepresentation]
+ -[TCSchemaTCUserGroundingCanceled exists]
+ -[TCSchemaTCUserGroundingCanceled hasExists]
+ -[TCSchemaTCUserGroundingCanceled hash]
+ -[TCSchemaTCUserGroundingCanceled initWithDictionary:]
+ -[TCSchemaTCUserGroundingCanceled initWithJSON:]
+ -[TCSchemaTCUserGroundingCanceled isEqual:]
+ -[TCSchemaTCUserGroundingCanceled jsonData]
+ -[TCSchemaTCUserGroundingCanceled readFrom:]
+ -[TCSchemaTCUserGroundingCanceled setExists:]
+ -[TCSchemaTCUserGroundingCanceled setHasExists:]
+ -[TCSchemaTCUserGroundingCanceled writeTo:]
+ -[TCSchemaTCUserGroundingContext .cxx_destruct]
+ -[TCSchemaTCUserGroundingContext canceled]
+ -[TCSchemaTCUserGroundingContext deleteCanceled]
+ -[TCSchemaTCUserGroundingContext deleteEnded]
+ -[TCSchemaTCUserGroundingContext deleteFailed]
+ -[TCSchemaTCUserGroundingContext deleteStartedOrChanged]
+ -[TCSchemaTCUserGroundingContext dictionaryRepresentation]
+ -[TCSchemaTCUserGroundingContext ended]
+ -[TCSchemaTCUserGroundingContext failed]
+ -[TCSchemaTCUserGroundingContext hasCanceled]
+ -[TCSchemaTCUserGroundingContext hasEnded]
+ -[TCSchemaTCUserGroundingContext hasFailed]
+ -[TCSchemaTCUserGroundingContext hasStartedOrChanged]
+ -[TCSchemaTCUserGroundingContext hash]
+ -[TCSchemaTCUserGroundingContext initWithDictionary:]
+ -[TCSchemaTCUserGroundingContext initWithJSON:]
+ -[TCSchemaTCUserGroundingContext isEqual:]
+ -[TCSchemaTCUserGroundingContext jsonData]
+ -[TCSchemaTCUserGroundingContext readFrom:]
+ -[TCSchemaTCUserGroundingContext setCanceled:]
+ -[TCSchemaTCUserGroundingContext setEnded:]
+ -[TCSchemaTCUserGroundingContext setFailed:]
+ -[TCSchemaTCUserGroundingContext setHasCanceled:]
+ -[TCSchemaTCUserGroundingContext setHasEnded:]
+ -[TCSchemaTCUserGroundingContext setHasFailed:]
+ -[TCSchemaTCUserGroundingContext setHasStartedOrChanged:]
+ -[TCSchemaTCUserGroundingContext setStartedOrChanged:]
+ -[TCSchemaTCUserGroundingContext startedOrChanged]
+ -[TCSchemaTCUserGroundingContext whichContextevent]
+ -[TCSchemaTCUserGroundingContext writeTo:]
+ -[TCSchemaTCUserGroundingEnded .cxx_destruct]
+ -[TCSchemaTCUserGroundingEnded addUserGroundingNgramScores:]
+ -[TCSchemaTCUserGroundingEnded clearUserGroundingNgramScores]
+ -[TCSchemaTCUserGroundingEnded deleteStrongThreshold]
+ -[TCSchemaTCUserGroundingEnded deleteUserGroundingNgramScores]
+ -[TCSchemaTCUserGroundingEnded deleteUserGroundingSignal]
+ -[TCSchemaTCUserGroundingEnded deleteWeakThreshold]
+ -[TCSchemaTCUserGroundingEnded deleteWithheldReason]
+ -[TCSchemaTCUserGroundingEnded dictionaryRepresentation]
+ -[TCSchemaTCUserGroundingEnded hasStrongThreshold]
+ -[TCSchemaTCUserGroundingEnded hasUserGroundingSignal]
+ -[TCSchemaTCUserGroundingEnded hasWeakThreshold]
+ -[TCSchemaTCUserGroundingEnded hasWithheldReason]
+ -[TCSchemaTCUserGroundingEnded hash]
+ -[TCSchemaTCUserGroundingEnded initWithDictionary:]
+ -[TCSchemaTCUserGroundingEnded initWithJSON:]
+ -[TCSchemaTCUserGroundingEnded isEqual:]
+ -[TCSchemaTCUserGroundingEnded jsonData]
+ -[TCSchemaTCUserGroundingEnded readFrom:]
+ -[TCSchemaTCUserGroundingEnded setHasStrongThreshold:]
+ -[TCSchemaTCUserGroundingEnded setHasUserGroundingSignal:]
+ -[TCSchemaTCUserGroundingEnded setHasWeakThreshold:]
+ -[TCSchemaTCUserGroundingEnded setHasWithheldReason:]
+ -[TCSchemaTCUserGroundingEnded setStrongThreshold:]
+ -[TCSchemaTCUserGroundingEnded setUserGroundingNgramScores:]
+ -[TCSchemaTCUserGroundingEnded setUserGroundingSignal:]
+ -[TCSchemaTCUserGroundingEnded setWeakThreshold:]
+ -[TCSchemaTCUserGroundingEnded setWithheldReason:]
+ -[TCSchemaTCUserGroundingEnded strongThreshold]
+ -[TCSchemaTCUserGroundingEnded userGroundingNgramScoresAtIndex:]
+ -[TCSchemaTCUserGroundingEnded userGroundingNgramScoresCount]
+ -[TCSchemaTCUserGroundingEnded userGroundingNgramScores]
+ -[TCSchemaTCUserGroundingEnded userGroundingSignal]
+ -[TCSchemaTCUserGroundingEnded weakThreshold]
+ -[TCSchemaTCUserGroundingEnded withheldReason]
+ -[TCSchemaTCUserGroundingEnded writeTo:]
+ -[TCSchemaTCUserGroundingFailed .cxx_destruct]
+ -[TCSchemaTCUserGroundingFailed addErrors:]
+ -[TCSchemaTCUserGroundingFailed clearErrors]
+ -[TCSchemaTCUserGroundingFailed deleteErrors]
+ -[TCSchemaTCUserGroundingFailed dictionaryRepresentation]
+ -[TCSchemaTCUserGroundingFailed errorsAtIndex:]
+ -[TCSchemaTCUserGroundingFailed errorsCount]
+ -[TCSchemaTCUserGroundingFailed errors]
+ -[TCSchemaTCUserGroundingFailed hash]
+ -[TCSchemaTCUserGroundingFailed initWithDictionary:]
+ -[TCSchemaTCUserGroundingFailed initWithJSON:]
+ -[TCSchemaTCUserGroundingFailed isEqual:]
+ -[TCSchemaTCUserGroundingFailed jsonData]
+ -[TCSchemaTCUserGroundingFailed readFrom:]
+ -[TCSchemaTCUserGroundingFailed setErrors:]
+ -[TCSchemaTCUserGroundingFailed writeTo:]
+ -[TCSchemaTCUserGroundingScore deleteScore]
+ -[TCSchemaTCUserGroundingScore dictionaryRepresentation]
+ -[TCSchemaTCUserGroundingScore hasScore]
+ -[TCSchemaTCUserGroundingScore hash]
+ -[TCSchemaTCUserGroundingScore initWithDictionary:]
+ -[TCSchemaTCUserGroundingScore initWithJSON:]
+ -[TCSchemaTCUserGroundingScore isEqual:]
+ -[TCSchemaTCUserGroundingScore jsonData]
+ -[TCSchemaTCUserGroundingScore readFrom:]
+ -[TCSchemaTCUserGroundingScore score]
+ -[TCSchemaTCUserGroundingScore setHasScore:]
+ -[TCSchemaTCUserGroundingScore setScore:]
+ -[TCSchemaTCUserGroundingScore writeTo:]
+ -[TCSchemaTCUserGroundingStarted deleteIsEnabled]
+ -[TCSchemaTCUserGroundingStarted dictionaryRepresentation]
+ -[TCSchemaTCUserGroundingStarted hasIsEnabled]
+ -[TCSchemaTCUserGroundingStarted hash]
+ -[TCSchemaTCUserGroundingStarted initWithDictionary:]
+ -[TCSchemaTCUserGroundingStarted initWithJSON:]
+ -[TCSchemaTCUserGroundingStarted isEnabled]
+ -[TCSchemaTCUserGroundingStarted isEqual:]
+ -[TCSchemaTCUserGroundingStarted jsonData]
+ -[TCSchemaTCUserGroundingStarted readFrom:]
+ -[TCSchemaTCUserGroundingStarted setHasIsEnabled:]
+ -[TCSchemaTCUserGroundingStarted setIsEnabled:]
+ -[TCSchemaTCUserGroundingStarted writeTo:]
+ -[TMSTurnSchemaTMSTURNUserTurnEnded deleteTrailingSilenceThresholdType]
+ -[TMSTurnSchemaTMSTURNUserTurnEnded hasTrailingSilenceThresholdType]
+ -[TMSTurnSchemaTMSTURNUserTurnEnded setHasTrailingSilenceThresholdType:]
+ -[TMSTurnSchemaTMSTURNUserTurnEnded setTrailingSilenceThresholdType:]
+ -[TMSTurnSchemaTMSTURNUserTurnEnded trailingSilenceThresholdType]
+ _OBJC_CLASS_$_APCTSchemaAPCTODMDevicePressureGateEvaluated
+ _OBJC_CLASS_$_APCTSchemaAPCTODMDevicePressureSignals
+ _OBJC_CLASS_$_CDASchemaCDADeviceSelectionDecisionMade
+ _OBJC_CLASS_$_CDASchemaCDADeviceSelectionScoreBoosts
+ _OBJC_CLASS_$_CHSchemaCHAgenticGradingInferenceGenerated
+ _OBJC_CLASS_$_CHSchemaCHGraderResult
+ _OBJC_CLASS_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ _OBJC_CLASS_$_CHSchemaCHSpeechCriterionResult
+ _OBJC_CLASS_$_CHSchemaCHSpeechGradingInferenceMetadata
+ _OBJC_CLASS_$_CPRSchemaCPRActiveRuntimeSwitchAttempted
+ _OBJC_CLASS_$_CPRSchemaCPRArchitectureUsed
+ _OBJC_CLASS_$_ExecutorSiriSchemaExecutorAppIntentMetrics
+ _OBJC_CLASS_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled
+ _OBJC_CLASS_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext
+ _OBJC_CLASS_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded
+ _OBJC_CLASS_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed
+ _OBJC_CLASS_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted
+ _OBJC_CLASS_$_IDENTITYSchemaIDENTITYSpeakerIdResultReceived
+ _OBJC_CLASS_$_LRSchemaLRComponentIdentifierRedactionSignal
+ _OBJC_CLASS_$_LRSchemaLRRedactionExclusionSignal
+ _OBJC_CLASS_$_MHSchemaMHMutexRequested
+ _OBJC_CLASS_$_ODDSiriSchemaODDLLMSiriTokenCounts
+ _OBJC_CLASS_$_ORCHSchemaORCHEmergencyModeCause
+ _OBJC_CLASS_$_ORCHSchemaORCHSpeakerIdentificationResultReceived
+ _OBJC_CLASS_$_ORCHSchemaORCHSpeakerIdentificationSettled
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERDirectResponseReference
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingCanceled
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingContext
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingDecision
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingEnded
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingFailed
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingModelLoadContext
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingModelLoadEnded
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingModelLoadFailed
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingModelLoadStarted
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingOfflineContext
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingOfflineEnded
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingOfflineFailed
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingSkipped
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERPCCRoutingStarted
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERUserIdentityChecked
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERUserIdentityConfirmationRequested
+ _OBJC_CLASS_$_PLANNERSchemaPLANNERUserIdentityConfirmationResolved
+ _OBJC_CLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ _OBJC_CLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ _OBJC_CLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ _OBJC_CLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ _OBJC_CLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult
+ _OBJC_CLASS_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ _OBJC_CLASS_$_SASchemaSARemoteSearchCanceled
+ _OBJC_CLASS_$_SASchemaSARemoteSearchContext
+ _OBJC_CLASS_$_SASchemaSARemoteSearchEnded
+ _OBJC_CLASS_$_SASchemaSARemoteSearchFailed
+ _OBJC_CLASS_$_SASchemaSARemoteSearchStarted
+ _OBJC_CLASS_$_SISchemaUEICarPlayBannerPreprocessedTapped
+ _OBJC_CLASS_$_SISchemaUEIDisplayedWeblink
+ _OBJC_CLASS_$_SISchemaUEIResponseAppLaunchCanceled
+ _OBJC_CLASS_$_SISchemaUEIResponseAppLaunchContext
+ _OBJC_CLASS_$_SISchemaUEIResponseAppLaunchEnded
+ _OBJC_CLASS_$_SISchemaUEIResponseAppLaunchFailed
+ _OBJC_CLASS_$_SISchemaUEIResponseAppLaunchStarted
+ _OBJC_CLASS_$_SISchemaUEIResponseScrolled
+ _OBJC_CLASS_$_SISchemaUEIUserFeedbackProvided
+ _OBJC_CLASS_$_SISchemaUEIWeblinkMetadata
+ _OBJC_CLASS_$_SISchemaUEIWeblinksDisplayed
+ _OBJC_CLASS_$_STSchemaSTHomeKitHomeGraphLoadCanceled
+ _OBJC_CLASS_$_STSchemaSTHomeKitHomeGraphLoadContext
+ _OBJC_CLASS_$_STSchemaSTHomeKitHomeGraphLoadEnded
+ _OBJC_CLASS_$_STSchemaSTHomeKitHomeGraphLoadFailed
+ _OBJC_CLASS_$_STSchemaSTHomeKitHomeGraphLoadStarted
+ _OBJC_CLASS_$_STSchemaSTHomeKitSearchCanceled
+ _OBJC_CLASS_$_STSchemaSTHomeKitSearchContext
+ _OBJC_CLASS_$_STSchemaSTHomeKitSearchEnded
+ _OBJC_CLASS_$_STSchemaSTHomeKitSearchFailed
+ _OBJC_CLASS_$_STSchemaSTHomeKitSearchResult
+ _OBJC_CLASS_$_STSchemaSTHomeKitSearchStarted
+ _OBJC_CLASS_$_STSchemaSTHybridLocalSearchCanceled
+ _OBJC_CLASS_$_STSchemaSTHybridLocalSearchCascadeDomainMetrics
+ _OBJC_CLASS_$_STSchemaSTHybridLocalSearchContext
+ _OBJC_CLASS_$_STSchemaSTHybridLocalSearchEnded
+ _OBJC_CLASS_$_STSchemaSTHybridLocalSearchFailed
+ _OBJC_CLASS_$_STSchemaSTHybridLocalSearchResult
+ _OBJC_CLASS_$_STSchemaSTHybridLocalSearchStarted
+ _OBJC_CLASS_$_STSchemaSTMediaSearchCanceled
+ _OBJC_CLASS_$_STSchemaSTMediaSearchContext
+ _OBJC_CLASS_$_STSchemaSTMediaSearchEnded
+ _OBJC_CLASS_$_STSchemaSTMediaSearchFailed
+ _OBJC_CLASS_$_STSchemaSTMediaSearchLatency
+ _OBJC_CLASS_$_STSchemaSTMediaSearchMergeCanceled
+ _OBJC_CLASS_$_STSchemaSTMediaSearchMergeContext
+ _OBJC_CLASS_$_STSchemaSTMediaSearchMergeEnded
+ _OBJC_CLASS_$_STSchemaSTMediaSearchMergeFailed
+ _OBJC_CLASS_$_STSchemaSTMediaSearchMergeResult
+ _OBJC_CLASS_$_STSchemaSTMediaSearchMergeStarted
+ _OBJC_CLASS_$_STSchemaSTMediaSearchResult
+ _OBJC_CLASS_$_STSchemaSTMediaSearchStarted
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientConnectivity
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientContextFetch
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientMetrics
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientNetwork
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientNetworkState
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientNetworkStream
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientPatFetch
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientSetup
+ _OBJC_CLASS_$_TCSchemaTCClassifyCanceled
+ _OBJC_CLASS_$_TCSchemaTCClassifyContext
+ _OBJC_CLASS_$_TCSchemaTCClassifyEnded
+ _OBJC_CLASS_$_TCSchemaTCClassifyFailed
+ _OBJC_CLASS_$_TCSchemaTCClassifyStarted
+ _OBJC_CLASS_$_TCSchemaTCClientEvent
+ _OBJC_CLASS_$_TCSchemaTCClientEventMetadata
+ _OBJC_CLASS_$_TCSchemaTCLoadCanceled
+ _OBJC_CLASS_$_TCSchemaTCLoadContext
+ _OBJC_CLASS_$_TCSchemaTCLoadEnded
+ _OBJC_CLASS_$_TCSchemaTCLoadFailed
+ _OBJC_CLASS_$_TCSchemaTCLoadStarted
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingCanceled
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingContext
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingEnded
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingFailed
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingScore
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingStarted
+ _OBJC_IVAR_$_APCTSchemaAPCTODMDevicePressureGateEvaluated._has
+ _OBJC_IVAR_$_APCTSchemaAPCTODMDevicePressureGateEvaluated._outcome
+ _OBJC_IVAR_$_APCTSchemaAPCTODMDevicePressureGateEvaluated._thermalLevel
+ _OBJC_IVAR_$_APCTSchemaAPCTODMDevicePressureSignals._has
+ _OBJC_IVAR_$_APCTSchemaAPCTODMDevicePressureSignals._thermalLevel
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._audioOrderDeviceCount
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._audioOrderPosition
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._confidence
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._decision
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._decisionLatencyInMs
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._deviceClass
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._deviceGroup
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._error
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._goodness
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._goodnessScoreBoosts
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._has
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._hasError
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._hasGoodnessScoreBoosts
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._outcome
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._productType
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionDecisionMade._rawLoudness
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._alarmOrTimerFiringBoost
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._attentionOverride
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._deviceAdjustmentBoost
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._has
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._inEarOverride
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._liftTimeBoost
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._mediaPlaybackActiveBoost
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._mediaPlaybackRecentPlaybackBoost
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._perceptionBoost
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._perceptionOverride
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._platformBoost
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._raiseToWakeBoost
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._recencyBoost
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._unlockTimeBoost
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._watchGestureBoost
+ _OBJC_IVAR_$_CDASchemaCDADeviceSelectionScoreBoosts._watchLoudnessThresholdOverride
+ _OBJC_IVAR_$_CHSchemaCHAgenticGradingInferenceGenerated._evaluatorMetadata
+ _OBJC_IVAR_$_CHSchemaCHAgenticGradingInferenceGenerated._graderResult
+ _OBJC_IVAR_$_CHSchemaCHAgenticGradingInferenceGenerated._graderType
+ _OBJC_IVAR_$_CHSchemaCHAgenticGradingInferenceGenerated._has
+ _OBJC_IVAR_$_CHSchemaCHAgenticGradingInferenceGenerated._hasEvaluatorMetadata
+ _OBJC_IVAR_$_CHSchemaCHAgenticGradingInferenceGenerated._hasGraderResult
+ _OBJC_IVAR_$_CHSchemaCHGraderResult._hasResponseRelevancyJudgeInferenceMetadata
+ _OBJC_IVAR_$_CHSchemaCHGraderResult._hasSpeechGradingInferenceMetadata
+ _OBJC_IVAR_$_CHSchemaCHGraderResult._responseRelevancyJudgeInferenceMetadata
+ _OBJC_IVAR_$_CHSchemaCHGraderResult._speechGradingInferenceMetadata
+ _OBJC_IVAR_$_CHSchemaCHGraderResult._whichGraderresult
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._essentialConstraints
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._grade
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._has
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._outcomeCoverage
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._qualifyingContent
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._supportedTask
+ _OBJC_IVAR_$_CHSchemaCHSpeechCriterionResult._categoryScore
+ _OBJC_IVAR_$_CHSchemaCHSpeechCriterionResult._criterionId
+ _OBJC_IVAR_$_CHSchemaCHSpeechCriterionResult._evidence
+ _OBJC_IVAR_$_CHSchemaCHSpeechCriterionResult._has
+ _OBJC_IVAR_$_CHSchemaCHSpeechCriterionResult._verdict
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._alternativesPresent
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._applicableWeightMilliunits
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._asrRisk
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._backingSource
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._confMarginBucket
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._criterionResults
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._errorClass
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._gated
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._has
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._hasProvider
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._hasRubricVersion
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._hasRunId
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._judged
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._latencyBucket
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._mode
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._nBestPhrases
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._notJudgedReason
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._numInteractionsConsidered
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._numInteractionsGraded
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._onscreenOrLiveContextPresent
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._onscreenOrLiveContextUsed
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._parseOutcome
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._phrasesWithChoice
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._plannerResolution
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._provider
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._queryRewritten
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._regrade
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._retries
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._rubricVersion
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._runId
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._runSampleProbability
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._sampleAgreement
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._samples
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._score
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._selectedHypothesisIndex
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._selectionOutcome
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._thin
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._topHypothesisConfBucket
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._totalWeightMilliunits
+ _OBJC_IVAR_$_CPRSchemaCPRActiveRuntimeSwitchAttempted._has
+ _OBJC_IVAR_$_CPRSchemaCPRActiveRuntimeSwitchAttempted._hasReason
+ _OBJC_IVAR_$_CPRSchemaCPRActiveRuntimeSwitchAttempted._outcome
+ _OBJC_IVAR_$_CPRSchemaCPRActiveRuntimeSwitchAttempted._reason
+ _OBJC_IVAR_$_CPRSchemaCPRArchitectureUsed._activeRuntimeAtRequestStart
+ _OBJC_IVAR_$_CPRSchemaCPRArchitectureUsed._hasActiveRuntimeAtRequestStart
+ _OBJC_IVAR_$_CPRSchemaCPRArchitectureUsed._hasRootIfSessionId
+ _OBJC_IVAR_$_CPRSchemaCPRArchitectureUsed._rootIfSessionId
+ _OBJC_IVAR_$_CPRSchemaCPRClientEvent._activeRuntimeSwitchAttempted
+ _OBJC_IVAR_$_CPRSchemaCPRClientEvent._architectureUsed
+ _OBJC_IVAR_$_CPRSchemaCPRClientEvent._hasActiveRuntimeSwitchAttempted
+ _OBJC_IVAR_$_CPRSchemaCPRClientEvent._hasArchitectureUsed
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled._exists
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled._has
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext._appIntentSessionId
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext._canceled
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext._ended
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext._failed
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext._has
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext._hasCanceled
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext._hasEnded
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext._hasFailed
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext._hasStartedOrChanged
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext._startedOrChanged
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext._whichContextevent
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded._classifierOutcome
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded._has
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded._inputCharCount
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed._errors
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted._exists
+ _OBJC_IVAR_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted._has
+ _OBJC_IVAR_$_IDENTITYSchemaIDENTITYSpeakerIdResultReceived._has
+ _OBJC_IVAR_$_IDENTITYSchemaIDENTITYSpeakerIdResultReceived._hasVoiceTrigger
+ _OBJC_IVAR_$_IDENTITYSchemaIDENTITYSpeakerIdResultReceived._milestone
+ _OBJC_IVAR_$_IDENTITYSchemaIDENTITYSpeakerIdResultReceived._perceptionClassification
+ _OBJC_IVAR_$_LRSchemaLRRedactionExclusionSignal._excludedScope
+ _OBJC_IVAR_$_LRSchemaLRRedactionExclusionSignal._has
+ _OBJC_IVAR_$_LRSchemaLRRedactionExclusionSignal._hasExcludedScope
+ _OBJC_IVAR_$_LRSchemaLRRedactionExclusionSignal._reason
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._currentOwner
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._has
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._holdTimeOfASRResourceInMs
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._holdTimeOfAudioResourceInMs
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._holdTimeOfUnspecifiedResourceInMs
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._requestedResourceType
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._requester
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._successfullyAcquired
+ _OBJC_IVAR_$_ODDSiriSchemaODDAssistantSiriExtensionsDigest._turnIds
+ _OBJC_IVAR_$_ODDSiriSchemaODDAssistantSiriExtensionsDimensions._eventStreamResultType
+ _OBJC_IVAR_$_ODDSiriSchemaODDAssistantSiriExtensionsDimensions._hasProvider
+ _OBJC_IVAR_$_ODDSiriSchemaODDAssistantSiriExtensionsDimensions._promptType
+ _OBJC_IVAR_$_ODDSiriSchemaODDAssistantSiriExtensionsDimensions._provider
+ _OBJC_IVAR_$_ODDSiriSchemaODDLLMSiriTokenCounts._has
+ _OBJC_IVAR_$_ODDSiriSchemaODDLLMSiriTokenCounts._inputTokenBucketOdm
+ _OBJC_IVAR_$_ODDSiriSchemaODDLLMSiriTokenCounts._inputTokenBucketPcc
+ _OBJC_IVAR_$_ODDSiriSchemaODDLLMSiriTokenCounts._outputTokenBucketOdm
+ _OBJC_IVAR_$_ODDSiriSchemaODDLLMSiriTokenCounts._outputTokenBucketPcc
+ _OBJC_IVAR_$_ODDSiriSchemaODDLLMSiriTokenCounts._tokenBucketScheme
+ _OBJC_IVAR_$_ODDSiriSchemaODDLLMSiriTokenCounts._totalTokenBucketOdm
+ _OBJC_IVAR_$_ODDSiriSchemaODDLLMSiriTokenCounts._totalTokenBucketPcc
+ _OBJC_IVAR_$_ORCHSchemaORCHEmergencyModeCause._desiredOrchestrationMode
+ _OBJC_IVAR_$_ORCHSchemaORCHEmergencyModeCause._has
+ _OBJC_IVAR_$_ORCHSchemaORCHEmergencyModeCause._missingAssets
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._dropReason
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._elapsedSinceActivationInMs
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._elapsedToForwardCompletedInMs
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._failureReason
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._has
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._identityAggressors
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._isEligibleForHighConfidenceUserSession
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._isFinal
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._isGuest
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._isRecentlySeen
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._isScoreOverridden
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._phase
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._resultOrdinal
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._timeSinceLastSeenInSeconds
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._userIdentityClassification
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._wasForwarded
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._wasIdentityTransition
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationSettled._has
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationSettled._numEnrolledMembers
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationSettled._numIdentityTransitions
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationSettled._numResultsReceived
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationSettled._stateAtSettlement
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERDirectResponseReference._entity
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERDirectResponseReference._has
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERDirectResponseReference._hasEntity
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERDirectResponseReference._referenceKind
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingCanceled._exists
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingCanceled._has
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingContext._canceled
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingContext._ended
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingContext._failed
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingContext._hasCanceled
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingContext._hasEnded
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingContext._hasFailed
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingContext._hasStartedOrChanged
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingContext._startedOrChanged
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingContext._whichContextevent
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingDecision._has
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingDecision._scoreLarge
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingDecision._scoreMedium
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingDecision._scoreSmall
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingDecision._thresholdLarge
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingDecision._thresholdMedium
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingDecision._thresholdSmall
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingDecision._tier
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingEnded._has
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingEnded._hasInputEffortDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingEnded._hasOutputEffortDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingEnded._hasQualityDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingEnded._inputEffortDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingEnded._isWaitBudgetExceeded
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingEnded._outputEffortDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingEnded._qualityDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingFailed._errors
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadContext._ended
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadContext._failed
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadContext._hasEnded
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadContext._hasFailed
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadContext._hasStartedOrChanged
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadContext._startedOrChanged
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadContext._whichContextevent
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadEnded._hasModelVersion
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadEnded._modelVersion
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadFailed._errors
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadStarted._has
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingModelLoadStarted._producer
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineContext._ended
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineContext._failed
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineContext._hasEnded
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineContext._hasFailed
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineContext._hasStartedOrChanged
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineContext._startedOrChanged
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineContext._whichContextevent
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineEnded._hasInputEffortDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineEnded._hasOutputEffortDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineEnded._hasQualityDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineEnded._inputEffortDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineEnded._outputEffortDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineEnded._qualityDecision
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineFailed._errors
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted._hasModelVersion
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted._hasOriginalIfRequestId
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted._hasOriginalIfSessionId
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted._hasOriginalRequestId
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted._modelVersion
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted._originalIfRequestId
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted._originalIfSessionId
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted._originalRequestId
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingSkipped._has
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingSkipped._isShadowMode
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingSkipped._skipReason
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingStarted._has
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingStarted._hasModelVersion
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingStarted._isShadowMode
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPCCRoutingStarted._modelVersion
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityChecked._gate
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityChecked._has
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityChecked._isRecentlySeen
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityChecked._outcome
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityChecked._userClassification
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityConfirmationRequested._has
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityConfirmationRequested._promptOrdinal
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityConfirmationRequested._userClassification
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityConfirmationResolved._error
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityConfirmationResolved._has
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityConfirmationResolved._hasError
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityConfirmationResolved._outcome
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERUserIdentityConfirmationResolved._promptOrdinal
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo._drops
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop._droppedCount
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop._has
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop._reason
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool._descriptionCharLength
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool._has
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool._nameCharLength
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool._parameterCount
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill._bodyCharLength
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill._descriptionCharLength
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill._has
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill._nameCharLength
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSEntityRef._has
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSEntityRef._provenance
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSEntityRef._renderedCharLength
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSEntityRef._schemaKind
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded._errorResults
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded._generalResults
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded._hasErrorResults
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded._hasGeneralResults
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded._hasSuccessResults
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded._successResults
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionEnded._whichPlannertoolsresult
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult._errorCode
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult._errorKind
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult._errors
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult._has
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult._hasErrorCode
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted._appIntegrationGates
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted._appIntegrationSchemaSource
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted._generableEntityArgumentCount
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted._inputEntities
+ _OBJC_IVAR_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated._has
+ _OBJC_IVAR_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated._hasSamRequestId
+ _OBJC_IVAR_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated._samRequestId
+ _OBJC_IVAR_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated._searchTaggingResult
+ _OBJC_IVAR_$_SASchemaSARemoteSearchCanceled._exists
+ _OBJC_IVAR_$_SASchemaSARemoteSearchCanceled._has
+ _OBJC_IVAR_$_SASchemaSARemoteSearchContext._canceled
+ _OBJC_IVAR_$_SASchemaSARemoteSearchContext._ended
+ _OBJC_IVAR_$_SASchemaSARemoteSearchContext._failed
+ _OBJC_IVAR_$_SASchemaSARemoteSearchContext._hasCanceled
+ _OBJC_IVAR_$_SASchemaSARemoteSearchContext._hasEnded
+ _OBJC_IVAR_$_SASchemaSARemoteSearchContext._hasFailed
+ _OBJC_IVAR_$_SASchemaSARemoteSearchContext._hasStartedOrChanged
+ _OBJC_IVAR_$_SASchemaSARemoteSearchContext._startedOrChanged
+ _OBJC_IVAR_$_SASchemaSARemoteSearchContext._whichContextevent
+ _OBJC_IVAR_$_SASchemaSARemoteSearchEnded._exists
+ _OBJC_IVAR_$_SASchemaSARemoteSearchEnded._has
+ _OBJC_IVAR_$_SASchemaSARemoteSearchFailed._error
+ _OBJC_IVAR_$_SASchemaSARemoteSearchFailed._hasError
+ _OBJC_IVAR_$_SASchemaSARemoteSearchStarted._exists
+ _OBJC_IVAR_$_SASchemaSARemoteSearchStarted._has
+ _OBJC_IVAR_$_SISchemaUEICarPlayBannerPreprocessedTapped._exists
+ _OBJC_IVAR_$_SISchemaUEICarPlayBannerPreprocessedTapped._has
+ _OBJC_IVAR_$_SISchemaUEIDisplayedWeblink._has
+ _OBJC_IVAR_$_SISchemaUEIDisplayedWeblink._hasTopic
+ _OBJC_IVAR_$_SISchemaUEIDisplayedWeblink._hasUrl
+ _OBJC_IVAR_$_SISchemaUEIDisplayedWeblink._position
+ _OBJC_IVAR_$_SISchemaUEIDisplayedWeblink._topic
+ _OBJC_IVAR_$_SISchemaUEIDisplayedWeblink._url
+ _OBJC_IVAR_$_SISchemaUEILinkTapped._hasUrl
+ _OBJC_IVAR_$_SISchemaUEILinkTapped._hasWeblinkMetadata
+ _OBJC_IVAR_$_SISchemaUEILinkTapped._url
+ _OBJC_IVAR_$_SISchemaUEILinkTapped._weblinkMetadata
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchCanceled._exists
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchCanceled._has
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchContext._canceled
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchContext._ended
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchContext._failed
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchContext._hasCanceled
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchContext._hasEnded
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchContext._hasFailed
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchContext._hasStartedOrChanged
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchContext._startedOrChanged
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchContext._whichContextevent
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchEnded._executorAppIntentMetrics
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchEnded._hasExecutorAppIntentMetrics
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchFailed._errors
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchStarted._exists
+ _OBJC_IVAR_$_SISchemaUEIResponseAppLaunchStarted._has
+ _OBJC_IVAR_$_SISchemaUEIResponseScrolled._has
+ _OBJC_IVAR_$_SISchemaUEIResponseScrolled._reachedLastLine
+ _OBJC_IVAR_$_SISchemaUEIUserFeedbackProvided._feedbackType
+ _OBJC_IVAR_$_SISchemaUEIUserFeedbackProvided._has
+ _OBJC_IVAR_$_SISchemaUEIWeblinkMetadata._has
+ _OBJC_IVAR_$_SISchemaUEIWeblinkMetadata._openSource
+ _OBJC_IVAR_$_SISchemaUEIWeblinkMetadata._position
+ _OBJC_IVAR_$_SISchemaUEIWeblinksDisplayed._has
+ _OBJC_IVAR_$_SISchemaUEIWeblinksDisplayed._isSearchAllOffered
+ _OBJC_IVAR_$_SISchemaUEIWeblinksDisplayed._weblinkCategory
+ _OBJC_IVAR_$_SISchemaUEIWeblinksDisplayed._weblinks
+ _OBJC_IVAR_$_STSchemaSTGlobalBatchSearchRequestEnded._hasPegasusCallClientMetrics
+ _OBJC_IVAR_$_STSchemaSTGlobalBatchSearchRequestEnded._pegasusCallClientMetrics
+ _OBJC_IVAR_$_STSchemaSTGlobalBatchSearchRequestFailed._hasPegasusCallClientMetrics
+ _OBJC_IVAR_$_STSchemaSTGlobalBatchSearchRequestFailed._pegasusCallClientMetrics
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadCanceled._exists
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadCanceled._has
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadContext._canceled
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadContext._ended
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadContext._failed
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadContext._hasCanceled
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadContext._hasEnded
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadContext._hasFailed
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadContext._hasStartedOrChanged
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadContext._startedOrChanged
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadContext._whichContextevent
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadEnded._has
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadEnded._homeGraphSizeBucket
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadFailed._errors
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadStarted._has
+ _OBJC_IVAR_$_STSchemaSTHomeKitHomeGraphLoadStarted._loadReason
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchCanceled._exists
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchCanceled._has
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchContext._canceled
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchContext._ended
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchContext._failed
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchContext._hasCanceled
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchContext._hasEnded
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchContext._hasFailed
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchContext._hasStartedOrChanged
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchContext._startedOrChanged
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchContext._whichContextevent
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchEnded._emptyResultReason
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchEnded._has
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchEnded._homeGraphSizeBucket
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchEnded._results
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchFailed._errors
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchResult._entityType
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchResult._has
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchStarted._has
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchStarted._homeClauseCount
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchStarted._isHomeGraphCached
+ _OBJC_IVAR_$_STSchemaSTHomeKitSearchStarted._requestTypes
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchCanceled._exists
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchCanceled._has
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchCascadeDomainMetrics._cascadeItemType
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchCascadeDomainMetrics._cascadeSetCount
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchCascadeDomainMetrics._domainId
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchCascadeDomainMetrics._has
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchCascadeDomainMetrics._hasDomainId
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchCascadeDomainMetrics._itemsEnumeratedCount
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchCascadeDomainMetrics._resultCount
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchContext._canceled
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchContext._ended
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchContext._failed
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchContext._hasCanceled
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchContext._hasEnded
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchContext._hasFailed
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchContext._hasStartedOrChanged
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchContext._startedOrChanged
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchContext._whichContextevent
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchEnded._cascadeDomainMetrics
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchEnded._results
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchFailed._errors
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchResult._bundleId
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchResult._fuzzyMatchScore
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchResult._has
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchResult._hasBundleId
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchResult._matchedField
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchResult._source
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchResult._stringMatchStrategy
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchStarted._exists
+ _OBJC_IVAR_$_STSchemaSTHybridLocalSearchStarted._has
+ _OBJC_IVAR_$_STSchemaSTMediaSearchCanceled._exists
+ _OBJC_IVAR_$_STSchemaSTMediaSearchCanceled._has
+ _OBJC_IVAR_$_STSchemaSTMediaSearchContext._canceled
+ _OBJC_IVAR_$_STSchemaSTMediaSearchContext._ended
+ _OBJC_IVAR_$_STSchemaSTMediaSearchContext._failed
+ _OBJC_IVAR_$_STSchemaSTMediaSearchContext._hasCanceled
+ _OBJC_IVAR_$_STSchemaSTMediaSearchContext._hasEnded
+ _OBJC_IVAR_$_STSchemaSTMediaSearchContext._hasFailed
+ _OBJC_IVAR_$_STSchemaSTMediaSearchContext._hasStartedOrChanged
+ _OBJC_IVAR_$_STSchemaSTMediaSearchContext._startedOrChanged
+ _OBJC_IVAR_$_STSchemaSTMediaSearchContext._whichContextevent
+ _OBJC_IVAR_$_STSchemaSTMediaSearchEnded._hasServerLatency
+ _OBJC_IVAR_$_STSchemaSTMediaSearchEnded._results
+ _OBJC_IVAR_$_STSchemaSTMediaSearchEnded._serverLatency
+ _OBJC_IVAR_$_STSchemaSTMediaSearchFailed._errors
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._averageTimeBetweenContentInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._contentEventCount
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._contentStreamingDurationInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._executorDurationInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._executorModelDurationInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._has
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._longestTimeBetweenContentInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._plannerDurationInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._plannerModelDurationInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._responseGenerationDurationInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._responseGenerationModelDurationInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._safetyDurationInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._safetyModelDurationInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._timeToFirstContentInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._timeToResponseFinishInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._timeToResponseStartInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchLatency._totalRequestDurationInMs
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeCanceled._exists
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeCanceled._has
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeContext._canceled
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeContext._ended
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeContext._failed
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeContext._hasCanceled
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeContext._hasEnded
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeContext._hasFailed
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeContext._hasStartedOrChanged
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeContext._startedOrChanged
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeContext._whichContextevent
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeEnded._has
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeEnded._mergeOutcome
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeEnded._mergedItemCount
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeEnded._pegasusItemCount
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeEnded._results
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeFailed._errors
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeResult._has
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeResult._mediaRank
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeResult._mergedRank
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeResult._wasAlsoReturnedByPegasus
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeStarted._exists
+ _OBJC_IVAR_$_STSchemaSTMediaSearchMergeStarted._has
+ _OBJC_IVAR_$_STSchemaSTMediaSearchResult._domain
+ _OBJC_IVAR_$_STSchemaSTMediaSearchResult._has
+ _OBJC_IVAR_$_STSchemaSTMediaSearchResult._mediaRank
+ _OBJC_IVAR_$_STSchemaSTMediaSearchResult._resultType
+ _OBJC_IVAR_$_STSchemaSTMediaSearchStarted._has
+ _OBJC_IVAR_$_STSchemaSTMediaSearchStarted._isConversationContinuation
+ _OBJC_IVAR_$_STSchemaSTMediaSearchStarted._requestedDomains
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientConnectivity._finalState
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientConnectivity._finalStateOffsetMs
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientConnectivity._has
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientConnectivity._hasFinalState
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientConnectivity._hasInitialState
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientConnectivity._initialState
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientContextFetch._endOffsetMs
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientContextFetch._engagementState
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientContextFetch._failureReason
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientContextFetch._has
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientContextFetch._startOffsetMs
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientMetrics._contextFetch
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientMetrics._hasContextFetch
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientMetrics._hasNetwork
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientMetrics._hasPatFetch
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientMetrics._hasSetup
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientMetrics._network
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientMetrics._patFetch
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientMetrics._setup
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetwork._connectivity
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetwork._endOffsetMs
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetwork._engagementState
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetwork._failureReason
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetwork._has
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetwork._hasConnectivity
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetwork._hasStream
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetwork._startOffsetMs
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetwork._stream
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkState._has
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkState._isConstrained
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkState._isExpensive
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkState._isUltraConstrained
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkState._linkQuality
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkState._primaryInterfaceType
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkState._status
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkState._unsatisfiedReason
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkStream._chunkCount
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkStream._downloadedKilobytes
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkStream._firstChunkOffsetMs
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientNetworkStream._has
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientPatFetch._endOffsetMs
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientPatFetch._engagementState
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientPatFetch._failureReason
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientPatFetch._has
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientPatFetch._startOffsetMs
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientSetup._endOffsetMs
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientSetup._engagementState
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientSetup._has
+ _OBJC_IVAR_$_STSchemaSTPegasusCallClientSetup._startOffsetMs
+ _OBJC_IVAR_$_TCSchemaTCClassifyCanceled._exists
+ _OBJC_IVAR_$_TCSchemaTCClassifyCanceled._has
+ _OBJC_IVAR_$_TCSchemaTCClassifyContext._canceled
+ _OBJC_IVAR_$_TCSchemaTCClassifyContext._ended
+ _OBJC_IVAR_$_TCSchemaTCClassifyContext._failed
+ _OBJC_IVAR_$_TCSchemaTCClassifyContext._hasCanceled
+ _OBJC_IVAR_$_TCSchemaTCClassifyContext._hasEnded
+ _OBJC_IVAR_$_TCSchemaTCClassifyContext._hasFailed
+ _OBJC_IVAR_$_TCSchemaTCClassifyContext._hasStartedOrChanged
+ _OBJC_IVAR_$_TCSchemaTCClassifyContext._startedOrChanged
+ _OBJC_IVAR_$_TCSchemaTCClassifyContext._whichContextevent
+ _OBJC_IVAR_$_TCSchemaTCClassifyEnded._decision
+ _OBJC_IVAR_$_TCSchemaTCClassifyEnded._has
+ _OBJC_IVAR_$_TCSchemaTCClassifyEnded._odmThreshold
+ _OBJC_IVAR_$_TCSchemaTCClassifyEnded._pegasusThreshold
+ _OBJC_IVAR_$_TCSchemaTCClassifyEnded._scoreOdm
+ _OBJC_IVAR_$_TCSchemaTCClassifyEnded._scorePcc
+ _OBJC_IVAR_$_TCSchemaTCClassifyEnded._scorePegasus
+ _OBJC_IVAR_$_TCSchemaTCClassifyFailed._errors
+ _OBJC_IVAR_$_TCSchemaTCClassifyStarted._has
+ _OBJC_IVAR_$_TCSchemaTCClassifyStarted._isShadowMode
+ _OBJC_IVAR_$_TCSchemaTCClientEvent._classifyContext
+ _OBJC_IVAR_$_TCSchemaTCClientEvent._eventMetadata
+ _OBJC_IVAR_$_TCSchemaTCClientEvent._hasClassifyContext
+ _OBJC_IVAR_$_TCSchemaTCClientEvent._hasEventMetadata
+ _OBJC_IVAR_$_TCSchemaTCClientEvent._hasLoadContext
+ _OBJC_IVAR_$_TCSchemaTCClientEvent._hasUserGroundingContext
+ _OBJC_IVAR_$_TCSchemaTCClientEvent._loadContext
+ _OBJC_IVAR_$_TCSchemaTCClientEvent._userGroundingContext
+ _OBJC_IVAR_$_TCSchemaTCClientEvent._whichEvent_Type
+ _OBJC_IVAR_$_TCSchemaTCClientEventMetadata._hasTcId
+ _OBJC_IVAR_$_TCSchemaTCClientEventMetadata._tcId
+ _OBJC_IVAR_$_TCSchemaTCLoadCanceled._exists
+ _OBJC_IVAR_$_TCSchemaTCLoadCanceled._has
+ _OBJC_IVAR_$_TCSchemaTCLoadContext._canceled
+ _OBJC_IVAR_$_TCSchemaTCLoadContext._ended
+ _OBJC_IVAR_$_TCSchemaTCLoadContext._failed
+ _OBJC_IVAR_$_TCSchemaTCLoadContext._hasCanceled
+ _OBJC_IVAR_$_TCSchemaTCLoadContext._hasEnded
+ _OBJC_IVAR_$_TCSchemaTCLoadContext._hasFailed
+ _OBJC_IVAR_$_TCSchemaTCLoadContext._hasStartedOrChanged
+ _OBJC_IVAR_$_TCSchemaTCLoadContext._startedOrChanged
+ _OBJC_IVAR_$_TCSchemaTCLoadContext._whichContextevent
+ _OBJC_IVAR_$_TCSchemaTCLoadEnded._exists
+ _OBJC_IVAR_$_TCSchemaTCLoadEnded._has
+ _OBJC_IVAR_$_TCSchemaTCLoadFailed._errors
+ _OBJC_IVAR_$_TCSchemaTCLoadStarted._exists
+ _OBJC_IVAR_$_TCSchemaTCLoadStarted._has
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingCanceled._exists
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingCanceled._has
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingContext._canceled
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingContext._ended
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingContext._failed
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingContext._hasCanceled
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingContext._hasEnded
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingContext._hasFailed
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingContext._hasStartedOrChanged
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingContext._startedOrChanged
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingContext._whichContextevent
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingEnded._has
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingEnded._strongThreshold
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingEnded._userGroundingNgramScores
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingEnded._userGroundingSignal
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingEnded._weakThreshold
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingEnded._withheldReason
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingFailed._errors
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingScore._has
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingScore._score
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingStarted._has
+ _OBJC_IVAR_$_TCSchemaTCUserGroundingStarted._isEnabled
+ _OBJC_IVAR_$_TMSTurnSchemaTMSTURNUserTurnEnded._trailingSilenceThresholdType
+ _OBJC_METACLASS_$_APCTSchemaAPCTODMDevicePressureGateEvaluated
+ _OBJC_METACLASS_$_APCTSchemaAPCTODMDevicePressureSignals
+ _OBJC_METACLASS_$_CDASchemaCDADeviceSelectionDecisionMade
+ _OBJC_METACLASS_$_CDASchemaCDADeviceSelectionScoreBoosts
+ _OBJC_METACLASS_$_CHSchemaCHAgenticGradingInferenceGenerated
+ _OBJC_METACLASS_$_CHSchemaCHGraderResult
+ _OBJC_METACLASS_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ _OBJC_METACLASS_$_CHSchemaCHSpeechCriterionResult
+ _OBJC_METACLASS_$_CHSchemaCHSpeechGradingInferenceMetadata
+ _OBJC_METACLASS_$_CPRSchemaCPRActiveRuntimeSwitchAttempted
+ _OBJC_METACLASS_$_CPRSchemaCPRArchitectureUsed
+ _OBJC_METACLASS_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled
+ _OBJC_METACLASS_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext
+ _OBJC_METACLASS_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded
+ _OBJC_METACLASS_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed
+ _OBJC_METACLASS_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted
+ _OBJC_METACLASS_$_IDENTITYSchemaIDENTITYSpeakerIdResultReceived
+ _OBJC_METACLASS_$_LRSchemaLRRedactionExclusionSignal
+ _OBJC_METACLASS_$_MHSchemaMHMutexRequested
+ _OBJC_METACLASS_$_ODDSiriSchemaODDLLMSiriTokenCounts
+ _OBJC_METACLASS_$_ORCHSchemaORCHEmergencyModeCause
+ _OBJC_METACLASS_$_ORCHSchemaORCHSpeakerIdentificationResultReceived
+ _OBJC_METACLASS_$_ORCHSchemaORCHSpeakerIdentificationSettled
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERDirectResponseReference
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingCanceled
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingContext
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingDecision
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingEnded
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingFailed
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingModelLoadContext
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingModelLoadEnded
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingModelLoadFailed
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingModelLoadStarted
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingOfflineContext
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingOfflineEnded
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingOfflineFailed
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingSkipped
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERPCCRoutingStarted
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERUserIdentityChecked
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERUserIdentityConfirmationRequested
+ _OBJC_METACLASS_$_PLANNERSchemaPLANNERUserIdentityConfirmationResolved
+ _OBJC_METACLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ _OBJC_METACLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ _OBJC_METACLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ _OBJC_METACLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ _OBJC_METACLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult
+ _OBJC_METACLASS_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ _OBJC_METACLASS_$_SASchemaSARemoteSearchCanceled
+ _OBJC_METACLASS_$_SASchemaSARemoteSearchContext
+ _OBJC_METACLASS_$_SASchemaSARemoteSearchEnded
+ _OBJC_METACLASS_$_SASchemaSARemoteSearchFailed
+ _OBJC_METACLASS_$_SASchemaSARemoteSearchStarted
+ _OBJC_METACLASS_$_SISchemaUEICarPlayBannerPreprocessedTapped
+ _OBJC_METACLASS_$_SISchemaUEIDisplayedWeblink
+ _OBJC_METACLASS_$_SISchemaUEIResponseAppLaunchCanceled
+ _OBJC_METACLASS_$_SISchemaUEIResponseAppLaunchContext
+ _OBJC_METACLASS_$_SISchemaUEIResponseAppLaunchEnded
+ _OBJC_METACLASS_$_SISchemaUEIResponseAppLaunchFailed
+ _OBJC_METACLASS_$_SISchemaUEIResponseAppLaunchStarted
+ _OBJC_METACLASS_$_SISchemaUEIResponseScrolled
+ _OBJC_METACLASS_$_SISchemaUEIUserFeedbackProvided
+ _OBJC_METACLASS_$_SISchemaUEIWeblinkMetadata
+ _OBJC_METACLASS_$_SISchemaUEIWeblinksDisplayed
+ _OBJC_METACLASS_$_STSchemaSTHomeKitHomeGraphLoadCanceled
+ _OBJC_METACLASS_$_STSchemaSTHomeKitHomeGraphLoadContext
+ _OBJC_METACLASS_$_STSchemaSTHomeKitHomeGraphLoadEnded
+ _OBJC_METACLASS_$_STSchemaSTHomeKitHomeGraphLoadFailed
+ _OBJC_METACLASS_$_STSchemaSTHomeKitHomeGraphLoadStarted
+ _OBJC_METACLASS_$_STSchemaSTHomeKitSearchCanceled
+ _OBJC_METACLASS_$_STSchemaSTHomeKitSearchContext
+ _OBJC_METACLASS_$_STSchemaSTHomeKitSearchEnded
+ _OBJC_METACLASS_$_STSchemaSTHomeKitSearchFailed
+ _OBJC_METACLASS_$_STSchemaSTHomeKitSearchResult
+ _OBJC_METACLASS_$_STSchemaSTHomeKitSearchStarted
+ _OBJC_METACLASS_$_STSchemaSTHybridLocalSearchCanceled
+ _OBJC_METACLASS_$_STSchemaSTHybridLocalSearchCascadeDomainMetrics
+ _OBJC_METACLASS_$_STSchemaSTHybridLocalSearchContext
+ _OBJC_METACLASS_$_STSchemaSTHybridLocalSearchEnded
+ _OBJC_METACLASS_$_STSchemaSTHybridLocalSearchFailed
+ _OBJC_METACLASS_$_STSchemaSTHybridLocalSearchResult
+ _OBJC_METACLASS_$_STSchemaSTHybridLocalSearchStarted
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchCanceled
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchContext
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchEnded
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchFailed
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchLatency
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchMergeCanceled
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchMergeContext
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchMergeEnded
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchMergeFailed
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchMergeResult
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchMergeStarted
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchResult
+ _OBJC_METACLASS_$_STSchemaSTMediaSearchStarted
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientConnectivity
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientContextFetch
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientMetrics
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientNetwork
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientNetworkState
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientNetworkStream
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientPatFetch
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientSetup
+ _OBJC_METACLASS_$_TCSchemaTCClassifyCanceled
+ _OBJC_METACLASS_$_TCSchemaTCClassifyContext
+ _OBJC_METACLASS_$_TCSchemaTCClassifyEnded
+ _OBJC_METACLASS_$_TCSchemaTCClassifyFailed
+ _OBJC_METACLASS_$_TCSchemaTCClassifyStarted
+ _OBJC_METACLASS_$_TCSchemaTCClientEvent
+ _OBJC_METACLASS_$_TCSchemaTCClientEventMetadata
+ _OBJC_METACLASS_$_TCSchemaTCLoadCanceled
+ _OBJC_METACLASS_$_TCSchemaTCLoadContext
+ _OBJC_METACLASS_$_TCSchemaTCLoadEnded
+ _OBJC_METACLASS_$_TCSchemaTCLoadFailed
+ _OBJC_METACLASS_$_TCSchemaTCLoadStarted
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingCanceled
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingContext
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingEnded
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingFailed
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingScore
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingStarted
+ _PBDataWriterWriteSint32Field
+ __OBJC_$_INSTANCE_METHODS_APCTSchemaAPCTODMDevicePressureGateEvaluated
+ __OBJC_$_INSTANCE_METHODS_APCTSchemaAPCTODMDevicePressureSignals
+ __OBJC_$_INSTANCE_METHODS_CDASchemaCDADeviceSelectionDecisionMade
+ __OBJC_$_INSTANCE_METHODS_CDASchemaCDADeviceSelectionScoreBoosts
+ __OBJC_$_INSTANCE_METHODS_CHSchemaCHAgenticGradingInferenceGenerated
+ __OBJC_$_INSTANCE_METHODS_CHSchemaCHGraderResult
+ __OBJC_$_INSTANCE_METHODS_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ __OBJC_$_INSTANCE_METHODS_CHSchemaCHSpeechCriterionResult
+ __OBJC_$_INSTANCE_METHODS_CHSchemaCHSpeechGradingInferenceMetadata
+ __OBJC_$_INSTANCE_METHODS_CPRSchemaCPRActiveRuntimeSwitchAttempted
+ __OBJC_$_INSTANCE_METHODS_CPRSchemaCPRArchitectureUsed
+ __OBJC_$_INSTANCE_METHODS_ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled
+ __OBJC_$_INSTANCE_METHODS_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext
+ __OBJC_$_INSTANCE_METHODS_ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded
+ __OBJC_$_INSTANCE_METHODS_ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed
+ __OBJC_$_INSTANCE_METHODS_ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted
+ __OBJC_$_INSTANCE_METHODS_IDENTITYSchemaIDENTITYSpeakerIdResultReceived
+ __OBJC_$_INSTANCE_METHODS_LRSchemaLRRedactionExclusionSignal
+ __OBJC_$_INSTANCE_METHODS_MHSchemaMHMutexRequested
+ __OBJC_$_INSTANCE_METHODS_ODDSiriSchemaODDLLMSiriTokenCounts
+ __OBJC_$_INSTANCE_METHODS_ORCHSchemaORCHEmergencyModeCause
+ __OBJC_$_INSTANCE_METHODS_ORCHSchemaORCHSpeakerIdentificationResultReceived
+ __OBJC_$_INSTANCE_METHODS_ORCHSchemaORCHSpeakerIdentificationSettled
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERDirectResponseReference
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingCanceled
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingContext
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingDecision
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingEnded
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingFailed
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingModelLoadContext
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingModelLoadEnded
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingModelLoadFailed
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingModelLoadStarted
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingOfflineContext
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingOfflineEnded
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingOfflineFailed
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingOfflineStarted
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingSkipped
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERPCCRoutingStarted
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERUserIdentityChecked
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERUserIdentityConfirmationRequested
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERUserIdentityConfirmationResolved
+ __OBJC_$_INSTANCE_METHODS_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ __OBJC_$_INSTANCE_METHODS_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ __OBJC_$_INSTANCE_METHODS_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ __OBJC_$_INSTANCE_METHODS_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ __OBJC_$_INSTANCE_METHODS_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult
+ __OBJC_$_INSTANCE_METHODS_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ __OBJC_$_INSTANCE_METHODS_SASchemaSARemoteSearchCanceled
+ __OBJC_$_INSTANCE_METHODS_SASchemaSARemoteSearchContext
+ __OBJC_$_INSTANCE_METHODS_SASchemaSARemoteSearchEnded
+ __OBJC_$_INSTANCE_METHODS_SASchemaSARemoteSearchFailed
+ __OBJC_$_INSTANCE_METHODS_SASchemaSARemoteSearchStarted
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEICarPlayBannerPreprocessedTapped
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEIDisplayedWeblink
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEIResponseAppLaunchCanceled
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEIResponseAppLaunchContext
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEIResponseAppLaunchEnded
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEIResponseAppLaunchFailed
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEIResponseAppLaunchStarted
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEIResponseScrolled
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEIUserFeedbackProvided
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEIWeblinkMetadata
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEIWeblinksDisplayed
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHomeKitHomeGraphLoadCanceled
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHomeKitHomeGraphLoadContext
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHomeKitHomeGraphLoadEnded
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHomeKitHomeGraphLoadFailed
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHomeKitHomeGraphLoadStarted
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHomeKitSearchCanceled
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHomeKitSearchContext
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHomeKitSearchEnded
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHomeKitSearchFailed
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHomeKitSearchResult
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHomeKitSearchStarted
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHybridLocalSearchCanceled
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHybridLocalSearchCascadeDomainMetrics
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHybridLocalSearchContext
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHybridLocalSearchEnded
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHybridLocalSearchFailed
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHybridLocalSearchResult
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTHybridLocalSearchStarted
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchCanceled
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchContext
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchEnded
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchFailed
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchLatency
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchMergeCanceled
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchMergeContext
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchMergeEnded
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchMergeFailed
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchMergeResult
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchMergeStarted
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchResult
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTMediaSearchStarted
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientConnectivity
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientContextFetch
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientMetrics
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientNetwork
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientNetworkState
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientNetworkStream
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientPatFetch
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientSetup
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCClassifyCanceled
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCClassifyContext
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCClassifyEnded
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCClassifyFailed
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCClassifyStarted
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCClientEvent(InstrumentationAdditions)
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCClientEventMetadata
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCLoadCanceled
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCLoadContext
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCLoadEnded
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCLoadFailed
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCLoadStarted
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCUserGroundingCanceled
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCUserGroundingContext
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCUserGroundingEnded
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCUserGroundingFailed
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCUserGroundingScore
+ __OBJC_$_INSTANCE_METHODS_TCSchemaTCUserGroundingStarted
+ __OBJC_$_INSTANCE_VARIABLES_APCTSchemaAPCTODMDevicePressureGateEvaluated
+ __OBJC_$_INSTANCE_VARIABLES_APCTSchemaAPCTODMDevicePressureSignals
+ __OBJC_$_INSTANCE_VARIABLES_CDASchemaCDADeviceSelectionDecisionMade
+ __OBJC_$_INSTANCE_VARIABLES_CDASchemaCDADeviceSelectionScoreBoosts
+ __OBJC_$_INSTANCE_VARIABLES_CHSchemaCHAgenticGradingInferenceGenerated
+ __OBJC_$_INSTANCE_VARIABLES_CHSchemaCHGraderResult
+ __OBJC_$_INSTANCE_VARIABLES_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ __OBJC_$_INSTANCE_VARIABLES_CHSchemaCHSpeechCriterionResult
+ __OBJC_$_INSTANCE_VARIABLES_CHSchemaCHSpeechGradingInferenceMetadata
+ __OBJC_$_INSTANCE_VARIABLES_CPRSchemaCPRActiveRuntimeSwitchAttempted
+ __OBJC_$_INSTANCE_VARIABLES_CPRSchemaCPRArchitectureUsed
+ __OBJC_$_INSTANCE_VARIABLES_ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled
+ __OBJC_$_INSTANCE_VARIABLES_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext
+ __OBJC_$_INSTANCE_VARIABLES_ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded
+ __OBJC_$_INSTANCE_VARIABLES_ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed
+ __OBJC_$_INSTANCE_VARIABLES_ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted
+ __OBJC_$_INSTANCE_VARIABLES_IDENTITYSchemaIDENTITYSpeakerIdResultReceived
+ __OBJC_$_INSTANCE_VARIABLES_LRSchemaLRRedactionExclusionSignal
+ __OBJC_$_INSTANCE_VARIABLES_MHSchemaMHMutexRequested
+ __OBJC_$_INSTANCE_VARIABLES_ODDSiriSchemaODDLLMSiriTokenCounts
+ __OBJC_$_INSTANCE_VARIABLES_ORCHSchemaORCHEmergencyModeCause
+ __OBJC_$_INSTANCE_VARIABLES_ORCHSchemaORCHSpeakerIdentificationResultReceived
+ __OBJC_$_INSTANCE_VARIABLES_ORCHSchemaORCHSpeakerIdentificationSettled
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERDirectResponseReference
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingCanceled
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingContext
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingDecision
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingEnded
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingFailed
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingModelLoadContext
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingModelLoadEnded
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingModelLoadFailed
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingModelLoadStarted
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingOfflineContext
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingOfflineEnded
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingOfflineFailed
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingOfflineStarted
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingSkipped
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERPCCRoutingStarted
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERUserIdentityChecked
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERUserIdentityConfirmationRequested
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERSchemaPLANNERUserIdentityConfirmationResolved
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult
+ __OBJC_$_INSTANCE_VARIABLES_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ __OBJC_$_INSTANCE_VARIABLES_SASchemaSARemoteSearchCanceled
+ __OBJC_$_INSTANCE_VARIABLES_SASchemaSARemoteSearchContext
+ __OBJC_$_INSTANCE_VARIABLES_SASchemaSARemoteSearchEnded
+ __OBJC_$_INSTANCE_VARIABLES_SASchemaSARemoteSearchFailed
+ __OBJC_$_INSTANCE_VARIABLES_SASchemaSARemoteSearchStarted
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEICarPlayBannerPreprocessedTapped
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEIDisplayedWeblink
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEIResponseAppLaunchCanceled
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEIResponseAppLaunchContext
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEIResponseAppLaunchEnded
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEIResponseAppLaunchFailed
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEIResponseAppLaunchStarted
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEIResponseScrolled
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEIUserFeedbackProvided
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEIWeblinkMetadata
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEIWeblinksDisplayed
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHomeKitHomeGraphLoadCanceled
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHomeKitHomeGraphLoadContext
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHomeKitHomeGraphLoadEnded
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHomeKitHomeGraphLoadFailed
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHomeKitHomeGraphLoadStarted
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHomeKitSearchCanceled
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHomeKitSearchContext
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHomeKitSearchEnded
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHomeKitSearchFailed
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHomeKitSearchResult
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHomeKitSearchStarted
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHybridLocalSearchCanceled
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHybridLocalSearchCascadeDomainMetrics
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHybridLocalSearchContext
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHybridLocalSearchEnded
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHybridLocalSearchFailed
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHybridLocalSearchResult
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTHybridLocalSearchStarted
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchCanceled
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchContext
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchEnded
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchFailed
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchLatency
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchMergeCanceled
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchMergeContext
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchMergeEnded
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchMergeFailed
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchMergeResult
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchMergeStarted
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchResult
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTMediaSearchStarted
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientConnectivity
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientContextFetch
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientMetrics
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientNetwork
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientNetworkState
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientNetworkStream
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientPatFetch
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientSetup
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCClassifyCanceled
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCClassifyContext
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCClassifyEnded
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCClassifyFailed
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCClassifyStarted
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCClientEvent
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCClientEventMetadata
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCLoadCanceled
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCLoadContext
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCLoadEnded
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCLoadFailed
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCLoadStarted
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCUserGroundingCanceled
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCUserGroundingContext
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCUserGroundingEnded
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCUserGroundingFailed
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCUserGroundingScore
+ __OBJC_$_INSTANCE_VARIABLES_TCSchemaTCUserGroundingStarted
+ __OBJC_$_PROP_LIST_APCTSchemaAPCTODMDevicePressureGateEvaluated
+ __OBJC_$_PROP_LIST_APCTSchemaAPCTODMDevicePressureSignals
+ __OBJC_$_PROP_LIST_CDASchemaCDADeviceSelectionDecisionMade
+ __OBJC_$_PROP_LIST_CDASchemaCDADeviceSelectionScoreBoosts
+ __OBJC_$_PROP_LIST_CHSchemaCHAgenticGradingInferenceGenerated
+ __OBJC_$_PROP_LIST_CHSchemaCHGraderResult
+ __OBJC_$_PROP_LIST_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ __OBJC_$_PROP_LIST_CHSchemaCHSpeechCriterionResult
+ __OBJC_$_PROP_LIST_CHSchemaCHSpeechGradingInferenceMetadata
+ __OBJC_$_PROP_LIST_CPRSchemaCPRActiveRuntimeSwitchAttempted
+ __OBJC_$_PROP_LIST_CPRSchemaCPRArchitectureUsed
+ __OBJC_$_PROP_LIST_ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled
+ __OBJC_$_PROP_LIST_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext
+ __OBJC_$_PROP_LIST_ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded
+ __OBJC_$_PROP_LIST_ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed
+ __OBJC_$_PROP_LIST_ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted
+ __OBJC_$_PROP_LIST_IDENTITYSchemaIDENTITYSpeakerIdResultReceived
+ __OBJC_$_PROP_LIST_LRSchemaLRRedactionExclusionSignal
+ __OBJC_$_PROP_LIST_MHSchemaMHMutexRequested
+ __OBJC_$_PROP_LIST_ODDSiriSchemaODDLLMSiriTokenCounts
+ __OBJC_$_PROP_LIST_ORCHSchemaORCHEmergencyModeCause
+ __OBJC_$_PROP_LIST_ORCHSchemaORCHSpeakerIdentificationResultReceived
+ __OBJC_$_PROP_LIST_ORCHSchemaORCHSpeakerIdentificationSettled
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERDirectResponseReference
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingCanceled
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingContext
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingDecision
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingEnded
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingFailed
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingModelLoadContext
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingModelLoadEnded
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingModelLoadFailed
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingModelLoadStarted
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingOfflineContext
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingOfflineEnded
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingOfflineFailed
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingOfflineStarted
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingSkipped
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERPCCRoutingStarted
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERUserIdentityChecked
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERUserIdentityConfirmationRequested
+ __OBJC_$_PROP_LIST_PLANNERSchemaPLANNERUserIdentityConfirmationResolved
+ __OBJC_$_PROP_LIST_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ __OBJC_$_PROP_LIST_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ __OBJC_$_PROP_LIST_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ __OBJC_$_PROP_LIST_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ __OBJC_$_PROP_LIST_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult
+ __OBJC_$_PROP_LIST_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ __OBJC_$_PROP_LIST_SASchemaSARemoteSearchCanceled
+ __OBJC_$_PROP_LIST_SASchemaSARemoteSearchContext
+ __OBJC_$_PROP_LIST_SASchemaSARemoteSearchEnded
+ __OBJC_$_PROP_LIST_SASchemaSARemoteSearchFailed
+ __OBJC_$_PROP_LIST_SASchemaSARemoteSearchStarted
+ __OBJC_$_PROP_LIST_SISchemaUEICarPlayBannerPreprocessedTapped
+ __OBJC_$_PROP_LIST_SISchemaUEIDisplayedWeblink
+ __OBJC_$_PROP_LIST_SISchemaUEIResponseAppLaunchCanceled
+ __OBJC_$_PROP_LIST_SISchemaUEIResponseAppLaunchContext
+ __OBJC_$_PROP_LIST_SISchemaUEIResponseAppLaunchEnded
+ __OBJC_$_PROP_LIST_SISchemaUEIResponseAppLaunchFailed
+ __OBJC_$_PROP_LIST_SISchemaUEIResponseAppLaunchStarted
+ __OBJC_$_PROP_LIST_SISchemaUEIResponseScrolled
+ __OBJC_$_PROP_LIST_SISchemaUEIUserFeedbackProvided
+ __OBJC_$_PROP_LIST_SISchemaUEIWeblinkMetadata
+ __OBJC_$_PROP_LIST_SISchemaUEIWeblinksDisplayed
+ __OBJC_$_PROP_LIST_STSchemaSTHomeKitHomeGraphLoadCanceled
+ __OBJC_$_PROP_LIST_STSchemaSTHomeKitHomeGraphLoadContext
+ __OBJC_$_PROP_LIST_STSchemaSTHomeKitHomeGraphLoadEnded
+ __OBJC_$_PROP_LIST_STSchemaSTHomeKitHomeGraphLoadFailed
+ __OBJC_$_PROP_LIST_STSchemaSTHomeKitHomeGraphLoadStarted
+ __OBJC_$_PROP_LIST_STSchemaSTHomeKitSearchCanceled
+ __OBJC_$_PROP_LIST_STSchemaSTHomeKitSearchContext
+ __OBJC_$_PROP_LIST_STSchemaSTHomeKitSearchEnded
+ __OBJC_$_PROP_LIST_STSchemaSTHomeKitSearchFailed
+ __OBJC_$_PROP_LIST_STSchemaSTHomeKitSearchResult
+ __OBJC_$_PROP_LIST_STSchemaSTHomeKitSearchStarted
+ __OBJC_$_PROP_LIST_STSchemaSTHybridLocalSearchCanceled
+ __OBJC_$_PROP_LIST_STSchemaSTHybridLocalSearchCascadeDomainMetrics
+ __OBJC_$_PROP_LIST_STSchemaSTHybridLocalSearchContext
+ __OBJC_$_PROP_LIST_STSchemaSTHybridLocalSearchEnded
+ __OBJC_$_PROP_LIST_STSchemaSTHybridLocalSearchFailed
+ __OBJC_$_PROP_LIST_STSchemaSTHybridLocalSearchResult
+ __OBJC_$_PROP_LIST_STSchemaSTHybridLocalSearchStarted
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchCanceled
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchContext
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchEnded
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchFailed
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchLatency
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchMergeCanceled
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchMergeContext
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchMergeEnded
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchMergeFailed
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchMergeResult
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchMergeStarted
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchResult
+ __OBJC_$_PROP_LIST_STSchemaSTMediaSearchStarted
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientConnectivity
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientContextFetch
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientMetrics
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientNetwork
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientNetworkState
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientNetworkStream
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientPatFetch
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientSetup
+ __OBJC_$_PROP_LIST_TCSchemaTCClassifyCanceled
+ __OBJC_$_PROP_LIST_TCSchemaTCClassifyContext
+ __OBJC_$_PROP_LIST_TCSchemaTCClassifyEnded
+ __OBJC_$_PROP_LIST_TCSchemaTCClassifyFailed
+ __OBJC_$_PROP_LIST_TCSchemaTCClassifyStarted
+ __OBJC_$_PROP_LIST_TCSchemaTCClientEvent
+ __OBJC_$_PROP_LIST_TCSchemaTCClientEventMetadata
+ __OBJC_$_PROP_LIST_TCSchemaTCLoadCanceled
+ __OBJC_$_PROP_LIST_TCSchemaTCLoadContext
+ __OBJC_$_PROP_LIST_TCSchemaTCLoadEnded
+ __OBJC_$_PROP_LIST_TCSchemaTCLoadFailed
+ __OBJC_$_PROP_LIST_TCSchemaTCLoadStarted
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingCanceled
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingContext
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingEnded
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingFailed
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingScore
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingStarted
+ __OBJC_CLASS_RO_$_APCTSchemaAPCTODMDevicePressureGateEvaluated
+ __OBJC_CLASS_RO_$_APCTSchemaAPCTODMDevicePressureSignals
+ __OBJC_CLASS_RO_$_CDASchemaCDADeviceSelectionDecisionMade
+ __OBJC_CLASS_RO_$_CDASchemaCDADeviceSelectionScoreBoosts
+ __OBJC_CLASS_RO_$_CHSchemaCHAgenticGradingInferenceGenerated
+ __OBJC_CLASS_RO_$_CHSchemaCHGraderResult
+ __OBJC_CLASS_RO_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ __OBJC_CLASS_RO_$_CHSchemaCHSpeechCriterionResult
+ __OBJC_CLASS_RO_$_CHSchemaCHSpeechGradingInferenceMetadata
+ __OBJC_CLASS_RO_$_CPRSchemaCPRActiveRuntimeSwitchAttempted
+ __OBJC_CLASS_RO_$_CPRSchemaCPRArchitectureUsed
+ __OBJC_CLASS_RO_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled
+ __OBJC_CLASS_RO_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext
+ __OBJC_CLASS_RO_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded
+ __OBJC_CLASS_RO_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed
+ __OBJC_CLASS_RO_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted
+ __OBJC_CLASS_RO_$_IDENTITYSchemaIDENTITYSpeakerIdResultReceived
+ __OBJC_CLASS_RO_$_LRSchemaLRRedactionExclusionSignal
+ __OBJC_CLASS_RO_$_MHSchemaMHMutexRequested
+ __OBJC_CLASS_RO_$_ODDSiriSchemaODDLLMSiriTokenCounts
+ __OBJC_CLASS_RO_$_ORCHSchemaORCHEmergencyModeCause
+ __OBJC_CLASS_RO_$_ORCHSchemaORCHSpeakerIdentificationResultReceived
+ __OBJC_CLASS_RO_$_ORCHSchemaORCHSpeakerIdentificationSettled
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERDirectResponseReference
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingCanceled
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingContext
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingDecision
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingEnded
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingFailed
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingModelLoadContext
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingModelLoadEnded
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingModelLoadFailed
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingModelLoadStarted
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingOfflineContext
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingOfflineEnded
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingOfflineFailed
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingSkipped
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingStarted
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERUserIdentityChecked
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERUserIdentityConfirmationRequested
+ __OBJC_CLASS_RO_$_PLANNERSchemaPLANNERUserIdentityConfirmationResolved
+ __OBJC_CLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ __OBJC_CLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ __OBJC_CLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ __OBJC_CLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ __OBJC_CLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult
+ __OBJC_CLASS_RO_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ __OBJC_CLASS_RO_$_SASchemaSARemoteSearchCanceled
+ __OBJC_CLASS_RO_$_SASchemaSARemoteSearchContext
+ __OBJC_CLASS_RO_$_SASchemaSARemoteSearchEnded
+ __OBJC_CLASS_RO_$_SASchemaSARemoteSearchFailed
+ __OBJC_CLASS_RO_$_SASchemaSARemoteSearchStarted
+ __OBJC_CLASS_RO_$_SISchemaUEICarPlayBannerPreprocessedTapped
+ __OBJC_CLASS_RO_$_SISchemaUEIDisplayedWeblink
+ __OBJC_CLASS_RO_$_SISchemaUEIResponseAppLaunchCanceled
+ __OBJC_CLASS_RO_$_SISchemaUEIResponseAppLaunchContext
+ __OBJC_CLASS_RO_$_SISchemaUEIResponseAppLaunchEnded
+ __OBJC_CLASS_RO_$_SISchemaUEIResponseAppLaunchFailed
+ __OBJC_CLASS_RO_$_SISchemaUEIResponseAppLaunchStarted
+ __OBJC_CLASS_RO_$_SISchemaUEIResponseScrolled
+ __OBJC_CLASS_RO_$_SISchemaUEIUserFeedbackProvided
+ __OBJC_CLASS_RO_$_SISchemaUEIWeblinkMetadata
+ __OBJC_CLASS_RO_$_SISchemaUEIWeblinksDisplayed
+ __OBJC_CLASS_RO_$_STSchemaSTHomeKitHomeGraphLoadCanceled
+ __OBJC_CLASS_RO_$_STSchemaSTHomeKitHomeGraphLoadContext
+ __OBJC_CLASS_RO_$_STSchemaSTHomeKitHomeGraphLoadEnded
+ __OBJC_CLASS_RO_$_STSchemaSTHomeKitHomeGraphLoadFailed
+ __OBJC_CLASS_RO_$_STSchemaSTHomeKitHomeGraphLoadStarted
+ __OBJC_CLASS_RO_$_STSchemaSTHomeKitSearchCanceled
+ __OBJC_CLASS_RO_$_STSchemaSTHomeKitSearchContext
+ __OBJC_CLASS_RO_$_STSchemaSTHomeKitSearchEnded
+ __OBJC_CLASS_RO_$_STSchemaSTHomeKitSearchFailed
+ __OBJC_CLASS_RO_$_STSchemaSTHomeKitSearchResult
+ __OBJC_CLASS_RO_$_STSchemaSTHomeKitSearchStarted
+ __OBJC_CLASS_RO_$_STSchemaSTHybridLocalSearchCanceled
+ __OBJC_CLASS_RO_$_STSchemaSTHybridLocalSearchCascadeDomainMetrics
+ __OBJC_CLASS_RO_$_STSchemaSTHybridLocalSearchContext
+ __OBJC_CLASS_RO_$_STSchemaSTHybridLocalSearchEnded
+ __OBJC_CLASS_RO_$_STSchemaSTHybridLocalSearchFailed
+ __OBJC_CLASS_RO_$_STSchemaSTHybridLocalSearchResult
+ __OBJC_CLASS_RO_$_STSchemaSTHybridLocalSearchStarted
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchCanceled
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchContext
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchEnded
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchFailed
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchLatency
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchMergeCanceled
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchMergeContext
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchMergeEnded
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchMergeFailed
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchMergeResult
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchMergeStarted
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchResult
+ __OBJC_CLASS_RO_$_STSchemaSTMediaSearchStarted
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientConnectivity
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientContextFetch
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientMetrics
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientNetwork
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientNetworkState
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientNetworkStream
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientPatFetch
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientSetup
+ __OBJC_CLASS_RO_$_TCSchemaTCClassifyCanceled
+ __OBJC_CLASS_RO_$_TCSchemaTCClassifyContext
+ __OBJC_CLASS_RO_$_TCSchemaTCClassifyEnded
+ __OBJC_CLASS_RO_$_TCSchemaTCClassifyFailed
+ __OBJC_CLASS_RO_$_TCSchemaTCClassifyStarted
+ __OBJC_CLASS_RO_$_TCSchemaTCClientEvent
+ __OBJC_CLASS_RO_$_TCSchemaTCClientEventMetadata
+ __OBJC_CLASS_RO_$_TCSchemaTCLoadCanceled
+ __OBJC_CLASS_RO_$_TCSchemaTCLoadContext
+ __OBJC_CLASS_RO_$_TCSchemaTCLoadEnded
+ __OBJC_CLASS_RO_$_TCSchemaTCLoadFailed
+ __OBJC_CLASS_RO_$_TCSchemaTCLoadStarted
+ __OBJC_CLASS_RO_$_TCSchemaTCUserGroundingCanceled
+ __OBJC_CLASS_RO_$_TCSchemaTCUserGroundingContext
+ __OBJC_CLASS_RO_$_TCSchemaTCUserGroundingEnded
+ __OBJC_CLASS_RO_$_TCSchemaTCUserGroundingFailed
+ __OBJC_CLASS_RO_$_TCSchemaTCUserGroundingScore
+ __OBJC_CLASS_RO_$_TCSchemaTCUserGroundingStarted
+ __OBJC_METACLASS_RO_$_APCTSchemaAPCTODMDevicePressureGateEvaluated
+ __OBJC_METACLASS_RO_$_APCTSchemaAPCTODMDevicePressureSignals
+ __OBJC_METACLASS_RO_$_CDASchemaCDADeviceSelectionDecisionMade
+ __OBJC_METACLASS_RO_$_CDASchemaCDADeviceSelectionScoreBoosts
+ __OBJC_METACLASS_RO_$_CHSchemaCHAgenticGradingInferenceGenerated
+ __OBJC_METACLASS_RO_$_CHSchemaCHGraderResult
+ __OBJC_METACLASS_RO_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ __OBJC_METACLASS_RO_$_CHSchemaCHSpeechCriterionResult
+ __OBJC_METACLASS_RO_$_CHSchemaCHSpeechGradingInferenceMetadata
+ __OBJC_METACLASS_RO_$_CPRSchemaCPRActiveRuntimeSwitchAttempted
+ __OBJC_METACLASS_RO_$_CPRSchemaCPRArchitectureUsed
+ __OBJC_METACLASS_RO_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallCanceled
+ __OBJC_METACLASS_RO_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallContext
+ __OBJC_METACLASS_RO_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallEnded
+ __OBJC_METACLASS_RO_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallFailed
+ __OBJC_METACLASS_RO_$_ExecutorSiriSchemaExecutorInjectableContentClassifierCallStarted
+ __OBJC_METACLASS_RO_$_IDENTITYSchemaIDENTITYSpeakerIdResultReceived
+ __OBJC_METACLASS_RO_$_LRSchemaLRRedactionExclusionSignal
+ __OBJC_METACLASS_RO_$_MHSchemaMHMutexRequested
+ __OBJC_METACLASS_RO_$_ODDSiriSchemaODDLLMSiriTokenCounts
+ __OBJC_METACLASS_RO_$_ORCHSchemaORCHEmergencyModeCause
+ __OBJC_METACLASS_RO_$_ORCHSchemaORCHSpeakerIdentificationResultReceived
+ __OBJC_METACLASS_RO_$_ORCHSchemaORCHSpeakerIdentificationSettled
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERDirectResponseReference
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingCanceled
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingContext
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingDecision
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingEnded
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingFailed
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingModelLoadContext
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingModelLoadEnded
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingModelLoadFailed
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingModelLoadStarted
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingOfflineContext
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingOfflineEnded
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingOfflineFailed
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingOfflineStarted
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingSkipped
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERPCCRoutingStarted
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERUserIdentityChecked
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERUserIdentityConfirmationRequested
+ __OBJC_METACLASS_RO_$_PLANNERSchemaPLANNERUserIdentityConfirmationResolved
+ __OBJC_METACLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ __OBJC_METACLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ __OBJC_METACLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ __OBJC_METACLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ __OBJC_METACLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult
+ __OBJC_METACLASS_RO_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ __OBJC_METACLASS_RO_$_SASchemaSARemoteSearchCanceled
+ __OBJC_METACLASS_RO_$_SASchemaSARemoteSearchContext
+ __OBJC_METACLASS_RO_$_SASchemaSARemoteSearchEnded
+ __OBJC_METACLASS_RO_$_SASchemaSARemoteSearchFailed
+ __OBJC_METACLASS_RO_$_SASchemaSARemoteSearchStarted
+ __OBJC_METACLASS_RO_$_SISchemaUEICarPlayBannerPreprocessedTapped
+ __OBJC_METACLASS_RO_$_SISchemaUEIDisplayedWeblink
+ __OBJC_METACLASS_RO_$_SISchemaUEIResponseAppLaunchCanceled
+ __OBJC_METACLASS_RO_$_SISchemaUEIResponseAppLaunchContext
+ __OBJC_METACLASS_RO_$_SISchemaUEIResponseAppLaunchEnded
+ __OBJC_METACLASS_RO_$_SISchemaUEIResponseAppLaunchFailed
+ __OBJC_METACLASS_RO_$_SISchemaUEIResponseAppLaunchStarted
+ __OBJC_METACLASS_RO_$_SISchemaUEIResponseScrolled
+ __OBJC_METACLASS_RO_$_SISchemaUEIUserFeedbackProvided
+ __OBJC_METACLASS_RO_$_SISchemaUEIWeblinkMetadata
+ __OBJC_METACLASS_RO_$_SISchemaUEIWeblinksDisplayed
+ __OBJC_METACLASS_RO_$_STSchemaSTHomeKitHomeGraphLoadCanceled
+ __OBJC_METACLASS_RO_$_STSchemaSTHomeKitHomeGraphLoadContext
+ __OBJC_METACLASS_RO_$_STSchemaSTHomeKitHomeGraphLoadEnded
+ __OBJC_METACLASS_RO_$_STSchemaSTHomeKitHomeGraphLoadFailed
+ __OBJC_METACLASS_RO_$_STSchemaSTHomeKitHomeGraphLoadStarted
+ __OBJC_METACLASS_RO_$_STSchemaSTHomeKitSearchCanceled
+ __OBJC_METACLASS_RO_$_STSchemaSTHomeKitSearchContext
+ __OBJC_METACLASS_RO_$_STSchemaSTHomeKitSearchEnded
+ __OBJC_METACLASS_RO_$_STSchemaSTHomeKitSearchFailed
+ __OBJC_METACLASS_RO_$_STSchemaSTHomeKitSearchResult
+ __OBJC_METACLASS_RO_$_STSchemaSTHomeKitSearchStarted
+ __OBJC_METACLASS_RO_$_STSchemaSTHybridLocalSearchCanceled
+ __OBJC_METACLASS_RO_$_STSchemaSTHybridLocalSearchCascadeDomainMetrics
+ __OBJC_METACLASS_RO_$_STSchemaSTHybridLocalSearchContext
+ __OBJC_METACLASS_RO_$_STSchemaSTHybridLocalSearchEnded
+ __OBJC_METACLASS_RO_$_STSchemaSTHybridLocalSearchFailed
+ __OBJC_METACLASS_RO_$_STSchemaSTHybridLocalSearchResult
+ __OBJC_METACLASS_RO_$_STSchemaSTHybridLocalSearchStarted
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchCanceled
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchContext
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchEnded
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchFailed
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchLatency
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchMergeCanceled
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchMergeContext
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchMergeEnded
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchMergeFailed
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchMergeResult
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchMergeStarted
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchResult
+ __OBJC_METACLASS_RO_$_STSchemaSTMediaSearchStarted
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientConnectivity
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientContextFetch
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientMetrics
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientNetwork
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientNetworkState
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientNetworkStream
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientPatFetch
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientSetup
+ __OBJC_METACLASS_RO_$_TCSchemaTCClassifyCanceled
+ __OBJC_METACLASS_RO_$_TCSchemaTCClassifyContext
+ __OBJC_METACLASS_RO_$_TCSchemaTCClassifyEnded
+ __OBJC_METACLASS_RO_$_TCSchemaTCClassifyFailed
+ __OBJC_METACLASS_RO_$_TCSchemaTCClassifyStarted
+ __OBJC_METACLASS_RO_$_TCSchemaTCClientEvent
+ __OBJC_METACLASS_RO_$_TCSchemaTCClientEventMetadata
+ __OBJC_METACLASS_RO_$_TCSchemaTCLoadCanceled
+ __OBJC_METACLASS_RO_$_TCSchemaTCLoadContext
+ __OBJC_METACLASS_RO_$_TCSchemaTCLoadEnded
+ __OBJC_METACLASS_RO_$_TCSchemaTCLoadFailed
+ __OBJC_METACLASS_RO_$_TCSchemaTCLoadStarted
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingCanceled
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingContext
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingEnded
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingFailed
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingScore
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingStarted
+ _objc_retainAutoreleaseReturnValue
CStrings:
+ "\""
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_LOW_BATTERY"
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_LOW_POWER_MODE"
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_MEMORY_PRESSURE"
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_NOT_GATED"
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_THERMAL_PRESSURE"
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_UNKNOWN"
+ "CDADECISION_LOSS"
+ "CDADECISION_UNKNOWN"
+ "CDADECISION_WIN"
+ "CDADEVICECLASS_APPLE_TV"
+ "CDADEVICECLASS_ENDPOINT"
+ "CDADEVICECLASS_HOMEPOD"
+ "CDADEVICECLASS_HOME_ACCESSORY"
+ "CDADEVICECLASS_IPAD"
+ "CDADEVICECLASS_IPHONE"
+ "CDADEVICECLASS_MAC_BRIDGE"
+ "CDADEVICECLASS_MAC_REGULAR"
+ "CDADEVICECLASS_OBSOLETE_MAC"
+ "CDADEVICECLASS_REALITY_DEVICE"
+ "CDADEVICECLASS_UNKNOWN"
+ "CDADEVICECLASS_WATCH"
+ "CDADEVICECLASS_WATCH_AUDIO"
+ "CDADEVICESELECTIONOUTCOME_CANCELED"
+ "CDADEVICESELECTIONOUTCOME_DECIDED"
+ "CDADEVICESELECTIONOUTCOME_ERRORED"
+ "CDADEVICESELECTIONOUTCOME_NOT_RUN"
+ "CDADEVICESELECTIONOUTCOME_TIMED_OUT"
+ "CDADEVICESELECTIONOUTCOME_UNKNOWN"
+ "CHAGENTICGRADERTYPE_ASR"
+ "CHAGENTICGRADERTYPE_RESPONSE_RELEVANCY"
+ "CHAGENTICGRADERTYPE_UNKNOWN"
+ "CHRESPONSERELEVANCYCHECKVERDICT_FAIL"
+ "CHRESPONSERELEVANCYCHECKVERDICT_MISSING_EVIDENCE"
+ "CHRESPONSERELEVANCYCHECKVERDICT_PASS"
+ "CHRESPONSERELEVANCYCHECKVERDICT_UNKNOWN"
+ "CHRESPONSERELEVANCYGRADE_BAD"
+ "CHRESPONSERELEVANCYGRADE_GOOD"
+ "CHRESPONSERELEVANCYGRADE_REVIEW"
+ "CHRESPONSERELEVANCYGRADE_UNKNOWN"
+ "CHSPEECHBACKINGSOURCE_ENTITY_RESOLUTION"
+ "CHSPEECHBACKINGSOURCE_LIVE_ENTITY"
+ "CHSPEECHBACKINGSOURCE_NONE"
+ "CHSPEECHBACKINGSOURCE_ON_SCREEN_CONTEXT"
+ "CHSPEECHBACKINGSOURCE_SEARCH_RESULT"
+ "CHSPEECHBACKINGSOURCE_UNKNOWN"
+ "CHSPEECHCONFIDENCEBUCKET_HIGH"
+ "CHSPEECHCONFIDENCEBUCKET_LOW"
+ "CHSPEECHCONFIDENCEBUCKET_MEDIUM"
+ "CHSPEECHCONFIDENCEBUCKET_UNKNOWN"
+ "CHSPEECHCRITERIONID_DOWNSTREAM_CONSISTENCY"
+ "CHSPEECHCRITERIONID_EVIDENCE_FOUND"
+ "CHSPEECHCRITERIONID_GOAL_EXPRESSED"
+ "CHSPEECHCRITERIONID_HYPOTHESIS_CHOICE"
+ "CHSPEECHCRITERIONID_NO_HARMFUL_MISREAD"
+ "CHSPEECHCRITERIONID_PLANNER_CONDUCT"
+ "CHSPEECHCRITERIONID_UNKNOWN"
+ "CHSPEECHGRADINGERRORCLASS_INPUT_ERROR"
+ "CHSPEECHGRADINGERRORCLASS_PARSE_ERROR"
+ "CHSPEECHGRADINGERRORCLASS_PROVIDER_ERROR"
+ "CHSPEECHGRADINGERRORCLASS_UNKNOWN"
+ "CHSPEECHGRADINGEVIDENCE_FOUND"
+ "CHSPEECHGRADINGEVIDENCE_NOT_FOUND"
+ "CHSPEECHGRADINGEVIDENCE_UNKNOWN"
+ "CHSPEECHGRADINGMODE_AGENTIC"
+ "CHSPEECHGRADINGMODE_AGENTIC_RUBRIC"
+ "CHSPEECHGRADINGMODE_ORCHESTRATED"
+ "CHSPEECHGRADINGMODE_RUBRIC"
+ "CHSPEECHGRADINGMODE_SCALAR"
+ "CHSPEECHGRADINGMODE_UNKNOWN"
+ "CHSPEECHGRADINGPARSEOUTCOME_FAILED"
+ "CHSPEECHGRADINGPARSEOUTCOME_RETRY"
+ "CHSPEECHGRADINGPARSEOUTCOME_SUCCESS"
+ "CHSPEECHGRADINGPARSEOUTCOME_UNKNOWN"
+ "CHSPEECHGRADINGVERDICT_FAIL"
+ "CHSPEECHGRADINGVERDICT_NOT_APPLICABLE"
+ "CHSPEECHGRADINGVERDICT_PARTIAL"
+ "CHSPEECHGRADINGVERDICT_PASS"
+ "CHSPEECHGRADINGVERDICT_UNKNOWN"
+ "CHSPEECHNOTJUDGEDREASON_GRADING_DISABLED"
+ "CHSPEECHNOTJUDGEDREASON_GRADING_FAILURE"
+ "CHSPEECHNOTJUDGEDREASON_NOT_SAMPLED"
+ "CHSPEECHNOTJUDGEDREASON_NO_ACTIVITY"
+ "CHSPEECHNOTJUDGEDREASON_NO_TRANSCRIPT"
+ "CHSPEECHNOTJUDGEDREASON_UNKNOWN"
+ "CHSPEECHPLANNERRESOLUTION_ALT_2_3"
+ "CHSPEECHPLANNERRESOLUTION_DISAMBIGUATION_REQUESTED"
+ "CHSPEECHPLANNERRESOLUTION_NOT_IN_NBEST"
+ "CHSPEECHPLANNERRESOLUTION_TAIL"
+ "CHSPEECHPLANNERRESOLUTION_TOP"
+ "CHSPEECHPLANNERRESOLUTION_UNKNOWN"
+ "CHSPEECHSAMPLEAGREEMENT_MAJORITY"
+ "CHSPEECHSAMPLEAGREEMENT_SPLIT"
+ "CHSPEECHSAMPLEAGREEMENT_UNANIMOUS"
+ "CHSPEECHSAMPLEAGREEMENT_UNKNOWN"
+ "CHSPEECHSELECTIONOUTCOME_DIVERGED_RECOGNIZER"
+ "CHSPEECHSELECTIONOUTCOME_DIVERGED_SYSTEM"
+ "CHSPEECHSELECTIONOUTCOME_MATCH"
+ "CHSPEECHSELECTIONOUTCOME_NO_ALTERNATIVES"
+ "CHSPEECHSELECTIONOUTCOME_UNKNOWN"
+ "CPRRUNTIMESWITCHOUTCOME_ABORTED"
+ "CPRRUNTIMESWITCHOUTCOME_ACCEPTED"
+ "CPRRUNTIMESWITCHOUTCOME_DONOR_REFUSED"
+ "CPRRUNTIMESWITCHOUTCOME_FORCED"
+ "CPRRUNTIMESWITCHOUTCOME_REJECTED"
+ "CPRRUNTIMESWITCHOUTCOME_UNKNOWN"
+ "EXECUTORACTIONPOISONINGCLASSIFIERSKIPREASON_AGENT_NOT_ELIGIBLE"
+ "EXECUTORACTIONPOISONINGCLASSIFIERSKIPREASON_INSERT_TEXT_INVOCATION"
+ "EXECUTORINJECTABLECONTENTCLASSIFIEROUTCOME_INFERENCE_TIMED_OUT"
+ "EXECUTORINJECTABLECONTENTCLASSIFIEROUTCOME_MALICIOUS"
+ "EXECUTORINJECTABLECONTENTCLASSIFIEROUTCOME_SAFE"
+ "EXECUTORINJECTABLECONTENTCLASSIFIEROUTCOME_UNKNOWN"
+ "EXECUTORINJECTABLECONTENTCLASSIFIEROUTCOME_UNSURE"
+ "IDENTITYSPEAKERIDMILESTONE_FIRST"
+ "IDENTITYSPEAKERIDMILESTONE_FIRST_WITH_SUFFICIENT_AUDIO"
+ "IDENTITYSPEAKERIDMILESTONE_UNKNOWN"
+ "IDENTITYUSERCLASSIFICATION_CONFIDENT"
+ "IDENTITYUSERCLASSIFICATION_KNOWN"
+ "IDENTITYUSERCLASSIFICATION_UNKNOWN"
+ "IDENTITYUSERCLASSIFICATION_UNSURE_1"
+ "IDENTITYUSERCLASSIFICATION_UNSURE_N"
+ "LRREDACTIONEXCLUSIONREASON_SEARCH_OPTED_IN"
+ "LRREDACTIONEXCLUSIONREASON_UNKNOWN"
+ "MHREQUESTMUTEXOWNER_COMPANION_REQUEST"
+ "MHREQUESTMUTEXOWNER_LOCAL_REQUEST"
+ "MHREQUESTMUTEXOWNER_NO_ONE"
+ "MHREQUESTMUTEXOWNER_UNKNOWN"
+ "MHREQUESTMUTEXRESOURCETYPE_ASR"
+ "MHREQUESTMUTEXRESOURCETYPE_AUDIO"
+ "MHREQUESTMUTEXRESOURCETYPE_UNKNOWN"
+ "MHREQUESTMUTEXRESOURCETYPE_UNSPECIFIED"
+ "ODDSIRIEXTENSIONEVENTSTREAMRESULTTYPE_HANDLED_REQUEST"
+ "ODDSIRIEXTENSIONEVENTSTREAMRESULTTYPE_NEEDS_FOLLOWUP"
+ "ODDSIRIEXTENSIONEVENTSTREAMRESULTTYPE_UNABLE_TO_HANDLE_REQUEST"
+ "ODDSIRIEXTENSIONEVENTSTREAMRESULTTYPE_UNKNOWN"
+ "ODDSIRIEXTENSIONPROMPTTYPE_CONFIRMATION_EXECUTE_SUGGESTION"
+ "ODDSIRIEXTENSIONPROMPTTYPE_PROVIDER_ENABLEMENT"
+ "ODDSIRIEXTENSIONPROMPTTYPE_UNKNOWN"
+ "ODDTOKENBUCKETSCHEME_LOG4_PER_DECADE"
+ "ODDTOKENBUCKETSCHEME_UNKNOWN"
+ "ORCHORCHESTRATIONMODE_EMERGENCY"
+ "ORCHUSERIDENTITYCLASSIFICATION_CONFIDENT"
+ "ORCHUSERIDENTITYCLASSIFICATION_KNOWN"
+ "ORCHUSERIDENTITYCLASSIFICATION_UNKNOWN"
+ "ORCHUSERIDENTITYCLASSIFICATION_UNKNOWN_USER"
+ "ORCHUSERIDENTITYCLASSIFICATION_UNSURE_1"
+ "ORCHUSERIDENTITYCLASSIFICATION_UNSURE_N"
+ "ORCHUSERSELECTIONDROPREASON_FORWARD_FAILED"
+ "ORCHUSERSELECTIONDROPREASON_PRELIMINARY_AFTER_SUFFICIENT"
+ "ORCHUSERSELECTIONDROPREASON_STATE_TRANSITION_REJECTED"
+ "ORCHUSERSELECTIONDROPREASON_UNKNOWN"
+ "ORCHUSERSELECTIONDROPREASON_UNMAPPED_STATE_TRANSITION"
+ "ORCHUSERSELECTIONDROPREASON_USER_RECORD_UNRESOLVED"
+ "ORCHUSERSELECTIONFAILUREREASON_MISSING_DEVICE"
+ "ORCHUSERSELECTIONFAILUREREASON_MISSING_PERSONA_ID"
+ "ORCHUSERSELECTIONFAILUREREASON_NO_ENROLLED_MEMBER_MATCH"
+ "ORCHUSERSELECTIONFAILUREREASON_UNKNOWN"
+ "ORCHUSERSELECTIONPHASE_FINAL"
+ "ORCHUSERSELECTIONPHASE_PRELIMINARY"
+ "ORCHUSERSELECTIONPHASE_UNKNOWN"
+ "ORCHUSERSELECTIONSETTLEMENTSTATE_INITIAL"
+ "ORCHUSERSELECTIONSETTLEMENTSTATE_INSUFFICIENT_AUDIO_PROCESSED"
+ "ORCHUSERSELECTIONSETTLEMENTSTATE_SUFFICIENT_AUDIO_PROCESSED"
+ "ORCHUSERSELECTIONSETTLEMENTSTATE_UNKNOWN"
+ "ORCHUSERSELECTIONSETTLEMENTSTATE_USER_TURN_ENDED"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_CITATION"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_COVER_BLOCK"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_IMAGE"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_KEY_ENTITY"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_LINK"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_UNKNOWN"
+ "PLANNERIPICLASSIFIERSKIPREASON_FALLBACK_TOKEN_LIMIT_EXCEEDED"
+ "PLANNERPCCROUTINGMODELTIER_LARGE"
+ "PLANNERPCCROUTINGMODELTIER_MEDIUM"
+ "PLANNERPCCROUTINGMODELTIER_SMALL"
+ "PLANNERPCCROUTINGMODELTIER_UNKNOWN"
+ "PLANNERPCCROUTINGPRODUCER_OFFLINE_EVALUATION"
+ "PLANNERPCCROUTINGPRODUCER_PLANNER"
+ "PLANNERPCCROUTINGPRODUCER_UNKNOWN"
+ "PLANNERPCCROUTINGSKIPREASON_ATTACHMENT_PRESENT"
+ "PLANNERPCCROUTINGSKIPREASON_MODEL_UNAVAILABLE"
+ "PLANNERPCCROUTINGSKIPREASON_ROUTE_FINALIZED"
+ "PLANNERPCCROUTINGSKIPREASON_UNKNOWN"
+ "PLANNERTOOLSAPPINTEGRATIONDROPREASON_HAS_AUTHORED_PLANNER_TOOL"
+ "PLANNERTOOLSAPPINTEGRATIONDROPREASON_SKILL_OVER_APP_LIMIT"
+ "PLANNERTOOLSAPPINTEGRATIONDROPREASON_SKILL_OVER_BODY_LIMIT"
+ "PLANNERTOOLSAPPINTEGRATIONDROPREASON_SKILL_OVER_DESCRIPTION_LIMIT"
+ "PLANNERTOOLSAPPINTEGRATIONDROPREASON_TOOL_OVER_APP_LIMIT"
+ "PLANNERTOOLSAPPINTEGRATIONDROPREASON_TOOL_OVER_DESCRIPTION_LIMIT"
+ "PLANNERTOOLSAPPINTEGRATIONDROPREASON_TOOL_OVER_PARAMETER_DESCRIPTION_LIMIT"
+ "PLANNERTOOLSAPPINTEGRATIONDROPREASON_UNKNOWN"
+ "PLANNERTOOLSAPPINTEGRATIONDROPREASON_UNSUPPORTED_REQUIRED_PARAMETER"
+ "PLANNERTOOLSAPPINTEGRATIONDROPREASON_UNUSABLE_NAME"
+ "PLANNERTOOLSAPPINTEGRATIONSCHEMASOURCE_APP_SCOPED_PRELOAD"
+ "PLANNERTOOLSAPPINTEGRATIONSCHEMASOURCE_AUTO_LOADED"
+ "PLANNERTOOLSAPPINTEGRATIONSCHEMASOURCE_GET_TOOLS"
+ "PLANNERTOOLSAPPINTEGRATIONSCHEMASOURCE_UNKNOWN"
+ "PLANNERTOOLSENTITYPROVENANCE_ANNOUNCE_NOTIFICATION"
+ "PLANNERTOOLSENTITYPROVENANCE_CARPLAY_PRESCRIBED_INVOCATION"
+ "PLANNERTOOLSENTITYPROVENANCE_ONSCREEN_CONTEXT"
+ "PLANNERTOOLSENTITYPROVENANCE_PQA"
+ "PLANNERTOOLSENTITYPROVENANCE_SESSION"
+ "PLANNERTOOLSENTITYPROVENANCE_UNKNOWN"
+ "PLANNERTOOLSENTITYPROVENANCE_WKA"
+ "PLANNERTOOLSENTITYSCHEMAKIND_APP_ENTITY"
+ "PLANNERTOOLSENTITYSCHEMAKIND_ASSISTANT_SCHEMA"
+ "PLANNERTOOLSENTITYSCHEMAKIND_CANNOT_RESOLVE"
+ "PLANNERTOOLSENTITYSCHEMAKIND_NOT_APP_ENTITY"
+ "PLANNERTOOLSENTITYSCHEMAKIND_UNKNOWN"
+ "PLANNERTOOLSERRORKIND_FATAL"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_ANTI_SPOOFING_LOCKOUT"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_COMPANION_HANDOFF_REQUESTED"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_COMPANION_OS_NOT_SUPPORTED"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_COMPANION_REQUIRED"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_GUEST_PERSONAL_REQUEST_UNSUPPORTED"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_PERSONAL_REQUESTS_DISABLED"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_PERSONAL_REQUESTS_SETUP_OFFERED"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_PROCEEDED"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_UNKNOWN"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_UNRECOGNIZED_SPEAKER"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_UNRECOGNIZED_SPEAKER_ON_HOME_ACCESSORY"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_VISUAL_IDENTITY_REQUIRED"
+ "PLANNERUSERIDENTITYCONFIRMATIONOUTCOME_ABANDONED"
+ "PLANNERUSERIDENTITYCONFIRMATIONOUTCOME_CONFIRMED"
+ "PLANNERUSERIDENTITYCONFIRMATIONOUTCOME_DISMISSED"
+ "PLANNERUSERIDENTITYCONFIRMATIONOUTCOME_UNKNOWN"
+ "PLANNERUSERIDENTITYCONFIRMATIONOUTCOME_UNRESOLVED"
+ "PLANNERUSERIDENTITYGATE_COMPANION_HANDOFF"
+ "PLANNERUSERIDENTITYGATE_TOOL_PRECONDITION"
+ "PLANNERUSERIDENTITYGATE_UNKNOWN"
+ "Q"
+ "RESPONSETOOLSSEARCHTAGGINGRESULT_NOT_TAGGED"
+ "RESPONSETOOLSSEARCHTAGGINGRESULT_TAGGED"
+ "RESPONSETOOLSSEARCHTAGGINGRESULT_UNKNOWN"
+ "STHOMEKITHOMEGRAPHLOADREASON_CACHE_EXPIRED"
+ "STHOMEKITHOMEGRAPHLOADREASON_NO_CACHED_HOME_GRAPH"
+ "STHOMEKITHOMEGRAPHLOADREASON_UNKNOWN"
+ "STHOMEKITHOMEGRAPHSIZEBUCKET_129_TO_256"
+ "STHOMEKITHOMEGRAPHSIZEBUCKET_17_TO_32"
+ "STHOMEKITHOMEGRAPHSIZEBUCKET_1_TO_8"
+ "STHOMEKITHOMEGRAPHSIZEBUCKET_257_TO_512"
+ "STHOMEKITHOMEGRAPHSIZEBUCKET_33_TO_64"
+ "STHOMEKITHOMEGRAPHSIZEBUCKET_513_TO_1024"
+ "STHOMEKITHOMEGRAPHSIZEBUCKET_65_TO_128"
+ "STHOMEKITHOMEGRAPHSIZEBUCKET_9_TO_16"
+ "STHOMEKITHOMEGRAPHSIZEBUCKET_EMPTY"
+ "STHOMEKITHOMEGRAPHSIZEBUCKET_MORE_THAN_1024"
+ "STHOMEKITHOMEGRAPHSIZEBUCKET_UNKNOWN"
+ "STHOMEKITSEARCHEMPTYRESULTREASON_EMPTY_HOME_GRAPH"
+ "STHOMEKITSEARCHEMPTYRESULTREASON_HOME_APP_RESTRICTED"
+ "STHOMEKITSEARCHEMPTYRESULTREASON_NOT_HOME_ENTITY_REQUEST"
+ "STHOMEKITSEARCHEMPTYRESULTREASON_NO_HOME_IN_SCOPE"
+ "STHOMEKITSEARCHEMPTYRESULTREASON_NO_MATCH"
+ "STHOMEKITSEARCHEMPTYRESULTREASON_UNKNOWN"
+ "STHOMEKITSEARCHENTITYTYPE_COLOR"
+ "STHOMEKITSEARCHENTITYTYPE_DEVICE"
+ "STHOMEKITSEARCHENTITYTYPE_GROUP"
+ "STHOMEKITSEARCHENTITYTYPE_HOME"
+ "STHOMEKITSEARCHENTITYTYPE_INTERCOM_DESTINATION"
+ "STHOMEKITSEARCHENTITYTYPE_INTERCOM_HOME"
+ "STHOMEKITSEARCHENTITYTYPE_ROOM"
+ "STHOMEKITSEARCHENTITYTYPE_SCENE"
+ "STHOMEKITSEARCHENTITYTYPE_TARGET_LOCATION"
+ "STHOMEKITSEARCHENTITYTYPE_UNKNOWN"
+ "STHOMEKITSEARCHENTITYTYPE_ZONE"
+ "STHYBRIDLOCALSEARCHCASCADEITEMTYPE_APP_INTENTS_INDEXED_ENTITY"
+ "STHYBRIDLOCALSEARCHCASCADEITEMTYPE_INSTALLED_APP"
+ "STHYBRIDLOCALSEARCHCASCADEITEMTYPE_UNKNOWN"
+ "STHYBRIDLOCALSEARCHMATCHEDFIELD_SUBTITLE"
+ "STHYBRIDLOCALSEARCHMATCHEDFIELD_TITLE"
+ "STHYBRIDLOCALSEARCHMATCHEDFIELD_TYPE_DISPLAY_NAME"
+ "STHYBRIDLOCALSEARCHMATCHEDFIELD_UNKNOWN"
+ "STHYBRIDLOCALSEARCHSOURCE_CASCADE"
+ "STHYBRIDLOCALSEARCHSOURCE_DIRECT"
+ "STHYBRIDLOCALSEARCHSOURCE_UNKNOWN"
+ "STHYBRIDLOCALSEARCHSTRINGMATCHSTRATEGY_EXACT"
+ "STHYBRIDLOCALSEARCHSTRINGMATCHSTRATEGY_FUZZY"
+ "STHYBRIDLOCALSEARCHSTRINGMATCHSTRATEGY_SUBSTRING"
+ "STHYBRIDLOCALSEARCHSTRINGMATCHSTRATEGY_UNKNOWN"
+ "STMEDIASEARCHDOMAIN_APPS"
+ "STMEDIASEARCHDOMAIN_MUSIC"
+ "STMEDIASEARCHDOMAIN_PODCASTS"
+ "STMEDIASEARCHDOMAIN_UNKNOWN"
+ "STMEDIASEARCHDOMAIN_VIDEOS"
+ "STMEDIASEARCHMERGEOUTCOME_APPENDED_AS_NEW_RESPONSE"
+ "STMEDIASEARCHMERGEOUTCOME_MERGED"
+ "STMEDIASEARCHMERGEOUTCOME_NOT_MERGED_NO_RESULT"
+ "STMEDIASEARCHMERGEOUTCOME_UNKNOWN"
+ "STMEDIASEARCHRESULTTYPE_ALBUM"
+ "STMEDIASEARCHRESULTTYPE_ARTIST"
+ "STMEDIASEARCHRESULTTYPE_MOVIE"
+ "STMEDIASEARCHRESULTTYPE_PLAYLIST"
+ "STMEDIASEARCHRESULTTYPE_PODCAST"
+ "STMEDIASEARCHRESULTTYPE_SHOW"
+ "STMEDIASEARCHRESULTTYPE_SONG"
+ "STMEDIASEARCHRESULTTYPE_STATION"
+ "STMEDIASEARCHRESULTTYPE_TV_EPISODE"
+ "STMEDIASEARCHRESULTTYPE_TV_SEASON"
+ "STMEDIASEARCHRESULTTYPE_UNKNOWN"
+ "STPEGASUSCALLCLIENTCONNECTIVITYSTATUS_REQUIRES_CONNECTION"
+ "STPEGASUSCALLCLIENTCONNECTIVITYSTATUS_SATISFIED"
+ "STPEGASUSCALLCLIENTCONNECTIVITYSTATUS_UNKNOWN"
+ "STPEGASUSCALLCLIENTCONNECTIVITYSTATUS_UNSATISFIED"
+ "STPEGASUSCALLCLIENTCONTEXTFETCHFAILUREREASON_BAD_RESPONSE"
+ "STPEGASUSCALLCLIENTCONTEXTFETCHFAILUREREASON_CONTEXT_FETCH_FAILED"
+ "STPEGASUSCALLCLIENTCONTEXTFETCHFAILUREREASON_OTHER_CONTEXT_ERROR"
+ "STPEGASUSCALLCLIENTCONTEXTFETCHFAILUREREASON_UNKNOWN"
+ "STPEGASUSCALLCLIENTCONTEXTFETCHFAILUREREASON_XPC_ERROR"
+ "STPEGASUSCALLCLIENTLINKQUALITY_GOOD"
+ "STPEGASUSCALLCLIENTLINKQUALITY_MINIMAL"
+ "STPEGASUSCALLCLIENTLINKQUALITY_MODERATE"
+ "STPEGASUSCALLCLIENTLINKQUALITY_UNKNOWN"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_CLIENT_THROTTLED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_DATA_TASK_FAILURE"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_NETWORK_ERROR"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_ABORTED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_ALREADY_EXISTS"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_CANCELED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_DATA_LOSS"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_DEADLINE_EXCEEDED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_FAILED_PRECONDITION"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_INTERNAL"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_INVALID_ARGUMENT"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_NOT_FOUND"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_OUT_OF_RANGE"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_PERMISSION_DENIED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_RESOURCE_EXHAUSTED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_UNAUTHENTICATED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_UNAVAILABLE"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_UNIMPLEMENTED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_RPC_ERROR_UNKNOWN"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_SERVER_RESPONSE_ERROR"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_TASK_CANCELED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_UNKNOWN"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_BAD_URL"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_CANCELED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_CANNOT_FIND_HOST"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_DATA_NOT_ALLOWED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_DNS_LOOKUP_FAILED"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_HTTP_TOO_MANY_REDIRECTS"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_NETWORK_CONNECTION_LOST"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_NOT_CONNECTED_TO_INTERNET"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_REDIRECT_TO_NON_EXISTENT_LOCATION"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_RESOURCE_UNAVAILABLE"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_TIMED_OUT"
+ "STPEGASUSCALLCLIENTNETWORKFAILUREREASON_URL_ERROR_UNSUPPORTED_URL"
+ "STPEGASUSCALLCLIENTNETWORKINTERFACETYPE_CELLULAR"
+ "STPEGASUSCALLCLIENTNETWORKINTERFACETYPE_LOOPBACK"
+ "STPEGASUSCALLCLIENTNETWORKINTERFACETYPE_OTHER"
+ "STPEGASUSCALLCLIENTNETWORKINTERFACETYPE_UNKNOWN"
+ "STPEGASUSCALLCLIENTNETWORKINTERFACETYPE_WIFI"
+ "STPEGASUSCALLCLIENTNETWORKINTERFACETYPE_WIRED_ETHERNET"
+ "STPEGASUSCALLCLIENTNETWORKUNSATISFIEDREASON_CELLULAR_DENIED"
+ "STPEGASUSCALLCLIENTNETWORKUNSATISFIEDREASON_LOCAL_NETWORK_DENIED"
+ "STPEGASUSCALLCLIENTNETWORKUNSATISFIEDREASON_NOT_AVAILABLE"
+ "STPEGASUSCALLCLIENTNETWORKUNSATISFIEDREASON_UNKNOWN"
+ "STPEGASUSCALLCLIENTNETWORKUNSATISFIEDREASON_VPN_INACTIVE"
+ "STPEGASUSCALLCLIENTNETWORKUNSATISFIEDREASON_WIFI_DENIED"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_CHALLENGE_DATA_MISSING"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_CHALLENGE_FAILED"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_FEATURE_DISABLED"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_FETCHER_INIT_FAILED"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_FETCH_FAILED"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_INVALID_AUTHENTICATION"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_INVALID_CONFIG_DATA"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_INVALID_CONFIG_DATA_SIGN"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_INVALID_CONFIG_DATES"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_INVALID_PARAM"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_INVALID_REQUEST"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_INVALID_RESPONSE"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_INVALID_USER_TIER"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_IPC_FAILED"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_NETWORK_ERROR"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_PERMISSION_DENIED"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_RATE_LIMITED"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_SERVER_ERROR"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_TDM_FAILURE"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_TRANSPARENCY_FAILURE"
+ "STPEGASUSCALLCLIENTPATFETCHFAILUREREASON_UNKNOWN"
+ "STPEGASUSPHASEENGAGEMENTSTATE_COLD"
+ "STPEGASUSPHASEENGAGEMENTSTATE_FIRST_TIME_WARM"
+ "STPEGASUSPHASEENGAGEMENTSTATE_UNKNOWN"
+ "STPEGASUSPHASEENGAGEMENTSTATE_WARM"
+ "STPEGASUSPHASEENGAGEMENTSTATE_WARMING_UP"
+ "TCROUTINGDECISION_ROUTE_ODM"
+ "TCROUTINGDECISION_ROUTE_PCC"
+ "TCROUTINGDECISION_ROUTE_PEGASUS"
+ "TCROUTINGDECISION_UNKNOWN"
+ "TCUSERGROUNDINGSIGNAL_NONE"
+ "TCUSERGROUNDINGSIGNAL_STRONG"
+ "TCUSERGROUNDINGSIGNAL_UNKNOWN"
+ "TCUSERGROUNDINGSIGNAL_WEAK"
+ "TCUSERGROUNDINGWITHHELDREASON_DEVICE_LOCKED"
+ "TCUSERGROUNDINGWITHHELDREASON_EMPTY_INPUT"
+ "TCUSERGROUNDINGWITHHELDREASON_NONE"
+ "TCUSERGROUNDINGWITHHELDREASON_NO_VOCAB"
+ "TCUSERGROUNDINGWITHHELDREASON_UNKNOWN"
+ "TMSTURNTRAILINGSILENCETHRESHOLDTYPE_LONG_FORM"
+ "TMSTURNTRAILINGSILENCETHRESHOLDTYPE_MAX"
+ "TMSTURNTRAILINGSILENCETHRESHOLDTYPE_MIN"
+ "TMSTURNTRAILINGSILENCETHRESHOLDTYPE_NO_TRP_ARRIVAL"
+ "TMSTURNTRAILINGSILENCETHRESHOLDTYPE_UNKNOWN"
+ "UEILINKTYPE_WEBLINK"
+ "UEIREACHEDLASTLINE_FALSE"
+ "UEIREACHEDLASTLINE_TRUE"
+ "UEIREACHEDLASTLINE_UNKNOWN"
+ "UEIUSERFEEDBACKTYPE_NEGATIVE"
+ "UEIUSERFEEDBACKTYPE_POSITIVE"
+ "UEIUSERFEEDBACKTYPE_UNKNOWN"
+ "UEIWEBLINKCATEGORY_OTHER"
+ "UEIWEBLINKCATEGORY_PRODUCT"
+ "UEIWEBLINKCATEGORY_RESTAURANT"
+ "UEIWEBLINKCATEGORY_SERVICE"
+ "UEIWEBLINKCATEGORY_UNKNOWN"
+ "UEIWEBLINKOPENSOURCE_SEARCH_ALL"
+ "UEIWEBLINKOPENSOURCE_SINGLE_LINK"
+ "UEIWEBLINKOPENSOURCE_UNKNOWN"
+ "activeRuntimeAtRequestStart"
+ "activeRuntimeSwitchAttempted"
+ "alarmOrTimerFiringBoost"
+ "alternativesPresent"
+ "appIntegrationGates"
+ "appIntegrationSchemaSource"
+ "applicableWeightMilliunits"
+ "architectureUsed"
+ "asrRisk"
+ "attentionOverride"
+ "audioOrderDeviceCount"
+ "audioOrderPosition"
+ "averageTimeBetweenContentInMs"
+ "backingSource"
+ "bodyCharLength"
+ "cascadeDomainMetrics"
+ "cascadeItemType"
+ "cascadeSetCount"
+ "categoryScore"
+ "chunkCount"
+ "classifierOutcome"
+ "classifyContext"
+ "com.apple.aiml.siri.cpr.CPRClientEvent.CPRActiveRuntimeSwitchAttempted"
+ "com.apple.aiml.siri.cpr.CPRClientEvent.CPRArchitectureUsed"
+ "com.apple.aiml.siri.tc.TCClientEvent"
+ "com.apple.aiml.siri.tc.TCClientEvent.TCClassifyContext"
+ "com.apple.aiml.siri.tc.TCClientEvent.TCLoadContext"
+ "com.apple.aiml.siri.tc.TCClientEvent.TCUserGroundingContext"
+ "confMarginBucket"
+ "confidence"
+ "connectivity"
+ "contentEventCount"
+ "contentStreamingDurationInMs"
+ "contextFetch"
+ "criterionId"
+ "criterionResults"
+ "currentOwner"
+ "decisionLatencyInMs"
+ "descriptionCharLength"
+ "desiredOrchestrationMode"
+ "deviceAdjustmentBoost"
+ "deviceClass"
+ "deviceGroup"
+ "domainId"
+ "downloadedKilobytes"
+ "dropReason"
+ "droppedCount"
+ "drops"
+ "elapsedSinceActivationInMs"
+ "elapsedToForwardCompletedInMs"
+ "emptyResultReason"
+ "endOffsetMs"
+ "engagementState"
+ "entity"
+ "errorClass"
+ "errorCode"
+ "errorResults"
+ "essentialConstraints"
+ "eventStreamResultType"
+ "evidence"
+ "excludedScope"
+ "executorAppIntentMetrics"
+ "executorDurationInMs"
+ "executorModelDurationInMs"
+ "feedbackType"
+ "finalState"
+ "finalStateOffsetMs"
+ "firstChunkOffsetMs"
+ "fuzzyMatchScore"
+ "gate"
+ "gated"
+ "generableEntityArgumentCount"
+ "generalResults"
+ "goodness"
+ "goodnessScoreBoosts"
+ "grade"
+ "graderResult"
+ "graderType"
+ "hasVoiceTrigger"
+ "holdTimeOfASRResourceInMs"
+ "holdTimeOfAudioResourceInMs"
+ "holdTimeOfUnspecifiedResourceInMs"
+ "homeClauseCount"
+ "homeGraphSizeBucket"
+ "identityAggressors"
+ "inEarOverride"
+ "initialState"
+ "inputCharCount"
+ "inputEffortDecision"
+ "inputEntities"
+ "inputTokenBucketOdm"
+ "inputTokenBucketPcc"
+ "isConstrained"
+ "isConversationContinuation"
+ "isEligibleForHighConfidenceUserSession"
+ "isEnabled"
+ "isExpensive"
+ "isFinal"
+ "isGuest"
+ "isHomeGraphCached"
+ "isRecentlySeen"
+ "isScoreOverridden"
+ "isSearchAllOffered"
+ "isShadowMode"
+ "isUltraConstrained"
+ "isWaitBudgetExceeded"
+ "itemsEnumeratedCount"
+ "judged"
+ "latencyBucket"
+ "liftTimeBoost"
+ "linkQuality"
+ "loadContext"
+ "loadReason"
+ "longestTimeBetweenContentInMs"
+ "matchedField"
+ "mediaPlaybackActiveBoost"
+ "mediaPlaybackRecentPlaybackBoost"
+ "mediaRank"
+ "mergeOutcome"
+ "mergedItemCount"
+ "mergedRank"
+ "milestone"
+ "mode"
+ "nBestPhrases"
+ "nameCharLength"
+ "network"
+ "notJudgedReason"
+ "numEnrolledMembers"
+ "numIdentityTransitions"
+ "numInteractionsConsidered"
+ "numInteractionsGraded"
+ "numResultsReceived"
+ "odmThreshold"
+ "onscreenOrLiveContextPresent"
+ "onscreenOrLiveContextUsed"
+ "openSource"
+ "originalIfRequestId"
+ "originalIfSessionId"
+ "originalRequestId"
+ "outcomeCoverage"
+ "outputEffortDecision"
+ "outputTokenBucketOdm"
+ "outputTokenBucketPcc"
+ "parameterCount"
+ "parseOutcome"
+ "patFetch"
+ "pegasusCallClientMetrics"
+ "pegasusItemCount"
+ "pegasusThreshold"
+ "perceptionBoost"
+ "perceptionClassification"
+ "perceptionOverride"
+ "phase"
+ "phrasesWithChoice"
+ "plannerDurationInMs"
+ "plannerModelDurationInMs"
+ "plannerResolution"
+ "platformBoost"
+ "position"
+ "primaryInterfaceType"
+ "producer"
+ "productType"
+ "promptOrdinal"
+ "promptType"
+ "provenance"
+ "provider"
+ "qualifyingContent"
+ "qualityDecision"
+ "queryRewritten"
+ "raiseToWakeBoost"
+ "rawLoudness"
+ "reachedLastLine"
+ "recencyBoost"
+ "referenceKind"
+ "regrade"
+ "renderedCharLength"
+ "requestTypes"
+ "requestedDomain"
+ "requestedResourceType"
+ "requester"
+ "responseGenerationDurationInMs"
+ "responseGenerationModelDurationInMs"
+ "responseRelevancyJudgeInferenceMetadata"
+ "resultCount"
+ "resultOrdinal"
+ "resultType"
+ "retries"
+ "rootIfSessionId"
+ "rubricVersion"
+ "runId"
+ "runSampleProbability"
+ "safetyDurationInMs"
+ "safetyModelDurationInMs"
+ "samRequestId"
+ "sampleAgreement"
+ "samples"
+ "schemaKind"
+ "scoreLarge"
+ "scoreMedium"
+ "scoreOdm"
+ "scorePcc"
+ "scorePegasus"
+ "scoreSmall"
+ "searchTaggingResult"
+ "selectedHypothesisIndex"
+ "selectionOutcome"
+ "serverLatency"
+ "setup"
+ "speechGradingInferenceMetadata"
+ "startOffsetMs"
+ "stateAtSettlement"
+ "stream"
+ "stringMatchStrategy"
+ "strongThreshold"
+ "successResults"
+ "successfullyAcquired"
+ "supportedTask"
+ "tcId"
+ "thermalLevel"
+ "thin"
+ "thresholdLarge"
+ "thresholdMedium"
+ "thresholdSmall"
+ "tier"
+ "timeSinceLastSeenInSeconds"
+ "timeToFirstContentInMs"
+ "timeToResponseFinishInMs"
+ "timeToResponseStartInMs"
+ "tokenBucketScheme"
+ "topHypothesisConfBucket"
+ "topic"
+ "totalRequestDurationInMs"
+ "totalTokenBucketOdm"
+ "totalTokenBucketPcc"
+ "totalWeightMilliunits"
+ "trailingSilenceThresholdType"
+ "turnIds"
+ "unlockTimeBoost"
+ "unsatisfiedReason"
+ "url"
+ "userClassification"
+ "userGroundingContext"
+ "userGroundingNgramScores"
+ "userGroundingSignal"
+ "userIdentityClassification"
+ "verdict"
+ "wasAlsoReturnedByPegasus"
+ "wasForwarded"
+ "wasIdentityTransition"
+ "watchGestureBoost"
+ "watchLoudnessThresholdOverride"
+ "weakThreshold"
+ "weblinkCategory"
+ "weblinkMetadata"
+ "weblinks"
+ "withheldReason"
```
