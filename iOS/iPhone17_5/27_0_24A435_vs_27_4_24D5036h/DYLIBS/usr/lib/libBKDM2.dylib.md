## libBKDM2.dylib

> `/usr/lib/libBKDM2.dylib`

```diff

-980.0.26.0.0
-  __TEXT.__text: 0x88640
+980.80.3.0.0
+  __TEXT.__text: 0x88f74
   __TEXT.__lazy_helpers: 0xa8
-  __TEXT.__objc_methlist: 0x61bc
-  __TEXT.__const: 0xd7f8
-  __TEXT.__cstring: 0x832a
-  __TEXT.__oslogstring: 0x52f7
+  __TEXT.__objc_methlist: 0x620c
+  __TEXT.__const: 0xd802
+  __TEXT.__cstring: 0x8419
+  __TEXT.__oslogstring: 0x534b
   __TEXT.__gcc_except_tab: 0x1a88
   __TEXT.__ustring: 0x11c
-  __TEXT.__unwind_info: 0x1050
+  __TEXT.__unwind_info: 0x1060
   __TEXT.__eh_frame: 0x50
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x16d8
+  __DATA_CONST.__const: 0x16e8
   __DATA_CONST.__objc_classlist: 0xf8
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x40b0
+  __DATA_CONST.__objc_selrefs: 0x40f0
   __DATA_CONST.__objc_superrefs: 0xd0
-  __DATA_CONST.__objc_arraydata: 0x4d8
-  __DATA_CONST.__got: 0x4a8
+  __DATA_CONST.__objc_arraydata: 0x4e8
+  __DATA_CONST.__got: 0x4b0
   __AUTH_CONST.__const: 0xc28
-  __AUTH_CONST.__cfstring: 0x6c40
-  __AUTH_CONST.__objc_const: 0xa490
+  __AUTH_CONST.__cfstring: 0x6d00
+  __AUTH_CONST.__objc_const: 0xa4f0
   __AUTH_CONST.__lazy_load_got: 0x10
   __AUTH_CONST.__objc_intobj: 0x420
   __AUTH_CONST.__objc_dictobj: 0xf0
   __AUTH_CONST.__objc_arrayobj: 0x1b0
-  __AUTH_CONST.__auth_got: 0x7d0
-  __AUTH.__objc_data: 0x280
-  __DATA.__objc_ivar: 0xbb4
+  __AUTH_CONST.__auth_got: 0x7f0
+  __AUTH.__objc_data: 0x1e0
+  __DATA.__objc_ivar: 0xbc0
   __DATA.__data: 0x884
-  __DATA.__bss: 0x59
+  __DATA.__bss: 0x49
   __DATA.__common: 0x10
-  __DATA_DIRTY.__objc_data: 0x730
+  __DATA_DIRTY.__objc_data: 0x7d0
   __DATA_DIRTY.__data: 0x1c
   __DATA_DIRTY.__common: 0x40
-  __DATA_DIRTY.__bss: 0xaa
+  __DATA_DIRTY.__bss: 0xba
   - /System/Library/Frameworks/AVFoundation.framework/AVFoundation
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreMedia.framework/CoreMedia

   - /usr/lib/libSystemHealth.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 57462200-C66C-319C-8AE4-1724B0FAFFF3
-  Functions: 3153
-  Symbols:   4576
-  CStrings:  1828
+  - /usr/lib/libtailspin.dylib
+  UUID: D5E55A33-8A65-330E-9512-C1C2273814B7
+  Functions: 3165
+  Symbols:   4595
+  CStrings:  1840
 
Symbols:
+ +[BLHelper writeTailspinToFile:]
+ -[BioLog logTailspin]
+ -[BioLog setPurgeableAtPath:directory:]
+ -[BiometricKitXPCServerPearl addDeviceSpecificProperties:]
+ -[BiometricKitXPCServerPearl avcMatchSeqTypeFromSecureFaceDetectMatchSeqType:]
+ -[BiometricKitXPCServerPearl avcMatchTriggerFromSecureFaceDetectMatchTrigger:]
+ GCC_except_table19
+ GCC_except_table240
+ GCC_except_table250
+ GCC_except_table266
+ GCC_except_table270
+ GCC_except_table273
+ GCC_except_table276
+ GCC_except_table282
+ GCC_except_table283
+ GCC_except_table291
+ GCC_except_table292
+ GCC_except_table33
+ GCC_except_table48
+ GCC_except_table51
+ GCC_except_table55
+ GCC_except_table70
+ _OBJC_IVAR_$_BioLog._firstFrameLogged
+ _OBJC_IVAR_$_BiometricKitXPCServerPearl._secureFaceDetectMatchSeqType
+ _OBJC_IVAR_$_BiometricKitXPCServerPearl._secureFaceDetectMatchTrigger
+ _TSPDumpOptions_Symbolicate
+ ___21-[BioLog logTailspin]_block_invoke
+ __oidAppleExtendedKeyUsageSWUpdateSigning
+ _close
+ _oidAppleExtendedKeyUsageSWUpdateSigning
+ _open
+ _tailspin_dump_output_with_options_sync
+ _unlink
- GCC_except_table238
- GCC_except_table248
- GCC_except_table264
- GCC_except_table268
- GCC_except_table271
- GCC_except_table274
- GCC_except_table280
- GCC_except_table281
- GCC_except_table287
- GCC_except_table290
- GCC_except_table45
- GCC_except_table50
- GCC_except_table52
- GCC_except_table69
CStrings:
+ "(void *)fidLog - data.bytes + sizeof(*fidLog) <= data.length"
+ "(void *)fidLog >= data.bytes"
+ ".tailspin"
+ "BKDPHasFaceIDInExclave"
+ "BKDPRequiresFaceIDLatencyMitigation"
+ "BioLogRetention"
+ "Couldn't create OS Log for 'com.apple.BiometricKit.BioLogRetention'!\n"
+ "analytics_biolockout_reason"
+ "bioLogRetentionMarkFilesPurgeable"
+ "deviceProperties"
+ "fidLog"
+ "fidLog->length <= sizeof(fidLog->data)"
+ "fidLog->length > 0"
+ "logTailspin > %@\n"
+ "logTailspin not captured\n"
+ "processSecureFaceDetectRequestMessage: start:<%{public}@> sequenceNumber:%u matchRetryType:%u periocularMatchState:0x%x matchTrigger:%u predictedMatchSeqType:%u\n"
+ "seq-%05d%@"
- "BioLog-Retention"
- "Couldn't create OS Log for 'com.apple.BiometricKit.BioLog-Retention'!\n"
- "fidLogPtr - data.bytes + fidLogSize <= data.length"
- "fidLogPtr >= data.bytes"
- "processSecureFaceDetectRequestMessage: start:<%{public}@> sequenceNumber:%u matchRetryType:%u periocularMatchState:0x%x\n"
```
