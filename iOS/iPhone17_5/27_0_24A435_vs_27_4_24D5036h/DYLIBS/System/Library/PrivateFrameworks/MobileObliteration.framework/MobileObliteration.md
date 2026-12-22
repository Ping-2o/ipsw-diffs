## MobileObliteration

> `/System/Library/PrivateFrameworks/MobileObliteration.framework/MobileObliteration`

```diff

-402.0.0.0.0
-  __TEXT.__text: 0xd18
-  __TEXT.__objc_methlist: 0x16c
-  __TEXT.__cstring: 0x442
-  __TEXT.__const: 0x48
-  __TEXT.__gcc_except_tab: 0x14
-  __TEXT.__oslogstring: 0x18e
-  __TEXT.__unwind_info: 0xa8
+402.80.2.0.0
+  __TEXT.__text: 0x1a58
+  __TEXT.__objc_methlist: 0x19c
+  __TEXT.__cstring: 0x695
+  __TEXT.__const: 0x50
+  __TEXT.__gcc_except_tab: 0x34
+  __TEXT.__oslogstring: 0x240
+  __TEXT.__unwind_info: 0xd8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x180
+  __DATA_CONST.__const: 0x1d8
   __DATA_CONST.__objc_classlist: 0x8
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x138
+  __DATA_CONST.__objc_selrefs: 0x1f0
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x8
+  __DATA_CONST.__objc_arraydata: 0x48
   __DATA_CONST.__got: 0x0
   __AUTH_CONST.__const: 0x20
-  __AUTH_CONST.__cfstring: 0x480
-  __AUTH_CONST.__objc_const: 0x1c0
+  __AUTH_CONST.__cfstring: 0x6e0
+  __AUTH_CONST.__objc_const: 0x1d0
+  __AUTH_CONST.__objc_arrayobj: 0x18
+  __AUTH_CONST.__objc_intobj: 0x48
   __AUTH_CONST.__auth_got: 0x0
   __DATA.__objc_ivar: 0x4
   __DATA.__data: 0xc0

   - /System/Library/PrivateFrameworks/MobileSystemServices.framework/MobileSystemServices
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: F30FD745-D86B-32DA-A389-FF305AD6F74E
-  Functions: 24
-  Symbols:   157
-  CStrings:  53
+  UUID: 8BAA369D-94F3-3073-AEBE-35811E6EE7EA
+  Functions: 39
+  Symbols:   194
+  CStrings:  78
 
Symbols:
+ -[MOXPCClient clearSecureEraseState]
+ -[MOXPCClient getSecureEraseState:]
+ GCC_except_table12
+ GCC_except_table9
+ _CFDataGetTypeID
+ _IORegistryEntrySearchCFProperty
+ _IOServiceGetMatchingService
+ _IOServiceMatching
+ _Mobile_Obliterate_ClearSecureEraseState
+ _Mobile_Obliterate_CopyStatistics
+ _Mobile_Obliterate_GetSecureEraseState
+ _OBJC_CLASS_$_NSCharacterSet
+ _OBJC_CLASS_$_NSConstantArray
+ _OBJC_CLASS_$_NSConstantIntegerNumber
+ _OBJC_CLASS_$_NSMutableArray
+ _OBJC_CLASS_$_NSMutableDictionary
+ _OBJC_CLASS_$_NSNumber
+ _OBJC_CLASS_$_NSRegularExpression
+ _OBJC_CLASS_$_NSString
+ ___35-[MOXPCClient getSecureEraseState:]_block_invoke
+ ___36-[MOXPCClient clearSecureEraseState]_block_invoke
+ ___block_descriptor_48_e8_32r40r_e20_v24?0"NSError"8q16lr32l8r40l8
+ _kObliterationStatisticsEndTimestampKey
+ _kObliterationStatisticsErrorKey
+ _kObliterationStatisticsFailureCodesKey
+ _kObliterationStatisticsSanitizeStatusKey
+ _kObliterationStatisticsStartTimestampKey
+ _kObliterationStatisticsTypeKey
+ _match_group
+ _objc_release_x23
+ _objc_release_x25
+ _objc_release_x26
+ _objc_release_x28
+ _objc_retain
+ _objc_retain_x23
+ _obliteration_type_from_name
+ _strtoull
CStrings:
+ "BrickOnly"
+ "EACS"
+ "EndTimestamp"
+ "EpDM"
+ "FailureCodes"
+ "IODTNVRAM"
+ "IOService"
+ "MarkerCreate"
+ "RRTS"
+ "SanitizeStatus"
+ "StartTimestamp"
+ "WipeAndBrick"
+ "XPC Connection Error Handler (clearSecureEraseState) - error: %s (code: %ld, domain: %s)\n"
+ "XPC Connection Error Handler (getSecureEraseState) - error: %s (code: %ld, domain: %s)\n"
+ "^([A-Za-z]+) [Dd]one @([0-9]{1,18}), start=([0-9]{1,18}), Err:(-?[0-9]{1,18}), By:.*, sanitize=(none|success|failed) \\[gF: 0x([0-9A-Fa-f]{16})\\]$"
+ "^([A-Za-z]+) [Dd]one @([0-9]{1,18}), start=([0-9]{1,18}), sanitize=(none|success|failed), Caller: .*, Reason: .* \\[gF: 0x([0-9A-Fa-f]{16})\\]$"
+ "^EACS @([0-9]{1,18}), start=([0-9]{1,18}), sanitize=(none|success|failed), err=0x([0-9A-Fa-f]{1,16})$"
+ "failed"
+ "i"
+ "obliteration"
+ "safeEACS"
+ "safeEpDM"
+ "safeRRTS"
+ "success"
+ "v24@?0@\"NSError\"8q16"
```
