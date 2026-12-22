## AppleThunderboltSAT

> `/System/Library/Extensions/AppleThunderboltSAT.kext/AppleThunderboltSAT`

### Sections with Same Size but Changed Content

- `__DATA.__data`
- `__DATA_CONST.__mod_init_func`
- `__DATA_CONST.__mod_term_func`
- `__DATA_CONST.__kalloc_type`
- `__DATA_CONST.__got`

```diff

-113.0.0.0.0
-  __TEXT.__cstring: 0x10dcf
-  __TEXT.__const: 0x50
-  __TEXT_EXEC.__text: 0x24530
-  __TEXT_EXEC.__auth_stubs: 0x570
+125.80.3.0.0
+  __TEXT.__cstring: 0x1100e
+  __TEXT.__const: 0x40
+  __TEXT_EXEC.__text: 0x24dd0
+  __TEXT_EXEC.__auth_stubs: 0x5a0
   __DATA.__data: 0x7f0
-  __DATA.__common: 0x589
-  __DATA.__bss: 0x3c
+  __DATA.__common: 0x261
+  __DATA.__bss: 0x4f8
   __DATA_CONST.__mod_init_func: 0x78
   __DATA_CONST.__mod_term_func: 0x78
-  __DATA_CONST.__const: 0x4c18
+  __DATA_CONST.__const: 0x4c38
   __DATA_CONST.__kalloc_type: 0x400
-  __DATA_CONST.__kalloc_var: 0x2d0
-  __DATA_CONST.__auth_got: 0x2b8
+  __DATA_CONST.__kalloc_var: 0x320
+  __DATA_CONST.__auth_got: 0x2d0
   __DATA_CONST.__got: 0xe8
-  UUID: 1DFCAF29-3EA2-327A-A32A-8ECEF7EE9F8F
-  Functions: 557
-  Symbols:   1114
-  CStrings:  1026
+  UUID: 58754EE6-2D59-3FE2-BD8C-99064474ACD2
+  Functions: 565
+  Symbols:   1124
+  CStrings:  1031
 
Symbols:
+ _IOLockSleepDeadline
+ _IOLockWakeup
+ _OUTLINED_FUNCTION_1
+ __Z45AppleThunderboltSATGlobalsEnsureTimeSyncStartv
+ __ZL9gDevPorts
+ __ZN23AppleThunderboltSATPort10incRxCountEv
+ __ZN26IOThunderboltConfigCommand24isTopologyDiscoveryProbeEv
+ __ZN31AppleThunderboltSATDevPortTableI29AppleThunderboltSATDevicePortE8check_inEiPS0_
+ __ZN31AppleThunderboltSATDevPortTableI29AppleThunderboltSATDevicePortE8checkoutEi
+ __ZN34AppleThunderboltSATClientDataQueue21discardStaleAbortWaitEPKc
+ __ZN36AppleThunderboltSATDevicePortBuffers6deinitEv
+ __ZZN29AppleThunderboltSATConnection17newControlCommandEvE21kalloc_type_view_1373
+ __ZZN29AppleThunderboltSATConnection17rxCommandCallbackEPviP27IOThunderboltReceiveCommandE21kalloc_type_view_1203
+ __ZZN29AppleThunderboltSATConnection17rxCommandCallbackEPviP27IOThunderboltReceiveCommandE21kalloc_type_view_1209
+ __ZZN29AppleThunderboltSATConnection22destroyControlCommandsEvE21kalloc_type_view_1345
+ __ZZN29AppleThunderboltSATDevicePort14destroy_deviceEvE20kalloc_type_view_891
+ __ZZN29AppleThunderboltSATDevicePort4openEiiiP4procE20kalloc_type_view_477
+ __ZZN29AppleThunderboltSATDevicePort5closeEiiiP4procE20kalloc_type_view_518
+ _devfs_remove
- __ZL31getDefaultClientDataQueueLengthv
- __ZN29AppleThunderboltSATDevicePort12fMaxDevportsE
- __ZN29AppleThunderboltSATDevicePort9fDevPortsE
- __ZZN29AppleThunderboltSATConnection17newControlCommandEvE21kalloc_type_view_1366
- __ZZN29AppleThunderboltSATConnection17rxCommandCallbackEPviP27IOThunderboltReceiveCommandE21kalloc_type_view_1202
- __ZZN29AppleThunderboltSATConnection17rxCommandCallbackEPviP27IOThunderboltReceiveCommandE21kalloc_type_view_1208
- __ZZN29AppleThunderboltSATConnection22destroyControlCommandsEvE21kalloc_type_view_1338
- __ZZN29AppleThunderboltSATDevicePort4openEiiiP4procE20kalloc_type_view_230
- __ZZN29AppleThunderboltSATDevicePort5closeEiiiP4procE20kalloc_type_view_260
CStrings:
+ "1.0.110"
+ "12111112122212121111111221"
+ "12111112122212121111121"
+ "125.80.3"
+ "18:33:51"
+ "212121222"
+ "AppleThunderboltSATGlobals() sat-vsa is %s"
+ "Dec 11 2026"
+ "LinkDevice: routerID %d portID %d - remote ring mask is invalid, looks like VSA mode is not active on the capturing side (sat-vsa=0 or unsupported build)"
+ "SATClientDataQueue<%p>::%s discarding a stale abort request\n"
+ "SATClientDataQueue<%p>::initParams - ERROR: IOLockAlloc failed\n"
+ "SATClientDataQueue<%p>::wait_for_data returns without data (aborted by STOP_WAIT), sleep_counter: %llu\n"
+ "SATDeviceNode::fetch_queue_entry: unusable queue entry; queue is unrecoverable.\n"
+ "SATDeviceNode::uio_read_wrapper: queue is unrecoverable, refusing to read; reset or reopen this traceport to recover.\n"
+ "SATDevicePort<%p>::destroy_device - ERROR %d cdev callback(s) still in flight, giving up\n"
+ "SATDevicePort<%p>::open - data queue is gone, dev=0x%x\n"
+ "SATLinkDevice::start - VSA mode disabled (sat-vsa=0 boot-arg set), skipping initialization\n"
+ "SATLinkDevice<%p>::activateInternal WARNING: remote ring mask is invalid - looks like VSA mode is not active on the capturing side (sat-vsa=0 or unsupported build). routerID %d, portID %d, remote_tx_mask=%u, remote_rx_mask=%u"
+ "SATTracePort<%p>::read, data queue not (yet) available, provider: %p, buffers %p.\n"
+ "no fActiveConsumers"
- "1.0.101"
- "113"
- "1211111212221212111111122"
- "1211111212221212111112"
- "21212"
- "21:31:19"
- "AppleThunderboltSATGlobals() sat-vsa is enabled"
- "Aug 13 2026"
- "LinkDevice: routerID %d portID %d - remote ring mask is invalid, looks like sat-vsa=1 boot-arg missing on the capturing side"
- "SATLinkDevice::start - VSA mode disabled (sat-vsa boot-arg not set), skipping initialization\n"
- "SATLinkDevice<%p>::activateInternal WARNING: looks like sat-vsa=1 boot-arg missing on the capturing side. routerID %d, portID %d, remote_tx_mask=%u, remote_rx_mask=%u"
- "SATTracePort<%p>::read, data queue not (yet) available, provider: %p, uio_buffer %p.\n"
- "default data queue len is 10"
- "default data queue len is 4096"
- "set default value of sat_sysctl_lossless_rx to 1"
```
