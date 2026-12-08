## AudioToolboxCore

> `/System/Library/PrivateFrameworks/AudioToolboxCore.framework/AudioToolboxCore`

```diff

-1638.308.0.0.0
-  __TEXT.__text: 0x2f4c8c
+1638.308.1.0.0
+  __TEXT.__text: 0x2f4d24
   __TEXT.__realtime: 0x37188
   __TEXT.__objc_methlist: 0x3c5c
   __TEXT.__const: 0x2468a
   __TEXT.__dlopen_cstrs: 0x560
   __TEXT.__gcc_except_tab: 0x26fa0
-  __TEXT.__cstring: 0x1d6e5
+  __TEXT.__cstring: 0x1d8d6
   __TEXT.__oslogstring: 0x15fda
   __TEXT.__dof_AudioTool: 0x4f1
   __TEXT.__dof_AUHosting: 0x432

   - /usr/lib/libxml2.2.dylib
   Functions: 12285
   Symbols:   19571
-  CStrings:  6761
+  CStrings:  6767
 
Symbols:
+ __ZN13WAVEAudioFile17FindAssocDataNameEjPKhiRPKcRjS5_
- __ZN13WAVEAudioFile17FindAssocDataNameEjPKhiRPKcRj
Functions:
~ __ZN15FLACAudioStream15GeneratePacketsER27AudioFileStreamContinuation : 1852 -> 1872
~ __ZN13WAVEAudioFile13GetMarkerListEPjP19AudioFileMarkerListb : 644 -> 652
~ __ZN13WAVEAudioFile17FindAssocDataNameEjPKhiRPKcRj -> __ZN13WAVEAudioFile17FindAssocDataNameEjPKhiRPKcRjS5_ : 236 -> 324
~ __ZN13WAVEAudioFile13SetMarkerListEjPK19AudioFileMarkerList : 1332 -> 1328
~ __ZN13WAVEAudioFile17GetInfoDictionaryEP14CACFDictionary : 832 -> 868
~ _IAAReadTableOfContent : 476 -> 480
CStrings:
+ "PRECONDITION FAILURE (std::logic_error) [!mCookie.empty() is false]"
+ "PRECONDITION FAILURE (std::logic_error) [!mFileName.empty() is false]"
+ "PRECONDITION FAILURE (std::logic_error) [inCookie != nullptr is false]"
+ "PRECONDITION FAILURE (std::logic_error) [inCookieSize != 0 is false]"
+ "PRECONDITION FAILURE (std::logic_error) [inTapPoint < kTapPointCount is false]"
+ "PRECONDITION FAILURE (std::logic_error) [mClientFormat.mFormatID != 0 is false]"
+ "PRECONDITION FAILURE (std::logic_error) [mClientFormat.mFormatID != kAudioFormatLinearPCM is false]"
- "PRECONDITION FAILURE (std::logic_error)"
```
