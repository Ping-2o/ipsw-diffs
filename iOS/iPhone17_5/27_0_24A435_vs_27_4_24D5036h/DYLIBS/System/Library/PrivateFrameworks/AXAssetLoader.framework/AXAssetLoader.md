## AXAssetLoader

> `/System/Library/PrivateFrameworks/AXAssetLoader.framework/AXAssetLoader`

```diff

-3240.9.0.0.0
-  __TEXT.__text: 0x124d4
+3245.8.25.0.0
+  __TEXT.__text: 0x126b0
   __TEXT.__objc_methlist: 0x11cc
-  __TEXT.__const: 0xa0
+  __TEXT.__const: 0xa8
   __TEXT.__gcc_except_tab: 0x630
   __TEXT.__cstring: 0xccb
-  __TEXT.__oslogstring: 0xf78
+  __TEXT.__oslogstring: 0x1058
   __TEXT.__dlopen_cstrs: 0x1e6
   __TEXT.__unwind_info: 0x668
   __TEXT.__objc_stubs: 0x0

   __AUTH_CONST.__objc_intobj: 0xa8
   __AUTH_CONST.__auth_got: 0x0
   __DATA.__objc_ivar: 0xd4
-  __DATA.__data: 0x260
   __DATA.__bss: 0x40
   __DATA_DIRTY.__objc_data: 0x6e0
+  __DATA_DIRTY.__data: 0x260
   __DATA_DIRTY.__bss: 0x60
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /System/Library/PrivateFrameworks/SoftLinking.framework/SoftLinking
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: BA18340A-5EBD-35C0-B6FA-0C97D2DBBB44
+  UUID: 6CA2FF1D-B2DF-3B73-BD82-E2E011D86DA8
   Functions: 461
   Symbols:   913
-  CStrings:  217
+  CStrings:  219
 
Functions:
~ -[AXImageCaptionModelAssetPolicy assetsToDownloadFromRefreshedAssets:] : 1592 -> 1796
~ -[AXAssetMetadataStore requestAssertion:] : 192 -> 464
CStrings:
+ "ImageCaptionModel download evaluation. Refreshed: %lu, installed: %lu, downloadable: %lu. Assertions held: %lu version-locked, %lu upgradable"
+ "Requested assertion for %@ from %@. Store available: %d. Assertions now held: %lu"
```
