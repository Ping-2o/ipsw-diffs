## IMTransferAgent

> `/System/Library/PrivateFrameworks/IMTransferAgent.framework/IMTransferAgent`

```diff

-1491.100.1.2.25
-  __TEXT.__text: 0x16c1c
-  __TEXT.__objc_methlist: 0xa84
-  __TEXT.__const: 0x110
-  __TEXT.__gcc_except_tab: 0x1720
-  __TEXT.__cstring: 0xbb3
-  __TEXT.__oslogstring: 0x2a69
-  __TEXT.__unwind_info: 0x588
+1491.400.2.0.0
+  __TEXT.__text: 0x17e44
+  __TEXT.__objc_methlist: 0xa9c
+  __TEXT.__const: 0x118
+  __TEXT.__gcc_except_tab: 0x187c
+  __TEXT.__cstring: 0xc24
+  __TEXT.__oslogstring: 0x2f61
+  __TEXT.__unwind_info: 0x5b8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x830
+  __DATA_CONST.__const: 0x8c8
   __DATA_CONST.__objc_classlist: 0x40
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xd70
+  __DATA_CONST.__objc_selrefs: 0xda0
   __DATA_CONST.__objc_superrefs: 0x28
   __DATA_CONST.__objc_arraydata: 0x8
-  __DATA_CONST.__got: 0x390
+  __DATA_CONST.__got: 0x3b0
   __AUTH_CONST.__const: 0x100
-  __AUTH_CONST.__cfstring: 0xda0
+  __AUTH_CONST.__cfstring: 0xde0
   __AUTH_CONST.__objc_const: 0xdb0
-  __AUTH_CONST.__objc_intobj: 0x48
+  __AUTH_CONST.__objc_intobj: 0x78
   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__auth_got: 0x0
   __AUTH.__objc_data: 0xa0

   - /System/Library/PrivateFrameworks/Marco.framework/Marco
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: F52FDA41-4E42-3B22-B817-8DD2727C3631
-  Functions: 250
-  Symbols:   263
-  CStrings:  352
+  UUID: 56B246CD-4C11-31C8-9512-EC65CB6FED9D
+  Functions: 256
+  Symbols:   271
+  CStrings:  367
 
Symbols:
+ _IMIsCommSafetySensitiveFromSCSensitivityAnalysis
+ _IMMMCSForceFallbackPathForTesting
+ _IMMMCSRegionStoreFeatureEnabled
+ _IMMMCSResponseRequiresFailure
+ _IMShouldDisableMMCSFallbackForRegion
+ _IMStringFromCommSafetyEnablementGroup
+ _IMTransferAgentErrorDomain
+ _IMTransferAgentErrorFZErrorTypeKey
+ _NSLocalizedDescriptionKey
+ _OBJC_CLASS_$_IMRegionConnectionPolicy
- _IMCommSafetyStateFromSCSensitivityAnalysis
- _objc_retain_x4
CStrings:
+ "  ** Encryption failed (errorType: %d) - failing without upload. path: %@ transferID: %@"
+ "  ** File is empty or unreadable - failing without upload. path: %@ transferID: %@ topic: %@"
+ "About to construct the nickname with contentSafetyEnablementGroup: %@"
+ "Avatar image safety check was skipped, comm safety check group setting: %@. Creating IMNicknameAvatarImage."
+ "Avatar image was checked for sensitive content. Is sensitive: %{BOOL}d, error: %@"
+ "Download %@ file size %llu -> request priority %ld"
+ "Failed to encrypt the file for upload"
+ "Failing download for transfer %@ rather than falling back to the unoptimized MMCS path in a region that disallows it."
+ "Failing upload for transfer %@ as MMCS reports a protocol file size of 0."
+ "Failing upload for transfer %@ rather than falling back to the unoptimized MMCS path in a region that disallows it."
+ "Ignoring the AuthGet opt-out for download with GUID %@: region disallows the MMCS fallback."
+ "Ignoring the AuthPut opt-out for upload with GUID %@: region disallows the MMCS fallback."
+ "Madrid did not preauthorize ('cV': %tu); failing download rather than falling back to the unoptimized MMCS path in a region that disallows it (transfer: %@)"
+ "Madrid did not preauthorize ('cV': %tu); failing upload rather than falling back to the unoptimized MMCS path in a region that disallows it (transfer: %@)"
+ "Refusing to upload a zero-length or unreadable file"
+ "Region disallows the MMCS fallback; refusing the unoptimized MMCS path for this transfer."
+ "Wallpaper image was checked for sensitive content. Is sensitive: %{BOOL}d, error: %@"
+ "Wallpaper safety check was skipped, comm safety check group setting: %@. Creating IMWallpaper."
+ "We will not try to re-upload as the file is empty"
+ "Withholding Madrid content headers to force the MMCS fallback path due to user default."
+ "com.apple.private.alloy.proxiedcrashcopier.icloud"
- "About to construct the nickname with contentSafetyEnablementGroup: %ld"
- "Avatar image safety check was skipped, comm safety check group setting: %ld. Creating IMNicknameAvatarImage."
- "Avatar image was checked for sensitive content. Is sensitive: %d, error: %@"
- "IMTransferAgentErrorDomain"
- "Wallpaper image was checked for sensitive content. Is sensitive: %d, error: %@"
- "Wallpaper safety check was skipped, comm safety check group setting: %ld. Creating IMWallpaper."
```
