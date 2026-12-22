## SiriUICore

> `/System/Library/PrivateFrameworks/SiriUICore.framework/SiriUICore`

```diff

-3600.9.2.0.0
-  __TEXT.__text: 0x2b95c
-  __TEXT.__objc_methlist: 0x3448
-  __TEXT.__const: 0x7f172
-  __TEXT.__cstring: 0x87ea
-  __TEXT.__oslogstring: 0xd3d
+3610.1.1.0.0
+  __TEXT.__text: 0x2bcec
+  __TEXT.__objc_methlist: 0x3460
+  __TEXT.__const: 0x68982
+  __TEXT.__cstring: 0x886a
+  __TEXT.__oslogstring: 0xdbd
   __TEXT.__gcc_except_tab: 0x380
   __TEXT.__dlopen_cstrs: 0x5a
   __TEXT.__ustring: 0x14

   __TEXT.__swift5_typeref: 0x1c
   __TEXT.__swift5_fieldmd: 0x10
   __TEXT.__swift5_types: 0x4
-  __TEXT.__unwind_info: 0xc10
+  __TEXT.__unwind_info: 0xc18
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0x98
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x24e8
+  __DATA_CONST.__objc_selrefs: 0x2500
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x150
   __DATA_CONST.__objc_arraydata: 0xf0
   __DATA_CONST.__got: 0x508
   __AUTH_CONST.__const: 0x250
   __AUTH_CONST.__cfstring: 0x1720
-  __AUTH_CONST.__objc_const: 0x9650
+  __AUTH_CONST.__objc_const: 0x9690
   __AUTH_CONST.__objc_intobj: 0x108
   __AUTH_CONST.__objc_arrayobj: 0x108
   __AUTH_CONST.__objc_doubleobj: 0x70
-  __AUTH_CONST.__auth_got: 0x640
+  __AUTH_CONST.__auth_got: 0x648
   __AUTH.__objc_data: 0xec8
   __AUTH.__data: 0x28
-  __DATA.__objc_ivar: 0x74c
+  __DATA.__objc_ivar: 0x754
   __DATA.__data: 0x770
   __DATA.__bss: 0x110
   __DATA_DIRTY.__objc_data: 0x140

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 896EE575-0B88-3DDB-AB47-4CBCAC678449
-  Functions: 1151
-  Symbols:   2548
-  CStrings:  374
+  UUID: 037B15A7-F0E2-32C6-BCC3-56D7CECEB1B6
+  Functions: 1155
+  Symbols:   2553
+  CStrings:  377
 
Symbols:
+ -[SUICEdgeLightMaskMetalLayer _createRenderPipelineFromLibrary:archive:vert:frag:fragConstants:]
+ -[SUICEdgeLightMaskMetalLayer setCustomCornerRadii:]
+ -[SUICEdgeLightMaskMetalLayer setCustomCornerRadiiWithTopLeft:topRight:bottomLeft:bottomRight:width:]
+ GCC_except_table33
+ _AFIsWaffleiron
+ _OBJC_IVAR_$_SUICEdgeLightMaskMetalLayer._customCornerRadii
+ _OBJC_IVAR_$_SUICEdgeLightMaskMetalLayer._renderPipelinePerCorner
+ _OBJC_IVAR_$_SUICEdgeLightMaskMetalLayer._usePerCornerRadiiPipeline
+ _precalcSUICILNoise3DTextureASTC5x5
- -[SUICEdgeLightMaskMetalLayer _createRenderPipelineFromLibrary:archive:vert:frag:]
- GCC_except_table31
- _OBJC_IVAR_$_SUICEdgeLightMaskMetalLayer._customCornerRadius
- _precalcSUICILNoise3DTexture
Functions:
~ -[SUICEdgeLightMaskMetalLayer _loadMetalPipelines] : 540 -> 696
- -[SUICEdgeLightMaskMetalLayer _createRenderPipelineFromLibrary:archive:vert:frag:]
~ +[SUICIntelligentLightLayer createNoiseTextureWithDevice:commandQueue:] : 428 -> 496
~ -[SUICEdgeLightMaskMetalLayer _updateForUIIdiom] : 704 -> 852
~ -[SUICEdgeLightMaskMetalLayer _calculateCornerRadiusRatio] : 332 -> 356
~ -[SUICEdgeLightMaskMetalLayer _updateCustomCornerRadius] : 44 -> 72
~ -[SUICEdgeLightMaskMetalLayer _drawFrame:] : 1324 -> 1356
+ -[SUICEdgeLightMaskMetalLayer setCustomCornerRadii:]
+ -[SUICEdgeLightMaskMetalLayer setCustomCornerRadiiWithTopLeft:topRight:bottomLeft:bottomRight:width:]
+ -[SUICEdgeLightMaskMetalLayer _createRenderPipelineFromLibrary:archive:vert:frag:fragConstants:]
~ -[SUICEdgeLightMaskMetalLayer .cxx_destruct] : 324 -> 344
+ -[SUICEdgeLightMaskMetalLayer _createRenderPipelineFromLibrary:archive:vert:frag:fragConstants:].cold.1
~ -[SUICEdgeLightMaskMetalLayer _loadMetalPipelines].cold.2 : 96 -> 84
+ -[SUICIntelligentLightLayer _drawFrame:].cold.1
CStrings:
+ "!\"ASTC5x5 3D texture failed to allocate\""
+ "%s Failed to create compressed noise texture. Requires Apple3 GPU."
+ "%s Failed to specialize fragment %@ with constants, error %@"
+ "+[SUICIntelligentLightLayer createNoiseTextureWithDevice:commandQueue:]"
+ "-[SUICEdgeLightMaskMetalLayer _createRenderPipelineFromLibrary:archive:vert:frag:fragConstants:]"
- "\r\xf0\xf0\xf0\xf0\xc1"
- "-[SUICEdgeLightMaskMetalLayer _createRenderPipelineFromLibrary:archive:vert:frag:]"
```
