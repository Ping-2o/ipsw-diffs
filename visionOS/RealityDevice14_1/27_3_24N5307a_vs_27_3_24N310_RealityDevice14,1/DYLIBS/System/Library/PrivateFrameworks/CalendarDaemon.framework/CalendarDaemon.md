## CalendarDaemon

> `/System/Library/PrivateFrameworks/CalendarDaemon.framework/CalendarDaemon`

### Sections with Same Size but Changed Content

- `__TEXT.__cstring`

```diff

 1246.3.4.0.0
-  __TEXT.__text: 0x78ee8
-  __TEXT.__objc_methlist: 0x69a4
+  __TEXT.__text: 0x79588
+  __TEXT.__objc_methlist: 0x69cc
   __TEXT.__cstring: 0x7520
   __TEXT.__const: 0x1a0
-  __TEXT.__oslogstring: 0x8bc3
-  __TEXT.__gcc_except_tab: 0x1bcc
+  __TEXT.__oslogstring: 0x8bcd
+  __TEXT.__gcc_except_tab: 0x1c00
   __TEXT.__dlopen_cstrs: 0xc0
   __TEXT.__ustring: 0x4
-  __TEXT.__unwind_info: 0x1d70
+  __TEXT.__unwind_info: 0x1d98
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x1c8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3540
+  __DATA_CONST.__objc_selrefs: 0x3570
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x2d0
   __DATA_CONST.__objc_arraydata: 0x350
   __DATA_CONST.__got: 0xa60
-  __AUTH_CONST.__const: 0x2840
+  __AUTH_CONST.__const: 0x2870
   __AUTH_CONST.__cfstring: 0x7e60
-  __AUTH_CONST.__objc_const: 0xcec0
+  __AUTH_CONST.__objc_const: 0xcee0
   __AUTH_CONST.__objc_intobj: 0x498
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__auth_got: 0x1c90
   __AUTH.__objc_data: 0x460
-  __DATA.__objc_ivar: 0x868
+  __DATA.__objc_ivar: 0x86c
   __DATA.__data: 0x1728
   __DATA.__bss: 0x1f8
   __DATA.__common: 0x8

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
   - /usr/lib/libz.1.dylib
-  Functions: 2424
-  Symbols:   5648
+  Functions: 2431
+  Symbols:   5663
   CStrings:  1811
 
Symbols:
+ -[CADSpotlightIndexer _isJunkOrMaybeJunkEvent:]
+ -[CADSpotlightIndexer _shouldPermitOrganizerWithEmail:phoneNumber:]
+ -[CADSpotlightIndexer _withOrganizerPermitCache:]
+ GCC_except_table125
+ GCC_except_table141
+ GCC_except_table41
+ GCC_except_table47
+ GCC_except_table69
+ GCC_except_table71
+ GCC_except_table88
+ GCC_except_table92
+ _OBJC_IVAR_$_CADSpotlightIndexer._organizerPermitCache
+ ___41-[CADSpotlightIndexer _incrementalUpdate]_block_invoke
+ ___49-[CADSpotlightIndexer _continueReindexWithState:]_block_invoke
+ ___67-[CADSpotlightIndexer _shouldPermitOrganizerWithEmail:phoneNumber:]_block_invoke
+ ___99-[CADSpotlightIndexer reindexItemsWithIdentifiers:bundleID:protectionClass:acknowledgementHandler:]_block_invoke_2
+ ___block_descriptor_64_e8_32s40s48s56s_e5_v8?0l
- GCC_except_table134
- GCC_except_table57
CStrings:
+ "Skip indexing event that is or could be junk"
- "Skip indexing event marked as junk"
```
