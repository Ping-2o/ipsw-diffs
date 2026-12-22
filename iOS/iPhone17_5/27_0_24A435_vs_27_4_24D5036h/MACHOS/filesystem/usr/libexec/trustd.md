## trustd

> `/usr/libexec/trustd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methtype`
- `__TEXT.__constg_swiftt`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-62460.2.3.0.0
-  __TEXT.__text: 0x59ce0
-  __TEXT.__auth_stubs: 0x23d0
-  __TEXT.__objc_stubs: 0x3380
-  __TEXT.__objc_methlist: 0xe14
-  __TEXT.__const: 0xde40
+62460.80.43.0.0
+  __TEXT.__text: 0x5ec4c
+  __TEXT.__auth_stubs: 0x24f0
+  __TEXT.__objc_stubs: 0x36c0
+  __TEXT.__objc_methlist: 0xe2c
+  __TEXT.__const: 0xde30
   __TEXT.__dlopen_cstrs: 0x54
   __TEXT.__objc_classname: 0x1b4
-  __TEXT.__objc_methname: 0x2fd4
+  __TEXT.__objc_methname: 0x323d
   __TEXT.__objc_methtype: 0xc6b
   __TEXT.__constg_swiftt: 0x38
   __TEXT.__swift5_typeref: 0x17
   __TEXT.__swift5_reflstr: 0x4
   __TEXT.__swift5_fieldmd: 0x1c
   __TEXT.__swift5_types: 0x4
-  __TEXT.__gcc_except_tab: 0xae0
-  __TEXT.__cstring: 0x6115
-  __TEXT.__oslogstring: 0x5d96
-  __TEXT.__unwind_info: 0x1020
-  __DATA_CONST.__const: 0x3de0
-  __DATA_CONST.__cfstring: 0x5da0
+  __TEXT.__gcc_except_tab: 0xcd8
+  __TEXT.__cstring: 0x6beb
+  __TEXT.__oslogstring: 0x61cd
+  __TEXT.__unwind_info: 0x10c0
+  __DATA_CONST.__const: 0x4058
+  __DATA_CONST.__cfstring: 0x6ea0
   __DATA_CONST.__objc_classlist: 0x88
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_superrefs: 0x78
-  __DATA_CONST.__objc_intobj: 0x120
-  __DATA_CONST.__objc_arraydata: 0x100
-  __DATA_CONST.__objc_arrayobj: 0x60
+  __DATA_CONST.__objc_intobj: 0x180
+  __DATA_CONST.__objc_arraydata: 0x110
+  __DATA_CONST.__objc_arrayobj: 0x78
   __DATA_CONST.__objc_dictobj: 0x190
-  __DATA_CONST.__auth_got: 0x11f8
-  __DATA_CONST.__got: 0x930
+  __DATA_CONST.__auth_got: 0x1288
+  __DATA_CONST.__got: 0x928
   __DATA_CONST.__auth_ptr: 0x18
-  __DATA.__objc_const: 0x1750
-  __DATA.__objc_selrefs: 0xe60
-  __DATA.__objc_ivar: 0xd0
+  __DATA.__objc_const: 0x1780
+  __DATA.__objc_selrefs: 0xf38
+  __DATA.__objc_ivar: 0xd4
   __DATA.__objc_data: 0x5b8
   __DATA.__data: 0x400
-  __DATA.__bss: 0x520
+  __DATA.__bss: 0xca0
   - /System/Library/Frameworks/CFNetwork.framework/CFNetwork
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswiftObjectiveC.dylib
   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
-  UUID: 9FB2AF98-3732-3CDF-918E-A2633976EEBF
-  Functions: 1204
-  Symbols:   889
-  CStrings:  2214
+  UUID: 64430AD8-470E-3208-873D-8511348D4BBC
+  Functions: 1238
+  Symbols:   907
+  CStrings:  2414
 
Symbols:
+ _CCDigest
+ _CCDigestGetOutputSize
+ _NSURLErrorFailingURLErrorKey
+ _OBJC_CLASS_$_SecAnalyticsAllowlist
+ _OBJC_CLASS_$_SecAnalyticsAllowlistFile
+ _SecAnalyticsAllowlistCodeSignStatusIsPlatformBinary
+ _SecAnalyticsAllowlistCurrentPlatform
+ _SecAnalyticsAllowlistSystemDirectory
+ _SecKeyCopyAttributes
+ _SecKeyGetAlgorithmId
+ _SecKeyGetBlockSize
+ _SecKeyVerifySignature
+ ___strlcpy_chk
+ _dirname_r
+ _freeaddrinfo
+ _getaddrinfo
+ _kSecAttrKeySizeInBits
+ _kSecKeyAlgorithmECDSASignatureMessageX962SHA1
+ _kSecKeyAlgorithmECDSASignatureMessageX962SHA256
+ _kSecKeyAlgorithmECDSASignatureMessageX962SHA384
+ _kSecKeyAlgorithmRSASignatureMessagePKCS1v15SHA1
+ _kSecKeyAlgorithmRSASignatureMessagePKCS1v15SHA256
+ _kSecKeyAlgorithmRSASignatureMessagePKCS1v15SHA384
+ _kSecPolicyCheckQWACTLSBinding
+ _pread
+ _readdir
+ _rename
+ _sqlite3_close_v2
+ _statfs
+ _strcmp
+ _strlcpy
+ _strncmp
+ _strstr
+ _sysctl
+ _time
+ _unlink
- _CC_SHA224
- _CC_SHA256
- _CC_SHA384
- _CC_SHA512
- _CFPropertyListCreateXMLData
- _CFURLCreateDataAndPropertiesFromResource
- _CSSMOID_ECDSA_WithSHA1
- _CSSMOID_ECDSA_WithSHA256
- _CSSMOID_ECDSA_WithSHA384
- _CSSMOID_SHA1WithRSA
- _CSSMOID_SHA256WithRSA
- _CSSMOID_SHA384WithRSA
- _NSURLErrorFailingURLStringErrorKey
- _SecDigestCreate
- _inet_pton
- _readdir_r
- _xpc_transaction_begin
- _xpc_transaction_end
CStrings:
+ "%02x"
+ "%s-wal"
+ "%s.%d.tmp"
+ "(%d) %s"
+ "-corruption-log.plist"
+ "-wal"
+ "0.4.0.194112.1.4"
+ "0.4.0.194112.1.5"
+ "1.3.6.1.5.5.7.3.17"
+ "1.3.6.1.5.5.7.3.5"
+ "1.3.6.1.5.5.7.3.6"
+ "1.3.6.1.5.5.7.3.7"
+ "1.3.6.1.5.5.8.2.2"
+ ":memory:"
+ "AnalyticsAllowlistAppsSource"
+ "AnalyticsAllowlistAppsVersion"
+ "AnalyticsAllowlistDomainsSource"
+ "AnalyticsAllowlistDomainsVersion"
+ "AnalyticsAllowlist_Apps.bin"
+ "AnalyticsAllowlist_Apps_%@.bin"
+ "AnalyticsAllowlist_Domains.bin"
+ "AnyEKU"
+ "B16@?0^{__OpaqueSecDbConnection={__CFRuntimeBase=QAQ}^{__OpaqueSecDb}BBQBiB^{__CFError}{?=CCCCBBiiiiiCI[4[160c]][128c][256c][192c]}^{sqlite3}i^{__CFArray}}8"
+ "B32@?0@\"NSNumber\"8Q16^B24"
+ "CAIssuerDependent"
+ "CAIssuerSSRFBadPortAlt"
+ "CAIssuerSSRFBadPortSvc"
+ "CRLite: %lu of %lu stapled SCTs verified"
+ "CallerID"
+ "CallerRequiredRevocation"
+ "DigestAlg"
+ "HasQCStatements"
+ "IPsecNoEndSystem"
+ "IPsecNoIKE"
+ "IPsecNoIKEIntermediate"
+ "IPsecNoTunnel"
+ "IPsecNoUser"
+ "IsOneQWAC"
+ "KeyAlg"
+ "KeySize"
+ "KeySizeSkippedUserTrust"
+ "KeySizeSkippedUserTrustAdminSettingsCount"
+ "KeySizeSkippedUserTrustStoreCount"
+ "KeySizeSkippedUserTrustUserSettingsCount"
+ "OCSPDigestAlg"
+ "OCSPExtraSingleResponses"
+ "OCSPResponse: duplicate certID, preferring revoked"
+ "OCSPResponse: more than %d certificates in the response"
+ "OCSPResponse: no request to scope the validity interval to"
+ "OCSPSSRFBadPortAlt"
+ "OCSPSSRFBadPortSvc"
+ "OCSPWeakFallback"
+ "Policies"
+ "PolicyName"
+ "QWACTLSBinding"
+ "RevocationRequired"
+ "S"
+ "SELECT count(*) FROM cert"
+ "SELECT count(*) FROM genp"
+ "SELECT count(*) FROM inet"
+ "SELECT count(*) FROM keys"
+ "SecDBCheckCorrupted integrity_check returned %{public}s"
+ "SecDbCorruptionLog: close failed (%{darwin.errno}d)"
+ "SecDbCorruptionLog: log at %{public}@ was unusable, starting over"
+ "SecDbCorruptionLog: path too long: %{public}@"
+ "SecDbCorruptionLog: unable (%{darwin.errno}d) to create %s"
+ "SecDbCorruptionLog: unable (%{darwin.errno}d) to rename into place"
+ "SecDbCorruptionLog: unable (%{darwin.errno}d) to set protection class"
+ "SecDbCorruptionLog: unable to serialize log for %{public}@"
+ "SecDbCorruptionLog: write failed (%{darwin.errno}d)"
+ "SecDbHandleCorrupt: Tried to write corruption marker %{public}s but one already exists"
+ "SecDbSecDbProcessCorruptionMarker: found corruption marker %{public}s"
+ "SharedAssets"
+ "TB,V_responseTooLarge"
+ "URLByAppendingPathExtension:"
+ "Unable to get data from \"%s\": %@"
+ "UseSSRFLiteralEnforcement"
+ "UseSSRFPortEnforcement"
+ "WeakHashSkippedNonSystemAnchor"
+ "WeakHashSkippedNonSystemAnchorCount"
+ "WeakKeySkippedAnchor"
+ "WeakKeySkippedAnchorNonSystemCount"
+ "WeakKeySkippedAnchorSystemCount"
+ "WeakKeySkippedNonSystemAnchor"
+ "WeakKeySkippedNonSystemAnchorCount"
+ "^{OpaqueSecPVC=^{_SecPathBuilder}^{__CFArray}^{__CFDictionary}qB^iq^{__CFArray}I^{__CFArray}I}16@?0q8"
+ "_responseTooLarge"
+ "_setPrivacyProxyFailClosedForUnreachableHosts:"
+ "analytics allowlist %@ is not published: %@"
+ "appendFormat:"
+ "bytesRead"
+ "cancel"
+ "cannot be opened"
+ "cannot set permissions"
+ "com.apple.trustd.analytics"
+ "completed"
+ "contentVersion"
+ "contentVersionForKind:"
+ "copy failed: %s"
+ "corruptionError"
+ "couldNotRun"
+ "dataWithContentsOfFile:options:error:"
+ "dataWithContentsOfURL:options:error:"
+ "dbDeleted"
+ "dbMtime"
+ "dbSize"
+ "dbUnlinkFailed"
+ "detectedAt"
+ "does not verify"
+ "entries"
+ "episode"
+ "failingSQL"
+ "file:"
+ "fileAtURL:kind:platform:error:"
+ "fileChangeCounter"
+ "fileExistsAtPath:"
+ "fileHeader"
+ "fileURLWithPath:"
+ "filesAtDetection"
+ "fsType"
+ "genp"
+ "hadPriorIOFailure"
+ "headerFirst32Hex"
+ "iOS"
+ "ignoring asset path (not on an AuthAPFS volume): %s"
+ "immutable=1"
+ "inet"
+ "inputPath"
+ "integerValue"
+ "integrityCheck"
+ "integrityCheckRowsTotal"
+ "integrityCheckStatus"
+ "invalid asset path: %{public}@ (%s)"
+ "isReportableAppIdentifier:platformBinary:"
+ "it is not valid"
+ "kern.osversion"
+ "keys"
+ "lastPathComponent"
+ "lastWriterSqliteVersion"
+ "localizedDescription"
+ "macOS"
+ "magicValid"
+ "markerAgeSeconds"
+ "markerOutcome"
+ "migrationFailure"
+ "mountPoint"
+ "noSuccessor"
+ "not in the asset"
+ "numberWithChar:"
+ "ocspcache"
+ "ocspcache: no request to scope the cache write to, not caching"
+ "openErrmsg"
+ "openFailed"
+ "openResultCode"
+ "origin"
+ "osVersion"
+ "pageSize"
+ "postMortem"
+ "preexisted"
+ "priorLogUnreadable"
+ "published analytics allowlist %@"
+ "ranAndFailed"
+ "readErrno"
+ "realPath"
+ "remediation"
+ "removeObjectsInRange:"
+ "removing published analytics allowlist %@: %@"
+ "rename failed: %s"
+ "resetOnly"
+ "response does not answer the request, not caching"
+ "response for taskId %@ from %@ passed %d bytes, cancelling"
+ "responseTooLarge"
+ "schemaVersionNew"
+ "schemaVersionOld"
+ "sec_count_all_with_access_groups_id"
+ "setQuery:"
+ "setResponseTooLarge:"
+ "sharedAllowlist"
+ "sizeInPages"
+ "skipping SSRF-denied destination for %@ (buckets 0x%x)"
+ "sourceForKind:"
+ "sqlite3: (%d) %{public}s"
+ "sqliteCorrupt"
+ "sqliteErrmsg"
+ "sqliteExtendedCode"
+ "sqliteLog"
+ "sqliteNotADb"
+ "sqliteSystemErrno"
+ "staleWalLeftBehind"
+ "stringByAppendingString:"
+ "stringWithCapacity:"
+ "subdataWithRange:"
+ "tableRowCounts"
+ "the OS copy is not older"
+ "tmp"
+ "totalEpisodes"
+ "tvOS"
+ "unknown"
+ "unsignedShortValue"
+ "uptimeAtDetection"
+ "v24@?0^{OpaqueSecPVC=^{_SecPathBuilder}^{__CFArray}^{__CFDictionary}qB^iq^{__CFArray}I^{__CFArray}I}8^B16"
+ "v32@?0^{OpaqueSecPVC=^{_SecPathBuilder}^{__CFArray}^{__CFDictionary}qB^iq^{__CFArray}I^{__CFArray}I}8^{__SecPolicy={__CFRuntimeBase=QAQ}^{__CFString}^{__CFString}^{__CFDictionary}}16q24"
+ "verify:"
+ "versionPlistExists"
+ "versionValidFor"
+ "visionOS"
+ "volumeFreeBytes"
+ "volumeReadOnly"
+ "walBytesNotCounted"
+ "walSize"
+ "watchOS"
+ "writeFailed"
+ "written"
- "B16@?0^{__OpaqueSecDbConnection={__CFRuntimeBase=QAQ}^{__OpaqueSecDb}BBQBiB^{__CFError}^{sqlite3}i^{__CFArray}}8"
- "MissingEKU"
- "OCSPWeakHash"
- "SecDBCheckCorrupted integrity_check returned %s"
- "SecDbHandleCorrupt: Tried to write corruption marker %s but one already exists"
- "SecDbSecDbProcessCorruptionMarker: found corruption marker %s"
- "Unable to get data from \"%s\": error %ld"
- "WeakHash"
- "WeakKey"
- "com.apple.trustd.valid.initialize"
- "ignoring asset path (not on an AuthAPFS volume)"
- "invalid asset path: %{public}@"
- "v24@?0^{OpaqueSecPVC=^{_SecPathBuilder}^{__CFArray}^{__CFDictionary}qB^{__CFArray}I^{__CFArray}I}8^B16"
```
