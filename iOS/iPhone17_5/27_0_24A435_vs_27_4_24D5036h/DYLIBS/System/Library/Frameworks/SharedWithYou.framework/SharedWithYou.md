## SharedWithYou

> `/System/Library/Frameworks/SharedWithYou.framework/SharedWithYou`

### Sections with Same Size but Changed Content

- `__TEXT.__cstring`

```diff

-217.100.1.0.0
-  __TEXT.__text: 0x3e874
-  __TEXT.__objc_methlist: 0x2024
-  __TEXT.__const: 0x20c6
+217.300.31.0.0
+  __TEXT.__text: 0x42f54
+  __TEXT.__objc_methlist: 0x22fc
+  __TEXT.__const: 0x2166
   __TEXT.__cstring: 0x1708
-  __TEXT.__oslogstring: 0x22fc
-  __TEXT.__gcc_except_tab: 0x440
+  __TEXT.__oslogstring: 0x233c
+  __TEXT.__gcc_except_tab: 0x4a8
   __TEXT.__dlopen_cstrs: 0x54
-  __TEXT.__constg_swiftt: 0x570
-  __TEXT.__swift5_typeref: 0x1525
+  __TEXT.__constg_swiftt: 0x5a4
+  __TEXT.__swift5_typeref: 0x1729
   __TEXT.__swift5_builtin: 0x64
-  __TEXT.__swift5_reflstr: 0x86d
-  __TEXT.__swift5_fieldmd: 0x61c
+  __TEXT.__swift5_reflstr: 0x95d
+  __TEXT.__swift5_fieldmd: 0x674
   __TEXT.__swift5_assocty: 0x238
   __TEXT.__swift5_proto: 0xa0
-  __TEXT.__swift5_types: 0x5c
-  __TEXT.__swift5_capture: 0x34c
+  __TEXT.__swift5_types: 0x60
+  __TEXT.__swift5_capture: 0x4f0
   __TEXT.__swift_as_entry: 0xc
   __TEXT.__swift_as_ret: 0xc
   __TEXT.__swift_as_cont: 0x14
   __TEXT.__swift5_mpenum: 0x24
-  __TEXT.__unwind_info: 0xf58
+  __TEXT.__unwind_info: 0x1128
   __TEXT.__eh_frame: 0x318
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x828
-  __DATA_CONST.__objc_classlist: 0x120
+  __DATA_CONST.__const: 0x8b8
+  __DATA_CONST.__objc_classlist: 0x130
   __DATA_CONST.__objc_nlclslist: 0x8
   __DATA_CONST.__objc_catlist: 0x10
   __DATA_CONST.__objc_protolist: 0x118
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x1550
+  __DATA_CONST.__objc_selrefs: 0x15b0
   __DATA_CONST.__objc_protorefs: 0x60
-  __DATA_CONST.__objc_superrefs: 0xc8
-  __DATA_CONST.__got: 0x730
-  __AUTH_CONST.__const: 0x13a8
+  __DATA_CONST.__objc_superrefs: 0xd0
+  __DATA_CONST.__got: 0x748
+  __AUTH_CONST.__const: 0x19a0
   __AUTH_CONST.__cfstring: 0x660
-  __AUTH_CONST.__objc_const: 0x3d20
+  __AUTH_CONST.__objc_const: 0x40e8
   __AUTH_CONST.__objc_intobj: 0x78
   __AUTH_CONST.__auth_got: 0xd88
-  __AUTH.__objc_data: 0xb88
-  __AUTH.__data: 0x2a8
-  __DATA.__objc_ivar: 0x158
-  __DATA.__data: 0x1410
+  __AUTH.__objc_data: 0xca0
+  __AUTH.__data: 0x2d0
+  __DATA.__objc_ivar: 0x15c
+  __DATA.__data: 0x14d8
   __DATA.__bss: 0x1660
   __DATA.__common: 0x58
-  __DATA_DIRTY.__objc_data: 0x388
-  __DATA_DIRTY.__data: 0x58
+  __DATA_DIRTY.__objc_data: 0x390
+  __DATA_DIRTY.__data: 0x50
   __DATA_DIRTY.__bss: 0x28
   - /System/Library/Frameworks/CloudKit.framework/CloudKit
   - /System/Library/Frameworks/Combine.framework/Combine

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 8EDF0AB7-AD64-30A3-84FB-3823CB852732
-  Functions: 1594
-  Symbols:   1760
-  CStrings:  273
+  UUID: B3F2EF26-A08E-3E63-9EDA-97A07AAB3C93
+  Functions: 1821
+  Symbols:   1839
+  CStrings:  274
 
Symbols:
+ -[SWCollaborationBarButtonItem .cxx_destruct]
+ -[SWCollaborationBarButtonItem activeParticipantCount]
+ -[SWCollaborationBarButtonItem adaptivePresentationStyleForPresentationController:traitCollection:]
+ -[SWCollaborationBarButtonItem cloudSharingControllerDelegate]
+ -[SWCollaborationBarButtonItem collaborationButtonView]
+ -[SWCollaborationBarButtonItem detailViewListContent]
+ -[SWCollaborationBarButtonItem dismissPopoverAnimated:completion:]
+ -[SWCollaborationBarButtonItem initWithCoder:]
+ -[SWCollaborationBarButtonItem initWithCollaborationButtonView:]
+ -[SWCollaborationBarButtonItem initWithItemProvider:]
+ -[SWCollaborationBarButtonItem manageButtonTitle]
+ -[SWCollaborationBarButtonItem pendingAccessRequestsCount]
+ -[SWCollaborationBarButtonItem setActiveParticipantCount:]
+ -[SWCollaborationBarButtonItem setCloudSharingControllerDelegate:]
+ -[SWCollaborationBarButtonItem setCollaborationButtonView:]
+ -[SWCollaborationBarButtonItem setDetailViewListContent:]
+ -[SWCollaborationBarButtonItem setManageButtonTitle:]
+ -[SWCollaborationBarButtonItem setPendingAccessRequestsCount:]
+ -[SWCollaborationBarButtonItem setShowManageButton:]
+ -[SWCollaborationBarButtonItem setShowsParticipantCount:]
+ -[SWCollaborationBarButtonItem showManageButton]
+ -[SWCollaborationBarButtonItem showsParticipantCount]
+ -[SWCollaborationView cloudSharingControllerDidDismiss]
+ -[SWCollaborationView setCloudSharingControllerDidDismiss:]
+ -[SWCollaborationView setShowsParticipantCount:]
+ -[SWCollaborationView setWillPresentCloudSharingController:]
+ -[SWCollaborationView showsParticipantCount]
+ -[SWCollaborationView willPresentCloudSharingController]
+ -[_SWCollaborationBarButtonItem cloudSharingControllerDidDismiss]
+ -[_SWCollaborationBarButtonItem setCloudSharingControllerDidDismiss:]
+ -[_SWCollaborationBarButtonItem setShowsParticipantCount:]
+ -[_SWCollaborationBarButtonItem setWillPresentCloudSharingController:]
+ -[_SWCollaborationBarButtonItem showsParticipantCount]
+ -[_SWCollaborationBarButtonItem willPresentCloudSharingController]
+ -[_SWCollaborationDetailViewController cloudSharingControllerDidDismiss]
+ -[_SWCollaborationDetailViewController manageButtonTitle]
+ -[_SWCollaborationDetailViewController setCloudSharingControllerDidDismiss:]
+ -[_SWCollaborationDetailViewController setTypeErasedListContentView:]
+ -[_SWCollaborationDetailViewController setWillPresentCloudSharingController:]
+ -[_SWCollaborationDetailViewController showManageButton]
+ -[_SWCollaborationDetailViewController typeErasedListContentView]
+ -[_SWCollaborationDetailViewController willPresentCloudSharingController]
+ GCC_except_table18
+ GCC_except_table19
+ GCC_except_table8
+ GCC_except_table9
+ _OBJC_CLASS_$_SWCollaborationBarButtonItem
+ _OBJC_IVAR_$_SWCollaborationBarButtonItem._collaborationButtonView
+ _OBJC_IVAR_$__SWCollaborationDetailViewController._typeErasedListContentView
+ _OBJC_METACLASS_$_SWCollaborationBarButtonItem
+ _OBJC_METACLASS_$_UICloudSharingController
+ _OBJC_METACLASS_$__TtC13SharedWithYouP33_FA22590444F3288839F2B7AF5C310F6041_SWDismissObservingCloudSharingController
+ __DATA__TtC13SharedWithYouP33_FA22590444F3288839F2B7AF5C310F6041_SWDismissObservingCloudSharingController
+ __INSTANCE_METHODS__TtC13SharedWithYouP33_FA22590444F3288839F2B7AF5C310F6041_SWDismissObservingCloudSharingController
+ __IVARS__TtC13SharedWithYouP33_FA22590444F3288839F2B7AF5C310F6041_SWDismissObservingCloudSharingController
+ __METACLASS_DATA__TtC13SharedWithYouP33_FA22590444F3288839F2B7AF5C310F6041_SWDismissObservingCloudSharingController
+ __OBJC_$_INSTANCE_METHODS_SWCollaborationBarButtonItem
+ __OBJC_$_INSTANCE_VARIABLES_SWCollaborationBarButtonItem
+ __OBJC_$_PROP_LIST_SWCollaborationBarButtonItem
+ __OBJC_CLASS_PROTOCOLS_$_SWCollaborationBarButtonItem
+ __OBJC_CLASS_RO_$_SWCollaborationBarButtonItem
+ __OBJC_METACLASS_RO_$_SWCollaborationBarButtonItem
+ ___64-[SWCollaborationBarButtonItem initWithCollaborationButtonView:]_block_invoke
+ ___64-[SWCollaborationBarButtonItem initWithCollaborationButtonView:]_block_invoke_2
+ ___swift_closure_destructor.118Tm
+ ___unnamed_9
+ _get_enum_tag_for_layout_string So24UICloudSharingControllerCABSgIeggo_Sg
+ _get_enum_tag_for_layout_string So24UICloudSharingControllerCIegg_Sg
+ _keypath_get.81Tm
+ _keypath_get.83Tm
+ _keypath_get.89Tm
+ _keypath_get.95Tm
+ _keypath_get_selector_listContentView
+ _keypath_set.90Tm
+ _keypath_set.96Tm
+ _symbolic So24UICloudSharingControllerCABSgIeggo_
+ _symbolic So24UICloudSharingControllerCABSgIegnr_
+ _symbolic So24UICloudSharingControllerCABSgIeyBya_
+ _symbolic So24UICloudSharingControllerCIegg_
+ _symbolic So24UICloudSharingControllerCIegg_Sg
+ _symbolic So24UICloudSharingControllerCIeyBy_
+ _symbolic So24UICloudSharingControllerCSgABcSg
+ _symbolic So24UICloudSharingControllerCSo7CKShareCSgSo11CKContainerCSgSo7NSErrorCSgIeyByyy_IeyByy_
+ _symbolic So24UICloudSharingControllerCytIegnr_
+ _symbolic So7CKShareCSgSo11CKContainerCSgSo7NSErrorCSgIeyByyy_
+ _symbolic _____ 13SharedWithYou41_SWDismissObservingCloudSharingController33_FA22590444F3288839F2B7AF5C310F60LLC
+ _symbolic _____SgXw 13SharedWithYou41_SWDismissObservingCloudSharingController33_FA22590444F3288839F2B7AF5C310F60LLC
+ _symbolic _____SgXwz_Xx 13SharedWithYou41_SWDismissObservingCloudSharingController33_FA22590444F3288839F2B7AF5C310F60LLC
+ _symbolic ySo24UICloudSharingControllerCcSg
- GCC_except_table12
- GCC_except_table13
- _OBJC_IVAR_$_SWCollaborationView._cloudSharingControllerDelegate
- ___swift_closure_destructor.90Tm
- ___unnamed_8
- _keypath_get.48Tm
- _keypath_get.54Tm
- _keypath_get.60Tm
- _keypath_set.55Tm
- _keypath_set.61Tm
CStrings:
+ "[SWCollaboration] barButtonItem API pendingAccessRequestsCount=%ld"
```
