## apfs.util

> `/System/Library/Filesystems/apfs.fs/apfs.util`

### Sections with Same Size but Changed Content

- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__got`
- `__DATA.__data`

```diff

-3288.2.1.0.0
-  __TEXT.__text: 0x2f58
-  __TEXT.__auth_stubs: 0x330
-  __TEXT.__cstring: 0x1c29
+3288.80.7.0.0
+  __TEXT.__text: 0x2fe4
+  __TEXT.__auth_stubs: 0x340
+  __TEXT.__cstring: 0x1c44
   __TEXT.__const: 0x40
   __TEXT.__unwind_info: 0xc8
   __DATA_CONST.__const: 0x68
-  __DATA_CONST.__cfstring: 0x20
-  __DATA_CONST.__auth_got: 0x198
+  __DATA_CONST.__cfstring: 0x60
+  __DATA_CONST.__auth_got: 0x1a0
   __DATA_CONST.__got: 0x30
   __DATA.__data: 0xc
   __DATA.__bss: 0x4

   - /System/Library/PrivateFrameworks/APFS.framework/APFS
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libutil.dylib
-  UUID: CBC3B65C-1AE6-3D1D-BB6E-5F9321D4FAE5
-  Functions: 45
-  Symbols:   60
-  CStrings:  180
+  UUID: 1F4F86B2-2E8B-365B-8E4F-710BF3D76354
+  Functions: 46
+  Symbols:   61
+  CStrings:  182
 
Symbols:
+ _CFEqual
Functions:
~ sub_100001a98 : 124 -> 140
+ sub_100001b24
CStrings:
+ "IOMatchCategory"
+ "mount_apfs"
```
