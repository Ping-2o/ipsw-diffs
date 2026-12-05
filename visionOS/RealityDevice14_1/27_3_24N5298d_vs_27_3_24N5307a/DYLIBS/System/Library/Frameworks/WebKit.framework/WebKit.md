## WebKit

> `/System/Library/Frameworks/WebKit.framework/WebKit`

### Sections with Same Size but Changed Content

- `__TEXT.__cstring`
- `__TEXT.__oslogstring`

```diff

-626.1.17.0.0
-  __TEXT.__text: 0x15a05d4
+626.1.17.14.3
+  __TEXT.__text: 0x15a05ac
   __TEXT.__objc_methlist: 0x1c0e8
   __TEXT.__dlsym_cstr: 0x88a
   __TEXT.__getClass_cstr: 0xc4e
Functions:
~ __ZN6WebKit21NetworkResourceLoader31didReceiveInformationalResponseEON7WebCore16ResourceResponseE : 3528 -> 3488
CStrings:
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/WebKit/Source/WebKit/NetworkProcess/NetworkResourceLoader.cpp 1838: Invalid message dispatched %s"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/WebKit/Source/WebKit/NetworkProcess/NetworkResourceLoader.cpp 1843: Invalid message dispatched %s"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/WebKit/Source/WebKit/NetworkProcess/NetworkResourceLoader.cpp 1840: Invalid message dispatched %s"
- "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/WebKit/Source/WebKit/NetworkProcess/NetworkResourceLoader.cpp 1845: Invalid message dispatched %s"
```
