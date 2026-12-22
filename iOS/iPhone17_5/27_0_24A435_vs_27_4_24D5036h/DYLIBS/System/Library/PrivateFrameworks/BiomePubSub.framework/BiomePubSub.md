## BiomePubSub

> `/System/Library/PrivateFrameworks/BiomePubSub.framework/BiomePubSub`

```diff

-250.0.0.3.0
-  __TEXT.__text: 0x405ec
-  __TEXT.__objc_methlist: 0x588c
+259.7.0.1.0
+  __TEXT.__text: 0x4060c
+  __TEXT.__objc_methlist: 0x5894
   __TEXT.__const: 0x1000
   __TEXT.__cstring: 0x116f
   __TEXT.__oslogstring: 0x6ec

   __TEXT.__swift5_assocty: 0x4b0
   __TEXT.__swift5_proto: 0xc8
   __TEXT.__swift5_protos: 0x8
-  __TEXT.__unwind_info: 0x1320
+  __TEXT.__unwind_info: 0x1318
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0

   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0xc0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x16c8
+  __DATA_CONST.__objc_selrefs: 0x16d0
   __DATA_CONST.__objc_protorefs: 0x50
   __DATA_CONST.__objc_superrefs: 0x318
   __DATA_CONST.__got: 0x3f8

   __AUTH_CONST.__objc_const: 0x14a90
   __AUTH_CONST.__objc_intobj: 0xa8
   __AUTH_CONST.__auth_got: 0x590
-  __AUTH.__objc_data: 0x1270
-  __AUTH.__data: 0x580
+  __AUTH.__data: 0x578
   __DATA.__objc_ivar: 0x738
   __DATA.__data: 0x1220
   __DATA.__bss: 0x1690
-  __DATA_DIRTY.__objc_data: 0x1040
+  __DATA_DIRTY.__objc_data: 0x22b0
   __DATA_DIRTY.__data: 0x310
-  __DATA_DIRTY.__bss: 0x2b4
+  __DATA_DIRTY.__bss: 0x2b8
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/Foundation.framework/Foundation
   - /System/Library/PrivateFrameworks/BiomeFoundation.framework/BiomeFoundation

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 02DA8A17-A9D3-3B22-9156-DCA052202B78
-  Functions: 2348
-  Symbols:   4519
+  UUID: 3A6D7E8B-77B6-38B7-AD0C-24065A67ED31
+  Functions: 2349
+  Symbols:   4520
   CStrings:  218
 
Symbols:
+ -[BMBookmarkablePublisher validateBookmarkValue:]
+ -[BPSBuffer validateBookmarkValue:]
+ -[BPSCollect validateBookmarkValue:]
+ -[BPSFlatMap validateBookmarkValue:]
+ -[BPSMerge validateBookmarkValue:]
+ -[BPSMergeMany validateBookmarkValue:]
+ -[BPSMulticast validateBookmarkValue:]
+ -[BPSOrderedMerge validateBookmarkValue:]
+ -[BPSPassThroughSubject validateBookmarkValue:]
+ -[BPSSequence validateBookmarkValue:]
+ -[BPSWindower validateBookmarkValue:]
+ _os_unfair_recursive_lock_lock
- -[BPSBuffer validateBookmark:]
- -[BPSCollect validateBookmark:]
- -[BPSFlatMap validateBookmark:]
- -[BPSMerge validateBookmark:]
- -[BPSMergeMany validateBookmark:]
- -[BPSMulticast validateBookmark:]
- -[BPSOrderedMerge validateBookmark:]
- -[BPSPassThroughSubject validateBookmark:]
- -[BPSSequence validateBookmark:]
- -[BPSWindower validateBookmark:]
- _os_unfair_recursive_lock_lock_with_options
Functions:
~ -[BPSSink completeWithError:] : 584 -> 580
~ -[BPSSink requestNextEvents] : 268 -> 264
~ -[BPSDrivableSink requestNextEvents] : 304 -> 300
~ -[BPSDrivableSink completeWithError:] : 336 -> 332
~ -[BPSSink subscribeTo:] : 344 -> 340
~ -[BPSDrivableSink subscribeTo:] : 344 -> 340
~ -[BMBookmarkablePublisher validateBookmark:] : 8 -> 196
- -[BPSOrderedMerge validateBookmark:]
~ -[BPSSink cancel] : 312 -> 308
~ -[_BPSMerged applyDownstreamWhileLocked:apply:] : 244 -> 240
~ -[_BPSAbstractOrderedMerge _completeWhileLockedWithCompletion:] : 288 -> 284
~ -[_BPSAbstractOrderedMerge receiveCompletion:atIndex:] : 596 -> 592
~ -[_BPSAbstractOrderedMerge flushBufferAndRequestMoreWhileLocked] : 668 -> 664
+ -[BPSOrderedMerge validateBookmarkValue:]
~ -[_BPSFlatMapOuter receiveCompletion:] : 820 -> 812
~ -[_BPSFlatMapOuter requestDemand:] : 1516 -> 1504
~ -[_BPSFlatMapOuter receiveInnerInput:index:] : 528 -> 520
~ -[_BPSFlatMapOuter receiveInnerCompletion:index:] : 1036 -> 1028
+ -[BMBookmarkablePublisher validateBookmarkValue:]
~ -[_BPSAbstractCombineLatest receiveInput:atIndex:] : 716 -> 712
~ -[_BPSAbstractCombineLatest receiveCompletion:atIndex:] : 1008 -> 1000
~ -[BPSSink _cancel] : 108 -> 104
~ -[BPSDrivableSink cancel] : 312 -> 308
~ -[BPSDrivableSink _cancel] : 108 -> 104
~ -[_BPSAbstractZip receiveSubscription:index:] : 668 -> 664
~ -[_BPSAbstractZip receiveInput:index:] : 1328 -> 1324
~ -[_BPSAbstractZip lockSendCompletion:index:] : 472 -> 468
~ -[_BPSInnerConduit offerInput:] : 272 -> 268
~ -[BPSPassThroughSubject startWithSubscriber:] : 96 -> 92
~ -[BPSPassThroughSubject nextEvent] : 192 -> 188
~ -[BPSPassThroughSubject reset] : 128 -> 124
~ -[BPSPassThroughSubject bookmark] : 104 -> 100
~ -[BPSPassThroughSubject applyBookmark:] : 104 -> 100
~ -[BPSPassThroughSubject sendCompletion] : 116 -> 112
~ -[BPSPassThroughSubject sendEvent:] : 144 -> 140
~ -[_BPSAbstractCorrelateOrderedMerge _completeWhileLockedWithCompletion:] : 288 -> 284
~ -[_BPSAbstractCorrelateOrderedMerge receiveCompletion:atIndex:] : 596 -> 592
~ -[_BPSAbstractCorrelateOrderedMerge flushBufferAndRequestMoreWhileLocked] : 812 -> 808
~ ___38-[BPSFuture initWithAttemptToFulfill:]_block_invoke : 468 -> 464
~ -[BPSFuture startWithSubscriber:] : 96 -> 92
~ -[BPSFuture nextEvent] : 176 -> 172
~ -[BPSFuture completed] : 84 -> 80
~ -[BPSFuture reset] : 96 -> 92
~ -[_BPSInnerFutureConduit requestDemand:] : 464 -> 460
~ -[_BPSInnerFutureConduit fulfill:] : 356 -> 352
~ _$ss22_ContiguousArrayBufferV20_consumeAndCreateNew14bufferIsUnique15minimumCapacity13growForAppendAByxGSb_SiSbtFyp_Tg5 : 268 -> 292
```
