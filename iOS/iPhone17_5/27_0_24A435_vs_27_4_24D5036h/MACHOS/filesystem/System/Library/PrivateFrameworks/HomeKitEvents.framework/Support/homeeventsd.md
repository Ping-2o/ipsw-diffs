## homeeventsd

> `/System/Library/PrivateFrameworks/HomeKitEvents.framework/Support/homeeventsd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__swift5_fieldmd`
- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_capture`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_types`
- `__TEXT.__swift5_protos`
- `__TEXT.__swift5_mpenum`
- `__TEXT.__swift5_entry`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__data`

```diff

-1493.1.5.1.1
-  __TEXT.__text: 0x8d0b4
-  __TEXT.__auth_stubs: 0x1fb0
-  __TEXT.__objc_stubs: 0x1220
+1535.4.8.0.0
+  __TEXT.__text: 0x8ec54
+  __TEXT.__auth_stubs: 0x1fd0
+  __TEXT.__objc_stubs: 0x1240
   __TEXT.__objc_methlist: 0x61c
-  __TEXT.__const: 0x3404
-  __TEXT.__objc_classname: 0x516
-  __TEXT.__objc_methname: 0x1b04
-  __TEXT.__objc_methtype: 0x73e
-  __TEXT.__constg_swiftt: 0x10e0
-  __TEXT.__swift5_typeref: 0x153e
-  __TEXT.__swift5_reflstr: 0xe39
+  __TEXT.__swift5_typeref: 0x154a
   __TEXT.__swift5_fieldmd: 0xd88
+  __TEXT.__const: 0x3490
+  __TEXT.__constg_swiftt: 0x10e8
   __TEXT.__swift5_builtin: 0xb4
-  __TEXT.__oslogstring: 0x3d4a
-  __TEXT.__cstring: 0x1233
-  __TEXT.__swift5_capture: 0xed0
+  __TEXT.__swift5_reflstr: 0xe61
   __TEXT.__swift5_assocty: 0x198
+  __TEXT.__swift5_protos: 0x34
   __TEXT.__swift5_proto: 0x1dc
   __TEXT.__swift5_types: 0xf8
-  __TEXT.__swift_as_entry: 0x214
-  __TEXT.__swift_as_ret: 0x294
-  __TEXT.__swift_as_cont: 0x588
-  __TEXT.__swift5_protos: 0x34
+  __TEXT.__objc_classname: 0x51e
+  __TEXT.__objc_methname: 0x1a94
+  __TEXT.__objc_methtype: 0x723
+  __TEXT.__oslogstring: 0x3ec9
+  __TEXT.__swift5_capture: 0xed0
+  __TEXT.__cstring: 0x1240
+  __TEXT.__swift_as_entry: 0x210
+  __TEXT.__swift_as_ret: 0x290
+  __TEXT.__swift_as_cont: 0x598
   __TEXT.__swift5_mpenum: 0x2c
   __TEXT.__swift5_entry: 0x8
-  __TEXT.__unwind_info: 0x1dc8
-  __TEXT.__eh_frame: 0x6530
+  __TEXT.__unwind_info: 0x1e08
+  __TEXT.__eh_frame: 0x6660
   __DATA_CONST.__const: 0x3438
   __DATA_CONST.__objc_classlist: 0x98
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x50
-  __DATA_CONST.__auth_got: 0xfe0
+  __DATA_CONST.__auth_got: 0xff0
   __DATA_CONST.__got: 0x6e0
   __DATA_CONST.__auth_ptr: 0x5e0
   __DATA.__objc_const: 0x1a30
-  __DATA.__objc_selrefs: 0x628
-  __DATA.__objc_data: 0xa48
+  __DATA.__objc_selrefs: 0x630
+  __DATA.__objc_data: 0xa50
   __DATA.__data: 0x1c80
-  __DATA.__common: 0x78
   __DATA.__bss: 0x3490
+  __DATA.__common: 0x78
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CloudKit.framework/CloudKit
   - /System/Library/Frameworks/CoreData.framework/CoreData

   - /usr/lib/swift/libswift_DarwinFoundation3.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 4E0CC7B3-174B-3167-9D2B-8FBE498A8FEE
-  Functions: 1901
-  Symbols:   872
-  CStrings:  764
+  UUID: 4B7039D4-9AE4-31A9-89C4-A8A132BE75D7
+  Functions: 1915
+  Symbols:   874
+  CStrings:  769
 
Symbols:
+ _$s10Foundation4DateV2geoiySbAC_ACtFZ
+ _$s13HomeKitEvents0abC5ErrorO18accountUnavailableyA2CmFWC
+ _$s13HomeKitEvents13ConfigurationC19isAcceptedEventDate_3now15acceptedOffsetsSb10Foundation0H0V_AISNySdGSgtFZ
+ _$s13HomeKitEvents13ConfigurationC24acceptedEventDateOffsetsSNySdGvgZ
+ _$s13HomeKitEvents18EncryptionKeyQueryV8database14homeIdentifier011targetCloudB4Zone05queryI012resultsLimit16qualityOfServiceAcA21DatabaseConfigurationO_10Foundation4UUIDVAA0T0C06TargetkbL0OANSiSgSo09NSQualityqR0VSgtcfC
- _$s10Foundation4DateVSLAAMc
- _$s13HomeKitEvents18EncryptionKeyQueryV8database14homeIdentifier011targetCloudB4Zone05queryI012resultsLimit12dateInterval16qualityOfServiceAcA21DatabaseConfigurationO_10Foundation4UUIDVAA0V0C06TargetkbL0OAOSiSgAM04DateQ0VSgSo09NSQualitysT0VSgtcfC
- _$sSL2geoiySbx_xtFZTj
CStrings:
+ "CloudKit account is restricted, not accepting events"
+ "Dropped %{public}ld event(s) dated %{public}fs...%{public}fs from now, outside the accepted range %{public}fs...%{public}fs"
+ "Dropping event dated %{public}fs from now, outside the accepted range %{public}fs...%{public}fs"
+ "MainDriver unexpectedly nil when checking whether events can be accepted"
+ "cloudKitLoggedInState"
+ "removeObserver:name:object:"
- "isCloudKitLoggedIn"
```
