## HangLogsDiagnosticExtension

> `/System/Library/PrivateFrameworks/HangTracer.framework/PlugIns/HangLogsDiagnosticExtension.appex/HangLogsDiagnosticExtension`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-426.0.0.0.0
-  __TEXT.__text: 0x14a88
-  __TEXT.__auth_stubs: 0xac0
+430.2.0.0.0
+  __TEXT.__text: 0x15c1c
+  __TEXT.__auth_stubs: 0xad0
   __TEXT.__delay_helper: 0xdc
-  __TEXT.__objc_stubs: 0x1d20
-  __TEXT.__objc_methlist: 0xd2c
-  __TEXT.__const: 0x2b0
-  __TEXT.__cstring: 0x281c
-  __TEXT.__oslogstring: 0x2145
+  __TEXT.__objc_stubs: 0x1ec0
+  __TEXT.__objc_methlist: 0xda4
+  __TEXT.__const: 0x280
+  __TEXT.__cstring: 0x296b
+  __TEXT.__oslogstring: 0x2300
   __TEXT.__gcc_except_tab: 0x1cc
   __TEXT.__objc_classname: 0xde
-  __TEXT.__objc_methname: 0x46b9
-  __TEXT.__objc_methtype: 0xa29
+  __TEXT.__objc_methname: 0x4887
+  __TEXT.__objc_methtype: 0xa2d
   __TEXT.__ustring: 0xe0
-  __TEXT.__unwind_info: 0x448
-  __DATA_CONST.__const: 0xe48
-  __DATA_CONST.__cfstring: 0x2760
+  __TEXT.__unwind_info: 0x470
+  __DATA_CONST.__const: 0xee8
+  __DATA_CONST.__cfstring: 0x2880
   __DATA_CONST.__objc_classlist: 0x50
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_superrefs: 0x20
   __DATA_CONST.__objc_intobj: 0x78
   __DATA_CONST.__objc_doubleobj: 0x10
-  __DATA_CONST.__auth_got: 0x570
-  __DATA_CONST.__got: 0x1d0
-  __DATA.__objc_const: 0x21c8
-  __DATA.__objc_selrefs: 0xcc0
-  __DATA.__objc_ivar: 0x22c
+  __DATA_CONST.__auth_got: 0x578
+  __DATA_CONST.__got: 0x1d8
+  __DATA.__objc_const: 0x22b8
+  __DATA.__objc_selrefs: 0xd30
+  __DATA.__objc_ivar: 0x240
   __DATA.__objc_data: 0x320
   __DATA.__data: 0x204
-  __DATA.__bss: 0x150
+  __DATA.__bss: 0x160
   __DATA.__common: 0x18
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices

   - /usr/lib/libapp_launch_measurement.dylib
   - /usr/lib/libarchive.2.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 3CFAF349-A5B1-31B2-88C2-03B56E469CC6
-  Functions: 484
-  Symbols:   504
-  CStrings:  1284
+  UUID: 814E8501-1A66-308C-8FE9-07EA322FB87D
+  Functions: 510
+  Symbols:   516
+  CStrings:  1325
 
Symbols:
+ _CFPreferencesCopyMultiple
+ _HTDurationInBackgroundCPURolesFromSortedArray
+ _HTIsBackgroundCPURoleHang
+ _HTIsSiriAIBundleID
+ ___NSDictionary0__struct
+ _alwaysOnSubHangSignpost
+ _defaultsTextForDomain
+ _getSubHangHistoryDescription
+ _isSubHangInterval
+ _kHTPrefsSamplingPercentForSubHangs
+ _kHTSubHangRunloopHang
+ _signpostSubHangInterval
CStrings:
+ "\nSubHangs (%d-%dms)\n%-20s %5s %15s %10s\n"
+ " [SubHang]"
+ "%-20s %5d %15s %10s\n"
+ "%@ %@ %@[%d] %@%@\n"
+ "%@/defaults-%@.txt"
+ "%{public, signpost.description:begin_time}llu, %{public, signpost.description:end_time}llu, BundleIdOverride=%{public, signpost.description:attribute}@ type=%{public}@"
+ "1"
+ "@40@0:8^{?=II[8{hangEvent=QQddAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ}16Q24@32"
+ "Failed to create NSString for SubHang from bundleID: %s"
+ "Failed to create state info JSON blob for hang (start %llu, end %llu, state info %@). Returning 0ms background duration."
+ "Failed to write attachment text into %@ with error: %@"
+ "Found %zu hang intervals and %zu SubHang intervals between %@ and %@ which took %@\n"
+ "Hang detected: %.2fs (Siri AI in background CPU role with no visible UI, ignoring)"
+ "HangTracerSamplingPercentForSubHangs"
+ "SubHang Runloop Hang"
+ "SubHangInterval"
+ "TB,N,V_isSubHang"
+ "TQ,N,V_subHangIntervalCount"
+ "T^{?=II[8{hangEvent=QQddAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ},R,V_shmem_region"
+ "Td,R,V_samplingPercentForSubHangs"
+ "Tf,N,V_subHangDuration"
+ "Ti,N,V_subHangCount"
+ "UUID"
+ "^{?=II[8{hangEvent=QQddAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ}"
+ "^{?=II[8{hangEvent=QQddAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ}16@0:8"
+ "^{?=II[8{hangEvent=QQddAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ}20@0:8i16"
+ "_isSubHang"
+ "_samplingPercentForSubHangs"
+ "_subHangCount"
+ "_subHangDuration"
+ "_subHangIntervalCount"
+ "allTaskingPrefNames"
+ "always_on_subhang"
+ "category"
+ "com.apple.campo"
+ "defaults.txt"
+ "isSubHang"
+ "keysSortedByValueUsingComparator:"
+ "q24@?0@\"HangHistoryRecord\"8@\"HangHistoryRecord\"16"
+ "samplingPercentForSubHangs"
+ "setDisplayName:"
+ "setIsSubHang:"
+ "setSubHangCount:"
+ "setSubHangDuration:"
+ "setSubHangIntervalCount:"
+ "subHangCount"
+ "subHangDuration"
+ "subHangIntervalCount"
+ "\xf0\xf0a!f!"
- "%@ %@ %@[%d] %@\n"
- "@40@0:8^{?=II[8{hangEvent=QQdAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ}16Q24@32"
- "Failed to write hang history log into %@ with error: %@"
- "T^{?=II[8{hangEvent=QQdAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ},R,V_shmem_region"
- "^{?=II[8{hangEvent=QQdAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ}"
- "^{?=II[8{hangEvent=QQdAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ}16@0:8"
- "^{?=II[8{hangEvent=QQdAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ}20@0:8i16"
- "\xf0\xf0Q!f!"
```
