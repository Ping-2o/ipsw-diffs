## Diagnostic-4153

> `/Applications/DiagnosticsService.app/PlugIns/Diagnostic-4153.appex/Diagnostic-4153`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__got`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-1374.2.2.0.0
-  __TEXT.__text: 0x8f84
-  __TEXT.__auth_stubs: 0x460
-  __TEXT.__objc_stubs: 0x27e0
-  __TEXT.__objc_methlist: 0xcd8
-  __TEXT.__const: 0x78
-  __TEXT.__cstring: 0x3e2
-  __TEXT.__oslogstring: 0x3be
+1374.80.10.0.0
+  __TEXT.__text: 0x9b2c
+  __TEXT.__auth_stubs: 0x4f0
+  __TEXT.__objc_stubs: 0x28c0
+  __TEXT.__objc_methlist: 0xd48
+  __TEXT.__const: 0x80
+  __TEXT.__gcc_except_tab: 0x84
+  __TEXT.__cstring: 0x40f
+  __TEXT.__oslogstring: 0x4ca
   __TEXT.__objc_classname: 0x14a
-  __TEXT.__objc_methname: 0x3109
-  __TEXT.__objc_methtype: 0xced
-  __TEXT.__gcc_except_tab: 0x64
-  __TEXT.__unwind_info: 0x1d8
-  __DATA_CONST.__const: 0x1e8
+  __TEXT.__objc_methname: 0x3239
+  __TEXT.__objc_methtype: 0xd78
+  __TEXT.__unwind_info: 0x220
+  __DATA_CONST.__const: 0x288
   __DATA_CONST.__cfstring: 0x900
   __DATA_CONST.__objc_classlist: 0x38
   __DATA_CONST.__objc_protolist: 0x38

   __DATA_CONST.__objc_arraydata: 0x40
   __DATA_CONST.__objc_dictobj: 0xa0
   __DATA_CONST.__objc_doubleobj: 0x20
-  __DATA_CONST.__auth_got: 0x240
+  __DATA_CONST.__auth_got: 0x288
   __DATA_CONST.__got: 0x208
-  __DATA.__objc_const: 0x1358
-  __DATA.__objc_selrefs: 0xd20
-  __DATA.__objc_ivar: 0xf4
+  __DATA.__objc_const: 0x13f8
+  __DATA.__objc_selrefs: 0xd68
+  __DATA.__objc_ivar: 0x108
   __DATA.__objc_data: 0x230
   __DATA.__data: 0x2a0
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: A12CC4C2-3DC5-3A0B-8E64-2A9CF4B1FE81
-  Functions: 219
-  Symbols:   180
-  CStrings:  767
+  UUID: 64A3D789-D639-3B46-84D3-7D3518592992
+  Functions: 237
+  Symbols:   189
+  CStrings:  791
 
Symbols:
+ _CGRectGetHeight
+ _CGRectGetMaxX
+ _CGRectGetMaxY
+ _CGRectGetMinX
+ _CGRectGetMinY
+ _CGRectGetWidth
+ __Block_object_dispose
+ _dispatch_queue_create
+ _dispatch_sync
+ _objc_release_x9
- _CGRectContainsPoint
CStrings:
+ "@\"NSObject<OS_dispatch_queue>\""
+ "Exclaves camera pending at capture, polling until it resolves"
+ "Exclaves camera re-read: %@"
+ "Exclaves camera status at end of sensor activity: %@"
+ "Exclaves camera still pending after %.1fs, giving up polling"
+ "Q"
+ "Sensor activity ended while camera pending, doing final re-read"
+ "clampRectangleToDrawableBounds:"
+ "com.apple.Diagnostics.ExclavesStatusCapture"
+ "dealloc"
+ "endSensorActivity"
+ "endSensorActivityPerformingFinalRead:"
+ "finishPendingPoll"
+ "hugPointToDrawableEdges:"
+ "pendingPollDeadline"
+ "pendingPollFinished"
+ "pendingPollGroup"
+ "pollPendingCamera"
+ "refreshPendingCamera"
+ "sensorActivityEnded"
+ "stateQueue"
+ "waitForExclavesPendingStatusToResolve"
+ "{CGPoint=dd}32@0:8{CGPoint=dd}16"
+ "{CGRect={CGPoint=dd}{CGSize=dd}}48@0:8{CGRect={CGPoint=dd}{CGSize=dd}}16"
```
