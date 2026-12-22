## AudioSession

> `/System/Library/PrivateFrameworks/AudioSession.framework/AudioSession`

```diff

-449.107.0.0.0
-  __TEXT.__text: 0x4f098
+449.306.0.0.0
+  __TEXT.__text: 0x4f160
   __TEXT.__realtime: 0x178
-  __TEXT.__objc_methlist: 0x2364
-  __TEXT.__gcc_except_tab: 0x9010
-  __TEXT.__cstring: 0x3a4f
+  __TEXT.__objc_methlist: 0x236c
+  __TEXT.__gcc_except_tab: 0x9040
+  __TEXT.__cstring: 0x3a95
   __TEXT.__const: 0x207
-  __TEXT.__oslogstring: 0x47f4
-  __TEXT.__unwind_info: 0x2fa0
+  __TEXT.__oslogstring: 0x4878
+  __TEXT.__unwind_info: 0x2fa8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x868
+  __DATA_CONST.__const: 0x870
   __DATA_CONST.__objc_classlist: 0x108
   __DATA_CONST.__objc_protolist: 0x60
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1680
+  __DATA_CONST.__objc_selrefs: 0x1688
   __DATA_CONST.__objc_superrefs: 0xd0
   __DATA_CONST.__objc_arraydata: 0x8
-  __DATA_CONST.__got: 0xb70
+  __DATA_CONST.__got: 0xb78
   __AUTH_CONST.__const: 0x1c98
-  __AUTH_CONST.__cfstring: 0x2280
+  __AUTH_CONST.__cfstring: 0x22c0
   __AUTH_CONST.__objc_const: 0x2b40
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__objc_intobj: 0x180

   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__objc_floatobj: 0x40
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x550
+  __AUTH.__objc_data: 0x500
   __DATA.__objc_ivar: 0x130
   __DATA.__data: 0x4e8
   __DATA.__common: 0x1
   __DATA.__bss: 0x100
-  __DATA_DIRTY.__objc_data: 0x500
+  __DATA_DIRTY.__objc_data: 0x550
   __DATA_DIRTY.__data: 0x60
   __DATA_DIRTY.__bss: 0x3b0
   - /System/Library/Frameworks/AVRouting.framework/AVRouting

   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 3F02A405-0141-3982-B1A7-0273F203444C
-  Functions: 1761
-  Symbols:   3434
-  CStrings:  752
+  UUID: C1A7ACFC-1832-3AD0-A338-CB941AB85ED8
+  Functions: 1762
+  Symbols:   3438
+  CStrings:  754
 
Symbols:
+ +[AVAudioApplication(SPI) homeAccessorySupportsEnhanceDialogue]
+ GCC_except_table200
+ GCC_except_table91
+ _AVAudioSessionInterruptionEndLikelyToBeResumableKey
+ _MGGetSInt32Answer
+ _kAudioSessionNotification_InterruptionInfoKey_EndInterruptionLikelyToBeResumable
+ _os_unfair_recursive_lock_lock
- GCC_except_table101
- GCC_except_table145
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ __ZN4avas6client10KVOManager22markPropertiesDirtyAllEv : 140 -> 136
~ __ZN4avas6client21SessionCoreLegacy_iOS26initializeDeviceTimeClientEPU24objcproto13OS_xpc_object8NSObjectj : 252 -> 248
~ __ZN4avas6client10KVOManager19markPropertiesDirtyEm : 136 -> 132
~ __ZN4avas6client21SessionCoreLegacy_iOS17inputTimeObserverEv : 212 -> 208
~ __ZN4avas6client11KVOPropertyIdE13UpdateIfDirtyERKNSt3__18functionIFdvEEE : 152 -> 148
~ __ZN4avas6client11KVOPropertyIfE15UpdateAndNotifyERKfb : 176 -> 172
~ __ZN4avas6client11KVOPropertyIjE15UpdateAndNotifyERKjb : 176 -> 172
~ __ZN4avas6client11SessionCore27resetSessionCreationHandlerEv : 80 -> 76
~ __ZN4avas6client11SessionCore29resetCachedPreferredInputPortEv : 76 -> 72
~ __ZN4avas6client11KVOPropertyIU8__strongP7NSArrayE15UpdateAndNotifyERU8__strongKS3_b : 176 -> 172
~ +[AVAudioApplication(SPI) currentRouteSupportsEnhanceDialogue:] : 1300 -> 1464
~ __ZN4avas6client11KVOPropertyIdE15UpdateAndNotifyERKdb : 176 -> 172
+ +[AVAudioApplication(SPI) homeAccessorySupportsEnhanceDialogue]
~ __ZN4avas6client11KVOPropertyIjE13UpdateIfDirtyERKNSt3__18functionIFjvEEE : 144 -> 140
~ __ZN4avas6client21SessionCoreLegacy_iOS18preferredInputPortEv : 640 -> 636
~ __ZN4avas6client21SessionCoreLegacy_iOS21setPreferredInputPortEP29AVAudioSessionPortDescription : 884 -> 880
~ __ZN4avas6client21SessionCoreLegacy_iOS18outputTimeObserverEv : 212 -> 208
~ __ZN4avas6client21SessionCoreLegacy_iOS12ioControllerEv : 452 -> 448
~ __ZN4avas6client21SessionCoreLegacy_iOS21decoupledIOControllerEv : 316 -> 312
~ __ZN4avas6client11KVOPropertyIfE13UpdateIfDirtyERKNSt3__18functionIFfvEEE : 152 -> 148
~ __ZN4avas6client11KVOPropertyIU8__strongP7NSArrayE13UpdateIfDirtyERKNSt3__18functionIFS3_vEEE : 164 -> 160
~ __ZN4avas6client11KVOPropertyIU8__strongP35AVAudioSessionDataSourceDescriptionE13UpdateIfDirtyERKNSt3__18functionIFS3_vEEE : 164 -> 160
~ __ZN4avas6client11KVOPropertyIU8__strongP35AVAudioSessionDataSourceDescriptionE15UpdateAndNotifyERU8__strongKS3_b : 176 -> 172
~ __ZN4avas6client11SessionCore25setSessionCreationHandlerENSt3__110shared_ptrINS2_8functionIFvvEEEEE : 108 -> 104
~ __ZNK4avas6client11SessionCore18HandleInterruptionEP12NSDictionary : 1880 -> 1964
~ __ZNSt3__111unique_lockIN5caulk4mach21unfair_recursive_lockEE4lockB9fqe220106Ev : 100 -> 96
CStrings:
+ "%25s:%-5d __delegate_identifier__:Performance Diagnostics__:::____message__:This method can lead to UI unresponsiveness if called on the main thread while the audio session is active."
+ "%25s:%-5d __delegate_identifier__:Performance Diagnostics__:::____message__:This method can lead to UI unresponsiveness if called on the main thread. Consider using the asynchronous activate/deactivate API instead for calls from the main thread."
+ "AVAudioSessionInterruptionEndLikelyToBeResumableKey"
+ "DeviceClassNumber"
- "%25s:%-5d This method can lead to UI unresponsiveness if called on the main thread while the audio session is active."
- "%25s:%-5d This method can lead to UI unresponsiveness if called on the main thread. Consider using the asynchronous activate/deactivate API instead for calls from the main thread."
```
