## wifivelocityd

> `/usr/libexec/wifivelocityd`

### Sections with Same Size but Changed Content

- `__TEXT.__gcc_except_tab`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__auth_got`
- `__DATA_CONST.__got`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

 1190.20.0.0.0
-  __TEXT.__text: 0x9c248
+  __TEXT.__text: 0x9d25c
   __TEXT.__auth_stubs: 0x1310
-  __TEXT.__objc_stubs: 0xcfa0
-  __TEXT.__objc_methlist: 0x536c
+  __TEXT.__objc_stubs: 0xd000
+  __TEXT.__objc_methlist: 0x538c
   __TEXT.__dlopen_cstrs: 0x31a
   __TEXT.__const: 0x3d0
   __TEXT.__gcc_except_tab: 0x1888
-  __TEXT.__objc_methname: 0xdc06
+  __TEXT.__objc_methname: 0xdc7b
   __TEXT.__oslogstring: 0xb43f
-  __TEXT.__cstring: 0xc322
+  __TEXT.__cstring: 0xc395
   __TEXT.__objc_classname: 0x7da
   __TEXT.__objc_methtype: 0x237d
   __TEXT.__ustring: 0x8c
-  __TEXT.__unwind_info: 0x1bc0
+  __TEXT.__unwind_info: 0x1c08
   __DATA_CONST.__const: 0x2cc0
-  __DATA_CONST.__cfstring: 0xaee0
+  __DATA_CONST.__cfstring: 0xaf80
   __DATA_CONST.__objc_classlist: 0x258
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x80

   __DATA_CONST.__objc_protorefs: 0x28
   __DATA_CONST.__objc_superrefs: 0x240
   __DATA_CONST.__objc_intobj: 0xeb8
-  __DATA_CONST.__objc_arraydata: 0x23a0
+  __DATA_CONST.__objc_arraydata: 0x23b0
   __DATA_CONST.__objc_dictobj: 0x14f0
-  __DATA_CONST.__objc_arrayobj: 0x14d0
+  __DATA_CONST.__objc_arrayobj: 0x1500
   __DATA_CONST.__objc_doubleobj: 0x80
   __DATA_CONST.__auth_got: 0x998
   __DATA_CONST.__got: 0x5b0
   __DATA_CONST.__auth_ptr: 0x20
-  __DATA.__objc_const: 0x8b08
-  __DATA.__objc_selrefs: 0x3a50
-  __DATA.__objc_ivar: 0x6d8
+  __DATA.__objc_const: 0x8b78
+  __DATA.__objc_selrefs: 0x3a68
+  __DATA.__objc_ivar: 0x6e4
   __DATA.__objc_data: 0x1770
   __DATA.__data: 0x600
   __DATA.__bss: 0x148

   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libpcap.A.dylib
-  Functions: 2457
+  Functions: 2478
   Symbols:   494
-  CStrings:  5247
+  CStrings:  5259
 
CStrings:
+ "-dbg=print_nan_avail"
+ "-nan"
+ "-nan_peers"
+ "Filtered known networks for customer install without MegaWiFi profile\n"
+ "T@\"W5WiFiInterface\",R,&,V_nan"
+ "__startNANPerfLogging"
+ "__startNANQueryTimer"
+ "_nan"
+ "_nanQueryFileHandle"
+ "_nanQueryTimer"
+ "nan"
+ "nan_%@"
```
