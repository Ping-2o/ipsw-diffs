## DoNotDisturbServer

> `/System/Library/PrivateFrameworks/DoNotDisturbServer.framework/DoNotDisturbServer`

```diff

 511.3.10.0.0
-  __TEXT.__text: 0xc54a0
-  __TEXT.__objc_methlist: 0xac5c
-  __TEXT.__const: 0x782
-  __TEXT.__cstring: 0x8f15
-  __TEXT.__oslogstring: 0x1166f
-  __TEXT.__gcc_except_tab: 0x10b0
+  __TEXT.__text: 0xc59c4
+  __TEXT.__objc_methlist: 0xac6c
+  __TEXT.__const: 0x792
+  __TEXT.__cstring: 0x8fa5
+  __TEXT.__oslogstring: 0x1174f
+  __TEXT.__gcc_except_tab: 0x10c4
   __TEXT.__dlopen_cstrs: 0x59
   __TEXT.__swift5_typeref: 0x2b4
   __TEXT.__swift5_capture: 0x144

   __TEXT.__swift_as_ret: 0xc
   __TEXT.__swift_as_cont: 0x8
   __TEXT.__swift5_builtin: 0x14
-  __TEXT.__unwind_info: 0x2998
+  __TEXT.__unwind_info: 0x29b0
   __TEXT.__eh_frame: 0x1f0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_catlist: 0x148
   __DATA_CONST.__objc_protolist: 0x400
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x4e88
+  __DATA_CONST.__objc_selrefs: 0x4eb0
   __DATA_CONST.__objc_protorefs: 0x20
   __DATA_CONST.__objc_superrefs: 0x400
   __DATA_CONST.__objc_arraydata: 0x358
   __DATA_CONST.__got: 0xe88
   __AUTH_CONST.__const: 0x3320
-  __AUTH_CONST.__cfstring: 0x7a40
+  __AUTH_CONST.__cfstring: 0x7ae0
   __AUTH_CONST.__objc_const: 0x26f40
   __AUTH_CONST.__objc_arrayobj: 0x108
   __AUTH_CONST.__objc_intobj: 0x2d0

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 4010
-  Symbols:   7315
-  CStrings:  2277
+  Functions: 4012
+  Symbols:   7317
+  CStrings:  2281
 
Symbols:
+ -[IDSDevice(DNDServer) _dnds_logWithType:message:]
+ _DNDSLoggableDeviceIdentifier
Functions:
~ -[DNDSServer _queue_handlePairedDeviceAndSyncSettingsChange] : 988 -> 992
+ _DNDSLoggableDeviceIdentifier
+ -[IDSDevice(DNDServer) _dnds_logWithType:message:]
~ -[DNDSPairedDeviceStateMonitor _queue_updateCloudDevices] : 1392 -> 1360
~ -[DNDSPairedDeviceStateMonitor service:nearbyDevicesChanged:] : 180 -> 412
~ -[DNDSPairedDeviceStateMonitor service:devicesChanged:] : 208 -> 440
~ -[DNDSModernAssertionSyncManager syncService:didReceiveMessage:withVersionNumber:messageType:fromDeviceIdentifier:] : 340 -> 388
~ -[DNDSIDSSyncService service:account:incomingMessage:fromID:context:] : 900 -> 1044
~ _DNDSRedactSysdiagnose : 80 -> 96
~ ___55-[DNDSRemoteServiceProvider handleMeDeviceStateUpdate:]_block_invoke : 328 -> 332
~ -[DNDSModernAssertionSyncManager syncService:shouldAcceptIncomingMessage:withVersionNumber:messageType:fromDeviceIdentifier:].cold.2 : 84 -> 144
~ -[DNDSModernAssertionSyncManager _queue_handleMessage:withVersionNumber:fromDeviceIdentifier:].cold.3 : 60 -> 116
~ ___112-[DNDSIDSSyncEngine syncService:shouldAcceptIncomingMessage:withVersionNumber:messageType:fromDeviceIdentifier:]_block_invoke.cold.2 : 100 -> 156
CStrings:
+ "%{public}@: deviceIdentifier=%{public}@, model=%{public}@, build=%{public}@, isLocallyPaired=%{BOOL}d, isActive=%{BOOL}d, isConnected=%{BOOL}d, isNearby=%{BOOL}d, isCloudConnected=%{BOOL}d, device=%{private}@"
+ "<unresolved IDS sender>"
+ "Cloud devices changed; monitor=%{public}@, previousDevices=%{private}@, devices=%{private}@"
+ "Current DND sync status: local device=%{private}@, cloud devices=%{private}@, settings=%{public}@"
+ "Delivering 'Me Device' state update: pid=%d, meDeviceStatus=%{public}@, meDeviceName=%{private}@, connection=%{public}@"
+ "Device class was invalid, deviceType=%ld"
+ "Device protocol version was invalid"
+ "Devices changed"
+ "Devices changed, count=%lu"
+ "Did receive updated 'Me Device' state, will handle; meDeviceStatus=%{public}@, meDeviceName=%{private}@"
+ "Nearby devices changed"
+ "Nearby devices changed, count=%lu"
+ "Paired devices updated; monitor=%{public}@, previousDevice=%{private}@, device=%{private}@"
+ "Received message from sync service; syncService=%p, message=%{private}@, versionNumber=%lu, deviceIdentifier=%{public}@"
+ "Received sync data: service=%{public}@, account=%{private}@, accountServiceName=%{public}@, accountIsActive=%{BOOL}d, accountCanSend=%{BOOL}d, identifier=%{public}@, message=%{private}@, fromID=%{private}@, deviceIdentifier=%{public}@, context=%{private}@"
+ "Rejecting incoming message as it is not from the active device: deviceIdentifier=%{public}@, pairedDevice=%{private}@"
+ "Send sync data: identifier=%{public}@; Destinations: %{private}@"
+ "findmylocate: current 'Me Device' state determined; meDeviceStatus=%{public}@, meDeviceName=%{private}@"
+ "findmylocate: current 'Me Device' state loaded from store; meDeviceStatus=%{public}@, meDeviceName=%{private}@"
+ "notifying listeners of a change to 'Me Device' state; meDeviceStatus=%{public}@, meDeviceName=%{private}@"
- "Cloud devices changed; monitor=%{public}@, previousDevices=%{public}@, devices=%{public}@"
- "Current DND sync status: local device=%{public}@, cloud devices=%{public}@, settings=%{public}@"
- "Delivering 'Me Device' state update: pid=%d, meDeviceStatus=%{public}@, meDeviceName=%{public}@, connection=%{public}@"
- "Device class was invalid: device=%{public}@"
- "Device protocol version was invalid: device=%{public}@"
- "Devices changed, devices=%{public}@"
- "Did receive updated 'Me Device' state, will handle; meDeviceStatus=%{public}@, meDeviceName=%{public}@"
- "Nearby devices changed, devices=%{public}@"
- "Paired devices updated; monitor=%{public}@, previousDevice=%{public}@, device=%{public}@"
- "Received message from sync service; syncService=%p, message=%{public}@, versionNumber=%lu, deviceIdentifier=%{public}@"
- "Received sync data: service=%{public}@, account=%{public}@, identifier=%{public}@, message=%{public}@, deviceIdentifier=%@, context=%{public}@"
- "Rejecting incoming message as it is not from the active device: deviceIdentifier=%{public}@, pairedDevice=%{public}@"
- "Send sync data: identifier=%{public}@; Destinations: %@"
- "findmylocate: current 'Me Device' state determined; meDeviceStatus=%{public}@, meDeviceName=%{public}@"
- "findmylocate: current 'Me Device' state loaded from store; meDeviceStatus=%{public}@, meDeviceName=%{public}@"
- "notifying listeners of a change to 'Me Device' state; meDeviceStatus=%{public}@, meDeviceName=%{public}@"
```
