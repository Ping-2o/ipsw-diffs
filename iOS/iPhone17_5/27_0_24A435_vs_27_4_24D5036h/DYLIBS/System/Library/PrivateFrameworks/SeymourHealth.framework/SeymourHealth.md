## SeymourHealth

> `/System/Library/PrivateFrameworks/SeymourHealth.framework/SeymourHealth`

```diff

-2027.0.146.1.4
-  __TEXT.__text: 0x11b00
-  __TEXT.__const: 0x688
-  __TEXT.__oslogstring: 0x3bf
-  __TEXT.__constg_swiftt: 0x204
-  __TEXT.__swift5_typeref: 0x301
+2027.3.3.0.0
+  __TEXT.__text: 0x1660c
+  __TEXT.__const: 0x79c
+  __TEXT.__constg_swiftt: 0x248
+  __TEXT.__swift5_typeref: 0x3ae
   __TEXT.__swift5_builtin: 0x14
-  __TEXT.__swift5_reflstr: 0x13c
+  __TEXT.__swift5_reflstr: 0x170
   __TEXT.__swift5_assocty: 0x18
-  __TEXT.__swift5_proto: 0x28
-  __TEXT.__swift5_types: 0x1c
-  __TEXT.__swift5_fieldmd: 0x138
-  __TEXT.__swift5_protos: 0xc
-  __TEXT.__cstring: 0x2d1
-  __TEXT.__swift_as_entry: 0x2c
-  __TEXT.__swift_as_ret: 0x44
-  __TEXT.__swift_as_cont: 0xd8
-  __TEXT.__swift5_capture: 0x80
-  __TEXT.__unwind_info: 0x440
-  __TEXT.__eh_frame: 0xd78
+  __TEXT.__swift5_proto: 0x2c
+  __TEXT.__swift5_types: 0x20
+  __TEXT.__oslogstring: 0x4c3
+  __TEXT.__swift5_fieldmd: 0x170
+  __TEXT.__swift5_protos: 0x10
+  __TEXT.__cstring: 0x33c
+  __TEXT.__swift_as_entry: 0x34
+  __TEXT.__swift_as_ret: 0x50
+  __TEXT.__swift_as_cont: 0xf8
+  __TEXT.__swift5_capture: 0xa0
+  __TEXT.__unwind_info: 0x4e0
+  __TEXT.__eh_frame: 0x1044
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_selrefs: 0x108
   __DATA_CONST.__got: 0x0
-  __AUTH_CONST.__const: 0x368
-  __AUTH_CONST.__objc_const: 0x2e8
-  __AUTH_CONST.__auth_got: 0x870
-  __AUTH.__data: 0x250
-  __DATA.__data: 0x270
+  __AUTH_CONST.__const: 0x420
+  __AUTH_CONST.__objc_const: 0x308
+  __AUTH_CONST.__auth_got: 0x990
+  __AUTH.__data: 0x260
+  __DATA.__data: 0x2d0
   __DATA.__bss: 0x380
   - /System/Library/Frameworks/CoreMotion.framework/CoreMotion
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 38DD8093-E214-3943-9AD2-BD3CBFDB84C5
-  Functions: 234
-  Symbols:   272
-  CStrings:  29
+  UUID: 36518BAD-3D36-32C3-B380-4C83A3BC6701
+  Functions: 264
+  Symbols:   286
+  CStrings:  34
 
Symbols:
+ ___swift_allocate_boxed_opaque_existential_5Tm
+ ___swift_memcpy72_8
+ ___swift_project_boxed_opaque_existential_5
+ ___swift_project_boxed_opaque_existential_5Tm
+ _objc_retain_x28
+ _swift_retain_x19
+ _swift_retain_x24
+ _symbolic $s13SeymourHealth0B33KitStrengthWorkoutServiceProtocolP
+ _symbolic Say_____G 11SeymourCore23RecordedStrengthWorkoutV
+ _symbolic _____ 13SeymourHealth0B25KitStrengthWorkoutServiceV
+ _symbolic _____Sg 10Foundation4UUIDV
+ _symbolic _____Sg 11SeymourCore23RecordedStrengthWorkoutV
+ _symbolic _____Sg 11SeymourCore24RecordedStrengthExerciseV
+ _symbolic _____Sg 9HealthKit19HKMetadataValueTypeO
+ _symbolic __________________________p 13SeymourClient21ActivityRingsQueryingP AA29HealthCharacteristicsProtocolP AA0F17StoreCloudSyncingP AA0fI8UpdatingP AA15WorkoutBuildingP
+ _symbolic ______p 13SeymourHealth0B33KitStrengthWorkoutServiceProtocolP
+ _symbolic _____y_____G 15MessageDispatch17XPCDispatchClientC 07SeymourD10Foundation011PersistenceA4CodeO
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 11SeymourCore19RecordedStrengthSetV
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 11SeymourCore23RecordedStrengthWorkoutV
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 11SeymourCore24RecordedStrengthExerciseV
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 9HealthKit25HKWorkoutStrengthExerciseV
+ _symbolic _____y______G 15MessageDispatch17XPCDispatchClientC11ServiceTypeO 07SeymourD10Foundation011PersistenceA4CodeO
+ _type_layout_string 13SeymourHealth0B25KitStrengthWorkoutServiceV
- ___swift_allocate_boxed_opaque_existential_4Tm
- ___swift_destroy_boxed_opaque_existential_4Tm
- ___swift_memcpy64_8
- ___swift_project_boxed_opaque_existential_4Tm
- _swift_retain_x25
- _swift_retain_x26
- _symbolic _____________________p 13SeymourClient21ActivityRingsQueryingP AA29HealthCharacteristicsProtocolP AA0F13StoreUpdatingP AA15WorkoutBuildingP
- _symbolic _____y_____G 15MessageDispatch17XPCDispatchClientC 28SeymourXPCServicesFoundation011PersistenceA4CodeO
- _symbolic _____y______G 15MessageDispatch17XPCDispatchClientC11ServiceTypeO 28SeymourXPCServicesFoundation011PersistenceA4CodeO
CStrings:
+ "HealthServiceListener.queryRecordedStrengthWorkouts"
+ "[RecordedWorkout] HealthKit returned %ld workout(s), reconciled %ld"
+ "[RecordedWorkout] dropped HKWorkout with no valid strength workout id"
+ "[RecordedWorkout] dropped exercise with no valid assignment id"
+ "[RecordedWorkout] workout set has no id"
+ "queryWorkoutsUsingThreshold(_:excluding:excludesFitnessPlusSessions:limit:)"
- "queryWorkoutsUsingThreshold(_:excluding:)"
```
