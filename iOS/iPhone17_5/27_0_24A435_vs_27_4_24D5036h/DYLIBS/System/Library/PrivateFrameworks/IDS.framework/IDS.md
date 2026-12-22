## IDS

> `/System/Library/PrivateFrameworks/IDS.framework/IDS`

```diff

-2003.100.1.2.1
-  __TEXT.__text: 0x1b5880
-  __TEXT.__objc_methlist: 0xdc3c
-  __TEXT.__const: 0x5fe8
-  __TEXT.__oslogstring: 0x1b774
-  __TEXT.__cstring: 0x11b26
+2003.400.1.0.0
+  __TEXT.__text: 0x1c4ee0
+  __TEXT.__objc_methlist: 0xdc6c
+  __TEXT.__const: 0x61f8
+  __TEXT.__cstring: 0x11cf6
+  __TEXT.__oslogstring: 0x1c428
   __TEXT.__gcc_except_tab: 0x3de0
   __TEXT.__ustring: 0xac
   __TEXT.__dlopen_cstrs: 0x102
-  __TEXT.__swift5_typeref: 0x1c5c
-  __TEXT.__swift5_capture: 0x19c
-  __TEXT.__swift_as_entry: 0x114
-  __TEXT.__swift_as_ret: 0x134
-  __TEXT.__swift_as_cont: 0x280
-  __TEXT.__constg_swiftt: 0x1658
-  __TEXT.__swift5_reflstr: 0xe3c
-  __TEXT.__swift5_fieldmd: 0x17d4
-  __TEXT.__swift5_proto: 0x3bc
-  __TEXT.__swift5_types: 0x250
+  __TEXT.__swift5_typeref: 0x1ddc
+  __TEXT.__swift5_capture: 0x188
+  __TEXT.__swift_as_entry: 0x128
+  __TEXT.__swift_as_ret: 0x148
+  __TEXT.__swift_as_cont: 0x294
+  __TEXT.__constg_swiftt: 0x175c
+  __TEXT.__swift5_reflstr: 0xee3
+  __TEXT.__swift5_fieldmd: 0x18e4
+  __TEXT.__swift5_proto: 0x3c4
+  __TEXT.__swift5_types: 0x264
   __TEXT.__swift5_builtin: 0xc8
   __TEXT.__swift5_mpenum: 0x28
   __TEXT.__swift5_protos: 0x28
   __TEXT.__swift5_assocty: 0x30
-  __TEXT.__unwind_info: 0x6f88
-  __TEXT.__eh_frame: 0x3180
+  __TEXT.__unwind_info: 0x70b8
+  __TEXT.__eh_frame: 0x3590
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x5410
+  __DATA_CONST.__const: 0x5458
   __DATA_CONST.__objc_classlist: 0x5f8
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x248
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x6d48
+  __DATA_CONST.__objc_selrefs: 0x6d68
   __DATA_CONST.__objc_protorefs: 0x128
   __DATA_CONST.__objc_superrefs: 0x480
-  __DATA_CONST.__got: 0x1ac8
-  __AUTH_CONST.__const: 0x5540
-  __AUTH_CONST.__cfstring: 0x76e0
-  __AUTH_CONST.__objc_const: 0x3da18
+  __DATA_CONST.__got: 0x1ad0
+  __AUTH_CONST.__const: 0x5670
+  __AUTH_CONST.__cfstring: 0x7820
+  __AUTH_CONST.__objc_const: 0x3da40
   __AUTH_CONST.__objc_doubleobj: 0x20
-  __AUTH_CONST.__objc_intobj: 0x588
-  __AUTH_CONST.__auth_got: 0x1ec0
-  __AUTH.__objc_data: 0x2168
-  __AUTH.__data: 0x1480
+  __AUTH_CONST.__objc_intobj: 0x5b8
+  __AUTH_CONST.__auth_got: 0x1ee0
+  __AUTH.__objc_data: 0x1bf0
+  __AUTH.__data: 0x1598
   __DATA.__objc_ivar: 0xdf4
-  __DATA.__data: 0x2910
-  __DATA.__bss: 0x9910
+  __DATA.__data: 0x29b0
+  __DATA.__bss: 0x9b30
   __DATA.__common: 0x10
-  __DATA_DIRTY.__objc_data: 0x1b80
+  __DATA_DIRTY.__objc_data: 0x20f8
   __DATA_DIRTY.__bss: 0x3c0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 9576C223-CB96-3F6E-B8FF-F67BC03FC12A
-  Functions: 9466
-  Symbols:   1874
-  CStrings:  3878
+  UUID: 2E8DC15D-7107-363E-810E-EF319C34A8E3
+  Functions: 9565
+  Symbols:   1885
+  CStrings:  3930
 
Symbols:
+ _IDSDataChannelDrainingLinkKey
+ _IDSDataChannelDrainingReasonKey
+ _IDSDataChannelPreferenceSupportsLinkDrainingKey
+ _IDSGroupAgentAnqeQrtestAppSvcName
+ _IDSGroupAgentAnqeQrtestWatchAppSvcName
+ _IDSGroupAgentRemoteAppIntentsAppSvcName
+ _IDSGroupSessionClientSessionExperimentsKey
+ _IDSServiceNameAnqeQrtest
+ _IDSServiceNameAnqeQrtestWatch
+ _IDSServiceNameRemoteAppIntents
+ _os_variant_allows_internal_security_policies
CStrings:
+ " => Delegate %p responds to: %@, passing along protobuf: %p"
+ " => Delegate %p responds unhandled protobuf passing along protobuf: %p"
+ "%s: cancelled before the join was issued; not joining."
+ "%s: cancelled before the leave was issued; not leaving."
+ "%s: cancelled before the update was issued; not updating members."
+ "%s: join %s cancelled; the daemon may still complete it."
+ "%s: leave %s cancelled; the daemon may still complete it."
+ "%s: registerPlugin '%s' (%s) cancelled."
+ "%s: unregisterPlugin '%s' (%s) cancelled."
+ "%s: updateMembers %s cancelled; the daemon may still apply it."
+ "-seed"
+ ".clientSessionExperiments(["
+ "<%@> Can't find the linkContext of draining linkID %u"
+ "<%@> Can't find the linkContext of un-draining linkID %u"
+ "<%@> IDSDataChannelPreferenceSupportsLinkDrainingKey - client %s link draining"
+ "<%@> sent IDSDataChannelEventLinkDrainCancelled, linkID %u"
+ "<%@> sent IDSDataChannelEventLinkDraining, linkID %u, reason: %d"
+ "<LinkContext %p> linkID %d (UUID:%@, QRSessionID:%@) networkType %u connectionType %s maxMTU %u estimatedConstantOverhead %u RATType %lu maxBitrate %u (remote networkType %u connectionType %s RATType %lu), relay(provider:%d, token:%dB) serverIsDegraded: %@ localLinkFlags 0x%x remoteLinkFlags 0x%x, localDataSoMask: %u, remoteDataSoMask: %u, virtualRelayLink: %@, delegatedLinkID %d, localInterfaceName: %@, relayProtocolStack: %@, isPartialTLEForUPlusOneEnabled: %@, quality metadata: %@, localLinkTechnology: %u, localLinkTransport: %u, connections: %@, featureFlags: %@, qrExperiments: %@"
+ "GFTPerfSignpostCollection"
+ "IDSGroupSession.cryptors: cryptor stream for topic=%s source=%s closed with error: %s"
+ "IDSGroupSession.cryptors: no cryptor backend available for topic=%s; returning an empty stream, session was likely invalidated"
+ "No local key material found. Skip completion handler update."
+ "RealTimeGroupSessionCryptorBackend.invalidate: dropped invalidation of %ld %s key(s), backend is shut down"
+ "RealTimeGroupSessionCryptorBackend.logHandovers: handed cryptor to subscriber=%llu, topic=%s, encryptionKeyID=%s, decryptionKeys=%ld"
+ "RealTimeGroupSessionCryptorBackend.logKeySetChange: %s %ld new %s key(s): %s; rotated=%{bool}d, totalKeys=%ld"
+ "RealTimeGroupSessionCryptorBackend.logKeySetChange: %s %s key(s) but no locally-generated key is available; cannot encrypt, so no cryptor is handed to subscribers"
+ "RealTimeGroupSessionCryptorBackend.logKeySetChange: %s %s key(s): removed=%ld, rotated=%{bool}d, encryptionKeyID=%s, totalKeys=%ld"
+ "RealTimeGroupSessionCryptorBackend.receive: dropped %ld %s key(s), backend is shut down"
+ "RealTimeGroupSessionCryptorBackend.subscribe: subscriber=%llu for topic=%s source=%s finished immediately, backend is shut down"
+ "RealTimeGroupSessionCryptorBackend.subscribe: subscriber=%llu registered for topic=%s source=%s; handed cryptor from cached material, encryptionKeyID=%s, decryptionKeys=%ld"
+ "RealTimeGroupSessionCryptorBackend.subscribe: subscriber=%llu registered for topic=%s source=%s; no locally-generated key yet, no cryptor handed over"
+ "XPC has informed us that a fatal error has occurred, we will not be attempting to reconnect any further"
+ "_IDSRealTimeGroupSessionCryptorBackend.logDropped: %ld of %ld %s key material dict(s) failed to parse and were dropped before reaching the cryptor"
+ "_IDSRealTimeGroupSessionCryptorBackend.shutdown: shutting down cryptor backend, all subscriber streams will finish"
+ "anqe.qrtest"
+ "anqe.qrtest.watch"
+ "cancelDrainOfIDSDataChannelLinkContext: connection already closed"
+ "cancelJoin(requestID:)"
+ "cancelLeave(requestID:)"
+ "cancelRegisterPlugin(name:requestID:)"
+ "cancelUnregisterPlugin(name:requestID:)"
+ "cancelUpdateMembers(requestID:)"
+ "com.apple.private.alloy.anqe.qrtest"
+ "com.apple.private.alloy.anqe.qrtest.watch"
+ "com.apple.private.alloy.remoteappintents"
+ "does not support"
+ "drainIDSDataChannelLinkContext: connection already closed"
+ "draining-link-key"
+ "draining-reason"
+ "got drain-cancelled linkID %d, linkUUID %@ (reason byte %d, unused)"
+ "got drainingLinkID %d, linkUUID %@, reason: %d"
+ "kClientChannelMetadataType_LinkDrainCancelled should be %d byte, not %u bytes, field: %u"
+ "kClientChannelMetadataType_LinkDraining should be %d byte, not %u bytes, field: %u"
+ "preference-supports-link-draining"
+ "registerPlugin: cancelled before '%s' was registered; not registering."
+ "remoteappintents"
+ "sessionDidReceiveLightweightParticipants: ignoring failed refresh, keeping %ld participant(s)"
+ "sessionDidReceiveParticipants: ignoring failed refresh, keeping %ld participant(s)"
+ "supports"
+ "unregisterPlugin: cancelled before '%s' was unregistered; not unregistering."
- " => Delgate %p responds to: %@, passing along protobuf: %p"
- " => Delgate %p responds unhandled protobuf passing along protobuf: %p"
- "%s: no cryptor backend available; returning an empty stream (session likely invalidated)"
- "<LinkContext %p> linkID %d (UUID:%@, QRSessionID:%@) networkType %u connectionType %s maxMTU %u estimatedConstantOverhead %u RATType %lu maxBitrate %u (remote networkType %u connectionType %s RATType %lu), relay(provider:%d, token:%dB) serverIsDegraded: %@ localLinkFlags 0x%x remoteLinkFlags 0x%x, localDataSoMask: %u, remoteDataSoMask: %u, virtualRelayLink: %@, delegatedLinkID %d, localInterfaceName: %@, relayProtocolStack: %@, isPartialTLEForUPlusOneEnabled: %@, quality metadata: %@, connections: %@, featureFlags: %@, qrExperiments: %@"
- "No local key material found. Skip completion handler udpate."
- "RealTimeGroupSessionCryptor"
- "XPC has informed us that a fatal error has occured, we will not be attempting to reconnect any further"
- "cryptors(forTopic:keyMaterialSource:strategy:_:)"
```
