## linkd

> `/usr/libexec/linkd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__swift5_entry`
- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__swift5_mpenum`
- `__TEXT.__swift5_protos`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`

```diff

 301.2.12.2.0
-  __TEXT.__text: 0xc21d0
-  __TEXT.__auth_stubs: 0x2a40
+  __TEXT.__text: 0xc537c
+  __TEXT.__auth_stubs: 0x2a80
   __TEXT.__objc_stubs: 0x27e0
   __TEXT.__objc_methlist: 0xdfc
   __TEXT.__swift5_entry: 0x8
-  __TEXT.__const: 0x5dfa
-  __TEXT.__objc_classname: 0x8a9
-  __TEXT.__objc_methname: 0x3fad
+  __TEXT.__const: 0x5ef2
+  __TEXT.__objc_classname: 0x8d9
+  __TEXT.__objc_methname: 0x400d
   __TEXT.__objc_methtype: 0x187b
-  __TEXT.__constg_swiftt: 0x1d34
-  __TEXT.__swift5_typeref: 0x2e36
-  __TEXT.__swift5_reflstr: 0x12c8
-  __TEXT.__swift5_fieldmd: 0x16dc
+  __TEXT.__constg_swiftt: 0x1d9c
+  __TEXT.__swift5_typeref: 0x2e86
+  __TEXT.__swift5_reflstr: 0x1368
+  __TEXT.__swift5_fieldmd: 0x175c
   __TEXT.__swift5_builtin: 0x1cc
-  __TEXT.__swift5_capture: 0x2f08
+  __TEXT.__swift5_capture: 0x2f88
   __TEXT.__swift5_assocty: 0x2d0
-  __TEXT.__swift5_proto: 0x364
-  __TEXT.__swift5_types: 0x1cc
+  __TEXT.__swift5_proto: 0x368
+  __TEXT.__swift5_types: 0x1d4
   __TEXT.__swift_as_entry: 0x598
   __TEXT.__swift_as_ret: 0x570
   __TEXT.__swift_as_cont: 0x788
   __TEXT.__swift5_mpenum: 0x18
-  __TEXT.__cstring: 0x1d21
-  __TEXT.__oslogstring: 0x50e6
+  __TEXT.__cstring: 0x1d71
+  __TEXT.__oslogstring: 0x5296
   __TEXT.__swift5_protos: 0x68
-  __TEXT.__unwind_info: 0x3ce8
-  __TEXT.__eh_frame: 0xa4f8
-  __DATA_CONST.__const: 0x9a88
-  __DATA_CONST.__objc_classlist: 0xd8
+  __TEXT.__unwind_info: 0x3d90
+  __TEXT.__eh_frame: 0xa5a8
+  __DATA_CONST.__const: 0x9cb0
+  __DATA_CONST.__objc_classlist: 0xe0
   __DATA_CONST.__objc_protolist: 0x190
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0xc8
-  __DATA_CONST.__auth_got: 0x1528
-  __DATA_CONST.__got: 0xa80
-  __DATA_CONST.__auth_ptr: 0x1430
-  __DATA.__objc_const: 0x21c8
+  __DATA_CONST.__auth_got: 0x1548
+  __DATA_CONST.__got: 0xa98
+  __DATA_CONST.__auth_ptr: 0x1470
+  __DATA.__objc_const: 0x2320
   __DATA.__objc_selrefs: 0xe38
   __DATA.__objc_data: 0x8e8
-  __DATA.__data: 0x3b90
+  __DATA.__data: 0x3c58
   __DATA.__bss: 0x5280
-  __DATA.__common: 0x320
+  __DATA.__common: 0x338
   - /System/Library/Frameworks/AppIntents.framework/AppIntents
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreLocation.framework/CoreLocation

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 5593
-  Symbols:   1198
-  CStrings:  1243
+  Functions: 5654
+  Symbols:   1204
+  CStrings:  1257
 
Symbols:
+ _$s10Foundation10CocoaErrorV4CodeV14fileNoSuchFileAEvgZ
+ _$s10Foundation10CocoaErrorV4CodeVSQAAMc
+ _$s10Foundation10CocoaErrorVAA21_BridgedStoredNSErrorAAMc
+ _$s10Foundation10CocoaErrorVMa
+ _$s8Dispatch0A3QoSV7utilityACvgZ
+ _$sSy10FoundationE8containsySbqd__SyRd__lF
CStrings:
+ "ExtensionEntitlementAudit: %{public}s (pid %{public}d) lacks both %{public}s and %{public}s, REJECTED"
+ "Failed to remove stream %{public}s: %@"
+ "Keeping transcript for %{public}s: bundle is back"
+ "No stream to remove for %{public}s"
+ "Refusing to remove stream with identifier: %{public}s"
+ "Removed stream %{public}s"
+ "Removed transcript for uninstalled bundle: %{public}s"
+ "_TtC10LinkDaemon29TranscriptCoordinatorObserver"
+ "com.apple.linkd.transcript.cleanup"
+ "deleteUninstalledBundleRecords"
+ "isBundleInstalled"
+ "removeDownstreamRecords"
+ "schedule"
+ "transcriptObservers"
```
