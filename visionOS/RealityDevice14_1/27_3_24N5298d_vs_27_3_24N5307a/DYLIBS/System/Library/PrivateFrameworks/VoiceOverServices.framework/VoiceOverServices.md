## VoiceOverServices

> `/System/Library/PrivateFrameworks/VoiceOverServices.framework/VoiceOverServices`

```diff

-3245.8.23.0.0
-  __TEXT.__text: 0x44e04
+3245.8.24.0.0
+  __TEXT.__text: 0x453c0
   __TEXT.__objc_methlist: 0x3fb4
   __TEXT.__dlopen_cstrs: 0xf0
   __TEXT.__const: 0xa0
   __TEXT.__gcc_except_tab: 0x1ac
   __TEXT.__cstring: 0xa4b9
-  __TEXT.__oslogstring: 0x5a8
+  __TEXT.__oslogstring: 0x642
   __TEXT.__unwind_info: 0x788
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   - /usr/lib/libobjc.A.dylib
   Functions: 2178
   Symbols:   4694
-  CStrings:  1587
+  CStrings:  1589
 
Functions:
~ -[VOSCommandManager _validateUserProfileDiscrepancies:] : 1456 -> 1500
~ -[VOSCommandProfile _rawCommandForTouchGesture:withResolver:] : 704 -> 816
~ -[VOSCommandProfile _rawCommandForKeyChord:withResolver:] : 612 -> 724
~ -[VOSCommandProfile availabilityForCommand:withResolver:] : 872 -> 892
~ -[VOSCommandProfile addGesture:toCommand:withResolver:] : 380 -> 928
~ -[VOSCommandProfile addKeyChord:toCommand:withResolver:] : 356 -> 988
CStrings:
+ "Removing gesture %@ from internal-only command %@ before assigning it to %@"
+ "Removing key chord %@ from internal-only command %@ before assigning it to %@"
```
