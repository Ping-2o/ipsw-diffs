## ScreenReaderOutput

> `/System/Library/PrivateFrameworks/ScreenReaderOutput.framework/ScreenReaderOutput`

```diff

-465.0.0.0.0
-  __TEXT.__text: 0x9cbf4
-  __TEXT.__objc_methlist: 0x9008
-  __TEXT.__const: 0x183c
-  __TEXT.__cstring: 0x5b79
+467.3.22.0.0
+  __TEXT.__text: 0xa2fe8
+  __TEXT.__objc_methlist: 0x9598
+  __TEXT.__const: 0x185c
+  __TEXT.__cstring: 0x5d78
   __TEXT.__swift5_typeref: 0xeec
   __TEXT.__constg_swiftt: 0x960
   __TEXT.__swift5_builtin: 0xb4
   __TEXT.__swift5_types: 0xa4
-  __TEXT.__oslogstring: 0x287d
+  __TEXT.__oslogstring: 0x2dd1
   __TEXT.__swift5_reflstr: 0x605
   __TEXT.__swift5_assocty: 0x78
   __TEXT.__swift5_fieldmd: 0x7f8

   __TEXT.__swift_as_ret: 0x5c
   __TEXT.__swift_as_cont: 0x9c
   __TEXT.__swift5_protos: 0x8
-  __TEXT.__gcc_except_tab: 0x193c
+  __TEXT.__gcc_except_tab: 0x19b8
   __TEXT.__ustring: 0x9e
-  __TEXT.__unwind_info: 0x28b8
+  __TEXT.__unwind_info: 0x29d0
   __TEXT.__eh_frame: 0xa30
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x1270
-  __DATA_CONST.__objc_classlist: 0x328
+  __DATA_CONST.__const: 0x13d8
+  __DATA_CONST.__objc_classlist: 0x348
   __DATA_CONST.__objc_catlist: 0x28
   __DATA_CONST.__objc_protolist: 0x140
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x4780
+  __DATA_CONST.__objc_selrefs: 0x4ac8
   __DATA_CONST.__objc_protorefs: 0x48
-  __DATA_CONST.__objc_superrefs: 0x210
+  __DATA_CONST.__objc_superrefs: 0x220
   __DATA_CONST.__objc_arraydata: 0x380
   __DATA_CONST.__got: 0x790
   __AUTH_CONST.__const: 0x32a0
-  __AUTH_CONST.__cfstring: 0x5680
-  __AUTH_CONST.__objc_const: 0xbc58
+  __AUTH_CONST.__cfstring: 0x5940
+  __AUTH_CONST.__objc_const: 0xc390
   __AUTH_CONST.__objc_intobj: 0xa68
   __AUTH_CONST.__objc_dictobj: 0xa0
   __AUTH_CONST.__objc_doubleobj: 0x10
   __AUTH_CONST.__objc_arrayobj: 0x18
-  __AUTH_CONST.__auth_got: 0x10a8
-  __AUTH.__objc_data: 0x360
-  __AUTH.__data: 0x80
-  __DATA.__objc_ivar: 0x8c8
-  __DATA.__data: 0x1680
-  __DATA.__bss: 0x1100
+  __AUTH_CONST.__auth_got: 0x10b0
+  __AUTH.__objc_data: 0x4a0
+  __AUTH.__data: 0x88
+  __DATA.__objc_ivar: 0x924
+  __DATA.__data: 0x16a0
+  __DATA.__bss: 0x1108
   __DATA.__common: 0x20
   __DATA_DIRTY.__objc_data: 0x1d10
   __DATA_DIRTY.__data: 0xc20

   - /usr/lib/swift/libswift_Concurrency.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  UUID: 68573C71-870F-3767-8A64-74B42AD55CFB
-  Functions: 3974
-  Symbols:   5771
-  CStrings:  1077
+  UUID: FE57BA63-B3E5-3DE0-8D8D-FB260A70D276
+  Functions: 4102
+  Symbols:   5962
+  CStrings:  1118
 
Symbols:
+ +[SCROBrailleClientXPC listenerEndpointForTesting]
+ +[SCROBrailleClientXPC setListenerEndpointForTesting:]
+ +[SCROBrailleUIFinderApp _loadTextOfPDFAtURL:section:intoResult:]
+ +[SCROBrailleUIPDFSections _appendPageRangeSectionsFrom:to:documentTitle:pageCount:toSections:]
+ +[SCROBrailleUIPDFSections _chapterSectionsForDocument:documentTitle:pageCount:]
+ +[SCROBrailleUIPDFSections sectionsForPDFAtURL:]
+ +[SCROBrailleUIUtilities textFromPDFAtURL:isTooLarge:]
+ +[SCROBrailleUIUtilities textFromPDFAtURL:pageRange:isTooLarge:]
+ -[SCROBrailleClient setTabularFocusRow:col:]
+ -[SCROBrailleClient setTabularZoomLevel:]
+ -[SCROBrailleClientXPC handleBrailleDidPanLeft:elementToken:appToken:lineOffset:displayToken:]
+ -[SCROBrailleClientXPC handleBrailleDidPanRight:elementToken:appToken:lineOffset:displayToken:]
+ -[SCROBrailleClientXPC handleBrailleDidPlanarPanPageDown:elementToken:appToken:displayToken:]
+ -[SCROBrailleClientXPC handleBrailleDidPlanarPanPageUp:elementToken:appToken:displayToken:]
+ -[SCROBrailleClientXPC setTabularFocusRow:col:]
+ -[SCROBrailleClientXPC setTabularZoomLevel:]
+ -[SCROBrailleDisplay _cancelPendingCellWrites]
+ -[SCROBrailleDisplay _getStructuredStatusCellIndex:forRawRouterIndex:]
+ -[SCROBrailleDisplay _linePanWindow]
+ -[SCROBrailleDisplay _performWithContentLockIfValid:]
+ -[SCROBrailleDisplay _structuredBraillePanWindow:isBackward:]
+ -[SCROBrailleDisplay _structuredBraillePlanarPanIsPageUp:]
+ -[SCROBrailleDisplay handleCommandTabularZoomInEvent:forDispatcher:]
+ -[SCROBrailleDisplay handleCommandTabularZoomOutEvent:forDispatcher:]
+ -[SCROBrailleDisplay shouldHandleCursorMovementForDispatcher:]
+ -[SCROBrailleDisplayCommandDispatcher _handleTabularZoomInEvent:]
+ -[SCROBrailleDisplayCommandDispatcher _handleTabularZoomOutEvent:]
+ -[SCROBrailleDisplayManager _dispatchPlanarPanPageForDisplay:isPageUp:action:elementToken:appToken:]
+ -[SCROBrailleDisplayManager _eventQueue_stepTabularZoomIn:]
+ -[SCROBrailleDisplayManager brailleDisplay:didPlanarPanPageDown:elementToken:appToken:]
+ -[SCROBrailleDisplayManager brailleDisplay:didPlanarPanPageUp:elementToken:appToken:]
+ -[SCROBrailleDisplayManager brailleDisplay:structuredBrailleRouterHitTabularCellWithKey:tableRow:tableCol:appToken:]
+ -[SCROBrailleDisplayManager brailleDisplay:structuredBrailleRouterHitTabularFocusedCellWithKey:appToken:]
+ -[SCROBrailleDisplayManager brailleDisplay:structuredBrailleRouterHitTabularStatusLineWithKey:appToken:]
+ -[SCROBrailleDisplayManager brailleDisplay:tabularZoomInWithKey:]
+ -[SCROBrailleDisplayManager brailleDisplay:tabularZoomOutWithKey:]
+ -[SCROBrailleDisplayManager setTabularFocusRow:col:]
+ -[SCROBrailleDisplayManager setTabularZoomLevel:]
+ -[SCROBrailleDisplayManager tabularZoomDidChange:]
+ -[SCROBrailleHandler handleBrailleDidPanLeft:elementToken:appToken:lineOffset:displayToken:]
+ -[SCROBrailleHandler handleBrailleDidPanRight:elementToken:appToken:lineOffset:displayToken:]
+ -[SCROBrailleHandler handleBrailleDidPlanarPanPageDown:elementToken:appToken:displayToken:]
+ -[SCROBrailleHandler handleBrailleDidPlanarPanPageUp:elementToken:appToken:displayToken:]
+ -[SCROBrailleHandler handleTabularZoomDidChange:]
+ -[SCROBrailleHandlerXPC handleBrailleDidPanLeft:elementToken:appToken:lineOffset:displayToken:]
+ -[SCROBrailleHandlerXPC handleBrailleDidPanRight:elementToken:appToken:lineOffset:displayToken:]
+ -[SCROBrailleHandlerXPC handleBrailleDidPlanarPanPageDown:elementToken:appToken:displayToken:]
+ -[SCROBrailleHandlerXPC handleBrailleDidPlanarPanPageUp:elementToken:appToken:displayToken:]
+ -[SCROBrailleHandlerXPC handleTabularZoomDidChange:]
+ -[SCROBrailleHandlerXPC initWithBrailleDisplayManager:listener:]
+ -[SCROBrailleHandlerXPC setTabularFocusRow:col:]
+ -[SCROBrailleHandlerXPC setTabularZoomLevel:]
+ -[SCROBrailleKey _resetTabularCellRoute]
+ -[SCROBrailleKey isTabularCellRoute]
+ -[SCROBrailleKey setIsTabularCellRoute:]
+ -[SCROBrailleKey setTabularCellCol:]
+ -[SCROBrailleKey setTabularCellRow:]
+ -[SCROBrailleKey tabularCellCol]
+ -[SCROBrailleKey tabularCellRow]
+ -[SCROBrailleUIFinderApp _cancelLoading]
+ -[SCROBrailleUIFinderApp _closePDFSectionsMenu]
+ -[SCROBrailleUIFinderApp _handleActionInLoadingView:]
+ -[SCROBrailleUIFinderApp _handleActionInPDFSectionsMenu:]
+ -[SCROBrailleUIFinderApp _isLoading]
+ -[SCROBrailleUIFinderApp _isPDFSectionsMenuOpen]
+ -[SCROBrailleUIFinderApp _loadURL:inBackground:completion:]
+ -[SCROBrailleUIFinderApp _openPDFSectionsMenuForURL:sections:]
+ -[SCROBrailleUIFinderApp _openPlainTextOrPDF:]
+ -[SCROBrailleUIFinderApp _openViewerForPlainText:section:content:]
+ -[SCROBrailleUIFinderApp _performOnEventQueue:]
+ -[SCROBrailleUIFinderApp _plainTextPersistenceKey]
+ -[SCROBrailleUIFinderApp _presentViewerForBRFFile:]
+ -[SCROBrailleUIFinderApp _resetLoadingState]
+ -[SCROBrailleUIFinderApp _scheduleLoadingAnimationTickForGeneration:]
+ -[SCROBrailleUIFinderApp currentPDFSection]
+ -[SCROBrailleUIFinderApp loadGeneration]
+ -[SCROBrailleUIFinderApp loadingURL]
+ -[SCROBrailleUIFinderApp loadingView]
+ -[SCROBrailleUIFinderApp pdfSectionsMenuView]
+ -[SCROBrailleUIFinderApp pdfSections]
+ -[SCROBrailleUIFinderApp setCurrentPDFSection:]
+ -[SCROBrailleUIFinderApp setLoadGeneration:]
+ -[SCROBrailleUIFinderApp setLoadingURL:]
+ -[SCROBrailleUIFinderApp setLoadingView:]
+ -[SCROBrailleUIFinderApp setPdfSections:]
+ -[SCROBrailleUIFinderApp setPdfSectionsMenuView:]
+ -[SCROBrailleUIFinderAppLoadResult .cxx_destruct]
+ -[SCROBrailleUIFinderAppLoadResult brfFile]
+ -[SCROBrailleUIFinderAppLoadResult errorMessageKey]
+ -[SCROBrailleUIFinderAppLoadResult pdfSection]
+ -[SCROBrailleUIFinderAppLoadResult pdfSections]
+ -[SCROBrailleUIFinderAppLoadResult plainTextContent]
+ -[SCROBrailleUIFinderAppLoadResult setBrfFile:]
+ -[SCROBrailleUIFinderAppLoadResult setErrorMessageKey:]
+ -[SCROBrailleUIFinderAppLoadResult setPdfSection:]
+ -[SCROBrailleUIFinderAppLoadResult setPdfSections:]
+ -[SCROBrailleUIFinderAppLoadResult setPlainTextContent:]
+ -[SCROBrailleUILoadingView .cxx_destruct]
+ -[SCROBrailleUILoadingView _animatedText]
+ -[SCROBrailleUILoadingView advanceAnimation]
+ -[SCROBrailleUILoadingView contentValue]
+ -[SCROBrailleUILoadingView contentVisualRepresentation]
+ -[SCROBrailleUILoadingView displayContent]
+ -[SCROBrailleUILoadingView dotCount]
+ -[SCROBrailleUILoadingView handleBackButtonNavigationEvent:]
+ -[SCROBrailleUILoadingView handleContentEvent:]
+ -[SCROBrailleUILoadingView initWithIdentifier:text:]
+ -[SCROBrailleUILoadingView setDotCount:]
+ -[SCROBrailleUILoadingView setText:]
+ -[SCROBrailleUILoadingView text]
+ -[SCROBrailleUIPDFSection .cxx_destruct]
+ -[SCROBrailleUIPDFSection bottomTitle]
+ -[SCROBrailleUIPDFSection identifier]
+ -[SCROBrailleUIPDFSection initWholeDocumentWithTitle:pageCount:]
+ -[SCROBrailleUIPDFSection initWithDocumentTitle:chapterTitle:pageRange:pageCount:]
+ -[SCROBrailleUIPDFSection pageRange]
+ -[SCROBrailleUIPDFSection title]
+ -[SCROBrailleUIPDFSection topTitle]
+ -[SCROBrailleUIPlainTextView _captionsForRows:originalBraille:locations:sourceLine:]
+ -[SCROBrailleUIPlainTextView currentRowCaptions]
+ -[SCROBrailleUIPlainTextView setCurrentRowCaptions:]
+ -[SCROMobileBrailleDisplayInputManager _storedUserDefaultsForModelIdentifier:]
+ -[SCROMobileBrailleDisplayInputManager _userDefaultsForDisplayWithToken:]
+ -[SCROMobileBrailleDisplayInputManager userDefaultsForModelIdentifier:productName:driverIdentifier:]
+ -[SCROMobileBrailleDisplayInputManagerCacheObject modelIdentifierForPlist]
+ -[SCROMobileBrailleDisplayInputManagerCacheObject setModelIdentifierForPlist:]
+ GCC_except_table1070
+ GCC_except_table1134
+ GCC_except_table1136
+ GCC_except_table1138
+ GCC_except_table1140
+ GCC_except_table1207
+ GCC_except_table123
+ GCC_except_table1235
+ GCC_except_table124
+ GCC_except_table1240
+ GCC_except_table1244
+ GCC_except_table1247
+ GCC_except_table1249
+ GCC_except_table1280
+ GCC_except_table1287
+ GCC_except_table1419
+ GCC_except_table1628
+ GCC_except_table1753
+ GCC_except_table1888
+ GCC_except_table1890
+ GCC_except_table1898
+ GCC_except_table1908
+ GCC_except_table1994
+ GCC_except_table2039
+ GCC_except_table2043
+ GCC_except_table2155
+ GCC_except_table2176
+ GCC_except_table2181
+ GCC_except_table2187
+ GCC_except_table2286
+ GCC_except_table2472
+ GCC_except_table2490
+ GCC_except_table2606
+ GCC_except_table2607
+ GCC_except_table2608
+ GCC_except_table2612
+ GCC_except_table2617
+ GCC_except_table2618
+ GCC_except_table2619
+ GCC_except_table2620
+ GCC_except_table2621
+ GCC_except_table2623
+ GCC_except_table2624
+ GCC_except_table2625
+ GCC_except_table2629
+ GCC_except_table2634
+ GCC_except_table2636
+ GCC_except_table2639
+ GCC_except_table3015
+ GCC_except_table3031
+ GCC_except_table3050
+ GCC_except_table3051
+ GCC_except_table3052
+ GCC_except_table3118
+ GCC_except_table3120
+ GCC_except_table3122
+ GCC_except_table3123
+ GCC_except_table3125
+ GCC_except_table3127
+ GCC_except_table484
+ GCC_except_table499
+ GCC_except_table557
+ GCC_except_table558
+ GCC_except_table568
+ GCC_except_table570
+ GCC_except_table588
+ GCC_except_table589
+ GCC_except_table59
+ GCC_except_table591
+ GCC_except_table594
+ GCC_except_table595
+ GCC_except_table598
+ GCC_except_table628
+ GCC_except_table630
+ GCC_except_table631
+ GCC_except_table639
+ GCC_except_table647
+ GCC_except_table661
+ GCC_except_table662
+ GCC_except_table663
+ GCC_except_table664
+ GCC_except_table666
+ GCC_except_table670
+ GCC_except_table671
+ GCC_except_table673
+ GCC_except_table677
+ GCC_except_table695
+ GCC_except_table696
+ GCC_except_table699
+ GCC_except_table897
+ GCC_except_table938
+ GCC_except_table940
+ _NSURLFileSizeKey
+ _OBJC_CLASS_$_SCROBrailleUIFinderAppLoadResult
+ _OBJC_CLASS_$_SCROBrailleUILoadingView
+ _OBJC_CLASS_$_SCROBrailleUIPDFSection
+ _OBJC_CLASS_$_SCROBrailleUIPDFSections
+ _OBJC_IVAR_$_SCROBrailleDisplay._driverModelIdentifierForAnalytics
+ _OBJC_IVAR_$_SCROBrailleHandlerXPC._isMachServiceListener
+ _OBJC_IVAR_$_SCROBrailleKey._isTabularCellRoute
+ _OBJC_IVAR_$_SCROBrailleKey._tabularCellCol
+ _OBJC_IVAR_$_SCROBrailleKey._tabularCellRow
+ _OBJC_IVAR_$_SCROBrailleUIFinderApp._currentPDFSection
+ _OBJC_IVAR_$_SCROBrailleUIFinderApp._loadGeneration
+ _OBJC_IVAR_$_SCROBrailleUIFinderApp._loadingURL
+ _OBJC_IVAR_$_SCROBrailleUIFinderApp._loadingView
+ _OBJC_IVAR_$_SCROBrailleUIFinderApp._pdfSections
+ _OBJC_IVAR_$_SCROBrailleUIFinderApp._pdfSectionsMenuView
+ _OBJC_IVAR_$_SCROBrailleUIFinderAppLoadResult._brfFile
+ _OBJC_IVAR_$_SCROBrailleUIFinderAppLoadResult._errorMessageKey
+ _OBJC_IVAR_$_SCROBrailleUIFinderAppLoadResult._pdfSection
+ _OBJC_IVAR_$_SCROBrailleUIFinderAppLoadResult._pdfSections
+ _OBJC_IVAR_$_SCROBrailleUIFinderAppLoadResult._plainTextContent
+ _OBJC_IVAR_$_SCROBrailleUILoadingView._dotCount
+ _OBJC_IVAR_$_SCROBrailleUILoadingView._text
+ _OBJC_IVAR_$_SCROBrailleUIPDFSection._bottomTitle
+ _OBJC_IVAR_$_SCROBrailleUIPDFSection._identifier
+ _OBJC_IVAR_$_SCROBrailleUIPDFSection._pageRange
+ _OBJC_IVAR_$_SCROBrailleUIPDFSection._title
+ _OBJC_IVAR_$_SCROBrailleUIPDFSection._topTitle
+ _OBJC_IVAR_$_SCROBrailleUIPlainTextView._currentRowCaptions
+ _OBJC_IVAR_$_SCROMobileBrailleDisplayInputManagerCacheObject._modelIdentifierForPlist
+ _OBJC_METACLASS_$_SCROBrailleUIFinderAppLoadResult
+ _OBJC_METACLASS_$_SCROBrailleUILoadingView
+ _OBJC_METACLASS_$_SCROBrailleUIPDFSection
+ _OBJC_METACLASS_$_SCROBrailleUIPDFSections
+ __ListenerEndpointForTesting
+ __OBJC_$_CLASS_METHODS_SCROBrailleUIPDFSections
+ __OBJC_$_CLASS_PROP_LIST_SCROBrailleClientXPC
+ __OBJC_$_INSTANCE_METHODS_SCROBrailleUIFinderAppLoadResult
+ __OBJC_$_INSTANCE_METHODS_SCROBrailleUILoadingView
+ __OBJC_$_INSTANCE_METHODS_SCROBrailleUIPDFSection
+ __OBJC_$_INSTANCE_VARIABLES_SCROBrailleUIFinderAppLoadResult
+ __OBJC_$_INSTANCE_VARIABLES_SCROBrailleUILoadingView
+ __OBJC_$_INSTANCE_VARIABLES_SCROBrailleUIPDFSection
+ __OBJC_$_PROP_LIST_SCROBrailleUIFinderAppLoadResult
+ __OBJC_$_PROP_LIST_SCROBrailleUILoadingView
+ __OBJC_$_PROP_LIST_SCROBrailleUIPDFSection
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_BRLLayoutManagerDelegate
+ __OBJC_$_PROTOCOL_INSTANCE_METHODS_OPT_SCROBrailleDisplayDelegate
+ __OBJC_CLASS_RO_$_SCROBrailleUIFinderAppLoadResult
+ __OBJC_CLASS_RO_$_SCROBrailleUILoadingView
+ __OBJC_CLASS_RO_$_SCROBrailleUIPDFSection
+ __OBJC_CLASS_RO_$_SCROBrailleUIPDFSections
+ __OBJC_METACLASS_RO_$_SCROBrailleUIFinderAppLoadResult
+ __OBJC_METACLASS_RO_$_SCROBrailleUILoadingView
+ __OBJC_METACLASS_RO_$_SCROBrailleUIPDFSection
+ __OBJC_METACLASS_RO_$_SCROBrailleUIPDFSections
+ ___100-[SCROBrailleDisplayManager _dispatchPlanarPanPageForDisplay:isPageUp:action:elementToken:appToken:]_block_invoke
+ ___100-[SCROBrailleDisplayManager _dispatchPlanarPanPageForDisplay:isPageUp:action:elementToken:appToken:]_block_invoke_2
+ ___104-[SCROBrailleDisplayManager brailleDisplay:structuredBrailleRouterHitTabularStatusLineWithKey:appToken:]_block_invoke
+ ___104-[SCROBrailleDisplayManager brailleDisplay:structuredBrailleRouterHitTabularStatusLineWithKey:appToken:]_block_invoke_2
+ ___105-[SCROBrailleDisplayManager brailleDisplay:structuredBrailleRouterHitTabularFocusedCellWithKey:appToken:]_block_invoke
+ ___105-[SCROBrailleDisplayManager brailleDisplay:structuredBrailleRouterHitTabularFocusedCellWithKey:appToken:]_block_invoke_2
+ ___116-[SCROBrailleDisplayManager brailleDisplay:structuredBrailleRouterHitTabularCellWithKey:tableRow:tableCol:appToken:]_block_invoke
+ ___116-[SCROBrailleDisplayManager brailleDisplay:structuredBrailleRouterHitTabularCellWithKey:tableRow:tableCol:appToken:]_block_invoke_2
+ ___44-[SCROBrailleUIFinderApp _openViewerForBRF:]_block_invoke
+ ___44-[SCROBrailleUIFinderApp _openViewerForBRF:]_block_invoke_2
+ ___46-[SCROBrailleUIFinderApp _openPlainTextOrPDF:]_block_invoke
+ ___46-[SCROBrailleUIFinderApp _openPlainTextOrPDF:]_block_invoke_2
+ ___46-[SCROBrailleUIFinderApp _openPlainTextOrPDF:]_block_invoke_3
+ ___46-[SCROBrailleUIFinderApp _openPlainTextOrPDF:]_block_invoke_4
+ ___47-[SCROBrailleDisplay _throttledFlushTimerFired]_block_invoke
+ ___48-[SCROBrailleDisplay _sendCellsToDriver:length:]_block_invoke
+ ___49-[SCROBrailleDisplayManager setTabularZoomLevel:]_block_invoke
+ ___52-[SCROBrailleDisplayManager setTabularFocusRow:col:]_block_invoke
+ ___52-[SCROBrailleHandlerXPC handleTabularZoomDidChange:]_block_invoke
+ ___53-[SCROBrailleDisplay _updateWithWindow:isMainWindow:]_block_invoke
+ ___53-[SCROBrailleDisplay _updateWithWindow:isMainWindow:]_block_invoke_2
+ ___57-[SCROBrailleUIFinderApp _handleActionInPDFSectionsMenu:]_block_invoke
+ ___57-[SCROBrailleUIFinderApp _handleActionInPDFSectionsMenu:]_block_invoke_2
+ ___59-[SCROBrailleDisplayManager _eventQueue_stepTabularZoomIn:]_block_invoke
+ ___59-[SCROBrailleUIFinderApp _loadURL:inBackground:completion:]_block_invoke
+ ___69-[SCROBrailleUIFinderApp _scheduleLoadingAnimationTickForGeneration:]_block_invoke
+ ___69-[SCROBrailleUIFinderApp _scheduleLoadingAnimationTickForGeneration:]_block_invoke_2
+ ___92-[SCROBrailleHandlerXPC handleBrailleDidPlanarPanPageUp:elementToken:appToken:displayToken:]_block_invoke
+ ___94-[SCROBrailleHandlerXPC handleBrailleDidPlanarPanPageDown:elementToken:appToken:displayToken:]_block_invoke
+ ___95-[SCROBrailleHandlerXPC handleBrailleDidPanLeft:elementToken:appToken:lineOffset:displayToken:]_block_invoke
+ ___96-[SCROBrailleHandlerXPC handleBrailleDidPanRight:elementToken:appToken:lineOffset:displayToken:]_block_invoke
+ ___block_descriptor_40_e8_32s_e42_v16?0"SCROBrailleUIFinderAppLoadResult"8ls32l8
+ ___block_descriptor_48_e8_32s40s_e42_v16?0"SCROBrailleUIFinderAppLoadResult"8ls32l8s40l8
+ ___block_descriptor_56_e8_32s40w48w_e5_v8?0lw40l8s32l8w48l8
+ ___block_descriptor_64_e8_32s40bs48bs_e5_v8?0ls40l8s32l8s48l8
+ ___block_descriptor_64_e8_32s40s48bs_e5_v8?0ls32l8s40l8s48l8
+ ___block_descriptor_64_e8_32s40s48s_e41_v16?0"<SCROBrailleClientCallbacksXPC>"8ls32l8s40l8s48l8
+ ___block_descriptor_72_e8_32s40s48s56s64s_e41_v16?0"<SCROBrailleClientCallbacksXPC>"8ls32l8s40l8s48l8s56l8s64l8
+ ___block_descriptor_73_e8_32s40s48s56s_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_74_e8_32s40s48s_e42_v16?0"SCROBrailleUIFinderAppLoadResult"8ls32l8s40l8s48l8
+ ___block_descriptor_80_e8_32s40s48s56s64s72s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8s72l8
+ ___block_descriptor_80_e8_32s40s48s56s_e5_v8?0ls32l8s40l8s48l8s56l8
+ ___block_descriptor_81_e8_32s40s48s56s64s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8
+ _kSCROBrailleDisplayModelIdentifierForAnalytics
+ _kSCROBraillePrintTextRowsAttribute
+ _kSCROBrailleUIRequestBlockKey
+ _kSCROCaptionAttribute
+ _task_info
- +[SCROBrailleUIUtilities textFromPDFAtURL:]
- -[SCROBrailleClient resetEditingManager]
- -[SCROBrailleClient selectAllForToken:]
- -[SCROBrailleClient setFocused:forToken:]
- -[SCROBrailleClient setSelection:forToken:]
- -[SCROBrailleClient unselectAllForToken:]
- -[SCROBrailleClientXPC handleBrailleDidPanLeft:elementToken:appToken:lineOffset:]
- -[SCROBrailleClientXPC handleBrailleDidPanRight:elementToken:appToken:lineOffset:]
- -[SCROBrailleClientXPC selectAllForToken:]
- -[SCROBrailleClientXPC setFocused:forToken:]
- -[SCROBrailleClientXPC setSelection:forToken:]
- -[SCROBrailleClientXPC unselectAllForToken:]
- -[SCROBrailleDisplayInput currentHIDCommand]
- -[SCROBrailleDisplayInput setCurrentHIDCommand:]
- -[SCROBrailleHandler handleBrailleDidPanLeft:elementToken:appToken:lineOffset:]
- -[SCROBrailleHandler handleBrailleDidPanRight:elementToken:appToken:lineOffset:]
- -[SCROBrailleHandlerXPC handleBrailleDidPanLeft:elementToken:appToken:lineOffset:]
- -[SCROBrailleHandlerXPC handleBrailleDidPanRight:elementToken:appToken:lineOffset:]
- -[SCROBrailleHandlerXPC selectAllForToken:]
- -[SCROBrailleHandlerXPC setFocused:forToken:]
- -[SCROBrailleHandlerXPC setSelection:forToken:]
- -[SCROBrailleHandlerXPC unselectAllForToken:]
- -[SCROBrailleUIApp lazyLoad]
- -[SCROBrailleUIFinderApp _openViewerForPlainText:]
- -[SCROBrailleUIFinderApp isViewerViewLoading]
- -[SCROBrailleUIFinderApp lazyLoad]
- -[SCROBrailleUIFinderApp setIsViewerViewLoading:]
- -[SCROMobileBrailleDisplayInputManager userDefaultsForModelIdentifier:]
- GCC_except_table1062
- GCC_except_table1064
- GCC_except_table1066
- GCC_except_table1068
- GCC_except_table1130
- GCC_except_table1158
- GCC_except_table1163
- GCC_except_table1167
- GCC_except_table1170
- GCC_except_table1172
- GCC_except_table1203
- GCC_except_table1210
- GCC_except_table126
- GCC_except_table130
- GCC_except_table1332
- GCC_except_table1537
- GCC_except_table1657
- GCC_except_table1796
- GCC_except_table1798
- GCC_except_table1806
- GCC_except_table1816
- GCC_except_table1900
- GCC_except_table1945
- GCC_except_table1949
- GCC_except_table2061
- GCC_except_table2082
- GCC_except_table2087
- GCC_except_table2093
- GCC_except_table2192
- GCC_except_table2379
- GCC_except_table2397
- GCC_except_table2513
- GCC_except_table2514
- GCC_except_table2515
- GCC_except_table2519
- GCC_except_table2524
- GCC_except_table2525
- GCC_except_table2526
- GCC_except_table2527
- GCC_except_table2528
- GCC_except_table2530
- GCC_except_table2531
- GCC_except_table2532
- GCC_except_table2536
- GCC_except_table2541
- GCC_except_table2543
- GCC_except_table2546
- GCC_except_table2890
- GCC_except_table2906
- GCC_except_table2925
- GCC_except_table2926
- GCC_except_table2927
- GCC_except_table2990
- GCC_except_table2992
- GCC_except_table2994
- GCC_except_table2995
- GCC_except_table2997
- GCC_except_table2999
- GCC_except_table438
- GCC_except_table449
- GCC_except_table481
- GCC_except_table482
- GCC_except_table502
- GCC_except_table513
- GCC_except_table515
- GCC_except_table536
- GCC_except_table539
- GCC_except_table540
- GCC_except_table543
- GCC_except_table553
- GCC_except_table573
- GCC_except_table575
- GCC_except_table576
- GCC_except_table584
- GCC_except_table586
- GCC_except_table592
- GCC_except_table606
- GCC_except_table607
- GCC_except_table609
- GCC_except_table611
- GCC_except_table615
- GCC_except_table616
- GCC_except_table618
- GCC_except_table62
- GCC_except_table622
- GCC_except_table640
- GCC_except_table644
- GCC_except_table824
- GCC_except_table865
- GCC_except_table867
- GCC_except_table998
- _OBJC_IVAR_$_SCROBrailleDisplayInput._currentHIDCommand
- _OBJC_IVAR_$_SCROBrailleUIFinderApp._isViewerViewLoading
- ___52-[SCROBrailleDisplayManager handleBrailleUIRequest:]_block_invoke_4
- ___82-[SCROBrailleHandlerXPC handleBrailleDidPanLeft:elementToken:appToken:lineOffset:]_block_invoke
- ___83-[SCROBrailleHandlerXPC handleBrailleDidPanRight:elementToken:appToken:lineOffset:]_block_invoke
- ___block_descriptor_56_e8_32s40s48w_e5_v8?0ls32l8w48l8s40l8
- ___block_descriptor_64_e8_32s40s48s56s_e41_v16?0"<SCROBrailleClientCallbacksXPC>"8ls32l8s40l8s48l8s56l8
- ___block_descriptor_72_e8_32s40s48s56s64s_e5_v8?0ls32l8s40l8s48l8s56l8s64l8
- ___isBrailleXPCOn_block_invoke
- _isBrailleXPCOn
- _isBrailleXPCOn.brailleXPCOn
- _isBrailleXPCOn.onceToken
CStrings:
+ "%@\n%@\n%@"
+ "%@#%@"
+ "%@%lu%lu%lu"
+ "%lu%lu%lu"
+ "/Library/Accessibility/ktoa_u_kwa_v7.dic"
+ "Braille UI Finder: Load %lu: background load finished, error %@"
+ "Braille UI Finder: Load %lu: background load started"
+ "Braille UI Finder: Load %lu: cancelled"
+ "Braille UI Finder: Load %lu: discarding result of cancelled load"
+ "Braille UI Finder: Load %lu: dispatching background load of .%@ file"
+ "Braille UI Finder: Load %lu: presenting result"
+ "Braille UI Finder: Load %lu: requesting completion on event queue"
+ "Braille UI: Failed to reopen PDF at page %lu"
+ "Braille UI: Finished reading PDF: %lu pages, text size %llu bytes, footprint %llu KB, %.3f s"
+ "Braille UI: Ignoring PDF outline because chapter %lu spans %lu pages"
+ "Braille UI: Ignoring PDF outline with %lu usable chapters for %lu pages"
+ "Braille UI: PDF text exceeds %llu bytes after page %lu/%lu"
+ "Braille UI: Plain text locations don't match braille, captioning first row only"
+ "Braille UI: Plain text locations out of order, captioning first row only"
+ "Braille UI: Read PDF page %lu/%lu: text size %llu bytes, footprint %llu KB"
+ "Braille UI: Reading PDF %@: pages %lu to %lu of %lu, file size %llu bytes, footprint %llu KB"
+ "Braille UI: Reflowed row %lu/%lu doesn't match braille at cell %lu, captioning first row only"
+ "Braille UI: Reflowed rows cover %lu of %lu braille cells, captioning first row only"
+ "Braille UI: Split PDF of %lu pages into %lu page ranges"
+ "Braille UI: Split PDF of %lu pages into %lu sections using its outline"
+ "BrailleDisplayModelIdentifierForAnalytics"
+ "PDFLastSection"
+ "SCROBraillePrintTextRowsAttribute"
+ "SCROCaptionAttribute"
+ "Title"
+ "VOTEventCommandBrailleTabularZoomIn"
+ "VOTEventCommandBrailleTabularZoomOut"
+ "\\p{Cf}"
+ "_isTabularCellRoute"
+ "_tabularCellCol"
+ "_tabularCellRow"
+ "action"
+ "block"
+ "finder.loading"
+ "finder.pdf.section.bottom.format"
+ "finder.pdf.section.chapter.format"
+ "finder.pdf.section.heading.format"
+ "finder.pdf.section.pages.format"
+ "finder.pdf.section.top.format"
+ "finder.pdf.sections.menu"
+ "pages=%lu-%lu"
+ "setTabularFocusRow requires XPC"
+ "setTabularZoomLevel ignoring out-of-range level"
+ "setTabularZoomLevel requires XPC"
+ "v16@?0@\"SCROBrailleUIFinderAppLoadResult\"8"
- "Braille_XPC"
- "NLS eReader Humanware"
- "SCROBrailleClient using Mach"
- "SCROBrailleClient using XPC"
- "SCROBrailleHandler using Mach"
- "SCROBrailleHandler using XPC"
- "com.apple.scrod.braille.driver.nls.ereader"
- "focused"
- "selection"
```
