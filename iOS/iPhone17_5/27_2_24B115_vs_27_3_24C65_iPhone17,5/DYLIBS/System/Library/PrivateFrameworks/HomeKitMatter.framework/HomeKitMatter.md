## HomeKitMatter

> `/System/Library/PrivateFrameworks/HomeKitMatter.framework/HomeKitMatter`

```diff

-1520.2.7.1.3
-  __TEXT.__text: 0x18d560
-  __TEXT.__objc_methlist: 0xb0cc
-  __TEXT.__const: 0x2c8
+1535.3.8.1.102
+  __TEXT.__text: 0x192128
+  __TEXT.__objc_methlist: 0xb2fc
+  __TEXT.__const: 0x2a8
   __TEXT.__dlopen_cstrs: 0x58
-  __TEXT.__gcc_except_tab: 0x3414
-  __TEXT.__cstring: 0x730a
-  __TEXT.__oslogstring: 0x51beb
+  __TEXT.__gcc_except_tab: 0x33e0
+  __TEXT.__cstring: 0x73ea
+  __TEXT.__oslogstring: 0x53026
   __TEXT.__ustring: 0x68
-  __TEXT.__unwind_info: 0x32f8
+  __TEXT.__unwind_info: 0x33b8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x4ba8
+  __DATA_CONST.__const: 0x4da8
   __DATA_CONST.__objc_classlist: 0x460
   __DATA_CONST.__objc_catlist: 0x50
   __DATA_CONST.__objc_protolist: 0x138
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x7360
+  __DATA_CONST.__objc_selrefs: 0x74f0
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x318
-  __DATA_CONST.__objc_arraydata: 0x250
-  __DATA_CONST.__got: 0xa48
-  __AUTH_CONST.__const: 0x1200
-  __AUTH_CONST.__cfstring: 0x70a0
-  __AUTH_CONST.__objc_const: 0x106e0
-  __AUTH_CONST.__objc_intobj: 0x1830
-  __AUTH_CONST.__objc_arrayobj: 0x198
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
   __AUTH.__objc_data: 0x1ea0
-  __DATA.__objc_ivar: 0xbb8
+  __DATA.__objc_ivar: 0xbdc
   __DATA.__data: 0xea0
-  __DATA.__bss: 0x4b8
+  __DATA.__bss: 0x4c8
   __DATA_DIRTY.__objc_data: 0xd20
-  __DATA_DIRTY.__bss: 0xb0
+  __DATA_DIRTY.__bss: 0xa0
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /System/Library/PrivateFrameworks/UARPKit.framework/UARPKit
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 4607
-  Symbols:   7533
-  CStrings:  5951
+  Functions: 4683
+  Symbols:   7635
+  CStrings:  6017
 
Symbols:
+ +[HMMTRUtilities isNullMTRClusterReadResultValue:]
+ -[HMMTRAccessoryServer _handleAppleLockDoorPositionDetectionEnabledReport:]
+ -[HMMTRAccessoryServer _resolvePairedBrightnessResultForDroppedOnOperation:requestTuple:responseTuples:]
+ -[HMMTRAccessoryServer _resumeDayOneFwUpdateIfReadyWithTrigger:]
+ -[HMMTRAccessoryServer cachedTopology]
+ -[HMMTRAccessoryServer dayOneFwUpdateFlagDidClear]
+ -[HMMTRAccessoryServer dayOneResumePending]
+ -[HMMTRAccessoryServer enhancedMetricsSupportedCache]
+ -[HMMTRAccessoryServer otaFileTotalSkippedBytes]
+ -[HMMTRAccessoryServer requestDayOneFwUpdateResume]
+ -[HMMTRAccessoryServer setCachedTopology:]
+ -[HMMTRAccessoryServer setDayOneResumePending:]
+ -[HMMTRAccessoryServer setEnhancedMetricsSupportedCache:]
+ -[HMMTRAccessoryServer setOtaFileTotalSkippedBytes:]
+ -[HMMTRAccessoryServerBrowser updateOTAProviderForServer:]
+ -[HMMTRDescriptorClusterManager _isDoorPositionDetectionDisabledForDoorLockAtCHIPEndpoint:device:]
+ -[HMMTRDoorLockClusterAPIRouter appendAliroCredentialsToUsers:flow:completion:]
+ -[HMMTRDoorLockClusterAPIRouter findEvictableEndpointKeyIndexForUserIndex:flow:completion:]
+ -[HMMTRDoorLockClusterAPIRouter getAppleAliroCredentialsWithCredentialType:flow:]
+ -[HMMTRDoorLockClusterAPIRouter getUserWithParams:flow:completion:]
+ -[HMMTRDoorLockClusterAPIRouter sweepAppleAliroCredentialsWithFlow:]
+ -[HMMTRDoorLockClusterAPIRouter walkAppleAliroCredentialsWithCredentialType:flow:visit:]
+ -[HMMTRDoorLockClusterAPIRouter walkAppleAliroCredentialsWithCredentialType:startingAtIndex:flow:visit:]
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
+ GCC_except_table1912
+ GCC_except_table1913
+ GCC_except_table1914
+ GCC_except_table1916
+ GCC_except_table1919
+ GCC_except_table1922
+ GCC_except_table1924
+ GCC_except_table1926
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
+ GCC_except_table2320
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
+ GCC_except_table2983
+ GCC_except_table3006
+ GCC_except_table3007
+ GCC_except_table3008
+ GCC_except_table3009
+ GCC_except_table3010
+ GCC_except_table3011
+ GCC_except_table3012
+ GCC_except_table3013
+ GCC_except_table3023
+ GCC_except_table3025
+ GCC_except_table3056
+ GCC_except_table3078
+ GCC_except_table3091
+ GCC_except_table3094
+ GCC_except_table3098
+ GCC_except_table3113
+ GCC_except_table3116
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
+ GCC_except_table4297
+ GCC_except_table4343
+ GCC_except_table4348
+ GCC_except_table4351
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
+ _OBJC_CLASS_$_NAScheduler
+ _OBJC_CLASS_$_NSProcessInfo
+ _OBJC_IVAR_$_HMMTRAccessoryServer._cachedTopology
+ _OBJC_IVAR_$_HMMTRAccessoryServer._dayOneResumePending
+ _OBJC_IVAR_$_HMMTRAccessoryServer._enhancedMetricsSupportedCache
+ _OBJC_IVAR_$_HMMTRAccessoryServer._otaFileTotalSkippedBytes
+ _OBJC_IVAR_$_HMMTRFirmwareUpdateStatus._dayOneRetryTimer
+ _OBJC_IVAR_$_HMMTRProtocolOperation._pairedWriteError
+ _OBJC_IVAR_$_HMMTRSyncClusterDoorLock._knownCurrentFabricIndex
+ _OBJC_IVAR_$_HMMTRSyncClusterDoorLock._lastOperationProgressUptime
+ _OBJC_IVAR_$_HomeUserSlotResults._usersOfOurFabric
+ ___104-[HMMTRDoorLockClusterAPIRouter walkAppleAliroCredentialsWithCredentialType:startingAtIndex:flow:visit:]_block_invoke
+ ___121-[HMMTRSyncClusterDoorLock findAllUsersWithCreatorFabricIndex:indexStartingAtSlot:assumingTotalNumberOfSlots:users:flow:]_block_invoke
+ ___156-[HMMTRSyncClusterDoorLock findHomeUserWithUniqueID:indexStartingAtSlot:assumingTotalNumberOfSlots:availableSlots:usersOfOurFabric:currentFabricIndex:flow:]_block_invoke
+ ___39-[HMMTRSyncClusterDoorLock getAllUsers]_block_invoke_2
+ ___40-[HMMTRAccessoryServer setChipDelegate:]_block_invoke
+ ___44-[HMMTRSyncClusterDoorLock clearUsers:flow:]_block_invoke
+ ___47-[HMMTRAnnounceOtaSchedulerTimer timerDidFire:]_block_invoke
+ ___49-[HMMTRFirmwareUpdateStatus _retryDayOneFwUpdate]_block_invoke
+ ___49-[HMMTRFirmwareUpdateStatus _retryDayOneFwUpdate]_block_invoke_2
+ ___49-[HMMTRSyncClusterDoorLock _getUserAtIndex:flow:]_block_invoke
+ ___49-[HMMTRSyncClusterDoorLock _getUserAtIndex:flow:]_block_invoke_2
+ ___51-[HMMTRAccessoryServer requestDayOneFwUpdateResume]_block_invoke
+ ___52-[HMMTRSyncClusterDoorLock reverifyCachedUser:flow:]_block_invoke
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
+ ___74-[HMMTRSyncClusterDoorLock addOrUpdatePinCodeWithValue:forUserIndex:flow:]_block_invoke_3
+ ___74-[HMMTRSyncClusterDoorLock setDoorLocked:accessoryUUID:completionHandler:]_block_invoke
+ ___74-[HMMTRSyncClusterDoorLock setDoorLocked:accessoryUUID:completionHandler:]_block_invoke_2
+ ___75-[HMMTRAccessoryServer _handleAppleLockDoorPositionDetectionEnabledReport:]_block_invoke
+ ___75-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:countsAsProgress:flow:]_block_invoke
+ ___75-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:countsAsProgress:flow:]_block_invoke_2
+ ___75-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:countsAsProgress:flow:]_block_invoke_3
+ ___75-[HMMTRSyncClusterDoorLock ensureAccessoryConnected:countsAsProgress:flow:]_block_invoke_4
+ ___79-[HMMTRDoorLockClusterAPIRouter appendAliroCredentialsToUsers:flow:completion:]_block_invoke
+ ___79-[HMMTRDoorLockClusterAPIRouter appendAliroCredentialsToUsers:flow:completion:]_block_invoke_2
+ ___79-[HMMTRDoorLockClusterAPIRouter appendAliroCredentialsToUsers:flow:completion:]_block_invoke_3
+ ___81-[HMMTRDoorLockClusterAPIRouter getAppleAliroCredentialsWithCredentialType:flow:]_block_invoke
+ ___81-[HMMTRDoorLockClusterAPIRouter getAppleAliroCredentialsWithCredentialType:flow:]_block_invoke_2
+ ___90-[HMMTRSyncClusterDoorLock addOrUpdateIssuerKeyData:forUserUniqueID:isUnifiedAccess:flow:]_block_invoke_2
+ ___90-[HMMTRSyncClusterDoorLock addOrUpdateIssuerKeyData:forUserUniqueID:isUnifiedAccess:flow:]_block_invoke_3
+ ___91-[HMMTRDoorLockClusterAPIRouter findEvictableEndpointKeyIndexForUserIndex:flow:completion:]_block_invoke
+ ___91-[HMMTRDoorLockClusterAPIRouter findEvictableEndpointKeyIndexForUserIndex:flow:completion:]_block_invoke_2
+ ___91-[HMMTRDoorLockClusterAPIRouter findEvictableEndpointKeyIndexForUserIndex:flow:completion:]_block_invoke_3
+ ___92-[HMMTRSyncClusterDoorLock getAllUsersStartingAtSlot:assumingTotalNumberOfSlots:users:flow:]_block_invoke
+ ___98-[HMMTRDescriptorClusterManager _isDoorPositionDetectionDisabledForDoorLockAtCHIPEndpoint:device:]_block_invoke
+ ___HMMTRAllSettledFailingOnAnyError_block_invoke
+ ___HMMTRCredentialIndexOfType_block_invoke
+ ___HMMTRDoorLockErrorForSettledResults_block_invoke
+ ___block_descriptor_32_e27_"NAFuture"16?0"NSArray"8l
+ ___block_descriptor_32_e49_B16?0"MTRDoorLockClusterGetUserResponseParams"8l
+ ___block_descriptor_40_e8_32bs_e45_{_HMFFutureBlockOutcome=q}16?0"HMFFuture"8ls32l8
+ ___block_descriptor_40_e8_32bs_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8
+ ___block_descriptor_40_e8_32s_e18_"NAFuture"16?08ls32l8
+ ___block_descriptor_40_e8_32s_e22_B16?0"NSDictionary"8ls32l8
+ ___block_descriptor_48_e8_32bs40r_e8_v16?08ls32l8r40l8
+ ___block_descriptor_48_e8_32s40bs_e16_"HMFFuture"8?0ls32l8s40l8
+ ___block_descriptor_48_e8_32s40r_e64_B24?0q8"MTRDoorLockClusterGetCredentialStatusResponseParams"16ls32l8r40l8
+ ___block_descriptor_48_e8_32s40s_e68_v24?0"HMMTRSoftwareUpdateProviderQueryResponseParams"8"NSError"16ls32l8s40l8
+ ___block_descriptor_48_e8_32s_e64_B24?0q8"MTRDoorLockClusterGetCredentialStatusResponseParams"16ls32l8
+ ___block_descriptor_49_e8_32s40s_e44_{_HMFFutureBlockOutcome=q}16?0"NSString"8ls32l8s40l8
+ ___block_descriptor_56_e8_32s40s48bs_e20_v24?08"NSError"16ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8
+ ___block_descriptor_57_e8_32s40s48s_e16_"HMFFuture"8?0ls32l8s40l8s48l8
+ ___block_descriptor_57_e8_32s40s48s_e44_{_HMFFutureBlockOutcome=q}16?0"NSNumber"8ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e22_v16?0"NSDictionary"8ls32l8s40l8s56l8s48l8
+ ___block_descriptor_64_e8_32s40s48s56bs_e43_{_HMFFutureBlockOutcome=q}16?0"NSError"8ls32l8s40l8s48l8s56l8
+ ___block_descriptor_65_e8_32s40s48s56s_e34_{_HMFFutureBlockOutcome=q}16?08ls32l8s40l8s48l8s56l8
+ ___block_descriptor_66_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48bs_e71_"NAFuture"16?0"MTRDoorLockClusterGetCredentialStatusResponseParams"8ls48l8s32l8s40l8
+ ___block_descriptor_72_e8_32s40s48s56s64bs_e20_v20?0B8"NSError"12ls64l8s32l8s40l8s48l8s56l8
+ ___block_descriptor_72_e8_32s40s48s56s_e50_{_HMFFutureBlockOutcome=q}16?0"<HMFAlwaysNil>"8ls32l8s40l8s48l8s56l8
+ ___block_descriptor_72_e8_32s40s48s_e87_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetCredentialStatusResponseParams"8ls32l8s40l8s48l8
+ ___block_descriptor_80_e8_32s40s48s56s64s72s_e44_{_HMFFutureBlockOutcome=q}16?0"NSNumber"8ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_80_e8_32s40s48s56s64s_e43_{_HMFFutureBlockOutcome=q}16?0"NSError"8ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_80_e8_32s40s48s56s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8s56l8
+ ___block_descriptor_88_e8_32s40s48s56s64s72s80bs_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ ___block_descriptor_89_e8_32s40s48s56s64s72s80s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8s56l8s64l8s72l8s80l8
+ _logCategory._hmf_once_t14
+ _logCategory._hmf_once_t1435
+ _logCategory._hmf_once_t357
+ _logCategory._hmf_once_t471
+ _logCategory._hmf_once_t67
+ _logCategory._hmf_once_t796
+ _logCategory._hmf_once_t90
+ _logCategory._hmf_once_v1436
+ _logCategory._hmf_once_v15
+ _logCategory._hmf_once_v358
+ _logCategory._hmf_once_v472
+ _logCategory._hmf_once_v68
+ _logCategory._hmf_once_v797
+ _logCategory._hmf_once_v91
- -[HMMTRDoorLockClusterAPIRouter getAppleAliroCredentialsWithCredentialType:startingAtIndex:credentials:flow:]
- -[HMMTRDoorLockClusterAPIRouter getUserWithParams:includeAliroCredentials:temporaryCachedAliroCredentials:flow:completion:]
- -[HMMTRSyncClusterDoorLock __getUserAtIndex:includeAliroCredentials:temporaryCachedAliroCredentials:flow:]
- -[HMMTRSyncClusterDoorLock findAllUsersWithCreatorFabricIndex:indexStartingAtSlot:assumingTotalNumberOfSlots:users:temporaryCachedAliroCredentials:flow:]
- -[HMMTRSyncClusterDoorLock findHomeUserWithUniqueID:indexStartingAtSlot:assumingTotalNumberOfSlots:availableSlots:currentFabricIndex:flow:]
- -[HMMTRSyncClusterDoorLock findHomeUserWithUniqueID:indexStartingAtSlot:assumingTotalNumberOfSlots:availableSlots:currentFabricIndex:temporaryCachedAliroCredentials:flow:]
- -[HMMTRSyncClusterDoorLock getAllUsersStartingAtSlot:assumingTotalNumberOfSlots:users:temporaryCachedAliroCredentials:flow:]
- -[HMMTRSyncClusterDoorLock issuerCredentialForUser:flow:]
- -[HMMTRSyncClusterDoorLock pinCredentialForUser:flow:]
- -[HMMTRSyncClusterDoorLock rfidCredentialForUser:flow:]
- GCC_except_table1058
- GCC_except_table1062
- GCC_except_table1064
- GCC_except_table1186
- GCC_except_table1246
- GCC_except_table1292
- GCC_except_table1300
- GCC_except_table1351
- GCC_except_table1359
- GCC_except_table1396
- GCC_except_table1434
- GCC_except_table1461
- GCC_except_table1658
- GCC_except_table1699
- GCC_except_table1851
- GCC_except_table1852
- GCC_except_table1853
- GCC_except_table1856
- GCC_except_table1876
- GCC_except_table1877
- GCC_except_table1878
- GCC_except_table1879
- GCC_except_table1880
- GCC_except_table1883
- GCC_except_table1886
- GCC_except_table1890
- GCC_except_table1891
- GCC_except_table1903
- GCC_except_table1905
- GCC_except_table1906
- GCC_except_table1907
- GCC_except_table1920
- GCC_except_table1930
- GCC_except_table1997
- GCC_except_table2003
- GCC_except_table2041
- GCC_except_table2124
- GCC_except_table2242
- GCC_except_table2244
- GCC_except_table2275
- GCC_except_table2284
- GCC_except_table2286
- GCC_except_table2335
- GCC_except_table2372
- GCC_except_table2396
- GCC_except_table2462
- GCC_except_table2751
- GCC_except_table2753
- GCC_except_table2755
- GCC_except_table2759
- GCC_except_table2820
- GCC_except_table2861
- GCC_except_table2908
- GCC_except_table2910
- GCC_except_table2941
- GCC_except_table2942
- GCC_except_table2943
- GCC_except_table2965
- GCC_except_table2966
- GCC_except_table2967
- GCC_except_table2968
- GCC_except_table2969
- GCC_except_table2970
- GCC_except_table2971
- GCC_except_table2972
- GCC_except_table2996
- GCC_except_table3015
- GCC_except_table3031
- GCC_except_table3050
- GCC_except_table3053
- GCC_except_table3057
- GCC_except_table3075
- GCC_except_table3079
- GCC_except_table3081
- GCC_except_table3111
- GCC_except_table3125
- GCC_except_table3137
- GCC_except_table3189
- GCC_except_table3190
- GCC_except_table3586
- GCC_except_table3611
- GCC_except_table3612
- GCC_except_table3613
- GCC_except_table3617
- GCC_except_table3622
- GCC_except_table3625
- GCC_except_table3641
- GCC_except_table3656
- GCC_except_table3725
- GCC_except_table3733
- GCC_except_table3735
- GCC_except_table3742
- GCC_except_table3743
- GCC_except_table3776
- GCC_except_table3785
- GCC_except_table3789
- GCC_except_table3823
- GCC_except_table3826
- GCC_except_table3834
- GCC_except_table3856
- GCC_except_table3860
- GCC_except_table3899
- GCC_except_table3901
- GCC_except_table3903
- GCC_except_table3920
- GCC_except_table3940
- GCC_except_table4017
- GCC_except_table4064
- GCC_except_table4082
- GCC_except_table4105
- GCC_except_table4109
- GCC_except_table4124
- GCC_except_table4125
- GCC_except_table4126
- GCC_except_table4132
- GCC_except_table4139
- GCC_except_table4144
- GCC_except_table4199
- GCC_except_table4221
- GCC_except_table4267
- GCC_except_table427
- GCC_except_table4272
- GCC_except_table4359
- GCC_except_table4360
- GCC_except_table4416
- GCC_except_table4419
- GCC_except_table4481
- GCC_except_table4543
- GCC_except_table4547
- GCC_except_table4551
- GCC_except_table4554
- GCC_except_table4587
- GCC_except_table502
- GCC_except_table540
- GCC_except_table542
- GCC_except_table572
- GCC_except_table576
- GCC_except_table578
- GCC_except_table580
- GCC_except_table753
- GCC_except_table754
- GCC_except_table811
- GCC_except_table812
- GCC_except_table813
- GCC_except_table886
- GCC_except_table928
- GCC_except_table978
- GCC_except_table982
- GCC_except_table984
- GCC_except_table986
- GCC_except_table988
- GCC_except_table992
- GCC_except_table995
- _AppleExtensionNeedsAdditionalConfigurationAttribute
- _HMErrorDomain
- _HMMTRIsSecondPartyProduct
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
- ___block_descriptor_32_e51_B32?0"MTRDoorLockClusterCredentialStruct"8Q16^B24l
- ___block_descriptor_40_e8_32s_e49_16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8
- ___block_descriptor_48_e8_32s40s_e60_"HMFFuture"16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8
- ___block_descriptor_56_e8_32s40s48bs_e20_v24?08"NSError"16ls48l8s32l8s40l8
- ___block_descriptor_56_e8_32s40s48bs_e36_v24?0"<HMFAlwaysNil>"8"NSError"16ls48l8s32l8s40l8
- ___block_descriptor_56_e8_32s40s48bs_e43_{_HMFFutureBlockOutcome=q}16?0"NSError"8ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s48bs_e44_{_HMFFutureBlockOutcome=q}16?0"NSString"8ls32l8s40l8s48l8
- ___block_descriptor_56_e8_32s40s48s_e45_{_HMFFutureBlockOutcome=q}16?0"HMFFuture"8ls32l8s40l8s48l8
- ___block_descriptor_64_e8_32s40s48s56bs_e44_{_HMFFutureBlockOutcome=q}16?0"NSNumber"8ls32l8s40l8s56l8s48l8
- ___block_descriptor_64_e8_32s40s48s_e87_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetCredentialStatusResponseParams"8ls32l8s40l8s48l8
- ___block_descriptor_65_e8_32s40s48s_e16_"HMFFuture"8?0ls32l8s40l8s48l8
- ___block_descriptor_66_e8_32s40s48s56bs_e61_v24?0"MTRDoorLockClusterGetUserResponseParams"8"NSError"16ls56l8s32l8s40l8s48l8
- ___block_descriptor_72_e8_32s40s48s56s64s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8s56l8s64l8
- ___block_descriptor_72_e8_32s40s48s_e71_"NAFuture"16?0"MTRDoorLockClusterGetCredentialStatusResponseParams"8ls32l8s40l8s48l8
- ___block_descriptor_73_e8_32s40s48s56s64bs_e20_v20?0B8"NSError"12ls64l8s32l8s40l8s48l8s56l8
- ___block_descriptor_73_e8_32s40s48s56s64s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8s56l8s64l8
- ___block_descriptor_88_e8_32s40s48s56s64s_e75_{_HMFFutureBlockOutcome=q}16?0"MTRDoorLockClusterGetUserResponseParams"8ls32l8s40l8s48l8s56l8s64l8
- _logCategory._hmf_once_t1419
- _logCategory._hmf_once_t346
- _logCategory._hmf_once_t49
- _logCategory._hmf_once_t492
- _logCategory._hmf_once_t62
- _logCategory._hmf_once_t786
- _logCategory._hmf_once_t88
- _logCategory._hmf_once_v1420
- _logCategory._hmf_once_v347
- _logCategory._hmf_once_v493
- _logCategory._hmf_once_v50
- _logCategory._hmf_once_v63
- _logCategory._hmf_once_v787
- _logCategory._hmf_once_v89
- _objc_sync_enter
- _objc_sync_exit
- _secondPartyProducts
CStrings:
+ "%lu of %lu commands failed. First error: %{public}@ %ld"
+ "00000025-0000-1000-8000-0026BB765291"
+ "@\"NAFuture\"16@?0@\"NSArray\"8"
+ "@\"NAFuture\"16@?0@8"
+ "A"
+ "Accessory reported null value for instanceID %{public}@."
+ "Accessory server is no longer available, skipping OTA provider announcement"
+ "Apple Lock DoorPositionDetectionEnabled changed to %{public}@ on endpoint %{public}@, re-enumerating services"
+ "Apple Lock DoorPositionDetectionEnabled is false for characteristic %@ at endpoint %@ of node %@"
+ "B16@?0@\"NSDictionary\"8"
+ "B24@?0q8@\"MTRDoorLockClusterGetCredentialStatusResponseParams\"16"
+ "BDX skip {nodeID = %{public}@, name = %{private}@, blockIndex = %{public}@, bytesToSkip = %{public}@, offset = %{public}@}"
+ "Cannot get the status of the software update, announcing OTA provider anyway: %{public}@ (%ld)"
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
+ "Dropping redundant On write batched with Brightness. accessoryUUID: %{public}@"
+ "Enumeration per Apple Lock DoorPositionDetectionEnabled change complete with error domain: %{public}@ code: %ld"
+ "Failed to set up commissioning session with MatterSupport ECM: %@"
+ "Failed to set up commissioning session: %@"
+ "HMMTRDoorLockDlStatus"
+ "HMMTRDoorLockFailedCommandCount"
+ "HMMTRDoorLockReadCredentialUserTuples"
+ "HMMTRDoorLockTotalCommandCount"
+ "InternalDayOneRetry"
+ "Locking"
+ "Malformed ServerList entry while checking for %{public}@ cluster"
+ "No paired Brightness response for dropped On write; sending On write instead"
+ "OTA announce timer is already set, not updating the OTA provider for node %@"
+ "Request to set up reporting"
+ "Resuming the Day 1 firmware update with the OTA announce timer for node %@ (trigger: %{public}@)"
+ "Retrying the Day 1 firmware update for accessory server [%{public}@]"
+ "Server is not enabled. Not updating default OTA provider"
+ "ServerList value is not an array while checking for %{public}@ cluster"
+ "Starting Day 1 firmware update retry timer with delay of %f seconds for accessory server [%{public}@]"
+ "Stop idle reset timer for accessory server [%{public}@]"
+ "The software update is not available, no need to announce OTA provider"
+ "Unlocking"
+ "Update default OTA provider completed for server:%@ with Error: %@."
+ "Update default OTA provider completed for server:%@."
+ "Using DoorPositionDetectionEnabled from endpoint %@ for the DoorLock at endpoint %@ of node %@"
+ "[%{public}@] %lu of %lu commands failed. First error: %{public}@ %ld"
+ "[%{public}@] Accessory reported null value for instanceID %{public}@."
+ "[%{public}@] Accessory server is no longer available, skipping OTA provider announcement"
+ "[%{public}@] Apple Lock DoorPositionDetectionEnabled changed to %{public}@ on endpoint %{public}@, re-enumerating services"
+ "[%{public}@] Apple Lock DoorPositionDetectionEnabled is false for characteristic %@ at endpoint %@ of node %@"
+ "[%{public}@] BDX skip {nodeID = %{public}@, name = %{private}@, blockIndex = %{public}@, bytesToSkip = %{public}@, offset = %{public}@}"
+ "[%{public}@] Cannot get the status of the software update, announcing OTA provider anyway: %{public}@ (%ld)"
+ "[%{public}@] Current device cannot be an OTA provider for node %{public}@ (fabric found: %{public}@)"
+ "[%{public}@] Day 1 firmware update flag cleared for accessory server [%{public}@]"
+ "[%{public}@] Day 1 firmware update is in progress (%@), postponing the retry for accessory server [%{public}@]"
+ "[%{public}@] Day 1 firmware update not resumed, not allowed on this device for node %@ (trigger: %{public}@)"
+ "[%{public}@] Day 1 firmware update resume is waiting for the chip delegate for node %@"
+ "[%{public}@] Day 1 firmware update resume requested after service enumeration for node %@ (chip delegate attached: %{public}@, OTA state: %{public}@, announce timer set: %{public}@)"
+ "[%{public}@] Day 1 firmware update retry skipped, accessory server [%{public}@] is unreachable"
+ "[%{public}@] Day 1 firmware update retry skipped, cannot get the status of the update for accessory server [%{public}@], error %{public}@ %ld"
+ "[%{public}@] Day 1 firmware update retry skipped, no update available for accessory server [%{public}@]"
+ "[%{public}@] Dropping redundant On write batched with Brightness. accessoryUUID: %{public}@"
+ "[%{public}@] Enumeration per Apple Lock DoorPositionDetectionEnabled change complete with error domain: %{public}@ code: %ld"
+ "[%{public}@] Failed to set up commissioning session with MatterSupport ECM: %@"
+ "[%{public}@] Failed to set up commissioning session: %@"
+ "[%{public}@] Malformed ServerList entry while checking for %{public}@ cluster"
+ "[%{public}@] No paired Brightness response for dropped On write; sending On write instead"
+ "[%{public}@] OTA announce timer is already set, not updating the OTA provider for node %@"
+ "[%{public}@] Request to set up reporting"
+ "[%{public}@] Resuming the Day 1 firmware update with the OTA announce timer for node %@ (trigger: %{public}@)"
+ "[%{public}@] Retrying the Day 1 firmware update for accessory server [%{public}@]"
+ "[%{public}@] Server is not enabled. Not updating default OTA provider"
+ "[%{public}@] ServerList value is not an array while checking for %{public}@ cluster"
+ "[%{public}@] Starting Day 1 firmware update retry timer with delay of %f seconds for accessory server [%{public}@]"
+ "[%{public}@] Stop idle reset timer for accessory server [%{public}@]"
+ "[%{public}@] The software update is not available, no need to announce OTA provider"
+ "[%{public}@] Update default OTA provider completed for server:%@ with Error: %@."
+ "[%{public}@] Update default OTA provider completed for server:%@."
+ "[%{public}@] Using DoorPositionDetectionEnabled from endpoint %@ for the DoorLock at endpoint %@ of node %@"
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
+ "chip delegate"
+ "enumeration"
+ "hmmtr.dayone.fwupdate.retry.interval"
+ "v16@?0@8"
+ "\xf0\xd2\xf0\xf0\xf0A\xf0\xc1"
- "@\"HMFFuture\"16@?0@\"MTRDoorLockClusterGetUserResponseParams\"8"
- "Failed to setup commissioning session with MatterSupport ECM: %@"
- "Failed to setup commissioning session: %@"
- "ProxPairing"
- "Refusing to commission vendor %@ product %@: pairing this accessory is not supported"
- "Request to setup reporting"
- "[%{public}@] Failed to setup commissioning session with MatterSupport ECM: %@"
- "[%{public}@] Failed to setup commissioning session: %@"
- "[%{public}@] Refusing to commission vendor %@ product %@: pairing this accessory is not supported"
- "[%{public}@] Request to setup reporting"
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
- "aliroCredentials"
- "elementData"
- "v24@?0@\"<HMFAlwaysNil>\"8@\"NSError\"16"
- "v24@?0@\"MTRDoorLockClusterGetUserResponseParams\"8@\"NSError\"16"
- "\xf0\xd2\xf0\xf0\xf0A\xf0\xb1"
```
