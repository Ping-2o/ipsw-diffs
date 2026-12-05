## HomeDeviceSetup

> `/System/Library/PrivateFrameworks/HomeDeviceSetup.framework/HomeDeviceSetup`

```diff

 405.20.15.0.0
-  __TEXT.__text: 0x7aec4
-  __TEXT.__objc_methlist: 0x3734
+  __TEXT.__text: 0x7cf74
+  __TEXT.__objc_methlist: 0x37ec
   __TEXT.__const: 0x6f0
-  __TEXT.__cstring: 0x1af5d
-  __TEXT.__oslogstring: 0x69c
+  __TEXT.__cstring: 0x1b84d
+  __TEXT.__oslogstring: 0x6b7
   __TEXT.__gcc_except_tab: 0x2b8
   __TEXT.__swift5_typeref: 0x1a8
   __TEXT.__swift5_reflstr: 0xab

   __TEXT.__swift_as_entry: 0x44
   __TEXT.__swift_as_ret: 0x4c
   __TEXT.__swift_as_cont: 0x78
-  __TEXT.__unwind_info: 0x1ae8
+  __TEXT.__unwind_info: 0x1b30
   __TEXT.__eh_frame: 0x808
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x738
+  __DATA_CONST.__const: 0x740
   __DATA_CONST.__objc_classlist: 0xb8
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x70
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2f78
+  __DATA_CONST.__objc_selrefs: 0x3010
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x70
   __DATA_CONST.__objc_arraydata: 0x230
-  __DATA_CONST.__got: 0x4a0
-  __AUTH_CONST.__const: 0x25a0
-  __AUTH_CONST.__cfstring: 0x57e0
-  __AUTH_CONST.__objc_const: 0x7e48
+  __DATA_CONST.__got: 0x4a8
+  __AUTH_CONST.__const: 0x25c0
+  __AUTH_CONST.__cfstring: 0x58e0
+  __AUTH_CONST.__objc_const: 0x7f78
   __AUTH_CONST.__objc_arrayobj: 0x30
   __AUTH_CONST.__objc_dictobj: 0x3c0
   __AUTH_CONST.__objc_intobj: 0x1e0
   __AUTH_CONST.__auth_got: 0x930
   __AUTH.__objc_data: 0x9d0
-  __AUTH.__data: 0x3a0
-  __DATA.__objc_ivar: 0xaa0
+  __AUTH.__data: 0x3b0
+  __DATA.__objc_ivar: 0xac0
   __DATA.__data: 0xbf0
   __DATA.__common: 0x10
   __DATA.__bss: 0x960

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 3315
-  Symbols:   3459
-  CStrings:  3174
+  Functions: 3359
+  Symbols:   3494
+  CStrings:  3227
 
Symbols:
+ +[HDSDefaults forceSiriV2]
+ +[HDSHPCommon productSupportsSiriV2]
+ -[HDSSetupSession _personalSiriEnabledInheritanceSourceAccessory]
+ -[HDSSetupSession _personalSiriEnabledInheritedOptedInValue]
+ -[HDSSetupSession _runSiriEnable]
+ -[HDSSetupSession _runSiriV2UserInput]
+ -[HDSSetupSession _shouldRunSiriV2UserInput]
+ -[HDSSetupSession _shouldShowPersonalRequestsForSiriV2]
+ -[HDSSetupSession _siriV2AcknowledgeHomeOnboarding]
+ -[HDSSetupSession _siriV2EnabledOnAnyAccessoryInHome:]
+ -[HDSSetupSession homePodSiriV2Enabled]
+ -[HDSSetupSession promptForSiriV2OptInHandler]
+ -[HDSSetupSession setPromptForSiriV2OptInHandler:]
+ -[HDSSetupSession siriV2OptedIn:]
+ -[HDSSetupSession siriV2Skipped]
+ GCC_except_table352
+ GCC_except_table419
+ GCC_except_table424
+ GCC_except_table482
+ _HMAccessoryCategoryTypeHomeAccessory
+ _OBJC_IVAR_$_CLISetupInteractor._siriV2OptedIn
+ _OBJC_IVAR_$_HDSSetupSession._companionSiriV2Capable
+ _OBJC_IVAR_$_HDSSetupSession._companionSiriV2Enabled
+ _OBJC_IVAR_$_HDSSetupSession._isSiriV2Capable
+ _OBJC_IVAR_$_HDSSetupSession._promptForSiriV2OptInHandler
+ _OBJC_IVAR_$_HDSSetupSession._siriEnableState
+ _OBJC_IVAR_$_HDSSetupSession._siriV2Selection
+ _OBJC_IVAR_$_HDSSetupSession._siriV2UserInputState
+ _OUTLINED_FUNCTION_82
+ _OUTLINED_FUNCTION_83
+ ___32-[HDSSetupSession siriV2Skipped]_block_invoke
+ ___33-[HDSSetupSession siriV2OptedIn:]_block_invoke
+ ___44-[CLISetupInteractor setCLIPromptsForStates]_block_invoke_12
+ ___51-[HDSSetupSession _siriV2AcknowledgeHomeOnboarding]_block_invoke
+ _initAFIsLinwoodCapableIgnoringUserSetting
+ _initAFIsLinwoodEnabled
+ _kDefaultsKey_ForceSiriV2
+ _softLinkAFIsLinwoodCapableIgnoringUserSetting
+ _softLinkAFIsLinwoodEnabled
- GCC_except_table339
- GCC_except_table405
- GCC_except_table410
- GCC_except_table468
CStrings:
+ "### SiriV2 acknowledge Home Siri onboarding failed: %{error}\n"
+ "### SiriV2 not sent: inheriting from Odeon/stereo pair peer but it has no value\n"
+ "-[CLISetupInteractor setCLIPromptsForStates]_block_invoke_12"
+ "-[HDSSetupSession _personalSiriEnabledInheritedOptedInValue]"
+ "-[HDSSetupSession _runSiriEnable]"
+ "-[HDSSetupSession _runSiriV2UserInput]"
+ "-[HDSSetupSession _shouldRunSiriV2UserInput]"
+ "-[HDSSetupSession _shouldShowPersonalRequestsForSiriV2]"
+ "-[HDSSetupSession _siriV2AcknowledgeHomeOnboarding]"
+ "-[HDSSetupSession _siriV2AcknowledgeHomeOnboarding]_block_invoke"
+ "-[HDSSetupSession _siriV2EnabledOnAnyAccessoryInHome:]"
+ "-[HDSSetupSession siriV2Skipped]_block_invoke"
+ "AFIsLinwoodCapableIgnoringUserSetting"
+ "AFIsLinwoodEnabled"
+ "BasicConfig Siri DS from iPhone: %d -> %s\n"
+ "CLISetupInteractor: promptForSiriV2Handler\n"
+ "CmdHomeDeviceSetupNoUI promptForSiriV2Handler %s\n"
+ "Companion SiriV2 capable: %s, enabled: %s\n"
+ "HomePod SiriV2 hardware capable: %s | %#m\n"
+ "Nov 17 2026"
+ "PersonalRequests SiriV2 gating: companionCapable=%s companionEnabled=%s homePodCapable=%s siriV2Selection=%d result=%s\n"
+ "PersonalRequests blocked by SiriV2 inconsistency, disabling\n"
+ "PersonalSiriEnabled inheritance: no settings for source accessory %@\n"
+ "PersonalSiriEnabled inheritance: no value found on source accessory %@\n"
+ "Siri"
+ "SiriEnable done\n"
+ "SiriEnable skipping with no prompt handler\n"
+ "SiriEnable start\n"
+ "SiriV2"
+ "SiriV2 Complete, user choice: %s\n"
+ "SiriV2 Home Siri onboarding already acknowledged or no home (%s)\n"
+ "SiriV2 acknowledged Home Siri onboarding\n"
+ "SiriV2 already enabled in home on %@\n"
+ "SiriV2 already enabled in home on home accessory %@\n"
+ "SiriV2 hardware capable: %s\n"
+ "SiriV2 home check: settings not loaded for %@, counting as off\n"
+ "SiriV2 opted in (inherited from Odeon/stereo pair peer): %@\n"
+ "SiriV2 opted in: %s\n"
+ "SiriV2 skipped, nothing to offer\n"
+ "SiriV2UserInput"
+ "SiriV2UserInput asking user to opt in\n"
+ "SiriV2UserInput auto opting in: Home and iPhone are on SiriV2\n"
+ "SiriV2UserInput gating: owner=%s companionCapable=%s companionEnabled=%s companionFlow=%s homePodCapable=%s force=%s inherited=%s result=%s\n"
+ "SiriV2UserInput skipping with no prompt handler\n"
+ "SiriV2UserInput start\n"
+ "forceSiriV2"
+ "linwood_enabled_for_homepod_2ndgen"
+ "root.siri.personalSiriEnabled"
+ "setSetupUserInputConfig SiriV2 opted in set to cli arg %s\n"
+ "siriV2"
+ "siriv2"
+ "siriv2_companion"
+ "sv2_hw"
+ "sv2_oi"
- "Nov 10 2026"
```
