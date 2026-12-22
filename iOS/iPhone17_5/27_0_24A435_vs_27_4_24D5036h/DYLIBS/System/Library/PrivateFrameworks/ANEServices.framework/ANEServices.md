## ANEServices

> `/System/Library/PrivateFrameworks/ANEServices.framework/ANEServices`

```diff

-10.19.6.0.0
-  __TEXT.__text: 0x49800
+10.300.0.0.0
+  __TEXT.__text: 0x49f2c
   __TEXT.__objc_methlist: 0x38
-  __TEXT.__gcc_except_tab: 0x1964
-  __TEXT.__const: 0x279d
-  __TEXT.__oslogstring: 0x4d2b
-  __TEXT.__cstring: 0x538e
-  __TEXT.__unwind_info: 0x1438
+  __TEXT.__gcc_except_tab: 0x1974
+  __TEXT.__const: 0x2795
+  __TEXT.__oslogstring: 0x4e07
+  __TEXT.__cstring: 0x539b
+  __TEXT.__unwind_info: 0x1458
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__weak_got: 0x10
   __DATA_CONST.__objc_selrefs: 0x40
   __DATA_CONST.__got: 0x1e8
-  __AUTH_CONST.__const: 0x1eb0
+  __AUTH_CONST.__const: 0x1ed0
   __AUTH_CONST.__cfstring: 0xa0
   __AUTH_CONST.__objc_const: 0x90
   __AUTH_CONST.__weak_auth_got: 0xf8
   __AUTH_CONST.__auth_got: 0x6f8
-  __DATA.__data: 0x4c
+  __DATA.__data: 0x44
   __DATA.__bss: 0x18
   __DATA.__common: 0x8
   __DATA_DIRTY.__objc_data: 0x50
-  __DATA_DIRTY.__data: 0x28
+  __DATA_DIRTY.__data: 0x30
   __DATA_DIRTY.__bss: 0x20
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreVideo.framework/CoreVideo

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libz.1.dylib
-  UUID: 61E2AB90-C59E-377D-8650-09E2B31CCBCF
-  Functions: 1990
-  Symbols:   2435
-  CStrings:  883
+  UUID: 43C20B5E-2156-3ED0-87A3-01FD94C061E7
+  Functions: 2004
+  Symbols:   2441
+  CStrings:  890
 
Symbols:
+ _ZinAccessWithinResource
+ _ZinCheckedMulAddS64
+ __ZN3ANE14ANEDriverDebug31ANE_ShowSharedMemoryAllocationsEv
+ __ZN3ANE16ANEHWDeviceDebug26ANE_GetPerformanceCountersEP19ANEPerfCountersInfob
+ __ZN3ANE17uANEHWDeviceDebugD2Ev
+ __ZN3ANEL21ReleaseUANEUnitObjectEPK13__CFAllocatorPKv
+ __ZN3ANEL27UANEInstanceArrivedCallbackEPvj
- __ZN3ANE16ANEHWDeviceDebug31ANE_ShowSharedMemoryAllocationsEv
CStrings:
+ "%s: plane id %u out of range"
+ "Add immediate overflow: 0x%llx + %lld"
+ "Addition overflow: 0x%llx + 0x%llx"
+ "Found matching service: uANEHWDevice\n"
+ "Multiplication overflow: 0x%llx * 0x%llx"
+ "Subtraction underflow: 0x%llx - 0x%llx"
+ "uANEHWDevice"
```
