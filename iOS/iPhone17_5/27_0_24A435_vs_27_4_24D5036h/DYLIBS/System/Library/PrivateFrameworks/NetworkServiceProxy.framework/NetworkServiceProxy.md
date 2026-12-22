## NetworkServiceProxy

> `/System/Library/PrivateFrameworks/NetworkServiceProxy.framework/NetworkServiceProxy`

```diff

-985.0.0.0.0
-  __TEXT.__text: 0x63570
-  __TEXT.__objc_methlist: 0x601c
-  __TEXT.__const: 0x370
+990.60.12.0.1
+  __TEXT.__text: 0x6aa9c
+  __TEXT.__objc_methlist: 0x6864
+  __TEXT.__const: 0x378
   __TEXT.__gcc_except_tab: 0x64
-  __TEXT.__cstring: 0x5ae2
-  __TEXT.__oslogstring: 0x32c4
-  __TEXT.__unwind_info: 0x1228
+  __TEXT.__cstring: 0x5daa
+  __TEXT.__oslogstring: 0x3446
+  __TEXT.__unwind_info: 0x13d8
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xc90
-  __DATA_CONST.__objc_classlist: 0x220
+  __DATA_CONST.__const: 0xd70
+  __DATA_CONST.__objc_classlist: 0x258
   __DATA_CONST.__objc_protolist: 0x30
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x29f8
-  __DATA_CONST.__objc_superrefs: 0x208
+  __DATA_CONST.__objc_selrefs: 0x2bf0
+  __DATA_CONST.__objc_superrefs: 0x240
   __DATA_CONST.__objc_arraydata: 0x48
-  __DATA_CONST.__got: 0x468
+  __DATA_CONST.__got: 0x488
   __AUTH_CONST.__const: 0x160
-  __AUTH_CONST.__cfstring: 0x51c0
-  __AUTH_CONST.__objc_const: 0x80e0
+  __AUTH_CONST.__cfstring: 0x53e0
+  __AUTH_CONST.__objc_const: 0x8a08
   __AUTH_CONST.__objc_arrayobj: 0x18
   __AUTH_CONST.__objc_intobj: 0x60
   __AUTH_CONST.__objc_dictobj: 0x28
   __AUTH_CONST.__auth_got: 0x6d0
-  __AUTH.__objc_data: 0x1450
-  __DATA.__objc_ivar: 0x334
-  __DATA.__data: 0x268
+  __AUTH.__objc_data: 0x1630
+  __DATA.__objc_ivar: 0x340
+  __DATA.__data: 0x260
   __DATA.__common: 0x1
   __DATA.__bss: 0x10
-  __DATA_DIRTY.__objc_ivar: 0x2dc
-  __DATA_DIRTY.__objc_data: 0xf0
+  __DATA_DIRTY.__objc_ivar: 0x31c
+  __DATA_DIRTY.__objc_data: 0x140
   __DATA_DIRTY.__bss: 0x98
   __DATA_DIRTY.__common: 0x20
   - /System/Library/Frameworks/CFNetwork.framework/CFNetwork

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libc++.1.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: BEE62945-6AE0-39BF-B237-D1AF62A2ABA5
-  Functions: 2128
-  Symbols:   3303
-  CStrings:  1223
+  UUID: 0910F28D-C943-3AB1-9288-756EBB038F44
+  Functions: 2309
+  Symbols:   3548
+  CStrings:  1258
 
Symbols:
+ +[NPUtilities copyAllItemsFromKeychainWithIdentifier:]
+ +[NPUtilities totalDataInKeychainWithIdentifier:accountName:]
+ +[NSPPrivacyProxyCostTokenKeyConfig entriesType]
+ +[NSPPrivacyProxyDenominationResult tokenResponsesType]
+ +[NSPPrivacyProxyFailedExpiringTokens privacyPassTokensType]
+ +[NSPPrivacyProxyTokenRefundRequest denominationRequestsType]
+ +[NSPPrivacyProxyTokenRefundRequest privacyPassTokensType]
+ +[NSPPrivacyProxyTokenRefundResponse failedType]
+ +[NSPPrivacyProxyTokenRefundResponse resultsType]
+ -[NSPPrivacyProxyAggregatorService costTokenKeyConfig]
+ -[NSPPrivacyProxyAggregatorService hasCostTokenKeyConfig]
+ -[NSPPrivacyProxyAggregatorService setCostTokenKeyConfig:]
+ -[NSPPrivacyProxyCostTokenKeyConfig .cxx_destruct]
+ -[NSPPrivacyProxyCostTokenKeyConfig addEntries:]
+ -[NSPPrivacyProxyCostTokenKeyConfig clearEntries]
+ -[NSPPrivacyProxyCostTokenKeyConfig copyTo:]
+ -[NSPPrivacyProxyCostTokenKeyConfig copyWithZone:]
+ -[NSPPrivacyProxyCostTokenKeyConfig description]
+ -[NSPPrivacyProxyCostTokenKeyConfig dictionaryRepresentation]
+ -[NSPPrivacyProxyCostTokenKeyConfig entriesAtIndex:]
+ -[NSPPrivacyProxyCostTokenKeyConfig entriesCount]
+ -[NSPPrivacyProxyCostTokenKeyConfig entries]
+ -[NSPPrivacyProxyCostTokenKeyConfig hash]
+ -[NSPPrivacyProxyCostTokenKeyConfig isEqual:]
+ -[NSPPrivacyProxyCostTokenKeyConfig mergeFrom:]
+ -[NSPPrivacyProxyCostTokenKeyConfig readFrom:]
+ -[NSPPrivacyProxyCostTokenKeyConfig setEntries:]
+ -[NSPPrivacyProxyCostTokenKeyConfig writeTo:]
+ -[NSPPrivacyProxyCostTokenKeyEntry .cxx_destruct]
+ -[NSPPrivacyProxyCostTokenKeyEntry copyTo:]
+ -[NSPPrivacyProxyCostTokenKeyEntry copyWithZone:]
+ -[NSPPrivacyProxyCostTokenKeyEntry description]
+ -[NSPPrivacyProxyCostTokenKeyEntry dictionaryRepresentation]
+ -[NSPPrivacyProxyCostTokenKeyEntry hasTransparencyEntry]
+ -[NSPPrivacyProxyCostTokenKeyEntry hasTransparencyProof]
+ -[NSPPrivacyProxyCostTokenKeyEntry hash]
+ -[NSPPrivacyProxyCostTokenKeyEntry isEqual:]
+ -[NSPPrivacyProxyCostTokenKeyEntry mergeFrom:]
+ -[NSPPrivacyProxyCostTokenKeyEntry readFrom:]
+ -[NSPPrivacyProxyCostTokenKeyEntry setTransparencyEntry:]
+ -[NSPPrivacyProxyCostTokenKeyEntry setTransparencyProof:]
+ -[NSPPrivacyProxyCostTokenKeyEntry transparencyEntry]
+ -[NSPPrivacyProxyCostTokenKeyEntry transparencyProof]
+ -[NSPPrivacyProxyCostTokenKeyEntry writeTo:]
+ -[NSPPrivacyProxyDenominationResult .cxx_destruct]
+ -[NSPPrivacyProxyDenominationResult StringAsStatus:]
+ -[NSPPrivacyProxyDenominationResult addTokenResponses:]
+ -[NSPPrivacyProxyDenominationResult clearTokenResponses]
+ -[NSPPrivacyProxyDenominationResult copyTo:]
+ -[NSPPrivacyProxyDenominationResult copyWithZone:]
+ -[NSPPrivacyProxyDenominationResult denominationIssuer]
+ -[NSPPrivacyProxyDenominationResult description]
+ -[NSPPrivacyProxyDenominationResult dictionaryRepresentation]
+ -[NSPPrivacyProxyDenominationResult hasDenominationIssuer]
+ -[NSPPrivacyProxyDenominationResult hasStatus]
+ -[NSPPrivacyProxyDenominationResult hash]
+ -[NSPPrivacyProxyDenominationResult isEqual:]
+ -[NSPPrivacyProxyDenominationResult mergeFrom:]
+ -[NSPPrivacyProxyDenominationResult readFrom:]
+ -[NSPPrivacyProxyDenominationResult setDenominationIssuer:]
+ -[NSPPrivacyProxyDenominationResult setHasStatus:]
+ -[NSPPrivacyProxyDenominationResult setStatus:]
+ -[NSPPrivacyProxyDenominationResult setTokenResponses:]
+ -[NSPPrivacyProxyDenominationResult statusAsString:]
+ -[NSPPrivacyProxyDenominationResult status]
+ -[NSPPrivacyProxyDenominationResult tokenResponsesAtIndex:]
+ -[NSPPrivacyProxyDenominationResult tokenResponsesCount]
+ -[NSPPrivacyProxyDenominationResult tokenResponses]
+ -[NSPPrivacyProxyDenominationResult writeTo:]
+ -[NSPPrivacyProxyFailedExpiringTokens .cxx_destruct]
+ -[NSPPrivacyProxyFailedExpiringTokens StringAsReason:]
+ -[NSPPrivacyProxyFailedExpiringTokens addPrivacyPassTokens:]
+ -[NSPPrivacyProxyFailedExpiringTokens clearPrivacyPassTokens]
+ -[NSPPrivacyProxyFailedExpiringTokens copyTo:]
+ -[NSPPrivacyProxyFailedExpiringTokens copyWithZone:]
+ -[NSPPrivacyProxyFailedExpiringTokens description]
+ -[NSPPrivacyProxyFailedExpiringTokens dictionaryRepresentation]
+ -[NSPPrivacyProxyFailedExpiringTokens hasReason]
+ -[NSPPrivacyProxyFailedExpiringTokens hasReusable]
+ -[NSPPrivacyProxyFailedExpiringTokens hash]
+ -[NSPPrivacyProxyFailedExpiringTokens isEqual:]
+ -[NSPPrivacyProxyFailedExpiringTokens mergeFrom:]
+ -[NSPPrivacyProxyFailedExpiringTokens privacyPassTokensAtIndex:]
+ -[NSPPrivacyProxyFailedExpiringTokens privacyPassTokensCount]
+ -[NSPPrivacyProxyFailedExpiringTokens privacyPassTokens]
+ -[NSPPrivacyProxyFailedExpiringTokens readFrom:]
+ -[NSPPrivacyProxyFailedExpiringTokens reasonAsString:]
+ -[NSPPrivacyProxyFailedExpiringTokens reason]
+ -[NSPPrivacyProxyFailedExpiringTokens reusable]
+ -[NSPPrivacyProxyFailedExpiringTokens setHasReason:]
+ -[NSPPrivacyProxyFailedExpiringTokens setHasReusable:]
+ -[NSPPrivacyProxyFailedExpiringTokens setPrivacyPassTokens:]
+ -[NSPPrivacyProxyFailedExpiringTokens setReason:]
+ -[NSPPrivacyProxyFailedExpiringTokens setReusable:]
+ -[NSPPrivacyProxyFailedExpiringTokens writeTo:]
+ -[NSPPrivacyProxyTokenRefundRequest .cxx_destruct]
+ -[NSPPrivacyProxyTokenRefundRequest addDenominationRequests:]
+ -[NSPPrivacyProxyTokenRefundRequest addPrivacyPassTokens:]
+ -[NSPPrivacyProxyTokenRefundRequest clearDenominationRequests]
+ -[NSPPrivacyProxyTokenRefundRequest clearPrivacyPassTokens]
+ -[NSPPrivacyProxyTokenRefundRequest copyTo:]
+ -[NSPPrivacyProxyTokenRefundRequest copyWithZone:]
+ -[NSPPrivacyProxyTokenRefundRequest denominationRequestsAtIndex:]
+ -[NSPPrivacyProxyTokenRefundRequest denominationRequestsCount]
+ -[NSPPrivacyProxyTokenRefundRequest denominationRequests]
+ -[NSPPrivacyProxyTokenRefundRequest description]
+ -[NSPPrivacyProxyTokenRefundRequest dictionaryRepresentation]
+ -[NSPPrivacyProxyTokenRefundRequest expiringTokenIssuerName]
+ -[NSPPrivacyProxyTokenRefundRequest hasExpiringTokenIssuerName]
+ -[NSPPrivacyProxyTokenRefundRequest hash]
+ -[NSPPrivacyProxyTokenRefundRequest isEqual:]
+ -[NSPPrivacyProxyTokenRefundRequest mergeFrom:]
+ -[NSPPrivacyProxyTokenRefundRequest privacyPassTokensAtIndex:]
+ -[NSPPrivacyProxyTokenRefundRequest privacyPassTokensCount]
+ -[NSPPrivacyProxyTokenRefundRequest privacyPassTokens]
+ -[NSPPrivacyProxyTokenRefundRequest readFrom:]
+ -[NSPPrivacyProxyTokenRefundRequest setDenominationRequests:]
+ -[NSPPrivacyProxyTokenRefundRequest setExpiringTokenIssuerName:]
+ -[NSPPrivacyProxyTokenRefundRequest setPrivacyPassTokens:]
+ -[NSPPrivacyProxyTokenRefundRequest writeTo:]
+ -[NSPPrivacyProxyTokenRefundResponse .cxx_destruct]
+ -[NSPPrivacyProxyTokenRefundResponse addFailed:]
+ -[NSPPrivacyProxyTokenRefundResponse addResults:]
+ -[NSPPrivacyProxyTokenRefundResponse clearFaileds]
+ -[NSPPrivacyProxyTokenRefundResponse clearResults]
+ -[NSPPrivacyProxyTokenRefundResponse copyTo:]
+ -[NSPPrivacyProxyTokenRefundResponse copyWithZone:]
+ -[NSPPrivacyProxyTokenRefundResponse description]
+ -[NSPPrivacyProxyTokenRefundResponse dictionaryRepresentation]
+ -[NSPPrivacyProxyTokenRefundResponse failedAtIndex:]
+ -[NSPPrivacyProxyTokenRefundResponse failedsCount]
+ -[NSPPrivacyProxyTokenRefundResponse faileds]
+ -[NSPPrivacyProxyTokenRefundResponse hash]
+ -[NSPPrivacyProxyTokenRefundResponse isEqual:]
+ -[NSPPrivacyProxyTokenRefundResponse mergeFrom:]
+ -[NSPPrivacyProxyTokenRefundResponse readFrom:]
+ -[NSPPrivacyProxyTokenRefundResponse resultsAtIndex:]
+ -[NSPPrivacyProxyTokenRefundResponse resultsCount]
+ -[NSPPrivacyProxyTokenRefundResponse results]
+ -[NSPPrivacyProxyTokenRefundResponse setFaileds:]
+ -[NSPPrivacyProxyTokenRefundResponse setResults:]
+ -[NSPPrivacyProxyTokenRefundResponse writeTo:]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry .cxx_destruct]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry copyTo:]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry copyWithZone:]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry description]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry dictionaryRepresentation]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry hasPublicKey]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry hash]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry isEqual:]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry mergeFrom:]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry publicKey]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry readFrom:]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry setPublicKey:]
+ -[NSPPrivacyProxyTransparencyCostTokenEntry writeTo:]
+ -[NSPPrivateAccessTokenFetcher clearRetryIntervalWithQueue:completionHandler:]
+ -[NSPPrivateAccessTokenFetcher fetchFromServerOnlyOncePerDay]
+ -[NSPPrivateAccessTokenFetcher getCachedTokenCountWithQueue:completionHandler:]
+ -[NSPPrivateAccessTokenFetcher prewarmTokenCacheToSize:withQueue:completionHandler:]
+ -[NSPPrivateAccessTokenFetcher setFetchFromServerOnlyOncePerDay:]
+ -[NSPServerClient clearRetryAfterIntervalWithFetcher:allowRetry:completionHandler:]
+ -[NSPServerClient getCachedTokenCountForFetcher:allowRetry:completionHandler:]
+ -[NSPServerClient handleCacheSizeReply:completionHandler:]
+ -[NSPServerClient prewarmTokenCacheForFetcher:]
+ -[NSPServerClient prewarmTokenCacheForFetcher:desiredCacheSize:allowRetry:completionHandler:]
+ GCC_except_table52
+ _NSPPrivacyProxyCostTokenKeyConfigReadFrom
+ _NSPPrivacyProxyCostTokenKeyEntryReadFrom
+ _NSPPrivacyProxyDenominationResultReadFrom
+ _NSPPrivacyProxyFailedExpiringTokensReadFrom
+ _NSPPrivacyProxyTokenRefundRequestReadFrom
+ _NSPPrivacyProxyTokenRefundResponseReadFrom
+ _NSPPrivacyProxyTransparencyCostTokenEntryReadFrom
+ _NSPServerClientSetCacheRequestFields
+ _OBJC_CLASS_$_NSPPrivacyProxyCostTokenKeyConfig
+ _OBJC_CLASS_$_NSPPrivacyProxyCostTokenKeyEntry
+ _OBJC_CLASS_$_NSPPrivacyProxyDenominationResult
+ _OBJC_CLASS_$_NSPPrivacyProxyFailedExpiringTokens
+ _OBJC_CLASS_$_NSPPrivacyProxyTokenRefundRequest
+ _OBJC_CLASS_$_NSPPrivacyProxyTokenRefundResponse
+ _OBJC_CLASS_$_NSPPrivacyProxyTransparencyCostTokenEntry
+ _OBJC_IVAR_$_NSPPrivacyProxyCostTokenKeyConfig._entries
+ _OBJC_IVAR_$_NSPPrivacyProxyCostTokenKeyEntry._transparencyEntry
+ _OBJC_IVAR_$_NSPPrivacyProxyCostTokenKeyEntry._transparencyProof
+ _OBJC_IVAR_$_NSPPrivacyProxyTransparencyCostTokenEntry._publicKey
+ _OBJC_IVAR_$_NSPPrivateAccessTokenFetcher._fetchFromServerOnlyOncePerDay
+ _OBJC_METACLASS_$_NSPPrivacyProxyCostTokenKeyConfig
+ _OBJC_METACLASS_$_NSPPrivacyProxyCostTokenKeyEntry
+ _OBJC_METACLASS_$_NSPPrivacyProxyDenominationResult
+ _OBJC_METACLASS_$_NSPPrivacyProxyFailedExpiringTokens
+ _OBJC_METACLASS_$_NSPPrivacyProxyTokenRefundRequest
+ _OBJC_METACLASS_$_NSPPrivacyProxyTokenRefundResponse
+ _OBJC_METACLASS_$_NSPPrivacyProxyTransparencyCostTokenEntry
+ __OBJC_$_CLASS_METHODS_NSPPrivacyProxyCostTokenKeyConfig
+ __OBJC_$_CLASS_METHODS_NSPPrivacyProxyDenominationResult
+ __OBJC_$_CLASS_METHODS_NSPPrivacyProxyFailedExpiringTokens
+ __OBJC_$_CLASS_METHODS_NSPPrivacyProxyTokenRefundRequest
+ __OBJC_$_CLASS_METHODS_NSPPrivacyProxyTokenRefundResponse
+ __OBJC_$_INSTANCE_METHODS_NSPPrivacyProxyCostTokenKeyConfig
+ __OBJC_$_INSTANCE_METHODS_NSPPrivacyProxyCostTokenKeyEntry
+ __OBJC_$_INSTANCE_METHODS_NSPPrivacyProxyDenominationResult
+ __OBJC_$_INSTANCE_METHODS_NSPPrivacyProxyFailedExpiringTokens
+ __OBJC_$_INSTANCE_METHODS_NSPPrivacyProxyTokenRefundRequest
+ __OBJC_$_INSTANCE_METHODS_NSPPrivacyProxyTokenRefundResponse
+ __OBJC_$_INSTANCE_METHODS_NSPPrivacyProxyTransparencyCostTokenEntry
+ __OBJC_$_INSTANCE_VARIABLES_NSPPrivacyProxyCostTokenKeyConfig
+ __OBJC_$_INSTANCE_VARIABLES_NSPPrivacyProxyCostTokenKeyEntry
+ __OBJC_$_INSTANCE_VARIABLES_NSPPrivacyProxyDenominationResult
+ __OBJC_$_INSTANCE_VARIABLES_NSPPrivacyProxyFailedExpiringTokens
+ __OBJC_$_INSTANCE_VARIABLES_NSPPrivacyProxyTokenRefundRequest
+ __OBJC_$_INSTANCE_VARIABLES_NSPPrivacyProxyTokenRefundResponse
+ __OBJC_$_INSTANCE_VARIABLES_NSPPrivacyProxyTransparencyCostTokenEntry
+ __OBJC_$_PROP_LIST_NSPPrivacyProxyCostTokenKeyConfig
+ __OBJC_$_PROP_LIST_NSPPrivacyProxyCostTokenKeyEntry
+ __OBJC_$_PROP_LIST_NSPPrivacyProxyDenominationResult
+ __OBJC_$_PROP_LIST_NSPPrivacyProxyFailedExpiringTokens
+ __OBJC_$_PROP_LIST_NSPPrivacyProxyTokenRefundRequest
+ __OBJC_$_PROP_LIST_NSPPrivacyProxyTokenRefundResponse
+ __OBJC_$_PROP_LIST_NSPPrivacyProxyTransparencyCostTokenEntry
+ __OBJC_CLASS_PROTOCOLS_$_NSPPrivacyProxyCostTokenKeyConfig
+ __OBJC_CLASS_PROTOCOLS_$_NSPPrivacyProxyCostTokenKeyEntry
+ __OBJC_CLASS_PROTOCOLS_$_NSPPrivacyProxyDenominationResult
+ __OBJC_CLASS_PROTOCOLS_$_NSPPrivacyProxyFailedExpiringTokens
+ __OBJC_CLASS_PROTOCOLS_$_NSPPrivacyProxyTokenRefundRequest
+ __OBJC_CLASS_PROTOCOLS_$_NSPPrivacyProxyTokenRefundResponse
+ __OBJC_CLASS_PROTOCOLS_$_NSPPrivacyProxyTransparencyCostTokenEntry
+ __OBJC_CLASS_RO_$_NSPPrivacyProxyCostTokenKeyConfig
+ __OBJC_CLASS_RO_$_NSPPrivacyProxyCostTokenKeyEntry
+ __OBJC_CLASS_RO_$_NSPPrivacyProxyDenominationResult
+ __OBJC_CLASS_RO_$_NSPPrivacyProxyFailedExpiringTokens
+ __OBJC_CLASS_RO_$_NSPPrivacyProxyTokenRefundRequest
+ __OBJC_CLASS_RO_$_NSPPrivacyProxyTokenRefundResponse
+ __OBJC_CLASS_RO_$_NSPPrivacyProxyTransparencyCostTokenEntry
+ __OBJC_METACLASS_RO_$_NSPPrivacyProxyCostTokenKeyConfig
+ __OBJC_METACLASS_RO_$_NSPPrivacyProxyCostTokenKeyEntry
+ __OBJC_METACLASS_RO_$_NSPPrivacyProxyDenominationResult
+ __OBJC_METACLASS_RO_$_NSPPrivacyProxyFailedExpiringTokens
+ __OBJC_METACLASS_RO_$_NSPPrivacyProxyTokenRefundRequest
+ __OBJC_METACLASS_RO_$_NSPPrivacyProxyTokenRefundResponse
+ __OBJC_METACLASS_RO_$_NSPPrivacyProxyTransparencyCostTokenEntry
+ ___78-[NSPPrivateAccessTokenFetcher clearRetryIntervalWithQueue:completionHandler:]_block_invoke
+ ___78-[NSPServerClient getCachedTokenCountForFetcher:allowRetry:completionHandler:]_block_invoke
+ ___79-[NSPPrivateAccessTokenFetcher getCachedTokenCountWithQueue:completionHandler:]_block_invoke
+ ___83-[NSPServerClient clearRetryAfterIntervalWithFetcher:allowRetry:completionHandler:]_block_invoke
+ ___84-[NSPPrivateAccessTokenFetcher prewarmTokenCacheToSize:withQueue:completionHandler:]_block_invoke
+ ___93-[NSPServerClient prewarmTokenCacheForFetcher:desiredCacheSize:allowRetry:completionHandler:]_block_invoke
+ ___block_descriptor_40_e8_32bs_e23_v24?0I8I12"NSError"16ls32l8
+ ___block_descriptor_48_e8_32s40bs_e20_v20?0I8"NSError"12ls32l8s40l8
+ ___block_descriptor_48_e8_32s40bs_e23_v24?0I8I12"NSError"16ls32l8s40l8
+ ___block_descriptor_52_e8_32s40bs_e5_v8?0ls40l8s32l8
+ ___block_descriptor_61_e8_32s40s48bs_e33_v16?0"NSObject<OS_xpc_object>"8ls32l8s40l8s48l8
+ _dispatch_queue_attr_make_with_autorelease_frequency
+ _homepodShouldEagerlyExit
- +[NPUtilities totalDataInKeychainWithIdentifier:]
- GCC_except_table51
- _OBJC_IVAR_$_NSPPrivacyProxyAggregatorService._serviceURL
- _OBJC_IVAR_$_NSPPrivacyProxyAggregatorService._supportedUseCaseIdentifiers
- ___49-[NSPPrivateAccessTokenFetcher prewarmTokenCache]_block_invoke
- ___block_descriptor_40_e8_32s_e28_v24?0"NSData"8"NSError"16ls32l8
- _deviceClassIsHomepod
- _os_variant_has_internal_content
CStrings:
+ "-[NSPPrivateAccessTokenFetcher clearRetryIntervalWithQueue:completionHandler:]"
+ "-[NSPPrivateAccessTokenFetcher getCachedTokenCountWithQueue:completionHandler:]"
+ "-[NSPPrivateAccessTokenFetcher prewarmTokenCacheToSize:withQueue:completionHandler:]"
+ "Clear retry interval got invalid connection, retrying"
+ "Clearing retry interval"
+ "DENOMINATION_TOO_SMALL"
+ "FULFILLED"
+ "Failed to clear retry interval: %@"
+ "Failed to get cached token count: %@"
+ "Failed to prewarm token cache: %@"
+ "Get cached token count got invalid connection, retrying"
+ "Getting cached Private Access Token count"
+ "INSUFFICIENT_VALUE"
+ "INVALID_KEY"
+ "KEY_EXPIRED"
+ "NSPServerErrorRetryAfter"
+ "NSPServerPrivateAccessTokenCacheCount"
+ "NSPServerPrivateAccessTokenDesiredCacheCount"
+ "NSPServerPrivateAccessTokenFetchedCount"
+ "NSPServerTokenFetchOnlyOncePerDay"
+ "Prewarm token cache got invalid connection, retrying"
+ "Prewarming Private Access Token cache to %u tokens"
+ "SERVER_ERROR"
+ "costTokenKeyConfig"
+ "denominationIssuer"
+ "denominationRequests"
+ "entries"
+ "expiringTokenIssuerName"
+ "failed"
+ "privacyPassTokens"
+ "publicKey"
+ "results"
+ "transparencyEntry"
+ "v20@?0I8@\"NSError\"12"
+ "v24@?0I8I12@\"NSError\"16"
```
