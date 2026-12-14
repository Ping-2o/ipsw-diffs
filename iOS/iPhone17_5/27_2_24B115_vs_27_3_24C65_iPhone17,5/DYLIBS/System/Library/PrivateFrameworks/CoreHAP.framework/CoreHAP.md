## CoreHAP

> `/System/Library/PrivateFrameworks/CoreHAP.framework/CoreHAP`

```diff

-1520.2.7.1.3
-  __TEXT.__text: 0x303ee8
-  __TEXT.__objc_methlist: 0x1c9d8
-  __TEXT.__const: 0x1818
+1535.3.8.1.102
+  __TEXT.__text: 0x323d24
+  __TEXT.__objc_methlist: 0x1d550
+  __TEXT.__const: 0x1af0
   __TEXT.__dlopen_cstrs: 0x4e
-  __TEXT.__constg_swiftt: 0xc20
-  __TEXT.__swift5_typeref: 0x533
-  __TEXT.__swift5_builtin: 0xdc
-  __TEXT.__swift5_reflstr: 0x851
-  __TEXT.__swift5_fieldmd: 0x6a4
-  __TEXT.__swift5_assocty: 0x138
-  __TEXT.__swift5_proto: 0x78
-  __TEXT.__swift5_types: 0x5c
-  __TEXT.__cstring: 0x17714
-  __TEXT.__oslogstring: 0x4b2bb
+  __TEXT.__constg_swiftt: 0xe0c
+  __TEXT.__swift5_typeref: 0x58d
+  __TEXT.__swift5_builtin: 0xf0
+  __TEXT.__swift5_reflstr: 0x9a1
+  __TEXT.__swift5_fieldmd: 0x778
+  __TEXT.__swift5_assocty: 0x198
+  __TEXT.__swift5_proto: 0x8c
+  __TEXT.__swift5_types: 0x64
+  __TEXT.__cstring: 0x19382
   __TEXT.__swift5_protos: 0x4
-  __TEXT.__swift5_capture: 0x28c
-  __TEXT.__gcc_except_tab: 0x6f8c
-  __TEXT.__unwind_info: 0x87f0
-  __TEXT.__eh_frame: 0x1078
+  __TEXT.__oslogstring: 0x4ea5d
+  __TEXT.__swift5_capture: 0x350
+  __TEXT.__gcc_except_tab: 0x728c
+  __TEXT.__unwind_info: 0x8d60
+  __TEXT.__eh_frame: 0x10e8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x6300
-  __DATA_CONST.__objc_classlist: 0xda0
-  __DATA_CONST.__objc_catlist: 0x30
+  __DATA_CONST.__const: 0x69e0
+  __DATA_CONST.__objc_classlist: 0xde8
+  __DATA_CONST.__objc_catlist: 0x28
   __DATA_CONST.__objc_protolist: 0x3f0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x98f8
+  __DATA_CONST.__objc_selrefs: 0x9d98
   __DATA_CONST.__objc_protorefs: 0x110
-  __DATA_CONST.__objc_superrefs: 0xbc0
+  __DATA_CONST.__objc_superrefs: 0xc10
   __DATA_CONST.__objc_arraydata: 0x200
-  __DATA_CONST.__got: 0x11c8
-  __AUTH_CONST.__const: 0x1738
-  __AUTH_CONST.__cfstring: 0x117a0
-  __AUTH_CONST.__objc_const: 0x32290
+  __DATA_CONST.__got: 0x1218
+  __AUTH_CONST.__const: 0x1cf8
+  __AUTH_CONST.__cfstring: 0x11c20
+  __AUTH_CONST.__objc_const: 0x33618
   __AUTH_CONST.__weak_auth_got: 0x10
-  __AUTH_CONST.__objc_intobj: 0x750
+  __AUTH_CONST.__objc_intobj: 0x780
   __AUTH_CONST.__objc_floatobj: 0x20
   __AUTH_CONST.__objc_doubleobj: 0x40
   __AUTH_CONST.__objc_arrayobj: 0xc0
-  __AUTH_CONST.__auth_got: 0x1448
-  __AUTH.__objc_data: 0x84c0
+  __AUTH_CONST.__auth_got: 0x14d8
+  __AUTH.__objc_data: 0x8990
   __AUTH.__data: 0x130
   __AUTH.__thread_vars: 0x30
   __AUTH.__thread_bss: 0x28
-  __DATA.__objc_ivar: 0x1e08
-  __DATA.__data: 0x31b8
+  __DATA.__objc_ivar: 0x1edc
+  __DATA.__data: 0x3268
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0x1300
+  __DATA.__bss: 0x1e50
   __DATA.__common: 0x90
   __DATA_DIRTY.__objc_data: 0x1108
   __DATA_DIRTY.__data: 0x48

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 11431
-  Symbols:   18803
-  CStrings:  7784
+  Functions: 11854
+  Symbols:   19373
+  CStrings:  8156
 
Symbols:
+ +[HAP2CoAPIOThread libcoapLogLevel]
+ +[HAP2ThreadNetworkUtil _interfaceContainingIPv6Address:fromInterfaces:]
+ +[HAP2ThreadNetworkUtil isInfraIPv6Address:fromInterfaces:]
+ +[HAPCharacteristicResponseTuple responseTupleForNullValueOfCharacteristic:]
+ +[HAPErrorEntry parsedFromData:error:]
+ +[HAPErrorStatus parsedFromData:error:]
+ +[HAPErrorStatusCodeWrapper parsedFromData:error:]
+ +[HAPIPAddressVersionWrapper parsedFromData:error:]
+ +[HAPNFCTagContents tagContentsWithNDEFMessage:tagIdentifier:technology:]
+ +[HAPNFCTagContents tagContentsWithNDEFMessageData:tagIdentifier:technology:]
+ +[HAPTLVSessionTransportEndpointAddress parsedFromData:error:]
+ +[HAPTLVSessionTransportEndpointEntry parsedFromData:error:]
+ +[HAPTLVSessionTransportEndpointList parsedFromData:error:]
+ -[HAP2AccessoryDNSResolver _beginRetryLadderOnQueue]
+ -[HAP2AccessoryDNSResolver _clearPendingRetryRungOnQueue]
+ -[HAP2AccessoryDNSResolver _fireRetryRungOnQueueWithGeneration:]
+ -[HAP2AccessoryDNSResolver _scheduleNextRetryRungOnQueue]
+ -[HAP2AccessoryServer _cancelAccessoryDiscoveryRetry]
+ -[HAP2AccessoryServer _isKeepAliveActive]
+ -[HAP2AccessoryServer _startConfirming]
+ -[HAP2AccessoryServer accessoryDiscoveryRetryTimer]
+ -[HAP2AccessoryServer failedDiscoveryRetryCount]
+ -[HAP2AccessoryServer setAccessoryDiscoveryRetryTimer:]
+ -[HAP2AccessoryServer setFailedDiscoveryRetryCount:]
+ -[HAP2AccessoryServer(Paired) didChangeLocalEndpoints]
+ -[HAP2AccessoryServer(Paired) didRegisterTransportEndpoints:]
+ -[HAP2AccessoryServer(Paired) notifyReestablishedSecureSession]
+ -[HAP2AccessoryServer(Paired) readLocalEndpointsWithHandler:]
+ -[HAP2AccessoryServer(Paired) timerDidFire:]
+ -[HAP2AccessoryServerController closeClientOnTransport:completion:]
+ -[HAP2AccessoryServerController didRegisterTransportEndpoints:]
+ -[HAP2AccessoryServerController secureTransportDidChangeLocalEndpoints:]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem _restoreTransportDelegate]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem finishWithError:]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem previousTransportDelegate]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem setPreviousTransportDelegate:]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem setTakenOverTransport:]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem setTakeoverTransportDelegate:]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem takenOverTransport]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem takeoverTransportDelegate]
+ -[HAP2AccessoryServerSecureTransportBase closeClientOnTransport:completion:]
+ -[HAP2AccessoryServerSecureTransportBase didRegisterTransportEndpoints:]
+ -[HAP2AccessoryServerSecureTransportBase setSupportsSessionTransportEndpointList:]
+ -[HAP2AccessoryServerSecureTransportBase transportDidChangeLocalEndpoints:]
+ -[HAP2AccessoryServerSecureTransportPairVerify _noteSessionStarted]
+ -[HAP2AccessoryServerSecureTransportPairVerify _reopenWaitMilliseconds]
+ -[HAP2AccessoryServerSecureTransportPairVerify _test_ageLastSessionStartByMilliseconds:]
+ -[HAP2AccessoryServerSecureTransportPairVerify _test_expireReopenWait]
+ -[HAP2AccessoryServerSecureTransportPairVerify didChangeStateWithError:]
+ -[HAP2AccessoryServerTransportBase setSupportsSessionTransportEndpointList:]
+ -[HAP2AccessoryServerTransportBase supportsSessionTransportEndpointList]
+ -[HAP2AccessoryServerTransportCoAP _applyResolverAddressesOffQueue:]
+ -[HAP2AccessoryServerTransportCoAP _claimResolveTimeoutTimerExpecting:]
+ -[HAP2AccessoryServerTransportCoAP _enableRacingOnClient:transportType:]
+ -[HAP2AccessoryServerTransportCoAP _maybeApplyOffQueueWhileAwaitingInitialResolve:]
+ -[HAP2AccessoryServerTransportCoAP _notifyLocalEndpointsChanged]
+ -[HAP2AccessoryServerTransportCoAP _probeAcceptedLinkOnClient:transportType:attemptsLeft:]
+ -[HAP2AccessoryServerTransportCoAP _unsecuredClientWithTransportType:]
+ -[HAP2AccessoryServerTransportCoAP acceptedLinkProbeRetryInterval]
+ -[HAP2AccessoryServerTransportCoAP closeClientOnTransport:completion:]
+ -[HAP2AccessoryServerTransportCoAP didRegisterTransportEndpoints:]
+ -[HAP2AccessoryServerTransportCoAP setAcceptedLinkProbeRetryInterval:]
+ -[HAP2CoAPClient _exchangeLocalCloseQoS:]
+ -[HAP2SerializedOperationQueue _highestUnfinishedQoSClass]
+ -[HAP2SerializedOperationQueue _releaseUnfinishedQoSLevel:]
+ -[HAP2SerializedOperationQueue _stampDiagnosticsOnOperation:enqueueTime:]
+ -[HAP2SerializedOperationQueue _trackUnfinishedOperation:qosClass:]
+ -[HAP2SerializedOperationQueue addConcurrentBlockWithQoS:block:]
+ -[HAP2SerializedOperationQueue highestUnfinishedQoSClass]
+ -[HAP2SerializedOperationQueue performBlockAtHighestUnfinishedQoS:]
+ -[HAPAccessoryPairingRequest bestEffortNetworkCredentials]
+ -[HAPAccessoryPairingRequest requiredNetworkCredentials]
+ -[HAPAccessoryPairingRequest setBestEffortNetworkCredentials:]
+ -[HAPAccessoryPairingRequest setRequiredNetworkCredentials:]
+ -[HAPAccessoryServer didRegisterTransportEndpoints:]
+ -[HAPAccessoryServer readLocalEndpointsWithCompletion:]
+ -[HAPAccessoryServerBrowser pairSetupSession:pairSetupType:features:pairVerifyTLK:pairingRequest:error:]
+ -[HAPAccessoryServerBrowserNFC _beginDiscoveryEpisodePrewarming:]
+ -[HAPAccessoryServerBrowserNFC _isReadingDetectedTagContents]
+ -[HAPAccessoryServerBrowserNFC _reapDetectedServerIfNeeded:]
+ -[HAPAccessoryServerBrowserNFC _scheduleBusyRetry]
+ -[HAPAccessoryServerBrowserNFC _scheduleRearmAfterDelay:]
+ -[HAPAccessoryServerBrowserNFC _startDiscoveringNFCAccessoryServerAsRetry:]
+ -[HAPAccessoryServerBrowserNFC _surfaceServerWithSetupPayload:tagContents:emulatedMFiToken:emulatedMFiTokenUUID:]
+ -[HAPAccessoryServerBrowserNFC busyRetryCount]
+ -[HAPAccessoryServerBrowserNFC commitAwaitingTagServer]
+ -[HAPAccessoryServerBrowserNFC nfcServerDidReleaseReaderAtM4:]
+ -[HAPAccessoryServerBrowserNFC nfcServerDidStartPairing:]
+ -[HAPAccessoryServerBrowserNFC nfcServerNeedsTagForCommit:]
+ -[HAPAccessoryServerBrowserNFC pairingServer]
+ -[HAPAccessoryServerBrowserNFC readsDetectedTagContents]
+ -[HAPAccessoryServerBrowserNFC rearmRetryGeneration]
+ -[HAPAccessoryServerBrowserNFC rearmRetryPending]
+ -[HAPAccessoryServerBrowserNFC setBusyRetryCount:]
+ -[HAPAccessoryServerBrowserNFC setCommitAwaitingTagServer:]
+ -[HAPAccessoryServerBrowserNFC setPairingServer:]
+ -[HAPAccessoryServerBrowserNFC setReadsDetectedTagContents:]
+ -[HAPAccessoryServerBrowserNFC setReadsTagContentsOnDetection:]
+ -[HAPAccessoryServerBrowserNFC setRearmRetryGeneration:]
+ -[HAPAccessoryServerBrowserNFC setRearmRetryPending:]
+ -[HAPAccessoryServerBrowserNFC setTagContentsReadSession:]
+ -[HAPAccessoryServerBrowserNFC tagContentsReadSession]
+ -[HAPAccessoryServerHAP2Adapter accessoryServer:didUpdateLocalEndpoints:registeredEndpoints:]
+ -[HAPAccessoryServerHAP2Adapter accessoryServerReestablishedSecureSession:]
+ -[HAPAccessoryServerHAP2Adapter didRegisterTransportEndpoints:]
+ -[HAPAccessoryServerHAP2Adapter readLocalEndpointsWithCompletion:]
+ -[HAPAccessoryServerNFC _alreadyPairedErrorForPeer:marker:]
+ -[HAPAccessoryServerNFC _armReaderReleaseGraceTimer]
+ -[HAPAccessoryServerNFC _cancelReaderReleaseGrace]
+ -[HAPAccessoryServerNFC _failPairingWithAIDSelectionError:]
+ -[HAPAccessoryServerNFC _finishPairingWithPeerIdentifier:pairingKey:controllerIdentity:]
+ -[HAPAccessoryServerNFC _fireProxMetricBeginPhase:]
+ -[HAPAccessoryServerNFC _fireProxMetricEndPhase:completed:error:]
+ -[HAPAccessoryServerNFC _injectPrefetchedMFiTokenIntoPairSetupSession]
+ -[HAPAccessoryServerNFC _joinSharedCredentialFetchForKey:handler:]
+ -[HAPAccessoryServerNFC _makePairSetupSession]
+ -[HAPAccessoryServerNFC _mayReleaseReaderPastGracePeriod]
+ -[HAPAccessoryServerNFC _parkCommitUntilReadyForTag]
+ -[HAPAccessoryServerNFC _readerReleaseGracePeriodDidEndForGeneration:]
+ -[HAPAccessoryServerNFC _releaseReaderAtM4]
+ -[HAPAccessoryServerNFC _releaseReaderIfM5StillWaiting]
+ -[HAPAccessoryServerNFC _requestSharedNetworkCredentialsForKey:handler:fetch:]
+ -[HAPAccessoryServerNFC _resumePairingWithPeerIdentifier:pairingKey:controllerIdentity:proceed:]
+ -[HAPAccessoryServerNFC _runOnWorkQueue:]
+ -[HAPAccessoryServerNFC _startHAPPairSetupOnWorkQueue]
+ -[HAPAccessoryServerNFC abandonParkedCommit]
+ -[HAPAccessoryServerNFC awaitingTagForCommit]
+ -[HAPAccessoryServerNFC holdsTagThroughM6]
+ -[HAPAccessoryServerNFC isTagSessionOver]
+ -[HAPAccessoryServerNFC nfcM5SendTime]
+ -[HAPAccessoryServerNFC nfcReachedM6]
+ -[HAPAccessoryServerNFC noteReaderSessionEnded]
+ -[HAPAccessoryServerNFC pairSetupSession:lateMFiTokenForM4Hash:completionHandler:]
+ -[HAPAccessoryServerNFC pairVerifyTLKForPairSetupSession:]
+ -[HAPAccessoryServerNFC prefetchedMFiTokenFromM4]
+ -[HAPAccessoryServerNFC prepareForReuseWithReaderSession:]
+ -[HAPAccessoryServerNFC proxPairingMetricDelegateQueue]
+ -[HAPAccessoryServerNFC proxPairingMetricDelegate]
+ -[HAPAccessoryServerNFC readerReleaseGraceElapsed]
+ -[HAPAccessoryServerNFC readerReleaseGracePeriod]
+ -[HAPAccessoryServerNFC releasedReaderAtM4]
+ -[HAPAccessoryServerNFC setAwaitingTagForCommit:]
+ -[HAPAccessoryServerNFC setHoldsTagThroughM6:]
+ -[HAPAccessoryServerNFC setNfcM5SendTime:]
+ -[HAPAccessoryServerNFC setNfcReachedM6:]
+ -[HAPAccessoryServerNFC setPrefetchedMFiTokenFromM4:]
+ -[HAPAccessoryServerNFC setProxPairingMetricDelegate:]
+ -[HAPAccessoryServerNFC setProxPairingMetricDelegateQueue:]
+ -[HAPAccessoryServerNFC setReaderReleaseGraceElapsed:]
+ -[HAPAccessoryServerNFC setReaderReleaseGracePeriod:]
+ -[HAPAccessoryServerNFC setReleasedReaderAtM4:]
+ -[HAPAccessoryServerNFC setTagContents:]
+ -[HAPAccessoryServerNFC tagContents]
+ -[HAPCameraBufferActivityCommandRequest initWithStart:duration:activity:reason:]
+ -[HAPCameraBufferActivityCommandRequest reason]
+ -[HAPCameraBufferActivityCommandRequest setReason:]
+ -[HAPCameraVideoStreamCapabilities initWithIdentifier:quality:width:height:framesPerSecond:averageBitrate:peakBitrate:keyFrameInterval:videoCodec:]
+ -[HAPCameraVideoStreamCapabilities keyFrameInterval]
+ -[HAPCameraVideoStreamCapabilities setKeyFrameInterval:]
+ -[HAPCameraVideoStreamCapabilities setVideoCodec:]
+ -[HAPCameraVideoStreamCapabilities videoCodec]
+ -[HAPCharacteristicResponseTuple setValueIsNull:]
+ -[HAPCharacteristicResponseTuple valueIsNull]
+ -[HAPErrorEntry .cxx_destruct]
+ -[HAPErrorEntry copyWithZone:]
+ -[HAPErrorEntry description]
+ -[HAPErrorEntry errorCode]
+ -[HAPErrorEntry initWithErrorCode:manufacturerErrorInfo:]
+ -[HAPErrorEntry init]
+ -[HAPErrorEntry isEqual:]
+ -[HAPErrorEntry manufacturerErrorInfo]
+ -[HAPErrorEntry parseFromData:error:]
+ -[HAPErrorEntry serializeWithError:]
+ -[HAPErrorEntry setErrorCode:]
+ -[HAPErrorEntry setManufacturerErrorInfo:]
+ -[HAPErrorStatus .cxx_destruct]
+ -[HAPErrorStatus copyWithZone:]
+ -[HAPErrorStatus description]
+ -[HAPErrorStatus errorEntry]
+ -[HAPErrorStatus initWithErrorEntry:]
+ -[HAPErrorStatus init]
+ -[HAPErrorStatus isEqual:]
+ -[HAPErrorStatus parseFromData:error:]
+ -[HAPErrorStatus serializeWithError:]
+ -[HAPErrorStatus setErrorEntry:]
+ -[HAPErrorStatusCodeWrapper copyWithZone:]
+ -[HAPErrorStatusCodeWrapper description]
+ -[HAPErrorStatusCodeWrapper initWithValue:]
+ -[HAPErrorStatusCodeWrapper init]
+ -[HAPErrorStatusCodeWrapper isEqual:]
+ -[HAPErrorStatusCodeWrapper parseFromData:error:]
+ -[HAPErrorStatusCodeWrapper serializeWithError:]
+ -[HAPErrorStatusCodeWrapper setValue:]
+ -[HAPErrorStatusCodeWrapper value]
+ -[HAPIPAddressVersionWrapper copyWithZone:]
+ -[HAPIPAddressVersionWrapper description]
+ -[HAPIPAddressVersionWrapper initWithValue:]
+ -[HAPIPAddressVersionWrapper init]
+ -[HAPIPAddressVersionWrapper isEqual:]
+ -[HAPIPAddressVersionWrapper parseFromData:error:]
+ -[HAPIPAddressVersionWrapper serializeWithError:]
+ -[HAPIPAddressVersionWrapper setValue:]
+ -[HAPIPAddressVersionWrapper value]
+ -[HAPNFCReaderSession readTagContentsWithCompletion:]
+ -[HAPNFCSharedCredentialFetch .cxx_destruct]
+ -[HAPNFCSharedCredentialFetch answer]
+ -[HAPNFCSharedCredentialFetch init]
+ -[HAPNFCSharedCredentialFetch setAnswer:]
+ -[HAPNFCSharedCredentialFetch waitingHandlers]
+ -[HAPNFCTagContents .cxx_destruct]
+ -[HAPNFCTagContents hapSetupPayloadURLString]
+ -[HAPNFCTagContents initWithSetupPayloadURLStrings:mfiToken:mfiTokenUUID:tagIdentifier:technology:]
+ -[HAPNFCTagContents mfiTokenUUID]
+ -[HAPNFCTagContents mfiToken]
+ -[HAPNFCTagContents setupPayloadURLStrings]
+ -[HAPNFCTagContents tagIdentifier]
+ -[HAPNFCTagContents technology]
+ -[HAPTLVSessionTransportEndpointAddress .cxx_destruct]
+ -[HAPTLVSessionTransportEndpointAddress IPAddressVersion]
+ -[HAPTLVSessionTransportEndpointAddress IPAddress]
+ -[HAPTLVSessionTransportEndpointAddress copyWithZone:]
+ -[HAPTLVSessionTransportEndpointAddress description]
+ -[HAPTLVSessionTransportEndpointAddress initWithIPAddressVersion:IPAddress:port:]
+ -[HAPTLVSessionTransportEndpointAddress init]
+ -[HAPTLVSessionTransportEndpointAddress isEqual:]
+ -[HAPTLVSessionTransportEndpointAddress parseFromData:error:]
+ -[HAPTLVSessionTransportEndpointAddress port]
+ -[HAPTLVSessionTransportEndpointAddress serializeWithError:]
+ -[HAPTLVSessionTransportEndpointAddress setIPAddress:]
+ -[HAPTLVSessionTransportEndpointAddress setIPAddressVersion:]
+ -[HAPTLVSessionTransportEndpointAddress setPort:]
+ -[HAPTLVSessionTransportEndpointEntry .cxx_destruct]
+ -[HAPTLVSessionTransportEndpointEntry copyWithZone:]
+ -[HAPTLVSessionTransportEndpointEntry description]
+ -[HAPTLVSessionTransportEndpointEntry endpointAddress]
+ -[HAPTLVSessionTransportEndpointEntry initWithTransportType:endpointAddress:]
+ -[HAPTLVSessionTransportEndpointEntry init]
+ -[HAPTLVSessionTransportEndpointEntry isEqual:]
+ -[HAPTLVSessionTransportEndpointEntry parseFromData:error:]
+ -[HAPTLVSessionTransportEndpointEntry serializeWithError:]
+ -[HAPTLVSessionTransportEndpointEntry setEndpointAddress:]
+ -[HAPTLVSessionTransportEndpointEntry setTransportType:]
+ -[HAPTLVSessionTransportEndpointEntry transportType]
+ -[HAPTLVSessionTransportEndpointList .cxx_destruct]
+ -[HAPTLVSessionTransportEndpointList copyWithZone:]
+ -[HAPTLVSessionTransportEndpointList description]
+ -[HAPTLVSessionTransportEndpointList entries]
+ -[HAPTLVSessionTransportEndpointList initWithEntries:]
+ -[HAPTLVSessionTransportEndpointList init]
+ -[HAPTLVSessionTransportEndpointList isEqual:]
+ -[HAPTLVSessionTransportEndpointList parseFromData:error:]
+ -[HAPTLVSessionTransportEndpointList serializeWithError:]
+ -[HAPTLVSessionTransportEndpointList setEntries:]
+ -[_HAPAccessoryServerBTLE200 _notifyDelegatesOfSecureSessionEstablished]
+ GCC_except_table10129
+ GCC_except_table10167
+ GCC_except_table10204
+ GCC_except_table10332
+ GCC_except_table10334
+ GCC_except_table10336
+ GCC_except_table10338
+ GCC_except_table10340
+ GCC_except_table10342
+ GCC_except_table10344
+ GCC_except_table10350
+ GCC_except_table10352
+ GCC_except_table10355
+ GCC_except_table10357
+ GCC_except_table10359
+ GCC_except_table10366
+ GCC_except_table10372
+ GCC_except_table10377
+ GCC_except_table10380
+ GCC_except_table10385
+ GCC_except_table10390
+ GCC_except_table10393
+ GCC_except_table10396
+ GCC_except_table10422
+ GCC_except_table10425
+ GCC_except_table10470
+ GCC_except_table10471
+ GCC_except_table10472
+ GCC_except_table10474
+ GCC_except_table10475
+ GCC_except_table10477
+ GCC_except_table10478
+ GCC_except_table10479
+ GCC_except_table10481
+ GCC_except_table10482
+ GCC_except_table10484
+ GCC_except_table10488
+ GCC_except_table10489
+ GCC_except_table10495
+ GCC_except_table10547
+ GCC_except_table10554
+ GCC_except_table10665
+ GCC_except_table10667
+ GCC_except_table10669
+ GCC_except_table10672
+ GCC_except_table10674
+ GCC_except_table10676
+ GCC_except_table10678
+ GCC_except_table10679
+ GCC_except_table10686
+ GCC_except_table10688
+ GCC_except_table10689
+ GCC_except_table10737
+ GCC_except_table10739
+ GCC_except_table10741
+ GCC_except_table10743
+ GCC_except_table1100
+ GCC_except_table1102
+ GCC_except_table1660
+ GCC_except_table1665
+ GCC_except_table1667
+ GCC_except_table1681
+ GCC_except_table1693
+ GCC_except_table1695
+ GCC_except_table1697
+ GCC_except_table1699
+ GCC_except_table1829
+ GCC_except_table1833
+ GCC_except_table1835
+ GCC_except_table2063
+ GCC_except_table2283
+ GCC_except_table2285
+ GCC_except_table2290
+ GCC_except_table2296
+ GCC_except_table2298
+ GCC_except_table2304
+ GCC_except_table2306
+ GCC_except_table2310
+ GCC_except_table2318
+ GCC_except_table2322
+ GCC_except_table2328
+ GCC_except_table2330
+ GCC_except_table2332
+ GCC_except_table2334
+ GCC_except_table2340
+ GCC_except_table2344
+ GCC_except_table235
+ GCC_except_table236
+ GCC_except_table2367
+ GCC_except_table237
+ GCC_except_table2375
+ GCC_except_table2382
+ GCC_except_table2433
+ GCC_except_table244
+ GCC_except_table245
+ GCC_except_table252
+ GCC_except_table2549
+ GCC_except_table2553
+ GCC_except_table2554
+ GCC_except_table2556
+ GCC_except_table2558
+ GCC_except_table2570
+ GCC_except_table2575
+ GCC_except_table2579
+ GCC_except_table2582
+ GCC_except_table2584
+ GCC_except_table2587
+ GCC_except_table260
+ GCC_except_table2604
+ GCC_except_table2614
+ GCC_except_table2616
+ GCC_except_table2618
+ GCC_except_table262
+ GCC_except_table2623
+ GCC_except_table2626
+ GCC_except_table2628
+ GCC_except_table2631
+ GCC_except_table2634
+ GCC_except_table2638
+ GCC_except_table264
+ GCC_except_table2640
+ GCC_except_table2643
+ GCC_except_table2646
+ GCC_except_table2648
+ GCC_except_table265
+ GCC_except_table2650
+ GCC_except_table2654
+ GCC_except_table2658
+ GCC_except_table2666
+ GCC_except_table2677
+ GCC_except_table270
+ GCC_except_table2719
+ GCC_except_table2720
+ GCC_except_table2721
+ GCC_except_table2724
+ GCC_except_table2725
+ GCC_except_table2727
+ GCC_except_table2731
+ GCC_except_table2732
+ GCC_except_table2766
+ GCC_except_table2768
+ GCC_except_table2772
+ GCC_except_table2776
+ GCC_except_table279
+ GCC_except_table283
+ GCC_except_table287
+ GCC_except_table289
+ GCC_except_table29
+ GCC_except_table2940
+ GCC_except_table2947
+ GCC_except_table2951
+ GCC_except_table2955
+ GCC_except_table2959
+ GCC_except_table2962
+ GCC_except_table2964
+ GCC_except_table2966
+ GCC_except_table2969
+ GCC_except_table2975
+ GCC_except_table2977
+ GCC_except_table2980
+ GCC_except_table2981
+ GCC_except_table2983
+ GCC_except_table3084
+ GCC_except_table3092
+ GCC_except_table3093
+ GCC_except_table3094
+ GCC_except_table3095
+ GCC_except_table3096
+ GCC_except_table3097
+ GCC_except_table3112
+ GCC_except_table3126
+ GCC_except_table3206
+ GCC_except_table3218
+ GCC_except_table3425
+ GCC_except_table3434
+ GCC_except_table3451
+ GCC_except_table3485
+ GCC_except_table3501
+ GCC_except_table3503
+ GCC_except_table3515
+ GCC_except_table3522
+ GCC_except_table3544
+ GCC_except_table3558
+ GCC_except_table3559
+ GCC_except_table3560
+ GCC_except_table3563
+ GCC_except_table3569
+ GCC_except_table3576
+ GCC_except_table3579
+ GCC_except_table3584
+ GCC_except_table3589
+ GCC_except_table3594
+ GCC_except_table3634
+ GCC_except_table3651
+ GCC_except_table3654
+ GCC_except_table3659
+ GCC_except_table3661
+ GCC_except_table3677
+ GCC_except_table3692
+ GCC_except_table3694
+ GCC_except_table3698
+ GCC_except_table3706
+ GCC_except_table3714
+ GCC_except_table3778
+ GCC_except_table3785
+ GCC_except_table3787
+ GCC_except_table3788
+ GCC_except_table3811
+ GCC_except_table3831
+ GCC_except_table4060
+ GCC_except_table4135
+ GCC_except_table4142
+ GCC_except_table4146
+ GCC_except_table4148
+ GCC_except_table4150
+ GCC_except_table4152
+ GCC_except_table4156
+ GCC_except_table4159
+ GCC_except_table4165
+ GCC_except_table4176
+ GCC_except_table4178
+ GCC_except_table4181
+ GCC_except_table4184
+ GCC_except_table4187
+ GCC_except_table4189
+ GCC_except_table4199
+ GCC_except_table4212
+ GCC_except_table4224
+ GCC_except_table4226
+ GCC_except_table4235
+ GCC_except_table4237
+ GCC_except_table4240
+ GCC_except_table4255
+ GCC_except_table4257
+ GCC_except_table4261
+ GCC_except_table4265
+ GCC_except_table4269
+ GCC_except_table4274
+ GCC_except_table4306
+ GCC_except_table4329
+ GCC_except_table4335
+ GCC_except_table4339
+ GCC_except_table4343
+ GCC_except_table4345
+ GCC_except_table4348
+ GCC_except_table4352
+ GCC_except_table4359
+ GCC_except_table4360
+ GCC_except_table4361
+ GCC_except_table4362
+ GCC_except_table4363
+ GCC_except_table4364
+ GCC_except_table4365
+ GCC_except_table4367
+ GCC_except_table4368
+ GCC_except_table4369
+ GCC_except_table4370
+ GCC_except_table4429
+ GCC_except_table4437
+ GCC_except_table4448
+ GCC_except_table4462
+ GCC_except_table4465
+ GCC_except_table4470
+ GCC_except_table4478
+ GCC_except_table4484
+ GCC_except_table4486
+ GCC_except_table4488
+ GCC_except_table4532
+ GCC_except_table4546
+ GCC_except_table4547
+ GCC_except_table4554
+ GCC_except_table4556
+ GCC_except_table4558
+ GCC_except_table4559
+ GCC_except_table4564
+ GCC_except_table4581
+ GCC_except_table4583
+ GCC_except_table4589
+ GCC_except_table4590
+ GCC_except_table4595
+ GCC_except_table4596
+ GCC_except_table4602
+ GCC_except_table4608
+ GCC_except_table4609
+ GCC_except_table4610
+ GCC_except_table4612
+ GCC_except_table4613
+ GCC_except_table4617
+ GCC_except_table4618
+ GCC_except_table4621
+ GCC_except_table4627
+ GCC_except_table4631
+ GCC_except_table4632
+ GCC_except_table4640
+ GCC_except_table4656
+ GCC_except_table4677
+ GCC_except_table4678
+ GCC_except_table4680
+ GCC_except_table4681
+ GCC_except_table4684
+ GCC_except_table4685
+ GCC_except_table4700
+ GCC_except_table4703
+ GCC_except_table4710
+ GCC_except_table4713
+ GCC_except_table4728
+ GCC_except_table4738
+ GCC_except_table4818
+ GCC_except_table4819
+ GCC_except_table4820
+ GCC_except_table4821
+ GCC_except_table4822
+ GCC_except_table4823
+ GCC_except_table4824
+ GCC_except_table4825
+ GCC_except_table4826
+ GCC_except_table4827
+ GCC_except_table4828
+ GCC_except_table4829
+ GCC_except_table4830
+ GCC_except_table4831
+ GCC_except_table4832
+ GCC_except_table4871
+ GCC_except_table4898
+ GCC_except_table4989
+ GCC_except_table4991
+ GCC_except_table4993
+ GCC_except_table4995
+ GCC_except_table4997
+ GCC_except_table5034
+ GCC_except_table5046
+ GCC_except_table5088
+ GCC_except_table5092
+ GCC_except_table5093
+ GCC_except_table5095
+ GCC_except_table5100
+ GCC_except_table5103
+ GCC_except_table5126
+ GCC_except_table5139
+ GCC_except_table5144
+ GCC_except_table5150
+ GCC_except_table5167
+ GCC_except_table5175
+ GCC_except_table5179
+ GCC_except_table5185
+ GCC_except_table5189
+ GCC_except_table5190
+ GCC_except_table52
+ GCC_except_table5208
+ GCC_except_table5210
+ GCC_except_table5212
+ GCC_except_table5213
+ GCC_except_table5216
+ GCC_except_table5222
+ GCC_except_table5225
+ GCC_except_table5227
+ GCC_except_table5236
+ GCC_except_table5238
+ GCC_except_table5240
+ GCC_except_table5254
+ GCC_except_table5265
+ GCC_except_table5267
+ GCC_except_table5278
+ GCC_except_table5280
+ GCC_except_table5282
+ GCC_except_table5288
+ GCC_except_table5570
+ GCC_except_table5576
+ GCC_except_table5593
+ GCC_except_table5597
+ GCC_except_table5615
+ GCC_except_table5621
+ GCC_except_table5635
+ GCC_except_table5649
+ GCC_except_table5653
+ GCC_except_table567
+ GCC_except_table5771
+ GCC_except_table581
+ GCC_except_table589
+ GCC_except_table618
+ GCC_except_table6232
+ GCC_except_table6236
+ GCC_except_table6239
+ GCC_except_table624
+ GCC_except_table6249
+ GCC_except_table6250
+ GCC_except_table6261
+ GCC_except_table6303
+ GCC_except_table6306
+ GCC_except_table6307
+ GCC_except_table6308
+ GCC_except_table6309
+ GCC_except_table637
+ GCC_except_table639
+ GCC_except_table642
+ GCC_except_table645
+ GCC_except_table6506
+ GCC_except_table6507
+ GCC_except_table6508
+ GCC_except_table6509
+ GCC_except_table6510
+ GCC_except_table6511
+ GCC_except_table6512
+ GCC_except_table6514
+ GCC_except_table6515
+ GCC_except_table6517
+ GCC_except_table6538
+ GCC_except_table6549
+ GCC_except_table655
+ GCC_except_table6556
+ GCC_except_table6559
+ GCC_except_table6562
+ GCC_except_table6566
+ GCC_except_table657
+ GCC_except_table6570
+ GCC_except_table661
+ GCC_except_table668
+ GCC_except_table671
+ GCC_except_table705
+ GCC_except_table715
+ GCC_except_table7163
+ GCC_except_table7164
+ GCC_except_table7183
+ GCC_except_table7193
+ GCC_except_table7196
+ GCC_except_table7201
+ GCC_except_table7204
+ GCC_except_table7209
+ GCC_except_table723
+ GCC_except_table7478
+ GCC_except_table7482
+ GCC_except_table754
+ GCC_except_table7542
+ GCC_except_table7546
+ GCC_except_table7548
+ GCC_except_table7550
+ GCC_except_table757
+ GCC_except_table759
+ GCC_except_table765
+ GCC_except_table767
+ GCC_except_table7767
+ GCC_except_table7775
+ GCC_except_table7777
+ GCC_except_table7781
+ GCC_except_table7787
+ GCC_except_table780
+ GCC_except_table7800
+ GCC_except_table7819
+ GCC_except_table7830
+ GCC_except_table784
+ GCC_except_table7844
+ GCC_except_table7848
+ GCC_except_table7853
+ GCC_except_table7855
+ GCC_except_table7859
+ GCC_except_table7861
+ GCC_except_table788
+ GCC_except_table7937
+ GCC_except_table7944
+ GCC_except_table7948
+ GCC_except_table7949
+ GCC_except_table7950
+ GCC_except_table7951
+ GCC_except_table7960
+ GCC_except_table7976
+ GCC_except_table799
+ GCC_except_table8011
+ GCC_except_table8012
+ GCC_except_table8013
+ GCC_except_table8033
+ GCC_except_table804
+ GCC_except_table8045
+ GCC_except_table8048
+ GCC_except_table8053
+ GCC_except_table8055
+ GCC_except_table8069
+ GCC_except_table807
+ GCC_except_table815
+ GCC_except_table819
+ GCC_except_table825
+ GCC_except_table826
+ GCC_except_table8293
+ GCC_except_table8306
+ GCC_except_table831
+ GCC_except_table8311
+ GCC_except_table8314
+ GCC_except_table8315
+ GCC_except_table8317
+ GCC_except_table8318
+ GCC_except_table832
+ GCC_except_table8320
+ GCC_except_table8350
+ GCC_except_table8372
+ GCC_except_table8376
+ GCC_except_table8380
+ GCC_except_table8385
+ GCC_except_table8389
+ GCC_except_table8393
+ GCC_except_table8397
+ GCC_except_table8409
+ GCC_except_table8411
+ GCC_except_table8413
+ GCC_except_table8441
+ GCC_except_table8453
+ GCC_except_table860
+ GCC_except_table8618
+ GCC_except_table8622
+ GCC_except_table8684
+ GCC_except_table8696
+ GCC_except_table875
+ GCC_except_table876
+ GCC_except_table8789
+ GCC_except_table8790
+ GCC_except_table8791
+ GCC_except_table8792
+ GCC_except_table8793
+ GCC_except_table8795
+ GCC_except_table8860
+ GCC_except_table8874
+ GCC_except_table8875
+ GCC_except_table8882
+ GCC_except_table8883
+ GCC_except_table8890
+ GCC_except_table8903
+ GCC_except_table8909
+ GCC_except_table8911
+ GCC_except_table8913
+ GCC_except_table8916
+ GCC_except_table8923
+ GCC_except_table8929
+ GCC_except_table8944
+ GCC_except_table8947
+ GCC_except_table8948
+ GCC_except_table8953
+ GCC_except_table8956
+ GCC_except_table8963
+ GCC_except_table8966
+ GCC_except_table8980
+ GCC_except_table8987
+ GCC_except_table8993
+ GCC_except_table9002
+ GCC_except_table9004
+ GCC_except_table9008
+ GCC_except_table9009
+ GCC_except_table9016
+ GCC_except_table904
+ GCC_except_table9040
+ GCC_except_table9041
+ GCC_except_table9046
+ GCC_except_table9050
+ GCC_except_table9051
+ GCC_except_table9054
+ GCC_except_table9060
+ GCC_except_table9064
+ GCC_except_table9068
+ GCC_except_table9070
+ GCC_except_table9072
+ GCC_except_table9076
+ GCC_except_table9230
+ GCC_except_table9267
+ GCC_except_table927
+ GCC_except_table9325
+ GCC_except_table9341
+ GCC_except_table9349
+ GCC_except_table9365
+ GCC_except_table9369
+ GCC_except_table9370
+ GCC_except_table9371
+ GCC_except_table9422
+ GCC_except_table9423
+ GCC_except_table9425
+ GCC_except_table9428
+ GCC_except_table9455
+ GCC_except_table946
+ GCC_except_table9461
+ GCC_except_table9481
+ GCC_except_table9499
+ GCC_except_table9500
+ GCC_except_table9501
+ GCC_except_table9506
+ GCC_except_table9507
+ GCC_except_table9508
+ GCC_except_table9511
+ GCC_except_table9515
+ GCC_except_table9519
+ GCC_except_table9520
+ GCC_except_table9522
+ GCC_except_table9530
+ GCC_except_table9531
+ GCC_except_table9534
+ GCC_except_table9537
+ GCC_except_table9539
+ GCC_except_table9541
+ GCC_except_table9544
+ GCC_except_table9548
+ GCC_except_table9553
+ GCC_except_table9554
+ GCC_except_table9555
+ GCC_except_table9571
+ GCC_except_table9573
+ GCC_except_table9576
+ GCC_except_table9582
+ GCC_except_table9590
+ GCC_except_table9595
+ GCC_except_table9601
+ GCC_except_table9607
+ GCC_except_table9619
+ GCC_except_table9620
+ GCC_except_table9625
+ GCC_except_table9637
+ GCC_except_table9638
+ GCC_except_table9641
+ GCC_except_table9643
+ GCC_except_table9645
+ GCC_except_table9649
+ GCC_except_table9670
+ GCC_except_table9672
+ GCC_except_table9673
+ GCC_except_table9699
+ GCC_except_table970
+ GCC_except_table974
+ GCC_except_table9864
+ GCC_except_table988
+ GCC_except_table99
+ GCC_except_table9927
+ GCC_except_table993
+ GCC_except_table9959
+ GCC_except_table9962
+ _HAP2NextSharedWorkloop
+ _HAP2NextSharedWorkloop.nextIndex
+ _HAP2NextSharedWorkloop.onceToken
+ _HAP2NextSharedWorkloop.workloops
+ _HAP2ReopenBackoffMilliseconds
+ _HAP2ResolverDNSSDCode
+ _HAPCharacteristicUUID_ErrorStatus
+ _HAPErrorStatusCodeAsString
+ _HAPIPAddressVersionAsString
+ _HAPMFiTokenUUIDFromWireData
+ _HAPMFiTokenWireUUIDData
+ _HAPNFCIsReaderBusyError
+ _HAPNFCURIScheme
+ _HAPTLVParseLimitedLengthContiguousTLVs
+ _OBJC_CLASS_$_HAPErrorEntry
+ _OBJC_CLASS_$_HAPErrorStatus
+ _OBJC_CLASS_$_HAPErrorStatusCodeWrapper
+ _OBJC_CLASS_$_HAPIPAddressVersionWrapper
+ _OBJC_CLASS_$_HAPNFCSharedCredentialFetch
+ _OBJC_CLASS_$_HAPNFCTagContents
+ _OBJC_CLASS_$_HAPTLVSessionTransportEndpointAddress
+ _OBJC_CLASS_$_HAPTLVSessionTransportEndpointEntry
+ _OBJC_CLASS_$_HAPTLVSessionTransportEndpointList
+ _OBJC_CLASS_$_HMFExponentialBackoffTimer
+ _OBJC_CLASS_$_HMFSystemDefaultNetworkPathMonitor
+ _OBJC_CLASS_$_NFNdefMessage
+ _OBJC_CLASS_$_NSProcessInfo
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._everDelivered
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._isSubscribed
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._retryGeneration
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._retryPending
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._retryRung
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._stopped
+ _OBJC_IVAR_$_HAP2AccessoryServer._accessoryDiscoveryRetryTimer
+ _OBJC_IVAR_$_HAP2AccessoryServer._failedDiscoveryRetryCount
+ _OBJC_IVAR_$_HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem._previousTransportDelegate
+ _OBJC_IVAR_$_HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem._takenOverTransport
+ _OBJC_IVAR_$_HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem._takeoverTransportDelegate
+ _OBJC_IVAR_$_HAP2AccessoryServerSecureTransportPairVerify._lastSessionStartedAt
+ _OBJC_IVAR_$_HAP2AccessoryServerSecureTransportPairVerify._nextOpenAllowedAt
+ _OBJC_IVAR_$_HAP2AccessoryServerSecureTransportPairVerify._quickSessionCount
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportBase._supportsSessionTransportEndpointList
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._acceptedLinkProbeRetryInterval
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._registeredTransportEndpoints
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._resolveTimeoutClaimLock
+ _OBJC_IVAR_$_HAP2CoAPClient._localCloseQoS
+ _OBJC_IVAR_$_HAP2SerializedOperationQueue._unfinishedCountByQoSLevel
+ _OBJC_IVAR_$_HAPAccessoryPairingRequest._bestEffortNetworkCredentials
+ _OBJC_IVAR_$_HAPAccessoryPairingRequest._requiredNetworkCredentials
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._busyRetryCount
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._commitAwaitingTagServer
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._pairingServer
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._readsDetectedTagContents
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._rearmRetryGeneration
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._rearmRetryPending
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._tagContentsReadSession
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._awaitingTagForCommit
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._holdsTagThroughM6
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._nfcM5SendTime
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._nfcReachedM6
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._nfcStateLock
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._prefetchedMFiTokenFromM4
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._proxPairingMetricDelegate
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._proxPairingMetricDelegateQueue
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._readerReleaseGraceElapsed
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._readerReleaseGraceGeneration
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._readerReleaseGracePeriod
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._releasedReaderAtM4
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._sharedCredentialFetches
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._tagContents
+ _OBJC_IVAR_$_HAPCameraBufferActivityCommandRequest._reason
+ _OBJC_IVAR_$_HAPCameraVideoStreamCapabilities._keyFrameInterval
+ _OBJC_IVAR_$_HAPCameraVideoStreamCapabilities._videoCodec
+ _OBJC_IVAR_$_HAPCharacteristicResponseTuple._valueIsNull
+ _OBJC_IVAR_$_HAPErrorEntry._errorCode
+ _OBJC_IVAR_$_HAPErrorEntry._manufacturerErrorInfo
+ _OBJC_IVAR_$_HAPErrorStatus._errorEntry
+ _OBJC_IVAR_$_HAPErrorStatusCodeWrapper._value
+ _OBJC_IVAR_$_HAPIPAddressVersionWrapper._value
+ _OBJC_IVAR_$_HAPNFCSharedCredentialFetch._answer
+ _OBJC_IVAR_$_HAPNFCSharedCredentialFetch._waitingHandlers
+ _OBJC_IVAR_$_HAPNFCTagContents._mfiToken
+ _OBJC_IVAR_$_HAPNFCTagContents._mfiTokenUUID
+ _OBJC_IVAR_$_HAPNFCTagContents._setupPayloadURLStrings
+ _OBJC_IVAR_$_HAPNFCTagContents._tagIdentifier
+ _OBJC_IVAR_$_HAPNFCTagContents._technology
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointAddress._IPAddress
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointAddress._IPAddressVersion
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointAddress._port
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointEntry._endpointAddress
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointEntry._transportType
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointList._entries
+ _OBJC_METACLASS_$_HAPErrorEntry
+ _OBJC_METACLASS_$_HAPErrorStatus
+ _OBJC_METACLASS_$_HAPErrorStatusCodeWrapper
+ _OBJC_METACLASS_$_HAPIPAddressVersionWrapper
+ _OBJC_METACLASS_$_HAPNFCSharedCredentialFetch
+ _OBJC_METACLASS_$_HAPNFCTagContents
+ _OBJC_METACLASS_$_HAPTLVSessionTransportEndpointAddress
+ _OBJC_METACLASS_$_HAPTLVSessionTransportEndpointEntry
+ _OBJC_METACLASS_$_HAPTLVSessionTransportEndpointList
+ __OBJC_$_CLASS_METHODS_HAPErrorEntry
+ __OBJC_$_CLASS_METHODS_HAPErrorStatus
+ __OBJC_$_CLASS_METHODS_HAPErrorStatusCodeWrapper
+ __OBJC_$_CLASS_METHODS_HAPIPAddressVersionWrapper
+ __OBJC_$_CLASS_METHODS_HAPNFCTagContents
+ __OBJC_$_CLASS_METHODS_HAPTLVSessionTransportEndpointAddress
+ __OBJC_$_CLASS_METHODS_HAPTLVSessionTransportEndpointEntry
+ __OBJC_$_CLASS_METHODS_HAPTLVSessionTransportEndpointList
+ __OBJC_$_CLASS_PROP_LIST_HAP2CoAPIOThread
+ __OBJC_$_INSTANCE_METHODS_HAPErrorEntry
+ __OBJC_$_INSTANCE_METHODS_HAPErrorStatus
+ __OBJC_$_INSTANCE_METHODS_HAPErrorStatusCodeWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPIPAddressVersionWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPNFCSharedCredentialFetch
+ __OBJC_$_INSTANCE_METHODS_HAPNFCTagContents
+ __OBJC_$_INSTANCE_METHODS_HAPTLVSessionTransportEndpointAddress
+ __OBJC_$_INSTANCE_METHODS_HAPTLVSessionTransportEndpointEntry
+ __OBJC_$_INSTANCE_METHODS_HAPTLVSessionTransportEndpointList
+ __OBJC_$_INSTANCE_VARIABLES_HAPErrorEntry
+ __OBJC_$_INSTANCE_VARIABLES_HAPErrorStatus
+ __OBJC_$_INSTANCE_VARIABLES_HAPErrorStatusCodeWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPIPAddressVersionWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPNFCSharedCredentialFetch
+ __OBJC_$_INSTANCE_VARIABLES_HAPNFCTagContents
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVSessionTransportEndpointAddress
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVSessionTransportEndpointEntry
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVSessionTransportEndpointList
+ __OBJC_$_PROP_LIST_HAPErrorEntry
+ __OBJC_$_PROP_LIST_HAPErrorStatus
+ __OBJC_$_PROP_LIST_HAPErrorStatusCodeWrapper
+ __OBJC_$_PROP_LIST_HAPIPAddressVersionWrapper
+ __OBJC_$_PROP_LIST_HAPNFCSharedCredentialFetch
+ __OBJC_$_PROP_LIST_HAPNFCTagContents
+ __OBJC_$_PROP_LIST_HAPTLVSessionTransportEndpointAddress
+ __OBJC_$_PROP_LIST_HAPTLVSessionTransportEndpointEntry
+ __OBJC_$_PROP_LIST_HAPTLVSessionTransportEndpointList
+ __OBJC_CLASS_PROTOCOLS_$_HAPErrorEntry
+ __OBJC_CLASS_PROTOCOLS_$_HAPErrorStatus
+ __OBJC_CLASS_PROTOCOLS_$_HAPErrorStatusCodeWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPIPAddressVersionWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVSessionTransportEndpointAddress
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVSessionTransportEndpointEntry
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVSessionTransportEndpointList
+ __OBJC_CLASS_RO_$_HAPErrorEntry
+ __OBJC_CLASS_RO_$_HAPErrorStatus
+ __OBJC_CLASS_RO_$_HAPErrorStatusCodeWrapper
+ __OBJC_CLASS_RO_$_HAPIPAddressVersionWrapper
+ __OBJC_CLASS_RO_$_HAPNFCSharedCredentialFetch
+ __OBJC_CLASS_RO_$_HAPNFCTagContents
+ __OBJC_CLASS_RO_$_HAPTLVSessionTransportEndpointAddress
+ __OBJC_CLASS_RO_$_HAPTLVSessionTransportEndpointEntry
+ __OBJC_CLASS_RO_$_HAPTLVSessionTransportEndpointList
+ __OBJC_METACLASS_RO_$_HAPErrorEntry
+ __OBJC_METACLASS_RO_$_HAPErrorStatus
+ __OBJC_METACLASS_RO_$_HAPErrorStatusCodeWrapper
+ __OBJC_METACLASS_RO_$_HAPIPAddressVersionWrapper
+ __OBJC_METACLASS_RO_$_HAPNFCSharedCredentialFetch
+ __OBJC_METACLASS_RO_$_HAPNFCTagContents
+ __OBJC_METACLASS_RO_$_HAPTLVSessionTransportEndpointAddress
+ __OBJC_METACLASS_RO_$_HAPTLVSessionTransportEndpointEntry
+ __OBJC_METACLASS_RO_$_HAPTLVSessionTransportEndpointList
+ ___110-[HAPAccessoryServerNFC pairSetupSession:didReceiveThreadNetworkConfigurationTLVRequestWithCompletionHandler:]_block_invoke_3
+ ___139-[HAP2AccessoryServerTransportCoAP _executeRacingWithRequest:path:method:messageID:primaryClient:secondaryClient:failoverTimeout:rttStats:]_block_invoke_2
+ ___24-[HAP2CoAPIOThread main]_block_invoke
+ ___41-[HAP2CoAPClient _exchangeLocalCloseQoS:]_block_invoke
+ ___44-[HAP2AccessoryServer(Paired) timerDidFire:]_block_invoke
+ ___44-[HAPAccessoryServerNFC abandonParkedCommit]_block_invoke
+ ___45-[HAP2SerializedOperationQueue addOperation:]_block_invoke_4
+ ___47-[HAPAccessoryServerNFC noteReaderSessionEnded]_block_invoke
+ ___51-[HAPAccessoryServerNFC _fireProxMetricBeginPhase:]_block_invoke
+ ___52-[HAPAccessoryServerBrowserNFC _handleTagDetection:]_block_invoke
+ ___52-[HAPAccessoryServerBrowserNFC _handleTagDetection:]_block_invoke_2
+ ___52-[HAPAccessoryServerNFC _armReaderReleaseGraceTimer]_block_invoke
+ ___52-[HAPAccessoryServerNFC _parkCommitUntilReadyForTag]_block_invoke
+ ___52-[HAPAccessoryServerNFC _parkCommitUntilReadyForTag]_block_invoke_2
+ ___53-[HAPNFCReaderSession readTagContentsWithCompletion:]_block_invoke
+ ___54-[HAP2AccessoryServer(Paired) didChangeLocalEndpoints]_block_invoke
+ ___54-[HAP2AccessoryServer(Paired) didChangeLocalEndpoints]_block_invoke_2
+ ___54-[HAP2AccessoryServerControllerOperation _sendRequest]_block_invoke_3
+ ___54-[HAPAccessoryServerNFC _startHAPPairSetupOnWorkQueue]_block_invoke
+ ___55-[HAPAccessoryServerNFC _releaseReaderIfM5StillWaiting]_block_invoke
+ ___55-[HAPAccessoryServerNFC _releaseReaderIfM5StillWaiting]_block_invoke_2
+ ___56-[HAP2AccessoryServerController _scheduleRestartSession]_block_invoke_3
+ ___56-[HAP2AccessoryServerController _scheduleRestartSession]_block_invoke_4
+ ___57-[HAP2AccessoryDNSResolver _scheduleNextRetryRungOnQueue]_block_invoke
+ ___57-[HAPAccessoryServerBrowserNFC _scheduleRearmAfterDelay:]_block_invoke
+ ___57-[HAPAccessoryServerBrowserNFC nfcServerDidStartPairing:]_block_invoke
+ ___58-[HAP2SerializedOperationQueue _highestUnfinishedQoSClass]_block_invoke
+ ___58-[HAPAccessoryServerNFC pairVerifyTLKForPairSetupSession:]_block_invoke
+ ___58-[HAPAccessoryServerNFC prepareForReuseWithReaderSession:]_block_invoke
+ ___59-[HAP2SerializedOperationQueue _releaseUnfinishedQoSLevel:]_block_invoke
+ ___59-[HAPAccessoryServerBrowserNFC nfcServerNeedsTagForCommit:]_block_invoke
+ ___59-[HAPAccessoryServerNFC _failPairingWithAIDSelectionError:]_block_invoke
+ ___60-[HAP2AccessoryServerController closeSessionWithCompletion:]_block_invoke_2
+ ___61-[HAP2AccessoryServer(Paired) didRegisterTransportEndpoints:]_block_invoke
+ ___61-[HAP2AccessoryServer(Paired) readLocalEndpointsWithHandler:]_block_invoke
+ ___62-[HAPAccessoryServerBrowserNFC nfcServerDidReleaseReaderAtM4:]_block_invoke
+ ___63-[HAP2AccessoryServer(Paired) notifyReestablishedSecureSession]_block_invoke
+ ___63-[HAP2AccessoryServerController didRegisterTransportEndpoints:]_block_invoke
+ ___63-[HAPAccessoryServerBrowserNFC setReadsTagContentsOnDetection:]_block_invoke
+ ___65-[HAP2AccessoryServerController sendProbeOnTransport:completion:]_block_invoke_2
+ ___65-[HAPAccessoryServerNFC _fireProxMetricEndPhase:completed:error:]_block_invoke
+ ___66-[HAP2AccessoryServerTransportCoAP didRegisterTransportEndpoints:]_block_invoke
+ ___67-[HAP2AccessoryServerController closeClientOnTransport:completion:]_block_invoke
+ ___67-[HAP2AccessoryServerController closeClientOnTransport:completion:]_block_invoke_2
+ ___67-[HAP2AccessoryServerSecureTransportPairVerify _noteSessionStarted]_block_invoke
+ ___67-[HAP2SerializedOperationQueue _trackUnfinishedOperation:qosClass:]_block_invoke
+ ___67-[HAP2SerializedOperationQueue _trackUnfinishedOperation:qosClass:]_block_invoke_2
+ ___68-[HAP2AccessoryServerController openTransportWithResume:completion:]_block_invoke_3
+ ___69-[HAP2AccessoryServerSecureTransportPairVerify doOpenWithCompletion:]_block_invoke
+ ___70-[HAP2AccessoryServerControllerOperation _closeSessionWithCompletion:]_block_invoke_3
+ ___70-[HAP2AccessoryServerSecureTransportPairVerify _test_expireReopenWait]_block_invoke
+ ___70-[HAP2AccessoryServerTransportCoAP closeClientOnTransport:completion:]_block_invoke
+ ___71-[HAP2AccessoryServerControllerTimedWriteOperation _sendExecuteRequest]_block_invoke_3
+ ___71-[HAP2AccessoryServerControllerTimedWriteOperation _sendPrepareRequest]_block_invoke_3
+ ___71-[HAP2AccessoryServerSecureTransportPairVerify _reopenWaitMilliseconds]_block_invoke
+ ___72-[HAP2AccessoryServerSecureTransportBase didRegisterTransportEndpoints:]_block_invoke
+ ___72-[_HAPAccessoryServerBTLE200 _notifyDelegatesOfSecureSessionEstablished]_block_invoke
+ ___75-[HAP2AccessoryServerSecureTransportBase transportDidChangeLocalEndpoints:]_block_invoke
+ ___75-[HAPAccessoryServerHAP2Adapter accessoryServerReestablishedSecureSession:]_block_invoke
+ ___76-[HAP2AccessoryServerSecureTransportBase closeClientOnTransport:completion:]_block_invoke
+ ___78-[HAPAccessoryServerNFC _requestSharedNetworkCredentialsForKey:handler:fetch:]_block_invoke
+ ___78-[HAPAccessoryServerNFC _requestSharedNetworkCredentialsForKey:handler:fetch:]_block_invoke_2
+ ___78-[HAPAccessoryServerNFC _requestSharedNetworkCredentialsForKey:handler:fetch:]_block_invoke_3
+ ___78-[HAPAccessoryServerNFC _requestSharedNetworkCredentialsForKey:handler:fetch:]_block_invoke_4
+ ___78-[HAPAccessoryServerNFC _requestSharedNetworkCredentialsForKey:handler:fetch:]_block_invoke_5
+ ___82-[HAPAccessoryServerNFC pairSetupSession:lateMFiTokenForM4Hash:completionHandler:]_block_invoke
+ ___88-[HAP2AccessoryServerSecureTransportPairVerify _test_ageLastSessionStartByMilliseconds:]_block_invoke
+ ___88-[HAPAccessoryServerNFC _finishPairingWithPeerIdentifier:pairingKey:controllerIdentity:]_block_invoke
+ ___90-[HAP2AccessoryServerTransportCoAP _probeAcceptedLinkOnClient:transportType:attemptsLeft:]_block_invoke
+ ___90-[HAP2AccessoryServerTransportCoAP _probeAcceptedLinkOnClient:transportType:attemptsLeft:]_block_invoke_2
+ ___90-[HAPAccessoryServerNFC pairSetupSession:didPairWithPeerIdentifier:ecdsaPairingKey:error:]_block_invoke_2
+ ___90-[HAPAccessoryServerNFC pairSetupSession:didPairWithPeerIdentifier:ecdsaPairingKey:error:]_block_invoke_3
+ ___HAP2NextSharedWorkloop_block_invoke
+ ___block_descriptor_32_e1275_v24?0"HAP2CoAPClient"8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16l
+ ___block_descriptor_40_e8_32s_e68_v16?0?<v?"NSData""NSString""HAPAdditionalWifiData""NSError">8ls32l8
+ ___block_descriptor_40_e8_32w_e39_v24?0"NSDictionary"8"NSDictionary"16lw32l8
+ ___block_descriptor_48_e1275_v24?0"HAP2CoAPClient"8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16l
+ ___block_descriptor_48_e8_32bs40r_e8_v16?0q8ls32l8r40l8
+ ___block_descriptor_48_e8_32bs40w_e1638_v24?0^{coap_context_t={coap_opt_filter_t=S[2S][6C]}^{coap_resource_t}^{coap_resource_t}^{coap_resource_t}^?Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^vI^?^?^?^?^v{coap_dtls_spsk_t=CC[6C]^?^v^?^v{coap_dtls_spsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}IIIIIIQ^{coap_cache_entry_t}^SQ^vI{fd_set=[32i]}{fd_set=[32i]}{fd_set=[32i]}[64^{coap_socket_t}]ICCCCI}8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16lw40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e1638_v24?0^{coap_context_t={coap_opt_filter_t=S[2S][6C]}^{coap_resource_t}^{coap_resource_t}^{coap_resource_t}^?Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^vI^?^?^?^?^v{coap_dtls_spsk_t=CC[6C]^?^v^?^v{coap_dtls_spsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}IIIIIIQ^{coap_cache_entry_t}^SQ^vI{fd_set=[32i]}{fd_set=[32i]}{fd_set=[32i]}[64^{coap_socket_t}]ICCCCI}8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16ls32l8s40l8
+ ___block_descriptor_48_e8_32s40s_e8_v12?0B8ls32l8s40l8
+ ___block_descriptor_48_e8_32s_e17_v16?0"NSError"8ls32l8
+ ___block_descriptor_48_e8_32w40w_e5_v8?0lw32l8w40l8
+ ___block_descriptor_52_e8_32s40r_e5_v8?0lr40l8s32l8
+ ___block_descriptor_52_e8_32s_e28_v32?0"NSOperation"8Q16^B24ls32l8
+ ___block_descriptor_53_e8_32bs40w_e17_v16?0"NSError"8lw40l8s32l8
+ ___block_descriptor_56_e8_32s40s48bs_e1638_v24?0^{coap_context_t={coap_opt_filter_t=S[2S][6C]}^{coap_resource_t}^{coap_resource_t}^{coap_resource_t}^?Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^vI^?^?^?^?^v{coap_dtls_spsk_t=CC[6C]^?^v^?^v{coap_dtls_spsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}IIIIIIQ^{coap_cache_entry_t}^SQ^vI{fd_set=[32i]}{fd_set=[32i]}{fd_set=[32i]}[64^{coap_socket_t}]ICCCCI}8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16ls32l8s48l8s40l8
+ ___block_descriptor_56_e8_32s40s48s_e39_v24?0"HAPNFCTagContents"8"NSError"16ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48s_e67_v40?0"NSData"8"NSString"16"HAPAdditionalWifiData"24"NSError"32ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32w40w_e8_v16?0q8lw32l8w40l8
+ ___block_descriptor_57_e8_32bs40w_e5_v8?0lw40l8s32l8
+ ___block_descriptor_64_e8_32bs40w48w_e5_v8?0lw40l8w48l8s32l8
+ ___block_descriptor_64_e8_32bs40w48w_e8_v12?0B8lw40l8w48l8s32l8
+ ___block_descriptor_64_e8_32s40bs48r_e5_v8?0ls32l8s40l8r48l8
+ ___block_descriptor_64_e8_32s40s48bs56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_64_e8_32s40s48s56s_e68_v16?0?<v?"NSData""NSString""HAPAdditionalWifiData""NSError">8ls32l8s40l8s48l8s56l8
+ ___block_descriptor_64_e8_32s40w_e5_v8?0lw40l8s32l8
+ ___block_descriptor_64_e8_32w40w_e5_v8?0lw32l8w40l8
+ ___block_descriptor_65_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_68_e8_32s40s48bs_e28_v24?0"NSData"8"NSError"16ls32l8s40l8s48l8
+ ___block_descriptor_71_e8_32s40s48s_e1275_v24?0"HAP2CoAPClient"8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40bs48bs56r64w_e5_v8?0lw64l8s40l8r56l8s32l8s48l8
+ ___block_descriptor_72_e8_32s40s48bs56r64w_e5_v8?0lw64l8s48l8s32l8s40l8r56l8
+ ___block_descriptor_72_e8_32s40s48s56w_e5_v8?0lw56l8s32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48w_e5_v8?0ls32l8w48l8s40l8
+ ___block_descriptor_76_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_80_e8_32s40s48s56r64r72r_e39_v32?0"<HAP2AccessoryPrivate>"8Q16^B24lr56l8s32l8s40l8r64l8s48l8r72l8
+ ___block_descriptor_80_e8_32s40s48s56s64s72s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_80_e8_32s40s48s56s64s72s_e8_v12?0B8ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_81_e8_32s40s48s56s64s72s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72s80s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___block_descriptor_88_e8_32s40s48s56w_e28_v24?0"NSData"8"NSError"16ls32l8s40l8w56l8s48l8
+ ___swift_closure_destructor.253Tm
+ ___swift_memcpy24_8
+ _arc4random_uniform
+ _associated conformance So25HAPNetworkCredentialTypesVs10SetAlgebraSCSQ
+ _associated conformance So25HAPNetworkCredentialTypesVs10SetAlgebraSCs25ExpressibleByArrayLiteral
+ _associated conformance So25HAPNetworkCredentialTypesVs9OptionSetSCSY
+ _associated conformance So25HAPNetworkCredentialTypesVs9OptionSetSCs0E7Algebra
+ _b_ipv4
+ _bcst_cnt
+ _cache_ignore_options
+ _check_freshness
+ _check_token_size
+ _cid_track_counter
+ _coap_add_block_b_data
+ _coap_add_data
+ _coap_add_data_large_internal
+ _coap_add_option_internal
+ _coap_address_equals
+ _coap_block_build_body
+ _coap_block_check_lg_xmit_timeouts
+ _coap_block_delete_lg_crcv
+ _coap_block_delete_lg_srcv
+ _coap_block_delete_lg_xmit
+ _coap_block_new_lg_crcv
+ _coap_cache_derive_key_w_ignore
+ _coap_cancel_observe_lkd
+ _coap_check_code_lg_xmit
+ _coap_check_send_need_lg_crcv
+ _coap_check_update_token
+ _coap_client_delay_first
+ _coap_delete_cache_entry
+ _coap_delete_node_lkd
+ _coap_delete_observer_internal
+ _coap_delete_observer_request
+ _coap_digest_update
+ _coap_dtls_close
+ _coap_dtls_establish
+ _coap_dtls_send
+ _coap_encode_var_safe8
+ _coap_endpoint_str
+ _coap_find_lg_xmit_response
+ _coap_find_lg_xmit_response.empty
+ _coap_find_observer_cache_key
+ _coap_get_block_b
+ _coap_get_data_large
+ _coap_get_query
+ _coap_get_resource_from_uri_path_lkd
+ _coap_get_uri_path.hex
+ _coap_handle_event_lkd
+ _coap_handle_request_put_block
+ _coap_handle_request_send_block
+ _coap_handle_response_get_block
+ _coap_insert_option
+ _coap_io_process_with_fds_lkd
+ _coap_is_bcast
+ _coap_is_mcast
+ _coap_layers_coap
+ _coap_netif_close
+ _coap_netif_dgrm_write
+ _coap_notify_observers
+ _coap_opt_encode
+ _coap_option_check_repeatable
+ _coap_pdu_duplicate_lkd
+ _coap_pdu_parse_opt.outbuf
+ _coap_pdu_parse_opt_base
+ _coap_pdu_parse_opt_csm
+ _coap_print_ip_addr
+ _coap_print_wellknown_lkd
+ _coap_print_wellknown_lkd._rt_attributes
+ _coap_prng_default
+ _coap_remove_option
+ _coap_send_ack_lkd
+ _coap_send_internal
+ _coap_send_message_type_lkd
+ _coap_send_test_extended_token
+ _coap_session_apply_rtt_sample
+ _coap_session_disconnected_lkd
+ _coap_session_establish
+ _coap_session_max_pdu_size_lkd
+ _coap_session_release_lkd
+ _coap_session_send_ping_lkd
+ _coap_session_set_ack_timeout
+ _coap_session_set_max_retransmit
+ _coap_socket_connect_udp
+ _coap_socket_recv
+ _coap_split_uri_sub
+ _coap_startup.well_known
+ _coap_update_option
+ _coap_update_token
+ _coap_uri_scheme
+ _dispatch_block_create_with_qos_class
+ _dispatch_get_specific
+ _dispatch_queue_attr_make_initially_inactive
+ _dispatch_queue_set_specific
+ _dispatch_set_qos_class_floor
+ _dispatch_workloop_create
+ _fls
+ _flsll
+ _free_wellknown_response
+ _hnd_get_wellknown_lkd
+ _is_unescaped_in_path
+ _kAccessoryDiscoveryRetryMaximumFailures
+ _kHAP2DNSSDErrorDomain
+ _kHAP2ResolverRetryLadder
+ _kHAPAccessoryServerNFCWorkQueueKey
+ _kHAPNFCThreadCredentialFetchKey_block_invoke._hmf_once_t0
+ _kHAPNFCThreadCredentialFetchKey_block_invoke._hmf_once_v1
+ _last_refresh
+ _localtime_r
+ _logCategory._hmf_once_t940
+ _logCategory._hmf_once_v941
+ _main.onceToken
+ _messageIsPing
+ _msg_code_string
+ _next_option_safe
+ _objc_release_x4
+ _random
+ _resource_uri_wellknown
+ _setup_block_b
+ _srandom
+ _strchr
+ _strcpy
+ _strstr
+ _swift_retain_x1
+ _symbolic Ieg_
+ _symbolic IeyB_
+ _symbolic SbIegy_
+ _symbolic Sd
+ _symbolic SdSg
+ _symbolic _____ 7CoreHAP24HAPSpakePairSetupSessionC8ParkedM533_FFB3B66732484B0775DD4AE3FA14FD0DLLV
+ _symbolic _____ So25HAPNetworkCredentialTypesV
+ _symbolic _____IeyBy_ 10ObjectiveC8ObjCBoolV
+ _symbolic _____Sg 7CoreHAP24HAPSpakePairSetupSessionC8ParkedM533_FFB3B66732484B0775DD4AE3FA14FD0DLLV
+ _symbolic _____Sg So25HAPNetworkCredentialTypesV
+ _symbolic yycSg
+ _track_echo
+ _track_fetch_observe
+ _type_layout_string 7CoreHAP24HAPSpakePairSetupSessionC8ParkedM533_FFB3B66732484B0775DD4AE3FA14FD0DLLV
+ _type_layout_string So25HAPNetworkCredentialTypesV
+ _update_received_blocks
+ _write_char
- -[HAP2AccessoryServer _runLostDiscoveryAdvertisementSideEffectsWithWillSleep:]
- -[HAP2SerializedOperationQueue _applyCallerQoSToOperations:]
- -[HAP2SerializedOperationQueue _stampDiagnosticsOnOperations:]
- -[HAP2SerializedOperationQueue addConcurrentBlock:qos:]
- -[HAP2SerializedOperationQueue addConcurrentOperation:]
- -[HAPAccessoryServer pairSetupM1ToM4Completed]
- -[HAPAccessoryServer pairSetupM1ToM4DurationMS]
- -[HAPAccessoryServer pairSetupM1ToM4Error]
- -[HAPAccessoryServer pairSetupM5ToM6Completed]
- -[HAPAccessoryServer pairSetupM5ToM6DurationMS]
- -[HAPAccessoryServer pairSetupM5ToM6Error]
- -[HAPAccessoryServer setPairSetupM1ToM4Completed:]
- -[HAPAccessoryServer setPairSetupM1ToM4DurationMS:]
- -[HAPAccessoryServer setPairSetupM1ToM4Error:]
- -[HAPAccessoryServer setPairSetupM5ToM6Completed:]
- -[HAPAccessoryServer setPairSetupM5ToM6DurationMS:]
- -[HAPAccessoryServer setPairSetupM5ToM6Error:]
- -[HAPAccessoryServer setTokenAuthCompleted:]
- -[HAPAccessoryServer setTokenAuthDurationMS:]
- -[HAPAccessoryServer setTokenAuthError:]
- -[HAPAccessoryServer tokenAuthCompleted]
- -[HAPAccessoryServer tokenAuthDurationMS]
- -[HAPAccessoryServer tokenAuthError]
- -[HAPAccessoryServerBrowser pairSetupSession:pairSetupType:features:pairVerifyTLK:error:]
- -[HAPAccessoryServerBrowserNFC _reapPrewarmServerIfNeeded]
- -[HAPAccessoryServerHAP2Adapter accessoryServer:didUpdateLocalEndpoints:]
- -[HAPAccessoryServerIP ensureNetworkMonitor]
- -[HAPAccessoryServerIP networkMonitor]
- -[HAPAccessoryServerNFC _captureProxPairSetupPhaseTimingsAsOf:pairSetupReachedM6:phaseError:]
- -[HAPAccessoryServerNFC _resetProxPairSetupPhaseOutputs]
- -[HAPAccessoryServerNFC _resetTokenAuthOutputs]
- -[HAPCameraBufferActivityCommandRequest initWithStart:duration:activity:]
- -[HAPCameraVideoStreamCapabilities initWithIdentifier:quality:width:height:framesPerSecond:averageBitrate:peakBitrate:]
- -[HAPSystemKeychainStore allLegacyAccessoryPairingKeys]
- -[HAPSystemKeychainStore deletePairingKeysForAccessory:error:]
- -[HAPSystemKeychainStore readAccessoryPairingKeyForAccessory:error:]
- -[HMFPairingIdentity(HAPKeyStore) isControllerKey]
- GCC_except_table10019
- GCC_except_table10097
- GCC_except_table10099
- GCC_except_table10101
- GCC_except_table10103
- GCC_except_table10105
- GCC_except_table10107
- GCC_except_table10109
- GCC_except_table10115
- GCC_except_table10117
- GCC_except_table10120
- GCC_except_table10122
- GCC_except_table10124
- GCC_except_table10131
- GCC_except_table10137
- GCC_except_table10142
- GCC_except_table10145
- GCC_except_table10150
- GCC_except_table10155
- GCC_except_table10158
- GCC_except_table10161
- GCC_except_table10187
- GCC_except_table10190
- GCC_except_table10191
- GCC_except_table10230
- GCC_except_table10231
- GCC_except_table10232
- GCC_except_table10234
- GCC_except_table10235
- GCC_except_table10237
- GCC_except_table10238
- GCC_except_table10239
- GCC_except_table10241
- GCC_except_table10242
- GCC_except_table10244
- GCC_except_table10248
- GCC_except_table10249
- GCC_except_table10253
- GCC_except_table10304
- GCC_except_table10311
- GCC_except_table10419
- GCC_except_table10421
- GCC_except_table10423
- GCC_except_table10428
- GCC_except_table10430
- GCC_except_table10432
- GCC_except_table10433
- GCC_except_table10440
- GCC_except_table10442
- GCC_except_table10443
- GCC_except_table1131
- GCC_except_table1133
- GCC_except_table1200
- GCC_except_table1202
- GCC_except_table1204
- GCC_except_table1206
- GCC_except_table1746
- GCC_except_table1751
- GCC_except_table1753
- GCC_except_table1767
- GCC_except_table1779
- GCC_except_table1781
- GCC_except_table1783
- GCC_except_table1785
- GCC_except_table18
- GCC_except_table1915
- GCC_except_table1919
- GCC_except_table1921
- GCC_except_table2123
- GCC_except_table224
- GCC_except_table225
- GCC_except_table226
- GCC_except_table233
- GCC_except_table2339
- GCC_except_table234
- GCC_except_table2341
- GCC_except_table2346
- GCC_except_table2360
- GCC_except_table2362
- GCC_except_table2366
- GCC_except_table2374
- GCC_except_table2378
- GCC_except_table2384
- GCC_except_table2388
- GCC_except_table2396
- GCC_except_table240
- GCC_except_table2400
- GCC_except_table2408
- GCC_except_table241
- GCC_except_table2410
- GCC_except_table2423
- GCC_except_table243
- GCC_except_table2431
- GCC_except_table2438
- GCC_except_table2442
- GCC_except_table2446
- GCC_except_table246
- GCC_except_table2487
- GCC_except_table249
- GCC_except_table253
- GCC_except_table259
- GCC_except_table2606
- GCC_except_table2610
- GCC_except_table2611
- GCC_except_table2613
- GCC_except_table2615
- GCC_except_table2627
- GCC_except_table2632
- GCC_except_table2636
- GCC_except_table2639
- GCC_except_table2641
- GCC_except_table2644
- GCC_except_table2661
- GCC_except_table2671
- GCC_except_table2673
- GCC_except_table2675
- GCC_except_table2680
- GCC_except_table2683
- GCC_except_table2685
- GCC_except_table2688
- GCC_except_table2691
- GCC_except_table2695
- GCC_except_table2697
- GCC_except_table2700
- GCC_except_table2703
- GCC_except_table2705
- GCC_except_table2707
- GCC_except_table2711
- GCC_except_table2715
- GCC_except_table272
- GCC_except_table2734
- GCC_except_table276
- GCC_except_table2777
- GCC_except_table2778
- GCC_except_table2779
- GCC_except_table278
- GCC_except_table2781
- GCC_except_table2782
- GCC_except_table2783
- GCC_except_table2785
- GCC_except_table2789
- GCC_except_table2790
- GCC_except_table2816
- GCC_except_table2820
- GCC_except_table2824
- GCC_except_table2988
- GCC_except_table2995
- GCC_except_table2999
- GCC_except_table3003
- GCC_except_table3007
- GCC_except_table3010
- GCC_except_table3012
- GCC_except_table3014
- GCC_except_table3017
- GCC_except_table3023
- GCC_except_table3025
- GCC_except_table3028
- GCC_except_table3029
- GCC_except_table3031
- GCC_except_table3132
- GCC_except_table3140
- GCC_except_table3141
- GCC_except_table3142
- GCC_except_table3143
- GCC_except_table3144
- GCC_except_table3145
- GCC_except_table3160
- GCC_except_table3174
- GCC_except_table3254
- GCC_except_table3266
- GCC_except_table3471
- GCC_except_table3480
- GCC_except_table3497
- GCC_except_table3531
- GCC_except_table3547
- GCC_except_table3549
- GCC_except_table3561
- GCC_except_table3568
- GCC_except_table3590
- GCC_except_table3604
- GCC_except_table3605
- GCC_except_table3606
- GCC_except_table3609
- GCC_except_table3615
- GCC_except_table3622
- GCC_except_table3625
- GCC_except_table3630
- GCC_except_table3635
- GCC_except_table3640
- GCC_except_table3680
- GCC_except_table3697
- GCC_except_table3700
- GCC_except_table3705
- GCC_except_table3707
- GCC_except_table3723
- GCC_except_table3737
- GCC_except_table3739
- GCC_except_table3743
- GCC_except_table3751
- GCC_except_table3759
- GCC_except_table3823
- GCC_except_table3830
- GCC_except_table3832
- GCC_except_table3833
- GCC_except_table3856
- GCC_except_table3876
- GCC_except_table41
- GCC_except_table4104
- GCC_except_table4194
- GCC_except_table4196
- GCC_except_table4200
- GCC_except_table4203
- GCC_except_table4220
- GCC_except_table4222
- GCC_except_table4225
- GCC_except_table4230
- GCC_except_table4233
- GCC_except_table4234
- GCC_except_table4236
- GCC_except_table4253
- GCC_except_table4256
- GCC_except_table4267
- GCC_except_table4268
- GCC_except_table4270
- GCC_except_table4272
- GCC_except_table4275
- GCC_except_table4279
- GCC_except_table4281
- GCC_except_table4284
- GCC_except_table4299
- GCC_except_table4301
- GCC_except_table4305
- GCC_except_table4309
- GCC_except_table4313
- GCC_except_table4318
- GCC_except_table4331
- GCC_except_table4373
- GCC_except_table4379
- GCC_except_table4383
- GCC_except_table4387
- GCC_except_table4389
- GCC_except_table4392
- GCC_except_table4394
- GCC_except_table4396
- GCC_except_table4403
- GCC_except_table4404
- GCC_except_table4405
- GCC_except_table4406
- GCC_except_table4407
- GCC_except_table4409
- GCC_except_table4410
- GCC_except_table4411
- GCC_except_table4412
- GCC_except_table4498
- GCC_except_table4500
- GCC_except_table4501
- GCC_except_table4502
- GCC_except_table4503
- GCC_except_table4504
- GCC_except_table4505
- GCC_except_table4506
- GCC_except_table4507
- GCC_except_table4508
- GCC_except_table4509
- GCC_except_table4510
- GCC_except_table4511
- GCC_except_table4512
- GCC_except_table4551
- GCC_except_table4578
- GCC_except_table4669
- GCC_except_table4671
- GCC_except_table4673
- GCC_except_table4708
- GCC_except_table4719
- GCC_except_table4748
- GCC_except_table4759
- GCC_except_table4773
- GCC_except_table4776
- GCC_except_table4781
- GCC_except_table4789
- GCC_except_table4795
- GCC_except_table4797
- GCC_except_table4799
- GCC_except_table4810
- GCC_except_table4843
- GCC_except_table4846
- GCC_except_table4847
- GCC_except_table4853
- GCC_except_table4855
- GCC_except_table4861
- GCC_except_table4862
- GCC_except_table4867
- GCC_except_table4868
- GCC_except_table4874
- GCC_except_table4883
- GCC_except_table4884
- GCC_except_table4885
- GCC_except_table4886
- GCC_except_table4887
- GCC_except_table4888
- GCC_except_table4889
- GCC_except_table4895
- GCC_except_table4902
- GCC_except_table4906
- GCC_except_table4907
- GCC_except_table4921
- GCC_except_table4937
- GCC_except_table4954
- GCC_except_table4955
- GCC_except_table4957
- GCC_except_table4958
- GCC_except_table4961
- GCC_except_table4962
- GCC_except_table4977
- GCC_except_table4992
- GCC_except_table4999
- GCC_except_table5019
- GCC_except_table5029
- GCC_except_table5031
- GCC_except_table5101
- GCC_except_table5102
- GCC_except_table5104
- GCC_except_table5124
- GCC_except_table5127
- GCC_except_table5130
- GCC_except_table5135
- GCC_except_table5157
- GCC_except_table5159
- GCC_except_table5162
- GCC_except_table5174
- GCC_except_table5182
- GCC_except_table5192
- GCC_except_table5193
- GCC_except_table5196
- GCC_except_table5197
- GCC_except_table5215
- GCC_except_table5217
- GCC_except_table5219
- GCC_except_table5220
- GCC_except_table5223
- GCC_except_table5229
- GCC_except_table5232
- GCC_except_table5234
- GCC_except_table5241
- GCC_except_table5245
- GCC_except_table5248
- GCC_except_table5259
- GCC_except_table5270
- GCC_except_table5272
- GCC_except_table5283
- GCC_except_table5285
- GCC_except_table5287
- GCC_except_table5293
- GCC_except_table547
- GCC_except_table5575
- GCC_except_table5581
- GCC_except_table5598
- GCC_except_table5602
- GCC_except_table5620
- GCC_except_table5626
- GCC_except_table5640
- GCC_except_table5654
- GCC_except_table5658
- GCC_except_table571
- GCC_except_table579
- GCC_except_table5802
- GCC_except_table608
- GCC_except_table615
- GCC_except_table6260
- GCC_except_table6269
- GCC_except_table627
- GCC_except_table6270
- GCC_except_table628
- GCC_except_table6280
- GCC_except_table630
- GCC_except_table6322
- GCC_except_table6325
- GCC_except_table6326
- GCC_except_table6327
- GCC_except_table6328
- GCC_except_table633
- GCC_except_table646
- GCC_except_table648
- GCC_except_table6493
- GCC_except_table6494
- GCC_except_table6495
- GCC_except_table6496
- GCC_except_table6497
- GCC_except_table6498
- GCC_except_table6499
- GCC_except_table6500
- GCC_except_table6502
- GCC_except_table652
- GCC_except_table6523
- GCC_except_table6534
- GCC_except_table6536
- GCC_except_table6541
- GCC_except_table6544
- GCC_except_table6547
- GCC_except_table6555
- GCC_except_table659
- GCC_except_table662
- GCC_except_table696
- GCC_except_table706
- GCC_except_table7106
- GCC_except_table7107
- GCC_except_table7126
- GCC_except_table7136
- GCC_except_table7139
- GCC_except_table714
- GCC_except_table7144
- GCC_except_table7147
- GCC_except_table7152
- GCC_except_table741
- GCC_except_table7421
- GCC_except_table7425
- GCC_except_table745
- GCC_except_table748
- GCC_except_table7485
- GCC_except_table7489
- GCC_except_table7491
- GCC_except_table7493
- GCC_except_table756
- GCC_except_table758
- GCC_except_table7708
- GCC_except_table771
- GCC_except_table7716
- GCC_except_table7718
- GCC_except_table7720
- GCC_except_table7722
- GCC_except_table7728
- GCC_except_table7741
- GCC_except_table775
- GCC_except_table7759
- GCC_except_table7765
- GCC_except_table7783
- GCC_except_table7788
- GCC_except_table779
- GCC_except_table7790
- GCC_except_table7794
- GCC_except_table7796
- GCC_except_table789
- GCC_except_table7890
- GCC_except_table7897
- GCC_except_table790
- GCC_except_table7901
- GCC_except_table7902
- GCC_except_table7903
- GCC_except_table7904
- GCC_except_table7911
- GCC_except_table7927
- GCC_except_table795
- GCC_except_table7962
- GCC_except_table7963
- GCC_except_table7964
- GCC_except_table7984
- GCC_except_table7996
- GCC_except_table7999
- GCC_except_table8004
- GCC_except_table8006
- GCC_except_table801
- GCC_except_table8020
- GCC_except_table806
- GCC_except_table816
- GCC_except_table817
- GCC_except_table822
- GCC_except_table823
- GCC_except_table8244
- GCC_except_table8257
- GCC_except_table8262
- GCC_except_table8265
- GCC_except_table8266
- GCC_except_table8268
- GCC_except_table8269
- GCC_except_table8271
- GCC_except_table8301
- GCC_except_table8323
- GCC_except_table8327
- GCC_except_table8331
- GCC_except_table8336
- GCC_except_table8340
- GCC_except_table8344
- GCC_except_table8348
- GCC_except_table8352
- GCC_except_table8360
- GCC_except_table8362
- GCC_except_table8364
- GCC_except_table8390
- GCC_except_table851
- GCC_except_table8539
- GCC_except_table8574
- GCC_except_table858
- GCC_except_table866
- GCC_except_table8664
- GCC_except_table8665
- GCC_except_table8666
- GCC_except_table8667
- GCC_except_table8668
- GCC_except_table8670
- GCC_except_table8735
- GCC_except_table8748
- GCC_except_table8749
- GCC_except_table8754
- GCC_except_table8755
- GCC_except_table8762
- GCC_except_table8774
- GCC_except_table8780
- GCC_except_table8782
- GCC_except_table8784
- GCC_except_table8788
- GCC_except_table88
- GCC_except_table8808
- GCC_except_table8811
- GCC_except_table8812
- GCC_except_table8817
- GCC_except_table8820
- GCC_except_table8827
- GCC_except_table8830
- GCC_except_table8844
- GCC_except_table8851
- GCC_except_table8857
- GCC_except_table8866
- GCC_except_table8868
- GCC_except_table8872
- GCC_except_table8873
- GCC_except_table8880
- GCC_except_table8904
- GCC_except_table8905
- GCC_except_table8910
- GCC_except_table8914
- GCC_except_table8915
- GCC_except_table8924
- GCC_except_table8928
- GCC_except_table8932
- GCC_except_table8934
- GCC_except_table8936
- GCC_except_table8940
- GCC_except_table895
- GCC_except_table9059
- GCC_except_table9096
- GCC_except_table9154
- GCC_except_table9157
- GCC_except_table9164
- GCC_except_table9170
- GCC_except_table9177
- GCC_except_table9178
- GCC_except_table918
- GCC_except_table9195
- GCC_except_table9199
- GCC_except_table9200
- GCC_except_table9201
- GCC_except_table9250
- GCC_except_table9251
- GCC_except_table9253
- GCC_except_table9256
- GCC_except_table9283
- GCC_except_table9284
- GCC_except_table9289
- GCC_except_table9309
- GCC_except_table9327
- GCC_except_table9329
- GCC_except_table9334
- GCC_except_table9337
- GCC_except_table9339
- GCC_except_table9340
- GCC_except_table9342
- GCC_except_table9343
- GCC_except_table9347
- GCC_except_table9350
- GCC_except_table9360
- GCC_except_table9362
- GCC_except_table9367
- GCC_except_table937
- GCC_except_table9372
- GCC_except_table9373
- GCC_except_table9374
- GCC_except_table9390
- GCC_except_table9392
- GCC_except_table9399
- GCC_except_table9406
- GCC_except_table9411
- GCC_except_table9417
- GCC_except_table9429
- GCC_except_table9430
- GCC_except_table9435
- GCC_except_table9445
- GCC_except_table9451
- GCC_except_table9452
- GCC_except_table9458
- GCC_except_table9460
- GCC_except_table9464
- GCC_except_table9485
- GCC_except_table9487
- GCC_except_table9488
- GCC_except_table961
- GCC_except_table965
- GCC_except_table9679
- GCC_except_table9742
- GCC_except_table9774
- GCC_except_table9777
- GCC_except_table979
- GCC_except_table984
- GCC_except_table9944
- GCC_except_table9982
- _OBJC_CLASS_$_HMFNetMonitor
- _OBJC_CLASS_$_NSCondition
- _OBJC_IVAR_$_HAP2AccessoryDNSResolver._immediateRetrySpent
- _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._sendRequestQoS
- _OBJC_IVAR_$_HAPAccessoryServer._pairSetupM1ToM4Completed
- _OBJC_IVAR_$_HAPAccessoryServer._pairSetupM1ToM4DurationMS
- _OBJC_IVAR_$_HAPAccessoryServer._pairSetupM1ToM4Error
- _OBJC_IVAR_$_HAPAccessoryServer._pairSetupM5ToM6Completed
- _OBJC_IVAR_$_HAPAccessoryServer._pairSetupM5ToM6DurationMS
- _OBJC_IVAR_$_HAPAccessoryServer._pairSetupM5ToM6Error
- _OBJC_IVAR_$_HAPAccessoryServer._tokenAuthCompleted
- _OBJC_IVAR_$_HAPAccessoryServer._tokenAuthDurationMS
- _OBJC_IVAR_$_HAPAccessoryServer._tokenAuthError
- _OBJC_IVAR_$_HAPAccessoryServerIP._networkMonitor
- __OBJC_$_CATEGORY_HMFPairingIdentity_$_HAPKeyStore
- __OBJC_$_CATEGORY_INSTANCE_METHODS_HMFPairingIdentity_$_HAPKeyStore
- __OBJC_$_PROP_LIST_HMFPairingIdentity_$_HAPKeyStore
- ___108-[HAPAccessoryServerNFC pairSetupSession:didReceiveWiFiNetworkConfigurationTLVRequestWithCompletionHandler:]_block_invoke_2
- ___43-[HAPAccessoryServerNFC _startHAPPairSetup]_block_invoke
- ___43-[HAPAccessoryServerNFC _startHAPPairSetup]_block_invoke_2
- ___43-[HAPAccessoryServerNFC _startHAPPairSetup]_block_invoke_3
- ___50-[HAP2AccessoryDNSResolver _handlePipelineUpdate:]_block_invoke_2
- ___60-[HAP2SerializedOperationQueue _applyCallerQoSToOperations:]_block_invoke
- ___62-[HAP2SerializedOperationQueue _stampDiagnosticsOnOperations:]_block_invoke
- ___66-[HAP2AccessoryServerTransportCoAP readLocalEndpointsWithHandler:]_block_invoke_2
- ___66-[HAP2AccessoryServerTransportCoAP readLocalEndpointsWithHandler:]_block_invoke_3
- ___82-[HAP2AccessoryServer(Paired) _handleDiscoveredAccessories:withCompletionHandler:]_block_invoke_3
- ___83-[HAP2AccessoryServer(PairedInternal) keepAliveListenerDidCompleteIPPortPairCheck:]_block_invoke
- ___83-[HAP2AccessoryServer(PairedInternal) keepAliveListenerDidCompleteIPPortPairCheck:]_block_invoke_2
- ___98-[HAPAccessoryServerNFC pairSetupSession:validateAndRollMFiTokenWithUUID:token:completionHandler:]_block_invoke_3
- ___block_descriptor_32_e716_v24?0"HAP2CoAPClient"8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}IidddIddddCddI[32{?=SdC}]}16l
- ___block_descriptor_40_e28_v32?0"NSOperation"8Q16^B24l
- ___block_descriptor_40_e8_32w_e22_v16?0"NSDictionary"8lw32l8
- ___block_descriptor_48_e716_v24?0"HAP2CoAPClient"8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}IidddIddddCddI[32{?=SdC}]}16l
- ___block_descriptor_48_e8_32bs40w_e862_v24?0^{coap_context_t=[6S]^{coap_resource_t}^{coap_resource_t}^{coap_async_state_t}Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^?^?^?^?^v*Q*QIIIII^v}8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}IidddIddddCddI[32{?=SdC}]}16lw40l8s32l8
- ___block_descriptor_48_e8_32s40bs_e862_v24?0^{coap_context_t=[6S]^{coap_resource_t}^{coap_resource_t}^{coap_async_state_t}Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^?^?^?^?^v*Q*QIIIII^v}8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}IidddIddddCddI[32{?=SdC}]}16ls32l8s40l8
- ___block_descriptor_48_e8_32s_e28_v32?0"NSOperation"8Q16^B24ls32l8
- ___block_descriptor_48_e8_32w_e8_v12?0B8lw32l8
- ___block_descriptor_49_e8_32bs40w_e17_v16?0"NSError"8lw40l8s32l8
- ___block_descriptor_56_e8_32s40s48bs_e862_v24?0^{coap_context_t=[6S]^{coap_resource_t}^{coap_resource_t}^{coap_async_state_t}Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^?^?^?^?^v*Q*QIIIII^v}8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}IidddIddddCddI[32{?=SdC}]}16ls32l8s48l8s40l8
- ___block_descriptor_60_e8_32s40bs_e28_v24?0"NSData"8"NSError"16ls32l8s40l8
- ___block_descriptor_60_e8_32s40bs_e5_v8?0ls32l8s40l8
- ___block_descriptor_71_e8_32s40s48s_e716_v24?0"HAP2CoAPClient"8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}IidddIddddCddI[32{?=SdC}]}16ls32l8s40l8s48l8
- ___swift_closure_destructor.198Tm
- _accept
- _arc4random_buf
- _coapNetworkRead
- _coap_add_data_after
- _coap_add_option
- _coap_cancel_session_messages
- _coap_delete_node
- _coap_get_block
- _coap_get_context_server_hint
- _coap_get_context_server_psk
- _coap_get_data
- _coap_get_log_level
- _coap_get_resource_from_uri_path
- _coap_get_session_client_psk
- _coap_handle_event
- _coap_network_read
- _coap_network_send
- _coap_pdu_parse_header
- _coap_pdu_parse_header_size
- _coap_pdu_parse_opt
- _coap_print_wellknown
- _coap_print_wellknown._rt_attributes
- _coap_send
- _coap_send_message_type
- _coap_session_disconnected
- _coap_session_max_pdu_size
- _coap_session_release
- _coap_session_send_csm
- _coap_session_send_ping
- _coap_session_write
- _coap_set_log_level
- _coap_touch_observer
- _coap_wellknown_response
- _getsockopt
- _kHAPNFCAPDUStatusWordUserInfoKey_block_invoke._hmf_once_t0
- _kHAPNFCAPDUStatusWordUserInfoKey_block_invoke._hmf_once_v1
- _logCategory._hmf_once_t938
- _logCategory._hmf_once_v939
- _no_response
- _perror
- _symbolic So11NSConditionC
- _type_layout_string So15HAPFeatureFlagsV
CStrings:
+ "   %s: mid=0x%04x: mcast response delayed for %u.%03u secs\n"
+ "   %s: mid=0x%04x: response dropped\n"
+ "!Aq\xa1"
+ "%.*s "
+ "%.*s URI scheme unknown\n"
+ "%@ Backoff timer fired with no attribute database — requesting another read"
+ "%@ Failed to merge discovered services for accessory %lu"
+ "%@ Giving up on attribute database read after %lu attempts"
+ "%@ HDS-over-TCP peer selected: %s from %s thread=%{BOOL}d (%{private}@)"
+ "%@ Ignoring request to identify an already paired accessory"
+ "%@ NLM Probe: Transport %lu not yet accepted; not probing"
+ "%@ NLM keep-alive listener active with an attribute database, skipping reachability client"
+ "%@ NLM: Cannot hand over registered transport endpoints, transport missing or unsupported"
+ "%@ Scheduling attribute database re-read after failed discovery"
+ "%@ Secure Transport: Not opening a new session for another %llu ms"
+ "%s\n"
+ "%s:%d"
+ "%skc=0x"
+ "%skid=0x"
+ "%spIV=0x"
+ "%u/%c/BERT"
+ "%u/%c/BERT(%zu)"
+ "%{private}@ Restored the transport delegate"
+ "(resource_param.length + 1) <= query_filter->length"
+ "*  %s: netif: failed to read %zd bytes (%s)\n"
+ "*  %s: netif: failed to read %zd bytes (%s) state %d\n"
+ "*  %s: netif: failed to send %zd bytes (%s) state %d\n"
+ "*  %s: netif: recv %4zd bytes\n"
+ "*  %s: netif: sent %4zd bytes\n"
+ "*  %s: netif: sent %4zd of %4zd bytes\n"
+ "**  %s: mid=0x%04x: already in-use - dropped\n"
+ "** %s: coap_add_data_large: COAP_BLOCK_USE_LIBCOAP not enabled\n"
+ "** %s: coap_cancel_observe: COAP_BLOCK_USE_LIBCOAP not enabled\n"
+ "** %s: coap_socket_recv: %s\n"
+ "** %s: coap_socket_recv: ICMP: %s\n"
+ "** %s: large body receive internal issue\n"
+ "** %s: lg_crcv %p initialized - stateless token xxxx%012llx\n"
+ "** %s: lg_crcv %p released\n"
+ "** %s: lg_srcv %p initialized\n"
+ "** %s: lg_srcv %p released\n"
+ "** %s: lg_xmit %p initialized\n"
+ "** %s: lg_xmit %p released\n"
+ "** %s: mid=0x%04x: added to retransmit queue (%ums)\n"
+ "** %s: mid=0x%04x: delayed\n"
+ "** %s: mid=0x%04x: give up after %d attempts\n"
+ "** %s: mid=0x%04x: mcast delayed transmission\n"
+ "** %s: mid=0x%04x: not transmitted after disconnect\n"
+ "** %s: mid=0x%04x: removed (1)\n"
+ "** %s: mid=0x%04x: removed (2)\n"
+ "** %s: mid=0x%04x: removed (3)\n"
+ "** %s: mid=0x%04x: removed (4)\n"
+ "** %s: mid=0x%04x: removed (6)\n"
+ "** %s: mid=0x%04x: retransmission #%d (next %ums)\n"
+ "** %s: mid=0x%04x: transmitted after delay\n"
+ "** %s: timeout waiting for CSM response\n"
+ "** %s: timeout waiting for first response\n"
+ "***%s: CID: New Client Session\n"
+ "***%s: CID: Old Client Session\n"
+ "***%s: session %p: closed\n"
+ "***%s: session %p: created outgoing session\n"
+ "***%s: session %p: duplicate - already exists\n"
+ "***%s: session %p: new incoming session\n"
+ "***%s: session ICMP issue (%s)\n"
+ "***%s: session ack_random_factor set to %u.%03u\n"
+ "***%s: session ack_timeout set to %u.%03u\n"
+ "***%s: session disconnected (%s)\n"
+ "***%s: session max_retransmit set to %u\n"
+ "***EVENT: %s\n"
+ "*opt == COAP_PAYLOAD_START"
+ "*optp"
+ ".%03u"
+ ".well-known/core: truncating data length to %zu from %zu\n"
+ "00000279-0000-1000-8000-0026BB765291"
+ "00000330-0000-1000-8000-0026BB765291"
+ "<HAPCameraBufferActivityCommandRequest start=%@, duration=%@, activity=%@, reason=%@>"
+ "<HAPCameraVideoStreamCapabilities identifier=%@, quality=%@, width=%@, height=%@, framesPerSecond=%@, averageBitrate=%@, peakBitrate=%@, keyFrameInterval=%@, videoCodec=%@>"
+ "<HAPErrorEntry errorCode=%@, manufacturerErrorInfo=%@>"
+ "<HAPErrorStatus errorEntry=%@>"
+ "<HAPErrorStatusCodeWrapper value=%@>"
+ "<HAPIPAddressVersionWrapper value=%@>"
+ "<HAPTLVSessionTransportEndpointAddress IPAddressVersion=%@, IPAddress=%@, port=%@>"
+ "<HAPTLVSessionTransportEndpointEntry transportType=%@, endpointAddress=%@>"
+ "<HAPTLVSessionTransportEndpointList entries=%@>"
+ "<libcoap> Unhandled log level (%u) for message: %{private}s"
+ "A pairing is in flight on the detected NFC server; keeping its reader session"
+ "Abandoning the commit parked for its tag; the browser no longer holds this server"
+ "Accessory is already in a home and could not be replaced; reporting already-paired"
+ "Alrt"
+ "Answering the %{public}@ credential request with this pairing's earlier answer"
+ "Bad Response"
+ "Block-Wise-Transfer"
+ "COAP_EVENT_BAD_PACKET"
+ "COAP_EVENT_KEEPALIVE_FAILURE"
+ "COAP_EVENT_MSG_RETRANSMITTED"
+ "COAP_EVENT_OSCORE_DECODE_ERROR"
+ "COAP_EVENT_OSCORE_DECRYPTION_FAILURE"
+ "COAP_EVENT_OSCORE_INTERNAL_ERROR"
+ "COAP_EVENT_OSCORE_NOT_ENABLED"
+ "COAP_EVENT_OSCORE_NO_PROTECTED_PAYLOAD"
+ "COAP_EVENT_OSCORE_NO_SECURITY"
+ "COAP_EVENT_PARTIAL_BLOCK"
+ "COAP_EVENT_SERVER_SESSION_DEL"
+ "COAP_EVENT_SERVER_SESSION_NEW"
+ "COAP_EVENT_SESSION_CLOSED"
+ "COAP_EVENT_SESSION_CONNECTED"
+ "COAP_EVENT_SESSION_FAILED"
+ "COAP_EVENT_WS_CLOSED"
+ "COAP_EVENT_WS_CONNECTED"
+ "COAP_EVENT_WS_PACKET_SIZE"
+ "COAP_EVENT_XMIT_BLOCK_FAIL"
+ "COAP_NACK_BAD_RESPONSE"
+ "COAP_NACK_ICMP_ISSUE"
+ "COAP_NACK_NOT_DELIVERABLE"
+ "COAP_NACK_RST"
+ "COAP_NACK_TLS_FAILED"
+ "COAP_NACK_TLS_LAYER_FAILED"
+ "COAP_NACK_TOO_MANY_RETRIES"
+ "COAP_NACK_WS_FAILED"
+ "COAP_NACK_WS_LAYER_FAILED"
+ "Changing blocksize during request invalid"
+ "Client app version of updated PDU\n"
+ "Client app version of updated PDU (3)\n"
+ "Commit already waiting for the tag; keeping the session it readied"
+ "Commit on a released reader; readying M5 before asking for the tag again"
+ "Conflict"
+ "Content-Format mismatch"
+ "Content-Format option mismatch\n"
+ "Could not read NDEF from the connected tag (read supported: %{BOOL}d): %{public}@"
+ "Crit"
+ "DTLS"
+ "Data body updated during receipt - new request started\n"
+ "Debg"
+ "Declining the uncertified prompt of a superseded SPAKE2+ session"
+ "Deferring network credential fetch until commit"
+ "Delegate does not support accessoryServer:pairVerifyTLKWithError:"
+ "Dropping exchange data from a pair-setup session that is no longer current"
+ "Dropping existing-accessory check result after pair-setup teardown"
+ "Dropping tag contents read on a stale/replaced NFC reader session"
+ "Dropping the ready notice of a commit that is no longer waiting for its tag"
+ "Dropping the ready notice of a commit whose tag is already back"
+ "Duplicate request with mid=0x%04x - not processed\n"
+ "Echo"
+ "Emrg"
+ "Err "
+ "Extended Token requested size support not available\n"
+ "Extended Token support available\n"
+ "Extended Token support not available\n"
+ "Extended-Token-Length"
+ "Failed to disconnect tag: %{public}@ %ld"
+ "Failed to drain wakeup pipe: %d"
+ "Failed to read the NFC tag's NDEF message"
+ "Failed to remove existing pairing key with error domain=%{public}@, code=%ld"
+ "Failed to run coap_io_process_with_fds"
+ "Failed to select HAP AID: %{public}@ %ld"
+ "Failed to start reader session: %{public}@ %ld"
+ "Failed to update keychain item to set invisible with error: %@"
+ "Failed to update keychain item to set invisible with error: %d"
+ "Failed to update token\n"
+ "Failing HAP Browser instantiation - nil delegate"
+ "Fetching Thread credentials for M5"
+ "Fetching WiFi credentials for M5"
+ "Forwarding emulated tag's prefetched MFi software token to NFC server"
+ "Forwarding emulated tag's prefetched MFi software token to reused NFC server"
+ "HAP2DNSSDErrorDomain"
+ "HAPErrorStatusCodeAudioFailure"
+ "HAPErrorStatusCodeBulbFailure"
+ "HAPErrorStatusCodeCalibrationError"
+ "HAPErrorStatusCodeConnectivityFailure"
+ "HAPErrorStatusCodeCoolingFailure"
+ "HAPErrorStatusCodeDeviceDamaged"
+ "HAPErrorStatusCodeDeviceOverheating"
+ "HAPErrorStatusCodeExcessiveBatteryDrain"
+ "HAPErrorStatusCodeFreezeRisk"
+ "HAPErrorStatusCodeHeatingFailure"
+ "HAPErrorStatusCodeJammed"
+ "HAPErrorStatusCodePowerInstability"
+ "HAPErrorStatusCodeSafetyTemperatureExceeded"
+ "HAPErrorStatusCodeSensorFailure"
+ "HAPErrorStatusCodeSuddenTemperatureChange"
+ "HAPIPAddressVersionIPv4"
+ "HAPIPAddressVersionIPv6"
+ "HAPNFCReaderReleaseGracePeriod"
+ "Handing the prefetched MFi token to the session a commit readied"
+ "Hop Limit Reached"
+ "Hop-Limit"
+ "Ignoring a prefetched MFi token (%lu bytes): this pairing keeps the token M4 carried"
+ "Ignoring a reader release from an NFC server that is no longer current"
+ "Ignoring a tag request from an NFC server already pairing on its tag"
+ "Ignoring a tag request from an NFC server that is no longer current"
+ "Ignoring an AID selection failure: the pairing ended during AID selection (state %lu)"
+ "Ignoring pending-commit notice from a pair-setup session that is no longer current"
+ "Ignoring pending-commit notice; the commit already resumed pair-setup"
+ "Ignoring re-arm request; a pairing attempt is still in flight"
+ "Ignoring setup code request from a pair-setup session that is no longer current"
+ "Ignoring stop from a pair-setup session that is no longer current (%{public}@ %ld)"
+ "Illegal block requested (%d > last = %zu)\n"
+ "Info"
+ "Invalid Hop Limit\n"
+ "Invalid multicast packet received RFC7252 8.1\n"
+ "Joining the %{public}@ credential fetch already in flight for this pairing"
+ "Keeping the MFi token an earlier M4 carried; not replacing it with this one (%lu bytes)"
+ "Keeping the MFi token being rolled (%lu bytes) for any later pass over the tag"
+ "M4: 32-byte hash and no tap-time token; asking whether one arrived since pair-setup started"
+ "M4: a tap-time token (%ld bytes) arrived after pair-setup started; checking the hash"
+ "M4: accessory presented no MFi software token — prompting uncertified"
+ "M4: no tap-time token arrived after pair-setup started"
+ "M4: pair-setup stopped during the late MFi token lookup"
+ "M5 network credentials: threadRequired=%{bool,public}d threadBestEffort=%{bool,public}d wifiRequired=%{bool,public}d wifi=%{public}s thread=%{public}s waited=%{public}ldms fetchAge=%{public}ldms -> %{public}s"
+ "M5 network-credential gate changed after the fetches started"
+ "M5 still waiting on an MFi roll or network credentials %.1fs after M4; releasing the NFC reader until they arrive"
+ "M5 waiting up to %{public}ldms for network credentials"
+ "M5: owner ECDSA public key is not a valid P-256 raw key (%ld bytes), failing pair-setup"
+ "MFi roll and network credentials settled; asking the browser for the tag"
+ "Memory issue"
+ "Missing block 0"
+ "Missing interim block"
+ "NFC discovery already searching; the commit's tag is detected on it"
+ "NFC reader already holds a detected tag; the commit pairs on it"
+ "NFC server finished pairing; releasing its claim on the reader session"
+ "NFC server released the tag after M4; ending the reader session"
+ "NFC server started pairing; its reader session is now in use"
+ "NLM: %@ Accepted list does not hold the current link on transport %ld"
+ "NLM: %@ Accessory accepted the link on transport %ld, racing enabled"
+ "NLM: %@ Disconnected link is no longer held by the transport; ignoring"
+ "NLM: %@ Failed to close client for transport %ld: %@"
+ "NLM: %@ IPv6 address matches no local interface network, unknown"
+ "NLM: %@ Live address arrived while awaiting initial resolve; applying inline instead of behind the deadlocked open operation"
+ "NLM: %@ No CoAP client to send on; failing request"
+ "NLM: %@ No live %{public}s address to reopen on"
+ "NLM: %@ Probe on the accepted link on transport %ld failed: %ld (%lu attempt(s) left)"
+ "NLM: %@ Registered endpoints arrived with no second link to accept"
+ "NLM: %@ Secured client disconnected and the accessory never acknowledged the other link, tearing down transport to re-verify"
+ "NLM: %@ Secured over Thread, WiFi not acknowledged: sending request via secondary client [MID:%u]"
+ "NLM: %@ Stale link on transport %ld: client %{BOOL}d, secured %{public}s, other %{BOOL}d connected %{BOOL}d registered %{BOOL}d, endpoint list %{BOOL}d, supports WiFi %{BOOL}d Thread %{BOOL}d"
+ "NLM: %@ Transport capabilities - WiFi:%@ Thread:%@ KeepAlive:%@ EndpointList:%@"
+ "NLM: %@ applyResolverAddresses dropped empty delivery"
+ "NLM: %@ session local address family: %d (AF_INET=%d, AF_INET6=%d)"
+ "NLM: Close transport client"
+ "NLM: Connectivity restored with no attribute database — updating accessories"
+ "NLM: Received Empty CON ping (MID=%d)"
+ "NLM: Transport %ld controller was replaced before the close-client answer; dropping the decision"
+ "NLM: Transport %ld controller was replaced before the stale answer; dropping the decision"
+ "NLM: Transport %ld destination is unadvertised; rebuilding the link, keeping the session"
+ "NLM: Transport %ld destination is unadvertised; transport not open, leaving the session"
+ "NLM: Transport %ld unknown close-client result %ld; closing session"
+ "No NFC tag connected to read NDEF from"
+ "No consent %.1fs after the pre-warmed M4; releasing the NFC reader until the commit"
+ "No delegate to check for an existing accessory; reporting already-paired"
+ "Not all blocks have ETag option\n"
+ "Not starting pair-setup: the pairing ended during AID selection (state %lu)"
+ "Note"
+ "OSC "
+ "Observe PDU presented to app.\n"
+ "Option Block2 has invalid set M bit - cleared\n"
+ "Option number %d is not defined as repeatable\n"
+ "Option number %d is not defined as repeatable - dropped\n"
+ "Oscore"
+ "PDU presented by app\n"
+ "PDU presented by app.\n"
+ "PDU presented to app.\n"
+ "Pair verify TLK not available on demand - failing pair setup"
+ "Pair verify TLK unavailable: %@"
+ "Pair-setup ended during the TLK request; not creating its session"
+ "Pair-setup stopped while M5 waited for network credentials; not sending M5"
+ "Pair-setup stopped while M5 was being assembled; not sending M5"
+ "Pair-setup: session wrapper released before %{public}s; not continuing"
+ "Pre-warm AID selection failed: %{public}@ %ld"
+ "Pre-warm NFC reader still refused as busy after %lu retries; stopping pre-warm"
+ "Pre-warm transition [%{public}s]: prewarming=%d searching=%d rearmCount=%lu/%lu hasReaderSession=%d hasDetectedServer=%d pairingInFlight=%d busyRetry=%lu/%lu"
+ "Pre-warmed pair-setup committed without a pairing request; M5 won't wait for credentials"
+ "Pre-warmed tag left the field before consent; releasing the NFC reader until the commit is ready for a re-tap"
+ "Proxy loop detected '%s'\n"
+ "Proxy return has bad hop limit count '%zu'\n"
+ "Proxy-%s code %d.%02d handler not supported\n"
+ "Proxy-%s support not configured\n"
+ "Proxy-Scheme requires Uri-Host\n"
+ "Proxy-URI not decodable\n"
+ "Q-Block1"
+ "Q-Block2"
+ "Re-arming for another pairing attempt on a re-detected tag (from state %lu)"
+ "Re-arming the NFC reader for a commit waiting for its tag"
+ "Read NDEF from the connected tag: %lu HomeKit URL(s), MFi token: %{BOOL}d"
+ "Reader session torn down while holding a tag; no longer claiming one"
+ "Reading a detected tag's contents; keeping its reader session for the committed pairing"
+ "Reading the detected tag's NDEF before pair-setup selects the HAP AID"
+ "Ready to commit: the MFi roll and network credentials M5 waits on have settled (credential budget spent: %{bool,public}d)"
+ "Reaping stale detected NFC server (%{public}s)"
+ "Received nack for message id %i with reason %d but no matching sent message, ignoring"
+ "Releasing the NFC reader after M4; the commit re-runs pair-setup on the tag"
+ "Reliable: type != CON\n"
+ "Replaced option Q-Block1 with Block1\n"
+ "Replaced option Q-Block2 with Block2\n"
+ "Request-Tag"
+ "Resolver: abandoning retry ladder at rung %lu on stop for deviceID=%{public}@"
+ "Resolver: audit found unsubscribed resolver for deviceID=%{public}@ (pipelineStarted=%d tornDown=%d); starting retry ladder"
+ "Resolver: first delivery for deviceID=%{public}@ (primary=%lu secondary=%lu)"
+ "Resolver: pipeline arm FAILED for deviceID=%{public}@ serviceName='%{private}@' (factory returned nil; not subscribed)"
+ "Resolver: pipeline armed for deviceID=%{public}@ serviceName='%{private}@' (subscribed; rung=%lu everDelivered=%d)"
+ "Resolver: pipeline delivered error for deviceID=%{public}@ domain=%{public}@ code=%ld dnssd=%{public}@ marker=%ld voidsSubscription=%d"
+ "Resolver: retry ladder exhausted for deviceID=%{public}@ after %lu attempts; deferring to audit"
+ "Resolver: retry rung firing for deviceID=%{public}@ (attempt %lu)"
+ "Resolver: scheduling retry rung %lu/%lu in %.2fs for deviceID=%{public}@"
+ "Resolver: skipping unknown IPv6 address, accessory advertises IPv4, for deviceID=%{public}@"
+ "Reusing NFC accessory server %@ for the re-detected tag"
+ "S"
+ "SPAKE2+ session asked at M4 for a tap-time MFi token; have one: %{BOOL}d"
+ "SPAKE2+ session requested pair verify TLK"
+ "Scheme"
+ "Secure Transport: Ignoring open of a stale security session"
+ "Server app version of updated PDU\n"
+ "Size of large buffer restricted to 0x%lx bytes\n"
+ "Skipping Thread credential fetch - neither required nor best-effort"
+ "Skipping network credential fetch - accessory does not support AES-CCM"
+ "Skipping the busy retry; NFC discovery was stopped or already restarted"
+ "Starting the pair-setup session readied while the commit waited for its tag"
+ "Surfacing the NFC server without tag contents: %{public}@ %ld"
+ "T"
+ "TCP "
+ "TLS "
+ "Tag detected while a pairing is in flight; keeping the pairing server"
+ "Testing for Extended Token support\n"
+ "Thread credentials required for pair-setup are unavailable"
+ "Timed out waiting for Thread credential pre-warm before M5"
+ "Token reused - see https://rfc-editor.org/rfc/rfc9175.html#section-4.2\n"
+ "Too Many Requests"
+ "Too many missing blocks"
+ "Tuple change for CID failed\n"
+ "UDP "
+ "Unknown HAPErrorStatusCode %ld"
+ "Unknown HAPIPAddressVersion %ld"
+ "Unknown nack reason %d, treating as not deliverable"
+ "Unprocessable"
+ "Unsupported URI type %d\n"
+ "Uri"
+ "WS  "
+ "WSS "
+ "Wakeup pipe closed unexpectedly"
+ "Warn"
+ "WebSocket: type != CON\n"
+ "Wi-Fi credentials required for pair-setup are unavailable"
+ "[%s]:%d"
+ "[%{public}@] A pairing is in flight on the detected NFC server; keeping its reader session"
+ "[%{public}@] Abandoning the commit parked for its tag; the browser no longer holds this server"
+ "[%{public}@] Accessory is already in a home and could not be replaced; reporting already-paired"
+ "[%{public}@] Answering the %{public}@ credential request with this pairing's earlier answer"
+ "[%{public}@] Commit already waiting for the tag; keeping the session it readied"
+ "[%{public}@] Commit on a released reader; readying M5 before asking for the tag again"
+ "[%{public}@] Could not read NDEF from the connected tag (read supported: %{BOOL}d): %{public}@"
+ "[%{public}@] Declining the uncertified prompt of a superseded SPAKE2+ session"
+ "[%{public}@] Delegate does not support accessoryServer:pairVerifyTLKWithError:"
+ "[%{public}@] Dropping exchange data from a pair-setup session that is no longer current"
+ "[%{public}@] Dropping existing-accessory check result after pair-setup teardown"
+ "[%{public}@] Dropping tag contents read on a stale/replaced NFC reader session"
+ "[%{public}@] Dropping the ready notice of a commit that is no longer waiting for its tag"
+ "[%{public}@] Dropping the ready notice of a commit whose tag is already back"
+ "[%{public}@] Failed to disconnect tag: %{public}@ %ld"
+ "[%{public}@] Failed to remove existing pairing key with error domain=%{public}@, code=%ld"
+ "[%{public}@] Failed to select HAP AID: %{public}@ %ld"
+ "[%{public}@] Failed to start reader session: %{public}@ %ld"
+ "[%{public}@] Failed to update keychain item to set invisible with error: %@"
+ "[%{public}@] Failed to update keychain item to set invisible with error: %d"
+ "[%{public}@] Failing HAP Browser instantiation - nil delegate"
+ "[%{public}@] Forwarding emulated tag's prefetched MFi software token to NFC server"
+ "[%{public}@] Forwarding emulated tag's prefetched MFi software token to reused NFC server"
+ "[%{public}@] Handing the prefetched MFi token to the session a commit readied"
+ "[%{public}@] Ignoring a prefetched MFi token (%lu bytes): this pairing keeps the token M4 carried"
+ "[%{public}@] Ignoring a reader release from an NFC server that is no longer current"
+ "[%{public}@] Ignoring a tag request from an NFC server already pairing on its tag"
+ "[%{public}@] Ignoring a tag request from an NFC server that is no longer current"
+ "[%{public}@] Ignoring an AID selection failure: the pairing ended during AID selection (state %lu)"
+ "[%{public}@] Ignoring pending-commit notice from a pair-setup session that is no longer current"
+ "[%{public}@] Ignoring pending-commit notice; the commit already resumed pair-setup"
+ "[%{public}@] Ignoring re-arm request; a pairing attempt is still in flight"
+ "[%{public}@] Ignoring setup code request from a pair-setup session that is no longer current"
+ "[%{public}@] Ignoring stop from a pair-setup session that is no longer current (%{public}@ %ld)"
+ "[%{public}@] Joining the %{public}@ credential fetch already in flight for this pairing"
+ "[%{public}@] Keeping the MFi token an earlier M4 carried; not replacing it with this one (%lu bytes)"
+ "[%{public}@] Keeping the MFi token being rolled (%lu bytes) for any later pass over the tag"
+ "[%{public}@] M5 still waiting on an MFi roll or network credentials %.1fs after M4; releasing the NFC reader until they arrive"
+ "[%{public}@] MFi roll and network credentials settled; asking the browser for the tag"
+ "[%{public}@] NFC discovery already searching; the commit's tag is detected on it"
+ "[%{public}@] NFC reader already holds a detected tag; the commit pairs on it"
+ "[%{public}@] NFC server finished pairing; releasing its claim on the reader session"
+ "[%{public}@] NFC server released the tag after M4; ending the reader session"
+ "[%{public}@] NFC server started pairing; its reader session is now in use"
+ "[%{public}@] No NFC tag connected to read NDEF from"
+ "[%{public}@] No consent %.1fs after the pre-warmed M4; releasing the NFC reader until the commit"
+ "[%{public}@] No delegate to check for an existing accessory; reporting already-paired"
+ "[%{public}@] Not starting pair-setup: the pairing ended during AID selection (state %lu)"
+ "[%{public}@] Pair verify TLK unavailable: %@"
+ "[%{public}@] Pair-setup ended during the TLK request; not creating its session"
+ "[%{public}@] Pre-warm AID selection failed: %{public}@ %ld"
+ "[%{public}@] Pre-warm NFC reader still refused as busy after %lu retries; stopping pre-warm"
+ "[%{public}@] Pre-warm transition [%{public}s]: prewarming=%d searching=%d rearmCount=%lu/%lu hasReaderSession=%d hasDetectedServer=%d pairingInFlight=%d busyRetry=%lu/%lu"
+ "[%{public}@] Pre-warmed tag left the field before consent; releasing the NFC reader until the commit is ready for a re-tap"
+ "[%{public}@] Re-arming for another pairing attempt on a re-detected tag (from state %lu)"
+ "[%{public}@] Re-arming the NFC reader for a commit waiting for its tag"
+ "[%{public}@] Read NDEF from the connected tag: %lu HomeKit URL(s), MFi token: %{BOOL}d"
+ "[%{public}@] Reader session torn down while holding a tag; no longer claiming one"
+ "[%{public}@] Reading a detected tag's contents; keeping its reader session for the committed pairing"
+ "[%{public}@] Reading the detected tag's NDEF before pair-setup selects the HAP AID"
+ "[%{public}@] Reaping stale detected NFC server (%{public}s)"
+ "[%{public}@] Releasing the NFC reader after M4; the commit re-runs pair-setup on the tag"
+ "[%{public}@] Reusing NFC accessory server %@ for the re-detected tag"
+ "[%{public}@] SPAKE2+ session asked at M4 for a tap-time MFi token; have one: %{BOOL}d"
+ "[%{public}@] SPAKE2+ session requested pair verify TLK"
+ "[%{public}@] Skipping the busy retry; NFC discovery was stopped or already restarted"
+ "[%{public}@] Starting the pair-setup session readied while the commit waited for its tag"
+ "[%{public}@] Surfacing the NFC server without tag contents: %{public}@ %ld"
+ "[%{public}@] Tag detected while a pairing is in flight; keeping the pairing server"
+ "[%{public}@] [Timing] NFC existing-accessory check: %.2fms"
+ "[%{public}@] didRegisterTransportEndpoints called -- NOP"
+ "[%{public}@] nfcd refused the NFC reader arm as busy again (attempt %lu of %lu)"
+ "[%{public}@] nfcd refused the NFC reader arm as busy; retrying every %.0fms, up to %lu times"
+ "[%{public}@] nfcd still refuses the NFC reader as busy after %lu retries; giving up"
+ "[Timing] NFC existing-accessory check: %.2fms"
+ "apple.com:hap-mfi-token"
+ "application/ace+cbor"
+ "application/coap-group+json"
+ "application/cwt"
+ "application/dots+cbor"
+ "application/missing-blocks+cbor-seq"
+ "application/oscore"
+ "application/rdf+xml"
+ "block: Oversized packet - reduced to %u from %zu\n"
+ "block: Oversized packet - reduced to %zu from %zu\n"
+ "block: Undersized packet - expected %u, got %zu\n"
+ "block: Undersized packet chunk %u got %zu\n"
+ "buf"
+ "c"
+ "cache_entry"
+ "call custom handler for resource '%*.*s' (3)\n"
+ "call custom handler for resource '%*.*s' (4)\n"
+ "call handler for pseudo resource '%*.*s' (3)\n"
+ "cannot send response for mid=0x%04x\n"
+ "ch"
+ "coap"
+ "coap+tcp"
+ "coap+tcp URI scheme not supported in this version of libcoap\n"
+ "coap+ws"
+ "coap+ws URI scheme not supported in this version of libcoap\n"
+ "coap_add_data: PDU already contains data\n"
+ "coap_add_data_large: PDU already contains data\n"
+ "coap_add_data_large_internal"
+ "coap_add_option_internal"
+ "coap_add_optlist_pdu: PDU already contains data\n"
+ "coap_add_resource_lkd"
+ "coap_add_token: Insufficient space for token. Token ignored\n"
+ "coap_add_token: Token size too large. PDU ignored\n"
+ "coap_add_token: Token size too large. Token ignored\n"
+ "coap_address.c"
+ "coap_block.c"
+ "coap_block_new_lg_crcv"
+ "coap_cache.c"
+ "coap_client_delay_first"
+ "coap_client_delay_first: timeout\n"
+ "coap_delete_cache_entry"
+ "coap_delete_observers"
+ "coap_dispatch: Received invalid PDU code (%d.%02d)\n"
+ "coap_dtls_hello: ContentType Connection-IS dropped\n"
+ "coap_encode.c"
+ "coap_encode_var_safe"
+ "coap_encode_var_safe8"
+ "coap_find_observer_cache_key"
+ "coap_free_endpoint_lkd"
+ "coap_get_data_large"
+ "coap_handle_dgram: UDP version not supported\n"
+ "coap_insert_option"
+ "coap_io_prepare_io_lkd"
+ "coap_is_bcst: Cannot determine any broadcast addresses\n"
+ "coap_is_bcst: Insufficient space for broadcast addresses\n"
+ "coap_net.c"
+ "coap_netif.c"
+ "coap_netif_dgrm_write"
+ "coap_new_string"
+ "coap_option.c"
+ "coap_pdu.c"
+ "coap_pdu_init"
+ "coap_pdu_parse: %d.%02d: offset %u malformed option\n"
+ "coap_pdu_parse: %d.%02d: offset %u option %u has bad length %u\n"
+ "coap_pdu_parse_opt"
+ "coap_print_ip_addr: inet_ntop\n"
+ "coap_print_wellknown_lkd"
+ "coap_remove_option"
+ "coap_resource.c"
+ "coap_send: Invalid PDU code (%d.%02d)\n"
+ "coap_send: PDU dropped as token too long (%zu > %u)\n"
+ "coap_send: Socket closed\n"
+ "coap_send: Using coap_cancel_observe() to do OBSERVE cancellation\n"
+ "coap_session_release_lkd"
+ "coap_socket_connect_udp: connect: %s (%d)\n"
+ "coap_socket_connect_udp: local address family != remote address family\n"
+ "coap_socket_connect_udp: setsockopt SO_BROADCAST: %s\n"
+ "coap_socket_connect_udp: unsupported sa_family %d\n"
+ "coap_socket_recv: %s\n"
+ "coap_socket_send: %s\n"
+ "coap_startup() should be called before any other coap_*() functions are called\n"
+ "coap_str.c"
+ "coap_write_block_b_opt"
+ "coaps"
+ "coaps URI scheme not supported in this version of libcoap\n"
+ "coaps+tcp"
+ "coaps+tcp URI scheme not supported in this version of libcoap\n"
+ "coaps+ws"
+ "coaps+ws URI scheme not supported in this version of libcoap\n"
+ "code <= 0xff"
+ "com.apple.CoreHAP.HAP2.workloop.0"
+ "com.apple.CoreHAP.HAP2.workloop.1"
+ "commitNeedsTag"
+ "connection lost before consent"
+ "could not create response PDU\n"
+ "create new subscription %p key 0x%02x%02x%02x%02x\n"
+ "detectedServerReused"
+ "didRegisterTransportEndpoints called -- NOP"
+ "dropped ACK with request code (%d.%02d)\n"
+ "dropped client"
+ "found Block option, block is BERT, block nr. %u (%zu)\n"
+ "found Block option, block is BERT, block nr. %u, M %d\n"
+ "found Block option, block size is %u, block nr. %u\n"
+ "found Block option, block size is %u, block nr. %u, M %d\n"
+ "got RST for mid=0x%04x\n"
+ "handle_request: Invalid PDU response code (%d.%02d)\n"
+ "hnd_get_wellknown_lkd"
+ "http"
+ "https"
+ "ignoring request to change Block size from %u to %u\n"
+ "ignoring request to increase Block size, (%u > %u)\n"
+ "ignoring request to increase Block size, next block is not aligned on requested block size boundary. (%zu x %u mod %u = %zu != 0)\n"
+ "len <= (size_t)wkc_len"
+ "mcast delay: insufficient memory\n"
+ "mid >= 0 && mid <= 0xffff"
+ "mt"
+ "n <= length"
+ "new Block size is %u, block number %u completed\n"
+ "next_option != NULL"
+ "nfcd refused the NFC reader arm as busy again (attempt %lu of %lu)"
+ "nfcd refused the NFC reader arm as busy; retrying every %.0fms, up to %lu times"
+ "nfcd still refuses the NFC reader as busy after %lu retries; giving up"
+ "not enough space, even the smallest block does not fit (1)\n"
+ "not enough space, even the smallest block does not fit (2)\n"
+ "not enough space, even the smallest block does not fit (3)\n"
+ "observe: unexpected action %d\n"
+ "option != NULL"
+ "other link"
+ "pdu->data"
+ "pdu->hdr_size == 2"
+ "readerReleasedAtM4"
+ "removed subscription %p with token '%s' key 0x%02x%02x%02x%02x\n"
+ "replaced by a tag with a different setup payload"
+ "resource->context == NULL"
+ "resource->subscribers"
+ "s->ref > 1"
+ "serverFinishedPairing"
+ "serverStartedPairing"
+ "session->ref == 1"
+ "setup_block_b"
+ "size+1 != 0"
+ "stale link"
+ "start <= total"
+ "type <= 0x3"
+ "v16@?0@?<v@?@\"NSData\"@\"NSString\"@\"HAPAdditionalWifiData\"@\"NSError\">8"
+ "v16@?0q8"
+ "v24@?0@\"HAP2CoAPClient\"8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16"
+ "v24@?0@\"HAPNFCTagContents\"8@\"NSError\"16"
+ "v24@?0^{coap_context_t={coap_opt_filter_t=S[2S][6C]}^{coap_resource_t}^{coap_resource_t}^{coap_resource_t}^?Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^vI^?^?^?^?^v{coap_dtls_spsk_t=CC[6C]^?^v^?^v{coap_dtls_spsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}IIIIIIQ^{coap_cache_entry_t}^SQ^vI{fd_set=[32i]}{fd_set=[32i]}{fd_set=[32i]}[64^{coap_socket_t}]ICCCCI}8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16"
+ "v:Reliable c:%s {"
+ "v:WebSocket c:%s {"
+ "wifi"
+ "x-hm"
+ "\x81\xf0\xe1!"
+ "\xf0!\xf0A"
- " DTLS"
- " NONE"
- " TCP "
- " TLS "
- " UDP "
- "!Aq\x81"
- "%@ HDS-over-TCP peer selected: %s from %s (%{private}@)"
- "%s     IPV6_PKTINFO: ifindex=%d, addr=%s\n"
- "%s     IPV6_TCLASS: 0x%02x (DSCP 0x%02x)\n"
- "%s     IP_PKTINFO: ifindex=%d, ipi_spec_dst=%s, ipi_addr=%s\n"
- "%s     IP_TOS: 0x%02x (DSCP 0x%02x)\n"
- "%s     SO_TRAFFIC_CLASS: %d\n"
- "%s   No control messages.\n"
- "%s   cmsg: level=%d, type=%d, len=%u\n"
- "%s   iov[%d]: base=%p, len=%zu\n"
- "%s --- End msghdr Info ---\n"
- "%s --- msghdr Info ---\n"
- "%s msg_controllen: %u\n"
- "%s msg_flags: 0x%x ["
- "%s msg_iovlen: %d\n"
- "%s msg_name: AF_INET %s:%d (len %d)\n"
- "%s msg_name: AF_INET6 %s:%d (len %d)\n"
- "%s msg_name: NULL (len %d)\n"
- "%s msg_name: Unknown Family %d (len %d)\n"
- "'%s'"
- "(resource_param.length + 1) <= coap_opt_length(query_filter)"
- "*   %s: failed to send %zd bytes\n"
- "*  %s: failed to send %zd bytes\n"
- "*  %s: read error\n"
- "*  %s: received %zd bytes\n"
- "*  %s: sent %zd bytes\n"
- "**  %s: tid=%d: already in-use - dropped\n"
- "** %s: tid=%d: added to retransmit queue (%ums)\n"
- "** %s: tid=%d: delayed\n"
- "** %s: tid=%d: give up after %d attempts\n"
- "** %s: tid=%d: not transmitted after disconnect\n"
- "** %s: tid=%d: removed\n"
- "** %s: tid=%d: retransmission #%d\n"
- "** %s: tid=%d: transmitted after delay\n"
- "** removed observer %s\n"
- "***%s: new incoming session\n"
- "***%s: new outgoing session\n"
- "***%s: sending CSM\n"
- "***%s: session ack_random_factor set to %d.%03d\n"
- "***%s: session closed\n"
- "***%s: session disconnected (reason %d)\n"
- "***EVENT: 0x%04x\n"
- ":%d"
- "<HAPCameraBufferActivityCommandRequest start=%@, duration=%@, activity=%@>"
- "<HAPCameraVideoStreamCapabilities identifier=%@, quality=%@, width=%@, height=%@, framesPerSecond=%@, averageBitrate=%@, peakBitrate=%@>"
- "<libcoap> Unknown log level (%u) for message: %{private}s"
- "Address %@ does not match any local interface, assuming Thread"
- "Also setting SO_TRAFFIC_CLASS to %d (mapped from DSCP %d)\n"
- "Block-wise-Transfer"
- "CIPH"
- "COAP_PROTO_RELIABLE(session->proto)"
- "Chosen sock->fd = %d, flags = %d\n"
- "Coap Network Read"
- "Coap_write timeout %u, requested time %u"
- "Could not get next control message header for AQM.\n"
- "Delegate does not support requestPairVerifyTLKWithCompletion: - cannot proceed with NFC pair-setup"
- "ECDSA pairing key already exists for peer; reporting already-paired"
- "Failed to disconnect tag: %@"
- "Failed to run coap_run_once"
- "Failed to select HAP AID: %@"
- "Failed to start reader session: %@"
- "Failed to updated keychain item to set invisible with error: %@"
- "Failed to updated keychain item to set invisible with error: %d"
- "Failing HAP Browser instantioation - nil delegate"
- "ICMP port unreachable; failing this session's queued messages now"
- "Initialized HAPNFCReaderSession with delegate: %@"
- "Invalid socket file descriptor (fd = -1).\n"
- "MSG_CTRUNC "
- "MSG_TRUNC "
- "NFC reader session started"
- "NLM keep-alive listener active, skipping reachability client"
- "NLM: %@ Transport capabilities - WiFi:%@ Thread:%@ KeepAlive:%@"
- "NLM: %@ isThreadIPv6Address: %{BOOL}d"
- "NLM: %@ session->addr_info.local family: %d (AF_INET=%d, AF_INET6=%d)"
- "NLM: Received Empty CON ping (MID=%d), sending RST"
- "Pipe closed unexpectedly"
- "Pre-warm AID selection failed (non-fatal): %@"
- "Pre-warm transition [%{public}s]: prewarming=%d searching=%d rearmCount=%lu/%lu hasReaderSession=%d hasDetectedServer=%d"
- "Pre-warming Thread credentials during M1"
- "Pre-warming WiFi credentials during M1"
- "Reaping stale pre-warm-detected NFC server (connection lost before consent)"
- "Resolver pipeline factory returned nil"
- "Resolver: never-delivered health-check restart for deviceID=%{public}@"
- "Resolver: pipeline delivered fatal error for deviceID=%{public}@ domain=%{public}@ code=%ld marker=%ld"
- "Resolver: pipeline factory failed for deviceID=%{public}@"
- "Secondary(Thread)"
- "Setting IPV6_TCLASS to 0x%x (DSCP %d)\n"
- "Setting IP_TOS to 0x%x (DSCP %d)\n"
- "Skipping network credential pre-warming - accessory does not support AES-CCM"
- "TLK not available for NFC pair-setup"
- "TX: "
- "Unsupported address family for DSCP/AQM. Sending without it.\n"
- "Using connected socket path (msg_name=NULL).\n"
- "Using unconnected socket path (msg_name set).\n"
- "[%{public}@] Delegate does not support requestPairVerifyTLKWithCompletion: - cannot proceed with NFC pair-setup"
- "[%{public}@] ECDSA pairing key already exists for peer; reporting already-paired"
- "[%{public}@] Failed to disconnect tag: %@"
- "[%{public}@] Failed to select HAP AID: %@"
- "[%{public}@] Failed to start reader session: %@"
- "[%{public}@] Failed to updated keychain item to set invisible with error: %@"
- "[%{public}@] Failed to updated keychain item to set invisible with error: %d"
- "[%{public}@] Failing HAP Browser instantioation - nil delegate"
- "[%{public}@] Initialized HAPNFCReaderSession with delegate: %@"
- "[%{public}@] NFC reader session started"
- "[%{public}@] Pre-warm AID selection failed (non-fatal): %@"
- "[%{public}@] Pre-warm transition [%{public}s]: prewarming=%d searching=%d rearmCount=%lu/%lu hasReaderSession=%d hasDetectedServer=%d"
- "[%{public}@] Reaping stale pre-warm-detected NFC server (connection lost before consent)"
- "[%{public}@] [Timing] NFC duplicate existence-check: %.2fms"
- "[Timing] NFC duplicate existence-check: %.2fms"
- "]\n"
- "address.c"
- "block.c"
- "call custom handler for resource '%*.*s'\n"
- "cannot generate response\r\n"
- "cannot send response for message %d\n"
- "cannot send response for transaction %d\n"
- "cannot send response for transaction %u\n"
- "coap_encode_var_safe(buf, sizeof(buf), COAP_MEDIATYPE_APPLICATION_LINK_FORMAT) == 1"
- "coap_free_endpoint"
- "coap_get_data"
- "coap_network_read"
- "coap_network_read: %s\n"
- "coap_network_read: unreachable\n"
- "coap_network_send"
- "coap_network_send: %s\n"
- "coap_pdu_parse: missing payload start code\n"
- "coap_pdu_parse_header_size"
- "coap_pdu_parse_header_size(proto, data) <= length"
- "coap_pdu_parse_size"
- "coap_print_wellknown"
- "coap_send_pdu_dscp"
- "coap_send_pdu_dscp failed: %s (%d)\n"
- "coap_send_pdu_dscp: Session state = %d\n"
- "coap_session_release"
- "coap_session_send"
- "coap_session_send_csm"
- "coap_socket_accept_tcp: accept: %s\n"
- "coap_socket_accept_tcp: getsockname: %s\n"
- "coap_socket_accept_tcp: ioctl FIONBIO: %s\n"
- "coap_socket_connect_tcp1: bind: %s\n"
- "coap_socket_connect_tcp1: connect: %s\n"
- "coap_socket_connect_tcp1: getpeername: %s\n"
- "coap_socket_connect_tcp1: getsockname: %s\n"
- "coap_socket_connect_tcp1: ioctl FIONBIO: %s\n"
- "coap_socket_connect_tcp1: setsockopt IPV6_V6ONLY: %s\n"
- "coap_socket_connect_tcp1: setsockopt SO_REUSEADDR: %s\n"
- "coap_socket_connect_tcp1: socket: %s\n"
- "coap_socket_connect_tcp1: unsupported sa_family\n"
- "coap_socket_connect_tcp: getpeername: %s\n"
- "coap_socket_connect_tcp: getsockname: %s\n"
- "coap_socket_connect_udp: connect: %s\n"
- "coap_socket_connect_udp: unsupported sa_family\n"
- "coap_socket_finish_connect_tcp: connect failed: %s\n"
- "coap_socket_finish_connect_tcp: getsockopt: %s\n"
- "coap_socket_read: recv: %s\n"
- "coap_socket_write: send: %s\n"
- "coap_wellknown_response"
- "coap_wellknown_response: cannot add Block2 option\n"
- "coap_wellknown_response: cannot add token\n"
- "coap_wellknown_response: cannot create PDU\n"
- "coap_wellknown_response: coap_add_data failed\n"
- "coap_wellknown_response: insufficient storage space\n"
- "coap_wellknown_response: message to small even for szx == 0\n"
- "coap_wellknown_response: undefined resource\n"
- "coap_write_block_opt"
- "create block\n"
- "create default response for %s\n"
- "create new subscription\n"
- "get_wkc_len: coap_print_wellknown() returned %zu\n"
- "got RST for message %d\n"
- "handle_request"
- "have wellknown response %p\n"
- "insufficient space for block option\n"
- "method not allowed for .well-known/core\n"
- "net.c"
- "no_response"
- "not enough space, even the smallest block does not fit"
- "option.c"
- "packet"
- "pdu->data == NULL"
- "pdu->max_hdr_size >= 2"
- "pdu->max_hdr_size >= 3"
- "pdu->max_hdr_size >= 6"
- "pdu->used_size >= pdu->token_length"
- "pdu.c"
- "proto == COAP_PROTO_TCP || proto == COAP_PROTO_TLS"
- "removed observer tid %s\n"
- "resource.c"
- "resp->used_size <= resp->max_size"
- "response == NULL"
- "sock"
- "v24@?0@\"HAP2CoAPClient\"8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}IidddIddddCddI[32{?=SdC}]}16"
- "v24@?0^{coap_context_t=[6S]^{coap_resource_t}^{coap_resource_t}^{coap_async_state_t}Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^?^?^?^?^v*Q*QIIIII^v}8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}IidddIddddCddI[32{?=SdC}]}16"
- "\x91\xf0\xf0Q!"
```
