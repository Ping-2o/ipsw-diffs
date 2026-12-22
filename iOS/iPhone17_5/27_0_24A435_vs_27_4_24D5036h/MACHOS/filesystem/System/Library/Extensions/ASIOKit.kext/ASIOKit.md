## ASIOKit

> `/System/Library/Extensions/ASIOKit.kext/ASIOKit`

### Sections with Same Size but Changed Content

- `__DATA.__data`
- `__DATA_CONST.__mod_init_func`
- `__DATA_CONST.__mod_term_func`
- `__DATA_CONST.__kalloc_type`
- `__DATA_CONST.__got`

```diff

-27.0.28.0.0
-  __TEXT.__cstring: 0x261
-  __TEXT.__const: 0x8580
-  __TEXT_EXEC.__text: 0x347e0
-  __TEXT_EXEC.__auth_stubs: 0x210
+27.4.0.0.0
+  __TEXT.__cstring: 0xd2
+  __TEXT.__const: 0x91d0
+  __TEXT_EXEC.__text: 0x50b84
+  __TEXT_EXEC.__auth_stubs: 0x200
   __DATA.__data: 0x158
   __DATA.__common: 0x60
   __DATA_CONST.__mod_init_func: 0x10
   __DATA_CONST.__mod_term_func: 0x10
-  __DATA_CONST.__const: 0x2bd8
+  __DATA_CONST.__const: 0x34c0
   __DATA_CONST.__kalloc_type: 0x80
-  __DATA_CONST.__auth_got: 0x108
+  __DATA_CONST.__auth_got: 0x100
   __DATA_CONST.__got: 0x58
-  UUID: 248CCEE7-56AF-3B42-A254-4C8B58988555
-  Functions: 98
-  Symbols:   352
-  CStrings:  18
+  UUID: 40CD8A32-D97B-3075-9E2B-F2C787103651
+  Functions: 97
+  Symbols:   350
+  CStrings:  11
 
Symbols:
+ __ZN7ASIOKit8teardownEv
+ __ZNK6IOPort18isConnectionActiveEv
- __ZN7ASIOKit16DqycVGt64ff4YTONEP11_baaOptions
- __ZN7ASIOKit16kKcutC1yTbOdNEHiEP11_baaOptions
- __ZN7OSArray12withCapacityEj
- __ZN8OSString11withCStringEPKc
CStrings:
+ "1211111212221212111"
- "1.2.840.113635.100.10.1"
- "1.2.840.113635.100.8.3"
- "1.2.840.113635.100.8.4"
- "1.2.840.113635.100.8.5"
- "1.2.840.113635.100.8.6"
- "1.2.840.113635.100.8.7"
- "121111121222121211"
- "{\"kMAOptionsBAAValidity\": 525600, \"kMAOptionsBAAOIDSToInclude\": [\"1.2.840.113635.100.10.1\", \"1.2.840.113635.100.8.3\", \"1.2.840.113635.100.8.4\", \"1.2.840.113635.100.8.5\", \"1.2.840.113635.100.8.6\", \"1.2.840.113635.100.8.7\"], \"kMAOptionsBAASCRTAttestation\": true}"
```
