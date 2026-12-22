## PosterLegibilityKit

> `/System/Library/PrivateFrameworks/PosterLegibilityKit.framework/PosterLegibilityKit`

```diff

-355.0.8.0.0
-  __TEXT.__text: 0x236e0
+355.4.1.0.0
+  __TEXT.__text: 0x236c4
   __TEXT.__objc_methlist: 0x25f0
   __TEXT.__const: 0x340
   __TEXT.__cstring: 0x12ea

   __AUTH_CONST.__auth_got: 0x808
   __DATA.__objc_ivar: 0x334
   __DATA.__data: 0x608
-  __DATA.__bss: 0x148
+  __DATA.__bss: 0x138
   __DATA_DIRTY.__objc_data: 0xb90
-  __DATA_DIRTY.__bss: 0xb0
+  __DATA_DIRTY.__bss: 0xc0
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: CFA6262D-0693-3879-86EF-2FCF37F45561
+  UUID: D4125422-99B0-313B-8C6E-A2BA00177927
   Functions: 914
   Symbols:   1981
   CStrings:  302
Symbols:
+ _os_unfair_recursive_lock_lock
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ -[PLKCachedImageGenerator imageFutureForObject:persistenceOptions:context:] : 1016 -> 1012
~ -[PLKCachedImageGenerator cacheKeyFutureForObject:context:] : 1348 -> 1344
~ -[PLKCachedImageGenerator keyScheduler] : 112 -> 108
~ ___47-[PLKCachedImageGenerator _drainPendingPrewarm]_block_invoke_2 : 940 -> 936
~ ___47-[PLKCachedImageGenerator _drainPendingPrewarm]_block_invoke_3 : 312 -> 304
~ -[PLKCachedImageGenerator setKeyScheduler:] : 176 -> 172
```
