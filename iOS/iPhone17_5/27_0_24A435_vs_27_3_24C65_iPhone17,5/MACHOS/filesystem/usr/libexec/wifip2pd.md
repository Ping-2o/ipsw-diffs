## wifip2pd

> `/usr/libexec/wifip2pd`

### Sections with Same Size but Changed Content

- `__TEXT.__swift5_entry`
- `__TEXT.__swift5_types`
- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_protos`
- `__TEXT.__swift5_mpenum`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__got`
- `__DATA.__objc_data`

```diff

-885.85.4.1.0
-  __TEXT.__text: 0x5e52f8
-  __TEXT.__auth_stubs: 0x5240
-  __TEXT.__objc_stubs: 0x4720
-  __TEXT.__objc_methlist: 0x1bf4
-  __TEXT.__const: 0x404b0
-  __TEXT.__swift5_typeref: 0xd367
+889.6.0.0.0
+  __TEXT.__text: 0x5ead70
+  __TEXT.__auth_stubs: 0x51e0
+  __TEXT.__objc_stubs: 0x4740
+  __TEXT.__objc_methlist: 0x1bfc
+  __TEXT.__const: 0x404c0
+  __TEXT.__swift5_typeref: 0xd36d
   __TEXT.__swift5_entry: 0x8
-  __TEXT.__cstring: 0xfa28
-  __TEXT.__oslogstring: 0x226bc
-  __TEXT.__constg_swiftt: 0x103f4
-  __TEXT.__swift5_fieldmd: 0x169d8
+  __TEXT.__cstring: 0xfa2a
+  __TEXT.__oslogstring: 0x22a6c
+  __TEXT.__constg_swiftt: 0x10444
+  __TEXT.__swift5_fieldmd: 0x16a14
   __TEXT.__swift5_types: 0x12e0
   __TEXT.__swift5_builtin: 0x1748
-  __TEXT.__swift5_reflstr: 0x14bd9
+  __TEXT.__swift5_reflstr: 0x14c59
   __TEXT.__swift5_assocty: 0x2d78
   __TEXT.__swift5_proto: 0x3074
   __TEXT.__objc_classname: 0x10f7
   __TEXT.__objc_methtype: 0x2347
   __TEXT.__swift5_protos: 0x108
-  __TEXT.__swift5_capture: 0x7fc8
-  __TEXT.__objc_methname: 0xa305
+  __TEXT.__swift5_capture: 0x8164
+  __TEXT.__objc_methname: 0xa3c5
   __TEXT.__swift5_mpenum: 0x1a8
-  __TEXT.__swift_as_entry: 0x204
-  __TEXT.__swift_as_ret: 0x168
-  __TEXT.__swift_as_cont: 0x5f4
-  __TEXT.__unwind_info: 0x107e8
-  __TEXT.__eh_frame: 0x1e664
-  __DATA_CONST.__const: 0x39f28
+  __TEXT.__swift_as_entry: 0x20c
+  __TEXT.__swift_as_ret: 0x174
+  __TEXT.__swift_as_cont: 0x608
+  __TEXT.__unwind_info: 0x108e8
+  __TEXT.__eh_frame: 0x1e8fc
+  __DATA_CONST.__const: 0x3a2c8
   __DATA_CONST.__cfstring: 0x20
   __DATA_CONST.__objc_classlist: 0x1e0
   __DATA_CONST.__objc_protolist: 0x2f0
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x178
-  __DATA_CONST.__auth_got: 0x2928
+  __DATA_CONST.__auth_got: 0x28f8
   __DATA_CONST.__got: 0x1030
-  __DATA_CONST.__auth_ptr: 0x7950
-  __DATA.__objc_const: 0xac90
-  __DATA.__objc_selrefs: 0x16e0
+  __DATA_CONST.__auth_ptr: 0x7948
+  __DATA.__objc_const: 0xad18
+  __DATA.__objc_selrefs: 0x16e8
   __DATA.__objc_data: 0x1920
-  __DATA.__data: 0x15068
+  __DATA.__data: 0x15120
   __DATA.__bss: 0x5e2d0
-  __DATA.__common: 0xb88
+  __DATA.__common: 0xbb0
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_DarwinFoundation1.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 24922
-  Symbols:   2319
-  CStrings:  5523
+  Functions: 25026
+  Symbols:   2311
+  CStrings:  5542
 
Symbols:
+ _$s10Foundation4DateV2leoiySbAC_ACtFZ
+ _$s7Network10NWEndpointO20customMetadataForKey3key10Foundation4DataVSgSS_tF
+ _$s7Network10NWEndpointO23setCustomMetadataForKey3key8metadataySS_10Foundation4DataVSgtF
+ _objc_retain_x11
- _$s7Network10NWEndpointO9txtRecordAA11NWTXTRecordVSgvg
- _$s7Network11NWTXTRecordV5EntryO4data10Foundation4DataVSgvg
- _$s7Network11NWTXTRecordV5EntryOMa
- _$s7Network11NWTXTRecordV5EntryOMn
- _$s7Network11NWTXTRecordV8getEntry3forAC0D0OSgSS_tF
- _$s7Network11NWTXTRecordVMa
- _$s7Network11NWTXTRecordVMn
- _nw_endpoint_copy_txt_record
- _nw_endpoint_set_txt_record
- _nw_txt_record_create_dictionary
- _nw_txt_record_remove_key
- _nw_txt_record_set_key
CStrings:
+ "#### Not Terminating datapath %hhu with %s. Referenced by other endpoint."
+ "#### Terminating datapath session %hhu with %s for Responder"
+ "%@: [BLOOM FILTER] FW Config: %s (WatchdogReset)"
+ "%s APPLE80211_M_DRIVER_AVAILABLE available: %d reason: %d"
+ "%s APPLE80211_M_DRIVER_AVAILABLE with powerOn false"
+ "%s Terminated. It released its count when the pairing session for: %s was replaced"
+ "%s Terminated. It uses no pairing keys, so leaving the pairing session for: %s"
+ "%s is stopping. Pairing session for: %s is still held by another datapath"
+ "%s was set up with the replaced pairing session for: %s. Terminating it"
+ "00496afe17a789a30360cb81f935c4f7635cb73b9c76e084e877e526c8a0a176"
+ "2ef0664c0817bffbab5b242b9814f0badf90001bc452b60ec9b452c99a0fa9b7"
+ "AWDL did wake"
+ "AWDL interface was re-created (system awake: %{bool}d)"
+ "AWDL will sleep"
+ "Cannot create new datapath for %@ to %s[%hhu] because connection mode is %s but no DCEA"
+ "Failed to clear the peer presence table after interface re-creation because %@"
+ "Infra did wake"
+ "Infra will sleep"
+ "NAN interface was re-created (system awake: %{bool}d)"
+ "Retaining pairing session to: %s, UsageCount: %ld"
+ "Stamping system wake time during interface recovery (missed didWake)"
+ "WiFiP2P-889.6 Nov 14 2026 20:11:06"
+ "_inFlightDPSetupCount"
+ "com.apple.tvairplayd"
+ "dynamicSDB clearing switch on termination (%s)"
+ "hasPairingSession"
+ "releasedPairingSession"
+ "updatedNANDPInProgress:"
+ "{\n  \"0988c44084272df1c044f459967e4df8947595f17f1a531a90f8b4473779047e\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"ASKAdvertiser\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"06101aa91e28b6b3dfb4a807d7643d311e7d43a68e75af59f8d87d9cf3182dda\": {\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"NoConsoleUser\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    }\n  },\n  \"eaadc6056911bb9bc11138203e82f9ec36d8c2274b7b9d7ab66e66678defb554\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"macOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    }\n  },\n  \"98755aa011a61095ee181a5efc4eb3c27bd22fe243142d4871353f6d87253755\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"ASK\",\n        \"DDUI\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"bfd663314acb2824d31b2f923a466ed845405787a5d682ca954042a0ab3c5f2e\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Timeout\": 120,\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    }\n  },\n  \"e288acc790dbee536841bb78fa47da62c64e3728eaf89e24c8bc06b7aa9bd0d8\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"MARS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"5117b15f4ed43e24ebddff29517a58c3038b22ab93b68e298e2f7adb4eff865a\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\"\n      ],\n      \"ClientID\": [\n        \"CLI\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    },\n    \"TDS\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    }\n  },\n  \"806391fe540eebeb97b0c81a78aa29289222b1e8ea379ccda3658caafeca1269\": {\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"visionOS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"visionOS\"\n      ]\n    }\n  },\n  \"a0583b0342a9de1d4cafbe6820f11cd4789f5d97132c7733741532c554fb0900\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ],\n      \"Timeout\": 120\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    }\n  },\n  \"4ed7bc06f5f60ad29f3da6dbbd067b3bfc67149de5b22873231dbcfc7cfcba1e\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Terminus\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    }\n  },\n  \"e3d5de2899195d7f5bdd92c6988fbc5ec7e2d6ae0394eeb8d7ed2725bf5d6038\": {\n    \"Publish\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    }\n  },\n  \"10e1e9128ee20b90f56d10bdd76138884d0aafe900afef3703f966104e831b9f\": {\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"NoConsoleUser\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    }\n  },\n  \"c4bb2c67a7c32b37ea1d42b1b1aeafeb307175e5eaacad6c3c62bb817e1b1792\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"Migration\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  }\n}"
+ "{\n  \"WiFiAwareAllowedBundleIds\": {\n    \"8abf3391b96f30df5f2fe9e096e74d5aaefa0aab6028aee9e502a531f7974d95\": {\n      \"WiFiAwareServices\": {\n        \"a1eaa88a50819a7f3e4e553db26f7d4dc7071e720cd7c72e1eb0642129d2ac4e\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"ce327a4e9332a36cad31b802c6f4b43c95e68fc96310c4050af7e4e782e444ba\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"c2ab66e91657f462d69a74b48c08bd2d9a33b475a8c94e513f3f46fda228ddf3\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"b85a51aaa1db31e4f435918372de533ca86c261e3de08370ec412b310a622605\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"3ef06c4853f0b713d5a33e8bd7104ed3b1c267e1382d1bbcd45699c3699f1ab5\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"5b95df476faec2c0ccf3e364ae38b97ef076223d1d58cba92d7b3f6a3e002d05\": {\n          \"Subscribable\": {},\n          \"Publishable\": {}\n        },\n        \"fcbc46cbae42f895ef7016b08beb4d32f69e13968e98ce4858bd9747175a7298\": {\n          \"Subscribable\": {},\n          \"Publishable\": {}\n        },\n        \"9a4b4fad6db14e07a7f2094ecc23f9d602d479cf9e57decd9bcc2d7944229e4a\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"f9703d58510df734da1e22b8245e4921e4342b34a8987dbf46ea80799bd87814\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"f909642b2f89e7c4cec521c71e7be3321cab629a38c790831906ae41d1401365\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"5d4cb45fb15345e645ca02c3f261de74dea98e07476fd22de0667c526ed259f2\": {\n      \"WiFiAwareServices\": {\n        \"850c0a5efc33d9533bc2505061d89bae277bdbcc10bfdf9a06d418a278693c88\": {\n          \"Publishable\": {}\n        }\n      }\n    },\n    \"49a46caf53cf647ba8574768f9256e6e98755b4fab65066b57a605610a080645\": {\n      \"WiFiAwareServices\": {\n        \"8c107d8b2e76890dd9494ec21957cdc52030f547ea86ada7bd28b080da3fa17d\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"087903e79c3348a16d20459fc3f6aa3c3afbb1c8f28b6141982ba88b55ef1c52\": {\n      \"WiFiAwareServices\": {\n        \"234d83eda2fcde68a5fdabae1c207fba3db4d9db988ada79d6739945c1038881\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"eccc23119cd3abd56e565c9db128657dbbace002ed1cedb7d912335803b1cf0b\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"7f52ee37f2a570b519a3b40927291bc72e453ff72dfc9ee9bdf6bba4eb9a1645\": {\n      \"WiFiAwareServices\": {\n        \"850c0a5efc33d9533bc2505061d89bae277bdbcc10bfdf9a06d418a278693c88\": {\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"1f9ac2e36e18d48297918fd9cf02e7a36e6feb25399147a2206f071a480c84d4\": {\n      \"WiFiAwareServices\": {\n        \"8c107d8b2e76890dd9494ec21957cdc52030f547ea86ada7bd28b080da3fa17d\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    }\n  }\n}"
+ "ℹ️ No %s configured for %s policy: %s"
- "#### Not Terminating datapath %hhu. Referenced by other endpoint."
- "#### Terminating datapath session %hhu for Responder"
- "Driver interface was re-created"
- "RSSI: %s"
- "WiFiP2P-885.85.4.1 Aug 27 2026 21:08:49"
- "beb5bbeacae2e7601fa040dd9533a422302764311bcbdf65e7c66b172785757d"
- "datapathType"
- "fe7dcb203b592cc5872ac0f998060beb426c6927743ec23ea1e6201863b9961b"
- "nan_event: %s APPLE80211_M_DRIVER_AVAILABLE with powerOn false %d"
- "setTXTRecordEntry failed: NWEndpoint(nw) returned nil, endpoint may be in inconsistent state"
- "{\n  \"30557c6e7d6cf96b8d236eba792a41ea9824398b0965a9615e35ea4cebc4a926\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"ASKAdvertiser\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"05e60f71a139a2dd80171a7c6289808f3433c41e5779920bc693c239e8e8fcae\": {\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"NoConsoleUser\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    }\n  },\n  \"e930356c2f84aec85f7e064c6dc9194b16478638f2157e580a62ad61ca8a044d\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"macOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    }\n  },\n  \"3e8f97a723069257b34e53f215443de41e5b1fafb1ad0677d365599df8898642\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"ASK\",\n        \"DDUI\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"2007eadae2b184fe1498292dec7f1e8b6fc58d7ef92f9d2f6d90adce6dfb446c\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    }\n  },\n  \"5628131db0c7c2ca728d5275c2f240f7332205d5fe8c5f5b4a27481ed8c5fee1\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"MARS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"8c76e9951ff605e6d06ce8ad5d5b1b5700d20b458d7b54df085ff4af04cdf317\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\"\n      ],\n      \"ClientID\": [\n        \"CLI\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    },\n    \"TDS\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    }\n  },\n  \"a0bd0080d9c90fb41fd17fb5734f056c7c961df09585473dd0ad741e17de06e7\": {\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"visionOS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"visionOS\"\n      ]\n    }\n  },\n  \"b107e2995d237e9825553d2655ac91b14e59834889c861f8942cec587884ea14\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    }\n  },\n  \"4653c2953c09a1e3ced716d24f2ff1fd98108e01c9ceff62ed89794368bba6dd\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Terminus\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    }\n  },\n  \"91750c183840feccadc8631af9bb369bf373adb5018455b83aff344c2de8d64a\": {\n    \"Publish\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    }\n  },\n  \"c0ab2d6af3ce00a81bdf2ddf9c52395be545f9821bbd9da05728600d5bc84cfb\": {\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"NoConsoleUser\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    }\n  },\n  \"037e2b6247d9d454b722ffd7e27c2260f5d3672cdc5a379232b773fd08e49832\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"Migration\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  }\n}"
- "{\n  \"WiFiAwareAllowedBundleIds\": {\n    \"91cd7759915509232e360cabca7633ec07404e3acbdcf7272dd491728a7a4c53\": {\n      \"WiFiAwareServices\": {\n        \"7bc973d56a6128c53ac46608f0119b5193dc9b9a736d2d6a4f19a8a592b289a3\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"1e3785289da5bac9433690cc3f42418b64b1eae2549f6dd5b6362f386f8038fb\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"c0eb541285f9fd5a20ce557ce7130b003bd22116269bd3169cce987503cfcadf\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"bfce27b6c360a2630e2cd6ce15c052ed9b524841e0c5a33a9124d76867ad432d\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"d0b9cfe0dd0e127951acdabb0ee09f39f905723e443193c145d0ef4e72b7794f\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"e4f76cd9471bfba826a1c17a1148f362cdb6964632e3695d0029145d992b0fca\": {\n          \"Subscribable\": {},\n          \"Publishable\": {}\n        },\n        \"4674896810b15317e0714bea6e27f639c2973eb8aa99d4bf83c78149be4f57fa\": {\n          \"Subscribable\": {},\n          \"Publishable\": {}\n        },\n        \"7c09f3555e6a0c9dc08d2a2d3d552110e8503447e7ad06721f129cdb050a80a6\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"accc36d0c81e2c4f525bcddfc7e054c3286f08a304eae788f7d7b0543538468e\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"f0f532056abb4671d9529b19ae1d8cff750fd24727266f3038ae38d838c6da57\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"7e1248ac7fde9a19e4bf15e463692bbc6e27b77608e3a471e71b27235a65bf14\": {\n      \"WiFiAwareServices\": {\n        \"b89fdeb29bdc8ed1e834d7bb68236b525844c287b75e28b3257f99dcd1481477\": {\n          \"Publishable\": {}\n        }\n      }\n    },\n    \"48168a2d359ee71366067cfbef0ddc49a74bf19dbd3b981cf4874e366b44b4f7\": {\n      \"WiFiAwareServices\": {\n        \"0294779b5c45ef9017eff9d1ef58ca653dbf6a7ca340bd8a187f11af5b7c37d7\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"1e6582ec9d8b5145fbdc5f17abb3d29e0ec3925c7e4b6cdb040a398c9c09857a\": {\n      \"WiFiAwareServices\": {\n        \"a06d76c07f876c47e682b26939470e8c6986a35467f8c2926c974499e3bd49a0\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"e6ce45eab98c54bd750cee762541a20c82d79ab74844f07d1185b9c6186a8c9d\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"74385c22de75055333d5348e47da8a8db1ac467d2d084f401769bc1dd09d35fa\": {\n      \"WiFiAwareServices\": {\n        \"b89fdeb29bdc8ed1e834d7bb68236b525844c287b75e28b3257f99dcd1481477\": {\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"b5802bb529b7638fcba73528ac348ffe986f15ef851c397d79db0bac21b12982\": {\n      \"WiFiAwareServices\": {\n        \"0294779b5c45ef9017eff9d1ef58ca653dbf6a7ca340bd8a187f11af5b7c37d7\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    }\n  }\n}"
```
