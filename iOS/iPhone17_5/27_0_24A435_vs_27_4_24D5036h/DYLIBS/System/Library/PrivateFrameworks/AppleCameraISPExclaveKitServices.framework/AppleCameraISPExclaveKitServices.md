## AppleCameraISPExclaveKitServices

> `/System/Library/PrivateFrameworks/AppleCameraISPExclaveKitServices.framework/AppleCameraISPExclaveKitServices`

```diff

-20.77.0.0.0
-  __TEXT.__text: 0x30f50
-  __TEXT.__const: 0x2fa
-  __TEXT.__gcc_except_tab: 0x8c8
-  __TEXT.__oslogstring: 0x434e
-  __TEXT.__cstring: 0x8896
+20.306.2.0.0
+  __TEXT.__text: 0x378e0
+  __TEXT.__const: 0x37a
+  __TEXT.__gcc_except_tab: 0x97c
+  __TEXT.__oslogstring: 0x4ade
+  __TEXT.__cstring: 0xa126
   __TEXT.__swift5_typeref: 0x2e
   __TEXT.__constg_swiftt: 0x48
   __TEXT.__swift5_fieldmd: 0x10
   __TEXT.__swift5_types: 0x4
-  __TEXT.__unwind_info: 0x9a8
+  __TEXT.__unwind_info: 0xa98
   __TEXT.__eh_frame: 0x70
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
-  __DATA_CONST.__const: 0x1128
+  __DATA_CONST.__const: 0x1368
   __DATA_CONST.__objc_classlist: 0x8
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
   __DATA_CONST.__got: 0x0
   __AUTH_CONST.__const: 0x48
-  __AUTH_CONST.__cfstring: 0x5e0
+  __AUTH_CONST.__cfstring: 0x760
   __AUTH_CONST.__objc_const: 0x90
   __AUTH_CONST.__weak_auth_got: 0x28
-  __AUTH_CONST.__auth_got: 0x588
+  __AUTH_CONST.__auth_got: 0x5b8
   __AUTH.__data: 0x98
-  __DATA.__data: 0x118bd0
+  __DATA.__data: 0x118de0
   __DATA.__common: 0x98
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 68ED5168-C4D0-3FB6-96AC-4A3EBD12AE87
-  Functions: 1176
-  Symbols:   772
-  CStrings:  808
+  UUID: 81261395-D41F-3603-BCAD-4754C36123C7
+  Functions: 1313
+  Symbols:   835
+  CStrings:  912
 
Symbols:
+ _OUTLINED_FUNCTION_23
+ __Z13isPerFrameCmdj
+ __Z20isPerFrameLogEnabledP21ISPExclaveKitDefaults
+ __Z34ispExclaveKitCommandChInitScanModeP20sExclaveKitIspCmdHdr
+ __Z35ispExclaveKitCommandChRunPerceptionP20sExclaveKitIspCmdHdr
+ __Z37ispExclaveKitCommandChGetGmcAnalyticsP20sExclaveKitIspCmdHdr
+ __Z40isNewSharedMemoryReplayBufferDumpSkipRawP21ISPExclaveKitDefaults
+ __Z40isNewSharedMemoryReplayBufferDumpSkipYuvP21ISPExclaveKitDefaults
+ __Z41ispExclaveKitCommandChPerceptionConfigSetP20sExclaveKitIspCmdHdr
+ __Z42_ispExclaveKitCommandChPerceptionConfigSetj
+ __Z46ispExclaveKitCommandChRunLightSourceEstimationP20sExclaveKitIspCmdHdr
+ __Z47ispExclaveKitCommandChRunPerceptionWithObjectIDP20sExclaveKitIspCmdHdr
+ __Z49ispExclaveKitCommandChRunDeviceProximityDetectionP20sExclaveKitIspCmdHdr
+ __Z52ispExclaveKitCommandChLightSourceEstimationConfigSetP20sExclaveKitIspCmdHdr
+ __Z55ispExclaveKitCommandChDeviceProximityDetectionConfigSetP20sExclaveKitIspCmdHdr
+ __Z56_ispExclaveKitCommandChDeviceProximityDetectionConfigSetj
+ __Z58ispExclaveKitCommandChLightSourceEstimationConfigSetFinishj
+ __ZN28ISPExclaveKitFileDumpService19waitForPendingDumpsEm
+ __ZN28ISPExclaveKitFileServiceBase24_allocateLocalTempBufferEm
+ ____Z34ispExclaveKitCommandChInitScanModeP20sExclaveKitIspCmdHdr_block_invoke
+ ____Z35ispExclaveKitCommandChRunPerceptionP20sExclaveKitIspCmdHdr_block_invoke
+ ____Z37ispExclaveKitCommandChGetGmcAnalyticsP20sExclaveKitIspCmdHdr_block_invoke
+ ____Z42_ispExclaveKitCommandChPerceptionConfigSetj_block_invoke
+ ____Z46ispExclaveKitCommandChRunLightSourceEstimationP20sExclaveKitIspCmdHdr_block_invoke
+ ____Z47ispExclaveKitCommandChRunPerceptionWithObjectIDP20sExclaveKitIspCmdHdr_block_invoke
+ ____Z49ispExclaveKitCommandChRunDeviceProximityDetectionP20sExclaveKitIspCmdHdr_block_invoke
+ ____Z56_ispExclaveKitCommandChDeviceProximityDetectionConfigSetj_block_invoke
+ ____Z58ispExclaveKitCommandChLightSourceEstimationConfigSetFinishj_block_invoke
+ ____ZL30_ispExclaveKitCommandChRunAnstP26sExclaveKitIspCmdChRunAnst_block_invoke
+ ___applecamera_perceptionmodule_perceptioncroptypes__v_raw_encode_block_invoke
+ ___applecamera_perceptionmodule_perceptioncroptypes__v_visit_block_invoke
+ _applecamera_attentionawarenessmodule_ekattentionawareness_getgmcanalytics
+ _applecamera_attentionawarenessmodule_ekattentionawareness_getgmcanalytics__result_get_success
+ _applecamera_attentionawarenessmodule_ekattentionawareness_initscanmode
+ _applecamera_attentionawarenessmodule_ekattentionawareness_initscanmode__result_get_success
+ _applecamera_attentionawarenessmodule_ekgmcanalyticsoutput__decode
+ _applecamera_deviceproximitydetectionmodule_detecteddevicev2__raw_decode
+ _applecamera_deviceproximitydetectionmodule_ekdeviceproximitydetection__init
+ _applecamera_deviceproximitydetectionmodule_ekdeviceproximitydetection_run
+ _applecamera_deviceproximitydetectionmodule_ekdeviceproximitydetection_run__result_get_success
+ _applecamera_deviceproximitydetectionmodule_ekdeviceproximitydetection_setconfiguration
+ _applecamera_deviceproximitydetectionmodule_ekdeviceproximitydetection_setconfiguration__result_get_success
+ _applecamera_ntkeklightsourceestimationmodule_ispexclavecorechrunkitlightsourceestimationresult__decode
+ _applecamera_ntkeklightsourceestimationmodule_ntkeklightsourceestimation__init
+ _applecamera_ntkeklightsourceestimationmodule_ntkeklightsourceestimation_channelrunlightsourceestimation
+ _applecamera_ntkeklightsourceestimationmodule_ntkeklightsourceestimation_channelrunlightsourceestimation__result_get_success
+ _applecamera_ntkeklightsourceestimationmodule_ntkeklightsourceestimation_channelsetlightsourceestimationals
+ _applecamera_perceptionmodule_ekperception__init
+ _applecamera_perceptionmodule_ekperception_runperception
+ _applecamera_perceptionmodule_ekperception_runperception__result_get_success
+ _applecamera_perceptionmodule_ekperception_setperceptioncroptypes
+ _applecamera_perceptionmodule_ekperception_setperceptioncroptypes__result_get_success
+ _applecamera_perceptionmodule_perceptioncroptypes__v_assign_unowned
+ _applecamera_perceptionmodule_perceptioncroptypes__v_count
+ _applecamera_perceptionmodule_perceptioncroptypes__v_visit
+ _applecamera_perceptionmodule_perceptionreturninfo_detectionserror__get
+ _applecamera_perceptionmodule_perceptionreturninfo_frameskipped__get
+ _applecamera_perceptionmodule_perceptionreturninfo_frameskippedbydecimation__get
+ _applecamera_perceptionmodule_perceptionreturninfo_queuefull__get
+ _applecamera_perceptionmodule_perceptionreturninfo_queueingfailed__get
+ _applecamera_perceptionmodule_perceptionreturninfo_sharedmemorymappingissue__get
+ _applecamera_perceptionmodule_perceptionreturninfo_success__get
+ _dispatch_group_create
+ _dispatch_group_enter
+ _dispatch_group_leave
+ _dispatch_group_wait
+ _memset_pattern16
+ _usleep
- GCC_except_table21
- _OUTLINED_FUNCTION_22
- _OUTLINED_FUNCTION_25
- ____Z29ispExclaveKitCommandChRunAnstP20sExclaveKitIspCmdHdr_block_invoke
- _applecamera_ispexclavekitshared_ekstrobetype__raw_decode
CStrings:
+ "%s:%d - Dump pending host metadata buffer before ChStop, chIdx=%u\n"
+ "%s:%d - ERROR: Device Proximity Detection service not initialized for channel %u\n"
+ "%s:%d - ERROR: ISP_EXCLAVEKIT_CMD_HANDLER_ERR_IDL_CALL_FAIL set cropTypes failed\n"
+ "%s:%d - ERROR: ISP_EXCLAVEKIT_CMD_HANDLER_ERR_WRONG_INPUT, type count %u\n"
+ "%s:%d - ERROR: ISP_EXCLAVEKIT_CMD_HANDLER_ERR_WRONG_INPUT, unknow type %u\n"
+ "%s:%d - ERROR: ISP_EXCLAVEKIT_CMD_HANDLER_ERR_WRONG_INPUT, unknown crop type %u\n"
+ "%s:%d - ERROR: ISP_EXCLAVEKIT_CMD_HANDLER_ERR_WRONG_INPUT, wrong model: %d\n"
+ "%s:%d - ERROR: Perception service not initialized for channel %u\n"
+ "%s:%d - ERROR: unkonw perception return code %llx\n"
+ "%s:%d - ISP_EXCLAVE_KIT_SERVICE_TYPE_DEVICE_PROXIMITY_DETECTION handler is created\n"
+ "%s:%d - ISP_EXCLAVE_KIT_SERVICE_TYPE_LIGHT_SOURCE_ESTIMATION handler is created\n"
+ "%s:%d - ISP_EXCLAVE_KIT_SERVICE_TYPE_PERCEPTION handler is created\n"
+ "%s:%d - Timed out after 5000 ms waiting for pending dumps, chIdx=%zu\n"
+ "%s:%d - [EK] CH: %d frameId: 0x%x bufferTypeIndex = %d dropped: copy out failed (err %d)\n"
+ "%s:%d - [IR-EK] PCEMgr Finished (gmcRunResult=%u)\n"
+ "%s:%d - [IR-EK] getGmcAnalytics\n"
+ "%s:%d - [IR-EK] getGmcAnalytics Finished\n"
+ "%s:%d - [IR-EK] initScanMode\n"
+ "%s:%d - [IR-EK] initScanMode Finished\n"
+ "%s:%d - _isMemoryPortCreated is false for region: %s\n"
+ "%s:%d - after calling off IDL (attempt %u)\n"
+ "%s:%d - before calling off IDL (attempt %u)\n"
+ "%s:%d - call idl after\n"
+ "%s:%d - call idl before\n"
+ "%s:%d - call idl middle\n"
+ "%s:%d - cmd[0x%x]: HW OutstandingRequestCount not drained after %u ms\n"
+ "%s:%d - cmd[0x%x]: HW drained after %u retries\n"
+ "%s:%d - config %u %u %u\n"
+ "%s:%d - create lightSourceEstimationHandler done!\n"
+ "%s:%d - creating shared memory region: %s failed with err: %d, region unavailable on this platform\n"
+ "%s:%d - exclaves_outbound_buffer_copyout failed with err: %d - region %s offset 0x%lx + size %ld %s mapped view of %zu bytes; destination buffer left unwritten\n"
+ "%s:%d - get GMC analytics\n"
+ "%s:%d - init scan mode\n"
+ "%s:%d - lightSourceEstimationHandler %p\n"
+ "%s:%d - perFrameLogEnabled=%d\n"
+ "%s:%d - run perception \n"
+ "%s:%d - run perception with Object ID\n"
+ "%s:%d - run proximity \n"
+ "ISP_EXCLAVEKIT_CMD_CH_DEVICE_PROXIMITY_DETECTION_CONFIG_SET"
+ "ISP_EXCLAVEKIT_CMD_CH_GET_GMC_ANALYTICS"
+ "ISP_EXCLAVEKIT_CMD_CH_INIT_SCAN_MODE"
+ "ISP_EXCLAVEKIT_CMD_CH_LIGHT_SOURCE_ESTIMATION_CONFIG_SET"
+ "ISP_EXCLAVEKIT_CMD_CH_PERCEPTION_CONFIG_SET"
+ "ISP_EXCLAVEKIT_CMD_CH_RUN_DEVICE_PROXIMITY_DETECTION"
+ "ISP_EXCLAVEKIT_CMD_CH_RUN_LIGHT_SOURCE_ESTIMATION"
+ "ISP_EXCLAVEKIT_CMD_CH_RUN_PERCEPTION"
+ "ISP_EXCLAVEKIT_CMD_CH_RUN_PERCEPTION_WITH_OBJECTID"
+ "J490"
+ "J491"
+ "J510"
+ "J511"
+ "J804"
+ "J833"
+ "J834"
+ "K114c"
+ "K114s"
+ "K116c"
+ "K116s"
+ "TB_ASSERT: (applecamera_perceptionmodule_perceptioncroptypes__decode(msg, &item) == TB_ERROR_SUCCESS) && \"failed to decode type: AppleCamera_PerceptionModule.PerceptionCropTypes\""
+ "TB_ASSERT: (applecamera_perceptionmodule_perceptioncroptypes__v_raw_encode(&msg, types) == TB_ERROR_SUCCESS) && \"failed to encode type: AppleCamera_PerceptionModule.PerceptionCropTypes\""
+ "TB_FATAL: invalid result returned from channelRunLightSourceEstimation"
+ "TB_FATAL: invalid result returned from channelRunLightSourceEstimation (%s:%d)\n"
+ "TB_FATAL: invalid result returned from getGmcAnalytics"
+ "TB_FATAL: invalid result returned from getGmcAnalytics (%s:%d)\n"
+ "TB_FATAL: invalid result returned from initScanMode"
+ "TB_FATAL: invalid result returned from initScanMode (%s:%d)\n"
+ "TB_FATAL: invalid result returned from run"
+ "TB_FATAL: invalid result returned from run (%s:%d)\n"
+ "TB_FATAL: invalid result returned from runPerception"
+ "TB_FATAL: invalid result returned from runPerception (%s:%d)\n"
+ "TB_FATAL: invalid result returned from setConfiguration"
+ "TB_FATAL: invalid result returned from setConfiguration (%s:%d)\n"
+ "TB_FATAL: invalid result returned from setPerceptionCropTypes"
+ "TB_FATAL: invalid result returned from setPerceptionCropTypes (%s:%d)\n"
+ "TB_FATAL: invalid tag in `[AppleCamera_PerceptionModule.PerceptionCropTypes]` metadata: 0x%x"
+ "TB_FATAL: invalid tag in `[AppleCamera_PerceptionModule.PerceptionCropTypes]` metadata: 0x%x (%s:%d)\n"
+ "TB_FATAL: overflow detected when adding"
+ "TB_FATAL: overflow detected when adding (%s:%d)\n"
+ "TB_FATAL: overflow detected when multiplying"
+ "TB_FATAL: overflow detected when multiplying (%s:%d)\n"
+ "_ispExclaveKitCommandChDeviceProximityDetectionConfigSet"
+ "_ispExclaveKitCommandChPerceptionConfigSet"
+ "_ispExclaveKitCommandChRunAnst"
+ "exceeds"
+ "is within"
+ "ispExclaveKitCommandChDeviceProximityDetectionConfigSet"
+ "ispExclaveKitCommandChGetGmcAnalytics"
+ "ispExclaveKitCommandChInitScanMode"
+ "ispExclaveKitCommandChLightSourceEstimationConfigSet"
+ "ispExclaveKitCommandChLightSourceEstimationConfigSetFinish"
+ "ispExclaveKitCommandChLightSourceEstimationConfigSetFinish_block_invoke"
+ "ispExclaveKitCommandChPerceptionConfigSet"
+ "ispExclaveKitCommandChRunDeviceProximityDetection"
+ "ispExclaveKitCommandChRunLightSourceEstimation"
+ "ispExclaveKitCommandChRunPerception"
+ "ispExclaveKitCommandChRunPerceptionWithObjectID"
+ "ispExclaveKitCommandChRunPerceptionWithObjectID_block_invoke"
+ "ispExclaveKitCommandChRunPerception_block_invoke"
+ "perFrameLogEnabled"
+ "v12@?0B8"
+ "v160@?0{applecamera_perceptionmodule_ekperception_runperception__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}{applecamera_perceptionmodule_perceptionresult_s={applecamera_exclavesispshared_exclavesispresultcommon_s=QB}{applecamera_perceptionmodule_perceptionreturninfo_s=Q}[30i]})}8"
+ "v24@?0Q8r^{applecamera_anstmodule_anstfacev1502_s=II{applecamera_anstmodule_anstcategory2_s=Q}{applecamera_anstmodule_anstrect2_s=ffff}{applecamera_anstmodule_anstfaceposedegree_s=Q(?={?=I})}{applecamera_anstmodule_anstfaceposedegree_s=Q(?={?=I})}{applecamera_anstmodule_anstfaceposedegree_s=Q(?={?=I})}{applecamera_anstmodule_anstfaceposedegree_s=Q(?={?=I})}{applecamera_anstmodule_anstfaceposedegree_s=Q(?={?=I})}BfB{applecamera_anstmodule_anstconfidence_s=Q}{applecamera_anstmodule_anstconfidence_s=Q}{applecamera_anstmodule_anstconfidence_s=Q}{applecamera_anstmodule_anstconfidence_s=Q}{applecamera_anstmodule_anstconfidence_s=Q}{applecamera_anstmodule_anstconfidence_s=Q}{applecamera_anstmodule_anstconfidence_s=Q}B}16"
+ "v24@?0Q8r^{applecamera_perceptionmodule_perceptioncroptypes_s=Q}16"
+ "v24@?0{applecamera_attentionawarenessmodule_ekattentionawareness_channelrunpce__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}I)}8"
+ "v24@?0{applecamera_attentionawarenessmodule_ekattentionawareness_initscanmode__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}{applecamera_attentionawarenessmodule_ekinitscanmodeoutput_s=B})}8"
+ "v24@?0{applecamera_deviceproximitydetectionmodule_ekdeviceproximitydetection_setconfiguration__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}B)}8"
+ "v24@?0{applecamera_ispexclavekitshared_ekstreamingcontrol_off__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}B)}8"
+ "v24@?0{applecamera_perceptionmodule_ekperception_setperceptioncroptypes__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q})}8"
+ "v264@?0{applecamera_attentionawarenessmodule_ekattentionawareness_getgmcanalytics__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}{applecamera_attentionawarenessmodule_ekgmcanalyticsoutput_s=IBQ{applecamera_attentionawarenessmodule_gmccontrollerstatus_s=Q}QdQdddddBddddQBddddBddddddBIQ})}8"
+ "v344@?0{applecamera_fidflowmodule_ekfidflow_channelrunfidflow__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}{applecamera_fidflowmodule_fidresult_s={applecamera_fidflowmodule_frameinfo_s=Q{applecamera_fidflowmodule_fidframetype_s=Q}II{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}}{applecamera_fidflowmodule_fidstate_s=BI}{applecamera_fidflowmodule_fidattentioninfo_s={applecamera_fidflowmodule_facerectf_s=ffff}{applecamera_fidflowmodule_headpose_s=fffIf}BB}})}8"
+ "v384@?0{applecamera_fidflowmodule_ekfidflow_channelrunattentiondetectv2__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}{applecamera_fidflowmodule_attentiondetectresultv2_s={applecamera_exclavesispshared_exclavesispresultcommon_s=QB}{applecamera_fidflowmodule_frameinfo_s=Q{applecamera_fidflowmodule_fidframetype_s=Q}II{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}}{applecamera_attentionawarenessmodule_attentioninfo2_s=BB{applecamera_attentionawarenessmodule_facerect2_s=ffff{applecamera_attentionawarenessmodule_faceconfidence_s=Q}}{applecamera_attentionawarenessmodule_faceangle2_s=fff{applecamera_attentionawarenessmodule_facedistance_s=Q}}{applecamera_attentionawarenessmodule_faceorientation2_s=Q}}II})}8"
+ "v424@?0{applecamera_deviceproximitydetectionmodule_ekdeviceproximitydetection_run__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}{applecamera_deviceproximitydetectionmodule_ispexclavecorechrunkitdeviceproximitydetectionresult_s={applecamera_exclavesispshared_exclavesispresultcommon_s=QB}{applecamera_deviceproximitydetectionmodule_deviceproximitydetectionresultipcv2_s=BC[4{applecamera_deviceproximitydetectionmodule_detecteddevicev2_s=QQ{applecamera_deviceproximitydetectionmodule_devicefamily_s=Q}[16f]C}]}})}8"
+ "v512@?0{applecamera_ntkeklightsourceestimationmodule_ntkeklightsourceestimation_channelrunlightsourceestimation__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}{applecamera_ntkeklightsourceestimationmodule_ispexclavecorechrunkitlightsourceestimationresult_s={applecamera_exclavesispshared_exclavesispresultcommon_s=QB}[17{applecamera_ntkeklightsourceestimationmodule_ntkeklightsourceestimationunifiedlightinggaussian_s={applecamera_ntkeklightsourceestimationmodule_ntkeklightsourceestimationposition_s=fff}f{applecamera_ntkeklightsourceestimationmodule_ntkeklightsourceestimationrgb_s=fff}}]})}8"
+ "waitForPendingDumps"
- "%s:%d - [IR-EK] PCEMgr Finished\n"
- "%s:%d - _isMemoryPortCreated is false\n"
- "%s:%d - creating shared memory region: %s failed with err: %d\n"
- "%s:%d - exclaves_outbound_buffer_copyout failed with err: %d\n"
- "ispExclaveKitCommandChRunAnst"
- "v24@?0Q8r^{applecamera_anstmodule_anstfacev1502_s=II{applecamera_anstmodule_anstcategory2_s=Q}{applecamera_anstmodule_anstrect2_s=ffff}{applecamera_anstmodule_anstfaceposedegree_s=Q(?={?=I})}{applecamera_anstmodule_anstfaceposedegree_s=Q(?={?=I})}{applecamera_anstmodule_anstfaceposedegree_s=Q(?={?=I})}{applecamera_anstmodule_anstfaceposedegree_s=Q(?={?=I})}{applecamera_anstmodule_anstfaceposedegree_s=Q(?={?=I})}BfB{applecamera_anstmodule_anstconfidence_s=Q}}16"
- "v24@?0{applecamera_attentionawarenessmodule_ekattentionawareness_channelrunpce__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}B)}8"
- "v24@?0{applecamera_ispexclavekitshared_ekstreamingcontrol_off__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q})}8"
- "v280@?0{applecamera_fidflowmodule_ekfidflow_channelrunfidflow__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}{applecamera_fidflowmodule_fidresult_s={applecamera_fidflowmodule_frameinfo_s=Q{applecamera_fidflowmodule_fidframetype_s=Q}II{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}}{applecamera_fidflowmodule_fidstate_s=BI}{applecamera_fidflowmodule_fidattentioninfo_s={applecamera_fidflowmodule_facerectf_s=ffff}{applecamera_fidflowmodule_headpose_s=fffIf}BB}})}8"
- "v320@?0{applecamera_fidflowmodule_ekfidflow_channelrunattentiondetectv2__result_s=C(?={applecamera_exclavesispshared_exclavesisperror_s=Q}{applecamera_fidflowmodule_attentiondetectresultv2_s={applecamera_exclavesispshared_exclavesispresultcommon_s=QB}{applecamera_fidflowmodule_frameinfo_s=Q{applecamera_fidflowmodule_fidframetype_s=Q}II{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}{applecamera_fidflowmodule_bufferdescriptor_s=QQQ{applecamera_fidflowmodule_bufferformatdescriptor_s=IIII{applecamera_fidflowmodule_elementformat_s=Q}{applecamera_fidflowmodule_channellayout_s=Q}I}}}{applecamera_attentionawarenessmodule_attentioninfo2_s=BB{applecamera_attentionawarenessmodule_facerect2_s=ffff{applecamera_attentionawarenessmodule_faceconfidence_s=Q}}{applecamera_attentionawarenessmodule_faceangle2_s=fff{applecamera_attentionawarenessmodule_facedistance_s=Q}}{applecamera_attentionawarenessmodule_faceorientation2_s=Q}}II})}8"
```
