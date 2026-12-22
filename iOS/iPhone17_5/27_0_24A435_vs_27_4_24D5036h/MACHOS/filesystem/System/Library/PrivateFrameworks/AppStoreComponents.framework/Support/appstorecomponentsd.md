## appstorecomponentsd

> `/System/Library/PrivateFrameworks/AppStoreComponents.framework/Support/appstorecomponentsd`

### Sections with Same Size but Changed Content

- `__TEXT.__init_offsets`
- `__TEXT.__swift5_entry`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__cfstring`
- `__DATA.__objc_selrefs`

```diff

-27.0.46.2.1
+27.3.2.0.0
   __TEXT.__text: 0x2d4
   __TEXT.__auth_stubs: 0x150
   __TEXT.__objc_stubs: 0x20

   __TEXT.__oslogstring: 0xfa
   __TEXT.__swift5_entry: 0x8
   __TEXT.__unwind_info: 0x70
-  __DATA_CONST.__const: 0xc0
+  __DATA_CONST.__const: 0xc8
   __DATA_CONST.__cfstring: 0x20
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__auth_got: 0xb0

   - /System/Library/PrivateFrameworks/AppState.framework/AppState
   - /System/Library/PrivateFrameworks/AppStoreComponentsDaemonKit.framework/AppStoreComponentsDaemonKit
   - /System/Library/PrivateFrameworks/JetEngine.framework/JetEngine
-  - /System/Library/PrivateFrameworks/NanoRegistry.framework/NanoRegistry
+  - /System/Library/PrivateFrameworks/PairedDeviceRegistry.framework/PairedDeviceRegistry
   - /System/Library/PrivateFrameworks/SignpostCollection.framework/SignpostCollection
   - /System/Library/PrivateFrameworks/SignpostSupport.framework/SignpostSupport
   - /usr/lib/libMobileGestalt.dylib

   - /usr/lib/swift/libswiftCoreLocation.dylib
   - /usr/lib/swift/libswiftCoreMIDI.dylib
   - /usr/lib/swift/libswiftDispatch.dylib
+  - /usr/lib/swift/libswiftIntents.dylib
   - /usr/lib/swift/libswiftMetal.dylib
   - /usr/lib/swift/libswiftOSLog.dylib
   - /usr/lib/swift/libswiftObjectiveC.dylib

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: D77F83C3-30FC-348B-A608-4C4F7C77535A
+  UUID: 97CECC54-97A8-3A8A-A97C-26E7B166AEF6
   Functions: 8
-  Symbols:   48
+  Symbols:   49
   CStrings:  8
 
Symbols:
+ __swift_FORCE_LOAD_$_swiftIntents
```
