## AppleAVE2FW_H17.im4p

> `Firmware/ave/AppleAVE2FW_H17.im4p`

### Sections with Same Size but Changed Content

- `__TEXT.__chain_starts`
- `__DATA._rtk_patchbay`
- `__DATA._rtk_mtab`
- `__DATA._rtk_power`

```diff

-  __TEXT.__text: 0x1140b4
-  __TEXT.__const: 0x266f4
-  __TEXT.__cstring: 0x17e6f
+  __TEXT.__text: 0x115c00
+  __TEXT.__const: 0x26b14
+  __TEXT.__cstring: 0x1817d
   __TEXT.__init_offsets: 0x0
   __TEXT.__chain_starts: 0x18
   __DATA._rtk_patchbay: 0x211
-  __DATA.__data: 0x11b0
+  __DATA.__data: 0x11d0
   __DATA._rtk_mtab: 0x2d0
-  __DATA.__const: 0x3cf0
+  __DATA.__const: 0x3d08
   __DATA._rtk_power: 0x3b8
   __DATA.__gxf_data: 0x10
   __DATA._rtk_tunables: 0x6a0

   __DATA._rtk_threads: 0x0
   __DATA.__constructor: 0x0
   __DATA.__zerofill: 0xccf60
-  UUID: AD3F28DB-5FD1-3F0F-AB56-F04F2BD21110
-  Functions: 1223
-  Symbols:   1712
-  CStrings:  2714
+  UUID: 9C9036E9-4370-3401-94D6-C516DD61A10E
+  Functions: 1231
+  Symbols:   1719
+  CStrings:  2732
 
Symbols:
+ __Z19AVE_AV1_Quant_AcQtxiiiPi
+ __Z33AVE_AV1_Quant_Find_Qindex_For_AcQii
+ __ZN11RateControl13updateFixedQPEi
+ __ZN12CRateControl13UpdateFixedQPEi
+ __ZN21ConstantQpRateControl11initRQModelEPv
+ __ZN21ConstantQpRateControl12InitQPLadderEv
+ __ZN21ConstantQpRateControl13updateFixedQPEi
CStrings:
+ "%s:%d %s | iBitDepth must be 8 or 10"
+ "%s:%d %s | too many parameter sets %d %d %d %p %d"
+ "%s:%s Enter %d"
+ "%s:%s Exit %d"
+ "%s::%s ConfigureMCPUs failed (%d)"
+ "%s::%s GetSliceHeaderForFW rejected slice header (%d)"
+ "%s::%s slice header count (%d) out of range [0, %d]"
+ "%s::%s:%d %p (%lld %lld) no CAVLC bits, ratio not updated"
+ "%s::%s:%d %s | setPipe failed (%d)"
+ "%s::%s:%d DTS %lld TimeScale %d m_fps %d.%02d"
+ "%s::%s:%d FixQp P/B QP configured without I QP, ladder base is the default %d (flag 0x%x)"
+ "%s::%s:%d FixQp ladder: encType %d base %d qpSet 0x%x -> %d %d %d %d %d (final step ratio x1000 %d %d %d %d %d)"
+ "%s::%s:%d FixQp: (%lld %lld) type %d tid %d ladder %d qp %d\n"
+ "0 <= iNum && iNum < (1 + ((2) < ((63 + 1)) ? (2) : ((63 + 1))) * (1 + 9 ))"
+ "9013.60.1"
+ "AVE_AV1_Quant_AcQtx"
+ "Caller is /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/AppleAVE2FW/External/Algorithm/RateControl.cpp:1139"
+ "Caller is /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/AppleAVE2FW/External/Algorithm/RateControl.cpp:1144"
+ "Caller is /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/AppleAVE2FW/External/Algorithm/RateControl.cpp:1192"
+ "Caller is /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/AppleAVE2FW/External/Algorithm/RateControl.cpp:1204"
+ "CoreNum<=AVE_SVE_MAX_NUM"
+ "InitQPLadder"
+ "UpdateFixedQP"
+ "iBitDepth == 8 || iBitDepth == 10"
+ "updateFixedQP"
- "%s::%s getPPSHeaderForFW count (%d) > length (%d)"
- "%s::%s:%d FixQp: %d\n"
- "9013.45.2"
- "Caller is /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/AppleAVE2FW/External/Algorithm/RateControl.cpp:1019"
- "Caller is /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/AppleAVE2FW/External/Algorithm/RateControl.cpp:1024"
- "Caller is /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/AppleAVE2FW/External/Algorithm/RateControl.cpp:1072"
- "Caller is /Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/AppleAVE2FW/External/Algorithm/RateControl.cpp:1084"
```
