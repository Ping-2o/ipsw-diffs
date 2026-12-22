## RunningBoard

> `/System/Library/PrivateFrameworks/RunningBoard.framework/RunningBoard`

```diff

-1080.0.0.0.0
-  __TEXT.__text: 0x7ada0
-  __TEXT.__objc_methlist: 0x63fc
-  __TEXT.__const: 0x1f0
-  __TEXT.__cstring: 0x7d51
-  __TEXT.__oslogstring: 0xbac5
-  __TEXT.__gcc_except_tab: 0xb84
-  __TEXT.__unwind_info: 0x1e70
+1084.80.2.0.0
+  __TEXT.__text: 0x7b664
+  __TEXT.__objc_methlist: 0x6414
+  __TEXT.__const: 0x1f8
+  __TEXT.__cstring: 0x7d99
+  __TEXT.__oslogstring: 0xbb20
+  __TEXT.__gcc_except_tab: 0xbac
+  __TEXT.__unwind_info: 0x1e88
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_catlist: 0x178
   __DATA_CONST.__objc_protolist: 0x1a0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2f40
+  __DATA_CONST.__objc_selrefs: 0x2f70
   __DATA_CONST.__objc_superrefs: 0x2a8
   __DATA_CONST.__objc_arraydata: 0x770
-  __DATA_CONST.__got: 0x7a0
+  __DATA_CONST.__got: 0x7a8
   __AUTH_CONST.__const: 0x640
-  __AUTH_CONST.__cfstring: 0x6c60
-  __AUTH_CONST.__objc_const: 0xdb70
+  __AUTH_CONST.__cfstring: 0x6ca0
+  __AUTH_CONST.__objc_const: 0xdbb0
   __AUTH_CONST.__objc_intobj: 0x2b8
   __AUTH_CONST.__objc_dictobj: 0x488
   __AUTH_CONST.__objc_arrayobj: 0x198
   __AUTH_CONST.__auth_got: 0xa58
   __AUTH.__objc_data: 0x190
   __AUTH.__data: 0x38
-  __DATA.__objc_ivar: 0xa60
+  __DATA.__objc_ivar: 0xa68
   __DATA.__data: 0x1388
   __DATA.__bss: 0x70
   __DATA_DIRTY.__objc_data: 0x2210

   - /usr/lib/libsp.dylib
   - /usr/lib/libsqlite3.dylib
   - /usr/lib/libtailspin.dylib
-  UUID: 9D28B28F-7B47-361C-8580-A53BC612E1AB
-  Functions: 2825
-  Symbols:   4890
-  CStrings:  1862
+  UUID: C3E6B7F1-90B0-3513-8527-7FAFAB09EFE7
+  Functions: 2831
+  Symbols:   4897
+  CStrings:  1865
 
Symbols:
+ -[RBConnectionClient _rbs_clientTrustedForAssertionErrorDetail]
+ -[RBProcessMonitorObserver _lock_shouldSendState:forHandle:]
+ -[RBSLaunchContext(RBLaunchChecks) _installationHoldActive:]
+ -[RBSLegacyAttribute _isOriginatorValidForContext:errorReason:redactForUntrustedClient:]
+ -[RBSLegacyAttribute _isTargetValidForContext:errorReason:redactForUntrustedClient:]
+ GCC_except_table27
+ GCC_except_table31
+ GCC_except_table38
+ GCC_except_table54
+ _OBJC_IVAR_$_RBProcessMonitorObserver._hasVisibilityOnlyConfig
+ _OBJC_IVAR_$_RBProcessMonitorObserver._lastVisibleByIdentity
+ _RBSErrorRedactForUntrustedClientKey
+ ___45-[RBProcessMonitorObserver addConfiguration:]_block_invoke
- -[RBSLegacyAttribute _isOriginatorValidForContext:errorReason:]
- -[RBSLegacyAttribute _isTargetValidForContext:errorReason:]
- GCC_except_table17
- GCC_except_table25
- GCC_except_table37
- GCC_except_table53
CStrings:
+ "Assertion acquisition failed: target process %{public}@ does not exist"
+ "Launch prevented due to active installation hold"
+ "outRedact is required"
+ "unable to find extension record for %{public}@: %{public}@"
- "Built following launch constraints: %@"
```
