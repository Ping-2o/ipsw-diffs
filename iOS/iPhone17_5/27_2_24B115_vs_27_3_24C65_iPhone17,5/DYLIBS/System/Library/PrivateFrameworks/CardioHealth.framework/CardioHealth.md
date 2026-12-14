## CardioHealth

> `/System/Library/PrivateFrameworks/CardioHealth.framework/CardioHealth`

```diff

-3186.0.22.0.0
-  __TEXT.__text: 0xd3d0
-  __TEXT.__const: 0x564
-  __TEXT.__gcc_except_tab: 0x39c
+3188.0.11.0.2
+  __TEXT.__text: 0xd944
+  __TEXT.__const: 0x584
+  __TEXT.__gcc_except_tab: 0x3a4
   __TEXT.__cstring: 0xed
-  __TEXT.__oslogstring: 0x265a
+  __TEXT.__oslogstring: 0x2783
   __TEXT.__unwind_info: 0x2a0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   - /usr/lib/libz.1.dylib
   Functions: 105
   Symbols:   88
-  CStrings:  96
+  CStrings:  98
 
Functions:
~ sub_25befed64 -> sub_2612e6d64 : 5996 -> 6432
~ __ZN17CHVO2MaxEstimator16feedWorkoutEventERKN12CardioHealth12WorkoutEventE : 6224 -> 6308
~ __ZN17CHVO2MaxEstimator18retrocomputeVO2MaxEdRKNSt3__16vectorI11VO2MaxInputNS0_9allocatorIS2_EEEERKNS1_I13VO2MaxSummaryNS3_IS8_EEEERKN12CardioHealth13CHBodyMetricsEddNSD_13CHWorkoutTypeENSD_23CHWorkoutSessionDetails4TypeER31VO2MaxRetrocomputeSessionResult : 1332 -> 1388
~ sub_25bf04c04 -> sub_2612ece44 : 8940 -> 9596
~ sub_25bf06ef0 -> sub_2612ef3c0 : 1868 -> 2032
CStrings:
+ "VO2Max Step Test confident HR at or below resting: droppedPairs=%{public}d, confidentPairs=%{public}d, restingHR=%{private}.0f, hrMax=%{private}.0f"
+ "VO2Max insufficient trusted clusters: trustedClusters=%{public}zu, required=%{public}zu, minPointsPerCluster=%{public}.0f, totalClusters=%{public}zu"
```
