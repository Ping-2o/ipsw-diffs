## uarpd

> `/usr/libexec/uarpd`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-1587.2.3.0.0
-  __TEXT.__text: 0xa42ac
-  __TEXT.__auth_stubs: 0xa90
-  __TEXT.__objc_stubs: 0xa7a0
-  __TEXT.__objc_methlist: 0x8820
-  __TEXT.__objc_methname: 0xf56a
-  __TEXT.__objc_classname: 0x1d20
-  __TEXT.__cstring: 0xb112
-  __TEXT.__objc_methtype: 0x2ad1
-  __TEXT.__const: 0x140
-  __TEXT.__gcc_except_tab: 0x1ec
-  __TEXT.__oslogstring: 0x9566
-  __TEXT.__unwind_info: 0x2410
-  __DATA_CONST.__const: 0x10e0
-  __DATA_CONST.__cfstring: 0x56a0
+1587.80.3.0.0
+  __TEXT.__text: 0xa769c
+  __TEXT.__auth_stubs: 0xab0
+  __TEXT.__objc_stubs: 0xae80
+  __TEXT.__objc_methlist: 0x8a88
+  __TEXT.__objc_methname: 0xfc53
+  __TEXT.__objc_classname: 0x1d25
+  __TEXT.__cstring: 0xb7b1
+  __TEXT.__objc_methtype: 0x2b3a
+  __TEXT.__const: 0x138
+  __TEXT.__gcc_except_tab: 0x208
+  __TEXT.__oslogstring: 0x9988
+  __TEXT.__unwind_info: 0x24a8
+  __DATA_CONST.__const: 0x1138
+  __DATA_CONST.__cfstring: 0x5760
   __DATA_CONST.__objc_classlist: 0x610
-  __DATA_CONST.__objc_catlist: 0x10
+  __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x70
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x30

   __DATA_CONST.__objc_arraydata: 0x70
   __DATA_CONST.__objc_arrayobj: 0x30
   __DATA_CONST.__objc_dictobj: 0x28
-  __DATA_CONST.__auth_got: 0x558
-  __DATA_CONST.__got: 0x658
-  __DATA.__objc_const: 0x10910
-  __DATA.__objc_selrefs: 0x3218
-  __DATA.__objc_ivar: 0xb74
+  __DATA_CONST.__auth_got: 0x568
+  __DATA_CONST.__got: 0x668
+  __DATA.__objc_const: 0x10ae0
+  __DATA.__objc_selrefs: 0x33d8
+  __DATA.__objc_ivar: 0xb94
   __DATA.__objc_data: 0x3ca0
   __DATA.__data: 0x548
   __DATA.__bss: 0x1178

   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libpcap.A.dylib
-  UUID: FD09398B-12B7-3E04-8BAB-5994C6DFB049
-  Functions: 3979
-  Symbols:   239
-  CStrings:  5013
+  UUID: 1B01A88E-F616-3D11-90E9-F057BD3C600D
+  Functions: 4046
+  Symbols:   243
+  CStrings:  5142
 
Symbols:
+ _AMAuthInstallSsoSetStealthMode
+ _AMAuthInstallSsoSetToken
+ _OBJC_CLASS_$_NSHashTable
+ _OBJC_CLASS_$_UARPHostEndpointProperties
CStrings:
+ "%s: %@ has no LastDateConnected; pruning legacy entry"
+ "%s: %@ is not under %@, skipping cleanup"
+ "%s: %@, %lu endpoint(s) with transport plumbed"
+ "%s: Cancelling inactivity timer for %@"
+ "%s: Created power assertion for %@"
+ "%s: Endpoint has no config %@, use database entry"
+ "%s: EndpointUUID %@; available firmware %@ is greater than active firmware %@"
+ "%s: EndpointUUID %@; available firmware %@, not greater than active firmware %@"
+ "%s: Failed to create power assertion for %@; error %d"
+ "%s: Failed to release power assertion for %@; error %d"
+ "%s: Failed to remove TMAP ingestion folder at %@, error is %@"
+ "%s: No Firmware Asset for endpoint %@"
+ "%s: No available firmware for endpointUUID is %@"
+ "%s: No power assertion to release for %@"
+ "%s: Not starting pruning timer, paused"
+ "%s: Pausing pruning timer"
+ "%s: Power assertion disabled for %@"
+ "%s: Previous power assertion created for %@"
+ "%s: Released power assertion for %@"
+ "%s: Releasing power assertion for %@"
+ "%s: Request to plumb transport for %@"
+ "%s: Resuming pruning timer"
+ "%s: Taking power assertion for %@"
+ "%s: Transport set to staging only for %@; checking version before requesting to plumb transport"
+ "%s: cannot remove %@, error %@"
+ "%s: database entry %@ not updated for greater active version of %@"
+ "%s: endpointUUID is %@, transportForStagingOnly is not set"
+ "%s: inactivity timer expired for %@"
+ "%s: no firmware available"
+ "%s: tempFolderPath is nil"
+ "-[UARPEndpointLayer3 noFirmwareAvailable]_block_invoke"
+ "-[UARPEndpointLayer3 notifyEndpointRemoteNotResponding]"
+ "-[UARPHostEndpoint activityTimerExpireForSource:]"
+ "-[UARPHostEndpoint hostEndpointAcceptsAssetManagerNotification:]_block_invoke"
+ "-[UARPHostEndpoint hostEndpointAvailable:endpointProperties:]"
+ "-[UARPHostEndpoint hostEndpointNoFirmwareUpdateAvailable]"
+ "-[UARPHostEndpoint hostEndpointTransportAvailable:]"
+ "-[UARPHostEndpoint hostEntryDeviceCheckAvailableFirmware]"
+ "-[UARPHostEndpoint hostEntryDeviceInactivityTimeout]_block_invoke"
+ "-[UARPHostEndpoint hostEntryDeviceNoFirmwareUpdateAvailable]_block_invoke"
+ "-[UARPHostEndpoint layer3EndpointPersonalizationNeeded:asset:]_block_invoke"
+ "-[UARPHostEndpoint layer3EndpointRemoteNotResponding:]"
+ "-[UARPHostEndpoint powerAssertionCreate]"
+ "-[UARPHostEndpoint powerAssertionRelease]"
+ "-[UARPHostManager clearTMAPIngestionFolder]"
+ "-[UARPHostManager createTempFolderTMAPIngestion:error:]"
+ "-[UARPHostManager(HostEndpointNotifications) hostEndpointInactive:]"
+ "-[UARPHostManager(HostEndpointNotifications) hostEndpointTransportPlumbed:]"
+ "-[UARPHostManager(HostEndpointNotifications) hostEndpointTransportPlumbed:]_block_invoke"
+ "-[UARPHostManager(HostEndpointNotifications) hostEndpointTransportUnplumbed:]"
+ "-[UARPHostManager(HostEndpointNotifications) hostEndpointTransportUnplumbed:]_block_invoke"
+ "-[UARPHostManager(HostEndpointNotifications) hostEndpointUnresponsive:]"
+ "-[UARPHostManagerService(UARPEndpointControllerDelegate) uarpHostManagerServiceEndpointInactive:]"
+ "-[UARPHostManagerService(UARPEndpointControllerDelegate) uarpHostManagerServiceEndpointUnresponsive:]"
+ "-[UARPPruner isEndpointDatabaseEntryURLRipeForPruning:baseTime:]"
+ "-[UARPPrunerManager pausePruning]_block_invoke"
+ "-[UARPPrunerManager resumePruning]_block_invoke"
+ "-[UARPPrunerManager startPruningInternal]"
+ "-[UARPSuperBinaryLayer3 cleanupFilesAndFolder]"
+ "@\"NSHashTable\""
+ "AudioAccessory"
+ "Endpoint %@: Remote Not Responding"
+ "LastDateConnected"
+ "LastDateDisconnected"
+ "PreventUserIdleSystemSleep"
+ "T@\"NSData\",&,V_ssoToken"
+ "T@\"NSData\",R,V_ssoToken"
+ "T@\"NSDate\",&,V_lastDateConnected"
+ "T@\"NSDate\",&,V_lastDateDisconnected"
+ "T@\"NSString\",C,V_tmapIngestionFolder"
+ "TmapIngestionFolder"
+ "UARP"
+ "UARP: Failed to set SSO token"
+ "^{uarpPlatformEndpoint={uarpPlatformOptionsObj=IIISCSSSiSSCSCC}^v{uarpPlatformEndpointCallbacks=^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?}C^viI^^{uarpPlatformRemoteEndpoint}^{uarpPlatformAsset}iCi^?S^{uarpLayer2EndpointIDInfo}S^{uarpDownstreamEndpointObj}I^{uarpMemoryTracker}}"
+ "_activityTimer"
+ "_kQueueKey"
+ "_lastDateConnected"
+ "_lastDateDisconnected"
+ "_paused"
+ "_ssoToken"
+ "_tmapIngestionFolder"
+ "_transportPlumbedEndpoints"
+ "activeFirmwareVersionInternal"
+ "activityTimerCancel"
+ "activityTimerCancelOnQueue"
+ "activityTimerExpireForSource:"
+ "activityTimerReset"
+ "cleanupFilesAndFolder"
+ "clearTMAPIngestionFolder"
+ "contentsOfDirectoryAtPath:error:"
+ "createConfig"
+ "createTempFolderTMAPIngestion:error:"
+ "date"
+ "endpointControllerDelegateEndpointInactive:"
+ "endpointControllerDelegateEndpointUnresponsive:"
+ "hasPrefix:"
+ "hashTableWithOptions:"
+ "hostEndpointAcceptsAssetManagerNotification:"
+ "hostEndpointAvailable:endpointProperties:"
+ "hostEndpointDelegateInactivityTimeout:"
+ "hostEndpointDelegateNoFirmwareUpdateAvailable:"
+ "hostEndpointInactive:"
+ "hostEndpointNoFirmwareUpdateAvailable"
+ "hostEndpointTransportAvailable:"
+ "hostEndpointTransportPlumbed:"
+ "hostEndpointTransportUnplumbed:"
+ "hostEndpointUnresponsive:"
+ "hostEntryDeviceCheckAvailableFirmware"
+ "hostEntryDeviceInactivityTimeout"
+ "hostEntryDeviceNoFirmwareUpdateAvailable"
+ "initWithSSOToken:"
+ "isEndpointDatabaseEntryURLRipeForPruning:baseTime:"
+ "isMatchingUUID:"
+ "isURLRipeForPruning:baseTime:"
+ "lastDateConnected"
+ "lastDateDisconnected"
+ "layer2CallbackRemoteNotResponding:length:"
+ "layer3EndpointRemoteNotResponding:"
+ "noFirmwareAvailable"
+ "noSleepWhileStaging"
+ "notifyEndpointRemoteNotResponding"
+ "numPacketRetries"
+ "pausePruning"
+ "requiresStealthMode"
+ "resumePruning"
+ "setLastDateConnected:"
+ "setLastDateDisconnected:"
+ "setSsoToken:"
+ "setTmapIngestionFolder:"
+ "setTransportForStagingOnly:"
+ "ssoToken"
+ "startPruningInternal"
+ "stringByAppendingString:"
+ "timeoutActivity"
+ "timeoutPacketRetry"
+ "tmapIngestionFolder"
+ "tmapingestion"
+ "transportForStagingOnly"
+ "uarpHostManagerServiceEndpointInactive:"
+ "uarpHostManagerServiceEndpointUnresponsive:"
+ "v28@0:8*16I24"
+ "v32@0:8@\"NSUUID\"16@\"UARPHostEndpointProperties\"24"
+ "{uarpPlatformEndpointCallbacks=\"fRequestBuffer\"^?\"fReturnBuffer\"^?\"fRequestAssetBuffer\"^?\"fReturnAssetBuffer\"^?\"fRequestTransmitMsgBuffer\"^?\"fReturnTransmitMsgBuffer\"^?\"fSendMessage\"^?\"fDataTransferPause\"^?\"fDataTransferPauseAck\"^?\"fDataTransferResume\"^?\"fDataTransferResumeAck\"^?\"fSuperBinaryOffered\"^?\"fDynamicAssetOffered\"^?\"fApplyStagedAssets\"^?\"fApplyStagedAssetsResponse\"^?\"fManufacturerName\"^?\"fManufacturerNameResponse\"^?\"fModelName\"^?\"fModelNameResponse\"^?\"fSerialNumber\"^?\"fSerialNumberResponse\"^?\"fHardwareVersion\"^?\"fHardwareVersionResponse\"^?\"fActiveFirmwareVersion2\"^?\"fActiveFirmwareVersionResponse\"^?\"fStagedFirmwareVersion2\"^?\"fStagedFirmwareVersionResponse\"^?\"fLastError\"^?\"fLastErrorResponse\"^?\"fStatisticsResponse\"^?\"fAssetSolicitation\"^?\"fRescindAllAssets\"^?\"fRescindAllAssetsAck\"^?\"fLayer2WatchdogSet\"^?\"fLayer2WatchdogCancel\"^?\"fRemoteNotResponding\"^?\"fMonotonicClockTime\"^?\"fProtocolVersion\"^?\"fFriendlyName\"^?\"fFriendlyNameResponse\"^?\"fDiscoveredEndpointID\"^?\"fDiscoveredComponent\"^?\"fBulkInfoQuery\"^?\"fBulkInfoResponse\"^?\"fDecompressBuffer\"^?\"fCompressBuffer\"^?\"fHashInfo\"^?\"fHashInit\"^?\"fHashUpdate\"^?\"fHashFinal\"^?\"fHashLog\"^?\"fLogPacket\"^?\"fLogError\"^?\"fLogInfo\"^?\"fLogDebug\"^?\"fLogFault\"^?\"fDownstreamDiscovery\"^?\"fDownstreamReachable3\"^?\"fDownstreamUnreachable2\"^?\"fDownstreamReleased2\"^?\"fDownstreamRecvMessage\"^?\"fNoFirmwareUpdateAvailable\"^?\"fVendorSpecificRecvMsg\"^?\"fVendorSpecificCheckExpectedResponse\"^?\"fVendorSpecificCheckValidToSend\"^?\"fVendorSpecificExceededRetries\"^?\"fActiveFirmwareVersion\"^?\"fStagedFirmwareVersion\"^?\"fTxWatchdogSet\"^?\"fTxWatchdogCancel\"^?\"fDownstreamReachable\"^?\"fDownstreamReachable2\"^?\"fDownstreamUnreachable\"^?\"fDownstreamReleased\"^?}"
+ "\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xc31"
- "%s: Endpoint has no config %@ "
- "%s: Request to plumb transport for %@, based on transport policy of %ld"
- "%s: Starting TapToRadar flow if upstream endpoint is in process for %@"
- "%s: Transport Release Policy is Immediate for %@; checking version before requesting to plumb transport"
- "%s: endpointUUID is %@, release transport immediately"
- "%s: endpointUUID is %@, transport release policy is %ld"
- "-[UARPHostEndpoint hostEndpointAcceptsAssetManagerNotification]_block_invoke"
- "-[UARPHostEndpoint hostEndpointAvailable:releasePolicy:endpointProperties:]"
- "-[UARPHostEndpoint hostEndpointTransportAvailable:releasePolicy:]"
- "-[UARPPrunerManager startPruning]_block_invoke"
- "^{uarpPlatformEndpoint={uarpPlatformOptionsObj=IIISCSSSiSSCSCC}^v{uarpPlatformEndpointCallbacks=^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?^?}C^viI^^{uarpPlatformRemoteEndpoint}^{uarpPlatformAsset}iCi^?S^{uarpLayer2EndpointIDInfo}S^{uarpDownstreamEndpointObj}I^{uarpMemoryTracker}}"
- "_transportReleasePolicy"
- "hostEndpointAcceptsAssetManagerNotification"
- "{uarpPlatformEndpointCallbacks=\"fRequestBuffer\"^?\"fReturnBuffer\"^?\"fRequestAssetBuffer\"^?\"fReturnAssetBuffer\"^?\"fRequestTransmitMsgBuffer\"^?\"fReturnTransmitMsgBuffer\"^?\"fSendMessage\"^?\"fDataTransferPause\"^?\"fDataTransferPauseAck\"^?\"fDataTransferResume\"^?\"fDataTransferResumeAck\"^?\"fSuperBinaryOffered\"^?\"fDynamicAssetOffered\"^?\"fApplyStagedAssets\"^?\"fApplyStagedAssetsResponse\"^?\"fManufacturerName\"^?\"fManufacturerNameResponse\"^?\"fModelName\"^?\"fModelNameResponse\"^?\"fSerialNumber\"^?\"fSerialNumberResponse\"^?\"fHardwareVersion\"^?\"fHardwareVersionResponse\"^?\"fActiveFirmwareVersion2\"^?\"fActiveFirmwareVersionResponse\"^?\"fStagedFirmwareVersion2\"^?\"fStagedFirmwareVersionResponse\"^?\"fLastError\"^?\"fLastErrorResponse\"^?\"fStatisticsResponse\"^?\"fAssetSolicitation\"^?\"fRescindAllAssets\"^?\"fRescindAllAssetsAck\"^?\"fLayer2WatchdogSet\"^?\"fLayer2WatchdogCancel\"^?\"fMonotonicClockTime\"^?\"fProtocolVersion\"^?\"fFriendlyName\"^?\"fFriendlyNameResponse\"^?\"fDiscoveredEndpointID\"^?\"fDiscoveredComponent\"^?\"fBulkInfoQuery\"^?\"fBulkInfoResponse\"^?\"fDecompressBuffer\"^?\"fCompressBuffer\"^?\"fHashInfo\"^?\"fHashInit\"^?\"fHashUpdate\"^?\"fHashFinal\"^?\"fHashLog\"^?\"fLogPacket\"^?\"fLogError\"^?\"fLogInfo\"^?\"fLogDebug\"^?\"fLogFault\"^?\"fDownstreamDiscovery\"^?\"fDownstreamReachable3\"^?\"fDownstreamUnreachable2\"^?\"fDownstreamReleased2\"^?\"fDownstreamRecvMessage\"^?\"fNoFirmwareUpdateAvailable\"^?\"fVendorSpecificRecvMsg\"^?\"fVendorSpecificCheckExpectedResponse\"^?\"fVendorSpecificCheckValidToSend\"^?\"fVendorSpecificExceededRetries\"^?\"fActiveFirmwareVersion\"^?\"fStagedFirmwareVersion\"^?\"fTxWatchdogSet\"^?\"fTxWatchdogCancel\"^?\"fDownstreamReachable\"^?\"fDownstreamReachable2\"^?\"fDownstreamUnreachable\"^?\"fDownstreamReleased\"^?}"
- "\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xb31"
```
