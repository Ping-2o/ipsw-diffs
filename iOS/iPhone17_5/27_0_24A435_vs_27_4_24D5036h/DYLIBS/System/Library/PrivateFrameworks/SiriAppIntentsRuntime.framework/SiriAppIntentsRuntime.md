## SiriAppIntentsRuntime

> `/System/Library/PrivateFrameworks/SiriAppIntentsRuntime.framework/SiriAppIntentsRuntime`

```diff

-3600.82.29.0.0
-  __TEXT.__text: 0x86c58
-  __TEXT.__objc_methlist: 0x404
-  __TEXT.__const: 0x29b0
-  __TEXT.__cstring: 0x14f1
-  __TEXT.__constg_swiftt: 0xd7c
-  __TEXT.__swift5_typeref: 0x1495
-  __TEXT.__swift5_reflstr: 0xd43
-  __TEXT.__swift5_fieldmd: 0x9a8
-  __TEXT.__oslogstring: 0x37bd
-  __TEXT.__swift5_builtin: 0x3c
-  __TEXT.__swift5_types: 0xbc
-  __TEXT.__swift_as_entry: 0x214
-  __TEXT.__swift_as_ret: 0x1d0
-  __TEXT.__swift_as_cont: 0x36c
-  __TEXT.__swift5_proto: 0x104
-  __TEXT.__swift5_capture: 0x19cc
-  __TEXT.__swift5_assocty: 0x98
-  __TEXT.__swift5_protos: 0x4
+3610.10.1.0.0
+  __TEXT.__text: 0x9e5d4
+  __TEXT.__objc_methlist: 0x44c
+  __TEXT.__const: 0x38b0
+  __TEXT.__cstring: 0x1651
+  __TEXT.__constg_swiftt: 0x10c0
+  __TEXT.__swift5_typeref: 0x1b2f
+  __TEXT.__swift5_reflstr: 0xf3a
+  __TEXT.__swift5_fieldmd: 0xcc4
+  __TEXT.__oslogstring: 0x405d
+  __TEXT.__swift5_builtin: 0x50
+  __TEXT.__swift5_assocty: 0xe0
+  __TEXT.__swift5_proto: 0x1b8
+  __TEXT.__swift5_types: 0x108
+  __TEXT.__swift_as_entry: 0x268
+  __TEXT.__swift_as_ret: 0x208
+  __TEXT.__swift_as_cont: 0x410
+  __TEXT.__swift5_capture: 0x1cd8
+  __TEXT.__swift5_protos: 0x8
   __TEXT.__swift5_mpenum: 0x8
-  __TEXT.__unwind_info: 0x1ca0
-  __TEXT.__eh_frame: 0x50d0
+  __TEXT.__unwind_info: 0x22a8
+  __TEXT.__eh_frame: 0x5f68
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
   __DATA_CONST.__const: 0x170
-  __DATA_CONST.__objc_classlist: 0x80
+  __DATA_CONST.__objc_classlist: 0x90
   __DATA_CONST.__objc_protolist: 0x28
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x440
+  __DATA_CONST.__objc_selrefs: 0x458
   __DATA_CONST.__objc_protorefs: 0x18
   __DATA_CONST.__got: 0x0
-  __AUTH_CONST.__const: 0x4898
-  __AUTH_CONST.__objc_const: 0xee0
-  __AUTH_CONST.__auth_got: 0x1960
-  __AUTH.__objc_data: 0xa0
-  __AUTH.__data: 0x6c8
-  __DATA.__data: 0x8a8
-  __DATA.__bss: 0x1400
-  __DATA.__common: 0x90
-  __DATA_DIRTY.__objc_data: 0x9c0
-  __DATA_DIRTY.__data: 0xd68
+  __AUTH_CONST.__const: 0x5470
+  __AUTH_CONST.__objc_const: 0x1188
+  __AUTH_CONST.__auth_got: 0x1b20
+  __AUTH.__objc_data: 0xf0
+  __AUTH.__data: 0x8e8
+  __DATA.__data: 0xc48
+  __DATA.__bss: 0x2a00
+  __DATA.__common: 0xa8
+  __DATA_DIRTY.__objc_data: 0xa20
+  __DATA_DIRTY.__data: 0xfb0
   __DATA_DIRTY.__bss: 0xb80
-  __DATA_DIRTY.__common: 0x100
+  __DATA_DIRTY.__common: 0x120
   - /System/Library/Frameworks/Combine.framework/Combine
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 05516009-67DD-34CD-A09F-F9FA6E7FE006
-  Functions: 3051
-  Symbols:   220
-  CStrings:  346
+  UUID: 5E0D2E6C-F25B-3812-8055-FA09EA4D279B
+  Functions: 3664
+  Symbols:   229
+  CStrings:  381
 
Symbols:
+ _NSProcessInfoPowerStateDidChangeNotification
+ _NSProcessInfoThermalStateDidChangeNotification
+ _OBJC_CLASS_$_NSDistributedNotificationCenter
+ _OBJC_CLASS_$_NSProcessInfo
+ _swift_getEnumCaseMultiPayload
+ _swift_makeBoxUnique
+ _swift_storeEnumTagMultiPayload
+ _swift_weakDestroy
+ _swift_weakInit
+ _swift_weakLoadStrong
+ _xpc_transaction_exit_clean
- _OBJC_CLASS_$_AFConnection
- _objc_retain_x26
CStrings:
+ "AFSettingsConnection"
+ "DeviceThermalNotificationHandler: kind=streamEnded"
+ "DeviceThermalNotificationHandler: streaming thermal transitions, seeded=%ld"
+ "DeviceThermalStateRecorder: started observing thermal transitions"
+ "Failed to encode device thermal state: %@"
+ "Failed to fetch session events (framed): %@"
+ "Failed to resolve most recent session: %@"
+ "FetchMostRecentSessionServerTimeoutSeconds"
+ "Fetching session events (framed) for %s from %s until %s"
+ "Fetching session events (json) for %s from %s until %s"
+ "Most recent session resolved: %s from %s to %s"
+ "MostRecentSessionResolver: all events for session %s were undecodable; skipping candidate"
+ "MostRecentSessionResolver: every event in slice failed to decode (%ld); first error: %s"
+ "MostRecentSessionResolver: skipped %ld undecodable event(s) in slice"
+ "No recent Siri session found within the searched lookback"
+ "Releasing the AFSettingsConnection injection session."
+ "Requesting events for %s from %s until %s."
+ "Resolving most recent session withinLast %fs"
+ "SearchAgentHydrationEventProto"
+ "Server-side timeout (%fs) fired for fetchMostRecentSession"
+ "SiriAppIntentsDaemon: Siri AI off (desired=%s current=%s) — exiting once no client is connected"
+ "SiriTrajectoryInstrumentationEvent"
+ "Starting to listen for SearchAgent HydrationEventProto events."
+ "Starting to listen for SiriTrajectoryInstrumentationEvent events."
+ "ToolboxStatusHandler: failed to read toolbox status: %@"
+ "ToolboxStatusHandler: observing %ld toolbox notifications"
+ "ToolboxStatusHandler: sent toolbox status %s"
+ "Transcript.Payload"
+ "XPCServer: Failed to decode SearchAgentProtoHydrationEvent: %@. InteractionId: %s"
+ "XPCServer: Failed to decode SiriTrajectoryInstrumentationEvent proto: %@. InteractionId: %s"
+ "XPCServer: SearchAgent HydrationEvent missing sessionID. Skipping event."
+ "XPCServer: Skipping SearchAgent HydrationEventProto event with empty protoBytes."
+ "XPCServer: Skipping SiriTrajectoryInstrumentationEvent event with empty protoBinaryData."
+ "com.apple.siriappintentsd.most-recent-session-resolve"
+ "com.apple.siriappintentsd.toolboxStatus"
+ "fetchDeviceThermalState(forRequestID:from:to:with:)"
+ "fetchDeviceThermalState: no recorded sample for requestID=%s"
+ "fetchDeviceThermalState: requestID=%s thermalLevel=%ld lowPowerMode=%{bool}d"
+ "listenSearchAgentHydrationEventProto: kind=streamEnded"
+ "listenSiriTrajectoryInstrumentationEvent: kind=%s — dropping rather than scoping to interactionId (rdar://182856486)"
+ "listenSiriTrajectoryInstrumentationEvent: kind=streamEnded"
+ "missingSessionID"
+ "processLogArchiveOffCooperativePool(withPath:start:end:)"
+ "protoBinaryData"
+ "rawPayload"
+ "requestEvents(for:from:until:with:)"
+ "resolveMostRecentSessionOffCooperativePool(withinLast:fetch:fetchSession:)"
+ "retrieveSearchAgentHydration: kind=summary matched=%ld total=%ld sessionID=%s"
+ "retrieveSessionResumptionEventBundle: kind=summary matched=%ld yielded=%ld total=%ld embeddedEvents=%ld sessionID=%s"
+ "retrieveSiriTrajectoryInstrumentationEvent: kind=summary matched=%ld emptyIDs=%ld missingSessionID=%ld total=%ld sessionID=%s"
- "AFConnection ends the session."
- "Failed to check toolbox status: %@"
- "Fetching session events for %s from %s until %s"
- "Requesting events for %s until %s."
- "Successfully sent toolbox status: %s"
- "ToolsNotificationHandler received notification: %s"
- "ToolsNotificationHandler: Deinitializing - removing notification observers"
- "ToolsNotificationHandler: Received unknown notification type, ignoring"
- "ToolsNotificationHandler: registered for 6 toolbox/toolkit notifications"
- "collectSignposts(for:from:to:)"
- "fetchCompletePromptMetrics(for:from:to:)"
- "fetchExecuteRequestSignposts(from:to:)"
- "fetchODMExecuteRequests(from:to:inferenceProviderIdentifier:)"
- "fetchPrivateMLClientSignposts(from:to:)"
- "requestEvents(for:with:)"
```
