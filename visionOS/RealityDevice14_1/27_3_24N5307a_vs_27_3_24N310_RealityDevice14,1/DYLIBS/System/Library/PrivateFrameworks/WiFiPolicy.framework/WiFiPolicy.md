## WiFiPolicy

> `/System/Library/PrivateFrameworks/WiFiPolicy.framework/WiFiPolicy`

```diff

 1079.4.0.0.0
-  __TEXT.__text: 0xe1178
+  __TEXT.__text: 0xe1174
   __TEXT.__objc_methlist: 0x13840
   __TEXT.__const: 0x838
-  __TEXT.__cstring: 0x240ab
+  __TEXT.__cstring: 0x240eb
   __TEXT.__oslogstring: 0x48be
   __TEXT.__gcc_except_tab: 0x1874
   __TEXT.__dlopen_cstrs: 0xa8

   __DATA_CONST.__objc_arraydata: 0x1548
   __DATA_CONST.__got: 0xb70
   __AUTH_CONST.__const: 0x22a0
-  __AUTH_CONST.__cfstring: 0x20080
+  __AUTH_CONST.__cfstring: 0x200a0
   __AUTH_CONST.__objc_const: 0x253b8
   __AUTH_CONST.__weak_auth_got: 0x10
   __AUTH_CONST.__objc_intobj: 0x1a58

   __AUTH.__objc_data: 0x5c8
   __DATA.__objc_ivar: 0x2520
   __DATA.__data: 0x1c40
-  __DATA.__bss: 0x49
+  __DATA.__bss: 0x48
   __DATA_DIRTY.__objc_data: 0x3558
   __DATA_DIRTY.__data: 0x160
   __DATA_DIRTY.__bss: 0x380

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   Functions: 7123
-  Symbols:   11817
-  CStrings:  5160
+  Symbols:   11816
+  CStrings:  5161
 
Symbols:
- __isSeedInstall
Functions:
~ -[WiFiUsageLinkSession performLinkTestFor:isTriggeredByFault:] : 964 -> 996
~ -[WFMeasure initWithType:andReason:prevTestedOptions:prevTestedTrafficClass:andInterfaceName:] : 1576 -> 1564
~ -[WiFiUsageSession _generateState] : 1016 -> 1020
~ +[WiFiUsagePrivacyFilter initialize] : 52 -> 40
~ +[WiFiUsagePrivacyFilter isInternalOrSeedInstall] : 28 -> 12
CStrings:
+ "%s Rejected due to [WiFiUsagePrivacyFilter isInternalInstall]\n"
```
