## Intents

> `/System/Library/Frameworks/Intents.framework/Intents`

```diff

-4016.1.16.0.0
-  __TEXT.__text: 0x46161c
-  __TEXT.__objc_methlist: 0x78cb4
+4016.2.11.0.0
+  __TEXT.__text: 0x463f34
+  __TEXT.__objc_methlist: 0x78eac
   __TEXT.__const: 0x1d80
   __TEXT.__dlopen_cstrs: 0xce9
-  __TEXT.__gcc_except_tab: 0x21c4
-  __TEXT.__cstring: 0x47cf6
-  __TEXT.__oslogstring: 0x657d
+  __TEXT.__gcc_except_tab: 0x221c
+  __TEXT.__cstring: 0x48180
+  __TEXT.__oslogstring: 0x6add
   __TEXT.__ustring: 0x512
-  __TEXT.__unwind_info: 0x11a90
+  __TEXT.__unwind_info: 0x11b58
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xb870
-  __DATA_CONST.__objc_classlist: 0x2930
+  __DATA_CONST.__const: 0xb988
+  __DATA_CONST.__objc_classlist: 0x2948
   __DATA_CONST.__objc_catlist: 0x100
-  __DATA_CONST.__objc_protolist: 0x1938
+  __DATA_CONST.__objc_protolist: 0x1948
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__weak_got: 0x8
-  __DATA_CONST.__objc_selrefs: 0x154f8
-  __DATA_CONST.__objc_protorefs: 0x90
-  __DATA_CONST.__objc_superrefs: 0x1398
+  __DATA_CONST.__objc_selrefs: 0x15618
+  __DATA_CONST.__objc_protorefs: 0x98
+  __DATA_CONST.__objc_superrefs: 0x13a8
   __DATA_CONST.__objc_arraydata: 0xc820
-  __DATA_CONST.__got: 0x28d8
-  __AUTH_CONST.__const: 0x17e0
-  __AUTH_CONST.__cfstring: 0x42ac0
-  __AUTH_CONST.__objc_const: 0xb4578
+  __DATA_CONST.__got: 0x2930
+  __AUTH_CONST.__const: 0x1820
+  __AUTH_CONST.__cfstring: 0x42c20
+  __AUTH_CONST.__objc_const: 0xb49b8
   __AUTH_CONST.__weak_auth_got: 0x10
   __AUTH_CONST.__objc_intobj: 0x828
   __AUTH_CONST.__objc_doubleobj: 0x20
   __AUTH_CONST.__objc_arrayobj: 0x4dd0
   __AUTH_CONST.__objc_dictobj: 0x3b60
-  __AUTH_CONST.__auth_got: 0x868
-  __AUTH.__objc_data: 0x15388
-  __DATA.__objc_ivar: 0x3d5c
-  __DATA.__data: 0x12f38
-  __DATA.__bss: 0xd68
+  __AUTH_CONST.__auth_got: 0x870
+  __AUTH.__objc_data: 0x15478
+  __DATA.__objc_ivar: 0x3d70
+  __DATA.__data: 0x12ff8
+  __DATA.__bss: 0xd88
   __DATA.__common: 0x8
   __DATA_DIRTY.__objc_data: 0x4858
   __DATA_DIRTY.__bss: 0x1a0

   - /usr/lib/libc++.1.dylib
   - /usr/lib/libmis.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 30724
-  Symbols:   51870
-  CStrings:  9726
+  Functions: 30783
+  Symbols:   51992
+  CStrings:  9770
 
Symbols:
+ +[INIntentDeliveryEnvelope supportsBSXPCSecureCoding]
+ +[INIntentDeliveryListener sharedListener]
+ +[INIntentDeliveryRequest supportsBSXPCSecureCoding]
+ -[INAppIntentDeliverer _completeWithArchivedResponse:error:]
+ -[INAppIntentDeliverer _handleLaunchActionResponse:archivedForwardingAction:]
+ -[INAppIntentDeliverer _handshakeLaunchAction]
+ -[INAppIntentDeliverer _launchAction]
+ -[INAppIntentDeliverer deliveryConnection]
+ -[INAppIntentDeliverer setDeliveryConnection:]
+ -[INAppIntentDispatcher _dispatchIntentForwardingAction:auditToken:completionHandler:]
+ -[INAppIntentDispatcher dispatchIntentForwardingAction:verifiedPeerAuditToken:completionHandler:]
+ -[INAppResolver _resolvedAppMatchingDescriptor:options:]
+ -[INAppResolver cachedStrictMatchingResults]
+ -[INAppResolver resolvedAppMatchingDescriptor:options:]
+ -[INAppResolverOptions requireStrictMatching]
+ -[INIntentDeliveryEnvelope .cxx_destruct]
+ -[INIntentDeliveryEnvelope encodeWithBSXPCCoder:]
+ -[INIntentDeliveryEnvelope initWithBSXPCCoder:]
+ -[INIntentDeliveryEnvelope initWithListenerEndpoint:]
+ -[INIntentDeliveryEnvelope listenerEndpoint]
+ -[INIntentDeliveryListener .cxx_destruct]
+ -[INIntentDeliveryListener _init]
+ -[INIntentDeliveryListener deliverArchivedForwardingAction:endpoint:reply:]
+ -[INIntentDeliveryListener envelope]
+ -[INIntentDeliveryListener executionHandler]
+ -[INIntentDeliveryListener listener:shouldAcceptNewConnection:]
+ -[INIntentDeliveryListener listener]
+ -[INIntentDeliveryListener setExecutionHandler:]
+ -[INIntentDeliveryRequest encodeWithBSXPCCoder:]
+ -[INIntentDeliveryRequest initWithBSXPCCoder:]
+ -[INStartSendingUpdatesForwardingAction _updateObserverEndpoint:]
+ -[INStartSendingUpdatesForwardingAction setEndpoint:]
+ -[NSUserActivity(IntentsAdditions) _setInteraction:donate:intentResponseSenderAuditTokenData:]
+ -[NSUserActivity(IntentsAdditions) _setInteraction:donate:issueSandboxExtensionsForIntentResponse:]
+ GCC_except_table10013
+ GCC_except_table10201
+ GCC_except_table10211
+ GCC_except_table10213
+ GCC_except_table10218
+ GCC_except_table10283
+ GCC_except_table10290
+ GCC_except_table10843
+ GCC_except_table10968
+ GCC_except_table10972
+ GCC_except_table11085
+ GCC_except_table11198
+ GCC_except_table11225
+ GCC_except_table11226
+ GCC_except_table11449
+ GCC_except_table11891
+ GCC_except_table12181
+ GCC_except_table1231
+ GCC_except_table12624
+ GCC_except_table12631
+ GCC_except_table12634
+ GCC_except_table12642
+ GCC_except_table12663
+ GCC_except_table1281
+ GCC_except_table13268
+ GCC_except_table1337
+ GCC_except_table1356
+ GCC_except_table1366
+ GCC_except_table13807
+ GCC_except_table13847
+ GCC_except_table13851
+ GCC_except_table14096
+ GCC_except_table14623
+ GCC_except_table15303
+ GCC_except_table15307
+ GCC_except_table1632
+ GCC_except_table16447
+ GCC_except_table16550
+ GCC_except_table16558
+ GCC_except_table16559
+ GCC_except_table16862
+ GCC_except_table18508
+ GCC_except_table19163
+ GCC_except_table19333
+ GCC_except_table19360
+ GCC_except_table19925
+ GCC_except_table19927
+ GCC_except_table19930
+ GCC_except_table20009
+ GCC_except_table21010
+ GCC_except_table21105
+ GCC_except_table21327
+ GCC_except_table22397
+ GCC_except_table22400
+ GCC_except_table22403
+ GCC_except_table23018
+ GCC_except_table23035
+ GCC_except_table23752
+ GCC_except_table25228
+ GCC_except_table2523
+ GCC_except_table25240
+ GCC_except_table2557
+ GCC_except_table27111
+ GCC_except_table27114
+ GCC_except_table27115
+ GCC_except_table27116
+ GCC_except_table27117
+ GCC_except_table2817
+ GCC_except_table2818
+ GCC_except_table28809
+ GCC_except_table28811
+ GCC_except_table28813
+ GCC_except_table28821
+ GCC_except_table28823
+ GCC_except_table28832
+ GCC_except_table2900
+ GCC_except_table2936
+ GCC_except_table2968
+ GCC_except_table29880
+ GCC_except_table29888
+ GCC_except_table29889
+ GCC_except_table29893
+ GCC_except_table29894
+ GCC_except_table29895
+ GCC_except_table29896
+ GCC_except_table29898
+ GCC_except_table29902
+ GCC_except_table29904
+ GCC_except_table29905
+ GCC_except_table29906
+ GCC_except_table29907
+ GCC_except_table29909
+ GCC_except_table30098
+ GCC_except_table3188
+ GCC_except_table3191
+ GCC_except_table3199
+ GCC_except_table3212
+ GCC_except_table4097
+ GCC_except_table4099
+ GCC_except_table4196
+ GCC_except_table4200
+ GCC_except_table4207
+ GCC_except_table4209
+ GCC_except_table4222
+ GCC_except_table4435
+ GCC_except_table5411
+ GCC_except_table5412
+ GCC_except_table5469
+ GCC_except_table5629
+ GCC_except_table5632
+ GCC_except_table5636
+ GCC_except_table5638
+ GCC_except_table5875
+ GCC_except_table5884
+ GCC_except_table6432
+ GCC_except_table6434
+ GCC_except_table6466
+ GCC_except_table6467
+ GCC_except_table6468
+ GCC_except_table6469
+ GCC_except_table6503
+ GCC_except_table7064
+ GCC_except_table7149
+ GCC_except_table7150
+ GCC_except_table7871
+ GCC_except_table8137
+ GCC_except_table8484
+ GCC_except_table8488
+ GCC_except_table8743
+ GCC_except_table8750
+ GCC_except_table9424
+ GCC_except_table9625
+ GCC_except_table9636
+ GCC_except_table9637
+ _BSActionErrorDomain
+ _INAppResolverOptionsRequireStrictMatchingKey
+ _INBundleIdentifiersAreLikelyVariants
+ _INIntentDeliveryEntitlement
+ _INIntentDeliveryEnvelopeInActionInfo
+ _INIntentDeliveryGetMode
+ _INIntentDeliveryModeForFlags
+ _INIntentDeliveryModeOverrideForTesting
+ _INIntentDeliveryObjectOfClassInActionInfo
+ _INIntentDeliveryPeerEntitlementOverrideForTesting
+ _INIntentDeliveryPeerIsEntitled
+ _INIntentDeliveryProcessDescription
+ _INIntentDeliveryReceivingXPCInterface
+ _INIntentDeliveryRequestInActionInfo
+ _INIssueSandboxExtensionsForFileURLEnumerableOnBehalfOfSender
+ _INNamesAreEquivalent
+ _OBJC_CLASS_$_BSActionResponder
+ _OBJC_CLASS_$_BSMutableSettings
+ _OBJC_CLASS_$_BSSettings
+ _OBJC_CLASS_$_INIntentDeliveryEnvelope
+ _OBJC_CLASS_$_INIntentDeliveryListener
+ _OBJC_CLASS_$_INIntentDeliveryRequest
+ _OBJC_CLASS_$_NSXPCListener
+ _OBJC_IVAR_$_INAppIntentDeliverer._deliveryConnection
+ _OBJC_IVAR_$_INAppResolver._cachedStrictMatchingResults
+ _OBJC_IVAR_$_INIntentDeliveryEnvelope._listenerEndpoint
+ _OBJC_IVAR_$_INIntentDeliveryListener._executionHandler
+ _OBJC_IVAR_$_INIntentDeliveryListener._listener
+ _OBJC_METACLASS_$_INIntentDeliveryEnvelope
+ _OBJC_METACLASS_$_INIntentDeliveryListener
+ _OBJC_METACLASS_$_INIntentDeliveryRequest
+ _SANDBOX_CHECK_NO_REPORT
+ _SecTaskCopySigningIdentifier
+ __INIntentDeliverySetModeOverrideForTesting
+ __INIntentDeliverySetPeerEntitlementOverrideForTesting
+ __INIssueSandboxExtensionWithTokenGeneratorBlock
+ __OBJC_$_CLASS_METHODS_INIntentDeliveryEnvelope
+ __OBJC_$_CLASS_METHODS_INIntentDeliveryListener
+ __OBJC_$_CLASS_METHODS_INIntentDeliveryRequest
+ __OBJC_$_CLASS_PROP_LIST_INIntentDeliveryListener
+ __OBJC_$_INSTANCE_METHODS_INIntentDeliveryEnvelope
+ __OBJC_$_INSTANCE_METHODS_INIntentDeliveryListener
+ __OBJC_$_INSTANCE_METHODS_INIntentDeliveryRequest
+ __OBJC_$_INSTANCE_VARIABLES_INIntentDeliveryEnvelope
+ __OBJC_$_INSTANCE_VARIABLES_INIntentDeliveryListener
+ __OBJC_$_PROP_LIST_INIntentDeliveryEnvelope
+ __OBJC_$_PROP_LIST_INIntentDeliveryListener
+ __OBJC_$_PROP_LIST_INIntentDeliveryRequest
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_INIntentDeliveryReceiving
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_NSXPCListenerDelegate
+ __OBJC_$_PROTOCOL_METHOD_TYPES_INIntentDeliveryReceiving
+ __OBJC_$_PROTOCOL_METHOD_TYPES_NSXPCListenerDelegate
+ __OBJC_$_PROTOCOL_REFS_INIntentDeliveryReceiving
+ __OBJC_$_PROTOCOL_REFS_NSXPCListenerDelegate
+ __OBJC_CLASS_PROTOCOLS_$_INIntentDeliveryEnvelope
+ __OBJC_CLASS_PROTOCOLS_$_INIntentDeliveryListener
+ __OBJC_CLASS_PROTOCOLS_$_INIntentDeliveryRequest
+ __OBJC_CLASS_RO_$_INIntentDeliveryEnvelope
+ __OBJC_CLASS_RO_$_INIntentDeliveryListener
+ __OBJC_CLASS_RO_$_INIntentDeliveryRequest
+ __OBJC_LABEL_PROTOCOL_$_INIntentDeliveryReceiving
+ __OBJC_LABEL_PROTOCOL_$_NSXPCListenerDelegate
+ __OBJC_METACLASS_RO_$_INIntentDeliveryEnvelope
+ __OBJC_METACLASS_RO_$_INIntentDeliveryListener
+ __OBJC_METACLASS_RO_$_INIntentDeliveryRequest
+ __OBJC_PROTOCOL_$_INIntentDeliveryReceiving
+ __OBJC_PROTOCOL_$_NSXPCListenerDelegate
+ __OBJC_PROTOCOL_REFERENCE_$_INIntentDeliveryReceiving
+ ___37-[INAppIntentDeliverer _launchAction]_block_invoke
+ ___37-[INAppIntentDeliverer _launchAction]_block_invoke_2
+ ___42+[INIntentDeliveryListener sharedListener]_block_invoke
+ ___46-[INAppIntentDeliverer _handshakeLaunchAction]_block_invoke
+ ___56-[INAppResolver _resolvedAppMatchingDescriptor:options:]_block_invoke
+ ___75-[INIntentDeliveryListener deliverArchivedForwardingAction:endpoint:reply:]_block_invoke
+ ___77-[INAppIntentDeliverer _handleLaunchActionResponse:archivedForwardingAction:]_block_invoke
+ ___86-[INAppIntentDispatcher _dispatchIntentForwardingAction:auditToken:completionHandler:]_block_invoke
+ ___94-[NSUserActivity(IntentsAdditions) _setInteraction:donate:intentResponseSenderAuditTokenData:]_block_invoke
+ ___99-[NSUserActivity(IntentsAdditions) _setInteraction:donate:issueSandboxExtensionsForIntentResponse:]_block_invoke
+ ___INIntentDeliveryObjectOfClassInActionInfo_block_invoke
+ ___INIssueSandboxExtensionsForFileURLEnumerableOnBehalfOfSender_block_invoke
+ ____INIssueSandboxExtensionOnBehalfOfSender_block_invoke
+ ___block_descriptor_32_e26_v16?0"INIntentResponse"8l
+ ___block_descriptor_40_e8_32bs_e42_v16?0"INIntentForwardingActionResponse"8ls32l8
+ ___block_descriptor_40_e8_32s_e26_v16?0"INIntentResponse"8ls32l8
+ ___block_descriptor_40_e8_32s_e28_v24?0"NSData"8"NSError"16ls32l8
+ ___block_descriptor_48_e15_*16?0"NSURL"8l
+ ___block_descriptor_48_e8_32s40s_e26_v16?0"BSActionResponse"8ls32l8s40l8
+ ___block_descriptor_56_e8_32s40r_e12_v24?0q8^B16ls32l8u48l8r40l8
+ ___block_descriptor_64_e8_32s40s48bs56r_e42_v16?0"INIntentForwardingActionResponse"8ls32l8r56l8s40l8s48l8
+ _sharedListener.onceToken
+ _sharedListener.sharedListener
- -[INAppResolver _resolvedAppMatchingDescriptor:]
- GCC_except_table10147
- GCC_except_table10157
- GCC_except_table10159
- GCC_except_table10164
- GCC_except_table10229
- GCC_except_table10236
- GCC_except_table10789
- GCC_except_table10914
- GCC_except_table10918
- GCC_except_table11031
- GCC_except_table11144
- GCC_except_table11171
- GCC_except_table11172
- GCC_except_table11395
- GCC_except_table11837
- GCC_except_table12127
- GCC_except_table1227
- GCC_except_table12570
- GCC_except_table12577
- GCC_except_table12580
- GCC_except_table12588
- GCC_except_table12609
- GCC_except_table1277
- GCC_except_table13214
- GCC_except_table1333
- GCC_except_table1352
- GCC_except_table1362
- GCC_except_table13753
- GCC_except_table13793
- GCC_except_table13797
- GCC_except_table14042
- GCC_except_table14569
- GCC_except_table15249
- GCC_except_table15253
- GCC_except_table1628
- GCC_except_table16393
- GCC_except_table16496
- GCC_except_table16504
- GCC_except_table16505
- GCC_except_table16807
- GCC_except_table18453
- GCC_except_table19108
- GCC_except_table19278
- GCC_except_table19305
- GCC_except_table19870
- GCC_except_table19872
- GCC_except_table19875
- GCC_except_table19953
- GCC_except_table20953
- GCC_except_table21048
- GCC_except_table21270
- GCC_except_table22338
- GCC_except_table22341
- GCC_except_table22344
- GCC_except_table22959
- GCC_except_table22976
- GCC_except_table23693
- GCC_except_table25169
- GCC_except_table25181
- GCC_except_table2519
- GCC_except_table2553
- GCC_except_table27052
- GCC_except_table27055
- GCC_except_table27056
- GCC_except_table27057
- GCC_except_table27058
- GCC_except_table2813
- GCC_except_table2814
- GCC_except_table28750
- GCC_except_table28752
- GCC_except_table28754
- GCC_except_table28762
- GCC_except_table28764
- GCC_except_table28773
- GCC_except_table2896
- GCC_except_table2932
- GCC_except_table2964
- GCC_except_table29821
- GCC_except_table29829
- GCC_except_table29830
- GCC_except_table29834
- GCC_except_table29835
- GCC_except_table29836
- GCC_except_table29837
- GCC_except_table29839
- GCC_except_table29843
- GCC_except_table29845
- GCC_except_table29846
- GCC_except_table29847
- GCC_except_table29848
- GCC_except_table29850
- GCC_except_table30039
- GCC_except_table3184
- GCC_except_table3187
- GCC_except_table3195
- GCC_except_table3208
- GCC_except_table4089
- GCC_except_table4091
- GCC_except_table4188
- GCC_except_table4192
- GCC_except_table4199
- GCC_except_table4201
- GCC_except_table4214
- GCC_except_table4427
- GCC_except_table5401
- GCC_except_table5402
- GCC_except_table5459
- GCC_except_table5619
- GCC_except_table5622
- GCC_except_table5626
- GCC_except_table5628
- GCC_except_table5865
- GCC_except_table5874
- GCC_except_table6422
- GCC_except_table6424
- GCC_except_table6456
- GCC_except_table6457
- GCC_except_table6458
- GCC_except_table6459
- GCC_except_table6493
- GCC_except_table7054
- GCC_except_table7139
- GCC_except_table7140
- GCC_except_table7861
- GCC_except_table8127
- GCC_except_table8472
- GCC_except_table8476
- GCC_except_table8724
- GCC_except_table8726
- GCC_except_table9403
- GCC_except_table9959
- ___48-[INAppResolver _resolvedAppMatchingDescriptor:]_block_invoke
- ___74-[INAppIntentDeliverer _deliverIntentForwardingActionWithResponseHandler:]_block_invoke_3
- ___74-[INAppIntentDeliverer _deliverIntentForwardingActionWithResponseHandler:]_block_invoke_4
- ___74-[INAppIntentDispatcher dispatchIntentForwardingAction:completionHandler:]_block_invoke
- ___block_descriptor_40_e8_32bs_e48_v16?0"INHandleIntentForwardingActionResponse"8ls32l8
CStrings:
+ "%@ (pid %d)"
+ "%s Failed to archive intent forwarding action response: %{public}@"
+ "%s Failed to unarchive intent delivery from pid %d: %{public}@"
+ "%s Failed to unarchive intent forwarding action response from %{public}@: %{public}@"
+ "%s Falling back to unverified intent delivery: UISIntentForwardingAction has no -initWithInfo:responder:"
+ "%s Falling back to unverified intent delivery: failed to archive the action: %{public}@"
+ "%s Ignoring a late handshake answer from %{public}@"
+ "%s Ignoring a second completion for intent delivery from pid %d"
+ "%s Intent delivery connection to %{public}@ failed: %{public}@"
+ "%s Intent delivery for %{public}@ got no handshake envelope back: %{public}@"
+ "%s Not issuing sandbox extensions for intent response with unknown sender"
+ "%s Refusing intent delivery from pid %d: no execution handler is installed"
+ "%s Rejecting intent delivery connection: verified delivery is off"
+ "%s Rejecting intent delivery from %{public}@: missing %{public}@"
+ "%s Replacing unexpected %{public}@ from %{public}@ with an error"
+ "%s Resolved %@ to non-app bundle %@ without searching"
+ "%s Sandbox extension mint skipped: cannot resolve peer-supplied file URL. path:%{public}@ sender_pid:%d this_pid:%d"
+ "%s Sandbox extension mint skipped: sender cannot read peer-supplied file. path:%{public}s sender_pid:%d this_pid:%d"
+ "%s Would reject intent delivery from %{public}@: missing %{public}@ (audit mode)"
+ "-[INAppIntentDeliverer _completeWithArchivedResponse:error:]"
+ "-[INAppIntentDeliverer _handleLaunchActionResponse:archivedForwardingAction:]"
+ "-[INAppIntentDeliverer _handleLaunchActionResponse:archivedForwardingAction:]_block_invoke"
+ "-[INAppIntentDeliverer _handshakeLaunchAction]"
+ "-[INAppIntentDeliverer completeWithIntentForwardingActionResponse:]"
+ "-[INIntentDeliveryListener deliverArchivedForwardingAction:endpoint:reply:]"
+ "-[INIntentDeliveryListener deliverArchivedForwardingAction:endpoint:reply:]_block_invoke"
+ "-[INIntentDeliveryListener listener:shouldAcceptNewConnection:]"
+ "-[NSUserActivity(IntentsAdditions) _setInteraction:donate:intentResponseSenderAuditTokenData:]_block_invoke"
+ "0@`"
+ "<unknown>"
+ "Application answered with an unexpected response"
+ "Application answered with an unreadable response"
+ "Application did not answer the delivery handshake"
+ "Application did not answer the delivery handshake in time"
+ "No intent delivery handler is installed"
+ "RequireStrictMatching"
+ "Unreadable intent forwarding action"
+ "_INIssueSandboxExtensionOnBehalfOfSender"
+ "com.apple.private.intents.delivery"
+ "file-write-data"
+ "intent_delivery_enforce"
+ "intent_delivery_handshake"
+ "listenerEndpoint"
+ "v16@?0@\"BSActionResponse\"8"
+ "v24@?0q8^B16"
- "v16@?0@\"INHandleIntentForwardingActionResponse\"8"
```
