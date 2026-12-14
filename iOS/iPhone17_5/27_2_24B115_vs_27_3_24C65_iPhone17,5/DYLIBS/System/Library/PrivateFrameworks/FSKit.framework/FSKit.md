## FSKit

> `/System/Library/PrivateFrameworks/FSKit.framework/FSKit`

```diff

-974.40.12.0.0
-  __TEXT.__text: 0x53dec
-  __TEXT.__objc_methlist: 0x6378
+974.60.6.0.0
+  __TEXT.__text: 0x5402c
+  __TEXT.__objc_methlist: 0x63c8
   __TEXT.__const: 0x498
   __TEXT.__gcc_except_tab: 0xe64
-  __TEXT.__oslogstring: 0x3fb6
-  __TEXT.__cstring: 0x67df
+  __TEXT.__oslogstring: 0x40f6
+  __TEXT.__cstring: 0x682f
   __TEXT.__swift5_typeref: 0x264
   __TEXT.__swift5_capture: 0xec
   __TEXT.__swift_as_entry: 0x1c

   __TEXT.__constg_swiftt: 0x210
   __TEXT.__swift5_protos: 0x8
   __TEXT.__swift5_types: 0x8
-  __TEXT.__unwind_info: 0x1850
+  __TEXT.__unwind_info: 0x1858
   __TEXT.__eh_frame: 0x478
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_catlist: 0x28
   __DATA_CONST.__objc_protolist: 0x1c0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2c30
+  __DATA_CONST.__objc_selrefs: 0x2c58
   __DATA_CONST.__objc_protorefs: 0x150
   __DATA_CONST.__objc_superrefs: 0x2e8
   __DATA_CONST.__objc_arraydata: 0x488
   __DATA_CONST.__got: 0x488
   __AUTH_CONST.__const: 0x6f0
-  __AUTH_CONST.__cfstring: 0x2b00
-  __AUTH_CONST.__objc_const: 0xb2e8
+  __AUTH_CONST.__cfstring: 0x2b20
+  __AUTH_CONST.__objc_const: 0xb388
   __AUTH_CONST.__objc_intobj: 0x48
   __AUTH_CONST.__objc_dictobj: 0x2a8
   __AUTH_CONST.__objc_arrayobj: 0x288
   __AUTH_CONST.__auth_got: 0x930
   __AUTH.__objc_data: 0x1bd8
   __AUTH.__data: 0x58
-  __DATA.__objc_ivar: 0x640
+  __DATA.__objc_ivar: 0x64c
   __DATA.__data: 0x1598
   __DATA.__bss: 0x2d0
   __DATA_DIRTY.__objc_data: 0x958

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 2711
-  Symbols:   4263
-  CStrings:  1104
+  Functions: 2714
+  Symbols:   4271
+  CStrings:  1107
 
Symbols:
+ -[FSItemAttributes validMask]
+ -[FSItemSetAttributesRequest reportedConsumedAttributes]
+ -[FSModuleVolume supportedRenameFlags]
+ -[FSModuleVolume supportsRenameWithFlags]
+ GCC_except_table107
+ GCC_except_table176
+ GCC_except_table234
+ GCC_except_table59
+ _OBJC_IVAR_$_FSItemSetAttributesRequest._consumedAttributesReported
+ _OBJC_IVAR_$_FSModuleVolume._supportedRenameFlags
+ _OBJC_IVAR_$_FSModuleVolume._supportsRenameWithFlags
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_FSVolumeHandler
+ _gWarnedUnreportedConsumedAttributes
- GCC_except_table127
- GCC_except_table174
- GCC_except_table232
- GCC_except_table56
- _OUTLINED_FUNCTION_25
CStrings:
+ "%s: module completed setAttributes without setting FSItemSetAttributesRequest.consumedAttributes. FSKit has to assume every requested attribute was applied. Explicitly set consumedAttributes to 0 if nothing was applied."
+ "%s: module did not consume attributes 0x%llx of requested 0x%llx"
+ "%s: volume doesn't support rename flags 0x%lx (requested 0x%lx, supported 0x%lx). Error = %d."
+ "-[FSItemSetAttributesRequest reportedConsumedAttributes]"
+ "FSItemAttrConsumedSet"
- "%s: rename flags aren't supported (requested 0x%x). Error = %d."
- "Y"
```
