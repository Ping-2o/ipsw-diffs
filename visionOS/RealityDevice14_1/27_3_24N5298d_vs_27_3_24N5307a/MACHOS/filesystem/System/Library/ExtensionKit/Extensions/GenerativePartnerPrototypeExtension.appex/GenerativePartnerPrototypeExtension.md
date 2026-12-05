## GenerativePartnerPrototypeExtension

> `/System/Library/ExtensionKit/Extensions/GenerativePartnerPrototypeExtension.appex/GenerativePartnerPrototypeExtension`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_typeref`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__swift5_entry`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-297.15.13.0.0
+297.15.13.1.0
   __TEXT.__text: 0x1fb88
   __TEXT.__auth_stubs: 0x1d00
   __TEXT.__objc_stubs: 0x220

   __TEXT.__swift5_entry: 0x8
   __TEXT.__unwind_info: 0x788
   __TEXT.__eh_frame: 0xf98
-  __DATA_CONST.__const: 0xd78
+  __DATA_CONST.__const: 0xd80
   __DATA_CONST.__objc_classlist: 0x18
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__auth_got: 0xe88

   - /System/Library/PrivateFrameworks/iWorkImport.framework/iWorkImport
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
+  - /usr/lib/swift/libswiftAVFoundation.dylib
   - /usr/lib/swift/libswiftAccelerate.dylib
   - /usr/lib/swift/libswiftCore.dylib
   - /usr/lib/swift/libswiftCoreAudio.dylib

   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
   Functions: 834
-  Symbols:   159
+  Symbols:   160
   CStrings:  143
 
Symbols:
+ __swift_FORCE_LOAD_$_swiftAVFoundation
```
