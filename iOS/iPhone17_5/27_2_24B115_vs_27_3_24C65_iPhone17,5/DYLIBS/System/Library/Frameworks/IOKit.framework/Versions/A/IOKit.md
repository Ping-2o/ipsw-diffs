## IOKit

> `/System/Library/Frameworks/IOKit.framework/Versions/A/IOKit`

### Sections with Same Size but Changed Content

- `__TEXT.__cstring`

```diff

-100288.40.8.0.1
-  __TEXT.__text: 0xa352c
+100288.60.4.0.0
+  __TEXT.__text: 0xa3138
   __TEXT.__objc_methlist: 0x150
   __TEXT.__const: 0x104bc
-  __TEXT.__oslogstring: 0x58c8
+  __TEXT.__oslogstring: 0x590b
   __TEXT.__cstring: 0xbea3
   __TEXT.__unwind_info: 0x22b8
   __TEXT.__objc_stubs: 0x0

   - /usr/lib/libenergytrace.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  Functions: 3586
-  Symbols:   3969
-  CStrings:  2601
+  Functions: 3585
+  Symbols:   3970
+  CStrings:  2602
 
Symbols:
+ _IOHIDEventSystemConnectionGetCaller
+ _os_unfair_recursive_lock_lock
- _os_unfair_recursive_lock_lock_with_options
CStrings:
+ "0x%llx: Denied serial number read for unentitled client %{public}@"
+ "OSKEXT_BUILD_DATE 16:48:12 Nov 14 2026"
- "OSKEXT_BUILD_DATE 15:35:00 Oct  3 2026"
```
