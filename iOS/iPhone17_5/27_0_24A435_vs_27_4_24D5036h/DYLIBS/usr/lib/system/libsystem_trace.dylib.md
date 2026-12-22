## libsystem_trace.dylib

> `/usr/lib/system/libsystem_trace.dylib`

```diff

-1966.2.1.0.0
-  __TEXT.__text: 0x1b7e4
+1966.80.4.0.0
+  __TEXT.__text: 0x1bbb0
   __TEXT.__delay_stubs: 0x180
   __TEXT.__delay_helper: 0xa4
   __TEXT.__init_offsets: 0x4
   __TEXT.__objc_methlist: 0xf4
   __TEXT.__const: 0x2b0
-  __TEXT.__cstring: 0x1c6b
+  __TEXT.__cstring: 0x1d32
   __TEXT.__gcc_except_tab: 0x64
   __TEXT.__oslogstring: 0x137
   __TEXT.__unwind_info: 0x530

   __DATA.__objc_ivar: 0x34
   __DATA.__data: 0xe4
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0x208
+  __DATA.__bss: 0x200
   __DATA_DIRTY.__objc_data: 0xf0
   __DATA_DIRTY.__data: 0x368
-  __DATA_DIRTY.__bss: 0x2f0
+  __DATA_DIRTY.__bss: 0x2f8
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/system/libcompiler_rt.dylib
   - /usr/lib/system/libcorecrypto.dylib

   - /usr/lib/system/libsystem_symptoms.dylib
   - /usr/lib/system/libunwind.dylib
   - /usr/lib/system/libxpc.dylib
-  UUID: D6014F32-13CE-3E3D-B18E-8D90479E46DE
+  UUID: CA5C3CEB-4DE1-3F00-A2D1-3C32A7207070
   Functions: 382
   Symbols:   862
-  CStrings:  420
+  CStrings:  424
 
Functions:
~ __os_log_impl_flatten_and_send : 8572 -> 8580
~ __os_activity_stream_entry_encode_v2 : 1260 -> 1324
~ _os_metric_dimensions_create : 124 -> 128
~ __os_metric_create_impl : 312 -> 596
~ __os_metric_uint64_op_impl : 696 -> 844
~ __os_metric_int64_op_impl : 708 -> 864
~ __os_metric_double_op_impl : 716 -> 896
~ __os_metric_reset_data : 228 -> 284
~ __os_metric_emit_value_impl : 1140 -> 1200
~ _os_log_fmt_convert_trace : 176 -> 188
CStrings:
+ "BUG IN CLIENT OF LIBTRACE: custom histogram cannot have greater than (128 / 2) bins."
+ "_os_metric_get_bin_count"
+ "md->type == _OS_METRIC_TYPE_HISTOGRAM"
+ "metric->metadata.type == _OS_METRIC_TYPE_HISTOGRAM"
```
