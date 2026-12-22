## LocalAuthentication

> `/System/Library/Frameworks/LocalAuthentication.framework/LocalAuthentication`

```diff

-2319.0.63.0.0
-  __TEXT.__text: 0x34318
-  __TEXT.__objc_methlist: 0x3710
+2319.80.15.0.0
+  __TEXT.__text: 0x33ee4
+  __TEXT.__objc_methlist: 0x3718
   __TEXT.__const: 0x314
-  __TEXT.__gcc_except_tab: 0xab8
-  __TEXT.__cstring: 0x1960
+  __TEXT.__gcc_except_tab: 0xaa0
+  __TEXT.__cstring: 0x19fc
   __TEXT.__dlopen_cstrs: 0x1cd
-  __TEXT.__oslogstring: 0x28e3
+  __TEXT.__oslogstring: 0x2830
   __TEXT.__swift5_typeref: 0x86
   __TEXT.__constg_swiftt: 0x38
   __TEXT.__swift5_builtin: 0x14

   __TEXT.__swift5_assocty: 0x30
   __TEXT.__swift5_proto: 0x14
   __TEXT.__swift5_types: 0x4
-  __TEXT.__unwind_info: 0x1280
+  __TEXT.__unwind_info: 0x1278
   __TEXT.__eh_frame: 0x48
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1b00
+  __DATA_CONST.__const: 0x1af8
   __DATA_CONST.__objc_classlist: 0x298
   __DATA_CONST.__objc_protolist: 0xf8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1c10
+  __DATA_CONST.__objc_selrefs: 0x1c20
   __DATA_CONST.__objc_protorefs: 0x28
   __DATA_CONST.__objc_superrefs: 0x1d8
   __DATA_CONST.__got: 0x600
   __AUTH_CONST.__const: 0x220
   __AUTH_CONST.__cfstring: 0x18a0
-  __AUTH_CONST.__objc_const: 0x8110
+  __AUTH_CONST.__objc_const: 0x8108
   __AUTH_CONST.__objc_intobj: 0x228
   __AUTH_CONST.__auth_got: 0x5d8
-  __AUTH.__objc_data: 0x16a0
+  __AUTH.__objc_data: 0x570
   __AUTH.__data: 0x28
   __DATA.__objc_ivar: 0x294
   __DATA.__data: 0xc30
   __DATA.__bss: 0x3f0
-  __DATA_DIRTY.__objc_data: 0x370
-  __DATA_DIRTY.__bss: 0x58
+  __DATA_DIRTY.__objc_data: 0x14a0
+  __DATA_DIRTY.__bss: 0x50
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: EFECAF79-2988-3B33-9E10-2D550A9B18A0
-  Functions: 1501
-  Symbols:   2868
+  UUID: 20731F9E-A097-3CA2-81E0-118A10C36616
+  Functions: 1505
+  Symbols:   2866
   CStrings:  538
 
Symbols:
+ -[LAContext optionDisableAutomaticPasscodeFallback]
+ -[LAContext optionPushButtonOrder]
+ -[LAContext setOptionDisableAutomaticPasscodeFallback:]
+ -[LAContext setOptionPushButtonOrder:]
+ GCC_except_table102
+ GCC_except_table106
+ GCC_except_table110
+ GCC_except_table135
- -[LAClient verifyFileVaultUser:volumeUuid:options:reply:]
- -[LAContext verifyFileVaultUser:volumeUuid:options:error:]
- GCC_except_table104
- GCC_except_table108
- GCC_except_table112
- GCC_except_table114
- GCC_except_table139
- ___57-[LAClient verifyFileVaultUser:volumeUuid:options:reply:]_block_invoke
- ___58-[LAContext verifyFileVaultUser:volumeUuid:options:error:]_block_invoke
- ___block_descriptor_84_e8_32s40s48s56s64r72r_e20_v20?0B8"NSError"12ls32l8s40l8s48l8s56l8r64l8r72l8
CStrings:
+ "com.apple.private.restrict-post.LocalAuthentication.ui.dismissed"
+ "com.apple.private.restrict-post.LocalAuthentication.ui.presented"
- "verifyFileVaultUser:%{public}@ volumeUuid:%{public}@ on %{public}@ cid:%u returned %{public}@"
- "verifyFileVaultUser:%{public}@ volumeUuid:%{public}@ options:%u on %{public}@ cid:%u"
```
