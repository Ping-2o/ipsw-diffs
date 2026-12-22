## DumpPanic

> `/usr/libexec/DumpPanic`

### Sections with Same Size but Changed Content

- `__TEXT.__eh_frame`
- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_arraydata`
- `__DATA_CONST.__objc_arrayobj`
- `__DATA_CONST.__objc_dictobj`
- `__DATA_CONST.__objc_intobj`

```diff

-37.0.1.0.0
-  __TEXT.__text: 0x2b410
-  __TEXT.__auth_stubs: 0x1180
-  __TEXT.__objc_stubs: 0x2660
-  __TEXT.__objc_methlist: 0x8bc
-  __TEXT.__cstring: 0x2b8b
+41.80.5.0.0
+  __TEXT.__text: 0x3a474
+  __TEXT.__auth_stubs: 0x1320
+  __TEXT.__objc_stubs: 0x2760
+  __TEXT.__objc_methlist: 0x90c
+  __TEXT.__cstring: 0x3fc5
   __TEXT.__objc_classname: 0x12c
-  __TEXT.__objc_methtype: 0x546
-  __TEXT.__objc_methname: 0x1fdb
-  __TEXT.__const: 0x2e0
-  __TEXT.__gcc_except_tab: 0xbdc
-  __TEXT.__oslogstring: 0x49a8
+  __TEXT.__objc_methtype: 0x55b
+  __TEXT.__objc_methname: 0x211d
+  __TEXT.__const: 0xe73
+  __TEXT.__gcc_except_tab: 0xdec
+  __TEXT.__oslogstring: 0x5148
   __TEXT.__ustring: 0x1c6
-  __TEXT.__constg_swiftt: 0x90
-  __TEXT.__swift5_typeref: 0x8b
-  __TEXT.__swift5_reflstr: 0x27
-  __TEXT.__swift5_fieldmd: 0x34
-  __TEXT.__swift5_types: 0x4
-  __TEXT.__unwind_info: 0x8f0
+  __TEXT.__constg_swiftt: 0xdc
+  __TEXT.__swift5_typeref: 0xc3
+  __TEXT.__swift5_reflstr: 0x60
+  __TEXT.__swift5_fieldmd: 0x4c
+  __TEXT.__swift5_builtin: 0x14
+  __TEXT.__swift5_assocty: 0x18
+  __TEXT.__swift5_proto: 0xc
+  __TEXT.__swift5_types: 0x8
+  __TEXT.__unwind_info: 0xe90
   __TEXT.__eh_frame: 0xa0
-  __DATA_CONST.__const: 0x778
-  __DATA_CONST.__cfstring: 0x2400
+  __DATA_CONST.__const: 0x2308
+  __DATA_CONST.__cfstring: 0x29e0
   __DATA_CONST.__objc_classlist: 0x70
   __DATA_CONST.__objc_protolist: 0x10
   __DATA_CONST.__objc_imageinfo: 0x8

   __DATA_CONST.__objc_arrayobj: 0xc0
   __DATA_CONST.__objc_dictobj: 0x78
   __DATA_CONST.__objc_intobj: 0x78
-  __DATA_CONST.__auth_got: 0x8d8
-  __DATA_CONST.__got: 0x2b0
-  __DATA_CONST.__auth_ptr: 0x78
-  __DATA.__objc_const: 0x10e0
-  __DATA.__objc_selrefs: 0xb08
-  __DATA.__objc_ivar: 0xa0
-  __DATA.__objc_data: 0x528
-  __DATA.__data: 0x3b8
+  __DATA_CONST.__auth_got: 0x9a8
+  __DATA_CONST.__got: 0x2c8
+  __DATA_CONST.__auth_ptr: 0xd0
+  __DATA.__objc_const: 0x11c8
+  __DATA.__objc_selrefs: 0xb58
+  __DATA.__objc_ivar: 0xb0
+  __DATA.__objc_data: 0x568
+  __DATA.__data: 0x400
   __DATA.__common: 0x28
-  __DATA.__bss: 0xab8
+  __DATA.__bss: 0xc38
   __INFO_FILTER.__disable: 0x0
   - /AppleInternal/Library/Frameworks/TapToRadarKit.framework/TapToRadarKit
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: A56E5550-0FCE-38CD-8E5C-12984408B62F
-  Functions: 871
-  Symbols:   400
-  CStrings:  1340
+  UUID: EF940A7B-06D1-3D04-B10C-0E84BF4ED821
+  Functions: 1263
+  Symbols:   445
+  CStrings:  1764
 
Symbols:
+ _$s15CoreDiagnostics18PanicPatternActionO21collectFullLogArchiveyA2CmFWC
+ _$s8RawValueSYTl
+ _$sBi64_WV
+ _$sSH13_rawHashValue4seedS2i_tFTq
+ _$sSH4hash4intoys6HasherVz_tFTq
+ _$sSH9hashValueSivgTq
+ _$sSHMp
+ _$sSHSQTb
+ _$sSQ2eeoiySbx_xtFZTq
+ _$sSQMp
+ _$sSSN
+ _$sSY8rawValue03RawB0QzvgTq
+ _$sSY8rawValuexSg03RawB0Qz_tcfCTq
+ _$sSYMp
+ _$ss6HasherV5_seedABSi_tcfC
+ _$ss6HasherV8_combineyySuF
+ _$ss6HasherV9_finalizeSiyF
+ _CFDataGetLength
+ __ZNSt3__122__libcpp_verbose_abortEPKcz
+ __ZSt7nothrow
+ __ZTVN10__cxxabiv117__class_type_infoE
+ __ZTVN10__cxxabiv120__si_class_type_infoE
+ __ZdaPvSt19__type_descriptor_t
+ __ZdlPvSt19__type_descriptor_t
+ __ZnamRKSt9nothrow_t
+ __ZnwmRKSt9nothrow_t
+ __ZnwmSt19__type_descriptor_t
+ ___cxa_pure_virtual
+ ___tolower
+ __os_log_fault_impl
+ _arc4random
+ _dirname_r
+ _fdopen
+ _fgetxattr
+ _fsetxattr
+ _geteuid
+ _gzdopen
+ _mkstemp
+ _objc_retain_x28
+ _openat
+ _renameat
+ _strlen
+ _swift_arrayInitWithCopy
+ _swift_arrayInitWithTakeBackToFront
+ _swift_arrayInitWithTakeFrontToBack
+ _swift_release_x8
+ _swift_release_x9
+ _unlinkat
+ _vsnprintf
- _getxattr
- _mktemp
- _rename
- _setxattr
CStrings:
+ "\n\nFull log archive requested by pattern(s): %@"
+ "  %04zx  %s  |%s|\n"
+ "  -t, --intentional-panic\n              treat all inputs as intentional panic / test data\n\n"
+ " %02x%02x%02x%02x-%02x%02x-%02x%02x-%02x%02x-%02x%02x%02x%02x%02x%02x"
+ " %s="
+ " %s=%s"
+ " (0x%llx)\n"
+ " | "
+ "\""
+ "\"\n"
+ "\"%02x%02x%02x%02x-%02x%02x-%02x%02x-%02x%02x-%02x%02x%02x%02x%02x%02x\""
+ "\"%c%c%c%c\""
+ "\"%c%c%c%c%c%c%c%c\""
+ "\"%s\""
+ "\"%s\": "
+ "\"%u%%\""
+ "\"%u.%u\""
+ "\"0x%016llx\""
+ "\"0x%02x\""
+ "\"0x%04x\""
+ "\"0x%08x\""
+ "\"0x%llx\""
+ "\"name\": \"%s\""
+ "\"name\": \"Unknown(0x%llx)\""
+ "\"raw\": %s, "
+ "\"raw\": %s, \"bits\": ["
+ "\"}"
+ "%-*s: "
+ "%-*s: \""
+ "%-*s: \"%s\" (0x%llx)\n"
+ "%-*s: %02x%02x%02x%02x-%02x%02x-%02x%02x-%02x%02x-%02x%02x%02x%02x%02x%02x\n"
+ "%-*s: %s\n"
+ "%-*s: (%zu bytes)\n"
+ "%-*s: Unknown(0x%llx)\n"
+ "%llu"
+ "%s (level %u)"
+ "%s no longer refers to the core we processed, not removing it"
+ "%s:\n"
+ "%u%%"
+ "'%c%c%c%c%c%c%c%c'"
+ "'%c%c%c%c'"
+ "(unknown IOP)"
+ "(unnamed)"
+ "(unrecognised frame_size)"
+ ",\n"
+ ", "
+ "/private/var/tmp/panicregion.XXXXXXXX"
+ "0123456789abcdef"
+ "0x%016llx"
+ "0x%02x"
+ "0x%03x"
+ "0x%04x"
+ "0x%08x"
+ "0x%llx"
+ "2"
+ "=== %s (%c%c%c%c v%u.%u) ===\n"
+ "AIA"
+ "AP-requested crash"
+ "AWL"
+ "Access Flag fault (page)"
+ "Access Flag fault (section)"
+ "Access flag fault"
+ "Active Channel Valid"
+ "Add to panic"
+ "Address invalid"
+ "Agent Count"
+ "Agent Header"
+ "Agent ID"
+ "Agent Num"
+ "Alignment fault"
+ "Asynchronous external abort"
+ "Asynchronous parity error on memory access"
+ "Awake"
+ "BFSR"
+ "BRK"
+ "BRK instruction"
+ "Busy"
+ "CFSR"
+ "Cannot remove untrusted staged '%{public}@' : %{public}@"
+ "Command"
+ "Coprocessor abort (implementation defined)"
+ "Crashlog Header"
+ "DACCVIOL: data access violation"
+ "DATA ABORT"
+ "DIVBYZERO: divide by zero"
+ "Data"
+ "Data Abort (lower EL)"
+ "Data Abort (same EL)"
+ "Data ID"
+ "Debug"
+ "Debug event"
+ "DecodeError"
+ "Decoded JSON for RTKit crashlog from %{public}@ is not parseable: %{public}@"
+ "Decoded RTKit crashlog from %{public}@: severity %{public}@, exception 0x%04x, agents %{public}@"
+ "DecodedData"
+ "Development"
+ "Domain fault"
+ "Domain fault (page)"
+ "Domain fault (section)"
+ "DumpPanicDone cookie already exists at path %s"
+ "DumpPanicDone cookie at %s is not the file we wrote (mode 0%o uid %u)"
+ "EC=0x%02x (%s) IL=%u ISS=0x%06x"
+ "Embedded panic data could not be decoded; see the notes field in the full panic report for details."
+ "Erase"
+ "Exception"
+ "FAR"
+ "FAR Physical"
+ "FIQ"
+ "FP invalid"
+ "FP null"
+ "FSR"
+ "Fail"
+ "Failed to encode RTKit crashlog from %{public}@ to base64"
+ "Failed to open %s core compressed output file"
+ "Failed to rename compressed %s from %s to %s with error : %s"
+ "First Crash Agent ID"
+ "First Crash Agent Num"
+ "Flags"
+ "Floating point"
+ "Floating-point exception"
+ "Force Reset"
+ "Frame"
+ "Frame Size"
+ "Full log archive requested by %s"
+ "HARDFAULT"
+ "HiPri task"
+ "IACCVIOL: instruction access violation"
+ "IBUSERR: instruction bus error"
+ "IMPRECISERR: imprecise data bus error"
+ "INVPC: invalid PC on exception return"
+ "INVSTATE: invalid state"
+ "IRQ"
+ "Illegal Execution State"
+ "Inbox not ready"
+ "Inbox overflow"
+ "Incoming"
+ "Instruction Abort (lower EL)"
+ "Instruction Abort (same EL)"
+ "Instruction cache maintenance fault"
+ "Interrupt"
+ "LSPERR: fault during lazy FP save"
+ "Lockdown (implementation defined)"
+ "MLSPERR: fault during lazy FP save"
+ "MMFSR"
+ "MSR/MRS/System instruction"
+ "MSTKERR: fault on stacking"
+ "MUNSTKERR: fault on unstacking"
+ "Mailbox error"
+ "Memory access asynchronous parity error"
+ "Memory access synchronous parity error"
+ "Message"
+ "Multi-Agent Crashlog"
+ "Multi-agent crashlog names an NMI'd agent (exception 0x%04x) as the first crash -- producer bug?"
+ "NMI"
+ "NMI FIQ"
+ "NMI crash"
+ "NMI message crash"
+ "NMI message log"
+ "NOCP: no coprocessor"
+ "Nested Exception"
+ "Nested PC"
+ "No RTKit crashlog to process for %{public}@"
+ "No error"
+ "No matched panic pattern with a donate type"
+ "No response"
+ "Non-fatal crashlog"
+ "None"
+ "Other"
+ "Outbox not ready"
+ "Outbox overflow"
+ "Outbox underflow"
+ "Outbox uninit"
+ "Outgoing"
+ "Overflow"
+ "PANIC"
+ "PC"
+ "PC Alignment fault"
+ "PRECISERR: precise data bus error"
+ "PREFETCH ABORT"
+ "Panic"
+ "Payload"
+ "Payload size"
+ "Permission fault"
+ "Permission fault (page)"
+ "Permission fault (section)"
+ "Polling"
+ "Proxy host log"
+ "RTKit crashlog from %{public}@ decoded incompletely (flags 0x%08x): %{public}@"
+ "RTKit crashlog from %{public}@ did not decode: %{public}@"
+ "RTKit crashlog from %{public}@ not decoded: %{public}@"
+ "RTKit crashlog panic string from %{public}@ is not valid UTF-8"
+ "Read"
+ "Recoverable Panic"
+ "Register Frame (ARMv7-A)"
+ "Register Frame (ARMv8-R)"
+ "Register Frame (ARMv8/v9)"
+ "Register Frame (Cortex-M)"
+ "Register Frame (RISC-V RV32I)"
+ "Register Frame (cL4)"
+ "Release"
+ "Response"
+ "SERROR"
+ "SError"
+ "SError interrupt"
+ "SIMD/FP register access"
+ "SOCD report is not AWL platform data, type: %d, expected: %d"
+ "SOCD report too small for AWLData header: %zu < %zu"
+ "SOCD report too small for AWLDataPlatform_v%d: %zu < %zu"
+ "SP Alignment fault"
+ "STKERR: fault on stacking"
+ "STKOF: stack overflow"
+ "SVC"
+ "Severity"
+ "Stack check fault"
+ "Stack guard fault"
+ "Success"
+ "Synchronous external abort"
+ "Synchronous external abort (table walk)"
+ "Synchronous parity error (table walk)"
+ "Synchronous parity error on memory access"
+ "Syndrome"
+ "TB,V_intentional_panic"
+ "TLB conflict abort"
+ "The platform data version is too old, version: %d, minimum: 3"
+ "Tq,N,VcollectionLevel"
+ "Trace Buffer"
+ "Translation fault"
+ "Translation fault (page)"
+ "Translation fault (section)"
+ "Translation table walk ext abort (L1)"
+ "Translation table walk ext abort (L2)"
+ "Translation table walk parity error (L1)"
+ "Translation table walk parity error (L2)"
+ "Truncated"
+ "UFSR"
+ "UNALIGNED: unaligned memory access"
+ "UNDEF"
+ "UNDEFINSTR: undefined instruction"
+ "UNSTKERR: fault on unstacking"
+ "Unhandled SWI"
+ "Unknown"
+ "Unknown exception"
+ "Unknown platform data version: %d, decoding as v4"
+ "Unknown reason"
+ "Unknown(0x%llx)"
+ "Verify Failed"
+ "WFI or WFE instruction"
+ "Warning"
+ "Watchpoint"
+ "Write"
+ "[\n"
+ "[%@]"
+ "[%u]:\n"
+ "\\u%04x"
+ "]"
+ "]}"
+ "_input_core_dev"
+ "_input_core_fd"
+ "_input_core_ino"
+ "_intentional_panic"
+ "a0"
+ "a1"
+ "a2"
+ "a3"
+ "a4"
+ "a5"
+ "a6"
+ "a7"
+ "agent_count"
+ "agent_id"
+ "agent_version_unsupported"
+ "all_agents_failed"
+ "bad_function_call was thrown in -fno-exceptions mode"
+ "breakpoint"
+ "buffer_too_small"
+ "cfsr"
+ "closeInputCore"
+ "collectionLevel"
+ "collectionPatternUUIDs"
+ "control"
+ "corrupted_data"
+ "cpacr"
+ "data abort"
+ "dataUsingEncoding:"
+ "depth_exceeded"
+ "directory %s was not owned by root:wheel (uid %u gid %u), taking ownership"
+ "engine_unavailable"
+ "esr"
+ "exc_return"
+ "exception_flags"
+ "exception_number"
+ "exception_type"
+ "extra"
+ "f%d"
+ "failed to create DumpPanicDone cookie at path %s with error %s"
+ "failed to create a temporary file for the panic region. Error: %s"
+ "failed to create staged file %s with error: %s"
+ "failed to delete dumppanic in boot-args"
+ "failed to derive the directory holding %s with error: %s"
+ "failed to open directory %s with error: %s"
+ "failed to open the directory holding %s with error: %s"
+ "failed to remove %s with error: %s"
+ "false"
+ "far"
+ "far_physical"
+ "fatal"
+ "fdopen of %s failed with error: %s"
+ "fgetxattr %s returned error : %s"
+ "first_crash_agent"
+ "first_crash_chain"
+ "first_crash_depth"
+ "flag_coop"
+ "flag_restore_irq"
+ "floating point"
+ "flow error"
+ "footer_mismatch"
+ "force reset"
+ "fpcr"
+ "fpexc"
+ "fpmr"
+ "fpscr"
+ "fpsr"
+ "fpstatus"
+ "fsr"
+ "fstat of %s failed with error: %s"
+ "fstat of directory %s failed with error: %s"
+ "gp"
+ "gzdopen of %s/%s failed"
+ "gzdopen(%s, wb) error: %s"
+ "hard fault"
+ "hs:i:p:r:b:e:o:t"
+ "incomplete_log"
+ "index"
+ "initWithUTF8String:"
+ "initial"
+ "intentional-panic"
+ "intentional_panic"
+ "intstatus"
+ "invalid_param"
+ "invalid_signature"
+ "is_fatal"
+ "kernel panic"
+ "lr"
+ "lstat of %s failed with error: %s"
+ "lstat of staged '%{public}@' failed with error %s"
+ "nested"
+ "no-coredump"
+ "non_fatal"
+ "none"
+ "numberWithBool:"
+ "open(%s) error: %s"
+ "panic recovery"
+ "pc"
+ "prefetch abort"
+ "priority_masks"
+ "proxy host log"
+ "psr"
+ "q"
+ "q16@0:8"
+ "r%d"
+ "r0"
+ "r1"
+ "r10"
+ "r11"
+ "r12"
+ "r2"
+ "r3"
+ "r4"
+ "r5"
+ "r6"
+ "r7"
+ "r8"
+ "r9"
+ "ra"
+ "recoverable"
+ "refusing core at %s : not a regular file (mode 0%o)"
+ "refusing core at %s : owned by uid %u and not from a directory only uid %u can write"
+ "refusing core at %s : unexpected link count %u"
+ "refusing core at %s : writable by others (mode 0%o)"
+ "refusing to pull in staged '%{public}@' : not a file we wrote (mode 0%o uid %u nlink %u)"
+ "refusing untrusted directory %s (uid %u mode 0%o)"
+ "removeOriginalCore"
+ "reset/none"
+ "s0"
+ "s1"
+ "s10"
+ "s11"
+ "s2"
+ "s3"
+ "s4"
+ "s5"
+ "s6"
+ "s7"
+ "s8"
+ "s9"
+ "scratch"
+ "section decoder registration failed (%u)"
+ "section_size_invalid"
+ "sections"
+ "setCollectionLevel:"
+ "setCollectionPatternUUIDs:"
+ "setIntentional_panic:"
+ "severity"
+ "signature"
+ "sp"
+ "stack check fault"
+ "stack guard fault"
+ "stagedFileIsOurs:"
+ "staging compressed %s core at %s/%s"
+ "t0"
+ "t1"
+ "t2"
+ "t3"
+ "t4"
+ "t5"
+ "t6"
+ "tempUserSpaceCore.%08x%08x"
+ "total_leaf_agent_count"
+ "tp"
+ "true"
+ "truncated"
+ "truncated_log"
+ "undefined instruction"
+ "unknown (%u)"
+ "unknown HW exception"
+ "unknown section"
+ "unknown_section"
+ "unsupported_version"
+ "user_log"
+ "v24@0:8q16"
+ "warning_flags"
+ "warnings"
+ "watchpoint"
+ "x%d"
+ "x%d/%s"
+ "x%u"
+ "xpsr"
+ "zero"
+ "{"
+ "{\n"
+ "{\"len\": %zu, \"hex\": \""
+ "{\"len\": %zu, \"hex\": \"\"}"
+ "|"
+ "}"
+ "}\n"
+ "}\n{"
+ "},\n{"
- "%02llX"
- "-[CoreFileHandler getPanicRegion]"
- "/private/var/mobile/Library/Logs/CrashReporter/Panics/staged/tempUserSpaceCore.XXX"
- "/private/var/tmp/panicregion.XXX"
- "Empty RTKit crashlog data"
- "Failed to decode embedded panic data"
- "Failed to encode RTKit crashlog data to base64"
- "Failed to find matched panic pattern"
- "Failed to open %s core compressed output file with error %s"
- "Failed to rename compressed %s from %s to %s"
- "Invalid parameters for RTKit crashlog processing"
- "SOCD report too small for AWLDataPlatform_v3: %zu < %zu"
- "Successfully processed RTKit crashlog data (%zu bytes)"
- "The platform data is not with expected version, version: %d, expected: %d"
- "deleteBootArgDumppanic"
- "failed to creat() DumpPanicDone cookie at path %s with error %s"
- "getxattr %s returned error : %s"
- "gzopen %s"
- "gzopen(%s, wb) error: %s"
- "handlekernelcore.m"
- "hs:i:p:r:b:e:o:"
- "initWithCString:encoding:"
- "panicRegionTempFile != NULL"
```
