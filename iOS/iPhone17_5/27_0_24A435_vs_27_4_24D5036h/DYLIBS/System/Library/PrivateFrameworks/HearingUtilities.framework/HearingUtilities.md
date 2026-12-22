## HearingUtilities

> `/System/Library/PrivateFrameworks/HearingUtilities.framework/HearingUtilities`

```diff

-539.1.1.0.0
-  __TEXT.__text: 0xba044
-  __TEXT.__objc_methlist: 0x9434
-  __TEXT.__const: 0x7e4
-  __TEXT.__dlopen_cstrs: 0x85c
-  __TEXT.__cstring: 0x60da
+543.2.22.0.0
+  __TEXT.__text: 0xbc884
+  __TEXT.__objc_methlist: 0x957c
+  __TEXT.__const: 0x804
+  __TEXT.__dlopen_cstrs: 0x850
+  __TEXT.__cstring: 0x614c
   __TEXT.__swift5_typeref: 0x2a5
   __TEXT.__swift5_capture: 0x1d8
   __TEXT.__constg_swiftt: 0x1a0

   __TEXT.__swift5_assocty: 0x30
   __TEXT.__swift5_proto: 0x14
   __TEXT.__swift5_types: 0x1c
-  __TEXT.__oslogstring: 0xfdda
-  __TEXT.__gcc_except_tab: 0x290c
-  __TEXT.__unwind_info: 0x2ce8
+  __TEXT.__oslogstring: 0x1061c
+  __TEXT.__gcc_except_tab: 0x2960
+  __TEXT.__unwind_info: 0x2d20
   __TEXT.__eh_frame: 0x70
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x37e8
+  __DATA_CONST.__const: 0x3830
   __DATA_CONST.__objc_classlist: 0x218
   __DATA_CONST.__objc_catlist: 0x30
   __DATA_CONST.__objc_protolist: 0x120
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x56b8
+  __DATA_CONST.__objc_selrefs: 0x5798
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x1a0
-  __DATA_CONST.__objc_arraydata: 0x3f0
-  __DATA_CONST.__got: 0x778
+  __DATA_CONST.__objc_arraydata: 0x440
+  __DATA_CONST.__got: 0x780
   __AUTH_CONST.__const: 0x1638
-  __AUTH_CONST.__cfstring: 0x5d80
-  __AUTH_CONST.__objc_const: 0xc0a8
-  __AUTH_CONST.__objc_intobj: 0xa68
+  __AUTH_CONST.__cfstring: 0x5e20
+  __AUTH_CONST.__objc_const: 0xc1d8
+  __AUTH_CONST.__objc_intobj: 0xa38
+  __AUTH_CONST.__objc_arrayobj: 0x210
   __AUTH_CONST.__objc_dictobj: 0x410
-  __AUTH_CONST.__objc_arrayobj: 0x1e0
   __AUTH_CONST.__objc_doubleobj: 0x1870
-  __AUTH_CONST.__auth_got: 0xbb0
+  __AUTH_CONST.__auth_got: 0xbb8
   __AUTH.__objc_data: 0x11d8
   __AUTH.__data: 0xa8
-  __DATA.__objc_ivar: 0xa28
+  __DATA.__objc_ivar: 0xa40
   __DATA.__data: 0xf80
   __DATA.__bss: 0x820
   __DATA_DIRTY.__objc_data: 0x5a8

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: C656059B-62BE-3390-9127-718F45D5B9AE
-  Functions: 4138
-  Symbols:   6451
-  CStrings:  2113
+  UUID: 1F77243F-0028-394E-9E35-05F10F839E3E
+  Functions: 4170
+  Symbols:   6489
+  CStrings:  2140
 
Symbols:
+ -[AXHeardController controlCenterUIClient]
+ -[AXHeardController sendControlCenterMessage:withIdentifier:completion:]
+ -[AXHeardController setControlCenterUIClient:]
+ -[AXHearingAidDeviceController registerForRoutingOptionsUpdates]
+ -[HUAccessoryHearingSyncManager lastHPWriteTime]
+ -[HUAccessoryHearingSyncManager lastHPWriteValue]
+ -[HUAccessoryHearingSyncManager setLastHPWriteTime:]
+ -[HUAccessoryHearingSyncManager setLastHPWriteValue:]
+ -[HUComfortSoundsController allActiveCallsEnded]
+ -[HUComfortSoundsController recordEnablement]
+ -[HUComfortSoundsSettings lastEnablementBootSessionUUID]
+ -[HUComfortSoundsSettings setLastEnablementBootSessionUUID:]
+ -[HUHearingAidSettings reconcileAudioHandoffWithRoutingOptions]
+ -[HUNearbyHearingAidController isLocalOnlyProperty:]
+ -[HUNearbyHearingAidController lastPeerStateProbeDate]
+ -[HUNearbyHearingAidController refreshPeersStateIfNeeded]
+ -[HUNearbyHearingAidController setLastPeerStateProbeDate:]
+ -[HUNearbyLiveListenControlleriOS _refreshNearbyDevices]
+ -[HUNearbyLiveListenControlleriOS _scheduleEmptyStateForOutOfRangeDevice:]
+ -[HUNearbyLiveListenControlleriOS _sendCurrentStateToDevice:]
+ -[HUNearbyLiveListenControlleriOS pendingEmptyStateDevices]
+ -[HUNearbyLiveListenControlleriOS setPendingEmptyStateDevices:]
+ -[HUNoiseController addArtifactsDetectedIntervalWithStartDate:endDate:]
+ -[HUNoiseController artifactsDetectedIntervals]
+ -[HUNoiseController exposureDatumsFromSamples:]
+ -[HUNoiseController pruneExpiredArtifactsDetectedIntervalsForEndDate:]
+ -[HUNoiseController removeNoiseSamplesWithArtifacts:]
+ -[HUNoiseController setArtifactsDetectedIntervals:]
+ GCC_except_table1012
+ GCC_except_table1048
+ GCC_except_table1056
+ GCC_except_table1058
+ GCC_except_table1066
+ GCC_except_table1070
+ GCC_except_table1078
+ GCC_except_table1086
+ GCC_except_table1089
+ GCC_except_table1096
+ GCC_except_table1099
+ GCC_except_table1100
+ GCC_except_table1103
+ GCC_except_table1112
+ GCC_except_table1116
+ GCC_except_table1123
+ GCC_except_table1125
+ GCC_except_table1154
+ GCC_except_table1162
+ GCC_except_table1164
+ GCC_except_table1173
+ GCC_except_table1175
+ GCC_except_table1184
+ GCC_except_table1186
+ GCC_except_table1208
+ GCC_except_table1209
+ GCC_except_table1230
+ GCC_except_table1234
+ GCC_except_table1295
+ GCC_except_table1313
+ GCC_except_table1317
+ GCC_except_table1478
+ GCC_except_table1486
+ GCC_except_table1509
+ GCC_except_table1546
+ GCC_except_table1552
+ GCC_except_table1587
+ GCC_except_table1590
+ GCC_except_table1602
+ GCC_except_table1603
+ GCC_except_table1604
+ GCC_except_table1618
+ GCC_except_table1670
+ GCC_except_table1695
+ GCC_except_table1703
+ GCC_except_table1711
+ GCC_except_table1715
+ GCC_except_table1720
+ GCC_except_table1735
+ GCC_except_table1806
+ GCC_except_table1843
+ GCC_except_table1863
+ GCC_except_table1888
+ GCC_except_table1894
+ GCC_except_table1962
+ GCC_except_table1995
+ GCC_except_table2004
+ GCC_except_table2008
+ GCC_except_table2015
+ GCC_except_table2021
+ GCC_except_table2024
+ GCC_except_table2055
+ GCC_except_table2061
+ GCC_except_table2068
+ GCC_except_table2138
+ GCC_except_table2141
+ GCC_except_table2162
+ GCC_except_table2164
+ GCC_except_table2165
+ GCC_except_table2167
+ GCC_except_table2168
+ GCC_except_table2169
+ GCC_except_table2170
+ GCC_except_table2171
+ GCC_except_table2174
+ GCC_except_table2178
+ GCC_except_table2184
+ GCC_except_table2194
+ GCC_except_table2199
+ GCC_except_table2201
+ GCC_except_table2203
+ GCC_except_table2205
+ GCC_except_table2207
+ GCC_except_table2209
+ GCC_except_table2229
+ GCC_except_table2231
+ GCC_except_table2243
+ GCC_except_table2245
+ GCC_except_table2248
+ GCC_except_table2255
+ GCC_except_table2271
+ GCC_except_table2272
+ GCC_except_table2279
+ GCC_except_table2293
+ GCC_except_table2301
+ GCC_except_table2316
+ GCC_except_table2318
+ GCC_except_table2493
+ GCC_except_table2506
+ GCC_except_table2533
+ GCC_except_table2650
+ GCC_except_table2676
+ GCC_except_table2683
+ GCC_except_table2739
+ GCC_except_table2741
+ GCC_except_table2742
+ GCC_except_table2747
+ GCC_except_table2748
+ GCC_except_table2749
+ GCC_except_table2750
+ GCC_except_table2751
+ GCC_except_table2755
+ GCC_except_table2794
+ GCC_except_table2806
+ GCC_except_table2814
+ GCC_except_table2819
+ GCC_except_table2822
+ GCC_except_table2832
+ GCC_except_table292
+ GCC_except_table2934
+ GCC_except_table2956
+ GCC_except_table2988
+ GCC_except_table3016
+ GCC_except_table3156
+ GCC_except_table3186
+ GCC_except_table3207
+ GCC_except_table3208
+ GCC_except_table3225
+ GCC_except_table3234
+ GCC_except_table3237
+ GCC_except_table3239
+ GCC_except_table3296
+ GCC_except_table3323
+ GCC_except_table3401
+ GCC_except_table3405
+ GCC_except_table3406
+ GCC_except_table3430
+ GCC_except_table3436
+ GCC_except_table3442
+ GCC_except_table3457
+ GCC_except_table3465
+ GCC_except_table3472
+ GCC_except_table3477
+ GCC_except_table3486
+ GCC_except_table3488
+ GCC_except_table3498
+ GCC_except_table3501
+ GCC_except_table3510
+ GCC_except_table3513
+ GCC_except_table3515
+ GCC_except_table3540
+ GCC_except_table3603
+ GCC_except_table3609
+ GCC_except_table3613
+ GCC_except_table366
+ GCC_except_table3684
+ GCC_except_table3686
+ GCC_except_table3729
+ GCC_except_table3766
+ GCC_except_table383
+ GCC_except_table3841
+ GCC_except_table3859
+ GCC_except_table3862
+ GCC_except_table3872
+ GCC_except_table421
+ GCC_except_table445
+ GCC_except_table594
+ GCC_except_table597
+ GCC_except_table598
+ GCC_except_table606
+ GCC_except_table610
+ GCC_except_table622
+ GCC_except_table635
+ GCC_except_table854
+ GCC_except_table908
+ GCC_except_table929
+ GCC_except_table937
+ GCC_except_table940
+ GCC_except_table948
+ GCC_except_table951
+ GCC_except_table953
+ GCC_except_table956
+ GCC_except_table971
+ GCC_except_table975
+ GCC_except_table978
+ GCC_except_table982
+ _AVSystemController_RouteDescriptionKey_RouteUID
+ _CFAbsoluteTimeGetCurrent
+ _OBJC_IVAR_$_AXHeardController._controlCenterUIClient
+ _OBJC_IVAR_$_HUAccessoryHearingSyncManager._lastHPWriteTime
+ _OBJC_IVAR_$_HUAccessoryHearingSyncManager._lastHPWriteValue
+ _OBJC_IVAR_$_HUNearbyHearingAidController._lastPeerStateProbeDate
+ _OBJC_IVAR_$_HUNearbyLiveListenControlleriOS._pendingEmptyStateDevices
+ _OBJC_IVAR_$_HUNoiseController._artifactsDetectedIntervals
+ ___47-[HUNoiseController exposureDatumsFromSamples:]_block_invoke
+ ___48-[HUComfortSoundsController allActiveCallsEnded]_block_invoke
+ ___64-[AXHearingAidDeviceController registerForRoutingOptionsUpdates]_block_invoke
+ ___69-[HUComfortSoundsController calculateVolumeForSessionWithCompletion:]_block_invoke
+ ___72-[AXHeardController sendControlCenterMessage:withIdentifier:completion:]_block_invoke
+ ___72-[HUNearbyLiveListenControlleriOS _handleStopObservingFromRemoteDevice:]_block_invoke
+ ___74-[HUNearbyLiveListenControlleriOS _scheduleEmptyStateForOutOfRangeDevice:]_block_invoke
+ ___block_descriptor_32_e41_q24?0"HUNoiseSample"8"HUNoiseSample"16l
+ ___block_descriptor_48_e8_32bs_e34_v24?0"NSDictionary"8"NSError"16ls32l8
+ ___block_descriptor_56_e8_32s40w_e20_v20?0B8"NSError"12lw40l8s32l8
+ ___block_descriptor_57_e8_32s40s48s_e25_v32?0"NSNumber"816^B24ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48r56r64r_e39_v32?0"NSString"8"NSDictionary"16^B24ls32l8s40l8r48l8r56l8r64l8
+ __block_invoke.token
- GCC_except_table1006
- GCC_except_table1042
- GCC_except_table1046
- GCC_except_table1050
- GCC_except_table1060
- GCC_except_table1064
- GCC_except_table1072
- GCC_except_table1080
- GCC_except_table1083
- GCC_except_table1090
- GCC_except_table1093
- GCC_except_table1094
- GCC_except_table1097
- GCC_except_table1106
- GCC_except_table1110
- GCC_except_table1117
- GCC_except_table1119
- GCC_except_table1148
- GCC_except_table1156
- GCC_except_table1158
- GCC_except_table1163
- GCC_except_table1167
- GCC_except_table1174
- GCC_except_table1178
- GCC_except_table1202
- GCC_except_table1203
- GCC_except_table1224
- GCC_except_table1228
- GCC_except_table1289
- GCC_except_table1307
- GCC_except_table1311
- GCC_except_table1471
- GCC_except_table1479
- GCC_except_table1502
- GCC_except_table1539
- GCC_except_table1545
- GCC_except_table1580
- GCC_except_table1583
- GCC_except_table1588
- GCC_except_table1589
- GCC_except_table1597
- GCC_except_table1611
- GCC_except_table1663
- GCC_except_table1688
- GCC_except_table1696
- GCC_except_table1704
- GCC_except_table1708
- GCC_except_table1713
- GCC_except_table1728
- GCC_except_table1830
- GCC_except_table1849
- GCC_except_table1874
- GCC_except_table1880
- GCC_except_table1944
- GCC_except_table1959
- GCC_except_table1985
- GCC_except_table1986
- GCC_except_table1990
- GCC_except_table1997
- GCC_except_table2006
- GCC_except_table2037
- GCC_except_table2043
- GCC_except_table2050
- GCC_except_table2120
- GCC_except_table2123
- GCC_except_table2130
- GCC_except_table2144
- GCC_except_table2145
- GCC_except_table2146
- GCC_except_table2147
- GCC_except_table2149
- GCC_except_table2150
- GCC_except_table2151
- GCC_except_table2152
- GCC_except_table2153
- GCC_except_table2156
- GCC_except_table2158
- GCC_except_table2160
- GCC_except_table2183
- GCC_except_table2185
- GCC_except_table2187
- GCC_except_table2189
- GCC_except_table2191
- GCC_except_table2211
- GCC_except_table2212
- GCC_except_table2213
- GCC_except_table2225
- GCC_except_table2227
- GCC_except_table2235
- GCC_except_table2251
- GCC_except_table2252
- GCC_except_table2259
- GCC_except_table2273
- GCC_except_table2281
- GCC_except_table2296
- GCC_except_table2298
- GCC_except_table2473
- GCC_except_table2486
- GCC_except_table2513
- GCC_except_table2630
- GCC_except_table2656
- GCC_except_table2663
- GCC_except_table2717
- GCC_except_table2719
- GCC_except_table2720
- GCC_except_table2725
- GCC_except_table2726
- GCC_except_table2727
- GCC_except_table2728
- GCC_except_table2729
- GCC_except_table2733
- GCC_except_table2772
- GCC_except_table2777
- GCC_except_table2784
- GCC_except_table2792
- GCC_except_table2797
- GCC_except_table2808
- GCC_except_table2812
- GCC_except_table290
- GCC_except_table2914
- GCC_except_table2936
- GCC_except_table2968
- GCC_except_table2996
- GCC_except_table3133
- GCC_except_table3163
- GCC_except_table3184
- GCC_except_table3185
- GCC_except_table3193
- GCC_except_table3202
- GCC_except_table3211
- GCC_except_table3214
- GCC_except_table3272
- GCC_except_table3299
- GCC_except_table3378
- GCC_except_table3379
- GCC_except_table3398
- GCC_except_table3404
- GCC_except_table3410
- GCC_except_table3413
- GCC_except_table3425
- GCC_except_table3433
- GCC_except_table3440
- GCC_except_table3454
- GCC_except_table3456
- GCC_except_table3466
- GCC_except_table3469
- GCC_except_table3478
- GCC_except_table3481
- GCC_except_table3483
- GCC_except_table3508
- GCC_except_table3571
- GCC_except_table3577
- GCC_except_table3581
- GCC_except_table362
- GCC_except_table3652
- GCC_except_table3654
- GCC_except_table3697
- GCC_except_table3734
- GCC_except_table378
- GCC_except_table3809
- GCC_except_table3827
- GCC_except_table3830
- GCC_except_table3840
- GCC_except_table415
- GCC_except_table439
- GCC_except_table588
- GCC_except_table591
- GCC_except_table592
- GCC_except_table600
- GCC_except_table604
- GCC_except_table616
- GCC_except_table629
- GCC_except_table848
- GCC_except_table902
- GCC_except_table923
- GCC_except_table931
- GCC_except_table934
- GCC_except_table942
- GCC_except_table945
- GCC_except_table947
- GCC_except_table950
- GCC_except_table965
- GCC_except_table969
- GCC_except_table972
- GCC_except_table976
- _CCSIconElementRequestErrorDomain_block_invoke.token
- _ControlCenterServicesLibraryCore.frameworkLibrary
- ___ControlCenterServicesLibraryCore_block_invoke
- ___block_descriptor_40_e8_32s_e20_v24?0Q8"NSError"16ls32l8
- ___block_descriptor_49_e8_32s40s_e25_v32?0"NSNumber"816^B24ls32l8s40l8
- ___block_descriptor_56_e8_32s40s48r_e39_v32?0"NSString"8"NSDictionary"16^B24ls32l8s40l8r48l8
- ___getCCSControlCenterServiceClass_block_invoke
- ___getCCSIconElementRequestClass_block_invoke
- _audit_stringControlCenterServices
- _getCCSControlCenterServiceClass
- _getCCSControlCenterServiceClass.softClass
- _getCCSIconElementRequestClass.softClass
CStrings:
+ "AccessoryHearingSettings: Removing stale AirPods setting %@"
+ "AccessoryHearingSyncManager: Accessory Hearing Protection %{public}d overrides stored %{public}d, last write %{public}d sent %{public}.1fs ago"
+ "AccessoryHearingSyncManager: Ignoring Hearing Protection update from accessory within write window, length %{public}lu"
+ "AccessoryManager: Disconnected peripheral %{public}@, error %{public}@ %{public}ld"
+ "AccessoryManager: Writing %{public}@ to %{public}@, state %{public}ld, canSendWriteWithoutResponse %{public}d, length %{public}lu"
+ "Added artifacts interval (%@ - %@). Total intervals: %lu"
+ "Artifacts are detected without a last classification sample date, skipping in progress artifacts interval"
+ "Artifacts detected state cleared without a previous classification sample date, skipping artifacts interval"
+ "Artifacts detected with invalid sample interval (%@ - %@)"
+ "Batch exposure write of %lu datums failed, retrying individually: %@"
+ "Checking buffer for artifacts"
+ "ComfortSoundsController: Active calls ended but a call is still present; keeping call hold"
+ "ComfortSoundsController: All calls ended, releasing call hold"
+ "Device stopped observing %@, %lu observers remaining"
+ "Discarding %lu noise samples that coincided with detected artifacts"
+ "Dropped %lu exposure samples fully overlapped by their predecessor"
+ "Enabled before reboot (%f, %f). Disabling"
+ "Extended artifacts interval (%@ - %@) to (%@ - %@). Total intervals: %lu"
+ "HAServer: Available devices update changed connection status, isConnected: %d"
+ "HUControlCenterUIClientIdentifier"
+ "HearingAidSettings: reconciling audio handoff with routing options, calls %d -> %d (route %ld), media %d -> %d (route %ld)"
+ "Last classification sample date (%@) is later than the current date"
+ "LiveListenController: Sizing rewind ring for %.1fs at IOBufferDuration %.6fs = %lu buffers"
+ "NearbyHearingAidController: Ignoring peer's Hearing Device Local properties for %@, isLocal device: %d"
+ "NearbyHearingAidController: No known peer holding the hearing devices, sending CheckIn, %@ peer(s) nearby, current state: %@"
+ "NearbyHearingAidController: Removed peer's Hearing Device Local properties for %@, isLocal device: %d"
+ "RemoteDevice: setValue for property ConnectionStatus: %@ for %@"
+ "SC IDS Service already has nearby device %@ with IDS device %@"
+ "SC IDS Service created nearby device %@ with IDS device %@"
+ "SC IDS Service devices: %@"
+ "Sample date is nil. Using current date"
+ "Sent control center message %lu: %@"
+ "Skipping artifacts interval (%@ - %@) already covered by (%@ - %@)"
+ "Skipping exposure sample with non-positive duration: %@ - %@"
+ "Skipping notification because noise buffer had samples removed due to artifacts"
+ "Starting up (%f, %f) boot session %{public}@, enabled in %{public}@"
+ "Updating volume, media playing %d, mixes %d"
+ "_HearingUtilitiesMigration__AirPodsAccessibilitySettings_27_v2"
+ "com.apple.Preferences"
+ "com.apple.accessibility.Carousel"
+ "com.apple.accessibility.SpringBoard"
+ "kAXSHeadsetCaseTonesVolumePreference"
+ "lastEnablementBootSessionUUID"
+ "q24@?0@\"HUNoiseSample\"8@\"HUNoiseSample\"16"
+ "visible"
- "Added hearing to control center: %@ success: %d %@"
- "Aids hearing aids module control center gallery: %@ success: %d"
- "CCSControlCenterService"
- "CCSIconElementRequest"
- "Hearing control status: %@"
- "Invalid classification date: %@"
- "NearbyHearingAidController: Don't request properties, iCloudPaired"
- "NearbyHearingAidController: Ignoring peer's Hearing Device BT paired and Connection properties for %@, isLocal device: %d"
- "NearbyHearingAidController: Removed peer's Hearing Device BT paired and Connection properties for %@, isLocal device: %d"
- "New device stopped observing %@"
- "Recently rebooted (%f, %f). Disabling"
- "Starting up (%f, %f)"
- "Updating volume %d, %d, %lf"
- "_HearingUtilitiesMigration__AirPodsAccessibilitySettings_27"
- "com.apple.CoreRoutine.preferences"
- "com.apple.private.kernel.jetsam"
- "softlink:r:path:/System/Library/PrivateFrameworks/ControlCenterServices.framework/ControlCenterServices"
- "v24@?0Q8@\"NSError\"16"
```
