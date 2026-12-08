## TextInputCJK

> `/System/Library/PrivateFrameworks/TextInputCJK.framework/TextInputCJK`

```diff

-3567.0.0.0.0
-  __TEXT.__text: 0x1f270
+3568.2.8.0.0
+  __TEXT.__text: 0x1f9d8
   __TEXT.__init_offsets: 0x2c
-  __TEXT.__objc_methlist: 0x1f00
+  __TEXT.__objc_methlist: 0x1f78
   __TEXT.__const: 0xc0
-  __TEXT.__cstring: 0xfe3
-  __TEXT.__ustring: 0x4fa
+  __TEXT.__cstring: 0xfee
+  __TEXT.__ustring: 0x508
   __TEXT.__oslogstring: 0x3b4
-  __TEXT.__unwind_info: 0x6c0
+  __TEXT.__unwind_info: 0x6d0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1c98
+  __DATA_CONST.__objc_selrefs: 0x1d00
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0xb8
-  __DATA_CONST.__objc_arraydata: 0xdd0
-  __DATA_CONST.__got: 0x420
-  __AUTH_CONST.__const: 0x260
-  __AUTH_CONST.__cfstring: 0x2860
-  __AUTH_CONST.__objc_const: 0x29b8
+  __DATA_CONST.__objc_arraydata: 0xde0
+  __DATA_CONST.__got: 0x438
+  __AUTH_CONST.__const: 0x280
+  __AUTH_CONST.__cfstring: 0x28c0
+  __AUTH_CONST.__objc_const: 0x2a48
   __AUTH_CONST.__weak_auth_got: 0x20
   __AUTH_CONST.__objc_arrayobj: 0x348
   __AUTH_CONST.__objc_dictobj: 0xc8
   __AUTH_CONST.__objc_intobj: 0x150
-  __AUTH_CONST.__auth_got: 0x530
+  __AUTH_CONST.__auth_got: 0x538
   __AUTH.__objc_data: 0xa00
-  __DATA.__objc_ivar: 0x1ac
+  __DATA.__objc_ivar: 0x1b8
   __DATA.__data: 0x2d8
-  __DATA.__bss: 0x110
+  __DATA.__bss: 0x120
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libmecabra.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 695
-  Symbols:   1430
-  CStrings:  373
+  Functions: 705
+  Symbols:   1449
+  CStrings:  376
 
Symbols:
+ +[TIChineseExtras stringContainsOffensiveCharacter:]
+ -[RecognizeDrawingOperation emojisByWordForResults:]
+ -[RecognizeDrawingOperation emojisByWord]
+ -[RecognizeDrawingOperation setEmojisByWord:]
+ -[TIInputManagerHandwriting processCandidates:stickers:emojisByWord:]
+ -[TIWordSearchChinesePhonetic chaiziCandidatesWithOperation:candidateResultSet:useDictionaryReadingForFirstCandidate:]
+ -[TIWordSearchChinesePhonetic chaiziMecabraEnvironment]
+ -[TIWordSearchChinesePhonetic chaiziMecabraWrapper]
+ -[TIWordSearchChinesePhonetic dictionaryReadingForCandidate:candidateResultSet:]
+ -[TIWordSearchChinesePhonetic setChaiziMecabraEnvironment:]
+ -[TIWordSearchChinesePhonetic setChaiziMecabraWrapper:]
+ _OBJC_CLASS_$_TIMecabraComposedCharacterCandidate
+ _OBJC_CLASS_$_TIMecabraWrapper
+ _OBJC_IVAR_$_RecognizeDrawingOperation._emojisByWord
+ _OBJC_IVAR_$_TIWordSearchChinesePhonetic._chaiziMecabraEnvironment
+ _OBJC_IVAR_$_TIWordSearchChinesePhonetic._chaiziMecabraWrapper
+ ___52+[TIChineseExtras stringContainsOffensiveCharacter:]_block_invoke
+ ___NSDictionary0__struct
+ _objc_retainAutoreleasedReturnValue
+ _stringContainsOffensiveCharacter:.offensiveCharacterSet
+ _stringContainsOffensiveCharacter:.onceToken
- -[TIInputManagerHandwriting processCandidates:stickers:]
- -[TIWordSearchChinesePhonetic chaiziCandidatesWithOperation:candidateResultSet:]
CStrings:
+ "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.3.Internal.sdk/usr/include/c++/v1/__vector/vector.h:414: libc++ Hardening assertion __n < size() failed: vector[] index out of bounds\n"
+ "zudigupang"
+ "屄屌肏"
+ "蹄髈"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/include/c++/v1/__vector/vector.h:414: libc++ Hardening assertion __n < size() failed: vector[] index out of bounds\n"
```
