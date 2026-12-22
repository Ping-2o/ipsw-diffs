## AppleMIDIUSBDriver

> `/System/Library/Audio/MIDI Drivers/AppleMIDIUSBDriver.plugin/AppleMIDIUSBDriver`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-333.0.0.0.0
-  __TEXT.__text: 0x1ef08
+333.205.0.0.0
+  __TEXT.__text: 0x1f5b8
   __TEXT.__realtime: 0x4c4
-  __TEXT.__auth_stubs: 0x770
-  __TEXT.__gcc_except_tab: 0xdbc
-  __TEXT.__cstring: 0x8e6
-  __TEXT.__const: 0x293
-  __TEXT.__oslogstring: 0x43cb
-  __TEXT.__unwind_info: 0xb10
-  __DATA_CONST.__const: 0xc50
+  __TEXT.__auth_stubs: 0x790
+  __TEXT.__gcc_except_tab: 0xe24
+  __TEXT.__cstring: 0x963
+  __TEXT.__const: 0x29b
+  __TEXT.__oslogstring: 0x4582
+  __TEXT.__unwind_info: 0xb48
+  __DATA_CONST.__const: 0xc68
   __DATA_CONST.__cfstring: 0x3e0
-  __DATA_CONST.__auth_got: 0x3c0
-  __DATA_CONST.__got: 0xd0
+  __DATA_CONST.__auth_got: 0x3d0
+  __DATA_CONST.__got: 0xd8
   __DATA.__data: 0xb0
   __DATA.__bss: 0xd0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/caulk.framework/caulk
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
-  UUID: 691D4DB5-FA05-3A32-A3D3-F5EDB2FBEF66
-  Functions: 572
-  Symbols:   153
-  CStrings:  390
+  UUID: 686FA51C-492D-33C3-920D-CD041F06B6F8
+  Functions: 577
+  Symbols:   156
+  CStrings:  397
 
Symbols:
+ _CFStringGetTypeID
+ __ZNSt13runtime_errorC1EPKc
+ __ZNSt13runtime_errorD1Ev
CStrings:
+ "%25s:%-5d USBDevice::InitLangIDs - no valid language ID reported; using default 0x%04x"
+ "%25s:%-5d USBDevice::LoadDescriptor - Refusing string descriptor bLength %d into a %zu byte buffer"
+ "%25s:%-5d [!]  FATAL: Could not retrieve Group Terminal Descriptors for USB MIDI interface %d alternate setting %d (error 0x%x)"
+ "%25s:%-5d [!]  FATAL: Expected %u byte(s) of group terminal block descriptors but got %u (error 0x%x)"
+ "%25s:%-5d [!]  FATAL: Rejecting Group Terminal Block descriptor header for USB MIDI interface %d alternate setting %d: %s (headerLength %u, buffer capacity %u): %s"
+ "%25s:%-5d [+] USBDevice::LoadGroupTerminalDescriptors(interface: %d, altSettingNumber: %d, buf:%p, bufCapacity:%zu, len:%d)"
+ "%25s:%-5d [-] USBDevice::LoadGroupTerminalDescriptors() - Refusing to request %u byte(s) into a %zu byte buffer"
+ "Could not construct"
+ "incomplete descriptor header"
+ "wTotalLength is not a whole number of descriptors"
+ "wTotalLength out of range"
- "%25s:%-5d      Unexpected group terminal descriptor length: %u"
- "%25s:%-5d      Unexpected total descriptor length: %u"
- "%25s:%-5d [!]  FATAL: Could not retrieve Group Terminal Descriptors for USB MIDI interface %d alternate setting %d. Expected header length %u but got %u"
- "%25s:%-5d [+] USBDevice::LoadGroupTerminalDescriptors(interface: %d, altSettingNumber: %d, buf:%p, len:%d)"
```
