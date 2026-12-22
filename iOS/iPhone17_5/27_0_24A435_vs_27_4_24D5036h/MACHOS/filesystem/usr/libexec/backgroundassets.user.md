## backgroundassets.user

> `/usr/libexec/backgroundassets.user`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__cstring`
- `__TEXT.__gcc_except_tab`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_typeref`
- `__TEXT.__swift5_proto`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-279.0.5.0.0
-  __TEXT.__text: 0x5abe4
-  __TEXT.__auth_stubs: 0x1970
-  __TEXT.__objc_stubs: 0x7860
-  __TEXT.__objc_methlist: 0x352c
+279.80.2.0.0
+  __TEXT.__text: 0x5aee0
+  __TEXT.__auth_stubs: 0x1960
+  __TEXT.__objc_stubs: 0x7840
+  __TEXT.__objc_methlist: 0x3534
   __TEXT.__const: 0x1ae8
   __TEXT.__objc_classname: 0x84e
-  __TEXT.__objc_methtype: 0x19b2
-  __TEXT.__oslogstring: 0x6f94
+  __TEXT.__objc_methtype: 0x19a2
+  __TEXT.__oslogstring: 0x7014
   __TEXT.__cstring: 0x4230
-  __TEXT.__objc_methname: 0x9cae
+  __TEXT.__objc_methname: 0x9cce
   __TEXT.__gcc_except_tab: 0x14fc
   __TEXT.__dlopen_cstrs: 0x5a
   __TEXT.__constg_swiftt: 0x428

   __TEXT.__swift5_assocty: 0xf0
   __TEXT.__swift5_mpenum: 0x8
   __TEXT.__swift5_capture: 0x100
-  __TEXT.__unwind_info: 0x1450
-  __TEXT.__eh_frame: 0x530
+  __TEXT.__unwind_info: 0x1468
+  __TEXT.__eh_frame: 0x558
   __DATA_CONST.__const: 0x1f20
   __DATA_CONST.__cfstring: 0x2520
   __DATA_CONST.__objc_classlist: 0x1a8

   __DATA_CONST.__objc_intobj: 0x18
   __DATA_CONST.__objc_arraydata: 0x10
   __DATA_CONST.__objc_arrayobj: 0x30
-  __DATA_CONST.__auth_got: 0xcc8
+  __DATA_CONST.__auth_got: 0xcc0
   __DATA_CONST.__got: 0x5c8
   __DATA_CONST.__auth_ptr: 0x360
   __DATA.__objc_const: 0x5a30

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: C37E5D72-0C07-3347-996F-6B0E5CCFA50F
-  Functions: 1948
-  Symbols:   704
-  CStrings:  2619
+  UUID: F05DFBE8-3750-343D-878F-28D567AF1C59
+  Functions: 1955
+  Symbols:   703
+  CStrings:  2621
 
Symbols:
+ _ffsctl
+ _os_unfair_recursive_lock_lock
- _fsctl
- _os_unfair_recursive_lock_lock_with_options
- _swift_retain_x27
CStrings:
+ "BAMarkFilePurgeableForCaller: failed to open %s: %{darwin.errno}d"
+ "BAMarkFilePurgeableForCaller: refusing %s: %{darwin.errno}d"
+ "BAMarkFilePurgeableForCaller: sandbox_check_by_audit_token denied write access to %s"
+ "_pauseBackgroundDownloads"
+ "_resetAllowsCellularAccess"
+ "_resetAllowsConstrainedNetworkAccess"
+ "_resetAllowsExpensiveNetworkAccess"
+ "pauseAllBackgroundDownloads"
+ "{os_unfair_recursive_lock_s=\"_os_unfair_recursive_lock_opaque\"[2I]}"
- "BACallerHasFileAccessForURL: sandbox_check_by_audit_token denied write access to %s"
- "_pauseDownloads"
- "allowsCellularAccess"
- "allowsConstrainedNetworkAccess"
- "allowsExpensiveNetworkAccess"
- "setAllowsConstrainedNetworkAccess:"
- "{os_unfair_recursive_lock_s=\"ourl_lock\"{os_unfair_lock_s=\"_os_unfair_lock_opaque\"I}\"ourl_count\"I}"
```
