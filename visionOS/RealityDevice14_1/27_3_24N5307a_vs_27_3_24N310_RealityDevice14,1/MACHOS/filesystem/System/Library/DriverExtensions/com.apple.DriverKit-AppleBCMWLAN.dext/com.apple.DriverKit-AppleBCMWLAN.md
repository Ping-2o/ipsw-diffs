## com.apple.DriverKit-AppleBCMWLAN

> `/System/Library/DriverExtensions/com.apple.DriverKit-AppleBCMWLAN.dext/com.apple.DriverKit-AppleBCMWLAN`

### Sections with Same Size but Changed Content

- `__TEXT.__init_offsets`
- `__TEXT.__cstring`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA.__data`

```diff

 1585.2.0.0.0
-  __TEXT.__text: 0x2a51e8
+  __TEXT.__text: 0x2a51b8
   __TEXT.__auth_stubs: 0x25c0
   __TEXT.__init_offsets: 0x1bc
   __TEXT.__cstring: 0x87138
   __TEXT.__const: 0x2ec58
   __TEXT.__oslogstring: 0x231a
-  __TEXT.__unwind_info: 0x61d0
+  __TEXT.__unwind_info: 0x61c8
   __TEXT.__eh_frame: 0x38
   __DATA_CONST.__const: 0x227f0
   __DATA_CONST.__osclassinfo: 0x388
Functions:
~ __ZN27AppleBCMWLANChipManagerPCIe21isSafeToCaptureSoCRAMEv : 60 -> 4
~ __Z41AppleBCMWLAN_isVerboseDebugLoggingAllowedv : 80 -> 84
~ __Z35AppleBCMWLAN_isSoCRAMCaptureAllowedv -> __Z36AppleBCMWLAN_isDevFusedOrCSRInternalv : 80 -> 96
~ __Z36AppleBCMWLAN_isDevFusedOrCSRInternalv -> __Z35AppleBCMWLAN_isSoCRAMCaptureAllowedv : 96 -> 84
CStrings:
+ "Nov  9 2026 17:53:28"
- "Nov 17 2026 18:05:15"
```
