## apfs_vol_converter

> `/System/Library/Filesystems/apfs.fs/apfs_vol_converter`

### Sections with Same Size but Changed Content

- `__TEXT.__init_offsets`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__data`

```diff

-3288.2.1.0.0
-  __TEXT.__text: 0x5a91c
-  __TEXT.__auth_stubs: 0xa10
+3288.80.7.0.0
+  __TEXT.__text: 0x5aec0
+  __TEXT.__auth_stubs: 0xa30
   __TEXT.__init_offsets: 0x4
-  __TEXT.__const: 0x750
-  __TEXT.__cstring: 0x1203c
-  __TEXT.__gcc_except_tab: 0x6a4
-  __TEXT.__unwind_info: 0xcb0
-  __DATA_CONST.__const: 0xb20
-  __DATA_CONST.__cfstring: 0xb40
-  __DATA_CONST.__auth_got: 0x510
+  __TEXT.__const: 0x7a0
+  __TEXT.__cstring: 0x120cf
+  __TEXT.__gcc_except_tab: 0x6ec
+  __TEXT.__unwind_info: 0xcf8
+  __DATA_CONST.__const: 0xb70
+  __DATA_CONST.__cfstring: 0xb80
+  __DATA_CONST.__auth_got: 0x520
   __DATA_CONST.__got: 0x78
   __DATA_CONST.__auth_ptr: 0x20
   __DATA.__data: 0x370

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libutil.dylib
-  UUID: 69446FE4-A26C-397E-9DB4-B730936CF5D4
-  Functions: 906
-  Symbols:   187
-  CStrings:  1614
+  UUID: 25C454BE-D675-30F2-8E8E-D14D07739605
+  Functions: 917
+  Symbols:   191
+  CStrings:  1619
 
Symbols:
+ __ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info
+ __ZNSt3__119__shared_weak_count14__release_weakEv
+ __ZNSt3__119__shared_weak_countD2Ev
+ __ZTINSt3__119__shared_weak_countE
CStrings:
+ "%s:%d: %s error: chunk info index %u out of range for cib %u chunk info count %u\n"
+ "3288.80.7"
+ "IOMatchCategory"
+ "btree_level_count"
+ "btree_node_compact"
+ "mount_apfs"
- "3288.2.1"
```
