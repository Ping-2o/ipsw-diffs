## AppSSOCore

> `/System/Library/PrivateFrameworks/AppSSOCore.framework/AppSSOCore`

```diff

-643.0.47.0.0
-  __TEXT.__text: 0x114bc
-  __TEXT.__objc_methlist: 0x1214
+643.80.6.0.0
+  __TEXT.__text: 0x115a4
+  __TEXT.__objc_methlist: 0x121c
   __TEXT.__const: 0x120
-  __TEXT.__cstring: 0x18de
-  __TEXT.__oslogstring: 0x185d
+  __TEXT.__cstring: 0x1908
+  __TEXT.__oslogstring: 0x18a0
   __TEXT.__gcc_except_tab: 0x1b8
   __TEXT.__unwind_info: 0x510
   __TEXT.__objc_stubs: 0x0

   __DATA_CONST.__objc_classlist: 0x98
   __DATA_CONST.__objc_protolist: 0x30
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x9a0
+  __DATA_CONST.__objc_selrefs: 0x9a8
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x78
   __DATA_CONST.__objc_arraydata: 0x108

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 9BB65666-D458-364B-B867-3A14C2BB218D
-  Functions: 513
-  Symbols:   904
-  CStrings:  319
+  UUID: CFE383F5-B0BE-31BE-B677-54C9758351AF
+  Functions: 515
+  Symbols:   905
+  CStrings:  321
 
Symbols:
+ +[SOUtils shouldTrustSuppliedAuditTokenFromPeerBundleIdentifier:suppliedTokenData:peerIsSocketDelegate:]
Functions:
~ +[SOUtils checkSignatureOfFile:teamIdentifier:trusted:signedBySet:certificates:error:] : 1044 -> 1040
+ +[SOUtils shouldTrustSuppliedAuditTokenFromPeerBundleIdentifier:suppliedTokenData:peerIsSocketDelegate:]
+ +[SOUtils shouldTrustSuppliedAuditTokenFromPeerBundleIdentifier:suppliedTokenData:peerIsSocketDelegate:].cold.1
CStrings:
+ "%{public}@ supplied an audit token without %{public}s, ignoring it"
+ "com.apple.private.network.socket-delegate"
```
