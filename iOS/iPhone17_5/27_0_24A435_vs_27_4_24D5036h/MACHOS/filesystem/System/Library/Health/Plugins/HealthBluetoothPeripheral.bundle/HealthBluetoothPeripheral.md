## HealthBluetoothPeripheral

> `/System/Library/Health/Plugins/HealthBluetoothPeripheral.bundle/HealthBluetoothPeripheral`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-7027.0.72.2.7
-  __TEXT.__text: 0x3eda8
-  __TEXT.__auth_stubs: 0x840
-  __TEXT.__objc_stubs: 0x62e0
-  __TEXT.__objc_methlist: 0x3e6c
-  __TEXT.__const: 0x1a0
-  __TEXT.__cstring: 0x26b6
-  __TEXT.__oslogstring: 0x58e6
+7027.3.6.0.0
+  __TEXT.__text: 0x40650
+  __TEXT.__auth_stubs: 0x850
+  __TEXT.__objc_stubs: 0x63c0
+  __TEXT.__objc_methlist: 0x3f84
+  __TEXT.__const: 0x1a8
+  __TEXT.__cstring: 0x2745
+  __TEXT.__oslogstring: 0x5b07
   __TEXT.__objc_classname: 0xb5f
-  __TEXT.__objc_methname: 0x9c9d
-  __TEXT.__objc_methtype: 0x2e97
-  __TEXT.__gcc_except_tab: 0xad4
-  __TEXT.__unwind_info: 0x10a8
-  __DATA_CONST.__const: 0x12e8
-  __DATA_CONST.__cfstring: 0x22e0
+  __TEXT.__objc_methname: 0x9fea
+  __TEXT.__objc_methtype: 0x2e98
+  __TEXT.__gcc_except_tab: 0xb40
+  __TEXT.__unwind_info: 0x1138
+  __DATA_CONST.__const: 0x13b8
+  __DATA_CONST.__cfstring: 0x2340
   __DATA_CONST.__objc_classlist: 0x1b8
   __DATA_CONST.__objc_protolist: 0x188
   __DATA_CONST.__objc_imageinfo: 0x8

   __DATA_CONST.__objc_intobj: 0x600
   __DATA_CONST.__objc_arraydata: 0x98
   __DATA_CONST.__objc_arrayobj: 0x18
-  __DATA_CONST.__auth_got: 0x430
-  __DATA_CONST.__got: 0x478
-  __DATA.__objc_const: 0x7810
-  __DATA.__objc_selrefs: 0x2288
-  __DATA.__objc_ivar: 0x5a8
+  __DATA_CONST.__auth_got: 0x438
+  __DATA_CONST.__got: 0x460
+  __DATA.__objc_const: 0x78d8
+  __DATA.__objc_selrefs: 0x2318
+  __DATA.__objc_ivar: 0x5bc
   __DATA.__objc_data: 0x1130
   __DATA.__data: 0x1280
   __DATA.__bss: 0x50

   - /System/Library/Frameworks/HealthKit.framework/HealthKit
   - /System/Library/Frameworks/Security.framework/Security
   - /System/Library/Frameworks/UserNotifications.framework/UserNotifications
-  - /System/Library/PrivateFrameworks/BacklightServices.framework/BacklightServices
   - /System/Library/PrivateFrameworks/HealthDaemon.framework/HealthDaemon
   - /System/Library/PrivateFrameworks/HealthDaemonFoundation.framework/HealthDaemonFoundation
   - /System/Library/PrivateFrameworks/NanoPreferencesSync.framework/NanoPreferencesSync

   - /System/Library/PrivateFrameworks/SpringBoardServices.framework/SpringBoardServices
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: A068CB27-932E-3D0A-AC37-E883A5F27CAE
-  Functions: 1709
-  Symbols:   435
-  CStrings:  2666
+  UUID: AE57FC3E-B46A-32B0-A280-541D0D30899C
+  Functions: 1753
+  Symbols:   433
+  CStrings:  2700
 
Symbols:
+ _HKConnectedGymIsMutedToday
+ _NSCalendarDayChangedNotification
+ _kHKConnectedGymPreferencesNFCDetectionMode
- _OBJC_CLASS_$_BLSAssertion
- _OBJC_CLASS_$_BLSDisableLowerGestureAttribute
- _OBJC_CLASS_$_BLSDurationAttribute
- _OBJC_CLASS_$_BLSForceActiveAttribute
- _OBJC_CLASS_$_BLSPreventBacklightIdleAttribute
CStrings:
+ "%{public}@: Alert activation pending, chaining the handler"
+ "%{public}@: Alert already active, continuing with the handler"
+ "%{public}@: Removing user notification to launch app"
+ "%{public}@: Workout app was not opened to continue paired handoff, cancelling handoff"
+ "%{public}@: dequeuing remote pairing payload"
+ "%{public}@: enqueuing remote pairing payload while waiting for app launch"
+ "%{public}@: ignoring remote error for a different session"
+ "-[HBPGymKitSettings _resolutionQueue_setNFCAlwaysOnPreferenceIfNecessary]"
+ "Calendar day changed. Updating NFC always on preference"
+ "GymKit detection disabled by user; turning off NFC"
+ "GymKit detection mode %ld disagrees with legacy value %ld; preferring the legacy value"
+ "GymKit muted for today; turning off NFC until end of day"
+ "GymKit user default setting (NPSDomainAccessor, paired watch): mode=%{public}@ legacy=%{public}@"
+ "GymKit user default setting (UserDefaults, no paired watch): mode=%{public}@ legacy=%{public}@"
+ "HBPGymKitRemotePairingNFCSessionID"
+ "Paired Handoff App Launch"
+ "Workout app was not opened to continue paired handoff"
+ "_calendarDayDidChange"
+ "_pairedHandoffAppLaunchTimer"
+ "_queue_alertLaunchedForCurrentPairing"
+ "_queue_appLaunchNotificationIdentifier"
+ "_queue_queuedRemotePayloads"
+ "_queue_resumingPairingAfterAppLaunch"
+ "_resolutionQueue"
+ "assumeLowPowerModeOwnership"
+ "a\xd1"
+ "beginPairedHandoffAppLaunchTimeout"
+ "cancelPairedHandoffAppLaunchTimeout"
+ "errorWithDomain:code:userInfo:"
+ "isEqualToData:"
+ "isPairedHandoffAppLaunchTimerValid"
+ "removeDeliveredNotificationsWithIdentifiers:"
+ "removePendingNotificationsWithIdentifiers:"
+ "resolution"
+ "stateTimersPairedHandoffAppLaunchTimeout:"
+ "unitTest_appLaunchNotificationIdentifier"
+ "unitTest_firePairedHandoffAppLaunchTimeout"
+ "unitTest_isWaitingForAppLaunch"
+ "unitTest_nfcSessionIDData"
+ "unitTest_ownsLowPowerMode"
+ "unitTest_queuedRemotePayloads"
+ "unitTest_receiveRemotePairingError:"
+ "unitTest_receiveRemotePairingPayload:"
+ "unitTest_seedPairedHandoffTagSessionWaitingForAppLaunchWithOOBInfo:"
+ "unitTest_seedVendedTagSessionWithOOBInfo:"
+ "unitTest_setSystemLowPowerModeEnabledOverride:"
+ "unitTest_waitForQueue"
+ "userInfo"
+ "v24@0:8@?<B@?>16"
+ "v24@?0@\"NSData\"8@\"NSError\"16"
- "%{public}@: Acquired backlight assertion %{public}@"
- "%{public}@: Invalidating backlight assertion %{public}@"
- "%{public}@: Unable to acquire backlight assertion %{public}@"
- "-[HBPGymKitSettings _setNFCAlwaysOnPreferenceIfNecessary]"
- "2"
- "@\"BLSAssertion\""
- "Fitness Machine BLE Scanning"
- "GymKit always on user default setting (NPSDomainAccessor, paired watch): %{public}@"
- "GymKit always on user default setting (UserDefaults, no paired watch): %{public}@"
- "_dualBacklightAssertion"
- "acquireWithExplanation:observer:attributes:"
- "disableLowerGesture"
- "forceActive"
- "preventIdle"
- "q\xb1"
- "timeoutAfterInterval:"
```
