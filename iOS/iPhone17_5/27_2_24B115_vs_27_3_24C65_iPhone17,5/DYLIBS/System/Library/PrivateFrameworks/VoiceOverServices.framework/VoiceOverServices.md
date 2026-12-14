## VoiceOverServices

> `/System/Library/PrivateFrameworks/VoiceOverServices.framework/VoiceOverServices`

```diff

-3245.8.9.0.0
-  __TEXT.__text: 0x36a0c
-  __TEXT.__objc_methlist: 0x301c
+3245.8.25.0.0
+  __TEXT.__text: 0x378fc
+  __TEXT.__objc_methlist: 0x3084
   __TEXT.__dlopen_cstrs: 0xf0
   __TEXT.__const: 0x90
   __TEXT.__gcc_except_tab: 0x1b0
-  __TEXT.__cstring: 0x76c8
-  __TEXT.__oslogstring: 0x5a8
+  __TEXT.__cstring: 0x77c5
+  __TEXT.__oslogstring: 0x642
   __TEXT.__unwind_info: 0x788
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x668
+  __DATA_CONST.__const: 0x680
   __DATA_CONST.__objc_classlist: 0xe0
   __DATA_CONST.__objc_protolist: 0x48
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2278
+  __DATA_CONST.__objc_selrefs: 0x22c8
   __DATA_CONST.__objc_superrefs: 0xa8
-  __DATA_CONST.__objc_arraydata: 0x190
+  __DATA_CONST.__objc_arraydata: 0x1a8
   __DATA_CONST.__got: 0x2e8
-  __AUTH_CONST.__const: 0x3d00
-  __AUTH_CONST.__cfstring: 0x9340
-  __AUTH_CONST.__objc_const: 0x44e0
-  __AUTH_CONST.__objc_arrayobj: 0x150
+  __AUTH_CONST.__const: 0x3da0
+  __AUTH_CONST.__cfstring: 0x94a0
+  __AUTH_CONST.__objc_const: 0x4580
+  __AUTH_CONST.__objc_arrayobj: 0x168
   __AUTH_CONST.__objc_intobj: 0x150
   __AUTH_CONST.__auth_got: 0x0
-  __DATA.__objc_ivar: 0x134
-  __DATA.__data: 0xe78
-  __DATA.__bss: 0x9d0
+  __DATA.__objc_ivar: 0x13c
+  __DATA.__data: 0xe88
+  __DATA.__bss: 0xa10
   __DATA_DIRTY.__objc_data: 0x8c0
   __DATA_DIRTY.__bss: 0x1360
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/libAccessibility.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 1509
-  Symbols:   3390
-  CStrings:  1248
+  Functions: 1523
+  Symbols:   3417
+  CStrings:  1260
 
Symbols:
+ +[VOSCommand FileQuickRadar]
+ +[VOSGesture TwoFingerPinchIn]
+ +[VOSGesture TwoFingerPinchOut]
+ +[VOSSettingsHelper hintOptionFormatter]
+ -[VOSCommandProfile hasRemovedKeyChord:fromCommand:withResolver:]
+ -[_VOSProfileCommand removedKeyboardShortcuts]
+ -[_VOSProfileCommand removedQuickNavShortcuts]
+ -[_VOSProfileCommand setRemovedKeyboardShortcuts:]
+ -[_VOSProfileCommand setRemovedQuickNavShortcuts:]
+ GCC_except_table1295
+ GCC_except_table1364
+ GCC_except_table1372
+ GCC_except_table1493
+ GCC_except_table1499
+ GCC_except_table270
+ GCC_except_table272
+ GCC_except_table292
+ GCC_except_table304
+ GCC_except_table311
+ _FileQuickRadar._Command
+ _FileQuickRadar.onceToken
+ _OBJC_IVAR_$__VOSProfileCommand._removedKeyboardShortcuts
+ _OBJC_IVAR_$__VOSProfileCommand._removedQuickNavShortcuts
+ _TwoFingerPinchIn._Gesture
+ _TwoFingerPinchIn.onceToken
+ _TwoFingerPinchOut._Gesture
+ _TwoFingerPinchOut.onceToken
+ ___28+[VOSCommand FileQuickRadar]_block_invoke
+ ___30+[VOSGesture TwoFingerPinchIn]_block_invoke
+ ___31+[VOSGesture TwoFingerPinchOut]_block_invoke
+ ___40+[VOSSettingsHelper hintOptionFormatter]_block_invoke
+ ___40+[VOSSettingsHelper hintOptionFormatter]_block_invoke_2
+ _hintOptionFormatter.formatter
+ _hintOptionFormatter.onceToken
+ _kVOTEventCommandActionButtonItemRecognition
+ _kVOTEventCommandFileQuickRadar
+ _objc_retainAutoreleasedReturnValue
- GCC_except_table1285
- GCC_except_table1351
- GCC_except_table1359
- GCC_except_table1479
- GCC_except_table1485
- GCC_except_table266
- GCC_except_table268
- GCC_except_table288
- GCC_except_table300
- GCC_except_table307
CStrings:
+ "File Quick Radar"
+ "FileQuickRadar"
+ "HINTS_OPTION_ALWAYS"
+ "HINTS_OPTION_NEVER"
+ "HINTS_OPTION_NON_STANDARD"
+ "Removing gesture %@ from internal-only command %@ before assigning it to %@"
+ "Removing key chord %@ from internal-only command %@ before assigning it to %@"
+ "TwoFingerPinchIn"
+ "TwoFingerPinchOut"
+ "VOTEventCommandActionButtonItemRecognition"
+ "VOTEventCommandFileQuickRadar"
+ "removedKeyboardShortcuts"
+ "removedQuickNavShortcuts"
- "Q"
```
