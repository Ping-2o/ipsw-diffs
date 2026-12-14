## PassKitCore

> `/System/Library/PrivateFrameworks/PassKitCore.framework/PassKitCore`

```diff

-1696.2.9.0.0
-  __TEXT.__text: 0x91f5dc
-  __TEXT.__objc_methlist: 0x72a68
-  __TEXT.__const: 0x2d790
+1696.3.6.4.0
+  __TEXT.__text: 0x927a48
+  __TEXT.__objc_methlist: 0x72d90
+  __TEXT.__const: 0x2d780
   __TEXT.__swift5_typeref: 0x8da0
-  __TEXT.__cstring: 0x74218
+  __TEXT.__cstring: 0x7498f
   __TEXT.__constg_swiftt: 0x7588
   __TEXT.__swift5_reflstr: 0x664d
   __TEXT.__swift5_fieldmd: 0x7de0

   __TEXT.__swift5_proto: 0x13f0
   __TEXT.__swift5_types: 0x7f8
   __TEXT.__swift5_capture: 0x543c
-  __TEXT.__oslogstring: 0x3cc99
+  __TEXT.__oslogstring: 0x3cd8f
   __TEXT.__swift_as_entry: 0x198
   __TEXT.__swift_as_ret: 0x1c0
   __TEXT.__swift_as_cont: 0x3b4
   __TEXT.__swift5_mpenum: 0x140
   __TEXT.__swift5_protos: 0x68
   __TEXT.__swift5_types2: 0x4
-  __TEXT.__gcc_except_tab: 0x6ae8
-  __TEXT.__ustring: 0x1e6c
-  __TEXT.__unwind_info: 0x1fee8
+  __TEXT.__gcc_except_tab: 0x6bd0
+  __TEXT.__ustring: 0x1e76
+  __TEXT.__unwind_info: 0x20078
   __TEXT.__eh_frame: 0x8a08
   __TEXT.__objc_stubs: 0x0
   __TEXT.__auth_stubs: 0x0
   __TEXT.__objc_classname: 0x0
   __TEXT.__objc_methname: 0x0
   __TEXT.__objc_methtype: 0x0
-  __DATA_CONST.__const: 0x23898
+  __DATA_CONST.__const: 0x23aa0
   __DATA_CONST.__objc_classlist: 0x3e48
   __DATA_CONST.__objc_catlist: 0x110
   __DATA_CONST.__objc_protolist: 0x5d0
   __DATA_CONST.__objc_imageinfo: 0x8
-  __DATA_CONST.__objc_selrefs: 0x25408
+  __DATA_CONST.__objc_selrefs: 0x255b8
   __DATA_CONST.__objc_protorefs: 0x260
-  __DATA_CONST.__objc_superrefs: 0x3158
-  __DATA_CONST.__objc_arraydata: 0x2810
-  __DATA_CONST.__got: 0x53a0
-  __AUTH_CONST.__const: 0x27248
-  __AUTH_CONST.__cfstring: 0x7a540
-  __AUTH_CONST.__objc_const: 0xd07c0
-  __AUTH_CONST.__objc_arrayobj: 0xd20
-  __AUTH_CONST.__objc_intobj: 0x11d0
-  __AUTH_CONST.__objc_dictobj: 0x15b8
+  __DATA_CONST.__objc_superrefs: 0x3160
+  __DATA_CONST.__objc_arraydata: 0x2a78
+  __DATA_CONST.__got: 0x53a8
+  __AUTH_CONST.__const: 0x27288
+  __AUTH_CONST.__cfstring: 0x7b000
+  __AUTH_CONST.__objc_const: 0xd0a98
+  __AUTH_CONST.__objc_arrayobj: 0xd38
+  __AUTH_CONST.__objc_intobj: 0x11e8
+  __AUTH_CONST.__objc_dictobj: 0x1608
   __AUTH_CONST.__objc_doubleobj: 0x2b0
-  __AUTH_CONST.__auth_got: 0x3010
+  __AUTH_CONST.__auth_got: 0x3018
   __AUTH.__objc_data: 0x20b58
   __AUTH.__data: 0x59a8
   __AUTH.__thread_vars: 0x18
   __AUTH.__thread_bss: 0x8
-  __DATA.__objc_ivar: 0x7348
+  __DATA.__objc_ivar: 0x7388
   __DATA.__data: 0xa2b0
   __DATA.__bss: 0x26858
-  __DATA.__common: 0xc59
+  __DATA.__common: 0xc39
   __DATA_DIRTY.__objc_ivar: 0x1f58
   __DATA_DIRTY.__objc_data: 0x7940
   __DATA_DIRTY.__data: 0x188
-  __DATA_DIRTY.__bss: 0x1348
+  __DATA_DIRTY.__bss: 0x1390
   __DATA_DIRTY.__common: 0x30
   - /System/Library/Frameworks/Accelerate.framework/Accelerate
   - /System/Library/Frameworks/Accounts.framework/Accounts

   - /usr/lib/swift/libswift_StringProcessing.dylib
   - /usr/lib/swift/libswiftos.dylib
   - /usr/lib/swift/libswiftsimd.dylib
-  Functions: 55940
-  Symbols:   79209
-  CStrings:  21823
+  Functions: 56059
+  Symbols:   79368
+  CStrings:  21916
 
Symbols:
+ +[PKAnalyticsReporter(Attribution) reportCampaignIdentifier:eventType:referralSource:deepLinkType:productType:newToWalletUser:newToProductUser:]
+ +[PKAnalyticsReporter(Attribution) reportCampaignIdentifier:eventType:referralSource:deepLinkType:productType:newToWalletUser:newToProductUser:sessionIdentifier:]
+ +[PKAnalyticsReporter(Attribution) reportCashCampaignIdentifier:eventType:]
+ +[PKPaymentCommutePlanDetail nextBoundaryDateForPlans:]
+ +[PKTransitCommutePlan(Utilities) activationPromptForCommutePlan:pass:balanceModel:]
+ +[PKTransitCommutePlan(Utilities) dateStringForDate:field:]
+ +[PKTransitCommutePlan(Utilities) localizableStringsFromTickets:]
+ +[PKTransitCommutePlan(Utilities) routeStringFromDeparture:destination:bidirectional:]
+ +[PKTransitCommutePlan(Utilities) routeStringFromTicket:isReloadableTicketsPass:localizedStrings:]
+ +[PKTransitCommutePlan(Utilities) stationCodeFromTicket:stationType:localizedStrings:]
+ -[PKDataAccessor passLocalizedStringsForKeys:completion:]
+ -[PKFileDataAccessor passLocalizedStringsForKeys:completion:]
+ -[PKIssuerMessagingFlag expirationDate]
+ -[PKIssuerMessagingFlag setExpirationDate:]
+ -[PKObject localizedStrings:completion:]
+ -[PKPassLibrary addPendingCampaignAttribution:forPassUniqueIdentifier:]
+ -[PKPassLibrary campaignAttributionNewToStatusesWithCompletion:]
+ -[PKPassLibrary passLocalizedStringsForKeys:uniqueID:completion:]
+ -[PKPaymentCommutePlanDetail isActivatedValue]
+ -[PKPaymentCommutePlanDetail retirementDate]
+ -[PKPaymentCommutePlanDetail setIsActivatedValue:]
+ -[PKPaymentCommutePlanDetail setRetirementDate:]
+ -[PKPaymentCommutePlanDetail setTicketState:]
+ -[PKPaymentCommutePlanDetail ticketState]
+ -[PKPaymentCredential(PKPaymentCredentialSubclassAdditions) compare:withBackedUpDefaultPaymentPassSerialNumber:demoteNonStandardFlowCredentials:]
+ -[PKPaymentDefaultDataProvider _schedulePlanRedelivery:forPassUniqueIdentifier:]
+ -[PKPaymentService deleteUserNotificationReceiptForNotificationIdentifier:]
+ -[PKPaymentService insertUserNotificationReceiptForAccountIdentifier:deliveredDate:]
+ -[PKPaymentService(Identity) generateIdentityPrearmTrustKeyMaterialForDeviceID:completion:]
+ -[PKProvisioningAnalyticsSession _fetchCampaignAttributionNewToStatusesIfNeeded]
+ -[PKProvisioningAnalyticsSession _resolveCampaignAttributionNewToWalletUser]
+ -[PKProvisioningAnalyticsSession _setCampaignAttributionProvisionedPassUniqueIdentifier:onLocalDevice:]
+ -[PKProvisioningAnalyticsSession reportNCCCheck]
+ -[PKProvisioningAnalyticsSession setProvisionedPass:onLocalDevice:]
+ -[PKProvisioningAnalyticsSessionCampaignAttributionSubjectHandle reportNCCCheckWithState:]
+ -[PKProvisioningAnalyticsSessionStepReporter setProvisionedPass:onLocalDevice:]
+ -[PKProvisioningAnalyticsState campaignAttributionNewToProductUser]
+ -[PKProvisioningAnalyticsState campaignAttributionNewToWalletUser]
+ -[PKProvisioningAnalyticsState campaignAttributionReferralSource]
+ -[PKProvisioningAnalyticsState setCampaignAttributionNewToProductUser:]
+ -[PKProvisioningAnalyticsState setCampaignAttributionNewToWalletUser:]
+ -[PKRemoteDataAccessor passLocalizedStringsForKeys:completion:]
+ -[PKSpotlightBaseDocumentProcessor fieldMapForFieldBuckets:duplicateKeys:]
+ -[PKSpotlightBaseDocumentProcessor isDonatableValue:]
+ -[PKSpotlightBoardingPassDocumentProcessor barcodeLegFromLegs:departureAirportCode:arrivalAirportCode:]
+ -[PKSpotlightBoardingPassDocumentProcessor carrierCodeForPassFlightNumber:barcodeAttributes:]
+ -[PKSpotlightBoardingPassDocumentProcessor departureDateForPass:]
+ -[PKSpotlightBoardingPassDocumentProcessor extractAttributesFromBarcodeOfPass:departureAirportCode:arrivalAirportCode:]
+ -[PKSpotlightBoardingPassDocumentProcessor isWellFormedBarcodeLeg:]
+ -[PKSpotlightBoardingPassDocumentProcessor passengerNameFromBarcodeName:]
+ -[PKSpotlightBoardingPassDocumentProcessor processDocument:]
+ -[PKSpotlightBoardingPassDocumentProcessor seatDesignationFromBarcodeSeat:]
+ -[PKTicketDetails transitStatus]
+ -[PKTransitBalanceModel _canStillUseHybridPlan:]
+ -[PKTransitBalanceModel _hasActiveTicketWindowForCommutePlan:]
+ -[PKTransitBalanceModel _summaryForCommutePlans:isExpired:]
+ -[PKTransitBalanceModel _ticketForCommutePlan:]
+ -[PKTransitBalanceModel commutePlanDetailForTicket:]
+ -[PKTransitBalanceModel getDisplayableCommutePlanDetailsForPlans:title:value:subtitle:isExpired:]
+ -[PKTransitBalanceModel getDisplayableTicketDetailsForTitle:value:subtitle:isExpired:]
+ -[PKTransitBalanceModel hasRemainingCommutePlanContent]
+ -[PKTransitBalanceModel hasTicketContent]
+ -[PKTransitBalanceModel isRetiredTicket:]
+ -[PKTransitBalanceModel localizedStatusForTicket:]
+ -[PKTransitBalanceModel localizedTicketStrings]
+ -[PKTransitBalanceModel localizedTransitStatusForTicket:]
+ -[PKTransitBalanceModel pulledOutCommutePlanWithRemainingPlans:]
+ -[PKTransitBalanceModel remainingCommutePlans]
+ -[PKTransitBalanceModel setLocalizedTicketStrings:]
+ -[PKTransitBalanceModel shouldCollectPlan:withAction:]
+ -[PKTransitBalanceModel transitStatusForTicket:]
+ -[PKUserNotificationReceipt initWithNotificationIdentifier:notificationType:accountIdentifier:accountBaseURL:requiresReporting:]
+ -[PKUserNotificationReceipt notificationType]
+ -[PKUserNotificationReceipt requiresReporting]
+ -[PKUserNotificationReceipt setNotificationType:]
+ -[PKUserNotificationReceipt setRequiresReporting:]
+ GCC_except_table113
+ GCC_except_table127
+ GCC_except_table133
+ GCC_except_table163
+ GCC_except_table169
+ GCC_except_table171
+ GCC_except_table175
+ GCC_except_table206
+ GCC_except_table233
+ GCC_except_table262
+ GCC_except_table296
+ GCC_except_table299
+ GCC_except_table306
+ GCC_except_table308
+ GCC_except_table310
+ GCC_except_table323
+ GCC_except_table332
+ GCC_except_table334
+ GCC_except_table337
+ GCC_except_table344
+ GCC_except_table349
+ GCC_except_table373
+ GCC_except_table382
+ GCC_except_table386
+ GCC_except_table404
+ GCC_except_table425
+ GCC_except_table490
+ GCC_except_table495
+ GCC_except_table542
+ GCC_except_table546
+ GCC_except_table550
+ GCC_except_table565
+ GCC_except_table580
+ GCC_except_table583
+ GCC_except_table586
+ GCC_except_table589
+ GCC_except_table607
+ GCC_except_table702
+ GCC_except_table746
+ GCC_except_table754
+ GCC_except_table775
+ GCC_except_table895
+ _MDItemEventFlightDepartureDateTime
+ _OBJC_IVAR_$_PKIssuerMessagingFlag._expirationDate
+ _OBJC_IVAR_$_PKPaymentCommutePlanDetail._isActivatedValue
+ _OBJC_IVAR_$_PKPaymentCommutePlanDetail._retirementDate
+ _OBJC_IVAR_$_PKPaymentCommutePlanDetail._ticketState
+ _OBJC_IVAR_$_PKPaymentDefaultDataProvider._planBoundaryTimers
+ _OBJC_IVAR_$_PKProvisioningAnalyticsSession._campaignAttributionNewToStatuses
+ _OBJC_IVAR_$_PKProvisioningAnalyticsSession._campaignAttributionNewToStatusesGeneration
+ _OBJC_IVAR_$_PKProvisioningAnalyticsSession._campaignAttributionQueue
+ _OBJC_IVAR_$_PKProvisioningAnalyticsSession._didReportNCCCheck
+ _OBJC_IVAR_$_PKProvisioningAnalyticsSession._didRequestCampaignAttributionNewToStatuses
+ _OBJC_IVAR_$_PKProvisioningAnalyticsSession._didResolveCampaignAttributionNewToWalletUser
+ _OBJC_IVAR_$_PKProvisioningAnalyticsSession._pendingCardReadyToUsePassUniqueIdentifier
+ _OBJC_IVAR_$_PKProvisioningAnalyticsState._campaignAttributionNewToProductUser
+ _OBJC_IVAR_$_PKProvisioningAnalyticsState._campaignAttributionNewToWalletUser
+ _OBJC_IVAR_$_PKTicketDetails._transitStatus
+ _OBJC_IVAR_$_PKTransitBalanceModel._localizedTicketStrings
+ _OBJC_IVAR_$_PKTransitBalanceModel._pulledOutCommutePlan
+ _OBJC_IVAR_$_PKTransitBalanceModel._remainingCommutePlans
+ _OBJC_IVAR_$_PKUserNotificationReceipt._notificationType
+ _OBJC_IVAR_$_PKUserNotificationReceipt._requiresReporting
+ _PKAddPendingCampaignAttributionForPassUniqueIdentifier
+ _PKAnalyticsReportNewToCreditUserKey
+ _PKAnalyticsReportNewToDebitUserKey
+ _PKAnalyticsReportNewToTransitUserKey
+ _PKAnalyticsReportNewToWalletUserKey
+ _PKAnalyticsReporterAttributionAddLocalPendingCardReadyToUse
+ _PKAnalyticsReporterAttributionFetchNewToStatuses
+ _PKAnalyticsReporterAttributionSetLocalNewToStatusProvider
+ _PKAnalyticsReporterAttributionSetLocalPendingCardReadyToUseAddedHandler
+ _PKAnalyticsReporterAttributionSetPendingCardReadyToUse
+ _PKHowToUseWalletCapabilityStringHomeButton
+ _PKHowToUseWalletCapabilityStringSideButton
+ _PKISO23220_1_PhotoID_FamilyNameUnicode
+ _PKISO23220_1_PhotoID_GivenNameUnicode
+ _PKISO23220_1_PhotoID_IssuingAuthorityUnicode
+ _PKIssuerMessagingFlagExpirationDateFromRecord
+ _PKLocalizedTicketString
+ _PKPassUniqueIdentifiersWithPendingCampaignAttribution
+ _PKPendingCampaignAttributionCampaignIdentifierKey
+ _PKPendingCampaignAttributionForPassUniqueIdentifier
+ _PKPendingCampaignAttributionNewToProductUserKey
+ _PKPendingCampaignAttributionNewToWalletUserKey
+ _PKPendingCampaignAttributionProductTypeKey
+ _PKPendingCampaignAttributionQueue
+ _PKPendingCampaignAttributionReferralSourceKey
+ _PKPendingCampaignAttributionSessionIDKey
+ _PKPendingCampaignAttributions
+ _PKRemoveExpiredPendingCampaignAttributions
+ _PKRemovePendingCampaignAttributionForPassUniqueIdentifier
+ _PKRouteArrowBidirectional
+ _PKRouteArrowUnidirectional
+ _PKSetPendingCampaignAttributions
+ _PKURLActionRoutePeerPaymentSendOrRequest
+ _PKUnsetDisplayProperties
+ __PKCommutePlanExpiryString
+ __PKDictionaryByDeepMergingPrivateOverRoot
+ __PKFormatDateWithPassField
+ __PKOptionalJSONDictionaryAtURL
+ __Z19_PKGetPassWidthType6CGSizeS_
+ ___145-[PKPaymentCredential(PKPaymentCredentialSubclassAdditions) compare:withBackedUpDefaultPaymentPassSerialNumber:demoteNonStandardFlowCredentials:]_block_invoke
+ ___38-[PKProvisioningAnalyticsSession stop]_block_invoke
+ ___40-[PKObject localizedStrings:completion:]_block_invoke
+ ___40-[PKObject localizedStrings:completion:]_block_invoke_2
+ ___42-[PKProvisioningAnalyticsSession setPass:]_block_invoke
+ ___48-[PKFileDataAccessor passLocalizedStringForKey:]_block_invoke
+ ___48-[PKProvisioningAnalyticsSession reportNCCCheck]_block_invoke
+ ___52-[PKTransitCommutePlan updateWithCommutePlanDetail:]_block_invoke
+ ___57-[PKProvisioningAnalyticsSession resetForNewProductSetup]_block_invoke
+ ___61-[PKFileDataAccessor passLocalizedStringsForKeys:completion:]_block_invoke
+ ___62-[PKTransitBalanceModel _hasActiveTicketWindowForCommutePlan:]_block_invoke
+ ___64-[PKPassLibrary campaignAttributionNewToStatusesWithCompletion:]_block_invoke
+ ___65-[PKPassLibrary passLocalizedStringsForKeys:uniqueID:completion:]_block_invoke
+ ___67-[PKProvisioningAnalyticsSession setProvisionedPass:onLocalDevice:]_block_invoke
+ ___71-[PKPassLibrary addPendingCampaignAttribution:forPassUniqueIdentifier:]_block_invoke
+ ___73-[PKPaymentPassContent initWithDictionary:bundle:privateBundle:passType:]_block_invoke
+ ___73-[PKPaymentPassContent initWithDictionary:bundle:privateBundle:passType:]_block_invoke_2
+ ___75-[PKProvisioningAnalyticsSession setCampaignAttributionReferrerIdentifier:]_block_invoke
+ ___80-[PKPaymentDefaultDataProvider _schedulePlanRedelivery:forPassUniqueIdentifier:]_block_invoke
+ ___80-[PKPaymentDefaultDataProvider _schedulePlanRedelivery:forPassUniqueIdentifier:]_block_invoke_2
+ ___80-[PKPaymentDefaultDataProvider _schedulePlanRedelivery:forPassUniqueIdentifier:]_block_invoke_3
+ ___80-[PKProvisioningAnalyticsSession _fetchCampaignAttributionNewToStatusesIfNeeded]_block_invoke
+ ___80-[PKProvisioningAnalyticsSession reportProvisioningCompleteForReporter:success:]_block_invoke
+ ___83-[PKPaymentDefaultDataProvider plansForPaymentPassWithUniqueIdentifier:completion:]_block_invoke
+ ___91-[PKPaymentService(Identity) generateIdentityPrearmTrustKeyMaterialForDeviceID:completion:]_block_invoke
+ ___91-[PKProvisioningAnalyticsSession initWithEnvironment:intent:referralSource:archivedParent:]_block_invoke
+ ___95-[PKProvisioningAnalyticsSession reportProvisioningStepForReporter:step:success:error:context:]_block_invoke
+ ___PKAnalyticsReporterAttributionAddLocalPendingCardReadyToUse_block_invoke
+ ___PKAnalyticsReporterAttributionFetchNewToStatuses_block_invoke
+ ___PKAnalyticsReporterAttributionFetchNewToStatuses_block_invoke_2
+ ___PKAnalyticsReporterAttributionFetchNewToStatuses_block_invoke_3
+ ___PKAnalyticsReporterAttributionSendEvent_block_invoke
+ ___PKAnalyticsReporterAttributionSendEvent_block_invoke_2
+ ___PKAnalyticsReporterAttributionSendEvent_block_invoke_3
+ ___PKPendingCampaignAttributionQueue_block_invoke
+ ___PKRemoveExpiredPendingCampaignAttributions_block_invoke
+ ___PKSetDisplayProperties_block_invoke
+ ___PKSetDisplayProperties_block_invoke_2
+ ____PKDictionaryByDeepMergingPrivateOverRoot_block_invoke
+ ___block_descriptor_40_e8_32s_e21_16?0"PKPassField"8ls32l8
+ ___block_descriptor_40_e8_32s_e36_B16?0"PKPaymentCommutePlanDetail"8ls32l8
+ ___block_descriptor_48_e8_32s40bs_e65_v24?0"PKAuxiliaryCapabilityRequirementKeyMaterial"8"NSError"16ls40l8s32l8
+ ___block_descriptor_48_e8_32s40w_e17_v16?0"NSArray"8lw40l8s32l8
+ ___block_descriptor_48_e8_32s_e39_v32?0"NSString"8"NSDictionary"16^B24ls32l8
+ ___block_descriptor_48_e8_32w_e22_v16?0"NSDictionary"8lw32l8
+ ___swift_closure_destructor.42Tm
+ _malloc_type_calloc
- +[PKAnalyticsReporter(Attribution) reportCampaignIdentifier:eventType:referralSource:deepLinkType:productType:]
- +[PKPaymentHeroImageController cardArtSizeForWatchViewSize:]
- +[PKTransitBalanceModel shouldCollectPlan:withAction:]
- +[PKTransitCommutePlan(Utilities) routeStringFromTicket:isReloadableTicketsPass:]
- +[PKTransitCommutePlan(Utilities) stationCodeFromTicket:stationType:]
- -[PKFileDataAccessor _passLocalizedStringForKey:preferredLanguages:]
- -[PKObject localizedString:]
- -[PKPaymentHeroImageController cardArtSizeForSize:]
- -[PKPaymentHeroImageController setWatchSize:]
- -[PKPaymentHeroImageController watchSize]
- -[PKProvisioningAnalyticsSessionStepReporter setProvisionedPass:]
- -[PKTicketStationDetails boardingZone]
- -[PKTicketStationDetails platformBoardingPosition]
- -[PKTicketStationDetails platform]
- -[PKTransitBalanceModel getDisplayableCommutePlanDetailsForTitle:value:subtitle:isExpired:]
- -[PKUserNotificationReceipt initWithNotificationIdentifier:accountIdentifier:accountBaseURL:]
- GCC_except_table103
- GCC_except_table122
- GCC_except_table128
- GCC_except_table164
- GCC_except_table170
- GCC_except_table198
- GCC_except_table231
- GCC_except_table254
- GCC_except_table298
- GCC_except_table300
- GCC_except_table302
- GCC_except_table315
- GCC_except_table324
- GCC_except_table326
- GCC_except_table329
- GCC_except_table336
- GCC_except_table341
- GCC_except_table374
- GCC_except_table378
- GCC_except_table396
- GCC_except_table412
- GCC_except_table479
- GCC_except_table487
- GCC_except_table538
- GCC_except_table544
- GCC_except_table547
- GCC_except_table548
- GCC_except_table557
- GCC_except_table572
- GCC_except_table575
- GCC_except_table578
- GCC_except_table581
- GCC_except_table599
- GCC_except_table697
- GCC_except_table741
- GCC_except_table749
- GCC_except_table773
- GCC_except_table893
- GCC_except_table99
- _MDItemEventFlightBoardingDateTime
- _OBJC_IVAR_$_PKPaymentHeroImageController._watchSize
- _OBJC_IVAR_$_PKTicketStationDetails._boardingZone
- _OBJC_IVAR_$_PKTicketStationDetails._platform
- _OBJC_IVAR_$_PKTicketStationDetails._platformBoardingPosition
- __OBJC_$_CLASS_METHODS_PKTransitBalanceModel
- __PKFormatCommutePlanDate
- __PKNormalizedLanguageIdentifier
- __Z19_PKGetPassWidthType6CGSize
- ___112-[PKPaymentCredential(PKPaymentCredentialSubclassAdditions) compare:withBackedUpDefaultPaymentPassSerialNumber:]_block_invoke
- ___displayPropertiesSet
CStrings:
+ "-[PKPassLibrary %@]: no extended interface; cardReadyToUse won't be reported for %@"
+ "B16@?0@\"PKPaymentCommutePlanDetail\"8"
+ "COMMUTE_PLAN_COUNT_BASED_NUMBER_OF_RIDES_CROSSINGS"
+ "COMMUTE_PLAN_COUNT_BASED_NUMBER_OF_RIDES_EXCURSIONS"
+ "COMMUTE_PLAN_COUNT_BASED_NUMBER_OF_RIDES_JOURNEYS"
+ "Delegated payment request must not specify a merchant identifier"
+ "Failed to write pending campaign attributions"
+ "HomeButton"
+ "IsVirtualDevice"
+ "PKFieldUnitTypeNone, PKFieldUnitTypeDefault, PKFieldUnitTypeRides, PKFieldUnitTypeTickets, PKFieldUnitTypeLoyaltyPoints, PKFieldUnitTypeCrossings, PKFieldUnitTypeJourneys, PKFieldUnitTypeExcursions"
+ "PKPaymentRequest merchantIdentifier must not be set when isDelegatedRequest is true"
+ "PKPendingCampaignAttributions"
+ "Pending campaign attribution already exists for %@"
+ "SideButton"
+ "TICKET_STATUS_ACTIVE"
+ "TICKET_STATUS_PENDING"
+ "TICKET_STATUS_SUSPENDED"
+ "TICKET_TRANSIT_STATUS_CANCELLED"
+ "TICKET_TRANSIT_STATUS_DELAYED"
+ "TICKET_TRANSIT_STATUS_ON_TIME"
+ "^([A-Z]{2,3}|[A-Z][0-9]|[0-9][A-Z]) ?[0-9]{1,4}[A-Z]?$"
+ "^0*([1-9][0-9]{0,2}[A-Z])$"
+ "^[0-9]{1,4}$"
+ "^[A-Z0-9]{2,3}$"
+ "^[A-Z]{3}$"
+ "addMoneySuccess"
+ "appleAccount"
+ "arrival terminal"
+ "arrival_gate"
+ "arrival_terminal"
+ "arrivalterminal"
+ "boarding gate"
+ "boarding-gate"
+ "boarding_gate"
+ "boardinggate"
+ "booking"
+ "booking_reference"
+ "bookingreference"
+ "campaignAttributionNewToProductUser"
+ "campaignAttributionNewToWalletUser"
+ "cardHomeButtonTouchID"
+ "cardReadyToUse"
+ "cardSideButtonTouchID"
+ "com.apple.passkit.attribution.teardown"
+ "com.apple.passkit.pendingcampaignattribution"
+ "com.apple.passkit.provisioninganalytics.attribution"
+ "companionPreArmTrust"
+ "conf #"
+ "conf#"
+ "confirmation number"
+ "confirmationcode"
+ "confirmationnumber"
+ "confnum"
+ "countRemaining"
+ "customer name"
+ "departingterminal"
+ "departure terminal"
+ "departure_gate"
+ "departure_terminal"
+ "departureterminal"
+ "destination gate"
+ "destination terminal"
+ "destinationgate"
+ "destinationterminal"
+ "dot.list.bullet.page"
+ "flight #"
+ "flight no"
+ "flight no."
+ "flight_number"
+ "flightnb"
+ "flightno"
+ "gate number"
+ "gate_number"
+ "isActivatedValue"
+ "name of passenger"
+ "nccCheck"
+ "newToCreditUser"
+ "newToDebitUser"
+ "newToProductUser"
+ "newToTransitUser"
+ "newToWalletUser"
+ "passenger-name"
+ "passenger_name"
+ "record locator"
+ "record_locator"
+ "recordlocator"
+ "requestMoneySuccess"
+ "requiresReporting"
+ "requiresReporting: %@; "
+ "reservation"
+ "reservation number"
+ "retirementDate"
+ "seat no"
+ "seat no."
+ "seat_number"
+ "seatno"
+ "sendMoneySuccess"
+ "startAddMoney"
+ "startRequestMoney"
+ "startSendMoney"
+ "startSendOrRequestMoney"
+ "ticketState"
+ "traveler"
+ "traveler name"
+ "travelername"
+ "v24@?0@\"PKAuxiliaryCapabilityRequirementKeyMaterial\"8@\"NSError\"16"
+ "\u2068%@\u2069"
- "\r"
- "PKFieldUnitTypeNone, PKFieldUnitTypeDefault, PKFieldUnitTypeRides, PKFieldUnitTypeTickets, PKFieldUnitTypeLoyaltyPoints"
- "TapToProvisionRefresh"
- "boarding"
- "boarding time"
- "boardingZone: %@; "
- "boardingtime"
- "boards"
- "cardTouchID"
- "platform"
- "platform: %@; "
- "platformBoardingPosition"
- "platformBoardingPosition: %@; "
- "text.rectangle.page"
```
