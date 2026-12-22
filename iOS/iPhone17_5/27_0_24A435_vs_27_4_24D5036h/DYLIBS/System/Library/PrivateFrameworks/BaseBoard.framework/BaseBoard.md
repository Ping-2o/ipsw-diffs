## BaseBoard

> `/System/Library/PrivateFrameworks/BaseBoard.framework/BaseBoard`

```diff

-827.0.0.0.0
-  __TEXT.__text: 0xa1bbc
+827.2.3.200.0
+  __TEXT.__text: 0xa1bac
   __TEXT.__objc_methlist: 0x713c
-  __TEXT.__const: 0x308
+  __TEXT.__const: 0x310
   __TEXT.__dlopen_cstrs: 0xe8
   __TEXT.__gcc_except_tab: 0x1105c
   __TEXT.__cstring: 0x8f0e

   __AUTH_CONST.__objc_intobj: 0x108
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__auth_got: 0x10a8
-  __AUTH.__objc_data: 0x1360
+  __AUTH.__objc_data: 0x1338
   __DATA.__objc_ivar: 0x86c
-  __DATA.__data: 0x1168
+  __DATA.__data: 0x1164
   __DATA.__crash_info: 0x148
   __DATA.__common: 0x40
-  __DATA.__bss: 0x48
+  __DATA.__bss: 0x40
   __DATA_DIRTY.__objc_ivar: 0x8
-  __DATA_DIRTY.__objc_data: 0x17c0
+  __DATA_DIRTY.__objc_data: 0x17e8
   __DATA_DIRTY.__data: 0x88
-  __DATA_DIRTY.__bss: 0x4c0
+  __DATA_DIRTY.__bss: 0x4c8
   __DATA_DIRTY.__common: 0x30
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libicucore.A.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
-  UUID: A276669D-C54D-3FF7-A075-5FCECCEDD048
+  UUID: 0CE1B795-C294-3248-9390-70209BDC25F5
   Functions: 3039
   Symbols:   5964
   CStrings:  1594
Symbols:
+ _os_unfair_recursive_lock_lock
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ -[_BSCompoundAssertionAcquisitionReference invalidate] : 976 -> 972
~ -[BSCompoundAssertion acquireForReason:withContext:] : 1356 -> 1352
~ -[BSCompoundAssertion dealloc] : 440 -> 436
~ -[BSCompoundAssertion invalidate] : 120 -> 116
```
