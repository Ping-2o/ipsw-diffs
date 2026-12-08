## AudioSessionServer

> `/System/Library/PrivateFrameworks/AudioSessionServer.framework/AudioSessionServer`

```diff

 449.305.0.0.0
-  __TEXT.__text: 0x6f464
+  __TEXT.__text: 0x6f638
   __TEXT.__realtime: 0x3dc
   __TEXT.__objc_methlist: 0xc4c
-  __TEXT.__gcc_except_tab: 0xa6b0
+  __TEXT.__gcc_except_tab: 0xa6f8
   __TEXT.__const: 0xbe0
   __TEXT.__cstring: 0x4801
-  __TEXT.__oslogstring: 0x5469
+  __TEXT.__oslogstring: 0x54ac
   __TEXT.__dlopen_cstrs: 0x5a
   __TEXT.__unwind_info: 0x2d38
   __TEXT.__objc_stubs: 0x0

   - /usr/lib/libobjc.A.dylib
   Functions: 1678
   Symbols:   2626
-  CStrings:  1004
+  CStrings:  1005
 
Functions:
~ ___101-[AVAudioSessionRemoteXPCClient setProperties:values:MXProperties:batchStrategy:genericMXPipe:reply:]_block_invoke : 3244 -> 3320
~ -[AVAudioSessionRemoteXPCClient setSessionPlayState:playState:playerType:playerRef:modes:reply:] : 352 -> 500
~ -[AVAudioSessionRemoteXPCClient setMXPropertyOnAllSessions:clientID:MXProperty:values:reply:] : 284 -> 528
CStrings:
+ "%25s:%-5d Rejected MX property %@ on all sessions (caller pid: %d)"
```
