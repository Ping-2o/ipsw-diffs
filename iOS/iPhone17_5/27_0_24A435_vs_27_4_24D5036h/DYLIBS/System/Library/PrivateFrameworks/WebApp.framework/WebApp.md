## WebApp

> `/System/Library/PrivateFrameworks/WebApp.framework/WebApp`

```diff

-625.1.29.10.29
-  __TEXT.__text: 0x3330
-  __TEXT.__objc_methlist: 0x844
-  __TEXT.__cstring: 0x23c
-  __TEXT.__const: 0x48
+626.2.3.10.3
+  __TEXT.__text: 0x37a8
+  __TEXT.__objc_methlist: 0x864
+  __TEXT.__cstring: 0x236
+  __TEXT.__const: 0x50
   __TEXT.__gcc_except_tab: 0x68
-  __TEXT.__oslogstring: 0x194
+  __TEXT.__oslogstring: 0x2bb
   __TEXT.__dlopen_cstrs: 0x56
-  __TEXT.__unwind_info: 0x188
+  __TEXT.__unwind_info: 0x198
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x168
+  __DATA_CONST.__const: 0x148
   __DATA_CONST.__objc_classlist: 0x40
   __DATA_CONST.__objc_protolist: 0x30
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x800
+  __DATA_CONST.__objc_selrefs: 0x870
   __DATA_CONST.__objc_superrefs: 0x28
   __DATA_CONST.__got: 0x108
-  __AUTH_CONST.__const: 0x60
-  __AUTH_CONST.__cfstring: 0x1c0
-  __AUTH_CONST.__objc_const: 0x1420
+  __AUTH_CONST.__const: 0x40
+  __AUTH_CONST.__cfstring: 0x200
+  __AUTH_CONST.__objc_const: 0x1440
   __AUTH_CONST.__auth_got: 0x0
   __AUTH.__objc_data: 0x280
-  __DATA.__objc_ivar: 0x78
+  __DATA.__objc_ivar: 0x7c
   __DATA.__data: 0x240
   __DATA.__bss: 0x30
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/SpringBoardServices.framework/SpringBoardServices
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 1AA6038C-40E8-3C2B-B18D-830CEB589F32
-  Functions: 83
-  Symbols:   324
-  CStrings:  36
+  UUID: 02CB398E-9C4D-3B53-BE75-2BB2F325766F
+  Functions: 86
+  Symbols:   329
+  CStrings:  38
 
Symbols:
+ -[WebAppSceneDelegate _isGuidedBrowserSceneFocused:]
+ -[WebAppViewController didRotateFromInterfaceOrientation:]
+ -[WebAppViewController preferredVerticalBarBehavior]
+ GCC_except_table24
+ GCC_except_table30
+ _OBJC_IVAR_$_WebAppSceneDelegate._requestedSceneDestruction
+ _objc_release_x27
+ _objc_release_x28
+ _objc_retainAutorelease
+ _webClipIdentifierFromPersistentIdentifier
- GCC_except_table22
- GCC_except_table28
- ___58-[WebAppSceneDelegate scene:willConnectToSession:options:]_block_invoke
- ___block_descriptor_32_e17_v16?0"NSError"8l
- _objc_retain_x25
CStrings:
+ "%s.%@"
+ "(nil)"
+ "No installed web clip for scene %{public}@ (source application: %{public}@, URL scheme: %{public}@, notification target: %{public}@, shortcut: %{public}@, activity: %{public}@)"
+ "Web app scene %{public}@ became active with missing web clip properties (requested destruction: %{BOOL}d, web clip: %{BOOL}d, identifier: %{BOOL}d, URL: %{BOOL}d, title: %{BOOL}d)"
- "Failed to destroy duplicate Guided Browsing scene: %{public}@"
- "v16@?0@\"NSError\"8"
```
