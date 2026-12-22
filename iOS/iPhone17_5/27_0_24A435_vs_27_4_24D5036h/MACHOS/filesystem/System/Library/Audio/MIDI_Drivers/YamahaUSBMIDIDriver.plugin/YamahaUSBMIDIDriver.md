## YamahaUSBMIDIDriver

> `/System/Library/Audio/MIDI Drivers/YamahaUSBMIDIDriver.plugin/YamahaUSBMIDIDriver`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-333.0.0.0.0
-  __TEXT.__text: 0x1e224
+333.205.0.0.0
+  __TEXT.__text: 0x1e8d4
   __TEXT.__realtime: 0x4c4
-  __TEXT.__auth_stubs: 0x760
-  __TEXT.__const: 0x290
-  __TEXT.__cstring: 0x839
-  __TEXT.__gcc_except_tab: 0xd9c
-  __TEXT.__oslogstring: 0x3c7e
-  __TEXT.__unwind_info: 0xac0
-  __DATA_CONST.__const: 0xc48
+  __TEXT.__auth_stubs: 0x780
+  __TEXT.__const: 0x2a0
+  __TEXT.__cstring: 0x8b6
+  __TEXT.__gcc_except_tab: 0xe04
+  __TEXT.__oslogstring: 0x3e35
+  __TEXT.__unwind_info: 0xaf0
+  __DATA_CONST.__const: 0xc60
   __DATA_CONST.__cfstring: 0x360
-  __DATA_CONST.__auth_got: 0x3b8
-  __DATA_CONST.__got: 0xc8
+  __DATA_CONST.__auth_got: 0x3c8
+  __DATA_CONST.__got: 0xd0
   __DATA.__data: 0x98
   __DATA.__bss: 0x99
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/caulk.framework/caulk
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
-  UUID: A8722E62-10C7-382D-B705-AA656E003CC1
-  Functions: 547
-  Symbols:   151
-  CStrings:  354
+  UUID: 29ABE331-9DB0-3F9F-8021-9C07EAD92081
+  Functions: 552
+  Symbols:   154
+  CStrings:  361
 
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
