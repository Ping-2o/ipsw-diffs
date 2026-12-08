## HomeNotification

> `/private/var/staged_system_apps/Home.app/PlugIns/HomeNotification.appex/HomeNotification`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_builtin`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_cont`
- `__TEXT.__swift_as_ret`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_data`

```diff

-1241.1.7.1.3
-  __TEXT.__text: 0x26508
-  __TEXT.__auth_stubs: 0x1730
+1284.3.8.1.107
+  __TEXT.__text: 0x285a0
+  __TEXT.__auth_stubs: 0x1920
   __TEXT.__objc_stubs: 0x2dc0
-  __TEXT.__objc_methlist: 0xf24
-  __TEXT.__const: 0x8c8
-  __TEXT.__cstring: 0x17de
-  __TEXT.__objc_methname: 0x3c81
+  __TEXT.__objc_methlist: 0xf74
+  __TEXT.__const: 0xa68
+  __TEXT.__cstring: 0x1830
+  __TEXT.__objc_methname: 0x3da1
   __TEXT.__objc_classname: 0x2b1
-  __TEXT.__objc_methtype: 0xb62
+  __TEXT.__objc_methtype: 0xb82
   __TEXT.__gcc_except_tab: 0x1b0
   __TEXT.__oslogstring: 0xb9d
   __TEXT.__lldbsummaries: 0xf7
-  __TEXT.__swift5_typeref: 0x844
-  __TEXT.__constg_swiftt: 0x270
-  __TEXT.__swift5_reflstr: 0x2c2
-  __TEXT.__swift5_fieldmd: 0x224
+  __TEXT.__swift5_typeref: 0xbb2
+  __TEXT.__constg_swiftt: 0x2c0
+  __TEXT.__swift5_reflstr: 0x322
+  __TEXT.__swift5_fieldmd: 0x274
   __TEXT.__swift5_builtin: 0x14
-  __TEXT.__swift5_proto: 0x30
-  __TEXT.__swift5_types: 0x24
-  __TEXT.__swift5_assocty: 0x50
-  __TEXT.__swift5_capture: 0x1a4
+  __TEXT.__swift5_proto: 0x3c
+  __TEXT.__swift5_types: 0x28
+  __TEXT.__swift5_assocty: 0x80
+  __TEXT.__swift5_capture: 0x1d8
   __TEXT.__swift_as_entry: 0x1c
   __TEXT.__swift_as_cont: 0x3c
+  __TEXT.__swift5_protos: 0x4
   __TEXT.__swift_as_ret: 0x24
-  __TEXT.__unwind_info: 0x898
+  __TEXT.__unwind_info: 0x910
   __TEXT.__eh_frame: 0x92c
-  __DATA_CONST.__const: 0x1098
+  __DATA_CONST.__const: 0x1168
   __DATA_CONST.__cfstring: 0x6e0
   __DATA_CONST.__objc_classlist: 0x58
   __DATA_CONST.__objc_protolist: 0x58

   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x38
   __DATA_CONST.__objc_intobj: 0x30
-  __DATA_CONST.__auth_got: 0xba8
-  __DATA_CONST.__got: 0x498
-  __DATA_CONST.__auth_ptr: 0x358
-  __DATA.__objc_const: 0x1710
-  __DATA.__objc_selrefs: 0xfb8
+  __DATA_CONST.__auth_got: 0xca0
+  __DATA_CONST.__got: 0x4e8
+  __DATA_CONST.__auth_ptr: 0x440
+  __DATA.__objc_const: 0x1748
+  __DATA.__objc_selrefs: 0xff0
   __DATA.__objc_ivar: 0xcc
   __DATA.__objc_data: 0x540
-  __DATA.__data: 0x930
-  __DATA.__bss: 0x668
+  __DATA.__data: 0xa10
+  __DATA.__bss: 0x768
   __DATA.__common: 0x8
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/AVKit.framework/AVKit

   - /System/Library/PrivateFrameworks/MobileKeyBag.framework/MobileKeyBag
   - /System/Library/PrivateFrameworks/NetAppsUtilities.framework/NetAppsUtilities
   - /System/Library/PrivateFrameworks/NetAppsUtilitiesUI.framework/NetAppsUtilitiesUI
+  - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/swift/libswiftAVFoundation.dylib
   - /usr/lib/swift/libswiftAccelerate.dylib
-  - /usr/lib/swift/libswiftCallKit.dylib
   - /usr/lib/swift/libswiftCompression.dylib
   - /usr/lib/swift/libswiftCore.dylib
   - /usr/lib/swift/libswiftCoreAudio.dylib

   - /usr/lib/swift/libswiftCoreLocation.dylib
   - /usr/lib/swift/libswiftCoreMIDI.dylib
   - /usr/lib/swift/libswiftDispatch.dylib
+  - /usr/lib/swift/libswiftGLKit.dylib
   - /usr/lib/swift/libswiftIntents.dylib
   - /usr/lib/swift/libswiftMLCompute.dylib
   - /usr/lib/swift/libswiftMetal.dylib

   - /usr/lib/swift/libswiftOSLog.dylib
   - /usr/lib/swift/libswiftObjectiveC.dylib
   - /usr/lib/swift/libswiftQuartzCore.dylib
+  - /usr/lib/swift/libswiftSceneKit.dylib
   - /usr/lib/swift/libswiftSpatial.dylib
   - /usr/lib/swift/libswiftUniformTypeIdentifiers.dylib
   - /usr/lib/swift/libswiftXPC.dylib

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 664
-  Symbols:   334
-  CStrings:  960
+  Functions: 710
+  Symbols:   339
+  CStrings:  970
 
Symbols:
+ _MobileGestalt_get_current_device
+ _MobileGestalt_get_internalBuild
+ __swift_FORCE_LOAD_$_swiftGLKit
+ __swift_FORCE_LOAD_$_swiftSceneKit
+ _swift_conformsToProtocol2
+ _swift_coroFrameAlloc
- __swift_FORCE_LOAD_$_swiftCallKit
CStrings:
+ "Contradictory frame constraints specified."
+ "accessory:didUpdateMatterNodeID:"
+ "accessoryDidUpdateSupportsAppleTVSiriSettings:"
+ "accessoryDidUpdateSupportsRTAPATAudio:"
+ "accessoryDidUpdateSupportsRegulatoryErase:"
+ "accessoryDidUpdateSupportsSiriAI:"
+ "accessoryDidUpdateSupportsTopCapPlusAndMinus:"
+ "accessoryDidUpdateSupportsTopCapTouchAndHold:"
+ "exclamationmark.bubble"
+ "v32@0:8@\"HMAccessory\"16@\"NSNumber\"24"
```
