## com.apple.kernel

> `com.apple.kernel`

```diff

-13432.42.3.0.0
-  __TEXT.__const: 0x36f40
+13432.62.1.0.0
+  __TEXT.__const: 0x37740
   __TEXT.__copyio_vectors: 0xf0
-  __TEXT.__cstring: 0x8b816
-  __TEXT.__os_log: 0x41fdc
+  __TEXT.__cstring: 0x8cb68
+  __TEXT.__os_log: 0x42a63
   __TEXT.__eh_frame: 0x7e0
   __DATA_CONST.__hib_const: 0x120
-  __DATA_CONST.__const: 0xb8170
-  __DATA_CONST.__assert: 0x11a8
-  __DATA_CONST.__kalloc_type: 0x15080
+  __DATA_CONST.__const: 0xb8908
+  __DATA_CONST.__assert: 0x1284
+  __DATA_CONST.__kalloc_type: 0x15240
   __DATA_CONST.__kalloc_var: 0x8020
   __DATA_CONST.__exclaves_bt: 0xc0
   __DATA_CONST.__kern_brk_desc: 0x60

   __DATA_CONST.__auth_ptr: 0x8
   __DATA_SPTM.__const: 0x4c000
   __TEXT_EXEC.__exc: 0x1000
-  __TEXT_EXEC.__text: 0x8de40c
+  __TEXT_EXEC.__text: 0x8e9450
   __TEXT_EXEC.__hib_text: 0xf58
   __TEXT_BOOT_EXEC.__bootcode: 0x6a90
   __KLD.__text: 0x1664

   __LAST.__pinst: 0x8
   __LAST.__last: 0x0
   __KLDDATA.__cstring: 0x6e1
-  __KLDDATA.__const: 0x3c80
+  __KLDDATA.__const: 0x3cf0
   __KLDDATA.__mod_init_func: 0x8
   __KLDDATA.__mod_term_func: 0x8
   __KLDDATA.__bss: 0x1
-  __DATA.__data: 0x18229
-  __DATA.__lock_grp: 0x5d80
+  __DATA.__data: 0x18329
+  __DATA.__lock_grp: 0x5e88
   __DATA.__percpu: 0x78a0
-  __DATA.__common: 0x68e68
-  __DATA.__bss: 0xa52a0
+  __DATA.__common: 0x691b8
+  __DATA.__bss: 0xa7938
   __BOOTDATA.__data: 0x18000
   __BOOTDATA.__static_if: 0x1080
-  __BOOTDATA.__init_entry_set: 0x142f8
-  __BOOTDATA.__init: 0x17898
+  __BOOTDATA.__init_entry_set: 0x14928
+  __BOOTDATA.__init: 0x17a20
   __BOOTDATA.__static_ifinit: 0x20
   __PRELINK_TEXT.__text: 0x0
   __PRELINK_INFO.__info: 0x0

   __PLK_DATA_CONST.__data: 0x0
   __PLK_LLVM_COV.__llvm_covmap: 0x0
   __PLK_LINKEDIT.__data: 0x0
-  __LINKINFO.__symbolsets: 0x48de8
-  Functions: 21742
+  __LINKINFO.__symbolsets: 0x48f5f
+  Functions: 21809
   Symbols:   0
-  CStrings:  20949
+  CStrings:  21095
 
CStrings:
+ "!upl->is_copyout_from"
+ "%s n %p bad copy len %d @%s:%d"
+ "%s: %s: %d ipsec offload object(s) still installed at cleanup; deinstalling\n"
+ "%s: %s: %s not forwarding looped back packet"
+ "%s: %s: SA delete: unknown handle 0x%llx\n"
+ "%s: %s: SA selector transport %u is not an IPSEC_OFFLOAD_L4_* value\n"
+ "%s: %s: header too large for tso, mss %d"
+ "%s: %s: header too large to segment, mss %d"
+ "%s: %s: ipsec offload object table full\n"
+ "%s: %s: policy delete: unknown handle 0x%llx\n"
+ "%s: %s: policy selector transport %u is not an IPSEC_OFFLOAD_L4_* value\n"
+ "%s: %s: reclaimed %d ipsec offload object(s) after flush\n"
+ "%s: <pid %d> Disallow flow add, requested nexus mismatched with NECP result - requested ifindex %d policy <result %d ifindex %d>\n"
+ "%s: IPv6 payload length %u < extension headers %d"
+ "%s: NECP CLIENT FLOW TRACE <pid %d %s> <flow %s> <filter - flow %X client %X>: defuncting flow registration flags=0x%x\n\n"
+ "%s: NECP CLIENT FLOW TRACE <pid %d %s> <flow %s> <filter - flow %X client %X>: preserving resolve registration across interface-property drop flags=0x%x\n\n"
+ "%s: NECP_CLIENT_RESULT_LOG <pid %d %s> <result %d> <tunnel %d> <scope %d> <flowdivert %d> <filter %d> <result flags %X>: Updated client result\n\n"
+ "%s: TLS PSK derivation context add: duplicate inbound key ID %llu\n"
+ "%s: TLS PSK derivation context flush payload length is invalid (%lu)\n"
+ "%s: TLS PSK derivation context payload length is invalid (%lu)\n"
+ "%s: TLS PSK derivation context remove payload length is invalid (%lu)\n"
+ "%s: TLS derived PSK inbound copyin agent_uuid error (%d)\n"
+ "%s: TLS derived PSK inbound copyin params error (%d)\n"
+ "%s: TLS derived PSK inbound: no derivation context for key ID 0x%llx\n"
+ "%s: TLS derived PSK inbound: service ID too long (%zu > %d)\n"
+ "%s: TLS derived PSK inbound: user buffer too small (%zu < %zu)\n"
+ "%s: TLS derived PSK outbound copyin agent_uuid error (%d)\n"
+ "%s: TLS derived PSK outbound copyin params error (%d)\n"
+ "%s: TLS derived PSK outbound: service ID too long (%zu > %d)\n"
+ "%s: TLS derived PSK outbound: user buffer too small (%zu < %zu)\n"
+ "%s: bad TCP data offset"
+ "%s: changing cache attributes of page that may be UAT-mapped, pn=%#x, wimg_bits_prev=%#x, wimg_bits_new=%#x, update_pp_attr=%d @%s:%d"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/xnu/bsd/net/if_fake_ipsec.c"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/xnu/bsd/netkey/key_offload.c"
+ "/Library/Caches/com.apple.xbs/<UUID>/TemporaryDirectory.<TMP>/Sources/xnu/bsd/skywalk/nexus/netif/nx_netif_ipsec.c"
+ "11111122"
+ "111111222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222221121122222222222211222122112222121"
+ "111121222222222222221222222122"
+ "11112221122222211111121"
+ "111221"
+ "112222221212221222222222222222222222222221122222"
+ "2111111222222222222122222112111111221"
+ "2211122022222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222022212122222111111122221111111222221111112222211111122222111111222221122221112221111211111110"
+ "2212122222222222222222112222212111111112211222112"
+ "<unavailable>"
+ "Attempted fault on a copy of a file beyond snapshotted file size\n"
+ "Attempted fault on a copy of a file beyond snapshotted file size via vm_fault_page\n"
+ "B16@?0^{task={lck_mtx_s=b24b8I(lck_mtx_state={?=b28b1b1b1b1SS}IQ)}{os_refcnt=AI}BBBBIIQ^{_vm_map}{queue_entry=^{queue_entry}^{queue_entry}}^{task_watchports}^v{queue_entry=^{queue_entry}^{queue_entry}}^{restartable_ranges}^{processor_set}^{affinity_space}iIiiissiQ{recount_task=^{recount_track}^{recount_usage}}{lck_mtx_s=b24b8I(lck_mtx_state={?=b28b1b1b1b1SS}IQ)}[4^{ipc_port}][14{exception_action=^{ipc_port}iiii^{label}}]{hardened_exception_action={exception_action=^{ipc_port}iiii^{label}}II}^{ipc_port}^{ipc_port}^{ipc_port}^{ipc_port}^{ipc_port}[3^{ipc_port}]^^{ipc_port}^{ipc_space}^{task_token_data}^{ledger}{queue_entry=^{queue_entry}^{queue_entry}}iI^vQQCACQQQiBBBB^Q^Q^Q^Q^Q^QIIIIII^{proc_ro}^{kcdata_descriptor}Q{queue_entry=^{queue_entry}^{queue_entry}}^{label}IIQQ{cpc_task=B}ACBBBBb4b4b4b4CCCCCB*^{vm_shared_region}QQQ^{thread_call}{queue_entry=^{queue_entry}^{queue_entry}}ii^{bank_task}^{ipc_importance_task}{vm_extmod_statistics=qqqqqq}{task_requested_policy=b1b1b2b2b1b1b2b1b3b3b3b1b5b3b3b1b3b1b1b3b1b3b1b1b1b4b12}{task_effective_policy=b1b1b2b1b1b1b2b1b1b3b3b1b1b1b4b1b1b1b3b3b1b1b1b1b1b26}{task_pend_token=(?={?=b1b1b1b1b1b1b1b1b1b1b1b1b1b1}I)}b1b1b1b1b1b27AI^{io_stat_info}{task_writes_counters=QQQQ}{task_writes_counters=QQQQ}{_cpu_time_qos_stats=QQQQQQQ}{_cpu_time_qos_stats=QQQQQQQ}IIQQCCCiii{queue_entry=^{queue_entry}^{queue_entry}}{lck_mtx_s=b24b8I(lck_mtx_state={?=b28b1b1b1b1SS}IQ)}b16b1b1b1b1b1b1b1b2b1b6c[2^{coalition}][2{queue_entry=^{queue_entry}^{queue_entry}}]Q^vCCCCIQ{queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}IQQ[16C]Q^{_vmobject_list_output_}II^{vm_deferred_reclamation_metadata_s}^v^vIQCAB{task_security_config=(?={?=b1b1b1b3b1b1b1b1b1b1C}I)}AQ}8"
+ "Flush ipsec offload state when a feth is destroyed, like IOSkywalkFamily"
+ "Hold the ipsec gate this many ms after a simulated disable (test only)"
+ "IOExclaveLPW: operation start: LPW(%llx, %llx) types %llx id %llx\n"
+ "IOExclaveLPW: operation stop: id %llx\n"
+ "IOPlatformRootUnmountAction"
+ "IPTunnel (%s%d, %X)"
+ "IPsec offload SA adds that found the same SPI still installed"
+ "IPsec offload SAs currently installed in the fake driver"
+ "IPsec offload adds refused for a selector transport outside the KPI enum"
+ "IPsec offload objects reclaimed at interface teardown (should be 0)"
+ "IPsec offload objects the driver reclaimed after a flush (raced adds only)"
+ "IPsec offload policies currently installed in the fake driver"
+ "Invalid vmo_snapshot_policy value: %u @%s:%d"
+ "No TLS PSK derivation context received"
+ "No TLS PSK derivation context remove request received"
+ "Number of pages currently deferred for SK Framebank withdrawal"
+ "Re-enable ipsec offload on the named feth after a simulated disable (test only)"
+ "Request to add TLS PSK derivation context"
+ "Request to flush TLS PSK derivation contexts"
+ "Request to remove TLS PSK derivation context"
+ "SA"
+ "SK[%u]: %-30s %s: ipsec offload capability has no io_release; offload disabled\n"
+ "SK[%u]: %-30s %s: ipsec offload capability rejected (%d); sent io_version %u, io_ops_version %u\n"
+ "SK[%u]: %-30s %s: no ipsec offload capability (%d)\n"
+ "SK[%u]: %-30s fsw %p FREE (unconstructed)\n"
+ "SK[%u]: %-30s nexus %p advisory region \"%s\" alloc failed\n"
+ "Simulate an interface disable's ipsec teardown on the named feth (test only)"
+ "SocketScoped (%s%d, %X)"
+ "Stall an IPsec offload SA add this many ms before it returns (test only)"
+ "Stall an IPsec offload SA delete this many ms before it runs (test only)"
+ "Stall an IPsec offload policy add this many ms before it returns (test only)"
+ "TLS derived PSK inbound: agent not found"
+ "TLS derived PSK inbound: caller is not a platform binary"
+ "TLS derived PSK inbound: failed to write response TLV"
+ "TLS derived PSK inbound: missing instance ID or nonce"
+ "TLS derived PSK inbound: missing required TLVs"
+ "TLS derived PSK inbound: missing service ID"
+ "TLS derived PSK outbound: agent not found"
+ "TLS derived PSK outbound: failed to write response TLVs"
+ "TLS derived PSK outbound: missing instance ID"
+ "TLS derived PSK outbound: missing required TLVs"
+ "TLS derived PSK outbound: missing service ID"
+ "TLS derived PSK outbound: no outbound derivation context"
+ "bootinfo.scid <= UINT16_MAX"
+ "bytes_lost (%u) smaller than clamped length (%u)"
+ "c->scid <= UINT16_MAX"
+ "capab.io_ops->ops_policy_add != NULL"
+ "capab.io_ops->ops_policy_delete != NULL"
+ "capab.io_ops->ops_sa_add != NULL"
+ "capab.io_ops->ops_sa_delete != NULL"
+ "clamp partial-below RACK segment [%u, %u) flags 0x%x to snd_una %u"
+ "com.apple.developer.networking.ipoptions.restricted-access"
+ "com.apple.xpc.launchd"
+ "com.apple.xpc.proxy"
+ "ctx"
+ "ctx->scid == scid"
+ "exclaves: Scheduler: Unexpected thread terminate: scid 0x%hx terminated scid 0x%hx\n @%s:%d"
+ "exclaves: panic thread init: failed to find stackshot service @%s:%d"
+ "exclaves: xnu proxy endpoint call failed:\tendpoint id %ld scid 0x%hx status %u\n @%s:%d"
+ "exclaves_ctx.c"
+ "exclaves_memory_pa_page_is_sk_shared_rw( trunc_page_64(ipcb_paddr))"
+ "feth_ipsec_cleanup"
+ "feth_ipsec_gate_owner == current_thread()"
+ "feth_ipsec_obj_purge"
+ "feth_ipsec_policy_count > 0"
+ "feth_ipsec_sa_count > 0"
+ "file copy snapshot statistics"
+ "file copy snapshot violations"
+ "file copy snapshot violations from kernel"
+ "fsw_free_unconstructed"
+ "io->io_refcnt > 0"
+ "ipcb"
+ "ipsec_offload_add_return_delay_ms"
+ "ipsec_offload_bad_transport"
+ "ipsec_offload_delete_delay_ms"
+ "ipsec_offload_disable"
+ "ipsec_offload_disable_hold_ms"
+ "ipsec_offload_dup_spi"
+ "ipsec_offload_enable"
+ "ipsec_offload_flush_on_destroy"
+ "ipsec_offload_leaked"
+ "ipsec_offload_policy_add_return_delay_ms"
+ "ipsec_offload_policy_count"
+ "ipsec_offload_policy_count > 0"
+ "ipsec_offload_reclaimed"
+ "ipsec_offload_sa_count"
+ "ipsec_offload_sav_count > 0"
+ "kernel_violations"
+ "key_flush_offload_for_ifnet: %s: removed %u offloaded SA(s), %u policy(ies)\n"
+ "key_install_offload_policy: handle 0x%llx abandoned to an in-progress teardown\n"
+ "key_install_offload_sa: handle 0x%llx abandoned to an in-progress teardown\n"
+ "key_offload_delete"
+ "key_offload_issue_deletes: %s delete failed %d\n"
+ "kill_footprint_pages"
+ "kill_pages_freed"
+ "necp_client_acquire_tls_derived_psk_inbound"
+ "necp_client_acquire_tls_derived_psk_inbound bad input"
+ "necp_client_acquire_tls_derived_psk_outbound"
+ "necp_client_acquire_tls_derived_psk_outbound bad input"
+ "necp_defunct_flow_registration"
+ "netagent_acquire_tls_derived_psk_inbound"
+ "netagent_acquire_tls_derived_psk_outbound"
+ "netagent_handle_tls_psk_derivation_context_add_setopt"
+ "netagent_handle_tls_psk_derivation_context_flush_setopt"
+ "netagent_handle_tls_psk_derivation_context_remove_setopt"
+ "nx_advisory_alloc"
+ "nx_netif_ipsec_offload_configure"
+ "nx_netif_ipsec_offload_retain"
+ "offload interface teardowns"
+ "offload_flush_generation"
+ "oslog_metadata_version"
+ "pageout_freed_external_executable"
+ "pageout_freed_external_sharedcache"
+ "pageout_freed_external_sharedcache_executable"
+ "pageout_freed_internal"
+ "pageout_freed_speculative_sharedcache"
+ "phystokv_reason: illegal phys->kv translation of pa=0x%llx (reasons=0x%b) @%s:%d"
+ "phystokv_reason: invalid reasons 0x%x (pa=0x%llx) @%s:%d"
+ "phystokv_reason_enforce"
+ "pmap_fast_faults"
+ "pmap_force_fast_faults"
+ "pmap_spurious_fast_faults"
+ "pti != NULL && pti->pt_tty == tp"
+ "site.struct key_offload_delete"
+ "site.struct netagent_tls_psk_derivation_context"
+ "site.struct netif_ipsec_offload"
+ "site.struct os_log_metadata_entry"
+ "sk_deferred_page_count"
+ "snapshot"
+ "stale RACK segment [%u, %u) flags 0x%x at or below snd_una %u"
+ "subtable"
+ "subtable[lo] == NULL"
+ "trunc_page_64(ipcb_paddr) == trunc_page_64( ipcb_paddr + sizeof(Exclaves_L4_IpcBuffer_t) - 1)"
+ "v24@?0^{thread=(?={queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}{mpsc_queue_chain=A^{mpsc_queue_chain}}{priority_queue_entry_sched=^{priority_queue_entry_sched}^{priority_queue_entry_sched}b16b48})Q{?=^{processor}}(?=^{waitq}^{waitq_set}^{select_set})^{turnstile}^v{priority_queue_sched_max=^{priority_queue_entry_sched}}{priority_queue_sched_max=^{priority_queue_entry_sched}}B[2B][2B][2B]b1b1b0c{priority_queue_entry_stable=^{priority_queue_entry_stable}^{priority_queue_entry_stable}b16b48Q}{priority_queue_entry_sched=^{priority_queue_entry_sched}^{priority_queue_entry_sched}b16b48}{queue_entry=^{queue_entry}^{queue_entry}}{lck_spin_s={hslock=Q}Q}{lck_spin_s={hslock=Q}Q}SBBCIIi(thread_rr_state=I{?=CCS})^?^vQQ{machine_thread=I^{arm_context}^{arm_saved_state}^{arm_neon_saved_state}^{arm_saved_state}(?=^{arm_state_hdr}^{?}^{arm_amx_saved_state})Q^{arm_debug_aggregate_state}QQ^vQ{perfcontrol_state=[8Q]}QQ(?=qS)^{cpu_data}ISBBQQQQB}iiiCIIIsssssSsiAII{smrq_slist_head={?=^{smrq_slink}}}^{vm_map_lock_ctx}ii^{timer_call}{?=IIIBCQ}QQQQQQ^{thread_group}^{processor}^{processor}^{processor}QQQQ^?IIIIIIIIQQQQQ{timer=QQ}{recount_thread=^{recount_track}QI}Q{queue_entry=^{queue_entry}^{queue_entry}}^{affinity_set}^{task_watcher}(?={?={?=QQII}Q^{ipc_object}iIIII^{ipc_kmsg}}{?=^{semaphore}^{semaphore}ii^?}{?=[8^v]})(?=^{thread_call_thread_state}{?=iiqq})iiBBI{circle_queue_head=^{queue_entry}}^{ipc_port}Q{queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}^{thread_ro}^{_vm_map}^{timer_call}SBb1b1b1b1b1b1b1b1b0AI{lck_mtx_s=b24b8I(lck_mtx_state={?=b28b1b1b1b1SS}IQ)}^{ipc_port}[3^{ipc_port}]^{ipc_port}QIIiI^{ipc_voucher}IIIIIAS^Q^vII^{ledger}^{ledger}^{ledger}QQQII{thread_requested_policy=b1b1b2b2b1b1b3b3b1b3b4b3b3b3b1b3b3b2b1b23}{thread_effective_policy=b1b2b1b1b1b1b1b3b3b3b4b3b1b1b38}^{thread_qos_override}ICCAS^{io_stat_info}IIIISb1b1b1b1b1b11C^{thread_group}^{thread_group}^{thread_group}(?=^{thread_group}^{thread_group})^{work_interval}IiiiIi^v^{knote}Q^{exclaves_ctx}ISAS^{task}{queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}{ipc_sec_policy_in_flight_violation_info=*Ii}}8^{thread=(?={queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}{mpsc_queue_chain=A^{mpsc_queue_chain}}{priority_queue_entry_sched=^{priority_queue_entry_sched}^{priority_queue_entry_sched}b16b48})Q{?=^{processor}}(?=^{waitq}^{waitq_set}^{select_set})^{turnstile}^v{priority_queue_sched_max=^{priority_queue_entry_sched}}{priority_queue_sched_max=^{priority_queue_entry_sched}}B[2B][2B][2B]b1b1b0c{priority_queue_entry_stable=^{priority_queue_entry_stable}^{priority_queue_entry_stable}b16b48Q}{priority_queue_entry_sched=^{priority_queue_entry_sched}^{priority_queue_entry_sched}b16b48}{queue_entry=^{queue_entry}^{queue_entry}}{lck_spin_s={hslock=Q}Q}{lck_spin_s={hslock=Q}Q}SBBCIIi(thread_rr_state=I{?=CCS})^?^vQQ{machine_thread=I^{arm_context}^{arm_saved_state}^{arm_neon_saved_state}^{arm_saved_state}(?=^{arm_state_hdr}^{?}^{arm_amx_saved_state})Q^{arm_debug_aggregate_state}QQ^vQ{perfcontrol_state=[8Q]}QQ(?=qS)^{cpu_data}ISBBQQQQB}iiiCIIIsssssSsiAII{smrq_slist_head={?=^{smrq_slink}}}^{vm_map_lock_ctx}ii^{timer_call}{?=IIIBCQ}QQQQQQ^{thread_group}^{processor}^{processor}^{processor}QQQQ^?IIIIIIIIQQQQQ{timer=QQ}{recount_thread=^{recount_track}QI}Q{queue_entry=^{queue_entry}^{queue_entry}}^{affinity_set}^{task_watcher}(?={?={?=QQII}Q^{ipc_object}iIIII^{ipc_kmsg}}{?=^{semaphore}^{semaphore}ii^?}{?=[8^v]})(?=^{thread_call_thread_state}{?=iiqq})iiBBI{circle_queue_head=^{queue_entry}}^{ipc_port}Q{queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}^{thread_ro}^{_vm_map}^{timer_call}SBb1b1b1b1b1b1b1b1b0AI{lck_mtx_s=b24b8I(lck_mtx_state={?=b28b1b1b1b1SS}IQ)}^{ipc_port}[3^{ipc_port}]^{ipc_port}QIIiI^{ipc_voucher}IIIIIAS^Q^vII^{ledger}^{ledger}^{ledger}QQQII{thread_requested_policy=b1b1b2b2b1b1b3b3b1b3b4b3b3b3b1b3b3b2b1b23}{thread_effective_policy=b1b2b1b1b1b1b1b3b3b3b4b3b1b1b38}^{thread_qos_override}ICCAS^{io_stat_info}IIIISb1b1b1b1b1b11C^{thread_group}^{thread_group}^{thread_group}(?=^{thread_group}^{thread_group})^{work_interval}IiiiIi^v^{knote}Q^{exclaves_ctx}ISAS^{task}{queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}{ipc_sec_policy_in_flight_violation_info=*Ii}}16"
+ "v24@?0{exclaveindicatorcontroller_cpstate_s=QQ}8"
+ "violations"
+ "vm_upl_sk_retype_back: kalloc_type failed for %llu pages @%s:%d"
+ "vnode_link_lock_suspended"
- "%s: NECP_CLIENT_RESULT_LOG <pid %d %s> <result %d> <tunnel %d> <scope %d> <flowdivert %d> <filter %d>: Updated client result\n\n"
- "11111122222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222221121122222222222211222122112222121"
- "11112122222222222222122222122"
- "11112221122222211121"
- "11222222121222122222222222222222222222222112222"
- "21111112222222222122222112111111221"
- "21212"
- "22111220222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222220222121222221111111222211111112222211111122222111111222221111112222211222211122211112111111111111"
- "2212122222222222222222222212111111112211222112"
- "32-bit 4k commpage not currently supported for SPTM configurations @%s:%d"
- "B16@?0^{task={lck_mtx_s=b24b8I(lck_mtx_state={?=b28b1b1b1b1SS}IQ)}{os_refcnt=AI}BBBBIIQ^{_vm_map}{queue_entry=^{queue_entry}^{queue_entry}}^{task_watchports}^v{queue_entry=^{queue_entry}^{queue_entry}}^{restartable_ranges}^{processor_set}^{affinity_space}iIiiissiQ{recount_task=^{recount_track}^{recount_usage}}{lck_mtx_s=b24b8I(lck_mtx_state={?=b28b1b1b1b1SS}IQ)}[4^{ipc_port}][14{exception_action=^{ipc_port}iiii^{label}}]{hardened_exception_action={exception_action=^{ipc_port}iiii^{label}}II}^{ipc_port}^{ipc_port}^{ipc_port}^{ipc_port}^{ipc_port}[3^{ipc_port}]^^{ipc_port}^{ipc_space}^{task_token_data}^{ledger}{queue_entry=^{queue_entry}^{queue_entry}}iI^vQQCACQQQiBBBB^Q^Q^Q^Q^Q^QIIIIII^{proc_ro}^{kcdata_descriptor}Q{queue_entry=^{queue_entry}^{queue_entry}}^{label}IIQQ{cpc_task=B}ACBBBBb4b4b4b4CCCCCB*^{vm_shared_region}QQQ^{thread_call}{queue_entry=^{queue_entry}^{queue_entry}}ii^{bank_task}^{ipc_importance_task}{vm_extmod_statistics=qqqqqq}{task_requested_policy=b1b1b2b2b1b1b2b1b3b3b3b1b5b3b3b1b3b1b1b3b1b3b1b1b1b4b12}{task_effective_policy=b1b1b2b1b1b1b2b1b1b3b3b1b1b1b4b1b1b1b3b3b1b1b1b1b1b26}{task_pend_token=(?={?=b1b1b1b1b1b1b1b1b1b1b1b1b1b1}I)}b1b1b1b1b1b27AI^{io_stat_info}{task_writes_counters=QQQQ}{task_writes_counters=QQQQ}{_cpu_time_qos_stats=QQQQQQQ}{_cpu_time_qos_stats=QQQQQQQ}IIQQCCCiii{queue_entry=^{queue_entry}^{queue_entry}}{lck_mtx_s=b24b8I(lck_mtx_state={?=b28b1b1b1b1SS}IQ)}b16b1b1b1b1b1b1b1b2b1b6c[2^{coalition}][2{queue_entry=^{queue_entry}^{queue_entry}}]Q^vCCCCIQ{queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}IQQ[16C]Q^{_vmobject_list_output_}II^{vm_deferred_reclamation_metadata_s}^v^vIQC{task_security_config=(?={?=b1b1b1b3b1b1b1b1b1b1C}I)}AQ}8"
- "LPW(%llx, %llx)"
- "SK[%u]: %-30s %s does not support ipsec offload\n"
- "SK[%u]: %-30s ifp %p || ifp->if_na %p\n"
- "SK[%u]: %-30s ipsec offload capab error: %d\n"
- "SK[%u]: %-30s nif == NULL\n"
- "check_ipsec_offload"
- "configure_capab_ipsec_offload"
- "exclaves: Scheduler: Unexpected thread terminate: scid 0x%lx terminated scid 0x%llx\n @%s:%d"
- "exclaves: unexpected exclaves_run return value %d @%s:%d"
- "exclaves: xnu proxy endpoint call failed:\tendpoint id %ld scid 0x%lx status %u\n @%s:%d"
- "exclaves_memory_pa_page_is_sk_shared_rw(trunc_page_64(ipcb_paddr))"
- "ipsec_offload->io_ops.ops_policy_add != NULL"
- "ipsec_offload->io_ops.ops_policy_delete != NULL"
- "ipsec_offload->io_ops.ops_sa_add != NULL"
- "ipsec_offload->io_ops.ops_sa_delete != NULL"
- "ipsec_offload->io_prov_ctx != NULL"
- "key_delsp: offload policy delete failed %d\n"
- "key_reset_sav: offload delete failed %d\n"
- "ln->ln_state > ND6_LLINFO_INCOMPLETE"
- "object_no_shadowing_extra_refs"
- "object_pageout_clean_but_shadowing"
- "object_pageout_clean_no_shadowing"
- "pageout_clean_but_shadowing"
- "pageout_clean_no_shadowing"
- "site.struct exclaves_ctx"
- "stale RACK segment [%u, %u) flags 0x%x below snd_una %u"
- "terminated->threadHostId == ctid"
- "trunc_page_64(ipcb_paddr) == trunc_page_64(ipcb_paddr + sizeof(Exclaves_L4_IpcBuffer_t) - 1)"
- "v24@?0^{thread=(?={queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}{mpsc_queue_chain=A^{mpsc_queue_chain}}{priority_queue_entry_sched=^{priority_queue_entry_sched}^{priority_queue_entry_sched}b16b48})Q{?=^{processor}}(?=^{waitq}^{waitq_set}^{select_set})^{turnstile}^v{priority_queue_sched_max=^{priority_queue_entry_sched}}{priority_queue_sched_max=^{priority_queue_entry_sched}}B[2B][2B][2B]b1b1b0c{priority_queue_entry_stable=^{priority_queue_entry_stable}^{priority_queue_entry_stable}b16b48Q}{priority_queue_entry_sched=^{priority_queue_entry_sched}^{priority_queue_entry_sched}b16b48}{queue_entry=^{queue_entry}^{queue_entry}}{lck_spin_s={hslock=Q}Q}{lck_spin_s={hslock=Q}Q}SBBCIIi(thread_rr_state=I{?=CCS})^?^vQQ{machine_thread=I^{arm_context}^{arm_saved_state}^{arm_neon_saved_state}^{arm_saved_state}(?=^{arm_state_hdr}^{?}^{arm_amx_saved_state})Q^{arm_debug_aggregate_state}QQ^vQ{perfcontrol_state=[8Q]}QQ(?=qS)^{cpu_data}ISBBQQQQB}iiiCIIIsssssSsiAII{smrq_slist_head={?=^{smrq_slink}}}^{vm_map_lock_ctx}ii^{timer_call}{?=IIIBCQ}QQQQQQ^{thread_group}^{processor}^{processor}^{processor}QQQQ^?IIIIIIIIQQQQQ{timer=QQ}{recount_thread=^{recount_track}QI}Q{queue_entry=^{queue_entry}^{queue_entry}}^{affinity_set}^{task_watcher}(?={?={?=QQII}Q^{ipc_object}iIIII^{ipc_kmsg}}{?=^{semaphore}^{semaphore}ii^?}{?=[8^v]})(?=^{thread_call_thread_state}{?=iiqq})iiI{circle_queue_head=^{queue_entry}}^{ipc_port}BB{queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}^{thread_ro}^{_vm_map}^{timer_call}SBb1b1b1b1b1b1b1b1b0AI{lck_mtx_s=b24b8I(lck_mtx_state={?=b28b1b1b1b1SS}IQ)}^{ipc_port}[3^{ipc_port}]^{ipc_port}QIIiI^{ipc_voucher}IIIIIAS^Q^vII^{ledger}^{ledger}^{ledger}QQQII{thread_requested_policy=b1b1b2b2b1b1b3b3b1b3b4b3b3b3b1b3b3b2b1b23}{thread_effective_policy=b1b2b1b1b1b1b1b3b3b3b4b3b1b1b38}^{thread_qos_override}ICCAS^{io_stat_info}IIIISb1b1b1b1b1b11C^{thread_group}^{thread_group}^{thread_group}(?=^{thread_group}^{thread_group})^{work_interval}IiiiIi^v^{knote}Q^{exclaves_ctx}ISAS^{task}{queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}{ipc_sec_policy_in_flight_violation_info=*Ii}}8^{thread=(?={queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}{mpsc_queue_chain=A^{mpsc_queue_chain}}{priority_queue_entry_sched=^{priority_queue_entry_sched}^{priority_queue_entry_sched}b16b48})Q{?=^{processor}}(?=^{waitq}^{waitq_set}^{select_set})^{turnstile}^v{priority_queue_sched_max=^{priority_queue_entry_sched}}{priority_queue_sched_max=^{priority_queue_entry_sched}}B[2B][2B][2B]b1b1b0c{priority_queue_entry_stable=^{priority_queue_entry_stable}^{priority_queue_entry_stable}b16b48Q}{priority_queue_entry_sched=^{priority_queue_entry_sched}^{priority_queue_entry_sched}b16b48}{queue_entry=^{queue_entry}^{queue_entry}}{lck_spin_s={hslock=Q}Q}{lck_spin_s={hslock=Q}Q}SBBCIIi(thread_rr_state=I{?=CCS})^?^vQQ{machine_thread=I^{arm_context}^{arm_saved_state}^{arm_neon_saved_state}^{arm_saved_state}(?=^{arm_state_hdr}^{?}^{arm_amx_saved_state})Q^{arm_debug_aggregate_state}QQ^vQ{perfcontrol_state=[8Q]}QQ(?=qS)^{cpu_data}ISBBQQQQB}iiiCIIIsssssSsiAII{smrq_slist_head={?=^{smrq_slink}}}^{vm_map_lock_ctx}ii^{timer_call}{?=IIIBCQ}QQQQQQ^{thread_group}^{processor}^{processor}^{processor}QQQQ^?IIIIIIIIQQQQQ{timer=QQ}{recount_thread=^{recount_track}QI}Q{queue_entry=^{queue_entry}^{queue_entry}}^{affinity_set}^{task_watcher}(?={?={?=QQII}Q^{ipc_object}iIIII^{ipc_kmsg}}{?=^{semaphore}^{semaphore}ii^?}{?=[8^v]})(?=^{thread_call_thread_state}{?=iiqq})iiI{circle_queue_head=^{queue_entry}}^{ipc_port}BB{queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}^{thread_ro}^{_vm_map}^{timer_call}SBb1b1b1b1b1b1b1b1b0AI{lck_mtx_s=b24b8I(lck_mtx_state={?=b28b1b1b1b1SS}IQ)}^{ipc_port}[3^{ipc_port}]^{ipc_port}QIIiI^{ipc_voucher}IIIIIAS^Q^vII^{ledger}^{ledger}^{ledger}QQQII{thread_requested_policy=b1b1b2b2b1b1b3b3b1b3b4b3b3b3b1b3b3b2b1b23}{thread_effective_policy=b1b2b1b1b1b1b1b3b3b3b4b3b1b1b38}^{thread_qos_override}ICCAS^{io_stat_info}IIIISb1b1b1b1b1b11C^{thread_group}^{thread_group}^{thread_group}(?=^{thread_group}^{thread_group})^{work_interval}IiiiIi^v^{knote}Q^{exclaves_ctx}ISAS^{task}{queue_entry=^{queue_entry}^{queue_entry}}{queue_entry=^{queue_entry}^{queue_entry}}{ipc_sec_policy_in_flight_violation_info=*Ii}}16"
```
