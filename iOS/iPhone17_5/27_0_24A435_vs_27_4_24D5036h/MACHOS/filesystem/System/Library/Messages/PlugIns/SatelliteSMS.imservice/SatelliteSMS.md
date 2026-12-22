## SatelliteSMS

> `/System/Library/Messages/PlugIns/SatelliteSMS.imservice/SatelliteSMS`

### Sections with Same Size but Changed Content

- `__TEXT.__objc_methlist`
- `__TEXT.__const`
- `__TEXT.__swift5_typeref`
- `__TEXT.__constg_swiftt`
- `__TEXT.__swift5_proto`
- `__TEXT.__swift_as_entry`
- `__TEXT.__swift_as_ret`
- `__TEXT.__swift_as_cont`
- `__TEXT.__unwind_info`
- `__TEXT.__eh_frame`
- `__DATA_CONST.__const`
- `__DATA_CONST.__cfstring`
- `__DATA_CONST.__auth_ptr`
- `__DATA.__objc_const`
- `__DATA.__objc_selrefs`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-1491.100.1.2.25
-  __TEXT.__text: 0xde90
+1491.400.2.0.0
+  __TEXT.__text: 0xe144
   __TEXT.__auth_stubs: 0xc40
   __TEXT.__objc_stubs: 0x1060
   __TEXT.__objc_methlist: 0x38c
   __TEXT.__const: 0x648
-  __TEXT.__objc_methname: 0x1437
-  __TEXT.__oslogstring: 0x96d
+  __TEXT.__objc_methname: 0x1444
+  __TEXT.__oslogstring: 0x99d
   __TEXT.__objc_methtype: 0x302
   __TEXT.__swift5_typeref: 0x21c
   __TEXT.__swift5_capture: 0x38

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 39765299-C992-3EE7-854F-F555DF6A4335
+  UUID: 122B9CA9-6751-3CFE-B77A-70612A132176
   Functions: 247
   Symbols:   216
-  CStrings:  317
+  CStrings:  318
 
Functions:
~ sub_36fc : 4512 -> 5160
~ sub_4920 -> sub_4ba8 : 164 -> 168
~ sub_5cc8 -> sub_5f54 : 780 -> 784
~ sub_938c -> sub_961c : 116 -> 128
~ sub_9748 -> sub_99e4 : 268 -> 292
CStrings:
+ "No chat found to send message %{public}s to %s"
+ "didReceiveError:forMessageID:forceError:submitMetric:"
- "didReceiveError:forMessageID:forceError:"
```
