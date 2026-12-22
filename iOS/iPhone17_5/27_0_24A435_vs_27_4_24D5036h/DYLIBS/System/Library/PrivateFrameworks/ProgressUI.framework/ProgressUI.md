## ProgressUI

> `/System/Library/PrivateFrameworks/ProgressUI.framework/ProgressUI`

```diff

-2858.0.0.0.0
-  __TEXT.__text: 0x3470
-  __TEXT.__objc_methlist: 0x434
-  __TEXT.__const: 0x248
+2858.1.6.100.0
+  __TEXT.__text: 0x3ed4
+  __TEXT.__objc_methlist: 0x494
+  __TEXT.__const: 0x208
   __TEXT.__gcc_except_tab: 0xbc
-  __TEXT.__cstring: 0xa53
-  __TEXT.__unwind_info: 0x148
+  __TEXT.__cstring: 0xbf1
+  __TEXT.__unwind_info: 0x168
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_classlist: 0x18
   __DATA_CONST.__objc_protolist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x458
+  __DATA_CONST.__objc_selrefs: 0x4f0
   __DATA_CONST.__objc_superrefs: 0x8
-  __DATA_CONST.__got: 0x108
+  __DATA_CONST.__got: 0x110
   __AUTH_CONST.__const: 0x60
-  __AUTH_CONST.__cfstring: 0x6a0
-  __AUTH_CONST.__objc_const: 0xb30
+  __AUTH_CONST.__cfstring: 0x800
+  __AUTH_CONST.__objc_const: 0xb50
   __AUTH_CONST.__auth_got: 0x0
-  __DATA.__objc_ivar: 0x88
+  __DATA.__objc_ivar: 0x8c
   __DATA.__data: 0x160
   __DATA.__bss: 0x10
   __DATA_DIRTY.__objc_data: 0xf0

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: B4055CC3-DC9C-3F2E-8887-25C6DEDBC80F
-  Functions: 60
-  Symbols:   284
-  CStrings:  92
+  UUID: 058847FD-F8A6-3732-9966-A6135C5F14B4
+  Functions: 69
+  Symbols:   297
+  CStrings:  103
 
Symbols:
+ +[PUIProgressWindow _degreesFromDisplayOrientationString:]
+ +[PUIProgressWindow _errorDescriptionForTargetDisplayNotFound]
+ -[PUIEnvironment deviceTreeRotationForDisplay:]
+ -[PUIEnvironment displayWithUniqueId:]
+ -[PUIProgressWindow _initWithOptions:contextLevel:appearance:targetDisplayUniqueId:environment:]
+ -[PUIProgressWindow _isV68VMDevice]
+ -[PUIProgressWindow _mainDisplayNodeIndex]
+ -[PUIProgressWindow initWithOptions:contextLevel:appearance:targetDisplayUniqueId:]
+ GCC_except_table26
+ _OBJC_CLASS_$_NSString
+ _OBJC_IVAR_$_PUIProgressWindow._targetDisplay
+ __PUICopyDeviceTreeSInt32
+ _objc_retain_x23
+ _objc_retain_x25
+ _objc_retain_x4
- GCC_except_table20
- _objc_retain_x24
CStrings:
+ "%s:/product/display%lu"
+ "(none)"
+ "(null)"
+ "IODeviceTree"
+ "PUIProgressWindow found no display matching unique id %@; attached display unique ids: %@; falling back to main display"
+ "PUIProgressWindow ignoring unrecognized IORegistry boot rotation %@ from %@"
+ "PUIProgressWindow initWithOptions: %@ contextLevel: %@ appearance: %@ targetDisplayUniqueId: %@"
+ "PUIProgressWindow read boot rotation %@ from %@ (main display %@ id %u, %lu displays)"
+ "PUIProgressWindow target display %@ id %u rotation %@ (device tree %@, nativeOrientation %@)"
+ "display-rotation"
+ "rot180"
+ "rot270"
+ "rot90"
+ "target display not found"
- "IODeviceTree:/product/display1"
- "PUIProgressWindow ignoring unrecognized IORegistry boot rotation %@"
- "PUIProgressWindow initWithOptions: %@ contextLevel: %@ appearance: %@"
```
