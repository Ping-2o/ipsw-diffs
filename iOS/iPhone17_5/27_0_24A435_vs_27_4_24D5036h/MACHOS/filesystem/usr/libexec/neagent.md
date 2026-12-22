## neagent

> `/usr/libexec/neagent`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-2340.0.0.0.4
-  __TEXT.__text: 0x1af1c
+2365.80.5.502.1
+  __TEXT.__text: 0x1b514
   __TEXT.__auth_stubs: 0x950
-  __TEXT.__objc_stubs: 0x25a0
-  __TEXT.__objc_methlist: 0x1210
-  __TEXT.__const: 0xf0
-  __TEXT.__gcc_except_tab: 0x6bc
-  __TEXT.__objc_methname: 0x2db5
-  __TEXT.__oslogstring: 0x3efa
-  __TEXT.__cstring: 0x18d3
+  __TEXT.__objc_stubs: 0x2760
+  __TEXT.__objc_methlist: 0x1228
+  __TEXT.__const: 0xe0
+  __TEXT.__gcc_except_tab: 0x6dc
+  __TEXT.__objc_methname: 0x2f8d
+  __TEXT.__oslogstring: 0x4046
+  __TEXT.__cstring: 0x18fd
   __TEXT.__objc_classname: 0x354
   __TEXT.__objc_methtype: 0xef8
-  __TEXT.__unwind_info: 0x430
+  __TEXT.__unwind_info: 0x448
   __DATA_CONST.__const: 0x690
   __DATA_CONST.__cfstring: 0xb00
   __DATA_CONST.__objc_classlist: 0x98
   __DATA_CONST.__objc_protolist: 0xb8
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x50
-  __DATA_CONST.__objc_superrefs: 0x68
+  __DATA_CONST.__objc_superrefs: 0x70
   __DATA_CONST.__objc_intobj: 0x90
   __DATA_CONST.__auth_got: 0x4b8
   __DATA_CONST.__got: 0x1f0
-  __DATA.__objc_const: 0x21e8
-  __DATA.__objc_selrefs: 0xd30
-  __DATA.__objc_ivar: 0x174
+  __DATA.__objc_const: 0x2250
+  __DATA.__objc_selrefs: 0xda0
+  __DATA.__objc_ivar: 0x180
   __DATA.__objc_data: 0x5f0
   __DATA.__data: 0x8a0
   __DATA.__bss: 0xe0

   - /System/Library/PrivateFrameworks/ProtocolBuffer.framework/ProtocolBuffer
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 13ED070B-3D9E-3B99-BCF3-A1DC299F32D8
-  Functions: 362
+  UUID: 99BB036A-09ED-306C-8559-66F5081FA823
+  Functions: 365
   Symbols:   218
-  CStrings:  1175
+  CStrings:  1197
 
CStrings:
+ "%@ extension [%@] exited during the update, notify that extension failed"
+ "%@ update for extension [%@] did not complete within %d seconds"
+ "%@: %s - Register with PIR Server (group <%@> use case <%@> PrivacyProxyFailOpen <%d> serverURL <%@> privacyPassIssuer <%@> pirEnforceSecurity <%d>"
+ "%@: %s - pirPrivacyPassIssuerURL does not match NSPIRConfiguration.PrivacyPassIssuerURL for %@"
+ "%@: %s - pirServerURL does not match NSPIRConfiguration.PIRServerURL for %@"
+ "-[NEPIRChecker validatePIRConfiguration:]"
+ "_appsUpdateTimer"
+ "_pirEnforceSecurity"
+ "_providerActiveAtUpdateStart"
+ "appsUpdateEnding"
+ "appsUpdateStarted"
+ "infoPlistPIRServerURL"
+ "infoPlistPrivacyPassIssuerURL"
+ "initWithKeyExpirationMinutes:keyRotationBeforeExpirationMinutes:keyRotationIgnoreMissingEvaluationKey:useCases:networkConfig:requirePowerOfTwoShardCount:"
+ "pluginType"
+ "queue"
+ "sendFailedTimer"
+ "setAppsUpdateEnding:"
+ "setAppsUpdateStarted:"
+ "setPirPrivacyPassIssuerURL:"
+ "setPirServerURL:"
+ "setSendFailedTimer:"
+ "setUseUserTierTokenKey:"
- "%@: %s - Register with PIR Server (group <%@> use case <%@> PrivacyProxyFailOpen <%d> serverURL <%@> privacyPassIssuer <%@>"
```
