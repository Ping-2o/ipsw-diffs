## libquic.dylib

> `/usr/lib/libquic.dylib`

```diff

-6681.42.3.0.0
-  __TEXT.__text: 0xd116c
+6681.62.1.0.0
+  __TEXT.__text: 0xd23c0
   __TEXT.__objc_methlist: 0x244
   __TEXT.__const: 0x3b5
-  __TEXT.__cstring: 0x8907
-  __TEXT.__oslogstring: 0x12684
-  __TEXT.__unwind_info: 0xd18
+  __TEXT.__cstring: 0x899c
+  __TEXT.__oslogstring: 0x12961
+  __TEXT.__unwind_info: 0xd28
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __AUTH_CONST.__const: 0xcd0
   __AUTH_CONST.__cfstring: 0x1320
   __AUTH_CONST.__objc_const: 0xf8
-  __AUTH_CONST.__auth_got: 0xdd0
+  __AUTH_CONST.__auth_got: 0xdd8
   __AUTH.__objc_data: 0x28
   __AUTH.__data: 0x118
   __DATA.__objc_ivar: 0xc

   - /System/Library/Frameworks/Security.framework/Security
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  Functions: 1160
-  Symbols:   1663
-  CStrings:  2623
+  Functions: 1164
+  Symbols:   1668
+  CStrings:  2633
 
Symbols:
+ _nw_quic_connection_add_derived_tls_epsk
+ _quic_conn_reset_streams_after_early_data_rejection
+ _quic_packet_builder_get_pending_stream_frame_count
+ _quic_packet_builder_remove_stream_frames
+ _quic_packet_insert_frame
CStrings:
+ "%{public}s %{public}s [%{public}s-%{public}s] [S%llu] received STREAM_DATA_BLOCKED (max=%llu), app read %llu bytes and has yet to read %llu bytes, stream receive window is %llu bytes, local stream max data is %llu bytes and the last received offset is %llu; reassq dequeue offset %llu, available %llu, buffered %llu, first buffered offset %lld, dequeue scheduled %d"
+ "%{public}s %{public}s [%{public}s-%{public}s] [S%llu] stream send state: snd_state=%u offset=%llu remote_max_stream=%llu sendq_len=%llu blocked=%d snd_hiwat=%llu queued_frames=%u lowest_queued_offset=%lld"
+ "%{public}s %{public}s [%{public}s-%{public}s] dropped %u queued STREAM frames"
+ "%{public}s %{public}s [%{public}s-%{public}s] failed to process %{public}s frame in packet %llu; dropping the rest of an acknowledged packet"
+ "%{public}s %{public}s [S%llu] stream send state: snd_state=%u offset=%llu remote_max_stream=%llu sendq_len=%llu blocked=%d snd_hiwat=%llu queued_frames=%u lowest_queued_offset=%lld"
+ "%{public}s deferring DATAGRAM flow: real transport parameters not yet available"
+ "%{public}s dropping stream data [%llu, %llu) (%llu bytes): frame no longer valid"
+ "%{public}s early data verdict pending, holding application data in the packet builder"
+ "%{public}s outbound data is pending, but in 0-RTT phase, sending anyway"
+ "count"
+ "quic_conn_reset_streams_after_early_data_rejection"
+ "quic_packet_builder_get_pending_stream_frame_count"
+ "quic_packet_builder_remove_stream_frames"
- "%{public}s %{public}s [%{public}s-%{public}s] [S%llu] received STREAM_DATA_BLOCKED (max=%llu), app read %llu bytes and has yet to read %llu bytes, stream receive window is %llu bytes, local stream max data is %llu bytes and the last received offset is %llu"
- "%{public}s %{public}s [%{public}s-%{public}s] [S%llu] stream send state: snd_state=%u offset=%llu remote_max_stream=%llu sendq_len=%llu blocked=%d snd_hiwat=%llu"
- "%{public}s %{public}s [S%llu] stream send state: snd_state=%u offset=%llu remote_max_stream=%llu sendq_len=%llu blocked=%d snd_hiwat=%llu"
```
