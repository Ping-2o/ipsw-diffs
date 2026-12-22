## DADaemonSupport

> `/System/Library/PrivateFrameworks/DataAccess.framework/Frameworks/DADaemonSupport.framework/DADaemonSupport`

```diff

-2708.0.0.0.0
-  __TEXT.__text: 0x373d0
-  __TEXT.__objc_methlist: 0x25e4
+2708.4.1.0.0
+  __TEXT.__text: 0x37844
+  __TEXT.__objc_methlist: 0x25ec
   __TEXT.__const: 0x132
   __TEXT.__gcc_except_tab: 0x74c
-  __TEXT.__oslogstring: 0x65b8
-  __TEXT.__cstring: 0x1444
-  __TEXT.__unwind_info: 0xb68
+  __TEXT.__oslogstring: 0x66f0
+  __TEXT.__cstring: 0x1461
+  __TEXT.__unwind_info: 0xb80
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x8f0
+  __DATA_CONST.__const: 0x918
   __DATA_CONST.__objc_classlist: 0x108
   __DATA_CONST.__objc_catlist: 0x8
   __DATA_CONST.__objc_protolist: 0xb8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x2078
+  __DATA_CONST.__objc_selrefs: 0x2098
   __DATA_CONST.__objc_superrefs: 0xd8
   __DATA_CONST.__objc_arraydata: 0x18
-  __DATA_CONST.__got: 0xb50
+  __DATA_CONST.__got: 0xb98
   __AUTH_CONST.__const: 0x200
-  __AUTH_CONST.__cfstring: 0xe80
+  __AUTH_CONST.__cfstring: 0xea0
   __AUTH_CONST.__objc_const: 0x5ba0
   __AUTH_CONST.__objc_intobj: 0xd8
   __AUTH_CONST.__objc_arrayobj: 0x18

   - /usr/lib/swift/libswiftObjectiveC.dylib
   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
-  UUID: 6F3BF851-99ED-3FC2-AFE7-6A3A07305794
-  Functions: 958
-  Symbols:   2116
-  CStrings:  539
+  UUID: 8211C16A-4A1D-3E9D-8ABA-EB32B9CA118A
+  Functions: 959
+  Symbols:   2126
+  CStrings:  544
 
Symbols:
+ -[DADClient _handleCalDAVServerSimulatorResourceRequest:eventDict:]
+ _OBJC_CLASS_$_NSData
+ ___51-[DARefreshWrapper startFetchActivityWithInterval:]_block_invoke_2
+ ___block_descriptor_49_e8_32s40s_e5_v8?0ls32l8s40l8
+ _kDAEServerSimulatorActionFetchResource
+ _kDAEServerSimulatorActionPutResource
+ _kDAEServerSimulatorCollectionDefaultCalendar
+ _kDAEServerSimulatorCollectionInbox
+ _kDAEServerSimulatorCollectionKey
+ _kDAEServerSimulatorResourceContentsKey
+ _kDAEServerSimulatorResourceNameKey
+ _kDAEServerSimulatorUsernameKey
+ _xpc_dictionary_set_data
- ___30-[DADClient _dispatchMessage:]_block_invoke_42
- ___30-[DADClient _dispatchMessage:]_block_invoke_43
- ___30-[DADClient _dispatchMessage:]_block_invoke_44
CStrings:
+ "CalDAV server simulator message with unrecognized action: %@"
+ "CalDAV server simulator request for a hostname this client didn't begin: %@"
+ "CalDAV server simulator resource request was sent without a reply"
+ "Malformed CalDAV server simulator request: action %@, collection %@"
+ "XPC: Fetch Activity has no account; setting XPC activity state to XPC_ACTIVITY_STATE_DONE"
+ "_manageCalDAVServerSimulatorWithHostname called with a missing or invalid hostname"
+ "_manageCalDAVServerSimulatorWithHostname called with a non-simulated hostname: %@"
+ "simulated.calendar.apple.com"
- "Updating criteria for fetch xpc activity for account \"%@\" (%{public}@)"
- "_manageCalDAVServerSimulatorWithHostname called with nil hostname"
- "_manageCalDAVServerSimulatorWithHostname called with unrecognized action: %@"
```
