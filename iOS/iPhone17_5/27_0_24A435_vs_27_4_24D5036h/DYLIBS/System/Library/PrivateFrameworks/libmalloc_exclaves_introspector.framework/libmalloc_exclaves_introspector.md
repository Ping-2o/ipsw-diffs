## libmalloc_exclaves_introspector

> `/System/Library/PrivateFrameworks/libmalloc_exclaves_introspector.framework/libmalloc_exclaves_introspector`

```diff

-886.0.8.0.0
-  __TEXT.__text: 0x4528
+886.80.3.0.0
+  __TEXT.__text: 0x45ac
   __TEXT.__const: 0x7b
-  __TEXT.__cstring: 0x2191
+  __TEXT.__cstring: 0x218f
   __TEXT.__unwind_info: 0xf0
   __TEXT.__auth_stubs: 0x0
   __DATA_CONST.__const: 0x2a0

   __DATA.__bss: 0x11
   __DATA.__common: 0x4
   - /usr/lib/libSystem.B.dylib
-  UUID: 845D5B54-F6AA-339A-870B-CBB387FFC630
+  UUID: D0F1A275-73F4-320F-B934-5B3B977FB567
   Functions: 47
   Symbols:   96
   CStrings:  270
Functions:
~ _xzm_segment_group_segment_foreach_span : 452 -> 476
~ _xzm_print_task : 5092 -> 5120
~ __xzm_introspect_enumerate : 852 -> 868
~ ____xzm_introspect_enumerate_block_invoke : 516 -> 560
~ ___xzm_print_block_invoke_4 : 1464 -> 1484
CStrings:
+ "    \"buffer_len\": %u, \n"
+ "    \"max_len\": %u, \n"
+ "BUG IN LIBMALLOC: malloc assertion \"main_address\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc_frameworks/src/xzone_malloc/xzone_introspect.c:1033)"
+ "BUG IN LIBMALLOC: malloc assertion \"zone\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc_frameworks/src/xzone_malloc/xzone_introspect.c:1031)"
- "    \"buffer_len\": %llu, \n"
- "    \"max_len\": %llu, \n"
- "BUG IN LIBMALLOC: malloc assertion \"main_address\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc_frameworks/src/xzone_malloc/xzone_introspect.c:995)"
- "BUG IN LIBMALLOC: malloc assertion \"zone\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc_frameworks/src/xzone_malloc/xzone_introspect.c:993)"
```
