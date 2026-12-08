## AuthBrokerAgent

> `/System/Library/Frameworks/CFNetwork.framework/AuthBrokerAgent`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

 3896.300.71.5.4
-  __TEXT.__text: 0x3664
-  __TEXT.__auth_stubs: 0x6a0
+  __TEXT.__text: 0x35d0
+  __TEXT.__auth_stubs: 0x690
   __TEXT.__objc_stubs: 0x1e0
   __TEXT.__objc_methlist: 0x1b4
   __TEXT.__const: 0x80
-  __TEXT.__gcc_except_tab: 0x214
-  __TEXT.__oslogstring: 0x625
+  __TEXT.__gcc_except_tab: 0x208
+  __TEXT.__oslogstring: 0x67a
   __TEXT.__cstring: 0x221
   __TEXT.__objc_methname: 0x32f
   __TEXT.__objc_classname: 0x63

   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x10
   __DATA_CONST.__objc_intobj: 0x18
-  __DATA_CONST.__auth_got: 0x360
+  __DATA_CONST.__auth_got: 0x358
   __DATA_CONST.__got: 0xa8
   __DATA.__objc_const: 0x328
   __DATA.__objc_selrefs: 0x140

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
   Functions: 98
-  Symbols:   139
-  CStrings:  139
+  Symbols:   138
+  CStrings:  140
 
Symbols:
+ _objc_retain_x28
- _CFNetworkProxyCredentialGetCredential
- _CFURLCredentialStorageRemoveCredentialForProtectionSpace
CStrings:
+ "Ignoring inbound viable credential %{public}@"
+ "Not prompting for a request that carries a viable credential %{public}@"
- "Vetting credential %@ %{public}@"
```
