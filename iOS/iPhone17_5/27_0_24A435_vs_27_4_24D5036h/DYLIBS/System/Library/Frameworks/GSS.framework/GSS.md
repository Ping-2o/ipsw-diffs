## GSS

> `/System/Library/Frameworks/GSS.framework/GSS`

```diff

-725.0.12.0.0
-  __TEXT.__text: 0x27fe0
+725.80.8.0.0
+  __TEXT.__text: 0x282cc
   __TEXT.__const: 0x44a
   __TEXT.__cstring: 0x3b55
   __TEXT.__oslogstring: 0xb

   __AUTH_CONST.__const: 0x2b8
   __AUTH_CONST.__cfstring: 0x8a0
   __AUTH_CONST.__auth_got: 0xf78
-  __AUTH.__data: 0x1360
-  __DATA.__data: 0xd10
+  __AUTH.__thread_vars: 0x18
+  __AUTH.__thread_bss: 0x4
+  __DATA.__data: 0x168
   __DATA.__bss: 0x28c
   __DATA.__common: 0x94
+  __DATA_DIRTY.__data: 0x1f08
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Security.framework/Security
   - /System/Library/PrivateFrameworks/CommonAuth.framework/CommonAuth

   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libheimdal-asn1.dylib
   - /usr/lib/libresolv.9.dylib
-  UUID: 0ED9EE1E-8FA2-3A41-870D-8BDD29F4633E
-  Functions: 673
-  Symbols:   1523
+  UUID: 7AD430FC-B3E4-3F6D-A3AA-2C4C19027B61
+  Functions: 674
+  Symbols:   1527
   CStrings:  592
 
Symbols:
+ __tlv_bootstrap
+ _spnego_accept_depth
+ _spnego_accept_depth$tlv$init
+ _verify_mech_token
```
