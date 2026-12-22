## ptpd

> `/usr/libexec/ptpd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__gcc_except_tab`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__data`

```diff

-2118.0.0.0.0
-  __TEXT.__text: 0x22918
+2118.2.0.0.0
+  __TEXT.__text: 0x22874
   __TEXT.__auth_stubs: 0xa10
   __TEXT.__objc_stubs: 0x41c0
   __TEXT.__objc_methlist: 0x1a80

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/liblockdown.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 303E5DBD-9B51-37E7-A8DB-E621EFD2317B
-  Functions: 616
+  UUID: 173FDE39-8241-379E-BFCD-877B8D360B2A
+  Functions: 615
   Symbols:   240
   CStrings:  1589
 
Functions:
~ sub_100017bf8 : 300 -> 236
- sub_100017d24
```
