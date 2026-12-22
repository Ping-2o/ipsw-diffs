## CoreMediaIO

> `/System/Library/Frameworks/CoreMediaIO.framework/CoreMediaIO`

```diff

-5634.0.0.0.0
-  __TEXT.__text: 0x3ecf8
+5634.80.4.0.0
+  __TEXT.__text: 0x3edec
   __TEXT.__objc_methlist: 0x204c
   __TEXT.__const: 0xe8
   __TEXT.__gcc_except_tab: 0x145c
-  __TEXT.__cstring: 0x8795
-  __TEXT.__oslogstring: 0x4280
+  __TEXT.__cstring: 0x8815
+  __TEXT.__oslogstring: 0x4294
   __TEXT.__dlopen_cstrs: 0xb8
-  __TEXT.__unwind_info: 0xc58
+  __TEXT.__unwind_info: 0xc60
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_superrefs: 0xd8
   __DATA_CONST.__got: 0x280
   __AUTH_CONST.__const: 0x340
-  __AUTH_CONST.__cfstring: 0x2140
+  __AUTH_CONST.__cfstring: 0x2160
   __AUTH_CONST.__objc_const: 0x3a20
   __AUTH_CONST.__auth_got: 0x0
   __DATA.__objc_ivar: 0x368
-  __DATA.__data: 0x4b0
-  __DATA.__bss: 0x48
+  __DATA.__bss: 0x58
+  __DATA.__common: 0x4
   __DATA_DIRTY.__objc_data: 0x870
-  __DATA_DIRTY.__bss: 0x120
+  __DATA_DIRTY.__data: 0x4b0
+  __DATA_DIRTY.__bss: 0x110
   __DATA_DIRTY.__common: 0x20
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreMedia.framework/CoreMedia

   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 6F3F5196-BE7A-3064-89C1-C49014081DF1
-  Functions: 1369
-  Symbols:   1855
-  CStrings:  1036
+  UUID: 07481105-9EF0-3123-BE9E-B91BF04179C1
+  Functions: 1370
+  Symbols:   1859
+  CStrings:  1039
 
Symbols:
+ _SecTaskCopyValueForEntitlement
+ _cmio_captureClientHasEntitlementWithSecTask
+ _os_variant_has_internal_content
+ _sProprietaryDefaultsDomainsLock
Functions:
~ +[CMIOExtensionProvider proprietaryDefaultsDomainForAuditToken:] : 3524 -> 3812
~ _cmio_clientIsRunningInXCTestWithSecTask : 72 -> 148
+ _cmio_captureClientHasEntitlementWithSecTask
~ -[CMIOExtensionProviderHostContext setStreamPropertyValuesWithStreamID:propertyValues:reply:] : 1164 -> 704
CStrings:
+ "%s:%d:%s Error fetching entitlement: %@ - %@."
+ "cmio_captureClientHasEntitlementWithSecTask"
+ "com.apple.coremedia"
+ "com.apple.private.avfoundation.capture.nonstandard-client.allow"
- "%s:%d:%s SetProperty - %@"
```
