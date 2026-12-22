## ScreenReaderCore

> `/System/Library/PrivateFrameworks/ScreenReaderCore.framework/ScreenReaderCore`

```diff

-285.0.0.0.0
-  __TEXT.__text: 0x24fa0
-  __TEXT.__objc_methlist: 0x2afc
-  __TEXT.__cstring: 0x28f9
-  __TEXT.__const: 0x7b0
+285.0.20.0.0
+  __TEXT.__text: 0x25974
+  __TEXT.__objc_methlist: 0x2b0c
+  __TEXT.__cstring: 0x2a11
+  __TEXT.__const: 0x7a8
   __TEXT.__ustring: 0x2a
+  __TEXT.__oslogstring: 0x1aa
   __TEXT.__gcc_except_tab: 0x1d0
-  __TEXT.__oslogstring: 0x136
   __TEXT.__dlopen_cstrs: 0x4f
-  __TEXT.__unwind_info: 0xa40
+  __TEXT.__unwind_info: 0xa50
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_catlist: 0x90
   __DATA_CONST.__objc_protolist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1a18
+  __DATA_CONST.__objc_selrefs: 0x1a20
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x150
   __DATA_CONST.__objc_arraydata: 0x238
   __DATA_CONST.__got: 0x2d8
-  __AUTH_CONST.__const: 0x220
-  __AUTH_CONST.__cfstring: 0x4b40
-  __AUTH_CONST.__objc_const: 0x4300
+  __AUTH_CONST.__const: 0x240
+  __AUTH_CONST.__cfstring: 0x4cc0
+  __AUTH_CONST.__objc_const: 0x4340
   __AUTH_CONST.__objc_arrayobj: 0x48
   __AUTH_CONST.__objc_dictobj: 0x50
   __AUTH_CONST.__objc_intobj: 0x78
   __AUTH_CONST.__auth_got: 0x690
-  __DATA.__objc_ivar: 0x2cc
-  __DATA.__data: 0x2e8
+  __DATA.__objc_ivar: 0x2d4
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0x1f0
+  __DATA.__bss: 0x200
   __DATA.__common: 0x38
   __DATA_DIRTY.__objc_data: 0x1130
+  __DATA_DIRTY.__data: 0x2f0
   __DATA_DIRTY.__bss: 0x10
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libicucore.A.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 2DF2A00A-5596-39B4-87D5-7ED508767E7A
-  Functions: 942
-  Symbols:   2030
-  CStrings:  646
+  UUID: 8407E30A-8198-3903-B78A-783753BBF370
+  Functions: 947
+  Symbols:   2039
+  CStrings:  662
 
Symbols:
+ -[SCRCGestureFactory _classifyFourFingerScaleForEvent:pinchDistance:]
+ _OBJC_IVAR_$_SCRCGestureFactory._startFingerCentroid
+ _OBJC_IVAR_$_SCRCGestureFactory._startFingerSpread
+ _SCRCGestureLog
+ _SCRCGestureLog.Log
+ _SCRCGestureLog.onceToken
+ ___SCRCGestureLog_block_invoke
+ __getSpreadAndCentroidForEvent
+ _kSCRCConfigurationSidecarCommander
CStrings:
+ "Cancel Event"
+ "Ignoring cancel after lift, tap count: %lu, factory: %p"
+ "SCRCGesture"
+ "SCRSidecarCommander"
+ "Tap canceled: %@, tap count: %lu, fingers: %lu, factory: %p"
+ "_enterTrackingMode"
+ "fingers not related"
+ "horizontal flick"
+ "split fast track"
+ "split tap done"
+ "starting a split tap session"
+ "stolen by another gesture"
+ "unable to get finger information"
+ "vertical flick"
+ "wandered off pad and could not come back on"
+ "\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0F"
+ "\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xa1\xf0\xf0\xc3"
- "\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0\xf0q\xf0\xf0\xc3"
```
