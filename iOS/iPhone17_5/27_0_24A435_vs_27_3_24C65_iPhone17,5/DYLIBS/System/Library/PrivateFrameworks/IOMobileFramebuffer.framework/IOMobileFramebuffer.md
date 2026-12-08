## IOMobileFramebuffer

> `/System/Library/PrivateFrameworks/IOMobileFramebuffer.framework/IOMobileFramebuffer`

```diff

-700.50.97.11.0
-  __TEXT.__text: 0x3b6dc
+700.51.12.3.0
+  __TEXT.__text: 0x3b794
   __TEXT.__gcc_except_tab: 0x240
   __TEXT.__const: 0x1b04
-  __TEXT.__cstring: 0x9786
-  __TEXT.__unwind_info: 0x938
+  __TEXT.__cstring: 0x9693
+  __TEXT.__unwind_info: 0x948
   __TEXT.__auth_stubs: 0x0
   __DATA_CONST.__const: 0xb8
   __DATA_CONST.__weak_got: 0x10

   - /System/Library/Frameworks/IOSurface.framework/IOSurface
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
-  Functions: 928
-  Symbols:   1100
-  CStrings:  955
+  Functions: 929
+  Symbols:   1101
+  CStrings:  951
 
Symbols:
+ _isServicingExternal
Functions:
~ _IOMobileFramebufferOpenByName : 1560 -> 1564
~ _IOMobileFramebufferOpen : 3696 -> 3716
~ _iomfb_match_callback : 1764 -> 1744
~ _virt_SwapEnd : 636 -> 640
~ _IOMobileFramebufferGetWirelessSurfaceWithOptions : 392 -> 400
~ _virt_SwapCancel : 268 -> 272
~ __ZN22DisplayDataBlockParser16set_ptuc_rr_lutsEv : 240 -> 276
+ _isServicingExternal
~ _kern_SwapSetPostBlendLayer : 372 -> 396
~ _kern_SwapSetPostBlendLayerEventWait : 112 -> 136
~ _kern_SwapSetPostBlendLayerEventSignalOnGlass : 64 -> 8
~ _kern_SwapSetPostBlendLayerEventSignal : 112 -> 136
~ _virt_CreateStatistics : 208 -> 216
CStrings:
+ "Parser e: failed to set PTUC TLS RR LUT dbv_nits=%d, attempt %u/%u\n"
- "%s - event=%p signalOnGlassValue=0x%llx\n"
- "%s - postBlendLayer=%d event=%p signalValue=0x%llx\n"
- "%s - postBlendLayer=%d event=%p waitValue=0x%llx\n"
- "IOReturn kern_SwapSetPostBlendLayerEventSignalOnGlass(IOMobileFramebufferRef, IOSurfaceSharedEventRef, uint64_t)"
- "Parser e: failed to set PTUC TLS RR LUT brightness %d\n"
```
