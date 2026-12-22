## com.apple.driver.AppleSEPManager

> `com.apple.driver.AppleSEPManager`

```diff

-928.0.2.0.0
-  __TEXT.__cstring: 0x1178f
-  __TEXT.__const: 0xded8
-  __TEXT_EXEC.__text: 0x44ce4
+928.80.2.0.0
+  __TEXT.__cstring: 0x118ce
+  __TEXT.__const: 0xdee2
+  __TEXT_EXEC.__text: 0x44ff0
   __TEXT_EXEC.__auth_stubs: 0xb20
   __DATA.__data: 0x168
   __DATA.__common: 0xc48
   __DATA.__bss: 0x4e
   __DATA_CONST.__mod_init_func: 0xc0
   __DATA_CONST.__mod_term_func: 0xc0
-  __DATA_CONST.__const: 0x9fc0
+  __DATA_CONST.__const: 0x9fd0
   __DATA_CONST.__kalloc_type: 0xe00
   __DATA_CONST.__kalloc_var: 0x50
   __DATA_CONST.__auth_got: 0x590
-  __DATA_CONST.__got: 0x140
+  __DATA_CONST.__got: 0x148
   __DATA_CONST.__auth_ptr: 0x38
-  UUID: 25C003F8-175F-35B7-B757-E469DB886D64
-  Functions: 2544
+  UUID: 59A22735-7DC0-3FA5-8707-04F1C44BFD96
+  Functions: 2551
   Symbols:   0
-  CStrings:  1493
+  CStrings:  1499
 
CStrings:
+ "!buffer_config_p->receive_OOL_data_p || buffer_config_p->receive_OOL_bytes_p"
+ "%s: FIPS reseed rejected: power transition in progress (pm state: %u, transition: %d)\n"
+ "12111112122212121112121222121111111111221222112111112122221111111112122222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222211222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222121211222222222222222222222222222222222221212"
+ "12111112122212121221122221111"
+ "AppleSEP:WARNING: Received unsupported SEP secure storage analytics version (%d), skipping\n"
+ "AppleSEP:WARNING: received OOL data of length %d but receive buffer only accommodates %zu\n"
+ "_recv_ool_size <= sep_page_size * ds->getReceiveOolMaxPages()"
+ "_recv_ool_size > 0"
+ "_recv_ool_size >= sep_page_size * ds->getReceiveOolMinPages()"
+ "_send_ool_size <= sep_page_size * ds->getSendOolMaxPages()"
+ "_send_ool_size > 0"
+ "_send_ool_size >= sep_page_size * ds->getSendOolMinPages()"
+ "in_msg_p->length == analytics_payload_len"
+ "in_msg_p->length >= sizeof(analytics.version)"
+ "nullptr != _xart_shutdown_lock"
+ "void AppleSEPManager::_xartShutdownForVolumeUnmount()"
- "%s: FIPS reseed rejected: system not in PM_STATE_ON (current: %u)\n"
- "121111121222121211121212221211111111112212221121111121222211111111121222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222112222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222221211222222222222222222222222222222222221212"
- "1211111212221212122111111"
- "IOReturn AppleSEPManager::_powerChangeNotificationHandler(void *, UInt32, IOService *, void *, vm_size_t)"
- "analytics.version == 1"
- "in_msg_p->length == sizeof(xart_analytics_t)"
- "ool_size <= ds->getSepPageSize() * ds->getReceiveOolMaxPages()"
- "ool_size <= ds->getSepPageSize() * ds->getSendOolMaxPages()"
- "ool_size >= ds->getSepPageSize() * ds->getReceiveOolMinPages()"
- "ool_size >= ds->getSepPageSize() * ds->getSendOolMinPages()"
```
