## spaceattributiond

> `/System/Library/PrivateFrameworks/SpaceAttribution.framework/spaceattributiond`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__got`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-496.0.1.0.0
-  __TEXT.__text: 0x3fa64
-  __TEXT.__auth_stubs: 0xa00
-  __TEXT.__objc_stubs: 0x7660
-  __TEXT.__objc_methlist: 0x2f50
+499.80.3.0.0
+  __TEXT.__text: 0x40cd0
+  __TEXT.__auth_stubs: 0xa20
+  __TEXT.__objc_stubs: 0x78e0
+  __TEXT.__objc_methlist: 0x3010
   __TEXT.__const: 0x228
-  __TEXT.__gcc_except_tab: 0x1800
-  __TEXT.__cstring: 0x359d
-  __TEXT.__oslogstring: 0x57e6
+  __TEXT.__gcc_except_tab: 0x15e0
+  __TEXT.__cstring: 0x371e
+  __TEXT.__oslogstring: 0x5a73
   __TEXT.__objc_classname: 0x2f4
-  __TEXT.__objc_methname: 0x8a2a
-  __TEXT.__objc_methtype: 0x1192
-  __TEXT.__unwind_info: 0xe58
-  __DATA_CONST.__const: 0x17e0
-  __DATA_CONST.__cfstring: 0x2d80
+  __TEXT.__objc_methname: 0x8d39
+  __TEXT.__objc_methtype: 0x11cb
+  __TEXT.__unwind_info: 0xe78
+  __DATA_CONST.__const: 0x1830
+  __DATA_CONST.__cfstring: 0x2e60
   __DATA_CONST.__objc_classlist: 0x158
   __DATA_CONST.__objc_protolist: 0x30
   __DATA_CONST.__objc_imageinfo: 0x8

   __DATA_CONST.__objc_arraydata: 0x168
   __DATA_CONST.__objc_dictobj: 0x50
   __DATA_CONST.__objc_arrayobj: 0xa8
-  __DATA_CONST.__auth_got: 0x510
+  __DATA_CONST.__auth_got: 0x520
   __DATA_CONST.__got: 0x2b0
   __DATA_CONST.__auth_ptr: 0x8
-  __DATA.__objc_const: 0x45b0
-  __DATA.__objc_selrefs: 0x2320
-  __DATA.__objc_ivar: 0x370
+  __DATA.__objc_const: 0x46a0
+  __DATA.__objc_selrefs: 0x23b8
+  __DATA.__objc_ivar: 0x384
   __DATA.__objc_data: 0xd70
   __DATA.__data: 0x250
   __DATA.__bss: 0x210

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 662B5858-69D2-30EC-809F-586D7A58989A
-  Functions: 1471
-  Symbols:   246
-  CStrings:  2774
+  UUID: 9938076B-AFB2-368A-AC33-929785698AB3
+  Functions: 1498
+  Symbols:   248
+  CStrings:  2835
 
Symbols:
+ _objc_release_x2
+ _setiopolicy_np
CStrings:
+ "%s: No counters output pointer was provided"
+ "%s: No path was provided"
+ "+[SASupport getAtimeUpdateCountersForPath:info:]"
+ "-[SAHelper registerPaths:reply:]_block_invoke"
+ "-[SAHelper unregisterPaths:reply:]_block_invoke"
+ "A-Time"
+ "END: VCC Details"
+ "FAILED to send A-Time counters telemetry\n"
+ "FSyncUpdateCount"
+ "Failed to GET atime update counters for %s with error %d (%s)"
+ "Failed to set IOPOL_ATIME_UPDATES_OFF: %s"
+ "Initial run. Set initial lastEventId, atime counters and abort."
+ "No kFSyncUpdateCount found"
+ "No kReclaimUpdateCount found"
+ "ReclaimUpdateCount"
+ "START: VCC Details"
+ "Skipping VCC details, capacity (%ld) exceeds the sized total (%llu)"
+ "Skipping VCC details, capacity: %ld"
+ "T@\"NSMutableDictionary\",&,V_fsyncUpdateCount"
+ "T@\"NSMutableDictionary\",&,V_lastFsyncUpdateCount"
+ "T@\"NSMutableDictionary\",&,V_lastReclaimUpdateCount"
+ "T@\"NSMutableDictionary\",&,V_reclaimUpdateCount"
+ "Tq,V_unbilledCloneSize"
+ "VCC bundle not present in results, skipping VCC details"
+ "VCC details - capacity: %ld, system reserved: %llu, total: %llu"
+ "VCC is supported but sharedStorage is nil, skipping VCC details"
+ "_fsyncUpdateCount"
+ "_lastFsyncUpdateCount"
+ "_lastReclaimUpdateCount"
+ "_reclaimUpdateCount"
+ "_unbilledCloneSize"
+ "a"
+ "addToVCCDetails:key:"
+ "addUnbilledCloneSize:forClone:clonesData:"
+ "addUnbilledSiblings:billedInodeID:cloneSize:onCloneData:"
+ "addVCCDetails"
+ "com.apple.SAHelper.dynamicRegistrationQueue"
+ "com.apple.camera.vcc.capacity"
+ "com.apple.camera.vcc.systemReserved"
+ "dynamicRegistrationQueue"
+ "fsyncUpdateCount"
+ "fsyncUpdateCount %@"
+ "getAtimeUpdateCountersForPath:info:"
+ "i32@0:8@16^{?=QQ}24"
+ "initialCapacity"
+ "isBillable"
+ "lastFsyncUpdateCount"
+ "lastReclaimUpdateCount"
+ "reclaimUpdateCount"
+ "reclaimUpdateCount %@"
+ "setFsyncUpdateCount:"
+ "setLastFsyncUpdateCount:"
+ "setLastReclaimUpdateCount:"
+ "setReclaimUpdateCount:"
+ "setUnbilledCloneSize:"
+ "sharedStorage"
+ "spi_unbilled_clone_size"
+ "total_unbilled_clone_size"
+ "unbilledCloneSize"
+ "updateATimeCountersForVolPath:reset:"
+ "v32@?0@\"NSNumber\"8@\"NSString\"16^B24"
+ "v40@0:8q16@24@32"
+ "v48@0:8@16Q24Q32@40"
- "Initial run. Set initial lastEventId and abort."
- "dynamicRegistrationLock"
```
