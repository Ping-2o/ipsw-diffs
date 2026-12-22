## SystemAppMigrator

> `/System/Library/DataClassMigrators/SystemAppMigrator.migrator/SystemAppMigrator`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__data`

```diff

-1674.2.1.0.0
+1680.80.3.0.0
   __TEXT.__text: 0x8454
   __TEXT.__auth_stubs: 0x5a0
   __TEXT.__objc_stubs: 0x1780
   __TEXT.__objc_methlist: 0x644
-  __TEXT.__const: 0x78
+  __TEXT.__const: 0x80
   __TEXT.__cstring: 0x3029
   __TEXT.__gcc_except_tab: 0x1e4
   __TEXT.__objc_methname: 0x1f99

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libmis.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 50133A82-9680-3B05-ACB5-B718EC80CA83
+  UUID: A0043C1C-F948-3E73-83A5-51172823F0A5
   Functions: 131
   Symbols:   181
   CStrings:  564
```
