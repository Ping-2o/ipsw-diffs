## com.apple.MobileAsset.DownloadService.Builtin

> `/System/Library/PrivateFrameworks/MobileAssetDaemon.framework/XPCServices/com.apple.MobileAsset.DownloadService.Builtin.xpc/com.apple.MobileAsset.DownloadService.Builtin`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__swift5_typeref`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_proto`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__auth_got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-2215.0.20.0.0
-  __TEXT.__text: 0x21b68
+2215.80.2.0.0
+  __TEXT.__text: 0x22764
   __TEXT.__auth_stubs: 0xda0
-  __TEXT.__objc_stubs: 0x46e0
-  __TEXT.__objc_methlist: 0x1ea4
+  __TEXT.__objc_stubs: 0x47a0
+  __TEXT.__objc_methlist: 0x1ef4
   __TEXT.__const: 0x69c
-  __TEXT.__cstring: 0x4421
-  __TEXT.__gcc_except_tab: 0x1184
-  __TEXT.__objc_methname: 0x5ed2
-  __TEXT.__oslogstring: 0x61e3
+  __TEXT.__cstring: 0x4614
+  __TEXT.__gcc_except_tab: 0x1218
+  __TEXT.__objc_methname: 0x6047
+  __TEXT.__oslogstring: 0x6527
   __TEXT.__objc_classname: 0x33e
-  __TEXT.__objc_methtype: 0x1274
+  __TEXT.__objc_methtype: 0x1284
   __TEXT.__swift5_typeref: 0xda
   __TEXT.__constg_swiftt: 0xa0
   __TEXT.__swift5_fieldmd: 0x2c

   __TEXT.__swift5_builtin: 0x14
   __TEXT.__swift5_proto: 0x24
   __TEXT.__swift5_types: 0xc
-  __TEXT.__unwind_info: 0x750
+  __TEXT.__unwind_info: 0x770
   __TEXT.__eh_frame: 0xc4
-  __DATA_CONST.__const: 0x860
-  __DATA_CONST.__cfstring: 0x2dc0
+  __DATA_CONST.__const: 0x880
+  __DATA_CONST.__cfstring: 0x3060
   __DATA_CONST.__objc_classlist: 0x88
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x80

   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x78
   __DATA_CONST.__objc_intobj: 0xc0
-  __DATA_CONST.__objc_arraydata: 0x468
+  __DATA_CONST.__objc_arraydata: 0x508
   __DATA_CONST.__objc_dictobj: 0x258
-  __DATA_CONST.__objc_arrayobj: 0x78
+  __DATA_CONST.__objc_arrayobj: 0xa8
   __DATA_CONST.__auth_got: 0x6e0
-  __DATA_CONST.__got: 0x358
+  __DATA_CONST.__got: 0x360
   __DATA_CONST.__auth_ptr: 0x168
-  __DATA.__objc_const: 0x31f0
-  __DATA.__objc_selrefs: 0x1570
-  __DATA.__objc_ivar: 0x274
+  __DATA.__objc_const: 0x3220
+  __DATA.__objc_selrefs: 0x15a8
+  __DATA.__objc_ivar: 0x278
   __DATA.__objc_data: 0x5b8
   __DATA.__data: 0x698
   __DATA.__crash_info: 0x148
-  __DATA.__bss: 0x548
+  __DATA.__bss: 0x558
   - /System/Library/Frameworks/AuthenticationServices.framework/AuthenticationServices
   - /System/Library/Frameworks/CFNetwork.framework/CFNetwork
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 58FB8B36-5668-3A35-B5FA-55E9AFA0BEEC
-  Functions: 687
-  Symbols:   352
-  CStrings:  1999
+  UUID: B738E403-1EEF-3E6D-9206-8CDEE616344D
+  Functions: 696
+  Symbols:   353
+  CStrings:  2037
 
Symbols:
+ ___kCFBooleanFalse
CStrings:
+ "AutoAuthorization"
+ "AutoConnectionObserver"
+ "AutoConnector"
+ "AutoControl-ConsiderRemoval"
+ "AutoControl-Eliminate"
+ "AutoControl-LookupGrant"
+ "AutoControl-OverflowTrim"
+ "AutoControl-Removal"
+ "AutoControl-SecureMonitor"
+ "AutoControl-SecureStartup"
+ "AutoControl-SecureUngraft"
+ "AutoJobCalculateDownloadSpace"
+ "AutoLookupCache"
+ "AutoSetStatus"
+ "B28@0:8@16B24"
+ "Cancelling task due to failure to add it to activeDownload list | Identifier:%{public}@"
+ "Secure"
+ "Secure-Control"
+ "Secure-Control-Commit"
+ "Secure-Control-Exclave"
+ "Secure-Control-Graft"
+ "Secure-Control-LatestDownloaded"
+ "Secure-Control-LocalContentURL"
+ "Secure-Control-Personalize"
+ "Secure-Control-PersonalizeGraft"
+ "T@\"NSMutableDictionary\",&,V_serviceIdentifierToClientId"
+ "[MADownloadServiceBuiltin]: Attempting to start up builtin service built Dec 11 2026 18:45:42"
+ "[Manager]: Cancelling task due to failure to add it to active downloads | TaskDescriptor:%{public}@"
+ "[Manager]: Enforcing constrained/expensive options for SU asset on update | TaskDescriptor:%{public}@ | AssetType:%{public}@ | Discretionary:%{public}@"
+ "[Manager]: Enforcing constrained/expensive options for SU asset | TaskDescriptor:%{public}@ | AssetType:%{public}@ | Discretionary:%{public}@"
+ "[Manager]: Failed to extract taskDescriptor from description | TaskDescription:%{public}@"
+ "[Manager]: Failed to extract taskDescriptor from description(task not removed) | TaskDescription:%{public}@"
+ "[Manager]: Unable to determine taskDescriptor from description(no task returned) | TaskDescription:%{public}@"
+ "[Manager]: Unable to evaluate SU download options on update(no download parameters) | TaskDescriptor:%{public}@"
+ "_serviceIdentifierToClientId"
+ "activeDownloadsKeyForEncodedTaskDescription:"
+ "downloadOptionsOverrideRequired"
+ "extractOriginalTaskDescriptorFromEncodedTaskDescription:"
+ "minusSet:"
+ "serviceIdentifierToClientId"
+ "setServiceIdentifierToClientId:"
+ "shouldOverrideParametersForAssetType_189201787:discretionary:"
+ "updateDownloadOptionsIfRequiredForParameters:"
- "Failed to add task to activeDownload list | Identifier:%{public}@"
- "SecureControl"
- "SecureMA"
- "[MADownloadServiceBuiltin]: Attempting to start up builtin service built Aug  8 2026 19:06:12"
- "numberWithUnsignedLong:"
```
