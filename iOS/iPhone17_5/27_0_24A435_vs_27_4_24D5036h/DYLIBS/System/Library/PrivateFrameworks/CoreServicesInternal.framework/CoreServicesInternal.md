## CoreServicesInternal

> `/System/Library/PrivateFrameworks/CoreServicesInternal.framework/CoreServicesInternal`

```diff

-609.0.0.0.0
-  __TEXT.__text: 0x2e16c
+609.3.3.0.0
+  __TEXT.__text: 0x2e3a0
   __TEXT.__lazy_helpers: 0x9d8
-  __TEXT.__cstring: 0x1b72
+  __TEXT.__cstring: 0x1b7c
   __TEXT.__const: 0x5f8
-  __TEXT.__oslogstring: 0x20d1
-  __TEXT.__unwind_info: 0xaa8
+  __TEXT.__oslogstring: 0x2115
+  __TEXT.__unwind_info: 0xac0
   __TEXT.__auth_stubs: 0x0
   __DATA_CONST.__const: 0x2a8
   __DATA_CONST.__got: 0x0

   __AUTH_CONST.__weak_auth_got: 0x18
   __AUTH_CONST.__lazy_load_got: 0xf0
   __AUTH_CONST.__auth_got: 0xa48
-  __DATA.__data: 0x9c
+  __DATA.__data: 0xa0
   __DATA.__bss: 0x59
   __DATA_DIRTY.__data: 0x250
   __DATA_DIRTY.__bss: 0x1f48

   - /System/Library/Frameworks/Security.framework/Security
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
-  UUID: 1D53F497-EE27-33E7-ADDB-38D64629A51D
-  Functions: 652
-  Symbols:   1214
-  CStrings:  482
+  UUID: FB4D0613-0AB7-3B56-B0E9-8ED7EBDA97A8
+  Functions: 657
+  Symbols:   1217
+  CStrings:  484
 
Symbols:
+ _MountInfoGetCachedVolumeSize
+ __FSURLGetCachedVolumeTotalCapacity
+ __ZNK21SandboxExtensionCache8_getHeadEPK10__CFString
+ _os_unfair_recursive_lock_lock
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ __Z34_FileCacheLockTransitionToPreparerPK11__FileCache : 128 -> 124
~ __ZL18_FileCacheFinalizePKv : 104 -> 100
~ __ZN21SandboxExtensionCache8_consumeEPK10__CFStringPK8__CFDataPS5_ : 456 -> 476
~ __ZNK21SandboxExtensionCache9_findItemEPK10__CFStringPK8__CFData : 100 -> 84
~ __ZN21SandboxExtensionCache7_insertEPK10__CFStringPK8__CFData : 316 -> 240
~ __ZN21SandboxExtensionCache8_releaseEPK10__CFStringPK8__CFData : 376 -> 404
~ __ZN19BookmarkMutableData14setQuarantinedEb : 48 -> 68
~ __Z22_FileCachePreparerLockPK11__FileCache : 64 -> 60
+ __FSURLGetCachedVolumeTotalCapacity
+ __ZNK21SandboxExtensionCache8_getHeadEPK10__CFString
+ _MountInfoGetCachedVolumeSize
+ __FSURLGetCachedVolumeTotalCapacity.cold.1
+ __ZNK21SandboxExtensionCache9_findItemEPK10__CFStringPK8__CFData.cold.1
CStrings:
+ "_FSURLGetCachedVolumeTotalCapacity: false result with no real error"
+ "_findItem"
```
