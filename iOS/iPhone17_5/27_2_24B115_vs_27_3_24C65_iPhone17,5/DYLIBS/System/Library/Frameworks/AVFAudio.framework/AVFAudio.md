## AVFAudio

> `/System/Library/Frameworks/AVFAudio.framework/AVFAudio`

```diff

-794.210.0.0.0
-  __TEXT.__text: 0x114398
+794.305.1.0.0
+  __TEXT.__text: 0x114440
   __TEXT.__realtime: 0x1d20
   __TEXT.__objc_methlist: 0x5b2c
   __TEXT.__dlopen_cstrs: 0xa9

   __TEXT.__swift5_mpenum: 0x18
   __TEXT.__swift5_types2: 0x4
   __TEXT.__gcc_except_tab: 0x125e0
-  __TEXT.__oslogstring: 0x1830e
+  __TEXT.__oslogstring: 0x18319
   __TEXT.__unwind_info: 0x6328
   __TEXT.__eh_frame: 0x2e0
   __TEXT.__objc_stubs: 0x0

   __DATA_CONST.__got: 0x6b8
   __AUTH_CONST.__const: 0x7018
   __AUTH_CONST.__cfstring: 0x3920
-  __AUTH_CONST.__objc_const: 0x8b98
+  __AUTH_CONST.__objc_const: 0x8bb8
   __AUTH_CONST.__weak_auth_got: 0x38
   __AUTH_CONST.__objc_intobj: 0x78
   __AUTH_CONST.__objc_dictobj: 0x258
   __AUTH_CONST.__auth_got: 0x1248
-  __DATA.__objc_ivar: 0x444
+  __DATA.__objc_ivar: 0x448
   __DATA.__data: 0x930
   __DATA.__bss: 0x790
   __DATA_DIRTY.__objc_data: 0x2030

   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
   Functions: 4137
-  Symbols:   8067
+  Symbols:   8069
   CStrings:  3377
 
Symbols:
+ _AVAudioSessionInterruptionEndLikelyToBeResumableKey
+ _OBJC_IVAR_$_AudioPlayerImpl._weakSelf
+ __ZL25LocalPlayerHandleCallbackP15AudioPlayerImpljmPKv
- __ZL25LocalPlayerHandleCallbackP13AVAudioPlayerjmPKv
Functions:
~ -[AVAudioIONode setVoiceProcessingEnabled:error:] : 2664 -> 2668
~ -[AudioPlayerImpl dealloc] : 352 -> 364
~ -[AVAudioPlayer(AVAudioPlayerPriv) initBase] : 656 -> 668
~ -[AVAudioPlayer(AVAudioPlayerPriv) handleInterruption:] : 524 -> 520
~ -[AVAudioEngine mainMixerNode] : 380 -> 484
~ sub_1c1257a04 -> sub_1c2096a84 : 56 -> 64
~ sub_1c1257a3c -> sub_1c2096ac4 : 92 -> 100
~ sub_1c1257e38 -> sub_1c2096ec8 : 132 -> 156
CStrings:
+ "%25s:%-5d Engine#%p: error: couldn't connect mixer to output node, format: %s"
- "%25s:%-5d Engine#%p: error: couldn't connect mixer to output node!"
```
