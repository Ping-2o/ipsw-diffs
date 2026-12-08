## HomeKitMatter

> `/System/Library/PrivateFrameworks/HomeKitMatter.framework/HomeKitMatter`

```diff

-1493.1.5.1.1
-  __TEXT.__text: 0x1813cc
-  __TEXT.__objc_methlist: 0xad0c
-  __TEXT.__const: 0x298
+1535.3.8.1.102
+  __TEXT.__text: 0x192128
+  __TEXT.__objc_methlist: 0xb2fc
+  __TEXT.__const: 0x2a8
   __TEXT.__dlopen_cstrs: 0x58
-  __TEXT.__gcc_except_tab: 0x302c
-  __TEXT.__cstring: 0x6ed0
-  __TEXT.__oslogstring: 0x4f542
+  __TEXT.__gcc_except_tab: 0x33e0
+  __TEXT.__cstring: 0x73ea
+  __TEXT.__oslogstring: 0x53026
   __TEXT.__ustring: 0x68
-  __TEXT.__unwind_info: 0x3160
+  __TEXT.__unwind_info: 0x33b8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x48f0
-  __DATA_CONST.__objc_classlist: 0x458
+  __DATA_CONST.__const: 0x4da8
+  __DATA_CONST.__objc_classlist: 0x460
   __DATA_CONST.__objc_catlist: 0x50
   __DATA_CONST.__objc_protolist: 0x138
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x7098
+  __DATA_CONST.__objc_selrefs: 0x74f0
   __DATA_CONST.__objc_protorefs: 0x18
-  __DATA_CONST.__objc_superrefs: 0x310
-  __DATA_CONST.__objc_arraydata: 0x240
-  __DATA_CONST.__got: 0x9f8
-  __AUTH_CONST.__const: 0x1140
-  __AUTH_CONST.__cfstring: 0x6d20
-  __AUTH_CONST.__objc_const: 0x10238
-  __AUTH_CONST.__objc_intobj: 0x1740
-  __AUTH_CONST.__objc_arrayobj: 0x168
+  __DATA_CONST.__objc_superrefs: 0x318
+  __DATA_CONST.__objc_arraydata: 0x260
+  __DATA_CONST.__got: 0xa50
+  __AUTH_CONST.__const: 0x11c0
+  __AUTH_CONST.__cfstring: 0x71a0
+  __AUTH_CONST.__objc_const: 0x108a8
+  __AUTH_CONST.__objc_intobj: 0x1908
+  __AUTH_CONST.__objc_arrayobj: 0x1c8
   __AUTH_CONST.__objc_doubleobj: 0x60
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x1e50
-  __DATA.__objc_ivar: 0xb64
+  __AUTH.__objc_data: 0x1ea0
+  __DATA.__objc_ivar: 0xbdc
   __DATA.__data: 0xea0
-  __DATA.__bss: 0x478
+  __DATA.__bss: 0x4c8
   __DATA_DIRTY.__objc_data: 0xd20
-  __DATA_DIRTY.__bss: 0xc0
+  __DATA_DIRTY.__bss: 0xa0
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /System/Library/PrivateFrameworks/UARPKit.framework/UARPKit
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 4477
-  Symbols:   7338
-  CStrings:  5772
+  Functions: 4683
+  Symbols:   7635
+  CStrings:  6017
 
Symbols:
+ +[HMMTRAsyncMutex logCategory]
+ +[HMMTRFeatures disableDemoModeSuppressDPSForTests]
+ +[HMMTRFeatures disableFeatureLockDPSForTests]
+ +[HMMTRFeatures enableDemoModeSuppressDPSForTests]
+ +[HMMTRFeatures enableFeatureLockDPSForTests]
+ +[HMMTRFeatures unsetDemoModeSuppressDPSForTests]
+ +[HMMTRFeatures unsetFeatureLockDPSForTests]
+ +[HMMTRMultiFabricDataStoreQuery v2FabricDataItemPreferenceComparator]
+ +[HMMTRProtocolMap mapTargetAirPurifierState:]
+ +[HMMTRUtilities isNullMTRClusterReadResultValue:]
+ -[HMMTRAccessoryServer _deviceStorageDataSourceForCurrentNode]
+ -[HMMTRAccessoryServer _endPairingMode]
+ -[HMMTRAccessoryServer _enqueueResumeFinalizeAttempt]
+ -[HMMTRAccessoryServer _handleAppleLockDoorPositionDetectionEnabledReport:]
+ -[HMMTRAccessoryServer _invalidateFinalizeRetry]
+ -[HMMTRAccessoryServer _persistThreadWEDInfoToStorage]
+ -[HMMTRAccessoryServer _readCharacteristicValueFromCacheAfterConfirmingBridgedAccessoryReachabilityWithCharacteristic:responseHandler:]
+ -[HMMTRAccessoryServer _resolvePairedBrightnessResultForDroppedOnOperation:requestTuple:responseTuples:]
+ -[HMMTRAccessoryServer _resumeDayOneFwUpdateIfReadyWithTrigger:]
+ -[HMMTRAccessoryServer _resumeFinalizePairing]
+ -[HMMTRAccessoryServer _scheduleFinalizeRetry]
+ -[HMMTRAccessoryServer cachedTopology]
+ -[HMMTRAccessoryServer connectivityMonitorClusterFactory]
+ -[HMMTRAccessoryServer dayOneFwUpdateFlagDidClear]
+ -[HMMTRAccessoryServer dayOneResumePending]
+ -[HMMTRAccessoryServer enhancedMetricsSupportedCache]
+ -[HMMTRAccessoryServer finalizeRetryAttempt]
+ -[HMMTRAccessoryServer finalizeRetryTimer]
+ -[HMMTRAccessoryServer generalCommissioningClusterFactory]
+ -[HMMTRAccessoryServer networkCommissioningClusterFactory]
+ -[HMMTRAccessoryServer otaFileTotalSkippedBytes]
+ -[HMMTRAccessoryServer pendingReenumerationCompletionHandlers]
+ -[HMMTRAccessoryServer pendingServiceReenumeration]
+ -[HMMTRAccessoryServer removeClusterIDForCharacteristic:endpointID:]
+ -[HMMTRAccessoryServer removeNode:withPrivilege:fromExistingAclEntries:]
+ -[HMMTRAccessoryServer requestDayOneFwUpdateResume]
+ -[HMMTRAccessoryServer resumeFinalizeForCommissionedAccessoryWithOnboardingURL:]
+ -[HMMTRAccessoryServer setCachedTopology:]
+ -[HMMTRAccessoryServer setConnectivityMonitorClusterFactory:]
+ -[HMMTRAccessoryServer setDayOneResumePending:]
+ -[HMMTRAccessoryServer setEnhancedMetricsSupportedCache:]
+ -[HMMTRAccessoryServer setFinalizeRetryAttempt:]
+ -[HMMTRAccessoryServer setFinalizeRetryTimer:]
+ -[HMMTRAccessoryServer setGeneralCommissioningClusterFactory:]
+ -[HMMTRAccessoryServer setNetworkCommissioningClusterFactory:]
+ -[HMMTRAccessoryServer setOtaFileTotalSkippedBytes:]
+ -[HMMTRAccessoryServer setPendingServiceReenumeration:]
+ -[HMMTRAccessoryServer(Diagnostics) supportsEnhancedMetricsForAccessory:]
+ -[HMMTRAccessoryServer(NetworkRepair) _addThreadNetwork:dataset:completion:]
+ -[HMMTRAccessoryServer(NetworkRepair) _addWiFiNetworks:networks:completion:]
+ -[HMMTRAccessoryServer(NetworkRepair) _armFailSafeWithCluster:completion:]
+ -[HMMTRAccessoryServer(NetworkRepair) _commissioningCompleteWithCluster:completion:]
+ -[HMMTRAccessoryServer(NetworkRepair) _connectThreadNetwork:networkID:completion:]
+ -[HMMTRAccessoryServer(NetworkRepair) _createGeneralCommissioningCluster]
+ -[HMMTRAccessoryServer(NetworkRepair) _createThreadNetworkCommissioningCluster]
+ -[HMMTRAccessoryServer(NetworkRepair) _createWiFiNetworkCommissioningCluster]
+ -[HMMTRAccessoryServer(NetworkRepair) _disarmFailSafeWithCluster:completion:]
+ -[HMMTRAccessoryServer(NetworkRepair) _extractThreadExtendedPANIDFromNetworksAttribute:]
+ -[HMMTRAccessoryServer(NetworkRepair) _extractWiFiSSIDsFromNetworksAttribute:]
+ -[HMMTRAccessoryServer(NetworkRepair) _findAllNetworkCommissioningEndpoints]
+ -[HMMTRAccessoryServer(NetworkRepair) _findNetworkCommissioningEndpointForInterfaceType:]
+ -[HMMTRAccessoryServer(NetworkRepair) _handleAtCapacityWiFiRepair:deviceSSIDs:preferredNetworks:maxNetworks:completion:]
+ -[HMMTRAccessoryServer(NetworkRepair) _hasDualNetworkCommissioningClusters]
+ -[HMMTRAccessoryServer(NetworkRepair) _removeWiFiNetwork:ssid:completion:]
+ -[HMMTRAccessoryServer(NetworkRepair) _reorderWiFiNetworks:networks:completion:]
+ -[HMMTRAccessoryServer(NetworkRepair) hasDualNetworkCommissioningClusters]
+ -[HMMTRAccessoryServer(NetworkRepair) repairThreadNetworkWithCompletion:completion:]
+ -[HMMTRAccessoryServer(NetworkRepair) repairWiFiNetworkWithCompletion:completion:]
+ -[HMMTRAccessoryServerBrowser _makeAccessoryServerFactory]
+ -[HMMTRAccessoryServerBrowser _updateDiscoveredAccessoryServersWithNodes:fabricUUID:completion:]
+ -[HMMTRAccessoryServerBrowser discoveredAccessoryServersAsyncMutex]
+ -[HMMTRAccessoryServerBrowser fetchPreferredThreadCredentialsUsingFabricUUID:systemCommissionerFabric:withCompletion:]
+ -[HMMTRAccessoryServerBrowser hasPresentCommissionableNodeMatchingOnboardingURL:]
+ -[HMMTRAccessoryServerBrowser updateDiscoveredAccessoryServersWithNodes:fabricUUID:completion:]
+ -[HMMTRAccessoryServerBrowser updateOTAProviderForServer:]
+ -[HMMTRAccessoryServerBrowser workQueueFactory]
+ -[HMMTRAccessoryServerFactory workQueueFactory]
+ -[HMMTRAsyncMutex .cxx_destruct]
+ -[HMMTRAsyncMutex initWithQueue:]
+ -[HMMTRAsyncMutex lockWithCompletion:]
+ -[HMMTRAsyncMutex locked]
+ -[HMMTRAsyncMutex pendingCompletions]
+ -[HMMTRAsyncMutex queue]
+ -[HMMTRAsyncMutex setLocked:]
+ -[HMMTRAsyncMutex unlock]
+ -[HMMTRControllerFactory workQueueFactory]
+ -[HMMTRControllerFactoryStorage initWithWorkQueueFactory:]
+ -[HMMTRControllerFactoryStorage workQueueFactory]
+ -[HMMTRDescriptorClusterManager _isDoorPositionDetectionDisabledForDoorLockAtCHIPEndpoint:device:]
+ -[HMMTRDescriptorClusterManager workQueueFactory]
+ -[HMMTRDoorLockClusterAPIRouter appendAliroCredentialsToUsers:flow:completion:]
+ -[HMMTRDoorLockClusterAPIRouter findEvictableEndpointKeyIndexForUserIndex:flow:completion:]
+ -[HMMTRDoorLockClusterAPIRouter getAppleAliroCredentialsWithCredentialType:flow:]
+ -[HMMTRDoorLockClusterAPIRouter getUserWithParams:flow:completion:]
+ -[HMMTRDoorLockClusterAPIRouter sweepAppleAliroCredentialsWithFlow:]
+ -[HMMTRDoorLockClusterAPIRouter walkAppleAliroCredentialsWithCredentialType:flow:visit:]
+ -[HMMTRDoorLockClusterAPIRouter walkAppleAliroCredentialsWithCredentialType:startingAtIndex:flow:visit:]
+ -[HMMTRExclusiveServerActionQueue workQueueFactory]
+ -[HMMTRFirmwareUpdateStatus _dayOneFwUpdateRetryInterval]
+ -[HMMTRFirmwareUpdateStatus _isDayOneFwUpdateFlagSet]
+ -[HMMTRFirmwareUpdateStatus _retryDayOneFwUpdate]
+ -[HMMTRFirmwareUpdateStatus _startDayOneFwUpdateRetryTimer]
+ -[HMMTRFirmwareUpdateStatus _stopDayOneRetryTimer]
+ -[HMMTRFirmwareUpdateStatus _updateIdleResetTimerForDayOneFwUpdate:]
+ -[HMMTRFirmwareUpdateStatus _updateIdleResetTimerWithRegularTimeout]
+ -[HMMTRFirmwareUpdateStatus dayOneFwUpdateFlagDidClear]
+ -[HMMTRFirmwareUpdateStatus dayOneRetryTimer]
+ -[HMMTRFirmwareUpdateStatus setDayOneRetryTimer:]
+ -[HMMTRFirmwareUpdateStatus workQueueFactory]
+ -[HMMTROTAProviderDelegate nextOTAReadOffsetForServer:blockSize:blockIndex:bytesToSkip:]
+ -[HMMTRProtocolOperation pairedWriteError]
+ -[HMMTRProtocolOperation setPairedWriteError:]
+ -[HMMTRProtocolOperationManager _isNullReadResponseValue:forOperation:]
+ -[HMMTRSyncClusterDoorLock appendAliroCredentialsToUsers:flow:]
+ -[HMMTRSyncClusterDoorLock cacheUserResponse:includesAliroCredentials:]
+ -[HMMTRSyncClusterDoorLock clearEvictableDeviceKeyOfUser:flow:]
+ -[HMMTRSyncClusterDoorLock clearUsers:flow:]
+ -[HMMTRSyncClusterDoorLock ensureAccessoryConnected:countsAsProgress:flow:]
+ -[HMMTRSyncClusterDoorLock ensureAccessoryConnectedForCacheRead:flow:]
+ -[HMMTRSyncClusterDoorLock findHomeUserWithUniqueID:indexStartingAtSlot:assumingTotalNumberOfSlots:availableSlots:usersOfOurFabric:currentFabricIndex:flow:]
+ -[HMMTRSyncClusterDoorLock futureRecordingProgressOfCommand:]
+ -[HMMTRSyncClusterDoorLock knownCurrentFabricIndex]
+ -[HMMTRSyncClusterDoorLock lastOperationProgressUptime]
+ -[HMMTRSyncClusterDoorLock reverifyCachedUser:flow:]
+ -[HMMTRSyncClusterDoorLock setDoorLocked:accessoryUUID:completionHandler:]
+ -[HMMTRSyncClusterDoorLock setKnownCurrentFabricIndex:]
+ -[HMMTRSyncClusterDoorLock setLastOperationProgressUptime:]
+ -[HMMTRSyncClusterThermostat readAttributePluginCurrentRelativeHumidityWithParams:]
+ -[HMMTRSyncClusterThermostat updatedValuePluginCurrentRelativeHumidityForAttributeReport:responseHandler:]
+ -[HMMTRSyncClusterWindowCovering _targetPositionDictionary:fallingBackToCurrentPositionLift:params:]
+ -[HMMTRSystemCommissionerControllerParams workQueueFactory]
+ -[HMMTRThreadRadioManager eMACAddressOfPairingAccessory]
+ -[HMMTRThreadRadioManager setEMACAddressOfPairingAccessory:]
+ -[HMMTRThreadRadioManager workQueueFactory]
+ -[HomeUserSlotResults setUsersOfOurFabric:]
+ -[HomeUserSlotResults usersOfOurFabric]
+ GCC_except_table1008
+ GCC_except_table1012
+ GCC_except_table1014
+ GCC_except_table1016
+ GCC_except_table1018
+ GCC_except_table1022
+ GCC_except_table1025
+ GCC_except_table1088
+ GCC_except_table1092
+ GCC_except_table1094
+ GCC_except_table1219
+ GCC_except_table1279
+ GCC_except_table1325
+ GCC_except_table1333
+ GCC_except_table1385
+ GCC_except_table1393
+ GCC_except_table1430
+ GCC_except_table1468
+ GCC_except_table1495
+ GCC_except_table1692
+ GCC_except_table1733
+ GCC_except_table1887
+ GCC_except_table1888
+ GCC_except_table1889
+ GCC_except_table1892
+ GCC_except_table1912
+ GCC_except_table1913
+ GCC_except_table1914
+ GCC_except_table1915
+ GCC_except_table1916
+ GCC_except_table1919
+ GCC_except_table1922
+ GCC_except_table1923
+ GCC_except_table1924
+ GCC_except_table1925
+ GCC_except_table1926
+ GCC_except_table1927
+ GCC_except_table1939
+ GCC_except_table1941
+ GCC_except_table1942
+ GCC_except_table1943
+ GCC_except_table1951
+ GCC_except_table1956
+ GCC_except_table1959
+ GCC_except_table1961
+ GCC_except_table1963
+ GCC_except_table1964
+ GCC_except_table1966
+ GCC_except_table2033
+ GCC_except_table2039
+ GCC_except_table2077
+ GCC_except_table2160
+ GCC_except_table2278
+ GCC_except_table2280
+ GCC_except_table2311
+ GCC_except_table2322
+ GCC_except_table2371
+ GCC_except_table2410
+ GCC_except_table2434
+ GCC_except_table2500
+ GCC_except_table2790
+ GCC_except_table2792
+ GCC_except_table2794
+ GCC_except_table2798
+ GCC_except_table2859
+ GCC_except_table2900
+ GCC_except_table2949
+ GCC_except_table2951
+ GCC_except_table2982
+ GCC_except_table2983
+ GCC_except_table2984
+ GCC_except_table3006
+ GCC_except_table3007
+ GCC_except_table3008
+ GCC_except_table3009
+ GCC_except_table3010
+ GCC_except_table3011
+ GCC_except_table3012
+ GCC_except_table3013
+ GCC_except_table3025
+ GCC_except_table3037
+ GCC_except_table3056
+ GCC_except_table3072
+ GCC_except_table3078
+ GCC_except_table3094
+ GCC_except_table3098
+ GCC_except_table3113
+ GCC_except_table3116
+ GCC_except_table3120
+ GCC_except_table3122
+ GCC_except_table3152
+ GCC_except_table3161
+ GCC_except_table3166
+ GCC_except_table3178
+ GCC_except_table3233
+ GCC_except_table3652
+ GCC_except_table3677
+ GCC_except_table3678
+ GCC_except_table3679
+ GCC_except_table3683
+ GCC_except_table3688
+ GCC_except_table3691
+ GCC_except_table3707
+ GCC_except_table3722
+ GCC_except_table3791
+ GCC_except_table3799
+ GCC_except_table3801
+ GCC_except_table3808
+ GCC_except_table3809
+ GCC_except_table3842
+ GCC_except_table3851
+ GCC_except_table3855
+ GCC_except_table3889
+ GCC_except_table3892
+ GCC_except_table3900
+ GCC_except_table3922
+ GCC_except_table3926
+ GCC_except_table3965
+ GCC_except_table3967
+ GCC_except_table3969
+ GCC_except_table3988
+ GCC_except_table3990
+ GCC_except_table4008
+ GCC_except_table4091
+ GCC_except_table4138
+ GCC_except_table4158
+ GCC_except_table4181
+ GCC_except_table4185
+ GCC_except_table4200
+ GCC_except_table4201
+ GCC_except_table4202
+ GCC_except_table4208
+ GCC_except_table4215
+ GCC_except_table4220
+ GCC_except_table4275
+ GCC_except_table4297
+ GCC_except_table4343
+ GCC_except_table4348
+ GCC_except_table441
+ GCC_except_table4435
+ GCC_except_table4436
+ GCC_except_table4492
+ GCC_except_table4495
+ GCC_except_table4557
+ GCC_except_table4619
+ GCC_except_table4623
+ GCC_except_table4627
+ GCC_except_table4630
+ GCC_except_table4663
+ GCC_except_table518
+ GCC_except_table556
+ GCC_except_table558
+ GCC_except_table588
+ GCC_except_table592
+ GCC_except_table594
+ GCC_except_table596
+ GCC_except_table768
+ GCC_except_table769
+ GCC_except_table826
+ GCC_except_table827
+ GCC_except_table828
+ GCC_except_table901
+ GCC_except_table943
+ GCC_except_table976
+ _HAPWorkQueueFactoryOrDefault
+ _HMMTRAccessoryServerDeferredMatterCommissioningErrorKey
+ _HMMTRAccessoryServerDeferredMatterCommissioningNodeIDKey
+ _HMMTRAccessoryServerDidBeginDeferredMatterCommissioningNotification
+ _HMMTRAccessoryServerDidFailDeferredMatterCommissioningNotification
+ _HMMTRAllSettledFailingOnAnyError
+ _HMMTRCredentialIndexOfType
+ _HMMTRDoorLockDlStatusErrorKey
+ _HMMTRDoorLockErrorForSettledResults
+ _HMMTRDoorLockFailedCommandCountErrorKey
+ _HMMTRDoorLockReadCredentialUserTuplesErrorKey
+ _HMMTRDoorLockTotalCommandCountErrorKey
+ _HMMTRErrorForSetCredentialResponse
+ _HMMTRErrorIsLockNotAnswering
+ _HMMTRQueryImageInitiationTypeIsInternalAvailabilityCheck
+ _HMMTRSameAccessoryWriteDispatchPriorityForCharacteristicType
+ _OBJC_CLASS_$_HMHomeManager
+ _OBJC_CLASS_$_HMMTRAsyncMutex
+ _OBJC_CLASS_$_MTRClusterAppleAccessoryConnectivityMonitor
+ _OBJC_CLASS_$_MTRNetworkCommissioningClusterAddOrUpdateThreadNetworkParams
+ _OBJC_CLASS_$_MTRNetworkCommissioningClusterAddOrUpdateWiFiNetworkParams
+ _OBJC_CLASS_$_MTRNetworkCommissioningClusterConnectNetworkParams
+ _OBJC_CLASS_$_MTRNetworkCommissioningClusterRemoveNetworkParams
+ _OBJC_CLASS_$_MTRNetworkCommissioningClusterReorderNetworkParams
+ _OBJC_CLASS_$_NAScheduler
+ _OBJC_CLASS_$_NSProcessInfo
+ _OBJC_IVAR_$_HMMTRAccessoryServer._cachedTopology
+ _OBJC_IVAR_$_HMMTRAccessoryServer._connectivityMonitorClusterFactory
+ _OBJC_IVAR_$_HMMTRAccessoryServer._dayOneResumePending
+ _OBJC_IVAR_$_HMMTRAccessoryServer._enhancedMetricsSupportedCache
+ _OBJC_IVAR_$_HMMTRAccessoryServer._finalizeRetryAttempt
+ _OBJC_IVAR_$_HMMTRAccessoryServer._finalizeRetryTimer
+ _OBJC_IVAR_$_HMMTRAccessoryServer._generalCommissioningClusterFactory
+ _OBJC_IVAR_$_HMMTRAccessoryServer._networkCommissioningClusterFactory
+ _OBJC_IVAR_$_HMMTRAccessoryServer._otaFileTotalSkippedBytes
+ _OBJC_IVAR_$_HMMTRAccessoryServer._pendingReenumerationCompletionHandlers
+ _OBJC_IVAR_$_HMMTRAccessoryServer._pendingServiceReenumeration
+ _OBJC_IVAR_$_HMMTRAccessoryServerBrowser._discoveredAccessoryServersAsyncMutex
+ _OBJC_IVAR_$_HMMTRAccessoryServerBrowser._workQueueFactory
+ _OBJC_IVAR_$_HMMTRAccessoryServerFactory._workQueueFactory
+ _OBJC_IVAR_$_HMMTRAsyncMutex._locked
+ _OBJC_IVAR_$_HMMTRAsyncMutex._pendingCompletions
+ _OBJC_IVAR_$_HMMTRAsyncMutex._queue
+ _OBJC_IVAR_$_HMMTRControllerFactory._workQueueFactory
+ _OBJC_IVAR_$_HMMTRControllerFactoryStorage._workQueueFactory
+ _OBJC_IVAR_$_HMMTRDescriptorClusterManager._workQueueFactory
+ _OBJC_IVAR_$_HMMTRExclusiveServerActionQueue._workQueueFactory
+ _OBJC_IVAR_$_HMMTRFirmwareUpdateStatus._dayOneRetryTimer
+ _OBJC_IVAR_$_HMMTRFirmwareUpdateStatus._workQueueFactory
+ _OBJC_IVAR_$_HMMTRProtocolOperation._pairedWriteError
+ _OBJC_IVAR_$_HMMTRSyncClusterDoorLock._knownCurrentFabricIndex
+ _OBJC_IVAR_$_HMMTRSyncClusterDoorLock._lastOperationProgressUptime
+ _OBJC_IVAR_$_HMMTRSystemCommissionerControllerParams._workQueueFactory
+ _OBJC_IVAR_$_HMMTRThreadRadioManager._eMACAddressOfPairingAccessory
+ _OBJC_IVAR_$_HMMTRThreadRadioManager._workQueueFactory
+ _OBJC_IVAR_$_HomeUserSlotResults._usersOfOurFabric
+ _OBJC_METACLASS_$_HMMTRAsyncMutex
+ __OBJC_$_CLASS_METHODS_HMMTRAsyncMutex
+ __OBJC_$_INSTANCE_METHODS_HMMTRAccessoryServer(HAPAccessory|RemoteAccess|Diagnostics|DiagnosticsInternal|SystemCommissionerPairing|NetworkRepair)
+ __OBJC_$_INSTANCE_METHODS_HMMTRAsyncMutex
+ __OBJC_$_INSTANCE_VARIABLES_HMMTRAsyncMutex
+ __OBJC_$_PROP_LIST_HMMTRAsyncMutex
+ __OBJC_CLASS_RO_$_HMMTRAsyncMutex
+ __OBJC_METACLASS_RO_$_HMMTRAsyncMutex
+ ___104-[HMMTRDoorLockClusterAPIRouter walkAppleAliroCredentialsWithCredentialType:startingAtIndex:flow:visit:]_block_invoke
+ ___118-[HMMTRAccessoryServerBrowser fetchPreferredThreadCredentialsUsingFabricUUID:systemCommissionerFabric:withCompletion:]_block_invoke
+ ___120-[HMMTRAccessoryServer(NetworkRepair) _handleAtCapacityWiFiRepair:deviceSSIDs:preferredNetworks:maxNetworks:completion:]_block_invoke
+ ___121-[HMMTRSyncClusterDoorLock findAllUsersWithCreatorFabricIndex:indexStartingAtSlot:assumingTotalNumberOfSlots:users:flow:]_block_invoke
+ ___139-[HMMTRAccessoryServer scheduleOrExecuteOTAProviderAnnouncement:initiatorType:immediateAnnouncement:endpoint:delayCounter:isUserTriggered:]_block_invoke_2
+ ___156-[HMMTRSyncClusterDoorLock findHomeUserWithUniqueID:indexStartingAtSlot:assumingTotalNumberOfSlots:availableSlots:usersOfOurFabric:currentFabricIndex:flow:]_block_invoke
+ ___177-[HMMTRAccessoryServerBrowser setOperationalFabricData:operationalCertIssuer:storageDataSource:allTargetFabricUUIDs:entityIdentifier:accessoryServerNodeIDs:forTargetFabricUUID:]_block_invoke_2
+ ___25-[HMMTRAsyncMutex unlock]_block_invoke
+ ___30+[HMMTRAsyncMutex logCategory]_block_invoke
+ ___38-[HMMTRAsyncMutex lockWithCompletion:]_block_invoke
+ ___39-[HMMTRAccessoryServer _endPairingMode]_block_invoke
+ ___39-[HMMTRSyncClusterDoorLock getAllUsers]_block_invoke_2
+ ___40-[HMMTRAccessoryServer _finalizePairing]_block_invoke_3
+ ___40-[HMMTRAccessoryServer setChipDelegate:]_block_invoke
+ ___44-[HMMTRSyncClusterDoorLock clearUsers:flow:]_block_invoke
+ ___46-[HMMTRAccessoryServer _resumeFinalizePairing]_block_invoke
+ ___47-[HMMTRAnnounceOtaSchedulerTimer timerDidFire:]_block_invoke
+ ___49-[HMMTRAccessoryServer initWithKeystore:browser:]_block_invoke_2
+ ___49-[HMMTRAccessoryServer initWithKeystore:browser:]_block_invoke_3
+ ___49-[HMMTRFirmwareUpdateStatus _retryDayOneFwUpdate]_block_invoke
+ ___49-[HMMTRFirmwareUpdateStatus _retryDayOneFwUpdate]_block_invoke_2
+ ___49-[HMMTRSyncClusterDoorLock _getUserAtIndex:flow:]_block_invoke
+ ___49-[HMMTRSyncClusterDoorLock _getUserAtIndex:flow:]_block_invoke_2
+ ___51-[HMMTRAccessoryServer requestDayOneFwUpdateResume]_block_invoke
+ ___52-[HMMTRSyncClusterDoorLock reverifyCachedUser:flow:]_block_invoke
+ ___53-[HMMTRAccessoryServer _enqueueResumeFinalizeAttempt]_block_invoke
+ ___54-[HMMTRAccessoryServer _persistThreadWEDInfoToStorage]_block_invoke
+ ___55-[HMMTRFirmwareUpdateStatus dayOneFwUpdateFlagDidClear]_block_invoke
+ ___55-[HMMTRSyncClusterDoorLock getUsersWithUniqueIDs:flow:]_block_invoke_6
+ ___57-[HMMTRSyncClusterDoorLock fetchCurrentFabricIndex_flow:]_block_invoke_3
+ ___58-[HMMTRAccessoryServerBrowser updateOTAProviderForServer:]_block_invoke
+ ___61-[HMMTRSyncClusterDoorLock futureRecordingProgressOfCommand:]_block_invoke
+ ___61-[HMMTRSyncClusterDoorLock futureRecordingProgressOfCommand:]_block_invoke_2
+ ___63-[HMMTRSyncClusterDoorLock appendAliroCredentialsToUsers:flow:]_block_invoke
+ ___63-[HMMTRSyncClusterDoorLock appendAliroCredentialsToUsers:flow:]_block_invoke_2
+ ___63-[HMMTRSyncClusterDoorLock clearEvictableDeviceKeyOfUser:flow:]_block_invoke
+ ___63-[HMMTRSyncClusterDoorLock clearEvictableDeviceKeyOfUser:flow:]_block_invoke_2
+ ___67-[HMMTRDoorLockClusterAPIRouter getUserWithParams:flow:completion:]_block_invoke
+ ___68-[HMMTRDoorLockClusterAPIRouter sweepAppleAliroCredentialsWithFlow:]_block_invoke
+ ___68-[HMMTRFirmwareUpdateStatus _updateIdleResetTimerForDayOneFwUpdate:]_block_invoke
+ ___68-[HMMTRFirmwareUpdateStatus _updateIdleResetTimerWithRegularTimeout]_block_invoke
+ ___68-[HMMTRSyncClusterDoorLock findOrAddUserWithUniqueID:userType:flow:]_block_invoke_2
+ ___70+[HMMTRMultiFabricDataStoreQuery v2FabricDataItemPreferenceComparator]_block_invoke
+ ___73-[HMMTRAccessoryServer(Diagnostics) supportsEnhancedMetricsForAccessory:]_block_invoke
+ ___74-[HMMTRAccessoryServer(NetworkRepair) _armFailSafeWithCluster:completion:]_block_invoke
+ ___74-[HMMTRAccessoryServer(NetworkRepair) _removeWiFiNetwork:ssid:completion:]_block_invoke
+ ___74-[HMMTRSyncClusterDoorLock addOrUpdatePinCodeWithValue:forUserIndex:flow:]_block_invoke_3
+ ___74-[HMMTRSyncClusterDoorLock setDoorLocked:accessoryUUID:completionHandler:]_block_invoke
+ ___74-[HMMTRSyncClusterDoorLock setDoorLocked:accessoryUUID:completionHandler:]_block_invoke_2
+ ___75-[HMMTRAccessoryServer _handleAppleLockDoorPositionDetectionEnabledReport:]_block_invoke
+ ___75-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:countsAsProgress:flow:]_block_invoke
+ ___75-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:countsAsProgress:flow:]_block_invoke_2
+ ___75-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:countsAsProgress:flow:]_block_invoke_3
+ ___75-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:countsAsProgress:flow:]_block_invoke_4
+ ___76-[HMMTRAccessoryServer(NetworkRepair) _addThreadNetwork:dataset:completion:]_block_invoke
+ ___76-[HMMTRAccessoryServer(NetworkRepair) _addWiFiNetworks:networks:completion:]_block_invoke
+ ___77-[HMMTRAccessoryServer(NetworkRepair) _disarmFailSafeWithCluster:completion:]_block_invoke
+ ___79-[HMMTRDoorLockClusterAPIRouter appendAliroCredentialsToUsers:flow:completion:]_block_invoke
+ ___79-[HMMTRDoorLockClusterAPIRouter appendAliroCredentialsToUsers:flow:completion:]_block_invoke_2
+ ___79-[HMMTRDoorLockClusterAPIRouter appendAliroCredentialsToUsers:flow:completion:]_block_invoke_3
+ ___80-[HMMTRAccessoryServer resumeFinalizeForCommissionedAccessoryWithOnboardingURL:]_block_invoke
+ ___80-[HMMTRAccessoryServer(NetworkRepair) _reorderWiFiNetworks:networks:completion:]_block_invoke
+ ___81-[HMMTRDoorLockClusterAPIRouter getAppleAliroCredentialsWithCredentialType:flow:]_block_invoke
+ ___81-[HMMTRDoorLockClusterAPIRouter getAppleAliroCredentialsWithCredentialType:flow:]_block_invoke_2
+ ___82-[HMMTRAccessoryServer(NetworkRepair) _connectThreadNetwork:networkID:completion:]_block_invoke
+ ___82-[HMMTRAccessoryServer(NetworkRepair) repairWiFiNetworkWithCompletion:completion:]_block_invoke
+ ___82-[HMMTRAccessoryServer(NetworkRepair) repairWiFiNetworkWithCompletion:completion:]_block_invoke_2
+ ___82-[HMMTRAccessoryServer(NetworkRepair) repairWiFiNetworkWithCompletion:completion:]_block_invoke_3
+ ___84-[HMMTRAccessoryServer(NetworkRepair) _commissioningCompleteWithCluster:completion:]_block_invoke
+ ___84-[HMMTRAccessoryServer(NetworkRepair) repairThreadNetworkWithCompletion:completion:]_block_invoke
+ ___84-[HMMTRAccessoryServer(NetworkRepair) repairThreadNetworkWithCompletion:completion:]_block_invoke_2
+ ___84-[HMMTRAccessoryServer(NetworkRepair) repairThreadNetworkWithCompletion:completion:]_block_invoke_3
+ ___84-[HMMTRAccessoryServer(NetworkRepair) repairThreadNetworkWithCompletion:completion:]_block_invoke_4
+ ___84-[HMMTRAccessoryServer(NetworkRepair) repairThreadNetworkWithCompletion:completion:]_block_invoke_5
+ ___90-[HMMTRSyncClusterDoorLock addOrUpdateIssuerKeyData:forUserUniqueID:isUnifiedAccess:flow:]_block_invoke_2
+ ___90-[HMMTRSyncClusterDoorLock addOrUpdateIssuerKeyData:forUserUniqueID:isUnifiedAccess:flow:]_block_invoke_3
+ ___91-[HMMTRDoorLockClusterAPIRouter findEvictableEndpointKeyIndexForUserIndex:flow:completion:]_block_invoke
+ ___91-[HMMTRDoorLockClusterAPIRouter findEvictableEndpointKeyIndexForUserIndex:flow:completion:]_block_invoke_2
+ ___91-[HMMTRDoorLockClusterAPIRouter findEvictableEndpointKeyIndexForUserIndex:flow:completion:]_block_invoke_3
+ ___92-[HMMTRSyncClusterDoorLock getAllUsersStartingAtSlot:assumingTotalNumberOfSlots:users:flow:]_block_invoke
+ ___95-[HMMTRAccessoryServerBrowser updateDiscoveredAccessoryServersWithNodes:fabricUUID:completion:]_block_invoke
+ ___96-[HMMTRAccessoryServerBrowser _updateDiscoveredAccessoryServersWithNodes:fabricUUID:completion:]_block_invoke
+ ___96-[HMMTRAccessoryServerBrowser _updateDiscoveredAccessoryServersWithNodes:fabricUUID:completion:]_block_invoke_2
+ ___98-[HMMTRDescriptorClusterManager _isDoorPositionDetectionDisabledForDoorLockAtCHIPEndpoint:device:]_block_invoke
+ ___HMMTRAllSettledFailingOnAnyError_block_invoke
+ ___HMMTRCredentialIndexOfType_block_invoke
+ ___HMMTRDoorLockErrorForSettledResults_block_invoke
+ ___block_descriptor_104_e8_32s40s48s56s64s72bs80bs88w_e17_v16?0"NSError"8lw88l8s72l8s32l8s40l8s48l8s56l8s80l8s64l8
+ ___block_descriptor_32_e111_q24?0"<HMMTRMultiFabricDataStoreQueryV2FabricDataItem>"8"<HMMTRMultiFabricDataStoreQueryV2FabricDataItem>"16l
+ ___block_descriptor_32_e27_"NAFuture"16?0"NSArray"8l
+ ___block_descriptor_32_e49_B16?0"MTRDoorLockClusterGetUserResponseParams"8l
+ ___block_descriptor_32_e65_"MTRClusterNetworkCommissioning"24?0"HMMTRAccessoryServer"8Q16l
+ ___block_descriptor_32_e66_"MTRBaseClusterGeneralCommissioning"16?0"HMMTRAccessoryServer"8l
+ ___block_descriptor_32_e88_"MTRClusterAppleAccessoryConnectivityMonitor"24?0"HMMTRAccessoryServer"8"NSNumber"16l
+ ___block_descriptor_40_e8_32bs_e45_{_HMFFutureBlockOutcome=q}16?0"HMFFuture"8ls32l8
+ ___block_descriptor_40_e8_32bs_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8
+ ___block_descriptor_40_e8_32bs_e79_v24?0"MTRNetworkCommissioningClusterNetworkConfigResponseParams"8"NSError"16ls32l8
+ ___block_descriptor_40_e8_32s_e18_"NAFuture"16?08ls32l8
+ ___block_descriptor_40_e8_32s_e22_B16?0"NSDictionary"8ls32l8
+ ___block_descriptor_48_e8_32bs40r_e8_v16?08ls32l8r40l8
+ ___block_descriptor_48_e8_32bs40w_e79_v24?0"MTRNetworkCommissioningClusterNetworkConfigResponseParams"8"NSError"16lw40l8s32l8
+ ___block_descriptor_48_e8_32s40bs_e16_"HMFFuture"8?0ls32l8s40l8
+ ___block_descriptor_48_e8_32s40bs_e80_v24?0"MTRNetworkCommissioningClusterConnectNetworkResponseParams"8"NSError"16ls32l8s40l8
+ ___block_descriptor_48_e8_32s40bs_e87_v24?0"MTRGeneralCommissioningClusterCommissioningCompleteResponseParams"8"NSError"16ls32l8s40l8
+ ___block_descriptor_48_e8_32s40r_e64_B24?0q8"MTRDoorLockClusterGetCredentialStatusResponseParams"16ls32l8r40l8
+ ___block_descriptor_48_e8_32s40s_e68_v24?0"HMMTRSoftwareUpdateProviderQueryResponseParams"8"NSError"16ls32l8s40l8
+ ___block_descriptor_48_e8_32s_e64_B24?0q8"MTRDoorLockClusterGetCredentialStatusResponseParams"16ls32l8
+ ___block_descriptor_49_e8_32s40s_e44_{_HMFFutureBlockOutcome=q}16?0"NSString"8ls32l8s40l8
+ ___block_descriptor_56_e8_32bs40r48r_e5_v8?0ls32l8r40l8r48l8
+ ___block_descriptor_56_e8_32bs40r48w_e5_v8?0lw48l8r40l8s32l8
+ ___block_descriptor_56_e8_32s40bs48w_e17_v16?0"NSError"8lw48l8s40l8s32l8
+ ___block_descriptor_56_e8_32s40s48bs_e20_v24?08"NSError"16ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8
+ ___block_descriptor_57_e8_32s40s48bs_e46_v24?0"HAPThreadNetworkMetadata"8"NSError"16ls32l8s48l8s40l8
+ ___block_descriptor_57_e8_32s40s48bs_e5_v8?0ls32l8s48l8s40l8
+ ___block_descriptor_57_e8_32s40s48s_e16_"HMFFuture"8?0ls32l8s40l8s48l8
+ ___block_descriptor_57_e8_32s40s48s_e44_{_HMFFutureBlockOutcome=q}16?0"NSNumber"8ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48bs56w_e17_v16?0"NSError"8lw56l8s48l8s32l8s40l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e22_v16?0"NSDictionary"8ls32l8s40l8s56l8s48l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e43_{_HMFFutureBlockOutcome=q}16?0"NSError"8ls32l8s40l8s48l8s56l8
+ ___block_descriptor_65_e8_32s40s48s56s_e34_{_HMFFutureBlockOutcome=q}16?08ls32l8s40l8s48l8s56l8
+ ___block_descriptor_66_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48bs_e71_"NAFuture"16?0"MTRDoorLockClusterGetCredentialStatusResponseParams"8ls48l8s32l8s40l8
+ ___block_descriptor_72_e8_32s40s48r56r64w_e79_v24?0"MTRNetworkCommissioningClusterNetworkConfigResponseParams"8"NSError"16lw64l8r48l8r56l8s32l8s40l8
+ ___block_descriptor_72_e8_32s40s48s56bs64w_e17_v16?0"NSError"8lw64l8s56l8s32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48s56s64bs_e20_v20?0B8"NSError"12ls64l8s32l8s40l8s48l8s56l8
+ ___block_descriptor_72_e8_32s40s48s56s_e50_{_HMFFutureBlockOutcome=q}16?0"<HMFAlwaysNil>"8ls32l8s40l8s48l8s56l8
+ ___block_descriptor_72_e8_32s40s48s_e87_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetCredentialStatusResponseParams"8ls32l8s40l8s48l8
+ ___block_descriptor_80_e8_32s40s48r56r64r72w_e79_v24?0"MTRNetworkCommissioningClusterNetworkConfigResponseParams"8"NSError"16lw72l8r48l8r56l8s32l8r64l8s40l8
+ ___block_descriptor_80_e8_32s40s48s56s64bs72w_e17_v16?0"NSError"8lw72l8s64l8s32l8s40l8s48l8s56l8
+ ___block_descriptor_80_e8_32s40s48s56s64s72s_e44_{_HMFFutureBlockOutcome=q}16?0"NSNumber"8ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_80_e8_32s40s48s56s64s_e43_{_HMFFutureBlockOutcome=q}16?0"NSError"8ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_80_e8_32s40s48s56s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8s56l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72s80bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___block_descriptor_89_e8_32s40s48s56s64s72s80s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___suppressDpsForDemoMode_block_invoke
+ __dispatch_main_q
+ _defaultFeatures._hmf_once_t9
+ _defaultFeatures._hmf_once_v10
+ _isFeatureLockDPSEnabled
+ _isFeatureLockDPSEnabledForTests
+ _isFeatureNetworkLinkManagementEnabled
+ _logCategory._hmf_once_t135
+ _logCategory._hmf_once_t136
+ _logCategory._hmf_once_t14
+ _logCategory._hmf_once_t1435
+ _logCategory._hmf_once_t180
+ _logCategory._hmf_once_t210
+ _logCategory._hmf_once_t24
+ _logCategory._hmf_once_t32
+ _logCategory._hmf_once_t357
+ _logCategory._hmf_once_t471
+ _logCategory._hmf_once_t50
+ _logCategory._hmf_once_t67
+ _logCategory._hmf_once_t796
+ _logCategory._hmf_once_t90
+ _logCategory._hmf_once_v136
+ _logCategory._hmf_once_v137
+ _logCategory._hmf_once_v1436
+ _logCategory._hmf_once_v15
+ _logCategory._hmf_once_v181
+ _logCategory._hmf_once_v211
+ _logCategory._hmf_once_v25
+ _logCategory._hmf_once_v33
+ _logCategory._hmf_once_v358
+ _logCategory._hmf_once_v472
+ _logCategory._hmf_once_v51
+ _logCategory._hmf_once_v68
+ _logCategory._hmf_once_v797
+ _logCategory._hmf_once_v91
+ _suppressDpsForDemoMode
+ _suppressDpsForDemoMode.onceToken
+ _suppressDpsForDemoMode.suppressed
+ _suppressDpsForDemoModeForTests
- +[HMMTRProtocolMap mapTargetAirPuriferState:]
- -[HMMTRAccessoryServer _readCharacteristicValueFromCacheAfterConfirmingBridgedAccessroyReachabilityWithCharacteristic:responseHandler:]
- -[HMMTRAccessoryServer removeNode:withPrivilge:fromExistingAclEntries:]
- -[HMMTRAccessoryServerBrowser _updateDiscoveredAccessoryServersWithNodes:fabricUUID:]
- -[HMMTRDoorLockClusterAPIRouter getAppleAliroCredentialsWithCredentialType:startingAtIndex:credentials:flow:]
- -[HMMTRDoorLockClusterAPIRouter getUserWithParams:includeAliroCredentials:temporaryCachedAliroCredentials:flow:completion:]
- -[HMMTRProtocolMap isRequiresOptionalMatterAttributeForCharacteristic:]
- -[HMMTRSyncClusterDoorLock __getUserAtIndex:includeAliroCredentials:temporaryCachedAliroCredentials:flow:]
- -[HMMTRSyncClusterDoorLock findAllUsersWithCreatorFabricIndex:indexStartingAtSlot:assumingTotalNumberOfSlots:users:temporaryCachedAliroCredentials:flow:]
- -[HMMTRSyncClusterDoorLock findHomeUserWithUniqueID:indexStartingAtSlot:assumingTotalNumberOfSlots:availableSlots:currentFabricIndex:flow:]
- -[HMMTRSyncClusterDoorLock findHomeUserWithUniqueID:indexStartingAtSlot:assumingTotalNumberOfSlots:availableSlots:currentFabricIndex:temporaryCachedAliroCredentials:flow:]
- -[HMMTRSyncClusterDoorLock getAllUsersStartingAtSlot:assumingTotalNumberOfSlots:users:temporaryCachedAliroCredentials:flow:]
- -[HMMTRSyncClusterDoorLock issuerCredentialForUser:flow:]
- -[HMMTRSyncClusterDoorLock pinCredentialForUser:flow:]
- -[HMMTRSyncClusterDoorLock rfidCredentialForUser:flow:]
- GCC_except_table1041
- GCC_except_table1045
- GCC_except_table1047
- GCC_except_table1169
- GCC_except_table1229
- GCC_except_table1275
- GCC_except_table1283
- GCC_except_table1332
- GCC_except_table1340
- GCC_except_table1377
- GCC_except_table1414
- GCC_except_table1441
- GCC_except_table1635
- GCC_except_table1676
- GCC_except_table1828
- GCC_except_table1829
- GCC_except_table1830
- GCC_except_table1833
- GCC_except_table1853
- GCC_except_table1854
- GCC_except_table1855
- GCC_except_table1856
- GCC_except_table1857
- GCC_except_table1860
- GCC_except_table1863
- GCC_except_table1864
- GCC_except_table1865
- GCC_except_table1866
- GCC_except_table1867
- GCC_except_table1868
- GCC_except_table1869
- GCC_except_table1934
- GCC_except_table1972
- GCC_except_table2055
- GCC_except_table2168
- GCC_except_table2170
- GCC_except_table2200
- GCC_except_table2208
- GCC_except_table2210
- GCC_except_table2259
- GCC_except_table2296
- GCC_except_table2385
- GCC_except_table2662
- GCC_except_table2664
- GCC_except_table2666
- GCC_except_table2670
- GCC_except_table2728
- GCC_except_table2769
- GCC_except_table2815
- GCC_except_table2817
- GCC_except_table2848
- GCC_except_table2849
- GCC_except_table2850
- GCC_except_table2872
- GCC_except_table2873
- GCC_except_table2874
- GCC_except_table2875
- GCC_except_table2876
- GCC_except_table2877
- GCC_except_table2878
- GCC_except_table2879
- GCC_except_table2889
- GCC_except_table2891
- GCC_except_table2902
- GCC_except_table2921
- GCC_except_table2937
- GCC_except_table2943
- GCC_except_table2956
- GCC_except_table2959
- GCC_except_table2963
- GCC_except_table2978
- GCC_except_table2981
- GCC_except_table2985
- GCC_except_table2987
- GCC_except_table3014
- GCC_except_table3028
- GCC_except_table3040
- GCC_except_table3092
- GCC_except_table3475
- GCC_except_table3500
- GCC_except_table3501
- GCC_except_table3502
- GCC_except_table3506
- GCC_except_table3511
- GCC_except_table3514
- GCC_except_table3530
- GCC_except_table3545
- GCC_except_table3614
- GCC_except_table3622
- GCC_except_table3624
- GCC_except_table3631
- GCC_except_table3632
- GCC_except_table3661
- GCC_except_table3668
- GCC_except_table3700
- GCC_except_table3703
- GCC_except_table3711
- GCC_except_table3731
- GCC_except_table3734
- GCC_except_table3772
- GCC_except_table3774
- GCC_except_table3776
- GCC_except_table3793
- GCC_except_table3795
- GCC_except_table3813
- GCC_except_table3890
- GCC_except_table3937
- GCC_except_table3955
- GCC_except_table3978
- GCC_except_table3982
- GCC_except_table3997
- GCC_except_table3998
- GCC_except_table3999
- GCC_except_table4005
- GCC_except_table4012
- GCC_except_table4017
- GCC_except_table4072
- GCC_except_table4094
- GCC_except_table4137
- GCC_except_table4142
- GCC_except_table4145
- GCC_except_table4229
- GCC_except_table4230
- GCC_except_table427
- GCC_except_table4286
- GCC_except_table4289
- GCC_except_table4413
- GCC_except_table4417
- GCC_except_table4421
- GCC_except_table4424
- GCC_except_table4457
- GCC_except_table502
- GCC_except_table540
- GCC_except_table542
- GCC_except_table571
- GCC_except_table575
- GCC_except_table577
- GCC_except_table579
- GCC_except_table739
- GCC_except_table740
- GCC_except_table797
- GCC_except_table798
- GCC_except_table799
- GCC_except_table872
- GCC_except_table914
- GCC_except_table963
- GCC_except_table967
- GCC_except_table969
- GCC_except_table971
- GCC_except_table973
- GCC_except_table977
- __OBJC_$_INSTANCE_METHODS_HMMTRAccessoryServer(HAPAccessory|RemoteAccess|Diagnostics|DiagnosticsInternal|SystemCommissionerPairing)
- __OBJC_$_PROP_LIST_HMMTRAccessoryServer
- ___106-[HMMTRSyncClusterDoorLock __getUserAtIndex:includeAliroCredentials:temporaryCachedAliroCredentials:flow:]_block_invoke
- ___106-[HMMTRSyncClusterDoorLock __getUserAtIndex:includeAliroCredentials:temporaryCachedAliroCredentials:flow:]_block_invoke_2
- ___109-[HMMTRDoorLockClusterAPIRouter getAppleAliroCredentialsWithCredentialType:startingAtIndex:credentials:flow:]_block_invoke
- ___123-[HMMTRDoorLockClusterAPIRouter getUserWithParams:includeAliroCredentials:temporaryCachedAliroCredentials:flow:completion:]_block_invoke
- ___123-[HMMTRDoorLockClusterAPIRouter getUserWithParams:includeAliroCredentials:temporaryCachedAliroCredentials:flow:completion:]_block_invoke_2
- ___124-[HMMTRSyncClusterDoorLock getAllUsersStartingAtSlot:assumingTotalNumberOfSlots:users:temporaryCachedAliroCredentials:flow:]_block_invoke
- ___153-[HMMTRSyncClusterDoorLock findAllUsersWithCreatorFabricIndex:indexStartingAtSlot:assumingTotalNumberOfSlots:users:temporaryCachedAliroCredentials:flow:]_block_invoke
- ___171-[HMMTRSyncClusterDoorLock findHomeUserWithUniqueID:indexStartingAtSlot:assumingTotalNumberOfSlots:availableSlots:currentFabricIndex:temporaryCachedAliroCredentials:flow:]_block_invoke
- ___42-[HMMTRSyncClusterDoorLock removeAllUsers]_block_invoke_3
- ___54-[HMMTRSyncClusterDoorLock pinCredentialForUser:flow:]_block_invoke
- ___55-[HMMTRSyncClusterDoorLock rfidCredentialForUser:flow:]_block_invoke
- ___57-[HMMTRSyncClusterDoorLock issuerCredentialForUser:flow:]_block_invoke
- ___58-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:flow:]_block_invoke
- ___58-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:flow:]_block_invoke_2
- ___58-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:flow:]_block_invoke_3
- ___58-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:flow:]_block_invoke_4
- ___72-[HMMTRSyncClusterDoorLock lockDoorWithAccessoryUUID:completionHandler:]_block_invoke
- ___72-[HMMTRSyncClusterDoorLock lockDoorWithAccessoryUUID:completionHandler:]_block_invoke_2
- ___74-[HMMTRSyncClusterDoorLock unlockDoorWithAccessoryUUID:completionHandler:]_block_invoke
- ___74-[HMMTRSyncClusterDoorLock unlockDoorWithAccessoryUUID:completionHandler:]_block_invoke_2
- ___84-[HMMTRAccessoryServerBrowser updateDiscoveredAccessoryServersWithNodes:fabricUUID:]_block_invoke
- ___85-[HMMTRAccessoryServerBrowser _updateDiscoveredAccessoryServersWithNodes:fabricUUID:]_block_invoke
- ___85-[HMMTRAccessoryServerBrowser _updateDiscoveredAccessoryServersWithNodes:fabricUUID:]_block_invoke_2
- ___block_descriptor_32_e51_B32?0"MTRDoorLockClusterCredentialStruct"8Q16^B24l
- ___block_descriptor_40_e8_32s_e49_16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8
- ___block_descriptor_48_e8_32s40s_e60_"HMFFuture"16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8
- ___block_descriptor_56_e8_32s40s48bs_e20_v24?08"NSError"16ls48l8s32l8s40l8
- ___block_descriptor_56_e8_32s40s48bs_e36_v24?0"<HMFAlwaysNil>"8"NSError"16ls48l8s32l8s40l8
- ___block_descriptor_56_e8_32s40s48bs_e43_{_HMFFutureBlockOutcome=q}16?0"NSError"8ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s48bs_e44_{_HMFFutureBlockOutcome=q}16?0"NSString"8ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s48s_e17_v16?0"NSArray"8ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s48s_e45_{_HMFFutureBlockOutcome=q}16?0"HMFFuture"8ls32l8s40l8s48l8
- ___block_descriptor_57_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
- ___block_descriptor_64_e8_32s40s48s56bs_e44_{_HMFFutureBlockOutcome=q}16?0"NSNumber"8ls32l8s40l8s56l8s48l8
- ___block_descriptor_64_e8_32s40s48s_e87_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetCredentialStatusResponseParams"8ls32l8s40l8s48l8
- ___block_descriptor_65_e8_32s40s48s_e16_"HMFFuture"8?0ls32l8s40l8s48l8
- ___block_descriptor_66_e8_32s40s48s56bs_e61_v24?0"MTRDoorLockClusterGetUserResponseParams"8"NSError"16ls56l8s32l8s40l8s48l8
- ___block_descriptor_72_e8_32s40s48s56s64s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8s56l8s64l8
- ___block_descriptor_72_e8_32s40s48s_e71_"NAFuture"16?0"MTRDoorLockClusterGetCredentialStatusResponseParams"8ls32l8s40l8s48l8
- ___block_descriptor_73_e8_32s40s48s56s64bs_e20_v20?0B8"NSError"12ls64l8s32l8s40l8s48l8s56l8
- ___block_descriptor_73_e8_32s40s48s56s64s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8s56l8s64l8
- ___block_descriptor_88_e8_32s40s48s56s64s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8s56l8s64l8
- _defaultFeatures._hmf_once_t2
- _defaultFeatures._hmf_once_v3
- _dispatch_queue_create_with_target$V2
- _logCategory._hmf_once_t119
- _logCategory._hmf_once_t129
- _logCategory._hmf_once_t1361
- _logCategory._hmf_once_t178
- _logCategory._hmf_once_t18
- _logCategory._hmf_once_t208
- _logCategory._hmf_once_t29
- _logCategory._hmf_once_t345
- _logCategory._hmf_once_t49
- _logCategory._hmf_once_t491
- _logCategory._hmf_once_t62
- _logCategory._hmf_once_t749
- _logCategory._hmf_once_t88
- _logCategory._hmf_once_v120
- _logCategory._hmf_once_v130
- _logCategory._hmf_once_v1362
- _logCategory._hmf_once_v179
- _logCategory._hmf_once_v19
- _logCategory._hmf_once_v209
- _logCategory._hmf_once_v30
- _logCategory._hmf_once_v346
- _logCategory._hmf_once_v492
- _logCategory._hmf_once_v50
- _logCategory._hmf_once_v63
- _logCategory._hmf_once_v750
- _logCategory._hmf_once_v89
- _objc_sync_enter
- _objc_sync_exit
CStrings:
+ "%lu of %lu commands failed. First error: %{public}@ %ld"
+ "00000025-0000-1000-8000-0026BB765291"
+ "0000007A-0000-1000-8000-0026BB765291"
+ "101"
+ "45"
+ "<unknown>"
+ "@\"MTRBaseClusterGeneralCommissioning\"16@?0@\"HMMTRAccessoryServer\"8"
+ "@\"MTRClusterAppleAccessoryConnectivityMonitor\"24@?0@\"HMMTRAccessoryServer\"8@\"NSNumber\"16"
+ "@\"MTRClusterNetworkCommissioning\"24@?0@\"HMMTRAccessoryServer\"8Q16"
+ "@\"NAFuture\"16@?0@\"NSArray\"8"
+ "@\"NAFuture\"16@?0@8"
+ "A"
+ "Accessory for nodeID %@ is not network-commissioning-ready; skipping"
+ "Accessory reported null value for instanceID %{public}@."
+ "Accessory server is no longer available, skipping OTA provider announcement"
+ "Apple Lock DoorPositionDetectionEnabled changed to %{public}@ on endpoint %{public}@, re-enumerating services"
+ "Apple Lock DoorPositionDetectionEnabled is false for characteristic %@ at endpoint %@ of node %@"
+ "B16@?0@\"NSDictionary\"8"
+ "B24@?0q8@\"MTRDoorLockClusterGetCredentialStatusResponseParams\"16"
+ "BDX skip {nodeID = %{public}@, name = %{private}@, blockIndex = %{public}@, bytesToSkip = %{public}@, offset = %{public}@}"
+ "Cannot get the status of the software update, announcing OTA provider anyway: %{public}@ (%ld)"
+ "Cannot parse Matter onboarding payload for commissionable-node presence check: %{public}@"
+ "Commissionable-node powered check: discriminator=%{public}@ vendorID=%{public}@ productID=%{public}@ matchingNodePresent=%{public}d (%lu present)"
+ "Connecting pending fabric: %@"
+ "Current device cannot be an OTA provider for node %{public}@ (fabric found: %{public}@)"
+ "Day 1 firmware update flag cleared for accessory server [%{public}@]"
+ "Day 1 firmware update is in progress (%@), postponing the retry for accessory server [%{public}@]"
+ "Day 1 firmware update not resumed, not allowed on this device for node %@ (trigger: %{public}@)"
+ "Day 1 firmware update resume is waiting for the chip delegate for node %@"
+ "Day 1 firmware update resume requested after service enumeration for node %@ (chip delegate attached: %{public}@, OTA state: %{public}@, announce timer set: %{public}@)"
+ "Day 1 firmware update retry skipped, accessory server [%{public}@] is unreachable"
+ "Day 1 firmware update retry skipped, cannot get the status of the update for accessory server [%{public}@], error %{public}@ %ld"
+ "Day 1 firmware update retry skipped, no update available for accessory server [%{public}@]"
+ "DayOneRetryTimer"
+ "Deferred Matter commissioning not allowed on this controller device; leaving nodeID %@ pending"
+ "Deferred service re-enumeration complete with error domain: %{public}@ code: %ld"
+ "Delegate does not support fabric-scoped Thread credential retrieval"
+ "Door State"
+ "Door Tampered"
+ "Dropping redundant On write batched with Brightness. accessoryUUID: %{public}@"
+ "Element data array missing from array type %@"
+ "Enumeration per Apple Lock DoorPositionDetectionEnabled change complete with error domain: %{public}@ code: %ld"
+ "FATAL Error: Failed to generate operational cert for fabric ID %@. error: %@"
+ "Failed to fetch Preferred Thread Credentials from owner, error domain: %{public}@ code: %ld"
+ "Failed to persist HomeMatterFabricCommissioningDone state, error domain: %{public}@ code: %ld"
+ "Failed to persist WED support from commissionee info: %@"
+ "Failed to persist eMAC from commissionee info: %@"
+ "Failed to set up commissioning session with MatterSupport ECM: %@"
+ "Failed to set up commissioning session: %@"
+ "Finalize already complete; skipping resume and releasing exclusive slot"
+ "Finalize failed after Matter commissioning completed; scheduling finalize retry with backoff"
+ "Finalize retry already scheduled; not stacking another"
+ "Finalize retry timer fired; enqueuing resume attempt"
+ "Firmware update connection attempt for an accessory with nodeID %@, error = %@"
+ "FirstTimePairing"
+ "HMMTRAccessoryServerDeferredMatterCommissioningErrorKey"
+ "HMMTRAccessoryServerDeferredMatterCommissioningNodeIDKey"
+ "HMMTRAccessoryServerDidBeginDeferredMatterCommissioningNotification"
+ "HMMTRAccessoryServerDidFailDeferredMatterCommissioningNotification"
+ "HMMTRDoorLockDlStatus"
+ "HMMTRDoorLockFailedCommandCount"
+ "HMMTRDoorLockReadCredentialUserTuples"
+ "HMMTRDoorLockTotalCommandCount"
+ "InternalDayOneRetry"
+ "Lock acquired"
+ "Lock handed to next waiter (pending=%lu)"
+ "Lock is held; queued waiter (pending=%lu)"
+ "Lock released"
+ "LockDPS"
+ "Locking"
+ "MTRBaseClusterDoorLock"
+ "Malformed ServerList entry while checking for %{public}@ cluster"
+ "Network Repair: ArmFailSafe failed: %@"
+ "Network Repair: ArmFailSafe returned error code: %@"
+ "Network Repair: Arming fail-safe (60s)"
+ "Network Repair: CommissioningComplete failed: %@"
+ "Network Repair: CommissioningComplete returned error code: %@"
+ "Network Repair: CommissioningComplete succeeded"
+ "Network Repair: Device has dual NetworkCommissioning clusters: %@ (WiFi: %@, Thread: %@)"
+ "Network Repair: Disarm fail-safe failed: %@"
+ "Network Repair: Disarm fail-safe returned error code: %@"
+ "Network Repair: Disarming fail-safe (rollback)"
+ "Network Repair: Fail-safe armed"
+ "Network Repair: Failed to read parts list from root endpoint"
+ "Network Repair: Found NetworkCommissioning cluster at endpoint %@ with FeatureMap 0x%lx"
+ "Network Repair: No Matter device available"
+ "Network Repair: No NetworkCommissioning cluster found for interface type 0x%lx"
+ "Network Repair: Sending CommissioningComplete"
+ "NetworkLinkManagement"
+ "No %{public}@ cluster in any of %lu endpoints"
+ "No device storage data source; cannot persist WED info for nodeID %@"
+ "No endpoints available for diagnostic clusters for accessory %{public}@ %{private}@"
+ "No paired Brightness response for dropped On write; sending On write instead"
+ "Node %@ completed Matter fabric commissioning but not finalize; resuming finalize"
+ "OTA announce timer is already set, not updating the OTA provider for node %@"
+ "PSK"
+ "Read color control attribute colorCapabilities supportsColorTempFeature: %@ accessoryRange: [%@ : %@] allowedRange: [%@ : %@]"
+ "Request to set up reporting"
+ "RequiresPassword"
+ "Resuming finalize (attempt %lu)"
+ "Resuming finalize for already-commissioned deferred Matter accessory with onboarding URL %{private}@"
+ "Resuming the Day 1 firmware update with the OTA announce timer for node %@ (trigger: %{public}@)"
+ "Retrying the Day 1 firmware update for accessory server [%{public}@]"
+ "SSID"
+ "Scheduling finalize retry #%lu in %.0f seconds"
+ "Server is not enabled. Not updating default OTA provider"
+ "ServerList value is not an array while checking for %{public}@ cluster"
+ "Skipping resume finalize: accessory server is disabled, has no controller, or the browser has died"
+ "Starting Day 1 firmware update retry timer with delay of %f seconds for accessory server [%{public}@]"
+ "Stop idle reset timer for accessory server [%{public}@]"
+ "Target Position reported null; falling back to Current Position"
+ "The software update is not available, no need to announce OTA provider"
+ "Thread Repair: AddOrUpdateThreadNetwork failed: %@"
+ "Thread Repair: AddOrUpdateThreadNetwork returned status: %@"
+ "Thread Repair: ConnectNetwork failed: %@"
+ "Thread Repair: ConnectNetwork returned status: %@"
+ "Thread Repair: ConnectNetwork with Extended PAN ID: %@"
+ "Thread Repair: Device already on home's Thread network"
+ "Thread Repair: Extended PAN ID mismatch, updating credentials"
+ "Thread Repair: Failed to extract Extended PAN ID from dataset"
+ "Thread Repair: Feature not enabled"
+ "Thread Repair: Found Thread network with Extended PAN ID: %@"
+ "Thread Repair: No Thread network on device, adding home network"
+ "Thread Repair: No operational dataset provided, skipping repair"
+ "Thread Repair: Successfully connected to Thread network"
+ "Thread Repair: Successfully updated Thread network"
+ "Thread StopAccessoryPairing completed, error domain: %{public}@ code: %ld"
+ "Thread credential fabric %{public}@ does not match current browser fabric %{public}@"
+ "Topology is nil"
+ "Unlock called while not locked; ignoring"
+ "Unlocking"
+ "Update default OTA provider completed for server:%@ with Error: %@."
+ "Update default OTA provider completed for server:%@."
+ "Using DoorPositionDetectionEnabled from endpoint %@ for the DoorLock at endpoint %@ of node %@"
+ "WiFi Repair: AddOrUpdateWiFiNetwork failed for '%@': %@"
+ "WiFi Repair: Added network '%@'"
+ "WiFi Repair: Adding %lu missing network(s)"
+ "WiFi Repair: All preferred networks already on device, reordering"
+ "WiFi Repair: At capacity (%lu/%@), removing '%@' to add '%@'"
+ "WiFi Repair: At capacity (%lu/%@), updating %lu existing home network(s)"
+ "WiFi Repair: Capacity limited - adding %lu of %lu missing networks"
+ "WiFi Repair: Device WiFi capacity: %lu current, %@ max"
+ "WiFi Repair: Device at capacity and no primary network available"
+ "WiFi Repair: Failed to add networks: %@"
+ "WiFi Repair: Failed to read MaxNetworks attribute"
+ "WiFi Repair: Failed to remove '%@': %@"
+ "WiFi Repair: Feature not enabled"
+ "WiFi Repair: Found %lu network(s) on device: %@"
+ "WiFi Repair: No preferred networks provided, skipping repair"
+ "WiFi Repair: Reading device network capacity and current networks"
+ "WiFi Repair: ReorderNetwork failed for '%@': %@"
+ "WiFi Repair: Reordering had %lu failures, continuing"
+ "WiFi repair failed: unable to add home network"
+ "WiFi repair failed: unable to remove existing network"
+ "[%{public}@] %lu of %lu commands failed. First error: %{public}@ %ld"
+ "[%{public}@] Accessory for nodeID %@ is not network-commissioning-ready; skipping"
+ "[%{public}@] Accessory reported null value for instanceID %{public}@."
+ "[%{public}@] Accessory server is no longer available, skipping OTA provider announcement"
+ "[%{public}@] Apple Lock DoorPositionDetectionEnabled changed to %{public}@ on endpoint %{public}@, re-enumerating services"
+ "[%{public}@] Apple Lock DoorPositionDetectionEnabled is false for characteristic %@ at endpoint %@ of node %@"
+ "[%{public}@] BDX skip {nodeID = %{public}@, name = %{private}@, blockIndex = %{public}@, bytesToSkip = %{public}@, offset = %{public}@}"
+ "[%{public}@] Cannot get the status of the software update, announcing OTA provider anyway: %{public}@ (%ld)"
+ "[%{public}@] Cannot parse Matter onboarding payload for commissionable-node presence check: %{public}@"
+ "[%{public}@] Commissionable-node powered check: discriminator=%{public}@ vendorID=%{public}@ productID=%{public}@ matchingNodePresent=%{public}d (%lu present)"
+ "[%{public}@] Connecting pending fabric: %@"
+ "[%{public}@] Current device cannot be an OTA provider for node %{public}@ (fabric found: %{public}@)"
+ "[%{public}@] Day 1 firmware update flag cleared for accessory server [%{public}@]"
+ "[%{public}@] Day 1 firmware update is in progress (%@), postponing the retry for accessory server [%{public}@]"
+ "[%{public}@] Day 1 firmware update not resumed, not allowed on this device for node %@ (trigger: %{public}@)"
+ "[%{public}@] Day 1 firmware update resume is waiting for the chip delegate for node %@"
+ "[%{public}@] Day 1 firmware update resume requested after service enumeration for node %@ (chip delegate attached: %{public}@, OTA state: %{public}@, announce timer set: %{public}@)"
+ "[%{public}@] Day 1 firmware update retry skipped, accessory server [%{public}@] is unreachable"
+ "[%{public}@] Day 1 firmware update retry skipped, cannot get the status of the update for accessory server [%{public}@], error %{public}@ %ld"
+ "[%{public}@] Day 1 firmware update retry skipped, no update available for accessory server [%{public}@]"
+ "[%{public}@] Deferred Matter commissioning not allowed on this controller device; leaving nodeID %@ pending"
+ "[%{public}@] Deferred service re-enumeration complete with error domain: %{public}@ code: %ld"
+ "[%{public}@] Delegate does not support fabric-scoped Thread credential retrieval"
+ "[%{public}@] Dropping redundant On write batched with Brightness. accessoryUUID: %{public}@"
+ "[%{public}@] Element data array missing from array type %@"
+ "[%{public}@] Enumeration per Apple Lock DoorPositionDetectionEnabled change complete with error domain: %{public}@ code: %ld"
+ "[%{public}@] FATAL Error: Failed to generate operational cert for fabric ID %@. error: %@"
+ "[%{public}@] Failed to fetch Preferred Thread Credentials from owner, error domain: %{public}@ code: %ld"
+ "[%{public}@] Failed to persist HomeMatterFabricCommissioningDone state, error domain: %{public}@ code: %ld"
+ "[%{public}@] Failed to persist WED support from commissionee info: %@"
+ "[%{public}@] Failed to persist eMAC from commissionee info: %@"
+ "[%{public}@] Failed to set up commissioning session with MatterSupport ECM: %@"
+ "[%{public}@] Failed to set up commissioning session: %@"
+ "[%{public}@] Finalize already complete; skipping resume and releasing exclusive slot"
+ "[%{public}@] Finalize failed after Matter commissioning completed; scheduling finalize retry with backoff"
+ "[%{public}@] Finalize retry already scheduled; not stacking another"
+ "[%{public}@] Finalize retry timer fired; enqueuing resume attempt"
+ "[%{public}@] Firmware update connection attempt for an accessory with nodeID %@, error = %@"
+ "[%{public}@] Lock acquired"
+ "[%{public}@] Lock handed to next waiter (pending=%lu)"
+ "[%{public}@] Lock is held; queued waiter (pending=%lu)"
+ "[%{public}@] Lock released"
+ "[%{public}@] Malformed ServerList entry while checking for %{public}@ cluster"
+ "[%{public}@] Network Repair: ArmFailSafe failed: %@"
+ "[%{public}@] Network Repair: ArmFailSafe returned error code: %@"
+ "[%{public}@] Network Repair: Arming fail-safe (60s)"
+ "[%{public}@] Network Repair: CommissioningComplete failed: %@"
+ "[%{public}@] Network Repair: CommissioningComplete returned error code: %@"
+ "[%{public}@] Network Repair: CommissioningComplete succeeded"
+ "[%{public}@] Network Repair: Device has dual NetworkCommissioning clusters: %@ (WiFi: %@, Thread: %@)"
+ "[%{public}@] Network Repair: Disarm fail-safe failed: %@"
+ "[%{public}@] Network Repair: Disarm fail-safe returned error code: %@"
+ "[%{public}@] Network Repair: Disarming fail-safe (rollback)"
+ "[%{public}@] Network Repair: Fail-safe armed"
+ "[%{public}@] Network Repair: Failed to read parts list from root endpoint"
+ "[%{public}@] Network Repair: Found NetworkCommissioning cluster at endpoint %@ with FeatureMap 0x%lx"
+ "[%{public}@] Network Repair: No Matter device available"
+ "[%{public}@] Network Repair: No NetworkCommissioning cluster found for interface type 0x%lx"
+ "[%{public}@] Network Repair: Sending CommissioningComplete"
+ "[%{public}@] No %{public}@ cluster in any of %lu endpoints"
+ "[%{public}@] No device storage data source; cannot persist WED info for nodeID %@"
+ "[%{public}@] No endpoints available for diagnostic clusters for accessory %{public}@ %{private}@"
+ "[%{public}@] No paired Brightness response for dropped On write; sending On write instead"
+ "[%{public}@] Node %@ completed Matter fabric commissioning but not finalize; resuming finalize"
+ "[%{public}@] OTA announce timer is already set, not updating the OTA provider for node %@"
+ "[%{public}@] Read color control attribute colorCapabilities supportsColorTempFeature: %@ accessoryRange: [%@ : %@] allowedRange: [%@ : %@]"
+ "[%{public}@] Request to set up reporting"
+ "[%{public}@] Resuming finalize (attempt %lu)"
+ "[%{public}@] Resuming finalize for already-commissioned deferred Matter accessory with onboarding URL %{private}@"
+ "[%{public}@] Resuming the Day 1 firmware update with the OTA announce timer for node %@ (trigger: %{public}@)"
+ "[%{public}@] Retrying the Day 1 firmware update for accessory server [%{public}@]"
+ "[%{public}@] Scheduling finalize retry #%lu in %.0f seconds"
+ "[%{public}@] Server is not enabled. Not updating default OTA provider"
+ "[%{public}@] ServerList value is not an array while checking for %{public}@ cluster"
+ "[%{public}@] Skipping resume finalize: accessory server is disabled, has no controller, or the browser has died"
+ "[%{public}@] Starting Day 1 firmware update retry timer with delay of %f seconds for accessory server [%{public}@]"
+ "[%{public}@] Stop idle reset timer for accessory server [%{public}@]"
+ "[%{public}@] Target Position reported null; falling back to Current Position"
+ "[%{public}@] The software update is not available, no need to announce OTA provider"
+ "[%{public}@] Thread Repair: AddOrUpdateThreadNetwork failed: %@"
+ "[%{public}@] Thread Repair: AddOrUpdateThreadNetwork returned status: %@"
+ "[%{public}@] Thread Repair: ConnectNetwork failed: %@"
+ "[%{public}@] Thread Repair: ConnectNetwork returned status: %@"
+ "[%{public}@] Thread Repair: ConnectNetwork with Extended PAN ID: %@"
+ "[%{public}@] Thread Repair: Device already on home's Thread network"
+ "[%{public}@] Thread Repair: Extended PAN ID mismatch, updating credentials"
+ "[%{public}@] Thread Repair: Failed to extract Extended PAN ID from dataset"
+ "[%{public}@] Thread Repair: Feature not enabled"
+ "[%{public}@] Thread Repair: Found Thread network with Extended PAN ID: %@"
+ "[%{public}@] Thread Repair: No Thread network on device, adding home network"
+ "[%{public}@] Thread Repair: No operational dataset provided, skipping repair"
+ "[%{public}@] Thread Repair: Successfully connected to Thread network"
+ "[%{public}@] Thread Repair: Successfully updated Thread network"
+ "[%{public}@] Thread StopAccessoryPairing completed, error domain: %{public}@ code: %ld"
+ "[%{public}@] Thread credential fabric %{public}@ does not match current browser fabric %{public}@"
+ "[%{public}@] Topology is nil"
+ "[%{public}@] Unlock called while not locked; ignoring"
+ "[%{public}@] Update default OTA provider completed for server:%@ with Error: %@."
+ "[%{public}@] Update default OTA provider completed for server:%@."
+ "[%{public}@] Using DoorPositionDetectionEnabled from endpoint %@ for the DoorLock at endpoint %@ of node %@"
+ "[%{public}@] WiFi Repair: AddOrUpdateWiFiNetwork failed for '%@': %@"
+ "[%{public}@] WiFi Repair: Added network '%@'"
+ "[%{public}@] WiFi Repair: Adding %lu missing network(s)"
+ "[%{public}@] WiFi Repair: All preferred networks already on device, reordering"
+ "[%{public}@] WiFi Repair: At capacity (%lu/%@), removing '%@' to add '%@'"
+ "[%{public}@] WiFi Repair: At capacity (%lu/%@), updating %lu existing home network(s)"
+ "[%{public}@] WiFi Repair: Capacity limited - adding %lu of %lu missing networks"
+ "[%{public}@] WiFi Repair: Device WiFi capacity: %lu current, %@ max"
+ "[%{public}@] WiFi Repair: Device at capacity and no primary network available"
+ "[%{public}@] WiFi Repair: Failed to add networks: %@"
+ "[%{public}@] WiFi Repair: Failed to read MaxNetworks attribute"
+ "[%{public}@] WiFi Repair: Failed to remove '%@': %@"
+ "[%{public}@] WiFi Repair: Feature not enabled"
+ "[%{public}@] WiFi Repair: Found %lu network(s) on device: %@"
+ "[%{public}@] WiFi Repair: No preferred networks provided, skipping repair"
+ "[%{public}@] WiFi Repair: Reading device network capacity and current networks"
+ "[%{public}@] WiFi Repair: ReorderNetwork failed for '%@': %@"
+ "[%{public}@] WiFi Repair: Reordering had %lu failures, continuing"
+ "[%{public}@] [Flow: %@] Cached user for uniqueID %@ at index %@ is stale on the lock"
+ "[%{public}@] [Flow: %@] Cached user has no issuer key index, reading userIndex: %ld with its credentials"
+ "[%{public}@] [Flow: %@] Calling completion with error: %{public}@ %ld"
+ "[%{public}@] [Flow: %@] Clearing %lu abandoned users that belong to deleted fabrics"
+ "[%{public}@] [Flow: %@] Couldn't read the user of %@ of %lu PINs, first error: %{public}@ %ld"
+ "[%{public}@] [Flow: %@] Dropping credential whose user slot is marked Available. Credential: %@"
+ "[%{public}@] [Flow: %@] Failed to clear credential with error: %{public}@ %ld"
+ "[%{public}@] [Flow: %@] Failed to clear every abandoned user, continuing: %{public}@ %ld"
+ "[%{public}@] [Flow: %@] Failed to read user %@ of a PIN credential, error: %{public}@ %ld"
+ "[%{public}@] [Flow: %@] Failed to verify cached user for userUniqueID %{public}@, walking the lock: %{public}@ %ld"
+ "[%{public}@] [Flow: %@] Found cached user for userUniqueID %@ at index %@, verifying"
+ "[%{public}@] [Flow: %@] Lock reports user %ld has no room for a PIN"
+ "[%{public}@] [NewFlow: %@ {\"Feature\":\"Lock ReadWrite\"}] %s door with accessoryUUID: %@"
+ "[%{public}@] _connectPendingFabricConnectionsForTargetFabricUUID for - %@"
+ "[%{public}@] resumeFinalizeForCommissionedAccessoryWithOnboardingURL called but already resuming; ignoring"
+ "[%{public}@] verifyHAPCharacteristicSupportWithRequiredAttributeValuesAtCHIPEndpoint shortCharacteristicKey = %@, clusterClassName = %@, hapServicesToCheckForRequiredAttributeValues = %@, hapCharacteristicsToCheckForRequiredAttributeValues = %@, curHAPCharacteristicAttributesToCheck = %@"
+ "[Flow: %@] Cached user for uniqueID %@ at index %@ is stale on the lock"
+ "[Flow: %@] Cached user has no issuer key index, reading userIndex: %ld with its credentials"
+ "[Flow: %@] Calling completion with error: %{public}@ %ld"
+ "[Flow: %@] Clearing %lu abandoned users that belong to deleted fabrics"
+ "[Flow: %@] Couldn't read the user of %@ of %lu PINs, first error: %{public}@ %ld"
+ "[Flow: %@] Dropping credential whose user slot is marked Available. Credential: %@"
+ "[Flow: %@] Failed to clear credential with error: %{public}@ %ld"
+ "[Flow: %@] Failed to clear every abandoned user, continuing: %{public}@ %ld"
+ "[Flow: %@] Failed to read user %@ of a PIN credential, error: %{public}@ %ld"
+ "[Flow: %@] Failed to verify cached user for userUniqueID %{public}@, walking the lock: %{public}@ %ld"
+ "[Flow: %@] Found cached user for userUniqueID %@ at index %@, verifying"
+ "[Flow: %@] Lock reports user %ld has no room for a PIN"
+ "[NewFlow: %@ {\"Feature\":\"Lock ReadWrite\"}] %s door with accessoryUUID: %@"
+ "_connectPendingFabricConnectionsForTargetFabricUUID for - %@"
+ "chip delegate"
+ "enumeration"
+ "hmmtr.asyncmutex"
+ "hmmtr.dayone.fwupdate.retry.interval"
+ "maxNetworks"
+ "networkingStatus"
+ "q24@?0@\"<HMMTRMultiFabricDataStoreQueryV2FabricDataItem>\"8@\"<HMMTRMultiFabricDataStoreQueryV2FabricDataItem>\"16"
+ "readAttributeDoorStateWithCompletion:"
+ "resumeFinalizeForCommissionedAccessoryWithOnboardingURL called but already resuming; ignoring"
+ "v16@?0@8"
+ "v24@?0@\"MTRNetworkCommissioningClusterConnectNetworkResponseParams\"8@\"NSError\"16"
+ "v24@?0@\"MTRNetworkCommissioningClusterNetworkConfigResponseParams\"8@\"NSError\"16"
+ "verifyHAPCharacteristicSupportWithRequiredAttributeValuesAtCHIPEndpoint shortCharacteristicKey = %@, clusterClassName = %@, hapServicesToCheckForRequiredAttributeValues = %@, hapCharacteristicsToCheckForRequiredAttributeValues = %@, curHAPCharacteristicAttributesToCheck = %@"
+ "\xf0\xd2\xf0\xf0\xf0A\xf0\xc1"
- "@\"HMFFuture\"16@?0@\"MTRDoorLockClusterGetUserResponseParams\"8"
- "Accessory for nodeID %@ is not user configuration ready; skipping"
- "Connecting pending fabric fabric: %@"
- "Element data data array missing from array type %@"
- "FATAL Error: Failed to generate ooperational cert for fabric ID %@. error: %@"
- "Failed to setup commissioning session with MatterSupport ECM: %@"
- "Failed to setup commissioning session: %@"
- "Firmware update connection attempt for a accessory with nodeID %@, error = %@"
- "No %@ cluster in any endpoints %@."
- "No endpoints available for diagnostic clusters for HAPAccessory: %@"
- "Notifying matter petric pairing step %@"
- "Optional characteristic %@ on endpoint %@ of node %@ requires an additional Optional Matter attribute check"
- "Read color control attribute colorCapabilities supportsColorTempFeature: %@ accessoryRange: [%@ : %@]  allowedRange: [%@ : %@]"
- "Request to setup reporting"
- "RequiresOptionalMatterAttribute"
- "Thread StopAccessoryPairing completed, error: %@"
- "[%{public}@] Accessory for nodeID %@ is not user configuration ready; skipping"
- "[%{public}@] Connecting pending fabric fabric: %@"
- "[%{public}@] Element data data array missing from array type %@"
- "[%{public}@] FATAL Error: Failed to generate ooperational cert for fabric ID %@. error: %@"
- "[%{public}@] Failed to setup commissioning session with MatterSupport ECM: %@"
- "[%{public}@] Failed to setup commissioning session: %@"
- "[%{public}@] Firmware update connection attempt for a accessory with nodeID %@, error = %@"
- "[%{public}@] No %@ cluster in any endpoints %@."
- "[%{public}@] No endpoints available for diagnostic clusters for HAPAccessory: %@"
- "[%{public}@] Notifying matter petric pairing step %@"
- "[%{public}@] Optional characteristic %@ on endpoint %@ of node %@ requires an additional Optional Matter attribute check"
- "[%{public}@] Read color control attribute colorCapabilities supportsColorTempFeature: %@ accessoryRange: [%@ : %@]  allowedRange: [%@ : %@]"
- "[%{public}@] Request to setup reporting"
- "[%{public}@] Thread StopAccessoryPairing completed, error: %@"
- "[%{public}@] [Flow: %@] Begin process to re-add AliroCredentialsToUser: %@"
- "[%{public}@] [Flow: %@] Cached user is stale on the lock: %@"
- "[%{public}@] [Flow: %@] Cached user matches identifiers with the lock's current user on index %ld."
- "[%{public}@] [Flow: %@] Calling completion with error: %@"
- "[%{public}@] [Flow: %@] Clear abandoned user: %@ since it belongs to a deleted fabric"
- "[%{public}@] [Flow: %@] Could not find corresponding issuer key index in our cache for userIndex: %ld."
- "[%{public}@] [Flow: %@] Dropping credential that we could not fetch a user for. Credential: %@, Error: %@"
- "[%{public}@] [Flow: %@] Dropping credential that we could not fetch a user for. The user slot was marked Available. Credential: %@"
- "[%{public}@] [Flow: %@] Failed to remove user with index: %@ and uniqueID: %@. Error: %@"
- "[%{public}@] [Flow: %@] Failure to remove all abandoned users with error: %@"
- "[%{public}@] [Flow: %@] Found user on index verify userUniqueID %@"
- "[%{public}@] [Flow: %@] Successfully removed %lu abandoned users"
- "[%{public}@] [Flow: %@] issuerCredentialForUser: %@"
- "[%{public}@] [Flow: %@] pinCredentialForUser: %@"
- "[%{public}@] [NewFlow: %@ {\"Feature\":\"Lock ReadWrite\"}] Locking door with accessoryUUID: %@ completionHandler: %@"
- "[%{public}@] [NewFlow: %@ {\"Feature\":\"Lock ReadWrite\"}] Unlocking door with accessoryUUID: %@ completionHandler: %@"
- "[%{public}@] _connectPendingFabricConnectionsForTargetFabricUUIDID for - %@"
- "[%{public}@] verifyHAPCharacteristicSupportWithRequiredAttributeValuesAtCHIPEndpoint shortCharacteristicKey = %@, clusterClassName = %@,  hapServicesToCheckForRequiredAttributeValues = %@, hapCharacteristicsToCheckForRequiredAttributeValues = %@, curHAPCharacteristicAttributesToCheck = %@"
- "[Flow: %@] Begin process to re-add AliroCredentialsToUser: %@"
- "[Flow: %@] Cached user is stale on the lock: %@"
- "[Flow: %@] Cached user matches identifiers with the lock's current user on index %ld."
- "[Flow: %@] Calling completion with error: %@"
- "[Flow: %@] Clear abandoned user: %@ since it belongs to a deleted fabric"
- "[Flow: %@] Could not find corresponding issuer key index in our cache for userIndex: %ld."
- "[Flow: %@] Dropping credential that we could not fetch a user for. Credential: %@, Error: %@"
- "[Flow: %@] Dropping credential that we could not fetch a user for. The user slot was marked Available. Credential: %@"
- "[Flow: %@] Failed to remove user with index: %@ and uniqueID: %@. Error: %@"
- "[Flow: %@] Failure to remove all abandoned users with error: %@"
- "[Flow: %@] Found user on index verify userUniqueID %@"
- "[Flow: %@] Successfully removed %lu abandoned users"
- "[Flow: %@] issuerCredentialForUser: %@"
- "[Flow: %@] pinCredentialForUser: %@"
- "[NewFlow: %@ {\"Feature\":\"Lock ReadWrite\"}] Locking door with accessoryUUID: %@ completionHandler: %@"
- "[NewFlow: %@ {\"Feature\":\"Lock ReadWrite\"}] Unlocking door with accessoryUUID: %@ completionHandler: %@"
- "_connectPendingFabricConnectionsForTargetFabricUUIDID for - %@"
- "aliroCredentials"
- "elementData"
- "v24@?0@\"<HMFAlwaysNil>\"8@\"NSError\"16"
- "v24@?0@\"MTRDoorLockClusterGetUserResponseParams\"8@\"NSError\"16"
- "verifyHAPCharacteristicSupportWithRequiredAttributeValuesAtCHIPEndpoint shortCharacteristicKey = %@, clusterClassName = %@,  hapServicesToCheckForRequiredAttributeValues = %@, hapCharacteristicsToCheckForRequiredAttributeValues = %@, curHAPCharacteristicAttributesToCheck = %@"
- "\xf0\xd2\xf0\xf0\xf01\xf0a"
```
