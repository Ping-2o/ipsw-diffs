## SpeakerRecognition

> `/System/Library/PrivateFrameworks/SpeakerRecognition.framework/SpeakerRecognition`

```diff

-3600.70.47.11.1
-  __TEXT.__text: 0xb87fc
-  __TEXT.__objc_methlist: 0x6d98
-  __TEXT.__const: 0xf78
+3615.1.4.0.0
+  __TEXT.__text: 0xbce9c
+  __TEXT.__objc_methlist: 0x6f10
+  __TEXT.__const: 0xfa8
   __TEXT.__dlopen_cstrs: 0xa6
-  __TEXT.__cstring: 0x10efe
-  __TEXT.__swift5_typeref: 0x680
-  __TEXT.__oslogstring: 0xee31
-  __TEXT.__swift5_capture: 0x20c
-  __TEXT.__constg_swiftt: 0x8d8
-  __TEXT.__swift5_reflstr: 0x56f
-  __TEXT.__swift5_fieldmd: 0x4c0
+  __TEXT.__cstring: 0x11535
+  __TEXT.__swift5_typeref: 0x6a0
+  __TEXT.__oslogstring: 0xf2a5
+  __TEXT.__swift5_capture: 0x230
+  __TEXT.__constg_swiftt: 0x910
+  __TEXT.__swift5_reflstr: 0x57f
+  __TEXT.__swift5_fieldmd: 0x4cc
   __TEXT.__swift5_builtin: 0x14
   __TEXT.__swift5_types: 0x54
-  __TEXT.__swift_as_entry: 0x58
-  __TEXT.__swift_as_ret: 0x70
-  __TEXT.__swift_as_cont: 0xbc
+  __TEXT.__swift_as_entry: 0x60
+  __TEXT.__swift_as_ret: 0x7c
+  __TEXT.__swift_as_cont: 0xcc
   __TEXT.__swift5_assocty: 0x30
   __TEXT.__swift5_proto: 0x30
-  __TEXT.__gcc_except_tab: 0x297c
-  __TEXT.__unwind_info: 0x2230
-  __TEXT.__eh_frame: 0x1308
+  __TEXT.__gcc_except_tab: 0x29e4
+  __TEXT.__unwind_info: 0x22d8
+  __TEXT.__eh_frame: 0x138c
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1f58
-  __DATA_CONST.__objc_classlist: 0x330
+  __DATA_CONST.__const: 0x2000
+  __DATA_CONST.__objc_classlist: 0x340
   __DATA_CONST.__objc_catlist: 0x20
-  __DATA_CONST.__objc_protolist: 0x170
+  __DATA_CONST.__objc_protolist: 0x178
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3f18
-  __DATA_CONST.__objc_protorefs: 0x48
+  __DATA_CONST.__objc_selrefs: 0x4010
+  __DATA_CONST.__objc_protorefs: 0x50
   __DATA_CONST.__objc_superrefs: 0x230
-  __DATA_CONST.__objc_arraydata: 0x3e0
-  __DATA_CONST.__got: 0xb28
-  __AUTH_CONST.__const: 0xe90
-  __AUTH_CONST.__cfstring: 0x5720
-  __AUTH_CONST.__objc_const: 0xbbb8
-  __AUTH_CONST.__objc_dictobj: 0x9b0
+  __DATA_CONST.__objc_arraydata: 0x400
+  __DATA_CONST.__got: 0xb48
+  __AUTH_CONST.__const: 0xee0
+  __AUTH_CONST.__cfstring: 0x5860
+  __AUTH_CONST.__objc_const: 0xbd88
+  __AUTH_CONST.__objc_dictobj: 0xa00
   __AUTH_CONST.__objc_intobj: 0x1e0
   __AUTH_CONST.__objc_floatobj: 0x50
   __AUTH_CONST.__objc_doubleobj: 0x20
-  __AUTH_CONST.__auth_got: 0x1018
-  __AUTH.__objc_data: 0x168
+  __AUTH_CONST.__auth_got: 0x1050
+  __AUTH.__objc_data: 0x208
   __AUTH.__data: 0x90
-  __DATA.__objc_ivar: 0x874
-  __DATA.__data: 0x1430
+  __DATA.__objc_ivar: 0x880
+  __DATA.__data: 0x14b0
   __DATA.__bss: 0x708
   __DATA.__common: 0x60
-  __DATA_DIRTY.__objc_data: 0x2640
+  __DATA_DIRTY.__objc_data: 0x2680
   __DATA_DIRTY.__data: 0x580
   __DATA_DIRTY.__bss: 0x68
   __DATA_DIRTY.__common: 0x60

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 9DD3AA3A-8D00-3627-AB64-F0CBA5806EE2
-  Functions: 3076
-  Symbols:   4994
-  CStrings:  2646
+  UUID: 36EAA124-BF86-3F0A-8B8D-80E9DDC41620
+  Functions: 3130
+  Symbols:   5054
+  CStrings:  2696
 
Symbols:
+ +[SSRSpeakerProfileEmbeddingFetcher embeddingsForContext:]
+ +[SSRVoiceProfileEmbeddingTrainer _addSpeakerEmbedding:toProfile:withContext:]
+ +[SSRVoiceProfileEmbeddingTrainer _copyModelFile:toExclaveModelFile:ofProfile:]
+ +[SSRVoiceProfileEmbeddingTrainer _errorWithCode:reason:]
+ +[SSRVoiceProfileEmbeddingTrainer _seedScorer:withModelFile:embedding:dimensions:]
+ +[SSRVoiceProfileEmbeddingTrainer addSpeakerEmbedding:toProfile:withContext:error:]
+ -[CSAsset(SpeakerRecognition) _firstNumberForKey:inSectionKeys:]
+ -[CSAsset(SpeakerRecognition) _numberForKey:inSection:]
+ -[CSAsset(SpeakerRecognition) inRequestSegmentSpkrIdScoreThresholdForSelfPlatform:servingPlatform:recordRoute:]
+ -[CSVTUIAudioSessionRecorder setAudioRecordingSampleCount:]
+ -[CSVTUITrainingSession hasLiveSpeechTranscriber]
+ -[CSVTUITrainingSession hasUsableRecognizer]
+ -[CSVTUITrainingSession recognitionUsesWERCheck]
+ -[CSVTUITrainingSessionWithPayload _deferCloseForTranscriberFinal]
+ -[CSVTUITrainingSessionWithPayload _firedTranscriberFinalTimeout]
+ -[CSVTUITrainingSessionWithPayload _registerTranscriberFinalTimeout]
+ -[SSRSpeakerAnalyzerPSR latestSpeakerVector]
+ -[SSRSpeakerRecognitionController fetchFinalEmbeddingWithCompletion:]
+ -[SSRSpeakerRecognitionOrchestrator fetchFinalEmbeddingWithCompletion:]
+ -[SSRSpeakerRecognizerPSR latestSpeakerVector]
+ -[SSRVTUITrainingManager _builtInVoiceTrigger]
+ -[SSRVTUITrainingManager _cancelEnrollmentVoiceTriggerWait]
+ -[SSRVTUITrainingManager _startAudioSessionAfterVoiceTrigger:forSession:]
+ -[SSRVoiceProfileManager extractEmbeddingFromSession:toProfile:withContext:withCompletion:]
+ -[SSRVoiceProfileStore addUserVoiceProfile:withSpeakerEmbedding:withContext:withCompletion:]
+ GCC_except_table1020
+ GCC_except_table1023
+ GCC_except_table1025
+ GCC_except_table1026
+ GCC_except_table1027
+ GCC_except_table1028
+ GCC_except_table1029
+ GCC_except_table1030
+ GCC_except_table1031
+ GCC_except_table1032
+ GCC_except_table1034
+ GCC_except_table1035
+ GCC_except_table1037
+ GCC_except_table1040
+ GCC_except_table1117
+ GCC_except_table1127
+ GCC_except_table1143
+ GCC_except_table1197
+ GCC_except_table1201
+ GCC_except_table1219
+ GCC_except_table1319
+ GCC_except_table1320
+ GCC_except_table1322
+ GCC_except_table1343
+ GCC_except_table1347
+ GCC_except_table1356
+ GCC_except_table1361
+ GCC_except_table1365
+ GCC_except_table1426
+ GCC_except_table1432
+ GCC_except_table1436
+ GCC_except_table1440
+ GCC_except_table1443
+ GCC_except_table1449
+ GCC_except_table1450
+ GCC_except_table1458
+ GCC_except_table1487
+ GCC_except_table1536
+ GCC_except_table1551
+ GCC_except_table1567
+ GCC_except_table1574
+ GCC_except_table1621
+ GCC_except_table1628
+ GCC_except_table1650
+ GCC_except_table1677
+ GCC_except_table1777
+ GCC_except_table1783
+ GCC_except_table1798
+ GCC_except_table1808
+ GCC_except_table1818
+ GCC_except_table1823
+ GCC_except_table1839
+ GCC_except_table1843
+ GCC_except_table1847
+ GCC_except_table1853
+ GCC_except_table1861
+ GCC_except_table188
+ GCC_except_table191
+ GCC_except_table1928
+ GCC_except_table193
+ GCC_except_table1932
+ GCC_except_table1993
+ GCC_except_table2028
+ GCC_except_table2095
+ GCC_except_table2105
+ GCC_except_table2114
+ GCC_except_table2127
+ GCC_except_table2136
+ GCC_except_table2155
+ GCC_except_table2217
+ GCC_except_table260
+ GCC_except_table277
+ GCC_except_table283
+ GCC_except_table340
+ GCC_except_table361
+ GCC_except_table390
+ GCC_except_table398
+ GCC_except_table408
+ GCC_except_table411
+ GCC_except_table451
+ GCC_except_table512
+ GCC_except_table568
+ GCC_except_table583
+ GCC_except_table596
+ GCC_except_table672
+ GCC_except_table681
+ GCC_except_table687
+ GCC_except_table755
+ GCC_except_table788
+ GCC_except_table871
+ GCC_except_table913
+ GCC_except_table934
+ GCC_except_table937
+ _CSIsJ265
+ _OBJC_CLASS_$_CSCompanionRuntimeThresholdKeys
+ _OBJC_CLASS_$_SSRSpeakerProfileEmbeddingFetcher
+ _OBJC_CLASS_$_SSRVoiceProfileEmbeddingTrainer
+ _OBJC_IVAR_$_CSVTUIAudioSessionRecorder._shouldUseRecordingStartSampleCount
+ _OBJC_IVAR_$_CSVTUIAudioSessionRecorder._startRecordingSampleCount
+ _OBJC_IVAR_$_CSVTUITrainingSessionWithPayload._awaitingTranscriberFinal
+ _OBJC_METACLASS_$_SSRSpeakerProfileEmbeddingFetcher
+ _OBJC_METACLASS_$_SSRVoiceProfileEmbeddingTrainer
+ _SSRVTUITrainingServiceEntitlement
+ __OBJC_$_CLASS_METHODS_SSRSpeakerProfileEmbeddingFetcher
+ __OBJC_$_CLASS_METHODS_SSRVoiceProfileEmbeddingTrainer
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_CSVoiceTriggerManagerProviding
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_SSRSpeakerRecognizer
+ __OBJC_$_PROTOCOL_METHOD_TYPES_CSVoiceTriggerManagerProviding
+ __OBJC_$_PROTOCOL_REFS_CSVoiceTriggerManagerProviding
+ __OBJC_CLASS_RO_$_SSRSpeakerProfileEmbeddingFetcher
+ __OBJC_CLASS_RO_$_SSRVoiceProfileEmbeddingTrainer
+ __OBJC_LABEL_PROTOCOL_$_CSVoiceTriggerManagerProviding
+ __OBJC_METACLASS_RO_$_SSRSpeakerProfileEmbeddingFetcher
+ __OBJC_METACLASS_RO_$_SSRVoiceProfileEmbeddingTrainer
+ __OBJC_PROTOCOL_$_CSVoiceTriggerManagerProviding
+ __OBJC_PROTOCOL_REFERENCE_$_CSVoiceTriggerManagerProviding
+ ___58+[SSRSpeakerProfileEmbeddingFetcher embeddingsForContext:]_block_invoke
+ ___68-[CSVTUITrainingSessionWithPayload _registerTranscriberFinalTimeout]_block_invoke
+ ___71-[SSRSpeakerRecognitionOrchestrator fetchFinalEmbeddingWithCompletion:]_block_invoke
+ ___73-[SSRVTUITrainingManager _startAudioSessionAfterVoiceTrigger:forSession:]_block_invoke
+ ___73-[SSRVTUITrainingManager _startAudioSessionAfterVoiceTrigger:forSession:]_block_invoke_2
+ ___91-[SSRVoiceProfileManager extractEmbeddingFromSession:toProfile:withContext:withCompletion:]_block_invoke
+ ___92-[SSRVoiceProfileStore addUserVoiceProfile:withSpeakerEmbedding:withContext:withCompletion:]_block_invoke
+ ___block_descriptor_48_e8_32s40bs_e37_v28?0"CSVTUITrainingResult"8B16^20ls32l8s40l8
+ ___block_descriptor_48_e8_32s40w_e23_v28?0B8Q12"NSError"20lw40l8s32l8
+ ___block_descriptor_56_e8_32s40s48bs_e16_v16?0"NSData"8ls32l8s48l8s40l8
+ ___block_descriptor_65_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48s56s64bs_e5_v8?0ls32l8s64l8s40l8s48l8s56l8
+ ___swift_closure_destructor.99Tm
+ _symbolic ScCyScTyyt_____GSgAAG s5NeverO
+ _symbolic _____ySsG s23_ContiguousArrayStorageC
- -[SSRSpeakerRecognitionContext setAsset:]
- -[SSRSpeakerRecognitionContext setLocale:]
- -[SSRSpeakerRecognitionContext setVoiceProfileArray:]
- GCC_except_table1003
- GCC_except_table1004
- GCC_except_table1007
- GCC_except_table1008
- GCC_except_table1009
- GCC_except_table1010
- GCC_except_table1011
- GCC_except_table1012
- GCC_except_table1013
- GCC_except_table1014
- GCC_except_table1015
- GCC_except_table1016
- GCC_except_table1018
- GCC_except_table1021
- GCC_except_table1101
- GCC_except_table1123
- GCC_except_table1177
- GCC_except_table1181
- GCC_except_table1199
- GCC_except_table1299
- GCC_except_table1300
- GCC_except_table1302
- GCC_except_table1323
- GCC_except_table1327
- GCC_except_table1336
- GCC_except_table1341
- GCC_except_table1345
- GCC_except_table1406
- GCC_except_table1412
- GCC_except_table1416
- GCC_except_table1420
- GCC_except_table1423
- GCC_except_table1429
- GCC_except_table1430
- GCC_except_table1438
- GCC_except_table1467
- GCC_except_table1516
- GCC_except_table1531
- GCC_except_table1547
- GCC_except_table1554
- GCC_except_table1601
- GCC_except_table1608
- GCC_except_table1630
- GCC_except_table1653
- GCC_except_table1750
- GCC_except_table1756
- GCC_except_table1771
- GCC_except_table1781
- GCC_except_table1791
- GCC_except_table1796
- GCC_except_table1812
- GCC_except_table1816
- GCC_except_table1820
- GCC_except_table1826
- GCC_except_table1834
- GCC_except_table187
- GCC_except_table1898
- GCC_except_table190
- GCC_except_table1902
- GCC_except_table192
- GCC_except_table1963
- GCC_except_table1998
- GCC_except_table2064
- GCC_except_table2074
- GCC_except_table2083
- GCC_except_table2094
- GCC_except_table2103
- GCC_except_table2122
- GCC_except_table2184
- GCC_except_table258
- GCC_except_table275
- GCC_except_table281
- GCC_except_table338
- GCC_except_table357
- GCC_except_table386
- GCC_except_table394
- GCC_except_table404
- GCC_except_table407
- GCC_except_table447
- GCC_except_table508
- GCC_except_table560
- GCC_except_table579
- GCC_except_table592
- GCC_except_table668
- GCC_except_table677
- GCC_except_table679
- GCC_except_table778
- GCC_except_table856
- GCC_except_table897
- GCC_except_table902
- GCC_except_table921
- ___block_descriptor_72_e8_32s40s48s56s64bs_e5_v8?0ls32l8s40l8s48l8s64l8s56l8
- ___swift_closure_destructor.84Tm
CStrings:
+ " CSVTUIKeywordDetectorHelper - buffer.count:%lu, dataArray.count:%lu, sampleCount:%lu isFloat:%u"
+ "%s Audio provider selector does not provide a voice trigger, enrollment will not wait for a voice trigger"
+ "%s ERR: Failed to add speaker embedding to %{public}@ with error %{public}@"
+ "%s ERR: triggering profile retrain for asset %{public}@"
+ "%s Exclave voice trigger detected, recording from sample count %llu"
+ "%s Exclave voice trigger was not detected : %{public}@"
+ "%s Failed to get audio stream handle ID : %{public}@"
+ "%s Final: [%{public}@] - WER passed; bypassing regex"
+ "%s Finalizing speech transcriber; awaiting final result"
+ "%s Live transcriber has text; finalizing at endpoint without EOS window"
+ "%s No usable recognizer; using no-SpeechAPI EOS timeout"
+ "%s Setting start recording sample count to %llu"
+ "%s Successfully imported %{public}@ %{public}lu(%{public}lu) utterances to profile %{public}@"
+ "%s Transcriber final result did not arrive; closing session"
+ "%s Using %{public}@=%{public}@ from section %{public}@"
+ "%s Using SpeechAPI EOS timeout"
+ "%s Using tdexplicit path instead of tdtiexplicit for iOS profile %@ (file exists)"
+ "%s Waiting for the exclave voice trigger before recording"
+ "%s _currentSecureAsset: %@"
+ "%s context is nil"
+ "%s keywordDetector: %@"
+ "%s spIdType set from context: %{public}@ (usePayloadProfile=%d)"
+ "%s tdexplicit path does not exist for asset, keeping tdtiexplicit for profile %@"
+ "%s useRecognizerCombination: %u"
+ "%s useSecureAsset:%u"
+ "+[SSRSpeakerProfileEmbeddingFetcher embeddingsForContext:]"
+ "+[SSRSpeakerProfileEmbeddingFetcher embeddingsForContext:]_block_invoke"
+ "+[SSRVoiceProfileEmbeddingTrainer _errorWithCode:reason:]"
+ "-[CSAsset(SpeakerRecognition) _firstNumberForKey:inSectionKeys:]"
+ "-[CSVTUIAudioSessionRecorder setAudioRecordingSampleCount:]"
+ "-[CSVTUITrainingSessionWithPayload _deferCloseForTranscriberFinal]"
+ "-[CSVTUITrainingSessionWithPayload _firedTranscriberFinalTimeout]"
+ "-[CSVTUITrainingSessionWithPayload _getSessionEOSTimeout]"
+ "-[SSRVTUITrainingManager _builtInVoiceTrigger]"
+ "-[SSRVTUITrainingManager _startAudioSessionAfterVoiceTrigger:forSession:]"
+ "-[SSRVTUITrainingManager _startAudioSessionAfterVoiceTrigger:forSession:]_block_invoke"
+ "-[SSRVTUITrainingManager _startAudioSessionAfterVoiceTrigger:forSession:]_block_invoke_2"
+ "-[SSRVoiceProfileManager extractEmbeddingFromSession:toProfile:withContext:withCompletion:]"
+ "-[SSRVoiceProfileManager extractEmbeddingFromSession:toProfile:withContext:withCompletion:]_block_invoke"
+ "-[SSRVoiceProfileStore addUserVoiceProfile:withSpeakerEmbedding:withContext:withCompletion:]_block_invoke"
+ "Cannot copy the model to %@: %@"
+ "Cannot create the scorer for the speaker embedding"
+ "Cannot reset the model for the speaker embedding"
+ "No PSR model context to add the speaker embedding to"
+ "No speaker recognition session to extract the embedding from"
+ "Speaker embedding is empty"
+ "Speaker embedding was not added to the model"
+ "The speaker recognition pass has no embedding"
+ "corespeech.uitrainingservice"
+ "corespeech.voiceprofiles"
+ "nohash_%@"
+ "v16@?0@\"NSData\"8"
+ "v28@?0B8Q12@\"NSError\"20"
+ "waitForTeardown()"
+ "\x81"
- " CSVTUIKeywordDetectorHelper - buffer.count:%lu, dataArr.count:%lu, sampleCount:%lu isFloat:%u"
- "%s ERR: triggering profile retrain for asset %{publiic}@"
- "%s Failed to get audio stream handle ID : %{publid}@"
- "%s Successfully imported %{publice}@ %{public}lu(%{public}lu) utterances to profile %{public}@"
- "private.corespeech.voiceprofiles"
```
