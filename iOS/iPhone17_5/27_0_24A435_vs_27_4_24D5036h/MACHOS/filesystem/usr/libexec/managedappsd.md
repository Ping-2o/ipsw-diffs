## managedappsd

> `/usr/libexec/managedappsd`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_entry`
- `__TEXT.__eh_frame`
- `__DATA.__objc_selrefs`

```diff

-113.2.5.0.0
-  __TEXT.__text: 0x11a0
-  __TEXT.__auth_stubs: 0x300
+113.80.2.0.0
+  __TEXT.__text: 0x15d4
+  __TEXT.__auth_stubs: 0x3a0
   __TEXT.__objc_stubs: 0x60
-  __TEXT.__const: 0x52
-  __TEXT.__oslogstring: 0x63
+  __TEXT.__const: 0x62
+  __TEXT.__oslogstring: 0xb3
+  __TEXT.__swift5_typeref: 0x15
   __TEXT.__swift5_entry: 0x8
-  __TEXT.__swift5_typeref: 0xd
   __TEXT.__cstring: 0x16
   __TEXT.__objc_methname: 0x37
-  __TEXT.__unwind_info: 0x98
+  __TEXT.__unwind_info: 0xa0
   __TEXT.__eh_frame: 0x48
   __DATA_CONST.__const: 0x60
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__auth_got: 0x188
-  __DATA_CONST.__got: 0x28
-  __DATA_CONST.__auth_ptr: 0x18
+  __DATA_CONST.__auth_got: 0x1d8
+  __DATA_CONST.__got: 0x30
+  __DATA_CONST.__auth_ptr: 0x20
   __DATA.__objc_selrefs: 0x18
-  __DATA.__data: 0x10
-  __DATA.__common: 0x60
+  __DATA.__data: 0x18
+  __DATA.__common: 0x68
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/PrivateFrameworks/DMCUtilities.framework/DMCUtilities

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 1E6FA6BA-B841-34FC-A93E-D2BABAEAA5C6
-  Functions: 16
-  Symbols:   68
-  CStrings:  8
+  UUID: 971531A2-293A-318B-8D61-E9952601C69D
+  Functions: 17
+  Symbols:   80
+  CStrings:  10
 
Symbols:
+ _$s15ManagedAppsCore0aB26SiriAIExclusionsControllerC5scopeAC0aB9Interface0aB12ServiceScopeO_tcfC
+ _$s15ManagedAppsCore0aB26SiriAIExclusionsControllerC5startyyF
+ _$s15ManagedAppsCore0aB26SiriAIExclusionsControllerCMa
+ _$sSS10describingSSx_tclufC
+ _$sSo13os_log_type_ta0A0E5faultABvgZ
+ _$ss5ErrorMp
+ _$sypN
+ _exit
+ _objc_release_x23
+ _objc_release_x26
+ _swift_arrayDestroy
+ _swift_errorRelease
+ _swift_errorRetain
- _swift_errorInMain
CStrings:
+ "%s failed to set up services: %{public}s"
+ "%s setup: device configuration"
```
