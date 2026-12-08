## CoreRepairCore

> `/System/Library/PrivateFrameworks/CoreRepairCore.framework/CoreRepairCore`

```diff

-1307.2.4.0.0
-  __TEXT.__text: 0x9a280
-  __TEXT.__objc_methlist: 0x4f64
-  __TEXT.__const: 0x850
-  __TEXT.__cstring: 0x7e70
-  __TEXT.__oslogstring: 0xa4a8
-  __TEXT.__gcc_except_tab: 0x19e8
-  __TEXT.__unwind_info: 0x1658
+1307.60.23.0.0
+  __TEXT.__text: 0x9dd44
+  __TEXT.__objc_methlist: 0x512c
+  __TEXT.__const: 0x888
+  __TEXT.__cstring: 0x8193
+  __TEXT.__oslogstring: 0xa99f
+  __TEXT.__gcc_except_tab: 0x1afc
+  __TEXT.__unwind_info: 0x1718
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xe40
-  __DATA_CONST.__objc_classlist: 0x3c8
+  __DATA_CONST.__const: 0xf58
+  __DATA_CONST.__objc_classlist: 0x3e0
   __DATA_CONST.__objc_catlist: 0x28
   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x28f0
+  __DATA_CONST.__objc_selrefs: 0x2998
   __DATA_CONST.__objc_protorefs: 0x30
-  __DATA_CONST.__objc_superrefs: 0x240
-  __DATA_CONST.__objc_arraydata: 0xee0
-  __DATA_CONST.__got: 0x6e0
-  __AUTH_CONST.__const: 0x5e0
-  __AUTH_CONST.__cfstring: 0x9520
-  __AUTH_CONST.__objc_const: 0x7668
-  __AUTH_CONST.__objc_intobj: 0x3f0
+  __DATA_CONST.__objc_superrefs: 0x250
+  __DATA_CONST.__objc_arraydata: 0xee8
+  __DATA_CONST.__got: 0x738
+  __AUTH_CONST.__const: 0x660
+  __AUTH_CONST.__cfstring: 0x98a0
+  __AUTH_CONST.__objc_const: 0x78f0
+  __AUTH_CONST.__objc_intobj: 0x408
   __AUTH_CONST.__objc_dictobj: 0x1e0
-  __AUTH_CONST.__objc_arrayobj: 0xb40
-  __AUTH_CONST.__auth_got: 0xbe0
-  __AUTH.__objc_data: 0x1680
-  __DATA.__objc_ivar: 0x3a4
+  __AUTH_CONST.__objc_arrayobj: 0xb58
+  __AUTH_CONST.__auth_got: 0xbf8
+  __AUTH.__objc_data: 0x1770
+  __DATA.__objc_ivar: 0x3b4
   __DATA.__data: 0x6b8
-  __DATA.__bss: 0x1c0
+  __DATA.__bss: 0x238
   __DATA.__common: 0x28
   __DATA_DIRTY.__objc_data: 0xf50
-  __DATA_DIRTY.__bss: 0x1b0
+  __DATA_DIRTY.__bss: 0x1c0
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/Frameworks/IOKit.framework/Versions/A/IOKit

   - /usr/lib/libobjc.A.dylib
   - /usr/lib/updaters/libSavageRestoreInfo_iOS.dylib
   - /usr/lib/updaters/libSavageUpdater_iOS.dylib
-  Functions: 2783
-  Symbols:   697
-  CStrings:  2629
+  Functions: 2851
+  Symbols:   714
+  CStrings:  2686
 
Symbols:
+ _CRShipModeDDMStateWireValue
+ _NSCalendarIdentifierGregorian
+ _NSClassFromString
+ _NSURLErrorDomain
+ _OBJC_CLASS_$_CRShipModeDDMStatus
+ _OBJC_CLASS_$_NSCalendar
+ _OBJC_METACLASS_$_CRShipModeDDMStatus
+ _kCRNetworkRetryDelaySeconds
+ _kCRNetworkRetryMaxAttempts
+ _kCRNetworkRetryWindowSeconds
+ _kMAOptionsBAACertType
+ _kMAOptionsBAACertTypeMFi
+ _kMAOptionsBAAMFiProperties
+ _kMAOptionsBAAOIDMFiAccessoryProperties
+ _kMAOptionsBAAValidity
+ _objc_retain_x10
+ _objc_retain_x7
CStrings:
+ "%s exit: challenge: %@, outSignature: %@, outDeviceNonce: %@, typeInfo: %@, outError: %@"
+ "(null)"
+ "(nullptr)"
+ "+[CRUtils shouldRetryNetworkError:attempt:startedAtClock:]"
+ "/usr/lib/updaters/libVelozUpdater.dylib"
+ "AppleGasGaugeBeadsUpdate"
+ "BMFVersion"
+ "Battery FW version dict: %@"
+ "CRShipModeBatteryClient: fetch ship-mode undo-in-progress plumbing failure: %s"
+ "CRShipModeBatteryClient: ignoring proxyProvider seam outside a test process"
+ "CRShipModeDDMStatus: fetchShipModeResumeState failed (attempt %lu/%lu): %{public}s"
+ "CRShipModeDDMStatus: fetchShipModeUndoInProgress failed (attempt %lu/%lu): %{public}s"
+ "CRShipModeDDMStatus: no ship-charge-limit state (0x%08x); ship mode not applicable"
+ "CRShipModeDDMStatus: reporting state=%{public}@"
+ "CRShipModeDDMStatus: shipped=%d chainInFlight=%d chainFailed=%d cannotShip=%d undoInProgress=%d → reporting state=%{public}@"
+ "CRShipModeServerNotifier: ignoring proxyProvider seam outside a test process; opening a real XPC connection"
+ "ConfigBaseID"
+ "DNVD1Bank1ID"
+ "DNVD2Bank1ID"
+ "Failed to get battery FW version info, error: %@"
+ "Failed to get keyBlob"
+ "Failed to load libVelozUpdater"
+ "Failed to open Veloz updater dylib"
+ "Failed to request MFi cert: %@"
+ "Failed to resolve Veloz symbols"
+ "GracePeriod"
+ "Instantiating CRVelozUpdater"
+ "No certificates returned"
+ "PART_CAMERA_CONTROL"
+ "Requesting MFi cert with validity: %@ minutes"
+ "RequireLTHMigration"
+ "Set sensor power failed: %d"
+ "Set sensor power to %d successfully"
+ "Unable to get ClaimDataClasses"
+ "Unable to read Area51 identifier:%@"
+ "Underlying battery controller is Veloz"
+ "Veloz"
+ "VelozGetBoardIdFromDT"
+ "VelozUpdaterCopyFirmwareWithLogging"
+ "VelozUpdaterCreate"
+ "VelozUpdaterCreate failed"
+ "VelozUpdaterCreateRequestWithLogging"
+ "VelozUpdaterExecCommand"
+ "VelozUpdaterGetInfo is not supported or missing arguments"
+ "VelozUpdaterIsDone"
+ "XCTestCase"
+ "[%s] retry window closed after %{public}.0fs (attempt %{public}lu/%{public}lu); failing instead of retrying"
+ "isVelozUpdateRequired"
+ "kCFErrorDomainCFNetwork"
+ "normal"
+ "notApplicable"
+ "preparing"
+ "reverting"
+ "seacookieLTH"
+ "shippable"
+ "v20@?0B8@\"NSError\"12"
+ "validity"
```
