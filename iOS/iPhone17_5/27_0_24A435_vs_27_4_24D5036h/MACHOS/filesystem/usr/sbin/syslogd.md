## syslogd

> `/usr/sbin/syslogd`

### Sections with Same Size but Changed Content

- `__TEXT.__const`
- `__TEXT.__unwind_info`
- `__DATA_CONST.__const`

```diff

-409.0.0.0.0
-  __TEXT.__text: 0x1352c
+409.80.2.0.0
+  __TEXT.__text: 0x13694
   __TEXT.__auth_stubs: 0xe00
   __TEXT.__const: 0xc8
-  __TEXT.__cstring: 0x352c
+  __TEXT.__cstring: 0x3606
   __TEXT.__unwind_info: 0x338
   __DATA_CONST.__const: 0xf18
   __DATA_CONST.__auth_got: 0x700

   __DATA.__common: 0x140
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libbsm.0.dylib
-  UUID: 4A8F4BF1-A123-3CAB-9AA2-D3F408DF6556
+  UUID: 11032C27-5FEA-3BC1-A9E4-96DFE22DCE76
   Functions: 222
   Symbols:   251
-  CStrings:  570
+  CStrings:  572
 
Functions:
~ sub_10000961c : 348 -> 672
~ sub_10000f670 -> sub_10000f7b4 : 428 -> 448
~ sub_10000f8ec -> sub_10000fa44 : 316 -> 332
CStrings:
+ "[Sender syslogd] [Level 3] [PID %u] [Facility syslog] [Message prepending uid %lu request for uid %lu]"
+ "[Sender syslogd] [Level 3] [PID %u] [Facility syslog] [Message prepending uid %lu's (gid %lu) request for gid %lu]"
```
