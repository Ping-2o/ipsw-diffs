## vCard

> `/System/Library/PrivateFrameworks/vCard.framework/vCard`

```diff

-3844.100.1.0.0
-  __TEXT.__text: 0x24824
+3846.400.11.0.0
+  __TEXT.__text: 0x24938
   __TEXT.__objc_methlist: 0x3a48
   __TEXT.__const: 0x1d8
   __TEXT.__cstring: 0x1a91

   __AUTH_CONST.__objc_arrayobj: 0xc0
   __AUTH_CONST.__objc_doubleobj: 0x50
   __AUTH_CONST.__auth_got: 0x430
-  __AUTH.__objc_data: 0x120
   __DATA.__objc_ivar: 0x350
-  __DATA.__data: 0x580
-  __DATA.__bss: 0x198
-  __DATA_DIRTY.__objc_data: 0x1ad8
-  __DATA_DIRTY.__data: 0xa0
-  __DATA_DIRTY.__bss: 0xa0
+  __DATA.__data: 0x30
+  __DATA.__bss: 0x1b8
+  __DATA_DIRTY.__objc_data: 0x1bf8
+  __DATA_DIRTY.__data: 0x5f0
+  __DATA_DIRTY.__bss: 0x80
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/PrivateFrameworks/ContactsFoundation.framework/ContactsFoundation

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: EEAEED66-A510-3197-BE7E-286683F8E138
+  UUID: E53A647A-B56A-37DB-90DA-D9C7EA1D122E
   Functions: 1195
   Symbols:   2496
   CStrings:  514
Functions:
~ +[CNVCardDataAnalyzer data:byteAtIndex:] : 52 -> 104
~ -[CNVCardLexer initWithData:] : 352 -> 360
~ -[CNVCardLexer nextQuotedPrintableData] : 500 -> 520
~ -[CNVCardLexer nextEscapedCharacter] : 204 -> 252
~ -[CNVCardLexer nextSingleByteStringInEncoding:quotedPrintable:stopTokens:trim:maximumValueLength:] : 888 -> 900
~ -[CNVCardLexer nextQuotedStringValueInEncoding:] : 220 -> 276
~ -[CNVCardLexer expandRange:untilNextByteIs:] : 240 -> 212
~ -[CNVCardLexer tokenAtCursor] : 404 -> 444
~ -[CNVCardLexer charAtPosition:withOffset:] : 56 -> 100
~ sub_2bbb89620 -> sub_2cbe33684 : 268 -> 292
```
