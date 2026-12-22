## IPConfiguration

> `/System/Library/SystemConfiguration/IPConfiguration.bundle/IPConfiguration`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__data`

```diff

-557.0.0.0.0
-  __TEXT.__text: 0x5cda4
-  __TEXT.__auth_stubs: 0x10d0
-  __TEXT.__const: 0x308
-  __TEXT.__oslogstring: 0x623e
-  __TEXT.__cstring: 0x425e
-  __TEXT.__unwind_info: 0xc48
+557.80.2.0.0
+  __TEXT.__text: 0x5d1c0
+  __TEXT.__auth_stubs: 0x10f0
+  __TEXT.__const: 0x318
+  __TEXT.__oslogstring: 0x62c7
+  __TEXT.__cstring: 0x427d
+  __TEXT.__unwind_info: 0xc58
   __DATA_CONST.__const: 0x1db0
-  __DATA_CONST.__cfstring: 0x2b40
+  __DATA_CONST.__cfstring: 0x2b60
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__auth_got: 0x868
+  __DATA_CONST.__auth_got: 0x878
   __DATA_CONST.__got: 0x3b0
   __DATA_CONST.__auth_ptr: 0xf8
   __DATA.__data: 0x118

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libbsm.0.dylib
-  UUID: 3859C2D7-BB62-397F-B852-B06B388DDEF8
-  Functions: 1030
-  Symbols:   494
-  CStrings:  1744
+  UUID: 172EA0F8-7425-31BD-A9E7-8E8AF4529BCD
+  Functions: 1031
+  Symbols:   496
+  CStrings:  1749
 
Symbols:
+ _CFStringCreateWithSubstring
+ _CFStringFind
CStrings:
+ "%s(%s): router IP/hwaddr not valid"
+ "%s: ignoring PvD ID '%@' that isn't a valid hostname"
+ "."
+ "Ignoring PvD ID '%@' that isn't a valid hostname"
+ "service_router_set_all_valid"
```
