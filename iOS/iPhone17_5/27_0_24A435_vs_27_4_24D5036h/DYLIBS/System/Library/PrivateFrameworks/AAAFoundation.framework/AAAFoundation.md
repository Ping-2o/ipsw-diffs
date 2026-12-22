## AAAFoundation

> `/System/Library/PrivateFrameworks/AAAFoundation.framework/AAAFoundation`

```diff

-117.0.0.0.0
-  __TEXT.__text: 0x11df0
-  __TEXT.__objc_methlist: 0x1b4c
+117.250.4.0.0
+  __TEXT.__text: 0x122bc
+  __TEXT.__objc_methlist: 0x1bec
   __TEXT.__const: 0xd0
   __TEXT.__oslogstring: 0xd6e
-  __TEXT.__cstring: 0xfd8
+  __TEXT.__cstring: 0xff4
   __TEXT.__gcc_except_tab: 0x2bc
   __TEXT.__dlopen_cstrs: 0xac
-  __TEXT.__unwind_info: 0x6c8
+  __TEXT.__unwind_info: 0x6d0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xa70
+  __DATA_CONST.__const: 0xa78
   __DATA_CONST.__objc_classlist: 0x100
   __DATA_CONST.__objc_catlist: 0x58
   __DATA_CONST.__objc_protolist: 0x58
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1280
+  __DATA_CONST.__objc_selrefs: 0x12d8
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x78
   __DATA_CONST.__got: 0x350
   __AUTH_CONST.__const: 0x180
-  __AUTH_CONST.__cfstring: 0x1080
-  __AUTH_CONST.__objc_const: 0x3e88
+  __AUTH_CONST.__cfstring: 0x10c0
+  __AUTH_CONST.__objc_const: 0x3f78
   __AUTH_CONST.__objc_intobj: 0x48
-  __AUTH_CONST.__auth_got: 0x548
-  __AUTH.__objc_data: 0x4b0
-  __DATA.__objc_ivar: 0x1a4
+  __AUTH_CONST.__auth_got: 0x550
+  __DATA.__objc_ivar: 0x1b8
   __DATA.__data: 0x428
-  __DATA.__bss: 0xd8
-  __DATA_DIRTY.__objc_data: 0x550
+  __DATA.__bss: 0xe8
+  __DATA_DIRTY.__objc_data: 0xa00
   __DATA_DIRTY.__bss: 0x50
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics

   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
-  UUID: 658EF11D-2CA5-336B-9A7B-E3BADC222B21
-  Functions: 682
-  Symbols:   1434
-  CStrings:  269
+  UUID: 632ECF02-3E72-351F-B0A5-5805E5E2994E
+  Functions: 696
+  Symbols:   1457
+  CStrings:  271
 
Symbols:
+ +[AAFDeviceInfo _marketingNameFromAnswer:]
+ +[AAFDeviceInfo marketingName]
+ -[AAFTapToRadarHelper _ttrURLForRequest:]
+ -[AAFTapToRadarRequest attachmentURLs]
+ -[AAFTapToRadarRequest autoDiagnostics]
+ -[AAFTapToRadarRequest classification]
+ -[AAFTapToRadarRequest reproducibility]
+ -[AAFTapToRadarRequest setAttachmentURLs:]
+ -[AAFTapToRadarRequest setAutoDiagnostics:]
+ -[AAFTapToRadarRequest setClassification:]
+ -[AAFTapToRadarRequest setReproducibility:]
+ -[AAFTapToRadarRequest setSkipsConfirmationAlert:]
+ -[AAFTapToRadarRequest skipsConfirmationAlert]
+ GCC_except_table13
+ _MGCopyAnswer
+ _OBJC_IVAR_$_AAFTapToRadarRequest._attachmentURLs
+ _OBJC_IVAR_$_AAFTapToRadarRequest._autoDiagnostics
+ _OBJC_IVAR_$_AAFTapToRadarRequest._classification
+ _OBJC_IVAR_$_AAFTapToRadarRequest._reproducibility
+ _OBJC_IVAR_$_AAFTapToRadarRequest._skipsConfirmationAlert
+ __AFTTRAttachmentsKey
+ ___30+[AAFDeviceInfo marketingName]_block_invoke
+ _marketingName.onceToken
+ _marketingName.result
- GCC_except_table11
CStrings:
+ "Attachments"
+ "marketing-name"
```
