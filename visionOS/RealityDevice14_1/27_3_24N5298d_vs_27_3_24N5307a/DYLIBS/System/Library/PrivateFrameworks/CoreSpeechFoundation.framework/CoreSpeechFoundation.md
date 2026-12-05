## CoreSpeechFoundation

> `/System/Library/PrivateFrameworks/CoreSpeechFoundation.framework/CoreSpeechFoundation`

```diff

-3610.19.5.0.0
-  __TEXT.__text: 0xcfa30
-  __TEXT.__objc_methlist: 0xe300
+3610.19.5.16.1
+  __TEXT.__text: 0xcff88
+  __TEXT.__objc_methlist: 0xe378
   __TEXT.__const: 0xb08
   __TEXT.__dlopen_cstrs: 0x1a0
   __TEXT.__constg_swiftt: 0x25c
   __TEXT.__swift5_typeref: 0x19d
   __TEXT.__swift5_builtin: 0x28
   __TEXT.__swift5_types: 0x20
-  __TEXT.__cstring: 0x16f6f
+  __TEXT.__cstring: 0x16ff0
   __TEXT.__swift5_reflstr: 0x174
   __TEXT.__swift5_assocty: 0x18
   __TEXT.__swift5_fieldmd: 0x180
   __TEXT.__swift5_proto: 0x14
   __TEXT.__swift5_mpenum: 0x8
   __TEXT.__gcc_except_tab: 0x3b8c
-  __TEXT.__oslogstring: 0x1225b
-  __TEXT.__unwind_info: 0x3a90
+  __TEXT.__oslogstring: 0x12330
+  __TEXT.__unwind_info: 0x3aa0
   __TEXT.__eh_frame: 0xe0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
   __DATA_CONST.__const: 0x1068
-  __DATA_CONST.__objc_classlist: 0x798
+  __DATA_CONST.__objc_classlist: 0x7a0
   __DATA_CONST.__objc_catlist: 0x58
   __DATA_CONST.__objc_protolist: 0x238
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x18
-  __DATA_CONST.__objc_selrefs: 0x7940
+  __DATA_CONST.__objc_selrefs: 0x7958
   __DATA_CONST.__objc_protorefs: 0x30
-  __DATA_CONST.__objc_superrefs: 0x598
+  __DATA_CONST.__objc_superrefs: 0x5a0
   __DATA_CONST.__objc_arraydata: 0x1c8
-  __DATA_CONST.__got: 0x1038
-  __AUTH_CONST.__const: 0x3a30
+  __DATA_CONST.__got: 0x1048
+  __AUTH_CONST.__const: 0x3a50
   __AUTH_CONST.__cfstring: 0xa0a0
-  __AUTH_CONST.__objc_const: 0x15c70
+  __AUTH_CONST.__objc_const: 0x15d48
   __AUTH_CONST.__weak_auth_got: 0x28
   __AUTH_CONST.__objc_dictobj: 0x1e0
   __AUTH_CONST.__objc_intobj: 0x4e0
   __AUTH_CONST.__objc_arrayobj: 0xa8
   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__objc_floatobj: 0x1b0
-  __AUTH_CONST.__auth_got: 0xfb0
-  __AUTH.__objc_data: 0x448
-  __DATA.__objc_ivar: 0xe4c
+  __AUTH_CONST.__auth_got: 0xfb8
+  __AUTH.__objc_data: 0x498
+  __DATA.__objc_ivar: 0xe54
   __DATA.__data: 0x1ae0
   __DATA.__bss: 0x9e8
   __DATA_DIRTY.__objc_data: 0x4860
   __DATA_DIRTY.__data: 0x2e0
-  __DATA_DIRTY.__bss: 0x620
+  __DATA_DIRTY.__bss: 0x630
   __DATA_DIRTY.__common: 0x70
   - /System/Library/Frameworks/AVFAudio.framework/AVFAudio
   - /System/Library/Frameworks/Accelerate.framework/Accelerate

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 5443
-  Symbols:   10218
-  CStrings:  3841
+  Functions: 5454
+  Symbols:   10241
+  CStrings:  3846
 
Symbols:
+ +[CSIntelligenceAsrOnServerEnabledMonitor sharedInstance]
+ -[CSIntelligenceAsrOnServerEnabledMonitor _checkAsrOnServerEnabled]
+ -[CSIntelligenceAsrOnServerEnabledMonitor _didReceiveAsrOnServerEnabledChanged:]
+ -[CSIntelligenceAsrOnServerEnabledMonitor _notifyObserver:withEnabled:]
+ -[CSIntelligenceAsrOnServerEnabledMonitor _startMonitoringWithQueue:]
+ -[CSIntelligenceAsrOnServerEnabledMonitor _stopMonitoring]
+ -[CSIntelligenceAsrOnServerEnabledMonitor init]
+ -[CSIntelligenceAsrOnServerEnabledMonitor isEnabled]
+ GCC_except_table4948
+ GCC_except_table4958
+ GCC_except_table5015
+ GCC_except_table5024
+ GCC_except_table5025
+ GCC_except_table5027
+ GCC_except_table5029
+ GCC_except_table5030
+ GCC_except_table5032
+ GCC_except_table5068
+ GCC_except_table5134
+ GCC_except_table5139
+ GCC_except_table5180
+ GCC_except_table5246
+ _AFDeviceIsLinwoodCapableWithAsrOnServer
+ _AFMeDeviceLinwoodEnablementDidChangeNotification
+ _OBJC_CLASS_$_CSIntelligenceAsrOnServerEnabledMonitor
+ _OBJC_IVAR_$_CSIntelligenceAsrOnServerEnabledMonitor._isAsrOnServerEnabled
+ _OBJC_IVAR_$_CSIntelligenceAsrOnServerEnabledMonitor._notifyToken
+ _OBJC_METACLASS_$_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_$_CLASS_METHODS_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_$_INSTANCE_METHODS_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_$_INSTANCE_VARIABLES_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_CLASS_RO_$_CSIntelligenceAsrOnServerEnabledMonitor
+ __OBJC_METACLASS_RO_$_CSIntelligenceAsrOnServerEnabledMonitor
+ ___57+[CSIntelligenceAsrOnServerEnabledMonitor sharedInstance]_block_invoke
+ ___69-[CSIntelligenceAsrOnServerEnabledMonitor _startMonitoringWithQueue:]_block_invoke
+ ___80-[CSIntelligenceAsrOnServerEnabledMonitor _didReceiveAsrOnServerEnabledChanged:]_block_invoke
+ _isAudioStreamProvidingEnabled.result
- GCC_except_table4937
- GCC_except_table4947
- GCC_except_table5003
- GCC_except_table5004
- GCC_except_table5005
- GCC_except_table5007
- GCC_except_table5008
- GCC_except_table5013
- GCC_except_table5021
- GCC_except_table5057
- GCC_except_table5123
- GCC_except_table5128
- GCC_except_table5169
- GCC_except_table5235
CStrings:
+ "%s Cannot start monitoring Intelligence ASR on server enablement because it was already started"
+ "%s Start monitoring: Intelligence ASR on server enablement"
+ "%s Stop monitoring: Intelligence ASR on server enablement"
+ "-[CSIntelligenceAsrOnServerEnabledMonitor _startMonitoringWithQueue:]"
+ "-[CSIntelligenceAsrOnServerEnabledMonitor _stopMonitoring]"
```
