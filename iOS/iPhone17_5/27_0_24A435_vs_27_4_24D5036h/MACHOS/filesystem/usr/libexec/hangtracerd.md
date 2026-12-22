## hangtracerd

> `/usr/libexec/hangtracerd`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-426.0.0.0.0
-  __TEXT.__text: 0x36f48
-  __TEXT.__auth_stubs: 0xfa0
-  __TEXT.__objc_stubs: 0x5ca0
-  __TEXT.__objc_methlist: 0x289c
-  __TEXT.__const: 0x430
-  __TEXT.__cstring: 0x4da0
-  __TEXT.__objc_methname: 0x9c5b
+430.2.0.0.0
+  __TEXT.__text: 0x38ef0
+  __TEXT.__auth_stubs: 0xfd0
+  __TEXT.__objc_stubs: 0x5da0
+  __TEXT.__objc_methlist: 0x28b4
+  __TEXT.__const: 0x400
+  __TEXT.__cstring: 0x4ecc
+  __TEXT.__objc_methname: 0x9d55
   __TEXT.__objc_classname: 0x37d
-  __TEXT.__objc_methtype: 0x1355
-  __TEXT.__gcc_except_tab: 0x430
-  __TEXT.__oslogstring: 0x6779
-  __TEXT.__unwind_info: 0xbe0
-  __DATA_CONST.__const: 0x2238
-  __DATA_CONST.__cfstring: 0x6500
+  __TEXT.__objc_methtype: 0x1356
+  __TEXT.__gcc_except_tab: 0x450
+  __TEXT.__oslogstring: 0x6c9e
+  __TEXT.__unwind_info: 0xc20
+  __DATA_CONST.__const: 0x2350
+  __DATA_CONST.__cfstring: 0x66c0
   __DATA_CONST.__objc_classlist: 0x128
   __DATA_CONST.__objc_protolist: 0x58
   __DATA_CONST.__objc_imageinfo: 0x8

   __DATA_CONST.__objc_arraydata: 0x90
   __DATA_CONST.__objc_dictobj: 0x78
   __DATA_CONST.__objc_arrayobj: 0x18
-  __DATA_CONST.__auth_got: 0x7e0
+  __DATA_CONST.__auth_got: 0x7f8
   __DATA_CONST.__got: 0x490
   __DATA_CONST.__auth_ptr: 0x10
-  __DATA.__objc_const: 0x5af0
-  __DATA.__objc_selrefs: 0x1ef8
-  __DATA.__objc_ivar: 0x52c
+  __DATA.__objc_const: 0x5b40
+  __DATA.__objc_selrefs: 0x1f48
+  __DATA.__objc_ivar: 0x534
   __DATA.__objc_data: 0xb90
   __DATA.__data: 0x548
-  __DATA.__bss: 0x548
+  __DATA.__bss: 0x558
   __DATA.__common: 0x70
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libarchive.2.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libtailspin.dylib
-  UUID: 3E889EDF-A6B5-3217-9C51-5C587D27C9B3
-  Functions: 1386
-  Symbols:   402
-  CStrings:  3160
+  UUID: D841D3E8-EB05-3186-A0B3-8ACFA440E15E
+  Functions: 1412
+  Symbols:   405
+  CStrings:  3204
 
Symbols:
+ _NSStringFromRBSRole
+ ___exp10
+ _objc_retainAutoreleasedReturnValue
CStrings:
+ "%s: unable to resolve process path for pid %d, App launch request type"
+ ".."
+ "/"
+ "Display:%@ has no available modes (%lu modes total), dropping from display array: %@"
+ "Enumerating display:%@ of type:%ld"
+ "Failed to create state info JSON blob for hang (start %llu, end %llu, state info %@). Returning 0ms background duration."
+ "Failed to parse State info dictionary object from sorted array '%@', object is type of class '%@'"
+ "Failed to parse State info dictionary object of key '%@' from sorted array '%@', object is type of class '%@'"
+ "HANGTRACER_XPC_NAME_KEY for pid %d is missing or exceeds %d bytes; using fallback identifier"
+ "HANGTRACER_XPC_STATE_INFO_KEY data for pid %d is %zu bytes, expected exactly %zu; ignoring"
+ "HANGTRACER_XPC_USER_ACTION_DATA_KEY for pid %d is %zu bytes, exceeding limit of %d; ignoring"
+ "Hang %{public}@ detected: %.2fs (Siri AI in background CPU role with no visible UI, ignoring)"
+ "HangTracerSamplingPercentForSubHangs"
+ "Ignoring non-approved display:%@ due to type:%ld"
+ "Invalid timestamp(s) of class '%@' and '%@' found in dictionary during sorting."
+ "No states were present in the state info array before a hang occurred."
+ "Object in state info array is not a dictionary. Is kind of class %@"
+ "Refusing to create a HUDContext with no display to render to."
+ "SubHang Runloop Hang"
+ "Td,R,V_samplingPercentForSubHangs"
+ "The provided stateInfoArray '%@' only has state objects AFTER then end of the hang (%llu matu)."
+ "^{?=II[8{hangEvent=QQddAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ}"
+ "_samplingPercentForSubHangs"
+ "allTaskingPrefNames"
+ "arrayWithCapacity:"
+ "availableModes"
+ "com.apple.campo"
+ "com.apple.chrono.WidgetRenderer-"
+ "cpuRoleBreakdown"
+ "cpuRoleName"
+ "displayType"
+ "displays"
+ "endCPURole"
+ "intervalsInCPURole"
+ "isSiriAIProcess"
+ "lastObject"
+ "mutableCopy"
+ "numberWithUnsignedLong:"
+ "percentInCPURole"
+ "processPath is nil for App launch request type"
+ "samplingPercentForSubHangs"
+ "secondsSinceCPURoleTransitionBeforeHangStart"
+ "setValue:forKey:"
+ "startCPURole"
+ "timeInCPURole"
+ "unsignedCharValue"
+ "v32@?0@8@16^B24"
- "WidgetRenderer-Default"
- "^{?=II[8{hangEvent=QQdAiCCCC^{_opaque_pthread_t}Qi[64c][256c]B^?AQAQAQBB[10{HTRBStateInfo=QC}]AQ}][10{HTAssertionInfo=QQQQ[64c]B}]iQAQAQAQ}"
- "mainDisplay"
```
