## DriverKit

> `/System/Library/Frameworks/DriverKit.framework/DriverKit`

```diff

 509.40.11.0.0
-  __TEXT.__text: 0x38d1c
+  __TEXT.__text: 0x38ed8
   __TEXT.__init_offsets: 0x8
   __TEXT.__const: 0x5f7c
   __TEXT.__cstring: 0x2f92
Symbols:
+ _os_unfair_recursive_lock_lock
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ _IORecursiveLockLock : 8 -> 4
~ __ZN25IODataQueueDispatchSource4initEv : 172 -> 196
~ __ZThn24_N25IODataQueueDispatchSource4initEv : 32 -> 8
~ __ZN25IODataQueueDispatchSource17SendDataAvailableEv : 120 -> 324
~ __ZN25IODataQueueDispatchSource16SendDataServicedEv : 136 -> 348
~ __ZN25IODataQueueDispatchSource4freeEv : 228 -> 268
~ ____ZL8LockTesti_block_invoke.230 : 152 -> 144
```
