## com.apple.DocumentManagerCore.Downloads

> `/System/Library/PrivateFrameworks/DocumentManagerCore.framework/XPCServices/com.apple.DocumentManagerCore.Downloads.xpc/com.apple.DocumentManagerCore.Downloads`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__objc_classname`
- `__TEXT.__objc_methtype`
- `__TEXT.__gcc_except_tab`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-401.0.0.0.0
-  __TEXT.__text: 0x4398
-  __TEXT.__auth_stubs: 0x330
-  __TEXT.__objc_stubs: 0xca0
+403.2.7.0.0
+  __TEXT.__text: 0x474c
+  __TEXT.__auth_stubs: 0x340
+  __TEXT.__objc_stubs: 0xd20
   __TEXT.__objc_methlist: 0x384
-  __TEXT.__const: 0xb0
+  __TEXT.__const: 0xb8
+  __TEXT.__gcc_except_tab: 0x108
+  __TEXT.__cstring: 0x34b
   __TEXT.__objc_classname: 0x95
-  __TEXT.__objc_methname: 0xddc
+  __TEXT.__objc_methname: 0xe4b
   __TEXT.__objc_methtype: 0x37a
-  __TEXT.__gcc_except_tab: 0x108
-  __TEXT.__cstring: 0x337
-  __TEXT.__oslogstring: 0x5a6
-  __TEXT.__unwind_info: 0x128
+  __TEXT.__oslogstring: 0x5fa
+  __TEXT.__unwind_info: 0x138
   __DATA_CONST.__const: 0x370
-  __DATA_CONST.__cfstring: 0x140
+  __DATA_CONST.__cfstring: 0x160
   __DATA_CONST.__objc_classlist: 0x18
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x20
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x10
-  __DATA_CONST.__auth_got: 0x1a8
-  __DATA_CONST.__got: 0x108
+  __DATA_CONST.__auth_got: 0x1b0
+  __DATA_CONST.__got: 0x120
   __DATA.__objc_const: 0x6c0
-  __DATA.__objc_selrefs: 0x418
+  __DATA.__objc_selrefs: 0x438
   __DATA.__objc_ivar: 0x1c
   __DATA.__objc_data: 0xf0
   __DATA.__data: 0x180

   - /System/Library/PrivateFrameworks/DocumentManagerCore.framework/DocumentManagerCore
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 5C288729-7C88-3D4F-AF1B-B23F5407A7FA
-  Functions: 91
-  Symbols:   101
-  CStrings:  253
+  UUID: CC2A1A1F-74A7-374C-A1B1-CD9D271B3658
+  Functions: 95
+  Symbols:   105
+  CStrings:  259
 
Symbols:
+ _NSPOSIXErrorDomain
+ _NSURLErrorKey
+ _NSURLIsDirectoryKey
+ __os_log_fault_impl
CStrings:
+ "Invalid destination"
+ "Refusing to replace directory %@ with a download"
+ "boolValue"
+ "doc_errorSafeForXPCReply"
+ "fileExistsAtPath:isDirectory:"
+ "getResourceValue:forKey:error:"
+ "removeCachedResourceValueForKey:"
- "fileExistsAtPath:"
```
