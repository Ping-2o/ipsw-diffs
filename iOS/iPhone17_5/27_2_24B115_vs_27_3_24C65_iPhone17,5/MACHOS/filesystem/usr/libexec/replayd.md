## replayd

> `/usr/libexec/replayd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__gcc_except_tab`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__got`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-765.15.2.0.0
-  __TEXT.__text: 0xbaecc
+770.4.1.0.0
+  __TEXT.__text: 0xbb1fc
   __TEXT.__auth_stubs: 0x1920
   __TEXT.__objc_stubs: 0xf340
   __TEXT.__objc_methlist: 0x74b0
   __TEXT.__const: 0x3e4
   __TEXT.__gcc_except_tab: 0xfc8
-  __TEXT.__objc_methname: 0x15f9b
-  __TEXT.__oslogstring: 0x16809
-  __TEXT.__cstring: 0x17d26
+  __TEXT.__objc_methname: 0x15feb
+  __TEXT.__oslogstring: 0x168e3
+  __TEXT.__cstring: 0x17d36
   __TEXT.__objc_classname: 0xa44
-  __TEXT.__objc_methtype: 0x4410
+  __TEXT.__objc_methtype: 0x43fc
   __TEXT.__unwind_info: 0x2378
   __DATA_CONST.__const: 0x2b00
   __DATA_CONST.__cfstring: 0x5d40

   __DATA_CONST.__auth_got: 0xca0
   __DATA_CONST.__got: 0xc88
   __DATA_CONST.__auth_ptr: 0x8
-  __DATA.__objc_const: 0x113b8
+  __DATA.__objc_const: 0x11418
   __DATA.__objc_selrefs: 0x4728
-  __DATA.__objc_ivar: 0xd88
+  __DATA.__objc_ivar: 0xd94
   __DATA.__objc_data: 0x18b0
   __DATA.__data: 0xe54
   __DATA.__bss: 0x268

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 3683
+  Functions: 3684
   Symbols:   802
-  CStrings:  7391
+  CStrings:  7395
 
Symbols:
+ _MGGetLogicalDeviceDisplayCount
- _FigCFDictionaryGetNumberValue
CStrings:
+ " [DEBUG] %{public}s:%d dropping frame width:%zu heigth:%zu, expected width:%zu heigth:%zu"
+ " [ERROR] %{public}s:%d Rejecting AppsAndWindowsPinnedToDisplay filter with individual window ID"
+ " [INFO] %{public}s:%d %p added video input with resolution %zux%zu transform=[%.0f %.0f %.0f %.0f] and started writing"
+ "-[RPRecordingManager processSaveToPhotos:mixAudioTracks:ignoreDoNotDisturb:isClip:handler:]"
+ "-[RPRecordingManager processSaveToPhotos:mixAudioTracks:ignoreDoNotDisturb:isClip:handler:]_block_invoke"
+ "_dropsFramesWithUnexpectedSize"
+ "_expectedFrameHeight"
+ "_expectedFrameWidth"
+ "processSaveToPhotos:mixAudioTracks:ignoreDoNotDisturb:isClip:handler:"
- " [INFO] %{public}s:%d %p added video input with resolution %zux%zu and started writing"
- "-[RPRecordingManager processSaveToPhotos:mixAudioTracks:ignoreDoNotDisturb:isClip:]"
- "-[RPRecordingManager processSaveToPhotos:mixAudioTracks:ignoreDoNotDisturb:isClip:]_block_invoke"
- "processSaveToPhotos:mixAudioTracks:ignoreDoNotDisturb:isClip:"
- "v36@0:8@16B24B28B32"
```
