## ShareSheet

> `/System/Library/PrivateFrameworks/ShareSheet.framework/ShareSheet`

```diff

-2131.10.1.2.11
-  __TEXT.__text: 0xc7c84
-  __TEXT.__objc_methlist: 0x11344
-  __TEXT.__const: 0x620
-  __TEXT.__gcc_except_tab: 0x207c
-  __TEXT.__oslogstring: 0x7217
-  __TEXT.__cstring: 0x720c
-  __TEXT.__dlopen_cstrs: 0xb4f
-  __TEXT.__ustring: 0x1f4
-  __TEXT.__unwind_info: 0x3570
+2131.40.1.0.0
+  __TEXT.__text: 0xca668
+  __TEXT.__objc_methlist: 0x115bc
+  __TEXT.__const: 0x630
+  __TEXT.__gcc_except_tab: 0x2158
+  __TEXT.__oslogstring: 0x74ae
+  __TEXT.__cstring: 0x73e1
+  __TEXT.__dlopen_cstrs: 0xb96
+  __TEXT.__ustring: 0x1e4
+  __TEXT.__unwind_info: 0x3620
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x28d8
+  __DATA_CONST.__const: 0x2988
   __DATA_CONST.__objc_classlist: 0x638
   __DATA_CONST.__objc_catlist: 0x18
   __DATA_CONST.__objc_protolist: 0x3a8
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x8c48
+  __DATA_CONST.__objc_selrefs: 0x8de0
   __DATA_CONST.__objc_protorefs: 0x58
   __DATA_CONST.__objc_superrefs: 0x400
   __DATA_CONST.__objc_arraydata: 0x678
-  __DATA_CONST.__got: 0xfd0
+  __DATA_CONST.__got: 0xfe8
   __AUTH_CONST.__const: 0x1120
-  __AUTH_CONST.__cfstring: 0x5a20
-  __AUTH_CONST.__objc_const: 0x2a388
+  __AUTH_CONST.__cfstring: 0x5aa0
+  __AUTH_CONST.__objc_const: 0x2a688
   __AUTH_CONST.__objc_arrayobj: 0x510
   __AUTH_CONST.__objc_dictobj: 0x730
   __AUTH_CONST.__objc_intobj: 0x78
   __AUTH_CONST.__auth_got: 0x0
-  __AUTH.__objc_data: 0x32f0
-  __AUTH.__data: 0x198
-  __DATA.__objc_ivar: 0x14a4
-  __DATA.__data: 0x2bf0
-  __DATA.__bss: 0xad8
-  __DATA_DIRTY.__objc_data: 0xb40
+  __AUTH.__objc_data: 0x2dc8
+  __AUTH.__data: 0x1a0
+  __DATA.__objc_ivar: 0x14c4
+  __DATA.__data: 0x2be9
+  __DATA.__bss: 0xae0
+  __DATA_DIRTY.__objc_data: 0x1068
+  __DATA_DIRTY.__bss: 0x10
   - /System/Library/Frameworks/CoreFoundation.framework/CoreFoundation
   - /System/Library/Frameworks/CoreGraphics.framework/CoreGraphics
   - /System/Library/Frameworks/CoreImage.framework/CoreImage

   - /System/Library/PrivateFrameworks/UIKitCore.framework/UIKitCore
   - /usr/lib/libSystem.B.dylib
   - /usr/lib/libobjc.A.dylib
-  UUID: B4181201-C143-3E86-85F8-13A197104437
-  Functions: 5906
-  Symbols:   10264
-  CStrings:  1618
+  UUID: BDDB4904-ACC8-39EC-B76D-5CEB02585BC6
+  Functions: 5973
+  Symbols:   10348
+  CStrings:  1636
 
Symbols:
+ -[ObjectManipulationViewController preferredVerticalBarBehavior]
+ -[SFShareSheetSlotManager performShortcutActivityInHostWithBundleID:singleUseToken:sourceAppIsManaged:]
+ -[SHSheetContentLayoutProvider _createHorizontalLayoutSectionWithContext:iconWidth:sectionHeight:scrollable:labelHeightCalculationBlock:]
+ -[SHSheetContentLayoutSpec canAccommodateTopActionsRowForContentWidth:]
+ -[SHSheetInteractor collaborationOptionsDidChangeForSession:]
+ -[SHSheetInteractor showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:requiresScreeningDisclosure:completionHandler:]
+ -[SHSheetPresenter _presentCollaborationOptionsForCollaborationItem:share:]
+ -[SHSheetPresenter _serviceActivityUUIDForActivity:]
+ -[SHSheetPresenter _stopPulsingActivity:]
+ -[SHSheetPresenter interactor:showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:requiresScreeningDisclosure:completionHandler:]
+ -[SHSheetRemoteSceneViewController startPulsingActivityWithUUID:localizedTitle:]
+ -[SHSheetRemoteSceneViewController stopPulsingActivityWithUUID:]
+ -[SHSheetRouter _cancelOptionsViewController]
+ -[SHSheetRouter _closeOptionsViewController]
+ -[SHSheetRouter _commitOptionsViewController]
+ -[SHSheetRouter _installCommitButtonsOnOptionsViewController:]
+ -[SHSheetRouter _optionsDoneButtonWithAction:]
+ -[SHSheetRouter optionsViewControllerCommitHandler]
+ -[SHSheetRouter presentOptionsViewController:commitHandler:dismissalHandler:]
+ -[SHSheetRouter setOptionsViewControllerCommitHandler:]
+ -[SHSheetSceneViewController startPulsingActivityWithUUID:localizedTitle:]
+ -[SHSheetSceneViewController stopPulsingActivityWithUUID:]
+ -[SHSheetServiceManager performShortcutActivityInHostWithBundleID:singleUseToken:sourceAppIsManaged:]
+ -[SHSheetSession isPublicCollaborationForActivities]
+ -[SHSheetSession setIsPublicCollaborationForActivities:]
+ -[UIActivityContentViewController _canShowTopActionsRow]
+ -[UIActivityContentViewController _itemIdentifierForActivityUUID:]
+ -[UIActivityContentViewController _pulsingPeopleIdentifierForTileIdentifier:activityType:]
+ -[UIActivityContentViewController _startPulsingItemWithIdentifier:activityUUID:localizedTitle:]
+ -[UIActivityContentViewController _startPulsingPeopleCell:node:localizedTitle:]
+ -[UIActivityContentViewController _topActionsMaximumCountFromCurrentWidth]
+ -[UIActivityContentViewController _updateAutoExpansionInteractionIfNeeded]
+ -[UIActivityContentViewController _updateTopActionsMaximumCountIfNeeded]
+ -[UIActivityContentViewController autoExpansionInteraction]
+ -[UIActivityContentViewController handleShouldAutoExpand:]
+ -[UIActivityContentViewController preferredVerticalBarBehavior]
+ -[UIActivityContentViewController pulsingActivityUUID]
+ -[UIActivityContentViewController pulsingPeopleIdentifier]
+ -[UIActivityContentViewController setAutoExpansionInteraction:]
+ -[UIActivityContentViewController setPulsingActivityUUID:]
+ -[UIActivityContentViewController setPulsingPeopleIdentifier:]
+ -[UIActivityContentViewController setShouldAutoExpand:]
+ -[UIActivityContentViewController shouldAutoExpand]
+ -[UIActivityContentViewController startPulsingActivityWithUUID:localizedTitle:]
+ -[UIActivityContentViewController stopPulsingActivityWithUUID:]
+ -[UIActivityViewController _preferredContentSizeForModalPresentationStyle:]
+ -[UIActivityViewController horizontalTraitChangeRegistration]
+ -[UIActivityViewController preferredVerticalBarBehavior]
+ -[UIActivityViewController setHorizontalTraitChangeRegistration:]
+ -[UICopyToPasteboardActivity .cxx_destruct]
+ -[UICopyToPasteboardActivity _copyDataOwner]
+ -[UICopyToPasteboardActivity isContentManaged]
+ -[UICopyToPasteboardActivity setIsContentManaged:]
+ -[UICopyToPasteboardActivity setSourceApplicationBundleID:]
+ -[UICopyToPasteboardActivity sourceApplicationBundleID]
+ -[_UIActivityUserDefaultsViewController preferredVerticalBarBehavior]
+ GCC_except_table111
+ GCC_except_table136
+ GCC_except_table139
+ GCC_except_table144
+ GCC_except_table77
+ GCC_except_table86
+ _CloudKitLibraryCore.frameworkLibrary
+ _OBJC_CLASS_$_UITraitHorizontalSizeClass
+ _OBJC_CLASS_$_UTType
+ _OBJC_IVAR_$_SHSheetRouter._optionsViewControllerCommitHandler
+ _OBJC_IVAR_$_SHSheetSession._isPublicCollaborationForActivities
+ _OBJC_IVAR_$_UIActivityContentViewController._autoExpansionInteraction
+ _OBJC_IVAR_$_UIActivityContentViewController._pulsingActivityUUID
+ _OBJC_IVAR_$_UIActivityContentViewController._pulsingPeopleIdentifier
+ _OBJC_IVAR_$_UIActivityContentViewController._shouldAutoExpand
+ _OBJC_IVAR_$_UIActivityViewController._horizontalTraitChangeRegistration
+ _OBJC_IVAR_$_UICopyToPasteboardActivity._isContentManaged
+ _OBJC_IVAR_$_UICopyToPasteboardActivity._sourceApplicationBundleID
+ _SFDeviceIsIPhoneDuoDevice
+ _SFUIActivityViewControllerConfiguratorFunction
+ _UIFontWeightMedium
+ __OBJC_$_INSTANCE_VARIABLES_UICopyToPasteboardActivity
+ __OBJC_$_PROP_LIST_UICopyToPasteboardActivity
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_SHSheetContentView
+ __OBJC_CLASS_PROTOCOLS_$_UICopyToPasteboardActivity
+ ___101-[SHSheetServiceManager performShortcutActivityInHostWithBundleID:singleUseToken:sourceAppIsManaged:]_block_invoke
+ ___177-[SHSheetPresenter interactor:showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:requiresScreeningDisclosure:completionHandler:]_block_invoke
+ ___177-[SHSheetPresenter interactor:showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:requiresScreeningDisclosure:completionHandler:]_block_invoke_2
+ ___177-[SHSheetPresenter interactor:showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:requiresScreeningDisclosure:completionHandler:]_block_invoke_3
+ ___177-[SHSheetPresenter interactor:showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:requiresScreeningDisclosure:completionHandler:]_block_invoke_4
+ ___177-[SHSheetPresenter interactor:showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:requiresScreeningDisclosure:completionHandler:]_block_invoke_5
+ ___44-[UIActivityViewController viewIsAppearing:]_block_invoke
+ ___55-[UICopyToPasteboardActivity prepareWithActivityItems:]_block_invoke_2
+ ___74-[UIActivityContentViewController _updateAutoExpansionInteractionIfNeeded]_block_invoke
+ ___75-[SHSheetPresenter _presentCollaborationOptionsForCollaborationItem:share:]_block_invoke
+ ___75-[SHSheetPresenter _presentCollaborationOptionsForCollaborationItem:share:]_block_invoke_2
+ ___CloudKitLibraryCore_block_invoke
+ ___block_descriptor_34_e54_"NSString"32?0"NSString"8"NSString"16"NSString"24l
+ ___block_descriptor_40_e8_32w_e52_v24?0"<UITraitEnvironment>"8"UITraitCollection"16lw32l8
+ ___block_descriptor_48_e8_32r40w_e38_v16?0"_SWCollaborationShareOptions"8lr32l8w40l8
+ ___block_descriptor_48_e8_32s40r_e5_v8?0ls32l8r40l8
+ ___block_descriptor_57_e8_32s40s48s_e5_v8?0ls32l8s40l8s48l8
+ ___getCKAllowedSharingOptionsClass_block_invoke
+ _audit_stringCloudKit
+ _classSFUIActivityViewControllerConfigurator
+ _getCKAllowedSharingOptionsClass.softClass
+ _getSFUIActivityViewControllerConfiguratorClass
+ _initSFUIActivityViewControllerConfigurator
- -[SFShareSheetSlotManager performShortcutActivityInHostWithBundleID:singleUseToken:]
- -[SHSheetContentLayoutProvider _createHorizontalLayoutSectionWithContext:iconWidth:sectionHeight:labelHeightCalculationBlock:]
- -[SHSheetInteractor showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:completionHandler:]
- -[SHSheetPresenter interactor:showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:completionHandler:]
- -[SHSheetServiceManager performShortcutActivityInHostWithBundleID:singleUseToken:]
- -[UIActivityContentViewController pulsingActivity]
- -[UIActivityContentViewController setPulsingActivity:]
- GCC_except_table113
- GCC_except_table123
- GCC_except_table138
- GCC_except_table75
- _OBJC_IVAR_$_UIActivityContentViewController._pulsingActivity
- ___149-[SHSheetPresenter interactor:showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:completionHandler:]_block_invoke
- ___149-[SHSheetPresenter interactor:showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:completionHandler:]_block_invoke_2
- ___149-[SHSheetPresenter interactor:showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:completionHandler:]_block_invoke_3
- ___149-[SHSheetPresenter interactor:showRequestAccessAlertForActivityType:shareSupportsRequestAccess:optionsIncludeAccessRequestsOption:completionHandler:]_block_invoke_4
- ___46-[SHSheetPresenter handleCollaborationOptions]_block_invoke_3
- ___46-[SHSheetPresenter handleCollaborationOptions]_block_invoke_4
- ___82-[SHSheetServiceManager performShortcutActivityInHostWithBundleID:singleUseToken:]_block_invoke
- ___block_descriptor_40_e8_32s_e38_v16?0"_SWCollaborationShareOptions"8ls32l8
CStrings:
+ "%@: no eligible file URL in resolved items, cannot show sharing UI"
+ "@\"NSString\"32@?0@\"NSString\"8@\"NSString\"16@\"NSString\"24"
+ "CKAllowedSharingOptions"
+ "Ignoring AirDrop while performing activity:%@"
+ "Ignoring activity:%@ while creating collaboration for activity:%@"
+ "Item at index %{public}d has a copy representation; loading original URL inline"
+ "No item to pulse for activity UUID:%@"
+ "No item to pulse for activity:%@"
+ "Not pulsing slotted person item:%@"
+ "Not re-filtering activities for collaboration options change, session hasn't started."
+ "PREPARING_TEXT"
+ "Preparing…"
+ "Pulsing extension activity:%@ by service UUID:%@"
+ "Pulsing tapped person item:%@ instead of activity tile:%@"
+ "SHARE_LINK_ACCESS_REQUESTS_ALREADY_ON_MESSAGE_NO_PUBLIC_SHARING"
+ "SHARE_LINK_ACCESS_REQUESTS_ALREADY_ON_MESSAGE_SCREENING_DISCLOSURE"
+ "SHARE_LINK_ACCESS_REQUESTS_OFF_MESSAGE_NO_PUBLIC_SHARING"
+ "SHARE_LINK_ACCESS_REQUESTS_OFF_MESSAGE_SCREENING_DISCLOSURE"
+ "SHARE_LINK_ACCESS_REQUESTS_UNSUPPORTED_MESSAGE_NO_PUBLIC_SHARING"
+ "SHARE_LINK_ACCESS_REQUESTS_UNSUPPORTED_MESSAGE_SCREENING_DISCLOSURE"
+ "refusing to decode disallowed activity class name:%{public}@"
+ "softlink:r:path:/System/Library/Frameworks/CloudKit.framework/CloudKit"
+ "start pulsing activity UUID:%@ item:%@"
+ "stop pulsing activity UUID:%@"
+ "v24@?0@\"<UITraitEnvironment>\"8@\"UITraitCollection\"16"
+ "\xf0\xf0cA"
- "CREATING_TEXT"
- "Creating…"
- "TelephonyUtilities"
- "WAITING_TEXT"
- "Waiting…"
- "mochiEnabled"
- "stop pulsing activity:%@"
- "\xf0\xf0SA"
```
