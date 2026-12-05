## studentd

> `/usr/libexec/studentd`

### Sections with Same Size but Changed Content

- `__TEXT.__gcc_except_tab`
- `__TEXT.__swift5_fieldmd`
- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_types`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__auth_ptr`

```diff

-148.60.6.0.0
-  __TEXT.__text: 0xe390c
+148.62.1.0.0
+  __TEXT.__text: 0xe4910
   __TEXT.__auth_stubs: 0x2050
-  __TEXT.__objc_stubs: 0x139a0
-  __TEXT.__objc_methlist: 0xb87c
-  __TEXT.__objc_methname: 0x1af77
-  __TEXT.__objc_classname: 0x2fad
-  __TEXT.__objc_methtype: 0x4577
-  __TEXT.__cstring: 0x66f9
-  __TEXT.__const: 0x1d88
-  __TEXT.__oslogstring: 0x7cc2
+  __TEXT.__objc_stubs: 0x13860
+  __TEXT.__objc_methlist: 0xb7f4
+  __TEXT.__objc_methname: 0x1ae27
+  __TEXT.__objc_classname: 0x2fcd
+  __TEXT.__objc_methtype: 0x4557
+  __TEXT.__cstring: 0x6739
+  __TEXT.__const: 0x1e08
+  __TEXT.__oslogstring: 0x7d62
   __TEXT.__gcc_except_tab: 0x758
   __TEXT.__ustring: 0x788
-  __TEXT.__swift5_typeref: 0xfc7
-  __TEXT.__constg_swiftt: 0xb28
+  __TEXT.__swift5_typeref: 0x1053
+  __TEXT.__constg_swiftt: 0xb30
   __TEXT.__swift5_fieldmd: 0x71c
   __TEXT.__swift5_builtin: 0x50
   __TEXT.__swift5_reflstr: 0x74a
   __TEXT.__swift5_assocty: 0x78
-  __TEXT.__swift5_capture: 0xa60
+  __TEXT.__swift5_capture: 0xa9c
   __TEXT.__swift5_proto: 0xa0
   __TEXT.__swift5_types: 0x94
-  __TEXT.__swift_as_entry: 0x1b0
-  __TEXT.__swift_as_ret: 0x23c
-  __TEXT.__swift_as_cont: 0x4c0
-  __TEXT.__unwind_info: 0x4788
-  __TEXT.__eh_frame: 0x5d48
-  __DATA_CONST.__const: 0x4f28
-  __DATA_CONST.__cfstring: 0x4760
-  __DATA_CONST.__objc_classlist: 0x9c0
+  __TEXT.__swift_as_entry: 0x1bc
+  __TEXT.__swift_as_ret: 0x250
+  __TEXT.__swift_as_cont: 0x4d0
+  __TEXT.__unwind_info: 0x4810
+  __TEXT.__eh_frame: 0x5f78
+  __DATA_CONST.__const: 0x4fd0
+  __DATA_CONST.__cfstring: 0x4780
+  __DATA_CONST.__objc_classlist: 0x9c8
   __DATA_CONST.__objc_catlist: 0x80
   __DATA_CONST.__objc_protolist: 0x308
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x58
-  __DATA_CONST.__objc_superrefs: 0x8b0
+  __DATA_CONST.__objc_superrefs: 0x8b8
   __DATA_CONST.__objc_arraydata: 0x9f0
   __DATA_CONST.__objc_dictobj: 0x17c0
   __DATA_CONST.__objc_intobj: 0x1e0
   __DATA_CONST.__objc_arrayobj: 0x60
   __DATA_CONST.__objc_doubleobj: 0x40
   __DATA_CONST.__auth_got: 0x1038
-  __DATA_CONST.__got: 0x1558
+  __DATA_CONST.__got: 0x1550
   __DATA_CONST.__auth_ptr: 0x378
-  __DATA.__objc_const: 0x16fc8
-  __DATA.__objc_selrefs: 0x57c0
-  __DATA.__objc_ivar: 0xa64
-  __DATA.__objc_data: 0x65d8
-  __DATA.__data: 0x32d0
-  __DATA.__bss: 0x1c10
+  __DATA.__objc_const: 0x17040
+  __DATA.__objc_selrefs: 0x5770
+  __DATA.__objc_ivar: 0xa5c
+  __DATA.__objc_data: 0x6630
+  __DATA.__data: 0x32e8
+  __DATA.__bss: 0x1c30
   __DATA.__common: 0x68
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/AVRouting.framework/AVRouting

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 5600
-  Symbols:   1326
-  CStrings:  6069
+  Functions: 5612
+  Symbols:   1325
+  CStrings:  6066
 
Symbols:
+ _CRKDeviceAppLockedApplicationsKey
- _OBJC_CLASS_$_DMFOpenAppRequest
- _OBJC_CLASS_$_DMFStartAppLockRequest
CStrings:
+ "%{public}s is now active"
+ "-[STUStartAppLockOperation performRequest:]"
+ "Active apps: %{public}s"
+ "Adding Guided Browser to the existing app lock: %{public}s"
+ "B40@0:8@16^@24@?32"
+ "BundleIdentifiers"
+ "Exiting wait for %{public}s without it having become active"
+ "STUAppLockedApplicationsPropertyProvider"
+ "STUAppLockedApplicationsPropertyProvider.m"
+ "STUWillRestrictAppsNotificationName"
+ "T@\"NSArray\",C,N"
+ "TB,N,GareAppsRestricted,V_appsRestricted"
+ "Waiting for %{public}s to become active"
+ "_appsRestricted"
+ "addsToExistingAppLock"
+ "appLockedApplications"
+ "appLockedApplications = %{public}@"
+ "appsRestricted"
+ "areAppsRestricted"
+ "hasPostedWillRestrictAppsNotification"
+ "request.bundleIdentifiers"
+ "setAddsToExistingAppLock:"
+ "setAppLockedApplications:"
+ "setAppsRestricted:"
+ "transferLockWithRequest:error:completion:"
+ "willRestrictApps:"
- "%{public}@: App Locked: %{public}@. Open Apps: %{public}@"
- "%{public}@: Device already locked to %{public}@ nothing to do"
- "+[STUOpenAppOperation crkOpenAppRequestFromRequest:]"
- "@\"CRKOpenAppRequest\""
- "B48@0:8@16@24^@32@?40"
- "STUStartAppLockOperationContext"
- "T@\"CRKOpenAppRequest\",&,N,V_backingOpenAppRequest"
- "TB,N,GisAppLocked,V_appLocked"
- "_appLocked"
- "_backingOpenAppRequest"
- "appLockOperationFailed:"
- "backingOpenAppRequest"
- "beginObservingDevice"
- "bundleIdentifierForRequest:"
- "bundleIdentifiersForRequest:"
- "crkOpenAppRequestFromDMFRequest:"
- "crkOpenAppRequestFromRequest:"
- "endObservingDevice"
- "isDMFRequest"
- "isDMFRequest:"
- "isTargetBundleIdentifierOpen"
- "isValidRequestClass:"
- "mIsObservingDevice"
- "primaryBundleIdentifier"
- "primaryBundleIdentifierForRequest:"
- "setBackingOpenAppRequest:"
- "setLockInApp:"
- "trackLongRunningOperation:"
- "transferLockToBundleIdentifiers:primaryBundleIdentifier:error:completion:"
```
