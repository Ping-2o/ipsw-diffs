## WeatherPoster

> `/private/var/staged_system_apps/WeatherPosterApp.app/Extensions/WeatherPoster.appex/WeatherPoster`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_protos`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__swift5_entry`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__got`
- `__DATA.__objc_selrefs`

```diff

-1454.1.0.0.0
-  __TEXT.__text: 0x4ebdc
-  __TEXT.__auth_stubs: 0x2250
-  __TEXT.__objc_stubs: 0x17c0
-  __TEXT.__objc_methlist: 0xe60
-  __TEXT.__const: 0x25c0
-  __TEXT.__constg_swiftt: 0xd4c
-  __TEXT.__swift5_typeref: 0x106c
-  __TEXT.__swift5_builtin: 0xa0
-  __TEXT.__swift5_reflstr: 0xdd1
-  __TEXT.__swift5_fieldmd: 0xedc
-  __TEXT.__swift5_assocty: 0x1c8
-  __TEXT.__swift5_proto: 0x1c0
-  __TEXT.__swift5_types: 0xf0
-  __TEXT.__objc_classname: 0x600
-  __TEXT.__objc_methname: 0x3ded
-  __TEXT.__objc_methtype: 0x13d7
-  __TEXT.__cstring: 0xa20
+1526.0.0.0.0
+  __TEXT.__text: 0x47678
+  __TEXT.__auth_stubs: 0x20c0
+  __TEXT.__objc_stubs: 0x1760
+  __TEXT.__objc_methlist: 0xe80
+  __TEXT.__const: 0x28e0
+  __TEXT.__swift5_typeref: 0x105c
+  __TEXT.__constg_swiftt: 0xd98
+  __TEXT.__swift5_reflstr: 0xe21
+  __TEXT.__swift5_fieldmd: 0xf4c
+  __TEXT.__swift5_proto: 0x1e8
+  __TEXT.__swift5_types: 0x108
+  __TEXT.__cstring: 0x9e0
+  __TEXT.__oslogstring: 0x3052
+  __TEXT.__swift5_assocty: 0x1f8
   __TEXT.__swift5_protos: 0x24
-  __TEXT.__swift5_capture: 0xcbc
-  __TEXT.__oslogstring: 0x2ff5
+  __TEXT.__swift5_capture: 0x874
+  __TEXT.__objc_classname: 0x5d0
+  __TEXT.__objc_methname: 0x3e05
   __TEXT.__swift_as_entry: 0x28
   __TEXT.__swift_as_ret: 0x24
   __TEXT.__swift_as_cont: 0x24
+  __TEXT.__swift5_builtin: 0xa0
+  __TEXT.__objc_methtype: 0x1397
   __TEXT.__swift5_entry: 0x8
-  __TEXT.__unwind_info: 0x1118
-  __TEXT.__eh_frame: 0x968
-  __DATA_CONST.__const: 0x31f0
-  __DATA_CONST.__objc_classlist: 0xc8
+  __TEXT.__unwind_info: 0x10b8
+  __TEXT.__eh_frame: 0x830
+  __DATA_CONST.__const: 0x2980
+  __DATA_CONST.__objc_classlist: 0xc0
   __DATA_CONST.__objc_protolist: 0xf8
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x80
-  __DATA_CONST.__auth_got: 0x1130
+  __DATA_CONST.__auth_got: 0x1068
   __DATA_CONST.__got: 0x568
-  __DATA_CONST.__auth_ptr: 0x640
-  __DATA.__objc_const: 0x28b0
+  __DATA_CONST.__auth_ptr: 0x618
+  __DATA.__objc_const: 0x2708
   __DATA.__objc_selrefs: 0xcd8
-  __DATA.__objc_data: 0xaf8
-  __DATA.__data: 0x21d8
-  __DATA.__bss: 0x2f00
-  __DATA.__common: 0x218
+  __DATA.__objc_data: 0xaa8
+  __DATA.__data: 0x1e30
+  __DATA.__bss: 0x3900
+  __DATA.__common: 0x1f0
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: B5377C62-8CE8-3441-B1F3-AA3B7FCE4152
-  Functions: 1895
-  Symbols:   304
-  CStrings:  987
+  UUID: D8A9E03E-8DF6-3D70-BB76-E31BF3BFF234
+  Functions: 2000
+  Symbols:   306
+  CStrings:  983
 
Symbols:
+ _NSRunLoopCommonModes
+ _OBJC_CLASS_$_CADisplayLink
+ _OBJC_CLASS_$_NSRunLoop
+ _free
+ _swift_coroFrameAlloc
+ _swift_isaMask
- _OBJC_CLASS_$_NSFileCoordinator
- _OBJC_CLASS_$_UIScreen
- _OBJC_CLASS_$_UIUpdateLink
- _objc_release_x1
CStrings:
+ "Failed to create JPEG data when saving snapshot to disk for kind=%{public}s"
+ "Failed to create snapshot because the view has no size yet for kind=%{public}s"
+ "Initializing with data=%{public}s %s, location=%{private,mask.hash}s"
+ "No idiom on the poster's host view traits; falling back to the device idiom"
+ "Poster data changed to a transient error, and cached data is no longer usable - will update to show error; error=%{public}s, currentData=%{public}s %s"
+ "Poster data changed to a transient error, but cached data is recent - will continue to show existing data; error=%{public}s, currentData=%{public}s %s"
+ "Poster data changed to a transient error, but cached data is updatable - will update to show new time of day; error=%{public}s, currentData=%{public}s %s"
+ "Poster has data but no recent weather; model=%{public}s %s"
+ "Render was postponed because extended session was not granted; data=%{public}s %s, location=%{private,mask.hash}s"
+ "Rendering poster; data=%{public}s %s"
+ "Rotation animation did not finish within %{public}fs; completing it without further display link updates; toOrientation=%{public}s"
+ "Update task successfully fetched current weather for location=%{private,mask.hash}s; data=%{public}s %s"
+ "Updating looks to reflect latest data; data=%{public}s %s, location=%{private,mask.hash}s"
+ "Updating orientation change without animating because no display link was available; newOrientation=%{public}s"
+ "Updating to reflect the latest data; data=%{public}s %s, location=%{private,mask.hash}s, screen=%{public}s"
+ "addToRunLoop:forMode:"
+ "contextLinkingMode"
+ "currentRunLoop"
+ "delay"
+ "displayLink"
+ "displayLinkFired:"
+ "displayLinkWithTarget:selector:"
+ "displayScale"
+ "duration"
+ "hingeStateEventsRequested"
+ "rotationDisplayLinkProvider"
+ "setContextLinkingMode:"
+ "setHingeStateEventsRequested:"
+ "setPreferredFramesPerSecond:"
+ "unloaded"
- "Failed to create snapshot because URL could not be created for kind=%{public}s"
- "Failed to encode snapshot for kind=%{public}s"
- "File coordination failed for kind=%{public}s; error=%{public}s. Falling back to uncoordinated render."
- "Initializing with data=%{public}s, location=%{private,mask.hash}s"
- "Poster data changed to a transient error, and cached data is no longer usable - will update to show error; error=%{public}s, currentData=%{public}s"
- "Poster data changed to a transient error, but cached data is recent - will continue to show existing data; error=%{public}s, currentData=%{public}s"
- "Poster data changed to a transient error, but cached data is updatable - will update to show new time of day; error=%{public}s, currentData=%{public}s"
- "Poster has data but no recent weather; model=%{public}s"
- "Render was postponed because extended session was not granted; data=%{public}s, location=%{private,mask.hash}s"
- "Rendering poster; data=%{public}s"
- "Skipping showing mica because the poster should not show animation"
- "Snapshot for kind=%{public}s already rendered by concurrent process; reusing"
- "Update task successfully fetched current weather for location=%{private,mask.hash}s; data=%{public}s"
- "Updating looks to reflect latest data; data=%{public}s, location=%{private,mask.hash}s"
- "Updating to reflect the latest data; data=%{public}s, location=%{private,mask.hash}s, screen=%{public}s"
- "_TtC13WeatherPoster13MicaAnimation"
- "addActionWithHandler:"
- "coordinateWritingItemAtURL:options:error:byAccessor:"
- "displayStateProgress"
- "displayStateProgressEventsRequested"
- "isManagerRendering"
- "mainScreen"
- "micaView"
- "nativeBounds"
- "rotationUpdateLinkProvider"
- "scale"
- "setDisplayStateProgressEventsRequested:"
- "setEnabled:"
- "setPreferredFrameRateRange:"
- "speed"
- "updateLink"
- "updateLinkForView:"
- "v16@?0@\"NSURL\"8"
- "v24@?0@\"UIUpdateLink\"8@\"UIUpdateInfo\"16"
```
