## com.apple.SpeechRecognitionCore.speechrecognitiond

> `/System/Library/PrivateFrameworks/SpeechRecognitionCore.framework/XPCServices/com.apple.SpeechRecognitionCore.brokerd.xpc/XPCServices/com.apple.SpeechRecognitionCore.speechrecognitiond.xpc/com.apple.SpeechRecognitionCore.speechrecognitiond`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__gcc_except_tab`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_typeref`
- `__TEXT.__swift5_entry`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-40.1.0.0.0
-  __TEXT.__text: 0xcdb64
-  __TEXT.__auth_stubs: 0x2970
-  __TEXT.__objc_stubs: 0x3dc0
+41.1.13.0.0
+  __TEXT.__text: 0xcde04
+  __TEXT.__auth_stubs: 0x2950
+  __TEXT.__objc_stubs: 0x3de0
   __TEXT.__init_offsets: 0x4
   __TEXT.__objc_methlist: 0x16fc
   __TEXT.__const: 0x62d5
   __TEXT.__gcc_except_tab: 0xabd4
-  __TEXT.__objc_methname: 0x5195
-  __TEXT.__cstring: 0x34c2
-  __TEXT.__oslogstring: 0x618e
+  __TEXT.__objc_methname: 0x51a5
+  __TEXT.__cstring: 0x34a2
+  __TEXT.__oslogstring: 0x624e
   __TEXT.__objc_classname: 0x596
   __TEXT.__objc_methtype: 0x11eb
   __TEXT.__dlopen_cstrs: 0x6a

   __TEXT.__swift_as_ret: 0x5c
   __TEXT.__swift_as_cont: 0x78
   __TEXT.__unwind_info: 0x4ba8
-  __TEXT.__eh_frame: 0x32ec
+  __TEXT.__eh_frame: 0x3304
   __DATA_CONST.__const: 0x79e0
-  __DATA_CONST.__cfstring: 0x1cc0
+  __DATA_CONST.__cfstring: 0x1ca0
   __DATA_CONST.__objc_classlist: 0xc8
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x88

   __DATA_CONST.__objc_arraydata: 0x80
   __DATA_CONST.__objc_dictobj: 0x50
   __DATA_CONST.__objc_intobj: 0xa8
-  __DATA_CONST.__auth_got: 0x14d8
+  __DATA_CONST.__auth_got: 0x14c8
   __DATA_CONST.__got: 0x820
   __DATA_CONST.__auth_ptr: 0x1d0
   __DATA.__objc_const: 0x2780
-  __DATA.__objc_selrefs: 0x1380
+  __DATA.__objc_selrefs: 0x1388
   __DATA.__objc_ivar: 0x110
   __DATA.__objc_data: 0x14a8
   __DATA.__data: 0xe10
-  __DATA.__bss: 0x4a0
+  __DATA.__bss: 0x498
   __DATA.__common: 0x9e
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 68E17A45-7DCC-3E7E-8D87-9393F4168C8D
+  UUID: 22339387-4A62-35A4-86AC-9BC0AF4E6CDB
   Functions: 3725
-  Symbols:   1162
-  CStrings:  2257
+  Symbols:   1160
+  CStrings:  2259
 
Symbols:
- _IOPMAssertionDeclareUserActivity
- _swift_retain_x24
Functions:
~ __ZN6RDPeer15KeepSystemAwakeEv : 24 -> 12
~ sub_10004efd8 -> sub_10004efcc : 308 -> 332
~ sub_10004f10c -> sub_10004f118 : 268 -> 284
~ sub_100052fdc -> sub_100052ff8 : 116 -> 128
~ sub_1000643b4 -> sub_1000643dc : 312 -> 336
~ sub_10006450c -> sub_10006454c : 268 -> 292
~ sub_100065ab4 -> sub_100065b0c : 5096 -> 5116
~ sub_100068620 -> sub_10006868c : 1176 -> 1412
~ sub_100068bec -> sub_100068d44 : 132 -> 388
~ sub_100069f7c -> sub_10006a1d4 : 1728 -> 1740
~ sub_10006d788 -> sub_10006d9ec : 3260 -> 3320
CStrings:
+ "SpeechAnalyzer setModules finished with SpeechDetector (%{bool,public}d) for %{public}@"
+ "SpeechAnalyzer setModules started with SpeechDetector (%{bool,public}d) for %{public}@"
+ "declareCommandMatched"
- "Speech Recognition Successful"
```
