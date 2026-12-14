## ContainerManagerCommon

> `/System/Library/PrivateFrameworks/ContainerManagerCommon.framework/ContainerManagerCommon`

```diff

-833.40.18.0.1
-  __TEXT.__text: 0x10b69c
-  __TEXT.__objc_methlist: 0xb634
+833.62.1.0.0
+  __TEXT.__text: 0x10c8c8
+  __TEXT.__objc_methlist: 0xb6bc
   __TEXT.__const: 0x1620
-  __TEXT.__cstring: 0xa13c
-  __TEXT.__swift5_typeref: 0x889
-  __TEXT.__oslogstring: 0x10329
+  __TEXT.__cstring: 0xa1ec
+  __TEXT.__swift5_typeref: 0x895
+  __TEXT.__oslogstring: 0x103ac
   __TEXT.__constg_swiftt: 0x7b0
   __TEXT.__swift5_reflstr: 0x56a
   __TEXT.__swift5_fieldmd: 0x644

   __TEXT.__swift5_protos: 0x18
   __TEXT.__gcc_except_tab: 0x255c
   __TEXT.__ustring: 0x16c
-  __TEXT.__unwind_info: 0x27a0
-  __TEXT.__eh_frame: 0xa74
+  __TEXT.__unwind_info: 0x27c0
+  __TEXT.__eh_frame: 0xaa4
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_catlist: 0x30
   __DATA_CONST.__objc_protolist: 0x620
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x3a28
+  __DATA_CONST.__objc_selrefs: 0x3a68
   __DATA_CONST.__objc_protorefs: 0x1b0
   __DATA_CONST.__objc_superrefs: 0x4a8
   __DATA_CONST.__objc_arraydata: 0x2e8
   __DATA_CONST.__got: 0x548
   __AUTH_CONST.__const: 0x15c0
-  __AUTH_CONST.__cfstring: 0x4e60
-  __AUTH_CONST.__objc_const: 0x17da0
+  __AUTH_CONST.__cfstring: 0x4e80
+  __AUTH_CONST.__objc_const: 0x17e30
   __AUTH_CONST.__objc_dictobj: 0x118
   __AUTH_CONST.__objc_intobj: 0x15a8
   __AUTH_CONST.__objc_arrayobj: 0xf0
   __AUTH_CONST.__auth_got: 0x1448
   __AUTH.__objc_data: 0xea8
   __AUTH.__data: 0x1b8
-  __DATA.__objc_ivar: 0xc5c
-  __DATA.__data: 0x3db0
+  __DATA.__objc_ivar: 0xc60
+  __DATA.__data: 0x3dd0
   __DATA.__crash_info: 0x148
   __DATA.__bss: 0xe38
   __DATA.__common: 0x48
   __DATA_DIRTY.__objc_data: 0x3198
-  __DATA_DIRTY.__data: 0x568
+  __DATA_DIRTY.__data: 0x578
   __DATA_DIRTY.__bss: 0x7f0
   __DATA_DIRTY.__common: 0x58
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  Functions: 3932
-  Symbols:   7095
-  CStrings:  2155
+  Functions: 3944
+  Symbols:   7103
+  CStrings:  2162
 
Symbols:
+ +[MCMUserIdentityCache _homeDirectoryURLForDataSeparatedPersonaAttributes:]
+ -[MCMContainerCacheEntry adoptCreatorFromMetadata:]
+ -[MCMContainerCacheEntry creator]
+ -[MCMContainerCacheEntry initWithIdentifier:containerPath:schemaVersion:posixOwnership:instanceUUID:uuid:creator:metadata:userIdentityCache:]
+ -[MCMContainerCacheEntry setCreator:]
+ -[MCMContainerClassCache _concurrent_generateCacheEntryWithURL:identifier:containerPath:schemaVersion:posixOwnership:instanceUUID:uuid:creator:metadata:]
+ -[MCMContainerPath _urlForPart:partDomain:relativeToDataRootURL:error:]
+ -[MCMContainerPath canonicalURLForPart:partDomain:error:]
+ GCC_except_table2387
+ GCC_except_table2443
+ GCC_except_table2459
+ GCC_except_table2480
+ GCC_except_table2549
+ GCC_except_table2561
+ GCC_except_table2630
+ GCC_except_table2642
+ GCC_except_table2667
+ GCC_except_table2690
+ GCC_except_table2700
+ GCC_except_table2731
+ GCC_except_table2736
+ GCC_except_table2787
+ GCC_except_table2791
+ GCC_except_table2958
+ GCC_except_table2962
+ GCC_except_table3045
+ _OBJC_IVAR_$_MCMContainerCacheEntry._creator
+ _symbolic Spy_____GSg s4Int8V
- -[MCMContainerCacheEntry initWithIdentifier:containerPath:schemaVersion:posixOwnership:instanceUUID:uuid:metadata:userIdentityCache:]
- -[MCMContainerClassCache _concurrent_generateCacheEntryWithURL:identifier:containerPath:schemaVersion:posixOwnership:instanceUUID:uuid:metadata:]
- GCC_except_table2386
- GCC_except_table2440
- GCC_except_table2456
- GCC_except_table2477
- GCC_except_table2546
- GCC_except_table2558
- GCC_except_table2627
- GCC_except_table2639
- GCC_except_table2664
- GCC_except_table2687
- GCC_except_table2697
- GCC_except_table2722
- GCC_except_table2733
- GCC_except_table2784
- GCC_except_table2788
- GCC_except_table2955
- GCC_except_table2959
- GCC_except_table3039
CStrings:
+ "18:04:18"
+ "<%@: %p; identifier = %@, generation = %llu, containerPath = %@, schemaVersion = %@, uuid = %@, posixOwnership = %@, fsNode = %@, instanceUUID = %@, creator = %@%s%s>"
+ "Could not canonicalize container data root [%@]; error = %@"
+ "Could not resolve persona layout path [%@], using it as is; error = %@"
+ "Identity record creator field is unterminated"
+ "Identity record creator is not an acceptable "
+ "Identity record creator is not valid UTF-8"
+ "MobileContainerManager-833.62.1~5"
+ "Nov 14 2026"
+ "creator"
+ "creator: "
+ "\xa1"
- "16:56:16"
- "<%@: %p; identifier = %@, generation = %llu, containerPath = %@, schemaVersion = %@, uuid = %@, posixOwnership = %@, fsNode = %@, instanceUUID = %@%s%s>"
- "MobileContainerManager-833.40.18.0.1~91"
- "Oct  3 2026"
- "\x91"
```
