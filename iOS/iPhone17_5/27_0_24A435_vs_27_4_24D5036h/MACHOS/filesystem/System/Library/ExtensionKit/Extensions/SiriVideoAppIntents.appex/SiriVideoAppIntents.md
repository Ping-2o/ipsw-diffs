## SiriVideoAppIntents

> `/System/Library/ExtensionKit/Extensions/SiriVideoAppIntents.appex/SiriVideoAppIntents`

### Sections with Same Size but Changed Content

- `__TEXT.__cstring`
- `__TEXT.__swift5_entry`
- `__DATA_CONST.__objc_classlist`
- `__DATA.__objc_const`

```diff

-3600.28.7.0.0
-  __TEXT.__text: 0x17654
-  __TEXT.__auth_stubs: 0xd80
-  __TEXT.__swift5_typeref: 0x11be
-  __TEXT.__const: 0x3e6e
-  __TEXT.__swift5_reflstr: 0x8ff
-  __TEXT.__swift5_assocty: 0x6b8
-  __TEXT.__constg_swiftt: 0x4b4
-  __TEXT.__swift5_fieldmd: 0x758
-  __TEXT.__swift5_proto: 0x334
-  __TEXT.__swift5_types: 0x68
-  __TEXT.__swift_as_entry: 0x80
-  __TEXT.__swift_as_ret: 0x44
-  __TEXT.__swift_as_cont: 0x38
+3610.7.2.0.0
+  __TEXT.__text: 0x1c934
+  __TEXT.__auth_stubs: 0xf20
+  __TEXT.__swift5_typeref: 0x1458
+  __TEXT.__const: 0x49fe
+  __TEXT.__swift5_reflstr: 0x9f3
+  __TEXT.__swift5_assocty: 0x7b0
+  __TEXT.__constg_swiftt: 0x55c
+  __TEXT.__swift5_fieldmd: 0x89c
+  __TEXT.__swift5_proto: 0x3a0
+  __TEXT.__swift5_types: 0x80
+  __TEXT.__swift_as_entry: 0xa8
+  __TEXT.__swift_as_ret: 0x58
+  __TEXT.__swift_as_cont: 0x48
   __TEXT.__cstring: 0x174
-  __TEXT.__swift5_builtin: 0x14
-  __TEXT.__swift5_mpenum: 0x94
-  __TEXT.__swift5_capture: 0x50
-  __TEXT.__objc_classname: 0x77
-  __TEXT.__oslogstring: 0x24e
+  __TEXT.__swift5_builtin: 0x28
+  __TEXT.__swift5_mpenum: 0x148
+  __TEXT.__swift5_capture: 0xa0
+  __TEXT.__objc_classname: 0x79
+  __TEXT.__oslogstring: 0x480
   __TEXT.__swift5_entry: 0x8
-  __TEXT.__unwind_info: 0xa90
-  __TEXT.__eh_frame: 0x410
-  __DATA_CONST.__const: 0xfd8
+  __TEXT.__unwind_info: 0xc18
+  __TEXT.__eh_frame: 0x554
+  __DATA_CONST.__const: 0x1258
   __DATA_CONST.__objc_classlist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__auth_got: 0x6c0
-  __DATA_CONST.__got: 0x168
-  __DATA_CONST.__auth_ptr: 0x658
+  __DATA_CONST.__auth_got: 0x790
+  __DATA_CONST.__got: 0x190
+  __DATA_CONST.__auth_ptr: 0x698
   __DATA.__objc_const: 0x120
-  __DATA.__data: 0xb98
-  __DATA.__bss: 0x6680
+  __DATA.__data: 0xcf0
+  __DATA.__bss: 0x7400
   __DATA.__common: 0xd0
   - /System/Library/Frameworks/AppIntents.framework/AppIntents
   - /System/Library/Frameworks/CoreTransferable.framework/CoreTransferable

   - /usr/lib/swift/libswiftCoreAudio.dylib
   - /usr/lib/swift/libswiftCoreFoundation.dylib
   - /usr/lib/swift/libswiftCoreLocation.dylib
+  - /usr/lib/swift/libswiftCoreMIDI.dylib
   - /usr/lib/swift/libswiftDispatch.dylib
   - /usr/lib/swift/libswiftIntents.dylib
   - /usr/lib/swift/libswiftMetal.dylib

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 9B333CDD-B0CE-3DDB-9CAF-332E8F44416D
-  Functions: 957
-  Symbols:   78
-  CStrings:  38
+  UUID: B91534DB-0FB2-35BE-9652-F6126346448D
+  Functions: 1153
+  Symbols:   88
+  CStrings:  46
 
Symbols:
+ __swift_FORCE_LOAD_$_swiftCoreMIDI
+ _bzero
+ _objc_release_x19
+ _objc_release_x22
+ _objc_release_x23
+ _swift_release_x19
+ _swift_release_x20
+ _swift_release_x21
+ _swift_retain
+ _swift_retain_x19
CStrings:
+ "FindContentIntentValueQuery produced %ld items from %ld search results"
+ "FindContentIntentValueQuery: added TV episode entity: %s"
+ "FindContentIntentValueQuery: added TV season entity: %s"
+ "FindContentIntentValueQuery: added TV show entity: %s"
+ "FindContentIntentValueQuery: added movie entity: %s"
+ "FindContentIntentValueQuery: added person entity: %s"
+ "FindContentIntentValueQuery: no privateSearchResult found in VideoSearch"
+ "FindContentIntentValueQuery: skipping unknown content type"
+ "FindContentIntentValueQuery: skipping unsupported content type"
+ "PlayFreeformVideoContentQuery value for appBundleIdentifier: %s"
+ "PlayFreeformVideoContentQuery value, no searchTerm"
+ "PlayFreeformVideoContentQuery value, queryParameters is not videoSearch"
+ "PlayFreeformVideoContentQuery value, returning freeform with searchTerm: %s for appBundleIdentifier: %s"
+ "PlayFreeformVideoContentQuery value, videoType is not freeform"
+ "VideoSearchResultConverter: skipping cast/crew member '%s' with nil canonicalID"
+ "_TtC19SiriVideoAppIntents29PlayFreeformVideoContentQuery"
+ "person"
- "No privateSearchResult found in VideoSearch"
- "PlayContentIntentValueQuery value for appBundleIdentifier: %s"
- "PlayContentIntentValueQuery value, no searchTerm"
- "PlayContentIntentValueQuery value, queryParameters is not videoSearch"
- "PlayContentIntentValueQuery value, returning freeform with searchTerm: %s for appBundleIdentifier: %s"
- "PlayContentIntentValueQuery value, videoType is not freeform"
- "Skipping unknown content type"
- "Skipping unsupported content type"
- "_TtC19SiriVideoAppIntents27PlayContentIntentValueQuery"
```
