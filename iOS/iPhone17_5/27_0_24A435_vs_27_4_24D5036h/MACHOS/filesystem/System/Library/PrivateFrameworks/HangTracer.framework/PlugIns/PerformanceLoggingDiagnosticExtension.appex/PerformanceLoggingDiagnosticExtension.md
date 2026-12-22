## PerformanceLoggingDiagnosticExtension

> `/System/Library/PrivateFrameworks/HangTracer.framework/PlugIns/PerformanceLoggingDiagnosticExtension.appex/PerformanceLoggingDiagnosticExtension`

### Sections with Same Size but Changed Content

- `__TEXT.__unwind_info`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__got`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-426.0.0.0.0
-  __TEXT.__text: 0x81e4
-  __TEXT.__auth_stubs: 0x540
+430.2.0.0.0
+  __TEXT.__text: 0x8280
+  __TEXT.__auth_stubs: 0x550
   __TEXT.__objc_stubs: 0xb60
-  __TEXT.__objc_methlist: 0x8cc
-  __TEXT.__const: 0x1e0
-  __TEXT.__cstring: 0x12c9
+  __TEXT.__objc_methlist: 0x8e4
+  __TEXT.__const: 0x1b0
+  __TEXT.__cstring: 0x12ee
   __TEXT.__gcc_except_tab: 0x18
   __TEXT.__oslogstring: 0xba0
-  __TEXT.__objc_methname: 0x34d4
+  __TEXT.__objc_methname: 0x3541
   __TEXT.__objc_classname: 0x67
   __TEXT.__objc_methtype: 0x641
   __TEXT.__unwind_info: 0x190
-  __DATA_CONST.__const: 0x560
-  __DATA_CONST.__cfstring: 0x1460
+  __DATA_CONST.__const: 0x568
+  __DATA_CONST.__cfstring: 0x1480
   __DATA_CONST.__objc_classlist: 0x20
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_superrefs: 0x8
   __DATA_CONST.__objc_intobj: 0x60
   __DATA_CONST.__objc_arraydata: 0x60
   __DATA_CONST.__objc_dictobj: 0x78
-  __DATA_CONST.__auth_got: 0x2b0
+  __DATA_CONST.__auth_got: 0x2b8
   __DATA_CONST.__got: 0x100
-  __DATA.__objc_const: 0x17e0
-  __DATA.__objc_selrefs: 0x788
-  __DATA.__objc_ivar: 0x1c8
+  __DATA.__objc_const: 0x1810
+  __DATA.__objc_selrefs: 0x798
+  __DATA.__objc_ivar: 0x1cc
   __DATA.__objc_data: 0x140
   __DATA.__data: 0x30
   __DATA.__bss: 0x79

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsysdiagnose.dylib
   - /usr/lib/libtailspin.dylib
-  UUID: B25BC39B-4673-37F9-ABF4-D587EB06A8D5
-  Functions: 250
-  Symbols:   273
-  CStrings:  755
+  UUID: 66D3E099-073D-34A3-B920-A0F8CF1D671C
+  Functions: 252
+  Symbols:   275
+  CStrings:  760
 
Symbols:
+ _kHTPrefsSamplingPercentForSubHangs
+ _objc_opt_new
Functions:
~ sub_100002d2c : 7684 -> 7716
+ sub_100004b50
+ sub_100006030
CStrings:
+ "HangTracerSamplingPercentForSubHangs"
+ "Td,R,V_samplingPercentForSubHangs"
+ "_samplingPercentForSubHangs"
+ "allTaskingPrefNames"
+ "samplingPercentForSubHangs"
+ "\xf0\xf0a!f!"
- "\xf0\xf0Q!f!"
```
