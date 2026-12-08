## momentslited

> `/usr/libexec/momentslited`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__data`

```diff

 504.0.8.0.0
-  __TEXT.__text: 0xb0b0
+  __TEXT.__text: 0xb118
   __TEXT.__auth_stubs: 0x6b0
   __TEXT.__objc_stubs: 0x16e0
   __TEXT.__objc_methlist: 0x834
   __TEXT.__const: 0xf8
   __TEXT.__gcc_except_tab: 0x2a4
-  __TEXT.__cstring: 0x1517
+  __TEXT.__cstring: 0x157a
   __TEXT.__objc_methname: 0x1e38
   __TEXT.__oslogstring: 0x1d8d
   __TEXT.__objc_classname: 0x100
   __TEXT.__objc_methtype: 0x5ee
-  __TEXT.__unwind_info: 0x310
+  __TEXT.__unwind_info: 0x308
   __DATA_CONST.__const: 0x8f8
-  __DATA_CONST.__cfstring: 0x11c0
+  __DATA_CONST.__cfstring: 0x1220
   __DATA_CONST.__objc_classlist: 0x48
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8

   - /usr/lib/libobjc.A.dylib
   Functions: 272
   Symbols:   775
-  CStrings:  710
+  CStrings:  713
 
Functions:
~ +[MOPlatformInfo isSeedBuild] : 8 -> 112
CStrings:
+ "MOConfigurationManagerBase.m"
+ "MODaemonUniverse.m"
+ "MODefaultsManager.m"
+ "PlatformInfoOverrideIsSeedBuild"
- ""
```
