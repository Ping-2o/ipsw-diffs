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

 369.60.2.0.0
-  __TEXT.__text: 0x942c
+  __TEXT.__text: 0x94a4
   __TEXT.__auth_stubs: 0x720
   __TEXT.__objc_stubs: 0xf60
   __TEXT.__objc_methlist: 0x2c
Functions:
~ _RMEGetDefaultLargeExemptedProcesses : 124 -> 172
~ _RMEPopulateDefaultPrefs : 1648 -> 1716
~ ___RMEIsAutoSubmitEnabled_block_invoke : 56 -> 60
```
