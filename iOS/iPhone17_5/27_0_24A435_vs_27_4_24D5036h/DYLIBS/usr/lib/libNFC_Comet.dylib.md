## libNFC_Comet.dylib

> `/usr/lib/libNFC_Comet.dylib`

```diff

-370.42.1.0.0
-  __TEXT.__text: 0xd6e38
+373.2.1.0.0
+  __TEXT.__text: 0xd68e0
   __TEXT.__const: 0xaa0
-  __TEXT.__cstring: 0x41d46
-  __TEXT.__unwind_info: 0x1398
+  __TEXT.__cstring: 0x42a1e
+  __TEXT.__unwind_info: 0x1390
   __TEXT.__auth_stubs: 0x0
   __DATA_CONST.__const: 0x230
   __DATA_CONST.__got: 0x0
-  __AUTH_CONST.__const: 0x2ee0
+  __AUTH_CONST.__const: 0x2f50
   __AUTH_CONST.__auth_got: 0x160
-  __AUTH.__data: 0x2248
+  __AUTH.__data: 0x21c8
   __DATA.__data: 0x5b1
   __DATA.__common: 0x38
   __DATA.__bss: 0x7e

   __DATA_DIRTY.__bss: 0x27
   - /usr/lib/libNFC_HAL.dylib
   - /usr/lib/libSystem.B.dylib
-  UUID: 329B53E6-3A36-3E70-A322-F5573D0CC94E
-  Functions: 1970
+  UUID: 4684A28D-FF9E-3F18-938E-850D2BFC9373
+  Functions: 1967
   Symbols:   199
-  CStrings:  6277
+  CStrings:  6301
 
CStrings:
+ " Invalid pDevInfo Param.."
+ "Dropping eNciNfc_NfceeDiscReqNtf:                                                                phNfc_e_RfProtocolsUnknownProtocol"
+ "MW Version NFC5.1_R5.34"
+ "phDnldNfc_ProcessExtendedGetInfoPn800A1 - Invalid pBuff or Invalid pSecureFwInfo"
+ "phDnldNfc_ProcessExtendedGetInfoSn450Bx - Invalid pBuff or pSecureFwInfo is invalid"
+ "phFriNfc_Desfire_Process: Invalid Context"
+ "phFriNfc_Desfire_Process: Invalid Response length received: PH_FRINFC_NDEFMAP_DESF_STATE_READ_BIN"
+ "phFriNfc_Desfire_Process: Invalid Response length received: PH_FRINFC_NDEFMAP_DESF_STATE_SELECT_FILE"
+ "phFriNfc_Desfire_Process: Invalid Response length received: PH_FRINFC_NDEFMAP_DESF_STATE_UPDATE_BIN_BEGIN"
+ "phFriNfc_Desfire_Process: Invalid Response length received: PH_FRINFC_NDEFMAP_DESF_STATE_UPDATE_BIN_END"
+ "phFriNfc_Desfire_Process: Invalid Response length received: PH_FRINFC_NDEFMAP_DESF_STATE_UPDATE_BIN_READ_ONLY"
+ "phFriNfc_Desfire_Update_SmartTagCapContainer: Invalid Maximum C-APDU data size or Maximum R-APDU data size in CC file."
+ "phFriNfc_Felica_HChkAttrBlkForWrOp: Invalid Nbw value in Attribute Info Block"
+ "phFriNfc_Felica_HSetTransceiveForRead: Invalid Nbr value in Attribute Info Block"
+ "phFriNfc_Felica_HSetTransceiveForRead: Invalid Nbr value in Attribute Info Block and clamped to maximum value"
+ "phFriNfc_Felica_HUpdateData: Invalid Nbw value in Attribute Info Block and clamped to maximum allowed value"
+ "phFriNfc_Felica_Process: Invalid Context"
+ "phFriNfc_Felica_Process: Invalid Manufacturer ID received: PH_NFCFRI_NDEFMAP_FELI_STATE_ATTR_BLK_WR_BEGIN"
+ "phFriNfc_Felica_Process: Invalid Manufacturer ID received: PH_NFCFRI_NDEFMAP_FELI_STATE_ATTR_BLK_WR_END"
+ "phFriNfc_Felica_Process: Invalid Manufacturer ID received: PH_NFCFRI_NDEFMAP_FELI_STATE_RD_ATTR"
+ "phFriNfc_Felica_Process: Invalid Manufacturer ID received: PH_NFCFRI_NDEFMAP_FELI_STATE_RD_BLOCK"
+ "phFriNfc_Felica_Process: Invalid Manufacturer ID received: PH_NFCFRI_NDEFMAP_FELI_STATE_WR_ATTR_RDONLY"
+ "phFriNfc_Felica_Process: Invalid Manufacturer ID received: PH_NFCFRI_NDEFMAP_FELI_STATE_WR_BLOCK"
+ "phFriNfc_Felica_Process: Invalid Response length received: PH_NFCFRI_NDEFMAP_FELI_STATE_RD_BLOCK"
+ "phFriNfc_Felica_Process: Invalid Status byte or Response length received: PH_NFCFRI_NDEFMAP_FELI_STATE_ATTR_BLK_WR_BEGIN"
+ "phFriNfc_Felica_Process: Invalid Status byte or Response length received: PH_NFCFRI_NDEFMAP_FELI_STATE_ATTR_BLK_WR_END"
+ "phFriNfc_Felica_Process: Invalid Status byte or Response length received: PH_NFCFRI_NDEFMAP_FELI_STATE_RD_ATTR"
+ "phFriNfc_Felica_Process: Invalid Status byte or Response length received: PH_NFCFRI_NDEFMAP_FELI_STATE_WR_ATTR_RDONLY"
+ "phFriNfc_Felica_Process: Invalid Status byte or Response length received: PH_NFCFRI_NDEFMAP_FELI_STATE_WR_BLOCK"
+ "phFriNfc_MfUL_H_CopyRdBytes:ReadBuf overflow prevented (16-byte copy)"
+ "phFriNfc_MfUL_H_CopyRdBytes:ReadBuf overflow prevented (lock/reserved copy)"
+ "phFriNfc_MfUL_H_CpDataToUserBuf:ReadBuf overflow prevented (BytesRemainLinTLV copy)"
+ "phFriNfc_MfUL_H_CpDataToUserBuf:ReadBuf overflow prevented (dwApduBufferSize copy)"
+ "phFriNfc_MfUL_H_findNDEFTLV:Incorrect Lock control TLV length"
+ "phFriNfc_MfUL_H_findNDEFTLV:Incorrect Memory control TLV length"
+ "phFriNfc_MfUL_H_findNDEFTLV:Parse index going out of bounds than the read length"
+ "phFriNfc_MifareStdMap_Process: Invalid Context"
+ "phFriNfc_MifareUL_Process: Invalid Context"
+ "phFriNfc_T5T_H_ProcessDynamicRdNdef: Invalid Context received"
+ "phFriNfc_T5T_H_ProcessDynamicRdNdef: Invalid response length received"
+ "phFriNfc_T5T_H_ProcessDynamicRdNdef: Invalid status or response length received"
+ "phFriNfc_T5T_H_ProcessRdOnlyNdef: Mismatch in expected and received length: PH_FRINFC_MAP_RD_BLK_ZERO"
+ "phFriNfc_T5T_H_ProcessRdOnlyNdef: Mismatch in expected and received length: PH_FRINFC_MAP_WR_BLK_ZERO"
+ "phFriNfc_T5T_H_ProcessWriteNdef: Mismatch in expected and received length"
+ "phFriNfc_T5T_H_ProcessWriteNdef: Write index exceeds buffer size"
+ "phFriNfc_T5T_Process: Invalid Context"
+ "phFriNfc_T5T_Process: Invalid response length received"
+ "phFriNfc_T5T_Process: Mismatch in expected and received length: PH_FRINFC_NDEFMAP_STATE_CHECK_NDEF"
+ "phFriNfc_T5T_Process: Mismatch in expected and received length: PH_FRINFC_NDEFMAP_STATE_READ_NDEF"
+ "phFriNfc_TopazDynamicMap_Process: Invalid Context"
+ "phFriNfc_Tpz_H_GetLockBytesInfo: Lock control tlv count exceeds the limit"
+ "phFriNfc_Tpz_H_GetMemBytesInfo: Memory control tlv count exceeds the limit"
+ "phHciNfc_ProcessClearAllPipeNotifyCmd:unkown NFCEE ID or pReceivedParams/pData is invalid"
+ "phLibNfc_GetEraseCounterSeqComplete: Invalid Buffer"
+ "phLibNfc_Ndef_ReadNdefRsp_Cb: Invalid NDEF Mapping Component Context "
+ "phLibNfc_Ndef_ReadNdefRsp_Cb: LibNfc Stack Shut Down in progress"
+ "phLibNfc_PrepareTransceiveCb: Response length exceeds destination buffer capacity"
+ "phLibNfc_PropMultiTagStatNtfHandler-Corrutped MultiTag NTF received"
+ "phLibNfc_RequestMoreInfo : RID Sequence Dropped due to ongoing SM operation (discovery/stop or pending host command)"
+ "phLibNfc_SM_Main_DiscTransComplete:Invoking callback function, wStatus = "
+ "phLibNfc_SM_Main_InitTransComplete: phLibNfc_SM_eTrigNfccAssertion invoking callback function, wStatus = "
+ "phLibNfc_SM_Main_ListenActiveTransComplete:Invoking callback function, wStatus = "
+ "phLibNfc_SM_Main_ListenReceiveTransComplete:Invoking callback function, wStatus = "
+ "phLibNfc_SM_Main_ListenSendTransComplete:Invoking callback function, wStatus = "
+ "phLibNfc_SM_Main_ListenSleepTransComplete:Invoking callback function, wStatus = "
+ "phLibNfc_SM_Main_PollActiveTransComplete:Invoking callback function, wStatus = "
+ "phLibNfc_SM_Main_PollDiscoveredTransComplete:Invoking callback function, wStatus = "
+ "phLibNfc_SendRallCmd: pDevInfo is NULL"
+ "phLibNfc_SendRidCmd: pDevInfo is NULL"
+ "phNciNfc_CoreSendCb: TML Write SPMI Nack"
+ "phNciNfc_ProcessCustFactPageNtf: Length of payload exceeds total length! or invalid buffer"
+ "procSplitTlv:Incorrect Lock control TLV length"
+ "procSplitTlv:Incorrect Memory control TLV length"
- "****** Multi-Tag Ntf Wait Timer Expired********"
- "Dropping eNciNfc_NfceeDiscReqNtf:                                                            phNfc_e_RfProtocolsUnknownProtocol"
- "MW Version NFC5.1_R5.B"
- "MultiTag Detection NTF Timer Create failed"
- "MultiTag Detection NTF Timer Created Successfully"
- "MultiTag Detection NTF Timer Restarted for extended time"
- "MultiTag Detection NTF Timer Start failed"
- "MultiTag Detection NTF Timer Started"
- "MultiTag Detection NTF Timer failed to start for extended time"
- "MultiTag Detection failed to Enable CRC"
- "RTID feature is not applicable for this platform"
- "Tml write error!"
- "TriggerNfccAssertion:Invoking callback function, wStatus = "
- "[Timeout] hMultiTagNtfWaitTimerId"
- "hMultiTagNtfWaitTimerId"
- "phDnldNfc_ProcessExtendedGetInfoPn800A1 - Invalid pBuff"
- "phDnldNfc_ProcessExtendedGetInfoSn450Bx - Invalid pBuff"
- "phHciNfc_ProcessClearAllPipeNotifyCmd:unkown NFCEE ID"
- "phLibNfc_DeActvNtfRegister_Resp_Cb: State transition target state is "
- "phLibNfc_GenericErrorHandler: Generic error received: MULTI_TAG ERROR"
- "phLibNfc_GenericErrorHandler: Generic error received: UNEXPECTED MULTI TAG DETECTION ERROR"
- "phLibNfc_GenericErrorHandler: phLibNfc_PropMultiTagStatNtfHandler- Independent Prop Tag Detect NTF Rxd"
- "phLibNfc_MultiTagCompleteInit"
- "phLibNfc_MultiTagCompleteInit- GetFwInfoCmd failed"
- "phLibNfc_MultiTagCompleteInit- GetNfccFeatures failed"
- "phLibNfc_MultiTagCompleteInit- INIT Complete failed"
- "phLibNfc_MultiTagCompleteInit- Static Sequence failed"
- "phLibNfc_MultiTagGetFwInfoComplete"
- "phLibNfc_MultiTagGetFwInfoComplete: Libnfc Context is Invalid"
- "phLibNfc_MultiTagGetFwTypeProc"
- "phLibNfc_MultiTagGetFwTypeProc: Libnfc Context is Invalid"
- "phLibNfc_MultiTagGetFwTypeProc: operation failed"
- "phLibNfc_MultiTagGetFwTypeProc: operation success"
- "phLibNfc_MultiTagNtfWaitTimeOutCb"
- "phLibNfc_MultiTagNtfWaitTimeOutCb:Init Failed"
- "phLibNfc_MultiTagNtfWaitTimeOutCb:Invalid Context"
- "phLibNfc_MultiTagNtfWaitTimeOutCb:Power up failed"
- "phLibNfc_MultiTagNtfWaitTimeOutCb:Read Abort failed"
- "phLibNfc_ProcessL2MultitagDebugNtf:Failed to allocate memory for Reader Mode MultiTag events"
- "phLibNfc_PropMultiTagStatNtfHandler- independent Prop Tag Detect NTF Rxd"
- "phLibNfc_PropMultiTagStatNtfHandler-Corrutped MultiTag NTF received, Reset/Boot MW"
- "phLibNfc_RequestMoreInfo : RID Sequence Dropped due to ongoing Discovery Sequence"
- "phLibNfc_SM_InitTrans:MultiTag Detection MW initialization Failed"
- "phLibNfc_SetRtidConfigSeq"
- "phLibNfc_StartRtidDiscSeq"
- "phLibNfc_ValidateRtidConfig"
- "phNciNfc_CoreSendCb: SPMI Nack"
- "phNciNfc_Initialise:Failed to Update Control Packet size"
- "phNciNfc_ProcessCustFactPageNtf: Length of payload exceeds total length!"
```
