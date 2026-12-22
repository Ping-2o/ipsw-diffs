## caulk

> `/System/Library/PrivateFrameworks/caulk.framework/caulk`

```diff

 247.0.0.0.0
-  __TEXT.__text: 0x1f5fc
+  __TEXT.__text: 0x1f5f8
   __TEXT.__realtime: 0x1198
   __TEXT.__const: 0x48c0
   __TEXT.__gcc_except_tab: 0x1d60

   __DATA.__data: 0x10
   __DATA.__bss: 0x80
   __DATA.__common: 0x8
-  __DATA_DIRTY.__bss: 0xf58
+  __DATA_DIRTY.__bss: 0xf78
   __DATA_DIRTY.__common: 0x10
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 0EE091D0-A29C-333A-898E-64CB7E9F6F95
+  UUID: 5BC6E8F1-E44F-3C47-A909-1FC7C95A903A
   Functions: 1066
   Symbols:   2058
   CStrings:  210
Symbols:
+ _os_unfair_recursive_lock_lock
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ __ZN5caulk5allocL27init_realtime_safe_resourceEv : 1412 -> 1408
```
