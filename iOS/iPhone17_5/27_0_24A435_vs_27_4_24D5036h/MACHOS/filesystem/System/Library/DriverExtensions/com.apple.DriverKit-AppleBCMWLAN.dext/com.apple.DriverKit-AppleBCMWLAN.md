## com.apple.DriverKit-AppleBCMWLAN

> `/System/Library/DriverExtensions/com.apple.DriverKit-AppleBCMWLAN.dext/com.apple.DriverKit-AppleBCMWLAN`

### Sections with Same Size but Changed Content

- `__TEXT.__init_offsets`
- `__TEXT.__const`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__osclassinfo`
- `__DATA_CONST.__auth_got`
- `__DATA_CONST.__got`
- `__DATA.__data`

```diff

-1580.73.0.0.0
-  __TEXT.__text: 0x2914f8
+1587.1.0.0.0
+  __TEXT.__text: 0x2925ac
   __TEXT.__auth_stubs: 0x25c0
   __TEXT.__init_offsets: 0x1bc
-  __TEXT.__cstring: 0x831be
+  __TEXT.__cstring: 0x83692
   __TEXT.__const: 0x7f168
   __TEXT.__oslogstring: 0x1f27
-  __TEXT.__unwind_info: 0x5fd0
+  __TEXT.__unwind_info: 0x5ff8
   __TEXT.__eh_frame: 0x38
-  __DATA_CONST.__const: 0x21148
+  __DATA_CONST.__const: 0x212e0
   __DATA_CONST.__osclassinfo: 0x388
   __DATA_CONST.__auth_got: 0x12e0
   __DATA_CONST.__got: 0x108

   - /System/DriverKit/System/Library/PrivateFrameworks/IOFileValidation.framework/IOFileValidation
   - /System/DriverKit/System/Library/PrivateFrameworks/OLYHALDriverKit.framework/OLYHALDriverKit
   - /System/DriverKit/usr/lib/libc++.dylib
-  UUID: 031A58AF-2572-3603-8087-204B0E04D308
-  Functions: 14188
-  Symbols:   10275
-  CStrings:  13133
+  UUID: 03048159-9257-3269-A84E-001CD68D1F00
+  Functions: 14221
+  Symbols:   10302
+  CStrings:  13152
 
Symbols:
+ __ZN16AppleBCMWLANCore33checkForAdaptive11rFromASRSupportEv
+ __ZN23IO80211SkywalkInterface20postPeerPresenceDoneEP10ether_addrb
+ __ZN24AppleBCMWLANNANInterface15flushFlowQueuesEP10ether_addr
+ __ZN25AppleBCMWLANInfraProtocol15getSENSING_DATAEP25apple80211_sensing_data_t
+ __ZN25AppleBCMWLANInfraProtocol17getSENSING_CONFIGEP27apple80211_sensing_config_t
+ __ZN25AppleBCMWLANInfraProtocol17setSENSING_CONFIGEP27apple80211_sensing_config_t
+ __ZN25AppleBCMWLANInfraProtocol17setSENSING_ENABLEEP27apple80211_sensing_enable_t
+ __ZN25AppleBCMWLANInfraProtocol19getSENSING_GET_INFOEP25apple80211_sensing_info_t
+ __ZN25AppleBCMWLANInfraProtocol21getCSI_FIRMWARE_STATSEP31apple80211_firmware_csi_stats_t
+ __ZN30AppleBCMWLANProximityInterface18setAGGRESSIVE_EDCAEP26apple80211_aggressive_edca
+ __ZN30AppleBCMWLANProximityInterface27applyInitialChannelSequenceEPKc
+ __ZThn112_N25AppleBCMWLANInfraProtocol15getSENSING_DATAEP25apple80211_sensing_data_t
+ __ZThn112_N25AppleBCMWLANInfraProtocol17getSENSING_CONFIGEP27apple80211_sensing_config_t
+ __ZThn112_N25AppleBCMWLANInfraProtocol17setSENSING_CONFIGEP27apple80211_sensing_config_t
+ __ZThn112_N25AppleBCMWLANInfraProtocol17setSENSING_ENABLEEP27apple80211_sensing_enable_t
+ __ZThn112_N25AppleBCMWLANInfraProtocol19getSENSING_GET_INFOEP25apple80211_sensing_info_t
+ __ZThn112_N25AppleBCMWLANInfraProtocol21getCSI_FIRMWARE_STATSEP31apple80211_firmware_csi_stats_t
+ __ZThn112_N30AppleBCMWLANProximityInterface18setAGGRESSIVE_EDCAEP26apple80211_aggressive_edca
+ __ZThn128_N25AppleBCMWLANInfraProtocol15getSENSING_DATAEP25apple80211_sensing_data_t
+ __ZThn128_N25AppleBCMWLANInfraProtocol17getSENSING_CONFIGEP27apple80211_sensing_config_t
+ __ZThn128_N25AppleBCMWLANInfraProtocol17setSENSING_CONFIGEP27apple80211_sensing_config_t
+ __ZThn128_N25AppleBCMWLANInfraProtocol17setSENSING_ENABLEEP27apple80211_sensing_enable_t
+ __ZThn128_N25AppleBCMWLANInfraProtocol19getSENSING_GET_INFOEP25apple80211_sensing_info_t
+ __ZThn128_N25AppleBCMWLANInfraProtocol21getCSI_FIRMWARE_STATSEP31apple80211_firmware_csi_stats_t
+ __ZThn128_N30AppleBCMWLANProximityInterface18setAGGRESSIVE_EDCAEP26apple80211_aggressive_edca
+ __ZThn80_N23IO80211SkywalkInterface20postPeerPresenceDoneEP10ether_addrb
+ __ZThn96_N24AppleBCMWLANNANInterface15flushFlowQueuesEP10ether_addr
CStrings:
+ " (NAN availability pending, will ride the next real sequence)"
+ " (WLC_E_IF_ADD retry)"
+ " + NAN availability"
+ "\"AppleBCMWLANV3_driverkit-1587.1\""
+ "/^sdk/System/DriverKit/System/Library/PrivateFrameworks/IO80211DriverKit.framework/PrivateHeaders/IO80211Util.h"
+ "<redacted>"
+ "AppleBCMWLANV3_driverkit-1587.1"
+ "Dec  3 2026 18:02:54"
+ "[dk] %s@%d:ERROR: Invalid advertisers count:%u, max count: %u\n"
+ "[dk] %s@%d:ERROR: Invalid servicelist count:%u, max count: %u\n"
+ "[dk] %s@%d:ERROR: NAN attribute header runs past the end of the attribute list\n"
+ "[dk] %s@%d:ERROR: NAN attribute length %u exceeds the remaining attribute list\n"
+ "[dk] %s@%d:ERROR: NAN shared key descriptor body %u too short, minimum %u\n"
+ "[dk] %s@%d:ERROR: NAN shared key descriptor key data length %u exceeds body %u\n"
+ "[dk] %s@%d:Error: Trap Info TLV BACKTRACE length %d exceeds dest size %zu, truncating\n"
+ "[dk] %s@%d:Error: Trap Info TLV CPU_REGS length %d exceeds dest size %zu, truncating\n"
+ "[dk] %s@%d:Error: Trap Info TLV TRAPTYPE length %d exceeds dest size %zu, truncating\n"
+ "[dk] %s@%d:SlotBSS: deferred #%u (guard=fBcmInterfaceIdValid) id=%d valid=%d -- sequence saved, will replay on WLC_E_IF_ADD/interface creation\n"
+ "[dk] %s@%d:SlotBSS: deferred #%u (guard=fInterfaceCreated) -- sequence saved, will replay on interface creation\n"
+ "[dk] %s@%d:SlotBSS: no-op%s: no deferred channel sequence to replay (cached len=%u, pending=%d) -- not sending slot_bss%s\n"
+ "[dk] %s@%d:SlotBSS: replay #%u%s: FW AWDL interface created, re-applying deferred sequence len=%u enc=%u step=%u dup=%u flags=0x%x ch[0]=%u%s\n"
+ "[dk] %s@%d:SlotBSS: watchdog-skipped #%u -- SlotBSS failed but interface already invalid (chip reset in flight)\n"
+ "af/link timeout"
+ "applyInitialChannelSequence"
- "\"AppleBCMWLANV3_driverkit-1580.73\""
- "/AppleInternal/Library/BuildRoots/<BUILDROOT>/Applications/Xcode.app/Contents/Developer/Platforms/DriverKit.platform/Developer/SDKs/DriverKit.iPhoneOS27.0.Internal.sdk/System/DriverKit/System/Library/PrivateFrameworks/IO80211DriverKit.framework/PrivateHeaders/IO80211Util.h"
- "AppleBCMWLANV3_driverkit-1580.73"
- "Aug 27 2026 20:56:49"
- "[dk] %s@%d:ERROR: Invalid servicelist length:%u, max length: %u\n"
```
