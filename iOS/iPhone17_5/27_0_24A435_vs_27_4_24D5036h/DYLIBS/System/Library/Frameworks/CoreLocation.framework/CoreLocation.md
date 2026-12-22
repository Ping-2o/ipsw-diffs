## CoreLocation

> `/System/Library/Frameworks/CoreLocation.framework/CoreLocation`

```diff

-3185.0.6.0.3
-  __TEXT.__text: 0x207058
-  __TEXT.__objc_methlist: 0x9bd4
-  __TEXT.__const: 0x4dd0
-  __TEXT.__gcc_except_tab: 0xf25c
-  __TEXT.__oslogstring: 0x3abea
-  __TEXT.__cstring: 0x2514e
+3190.0.4.0.0
+  __TEXT.__text: 0x20a13c
+  __TEXT.__objc_methlist: 0x9d1c
+  __TEXT.__const: 0x4e50
+  __TEXT.__gcc_except_tab: 0xf204
+  __TEXT.__oslogstring: 0x3b3b1
+  __TEXT.__cstring: 0x2531c
   __TEXT.__ustring: 0x70a
-  __TEXT.__unwind_info: 0x56c0
+  __TEXT.__unwind_info: 0x5740
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x21b0
+  __DATA_CONST.__const: 0x2250
   __DATA_CONST.__objc_classlist: 0x4a0
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0xd0
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x10
-  __DATA_CONST.__objc_selrefs: 0x52d0
+  __DATA_CONST.__objc_selrefs: 0x5378
   __DATA_CONST.__objc_protorefs: 0x88
   __DATA_CONST.__objc_superrefs: 0x428
   __DATA_CONST.__objc_arraydata: 0xa0
   __DATA_CONST.__got: 0x690
-  __AUTH_CONST.__const: 0x3d30
-  __AUTH_CONST.__cfstring: 0xba40
-  __AUTH_CONST.__objc_const: 0x10468
+  __AUTH_CONST.__const: 0x3d38
+  __AUTH_CONST.__cfstring: 0xbb20
+  __AUTH_CONST.__objc_const: 0x10530
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__objc_arrayobj: 0x78
   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__objc_dictobj: 0x78
   __AUTH_CONST.__objc_intobj: 0x60
   __AUTH_CONST.__auth_got: 0xdb8
-  __AUTH.__objc_data: 0x2850
-  __DATA.__objc_ivar: 0xb24
-  __DATA.__data: 0x1eb0
+  __AUTH.__objc_data: 0x2760
+  __DATA.__objc_ivar: 0xb34
+  __DATA.__data: 0x1eac
   __DATA.__bss: 0xa90
   __DATA.__common: 0x58
   __DATA_DIRTY.__objc_ivar: 0x68
-  __DATA_DIRTY.__objc_data: 0x5f0
+  __DATA_DIRTY.__objc_data: 0x6e0
   __DATA_DIRTY.__data: 0x88
-  __DATA_DIRTY.__bss: 0xd30
+  __DATA_DIRTY.__bss: 0xd40
   __DATA_DIRTY.__common: 0x20
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth
   - /System/Library/Frameworks/CoreData.framework/CoreData

   - /usr/lib/libsqlite3.dylib
   - /usr/lib/libxml2.2.dylib
   - /usr/lib/libz.1.dylib
-  UUID: 43F3DE6F-3ABE-36FA-8459-E6EA19226D69
-  Functions: 5216
-  Symbols:   1084
-  CStrings:  5556
+  UUID: 6E600775-F114-31B9-8F64-DBA983F4D9BD
+  Functions: 5247
+  Symbols:   1085
+  CStrings:  5597
 
Symbols:
+ _CLCopyAuthorization
CStrings:
+ "#Spi, CLCopyAuthorization failed"
+ "#Spi, _CLInternalClearLocationAuthorizationLoctool failed"
+ "#durian dropping didTransitionDeviceToState2 with missing or invalid faults"
+ "#durian dropping didTransitionDeviceToState2 with no state2 reasons"
+ "-[CLLocationInternalClient clearLocationAuthorizationForLoctoolWithBundleId:orBundlePath:]_block_invoke"
+ "-[CLLocationInternalClient copyAuthorizationFromBundleID:toBundleID:]_block_invoke"
+ "20:44:23"
+ "AllowedAlways"
+ "AllowedAlwaysProvisionally"
+ "AllowedWhenInUse"
+ "AuthContext InUse:%d  RegResult Transient:%s Effective:%s  EffectiveMask:%d  ProvisionalMask:%d  DiagnosticMask:%d"
+ "CL: CLCopyAuthorization"
+ "CLDurianState2Faults"
+ "CLMM,%{public}.1lf,TEPA,XPC dispatch,roadID,%{private}llu,clRoadID,%{sensitive}llu,projection,%{public}.3lf,snapCourse,%{public}.1lf"
+ "CLRS,CLTSP,intervalCountMismatch,decoded,%{public}lu,recorded,%{public}lu"
+ "CLRS,CLTSP,malformedPackedAltitudeBlob,bytes,%{public}lu,stride,%{public}lu"
+ "CLRS,CLTSP,malformedPackedLocationBlob,bytes,%{public}lu,stride,%{public}lu"
+ "CLRS,CLTSP,malformedPackedOdometryBlob,bytes,%{public}lu,stride,%{public}lu"
+ "CLRS,CLTSP,packedAltitudeBlobAllocationFailed,samples,%{public}lu"
+ "CLRS,CLTSP,packedLocationBlobAllocationFailed,samples,%{public}lu"
+ "CLRS,CLTSP,packedOdometryBlobAllocationFailed,samples,%{public}lu"
+ "CLRS,CLTSP,unsupportedBatchInputSchemaVersion,decoded,%{public}lu,oldestSupported,%{public}lu,current,%{public}lu"
+ "CLRS,addWorkoutEvent,acceptanceDate precedes eventDate,dropping acceptance,eventDate,%{public}.1lf,acceptanceDate,%{public}.1lf"
+ "CLTSP,%{public}.1lf,A* Search road already added,%{sensitive}llu"
+ "CLTSP,%{public}.1lf,aStarConstruct,added first road,%{sensitive}llu,processingTime,%{private}.2lf"
+ "CLTSP,%{public}.1lf,aStarConstruct,search road already added,%{sensitive}llu"
+ "CLTSP,%{public}.1lf,added first road,%{sensitive}llu"
+ "CLTSP,%{public}.1lf,added last road,%{sensitive}llu"
+ "CLTSP,%{public}.3lf,aStarConstruct,found neighbors for %{sensitive}llu,size,%{public}lu,g,%{public}.2lf,h,%{public}.2lf,cost,%{public}.2lf,iterationCount,%{public}d,stopLL,%{sensitive}.7lf,%{sensitive}.7lf,stopJunction,%{private}d,stopAlt,%{private}.2lf,processingTime,%{private}.2lf,openSet,%{public}d,closedSet,%{public}d,iterationThreshold,%{public}d"
+ "CLTSP,%{public}.3lf,constructing between,start,%{sensitive}llu,stop,%{sensitive}llu"
+ "CLTSP,%{public}.3lf,found neighbors for %{sensitive}llu,size,%{public}lu,g,%{public}.2lf,h,%{public}.2lf,cost,%{public}.2lf,iterationCount,%{public}d"
+ "CLTSP,%{sensitive}llu,KPIComputer,findClosestPointOnRoad returned false,isRouteWithSkippedPart,%{public}d"
+ "CLTSP,MI,integrateWithMapData,sparse input empty,GPS deviation check disabled,id,%{public}s"
+ "CLTSP,Warning,cannot interpolate along route,gps_deviation_check_failed,1,median_deviation_m,%{public}.1lf,good_gps_count,%{public}zu,routeLength_m,%{public}.1lf,li_distance_m,%{public}.1lf"
+ "CLTSP,Warning,cannot interpolate along route,invalid_route_check_failed,1,invalid_duration,%{public}d,invalid_route_length,%{public}d,invalid_li_distance,%{public}d,duration_s,%{public}.3lf,routeLength_m,%{public}.1lf,li_distance_m,%{public}.1lf"
+ "CLTSP,Warning,cannot interpolate along route,speed_check_failed,%{public}d,distance_check_failed,%{public}d,route_speed_mps,%{public}.1lf,max_start_destination_speed_mps,%{public}.1lf,routeLength_m,%{public}.1lf,li_distance_m,%{public}.1lf,short_route_check_failed,%{public}d"
+ "CLTSP,getCLTripSegmentRoadDataArrayAsCLMapRoadVector,findRoadsNear call failed,roadID,%{sensitive}llu"
+ "CLTSP,getCLTripSegmentRoadDataArrayAsCLMapRoadVector,road data query failed,roadID,%{sensitive}llu"
+ "Dec  4 2026"
+ "DurianManagement/DidTransitionDeviceToState2"
+ "FailedBlocklisted"
+ "FailedUnavailable"
+ "FailedUnverified"
+ "FailedUserDenied"
+ "Missing"
+ "RegistrationResultString"
+ "RequiresAgent"
+ "TransientAwareRegistrationResultString"
+ "UNKNOWN"
+ "altitudeSamplesPacked"
+ "bool CLTripSegmentMapIntegratorSparse::interpolateLocationsAlongSegmentPedestrian(CLAStarRouteConstructor &, std::vector<CLGeoMapSnapDataPtr> &, const CLGeoMapSnapDataPtr, const CLGeoMapSnapDataPtr, const CLGeoMapLocationArray &, bool &) const"
+ "ci15msTime"
+ "intervalCount"
+ "locationSamplesPacked"
+ "odometrySamplesPacked"
+ "v16@?0@?<v@?B>8"
+ "{\"msg%{public}.0s\":\"#durian dropping didTransitionDeviceToState2 with missing or invalid faults\", \"beaconUUID\":%{private, location:escape_only}@, \"faults\":%{private, location:escape_only}@}"
+ "{\"msg%{public}.0s\":\"#durian dropping didTransitionDeviceToState2 with no state2 reasons\", \"beaconUUID\":%{private, location:escape_only}@, \"faults\":%{public}d}"
+ "{\"msg%{public}.0s\":\"CLCopyAuthorization\", \"event\":%{public, location:escape_only}s}"
+ "\x81"
+ "\xb1"
- "21:18:53"
- "Aug 20 2026"
- "AuthContext InUse:%d  RegResult:%d(%d) EffectiveMask:%d  ProvisionalMask:%d  DiagnosticMask:%d"
- "CLMM,%{public}.1lf,TEPA,XPC dispatch,roadID,%{private}llu,clRoadID,%{private}llu,projection,%{public}.3lf,snapCourse,%{public}.1lf"
- "CLRS,CLTSP,unsupportedBatchInputSchemaVersion,decoded,%{public}lu,expected,%{public}lu"
- "CLTSP,%{private}llu,KPIComputer,findClosestPointOnRoad returned false,isRouteWithSkippedPart,%{public}d"
- "CLTSP,%{public}.1lf,A* Search road already added,%{private}lld"
- "CLTSP,%{public}.1lf,aStarConstruct,added first road,%{private}lld,processingTime,%{private}.2lf"
- "CLTSP,%{public}.1lf,aStarConstruct,search road already added,%{private}lld"
- "CLTSP,%{public}.1lf,added first road,%lld"
- "CLTSP,%{public}.1lf,added last road,%lld"
- "CLTSP,%{public}.3lf,aStarConstruct,found neighbors for %{private}lld,size,%{public}lu,g,%{public}.2lf,h,%{public}.2lf,cost,%{public}.2lf,iterationCount,%{public}d,stopLL,%{sensitive}.7lf,%{sensitive}.7lf,stopJunction,%{private}d,stopAlt,%{private}.2lf,processingTime,%{private}.2lf,openSet,%{public}d,closedSet,%{public}d,iterationThreshold,%{public}d"
- "CLTSP,%{public}.3lf,constructing between,start,%{public}lld,stop,%{public}lld"
- "CLTSP,%{public}.3lf,found neighbors for %{private}lld,size,%{public}lu,g,%{public}.2lf,h,%{public}.2lf,cost,%{public}.2lf,iterationCount,%{public}d"
- "CLTSP,CLMM,MaphelperService,findTunnelEndPoint ENTRY,roadID,%llu,clRoadID,%llu,projection,%.3lf,snapCourse,%.1lf,allowNetwork,%d,preferCachedTiles,%d"
- "CLTSP,Warning,cannot interpolate along route,speed_check_failed,%d,distance_check_failed,%d,route_speed_mps,%{public}.1lf,max_start_destination_speed_mps,%{public}.1lf,routeLength_m,%.1lf,li_distance_m,%.1lf"
- "CLTSP,getCLTripSegmentRoadDataArrayAsCLMapRoadVector,findRoadsNear call failed,roadID,%{public}lld"
- "CLTSP,getCLTripSegmentRoadDataArrayAsCLMapRoadVector,road data query failed,roadID,%{public}lld"
- "bool CLTripSegmentMapIntegratorSparse::interpolateLocationsAlongSegmentPedestrian(CLAStarRouteConstructor &, std::vector<CLGeoMapSnapDataPtr> &, const CLGeoMapSnapDataPtr, const CLGeoMapSnapDataPtr, const CLGeoMapLocationArray &) const"
- "\xa1"
```
