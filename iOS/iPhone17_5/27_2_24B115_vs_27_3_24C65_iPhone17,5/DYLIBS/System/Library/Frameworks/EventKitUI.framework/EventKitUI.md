## EventKitUI

> `/System/Library/Frameworks/EventKitUI.framework/EventKitUI`

```diff

-1573.2.2.0.0
-  __TEXT.__text: 0x1fbbc8
+1573.3.3.0.0
+  __TEXT.__text: 0x1fbf08
   __TEXT.__objc_methlist: 0x204bc
   __TEXT.__const: 0x2e94
   __TEXT.__cstring: 0xce64

   __TEXT.__swift_as_entry: 0x48
   __TEXT.__swift_as_ret: 0x3c
   __TEXT.__swift_as_cont: 0xac
-  __TEXT.__unwind_info: 0x7e80
+  __TEXT.__unwind_info: 0x7e78
   __TEXT.__eh_frame: 0xbec
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0

   __DATA_CONST.__objc_catlist: 0x80
   __DATA_CONST.__objc_protolist: 0x660
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0xfcc8
+  __DATA_CONST.__objc_selrefs: 0xfcf0
   __DATA_CONST.__objc_protorefs: 0xe0
   __DATA_CONST.__objc_superrefs: 0x8c8
   __DATA_CONST.__objc_arraydata: 0x1c0

   __AUTH_CONST.__objc_doubleobj: 0x70
   __AUTH_CONST.__objc_dictobj: 0xc8
   __AUTH_CONST.__objc_floatobj: 0x10
-  __AUTH_CONST.__auth_got: 0x17b0
+  __AUTH_CONST.__auth_got: 0x17b8
   __AUTH.__objc_data: 0x7da0
   __AUTH.__data: 0x1070
   __DATA.__objc_ivar: 0x25c0

   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
   Functions: 12434
-  Symbols:   18612
+  Symbols:   18613
   CStrings:  2325
 
Symbols:
+ +[EKUIAvailabilityParticipantList listWidthForCompact:aspectRatioType:safeAreaInsets:]
+ _CalCompositeViewsEnabled
+ _OBJC_IVAR_$_EKSubscribedCalendarDescriptionHeader._lastLabelWidth
- +[EKUIAvailabilityParticipantList listWidthForCompact:orientation:]
- _OBJC_IVAR_$_EKSubscribedCalendarDescriptionHeader._lastParentWidth
Functions:
~ -[EKEventProposeNewTimeViewController viewAvailabilityTapped] : 292 -> 328
~ -[EKUIEventInviteesViewController availabilityTapped] : 304 -> 332
~ -[EKSubscribedCalendarDescriptionHeader updateLayoutForWidth:] : 240 -> 308
~ -[EKEventEditViewControllerModernImpl requestInviteeAvailabilityPresentationWithEvent:] : 292 -> 320
~ +[EKUIAvailabilityParticipantList listWidthForCompact:orientation:] -> +[EKUIAvailabilityParticipantList listWidthForCompact:aspectRatioType:safeAreaInsets:] : 48 -> 108
~ +[EKUIAvailabilityViewController presentAvailabilityViewControllerForEvent:fromViewController:] : 188 -> 216
~ -[EKUIAvailabilityViewController sizeWillBeCompact:] : 264 -> 296
~ -[EKUIAvailabilityViewController loadView] : 5252 -> 5276
~ -[EKUIAvailabilityViewController layout] : 1316 -> 1424
~ -[EKUIAvailabilityViewController viewPinched:] : 604 -> 640
~ -[UITraitCollection(EventKitUI) ekui_hasLeadingOrTrailingVerticalBar] : 8 -> 36
~ -[EKEventViewControllerDefaultImpl _updateNavBarAnimated:] : 564 -> 652
~ -[EKCalendarSubscriptionDetailsViewController viewWillLayoutSubviews] : 100 -> 172
~ -[EKEventDetailLocationDisambiguationContentViewController viewDidLoad] : 1372 -> 1416
~ -[EKDayViewWithGutters initWithFrame:dayView:sizeClass:showWeekDayLabel:showWeekNumberLabel:] : 1696 -> 1712
~ sub_1dd0d3528 -> sub_1deafd7e0 : 116 -> 128
~ sub_1dd0e9458 -> sub_1deb1371c : 108 -> 96
~ sub_1dd0e9e84 -> sub_1deb1413c : 480 -> 508
~ sub_1dd119ad4 -> sub_1deb43da8 : 308 -> 332
~ sub_1dd11a994 -> sub_1deb44c80 : 4760 -> 4844
```
