## com.apple.sbd

> `/System/Library/PrivateFrameworks/CloudServices.framework/Helpers/com.apple.sbd`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__gcc_except_tab`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-747.0.6.0.0
-  __TEXT.__text: 0x4ef90
+747.80.3.0.0
+  __TEXT.__text: 0x4f280
   __TEXT.__auth_stubs: 0x1000
-  __TEXT.__objc_stubs: 0x7080
-  __TEXT.__objc_methlist: 0x30b8
+  __TEXT.__objc_stubs: 0x7100
+  __TEXT.__objc_methlist: 0x30f0
   __TEXT.__const: 0x150
   __TEXT.__gcc_except_tab: 0x1adc
-  __TEXT.__cstring: 0x43ff
-  __TEXT.__objc_methname: 0x7bf4
-  __TEXT.__oslogstring: 0x836f
+  __TEXT.__cstring: 0x4446
+  __TEXT.__objc_methname: 0x7cbf
+  __TEXT.__oslogstring: 0x837f
   __TEXT.__objc_classname: 0x757
   __TEXT.__objc_methtype: 0x1176
   __TEXT.__unwind_info: 0xcf8
-  __DATA_CONST.__const: 0x1560
-  __DATA_CONST.__cfstring: 0x3d40
+  __DATA_CONST.__const: 0x1568
+  __DATA_CONST.__cfstring: 0x3d60
   __DATA_CONST.__objc_classlist: 0x1d0
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x78

   __DATA_CONST.__objc_intobj: 0xf0
   __DATA_CONST.__objc_dictobj: 0x28
   __DATA_CONST.__auth_got: 0x810
-  __DATA_CONST.__got: 0x7c0
+  __DATA_CONST.__got: 0x7d0
   __DATA_CONST.__auth_ptr: 0x8
-  __DATA.__objc_const: 0x5470
-  __DATA.__objc_selrefs: 0x2028
-  __DATA.__objc_ivar: 0x2d0
+  __DATA.__objc_const: 0x5530
+  __DATA.__objc_selrefs: 0x2048
+  __DATA.__objc_ivar: 0x2dc
   __DATA.__objc_data: 0x1220
   __DATA.__data: 0x5a8
   __DATA.__bss: 0x130

   - /usr/lib/libicucore.A.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/libsqlite3.dylib
-  UUID: A0707CFE-3A15-358B-A8E7-23445902CCD8
-  Functions: 1420
-  Symbols:   510
-  CStrings:  2878
+  UUID: DFE7DC87-515F-3AD7-96BE-5AE7BF4389A5
+  Functions: 1423
+  Symbols:   512
+  CStrings:  2889
 
Symbols:
+ _kSecureBackupKeybagBlobSHA256Key
+ _kSecureBackupKeybagPasskeySHA256Key
CStrings:
+ "Missing required parameters passphrase: %@\npassphrase data: %@\ndata: %@\nsms target: %@"
+ "T@\"NSData\",R,C,N,V_recoveryPassphraseData"
+ "T@\"NSString\",R,N,V_srpUsername"
+ "TB,R,N,V_dbrPasskey"
+ "_dbrPasskey"
+ "_recoveryPassphraseData"
+ "_srpUsername"
+ "attempt to enable backup with non-decimal digits in SMS target"
+ "com.apple.private.restrict-post.EscrowSecurityAlert.reset"
+ "com.apple.protectedcloudstorage.dbrv2.passkey.record"
+ "dbrPasskey"
+ "passphraseData"
+ "recoveryPassphraseData"
+ "srpUsername"
- "Missing required parameters passphrase: %@\ndata: %@\nsms target: %@"
- "attempt to enable backup with non-decimal digits in SMS target: %@"
- "com.apple.EscrowSecurityAlert.reset"
```
