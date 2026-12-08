## HangLogsDiagnosticExtension

> `/System/Library/PrivateFrameworks/HangTracer.framework/PlugIns/HangLogsDiagnosticExtension.appex/HangLogsDiagnosticExtension`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-426.0.0.0.0
-  __TEXT.__text: 0x14a88
-  __TEXT.__auth_stubs: 0xac0
+430.1.0.0.0
+  __TEXT.__text: 0x1507c
+  __TEXT.__auth_stubs: 0xad0
   __TEXT.__delay_helper: 0xdc
-  __TEXT.__objc_stubs: 0x1d20
-  __TEXT.__objc_methlist: 0xd2c
+  __TEXT.__objc_stubs: 0x1d80
+  __TEXT.__objc_methlist: 0xd34
   __TEXT.__const: 0x2b0
-  __TEXT.__cstring: 0x281c
-  __TEXT.__oslogstring: 0x2145
+  __TEXT.__cstring: 0x284c
+  __TEXT.__oslogstring: 0x2210
   __TEXT.__gcc_except_tab: 0x1cc
   __TEXT.__objc_classname: 0xde
-  __TEXT.__objc_methname: 0x46b9
+  __TEXT.__objc_methname: 0x46e2
   __TEXT.__objc_methtype: 0xa29
   __TEXT.__ustring: 0xe0
-  __TEXT.__unwind_info: 0x448
+  __TEXT.__unwind_info: 0x458
   __DATA_CONST.__const: 0xe48
-  __DATA_CONST.__cfstring: 0x2760
+  __DATA_CONST.__cfstring: 0x27a0
   __DATA_CONST.__objc_classlist: 0x50
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_superrefs: 0x20
   __DATA_CONST.__objc_intobj: 0x78
   __DATA_CONST.__objc_doubleobj: 0x10
-  __DATA_CONST.__auth_got: 0x570
-  __DATA_CONST.__got: 0x1d0
+  __DATA_CONST.__auth_got: 0x578
+  __DATA_CONST.__got: 0x1d8
   __DATA.__objc_const: 0x21c8
-  __DATA.__objc_selrefs: 0xcc0
+  __DATA.__objc_selrefs: 0xcd8
   __DATA.__objc_ivar: 0x22c
   __DATA.__objc_data: 0x320
   __DATA.__data: 0x204

   - /usr/lib/libapp_launch_measurement.dylib
   - /usr/lib/libarchive.2.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 484
-  Symbols:   504
-  CStrings:  1284
+  Functions: 490
+  Symbols:   510
+  CStrings:  1292
 
Symbols:
+ _CFPreferencesCopyMultiple
+ _HTDurationInBackgroundCPURolesFromSortedArray
+ _HTIsBackgroundCPURoleHang
+ _HTIsSiriAIBundleID
+ ___NSDictionary0__struct
+ _defaultsTextForDomain
CStrings:
+ "%@/defaults-%@.txt"
+ "Failed to create state info JSON blob for hang (start %llu, end %llu, state info %@). Returning 0ms background duration."
+ "Failed to write attachment text into %@ with error: %@"
+ "Hang detected: %.2fs (Siri AI in background CPU role with no visible UI, ignoring)"
+ "UUID"
+ "allTaskingPrefNames"
+ "com.apple.campo"
+ "defaults.txt"
+ "setDisplayName:"
- "Failed to write hang history log into %@ with error: %@"
```
