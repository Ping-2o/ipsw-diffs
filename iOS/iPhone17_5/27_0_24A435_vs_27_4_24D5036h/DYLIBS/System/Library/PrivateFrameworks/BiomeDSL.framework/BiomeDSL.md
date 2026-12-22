## BiomeDSL

> `/System/Library/PrivateFrameworks/BiomeDSL.framework/BiomeDSL`

```diff

-250.0.0.3.0
-  __TEXT.__text: 0xe358
+259.7.0.1.0
+  __TEXT.__text: 0xe344
   __TEXT.__objc_methlist: 0x154c
   __TEXT.__const: 0x78
   __TEXT.__cstring: 0xc28

   __AUTH_CONST.__objc_const: 0x2f58
   __AUTH_CONST.__objc_arrayobj: 0x60
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x50
   __DATA.__objc_ivar: 0x104
   __DATA.__data: 0x540
   __DATA.__bss: 0x18
-  __DATA_DIRTY.__objc_data: 0x9b0
+  __DATA_DIRTY.__objc_data: 0xa00
   __DATA_DIRTY.__bss: 0x18
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /System/Library/PrivateFrameworks/SoftLinking.framework/SoftLinking
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: D3D2233E-E4B8-39B9-BDDD-DB094034EA06
+  UUID: ED04F044-D042-3127-A707-DFBE6D256762
   Functions: 467
   Symbols:   932
   CStrings:  220
Symbols:
+ -[_BMDSLStatePublisher validateBookmarkValue:]
+ _os_unfair_recursive_lock_lock
- -[_BMDSLStatePublisher validateBookmark:]
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ ___40-[BMDSLSubscribeOn startWithSubscriber:]_block_invoke : 156 -> 152
~ -[BMDSLSubscribeOn nextEvent] : 128 -> 124
~ -[BMDSLSubscribeOn completed] : 88 -> 84
~ -[BMDSLSubscribeOn cancel] : 112 -> 108
~ -[BMDSLSubscribeOn reset] : 132 -> 128
```
