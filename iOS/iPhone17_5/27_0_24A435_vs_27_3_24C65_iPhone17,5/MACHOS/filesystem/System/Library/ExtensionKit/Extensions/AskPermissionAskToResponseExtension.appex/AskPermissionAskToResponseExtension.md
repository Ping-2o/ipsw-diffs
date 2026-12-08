## AskPermissionAskToResponseExtension

> `/System/Library/ExtensionKit/Extensions/AskPermissionAskToResponseExtension.appex/AskPermissionAskToResponseExtension`

### Sections with Same Size but Changed Content

- `__TEXT.__oslogstring`
- `__TEXT.__objc_methtype`
- `__TEXT.__swift5_capture`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_entry`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_types`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__auth_ptr`

```diff

-130.0.29.0.0
-  __TEXT.__text: 0x14c00
-  __TEXT.__auth_stubs: 0x1020
-  __TEXT.__objc_stubs: 0x1d60
-  __TEXT.__objc_methlist: 0xb18
-  __TEXT.__const: 0x4e2
-  __TEXT.__cstring: 0x116d
-  __TEXT.__objc_classname: 0x197
-  __TEXT.__objc_methname: 0x2905
+130.2.8.0.0
+  __TEXT.__text: 0x15c24
+  __TEXT.__auth_stubs: 0x1050
+  __TEXT.__objc_stubs: 0x2060
+  __TEXT.__objc_methlist: 0xba8
+  __TEXT.__const: 0x512
+  __TEXT.__cstring: 0x127d
+  __TEXT.__objc_classname: 0x1a9
+  __TEXT.__objc_methname: 0x2b55
   __TEXT.__oslogstring: 0x82b
   __TEXT.__objc_methtype: 0xaba
-  __TEXT.__gcc_except_tab: 0xbc
-  __TEXT.__swift5_typeref: 0x342
+  __TEXT.__gcc_except_tab: 0xb0
+  __TEXT.__swift5_typeref: 0x364
   __TEXT.__swift5_capture: 0x70
-  __TEXT.__constg_swiftt: 0x2a8
-  __TEXT.__swift5_reflstr: 0xe4
+  __TEXT.__constg_swiftt: 0x2d8
+  __TEXT.__swift5_reflstr: 0x104
   __TEXT.__swift5_assocty: 0x80
   __TEXT.__swift5_entry: 0x8
-  __TEXT.__swift5_fieldmd: 0xc4
+  __TEXT.__swift5_fieldmd: 0xd0
   __TEXT.__swift5_proto: 0x18
   __TEXT.__swift5_types: 0x10
   __TEXT.__swift_as_entry: 0x18
   __TEXT.__swift_as_ret: 0x1c
   __TEXT.__swift_as_cont: 0x3c
-  __TEXT.__unwind_info: 0x480
-  __TEXT.__eh_frame: 0x54c
-  __DATA_CONST.__const: 0x578
-  __DATA_CONST.__cfstring: 0x1180
+  __TEXT.__unwind_info: 0x4d8
+  __TEXT.__eh_frame: 0x5ac
+  __DATA_CONST.__const: 0x5c0
+  __DATA_CONST.__cfstring: 0x1320
   __DATA_CONST.__objc_classlist: 0x30
   __DATA_CONST.__objc_catlist: 0x10
-  __DATA_CONST.__objc_protolist: 0x50
+  __DATA_CONST.__objc_protolist: 0x60
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_protorefs: 0x10
+  __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x20
   __DATA_CONST.__objc_intobj: 0x18
   __DATA_CONST.__objc_arraydata: 0x10
   __DATA_CONST.__objc_arrayobj: 0x18
-  __DATA_CONST.__auth_got: 0x820
-  __DATA_CONST.__got: 0x2b0
+  __DATA_CONST.__auth_got: 0x838
+  __DATA_CONST.__got: 0x2e8
   __DATA_CONST.__auth_ptr: 0x1d0
-  __DATA.__objc_const: 0x1418
-  __DATA.__objc_selrefs: 0xa40
-  __DATA.__objc_ivar: 0xd4
-  __DATA.__objc_data: 0x3a0
-  __DATA.__data: 0x520
-  __DATA.__bss: 0x3b8
+  __DATA.__objc_const: 0x14c0
+  __DATA.__objc_selrefs: 0xb20
+  __DATA.__objc_ivar: 0xd8
+  __DATA.__objc_data: 0x3d8
+  __DATA.__data: 0x580
+  __DATA.__bss: 0x3e8
   __DATA.__common: 0x20
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 351
-  Symbols:   241
-  CStrings:  764
+  Functions: 373
+  Symbols:   250
+  CStrings:  808
 
Symbols:
+ _AMSAccountMediaTypeAppStoreSandbox
+ _CC_SHA256
+ _NSCalendarIdentifierGregorian
+ _OBJC_CLASS_$_AMSProcessInfo
+ _OBJC_CLASS_$_NSCalendar
+ _OBJC_CLASS_$_NSISO8601DateFormatter
+ _OBJC_CLASS_$_NSTimeZone
+ _objc_retainAutorelease
+ _os_transaction_create
CStrings:
+ "Accounts"
+ "ISO8601DateFormatter"
+ "OS_os_transaction"
+ "TB,R,N"
+ "TB,R,N,V_isSandbox"
+ "URL"
+ "UTC"
+ "_enqueueMetricsEventForAction:"
+ "_isSandbox"
+ "_processAssertion"
+ "_updateRequestWithAction:finishAction:"
+ "arrayForKey:"
+ "askToBadgeIconBundleIdentifier"
+ "askToUUIDForRequestIdentifier:"
+ "bagForProfile:profileVersion:processInfo:"
+ "bytes"
+ "calendarWithIdentifier:"
+ "com.apple.AskPermission.AskToBuy."
+ "com.apple.AskPermission.AskToResponseExtension.Approval"
+ "com.apple.Music"
+ "com.apple.iBooks"
+ "createdDateISO8601"
+ "currentProcess"
+ "dataUsingEncoding:"
+ "dateFormatter"
+ "effectiveGeometry"
+ "en_US_POSIX"
+ "host"
+ "initWithUUIDBytes:"
+ "isSandbox"
+ "isSandboxRequest"
+ "localeWithLocaleIdentifier:"
+ "manage-sandbox-account-url"
+ "manageSandboxAccountURL"
+ "modifiedDateISO8601"
+ "sandboxAccountsBag"
+ "sandboxBag"
+ "setAccountMediaType:"
+ "setCalendar:"
+ "setFormatOptions:"
+ "setLocale:"
+ "setTimeZone:"
+ "stringFromDate:"
+ "subscription"
+ "timeZoneWithAbbreviation:"
+ "trustedDomains"
+ "v32@0:8q16Q24"
+ "yyyy-MM-dd'T'HH:mm:ss.SZZZ"
- "@\"NSUUID\"16@0:8"
- "T@\"NSUUID\",R,N"
- "UUID"
- "YYYY-MM-dd'T'HH:mm:ss.SZZZ"
```
