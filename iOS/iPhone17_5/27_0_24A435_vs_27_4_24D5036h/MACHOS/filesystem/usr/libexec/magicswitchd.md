## magicswitchd

> `/usr/libexec/magicswitchd`

### Sections with Same Size but Changed Content

- `__TEXT.__oslogstring`

```diff

-43.0.0.0.0
+44.0.0.0.0
   __TEXT.__text: 0xad48
   __TEXT.__auth_stubs: 0x5d0
   __TEXT.__objc_stubs: 0x1560

   - /usr/lib/libMobileGestalt.dylib
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: 569785A5-1703-35A6-AB97-28C7D2293903
+  UUID: 534D505F-4BF0-3B03-BE4E-501E2B1A2616
   Functions: 351
   Symbols:   152
   CStrings:  853
CStrings:
+ "MagicSwitchEnabler --- Launching; \"MagicSwitch-44\" \"3557\""
- "MagicSwitchEnabler --- Launching; \"MagicSwitch-43\" \"3527\""
```
