## CoreIMS

> `/System/Library/PrivateFrameworks/CoreIMS.framework/CoreIMS`

```diff

-124.0.4.0.0
-  __TEXT.__text: 0x50594
-  __TEXT.__objc_methlist: 0x47f4
-  __TEXT.__const: 0x4ea0
-  __TEXT.__gcc_except_tab: 0x50a8
+124.60.1.0.0
+  __TEXT.__text: 0x506ec
+  __TEXT.__objc_methlist: 0x480c
+  __TEXT.__const: 0x4ec0
+  __TEXT.__gcc_except_tab: 0x50c8
   __TEXT.__cstring: 0x5dda
-  __TEXT.__oslogstring: 0x41c4
+  __TEXT.__oslogstring: 0x4235
   __TEXT.__ustring: 0x4
   __TEXT.__unwind_info: 0x1170
   __TEXT.__objc_stubs: 0x0

   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2250
+  __DATA_CONST.__objc_selrefs: 0x2258
   __DATA_CONST.__objc_classrefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x180
   __DATA_CONST.__objc_arraydata: 0x410

   - /usr/lib/libarchive.2.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 3D671B22-821D-3C7D-BDB6-0A9FEE5137EB
-  Functions: 1627
-  Symbols:   3076
-  CStrings:  992
+  UUID: 4B0FD6F4-F61E-39A6-BCFC-57EF7F77802E
+  Functions: 1629
+  Symbols:   3078
+  CStrings:  993
 
Symbols:
+ +[IMSRuntimeMaskRenderer minimumControlPointsForInterpolation:]
+ +[IMSTextureLoader pngDataStrippingICCPChunks:]
+ __OBJC_$_CLASS_METHODS_IMSRuntimeMaskRenderer
+ _pngDataStrippingICCPChunks:.kPNGSignature
- +[IMSTextureLoader pngDataStrippingICCPChunk:]
- _pngDataStrippingICCPChunk:.kPNGSignature
CStrings:
+ "IMSCGImageSourceCreationFailure: Malformed PNG chunk stream"
+ "[Mask] Mask Data is invalid, return full mask: interpolation %ld requires >= %lu control points (left %lu, right %lu)"
- "[Mask] Mask Data is invalid, return full mask: left %d, right %d"
```
