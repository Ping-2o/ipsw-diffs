## powerd

> `/System/Library/CoreServices/powerd.bundle/powerd`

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

```diff

-2043.2.2.0.0
-  __TEXT.__text: 0x77f20
-  __TEXT.__auth_stubs: 0x1bf0
-  __TEXT.__objc_stubs: 0x5900
-  __TEXT.__objc_methlist: 0x2c6c
+2043.80.8.0.0
+  __TEXT.__text: 0x798c8
+  __TEXT.__auth_stubs: 0x1c30
+  __TEXT.__objc_stubs: 0x5ca0
+  __TEXT.__objc_methlist: 0x2dd4
   __TEXT.__const: 0x540
-  __TEXT.__cstring: 0x6ead
-  __TEXT.__objc_methname: 0x720c
-  __TEXT.__oslogstring: 0xe213
+  __TEXT.__cstring: 0x6f7b
+  __TEXT.__objc_methname: 0x76dd
+  __TEXT.__oslogstring: 0xe564
   __TEXT.__objc_classname: 0x3f3
-  __TEXT.__objc_methtype: 0xaa0
-  __TEXT.__gcc_except_tab: 0x4fc
+  __TEXT.__objc_methtype: 0xaa4
+  __TEXT.__gcc_except_tab: 0x54c
   __TEXT.__dlopen_cstrs: 0x300
   __TEXT.__ustring: 0x10
-  __TEXT.__unwind_info: 0x1698
-  __DATA_CONST.__const: 0x26c0
-  __DATA_CONST.__cfstring: 0x76c0
+  __TEXT.__unwind_info: 0x1708
+  __DATA_CONST.__const: 0x26f0
+  __DATA_CONST.__cfstring: 0x77e0
   __DATA_CONST.__objc_classlist: 0xe8
   __DATA_CONST.__objc_protolist: 0x60
   __DATA_CONST.__objc_imageinfo: 0x8

   __DATA_CONST.__objc_arraydata: 0x278
   __DATA_CONST.__objc_dictobj: 0x168
   __DATA_CONST.__objc_arrayobj: 0x390
-  __DATA_CONST.__auth_got: 0xe08
+  __DATA_CONST.__auth_got: 0xe28
   __DATA_CONST.__got: 0x3c0
   __DATA_CONST.__auth_ptr: 0x38
-  __DATA.__objc_const: 0x56b0
-  __DATA.__objc_selrefs: 0x1c30
-  __DATA.__objc_ivar: 0x3d4
+  __DATA.__objc_const: 0x5808
+  __DATA.__objc_selrefs: 0x1d18
+  __DATA.__objc_ivar: 0x3f0
   __DATA.__objc_data: 0x910
-  __DATA.__data: 0xbbc
-  __DATA.__bss: 0xdd8
+  __DATA.__data: 0xbb4
+  __DATA.__bss: 0xdd0
   __DATA.__common: 0x1270
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreMotion.framework/CoreMotion

   - /usr/lib/libbsm.0.dylib
   - /usr/lib/libenergytrace.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 3952FA41-5A9F-3A12-AC3A-FBEEA80CA7F3
-  Functions: 2649
-  Symbols:   575
-  CStrings:  4074
+  UUID: FF3E3F77-26E0-3482-BC3E-5AAE7933C0A1
+  Functions: 2690
+  Symbols:   579
+  CStrings:  4138
 
Symbols:
+ _IOPMScheduleUserActivityLevelNotificationWithTimeout
+ _MKBGetDeviceLockState
+ __CFPreferencesSetMultipleWithContainer
+ _objc_setProperty_nonatomic
CStrings:
+ "%@: collecting (connState=%u ncrs=%@ connChanged=%d ncrChanged=%d)"
+ ":apsd"
+ "@24@0:8^{?=IIb1b1b1b1b1iiiiiiQiiiiiiQIiiQiii@@@qi@@QI^{?}}16"
+ "CSPN: Skipping update state for client %@ (Trial sendCSPNStatusUpdateToAPSD is off)"
+ "CSPN: Trial sendCSPNStatusUpdateToAPSD turned off. Update state for client %@ to %d"
+ "CSPNActivityClassifieriOS"
+ "CoreSmartPowerNap: ActivityLevel: %llu"
+ "CoreSmartPowerNap: Failed to register for UserActivityLevel updates"
+ "CoreSmartPowerNap: Trial %@ = %d (iPad %d)"
+ "CoreSmartPowerNap: activity stayed non-zero for %.1fs - counting as interruption"
+ "Current ports %@"
+ "DataCollectOnNotChargingReasonChange"
+ "Failed to initialize new pack data (packId=%u status=0x%x)"
+ "Failed to retrieve feature flags (packId=%u status=0x%x)"
+ "Failed to write to CFPreferences (status=0x%x)"
+ "FeatureFlags"
+ "IONVRAM-SYNCNOW-PROPERTY"
+ "Initial active state %@ for registryID %llu"
+ "Not initializing due to auth not passing (packId=%u failedAuthServiceFlags=%llx)"
+ "Reported failed-auth health data (packId=%u serviceFlags=0x%llx serviceState=%d ncc=%d)"
+ "Retrieved feature flags (packId=%u flags=0x%llx status=0x%x)"
+ "Sender not entitled to read battery heatmap data\n"
+ "Sender not entitled to read cycle count data\n"
+ "T@\"NSMutableDictionary\",&,N,V_lastNotChargingReasons"
+ "T@\"NSMutableDictionary\",&,N,V_ports"
+ "T@\"NSObject<OS_dispatch_source>\",&,N,V_activity_interruption_debounce_timer"
+ "TB,N,V_collectOnNCRChange"
+ "TB,V_activity_level_inactive"
+ "TB,V_activity_level_trigger_enabled"
+ "TB,V_screen_locked"
+ "TB,V_send_status_to_apsd"
+ "_activity_interruption_debounce_timer"
+ "_activity_level_inactive"
+ "_activity_level_trigger_enabled"
+ "_collectOnNCRChange"
+ "_lastNotChargingReasons"
+ "_ports"
+ "_screen_locked"
+ "_send_status_to_apsd"
+ "active"
+ "activityInterruptionDebounceSeconds"
+ "activity_interruption_debounce_timer"
+ "activity_level_inactive"
+ "activity_level_trigger_enabled"
+ "cancelActivityInterruptionDebounceTimer"
+ "collectOnNCRChange"
+ "hasSuffix:"
+ "i32@0:8@\"NSDictionary\"16^{?=IIb1b1b1b1b1iiiiiiQiiiiiiQIiiQiii@@@qi@@QI^{?}}24"
+ "i32@0:8@16^{?=IIb1b1b1b1b1iiiiiiQiiiiiiQIiiQiii@@@qi@@QI^{?}}24"
+ "i32@0:8^{?=IIb1b1b1b1b1iiiiiiQiiiiiiQIiiQiii@@@qi@@QI^{?}}16^@24"
+ "iosActivityClassifierEnabled"
+ "isAPSDClientIdentifier:"
+ "isActivityLevelTriggerEnabled"
+ "isKeybagLocked"
+ "lastNotChargingReasons"
+ "messageType: kIOMessageServicePropertyChange active: %@ for registryID: %llu"
+ "portInfoForKey:"
+ "ports"
+ "registerForUserActivityLevelNotifications"
+ "registerForUserActivityLevelNotificationsIfEnabled"
+ "resetAPSDClientsToOff"
+ "scheduleActivityInterruptionDebounce"
+ "screen_locked"
+ "sendCSPNStatusUpdateToAPSD"
+ "send_status_to_apsd"
+ "serviceStateFusionGetFromPacks:"
+ "setActivity_interruption_debounce_timer:"
+ "setActivity_level_inactive:"
+ "setActivity_level_trigger_enabled:"
+ "setCollectOnNCRChange:"
+ "setLastNotChargingReasons:"
+ "setPorts:"
+ "setScreen_locked:"
+ "setSend_status_to_apsd:"
+ "shouldSendStateToClient:"
+ "updateCombinedInactiveStateIfNeeded"
+ "updateUserActivityLevel:"
+ "v24@?0Q8Q16"
- "@24@0:8^{?=IIb1b1b1b1b1iiiiiiQiiiiiiQIiiQiii@@@qi@@I^{?}}16"
- "AppleARMPMUPowerSource"
- "Connected state changed to %u"
- "Current date roles %@"
- "Failed to initialize new pack data (packId=%u)"
- "Setting NCCP cycle count based filtering to %d\n"
- "Setting NCCP cycle count based filtering to false\n"
- "T@\"NSMutableDictionary\",&,N,V_dataRole"
- "_dataRole"
- "failed to read battery feature flags rc:0x%x\n"
- "i32@0:8@\"NSDictionary\"16^{?=IIb1b1b1b1b1iiiiiiQiiiiiiQIiiQiii@@@qi@@I^{?}}24"
- "i32@0:8@16^{?=IIb1b1b1b1b1iiiiiiQiiiiiiQIiiQiii@@@qi@@I^{?}}24"
- "i32@0:8^{?=IIb1b1b1b1b1iiiiiiQiiiiiiQIiiQiii@@@qi@@I^{?}}16^@24"
- "setDataRole:"
```
