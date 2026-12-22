## com.apple.dt.instruments.dtsecurity

> `/System/Library/PrivateFrameworks/DVTInstrumentsFoundation.framework/XPCServices/com.apple.dt.instruments.dtsecurity.xpc/com.apple.dt.instruments.dtsecurity`

### Sections with Same Size but Changed Content

- `__TEXT.__gcc_except_tab`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_mpenum`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`

```diff

-64578.160.1.0.0
-  __TEXT.__text: 0x11a10
-  __TEXT.__auth_stubs: 0x16d0
-  __TEXT.__objc_stubs: 0x12c0
-  __TEXT.__objc_methlist: 0x5c0
-  __TEXT.__const: 0x492
-  __TEXT.__oslogstring: 0x12cc
-  __TEXT.__cstring: 0x1216
+64579.9.1.0.0
+  __TEXT.__text: 0x127d4
+  __TEXT.__auth_stubs: 0x17a0
+  __TEXT.__objc_stubs: 0x1300
+  __TEXT.__objc_methlist: 0x5b8
+  __TEXT.__const: 0x4c2
+  __TEXT.__oslogstring: 0x136c
+  __TEXT.__cstring: 0x12e6
   __TEXT.__objc_classname: 0x15f
-  __TEXT.__objc_methtype: 0x2c1
+  __TEXT.__objc_methtype: 0x2d0
   __TEXT.__gcc_except_tab: 0x3c0
-  __TEXT.__objc_methname: 0x13c5
-  __TEXT.__constg_swiftt: 0x140
-  __TEXT.__swift5_typeref: 0xa0
-  __TEXT.__swift5_reflstr: 0x2c4
-  __TEXT.__swift5_fieldmd: 0x23c
+  __TEXT.__objc_methname: 0x13b5
+  __TEXT.__swift5_typeref: 0xda
+  __TEXT.__constg_swiftt: 0x180
+  __TEXT.__swift5_reflstr: 0x2f4
+  __TEXT.__swift5_fieldmd: 0x274
+  __TEXT.__swift5_builtin: 0x28
   __TEXT.__swift5_proto: 0x20
-  __TEXT.__swift5_types: 0x20
+  __TEXT.__swift5_types: 0x28
   __TEXT.__swift5_assocty: 0x18
-  __TEXT.__swift5_builtin: 0x14
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__unwind_info: 0x550
-  __TEXT.__eh_frame: 0x160
-  __DATA_CONST.__const: 0xec0
-  __DATA_CONST.__cfstring: 0xa40
+  __TEXT.__unwind_info: 0x598
+  __TEXT.__eh_frame: 0x1f0
+  __DATA_CONST.__const: 0xf40
+  __DATA_CONST.__cfstring: 0xb20
   __DATA_CONST.__objc_classlist: 0x60
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8

   __DATA_CONST.__objc_intobj: 0x198
   __DATA_CONST.__objc_arraydata: 0x60
   __DATA_CONST.__objc_arrayobj: 0x18
-  __DATA_CONST.__auth_got: 0xb80
-  __DATA_CONST.__got: 0x1d0
-  __DATA_CONST.__auth_ptr: 0xd8
-  __DATA.__objc_const: 0xec0
-  __DATA.__objc_selrefs: 0x5a8
+  __DATA_CONST.__auth_got: 0xbe8
+  __DATA_CONST.__got: 0x1e8
+  __DATA_CONST.__auth_ptr: 0xf0
+  __DATA.__objc_const: 0xe40
+  __DATA.__objc_selrefs: 0x5b0
   __DATA.__objc_ivar: 0x7c
-  __DATA.__objc_data: 0x508
-  __DATA.__data: 0x280
+  __DATA.__objc_data: 0x4d8
+  __DATA.__data: 0x310
   __DATA.__bss: 0x4e0
   __DATA.__common: 0x18
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 817046D6-8E74-3C50-BE92-A092246479C8
-  Functions: 395
-  Symbols:   456
-  CStrings:  589
+  UUID: 4A73D1CF-1D32-3A7E-9809-0440EFF7FD5D
+  Functions: 410
+  Symbols:   477
+  CStrings:  595
 
Symbols:
+ _CFBooleanGetTypeID
+ _CFBooleanGetValue
+ _CFGetTypeID
+ _DVTAuditedCodeValidlyHoldsEntitlement
+ _OBJC_CLASS_$_NSCharacterSet
+ _SecTaskCopyValueForEntitlement
+ _SecTaskCreateWithAuditToken
+ _os_unfair_lock_lock
+ _os_unfair_lock_unlock
+ _os_variant_allows_internal_security_policies
+ _swift_cvw_assignWithCopy
+ _swift_cvw_assignWithTake
+ _swift_cvw_destroy
+ _swift_cvw_initStructMetadataWithLayoutString
+ _swift_cvw_initWithCopy
+ _swift_cvw_initWithTake
+ _swift_cvw_initializeBufferWithCopyOfBuffer
+ _swift_getEnumTagSinglePayloadGeneric
+ _swift_getForeignTypeMetadata
+ _swift_release_x25
+ _swift_retain_x23
+ _swift_storeEnumTagSinglePayloadGeneric
+ _xpc_connection_get_audit_token
- _swift_release_x24
- _swift_updateClassMetadata2
CStrings:
+ "\"\\"
+ "B32@0:8@16^@24"
+ "DVTEntitlementCheck"
+ "Denying connection from process (%d : %p) because it does not validly hold the entitlement: %{public}s"
+ "characterSetWithCharactersInString:"
+ "invalid entitlement name: contains a quote or backslash"
+ "lockedState"
+ "rangeOfCharacterFromSet:"
+ "startRecordingWithConfiguration:error:"
+ "the audited process does not hold %@"
+ "the audited process holds %@ but is neither a platform binary nor debuggable (%#x)"
+ "the entitlement name was missing or malformed"
+ "unable to inspect the audited process"
+ "unable to read the audited process' code signing status"
- "com_apple_dt_instruments_dtsecurity.ProcessorTraceRecorder"
- "configuration"
- "currentLiveRecording"
- "initWithConfiguration:"
- "logger"
- "signposter"
- "startRecordingAndReturnError:"
- "state"
```
