## searchd

> `/System/Library/PrivateFrameworks/Search.framework/searchd`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__gcc_except_tab`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-2459.105.0.0.0
-  __TEXT.__text: 0x618b4
-  __TEXT.__auth_stubs: 0x18c0
-  __TEXT.__objc_stubs: 0xa7a0
-  __TEXT.__objc_methlist: 0x2b38
+2465.3.1.0.0
+  __TEXT.__text: 0x61b34
+  __TEXT.__auth_stubs: 0x1900
+  __TEXT.__objc_stubs: 0xa820
+  __TEXT.__objc_methlist: 0x2b58
   __TEXT.__const: 0x23c
-  __TEXT.__cstring: 0x523b
-  __TEXT.__objc_methname: 0xae91
+  __TEXT.__cstring: 0x52a2
+  __TEXT.__objc_methname: 0xaef8
   __TEXT.__objc_classname: 0x42e
   __TEXT.__objc_methtype: 0x1822
-  __TEXT.__oslogstring: 0x3663
+  __TEXT.__oslogstring: 0x37a3
   __TEXT.__gcc_except_tab: 0x5344
-  __TEXT.__unwind_info: 0xef0
-  __DATA_CONST.__const: 0x1f88
-  __DATA_CONST.__cfstring: 0x4ae0
+  __TEXT.__unwind_info: 0xef8
+  __DATA_CONST.__const: 0x1fa8
+  __DATA_CONST.__cfstring: 0x4b00
   __DATA_CONST.__objc_classlist: 0x128
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x68

   __DATA_CONST.__objc_dictobj: 0x78
   __DATA_CONST.__objc_doubleobj: 0x10
   __DATA_CONST.__objc_arrayobj: 0x120
-  __DATA_CONST.__auth_got: 0xc78
-  __DATA_CONST.__got: 0x11c8
+  __DATA_CONST.__auth_got: 0xc98
+  __DATA_CONST.__got: 0x11e0
   __DATA_CONST.__auth_ptr: 0x10
   __DATA.__objc_const: 0x7d10
-  __DATA.__objc_selrefs: 0x3008
+  __DATA.__objc_selrefs: 0x3028
   __DATA.__objc_ivar: 0x384
   __DATA.__objc_data: 0xb90
   __DATA.__data: 0x670

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: A5CC4A2C-4E2E-38E4-81BE-7B7696BE1F54
-  Functions: 1231
-  Symbols:   975
-  CStrings:  3324
+  UUID: 16360EC9-8F2B-3400-A6D4-ADF171D0B81D
+  Functions: 1240
+  Symbols:   981
+  CStrings:  3334
 
Symbols:
+ _CFPreferencesSetValue
+ _CFPreferencesSynchronize
+ _SSAppExclusionsEnabled
+ _SSCopyTCCDisabledBundlesForSiriAccess
+ _SSSubscribeTCCEventsForSiriAccess
+ _kCFPreferencesAnyHost
+ _kCFPreferencesCurrentUser
- _MGGetProductType
CStrings:
+ "DisabledBundlesFromSiriTCC"
+ "SSCopyTCCDisabledBundlesForSiriAccess returned nil; feature flag disabled or tccd temporarily unavailable — preserving existing CFPreferences cache"
+ "SSSubscribeTCCEventsForSiriAccess failed to arm — TCC changes will not propagate to search filter this session"
+ "_setupTCCSubscription"
+ "com.apple.searchd.tcc-prefs-write"
+ "com.apple.spotlight.tcc.siriAccessChanged"
+ "enableRecycleOnProcessFdLimit"
+ "notify_post(kSSSiriAccessChangedNotification) failed: %u"
+ "recyclesOnProcessFdLimit"
+ "sortedArrayUsingSelector:"
```
