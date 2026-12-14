## wifip2pd

> `/usr/libexec/wifip2pd`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__swift5_entry`
- `__TEXT.__cstring`
- `__TEXT.__swift5_types`
- `__TEXT.__swift5_builtin`
- `__TEXT.__swift5_assocty`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift5_protos`
- `__TEXT.__swift5_mpenum`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__got`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`

```diff

-887.9.0.0.0
-  __TEXT.__text: 0x5e74a0
-  __TEXT.__auth_stubs: 0x51d0
+889.6.0.0.0
+  __TEXT.__text: 0x5ead70
+  __TEXT.__auth_stubs: 0x51e0
   __TEXT.__objc_stubs: 0x4740
   __TEXT.__objc_methlist: 0x1bfc
-  __TEXT.__const: 0x40510
-  __TEXT.__swift5_typeref: 0xd389
+  __TEXT.__const: 0x404c0
+  __TEXT.__swift5_typeref: 0xd36d
   __TEXT.__swift5_entry: 0x8
   __TEXT.__cstring: 0xfa2a
-  __TEXT.__oslogstring: 0x227ec
-  __TEXT.__constg_swiftt: 0x1041c
-  __TEXT.__swift5_fieldmd: 0x169f0
+  __TEXT.__oslogstring: 0x22a6c
+  __TEXT.__constg_swiftt: 0x10444
+  __TEXT.__swift5_fieldmd: 0x16a14
   __TEXT.__swift5_types: 0x12e0
   __TEXT.__swift5_builtin: 0x1748
-  __TEXT.__swift5_reflstr: 0x14be9
+  __TEXT.__swift5_reflstr: 0x14c59
   __TEXT.__swift5_assocty: 0x2d78
   __TEXT.__swift5_proto: 0x3074
   __TEXT.__objc_classname: 0x10f7
   __TEXT.__objc_methtype: 0x2347
   __TEXT.__swift5_protos: 0x108
-  __TEXT.__swift5_capture: 0x804c
-  __TEXT.__objc_methname: 0xa3a5
+  __TEXT.__swift5_capture: 0x8164
+  __TEXT.__objc_methname: 0xa3c5
   __TEXT.__swift5_mpenum: 0x1a8
   __TEXT.__swift_as_entry: 0x20c
   __TEXT.__swift_as_ret: 0x174
   __TEXT.__swift_as_cont: 0x608
-  __TEXT.__unwind_info: 0x108a8
-  __TEXT.__eh_frame: 0x1e8cc
-  __DATA_CONST.__const: 0x3a048
+  __TEXT.__unwind_info: 0x108e8
+  __TEXT.__eh_frame: 0x1e8fc
+  __DATA_CONST.__const: 0x3a2c8
   __DATA_CONST.__cfstring: 0x20
   __DATA_CONST.__objc_classlist: 0x1e0
   __DATA_CONST.__objc_protolist: 0x2f0
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x178
-  __DATA_CONST.__auth_got: 0x28f0
+  __DATA_CONST.__auth_got: 0x28f8
   __DATA_CONST.__got: 0x1030
-  __DATA_CONST.__auth_ptr: 0x7950
-  __DATA.__objc_const: 0xacd8
+  __DATA_CONST.__auth_ptr: 0x7948
+  __DATA.__objc_const: 0xad18
   __DATA.__objc_selrefs: 0x16e8
   __DATA.__objc_data: 0x1920
-  __DATA.__data: 0x150a8
+  __DATA.__data: 0x15120
   __DATA.__bss: 0x5e2d0
-  __DATA.__common: 0xba0
+  __DATA.__common: 0xbb0
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreBluetooth.framework/CoreBluetooth
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswift_DarwinFoundation1.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 24977
-  Symbols:   2310
-  CStrings:  5533
+  Functions: 25026
+  Symbols:   2311
+  CStrings:  5542
 
Symbols:
+ _objc_retain_x11
CStrings:
+ "#### Not Terminating datapath %hhu with %s. Referenced by other endpoint."
+ "#### Terminating datapath session %hhu with %s for Responder"
+ "%@: [BLOOM FILTER] FW Config: %s (WatchdogReset)"
+ "%s Terminated. It released its count when the pairing session for: %s was replaced"
+ "%s Terminated. It uses no pairing keys, so leaving the pairing session for: %s"
+ "%s is stopping. Pairing session for: %s is still held by another datapath"
+ "%s was set up with the replaced pairing session for: %s. Terminating it"
+ "00496afe17a789a30360cb81f935c4f7635cb73b9c76e084e877e526c8a0a176"
+ "2ef0664c0817bffbab5b242b9814f0badf90001bc452b60ec9b452c99a0fa9b7"
+ "Cannot create new datapath for %@ to %s[%hhu] because connection mode is %s but no DCEA"
+ "Failed to clear the peer presence table after interface re-creation because %@"
+ "Retaining pairing session to: %s, UsageCount: %ld"
+ "WiFiP2P-889.6 Nov 14 2026 20:11:06"
+ "hasPairingSession"
+ "releasedPairingSession"
+ "{\n  \"0988c44084272df1c044f459967e4df8947595f17f1a531a90f8b4473779047e\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"ASKAdvertiser\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"06101aa91e28b6b3dfb4a807d7643d311e7d43a68e75af59f8d87d9cf3182dda\": {\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"NoConsoleUser\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    }\n  },\n  \"eaadc6056911bb9bc11138203e82f9ec36d8c2274b7b9d7ab66e66678defb554\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"macOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    }\n  },\n  \"98755aa011a61095ee181a5efc4eb3c27bd22fe243142d4871353f6d87253755\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"ASK\",\n        \"DDUI\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"bfd663314acb2824d31b2f923a466ed845405787a5d682ca954042a0ab3c5f2e\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Timeout\": 120,\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    }\n  },\n  \"e288acc790dbee536841bb78fa47da62c64e3728eaf89e24c8bc06b7aa9bd0d8\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"MARS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"5117b15f4ed43e24ebddff29517a58c3038b22ab93b68e298e2f7adb4eff865a\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\"\n      ],\n      \"ClientID\": [\n        \"CLI\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    },\n    \"TDS\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    }\n  },\n  \"806391fe540eebeb97b0c81a78aa29289222b1e8ea379ccda3658caafeca1269\": {\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"visionOS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"visionOS\"\n      ]\n    }\n  },\n  \"a0583b0342a9de1d4cafbe6820f11cd4789f5d97132c7733741532c554fb0900\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ],\n      \"Timeout\": 120\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    }\n  },\n  \"4ed7bc06f5f60ad29f3da6dbbd067b3bfc67149de5b22873231dbcfc7cfcba1e\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Terminus\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    }\n  },\n  \"e3d5de2899195d7f5bdd92c6988fbc5ec7e2d6ae0394eeb8d7ed2725bf5d6038\": {\n    \"Publish\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    }\n  },\n  \"10e1e9128ee20b90f56d10bdd76138884d0aafe900afef3703f966104e831b9f\": {\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"NoConsoleUser\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    }\n  },\n  \"c4bb2c67a7c32b37ea1d42b1b1aeafeb307175e5eaacad6c3c62bb817e1b1792\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"Migration\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  }\n}"
+ "{\n  \"WiFiAwareAllowedBundleIds\": {\n    \"8abf3391b96f30df5f2fe9e096e74d5aaefa0aab6028aee9e502a531f7974d95\": {\n      \"WiFiAwareServices\": {\n        \"a1eaa88a50819a7f3e4e553db26f7d4dc7071e720cd7c72e1eb0642129d2ac4e\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"ce327a4e9332a36cad31b802c6f4b43c95e68fc96310c4050af7e4e782e444ba\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"c2ab66e91657f462d69a74b48c08bd2d9a33b475a8c94e513f3f46fda228ddf3\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"b85a51aaa1db31e4f435918372de533ca86c261e3de08370ec412b310a622605\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"3ef06c4853f0b713d5a33e8bd7104ed3b1c267e1382d1bbcd45699c3699f1ab5\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"5b95df476faec2c0ccf3e364ae38b97ef076223d1d58cba92d7b3f6a3e002d05\": {\n          \"Subscribable\": {},\n          \"Publishable\": {}\n        },\n        \"fcbc46cbae42f895ef7016b08beb4d32f69e13968e98ce4858bd9747175a7298\": {\n          \"Subscribable\": {},\n          \"Publishable\": {}\n        },\n        \"9a4b4fad6db14e07a7f2094ecc23f9d602d479cf9e57decd9bcc2d7944229e4a\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"f9703d58510df734da1e22b8245e4921e4342b34a8987dbf46ea80799bd87814\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"f909642b2f89e7c4cec521c71e7be3321cab629a38c790831906ae41d1401365\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"5d4cb45fb15345e645ca02c3f261de74dea98e07476fd22de0667c526ed259f2\": {\n      \"WiFiAwareServices\": {\n        \"850c0a5efc33d9533bc2505061d89bae277bdbcc10bfdf9a06d418a278693c88\": {\n          \"Publishable\": {}\n        }\n      }\n    },\n    \"49a46caf53cf647ba8574768f9256e6e98755b4fab65066b57a605610a080645\": {\n      \"WiFiAwareServices\": {\n        \"8c107d8b2e76890dd9494ec21957cdc52030f547ea86ada7bd28b080da3fa17d\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"087903e79c3348a16d20459fc3f6aa3c3afbb1c8f28b6141982ba88b55ef1c52\": {\n      \"WiFiAwareServices\": {\n        \"234d83eda2fcde68a5fdabae1c207fba3db4d9db988ada79d6739945c1038881\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"eccc23119cd3abd56e565c9db128657dbbace002ed1cedb7d912335803b1cf0b\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"7f52ee37f2a570b519a3b40927291bc72e453ff72dfc9ee9bdf6bba4eb9a1645\": {\n      \"WiFiAwareServices\": {\n        \"850c0a5efc33d9533bc2505061d89bae277bdbcc10bfdf9a06d418a278693c88\": {\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"1f9ac2e36e18d48297918fd9cf02e7a36e6feb25399147a2206f071a480c84d4\": {\n      \"WiFiAwareServices\": {\n        \"8c107d8b2e76890dd9494ec21957cdc52030f547ea86ada7bd28b080da3fa17d\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    }\n  }\n}"
- "#### Not Terminating datapath %hhu. Referenced by other endpoint."
- "#### Terminating datapath session %hhu for Responder"
- "39560fb64ab1823caabcb302e047e336192172f1433a3c04366bcce83e7fac0c"
- "4688814b00b466eed6007c60019ef308af473cc0b53b915a7c6ec4141d75d9f7"
- "WiFiP2P-887.9 Oct 08 2026 00:10:25"
- "datapathType"
- "{\n  \"1eb7fed92efef1591ffc3b0637ac07172f2656f0a4e03dec82d3db2ea0640b1a\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"ASKAdvertiser\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"77970d61377215093dbf9e177ccbb6e8159dd020da675f134303d7cda4a5552b\": {\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"NoConsoleUser\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    }\n  },\n  \"efcedd6cc47f00088bd08dcb5337f91d51a0398fc20aeb3dd684054448504928\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"macOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    }\n  },\n  \"19647773753a9d89b325915d23398f050b26b01d76fc175a97c884d13833000a\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"ASK\",\n        \"DDUI\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"f505a59fa1b99a40889373d89698865450ba8c32b8f0839a7b7b5ecc94523cb5\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Timeout\": 120,\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"tvOS\"\n      ]\n    }\n  },\n  \"eafb577cb967c4e68ea11e5285bb50dee2dbe29c84bfd95cea3e6ad6c67b0710\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"MARS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  },\n  \"d41654545b3306ac74889d0716a0f9b001fa46b2599e69e446d193f8f4c2e9d4\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\"\n      ],\n      \"ClientID\": [\n        \"CLI\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    },\n    \"TDS\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\",\n        \"tvOS\",\n        \"visionOS\",\n        \"watchOS\"\n      ]\n    }\n  },\n  \"53defc80096c7800a883df4a15c606deba6f968d0f649e8d4b154d08a5ef44a3\": {\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"visionOS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"visionOS\"\n      ]\n    }\n  },\n  \"9b33c6812b9b8045b6f593755fc816d359c1d411c2dabee3e534d081cbffe249\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Airplay\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ],\n      \"Timeout\": 120\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    }\n  },\n  \"ab3a7040828e3850b216a2a6c0d02095ecc483f8ba7df2d2c23317f3d5db269a\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ],\n      \"ClientID\": [\n        \"Terminus\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"tvOS\"\n      ]\n    }\n  },\n  \"967bf1bd98570fbb7d4f4d791dc9baa737e7b310ba6ecbf1417df19df0d10b90\": {\n    \"Publish\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"macOS\"\n      ]\n    }\n  },\n  \"e960724cd4eef6411ee04b30c0d9f6bb7d6c844c9c87c00fcb5748c36f6c3cbd\": {\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"NoConsoleUser\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\",\n        \"macOS\"\n      ]\n    }\n  },\n  \"271173fdb4aaecfcb459455cf2363d64a25d6ddce8222d79c5e2b99b5842d540\": {\n    \"Pairing\": {\n      \"Platforms\": [\n        \"iOS\"\n      ],\n      \"ClientID\": [\n        \"Migration\"\n      ]\n    },\n    \"Datapath\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Publish\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    },\n    \"Subscribe\": {\n      \"Platforms\": [\n        \"iOS\"\n      ]\n    }\n  }\n}"
- "{\n  \"WiFiAwareAllowedBundleIds\": {\n    \"3235ae7cf5a88344be687a44b789d56d69419c4f79fe1997f0a7497dd75669e5\": {\n      \"WiFiAwareServices\": {\n        \"8a4f65707e2a877535b92981e38ad25ff95a43b2119dec0f076ee648c37f01ad\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"90f205c543dde484824dde4d8b5cd5870abeb2b980f6ee11c0fc0da73e35440a\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"cc565060e7df70f664598d784ebf6219bddd6aa7c7b2fc60c4cddb8da3c23eca\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"e4d475602038a850b53089c269d7b55528261dc4dc0e138015b9cc7a35e343eb\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"d3d92a6cdd1a9af8c167c1b2d6a2416dec0afb70fb1a2cfac1e128b09b1824fe\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"95cfba45ac6220837118454b05635ac4afa9a2e37e34dc27d839802e59f87689\": {\n          \"Subscribable\": {},\n          \"Publishable\": {}\n        },\n        \"e05cb98d2188c447de56832bf94b1e5cefb93d28a23904d6ffe57e88dd6a5c98\": {\n          \"Subscribable\": {},\n          \"Publishable\": {}\n        },\n        \"ce39a3132b244feaef11b605fc4a31b4a809d31ce7eb1a495a9286d6e8c574d0\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"276ead32d494faab608a3d8dcbccf6afc58901d84064ff4098bd3a7bbac943d7\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"f29119d4688cd27df97ec0741f72652c8caa5f8efbc59851d87949ac8b51b6c5\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"b201198f6c51ce6e5532c9fc5737327eb6d90ca706770090718794f4fdcc5fb7\": {\n      \"WiFiAwareServices\": {\n        \"b06d70ec7f9a72ac29bcfb811950d3f5b2825e2c957ec8024202b88ceee1f3e7\": {\n          \"Publishable\": {}\n        }\n      }\n    },\n    \"1c267ac69ae67a5a8e610321eb6c56871260848762d2ff6ce59e0f8286503a9d\": {\n      \"WiFiAwareServices\": {\n        \"f8226b66f4994c02f8bf11c6b9e24dd322813596838951bd7c4de6cc4ba03b4f\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"a42573134b9ef4d2fc28a1dd075db80fd42d563c68414c00f45a6f924c31f4c7\": {\n      \"WiFiAwareServices\": {\n        \"ef6aec73f14fb72a6831acee28e557e40ed14ae26c017d352b6fa73088df2185\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        },\n        \"6370317363a3f87cea4ada93220125ade59ac1dd8787c0bf5b038fa4dcceabc1\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"a6d34a7dfde9f38254b1c904c31d8b2513e8e14f1f60c0506f00b16b4f6becb0\": {\n      \"WiFiAwareServices\": {\n        \"b06d70ec7f9a72ac29bcfb811950d3f5b2825e2c957ec8024202b88ceee1f3e7\": {\n          \"Subscribable\": {}\n        }\n      }\n    },\n    \"438999a063de6b6e5c80ee485b1f4762b6dbd1e529f16895e40773725eb7fdc2\": {\n      \"WiFiAwareServices\": {\n        \"f8226b66f4994c02f8bf11c6b9e24dd322813596838951bd7c4de6cc4ba03b4f\": {\n          \"Publishable\": {},\n          \"Subscribable\": {}\n        }\n      }\n    }\n  }\n}"
```
