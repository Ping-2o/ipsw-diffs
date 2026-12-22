## com.apple.Photos.CPLDiagnose

> `/System/Library/PrivateFrameworks/CloudPhotoLibrary.framework/XPCServices/com.apple.Photos.CPLDiagnose.xpc/com.apple.Photos.CPLDiagnose`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__objc_classname`
- `__TEXT.__objc_methtype`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-912.0.235.0.0
-  __TEXT.__text: 0x1e044
-  __TEXT.__auth_stubs: 0xf10
-  __TEXT.__objc_stubs: 0x4320
-  __TEXT.__objc_methlist: 0x1f30
+930.0.120.0.0
+  __TEXT.__text: 0x1e9dc
+  __TEXT.__auth_stubs: 0xfa0
+  __TEXT.__objc_stubs: 0x43e0
+  __TEXT.__objc_methlist: 0x1f70
   __TEXT.__const: 0xa0
+  __TEXT.__gcc_except_tab: 0x3fc
+  __TEXT.__oslogstring: 0x6f7
+  __TEXT.__cstring: 0x7108
+  __TEXT.__objc_methname: 0x4f70
   __TEXT.__objc_classname: 0x29b
-  __TEXT.__objc_methname: 0x4e80
   __TEXT.__objc_methtype: 0xaca
-  __TEXT.__oslogstring: 0x6e8
-  __TEXT.__cstring: 0x6f3a
-  __TEXT.__gcc_except_tab: 0x3b4
-  __TEXT.__unwind_info: 0x6f8
-  __DATA_CONST.__const: 0xc38
-  __DATA_CONST.__cfstring: 0x61c0
+  __TEXT.__unwind_info: 0x718
+  __DATA_CONST.__const: 0xc60
+  __DATA_CONST.__cfstring: 0x6320
   __DATA_CONST.__objc_classlist: 0x98
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x70

   __DATA_CONST.__objc_protorefs: 0x28
   __DATA_CONST.__objc_superrefs: 0x88
   __DATA_CONST.__objc_intobj: 0x18
-  __DATA_CONST.__objc_arraydata: 0x1d0
-  __DATA_CONST.__objc_arrayobj: 0x120
-  __DATA_CONST.__auth_got: 0x798
+  __DATA_CONST.__objc_arraydata: 0x1e0
+  __DATA_CONST.__objc_arrayobj: 0x138
+  __DATA_CONST.__auth_got: 0x7e0
   __DATA_CONST.__got: 0x300
   __DATA_CONST.__auth_ptr: 0x10
-  __DATA.__objc_const: 0x2b40
-  __DATA.__objc_selrefs: 0x1448
-  __DATA.__objc_ivar: 0x20c
+  __DATA.__objc_const: 0x2be8
+  __DATA.__objc_selrefs: 0x1478
+  __DATA.__objc_ivar: 0x21c
   __DATA.__objc_data: 0x5f0
   __DATA.__data: 0x558
   __DATA.__bss: 0x100

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
   - /usr/lib/libsysdiagnose.dylib
-  UUID: 50BA55BE-2607-32F8-B3A5-F9648440E3B0
-  Functions: 702
-  Symbols:   391
-  CStrings:  2016
+  UUID: 20182FE0-6CC2-3A3B-836D-380F9851DE0D
+  Functions: 710
+  Symbols:   400
+  CStrings:  2041
 
Symbols:
+ _fchown
+ _fcntl
+ _fdopen
+ _fstat
+ _lstat
+ _objc_retain_x27
+ _objc_retain_x28
+ _sscanf
+ _tcgetattr
+ _tcsetattr
- _chown
CStrings:
+ "%s options: %@"
+ "-[CPLDiagnoseService runDiagnoseWithOptions:replyHandler:]"
+ "-z"
+ "/tmp"
+ "/var"
+ "Getting state capture dictionary"
+ "Refusing to use %@: not a directory we created"
+ "Refusing to write archive at path %@: not a sole-owned regular file we created"
+ "TQ,R,N,V_archiveInode"
+ "Ti,R,N,V_archiveDevice"
+ "[-o <outputfile>] [-l <librarypath>] [-s] [-S] [-t] [-d|-D] [-O] [-f <feature>] [-a <annotation>] [-z]%@%@"
+ "_archiveDevice"
+ "_archiveInode"
+ "_forceTgzArchive"
+ "_savedColumn"
+ "_validateOutputFolderIdentity"
+ "a"
+ "archive identity was never captured at creation time"
+ "archive path no longer refers to the sole-owned regular file we created"
+ "archiveDevice"
+ "archiveInode"
+ "assetsd-statecapture.txt"
+ "currentColumn"
+ "force the legacy tgz archive format instead of AppleArchive."
+ "o:l:tdDa:f:LcsSOmPir:nb:z"
+ "startAccessingSecurityScopedResource"
+ "statecapture"
+ "stopAccessingSecurityScopedResource"
+ "url"
- "  Failed: %s"
- "[-o <outputfile>] [-l <librarypath>] [-s] [-S] [-t] [-d|-D] [-O] [-f <feature>] [-a <annotation>]%@%@"
- "boolForKey:"
- "o:l:tdDa:f:LcsSOmPir:nb:"
```
