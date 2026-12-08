## locationd

> `/usr/libexec/locationd`

### Sections with Same Size but Changed Content

- `__TEXT.__init_offsets`
- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_typeref`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__swift5_proto`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

 3188.0.11.4.1
-  __TEXT.__text: 0x19daa34
-  __TEXT.__auth_stubs: 0x61d0
+  __TEXT.__text: 0x19db6a8
+  __TEXT.__auth_stubs: 0x61e0
   __TEXT.__objc_stubs: 0x36e40
   __TEXT.__init_offsets: 0xba0
   __TEXT.__objc_methlist: 0x29178
   __TEXT.__const: 0x161858
-  __TEXT.__gcc_except_tab: 0xd3244
-  __TEXT.__oslogstring: 0x264c9b
-  __TEXT.__cstring: 0x1f0ee5
+  __TEXT.__gcc_except_tab: 0xd32d4
+  __TEXT.__oslogstring: 0x264e7a
+  __TEXT.__cstring: 0x1f0f55
   __TEXT.__objc_methname: 0x51bdf
   __TEXT.__objc_classname: 0x77f2
   __TEXT.__objc_methtype: 0x33a71

   __TEXT.__swift5_assocty: 0x30
   __TEXT.__swift5_builtin: 0x14
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__unwind_info: 0x73760
+  __TEXT.__unwind_info: 0x737a8
   __TEXT.__eh_frame: 0x808
-  __DATA_CONST.__const: 0xbcf48
+  __DATA_CONST.__const: 0xbcf58
   __DATA_CONST.__cfstring: 0x3ed20
   __DATA_CONST.__objc_classlist: 0x1318
   __DATA_CONST.__objc_catlist: 0xb0

   __DATA_CONST.__objc_superrefs: 0x1160
   __DATA_CONST.__objc_arraydata: 0x1bd0
   __DATA_CONST.__objc_dictobj: 0x9d8
-  __DATA_CONST.__objc_intobj: 0x2cb8
+  __DATA_CONST.__objc_intobj: 0x2cd0
   __DATA_CONST.__objc_doubleobj: 0x130
   __DATA_CONST.__objc_arrayobj: 0x9c0
   __DATA_CONST.__objc_floatobj: 0x80
   __DATA_CONST.__linkguard: 0x15
-  __DATA_CONST.__auth_got: 0x3108
+  __DATA_CONST.__auth_got: 0x3110
   __DATA_CONST.__got: 0x22a0
   __DATA_CONST.__auth_ptr: 0x6a0
   __DATA.__objc_const: 0x48460

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 108676
-  Symbols:   2765
-  CStrings:  79678
+  Functions: 108685
+  Symbols:   2766
+  CStrings:  79685
 
Symbols:
+ _csops_audittoken
CStrings:
+ "#Warning Odometer subscription refused, client not authorized, %@, %{public}p"
+ "21:49:39"
+ "21:58:49"
+ "Client does not have appropriate entitlement to provide fitness machine data"
+ "Nov 15 2026"
+ "Nov 15 2026 21:53:45"
+ "bool CLOdometerSubscription::isAuthorizedForOdometer()"
+ "csops failed for pid %d: %{darwin.errno}d"
+ "virtual bool CLDaemonClient::isClientPlatformBinary()"
+ "{\"msg%{public}.0s\":\"#Spi, connecting process isn't entitled, they shall not pass\", \"process\":%{public, location:escape_only}s}"
+ "{\"msg%{public}.0s\":\"Client does not have appropriate entitlement to provide fitness machine data\", \"ClientKeyPath\":%{public, location:escape_only}@}"
- "22:56:41"
- "23:04:25"
- "Nov 17 2026"
- "Nov 17 2026 23:00:34"
```
