## MapKit

> `/System/Library/Frameworks/MapKit.framework/MapKit`

```diff

-2552.30.6.12.12
-  __TEXT.__text: 0x28fee8
-  __TEXT.__objc_methlist: 0x26b94
-  __TEXT.__const: 0x6910
+2552.33.11.13.2
+  __TEXT.__text: 0x292ed4
+  __TEXT.__objc_methlist: 0x26d84
+  __TEXT.__const: 0x6970
   __TEXT.__dlopen_cstrs: 0xbc
-  __TEXT.__cstring: 0x17b16
-  __TEXT.__swift5_typeref: 0x15f4
+  __TEXT.__cstring: 0x17c43
+  __TEXT.__swift5_typeref: 0x15fc
   __TEXT.__swift5_reflstr: 0x1460
   __TEXT.__swift5_assocty: 0x1e8
   __TEXT.__swift5_fieldmd: 0x2124

   __TEXT.__swift5_protos: 0x70
   __TEXT.__swift5_proto: 0x208
   __TEXT.__swift5_types: 0x2d0
-  __TEXT.__oslogstring: 0x7ddf
+  __TEXT.__oslogstring: 0x7fad
   __TEXT.__swift5_capture: 0x3a4
   __TEXT.__swift_as_entry: 0x13c
   __TEXT.__swift_as_ret: 0x134
   __TEXT.__swift_as_cont: 0x1cc
-  __TEXT.__gcc_except_tab: 0x61c0
+  __TEXT.__gcc_except_tab: 0x62f4
   __TEXT.__ustring: 0x19c
-  __TEXT.__unwind_info: 0xa7e8
-  __TEXT.__eh_frame: 0x241c
+  __TEXT.__unwind_info: 0xa890
+  __TEXT.__eh_frame: 0x2424
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x7c88
-  __DATA_CONST.__objc_classlist: 0x11f0
+  __DATA_CONST.__const: 0x7d40
+  __DATA_CONST.__objc_classlist: 0x1200
   __DATA_CONST.__objc_catlist: 0x1f8
   __DATA_CONST.__objc_protolist: 0x660
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x14b20
+  __DATA_CONST.__objc_selrefs: 0x14c48
   __DATA_CONST.__objc_protorefs: 0xe8
-  __DATA_CONST.__objc_superrefs: 0xda0
+  __DATA_CONST.__objc_superrefs: 0xdb0
   __DATA_CONST.__objc_arraydata: 0x6b0
   __DATA_CONST.__got: 0x2498
-  __AUTH_CONST.__const: 0x6878
-  __AUTH_CONST.__cfstring: 0x1bb80
-  __AUTH_CONST.__objc_const: 0x45e08
+  __AUTH_CONST.__const: 0x68d8
+  __AUTH_CONST.__cfstring: 0x1bd60
+  __AUTH_CONST.__objc_const: 0x46118
   __AUTH_CONST.__weak_auth_got: 0x18
   __AUTH_CONST.__objc_doubleobj: 0x220
   __AUTH_CONST.__objc_intobj: 0xf18
   __AUTH_CONST.__objc_dictobj: 0x1b8
   __AUTH_CONST.__objc_arrayobj: 0x480
   __AUTH_CONST.__objc_floatobj: 0x70
-  __AUTH_CONST.__auth_got: 0x2088
-  __AUTH.__objc_data: 0x8810
+  __AUTH_CONST.__auth_got: 0x20c0
+  __AUTH.__objc_data: 0x8860
   __AUTH.__data: 0x2d48
-  __DATA.__objc_ivar: 0x3230
-  __DATA.__data: 0x5600
-  __DATA.__bss: 0x4718
+  __DATA.__objc_ivar: 0x3254
+  __DATA.__data: 0x5608
+  __DATA.__bss: 0x4730
   __DATA.__common: 0x70
-  __DATA_DIRTY.__objc_data: 0x25f8
+  __DATA_DIRTY.__objc_data: 0x2648
   __DATA_DIRTY.__data: 0x18
   __DATA_DIRTY.__bss: 0xd8
   - /System/Library/Frameworks/Accounts.framework/Accounts

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: C1A2DCC0-66D9-3DF8-B497-54DEE60A2872
-  Functions: 15059
-  Symbols:   25311
-  CStrings:  4603
+  UUID: B67EE0DB-8AB2-3C83-A16F-D563AE37009F
+  Functions: 15105
+  Symbols:   25403
+  CStrings:  4625
 
Symbols:
+ +[MKCompassButton compassButtonWithMapView:backgroundDisabled:]
+ +[MKMapItem(PunchInHintsSPI) _punchInHintsURLWithAppID:query:originalQuery:displayQuery:results:tappedResult:]
+ +[MKMapItem(WalletSPI) _recommendedBackgroundColorForBrandArtwork:fallbackPlateColor:]
+ +[UIColor(MKExtras) _maps_recommendedBackgroundColorForBrandImage:fallbackPlateColor:]
+ +[_MXExtensionManager(Ridesharing) _maps_migrateRideBookingExtensionsFromLegacyStorageIfNeeded]
+ -[MKAnnotationManager hasPendingVisibleAnnotationsUpdate]
+ -[MKAppImageManager _invokePendingCompletionHandlersForURLString:withImage:wasCached:completed:error:]
+ -[MKAppImageManager _removePendingCompletionHandlersForURLString:]
+ -[MKAppImageManager _startDownloadForURL:]
+ -[MKCompassButton initWithFrame:mapView:backgroundDisabled:]
+ -[MKCompassView initWithFrame:backgroundDisabled:]
+ -[MKMapGestureController isDirectTouchGestureActive]
+ -[MKMapSnapshotOptions _setShowsRouteAnnotations:]
+ -[MKMapSnapshotOptions _showsRouteAnnotations]
+ -[MKPinchGestureRecognizer reset]
+ -[MKPinchGestureRecognizer timeSinceFirstLift]
+ -[MKPinchGestureRecognizer touchesBegan:withEvent:]
+ -[MKPinchGestureRecognizer touchesCancelled:withEvent:]
+ -[MKPinchGestureRecognizer touchesEnded:withEvent:]
+ -[MKPitchButton _updateEnabledState]
+ -[MKPitchButton _updateGlyph]
+ -[MKRotationGestureRecognizer reset]
+ -[MKRotationGestureRecognizer timeSinceFirstLift]
+ -[MKRotationGestureRecognizer touchesBegan:withEvent:]
+ -[MKRotationGestureRecognizer touchesCancelled:withEvent:]
+ -[MKRotationGestureRecognizer touchesEnded:withEvent:]
+ -[MKRouteContextBuilder _populateEtaDescriptionForRouteInfo:]
+ -[MKRouteContextBuilder buildRouteContextForRoutes:selectedRouteIndex:populateEtaDescriptions:]
+ -[_MKLocalizedHoursBuilder _findNextOperatingWeekday:timeZone:]
+ -[_MKLocalizedHoursBuilder stringForClosedTillDate:timeZone:]
+ -[_MKMapItemCustomFeature isSelected]
+ -[_MKSearchHomeTicket searchEnrichmentAnonymousSessionId]
+ -[_MKSearchHomeTicket setSearchEnrichmentAnonymousSessionId:]
+ -[_MKStaticMapView _cancelSnapshotters]
+ -[_MKStaticMapView _displayGrid]
+ -[_MKStaticMapView _performAnnotationStateUpdates]
+ -[_MKStaticMapView _prepareAnnotationViewsForProjection]
+ -[_MKStaticMapView _updateSnapshotOptionsWithCustomFeatures]
+ -[_MKTicket searchEnrichmentAnonymousSessionId]
+ -[_MKTicket setSearchEnrichmentAnonymousSessionId:]
+ GCC_except_table10002
+ GCC_except_table10015
+ GCC_except_table10038
+ GCC_except_table10044
+ GCC_except_table10454
+ GCC_except_table10519
+ GCC_except_table10522
+ GCC_except_table10585
+ GCC_except_table10587
+ GCC_except_table10606
+ GCC_except_table10777
+ GCC_except_table10778
+ GCC_except_table10833
+ GCC_except_table10857
+ GCC_except_table10872
+ GCC_except_table10898
+ GCC_except_table10959
+ GCC_except_table10961
+ GCC_except_table10964
+ GCC_except_table10974
+ GCC_except_table10982
+ GCC_except_table10985
+ GCC_except_table10988
+ GCC_except_table10992
+ GCC_except_table10993
+ GCC_except_table10994
+ GCC_except_table10995
+ GCC_except_table10996
+ GCC_except_table10997
+ GCC_except_table10998
+ GCC_except_table11000
+ GCC_except_table11003
+ GCC_except_table11023
+ GCC_except_table11024
+ GCC_except_table11066
+ GCC_except_table11182
+ GCC_except_table1119
+ GCC_except_table11260
+ GCC_except_table11265
+ GCC_except_table11268
+ GCC_except_table11269
+ GCC_except_table11273
+ GCC_except_table11279
+ GCC_except_table11281
+ GCC_except_table11283
+ GCC_except_table11285
+ GCC_except_table11289
+ GCC_except_table11315
+ GCC_except_table11317
+ GCC_except_table11341
+ GCC_except_table11410
+ GCC_except_table11411
+ GCC_except_table11412
+ GCC_except_table11415
+ GCC_except_table11416
+ GCC_except_table11417
+ GCC_except_table11418
+ GCC_except_table11419
+ GCC_except_table11420
+ GCC_except_table11422
+ GCC_except_table11423
+ GCC_except_table11426
+ GCC_except_table1143
+ GCC_except_table11430
+ GCC_except_table11431
+ GCC_except_table11433
+ GCC_except_table11434
+ GCC_except_table11435
+ GCC_except_table11439
+ GCC_except_table11534
+ GCC_except_table11535
+ GCC_except_table11542
+ GCC_except_table11643
+ GCC_except_table11673
+ GCC_except_table11675
+ GCC_except_table11710
+ GCC_except_table11714
+ GCC_except_table11999
+ GCC_except_table12038
+ GCC_except_table12093
+ GCC_except_table12094
+ GCC_except_table12104
+ GCC_except_table12106
+ GCC_except_table12109
+ GCC_except_table12110
+ GCC_except_table12111
+ GCC_except_table12114
+ GCC_except_table12115
+ GCC_except_table12117
+ GCC_except_table12118
+ GCC_except_table12119
+ GCC_except_table12120
+ GCC_except_table12123
+ GCC_except_table12124
+ GCC_except_table12125
+ GCC_except_table12152
+ GCC_except_table12181
+ GCC_except_table12186
+ GCC_except_table12192
+ GCC_except_table12195
+ GCC_except_table12197
+ GCC_except_table12198
+ GCC_except_table12199
+ GCC_except_table12231
+ GCC_except_table12500
+ GCC_except_table12501
+ GCC_except_table12502
+ GCC_except_table12503
+ GCC_except_table12637
+ GCC_except_table12638
+ GCC_except_table12747
+ GCC_except_table12767
+ GCC_except_table12769
+ GCC_except_table12791
+ GCC_except_table12795
+ GCC_except_table12796
+ GCC_except_table12802
+ GCC_except_table12803
+ GCC_except_table12805
+ GCC_except_table12834
+ GCC_except_table12839
+ GCC_except_table12850
+ GCC_except_table12853
+ GCC_except_table12858
+ GCC_except_table1333
+ GCC_except_table1366
+ GCC_except_table1406
+ GCC_except_table1663
+ GCC_except_table167
+ GCC_except_table1727
+ GCC_except_table1753
+ GCC_except_table1758
+ GCC_except_table1763
+ GCC_except_table1768
+ GCC_except_table1773
+ GCC_except_table1785
+ GCC_except_table1790
+ GCC_except_table1793
+ GCC_except_table1795
+ GCC_except_table1798
+ GCC_except_table182
+ GCC_except_table1830
+ GCC_except_table1835
+ GCC_except_table1841
+ GCC_except_table1933
+ GCC_except_table194
+ GCC_except_table1977
+ GCC_except_table1980
+ GCC_except_table1983
+ GCC_except_table199
+ GCC_except_table2008
+ GCC_except_table2012
+ GCC_except_table2104
+ GCC_except_table2286
+ GCC_except_table2369
+ GCC_except_table2370
+ GCC_except_table2371
+ GCC_except_table2373
+ GCC_except_table2374
+ GCC_except_table2380
+ GCC_except_table2398
+ GCC_except_table252
+ GCC_except_table253
+ GCC_except_table2661
+ GCC_except_table268
+ GCC_except_table270
+ GCC_except_table272
+ GCC_except_table276
+ GCC_except_table3077
+ GCC_except_table3088
+ GCC_except_table3090
+ GCC_except_table3092
+ GCC_except_table3094
+ GCC_except_table3142
+ GCC_except_table3144
+ GCC_except_table3262
+ GCC_except_table3267
+ GCC_except_table3271
+ GCC_except_table3272
+ GCC_except_table3277
+ GCC_except_table3282
+ GCC_except_table332
+ GCC_except_table3391
+ GCC_except_table3411
+ GCC_except_table3417
+ GCC_except_table3423
+ GCC_except_table3428
+ GCC_except_table3487
+ GCC_except_table360
+ GCC_except_table366
+ GCC_except_table3742
+ GCC_except_table3788
+ GCC_except_table3791
+ GCC_except_table3794
+ GCC_except_table3795
+ GCC_except_table3796
+ GCC_except_table3802
+ GCC_except_table3845
+ GCC_except_table3846
+ GCC_except_table3848
+ GCC_except_table3851
+ GCC_except_table3892
+ GCC_except_table3893
+ GCC_except_table3895
+ GCC_except_table3904
+ GCC_except_table3907
+ GCC_except_table3910
+ GCC_except_table3912
+ GCC_except_table3915
+ GCC_except_table3916
+ GCC_except_table3918
+ GCC_except_table3919
+ GCC_except_table3921
+ GCC_except_table3949
+ GCC_except_table3953
+ GCC_except_table3956
+ GCC_except_table3957
+ GCC_except_table3958
+ GCC_except_table4005
+ GCC_except_table4006
+ GCC_except_table4011
+ GCC_except_table4012
+ GCC_except_table4013
+ GCC_except_table4024
+ GCC_except_table4026
+ GCC_except_table4027
+ GCC_except_table4049
+ GCC_except_table4057
+ GCC_except_table4058
+ GCC_except_table4062
+ GCC_except_table4063
+ GCC_except_table4064
+ GCC_except_table4065
+ GCC_except_table4067
+ GCC_except_table4071
+ GCC_except_table4072
+ GCC_except_table4073
+ GCC_except_table4078
+ GCC_except_table4080
+ GCC_except_table4089
+ GCC_except_table4096
+ GCC_except_table4097
+ GCC_except_table4099
+ GCC_except_table4100
+ GCC_except_table4102
+ GCC_except_table4103
+ GCC_except_table4109
+ GCC_except_table4110
+ GCC_except_table4111
+ GCC_except_table4113
+ GCC_except_table4114
+ GCC_except_table4148
+ GCC_except_table4162
+ GCC_except_table4165
+ GCC_except_table4483
+ GCC_except_table4516
+ GCC_except_table4627
+ GCC_except_table4628
+ GCC_except_table4629
+ GCC_except_table4635
+ GCC_except_table4704
+ GCC_except_table498
+ GCC_except_table501
+ GCC_except_table504
+ GCC_except_table520
+ GCC_except_table527
+ GCC_except_table5276
+ GCC_except_table542
+ GCC_except_table544
+ GCC_except_table546
+ GCC_except_table5465
+ GCC_except_table5477
+ GCC_except_table548
+ GCC_except_table555
+ GCC_except_table559
+ GCC_except_table5745
+ GCC_except_table580
+ GCC_except_table5801
+ GCC_except_table5802
+ GCC_except_table5805
+ GCC_except_table5807
+ GCC_except_table5808
+ GCC_except_table5809
+ GCC_except_table5812
+ GCC_except_table5813
+ GCC_except_table5815
+ GCC_except_table5816
+ GCC_except_table5817
+ GCC_except_table5818
+ GCC_except_table5819
+ GCC_except_table5820
+ GCC_except_table5821
+ GCC_except_table5822
+ GCC_except_table5823
+ GCC_except_table5824
+ GCC_except_table5826
+ GCC_except_table5827
+ GCC_except_table5830
+ GCC_except_table5831
+ GCC_except_table5927
+ GCC_except_table601
+ GCC_except_table6012
+ GCC_except_table6013
+ GCC_except_table6104
+ GCC_except_table614
+ GCC_except_table6140
+ GCC_except_table616
+ GCC_except_table6172
+ GCC_except_table6176
+ GCC_except_table618
+ GCC_except_table620
+ GCC_except_table6253
+ GCC_except_table628
+ GCC_except_table6307
+ GCC_except_table6310
+ GCC_except_table6332
+ GCC_except_table6335
+ GCC_except_table6341
+ GCC_except_table6342
+ GCC_except_table6346
+ GCC_except_table6349
+ GCC_except_table636
+ GCC_except_table6407
+ GCC_except_table642
+ GCC_except_table6581
+ GCC_except_table6658
+ GCC_except_table6674
+ GCC_except_table6707
+ GCC_except_table6708
+ GCC_except_table6710
+ GCC_except_table6726
+ GCC_except_table6727
+ GCC_except_table6728
+ GCC_except_table6729
+ GCC_except_table6730
+ GCC_except_table6732
+ GCC_except_table6733
+ GCC_except_table6745
+ GCC_except_table6773
+ GCC_except_table6848
+ GCC_except_table6891
+ GCC_except_table6947
+ GCC_except_table7166
+ GCC_except_table7169
+ GCC_except_table7178
+ GCC_except_table7179
+ GCC_except_table7364
+ GCC_except_table7371
+ GCC_except_table7400
+ GCC_except_table7403
+ GCC_except_table7420
+ GCC_except_table7515
+ GCC_except_table7557
+ GCC_except_table7558
+ GCC_except_table7559
+ GCC_except_table7560
+ GCC_except_table7561
+ GCC_except_table7562
+ GCC_except_table7563
+ GCC_except_table7564
+ GCC_except_table7565
+ GCC_except_table7574
+ GCC_except_table7575
+ GCC_except_table7576
+ GCC_except_table7577
+ GCC_except_table7578
+ GCC_except_table7760
+ GCC_except_table7815
+ GCC_except_table7833
+ GCC_except_table7837
+ GCC_except_table7843
+ GCC_except_table8264
+ GCC_except_table8342
+ GCC_except_table8357
+ GCC_except_table8362
+ GCC_except_table8607
+ GCC_except_table8662
+ GCC_except_table8804
+ GCC_except_table8912
+ GCC_except_table8917
+ GCC_except_table9046
+ GCC_except_table9179
+ GCC_except_table9197
+ GCC_except_table9200
+ GCC_except_table9391
+ GCC_except_table9410
+ GCC_except_table9412
+ GCC_except_table946
+ GCC_except_table9512
+ GCC_except_table9513
+ GCC_except_table9552
+ GCC_except_table9567
+ GCC_except_table9620
+ GCC_except_table9728
+ GCC_except_table9730
+ GCC_except_table9732
+ GCC_except_table9753
+ GCC_except_table9755
+ GCC_except_table9757
+ GCC_except_table9758
+ GCC_except_table9830
+ GCC_except_table9935
+ GCC_except_table9936
+ GCC_except_table9937
+ GCC_except_table9941
+ GCC_except_table9947
+ GCC_except_table9950
+ GCC_except_table9951
+ GCC_except_table9952
+ GCC_except_table9954
+ GCC_except_table9955
+ GCC_except_table9976
+ GCC_except_table9977
+ GCC_except_table9980
+ _CGBitmapContextGetBytesPerRow
+ _CGBitmapContextGetData
+ _CGColorSpaceCreateWithName
+ _GEOStringForDuration
+ _MKLocalizedStringForLegacyCurrentLocation
+ _MKLocalizedStringForLegacyCurrentLocation.s_onceToken
+ _MKLocalizedStringForLegacyCurrentLocation.s_value
+ _MapKitConfig_GesturesEndOnLastTouch
+ _MapKitConfig_GesturesEndOnLastTouch_Metadata
+ _MapKitConfig_GesturesEndOnLastTouch_Metadata_block_invoke_103
+ _MapKitConfig_SnapshotServiceQueuedRequestTimeout
+ _MapKitConfig_SnapshotServiceQueuedRequestTimeout_Metadata
+ _MapKitConfig_SnapshotServiceQueuedRequestTimeout_Metadata_block_invoke_104
+ _MapKitConfig__deprecated_RideBookingExtensionsAppBundleIdentifiers
+ _MapKitConfig__deprecated_RideBookingExtensionsAppBundleIdentifiers_Metadata
+ _MapKitConfig__deprecated_RideBookingExtensionsAppBundleIdentifiers_Metadata_block_invoke_13
+ _OBJC_CLASS_$_MKPinchGestureRecognizer
+ _OBJC_CLASS_$_MKRotationGestureRecognizer
+ _OBJC_IVAR_$_MKAppImageManager._pendingCompletionHandlersByUrlString
+ _OBJC_IVAR_$_MKCompassView._backgroundDisabled
+ _OBJC_IVAR_$_MKMapGestureController._gesturesEndOnLastTouch
+ _OBJC_IVAR_$_MKMapSnapshotOptions._showsRouteAnnotations
+ _OBJC_IVAR_$_MKPinchGestureRecognizer._firstLiftTimestamp
+ _OBJC_IVAR_$_MKRotationGestureRecognizer._firstLiftTimestamp
+ _OBJC_IVAR_$__MKMapItemCustomFeature._selected
+ _OBJC_IVAR_$__MKStaticMapView._batchSuppressGrid
+ _OBJC_IVAR_$__MKStaticMapView._customFeatureViewsInSnapshotRequest
+ _OBJC_IVAR_$__MKStaticMapView._gridSnapshotter
+ _OBJC_IVAR_$__MKStaticMapView._snapshotter
+ _OBJC_METACLASS_$_MKPinchGestureRecognizer
+ _OBJC_METACLASS_$_MKRotationGestureRecognizer
+ _OBJC_METACLASS_$_UIPinchGestureRecognizer
+ _OBJC_METACLASS_$_UIRotationGestureRecognizer
+ __GEOConfigRemoveValue
+ __MKBrandPlateEdgeWeight
+ __MKBrandPlateResolveForStyle
+ __MKRelativeLuminance
+ __OBJC_$_INSTANCE_METHODS_MKPinchGestureRecognizer
+ __OBJC_$_INSTANCE_METHODS_MKRotationGestureRecognizer
+ __OBJC_$_INSTANCE_VARIABLES_MKPinchGestureRecognizer
+ __OBJC_$_INSTANCE_VARIABLES_MKRotationGestureRecognizer
+ __OBJC_$_PROP_LIST_MKPinchGestureRecognizer
+ __OBJC_$_PROP_LIST_MKRotationGestureRecognizer
+ __OBJC_CLASS_RO_$_MKPinchGestureRecognizer
+ __OBJC_CLASS_RO_$_MKRotationGestureRecognizer
+ __OBJC_METACLASS_RO_$_MKPinchGestureRecognizer
+ __OBJC_METACLASS_RO_$_MKRotationGestureRecognizer
+ __UIEnhancedLandscapeBarEnabled
+ __ZL34_MKGestureRecognizerHasDirectTouchP19UIGestureRecognizer
+ ___102-[MKAppImageManager _invokePendingCompletionHandlersForURLString:withImage:wasCached:completed:error:]_block_invoke
+ ___32-[_MKStaticMapView _displayGrid]_block_invoke
+ ___42-[MKAppImageManager _startDownloadForURL:]_block_invoke
+ ___42-[MKAppImageManager _startDownloadForURL:]_block_invoke_2
+ ___45-[MKAppImageManager cancelLoadAppImageAtURL:]_block_invoke_4
+ ___63-[_MKLocalizedHoursBuilder _findNextOperatingWeekday:timeZone:]_block_invoke
+ ___66-[MKAppImageManager _removePendingCompletionHandlersForURLString:]_block_invoke
+ ___MKLocalizedStringForLegacyCurrentLocation_block_invoke
+ ___block_descriptor_56_e8_32s40s48s_e17_v16?0"UIImage"8ls32l8s40l8s48l8
+ ___block_descriptor_58_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48r56r_e5_v8?0ls32l8s40l8r48l8r56l8
+ __findNextOperatingWeekday:timeZone:.oneTimeToken
+ __findNextOperatingWeekday:timeZone:.weekdays
+ _kCGColorSpaceSRGB
+ _pow
+ _symbolic _____Sg 11GeoServices17DirectionsServiceC22FasterRoutePreferencesV
- -[MKPitchButton _updateButtonState]
- -[_MKAppImageManagerContainer completionHandler]
- -[_MKAppImageManagerContainer setCompletionHandler:]
- -[_MKLocalizedHoursBuilder _findNextOperatingWeekday:]
- -[_MKStaticMapView _displayGridWithCompletionHandler:]
- GCC_except_table10001
- GCC_except_table10007
- GCC_except_table10416
- GCC_except_table10481
- GCC_except_table10484
- GCC_except_table10547
- GCC_except_table10549
- GCC_except_table10568
- GCC_except_table10737
- GCC_except_table10738
- GCC_except_table10793
- GCC_except_table10817
- GCC_except_table10832
- GCC_except_table10858
- GCC_except_table10917
- GCC_except_table10919
- GCC_except_table10921
- GCC_except_table10924
- GCC_except_table10934
- GCC_except_table10942
- GCC_except_table10943
- GCC_except_table10945
- GCC_except_table10948
- GCC_except_table10952
- GCC_except_table10953
- GCC_except_table10954
- GCC_except_table10955
- GCC_except_table10956
- GCC_except_table10958
- GCC_except_table10960
- GCC_except_table10963
- GCC_except_table10984
- GCC_except_table11026
- GCC_except_table1114
- GCC_except_table11142
- GCC_except_table11220
- GCC_except_table11225
- GCC_except_table11228
- GCC_except_table11229
- GCC_except_table11233
- GCC_except_table11235
- GCC_except_table11237
- GCC_except_table11239
- GCC_except_table11241
- GCC_except_table11243
- GCC_except_table11245
- GCC_except_table11249
- GCC_except_table11301
- GCC_except_table11370
- GCC_except_table11371
- GCC_except_table11372
- GCC_except_table11375
- GCC_except_table11376
- GCC_except_table11377
- GCC_except_table11378
- GCC_except_table11379
- GCC_except_table1138
- GCC_except_table11380
- GCC_except_table11382
- GCC_except_table11383
- GCC_except_table11386
- GCC_except_table11390
- GCC_except_table11391
- GCC_except_table11393
- GCC_except_table11394
- GCC_except_table11395
- GCC_except_table11399
- GCC_except_table11494
- GCC_except_table11495
- GCC_except_table11502
- GCC_except_table11603
- GCC_except_table11633
- GCC_except_table11635
- GCC_except_table11670
- GCC_except_table11674
- GCC_except_table11955
- GCC_except_table11994
- GCC_except_table12021
- GCC_except_table12049
- GCC_except_table12050
- GCC_except_table12060
- GCC_except_table12062
- GCC_except_table12066
- GCC_except_table12067
- GCC_except_table12070
- GCC_except_table12071
- GCC_except_table12073
- GCC_except_table12074
- GCC_except_table12075
- GCC_except_table12076
- GCC_except_table12079
- GCC_except_table12080
- GCC_except_table12081
- GCC_except_table12108
- GCC_except_table12137
- GCC_except_table12142
- GCC_except_table12143
- GCC_except_table12148
- GCC_except_table12151
- GCC_except_table12153
- GCC_except_table12154
- GCC_except_table12155
- GCC_except_table12454
- GCC_except_table12455
- GCC_except_table12456
- GCC_except_table12457
- GCC_except_table12591
- GCC_except_table12592
- GCC_except_table12701
- GCC_except_table12721
- GCC_except_table12723
- GCC_except_table12745
- GCC_except_table12749
- GCC_except_table12750
- GCC_except_table12756
- GCC_except_table12757
- GCC_except_table12758
- GCC_except_table12759
- GCC_except_table12788
- GCC_except_table12793
- GCC_except_table12807
- GCC_except_table12812
- GCC_except_table1328
- GCC_except_table1360
- GCC_except_table1400
- GCC_except_table1656
- GCC_except_table169
- GCC_except_table1720
- GCC_except_table1746
- GCC_except_table1749
- GCC_except_table1751
- GCC_except_table1754
- GCC_except_table1759
- GCC_except_table1764
- GCC_except_table1769
- GCC_except_table1774
- GCC_except_table1786
- GCC_except_table1791
- GCC_except_table1823
- GCC_except_table1828
- GCC_except_table1834
- GCC_except_table187
- GCC_except_table1926
- GCC_except_table1970
- GCC_except_table1973
- GCC_except_table1976
- GCC_except_table2001
- GCC_except_table2005
- GCC_except_table2097
- GCC_except_table2278
- GCC_except_table2353
- GCC_except_table2355
- GCC_except_table2358
- GCC_except_table2362
- GCC_except_table2364
- GCC_except_table2365
- GCC_except_table2390
- GCC_except_table247
- GCC_except_table248
- GCC_except_table263
- GCC_except_table265
- GCC_except_table2653
- GCC_except_table267
- GCC_except_table271
- GCC_except_table3061
- GCC_except_table3066
- GCC_except_table3070
- GCC_except_table3076
- GCC_except_table3080
- GCC_except_table3134
- GCC_except_table3136
- GCC_except_table322
- GCC_except_table3254
- GCC_except_table3259
- GCC_except_table3263
- GCC_except_table3264
- GCC_except_table3269
- GCC_except_table3274
- GCC_except_table3383
- GCC_except_table3387
- GCC_except_table3409
- GCC_except_table3415
- GCC_except_table3420
- GCC_except_table3479
- GCC_except_table355
- GCC_except_table361
- GCC_except_table3734
- GCC_except_table3780
- GCC_except_table3784
- GCC_except_table3785
- GCC_except_table3786
- GCC_except_table3787
- GCC_except_table3835
- GCC_except_table3836
- GCC_except_table3838
- GCC_except_table3841
- GCC_except_table3882
- GCC_except_table3883
- GCC_except_table3884
- GCC_except_table3885
- GCC_except_table3886
- GCC_except_table3887
- GCC_except_table3898
- GCC_except_table3900
- GCC_except_table3902
- GCC_except_table3905
- GCC_except_table3909
- GCC_except_table3911
- GCC_except_table3933
- GCC_except_table3937
- GCC_except_table3939
- GCC_except_table3946
- GCC_except_table3948
- GCC_except_table3988
- GCC_except_table3989
- GCC_except_table3990
- GCC_except_table3991
- GCC_except_table3992
- GCC_except_table3993
- GCC_except_table3994
- GCC_except_table3995
- GCC_except_table3996
- GCC_except_table3997
- GCC_except_table4015
- GCC_except_table4016
- GCC_except_table4031
- GCC_except_table4032
- GCC_except_table4033
- GCC_except_table4034
- GCC_except_table4036
- GCC_except_table4037
- GCC_except_table4059
- GCC_except_table4061
- GCC_except_table4076
- GCC_except_table4077
- GCC_except_table4084
- GCC_except_table4085
- GCC_except_table4087
- GCC_except_table4092
- GCC_except_table4093
- GCC_except_table4094
- GCC_except_table4126
- GCC_except_table4140
- GCC_except_table4143
- GCC_except_table4461
- GCC_except_table4494
- GCC_except_table4605
- GCC_except_table4606
- GCC_except_table4607
- GCC_except_table4613
- GCC_except_table4682
- GCC_except_table491
- GCC_except_table493
- GCC_except_table499
- GCC_except_table515
- GCC_except_table517
- GCC_except_table5249
- GCC_except_table537
- GCC_except_table539
- GCC_except_table541
- GCC_except_table543
- GCC_except_table5438
- GCC_except_table5450
- GCC_except_table550
- GCC_except_table554
- GCC_except_table5718
- GCC_except_table575
- GCC_except_table5772
- GCC_except_table5773
- GCC_except_table5774
- GCC_except_table5775
- GCC_except_table5776
- GCC_except_table5778
- GCC_except_table5780
- GCC_except_table5781
- GCC_except_table5782
- GCC_except_table5785
- GCC_except_table5786
- GCC_except_table5788
- GCC_except_table5789
- GCC_except_table5790
- GCC_except_table5791
- GCC_except_table5792
- GCC_except_table5793
- GCC_except_table5794
- GCC_except_table5795
- GCC_except_table5796
- GCC_except_table5797
- GCC_except_table5804
- GCC_except_table5900
- GCC_except_table596
- GCC_except_table5985
- GCC_except_table5986
- GCC_except_table6077
- GCC_except_table609
- GCC_except_table611
- GCC_except_table6113
- GCC_except_table613
- GCC_except_table6145
- GCC_except_table6149
- GCC_except_table615
- GCC_except_table6224
- GCC_except_table623
- GCC_except_table6278
- GCC_except_table6281
- GCC_except_table6283
- GCC_except_table6303
- GCC_except_table6306
- GCC_except_table631
- GCC_except_table6313
- GCC_except_table6317
- GCC_except_table6320
- GCC_except_table637
- GCC_except_table6378
- GCC_except_table6552
- GCC_except_table6629
- GCC_except_table6645
- GCC_except_table6678
- GCC_except_table6679
- GCC_except_table6681
- GCC_except_table6697
- GCC_except_table6698
- GCC_except_table6699
- GCC_except_table6700
- GCC_except_table6701
- GCC_except_table6703
- GCC_except_table6704
- GCC_except_table6715
- GCC_except_table6716
- GCC_except_table6819
- GCC_except_table6862
- GCC_except_table6918
- GCC_except_table7135
- GCC_except_table7138
- GCC_except_table7147
- GCC_except_table7148
- GCC_except_table7333
- GCC_except_table7340
- GCC_except_table7369
- GCC_except_table7372
- GCC_except_table7389
- GCC_except_table7484
- GCC_except_table7526
- GCC_except_table7527
- GCC_except_table7528
- GCC_except_table7529
- GCC_except_table7530
- GCC_except_table7531
- GCC_except_table7532
- GCC_except_table7533
- GCC_except_table7534
- GCC_except_table7543
- GCC_except_table7544
- GCC_except_table7545
- GCC_except_table7546
- GCC_except_table7547
- GCC_except_table7728
- GCC_except_table7783
- GCC_except_table7801
- GCC_except_table7805
- GCC_except_table7811
- GCC_except_table8232
- GCC_except_table8310
- GCC_except_table8325
- GCC_except_table8330
- GCC_except_table8575
- GCC_except_table8630
- GCC_except_table8771
- GCC_except_table8877
- GCC_except_table8879
- GCC_except_table8882
- GCC_except_table9010
- GCC_except_table9143
- GCC_except_table9161
- GCC_except_table9164
- GCC_except_table9355
- GCC_except_table9374
- GCC_except_table9376
- GCC_except_table941
- GCC_except_table9476
- GCC_except_table9477
- GCC_except_table9480
- GCC_except_table9531
- GCC_except_table9584
- GCC_except_table9692
- GCC_except_table9694
- GCC_except_table9696
- GCC_except_table9717
- GCC_except_table9719
- GCC_except_table9721
- GCC_except_table9722
- GCC_except_table9794
- GCC_except_table9898
- GCC_except_table9899
- GCC_except_table9900
- GCC_except_table9902
- GCC_except_table9903
- GCC_except_table9904
- GCC_except_table9906
- GCC_except_table9910
- GCC_except_table9913
- GCC_except_table9914
- GCC_except_table9915
- GCC_except_table9917
- GCC_except_table9918
- GCC_except_table9965
- GCC_except_table9978
- _GEOConfigSetArray
- _MapKitConfig_RideBookingExtensionsAppBundleIdentifiers
- _MapKitConfig_RideBookingExtensionsAppBundleIdentifiers_Metadata
- _MapKitConfig_RideBookingExtensionsAppBundleIdentifiers_Metadata_block_invoke_13
- _OBJC_IVAR_$__MKAppImageManagerContainer._completionHandler
- _OBJC_IVAR_$__MKStaticMapView._currentSnapshotter
- ___36-[_MKStaticMapView _updateSnapshot:]_block_invoke
- ___54-[_MKLocalizedHoursBuilder _findNextOperatingWeekday:]_block_invoke
- ___54-[_MKStaticMapView _displayGridWithCompletionHandler:]_block_invoke
- ___57-[MKAppImageManager loadAppImageAtURL:completionHandler:]_block_invoke_2
- ___58-[MKAppImageManager URLSession:task:didCompleteWithError:]_block_invoke_3
- ___block_descriptor_56_e8_32bs40w_e35_v24?0"MKMapSnapshot"8"NSError"16lw40l8s32l8
- ___block_descriptor_64_e8_32s40s48s56bs_e17_v16?0"UIImage"8ls32l8s40l8s48l8s56l8
- __findNextOperatingWeekday:.oneTimeToken
- __findNextOperatingWeekday:.weekdays
CStrings:
+ "&=+?#"
+ "&dq=%@"
+ "DISPLAYED_VISITED_PLACES"
+ "GesturesEndOnLastTouch"
+ "MAP_VIEW_ACTIVATED"
+ "MAP_VIEW_FOREGROUNDED"
+ "MAP_VIEW_INSTANTIATED"
+ "MKGesturing"
+ "MKStaticMapView starting grid request: generation=%lu size={%g, %g}"
+ "SNAPSHOTTER_USED"
+ "SWIPE_LEFT_SHOWCASE"
+ "SWIPE_RIGHT_SHOWCASE"
+ "SnapshotServiceQueuedRequestTimeout"
+ "TAP_ITEM_VISITED"
+ "Updating MKStaticMapView snapshot: Custom feature annotations missing from request"
+ "Updating MKStaticMapView snapshot: Custom feature annotations missing from request (grid)"
+ "Updating MKStaticMapView snapshot: End updates (showGridFirst: %@)"
+ "WIDGETKIT_CONTENT_REQUESTED"
+ "Your Location"
+ "[MK] Identical user location but puck animator is stopped; forwarding to (re)start it"
+ "[MK] Skipping identical user location; puck animator has a live animation"
+ "[↻]Joining in-flight request for url: %@"
+ "isAnimation=YES"
+ "showsRouteAnnotations"
+ "\xf0\xf01"
- "Begin Gesturing"
- "End Gesturing"
- "Updating MKStaticMapView snapshot: End updates"
```
