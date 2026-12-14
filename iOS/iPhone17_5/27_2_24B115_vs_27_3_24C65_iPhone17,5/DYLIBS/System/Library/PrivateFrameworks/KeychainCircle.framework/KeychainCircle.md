## KeychainCircle

> `/System/Library/PrivateFrameworks/KeychainCircle.framework/KeychainCircle`

```diff

-62460.40.78.0.0
-  __TEXT.__text: 0x29b18
+62460.62.3.0.0
+  __TEXT.__text: 0x29ec0
   __TEXT.__lazy_helpers: 0x1a4
   __TEXT.__objc_methlist: 0x1ebc
   __TEXT.__const: 0xe0
   __TEXT.__dlopen_cstrs: 0xae
   __TEXT.__gcc_except_tab: 0x121c
-  __TEXT.__cstring: 0x37f6
+  __TEXT.__cstring: 0x3752
   __TEXT.__oslogstring: 0x3ac2
   __TEXT.__ustring: 0x32
   __TEXT.__unwind_info: 0x810

   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x12d0
+  __DATA_CONST.__const: 0x1290
   __DATA_CONST.__objc_classlist: 0xb0
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0x40
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1080
+  __DATA_CONST.__objc_selrefs: 0x1098
   __DATA_CONST.__objc_protorefs: 0x8
   __DATA_CONST.__objc_superrefs: 0x98
   __DATA_CONST.__got: 0x2f0
   __AUTH_CONST.__const: 0x200
-  __AUTH_CONST.__cfstring: 0x3ba0
+  __AUTH_CONST.__cfstring: 0x3aa0
   __AUTH_CONST.__objc_const: 0x2d90
   __AUTH_CONST.__lazy_load_got: 0x28
   __AUTH_CONST.__objc_intobj: 0x60

   - /usr/lib/libcompression.dylib
   - /usr/lib/libobjc.A.dylib
   Functions: 786
-  Symbols:   1888
-  CStrings:  806
+  Symbols:   1880
+  CStrings:  798
 
Symbols:
+ -[KCAESGCMDuplexSession initWithSecret:context:as:altDSID:pairingUUID:piggybackingVersion:epoch:flowID:deviceSessionID:]
+ ___120-[KCAESGCMDuplexSession initWithSecret:context:as:altDSID:pairingUUID:piggybackingVersion:epoch:flowID:deviceSessionID:]_block_invoke
+ _initWithSecret:context:as:altDSID:pairingUUID:piggybackingVersion:epoch:flowID:deviceSessionID:.onceToken
+ _kSecurityRTCEventNameTDLTDIDReappearance
- -[KCAESGCMDuplexSession initWithSecret:context:as:altDSID:pairingUUID:piggybackingVersion:epoch:]
- ___97-[KCAESGCMDuplexSession initWithSecret:context:as:altDSID:pairingUUID:piggybackingVersion:epoch:]_block_invoke
- _initWithSecret:context:as:altDSID:pairingUUID:piggybackingVersion:epoch:.onceToken
- _kSecurityRTCEventNameTDLTDIDReapperance
- _kSecurityRTCFieldAllowedRecordCount
- _kSecurityRTCFieldDisallowedRecordCount
- _kSecurityRTCFieldLookupKeyType
- _kSecurityRTCFieldMIDRolled
- _kSecurityRTCFieldMachineRecordAllowed
- _kSecurityRTCFieldRecordCount
- _kSecurityRTCFieldStableIDDuplicateDeviceCount
- _kSecurityRTCFieldStableTrustedDeviceIDInclusionEnabled
Functions:
~ -[KCJoiningRequestSecretSession setupSession:] : 308 -> 404
~ -[KCAESGCMDuplexSession encodeWithCoder:] : 300 -> 388
~ -[KCAESGCMDuplexSession initWithCoder:] : 332 -> 416
~ -[KCAESGCMDuplexSession initWithSecret:context:as:] : 52 -> 56
~ -[KCAESGCMDuplexSession initWithSecret:context:as:altDSID:pairingUUID:piggybackingVersion:epoch:] -> -[KCAESGCMDuplexSession initWithSecret:context:as:altDSID:pairingUUID:piggybackingVersion:epoch:flowID:deviceSessionID:] : 532 -> 608
~ -[KCJoiningRequestCircleSession setContextIDForSession:] : 216 -> 312
~ -[KCJoiningRequestCircleSession initWithCircleDelegate:session:altDSID:flowID:deviceSessionID:error:] : 168 -> 224
~ -[KCJoiningRequestCircleSession initWithCircleDelegate:session:otcontrol:altDSID:flowID:deviceSessionID:error:] : 612 -> 676
~ -[KCJoiningAcceptSession initWithSecretDelegate:circleDelegate:dsid:altDSID:flowID:deviceSessionID:rng:error:] : 712 -> 732
~ -[KCJoiningAcceptSession setSessionControlArguments:] : 4 -> 356
CStrings:
+ "com.apple.security.tdlTDIDReappearance"
- "allowedRecordCount"
- "com.apple.security.tdlTDIDReapperance"
- "disallowedRecordCount"
- "lookupKeyType"
- "machineRecordAllowed"
- "midRolled"
- "recordCount"
- "stableIDDuplicateDeviceCount"
- "stableTrustedDeviceIDInclusionEnabled"
```
