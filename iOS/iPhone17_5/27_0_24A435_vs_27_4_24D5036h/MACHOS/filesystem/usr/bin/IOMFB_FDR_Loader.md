## IOMFB_FDR_Loader

> `/usr/bin/IOMFB_FDR_Loader`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`

```diff

-700.50.97.11.0
-  __TEXT.__text: 0x34b08
-  __TEXT.__auth_stubs: 0x720
-  __TEXT.__gcc_except_tab: 0x3e0
+700.52.2.0.0
+  __TEXT.__text: 0x351a4
+  __TEXT.__auth_stubs: 0x740
+  __TEXT.__gcc_except_tab: 0x4c4
   __TEXT.__const: 0x1c00
-  __TEXT.__cstring: 0x8fa2
-  __TEXT.__unwind_info: 0x5f0
-  __DATA_CONST.__const: 0x2b40
+  __TEXT.__cstring: 0x9241
+  __TEXT.__unwind_info: 0x660
+  __DATA_CONST.__const: 0x2cb0
   __DATA_CONST.__cfstring: 0x4a0
-  __DATA_CONST.__auth_got: 0x398
+  __DATA_CONST.__auth_got: 0x3a8
   __DATA_CONST.__got: 0xc8
   __DATA_CONST.__auth_ptr: 0x8
   __DATA.__common: 0x1c0c0

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
-  UUID: FB16C667-1AD8-37BA-A97E-2B63EBEE0CF8
-  Functions: 531
-  Symbols:   145
-  CStrings:  1078
+  UUID: 7973B3E6-8D7D-35B5-8161-D67EC52151E6
+  Functions: 541
+  Symbols:   147
+  CStrings:  1095
 
Symbols:
+ _mmap
+ _munmap
CStrings:
+ "%s: unsupported LLC clut_version %u lut_version %u"
+ "J490"
+ "J491"
+ "J510"
+ "J511"
+ "Parser SetBlock failed with ret=0x%x, pbt=%d, data=%p, block_size=%u, indexes=%p, nindex=%u"
+ "Parser e: cannot allocate IOMFBACSSALSRescaleV1"
+ "Parser e: cannot allocate IOMFBACSSALSRescaleV1\n"
+ "Parser e: cannot allocate IOMFBALSSEMConfig"
+ "Parser e: cannot allocate IOMFBALSSEMConfig\n"
+ "Parser e: failed to allocate aligned ELVS LUT copy temperature %d"
+ "Parser e: failed to allocate aligned IRDC device data copy"
+ "Parser e: failed to allocate aligned IRDC vendor data copy"
+ "Parser e: failed to allocate aligned PTUC TLS LUT copy brightness %d"
+ "Parser e: failed to allocate aligned PTUC TLS RR LUT copy dbv_nits=%d"
+ "Parser e: failed to set IRDC data"
+ "Parser e: failed to set PTUC TLS RR LUT dbv_nits=%d"
+ "llc_dnit_ptr"
+ "llc_node_sampling_ptr"
+ "llc_set_table_ptr"
+ "llc_set_table_size"
- "Parser SetBlock failed with 0x%x"
- "Parser e: failed to set IRDC data "
- "Parser e: failed to set IRDC data \n"
- "Parser e: failed to set PTUC TLS RR LUT brightness %d\n"
```
