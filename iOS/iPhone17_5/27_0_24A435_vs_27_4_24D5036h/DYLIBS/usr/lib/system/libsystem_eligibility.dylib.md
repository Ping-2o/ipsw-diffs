## libsystem_eligibility.dylib

> `/usr/lib/system/libsystem_eligibility.dylib`

```diff

-446.2.3.0.0
-  __TEXT.__text: 0x4178
-  __TEXT.__const: 0x760
-  __TEXT.__cstring: 0x57e1
+446.80.15.0.0
+  __TEXT.__text: 0x4358
+  __TEXT.__const: 0x770
+  __TEXT.__cstring: 0x5935
   __TEXT.__oslogstring: 0x39b
   __TEXT.__unwind_info: 0xc8
   __TEXT.__auth_stubs: 0x0
-  __DATA_CONST.__const: 0xf08
+  __DATA_CONST.__const: 0xf48
   __DATA_CONST.__got: 0x0
   __AUTH_CONST.__const: 0x40
   __AUTH_CONST.__auth_got: 0x0

   - /usr/lib/system/libsystem_malloc.dylib
   - /usr/lib/system/libsystem_trace.dylib
   - /usr/lib/system/libxpc.dylib
-  UUID: 54A49027-F9A2-3B26-940B-2321240E582E
-  Functions: 28
-  Symbols:   78
-  CStrings:  549
+  UUID: 59F56217-D397-30FC-9E0B-8D1DF7666223
+  Functions: 33
+  Symbols:   83
+  CStrings:  559
 
Symbols:
+ _eligibility_xpc_create_set_input_message
+ _os_eligibility_bring_up_daemon_4_network_prompt
+ _os_eligibility_reset_all_inputs
+ _os_eligibility_reset_input
+ _os_eligibility_set_input_forced
CStrings:
+ "CA-BC"
+ "CA-PE"
+ "CA-SK"
+ "OS_ELIGIBILITY_DOMAIN_FIRST_PARTY_APP_CONSENT_REQUIRED"
+ "OS_ELIGIBILITY_DOMAIN_TEEN_ATTACHED_TO_FAMILY_OFFER_TO_JOIN"
+ "OS_ELIGIBILITY_INPUT_CELLULAR_CAPABLE_DEVICE"
+ "US-AL"
+ "US-CA"
+ "com.apple.os-eligibility-domain.change.first-party-app-consent-required"
+ "com.apple.os-eligibility-domain.change.teen-attached-to-family-offer-to-join"
+ "forced"
- "CA-NS"
```
