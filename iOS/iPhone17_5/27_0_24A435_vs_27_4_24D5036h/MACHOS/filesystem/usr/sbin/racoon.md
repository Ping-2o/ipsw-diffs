## racoon

> `/usr/sbin/racoon`

### Sections with Same Size but Changed Content

- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`

```diff

-1130.0.0.0.0
-  __TEXT.__text: 0x62f40
+1132.0.0.0.0
+  __TEXT.__text: 0x62f3c
   __TEXT.__auth_stubs: 0x1060
   __TEXT.__const: 0x70ea
   __TEXT.__oslogstring: 0xc479

   - /usr/lib/libiconv.2.dylib
   - /usr/lib/libipsec.A.dylib
   - /usr/lib/libresolv.9.dylib
-  UUID: E28064AF-607E-3325-BC91-697F76D9C74A
+  UUID: 91B731AA-8811-3920-A359-48885C625192
   Functions: 2161
   Symbols:   302
   CStrings:  2206
Functions:
~ sub_1000476ec : 448 -> 444
```
