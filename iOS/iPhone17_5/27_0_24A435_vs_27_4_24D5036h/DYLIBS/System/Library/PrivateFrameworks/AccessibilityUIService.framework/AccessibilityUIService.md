## AccessibilityUIService

> `/System/Library/PrivateFrameworks/AccessibilityUIService.framework/AccessibilityUIService`

```diff

-3240.9.0.0.0
-  __TEXT.__text: 0x1fc60
-  __TEXT.__objc_methlist: 0x1c64
-  __TEXT.__const: 0x868
+3245.8.25.0.0
+  __TEXT.__text: 0x208c8
+  __TEXT.__objc_methlist: 0x1cb4
+  __TEXT.__const: 0x880
   __TEXT.__constg_swiftt: 0x184
   __TEXT.__swift5_typeref: 0x1d7
   __TEXT.__swift5_fieldmd: 0x120
-  __TEXT.__cstring: 0x1561
+  __TEXT.__cstring: 0x158f
   __TEXT.__swift5_types: 0x24
   __TEXT.__swift5_capture: 0x44
-  __TEXT.__oslogstring: 0x1784
+  __TEXT.__oslogstring: 0x1d15
   __TEXT.__swift5_reflstr: 0xb5
   __TEXT.__swift5_assocty: 0x18
   __TEXT.__swift5_proto: 0x48
   __TEXT.__swift_as_entry: 0x10
   __TEXT.__swift_as_ret: 0x10
   __TEXT.__swift_as_cont: 0x20
-  __TEXT.__gcc_except_tab: 0x4b0
-  __TEXT.__unwind_info: 0x8c8
+  __TEXT.__gcc_except_tab: 0x514
+  __TEXT.__unwind_info: 0x8f0
   __TEXT.__eh_frame: 0x408
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x920
+  __DATA_CONST.__const: 0x950
   __DATA_CONST.__objc_classlist: 0xd0
   __DATA_CONST.__objc_protolist: 0x68
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x18d8
+  __DATA_CONST.__objc_selrefs: 0x1918
   __DATA_CONST.__objc_protorefs: 0x20
   __DATA_CONST.__objc_superrefs: 0x78
   __DATA_CONST.__objc_arraydata: 0x10
-  __DATA_CONST.__got: 0x510
+  __DATA_CONST.__got: 0x528
   __AUTH_CONST.__const: 0x4b0
-  __AUTH_CONST.__cfstring: 0xaa0
-  __AUTH_CONST.__objc_const: 0x2880
+  __AUTH_CONST.__cfstring: 0xac0
+  __AUTH_CONST.__objc_const: 0x28e0
   __AUTH_CONST.__objc_intobj: 0x18
   __AUTH_CONST.__objc_dictobj: 0x28
-  __AUTH_CONST.__auth_got: 0x890
+  __AUTH_CONST.__auth_got: 0x8a0
   __AUTH.__objc_data: 0x260
   __AUTH.__data: 0x28
-  __DATA.__objc_ivar: 0x19c
+  __DATA.__objc_ivar: 0x1a4
   __DATA.__data: 0x690
   __DATA.__common: 0x18
   __DATA.__bss: 0x910

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 53958E62-9BE3-31D4-9185-28DBBD88436F
-  Functions: 749
-  Symbols:   1488
-  CStrings:  222
+  UUID: 9B8991EE-5369-3BCE-A186-70DFE774FE4D
+  Functions: 758
+  Symbols:   1506
+  CStrings:  235
 
Symbols:
+ -[AXUIDisplayManager _beginPendingSceneRequestForSceneClientIdentifier:]
+ -[AXUIDisplayManager _clearPendingSceneRequestForSceneClientIdentifier:]
+ -[AXUIDisplayManager pendingSceneRequestIdentifiers]
+ -[AXUIDisplayManager pendingSceneRequestTimers]
+ -[AXUIDisplayManager setPendingSceneRequestIdentifiers:]
+ -[AXUIDisplayManager setPendingSceneRequestTimers:]
+ -[AXUIRootViewController keyboardOrientation]
+ GCC_except_table106
+ GCC_except_table108
+ GCC_except_table133
+ GCC_except_table333
+ GCC_except_table334
+ GCC_except_table343
+ GCC_except_table344
+ GCC_except_table362
+ GCC_except_table363
+ GCC_except_table370
+ GCC_except_table383
+ GCC_except_table399
+ GCC_except_table413
+ GCC_except_table434
+ GCC_except_table436
+ GCC_except_table453
+ GCC_except_table84
+ GCC_except_table89
+ _OBJC_CLASS_$_UIKeyboardSceneDelegate
+ _OBJC_EHTYPE_$_NSException
+ _OBJC_IVAR_$_AXUIDisplayManager._pendingSceneRequestIdentifiers
+ _OBJC_IVAR_$_AXUIDisplayManager._pendingSceneRequestTimers
+ _UIFontTextStyleHeadline
+ ___72-[AXUIDisplayManager _beginPendingSceneRequestForSceneClientIdentifier:]_block_invoke
+ ___block_descriptor_72_e8_32s40s48bs56bs_e5_v8?0ls48l8s32l8s40l8s56l8
+ _objc_begin_catch
+ _objc_end_catch
- GCC_except_table105
- GCC_except_table107
- GCC_except_table132
- GCC_except_table328
- GCC_except_table329
- GCC_except_table338
- GCC_except_table339
- GCC_except_table357
- GCC_except_table358
- GCC_except_table365
- GCC_except_table373
- GCC_except_table394
- GCC_except_table426
- GCC_except_table428
- GCC_except_table445
- GCC_except_table88
CStrings:
+ "AXOverlayMonitor[Window]: attached %{public}@ scene=%{public}@ level=%f siblings=%lu"
+ "AXUIDisplayManager was deallocated before queued addContentViewController for %@ sceneClientIdentifier:%@ could run; completion will never fire."
+ "AXUIServer contained an uncaught exception from service %{public}@ handling message %lu from pid %d: %{public}@"
+ "Active window scene for '%{public}@' changed from %{public}@ to %{public}@; migrating tracked content VCs"
+ "Adding contentVC=%p %@ service=%@ sceneClientIdentifier:%{public}@ windowScene=%{public}@, savedWindowScene=%{public}@"
+ "DisplayManager: Adding scene pending sceneClientIdentifier: %@"
+ "DisplayManager: No existing scene for identifier %@, requesting scene creation for service %@ at level %f"
+ "DisplayManager: Notifying newly registered service %@ about existing scene %@"
+ "DisplayManager: Removing scene pending sceneClientIdentifier: %@"
+ "DisplayManager: Scene creation already requested for identifier %@, skip requesting for service %@"
+ "DisplayManager: Scene creation request for identifier %@ never produced a scene, clearing request"
+ "No attachable scene for contentVC=%p sceneClientIdentifier:%@; queuing."
+ "No queued block found for objectKey: %{public}@; nothing to remove."
+ "Remove block for objectKey: %{public}@ sceneClientIdentifier:%{public}@ queueDepth:%lu"
+ "Running queued addContentViewController for %@ sceneClientIdentifier:%@"
+ "Save block for objectKey: %{public}@ sceneClientIdentifier:%{public}@ queueDepth:%lu"
+ "Scene connected for Service: %@. windowScene: %{public}@ sceneClientIdentifier: %{public}@"
+ "Scene disconnected for Service: %@. windowScene: %{public}@ sceneClientIdentifier: %{public}@"
+ "Service handler raised an uncaught exception."
+ "Tried to add %@ before a scene was connected, queuing for later (sceneClientIdentifier:%@, sceneAlreadyRequested=%d)."
+ "Window scene disconnected while %lu add-block(s) still queued for sceneClientIdentifier:%{public}@"
+ "sceneClientIdentifier:%@ windowScene attachable=%d (activationState=%ld), savedWindowScene attachable=%d (activationState=%ld)"
- "Active window scene for '%{public}@' changed from %p to %p; migrating tracked content VCs"
- "Adding contentVC=%p %@ service=%@ sceneClientIdentifier:%@ windowScene=%p, savedWindowScene=%p"
- "No existing scenes for identifier %@, requesting scene creation for service %@ at level %f"
- "Notifying newly registered service %@ about existing scene %@"
- "Remove block for objectKey: %@"
- "Save block for objectKey: %@"
- "Scene connected for Service: %@. windowScene: %@"
- "Scene disconnected for Service: %@. windowScene: %@"
- "Tried to add %@ before a scene was connected, queuing for later."
```
