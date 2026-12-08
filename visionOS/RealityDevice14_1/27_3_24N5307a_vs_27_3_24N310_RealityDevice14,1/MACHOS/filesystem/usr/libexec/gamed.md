## gamed

> `/usr/libexec/gamed`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__gcc_except_tab`
- `__TEXT.__swift5_typeref`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

 821.2.11.0.0
-  __TEXT.__text: 0x2adee4
-  __TEXT.__auth_stubs: 0x4b90
-  __TEXT.__objc_stubs: 0x1c180
+  __TEXT.__text: 0x2adf7c
+  __TEXT.__auth_stubs: 0x4ba0
+  __TEXT.__objc_stubs: 0x1c1a0
   __TEXT.__objc_methlist: 0xe614
   __TEXT.__const: 0x136a0
   __TEXT.__objc_classname: 0x2a77
-  __TEXT.__oslogstring: 0x19919
+  __TEXT.__oslogstring: 0x19979
   __TEXT.__cstring: 0x19ba1
   __TEXT.__objc_methname: 0x24777
   __TEXT.__objc_methtype: 0x754a

   __DATA_CONST.__objc_arraydata: 0x378
   __DATA_CONST.__objc_dictobj: 0x280
   __DATA_CONST.__objc_arrayobj: 0x138
-  __DATA_CONST.__auth_got: 0x25e0
+  __DATA_CONST.__auth_got: 0x25e8
   __DATA_CONST.__got: 0x2188
   __DATA_CONST.__auth_ptr: 0xd30
   __DATA.__objc_const: 0x210c0

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 12956
-  Symbols:   2551
-  CStrings:  10740
+  Functions: 12957
+  Symbols:   2552
+  CStrings:  10741
 
Symbols:
+ _GKURLResolvesInsideImageCache
CStrings:
+ "shouldAcceptNewConnection: rejecting untrusted signer claiming reserved bundleID=%@ (pid:%d)"
```
