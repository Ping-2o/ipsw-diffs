## libSecureMAHelper.dylib

> `/usr/lib/libSecureMAHelper.dylib`

```diff

-2215.0.20.0.0
-  __TEXT.__text: 0x1e540
+2215.80.2.0.0
+  __TEXT.__text: 0x1eca4
   __TEXT.__objc_methlist: 0x57c
   __TEXT.__const: 0x510
-  __TEXT.__cstring: 0x6e91
+  __TEXT.__cstring: 0x7023
   __TEXT.__oslogstring: 0x2e25
   __TEXT.__gcc_except_tab: 0x9a8
   __TEXT.__unwind_info: 0x538

   __DATA_CONST.__const: 0xc50
   __DATA_CONST.__objc_classlist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x868
+  __DATA_CONST.__objc_selrefs: 0x870
   __DATA_CONST.__objc_superrefs: 0x28
-  __DATA_CONST.__objc_arraydata: 0x340
+  __DATA_CONST.__objc_arraydata: 0x350
   __DATA_CONST.__got: 0x2d0
   __AUTH_CONST.__const: 0x470
-  __AUTH_CONST.__cfstring: 0x7920
+  __AUTH_CONST.__cfstring: 0x7a60
   __AUTH_CONST.__objc_const: 0x6e8
   __AUTH_CONST.__objc_intobj: 0x948
-  __AUTH_CONST.__objc_arrayobj: 0x108
+  __AUTH_CONST.__objc_arrayobj: 0x138
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x688
+  __AUTH_CONST.__auth_got: 0x680
   __AUTH.__objc_data: 0x190
   __DATA.__objc_ivar: 0x38
   __DATA.__data: 0xb8

   - /usr/lib/libauthinstall.dylib
   - /usr/lib/libimage4.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: C9BA5DF6-C101-35C2-9BAD-C2ECED1235AB
-  Functions: 431
+  UUID: ACBCEBD7-B7B7-3A48-A0BB-3D1485E412F3
+  Functions: 432
   Symbols:   853
-  CStrings:  1217
+  CStrings:  1227
 
Symbols:
+ _isDownloadErrorNetworkConnectivityError
- _MAPreferencesIsVerboseLoggingEnabled
Functions:
~ _getPathToAssetWithPurpose : 512 -> 504
~ _isDirStatsEnabledForDirectory : 424 -> 396
+ _isDownloadErrorNetworkConnectivityError
~ -[SecureMobileAssetBundle bundleAccessPermitted:] : 1548 -> 2980
CStrings:
+ "AssetBundle"
+ "Compatibility versions mismatch"
+ "CryptexCompatibilityVersion"
+ "CryptexInfo %@ key is missing required %@ key."
+ "CryptexInfo plist is missing required %@ key."
+ "Guardrail framework does not have a valid on-disk type descriptor."
+ "Guardrail framework's type descriptor is missing required %@ key."
+ "Secure"
+ "SystemCompatibilityVersion"
+ "com.apple.MobileAsset.CN.Guardrail"
+ "com.apple.MobileAsset.CN.GuardrailFramework"
- "SecureMA"
```
