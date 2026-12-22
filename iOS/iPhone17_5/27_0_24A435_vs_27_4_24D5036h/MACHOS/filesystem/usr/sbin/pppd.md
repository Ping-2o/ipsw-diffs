## pppd

> `/usr/sbin/pppd`

### Sections with Same Size but Changed Content

- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-1031.0.0.0.4
-  __TEXT.__text: 0x2d3e8
+1046.0.0.0.0
+  __TEXT.__text: 0x2d3d8
   __TEXT.__auth_stubs: 0x10c0
   __TEXT.__const: 0x708
   __TEXT.__cstring: 0x8db7

   - /System/Library/Frameworks/SystemConfiguration.framework/SystemConfiguration
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libbsm.0.dylib
-  UUID: 7001D7B2-59B0-36C6-A757-85440482C84A
-  Functions: 627
-  Symbols:   944
+  UUID: 60A9A01C-39C6-3A65-BDF6-C0537CA27706
+  Functions: 626
+  Symbols:   943
   CStrings:  1434
 
Symbols:
- _options_from_user
Functions:
~ _main : 4476 -> 4468
- _options_for_tty
```
