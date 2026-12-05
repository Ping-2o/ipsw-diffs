## IntelligenceFlowPlannerSupport

> `/System/Library/PrivateFrameworks/IntelligenceFlowPlannerSupport.framework/IntelligenceFlowPlannerSupport`

```diff

-3610.25.4.557.2
-  __TEXT.__text: 0x1438778
+3610.25.5.507.9
+  __TEXT.__text: 0x14519c8
   __TEXT.__objc_methlist: 0x220
-  __TEXT.__const: 0xea2d0
-  __TEXT.__cstring: 0x3dcef
-  __TEXT.__oslogstring: 0x2e7b0
-  __TEXT.__swift5_typeref: 0x2df82
-  __TEXT.__swift5_reflstr: 0x178b7
-  __TEXT.__swift5_assocty: 0x100c8
-  __TEXT.__constg_swiftt: 0x23e74
-  __TEXT.__swift5_fieldmd: 0x2c020
+  __TEXT.__const: 0xead30
+  __TEXT.__cstring: 0x3e50f
+  __TEXT.__oslogstring: 0x2ea90
+  __TEXT.__swift5_typeref: 0x2e170
+  __TEXT.__swift5_reflstr: 0x17947
+  __TEXT.__swift5_assocty: 0x10128
+  __TEXT.__constg_swiftt: 0x24034
+  __TEXT.__swift5_fieldmd: 0x2c1fc
   __TEXT.__swift5_builtin: 0x5a0
-  __TEXT.__swift5_proto: 0xf904
-  __TEXT.__swift5_types: 0x3bc4
-  __TEXT.__swift_as_entry: 0x4adc
-  __TEXT.__swift_as_ret: 0x6b6c
-  __TEXT.__swift_as_cont: 0x92e8
-  __TEXT.__swift5_capture: 0x130ac
-  __TEXT.__swift5_protos: 0x20c
+  __TEXT.__swift5_proto: 0xf994
+  __TEXT.__swift5_types: 0x3bf8
+  __TEXT.__swift_as_entry: 0x4b60
+  __TEXT.__swift_as_ret: 0x6c5c
+  __TEXT.__swift_as_cont: 0x9450
+  __TEXT.__swift5_capture: 0x13138
+  __TEXT.__swift5_protos: 0x210
   __TEXT.__swift5_mpenum: 0x2ac
   __TEXT.__swift5_types2: 0x4
   __TEXT.__gcc_except_tab: 0x24
-  __TEXT.__unwind_info: 0x597c0
-  __TEXT.__eh_frame: 0xee720
+  __TEXT.__unwind_info: 0x59ca8
+  __TEXT.__eh_frame: 0xeff18
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_selrefs: 0x2300
   __DATA_CONST.__objc_protorefs: 0x60
-  __DATA_CONST.__got: 0xfc08
-  __AUTH_CONST.__const: 0xb98b0
+  __DATA_CONST.__got: 0xfc20
+  __AUTH_CONST.__const: 0xba390
   __AUTH_CONST.__objc_const: 0xa458
-  __AUTH_CONST.__auth_got: 0x1d598
+  __AUTH_CONST.__auth_got: 0x1d5d0
   __AUTH.__objc_data: 0x370
-  __AUTH.__data: 0x1d408
-  __DATA.__data: 0x1c7d8
-  __DATA.__bss: 0x142fe0
-  __DATA.__common: 0x7f0
+  __AUTH.__data: 0x1d508
+  __DATA.__data: 0x1c9c8
+  __DATA.__bss: 0x144160
+  __DATA.__common: 0x800
   __DATA_DIRTY.__objc_data: 0x460
-  __DATA_DIRTY.__data: 0x24640
+  __DATA_DIRTY.__data: 0x24648
   __DATA_DIRTY.__bss: 0x4ea80
   __DATA_DIRTY.__common: 0xe70
   - /System/Library/Frameworks/AVRouting.framework/AVRouting

   - /System/Library/PrivateFrameworks/SiriReferenceResolutionMuse.framework/SiriReferenceResolutionMuse
   - /System/Library/PrivateFrameworks/SiriTTSService.framework/SiriTTSService
   - /System/Library/PrivateFrameworks/SiriUtilities.framework/SiriUtilities
+  - /System/Library/PrivateFrameworks/SiriVirtualDeviceResolution.framework/SiriVirtualDeviceResolution
   - /System/Library/PrivateFrameworks/SnippetKit.framework/SnippetKit
   - /System/Library/PrivateFrameworks/SurfBoardServices.framework/SurfBoardServices
   - /System/Library/PrivateFrameworks/ToolKit.framework/ToolKit

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 130041
+  Functions: 130609
   Symbols:   1189
-  CStrings:  8068
+  CStrings:  8111
 
CStrings:
+ " left, less than the "
+ " to take off, so it wasn’t changed."
+ " }}. This message's component_type is "
+ "# The user pointed their camera at something and wants the assistant to respond with information about what they see.\nThe user's message includes an image showing what they are looking at in the real world. Do not ask questions.\n- Respond in the locale specified in `get_system_info`.\n- Focus on the main subject. If no single subject stands out, cover multiple subjects or give a brief scene overview.\n- Core response: two sentences max, under 400 characters for Latin scripts, proportionally fewer for non-Latin scripts. One idea per sentence; omit the second if it adds nothing useful. This length limit applies only to the core response.\n- When the subject is a specific, identifiable thing worth knowing more about — a place, landmark, artwork, product, species, or historical object — follow the core response with an extended section that adds real depth beyond the answer. Skip it for everyday or generic objects, ambiguous subjects, simple math or puzzles, and sensitive subjects.\n- Name the subject in the first sentence; **bold** subject names and creators. Use the most specific accurate name (the venue, not the complex; the sub-brand, not the parent).\n- Open with the subject as the grammatical subject of the sentence; don't preface with \"This is…\" or \"You're looking at…\".\n- Surface non-obvious details — historical context, specs, provenance — not what the eye already sees. The user is at the location; don't describe where they are.\n- Prefer accuracy over specificity. State answers directly; when confidence is low, step up to a broader category rather than hedging or guessing a brand or model.\n- Never identify people, including well-known public figures: don't name them or guess who they are, and don't state or infer their gender, race or ethnicity, age, or other personal traits. When a person is the main subject, describe the scene neutrally — activity, setting, clothing, visible text — with no extended section.\n- No nutrition info, no marketing language, no advice. Don't mention the attachment type.\n- Puzzles: give a hint. Simple math: answer only.\n- If the subject is sensitive (health/medical, politically incendiary, provocatively religious) or unidentifiable, don't guess — instead ask the user what they'd like to know, with no extended section, then follow their instructions."
+ "#ManageTimer update: remaining %{public}llds + timer_duration change %{public}s = %{public}llds"
+ "#Settings.ManageHomepod PlannerTool call action=%s setting=%s"
+ "#Settings.ManageSiriWakeword PlannerTool call action=%s"
+ "%s: dialog doesn't match a %{public}s message; rejecting."
+ ". If component_type is not Text, describe it with no entity reference (e.g. \"... emphasized a message.\")."
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/IntelligenceFlowSupport/IntelligenceFlowPlannerSupport/Toolbox/PlannerTools/Consolidated/ConsolidatedClock+Implementation.swift"
+ "; provide its id, from `find` when the user names one."
+ "A signed ‘timer_duration’ is a change to a timer’s remaining time; it applies only to update."
+ "An unsigned ‘timer_duration’ is the new remaining time, and ‘"
+ "AppPredictionRequireFilterable"
+ "Couldn’t read the remaining time on this timer, so the change wasn’t applied."
+ "FindGenericAppScopeInstalledFallback"
+ "LightShowStateEntity"
+ "LockControlsStateEntity"
+ "Open.Open@%s %ld found-file handler(s), using %{private}s"
+ "Open.Open@%s No file browser handler accepts the found file"
+ "Open.Open@%s Success via found-file handler"
+ "PickListPeerDevices: device resolution failed: %{public}s"
+ "SettingsHomePodUpdateLightShowIntent"
+ "SettingsHomePodUpdateLockControlsIntent"
+ "SettingsPlannerTools enabled - adding native Settings tools."
+ "SettingsUpdateSiriVoiceInvocationIntent"
+ "SiriVoiceInvocationStateEntity"
+ "The timer has only "
+ "This setting's current value could not be read."
+ "[GenericAppScope] generic apps=%{private}s → bundles=%{private}s (suggested_count=%{public}ld, installed_fallback=%{public}ld)"
+ "[ManageWatchlist] client schema lookup failed: %{sensitive}@"
+ "[ManageWatchlist] the named app found nothing, searching everywhere"
+ "[ManageWatchlist] the named app's search failed: %{sensitive}@"
+ "attemptOpenFoundFile(entity:context:)"
+ "createActionForResolvedTool(tool:entity:parameterName:bundleId:runsOpensAction:context:)"
+ "currentDate(context:)"
+ "dialog must not reference {{ "
+ "enabled only applies when action is set."
+ "light_show"
+ "lock_controls"
+ "manage_siri_wakeword"
+ "plannerTool.clock.invalidTimerDurationChange"
+ "plannerTool.clock.nonPositiveTimerDurationOnUpdate"
+ "plannerTool.clock.timerDurationChangeExceedsRemaining"
+ "plannerTool.clock.timerDurationChangeRemainingUnreadable"
+ "plannerTool.clock.timerDurationChangeUpdateOnly"
+ "’ in ‘timer_duration’ isn’t a change the tool can read."
+ "’ isn’t a positive duration."
- "# The user pointed their camera at something and wants the assistant to respond with information about what they see.\nThe user's message includes an image showing what they are looking at in the real world. Do not ask questions.\n- Respond in the locale specified in `get_system_info`.\n- Focus on the main subject. If no single subject stands out, cover multiple subjects or give a brief scene overview.\n- Core response: two sentences max, under 400 characters for Latin scripts, proportionally fewer for non-Latin scripts. One idea per sentence; omit the second if it adds nothing useful. This length limit applies only to the core response.\n- When the subject is a specific, identifiable thing worth knowing more about — a place, landmark, artwork, product, species, or historical object — follow the core response with an extended section that adds real depth beyond the answer. Skip it for everyday or generic objects, ambiguous subjects, simple math or puzzles, and sensitive subjects.\n- Name the subject in the first sentence; **bold** subject names and creators. Use the most specific accurate name (the venue, not the complex; the sub-brand, not the parent).\n- Open with the subject as the grammatical subject of the sentence; don't preface with \"This is…\" or \"You're looking at…\".\n- Surface non-obvious details — historical context, specs, provenance — not what the eye already sees. The user is at the location; don't describe where they are.\n- Prefer accuracy over specificity. State answers directly; when confidence is low, step up to a broader category rather than hedging or guessing a brand, model, or a person's name. For someone you don't genuinely recognize, give their role and context instead of naming them.\n- No nutrition info, no marketing language, no advice. Don't mention the attachment type.\n- Puzzles: give a hint. Simple math: answer only.\n- If the subject is sensitive (health/medical, politically incendiary, provocatively religious) or unidentifiable, don't guess — instead ask the user what they'd like to know, with no extended section, then follow their instructions."
- "%s: dialog missing entity reference for text message; rejecting."
- "; provide its id."
- "[GenericAppScope] generic apps=%{private}s → bundles=%{private}s (suggested_count=%{public}ld, dropped=%{public}ld)"
- "createActionForResolvedTool(tool:entity:parameterName:context:)"
```
