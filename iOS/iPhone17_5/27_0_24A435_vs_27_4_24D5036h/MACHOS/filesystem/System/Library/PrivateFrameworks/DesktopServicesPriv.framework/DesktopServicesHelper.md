## DesktopServicesHelper

> `/System/Library/PrivateFrameworks/DesktopServicesPriv.framework/DesktopServicesHelper`

### Sections with Same Size but Changed Content

- `__TEXT.__init_offsets`
- `__TEXT.__objc_classname`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA.__objc_ivar`
- `__DATA.__objc_data`

```diff

-1857.0.0.0.0
-  __TEXT.__text: 0x82db0
-  __TEXT.__auth_stubs: 0x1910
-  __TEXT.__objc_stubs: 0x1ea0
+1857.2.11.0.0
+  __TEXT.__text: 0x88bf8
+  __TEXT.__auth_stubs: 0x1930
+  __TEXT.__objc_stubs: 0x2000
   __TEXT.__init_offsets: 0x8
-  __TEXT.__objc_methlist: 0x924
-  __TEXT.__gcc_except_tab: 0xa77c
-  __TEXT.__const: 0x3460
-  __TEXT.__objc_methname: 0x1e19
-  __TEXT.__objc_classname: 0x14c
-  __TEXT.__cstring: 0x27bc
-  __TEXT.__objc_methtype: 0x1456
-  __TEXT.__oslogstring: 0x3903
+  __TEXT.__objc_methlist: 0x94c
+  __TEXT.__gcc_except_tab: 0xaf9c
+  __TEXT.__const: 0x34b0
+  __TEXT.__cstring: 0x28b0
+  __TEXT.__oslogstring: 0x3b28
   __TEXT.__ustring: 0x1a
-  __TEXT.__unwind_info: 0x39b0
-  __DATA_CONST.__const: 0x2bd0
-  __DATA_CONST.__cfstring: 0x1440
+  __TEXT.__objc_methname: 0x1f3e
+  __TEXT.__objc_classname: 0x14c
+  __TEXT.__objc_methtype: 0x1489
+  __TEXT.__unwind_info: 0x3ce0
+  __DATA_CONST.__const: 0x2c38
+  __DATA_CONST.__cfstring: 0x1500
   __DATA_CONST.__objc_classlist: 0x50
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x40

   __DATA_CONST.__objc_intobj: 0x48
   __DATA_CONST.__objc_arraydata: 0x48
   __DATA_CONST.__objc_arrayobj: 0x18
-  __DATA_CONST.__auth_got: 0xc98
-  __DATA_CONST.__got: 0x510
-  __DATA.__objc_const: 0xfe0
-  __DATA.__objc_selrefs: 0x9a8
+  __DATA_CONST.__auth_got: 0xca8
+  __DATA_CONST.__got: 0x520
+  __DATA.__objc_const: 0xff0
+  __DATA.__objc_selrefs: 0xa00
   __DATA.__objc_ivar: 0x8c
   __DATA.__objc_data: 0x320
-  __DATA.__data: 0x519
-  __DATA.__bss: 0x948
+  __DATA.__data: 0x5b8
+  __DATA.__thread_vars: 0x30
+  __DATA.__thread_data: 0x10
+  __DATA.__thread_bss: 0x8
+  __DATA.__bss: 0x9c0
   __DATA.__common: 0x1b0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreServices.framework/CoreServices

   - /System/Library/PrivateFrameworks/APFS.framework/APFS
   - /System/Library/PrivateFrameworks/CoreAnalytics.framework/CoreAnalytics
   - /System/Library/PrivateFrameworks/IconServices.framework/IconServices
+  - /System/Library/PrivateFrameworks/TCC.framework/TCC
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 89803361-B256-34F5-A7C3-8C8108032800
-  Functions: 2228
-  Symbols:   578
-  CStrings:  1231
+  UUID: E9C18B3A-DD06-3682-870A-3698AD9CEC35
+  Functions: 2320
+  Symbols:   583
+  CStrings:  1258
 
Symbols:
+ _CFURLClearResourcePropertyCacheForKey
+ _CFURLIsFileReferenceURL
+ _NSFileProviderInternalErrorDomain
+ _NSURLNameKey
+ ___cxa_demangle
+ __tlv_bootstrap
+ _objc_autorelease
- __CFURLAttachSecurityScopeToFileURL
- __CFURLCopySecurityScopeFromFileURL
CStrings:
+ "%{public}s failed to find key in message: %{public}s"
+ "%{public}s failed to unarchive any FPSandboxingURLWrappers from message: %{public}s"
+ "'%{public}@' resolves outside a trash, refusing it"
+ ".Trashes/%@"
+ "/Developer/Applications"
+ "<none>"
+ "AccessDeniedFull"
+ "Failed to create the trash: %{public}@, error: %{public}@"
+ "Found two progress objects with the same UUID.\t\n Known: %{public}@\n\n\t new: %{public}@"
+ "Lookup of '%{public}@' needed FP's cache, but nothing is monitoring the provider list"
+ "MakeWrappedURLs"
+ "Move operation path cache is full, evicting an entry"
+ "OperationFailed"
+ "SetMode failed: %{public}s %{public}@"
+ "TCFURLInfo::TranslateCFError -- status: %{public}s\n\t CFError: %{public}@\n\t URL: %{public}@\n\t Backtrace:\n%{public}s"
+ "TCFURLInfo::TranslateRawPOSIXError %{errno}d -> %{public}s, path: %{public}@\n%{public}s"
+ "URLByDeletingLastPathComponent"
+ "URLForDirectory:inDomain:appropriateForURL:create:error:"
+ "Unwinding after error - %{public}@"
+ "[ \\t]*([0-9]+)[ \\t]+([0-9a-zA-Z._?+]+)[ \\t]+(0x[0-9a-f]+)[ \\t]+((.|\\n)*)"
+ "[ \\t]*([0-9]+)[ \\t]+([0-9a-zA-Z._?+]+)[ \\t]+(0x[0-9a-f]+)[ \\t]+([_$a-zA-Z][_$a-zA-Z0-9]*)((.|\\n)*)"
+ "_URLByInsertingResolveFlags:"
+ "_setTrashURL:"
+ "_trashURL"
+ "createDirectoryAtURL:withIntermediateDirectories:attributes:error:"
+ "createTrash:forDomain:"
+ "hasSuffix:"
+ "lowercaseString"
+ "numberWithUnsignedInt:"
+ "rename refused a symlinked component on a resolved path\n\t old: `%{public}@`\n\t new: `%{public}@`"
+ "smb"
+ "smbfs"
+ "substringToIndex:"
+ "trashForDomainRoot:create:"
+ "trashURL"
+ "writer about to write data for %{public}s"
+ "{optional<NSURL *>=\"\"(?=\"__null_state_\"c\"__val_\"@\"NSURL\")\"__engaged_\"B}"
+ "{optional<NSURL *>=(?=c@)B}28@0:8@16B24"
- "0@0"
- "2 0"
- "AccessDenied"
- "CopyFailed"
- "Found two progress objects with the same UUID.\t\n Knonwn: %{public}@\n\n\t new: %{public}@"
- "TCFURLInfo::TranslateCFError -- status: %{public}s\n\t CFError: %{public}@\n\t URL: %{public}@\n\t Backtrace:\n%{public}@"
- "TCFURLInfo::TranslateRawPOSIXError %{errno}d -> %{public}s, path: %{public}@\n%{public}@"
- "_cachedSyncsTrash"
- "updateRootURLIfDetached"
- "writer about to write data for for %{public}s"
- "{optional_bool=\"\"(?=\"__null_state_\"c\"__val_\"B)\"__engaged_\"B}"
```
