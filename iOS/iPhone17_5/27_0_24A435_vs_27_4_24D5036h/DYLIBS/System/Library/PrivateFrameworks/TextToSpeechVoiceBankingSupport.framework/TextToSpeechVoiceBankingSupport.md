## TextToSpeechVoiceBankingSupport

> `/System/Library/PrivateFrameworks/TextToSpeechVoiceBankingSupport.framework/TextToSpeechVoiceBankingSupport`

```diff

-723.3.0.0.0
-  __TEXT.__text: 0x174670
+727.3.23.0.0
+  __TEXT.__text: 0x17af48
   __TEXT.__objc_methlist: 0xcd8
-  __TEXT.__const: 0x13e68
-  __TEXT.__swift5_typeref: 0x461c
-  __TEXT.__cstring: 0xa137
-  __TEXT.__oslogstring: 0x3ead
+  __TEXT.__const: 0x14928
+  __TEXT.__swift5_typeref: 0x464e
+  __TEXT.__cstring: 0xa7c7
+  __TEXT.__oslogstring: 0x430d
   __TEXT.__constg_swiftt: 0x38c0
   __TEXT.__swift5_reflstr: 0x2932
   __TEXT.__swift5_fieldmd: 0x3830
   __TEXT.__swift5_types: 0x4d8
-  __TEXT.__swift5_capture: 0x1854
+  __TEXT.__swift5_capture: 0x18f4
   __TEXT.__swift5_builtin: 0x1e0
   __TEXT.__swift5_protos: 0x14
   __TEXT.__swift5_assocty: 0x7c8
-  __TEXT.__swift5_proto: 0x1234
+  __TEXT.__swift5_proto: 0x12cc
   __TEXT.__swift_as_entry: 0x2e4
   __TEXT.__swift_as_ret: 0x2f0
   __TEXT.__swift_as_cont: 0x3fc
   __TEXT.__swift5_mpenum: 0x18
   __TEXT.__gcc_except_tab: 0x58
   __TEXT.__dlopen_cstrs: 0x170
-  __TEXT.__unwind_info: 0x5350
+  __TEXT.__unwind_info: 0x54f8
   __TEXT.__eh_frame: 0x7920
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_selrefs: 0x1168
   __DATA_CONST.__objc_protorefs: 0x38
   __DATA_CONST.__objc_superrefs: 0x20
-  __DATA_CONST.__got: 0x9d0
-  __AUTH_CONST.__const: 0xb490
+  __DATA_CONST.__got: 0x9d8
+  __AUTH_CONST.__const: 0xb628
   __AUTH_CONST.__cfstring: 0x420
   __AUTH_CONST.__objc_const: 0x2878
-  __AUTH_CONST.__auth_got: 0x1760
+  __AUTH_CONST.__auth_got: 0x1798
   __AUTH.__objc_data: 0xbe0
-  __AUTH.__data: 0x1e70
+  __AUTH.__data: 0x1e78
   __DATA.__objc_ivar: 0x18
-  __DATA.__data: 0x2348
-  __DATA.__bss: 0x24c10
+  __DATA.__data: 0x2350
+  __DATA.__bss: 0x25ef0
   __DATA.__common: 0x3c0
   __DATA_DIRTY.__objc_data: 0x7a0
-  __DATA_DIRTY.__data: 0xdd8
-  __DATA_DIRTY.__bss: 0x7f0
+  __DATA_DIRTY.__data: 0xdf8
+  __DATA_DIRTY.__bss: 0x820
   __DATA_DIRTY.__common: 0x8
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: FDB6447C-F068-3429-BEC3-FD6A3B3B150A
-  Functions: 7461
-  Symbols:   2626
-  CStrings:  1260
+  UUID: B4D19D96-4A57-3966-A608-052E2C7DB8C4
+  Functions: 7614
+  Symbols:   2631
+  CStrings:  1317
 
Symbols:
+ ___swift_closure_destructor.233Tm
+ ___swift_closure_destructor.298Tm
+ ___swift_closure_destructor.428Tm
+ ___swift_closure_destructor.431Tm
+ ___swift_closure_destructor.465Tm
+ ___swift_closure_destructor.653Tm
+ _symbolic _____Sg 31TextToSpeechVoiceBankingSupport010TTSVBCloudD8SampleMOC
+ _symbolic _____XDXMT 31TextToSpeechVoiceBankingSupport010TTSVBVoiceE7ManagerC
+ _symbolic _____y_____G s23_ContiguousArrayStorageC 15AXCoreUtilities12AXCTLToolingO15ValueDescriptorV
+ _symbolic _____y_____SgG s23_ContiguousArrayStorageC 31TextToSpeechVoiceBankingSupport010TTSVBCloudG8SampleMOC
- ___swift_closure_destructor.265Tm
- ___swift_closure_destructor.395Tm
- ___swift_closure_destructor.398Tm
- ___swift_closure_destructor.432Tm
- ___swift_closure_destructor.620Tm
CStrings:
+ " attempt(s). Will train."
+ " attempts. Giving up on training."
+ ". Will poll for install."
+ ": PV2 training asset install reported error: "
+ ": PV2 training asset installed after "
+ ": PV2 training asset still not installed after "
+ ": no installable PV2 training asset for locale="
+ ": requesting install of PV2 training asset before training"
+ "Analyze Datastore"
+ "Discard Training"
+ "Export Training Data"
+ "Export Voice Package"
+ "Generate Training Data"
+ "Import Training Data"
+ "Import Voice Package"
+ "Imported voice %s: PV2 training asset install reported completion"
+ "Imported voice %s: PV2 training asset install reported error: %@"
+ "Imported voice %s: PV2 training asset installed=%{bool}d locale=%s attempt=%ld"
+ "Imported voice %s: PV2 training asset still not installed after %ld attempts. Giving up on training."
+ "Imported voice %s: no installable PV2 training asset for locale=%s. Will poll for install."
+ "Imported voice %s: requesting install of PV2 training asset before training"
+ "Init CloudKit Schema"
+ "Installed Models"
+ "LLASSI voice model: %s. Will train once training asset is installed."
+ "List Training Data"
+ "Open In Settings"
+ "Output directory for export (defaults to the working directory)"
+ "Packages are compressed by default; pass --no-compress to leave them uncompressed"
+ "Repair Datastore"
+ "Script Metadata Path"
+ "Send Mock Notification"
+ "Set Phrase Count"
+ "Skipping speech recognition asset download. isAssetDownloading=%{bool}d bundleIdentifier=%{public}s"
+ "Speech recognition asset (%s failed to download. domain: %{public}s code: %ld error: %@"
+ "Supplement Model"
+ "Sync Model Futures"
+ "Synthesize Samples"
+ "System Representation"
+ "The polar pattern to use for the built-in mic"
+ "Training begins right away by default; pass --no-start-immediately to let the system schedule it as it does in user flows"
+ "arrow.counterclockwise.circle"
+ "arrow.triangle.2.circlepath.icloud"
+ "arrow.triangle.branch"
+ "arrow.up.forward.app"
+ "cylinder.split.1x2"
+ "doc.text.magnifyingglass"
+ "fetchTrainingScripts failed for localeID: %{public}s scriptType: %{public}s domain: %{public}s code: %ld error: %@"
+ "icloud.and.arrow.up"
+ "installAsset: failed for localeID: %{public}s name: %{public}s type: %ld domain: %{public}s code: %ld error: %@"
+ "installAsset: finished for localeID: %{public}s name: %{public}s type: %ld"
+ "installAsset: no installable asset for localeID: %{public}s name: %{public}s type: %ld"
+ "list.bullet.rectangle"
+ "person.badge.key"
+ "person.crop.circle.badge.plus"
+ "speaker.wave.2.fill"
+ "square.and.arrow.down"
+ "square.and.arrow.down.on.square"
+ "square.and.arrow.up"
+ "tray.and.arrow.down"
+ "tray.and.arrow.up"
+ "waveform.and.person.filled"
+ "waveform.badge.plus"
+ "wrench.and.screwdriver"
- "Compress resulting packages"
- "Forces training to begin right away instead of being scheduled by the system (as is done in user flows)"
- "LLASSI voice model: %s. Attempting to train."
- "Output directory for export (Default="
- "Speech recognition asset (%s failed to download."
- "The polar pattern to use for the built-in mic. One of: "
```
