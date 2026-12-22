## IconFoundation

> `/System/Library/PrivateFrameworks/IconFoundation.framework/IconFoundation`

```diff

-792.102.0.0.0
-  __TEXT.__text: 0x39ba4
-  __TEXT.__objc_methlist: 0x3164
-  __TEXT.__cstring: 0x12d0e
+793.2.7.0.0
+  __TEXT.__text: 0x3a754
+  __TEXT.__objc_methlist: 0x321c
+  __TEXT.__cstring: 0x12cf8
   __TEXT.__const: 0x998
-  __TEXT.__oslogstring: 0xc46
+  __TEXT.__oslogstring: 0xcd3
   __TEXT.__gcc_except_tab: 0x108
   __TEXT.__constg_swiftt: 0x174
   __TEXT.__swift5_typeref: 0x48
   __TEXT.__swift5_fieldmd: 0xb0
   __TEXT.__swift5_types: 0x2c
-  __TEXT.__unwind_info: 0xf38
+  __TEXT.__unwind_info: 0xf58
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_catlist: 0x30
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1f40
-  __DATA_CONST.__objc_superrefs: 0x118
+  __DATA_CONST.__objc_selrefs: 0x1fa0
+  __DATA_CONST.__objc_superrefs: 0x120
   __DATA_CONST.__objc_arraydata: 0x18
-  __DATA_CONST.__got: 0x3d0
+  __DATA_CONST.__got: 0x3c8
   __AUTH_CONST.__const: 0x8c8
-  __AUTH_CONST.__cfstring: 0x1ba0
-  __AUTH_CONST.__objc_const: 0x4e08
+  __AUTH_CONST.__cfstring: 0x1b80
+  __AUTH_CONST.__objc_const: 0x4e78
   __AUTH_CONST.__objc_intobj: 0x18
   __AUTH_CONST.__objc_arrayobj: 0x48
   __AUTH_CONST.__auth_got: 0x8e8
-  __AUTH.__objc_data: 0x460
-  __DATA.__objc_ivar: 0x348
-  __DATA.__data: 0x2e8
+  __DATA.__objc_ivar: 0x350
+  __DATA.__data: 0xd8
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0x2d8
+  __DATA.__bss: 0x2e8
   __DATA.__common: 0x298
-  __DATA_DIRTY.__objc_data: 0xb40
-  __DATA_DIRTY.__data: 0x98
+  __DATA_DIRTY.__objc_data: 0xfa0
+  __DATA_DIRTY.__data: 0x2a8
   __DATA_DIRTY.__bss: 0x168
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 56271E39-6733-3621-93AE-D3822AF32442
-  Functions: 1548
-  Symbols:   2558
-  CStrings:  2892
+  UUID: 97EDE95C-3D7D-3961-941A-34CEB5E75870
+  Functions: 1562
+  Symbols:   2576
+  CStrings:  2891
 
Symbols:
+ +[IFBundle containedBundleWithURL:]
+ +[IFGraphicSymbolOverrides _parseItems]
+ +[IFGraphicSymbolOverrides sharedOverrides]
+ +[IFIconSpecification(Constructors) homeAccessoryAppIconSpecification]
+ -[IFBundle initWithURL:restrictingResourcesToBundle:]
+ -[IFBundle restrictsResourcesToBundle]
+ -[IFBundle setRestrictsResourcesToBundle:]
+ -[IFDeviceInfo _isForceHomeAccessoryDeviceEnabled]
+ -[IFDeviceInfo isHomeAccessoryDevice]
+ -[IFGraphicSymbolOverride hash]
+ -[IFGraphicSymbolOverride isEqual:]
+ -[IFGraphicSymbolOverrides flush]
+ -[IFGraphicSymbolOverrides init]
+ -[IFGraphicSymbolOverrides lock]
+ -[IFGraphicSymbolOverrides setLock:]
+ -[NSURL(IconFoundationAdditions) _IF_isContainedInDirectory:]
+ GCC_except_table42
+ _OBJC_IVAR_$_IFBundle._restrictsResourcesToBundle
+ _OBJC_IVAR_$_IFGraphicSymbolOverrides._lock
+ ___43+[IFGraphicSymbolOverrides sharedOverrides]_block_invoke
+ ___70+[IFIconSpecification(Constructors) homeAccessoryAppIconSpecification]_block_invoke
+ _homeAccessoryAppIconSpecification.iconSpecification
+ _homeAccessoryAppIconSpecification.onceToken
+ _sharedOverrides.onceToken
+ _sharedOverrides.shared
- +[IFGraphicSymbolOverrides overrides]
- -[IFGraphicSymbolOverrides setItems:]
- GCC_except_table40
- _OBJC_CLASS_$_NSCache
- ___37+[IFGraphicSymbolOverrides overrides]_block_invoke
- _overrides.cache
- _overrides.onceToken
CStrings:
+ "Failed to create cgImage from bitmap data. Data size: %lu, header size: %zu, expected bitmap size: %u, expected layer size: %u, store version: %u (expected %u), pixel size: %.0fx%.0f"
+ "force_home_accessory_device"
- "Failed to create cgImage from bitmap data"
- "_ReadFreeList: tring to read count of freelist table."
- "overrides"
```
