## EmailCore

> `/System/Library/PrivateFrameworks/EmailCore.framework/EmailCore`

```diff

-3901.100.1.2.14
-  __TEXT.__text: 0x5bab8
-  __TEXT.__objc_methlist: 0x50b8
-  __TEXT.__gcc_except_tab: 0x71e8
-  __TEXT.__const: 0x11e0
-  __TEXT.__cstring: 0x833e
-  __TEXT.__oslogstring: 0xc7f
+3901.400.22.0.0
+  __TEXT.__text: 0x65250
+  __TEXT.__objc_methlist: 0x5178
+  __TEXT.__gcc_except_tab: 0x74a4
+  __TEXT.__const: 0x15d0
+  __TEXT.__cstring: 0x846e
+  __TEXT.__oslogstring: 0xcc5
   __TEXT.__ustring: 0x90
-  __TEXT.__constg_swiftt: 0x88
-  __TEXT.__swift5_typeref: 0x124
-  __TEXT.__swift5_reflstr: 0x4e3
-  __TEXT.__swift5_fieldmd: 0x360
-  __TEXT.__swift5_proto: 0xc
-  __TEXT.__swift5_types: 0xc
+  __TEXT.__constg_swiftt: 0x148
+  __TEXT.__swift5_typeref: 0x1d0
+  __TEXT.__swift5_types: 0x20
+  __TEXT.__swift5_reflstr: 0x683
+  __TEXT.__swift5_fieldmd: 0x49c
+  __TEXT.__swift5_proto: 0x24
   __TEXT.__swift5_assocty: 0x18
-  __TEXT.__unwind_info: 0x2a80
+  __TEXT.__unwind_info: 0x2c40
+  __TEXT.__eh_frame: 0x1f8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x2230
-  __DATA_CONST.__objc_classlist: 0x350
+  __DATA_CONST.__const: 0x2260
+  __DATA_CONST.__objc_classlist: 0x358
   __DATA_CONST.__objc_catlist: 0x50
   __DATA_CONST.__objc_protolist: 0x120
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2a50
+  __DATA_CONST.__objc_selrefs: 0x2ac8
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__objc_superrefs: 0x278
   __DATA_CONST.__objc_arraydata: 0x80
-  __DATA_CONST.__got: 0x6a8
-  __AUTH_CONST.__const: 0x2288
-  __AUTH_CONST.__cfstring: 0x53e0
-  __AUTH_CONST.__objc_const: 0xa900
+  __DATA_CONST.__got: 0x788
+  __AUTH_CONST.__const: 0x25a0
+  __AUTH_CONST.__cfstring: 0x5580
+  __AUTH_CONST.__objc_const: 0xaab0
   __AUTH_CONST.__objc_arrayobj: 0xf0
   __AUTH_CONST.__objc_intobj: 0x198
-  __AUTH_CONST.__auth_got: 0xa20
-  __AUTH.__objc_data: 0xa38
-  __AUTH.__data: 0xba0
+  __AUTH_CONST.__auth_got: 0xcb8
+  __AUTH.__objc_data: 0x128
+  __AUTH.__data: 0xc20
   __DATA.__objc_ivar: 0x4bc
-  __DATA.__data: 0xe00
-  __DATA.__bss: 0x520
+  __DATA.__data: 0xee8
+  __DATA.__bss: 0x820
   __DATA.__common: 0x24
-  __DATA_DIRTY.__objc_data: 0x16f8
-  __DATA_DIRTY.__data: 0x378
+  __DATA_DIRTY.__objc_data: 0x2058
+  __DATA_DIRTY.__data: 0x3c0
   __DATA_DIRTY.__bss: 0x1b8
   - /System/Library/Frameworks/Accounts.framework/Accounts
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
+  - /System/Library/Frameworks/CryptoKit.framework/CryptoKit
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/GSS.framework/GSS
   - /System/Library/Frameworks/Network.framework/Network

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: A1689FD4-A286-3AA8-A32F-5C6C9B151724
-  Functions: 2043
-  Symbols:   4165
-  CStrings:  1533
+  UUID: 34698389-F5E7-3915-9FCC-F451A2C8D96C
+  Functions: 2162
+  Symbols:   4254
+  CStrings:  1552
 
Symbols:
+ +[ECDKIMServerStatement(Testing) serverStatementWithBuilderBlock:]
+ +[ECMessageAuthenticationResult(Testing) authenticationResultWithBuilderBlock:]
+ +[ECMessageBodyParsingUtils _blockquoteDepthAtLocation:inHTML:]
+ +[ECMessageBodyParsingUtils _html:hasTag:atLocation:]
+ +[ECMessageBodyParsingUtils _locationOfOpenTag:enclosingLocation:inHTML:]
+ +[ECMessageBodyParsingUtils _rangeOfDivStartingAtLocation:inHTML:]
+ +[ECMessageBodyParsingUtils _rangeOfManagedSignatureInHTML:fromLocation:aboveQuotedContentOnly:]
+ +[ECMessageBodyParsingUtils rangeOfManagedSignatureAboveQuotedContentInHTMLBody:]
+ +[ECMessageBodyParsingUtils readableBodyFromHTMLBody:options:maxLength:]
+ +[ECMessageBodyParsingUtils strippedManagedSignatureFromHTMLBody:]
+ +[ECMessageBodyParsingUtils strippedQuoteBlockFromHTMLBody:]
+ +[ECQuoteParser strippedQuoteBlockFromHTMLBody:]
+ +[ECSecureMIMETrustEvaluation configureTrust:withOptions:]
+ _CFStringCompareWithOptions
+ _ECHTMLIDSignatureAttribute
+ _OBJC_CLASS_$_ECQuoteParser
+ _OBJC_METACLASS_$_ECQuoteParser
+ _SecItemAdd
+ _SecItemCopyMatching
+ _SecItemDelete
+ __OBJC_$_CLASS_METHODS_ECDKIMServerStatement(Testing)
+ __OBJC_$_CLASS_METHODS_ECMessageAuthenticationResult(Testing)
+ __OBJC_$_CLASS_METHODS_ECQuoteParser
+ __OBJC_CLASS_RO_$_ECQuoteParser
+ __OBJC_METACLASS_RO_$_ECQuoteParser
+ ___48+[ECQuoteParser strippedQuoteBlockFromHTMLBody:]_block_invoke
+ ___60-[ECTransferActionReplayer _downLoadSourceMessagesInAction:]_block_invoke_2
+ ___block_descriptor_40_ea8_32s_e24_v32?0{_NSRange=QQ}8^B24ls32l8
+ ___swift_destroy_boxed_opaque_existential_0Tm
+ ___swift_memcpy56_8
+ ___swift_memcpy5_4
+ ___swift_project_boxed_opaque_existential_1
+ __swiftEmptyDictionarySingleton
+ _associated conformance 9EmailCore13ECWebPushKeysV15DecryptionErrorOSHAASQ
+ _get_enum_tag_for_layout_string 10Foundation4DataV15_RepresentationO
+ _kSecAttrAccessGroup
+ _kSecAttrAccessible
+ _kSecAttrAccessibleAfterFirstUnlockThisDeviceOnly
+ _kSecAttrAccount
+ _kSecAttrLabel
+ _kSecAttrService
+ _kSecAttrSynchronizable
+ _kSecClass
+ _kSecClassGenericPassword
+ _kSecMatchLimit
+ _kSecMatchLimitAll
+ _kSecMatchLimitOne
+ _kSecReturnAttributes
+ _kSecReturnData
+ _kSecUseDataProtectionKeychain
+ _kSecValueData
+ _swift_allocError
+ _swift_cvw_initStructMetadataWithLayoutString
+ _swift_cvw_initWithTake
+ _swift_errorRelease
+ _swift_getEnumTagSinglePayloadGeneric
+ _swift_getForeignTypeMetadata
+ _swift_getSingletonMetadata
+ _swift_release_x1
+ _swift_release_x19
+ _swift_release_x21
+ _swift_release_x23
+ _swift_release_x26
+ _swift_release_x28
+ _swift_release_x8
+ _swift_retain
+ _swift_retain_x22
+ _swift_retain_x23
+ _swift_setDeallocating
+ _swift_storeEnumTagSinglePayloadGeneric
+ _swift_willThrow
+ _symbolic SS_ypt
+ _symbolic SaySDySSypGG
+ _symbolic Say_____G s5UInt8V
+ _symbolic Say_____GSg s6UInt16V
+ _symbolic _____ 10Foundation4DataV
+ _symbolic _____ 9CryptoKit4P256O12KeyAgreementO07PrivateD0V
+ _symbolic _____ 9EmailCore13ECWebPushKeysV
+ _symbolic _____ 9EmailCore13ECWebPushKeysV13KeychainErrorO
+ _symbolic _____ 9EmailCore13ECWebPushKeysV15DecryptionErrorO
+ _symbolic _____ 9EmailCore13ECWebPushKeysV6Header33_4462BD5618A41328107C4FE85D9C2F6FLLV
+ _symbolic _____ s5Int32V
+ _symbolic _____ s6UInt32V
+ _symbolic ______p 10Foundation15ContiguousBytesP
+ _symbolic _____ySSG s23_ContiguousArrayStorageC
+ _symbolic _____ySS_yptG s23_ContiguousArrayStorageC
+ _symbolic _____ySSypG s18_DictionaryStorageC
+ _symbolic _____y_____G 9CryptoKit24HashedAuthenticationCodeV AA6SHA256V
+ _symbolic _____y_____G s23_ContiguousArrayStorageC s5UInt8V
+ _type_layout_string 9EmailCore13ECWebPushKeysV6Header33_4462BD5618A41328107C4FE85D9C2F6FLLV
- -[ECAuthenticationScheme connectionClassForAccountClass:]
CStrings:
+ "/blockquote"
+ "/div"
+ "/span"
+ "<!--"
+ "<%{public}@>. Download skipped for item missing remote ID: %{public}@"
+ "</blockquote"
+ "</div"
+ "<blockquote"
+ "<br><br><br/><br/>"
+ "<div"
+ "<div data-siri-quote-preamble"
+ "Content-Encoding: aes128gcm"
+ "Content-Encoding: nonce"
+ "ECWebPushKeys(<redacted>)"
+ "com.apple.email.webpush.keys"
+ "head"
+ "id=\"AppleMailSignature\""
+ "span"
+ "v32@?0{_NSRange=QQ}8^B24"
```
