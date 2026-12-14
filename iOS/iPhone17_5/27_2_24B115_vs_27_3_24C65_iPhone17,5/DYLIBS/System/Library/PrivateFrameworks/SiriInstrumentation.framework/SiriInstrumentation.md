## SiriInstrumentation

> `/System/Library/PrivateFrameworks/SiriInstrumentation.framework/SiriInstrumentation`

```diff

-3605.33.1.0.0
-  __TEXT.__text: 0xdf613c
-  __TEXT.__objc_methlist: 0x111c94
-  __TEXT.__const: 0x18fc4
-  __TEXT.__swift5_typeref: 0x2012
-  __TEXT.__cstring: 0x99424
-  __TEXT.__constg_swiftt: 0x84b8
+3610.17.1.0.0
+  __TEXT.__text: 0xe3a3d4
+  __TEXT.__objc_methlist: 0x116d4c
+  __TEXT.__const: 0x19d94
+  __TEXT.__swift5_typeref: 0x20fc
+  __TEXT.__cstring: 0x9dadc
+  __TEXT.__constg_swiftt: 0x8998
   __TEXT.__swift5_reflstr: 0x22d
   __TEXT.__swift5_fieldmd: 0x488
-  __TEXT.__swift5_builtin: 0x4d6c
+  __TEXT.__swift5_builtin: 0x5078
   __TEXT.__swift5_assocty: 0x150
-  __TEXT.__swift5_proto: 0x15b8
-  __TEXT.__swift5_types: 0xfd4
+  __TEXT.__swift5_proto: 0x165c
+  __TEXT.__swift5_types: 0x1070
   __TEXT.__oslogstring: 0x111
   __TEXT.__swift5_protos: 0x28
   __TEXT.__swift5_capture: 0x14
-  __TEXT.__unwind_info: 0x34bc0
-  __TEXT.__eh_frame: 0x4cf0
+  __TEXT.__unwind_info: 0x35bc0
+  __TEXT.__eh_frame: 0x4e08
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x400f8
-  __DATA_CONST.__objc_classlist: 0x6b28
+  __DATA_CONST.__const: 0x41be0
+  __DATA_CONST.__objc_classlist: 0x6cf0
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x30
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x44650
+  __DATA_CONST.__objc_selrefs: 0x45be8
   __DATA_CONST.__objc_protorefs: 0x10
-  __DATA_CONST.__objc_superrefs: 0x6ad8
-  __DATA_CONST.__got: 0x6c80
-  __AUTH_CONST.__const: 0x271f0
-  __AUTH_CONST.__cfstring: 0x83aa0
-  __AUTH_CONST.__objc_const: 0x1877b0
-  __AUTH_CONST.__objc_intobj: 0xd38
+  __DATA_CONST.__objc_superrefs: 0x6ca0
+  __DATA_CONST.__got: 0x6e48
+  __AUTH_CONST.__const: 0x27b90
+  __AUTH_CONST.__cfstring: 0x86ee0
+  __AUTH_CONST.__objc_const: 0x18e530
+  __AUTH_CONST.__objc_intobj: 0xd68
   __AUTH_CONST.__auth_got: 0x9c8
-  __AUTH.__objc_data: 0x140
-  __DATA.__objc_ivar: 0x1337c
-  __DATA.__data: 0x3570
-  __DATA.__bss: 0x20d00
+  __AUTH.__objc_data: 0x1310
+  __DATA.__objc_ivar: 0x138dc
+  __DATA.__data: 0x36e8
+  __DATA.__bss: 0x22080
   __DATA.__common: 0x38
   __DATA_DIRTY.__objc_data: 0x430c0
   __DATA_DIRTY.__data: 0x518

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  Functions: 96883
-  Symbols:   135706
-  CStrings:  18007
+  Functions: 98705
+  Symbols:   138164
+  CStrings:  18453
 
Symbols:
+ -[APCTSchemaAPCTClientEvent deleteOdmDevicePressureGateEvaluated]
+ -[APCTSchemaAPCTClientEvent hasOdmDevicePressureGateEvaluated]
+ -[APCTSchemaAPCTClientEvent odmDevicePressureGateEvaluated]
+ -[APCTSchemaAPCTClientEvent setHasOdmDevicePressureGateEvaluated:]
+ -[APCTSchemaAPCTClientEvent setOdmDevicePressureGateEvaluated:]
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
+ -[APCTSchemaAPCTRuntimeEnded agentPassReason]
+ -[APCTSchemaAPCTRuntimeEnded deleteAgentPassReason]
+ -[APCTSchemaAPCTRuntimeEnded hasAgentPassReason]
+ -[APCTSchemaAPCTRuntimeEnded setAgentPassReason:]
+ -[APCTSchemaAPCTRuntimeEnded setHasAgentPassReason:]
+ -[APCTSchemaAPCTRuntimeStartedOrChanged agentMode]
+ -[APCTSchemaAPCTRuntimeStartedOrChanged deleteAgentMode]
+ -[APCTSchemaAPCTRuntimeStartedOrChanged deleteOdmDevicePressureSignals]
+ -[APCTSchemaAPCTRuntimeStartedOrChanged hasAgentMode]
+ -[APCTSchemaAPCTRuntimeStartedOrChanged hasOdmDevicePressureSignals]
+ -[APCTSchemaAPCTRuntimeStartedOrChanged odmDevicePressureSignals]
+ -[APCTSchemaAPCTRuntimeStartedOrChanged setAgentMode:]
+ -[APCTSchemaAPCTRuntimeStartedOrChanged setHasAgentMode:]
+ -[APCTSchemaAPCTRuntimeStartedOrChanged setHasOdmDevicePressureSignals:]
+ -[APCTSchemaAPCTRuntimeStartedOrChanged setOdmDevicePressureSignals:]
+ -[CDASchemaCDAClientEvent deleteDeviceSelectionDecisionMade]
+ -[CDASchemaCDAClientEvent deviceSelectionDecisionMade]
+ -[CDASchemaCDAClientEvent hasDeviceSelectionDecisionMade]
+ -[CDASchemaCDAClientEvent setDeviceSelectionDecisionMade:]
+ -[CDASchemaCDAClientEvent setHasDeviceSelectionDecisionMade:]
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
+ -[CDASchemaCDAElectionDecisionMade confidence]
+ -[CDASchemaCDAElectionDecisionMade deleteConfidence]
+ -[CDASchemaCDAElectionDecisionMade hasConfidence]
+ -[CDASchemaCDAElectionDecisionMade setConfidence:]
+ -[CDASchemaCDAElectionDecisionMade setHasConfidence:]
+ -[CHSchemaCHGraderResult deleteResponseRelevancyJudgeInferenceMetadata]
+ -[CHSchemaCHGraderResult hasResponseRelevancyJudgeInferenceMetadata]
+ -[CHSchemaCHGraderResult responseRelevancyJudgeInferenceMetadata]
+ -[CHSchemaCHGraderResult setHasResponseRelevancyJudgeInferenceMetadata:]
+ -[CHSchemaCHGraderResult setResponseRelevancyJudgeInferenceMetadata:]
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
+ -[CHSchemaCHSpeechCriterionResult deleteEvidence]
+ -[CHSchemaCHSpeechCriterionResult evidence]
+ -[CHSchemaCHSpeechCriterionResult hasEvidence]
+ -[CHSchemaCHSpeechCriterionResult setEvidence:]
+ -[CHSchemaCHSpeechCriterionResult setHasEvidence:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata alternativesPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata backingSource]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteAlternativesPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteBackingSource]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteOnscreenOrLiveContextPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deleteOnscreenOrLiveContextUsed]
+ -[CHSchemaCHSpeechGradingInferenceMetadata deletePlannerResolution]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasAlternativesPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasBackingSource]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasOnscreenOrLiveContextPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasOnscreenOrLiveContextUsed]
+ -[CHSchemaCHSpeechGradingInferenceMetadata hasPlannerResolution]
+ -[CHSchemaCHSpeechGradingInferenceMetadata onscreenOrLiveContextPresent]
+ -[CHSchemaCHSpeechGradingInferenceMetadata onscreenOrLiveContextUsed]
+ -[CHSchemaCHSpeechGradingInferenceMetadata plannerResolution]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setAlternativesPresent:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setBackingSource:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasAlternativesPresent:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasBackingSource:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasOnscreenOrLiveContextPresent:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasOnscreenOrLiveContextUsed:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setHasPlannerResolution:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setOnscreenOrLiveContextPresent:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setOnscreenOrLiveContextUsed:]
+ -[CHSchemaCHSpeechGradingInferenceMetadata setPlannerResolution:]
+ -[FTDAudioSchemaFTDAudioToolInvoked contentSource]
+ -[FTDAudioSchemaFTDAudioToolInvoked deleteContentSource]
+ -[FTDAudioSchemaFTDAudioToolInvoked hasContentSource]
+ -[FTDAudioSchemaFTDAudioToolInvoked setContentSource:]
+ -[FTDAudioSchemaFTDAudioToolInvoked setHasContentSource:]
+ -[MHSchemaMHClientEvent deleteMutexRequested]
+ -[MHSchemaMHClientEvent hasMutexRequested]
+ -[MHSchemaMHClientEvent mutexRequested]
+ -[MHSchemaMHClientEvent setHasMutexRequested:]
+ -[MHSchemaMHClientEvent setMutexRequested:]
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
+ -[ODDSiriSchemaODDAssistantLLMSiriDigest addTurnIds:]
+ -[ODDSiriSchemaODDAssistantLLMSiriDigest clearTurnIds]
+ -[ODDSiriSchemaODDAssistantLLMSiriDigest deleteTurnIds]
+ -[ODDSiriSchemaODDAssistantLLMSiriDigest setTurnIds:]
+ -[ODDSiriSchemaODDAssistantLLMSiriDigest turnIdsAtIndex:]
+ -[ODDSiriSchemaODDAssistantLLMSiriDigest turnIdsCount]
+ -[ODDSiriSchemaODDAssistantLLMSiriDigest turnIds]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest addTurnIds:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest clearTurnIds]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest deleteTurnIds]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest setTurnIds:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest turnIdsAtIndex:]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest turnIdsCount]
+ -[ODDSiriSchemaODDAssistantSiriExtensionsDigest turnIds]
+ -[ODDSiriSchemaODDGeneralProperties deleteSearchDataOptOutState]
+ -[ODDSiriSchemaODDGeneralProperties hasSearchDataOptOutState]
+ -[ODDSiriSchemaODDGeneralProperties searchDataOptOutState]
+ -[ODDSiriSchemaODDGeneralProperties setHasSearchDataOptOutState:]
+ -[ODDSiriSchemaODDGeneralProperties setSearchDataOptOutState:]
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
+ -[ORCHSchemaORCHRequestStarted deleteEmergencyModeCause]
+ -[ORCHSchemaORCHRequestStarted emergencyModeCause]
+ -[ORCHSchemaORCHRequestStarted hasEmergencyModeCause]
+ -[ORCHSchemaORCHRequestStarted setEmergencyModeCause:]
+ -[ORCHSchemaORCHRequestStarted setHasEmergencyModeCause:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteIsEligibleForHighConfidenceUserSession]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteIsFinal]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteIsScoreOverridden]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived deleteTimeSinceLastSeenInSeconds]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasIsEligibleForHighConfidenceUserSession]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasIsFinal]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasIsScoreOverridden]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived hasTimeSinceLastSeenInSeconds]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived isEligibleForHighConfidenceUserSession]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived isFinal]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived isScoreOverridden]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasIsEligibleForHighConfidenceUserSession:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasIsFinal:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasIsScoreOverridden:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setHasTimeSinceLastSeenInSeconds:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setIsEligibleForHighConfidenceUserSession:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setIsFinal:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setIsScoreOverridden:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived setTimeSinceLastSeenInSeconds:]
+ -[ORCHSchemaORCHSpeakerIdentificationResultReceived timeSinceLastSeenInSeconds]
+ -[PLANNERSchemaPLANNERClientEvent deletePccRoutingContext]
+ -[PLANNERSchemaPLANNERClientEvent deletePccRoutingModelLoadContext]
+ -[PLANNERSchemaPLANNERClientEvent deletePccRoutingOfflineContext]
+ -[PLANNERSchemaPLANNERClientEvent deletePccRoutingSkipped]
+ -[PLANNERSchemaPLANNERClientEvent hasPccRoutingContext]
+ -[PLANNERSchemaPLANNERClientEvent hasPccRoutingModelLoadContext]
+ -[PLANNERSchemaPLANNERClientEvent hasPccRoutingOfflineContext]
+ -[PLANNERSchemaPLANNERClientEvent hasPccRoutingSkipped]
+ -[PLANNERSchemaPLANNERClientEvent pccRoutingContext]
+ -[PLANNERSchemaPLANNERClientEvent pccRoutingModelLoadContext]
+ -[PLANNERSchemaPLANNERClientEvent pccRoutingOfflineContext]
+ -[PLANNERSchemaPLANNERClientEvent pccRoutingSkipped]
+ -[PLANNERSchemaPLANNERClientEvent setHasPccRoutingContext:]
+ -[PLANNERSchemaPLANNERClientEvent setHasPccRoutingModelLoadContext:]
+ -[PLANNERSchemaPLANNERClientEvent setHasPccRoutingOfflineContext:]
+ -[PLANNERSchemaPLANNERClientEvent setHasPccRoutingSkipped:]
+ -[PLANNERSchemaPLANNERClientEvent setPccRoutingContext:]
+ -[PLANNERSchemaPLANNERClientEvent setPccRoutingModelLoadContext:]
+ -[PLANNERSchemaPLANNERClientEvent setPccRoutingOfflineContext:]
+ -[PLANNERSchemaPLANNERClientEvent setPccRoutingSkipped:]
+ -[PLANNERSchemaPLANNERClientEvent(IsolationLevel) clockIsolationLevel]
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
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded addDirectResponseReferences:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded clearDirectResponseReferences]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded deleteDirectResponseReferences]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded deleteThoughtTokenCount]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded directResponseReferencesAtIndex:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded directResponseReferencesCount]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded directResponseReferences]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded hasThoughtTokenCount]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded setDirectResponseReferences:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded setHasThoughtTokenCount:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded setThoughtTokenCount:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceEnded thoughtTokenCount]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted addListedAppIntegrationApps:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted addListedAppIntegrationTools:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted addListedAppSkills:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted addLoadedAppIntegrationTools:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted clearListedAppIntegrationApps]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted clearListedAppIntegrationTools]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted clearListedAppSkills]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted clearLoadedAppIntegrationTools]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted deleteListedAppIntegrationApps]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted deleteListedAppIntegrationTools]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted deleteListedAppSkills]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted deleteLoadedAppIntegrationTools]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted listedAppIntegrationAppsAtIndex:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted listedAppIntegrationAppsCount]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted listedAppIntegrationApps]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted listedAppIntegrationToolsAtIndex:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted listedAppIntegrationToolsCount]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted listedAppIntegrationTools]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted listedAppSkillsAtIndex:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted listedAppSkillsCount]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted listedAppSkills]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted loadedAppIntegrationToolsAtIndex:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted loadedAppIntegrationToolsCount]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted loadedAppIntegrationTools]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted setListedAppIntegrationApps:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted setListedAppIntegrationTools:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted setListedAppSkills:]
+ -[PLANNERSchemaPLANNERPlanningModelInferenceStarted setLoadedAppIntegrationTools:]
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
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef deleteRenderedCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef deleteSchemaKind]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef hasRenderedCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef hasSchemaKind]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef renderedCharLength]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef schemaKind]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef setHasRenderedCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef setHasSchemaKind:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef setRenderedCharLength:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSEntityRef setSchemaKind:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult addErrors:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult clearErrors]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult deleteErrors]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult errorsAtIndex:]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult errorsCount]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult errors]
+ -[PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult setErrors:]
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
+ -[RESPONSETOOLSSchemaRESPONSETOOLSClientEvent deleteSearchTagEvaluated]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSClientEvent hasSearchTagEvaluated]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSClientEvent searchTagEvaluated]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSClientEvent setHasSearchTagEvaluated:]
+ -[RESPONSETOOLSSchemaRESPONSETOOLSClientEvent setSearchTagEvaluated:]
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
+ -[SISchemaClientEvent deleteUeiUserFeedbackProvided]
+ -[SISchemaClientEvent deleteUeiWeblinksDisplayed]
+ -[SISchemaClientEvent hasUeiUserFeedbackProvided]
+ -[SISchemaClientEvent hasUeiWeblinksDisplayed]
+ -[SISchemaClientEvent setHasUeiUserFeedbackProvided:]
+ -[SISchemaClientEvent setHasUeiWeblinksDisplayed:]
+ -[SISchemaClientEvent setUeiUserFeedbackProvided:]
+ -[SISchemaClientEvent setUeiWeblinksDisplayed:]
+ -[SISchemaClientEvent ueiUserFeedbackProvided]
+ -[SISchemaClientEvent ueiWeblinksDisplayed]
+ -[SISchemaFreeFormText addEvaluationTexts:]
+ -[SISchemaFreeFormText clearEvaluationTexts]
+ -[SISchemaFreeFormText deleteEvaluationTexts]
+ -[SISchemaFreeFormText evaluationTextsAtIndex:]
+ -[SISchemaFreeFormText evaluationTextsCount]
+ -[SISchemaFreeFormText evaluationTexts]
+ -[SISchemaFreeFormText setEvaluationTexts:]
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
+ -[STSchemaSTEvent deleteStHomeKitHomeGraphLoadContext]
+ -[STSchemaSTEvent deleteStHomeKitSearchContext]
+ -[STSchemaSTEvent hasStHomeKitHomeGraphLoadContext]
+ -[STSchemaSTEvent hasStHomeKitSearchContext]
+ -[STSchemaSTEvent setHasStHomeKitHomeGraphLoadContext:]
+ -[STSchemaSTEvent setHasStHomeKitSearchContext:]
+ -[STSchemaSTEvent setStHomeKitHomeGraphLoadContext:]
+ -[STSchemaSTEvent setStHomeKitSearchContext:]
+ -[STSchemaSTEvent stHomeKitHomeGraphLoadContext]
+ -[STSchemaSTEvent stHomeKitSearchContext]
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
+ -[STSchemaSTGlobalSearchRequestEnded deletePegasusCallClientMetrics]
+ -[STSchemaSTGlobalSearchRequestEnded hasPegasusCallClientMetrics]
+ -[STSchemaSTGlobalSearchRequestEnded pegasusCallClientMetrics]
+ -[STSchemaSTGlobalSearchRequestEnded setHasPegasusCallClientMetrics:]
+ -[STSchemaSTGlobalSearchRequestEnded setPegasusCallClientMetrics:]
+ -[STSchemaSTGlobalSearchRequestFailed deletePegasusCallClientMetrics]
+ -[STSchemaSTGlobalSearchRequestFailed hasPegasusCallClientMetrics]
+ -[STSchemaSTGlobalSearchRequestFailed pegasusCallClientMetrics]
+ -[STSchemaSTGlobalSearchRequestFailed setHasPegasusCallClientMetrics:]
+ -[STSchemaSTGlobalSearchRequestFailed setPegasusCallClientMetrics:]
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
+ -[TCSchemaTCClientEvent deleteUserGroundingContext]
+ -[TCSchemaTCClientEvent hasUserGroundingContext]
+ -[TCSchemaTCClientEvent setHasUserGroundingContext:]
+ -[TCSchemaTCClientEvent setUserGroundingContext:]
+ -[TCSchemaTCClientEvent userGroundingContext]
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
+ _OBJC_CLASS_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ _OBJC_CLASS_$_MHSchemaMHMutexRequested
+ _OBJC_CLASS_$_ORCHSchemaORCHEmergencyModeCause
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
+ _OBJC_CLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ _OBJC_CLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ _OBJC_CLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ _OBJC_CLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ _OBJC_CLASS_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ _OBJC_CLASS_$_SISchemaUEIDisplayedWeblink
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
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientConnectivity
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientContextFetch
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientMetrics
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientNetwork
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientNetworkState
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientNetworkStream
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientPatFetch
+ _OBJC_CLASS_$_STSchemaSTPegasusCallClientSetup
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingCanceled
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingContext
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingEnded
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingFailed
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingScore
+ _OBJC_CLASS_$_TCSchemaTCUserGroundingStarted
+ _OBJC_IVAR_$_APCTSchemaAPCTClientEvent._hasOdmDevicePressureGateEvaluated
+ _OBJC_IVAR_$_APCTSchemaAPCTClientEvent._odmDevicePressureGateEvaluated
+ _OBJC_IVAR_$_APCTSchemaAPCTODMDevicePressureGateEvaluated._has
+ _OBJC_IVAR_$_APCTSchemaAPCTODMDevicePressureGateEvaluated._outcome
+ _OBJC_IVAR_$_APCTSchemaAPCTODMDevicePressureGateEvaluated._thermalLevel
+ _OBJC_IVAR_$_APCTSchemaAPCTODMDevicePressureSignals._has
+ _OBJC_IVAR_$_APCTSchemaAPCTODMDevicePressureSignals._thermalLevel
+ _OBJC_IVAR_$_APCTSchemaAPCTRuntimeEnded._agentPassReason
+ _OBJC_IVAR_$_APCTSchemaAPCTRuntimeStartedOrChanged._agentMode
+ _OBJC_IVAR_$_APCTSchemaAPCTRuntimeStartedOrChanged._hasOdmDevicePressureSignals
+ _OBJC_IVAR_$_APCTSchemaAPCTRuntimeStartedOrChanged._odmDevicePressureSignals
+ _OBJC_IVAR_$_CDASchemaCDAClientEvent._deviceSelectionDecisionMade
+ _OBJC_IVAR_$_CDASchemaCDAClientEvent._hasDeviceSelectionDecisionMade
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
+ _OBJC_IVAR_$_CDASchemaCDAElectionDecisionMade._confidence
+ _OBJC_IVAR_$_CHSchemaCHGraderResult._hasResponseRelevancyJudgeInferenceMetadata
+ _OBJC_IVAR_$_CHSchemaCHGraderResult._responseRelevancyJudgeInferenceMetadata
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._essentialConstraints
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._grade
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._has
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._outcomeCoverage
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._qualifyingContent
+ _OBJC_IVAR_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata._supportedTask
+ _OBJC_IVAR_$_CHSchemaCHSpeechCriterionResult._evidence
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._alternativesPresent
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._backingSource
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._onscreenOrLiveContextPresent
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._onscreenOrLiveContextUsed
+ _OBJC_IVAR_$_CHSchemaCHSpeechGradingInferenceMetadata._plannerResolution
+ _OBJC_IVAR_$_FTDAudioSchemaFTDAudioToolInvoked._contentSource
+ _OBJC_IVAR_$_FTDAudioSchemaFTDAudioToolInvoked._has
+ _OBJC_IVAR_$_MHSchemaMHClientEvent._hasMutexRequested
+ _OBJC_IVAR_$_MHSchemaMHClientEvent._mutexRequested
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._currentOwner
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._has
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._holdTimeOfASRResourceInMs
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._holdTimeOfAudioResourceInMs
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._holdTimeOfUnspecifiedResourceInMs
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._requestedResourceType
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._requester
+ _OBJC_IVAR_$_MHSchemaMHMutexRequested._successfullyAcquired
+ _OBJC_IVAR_$_ODDSiriSchemaODDAssistantLLMSiriDigest._turnIds
+ _OBJC_IVAR_$_ODDSiriSchemaODDAssistantSiriExtensionsDigest._turnIds
+ _OBJC_IVAR_$_ODDSiriSchemaODDGeneralProperties._searchDataOptOutState
+ _OBJC_IVAR_$_ORCHSchemaORCHEmergencyModeCause._desiredOrchestrationMode
+ _OBJC_IVAR_$_ORCHSchemaORCHEmergencyModeCause._has
+ _OBJC_IVAR_$_ORCHSchemaORCHEmergencyModeCause._missingAssets
+ _OBJC_IVAR_$_ORCHSchemaORCHRequestStarted._emergencyModeCause
+ _OBJC_IVAR_$_ORCHSchemaORCHRequestStarted._hasEmergencyModeCause
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._isEligibleForHighConfidenceUserSession
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._isFinal
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._isScoreOverridden
+ _OBJC_IVAR_$_ORCHSchemaORCHSpeakerIdentificationResultReceived._timeSinceLastSeenInSeconds
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERClientEvent._hasPccRoutingContext
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERClientEvent._hasPccRoutingModelLoadContext
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERClientEvent._hasPccRoutingOfflineContext
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERClientEvent._hasPccRoutingSkipped
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERClientEvent._pccRoutingContext
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERClientEvent._pccRoutingModelLoadContext
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERClientEvent._pccRoutingOfflineContext
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERClientEvent._pccRoutingSkipped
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
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPlanningModelInferenceEnded._directResponseReferences
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPlanningModelInferenceEnded._thoughtTokenCount
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPlanningModelInferenceStarted._listedAppIntegrationApps
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPlanningModelInferenceStarted._listedAppIntegrationTools
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPlanningModelInferenceStarted._listedAppSkills
+ _OBJC_IVAR_$_PLANNERSchemaPLANNERPlanningModelInferenceStarted._loadedAppIntegrationTools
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
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSEntityRef._renderedCharLength
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSEntityRef._schemaKind
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionErrorResult._errors
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted._appIntegrationGates
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted._appIntegrationSchemaSource
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted._generableEntityArgumentCount
+ _OBJC_IVAR_$_PLANNERTOOLSSchemaPLANNERTOOLSExecutionStarted._inputEntities
+ _OBJC_IVAR_$_RESPONSETOOLSSchemaRESPONSETOOLSClientEvent._hasSearchTagEvaluated
+ _OBJC_IVAR_$_RESPONSETOOLSSchemaRESPONSETOOLSClientEvent._searchTagEvaluated
+ _OBJC_IVAR_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated._has
+ _OBJC_IVAR_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated._hasSamRequestId
+ _OBJC_IVAR_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated._samRequestId
+ _OBJC_IVAR_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated._searchTaggingResult
+ _OBJC_IVAR_$_SISchemaClientEvent._hasUeiUserFeedbackProvided
+ _OBJC_IVAR_$_SISchemaClientEvent._hasUeiWeblinksDisplayed
+ _OBJC_IVAR_$_SISchemaClientEvent._ueiUserFeedbackProvided
+ _OBJC_IVAR_$_SISchemaClientEvent._ueiWeblinksDisplayed
+ _OBJC_IVAR_$_SISchemaFreeFormText._evaluationTexts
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
+ _OBJC_IVAR_$_SISchemaUEIUserFeedbackProvided._feedbackType
+ _OBJC_IVAR_$_SISchemaUEIUserFeedbackProvided._has
+ _OBJC_IVAR_$_SISchemaUEIWeblinkMetadata._has
+ _OBJC_IVAR_$_SISchemaUEIWeblinkMetadata._openSource
+ _OBJC_IVAR_$_SISchemaUEIWeblinkMetadata._position
+ _OBJC_IVAR_$_SISchemaUEIWeblinksDisplayed._has
+ _OBJC_IVAR_$_SISchemaUEIWeblinksDisplayed._isSearchAllOffered
+ _OBJC_IVAR_$_SISchemaUEIWeblinksDisplayed._weblinkCategory
+ _OBJC_IVAR_$_SISchemaUEIWeblinksDisplayed._weblinks
+ _OBJC_IVAR_$_STSchemaSTEvent._hasStHomeKitHomeGraphLoadContext
+ _OBJC_IVAR_$_STSchemaSTEvent._hasStHomeKitSearchContext
+ _OBJC_IVAR_$_STSchemaSTEvent._stHomeKitHomeGraphLoadContext
+ _OBJC_IVAR_$_STSchemaSTEvent._stHomeKitSearchContext
+ _OBJC_IVAR_$_STSchemaSTGlobalBatchSearchRequestEnded._hasPegasusCallClientMetrics
+ _OBJC_IVAR_$_STSchemaSTGlobalBatchSearchRequestEnded._pegasusCallClientMetrics
+ _OBJC_IVAR_$_STSchemaSTGlobalBatchSearchRequestFailed._hasPegasusCallClientMetrics
+ _OBJC_IVAR_$_STSchemaSTGlobalBatchSearchRequestFailed._pegasusCallClientMetrics
+ _OBJC_IVAR_$_STSchemaSTGlobalSearchRequestEnded._hasPegasusCallClientMetrics
+ _OBJC_IVAR_$_STSchemaSTGlobalSearchRequestEnded._pegasusCallClientMetrics
+ _OBJC_IVAR_$_STSchemaSTGlobalSearchRequestFailed._hasPegasusCallClientMetrics
+ _OBJC_IVAR_$_STSchemaSTGlobalSearchRequestFailed._pegasusCallClientMetrics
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
+ _OBJC_IVAR_$_TCSchemaTCClientEvent._hasUserGroundingContext
+ _OBJC_IVAR_$_TCSchemaTCClientEvent._userGroundingContext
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
+ _OBJC_METACLASS_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ _OBJC_METACLASS_$_MHSchemaMHMutexRequested
+ _OBJC_METACLASS_$_ORCHSchemaORCHEmergencyModeCause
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
+ _OBJC_METACLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ _OBJC_METACLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ _OBJC_METACLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ _OBJC_METACLASS_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ _OBJC_METACLASS_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ _OBJC_METACLASS_$_SISchemaUEIDisplayedWeblink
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
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientConnectivity
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientContextFetch
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientMetrics
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientNetwork
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientNetworkState
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientNetworkStream
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientPatFetch
+ _OBJC_METACLASS_$_STSchemaSTPegasusCallClientSetup
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingCanceled
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingContext
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingEnded
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingFailed
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingScore
+ _OBJC_METACLASS_$_TCSchemaTCUserGroundingStarted
+ _OUTLINED_FUNCTION_167
+ __OBJC_$_CLASS_METHODS_PLANNERSchemaPLANNERClientEvent(InstrumentationAdditions|Component|InnerEventContainer|IsolationLevel)
+ __OBJC_$_INSTANCE_METHODS_APCTSchemaAPCTODMDevicePressureGateEvaluated
+ __OBJC_$_INSTANCE_METHODS_APCTSchemaAPCTODMDevicePressureSignals
+ __OBJC_$_INSTANCE_METHODS_CDASchemaCDADeviceSelectionDecisionMade
+ __OBJC_$_INSTANCE_METHODS_CDASchemaCDADeviceSelectionScoreBoosts
+ __OBJC_$_INSTANCE_METHODS_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ __OBJC_$_INSTANCE_METHODS_MHSchemaMHMutexRequested
+ __OBJC_$_INSTANCE_METHODS_ORCHSchemaORCHEmergencyModeCause
+ __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERClientEvent(InstrumentationAdditions|Component|InnerEventContainer|IsolationLevel)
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
+ __OBJC_$_INSTANCE_METHODS_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ __OBJC_$_INSTANCE_METHODS_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ __OBJC_$_INSTANCE_METHODS_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ __OBJC_$_INSTANCE_METHODS_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ __OBJC_$_INSTANCE_METHODS_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ __OBJC_$_INSTANCE_METHODS_SISchemaUEIDisplayedWeblink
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
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientConnectivity
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientContextFetch
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientMetrics
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientNetwork
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientNetworkState
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientNetworkStream
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientPatFetch
+ __OBJC_$_INSTANCE_METHODS_STSchemaSTPegasusCallClientSetup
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
+ __OBJC_$_INSTANCE_VARIABLES_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ __OBJC_$_INSTANCE_VARIABLES_MHSchemaMHMutexRequested
+ __OBJC_$_INSTANCE_VARIABLES_ORCHSchemaORCHEmergencyModeCause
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
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ __OBJC_$_INSTANCE_VARIABLES_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ __OBJC_$_INSTANCE_VARIABLES_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ __OBJC_$_INSTANCE_VARIABLES_SISchemaUEIDisplayedWeblink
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
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientConnectivity
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientContextFetch
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientMetrics
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientNetwork
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientNetworkState
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientNetworkStream
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientPatFetch
+ __OBJC_$_INSTANCE_VARIABLES_STSchemaSTPegasusCallClientSetup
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
+ __OBJC_$_PROP_LIST_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ __OBJC_$_PROP_LIST_MHSchemaMHMutexRequested
+ __OBJC_$_PROP_LIST_ORCHSchemaORCHEmergencyModeCause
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
+ __OBJC_$_PROP_LIST_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ __OBJC_$_PROP_LIST_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ __OBJC_$_PROP_LIST_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ __OBJC_$_PROP_LIST_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ __OBJC_$_PROP_LIST_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ __OBJC_$_PROP_LIST_SISchemaUEIDisplayedWeblink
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
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientConnectivity
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientContextFetch
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientMetrics
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientNetwork
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientNetworkState
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientNetworkStream
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientPatFetch
+ __OBJC_$_PROP_LIST_STSchemaSTPegasusCallClientSetup
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingCanceled
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingContext
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingEnded
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingFailed
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingScore
+ __OBJC_$_PROP_LIST_TCSchemaTCUserGroundingStarted
+ __OBJC_CLASS_PROTOCOLS_$_PLANNERSchemaPLANNERClientEvent(InstrumentationAdditions|Component|InnerEventContainer|IsolationLevel)
+ __OBJC_CLASS_RO_$_APCTSchemaAPCTODMDevicePressureGateEvaluated
+ __OBJC_CLASS_RO_$_APCTSchemaAPCTODMDevicePressureSignals
+ __OBJC_CLASS_RO_$_CDASchemaCDADeviceSelectionDecisionMade
+ __OBJC_CLASS_RO_$_CDASchemaCDADeviceSelectionScoreBoosts
+ __OBJC_CLASS_RO_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ __OBJC_CLASS_RO_$_MHSchemaMHMutexRequested
+ __OBJC_CLASS_RO_$_ORCHSchemaORCHEmergencyModeCause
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
+ __OBJC_CLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ __OBJC_CLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ __OBJC_CLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ __OBJC_CLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ __OBJC_CLASS_RO_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ __OBJC_CLASS_RO_$_SISchemaUEIDisplayedWeblink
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
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientConnectivity
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientContextFetch
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientMetrics
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientNetwork
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientNetworkState
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientNetworkStream
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientPatFetch
+ __OBJC_CLASS_RO_$_STSchemaSTPegasusCallClientSetup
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
+ __OBJC_METACLASS_RO_$_CHSchemaCHResponseRelevancyJudgeInferenceMetadata
+ __OBJC_METACLASS_RO_$_MHSchemaMHMutexRequested
+ __OBJC_METACLASS_RO_$_ORCHSchemaORCHEmergencyModeCause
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
+ __OBJC_METACLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationAppInfo
+ __OBJC_METACLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDrop
+ __OBJC_METACLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationTool
+ __OBJC_METACLASS_RO_$_PLANNERTOOLSSchemaPLANNERTOOLSAppSkill
+ __OBJC_METACLASS_RO_$_RESPONSETOOLSSchemaRESPONSETOOLSSearchTagEvaluated
+ __OBJC_METACLASS_RO_$_SISchemaUEIDisplayedWeblink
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
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientConnectivity
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientContextFetch
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientMetrics
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientNetwork
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientNetworkState
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientNetworkStream
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientPatFetch
+ __OBJC_METACLASS_RO_$_STSchemaSTPegasusCallClientSetup
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingCanceled
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingContext
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingEnded
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingFailed
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingScore
+ __OBJC_METACLASS_RO_$_TCSchemaTCUserGroundingStarted
+ _symbolic _____ So23APCTSchemaAPCTAgentModeV
+ _symbolic _____ So26SISchemaUEIWeblinkCategoryV
+ _symbolic _____ So27MHSchemaMHRequestMutexOwnerV
+ _symbolic _____ So27SISchemaUEIUserFeedbackTypeV
+ _symbolic _____ So28SISchemaUEIWeblinkOpenSourceV
+ _symbolic _____ So29APCTSchemaAPCTAgentPassReasonV
+ _symbolic _____ So29CHSchemaCHSpeechBackingSourceV
+ _symbolic _____ So29TCSchemaTCUserGroundingSignalV
+ _symbolic _____ So31CHSchemaCHSpeechGradingEvidenceV
+ _symbolic _____ So32CHSchemaCHResponseRelevancyGradeV
+ _symbolic _____ So33CHSchemaCHSpeechPlannerResolutionV
+ _symbolic _____ So33STSchemaSTHomeKitSearchEntityTypeV
+ _symbolic _____ So34CDASchemaCDADeviceSelectionOutcomeV
+ _symbolic _____ So34MHSchemaMHRequestMutexResourceTypeV
+ _symbolic _____ So34STSchemaSTHomeKitSearchRequestTypeV
+ _symbolic _____ So36STSchemaSTHomeKitHomeGraphLoadReasonV
+ _symbolic _____ So36STSchemaSTHomeKitHomeGraphSizeBucketV
+ _symbolic _____ So37STSchemaSTPegasusPhaseEngagementStateV
+ _symbolic _____ So37TCSchemaTCUserGroundingWithheldReasonV
+ _symbolic _____ So38PLANNERSchemaPLANNERPCCRoutingProducerV
+ _symbolic _____ So38STSchemaSTPegasusCallClientLinkQualityV
+ _symbolic _____ So39CHSchemaCHResponseRelevancyCheckVerdictV
+ _symbolic _____ So39PLANNERSchemaPLANNERPCCRoutingModelTierV
+ _symbolic _____ So40PLANNERSchemaPLANNERPCCRoutingSkipReasonV
+ _symbolic _____ So40STSchemaSTHomeKitSearchEmptyResultReasonV
+ _symbolic _____ So42APCTSchemaAPCTODMDevicePressureGateOutcomeV
+ _symbolic _____ So45STSchemaSTPegasusCallClientConnectivityStatusV
+ _symbolic _____ So46PLANNERTOOLSSchemaPLANNERTOOLSEntitySchemaKindV
+ _symbolic _____ So47PLANNERSchemaPLANNERDirectResponseReferenceKindV
+ _symbolic _____ So47STSchemaSTPegasusCallClientNetworkFailureReasonV
+ _symbolic _____ So47STSchemaSTPegasusCallClientNetworkInterfaceTypeV
+ _symbolic _____ So48PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationGateV
+ _symbolic _____ So48STSchemaSTPegasusCallClientPatFetchFailureReasonV
+ _symbolic _____ So48TMSTurnSchemaTMSTURNTrailingSilenceThresholdTypeV
+ _symbolic _____ So51RESPONSETOOLSSchemaRESPONSETOOLSSearchTaggingResultV
+ _symbolic _____ So51STSchemaSTPegasusCallClientNetworkUnsatisfiedReasonV
+ _symbolic _____ So52STSchemaSTPegasusCallClientContextFetchFailureReasonV
+ _symbolic _____ So54PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationDropReasonV
+ _symbolic _____ So56PLANNERTOOLSSchemaPLANNERTOOLSAppIntegrationSchemaSourceV
- __OBJC_$_CLASS_METHODS_PLANNERSchemaPLANNERClientEvent(InstrumentationAdditions|Component|InnerEventContainer)
- __OBJC_$_INSTANCE_METHODS_PLANNERSchemaPLANNERClientEvent(InstrumentationAdditions|Component|InnerEventContainer)
- __OBJC_CLASS_PROTOCOLS_$_PLANNERSchemaPLANNERClientEvent(InstrumentationAdditions|Component|InnerEventContainer)
CStrings:
+ "APCTAGENTMODE_ONDEVICEPLANNER_OFFLINE"
+ "APCTAGENTMODE_ONDEVICEPLANNER_ONLINE"
+ "APCTAGENTMODE_UNKNOWN"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_EXPLICIT_ATTACHMENTS"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_FIND_RETURNED"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_LOW_BATTERY"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_LOW_POWER_MODE"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_MAKE_CALL_GLOBAL_DISAMBIGUATION"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_MEMORY_PRESSURE"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_MODEL_NOT_SUPPORTED"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_NOT_FIRST_TASK"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_OTHER"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_OTHER_AGENT_TOOL_CALLS"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_PLANNING_FAILED"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_PLAY_TITLE_DISAMBIGUATION"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_PRIOR_SESSION"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_REPEATED_TOOL_CALL"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_THERMAL_PRESSURE"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_VISUAL_CONTENT"
+ "APCTAGENTPASSREASON_ONDEVICEPLANNER_ONLINE_VOICE_DISAMBIGUATION"
+ "APCTAGENTPASSREASON_UNKNOWN"
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_LOW_BATTERY"
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_LOW_POWER_MODE"
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_MEMORY_PRESSURE"
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_NOT_GATED"
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_THERMAL_PRESSURE"
+ "APCTODMDEVICEPRESSUREGATEOUTCOME_UNKNOWN"
+ "CDADEVICESELECTIONOUTCOME_CANCELED"
+ "CDADEVICESELECTIONOUTCOME_DECIDED"
+ "CDADEVICESELECTIONOUTCOME_ERRORED"
+ "CDADEVICESELECTIONOUTCOME_NOT_RUN"
+ "CDADEVICESELECTIONOUTCOME_TIMED_OUT"
+ "CDADEVICESELECTIONOUTCOME_UNKNOWN"
+ "CDMSERVICEGRAPHNAME_EMBEDDED_ASSET"
+ "CHAGENTICGRADERTYPE_RESPONSE_RELEVANCY"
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
+ "CHSPEECHCRITERIONID_EVIDENCE_FOUND"
+ "CHSPEECHCRITERIONID_PLANNER_CONDUCT"
+ "CHSPEECHGRADINGEVIDENCE_FOUND"
+ "CHSPEECHGRADINGEVIDENCE_NOT_FOUND"
+ "CHSPEECHGRADINGEVIDENCE_UNKNOWN"
+ "CHSPEECHPLANNERRESOLUTION_ALT_2_3"
+ "CHSPEECHPLANNERRESOLUTION_DISAMBIGUATION_REQUESTED"
+ "CHSPEECHPLANNERRESOLUTION_NOT_IN_NBEST"
+ "CHSPEECHPLANNERRESOLUTION_TAIL"
+ "CHSPEECHPLANNERRESOLUTION_TOP"
+ "CHSPEECHPLANNERRESOLUTION_UNKNOWN"
+ "DEVICE_SENSITIVITY_STATE_LIVE_REWIND"
+ "EXECUTORACTIONPOISONINGCLASSIFIERSKIPREASON_AGENT_NOT_ELIGIBLE"
+ "EXECUTORPERMISSIONREQUIREMENT_SIRI_APP_EXCLUSION_PERMISSION_REQUIRED"
+ "EXECUTORPERMISSIONREQUIREMENT_THIRD_PARTY_APP_CONFIRMATION_REQUIRED"
+ "INVOCATIONSOURCE_SHARE_SHEET"
+ "MHREQUESTMUTEXOWNER_COMPANION_REQUEST"
+ "MHREQUESTMUTEXOWNER_LOCAL_REQUEST"
+ "MHREQUESTMUTEXOWNER_NO_ONE"
+ "MHREQUESTMUTEXOWNER_UNKNOWN"
+ "MHREQUESTMUTEXRESOURCETYPE_ASR"
+ "MHREQUESTMUTEXRESOURCETYPE_AUDIO"
+ "MHREQUESTMUTEXRESOURCETYPE_UNKNOWN"
+ "MHREQUESTMUTEXRESOURCETYPE_UNSPECIFIED"
+ "ORCHORCHESTRATIONMODE_EMERGENCY"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_CITATION"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_COVER_BLOCK"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_IMAGE"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_KEY_ENTITY"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_LINK"
+ "PLANNERDIRECTRESPONSEREFERENCEKIND_UNKNOWN"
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
+ "PLANNERTOOLSAPPINTEGRATIONGATE_FOREGROUND"
+ "PLANNERTOOLSAPPINTEGRATIONGATE_FOUND_VIA_SEARCH"
+ "PLANNERTOOLSAPPINTEGRATIONGATE_GET_CATALOG"
+ "PLANNERTOOLSAPPINTEGRATIONGATE_LIVE_ACTIVITY"
+ "PLANNERTOOLSAPPINTEGRATIONGATE_NAMED"
+ "PLANNERTOOLSAPPINTEGRATIONGATE_RESTORED_CONVERSATION"
+ "PLANNERTOOLSAPPINTEGRATIONGATE_UNKNOWN"
+ "PLANNERTOOLSAPPINTEGRATIONSCHEMASOURCE_APP_SCOPED_PRELOAD"
+ "PLANNERTOOLSAPPINTEGRATIONSCHEMASOURCE_AUTO_LOADED"
+ "PLANNERTOOLSAPPINTEGRATIONSCHEMASOURCE_GET_TOOLS"
+ "PLANNERTOOLSAPPINTEGRATIONSCHEMASOURCE_UNKNOWN"
+ "PLANNERTOOLSENTITYSCHEMAKIND_APP_ENTITY"
+ "PLANNERTOOLSENTITYSCHEMAKIND_ASSISTANT_SCHEMA"
+ "PLANNERTOOLSENTITYSCHEMAKIND_CANNOT_RESOLVE"
+ "PLANNERTOOLSENTITYSCHEMAKIND_NOT_APP_ENTITY"
+ "PLANNERTOOLSENTITYSCHEMAKIND_UNKNOWN"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_ANTI_SPOOFING_LOCKOUT"
+ "PLANNERUSERIDENTITYCHECKOUTCOME_COMPANION_OS_NOT_SUPPORTED"
+ "RESPONSETOOLSSEARCHTAGGINGRESULT_NOT_TAGGED"
+ "RESPONSETOOLSSEARCHTAGGINGRESULT_TAGGED"
+ "RESPONSETOOLSSEARCHTAGGINGRESULT_UNKNOWN"
+ "SADSIRIMODE_EMERGENCY"
+ "STGENERALSEARCHRESULTTYPE_HOMEKIT"
+ "STGENERALSEARCHRESULTTYPE_HYBRID_LOCAL"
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
+ "STHOMEKITSEARCHREQUESTTYPE_COLOR"
+ "STHOMEKITSEARCHREQUESTTYPE_GENERIC_KEYWORD"
+ "STHOMEKITSEARCHREQUESTTYPE_HOME_ENTITY"
+ "STHOMEKITSEARCHREQUESTTYPE_INTERCOM"
+ "STHOMEKITSEARCHREQUESTTYPE_UNKNOWN"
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
+ "agentMode"
+ "agentPassReason"
+ "alarmOrTimerFiringBoost"
+ "alternativesPresent"
+ "appIntegrationGates"
+ "appIntegrationSchemaSource"
+ "assistantLLMSiriDigestsReported.digests.turnIds"
+ "assistantSiriExtensionsDigestsReported.digests.turnIds"
+ "attentionOverride"
+ "audioOrderDeviceCount"
+ "audioOrderPosition"
+ "backingSource"
+ "bodyCharLength"
+ "com.apple.aiml.siri.apct.APCTClientEvent.APCTODMDevicePressureGateEvaluated"
+ "com.apple.aiml.siri.cda.CDAClientEvent.CDADeviceSelectionDecisionMade"
+ "com.apple.aiml.siri.mh.MHClientEvent.MHMutexRequested"
+ "com.apple.aiml.siri.planner.PLANNERClientEvent.PLANNERPCCRoutingContext"
+ "com.apple.aiml.siri.planner.PLANNERClientEvent.PLANNERPCCRoutingModelLoadContext"
+ "com.apple.aiml.siri.planner.PLANNERClientEvent.PLANNERPCCRoutingOfflineContext"
+ "com.apple.aiml.siri.planner.PLANNERClientEvent.PLANNERPCCRoutingSkipped"
+ "com.apple.aiml.siri.responsetools.RESPONSETOOLSClientEvent.RESPONSETOOLSSearchTagEvaluated"
+ "com.apple.aiml.siri.searchtool.STEvent.STHomeKitHomeGraphLoadContext"
+ "com.apple.aiml.siri.searchtool.STEvent.STHomeKitSearchContext"
+ "com.apple.aiml.siri.tc.TCClientEvent.TCUserGroundingContext"
+ "com.apple.aiml.siri.uei.ClientEvent.UEIUserFeedbackProvided"
+ "com.apple.aiml.siri.uei.ClientEvent.UEIWeblinksDisplayed"
+ "connectivity"
+ "contextFetch"
+ "currentOwner"
+ "decisionLatencyInMs"
+ "descriptionCharLength"
+ "desiredOrchestrationMode"
+ "deviceAdjustmentBoost"
+ "deviceSelectionDecisionMade"
+ "directResponseReferences"
+ "downloadedKilobytes"
+ "droppedCount"
+ "drops"
+ "emergencyModeCause"
+ "emptyResultReason"
+ "endOffsetMs"
+ "engagementState"
+ "essentialConstraints"
+ "evaluationTexts"
+ "evidence"
+ "executionContext.startedOrChanged.inputEntities.entityKind"
+ "executionContext.startedOrChanged.plannerToolInputs.parameterValues.evaluationTexts"
+ "feedbackType"
+ "finalState"
+ "finalStateOffsetMs"
+ "firstChunkOffsetMs"
+ "freeFormText.freeFormText.evaluationTexts"
+ "freeFormTextTier1.freeFormText.evaluationTexts"
+ "generableEntityArgumentCount"
+ "goodness"
+ "grade"
+ "holdTimeOfASRResourceInMs"
+ "holdTimeOfAudioResourceInMs"
+ "holdTimeOfUnspecifiedResourceInMs"
+ "homeClauseCount"
+ "homeGraphSizeBucket"
+ "inEarOverride"
+ "initialState"
+ "inputEffortDecision"
+ "inputEntities"
+ "isEligibleForHighConfidenceUserSession"
+ "isHomeGraphCached"
+ "isScoreOverridden"
+ "isSearchAllOffered"
+ "isUltraConstrained"
+ "isWaitBudgetExceeded"
+ "liftTimeBoost"
+ "linkQuality"
+ "listedAppIntegrationApps"
+ "listedAppIntegrationTools"
+ "listedAppSkills"
+ "loadReason"
+ "loadedAppIntegrationTools"
+ "mediaPlaybackActiveBoost"
+ "mediaPlaybackRecentPlaybackBoost"
+ "mutexRequested"
+ "nameCharLength"
+ "odmDevicePressureGateEvaluated"
+ "odmDevicePressureSignals"
+ "onscreenOrLiveContextPresent"
+ "onscreenOrLiveContextUsed"
+ "openSource"
+ "orderedMessages.siriEventTypeUnion.ttsClientEvent.promptRequested.inputPromptText.evaluationTexts"
+ "orderedMessages.siriEventTypeUnion.ttsClientEvent.requestReceivedTier1.textToSpeak.evaluationTexts"
+ "orderedMessages.siriEventTypeUnion.ttsClientEvent.speechContext.startedOrChanged.textToSpeak.evaluationTexts"
+ "orderedMessages.siriEventTypeUnion.ttsClientEvent.streamingRequest.textToSpeak.evaluationTexts"
+ "orderedMessages.siriEventTypeUnion.ttsClientEvent.synthesisContext.startedOrChanged.textToSpeak.evaluationTexts"
+ "orderedMessages.siriEventTypeUnion.ueiClientEvent.ueiLinkTapped.url"
+ "orderedMessages.siriEventTypeUnion.ueiClientEvent.ueiWeblinksDisplayed.weblinks.topic"
+ "orderedMessages.siriEventTypeUnion.ueiClientEvent.ueiWeblinksDisplayed.weblinks.url"
+ "originalIfRequestId"
+ "originalIfSessionId"
+ "outcomeCoverage"
+ "outputEffortDecision"
+ "parameterCount"
+ "patFetch"
+ "pccRoutingContext"
+ "pccRoutingModelLoadContext"
+ "pccRoutingOfflineContext"
+ "pccRoutingSkipped"
+ "pegasusCallClientMetrics"
+ "perceptionBoost"
+ "perceptionOverride"
+ "plannerResolution"
+ "planningModelInferenceContext.ended.directResponseReferences.entity.entityKind"
+ "platformBoost"
+ "position"
+ "primaryInterfaceType"
+ "producer"
+ "promptRequested.inputPromptText.evaluationTexts"
+ "qualifyingContent"
+ "qualityDecision"
+ "raiseToWakeBoost"
+ "rawLoudness"
+ "recencyBoost"
+ "referenceKind"
+ "renderedCharLength"
+ "requestContext.ended.responseStringOutput.evaluationTexts"
+ "requestContext.startedOrChanged.responseStringInput.evaluationTexts"
+ "requestReceivedTier1.textToSpeak.evaluationTexts"
+ "requestTypes"
+ "requestedResourceType"
+ "requester"
+ "responseRelevancyJudgeInferenceMetadata"
+ "saRequestContext.startedOrChanged.structuredQueryToolCall.primaryTool.toolArguments.value.evaluationTexts"
+ "saRequestContext.startedOrChanged.structuredQueryToolCall.secondaryTools.toolArguments.value.evaluationTexts"
+ "schemaKind"
+ "scoreLarge"
+ "scoreMedium"
+ "scoreSmall"
+ "searchTagEvaluated"
+ "searchTaggingResult"
+ "setup"
+ "speechContext.startedOrChanged.textToSpeak.evaluationTexts"
+ "stGlobalBatchSearchContext.startedOrChanged.domainRequests.query.evaluationTexts"
+ "stHomeKitHomeGraphLoadContext"
+ "stHomeKitSearchContext"
+ "stSpotlightContext.ended.modelResponse.evaluationTexts"
+ "startOffsetMs"
+ "stream"
+ "streamingRequest.textToSpeak.evaluationTexts"
+ "strongThreshold"
+ "successfullyAcquired"
+ "supportedTask"
+ "synthesisContext.startedOrChanged.textToSpeak.evaluationTexts"
+ "thoughtTokenCount"
+ "thresholdLarge"
+ "thresholdMedium"
+ "thresholdSmall"
+ "tier"
+ "timeSinceLastSeenInSeconds"
+ "topic"
+ "trailingSilenceThresholdType"
+ "ueiLinkTapped.url"
+ "ueiUserFeedbackProvided"
+ "ueiWeblinksDisplayed"
+ "ueiWeblinksDisplayed.weblinks.topic"
+ "ueiWeblinksDisplayed.weblinks.url"
+ "unlockTimeBoost"
+ "unsatisfiedReason"
+ "userGroundingContext"
+ "userGroundingNgramScores"
+ "userGroundingSignal"
+ "videoFindThirdPartyVideoInvoked.searchTerm.evaluationTexts"
+ "watchGestureBoost"
+ "watchLoudnessThresholdOverride"
+ "weakThreshold"
+ "weblinkCategory"
+ "weblinkMetadata"
+ "weblinks"
+ "withheldReason"
- "saRequestContext.startedOrChanged.structuredQueryToolCall.primaryTool.toolName"
- "saRequestContext.startedOrChanged.structuredQueryToolCall.secondaryTools.toolName"
```
