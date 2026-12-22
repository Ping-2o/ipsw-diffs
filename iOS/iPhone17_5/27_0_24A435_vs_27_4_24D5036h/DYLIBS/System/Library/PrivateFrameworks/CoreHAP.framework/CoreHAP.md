## CoreHAP

> `/System/Library/PrivateFrameworks/CoreHAP.framework/CoreHAP`

```diff

-1493.1.5.1.1
-  __TEXT.__text: 0x2add7c
-  __TEXT.__objc_methlist: 0x18cc0
-  __TEXT.__const: 0x1240
+1535.4.8.0.0
+  __TEXT.__text: 0x323d44
+  __TEXT.__objc_methlist: 0x1d550
+  __TEXT.__const: 0x1af8
   __TEXT.__dlopen_cstrs: 0x4e
-  __TEXT.__constg_swiftt: 0x960
-  __TEXT.__swift5_typeref: 0x3e4
-  __TEXT.__swift5_builtin: 0x50
-  __TEXT.__swift5_reflstr: 0x474
-  __TEXT.__swift5_fieldmd: 0x3f0
-  __TEXT.__swift5_assocty: 0xc0
-  __TEXT.__swift5_proto: 0x50
-  __TEXT.__swift5_types: 0x30
-  __TEXT.__cstring: 0x146d5
-  __TEXT.__oslogstring: 0x4514e
-  __TEXT.__swift5_capture: 0x288
-  __TEXT.__gcc_except_tab: 0x5eb8
-  __TEXT.__unwind_info: 0x77d0
-  __TEXT.__eh_frame: 0x1080
+  __TEXT.__constg_swiftt: 0xe0c
+  __TEXT.__swift5_typeref: 0x58d
+  __TEXT.__swift5_builtin: 0xf0
+  __TEXT.__swift5_reflstr: 0x9a1
+  __TEXT.__swift5_fieldmd: 0x778
+  __TEXT.__swift5_assocty: 0x198
+  __TEXT.__swift5_proto: 0x8c
+  __TEXT.__swift5_types: 0x64
+  __TEXT.__cstring: 0x19382
+  __TEXT.__swift5_protos: 0x4
+  __TEXT.__oslogstring: 0x4ea5d
+  __TEXT.__swift5_capture: 0x350
+  __TEXT.__gcc_except_tab: 0x728c
+  __TEXT.__unwind_info: 0x8d70
+  __TEXT.__eh_frame: 0x10e8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x59e8
-  __DATA_CONST.__objc_classlist: 0xc20
-  __DATA_CONST.__objc_catlist: 0x30
-  __DATA_CONST.__objc_protolist: 0x3b0
+  __DATA_CONST.__const: 0x69e0
+  __DATA_CONST.__objc_classlist: 0xde8
+  __DATA_CONST.__objc_catlist: 0x28
+  __DATA_CONST.__objc_protolist: 0x3f0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x8358
-  __DATA_CONST.__objc_protorefs: 0x100
-  __DATA_CONST.__objc_superrefs: 0xa68
+  __DATA_CONST.__objc_selrefs: 0x9d98
+  __DATA_CONST.__objc_protorefs: 0x110
+  __DATA_CONST.__objc_superrefs: 0xc10
   __DATA_CONST.__objc_arraydata: 0x200
-  __DATA_CONST.__got: 0x1030
-  __AUTH_CONST.__const: 0x14b8
-  __AUTH_CONST.__cfstring: 0x10080
-  __AUTH_CONST.__objc_const: 0x2b2c0
-  __AUTH_CONST.__objc_intobj: 0x738
-  __AUTH_CONST.__objc_floatobj: 0x20
+  __DATA_CONST.__got: 0x1218
+  __AUTH_CONST.__const: 0x1cf8
+  __AUTH_CONST.__cfstring: 0x11c20
+  __AUTH_CONST.__objc_const: 0x33628
+  __AUTH_CONST.__weak_auth_got: 0x10
+  __AUTH_CONST.__objc_intobj: 0x780
   __AUTH_CONST.__objc_doubleobj: 0x40
+  __AUTH_CONST.__objc_floatobj: 0x20
   __AUTH_CONST.__objc_arrayobj: 0xc0
-  __AUTH_CONST.__auth_got: 0x1340
-  __AUTH.__objc_data: 0x73b8
-  __AUTH.__data: 0xb0
+  __AUTH_CONST.__auth_got: 0x14d8
+  __AUTH.__objc_data: 0x8990
+  __AUTH.__data: 0x140
   __AUTH.__thread_vars: 0x30
   __AUTH.__thread_bss: 0x28
-  __DATA.__objc_ivar: 0x1924
-  __DATA.__data: 0x2da2
+  __DATA.__objc_ivar: 0x1edc
+  __DATA.__data: 0x3268
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0xee0
-  __DATA.__common: 0x8
-  __DATA_DIRTY.__objc_data: 0xfc8
+  __DATA.__bss: 0x1e40
+  __DATA.__common: 0x90
+  __DATA_DIRTY.__objc_data: 0x1108
   __DATA_DIRTY.__data: 0x48
-  __DATA_DIRTY.__bss: 0xa8
+  __DATA_DIRTY.__bss: 0xf0
   __DATA_DIRTY.__common: 0x20
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 98FBFF8D-968B-330F-891C-F456106FB60A
-  Functions: 9860
-  Symbols:   16522
-  CStrings:  7181
+  UUID: AAF56E43-1824-3C7B-99F4-4C6DF6526067
+  Functions: 11853
+  Symbols:   19374
+  CStrings:  8156
 
Symbols:
+ +[HAP2AccessoryDeviceIPAddress accessoryDeviceIPAddressWithSerializedData:]
+ +[HAP2AccessoryServerCoordinator(Test) coordinatorForUnitTestsWithBrowser:operationQueue:delegate:]
+ +[HAP2AccessoryServerDiscoveryHAPAccessoryInfo accessoryInfoWithDeviceID:rawDiscoveryInfo:]
+ +[HAP2AccessoryServerIPCacheData dataWithDictionary:deviceID:]
+ +[HAP2AccessoryServerIPCacheData logCategory]
+ +[HAP2CoAPIOThread libcoapLogLevel]
+ +[HAP2SessionKeepAliveConfiguration computeSelectedConfigurationForTransportType:isSleepyEndDevice:supportedMinInterval:supportedMaxInterval:supportedMinRange:]
+ +[HAP2ThreadNetworkUtil _eventQueue]
+ +[HAP2ThreadNetworkUtil _fetchMeshLocalPrefixFromXPC]
+ +[HAP2ThreadNetworkUtil _interfaceContainingIPv6Address:fromInterfaces:]
+ +[HAP2ThreadNetworkUtil _setSharedThreadClient:]
+ +[HAP2ThreadNetworkUtil forceRefreshMeshLocalPrefix]
+ +[HAP2ThreadNetworkUtil isInfraIPv6Address:fromInterfaces:]
+ +[HAP2ThreadNetworkUtil isNetworkLinkManagementEnabled]
+ +[HAP2ThreadNetworkUtil setupEventSubscriptions]
+ +[HAPAVCStreamingControlCommandWrapper parsedFromData:error:]
+ +[HAPAVCStreamingControlRequest parsedFromData:error:]
+ +[HAPAVCStreamingControlResponse parsedFromData:error:]
+ +[HAPAVCStreamingControlStatusWrapper parsedFromData:error:]
+ +[HAPAVCViewerRegistrationOperationWrapper parsedFromData:error:]
+ +[HAPBluetoothMetrics parsedFromData:error:]
+ +[HAPBootReasonsMetrics parsedFromData:error:]
+ +[HAPCHMMetrics parsedFromData:error:]
+ +[HAPCharacteristicResponseTuple responseTupleForNullValueOfCharacteristic:]
+ +[HAPConnectionHealthMonitor parsedFromData:error:]
+ +[HAPContributingSensor parsedFromData:error:]
+ +[HAPDefaultWorkQueueFactory sharedFactory]
+ +[HAPErrorCountersMetrics parsedFromData:error:]
+ +[HAPErrorCountersMetricsEntry parsedFromData:error:]
+ +[HAPErrorEntry parsedFromData:error:]
+ +[HAPErrorStatus parsedFromData:error:]
+ +[HAPErrorStatusCodeWrapper parsedFromData:error:]
+ +[HAPHKSV3UploadLatencyMetrics parsedFromData:error:]
+ +[HAPIPAddressVersionWrapper parsedFromData:error:]
+ +[HAPMetricEventBluetoothVersionTypeWrapper parsedFromData:error:]
+ +[HAPMetricEventPowerSourcesBitmaskWrapper parsedFromData:error:]
+ +[HAPMetricEventPowerSourcesEnumWrapper parsedFromData:error:]
+ +[HAPMetricEventThreadFirstRestartConnectivityStateWrapper parsedFromData:error:]
+ +[HAPMetricEventWiFiFirstRestartConnectivityStateWrapper parsedFromData:error:]
+ +[HAPMetricEventWiFiVersionTypeWrapper parsedFromData:error:]
+ +[HAPNFCTagContents tagContentsWithNDEFMessage:tagIdentifier:technology:]
+ +[HAPNFCTagContents tagContentsWithNDEFMessageData:tagIdentifier:technology:]
+ +[HAPPowerMetrics parsedFromData:error:]
+ +[HAPSaturationMetrics parsedFromData:error:]
+ +[HAPSensorList parsedFromData:error:]
+ +[HAPSessionKeepAliveTransportTypeWrapper parsedFromData:error:]
+ +[HAPStabilityMetrics parsedFromData:error:]
+ +[HAPStabilityMetricsBootReasonTypeWrapper parsedFromData:error:]
+ +[HAPStabilityMetricsHardwareFaultTypeWrapper parsedFromData:error:]
+ +[HAPTLVPreferredWiFiEntry parsedFromData:error:]
+ +[HAPTLVPreferredWiFiList parsedFromData:error:]
+ +[HAPTLVSelectedSessionKeepAliveConfigurationEntry parsedFromData:error:]
+ +[HAPTLVSelectedSessionKeepAliveConfigurationList parsedFromData:error:]
+ +[HAPTLVSessionTransportEndpointAddress parsedFromData:error:]
+ +[HAPTLVSessionTransportEndpointEntry parsedFromData:error:]
+ +[HAPTLVSessionTransportEndpointList parsedFromData:error:]
+ +[HAPTLVSupportedSessionKeepAliveConfigurationEntry parsedFromData:error:]
+ +[HAPTLVSupportedSessionKeepAliveConfigurationList parsedFromData:error:]
+ +[HAPThermalMetrics parsedFromData:error:]
+ +[HAPWiFiMetrics parsedFromData:error:]
+ -[HAP2AccessoryAddressLists .cxx_destruct]
+ -[HAP2AccessoryAddressLists cachedPrimary]
+ -[HAP2AccessoryAddressLists cachedSecondary]
+ -[HAP2AccessoryAddressLists description]
+ -[HAP2AccessoryAddressLists initWithPrimary:secondary:]
+ -[HAP2AccessoryAddressLists initWithPrimary:secondary:cachedPrimary:cachedSecondary:]
+ -[HAP2AccessoryAddressLists isEmpty]
+ -[HAP2AccessoryAddressLists primary]
+ -[HAP2AccessoryAddressLists secondary]
+ -[HAP2AccessoryAddressLists setCachedPrimary:]
+ -[HAP2AccessoryAddressLists setCachedSecondary:]
+ -[HAP2AccessoryAddressLists setPrimary:]
+ -[HAP2AccessoryAddressLists setSecondary:]
+ -[HAP2AccessoryAddressResolverPipeline .cxx_destruct]
+ -[HAP2AccessoryAddressResolverPipeline _acquireDNSContextOwnership]
+ -[HAP2AccessoryAddressResolverPipeline _clearAllAddresses]
+ -[HAP2AccessoryAddressResolverPipeline _coapAddressFromGAIResult:outAddress:]
+ -[HAP2AccessoryAddressResolverPipeline _handleGetaddrinfoEvent:error:]
+ -[HAP2AccessoryAddressResolverPipeline _handleGetaddrinfoResults:count:]
+ -[HAP2AccessoryAddressResolverPipeline _handleResolveCallbackWithError:hostname:port:]
+ -[HAP2AccessoryAddressResolverPipeline _recordAddedAddress:]
+ -[HAP2AccessoryAddressResolverPipeline _recordRemovedAddress:]
+ -[HAP2AccessoryAddressResolverPipeline _releaseDNSContextOwnership]
+ -[HAP2AccessoryAddressResolverPipeline _restampWorkingSetWithResolvedPort]
+ -[HAP2AccessoryAddressResolverPipeline _startGetaddrinfoForHostname:]
+ -[HAP2AccessoryAddressResolverPipeline cancel]
+ -[HAP2AccessoryAddressResolverPipeline initWithQueue:updateHandler:errorHandler:]
+ -[HAP2AccessoryAddressResolverPipeline publishedAddresses]
+ -[HAP2AccessoryAddressResolverPipeline startWithServiceName:serviceType:serviceDomain:]
+ -[HAP2AccessoryDNSResolver .cxx_destruct]
+ -[HAP2AccessoryDNSResolver _applyCachedIP:transportType:notifySubscriber:seedAgingClock:]
+ -[HAP2AccessoryDNSResolver _beginRetryLadderOnQueue]
+ -[HAP2AccessoryDNSResolver _clearPendingRetryRungOnQueue]
+ -[HAP2AccessoryDNSResolver _fireRetryRungOnQueueWithGeneration:]
+ -[HAP2AccessoryDNSResolver _handlePipelineError:]
+ -[HAP2AccessoryDNSResolver _handlePipelineUpdate:]
+ -[HAP2AccessoryDNSResolver _restartPipelineOnQueue]
+ -[HAP2AccessoryDNSResolver _scheduleNextRetryRungOnQueue]
+ -[HAP2AccessoryDNSResolver _seedCachedIP:transportType:]
+ -[HAP2AccessoryDNSResolver _startPipelineOnQueue]
+ -[HAP2AccessoryDNSResolver _tearDownPipeline]
+ -[HAP2AccessoryDNSResolver _test_setBecameEmptyAt:]
+ -[HAP2AccessoryDNSResolver attachCacheSubscriber:]
+ -[HAP2AccessoryDNSResolver attachDelegate:]
+ -[HAP2AccessoryDNSResolver becameEmptyAt]
+ -[HAP2AccessoryDNSResolver cachedIPDidUpdate:transportType:]
+ -[HAP2AccessoryDNSResolver currentAddresses]
+ -[HAP2AccessoryDNSResolver dealloc]
+ -[HAP2AccessoryDNSResolver deferAgingClockIfRunning]
+ -[HAP2AccessoryDNSResolver detachCacheSubscriber:]
+ -[HAP2AccessoryDNSResolver detachDelegate:]
+ -[HAP2AccessoryDNSResolver deviceID]
+ -[HAP2AccessoryDNSResolver initWithDeviceID:serviceName:managerQueue:pipelineFactory:]
+ -[HAP2AccessoryDNSResolver performHealthCheck]
+ -[HAP2AccessoryDNSResolver serviceName]
+ -[HAP2AccessoryDNSResolver startPipeline]
+ -[HAP2AccessoryDNSResolver stopPipeline]
+ -[HAP2AccessoryDNSResolver updateServiceName:]
+ -[HAP2AccessoryDeviceIPAddress _classifyTransportType:]
+ -[HAP2AccessoryDeviceIPAddress copyWithZone:]
+ -[HAP2AccessoryDeviceIPAddress debugDescription]
+ -[HAP2AccessoryDeviceIPAddress hash]
+ -[HAP2AccessoryDeviceIPAddress isEqual:]
+ -[HAP2AccessoryDeviceIPAddress isIPv6]
+ -[HAP2AccessoryDeviceIPAddress serializedData]
+ -[HAP2AccessoryDeviceIPAddress transportType]
+ -[HAP2AccessoryServer _attachResolverAndForwardToTransport:]
+ -[HAP2AccessoryServer _cancelAccessoryDiscoveryRetry]
+ -[HAP2AccessoryServer _controllerUnchecked]
+ -[HAP2AccessoryServer _isKeepAliveActive]
+ -[HAP2AccessoryServer _runResolverReactiveWorkWithWas:now:connectionState:]
+ -[HAP2AccessoryServer _setHasDiscoveryAdvertisementLockOnly:]
+ -[HAP2AccessoryServer _setHasThreadAdvertisement:]
+ -[HAP2AccessoryServer _setHasWiFiAdvertisement:]
+ -[HAP2AccessoryServer _startConfirming]
+ -[HAP2AccessoryServer accessoryDiscoveryRetryTimer]
+ -[HAP2AccessoryServer dnsResolver]
+ -[HAP2AccessoryServer failedDiscoveryRetryCount]
+ -[HAP2AccessoryServer hasSeededSinceResolverAttach]
+ -[HAP2AccessoryServer hasThreadAdvertisement]
+ -[HAP2AccessoryServer hasWiFiAdvertisement]
+ -[HAP2AccessoryServer lastObservedHasAdvertisement]
+ -[HAP2AccessoryServer setAccessoryDiscoveryRetryTimer:]
+ -[HAP2AccessoryServer setDnsResolver:]
+ -[HAP2AccessoryServer setFailedDiscoveryRetryCount:]
+ -[HAP2AccessoryServer setHasSeededSinceResolverAttach:]
+ -[HAP2AccessoryServer setHasThreadAdvertisement:]
+ -[HAP2AccessoryServer setHasWiFiAdvertisement:]
+ -[HAP2AccessoryServer setKeepAliveListener:]
+ -[HAP2AccessoryServer setLastObservedHasAdvertisement:]
+ -[HAP2AccessoryServer(Paired) closeSessionWithCompletion:]
+ -[HAP2AccessoryServer(Paired) configureKeepAliveListener:]
+ -[HAP2AccessoryServer(Paired) currentResolverSnapshot]
+ -[HAP2AccessoryServer(Paired) didChangeLocalEndpoints]
+ -[HAP2AccessoryServer(Paired) didChangeThreadAdvertisement:]
+ -[HAP2AccessoryServer(Paired) didChangeWiFiAdvertisement:]
+ -[HAP2AccessoryServer(Paired) didReceiveHeartbeatOnTransport:]
+ -[HAP2AccessoryServer(Paired) didRegisterTransportEndpoints:]
+ -[HAP2AccessoryServer(Paired) mergeWithNewlyDiscoveredPairedAccessoryServer:resolver:]
+ -[HAP2AccessoryServer(Paired) notifyReestablishedSecureSession]
+ -[HAP2AccessoryServer(Paired) pairVerifyDidCompleteOnIPAddress:transportType:]
+ -[HAP2AccessoryServer(Paired) pairVerifyDidFailOnIPAddress:transportType:error:]
+ -[HAP2AccessoryServer(Paired) readLocalEndpointsWithHandler:]
+ -[HAP2AccessoryServer(Paired) resolver:didUpdateAddresses:]
+ -[HAP2AccessoryServer(Paired) restartKeepAliveListener]
+ -[HAP2AccessoryServer(Paired) timerDidFire:]
+ -[HAP2AccessoryServer(PairedInternal) _closeSessionIfConnectedIPAddressStaleForTransport:]
+ -[HAP2AccessoryServer(PairedInternal) _handleProbeCompletion:forKeepAliveTransport:]
+ -[HAP2AccessoryServer(PairedInternal) _haveAllTransportsHitFailureThreshold]
+ -[HAP2AccessoryServer(PairedInternal) keepAliveListener:didMissHeartbeatOnTransport:expectedInterval:timeSinceLastHeartbeat:allTransportsMissed:]
+ -[HAP2AccessoryServer(PairedInternal) keepAliveListenerDidCompleteIPPortPairCheck:]
+ -[HAP2AccessoryServer(Test) _test_becomePaired]
+ -[HAP2AccessoryServer(Test) _test_hasDiscoveryAdvertisement]
+ -[HAP2AccessoryServer(Test) _test_hasSeededSinceResolverAttach]
+ -[HAP2AccessoryServer(Test) _test_isInternallyPaired]
+ -[HAP2AccessoryServer(Test) _test_lastObservedHasAdvertisement]
+ -[HAP2AccessoryServer(Test) _test_reactiveWorkRecorderBlock]
+ -[HAP2AccessoryServer(Test) _test_setConnectionStateUnreachable]
+ -[HAP2AccessoryServer(Test) _test_setHasSeededSinceResolverAttach:]
+ -[HAP2AccessoryServer(Test) _test_setInternallyPaired:]
+ -[HAP2AccessoryServer(Test) set_test_reactiveWorkRecorderBlock:]
+ -[HAP2AccessoryServer(Unpaired) localPairingIdentityForPairingDriver:error:]
+ -[HAP2AccessoryServer(Unpaired) pairingDriver:saveRemoteECDSAPairingKey:forAccessoryIdentifier:error:]
+ -[HAP2AccessoryServer(Unpaired) pairingDriver:saveRemotePairingIdentity:error:]
+ -[HAP2AccessoryServerBrowser _armPTRRevalidationWindow]
+ -[HAP2AccessoryServerBrowser _buildActiveDeviceIDsSet]
+ -[HAP2AccessoryServerBrowser _cancelPTRRevalidationWindow]
+ -[HAP2AccessoryServerBrowser _fireRevalidationSweep]
+ -[HAP2AccessoryServerBrowser _initializeFromCachedRecord:deviceID:]
+ -[HAP2AccessoryServerBrowser _performAuditPass]
+ -[HAP2AccessoryServerBrowser _reinitializeFromCachedRecordsAfterCoordinatorsStarted]
+ -[HAP2AccessoryServerBrowser _restoreCachedAccessoryServersIfNeeded]
+ -[HAP2AccessoryServerBrowser attachSelfAsCacheSubscriberOnResolver:]
+ -[HAP2AccessoryServerBrowser auditScheduler]
+ -[HAP2AccessoryServerBrowser cachedIPDidUpdate:transportType:forDeviceID:]
+ -[HAP2AccessoryServerBrowser currentPTRs]
+ -[HAP2AccessoryServerBrowser dealloc]
+ -[HAP2AccessoryServerBrowser existingPTRs]
+ -[HAP2AccessoryServerBrowser hasCurrentPTRForDeviceID:]
+ -[HAP2AccessoryServerBrowser hasDiscoveryAdvertisementForAccessoryWithID:]
+ -[HAP2AccessoryServerBrowser hasThreadAdvertisementForAccessoryWithID:]
+ -[HAP2AccessoryServerBrowser hasWiFiAdvertisementForAccessoryWithID:]
+ -[HAP2AccessoryServerBrowser ipCache]
+ -[HAP2AccessoryServerBrowser isInitialCacheRestored]
+ -[HAP2AccessoryServerBrowser localPairingIdentityForDeviceID:error:]
+ -[HAP2AccessoryServerBrowser noteBonjourAdvertisementUpdatedForDeviceID:rawDiscoveryInfo:]
+ -[HAP2AccessoryServerBrowser noteBrowsedPTRAddForDeviceID:serviceName:]
+ -[HAP2AccessoryServerBrowser noteBrowsedPTRRemoveForDeviceID:]
+ -[HAP2AccessoryServerBrowser noteResolverReapedForDeviceID:]
+ -[HAP2AccessoryServerBrowser pendingRevalidationPTRs]
+ -[HAP2AccessoryServerBrowser resolverRegistry]
+ -[HAP2AccessoryServerBrowser revalidationTimer]
+ -[HAP2AccessoryServerBrowser setAuditScheduler:]
+ -[HAP2AccessoryServerBrowser setIPCache:]
+ -[HAP2AccessoryServerBrowser setIpCache:]
+ -[HAP2AccessoryServerBrowser setIsInitialCacheRestored:]
+ -[HAP2AccessoryServerBrowser setPendingRevalidationPTRs:]
+ -[HAP2AccessoryServerBrowser setResolverRegistry:]
+ -[HAP2AccessoryServerBrowser setRevalidationTimer:]
+ -[HAP2AccessoryServerBrowser(Test) _test_auditScheduler]
+ -[HAP2AccessoryServerBrowser(Test) _test_hasDiscoveryAdvertisementForAccessoryWithID:]
+ -[HAP2AccessoryServerBrowser(Test) _test_hasThreadAdvertisementForAccessoryWithID:]
+ -[HAP2AccessoryServerBrowser(Test) _test_hasWiFiAdvertisementForAccessoryWithID:]
+ -[HAP2AccessoryServerBrowser(Test) _test_performAuditPass]
+ -[HAP2AccessoryServerBrowser(Test) _test_restoreCachedAccessoryServersIfNeeded]
+ -[HAP2AccessoryServerBrowser(Test) _test_setLivePairedServers:]
+ -[HAP2AccessoryServerBrowser(Test) _test_setResolverRegistry:]
+ -[HAP2AccessoryServerController _announceReestablishedSessionIfNeeded]
+ -[HAP2AccessoryServerController applyResolverAddresses:completion:]
+ -[HAP2AccessoryServerController checkConnectedIPAddressStaleOnTransport:completion:]
+ -[HAP2AccessoryServerController closeClientOnTransport:completion:]
+ -[HAP2AccessoryServerController closeSessionWithCompletion:]
+ -[HAP2AccessoryServerController didRegisterTransportEndpoints:]
+ -[HAP2AccessoryServerController forceSessionExpired]
+ -[HAP2AccessoryServerController hasArmedCacheOnlyLatch]
+ -[HAP2AccessoryServerController isReadingAttributeDatabase]
+ -[HAP2AccessoryServerController localPairingIdentityForSecureTransport:error:]
+ -[HAP2AccessoryServerController readLocalEndpointsWithHandler:]
+ -[HAP2AccessoryServerController secureTransport:didChangeThreadAdvertisement:]
+ -[HAP2AccessoryServerController secureTransport:didChangeWiFiAdvertisement:]
+ -[HAP2AccessoryServerController secureTransport:didReceiveHeartbeatOnTransport:]
+ -[HAP2AccessoryServerController secureTransport:ecdsaLongTermPublicKeyForPeerWithIdentifier:error:]
+ -[HAP2AccessoryServerController secureTransport:localPairingIdentityForECDSAKeyPairSetupSession:error:]
+ -[HAP2AccessoryServerController secureTransport:pairVerifyDidCompleteOnIPAddress:transportType:]
+ -[HAP2AccessoryServerController secureTransport:pairVerifyDidFailOnIPAddress:transportType:error:]
+ -[HAP2AccessoryServerController secureTransport:remotePairingIdentityForDeviceID:error:]
+ -[HAP2AccessoryServerController secureTransportCurrentResolverSnapshot:]
+ -[HAP2AccessoryServerController secureTransportDidChangeLocalEndpoints:]
+ -[HAP2AccessoryServerController sendProbeOnTransport:completion:]
+ -[HAP2AccessoryServerController setUnitTest_useHH2:]
+ -[HAP2AccessoryServerCoordinator _didDiscoverAccessory:fromMDNSEvent:completion:]
+ -[HAP2AccessoryServerCoordinator initializePairedAccessoryServerFromCachedInfo:]
+ -[HAP2AccessoryServerCoordinator(Test) _test_deliverDiscovery:]
+ -[HAP2AccessoryServerCoordinator(Test) _test_deliverLoss:]
+ -[HAP2AccessoryServerDiscoveryBonjour lastKnownAccessoryInfoByServiceKey]
+ -[HAP2AccessoryServerEncodingThread _parseCharacteristics:isMultiTransportAccessory:error:]
+ -[HAP2AccessoryServerIPCacheData .cxx_destruct]
+ -[HAP2AccessoryServerIPCacheData cachedPrimaryData]
+ -[HAP2AccessoryServerIPCacheData cachedSecondaryData]
+ -[HAP2AccessoryServerIPCacheData configurationInfo]
+ -[HAP2AccessoryServerIPCacheData deviceID]
+ -[HAP2AccessoryServerIPCacheData dictionaryRepresentation]
+ -[HAP2AccessoryServerIPCacheData initFromDictionary:deviceID:]
+ -[HAP2AccessoryServerIPCacheData initWithDeviceID:cachedPrimaryData:cachedSecondaryData:configurationInfo:]
+ -[HAP2AccessoryServerIPCacheData setCachedPrimaryData:]
+ -[HAP2AccessoryServerIPCacheData setCachedSecondaryData:]
+ -[HAP2AccessoryServerIPCacheData setConfigurationInfo:]
+ -[HAP2AccessoryServerIPCacheData setDeviceID:]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem _restoreTransportDelegate]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem finishWithError:]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem previousTransportDelegate]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem setPreviousTransportDelegate:]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem setTakenOverTransport:]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem setTakeoverTransportDelegate:]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem takenOverTransport]
+ -[HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem takeoverTransportDelegate]
+ -[HAP2AccessoryServerSecureTransportBase applyResolverAddresses:completion:]
+ -[HAP2AccessoryServerSecureTransportBase checkConnectedIPAddressStaleOnTransport:completion:]
+ -[HAP2AccessoryServerSecureTransportBase closeClientOnTransport:completion:]
+ -[HAP2AccessoryServerSecureTransportBase didRegisterTransportEndpoints:]
+ -[HAP2AccessoryServerSecureTransportBase hasArmedCacheOnlyLatch]
+ -[HAP2AccessoryServerSecureTransportBase lastCompletedMessageID]
+ -[HAP2AccessoryServerSecureTransportBase readLocalEndpointsWithHandler:]
+ -[HAP2AccessoryServerSecureTransportBase sendProbeOnTransport:completion:]
+ -[HAP2AccessoryServerSecureTransportBase setSupportsKeepAlive:]
+ -[HAP2AccessoryServerSecureTransportBase setSupportsSessionTransportEndpointList:]
+ -[HAP2AccessoryServerSecureTransportBase setSupportsThreadTransport:]
+ -[HAP2AccessoryServerSecureTransportBase setSupportsWiFiTransport:]
+ -[HAP2AccessoryServerSecureTransportBase transport:didChangeThreadAdvertisement:]
+ -[HAP2AccessoryServerSecureTransportBase transport:didChangeWiFiAdvertisement:]
+ -[HAP2AccessoryServerSecureTransportBase transport:didReceiveHeartbeatOnTransport:]
+ -[HAP2AccessoryServerSecureTransportBase transport:pairVerifyDidCompleteOnIPAddress:transportType:]
+ -[HAP2AccessoryServerSecureTransportBase transport:pairVerifyDidFailOnIPAddress:transportType:error:]
+ -[HAP2AccessoryServerSecureTransportBase transportCurrentResolverSnapshot:]
+ -[HAP2AccessoryServerSecureTransportBase transportDidChangeLocalEndpoints:]
+ -[HAP2AccessoryServerSecureTransportPairSetup transport:didReceiveHeartbeatOnTransport:]
+ -[HAP2AccessoryServerSecureTransportPairVerify _claimStateChangeCompletionForGeneration:]
+ -[HAP2AccessoryServerSecureTransportPairVerify _clearECDSAStateForGeneration:]
+ -[HAP2AccessoryServerSecureTransportPairVerify _createSecuritySessionFromECDSASessionForGeneration:]
+ -[HAP2AccessoryServerSecureTransportPairVerify _currentStateChangeGeneration]
+ -[HAP2AccessoryServerSecureTransportPairVerify _handleECDSASessionFailure:generation:]
+ -[HAP2AccessoryServerSecureTransportPairVerify _noteSessionStarted]
+ -[HAP2AccessoryServerSecureTransportPairVerify _reopenWaitMilliseconds]
+ -[HAP2AccessoryServerSecureTransportPairVerify _test_ageLastSessionStartByMilliseconds:]
+ -[HAP2AccessoryServerSecureTransportPairVerify _test_expireReopenWait]
+ -[HAP2AccessoryServerSecureTransportPairVerify didChangeStateWithError:]
+ -[HAP2AccessoryServerTransportBase hasQueuedCloseOperation]
+ -[HAP2AccessoryServerTransportBase lastCompletedMessageID]
+ -[HAP2AccessoryServerTransportBase setSupportsKeepAlive:]
+ -[HAP2AccessoryServerTransportBase setSupportsSessionTransportEndpointList:]
+ -[HAP2AccessoryServerTransportBase setSupportsThreadTransport:]
+ -[HAP2AccessoryServerTransportBase setSupportsWiFiTransport:]
+ -[HAP2AccessoryServerTransportBase supportsKeepAlive]
+ -[HAP2AccessoryServerTransportBase supportsSessionTransportEndpointList]
+ -[HAP2AccessoryServerTransportBase supportsThreadTransport]
+ -[HAP2AccessoryServerTransportBase supportsWiFiTransport]
+ -[HAP2AccessoryServerTransportCoAP _applyResolverAddressesOffQueue:]
+ -[HAP2AccessoryServerTransportCoAP _applyResolverAddressesOnQueue:]
+ -[HAP2AccessoryServerTransportCoAP _armInitialCacheGracePeriodTimerIfNeeded]
+ -[HAP2AccessoryServerTransportCoAP _beginInitialOpenLoggingAddress:transportLabel:]
+ -[HAP2AccessoryServerTransportCoAP _buildSecondaryCoapClientWithAddress:]
+ -[HAP2AccessoryServerTransportCoAP _cancelFailoverTimer]
+ -[HAP2AccessoryServerTransportCoAP _cancelResolver]
+ -[HAP2AccessoryServerTransportCoAP _claimResolveTimeoutTimerExpecting:]
+ -[HAP2AccessoryServerTransportCoAP _completeRequest:error:path:]
+ -[HAP2AccessoryServerTransportCoAP _createCoapClient]
+ -[HAP2AccessoryServerTransportCoAP _enableRacingOnClient:transportType:]
+ -[HAP2AccessoryServerTransportCoAP _evaluateCacheMissCancelIfNeededWithLivePrimaryCount:]
+ -[HAP2AccessoryServerTransportCoAP _executeCacheMissCancel]
+ -[HAP2AccessoryServerTransportCoAP _failInitialOpenWithError:]
+ -[HAP2AccessoryServerTransportCoAP _handleInitialResolvePrimary:]
+ -[HAP2AccessoryServerTransportCoAP _handleInitialResolveSecondary:]
+ -[HAP2AccessoryServerTransportCoAP _handleInitialResolverComplete]
+ -[HAP2AccessoryServerTransportCoAP _handleLiveResolverUpdate]
+ -[HAP2AccessoryServerTransportCoAP _handleRefreshResolve:isFromPrimaryList:]
+ -[HAP2AccessoryServerTransportCoAP _handleResolve:isFromPrimaryList:]
+ -[HAP2AccessoryServerTransportCoAP _logAddress:index:]
+ -[HAP2AccessoryServerTransportCoAP _maybeApplyOffQueueWhileAwaitingInitialResolve:]
+ -[HAP2AccessoryServerTransportCoAP _maybeFireOffQueueCacheMissCancelForAddresses:]
+ -[HAP2AccessoryServerTransportCoAP _notifyLocalEndpointsChanged]
+ -[HAP2AccessoryServerTransportCoAP _openPrimaryClientForRefreshWithAddress:]
+ -[HAP2AccessoryServerTransportCoAP _openPrimaryClientIteratingWithCompletion:]
+ -[HAP2AccessoryServerTransportCoAP _openSecondaryClientForRefreshWithAddress:]
+ -[HAP2AccessoryServerTransportCoAP _openSecondaryClientIteratingIsThreadOnly:completion:]
+ -[HAP2AccessoryServerTransportCoAP _probeAcceptedLinkOnClient:transportType:attemptsLeft:]
+ -[HAP2AccessoryServerTransportCoAP _readLocalEndpointForClient:transport:into:completion:]
+ -[HAP2AccessoryServerTransportCoAP _refreshIPAddresses]
+ -[HAP2AccessoryServerTransportCoAP _resetIPsTriedThisSession]
+ -[HAP2AccessoryServerTransportCoAP _resetInitialCacheOnlyStopgapState]
+ -[HAP2AccessoryServerTransportCoAP _resolveAddress]
+ -[HAP2AccessoryServerTransportCoAP _resolveFailedWithError:]
+ -[HAP2AccessoryServerTransportCoAP _sendEndpointRegistration]
+ -[HAP2AccessoryServerTransportCoAP _sendHelloIfReady]
+ -[HAP2AccessoryServerTransportCoAP _sendMultiTransportRequest:path:]
+ -[HAP2AccessoryServerTransportCoAP _sendRegistrationTLVWithAddressBytes:port:]
+ -[HAP2AccessoryServerTransportCoAP _sendWiFiEndpointRegistration]
+ -[HAP2AccessoryServerTransportCoAP _setIpAddress:]
+ -[HAP2AccessoryServerTransportCoAP _shouldRegisterEndpoint]
+ -[HAP2AccessoryServerTransportCoAP _startResolveTimeoutTimer]
+ -[HAP2AccessoryServerTransportCoAP _startResolverIfNeeded]
+ -[HAP2AccessoryServerTransportCoAP _takeNextPrimaryIPToTry]
+ -[HAP2AccessoryServerTransportCoAP _takeNextSecondaryIPToTry]
+ -[HAP2AccessoryServerTransportCoAP _tearDownInitialCacheGracePeriodTimer]
+ -[HAP2AccessoryServerTransportCoAP _unsecuredClientWithTransportType:]
+ -[HAP2AccessoryServerTransportCoAP acceptedLinkProbeRetryInterval]
+ -[HAP2AccessoryServerTransportCoAP addressResolverFactory]
+ -[HAP2AccessoryServerTransportCoAP advanceEndpointAfterPairVerifyFailureWithCompletion:]
+ -[HAP2AccessoryServerTransportCoAP applyResolverAddresses:completion:]
+ -[HAP2AccessoryServerTransportCoAP checkConnectedIPAddressStaleOnTransport:completion:]
+ -[HAP2AccessoryServerTransportCoAP clientDidReceivePing:]
+ -[HAP2AccessoryServerTransportCoAP closeClientOnTransport:completion:]
+ -[HAP2AccessoryServerTransportCoAP dataStreamPeerAddressWithCompletion:]
+ -[HAP2AccessoryServerTransportCoAP didRegisterTransportEndpoints:]
+ -[HAP2AccessoryServerTransportCoAP hasArmedCacheOnlyLatch]
+ -[HAP2AccessoryServerTransportCoAP hasRegisteredEndpoint]
+ -[HAP2AccessoryServerTransportCoAP initialACKTimeout]
+ -[HAP2AccessoryServerTransportCoAP initialCacheGracePeriodTimer]
+ -[HAP2AccessoryServerTransportCoAP initialConnectionAttemptStartedAt]
+ -[HAP2AccessoryServerTransportCoAP lastCompletedMessageID]
+ -[HAP2AccessoryServerTransportCoAP lastMessageID]
+ -[HAP2AccessoryServerTransportCoAP logIPAddresses]
+ -[HAP2AccessoryServerTransportCoAP maxTransmitAttempts]
+ -[HAP2AccessoryServerTransportCoAP primaryEffectiveListIsCacheOnly]
+ -[HAP2AccessoryServerTransportCoAP primaryIPsTriedThisSession]
+ -[HAP2AccessoryServerTransportCoAP primaryOpenInFlight]
+ -[HAP2AccessoryServerTransportCoAP readLocalEndpointsWithHandler:]
+ -[HAP2AccessoryServerTransportCoAP resolveTimeoutTimer]
+ -[HAP2AccessoryServerTransportCoAP resolverRestartTimer]
+ -[HAP2AccessoryServerTransportCoAP secondaryAddressList]
+ -[HAP2AccessoryServerTransportCoAP secondaryCoAPClient]
+ -[HAP2AccessoryServerTransportCoAP secondaryIPsTriedThisSession]
+ -[HAP2AccessoryServerTransportCoAP securedClient]
+ -[HAP2AccessoryServerTransportCoAP sendProbeOnTransport:completion:]
+ -[HAP2AccessoryServerTransportCoAP setAcceptedLinkProbeRetryInterval:]
+ -[HAP2AccessoryServerTransportCoAP setAddressResolverFactory:]
+ -[HAP2AccessoryServerTransportCoAP setHasRegisteredEndpoint:]
+ -[HAP2AccessoryServerTransportCoAP setInFlightRacingLogEvent:]
+ -[HAP2AccessoryServerTransportCoAP setInitialCacheGracePeriodTimer:]
+ -[HAP2AccessoryServerTransportCoAP setInitialConnectionAttemptStartedAt:]
+ -[HAP2AccessoryServerTransportCoAP setLastCompletedMessageID:]
+ -[HAP2AccessoryServerTransportCoAP setLastMessageID:]
+ -[HAP2AccessoryServerTransportCoAP setNumOfAddresses:]
+ -[HAP2AccessoryServerTransportCoAP setNumOfAddressesTried:]
+ -[HAP2AccessoryServerTransportCoAP setPrimaryEffectiveListIsCacheOnly:]
+ -[HAP2AccessoryServerTransportCoAP setPrimaryOpenInFlight:]
+ -[HAP2AccessoryServerTransportCoAP setResolveTimeoutTimer:]
+ -[HAP2AccessoryServerTransportCoAP setResolverRestartTimer:]
+ -[HAP2AccessoryServerTransportCoAP setSecondaryCoAPClient:]
+ -[HAP2AccessoryServerTransportCoAP setSecuredClient:]
+ -[HAP2AccessoryServerTransportCoAP setTryingInitialCacheOnly:]
+ -[HAP2AccessoryServerTransportCoAP signalPairVerifyFailureToDelegateWithError:]
+ -[HAP2AccessoryServerTransportCoAP signalPairVerifySuccessToDelegate]
+ -[HAP2AccessoryServerTransportCoAP tryingInitialCacheOnly]
+ -[HAP2BrowserResolverRegistry .cxx_destruct]
+ -[HAP2BrowserResolverRegistry _performAuditPassOnQueueWithActiveDeviceIDs:]
+ -[HAP2BrowserResolverRegistry browser]
+ -[HAP2BrowserResolverRegistry createResolverWithDeviceID:serviceName:]
+ -[HAP2BrowserResolverRegistry initWithName:browser:]
+ -[HAP2BrowserResolverRegistry managerQueue]
+ -[HAP2BrowserResolverRegistry name]
+ -[HAP2BrowserResolverRegistry performAuditPassWithActiveDeviceIDs:]
+ -[HAP2BrowserResolverRegistry pipelineFactory]
+ -[HAP2BrowserResolverRegistry propertyLock]
+ -[HAP2BrowserResolverRegistry removeResolverForDeviceID:]
+ -[HAP2BrowserResolverRegistry resolverForDeviceID:]
+ -[HAP2BrowserResolverRegistry resolversByDeviceID]
+ -[HAP2BrowserResolverRegistry setPipelineFactory:]
+ -[HAP2BrowserResolverRegistry updateCachedAddressesForDeviceID:cachedPrimary:cachedSecondary:]
+ -[HAP2BrowserResolverRegistry(Test) _allDeviceIDs]
+ -[HAP2BrowserResolverRegistry(Test) _managerQueue]
+ -[HAP2BrowserResolverRegistry(Test) _pipelineFactory]
+ -[HAP2BrowserResolverRegistry(Test) _privateResolverForDeviceID:]
+ -[HAP2BrowserResolverRegistry(Test) set_pipelineFactory:]
+ -[HAP2CoAPClient _didDisconnectWithError:]
+ -[HAP2CoAPClient _exchangeLocalCloseQoS:]
+ -[HAP2CoAPClient _fireProbeCompletionWithResponse:error:]
+ -[HAP2CoAPClient address]
+ -[HAP2CoAPClient didReceivePingInSession:messageID:]
+ -[HAP2CoAPClient getLocalEndpointWithCompletion:]
+ -[HAP2CoAPClient getLocalIPv4EndpointWithCompletion:]
+ -[HAP2CoAPClient getLocalIPv6EndpointWithCompletion:]
+ -[HAP2CoAPClient getRTTStatisticsWithCompletion:]
+ -[HAP2CoAPClient sendProbeWithCompletion:]
+ -[HAP2CoAPClient sendRequestWithMethod:path:payload:messageID:dscpPriority:completion:]
+ -[HAP2DefaultAccessoryAddressResolverPipelineFactory createResolverWithServiceName:serviceType:serviceDomain:queue:updateHandler:errorHandler:]
+ -[HAP2SerializedOperationQueue _highestUnfinishedQoSClass]
+ -[HAP2SerializedOperationQueue _releaseUnfinishedQoSLevel:]
+ -[HAP2SerializedOperationQueue _stampDiagnosticsOnOperation:enqueueTime:]
+ -[HAP2SerializedOperationQueue _trackUnfinishedOperation:qosClass:]
+ -[HAP2SerializedOperationQueue addConcurrentBlockWithQoS:block:]
+ -[HAP2SerializedOperationQueue highestUnfinishedQoSClass]
+ -[HAP2SerializedOperationQueue performBlockAtHighestUnfinishedQoS:]
+ -[HAP2SessionKeepAliveConfigurationEntry initWithTransportType:minimumInterval:maximumInterval:]
+ -[HAP2SessionKeepAliveConfigurationEntry maximumInterval]
+ -[HAP2SessionKeepAliveConfigurationEntry minimumInterval]
+ -[HAP2SessionKeepAliveConfigurationEntry transportType]
+ -[HAP2SessionKeepAliveListener .cxx_destruct]
+ -[HAP2SessionKeepAliveListener _copyDelegates]
+ -[HAP2SessionKeepAliveListener _handleTimerFireForTransport:]
+ -[HAP2SessionKeepAliveListener addDelegate:]
+ -[HAP2SessionKeepAliveListener dateProvider]
+ -[HAP2SessionKeepAliveListener dealloc]
+ -[HAP2SessionKeepAliveListener delegates]
+ -[HAP2SessionKeepAliveListener didReceiveHeartbeatOnTransport:]
+ -[HAP2SessionKeepAliveListener hasMissedHeartbeatForTransport:]
+ -[HAP2SessionKeepAliveListener initWithConfigurationEntries:workQueue:]
+ -[HAP2SessionKeepAliveListener initWithConfigurationEntries:workQueue:timerProvider:dateProvider:]
+ -[HAP2SessionKeepAliveListener isRunning]
+ -[HAP2SessionKeepAliveListener isTrackingTransport:]
+ -[HAP2SessionKeepAliveListener logIdentifier]
+ -[HAP2SessionKeepAliveListener missCheckTimer]
+ -[HAP2SessionKeepAliveListener removeDelegate:]
+ -[HAP2SessionKeepAliveListener resetHeartbeatTimestamps]
+ -[HAP2SessionKeepAliveListener setDateProvider:]
+ -[HAP2SessionKeepAliveListener setDelegates:]
+ -[HAP2SessionKeepAliveListener setIsRunning:]
+ -[HAP2SessionKeepAliveListener setMissCheckTimer:]
+ -[HAP2SessionKeepAliveListener setTimerProvider:]
+ -[HAP2SessionKeepAliveListener setTransportStates:]
+ -[HAP2SessionKeepAliveListener setWorkQueue:]
+ -[HAP2SessionKeepAliveListener start]
+ -[HAP2SessionKeepAliveListener stop]
+ -[HAP2SessionKeepAliveListener timeSinceLastHeartbeatForTransport:]
+ -[HAP2SessionKeepAliveListener timerDidFire:]
+ -[HAP2SessionKeepAliveListener timerProvider]
+ -[HAP2SessionKeepAliveListener trackedTransportTypes]
+ -[HAP2SessionKeepAliveListener transportStates]
+ -[HAP2SessionKeepAliveListener workQueue]
+ -[HAP2SessionKeepAliveTransportState .cxx_destruct]
+ -[HAP2SessionKeepAliveTransportState hasMissedHeartbeat]
+ -[HAP2SessionKeepAliveTransportState initWithTransportType:maximumInterval:]
+ -[HAP2SessionKeepAliveTransportState lastHeartbeatTime]
+ -[HAP2SessionKeepAliveTransportState maximumInterval]
+ -[HAP2SessionKeepAliveTransportState setHasMissedHeartbeat:]
+ -[HAP2SessionKeepAliveTransportState setLastHeartbeatTime:]
+ -[HAP2SessionKeepAliveTransportState transportType]
+ -[HAPAVCStreamingControlCommandWrapper copyWithZone:]
+ -[HAPAVCStreamingControlCommandWrapper description]
+ -[HAPAVCStreamingControlCommandWrapper initWithValue:]
+ -[HAPAVCStreamingControlCommandWrapper init]
+ -[HAPAVCStreamingControlCommandWrapper isEqual:]
+ -[HAPAVCStreamingControlCommandWrapper parseFromData:error:]
+ -[HAPAVCStreamingControlCommandWrapper serializeWithError:]
+ -[HAPAVCStreamingControlCommandWrapper setValue:]
+ -[HAPAVCStreamingControlCommandWrapper value]
+ -[HAPAVCStreamingControlRequest .cxx_destruct]
+ -[HAPAVCStreamingControlRequest command]
+ -[HAPAVCStreamingControlRequest copyWithZone:]
+ -[HAPAVCStreamingControlRequest description]
+ -[HAPAVCStreamingControlRequest initWithSessionIdentifier:command:]
+ -[HAPAVCStreamingControlRequest init]
+ -[HAPAVCStreamingControlRequest isEqual:]
+ -[HAPAVCStreamingControlRequest parseFromData:error:]
+ -[HAPAVCStreamingControlRequest serializeWithError:]
+ -[HAPAVCStreamingControlRequest sessionIdentifier]
+ -[HAPAVCStreamingControlRequest setCommand:]
+ -[HAPAVCStreamingControlRequest setSessionIdentifier:]
+ -[HAPAVCStreamingControlResponse .cxx_destruct]
+ -[HAPAVCStreamingControlResponse copyWithZone:]
+ -[HAPAVCStreamingControlResponse description]
+ -[HAPAVCStreamingControlResponse initWithSessionIdentifier:status:]
+ -[HAPAVCStreamingControlResponse init]
+ -[HAPAVCStreamingControlResponse isEqual:]
+ -[HAPAVCStreamingControlResponse parseFromData:error:]
+ -[HAPAVCStreamingControlResponse serializeWithError:]
+ -[HAPAVCStreamingControlResponse sessionIdentifier]
+ -[HAPAVCStreamingControlResponse setSessionIdentifier:]
+ -[HAPAVCStreamingControlResponse setStatus:]
+ -[HAPAVCStreamingControlResponse status]
+ -[HAPAVCStreamingControlStatusWrapper copyWithZone:]
+ -[HAPAVCStreamingControlStatusWrapper description]
+ -[HAPAVCStreamingControlStatusWrapper initWithValue:]
+ -[HAPAVCStreamingControlStatusWrapper init]
+ -[HAPAVCStreamingControlStatusWrapper isEqual:]
+ -[HAPAVCStreamingControlStatusWrapper parseFromData:error:]
+ -[HAPAVCStreamingControlStatusWrapper serializeWithError:]
+ -[HAPAVCStreamingControlStatusWrapper setValue:]
+ -[HAPAVCStreamingControlStatusWrapper value]
+ -[HAPAVCViewerRegistrationOperationWrapper copyWithZone:]
+ -[HAPAVCViewerRegistrationOperationWrapper description]
+ -[HAPAVCViewerRegistrationOperationWrapper initWithValue:]
+ -[HAPAVCViewerRegistrationOperationWrapper init]
+ -[HAPAVCViewerRegistrationOperationWrapper isEqual:]
+ -[HAPAVCViewerRegistrationOperationWrapper parseFromData:error:]
+ -[HAPAVCViewerRegistrationOperationWrapper serializeWithError:]
+ -[HAPAVCViewerRegistrationOperationWrapper setValue:]
+ -[HAPAVCViewerRegistrationOperationWrapper value]
+ -[HAPAVCViewerRegistrationRequest initWithSessionIdentifier:viewerParticipantID:viewerNegotiationBlob:operation:]
+ -[HAPAVCViewerRegistrationRequest operation]
+ -[HAPAVCViewerRegistrationRequest setOperation:]
+ -[HAPAccessoryInfo hasAssignedProductPlan]
+ -[HAPAccessoryPairingRequest bestEffortNetworkCredentials]
+ -[HAPAccessoryPairingRequest init]
+ -[HAPAccessoryPairingRequest requiredNetworkCredentials]
+ -[HAPAccessoryPairingRequest setBestEffortNetworkCredentials:]
+ -[HAPAccessoryPairingRequest setRequiredNetworkCredentials:]
+ -[HAPAccessoryPairingRequest setShouldAllowECDSAKeyPairSetup:]
+ -[HAPAccessoryPairingRequest shouldAllowECDSAKeyPairSetup]
+ -[HAPAccessoryServer configureKeepAliveListener:]
+ -[HAPAccessoryServer didRegisterTransportEndpoints:]
+ -[HAPAccessoryServer disconnectWithCompletion:]
+ -[HAPAccessoryServer hasThreadAdvertisement]
+ -[HAPAccessoryServer hasWiFiAdvertisement]
+ -[HAPAccessoryServer lastPairSetupWasSpake2]
+ -[HAPAccessoryServer pairSetupLastError]
+ -[HAPAccessoryServer pairSetupWorkDurationMS]
+ -[HAPAccessoryServer readLocalEndpointsWithCompletion:]
+ -[HAPAccessoryServer setHasThreadAdvertisement:]
+ -[HAPAccessoryServer setHasWiFiAdvertisement:]
+ -[HAPAccessoryServer setLastPairSetupWasSpake2:]
+ -[HAPAccessoryServer setPairSetupLastError:]
+ -[HAPAccessoryServer setPairSetupWorkDurationMS:]
+ -[HAPAccessoryServer workQueueFactory]
+ -[HAPAccessoryServerBrowser hasWiFiAdvertisementForHAP2AccessoryServerIdentifier:]
+ -[HAPAccessoryServerBrowser isThreadAccessoryDiscoveredWithAccessoryServerIdentifier:]
+ -[HAPAccessoryServerBrowser pairSetupSession:pairSetupType:features:pairVerifyTLK:pairingRequest:error:]
+ -[HAPAccessoryServerBrowserHAP2Adapter hasWiFiAdvertisementForHAP2AccessoryServerIdentifier:]
+ -[HAPAccessoryServerBrowserHAP2Adapter isThreadAccessoryDiscoveredWithAccessoryServerIdentifier:]
+ -[HAPAccessoryServerBrowserHAP2Adapter setIPCache:]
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
+ -[HAPAccessoryServerHAP2Adapter configureKeepAliveListener:]
+ -[HAPAccessoryServerHAP2Adapter dataStreamPeerAddressWithCompletion:]
+ -[HAPAccessoryServerHAP2Adapter deriveEncryptionForDataStreamWithKeySalt:completionHandler:]
+ -[HAPAccessoryServerHAP2Adapter didRegisterTransportEndpoints:]
+ -[HAPAccessoryServerHAP2Adapter disconnectWithCompletion:]
+ -[HAPAccessoryServerHAP2Adapter hasThreadAdvertisement]
+ -[HAPAccessoryServerHAP2Adapter hasWiFiAdvertisement]
+ -[HAPAccessoryServerHAP2Adapter readLocalEndpointsWithCompletion:]
+ -[HAPAccessoryServerIP disconnectWithCompletion:]
+ -[HAPAccessoryServerIP hasWiFiAdvertisement]
+ -[HAPAccessoryServerIP selfAddress]
+ -[HAPAccessoryServerNFC _alreadyPairedErrorForPeer:marker:]
+ -[HAPAccessoryServerNFC _armReaderReleaseGraceTimer]
+ -[HAPAccessoryServerNFC _cancelReaderReleaseGrace]
+ -[HAPAccessoryServerNFC _ecdsaKeyPairSetupRefusalError]
+ -[HAPAccessoryServerNFC _failPairingWithAIDSelectionError:]
+ -[HAPAccessoryServerNFC _finishPairingWithPeerIdentifier:pairingKey:controllerIdentity:]
+ -[HAPAccessoryServerNFC _finishTokenAuthOnWorkQueueAsOf:completed:error:]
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
+ -[HAPAccessoryServerNFC finishTokenAuthAsOf:completed:error:]
+ -[HAPAccessoryServerNFC holdsTagThroughM6]
+ -[HAPAccessoryServerNFC isDenylisted]
+ -[HAPAccessoryServerNFC isTagSessionOver]
+ -[HAPAccessoryServerNFC nfcM4RecvTime]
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
+ -[HAPAccessoryServerNFC setDenylisted:]
+ -[HAPAccessoryServerNFC setHoldsTagThroughM6:]
+ -[HAPAccessoryServerNFC setNfcM4RecvTime:]
+ -[HAPAccessoryServerNFC setNfcM5SendTime:]
+ -[HAPAccessoryServerNFC setNfcReachedM6:]
+ -[HAPAccessoryServerNFC setPrefetchedMFiTokenFromM4:]
+ -[HAPAccessoryServerNFC setProxPairingMetricDelegate:]
+ -[HAPAccessoryServerNFC setProxPairingMetricDelegateQueue:]
+ -[HAPAccessoryServerNFC setReaderReleaseGraceElapsed:]
+ -[HAPAccessoryServerNFC setReaderReleaseGracePeriod:]
+ -[HAPAccessoryServerNFC setReleasedReaderAtM4:]
+ -[HAPAccessoryServerNFC setTagContents:]
+ -[HAPAccessoryServerNFC setTokenAuthEndTime:]
+ -[HAPAccessoryServerNFC setTokenAuthStartTime:]
+ -[HAPAccessoryServerNFC tagContents]
+ -[HAPAccessoryServerNFC tokenAuthEndTime]
+ -[HAPAccessoryServerNFC tokenAuthStartTime]
+ -[HAPBluetoothMetrics .cxx_destruct]
+ -[HAPBluetoothMetrics bluetoothVersion]
+ -[HAPBluetoothMetrics connectionCount]
+ -[HAPBluetoothMetrics connectionErrorCount]
+ -[HAPBluetoothMetrics connectionStatus]
+ -[HAPBluetoothMetrics copyWithZone:]
+ -[HAPBluetoothMetrics description]
+ -[HAPBluetoothMetrics disconnectionCount]
+ -[HAPBluetoothMetrics disconnectionErrorCount]
+ -[HAPBluetoothMetrics hwExceptionCount]
+ -[HAPBluetoothMetrics initWithBluetoothVersion:rssi:txPowerLevel:packetRxCount:packetTxCount:packetRxErrorCount:packetTxErrorCount:overrunCount:connectionStatus:connectionCount:connectionErrorCount:disconnectionCount:disconnectionErrorCount:hwExceptionCount:]
+ -[HAPBluetoothMetrics init]
+ -[HAPBluetoothMetrics isEqual:]
+ -[HAPBluetoothMetrics overrunCount]
+ -[HAPBluetoothMetrics packetRxCount]
+ -[HAPBluetoothMetrics packetRxErrorCount]
+ -[HAPBluetoothMetrics packetTxCount]
+ -[HAPBluetoothMetrics packetTxErrorCount]
+ -[HAPBluetoothMetrics parseFromData:error:]
+ -[HAPBluetoothMetrics rssi]
+ -[HAPBluetoothMetrics serializeWithError:]
+ -[HAPBluetoothMetrics setBluetoothVersion:]
+ -[HAPBluetoothMetrics setConnectionCount:]
+ -[HAPBluetoothMetrics setConnectionErrorCount:]
+ -[HAPBluetoothMetrics setConnectionStatus:]
+ -[HAPBluetoothMetrics setDisconnectionCount:]
+ -[HAPBluetoothMetrics setDisconnectionErrorCount:]
+ -[HAPBluetoothMetrics setHwExceptionCount:]
+ -[HAPBluetoothMetrics setOverrunCount:]
+ -[HAPBluetoothMetrics setPacketRxCount:]
+ -[HAPBluetoothMetrics setPacketRxErrorCount:]
+ -[HAPBluetoothMetrics setPacketTxCount:]
+ -[HAPBluetoothMetrics setPacketTxErrorCount:]
+ -[HAPBluetoothMetrics setRssi:]
+ -[HAPBluetoothMetrics setTxPowerLevel:]
+ -[HAPBluetoothMetrics txPowerLevel]
+ -[HAPBootReasonsMetrics .cxx_destruct]
+ -[HAPBootReasonsMetrics brownOutResetBootCount]
+ -[HAPBootReasonsMetrics connectivityMonitorBootCount]
+ -[HAPBootReasonsMetrics copyWithZone:]
+ -[HAPBootReasonsMetrics description]
+ -[HAPBootReasonsMetrics hardwareFaultBootCount]
+ -[HAPBootReasonsMetrics hardwareWatchdogResetBootCount]
+ -[HAPBootReasonsMetrics heapOverflowBootCount]
+ -[HAPBootReasonsMetrics initWithUnspecifiedBootCount:powerOnBootCount:brownOutResetBootCount:softwareWatchdogResetBootCount:hardwareWatchdogResetBootCount:softwareUpdateCompletedBootCount:softwareResetBootCount:softwareExceptionBootCount:hardwareFaultBootCount:stackOverflowBootCount:heapOverflowBootCount:temperatureLimitBootCount:connectivityMonitorBootCount:]
+ -[HAPBootReasonsMetrics init]
+ -[HAPBootReasonsMetrics isEqual:]
+ -[HAPBootReasonsMetrics parseFromData:error:]
+ -[HAPBootReasonsMetrics powerOnBootCount]
+ -[HAPBootReasonsMetrics serializeWithError:]
+ -[HAPBootReasonsMetrics setBrownOutResetBootCount:]
+ -[HAPBootReasonsMetrics setConnectivityMonitorBootCount:]
+ -[HAPBootReasonsMetrics setHardwareFaultBootCount:]
+ -[HAPBootReasonsMetrics setHardwareWatchdogResetBootCount:]
+ -[HAPBootReasonsMetrics setHeapOverflowBootCount:]
+ -[HAPBootReasonsMetrics setPowerOnBootCount:]
+ -[HAPBootReasonsMetrics setSoftwareExceptionBootCount:]
+ -[HAPBootReasonsMetrics setSoftwareResetBootCount:]
+ -[HAPBootReasonsMetrics setSoftwareUpdateCompletedBootCount:]
+ -[HAPBootReasonsMetrics setSoftwareWatchdogResetBootCount:]
+ -[HAPBootReasonsMetrics setStackOverflowBootCount:]
+ -[HAPBootReasonsMetrics setTemperatureLimitBootCount:]
+ -[HAPBootReasonsMetrics setUnspecifiedBootCount:]
+ -[HAPBootReasonsMetrics softwareExceptionBootCount]
+ -[HAPBootReasonsMetrics softwareResetBootCount]
+ -[HAPBootReasonsMetrics softwareUpdateCompletedBootCount]
+ -[HAPBootReasonsMetrics softwareWatchdogResetBootCount]
+ -[HAPBootReasonsMetrics stackOverflowBootCount]
+ -[HAPBootReasonsMetrics temperatureLimitBootCount]
+ -[HAPBootReasonsMetrics unspecifiedBootCount]
+ -[HAPCHMMetrics .cxx_destruct]
+ -[HAPCHMMetrics chmAccessoryRebootCompleted]
+ -[HAPCHMMetrics chmAccessoryRebootDurationToRecovery]
+ -[HAPCHMMetrics copyWithZone:]
+ -[HAPCHMMetrics description]
+ -[HAPCHMMetrics hapSessionLossCount]
+ -[HAPCHMMetrics initWithWifiTransportLossCount:wifiRecoveryAttemptCount:wifiRestartCount:wifiFirstRestartRecoveryTime:wifiFirstRestartCompleted:wifiFirstRestartConnectivityState:threadTransportLossCount:threadRecoveryAttemptCount:threadRestartCount:threadFirstRestartRecoveryTime:threadFirstRestartCompleted:threadFirstRestartConnectivityState:hapSessionLossCount:chmAccessoryRebootDurationToRecovery:chmAccessoryRebootCompleted:]
+ -[HAPCHMMetrics init]
+ -[HAPCHMMetrics isEqual:]
+ -[HAPCHMMetrics parseFromData:error:]
+ -[HAPCHMMetrics serializeWithError:]
+ -[HAPCHMMetrics setChmAccessoryRebootCompleted:]
+ -[HAPCHMMetrics setChmAccessoryRebootDurationToRecovery:]
+ -[HAPCHMMetrics setHapSessionLossCount:]
+ -[HAPCHMMetrics setThreadFirstRestartCompleted:]
+ -[HAPCHMMetrics setThreadFirstRestartConnectivityState:]
+ -[HAPCHMMetrics setThreadFirstRestartRecoveryTime:]
+ -[HAPCHMMetrics setThreadRecoveryAttemptCount:]
+ -[HAPCHMMetrics setThreadRestartCount:]
+ -[HAPCHMMetrics setThreadTransportLossCount:]
+ -[HAPCHMMetrics setWifiFirstRestartCompleted:]
+ -[HAPCHMMetrics setWifiFirstRestartConnectivityState:]
+ -[HAPCHMMetrics setWifiFirstRestartRecoveryTime:]
+ -[HAPCHMMetrics setWifiRecoveryAttemptCount:]
+ -[HAPCHMMetrics setWifiRestartCount:]
+ -[HAPCHMMetrics setWifiTransportLossCount:]
+ -[HAPCHMMetrics threadFirstRestartCompleted]
+ -[HAPCHMMetrics threadFirstRestartConnectivityState]
+ -[HAPCHMMetrics threadFirstRestartRecoveryTime]
+ -[HAPCHMMetrics threadRecoveryAttemptCount]
+ -[HAPCHMMetrics threadRestartCount]
+ -[HAPCHMMetrics threadTransportLossCount]
+ -[HAPCHMMetrics wifiFirstRestartCompleted]
+ -[HAPCHMMetrics wifiFirstRestartConnectivityState]
+ -[HAPCHMMetrics wifiFirstRestartRecoveryTime]
+ -[HAPCHMMetrics wifiRecoveryAttemptCount]
+ -[HAPCHMMetrics wifiRestartCount]
+ -[HAPCHMMetrics wifiTransportLossCount]
+ -[HAPCameraBufferActivityCommandRequest initWithStart:duration:activity:reason:]
+ -[HAPCameraBufferActivityCommandRequest reason]
+ -[HAPCameraBufferActivityCommandRequest setReason:]
+ -[HAPCameraVideoStreamCapabilities initWithIdentifier:quality:width:height:framesPerSecond:averageBitrate:peakBitrate:keyFrameInterval:videoCodec:]
+ -[HAPCameraVideoStreamCapabilities keyFrameInterval]
+ -[HAPCameraVideoStreamCapabilities setKeyFrameInterval:]
+ -[HAPCameraVideoStreamCapabilities setVideoCodec:]
+ -[HAPCameraVideoStreamCapabilities videoCodec]
+ -[HAPCharacteristicResponseTuple coapMessageID]
+ -[HAPCharacteristicResponseTuple setCoapMessageID:]
+ -[HAPCharacteristicResponseTuple setValueIsNull:]
+ -[HAPCharacteristicResponseTuple valueIsNull]
+ -[HAPConnectionHealthMonitor .cxx_destruct]
+ -[HAPConnectionHealthMonitor copyWithZone:]
+ -[HAPConnectionHealthMonitor description]
+ -[HAPConnectionHealthMonitor deviceRebootDelay]
+ -[HAPConnectionHealthMonitor deviceRebootEnable]
+ -[HAPConnectionHealthMonitor initWithDeviceRebootEnable:threadRecoveryConfiguration:wiFiRecoveryConfiguration:recoveryStaggerDelay:deviceRebootDelay:threadPingTestCount:threadPingTestInterval:threadRestartMinInterval:wiFiPingTestCount:wiFiPingTestInterval:wiFiRestartMinInterval:]
+ -[HAPConnectionHealthMonitor init]
+ -[HAPConnectionHealthMonitor isEqual:]
+ -[HAPConnectionHealthMonitor parseFromData:error:]
+ -[HAPConnectionHealthMonitor recoveryStaggerDelay]
+ -[HAPConnectionHealthMonitor serializeWithError:]
+ -[HAPConnectionHealthMonitor setDeviceRebootDelay:]
+ -[HAPConnectionHealthMonitor setDeviceRebootEnable:]
+ -[HAPConnectionHealthMonitor setRecoveryStaggerDelay:]
+ -[HAPConnectionHealthMonitor setThreadPingTestCount:]
+ -[HAPConnectionHealthMonitor setThreadPingTestInterval:]
+ -[HAPConnectionHealthMonitor setThreadRecoveryConfiguration:]
+ -[HAPConnectionHealthMonitor setThreadRestartMinInterval:]
+ -[HAPConnectionHealthMonitor setWiFiPingTestCount:]
+ -[HAPConnectionHealthMonitor setWiFiPingTestInterval:]
+ -[HAPConnectionHealthMonitor setWiFiRecoveryConfiguration:]
+ -[HAPConnectionHealthMonitor setWiFiRestartMinInterval:]
+ -[HAPConnectionHealthMonitor threadPingTestCount]
+ -[HAPConnectionHealthMonitor threadPingTestInterval]
+ -[HAPConnectionHealthMonitor threadRecoveryConfiguration]
+ -[HAPConnectionHealthMonitor threadRestartMinInterval]
+ -[HAPConnectionHealthMonitor wiFiPingTestCount]
+ -[HAPConnectionHealthMonitor wiFiPingTestInterval]
+ -[HAPConnectionHealthMonitor wiFiRecoveryConfiguration]
+ -[HAPConnectionHealthMonitor wiFiRestartMinInterval]
+ -[HAPContributingSensor .cxx_destruct]
+ -[HAPContributingSensor copyWithZone:]
+ -[HAPContributingSensor description]
+ -[HAPContributingSensor initWithSensorUUID:]
+ -[HAPContributingSensor init]
+ -[HAPContributingSensor isEqual:]
+ -[HAPContributingSensor parseFromData:error:]
+ -[HAPContributingSensor sensorUUID]
+ -[HAPContributingSensor serializeWithError:]
+ -[HAPContributingSensor setSensorUUID:]
+ -[HAPCoreUtilsHTTPClient getSelfAddress:maxLength:outLength:]
+ -[HAPDefaultWorkQueueFactory newQueueWithLabel:attributes:]
+ -[HAPDefaultWorkQueueFactory newQueueWithLabel:attributes:target:]
+ -[HAPErrorCountersMetrics .cxx_destruct]
+ -[HAPErrorCountersMetrics copyWithZone:]
+ -[HAPErrorCountersMetrics description]
+ -[HAPErrorCountersMetrics entries]
+ -[HAPErrorCountersMetrics initWithEntries:]
+ -[HAPErrorCountersMetrics init]
+ -[HAPErrorCountersMetrics isEqual:]
+ -[HAPErrorCountersMetrics parseFromData:error:]
+ -[HAPErrorCountersMetrics serializeWithError:]
+ -[HAPErrorCountersMetrics setEntries:]
+ -[HAPErrorCountersMetricsEntry .cxx_destruct]
+ -[HAPErrorCountersMetricsEntry copyWithZone:]
+ -[HAPErrorCountersMetricsEntry count]
+ -[HAPErrorCountersMetricsEntry description]
+ -[HAPErrorCountersMetricsEntry errorID]
+ -[HAPErrorCountersMetricsEntry initWithErrorID:count:]
+ -[HAPErrorCountersMetricsEntry init]
+ -[HAPErrorCountersMetricsEntry isEqual:]
+ -[HAPErrorCountersMetricsEntry parseFromData:error:]
+ -[HAPErrorCountersMetricsEntry serializeWithError:]
+ -[HAPErrorCountersMetricsEntry setCount:]
+ -[HAPErrorCountersMetricsEntry setErrorID:]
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
+ -[HAPHKSV3UploadLatencyMetrics .cxx_destruct]
+ -[HAPHKSV3UploadLatencyMetrics abandonedRequestCount]
+ -[HAPHKSV3UploadLatencyMetrics audioOnlyFailureCount]
+ -[HAPHKSV3UploadLatencyMetrics authenticationErrorCount]
+ -[HAPHKSV3UploadLatencyMetrics copyWithZone:]
+ -[HAPHKSV3UploadLatencyMetrics description]
+ -[HAPHKSV3UploadLatencyMetrics fragmentFailureCount]
+ -[HAPHKSV3UploadLatencyMetrics fragmentRetriedCount]
+ -[HAPHKSV3UploadLatencyMetrics fragmentSuccessCount]
+ -[HAPHKSV3UploadLatencyMetrics initWithFragmentSuccessCount:fragmentFailureCount:fragmentRetriedCount:networkErrorCount:authenticationErrorCount:serverReturnedErrorCount:localErrorCount:playlistFailureCount:latencyCount250ms:latencyCount500ms:latencyCount1000ms:latencyCount2000ms:latencyCount3750ms:latencyCountOver3750ms:sessionSuccessCount:partialSuccessCount:sessionFailureCount:uploadWithoutResidentResponseCount:audioOnlyFailureCount:abandonedRequestCount:]
+ -[HAPHKSV3UploadLatencyMetrics init]
+ -[HAPHKSV3UploadLatencyMetrics isEqual:]
+ -[HAPHKSV3UploadLatencyMetrics latencyCount1000ms]
+ -[HAPHKSV3UploadLatencyMetrics latencyCount2000ms]
+ -[HAPHKSV3UploadLatencyMetrics latencyCount250ms]
+ -[HAPHKSV3UploadLatencyMetrics latencyCount3750ms]
+ -[HAPHKSV3UploadLatencyMetrics latencyCount500ms]
+ -[HAPHKSV3UploadLatencyMetrics latencyCountOver3750ms]
+ -[HAPHKSV3UploadLatencyMetrics localErrorCount]
+ -[HAPHKSV3UploadLatencyMetrics networkErrorCount]
+ -[HAPHKSV3UploadLatencyMetrics parseFromData:error:]
+ -[HAPHKSV3UploadLatencyMetrics partialSuccessCount]
+ -[HAPHKSV3UploadLatencyMetrics playlistFailureCount]
+ -[HAPHKSV3UploadLatencyMetrics serializeWithError:]
+ -[HAPHKSV3UploadLatencyMetrics serverReturnedErrorCount]
+ -[HAPHKSV3UploadLatencyMetrics sessionFailureCount]
+ -[HAPHKSV3UploadLatencyMetrics sessionSuccessCount]
+ -[HAPHKSV3UploadLatencyMetrics setAbandonedRequestCount:]
+ -[HAPHKSV3UploadLatencyMetrics setAudioOnlyFailureCount:]
+ -[HAPHKSV3UploadLatencyMetrics setAuthenticationErrorCount:]
+ -[HAPHKSV3UploadLatencyMetrics setFragmentFailureCount:]
+ -[HAPHKSV3UploadLatencyMetrics setFragmentRetriedCount:]
+ -[HAPHKSV3UploadLatencyMetrics setFragmentSuccessCount:]
+ -[HAPHKSV3UploadLatencyMetrics setLatencyCount1000ms:]
+ -[HAPHKSV3UploadLatencyMetrics setLatencyCount2000ms:]
+ -[HAPHKSV3UploadLatencyMetrics setLatencyCount250ms:]
+ -[HAPHKSV3UploadLatencyMetrics setLatencyCount3750ms:]
+ -[HAPHKSV3UploadLatencyMetrics setLatencyCount500ms:]
+ -[HAPHKSV3UploadLatencyMetrics setLatencyCountOver3750ms:]
+ -[HAPHKSV3UploadLatencyMetrics setLocalErrorCount:]
+ -[HAPHKSV3UploadLatencyMetrics setNetworkErrorCount:]
+ -[HAPHKSV3UploadLatencyMetrics setPartialSuccessCount:]
+ -[HAPHKSV3UploadLatencyMetrics setPlaylistFailureCount:]
+ -[HAPHKSV3UploadLatencyMetrics setServerReturnedErrorCount:]
+ -[HAPHKSV3UploadLatencyMetrics setSessionFailureCount:]
+ -[HAPHKSV3UploadLatencyMetrics setSessionSuccessCount:]
+ -[HAPHKSV3UploadLatencyMetrics setUploadWithoutResidentResponseCount:]
+ -[HAPHKSV3UploadLatencyMetrics uploadWithoutResidentResponseCount]
+ -[HAPHTTPClient selfAddress]
+ -[HAPIPAddressVersionWrapper copyWithZone:]
+ -[HAPIPAddressVersionWrapper description]
+ -[HAPIPAddressVersionWrapper initWithValue:]
+ -[HAPIPAddressVersionWrapper init]
+ -[HAPIPAddressVersionWrapper isEqual:]
+ -[HAPIPAddressVersionWrapper parseFromData:error:]
+ -[HAPIPAddressVersionWrapper serializeWithError:]
+ -[HAPIPAddressVersionWrapper setValue:]
+ -[HAPIPAddressVersionWrapper value]
+ -[HAPKeyBag cachedAccessoryKeyType]
+ -[HAPKeyBag setCachedAccessoryKeyType:]
+ -[HAPMetricEventBluetoothVersionTypeWrapper copyWithZone:]
+ -[HAPMetricEventBluetoothVersionTypeWrapper description]
+ -[HAPMetricEventBluetoothVersionTypeWrapper initWithValue:]
+ -[HAPMetricEventBluetoothVersionTypeWrapper init]
+ -[HAPMetricEventBluetoothVersionTypeWrapper isEqual:]
+ -[HAPMetricEventBluetoothVersionTypeWrapper parseFromData:error:]
+ -[HAPMetricEventBluetoothVersionTypeWrapper serializeWithError:]
+ -[HAPMetricEventBluetoothVersionTypeWrapper setValue:]
+ -[HAPMetricEventBluetoothVersionTypeWrapper value]
+ -[HAPMetricEventPowerSourcesBitmaskWrapper copyWithZone:]
+ -[HAPMetricEventPowerSourcesBitmaskWrapper description]
+ -[HAPMetricEventPowerSourcesBitmaskWrapper initWithValue:]
+ -[HAPMetricEventPowerSourcesBitmaskWrapper init]
+ -[HAPMetricEventPowerSourcesBitmaskWrapper isEqual:]
+ -[HAPMetricEventPowerSourcesBitmaskWrapper parseFromData:error:]
+ -[HAPMetricEventPowerSourcesBitmaskWrapper serializeWithError:]
+ -[HAPMetricEventPowerSourcesBitmaskWrapper setValue:]
+ -[HAPMetricEventPowerSourcesBitmaskWrapper value]
+ -[HAPMetricEventPowerSourcesEnumWrapper copyWithZone:]
+ -[HAPMetricEventPowerSourcesEnumWrapper description]
+ -[HAPMetricEventPowerSourcesEnumWrapper initWithValue:]
+ -[HAPMetricEventPowerSourcesEnumWrapper init]
+ -[HAPMetricEventPowerSourcesEnumWrapper isEqual:]
+ -[HAPMetricEventPowerSourcesEnumWrapper parseFromData:error:]
+ -[HAPMetricEventPowerSourcesEnumWrapper serializeWithError:]
+ -[HAPMetricEventPowerSourcesEnumWrapper setValue:]
+ -[HAPMetricEventPowerSourcesEnumWrapper value]
+ -[HAPMetricEventThreadFirstRestartConnectivityStateWrapper copyWithZone:]
+ -[HAPMetricEventThreadFirstRestartConnectivityStateWrapper description]
+ -[HAPMetricEventThreadFirstRestartConnectivityStateWrapper initWithValue:]
+ -[HAPMetricEventThreadFirstRestartConnectivityStateWrapper init]
+ -[HAPMetricEventThreadFirstRestartConnectivityStateWrapper isEqual:]
+ -[HAPMetricEventThreadFirstRestartConnectivityStateWrapper parseFromData:error:]
+ -[HAPMetricEventThreadFirstRestartConnectivityStateWrapper serializeWithError:]
+ -[HAPMetricEventThreadFirstRestartConnectivityStateWrapper setValue:]
+ -[HAPMetricEventThreadFirstRestartConnectivityStateWrapper value]
+ -[HAPMetricEventWiFiFirstRestartConnectivityStateWrapper copyWithZone:]
+ -[HAPMetricEventWiFiFirstRestartConnectivityStateWrapper description]
+ -[HAPMetricEventWiFiFirstRestartConnectivityStateWrapper initWithValue:]
+ -[HAPMetricEventWiFiFirstRestartConnectivityStateWrapper init]
+ -[HAPMetricEventWiFiFirstRestartConnectivityStateWrapper isEqual:]
+ -[HAPMetricEventWiFiFirstRestartConnectivityStateWrapper parseFromData:error:]
+ -[HAPMetricEventWiFiFirstRestartConnectivityStateWrapper serializeWithError:]
+ -[HAPMetricEventWiFiFirstRestartConnectivityStateWrapper setValue:]
+ -[HAPMetricEventWiFiFirstRestartConnectivityStateWrapper value]
+ -[HAPMetricEventWiFiVersionTypeWrapper copyWithZone:]
+ -[HAPMetricEventWiFiVersionTypeWrapper description]
+ -[HAPMetricEventWiFiVersionTypeWrapper initWithValue:]
+ -[HAPMetricEventWiFiVersionTypeWrapper init]
+ -[HAPMetricEventWiFiVersionTypeWrapper isEqual:]
+ -[HAPMetricEventWiFiVersionTypeWrapper parseFromData:error:]
+ -[HAPMetricEventWiFiVersionTypeWrapper serializeWithError:]
+ -[HAPMetricEventWiFiVersionTypeWrapper setValue:]
+ -[HAPMetricEventWiFiVersionTypeWrapper value]
+ -[HAPNFCReaderSession isConnectedTagPresent]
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
+ -[HAPPowerMetrics .cxx_destruct]
+ -[HAPPowerMetrics batteryPercentage]
+ -[HAPPowerMetrics copyWithZone:]
+ -[HAPPowerMetrics currentPowerSource]
+ -[HAPPowerMetrics description]
+ -[HAPPowerMetrics durationOnBatteryPower]
+ -[HAPPowerMetrics durationRemainingOnBatteryPower]
+ -[HAPPowerMetrics initWithSupportedPowerSources:currentPowerSource:durationOnBatteryPower:durationRemainingOnBatteryPower:batteryPercentage:]
+ -[HAPPowerMetrics init]
+ -[HAPPowerMetrics isEqual:]
+ -[HAPPowerMetrics parseFromData:error:]
+ -[HAPPowerMetrics serializeWithError:]
+ -[HAPPowerMetrics setBatteryPercentage:]
+ -[HAPPowerMetrics setCurrentPowerSource:]
+ -[HAPPowerMetrics setDurationOnBatteryPower:]
+ -[HAPPowerMetrics setDurationRemainingOnBatteryPower:]
+ -[HAPPowerMetrics setSupportedPowerSources:]
+ -[HAPPowerMetrics supportedPowerSources]
+ -[HAPSaturationMetrics .cxx_destruct]
+ -[HAPSaturationMetrics averageCPUUtilization]
+ -[HAPSaturationMetrics averageSystemMemoryUtilization]
+ -[HAPSaturationMetrics copyWithZone:]
+ -[HAPSaturationMetrics description]
+ -[HAPSaturationMetrics heapHighwaterCount]
+ -[HAPSaturationMetrics heapOverflowCount]
+ -[HAPSaturationMetrics initWithStackHighwaterCount:lastStackHighwaterTaskName:heapHighwaterCount:lastHeapHighwaterTaskName:stackOverflowCount:lastStackOverflowTaskName:heapOverflowCount:lastHeapOverflowTaskName:averageSystemMemoryUtilization:peakSystemMemoryUtilization:systemMemoryPressureCount:processCriticalMemoryCount:lastProcessCriticalMemoryName:averageCPUUtilization:peakCPUUtilization:taskDeadlineMissCount:totalTasksScheduledCount:maxTaskReadyQueueSize:loadAverage:nonVolatileMemoryWriteCount:nonVolatileMemoryReadCount:nonVolatileMemoryWriteErrorCount:nonVolatileMemoryReadErrorCount:nonVolatileMemoryUtilization:]
+ -[HAPSaturationMetrics init]
+ -[HAPSaturationMetrics isEqual:]
+ -[HAPSaturationMetrics lastHeapHighwaterTaskName]
+ -[HAPSaturationMetrics lastHeapOverflowTaskName]
+ -[HAPSaturationMetrics lastProcessCriticalMemoryName]
+ -[HAPSaturationMetrics lastStackHighwaterTaskName]
+ -[HAPSaturationMetrics lastStackOverflowTaskName]
+ -[HAPSaturationMetrics loadAverage]
+ -[HAPSaturationMetrics maxTaskReadyQueueSize]
+ -[HAPSaturationMetrics nonVolatileMemoryReadCount]
+ -[HAPSaturationMetrics nonVolatileMemoryReadErrorCount]
+ -[HAPSaturationMetrics nonVolatileMemoryUtilization]
+ -[HAPSaturationMetrics nonVolatileMemoryWriteCount]
+ -[HAPSaturationMetrics nonVolatileMemoryWriteErrorCount]
+ -[HAPSaturationMetrics parseFromData:error:]
+ -[HAPSaturationMetrics peakCPUUtilization]
+ -[HAPSaturationMetrics peakSystemMemoryUtilization]
+ -[HAPSaturationMetrics processCriticalMemoryCount]
+ -[HAPSaturationMetrics serializeWithError:]
+ -[HAPSaturationMetrics setAverageCPUUtilization:]
+ -[HAPSaturationMetrics setAverageSystemMemoryUtilization:]
+ -[HAPSaturationMetrics setHeapHighwaterCount:]
+ -[HAPSaturationMetrics setHeapOverflowCount:]
+ -[HAPSaturationMetrics setLastHeapHighwaterTaskName:]
+ -[HAPSaturationMetrics setLastHeapOverflowTaskName:]
+ -[HAPSaturationMetrics setLastProcessCriticalMemoryName:]
+ -[HAPSaturationMetrics setLastStackHighwaterTaskName:]
+ -[HAPSaturationMetrics setLastStackOverflowTaskName:]
+ -[HAPSaturationMetrics setLoadAverage:]
+ -[HAPSaturationMetrics setMaxTaskReadyQueueSize:]
+ -[HAPSaturationMetrics setNonVolatileMemoryReadCount:]
+ -[HAPSaturationMetrics setNonVolatileMemoryReadErrorCount:]
+ -[HAPSaturationMetrics setNonVolatileMemoryUtilization:]
+ -[HAPSaturationMetrics setNonVolatileMemoryWriteCount:]
+ -[HAPSaturationMetrics setNonVolatileMemoryWriteErrorCount:]
+ -[HAPSaturationMetrics setPeakCPUUtilization:]
+ -[HAPSaturationMetrics setPeakSystemMemoryUtilization:]
+ -[HAPSaturationMetrics setProcessCriticalMemoryCount:]
+ -[HAPSaturationMetrics setStackHighwaterCount:]
+ -[HAPSaturationMetrics setStackOverflowCount:]
+ -[HAPSaturationMetrics setSystemMemoryPressureCount:]
+ -[HAPSaturationMetrics setTaskDeadlineMissCount:]
+ -[HAPSaturationMetrics setTotalTasksScheduledCount:]
+ -[HAPSaturationMetrics stackHighwaterCount]
+ -[HAPSaturationMetrics stackOverflowCount]
+ -[HAPSaturationMetrics systemMemoryPressureCount]
+ -[HAPSaturationMetrics taskDeadlineMissCount]
+ -[HAPSaturationMetrics totalTasksScheduledCount]
+ -[HAPSecuritySession deriveEncryptionForDataStreamWithKeySalt:completionHandler:]
+ -[HAPSecuritySession foreignPairVerifySession]
+ -[HAPSecuritySession setForeignPairVerifySession:]
+ -[HAPSensorList .cxx_destruct]
+ -[HAPSensorList contributingSensor]
+ -[HAPSensorList copyWithZone:]
+ -[HAPSensorList description]
+ -[HAPSensorList initWithContributingSensor:]
+ -[HAPSensorList init]
+ -[HAPSensorList isEqual:]
+ -[HAPSensorList parseFromData:error:]
+ -[HAPSensorList serializeWithError:]
+ -[HAPSensorList setContributingSensor:]
+ -[HAPSessionKeepAliveTransportTypeWrapper copyWithZone:]
+ -[HAPSessionKeepAliveTransportTypeWrapper description]
+ -[HAPSessionKeepAliveTransportTypeWrapper initWithValue:]
+ -[HAPSessionKeepAliveTransportTypeWrapper init]
+ -[HAPSessionKeepAliveTransportTypeWrapper isEqual:]
+ -[HAPSessionKeepAliveTransportTypeWrapper parseFromData:error:]
+ -[HAPSessionKeepAliveTransportTypeWrapper serializeWithError:]
+ -[HAPSessionKeepAliveTransportTypeWrapper setValue:]
+ -[HAPSessionKeepAliveTransportTypeWrapper value]
+ -[HAPStabilityMetrics .cxx_destruct]
+ -[HAPStabilityMetrics activeHardwareFaults]
+ -[HAPStabilityMetrics copyWithZone:]
+ -[HAPStabilityMetrics description]
+ -[HAPStabilityMetrics expectedBootCount]
+ -[HAPStabilityMetrics initWithSystemUptime:systemBootCount:expectedBootCount:systemCrashCount:systemHangCount:lastBootReason:activeHardwareFaults:]
+ -[HAPStabilityMetrics init]
+ -[HAPStabilityMetrics isEqual:]
+ -[HAPStabilityMetrics lastBootReason]
+ -[HAPStabilityMetrics parseFromData:error:]
+ -[HAPStabilityMetrics serializeWithError:]
+ -[HAPStabilityMetrics setActiveHardwareFaults:]
+ -[HAPStabilityMetrics setExpectedBootCount:]
+ -[HAPStabilityMetrics setLastBootReason:]
+ -[HAPStabilityMetrics setSystemBootCount:]
+ -[HAPStabilityMetrics setSystemCrashCount:]
+ -[HAPStabilityMetrics setSystemHangCount:]
+ -[HAPStabilityMetrics setSystemUptime:]
+ -[HAPStabilityMetrics systemBootCount]
+ -[HAPStabilityMetrics systemCrashCount]
+ -[HAPStabilityMetrics systemHangCount]
+ -[HAPStabilityMetrics systemUptime]
+ -[HAPStabilityMetricsBootReasonTypeWrapper copyWithZone:]
+ -[HAPStabilityMetricsBootReasonTypeWrapper description]
+ -[HAPStabilityMetricsBootReasonTypeWrapper initWithValue:]
+ -[HAPStabilityMetricsBootReasonTypeWrapper init]
+ -[HAPStabilityMetricsBootReasonTypeWrapper isEqual:]
+ -[HAPStabilityMetricsBootReasonTypeWrapper parseFromData:error:]
+ -[HAPStabilityMetricsBootReasonTypeWrapper serializeWithError:]
+ -[HAPStabilityMetricsBootReasonTypeWrapper setValue:]
+ -[HAPStabilityMetricsBootReasonTypeWrapper value]
+ -[HAPStabilityMetricsHardwareFaultTypeWrapper copyWithZone:]
+ -[HAPStabilityMetricsHardwareFaultTypeWrapper description]
+ -[HAPStabilityMetricsHardwareFaultTypeWrapper initWithValue:]
+ -[HAPStabilityMetricsHardwareFaultTypeWrapper init]
+ -[HAPStabilityMetricsHardwareFaultTypeWrapper isEqual:]
+ -[HAPStabilityMetricsHardwareFaultTypeWrapper parseFromData:error:]
+ -[HAPStabilityMetricsHardwareFaultTypeWrapper serializeWithError:]
+ -[HAPStabilityMetricsHardwareFaultTypeWrapper setValue:]
+ -[HAPStabilityMetricsHardwareFaultTypeWrapper value]
+ -[HAPSystemKeychainStore getHH2ControllerECDSAPublicKeyWithIdentifier:allowBackupRestore:]
+ -[HAPSystemKeychainStore getHH2ControllerKeyWithIdentifier:allowBackupRestore:]
+ -[HAPTLVPreferredWiFiEntry .cxx_destruct]
+ -[HAPTLVPreferredWiFiEntry PSK]
+ -[HAPTLVPreferredWiFiEntry SSID]
+ -[HAPTLVPreferredWiFiEntry copyWithZone:]
+ -[HAPTLVPreferredWiFiEntry description]
+ -[HAPTLVPreferredWiFiEntry initWithSSID:securityMode:PSK:]
+ -[HAPTLVPreferredWiFiEntry init]
+ -[HAPTLVPreferredWiFiEntry isEqual:]
+ -[HAPTLVPreferredWiFiEntry parseFromData:error:]
+ -[HAPTLVPreferredWiFiEntry securityMode]
+ -[HAPTLVPreferredWiFiEntry serializeWithError:]
+ -[HAPTLVPreferredWiFiEntry setPSK:]
+ -[HAPTLVPreferredWiFiEntry setSSID:]
+ -[HAPTLVPreferredWiFiEntry setSecurityMode:]
+ -[HAPTLVPreferredWiFiList .cxx_destruct]
+ -[HAPTLVPreferredWiFiList copyWithZone:]
+ -[HAPTLVPreferredWiFiList description]
+ -[HAPTLVPreferredWiFiList initWithPreferredWiFiList:]
+ -[HAPTLVPreferredWiFiList init]
+ -[HAPTLVPreferredWiFiList isEqual:]
+ -[HAPTLVPreferredWiFiList parseFromData:error:]
+ -[HAPTLVPreferredWiFiList preferredWiFiList]
+ -[HAPTLVPreferredWiFiList serializeWithError:]
+ -[HAPTLVPreferredWiFiList setPreferredWiFiList:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry .cxx_destruct]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry copyWithZone:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry description]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry initWithTransportType:minimumInterval:maximumInterval:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry init]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry isEqual:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry maximumInterval]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry minimumInterval]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry parseFromData:error:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry serializeWithError:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry setMaximumInterval:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry setMinimumInterval:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry setTransportType:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationEntry transportType]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationList .cxx_destruct]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationList copyWithZone:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationList description]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationList entries]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationList initWithEntries:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationList init]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationList isEqual:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationList parseFromData:error:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationList serializeWithError:]
+ -[HAPTLVSelectedSessionKeepAliveConfigurationList setEntries:]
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
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry .cxx_destruct]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry copyWithZone:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry description]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry initWithTransportType:minimumInterval:maximumInterval:minimumRange:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry init]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry isEqual:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry maximumInterval]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry minimumInterval]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry minimumRange]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry parseFromData:error:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry serializeWithError:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry setMaximumInterval:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry setMinimumInterval:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry setMinimumRange:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry setTransportType:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationEntry transportType]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationList .cxx_destruct]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationList copyWithZone:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationList description]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationList entries]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationList initWithEntries:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationList init]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationList isEqual:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationList parseFromData:error:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationList serializeWithError:]
+ -[HAPTLVSupportedSessionKeepAliveConfigurationList setEntries:]
+ -[HAPThermalMetrics .cxx_destruct]
+ -[HAPThermalMetrics averageDeviceTemperature]
+ -[HAPThermalMetrics copyWithZone:]
+ -[HAPThermalMetrics description]
+ -[HAPThermalMetrics initWithTemperatureLimitViolationCount:temperatureLimitViolationDuration:minimumDeviceTemperature:maximumDeviceTemperature:averageDeviceTemperature:]
+ -[HAPThermalMetrics init]
+ -[HAPThermalMetrics isEqual:]
+ -[HAPThermalMetrics maximumDeviceTemperature]
+ -[HAPThermalMetrics minimumDeviceTemperature]
+ -[HAPThermalMetrics parseFromData:error:]
+ -[HAPThermalMetrics serializeWithError:]
+ -[HAPThermalMetrics setAverageDeviceTemperature:]
+ -[HAPThermalMetrics setMaximumDeviceTemperature:]
+ -[HAPThermalMetrics setMinimumDeviceTemperature:]
+ -[HAPThermalMetrics setTemperatureLimitViolationCount:]
+ -[HAPThermalMetrics setTemperatureLimitViolationDuration:]
+ -[HAPThermalMetrics temperatureLimitViolationCount]
+ -[HAPThermalMetrics temperatureLimitViolationDuration]
+ -[HAPWebRTCOfferOptions SFrameConfiguration]
+ -[HAPWebRTCOfferOptions initWithSFrameEnabled:SFrameConfiguration:]
+ -[HAPWebRTCOfferOptions setSFrameConfiguration:]
+ -[HAPWiFiMetrics .cxx_destruct]
+ -[HAPWiFiMetrics beaconLostCount]
+ -[HAPWiFiMetrics beaconRxCount]
+ -[HAPWiFiMetrics beaconRxInterval]
+ -[HAPWiFiMetrics bssid]
+ -[HAPWiFiMetrics channelNumber]
+ -[HAPWiFiMetrics connectionStatus]
+ -[HAPWiFiMetrics copyWithZone:]
+ -[HAPWiFiMetrics description]
+ -[HAPWiFiMetrics disconnectionCount]
+ -[HAPWiFiMetrics disconnectionDuration]
+ -[HAPWiFiMetrics gatewayIPv4Address]
+ -[HAPWiFiMetrics gatewayIPv6Address]
+ -[HAPWiFiMetrics gatewayMacAddress]
+ -[HAPWiFiMetrics hwExceptionCount]
+ -[HAPWiFiMetrics initWithGatewayMacAddress:gatewayIPv4Address:gatewayIPv6Address:subnetMask:bssid:wifiVersion:channelNumber:rssi:connectionStatus:disconnectionCount:disconnectionDuration:beaconRxCount:beaconRxInterval:beaconLostCount:ipAddressList:packetMulticastRxCount:packetMulticastRxErrorCount:packetMulticastTxCount:packetMulticastTxErrorCount:packetUnicastRxCount:packetUnicastRxErrorCount:packetUnicastTxCount:packetUnicastTxErrorCount:txPacketCount:txPacketErrorCount:rxPacketCount:rxPacketErrorCount:hwExceptionCount:wifiRestartCount:]
+ -[HAPWiFiMetrics init]
+ -[HAPWiFiMetrics ipAddressList]
+ -[HAPWiFiMetrics isEqual:]
+ -[HAPWiFiMetrics packetMulticastRxCount]
+ -[HAPWiFiMetrics packetMulticastRxErrorCount]
+ -[HAPWiFiMetrics packetMulticastTxCount]
+ -[HAPWiFiMetrics packetMulticastTxErrorCount]
+ -[HAPWiFiMetrics packetUnicastRxCount]
+ -[HAPWiFiMetrics packetUnicastRxErrorCount]
+ -[HAPWiFiMetrics packetUnicastTxCount]
+ -[HAPWiFiMetrics packetUnicastTxErrorCount]
+ -[HAPWiFiMetrics parseFromData:error:]
+ -[HAPWiFiMetrics rssi]
+ -[HAPWiFiMetrics rxPacketCount]
+ -[HAPWiFiMetrics rxPacketErrorCount]
+ -[HAPWiFiMetrics serializeWithError:]
+ -[HAPWiFiMetrics setBeaconLostCount:]
+ -[HAPWiFiMetrics setBeaconRxCount:]
+ -[HAPWiFiMetrics setBeaconRxInterval:]
+ -[HAPWiFiMetrics setBssid:]
+ -[HAPWiFiMetrics setChannelNumber:]
+ -[HAPWiFiMetrics setConnectionStatus:]
+ -[HAPWiFiMetrics setDisconnectionCount:]
+ -[HAPWiFiMetrics setDisconnectionDuration:]
+ -[HAPWiFiMetrics setGatewayIPv4Address:]
+ -[HAPWiFiMetrics setGatewayIPv6Address:]
+ -[HAPWiFiMetrics setGatewayMacAddress:]
+ -[HAPWiFiMetrics setHwExceptionCount:]
+ -[HAPWiFiMetrics setIpAddressList:]
+ -[HAPWiFiMetrics setPacketMulticastRxCount:]
+ -[HAPWiFiMetrics setPacketMulticastRxErrorCount:]
+ -[HAPWiFiMetrics setPacketMulticastTxCount:]
+ -[HAPWiFiMetrics setPacketMulticastTxErrorCount:]
+ -[HAPWiFiMetrics setPacketUnicastRxCount:]
+ -[HAPWiFiMetrics setPacketUnicastRxErrorCount:]
+ -[HAPWiFiMetrics setPacketUnicastTxCount:]
+ -[HAPWiFiMetrics setPacketUnicastTxErrorCount:]
+ -[HAPWiFiMetrics setRssi:]
+ -[HAPWiFiMetrics setRxPacketCount:]
+ -[HAPWiFiMetrics setRxPacketErrorCount:]
+ -[HAPWiFiMetrics setSubnetMask:]
+ -[HAPWiFiMetrics setTxPacketCount:]
+ -[HAPWiFiMetrics setTxPacketErrorCount:]
+ -[HAPWiFiMetrics setWifiRestartCount:]
+ -[HAPWiFiMetrics setWifiVersion:]
+ -[HAPWiFiMetrics subnetMask]
+ -[HAPWiFiMetrics txPacketCount]
+ -[HAPWiFiMetrics txPacketErrorCount]
+ -[HAPWiFiMetrics wifiRestartCount]
+ -[HAPWiFiMetrics wifiVersion]
+ -[NSError(HAPError) containsHAPPortUnreachableError]
+ -[_HAPAccessoryServerBTLE200 _ecdsaKeyPairSetupRefusalError]
+ -[_HAPAccessoryServerBTLE200 _notifyDelegatesOfSecureSessionEstablished]
+ GCC_except_table10008
+ GCC_except_table10012
+ GCC_except_table10026
+ GCC_except_table10031
+ GCC_except_table102
+ GCC_except_table10204
+ GCC_except_table10208
+ GCC_except_table1024
+ GCC_except_table1025
+ GCC_except_table10255
+ GCC_except_table1026
+ GCC_except_table10270
+ GCC_except_table10282
+ GCC_except_table1033
+ GCC_except_table1034
+ GCC_except_table10380
+ GCC_except_table1040
+ GCC_except_table1041
+ GCC_except_table1043
+ GCC_except_table1046
+ GCC_except_table1049
+ GCC_except_table10507
+ GCC_except_table1051
+ GCC_except_table1053
+ GCC_except_table1054
+ GCC_except_table10545
+ GCC_except_table10557
+ GCC_except_table1057
+ GCC_except_table10678
+ GCC_except_table1068
+ GCC_except_table10685
+ GCC_except_table10689
+ GCC_except_table10693
+ GCC_except_table10697
+ GCC_except_table10700
+ GCC_except_table10702
+ GCC_except_table10704
+ GCC_except_table10707
+ GCC_except_table10713
+ GCC_except_table10715
+ GCC_except_table10718
+ GCC_except_table10719
+ GCC_except_table1072
+ GCC_except_table10721
+ GCC_except_table10742
+ GCC_except_table10743
+ GCC_except_table10744
+ GCC_except_table10745
+ GCC_except_table10746
+ GCC_except_table10747
+ GCC_except_table10748
+ GCC_except_table10750
+ GCC_except_table10751
+ GCC_except_table10752
+ GCC_except_table10753
+ GCC_except_table1076
+ GCC_except_table1078
+ GCC_except_table1160
+ GCC_except_table117
+ GCC_except_table1197
+ GCC_except_table120
+ GCC_except_table121
+ GCC_except_table1216
+ GCC_except_table1227
+ GCC_except_table1241
+ GCC_except_table1245
+ GCC_except_table1250
+ GCC_except_table1252
+ GCC_except_table1256
+ GCC_except_table1258
+ GCC_except_table126
+ GCC_except_table1271
+ GCC_except_table1279
+ GCC_except_table1281
+ GCC_except_table1283
+ GCC_except_table1285
+ GCC_except_table129
+ GCC_except_table1291
+ GCC_except_table136
+ GCC_except_table139
+ GCC_except_table1528
+ GCC_except_table153
+ GCC_except_table1583
+ GCC_except_table1584
+ GCC_except_table160
+ GCC_except_table1603
+ GCC_except_table1613
+ GCC_except_table1616
+ GCC_except_table1621
+ GCC_except_table1624
+ GCC_except_table1629
+ GCC_except_table1656
+ GCC_except_table166
+ GCC_except_table1660
+ GCC_except_table1661
+ GCC_except_table1663
+ GCC_except_table1665
+ GCC_except_table1668
+ GCC_except_table1671
+ GCC_except_table1674
+ GCC_except_table1677
+ GCC_except_table1680
+ GCC_except_table1683
+ GCC_except_table1686
+ GCC_except_table1689
+ GCC_except_table1694
+ GCC_except_table1707
+ GCC_except_table1712
+ GCC_except_table1716
+ GCC_except_table1718
+ GCC_except_table1721
+ GCC_except_table1735
+ GCC_except_table1743
+ GCC_except_table1747
+ GCC_except_table175
+ GCC_except_table1753
+ GCC_except_table1754
+ GCC_except_table1757
+ GCC_except_table1758
+ GCC_except_table177
+ GCC_except_table1778
+ GCC_except_table1780
+ GCC_except_table1781
+ GCC_except_table1790
+ GCC_except_table1795
+ GCC_except_table1804
+ GCC_except_table1806
+ GCC_except_table1808
+ GCC_except_table181
+ GCC_except_table1811
+ GCC_except_table182
+ GCC_except_table1833
+ GCC_except_table1835
+ GCC_except_table1846
+ GCC_except_table1848
+ GCC_except_table1850
+ GCC_except_table1856
+ GCC_except_table189
+ GCC_except_table2165
+ GCC_except_table2170
+ GCC_except_table2172
+ GCC_except_table2186
+ GCC_except_table2198
+ GCC_except_table2200
+ GCC_except_table2202
+ GCC_except_table2204
+ GCC_except_table221
+ GCC_except_table225
+ GCC_except_table2832
+ GCC_except_table2834
+ GCC_except_table2839
+ GCC_except_table2845
+ GCC_except_table2847
+ GCC_except_table2853
+ GCC_except_table2855
+ GCC_except_table2859
+ GCC_except_table2867
+ GCC_except_table2871
+ GCC_except_table2877
+ GCC_except_table2879
+ GCC_except_table2881
+ GCC_except_table2883
+ GCC_except_table2889
+ GCC_except_table2893
+ GCC_except_table2901
+ GCC_except_table2903
+ GCC_except_table2916
+ GCC_except_table2924
+ GCC_except_table2931
+ GCC_except_table2935
+ GCC_except_table2939
+ GCC_except_table2947
+ GCC_except_table2948
+ GCC_except_table2949
+ GCC_except_table2952
+ GCC_except_table2955
+ GCC_except_table2956
+ GCC_except_table2960
+ GCC_except_table2961
+ GCC_except_table2963
+ GCC_except_table2971
+ GCC_except_table2972
+ GCC_except_table2975
+ GCC_except_table2978
+ GCC_except_table2980
+ GCC_except_table2982
+ GCC_except_table2985
+ GCC_except_table2989
+ GCC_except_table2994
+ GCC_except_table2995
+ GCC_except_table2996
+ GCC_except_table3012
+ GCC_except_table3014
+ GCC_except_table3017
+ GCC_except_table3023
+ GCC_except_table3031
+ GCC_except_table3036
+ GCC_except_table3042
+ GCC_except_table3048
+ GCC_except_table3060
+ GCC_except_table3061
+ GCC_except_table3066
+ GCC_except_table3078
+ GCC_except_table3079
+ GCC_except_table3082
+ GCC_except_table3084
+ GCC_except_table3086
+ GCC_except_table3090
+ GCC_except_table3244
+ GCC_except_table3246
+ GCC_except_table3252
+ GCC_except_table3254
+ GCC_except_table3256
+ GCC_except_table3262
+ GCC_except_table3264
+ GCC_except_table3267
+ GCC_except_table3269
+ GCC_except_table3271
+ GCC_except_table3278
+ GCC_except_table3284
+ GCC_except_table3289
+ GCC_except_table3292
+ GCC_except_table3297
+ GCC_except_table33
+ GCC_except_table330
+ GCC_except_table3305
+ GCC_except_table3308
+ GCC_except_table336
+ GCC_except_table3398
+ GCC_except_table340
+ GCC_except_table3435
+ GCC_except_table344
+ GCC_except_table346
+ GCC_except_table349
+ GCC_except_table351
+ GCC_except_table3528
+ GCC_except_table353
+ GCC_except_table3556
+ GCC_except_table3557
+ GCC_except_table3558
+ GCC_except_table3559
+ GCC_except_table3560
+ GCC_except_table3561
+ GCC_except_table3562
+ GCC_except_table3563
+ GCC_except_table3564
+ GCC_except_table3565
+ GCC_except_table3566
+ GCC_except_table3567
+ GCC_except_table3568
+ GCC_except_table3569
+ GCC_except_table3570
+ GCC_except_table3598
+ GCC_except_table3605
+ GCC_except_table3609
+ GCC_except_table3611
+ GCC_except_table3613
+ GCC_except_table3615
+ GCC_except_table3619
+ GCC_except_table3622
+ GCC_except_table3628
+ GCC_except_table3639
+ GCC_except_table364
+ GCC_except_table3641
+ GCC_except_table3642
+ GCC_except_table3644
+ GCC_except_table3649
+ GCC_except_table3650
+ GCC_except_table3652
+ GCC_except_table3653
+ GCC_except_table3655
+ GCC_except_table3662
+ GCC_except_table3672
+ GCC_except_table3675
+ GCC_except_table368
+ GCC_except_table3686
+ GCC_except_table3687
+ GCC_except_table3689
+ GCC_except_table3691
+ GCC_except_table3694
+ GCC_except_table3698
+ GCC_except_table3700
+ GCC_except_table3703
+ GCC_except_table3706
+ GCC_except_table371
+ GCC_except_table3718
+ GCC_except_table3720
+ GCC_except_table3732
+ GCC_except_table381
+ GCC_except_table3817
+ GCC_except_table3818
+ GCC_except_table3819
+ GCC_except_table382
+ GCC_except_table3820
+ GCC_except_table3821
+ GCC_except_table3822
+ GCC_except_table3823
+ GCC_except_table3901
+ GCC_except_table3909
+ GCC_except_table3910
+ GCC_except_table3911
+ GCC_except_table3912
+ GCC_except_table3913
+ GCC_except_table3914
+ GCC_except_table3929
+ GCC_except_table393
+ GCC_except_table3943
+ GCC_except_table4023
+ GCC_except_table4035
+ GCC_except_table4088
+ GCC_except_table4115
+ GCC_except_table427
+ GCC_except_table428
+ GCC_except_table429
+ GCC_except_table430
+ GCC_except_table4306
+ GCC_except_table4307
+ GCC_except_table4309
+ GCC_except_table431
+ GCC_except_table4312
+ GCC_except_table432
+ GCC_except_table433
+ GCC_except_table4339
+ GCC_except_table4340
+ GCC_except_table435
+ GCC_except_table436
+ GCC_except_table4365
+ GCC_except_table438
+ GCC_except_table4384
+ GCC_except_table4584
+ GCC_except_table459
+ GCC_except_table4622
+ GCC_except_table4659
+ GCC_except_table47
+ GCC_except_table470
+ GCC_except_table472
+ GCC_except_table4737
+ GCC_except_table4758
+ GCC_except_table477
+ GCC_except_table4780
+ GCC_except_table4784
+ GCC_except_table4788
+ GCC_except_table4793
+ GCC_except_table4797
+ GCC_except_table48
+ GCC_except_table480
+ GCC_except_table4801
+ GCC_except_table4805
+ GCC_except_table4809
+ GCC_except_table4817
+ GCC_except_table4819
+ GCC_except_table4821
+ GCC_except_table483
+ GCC_except_table4839
+ GCC_except_table4841
+ GCC_except_table4843
+ GCC_except_table4847
+ GCC_except_table487
+ GCC_except_table4884
+ GCC_except_table4896
+ GCC_except_table491
+ GCC_except_table5033
+ GCC_except_table5034
+ GCC_except_table5035
+ GCC_except_table5037
+ GCC_except_table5038
+ GCC_except_table5039
+ GCC_except_table5041
+ GCC_except_table5045
+ GCC_except_table5046
+ GCC_except_table5080
+ GCC_except_table5082
+ GCC_except_table5086
+ GCC_except_table5090
+ GCC_except_table511
+ GCC_except_table5123
+ GCC_except_table5131
+ GCC_except_table5142
+ GCC_except_table5156
+ GCC_except_table5159
+ GCC_except_table516
+ GCC_except_table5164
+ GCC_except_table5172
+ GCC_except_table5178
+ GCC_except_table5180
+ GCC_except_table5182
+ GCC_except_table519
+ GCC_except_table5193
+ GCC_except_table520
+ GCC_except_table522
+ GCC_except_table5226
+ GCC_except_table523
+ GCC_except_table5240
+ GCC_except_table5241
+ GCC_except_table5248
+ GCC_except_table525
+ GCC_except_table5250
+ GCC_except_table5252
+ GCC_except_table5253
+ GCC_except_table5258
+ GCC_except_table5275
+ GCC_except_table5277
+ GCC_except_table5283
+ GCC_except_table5284
+ GCC_except_table5289
+ GCC_except_table5290
+ GCC_except_table5296
+ GCC_except_table5302
+ GCC_except_table5303
+ GCC_except_table5304
+ GCC_except_table5306
+ GCC_except_table5307
+ GCC_except_table5311
+ GCC_except_table5312
+ GCC_except_table5315
+ GCC_except_table5321
+ GCC_except_table5325
+ GCC_except_table5326
+ GCC_except_table5334
+ GCC_except_table5350
+ GCC_except_table5371
+ GCC_except_table5372
+ GCC_except_table5374
+ GCC_except_table5375
+ GCC_except_table5378
+ GCC_except_table5379
+ GCC_except_table5394
+ GCC_except_table5397
+ GCC_except_table540
+ GCC_except_table5404
+ GCC_except_table5407
+ GCC_except_table5422
+ GCC_except_table543
+ GCC_except_table5432
+ GCC_except_table5434
+ GCC_except_table5465
+ GCC_except_table55
+ GCC_except_table550
+ GCC_except_table556
+ GCC_except_table5560
+ GCC_except_table5564
+ GCC_except_table5565
+ GCC_except_table5567
+ GCC_except_table5569
+ GCC_except_table5581
+ GCC_except_table5586
+ GCC_except_table5590
+ GCC_except_table5593
+ GCC_except_table5595
+ GCC_except_table5598
+ GCC_except_table56
+ GCC_except_table5615
+ GCC_except_table5625
+ GCC_except_table5627
+ GCC_except_table5629
+ GCC_except_table563
+ GCC_except_table5634
+ GCC_except_table5637
+ GCC_except_table5639
+ GCC_except_table564
+ GCC_except_table5642
+ GCC_except_table5645
+ GCC_except_table5649
+ GCC_except_table5651
+ GCC_except_table5654
+ GCC_except_table5657
+ GCC_except_table5659
+ GCC_except_table5661
+ GCC_except_table5665
+ GCC_except_table5669
+ GCC_except_table5677
+ GCC_except_table5688
+ GCC_except_table5763
+ GCC_except_table5766
+ GCC_except_table5767
+ GCC_except_table5768
+ GCC_except_table5769
+ GCC_except_table580
+ GCC_except_table584
+ GCC_except_table585
+ GCC_except_table586
+ GCC_except_table6023
+ GCC_except_table6027
+ GCC_except_table6029
+ GCC_except_table6031
+ GCC_except_table6092
+ GCC_except_table6093
+ GCC_except_table6098
+ GCC_except_table6102
+ GCC_except_table6103
+ GCC_except_table6106
+ GCC_except_table6112
+ GCC_except_table6116
+ GCC_except_table6120
+ GCC_except_table6122
+ GCC_except_table6124
+ GCC_except_table6128
+ GCC_except_table63
+ GCC_except_table6384
+ GCC_except_table6386
+ GCC_except_table6387
+ GCC_except_table6620
+ GCC_except_table6639
+ GCC_except_table6641
+ GCC_except_table6643
+ GCC_except_table6646
+ GCC_except_table6648
+ GCC_except_table6650
+ GCC_except_table6652
+ GCC_except_table6660
+ GCC_except_table6662
+ GCC_except_table6663
+ GCC_except_table6684
+ GCC_except_table6685
+ GCC_except_table6686
+ GCC_except_table6691
+ GCC_except_table6692
+ GCC_except_table6693
+ GCC_except_table6695
+ GCC_except_table6696
+ GCC_except_table6698
+ GCC_except_table6702
+ GCC_except_table6703
+ GCC_except_table6709
+ GCC_except_table6721
+ GCC_except_table6724
+ GCC_except_table6886
+ GCC_except_table6890
+ GCC_except_table6892
+ GCC_except_table76
+ GCC_except_table8077
+ GCC_except_table8079
+ GCC_except_table8081
+ GCC_except_table82
+ GCC_except_table8214
+ GCC_except_table8362
+ GCC_except_table84
+ GCC_except_table8425
+ GCC_except_table8457
+ GCC_except_table8460
+ GCC_except_table8700
+ GCC_except_table8709
+ GCC_except_table8726
+ GCC_except_table8776
+ GCC_except_table8778
+ GCC_except_table8819
+ GCC_except_table8833
+ GCC_except_table8834
+ GCC_except_table8835
+ GCC_except_table8838
+ GCC_except_table8844
+ GCC_except_table8851
+ GCC_except_table8854
+ GCC_except_table8859
+ GCC_except_table8864
+ GCC_except_table8869
+ GCC_except_table89
+ GCC_except_table8909
+ GCC_except_table8926
+ GCC_except_table8929
+ GCC_except_table8934
+ GCC_except_table8936
+ GCC_except_table8952
+ GCC_except_table8967
+ GCC_except_table8969
+ GCC_except_table8973
+ GCC_except_table8981
+ GCC_except_table8989
+ GCC_except_table905
+ GCC_except_table9053
+ GCC_except_table9060
+ GCC_except_table9062
+ GCC_except_table9063
+ GCC_except_table9086
+ GCC_except_table91
+ GCC_except_table9106
+ GCC_except_table911
+ GCC_except_table9198
+ GCC_except_table9205
+ GCC_except_table9209
+ GCC_except_table9210
+ GCC_except_table9211
+ GCC_except_table9212
+ GCC_except_table9221
+ GCC_except_table9237
+ GCC_except_table925
+ GCC_except_table9272
+ GCC_except_table9273
+ GCC_except_table9274
+ GCC_except_table9294
+ GCC_except_table9306
+ GCC_except_table9309
+ GCC_except_table9314
+ GCC_except_table9316
+ GCC_except_table9330
+ GCC_except_table9364
+ GCC_except_table939
+ GCC_except_table9424
+ GCC_except_table943
+ GCC_except_table9431
+ GCC_except_table9595
+ GCC_except_table96
+ GCC_except_table9605
+ GCC_except_table961
+ GCC_except_table9619
+ GCC_except_table9627
+ GCC_except_table9656
+ GCC_except_table9662
+ GCC_except_table967
+ GCC_except_table9674
+ GCC_except_table9675
+ GCC_except_table9677
+ GCC_except_table9680
+ GCC_except_table9683
+ GCC_except_table9693
+ GCC_except_table9695
+ GCC_except_table9699
+ GCC_except_table9706
+ GCC_except_table9709
+ GCC_except_table9743
+ GCC_except_table9753
+ GCC_except_table9761
+ GCC_except_table9788
+ GCC_except_table9792
+ GCC_except_table9795
+ GCC_except_table9797
+ GCC_except_table9803
+ GCC_except_table9805
+ GCC_except_table9818
+ GCC_except_table9822
+ GCC_except_table9826
+ GCC_except_table9836
+ GCC_except_table9837
+ GCC_except_table984
+ GCC_except_table9842
+ GCC_except_table9845
+ GCC_except_table9848
+ GCC_except_table9853
+ GCC_except_table9857
+ GCC_except_table9863
+ GCC_except_table9864
+ GCC_except_table9869
+ GCC_except_table9870
+ GCC_except_table988
+ GCC_except_table9898
+ GCC_except_table9905
+ GCC_except_table9913
+ GCC_except_table9914
+ GCC_except_table9942
+ GCC_except_table9965
+ GCC_except_table9984
+ _DNSServiceRefDeallocate
+ _DNSServiceResolve
+ _DNSServiceSetDispatchQueue
+ _HAP2BonjourResolveReply
+ _HAP2CancelResolverAndReportFailure
+ _HAP2CoAPAddressEqualsAddress
+ _HAP2IPv4MappedIPv6BytesFromIPv4Bytes
+ _HAP2NextSharedWorkloop
+ _HAP2NextSharedWorkloop.nextIndex
+ _HAP2NextSharedWorkloop.onceToken
+ _HAP2NextSharedWorkloop.workloops
+ _HAP2PipelineAddressIdentity
+ _HAP2ReopenBackoffMilliseconds
+ _HAP2ResolverDNSSDCode
+ _HAP2SelectEffectiveList
+ _HAP2SessionKeepAliveSelectedMaxIntervalKey
+ _HAP2SessionKeepAliveSelectedMinIntervalKey
+ _HAP2TakeNextUntriedIP
+ _HAPAVCStreamingControlCommandAsString
+ _HAPAVCStreamingControlStatusAsString
+ _HAPAVCViewerRegistrationOperationAsString
+ _HAPCharacteristicUUID_ErrorStatus
+ _HAPErrorAlreadyPairedPeerIdentifierKey
+ _HAPErrorStatusCodeAsString
+ _HAPIPAddressVersionAsString
+ _HAPMFiTokenUUIDFromWireData
+ _HAPMFiTokenWireUUIDData
+ _HAPMetricEventBluetoothVersionTypeAsString
+ _HAPMetricEventPowerSourcesBitmaskAsString
+ _HAPMetricEventPowerSourcesEnumAsString
+ _HAPMetricEventThreadFirstRestartConnectivityStateAsString
+ _HAPMetricEventWiFiFirstRestartConnectivityStateAsString
+ _HAPMetricEventWiFiVersionTypeAsString
+ _HAPNFCIsReaderBusyError
+ _HAPNFCIsReaderProtectionError
+ _HAPNFCURIScheme
+ _HAPSessionKeepAliveTransportTypeAsString
+ _HAPStabilityMetricsBootReasonTypeAsString
+ _HAPStabilityMetricsHardwareFaultTypeAsString
+ _HAPTLVParseLimitedLengthContiguousTLVs
+ _HAPWorkQueueFactoryOrDefault
+ _HTTPClientGetSelfAddress
+ _NSCocoaErrorDomain
+ _OBJC_CLASS_$_HAP2AccessoryAddressLists
+ _OBJC_CLASS_$_HAP2AccessoryAddressResolverPipeline
+ _OBJC_CLASS_$_HAP2AccessoryDNSResolver
+ _OBJC_CLASS_$_HAP2AccessoryServerIPCacheData
+ _OBJC_CLASS_$_HAP2BrowserResolverRegistry
+ _OBJC_CLASS_$_HAP2CoAPRequestRacingLogEvent
+ _OBJC_CLASS_$_HAP2DefaultAccessoryAddressResolverPipelineFactory
+ _OBJC_CLASS_$_HAP2SessionKeepAliveConfiguration
+ _OBJC_CLASS_$_HAP2SessionKeepAliveConfigurationEntry
+ _OBJC_CLASS_$_HAP2SessionKeepAliveListener
+ _OBJC_CLASS_$_HAP2SessionKeepAliveTransportState
+ _OBJC_CLASS_$_HAPAVCStreamingControlCommandWrapper
+ _OBJC_CLASS_$_HAPAVCStreamingControlRequest
+ _OBJC_CLASS_$_HAPAVCStreamingControlResponse
+ _OBJC_CLASS_$_HAPAVCStreamingControlStatusWrapper
+ _OBJC_CLASS_$_HAPAVCViewerRegistrationOperationWrapper
+ _OBJC_CLASS_$_HAPAccessoryCHMMetricsLogEvent
+ _OBJC_CLASS_$_HAPAccessoryCHMRecoveryLogEvent
+ _OBJC_CLASS_$_HAPBluetoothMetrics
+ _OBJC_CLASS_$_HAPBootReasonsMetrics
+ _OBJC_CLASS_$_HAPCHMMetrics
+ _OBJC_CLASS_$_HAPConnectionHealthMonitor
+ _OBJC_CLASS_$_HAPContributingSensor
+ _OBJC_CLASS_$_HAPDefaultWorkQueueFactory
+ _OBJC_CLASS_$_HAPErrorCountersMetrics
+ _OBJC_CLASS_$_HAPErrorCountersMetricsEntry
+ _OBJC_CLASS_$_HAPErrorEntry
+ _OBJC_CLASS_$_HAPErrorStatus
+ _OBJC_CLASS_$_HAPErrorStatusCodeWrapper
+ _OBJC_CLASS_$_HAPHKSV3UploadLatencyMetrics
+ _OBJC_CLASS_$_HAPIPAddressVersionWrapper
+ _OBJC_CLASS_$_HAPMetricEventBluetoothVersionTypeWrapper
+ _OBJC_CLASS_$_HAPMetricEventPowerSourcesBitmaskWrapper
+ _OBJC_CLASS_$_HAPMetricEventPowerSourcesEnumWrapper
+ _OBJC_CLASS_$_HAPMetricEventThreadFirstRestartConnectivityStateWrapper
+ _OBJC_CLASS_$_HAPMetricEventWiFiFirstRestartConnectivityStateWrapper
+ _OBJC_CLASS_$_HAPMetricEventWiFiVersionTypeWrapper
+ _OBJC_CLASS_$_HAPNFCSharedCredentialFetch
+ _OBJC_CLASS_$_HAPNFCTagContents
+ _OBJC_CLASS_$_HAPPowerMetrics
+ _OBJC_CLASS_$_HAPSaturationMetrics
+ _OBJC_CLASS_$_HAPSensorList
+ _OBJC_CLASS_$_HAPSessionKeepAliveTransportTypeWrapper
+ _OBJC_CLASS_$_HAPStabilityMetrics
+ _OBJC_CLASS_$_HAPStabilityMetricsBootReasonTypeWrapper
+ _OBJC_CLASS_$_HAPStabilityMetricsHardwareFaultTypeWrapper
+ _OBJC_CLASS_$_HAPTLVPreferredWiFiEntry
+ _OBJC_CLASS_$_HAPTLVPreferredWiFiList
+ _OBJC_CLASS_$_HAPTLVSelectedSessionKeepAliveConfigurationEntry
+ _OBJC_CLASS_$_HAPTLVSelectedSessionKeepAliveConfigurationList
+ _OBJC_CLASS_$_HAPTLVSessionTransportEndpointAddress
+ _OBJC_CLASS_$_HAPTLVSessionTransportEndpointEntry
+ _OBJC_CLASS_$_HAPTLVSessionTransportEndpointList
+ _OBJC_CLASS_$_HAPTLVSupportedSessionKeepAliveConfigurationEntry
+ _OBJC_CLASS_$_HAPTLVSupportedSessionKeepAliveConfigurationList
+ _OBJC_CLASS_$_HAPThermalMetrics
+ _OBJC_CLASS_$_HAPWiFiMetrics
+ _OBJC_CLASS_$_HMFExponentialBackoffTimer
+ _OBJC_CLASS_$_HMFSystemDefaultNetworkPathMonitor
+ _OBJC_CLASS_$_HMFTimerFactory
+ _OBJC_CLASS_$_NFNdefMessage
+ _OBJC_CLASS_$_NSCountedSet
+ _OBJC_CLASS_$_NSProcessInfo
+ _OBJC_IVAR_$_HAP2AccessoryAddressLists._cachedPrimary
+ _OBJC_IVAR_$_HAP2AccessoryAddressLists._cachedSecondary
+ _OBJC_IVAR_$_HAP2AccessoryAddressLists._primary
+ _OBJC_IVAR_$_HAP2AccessoryAddressLists._secondary
+ _OBJC_IVAR_$_HAP2AccessoryAddressResolverPipeline._cancelled
+ _OBJC_IVAR_$_HAP2AccessoryAddressResolverPipeline._errorHandler
+ _OBJC_IVAR_$_HAP2AccessoryAddressResolverPipeline._gai
+ _OBJC_IVAR_$_HAP2AccessoryAddressResolverPipeline._queue
+ _OBJC_IVAR_$_HAP2AccessoryAddressResolverPipeline._resolvedHostname
+ _OBJC_IVAR_$_HAP2AccessoryAddressResolverPipeline._resolvedPort
+ _OBJC_IVAR_$_HAP2AccessoryAddressResolverPipeline._retainedContext
+ _OBJC_IVAR_$_HAP2AccessoryAddressResolverPipeline._serviceRef
+ _OBJC_IVAR_$_HAP2AccessoryAddressResolverPipeline._updateHandler
+ _OBJC_IVAR_$_HAP2AccessoryAddressResolverPipeline._workingSet
+ _OBJC_IVAR_$_HAP2AccessoryAddressResolverPipeline._workingSetCounts
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._addresses
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._becameEmptyAt
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._cacheSubscriber
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._cachedPrimaryIP
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._cachedSecondaryIP
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._delegates
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._deviceID
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._everDelivered
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._isSubscribed
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._managerQueue
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._pipelineCancel
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._pipelineFactory
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._pipelineStarted
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._pipelineTornDown
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._propertyLock
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._retryGeneration
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._retryPending
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._retryRung
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._serviceName
+ _OBJC_IVAR_$_HAP2AccessoryDNSResolver._stopped
+ _OBJC_IVAR_$_HAP2AccessoryDeviceIPAddress._transportType
+ _OBJC_IVAR_$_HAP2AccessoryServer._accessoryDiscoveryRetryTimer
+ _OBJC_IVAR_$_HAP2AccessoryServer._consecutiveProbeFailures
+ _OBJC_IVAR_$_HAP2AccessoryServer._dnsResolver
+ _OBJC_IVAR_$_HAP2AccessoryServer._failedDiscoveryRetryCount
+ _OBJC_IVAR_$_HAP2AccessoryServer._hasSeededSinceResolverAttach
+ _OBJC_IVAR_$_HAP2AccessoryServer._hasThreadAdvertisement
+ _OBJC_IVAR_$_HAP2AccessoryServer._hasWiFiAdvertisement
+ _OBJC_IVAR_$_HAP2AccessoryServer._keepAliveListener
+ _OBJC_IVAR_$_HAP2AccessoryServer._lastObservedHasAdvertisement
+ _OBJC_IVAR_$_HAP2AccessoryServerBrowser._auditScheduler
+ _OBJC_IVAR_$_HAP2AccessoryServerBrowser._existingPTRs
+ _OBJC_IVAR_$_HAP2AccessoryServerBrowser._ipCache
+ _OBJC_IVAR_$_HAP2AccessoryServerBrowser._isInitialCacheRestored
+ _OBJC_IVAR_$_HAP2AccessoryServerBrowser._pendingRevalidationPTRs
+ _OBJC_IVAR_$_HAP2AccessoryServerBrowser._resolverRegistry
+ _OBJC_IVAR_$_HAP2AccessoryServerBrowser._revalidationTimer
+ _OBJC_IVAR_$_HAP2AccessoryServerController._lastAnnouncedSessionNumber
+ _OBJC_IVAR_$_HAP2AccessoryServerController._unitTest_useHH2
+ _OBJC_IVAR_$_HAP2AccessoryServerControllerOperation._coapMessageID
+ _OBJC_IVAR_$_HAP2AccessoryServerDiscoveryBonjour._lastKnownAccessoryInfoByServiceKey
+ _OBJC_IVAR_$_HAP2AccessoryServerIPCacheData._cachedPrimaryData
+ _OBJC_IVAR_$_HAP2AccessoryServerIPCacheData._cachedSecondaryData
+ _OBJC_IVAR_$_HAP2AccessoryServerIPCacheData._configurationInfo
+ _OBJC_IVAR_$_HAP2AccessoryServerIPCacheData._deviceID
+ _OBJC_IVAR_$_HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem._previousTransportDelegate
+ _OBJC_IVAR_$_HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem._takenOverTransport
+ _OBJC_IVAR_$_HAP2AccessoryServerPairingDriverSoftwareAuthWorkItem._takeoverTransportDelegate
+ _OBJC_IVAR_$_HAP2AccessoryServerSecureTransportPairVerify._lastSessionStartedAt
+ _OBJC_IVAR_$_HAP2AccessoryServerSecureTransportPairVerify._nextOpenAllowedAt
+ _OBJC_IVAR_$_HAP2AccessoryServerSecureTransportPairVerify._quickSessionCount
+ _OBJC_IVAR_$_HAP2AccessoryServerSecureTransportPairVerify._stateChangeGeneration
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportBase._supportsKeepAlive
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportBase._supportsSessionTransportEndpointList
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportBase._supportsThreadTransport
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportBase._supportsWiFiTransport
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._acceptedLinkProbeRetryInterval
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._activeMessageID
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._addressResolverFactory
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._failoverTimer
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._hasJustCompletedInitialResolve
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._hasPublishedAdvertisementState
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._hasRegisteredEndpoint
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._helloRetryCount
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._helloRetryTimer
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._inFlightRacingLogEvent
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._initialCacheGracePeriodTimer
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._initialConnectionAttemptStartedAt
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._initialResolveCompleted
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._lastCompletedMessageID
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._lastMessageID
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._lastPublishedHasThreadAdvertisement
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._lastPublishedHasWiFiAdvertisement
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._pendingEndpointRegistration
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._pendingIPRefresh
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._primaryEffectiveListIsCacheOnly
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._primaryIPsTriedThisSession
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._primaryOpenInFlight
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._registeredTransportEndpoints
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._resolveTimeoutClaimLock
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._resolveTimeoutTimer
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._resolverCancelBlock
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._resolverRestartTimer
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._secondaryAddressList
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._secondaryCoAPClient
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._secondaryIPsTriedThisSession
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._secondaryOpenInFlight
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._securedClient
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._triedIPsLock
+ _OBJC_IVAR_$_HAP2AccessoryServerTransportCoAP._tryingInitialCacheOnly
+ _OBJC_IVAR_$_HAP2BrowserResolverRegistry._browser
+ _OBJC_IVAR_$_HAP2BrowserResolverRegistry._managerQueue
+ _OBJC_IVAR_$_HAP2BrowserResolverRegistry._name
+ _OBJC_IVAR_$_HAP2BrowserResolverRegistry._pipelineFactory
+ _OBJC_IVAR_$_HAP2BrowserResolverRegistry._propertyLock
+ _OBJC_IVAR_$_HAP2BrowserResolverRegistry._resolversByDeviceID
+ _OBJC_IVAR_$_HAP2CoAPClient._localCloseQoS
+ _OBJC_IVAR_$_HAP2CoAPClient._pendingProbeCompletion
+ _OBJC_IVAR_$_HAP2CoAPClient._pendingProbeMessageID
+ _OBJC_IVAR_$_HAP2SerializedOperationQueue._unfinishedCountByQoSLevel
+ _OBJC_IVAR_$_HAP2SessionKeepAliveConfigurationEntry._maximumInterval
+ _OBJC_IVAR_$_HAP2SessionKeepAliveConfigurationEntry._minimumInterval
+ _OBJC_IVAR_$_HAP2SessionKeepAliveConfigurationEntry._transportType
+ _OBJC_IVAR_$_HAP2SessionKeepAliveListener._dateProvider
+ _OBJC_IVAR_$_HAP2SessionKeepAliveListener._delegateLock
+ _OBJC_IVAR_$_HAP2SessionKeepAliveListener._delegates
+ _OBJC_IVAR_$_HAP2SessionKeepAliveListener._isRunning
+ _OBJC_IVAR_$_HAP2SessionKeepAliveListener._missCheckTimer
+ _OBJC_IVAR_$_HAP2SessionKeepAliveListener._timerProvider
+ _OBJC_IVAR_$_HAP2SessionKeepAliveListener._transportStates
+ _OBJC_IVAR_$_HAP2SessionKeepAliveListener._workQueue
+ _OBJC_IVAR_$_HAP2SessionKeepAliveTransportState._hasMissedHeartbeat
+ _OBJC_IVAR_$_HAP2SessionKeepAliveTransportState._lastHeartbeatTime
+ _OBJC_IVAR_$_HAP2SessionKeepAliveTransportState._maximumInterval
+ _OBJC_IVAR_$_HAP2SessionKeepAliveTransportState._transportType
+ _OBJC_IVAR_$_HAPAVCStreamingControlCommandWrapper._value
+ _OBJC_IVAR_$_HAPAVCStreamingControlRequest._command
+ _OBJC_IVAR_$_HAPAVCStreamingControlRequest._sessionIdentifier
+ _OBJC_IVAR_$_HAPAVCStreamingControlResponse._sessionIdentifier
+ _OBJC_IVAR_$_HAPAVCStreamingControlResponse._status
+ _OBJC_IVAR_$_HAPAVCStreamingControlStatusWrapper._value
+ _OBJC_IVAR_$_HAPAVCViewerRegistrationOperationWrapper._value
+ _OBJC_IVAR_$_HAPAVCViewerRegistrationRequest._operation
+ _OBJC_IVAR_$_HAPAccessoryPairingRequest._bestEffortNetworkCredentials
+ _OBJC_IVAR_$_HAPAccessoryPairingRequest._requiredNetworkCredentials
+ _OBJC_IVAR_$_HAPAccessoryPairingRequest._shouldAllowECDSAKeyPairSetup
+ _OBJC_IVAR_$_HAPAccessoryServer._hasThreadAdvertisement
+ _OBJC_IVAR_$_HAPAccessoryServer._hasWiFiAdvertisement
+ _OBJC_IVAR_$_HAPAccessoryServer._lastPairSetupWasSpake2
+ _OBJC_IVAR_$_HAPAccessoryServer._pairSetupLastError
+ _OBJC_IVAR_$_HAPAccessoryServer._pairSetupWorkDurationMS
+ _OBJC_IVAR_$_HAPAccessoryServer._workQueueFactory
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._busyRetryCount
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._commitAwaitingTagServer
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._pairingServer
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._readsDetectedTagContents
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._rearmRetryGeneration
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._rearmRetryPending
+ _OBJC_IVAR_$_HAPAccessoryServerBrowserNFC._tagContentsReadSession
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._awaitingTagForCommit
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._denylisted
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._holdsTagThroughM6
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._nfcM4RecvTime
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
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._tokenAuthEndTime
+ _OBJC_IVAR_$_HAPAccessoryServerNFC._tokenAuthStartTime
+ _OBJC_IVAR_$_HAPBluetoothMetrics._bluetoothVersion
+ _OBJC_IVAR_$_HAPBluetoothMetrics._connectionCount
+ _OBJC_IVAR_$_HAPBluetoothMetrics._connectionErrorCount
+ _OBJC_IVAR_$_HAPBluetoothMetrics._connectionStatus
+ _OBJC_IVAR_$_HAPBluetoothMetrics._disconnectionCount
+ _OBJC_IVAR_$_HAPBluetoothMetrics._disconnectionErrorCount
+ _OBJC_IVAR_$_HAPBluetoothMetrics._hwExceptionCount
+ _OBJC_IVAR_$_HAPBluetoothMetrics._overrunCount
+ _OBJC_IVAR_$_HAPBluetoothMetrics._packetRxCount
+ _OBJC_IVAR_$_HAPBluetoothMetrics._packetRxErrorCount
+ _OBJC_IVAR_$_HAPBluetoothMetrics._packetTxCount
+ _OBJC_IVAR_$_HAPBluetoothMetrics._packetTxErrorCount
+ _OBJC_IVAR_$_HAPBluetoothMetrics._rssi
+ _OBJC_IVAR_$_HAPBluetoothMetrics._txPowerLevel
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._brownOutResetBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._connectivityMonitorBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._hardwareFaultBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._hardwareWatchdogResetBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._heapOverflowBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._powerOnBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._softwareExceptionBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._softwareResetBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._softwareUpdateCompletedBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._softwareWatchdogResetBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._stackOverflowBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._temperatureLimitBootCount
+ _OBJC_IVAR_$_HAPBootReasonsMetrics._unspecifiedBootCount
+ _OBJC_IVAR_$_HAPCHMMetrics._chmAccessoryRebootCompleted
+ _OBJC_IVAR_$_HAPCHMMetrics._chmAccessoryRebootDurationToRecovery
+ _OBJC_IVAR_$_HAPCHMMetrics._hapSessionLossCount
+ _OBJC_IVAR_$_HAPCHMMetrics._threadFirstRestartCompleted
+ _OBJC_IVAR_$_HAPCHMMetrics._threadFirstRestartConnectivityState
+ _OBJC_IVAR_$_HAPCHMMetrics._threadFirstRestartRecoveryTime
+ _OBJC_IVAR_$_HAPCHMMetrics._threadRecoveryAttemptCount
+ _OBJC_IVAR_$_HAPCHMMetrics._threadRestartCount
+ _OBJC_IVAR_$_HAPCHMMetrics._threadTransportLossCount
+ _OBJC_IVAR_$_HAPCHMMetrics._wifiFirstRestartCompleted
+ _OBJC_IVAR_$_HAPCHMMetrics._wifiFirstRestartConnectivityState
+ _OBJC_IVAR_$_HAPCHMMetrics._wifiFirstRestartRecoveryTime
+ _OBJC_IVAR_$_HAPCHMMetrics._wifiRecoveryAttemptCount
+ _OBJC_IVAR_$_HAPCHMMetrics._wifiRestartCount
+ _OBJC_IVAR_$_HAPCHMMetrics._wifiTransportLossCount
+ _OBJC_IVAR_$_HAPCameraBufferActivityCommandRequest._reason
+ _OBJC_IVAR_$_HAPCameraVideoStreamCapabilities._keyFrameInterval
+ _OBJC_IVAR_$_HAPCameraVideoStreamCapabilities._videoCodec
+ _OBJC_IVAR_$_HAPCharacteristicResponseTuple._coapMessageID
+ _OBJC_IVAR_$_HAPCharacteristicResponseTuple._valueIsNull
+ _OBJC_IVAR_$_HAPConnectionHealthMonitor._deviceRebootDelay
+ _OBJC_IVAR_$_HAPConnectionHealthMonitor._deviceRebootEnable
+ _OBJC_IVAR_$_HAPConnectionHealthMonitor._recoveryStaggerDelay
+ _OBJC_IVAR_$_HAPConnectionHealthMonitor._threadPingTestCount
+ _OBJC_IVAR_$_HAPConnectionHealthMonitor._threadPingTestInterval
+ _OBJC_IVAR_$_HAPConnectionHealthMonitor._threadRecoveryConfiguration
+ _OBJC_IVAR_$_HAPConnectionHealthMonitor._threadRestartMinInterval
+ _OBJC_IVAR_$_HAPConnectionHealthMonitor._wiFiPingTestCount
+ _OBJC_IVAR_$_HAPConnectionHealthMonitor._wiFiPingTestInterval
+ _OBJC_IVAR_$_HAPConnectionHealthMonitor._wiFiRecoveryConfiguration
+ _OBJC_IVAR_$_HAPConnectionHealthMonitor._wiFiRestartMinInterval
+ _OBJC_IVAR_$_HAPContributingSensor._sensorUUID
+ _OBJC_IVAR_$_HAPErrorCountersMetrics._entries
+ _OBJC_IVAR_$_HAPErrorCountersMetricsEntry._count
+ _OBJC_IVAR_$_HAPErrorCountersMetricsEntry._errorID
+ _OBJC_IVAR_$_HAPErrorEntry._errorCode
+ _OBJC_IVAR_$_HAPErrorEntry._manufacturerErrorInfo
+ _OBJC_IVAR_$_HAPErrorStatus._errorEntry
+ _OBJC_IVAR_$_HAPErrorStatusCodeWrapper._value
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._abandonedRequestCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._audioOnlyFailureCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._authenticationErrorCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._fragmentFailureCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._fragmentRetriedCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._fragmentSuccessCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._latencyCount1000ms
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._latencyCount2000ms
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._latencyCount250ms
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._latencyCount3750ms
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._latencyCount500ms
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._latencyCountOver3750ms
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._localErrorCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._networkErrorCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._partialSuccessCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._playlistFailureCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._serverReturnedErrorCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._sessionFailureCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._sessionSuccessCount
+ _OBJC_IVAR_$_HAPHKSV3UploadLatencyMetrics._uploadWithoutResidentResponseCount
+ _OBJC_IVAR_$_HAPIPAddressVersionWrapper._value
+ _OBJC_IVAR_$_HAPKeyBag._cachedAccessoryKeyType
+ _OBJC_IVAR_$_HAPMetricEventBluetoothVersionTypeWrapper._value
+ _OBJC_IVAR_$_HAPMetricEventPowerSourcesBitmaskWrapper._value
+ _OBJC_IVAR_$_HAPMetricEventPowerSourcesEnumWrapper._value
+ _OBJC_IVAR_$_HAPMetricEventThreadFirstRestartConnectivityStateWrapper._value
+ _OBJC_IVAR_$_HAPMetricEventWiFiFirstRestartConnectivityStateWrapper._value
+ _OBJC_IVAR_$_HAPMetricEventWiFiVersionTypeWrapper._value
+ _OBJC_IVAR_$_HAPNFCSharedCredentialFetch._answer
+ _OBJC_IVAR_$_HAPNFCSharedCredentialFetch._waitingHandlers
+ _OBJC_IVAR_$_HAPNFCTagContents._mfiToken
+ _OBJC_IVAR_$_HAPNFCTagContents._mfiTokenUUID
+ _OBJC_IVAR_$_HAPNFCTagContents._setupPayloadURLStrings
+ _OBJC_IVAR_$_HAPNFCTagContents._tagIdentifier
+ _OBJC_IVAR_$_HAPNFCTagContents._technology
+ _OBJC_IVAR_$_HAPPowerMetrics._batteryPercentage
+ _OBJC_IVAR_$_HAPPowerMetrics._currentPowerSource
+ _OBJC_IVAR_$_HAPPowerMetrics._durationOnBatteryPower
+ _OBJC_IVAR_$_HAPPowerMetrics._durationRemainingOnBatteryPower
+ _OBJC_IVAR_$_HAPPowerMetrics._supportedPowerSources
+ _OBJC_IVAR_$_HAPSaturationMetrics._averageCPUUtilization
+ _OBJC_IVAR_$_HAPSaturationMetrics._averageSystemMemoryUtilization
+ _OBJC_IVAR_$_HAPSaturationMetrics._heapHighwaterCount
+ _OBJC_IVAR_$_HAPSaturationMetrics._heapOverflowCount
+ _OBJC_IVAR_$_HAPSaturationMetrics._lastHeapHighwaterTaskName
+ _OBJC_IVAR_$_HAPSaturationMetrics._lastHeapOverflowTaskName
+ _OBJC_IVAR_$_HAPSaturationMetrics._lastProcessCriticalMemoryName
+ _OBJC_IVAR_$_HAPSaturationMetrics._lastStackHighwaterTaskName
+ _OBJC_IVAR_$_HAPSaturationMetrics._lastStackOverflowTaskName
+ _OBJC_IVAR_$_HAPSaturationMetrics._loadAverage
+ _OBJC_IVAR_$_HAPSaturationMetrics._maxTaskReadyQueueSize
+ _OBJC_IVAR_$_HAPSaturationMetrics._nonVolatileMemoryReadCount
+ _OBJC_IVAR_$_HAPSaturationMetrics._nonVolatileMemoryReadErrorCount
+ _OBJC_IVAR_$_HAPSaturationMetrics._nonVolatileMemoryUtilization
+ _OBJC_IVAR_$_HAPSaturationMetrics._nonVolatileMemoryWriteCount
+ _OBJC_IVAR_$_HAPSaturationMetrics._nonVolatileMemoryWriteErrorCount
+ _OBJC_IVAR_$_HAPSaturationMetrics._peakCPUUtilization
+ _OBJC_IVAR_$_HAPSaturationMetrics._peakSystemMemoryUtilization
+ _OBJC_IVAR_$_HAPSaturationMetrics._processCriticalMemoryCount
+ _OBJC_IVAR_$_HAPSaturationMetrics._stackHighwaterCount
+ _OBJC_IVAR_$_HAPSaturationMetrics._stackOverflowCount
+ _OBJC_IVAR_$_HAPSaturationMetrics._systemMemoryPressureCount
+ _OBJC_IVAR_$_HAPSaturationMetrics._taskDeadlineMissCount
+ _OBJC_IVAR_$_HAPSaturationMetrics._totalTasksScheduledCount
+ _OBJC_IVAR_$_HAPSecuritySession._foreignPairVerifySession
+ _OBJC_IVAR_$_HAPSensorList._contributingSensor
+ _OBJC_IVAR_$_HAPSessionKeepAliveTransportTypeWrapper._value
+ _OBJC_IVAR_$_HAPStabilityMetrics._activeHardwareFaults
+ _OBJC_IVAR_$_HAPStabilityMetrics._expectedBootCount
+ _OBJC_IVAR_$_HAPStabilityMetrics._lastBootReason
+ _OBJC_IVAR_$_HAPStabilityMetrics._systemBootCount
+ _OBJC_IVAR_$_HAPStabilityMetrics._systemCrashCount
+ _OBJC_IVAR_$_HAPStabilityMetrics._systemHangCount
+ _OBJC_IVAR_$_HAPStabilityMetrics._systemUptime
+ _OBJC_IVAR_$_HAPStabilityMetricsBootReasonTypeWrapper._value
+ _OBJC_IVAR_$_HAPStabilityMetricsHardwareFaultTypeWrapper._value
+ _OBJC_IVAR_$_HAPTLVPreferredWiFiEntry._PSK
+ _OBJC_IVAR_$_HAPTLVPreferredWiFiEntry._SSID
+ _OBJC_IVAR_$_HAPTLVPreferredWiFiEntry._securityMode
+ _OBJC_IVAR_$_HAPTLVPreferredWiFiList._preferredWiFiList
+ _OBJC_IVAR_$_HAPTLVSelectedSessionKeepAliveConfigurationEntry._maximumInterval
+ _OBJC_IVAR_$_HAPTLVSelectedSessionKeepAliveConfigurationEntry._minimumInterval
+ _OBJC_IVAR_$_HAPTLVSelectedSessionKeepAliveConfigurationEntry._transportType
+ _OBJC_IVAR_$_HAPTLVSelectedSessionKeepAliveConfigurationList._entries
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointAddress._IPAddress
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointAddress._IPAddressVersion
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointAddress._port
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointEntry._endpointAddress
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointEntry._transportType
+ _OBJC_IVAR_$_HAPTLVSessionTransportEndpointList._entries
+ _OBJC_IVAR_$_HAPTLVSupportedSessionKeepAliveConfigurationEntry._maximumInterval
+ _OBJC_IVAR_$_HAPTLVSupportedSessionKeepAliveConfigurationEntry._minimumInterval
+ _OBJC_IVAR_$_HAPTLVSupportedSessionKeepAliveConfigurationEntry._minimumRange
+ _OBJC_IVAR_$_HAPTLVSupportedSessionKeepAliveConfigurationEntry._transportType
+ _OBJC_IVAR_$_HAPTLVSupportedSessionKeepAliveConfigurationList._entries
+ _OBJC_IVAR_$_HAPThermalMetrics._averageDeviceTemperature
+ _OBJC_IVAR_$_HAPThermalMetrics._maximumDeviceTemperature
+ _OBJC_IVAR_$_HAPThermalMetrics._minimumDeviceTemperature
+ _OBJC_IVAR_$_HAPThermalMetrics._temperatureLimitViolationCount
+ _OBJC_IVAR_$_HAPThermalMetrics._temperatureLimitViolationDuration
+ _OBJC_IVAR_$_HAPWebRTCOfferOptions._SFrameConfiguration
+ _OBJC_IVAR_$_HAPWiFiMetrics._beaconLostCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._beaconRxCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._beaconRxInterval
+ _OBJC_IVAR_$_HAPWiFiMetrics._bssid
+ _OBJC_IVAR_$_HAPWiFiMetrics._channelNumber
+ _OBJC_IVAR_$_HAPWiFiMetrics._connectionStatus
+ _OBJC_IVAR_$_HAPWiFiMetrics._disconnectionCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._disconnectionDuration
+ _OBJC_IVAR_$_HAPWiFiMetrics._gatewayIPv4Address
+ _OBJC_IVAR_$_HAPWiFiMetrics._gatewayIPv6Address
+ _OBJC_IVAR_$_HAPWiFiMetrics._gatewayMacAddress
+ _OBJC_IVAR_$_HAPWiFiMetrics._hwExceptionCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._ipAddressList
+ _OBJC_IVAR_$_HAPWiFiMetrics._packetMulticastRxCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._packetMulticastRxErrorCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._packetMulticastTxCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._packetMulticastTxErrorCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._packetUnicastRxCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._packetUnicastRxErrorCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._packetUnicastTxCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._packetUnicastTxErrorCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._rssi
+ _OBJC_IVAR_$_HAPWiFiMetrics._rxPacketCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._rxPacketErrorCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._subnetMask
+ _OBJC_IVAR_$_HAPWiFiMetrics._txPacketCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._txPacketErrorCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._wifiRestartCount
+ _OBJC_IVAR_$_HAPWiFiMetrics._wifiVersion
+ _OBJC_METACLASS_$_HAP2AccessoryAddressLists
+ _OBJC_METACLASS_$_HAP2AccessoryAddressResolverPipeline
+ _OBJC_METACLASS_$_HAP2AccessoryDNSResolver
+ _OBJC_METACLASS_$_HAP2AccessoryServerIPCacheData
+ _OBJC_METACLASS_$_HAP2BrowserResolverRegistry
+ _OBJC_METACLASS_$_HAP2CoAPRequestRacingLogEvent
+ _OBJC_METACLASS_$_HAP2DefaultAccessoryAddressResolverPipelineFactory
+ _OBJC_METACLASS_$_HAP2SessionKeepAliveConfiguration
+ _OBJC_METACLASS_$_HAP2SessionKeepAliveConfigurationEntry
+ _OBJC_METACLASS_$_HAP2SessionKeepAliveListener
+ _OBJC_METACLASS_$_HAP2SessionKeepAliveTransportState
+ _OBJC_METACLASS_$_HAPAVCStreamingControlCommandWrapper
+ _OBJC_METACLASS_$_HAPAVCStreamingControlRequest
+ _OBJC_METACLASS_$_HAPAVCStreamingControlResponse
+ _OBJC_METACLASS_$_HAPAVCStreamingControlStatusWrapper
+ _OBJC_METACLASS_$_HAPAVCViewerRegistrationOperationWrapper
+ _OBJC_METACLASS_$_HAPAccessoryCHMMetricsLogEvent
+ _OBJC_METACLASS_$_HAPAccessoryCHMRecoveryLogEvent
+ _OBJC_METACLASS_$_HAPBluetoothMetrics
+ _OBJC_METACLASS_$_HAPBootReasonsMetrics
+ _OBJC_METACLASS_$_HAPCHMMetrics
+ _OBJC_METACLASS_$_HAPConnectionHealthMonitor
+ _OBJC_METACLASS_$_HAPContributingSensor
+ _OBJC_METACLASS_$_HAPDefaultWorkQueueFactory
+ _OBJC_METACLASS_$_HAPErrorCountersMetrics
+ _OBJC_METACLASS_$_HAPErrorCountersMetricsEntry
+ _OBJC_METACLASS_$_HAPErrorEntry
+ _OBJC_METACLASS_$_HAPErrorStatus
+ _OBJC_METACLASS_$_HAPErrorStatusCodeWrapper
+ _OBJC_METACLASS_$_HAPHKSV3UploadLatencyMetrics
+ _OBJC_METACLASS_$_HAPIPAddressVersionWrapper
+ _OBJC_METACLASS_$_HAPMetricEventBluetoothVersionTypeWrapper
+ _OBJC_METACLASS_$_HAPMetricEventPowerSourcesBitmaskWrapper
+ _OBJC_METACLASS_$_HAPMetricEventPowerSourcesEnumWrapper
+ _OBJC_METACLASS_$_HAPMetricEventThreadFirstRestartConnectivityStateWrapper
+ _OBJC_METACLASS_$_HAPMetricEventWiFiFirstRestartConnectivityStateWrapper
+ _OBJC_METACLASS_$_HAPMetricEventWiFiVersionTypeWrapper
+ _OBJC_METACLASS_$_HAPNFCSharedCredentialFetch
+ _OBJC_METACLASS_$_HAPNFCTagContents
+ _OBJC_METACLASS_$_HAPPowerMetrics
+ _OBJC_METACLASS_$_HAPSaturationMetrics
+ _OBJC_METACLASS_$_HAPSensorList
+ _OBJC_METACLASS_$_HAPSessionKeepAliveTransportTypeWrapper
+ _OBJC_METACLASS_$_HAPStabilityMetrics
+ _OBJC_METACLASS_$_HAPStabilityMetricsBootReasonTypeWrapper
+ _OBJC_METACLASS_$_HAPStabilityMetricsHardwareFaultTypeWrapper
+ _OBJC_METACLASS_$_HAPTLVPreferredWiFiEntry
+ _OBJC_METACLASS_$_HAPTLVPreferredWiFiList
+ _OBJC_METACLASS_$_HAPTLVSelectedSessionKeepAliveConfigurationEntry
+ _OBJC_METACLASS_$_HAPTLVSelectedSessionKeepAliveConfigurationList
+ _OBJC_METACLASS_$_HAPTLVSessionTransportEndpointAddress
+ _OBJC_METACLASS_$_HAPTLVSessionTransportEndpointEntry
+ _OBJC_METACLASS_$_HAPTLVSessionTransportEndpointList
+ _OBJC_METACLASS_$_HAPTLVSupportedSessionKeepAliveConfigurationEntry
+ _OBJC_METACLASS_$_HAPTLVSupportedSessionKeepAliveConfigurationList
+ _OBJC_METACLASS_$_HAPThermalMetrics
+ _OBJC_METACLASS_$_HAPWiFiMetrics
+ __DATA_HAP2CoAPRequestRacingLogEvent
+ __DATA_HAPAccessoryCHMMetricsLogEvent
+ __DATA_HAPAccessoryCHMRecoveryLogEvent
+ __INSTANCE_METHODS_HAP2CoAPRequestRacingLogEvent
+ __INSTANCE_METHODS_HAPAccessoryCHMMetricsLogEvent
+ __INSTANCE_METHODS_HAPAccessoryCHMRecoveryLogEvent
+ __IVARS_HAP2CoAPRequestRacingLogEvent
+ __IVARS_HAPAccessoryCHMMetricsLogEvent
+ __IVARS_HAPAccessoryCHMRecoveryLogEvent
+ __METACLASS_DATA_HAP2CoAPRequestRacingLogEvent
+ __METACLASS_DATA_HAPAccessoryCHMMetricsLogEvent
+ __METACLASS_DATA_HAPAccessoryCHMRecoveryLogEvent
+ __OBJC_$_CATEGORY_NSData_$_HAP2AccessoryServerEncoding
+ __OBJC_$_CATEGORY_NSString_$_HAP2AccessoryServerEncoding
+ __OBJC_$_CLASS_METHODS_HAP2AccessoryDeviceIPAddress
+ __OBJC_$_CLASS_METHODS_HAP2AccessoryServerCoordinator(Test)
+ __OBJC_$_CLASS_METHODS_HAP2AccessoryServerDiscoveryHAPAccessoryInfo
+ __OBJC_$_CLASS_METHODS_HAP2AccessoryServerIPCacheData
+ __OBJC_$_CLASS_METHODS_HAP2SessionKeepAliveConfiguration
+ __OBJC_$_CLASS_METHODS_HAPAVCStreamingControlCommandWrapper
+ __OBJC_$_CLASS_METHODS_HAPAVCStreamingControlRequest
+ __OBJC_$_CLASS_METHODS_HAPAVCStreamingControlResponse
+ __OBJC_$_CLASS_METHODS_HAPAVCStreamingControlStatusWrapper
+ __OBJC_$_CLASS_METHODS_HAPAVCViewerRegistrationOperationWrapper
+ __OBJC_$_CLASS_METHODS_HAPBluetoothMetrics
+ __OBJC_$_CLASS_METHODS_HAPBootReasonsMetrics
+ __OBJC_$_CLASS_METHODS_HAPCHMMetrics
+ __OBJC_$_CLASS_METHODS_HAPCharacteristic(HAP2|MetadataValidation|HAPAccessoryServerHAP2Adapter|CoreBluetooth)
+ __OBJC_$_CLASS_METHODS_HAPConnectionHealthMonitor
+ __OBJC_$_CLASS_METHODS_HAPContributingSensor
+ __OBJC_$_CLASS_METHODS_HAPDefaultWorkQueueFactory
+ __OBJC_$_CLASS_METHODS_HAPErrorCountersMetrics
+ __OBJC_$_CLASS_METHODS_HAPErrorCountersMetricsEntry
+ __OBJC_$_CLASS_METHODS_HAPErrorEntry
+ __OBJC_$_CLASS_METHODS_HAPErrorStatus
+ __OBJC_$_CLASS_METHODS_HAPErrorStatusCodeWrapper
+ __OBJC_$_CLASS_METHODS_HAPHKSV3UploadLatencyMetrics
+ __OBJC_$_CLASS_METHODS_HAPIPAddressVersionWrapper
+ __OBJC_$_CLASS_METHODS_HAPMetricEventBluetoothVersionTypeWrapper
+ __OBJC_$_CLASS_METHODS_HAPMetricEventPowerSourcesBitmaskWrapper
+ __OBJC_$_CLASS_METHODS_HAPMetricEventPowerSourcesEnumWrapper
+ __OBJC_$_CLASS_METHODS_HAPMetricEventThreadFirstRestartConnectivityStateWrapper
+ __OBJC_$_CLASS_METHODS_HAPMetricEventWiFiFirstRestartConnectivityStateWrapper
+ __OBJC_$_CLASS_METHODS_HAPMetricEventWiFiVersionTypeWrapper
+ __OBJC_$_CLASS_METHODS_HAPNFCTagContents
+ __OBJC_$_CLASS_METHODS_HAPPowerMetrics
+ __OBJC_$_CLASS_METHODS_HAPSaturationMetrics
+ __OBJC_$_CLASS_METHODS_HAPSensorList
+ __OBJC_$_CLASS_METHODS_HAPService(HAP2|CoreBluetooth)
+ __OBJC_$_CLASS_METHODS_HAPSessionKeepAliveTransportTypeWrapper
+ __OBJC_$_CLASS_METHODS_HAPStabilityMetrics
+ __OBJC_$_CLASS_METHODS_HAPStabilityMetricsBootReasonTypeWrapper
+ __OBJC_$_CLASS_METHODS_HAPStabilityMetricsHardwareFaultTypeWrapper
+ __OBJC_$_CLASS_METHODS_HAPTLVPreferredWiFiEntry
+ __OBJC_$_CLASS_METHODS_HAPTLVPreferredWiFiList
+ __OBJC_$_CLASS_METHODS_HAPTLVSelectedSessionKeepAliveConfigurationEntry
+ __OBJC_$_CLASS_METHODS_HAPTLVSelectedSessionKeepAliveConfigurationList
+ __OBJC_$_CLASS_METHODS_HAPTLVSessionTransportEndpointAddress
+ __OBJC_$_CLASS_METHODS_HAPTLVSessionTransportEndpointEntry
+ __OBJC_$_CLASS_METHODS_HAPTLVSessionTransportEndpointList
+ __OBJC_$_CLASS_METHODS_HAPTLVSupportedSessionKeepAliveConfigurationEntry
+ __OBJC_$_CLASS_METHODS_HAPTLVSupportedSessionKeepAliveConfigurationList
+ __OBJC_$_CLASS_METHODS_HAPThermalMetrics
+ __OBJC_$_CLASS_METHODS_HAPWiFiMetrics
+ __OBJC_$_CLASS_METHODS_NSData(HAP2AccessoryServerEncoding|HAPTLVHelpers)
+ __OBJC_$_CLASS_METHODS_NSString(HAP2AccessoryServerEncoding|HAPTLVHelpers|HAPAdditions)
+ __OBJC_$_CLASS_PROP_LIST_HAP2CoAPIOThread
+ __OBJC_$_CLASS_PROP_LIST_HAPDefaultWorkQueueFactory
+ __OBJC_$_INSTANCE_METHODS_HAP2AccessoryAddressLists
+ __OBJC_$_INSTANCE_METHODS_HAP2AccessoryAddressResolverPipeline
+ __OBJC_$_INSTANCE_METHODS_HAP2AccessoryDNSResolver
+ __OBJC_$_INSTANCE_METHODS_HAP2AccessoryServer(Test|Paired|PairedInternal|Unpaired)
+ __OBJC_$_INSTANCE_METHODS_HAP2AccessoryServerBrowser(Test)
+ __OBJC_$_INSTANCE_METHODS_HAP2AccessoryServerCoordinator(Test)
+ __OBJC_$_INSTANCE_METHODS_HAP2AccessoryServerIPCacheData
+ __OBJC_$_INSTANCE_METHODS_HAP2BrowserResolverRegistry(Test)
+ __OBJC_$_INSTANCE_METHODS_HAP2DefaultAccessoryAddressResolverPipelineFactory
+ __OBJC_$_INSTANCE_METHODS_HAP2SessionKeepAliveConfigurationEntry
+ __OBJC_$_INSTANCE_METHODS_HAP2SessionKeepAliveListener
+ __OBJC_$_INSTANCE_METHODS_HAP2SessionKeepAliveTransportState
+ __OBJC_$_INSTANCE_METHODS_HAPAVCStreamingControlCommandWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPAVCStreamingControlRequest
+ __OBJC_$_INSTANCE_METHODS_HAPAVCStreamingControlResponse
+ __OBJC_$_INSTANCE_METHODS_HAPAVCStreamingControlStatusWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPAVCViewerRegistrationOperationWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPBluetoothMetrics
+ __OBJC_$_INSTANCE_METHODS_HAPBootReasonsMetrics
+ __OBJC_$_INSTANCE_METHODS_HAPCHMMetrics
+ __OBJC_$_INSTANCE_METHODS_HAPCharacteristic(HAP2|MetadataValidation|HAPAccessoryServerHAP2Adapter|CoreBluetooth)
+ __OBJC_$_INSTANCE_METHODS_HAPCharacteristicWriteRequestTuple(HAP2|HAPAccessoryServerHAP2Adapter)
+ __OBJC_$_INSTANCE_METHODS_HAPConnectionHealthMonitor
+ __OBJC_$_INSTANCE_METHODS_HAPContributingSensor
+ __OBJC_$_INSTANCE_METHODS_HAPDefaultWorkQueueFactory
+ __OBJC_$_INSTANCE_METHODS_HAPErrorCountersMetrics
+ __OBJC_$_INSTANCE_METHODS_HAPErrorCountersMetricsEntry
+ __OBJC_$_INSTANCE_METHODS_HAPErrorEntry
+ __OBJC_$_INSTANCE_METHODS_HAPErrorStatus
+ __OBJC_$_INSTANCE_METHODS_HAPErrorStatusCodeWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPHKSV3UploadLatencyMetrics
+ __OBJC_$_INSTANCE_METHODS_HAPIPAddressVersionWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPMetricEventBluetoothVersionTypeWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPMetricEventPowerSourcesBitmaskWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPMetricEventPowerSourcesEnumWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPMetricEventThreadFirstRestartConnectivityStateWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPMetricEventWiFiFirstRestartConnectivityStateWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPMetricEventWiFiVersionTypeWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPNFCSharedCredentialFetch
+ __OBJC_$_INSTANCE_METHODS_HAPNFCTagContents
+ __OBJC_$_INSTANCE_METHODS_HAPPowerMetrics
+ __OBJC_$_INSTANCE_METHODS_HAPSaturationMetrics
+ __OBJC_$_INSTANCE_METHODS_HAPSensorList
+ __OBJC_$_INSTANCE_METHODS_HAPService(HAP2|CoreBluetooth)
+ __OBJC_$_INSTANCE_METHODS_HAPSessionKeepAliveTransportTypeWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPStabilityMetrics
+ __OBJC_$_INSTANCE_METHODS_HAPStabilityMetricsBootReasonTypeWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPStabilityMetricsHardwareFaultTypeWrapper
+ __OBJC_$_INSTANCE_METHODS_HAPTLVPreferredWiFiEntry
+ __OBJC_$_INSTANCE_METHODS_HAPTLVPreferredWiFiList
+ __OBJC_$_INSTANCE_METHODS_HAPTLVSelectedSessionKeepAliveConfigurationEntry
+ __OBJC_$_INSTANCE_METHODS_HAPTLVSelectedSessionKeepAliveConfigurationList
+ __OBJC_$_INSTANCE_METHODS_HAPTLVSessionTransportEndpointAddress
+ __OBJC_$_INSTANCE_METHODS_HAPTLVSessionTransportEndpointEntry
+ __OBJC_$_INSTANCE_METHODS_HAPTLVSessionTransportEndpointList
+ __OBJC_$_INSTANCE_METHODS_HAPTLVSupportedSessionKeepAliveConfigurationEntry
+ __OBJC_$_INSTANCE_METHODS_HAPTLVSupportedSessionKeepAliveConfigurationList
+ __OBJC_$_INSTANCE_METHODS_HAPThermalMetrics
+ __OBJC_$_INSTANCE_METHODS_HAPWiFiMetrics
+ __OBJC_$_INSTANCE_METHODS_NSData(HAP2AccessoryServerEncoding|HAPTLVHelpers)
+ __OBJC_$_INSTANCE_METHODS_NSString(HAP2AccessoryServerEncoding|HAPTLVHelpers|HAPAdditions)
+ __OBJC_$_INSTANCE_VARIABLES_HAP2AccessoryAddressLists
+ __OBJC_$_INSTANCE_VARIABLES_HAP2AccessoryAddressResolverPipeline
+ __OBJC_$_INSTANCE_VARIABLES_HAP2AccessoryDNSResolver
+ __OBJC_$_INSTANCE_VARIABLES_HAP2AccessoryServerIPCacheData
+ __OBJC_$_INSTANCE_VARIABLES_HAP2BrowserResolverRegistry
+ __OBJC_$_INSTANCE_VARIABLES_HAP2SessionKeepAliveConfigurationEntry
+ __OBJC_$_INSTANCE_VARIABLES_HAP2SessionKeepAliveListener
+ __OBJC_$_INSTANCE_VARIABLES_HAP2SessionKeepAliveTransportState
+ __OBJC_$_INSTANCE_VARIABLES_HAPAVCStreamingControlCommandWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPAVCStreamingControlRequest
+ __OBJC_$_INSTANCE_VARIABLES_HAPAVCStreamingControlResponse
+ __OBJC_$_INSTANCE_VARIABLES_HAPAVCStreamingControlStatusWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPAVCViewerRegistrationOperationWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPBluetoothMetrics
+ __OBJC_$_INSTANCE_VARIABLES_HAPBootReasonsMetrics
+ __OBJC_$_INSTANCE_VARIABLES_HAPCHMMetrics
+ __OBJC_$_INSTANCE_VARIABLES_HAPConnectionHealthMonitor
+ __OBJC_$_INSTANCE_VARIABLES_HAPContributingSensor
+ __OBJC_$_INSTANCE_VARIABLES_HAPErrorCountersMetrics
+ __OBJC_$_INSTANCE_VARIABLES_HAPErrorCountersMetricsEntry
+ __OBJC_$_INSTANCE_VARIABLES_HAPErrorEntry
+ __OBJC_$_INSTANCE_VARIABLES_HAPErrorStatus
+ __OBJC_$_INSTANCE_VARIABLES_HAPErrorStatusCodeWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPHKSV3UploadLatencyMetrics
+ __OBJC_$_INSTANCE_VARIABLES_HAPIPAddressVersionWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPMetricEventBluetoothVersionTypeWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPMetricEventPowerSourcesBitmaskWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPMetricEventPowerSourcesEnumWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPMetricEventThreadFirstRestartConnectivityStateWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPMetricEventWiFiFirstRestartConnectivityStateWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPMetricEventWiFiVersionTypeWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPNFCSharedCredentialFetch
+ __OBJC_$_INSTANCE_VARIABLES_HAPNFCTagContents
+ __OBJC_$_INSTANCE_VARIABLES_HAPPowerMetrics
+ __OBJC_$_INSTANCE_VARIABLES_HAPSaturationMetrics
+ __OBJC_$_INSTANCE_VARIABLES_HAPSensorList
+ __OBJC_$_INSTANCE_VARIABLES_HAPSessionKeepAliveTransportTypeWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPStabilityMetrics
+ __OBJC_$_INSTANCE_VARIABLES_HAPStabilityMetricsBootReasonTypeWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPStabilityMetricsHardwareFaultTypeWrapper
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVPreferredWiFiEntry
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVPreferredWiFiList
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVSelectedSessionKeepAliveConfigurationEntry
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVSelectedSessionKeepAliveConfigurationList
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVSessionTransportEndpointAddress
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVSessionTransportEndpointEntry
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVSessionTransportEndpointList
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVSupportedSessionKeepAliveConfigurationEntry
+ __OBJC_$_INSTANCE_VARIABLES_HAPTLVSupportedSessionKeepAliveConfigurationList
+ __OBJC_$_INSTANCE_VARIABLES_HAPThermalMetrics
+ __OBJC_$_INSTANCE_VARIABLES_HAPWiFiMetrics
+ __OBJC_$_PROP_LIST_HAP2AccessoryAddressLists
+ __OBJC_$_PROP_LIST_HAP2AccessoryAddressResolverPipeline
+ __OBJC_$_PROP_LIST_HAP2AccessoryDNSResolver
+ __OBJC_$_PROP_LIST_HAP2AccessoryDNSResolverPrivate
+ __OBJC_$_PROP_LIST_HAP2AccessoryServerIPCacheData
+ __OBJC_$_PROP_LIST_HAP2BrowserResolverRegistry
+ __OBJC_$_PROP_LIST_HAP2DefaultAccessoryAddressResolverPipelineFactory
+ __OBJC_$_PROP_LIST_HAP2PairedAccessoryServerPrivate
+ __OBJC_$_PROP_LIST_HAP2SessionKeepAliveConfigurationEntry
+ __OBJC_$_PROP_LIST_HAP2SessionKeepAliveListener
+ __OBJC_$_PROP_LIST_HAP2SessionKeepAliveTransportState
+ __OBJC_$_PROP_LIST_HAPAVCStreamingControlCommandWrapper
+ __OBJC_$_PROP_LIST_HAPAVCStreamingControlRequest
+ __OBJC_$_PROP_LIST_HAPAVCStreamingControlResponse
+ __OBJC_$_PROP_LIST_HAPAVCStreamingControlStatusWrapper
+ __OBJC_$_PROP_LIST_HAPAVCViewerRegistrationOperationWrapper
+ __OBJC_$_PROP_LIST_HAPBluetoothMetrics
+ __OBJC_$_PROP_LIST_HAPBootReasonsMetrics
+ __OBJC_$_PROP_LIST_HAPCHMMetrics
+ __OBJC_$_PROP_LIST_HAPConnectionHealthMonitor
+ __OBJC_$_PROP_LIST_HAPContributingSensor
+ __OBJC_$_PROP_LIST_HAPDefaultWorkQueueFactory
+ __OBJC_$_PROP_LIST_HAPErrorCountersMetrics
+ __OBJC_$_PROP_LIST_HAPErrorCountersMetricsEntry
+ __OBJC_$_PROP_LIST_HAPErrorEntry
+ __OBJC_$_PROP_LIST_HAPErrorStatus
+ __OBJC_$_PROP_LIST_HAPErrorStatusCodeWrapper
+ __OBJC_$_PROP_LIST_HAPHKSV3UploadLatencyMetrics
+ __OBJC_$_PROP_LIST_HAPIPAddressVersionWrapper
+ __OBJC_$_PROP_LIST_HAPMetricEventBluetoothVersionTypeWrapper
+ __OBJC_$_PROP_LIST_HAPMetricEventPowerSourcesBitmaskWrapper
+ __OBJC_$_PROP_LIST_HAPMetricEventPowerSourcesEnumWrapper
+ __OBJC_$_PROP_LIST_HAPMetricEventThreadFirstRestartConnectivityStateWrapper
+ __OBJC_$_PROP_LIST_HAPMetricEventWiFiFirstRestartConnectivityStateWrapper
+ __OBJC_$_PROP_LIST_HAPMetricEventWiFiVersionTypeWrapper
+ __OBJC_$_PROP_LIST_HAPNFCReaderSessionProtocol
+ __OBJC_$_PROP_LIST_HAPNFCSharedCredentialFetch
+ __OBJC_$_PROP_LIST_HAPNFCTagContents
+ __OBJC_$_PROP_LIST_HAPPowerMetrics
+ __OBJC_$_PROP_LIST_HAPSaturationMetrics
+ __OBJC_$_PROP_LIST_HAPSensorList
+ __OBJC_$_PROP_LIST_HAPSessionKeepAliveTransportTypeWrapper
+ __OBJC_$_PROP_LIST_HAPStabilityMetrics
+ __OBJC_$_PROP_LIST_HAPStabilityMetricsBootReasonTypeWrapper
+ __OBJC_$_PROP_LIST_HAPStabilityMetricsHardwareFaultTypeWrapper
+ __OBJC_$_PROP_LIST_HAPTLVPreferredWiFiEntry
+ __OBJC_$_PROP_LIST_HAPTLVPreferredWiFiList
+ __OBJC_$_PROP_LIST_HAPTLVSelectedSessionKeepAliveConfigurationEntry
+ __OBJC_$_PROP_LIST_HAPTLVSelectedSessionKeepAliveConfigurationList
+ __OBJC_$_PROP_LIST_HAPTLVSessionTransportEndpointAddress
+ __OBJC_$_PROP_LIST_HAPTLVSessionTransportEndpointEntry
+ __OBJC_$_PROP_LIST_HAPTLVSessionTransportEndpointList
+ __OBJC_$_PROP_LIST_HAPTLVSupportedSessionKeepAliveConfigurationEntry
+ __OBJC_$_PROP_LIST_HAPTLVSupportedSessionKeepAliveConfigurationList
+ __OBJC_$_PROP_LIST_HAPThermalMetrics
+ __OBJC_$_PROP_LIST_HAPWiFiMetrics
+ __OBJC_$_PROP_LIST_NSData_$_HAP2AccessoryServerEncoding
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_HAP2AccessoryAddressResolverPipelineFactory
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_HAP2AccessoryDNSResolver
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_HAP2AccessoryDNSResolverCacheSubscriber
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_HAP2AccessoryDNSResolverDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_HAP2AccessoryDNSResolverPrivate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_HAPNFCReaderSessionProtocol
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_HAPWorkQueueFactory
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_HAP2AccessoryServerSecureTransportDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_HAP2AccessoryServerTransportDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_HAP2AccessoryAddressResolverPipelineFactory
+ __OBJC_$_PROTOCOL_METHOD_TYPES_HAP2AccessoryDNSResolver
+ __OBJC_$_PROTOCOL_METHOD_TYPES_HAP2AccessoryDNSResolverCacheSubscriber
+ __OBJC_$_PROTOCOL_METHOD_TYPES_HAP2AccessoryDNSResolverDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_HAP2AccessoryDNSResolverPrivate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_HAPNFCReaderSessionProtocol
+ __OBJC_$_PROTOCOL_METHOD_TYPES_HAPWorkQueueFactory
+ __OBJC_$_PROTOCOL_REFS_HAP2AccessoryAddressResolverPipelineFactory
+ __OBJC_$_PROTOCOL_REFS_HAP2AccessoryDNSResolver
+ __OBJC_$_PROTOCOL_REFS_HAP2AccessoryDNSResolverCacheSubscriber
+ __OBJC_$_PROTOCOL_REFS_HAP2AccessoryDNSResolverDelegate
+ __OBJC_$_PROTOCOL_REFS_HAP2AccessoryDNSResolverPrivate
+ __OBJC_$_PROTOCOL_REFS_HAPNFCReaderSessionProtocol
+ __OBJC_$_PROTOCOL_REFS_HAPWorkQueueFactory
+ __OBJC_CATEGORY_PROTOCOLS_$_NSData_$_HAP2AccessoryServerEncoding
+ __OBJC_CATEGORY_PROTOCOLS_$_NSString_$_HAP2AccessoryServerEncoding
+ __OBJC_CLASS_PROTOCOLS_$_HAP2AccessoryDNSResolver
+ __OBJC_CLASS_PROTOCOLS_$_HAP2AccessoryDeviceIPAddress
+ __OBJC_CLASS_PROTOCOLS_$_HAP2AccessoryServer(Test|Paired|PairedInternal|Unpaired)
+ __OBJC_CLASS_PROTOCOLS_$_HAP2DefaultAccessoryAddressResolverPipelineFactory
+ __OBJC_CLASS_PROTOCOLS_$_HAP2SessionKeepAliveListener
+ __OBJC_CLASS_PROTOCOLS_$_HAPAVCStreamingControlCommandWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPAVCStreamingControlRequest
+ __OBJC_CLASS_PROTOCOLS_$_HAPAVCStreamingControlResponse
+ __OBJC_CLASS_PROTOCOLS_$_HAPAVCStreamingControlStatusWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPAVCViewerRegistrationOperationWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPBluetoothMetrics
+ __OBJC_CLASS_PROTOCOLS_$_HAPBootReasonsMetrics
+ __OBJC_CLASS_PROTOCOLS_$_HAPCHMMetrics
+ __OBJC_CLASS_PROTOCOLS_$_HAPCharacteristic(HAP2|MetadataValidation|HAPAccessoryServerHAP2Adapter|CoreBluetooth)
+ __OBJC_CLASS_PROTOCOLS_$_HAPCharacteristicWriteRequestTuple(HAP2|HAPAccessoryServerHAP2Adapter)
+ __OBJC_CLASS_PROTOCOLS_$_HAPConnectionHealthMonitor
+ __OBJC_CLASS_PROTOCOLS_$_HAPContributingSensor
+ __OBJC_CLASS_PROTOCOLS_$_HAPDefaultWorkQueueFactory
+ __OBJC_CLASS_PROTOCOLS_$_HAPErrorCountersMetrics
+ __OBJC_CLASS_PROTOCOLS_$_HAPErrorCountersMetricsEntry
+ __OBJC_CLASS_PROTOCOLS_$_HAPErrorEntry
+ __OBJC_CLASS_PROTOCOLS_$_HAPErrorStatus
+ __OBJC_CLASS_PROTOCOLS_$_HAPErrorStatusCodeWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPHKSV3UploadLatencyMetrics
+ __OBJC_CLASS_PROTOCOLS_$_HAPIPAddressVersionWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPMetricEventBluetoothVersionTypeWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPMetricEventPowerSourcesBitmaskWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPMetricEventPowerSourcesEnumWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPMetricEventThreadFirstRestartConnectivityStateWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPMetricEventWiFiFirstRestartConnectivityStateWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPMetricEventWiFiVersionTypeWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPPowerMetrics
+ __OBJC_CLASS_PROTOCOLS_$_HAPSaturationMetrics
+ __OBJC_CLASS_PROTOCOLS_$_HAPSensorList
+ __OBJC_CLASS_PROTOCOLS_$_HAPService(HAP2|CoreBluetooth)
+ __OBJC_CLASS_PROTOCOLS_$_HAPSessionKeepAliveTransportTypeWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPStabilityMetrics
+ __OBJC_CLASS_PROTOCOLS_$_HAPStabilityMetricsBootReasonTypeWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPStabilityMetricsHardwareFaultTypeWrapper
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVPreferredWiFiEntry
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVPreferredWiFiList
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVSelectedSessionKeepAliveConfigurationEntry
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVSelectedSessionKeepAliveConfigurationList
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVSessionTransportEndpointAddress
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVSessionTransportEndpointEntry
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVSessionTransportEndpointList
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVSupportedSessionKeepAliveConfigurationEntry
+ __OBJC_CLASS_PROTOCOLS_$_HAPTLVSupportedSessionKeepAliveConfigurationList
+ __OBJC_CLASS_PROTOCOLS_$_HAPThermalMetrics
+ __OBJC_CLASS_PROTOCOLS_$_HAPWiFiMetrics
+ __OBJC_CLASS_RO_$_HAP2AccessoryAddressLists
+ __OBJC_CLASS_RO_$_HAP2AccessoryAddressResolverPipeline
+ __OBJC_CLASS_RO_$_HAP2AccessoryDNSResolver
+ __OBJC_CLASS_RO_$_HAP2AccessoryServerIPCacheData
+ __OBJC_CLASS_RO_$_HAP2BrowserResolverRegistry
+ __OBJC_CLASS_RO_$_HAP2DefaultAccessoryAddressResolverPipelineFactory
+ __OBJC_CLASS_RO_$_HAP2SessionKeepAliveConfiguration
+ __OBJC_CLASS_RO_$_HAP2SessionKeepAliveConfigurationEntry
+ __OBJC_CLASS_RO_$_HAP2SessionKeepAliveListener
+ __OBJC_CLASS_RO_$_HAP2SessionKeepAliveTransportState
+ __OBJC_CLASS_RO_$_HAPAVCStreamingControlCommandWrapper
+ __OBJC_CLASS_RO_$_HAPAVCStreamingControlRequest
+ __OBJC_CLASS_RO_$_HAPAVCStreamingControlResponse
+ __OBJC_CLASS_RO_$_HAPAVCStreamingControlStatusWrapper
+ __OBJC_CLASS_RO_$_HAPAVCViewerRegistrationOperationWrapper
+ __OBJC_CLASS_RO_$_HAPBluetoothMetrics
+ __OBJC_CLASS_RO_$_HAPBootReasonsMetrics
+ __OBJC_CLASS_RO_$_HAPCHMMetrics
+ __OBJC_CLASS_RO_$_HAPConnectionHealthMonitor
+ __OBJC_CLASS_RO_$_HAPContributingSensor
+ __OBJC_CLASS_RO_$_HAPDefaultWorkQueueFactory
+ __OBJC_CLASS_RO_$_HAPErrorCountersMetrics
+ __OBJC_CLASS_RO_$_HAPErrorCountersMetricsEntry
+ __OBJC_CLASS_RO_$_HAPErrorEntry
+ __OBJC_CLASS_RO_$_HAPErrorStatus
+ __OBJC_CLASS_RO_$_HAPErrorStatusCodeWrapper
+ __OBJC_CLASS_RO_$_HAPHKSV3UploadLatencyMetrics
+ __OBJC_CLASS_RO_$_HAPIPAddressVersionWrapper
+ __OBJC_CLASS_RO_$_HAPMetricEventBluetoothVersionTypeWrapper
+ __OBJC_CLASS_RO_$_HAPMetricEventPowerSourcesBitmaskWrapper
+ __OBJC_CLASS_RO_$_HAPMetricEventPowerSourcesEnumWrapper
+ __OBJC_CLASS_RO_$_HAPMetricEventThreadFirstRestartConnectivityStateWrapper
+ __OBJC_CLASS_RO_$_HAPMetricEventWiFiFirstRestartConnectivityStateWrapper
+ __OBJC_CLASS_RO_$_HAPMetricEventWiFiVersionTypeWrapper
+ __OBJC_CLASS_RO_$_HAPNFCSharedCredentialFetch
+ __OBJC_CLASS_RO_$_HAPNFCTagContents
+ __OBJC_CLASS_RO_$_HAPPowerMetrics
+ __OBJC_CLASS_RO_$_HAPSaturationMetrics
+ __OBJC_CLASS_RO_$_HAPSensorList
+ __OBJC_CLASS_RO_$_HAPSessionKeepAliveTransportTypeWrapper
+ __OBJC_CLASS_RO_$_HAPStabilityMetrics
+ __OBJC_CLASS_RO_$_HAPStabilityMetricsBootReasonTypeWrapper
+ __OBJC_CLASS_RO_$_HAPStabilityMetricsHardwareFaultTypeWrapper
+ __OBJC_CLASS_RO_$_HAPTLVPreferredWiFiEntry
+ __OBJC_CLASS_RO_$_HAPTLVPreferredWiFiList
+ __OBJC_CLASS_RO_$_HAPTLVSelectedSessionKeepAliveConfigurationEntry
+ __OBJC_CLASS_RO_$_HAPTLVSelectedSessionKeepAliveConfigurationList
+ __OBJC_CLASS_RO_$_HAPTLVSessionTransportEndpointAddress
+ __OBJC_CLASS_RO_$_HAPTLVSessionTransportEndpointEntry
+ __OBJC_CLASS_RO_$_HAPTLVSessionTransportEndpointList
+ __OBJC_CLASS_RO_$_HAPTLVSupportedSessionKeepAliveConfigurationEntry
+ __OBJC_CLASS_RO_$_HAPTLVSupportedSessionKeepAliveConfigurationList
+ __OBJC_CLASS_RO_$_HAPThermalMetrics
+ __OBJC_CLASS_RO_$_HAPWiFiMetrics
+ __OBJC_LABEL_PROTOCOL_$_HAP2AccessoryAddressResolverPipelineFactory
+ __OBJC_LABEL_PROTOCOL_$_HAP2AccessoryDNSResolver
+ __OBJC_LABEL_PROTOCOL_$_HAP2AccessoryDNSResolverCacheSubscriber
+ __OBJC_LABEL_PROTOCOL_$_HAP2AccessoryDNSResolverDelegate
+ __OBJC_LABEL_PROTOCOL_$_HAP2AccessoryDNSResolverPrivate
+ __OBJC_LABEL_PROTOCOL_$_HAPNFCReaderSessionProtocol
+ __OBJC_LABEL_PROTOCOL_$_HAPWorkQueueFactory
+ __OBJC_METACLASS_RO_$_HAP2AccessoryAddressLists
+ __OBJC_METACLASS_RO_$_HAP2AccessoryAddressResolverPipeline
+ __OBJC_METACLASS_RO_$_HAP2AccessoryDNSResolver
+ __OBJC_METACLASS_RO_$_HAP2AccessoryServerIPCacheData
+ __OBJC_METACLASS_RO_$_HAP2BrowserResolverRegistry
+ __OBJC_METACLASS_RO_$_HAP2DefaultAccessoryAddressResolverPipelineFactory
+ __OBJC_METACLASS_RO_$_HAP2SessionKeepAliveConfiguration
+ __OBJC_METACLASS_RO_$_HAP2SessionKeepAliveConfigurationEntry
+ __OBJC_METACLASS_RO_$_HAP2SessionKeepAliveListener
+ __OBJC_METACLASS_RO_$_HAP2SessionKeepAliveTransportState
+ __OBJC_METACLASS_RO_$_HAPAVCStreamingControlCommandWrapper
+ __OBJC_METACLASS_RO_$_HAPAVCStreamingControlRequest
+ __OBJC_METACLASS_RO_$_HAPAVCStreamingControlResponse
+ __OBJC_METACLASS_RO_$_HAPAVCStreamingControlStatusWrapper
+ __OBJC_METACLASS_RO_$_HAPAVCViewerRegistrationOperationWrapper
+ __OBJC_METACLASS_RO_$_HAPBluetoothMetrics
+ __OBJC_METACLASS_RO_$_HAPBootReasonsMetrics
+ __OBJC_METACLASS_RO_$_HAPCHMMetrics
+ __OBJC_METACLASS_RO_$_HAPConnectionHealthMonitor
+ __OBJC_METACLASS_RO_$_HAPContributingSensor
+ __OBJC_METACLASS_RO_$_HAPDefaultWorkQueueFactory
+ __OBJC_METACLASS_RO_$_HAPErrorCountersMetrics
+ __OBJC_METACLASS_RO_$_HAPErrorCountersMetricsEntry
+ __OBJC_METACLASS_RO_$_HAPErrorEntry
+ __OBJC_METACLASS_RO_$_HAPErrorStatus
+ __OBJC_METACLASS_RO_$_HAPErrorStatusCodeWrapper
+ __OBJC_METACLASS_RO_$_HAPHKSV3UploadLatencyMetrics
+ __OBJC_METACLASS_RO_$_HAPIPAddressVersionWrapper
+ __OBJC_METACLASS_RO_$_HAPMetricEventBluetoothVersionTypeWrapper
+ __OBJC_METACLASS_RO_$_HAPMetricEventPowerSourcesBitmaskWrapper
+ __OBJC_METACLASS_RO_$_HAPMetricEventPowerSourcesEnumWrapper
+ __OBJC_METACLASS_RO_$_HAPMetricEventThreadFirstRestartConnectivityStateWrapper
+ __OBJC_METACLASS_RO_$_HAPMetricEventWiFiFirstRestartConnectivityStateWrapper
+ __OBJC_METACLASS_RO_$_HAPMetricEventWiFiVersionTypeWrapper
+ __OBJC_METACLASS_RO_$_HAPNFCSharedCredentialFetch
+ __OBJC_METACLASS_RO_$_HAPNFCTagContents
+ __OBJC_METACLASS_RO_$_HAPPowerMetrics
+ __OBJC_METACLASS_RO_$_HAPSaturationMetrics
+ __OBJC_METACLASS_RO_$_HAPSensorList
+ __OBJC_METACLASS_RO_$_HAPSessionKeepAliveTransportTypeWrapper
+ __OBJC_METACLASS_RO_$_HAPStabilityMetrics
+ __OBJC_METACLASS_RO_$_HAPStabilityMetricsBootReasonTypeWrapper
+ __OBJC_METACLASS_RO_$_HAPStabilityMetricsHardwareFaultTypeWrapper
+ __OBJC_METACLASS_RO_$_HAPTLVPreferredWiFiEntry
+ __OBJC_METACLASS_RO_$_HAPTLVPreferredWiFiList
+ __OBJC_METACLASS_RO_$_HAPTLVSelectedSessionKeepAliveConfigurationEntry
+ __OBJC_METACLASS_RO_$_HAPTLVSelectedSessionKeepAliveConfigurationList
+ __OBJC_METACLASS_RO_$_HAPTLVSessionTransportEndpointAddress
+ __OBJC_METACLASS_RO_$_HAPTLVSessionTransportEndpointEntry
+ __OBJC_METACLASS_RO_$_HAPTLVSessionTransportEndpointList
+ __OBJC_METACLASS_RO_$_HAPTLVSupportedSessionKeepAliveConfigurationEntry
+ __OBJC_METACLASS_RO_$_HAPTLVSupportedSessionKeepAliveConfigurationList
+ __OBJC_METACLASS_RO_$_HAPThermalMetrics
+ __OBJC_METACLASS_RO_$_HAPWiFiMetrics
+ __OBJC_PROTOCOL_$_HAP2AccessoryAddressResolverPipelineFactory
+ __OBJC_PROTOCOL_$_HAP2AccessoryDNSResolver
+ __OBJC_PROTOCOL_$_HAP2AccessoryDNSResolverCacheSubscriber
+ __OBJC_PROTOCOL_$_HAP2AccessoryDNSResolverDelegate
+ __OBJC_PROTOCOL_$_HAP2AccessoryDNSResolverPrivate
+ __OBJC_PROTOCOL_$_HAPNFCReaderSessionProtocol
+ __OBJC_PROTOCOL_$_HAPWorkQueueFactory
+ __OBJC_PROTOCOL_REFERENCE_$_HAP2AccessoryDNSResolverPrivate
+ __PROPERTIES_HAP2CoAPRequestRacingLogEvent
+ __PROPERTIES_HAPAccessoryCHMMetricsLogEvent
+ __PROPERTIES_HAPAccessoryCHMRecoveryLogEvent
+ __PROTOCOLS_HAPAccessoryCHMMetricsLogEvent
+ __PROTOCOLS_HAPAccessoryCHMRecoveryLogEvent
+ __ZL10_cacheLock
+ __ZL11_cacheValid
+ __ZL11_eventQueue
+ __ZL11_generation
+ __ZL19_sharedThreadClient
+ __ZL20_eventQueueOnceToken
+ __ZL22_cachedMeshLocalPrefix
+ __ZL22_sharedClientOnceToken
+ __ZL24_lastInstalledNCPHandler
+ __ZL30_lastInstalledPreferredHandler
+ __ZNK6CtrXPC5Event7getNameEv
+ __ZdlPv
+ __ZnwmSt19__type_descriptor_t
+ ___101-[HAP2AccessoryServerSecureTransportBase transport:pairVerifyDidFailOnIPAddress:transportType:error:]_block_invoke
+ ___107-[HAP2AccessoryServerTransportCoAP _sendRacingRequest:path:method:messageID:primaryClient:secondaryClient:]_block_invoke
+ ___110-[HAPAccessoryServerNFC pairSetupSession:didReceiveThreadNetworkConfigurationTLVRequestWithCompletionHandler:]_block_invoke_3
+ ___139-[HAP2AccessoryServerTransportCoAP _executeRacingWithRequest:path:method:messageID:primaryClient:secondaryClient:failoverTimeout:rttStats:]_block_invoke
+ ___139-[HAP2AccessoryServerTransportCoAP _executeRacingWithRequest:path:method:messageID:primaryClient:secondaryClient:failoverTimeout:rttStats:]_block_invoke_2
+ ___143-[HAP2DefaultAccessoryAddressResolverPipelineFactory createResolverWithServiceName:serviceType:serviceDomain:queue:updateHandler:errorHandler:]_block_invoke
+ ___145-[HAP2AccessoryServer(PairedInternal) keepAliveListener:didMissHeartbeatOnTransport:expectedInterval:timeSinceLastHeartbeat:allTransportsMissed:]_block_invoke
+ ___145-[HAP2AccessoryServer(PairedInternal) keepAliveListener:didMissHeartbeatOnTransport:expectedInterval:timeSinceLastHeartbeat:allTransportsMissed:]_block_invoke_2
+ ___24-[HAP2CoAPIOThread main]_block_invoke
+ ___36+[HAP2ThreadNetworkUtil _eventQueue]_block_invoke
+ ___36-[HAP2SessionKeepAliveListener stop]_block_invoke
+ ___37-[HAP2AccessoryServerBrowser ipCache]_block_invoke
+ ___37-[HAP2SessionKeepAliveListener start]_block_invoke
+ ___39-[HAP2AccessoryDNSResolver serviceName]_block_invoke
+ ___40-[HAP2AccessoryDNSResolver stopPipeline]_block_invoke
+ ___41-[HAP2AccessoryDNSResolver becameEmptyAt]_block_invoke
+ ___41-[HAP2AccessoryDNSResolver startPipeline]_block_invoke
+ ___41-[HAP2AccessoryServerBrowser currentPTRs]_block_invoke
+ ___41-[HAP2AccessoryServerBrowser setIPCache:]_block_invoke
+ ___41-[HAP2CoAPClient _exchangeLocalCloseQoS:]_block_invoke
+ ___42-[HAP2CoAPClient _didDisconnectWithError:]_block_invoke
+ ___42-[HAP2CoAPClient sendProbeWithCompletion:]_block_invoke
+ ___42-[HAP2CoAPClient sendProbeWithCompletion:]_block_invoke_2
+ ___42-[HAP2CoAPClient sendProbeWithCompletion:]_block_invoke_3
+ ___43+[HAPDefaultWorkQueueFactory sharedFactory]_block_invoke
+ ___43-[HAP2AccessoryDNSResolver attachDelegate:]_block_invoke
+ ___43-[HAP2AccessoryDNSResolver detachDelegate:]_block_invoke
+ ___43-[HAP2AccessoryServer hasWiFiAdvertisement]_block_invoke
+ ___44+[HAP2ThreadNetworkUtil _sharedThreadClient]_block_invoke
+ ___44-[HAP2AccessoryDNSResolver currentAddresses]_block_invoke
+ ___44-[HAP2AccessoryServer(Paired) timerDidFire:]_block_invoke
+ ___44-[HAPAccessoryServerNFC abandonParkedCommit]_block_invoke
+ ___44-[HAPNFCReaderSession isConnectedTagPresent]_block_invoke
+ ___45+[HAP2AccessoryServerIPCacheData logCategory]_block_invoke
+ ___45-[HAP2AccessoryServer hasThreadAdvertisement]_block_invoke
+ ___45-[HAP2SerializedOperationQueue addOperation:]_block_invoke_4
+ ___46-[HAP2AccessoryAddressResolverPipeline cancel]_block_invoke
+ ___46-[HAP2AccessoryDNSResolver updateServiceName:]_block_invoke
+ ___46-[HAP2AccessoryDNSResolver updateServiceName:]_block_invoke_2
+ ___47-[HAP2AccessoryServer setHasWiFiAdvertisement:]_block_invoke
+ ___47-[HAPAccessoryServerNFC noteReaderSessionEnded]_block_invoke
+ ___48+[HAP2ThreadNetworkUtil setupEventSubscriptions]_block_invoke
+ ___48-[HAP2AccessoryServer _setHasWiFiAdvertisement:]_block_invoke
+ ___49-[HAP2AccessoryDNSResolver _startPipelineOnQueue]_block_invoke
+ ___49-[HAP2AccessoryDNSResolver _startPipelineOnQueue]_block_invoke_2
+ ___49-[HAP2AccessoryDNSResolver _startPipelineOnQueue]_block_invoke_3
+ ___49-[HAP2AccessoryServer setHasThreadAdvertisement:]_block_invoke
+ ___49-[HAP2CoAPClient getLocalEndpointWithCompletion:]_block_invoke
+ ___49-[HAP2CoAPClient getLocalEndpointWithCompletion:]_block_invoke_2
+ ___49-[HAP2CoAPClient getLocalEndpointWithCompletion:]_block_invoke_3
+ ___49-[HAP2CoAPClient getLocalEndpointWithCompletion:]_block_invoke_4
+ ___49-[HAP2CoAPClient getLocalEndpointWithCompletion:]_block_invoke_5
+ ___49-[HAP2CoAPClient getRTTStatisticsWithCompletion:]_block_invoke
+ ___49-[HAP2CoAPClient getRTTStatisticsWithCompletion:]_block_invoke_2
+ ___49-[HAP2CoAPClient getRTTStatisticsWithCompletion:]_block_invoke_3
+ ___49-[HAPAccessoryServerIP disconnectWithCompletion:]_block_invoke
+ ___50-[HAP2AccessoryDNSResolver _handlePipelineUpdate:]_block_invoke
+ ___50-[HAP2AccessoryDNSResolver attachCacheSubscriber:]_block_invoke
+ ___50-[HAP2AccessoryDNSResolver detachCacheSubscriber:]_block_invoke
+ ___50-[HAP2AccessoryServer _setHasThreadAdvertisement:]_block_invoke
+ ___50-[HAP2BrowserResolverRegistry(Test) _allDeviceIDs]_block_invoke
+ ___51-[HAP2AccessoryDNSResolver _test_setBecameEmptyAt:]_block_invoke
+ ___51-[HAP2BrowserResolverRegistry resolverForDeviceID:]_block_invoke
+ ___51-[HAPAccessoryServerNFC _fireProxMetricBeginPhase:]_block_invoke
+ ___52-[HAP2AccessoryDNSResolver deferAgingClockIfRunning]_block_invoke
+ ___52-[HAP2AccessoryServerBrowser _fireRevalidationSweep]_block_invoke
+ ___52-[HAP2SessionKeepAliveListener isTrackingTransport:]_block_invoke
+ ___52-[HAPAccessoryServerBrowserNFC _handleTagDetection:]_block_invoke
+ ___52-[HAPAccessoryServerBrowserNFC _handleTagDetection:]_block_invoke_2
+ ___52-[HAPAccessoryServerNFC _armReaderReleaseGraceTimer]_block_invoke
+ ___52-[HAPAccessoryServerNFC _parkCommitUntilReadyForTag]_block_invoke
+ ___52-[HAPAccessoryServerNFC _parkCommitUntilReadyForTag]_block_invoke_2
+ ___53-[HAP2AccessoryServerTransportCoAP _sendHelloIfReady]_block_invoke
+ ___53-[HAP2AccessoryServerTransportCoAP _sendHelloIfReady]_block_invoke_2
+ ___53-[HAP2CoAPClient getLocalIPv4EndpointWithCompletion:]_block_invoke
+ ___53-[HAP2CoAPClient getLocalIPv4EndpointWithCompletion:]_block_invoke_2
+ ___53-[HAP2CoAPClient getLocalIPv6EndpointWithCompletion:]_block_invoke
+ ___53-[HAP2CoAPClient getLocalIPv6EndpointWithCompletion:]_block_invoke_2
+ ___53-[HAP2SessionKeepAliveListener trackedTransportTypes]_block_invoke
+ ___53-[HAPNFCReaderSession readTagContentsWithCompletion:]_block_invoke
+ ___54-[HAP2AccessoryServer(Paired) didChangeLocalEndpoints]_block_invoke
+ ___54-[HAP2AccessoryServer(Paired) didChangeLocalEndpoints]_block_invoke_2
+ ___54-[HAP2AccessoryServerBrowser _buildActiveDeviceIDsSet]_block_invoke
+ ___54-[HAP2AccessoryServerControllerOperation _sendRequest]_block_invoke_3
+ ___54-[HAPAccessoryServerNFC _startHAPPairSetupOnWorkQueue]_block_invoke
+ ___55-[HAP2AccessoryServerBrowser _armPTRRevalidationWindow]_block_invoke
+ ___55-[HAP2AccessoryServerBrowser _armPTRRevalidationWindow]_block_invoke_2
+ ___55-[HAP2AccessoryServerBrowser hasCurrentPTRForDeviceID:]_block_invoke
+ ___55-[HAP2AccessoryServerTransportCoAP _refreshIPAddresses]_block_invoke
+ ___55-[HAPAccessoryServerNFC _releaseReaderIfM5StillWaiting]_block_invoke
+ ___55-[HAPAccessoryServerNFC _releaseReaderIfM5StillWaiting]_block_invoke_2
+ ___56-[HAP2AccessoryServerController _scheduleRestartSession]_block_invoke_3
+ ___56-[HAP2AccessoryServerController _scheduleRestartSession]_block_invoke_4
+ ___56-[HAP2SessionKeepAliveListener resetHeartbeatTimestamps]_block_invoke
+ ___57-[HAP2AccessoryDNSResolver _scheduleNextRetryRungOnQueue]_block_invoke
+ ___57-[HAP2AccessoryServerTransportCoAP clientDidReceivePing:]_block_invoke
+ ___57-[HAP2BrowserResolverRegistry removeResolverForDeviceID:]_block_invoke
+ ___57-[HAPAccessoryServerBrowserNFC _scheduleRearmAfterDelay:]_block_invoke
+ ___57-[HAPAccessoryServerBrowserNFC nfcServerDidStartPairing:]_block_invoke
+ ___58-[HAP2AccessoryServer(Paired) closeSessionWithCompletion:]_block_invoke
+ ___58-[HAP2AccessoryServer(Paired) configureKeepAliveListener:]_block_invoke
+ ___58-[HAP2AccessoryServerBrowser _cancelPTRRevalidationWindow]_block_invoke
+ ___58-[HAP2AccessoryServerCoordinator(Test) _test_deliverLoss:]_block_invoke
+ ___58-[HAP2AccessoryServerTransportCoAP _startResolverIfNeeded]_block_invoke
+ ___58-[HAP2AccessoryServerTransportCoAP _startResolverIfNeeded]_block_invoke_2
+ ___58-[HAP2SerializedOperationQueue _highestUnfinishedQoSClass]_block_invoke
+ ___58-[HAPAccessoryServerHAP2Adapter disconnectWithCompletion:]_block_invoke
+ ___58-[HAPAccessoryServerNFC pairVerifyTLKForPairSetupSession:]_block_invoke
+ ___58-[HAPAccessoryServerNFC prepareForReuseWithReaderSession:]_block_invoke
+ ___59-[HAP2AccessoryServer(Paired) resolver:didUpdateAddresses:]_block_invoke
+ ___59-[HAP2AccessoryServer(Paired) resolver:didUpdateAddresses:]_block_invoke_2
+ ___59-[HAP2AccessoryServerBrowser initWithCoordinators:storage:]_block_invoke_2
+ ___59-[HAP2AccessoryServerTransportBase hasQueuedCloseOperation]_block_invoke
+ ___59-[HAP2AccessoryServerTransportCoAP _executeCacheMissCancel]_block_invoke
+ ___59-[HAP2SerializedOperationQueue _releaseUnfinishedQoSLevel:]_block_invoke
+ ___59-[HAPAccessoryServerBrowserNFC nfcServerNeedsTagForCommit:]_block_invoke
+ ___59-[HAPAccessoryServerNFC _failPairingWithAIDSelectionError:]_block_invoke
+ ___60-[HAP2AccessoryServerController closeSessionWithCompletion:]_block_invoke
+ ___60-[HAP2AccessoryServerController closeSessionWithCompletion:]_block_invoke_2
+ ___61-[HAP2AccessoryServer _setHasDiscoveryAdvertisementLockOnly:]_block_invoke
+ ___61-[HAP2AccessoryServer(Paired) didRegisterTransportEndpoints:]_block_invoke
+ ___61-[HAP2AccessoryServer(Paired) readLocalEndpointsWithHandler:]_block_invoke
+ ___61-[HAP2AccessoryServerTransportCoAP _sendEndpointRegistration]_block_invoke
+ ___61-[HAP2AccessoryServerTransportCoAP _sendEndpointRegistration]_block_invoke_2
+ ___61-[HAP2AccessoryServerTransportCoAP _startResolveTimeoutTimer]_block_invoke
+ ___61-[HAP2AccessoryServerTransportCoAP _startResolveTimeoutTimer]_block_invoke_2
+ ___61-[HAP2CoAPClient _ioThreadDidReceivePingInSession:messageID:]_block_invoke
+ ___61-[HAP2CoAPClient _ioThreadDidReceivePongInSession:messageID:]_block_invoke
+ ___61-[HAPAccessoryServerNFC finishTokenAuthAsOf:completed:error:]_block_invoke
+ ___62-[HAP2AccessoryServer(Paired) didReceiveHeartbeatOnTransport:]_block_invoke
+ ___62-[HAP2AccessoryServerBrowser noteBrowsedPTRRemoveForDeviceID:]_block_invoke
+ ___62-[HAP2AccessoryServerTransportCoAP _resolverDidFailWithError:]_block_invoke
+ ___62-[HAP2AccessoryServerTransportCoAP clientDidDisconnect:error:]_block_invoke
+ ___62-[HAPAccessoryServerBrowserNFC nfcServerDidReleaseReaderAtM4:]_block_invoke
+ ___63-[HAP2AccessoryServer(Paired) notifyReestablishedSecureSession]_block_invoke
+ ___63-[HAP2AccessoryServerController didRegisterTransportEndpoints:]_block_invoke
+ ___63-[HAP2AccessoryServerController readLocalEndpointsWithHandler:]_block_invoke
+ ___63-[HAP2AccessoryServerCoordinator(Test) _test_deliverDiscovery:]_block_invoke
+ ___63-[HAP2AccessoryServerCoordinator(Test) _test_deliverDiscovery:]_block_invoke_2
+ ___63-[HAP2SessionKeepAliveListener didReceiveHeartbeatOnTransport:]_block_invoke
+ ___63-[HAP2SessionKeepAliveListener hasMissedHeartbeatForTransport:]_block_invoke
+ ___63-[HAPAccessoryServerBrowserNFC setReadsTagContentsOnDetection:]_block_invoke
+ ___64-[HAP2AccessoryServer(Test) _test_setConnectionStateUnreachable]_block_invoke
+ ___65-[HAP2AccessoryServerController sendProbeOnTransport:completion:]_block_invoke
+ ___65-[HAP2AccessoryServerController sendProbeOnTransport:completion:]_block_invoke_2
+ ___65-[HAP2AccessoryServerTransportCoAP _sendWiFiEndpointRegistration]_block_invoke
+ ___65-[HAP2AccessoryServerTransportCoAP _sendWiFiEndpointRegistration]_block_invoke_2
+ ___65-[HAPAccessoryServerNFC _fireProxMetricEndPhase:completed:error:]_block_invoke
+ ___66-[HAP2AccessoryServerTransportCoAP didRegisterTransportEndpoints:]_block_invoke
+ ___66-[HAP2AccessoryServerTransportCoAP readLocalEndpointsWithHandler:]_block_invoke
+ ___67-[HAP2AccessoryServerController closeClientOnTransport:completion:]_block_invoke
+ ___67-[HAP2AccessoryServerController closeClientOnTransport:completion:]_block_invoke_2
+ ___67-[HAP2AccessoryServerSecureTransportPairVerify _noteSessionStarted]_block_invoke
+ ___67-[HAP2BrowserResolverRegistry performAuditPassWithActiveDeviceIDs:]_block_invoke
+ ___67-[HAP2SerializedOperationQueue _trackUnfinishedOperation:qosClass:]_block_invoke
+ ___67-[HAP2SerializedOperationQueue _trackUnfinishedOperation:qosClass:]_block_invoke_2
+ ___67-[HAP2SessionKeepAliveListener timeSinceLastHeartbeatForTransport:]_block_invoke
+ ___68-[HAP2AccessoryServerBrowser _restoreCachedAccessoryServersIfNeeded]_block_invoke
+ ___68-[HAP2AccessoryServerController openTransportWithResume:completion:]_block_invoke_3
+ ___68-[HAP2AccessoryServerTransportCoAP _resolverDidUpdateWithAddresses:]_block_invoke
+ ___68-[HAP2AccessoryServerTransportCoAP _resolverDidUpdateWithAddresses:]_block_invoke_2
+ ___68-[HAP2AccessoryServerTransportCoAP _sendMultiTransportRequest:path:]_block_invoke
+ ___69-[HAP2AccessoryAddressResolverPipeline _startGetaddrinfoForHostname:]_block_invoke
+ ___69-[HAP2AccessoryAddressResolverPipeline _startGetaddrinfoForHostname:]_block_invoke_2
+ ___69-[HAP2AccessoryServerSecureTransportPairVerify doOpenWithCompletion:]_block_invoke
+ ___69-[HAP2AccessoryServerTransportCoAP signalPairVerifySuccessToDelegate]_block_invoke
+ ___69-[HAPAccessoryServerHAP2Adapter dataStreamPeerAddressWithCompletion:]_block_invoke
+ ___70-[HAP2AccessoryServerController _announceReestablishedSessionIfNeeded]_block_invoke
+ ___70-[HAP2AccessoryServerController secureTransport:didChangeState:error:]_block_invoke_4
+ ___70-[HAP2AccessoryServerControllerOperation _closeSessionWithCompletion:]_block_invoke_3
+ ___70-[HAP2AccessoryServerSecureTransportPairVerify _test_expireReopenWait]_block_invoke
+ ___70-[HAP2AccessoryServerTransportCoAP applyResolverAddresses:completion:]_block_invoke
+ ___70-[HAP2AccessoryServerTransportCoAP closeClientOnTransport:completion:]_block_invoke
+ ___70-[HAP2BrowserResolverRegistry createResolverWithDeviceID:serviceName:]_block_invoke
+ ___71-[HAP2AccessoryServerBrowser noteBrowsedPTRAddForDeviceID:serviceName:]_block_invoke
+ ___71-[HAP2AccessoryServerControllerTimedWriteOperation _sendExecuteRequest]_block_invoke_3
+ ___71-[HAP2AccessoryServerControllerTimedWriteOperation _sendPrepareRequest]_block_invoke_3
+ ___71-[HAP2AccessoryServerSecureTransportPairVerify _reopenWaitMilliseconds]_block_invoke
+ ___72-[HAP2AccessoryServerSecureTransportBase didRegisterTransportEndpoints:]_block_invoke
+ ___72-[HAP2AccessoryServerSecureTransportBase readLocalEndpointsWithHandler:]_block_invoke
+ ___72-[HAP2AccessoryServerTransportCoAP _closeMultiTransportClientWithError:]_block_invoke
+ ___72-[HAP2AccessoryServerTransportCoAP _closeMultiTransportClientWithError:]_block_invoke_2
+ ___72-[HAP2AccessoryServerTransportCoAP _scheduleResolverRestartAfterFailure]_block_invoke
+ ___72-[HAP2AccessoryServerTransportCoAP _scheduleResolverRestartAfterFailure]_block_invoke_2
+ ___72-[HAP2AccessoryServerTransportCoAP dataStreamPeerAddressWithCompletion:]_block_invoke
+ ___72-[_HAPAccessoryServerBTLE200 _notifyDelegatesOfSecureSessionEstablished]_block_invoke
+ ___73-[HAP2AccessoryServerTransportCoAP _sendProbeOnTransportType:completion:]_block_invoke
+ ___74-[HAP2AccessoryServerBrowser cachedIPDidUpdate:transportType:forDeviceID:]_block_invoke
+ ___74-[HAP2AccessoryServerSecureTransportBase sendProbeOnTransport:completion:]_block_invoke
+ ___74-[HAP2AccessoryServerSecureTransportBase sendProbeOnTransport:completion:]_block_invoke_2
+ ___74-[HAP2AccessoryServerTransportCoAP _finalizeRequestCompletion:path:error:]_block_invoke
+ ___74-[HAP2AccessoryServerTransportCoAP _openMultiTransportClientWithActivity:]_block_invoke
+ ___75-[HAP2AccessoryServerSecureTransportBase transportDidChangeLocalEndpoints:]_block_invoke
+ ___75-[HAP2BrowserResolverRegistry _performAuditPassOnQueueWithActiveDeviceIDs:]_block_invoke
+ ___75-[HAP2BrowserResolverRegistry _performAuditPassOnQueueWithActiveDeviceIDs:]_block_invoke_2
+ ___75-[HAPAccessoryServerHAP2Adapter accessoryServerReestablishedSecureSession:]_block_invoke
+ ___76-[HAP2AccessoryServerSecureTransportBase closeClientOnTransport:completion:]_block_invoke
+ ___76-[HAP2AccessoryServerTransportCoAP _armInitialCacheGracePeriodTimerIfNeeded]_block_invoke
+ ___76-[HAP2AccessoryServerTransportCoAP _armInitialCacheGracePeriodTimerIfNeeded]_block_invoke_2
+ ___76-[HAP2AccessoryServerTransportCoAP _openPrimaryClientForRefreshWithAddress:]_block_invoke
+ ___76-[HAP2AccessoryServerTransportCoAP _openPrimaryClientForRefreshWithAddress:]_block_invoke_2
+ ___77-[HAP2AccessoryServerSecureTransportPairVerify _currentStateChangeGeneration]_block_invoke
+ ___78-[HAP2AccessoryServerSecureTransportPairVerify _clearECDSAStateForGeneration:]_block_invoke
+ ___78-[HAP2AccessoryServerTransportCoAP _openPrimaryClientIteratingWithCompletion:]_block_invoke
+ ___78-[HAP2AccessoryServerTransportCoAP _openPrimaryClientIteratingWithCompletion:]_block_invoke_2
+ ___78-[HAP2AccessoryServerTransportCoAP _openSecondaryClientForRefreshWithAddress:]_block_invoke
+ ___78-[HAP2AccessoryServerTransportCoAP _openSecondaryClientForRefreshWithAddress:]_block_invoke_2
+ ___78-[HAP2AccessoryServerTransportCoAP _sendRegistrationTLVWithAddressBytes:port:]_block_invoke
+ ___78-[HAPAccessoryServerNFC _requestSharedNetworkCredentialsForKey:handler:fetch:]_block_invoke
+ ___78-[HAPAccessoryServerNFC _requestSharedNetworkCredentialsForKey:handler:fetch:]_block_invoke_2
+ ___78-[HAPAccessoryServerNFC _requestSharedNetworkCredentialsForKey:handler:fetch:]_block_invoke_3
+ ___78-[HAPAccessoryServerNFC _requestSharedNetworkCredentialsForKey:handler:fetch:]_block_invoke_4
+ ___78-[HAPAccessoryServerNFC _requestSharedNetworkCredentialsForKey:handler:fetch:]_block_invoke_5
+ ___79-[HAP2AccessoryServerBrowser(Test) _test_restoreCachedAccessoryServersIfNeeded]_block_invoke
+ ___79-[HAP2AccessoryServerSecureTransportBase transport:didChangeWiFiAdvertisement:]_block_invoke
+ ___79-[HAP2AccessoryServerTransportCoAP signalPairVerifyFailureToDelegateWithError:]_block_invoke
+ ___80-[HAP2AccessoryServerCoordinator initializePairedAccessoryServerFromCachedInfo:]_block_invoke
+ ___80-[HAP2AccessoryServerCoordinator initializePairedAccessoryServerFromCachedInfo:]_block_invoke_2
+ ___81-[HAP2AccessoryServerCoordinator _didDiscoverAccessory:fromMDNSEvent:completion:]_block_invoke
+ ___81-[HAP2AccessoryServerSecureTransportBase transport:didChangeThreadAdvertisement:]_block_invoke
+ ___81-[HAPSecuritySession deriveEncryptionForDataStreamWithKeySalt:completionHandler:]_block_invoke
+ ___82-[HAP2AccessoryServerTransportCoAP _maybeFireOffQueueCacheMissCancelForAddresses:]_block_invoke
+ ___82-[HAPAccessoryServerNFC pairSetupSession:lateMFiTokenForM4Hash:completionHandler:]_block_invoke
+ ___83-[HAP2AccessoryServerSecureTransportBase transport:didReceiveHeartbeatOnTransport:]_block_invoke
+ ___84-[HAP2AccessoryServer(PairedInternal) _handleProbeCompletion:forKeepAliveTransport:]_block_invoke
+ ___84-[HAP2AccessoryServerBrowser _reinitializeFromCachedRecordsAfterCoordinatorsStarted]_block_invoke
+ ___84-[HAP2AccessoryServerController checkConnectedIPAddressStaleOnTransport:completion:]_block_invoke
+ ___86-[HAP2AccessoryServer(Paired) mergeWithNewlyDiscoveredPairedAccessoryServer:resolver:]_block_invoke
+ ___86-[HAP2AccessoryServerSecureTransportPairVerify _handleECDSASessionFailure:generation:]_block_invoke
+ ___86-[HAP2AccessoryServerSecureTransportPairVerify _handleECDSASessionFailure:generation:]_block_invoke_2
+ ___86-[HAP2AccessoryServerSecureTransportPairVerify _handleECDSASessionFailure:generation:]_block_invoke_3
+ ___87-[HAP2AccessoryServerTransportCoAP checkConnectedIPAddressStaleOnTransport:completion:]_block_invoke
+ ___87-[HAP2CoAPClient sendRequestWithMethod:path:payload:messageID:dscpPriority:completion:]_block_invoke
+ ___87-[HAP2CoAPClient sendRequestWithMethod:path:payload:messageID:dscpPriority:completion:]_block_invoke_2
+ ___88-[HAP2AccessoryServerSecureTransportPairVerify _test_ageLastSessionStartByMilliseconds:]_block_invoke
+ ___88-[HAP2AccessoryServerTransportCoAP advanceEndpointAfterPairVerifyFailureWithCompletion:]_block_invoke
+ ___88-[HAP2AccessoryServerTransportCoAP advanceEndpointAfterPairVerifyFailureWithCompletion:]_block_invoke_2
+ ___88-[HAPAccessoryServerNFC _finishPairingWithPeerIdentifier:pairingKey:controllerIdentity:]_block_invoke
+ ___89-[HAP2AccessoryDNSResolver _applyCachedIP:transportType:notifySubscriber:seedAgingClock:]_block_invoke
+ ___89-[HAP2AccessoryServerSecureTransportPairVerify _claimStateChangeCompletionForGeneration:]_block_invoke
+ ___89-[HAP2AccessoryServerTransportCoAP _createDefaultResolverWithUpdateHandler:errorHandler:]_block_invoke
+ ___89-[HAP2AccessoryServerTransportCoAP _openSecondaryClientIteratingIsThreadOnly:completion:]_block_invoke
+ ___89-[HAP2AccessoryServerTransportCoAP _openSecondaryClientIteratingIsThreadOnly:completion:]_block_invoke_2
+ ___90-[HAP2AccessoryServer(PairedInternal) _closeSessionIfConnectedIPAddressStaleForTransport:]_block_invoke
+ ___90-[HAP2AccessoryServer(PairedInternal) _closeSessionIfConnectedIPAddressStaleForTransport:]_block_invoke_2
+ ___90-[HAP2AccessoryServerBrowser noteBonjourAdvertisementUpdatedForDeviceID:rawDiscoveryInfo:]_block_invoke
+ ___90-[HAP2AccessoryServerTransportCoAP _probeAcceptedLinkOnClient:transportType:attemptsLeft:]_block_invoke
+ ___90-[HAP2AccessoryServerTransportCoAP _probeAcceptedLinkOnClient:transportType:attemptsLeft:]_block_invoke_2
+ ___90-[HAP2AccessoryServerTransportCoAP _readLocalEndpointForClient:transport:into:completion:]_block_invoke
+ ___90-[HAP2AccessoryServerTransportCoAP _readLocalEndpointForClient:transport:into:completion:]_block_invoke_2
+ ___90-[HAPAccessoryServerNFC pairSetupSession:didPairWithPeerIdentifier:ecdsaPairingKey:error:]_block_invoke_2
+ ___90-[HAPAccessoryServerNFC pairSetupSession:didPairWithPeerIdentifier:ecdsaPairingKey:error:]_block_invoke_3
+ ___91-[HAP2AccessoryServerEncodingThread _parseCharacteristics:isMultiTransportAccessory:error:]_block_invoke
+ ___92-[HAPAccessoryServerHAP2Adapter deriveEncryptionForDataStreamWithKeySalt:completionHandler:]_block_invoke
+ ___93-[HAP2AccessoryServerSecureTransportBase checkConnectedIPAddressStaleOnTransport:completion:]_block_invoke
+ ___94-[HAP2BrowserResolverRegistry updateCachedAddressesForDeviceID:cachedPrimary:cachedSecondary:]_block_invoke
+ ___97-[HAP2CoAPClient _sendRequestWithMethod:path:payload:activity:messageID:dscpPriority:completion:]_block_invoke
+ ___97-[HAP2CoAPClient _sendRequestWithMethod:path:payload:activity:messageID:dscpPriority:completion:]_block_invoke_2
+ ___97-[HAPAccessoryServerBrowserHAP2Adapter isThreadAccessoryDiscoveredWithAccessoryServerIdentifier:]_block_invoke
+ ___98-[HAPAccessoryServerNFC pairSetupSession:validateAndRollMFiTokenWithUUID:token:completionHandler:]_block_invoke_2
+ ___99-[HAP2AccessoryServerSecureTransportBase transport:pairVerifyDidCompleteOnIPAddress:transportType:]_block_invoke
+ ___HAP2NextSharedWorkloop_block_invoke
+ ___block_descriptor_106_e8_32s40s48s56s64r72r80r88r_e28_v24?0"NSData"8"NSError"16ls32l8r64l8s40l8r72l8r80l8r88l8s48l8s56l8
+ ___block_descriptor_122_e8_32s40s48s56s64s72r80r88r96r104w_e28_v24?0"NSData"8"NSError"16lw104l8r72l8s32l8r80l8r88l8s40l8r96l8s48l8s56l8s64l8
+ ___block_descriptor_123_e8_32s40s48s56s64s72s80r88r96r104r112w_e5_v8?0lw112l8s32l8s40l8s48l8s56l8s64l8r80l8r88l8r96l8r104l8s72l8
+ ___block_descriptor_32_e1275_v24?0"HAP2CoAPClient"8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16l
+ ___block_descriptor_40_e65_v24?0{shared_ptr<CtrXPC::Event>=^{Event}^{__shared_weak_count}}8l
+ ___block_descriptor_40_e8_32bs_e41_v32?0"NSData"8"NSString"16"NSError"24ls32l8
+ ___block_descriptor_40_e8_32bs_e49_v28?0B8"HAP2AccessorySessionInfo"12"NSError"20ls32l8
+ ___block_descriptor_40_e8_32s_e31_v28?0"NSData"8S16"NSError"20ls32l8
+ ___block_descriptor_40_e8_32s_e68_v16?0?<v?"NSData""NSString""HAPAdditionalWifiData""NSError">8ls32l8
+ ___block_descriptor_40_e8_32w_e11_v16?0i8i12lw32l8
+ ___block_descriptor_40_e8_32w_e12_v24?0^8Q16lw32l8
+ ___block_descriptor_40_e8_32w_e15_v16?0?<v?q>8lw32l8
+ ___block_descriptor_40_e8_32w_e17_v16?0"NSArray"8lw32l8
+ ___block_descriptor_40_e8_32w_e39_v24?0"NSDictionary"8"NSDictionary"16lw32l8
+ ___block_descriptor_42_e8_32s_e5_v8?0ls32l8
+ ___block_descriptor_48_e1275_v24?0"HAP2CoAPClient"8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16l
+ ___block_descriptor_48_e8_32bs40r_e28_v24?0"NSData"8"NSError"16ls32l8r40l8
+ ___block_descriptor_48_e8_32bs40r_e8_v16?0q8ls32l8r40l8
+ ___block_descriptor_48_e8_32bs40w_e1638_v24?0^{coap_context_t={coap_opt_filter_t=S[2S][6C]}^{coap_resource_t}^{coap_resource_t}^{coap_resource_t}^?Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^vI^?^?^?^?^v{coap_dtls_spsk_t=CC[6C]^?^v^?^v{coap_dtls_spsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}IIIIIIQ^{coap_cache_entry_t}^SQ^vI{fd_set=[32i]}{fd_set=[32i]}{fd_set=[32i]}[64^{coap_socket_t}]ICCCCI}8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16lw40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e1638_v24?0^{coap_context_t={coap_opt_filter_t=S[2S][6C]}^{coap_resource_t}^{coap_resource_t}^{coap_resource_t}^?Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^vI^?^?^?^?^v{coap_dtls_spsk_t=CC[6C]^?^v^?^v{coap_dtls_spsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}IIIIIIQ^{coap_cache_entry_t}^SQ^vI{fd_set=[32i]}{fd_set=[32i]}{fd_set=[32i]}[64^{coap_socket_t}]ICCCCI}8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16ls32l8s40l8
+ ___block_descriptor_48_e8_32s40bs_e17_v16?0"NSError"8ls40l8s32l8
+ ___block_descriptor_48_e8_32s40r_e5_v8?0ls32l8r40l8
+ ___block_descriptor_48_e8_32s40s_e28_v32?0"NSOperation"8Q16^B24ls32l8s40l8
+ ___block_descriptor_48_e8_32s40s_e8_v12?0B8ls32l8s40l8
+ ___block_descriptor_48_e8_32s_e17_v16?0"NSError"8ls32l8
+ ___block_descriptor_48_e8_32w40w_e5_v8?0lw32l8w40l8
+ ___block_descriptor_49_e8_32s40bs_e17_v16?0"NSError"8ls32l8s40l8
+ ___block_descriptor_50_e8_32s40bs_e5_v8?0ls40l8s32l8
+ ___block_descriptor_50_e8_32s40s_e5_v8?0ls32l8s40l8
+ ___block_descriptor_50_e8_32w_e5_v8?0lw32l8
+ ___block_descriptor_51_e8_32s40s_e17_v16?0"NSError"8ls32l8s40l8
+ ___block_descriptor_52_e8_32s40r_e5_v8?0lr40l8s32l8
+ ___block_descriptor_52_e8_32s_e28_v32?0"NSOperation"8Q16^B24ls32l8
+ ___block_descriptor_53_e8_32bs40w_e17_v16?0"NSError"8lw40l8s32l8
+ ___block_descriptor_56_e8_32bs40w48w_e5_v8?0ls32l8w40l8w48l8
+ ___block_descriptor_56_e8_32s40bs48r_e5_v8?0ls32l8r48l8s40l8
+ ___block_descriptor_56_e8_32s40bs48w_e17_v16?0"NSError"8lw48l8s32l8s40l8
+ ___block_descriptor_56_e8_32s40bs48w_e29_v24?0"NSArray"8"NSError"16lw48l8s32l8s40l8
+ ___block_descriptor_56_e8_32s40bs48w_e5_v8?0ls32l8w48l8s40l8
+ ___block_descriptor_56_e8_32s40r48r_e5_v8?0lr40l8s32l8r48l8
+ ___block_descriptor_56_e8_32s40r48r_e69_v32?0"HAP2AccessoryServerDiscoveryBonjourBrowseResultTuple"8Q16^B24ls32l8r40l8r48l8
+ ___block_descriptor_56_e8_32s40s48bs_e1638_v24?0^{coap_context_t={coap_opt_filter_t=S[2S][6C]}^{coap_resource_t}^{coap_resource_t}^{coap_resource_t}^?Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^vI^?^?^?^?^v{coap_dtls_spsk_t=CC[6C]^?^v^?^v{coap_dtls_spsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}IIIIIIQ^{coap_cache_entry_t}^SQ^vI{fd_set=[32i]}{fd_set=[32i]}{fd_set=[32i]}[64^{coap_socket_t}]ICCCCI}8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16ls32l8s48l8s40l8
+ ___block_descriptor_56_e8_32s40s48bs_e17_v16?0"NSError"8ls48l8s32l8s40l8
+ ___block_descriptor_56_e8_32s40s48bs_e28_v24?0"NSData"8"NSError"16ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48bs_e39_v24?0"HAPCharacteristic"8"NSError"16ls32l8s48l8s40l8
+ ___block_descriptor_56_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
+ ___block_descriptor_56_e8_32s40s48r_e5_v8?0ls32l8r48l8s40l8
+ ___block_descriptor_56_e8_32s40s48r_e72_"HAP2AccessoryServerIPCacheData"16?0"HAP2AccessoryServerIPCacheData"8ls32l8r48l8s40l8
+ ___block_descriptor_56_e8_32s40s48s_e17_v16?0"NSError"8ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48s_e39_v24?0"HAPNFCTagContents"8"NSError"16ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48s_e67_v40?0"NSData"8"NSString"16"HAPAdditionalWifiData"24"NSError"32ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48w_e20_v20?0B8"NSError"12lw48l8s32l8s40l8
+ ___block_descriptor_56_e8_32s40s_e72_"HAP2AccessoryServerIPCacheData"16?0"HAP2AccessoryServerIPCacheData"8ls32l8s40l8
+ ___block_descriptor_56_e8_32w40w_e8_v16?0q8lw32l8w40l8
+ ___block_descriptor_57_e8_32bs40w_e5_v8?0lw40l8s32l8
+ ___block_descriptor_57_e8_32s40bs48w_e5_v8?0lw48l8s40l8s32l8
+ ___block_descriptor_57_e8_32s40s48bs_e39_v24?0"HAPCharacteristic"8"NSError"16ls32l8s48l8s40l8
+ ___block_descriptor_57_e8_32s40s48r_e45_v32?0"HAP2TLVParamServiceSignature"8Q16^B24ls32l8r48l8s40l8
+ ___block_descriptor_57_e8_32s40s48r_e52_v32?0"HAP2TLVParamCharacteristicSignature"8Q16^B24ls32l8r48l8s40l8
+ ___block_descriptor_58_e8_32s40n9_8_8_s0_s8_e5_v8?0l
+ ___block_descriptor_58_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_58_e8_32s40s48w_e5_v8?0lw48l8s32l8s40l8
+ ___block_descriptor_59_e8_32s40s48s_e17_v16?0"NSError"8ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32bs40r48r56r_e5_v8?0ls32l8r40l8r48l8r56l8
+ ___block_descriptor_64_e8_32bs40r48w_e5_v8?0lw48l8s32l8r40l8
+ ___block_descriptor_64_e8_32bs40w48w_e5_v8?0lw40l8w48l8s32l8
+ ___block_descriptor_64_e8_32bs40w48w_e8_v12?0B8lw40l8w48l8s32l8
+ ___block_descriptor_64_e8_32bs40w_e5_v8?0lw40l8s32l8
+ ___block_descriptor_64_e8_32s40bs48r_e5_v8?0ls32l8s40l8r48l8
+ ___block_descriptor_64_e8_32s40r48r_e5_v8?0lr40l8s32l8r48l8
+ ___block_descriptor_64_e8_32s40s48bs56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_64_e8_32s40s48bs56w_e5_v8?0lw56l8s32l8s48l8s40l8
+ ___block_descriptor_64_e8_32s40s48bs_e31_v28?0"NSData"8S16"NSError"20ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e17_v16?0"NSError"8ls32l8s40l8s48l8s56l8
+ ___block_descriptor_64_e8_32s40s48s56s_e68_v16?0?<v?"NSData""NSString""HAPAdditionalWifiData""NSError">8ls32l8s40l8s48l8s56l8
+ ___block_descriptor_64_e8_32s40w_e5_v8?0lw40l8s32l8
+ ___block_descriptor_64_e8_32w40w_e5_v8?0lw32l8w40l8
+ ___block_descriptor_65_e8_32s40s48bs56w_e20_v20?0B8"NSError"12ls32l8s48l8w56l8s40l8
+ ___block_descriptor_65_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_68_e8_32s40s48bs_e28_v24?0"NSData"8"NSError"16ls32l8s40l8s48l8
+ ___block_descriptor_71_e8_32s40s48s_e1275_v24?0"HAP2CoAPClient"8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40bs48bs56r64w_e5_v8?0lw64l8s40l8r56l8s32l8s48l8
+ ___block_descriptor_72_e8_32s40s48bs56r64w_e5_v8?0lw64l8s48l8s32l8s40l8r56l8
+ ___block_descriptor_72_e8_32s40s48r56r_e5_v8?0ls32l8r48l8s40l8r56l8
+ ___block_descriptor_72_e8_32s40s48s56bs64w_e5_v8?0ls32l8s40l8s48l8s56l8w64l8
+ ___block_descriptor_72_e8_32s40s48s56r64r_e5_v8?0ls32l8r56l8r64l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48s56s64bs_e17_v16?0"NSError"8ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_72_e8_32s40s48s56s64bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_72_e8_32s40s48s56s_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_72_e8_32s40s48s56w_e5_v8?0lw56l8s32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48w_e5_v8?0ls32l8w48l8s40l8
+ ___block_descriptor_73_e8_32s40s48s56bs_e5_v8?0ls56l8s32l8s40l8s48l8
+ ___block_descriptor_73_e8_32s40s48s56r64r_e5_v8?0ls32l8s40l8s48l8r56l8r64l8
+ ___block_descriptor_73_e8_32s40s48s56s64bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_74_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_74_e8_32s40s48s56s_e28_v24?0"NSData"8"NSError"16ls32l8s40l8s48l8s56l8
+ ___block_descriptor_75_e8_32s40s48s56s64w_e22_v16?0"NSDictionary"8lw64l8s32l8s40l8s48l8s56l8
+ ___block_descriptor_76_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_80_e8_32s40s48s56r64r72r_e39_v32?0"<HAP2AccessoryPrivate>"8Q16^B24lr56l8s32l8s40l8r64l8s48l8r72l8
+ ___block_descriptor_80_e8_32s40s48s56s64s72s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_80_e8_32s40s48s56s64s72s_e8_v12?0B8ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_81_e8_32s40s48r56r64r_e5_v8?0ls32l8s40l8r48l8r56l8r64l8
+ ___block_descriptor_81_e8_32s40s48s56s64s72s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_82_e8_32s40s48s56w_e5_v8?0lw56l8s32l8s40l8s48l8
+ ___block_descriptor_83_e8_32s40s48s56s64bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_83_e8_32s40s48s56s64s72w_e5_v8?0lw72l8s32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72s80s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___block_descriptor_88_e8_32s40s48s56w_e28_v24?0"NSData"8"NSError"16ls32l8s40l8w56l8s48l8
+ ___copy_helper_block_e8_40n9_8_8_s0_s8
+ ___destroy_helper_block_e8_40n7_8_s0_s8
+ ___removeDependencyOnCompletion_block_invoke
+ ___swift_closure_destructor.253Tm
+ ___swift_memcpy24_8
+ __xpc_type_dictionary
+ __xpc_type_string
+ _arc4random_uniform
+ _associated conformance 7CoreHAP17PairSetupTLVErrorOSHAASQ
+ _associated conformance So25HAPNetworkCredentialTypesVs10SetAlgebraSCSQ
+ _associated conformance So25HAPNetworkCredentialTypesVs10SetAlgebraSCs25ExpressibleByArrayLiteral
+ _associated conformance So25HAPNetworkCredentialTypesVs9OptionSetSCSY
+ _associated conformance So25HAPNetworkCredentialTypesVs9OptionSetSCs0E7Algebra
+ _associated conformance So27HAP2CoAPAccessoryTransportsVs10SetAlgebraSCSQ
+ _associated conformance So27HAP2CoAPAccessoryTransportsVs10SetAlgebraSCs25ExpressibleByArrayLiteral
+ _associated conformance So27HAP2CoAPAccessoryTransportsVs9OptionSetSCSY
+ _associated conformance So27HAP2CoAPAccessoryTransportsVs9OptionSetSCs0F7Algebra
+ _b_ipv4
+ _bcst_cnt
+ _cache_ignore_options
+ _check_freshness
+ _check_token_size
+ _cid_track_counter
+ _coapPingHandler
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
+ _dispatch_activate
+ _dispatch_assert_queue_not$V2
+ _dispatch_block_create_with_qos_class
+ _dispatch_get_specific
+ _dispatch_queue_attr_make_initially_inactive
+ _dispatch_queue_attr_make_with_qos_class
+ _dispatch_queue_set_specific
+ _dispatch_semaphore_create
+ _dispatch_semaphore_signal
+ _dispatch_semaphore_wait
+ _dispatch_set_qos_class_floor
+ _dispatch_workloop_create
+ _dnssd_getaddrinfo_activate
+ _dnssd_getaddrinfo_create
+ _dnssd_getaddrinfo_invalidate
+ _dnssd_getaddrinfo_result_get_address
+ _dnssd_getaddrinfo_result_get_type
+ _dnssd_getaddrinfo_set_event_handler
+ _dnssd_getaddrinfo_set_flags
+ _dnssd_getaddrinfo_set_hostname
+ _dnssd_getaddrinfo_set_interface_index
+ _dnssd_getaddrinfo_set_protocols
+ _dnssd_getaddrinfo_set_queue
+ _dnssd_getaddrinfo_set_result_handler
+ _fls
+ _flsll
+ _free_wellknown_response
+ _get_time_now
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
+ _logCategory._hmf_once_t111
+ _logCategory._hmf_once_t20
+ _logCategory._hmf_once_t216
+ _logCategory._hmf_once_t282
+ _logCategory._hmf_once_t49
+ _logCategory._hmf_once_t8
+ _logCategory._hmf_once_t86
+ _logCategory._hmf_once_t866
+ _logCategory._hmf_once_t940
+ _logCategory._hmf_once_t99
+ _logCategory._hmf_once_v100
+ _logCategory._hmf_once_v112
+ _logCategory._hmf_once_v21
+ _logCategory._hmf_once_v217
+ _logCategory._hmf_once_v283
+ _logCategory._hmf_once_v50
+ _logCategory._hmf_once_v867
+ _logCategory._hmf_once_v87
+ _logCategory._hmf_once_v9
+ _logCategory._hmf_once_v941
+ _main.onceToken
+ _messageIsPing
+ _msg_code_string
+ _next_option_safe
+ _objc_release_x4
+ _os_unfair_lock_lock
+ _random
+ _record_pending_message
+ _resource_uri_wellknown
+ _serviceKeyForBrowseResult
+ _setup_block_b
+ _sharedFactory.onceToken
+ _sharedFactory.sharedFactory
+ _srandom
+ _strchr
+ _strcpy
+ _strstr
+ _swift_deallocClassInstance
+ _swift_retain_x1
+ _symbolic $s7CoreHAP39AccessoryMetricsDictionaryRepresentableP
+ _symbolic Ieg_
+ _symbolic IeyB_
+ _symbolic SS_So8NSObjectCt
+ _symbolic SbIegy_
+ _symbolic Sd
+ _symbolic SdSg
+ _symbolic Si
+ _symbolic So11HMMLogEventC
+ _symbolic So7NSErrorCSg
+ _symbolic _____ 10Foundation4UUIDV
+ _symbolic _____ 7CoreHAP17PairSetupTLVErrorO
+ _symbolic _____ 7CoreHAP24HAPSpakePairSetupSessionC8ParkedM533_FFB3B66732484B0775DD4AE3FA14FD0DLLV
+ _symbolic _____ 7CoreHAP25CoAPRequestRacingLogEventC
+ _symbolic _____ 7CoreHAP27AccessoryCHMMetricsLogEventC
+ _symbolic _____ 7CoreHAP28AccessoryCHMRecoveryLogEventC
+ _symbolic _____ So21HAPAccessoryCHMSourceV
+ _symbolic _____ So25HAPNetworkCredentialTypesV
+ _symbolic _____ So27HAP2CoAPAccessoryTransportsV
+ _symbolic _____ So27HAP2CoAPRacingTriggerReasonV
+ _symbolic _____ So27HAPAccessoryCHMRecoveryKindV
+ _symbolic _____ So27HAPCHMWiFiConnectivityStateV
+ _symbolic _____ So29HAPCHMThreadConnectivityStateV
+ _symbolic _____ So30HAP2CoAPRacingWinningTransportV
+ _symbolic _____IeyBy_ 10ObjectiveC8ObjCBoolV
+ _symbolic _____Sg 10Foundation4DateV
+ _symbolic _____Sg 7CoreHAP24HAPSpakePairSetupSessionC8ParkedM533_FFB3B66732484B0775DD4AE3FA14FD0DLLV
+ _symbolic _____Sg So25HAPNetworkCredentialTypesV
+ _symbolic _____Sg6rolled_______pSg5errorAB9echoTokentSg 10Foundation4DataV s5ErrorP
+ _symbolic _____ySSSo8NSObjectCG s18_DictionaryStorageC
+ _symbolic _____ySS_So8NSObjectCtG s23_ContiguousArrayStorageC
+ _symbolic _____y______pG s23_ContiguousArrayStorageC s7CVarArgP
+ _symbolic yycSg
+ _track_echo
+ _track_fetch_observe
+ _type_layout_string 7CoreHAP24HAPSpakePairSetupSessionC8ParkedM533_FFB3B66732484B0775DD4AE3FA14FD0DLLV
+ _type_layout_string So25HAPNetworkCredentialTypesV
+ _update_received_blocks
+ _write_char
+ _xpc_dictionary_create
+ _xpc_dictionary_get_value
+ _xpc_get_type
+ _xpc_string_get_string_ptr
- -[HAP2AccessoryServer _browserFastSetHasDiscoveryAdvertisement:]
- -[HAP2AccessoryServer(Paired) mergeWithNewlyDiscoveredPairedAccessoryServer:]
- -[HAP2AccessoryServer(Unpaired) pairingDriver:didRequestLocalPairingIdentityWithCompletion:]
- -[HAP2AccessoryServer(Unpaired) pairingDriver:didSaveRemoteECDSAPairingKey:forAccessoryIdentifier:completion:]
- -[HAP2AccessoryServer(Unpaired) pairingDriver:didSaveRemotePairingIdentity:completion:]
- -[HAP2AccessoryServerController secureTransport:needsECDSALongTermPublicKeyForPeerWithIdentifier:completion:]
- -[HAP2AccessoryServerController secureTransport:needsLocalPairingIdentityForECDSAKeyPairSetupSession:completion:]
- -[HAP2AccessoryServerController secureTransport:needsLocalPairingIdentityWithCompletion:]
- -[HAP2AccessoryServerController secureTransport:needsRemotePairingIdentityForDeviceID:completion:]
- -[HAP2AccessoryServerCoordinator _didDiscoverAccessory:completion:]
- -[HAP2AccessoryServerSecureTransportPairVerify _createSecuritySessionFromECDSASession]
- -[HAP2AccessoryServerSecureTransportPairVerify _handleECDSASessionFailure:]
- -[HAP2AccessoryServerSecureTransportPairVerify setStateChangeCompletion:]
- -[HAP2CoAPClient sendRequestWithMethod:path:payload:dscpPriority:completion:]
- -[HAP2SerializedOperationQueue _stampDiagnosticsOnOperations:]
- -[HAP2SerializedOperationQueue addConcurrentOperation:]
- -[HAPAVCViewerRegistrationRequest initWithSessionIdentifier:viewerParticipantID:viewerNegotiationBlob:]
- -[HAPAccessoryServerBrowser pairSetupSession:pairSetupType:features:pairVerifyTLK:error:]
- -[HAPAccessoryServerBrowserNFC _reapPrewarmServerIfNeeded]
- -[HAPAccessoryServerIP ensureNetworkMonitor]
- -[HAPAccessoryServerIP networkMonitor]
- -[HAPCameraBufferActivityCommandRequest initWithStart:duration:activity:]
- -[HAPCameraVideoStreamCapabilities initWithIdentifier:quality:width:height:framesPerSecond:averageBitrate:peakBitrate:]
- -[HAPNFCReaderSession _cancelDiscoveryTimeoutTimer]
- -[HAPNFCReaderSession _startDiscoveryTimeoutTimer]
- -[HAPNFCReaderSession discoveryTimeoutTimer]
- -[HAPNFCReaderSession setDiscoveryTimeoutTimer:]
- -[HAPNFCReaderSession timerDidFire:]
- -[HAPSystemKeychainStore allLegacyAccessoryPairingKeys]
- -[HAPSystemKeychainStore deletePairingKeysForAccessory:error:]
- -[HAPSystemKeychainStore getHH2ControllerECDSAPublicKeyWithIdentifier:]
- -[HAPSystemKeychainStore getHH2ControllerKeyWithIdentifier:]
- -[HAPSystemKeychainStore readAccessoryPairingKeyForAccessory:error:]
- -[HAPWebRTCOfferOptions initWithSFrameEnabled:]
- -[HMFPairingIdentity(HAPKeyStore) isControllerKey]
- GCC_except_table1061
- GCC_except_table1167
- GCC_except_table1172
- GCC_except_table1174
- GCC_except_table1187
- GCC_except_table1199
- GCC_except_table1201
- GCC_except_table1203
- GCC_except_table1205
- GCC_except_table1331
- GCC_except_table1335
- GCC_except_table1337
- GCC_except_table1539
- GCC_except_table16
- GCC_except_table1749
- GCC_except_table1751
- GCC_except_table1756
- GCC_except_table1762
- GCC_except_table1764
- GCC_except_table1770
- GCC_except_table1772
- GCC_except_table1782
- GCC_except_table1786
- GCC_except_table1788
- GCC_except_table1797
- GCC_except_table1807
- GCC_except_table1815
- GCC_except_table1826
- GCC_except_table1830
- GCC_except_table1834
- GCC_except_table1872
- GCC_except_table1991
- GCC_except_table1995
- GCC_except_table1996
- GCC_except_table1998
- GCC_except_table2000
- GCC_except_table2012
- GCC_except_table2017
- GCC_except_table2021
- GCC_except_table2024
- GCC_except_table2026
- GCC_except_table2029
- GCC_except_table2046
- GCC_except_table2056
- GCC_except_table2058
- GCC_except_table2060
- GCC_except_table2065
- GCC_except_table2068
- GCC_except_table2070
- GCC_except_table2073
- GCC_except_table2076
- GCC_except_table2080
- GCC_except_table2082
- GCC_except_table2085
- GCC_except_table2088
- GCC_except_table2090
- GCC_except_table2092
- GCC_except_table2096
- GCC_except_table2100
- GCC_except_table2108
- GCC_except_table2119
- GCC_except_table2152
- GCC_except_table2157
- GCC_except_table2175
- GCC_except_table2176
- GCC_except_table2177
- GCC_except_table2179
- GCC_except_table2180
- GCC_except_table2181
- GCC_except_table2183
- GCC_except_table2184
- GCC_except_table2206
- GCC_except_table2210
- GCC_except_table2218
- GCC_except_table226
- GCC_except_table227
- GCC_except_table233
- GCC_except_table234
- GCC_except_table236
- GCC_except_table2384
- GCC_except_table239
- GCC_except_table2391
- GCC_except_table2395
- GCC_except_table2399
- GCC_except_table2403
- GCC_except_table2406
- GCC_except_table2408
- GCC_except_table2410
- GCC_except_table2413
- GCC_except_table2419
- GCC_except_table242
- GCC_except_table2421
- GCC_except_table2424
- GCC_except_table2425
- GCC_except_table2427
- GCC_except_table244
- GCC_except_table246
- GCC_except_table247
- GCC_except_table250
- GCC_except_table252
- GCC_except_table2528
- GCC_except_table2536
- GCC_except_table2537
- GCC_except_table2538
- GCC_except_table2539
- GCC_except_table2540
- GCC_except_table2541
- GCC_except_table2556
- GCC_except_table2570
- GCC_except_table261
- GCC_except_table265
- GCC_except_table2650
- GCC_except_table2662
- GCC_except_table2723
- GCC_except_table2731
- GCC_except_table2742
- GCC_except_table2756
- GCC_except_table2759
- GCC_except_table2764
- GCC_except_table2772
- GCC_except_table2778
- GCC_except_table2780
- GCC_except_table2790
- GCC_except_table2813
- GCC_except_table2819
- GCC_except_table3015
- GCC_except_table3024
- GCC_except_table3041
- GCC_except_table3075
- GCC_except_table3091
- GCC_except_table3093
- GCC_except_table3105
- GCC_except_table3112
- GCC_except_table3134
- GCC_except_table3148
- GCC_except_table3149
- GCC_except_table3150
- GCC_except_table3153
- GCC_except_table3159
- GCC_except_table3166
- GCC_except_table3169
- GCC_except_table3174
- GCC_except_table3179
- GCC_except_table3184
- GCC_except_table3223
- GCC_except_table3240
- GCC_except_table3243
- GCC_except_table3266
- GCC_except_table3280
- GCC_except_table3282
- GCC_except_table3286
- GCC_except_table3294
- GCC_except_table3366
- GCC_except_table3373
- GCC_except_table3375
- GCC_except_table3376
- GCC_except_table3399
- GCC_except_table3419
- GCC_except_table3714
- GCC_except_table3715
- GCC_except_table3719
- GCC_except_table3722
- GCC_except_table3725
- GCC_except_table3727
- GCC_except_table3730
- GCC_except_table3747
- GCC_except_table3761
- GCC_except_table3762
- GCC_except_table3764
- GCC_except_table3766
- GCC_except_table3769
- GCC_except_table3772
- GCC_except_table3774
- GCC_except_table3777
- GCC_except_table3780
- GCC_except_table3792
- GCC_except_table3794
- GCC_except_table3798
- GCC_except_table3802
- GCC_except_table3806
- GCC_except_table3832
- GCC_except_table3855
- GCC_except_table3861
- GCC_except_table3865
- GCC_except_table3869
- GCC_except_table3871
- GCC_except_table3874
- GCC_except_table3876
- GCC_except_table3878
- GCC_except_table3885
- GCC_except_table3886
- GCC_except_table3887
- GCC_except_table39
- GCC_except_table3968
- GCC_except_table3969
- GCC_except_table3970
- GCC_except_table3971
- GCC_except_table3972
- GCC_except_table3973
- GCC_except_table3974
- GCC_except_table3975
- GCC_except_table3976
- GCC_except_table3977
- GCC_except_table3978
- GCC_except_table3979
- GCC_except_table3980
- GCC_except_table3981
- GCC_except_table4020
- GCC_except_table4047
- GCC_except_table4157
- GCC_except_table4164
- GCC_except_table4206
- GCC_except_table4210
- GCC_except_table4213
- GCC_except_table4216
- GCC_except_table4219
- GCC_except_table4222
- GCC_except_table4225
- GCC_except_table4228
- GCC_except_table4231
- GCC_except_table4234
- GCC_except_table4239
- GCC_except_table4252
- GCC_except_table4257
- GCC_except_table4261
- GCC_except_table4263
- GCC_except_table4266
- GCC_except_table4277
- GCC_except_table4285
- GCC_except_table4289
- GCC_except_table4295
- GCC_except_table4296
- GCC_except_table4299
- GCC_except_table4300
- GCC_except_table4318
- GCC_except_table4320
- GCC_except_table4322
- GCC_except_table4323
- GCC_except_table4326
- GCC_except_table4332
- GCC_except_table4335
- GCC_except_table4337
- GCC_except_table4343
- GCC_except_table4348
- GCC_except_table4359
- GCC_except_table4370
- GCC_except_table4372
- GCC_except_table4381
- GCC_except_table4391
- GCC_except_table4651
- GCC_except_table4657
- GCC_except_table4674
- GCC_except_table4678
- GCC_except_table4695
- GCC_except_table4701
- GCC_except_table4714
- GCC_except_table4728
- GCC_except_table4732
- GCC_except_table521
- GCC_except_table5301
- GCC_except_table5309
- GCC_except_table531
- GCC_except_table5319
- GCC_except_table5361
- GCC_except_table5364
- GCC_except_table5365
- GCC_except_table5366
- GCC_except_table5367
- GCC_except_table545
- GCC_except_table5516
- GCC_except_table5517
- GCC_except_table5518
- GCC_except_table5519
- GCC_except_table5520
- GCC_except_table5521
- GCC_except_table5527
- GCC_except_table5528
- GCC_except_table553
- GCC_except_table5530
- GCC_except_table5537
- GCC_except_table5540
- GCC_except_table5542
- GCC_except_table5547
- GCC_except_table5550
- GCC_except_table5553
- GCC_except_table5557
- GCC_except_table5561
- GCC_except_table582
- GCC_except_table589
- GCC_except_table601
- GCC_except_table602
- GCC_except_table604
- GCC_except_table6047
- GCC_except_table6048
- GCC_except_table6067
- GCC_except_table607
- GCC_except_table6077
- GCC_except_table6080
- GCC_except_table6085
- GCC_except_table6088
- GCC_except_table610
- GCC_except_table620
- GCC_except_table622
- GCC_except_table626
- GCC_except_table633
- GCC_except_table6359
- GCC_except_table636
- GCC_except_table6363
- GCC_except_table6408
- GCC_except_table6412
- GCC_except_table6416
- GCC_except_table6624
- GCC_except_table6628
- GCC_except_table6629
- GCC_except_table6630
- GCC_except_table6631
- GCC_except_table6637
- GCC_except_table6690
- GCC_except_table670
- GCC_except_table6710
- GCC_except_table6722
- GCC_except_table6730
- GCC_except_table6732
- GCC_except_table6746
- GCC_except_table680
- GCC_except_table688
- GCC_except_table6970
- GCC_except_table6983
- GCC_except_table6988
- GCC_except_table6991
- GCC_except_table6992
- GCC_except_table6994
- GCC_except_table6995
- GCC_except_table6997
- GCC_except_table7027
- GCC_except_table7049
- GCC_except_table7053
- GCC_except_table7057
- GCC_except_table7062
- GCC_except_table7066
- GCC_except_table7070
- GCC_except_table7074
- GCC_except_table7078
- GCC_except_table7086
- GCC_except_table7088
- GCC_except_table7090
- GCC_except_table7129
- GCC_except_table715
- GCC_except_table719
- GCC_except_table722
- GCC_except_table724
- GCC_except_table7251
- GCC_except_table7285
- GCC_except_table730
- GCC_except_table732
- GCC_except_table7375
- GCC_except_table7376
- GCC_except_table7377
- GCC_except_table7378
- GCC_except_table7379
- GCC_except_table7380
- GCC_except_table7381
- GCC_except_table7443
- GCC_except_table745
- GCC_except_table7453
- GCC_except_table7454
- GCC_except_table7469
- GCC_except_table7470
- GCC_except_table7478
- GCC_except_table7484
- GCC_except_table749
- GCC_except_table7497
- GCC_except_table7500
- GCC_except_table7501
- GCC_except_table7506
- GCC_except_table7509
- GCC_except_table7516
- GCC_except_table7519
- GCC_except_table753
- GCC_except_table7533
- GCC_except_table7540
- GCC_except_table7546
- GCC_except_table7555
- GCC_except_table7557
- GCC_except_table7561
- GCC_except_table7562
- GCC_except_table7569
- GCC_except_table7593
- GCC_except_table7594
- GCC_except_table7599
- GCC_except_table7603
- GCC_except_table7604
- GCC_except_table7607
- GCC_except_table7613
- GCC_except_table7617
- GCC_except_table7621
- GCC_except_table7623
- GCC_except_table7625
- GCC_except_table7629
- GCC_except_table763
- GCC_except_table764
- GCC_except_table769
- GCC_except_table772
- GCC_except_table7743
- GCC_except_table775
- GCC_except_table7780
- GCC_except_table780
- GCC_except_table7837
- GCC_except_table784
- GCC_except_table7840
- GCC_except_table7847
- GCC_except_table7853
- GCC_except_table7860
- GCC_except_table7861
- GCC_except_table7877
- GCC_except_table7881
- GCC_except_table7882
- GCC_except_table7883
- GCC_except_table790
- GCC_except_table791
- GCC_except_table7932
- GCC_except_table7933
- GCC_except_table7935
- GCC_except_table7938
- GCC_except_table796
- GCC_except_table7965
- GCC_except_table7966
- GCC_except_table797
- GCC_except_table7971
- GCC_except_table7991
- GCC_except_table8009
- GCC_except_table8010
- GCC_except_table8011
- GCC_except_table8020
- GCC_except_table8025
- GCC_except_table8026
- GCC_except_table8027
- GCC_except_table8042
- GCC_except_table8045
- GCC_except_table8052
- GCC_except_table8059
- GCC_except_table8064
- GCC_except_table8070
- GCC_except_table8082
- GCC_except_table8088
- GCC_except_table8097
- GCC_except_table8103
- GCC_except_table8104
- GCC_except_table8108
- GCC_except_table8110
- GCC_except_table8112
- GCC_except_table8116
- GCC_except_table8137
- GCC_except_table8139
- GCC_except_table8140
- GCC_except_table8166
- GCC_except_table823
- GCC_except_table830
- GCC_except_table8331
- GCC_except_table837
- GCC_except_table838
- GCC_except_table8394
- GCC_except_table8426
- GCC_except_table8429
- GCC_except_table8596
- GCC_except_table8634
- GCC_except_table866
- GCC_except_table8671
- GCC_except_table8762
- GCC_except_table8764
- GCC_except_table8766
- GCC_except_table8768
- GCC_except_table8770
- GCC_except_table8772
- GCC_except_table8775
- GCC_except_table8777
- GCC_except_table8779
- GCC_except_table8781
- GCC_except_table8783
- GCC_except_table8786
- GCC_except_table8788
- GCC_except_table8803
- GCC_except_table8808
- GCC_except_table8811
- GCC_except_table8816
- GCC_except_table8821
- GCC_except_table8824
- GCC_except_table8827
- GCC_except_table8853
- GCC_except_table8856
- GCC_except_table8857
- GCC_except_table889
- GCC_except_table8896
- GCC_except_table8897
- GCC_except_table8898
- GCC_except_table8900
- GCC_except_table8901
- GCC_except_table8903
- GCC_except_table8904
- GCC_except_table8905
- GCC_except_table8907
- GCC_except_table8908
- GCC_except_table8910
- GCC_except_table8914
- GCC_except_table8915
- GCC_except_table8919
- GCC_except_table8970
- GCC_except_table8977
- GCC_except_table907
- GCC_except_table9081
- GCC_except_table9085
- GCC_except_table9087
- GCC_except_table9089
- GCC_except_table9092
- GCC_except_table9094
- GCC_except_table9096
- GCC_except_table9098
- GCC_except_table9099
- GCC_except_table9101
- GCC_except_table9103
- GCC_except_table9108
- GCC_except_table9110
- GCC_except_table9111
- GCC_except_table931
- GCC_except_table935
- GCC_except_table949
- GCC_except_table954
- _OBJC_CLASS_$_HMFNetMonitor
- _OBJC_CLASS_$_NSCondition
- _OBJC_IVAR_$_HAPAccessoryServerIP._networkMonitor
- _OBJC_IVAR_$_HAPNFCReaderSession._discoveryTimeoutTimer
- __OBJC_$_CATEGORY_CLASS_METHODS_NSData_$_HAPTLVHelpers
- __OBJC_$_CATEGORY_CLASS_METHODS_NSString_$_HAPTLVHelpers
- __OBJC_$_CATEGORY_HMFPairingIdentity_$_HAPKeyStore
- __OBJC_$_CATEGORY_INSTANCE_METHODS_HMFPairingIdentity_$_HAPKeyStore
- __OBJC_$_CATEGORY_INSTANCE_METHODS_NSData_$_HAPTLVHelpers
- __OBJC_$_CATEGORY_NSData_$_HAPTLVHelpers
- __OBJC_$_CATEGORY_NSString_$_HAPTLVHelpers
- __OBJC_$_CLASS_METHODS_HAPCharacteristic(CoreBluetooth|HAPAccessoryServerHAP2Adapter|HAP2|MetadataValidation)
- __OBJC_$_CLASS_METHODS_HAPService(CoreBluetooth|HAP2)
- __OBJC_$_INSTANCE_METHODS_HAP2AccessoryServer(Paired|PairedInternal|Unpaired)
- __OBJC_$_INSTANCE_METHODS_HAP2AccessoryServerBrowser
- __OBJC_$_INSTANCE_METHODS_HAP2AccessoryServerCoordinator
- __OBJC_$_INSTANCE_METHODS_HAPCharacteristic(CoreBluetooth|HAPAccessoryServerHAP2Adapter|HAP2|MetadataValidation)
- __OBJC_$_INSTANCE_METHODS_HAPCharacteristicWriteRequestTuple(HAPAccessoryServerHAP2Adapter|HAP2)
- __OBJC_$_INSTANCE_METHODS_HAPService(CoreBluetooth|HAP2)
- __OBJC_$_INSTANCE_METHODS_NSString(HAPTLVHelpers|HAP2AccessoryServerEncoding|HAPAdditions)
- __OBJC_$_PROP_LIST_HMFPairingIdentity_$_HAPKeyStore
- __OBJC_CLASS_PROTOCOLS_$_HAP2AccessoryServer(Paired|PairedInternal|Unpaired)
- __OBJC_CLASS_PROTOCOLS_$_HAPCharacteristic(CoreBluetooth|HAPAccessoryServerHAP2Adapter|HAP2|MetadataValidation)
- __OBJC_CLASS_PROTOCOLS_$_HAPCharacteristicWriteRequestTuple(HAPAccessoryServerHAP2Adapter|HAP2)
- __OBJC_CLASS_PROTOCOLS_$_HAPService(CoreBluetooth|HAP2)
- __OBJC_CLASS_PROTOCOLS_$_NSData(HAPTLVHelpers|HAP2AccessoryServerEncoding)
- __OBJC_CLASS_PROTOCOLS_$_NSString(HAPTLVHelpers|HAP2AccessoryServerEncoding|HAPAdditions)
- ___105-[HAP2AccessoryServerSecureTransportPairVerify localPairingIdentityOfECDSAKeyPairSetupSession:withError:]_block_invoke
- ___105-[HAP2AccessoryServerSecureTransportPairVerify localPairingIdentityOfECDSAKeyPairSetupSession:withError:]_block_invoke_2
- ___108-[HAPAccessoryServerNFC pairSetupSession:didReceiveWiFiNetworkConfigurationTLVRequestWithCompletionHandler:]_block_invoke_2
- ___109-[HAP2AccessoryServerController secureTransport:needsECDSALongTermPublicKeyForPeerWithIdentifier:completion:]_block_invoke
- ___110-[HAP2AccessoryServer(Unpaired) pairingDriver:didSaveRemoteECDSAPairingKey:forAccessoryIdentifier:completion:]_block_invoke
- ___111-[HAP2AccessoryServerSecureTransportPairVerify securitySession:didReceiveLocalPairingIdentityRequestWithError:]_block_invoke
- ___111-[HAP2AccessoryServerSecureTransportPairVerify securitySession:didReceiveLocalPairingIdentityRequestWithError:]_block_invoke_2
- ___113-[HAP2AccessoryServerController secureTransport:needsLocalPairingIdentityForECDSAKeyPairSetupSession:completion:]_block_invoke
- ___117-[HAP2AccessoryServerPairingDriverPairSetupWorkItem pairSetupSession:didReceiveLocalPairingIdentityRequestWithError:]_block_invoke
- ___118-[HAP2AccessoryServerPairingDriverPairSetupWorkItem pairSetupSession:didPairWithPeerIdentifier:ecdsaPairingKey:error:]_block_invoke
- ___124-[HAP2AccessoryServerSecureTransportPairVerify securitySession:didReceiveRequestForPeerPairingIdentityWithIdentifier:error:]_block_invoke
- ___124-[HAP2AccessoryServerSecureTransportPairVerify securitySession:didReceiveRequestForPeerPairingIdentityWithIdentifier:error:]_block_invoke_2
- ___32-[HAP2CoAPClient _didDisconnect]_block_invoke
- ___43-[HAP2AccessoryServer(Paired) closeSession]_block_invoke
- ___43-[HAPAccessoryServerNFC _startHAPPairSetup]_block_invoke
- ___43-[HAPAccessoryServerNFC _startHAPPairSetup]_block_invoke_2
- ___43-[HAPAccessoryServerNFC _startHAPPairSetup]_block_invoke_3
- ___45-[HAP2AccessoryServerController closeSession]_block_invoke
- ___62-[HAP2SerializedOperationQueue _stampDiagnosticsOnOperations:]_block_invoke
- ___64-[HAP2AccessoryServer _browserFastSetHasDiscoveryAdvertisement:]_block_invoke
- ___65-[HAP2AccessoryServerEncodingThread _parseCharacteristics:error:]_block_invoke
- ___67-[HAP2AccessoryServerCoordinator _didDiscoverAccessory:completion:]_block_invoke
- ___75-[HAP2AccessoryServerSecureTransportPairVerify _handleECDSASessionFailure:]_block_invoke
- ___75-[HAP2AccessoryServerSecureTransportPairVerify _handleECDSASessionFailure:]_block_invoke_2
- ___75-[HAP2AccessoryServerSecureTransportPairVerify _handleECDSASessionFailure:]_block_invoke_3
- ___75-[HAP2AccessoryServerSecureTransportPairVerify _handleECDSASessionFailure:]_block_invoke_4
- ___77-[HAP2AccessoryServer(Paired) mergeWithNewlyDiscoveredPairedAccessoryServer:]_block_invoke
- ___77-[HAP2CoAPClient sendRequestWithMethod:path:payload:dscpPriority:completion:]_block_invoke
- ___77-[HAP2CoAPClient sendRequestWithMethod:path:payload:dscpPriority:completion:]_block_invoke_2
- ___82-[HAP2AccessoryServer(Paired) _handleDiscoveredAccessories:withCompletionHandler:]_block_invoke_3
- ___82-[HAP2AccessoryServerSecureTransportPairVerify pairSetupSession:didStopWithError:]_block_invoke_2
- ___82-[HAP2AccessoryServerSecureTransportPairVerify pairSetupSession:didStopWithError:]_block_invoke_3
- ___82-[HAP2AccessoryServerSecureTransportPairVerify pairSetupSession:didStopWithError:]_block_invoke_4
- ___87-[HAP2AccessoryServer(Unpaired) pairingDriver:didSaveRemotePairingIdentity:completion:]_block_invoke
- ___87-[HAP2CoAPClient _sendRequestWithMethod:path:payload:activity:dscpPriority:completion:]_block_invoke
- ___87-[HAP2CoAPClient _sendRequestWithMethod:path:payload:activity:dscpPriority:completion:]_block_invoke_2
- ___91-[HAP2AccessoryServerSecureTransportPairVerify ecdsaLongTermPublicKeyOfPeerWithIdentifier:]_block_invoke
- ___91-[HAP2AccessoryServerSecureTransportPairVerify ecdsaLongTermPublicKeyOfPeerWithIdentifier:]_block_invoke_2
- ___92-[HAP2AccessoryServer(Unpaired) pairingDriver:didRequestLocalPairingIdentityWithCompletion:]_block_invoke
- ___92-[HAP2AccessoryServerPairingDriverPairSetupWorkItem pairSetupSession:didPairWithPeer:error:]_block_invoke
- ___98-[HAP2AccessoryServerController secureTransport:needsRemotePairingIdentityForDeviceID:completion:]_block_invoke
- ___block_descriptor_48_e693_v24?0"HAP2CoAPClient"8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}Ii}16l
- ___block_descriptor_48_e8_32bs40w_e839_v24?0^{coap_context_t=[6S]^{coap_resource_t}^{coap_resource_t}^{coap_async_state_t}Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^?^?^?^?^v*Q*QIIIII^v}8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}Ii}16lw40l8s32l8
- ___block_descriptor_48_e8_32r40r_e69_v32?0"HAP2AccessoryServerDiscoveryBonjourBrowseResultTuple"8Q16^B24lr32l8r40l8
- ___block_descriptor_48_e8_32s40bs_e17_v16?0"NSError"8ls32l8s40l8
- ___block_descriptor_48_e8_32s40bs_e40_v24?0"HAPPairingIdentity"8"NSError"16ls40l8s32l8
- ___block_descriptor_48_e8_32s40r_e17_v16?0"NSError"8ls32l8r40l8
- ___block_descriptor_48_e8_32s40r_e5_v8?0lr40l8s32l8
- ___block_descriptor_48_e8_32s_e28_v32?0"NSOperation"8Q16^B24ls32l8
- ___block_descriptor_56_e8_32s40bs48r_e5_v8?0ls40l8r48l8s32l8
- ___block_descriptor_56_e8_32s40bs48w_e17_v16?0"NSError"8lw48l8s40l8s32l8
- ___block_descriptor_56_e8_32s40bs48w_e29_v24?0"NSArray"8"NSError"16ls32l8w48l8s40l8
- ___block_descriptor_56_e8_32s40bs48w_e5_v8?0lw48l8s40l8s32l8
- ___block_descriptor_56_e8_32s40r48r_e28_v24?0"NSData"8"NSError"16lr40l8r48l8s32l8
- ___block_descriptor_56_e8_32s40r48r_e40_v24?0"HAPPairingIdentity"8"NSError"16lr40l8r48l8s32l8
- ___block_descriptor_56_e8_32s40r48r_e5_v8?0ls32l8r40l8r48l8
- ___block_descriptor_56_e8_32s40s48bs_e17_v16?0"NSError"8ls32l8s48l8s40l8
- ___block_descriptor_56_e8_32s40s48bs_e28_v24?0"NSData"8"NSError"16ls32l8s48l8s40l8
- ___block_descriptor_56_e8_32s40s48bs_e39_v24?0"HAPCharacteristic"8"NSError"16ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s48bs_e40_v24?0"HAPECDSAPairingKey"8"NSError"16ls48l8s32l8s40l8
- ___block_descriptor_56_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s48r_e45_v32?0"HAP2TLVParamServiceSignature"8Q16^B24ls32l8r48l8s40l8
- ___block_descriptor_56_e8_32s40s48r_e52_v32?0"HAP2TLVParamCharacteristicSignature"8Q16^B24ls32l8r48l8s40l8
- ___block_descriptor_56_e8_32s40s48r_e5_v8?0ls32l8s40l8r48l8
- ___block_descriptor_57_e8_32s40bs48w_e5_v8?0lw48l8s32l8s40l8
- ___block_descriptor_57_e8_32s40s48bs_e39_v24?0"HAPCharacteristic"8"NSError"16ls32l8s40l8s48l8
- ___block_descriptor_60_e8_32s40bs_e28_v24?0"NSData"8"NSError"16ls32l8s40l8
- ___block_descriptor_60_e8_32s40bs_e5_v8?0ls32l8s40l8
- ___block_descriptor_64_e8_32s40s48bs56w_e20_v20?0B8"NSError"12ls32l8s48l8w56l8s40l8
- ___block_descriptor_64_e8_32s40s48bs56w_e5_v8?0lw56l8s32l8s40l8s48l8
- ___block_descriptor_64_e8_32s40s48s56bs_e17_v16?0"NSError"8ls32l8s40l8s56l8s48l8
- ___block_descriptor_69_e8_32s40s48s_e693_v24?0"HAP2CoAPClient"8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}Ii}16ls32l8s40l8s48l8
- ___block_descriptor_72_e8_32s40s48r56r_e5_v8?0ls32l8s40l8r48l8r56l8
- ___block_descriptor_72_e8_32s40s48s56bs64w_e5_v8?0lw64l8s32l8s40l8s48l8s56l8
- ___block_descriptor_72_e8_32s40s48s56r64r_e5_v8?0ls32l8r56l8s40l8r64l8s48l8
- ___block_descriptor_72_e8_32s40s48s56s64bs_e17_v16?0"NSError"8ls32l8s40l8s48l8s64l8s56l8
- ___block_descriptor_72_e8_32s40s48s56s64bs_e5_v8?0ls32l8s40l8s48l8s64l8s56l8
- ___block_descriptor_73_e8_32s40s48s56bs_e5_v8?0ls32l8s40l8s48l8s56l8
- ___block_descriptor_73_e8_32s40s48s56r64r_e5_v8?0ls32l8r56l8s40l8s48l8r64l8
- ___block_descriptor_73_e8_32s40s48s56s64bs_e5_v8?0ls32l8s64l8s40l8s48l8s56l8
- ___block_descriptor_80_e8_32s40s48s56s64r72r_e5_v8?0ls32l8s40l8s48l8r64l8r72l8s56l8
- ___block_descriptor_81_e8_32s40s48s56s64bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8
- ___swift_closure_destructor.181Tm
- _accept
- _arc4random_buf
- _coapNetworkRead
- _coap_add_data_after
- _coap_add_option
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
- _coap_session_write
- _coap_set_log_level
- _coap_touch_observer
- _coap_wellknown_response
- _getsockopt
- _kHAPNFCAPDUStatusWordUserInfoKey_block_invoke._hmf_once_t0
- _kHAPNFCAPDUStatusWordUserInfoKey_block_invoke._hmf_once_v1
- _logCategory._hmf_once_t108
- _logCategory._hmf_once_t13
- _logCategory._hmf_once_t214
- _logCategory._hmf_once_t269
- _logCategory._hmf_once_t47
- _logCategory._hmf_once_t69
- _logCategory._hmf_once_t79
- _logCategory._hmf_once_t83
- _logCategory._hmf_once_t856
- _logCategory._hmf_once_t891
- _logCategory._hmf_once_t98
- _logCategory._hmf_once_v109
- _logCategory._hmf_once_v14
- _logCategory._hmf_once_v215
- _logCategory._hmf_once_v270
- _logCategory._hmf_once_v48
- _logCategory._hmf_once_v70
- _logCategory._hmf_once_v80
- _logCategory._hmf_once_v84
- _logCategory._hmf_once_v857
- _logCategory._hmf_once_v892
- _logCategory._hmf_once_v99
- _no_response
- _perror
- _symbolic So11NSConditionC
- _type_layout_string So15HAPFeatureFlagsV
CStrings:
+ "\v"
+ "\r"
+ "   %s: mid=0x%04x: mcast response delayed for %u.%03u secs\n"
+ "   %s: mid=0x%04x: response dropped\n"
+ " (Thread-only)"
+ "!Aq\xa1"
+ "%.*s "
+ "%.*s URI scheme unknown\n"
+ "%@ '%{private}@' Connecting via secondary (Thread) transport"
+ "%@ - close with nothing to close: state change completion already handled"
+ "%@ Backoff timer fired with no attribute database — requesting another read"
+ "%@ Close with no client to close; completing the transition"
+ "%@ Failed to merge discovered services for accessory %lu"
+ "%@ Failed to send hello: %@, retry count: %lu"
+ "%@ Giving up on attribute database read after %lu attempts"
+ "%@ HDS-over-TCP peer selected: %s from %s thread=%{BOOL}d (%{private}@)"
+ "%@ HDS-over-TCP peer unavailable (coapClient=%p, secondaryCoAPClient=%p)"
+ "%@ Hello deferred: registration not complete"
+ "%@ Hello deferred: secondary client not connected"
+ "%@ Hello sent successfully from secondary transport"
+ "%@ Hello skipped: secondary client is nil"
+ "%@ Ignoring request to identify an already paired accessory"
+ "%@ Lock-only-set hasDiscoveryAdvertisement=%{public}d"
+ "%@ Max hello retries reached, giving up"
+ "%@ NLM Probe: Client for transport %lu not connected, closing and refreshing"
+ "%@ NLM Probe: No CoAP client for transport %lu, refreshing"
+ "%@ NLM Probe: Sending Empty CON probe on transport %lu"
+ "%@ NLM Probe: Transport %lu not yet accepted; not probing"
+ "%@ NLM keep-alive listener active with an attribute database, skipping reachability client"
+ "%@ NLM-APPLY hop1 controller: DROPPED, self.transport is nil"
+ "%@ NLM-APPLY hop1 controller: entry"
+ "%@ NLM-APPLY hop1 controller: forwarding to %@"
+ "%@ NLM-APPLY hop2 secure: DROPPED, underlying %@ does not respond to applyResolverAddresses:completion:"
+ "%@ NLM-APPLY hop2 secure: forwarding to underlying %@"
+ "%@ NLM-APPLY hop3 coap: DROPPED, NLM feature not enabled"
+ "%@ NLM-APPLY hop3 coap: entry primary=%lu secondary=%lu, enqueueing onto transport queue"
+ "%@ NLM: Cannot hand over registered transport endpoints, transport missing or unsupported"
+ "%@ NLM: Cannot probe, no transport"
+ "%@ NLM: Cannot read local endpoints, no transport"
+ "%@ NLM: Re-advertisement while unreachable, triggering reconnection"
+ "%@ NLM: Session keep-alive %@; connected-only notify %@"
+ "%@ NLM: s# changed %u -> %u while Unreachable — full refresh"
+ "%@ Not announcing re-established session (readingAttributeDatabase=%@, accessories=%lu)"
+ "%@ Resolve completed in state %lu (not Opening), ignoring"
+ "%@ Scheduling attribute database re-read after failed discovery"
+ "%@ Secure Transport: Not opening a new session for another %llu ms"
+ "%@ Sending hello from secondary transport"
+ "%@ Session %lu already announced, skipping re-establish"
+ "%@.registry"
+ "%@.registry.propertyLock"
+ "%s\n"
+ "%s:%d"
+ "%skc=0x"
+ "%skid=0x"
+ "%spIV=0x"
+ "%s|%s|%s"
+ "%u/%c/BERT"
+ "%u/%c/BERT(%zu)"
+ "%{private}@ Restored the transport delegate"
+ "(nil)"
+ "(none)"
+ "(null)"
+ "(resource_param.length + 1) <= query_filter->length"
+ "(unprintable)"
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
+ ", Should Allow ECDSA Key Pair Setup: %@"
+ ".%03u"
+ ".well-known/core: truncating data length to %zu from %zu\n"
+ "000000-0000"
+ "00000274-0000-1000-8000-0026BB765291"
+ "00000275-0000-1000-8000-0026BB765291"
+ "00000279-0000-1000-8000-0026BB765291"
+ "00000330-0000-1000-8000-0026BB765291"
+ "3"
+ ": "
+ "<%@: %p primary=%lu secondary=%lu cachedPrimary=%@ cachedSecondary=%@>"
+ "<%s, %@>"
+ "<HAPAVCStreamingControlCommandWrapper value=%@>"
+ "<HAPAVCStreamingControlRequest sessionIdentifier=%@, command=%@>"
+ "<HAPAVCStreamingControlResponse sessionIdentifier=%@, status=%@>"
+ "<HAPAVCStreamingControlStatusWrapper value=%@>"
+ "<HAPAVCViewerRegistrationOperationWrapper value=%@>"
+ "<HAPAVCViewerRegistrationRequest sessionIdentifier=%@, viewerParticipantID=%@, viewerNegotiationBlob=%@, operation=%@>"
+ "<HAPBluetoothMetrics bluetoothVersion=%@, rssi=%@, txPowerLevel=%@, packetRxCount=%@, packetTxCount=%@, packetRxErrorCount=%@, packetTxErrorCount=%@, overrunCount=%@, connectionStatus=%@, connectionCount=%@, connectionErrorCount=%@, disconnectionCount=%@, disconnectionErrorCount=%@, hwExceptionCount=%@>"
+ "<HAPBootReasonsMetrics unspecifiedBootCount=%@, powerOnBootCount=%@, brownOutResetBootCount=%@, softwareWatchdogResetBootCount=%@, hardwareWatchdogResetBootCount=%@, softwareUpdateCompletedBootCount=%@, softwareResetBootCount=%@, softwareExceptionBootCount=%@, hardwareFaultBootCount=%@, stackOverflowBootCount=%@, heapOverflowBootCount=%@, temperatureLimitBootCount=%@, connectivityMonitorBootCount=%@>"
+ "<HAPCHMMetrics wifiTransportLossCount=%@, wifiRecoveryAttemptCount=%@, wifiRestartCount=%@, wifiFirstRestartRecoveryTime=%@, wifiFirstRestartCompleted=%@, wifiFirstRestartConnectivityState=%@, threadTransportLossCount=%@, threadRecoveryAttemptCount=%@, threadRestartCount=%@, threadFirstRestartRecoveryTime=%@, threadFirstRestartCompleted=%@, threadFirstRestartConnectivityState=%@, hapSessionLossCount=%@, chmAccessoryRebootDurationToRecovery=%@, chmAccessoryRebootCompleted=%@>"
+ "<HAPCameraBufferActivityCommandRequest start=%@, duration=%@, activity=%@, reason=%@>"
+ "<HAPCameraVideoStreamCapabilities identifier=%@, quality=%@, width=%@, height=%@, framesPerSecond=%@, averageBitrate=%@, peakBitrate=%@, keyFrameInterval=%@, videoCodec=%@>"
+ "<HAPConnectionHealthMonitor deviceRebootEnable=%@, threadRecoveryConfiguration=%@, wiFiRecoveryConfiguration=%@, recoveryStaggerDelay=%@, deviceRebootDelay=%@, threadPingTestCount=%@, threadPingTestInterval=%@, threadRestartMinInterval=%@, wiFiPingTestCount=%@, wiFiPingTestInterval=%@, wiFiRestartMinInterval=%@>"
+ "<HAPContributingSensor sensorUUID=%@>"
+ "<HAPErrorCountersMetrics entries=%@>"
+ "<HAPErrorCountersMetricsEntry errorID=%@, count=%@>"
+ "<HAPErrorEntry errorCode=%@, manufacturerErrorInfo=%@>"
+ "<HAPErrorStatus errorEntry=%@>"
+ "<HAPErrorStatusCodeWrapper value=%@>"
+ "<HAPHKSV3UploadLatencyMetrics fragmentSuccessCount=%@, fragmentFailureCount=%@, fragmentRetriedCount=%@, networkErrorCount=%@, authenticationErrorCount=%@, serverReturnedErrorCount=%@, localErrorCount=%@, playlistFailureCount=%@, latencyCount250ms=%@, latencyCount500ms=%@, latencyCount1000ms=%@, latencyCount2000ms=%@, latencyCount3750ms=%@, latencyCountOver3750ms=%@, sessionSuccessCount=%@, partialSuccessCount=%@, sessionFailureCount=%@, uploadWithoutResidentResponseCount=%@, audioOnlyFailureCount=%@, abandonedRequestCount=%@>"
+ "<HAPIPAddressVersionWrapper value=%@>"
+ "<HAPMetricEventBluetoothVersionTypeWrapper value=%@>"
+ "<HAPMetricEventPowerSourcesBitmaskWrapper value=%@>"
+ "<HAPMetricEventPowerSourcesEnumWrapper value=%@>"
+ "<HAPMetricEventThreadFirstRestartConnectivityStateWrapper value=%@>"
+ "<HAPMetricEventWiFiFirstRestartConnectivityStateWrapper value=%@>"
+ "<HAPMetricEventWiFiVersionTypeWrapper value=%@>"
+ "<HAPPowerMetrics supportedPowerSources=%@, currentPowerSource=%@, durationOnBatteryPower=%@, durationRemainingOnBatteryPower=%@, batteryPercentage=%@>"
+ "<HAPSaturationMetrics stackHighwaterCount=%@, lastStackHighwaterTaskName=%@, heapHighwaterCount=%@, lastHeapHighwaterTaskName=%@, stackOverflowCount=%@, lastStackOverflowTaskName=%@, heapOverflowCount=%@, lastHeapOverflowTaskName=%@, averageSystemMemoryUtilization=%@, peakSystemMemoryUtilization=%@, systemMemoryPressureCount=%@, processCriticalMemoryCount=%@, lastProcessCriticalMemoryName=%@, averageCPUUtilization=%@, peakCPUUtilization=%@, taskDeadlineMissCount=%@, totalTasksScheduledCount=%@, maxTaskReadyQueueSize=%@, loadAverage=%@, nonVolatileMemoryWriteCount=%@, nonVolatileMemoryReadCount=%@, nonVolatileMemoryWriteErrorCount=%@, nonVolatileMemoryReadErrorCount=%@, nonVolatileMemoryUtilization=%@>"
+ "<HAPSensorList contributingSensor=%@>"
+ "<HAPSessionKeepAliveTransportTypeWrapper value=%@>"
+ "<HAPStabilityMetrics systemUptime=%@, systemBootCount=%@, expectedBootCount=%@, systemCrashCount=%@, systemHangCount=%@, lastBootReason=%@, activeHardwareFaults=%@>"
+ "<HAPStabilityMetricsBootReasonTypeWrapper value=%@>"
+ "<HAPStabilityMetricsHardwareFaultTypeWrapper value=%@>"
+ "<HAPTLVPreferredWiFiEntry SSID=%@, securityMode=%@, PSK=%@>"
+ "<HAPTLVPreferredWiFiList preferredWiFiList=%@>"
+ "<HAPTLVSelectedSessionKeepAliveConfigurationEntry transportType=%@, minimumInterval=%@, maximumInterval=%@>"
+ "<HAPTLVSelectedSessionKeepAliveConfigurationList entries=%@>"
+ "<HAPTLVSessionTransportEndpointAddress IPAddressVersion=%@, IPAddress=%@, port=%@>"
+ "<HAPTLVSessionTransportEndpointEntry transportType=%@, endpointAddress=%@>"
+ "<HAPTLVSessionTransportEndpointList entries=%@>"
+ "<HAPTLVSupportedSessionKeepAliveConfigurationEntry transportType=%@, minimumInterval=%@, maximumInterval=%@, minimumRange=%@>"
+ "<HAPTLVSupportedSessionKeepAliveConfigurationList entries=%@>"
+ "<HAPThermalMetrics temperatureLimitViolationCount=%@, temperatureLimitViolationDuration=%@, minimumDeviceTemperature=%@, maximumDeviceTemperature=%@, averageDeviceTemperature=%@>"
+ "<HAPWebRTCOfferOptions SFrameEnabled=%@, SFrameConfiguration=%@>"
+ "<HAPWiFiMetrics gatewayMacAddress=%@, gatewayIPv4Address=%@, gatewayIPv6Address=%@, subnetMask=%@, bssid=%@, wifiVersion=%@, channelNumber=%@, rssi=%@, connectionStatus=%@, disconnectionCount=%@, disconnectionDuration=%@, beaconRxCount=%@, beaconRxInterval=%@, beaconLostCount=%@, ipAddressList=%@, packetMulticastRxCount=%@, packetMulticastRxErrorCount=%@, packetMulticastTxCount=%@, packetMulticastTxErrorCount=%@, packetUnicastRxCount=%@, packetUnicastRxErrorCount=%@, packetUnicastTxCount=%@, packetUnicastTxErrorCount=%@, txPacketCount=%@, txPacketErrorCount=%@, rxPacketCount=%@, rxPacketErrorCount=%@, hwExceptionCount=%@, wifiRestartCount=%@>"
+ "<libcoap> Unhandled log level (%u) for message: %{private}s"
+ "@\"HAP2AccessoryServerIPCacheData\"16@?0@\"HAP2AccessoryServerIPCacheData\"8"
+ "A pairing is in flight on the detected NFC server; keeping its reader session"
+ "ASSERTION: NLM: %@ Refresh primary bring-up called with live coapClient — skipping to avoid leak"
+ "ASSERTION: NLM: %@ Refresh secondary bring-up called with live secondaryCoAPClient — skipping to avoid leak"
+ "Abandoning the commit parked for its tag; the browser no longer holds this server"
+ "Accessory is already in a home and could not be replaced; reporting already-paired"
+ "Address %@ matches interface %@ (Thread: %@)"
+ "All addresses already tried"
+ "All transports missed heartbeat"
+ "Alrt"
+ "Answering the %{public}@ credential request with this pairing's earlier answer"
+ "Attempting to derive HDS keys without an active session"
+ "Audit reap: evicted cache entry deviceID=%{public}@"
+ "B5"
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
+ "Cache init TXT-parse failed deviceID=%{public}@"
+ "Cache init skip deviceID=%{public}@ isPaired=%d error.code=%ld"
+ "Cache init skip — no serviceName deviceID=%{public}@"
+ "Cache init: no cached records to restore"
+ "Cache init: re-running for %lu cached records after coordinators started"
+ "Cache init: restoring %lu cached accessory servers"
+ "Changing blocksize during request invalid"
+ "Client app version of updated PDU\n"
+ "Client app version of updated PDU (3)\n"
+ "Commit already waiting for the tag; keeping the session it readied"
+ "Commit on a released reader; readying M5 before asking for the tag again"
+ "Config UPDATE no-op (unchanged) deviceID=%{public}@"
+ "Config UPDATE persisted deviceID=%{public}@"
+ "Conflict"
+ "Content-Format mismatch"
+ "Content-Format option mismatch\n"
+ "Coordinator: dropping discovery for deviceID=%{public}@ — mDNS announcement has no service name; accessory is unreachable until it fixes its advertisement"
+ "CoreHAP"
+ "CoreHAP.AccessoryCHMMetricsLogEvent"
+ "CoreHAP.AccessoryCHMRecoveryLogEvent"
+ "CoreThreadRadio framework not available"
+ "Could not read NDEF from the connected tag (read supported: %{BOOL}d): %{public}@"
+ "Created shared CtrClient for CoreHAP"
+ "Crit"
+ "DNS context already retained"
+ "DNS-SD resolve callback delivered fatal error"
+ "DNS-SD resolver delivered fatal error event"
+ "DTLS"
+ "Data body updated during receipt - new request started\n"
+ "Debg"
+ "Declining the uncertified prompt of a superseded SPAKE2+ session"
+ "Deferring network credential fetch until commit"
+ "Delegate does not support accessoryServer:pairVerifyTLKWithError:"
+ "Disconnect request is not supported for %{public}@"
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
+ "Failed to create XPC dictionary"
+ "Failed to create shared CtrClient instance"
+ "Failed to derive HDS keys from foreign pair-verify session: %@"
+ "Failed to disconnect tag: %{public}@ %ld"
+ "Failed to drain wakeup pipe: %d"
+ "Failed to get Thread mesh local prefix: empty string"
+ "Failed to get Thread mesh local prefix: invalid XPC response type"
+ "Failed to get Thread mesh local prefix: property value is not a string"
+ "Failed to read the NFC tag's NDEF message"
+ "Failed to remove accessory from keychain with error domain=%{public}@, code=%ld"
+ "Failed to remove existing pairing key with error domain=%{public}@, code=%ld"
+ "Failed to remove the pairing identity backups: %ld"
+ "Failed to run coap_io_process_with_fds"
+ "Failed to select HAP AID: %{public}@ %ld"
+ "Failed to start address resolver"
+ "Failed to start reader session: %{public}@ %ld"
+ "Failed to update keychain item to set invisible with error: %@"
+ "Failed to update keychain item to set invisible with error: %d"
+ "Failed to update token\n"
+ "Failing HAP Browser instantiation - nil delegate"
+ "Fetching Thread credentials for M5"
+ "Fetching WiFi credentials for M5"
+ "Foreign pair-verify HDS key derivation failed"
+ "Forwarding emulated tag's prefetched MFi software token to NFC server"
+ "Forwarding emulated tag's prefetched MFi software token to reused NFC server"
+ "Found thread accessory with server ID known = %d paired = %d"
+ "HAP2 adapter deallocated before HDS key derivation"
+ "HAP2 secure transport deallocated before HDS key derivation"
+ "HAP2 secure transport unavailable for HDS key derivation"
+ "HAP2 security session unavailable for HDS key derivation"
+ "HAP2AccessoryServerIPCache"
+ "HAP2AccessoryServerTest_reactiveWorkRecorder"
+ "HAP2CoAPClient"
+ "HAP2CoAPClient has no registered IO consumer or session"
+ "HAP2DNSSDErrorDomain"
+ "HAP2IPCache"
+ "HAP2ThreadNetworkUtil: force-refresh confirmed cached prefix"
+ "HAP2ThreadNetworkUtil: force-refresh detected missed event — cached=%{private}@ fresh=%{private}@ (event subscription drift)"
+ "HAP2ThreadNetworkUtil: invalidating cached mesh-local prefix on event %s"
+ "HAP2ThreadNetworkUtil: registered wpantund event subscriptions"
+ "HAPAVCStreamingControlCommandEnd"
+ "HAPAVCStreamingControlStatusError"
+ "HAPAVCStreamingControlStatusSuccess"
+ "HAPAVCStreamingControlStatusUnknownSessionIdentifier"
+ "HAPAVCViewerRegistrationOperationDeregister"
+ "HAPAVCViewerRegistrationOperationRegister"
+ "HAPAVCViewerRegistrationStatusUnknownParticipant"
+ "HAPErrorAlreadyPairedPeerIdentifierKey"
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
+ "HAPInternalErrorMarker"
+ "HAPMetadataCharacteristic %@(%@): description: %@"
+ "HAPMetadataUnit %@: description: %@"
+ "HAPMetricEventBluetoothVersionType4_0"
+ "HAPMetricEventBluetoothVersionType4_1"
+ "HAPMetricEventBluetoothVersionType4_2"
+ "HAPMetricEventBluetoothVersionType5_0"
+ "HAPMetricEventBluetoothVersionType5_1"
+ "HAPMetricEventBluetoothVersionType5_2"
+ "HAPMetricEventBluetoothVersionType5_3"
+ "HAPMetricEventBluetoothVersionType5_4"
+ "HAPMetricEventBluetoothVersionType6_0"
+ "HAPMetricEventBluetoothVersionTypeUnknown"
+ "HAPMetricEventPowerSourcesBitmaskRechargableBattery"
+ "HAPMetricEventPowerSourcesBitmaskReplaceableBattery"
+ "HAPMetricEventPowerSourcesBitmaskUnspecified"
+ "HAPMetricEventPowerSourcesBitmaskWired"
+ "HAPMetricEventPowerSourcesEnumRechargableBattery"
+ "HAPMetricEventPowerSourcesEnumReplaceableBattery"
+ "HAPMetricEventPowerSourcesEnumUnspecified"
+ "HAPMetricEventPowerSourcesEnumWired"
+ "HAPMetricEventThreadFirstRestartConnectivityStateBorderRouter"
+ "HAPMetricEventThreadFirstRestartConnectivityStateLeader"
+ "HAPMetricEventThreadFirstRestartConnectivityStateNeighbor"
+ "HAPMetricEventThreadFirstRestartConnectivityStateParent"
+ "HAPMetricEventThreadFirstRestartConnectivityStateResident"
+ "HAPMetricEventWiFiFirstRestartConnectivityStateGateway"
+ "HAPMetricEventWiFiFirstRestartConnectivityStateResident"
+ "HAPMetricEventWiFiVersionType802_11a"
+ "HAPMetricEventWiFiVersionType802_11ac"
+ "HAPMetricEventWiFiVersionType802_11ah"
+ "HAPMetricEventWiFiVersionType802_11ax"
+ "HAPMetricEventWiFiVersionType802_11b"
+ "HAPMetricEventWiFiVersionType802_11g"
+ "HAPMetricEventWiFiVersionType802_11n"
+ "HAPMetricEventWiFiVersionTypeUnknown"
+ "HAPNFCReaderReleaseGracePeriod"
+ "HAPSecuritySession._pairingSession nil during deriveEncryptionForDataStream"
+ "HAPSessionKeepAliveTransportTypeEthernet"
+ "HAPSessionKeepAliveTransportTypeThread"
+ "HAPSessionKeepAliveTransportTypeWiFi"
+ "HAPStabilityMetricsBootReasonTypeBrownOutReset"
+ "HAPStabilityMetricsBootReasonTypeConnectivityMonitorReset"
+ "HAPStabilityMetricsBootReasonTypeHardwareFault"
+ "HAPStabilityMetricsBootReasonTypeHardwareWatchdogReset"
+ "HAPStabilityMetricsBootReasonTypeHeapOverflow"
+ "HAPStabilityMetricsBootReasonTypePowerOnReboot"
+ "HAPStabilityMetricsBootReasonTypeSoftwareException"
+ "HAPStabilityMetricsBootReasonTypeSoftwareReset"
+ "HAPStabilityMetricsBootReasonTypeSoftwareUpdateCompleted"
+ "HAPStabilityMetricsBootReasonTypeSoftwareWatchdogReset"
+ "HAPStabilityMetricsBootReasonTypeStackOverflow"
+ "HAPStabilityMetricsBootReasonTypeTemperatureLimit"
+ "HAPStabilityMetricsBootReasonTypeUnspecified"
+ "HAPStabilityMetricsHardwareFaultTypeAudioInputFault"
+ "HAPStabilityMetricsHardwareFaultTypeAudioOutputFault"
+ "HAPStabilityMetricsHardwareFaultTypeNetworkInterfaceFault"
+ "HAPStabilityMetricsHardwareFaultTypeNonResettableOverTemp"
+ "HAPStabilityMetricsHardwareFaultTypeNonVolatileMemoryError"
+ "HAPStabilityMetricsHardwareFaultTypePowerSource"
+ "HAPStabilityMetricsHardwareFaultTypeRadio"
+ "HAPStabilityMetricsHardwareFaultTypeRegisterException"
+ "HAPStabilityMetricsHardwareFaultTypeResettableOverTemp"
+ "HAPStabilityMetricsHardwareFaultTypeSensor"
+ "HAPStabilityMetricsHardwareFaultTypeTamperDetected"
+ "HAPStabilityMetricsHardwareFaultTypeUnspecified"
+ "HAPStabilityMetricsHardwareFaultTypeUserInterfaceFault"
+ "HAPStabilityMetricsHardwareFaultTypeVisualDisplayFault"
+ "HDS key derivation failed (pairedServer=%p controller=%p secureTransport=%p)"
+ "HDS key derivation failed: no security session on HAP2 secure transport"
+ "HDS peer address unavailable (pairedServer=%p controller=%p secureTransport=%p coapTransport=%p)"
+ "Handing the prefetched MFi token to the session a commit readied"
+ "Hop Limit Reached"
+ "Hop-Limit"
+ "IPv4"
+ "IPv6"
+ "IPv6:MeshLocalPrefix"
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
+ "Invalid cachedPrimaryData type for device %{public}@"
+ "Invalid cachedSecondaryData type for device %{public}@"
+ "Invalid multicast packet received RFC7252 8.1\n"
+ "Invalid or missing configurationInfo for device %{public}@"
+ "Joining the %{public}@ credential fetch already in flight for this pairing"
+ "KeepAlive"
+ "Keeping the MFi token an earlier M4 carried; not replacing it with this one (%lu bytes)"
+ "Keeping the MFi token being rolled (%lu bytes) for any later pass over the tag"
+ "Legacy WAC accessory Bonjour event - hasPairings %d continuingLegacyPairing: %d"
+ "Live resolver completed with empty endpoint set"
+ "Local endpoint is neither AF_INET nor AF_INET6"
+ "Local endpoint is not IPv4"
+ "Local endpoint is not IPv6"
+ "M%hhu: accessory rejected pair-setup with error %llu (%{public}s) — failing with HAP error %ld"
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
+ "M5: owner additional-pairing info unavailable, failing pair-setup: %{public}s"
+ "MFi early-auth: DISMISSED — the tap-time validate+roll does not cover M4's full token (%ld bytes); abandoning it and validating the M4 token"
+ "MFi early-auth: M4 echoed the tap-time token and its validate+roll already finished — using its result for M5"
+ "MFi early-auth: M4 echoed the tap-time token but its validate+roll is still in flight — M5 will continue when it returns"
+ "MFi early-auth: M4 hash verified and validate+roll already finished — resolving M5 from its result"
+ "MFi early-auth: the adopted validate+roll returned nothing usable; validating M4's echoed token instead"
+ "MFi early-auth: the tap-time validate+roll has nothing usable for M4's echoed token; validating it instead"
+ "MFi pre-consent roll: consuming the result that arrived during the consent wait"
+ "MFi pre-consent roll: finished after %{public}sms, before consent; parking its result until commit"
+ "MFi pre-consent roll: still in flight at consent after %{public}sms; M5 will continue when it returns"
+ "MFi pre-consent roll: validating M4's token during the consent wait, off the on-tag critical path"
+ "MFi roll and network credentials settled; asking the browser for the tag"
+ "MFi validate+roll resolved after teardown — discarding"
+ "Memory issue"
+ "Missing block 0"
+ "Missing interim block"
+ "NCP:State"
+ "NFC discovery already searching; the commit's tag is detected on it"
+ "NFC discovery requested (awaiting nfcd confirmation)"
+ "NFC presence check failed (treating the tag as present: %{public}d): %{public}@"
+ "NFC reader already holds a detected tag; the commit pairs on it"
+ "NFC reader became unavailable"
+ "NFC reader is unavailable"
+ "NFC reader session ended: nfcd made the reader unavailable to protect the hardware: %@"
+ "NFC reader session ended: reader became unavailable to protect the hardware: %@"
+ "NFC server finished pairing; releasing its claim on the reader session"
+ "NFC server released the tag after M4; ending the reader session"
+ "NFC server started pairing; its reader session is now in use"
+ "NFC tag left the field before pair-setup was committed"
+ "NLM-ADDR %@ _setIpAddress: %{private}s -> %{private}s"
+ "NLM-APPLY hop3 coap: DROPPED, transport deallocated before the queued block ran"
+ "NLM: %@ '%{private}@'   [%lu] IPv4: %s (port: %d, %@)"
+ "NLM: %@ '%{private}@'   [%lu] IPv6: %s (port: %d, %@)"
+ "NLM: %@ '%{private}@'   [%lu] Unknown address family: %d"
+ "NLM: %@ '%{private}@' Connecting via primary transport"
+ "NLM: %@ '%{private}@' Discovered primary address: %@"
+ "NLM: %@ '%{private}@' Discovered secondary (Thread) address: %@"
+ "NLM: %@ '%{private}@' Duplicate IP address in secondary list - skipping"
+ "NLM: %@ '%{private}@' Initial resolver complete with addresses present but all already tried — unable to connect"
+ "NLM: %@ '%{private}@' Initial resolver complete; connecting via primary transport"
+ "NLM: %@ '%{private}@' Initial resolver complete; connecting via secondary (Thread) transport"
+ "NLM: %@ '%{private}@' Primary addresses:"
+ "NLM: %@ '%{private}@' Primary addresses: %lu, Secondary (Thread) addresses: %lu"
+ "NLM: %@ '%{private}@' Resolver pipeline died; scheduled restart in %.1fs"
+ "NLM: %@ '%{private}@' Resolver pipeline failed: %@"
+ "NLM: %@ '%{private}@' Resolver restart timer fired in state %lu (not Open/Opening), ignoring"
+ "NLM: %@ '%{private}@' Resolver restart timer fired; re-arming pipeline"
+ "NLM: %@ '%{private}@' Resolver snapshot empty on open; awaiting live update with resolve-timeout backstop"
+ "NLM: %@ '%{private}@' Resolver snapshot empty on open; falling back to %lu mirrored address(es)"
+ "NLM: %@ '%{private}@' Resolver timed out after %.1fs without first usable update"
+ "NLM: %@ '%{private}@' Resolver update primary=%lu secondary=%lu"
+ "NLM: %@ '%{private}@' Secondary (Thread) addresses:"
+ "NLM: %@ '%{private}@' Seeding open from pulled resolver snapshot (primary=%lu secondary=%lu)"
+ "NLM: %@ '%{private}@' Skipping IPv6 for primary (IPv4-only policy): %@"
+ "NLM: %@ '%{private}@' Started resolver"
+ "NLM: %@ '%{private}@' resolved %lu IP address(es) - Primary: %lu, Secondary: %lu"
+ "NLM: %@ - close (primary): state change completion has already been handled"
+ "NLM: %@ - close (single): state change completion has already been handled"
+ "NLM: %@ - finalize request: completion has already been handled"
+ "NLM: %@ - open (WiFi+Thread): state change completion has already been handled"
+ "NLM: %@ Accepted list does not hold the current link on transport %ld"
+ "NLM: %@ Accessory accepted the link on transport %ld, racing enabled"
+ "NLM: %@ Accessory does not support full NLM (WiFi:%{BOOL}d Thread:%{BOOL}d KeepAlive:%{BOOL}d), skipping registration"
+ "NLM: %@ All interfaces: %@"
+ "NLM: %@ Cache-miss cancel close returned: code=%ld domain=%{public}@"
+ "NLM: %@ Cache-miss cancel-and-restart: clearing latch, resetting tried-set, canceling in-flight primary open"
+ "NLM: %@ Cache-miss grace expired; executing cancel"
+ "NLM: %@ Cache-miss grace timer fired but latch already clear; no-op"
+ "NLM: %@ Cancelled resolver"
+ "NLM: %@ Client to register not yet connected, deferring endpoint registration"
+ "NLM: %@ Close of exhausted primary client returned: %@"
+ "NLM: %@ Close of failed PV client returned: %@"
+ "NLM: %@ Close of failed primary client returned: %@"
+ "NLM: %@ Close of failed secondary client returned: %@"
+ "NLM: %@ Closed"
+ "NLM: %@ Closed%@"
+ "NLM: %@ Closing client while an open is in flight (primary=%d secondary=%d)"
+ "NLM: %@ Closing primary client"
+ "NLM: %@ Closing secondary client first"
+ "NLM: %@ Connected address for transport %lu is no longer advertised; %lu resolver address(es) available"
+ "NLM: %@ Created Thread client during refresh, opening..."
+ "NLM: %@ Created WiFi client during refresh, opening..."
+ "NLM: %@ Created secondary CoAP client for Thread address: %{private}s"
+ "NLM: %@ Creating secondary client alongside primary, %lu secondary addresses available"
+ "NLM: %@ Disconnected link is no longer held by the transport; ignoring"
+ "NLM: %@ Effective address selection fell back to cache (primary=%{BOOL}d secondary=%{BOOL}d)"
+ "NLM: %@ Endpoint already registered, skipping"
+ "NLM: %@ Executing deferred endpoint registration"
+ "NLM: %@ Failed to close client for transport %ld: %@"
+ "NLM: %@ Failed to close dead primary client: %@"
+ "NLM: %@ Failed to close dead probe client: %@"
+ "NLM: %@ Failed to close dead secondary client: %@"
+ "NLM: %@ Failed to close secondary: %@"
+ "NLM: %@ Failed to close%@: %@"
+ "NLM: %@ Failed to close: %@"
+ "NLM: %@ Failed to get WiFi local endpoint: %@"
+ "NLM: %@ Failed to get secondary local endpoint: %@"
+ "NLM: %@ Failed to map WiFi IPv4 endpoint to IPv4-mapped IPv6"
+ "NLM: %@ Failed to open Thread client during refresh: %@"
+ "NLM: %@ Failed to open WiFi client during refresh: %@"
+ "NLM: %@ Failed to open primary client: %@"
+ "NLM: %@ Failed to open secondary client: %@"
+ "NLM: %@ Failed to register WiFi endpoint: %@"
+ "NLM: %@ Failed to register endpoint: %@"
+ "NLM: %@ Failed to start address resolver"
+ "NLM: %@ IPv6 address matches no local interface network, unknown"
+ "NLM: %@ Initial primary list is cache-only; arming stopgap latch at connect start"
+ "NLM: %@ Initial resolver complete in state %lu (not Opening), ignoring"
+ "NLM: %@ Last client disconnected, tearing down transport"
+ "NLM: %@ Live address arrived while awaiting initial resolve; applying inline instead of behind the deadlocked open operation"
+ "NLM: %@ Live primary IPs arrived off-queue while cache-only latch armed; arming grace timer to evaluate the cancel"
+ "NLM: %@ Live primary arrived %.3fs into cache-only attempt (>1s); canceling immediately"
+ "NLM: %@ Live primary arrived %.3fs into cache-only attempt; arming %.3fs grace timer"
+ "NLM: %@ Live update: bringing up missing primary client"
+ "NLM: %@ Live update: bringing up missing secondary client"
+ "NLM: %@ Local IPv4: %s:%u"
+ "NLM: %@ Local IPv6: [%s]:%u"
+ "NLM: %@ Lost advertisement — clearing WiFi/Thread flags"
+ "NLM: %@ Message %u - Dropping stale Thread response (WiFi already won)"
+ "NLM: %@ Message %u - Dropping stale WiFi response (Thread already won)"
+ "NLM: %@ Message %u - Rcvd via Thread (Received response in %.0fms)"
+ "NLM: %@ Message %u - Rcvd via Wi-Fi (Received response in %.0fms)"
+ "NLM: %@ Message %u - Rcvd via Wi-Fi (Received response in %.0fms, updating EstimatedRTT to %.0fms)"
+ "NLM: %@ Message %u - Send via Thread (No response from Wi-Fi, sending over Thread)"
+ "NLM: %@ Message %u - Send via Wi-Fi (Fallback timeout: %.0fms)"
+ "NLM: %@ Message %u - Thread failed (code %ld), Wi-Fi still outstanding"
+ "NLM: %@ Message %u - Thread failed after %.0fms (code %ld)"
+ "NLM: %@ Message %u - Thread failed late (code %ld), WiFi won"
+ "NLM: %@ Message %u - Wi-Fi error, racing over Thread"
+ "NLM: %@ Message %u - Wi-Fi failed (code %ld), Thread still outstanding"
+ "NLM: %@ Message %u - Wi-Fi failed after %.0fms (code %ld)"
+ "NLM: %@ Message %u - Wi-Fi failed late (code %ld), Thread won"
+ "NLM: %@ No CoAP client to send on; failing request"
+ "NLM: %@ No WiFi client to register"
+ "NLM: %@ No delegate to publish advertisement state — wifi=%{BOOL}d thread=%{BOOL}d"
+ "NLM: %@ No live %{public}s address to reopen on"
+ "NLM: %@ No secured client available for endpoint registration"
+ "NLM: %@ No secured client for WiFi registration"
+ "NLM: %@ No untried secondary addresses available, skipping secondary client creation"
+ "NLM: %@ Now closing primary client"
+ "NLM: %@ Now opening Thread client"
+ "NLM: %@ Only one transport available (WiFi:%@, Thread:%@), skipping registration"
+ "NLM: %@ Open Client after Resolve"
+ "NLM: %@ Opened (WiFi:%@, Thread:%@)"
+ "NLM: %@ Opening WiFi client first, then Thread"
+ "NLM: %@ Opening primary client"
+ "NLM: %@ Pair-verify complete, secured client: %@"
+ "NLM: %@ Pair-verify was Thread, registering WiFi endpoint"
+ "NLM: %@ Pair-verify was WiFi, registering Thread endpoint"
+ "NLM: %@ Primary CoAP client already exists, skipping creation"
+ "NLM: %@ Primary IPs exhausted; no more to try"
+ "NLM: %@ Primary client disconnected (error: %@), continuing with Secondary-only"
+ "NLM: %@ Primary client opened"
+ "NLM: %@ Probe on the accepted link on transport %ld failed: %ld (%lu attempt(s) left)"
+ "NLM: %@ Publishing advertisement state — wifi=%{BOOL}d thread=%{BOOL}d"
+ "NLM: %@ RTT tracking enabled on session"
+ "NLM: %@ Refresh resolved primary address: %{private}s"
+ "NLM: %@ Refresh resolved secondary address: %{private}s"
+ "NLM: %@ Refresh: found Thread address, creating client"
+ "NLM: %@ Refresh: found WiFi address, creating client"
+ "NLM: %@ Refresh: have Thread address, creating client"
+ "NLM: %@ Refresh: have WiFi address, creating client"
+ "NLM: %@ Refresh: primary IPs exhausted; no more to try"
+ "NLM: %@ Refresh: secondary IPs exhausted; no more to try"
+ "NLM: %@ Refresh: trying next primary IP after open failure"
+ "NLM: %@ Refresh: trying next secondary IP after open failure"
+ "NLM: %@ Registered endpoints arrived with no second link to accept"
+ "NLM: %@ Registering WiFi endpoint via secured Thread client"
+ "NLM: %@ Registering secondary endpoint [%02x%02x:...:%02x%02x]:%u (%zu bytes)"
+ "NLM: %@ Request failed: %@"
+ "NLM: %@ Requesting discovery reconfirm after ICMP port unreachable"
+ "NLM: %@ Requesting discovery reconfirm after failing to open"
+ "NLM: %@ Resolve completed in state %lu (not Opening), ignoring stale resolve"
+ "NLM: %@ Resolve discovered 0 addresses in state %lu (not Opening), ignoring"
+ "NLM: %@ Resolved '%{private}@' but can't print the address..."
+ "NLM: %@ Resolved '%{private}@' to %{private}s (%s, discovered %lu, tried %lu)"
+ "NLM: %@ Secondary CoAP client already exists, skipping creation"
+ "NLM: %@ Secondary IPs exhausted; no more to try"
+ "NLM: %@ Secondary client closed"
+ "NLM: %@ Secondary client disconnected (error: %@), continuing with Primary-only"
+ "NLM: %@ Secondary client opened"
+ "NLM: %@ Secured client (primary) disconnected, transferring to secondary"
+ "NLM: %@ Secured client (secondary) disconnected, transferring to primary"
+ "NLM: %@ Secured client disconnected and the accessory never acknowledged the other link, tearing down transport to re-verify"
+ "NLM: %@ Secured over Thread, WiFi not acknowledged: sending request via secondary client [MID:%u]"
+ "NLM: %@ Sending endpoint registration via secured client: %@"
+ "NLM: %@ Sending via primary only (secondary not registered) [MID:%u]"
+ "NLM: %@ Stale link on transport %ld: client %{BOOL}d, secured %{public}s, other %{BOOL}d connected %{BOOL}d registered %{BOOL}d, endpoint list %{BOOL}d, supports WiFi %{BOOL}d Thread %{BOOL}d"
+ "NLM: %@ Successfully registered WiFi endpoint, racing enabled!"
+ "NLM: %@ Successfully registered secondary endpoint"
+ "NLM: %@ Thread client opened during refresh"
+ "NLM: %@ Thread-only connection: creating secondary client only, coapClient will be nil"
+ "NLM: %@ Thread-only mode: closing secondary client"
+ "NLM: %@ Thread-only mode: opening secondary client"
+ "NLM: %@ Thread-only mode: sending request via secondary client [MID:%u]"
+ "NLM: %@ Transport capabilities - WiFi:%@ Thread:%@ KeepAlive:%@ EndpointList:%@"
+ "NLM: %@ Trying next primary IP after open failure"
+ "NLM: %@ Trying next secondary IP after open failure"
+ "NLM: %@ WiFi client opened, registering via secured Thread..."
+ "NLM: %@ _refreshIPAddresses - already have both clients, skipping"
+ "NLM: %@ _refreshIPAddresses - both clients alive, skipping"
+ "NLM: %@ _refreshIPAddresses - bringing up missing clients (needsPrimary=%d, needsSecondary=%d)"
+ "NLM: %@ _refreshIPAddresses - request in flight, deferring"
+ "NLM: %@ _refreshIPAddresses - tearing down dead Thread client"
+ "NLM: %@ _refreshIPAddresses - tearing down dead WiFi client"
+ "NLM: %@ advanceEndpoint: %@ picker exhausted"
+ "NLM: %@ advanceEndpoint: NLM disabled, no iteration"
+ "NLM: %@ advanceEndpoint: close already queued, not iterating"
+ "NLM: %@ advanceEndpoint: failed to open new %@ client: %@"
+ "NLM: %@ advanceEndpoint: no %@ client after build, cannot open"
+ "NLM: %@ advanceEndpoint: no active client to advance from"
+ "NLM: %@ advanceEndpoint: primary picker exhausted, retrying PV on secondary"
+ "NLM: %@ advanceEndpoint: swapping %@ client for fresh client at next IP"
+ "NLM: %@ applyResolverAddresses applied on queue (state=%lu primary=%lu secondary=%lu initialResolveCompleted=%{BOOL}d)"
+ "NLM: %@ applyResolverAddresses dropped empty delivery"
+ "NLM: %@ getLocalIPv4Endpoint called"
+ "NLM: %@ getLocalIPv6Endpoint called"
+ "NLM: %@ mergeWithNewTransport - names changed, recycling resolver"
+ "NLM: %@ mergeWithNewTransport - state Open, refreshing IP addresses (resolver browser-owned)"
+ "NLM: %@ mergeWithNewTransport - state is Open, refreshing IP addresses"
+ "NLM: %@ securedClient doesn't match either client, cannot register"
+ "NLM: %@ session local address family: %d (AF_INET=%d, AF_INET6=%d)"
+ "NLM: %{public}@ resolver:didUpdateAddresses: cache-only latch armed — forwarding off-queue to bypass Server queue held by pair-verify"
+ "NLM: <Ping id=%lu> received from accessory"
+ "NLM: All transports hit failure threshold; marking accessory unreachable"
+ "NLM: Attached to resolver for deviceID=%{public}@"
+ "NLM: Browser audit pass — active=%lu"
+ "NLM: Close transport client"
+ "NLM: Configured transport %@ with maxInterval %.1fs"
+ "NLM: Connectivity restored with no attribute database — updating accessories"
+ "NLM: Controller forwarding PV-failure deviceID=%{public}@ transport=%lu domain=%{public}@ code=%ld"
+ "NLM: Controller forwarding PV-success deviceID=%{public}@ transport=%lu"
+ "NLM: Controller forwarding Thread advertisement %@"
+ "NLM: Controller forwarding WiFi advertisement %@"
+ "NLM: Controller forwarding heartbeat on transport %ld"
+ "NLM: DNSServiceResolve SRV changed (hostChanged=%d portChanged=%d); rebuilding getaddrinfo pipeline"
+ "NLM: DNSServiceResolve callback err=%d"
+ "NLM: DNSServiceResolve setup failed err=%d"
+ "NLM: Failed to apply RTT sample %.3fs (error %d)\n"
+ "NLM: Heartbeat received for untracked transport %ld"
+ "NLM: Heartbeat received on transport %ld"
+ "NLM: Heartbeat received on transport %ld, connectionState=%ld"
+ "NLM: Heartbeat received on transport %ld, resetting missed flag"
+ "NLM: Heartbeat received while not connected — restoring connectivity"
+ "NLM: Invalid maxInterval for transport %ld"
+ "NLM: Missed heartbeat on transport %@, time since last: %.1fs"
+ "NLM: Missed heartbeat on transport %ld, expected %.1fs, since last %.1fs"
+ "NLM: No free slots in pending request array\n"
+ "NLM: No tracked transports with positive maxInterval — listener idle"
+ "NLM: PV-failure classify deviceID=%{public}@ transport=%lu domain=%{public}@ code=%ld evict=%d"
+ "NLM: PV-success cascade deviceID=%{public}@ transport=%lu"
+ "NLM: PV-success drop — no resolver attached for deviceID=%{public}@"
+ "NLM: Probe already in flight, rejecting new probe"
+ "NLM: Probe-driven recovery failure %lu/%lu for transport %ld: %@"
+ "NLM: Probe-driven recovery succeeded for transport %ld; clearing failure counter"
+ "NLM: Probe-driven recovery succeeded — restoring connectivity (state %lu → Connected)"
+ "NLM: RTT tracking array full (32 pending), evicting oldest for MID=%u\n"
+ "NLM: Re-advertisement (resolver path) deviceID=%{public}@, triggering updateReachability"
+ "NLM: Received Empty CON ping (MID=%d)"
+ "NLM: Received ping from unknown client"
+ "NLM: Rejecting negative RTT sample: %.3f\n"
+ "NLM: Resetting heartbeat timestamps to now"
+ "NLM: Restarting keep-alive listener"
+ "NLM: SecureTransportBase forwarding heartbeat on transport %ld"
+ "NLM: Send keep-alive probe"
+ "NLM: Sent Empty CON probe, MID=%lu"
+ "NLM: Server torn down before resolver:didUpdateAddresses: block ran on operationQueue for deviceID=%{public}@; dropping update"
+ "NLM: Starting keep-alive listener with %lu transports"
+ "NLM: Stopping keep-alive listener"
+ "NLM: Stopping keep-alive listener (dealloc)"
+ "NLM: Timer fired for transport %@, but heartbeat received %.1fs ago (within %.1fs window) — not a miss"
+ "NLM: Transport %ld controller was replaced before the close-client answer; dropping the decision"
+ "NLM: Transport %ld controller was replaced before the stale answer; dropping the decision"
+ "NLM: Transport %ld destination is unadvertised; closing session"
+ "NLM: Transport %ld destination is unadvertised; rebuilding the link, keeping the session"
+ "NLM: Transport %ld destination is unadvertised; transport not open, leaving the session"
+ "NLM: Transport %ld unknown close-client result %ld; closing session"
+ "NLM: Transport deallocated before RTT stats completion [MID:%u]"
+ "NLM: [%{private}@] Discarded probe failure (code %ld) for MID %u, outstanding MID %u"
+ "NLM: dnssd_getaddrinfo error event err=%d"
+ "NLM: dnssd_getaddrinfo_create failed"
+ "NLM: resolver update deviceID=%{public}@ hasPTR=%{public}d primary=%lu secondary=%lu was=%{public}d now=%{public}d"
+ "NLM: tried-key encoder received unsupported address family %u; upstream filter regression?"
+ "NetworkLinkManagement"
+ "No NFC tag connected to read NDEF from"
+ "No NFC tag connected, so there is nothing in the field"
+ "No active CoAP session"
+ "No active session"
+ "No consent %.1fs after the pre-warmed M4; releasing the NFC reader until the commit"
+ "No delegate to check for an existing accessory; reporting already-paired"
+ "No pre-warm tag held and reader not cleanly searching; starting NFC discovery for the committed pairing"
+ "No pre-warm tag held; reusing the already-searching reader for the committed pairing"
+ "Not all blocks have ETag option\n"
+ "Not restoring HH2 controller key %@ from the back up list"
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
+ "Pair Setup completed with err: %d, MFi Cert %@"
+ "Pair verify TLK not available on demand - failing pair setup"
+ "Pair verify TLK unavailable: %@"
+ "Pair-setup after M4, flags %08X productData %@"
+ "Pair-setup ended during the TLK request; not creating its session"
+ "Pair-setup stopped while M5 waited for network credentials; not sending M5"
+ "Pair-setup stopped while M5 was being assembled; not sending M5"
+ "Pair-setup: M5 failed, ending pair-setup: %{public}s"
+ "Pair-setup: session wrapper released before %{public}s; not continuing"
+ "Pre-warm AID selection failed: %{public}@ %ld"
+ "Pre-warm NFC discovery stopped: reader is unavailable, re-arming would not help"
+ "Pre-warm NFC reader still refused as busy after %lu retries; stopping pre-warm"
+ "Pre-warm transition [%{public}s]: prewarming=%d searching=%d rearmCount=%lu/%lu hasReaderSession=%d hasDetectedServer=%d pairingInFlight=%d busyRetry=%lu/%lu"
+ "Pre-warmed pair-setup committed without a pairing request; M5 won't wait for credentials"
+ "Pre-warmed tag left the field before consent; failing the commit for a re-tap"
+ "Pre-warmed tag left the field before consent; releasing the NFC reader until the commit is ready for a re-tap"
+ "PreferredNetworkUpdated"
+ "Primary"
+ "PropVal"
+ "Proxy loop detected '%s'\n"
+ "Proxy return has bad hop limit count '%zu'\n"
+ "Proxy-%s code %d.%02d handler not supported\n"
+ "Proxy-%s support not configured\n"
+ "Proxy-Scheme requires Uri-Host\n"
+ "Proxy-URI not decodable\n"
+ "Q-Block1"
+ "Q-Block2"
+ "Q\xd1"
+ "Re-arming for another pairing attempt on a re-detected tag (from state %lu)"
+ "Re-arming the NFC reader for a commit waiting for its tag"
+ "Read NDEF from the connected tag: %lu HomeKit URL(s), MFi token: %{BOOL}d"
+ "Reader session torn down while holding a tag; no longer claiming one"
+ "Reading a detected tag's contents; keeping its reader session for the committed pairing"
+ "Reading the detected tag's NDEF before pair-setup selects the HAP AID"
+ "Ready to commit: the MFi roll and network credentials M5 waits on have settled (credential budget spent: %{bool,public}d)"
+ "Reaping stale detected NFC server (%{public}s)"
+ "Received nack for message id %i with reason %d but no matching sent message, ignoring"
+ "Received ping with message id %i but session has no app data"
+ "Refusing AES-CCM pair-setup: primary resident does not support ECDSA keys (featureFlags=0x%llx)"
+ "Refusing AES-CCM pair-setup: primary resident does not support ECDSA keys (featureFlags=0x%x)"
+ "Refusing AES-CCM pair-setup: primary resident does not support ECDSA keys (features=0x%llx)"
+ "Refusing NFC AES-CCM pair-setup: primary resident does not support ECDSA keys"
+ "Registry: audit reconciling orphan PTR for deviceID=%{public}@ — recreating resolver from retained serviceName"
+ "Registry: cleaned up resolver for empty+idle deviceID=%{public}@"
+ "Registry: created resolver for deviceID=%{public}@ serviceName='%{private}@'"
+ "Registry: removeResolverForDeviceID no-op for unknown deviceID=%{public}@"
+ "Registry: removed resolver for deviceID=%{public}@"
+ "Registry: updateCachedAddresses no-op for unknown deviceID=%{public}@"
+ "Rejecting cache record for device %{public}@: version type=%{public}@ expected=%ld"
+ "Releasing the NFC reader after M4; the commit re-runs pair-setup on the tag"
+ "Reliable: type != CON\n"
+ "Replaced option Q-Block1 with Block1\n"
+ "Replaced option Q-Block2 with Block2\n"
+ "Request-Tag"
+ "Resolver pipeline failed"
+ "Resolver timed out before first update"
+ "Resolver: abandoning retry ladder at rung %lu on stop for deviceID=%{public}@"
+ "Resolver: attachDelegate for deviceID=%{public}@ -> %lu delegate(s), snapshot primary=%lu secondary=%lu"
+ "Resolver: audit found unsubscribed resolver for deviceID=%{public}@ (pipelineStarted=%d tornDown=%d); starting retry ladder"
+ "Resolver: cachedIP %{public}@ deviceID=%{public}@ transport=%lu"
+ "Resolver: cachedIPDidUpdate no-op (same pointer) deviceID=%{public}@ transport=%lu"
+ "Resolver: dropping IPv6 address from primary list (IPv4-only policy) for deviceID=%{public}@"
+ "Resolver: fanned out update for deviceID=%{public}@ to %lu delegate(s) (primary=%lu secondary=%lu)"
+ "Resolver: first delivery for deviceID=%{public}@ (primary=%lu secondary=%lu)"
+ "Resolver: pipeline arm FAILED for deviceID=%{public}@ serviceName='%{private}@' (factory returned nil; not subscribed)"
+ "Resolver: pipeline armed for deviceID=%{public}@ serviceName='%{private}@' (subscribed; rung=%lu everDelivered=%d)"
+ "Resolver: pipeline delivered error for deviceID=%{public}@ domain=%{public}@ code=%ld dnssd=%{public}@ marker=%ld voidsSubscription=%d"
+ "Resolver: retry ladder exhausted for deviceID=%{public}@ after %lu attempts; deferring to audit"
+ "Resolver: retry rung firing for deviceID=%{public}@ (attempt %lu)"
+ "Resolver: scheduling retry rung %lu/%lu in %.2fs for deviceID=%{public}@"
+ "Resolver: serviceName updated for deviceID=%{public}@ to '%{private}@'"
+ "Resolver: skipping unknown IPv6 address, accessory advertises IPv4, for deviceID=%{public}@"
+ "Resolver: torn down pipeline for deviceID=%{public}@"
+ "Retrieved Thread mesh local prefix: %{private}@"
+ "Returning ECDSA local pairing identity for security session: %@, with error: %@"
+ "Reusing NFC accessory server %@ for the re-detected tag"
+ "Reusing the already-detected NFC tag for the committed pairing"
+ "S"
+ "SPAKE2+ session asked at M4 for a tap-time MFi token; have one: %{BOOL}d"
+ "SPAKE2+ session requested pair verify TLK"
+ "Scheme"
+ "Secondary"
+ "Secure Transport: Ignoring ECDSA pair verify success from a previous open"
+ "Secure Transport: Ignoring ECDSA session failure from a previous open"
+ "Secure Transport: Ignoring open of a stale security session"
+ "Secure Transport: Not closing after ECDSA session failure; transport is owned elsewhere"
+ "Server app version of updated PDU\n"
+ "Session keep-alive detected missed heartbeats on all transports"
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
+ "Tearing down session as a result of disconnect with completion call"
+ "Testing for Extended Token support\n"
+ "Thread credentials required for pair-setup are unavailable"
+ "Thread mesh local prefix property not found in response"
+ "Timed out waiting for Thread credential pre-warm before M5"
+ "Timed out, Not handling pending Bonjour for %{public}@, as session restore is active"
+ "Token reused - see https://rfc-editor.org/rfc/rfc9175.html#section-4.2\n"
+ "Too Many Requests"
+ "Too many missing blocks"
+ "Tuple change for CID failed\n"
+ "UDP "
+ "Unknown HAPAVCStreamingControlCommand %ld"
+ "Unknown HAPAVCStreamingControlStatus %ld"
+ "Unknown HAPAVCViewerRegistrationOperation %ld"
+ "Unknown HAPErrorStatusCode %ld"
+ "Unknown HAPIPAddressVersion %ld"
+ "Unknown HAPMetricEventBluetoothVersionType %ld"
+ "Unknown HAPMetricEventPowerSourcesEnum %ld"
+ "Unknown HAPMetricEventWiFiVersionType %ld"
+ "Unknown HAPSessionKeepAliveTransportType %ld"
+ "Unknown HAPStabilityMetricsBootReasonType %ld"
+ "Unknown HAPStabilityMetricsHardwareFaultType %ld"
+ "Unknown nack reason %d, treating as not deliverable"
+ "Unpair: evicted cache entry deviceID=%{public}@"
+ "Unprocessable"
+ "Unsupported URI type %d\n"
+ "Unsupported local address family"
+ "Uri"
+ "Using Pairing Identity: %{public}@"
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
+ "[%{public}@] Attempting to derive HDS keys without an active session"
+ "[%{public}@] Commit already waiting for the tag; keeping the session it readied"
+ "[%{public}@] Commit on a released reader; readying M5 before asking for the tag again"
+ "[%{public}@] Could not read NDEF from the connected tag (read supported: %{BOOL}d): %{public}@"
+ "[%{public}@] Declining the uncertified prompt of a superseded SPAKE2+ session"
+ "[%{public}@] Delegate does not support accessoryServer:pairVerifyTLKWithError:"
+ "[%{public}@] Disconnect request is not supported for %{public}@"
+ "[%{public}@] Dropping exchange data from a pair-setup session that is no longer current"
+ "[%{public}@] Dropping existing-accessory check result after pair-setup teardown"
+ "[%{public}@] Dropping tag contents read on a stale/replaced NFC reader session"
+ "[%{public}@] Dropping the ready notice of a commit that is no longer waiting for its tag"
+ "[%{public}@] Dropping the ready notice of a commit whose tag is already back"
+ "[%{public}@] Failed to derive HDS keys from foreign pair-verify session: %@"
+ "[%{public}@] Failed to disconnect tag: %{public}@ %ld"
+ "[%{public}@] Failed to remove accessory from keychain with error domain=%{public}@, code=%ld"
+ "[%{public}@] Failed to remove existing pairing key with error domain=%{public}@, code=%ld"
+ "[%{public}@] Failed to remove the pairing identity backups: %ld"
+ "[%{public}@] Failed to select HAP AID: %{public}@ %ld"
+ "[%{public}@] Failed to start reader session: %{public}@ %ld"
+ "[%{public}@] Failed to update keychain item to set invisible with error: %@"
+ "[%{public}@] Failed to update keychain item to set invisible with error: %d"
+ "[%{public}@] Failing HAP Browser instantiation - nil delegate"
+ "[%{public}@] Forwarding emulated tag's prefetched MFi software token to NFC server"
+ "[%{public}@] Forwarding emulated tag's prefetched MFi software token to reused NFC server"
+ "[%{public}@] Found thread accessory with server ID known = %d paired = %d"
+ "[%{public}@] HAPMetadataCharacteristic %@(%@): description: %@"
+ "[%{public}@] HAPMetadataUnit %@: description: %@"
+ "[%{public}@] HDS key derivation failed (pairedServer=%p controller=%p secureTransport=%p)"
+ "[%{public}@] HDS key derivation failed: no security session on HAP2 secure transport"
+ "[%{public}@] HDS peer address unavailable (pairedServer=%p controller=%p secureTransport=%p coapTransport=%p)"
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
+ "[%{public}@] Invalid cachedPrimaryData type for device %{public}@"
+ "[%{public}@] Invalid cachedSecondaryData type for device %{public}@"
+ "[%{public}@] Invalid or missing configurationInfo for device %{public}@"
+ "[%{public}@] Joining the %{public}@ credential fetch already in flight for this pairing"
+ "[%{public}@] Keeping the MFi token an earlier M4 carried; not replacing it with this one (%lu bytes)"
+ "[%{public}@] Keeping the MFi token being rolled (%lu bytes) for any later pass over the tag"
+ "[%{public}@] Legacy WAC accessory Bonjour event - hasPairings %d continuingLegacyPairing: %d"
+ "[%{public}@] M5 still waiting on an MFi roll or network credentials %.1fs after M4; releasing the NFC reader until they arrive"
+ "[%{public}@] MFi roll and network credentials settled; asking the browser for the tag"
+ "[%{public}@] NFC discovery already searching; the commit's tag is detected on it"
+ "[%{public}@] NFC discovery requested (awaiting nfcd confirmation)"
+ "[%{public}@] NFC presence check failed (treating the tag as present: %{public}d): %{public}@"
+ "[%{public}@] NFC reader already holds a detected tag; the commit pairs on it"
+ "[%{public}@] NFC reader session ended: nfcd made the reader unavailable to protect the hardware: %@"
+ "[%{public}@] NFC reader session ended: reader became unavailable to protect the hardware: %@"
+ "[%{public}@] NFC server finished pairing; releasing its claim on the reader session"
+ "[%{public}@] NFC server released the tag after M4; ending the reader session"
+ "[%{public}@] NFC server started pairing; its reader session is now in use"
+ "[%{public}@] No NFC tag connected to read NDEF from"
+ "[%{public}@] No NFC tag connected, so there is nothing in the field"
+ "[%{public}@] No consent %.1fs after the pre-warmed M4; releasing the NFC reader until the commit"
+ "[%{public}@] No delegate to check for an existing accessory; reporting already-paired"
+ "[%{public}@] No pre-warm tag held and reader not cleanly searching; starting NFC discovery for the committed pairing"
+ "[%{public}@] No pre-warm tag held; reusing the already-searching reader for the committed pairing"
+ "[%{public}@] Not restoring HH2 controller key %@ from the back up list"
+ "[%{public}@] Not starting pair-setup: the pairing ended during AID selection (state %lu)"
+ "[%{public}@] Pair Setup completed with err: %d, MFi Cert %@"
+ "[%{public}@] Pair verify TLK unavailable: %@"
+ "[%{public}@] Pair-setup after M4, flags %08X productData %@"
+ "[%{public}@] Pair-setup ended during the TLK request; not creating its session"
+ "[%{public}@] Pre-warm AID selection failed: %{public}@ %ld"
+ "[%{public}@] Pre-warm NFC discovery stopped: reader is unavailable, re-arming would not help"
+ "[%{public}@] Pre-warm NFC reader still refused as busy after %lu retries; stopping pre-warm"
+ "[%{public}@] Pre-warm transition [%{public}s]: prewarming=%d searching=%d rearmCount=%lu/%lu hasReaderSession=%d hasDetectedServer=%d pairingInFlight=%d busyRetry=%lu/%lu"
+ "[%{public}@] Pre-warmed tag left the field before consent; failing the commit for a re-tap"
+ "[%{public}@] Pre-warmed tag left the field before consent; releasing the NFC reader until the commit is ready for a re-tap"
+ "[%{public}@] Re-arming for another pairing attempt on a re-detected tag (from state %lu)"
+ "[%{public}@] Re-arming the NFC reader for a commit waiting for its tag"
+ "[%{public}@] Read NDEF from the connected tag: %lu HomeKit URL(s), MFi token: %{BOOL}d"
+ "[%{public}@] Reader session torn down while holding a tag; no longer claiming one"
+ "[%{public}@] Reading a detected tag's contents; keeping its reader session for the committed pairing"
+ "[%{public}@] Reading the detected tag's NDEF before pair-setup selects the HAP AID"
+ "[%{public}@] Reaping stale detected NFC server (%{public}s)"
+ "[%{public}@] Refusing AES-CCM pair-setup: primary resident does not support ECDSA keys (featureFlags=0x%llx)"
+ "[%{public}@] Refusing AES-CCM pair-setup: primary resident does not support ECDSA keys (featureFlags=0x%x)"
+ "[%{public}@] Refusing AES-CCM pair-setup: primary resident does not support ECDSA keys (features=0x%llx)"
+ "[%{public}@] Refusing NFC AES-CCM pair-setup: primary resident does not support ECDSA keys"
+ "[%{public}@] Rejecting cache record for device %{public}@: version type=%{public}@ expected=%ld"
+ "[%{public}@] Releasing the NFC reader after M4; the commit re-runs pair-setup on the tag"
+ "[%{public}@] Returning ECDSA local pairing identity for security session: %@, with error: %@"
+ "[%{public}@] Reusing NFC accessory server %@ for the re-detected tag"
+ "[%{public}@] Reusing the already-detected NFC tag for the committed pairing"
+ "[%{public}@] SPAKE2+ session asked at M4 for a tap-time MFi token; have one: %{BOOL}d"
+ "[%{public}@] SPAKE2+ session requested pair verify TLK"
+ "[%{public}@] Skipping the busy retry; NFC discovery was stopped or already restarted"
+ "[%{public}@] Starting the pair-setup session readied while the commit waited for its tag"
+ "[%{public}@] Surfacing the NFC server without tag contents: %{public}@ %ld"
+ "[%{public}@] Tag detected while a pairing is in flight; keeping the pairing server"
+ "[%{public}@] Tearing down session as a result of disconnect with completion call"
+ "[%{public}@] Timed out, Not handling pending Bonjour for %{public}@, as session restore is active"
+ "[%{public}@] [IP Accessory Server HTTP Client] Failed to get self address %d client ref %p"
+ "[%{public}@] [Timing] MFi token validate+roll: %ldms completed=%d error=%{public}@/%ld"
+ "[%{public}@] [Timing] NFC existing-accessory check: %.2fms"
+ "[%{public}@] [Timing] Waited %.2fms for consent (idle, excluded from work total; overlaps the pre-consent MFi roll)"
+ "[%{public}@] configureKeepAliveListener called -- NOP"
+ "[%{public}@] didRegisterTransportEndpoints called -- NOP"
+ "[%{public}@] nfcd refused the NFC reader arm as busy again (attempt %lu of %lu)"
+ "[%{public}@] nfcd refused the NFC reader arm as busy; retrying every %.0fms, up to %lu times"
+ "[%{public}@] nfcd refused the start: reader is unavailable (cooling down, or device too hot)"
+ "[%{public}@] nfcd still refuses the NFC reader as busy after %lu retries; giving up"
+ "[IP Accessory Server HTTP Client] Failed to get self address %d client ref %p"
+ "[Timing] MFi token validate+roll: %ldms completed=%d error=%{public}@/%ld"
+ "[Timing] NFC existing-accessory check: %.2fms"
+ "[Timing] Waited %.2fms for consent (idle, excluded from work total; overlaps the pre-consent MFi roll)"
+ "adaptiveTimeout"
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
+ "cachedIPDidUpdate persisted deviceID=%{public}@ transport=%lu op=%{public}@"
+ "cachedPrimaryData"
+ "cachedSecondaryData"
+ "call custom handler for resource '%*.*s' (3)\n"
+ "call custom handler for resource '%*.*s' (4)\n"
+ "call handler for pseudo resource '%*.*s' (3)\n"
+ "cannot send response for mid=0x%04x\n"
+ "ch"
+ "clear"
+ "cleared"
+ "coap"
+ "coap+tcp"
+ "coap+tcp URI scheme not supported in this version of libcoap\n"
+ "coap+ws"
+ "coap+ws URI scheme not supported in this version of libcoap\n"
+ "coap-client"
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
+ "coap_session_create_client"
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
+ "com.apple.CoreHAP.HAP2.BrowserResolverRegistry.audit"
+ "com.apple.CoreHAP.HAP2.workloop.0"
+ "com.apple.CoreHAP.HAP2.workloop.1"
+ "com.apple.CoreHAP.HAP2ThreadNetworkUtil.events"
+ "com.apple.HomeKit.daemon.Accessory.CHM"
+ "com.apple.HomeKit.daemon.Accessory.CHM.Recovery"
+ "commitNeedsTag"
+ "configurationInfo"
+ "configureKeepAliveListener called -- NOP"
+ "connection lost before consent"
+ "could not create response PDU\n"
+ "create new subscription %p key 0x%02x%02x%02x%02x\n"
+ "deriveSessionKeyWithSalt:info:error: returned nil without error"
+ "detectedServerReused"
+ "deviationRTT"
+ "deviceID=%{public}@ fast-set hasThreadAdvertisement=%{public}d"
+ "deviceID=%{public}@ fast-set hasWiFiAdvertisement=%{public}d"
+ "didRegisterTransportEndpoints called -- NOP"
+ "dropped ACK with request code (%d.%02d)\n"
+ "dropped client"
+ "errorCode=%d"
+ "errorCode=%d hosttarget=%s"
+ "estimatedRTT"
+ "found Block option, block is BERT, block nr. %u (%zu)\n"
+ "found Block option, block is BERT, block nr. %u, M %d\n"
+ "found Block option, block size is %u, block nr. %u\n"
+ "found Block option, block size is %u, block nr. %u, M %d\n"
+ "getifaddrs failed: %s"
+ "got RST for mid=0x%04x\n"
+ "handle_request: Invalid PDU response code (%d.%02d)\n"
+ "hap2.resolver.propertyLock.%@"
+ "hasDiscoveryAdvertisement=YES(ptr) deviceID=%{public}@"
+ "hasThreadAdvertisement=YES(ptr) deviceID=%{public}@"
+ "hasWiFiAdvertisement=YES(ptr) deviceID=%{public}@"
+ "hnd_get_wellknown_lkd"
+ "honoured"
+ "http"
+ "https"
+ "ignoring request to change Block size from %u to %u\n"
+ "ignoring request to increase Block size, (%u > %u)\n"
+ "ignoring request to increase Block size, next block is not aligned on requested block size boundary. (%zu x %u mod %u = %zu != 0)\n"
+ "init(startTime:)"
+ "interfaceName"
+ "invalid"
+ "isThread"
+ "len <= (size_t)wkc_len"
+ "mcast delay: insufficient memory\n"
+ "mid >= 0 && mid <= 0xffff"
+ "mt"
+ "n <= length"
+ "networks"
+ "new Block size is %u, block number %u completed\n"
+ "next_option != NULL"
+ "nfcd"
+ "nfcd refused the NFC reader arm as busy again (attempt %lu of %lu)"
+ "nfcd refused the NFC reader arm as busy; retrying every %.0fms, up to %lu times"
+ "nfcd refused the start: reader is unavailable (cooling down, or device too hot)"
+ "nfcd still refuses the NFC reader as busy after %lu retries; giving up"
+ "none"
+ "not enough space, even the smallest block does not fit (1)\n"
+ "not enough space, even the smallest block does not fit (2)\n"
+ "not enough space, even the smallest block does not fit (3)\n"
+ "not honoured"
+ "observe: unexpected action %d\n"
+ "option != NULL"
+ "other link"
+ "pdu->data"
+ "pdu->hdr_size == 2"
+ "readerReleasedAfterFailure"
+ "readerReleasedAtM4"
+ "readerStartRequested"
+ "removed subscription %p with token '%s' key 0x%02x%02x%02x%02x\n"
+ "replaced by a tag with a different setup payload"
+ "resolverRegistry"
+ "resource->context == NULL"
+ "resource->subscribers"
+ "s->ref > 1"
+ "secondary"
+ "secondary-coap-client"
+ "selectedMaxInterval"
+ "selectedMinInterval"
+ "serverFinishedPairing"
+ "serverStartedPairing"
+ "session->ref == 1"
+ "sessionLossCount"
+ "set"
+ "setIPCache ignored — initialization from cache has already run"
+ "setupEventSubscriptions: CoreThreadRadio framework not available"
+ "setup_block_b"
+ "size+1 != 0"
+ "stale link"
+ "start <= total"
+ "supported"
+ "threadConnectivityState"
+ "threadRecoveryAttemptCount"
+ "threadRestartCount"
+ "threadTransportLossCount"
+ "type <= 0x3"
+ "unsupported"
+ "v16@?0@\"NSArray\"8"
+ "v16@?0@?<v@?@\"NSData\"@\"NSString\"@\"HAPAdditionalWifiData\"@\"NSError\">8"
+ "v16@?0i8i12"
+ "v16@?0q8"
+ "v24@?0@\"HAP2CoAPClient\"8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16"
+ "v24@?0@\"HAPNFCTagContents\"8@\"NSError\"16"
+ "v24@?0^@8Q16"
+ "v24@?0^{coap_context_t={coap_opt_filter_t=S[2S][6C]}^{coap_resource_t}^{coap_resource_t}^{coap_resource_t}^?Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^vI^?^?^?^?^v{coap_dtls_spsk_t=CC[6C]^?^v^?^v{coap_dtls_spsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}IIIIIIQ^{coap_cache_entry_t}^SQ^vI{fd_set=[32i]}{fd_set=[32i]}{fd_set=[32i]}[64^{coap_socket_t}]ICCCCI}8^{coap_session_t=iiiIQQQ{coap_addr_hash_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}Si}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I}{coap_sockaddr_un=C[27c]})}[3{?=^?^?^?^?}]}^{coap_endpoint_t}^{coap_context_t}^vSCCi^{coap_queue_t}^{coap_lg_xmit_t}^{coap_lg_crcv_t}^{coap_lg_srcv_t}Q[8C]Q^{coap_pdu_t}QQQQQ{coap_dtls_cpsk_t=CCC[5C]^?^v*{coap_dtls_cpsk_info_t={coap_bin_const_t=Q*}{coap_bin_const_t=Q*}}}^{coap_bin_const_t}^{coap_bin_const_t}^{coap_bin_const_t}^v{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}SS{coap_fixed_point_t=SS}IIiIICCCCCCCCCCiIQ^{coap_bin_const_t}^{coap_bin_const_t}iii^{coap_bin_const_t}dddIddddCddI[32{?=SdC}]}16"
+ "v24@?0{shared_ptr<CtrXPC::Event>=^{Event}^{__shared_weak_count}}8"
+ "v28@?0@\"NSData\"8S16@\"NSError\"20"
+ "v32@?0@\"NSData\"8@\"NSString\"16@\"NSError\"24"
+ "v:Reliable c:%s {"
+ "v:WebSocket c:%s {"
+ "version"
+ "wifi"
+ "wifiConnectivityState"
+ "wifiRecoveryAttemptCount"
+ "wifiRestartCount"
+ "wifiTransportLossCount"
+ "x-hm"
+ "\x81\xf0\xe1!"
+ "\x8b"
+ "\x91"
+ "\xf0!\xf0A"
- " DTLS"
- " NONE"
- " TCP "
- " TLS "
- " UDP "
- "!Aq"
- "\"5"
- "%@ '%{private}@' resolves to %lu address(es), %@"
- "%@ Browser fast-set hasDiscoveryAdvertisement=%{public}d"
- "%@ Failed to fetch ECDSA controller key for %@: %@"
- "%@ Failed to fetch ECDSA key for peer %@: %@"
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
- "&"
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
- "<HAPAVCViewerRegistrationRequest sessionIdentifier=%@, viewerParticipantID=%@, viewerNegotiationBlob=%@>"
- "<HAPCameraBufferActivityCommandRequest start=%@, duration=%@, activity=%@>"
- "<HAPCameraVideoStreamCapabilities identifier=%@, quality=%@, width=%@, height=%@, framesPerSecond=%@, averageBitrate=%@, peakBitrate=%@>"
- "<HAPWebRTCOfferOptions SFrameEnabled=%@>"
- "<libcoap> Unknown log level (%u) for message: %{private}s"
- "Also setting SO_TRAFFIC_CLASS to %d (mapped from DSCP %d)\n"
- "Block-wise-Transfer"
- "CIPH"
- "COAP_PROTO_RELIABLE(session->proto)"
- "Cancelling discovery timeout timer"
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
- "HAPAVCNegotiationStatusBusy"
- "HAPAVCNegotiationStatusUnknownSessionIdentifier"
- "HAPMetadataCharacteristic %@(%@):  description: %@"
- "HAPMetadataUnit %@:  description: %@"
- "Initialized HAPNFCReaderSession with delegate: %@"
- "Invalid socket file descriptor (fd = -1).\n"
- "Key Bag Pairing Identity to derive ECDSA Key: %@"
- "Legacy WAC accessory Bonjour event - hasPairings %d  continuingLegacyPairing: %d"
- "MFi early-auth: DISMISSED — M4 sent a full token (%ld bytes), not the primed hash; abandoning tap-time validate+roll, validating M4 token"
- "MFi early-auth: M4 hash verified and validate+roll already finished — using its result for M5"
- "MSG_CTRUNC "
- "MSG_TRUNC "
- "NFC discovery started successfully"
- "NFC reader session started"
- "NFC tag detection timed out after %.0f seconds"
- "No NFC tag detected within %.0f seconds"
- "No pre-warm tag held; restarting NFC discovery with a fresh detection window for the committed pairing"
- "Pair Setup completed with err: %d,  MFi Cert %@"
- "Pair-setup M6 bad status %hhu"
- "Pair-setup after M4, flags %08X  productData %@"
- "Pair-setup: M5: Unable to retrieve pairing identity: %s"
- "Pipe closed unexpectedly"
- "Pre-warm AID selection failed (non-fatal): %@"
- "Pre-warm transition [%{public}s]: prewarming=%d searching=%d rearmCount=%lu/%lu hasReaderSession=%d hasDetectedServer=%d"
- "Pre-warming Thread credentials during M1"
- "Pre-warming WiFi credentials during M1"
- "Q\xc1"
- "Reaping stale pre-warm-detected NFC server (connection lost before consent)"
- "Returning ECDSA local pairng identity for security session: %@, with error: %@"
- "Secure Transport PairVerify: Timed out waiting for ECDSA key for peer %@"
- "Secure Transport PairVerify: Timed out waiting for local ECDSA pair-setup identity"
- "Secure Transport PairVerify: Timed out waiting for local pairing identity"
- "Secure Transport PairVerify: Timed out waiting for remote pairing identity"
- "Secure Transport: Finished force closing after ECDSA pair verify failure"
- "Secure Transport: Finished force closing after ECDSA session failure"
- "Setting IPV6_TCLASS to 0x%x (DSCP %d)\n"
- "Setting IP_TOS to 0x%x (DSCP %d)\n"
- "Skipping network credential pre-warming - accessory does not support AES-CCM"
- "Starting %.0f-second timeout timer for tag detection"
- "TLK not available for NFC pair-setup"
- "TX: "
- "Timed out,  Not handling pending Bonjour for %{public}@, as session restore is active"
- "Unsupported address family for DSCP/AQM. Sending without it.\n"
- "Using ECDSA Controller Pairing Identity: %@"
- "Using Pairing Identity: %@"
- "Using connected socket path (msg_name=NULL).\n"
- "Using unconnected socket path (msg_name set).\n"
- "[%{public}@] Cancelling discovery timeout timer"
- "[%{public}@] Delegate does not support requestPairVerifyTLKWithCompletion: - cannot proceed with NFC pair-setup"
- "[%{public}@] ECDSA pairing key already exists for peer; reporting already-paired"
- "[%{public}@] Failed to disconnect tag: %@"
- "[%{public}@] Failed to select HAP AID: %@"
- "[%{public}@] Failed to start reader session: %@"
- "[%{public}@] Failed to updated keychain item to set invisible with error: %@"
- "[%{public}@] Failed to updated keychain item to set invisible with error: %d"
- "[%{public}@] Failing HAP Browser instantioation - nil delegate"
- "[%{public}@] HAPMetadataCharacteristic %@(%@):  description: %@"
- "[%{public}@] HAPMetadataUnit %@:  description: %@"
- "[%{public}@] Initialized HAPNFCReaderSession with delegate: %@"
- "[%{public}@] Legacy WAC accessory Bonjour event - hasPairings %d  continuingLegacyPairing: %d"
- "[%{public}@] NFC discovery started successfully"
- "[%{public}@] NFC reader session started"
- "[%{public}@] NFC tag detection timed out after %.0f seconds"
- "[%{public}@] No pre-warm tag held; restarting NFC discovery with a fresh detection window for the committed pairing"
- "[%{public}@] Pair Setup completed with err: %d,  MFi Cert %@"
- "[%{public}@] Pair-setup after M4, flags %08X  productData %@"
- "[%{public}@] Pre-warm AID selection failed (non-fatal): %@"
- "[%{public}@] Pre-warm transition [%{public}s]: prewarming=%d searching=%d rearmCount=%lu/%lu hasReaderSession=%d hasDetectedServer=%d"
- "[%{public}@] Reaping stale pre-warm-detected NFC server (connection lost before consent)"
- "[%{public}@] Returning ECDSA local pairng identity for security session: %@, with error: %@"
- "[%{public}@] Starting %.0f-second timeout timer for tag detection"
- "[%{public}@] Timed out,  Not handling pending Bonjour for %{public}@, as session restore is active"
- "[%{public}@] [Timing] NFC duplicate existence-check: %.2fms"
- "[%{public}@] [Timing] Waited %.2fms for consent (idle, excluded from work total)"
- "[Timing] NFC duplicate existence-check: %.2fms"
- "[Timing] Waited %.2fms for consent (idle, excluded from work total)"
- "]\n"
- "aborting"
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
- "readerArmed"
- "removed observer tid %s\n"
- "resource.c"
- "resp->used_size <= resp->max_size"
- "response == NULL"
- "sock"
- "trying first address"
- "v24@?0@\"HAP2CoAPClient\"8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}Ii}16"
- "v24@?0^{coap_context_t=[6S]^{coap_resource_t}^{coap_resource_t}^{coap_async_state_t}Q^{coap_queue_t}^{coap_endpoint_t}^{coap_session_t}^?^?^?^?^?^?^?^?^?^?^v*Q*QIIIII^v}8^{coap_session_t=CCCIII{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{UT_hash_handle=^{UT_hash_table}^v^v^{UT_hash_handle}^{UT_hash_handle}^vII}{coap_addr_tuple_t={coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}{coap_address_t=I(?={sockaddr=CC[14c]}{sockaddr_in=CCS{in_addr=I}[8c]}{sockaddr_in6=CCSI{in6_addr=(?=[16C][8S][4I])}I})}}i{coap_socket_t=iS^{coap_session_t}^{coap_endpoint_t}}^{coap_endpoint_t}^{coap_context_t}^vSCi^{coap_queue_t}Q[8C]Q^{coap_pdu_t}QQQQQ*Q*Q^vI{coap_fixed_point_t=SS}{coap_fixed_point_t=SS}Ii}16"
- "\x81\xf0\xb1!"
- "\x8a"
- "\xd1"
```
