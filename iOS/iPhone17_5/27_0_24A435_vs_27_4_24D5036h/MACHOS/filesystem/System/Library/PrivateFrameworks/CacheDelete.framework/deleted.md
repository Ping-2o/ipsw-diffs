## deleted

> `/System/Library/PrivateFrameworks/CacheDelete.framework/deleted`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-904.0.7.0.0
-  __TEXT.__text: 0x5b558
-  __TEXT.__auth_stubs: 0xf20
-  __TEXT.__objc_stubs: 0x6920
-  __TEXT.__objc_methlist: 0x2ff4
+904.80.1.0.1
+  __TEXT.__text: 0x5bd04
+  __TEXT.__auth_stubs: 0xf40
+  __TEXT.__objc_stubs: 0x6a00
+  __TEXT.__objc_methlist: 0x300c
   __TEXT.__const: 0x190
-  __TEXT.__gcc_except_tab: 0x2910
-  __TEXT.__cstring: 0x4977
-  __TEXT.__objc_methname: 0x7e16
-  __TEXT.__oslogstring: 0xacf0
+  __TEXT.__gcc_except_tab: 0x2934
+  __TEXT.__cstring: 0x4992
+  __TEXT.__objc_methname: 0x7e87
+  __TEXT.__oslogstring: 0xaea6
   __TEXT.__objc_classname: 0x407
   __TEXT.__objc_methtype: 0xe8c
-  __TEXT.__unwind_info: 0xe08
+  __TEXT.__unwind_info: 0xe18
   __DATA_CONST.__const: 0x1d28
   __DATA_CONST.__cfstring: 0x4b80
   __DATA_CONST.__objc_classlist: 0x128

   __DATA_CONST.__objc_intobj: 0x1e0
   __DATA_CONST.__objc_doubleobj: 0x20
   __DATA_CONST.__objc_dictobj: 0x320
-  __DATA_CONST.__auth_got: 0x7a0
-  __DATA_CONST.__got: 0x268
+  __DATA_CONST.__auth_got: 0x7b0
+  __DATA_CONST.__got: 0x270
   __DATA_CONST.__auth_ptr: 0x8
   __DATA.__objc_const: 0x4a68
-  __DATA.__objc_selrefs: 0x1f08
+  __DATA.__objc_selrefs: 0x1f40
   __DATA.__objc_ivar: 0x39c
   __DATA.__objc_data: 0xb90
   __DATA.__data: 0x4f0

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 3002F1DF-FE75-37AD-8737-2B20CB6962DE
-  Functions: 1240
-  Symbols:   2986
-  CStrings:  3165
+  UUID: 6E8525C0-B52F-33BB-8F2C-EE09733D9FB2
+  Functions: 1243
+  Symbols:   2999
+  CStrings:  3181
 
Symbols:
+ +[CacheDeleteAnalytics allBundlesHaveApplePrefix:]
+ +[CacheDeleteAnalytics isInternalBuild]
+ GCC_except_table146
+ GCC_except_table149
+ GCC_except_table160
+ GCC_except_table247
+ GCC_except_table62
+ GCC_except_table66
+ GCC_except_table69
+ _SANDBOX_CHECK_NO_REPORT
+ _connectionIsPublic
+ _objc_msgSend$allBundlesHaveApplePrefix:
+ _objc_msgSend$auditToken
+ _objc_msgSend$coarsenDiskSpace
+ _objc_msgSend$exportedInterface
+ _objc_msgSend$isInternalBuild
+ _objc_msgSend$protocol
+ _objc_msgSend$reduceToTotals
+ _protocol_isEqual
+ _sandbox_check_by_audit_token
- GCC_except_table145
- GCC_except_table148
- GCC_except_table159
- GCC_except_table246
- GCC_except_table60
- GCC_except_table64
- GCC_except_table67
CStrings:
+ "Developer type %d for %@, treating as third-party"
+ "Fair Purge Analytics: reporting up to %lu third-party apps individually on a %@ build"
+ "Unable to get LSBundleRecord for %@ : %@"
+ "Unknown developer type for %@, treating as first-party on internal build"
+ "Unknown query type! cannot determine the required entitlement"
+ "[%@] clientUnifiedPurgeableSpace queryType: %d, public: %d, info: %@"
+ "allBundlesHaveApplePrefix:"
+ "auditToken"
+ "coarsenDiskSpace"
+ "exportedInterface"
+ "isInternalBuild"
+ "protocol"
+ "reduceToTotals"
+ "sandbox_check_by_audit_token(%s) failed for %@: %{public}s"
+ "system-info"
+ "updateFollowup: skipping \"%{public}@\" because it became invalid"
+ "updateFollowup: skipping non-user volume \"%{public}@\""
+ "vfs.disk-space"
- "Unknown query type! can not determine the required entitelment"
- "[%@] clientUnifiedPurgeableSpace queryType: %d, info: %@"
```
