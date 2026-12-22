## NanoHomeScreenServices

> `/System/Library/PrivateFrameworks/NanoHomeScreenServices.framework/NanoHomeScreenServices`

```diff

-337.0.0.0.0
-  __TEXT.__text: 0x5058
+351.6.0.0.0
+  __TEXT.__text: 0x5194
   __TEXT.__objc_methlist: 0x654
-  __TEXT.__const: 0x7a
+  __TEXT.__const: 0x82
   __TEXT.__cstring: 0x799
-  __TEXT.__oslogstring: 0x408
+  __TEXT.__oslogstring: 0x4b6
   __TEXT.__gcc_except_tab: 0x48
-  __TEXT.__unwind_info: 0x280
+  __TEXT.__unwind_info: 0x278
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   - /usr/lib/swift/libswiftObjectiveC.dylib
   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
-  UUID: 3E52D6AB-8017-3BA7-AEAD-6A9B0575CB5A
+  UUID: 8304A412-DC8A-3BE9-9478-69A3594C7F26
   Functions: 172
-  Symbols:   387
-  CStrings:  74
+  Symbols:   389
+  CStrings:  78
 
Symbols:
+ _objc_release_x26
+ _objc_release_x28
Functions:
~ -[NHSSSmartStackSuggestionDefaults setWidgetSuggestionsUnmuteDate:forContainerBundleIdentifier:extensionBundleIdentifier:kind:] : 264 -> 404
~ -[NHSSSmartStackSuggestionDefaults _cleanUpExpiredMutePreferences] : 448 -> 560
~ ___78-[NHSSSmartStackSuggestionDefaults _scheduleTimerToUnmuteWidgetForKey:onDate:]_block_invoke : 200 -> 264
CStrings:
+ "mute cleared for %{public}@"
+ "mute set for %{public}@ until %{public}@"
+ "pruning expired mute for %{public}@ (expired %{public}@)"
+ "unmute timer fired, mute removed for %{public}@"
```
