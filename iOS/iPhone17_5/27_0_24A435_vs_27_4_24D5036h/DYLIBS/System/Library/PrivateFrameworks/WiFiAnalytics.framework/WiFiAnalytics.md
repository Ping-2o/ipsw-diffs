## WiFiAnalytics

> `/System/Library/PrivateFrameworks/WiFiAnalytics.framework/WiFiAnalytics`

```diff

-825.58.0.0.0
-  __TEXT.__text: 0x156090
-  __TEXT.__objc_methlist: 0x10690
-  __TEXT.__const: 0x3d8
+835.1.0.0.0
+  __TEXT.__text: 0x15633c
+  __TEXT.__objc_methlist: 0x106a8
+  __TEXT.__const: 0x3e0
   __TEXT.__dlopen_cstrs: 0x56
-  __TEXT.__cstring: 0x14e24
-  __TEXT.__oslogstring: 0x11b30
+  __TEXT.__cstring: 0x14e23
+  __TEXT.__oslogstring: 0x11b46
   __TEXT.__constg_swiftt: 0x1e0
   __TEXT.__swift5_typeref: 0x154
   __TEXT.__swift5_reflstr: 0xb1

   __TEXT.__swift5_capture: 0x1b0
   __TEXT.__swift5_types: 0x4
   __TEXT.__gcc_except_tab: 0x2754
-  __TEXT.__unwind_info: 0x2a38
+  __TEXT.__unwind_info: 0x2a30
   __TEXT.__eh_frame: 0x2d8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x40
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x8ce0
+  __DATA_CONST.__objc_selrefs: 0x8cf0
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x390
   __DATA_CONST.__objc_arraydata: 0xa40

   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__objc_dictobj: 0x78
   __AUTH_CONST.__auth_got: 0x8d8
-  __AUTH.__objc_data: 0x458
+  __AUTH.__objc_data: 0x408
   __DATA.__objc_ivar: 0xff4
   __DATA.__data: 0x398
-  __DATA.__bss: 0x1c
-  __DATA.__common: 0x410
+  __DATA.__bss: 0x20
   __DATA_DIRTY.__objc_ivar: 0x120
-  __DATA_DIRTY.__objc_data: 0x2b48
+  __DATA_DIRTY.__objc_data: 0x2b98
   __DATA_DIRTY.__data: 0xa0
-  __DATA_DIRTY.__bss: 0x168
-  __DATA_DIRTY.__common: 0xde8
+  __DATA_DIRTY.__bss: 0x170
+  __DATA_DIRTY.__common: 0x11f8
   - /System/Library/Frameworks/CoreData.framework/CoreData
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreLocation.framework/CoreLocation

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: D5D5762A-FD87-3FDC-845F-BECDF11E6B30
-  Functions: 6053
-  Symbols:   8840
+  UUID: C3EDCF5E-9118-37FB-B18A-76FB261A72C5
+  Functions: 6057
+  Symbols:   8846
   CStrings:  4080
 
Symbols:
+ +[WAUtil setSamplingDisabledForTesting:]
+ -[WAEvent caSamplingPercentage]
+ -[WAEventRoamStatus caSamplingPercentage]
+ GCC_except_table108
+ GCC_except_table110
+ GCC_except_table122
+ GCC_except_table124
+ GCC_except_table126
+ GCC_except_table137
+ GCC_except_table150
+ GCC_except_table156
+ GCC_except_table163
+ GCC_except_table169
+ GCC_except_table187
+ GCC_except_table193
+ GCC_except_table199
+ GCC_except_table205
+ GCC_except_table211
+ GCC_except_table216
+ GCC_except_table60
+ GCC_except_table66
+ GCC_except_table78
+ GCC_except_table84
+ GCC_except_table90
+ GCC_except_table96
+ ___38-[WAClient _failInvocation:withError:]_block_invoke_2
+ __samplingDisabledForTesting
- GCC_except_table101
- GCC_except_table107
- GCC_except_table125
- GCC_except_table129
- GCC_except_table133
- GCC_except_table143
- GCC_except_table149
- GCC_except_table155
- GCC_except_table162
- GCC_except_table168
- GCC_except_table174
- GCC_except_table180
- GCC_except_table186
- GCC_except_table192
- GCC_except_table198
- GCC_except_table204
- GCC_except_table210
- GCC_except_table215
- GCC_except_table83
- GCC_except_table89
- GCC_except_table95
CStrings:
+ "%{public}s::%d:User manual join ssid = %@ bssid = %@ joinReason = %@ subReason = %@, checking the most recent leave event from ssid = %@, bssid = %@, isLeaveByTD = %@ entity = %@ leaveReason = %@, isLeaveToManualJoinIntervalValid = %@ interval = %@, isLeaveFromSameJoinNetwork = %@, isAlreadyEdgeBSS = %@, neutralize auto-leave decision %@"
+ "WiFiAnalytics-835.1 Dec  3 2026 18:03:53"
- "%{public}s::%d:User manual join ssid = %@ bssid = %@ joinReason = %@ subReason = %@, checking the most recent leave event from ssid = %@, bssid = %@, isLeaveByTD = %@ entity = %@ leaveReason = %@, isLeaveToManualJoinIntervalValid = %@ interval = %@, isLeaveFromSameJoinNetwork = %@, disable isEdgeForLeave decision %@"
- "WiFiAnalytics-825.58 Aug 27 2026 20:48:17"
```
