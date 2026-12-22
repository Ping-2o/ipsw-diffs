## pipelined

> `/usr/libexec/pipelined`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_intobj`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__data`

```diff

   __TEXT.__objc_methlist: 0x41cc
   __TEXT.__gcc_except_tab: 0x2e758
   __TEXT.__const: 0x18c32
-  __TEXT.__cstring: 0x1d631
+  __TEXT.__cstring: 0x1d2a8
   __TEXT.__oslogstring: 0x1049d
   __TEXT.__objc_methname: 0xae45
   __TEXT.__objc_classname: 0x7ae

   - /usr/lib/libprotobuf.dylib
   - /usr/lib/libsqlite3.dylib
   - /usr/lib/libz.1.dylib
-  UUID: 159DDEC8-9A10-34ED-B0C9-71F94D58CFA1
+  UUID: 95DE359B-9943-33FD-A08C-37A590F3064B
   Functions: 12871
   Symbols:   956
   CStrings:  5636
CStrings:
+ "/^sdk/usr/local/include/boost/exception/detail/exception_ptr.hpp"
+ "/^sdk/usr/local/include/boost/geometry/algorithms/detail/has_self_intersections.hpp"
+ "/^sdk/usr/local/include/boost/geometry/algorithms/detail/overlay/add_rings.hpp"
+ "/^sdk/usr/local/include/boost/geometry/algorithms/detail/throw_on_empty_input.hpp"
+ "/^sdk/usr/local/include/boost/rational.hpp"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/local/include/boost/exception/detail/exception_ptr.hpp"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/local/include/boost/geometry/algorithms/detail/has_self_intersections.hpp"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/local/include/boost/geometry/algorithms/detail/overlay/add_rings.hpp"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/local/include/boost/geometry/algorithms/detail/throw_on_empty_input.hpp"
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.0.Internal.sdk/usr/local/include/boost/rational.hpp"
```
