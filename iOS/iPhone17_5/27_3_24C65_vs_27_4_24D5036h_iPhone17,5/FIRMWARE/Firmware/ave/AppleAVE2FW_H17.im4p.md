## AppleAVE2FW_H17.im4p

> `Firmware/ave/AppleAVE2FW_H17.im4p`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__chain_starts`
- `__DATA._rtk_patchbay`
- `__DATA._rtk_mtab`
- `__DATA.__const`

```diff

-  __TEXT.__text: 0x1153e0
+  __TEXT.__text: 0x115c00
   __TEXT.__const: 0x26b14
-  __TEXT.__cstring: 0x1812a
+  __TEXT.__cstring: 0x1817d
   __TEXT.__init_offsets: 0x0
   __TEXT.__chain_starts: 0x18
   __DATA._rtk_patchbay: 0x211
-  __DATA.__data: 0x11c8
+  __DATA.__data: 0x11d0
   __DATA._rtk_mtab: 0x2d0
   __DATA.__const: 0x3d08
   __DATA._rtk_power: 0x3b8

   __DATA.__zerofill: 0xccf60
   Functions: 1231
   Symbols:   1719
-  CStrings:  2730
+  CStrings:  2732
 
Functions:
~ __ZN11RateControl21estimateTranscodeBitsER10FrameStats : 468 -> 556
~ __ZN17CMultiPassControl32CollectMultiPassStats_MCPUs_HEVCEP13sCommonParamsjjjjPv : 3432 -> 5188
~ __ZN17CMultiPassControl31CollectMultiPassStats_MCPUs_AVCEP13sCommonParamsjjPv : 2792 -> 3028
CStrings:
+ "%s::%s:%d %p (%lld %lld) no CAVLC bits, ratio not updated"
+ "9013.60.1"
+ "CoreNum<=AVE_SVE_MAX_NUM"
- "9013.59.1"
```
