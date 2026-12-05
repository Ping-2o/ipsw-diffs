## BTLEServer

> `/usr/sbin/BTLEServer`

### Sections with Same Size but Changed Content

- `__TEXT.__gcc_except_tab`
- `__DATA_CONST.__got`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-356.1.0.0.0
-  __TEXT.__text: 0x42b8c
+356.1.3.2.0
+  __TEXT.__text: 0x431f0
   __TEXT.__stubs: 0xa8c
-  __TEXT.__objc_stubs: 0x6d80
-  __TEXT.__objc_methlist: 0x42dc
-  __TEXT.__const: 0x330
-  __TEXT.__objc_methname: 0xa4e3
+  __TEXT.__objc_stubs: 0x6e60
+  __TEXT.__objc_methlist: 0x431c
+  __TEXT.__const: 0x358
+  __TEXT.__objc_methname: 0xa5a8
   __TEXT.__cstring: 0x1eac
-  __TEXT.__objc_classname: 0x52c
+  __TEXT.__objc_classname: 0x52d
   __TEXT.__objc_methtype: 0x1a3b
-  __TEXT.__oslogstring: 0x6879
+  __TEXT.__oslogstring: 0x68b2
   __TEXT.__gcc_except_tab: 0xbd0
   __TEXT.__ustring: 0xbe
-  __TEXT.__unwind_info: 0x11b0
+  __TEXT.__unwind_info: 0x11c0
   __DATA_CONST.__got: 0xc00
   __DATA_CONST.__const: 0xdc0
   __DATA_CONST.__cfstring: 0x25e0

   __DATA_CONST.__objc_arrayobj: 0x60
   __DATA_CONST.__objc_dictobj: 0xc8
   __DATA_CONST.__objc_doubleobj: 0x10
-  __DATA.__objc_const: 0x9980
-  __DATA.__objc_selrefs: 0x24e0
-  __DATA.__objc_ivar: 0x47c
+  __DATA.__objc_const: 0x9a10
+  __DATA.__objc_selrefs: 0x2510
+  __DATA.__objc_ivar: 0x488
   __DATA.__objc_data: 0xe60
   __DATA.__data: 0x668
   __DATA.__bss: 0xf0

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 1664
+  Functions: 1674
   Symbols:   395
-  CStrings:  2913
+  CStrings:  2926
 
CStrings:
+ "Received UARP 0x02 report, but the UARP interface is nil"
+ "T@\"NSMutableData\",R,N,V_uarpData"
+ "T@\"NSObject<OS_dispatch_group>\",R,N,V_groupUARP"
+ "T@,&,N,V_uarp"
+ "_groupUARP"
+ "_uarp"
+ "_uarpData"
+ "getUARPHIDReportDescriptor"
+ "groupUARP"
+ "handleUARPData"
+ "setUarp:"
+ "uarp"
+ "uarpData"
```
