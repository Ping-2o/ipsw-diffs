## IOKitten

> `/System/Library/PrivateFrameworks/IOKitten.framework/IOKitten`

```diff

 500.2.0.0.0
-  __TEXT.__text: 0x506c
+  __TEXT.__text: 0x5064
   __TEXT.__objc_methlist: 0x7e0
   __TEXT.__const: 0x68
   __TEXT.__cstring: 0x8b7

   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: B5482091-5AC5-3951-9F23-A2630C2FF8AD
+  UUID: E0726B41-FCFF-3DB6-8E74-E7650D094F2E
   Functions: 198
   Symbols:   453
   CStrings:  56
Symbols:
+ _os_unfair_recursive_lock_lock
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ -[IOKInterestNotificationRef lock] : 12 -> 8
~ -[IOKMatchingNotificationRef lock] : 12 -> 8
```
