## com.apple.driver.AppleM2ScalerCSCDriver

> `com.apple.driver.AppleM2ScalerCSCDriver`

```diff

-200.62.4.0.0
-  __TEXT.__const: 0xc3090
-  __TEXT.__cstring: 0x2515b
-  __TEXT_EXEC.__text: 0x1407e8
-  __TEXT_EXEC.__auth_stubs: 0xbd0
+200.80.0.0.0
+  __TEXT.__const: 0xc31d0
+  __TEXT.__cstring: 0x259f3
+  __TEXT_EXEC.__text: 0x142cc8
+  __TEXT_EXEC.__auth_stubs: 0xbf0
   __DATA.__data: 0x22388
   __DATA.__common: 0x2738
   __DATA.__bss: 0x2134
   __DATA_CONST.__mod_init_func: 0x698
   __DATA_CONST.__mod_term_func: 0x670
-  __DATA_CONST.__const: 0x2abf0
+  __DATA_CONST.__const: 0x2ae30
   __DATA_CONST.__kalloc_type: 0x4e80
   __DATA_CONST.__kalloc_var: 0x13b0
-  __DATA_CONST.__auth_got: 0x5e8
-  __DATA_CONST.__got: 0xb0
+  __DATA_CONST.__auth_got: 0x5f8
+  __DATA_CONST.__got: 0xb8
   __DATA_CONST.__auth_ptr: 0x88
-  UUID: B3F5B8D1-1FC2-3438-94D8-FFF6C28B6027
-  Functions: 10262
+  UUID: D0FC7FA5-7AAF-3C66-8339-B4637567E1C1
+  Functions: 10338
   Symbols:   0
-  CStrings:  3704
+  CStrings:  3742
 
CStrings:
+ "\"[%s] \" \"Failed to load MsrCPU firmware %s: MSR%u scaler %u path=%s embedded=%u imem0=0x%08x apImg0=0x%08x bootProgress=%s(0x%08x) bootEntries=%u running=0x%08x ibootFw=%d ctrrLock=%u ctrrWrDis=%u\\n\" @%s:%d"
+ "%.4s"
+ "%s %s DMA stride %llu exceeds %u\n"
+ "%s %s dimension (%u) + offset (%u) > buffer (%u)\n"
+ "%s Plane %u tile-data offset %llu is outside the %llu byte surface\n"
+ "%s Plane %u tiled write extent %llu exceeds plane tile-data size %llu (stride %llu x %llu macroblock rows)\n"
+ "%s Plane %u tiled write extent %llu exceeds the %llu bytes available at offset %llu (pitch %llu x %llu macroblock rows, plane height %llu, macroblock %llux%llu)\n"
+ "%s no memory descriptor\n"
+ "%s pitch exceeds the %u byte DMA stride register: luma=%u chroma=%u alpha=%u\n"
+ "%s plane %d region offset 0x%llx + yOffset %lld rows exceeds plane limit 0x%llx / surface length 0x%llx\n"
+ "%s plane %d tile data offset 0x%llx (plane limit 0x%llx) or metadata offset 0x%llx/size 0x%llx exceeds surface length 0x%llx\n"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/IOSurfaceAccelerator_kexts/StatusDescriptorRingMSR29.cpp"
+ "121111121222121211111111111221221121121212212222"
+ "12111121221111111222"
+ "121111212211111112222"
+ "12111121221111111222222"
+ "1211112122111111122222211222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222"
+ "AP"
+ "Comm API outbound size %u exceeds max %zu\n"
+ "Comm API type %d in wrong slot %d (canonical %d)\n"
+ "GetDiag denied: diagnostics are debug-only\n"
+ "HCU API bad buffer: type=%s addr=%p len=%llu\n"
+ "HCU API entry header past end of buffer: headerEnd=%p bufferEnd=%p\n"
+ "HCU API entry too small: size=%u min=%zu type=%s\n"
+ "Histogram bin count (%ld) exceeds maximum (%d)"
+ "Interchange tile %ux%u is not a supported square tile size\n"
+ "Pix Format %s not supported for tiling\n"
+ "SDR loadWritePointer: out-of-range write pointer from FW (ptr_value=%u -> %zu bytes, fLength=%zu); ignoring\n"
+ "[%s][%s]bin %d phase 16 gain %d != %d (2*%d + COEFFX %#x), err %+d\n"
+ "[IOSA] Discarding needs-reset SD frame_id %u, no outstanding request\n"
+ "[MSRCPU] %s log ring out of bounds (offset=%08X, size=%08X); disabling\n"
+ "[MSRCPU] main log flush exceeded iteration cap; aborting\n"
+ "[MSRCPU] prof log flush exceeded iteration cap; aborting\n"
+ "arenaReturnPage"
+ "command %u in use but has no packet sequence (valid=%u)\n"
+ "command %u sequence list spans two requests (%p != %p)\n"
+ "deferring arena release during flush, queue length %u\n"
+ "for PG"
+ "for reset (postInit)"
+ "for reset (resetScaler)"
+ "iBoot"
+ "loadWritePointer"
+ "main"
+ "prof"
+ "received zero-size TransformSurfaceData\n"
+ "reclaimed %u PIODMA command(s), released %u MSR power ref(s), refCount now %u\n"
+ "reclaiming PIODMA command idx=%u tag=%u transformId=%d powerRefOutstanding=%d release=%d\n"
+ "setProperties denied: runtime properties are debug-only\n"
+ "still waiting on thread %d\n"
+ "validateBufferRegions"
- "\"[%s] \" \"Failed to load MsrCPU firmware for PG\\n\" @%s:%d"
- "\"[%s] \" \"Failed to load MsrCPU firmware for reset\\n\" @%s:%d"
- "%s Plane %u Size %llu cannot support a stride of %llu for macroblocks height %llu\n"
- "12111112122212121111111111122122112112112212222"
- "121111211111111222"
- "1211112111111112222"
- "121111211111111222222"
- "12111121111111122222211222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222"
- "HCU API bad entry header: headerEnd=%p bufferEnd=%p size=%u min=%zu type=%s\n"
- "Histogram bin count (%d) exceeds maximum (%d)"
- "command %d not valid!"
- "given size (%llu) doesn't match TransformSurfaceData's (%lu)\n"
```
