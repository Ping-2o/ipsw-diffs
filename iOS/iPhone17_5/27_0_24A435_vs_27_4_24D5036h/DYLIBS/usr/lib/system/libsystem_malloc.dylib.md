## libsystem_malloc.dylib

> `/usr/lib/system/libsystem_malloc.dylib`

```diff

-886.0.8.0.0
-  __TEXT.__text: 0x43484
+886.80.3.0.0
+  __TEXT.__text: 0x4326c
   __TEXT.__const: 0x614
-  __TEXT.__cstring: 0xb5c5
+  __TEXT.__cstring: 0xb4f9
   __TEXT.__dof_magmalloc: 0x912
-  __TEXT.__unwind_info: 0xaf0
+  __TEXT.__unwind_info: 0xae8
   __TEXT.__eh_frame: 0x80
   __TEXT.__auth_stubs: 0x780
   __DATA_CONST.__const: 0xb90

   __AUTH.__v_zone: 0x4000
   __DATA.__data: 0xb8
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0x2114
+  __DATA.__bss: 0x211c
   __DATA.__common: 0x78
   __DATA_DIRTY.__data: 0x30
   __DATA_DIRTY.__bss: 0xc0

   - /usr/lib/system/libsystem_kernel.dylib
   - /usr/lib/system/libsystem_platform.dylib
   - /usr/lib/system/libsystem_pthread.dylib
-  UUID: 77F8A820-161C-35A7-A427-6F9840958C1F
-  Functions: 1101
-  Symbols:   1156
-  CStrings:  965
+  UUID: F655161D-A978-39BB-9E95-21808AFA7669
+  Functions: 1097
+  Symbols:   1162
+  CStrings:  969
 
Symbols:
+ ___mfm_block_mark_free
+ ___mfm_unlock
+ __xzm_fatal_pointer_was_not_allocated
+ __xzm_xzone_malloc_from_fresh_freelist_chunk
+ _malloc_fatal_pointer_was_not_allocated
+ _malloc_zone_free_definite_size
+ _memtag_validate_ptr
+ _mfm_validate_tag
- __xzm_free_abort
- _memtag_handle_mismatch
CStrings:
+ "    \"buffer_len\": %u, \n"
+ "    \"max_len\": %u, \n"
+ "*** error for object %p: %s\n"
+ "BUG IN CLIENT OF LIBMALLOC: pointer being freed is invalid or has mismatching MTE tag (probable double-free)"
+ "BUG IN LIBMALLOC: malloc assertion \"!(zone->xzz_memtag_config.enabled && zone->xzz_memtag_config.max_block_size > XZM_SMALL_BLOCK_SIZE_MAX)\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:982)"
+ "BUG IN LIBMALLOC: malloc assertion \"!chunk->xzc_bits.xzcb_preallocated\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:7534)"
+ "BUG IN LIBMALLOC: malloc assertion \"(chunk_capacity & 1) == 0 || chunk_padding != 0\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:8314)"
+ "BUG IN LIBMALLOC: malloc assertion \"allocation_front_count == 2\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:7858)"
+ "BUG IN LIBMALLOC: malloc assertion \"gxz.xz\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:7750)"
+ "BUG IN LIBMALLOC: malloc assertion \"main_address\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_introspect.c:1033)"
+ "BUG IN LIBMALLOC: malloc assertion \"prev_slot_value == slot_meta.xasa_value\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:2604)"
+ "BUG IN LIBMALLOC: malloc assertion \"retries < 10\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:7594)"
+ "BUG IN LIBMALLOC: malloc assertion \"success\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:2217)"
+ "BUG IN LIBMALLOC: malloc assertion \"success\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:5346)"
+ "BUG IN LIBMALLOC: malloc assertion \"zone\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_introspect.c:1031)"
+ "GRIDLegends"
+ "Invalid size %zu for ptr %p\n"
+ "MFM double free"
+ "free to already-freed small chunk (likely double-free)"
+ "free to empty or invalid freelist chunk (likely double-free)"
+ "invalid MFM address"
+ "invalid pointer tag (likely double-free)"
+ "not an allocated MFM block"
+ "pointer being freed was not allocated"
+ "small free list metadata inconsistency (bad next_msize)"
+ "small free list metadata inconsistency (previous_msize > index)"
+ "tiny free list metadata inconsistency (bad next_msize)"
- "    \"buffer_len\": %llu, \n"
- "    \"max_len\": %llu, \n"
- "*** error for object %p: pointer being freed was not allocated\n"
- "BUG IN CLIENT OF LIBMALLOC: MTE tag mismatch (probable double-free)"
- "BUG IN CLIENT OF LIBMALLOC: double free detected"
- "BUG IN CLIENT OF LIBMALLOC: free to empty or invalid chunk detected (likely double-free)"
- "BUG IN CLIENT OF LIBMALLOC: ignored previous invalid free due to MTE tag mismatch in soft mode (probable double-free)"
- "BUG IN CLIENT OF LIBMALLOC: invalid address"
- "BUG IN CLIENT OF LIBMALLOC: not an allocated block"
- "BUG IN CLIENT OF LIBMALLOC: pointer being freed was not allocated"
- "BUG IN CLIENT OF LIBMALLOC: pointer being freed was not valid"
- "BUG IN LIBMALLOC: malloc assertion \"!(zone->xzz_memtag_config.enabled && zone->xzz_memtag_config.max_block_size > XZM_SMALL_BLOCK_SIZE_MAX)\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:981)"
- "BUG IN LIBMALLOC: malloc assertion \"!chunk->xzc_bits.xzcb_preallocated\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:7524)"
- "BUG IN LIBMALLOC: malloc assertion \"(chunk_capacity & 1) == 0 || chunk_padding != 0\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:8293)"
- "BUG IN LIBMALLOC: malloc assertion \"allocation_front_count == 2\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:7834)"
- "BUG IN LIBMALLOC: malloc assertion \"gxz.xz\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:7726)"
- "BUG IN LIBMALLOC: malloc assertion \"main_address\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_introspect.c:995)"
- "BUG IN LIBMALLOC: malloc assertion \"old_size\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:6830)"
- "BUG IN LIBMALLOC: malloc assertion \"prev_slot_value == slot_meta.xasa_value\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:2584)"
- "BUG IN LIBMALLOC: malloc assertion \"retries < 10\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:7584)"
- "BUG IN LIBMALLOC: malloc assertion \"success\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:2197)"
- "BUG IN LIBMALLOC: malloc assertion \"success\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_malloc.c:5336)"
- "BUG IN LIBMALLOC: malloc assertion \"zone\" failed (/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/libmalloc/src/xzone_malloc/xzone_introspect.c:993)"
```
