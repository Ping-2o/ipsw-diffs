## iMessage

> `/System/Library/Messages/PlugIns/iMessage.imservice/iMessage`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__swift5_typeref`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-1491.300.74.5.1
-  __TEXT.__text: 0x12842c
+1491.300.74.5.2
+  __TEXT.__text: 0x128478
   __TEXT.__auth_stubs: 0x2750
-  __TEXT.__objc_stubs: 0xfa00
-  __TEXT.__objc_methlist: 0x38e0
+  __TEXT.__objc_stubs: 0xf9e0
+  __TEXT.__objc_methlist: 0x38d8
   __TEXT.__const: 0x1688
-  __TEXT.__gcc_except_tab: 0x98f4
+  __TEXT.__gcc_except_tab: 0x98e8
   __TEXT.__cstring: 0x4479
-  __TEXT.__oslogstring: 0x1cfcb
+  __TEXT.__oslogstring: 0x1d05b
   __TEXT.__objc_classname: 0x9af
-  __TEXT.__objc_methname: 0x16e2f
+  __TEXT.__objc_methname: 0x16d6f
   __TEXT.__objc_methtype: 0x3b78
   __TEXT.__ustring: 0x4
   __TEXT.__swift5_typeref: 0xf86

   __TEXT.__swift5_builtin: 0x78
   __TEXT.__swift5_mpenum: 0x38
   __TEXT.__swift5_protos: 0x8
-  __TEXT.__unwind_info: 0x3058
+  __TEXT.__unwind_info: 0x3050
   __TEXT.__eh_frame: 0x1e48
   __DATA_CONST.__const: 0x5d98
   __DATA_CONST.__cfstring: 0x3f80

   __DATA_CONST.__objc_arrayobj: 0x60
   __DATA_CONST.__objc_doubleobj: 0x20
   __DATA_CONST.__auth_got: 0x13b8
-  __DATA_CONST.__got: 0x13a0
+  __DATA_CONST.__got: 0x13a8
   __DATA_CONST.__auth_ptr: 0x3d8
   __DATA.__objc_const: 0x4dc8
-  __DATA.__objc_selrefs: 0x4678
+  __DATA.__objc_selrefs: 0x4670
   __DATA.__objc_ivar: 0x29c
   __DATA.__objc_data: 0x1138
   __DATA.__data: 0x12f0

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 2870
-  Symbols:   998
+  Functions: 2869
+  Symbols:   999
   CStrings:  5652
 
Symbols:
+ _OBJC_CLASS_$_IMDIDSIDCanonicalizationRule
CStrings:
+ "Dropping group message payload of type %@ because its sender %@ is not in its from participants: %@"
+ "Dropping message because its sender %@ is not in its participant list. participants: %@"
+ "isSender:listedInParticipants:"
- "_setReplyToGUIDForMessage:messageDictionary:"
- "bestCandidateGroupChatWithFromIdentifier:toIdentifier:displayName:participants:updatingToLatestiMessageGroupID:sortedIdentifiers:serviceName:shouldUpdateExistingGroupID:"
- "setReplyToMessageGUID: %@ for message: %@"
```
