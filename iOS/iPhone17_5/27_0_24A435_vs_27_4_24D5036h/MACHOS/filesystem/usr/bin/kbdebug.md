## kbdebug

> `/usr/bin/kbdebug`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-9127.0.84.1.113
+9127.3.1.0.0
   __TEXT.__text: 0x9e0
   __TEXT.__auth_stubs: 0x210
   __TEXT.__objc_stubs: 0x200
-  __TEXT.__objc_methlist: 0x17c
+  __TEXT.__objc_methlist: 0x1a0
   __TEXT.__const: 0x8
-  __TEXT.__objc_methname: 0x3c7
+  __TEXT.__objc_methname: 0x418
   __TEXT.__cstring: 0x142
   __TEXT.__objc_classname: 0x2f
   __TEXT.__objc_methtype: 0x1bb

   __DATA_CONST.__objc_arrayobj: 0x18
   __DATA_CONST.__auth_got: 0x110
   __DATA_CONST.__got: 0x28
-  __DATA.__objc_const: 0x158
-  __DATA.__objc_selrefs: 0x108
+  __DATA.__objc_const: 0x168
+  __DATA.__objc_selrefs: 0x118
   __DATA.__objc_ivar: 0x8
   __DATA.__objc_data: 0x50
   __DATA.__data: 0x60

   - /System/Library/Frameworks/UIKit.framework/UIKit
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: B74ABE6E-52DC-3871-9FA6-A8E9515F4A3D
+  UUID: 32A8BDA5-1A0D-30D4-ABDE-D2A52307A8D7
   Functions: 23
   Symbols:   47
-  CStrings:  81
+  CStrings:  83
 
CStrings:
+ "queue_dismissKeyboardWithCompletion:"
+ "queue_resyncLastEventSource:withCompletion:"
```
