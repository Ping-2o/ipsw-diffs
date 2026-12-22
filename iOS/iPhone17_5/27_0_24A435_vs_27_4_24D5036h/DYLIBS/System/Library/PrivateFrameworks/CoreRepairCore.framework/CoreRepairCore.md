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
+1307.80.9.0.0
+  __TEXT.__text: 0x9fc04
+  __TEXT.__objc_methlist: 0x51b4
+  __TEXT.__const: 0x888
+  __TEXT.__cstring: 0x847f
+  __TEXT.__oslogstring: 0xab14
+  __TEXT.__gcc_except_tab: 0x1bac
+  __TEXT.__unwind_info: 0x1758
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0xe40
-  __DATA_CONST.__objc_classlist: 0x3c8
+  __DATA_CONST.__const: 0xfd8
+  __DATA_CONST.__objc_classlist: 0x3e8
   __DATA_CONST.__objc_catlist: 0x28
   __DATA_CONST.__objc_protolist: 0x78
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x28f0
+  __DATA_CONST.__objc_selrefs: 0x2a08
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
+  __DATA_CONST.__got: 0x750
+  __AUTH_CONST.__const: 0x660
+  __AUTH_CONST.__cfstring: 0x9be0
+  __AUTH_CONST.__objc_const: 0x7980
+  __AUTH_CONST.__objc_intobj: 0x408
   __AUTH_CONST.__objc_dictobj: 0x1e0
-  __AUTH_CONST.__objc_arrayobj: 0xb40
-  __AUTH_CONST.__auth_got: 0xbe0
-  __AUTH.__objc_data: 0x1680
-  __DATA.__objc_ivar: 0x3a4
+  __AUTH_CONST.__objc_arrayobj: 0xb58
+  __AUTH_CONST.__auth_got: 0xc10
+  __AUTH.__objc_data: 0x17c0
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

   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libamsupport.dylib
   - /usr/lib/libauthinstall.dylib
+  - /usr/lib/libcompression.dylib
   - /usr/lib/libimage4.dylib
   - /usr/lib/libobjc.A.dylib
   - /usr/lib/updaters/libSavageRestoreInfo_iOS.dylib
   - /usr/lib/updaters/libSavageUpdater_iOS.dylib
-  UUID: 9ADC4ED6-9918-3585-9C20-7C7E149A488B
-  Functions: 2783
-  Symbols:   697
-  CStrings:  2629
+  UUID: E57C1F74-12EB-393D-985E-D8B638E658CB
+  Functions: 2874
+  Symbols:   728
+  CStrings:  2724
 
Symbols:
+ _CRAST2AuthenticationErrorDomain
+ _CRShipModeDDMStateWireValue
+ _NSCalendarIdentifierGregorian
+ _NSClassFromString
+ _NSURLErrorDomain
+ _OBJC_CLASS_$_CRAST2Authentication
+ _OBJC_CLASS_$_CRShipModeDDMStatus
+ _OBJC_CLASS_$_NSCalendar
+ _OBJC_METACLASS_$_CRAST2Authentication
+ _OBJC_METACLASS_$_CRShipModeDDMStatus
+ _SecCertificateGetTypeID
+ _SecKeyCreateSignature
+ _compression_encode_buffer
+ _kCFBundleVersionKey
+ _kCRAST2HeaderCert
+ _kCRAST2HeaderSignature
+ _kCRAST2HeaderTime
+ _kCRAST2HeaderUserAgent
+ _kCRAST2HeaderVersion
+ _kCRNetworkRetryDelaySeconds
+ _kCRNetworkRetryMaxAttempts
+ _kCRNetworkRetryWindowSeconds
+ _kMAOptionsBAACertType
+ _kMAOptionsBAACertTypeMFi
+ _kMAOptionsBAAMFiProperties
+ _kMAOptionsBAAOIDMFiAccessoryProperties
+ _kMAOptionsBAAOIDProductType
+ _kMAOptionsBAAValidity
+ _kSecKeyAlgorithmECDSASignatureMessageX962SHA256
+ _objc_retain_x10
+ _objc_retain_x7
CStrings:
+ "%02x"
+ "%@=%@"
+ "%lld"
+ "%s exit: challenge: %@, outSignature: %@, outDeviceNonce: %@, typeInfo: %@, outError: %@"
+ "%s: DeviceIdentity failed: %@"
+ "%s: DeviceIdentity timed out after %llds"
+ "%s: Failed to encode certificate"
+ "%s: No certificates returned in certificates array"
+ "%s: Requesting BAA certificate from DeviceIdentity"
+ "%s: SecKeyCreateSignature failed: %@"
+ "%s: Successfully generated BAA authentication headers (time: %@)"
+ "(null)"
+ "(nullptr)"
+ "+[CRAST2Authentication baaHeadersForBody:osVersion:error:]"
+ "+[CRAST2Authentication issueBAACredentials:certificates:error:]"
+ "+[CRUtils shouldRetryNetworkError:attempt:startedAtClock:]"
+ "-----END CERTIFICATE-----"
+ "."
+ "/usr/lib/updaters/libVelozUpdater.dylib"
+ "AppleGasGaugeBeadsUpdate"
+ "BMFVersion"
+ "Battery FW version dict: %@"
+ "BuildVersion"
+ "CFBundleShortVersionString"
+ "CRShipModeBatteryClient: fetch ship-mode undo-in-progress plumbing failure: %s"
+ "CRShipModeBatteryClient: ignoring proxyProvider seam outside a test process"
+ "CRShipModeDDMStatus: fetchShipModeResumeState failed (attempt %lu/%lu): %{public}s"
+ "CRShipModeDDMStatus: fetchShipModeUndoInProgress failed (attempt %lu/%lu): %{public}s"
+ "CRShipModeDDMStatus: no ship-charge-limit state (0x%08x); ship mode not applicable"
+ "CRShipModeDDMStatus: reporting state=%{public}@"
+ "CRShipModeDDMStatus: shipped=%d chainInFlight=%d chainFailed=%d cannotShip=%d undoInProgress=%d → reporting state=%{public}@"
+ "CRShipModeServerNotifier: ignoring proxyProvider seam outside a test process; opening a real XPC connection"
+ "Canonical string for digest: %@"
+ "ConfigBaseID"
+ "DNVD1Bank1ID"
+ "DNVD2Bank1ID"
+ "DeviceClass"
+ "DeviceIdentity BAA issuance timed out after %llds"
+ "DeviceIdentity returned no private key"
+ "Failed to encode certificate for header"
+ "Failed to get battery FW version info, error: %@"
+ "Failed to get keyBlob"
+ "Failed to load libVelozUpdater"
+ "Failed to open Veloz updater dylib"
+ "Failed to read defaults data: %@"
+ "Failed to request MFi cert: %@"
+ "Failed to resolve Veloz symbols"
+ "GracePeriod"
+ "Instantiating CRVelozUpdater"
+ "No certificates returned"
+ "No valid certificate returned by DeviceIdentity"
+ "No valid leaf certificate found in certificates"
+ "OS/%@; osVersion/%@ Device/%@; AST/1.7; BuildVersion/%@; %@/%@"
+ "OSVersion"
+ "PART_CAMERA_CONTROL"
+ "ProductVersion"
+ "Requesting MFi cert with validity: %@ minutes"
+ "RequireLTHMigration"
+ "SecKeyCreateSignature failed"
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
+ "com.apple.corerepair.ast2auth"
+ "isVelozUpdateRequired"
+ "j9Th5smJpdztHwc+i39zIg"
+ "kCFErrorDomainCFNetwork"
+ "normal"
+ "notApplicable"
+ "osVersion"
+ "preparing"
+ "reverting"
+ "seacookieLTH"
+ "shippable"
+ "unknown"
+ "v20@?0B8@\"NSError\"12"
+ "v32@?0^{__SecKey=}8@\"NSArray\"16@\"NSError\"24"
+ "validity"
+ "x-apple-baa-cert"
+ "x-apple-baa-sig"
+ "x-apple-baa-time"
+ "x-apple-baa-version"
+ "|"
```
