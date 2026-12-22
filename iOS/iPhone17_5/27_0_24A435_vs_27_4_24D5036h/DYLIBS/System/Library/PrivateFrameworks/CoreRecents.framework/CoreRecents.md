## CoreRecents

> `/System/Library/PrivateFrameworks/CoreRecents.framework/CoreRecents`

```diff

-1234.100.1.0.0
-  __TEXT.__text: 0xc63c
-  __TEXT.__objc_methlist: 0x11f4
-  __TEXT.__const: 0xf0
+1237.300.2.0.0
+  __TEXT.__text: 0xc730
+  __TEXT.__objc_methlist: 0x11dc
+  __TEXT.__const: 0xe8
   __TEXT.__cstring: 0x9e9
-  __TEXT.__oslogstring: 0x827
-  __TEXT.__gcc_except_tab: 0x15c
+  __TEXT.__oslogstring: 0x7e8
+  __TEXT.__gcc_except_tab: 0x150
   __TEXT.__unwind_info: 0x4c0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x6f0
+  __DATA_CONST.__const: 0x6c8
   __DATA_CONST.__objc_classlist: 0x80
   __DATA_CONST.__objc_catlist: 0x40
   __DATA_CONST.__objc_protolist: 0x30
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xb98
+  __DATA_CONST.__objc_selrefs: 0xb88
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x60
   __DATA_CONST.__got: 0x1a0
   __AUTH_CONST.__const: 0x2e0
   __AUTH_CONST.__cfstring: 0xd40
-  __AUTH_CONST.__objc_const: 0x1830
+  __AUTH_CONST.__objc_const: 0x1800
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0xa0
-  __DATA.__objc_ivar: 0xa8
+  __DATA.__objc_ivar: 0xa4
   __DATA.__data: 0x258
   __DATA.__bss: 0x40
-  __DATA_DIRTY.__objc_data: 0x460
+  __DATA_DIRTY.__objc_data: 0x500
   __DATA_DIRTY.__bss: 0x88
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/libicucore.A.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
-  UUID: 3F44C0D0-A2D1-32B0-9272-53F5F76BC5B4
-  Functions: 407
-  Symbols:   849
-  CStrings:  185
+  UUID: E9AD646B-A0A1-3D83-90BF-2312C33EA13B
+  Functions: 405
+  Symbols:   841
+  CStrings:  184
 
Symbols:
+ GCC_except_table1
+ GCC_except_table12
+ GCC_except_table6
+ GCC_except_table9
+ ___block_descriptor_56_e8_32s40r48r_e30_v24?0"NSString"8"NSArray"16ls32l8r40l8r48l8
+ ___block_descriptor_64_e8_32s40s48r56r_e17_v16?0"NSError"8ls32l8r48l8r56l8s40l8
- -[CRRecentContactsLibraryRemoteAccess initWithConnection:searchTimeout:]
- -[CRRecentContactsLibraryRemoteAccess searchTimeout]
- GCC_except_table10
- GCC_except_table13
- GCC_except_table2
- GCC_except_table7
- _OBJC_IVAR_$_CRRecentContactsLibraryRemoteAccess._searchTimeout
- ___block_descriptor_40_e8_32s_e17_v16?0"NSError"8ls32l8
- ___block_descriptor_48_e8_32s40r_e30_v24?0"NSString"8"NSArray"16ls32l8r40l8
- ___block_descriptor_56_e8_32s40r48r_e29_v24?0"NSArray"8"NSError"16lr40l8r48l8s32l8
- _dispatch_semaphore_create
- _dispatch_semaphore_signal
- _dispatch_semaphore_wait
- _dispatch_time
Functions:
+ ___59-[CRRecentContactsLibraryRemoteAccess executeSearch:error:]_block_invoke.6
~ -[CRRecentContactsLibraryRemoteAccess executeSearch:error:] : 648 -> 580
~ ___59-[CRRecentContactsLibraryRemoteAccess executeSearch:error:]_block_invoke : 156 -> 140
~ -[CRRecentContactsLibraryRemoteAccess initWithConnection:] : 8 -> 124
- -[CRRecentContactsLibraryRemoteAccess initWithConnection:searchTimeout:]
~ -[CRRecentContactsLibraryRemoteAccess restorePreviouslyDeletedRecentContacts:error:] : 572 -> 580
~ ___84-[CRRecentContactsLibraryRemoteAccess restorePreviouslyDeletedRecentContacts:error:]_block_invoke : 124 -> 140
~ ___75-[CRRecentContactsLibraryRemoteAccess recentContactsWithIdentifiers:error:]_block_invoke : 124 -> 140
~ -[CRRecentContactsLibraryRemoteAccess deleteUsingQuery:error:] : 736 -> 912
~ ___62-[CRRecentContactsLibraryRemoteAccess deleteUsingQuery:error:]_block_invoke : 124 -> 140
~ ___62-[CRRecentContactsLibraryRemoteAccess deleteUsingQuery:error:]_block_invoke_3 : 292 -> 288
~ ___62-[CRRecentContactsLibraryRemoteAccess deleteUsingQuery:error:]_block_invoke_4 : 108 -> 172
- -[CRRecentContactsLibraryRemoteAccess searchTimeout]
- -[CRRecentContactsLibraryRemoteAccess executeSearch:error:].cold.1
CStrings:
- "Timed out after %.1fs waiting for recentsd to service a search"
```
