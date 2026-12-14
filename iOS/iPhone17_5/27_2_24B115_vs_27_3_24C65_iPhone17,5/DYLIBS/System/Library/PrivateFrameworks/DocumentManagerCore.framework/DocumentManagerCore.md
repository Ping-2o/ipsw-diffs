## DocumentManagerCore

> `/System/Library/PrivateFrameworks/DocumentManagerCore.framework/DocumentManagerCore`

### Sections with Same Size but Changed Content

- `__TEXT.__ustring`

```diff

-403.1.10.0.0
-  __TEXT.__text: 0x84020
-  __TEXT.__objc_methlist: 0x4600
-  __TEXT.__const: 0x19e8
+403.2.6.0.0
+  __TEXT.__text: 0x84bcc
+  __TEXT.__objc_methlist: 0x4630
+  __TEXT.__const: 0x19bc
+  __TEXT.__cstring: 0x5391
   __TEXT.__gcc_except_tab: 0x6f8
-  __TEXT.__cstring: 0x52aa
-  __TEXT.__oslogstring: 0x4bb2
+  __TEXT.__oslogstring: 0x4c64
   __TEXT.__ustring: 0x98
+  __TEXT.__swift5_typeref: 0xd3b
+  __TEXT.__swift5_capture: 0x474
   __TEXT.__constg_swiftt: 0x5b0
-  __TEXT.__swift5_typeref: 0xd14
-  __TEXT.__swift5_builtin: 0xa0
-  __TEXT.__swift5_reflstr: 0x264
   __TEXT.__swift5_fieldmd: 0x334
+  __TEXT.__swift5_reflstr: 0x24d
+  __TEXT.__swift5_builtin: 0xa0
   __TEXT.__swift5_assocty: 0x1c8
   __TEXT.__swift5_proto: 0xf0
   __TEXT.__swift5_types: 0x64
   __TEXT.__swift_as_entry: 0xf0
   __TEXT.__swift_as_ret: 0x138
   __TEXT.__swift_as_cont: 0x258
-  __TEXT.__swift5_capture: 0x474
-  __TEXT.__unwind_info: 0x2460
+  __TEXT.__unwind_info: 0x2490
   __TEXT.__eh_frame: 0x24c8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1a80
+  __DATA_CONST.__const: 0x1b20
   __DATA_CONST.__objc_classlist: 0x1a8
   __DATA_CONST.__objc_catlist: 0x70
   __DATA_CONST.__objc_protolist: 0xd0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2ae8
+  __DATA_CONST.__objc_selrefs: 0x2b18
   __DATA_CONST.__objc_protorefs: 0x48
   __DATA_CONST.__objc_superrefs: 0xc8
   __DATA_CONST.__objc_arraydata: 0x40

   __AUTH_CONST.__const: 0x1c70
   __AUTH_CONST.__cfstring: 0x3220
   __AUTH_CONST.__objc_const: 0x7030
-  __AUTH_CONST.__objc_intobj: 0x150
   __AUTH_CONST.__objc_arrayobj: 0x48
+  __AUTH_CONST.__objc_intobj: 0x150
   __AUTH_CONST.__auth_got: 0xe98
   __DATA.__objc_ivar: 0x2a0
-  __DATA.__data: 0xa18
+  __DATA.__data: 0xa40
   __DATA.__bss: 0x1800
   __DATA_DIRTY.__objc_data: 0x15d8
-  __DATA_DIRTY.__data: 0xf18
+  __DATA_DIRTY.__data: 0xf08
   __DATA_DIRTY.__bss: 0xa10
   __DATA_DIRTY.__common: 0xa8
   - /System/Library/Frameworks/Accounts.framework/Accounts

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 3273
-  Symbols:   3140
-  CStrings:  927
+  Functions: 3287
+  Symbols:   3153
+  CStrings:  934
 
Symbols:
+ -[DOCAppProtectionManager _appIntentAccessToApplication:isFileProvider:completion:]
+ -[DOCAppProtectionManager _appIntentAccessToContentOfNode:completion:]
+ -[DOCAppProtectionManager appIntentAccessToNode:completion:]
+ GCC_except_table65
+ GCC_except_table69
+ GCC_except_table79
+ _DOCDomainIsOffloadedOrInstallationHeld
+ _OUTLINED_FUNCTION_27
+ __OBJC_$_CATEGORY_CLASS_METHODS_UTType_$_DOCAdditions
+ __OBJC_$_CATEGORY_UTType_$_DOCAdditions
+ __OBJC_$_INSTANCE_METHODS_UTType(DOCAdditions|DOCNode)
+ ___70-[DOCAppProtectionManager _appIntentAccessToContentOfNode:completion:]_block_invoke
+ ___70-[DOCAppProtectionManager _appIntentAccessToContentOfNode:completion:]_block_invoke_2
+ ___83-[DOCAppProtectionManager _appIntentAccessToApplication:isFileProvider:completion:]_block_invoke
+ ___block_descriptor_48_e8_32s40bs_e30_v24?0"NSNumber"8"NSError"16ls32l8s40l8
+ ___block_descriptor_56_e8_32s40bs48bs_e30_v24?0"NSString"8"NSError"16ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48bs_e21_v20?0"NSString"8B16ls32l8s40l8s48l8
+ ___block_descriptor_56_e8_32s40s48bs_e8_v16?0Q8ls32l8s40l8s48l8
+ _symbolic _____ySo6FINodeCSgG s23_ContiguousArrayStorageC
+ _symbolic _____ySo6FPItemCSgG s23_ContiguousArrayStorageC
+ _type_layout_string So28NSFileProviderItemIdentifiera
- +[DOCFeature agenticTools]
- GCC_except_table57
- GCC_except_table68
- GCC_except_table77
- __OBJC_$_CATEGORY_UTType_$_DOCNode
- __OBJC_$_CLASS_METHODS_UTType(DOCNode|DOCAdditions)
- __OBJC_$_INSTANCE_METHODS_UTType(DOCNode|DOCAdditions)
- _type_layout_string So18FPProviderDomainIDa
CStrings:
+ "-[DOCAppProtectionManager _appIntentAccessToApplication:isFileProvider:completion:]_block_invoke"
+ "-[DOCAppProtectionManager _appIntentAccessToContentOfNode:completion:]_block_invoke_2"
+ "[PROTECTED APPS] %s denying App Intent access (%lu) to node: %@ protected by: %@"
+ "[PROTECTED APPS] %s getIsChallengeCurrentlyRequiredForSubject: %@ failed with error: %@"
+ "v16@?0Q8"
+ "v20@?0@\"NSString\"8B16"
+ "v24@?0@\"NSNumber\"8@\"NSError\"16"
```
