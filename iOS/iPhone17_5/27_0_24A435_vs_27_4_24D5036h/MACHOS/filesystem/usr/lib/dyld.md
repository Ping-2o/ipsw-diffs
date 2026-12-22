## dyld

> `/usr/lib/dyld`

### Sections with Same Size but Changed Content

- `__DATA.__data`
- `__DATA_DIRTY.__all_image_info`

```diff

-27062.0.0.0.0
-  __TEXT.__text: 0x9eda4
-  __TEXT.__const: 0x1978
-  __TEXT.__cstring: 0x12573
-  __TEXT.__unwind_info: 0x35b0
-  __DATA_CONST.__const: 0x55f0
-  __AUTH_CONST.__const: 0x2758
+27300.0.0.0.0
+  __TEXT.__text: 0x9f584
+  __TEXT.__const: 0x19e8
+  __TEXT.__cstring: 0x126b7
+  __TEXT.__unwind_info: 0x35d8
+  __DATA_CONST.__const: 0x5668
+  __AUTH_CONST.__const: 0x2760
   __DATA.__data: 0x1c0
   __DATA.__crash_info: 0x148
   __DATA.__common: 0x8f0
   __DATA.__bss: 0x508
-  __DATA_DIRTY.__data: 0x6c
   __DATA_DIRTY.__all_image_info: 0x170
+  __DATA_DIRTY.__data: 0x64
   __DATA_DIRTY.__common: 0x1160
   __DATA_DIRTY.__bss: 0x1bc0
   __TPRO_CONST.__data: 0xe1
   __TPRO_CONST.__allocator: 0x20000
-  UUID: D3F59B02-EE07-371B-B091-3F150A078ED8
-  Functions: 3422
-  Symbols:   3272
-  CStrings:  2255
+  UUID: E7782112-EC06-320E-BA8D-1CE2F662F31E
+  Functions: 3432
+  Symbols:   3278
+  CStrings:  2262
 
Symbols:
+ __Z6sha256NSt3__14spanIKhLm18446744073709551615EEES2_NS0_IhLm32EEE
+ __ZN3lsl6VectorIN5dyld417InterposeTupleAllEE9push_backERKS2_
+ __ZN5dyld35ArrayIN5dyld417InterposeTupleAllEE9push_backERKS2_
+ __ZN5dyld44APIs28_dyld_with_active_atlas_PRIVEPvPFvS1_PKvmE
+ __ZNK15DyldSharedCache12inTPRORegionEPKv
+ __ZNK15DyldSharedCache17forEachTPRORegionEU13block_pointerFvPKvyyRbE
+ __ZNK5dyld412RuntimeState19fileAlreadyHasTokenEPKcNSt3__14spanIhLm18446744073709551615EEE
+ __ZNK5dyld46Loader6headerERKNS_12RuntimeStateE
+ __ZNK6mach_o5Image19maxAuthRebaseOffsetEv
+ __ZNK6mach_o6Header22parse_dylinker_commandERKNS0_15LoadCommandInfoEPNS_5ErrorE
+ __ZNK6mach_o6Policy34enforceAuthRebasesPointWithinImageEv
+ ____ZNK15DyldSharedCache12inTPRORegionEPKv_block_invoke
+ ____ZNK6mach_o5Image19maxAuthRebaseOffsetEv_block_invoke
- _OUTLINED_FUNCTION_38
- _OUTLINED_FUNCTION_41
- _OUTLINED_FUNCTION_42
- _OUTLINED_FUNCTION_44
- _OUTLINED_FUNCTION_45
- __ZNK5dyld412RuntimeState23fileAlreadyHasBootTokenEPKcRKN5dyld35ArrayIhEE
- __ZZ16get_xprr_versionvE19cached_xprr_version
CStrings:
+ "  cache dylib rooted, so also interposed cache binds to 0x%08lX with 0x%08lX\n"
+ "27300"
+ "@(#)VERSION:Darwin Ignition Sequence Version 1.0.0: Fri Dec  4 19:15:14 PST 2026; root:libignition-64~30901/libignition_core/RELEASE_ARM64E"
+ "Darwin Ignition Sequence Version 1.0.0: Fri Dec  4 19:15:14 PST 2026; root:libignition-64~30901/libignition_core/RELEASE_ARM64E"
+ "existing PrebuiltLoaderSet file not used because size, content hash, or boot-token differs\n"
+ "load command #%d %.*s name offset too small"
+ "load command #%d %.*s not a dylib load command"
+ "load command #%d %.*s path offset too small"
+ "load command #%d string start offset too small"
+ "rebase out of range"
+ "updating file attribute on existing PrebuiltLoaderSet file '%s'\n"
+ "v40@?0r^v8Q16Q24^B32"
- "27062"
- "@(#)VERSION:Darwin Ignition Sequence Version 1.0.0: Thu Aug 13 21:26:15 PDT 2026; root:libignition-64~19679/libignition_core/RELEASE_ARM64E"
- "Darwin Ignition Sequence Version 1.0.0: Thu Aug 13 21:26:15 PDT 2026; root:libignition-64~19679/libignition_core/RELEASE_ARM64E"
- "existing PrebuiltLoaderSet file not used because boot-token differs\n"
- "updating boot attribute on existing PrebuiltLoaderSet file '%s'\n"
```
