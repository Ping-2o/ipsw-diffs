## AppleIDAMDriver

> `/System/Library/Audio/MIDI Drivers/AppleIDAMDriver.plugin/AppleIDAMDriver`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__cfstring`
- `__DATA.__data`

```diff

-333.0.0.0.0
-  __TEXT.__text: 0x1c34c
+333.205.0.0.0
+  __TEXT.__text: 0x1ca04
   __TEXT.__realtime: 0x4c4
-  __TEXT.__auth_stubs: 0x780
-  __TEXT.__const: 0x290
-  __TEXT.__gcc_except_tab: 0xc60
-  __TEXT.__oslogstring: 0x39c8
-  __TEXT.__cstring: 0x827
-  __TEXT.__unwind_info: 0xaa0
-  __DATA_CONST.__const: 0xb60
+  __TEXT.__auth_stubs: 0x7b0
+  __TEXT.__const: 0x2a0
+  __TEXT.__gcc_except_tab: 0xcc8
+  __TEXT.__oslogstring: 0x3b7f
+  __TEXT.__cstring: 0x8a4
+  __TEXT.__unwind_info: 0xac8
+  __DATA_CONST.__const: 0xb78
   __DATA_CONST.__cfstring: 0x320
-  __DATA_CONST.__auth_got: 0x3c8
-  __DATA_CONST.__got: 0xc8
+  __DATA_CONST.__auth_got: 0x3e0
+  __DATA_CONST.__got: 0xd0
   __DATA.__data: 0x98
   __DATA.__bss: 0xa0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /System/Library/PrivateFrameworks/caulk.framework/caulk
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
-  UUID: 3FE8A2CA-B308-3786-9C21-F7CD0D26F291
-  Functions: 538
-  Symbols:   153
-  CStrings:  359
+  UUID: 9EA4652A-7C8F-3B5D-9E21-AC06DADD4360
+  Functions: 543
+  Symbols:   157
+  CStrings:  366
 
Symbols:
+ _CFGetTypeID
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
