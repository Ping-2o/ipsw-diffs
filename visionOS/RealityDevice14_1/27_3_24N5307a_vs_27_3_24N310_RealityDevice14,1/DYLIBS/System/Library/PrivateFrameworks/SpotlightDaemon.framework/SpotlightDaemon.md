## SpotlightDaemon

> `/System/Library/PrivateFrameworks/SpotlightDaemon.framework/SpotlightDaemon`

```diff

 2465.2.13.400.0
-  __TEXT.__text: 0xd184c
-  __TEXT.__objc_methlist: 0x4f1c
+  __TEXT.__text: 0xd1bdc
+  __TEXT.__objc_methlist: 0x4f3c
   __TEXT.__const: 0x430
-  __TEXT.__cstring: 0x9f9c
+  __TEXT.__cstring: 0x9f79
   __TEXT.__gcc_except_tab: 0x4af4
-  __TEXT.__oslogstring: 0xd80d
+  __TEXT.__oslogstring: 0xd873
   __TEXT.__dlopen_cstrs: 0xf4
-  __TEXT.__unwind_info: 0x2ae0
+  __TEXT.__unwind_info: 0x2ae8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_protolist: 0x50
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3f40
+  __DATA_CONST.__objc_selrefs: 0x3f58
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x158
   __DATA_CONST.__objc_arraydata: 0x330
   __DATA_CONST.__got: 0xbf8
   __AUTH_CONST.__const: 0x5f18
-  __AUTH_CONST.__cfstring: 0x82c0
-  __AUTH_CONST.__objc_const: 0x66d8
+  __AUTH_CONST.__cfstring: 0x8260
+  __AUTH_CONST.__objc_const: 0x6728
   __AUTH_CONST.__weak_auth_got: 0x10
   __AUTH_CONST.__objc_arrayobj: 0x3c0
   __AUTH_CONST.__objc_intobj: 0x228
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__auth_got: 0x1178
   __AUTH.__objc_data: 0x1e0
-  __DATA.__objc_ivar: 0x58c
+  __DATA.__objc_ivar: 0x594
   __DATA.__data: 0x410
   __DATA.__bss: 0x1c8
   __DATA.__common: 0x4

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libutil.dylib
-  Functions: 3640
-  Symbols:   5285
-  CStrings:  2773
+  Functions: 3644
+  Symbols:   5291
+  CStrings:  2776
 
Symbols:
+ -[SDConnectionConfiguration mayUseSupplementalQueryFields]
+ -[SDConnectionConfiguration platformBinary]
+ -[SDConnectionConfiguration shouldLogSupplementalQueryFieldRejection]
+ -[SPCoreSpotlightTask _makeAdditionalQueryGroupsForQueryContext:]
+ -[SPCoreSpotlightTask _makeInstantAnswersQueryGroupsForQueryContext:]
+ GCC_except_table51
+ GCC_except_table55
+ GCC_except_table57
+ GCC_except_table62
+ GCC_except_table65
+ GCC_except_table68
+ GCC_except_table76
+ GCC_except_table79
+ _OBJC_IVAR_$_SDConnectionConfiguration._platformBinary
+ _OBJC_IVAR_$_SDConnectionConfiguration._supplementalQueryFieldRejectionLogged
+ _bundleIDsOutsideScope
- -[SPCoreSpotlightTask _makeAdditionalQueryStringForQueryContext:]
- -[SPCoreSpotlightTask _makeInstantAnswersQueryStringForQueryContext:]
- GCC_except_table50
- GCC_except_table54
- GCC_except_table56
- GCC_except_table61
- GCC_except_table64
- GCC_except_table66
- GCC_except_table74
- GCC_except_table78
CStrings:
+ "Client %@ sent a query without a context dictionary"
+ "Ignoring supplemental query fields from client %@"
+ "abi"
+ "aq"
+ "iab"
+ "iaq"
- "((%@) && (%@ == \"%@\") && (%@))"
- "((%@) && (%@))"
- "23O"
```
