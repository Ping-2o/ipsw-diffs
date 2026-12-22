## MobileMailUI

> `/System/Library/PrivateFrameworks/MobileMailUI.framework/MobileMailUI`

### Sections with Same Size but Changed Content

- `__TEXT.__ustring`

```diff

-3901.100.1.2.14
-  __TEXT.__text: 0x4ec7c
-  __TEXT.__objc_methlist: 0x5314
-  __TEXT.__gcc_except_tab: 0x9938
-  __TEXT.__cstring: 0x349c
+3901.400.22.0.0
+  __TEXT.__text: 0x4ea98
+  __TEXT.__objc_methlist: 0x51fc
+  __TEXT.__const: 0x87e4
+  __TEXT.__gcc_except_tab: 0x9468
+  __TEXT.__cstring: 0x33ec
+  __TEXT.__oslogstring: 0x2497
   __TEXT.__ustring: 0x318
-  __TEXT.__const: 0x8514
-  __TEXT.__oslogstring: 0x2397
   __TEXT.__dlopen_cstrs: 0x97
-  __TEXT.__swift5_typeref: 0x2a2
+  __TEXT.__constg_swiftt: 0x248
+  __TEXT.__swift5_typeref: 0x320
+  __TEXT.__swift5_fieldmd: 0xbc
+  __TEXT.__swift5_builtin: 0x28
+  __TEXT.__swift5_reflstr: 0x71
+  __TEXT.__swift5_assocty: 0x60
+  __TEXT.__swift5_proto: 0x14
+  __TEXT.__swift5_types: 0x20
   __TEXT.__swift5_capture: 0x128
-  __TEXT.__swift5_fieldmd: 0x80
-  __TEXT.__constg_swiftt: 0x1c4
-  __TEXT.__swift5_reflstr: 0x3a
-  __TEXT.__swift5_builtin: 0x14
-  __TEXT.__swift5_types: 0x14
   __TEXT.__swift_as_entry: 0x14
   __TEXT.__swift_as_ret: 0x18
   __TEXT.__swift_as_cont: 0x28
-  __TEXT.__unwind_info: 0x2a80
+  __TEXT.__unwind_info: 0x2978
   __TEXT.__eh_frame: 0x1b0
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1378
-  __DATA_CONST.__objc_classlist: 0x200
-  __DATA_CONST.__objc_catlist: 0x30
-  __DATA_CONST.__objc_protolist: 0x160
+  __DATA_CONST.__const: 0x1370
+  __DATA_CONST.__objc_classlist: 0x1f8
+  __DATA_CONST.__objc_catlist: 0x18
+  __DATA_CONST.__objc_protolist: 0x168
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x4250
+  __DATA_CONST.__objc_selrefs: 0x4158
   __DATA_CONST.__objc_protorefs: 0x28
-  __DATA_CONST.__objc_superrefs: 0x150
+  __DATA_CONST.__objc_superrefs: 0x138
   __DATA_CONST.__objc_arraydata: 0xe8
-  __DATA_CONST.__got: 0xb50
-  __AUTH_CONST.__const: 0x730
-  __AUTH_CONST.__cfstring: 0x31a0
-  __AUTH_CONST.__objc_const: 0x8028
-  __AUTH_CONST.__objc_intobj: 0xf0
+  __DATA_CONST.__got: 0xb30
+  __AUTH_CONST.__const: 0x758
+  __AUTH_CONST.__cfstring: 0x3040
+  __AUTH_CONST.__objc_const: 0x7e48
+  __AUTH_CONST.__objc_intobj: 0x30
   __AUTH_CONST.__objc_arrayobj: 0x48
   __AUTH_CONST.__objc_doubleobj: 0x20
   __AUTH_CONST.__objc_floatobj: 0x20
-  __AUTH_CONST.__auth_got: 0x898
-  __AUTH.__objc_data: 0xa60
-  __AUTH.__data: 0xe8
-  __DATA.__objc_ivar: 0x4dc
-  __DATA.__data: 0x1158
-  __DATA.__bss: 0x48
+  __AUTH_CONST.__auth_got: 0x950
+  __AUTH.__objc_data: 0xad0
+  __AUTH.__data: 0x138
+  __DATA.__objc_ivar: 0x4d0
+  __DATA.__data: 0x11f0
+  __DATA.__bss: 0x2a8
   __DATA.__common: 0x78
   __DATA_DIRTY.__objc_data: 0xb38
   __DATA_DIRTY.__data: 0x80

   - /System/Library/PrivateFrameworks/EmailCore.framework/EmailCore
   - /System/Library/PrivateFrameworks/EmailDaemon.framework/EmailDaemon
   - /System/Library/PrivateFrameworks/EmailFoundation.framework/EmailFoundation
-  - /System/Library/PrivateFrameworks/MIME.framework/MIME
   - /System/Library/PrivateFrameworks/MailKit.framework/MailKit
   - /System/Library/PrivateFrameworks/MailSupport.framework/MailSupport
   - /System/Library/PrivateFrameworks/MailUI.framework/MailUI

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 5C8898B3-862C-3ABE-902C-E51446F8EECF
-  Functions: 1767
-  Symbols:   3590
-  CStrings:  682
+  UUID: C944C404-E3A5-3E36-A86C-084D00996699
+  Functions: 1803
+  Symbols:   3549
+  CStrings:  670
 
Symbols:
+ +[MFMessageDisplayMetrics displayMetricsWithTraitCollection:layoutMargins:safeAreaInsets:hostSystemMinimumLayoutMargins:interfaceOrientation:]
+ -[MFMessageContentView _committedDocumentMatchesContentURL:]
+ -[MFMessageContentView _discardFirstPaintGateState]
+ -[MFMessageContentView _footerHeight]
+ -[MFMessageContentView _handleNavigationFailure:]
+ -[MFMessageContentView _messageSurfaceBackgroundColor]
+ -[MFMessageContentView _readableLayoutMargins]
+ -[MFMessageContentView _setNeedsContentHeightNotification]
+ -[MFMessageContentView _updateFooterViewBackgroundColor]
+ -[MFMessageContentView _updateWebViewFrame]
+ -[MFMessageContentView _webViewInsetsIncludingStrip]
+ -[MFMessageContentView configuredForSingleMessageDisplay]
+ -[MFMessageContentView platterExtension]
+ -[MFMessageContentView setConfiguredForSingleMessageDisplay:]
+ -[MFMessageContentView setPlatterExtension:]
+ -[MFMessageContentView webView:didFailProvisionalNavigation:withError:]
+ -[MFMessageDisplayMetrics hostSystemMinimumLayoutMargins]
+ -[MFMessageDisplayMetrics setHostSystemMinimumLayoutMargins:]
+ -[MFMessageDisplayMetrics verticalBarCoveredEdge]
+ -[MFMessageHeaderView _applyBlockBackgroundColorToBlock:]
+ -[MFMessageHeaderView blockBackgroundColor]
+ -[MFMessageHeaderView setBlockBackgroundColor:]
+ -[MFMessageHeaderViewBlock leadingVerticalBarMarginCompensation]
+ -[MFMessageHeaderViewBlock prefersOwnBackgroundColor]
+ -[MFMessageHeaderViewBlock setPrefersOwnBackgroundColor:]
+ -[MFWebViewLoadingController cancelPendingContent]
+ GCC_except_table100
+ GCC_except_table105
+ GCC_except_table121
+ GCC_except_table134
+ GCC_except_table135
+ GCC_except_table136
+ GCC_except_table145
+ GCC_except_table146
+ GCC_except_table160
+ GCC_except_table164
+ GCC_except_table165
+ GCC_except_table167
+ GCC_except_table178
+ GCC_except_table192
+ GCC_except_table201
+ GCC_except_table204
+ GCC_except_table205
+ GCC_except_table208
+ GCC_except_table212
+ GCC_except_table216
+ GCC_except_table217
+ GCC_except_table218
+ GCC_except_table222
+ GCC_except_table226
+ GCC_except_table236
+ GCC_except_table238
+ GCC_except_table253
+ GCC_except_table255
+ GCC_except_table257
+ GCC_except_table259
+ GCC_except_table269
+ GCC_except_table274
+ GCC_except_table278
+ GCC_except_table283
+ GCC_except_table285
+ GCC_except_table286
+ GCC_except_table288
+ GCC_except_table289
+ GCC_except_table290
+ GCC_except_table292
+ GCC_except_table293
+ GCC_except_table295
+ GCC_except_table297
+ GCC_except_table371
+ GCC_except_table372
+ GCC_except_table379
+ GCC_except_table380
+ GCC_except_table381
+ GCC_except_table382
+ GCC_except_table383
+ GCC_except_table385
+ GCC_except_table48
+ GCC_except_table52
+ GCC_except_table61
+ GCC_except_table67
+ GCC_except_table71
+ GCC_except_table80
+ GCC_except_table84
+ GCC_except_table87
+ GCC_except_table89
+ GCC_except_table92
+ _NSURLErrorDomain
+ _OBJC_CLASS_$_MFVerticalBarCoverage
+ _OBJC_CLASS_$_MFVerticalBarWebViewGeometry
+ _OBJC_IVAR_$_MFMessageContentView._committedDocumentURL
+ _OBJC_IVAR_$_MFMessageContentView._configuredForSingleMessageDisplay
+ _OBJC_IVAR_$_MFMessageContentView._contentHeightNotificationNeeded
+ _OBJC_IVAR_$_MFMessageContentView._platterExtension
+ _OBJC_IVAR_$_MFMessageDisplayMetrics._hostSystemMinimumLayoutMargins
+ _OBJC_IVAR_$_MFMessageHeaderView._blockBackgroundColor
+ _OBJC_IVAR_$_MFMessageHeaderViewBlock._prefersOwnBackgroundColor
+ _OBJC_METACLASS_$_MFVerticalBarCoverage
+ _OBJC_METACLASS_$_MFVerticalBarWebViewGeometry
+ _UIEdgeInsetsInsetRect
+ _WKErrorDomain
+ __CLASS_METHODS_MFVerticalBarCoverage
+ __CLASS_METHODS_MFVerticalBarWebViewGeometry
+ __DATA_MFVerticalBarCoverage
+ __DATA_MFVerticalBarWebViewGeometry
+ __INSTANCE_METHODS_MFVerticalBarCoverage
+ __INSTANCE_METHODS_MFVerticalBarWebViewGeometry
+ __METACLASS_DATA_MFVerticalBarCoverage
+ __METACLASS_DATA_MFVerticalBarWebViewGeometry
+ __OBJC_$_PROP_LIST_MFPlatterExtendableContent
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_MFPlatterExtendableContent
+ __OBJC_$_PROTOCOL_METHOD_TYPES_MFPlatterExtendableContent
+ __OBJC_$_PROTOCOL_REFS_MFPlatterExtendableContent
+ __OBJC_LABEL_PROTOCOL_$_MFPlatterExtendableContent
+ __OBJC_PROTOCOL_$_MFPlatterExtendableContent
+ ___43-[MFMessageContentView _updateWebViewFrame]_block_invoke
+ ___58-[MFMessageContentView _setNeedsContentHeightNotification]_block_invoke
+ ___block_descriptor_72_ea8_32s_e5_v8?0ls32l8
+ ___kCFBooleanTrue
+ _associated conformance So21NSDirectionalRectEdgeVs10SetAlgebraSCSQ
+ _associated conformance So21NSDirectionalRectEdgeVs10SetAlgebraSCs25ExpressibleByArrayLiteral
+ _associated conformance So21NSDirectionalRectEdgeVs9OptionSetSCSY
+ _associated conformance So21NSDirectionalRectEdgeVs9OptionSetSCs0E7Algebra
+ _swift_getAssociatedTypeWitness
+ _symbolic $sSY
+ _symbolic $ss10SetAlgebraP
+ _symbolic $ss25ExpressibleByArrayLiteralP
+ _symbolic $ss9OptionSetP
+ _symbolic Su
+ _symbolic _____ 12MobileMailUI19VerticalBarCoverageC
+ _symbolic _____ 12MobileMailUI26VerticalBarWebViewGeometryC
+ _symbolic _____ So21NSDirectionalRectEdgeV
+ _type_layout_string So21NSDirectionalRectEdgeV
- +[MFMailboxUid(Utilities) iconForType:]
- +[MFMailboxUid(Utilities) iconNameForType:]
- +[MFMailboxUid(Utilities) shorcutIconNameForMailboxType:]
- +[MFMessageDisplayMetrics displayMetricsWithTraitCollection:layoutMargins:safeAreaInsets:interfaceOrientation:]
- +[MailAccount(Utilities) accountImageForAccount:]
- -[MFMailboxUid(MobileMailEditing) mv_isEditable]
- -[MFMailboxUid(MobileMailEditing) mv_isSelectable]
- -[MFMailboxUid(Utilities) foundInDescriptionIncludingAccount:]
- -[MFMailboxUid(Utilities) iconName]
- -[MFMailboxUid(Utilities) icon]
- -[MFMailboxUid(Utilities) level]
- -[MFMailboxUid(Utilities) tinyDisplayIconWithColor:]
- -[MFWebViewLoadingController clearContent]
- -[MailAccount(MailboxSorting) _addGenericChildrenToMailboxTree:forNode:hideNotes:]
- -[MailAccount(MailboxSorting) _addSpecialMailbox:toTree:]
- -[MailAccount(MailboxSorting) _allMailboxesIncludingLocals:withOutbox:hideInbox:hideNotes:]
- -[MailAccount(MailboxSorting) _putMailboxesRootedAt:intoArray:hideNotes:]
- -[MailAccount(MailboxSorting) _treeOfAllMailboxesIncludingLocals:withOutbox:hideInbox:hideNotes:]
- -[MailAccount(MailboxSorting) addSpecialMailbox:toArray:]
- -[MailAccount(MailboxSorting) allMailboxUidsSortedWithSpecialsAtTopIncludingLocals:]
- -[MailAccount(MailboxSorting) treeOfAllGenericMailboxes]
- -[MailAccount(MailboxSorting) treeOfAllMailboxUidsSortedWithSpecialsAtTopIncludingLocals:client:outbox:]
- -[MailboxHierarchyNode .cxx_destruct]
- -[MailboxHierarchyNode _findNodeForMailbox:removeNode:]
- -[MailboxHierarchyNode addChild:]
- -[MailboxHierarchyNode children]
- -[MailboxHierarchyNode description]
- -[MailboxHierarchyNode displayName]
- -[MailboxHierarchyNode findNodeForMailbox:]
- -[MailboxHierarchyNode initWithMailbox:]
- -[MailboxHierarchyNode level]
- -[MailboxHierarchyNode mailbox]
- -[MailboxHierarchyNode parentMailbox]
- -[MailboxHierarchyNode removeNodeForMailbox:]
- -[MailboxHierarchyNode setDisplayName:]
- -[MailboxHierarchyNode setLevel:]
- -[MailboxHierarchyNode setParentMailbox:]
- -[MailboxHierarchyTree .cxx_destruct]
- -[MailboxHierarchyTree _addChildNode:toParentNode:]
- -[MailboxHierarchyTree _insertMailboxUidsFlattenedFromMailboxNode:intoArray:currentLevel:]
- -[MailboxHierarchyTree addChildMailbox:forMailboxNode:]
- -[MailboxHierarchyTree displayNameForMailbox:]
- -[MailboxHierarchyTree flattenedMailboxTreeRepresentation]
- -[MailboxHierarchyTree initWithRootMailbox:]
- -[MailboxHierarchyTree levelForMailbox:]
- -[MailboxHierarchyTree mailboxHasSubMailboxes:]
- -[MailboxHierarchyTree moveMailbox:toParent:]
- -[MailboxHierarchyTree parentForMailbox:]
- -[MailboxHierarchyTree removeNodeForMailbox:]
- -[MailboxHierarchyTree rootMailboxNode]
- -[MailboxHierarchyTree setDisplayName:forMailbox:]
- -[NSError(MessageContentView) mf_markupString]
- -[VIPManager allVIPEmailAddressesCriterion]
- -[VIPManager criterionForEmailAddresses:]
- -[_MFIconCacheItem .cxx_destruct]
- -[_MFIconCacheItem cachedImage]
- -[_MFIconCacheItem filename]
- -[_MFIconCacheItem initWithFilename:]
- -[_MFIconCacheItem setCachedImage:]
- GCC_except_table106
- GCC_except_table111
- GCC_except_table113
- GCC_except_table133
- GCC_except_table140
- GCC_except_table141
- GCC_except_table151
- GCC_except_table154
- GCC_except_table157
- GCC_except_table162
- GCC_except_table168
- GCC_except_table170
- GCC_except_table174
- GCC_except_table175
- GCC_except_table177
- GCC_except_table198
- GCC_except_table202
- GCC_except_table211
- GCC_except_table215
- GCC_except_table219
- GCC_except_table223
- GCC_except_table225
- GCC_except_table239
- GCC_except_table240
- GCC_except_table242
- GCC_except_table244
- GCC_except_table248
- GCC_except_table249
- GCC_except_table251
- GCC_except_table256
- GCC_except_table270
- GCC_except_table272
- GCC_except_table279
- GCC_except_table282
- GCC_except_table356
- GCC_except_table357
- GCC_except_table364
- GCC_except_table365
- GCC_except_table366
- GCC_except_table367
- GCC_except_table368
- GCC_except_table370
- GCC_except_table54
- GCC_except_table59
- GCC_except_table60
- GCC_except_table66
- GCC_except_table74
- GCC_except_table77
- GCC_except_table78
- GCC_except_table86
- GCC_except_table93
- GCC_except_table96
- GCC_except_table98
- _MFImageGlyphArchiveMailbox
- _MFImageGlyphDraftMailbox
- _MFImageGlyphGenericMailbox
- _MFImageGlyphInboxMailbox
- _MFImageGlyphJunkMailbox
- _MFImageGlyphOutboxMailbox
- _MFImageGlyphSentMailbox
- _MFImageGlyphSentMailboxFilled
- _MFImageGlyphTrashMailbox
- _MFMIMEErrorDomain
- _OBJC_CLASS_$_LocalAccount
- _OBJC_CLASS_$_MFMailboxUid
- _OBJC_CLASS_$_MailboxHierarchyNode
- _OBJC_CLASS_$_MailboxHierarchyTree
- _OBJC_CLASS_$__MFIconCacheItem
- _OBJC_IVAR_$_MailboxHierarchyNode._children
- _OBJC_IVAR_$_MailboxHierarchyNode._displayName
- _OBJC_IVAR_$_MailboxHierarchyNode._level
- _OBJC_IVAR_$_MailboxHierarchyNode._mailbox
- _OBJC_IVAR_$_MailboxHierarchyNode._parentMailbox
- _OBJC_IVAR_$_MailboxHierarchyTree._mailboxStructureHasBeenCached
- _OBJC_IVAR_$_MailboxHierarchyTree._nodesByMailbox
- _OBJC_IVAR_$_MailboxHierarchyTree._rootMailboxNode
- _OBJC_IVAR_$__MFIconCacheItem._cachedImage
- _OBJC_IVAR_$__MFIconCacheItem._filename
- _OBJC_METACLASS_$_MailboxHierarchyNode
- _OBJC_METACLASS_$_MailboxHierarchyTree
- _OBJC_METACLASS_$__MFIconCacheItem
- __CompareMailboxHierarchyNodes
- __OBJC_$_CATEGORY_CLASS_METHODS_MFMailboxUid_$_Utilities
- __OBJC_$_CATEGORY_CLASS_METHODS_MailAccount_$_Utilities
- __OBJC_$_CATEGORY_INSTANCE_METHODS_NSError_$_MessageContentView
- __OBJC_$_CATEGORY_MFMailboxUid_$_Utilities
- __OBJC_$_CATEGORY_MailAccount_$_Utilities
- __OBJC_$_CATEGORY_NSError_$_MessageContentView
- __OBJC_$_INSTANCE_METHODS_MFMailboxUid(Utilities|MobileMailEditing)
- __OBJC_$_INSTANCE_METHODS_MailAccount(Utilities|MailboxSorting)
- __OBJC_$_INSTANCE_METHODS_MailboxHierarchyNode
- __OBJC_$_INSTANCE_METHODS_MailboxHierarchyTree
- __OBJC_$_INSTANCE_METHODS__MFIconCacheItem
- __OBJC_$_INSTANCE_VARIABLES_MailboxHierarchyNode
- __OBJC_$_INSTANCE_VARIABLES_MailboxHierarchyTree
- __OBJC_$_INSTANCE_VARIABLES__MFIconCacheItem
- __OBJC_$_PROP_LIST_MailboxHierarchyNode
- __OBJC_$_PROP_LIST_NSError_$_MessageContentView
- __OBJC_$_PROP_LIST__MFIconCacheItem
- __OBJC_CLASS_RO_$_MailboxHierarchyNode
- __OBJC_CLASS_RO_$_MailboxHierarchyTree
- __OBJC_CLASS_RO_$__MFIconCacheItem
- __OBJC_METACLASS_RO_$_MailboxHierarchyNode
- __OBJC_METACLASS_RO_$_MailboxHierarchyTree
- __OBJC_METACLASS_RO_$__MFIconCacheItem
- ___33-[MFMessageContentView setFrame:]_block_invoke
- ___35-[MFMessageContentView _commonInit]_block_invoke_6
- ___block_descriptor_40_ea8_32s_e33_v16?0"EMContentRepresentation"8ls32l8
- __folderNameFormatString
- _accountImageForAccount:.__accountIcons
- _accountImageForAccount:.bundle
- _iconNameForType:.mailboxImages
- _messageForFragment
- _objc_setProperty_atomic
- _shorcutIconNameForMailboxType:._mailboxAppShortcutIconNames
CStrings:
+ "<%{public}@: %p>: Canceling pending content: %@"
+ "<%{public}@: %p>: Message Content View did fail navigation, substituting error content: %{public}@"
+ "<%{public}@: %p>: honoring first paint for error markup, skipping the content URL match. committed=%{public}@"
+ "<%{public}@: %p>: superseded navigation, not treating as a failure: %{public}@"
+ "<%{public}@: %p>: webView first paint precedes the commit of the expected document, disregarding this event. committed=%{public}@ expected=%{public}@ loading indicator visible: %@"
+ "@media (prefers-color-scheme: dark) { :root { background-color: -apple-system-background; } }"
+ "TextCopied"
+ "observeCopy"
+ "\xf0\xf0R"
- "%@, %@"
- "<%{public}@: %p>: Clearing webview content: %@"
- "<%{public}@: %p>: Message Content View did fail navigation: %{public}@"
- "<%{public}@> client:%{public}@"
- "<html dir=auto><body><i><font color=#888>%@</font></i></body></html>"
- "BOX_SUFFIX"
- "DisableDisplayInfoCache"
- "FOLDER_SUFFIX"
- "FOUND_IN_MAILBOX_FORMAT"
- "Failed to find a message for error: %{public}@"
- "FinishedReformattingMessage"
- "MAILBOX_SUFFIX"
- "MESSAGE_CAUSED_PROBLEM"
- "MESSAGE_UNAVAILABLE"
- "MFWebViewLoadingController.clearContent"
- "Notes"
- "WebView=%{public}p"
- "_SHORT"
- "_WITH_ACCOUNT"
- "shouldSkipReformatting"
- "\xf0\xf0B"
```
