## CollectionViewCore

> `/System/Library/PrivateFrameworks/CollectionViewCore.framework/CollectionViewCore`

```diff

-9127.0.84.1.116
-  __TEXT.__text: 0x14338
-  __TEXT.__objc_methlist: 0x1d34
+9127.3.1.101.0
+  __TEXT.__text: 0x14b6c
+  __TEXT.__objc_methlist: 0x1d8c
   __TEXT.__const: 0x120
   __TEXT.__gcc_except_tab: 0x5e4
-  __TEXT.__cstring: 0x3348
+  __TEXT.__cstring: 0x3424
   __TEXT.__oslogstring: 0xe1c
-  __TEXT.__unwind_info: 0x768
+  __TEXT.__unwind_info: 0x788
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x310
+  __DATA_CONST.__const: 0x2f0
   __DATA_CONST.__objc_classlist: 0x98
   __DATA_CONST.__objc_protolist: 0x30
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xeb0
+  __DATA_CONST.__objc_selrefs: 0xec8
   __DATA_CONST.__objc_superrefs: 0x90
   __DATA_CONST.__got: 0x138
   __AUTH_CONST.__const: 0x80
-  __AUTH_CONST.__cfstring: 0x1880
+  __AUTH_CONST.__cfstring: 0x18c0
   __AUTH_CONST.__objc_const: 0x2850
   __AUTH_CONST.__weak_auth_got: 0x10
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x50
   __DATA.__objc_ivar: 0x1a0
   __DATA.__data: 0x240
-  __DATA_DIRTY.__objc_data: 0x5a0
+  __DATA_DIRTY.__objc_data: 0x5f0
   __DATA_DIRTY.__bss: 0x80
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: AF965ABD-E330-38E7-8EF0-F17A744B9884
-  Functions: 599
-  Symbols:   1054
-  CStrings:  236
+  UUID: 1EAD1A56-CA03-3F9A-8F22-A386D4D7E278
+  Functions: 606
+  Symbols:   1060
+  CStrings:  238
 
Symbols:
+ -[NSCollectionLayoutDimension _adaptedToRegion]
+ -[NSCollectionLayoutDimension _containerSizeDependentAxes]
+ -[NSCollectionLayoutDimension _resolveWithContainer:displayScale:ignoringInsets:]
+ -[NSCollectionLayoutGroup _adaptedToRegion]
+ -[NSCollectionLayoutItem _adaptedToRegion]
+ -[NSCollectionLayoutSection _adaptToRegion]
+ -[NSCollectionLayoutSection _axisForSwipeActionsBeginningOutsideItemFrame]
+ -[NSCollectionLayoutSize _adaptedToRegion]
+ GCC_except_table118
+ GCC_except_table125
+ __UICollectionLayoutItemSizeSemanticDescription
+ ___81-[NSCollectionLayoutDimension _resolveWithContainer:displayScale:ignoringInsets:]_block_invoke
- -[NSCollectionLayoutSection _alignedContentMarginGivenMargin:]
- GCC_except_table116
- GCC_except_table123
- ___81-[NSCollectionLayoutSize _effectiveSizeForContainer:displayScale:ignoringInsets:]_block_invoke
- ___81-[NSCollectionLayoutSize _effectiveSizeForContainer:displayScale:ignoringInsets:]_block_invoke_2
- ___block_descriptor_80_e8_32s40s_e11_d24?0d8q16lu48l8s32l8s40l8
CStrings:
+ "-[NSCollectionLayoutDimension _containerSizeDependentAxes]"
+ "-[NSCollectionLayoutDimension _resolveWithContainer:displayScale:ignoringInsets:]"
+ ".adaptive"
+ "Dimensions with the adaptive semantic must provide their own implementation of %s"
+ "Unhandled dimensionSemantic %d"
- "1`"
- "Unhandled dimensionSemantic."
- "d24@?0d8q16"
```
