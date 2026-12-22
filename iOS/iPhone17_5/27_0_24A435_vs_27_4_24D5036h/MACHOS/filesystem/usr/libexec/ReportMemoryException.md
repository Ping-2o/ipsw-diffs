## ReportMemoryException

> `/usr/libexec/ReportMemoryException`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`

```diff

-365.0.0.0.0
-  __TEXT.__text: 0x92c0
+369.60.2.0.0
+  __TEXT.__text: 0x9264
   __TEXT.__auth_stubs: 0x710
   __TEXT.__objc_stubs: 0x1000
   __TEXT.__objc_methlist: 0x2c

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: AAB32D11-FAFC-339B-A5EE-6EC48807E590
+  UUID: DAE8EFBA-34B7-36EF-97C8-26C692A90E44
   Functions: 64
   Symbols:   496
   CStrings:  412
Functions:
~ ___RMEIsAutoSubmitEnabled_block_invoke : 60 -> 56
~ _RMEGetDefaultLargeExemptedProcesses : 148 -> 100
~ _RMEPopulateDefaultPrefs : 1616 -> 1576
```
