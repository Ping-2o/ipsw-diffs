## assistantd

> `/System/Library/PrivateFrameworks/AssistantServices.framework/assistantd`

### Sections with Same Size but Changed Content

- `__TEXT.__gcc_except_tab`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-3610.19.4.6.2
-  __TEXT.__text: 0x3b2800
-  __TEXT.__auth_stubs: 0x3ad0
-  __TEXT.__objc_stubs: 0x4afa0
-  __TEXT.__objc_methlist: 0x24df8
+3610.19.4.16.1
+  __TEXT.__text: 0x3b2c1c
+  __TEXT.__auth_stubs: 0x3ae0
+  __TEXT.__objc_stubs: 0x4b040
+  __TEXT.__objc_methlist: 0x24e08
   __TEXT.__const: 0xee18
   __TEXT.__dlopen_cstrs: 0x70e
   __TEXT.__gcc_except_tab: 0x51ac
-  __TEXT.__cstring: 0x573b8
-  __TEXT.__oslogstring: 0x50598
+  __TEXT.__cstring: 0x573fc
+  __TEXT.__oslogstring: 0x50659
   __TEXT.__objc_classname: 0x5292
-  __TEXT.__objc_methname: 0x67ea1
+  __TEXT.__objc_methname: 0x67f5e
   __TEXT.__objc_methtype: 0x10545
   __TEXT.__ustring: 0x88
-  __TEXT.__unwind_info: 0xb2e8
+  __TEXT.__unwind_info: 0xb2f0
   __TEXT.__eh_frame: 0x48
   __DATA_CONST.__const: 0x178a0
   __DATA_CONST.__cfstring: 0x135c0

   __DATA_CONST.__objc_dictobj: 0x2f8
   __DATA_CONST.__objc_doubleobj: 0x30
   __DATA_CONST.__objc_floatobj: 0x30
-  __DATA_CONST.__auth_got: 0x1d78
-  __DATA_CONST.__got: 0x3fd0
+  __DATA_CONST.__auth_got: 0x1d80
+  __DATA_CONST.__got: 0x3fd8
   __DATA_CONST.__auth_ptr: 0x28
-  __DATA.__objc_const: 0x364a8
-  __DATA.__objc_selrefs: 0x165b0
+  __DATA.__objc_const: 0x364b0
+  __DATA.__objc_selrefs: 0x165d0
   __DATA.__objc_ivar: 0x291c
   __DATA.__objc_data: 0x8660
   __DATA.__data: 0x5d10

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libresolv.9.dylib
   - /usr/lib/libz.1.dylib
-  Functions: 15587
-  Symbols:   3090
-  CStrings:  29497
+  Functions: 15588
+  Symbols:   3092
+  CStrings:  29505
 
Symbols:
+ _AFDeviceIsLinwoodCapableWithAsrOnServer
+ _OBJC_CLASS_$_AFSpeechConnectionRequestContext
CStrings:
+ "%s #AsrOnServer Routing %@ to %@ instead of the request dispatcher"
+ "%s SpeechManager will not notify delegate that the last audio buffer was received when HomePod is running with ASR on server."
+ "-[ADCommandCenter _serviceForServerAsrCommand:resolvedService:]"
+ "30"
+ "MobileAssistantDaemons-3610.19.4.16.1"
+ "_serviceForServerAsrCommand:resolvedService:"
+ "didFinishRecognitionWithStatistics:error:forRequestContext:"
+ "homeDidSetHasOwnerAcknowledgedHomePodSiriOnboarding:"
+ "initWithRequestId:inputOrigin:"
- "MobileAssistantDaemons-3610.19.4.6.2"
```
