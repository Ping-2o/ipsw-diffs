## FindMyDeviceSharedConfigurationXPCService

> `/System/Library/PrivateFrameworks/FindMyDevice.framework/XPCServices/FindMyDeviceSharedConfigurationXPCService.xpc/FindMyDeviceSharedConfigurationXPCService`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_entry`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA.__objc_data`

```diff

-482.30.6.14.19
-  __TEXT.__text: 0x1bc50
-  __TEXT.__auth_stubs: 0xef0
-  __TEXT.__objc_stubs: 0x920
-  __TEXT.__objc_methlist: 0x264
-  __TEXT.__const: 0x968
-  __TEXT.__cstring: 0x454
-  __TEXT.__swift5_typeref: 0x51c
-  __TEXT.__objc_methname: 0x9fe
-  __TEXT.__swift5_capture: 0x328
-  __TEXT.__objc_methtype: 0x2df
-  __TEXT.__oslogstring: 0x9b2
+482.32.9.13.8
+  __TEXT.__text: 0x1adac
+  __TEXT.__auth_stubs: 0xf20
+  __TEXT.__objc_stubs: 0x8a0
+  __TEXT.__objc_methlist: 0x234
+  __TEXT.__const: 0xaa8
+  __TEXT.__cstring: 0x481
+  __TEXT.__swift5_typeref: 0x4f4
+  __TEXT.__objc_methname: 0x918
+  __TEXT.__swift5_capture: 0x298
+  __TEXT.__oslogstring: 0x980
+  __TEXT.__objc_methtype: 0x285
+  __TEXT.__constg_swiftt: 0x1e0
+  __TEXT.__swift5_fieldmd: 0x1e0
   __TEXT.__objc_classname: 0x147
-  __TEXT.__constg_swiftt: 0x188
-  __TEXT.__swift5_reflstr: 0x1f7
-  __TEXT.__swift5_fieldmd: 0x1bc
+  __TEXT.__swift5_reflstr: 0x1b7
   __TEXT.__swift5_builtin: 0x28
   __TEXT.__swift5_assocty: 0x90
-  __TEXT.__swift5_proto: 0x4c
-  __TEXT.__swift5_types: 0x24
-  __TEXT.__swift_as_entry: 0x20
-  __TEXT.__swift_as_ret: 0x24
-  __TEXT.__swift_as_cont: 0x5c
+  __TEXT.__swift5_proto: 0x50
+  __TEXT.__swift5_types: 0x2c
+  __TEXT.__swift_as_entry: 0x48
+  __TEXT.__swift_as_ret: 0x50
+  __TEXT.__swift_as_cont: 0x88
+  __TEXT.__swift5_protos: 0x4
   __TEXT.__swift5_entry: 0x8
-  __TEXT.__unwind_info: 0x480
-  __TEXT.__eh_frame: 0x6d8
-  __DATA_CONST.__const: 0xa00
+  __TEXT.__unwind_info: 0x540
+  __TEXT.__eh_frame: 0xa40
+  __DATA_CONST.__const: 0x898
   __DATA_CONST.__objc_classlist: 0x10
   __DATA_CONST.__objc_protolist: 0x30
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x18
-  __DATA_CONST.__auth_got: 0x780
-  __DATA_CONST.__got: 0x268
-  __DATA_CONST.__auth_ptr: 0x2d8
-  __DATA.__objc_const: 0x6b8
-  __DATA.__objc_selrefs: 0x350
+  __DATA_CONST.__auth_got: 0x798
+  __DATA_CONST.__got: 0x2d8
+  __DATA_CONST.__auth_ptr: 0x2e0
+  __DATA.__objc_const: 0x668
+  __DATA.__objc_selrefs: 0x320
   __DATA.__objc_data: 0x170
-  __DATA.__data: 0x450
+  __DATA.__data: 0x468
   __DATA.__common: 0x28
   __DATA.__bss: 0xa40
   - /System/Library/Frameworks/Accounts.framework/Accounts

   - /usr/lib/swift/libswiftCoreLocation.dylib
   - /usr/lib/swift/libswiftDispatch.dylib
   - /usr/lib/swift/libswiftObjectiveC.dylib
-  - /usr/lib/swift/libswiftSynchronization.dylib
   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 82E48559-F7F5-35DF-910E-2B81EB0CC61D
+  UUID: 5856F7E3-055D-3A2E-A683-A5A97C8D1487
   Functions: 380
-  Symbols:   175
-  CStrings:  229
+  Symbols:   170
+  CStrings:  221
 
Symbols:
+ _swift_arrayInitWithCopy
+ _swift_retain_x22
- __swiftEmptySetSingleton
- _objc_retain_x27
- _os_unfair_lock_lock
- _os_unfair_lock_unlock
- _swift_retain_x23
- _swift_retain_x24
- _swift_retain_x26
CStrings:
+ "getTheftAndLossCoverage(serialNumber:)"
+ "getTheftAndLossCoverage(udid:)"
+ "rdar://187622475 fix build: accepted XPC connection from pid %d"
+ "rdar://187622475: FindMyBase absent -> plain Task fallback"
+ "rdar://187622475: FindMyBase present -> Transaction.asyncTask"
+ "rdar://187622475: getTheftAndLossCoverage(serialNumber:) body entered"
- "Could not find device attributes for serial number: %s"
- "Failed to get device coverage for serialNumber: %s"
- "Failed to get device coverage for serialNumber: %s, error: %@"
- "Find My is off, removing this device's serialNumber from repair lookup"
- "Found device coverage: %{bool}d, for serialNumber: %s"
- "deviceAttributes(serialNumbers:)"
- "getDevicesInRepairFromSerialNumbers:reply:"
- "getKeepActivationLockedDuringEACSForSerialNumber:reply:"
- "initWithMatchingSerialNumbers:type:"
- "keepActivationLockedDuringEACS"
- "repairState"
- "serialNumber"
- "v32@0:8@\"NSSet\"16@?<v@?@\"NSSet\"@\"NSError\">24"
- "v32@0:8@\"NSString\"16@?<v@?@\"NSNumber\"@\"NSError\">24"
```
