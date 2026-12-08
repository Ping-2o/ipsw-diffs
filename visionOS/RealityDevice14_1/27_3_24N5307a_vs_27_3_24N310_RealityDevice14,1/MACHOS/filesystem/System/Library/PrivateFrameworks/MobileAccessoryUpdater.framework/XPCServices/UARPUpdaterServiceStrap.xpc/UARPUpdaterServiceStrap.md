## UARPUpdaterServiceStrap

> `/System/Library/PrivateFrameworks/MobileAccessoryUpdater.framework/XPCServices/UARPUpdaterServiceStrap.xpc/UARPUpdaterServiceStrap`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

 1587.67.2.0.0
-  __TEXT.__text: 0x8dd20
-  __TEXT.__auth_stubs: 0xbc0
+  __TEXT.__text: 0x8df5c
+  __TEXT.__auth_stubs: 0xbd0
   __TEXT.__objc_stubs: 0x41c0
   __TEXT.__objc_methlist: 0x2c44
-  __TEXT.__cstring: 0x8a26
+  __TEXT.__cstring: 0x8c27
   __TEXT.__objc_methname: 0x5644
   __TEXT.__objc_classname: 0x7be
   __TEXT.__objc_methtype: 0x3c2f
-  __TEXT.__const: 0x771b0
+  __TEXT.__const: 0x771c0
   __TEXT.__oslogstring: 0x20f2
   __TEXT.__gcc_except_tab: 0x110
   __TEXT.__unwind_info: 0x11d8
   __TEXT.__eh_frame: 0x2d0
   __DATA_CONST.__const: 0x1f10
-  __DATA_CONST.__cfstring: 0x4f80
+  __DATA_CONST.__cfstring: 0x5080
   __DATA_CONST.__objc_classlist: 0x280
   __DATA_CONST.__objc_catlist: 0x28
   __DATA_CONST.__objc_protolist: 0x40

   __DATA_CONST.__objc_arraydata: 0x50
   __DATA_CONST.__objc_arrayobj: 0x18
   __DATA_CONST.__objc_dictobj: 0x28
-  __DATA_CONST.__auth_got: 0x5f8
+  __DATA_CONST.__auth_got: 0x600
   __DATA_CONST.__got: 0x230
   __DATA_CONST.__auth_ptr: 0x38
   __DATA.__objc_const: 0x71c8

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libpcap.A.dylib
   Functions: 1897
-  Symbols:   979
-  CStrings:  2711
+  Symbols:   980
+  CStrings:  2719
 
Symbols:
+ _objc_retain_x26
Functions:
~ sub_1000801a8 : 11652 -> 12224
CStrings:
+ "Attempting to un-bork firmware... status = 0x%X"
+ "Command set required to update this HW is not available.  Update process is forced to abort."
+ "Failed to write \"MAGIC\" data or send memory modify command. status=0x%02x"
+ "Firmware appears to be within the range known to have a broken update path.  Attempting to fix"
+ "Memory modify failed and out of retries.  Aborting as retries were exhausted"
+ "Retrying memory modify command as it looks like it didn't execute..."
+ "Should think SFWu now usable"
+ "useBorkedSFWWorkarounds: %s"
```
