## LocalAuthenticationPrivateUI

> `/System/Library/PrivateFrameworks/LocalAuthenticationPrivateUI.framework/LocalAuthenticationPrivateUI`

```diff

-2319.0.63.0.0
-  __TEXT.__text: 0x3182c
-  __TEXT.__objc_methlist: 0x19bc
-  __TEXT.__const: 0x918
-  __TEXT.__gcc_except_tab: 0x3804
-  __TEXT.__cstring: 0xe18
-  __TEXT.__oslogstring: 0x51d
-  __TEXT.__unwind_info: 0x14b8
+2319.80.15.0.0
+  __TEXT.__text: 0x31a70
+  __TEXT.__objc_methlist: 0x19ec
+  __TEXT.__const: 0x938
+  __TEXT.__gcc_except_tab: 0x387c
+  __TEXT.__cstring: 0xdef
+  __TEXT.__oslogstring: 0x5a5
+  __TEXT.__unwind_info: 0x14e0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
   __DATA_CONST.__const: 0x558
-  __DATA_CONST.__objc_classlist: 0xc8
+  __DATA_CONST.__objc_classlist: 0xd0
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0x40
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x16d0
+  __DATA_CONST.__objc_selrefs: 0x1708
   __DATA_CONST.__objc_superrefs: 0xb0
   __DATA_CONST.__objc_arraydata: 0x188
-  __DATA_CONST.__got: 0x3e0
-  __AUTH_CONST.__const: 0x718
-  __AUTH_CONST.__cfstring: 0x8a0
-  __AUTH_CONST.__objc_const: 0x3c10
+  __DATA_CONST.__got: 0x3f0
+  __AUTH_CONST.__const: 0x6f8
+  __AUTH_CONST.__cfstring: 0x880
+  __AUTH_CONST.__objc_const: 0x3cb8
   __AUTH_CONST.__weak_auth_got: 0x18
   __AUTH_CONST.__objc_intobj: 0x2d0
   __AUTH_CONST.__objc_doubleobj: 0x190
   __AUTH_CONST.__objc_arrayobj: 0x150
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x4b0
+  __AUTH.__objc_data: 0x500
   __DATA.__objc_ivar: 0x374
   __DATA.__data: 0x300
-  __DATA.__bss: 0x100
+  __DATA.__bss: 0xd8
   __DATA_DIRTY.__objc_data: 0x320
   __DATA_DIRTY.__bss: 0x28
   - /System/Library/Frameworks/AudioToolbox.framework/AudioToolbox

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: FA26B6B3-E58E-3250-863A-5A6BA5D75AFD
-  Functions: 1000
-  Symbols:   1954
-  CStrings:  169
+  UUID: 78C1F5C3-8EB0-36A6-B88C-ACAA6C450CE9
+  Functions: 1001
+  Symbols:   1960
+  CStrings:  170
 
Symbols:
+ +[LAUIPhysicalButtonGeometry sharedInstance]
+ -[LAUIPhysicalButtonGeometry normalizedRectForWindowScene:]
+ GCC_except_table13
+ _LACDisplayIndexFromLACSurfaceType
+ _LAUIPhysicalButtonNormalizedFrameForWindowScene
+ _OBJC_CLASS_$_LACMobileGestalt
+ _OBJC_CLASS_$_LACUIWindowSceneSurfaceMonitor
+ _OBJC_CLASS_$_LAUIPhysicalButtonGeometry
+ _OBJC_METACLASS_$_LAUIPhysicalButtonGeometry
+ __OBJC_$_CLASS_METHODS_LAUIPhysicalButtonGeometry
+ __OBJC_$_CLASS_PROP_LIST_LAUIPhysicalButtonGeometry
+ __OBJC_$_INSTANCE_METHODS_LAUIPhysicalButtonGeometry
+ __OBJC_CLASS_RO_$_LAUIPhysicalButtonGeometry
+ __OBJC_METACLASS_RO_$_LAUIPhysicalButtonGeometry
+ __ZZ44+[LAUIPhysicalButtonGeometry sharedInstance]E14sharedInstance
+ __ZZ44+[LAUIPhysicalButtonGeometry sharedInstance]E9onceToken
+ ___44+[LAUIPhysicalButtonGeometry sharedInstance]_block_invoke
+ ___46-[LAUIPhysicalButtonView _purgeExportedHandle]_block_invoke
- _CFDataGetBytePtr
- _CFDataGetTypeID
- _CFGetTypeID
- _MGCopyAnswer
- _MGGetLogicalDeviceDisplayCount
- __Z37LAUIPhysicalButtonHasMultipleDisplaysv
- __ZZ33LAUIPhysicalButtonNormalizedFrameE5frame
- __ZZ33LAUIPhysicalButtonNormalizedFrameE9onceToken
- __ZZ37LAUIPhysicalButtonHasMultipleDisplaysvE19hasMultipleDisplays
- __ZZ37LAUIPhysicalButtonHasMultipleDisplaysvE9onceToken
- ___LAUIPhysicalButtonNormalizedFrame_block_invoke
- ____Z37LAUIPhysicalButtonHasMultipleDisplaysv_block_invoke
CStrings:
+ "MG: no button rect for display %ld; falling back to the primary surface"
+ "MG: querying the button rect for display %ld (surface type %ld)"
- "UserIntentPhysicalButtonNormalizedCGRect"
```
