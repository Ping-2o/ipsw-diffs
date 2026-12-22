## hangreporter

> `/usr/libexec/hangreporter`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-426.0.0.0.0
-  __TEXT.__text: 0x26120
-  __TEXT.__auth_stubs: 0xf20
-  __TEXT.__objc_stubs: 0x3480
-  __TEXT.__objc_methlist: 0x136c
-  __TEXT.__const: 0x2e0
-  __TEXT.__cstring: 0x431b
-  __TEXT.__oslogstring: 0x4d4f
+430.2.0.0.0
+  __TEXT.__text: 0x26c1c
+  __TEXT.__auth_stubs: 0xf30
+  __TEXT.__objc_stubs: 0x3460
+  __TEXT.__objc_methlist: 0x1384
+  __TEXT.__const: 0x2b0
+  __TEXT.__cstring: 0x43c4
+  __TEXT.__oslogstring: 0x4d97
   __TEXT.__objc_classname: 0x183
-  __TEXT.__objc_methname: 0x5c9a
+  __TEXT.__objc_methname: 0x5cef
   __TEXT.__objc_methtype: 0x8f8
-  __TEXT.__gcc_except_tab: 0xc94
-  __TEXT.__unwind_info: 0x600
-  __DATA_CONST.__const: 0x1680
-  __DATA_CONST.__cfstring: 0x5320
+  __TEXT.__gcc_except_tab: 0xcc4
+  __TEXT.__unwind_info: 0x618
+  __DATA_CONST.__const: 0x1710
+  __DATA_CONST.__cfstring: 0x53a0
   __DATA_CONST.__objc_classlist: 0x88
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x28

   __DATA_CONST.__objc_superrefs: 0x70
   __DATA_CONST.__objc_intobj: 0xc0
   __DATA_CONST.__objc_doubleobj: 0x20
-  __DATA_CONST.__auth_got: 0x7a0
+  __DATA_CONST.__auth_got: 0x7a8
   __DATA_CONST.__got: 0x2c8
   __DATA_CONST.__auth_ptr: 0x10
-  __DATA.__objc_const: 0x2eb8
-  __DATA.__objc_selrefs: 0x12a0
-  __DATA.__objc_ivar: 0x2e0
+  __DATA.__objc_const: 0x2ee8
+  __DATA.__objc_selrefs: 0x12a8
+  __DATA.__objc_ivar: 0x2e4
   __DATA.__objc_data: 0x550
   __DATA.__data: 0x758
   __DATA.__bss: 0x218

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libtailspin.dylib
   - /usr/lib/libz.1.dylib
-  UUID: 19027E6F-1FD5-3AC0-9214-611B3D7423F4
-  Functions: 757
-  Symbols:   334
-  CStrings:  2137
+  UUID: 3545D937-47FF-3418-83AC-922041CAE396
+  Functions: 767
+  Symbols:   335
+  CStrings:  2147
 
Symbols:
+ _objc_retain_x5
CStrings:
+ "Failed to open tailspin file %@ to write App Launch extended attributes"
+ "HangTracerSamplingPercentForSubHangs"
+ "SubHang Runloop Hang"
+ "Td,R,V_samplingPercentForSubHangs"
+ "_samplingPercentForSubHangs"
+ "allTaskingPrefNames"
+ "always_on_subhang"
+ "hangtracer.event_end"
+ "hangtracer.event_start"
+ "hangtracer.event_type"
+ "samplingPercentForSubHangs"
+ "v16@?0@?<v@?@\"NSString\"@\"NSString\">8"
+ "v24@?0@\"NSString\"8@\"NSString\"16"
+ "\xf0\xf0a!f!"
- "hangtracer.hang_end"
- "hangtracer.hang_start"
- "setDisplayKernelFrames:"
- "\xf0\xf0Q!f!"
```
