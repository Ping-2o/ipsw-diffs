## 🔑 Entitlements

### filesystem

### AAUIViewService

> `/Applications/AAUIViewService.app/AAUIViewService`

```diff

 	</dict>
 	<key>com.apple.bluetooth.system</key>
 	<true/>
+	<key>com.apple.cdp.followup</key>
+	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
 	<key>com.apple.developer.associated-domains</key>
 	<array/>
 	<key>com.apple.keystore.device</key>

```
### AMSEngagementViewService

> `/Applications/AMSEngagementViewService.app/AMSEngagementViewService`

```diff

 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.fairplay.FPDI</key>
+	<dict>
+		<key>capabilities</key>
+		<array>
+			<integer>4014732562</integer>
+		</array>
+		<key>client-identifier</key>
+		<string>com.apple.AMSEngagementViewService</string>
+	</dict>
 	<key>com.apple.private.fpsd.client</key>
 	<true/>
 	<key>com.apple.private.ids.phone-number-authentication</key>

 		<string>com.apple.AppleMediaServicesUI.engagement.notifications</string>
 		<string>com.apple.AppleMediaServicesUI.engagement.notifications.macOS</string>
 	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
+	<array>
+		<string>/Library/Caches/com.apple.AppleMediaServices/</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.AppleMediaServicesUIDynamicService</string>

 		<string>com.apple.appstorecomponentsd.xpc</string>
 		<string>com.apple.askpermissiond</string>
 		<string>com.apple.coreidvd.docUpload.xpc</string>
+		<string>com.apple.fairplaydeviceidentityd</string>
 		<string>com.apple.identityservicesd.embedded.auth</string>
 		<string>com.apple.itunescloud.music-subscription-status-service</string>
 		<string>com.apple.mobileactivationd</string>

```
### AVKitRoutingService

> `/Applications/AVKitRoutingService.app/AVKitRoutingService`

```diff

 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.mediaexperience.suppressrecordingstatetosystemstatus</key>
 	<true/>
 	<key>com.apple.private.mediaexperience.useindependentinputaudioresourcesession</key>

```
### AXUIViewService

> `/Applications/AXUIViewService.app/AXUIViewService`

```diff

 		<string>com.apple.VoiceOverTouch.activities</string>
 		<string>com.apple.ZoomTouch</string>
 		<string>com.apple.keyboard.ContinuousPath</string>
+		<string>com.apple.Preferences</string>
 	</array>
 	<key>com.apple.springboard.activateRemoteAlert</key>
 	<true/>

```
### AirDropUI

> `/Applications/AirDropUI.app/AirDropUI`

```diff

 	<true/>
 	<key>com.apple.private.activitykit.unboundedActivityRequester</key>
 	<true/>
+	<key>com.apple.private.airdrop.client</key>
+	<true/>
+	<key>com.apple.private.airdrop.settings</key>
+	<true/>
 	<key>com.apple.private.biome.writer</key>
 	<array>
 		<string>SensitiveContentAnalysis.ContentInteractionFlow</string>

 	<true/>
 	<key>com.apple.private.imcore.imagent</key>
 	<true/>
+	<key>com.apple.private.menubar.hide-live-activity-settings</key>
+	<true/>
 	<key>com.apple.private.messages.collaboration-initiate-send</key>
 	<true/>
+	<key>com.apple.private.network.socket-delegate</key>
+	<true/>
 	<key>com.apple.private.screentime-communication</key>
 	<true/>
 	<key>com.apple.private.security.restricted-application-groups</key>

```
### AppDistributionLaunchAngel

> `/Applications/AppDistributionLaunchAngel.app/AppDistributionLaunchAngel`

```diff

 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.enforce-checked-pointer-arithmetic-overflow</key>
+	<true/>
 	<key>com.apple.security.hardened-process.dyld-ro</key>
 	<true/>
-	<key>com.apple.security.hardened-process.enhanced-security-version</key>
-	<integer>1</integer>
+	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
+	<string>2</string>
 	<key>com.apple.security.hardened-process.hardened-heap</key>
 	<true/>
 	<key>com.apple.security.hardened-process.platform-restrictions</key>

```
### AppleIDSetupUIService

> `/Applications/AppleIDSetupUIService.app/AppleIDSetupUIService`

```diff

 	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
+	<key>com.apple.cdp.walrus</key>
+	<true/>
 	<key>com.apple.coreidvd.digital-presentment.firstpartyclient</key>
 	<true/>
 	<key>com.apple.developer.device-information.user-assigned-device-name</key>

```
### AskPermissionUI

> `/Applications/AskPermissionUI.app/AskPermissionUI`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>adi-client</key>
+	<string>409835401</string>
 	<key>application-identifier</key>
 	<string>com.apple.AskPermissionUI</string>
 	<key>com.apple.UIKit.vends-view-services</key>

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.adid</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.private.security.container-required</key>
 	<true/>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.adid</string>
 		<string>com.apple.askpermissiond</string>
 		<string>com.apple.cdp.daemon</string>
+		<string>com.apple.fairplayd.versioned</string>
 		<string>com.apple.hsa-authentication-server</string>
 		<string>com.apple.identityservicesd.embedded.auth</string>
+		<string>com.apple.mobileactivationd</string>
 		<string>com.apple.xpc.amsengagementd</string>
 	</array>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>IOMobileFramebufferUserClient</string>
 	</array>
+	<key>fairplay-client</key>
+	<string>1445028844</string>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>apple</string>

```
### AuthKitUIService

> `/Applications/AuthKitUIService.app/AuthKitUIService`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.AuthKitUIService</string>
+	<key>com.apple.QuartzCore.secure-mode</key>
+	<true/>
 	<key>com.apple.UIKit.vends-view-services</key>
 	<true/>
 	<key>com.apple.accounts.idms.fullaccess</key>

 	<true/>
 	<key>com.apple.authkit.client.owner</key>
 	<true/>
+	<key>com.apple.authkit.writer.internal</key>
+	<true/>
+	<key>com.apple.cdp.statemachine</key>
+	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
+	<key>com.apple.cdp.walrus</key>
+	<true/>
 	<key>com.apple.coretelephony.Identity.get</key>
 	<true/>
 	<key>com.apple.developer.associated-domains</key>
 	<array/>
+	<key>com.apple.icloud.findmydeviced.access</key>
+	<true/>
+	<key>com.apple.idle-timer-services</key>
+	<true/>
 	<key>com.apple.keystore.device</key>
 	<true/>
 	<key>com.apple.managedconfiguration.profiled-access</key>

 	<true/>
 	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
 	<array>
+		<string>ProvisioningUniqueDeviceID</string>
 		<string>SerialNumber</string>
 		<string>UniqueDeviceID</string>
 	</array>

 		<string>com.apple.ak.authorizationservices.xpc</string>
 		<string>com.apple.PineBoardServices</string>
 		<string>com.apple.aa.identity.xpc</string>
+		<string>com.apple.telephonyutilities.callservicesdaemon.callstatecontroller</string>
+		<string>com.apple.telephonyutilities.callservicesdaemon.callcapabilities</string>
+		<string>com.apple.icloud.findmydeviced</string>
 	</array>
 	<key>com.apple.springboard.activateRemoteAlert</key>
 	<true/>

 	<true/>
 	<key>com.apple.springboard.openurlinbackground</key>
 	<true/>
+	<key>com.apple.telephonyutilities.callservicesd</key>
+	<array>
+		<string>access-calls</string>
+	</array>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>apple</string>

```
### CarPlaySettings

> `/Applications/CarPlaySettings.app/CarPlaySettings`

```diff

 	<true/>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
+	<key>com.apple.generativeexperiences.availabilityService</key>
+	<true/>
+	<key>com.apple.managedconfiguration.profiled-access</key>
+	<true/>
+	<key>com.apple.managedconfiguration.profiled.profile-list-read</key>
+	<true/>
 	<key>com.apple.private.CarAssetUtils.variants</key>
 	<true/>
 	<key>com.apple.private.CarPlayServices.icon-layout</key>

 	<array>
 		<string>/private/var/mobile/Library/CarPlay/</string>
 	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/com.apple.ManagedSettings/EffectiveSettings.plist</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.caraccessoryframework.applinks</string>

 		<string>com.apple.donotdisturb.service</string>
 		<string>com.apple.donotdisturb.service.non-launching</string>
 		<string>com.apple.aa.identity.xpc</string>
+		<string>com.apple.managedconfiguration.profiled</string>
+		<string>com.apple.managedconfiguration.profiled.public</string>
+	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>.GlobalPreferences</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

 		<string>com.apple.Accessibility</string>
 		<string>com.apple.SoundDetection</string>
 	</array>
+	<key>com.apple.security.system-groups</key>
+	<array>
+		<string>systemgroup.com.apple.configurationprofiles</string>
+	</array>
+	<key>com.apple.security.temporary-exception.shared-preference.read-write</key>
+	<array>
+		<string>com.apple.systemsettings.extensions</string>
+	</array>
 </dict>
 </plist>
 

```
### ClarityPhotos

> `/Applications/ClarityPhotos.app/ClarityPhotos`

```diff

 	<array>
 		<string>kTCCServicePhotos</string>
 	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
+	<array>
+		<string>/Media/PhotoData/Caches/</string>
+		<string>/Media/PhotoData/PhotoCloudSharingData/</string>
+	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
 		<string>com.apple.ClarityUI.Photos</string>

```
### ClockAngel

> `/Applications/ClockAngel.app/ClockAngel`

```diff

 	<true/>
 	<key>com.apple.private.alarmkit.alarmManager</key>
 	<true/>
+	<key>com.apple.private.menubar.allow-scene-override-associated-apps</key>
+	<true/>
 	<key>com.apple.private.mobiletimerd</key>
 	<true/>
 	<key>com.apple.private.sessionkit.custom-platter-target</key>

```
### CompanionSetup

> `/Applications/CompanionSetup.app/CompanionSetup`

```diff

 	<true/>
 	<key>com.apple.bluetooth.discovery</key>
 	<dict>
+		<key>AddUser</key>
+		<dict>
+			<key>bleRSSIThresholdHint</key>
+			<integer>-41</integer>
+			<key>denyProductList</key>
+			<array>
+				<string>iPad7,11</string>
+				<string>iPad7,12</string>
+				<string>iPhone11,2</string>
+				<string>iPhone11,4</string>
+				<string>iPhone11,6</string>
+				<string>iPhone11,8</string>
+			</array>
+			<key>discoveryTypes</key>
+			<array>
+				<string>AddUser</string>
+			</array>
+			<key>sceneIdentifier</key>
+			<string>addUser</string>
+			<key>screenLocked</key>
+			<true/>
+			<key>setupDone</key>
+			<true/>
+			<key>systemUnlocked</key>
+			<true/>
+		</dict>
 		<key>MainSetup</key>
 		<dict>
 			<key>bleRSSIThresholdHint</key>
 			<integer>-48</integer>
 			<key>companionSetupFilters</key>
 			<array>
+				<dict>
+					<key>model</key>
+					<integer>3</integer>
+					<key>rssi</key>
+					<integer>-46</integer>
+				</dict>
+				<dict>
+					<key>model</key>
+					<integer>4</integer>
+					<key>rssi</key>
+					<integer>-46</integer>
+				</dict>
+				<dict>
+					<key>model</key>
+					<integer>5</integer>
+					<key>rssi</key>
+					<integer>-46</integer>
+				</dict>
+				<dict>
+					<key>model</key>
+					<integer>10</integer>
+					<key>rssi</key>
+					<integer>-41</integer>
+				</dict>
+				<dict>
+					<key>model</key>
+					<integer>11</integer>
+					<key>rssi</key>
+					<integer>-41</integer>
+				</dict>
 				<dict>
 					<key>rssi</key>
 					<integer>-45</integer>

 	<true/>
 	<key>com.apple.chronoservices</key>
 	<true/>
+	<key>com.apple.corespeech.uitrainingservice</key>
+	<true/>
 	<key>com.apple.developer.device-information.user-assigned-device-name</key>
 	<true/>
 	<key>com.apple.developer.driverkit.userclient-access</key>

 		<string>com.apple.MobileAsset.SharingDeviceAssets</string>
 		<string>com.apple.MobileAsset.SoftwareUpdate</string>
 		<string>com.apple.MobileAsset.SoftwareUpdateDocumentation</string>
+		<string>com.apple.MobileAsset.UAF.Siri.TextToSpeech</string>
 		<string>com.apple.MobileAsset.VoiceTriggerAssetsTV</string>
 	</array>
 	<key>com.apple.private.assets.change-daemon-config</key>

 	<true/>
 	<key>com.apple.private.familycircle</key>
 	<true/>
+	<key>com.apple.private.feedback.drafting</key>
+	<true/>
 	<key>com.apple.private.game-center</key>
 	<array>
 		<string>Account</string>

 	<true/>
 	<key>com.apple.runningboard.terminateprocess</key>
 	<true/>
+	<key>com.apple.security.application-groups</key>
+	<array>
+		<string>group.companionsetup.diagnostics</string>
+	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/db/os_eligibility/eligibility.plist</string>

 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
 	<array>
+		<string>/Library/Caches/com.apple.homed/Snapshots/</string>
 		<string>/Library/com.apple.ManagedSettings/EffectiveSettings.plist</string>
 		<string>/Library/DuetExpertCenter/</string>
 	</array>

 		<string>com.apple.lsd.xpc</string>
 		<string>com.apple.managedconfiguration.profiled</string>
 		<string>com.apple.mobileactivationd</string>
+		<string>com.apple.mobileasset.autoasset</string>
 		<string>com.apple.nexus</string>
 		<string>com.apple.PairingManager</string>
 		<string>com.apple.private.corewifi-xpc</string>
+		<string>com.apple.proactive.DefaultWidgetSuggester</string>
 		<string>com.apple.ScreenTimeAgent.persistence</string>
 		<string>com.apple.ScreenTimeAgent.private</string>
 		<string>com.apple.security.octagon</string>
 		<string>com.apple.SharingServices</string>
 		<string>com.apple.siri.analytics.assistant</string>
+		<string>com.apple.siri.orchestration.capabilities</string>
+		<string>com.apple.siri.ssrvtuitrainingservice.xpc</string>
+		<string>com.apple.siri.uaf.service</string>
+		<string>com.apple.siri.uaf.subscription.service</string>
 		<string>com.apple.sucontrollerd</string>
 		<string>com.apple.systemstatus.activityattribution</string>
 		<string>com.apple.TextInput.user-directory-trader-server</string>

 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
 		<string>com.apple.Accessibility</string>
+		<string>com.apple.assistant.backedup</string>
 		<string>com.apple.CompanionSetupKit</string>
 		<string>com.apple.coreaudio</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.soft-mode</key>
+	<true/>
 	<key>com.apple.security.network.client</key>
 	<true/>
 	<key>com.apple.security.network.server</key>

 		<string>com.apple.passd.library</string>
 		<string>com.apple.passd.payment</string>
 		<string>com.apple.private.corewifi-xpc</string>
+		<string>com.apple.proactive.DefaultWidgetSuggester</string>
 		<string>com.apple.ScreenTimeAgent.persistence</string>
 		<string>com.apple.ScreenTimeAgent.private</string>
 		<string>com.apple.security.octagon</string>

 	<true/>
 	<key>com.apple.springboard.opensensitiveurl</key>
 	<true/>
+	<key>com.apple.springboard.private.action-button-events</key>
+	<true/>
 	<key>com.apple.springboard.private.capture-button-events</key>
 	<true/>
 	<key>com.apple.springboard.remote-alert</key>

 	<true/>
 	<key>com.apple.timed</key>
 	<true/>
+	<key>com.apple.wifi.eap-nearby-device-setup-config-copy</key>
+	<true/>
 	<key>com.apple.wifip2pd</key>
 	<true/>
 	<key>com.apple.wlan.authentication</key>

```
### DDActionsService

> `/Applications/DDActionsService.app/DDActionsService`

```diff

 	<true/>
 	<key>com.apple.QuartzCore.global-capture</key>
 	<true/>
+	<key>com.apple.TextUnderstanding.process</key>
+	<true/>
 	<key>com.apple.UIKit.vends-view-services</key>
 	<true/>
 	<key>com.apple.accounts.appleaccount.fullaccess</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.TextUnderstanding.process</string>
 		<string>com.apple.corerecents.recentsd</string>
 		<string>com.apple.intelligenceplatform.View</string>
 		<string>com.apple.appprotectiond.read</string>

```
### Diagnostics

> `/Applications/Diagnostics.app/Diagnostics`

```diff

 	<true/>
 	<key>com.apple.private.security.container-required</key>
 	<true/>
+	<key>com.apple.private.security.system-application</key>
+	<true/>
 	<key>com.apple.private.swc.system-app</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

 	<true/>
 	<key>com.apple.springboard.126E27E0-D025-4A46-B2F1-AF49D4E0B105</key>
 	<true/>
+	<key>com.apple.springboard.SystemUIScene</key>
+	<true/>
 	<key>com.apple.springboard.appbackgroundstyle</key>
 	<true/>
 	<key>com.apple.springboard.disallowControlCenter</key>

 	<true/>
 	<key>com.apple.springboard.opensensitiveurl</key>
 	<true/>
+	<key>com.apple.springboard.orientation-lock-service</key>
+	<true/>
 	<key>com.apple.springboard.private.59482219-3102-41D6-BD94-8956D5D52CB6</key>
 	<true/>
 	<key>com.apple.springboard.private.9403EBFD-90B8-4676-84BF-9F38143337E3</key>

```
### Diagnostic-8264

> `/Applications/DiagnosticsService.app/PlugIns/Diagnostic-8264.appex/Diagnostic-8264`

```diff

 	<true/>
 	<key>com.apple.gasgauge.user-access-device</key>
 	<true/>
+	<key>com.apple.mobileactivationd.device-identifiers</key>
+	<true/>
+	<key>com.apple.mobileactivationd.spi</key>
+	<true/>
 	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
 	<array>
 		<string>SerialNumber</string>

 	<true/>
 	<key>com.apple.rootless.volume.iSCPreboot</key>
 	<true/>
+	<key>com.apple.security.attestation.access</key>
+	<true/>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/MobileSoftwareUpdate/MobileAsset/AssetsV2/</string>

 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.corerepair</string>
+		<string>com.apple.mobileactivationd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### Diagnostic-8357

> `/Applications/DiagnosticsService.app/PlugIns/Diagnostic-8357.appex/Diagnostic-8357`

```diff

 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.diagnostic-intelligence</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.client-identifier</key>
 	<string>com.apple.DiagnosticsService.Diagnostic-8357</string>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>

 	<array>
 		<string>/private/var/mobile/Library/Logs/AppleSupport/</string>
 		<string>/private/var/logs/AppleSupport/</string>
+		<string>/private/var/mobile/Library/Logs/CrashReporter/</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.biome.access.user</string>
+		<string>com.apple.diagnosticservicesd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### SystemReport

> `/Applications/DiagnosticsService.app/PlugIns/SystemReport.appex/SystemReport`

```diff

 	<true/>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
+		<string>/private/var/hardware/hinge/</string>
 		<string>/private/var/hardware/FactoryData/</string>
 		<string>/private/preboot/</string>
 		<string>/private/var/mobile/Library/Logs/AppleSupport/</string>

```
### DockFolderViewService

> `/Applications/DockFolderViewService.app/DockFolderViewService`

```diff

 	<string>com.apple.DocumentManagerUICore.RecentsAvocado</string>
 	<key>com.apple.private.corespotlight.search.internal</key>
 	<true/>
+	<key>com.apple.private.diskarbitrationd.access</key>
+	<true/>
 	<key>com.apple.private.librarian.unrestricted-container-access</key>
 	<true/>
 	<key>com.apple.private.pluginkit.persona</key>

 		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.CoreServices.coreservicesd</string>
+		<string>com.apple.FSEvents</string>
+		<string>com.apple.DiskArbitration.diskarbitrationd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### EventViewService

> `/Applications/EventViewService.app/EventViewService`

```diff

 	<true/>
 	<key>com.apple.private.shazamevents.effective_bundle</key>
 	<true/>
+	<key>com.apple.private.sportskit.client</key>
+	<true/>
 	<key>com.apple.private.swc.system-app</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

 		<string>com.apple.itunescloud.remote-request-execution-service</string>
 		<string>com.apple.private.corewifi-xpc</string>
 		<string>com.apple.appprotectiond.read</string>
+		<string>com.apple.sportsd.xpc</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### Family

> `/Applications/Family.app/Family`

```diff

 	<true/>
 	<key>com.apple.authkit.client.private</key>
 	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
 	<key>com.apple.coreduetd.allow</key>
 	<true/>
 	<key>com.apple.coreduetd.context</key>

```
### FamilyOutOfProcessUIExtension

> `/Applications/FamilyExtensionHost.app/Extensions/FamilyOutOfProcessUIExtension.appex/FamilyOutOfProcessUIExtension`

```diff

 	<true/>
 	<key>com.apple.private.screen-time</key>
 	<true/>
+	<key>com.apple.private.screen-time-settings</key>
+	<true/>
 	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
 	<true/>
 	<key>com.apple.security.app-sandbox</key>

 		<string>com.apple.familycircle.agent</string>
 		<string>com.apple.ScreenTimeAgent.Contacts</string>
 		<string>com.apple.accessibility.AXSpringBoardServer</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

 		<string>com.apple.family.ageRange.xpc</string>
 		<string>com.apple.ScreenTimeAgent.Contacts</string>
 		<string>com.apple.accessibility.AXSpringBoardServer</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 	</array>
 	<key>com.apple.security.temporary-exception.sbpl</key>
 	<array>

```
### Feedback Assistant iOS

> `/Applications/Feedback Assistant iOS.app/Feedback Assistant iOS`

```diff

 	<true/>
 	<key>com.apple.ProactiveSummarization.summarization</key>
 	<true/>
+	<key>com.apple.appprotectiond.guard.access</key>
+	<true/>
+	<key>com.apple.appprotectiond.read.access</key>
+	<true/>
+	<key>com.apple.appprotectiond.write.access</key>
+	<true/>
 	<key>com.apple.authkit.client.internal</key>
 	<true/>
 	<key>com.apple.developer.associated-domains</key>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/db/com.apple.countryd/</string>
+		<string>/AppleInternal/Library/Application Support/com.apple.feedback/</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
 	<array>

 		<string>com.apple.diagnosticextensionsd.session</string>
 		<string>com.apple.cdp.daemon</string>
 		<string>com.apple.mobile.keybagd.xpc</string>
+		<string>com.apple.appprotectiond.read</string>
+		<string>com.apple.appprotectiond.write</string>
+		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.feedbackd.xpc</string>
 		<string>com.apple.extensionkitservice</string>
 		<string>com.apple.feedbackd.centralized-feedback</string>

```
### FinanceUIService

> `/Applications/FinanceUIService.app/FinanceUIService`

```diff

 	<array>
 		<string>com.apple.FinanceKit</string>
 	</array>
+	<key>com.apple.springboard.openurlinbackground</key>
+	<true/>
 	<key>com.apple.trial.client</key>
 	<array>
 		<string>FINANCE_ORDER_EXTRACTION</string>

```
### GameCenterUIService

> `/Applications/GameCenterUIService.app/GameCenterUIService`

```diff

 	<array>
 		<string>com.apple.gamecenter.GameCenterUIService.GameCenterMessageExtension</string>
 	</array>
+	<key>com.apple.private.screen-time-settings</key>
+	<true/>
 	<key>com.apple.private.security.container-required</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

 		<string>com.apple.mobile.keybagd.xpc</string>
 		<string>com.apple.appstorecomponentsd.xpc</string>
 		<string>com.apple.GameOverlayUI</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### HDSViewService

> `/Applications/HDSViewService.app/HDSViewService`

```diff

 	<true/>
 	<key>com.apple.coreduetd.context</key>
 	<true/>
+	<key>com.apple.corespeech.uitrainingservice</key>
+	<true/>
 	<key>com.apple.developer.homekit</key>
 	<true/>
 	<key>com.apple.developer.homekit.background-mode</key>

 	<true/>
 	<key>com.apple.private.applemediaservices.multiuser</key>
 	<true/>
+	<key>com.apple.private.application-service-browse</key>
+	<true/>
 	<key>com.apple.private.assets.accessible-asset-types</key>
 	<array>
 		<string>com.apple.MobileAsset.BridgeAssets</string>

 		<string>com.apple.MobileAsset.VoiceTriggerHSAssets</string>
 		<string>com.apple.MobileAsset.VoiceTriggerAssetsIPad</string>
 		<string>com.apple.MobileAsset.VoiceTriggerHSAssetsIPad</string>
+		<string>com.apple.MobileAsset.UAF.Siri.TextToSpeech</string>
 	</array>
 	<key>com.apple.private.attribution.implicitly-assumed-identity</key>
 	<dict>

 		<string>com.apple.lsd.xpc</string>
 		<string>com.apple.managedconfiguration.profiled</string>
 		<string>com.apple.mobile.keybagd.xpc</string>
+		<string>com.apple.mobileactivationd</string>
 		<string>com.apple.nfcd.hwmanager</string>
 		<string>com.apple.PairingManager</string>
 		<string>com.apple.passd.account</string>

 		<string>com.apple.sharingd.b332setup</string>
 		<string>com.apple.sharingd</string>
 		<string>com.apple.SharingServices</string>
+		<string>com.apple.siri.ssrvtuitrainingservice.xpc</string>
 		<string>com.apple.soundboardservices.server</string>
 		<string>com.apple.symptom_analytics</string>
 		<string>com.apple.telephonyutilities.callservicesdaemon.callstatecontroller</string>

 		<string>com.apple.wifi.manager</string>
 		<string>com.apple.wirelessproxd</string>
 		<string>com.apple.xpc.amsaccountsd</string>
+		<string>com.apple.siri.uaf.service</string>
+		<string>com.apple.siri.uaf.subscription.service</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
-		<string>com.apple.assistant.backedup</string>
 		<string>com.apple.coreaudio</string>
+		<string>com.apple.MobileStoreDemo.test</string>
 		<string>com.apple.TouchRemote</string>
 		<string>com.apple.siri.textinput</string>
 	</array>

 		<string>com.apple.TelephonyUtilities</string>
 		<string>com.apple.AppleMediaServices</string>
 		<string>com.apple.AppleMediaServices.notbackedup</string>
+		<string>com.apple.assistant.backedup</string>
 	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>

```
### HeadphoneProxService

> `/Applications/HeadphoneProxService.app/HeadphoneProxService`

```diff

 	<true/>
 	<key>com.apple.coreaudio.register-internal-aus</key>
 	<true/>
+	<key>com.apple.corespeech.uitrainingservice</key>
+	<true/>
 	<key>com.apple.developer.icloud-container-environment</key>
 	<string>Production</string>
 	<key>com.apple.developer.icloud-container-identifiers</key>

```
### HomeControlService

> `/Applications/HomeControlService.app/HomeControlService`

```diff

 	<true/>
 	<key>com.apple.developer.homekit.background-mode</key>
 	<true/>
+	<key>com.apple.developer.icloud-container-identifiers</key>
+	<array/>
+	<key>com.apple.developer.icloud-services</key>
+	<array>
+		<string>CloudKit</string>
+	</array>
+	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
+	<string>com.apple.Home</string>
 	<key>com.apple.dropin</key>
 	<true/>
 	<key>com.apple.dropin.audiomanagement</key>

 	<array>
 		<string>com.apple.SoundScapesViewServices.ViewService</string>
 	</array>
+	<key>com.apple.findmy.findmylocate.settings</key>
+	<true/>
 	<key>com.apple.homekit.private-spi-access</key>
 	<true/>
 	<key>com.apple.idle-timer-services</key>

 		<string>HomeKitClientActionSet</string>
 		<string>HomeKitClientMediaAccessoryControl</string>
 	</array>
+	<key>com.apple.private.cloudkit.serviceNameForContainerMap</key>
+	<dict>
+		<key>com.apple.homeapp.config</key>
+		<string>com.apple.homekit</string>
+		<key>com.apple.homekit.camera.clips</key>
+		<string>com.apple.homekit</string>
+		<key>com.apple.homekit.events</key>
+		<string>com.apple.homekit</string>
+	</dict>
+	<key>com.apple.private.cloudkit.setEnvironment</key>
+	<true/>
+	<key>com.apple.private.cloudkit.spi</key>
+	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
 	<key>com.apple.private.corespotlight.internal</key>
 	<true/>
+	<key>com.apple.private.home.extension-host</key>
+	<true/>
 	<key>com.apple.private.homekit.allow-secure-access</key>
 	<true/>
+	<key>com.apple.private.homekit.cameraclips</key>
+	<true/>
+	<key>com.apple.private.homekit.delegate-granting</key>
+	<true/>
 	<key>com.apple.private.rtcreportingd</key>
 	<true/>
 	<key>com.apple.private.security.restricted-application-groups</key>
 	<array>
 		<string>com.apple.Home.group</string>
 	</array>
+	<key>com.apple.private.security.storage.Home</key>
+	<true/>
+	<key>com.apple.private.security.storage.HomeKit</key>
+	<true/>
+	<key>com.apple.private.system-keychain</key>
+	<true/>
 	<key>com.apple.private.tcc.allow</key>
 	<array>
 		<string>kTCCServiceCamera</string>

 		<string>kTCCServicePhotosAdd</string>
 		<string>kTCCServiceWillow</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.modify</key>
+	<array>
+		<string>kTCCServiceWillow</string>
+	</array>
+	<key>com.apple.private.tcc.manager.check-by-audit-token</key>
+	<array>
+		<string>kTCCServiceWillow</string>
+	</array>
+	<key>com.apple.runningboard.home-extensions</key>
+	<true/>
 	<key>com.apple.security.application-groups</key>
 	<array>
 		<string>com.apple.Home.group</string>

 	<array>
 		<string>com.apple.CompanionLink</string>
 		<string>com.apple.DistributedTimers</string>
+		<string>com.apple.ProductKitService</string>
 		<string>com.apple.SharingServices</string>
 		<string>com.apple.amsaccountsd.multiuser</string>
 		<string>com.apple.announced.remoteplaybacksession</string>

 	<array>
 		<string>com.apple.CompanionLink</string>
 		<string>com.apple.DistributedTimers</string>
+		<string>com.apple.ProductKitService</string>
 		<string>com.apple.SharingServices</string>
 		<string>com.apple.amsaccountsd.multiuser</string>
 		<string>com.apple.announced.remoteplaybacksession</string>

 	<true/>
 	<key>com.apple.wifi.manager-access</key>
 	<true/>
+	<key>keychain-access-groups</key>
+	<array>
+		<string>apple</string>
+	</array>
 </dict>
 </plist>
 

```

### 🆕 HomeProximityDynamicIslandUIService

> `/Applications/HomeProximityDynamicIslandUIService.app/HomeProximityDynamicIslandUIService`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.Home.ProximityDynamicIslandUIService</string>
	<key>com.apple.QuartzCore.secure-mode</key>
	<true/>
	<key>com.apple.developer.homekit</key>
	<true/>
	<key>com.apple.frontboard.launchapplications</key>
	<true/>
	<key>com.apple.homekit.private-spi-access</key>
	<true/>
	<key>com.apple.private.homekit.allow-secure-access</key>
	<true/>
	<key>com.apple.private.sessionkit.custom-platter-target</key>
	<true/>
	<key>com.apple.private.sessionkit.permitMultipleProcessInputs</key>
	<true/>
	<key>com.apple.private.sessionkit.sessionRequest</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceWillow</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.matter.native.xpc</string>
	</array>
	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.matter.native.xpc</string>
	</array>
	<key>com.apple.springboard.remote-alert</key>
	<true/>
</dict>
</plist>

```
### HomeUIService

> `/Applications/HomeUIService.app/HomeUIService`

```diff

 	<true/>
 	<key>com.apple.accounts.appleaccount.fullaccess</key>
 	<true/>
+	<key>com.apple.appprotectiond.guard.access</key>
+	<true/>
+	<key>com.apple.appprotectiond.read.access</key>
+	<true/>
 	<key>com.apple.assistant.dictation.prerecorded</key>
 	<true/>
 	<key>com.apple.assistant.settings</key>

 	<true/>
 	<key>com.apple.coreaudio.register-internal-aus</key>
 	<true/>
+	<key>com.apple.corespeech.uitrainingservice</key>
+	<true/>
 	<key>com.apple.developer.homekit</key>
 	<true/>
 	<key>com.apple.developer.homekit.allow-setup-payload</key>

 	<true/>
 	<key>com.apple.findmy.findmylocate.settings</key>
 	<true/>
+	<key>com.apple.frontboard.launchapplications</key>
+	<true/>
 	<key>com.apple.idle-timer-services</key>
 	<true/>
 	<key>com.apple.internal.nfc.allow.backgrounded.session</key>
 	<true/>
 	<key>com.apple.itunesstored.private</key>
 	<true/>
+	<key>com.apple.linkd.registry</key>
+	<true/>
+	<key>com.apple.linkd.transcript.privileged</key>
+	<true/>
 	<key>com.apple.locationd.effective_bundle</key>
 	<true/>
+	<key>com.apple.locationd.usage_oracle</key>
+	<true/>
 	<key>com.apple.matter.support.xpc.device-pairing</key>
 	<true/>
 	<key>com.apple.mkb.usersession.info</key>

 	</array>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
+	<key>com.apple.private.appintents.exception.background-task-allowed</key>
+	<true/>
+	<key>com.apple.private.appintents.extension-host</key>
+	<true/>
 	<key>com.apple.private.assets.accessible-asset-types</key>
 	<array>
 		<string>com.apple.MobileAsset.UAF.Siri.Understanding</string>

 	<array>
 		<string>kTCCServiceAddressBook</string>
 	</array>
+	<key>com.apple.runningboard.launchprocess</key>
+	<true/>
+	<key>com.apple.runningboard.process-state</key>
+	<true/>
 	<key>com.apple.security.application-groups</key>
 	<array>
 		<string>com.apple.Home.group</string>

 	<array>
 		<string>/private/var/db/assetsubscriptiond/</string>
 	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/com.apple.PrivacyDisclosure/</string>
+	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/VoiceTrigger/</string>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.appprotectiond.guard</string>
+		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.assistant.settings</string>
 		<string>com.apple.coreduetd.knowledge</string>
 		<string>com.apple.findmy.findmylocate.friendshipservice</string>

 		<string>com.apple.findmy.findmylocate.settings</string>
 		<string>com.apple.ind.cloudfeatures</string>
 		<string>com.apple.ind.xpc</string>
+		<string>com.apple.linkd.application-service</string>
+		<string>com.apple.linkd.extension</string>
+		<string>com.apple.linkd.mediator</string>
+		<string>com.apple.linkd.registry</string>
+		<string>com.apple.linkd.transcript</string>
 		<string>com.apple.matter.support.xpc</string>
 		<string>com.apple.mobile.keybagd.UserManager.xpc</string>
 		<string>com.apple.mobile.keybagd.xpc</string>
 		<string>com.apple.mobile.usermanagerd.xpc</string>
+		<string>com.apple.siri.ssrvtuitrainingservice.xpc</string>
 		<string>com.apple.siri.uaf.service</string>
 		<string>com.apple.siri.uaf.subscription.service</string>
 		<string>com.apple.system.opendirectoryd.api</string>

 	<array>
 		<string>com.apple.Home.group</string>
 		<string>com.apple.avfaudio</string>
+		<string>com.apple.homed</string>
 		<string>com.apple.speakerrecognition</string>
 		<string>com.apple.voicetrigger</string>
 		<string>com.apple.voicetrigger.notbackedup</string>
 	</array>
+	<key>com.apple.security.exception.sysctl.read-only</key>
+	<array>
+		<string>kern.exclaves_status</string>
+	</array>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AGXCommandQueue</string>

 	<array>
 		<string>/private/var/db/assetsubscriptiond/</string>
 	</array>
+	<key>com.apple.security.temporary-exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/com.apple.PrivacyDisclosure/</string>
+	</array>
 	<key>com.apple.security.temporary-exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/VoiceTrigger/</string>
 	</array>
 	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.appprotectiond.guard</string>
+		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.assistant.settings</string>
 		<string>com.apple.coreduetd.knowledge</string>
 		<string>com.apple.findmy.findmylocate.friendshipservice</string>

 		<string>com.apple.findmy.findmylocate.settings</string>
 		<string>com.apple.ind.cloudfeatures</string>
 		<string>com.apple.ind.xpc</string>
+		<string>com.apple.linkd.extension</string>
+		<string>com.apple.linkd.mediator</string>
+		<string>com.apple.linkd.registry</string>
+		<string>com.apple.linkd.transcript</string>
 		<string>com.apple.matter.support.xpc</string>
 		<string>com.apple.mobile.keybagd.UserManager.xpc</string>
 		<string>com.apple.mobile.keybagd.xpc</string>
 		<string>com.apple.mobile.usermanagerd.xpc</string>
+		<string>com.apple.siri.ssrvtuitrainingservice.xpc</string>
 		<string>com.apple.siri.uaf.service</string>
 		<string>com.apple.siri.uaf.subscription.service</string>
 		<string>com.apple.system.opendirectoryd.api</string>

 	<array>
 		<string>com.apple.Home.group</string>
 		<string>com.apple.avfaudio</string>
+		<string>com.apple.homed</string>
 		<string>com.apple.speakerrecognition</string>
 		<string>com.apple.voicetrigger</string>
 		<string>com.apple.voicetrigger.notbackedup</string>

```
### ImagePlaygroundPosterExtension

> `/Applications/ImagePlaygroundPosterApp.app/Extensions/ImagePlaygroundPosterExtension.appex/ImagePlaygroundPosterExtension`

```diff

 		<string>group.com.apple.GenerativePlayground</string>
 		<string>group.com.apple.SuggestedImage.SharedSecureContainer</string>
 	</array>
+	<key>com.apple.springboard.fetchDisplayConfigs</key>
+	<true/>
 	<key>com.apple.springboard.opensensitiveurl</key>
 	<true/>
+	<key>com.apple.springboard.wallpaper.display-configuration</key>
+	<true/>
 	<key>com.apple.springboard.wallpaper.get</key>
 	<true/>
 </dict>

```
### InCallService

> `/Applications/InCallService.app/InCallService`

```diff

 	<true/>
 	<key>com.apple.avfoundation.allow-system-wide-context</key>
 	<true/>
+	<key>com.apple.backboardd.displayTraits</key>
+	<true/>
 	<key>com.apple.backboardd.hostCanRequireTouchesFromHostedContent</key>
 	<true/>
 	<key>com.apple.bannerkit.post</key>

 	<array>
 		<string>read</string>
 	</array>
+	<key>com.apple.conversation-accessibility.required-host-entitlement</key>
+	<true/>
 	<key>com.apple.coreaudio.CanTapTelephony</key>
 	<true/>
 	<key>com.apple.coreaudio.allow-amr-decode</key>

 	<true/>
 	<key>com.apple.developer.associated-domains</key>
 	<array/>
+	<key>com.apple.developer.conversation-accessibility</key>
+	<true/>
 	<key>com.apple.developer.group-session</key>
 	<true/>
 	<key>com.apple.developer.healthkit</key>

 	<true/>
 	<key>com.apple.private.CoreAuthentication.SPI</key>
 	<true/>
+	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
+	<array>
+		<string>DisplayExtendedProperties</string>
+	</array>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
 	<key>com.apple.private.activitykit.bypassAuthorizationUI</key>

 	<true/>
 	<key>com.apple.private.ids.idquery-cache</key>
 	<true/>
+	<key>com.apple.private.ids.messaging</key>
+	<array>
+		<string>com.apple.private.alloy.nameandphoto</string>
+		<string>com.apple.madrid</string>
+	</array>
+	<key>com.apple.private.ids.messaging.urgent-priority</key>
+	<array>
+		<string>com.apple.private.alloy.nameandphoto</string>
+	</array>
 	<key>com.apple.private.ids.phone-number-authentication</key>
 	<true/>
+	<key>com.apple.private.ids.registration</key>
+	<array>
+		<string>com.apple.private.alloy.nameandphoto</string>
+	</array>
 	<key>com.apple.private.ids.report-spam-message</key>
 	<true/>
 	<key>com.apple.private.imavcore.imavagent</key>

 		<string>com.apple.biome.compute.publisher.service.user</string>
 		<string>com.apple.communicationtrustd.service</string>
 		<string>com.apple.symptom_diagnostics</string>
+		<string>com.apple.backboard.display.services</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 	<true/>
 	<key>com.apple.springboard.remote-alert</key>
 	<true/>
+	<key>com.apple.springboard.sceneaccessory.prototyping</key>
+	<true/>
 	<key>com.apple.springboard.shortcutitems.fullaccess</key>
 	<true/>
 	<key>com.apple.springboard.stark.activateRemoteAlert</key>

 		<string>record-calls</string>
 		<string>translate-calls</string>
 		<string>smart-holding</string>
+		<string>accessibility-interpreter</string>
 	</array>
 	<key>com.apple.usersafety.service</key>
 	<array>

```
### InputUI

> `/Applications/InputUI.app/InputUI`

```diff

 	<true/>
 	<key>com.apple.Pasteboard.proxy-paste-authorization</key>
 	<true/>
+	<key>com.apple.Pasteboard.read-concealment</key>
+	<true/>
 	<key>com.apple.QuartzCore.secure-mode</key>
 	<true/>
 	<key>com.apple.assistant.dictation.prerecorded</key>

```
### LimitedModeShieldApp

> `/Applications/LimitedModeShieldApp.app/LimitedModeShieldApp`

```diff

 <dict>
 	<key>com.apple.QuartzCore.secure-mode</key>
 	<true/>
+	<key>com.apple.frontboard.launchapplications</key>
+	<true/>
 	<key>com.apple.private.appmanagedfeatures.activation</key>
 	<true/>
 	<key>com.apple.private.appmanagedfeatures.configuration</key>

```
### LocalAuthenticationUIService

> `/Applications/LocalAuthenticationUIService.app/LocalAuthenticationUIService`

```diff

 	<true/>
 	<key>com.apple.assertiond.app-state-monitor</key>
 	<true/>
+	<key>com.apple.backboardd.displayTraits</key>
+	<true/>
 	<key>com.apple.bannerkit.post</key>
 	<true/>
 	<key>com.apple.clarityboard.coreAuthUIPresentation</key>

 	<array>
 		<string>kern.exclaves_status</string>
 	</array>
+	<key>com.apple.springboard.hardware-button-service.button-associated-hint-view</key>
+	<true/>
 	<key>com.apple.springboard.openurlinbackground</key>
 	<true/>
 	<key>com.apple.springboard.remote-alert</key>

```

### 🆕 MagnifierAngelExtension

> `/Applications/MagnifierAngel.app/Extensions/MagnifierAngelExtension.appex/MagnifierAngelExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.accessibility.MagnifierAngel.MagnifierAngelExtension</string>
	<key>com.apple.QuartzCore.secure-mode</key>
	<true/>
	<key>com.apple.UIKit.vends-view-services</key>
	<true/>
	<key>com.apple.accessibility.voiceover</key>
	<true/>
	<key>com.apple.accounts.appleaccount.fullaccess</key>
	<true/>
	<key>com.apple.aned.private.ANEAccess.allow</key>
	<true/>
	<key>com.apple.aned.private.adapterWeight.allow</key>
	<true/>
	<key>com.apple.aned.private.allow</key>
	<true/>
	<key>com.apple.appleneuralengine</key>
	<true/>
	<key>com.apple.appleneuralengine.private.allow</key>
	<true/>
	<key>com.apple.authkit.client.private</key>
	<true/>
	<key>com.apple.avfoundation.allow-still-image-capture-shutter-sound-manipulation</key>
	<true/>
	<key>com.apple.developer.declared-age-range</key>
	<true/>
	<key>com.apple.generativeexperiences.generativeexperiencessession</key>
	<true/>
	<key>com.apple.mediaanalysisd.client</key>
	<true/>
	<key>com.apple.modelmanager.inference</key>
	<true/>
	<key>com.apple.private.accounts.allaccounts</key>
	<true/>
	<key>com.apple.private.assets.accessible-asset-types</key>
	<array>
		<string>com.apple.MobileAsset.AXIconVision</string>
		<string>com.apple.MobileAsset.ImageCaptionModel</string>
		<string>com.apple.MobileAsset.AXElementVision</string>
		<string>com.apple.MobileAsset.MagnifierAsset</string>
		<string>com.apple.MobileAsset.VideoIntelligence</string>
	</array>
	<key>com.apple.private.avfoundation.background-camera-access</key>
	<true/>
	<key>com.apple.private.avfoundation.capture.allow</key>
	<true/>
	<key>com.apple.private.biome.client-identifier</key>
	<string>com.apple.incubation.sideloader</string>
	<key>com.apple.private.biome.read-write</key>
	<array>
		<string>GenerativeModels.GenerativeFunctions.SystemInstrumentation</string>
		<string>GenerativeModels.GenerativeFunctions.Instrumentation</string>
	</array>
	<key>com.apple.private.coremedia.extensions.audiorecording</key>
	<true/>
	<key>com.apple.private.device-configuration.effective-configuration-ids.read</key>
	<array>
		<string>com.apple.Accessibility</string>
	</array>
	<key>com.apple.private.feedback.drafting</key>
	<true/>
	<key>com.apple.private.security.container-required</key>
	<true/>
	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
	<true/>
	<key>com.apple.private.security.system-application</key>
	<true/>
	<key>com.apple.private.system-keychain</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceCamera</string>
		<string>kTCCServiceMicrophone</string>
		<string>kTCCServicePhotos</string>
		<string>kTCCServiceMediaLibrary</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/mobile/Library/com.apple.modelcatalog/sideload/assets</string>
		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/</string>
		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_GenerativeModels/purpose_auto/</string>
		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_VideoIntelligence/</string>
	</array>
	<key>com.apple.security.exception.iokit-user-client-class</key>
	<array>
		<string>IOSurfaceRootUserClient</string>
		<string>H15ANEInDirectPathClient</string>
		<string>IOSurfaceAcceleratorClient</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.accessibility.AXSpringBoardServer</string>
		<string>com.apple.modelmanager</string>
		<string>com.apple.modelcatalog.catalog</string>
		<string>com.apple.generativeexperiences.generativeexperiencessession</string>
		<string>com.apple.linkd.extension</string>
		<string>com.apple.linkd.registry</string>
		<string>com.apple.linkd.transcript</string>
		<string>com.apple.linkd.mediator</string>
		<string>com.apple.securityd.systemkeychain</string>
		<string>com.apple.networkserviceproxy</string>
		<string>com.apple.biome.access.user</string>
		<string>com.apple.extensionkitservice</string>
		<string>com.apple.feedbackd.centralized-feedback</string>
		<string>com.apple.speech.localspeechrecognition</string>
		<string>com.apple.ax.MauiTTSSupport.MauiAUSP</string>
		<string>com.apple.ax.MauiTTSSupport.MauiAUSP.apple-extension-service</string>
		<string>com.apple.texttospeech.SiriAUSP</string>
		<string>com.apple.texttospeech.SiriAUSP.apple-extension-service</string>
		<string>com.apple.speech.MacinTalkFramework.MacinTalkAUSP</string>
		<string>com.apple.speech.MacinTalkFramework.MacinTalkAUSP.apple-extension-service</string>
		<string>com.apple.ax.KonaTTSSupport.KonaSynthesizer</string>
		<string>com.apple.ax.KonaTTSSupport.KonaSynthesizer.apple-extension-service</string>
		<string>com.apple.audio.AudioQueueServer</string>
		<string>com.apple.audio.AudioUnitServer</string>
		<string>com.apple.accessibility.voices</string>
		<string>com.apple.pluginkit.pkd</string>
		<string>com.apple.campo</string>
		<string>com.apple.milod.xpc.service</string>
		<string>com.apple.sessionservices</string>
		<string>com.apple.DeviceConfigurationAgent.consumer</string>
		<string>com.apple.akd</string>
		<string>com.apple.accountsd.accountmanager</string>
		<string>com.apple.inputservice.keyboardui</string>
		<string>com.apple.inputservice.input-ui-host</string>
		<string>com.apple.UIKit.KeyboardManagement.hosted</string>
		<string>com.apple.TextInput</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.Accessibility</string>
		<string>com.apple.Accessibility.Assets</string>
		<string>com.apple.Accessibility.Magnifier</string>
		<string>com.apple.AccessibilityUIServer</string>
		<string>com.apple.VoiceOverTouch</string>
		<string>com.apple.keyboard.preferences</string>
	</array>
	<key>com.apple.security.ts.ane-client</key>
	<true/>
	<key>com.apple.springboard.hardware-button-service.event-consumption</key>
	<true/>
	<key>com.apple.springboard.opensensitiveurl</key>
	<true/>
	<key>com.apple.springboard.requestDeviceUnlock</key>
	<true/>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```
### MagnifierAngel

> `/Applications/MagnifierAngel.app/MagnifierAngel`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.accessibility.MagnifierAngel</string>
+	<key>com.apple.AXMediaUtilitiesService-access</key>
+	<true/>
 	<key>com.apple.QuartzCore.secure-mode</key>
 	<true/>
 	<key>com.apple.UIKit.vends-view-services</key>

 		<string>kTCCServiceMediaLibrary</string>
 		<string>kTCCServiceMicrophone</string>
 	</array>
+	<key>com.apple.private.translation</key>
+	<true/>
 	<key>com.apple.runningboard.assertions.angeltarget</key>
 	<true/>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.AXMediaUtilitiesService</string>
 		<string>com.apple.milod.xpc.service</string>
 		<string>com.apple.sessionservices</string>
 		<string>com.apple.accessibility.AXSpringBoardServer</string>

 		<string>com.apple.DeviceConfigurationAgent.consumer</string>
 		<string>com.apple.akd</string>
 		<string>com.apple.accountsd.accountmanager</string>
+		<string>com.apple.translationd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### MediaRemoteUI

> `/Applications/MediaRemoteUI.app/MediaRemoteUI`

```diff

 	<true/>
 	<key>com.apple.avfoundation.allows-set-output-device</key>
 	<true/>
+	<key>com.apple.backlight.allowsActivationObservation</key>
+	<true/>
 	<key>com.apple.backlight.allowsPerformingEventObservation</key>
 	<true/>
 	<key>com.apple.bannerkit.post</key>

```
### MediaRemoteUIService

> `/Applications/MediaRemoteUIService.app/MediaRemoteUIService`

```diff

 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.menubar.allow-scene-override-associated-apps</key>
+	<true/>
 	<key>com.apple.private.security.container-required</key>
 	<true/>
 	<key>com.apple.private.sessionkit.custom-platter-target</key>

 	<true/>
 	<key>com.apple.springboard.hardware-button-service.event-consumption</key>
 	<true/>
+	<key>com.apple.springboard.homeScreenIconStyle</key>
+	<true/>
 	<key>com.apple.springboard.lockScreenContentAssertion</key>
 	<true/>
 	<key>com.apple.springboard.remote-alert</key>

```
### MessagesViewService

> `/Applications/MessagesViewService.app/MessagesViewService`

```diff

 	<true/>
 	<key>com.apple.private.interstellar.data-access</key>
 	<string>collaborations</string>
+	<key>com.apple.private.network.socket-delegate</key>
+	<true/>
 	<key>com.apple.private.persona.read</key>
 	<true/>
 	<key>com.apple.private.photos.service.internal.cloud</key>

```
### MobilePhone

> `/Applications/MobilePhone.app/MobilePhone`

```diff

 	<true/>
 	<key>com.apple.visualvoicemail.client</key>
 	<true/>
+	<key>com.apple.voicememod.client</key>
+	<true/>
 	<key>com.apple.wifi.manager-access</key>
 	<true/>
 	<key>keychain-access-groups</key>

```
### SpotlightIndexExtension

> `/Applications/MobilePhone.app/PlugIns/SpotlightIndexExtension.appex/SpotlightIndexExtension`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>com.apple.facetimemessagestored.service</key>
+	<array>
+		<string>access-facetime-messaging</string>
+	</array>
 	<key>com.apple.private.corespotlight.bundleid</key>
 	<string>com.apple.mobilephone</string>
 	<key>com.apple.private.corespotlight.internal</key>
 	<true/>
 	<key>com.apple.security.app-sandbox</key>
 	<true/>
+	<key>com.apple.security.exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.facetimemessagestored.service</string>
+	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
 		<string>com.apple.CallHistorySyncHelper</string>

```
### MomentsUIService

> `/Applications/MomentsUIService.app/MomentsUIService`

```diff

 		<string>Media.NowPlaying</string>
 		<string>Notification.Usage</string>
 		<string>ScreenTime.AppUsage</string>
+		<string>Intelligence.Usage</string>
+		<string>Demo.ScreenTime.AppUsage</string>
+		<string>Demo.ScreenTime.DisplayBacklight</string>
+		<string>Demo.ScreenTime.MediaUsage</string>
+		<string>Demo.ScreenTime.Notifications</string>
+		<string>Demo.ScreenTime.NowPlaying</string>
+		<string>Demo.ScreenTime.WebUsage</string>
 	</array>
 	<key>com.apple.private.biome.read-write</key>
 	<array>

 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
 	<array>
 		<string>/Media/</string>
+		<string>/Library/com.apple.ManagedSettings/EffectiveSettings.plist</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>

 	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>
+	<key>com.apple.security.system-groups</key>
+	<array>
+		<string>systemgroup.com.apple.DeviceActivity</string>
+	</array>
 	<key>com.apple.security.ts.geoservices</key>
 	<true/>
 	<key>com.apple.security.ts.mobile-keybag-access</key>

```
### NFCUISceneService

> `/Applications/NFCUISceneService.app/NFCUISceneService`

```diff

 	<true/>
 	<key>com.apple.runningboard.assertions.angeltarget</key>
 	<true/>
+	<key>com.apple.security.exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.SharingServices</string>
+	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.NFCUISceneService</string>
+	</array>
+	<key>com.apple.sharing.Client</key>
+	<true/>
 	<key>com.apple.springboard.remote-alert</key>
 	<true/>
 </dict>

```
### NetworkEndpointPickerUI

> `/Applications/NetworkEndpointPickerUI.app/NetworkEndpointPickerUI`

```diff

 	<true/>
 	<key>com.apple.private.activitykit.ephemeralActivityRequester</key>
 	<true/>
+	<key>com.apple.private.airdrop.client</key>
+	<true/>
 	<key>com.apple.private.application-service-browse</key>
 	<true/>
 	<key>com.apple.private.attribution.implicitly-assumed-identity</key>

```
### PASViewService

> `/Applications/PASViewService.app/PASViewService`

```diff

 	<true/>
 	<key>com.apple.bluetooth.system</key>
 	<true/>
+	<key>com.apple.cdp.followup</key>
+	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
+	<key>com.apple.cdp.walrus</key>
+	<true/>
 	<key>com.apple.coreidvd.digital-presentment.firstpartyclient</key>
 	<true/>
 	<key>com.apple.developer.device-information.user-assigned-device-name</key>

```
### PassbookUISceneService

> `/Applications/PassbookUISceneService.app/PassbookUISceneService`

```diff

 	<true/>
 	<key>com.apple.private.LocalAuthentication.PasscodeServices</key>
 	<true/>
+	<key>com.apple.private.LocalAuthentication.SaveExtractableCredential</key>
+	<true/>
 	<key>com.apple.private.LocalAuthentication.Storage</key>
 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
 	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>
 	<true/>
+	<key>com.apple.private.applecredentialmanager.allow</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.private.appstorecomponents</key>

 	<array>
 		<string>kern.exclaves_status</string>
 	</array>
+	<key>com.apple.security.iokit-user-client-class</key>
+	<array>
+		<string>AppleCredentialManagerUserClient</string>
+	</array>
 	<key>com.apple.seld.tsmmanager</key>
 	<true/>
 	<key>com.apple.seserviced.key</key>

```
### PassbookUIService

> `/Applications/PassbookUIService.app/PassbookUIService`

```diff

 	<true/>
 	<key>com.apple.private.LocalAuthentication.PasscodeServices</key>
 	<true/>
+	<key>com.apple.private.LocalAuthentication.SaveExtractableCredential</key>
+	<true/>
 	<key>com.apple.private.LocalAuthentication.Storage</key>
 	<true/>
 	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.airdrop.client</key>
+	<true/>
 	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>
 	<true/>
+	<key>com.apple.private.applecredentialmanager.allow</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.private.application-service-browse</key>

 	<array>
 		<string>kern.exclaves_status</string>
 	</array>
+	<key>com.apple.security.iokit-user-client-class</key>
+	<array>
+		<string>AppleCredentialManagerUserClient</string>
+	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>
 	<key>com.apple.security.network.server</key>

```

### 🆕 PencilVisualIntelligenceEffectsViewService

> `/Applications/PencilVisualIntelligenceEffectsViewService.app/PencilVisualIntelligenceEffectsViewService`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.QuartzCore.global-capture</key>
	<true/>
	<key>com.apple.QuartzCore.secure-capture</key>
	<true/>
	<key>com.apple.backboardd.hitTestFilterBySender</key>
	<true/>
	<key>com.apple.bannerkit.post</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceAddressBook</string>
	</array>
	<key>com.apple.runningboard.trustedtarget</key>
	<true/>
	<key>com.apple.springboard.remote-alert</key>
	<true/>
</dict>
</plist>

```
### PeopleViewService

> `/Applications/PeopleViewService.app/PeopleViewService`

```diff

 	<true/>
 	<key>com.apple.mediaanalysisd.client</key>
 	<true/>
+	<key>com.apple.private.applemediaservices</key>
+	<true/>
 	<key>com.apple.private.attribution.usage-reporting-only.implicitly-assumed-identity</key>
 	<dict>
 		<key>type</key>

```
### PosterBoard

> `/Applications/PosterBoard.app/PosterBoard`

```diff

 	<true/>
 	<key>com.apple.springboard.application-removability.proxy</key>
 	<true/>
+	<key>com.apple.springboard.disableCloseToLock</key>
+	<true/>
 	<key>com.apple.springboard.fetchDisplayConfigs</key>
 	<true/>
 	<key>com.apple.springboard.homeScreenLayout</key>

```
### PreBoard

> `/Applications/PreBoard.app/PreBoard`

```diff

 		<string>AppleCredentialManagerUserClient</string>
 		<string>AppleKeyStoreUserClient</string>
 		<string>AppleMobileFileIntegrityUserClient</string>
+		<string>AppleSPUHIDDriverUserClient</string>
+		<string>IOReportUserClient</string>
 	</array>
 	<key>com.apple.springboard-ui.client</key>
 	<true/>

```
### SettingsImportExtension

> `/Applications/Preferences.app/PlugIns/SettingsImportExtension.appex/SettingsImportExtension`

```diff

 	<true/>
 	<key>com.apple.locationd.usage_oracle</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>

 	<true/>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.linkd.extension</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.linkd.transcript</string>

 	<array>
 		<string>com.apple.locationd.synchronous</string>
 		<string>com.apple.frontboard.systemappservices</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.linkd.extension</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.linkd.mediator</string>

```
### Preferences

> `/Applications/Preferences.app/Preferences`

```diff

 	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
 	<key>com.apple.cdp.walrus</key>
 	<true/>
 	<key>com.apple.chrono.accessoryLiveActivities.app.tool</key>

 	<true/>
 	<key>com.apple.corespeech.corespeechd.xpc</key>
 	<true/>
+	<key>com.apple.corespeech.uitrainingservice</key>
+	<true/>
 	<key>com.apple.coretelephony.Identity.get</key>
 	<true/>
 	<key>com.apple.developer.ClassKit-environment</key>

 	<true/>
 	<key>com.apple.duetexpertd.SettingsActions</key>
 	<true/>
+	<key>com.apple.duetexpertd.assistant-actions</key>
+	<true/>
 	<key>com.apple.excludes-extensions</key>
 	<true/>
 	<key>com.apple.extensionkit.host.extension-point-identifiers</key>

 	<true/>
 	<key>com.apple.generativeexperiences.ExternalPartnerCredentialStorage</key>
 	<true/>
+	<key>com.apple.generativeexperiences.ExternalProviderService</key>
+	<true/>
 	<key>com.apple.generativeexperiences.agentSessionStore</key>
 	<true/>
 	<key>com.apple.generativeexperiences.availabilityService</key>

 	<array>
 		<string>/System/Library/PrivateFrameworks/Settings.framework</string>
 	</array>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.exception.background-task-allowed</key>
 	<true/>
 	<key>com.apple.private.appintents.extension-host</key>

 	</dict>
 	<key>com.apple.private.audio.interprocess-tap</key>
 	<true/>
+	<key>com.apple.private.authentication-services.save-passwords-for-any-url</key>
+	<true/>
 	<key>com.apple.private.avatar.store</key>
 	<true/>
 	<key>com.apple.private.biome.client-identifier</key>

 		<string>App.MediaUsage</string>
 		<string>App.WebUsage</string>
 		<string>AppLaunch</string>
+		<string>Demo.ScreenTime.AppUsage</string>
+		<string>Demo.ScreenTime.DisplayBacklight</string>
+		<string>Demo.ScreenTime.MediaUsage</string>
+		<string>Demo.ScreenTime.Notifications</string>
+		<string>Demo.ScreenTime.NowPlaying</string>
+		<string>Demo.ScreenTime.WebUsage</string>
 		<string>Device.Display.Backlight</string>
 		<string>FindMyLocationChange</string>
 		<string>Intelligence.Usage</string>

 	</array>
 	<key>com.apple.private.game-center.bypass-authentication</key>
 	<true/>
+	<key>com.apple.private.healthcontentd</key>
+	<true/>
 	<key>com.apple.private.healthkit</key>
 	<true/>
 	<key>com.apple.private.healthkit.authorization_bypass</key>

 		<string>com.apple.findmy.findmylocate.settings</string>
 		<string>com.apple.frontboard.systemappservices</string>
 		<string>com.apple.generativeexperiences.ExternalPartnerCredentialStorage</string>
+		<string>com.apple.generativeexperiences.ExternalProviderService</string>
+		<string>com.apple.generativeexperiences.ExternalProviderTCCManagingXPC</string>
 		<string>com.apple.generativeexperiences.agentSessionStore</string>
 		<string>com.apple.generativeexperiences.availabilityService</string>
+		<string>com.apple.healthcontentd</string>
 		<string>com.apple.homeenergyd.xpc</string>
 		<string>com.apple.icloud.searchpartyd.beaconmanager</string>
 		<string>com.apple.icloud.searchpartyd.beaconsharingservice</string>

 		<string>com.apple.installcoordinationd.PersonaLifecycle</string>
 		<string>com.apple.internal.hidrecorderd.xpc</string>
 		<string>com.apple.internal.mtrecorder.xpc</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.linkd.extension</string>
 		<string>com.apple.linkd.mediator</string>
 		<string>com.apple.linkd.registry</string>

 		<string>com.apple.CloudSubscriptionFeatures.gm.bypass</string>
 		<string>com.apple.ConnectedAudio</string>
 		<string>com.apple.natvoc</string>
+		<string>com.apple.RelevancePlatform.AudioUnderstanding</string>
 	</array>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>

 	<true/>
 	<key>com.apple.springboard.capture-button-restriction</key>
 	<true/>
+	<key>com.apple.springboard.disableCloseToLock</key>
+	<true/>
 	<key>com.apple.springboard.externaldisplay.displayArrangements</key>
 	<true/>
 	<key>com.apple.springboard.focus-modes-home-screen-settings</key>

 	<array>
 		<string>access-call-capabilities</string>
 		<string>access-calls</string>
+		<string>access-ui-data-source</string>
 		<string>modify-call-capabilities</string>
 		<string>access-call-providers</string>
 		<string>modify-call-providers</string>

```
### RemotePaymentPassActionsMessagesExtension

> `/Applications/RemotePaymentPassActionsService.app/PlugIns/RemotePaymentPassActionsMessagesExtension.appex/RemotePaymentPassActionsMessagesExtension`

```diff

 		<string>com.apple.identityservicesd.embedded.auth</string>
 		<string>com.apple.passd.payment</string>
 		<string>com.apple.NanoPassbook.NPKCompanionViewService.connection.server</string>
+		<string>com.apple.familycircle.agent</string>
+	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.nanopassbook</string>
 	</array>
 	<key>com.apple.security.personal-information.addressbook</key>
 	<true/>

```

### 🆕 Rushmore

> `/Applications/Rushmore.app/Rushmore`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.QuartzCore.global-capture</key>
	<true/>
	<key>com.apple.QuartzCore.secure-mode</key>
	<true/>
	<key>com.apple.backboardd.cancelsTouchesInHostedContent</key>
	<true/>
	<key>com.apple.backboardd.hostCanRequireTouchesFromHostedContent</key>
	<true/>
	<key>com.apple.chronoservices</key>
	<true/>
	<key>com.apple.frontboard.launchapplications</key>
	<true/>
	<key>com.apple.posterboardservices.data-store</key>
	<true/>
	<key>com.apple.posterboardservices.data-store.accessSwitcherConfiguration</key>
	<true/>
	<key>com.apple.posterboardservices.data-store.deleteDataStore</key>
	<true/>
	<key>com.apple.posterboardservices.data-store.deleteDescriptors</key>
	<true/>
	<key>com.apple.posterboardservices.data-store.mutateConfigurationHostStorage</key>
	<true/>
	<key>com.apple.posterboardservices.data-store.mutateSwitcherConfiguration</key>
	<true/>
	<key>com.apple.posterboardservices.data-store.refreshConfigurations</key>
	<true/>
	<key>com.apple.posterboardservices.host.configuration</key>
	<true/>
	<key>com.apple.private.MobileContainerManager.otherIdLookup</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.dmd.policy</key>
	<true/>
	<key>com.apple.private.security.storage.AppDataContainers</key>
	<true/>
	<key>com.apple.private.security.storage.chronod</key>
	<true/>
	<key>com.apple.proactive.FaceSuggestions.xpc</key>
	<true/>
	<key>com.apple.rootless.storage.proactivepredictions</key>
	<true/>
	<key>com.apple.runningboard.assertions.frontboard</key>
	<true/>
	<key>com.apple.runningboard.launchprocess</key>
	<true/>
	<key>com.apple.runningboard.posterkit.host</key>
	<true/>
	<key>com.apple.runningboard.primitiveattribute</key>
	<true/>
	<key>com.apple.runningboard.process-state</key>
	<true/>
	<key>com.apple.runningboard.request.identity</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/containers/Bundle/Application/</string>
		<string>/Applications/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>Library/chronod/icons/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>Library/Biome</string>
		<string>Library/Caches/com.apple.chrono/</string>
		<string>Library/DuetExpertCenter/AmbientConfigurationCache/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.hangtracermonitor</string>
		<string>com.apple.dmd.policy</string>
		<string>com.apple.posterboardservices.services</string>
		<string>com.apple.proactive.ContextualEngine.suggestions.xpc</string>
		<string>com.apple.biome.access.user</string>
		<string>com.apple.chronoservices</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.Rushmore</string>
		<string>com.apple.ambient</string>
		<string>com.apple.BreadBoard</string>
	</array>
	<key>com.apple.security.exception.sysctl.read-only</key>
	<true/>
</dict>
</plist>

```
### SIMSetupUIService

> `/Applications/SIMSetupUIService.app/SIMSetupUIService`

```diff

 	<true/>
 	<key>com.apple.UIKit.vends-view-services</key>
 	<true/>
+	<key>com.apple.accounts.appleaccount.fullaccess</key>
+	<true/>
 	<key>com.apple.bluetooth.discovery</key>
 	<dict>
 		<key>SIMTransfer</key>

 	<true/>
 	<key>com.apple.springboard.requestScene-daemon</key>
 	<true/>
+	<key>com.apple.system.diagnostics.iokit-properties</key>
+	<true/>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>apple</string>

```
### SafariViewService

> `/Applications/SafariViewService.app/SafariViewService`

```diff

 	<true/>
 	<key>com.apple.appprotectiond.read.access</key>
 	<true/>
+	<key>com.apple.authentication-services-core.authorization-presenter-client</key>
+	<true/>
 	<key>com.apple.authentication-services.access-credential-identities</key>
 	<true/>
 	<key>com.apple.authentication-services.allow-authentication-request-any-rpid</key>

 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.corewifi</key>
+	<true/>
+	<key>com.apple.private.corewifi.keychain</key>
+	<true/>
 	<key>com.apple.private.dmd.policy</key>
 	<true/>
 	<key>com.apple.private.dprivacyd.allow</key>
 	<true/>
 	<key>com.apple.private.email</key>
 	<true/>
+	<key>com.apple.private.familycircle</key>
+	<true/>
 	<key>com.apple.private.guided-browsing-target</key>
 	<true/>
 	<key>com.apple.private.hid.client.event-dispatch.internal</key>

 	</array>
 	<key>com.apple.private.webinspector.proxy-application</key>
 	<true/>
+	<key>com.apple.private.webkit.presenting-application-audit-token</key>
+	<true/>
 	<key>com.apple.private.webkit.pushbundle</key>
 	<true/>
 	<key>com.apple.private.webkit.webpush</key>

 		<string>com.apple.AuthenticationServicesCore.AuthenticationServicesAgent.CredentialExchange</string>
 		<string>com.apple.AutoUnlock.AuthenticationHintsProvider</string>
 		<string>com.apple.UserNotifications.OneTimeCodeService</string>
+		<string>com.apple.private.corewifi-xpc</string>
 		<string>com.apple.lsd.xpc</string>
 		<string>com.apple.ManagedSettingsAgent.publisher</string>
 		<string>com.apple.ak.signinwithapple.xpc</string>

```
### ScreenTimeWidgetExtension

> `/Applications/Screen Time.app/PlugIns/ScreenTimeWidgetExtension.appex/ScreenTimeWidgetExtension`

```diff

 		<string>App.InFocus</string>
 		<string>App.MediaUsage</string>
 		<string>App.WebUsage</string>
+		<string>Demo.ScreenTime.AppUsage</string>
+		<string>Demo.ScreenTime.DisplayBacklight</string>
+		<string>Demo.ScreenTime.MediaUsage</string>
+		<string>Demo.ScreenTime.Notifications</string>
+		<string>Demo.ScreenTime.NowPlaying</string>
+		<string>Demo.ScreenTime.WebUsage</string>
 		<string>Device.Display.Backlight</string>
 		<string>Intelligence.Usage</string>
 		<string>Media.NowPlaying</string>

```
### ScreenContinuityShell

> `/Applications/ScreenContinuityShell.app/ScreenContinuityShell`

```diff

 	<true/>
 	<key>com.apple.developer.networking.multicast</key>
 	<true/>
+	<key>com.apple.developer.usernotifications.time-sensitive</key>
+	<true/>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
 	<key>com.apple.managedconfiguration.profiled-access</key>

```
### ScreenTimeSettingsShield

> `/Applications/ScreenTimeSettingsShield.app/ScreenTimeSettingsShield`

```diff

 	<true/>
 	<key>com.apple.backboardd</key>
 	<true/>
+	<key>com.apple.itunesstored.private</key>
+	<true/>
 	<key>com.apple.managedconfiguration.profiled-access</key>
 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.screen-time</key>
+	<true/>
 	<key>com.apple.private.screen-time-settings</key>
 	<true/>
 	<key>com.apple.private.security.container-required</key>

 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.AppDistributionLaunchAngel</string>
+		<string>com.apple.ScreenTimeAgent.private</string>
 		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 	</array>
 	<key>com.apple.springboard.opensensitiveurl</key>

```
### ServicesPaymentAngel

> `/Applications/ServicesPaymentAngel.app/ServicesPaymentAngel`

```diff

 <dict>
 	<key>adi-client</key>
 	<string>409835401</string>
+	<key>application-identifier</key>
+	<string>com.apple.ServicesPaymentAngel</string>
 	<key>com.apple.TapToRadarKit.service-access</key>
 	<true/>
+	<key>com.apple.appleaccount.identity.read</key>
+	<true/>
 	<key>com.apple.authkit.client.internal</key>
 	<true/>
 	<key>com.apple.cdp.followup</key>

 	<true/>
 	<key>com.apple.frontboardservices.display-layout-monitor</key>
 	<true/>
+	<key>com.apple.internal.seserviced.ptattestation</key>
+	<true/>
 	<key>com.apple.keystore.device</key>
 	<true/>
 	<key>com.apple.managedconfiguration.profiled-access</key>
 	<true/>
 	<key>com.apple.mkb.usersession.keybagopaquedata</key>
 	<true/>
+	<key>com.apple.nfcd.assertion.handover</key>
+	<true/>
+	<key>com.apple.nfcd.assertion.tagreading</key>
+	<true/>
+	<key>com.apple.nfcd.hwmanager</key>
+	<true/>
+	<key>com.apple.nfcd.session.reader.internal</key>
+	<true/>
+	<key>com.apple.nfcd.session.se</key>
+	<true/>
 	<key>com.apple.payment.externalized-context</key>
 	<true/>
 	<key>com.apple.private.CoreAuthentication.SPI</key>

 	<true/>
 	<key>com.apple.runningboard.trustedtarget</key>
 	<true/>
+	<key>com.apple.security.attestation.access</key>
+	<true/>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.PassbookUISceneService.remote-ui</string>

 		<string>com.apple.jetpackassetd.xpc</string>
 		<string>com.apple.mobile.keybagd.xpc</string>
 		<string>com.apple.mobile.usermanagerd.xpc</string>
+		<string>com.apple.nfcd.hwmanager</string>
+		<string>com.apple.seserviced</string>
 		<string>com.apple.xpc.amsaccountsd</string>
 	</array>
+	<key>com.apple.seserviced.key</key>
+	<true/>
+	<key>com.apple.seserviced.kmlXpcService</key>
+	<true/>
 	<key>com.apple.springboard.biometricUnlockSuppression</key>
 	<true/>
 	<key>com.apple.springboard.hardware-button-service.button-associated-hint-view</key>
 	<true/>
 	<key>com.apple.springboard.hardware-button-service.event-consumption</key>
 	<true/>
+	<key>com.apple.springboard.opensensitiveurl</key>
+	<true/>
 	<key>com.apple.springboard.remote-alert</key>
 	<true/>
 	<key>com.apple.wallet.banner</key>

```
### Setup

> `/Applications/Setup.app/Setup`

```diff

 	<array>
 		<string>com.apple.ams-identity-verification</string>
 	</array>
+	<key>com.apple.corespeech.uitrainingservice</key>
+	<true/>
 	<key>com.apple.coretelephony.Calls.allow</key>
 	<true/>
 	<key>com.apple.coretelephony.Identity.get</key>

 	<true/>
 	<key>com.apple.generativeexperiences.availabilityService</key>
 	<true/>
+	<key>com.apple.generativeexperiences.availabilityService.waitlistStatus</key>
+	<true/>
 	<key>com.apple.hid.manager.user-access-keyboard</key>
 	<true/>
 	<key>com.apple.homekit.private-spi-access</key>

 		<string>com.apple.MobileAsset.VoiceTriggerRePromptListiPhone15x</string>
 		<string>com.apple.MobileAsset.VoiceTriggerRePromptListiPad</string>
 		<string>com.apple.MobileAsset.UAF.Siri.Understanding</string>
+		<string>com.apple.MobileAsset.UAF.Siri.TextToSpeech</string>
 	</array>
 	<key>com.apple.private.assets.change-daemon-config</key>
 	<true/>

 	<true/>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
+		<key>AppleIntelligenceReporting</key>
+		<dict>
+			<key>Streams</key>
+			<dict>
+				<key>AppleIntelligence.Reporting.Buddy</key>
+				<dict>
+					<key>mode</key>
+					<string>read-write</string>
+				</dict>
+			</dict>
+		</dict>
 		<key>ProactiveAppPrediction</key>
 		<dict>
 			<key>Streams</key>

 		<string>com.apple.sharing.Setup</string>
 		<string>com.apple.sharing.iOSSetup</string>
 	</array>
+	<key>com.apple.siri.VoiceShortcuts.xpc</key>
+	<true/>
 	<key>com.apple.softposreaderd.provision</key>
 	<true/>
 	<key>com.apple.softposreaderd.unifiedreader</key>
 	<true/>
 	<key>com.apple.springboard.alertItemsSuppression</key>
 	<true/>
+	<key>com.apple.springboard.disableCloseToLock</key>
+	<true/>
 	<key>com.apple.springboard.disallowControlCenter</key>
 	<true/>
 	<key>com.apple.springboard.disallowNotificationCenter</key>

```
### SharingUIService

> `/Applications/SharingUIService.app/SharingUIService`

```diff

 	<true/>
 	<key>com.apple.private.hid.client.event-dispatch.internal</key>
 	<true/>
+	<key>com.apple.private.network.socket-delegate</key>
+	<true/>
 	<key>com.apple.private.tcc.allow</key>
 	<array>
 		<string>kTCCServiceAddressBook</string>

```
### SharingViewService

> `/Applications/SharingViewService.app/SharingViewService`

```diff

 	<true/>
 	<key>com.apple.cards.all-access</key>
 	<true/>
+	<key>com.apple.cdp.followup</key>
+	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
 	<key>com.apple.cdp.utility</key>

 	<array>
 		<string>com.apple.ams-identity-verification</string>
 	</array>
+	<key>com.apple.corespeech.uitrainingservice</key>
+	<true/>
 	<key>com.apple.developer.device-information.user-assigned-device-name</key>
 	<true/>
 	<key>com.apple.developer.homekit</key>

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.airdrop.client</key>
+	<true/>
 	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>
 	<true/>
 	<key>com.apple.private.applemediaservices</key>

```
### ShazamEventsApp

> `/Applications/ShazamEventsApp.app/ShazamEventsApp`

```diff

 	<true/>
 	<key>com.apple.private.shazamevents.effective_bundle</key>
 	<true/>
+	<key>com.apple.private.sportskit.client</key>
+	<true/>
 	<key>com.apple.private.swc.system-app</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

 		<string>com.apple.itunescloud.remote-request-execution-service</string>
 		<string>com.apple.private.corewifi-xpc</string>
 		<string>com.apple.appprotectiond.read</string>
+		<string>com.apple.sportsd.xpc</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### ShortcutsUI

> `/Applications/ShortcutsUI.app/ShortcutsUI`

```diff

 	<true/>
 	<key>com.apple.private.alarmkit.bundleIdentifier</key>
 	<string>com.apple.reminders</string>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>

 	<array>
 		<string>com.apple.reminders</string>
 	</array>
+	<key>com.apple.privatecloudcompute.knownRateLimits</key>
+	<true/>
+	<key>com.apple.privatecloudcompute.usage</key>
+	<true/>
 	<key>com.apple.runningboard.assertions.angeltarget</key>
 	<true/>
 	<key>com.apple.runningboard.assertions.shortcuts</key>

 		<string>com.apple.online-auth-agent.xpc</string>
 		<string>com.apple.posterboardservices.dataModel</string>
 		<string>com.apple.posterboardservices.services</string>
+		<string>com.apple.privatecloudcompute</string>
 		<string>com.apple.remindd</string>
 		<string>com.apple.siri.VoiceShortcuts.xpc</string>
 		<string>com.apple.siri.uaf.service</string>

```

### 🆕 Siri AI

> `/Applications/Siri AI.app/Siri AI`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.campo</string>
	<key>aps-connection-initiate</key>
	<true/>
	<key>aps-environment</key>
	<string>development</string>
	<key>com.apple.CommCenter.fine-grained</key>
	<array>
		<string>spi</string>
		<string>phone</string>
	</array>
	<key>com.apple.Contacts.database-allow</key>
	<true/>
	<key>com.apple.CoreRoutine.Application</key>
	<true/>
	<key>com.apple.CoreRoutine.LocationOfInterest</key>
	<true/>
	<key>com.apple.Pasteboard.background-access</key>
	<true/>
	<key>com.apple.QuartzCore.global-capture</key>
	<true/>
	<key>com.apple.QuartzCore.secure-mode</key>
	<true/>
	<key>com.apple.StatusKit.subscribe.types</key>
	<array>
		<string>com.apple.focus.status</string>
		<string>com.apple.availability</string>
	</array>
	<key>com.apple.SystemConfiguration.SCPreferences-write-access</key>
	<array>
		<string>com.apple.radios.plist</string>
	</array>
	<key>com.apple.UIKit.vends-view-services</key>
	<true/>
	<key>com.apple.accounts.appleaccount.fullaccess</key>
	<true/>
	<key>com.apple.apfs.unlock</key>
	<true/>
	<key>com.apple.app-distribution.private</key>
	<true/>
	<key>com.apple.appprotectiond.guard.access</key>
	<true/>
	<key>com.apple.appprotectiond.read.access</key>
	<true/>
	<key>com.apple.appprotectiond.write.access</key>
	<true/>
	<key>com.apple.arkit.camera-access-private-formats.allow</key>
	<true/>
	<key>com.apple.assistant.analytics-observation</key>
	<true/>
	<key>com.apple.assistant.cdm.client</key>
	<true/>
	<key>com.apple.assistant.client</key>
	<true/>
	<key>com.apple.assistant.security</key>
	<true/>
	<key>com.apple.assistant.settings</key>
	<true/>
	<key>com.apple.assistant.uibridge-service</key>
	<true/>
	<key>com.apple.assistantisland.client</key>
	<true/>
	<key>com.apple.assistantisland.stage-scene</key>
	<true/>
	<key>com.apple.authkit.client.private</key>
	<true/>
	<key>com.apple.avfoundation.allow-identifying-output-device-details</key>
	<true/>
	<key>com.apple.avfoundation.allow-system-wide-context</key>
	<true/>
	<key>com.apple.avfoundation.allows-set-output-device</key>
	<true/>
	<key>com.apple.backboard.displaybrightness</key>
	<true/>
	<key>com.apple.backboardd.cancelsTouchesInHostedContent</key>
	<true/>
	<key>com.apple.backboardd.hostCanRequireTouchesFromHostedContent</key>
	<true/>
	<key>com.apple.backlight.disable_wake_gesture_assertion</key>
	<true/>
	<key>com.apple.backlight.force_active_assertion</key>
	<true/>
	<key>com.apple.backlight.prevent_idle_assertion</key>
	<true/>
	<key>com.apple.bannerkit.post</key>
	<true/>
	<key>com.apple.bluetooth.system</key>
	<true/>
	<key>com.apple.bulletinboard.observer</key>
	<true/>
	<key>com.apple.bulletinboard.settings</key>
	<true/>
	<key>com.apple.caraccessoryframework.gatekeeper</key>
	<true/>
	<key>com.apple.carousel.flashlight.access</key>
	<true/>
	<key>com.apple.carousel.nonmatchingsessions</key>
	<true/>
	<key>com.apple.chrono.controlcenter</key>
	<true/>
	<key>com.apple.chrono.controls</key>
	<true/>
	<key>com.apple.chrono.widgetRenderer</key>
	<true/>
	<key>com.apple.chronoservices</key>
	<true/>
	<key>com.apple.clarityboard.shows-scene</key>
	<true/>
	<key>com.apple.conversation-intelligence.availability</key>
	<true/>
	<key>com.apple.conversation-intelligence.recap</key>
	<true/>
	<key>com.apple.coreaudio.allow-amr-decode</key>
	<true/>
	<key>com.apple.coreduetd.allow</key>
	<true/>
	<key>com.apple.coreduetd.context</key>
	<true/>
	<key>com.apple.coreduetd.people</key>
	<true/>
	<key>com.apple.coremedia.allow-mpeg4streaming</key>
	<true/>
	<key>com.apple.coremedia.allow-protected-content-playback</key>
	<true/>
	<key>com.apple.corespeech.corespeechd.xpc</key>
	<true/>
	<key>com.apple.corespotlight.privateindex.unsandboxed</key>
	<true/>
	<key>com.apple.developer.arkit.main-camera-access.allow</key>
	<true/>
	<key>com.apple.developer.carplay-voice-based-conversation</key>
	<true/>
	<key>com.apple.developer.declared-age-range</key>
	<true/>
	<key>com.apple.developer.extension-host.widget-extension</key>
	<true/>
	<key>com.apple.developer.icloud-container-environment</key>
	<string>Production</string>
	<key>com.apple.developer.icloud-container-identifiers</key>
	<array>
		<string>com.apple.notes</string>
	</array>
	<key>com.apple.developer.icloud-services</key>
	<true/>
	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
	<string>com.apple.campo</string>
	<key>com.apple.duet.activityscheduler.allow</key>
	<true/>
	<key>com.apple.duet.expertcenter.consumer</key>
	<true/>
	<key>com.apple.duetexpertd.assistant-actions</key>
	<true/>
	<key>com.apple.facetimemessagestored.service</key>
	<array>
		<string>access-facetime-messaging</string>
	</array>
	<key>com.apple.familycircle.agent</key>
	<true/>
	<key>com.apple.feedbackd.remote-evaluation</key>
	<true/>
	<key>com.apple.filederivatives.derive</key>
	<true/>
	<key>com.apple.filederivatives.list</key>
	<true/>
	<key>com.apple.fileprovider.enumerate</key>
	<true/>
	<key>com.apple.fileprovider.extension-host</key>
	<true/>
	<key>com.apple.fileprovider.fetch-url</key>
	<true/>
	<key>com.apple.findmy.findmylocate.friendshipservice</key>
	<true/>
	<key>com.apple.findmy.findmylocate.locationservice</key>
	<true/>
	<key>com.apple.findmy.findmylocate.settings</key>
	<true/>
	<key>com.apple.frontboard.launchapplications</key>
	<true/>
	<key>com.apple.frontboard.systemappservices</key>
	<true/>
	<key>com.apple.frontboardservices.display-layout-monitor</key>
	<true/>
	<key>com.apple.generativeexperiences.ExternalPartnerCredentialStorage</key>
	<true/>
	<key>com.apple.generativeexperiences.ExternalProviderService</key>
	<true/>
	<key>com.apple.generativeexperiences.agentMediaStore</key>
	<true/>
	<key>com.apple.generativeexperiences.agentSessionStore</key>
	<true/>
	<key>com.apple.generativeexperiences.availabilityService</key>
	<true/>
	<key>com.apple.generativeexperiences.corefollowup</key>
	<true/>
	<key>com.apple.geoanalyticsd.telemetry</key>
	<true/>
	<key>com.apple.icloud.fmfd.access</key>
	<true/>
	<key>com.apple.icloud.searchpartyd.securelocations.access</key>
	<true/>
	<key>com.apple.intelligenceflow.context</key>
	<true/>
	<key>com.apple.intelligenceflow.contextIntelligence</key>
	<true/>
	<key>com.apple.intelligenceflow.contextTool</key>
	<true/>
	<key>com.apple.intelligenceflow.imageretrieval</key>
	<true/>
	<key>com.apple.intelligenceflow.internal</key>
	<true/>
	<key>com.apple.intelligenceflow.orchestrator</key>
	<true/>
	<key>com.apple.intelligenceflow.orchestrator.features</key>
	<array>
		<string>executable-session</string>
		<string>debugging</string>
		<string>side-channel-debugging</string>
		<string>transcript-manipulation</string>
	</array>
	<key>com.apple.intelligenceflow.querydecoration</key>
	<true/>
	<key>com.apple.intelligenceflow.quota</key>
	<true/>
	<key>com.apple.intelligenceflow.toolbox</key>
	<true/>
	<key>com.apple.intelligenceflow.transcript-entity-querying</key>
	<true/>
	<key>com.apple.intelligenceflow.transcript-entity-querying.query-all-groups</key>
	<true/>
	<key>com.apple.intelligenceflow.uiContext</key>
	<true/>
	<key>com.apple.intelligenceplatform.EntityResolution</key>
	<true/>
	<key>com.apple.intelligenceplatform.Knosis</key>
	<true/>
	<key>com.apple.intelligenceplatform.View</key>
	<true/>
	<key>com.apple.intelligenceplatform.knosis.indexes.read-only</key>
	<array>
		<string>stableGraphIndex</string>
		<string>eventGraphIndex</string>
		<string>liveGlobalKnowledgeIndex</string>
		<string>staticGlobalKnowledgeIndex</string>
		<string>ontologyIndex</string>
	</array>
	<key>com.apple.intents.extension.discovery</key>
	<true/>
	<key>com.apple.intents.intents-image-service</key>
	<true/>
	<key>com.apple.intents.uiextension.discovery</key>
	<true/>
	<key>com.apple.itunesstored.lookup</key>
	<true/>
	<key>com.apple.itunesstored.private</key>
	<true/>
	<key>com.apple.keystore.allow.background-processing-assertions</key>
	<true/>
	<key>com.apple.keystore.device</key>
	<true/>
	<key>com.apple.keystore.lockassertion</key>
	<true/>
	<key>com.apple.linkd.registry</key>
	<true/>
	<key>com.apple.linkd.transcript.privileged</key>
	<true/>
	<key>com.apple.locationd.authorizeapplications</key>
	<true/>
	<key>com.apple.locationd.effective_bundle</key>
	<true/>
	<key>com.apple.locationd.time_zone</key>
	<true/>
	<key>com.apple.locationd.usage_oracle</key>
	<true/>
	<key>com.apple.mediaanalysisd.client</key>
	<true/>
	<key>com.apple.mediaremote.remote-control-discovery</key>
	<true/>
	<key>com.apple.mkb.usersession.info</key>
	<true/>
	<key>com.apple.mobileassetd.v2</key>
	<true/>
	<key>com.apple.mobilemail.mailservices</key>
	<true/>
	<key>com.apple.modelmanager.inference</key>
	<true/>
	<key>com.apple.nano.nanoregistry.generalaccess</key>
	<true/>
	<key>com.apple.nano.nanoresourcegrabber</key>
	<true/>
	<key>com.apple.pegasus.context</key>
	<true/>
	<key>com.apple.photos.bourgeoisie</key>
	<true/>
	<key>com.apple.powerd.lowpowermode.allow</key>
	<true/>
	<key>com.apple.private.CacheDelete</key>
	<array>
		<string>CLIENT_ENTITLEMENT</string>
		<string>PURGE_ENTITLEMENT</string>
		<string>CANCEL_PURGE_ENTITLEMENT</string>
	</array>
	<key>com.apple.private.CallHistory.read</key>
	<true/>
	<key>com.apple.private.ClipServices</key>
	<true/>
	<key>com.apple.private.CoreAuthentication.BackgroundUI</key>
	<true/>
	<key>com.apple.private.InstallCoordination.allowed</key>
	<true/>
	<key>com.apple.private.MobileContainerManager.allowed</key>
	<true/>
	<key>com.apple.private.MobileContainerManager.otherIdLookup</key>
	<true/>
	<key>com.apple.private.Safari.History</key>
	<true/>
	<key>com.apple.private.WebClips.read-write</key>
	<true/>
	<key>com.apple.private.accounts.allaccounts</key>
	<true/>
	<key>com.apple.private.appintents-attribution-override</key>
	<true/>
	<key>com.apple.private.appintents-bundle-absolute-paths</key>
	<array>
		<string>/System/Library/PrivateFrameworks/SpotlightUIShared.framework</string>
		<string>/System/Library/PrivateFrameworks/SearchUI.framework</string>
		<string>/System/Library/PrivateFrameworks/SiriSharedUI.framework/</string>
	</array>
	<key>com.apple.private.appintents.allowed-bundle-identifiers</key>
	<array>
		<string>com.apple.mobileslideshow</string>
	</array>
	<key>com.apple.private.appintents.connection</key>
	<true/>
	<key>com.apple.private.appintents.extension-host</key>
	<true/>
	<key>com.apple.private.appintents.trusted-entity-identifier</key>
	<true/>
	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>
	<true/>
	<key>com.apple.private.applemediaservices</key>
	<true/>
	<key>com.apple.private.application-service-browse</key>
	<true/>
	<key>com.apple.private.appstorecomponents</key>
	<true/>
	<key>com.apple.private.appstorecomponents.media-client-id</key>
	<string>com.apple.Siri.app</string>
	<key>com.apple.private.appstorecomponents.media-client-version</key>
	<string>1</string>
	<key>com.apple.private.arkit.authorization</key>
	<array>
		<string>eyeTracking</string>
		<string>handTracking</string>
	</array>
	<key>com.apple.private.assets.accessible-asset-types</key>
	<array>
		<string>com.apple.MobileAsset.TempMorphunData</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriUnderstandingNL</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriUnderstandingNLOverrides</string>
		<string>com.apple.MobileAsset.SpotlightResources</string>
		<string>com.apple.MobileAsset.LinguisticData</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriUnderstandingAttentionAssets</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriDictationAssets</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriUnderstandingAsrHammer</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriExperienceCam</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriInferredHelpfulness</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriTextToSpeech</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriUnderstandingAsrAssistant</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriFindMyConfigurationFiles</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriUnderstandingAsrUaap</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriUnderstandingMorphun</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriDialogAssets</string>
		<string>com.apple.MobileAsset.UAF.Siri.TextToSpeech</string>
	</array>
	<key>com.apple.private.assets.bypass-asset-types-check</key>
	<true/>
	<key>com.apple.private.attentionawareness</key>
	<true/>
	<key>com.apple.private.attentionawareness.poll</key>
	<true/>
	<key>com.apple.private.attribution.implicitly-assumed-identity</key>
	<dict>
		<key>type</key>
		<string>bundleID</string>
		<key>value</key>
		<string>com.apple.SiriApp</string>
	</dict>
	<key>com.apple.private.biome.client-identifier</key>
	<string>com.apple.CampoApp</string>
	<key>com.apple.private.biome.read-only</key>
	<array>
		<string>Accessibility.ReduceMotion</string>
		<string>Accessibility.ReduceTransparency</string>
		<string>Accessibility.ColorFilters</string>
		<string>Accessibility.SmartInvert</string>
		<string>Accessibility.VoiceOver</string>
		<string>Accessibility.Zoom</string>
		<string>Accessibility.VoiceControl</string>
		<string>Accessibility.Contrast</string>
		<string>Accessibility.ClassicInvert</string>
		<string>Accessibility.WhitePoint</string>
		<string>App.InFocus</string>
		<string>App.Install</string>
		<string>AskToBuy</string>
		<string>CarPlay.Connected</string>
		<string>Clock.Alarm</string>
		<string>Family.ScreenTime.ChildState</string>
		<string>Device.Display.AlwaysOn</string>
		<string>Device.Display.Appearance</string>
		<string>Device.Display.NightShift</string>
		<string>Device.ScreenLocked</string>
		<string>Device.SilentMode</string>
		<string>Device.Display.TrueTone</string>
		<string>Device.Power.EnergyMode</string>
		<string>Device.Wireless.AirplaneMode</string>
		<string>Device.Wireless.BluetoothPowerEnabled</string>
		<string>Device.Wireless.CellularDataEnabled</string>
		<string>Device.Wireless.WiFiAvailabilityStatus</string>
		<string>Media.NowPlaying</string>
		<string>Motion.Activity</string>
		<string>ScreenTimeRequest</string>
		<string>UserFocus.ComputedMode</string>
		<string>UserFocusComputedMode</string>
		<string>IntelligenceFlow.Transcript.Datastream</string>
		<string>SiriExecution</string>
		<string>AppLaunch</string>
		<string>AppIntent</string>
	</array>
	<key>com.apple.private.biome.read-write</key>
	<array>
		<string>Siri.PostSiriEngagement</string>
		<string>PostSiriEngagement</string>
		<string>Motion.ObservedBehavior</string>
		<string>Motion.TripSegment</string>
		<string>Siri.FeedbackLearning.UserInteractions</string>
		<string>IntelligenceEngine.Interaction.Donation</string>
		<string>GenerativeModels.GenerativeFunctions.Instrumentation</string>
		<string>GenerativeModels.GenerativeFunctions.Events</string>
		<string>GenerativeModels.GenerativeFunctions.ModelIO</string>
		<string>AppleIntelligence.Reporting.Invocation.Step</string>
		<string>IntelligenceFlow.Telemetry</string>
		<string>IntelligenceFlow.ResponseGeneration</string>
		<string>IntelligenceFlow.ExecutorTelemetry</string>
		<string>Intelligence.Usage</string>
	</array>
	<key>com.apple.private.bmk.allow</key>
	<true/>
	<key>com.apple.private.calendar.allow-integrations</key>
	<true/>
	<key>com.apple.private.calendar.allow-suggestions</key>
	<true/>
	<key>com.apple.private.canGetAppLinkInfo</key>
	<true/>
	<key>com.apple.private.contacts</key>
	<true/>
	<key>com.apple.private.contactsui</key>
	<true/>
	<key>com.apple.private.coreaudio.borrowaudiosession.allow</key>
	<true/>
	<key>com.apple.private.corerecents</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.coreservices.canopenactivity</key>
	<true/>
	<key>com.apple.private.corespotlight.internal</key>
	<true/>
	<key>com.apple.private.corespotlight.search.internal</key>
	<true/>
	<key>com.apple.private.corespotlight.sender</key>
	<true/>
	<key>com.apple.private.corewifi</key>
	<true/>
	<key>com.apple.private.dmd.emergency-mode</key>
	<true/>
	<key>com.apple.private.dmd.policy</key>
	<true/>
	<key>com.apple.private.donotdisturb.mode.assertion.client-identifiers</key>
	<array>
		<string>com.apple.siri.Settings</string>
	</array>
	<key>com.apple.private.donotdisturb.mode.assertion.user-requested.client-identifiers</key>
	<array>
		<string>com.apple.siri.Settings</string>
	</array>
	<key>com.apple.private.donotdisturb.state.request.client-identifiers</key>
	<array>
		<string>com.apple.siri.Settings</string>
	</array>
	<key>com.apple.private.donotdisturb.state.updates.client-identifiers</key>
	<array>
		<string>com.apple.siri.Settings</string>
	</array>
	<key>com.apple.private.externalaccessory.showallaccessories</key>
	<true/>
	<key>com.apple.private.familycircle</key>
	<true/>
	<key>com.apple.private.feedback.centralized-feedback</key>
	<true/>
	<key>com.apple.private.feedback.drafting</key>
	<true/>
	<key>com.apple.private.generativesearch.client.search</key>
	<true/>
	<key>com.apple.private.hid.client.event-dispatch.internal</key>
	<true/>
	<key>com.apple.private.hid.client.event-monitor</key>
	<true/>
	<key>com.apple.private.imcore.imagent</key>
	<true/>
	<key>com.apple.private.imcore.imdpersistence.database-access</key>
	<true/>
	<key>com.apple.private.imcore.spi.database-access</key>
	<true/>
	<key>com.apple.private.ind.client</key>
	<true/>
	<key>com.apple.private.intelligenceflow.group-identifier</key>
	<string>com.apple.intelligenceflow</string>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>SpotlightEngagementData</key>
		<dict>
			<key>Streams</key>
			<array>
				<string>App.InFocus</string>
				<string>App.Intent</string>
				<string>SystemSettings.SearchTerms</string>
				<string>Media.NowPlaying</string>
			</array>
		</dict>
		<key>com.apple.spotlightui</key>
		<dict>
			<key>Search</key>
			<array>
				<string>Global</string>
				<string>SiriTranscript</string>
				<string>SiriTranscriptConversation</string>
				<string>Mail</string>
				<string>DraftMail</string>
				<string>MailAttachment</string>
				<string>Note</string>
				<string>Message</string>
			</array>
		</dict>
		<key>generativesearch</key>
		<dict>
			<key>Search</key>
			<array>
				<string>SiriTranscript</string>
				<string>SiriTranscriptConversation</string>
				<string>UnknownEntityType</string>
			</array>
		</dict>
		<key>iftool.dump-stream</key>
		<dict>
			<key>Streams</key>
			<array>
				<string>IntelligenceFlow.Telemetry</string>
				<string>IntelligenceFlow.ResponseGeneration</string>
				<string>IntelligenceFlow.ExecutorTelemetry</string>
			</array>
		</dict>
	</dict>
	<key>com.apple.private.intelligenceplatform.views.read-only</key>
	<array>
		<string>siriRemembers</string>
		<string>visualIdentifier</string>
		<string>nerdSummary</string>
		<string>behavioralPopularitySignals</string>
		<string>nerdEmbeddingsPeopleTable</string>
		<string>peopleAliasECR</string>
		<string>entitySummary</string>
		<string>entityAliasECR</string>
		<string>entitySubgraph</string>
		<string>peopleSubgraph</string>
		<string>appleMusicEventSubgraph</string>
		<string>appleMusicEventMap</string>
		<string>people</string>
		<string>eventSubgraph</string>
		<string>relevance</string>
		<string>inferenceFeaturesECR</string>
		<string>appEntityRelevanceRanking</string>
		<string>personEntityRelevanceRanking</string>
		<string>loiEntityRelevanceRanking</string>
		<string>defaultResolverInteractions</string>
		<string>bundleIdMap</string>
		<string>ifContextSubgraph</string>
		<string>entitySimilarityFeatures</string>
	</array>
	<key>com.apple.private.iokit.powersource-control</key>
	<true/>
	<key>com.apple.private.kernel.override-cpumon</key>
	<true/>
	<key>com.apple.private.librarian.container-proxy</key>
	<true/>
	<key>com.apple.private.logging.diagnostic</key>
	<true/>
	<key>com.apple.private.managed-settings.effective-read</key>
	<true/>
	<key>com.apple.private.metadata.exattrs</key>
	<true/>
	<key>com.apple.private.mobileinstall.allowedSPI</key>
	<array>
		<string>UninstallForLaunchServices</string>
	</array>
	<key>com.apple.private.mobiletimerd</key>
	<true/>
	<key>com.apple.private.multiuserservices.session-claim.implicit-redemption</key>
	<true/>
	<key>com.apple.private.network.socket-delegate</key>
	<true/>
	<key>com.apple.private.network.system-token-fetch</key>
	<true/>
	<key>com.apple.private.nsurlsession.set-task-priority</key>
	<true/>
	<key>com.apple.private.parsec.default-client</key>
	<string>com.apple.campo</string>
	<key>com.apple.private.persona.read</key>
	<true/>
	<key>com.apple.private.photos.allowcollectionshare</key>
	<true/>
	<key>com.apple.private.photos.allowlibraryupgrade</key>
	<true/>
	<key>com.apple.private.photos.service.internal.cloud</key>
	<true/>
	<key>com.apple.private.photos.service.librarymanagement</key>
	<true/>
	<key>com.apple.private.remindd</key>
	<dict>
		<key>userInteractive</key>
		<true/>
	</dict>
	<key>com.apple.private.replay-kit</key>
	<true/>
	<key>com.apple.private.safariviewcontroller.custom-network-attribution-capable</key>
	<true/>
	<key>com.apple.private.sandbox.profile:embedded</key>
	<string>temporary-sandbox</string>
	<key>com.apple.private.screen-time</key>
	<true/>
	<key>com.apple.private.screen-time-settings</key>
	<true/>
	<key>com.apple.private.screentime-downtime</key>
	<true/>
	<key>com.apple.private.screentime-setup</key>
	<true/>
	<key>com.apple.private.security.arkit</key>
	<array>
		<string>allowImmersiveExemption</string>
	</array>
	<key>com.apple.private.security.no-container</key>
	<true/>
	<key>com.apple.private.security.restricted-application-groups</key>
	<array>
		<string>group.com.apple.intelligenceflow</string>
		<string>group.com.apple.tipsnext</string>
	</array>
	<key>com.apple.private.security.storage.AppDataContainers</key>
	<true/>
	<key>com.apple.private.security.storage.IntelligencePlatform</key>
	<true/>
	<key>com.apple.private.security.storage.Messages</key>
	<true/>
	<key>com.apple.private.security.storage.MessagesMetaData</key>
	<true/>
	<key>com.apple.private.security.storage.MobileDocuments</key>
	<true/>
	<key>com.apple.private.security.storage.Notes</key>
	<true/>
	<key>com.apple.private.security.storage.PhotosLibraries</key>
	<true/>
	<key>com.apple.private.security.storage.SiriInference</key>
	<true/>
	<key>com.apple.private.security.storage.SiriVocabulary</key>
	<true/>
	<key>com.apple.private.security.storage.Spotlight</key>
	<true/>
	<key>com.apple.private.security.storage.Weather</key>
	<true/>
	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
	<true/>
	<key>com.apple.private.security.storage.triald</key>
	<true/>
	<key>com.apple.private.sessionkit.listener</key>
	<true/>
	<key>com.apple.private.sessionkit.presentationObserver</key>
	<true/>
	<key>com.apple.private.sessionkit.prominentPresentationAssertionRequester</key>
	<true/>
	<key>com.apple.private.sharing.unlock-manager</key>
	<true/>
	<key>com.apple.private.siriappintentsd.orchestrator</key>
	<true/>
	<key>com.apple.private.sleepd</key>
	<true/>
	<key>com.apple.private.sociallayer.highlights</key>
	<true/>
	<key>com.apple.private.sportskit.client</key>
	<true/>
	<key>com.apple.private.subscriptionservice.all-sources.read-only</key>
	<true/>
	<key>com.apple.private.subscriptionservice.internal</key>
	<true/>
	<key>com.apple.private.suggestions.contacts</key>
	<true/>
	<key>com.apple.private.suggestions.events</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceAddressBook</string>
		<string>kTCCServiceCalendar</string>
		<string>kTCCServiceCamera</string>
		<string>kTCCServiceFaceID</string>
		<string>kTCCServiceMediaLibrary</string>
		<string>kTCCServiceMicrophone</string>
		<string>kTCCServiceReminders</string>
		<string>kTCCServicePhotos</string>
		<string>kTCCServicePhotosAdd</string>
		<string>kTCCServiceWillow</string>
	</array>
	<key>com.apple.private.tcc.allow.overridable</key>
	<array>
		<string>kTCCServiceCalendar</string>
		<string>kTCCServiceAddressBook</string>
	</array>
	<key>com.apple.private.tcc.manager.access.modify</key>
	<array>
		<string>kTCCServiceSiri</string>
	</array>
	<key>com.apple.private.tcc.manager.access.read</key>
	<array>
		<string>kTCCServiceAll</string>
	</array>
	<key>com.apple.private.ubiquity-additional-kvstore-identifiers</key>
	<array>
		<string>com.apple.weather</string>
	</array>
	<key>com.apple.private.usernotifications.bundle-identifiers</key>
	<array>
		<string>com.apple.siri.NotificationSource</string>
	</array>
	<key>com.apple.private.usernotifications.settings</key>
	<array>
		<string>read</string>
	</array>
	<key>com.apple.private.userprofiles.read</key>
	<true/>
	<key>com.apple.private.vfs.open-by-id</key>
	<true/>
	<key>com.apple.private.wakeboard.display.tap.access</key>
	<true/>
	<key>com.apple.private.xpc.domain-extension</key>
	<true/>
	<key>com.apple.private.xpc.domain-extension.proxy</key>
	<true/>
	<key>com.apple.private.xpc.launchd.per-user-lookup</key>
	<true/>
	<key>com.apple.proactive.ActionPrediction.predictions</key>
	<true/>
	<key>com.apple.proactive.AppPrediction.predictions</key>
	<true/>
	<key>com.apple.proactive.PersonalizationPortrait.Contact</key>
	<true/>
	<key>com.apple.proactive.PersonalizationPortrait.NamedEntity.readOnly</key>
	<true/>
	<key>com.apple.proactive.PersonalizationPortrait.Topic.readOnly</key>
	<true/>
	<key>com.apple.proactive.eventtracker</key>
	<true/>
	<key>com.apple.realitysimulation.can-receive-wolf-hover</key>
	<true/>
	<key>com.apple.rootless.storage.coreduet_knowledge_store</key>
	<true/>
	<key>com.apple.rootless.storage.proactivepredictions</key>
	<true/>
	<key>com.apple.rootless.storage.remotemanagementd</key>
	<true/>
	<key>com.apple.rootless.storage.shortcuts</key>
	<true/>
	<key>com.apple.routined.registration</key>
	<true/>
	<key>com.apple.roya.capture</key>
	<array>
		<string>system</string>
	</array>
	<key>com.apple.runningboard.assertions.angeltarget</key>
	<true/>
	<key>com.apple.runningboard.assertions.angeltarget.campo</key>
	<true/>
	<key>com.apple.runningboard.assertions.frontboard</key>
	<true/>
	<key>com.apple.runningboard.assertions.shortcuts</key>
	<true/>
	<key>com.apple.runningboard.assertions.siri</key>
	<true/>
	<key>com.apple.runningboard.launchprocess</key>
	<true/>
	<key>com.apple.runningboard.posterkit.host</key>
	<true/>
	<key>com.apple.runningboard.process-state</key>
	<true/>
	<key>com.apple.runningboard.terminateprocess</key>
	<true/>
	<key>com.apple.screenshotservices.ssuiservice.showscreenshotui</key>
	<true/>
	<key>com.apple.searchd.appservice</key>
	<true/>
	<key>com.apple.security.application-groups</key>
	<array>
		<string>group.com.apple.weather.internal</string>
		<string>group.tvappservices.container</string>
		<string>group.com.apple.intelligenceflow</string>
		<string>group.com.apple.Maps</string>
		<string>group.com.apple.icloud.fm</string>
		<string>group.com.apple.notes</string>
		<string>group.com.apple.tipsnext</string>
		<string>group.com.apple.sports</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/Applications/</string>
		<string>/Library/WebClips/</string>
		<string>/private/var/containers/Bundle/Application/</string>
		<string>/private/var/MobileAsset/</string>
		<string>/private/var/containers/Shared/SystemGroup/systemgroup.com.apple.configurationprofiles/Library/ConfigurationProfiles/MDMAppManagement.plist</string>
		<string>/private/var/db/assetsubscriptiond/</string>
		<string>/private/var/db/com.apple.countryd/</string>
		<string>/private/var/db/os_eligibility/eligibility.plist</string>
		<string>/private/var/preferences/FeatureFlags/</string>
		<string>/Library/Audio/Tunings/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/CallHistoryDB/</string>
		<string>/Library/com.apple.WatchListKit/</string>
		<string>/Library/ContactsMetadata/</string>
		<string>/Library/DuetExpertCenter/</string>
		<string>/Library/Preferences/com.apple.mobilephone.speeddial.plist</string>
		<string>/Library/SMS/</string>
		<string>/Media/PhotoData/</string>
		<string>/Library/com.apple.ManagedSettings/</string>
		<string>/Library/MessagesMetaData/</string>
		<string>/Library/com.apple.PrivacyDisclosure/</string>
		<string>/Library/Caches/com.apple.countryd/</string>
		<string>/Library/Caches/com.apple.keyboards/</string>
		<string>/Library/Caches/GeoServices/</string>
		<string>/Library/WebClips/</string>
		<string>/Library/Logs/CrashReporter/Assistant/</string>
		<string>/Library/Logs/CrashReporter/VoiceTrigger/</string>
		<string>/Library/com.apple.PrivacyDisclosure/</string>
		<string>/Media/</string>
		<string>/Library/Trial/</string>
		<string>/Library/Mobile Documents/</string>
		<string>/Containers/Shared/AppGroup/</string>
		<string>/Library/DeviceRegistry.state/ActiveDeviceMiniStore.plist</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Media/PhotoData/OutgoingTemp/</string>
		<string>/Library/DeviceRegistry/</string>
		<string>/Library/Application Support/SNLUOverrides.sqlite</string>
		<string>/Library/AddressBook/</string>
		<string>/Library/Application Support/IntelligenceFlow/</string>
		<string>/Library/Application Support/CampoUIInternal/</string>
		<string>/Library/Application Support/SNLUOverrides.sqlite-shm</string>
		<string>/Library/Application Support/SNLUOverrides.sqlite-wal</string>
		<string>/Library/Application Support/SNLUOverrides.sqlite</string>
		<string>/Library/Assistant/</string>
		<string>/Library/Caches/com.apple.AgentCanvasUICore/</string>
		<string>/Library/Caches/com.apple.AppleMediaServices/</string>
		<string>/Library/Caches/com.apple.campo/</string>
		<string>/Library/Caches/com.apple.CampoUIInternal/</string>
		<string>/Library/Caches/com.apple.notes.autoincrement.lock</string>
		<string>/Library/Caches/com.apple.notes.objectcreation.lock</string>
		<string>/Library/Caches/com.apple.Pasteboard/</string>
		<string>/Library/Caches/com.apple.siri.SiriGuideUpdateCache.plist</string>
		<string>/Library/Caches/Saved Application State/com.apple.campo.savedState/</string>
		<string>/Library/Carrier Bundles/</string>
		<string>/Library/Cookies/</string>
		<string>/Library/com.apple.siri.inference/</string>
		<string>/Library/com.apple.WatchListKit/</string>
		<string>/Library/HTTPStorages/com.apple.campo/</string>
		<string>/Library/IntelligencePlatform/</string>
		<string>/Library/LanguageModeling/</string>
		<string>/Library/Logs/com.apple.FeatureStore/</string>
		<string>/Library/Logs/CrashReporter/Assistant/</string>
		<string>/Library/Logs/CrashReporter/VoiceServices/</string>
		<string>/Library/Logs/MediaServices/</string>
		<string>/Library/Metadata/CoreSpotlight/</string>
		<string>/Library/Notes/</string>
		<string>/Library/Saved Application State/com.apple.campo.savedState/</string>
		<string>/Library/Shortcuts/</string>
		<string>/Library/Spotlight/</string>
		<string>/Library/DuetExpertCenter/</string>
		<string>/Library/Weather/</string>
		<string>/Library/com.apple.AppleMediaServices/</string>
		<string>/tmp/</string>
		<string>/Library/com.apple.siri-replay/</string>
		<string>/Media/PhotoData/PhotoCloudSharingData/Caches/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.intelligenceflow.contextTool</string>
		<string>com.apple.intelligenceflow.quota</string>
		<string>com.apple.visualintelligence.visual-action-prediction</string>
		<string>com.apple.ind.xpc</string>
		<string>com.apple.quicklook.UIExtension.viewservice</string>
		<string>com.apple.private.siriappintentsd.orchestrator</string>
		<string>com.apple.generativesearch.server.search</string>
		<string>com.apple.generativeexperiences.corefollowup</string>
		<string>com.apple.generativeexperiences.ExternalProviderService</string>
		<string>com.apple.ManagedSettingsAgent</string>
		<string>com.apple.ManagedSettingsAgent.publisher</string>
		<string>com.apple.thermalMonitor.siriEnabledNote</string>
		<string>com.apple.Feedback.DraftingExtension.viewservice</string>
		<string>com.apple.iCloudQuotaUI.RemoteiCloudQuotaUI.viewservice</string>
		<string>com.apple.conversation-intelligence.service</string>
		<string>com.apple.internal.SpotlightAutomationTester</string>
		<string>com.apple.carousel.flashlightxpcservice</string>
		<string>com.apple.carousel.sessionservice</string>
		<string>com.apple.carousel.navigationservice</string>
		<string>com.apple.iconservices</string>
		<string>com.apple.linkd.application-service</string>
		<string>com.apple.feedbackd.centralized-feedback</string>
		<string>com.apple.watchnotificationsui.alertservice</string>
		<string>com.apple.calendar.EventKitUIRemoteUIExtension.viewservice</string>
		<string>com.apple.securepairingd</string>
		<string>com.apple.linkd.registry</string>
		<string>com.apple.visualintelligence.visual-action-prediction</string>
	</array>
	<key>com.apple.security.exception.mach-register.global-name</key>
	<array>
		<string>com.apple.siri.app</string>
	</array>
	<key>com.apple.security.exception.mach-register.local-name</key>
	<array>
		<string>com.apple.iphone.axserver</string>
		<string>com.apple.assistant.contextprovider.com.apple.campo</string>
	</array>
	<key>com.apple.security.exception.process-info</key>
	<true/>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.AppSupport</string>
		<string>com.apple.cloud.quota</string>
		<string>com.apple.Carousel</string>
		<string>com.apple.DocumentManager.defaults</string>
		<string>com.apple.DuetExpertCenter.AppPredictionExpert</string>
		<string>com.apple.duetexpertd</string>
		<string>com.apple.EmojiPreferences</string>
		<string>com.apple.GenerativeFunctions.GenerativeFunctionsInstrumentation</string>
		<string>com.apple.generativesearch</string>
		<string>com.apple.gms.availability</string>
		<string>com.apple.ids</string>
		<string>com.apple.imessage.bag</string>
		<string>com.apple.ImageIO</string>
		<string>com.apple.messages</string>
		<string>com.apple.messages.nicknames</string>
		<string>com.apple.mobilecal</string>
		<string>com.apple.mobilesafarishared</string>
		<string>com.apple.mobileslideshow</string>
		<string>com.apple.MobileSMS</string>
		<string>com.apple.nano</string>
		<string>com.apple.parsecd</string>
		<string>com.apple.powerlogd</string>
		<string>com.apple.preferences.sounds</string>
		<string>com.apple.purplebuddy</string>
		<string>com.apple.raisetospeak</string>
		<string>com.apple.reverie</string>
		<string>com.apple.SocialLayer</string>
		<string>com.apple.suggestions</string>
		<string>com.apple.SwiftUI</string>
		<string>com.apple.TelephonyUtilities</string>
		<string>com.apple.TTY</string>
		<string>com.apple.UIKit</string>
		<string>com.apple.UpdateCycle</string>
		<string>com.apple.weather.internal</string>
		<string>com.apple.ZoomTouch</string>
		<string>NSArgumentDomain</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.Accessibility</string>
		<string>com.apple.anvil</string>
		<string>com.apple.AppPredictionWidget.defaults</string>
		<string>com.apple.AppStoreComponents</string>
		<string>com.apple.assistant.backedup</string>
		<string>com.apple.assistant.campo</string>
		<string>com.apple.assistant.logging</string>
		<string>com.apple.assistant.public</string>
		<string>com.apple.assistant.settings</string>
		<string>com.apple.assistant.support</string>
		<string>com.apple.assistant</string>
		<string>com.apple.camera</string>
		<string>com.apple.campo</string>
		<string>com.apple.DataDeliveryServices</string>
		<string>com.apple.generativepartnerservicesettings</string>
		<string>com.apple.Gestures</string>
		<string>com.apple.intelligenceplatform</string>
		<string>com.apple.intelligenceflow</string>
		<string>com.apple.itunescloud</string>
		<string>com.apple.keyboard.preferences</string>
		<string>com.apple.keyboard</string>
		<string>com.apple.mobilemail</string>
		<string>com.apple.mobilenotes</string>
		<string>com.apple.mobileslideshow</string>
		<string>com.apple.remindd</string>
		<string>com.apple.searchd</string>
		<string>com.apple.siri.CarBluetooth</string>
		<string>com.apple.siri.generativeassistantsettings</string>
		<string>com.apple.siri.internal</string>
		<string>com.apple.siri.textinput</string>
		<string>com.apple.siri</string>
		<string>com.apple.siri.audio</string>
		<string>com.apple.Music</string>
		<string>com.apple.itunescloud.internal</string>
		<string>com.apple.SiriViewService</string>
		<string>com.apple.Spotlight</string>
		<string>com.apple.SpotlightFoundation</string>
		<string>com.apple.SpotlightResources.Defaults</string>
		<string>com.apple.spotlightui</string>
		<string>com.apple.UIKit.LTSScrolling</string>
		<string>com.apple.voiceservices</string>
		<string>com.apple.PencilKit</string>
		<string>kCFPreferencesAnyApplication</string>
	</array>
	<key>com.apple.security.hardened-process</key>
	<true/>
	<key>com.apple.security.hardened-process.checked-allocations</key>
	<true/>
	<key>com.apple.security.iokit-user-client-class</key>
	<array>
		<string>AGXCommandQueue</string>
		<string>AGXDevice</string>
		<string>AGXDeviceUserClient</string>
		<string>AGXSharedUserClient</string>
		<string>AppleJPEGDriverUserClient</string>
		<string>H11ANEInDirectPathClient</string>
		<string>AppleVirtIONeuralEngineDeviceUserClient</string>
		<string>IOAccelContext</string>
		<string>IOAccelContext2</string>
		<string>IOAccelDevice</string>
		<string>IOAccelDevice2</string>
		<string>IOAccelSharedUserClient</string>
		<string>IOAccelSharedUserClient2</string>
		<string>IOAccelSubmitter2</string>
		<string>IOGPUDeviceUserClient</string>
		<string>IOHIDEventServiceFastPathUserClient</string>
		<string>IOMobileFramebufferUserClient</string>
		<string>IOSurfaceAcceleratorClient</string>
		<string>IOSurfaceRootUserClient</string>
	</array>
	<key>com.apple.security.network.client</key>
	<true/>
	<key>com.apple.security.personal-information.addressbook</key>
	<true/>
	<key>com.apple.security.personal-information.calendars</key>
	<true/>
	<key>com.apple.security.ts.geoservices</key>
	<true/>
	<key>com.apple.security.ts.ipc-posix-sem</key>
	<array>
		<string>hangtelemetryd.onceatboot</string>
	</array>
	<key>com.apple.sharesheet.allow-custom-view</key>
	<true/>
	<key>com.apple.shortcuts.background-running</key>
	<true/>
	<key>com.apple.shortcuts.stepwise-execution</key>
	<true/>
	<key>com.apple.shortcuts.variable-injection</key>
	<true/>
	<key>com.apple.siri.VoiceShortcuts.xpc</key>
	<true/>
	<key>com.apple.siri.activation.service</key>
	<true/>
	<key>com.apple.siri.analytics.assistant</key>
	<array>
		<string>stream.unifiedMessageStream.readonly</string>
	</array>
	<key>com.apple.siri.audiopowerupdate.xpc</key>
	<true/>
	<key>com.apple.siri.client_lite</key>
	<true/>
	<key>com.apple.siri.inference.EntityMatcher.admin</key>
	<true/>
	<key>com.apple.siri.location</key>
	<true/>
	<key>com.apple.siri.orchestration.prescribedaction</key>
	<true/>
	<key>com.apple.siriinferenced</key>
	<true/>
	<key>com.apple.siriknowledged</key>
	<true/>
	<key>com.apple.sirisuggestions.allow</key>
	<true/>
	<key>com.apple.sirisuggestions.application-id</key>
	<string>com.apple.siri</string>
	<key>com.apple.spotlight.entitledattributes</key>
	<true/>
	<key>com.apple.spotlight.photos.entitledattributes</key>
	<true/>
	<key>com.apple.springboard-ui.client</key>
	<true/>
	<key>com.apple.springboard.SBSRequestSpotlightActivationEntitlement</key>
	<true/>
	<key>com.apple.springboard.addApplicationIcon</key>
	<true/>
	<key>com.apple.springboard.addWidgetToTodayView</key>
	<true/>
	<key>com.apple.springboard.app-drag</key>
	<true/>
	<key>com.apple.springboard.appbackgroundstyle</key>
	<true/>
	<key>com.apple.springboard.dimSumService</key>
	<true/>
	<key>com.apple.springboard.display-lookup</key>
	<true/>
	<key>com.apple.springboard.hardware-button-service.event-consumption</key>
	<true/>
	<key>com.apple.springboard.homeScreenIconStyle</key>
	<true/>
	<key>com.apple.springboard.iconTintColor</key>
	<true/>
	<key>com.apple.springboard.lookupFolderPathForIcon</key>
	<true/>
	<key>com.apple.springboard.lowDensityIconLayout</key>
	<true/>
	<key>com.apple.springboard.multitaskingshortcut.performAction</key>
	<true/>
	<key>com.apple.springboard.multiwindow.triggerShowAllWindows</key>
	<true/>
	<key>com.apple.springboard.opensensitiveurl</key>
	<true/>
	<key>com.apple.springboard.openurlinbackground</key>
	<true/>
	<key>com.apple.springboard.openurlswhenlocked</key>
	<true/>
	<key>com.apple.springboard.remote-alert</key>
	<true/>
	<key>com.apple.springboard.shortcutitems.fullaccess</key>
	<true/>
	<key>com.apple.springboard.topButtonFrames</key>
	<true/>
	<key>com.apple.surfboard.allow-scene-requests-while-backgrounded</key>
	<true/>
	<key>com.apple.surfboard.application-service-client</key>
	<true/>
	<key>com.apple.surfboard.chrome-customization</key>
	<true/>
	<key>com.apple.surfboard.disable-auto-show-homeui-when-closed</key>
	<true/>
	<key>com.apple.surfboard.disables-scene-snapshots</key>
	<true/>
	<key>com.apple.surfboard.immersion-client</key>
	<true/>
	<key>com.apple.surfboard.immersive-scene-dismissal</key>
	<true/>
	<key>com.apple.surfboard.launcherservice.client</key>
	<true/>
	<key>com.apple.surfboard.opts-out-of-shared-coordinate-origin</key>
	<true/>
	<key>com.apple.surfboard.placement-client</key>
	<true/>
	<key>com.apple.surfboard.please-dont-kill-me-via-cmd-q</key>
	<true/>
	<key>com.apple.surfboard.scene-rendering-not-clipped</key>
	<true/>
	<key>com.apple.surfboard.scenesession-homeui-auto-show</key>
	<true/>
	<key>com.apple.surfboard.scenesession-updates</key>
	<true/>
	<key>com.apple.surfboard.should-ignore-if-last-scene-for-auto-show-homeui</key>
	<true/>
	<key>com.apple.surfboard.system-elements-assertion-immersive-visible</key>
	<true/>
	<key>com.apple.symptom_analytics.query</key>
	<true/>
	<key>com.apple.symptoms.NetworkOfInterest</key>
	<true/>
	<key>com.apple.telephonyutilities.callservicesd</key>
	<array>
		<string>access-call-providers</string>
	</array>
	<key>com.apple.telephonyutilities.callservicesdaemon.callprovidermanager</key>
	<true/>
	<key>com.apple.trial.client</key>
	<array>
		<string>332</string>
		<string>333</string>
		<string>334</string>
		<string>335</string>
		<string>336</string>
		<string>337</string>
		<string>409</string>
		<string>753</string>
		<string>755</string>
		<string>321</string>
		<string>322</string>
		<string>371</string>
		<string>372</string>
		<string>401</string>
		<string>405</string>
		<string>406</string>
		<string>407</string>
		<string>408</string>
		<string>425</string>
		<string>750</string>
		<string>751</string>
		<string>752</string>
		<string>754</string>
		<string>757</string>
		<string>910</string>
		<string>961</string>
		<string>1000</string>
		<string>1350</string>
		<string>1460</string>
	</array>
	<key>com.apple.trial.status</key>
	<true/>
	<key>com.apple.trial.status.deployment-environment.allow</key>
	<array>
		<integer>0</integer>
	</array>
	<key>com.apple.trial.status.namespace-name.allow</key>
	<array>
		<string>SIRI_AUDIO_LAPSED_MUSIC_USER</string>
	</array>
	<key>com.apple.usermanagerd.persona.fetch</key>
	<true/>
	<key>com.apple.usermanagerd.persona.observer</key>
	<true/>
	<key>com.apple.vfx-provider</key>
	<true/>
	<key>com.apple.visualintelligence.private.visual-action-prediction</key>
	<true/>
	<key>com.apple.visualvoicemail.client</key>
	<true/>
	<key>com.apple.voiceservices.tts.customvoice</key>
	<true/>
	<key>com.apple.voicetrigger.voicetriggerservice</key>
	<true/>
	<key>com.apple.watchlist.private</key>
	<true/>
	<key>com.apple.wifi.manager-access</key>
	<true/>
	<key>fairplay-client</key>
	<string>511712240</string>
	<key>keychain-access-groups</key>
	<array>
		<string>com.apple.Spotlight</string>
		<string>apple</string>
		<string>com.apple.openai</string>
		<string>appleaccount</string>
	</array>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```
### Siri

> `/Applications/Siri.app/Siri`

```diff

 	<array>
 		<string>/System/Library/PrivateFrameworks/SiriSharedUI.framework/</string>
 	</array>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>

 		<string>com.apple.linkd.extension</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.linkd.transcript</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.findmy.findmylocate.friendshipservice</string>
 		<string>com.apple.findmy.findmylocate.settings</string>
 		<string>com.apple.findmy.findmylocate.locationservice</string>

```
### SleepWidgetExtension

> `/Applications/SleepWidgetContainer.app/PlugIns/SleepWidgetExtension.appex/SleepWidgetExtension`

```diff

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/containers/Shared/SystemGroup/systemgroup.com.apple.configurationprofiles/Library/ConfigurationProfiles/UserSettings.plist</string>
+		<string>/private/var/db/com.apple.countryd/</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>

```
### StickerPickerService

> `/Applications/StickerPickerService.app/StickerPickerService`

```diff

 	<true/>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
+	<key>com.apple.generativeexperiences.ExternalProviderService</key>
+	<true/>
 	<key>com.apple.generativeexperiences.availabilityService</key>
 	<true/>
 	<key>com.apple.generativeexperiences.availabilityService.waitlistStatus</key>

 		<string>com.apple.siri.uaf.subscription.service</string>
 		<string>com.apple.mobileassetd.v2</string>
 		<string>com.apple.generativeexperiences.availabilityService</string>
+		<string>com.apple.generativeexperiences.ExternalProviderService</string>
 		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.mobile.usermanagerd.xpc</string>

```
### StickersUltraExtension

> `/Applications/StickersUltra.app/PlugIns/StickersUltraExtension.appex/StickersUltraExtension`

```diff

 	<true/>
 	<key>com.apple.private.hid.client.event-monitor</key>
 	<true/>
+	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
+	<true/>
 	<key>com.apple.private.stickers</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

 	</array>
 	<key>com.apple.security.app-sandbox</key>
 	<true/>
+	<key>com.apple.security.exception.files.absolute-path.read-only</key>
+	<array>
+		<string>/private/var/db/os_eligibility/eligibility.plist</string>
+		<string>/private/var/db/eligibilityd/eligibility.plist</string>
+	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
 	<array>
 		<string>/Library/Caches/PassKit/</string>

```
### StickersUltra

> `/Applications/StickersUltra.app/StickersUltra`

```diff

 	<true/>
 	<key>com.apple.private.hid.client.event-monitor</key>
 	<true/>
+	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
+	<true/>
 	<key>com.apple.private.stickers</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

 	</array>
 	<key>com.apple.security.app-sandbox</key>
 	<true/>
+	<key>com.apple.security.exception.files.absolute-path.read-only</key>
+	<array>
+		<string>/private/var/db/os_eligibility/eligibility.plist</string>
+		<string>/private/var/db/eligibilityd/eligibility.plist</string>
+	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
 	<array>
 		<string>/Library/Caches/PassKit/</string>

```
### StoreDemoViewService

> `/Applications/StoreDemoViewService.app/StoreDemoViewService`

```diff

 	</array>
 	<key>com.apple.private.security.container-required</key>
 	<true/>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.MobileStoreDemo.test</string>
+	</array>
 	<key>com.apple.springboard.remote-alert</key>
 	<true/>
 	<key>platform-application</key>

```
### SupportFlow

> `/Applications/SupportFlow.app/SupportFlow`

```diff

 		<string>com.apple.imagent.embedded.auth</string>
 		<string>com.apple.iphone.axserver-systemwide</string>
 		<string>com.apple.mobileactivationd</string>
+		<string>com.apple.nehelper</string>
 		<string>com.apple.nfcd.hwmanager</string>
 		<string>com.apple.passd.payment</string>
 		<string>com.apple.pearld</string>

```
### Tamale

> `/Applications/Tamale.app/Tamale`

```diff

 	<true/>
 	<key>com.apple.locationd.dynamic_accuracy_reduction</key>
 	<true/>
+	<key>com.apple.locationd.prompt_content_control</key>
+	<true/>
 	<key>com.apple.modelcatalog.full-access</key>
 	<true/>
 	<key>com.apple.modelmanager.inference</key>

```
### WorkoutRemoteViewService

> `/Applications/WorkoutRemoteViewService.app/WorkoutRemoteViewService`

```diff

 	</array>
 	<key>com.apple.sharing.Client</key>
 	<true/>
+	<key>com.apple.springboard.opensensitiveurl</key>
+	<true/>
+	<key>com.apple.springboard.openurlinbackground</key>
+	<true/>
 	<key>platform-application</key>
 	<true/>
 </dict>

```
### WritingToolsUIService

> `/Applications/WritingToolsUIService.app/WritingToolsUIService`

```diff

 	<key>keychain-access-groups</key>
 	<array>
 		<string>com.apple.openai</string>
+		<string>com.apple.snowflake</string>
 	</array>
 </dict>
 </plist>

```
### iCloud+

> `/Applications/iCloud+.app/iCloud+`

```diff

 	<true/>
 	<key>com.apple.springboard.remote-alert</key>
 	<true/>
+	<key>com.apple.surfboard.chrome-customization</key>
+	<true/>
 	<key>platform-application</key>
 	<true/>
 </dict>

```
### usbaudiod

> `/System/Library/Audio/Plug-Ins/usbaudio.bundle/usbaudiod`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>com.apple.private.audio.driver.extrinsic.registration</key>
+	<true/>
 	<key>com.apple.private.kernel.work-interval</key>
 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>

```
### AccessibilityUIServer

> `/System/Library/CoreServices/AccessibilityUIServer.app/AccessibilityUIServer`

```diff

 	<true/>
 	<key>aps-environment</key>
 	<string>serverPreferred</string>
+	<key>com.apple.AXMediaUtilitiesService-access</key>
+	<true/>
 	<key>com.apple.BackBoard.global-mouse-events</key>
 	<true/>
 	<key>com.apple.CommCenter.fine-grained</key>

 	<array>
 		<string>preferences.plist</string>
 	</array>
+	<key>com.apple.TapToRadarKit.service-access</key>
+	<true/>
 	<key>com.apple.accessibility.AccessibilityPersonalVoiceUsageOverride</key>
 	<true/>
 	<key>com.apple.accessibility.AccessibilityUIServer</key>

 	<key>com.apple.developer.user-fonts</key>
 	<array>
 		<string>app-usage</string>
+		<string>font-enumeration</string>
 	</array>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>

 	<array>
 		<string>com.apple.Accessibility</string>
 	</array>
+	<key>com.apple.private.device-configuration.provider.allowed-provider-ids</key>
+	<array>
+		<string>com.apple.accessibility.GuidedAccess</string>
+	</array>
 	<key>com.apple.private.driverkit.driver-access</key>
 	<array>
 		<string>com.apple.private.wifi.driverkit</string>

 	<true/>
 	<key>com.apple.private.xpc.launchd.userspace-reboot</key>
 	<true/>
+	<key>com.apple.relevanced.AudioUnderstanding.classification</key>
+	<true/>
 	<key>com.apple.runningboard.AccessibilityUIServer</key>
 	<true/>
 	<key>com.apple.runningboard.VoiceOver</key>

 	<true/>
 	<key>com.apple.runningboard.launchprocess</key>
 	<true/>
+	<key>com.apple.runningboard.process-state</key>
+	<true/>
 	<key>com.apple.security.application-group</key>
 	<array>
 		<string>group.com.apple.VoiceOver</string>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.AXMediaUtilitiesService</string>
+		<string>com.apple.TapToRadarKit.service</string>
 		<string>com.apple.Feedback.DraftingExtension.viewservice</string>
 		<string>com.apple.extensionkitservice</string>
 		<string>com.apple.feedbackd.centralized-feedback</string>

 	<key>com.apple.security.exception.mach-lookup.local-name</key>
 	<array>
 		<string>com.apple.iphone.axserver</string>
+		<string>com.apple.AXMediaUtilitiesService</string>
 	</array>
 	<key>com.apple.security.exception.mach-register.global-name</key>
 	<array>

 	<true/>
 	<key>com.apple.springboard.system-component-layout-monitoring</key>
 	<true/>
+	<key>com.apple.springboard.system-component-restriction</key>
+	<true/>
 	<key>com.apple.system.diagnostics.iokit-properties</key>
 	<true/>
 	<key>com.apple.systemstatus.domains</key>

```
### assistivetouchd

> `/System/Library/CoreServices/AssistiveTouch.app/assistivetouchd`

```diff

 		<string>com.apple.frontboard.systemappservices</string>
 		<string>com.apple.accessibility.MagnifierAngel.mach</string>
 		<string>com.apple.mediaexperience.endpoint.xpc</string>
+		<string>com.apple.iconservices</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.local-name</key>
 	<array>

 		<string>com.apple.ClarityUI</string>
 		<string>com.apple.purplebuddy</string>
 		<string>com.apple.uikitservices.userInterfaceStyleMode</string>
-		<string>com.apple.mediaaccessibility</string>
 		<string>com.apple.springboard</string>
+		<string>com.apple.assistant.backedup</string>
+		<string>com.apple.gms.availability</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
 		<string>com.apple.assistant.logging</string>
+		<string>com.apple.Accessibility</string>
 		<string>com.apple.Accessibility.Assets</string>
 		<string>com.apple.AssistiveTouch</string>
+		<string>com.apple.mediaaccessibility</string>
 		<string>com.apple.VoiceOverTouch</string>
 		<string>com.apple.ZoomTouch</string>
 	</array>

```
### CarPlay

> `/System/Library/CoreServices/CarPlay.app/CarPlay`

```diff

 	<true/>
 	<key>com.apple.launchservices.clearadvertisingid</key>
 	<true/>
+	<key>com.apple.linkd.registry</key>
+	<true/>
 	<key>com.apple.locationd.accessory_location</key>
 	<true/>
 	<key>com.apple.locationd.effective_bundle</key>
 	<true/>
+	<key>com.apple.manageddeviced.managed-apps.read</key>
+	<true/>
 	<key>com.apple.mediaexperience.endpoint.xpc</key>
 	<true/>
 	<key>com.apple.mediaremote.send-commands</key>

 	<true/>
 	<key>com.apple.private.CarPlayUIServices.status-bar-style</key>
 	<true/>
+	<key>com.apple.private.InstallCoordination.GetAppReplacementSource</key>
+	<true/>
 	<key>com.apple.private.MobileContainerManager.otherIdLookup</key>
 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>

 		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.assistant.request-dispatcher.uibridge-service</string>
 		<string>com.apple.biome.PublicStreamAccessService</string>
+		<string>com.apple.installcoordinationd</string>
+		<string>com.apple.manageddeviced.managed-apps</string>
 		<string>com.apple.chronoservices</string>
 		<string>com.apple.donotdisturb.service</string>
 		<string>com.apple.donotdisturb.service.non-launching</string>

```
### CarPlayTemplateUIHost

> `/System/Library/CoreServices/CarPlayTemplateUIHost.app/CarPlayTemplateUIHost`

```diff

 	<true/>
 	<key>com.apple.launchservices.clearadvertisingid</key>
 	<true/>
+	<key>com.apple.linkd.registry</key>
+	<true/>
 	<key>com.apple.locationd.effective_bundle</key>
 	<true/>
 	<key>com.apple.mediaremote.send-commands</key>

```
### ClarityBoard

> `/System/Library/CoreServices/ClarityBoard.app/ClarityBoard`

```diff

 	<true/>
 	<key>com.apple.managedconfiguration.profiled-access</key>
 	<true/>
+	<key>com.apple.manageddeviced.managed-apps.read</key>
+	<true/>
 	<key>com.apple.mkb.usersession.info</key>
 	<true/>
 	<key>com.apple.mkb.usersession.keybagopaquedata</key>

 	<true/>
 	<key>com.apple.pointerui.service-keep-alive-assertion</key>
 	<true/>
+	<key>com.apple.private.InstallCoordination.GetAppReplacementSource</key>
+	<true/>
 	<key>com.apple.private.InstallCoordination.allowed</key>
 	<true/>
 	<key>com.apple.private.attentionawareness</key>

 	<true/>
 	<key>com.apple.private.avfoundation.capture.nonstandard-client.allow</key>
 	<true/>
+	<key>com.apple.private.biometrickit.allow-bioconvenience</key>
+	<true/>
 	<key>com.apple.private.biometrickit.allow-connect</key>
 	<true/>
 	<key>com.apple.private.biometrickit.allow-default</key>

 		<string>com.apple.backboard.display.services</string>
 		<string>com.apple.backboard.hid.services</string>
 		<string>com.apple.backboard.system-app-server</string>
+		<string>com.apple.bioconvenienced</string>
 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.bulletinboard.observerconnection</string>
 		<string>com.apple.bulletinboard.settingsconnection</string>

 		<string>com.apple.fairplayd.versioned</string>
 		<string>com.apple.dt.xctestd.target</string>
 		<string>com.apple.managedconfiguration.profiled</string>
+		<string>com.apple.manageddeviced.managed-apps</string>
 		<string>com.apple.audio.AudioComponentRegistrar</string>
 		<string>com.apple.coremedia.mediaplaybackd.asset.xpc</string>
 		<string>com.apple.coremedia.mediaplaybackd.player.xpc</string>

```
### CoreServicesUIAgent

> `/System/Library/CoreServices/CoreServicesUIAgent.app/CoreServicesUIAgent`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>com.apple.appprotectiond.guard.access</key>
+	<true/>
+	<key>com.apple.appprotectiond.read.access</key>
+	<true/>
+	<key>com.apple.frontboard.launchapplications</key>
+	<true/>
+	<key>com.apple.manageddeviced.managed-apps.read</key>
+	<true/>
+	<key>com.apple.private.InstallCoordination.AppReplacementRefused</key>
+	<true/>
+	<key>com.apple.private.InstallCoordination.GetAppReplacementSource</key>
+	<true/>
+	<key>com.apple.private.InstallCoordination.ReplaceApp</key>
+	<true/>
+	<key>com.apple.private.InstallCoordination.allowed</key>
+	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
 	<key>com.apple.security.app-sandbox</key>
 	<true/>
+	<key>com.apple.security.exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.lsd.open</string>
+		<string>com.apple.appprotectiond.read</string>
+		<string>com.apple.appprotectiond.guard</string>
+		<string>com.apple.manageddeviced.managed-apps</string>
+	</array>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AGXDeviceUserClient</string>
 		<string>IOSurfaceAcceleratorClient</string>
 		<string>IOSurfaceRootUserClient</string>
 	</array>
+	<key>com.apple.springboard.opensensitiveurl</key>
+	<true/>
+	<key>com.apple.usermanagerd.persona.fetch</key>
+	<true/>
 </dict>
 </plist>
 

```

### 🆕 MobileDevices-0002

> `/System/Library/CoreServices/CoreTypes.bundle/Contents/Library/MobileDevices-0002.bundle/MobileDevices-0002`

- No entitlements *(yet)*

### 🆕 MobileDevices-0004

> `/System/Library/CoreServices/CoreTypes.bundle/Contents/Library/MobileDevices-0004.bundle/MobileDevices-0004`

- No entitlements *(yet)*
### GameOverlayUI

> `/System/Library/CoreServices/GameOverlayUI.app/GameOverlayUI`

```diff

 	<true/>
 	<key>com.apple.private.CallHistory.read</key>
 	<true/>
+	<key>com.apple.private.amsondevicestoraged</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.private.appstorecomponents</key>

 	<true/>
 	<key>com.apple.private.security.storage.CallHistory</key>
 	<true/>
+	<key>com.apple.private.servicesintelligence</key>
+	<true/>
 	<key>com.apple.private.storekit</key>
 	<array>
 		<string>AdvancedPurchase</string>

 	<array>
 		<string>kTCCServiceAddressBook</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.runningboard.assertions.angeltarget</key>
 	<true/>
 	<key>com.apple.runningboard.jetengine</key>

 		<string>com.apple.CallHistorySyncHelper</string>
 		<string>com.apple.callhistoryd.service</string>
 		<string>com.apple.gamepolicyd.app.privileged</string>
+		<string>com.apple.amsondevicestoraged.xpc</string>
 		<string>com.apple.appstorecomponentsd.xpc</string>
 		<string>com.apple.appstored.xpc.jobmanager</string>
 		<string>com.apple.appstored.xpc.request</string>

```
### MusicKitUI

> `/System/Library/CoreServices/MusicKitUI.app/MusicKitUI`

```diff

 	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
+	<key>com.apple.private.biometrickit.allow-default</key>
+	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
 	<key>com.apple.private.in-app-payments</key>

 		<string>com.apple.mobileactivationd</string>
 		<string>com.apple.itunescloud.remote-request-execution-service</string>
 		<string>com.apple.itunescloudd.xpc</string>
+		<string>com.apple.pearld</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

```
### PhotosViewService

> `/System/Library/CoreServices/PhotosViewService.app/PhotosViewService`

```diff

 	<true/>
 	<key>com.apple.private.cloudphotod.access</key>
 	<true/>
+	<key>com.apple.private.coreservices.canmaplsdatabase</key>
+	<true/>
 	<key>com.apple.private.familycircle</key>
 	<true/>
 	<key>com.apple.private.photos.allowassetexpunge</key>

 		<string>com.apple.cloudphotod</string>
 		<string>com.apple.photos.service</string>
 	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.mobileslideshow</string>
+	</array>
 	<key>com.apple.security.hardened-process</key>
 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
 	<key>com.apple.security.hardened-process.no-guard-objects</key>
 	<true/>
+	<key>com.apple.springboard.opensensitiveurl</key>
+	<true/>
 </dict>
 </plist>
 

```
### SpringBoard

> `/System/Library/CoreServices/SpringBoard.app/SpringBoard`

```diff

 	</dict>
 	<key>com.apple.aop.hid-driver.user-client</key>
 	<dict>
+		<key>crane</key>
+		<dict>
+			<key>send-command</key>
+			<dict/>
+		</dict>
 		<key>eclipse</key>
 		<dict>
 			<key>send-command</key>

 			<key>send-command</key>
 			<dict/>
 		</dict>
+		<key>gesture_1</key>
+		<dict>
+			<key>send-command</key>
+			<dict/>
+		</dict>
 		<key>orientation</key>
 		<dict>
 			<key>send-command</key>
 			<dict/>
 		</dict>
+		<key>orientation_1</key>
+		<dict>
+			<key>send-command</key>
+			<dict/>
+		</dict>
+		<key>orientation_2</key>
+		<dict>
+			<key>send-command</key>
+			<dict/>
+		</dict>
 	</dict>
 	<key>com.apple.appleaccount.identity.read</key>
 	<true/>

 		<string>UserSettings</string>
 		<string>Passcode</string>
 	</array>
+	<key>com.apple.manageddeviced.managed-apps.read</key>
+	<true/>
 	<key>com.apple.mediaremote.device-info</key>
 	<true/>
 	<key>com.apple.mediaremote.group-sessions</key>

 	<true/>
 	<key>com.apple.private.CoreAuthentication.SPI</key>
 	<true/>
+	<key>com.apple.private.InstallCoordination.GetAppReplacementSource</key>
+	<true/>
+	<key>com.apple.private.InstallCoordination.ReplaceApp</key>
+	<true/>
 	<key>com.apple.private.InstallCoordination.allowed</key>
 	<true/>
 	<key>com.apple.private.LocalAuthentication.DTO</key>

 	<false/>
 	<key>com.apple.private.airdrop.settings</key>
 	<true/>
+	<key>com.apple.private.allow-background-haptics</key>
+	<true/>
 	<key>com.apple.private.appintents-bundle-absolute-paths</key>
 	<array>
 		<string>/System/Library/PrivateFrameworks/SpringBoardIntents.framework</string>

 	<true/>
 	<key>com.apple.private.iokit.dominoservice</key>
 	<true/>
+	<key>com.apple.private.iokit.powermanagement.read-assertions</key>
+	<true/>
 	<key>com.apple.private.iokit.powersource-control</key>
 	<true/>
 	<key>com.apple.private.iokit.preventSystemSleepSecurityIndicator</key>

 	<true/>
 	<key>com.apple.private.mediaexperience.controlcentervolumeclient.allow</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.queryrecordingclients.allow</key>
+	<true/>
 	<key>com.apple.private.mediaexperience.setsilentmode.allow</key>
 	<true/>
 	<key>com.apple.private.mediaexperience.useindependentinputaudioresourcesession</key>

 		<string>SetCapabilities</string>
 		<string>Lookup</string>
 	</array>
+	<key>com.apple.private.mobileobliteration.secure-erase-state</key>
+	<true/>
 	<key>com.apple.private.mobilesafari.searchengine</key>
 	<true/>
 	<key>com.apple.private.mobilestoredemo.enabledemo</key>

 	<array>
 		<string>kTCCServiceFocusStatus</string>
 		<string>kTCCServiceCamera</string>
+		<string>kTCCServiceSiriAccess</string>
 	</array>
 	<key>com.apple.private.tcc.manager.check-by-audit-token</key>
 	<array>

 		<string>com.apple.mobiletimer</string>
 		<string>com.apple.usernotifications.example</string>
 	</array>
+	<key>com.apple.private.usernotifications.content-extension-host</key>
+	<true/>
 	<key>com.apple.private.usernotifications.coreservice</key>
 	<true/>
 	<key>com.apple.private.usernotifications.event-service</key>
 	<true/>
+	<key>com.apple.private.usernotifications.response-delivery</key>
+	<true/>
 	<key>com.apple.private.usernotifications.settings</key>
 	<array>
 		<string>read</string>

 		<string>com.apple.accessibility.MagnifierAngel.mach</string>
 		<string>com.apple.accessibility.MagnifierAngel</string>
 		<string>com.apple.aa.identity.xpc</string>
+		<string>com.apple.manageddeviced.managed-apps</string>
+		<string>com.apple.mobile.obliteration</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 	<true/>
 	<key>com.apple.springboard.application-removability.proxy</key>
 	<true/>
+	<key>com.apple.springboard.attribute.always-on-policies</key>
+	<true/>
+	<key>com.apple.springboard.attribute.always-on-user-preference</key>
+	<true/>
 	<key>com.apple.springboard.display-lookup</key>
 	<true/>
 	<key>com.apple.springboard.fetchDisplayConfigs</key>

```
### SystemIntents

> `/System/Library/CoreServices/SystemIntents.app/SystemIntents`

```diff

 <dict>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
+	<key>com.apple.private.multiuserservices.session-claim.implicit-redemption</key>
+	<true/>
 	<key>com.apple.private.security.no-container</key>
 	<true/>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>

```
### scrod

> `/System/Library/CoreServices/VoiceOverTouch.app/scrod`

```diff

 	<true/>
 	<key>com.apple.hid.transport.user-access</key>
 	<true/>
+	<key>com.apple.keyboardservices.textreplacement.allow</key>
+	<true/>
 	<key>com.apple.private.MobileContainerManager.lookup</key>
 	<dict>
 		<key>appGroup</key>

 		<string>com.apple.telephonyutilities.callservicesdaemon.callstatecontroller</string>
 		<string>com.apple.commcenter.coretelephony.xpc</string>
 		<string>com.apple.generativeexperiences.summarization</string>
+		<string>com.apple.TextInput.shortcuts</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### vot

> `/System/Library/CoreServices/VoiceOverTouch.app/vot`

```diff

 	<true/>
 	<key>com.apple.accessibility.axassets</key>
 	<true/>
+	<key>com.apple.accessibility.diagnostics.file-draft</key>
+	<true/>
 	<key>com.apple.accessibility.environmentaldosimetry</key>
 	<true/>
 	<key>com.apple.accessibility.image-explorer.client</key>

 		<string>com.apple.tuningtargetd</string>
 		<string>com.apple.accessibility.heard</string>
 		<string>com.apple.accessibility.axassetsd</string>
+		<string>com.apple.accessibility.axassetsd.service</string>
 		<string>com.apple.homepod.axserver-systemwide</string>
 		<string>com.apple.accessibility.BrailleTranslation.BrailleTranslationService</string>
 		<string>com.apple.Carousel.wristmonitor</string>

```

### 🆕 capturesettingsdiagnostics

> `/System/Library/CoreServices/capturesettingsdiagnostics`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.security.application-groups</key>
	<array>
		<string>com.apple.settingshost.diagnostics</string>
	</array>
</dict>
</plist>

```
### osanalyticshelper

> `/System/Library/CoreServices/osanalyticshelper`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>application-identifier</key>
+	<string>com.apple.osanalyticshelper</string>
 	<key>aps-connection-initiate</key>
 	<true/>
 	<key>com.apple.SubmitDiagInfo.tower-access</key>
 	<true/>
+	<key>com.apple.application-identifier</key>
+	<string>com.apple.osanalyticshelper</string>
 	<key>com.apple.coreduetd.allow</key>
 	<true/>
 	<key>com.apple.frontboard.launchapplications</key>

```
### ADAskForExceptionExtension

> `/System/Library/ExtensionKit/Extensions/ADAskForExceptionExtension.appex/ADAskForExceptionExtension`

```diff

 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.enforce-checked-pointer-arithmetic-overflow</key>
+	<true/>
 	<key>com.apple.security.hardened-process.dyld-ro</key>
 	<true/>
-	<key>com.apple.security.hardened-process.enhanced-security-version</key>
-	<integer>1</integer>
+	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
+	<string>2</string>
 	<key>com.apple.security.hardened-process.hardened-heap</key>
 	<true/>
 	<key>com.apple.security.hardened-process.platform-restrictions</key>

```
### ADFollowUpExtension

> `/System/Library/ExtensionKit/Extensions/ADFollowUpExtension.appex/ADFollowUpExtension`

```diff

 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.enforce-checked-pointer-arithmetic-overflow</key>
+	<true/>
 	<key>com.apple.security.hardened-process.dyld-ro</key>
 	<true/>
-	<key>com.apple.security.hardened-process.enhanced-security-version</key>
-	<integer>1</integer>
+	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
+	<string>2</string>
 	<key>com.apple.security.hardened-process.hardened-heap</key>
 	<true/>
 	<key>com.apple.security.hardened-process.platform-restrictions</key>

```
### ASDAgeAssuranceExtension

> `/System/Library/ExtensionKit/Extensions/ASDAgeAssuranceExtension.appex/ASDAgeAssuranceExtension`

```diff

 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.enforce-checked-pointer-arithmetic-overflow</key>
+	<true/>
 	<key>com.apple.security.hardened-process.dyld-ro</key>
 	<true/>
-	<key>com.apple.security.hardened-process.enhanced-security-version</key>
-	<integer>1</integer>
+	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
+	<string>2</string>
 	<key>com.apple.security.hardened-process.hardened-heap</key>
 	<true/>
 	<key>com.apple.security.hardened-process.platform-restrictions</key>

```

### 🆕 AccessibilityDiagnostics

> `/System/Library/ExtensionKit/Extensions/AccessibilityDiagnostics.appex/AccessibilityDiagnostics`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.DiagnosticExtensions.extension</key>
	<true/>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/Accessibility/Diagnostics/</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.Accessibility</string>
		<string>com.apple.VoiceOverTouch</string>
		<string>com.apple.SpeakSelection</string>
		<string>com.apple.accessibility.livespeech</string>
	</array>
</dict>
</plist>

```

### 🆕 AccessoryAppMigration

> `/System/Library/ExtensionKit/Extensions/AccessoryAppMigration.appex/AccessoryAppMigration`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.AccessoryAppMigration</string>
	<key>com.apple.DeviceAccess.private</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.DeviceAccess.xpc</string>
	</array>
</dict>
</plist>

```
### AgeVerificationExtension

> `/System/Library/ExtensionKit/Extensions/AgeVerificationExtension.appex/AgeVerificationExtension`

```diff

 	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
+	<key>com.apple.private.assets.accessible-asset-types</key>
+	<array>
+		<string>com.apple.MobileAsset.Vision.AgeEstimation</string>
+		<string>com.apple.MobileAsset.Vision.FaceLiveliness</string>
+	</array>
+	<key>com.apple.private.biometrickit.allow-connect</key>
+	<true/>
+	<key>com.apple.private.biometrickit.allow-default</key>
+	<true/>
+	<key>com.apple.private.biometrickit.allow-match</key>
+	<true/>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/tmp/com.apple.AppleMediaServices/</string>
+		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_Vision_AgeEstimation/</string>
+		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_Vision_AgeEstimation/</string>
+		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_Vision_FaceLiveliness/</string>
+		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_Vision_FaceLiveliness/</string>
+	</array>
+	<key>com.apple.security.exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.mobileasset.autoasset</string>
+		<string>com.apple.mobileassetd.v2</string>
+		<string>com.apple.modelcatalog.catalog</string>
 	</array>
 </dict>
 </plist>

```

### 🆕 AppDataMigrationExtension

> `/System/Library/ExtensionKit/Extensions/AppDataMigrationExtension.appex/AppDataMigrationExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.CommCenter.fine-grained</key>
	<array>
		<string>spi</string>
	</array>
</dict>
</plist>

```

### 🆕 AppProtectionAppReplacementExtension

> `/System/Library/ExtensionKit/Extensions/AppProtectionAppReplacementExtension.appex/AppProtectionAppReplacementExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.appprotectiond.read.access</key>
	<true/>
	<key>com.apple.appprotectiond.write.access</key>
	<true/>
	<key>com.apple.private.accounts.allaccounts</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.appprotectiond.read</string>
		<string>com.apple.appprotectiond.write</string>
		<string>com.apple.appprotectiond.guard</string>
	</array>
</dict>
</plist>

```

### 🆕 AppReplacement

> `/System/Library/ExtensionKit/Extensions/AppReplacement.appex/AppReplacement`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.tcc.AppReplacement</string>
	<key>com.apple.private.tcc.internal.transfer-authorizations</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.tccd</string>
	</array>
</dict>
</plist>

```

### 🆕 AppReplacementExtension

> `/System/Library/ExtensionKit/Extensions/AppReplacementExtension.appex/AppReplacementExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.siri.VoiceShortcuts.AppReplacementExtension</string>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.siri.VoiceShortcuts.xpc</string>
		<string>com.apple.siriactionsd.xpc</string>
	</array>
	<key>com.apple.shortcuts.app-replacement</key>
	<true/>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```
### AppStoreSettingsAppIntents

> `/System/Library/ExtensionKit/Extensions/AppStoreSettingsAppIntents.appex/AppStoreSettingsAppIntents`

```diff

 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.enforce-checked-pointer-arithmetic-overflow</key>
+	<true/>
 	<key>com.apple.security.hardened-process.dyld-ro</key>
 	<true/>
-	<key>com.apple.security.hardened-process.enhanced-security-version</key>
-	<integer>1</integer>
+	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
+	<string>2</string>
 	<key>com.apple.security.hardened-process.hardened-heap</key>
 	<true/>
 	<key>com.apple.security.hardened-process.platform-restrictions</key>

```
### AppleIntelligenceReportingSELFIngestor

> `/System/Library/ExtensionKit/Extensions/AppleIntelligenceReportingSELFIngestor.appex/AppleIntelligenceReportingSELFIngestor`

```diff

 	<true/>
 	<key>com.apple.private.assets.bypass-asset-types-check</key>
 	<true/>
-	<key>com.apple.private.biome.read-write</key>
+	<key>com.apple.private.biome.read-only</key>
 	<array>
+		<string>AssetDelivery.UAF.AssetSetAlterActivity</string>
+		<string>AssetDelivery.UAF.AssetSetStatus</string>
 		<string>AssetDelivery.UAF.DailyStatus</string>
 	</array>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>

 		<dict>
 			<key>Streams</key>
 			<dict>
+				<key>AssetDelivery.UAF.AssetSetAlterActivity</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+				<key>AssetDelivery.UAF.AssetSetStatus</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>AssetDelivery.UAF.DailyStatus</key>
 				<dict>
 					<key>mode</key>
-					<string>read-write</string>
+					<string>read-only</string>
 				</dict>
 			</dict>
 		</dict>

```
### AskPermissionAskToResponseExtension

> `/System/Library/ExtensionKit/Extensions/AskPermissionAskToResponseExtension.appex/AskPermissionAskToResponseExtension`

```diff

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.applemediaservices</key>
+	<true/>
 	<key>com.apple.private.screen-time-settings</key>
 	<true/>
 	<key>com.apple.private.security.container-required</key>

 		<string>com.apple.askpermissiond</string>
 		<string>com.apple.xpc.amsengagementd</string>
 	</array>
+	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
+		<string>com.apple.askpermissiond</string>
+		<string>com.apple.xpc.amsengagementd</string>
+	</array>
 	<key>com.apple.storekit.client-override</key>
 	<true/>
 </dict>

```
### AskToViewExtension

> `/System/Library/ExtensionKit/Extensions/AskToViewExtension.appex/AskToViewExtension`

```diff

 	<key>com.apple.private.messages.associated-message-extension-bundle-identifiers</key>
 	<array>
 		<string>com.apple.AskToMessagesHost.AskToMessagesExtension</string>
+		<string>com.apple.PeopleMessageService.AskToBuy</string>
 	</array>
 	<key>com.apple.private.screen-time</key>
 	<true/>

```
### AssetMetrics

> `/System/Library/ExtensionKit/Extensions/AssetMetrics.appex/AssetMetrics`

```diff

 		<string>Siri.SELFProcessedEvent</string>
 		<string>Device.KeybagLocked</string>
 		<string>Device.BootSession</string>
+		<string>AppleIntelligence.Reporting.AssetDeliveryLog.Availability</string>
 	</array>
 	<key>com.apple.private.biome.read-write</key>
 	<array>

 				<string>AssetDelivery.UAF.AssetSetAlterActivity</string>
 				<string>Device.KeybagLocked</string>
 				<string>Device.BootSession</string>
+				<string>AppleIntelligence.Reporting.AssetDeliveryLog.Availability</string>
 			</array>
 		</dict>
 	</dict>
+	<key>com.apple.private.security.restricted-application-groups</key>
+	<array>
+		<string>group.com.apple.assistant.shared</string>
+	</array>
 	<key>com.apple.private.softwareupdate.preferences</key>
 	<true/>
 	<key>com.apple.security.app-sandbox</key>
 	<true/>
+	<key>com.apple.security.application-groups</key>
+	<array>
+		<string>group.com.apple.assistant.shared</string>
+	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/Application Support/com.apple.appleintelligencereporting.processing/</string>
+	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/Caches/com.apple.feedbacklogger/</string>

```

### 🆕 AssistantAppReplacementExtension

> `/System/Library/ExtensionKit/Extensions/AssistantAppReplacementExtension.appex/AssistantAppReplacementExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.assistant.domain.preferences.sideappreplacement</key>
	<true/>
	<key>com.apple.assistant.domain.system.settings.access</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.assistant.domain.system.settings.service</string>
	</array>
	<key>com.apple.security.hardened-process</key>
	<true/>
	<key>com.apple.security.hardened-process.checked-allocations</key>
	<true/>
</dict>
</plist>

```
### AudioAppIntentsExtension

> `/System/Library/ExtensionKit/Extensions/AudioAppIntentsExtension.appex/AudioAppIntentsExtension`

```diff

 	<string>com.apple.siri.AudioAppIntentsExtension</string>
 	<key>com.apple.private.appintents-attribution-override</key>
 	<true/>
+	<key>com.apple.security.app-sandbox</key>
+	<true/>
 </dict>
 </plist>
 

```

### 🆕 BTAppDataMigration

> `/System/Library/ExtensionKit/Extensions/BTAppDataMigration.appex/BTAppDataMigration`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.bluetooth.system</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.server.bluetooth.general.xpc</string>
	</array>
</dict>
</plist>

```
### BlackPowderInferenceExtension

> `/System/Library/ExtensionKit/Extensions/BlackPowderInferenceExtension.appex/BlackPowderInferenceExtension`

```diff

 	<key>keychain-access-groups</key>
 	<array>
 		<string>com.apple.openai</string>
+		<string>com.apple.snowflake</string>
 		<string>com.apple.openai.xcode</string>
 	</array>
 </dict>

```

### 🆕 CGIExtension

> `/System/Library/ExtensionKit/Extensions/CGIExtension.appex/CGIExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.CGIExtension</string>
	<key>com.apple.icloudsubscriptionoptimizerd.xpc.client.entitlement.full-access</key>
	<true/>
	<key>com.apple.private.applemediaservices</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.icloudsubscriptionoptimizerd.xpc.client</string>
	</array>
</dict>
</plist>

```

### 🆕 CLAppMigrationExtension

> `/System/Library/ExtensionKit/Extensions/CLAppMigrationExtension.appex/CLAppMigrationExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.locationd.migrateauthorization</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.locationd.synchronous</string>
	</array>
</dict>
</plist>

```

### 🆕 CalendarPosterExtension

> `/System/Library/ExtensionKit/Extensions/CalendarPosterExtension.appex/CalendarPosterExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.QuartzCore.global-capture</key>
	<true/>
	<key>com.apple.QuartzCore.secure-mode</key>
	<true/>
	<key>com.apple.backboardd.hostCanRequireTouchesFromHostedContent</key>
	<true/>
	<key>com.apple.chronoservices</key>
	<true/>
	<key>com.apple.posterkit.provider</key>
	<true/>
	<key>com.apple.private.appintents.extension-mediator.bundle-identifier</key>
	<string>com.apple.Rushmore</string>
	<key>com.apple.private.associated-domains</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.runningboard.assertions.frontboard</key>
	<true/>
	<key>com.apple.runningboard.launchprocess</key>
	<true/>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/Caches/com.apple.chrono/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.chronoservices</string>
	</array>
	<key>com.apple.security.exception.process-info</key>
	<true/>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.mobilecal</string>
	</array>
</dict>
</plist>

```

### 🆕 CallDirectoryAppMigrationExtension

> `/System/Library/ExtensionKit/Extensions/CallDirectoryAppMigrationExtension.appex/CallDirectoryAppMigrationExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.CallKit.call-directory</key>
	<array>
		<string>application-migration</string>
	</array>
	<key>com.apple.developer.app-migration.data-container-access</key>
	<array>
		<string>com.apple</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.CallKit.CallDirectoryMaintenance</string>
	</array>
</dict>
</plist>

```

### 🆕 CallHistoryAppMigrationExtension

> `/System/Library/ExtensionKit/Extensions/CallHistoryAppMigrationExtension.appex/CallHistoryAppMigrationExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.CallHistory.sync.allow</key>
	<true/>
	<key>com.apple.appprotectiond.read.access</key>
	<true/>
	<key>com.apple.developer.app-migration.data-container-access</key>
	<array>
		<string>com.apple</string>
	</array>
	<key>com.apple.private.CallHistory.read-write</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.security.storage.CallHistory</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-write</key>
	<array>
		<string>/private/var/mobile/Library/CallHistoryDB/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/CallHistoryDB/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.CallHistorySyncHelper</string>
	</array>
</dict>
</plist>

```
### CameraMessagesApp

> `/System/Library/ExtensionKit/Extensions/CameraMessagesApp.appex/CameraMessagesApp`

```diff

 		<string>NULL/ActivationPrivateKey</string>
 		<string>NULL/DeviceCertificate</string>
 	</array>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.photos.service.mediaconversion</key>
 	<true/>
 	<key>com.apple.private.security.storage.Photos</key>

```

### 🆕 CarPlayAppDataMigration

> `/System/Library/ExtensionKit/Extensions/CarPlayAppDataMigration.appex/CarPlayAppDataMigration`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.chronoservices</key>
	<true/>
	<key>com.apple.private.CarPlayServices.icon-layout</key>
	<true/>
	<key>com.apple.private.carkit</key>
	<true/>
	<key>com.apple.private.installcoordination.app-data-migration.host</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.CarPlayApp.service</string>
		<string>com.apple.carkit.service</string>
		<string>com.apple.chronoservices</string>
	</array>
</dict>
</plist>

```
### CoreMotionFoundationModelExtension

> `/System/Library/ExtensionKit/Extensions/CoreMotionFoundationModelExtension.appex/CoreMotionFoundationModelExtension`

```diff

 		<!-- Grants access to override assets - deny lists and disabled use case list -->
 		<string>com.apple.MobileAsset.UAF.FM.Overrides</string>
         <string>com.apple.MobileAsset.UAF.CoreMotion.Overrides</string>
-		<!-- grants access to anomaly fm assets -->
-        <string>com.apple.MobileAsset.UAF.MotionAnomalyFM</string>
 	</array>
 
 

 		<!-- Grants access to model assets -->
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_GenerativeModels/purpose_auto/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_CoreMotion_IMUFoundationModel/purpose_auto/</string>
-		<!-- Grants access to anomaly fm assets -->
-		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_MotionAnomalyFM/purpose_auto/</string>
 		<!-- Grants access to override assets - deny lists and disabled use case list -->
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_Overrides/purpose_auto/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_CoreMotion_IMUFoundationModel_Overrides/purpose_auto/</string>

 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_CoreMotion_IMUFoundationModel/</string>
 		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_CoreMotion_IMUFoundationModel/</string>
 
-		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_MotionAnomalyFM/</string>
-		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_MotionAnomalyFM/</string>
-
 		<!-- Grants access to override assets - deny lists and disabled use case list -->
 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
 		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>

```

### 🆕 CoreServicesAppReplacementExtension

> `/System/Library/ExtensionKit/Extensions/CoreServicesAppReplacementExtension.appex/CoreServicesAppReplacementExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.private.coreservices.appmigration.write</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.appprotectiond.read</string>
		<string>com.apple.appprotectiond.guard</string>
		<string>com.apple.lsd.modifydb</string>
	</array>
	<key>com.apple.usermanagerd.persona.fetch</key>
	<true/>
</dict>
</plist>

```

### 🆕 DoNotDisturbAppReplacement

> `/System/Library/ExtensionKit/Extensions/DoNotDisturbAppReplacement.appex/DoNotDisturbAppReplacement`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.private.donotdisturb.modeconfiguration.modify.client-identifiers</key>
	<array>
		<string>com.apple.donotdisturb.DoNotDisturbAppReplacement</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.donotdisturb.service</string>
	</array>
</dict>
</plist>

```
### DocumentAppIntents

> `/System/Library/ExtensionKit/Extensions/DocumentAppIntents.appex/DocumentAppIntents`

```diff

 		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.CoreServices.coreservicesd</string>
+		<string>com.apple.FSEvents</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### DocumentAppShortcuts

> `/System/Library/ExtensionKit/Extensions/DocumentAppShortcuts.appex/DocumentAppShortcuts`

```diff

 		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.CoreServices.coreservicesd</string>
+		<string>com.apple.FSEvents</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### ExclavesInferenceProvider

> `/System/Library/ExtensionKit/Extensions/ExclavesInferenceProvider.appex/ExclavesInferenceProvider`

```diff

 	</array>
 	<key>com.apple.private.assets.accessible-asset-types</key>
 	<array>
+		<string>com.apple.MobileAsset.UAF.IntelligentConversationExtraction</string>
 		<string>com.apple.MobileAsset.UAF.Speech.AutomaticSpeechRecognition</string>
 	</array>
 	<key>com.apple.private.exclaves.conclave-host</key>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/</string>
+		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_IntelligentConversationExtraction/</string>
+		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_IntelligentConversationExtraction/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_Speech_AutomaticSpeechRecognition/</string>
 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_Speech_AutomaticSpeechRecognition/</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.modelcatalog.catalog</string>
+		<string>com.apple.modelmanager.exclaves.test.internal</string>
 	</array>
 	<key>com.apple.security.exception.sysctl.read-only</key>
 	<array>

```

### 🆕 FamilyControlsAppDataMigrationExtension

> `/System/Library/ExtensionKit/Extensions/FamilyControlsAppDataMigrationExtension.appex/FamilyControlsAppDataMigrationExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.FamilyControls.private-client</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.FamilyControlsAgent.private</string>
	</array>
</dict>
</plist>

```
### FamilyOutOfProcessUIExtension

> `/System/Library/ExtensionKit/Extensions/FamilyOutOfProcessUIExtension.appex/FamilyOutOfProcessUIExtension`

```diff

 	<true/>
 	<key>com.apple.private.screen-time</key>
 	<true/>
+	<key>com.apple.private.screen-time-settings</key>
+	<true/>
 	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
 	<true/>
 	<key>com.apple.security.app-sandbox</key>

 		<string>com.apple.familycircle.agent</string>
 		<string>com.apple.ScreenTimeAgent.Contacts</string>
 		<string>com.apple.accessibility.AXSpringBoardServer</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

 		<string>com.apple.family.ageRange.xpc</string>
 		<string>com.apple.ScreenTimeAgent.Contacts</string>
 		<string>com.apple.accessibility.AXSpringBoardServer</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 	</array>
 	<key>com.apple.security.temporary-exception.sbpl</key>
 	<array>

```
### FedAutoEvalPlugin

> `/System/Library/ExtensionKit/Extensions/FedAutoEvalPlugin.appex/FedAutoEvalPlugin`

```diff

 		<string>com.apple.UnifiedAssetFramework</string>
 		<string>com.apple.modelcatalog.ajax</string>
 	</array>
+	<key>com.apple.security.exception.shared-preference.read-write</key>
+	<array>
+		<string>com.apple.priml.crashrecords</string>
+		<string>com.apple.priml.participations</string>
+		<string>com.apple.priml.submissioncooldown</string>
+	</array>
 	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.spotlight.IndexAgent</string>

```
### FedStatsMLHostPlugin

> `/System/Library/ExtensionKit/Extensions/FedStatsMLHostPlugin.appex/FedStatsMLHostPlugin`

```diff

 	<true/>
 	<key>com.apple.modelmanager.inference</key>
 	<true/>
+	<key>com.apple.private.assets.accessible-asset-types</key>
+	<array>
+		<string>com.apple.MobileAsset.LinguisticData</string>
+		<string>com.apple.MobileAsset.UAF.LinguisticData</string>
+	</array>
 	<key>com.apple.private.biome.read-only</key>
 	<array>
 		<string>MediaAnalysis.VideoAnalysis.PerLibrary</string>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/db/com.apple.countryd/</string>
+		<string>/private/var/MobileAsset/AssetsV2/</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>

 		<string>com.apple.biome.PublicStreamAccessService</string>
 		<string>com.apple.biomed</string>
 		<string>com.apple.modelcatalog.catalog</string>
+		<string>com.apple.mobileasset.autoasset</string>
+		<string>com.apple.mobileassetd.v2</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### FedStatsMLHostPluginClassA

> `/System/Library/ExtensionKit/Extensions/FedStatsMLHostPluginClassA.appex/FedStatsMLHostPluginClassA`

```diff

 	<array>
 		<string>CloudKit</string>
 	</array>
+	<key>com.apple.private.assets.accessible-asset-types</key>
+	<array>
+		<string>com.apple.MobileAsset.LinguisticData</string>
+		<string>com.apple.MobileAsset.UAF.LinguisticData</string>
+	</array>
 	<key>com.apple.private.biome.read-only</key>
 	<array>
 		<string>Health.Medications.AddedMed</string>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/db/com.apple.countryd/</string>
+		<string>/private/var/MobileAsset/AssetsV2/</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.private.dprivacyd</string>
 		<string>com.apple.biome.PublicStreamAccessService</string>
 		<string>com.apple.biomed</string>
+		<string>com.apple.mobileasset.autoasset</string>
+		<string>com.apple.mobileassetd.v2</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### FedStatsMLHostPluginClassB

> `/System/Library/ExtensionKit/Extensions/FedStatsMLHostPluginClassB.appex/FedStatsMLHostPluginClassB`

```diff

 	<array>
 		<string>CloudKit</string>
 	</array>
+	<key>com.apple.private.assets.accessible-asset-types</key>
+	<array>
+		<string>com.apple.MobileAsset.LinguisticData</string>
+		<string>com.apple.MobileAsset.UAF.LinguisticData</string>
+	</array>
 	<key>com.apple.private.biome.read-only</key>
 	<array>
 		<string>Moments.Stats.EventData</string>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/db/com.apple.countryd/</string>
+		<string>/private/var/MobileAsset/AssetsV2/</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>

 		<string>com.apple.biome.PublicStreamAccessService</string>
 		<string>com.apple.biomed</string>
 		<string>com.apple.ScreenTimeAgent.communication</string>
+		<string>com.apple.mobileasset.autoasset</string>
+		<string>com.apple.mobileassetd.v2</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### FedStatsPluginDynamic

> `/System/Library/ExtensionKit/Extensions/FedStatsPluginDynamic.appex/FedStatsPluginDynamic`

```diff

 	<true/>
 	<key>com.apple.priml.pfl.Morpheus.allowed</key>
 	<true/>
+	<key>com.apple.private.assets.accessible-asset-types</key>
+	<array>
+		<string>com.apple.MobileAsset.LinguisticData</string>
+		<string>com.apple.MobileAsset.UAF.LinguisticData</string>
+	</array>
 	<key>com.apple.private.cloudkit.masquerade</key>
 	<true/>
 	<key>com.apple.private.cloudkit.setEnvironment</key>

 				</dict>
 			</dict>
 		</dict>
+		<key>Safari-Auto-Dark-Mode</key>
+		<dict>
+			<key>Streams</key>
+			<dict>
+				<key>Safari.AutoDarkMode</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+			</dict>
+		</dict>
 		<key>Safari-Pop-ups</key>
 		<dict>
 			<key>Streams</key>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/db/com.apple.countryd/</string>
+		<string>/private/var/MobileAsset/AssetsV2/</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>

 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.biome.access.system</string>
 		<string>com.apple.modelcatalog.catalog</string>
+		<string>com.apple.mobileasset.autoasset</string>
+		<string>com.apple.mobileassetd.v2</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### FedStatsPluginStatic

> `/System/Library/ExtensionKit/Extensions/FedStatsPluginStatic.appex/FedStatsPluginStatic`

```diff

 	<true/>
 	<key>com.apple.priml.pfl.Morpheus.allowed</key>
 	<true/>
+	<key>com.apple.private.assets.accessible-asset-types</key>
+	<array>
+		<string>com.apple.MobileAsset.LinguisticData</string>
+		<string>com.apple.MobileAsset.UAF.LinguisticData</string>
+	</array>
 	<key>com.apple.private.cloudkit.masquerade</key>
 	<true/>
 	<key>com.apple.private.cloudkit.setEnvironment</key>

 				</dict>
 			</dict>
 		</dict>
+		<key>Safari-Auto-Dark-Mode</key>
+		<dict>
+			<key>Streams</key>
+			<dict>
+				<key>Safari.AutoDarkMode</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+			</dict>
+		</dict>
 		<key>Safari-Pop-ups</key>
 		<dict>
 			<key>Streams</key>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/db/com.apple.countryd/</string>
+		<string>/private/var/MobileAsset/AssetsV2/</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>

 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.biome.access.system</string>
 		<string>com.apple.modelcatalog.catalog</string>
+		<string>com.apple.mobileasset.autoasset</string>
+		<string>com.apple.mobileassetd.v2</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```

### 🆕 FileProviderSupersededAppReplacement

> `/System/Library/ExtensionKit/Extensions/FileProviderSupersededAppReplacement.appex/FileProviderSupersededAppReplacement`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.fileprovider.acl-write</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.fileprovider.superseded-app-replacement</key>
	<true/>
</dict>
</plist>

```
### FindMyIntentsExtension

> `/System/Library/ExtensionKit/Extensions/FindMyIntentsExtension.appex/FindMyIntentsExtension`

```diff

 	<true/>
 	<key>com.apple.icloud.searchpartyd.ownersession</key>
 	<true/>
+	<key>com.apple.locationd.effective_bundle</key>
+	<true/>
+	<key>com.apple.locationd.usage_oracle</key>
+	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
 	<key>com.apple.private.appintents-attribution-override</key>
 	<true/>
 	<key>com.apple.private.appintents.attribution.bundle-identifier</key>
 	<string>com.apple.findmy</string>
+	<key>com.apple.private.application-service-browse</key>
+	<true/>
 	<key>com.apple.private.attribution.implicitly-assumed-identity</key>
 	<dict>
 		<key>type</key>

 	<array>
 		<string>kTCCServiceAddressBook</string>
 	</array>
+	<key>com.apple.private.userprofiles.read</key>
+	<true/>
 	<key>com.apple.security.app-sandbox</key>
 	<true/>
+	<key>com.apple.security.application-groups</key>
+	<array>
+		<string>group.com.apple.icloud.fm</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.findmy.findmylocate.friendshipservice</string>

 		<string>com.apple.icloud.searchpartyuseragent.ownersession</string>
 		<string>com.apple.icloud.searchpartyuseragent.beaconmanager</string>
 		<string>com.apple.icloud.searchpartyuseragent.beaconmanager.simplebeacon</string>
+		<string>com.apple.userprofiles</string>
+	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.findmy</string>
 	</array>
 	<key>com.apple.security.personal-information.addressbook</key>
 	<true/>

 		<string>com.apple.icloud.searchpartyuseragent.ownersession</string>
 		<string>com.apple.icloud.searchpartyuseragent.beaconmanager</string>
 		<string>com.apple.icloud.searchpartyuseragent.beaconmanager.simplebeacon</string>
+		<string>com.apple.userprofiles</string>
+		<string>com.apple.locationd.desktop.synchronous</string>
+		<string>com.apple.locationd.desktop.registration</string>
+		<string>com.apple.CoreLocation.agent</string>
 	</array>
 	<key>com.apple.springboard.openurlinbackground</key>
 	<true/>

```

### 🆕 FontServicesAppReplacementExtension

> `/System/Library/ExtensionKit/Extensions/FontServicesAppReplacementExtension.appex/FontServicesAppReplacementExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.FontServices.UserFontManager</string>
	</array>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```
### GPUIExtension

> `/System/Library/ExtensionKit/Extensions/GPUIExtension.appex/GPUIExtension`

```diff

 	<true/>
 	<key>com.apple.photos.bourgeoisie</key>
 	<true/>
+	<key>com.apple.private.accounts.allaccounts</key>
+	<true/>
 	<key>com.apple.private.appintents.extend-timeout-on-progress-updates</key>
 	<true/>
 	<key>com.apple.private.applemediaservices</key>

 	<true/>
 	<key>com.apple.private.feedback.drafting</key>
 	<true/>
+	<key>com.apple.private.ind.client</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
 		<key>GeneratedImageImageGeneration</key>

 	</array>
 	<key>com.apple.privatecloudcompute.knownRateLimits</key>
 	<true/>
+	<key>com.apple.privatecloudcompute.usage</key>
+	<true/>
 	<key>com.apple.rootless.storage.shortcuts</key>
 	<true/>
 	<key>com.apple.security.app-sandbox</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.ind.xpc</string>
 		<string>com.apple.privatecloudcompute</string>
 		<string>com.apple.photos.ImageConversionService</string>
 		<string>com.apple.assistant.cdm</string>

```
### GenerativeAssistantExtension

> `/System/Library/ExtensionKit/Extensions/GenerativeAssistantExtension.appex/GenerativeAssistantExtension`

```diff

 	<array>
 		<string>apple</string>
 		<string>com.apple.openai</string>
+		<string>com.apple.snowflake</string>
 	</array>
 	<key>platform-application</key>
 	<true/>

```
### GenerativeExperiencesSafetyInferenceProvider

> `/System/Library/ExtensionKit/Extensions/GenerativeExperiencesSafetyInferenceProvider.appex/GenerativeExperiencesSafetyInferenceProvider`

```diff

 		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_GenerativeModels/</string>
 		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
 		<string>/private/var/mobile/Library/com.apple.modelcatalog/sideload/</string>
+		<string>/private/var/db/assetsubscriptiond/</string>
 		<string>/private/var/db/com.apple.countryd/</string>
 		<string>/private/var/db/os_eligibility/eligibility.plist</string>
 	</array>

```

### 🆕 HomeDeveloperSettingsIntents

> `/System/Library/ExtensionKit/Extensions/HomeDeveloperSettingsIntents.appex/HomeDeveloperSettingsIntents`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.private.appintents.attribution.bundle-identifier</key>
	<string>com.apple.Preferences</string>
</dict>
</plist>

```
### InferenceProviderService

> `/System/Library/ExtensionKit/Extensions/InferenceProviderService.appex/InferenceProviderService`

```diff

 	<true/>
 	<key>com.apple.devicecheck.extension-client</key>
 	<true/>
+	<key>com.apple.generativeexperiences.availabilityService</key>
+	<true/>
+	<key>com.apple.generativeexperiences.availabilityService.updateVersionGatingRules</key>
+	<true/>
 	<key>com.apple.keystore.sik.access</key>
 	<true/>
 	<key>com.apple.mobileactivationd.device-identifiers</key>

 		<string>com.apple.mobileasset.autoasset</string>
 		<string>com.apple.siri.uaf.service</string>
 		<string>com.apple.mediaanalysisd.service.public</string>
+		<string>com.apple.generativeexperiences.availabilityService</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```

### 🆕 KeyboardAppMigration

> `/System/Library/ExtensionKit/Extensions/KeyboardAppMigration.appex/KeyboardAppMigration`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>kCFPreferencesAnyApplication</string>
	</array>
</dict>
</plist>

```
### MapsIntents

> `/System/Library/ExtensionKit/Extensions/MapsIntents.appex/MapsIntents`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>com.apple.CoreRoutine.LearnedRoute</key>
+	<true/>
+	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
+	<string>com.apple.Maps</string>
 	<key>com.apple.locationd.dynamic_accuracy_reduction</key>
 	<true/>
 	<key>com.apple.locationd.effective_bundle</key>

 	<true/>
 	<key>com.apple.private.appintents.attribution.bundle-identifier</key>
 	<string>com.apple.Maps</string>
+	<key>com.apple.private.security.restricted-application-groups</key>
+	<array>
+		<string>group.com.apple.Maps</string>
+	</array>
 	<key>com.apple.security.app-sandbox</key>
 	<true/>
+	<key>com.apple.security.application-groups</key>
+	<array>
+		<string>group.com.apple.Maps</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.Maps.MapsSync.store</string>
 		<string>com.apple.Maps.MapsSync.service</string>
+		<string>com.apple.Maps.MapsSync.cache</string>
+		<string>com.apple.routined.registration</string>
 	</array>
 </dict>
 </plist>

```

### 🆕 MotionAnomalyFMExtension

> `/System/Library/ExtensionKit/Extensions/MotionAnomalyFMExtension.appex/MotionAnomalyFMExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple Computer//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>com.apple.security.iokit-user-client-class</key>
	<array>
		<string>H11ANEInDirectPathClient</string>
		<string>AGXDeviceUserClient</string>
		<string>IOSurfaceRootUserClient</string>
	</array>
	<key>com.apple.aned.private.allow</key>
	<true/>
	<key>com.apple.aned.private.ANEAccess.allow</key>
	<true/>
	<key>com.apple.private.security.no-sandbox</key>
	<true/>

	<key>com.apple.modelmanager.inference</key>
	<true/>
	<key>com.apple.modelcatalog.full-access</key>
	<true/>
	<key>com.apple.private.assets.accessible-asset-types</key>
	<array>
		<!-- Grants access to AnomalyFM model assets -->
        <string>com.apple.MobileAsset.UAF.MotionAnomalyFM</string>
		<!-- Grants access to override assets - deny lists and disabled use case list -->
		<string>com.apple.MobileAsset.UAF.FM.Overrides</string>
	</array>

	<!-- File System -->
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<!-- Grants the sandboxed client process access to create a short term lock on the asset set -->
		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/</string>

		<!-- Grants the sandboxed client process access to read AnomalyFM assets -->
		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_MotionAnomalyFM/purpose_auto/</string>
		<!-- Grants access to override assets - deny lists and disabled use case list -->
		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_Overrides/purpose_auto/</string>

		<!-- Access to read preinstalled assets -->
		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_MotionAnomalyFM/</string>
		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_MotionAnomalyFM/</string>

		<!-- Grants access to override assets - deny lists and disabled use case list -->
		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
	</array>

	<!-- UserDefaults -->
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<!-- Access to UAF UserDefaults -->
		<string>com.apple.UnifiedAssetFramework</string>

		<!-- Access to AJAX override UserDefaults -->
		<string>com.apple.modelcatalog.ajax</string>
	</array>

	<!-- XPC -->
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.modelmanager</string>
		<!-- Grants access to XPC with modelcatalogd -->
		<string>com.apple.modelcatalog.catalog</string>

		<!-- Needed to talk to UAF to do subscribe and unsubscribe -->
		<string>com.apple.siri.uaf.service</string>

		<!-- Grants access to XPC with mobileassetd -->
		<string>com.apple.mobileasset.autoasset</string>

		<!-- Needed for asset roots to work -->
		<string>com.apple.mobileassetd.v2</string>
	</array>
</dict>
</plist>

```
### PCCAgentClientExtension

> `/System/Library/ExtensionKit/Extensions/PCCAgentClientExtension.appex/PCCAgentClientExtension`

```diff

 	<true/>
 	<key>com.apple.privatecloudcompute.requests</key>
 	<true/>
+	<key>com.apple.privatecloudcompute.usage</key>
+	<true/>
 	<key>com.apple.security.attestation.access</key>
 	<true/>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>

```

### 🆕 PCCRouterInferenceExtension

> `/System/Library/ExtensionKit/Extensions/PCCRouterInferenceExtension.appex/PCCRouterInferenceExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.lighthouse.PCCRouterInferenceExtension</string>
	<key>com.apple.aned.private.ANEAccess.allow</key>
	<true/>
	<key>com.apple.assistant.settings</key>
	<true/>
	<key>com.apple.private.assets.accessible-asset-types</key>
	<array>
		<string>com.apple.MobileAsset.UAF.IF.Planner</string>
	</array>
	<key>com.apple.private.biome.client-identifier</key>
	<string>com.apple.lighthouse.PCCRouterInferenceExtension</string>
	<key>com.apple.private.biome.read-only</key>
	<array>
		<string>IntelligenceFlow.Transcript.Datastream</string>
	</array>
	<key>com.apple.private.biome.writer</key>
	<array>
		<string>Lighthouse.Ledger.TaskCustomEvent</string>
	</array>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>LighthouseInference</key>
		<dict>
			<key>Streams</key>
			<array>
				<string>IntelligenceFlow.Transcript.Datastream</string>
			</array>
		</dict>
		<key>MLHostTelemetry</key>
		<dict>
			<key>Streams</key>
			<array>
				<string>Lighthouse.Ledger.TaskCustomEvent</string>
			</array>
		</dict>
	</dict>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/</string>
		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_IF_Planner/</string>
		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_IF_Planner/</string>
		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_IF_Planner/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/UnifiedAssetFramework/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.biome.PublicStreamAccessService</string>
		<string>com.apple.siri.analytics.assistant</string>
		<string>com.apple.analyticsd</string>
		<string>com.apple.mobileassetd.v2</string>
		<string>com.apple.mobileasset.autoasset</string>
		<string>com.apple.appleneuralengine</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.UnifiedAssetFramework</string>
		<string>com.apple.lighthouse.pccrouter</string>
	</array>
	<key>com.apple.security.iokit-user-client-class</key>
	<array>
		<string>H11ANEInDirectPathClient</string>
		<string>IOSurfaceRootUserClient</string>
	</array>
</dict>
</plist>

```

### 🆕 PFLSamplePlugin

> `/System/Library/ExtensionKit/Extensions/PFLSamplePlugin.appex/PFLSamplePlugin`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.priml.pfl.PFLSamplePlugin</string>
	<key>com.apple.developer.icloud-container-environment</key>
	<string>production</string>
	<key>com.apple.developer.icloud-container-identifiers</key>
	<array>
		<string>com.apple.priml.dev.container</string>
		<string>com.apple.priml.preprod.container</string>
		<string>com.apple.priml.prod.container</string>
	</array>
	<key>com.apple.developer.icloud-services</key>
	<array>
		<string>CloudKit</string>
	</array>
	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
	<string>com.apple.priml.pfl.plugins</string>
	<key>com.apple.generativeexperiences.availabilityService</key>
	<true/>
	<key>com.apple.mediaanalysisd.client</key>
	<true/>
	<key>com.apple.modelcatalog.full-access</key>
	<true/>
	<key>com.apple.modelmanager.inference</key>
	<true/>
	<key>com.apple.priml.pfl.Morpheus.allowed</key>
	<true/>
	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>
	<true/>
	<key>com.apple.private.assets.accessible-asset-types</key>
	<array>
		<string>com.apple.MobileAsset.UAF.FM.GenerativeModels</string>
		<string>com.apple.MobileAsset.UAF.FM.Overrides</string>
	</array>
	<key>com.apple.private.biome.read-only</key>
	<array>
		<string>Lighthouse.Ledger.TaskCustomEvent</string>
	</array>
	<key>com.apple.private.biome.writer</key>
	<array>
		<string>Lighthouse.Ledger.TaskCustomEvent</string>
	</array>
	<key>com.apple.private.cloudkit.masquerade</key>
	<true/>
	<key>com.apple.private.cloudkit.setEnvironment</key>
	<true/>
	<key>com.apple.private.cloudkit.spi</key>
	<true/>
	<key>com.apple.private.cloudkit.systemService</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.dprivacyd.allow</key>
	<true/>
	<key>com.apple.private.dprivacyd.metadata.allow</key>
	<true/>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>MLHostTelemetry</key>
		<dict>
			<key>Streams</key>
			<array>
				<string>Lighthouse.Ledger.TaskCustomEvent</string>
			</array>
		</dict>
	</dict>
	<key>com.apple.private.security.storage.MobileAssetGenerativeModels</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceLiverpool</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/</string>
		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_GenerativeModels/purpose_auto/</string>
		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_Overrides/purpose_auto/</string>
		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_FM_GenerativeModels/</string>
		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_GenerativeModels/</string>
		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
		<string>/private/var/mobile/Library/com.apple.modelcatalog/sideload/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.mlhostd.xpc</string>
		<string>com.apple.cloudd</string>
		<string>com.apple.modelcatalog.catalog</string>
		<string>com.apple.modelmanager</string>
		<string>com.apple.siri.uaf.service</string>
		<string>com.apple.mobileasset.autoasset</string>
		<string>com.apple.mobileassetd.v2</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.gms.availability</string>
		<string>com.apple.UnifiedAssetFramework</string>
		<string>com.apple.modelcatalog.ajax</string>
		<string>com.apple.GenerativeFunctions.GenerativeFunctionsInstrumentation</string>
		<string>kCFPreferencesAnyApplication</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.priml.crashrecords</string>
		<string>com.apple.priml.participations</string>
		<string>com.apple.priml.submissioncooldown</string>
	</array>
</dict>
</plist>

```
### PasscodeAndBiometricsSettingsAppIntentsExtension

> `/System/Library/ExtensionKit/Extensions/PasscodeAndBiometricsSettingsAppIntentsExtension.appex/PasscodeAndBiometricsSettingsAppIntentsExtension`

```diff

 	<true/>
 	<key>com.apple.private.appintents.attribution.bundle-identifier</key>
 	<string>com.apple.Preferences</string>
+	<key>com.apple.private.biometrickit.allow-bioconvenience</key>
+	<true/>
 	<key>com.apple.private.sharing.unlock-manager</key>
 	<true/>
 </dict>

```
### PasswordsDataMigration

> `/System/Library/ExtensionKit/Extensions/PasswordsDataMigration.appex/PasswordsDataMigration`

```diff

 	</dict>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.familycircle</key>
+	<true/>
 	<key>com.apple.private.keychain.inet_expansion_fields</key>
 	<true/>
 	<key>com.apple.private.keychain.kcsharing.client</key>

 		<string>com.apple.ak.privateemail.xpc</string>
 		<string>com.apple.sharing.airdrop.service</string>
 		<string>com.apple.privatecloudcompute</string>
+		<string>com.apple.feedbackd.centralized-feedback</string>
 	</array>
 	<key>com.apple.security.personal-information.addressbook</key>
 	<true/>

```

### 🆕 PerAppLanguageMigration

> `/System/Library/ExtensionKit/Extensions/PerAppLanguageMigration.appex/PerAppLanguageMigration`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.companionappd.connect.allow</key>
	<true/>
	<key>com.apple.companionappd.preferences.allow</key>
	<true/>
	<key>com.apple.localizationswitcher</key>
	<true/>
	<key>com.apple.nano.nanoregistry.generalaccess</key>
	<true/>
	<key>com.apple.private.security.no-container</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.localizationswitcherd</string>
		<string>com.apple.appconduitd.device-connection</string>
	</array>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```

### 🆕 PhotoLibraryInstallCoordinationExtension

> `/System/Library/ExtensionKit/Extensions/PhotoLibraryInstallCoordinationExtension.appex/PhotoLibraryInstallCoordinationExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.private.photos.service.internal.library</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServicePhotos</string>
	</array>
</dict>
</plist>

```

### 🆕 PhotosClockPoster

> `/System/Library/ExtensionKit/Extensions/PhotosClockPoster.appex/PhotosClockPoster`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.QuartzCore.secure-mode</key>
	<true/>
	<key>com.apple.TapToRadarKit.service-access</key>
	<true/>
	<key>com.apple.appprotectiond.guard.access</key>
	<true/>
	<key>com.apple.appprotectiond.read.access</key>
	<true/>
	<key>com.apple.developer.sensitivecontentanalysis.client</key>
	<array>
		<string>analysis</string>
	</array>
	<key>com.apple.mediaanalysisd.client</key>
	<true/>
	<key>com.apple.photos.bourgeoisie</key>
	<true/>
	<key>com.apple.posterboardservices.data-store</key>
	<true/>
	<key>com.apple.posterboardservices.data-store.accessSwitcherConfiguration</key>
	<true/>
	<key>com.apple.posterboardservices.data-store.refreshConfigurations</key>
	<true/>
	<key>com.apple.posterkit.enhanced-memory-limits</key>
	<true/>
	<key>com.apple.posterkit.provider</key>
	<true/>
	<key>com.apple.private.accounts.allaccounts</key>
	<true/>
	<key>com.apple.private.appintents.extension-mediator.bundle-identifier</key>
	<string>com.apple.Rushmore</string>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.photos.XPCStoreOptIn</key>
	<true/>
	<key>com.apple.private.photos.XPCStoreUnrestricted</key>
	<true/>
	<key>com.apple.private.photos.allowassetexpunge</key>
	<true/>
	<key>com.apple.private.photos.allowcollectionshare</key>
	<true/>
	<key>com.apple.private.photos.service.internal.cloud</key>
	<true/>
	<key>com.apple.private.sleepd</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServicePhotos</string>
	</array>
	<key>com.apple.runningboard.posterkit.host</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-write</key>
	<array>
		<string>/private/var/tmp/com.apple.mediaanalysisd/</string>
		<string>/private/var/mobile/tmp/com.apple.mediaanalysisd/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/com.apple.ManagedSettings/EffectiveSettings.plist</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/tmp/</string>
		<string>/Media/DCIM/</string>
	</array>
	<key>com.apple.security.exception.iokit-user-client-class</key>
	<array>
		<string>RootDomainUserClient</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.posterboardservices.services</string>
		<string>com.apple.posterboardservices.dataModel</string>
		<string>com.apple.perceptiond.entitykit</string>
		<string>com.apple.perceptiond.api</string>
		<string>com.apple.appprotectiond.read</string>
		<string>com.apple.appprotectiond.guard</string>
		<string>com.apple.PowerManagement.control</string>
		<string>com.apple.iokit.powerdxpc</string>
	</array>
	<key>com.apple.security.hardened-process</key>
	<true/>
	<key>com.apple.security.hardened-process.checked-allocations</key>
	<true/>
	<key>com.apple.security.hardened-process.no-guard-objects</key>
	<true/>
	<key>com.apple.springboard.opensensitiveurl</key>
	<true/>
</dict>
</plist>

```

### 🆕 PhotosMemoriesPoster

> `/System/Library/ExtensionKit/Extensions/PhotosMemoriesPoster.appex/PhotosMemoriesPoster`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.QuartzCore.secure-mode</key>
	<true/>
	<key>com.apple.TapToRadarKit.service-access</key>
	<true/>
	<key>com.apple.appprotectiond.guard.access</key>
	<true/>
	<key>com.apple.appprotectiond.read.access</key>
	<true/>
	<key>com.apple.mediaanalysisd.client</key>
	<true/>
	<key>com.apple.photos.bourgeoisie</key>
	<true/>
	<key>com.apple.posterkit.enhanced-memory-limits</key>
	<true/>
	<key>com.apple.posterkit.provider</key>
	<true/>
	<key>com.apple.private.appintents.extension-mediator.bundle-identifier</key>
	<string>com.apple.Rushmore</string>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.photoanalysisd.access</key>
	<true/>
	<key>com.apple.private.photos.XPCStoreOptIn</key>
	<true/>
	<key>com.apple.private.photos.XPCStoreUnrestricted</key>
	<true/>
	<key>com.apple.private.photos.allowassetexpunge</key>
	<true/>
	<key>com.apple.private.photos.allowcollectionshare</key>
	<true/>
	<key>com.apple.private.photos.allowmemorymutation</key>
	<true/>
	<key>com.apple.private.photos.service.internal.cloud</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServicePhotos</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/tmp/</string>
		<string>/Media/DCIM/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.photoanalysisd</string>
		<string>com.apple.appprotectiond.read</string>
		<string>com.apple.appprotectiond.guard</string>
	</array>
	<key>com.apple.security.hardened-process</key>
	<true/>
	<key>com.apple.security.hardened-process.checked-allocations</key>
	<true/>
	<key>com.apple.security.hardened-process.no-guard-objects</key>
	<true/>
	<key>com.apple.springboard.opensensitiveurl</key>
	<true/>
</dict>
</plist>

```
### PhotosMessagesApp

> `/System/Library/ExtensionKit/Extensions/PhotosMessagesApp.appex/PhotosMessagesApp`

```diff

 	<array>
 		<string>com.apple.mobileslideshow</string>
 	</array>
-	<key>com.apple.developer.hardened-process</key>
-	<true/>
 	<key>com.apple.developer.sensitivecontentanalysis.client</key>
 	<array>
 		<string>analysis</string>

 	<array>
 		<string>com.apple.mobileslideshow</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
 	<key>com.apple.security.temporary-exception.shared-preference.read-only</key>
 	<array>
 		<string>com.apple.communicationSafetySettings</string>

```
### PhotosPicker

> `/System/Library/ExtensionKit/Extensions/PhotosPicker.appex/PhotosPicker`

```diff

 	<array>
 		<string>group.com.apple.mobileslideshow.PhotosFileProvider</string>
 		<string>group.com.apple.Photos.PhotosFileProvider</string>
+		<string>group.com.apple.mobileslideshow.SharedAlbums</string>
 	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-write</key>
 	<array>

```
### PrivacyAppIntents

> `/System/Library/ExtensionKit/Extensions/PrivacyAppIntents.appex/PrivacyAppIntents`

```diff

 	<string>com.apple.Preferences</string>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
+	<true/>
+	<key>com.apple.security.exception.files.absolute-path.read-only</key>
+	<array>
+		<string>/private/var/db/os_eligibility/eligibility.plist</string>
+	</array>
 </dict>
 </plist>
 

```
### PrivateMLClientInferenceProviderService

> `/System/Library/ExtensionKit/Extensions/PrivateMLClientInferenceProviderService.appex/PrivateMLClientInferenceProviderService`

```diff

 	<true/>
 	<key>com.apple.privatecloudcompute.requests</key>
 	<true/>
+	<key>com.apple.privatecloudcompute.usage</key>
+	<true/>
 	<key>com.apple.security.attestation.access</key>
 	<true/>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>

```
### ProductPageExtension

> `/System/Library/ExtensionKit/Extensions/ProductPageExtension.appex/ProductPageExtension`

```diff

 	<true/>
 	<key>com.apple.private.screen-time-settings</key>
 	<true/>
+	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
+	<true/>
 	<key>com.apple.private.security.system-application</key>
 	<true/>
 	<key>com.apple.private.servicesintelligence</key>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/mobile/Library/Application Support/com.apple.ap.promotedcontentd/shared/all/ro/</string>
+		<string>/private/var/db/os_eligibility/eligibility.plist</string>
 	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-write</key>
 	<array>

 		<string>com.apple.aa.identity.xpc</string>
 		<string>com.apple.servicesintelligenced</string>
 		<string>com.apple.amsondevicestoraged.xpc</string>
+		<string>com.apple.feedbackd.centralized-feedback</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 		<string>AD_PLATFORMS_APPSTORE_SLP_INCREMENTALITYAPPSTORE</string>
 		<string>AD_PLATFORMS_APPSTORE_TT_INCREMENTALITYAPPSTORE</string>
 		<string>AD_PLATFORMS_APPSTORE_PP_INCREMENTALITYAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_SRP_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_SLP_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_TT_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_PP_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
 	</array>
 	<key>fairplay-client</key>
 	<string>1699554724</string>

```

### 🆕 ProprietaryDefaultsAppDataMigration

> `/System/Library/ExtensionKit/Extensions/ProprietaryDefaultsAppDataMigration.appex/ProprietaryDefaultsAppDataMigration`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.private.avfoundation.capture.proprietary-defaults-migration</key>
	<true/>
</dict>
</plist>

```
### ProximityReaderNFCExtension

> `/System/Library/ExtensionKit/Extensions/ProximityReaderNFCExtension.appex/ProximityReaderNFCExtension`

```diff

 	</array>
 	<key>com.apple.private.barcodesupport.allowNotifications</key>
 	<true/>
+	<key>com.apple.private.proximity-reader.engagement.customer</key>
+	<true/>
 	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
 	<true/>
 	<key>com.apple.security.app-sandbox</key>

```
### QuickLookUIExtension

> `/System/Library/ExtensionKit/Extensions/QuickLookUIExtension.appex/QuickLookUIExtension`

```diff

 		<string>com.apple.coreduetd.people</string>
 		<string>com.apple.icloud.fmfd</string>
 		<string>com.apple.SystemConfiguration.configd</string>
-		<string>com.apple.SBUserNotification</string>
 		<string>com.apple.webinspector</string>
 		<string>com.apple.mediaanalysisd.service.public</string>
 		<string>com.apple.mediaanalysisd.analysis</string>

 		<string>com.apple.siri.activation</string>
 		<string>com.apple.siri.activation.service</string>
 		<string>com.apple.proactive.visual-action-prediction</string>
+		<string>com.apple.visualintelligence.visual-action-prediction</string>
 		<string>com.apple.generativeexperiences.summarization</string>
 		<string>com.apple.generativeexperiences.textcomposition</string>
 		<string>com.apple.sage.summarization</string>

 	<array>
 		<string>access-call-providers</string>
 	</array>
+	<key>com.apple.visualintelligence.private.visual-action-prediction</key>
+	<true/>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>com.apple.Markup</string>

```

### 🆕 SESAppReplacementExtension

> `/System/Library/ExtensionKit/Extensions/SESAppReplacementExtension.appex/SESAppReplacementExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.private.seserviced.appmigration</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.seserviced.private.appmigration</string>
	</array>
</dict>
</plist>

```

### 🆕 SNCFeaturesPlugin

> `/System/Library/ExtensionKit/Extensions/SNCFeaturesPlugin.appex/SNCFeaturesPlugin`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.priml.pfl.SNCFeaturesPlugin</string>
	<key>com.apple.developer.icloud-container-environment</key>
	<string>production</string>
	<key>com.apple.developer.icloud-container-identifiers</key>
	<array>
		<string>com.apple.priml.dev.container</string>
		<string>com.apple.priml.preprod.container</string>
		<string>com.apple.priml.prod.container</string>
	</array>
	<key>com.apple.developer.icloud-services</key>
	<array>
		<string>CloudKit</string>
	</array>
	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
	<string>com.apple.priml.pfl.plugins</string>
	<key>com.apple.priml.pfl.Morpheus.allowed</key>
	<true/>
	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>
	<true/>
	<key>com.apple.private.biome.writer</key>
	<array>
		<string>Lighthouse.Ledger.TaskCustomEvent</string>
	</array>
	<key>com.apple.private.cloudkit.masquerade</key>
	<true/>
	<key>com.apple.private.cloudkit.setEnvironment</key>
	<true/>
	<key>com.apple.private.cloudkit.spi</key>
	<true/>
	<key>com.apple.private.cloudkit.systemService</key>
	<true/>
	<key>com.apple.private.dprivacyd.allow</key>
	<true/>
	<key>com.apple.private.dprivacyd.metadata.allow</key>
	<true/>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>MLHostTelemetry</key>
		<dict>
			<key>Streams</key>
			<array>
				<string>Lighthouse.Ledger.TaskCustomEvent</string>
			</array>
		</dict>
	</dict>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceLiverpool</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.mlhostd.xpc</string>
		<string>com.apple.cloudd</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.priml.crashrecords</string>
		<string>com.apple.priml.participations</string>
		<string>com.apple.priml.submissioncooldown</string>
	</array>
</dict>
</plist>

```

### 🆕 SafariFeatureUploadWorker

> `/System/Library/ExtensionKit/Extensions/SafariFeatureUploadWorker.appex/SafariFeatureUploadWorker`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>abs-client</key>
	<string>1821501079</string>
	<key>application-identifier</key>
	<string>com.apple.unilog.SafariFeatureUploadWorker</string>
	<key>com.apple.developer.networking.multipath_extended</key>
	<true/>
	<key>com.apple.private.biome.read-only</key>
	<array>
		<string>Unilog.SafariFeature.Aggregation</string>
	</array>
	<key>com.apple.private.intelligenceplatform.client-identifier</key>
	<string>com.apple.unilog.datacollector.SafariFeatureUploadWorker</string>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>UnilogSafariFeatureAggregation</key>
		<dict>
			<key>Streams</key>
			<dict>
				<key>Unilog.SafariFeature.Aggregation</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.aiml.unilog.healthTelemetry</key>
		<dict>
			<key>Streams</key>
			<dict>
				<key>Unilog.HealthAggregatedSummary</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
				<key>Unilog.HealthTelemetry</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
			</dict>
		</dict>
	</dict>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.application-groups</key>
	<array>
		<string>com.apple.SafariFeatureUploadWorker</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.biome.access.user</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.SafariFeatureUploadWorker</string>
	</array>
	<key>com.apple.security.network.client</key>
	<true/>
	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.biome.access.user</string>
	</array>
	<key>com.apple.security.temporary-exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.SafariFeatureUploadWorker</string>
	</array>
	<key>fairplay-client</key>
	<string>511712240</string>
	<key>keychain-access-groups</key>
	<array>
		<string>com.apple.siri.osprey</string>
	</array>
</dict>
</plist>

```

### 🆕 SafariFeatureUsageRetentionExtension

> `/System/Library/ExtensionKit/Extensions/SafariFeatureUsageRetentionExtension.appex/SafariFeatureUsageRetentionExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.safari.SafariFeatureUsageRetentionExtension</string>
	<key>com.apple.private.intelligenceplatform.client-identifier</key>
	<string>com.apple.safari.SafariFeatureUsageRetentionExtension</string>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>SafariFeatureUsageRetention</key>
		<dict>
			<key>Streams</key>
			<dict>
				<key>Lighthouse.Ledger.TaskCustomEvent</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
				<key>Unilog.SafariFeature.Aggregation</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
				<key>Unilog.SafariFeature.Stage</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
		<key>UnilogInstrumentation.IdentifierProvider</key>
		<dict>
			<key>Streams</key>
			<dict>
				<key>Unilog.SafariFeature.LongTermAggregationId</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.aiml.unilog.healthTelemetry</key>
		<dict>
			<key>Streams</key>
			<dict>
				<key>Unilog.HealthTelemetry</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
			</dict>
		</dict>
	</dict>
	<key>com.apple.private.mlhost.allowedDictionaryGroups</key>
	<array>
		<string>SafariFeatureUsageRetention</string>
	</array>
	<key>com.apple.private.mlhost.dictionaryDelete</key>
	<true/>
	<key>com.apple.private.mlhost.dictionaryRead</key>
	<true/>
	<key>com.apple.private.mlhost.dictionaryWrite</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.biome.access.user</string>
		<string>com.apple.mlhostd.xpc</string>
	</array>
	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.biome.access.user</string>
		<string>com.apple.mlhostd.xpc</string>
	</array>
</dict>
</plist>

```

### 🆕 ScreenTimeAppDataMigrationExtension

> `/System/Library/ExtensionKit/Extensions/ScreenTimeAppDataMigrationExtension.appex/ScreenTimeAppDataMigrationExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.private.screen-time</key>
	<true/>
	<key>com.apple.private.screen-time-settings</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.ScreenTimeAgent.private</string>
		<string>com.apple.ScreenTimeSettingsAgent.private</string>
	</array>
</dict>
</plist>

```
### ScreenTimeAppIntentsExtension

> `/System/Library/ExtensionKit/Extensions/ScreenTimeAppIntentsExtension.appex/ScreenTimeAppIntentsExtension`

```diff

 		<string>App.InFocus</string>
 		<string>App.MediaUsage</string>
 		<string>App.WebUsage</string>
+		<string>Demo.ScreenTime.AppUsage</string>
+		<string>Demo.ScreenTime.DisplayBacklight</string>
+		<string>Demo.ScreenTime.MediaUsage</string>
+		<string>Demo.ScreenTime.Notifications</string>
+		<string>Demo.ScreenTime.NowPlaying</string>
+		<string>Demo.ScreenTime.WebUsage</string>
 		<string>Device.Display.Backlight</string>
 		<string>Intelligence.Usage</string>
 		<string>Media.NowPlaying</string>

```

### 🆕 ScreenTimeSettingsAppDataMigrationExtension

> `/System/Library/ExtensionKit/Extensions/ScreenTimeSettingsAppDataMigrationExtension.appex/ScreenTimeSettingsAppDataMigrationExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.private.screen-time-settings</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.ScreenTimeSettingsAgent.private</string>
	</array>
</dict>
</plist>

```
### ScreenTimeSettingsResponseExtension

> `/System/Library/ExtensionKit/Extensions/ScreenTimeSettingsResponseExtension.appex/ScreenTimeSettingsResponseExtension`

```diff

 	<string>com.apple.ScreenTimeSettingsResponseExtension</string>
 	<key>com.apple.authkit.client.private</key>
 	<true/>
+	<key>com.apple.itunesstored.private</key>
+	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
 	<key>com.apple.private.applemediaservices</key>

```

### 🆕 SignificantChangeResponseExtension

> `/System/Library/ExtensionKit/Extensions/SignificantChangeResponseExtension.appex/SignificantChangeResponseExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.accounts.appleaccount.fullaccess</key>
	<true/>
	<key>com.apple.app-distribution.private</key>
	<true/>
	<key>com.apple.family.ageRange</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.familycircle</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.family.ageRange.xpc</string>
		<string>com.apple.managedappdistributiond.xpc</string>
	</array>
	<key>com.apple.security.exception.process-info</key>
	<true/>
	<key>com.apple.security.files.user-selected.read-only</key>
	<true/>
	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.family.ageRange.xpc</string>
		<string>com.apple.managedappdistributiond.xpc</string>
	</array>
</dict>
</plist>

```
### SiriAttentionAndInvocationExtension

> `/System/Library/ExtensionKit/Extensions/SiriAttentionAndInvocationExtension.appex/SiriAttentionAndInvocationExtension`

```diff

 		<string>com.apple.corespeechdatacollection</string>
 		<string>com.apple.SpeakerIdWorker</string>
 	</array>
+	<key>com.apple.security.exception.sysctl.read-only</key>
+	<array>
+		<string>kern.exclaves_status</string>
+	</array>
 	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.assistant.settings</string>

```

### 🆕 SiriExtensionsDigestExtension

> `/System/Library/ExtensionKit/Extensions/SiriExtensionsDigestExtension.appex/SiriExtensionsDigestExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.siri.SiriExtensionsDigestExtension</string>
	<key>com.apple.assistant.settings</key>
	<true/>
	<key>com.apple.private.assistant.settings</key>
	<true/>
	<key>com.apple.private.biome.client-identifier</key>
	<string>com.apple.siri.SiriExtensionsDigestExtension</string>
	<key>com.apple.private.biome.read-only</key>
	<array>
		<string>Siri.SELFProcessedEvent</string>
	</array>
	<key>com.apple.private.biome.read-write</key>
	<array>
		<string>Lighthouse.Ledger.LighthousePluginEvent</string>
	</array>
	<key>com.apple.private.biome.writer</key>
	<array>
		<string>Lighthouse.Ledger.TaskCustomEvent</string>
	</array>
	<key>com.apple.private.feedbacklogger</key>
	<true/>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>MLHostTelemetry</key>
		<dict>
			<key>Streams</key>
			<string>Lighthouse.Ledger.TaskCustomEvent</string>
		</dict>
	</dict>
	<key>com.apple.private.logging.diagnostic</key>
	<true/>
	<key>com.apple.private.logging.stream</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.application-groups</key>
	<array>
		<string>com.apple.siri.SiriExtensionsDigestExtension</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/Caches/com.apple.feedbacklogger/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.siri.analytics.assistant</string>
		<string>com.apple.feedbacklogger</string>
		<string>com.apple.biome.access.user</string>
		<string>com.apple.symptom_diagnostics</string>
		<string>com.apple.assistant.settings</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.assistant</string>
		<string>com.apple.assistant.support</string>
		<string>com.apple.assistant.backedup</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.siri.SiriExtensionsDigest.worker</string>
	</array>
	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.siri.analytics.assistant</string>
		<string>com.apple.feedbacklogger</string>
		<string>com.apple.assistant.settings</string>
		<string>com.apple.biome.access.user</string>
	</array>
	<key>com.apple.security.temporary-exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.assistant</string>
		<string>com.apple.assistant.support</string>
		<string>com.apple.assistant.backedup</string>
	</array>
	<key>com.apple.security.temporary-exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.siri.SiriExtensionsDigest.worker</string>
	</array>
</dict>
</plist>

```

### 🆕 SiriLogProcessor

> `/System/Library/ExtensionKit/Extensions/SiriLogProcessor.appex/SiriLogProcessor`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.aiml.siri.SiriLogProcessor</string>
	<key>com.apple.application-identifier</key>
	<string>com.apple.aiml.siri.SiriLogProcessor</string>
	<key>com.apple.lighthouse.host-ole</key>
	<true/>
	<key>com.apple.private.feedbacklogger</key>
	<true/>
	<key>com.apple.private.intelligenceplatform.client-identifier</key>
	<string>com.apple.aiml.siri.SiriLogProcessor</string>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>SiriLogProcessor</key>
		<dict>
			<key>Streams</key>
			<dict>
				<key>Siri.PrivateLearning.SELFEvent</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
				<key>Siri.SELFProcessedEvent</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
			</dict>
		</dict>
	</dict>
	<key>com.apple.runningboard.process-state</key>
	<true/>
	<key>com.apple.runningboard.terminateprocess</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/Caches/com.apple.feedbacklogger/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.siri.analytics.assistant</string>
		<string>com.apple.feedbacklogger</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.siri.analytics.assistant</string>
	</array>
	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.siri.analytics.assistant</string>
		<string>com.apple.feedbacklogger</string>
	</array>
	<key>com.apple.security.temporary-exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.siri.analytics.assistant</string>
	</array>
	<key>com.apple.siri.analytics.assistant</key>
	<array>
		<string>runtime.host</string>
	</array>
</dict>
</plist>

```
### SiriSuggestionsLightHousePlugin

> `/System/Library/ExtensionKit/Extensions/SiriSuggestionsLightHousePlugin.appex/SiriSuggestionsLightHousePlugin`

```diff

 	<string>com.apple.siri.SiriSuggestionsLightHousePlugin</string>
 	<key>com.apple.application-identifier</key>
 	<string>com.apple.siri.SiriSuggestionsLightHousePlugin</string>
+	<key>com.apple.appprotectiond.read.access</key>
+	<true/>
 	<key>com.apple.assistant.settings</key>
 	<true/>
 	<key>com.apple.intelligenceplatform.View</key>

 	</array>
 	<key>com.apple.private.security.storage.SiriInference</key>
 	<true/>
+	<key>com.apple.private.tcc.allow</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.rootless.storage.shortcuts</key>
 	<true/>
 	<key>com.apple.security.app-sandbox</key>

 		<string>com.apple.linkd.transcript</string>
 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.mobileasset.autoasset</string>
+		<string>com.apple.tccd</string>
+		<string>com.apple.appprotectiond.read</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
 		<string>com.apple.assistant.backedup</string>
+		<string>com.apple.assistant.public</string>
 		<string>com.apple.assistant.settings</string>
 		<string>com.apple.ironwood.support</string>
 	</array>

 		<string>com.apple.linkd.transcript</string>
 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.mobileasset.autoasset</string>
+		<string>com.apple.tccd</string>
+		<string>com.apple.appprotectiond.read</string>
 	</array>
 	<key>com.apple.security.temporary-exception.shared-preference.read-only</key>
 	<array>
 		<string>com.apple.assistant.backedup</string>
+		<string>com.apple.assistant.public</string>
 	</array>
 	<key>com.apple.siri.VoiceShortcuts.xpc</key>
 	<true/>

```

### 🆕 SiriTransparencyExtension

> `/System/Library/ExtensionKit/Extensions/SiriTransparencyExtension.appex/SiriTransparencyExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.siri.SiriTransparencyExtension</string>
	<key>com.apple.assistant.settings</key>
	<true/>
	<key>com.apple.private.assistant.settings</key>
	<true/>
	<key>com.apple.private.biome.client-identifier</key>
	<string>com.apple.siri.SiriTransparencyExtension</string>
	<key>com.apple.private.biome.read-only</key>
	<array>
		<string>Siri.SELFProcessedEvent</string>
	</array>
	<key>com.apple.private.biome.read-write</key>
	<array>
		<string>Lighthouse.Ledger.LighthousePluginEvent</string>
		<string>Siri.ODDI.TransparencyReport</string>
	</array>
	<key>com.apple.private.biome.writer</key>
	<array>
		<string>Lighthouse.Ledger.TaskCustomEvent</string>
	</array>
	<key>com.apple.private.feedbacklogger</key>
	<true/>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>MLHostTelemetry</key>
		<dict>
			<key>Streams</key>
			<array>
				<string>Lighthouse.Ledger.TaskCustomEvent</string>
			</array>
		</dict>
	</dict>
	<key>com.apple.private.logging.diagnostic</key>
	<true/>
	<key>com.apple.private.logging.stream</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/Caches/com.apple.feedbacklogger/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.feedbacklogger</string>
		<string>com.apple.assistant.settings</string>
		<string>com.apple.biome.access.user</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.assistant</string>
		<string>com.apple.assistant.support</string>
		<string>com.apple.assistant.backedup</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.siri.SiriTransparencyWorker</string>
	</array>
	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.feedbacklogger</string>
		<string>com.apple.assistant.settings</string>
		<string>com.apple.biome.access.user</string>
	</array>
	<key>com.apple.security.temporary-exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.assistant</string>
		<string>com.apple.assistant.support</string>
		<string>com.apple.assistant.backedup</string>
	</array>
	<key>com.apple.security.temporary-exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.siri.SiriTransparencyWorker</string>
	</array>
</dict>
</plist>

```

### 🆕 SpringBoardAppReplacement

> `/System/Library/ExtensionKit/Extensions/SpringBoardAppReplacement.appex/SpringBoardAppReplacement`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.springboard.addApplicationIcon</key>
	<true/>
	<key>com.apple.springboard.modifyHomeScreenLayout</key>
	<true/>
</dict>
</plist>

```
### StorageSettingsIntentsExtension

> `/System/Library/ExtensionKit/Extensions/StorageSettingsIntentsExtension.appex/StorageSettingsIntentsExtension`

```diff

 	<key>com.apple.private.appintents-attribution-override</key>
 	<true/>
 	<key>com.apple.private.appintents.attribution.bundle-identifier</key>
-	<string>com.apple.Settings</string>
+	<string>com.apple.Preferences</string>
 </dict>
 </plist>
 

```
### SubscribePageExtension

> `/System/Library/ExtensionKit/Extensions/SubscribePageExtension.appex/SubscribePageExtension`

```diff

 	<true/>
 	<key>com.apple.private.screen-time-settings</key>
 	<true/>
+	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
+	<true/>
 	<key>com.apple.private.security.system-application</key>
 	<true/>
 	<key>com.apple.private.servicesintelligence</key>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/mobile/Library/Application Support/com.apple.ap.promotedcontentd/shared/all/ro/</string>
+		<string>/private/var/db/os_eligibility/eligibility.plist</string>
 	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-write</key>
 	<array>

 		<string>com.apple.aa.identity.xpc</string>
 		<string>com.apple.servicesintelligenced</string>
 		<string>com.apple.amsondevicestoraged.xpc</string>
+		<string>com.apple.feedbackd.centralized-feedback</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 		<string>AD_PLATFORMS_APPSTORE_SLP_INCREMENTALITYAPPSTORE</string>
 		<string>AD_PLATFORMS_APPSTORE_TT_INCREMENTALITYAPPSTORE</string>
 		<string>AD_PLATFORMS_APPSTORE_PP_INCREMENTALITYAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_SRP_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_SLP_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_TT_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_PP_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
 	</array>
 	<key>fairplay-client</key>
 	<string>1699554724</string>

```
### TGOnDeviceInferenceProviderService

> `/System/Library/ExtensionKit/Extensions/TGOnDeviceInferenceProviderService.appex/TGOnDeviceInferenceProviderService`

```diff

 		<string>com.apple.MobileAsset.UAF.FM.CodeLM</string>
 		<string>com.apple.MobileAsset.UAF.FM.GenerativeModels</string>
 		<string>com.apple.MobileAsset.UAF.FM.Overrides</string>
+		<string>com.apple.MobileAsset.UAF.FOVI</string>
 		<string>com.apple.MobileAsset.UAF.IF.Planner</string>
 		<string>com.apple.MobileAsset.UAF.Translation.MMAssets</string>
 	</array>

 		<string>H11ANEInDirectPathClient</string>
 		<string>IOSurfaceAcceleratorClient</string>
 		<string>ANEClientHintsUserClient</string>
+		<string>PVAIDeviceUserClient</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>

 		<string>IOSurfaceRootUserClient</string>
 		<string>AGXDeviceUserClient</string>
 		<string>H11ANEInDirectPathClient</string>
+		<string>PVAIDeviceUserClient</string>
 		<string>IOSurfaceAcceleratorClient</string>
 	</array>
 	<key>com.apple.security.system-groups</key>

```
### TextInputAppIntentsExtension

> `/System/Library/ExtensionKit/Extensions/TextInputAppIntentsExtension.appex/TextInputAppIntentsExtension`

```diff

 <?xml version="1.0" encoding="UTF-8"?>
 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
-<dict/>
+<dict>
+	<key>com.apple.security.exception.shared-preference.read-write</key>
+	<array>
+		<string>com.apple.keyboard.preferences</string>
+		<string>com.apple.assistant.support</string>
+	</array>
+</dict>
 </plist>
 

```

### 🆕 UserNotificationsAppReplacement

> `/System/Library/ExtensionKit/Extensions/UserNotificationsAppReplacement.appex/UserNotificationsAppReplacement`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.private.usernotifications.accessorynotifications.settings</key>
	<array>
		<string>com.apple.usernotifications.UserNotificationsAppReplacement</string>
	</array>
	<key>com.apple.private.usernotifications.settings</key>
	<array>
		<string>write</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.usernotifications.usernotificationsettingsservice</string>
		<string>com.apple.usernotifications.accessorynotifications</string>
	</array>
</dict>
</plist>

```

### 🆕 WidgetFaceExtension

> `/System/Library/ExtensionKit/Extensions/WidgetFaceExtension.appex/WidgetFaceExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.QuartzCore.global-capture</key>
	<true/>
	<key>com.apple.QuartzCore.secure-mode</key>
	<true/>
	<key>com.apple.backboardd.cancelsTouchesInHostedContent</key>
	<true/>
	<key>com.apple.backboardd.hostCanRequireTouchesFromHostedContent</key>
	<true/>
	<key>com.apple.chrono.widgetRenderer</key>
	<true/>
	<key>com.apple.chronod.toolservices</key>
	<true/>
	<key>com.apple.chronoservices</key>
	<true/>
	<key>com.apple.intents.extension.discovery</key>
	<true/>
	<key>com.apple.intents.uiextension.discovery</key>
	<true/>
	<key>com.apple.linkd.registry</key>
	<true/>
	<key>com.apple.linkd.transcript.privileged</key>
	<true/>
	<key>com.apple.localizationswitcher</key>
	<true/>
	<key>com.apple.posterkit.provider</key>
	<true/>
	<key>com.apple.private.MobileContainerManager.lookup</key>
	<dict>
		<key>appData</key>
		<true/>
	</dict>
	<key>com.apple.private.MobileContainerManager.otherIdLookup</key>
	<true/>
	<key>com.apple.private.appintents.extension-mediator.bundle-identifier</key>
	<string>com.apple.Rushmore</string>
	<key>com.apple.private.associated-domains</key>
	<true/>
	<key>com.apple.private.chrono-extension-host</key>
	<true/>
	<key>com.apple.private.coreaudio.initiatetemporarybackgroundplayback.allow</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.iokit.batterydataprecise</key>
	<true/>
	<key>com.apple.private.replicator.controller</key>
	<true/>
	<key>com.apple.private.security.storage.AppDataContainers</key>
	<true/>
	<key>com.apple.private.security.storage.chronod</key>
	<true/>
	<key>com.apple.private.sessionkit.listener</key>
	<true/>
	<key>com.apple.proactive.FaceSuggestions.xpc</key>
	<true/>
	<key>com.apple.rootless.storage.proactivepredictions</key>
	<true/>
	<key>com.apple.runningboard.assertions.chronod</key>
	<true/>
	<key>com.apple.runningboard.assertions.frontboard</key>
	<true/>
	<key>com.apple.runningboard.hereditarygrantoriginator</key>
	<true/>
	<key>com.apple.runningboard.launchprocess</key>
	<true/>
	<key>com.apple.runningboard.primitiveattribute</key>
	<true/>
	<key>com.apple.runningboard.process-state</key>
	<true/>
	<key>com.apple.runningboard.terminateprocess</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/Applications/</string>
		<string>/private/var/containers/Bundle/Application/</string>
		<string>/private/var/mobile/Library/DuetExpertCenter/</string>
		<string>/var/mobile/Library/ChronoData/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/com.apple.chrono/</string>
		<string>/Library/Caches/com.apple.chrono/</string>
		<string>/Library/chronod/icons/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.audio.AudioSession</string>
		<string>com.apple.chrono.widgetcenterconnection</string>
		<string>com.apple.coremedia.systemcontroller.xpc</string>
		<string>com.apple.backboard.display.services</string>
		<string>com.apple.breadboardservices</string>
		<string>com.apple.chronoservices</string>
		<string>com.apple.CARenderServer</string>
		<string>com.apple.localizationswitcherd</string>
		<string>com.apple.sessionservices</string>
		<string>com.apple.linkd.registry</string>
		<string>com.apple.linkd.extension</string>
		<string>com.apple.linkd.transcript</string>
		<string>com.apple.linkd.mediator</string>
		<string>com.apple.mobile.keybagd.xpc</string>
		<string>com.apple.mobile.keybagd.UserManager.xpc</string>
		<string>com.apple.mobile.usermanagerd.xpc</string>
		<string>com.apple.chrono.event-service.gamed</string>
		<string>com.apple.proactive.FaceSuggestions.xpc</string>
		<string>com.apple.replicatorservices</string>
	</array>
	<key>com.apple.security.exception.mach-register.global-name</key>
	<array>
		<string>com.apple.gaspar.gsEvents</string>
	</array>
	<key>com.apple.security.exception.process-info</key>
	<true/>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.coremedia</string>
		<string>com.apple.coreanimation</string>
		<string>com.apple.Rushmore</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.uikitservices.userInterfaceStyleMode</string>
		<string>com.apple.WidgetFace</string>
		<string>com.apple.WidgetFace.WidgetFaceExtension</string>
	</array>
	<key>com.apple.security.ts.mach-task-name</key>
	<true/>
	<key>com.apple.security.ts.opengl-or-metal</key>
	<true/>
	<key>com.apple.security.ts.render-images</key>
	<true/>
	<key>com.apple.sessionservices</key>
	<true/>
	<key>com.apple.springboard.widget-metrics</key>
	<true/>
	<key>com.apple.usermanagerd.persona.fetch</key>
	<true/>
</dict>
</plist>

```

### 🆕 WidgetKitAppReplacementExtension

> `/System/Library/ExtensionKit/Extensions/WidgetKitAppReplacementExtension.appex/WidgetKitAppReplacementExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.chrono.accessoryLiveActivities.app.migration</key>
	<true/>
	<key>com.apple.private.activitykit.bundleIDReplacer</key>
	<true/>
</dict>
</plist>

```

### 🆕 com.apple.CoreSuggestions.SuggestionsAppReplacementExtension

> `/System/Library/ExtensionKit/Extensions/com.apple.CoreSuggestions.SuggestionsAppReplacementExtension.appex/com.apple.CoreSuggestions.SuggestionsAppReplacementExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.duetexpertd</string>
		<string>com.apple.spotlightui</string>
	</array>
</dict>
</plist>

```

### 🆕 com.apple.HealthKit.HealthKitAppReplacementExtension

> `/System/Library/ExtensionKit/Extensions/com.apple.HealthKit.HealthKitAppReplacementExtension.appex/com.apple.HealthKit.HealthKitAppReplacementExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.developer.healthkit</key>
	<true/>
	<key>com.apple.private.healthkit</key>
	<true/>
	<key>com.apple.private.healthkit.app_replacement</key>
	<true/>
	<key>com.apple.private.healthkit.authorization_manager</key>
	<array>
		<string>read</string>
		<string>write</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.healthd.server</string>
	</array>
</dict>
</plist>

```

### 🆕 frauddefensepfl

> `/System/Library/ExtensionKit/Extensions/frauddefensepfl.appex/frauddefensepfl`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.priml.pfl.frauddefensepfl</string>
	<key>com.apple.developer.icloud-container-environment</key>
	<string>production</string>
	<key>com.apple.developer.icloud-container-identifiers</key>
	<array>
		<string>com.apple.pfl.container</string>
		<string>com.apple.pfl.preprod.container</string>
		<string>com.apple.priml.dev.container</string>
		<string>com.apple.priml.preprod.container</string>
		<string>com.apple.priml.prod.container</string>
	</array>
	<key>com.apple.developer.icloud-services</key>
	<array>
		<string>CloudKit</string>
	</array>
	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
	<string>com.apple.priml.pfl.plugins</string>
	<key>com.apple.generativeexperiences.availabilityService</key>
	<true/>
	<key>com.apple.mediaanalysisd.client</key>
	<true/>
	<key>com.apple.modelcatalog.full-access</key>
	<true/>
	<key>com.apple.modelmanager.inference</key>
	<true/>
	<key>com.apple.priml.pfl.Morpheus.allowed</key>
	<true/>
	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>
	<true/>
	<key>com.apple.private.assets.accessible-asset-types</key>
	<array>
		<string>com.apple.MobileAsset.UAF.FM.GenerativeModels</string>
		<string>com.apple.MobileAsset.UAF.FM.Overrides</string>
	</array>
	<key>com.apple.private.biome.writer</key>
	<array>
		<string>Lighthouse.Ledger.TaskCustomEvent</string>
	</array>
	<key>com.apple.private.cloudkit.masquerade</key>
	<true/>
	<key>com.apple.private.cloudkit.setEnvironment</key>
	<true/>
	<key>com.apple.private.cloudkit.spi</key>
	<true/>
	<key>com.apple.private.cloudkit.systemService</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.dprivacyd.allow</key>
	<true/>
	<key>com.apple.private.dprivacyd.metadata.allow</key>
	<true/>
	<key>com.apple.private.imcore.imdpersistence.database-access</key>
	<true/>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>MLHostTelemetry</key>
		<dict>
			<key>Streams</key>
			<array>
				<string>Lighthouse.Ledger.TaskCustomEvent</string>
			</array>
		</dict>
	</dict>
	<key>com.apple.private.security.storage.MobileAssetGenerativeModels</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceLiverpool</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/</string>
		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_GenerativeModels/purpose_auto/</string>
		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_Overrides/purpose_auto/</string>
		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_FM_GenerativeModels/</string>
		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_GenerativeModels/</string>
		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
		<string>/private/var/mobile/Library/com.apple.modelcatalog/sideload/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.mlhostd.xpc</string>
		<string>com.apple.cloudd</string>
		<string>com.apple.imdpersistence.IMDPersistenceAgent</string>
		<string>com.apple.modelcatalog.catalog</string>
		<string>com.apple.modelmanager</string>
		<string>com.apple.siri.uaf.service</string>
		<string>com.apple.mobileasset.autoasset</string>
		<string>com.apple.mobileassetd.v2</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.gms.availability</string>
		<string>com.apple.UnifiedAssetFramework</string>
		<string>com.apple.modelcatalog.ajax</string>
		<string>com.apple.GenerativeFunctions.GenerativeFunctionsInstrumentation</string>
		<string>kCFPreferencesAnyApplication</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.priml.crashrecords</string>
		<string>com.apple.priml.participations</string>
		<string>com.apple.priml.submissioncooldown</string>
	</array>
</dict>
</plist>

```

### 🆕 AppleThunderboltSAT_TS

> `/System/Library/Extensions/AppleThunderboltSAT_TS.kext/AppleThunderboltSAT_TS`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.developer.device-information.user-assigned-device-name</key>
	<true/>
	<key>com.apple.private.kernel.get-kext-info</key>
	<true/>
</dict>
</plist>

```
### apfs_checkdigest

> `/System/Library/Filesystems/apfs.fs/apfs_checkdigest`

```diff

 	<true/>
 	<key>com.apple.private.apfs.get-file-exts</key>
 	<true/>
-	<key>com.apple.private.apfs.lock-container-load</key>
-	<true/>
 	<key>com.apple.private.apfs.revert-to-snapshot</key>
 	<true/>
 	<key>com.apple.private.iopol.case_sensitivity</key>

```
### apfs_checkseal

> `/System/Library/Filesystems/apfs.fs/apfs_checkseal`

```diff

 	<true/>
 	<key>com.apple.private.apfs.get-file-exts</key>
 	<true/>
-	<key>com.apple.private.apfs.lock-container-load</key>
-	<true/>
 	<key>com.apple.private.apfs.revert-to-snapshot</key>
 	<true/>
 	<key>com.apple.private.iopol.case_sensitivity</key>

```
### apfs_computedigest

> `/System/Library/Filesystems/apfs.fs/apfs_computedigest`

```diff

 	<true/>
 	<key>com.apple.private.apfs.get-file-exts</key>
 	<true/>
-	<key>com.apple.private.apfs.lock-container-load</key>
-	<true/>
 	<key>com.apple.private.apfs.revert-to-snapshot</key>
 	<true/>
 	<key>com.apple.private.iopol.case_sensitivity</key>

```
### apfs_vol_converter

> `/System/Library/Filesystems/apfs.fs/apfs_vol_converter`

```diff

 	<true/>
 	<key>com.apple.private.apfs.get-file-exts</key>
 	<true/>
-	<key>com.apple.private.apfs.lock-container-load</key>
-	<true/>
 	<key>com.apple.private.apfs.revert-to-snapshot</key>
 	<true/>
 	<key>com.apple.private.iopol.case_sensitivity</key>

```
### fsck_apfs

> `/System/Library/Filesystems/apfs.fs/fsck_apfs`

```diff

 	<true/>
 	<key>com.apple.private.apfs.get-file-exts</key>
 	<true/>
-	<key>com.apple.private.apfs.lock-container-load</key>
-	<true/>
 	<key>com.apple.private.apfs.revert-to-snapshot</key>
 	<true/>
 	<key>com.apple.private.iopol.case_sensitivity</key>

```
### sm_stats

> `/System/Library/Filesystems/apfs.fs/sm_stats`

```diff

 	<true/>
 	<key>com.apple.private.apfs.get-file-exts</key>
 	<true/>
-	<key>com.apple.private.apfs.lock-container-load</key>
-	<true/>
 	<key>com.apple.private.apfs.revert-to-snapshot</key>
 	<true/>
 	<key>com.apple.private.iopol.case_sensitivity</key>

```

### 🆕 CrisisResourceResponsePlugin

> `/System/Library/FlowTools/SnippetService/ResponsePlugins/CrisisResourceResponsePlugin.bundle/CrisisResourceResponsePlugin`

- No entitlements *(yet)*

### 🆕 HomeCommunicationSnippetProviderPlugin

> `/System/Library/FlowTools/SnippetService/ResponsePlugins/HomeCommunicationSnippetProviderPlugin.bundle/HomeCommunicationSnippetProviderPlugin`

- No entitlements *(yet)*

### 🆕 PodcastsSnippetsProvider

> `/System/Library/FlowTools/SnippetService/ResponsePlugins/PodcastsSnippetsProvider.bundle/PodcastsSnippetsProvider`

- No entitlements *(yet)*

### 🆕 SiriFindMySnippetProviderPlugin

> `/System/Library/FlowTools/SnippetService/ResponsePlugins/SiriFindMySnippetProviderPlugin.bundle/SiriFindMySnippetProviderPlugin`

- No entitlements *(yet)*

### 🆕 SiriWellnessSnippetService

> `/System/Library/FlowTools/SnippetService/ResponsePlugins/SiriWellnessSnippetService.bundle/SiriWellnessSnippetService`

- No entitlements *(yet)*

### 🆕 SiriFindMyFlowTools

> `/System/Library/FlowTools/Tools/SiriFindMyFlowTools.flowtool/SiriFindMyFlowTools`

- No entitlements *(yet)*

### 🆕 SiriHealthFlowTools

> `/System/Library/FlowTools/Tools/SiriHealthFlowTools.flowtool/SiriHealthFlowTools`

- No entitlements *(yet)*
### accountsd

> `/System/Library/Frameworks/Accounts.framework/accountsd`

```diff

 	<true/>
 	<key>com.apple.cards.all-access</key>
 	<true/>
+	<key>com.apple.cdp.followup</key>
+	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
 	<key>com.apple.cdp.utility</key>

```
### appmanagedfeaturesd

> `/System/Library/Frameworks/AppManagedFeatures.framework/Support/appmanagedfeaturesd`

```diff

 	<array>
 		<string>SerialNumber</string>
 		<string>InternationalMobileEquipmentIdentity</string>
+		<string>UniqueDeviceID</string>
 	</array>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>

```
### assetsd

> `/System/Library/Frameworks/AssetsLibrary.framework/Support/assetsd`

```diff

 	<true/>
 	<key>com.apple.accounts.appleaccount.fullaccess</key>
 	<true/>
+	<key>com.apple.appprotectiond.read.access</key>
+	<true/>
 	<key>com.apple.authkit.client.private</key>
 	<true/>
 	<key>com.apple.coreduetd.allow</key>

 	<true/>
 	<key>com.apple.coremedia.cameraviewfinder</key>
 	<true/>
-	<key>com.apple.developer.hardened-process</key>
-	<true/>
 	<key>com.apple.developer.icloud-services</key>
 	<array>
 		<string>CloudKit</string>

 	<string>com.apple.assetsd</string>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
+		<key>Photos</key>
+		<dict>
+			<key>Streams</key>
+			<dict>
+				<key>Photos.Delete</key>
+				<dict>
+					<key>mode</key>
+					<string>read-write</string>
+				</dict>
+			</dict>
+		</dict>
 		<key>PhotosIDCard</key>
 		<dict>
 			<key>Sets</key>

 	</array>
 	<key>com.apple.private.tcc.events.subscriber</key>
 	<true/>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.tcc.manager.access.report</key>
 	<array>
 		<string>kTCCServicePhotos</string>

 		<string>com.apple.cache_delete.public</string>
 		<string>com.apple.sessionservices</string>
 		<string>com.apple.MessageSecurity.MSTimestampXPCService</string>
+		<string>com.apple.biome.access.user</string>
+		<string>com.apple.biome.compute.source</string>
+		<string>com.apple.appprotectiond.read</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 		<string>com.apple.communicationSafetySettings</string>
 		<string>com.apple.suggestions</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
 	<key>com.apple.siri.koa.donate.internal</key>
 	<true/>
 	<key>com.apple.spaceattribution.private</key>

```
### LimitedLibraryPickerViewService

> `/System/Library/Frameworks/ContactsUI.framework/Extensions/LimitedLibraryPickerViewService.appex/LimitedLibraryPickerViewService`

```diff

 		<key>value</key>
 		<string>/System/Library/Frameworks/ContactsUI.framework/Extensions/LimitedLibraryPickerViewService.appex/LimitedLibraryPickerViewService</string>
 	</dict>
+	<key>com.apple.private.contacts</key>
+	<true/>
 	<key>com.apple.private.contactsui</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

```
### ContactViewViewService

> `/System/Library/Frameworks/ContactsUI.framework/PlugIns/ContactViewViewService.appex/ContactViewViewService`

```diff

 	<true/>
 	<key>com.apple.private.screen-time</key>
 	<true/>
+	<key>com.apple.private.screen-time-settings</key>
+	<true/>
 	<key>com.apple.private.screentime-communication</key>
 	<true/>
 	<key>com.apple.private.security.storage.CallHistory</key>

 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.biome.compute.source</string>
 		<string>com.apple.ScreenTimeAgent.communication</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.Archetype.personalContext</string>
+		<string>com.apple.familycircle.agent</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

```
### ContactsViewService

> `/System/Library/Frameworks/ContactsUI.framework/PlugIns/ContactsViewService.appex/ContactsViewService`

```diff

 	<true/>
 	<key>com.apple.private.screen-time</key>
 	<true/>
+	<key>com.apple.private.screen-time-settings</key>
+	<true/>
 	<key>com.apple.private.screentime-communication</key>
 	<true/>
 	<key>com.apple.private.security.storage.CallHistory</key>

 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.biome.compute.source</string>
 		<string>com.apple.ScreenTimeAgent.communication</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.Archetype.personalContext</string>
+		<string>com.apple.familycircle.agent</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

```
### spotlightknowledged

> `/System/Library/Frameworks/CoreSpotlight.framework/spotlightknowledged`

```diff

 	<array>
 		<string>CLIENT_ENTITLEMENT</string>
 	</array>
+	<key>com.apple.private.agentmanager.client.itemStatus</key>
+	<true/>
 	<key>com.apple.private.cascade.donation-requester</key>
 	<true/>
 	<key>com.apple.private.ciphermld.allow</key>
 	<true/>
+	<key>com.apple.private.corepersonalization.client.graphEmbedding</key>
+	<true/>
 	<key>com.apple.private.corespotlight.allowcarplayapps</key>
 	<true/>
 	<key>com.apple.private.corespotlight.allownotifications</key>

 	<true/>
 	<key>com.apple.private.generativesearch.client.index</key>
 	<true/>
+	<key>com.apple.private.generativesearch.client.salientpostings</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.client-identifier</key>
 	<string>com.apple.spotlightknowledge</string>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>

 		<dict>
 			<key>Sets</key>
 			<dict>
+				<key>AmbientSensing.Activity</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>App.Intents.IndexedEntity</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-write</string>
 				</dict>
+				<key>CorePersonalization.IndexableEntity</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>DocumentProcessing.TestItem</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>GenerativeLearningPlatform.Insight</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>GenerativeLearningPlatform.TestItem</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>Health.Measurement</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>Health.Statistics</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>Siri.ConversationRecap</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>Siri.Transcript.Conversation</key>
 				<dict>
 					<key>mode</key>

 		<string>com.apple.mediaanalysisd.service.public</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.generativesearch.server.indexing</string>
+		<string>com.apple.corepersonalization.server.graphEmbedding</string>
+		<string>com.apple.generativesearch.server.salientpostings</string>
+		<string>com.apple.agentmanager.server.itemStatus</string>
 		<string>com.apple.cascade.donationrequest.Siri.Transcript.Turn</string>
 		<string>com.apple.cascade.donationrequest.Siri.Transcript.Conversation</string>
 		<string>com.apple.powerlog.plxpclogger.xpc</string>

 	<key>com.apple.trial.client</key>
 	<array>
 		<string>333</string>
+		<string>336</string>
 	</array>
 </dict>
 </plist>

```
### CommCenter

> `/System/Library/Frameworks/CoreTelephony.framework/Support/CommCenter`

```diff

 		<string>com.apple.AutoWake.xml</string>
 		<string>com.apple.radios.plist</string>
 	</array>
+	<key>com.apple.TapToRadarKit.service-access</key>
+	<true/>
 	<key>com.apple.abm.cellularcert.allow</key>
 	<true/>
 	<key>com.apple.abm.helper.mobile.allow</key>

 		<string>/private/var/db/MobileIdentityData/LaunchWarning.db</string>
 		<string>/private/var/db/MobileIdentityData/LaunchWarning.db-wal</string>
 		<string>/private/var/db/MobileIdentityData/LaunchWarning.db-shm</string>
+		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/</string>
+		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_China_PWSCertificates/purpose_auto/</string>
+		<string>/private/var/db/assetsubscriptiond/</string>
 	</array>
 	<key>com.apple.security.exception.iokit-user-client-class</key>
 	<array>

 		<string>com.apple.relevanced.AssertionService</string>
 		<string>com.apple.seserviced.sereservation.client</string>
 		<string>com.apple.SIMSetupUIBannerService</string>
+		<string>com.apple.siri.uaf.subscription.service</string>
 	</array>
 	<key>com.apple.security.hardened-process.hardened-heap</key>
 	<true/>

```
### extensionkitservice

> `/System/Library/Frameworks/ExtensionFoundation.framework/XPCServices/extensionkitservice.xpc/extensionkitservice`

```diff

 	<key>com.apple.private.extensionkit.host.any-extension</key>
 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
-	<string>pkd</string>
+	<string>autobox</string>
 	<key>com.apple.private.tcc.manager.access.read</key>
 	<array>
 		<string>kTCCServiceAll</string>

 	<true/>
 	<key>com.apple.runningboard.statecapture</key>
 	<true/>
+	<key>com.apple.security.exception.process-info</key>
+	<true/>
+	<key>platform-application</key>
+	<true/>
 </dict>
 </plist>
 

```
### FamilyControlsAgent

> `/System/Library/Frameworks/FamilyControls.framework/FamilyControlsAgent`

```diff

 	</array>
 	<key>com.apple.private.ids.remoteurlconnection</key>
 	<true/>
+	<key>com.apple.private.managed-settings.app-data-migration</key>
+	<true/>
 	<key>com.apple.private.managed-settings.apply</key>
 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>

```
### fileproviderd

> `/System/Library/Frameworks/FileProvider.framework/Support/fileproviderd`

```diff

 	<true/>
 	<key>com.apple.fileprovider.extension-host</key>
 	<true/>
+	<key>com.apple.fileprovider.fpck-service</key>
+	<true/>
 	<key>com.apple.fileprovider.import-cookie</key>
 	<true/>
 	<key>com.apple.fileprovider.resolver</key>

```
### FinanceImageProcessingService

> `/System/Library/Frameworks/FinanceKit.framework/XPCServices/FinanceImageProcessingService.xpc/FinanceImageProcessingService`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.financekit.image-processing</string>
+	<key>com.apple.developer.usersafety.client</key>
+	<string>analysis</string>
 	<key>com.apple.modelcatalog.full-access</key>
 	<true/>
 	<key>com.apple.modelmanager.inference</key>

 		<key>value</key>
 		<string>com.apple.Passbook</string>
 	</dict>
+	<key>com.apple.private.biome.read-write</key>
+	<array>
+		<string>GenerativeModels.GenerativeFunctions.Instrumentation</string>
+	</array>
 	<key>com.apple.private.email</key>
 	<true/>
 	<key>com.apple.private.network.socket-delegate</key>

 		<string>com.apple.appleneuralengine</string>
 		<string>com.apple.mobileasset.autoasset</string>
 		<string>com.apple.email.maild</string>
+		<string>com.apple.icloudmailagent.secret.xpc</string>
 		<string>com.apple.tccd</string>
 		<string>com.apple.webkit</string>
 	</array>

```
### financed

> `/System/Library/Frameworks/FinanceKit.framework/financed`

```diff

 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
-	<key>com.apple.private.corespotlight.bundleid</key>
-	<string>com.apple.Passbook</string>
 	<key>com.apple.private.corespotlight.internal</key>
 	<true/>
 	<key>com.apple.private.corespotlight.search.internal</key>

```
### com.apple.HealthKit.HealthDiagnosticExtension

> `/System/Library/Frameworks/HealthKit.framework/PlugIns/com.apple.HealthKit.HealthDiagnosticExtension.appex/com.apple.HealthKit.HealthDiagnosticExtension`

```diff

 		<string>com.apple.appconduitd.device-connection</string>
 		<string>com.apple.bluetooth.xpc</string>
 		<string>com.apple.healthappd.orchestration</string>
+		<string>com.apple.healthcontentd</string>
 		<string>com.apple.sleepd.sleepserver</string>
 	</array>
 	<key>com.apple.security.exception.nano-preference.read-only</key>

```
### healthd

> `/System/Library/Frameworks/HealthKit.framework/healthd`

```diff

 			</dict>
 		</dict>
 	</dict>
+	<key>com.apple.private.memorystatus</key>
+	<true/>
 	<key>com.apple.private.mobileinstall.allowedSPI</key>
 	<array>
 		<string>WaitForSystemAppMigrationToComplete</string>

 	<key>com.apple.private.usernotifications.bundle-identifiers</key>
 	<array>
 		<string>com.apple.ActivityMonitorApp</string>
+		<string>com.apple.Bridge</string>
 		<string>com.apple.Fitness</string>
 		<string>com.apple.Health.WatchPrivacyNotifications</string>
 		<string>com.apple.HeartRate</string>

 		<string>com.apple.coreaudio</string>
 		<string>com.apple.FitnessCoaching</string>
 		<string>com.apple.health.shared</string>
+		<string>com.apple.healthcontentd</string>
 		<string>com.apple.migrationpluginwrapper</string>
 		<string>com.apple.Mind</string>
 		<string>com.apple.Mobility.notifications</string>

```
### HomeKitDiagnosticExtension

> `/System/Library/Frameworks/HomeKit.framework/PlugIns/HomeKitDiagnosticExtension.appex/HomeKitDiagnosticExtension`

```diff

 	</array>
 	<key>com.apple.private.wifivelocity</key>
 	<true/>
+	<key>com.apple.security.app-sandbox</key>
+	<true/>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/tmp/HKSV/</string>

```
### coreauthd

> `/System/Library/Frameworks/LocalAuthentication.framework/Support/coreauthd`

```diff

 	<true/>
 	<key>com.apple.private.ctk.token-access.allow</key>
 	<true/>
+	<key>com.apple.private.darwin-notification.restrict-post.LocalAuthentication.ui.dismissed</key>
+	<true/>
+	<key>com.apple.private.darwin-notification.restrict-post.LocalAuthentication.ui.presented</key>
+	<true/>
 	<key>com.apple.private.hid.client.event-filter</key>
 	<true/>
 	<key>com.apple.private.intelligenceplatform.client-identifier</key>

```
### applicensedeliveryd

> `/System/Library/Frameworks/ManagedAppDistribution.framework/Support/applicensedeliveryd`

```diff

 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.enforce-checked-pointer-arithmetic-overflow</key>
+	<true/>
 	<key>com.apple.security.hardened-process.dyld-ro</key>
 	<true/>
-	<key>com.apple.security.hardened-process.enhanced-security-version</key>
-	<integer>1</integer>
+	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
+	<string>2</string>
 	<key>com.apple.security.hardened-process.hardened-heap</key>
 	<true/>
 	<key>com.apple.security.hardened-process.platform-restrictions</key>

```
### managedappdistributiond

> `/System/Library/Frameworks/ManagedAppDistribution.framework/Support/managedappdistributiond`

```diff

 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.enforce-checked-pointer-arithmetic-overflow</key>
+	<true/>
 	<key>com.apple.security.hardened-process.dyld-ro</key>
 	<true/>
-	<key>com.apple.security.hardened-process.enhanced-security-version</key>
-	<integer>1</integer>
+	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
+	<string>2</string>
 	<key>com.apple.security.hardened-process.hardened-heap</key>
 	<true/>
 	<key>com.apple.security.hardened-process.platform-restrictions</key>

```

### 🆕 NEAppReplacement

> `/System/Library/Frameworks/NetworkExtension.framework/PlugIns/NEAppReplacement.appex/NEAppReplacement`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.private.nehelper.privileged</key>
	<true/>
	<key>com.apple.private.networkextension.configuration</key>
	<string>super</string>
</dict>
</plist>

```
### CircleJoinRequested

> `/System/Library/Frameworks/Security.framework/CircleJoinRequested/CircleJoinRequested`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>CircleJoinRequested</string>
+	<key>com.apple.cdp.utility</key>
+	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
 	<key>com.apple.securebackupd.access</key>

```
### shazamd

> `/System/Library/Frameworks/ShazamKit.framework/shazamd`

```diff

 	<true/>
 	<key>com.apple.private.aop-audio.user-access</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.applemediaservices</key>

 		<string>com.apple.linkd.extension</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.linkd.transcript</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.siri.VoiceShortcuts.xpc</string>
 		<string>com.apple.fpsd</string>
 		<string>com.apple.fairplayd</string>

```
### localspeechrecognition

> `/System/Library/Frameworks/Speech.framework/XPCServices/localspeechrecognition.xpc/localspeechrecognition`

```diff

 	<true/>
 	<key>com.apple.application-identifier</key>
 	<string>com.apple.speech.localspeechrecognition</string>
+	<key>com.apple.developer.networking.multipath_extended</key>
+	<true/>
 	<key>com.apple.generativeexperiences.availabilityService</key>
 	<true/>
 	<key>com.apple.mkb.usersession.info</key>

 	<true/>
 	<key>com.apple.private.security.storage.SiriVocabulary</key>
 	<true/>
+	<key>com.apple.private.system-keychain</key>
+	<true/>
 	<key>com.apple.private.tcc.manager.check-by-audit-token</key>
 	<array>
 		<string>kTCCServiceSpeechRecognition</string>

 		<string>com.apple.EmojiPreferences</string>
 		<string>com.apple.speech.localspeechrecognition</string>
 	</array>
+	<key>com.apple.security.network.client</key>
+	<true/>
 	<key>com.apple.security.ts.mobile-keybag-access</key>
 	<true/>
 	<key>com.apple.security.ts.opengl-or-metal</key>

 	</array>
 	<key>com.apple.uservault</key>
 	<true/>
+	<key>fairplay-client</key>
+	<string>511712240</string>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>com.apple.icl</string>
+		<string>com.apple.siri.osprey</string>
 	</array>
 	<key>platform-application</key>
 	<true/>

```
### translationd

> `/System/Library/Frameworks/Translation.framework/translationd`

```diff

 	<true/>
 	<key>com.apple.private.feedbacklogger</key>
 	<true/>
+	<key>com.apple.private.kernel.work-interval</key>
+	<true/>
 	<key>com.apple.private.network.socket-delegate</key>
 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>

 	</array>
 	<key>com.apple.private.security.storage.MobileAssetGenerativeModels</key>
 	<true/>
+	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
+	<true/>
 	<key>com.apple.private.speech.synthesis.custom.voices.allow</key>
 	<true/>
 	<key>com.apple.security.application-groups</key>

 		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
 		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_Translation_MMAssets/</string>
 		<string>/private/var/mobile/Library/com.apple.modelcatalog/sideload/</string>
+		<string>/private/var/db/os_eligibility/eligibility.plist</string>
+		<string>/private/var/db/eligibilityd/eligibility.plist</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>

```
### wirelessinsightsd

> `/System/Library/Frameworks/WirelessInsights.framework/Support/wirelessinsightsd`

```diff

 	<true/>
 	<key>com.apple.maps.model-access</key>
 	<true/>
+	<key>com.apple.maps.suggestions.sources</key>
+	<true/>
 	<key>com.apple.nano.nanoregistry.generalaccess</key>
 	<true/>
 	<key>com.apple.navigation.spi</key>

```
### DeviceActivityReportService

> `/System/Library/Frameworks/_DeviceActivity_SwiftUI.framework/PlugIns/DeviceActivityReportService.appex/DeviceActivityReportService`

```diff

 	<array>
 		<string>App.MediaUsage</string>
 		<string>App.WebUsage</string>
+		<string>Demo.ScreenTime.AppUsage</string>
+		<string>Demo.ScreenTime.DisplayBacklight</string>
+		<string>Demo.ScreenTime.MediaUsage</string>
+		<string>Demo.ScreenTime.Notifications</string>
+		<string>Demo.ScreenTime.NowPlaying</string>
+		<string>Demo.ScreenTime.WebUsage</string>
 		<string>Device.Display.Backlight</string>
 		<string>Intelligence.Usage</string>
 		<string>Media.NowPlaying</string>

```

### 🆕 HIDSecureInputSessionFilter

> `/System/Library/HIDPlugins/SessionFilters/HIDSecureInputSessionFilter.plugin/HIDSecureInputSessionFilter`

- No entitlements *(yet)*

### 🆕 SyncAgentMultitouchSessionFilter

> `/System/Library/HIDPlugins/SessionFilters/SyncAgentMultitouchSessionFilter.plugin/SyncAgentMultitouchSessionFilter`

- No entitlements *(yet)*

### 🆕 HealthEvaluationsHealthDaemonPlugin

> `/System/Library/Health/Plugins/HealthEvaluationsHealthDaemonPlugin.bundle/HealthEvaluationsHealthDaemonPlugin`

- No entitlements *(yet)*

### 🆕 HealthFactsDaemonPlugin

> `/System/Library/Health/Plugins/HealthFactsDaemonPlugin.bundle/HealthFactsDaemonPlugin`

- No entitlements *(yet)*

### 🆕 HealthHistoryDaemonPlugin

> `/System/Library/Health/Plugins/HealthHistoryDaemonPlugin.bundle/HealthHistoryDaemonPlugin`

- No entitlements *(yet)*

### 🆕 HealthReportHealthDaemonPlugin

> `/System/Library/Health/Plugins/HealthReportHealthDaemonPlugin.bundle/HealthReportHealthDaemonPlugin`

- No entitlements *(yet)*

### 🆕 LabKitDaemonPlugin

> `/System/Library/Health/Plugins/LabKitDaemonPlugin.bundle/LabKitDaemonPlugin`

- No entitlements *(yet)*

### 🆕 SurveyKitDaemonPlugin

> `/System/Library/Health/Plugins/SurveyKitDaemonPlugin.bundle/SurveyKitDaemonPlugin`

- No entitlements *(yet)*

### 🆕 PerceptionLocation

> `/System/Library/LocationBundles/PerceptionLocation.bundle/PerceptionLocation`

- No entitlements *(yet)*

### 🆕 RelevanceIntelligence

> `/System/Library/LocationBundles/RelevanceIntelligence.bundle/RelevanceIntelligence`

- No entitlements *(yet)*

### 🆕 AudioIntelligencePhoneSettings

> `/System/Library/NanoPreferenceBundles/General/AudioIntelligencePhoneSettings.bundle/AudioIntelligencePhoneSettings`

- No entitlements *(yet)*

### 🆕 AudioIntelligencePhoneBuddyFlow

> `/System/Library/NanoPreferenceBundles/SetupBundles/AudioIntelligencePhoneBuddyFlow.bundle/AudioIntelligencePhoneBuddyFlow`

- No entitlements *(yet)*

### 🆕 AmbientHostConfigurationProvider

> `/System/Library/Posters/HostConfigurationProviders/AmbientHostConfigurationProvider.bundle/AmbientHostConfigurationProvider`

- No entitlements *(yet)*

### 🆕 HomeDeveloperSettings

> `/System/Library/PreferenceBundles/HomeDeveloperSettings.bundle/HomeDeveloperSettings`

- No entitlements *(yet)*

### 🆕 PassbookStoragePlugin

> `/System/Library/PreferenceBundles/StoragePlugins/PassbookStoragePlugin.bundle/PassbookStoragePlugin`

- No entitlements *(yet)*
### BundledIntentHandler

> `/System/Library/PrivateFrameworks/ActionKit.framework/PlugIns/BundledIntentHandler.appex/BundledIntentHandler`

```diff

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
-		<string>com.apple.accessibility.AXSpringBoardServer</string>
 		<string>com.apple.backboard.hid.services</string>
 		<string>com.apple.backlightd</string>
 		<string>com.apple.biome.access.user</string>

 		<string>com.apple.springboard</string>
 		<string>com.apple.uikitservices.userInterfaceStyleMode</string>
 	</array>
+	<key>com.apple.springboard.orientation-lock-service</key>
+	<true/>
 	<key>com.apple.wifi.manager-access</key>
 	<true/>
 	<key>platform-application</key>

```
### agentstored

> `/System/Library/PrivateFrameworks/AgentSessionKitRuntime.framework/agentstored`

```diff

 		<string>com.apple.containermanagerd</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.linkd.extension</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.photos.service</string>
 		<string>com.apple.tccd</string>
 		<string>com.apple.tccd.system</string>

 	<string>com.apple.GenerativeFunctions.agentstored</string>
 	<key>com.apple.siri.VoiceShortcuts.xpc</key>
 	<true/>
+	<key>com.apple.trial.client</key>
+	<array>
+		<string>INTELLIGENCE_PLATFORM_AGENTSESSIONKIT</string>
+	</array>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>com.apple.cfnetwork</string>

```
### AirPlaySenderService

> `/System/Library/PrivateFrameworks/AirPlaySenderKit.framework/XPCServices/AirPlaySenderService.xpc/AirPlaySenderService`

```diff

 	<true/>
 	<key>com.apple.PairingManager.Read</key>
 	<true/>
+	<key>com.apple.PairingManager.RemovePeer</key>
+	<true/>
 	<key>com.apple.PairingManager.Write</key>
 	<true/>
 	<key>com.apple.QuartzCore.displayable-context</key>

 	<true/>
 	<key>com.apple.private.corewifi</key>
 	<true/>
+	<key>com.apple.private.darwin-notification.restrict-post.AirPlay.DACP.mutetoggle</key>
+	<true/>
+	<key>com.apple.private.darwin-notification.restrict-post.AirPlay.DACP.volumedown</key>
+	<true/>
+	<key>com.apple.private.darwin-notification.restrict-post.AirPlay.DACP.volumeup</key>
+	<true/>
 	<key>com.apple.private.network.socket-delegate</key>
 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>

```
### AppIntentsLiveEntityService

> `/System/Library/PrivateFrameworks/AppIntentsLiveEntitySupport.framework/XPCServices/AppIntentsLiveEntityService.xpc/AppIntentsLiveEntityService`

```diff

 	<true/>
 	<key>com.apple.linkd.transcript.privileged</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>

 	<array>
 		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.appprotectiond.read</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.linkd.extension</string>
 		<string>com.apple.linkd.mediator</string>
 		<string>com.apple.linkd.registry</string>

```
### AppIntentsRunnerXPCService

> `/System/Library/PrivateFrameworks/AppIntentsServices.framework/XPCServices/AppIntentsRunnerXPCService.xpc/AppIntentsRunnerXPCService`

```diff

 	<true/>
 	<key>com.apple.private.corespotlight.search.internal</key>
 	<true/>
+	<key>com.apple.private.dmd.policy</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
 		<key>AppEntityDonation</key>

 		<string>com.apple.linkd.transcript</string>
 		<string>com.apple.locationd.synchronous</string>
 	</array>
+	<key>com.apple.security.exception.process-info</key>
+	<true/>
 	<key>com.apple.security.ts.read-any-bundle</key>
 	<true/>
 	<key>com.apple.usermanagerd.persona.fetch</key>

```
### ASDFollowUpExtension

> `/System/Library/PrivateFrameworks/AppStoreDaemon.framework/PlugIns/ASDFollowUpExtension.appex/ASDFollowUpExtension`

```diff

 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.enforce-checked-pointer-arithmetic-overflow</key>
+	<true/>
 	<key>com.apple.security.hardened-process.dyld-ro</key>
 	<true/>
-	<key>com.apple.security.hardened-process.enhanced-security-version</key>
-	<integer>1</integer>
+	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
+	<string>2</string>
 	<key>com.apple.security.hardened-process.hardened-heap</key>
 	<true/>
 	<key>com.apple.security.hardened-process.platform-restrictions</key>

```
### ASDUserNotificationExtension

> `/System/Library/PrivateFrameworks/AppStoreDaemon.framework/PlugIns/ASDUserNotificationExtension.appex/ASDUserNotificationExtension`

```diff

 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.enforce-checked-pointer-arithmetic-overflow</key>
+	<true/>
 	<key>com.apple.security.hardened-process.dyld-ro</key>
 	<true/>
-	<key>com.apple.security.hardened-process.enhanced-security-version</key>
-	<integer>1</integer>
+	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
+	<string>2</string>
 	<key>com.apple.security.hardened-process.hardened-heap</key>
 	<true/>
 	<key>com.apple.security.hardened-process.platform-restrictions</key>

```
### appstored

> `/System/Library/PrivateFrameworks/AppStoreDaemon.framework/Support/appstored`

```diff

 	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
+	<key>com.apple.private.appmanagedfeatures.configuration</key>
+	<true/>
 	<key>com.apple.private.assets.accessible-asset-types</key>
 	<array>
 		<string>com.apple.MobileAsset.SystemApp</string>

 	<key>com.apple.private.biome.read-only</key>
 	<array>
 		<string>AppClipLaunch</string>
+		<string>App.ExtensionUsage</string>
 		<string>App.InFocus</string>
 		<string>FrontBoard.DisplayElement</string>
 		<string>OSAnalytics.Stability.Crash</string>

 	<true/>
 	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
 	<true/>
+	<key>com.apple.private.sessionkit.custom-platter-target</key>
+	<true/>
+	<key>com.apple.private.sessionkit.sessionRequest</key>
+	<true/>
 	<key>com.apple.private.storekit</key>
 	<array>
 		<string>ExternalGateway</string>

 		<string>com.apple.ScreenTimeAgent.exception</string>
 		<string>com.apple.ScreenTimeAgent.private</string>
 		<string>com.apple.ScreenTimeSettingsAgent.private</string>
+		<string>com.apple.appmanagedfeatures.configuration</string>
+		<string>com.apple.sessionservices</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.enforce-checked-pointer-arithmetic-overflow</key>
+	<true/>
 	<key>com.apple.security.hardened-process.dyld-ro</key>
 	<true/>
-	<key>com.apple.security.hardened-process.enhanced-security-version</key>
-	<integer>1</integer>
+	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
+	<string>2</string>
 	<key>com.apple.security.hardened-process.hardened-heap</key>
 	<true/>
 	<key>com.apple.security.hardened-process.platform-restrictions</key>

```
### appleaccounttransparencyd

> `/System/Library/PrivateFrameworks/AppleAccountTransparency.framework/appleaccounttransparencyd`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.appleaccounttransparencyd</string>
+	<key>aps-connection-initiate</key>
+	<true/>
 	<key>com.apple.accounts.appleaccount.fullaccess</key>
 	<true/>
 	<key>com.apple.application-identifier</key>

 	<true/>
 	<key>com.apple.cdp.telemetry</key>
 	<true/>
+	<key>com.apple.developer.device-information.user-assigned-device-name</key>
+	<true/>
 	<key>com.apple.duet.activityscheduler.allow</key>
 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>

 	<string>temporary-sandbox</string>
 	<key>com.apple.private.security.daemon-container</key>
 	<true/>
+	<key>com.apple.security.exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.apsd</string>
+	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
 		<string>com.apple.appleaccounttransparencyd</string>

```
### AAUIFollowUpExtension

> `/System/Library/PrivateFrameworks/AppleAccountUI.framework/PlugIns/AAUIFollowUpExtension.appex/AAUIFollowUpExtension`

```diff

 	<true/>
 	<key>com.apple.cdp.recoverykey</key>
 	<true/>
+	<key>com.apple.cdp.statemachine</key>
+	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
 	<key>com.apple.coreduetd.allow</key>
 	<true/>
 	<key>com.apple.coreduetd.people</key>

```
### AppleIntelligenceReportingProcessingService

> `/System/Library/PrivateFrameworks/AppleIntelligenceReportingProcessing.framework/XPCServices/AppleIntelligenceReportingProcessingService.xpc/AppleIntelligenceReportingProcessingService`

```diff

 	<true/>
 	<key>com.apple.private.assets.bypass-asset-types-check</key>
 	<true/>
-	<key>com.apple.private.biome.read-write</key>
+	<key>com.apple.private.biome.read-only</key>
 	<array>
+		<string>AssetDelivery.UAF.AssetSetAlterActivity</string>
+		<string>AssetDelivery.UAF.AssetSetStatus</string>
 		<string>AssetDelivery.UAF.DailyStatus</string>
 	</array>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>

 		<dict>
 			<key>Streams</key>
 			<dict>
+				<key>AssetDelivery.UAF.AssetSetAlterActivity</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+				<key>AssetDelivery.UAF.AssetSetStatus</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>AssetDelivery.UAF.DailyStatus</key>
 				<dict>
 					<key>mode</key>
-					<string>read-write</string>
+					<string>read-only</string>
 				</dict>
 			</dict>
 		</dict>

```
### AMSFollowUpExtension

> `/System/Library/PrivateFrameworks/AppleMediaServices.framework/PlugIns/AMSFollowUpExtension.appex/AMSFollowUpExtension`

```diff

 	<true/>
 	<key>com.apple.private.appstorecomponents</key>
 	<true/>
+	<key>com.apple.private.appstorecomponents.small-offer-button</key>
+	<true/>
 	<key>com.apple.private.appstored</key>
 	<array>
 		<string>Library</string>

```
### amsaccountsd

> `/System/Library/PrivateFrameworks/AppleMediaServices.framework/amsaccountsd`

```diff

 	<array>
 		<string>com.apple.applemediaservices.multiuser</string>
 		<string>com.apple.applemediaservices.multiuser.qa</string>
+		<string>com.apple.ist.aml.ageassurance</string>
 	</array>
 	<key>com.apple.developer.icloud-services</key>
 	<array>

 	<true/>
 	<key>com.apple.private.cfnetwork.har-capture-amp</key>
 	<true/>
+	<key>com.apple.private.cloudkit.buddyAccess</key>
+	<true/>
 	<key>com.apple.private.cloudkit.masquerade</key>
 	<true/>
 	<key>com.apple.private.cloudkit.serviceNameForContainerMap</key>

```
### amsengagementd

> `/System/Library/PrivateFrameworks/AppleMediaServicesUI.framework/amsengagementd`

```diff

 	</array>
 	<key>com.apple.security.hardened-process</key>
 	<true/>
-	<key>com.apple.security.hardened-process.dyld-ro</key>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
-	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
-	<string>2</string>
-	<key>com.apple.security.hardened-process.hardened-heap</key>
+	<key>com.apple.security.hardened-process.checked-allocations.enforce-checked-pointer-arithmetic-overflow</key>
 	<true/>
-	<key>com.apple.security.hardened-process.platform-restrictions-string</key>
+	<key>com.apple.security.hardened-process.checked-allocations.soft-mode</key>
+	<true/>
+	<key>com.apple.security.hardened-process.enhanced-security-version-string</key>
 	<string>2</string>
 	<key>com.apple.security.ts.cloudkit-client</key>
 	<true/>

```
### apsd

> `/System/Library/PrivateFrameworks/ApplePushService.framework/apsd`

```diff

 	<array>
 		<string>com.apple.private.alloy.pushproxy</string>
 	</array>
+	<key>com.apple.private.ids.region-store</key>
+	<true/>
 	<key>com.apple.private.lockdown.finegrained-get</key>
 	<array>
 		<string>NULL/DevicePrivateKey</string>

```
### assistant_service

> `/System/Library/PrivateFrameworks/AssistantServices.framework/assistant_service`

```diff

 	<true/>
 	<key>com.apple.appprotectiond.write.access</key>
 	<true/>
+	<key>com.apple.assistant.analytics</key>
+	<true/>
 	<key>com.apple.assistant.flow_service</key>
 	<true/>
 	<key>com.apple.assistant.multiuser.service</key>

 	<true/>
 	<key>com.apple.maps.ipc-access</key>
 	<true/>
+	<key>com.apple.maps.suggestions.sources</key>
+	<true/>
 	<key>com.apple.mediaplayer.radio.private</key>
 	<true/>
 	<key>com.apple.mediaremote.device-info</key>

 	<key>com.apple.private.tcc.manager.access.delete</key>
 	<array>
 		<string>kTCCServiceSiri</string>
+		<string>kTCCServiceSiriAccess</string>
 	</array>
 	<key>com.apple.private.tcc.manager.access.modify</key>
 	<array>
 		<string>kTCCServiceSiri</string>
 		<string>kTCCServiceLocation</string>
+		<string>kTCCServiceSiriAccess</string>
 	</array>
 	<key>com.apple.private.tcc.manager.access.read</key>
 	<array>

 		<string>com.apple.managedappdistributiond.xpc</string>
 		<string>com.apple.icloud.searchparty.locationfetch.items</string>
 		<string>com.apple.icloud.searchpartyd.securelocations</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.linkd.extension</string>
 		<string>com.apple.carpd.xpc</string>

```
### assistantd

> `/System/Library/PrivateFrameworks/AssistantServices.framework/assistantd`

```diff

 	<true/>
 	<key>com.apple.appprotectiond.write.access</key>
 	<true/>
+	<key>com.apple.assistant.analytics</key>
+	<true/>
 	<key>com.apple.assistant.analytics-observation</key>
 	<true/>
 	<key>com.apple.assistant.cdm.client</key>

 	</array>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.appintents.trusted-entity-identifier</key>

 	<true/>
 	<key>com.apple.private.darwin-notification.restrict-post.assistant.speech-request</key>
 	<true/>
+	<key>com.apple.private.device-configuration.effective-configuration-ids.read</key>
+	<array>
+		<string>com.apple.modelcatalog</string>
+	</array>
 	<key>com.apple.private.domain-extension</key>
 	<true/>
 	<key>com.apple.private.e5rt.sharing-e5-bundles-allowed</key>

 	<true/>
 	<key>com.apple.private.security.storage.MobileAssetGenerativeModels</key>
 	<true/>
+	<key>com.apple.private.security.storage.PhotosLibraries</key>
+	<true/>
 	<key>com.apple.private.security.storage.SiriInference</key>
 	<true/>
 	<key>com.apple.private.security.storage.SiriReferenceResolution</key>

 		<string>com.apple.corespeech.corespeechd.xpc</string>
 		<string>com.apple.corespeech.speechmodeltraining.xpc</string>
 		<string>com.apple.corespeech.voicetriggerservice</string>
+		<string>com.apple.DeviceConfigurationAgent.consumer</string>
+		<string>com.apple.DeviceConfigurationAgent.consumer.async</string>
+		<string>com.apple.DeviceConfigurationAgent.publisher</string>
 		<string>com.apple.duetactivityscheduler</string>
 		<string>com.apple.eligibilityd</string>
 		<string>com.apple.fairplayd</string>

 		<string>com.apple.CloudSubscriptionFeatures.optIn</string>
 		<string>com.apple.GenerativeFunctions.GenerativeFunctionsInstrumentation</string>
 		<string>com.apple.GEO</string>
-		<string>com.apple.gms.availability</string>
 		<string>com.apple.HeadGestures</string>
 		<string>com.apple.homed</string>
 		<string>com.apple.homed.notbackedup</string>

 		<string>com.apple.mobileslideshow</string>
 		<string>com.apple.MobileSMS</string>
 		<string>com.apple.modelcatalog.ajax</string>
+		<string>com.apple.morphology</string>
+		<string>com.apple.morphology.internal</string>
 		<string>com.apple.purplebuddy</string>
 		<string>com.apple.SiriCarouselAlert</string>
 		<string>com.apple.SiriViewService</string>

 		<string>com.apple.assistant.backedup</string>
 		<string>com.apple.assistant.logging</string>
 		<string>com.apple.assistant.nano</string>
+		<string>com.apple.assistant.public</string>
 		<string>com.apple.assistant.settings</string>
 		<string>com.apple.assistant.support</string>
 		<string>com.apple.assistant.token</string>

 		<string>com.apple.coremedia</string>
 		<string>com.apple.corespeechdatacollection</string>
 		<string>com.apple.generativepartnerservicesettings</string>
+		<string>com.apple.gms.availability</string>
 		<string>com.apple.internal.ck</string>
 		<string>com.apple.itunescloud</string>
 		<string>com.apple.mobilecal</string>

 	<array>
 		<string>kern.exclaves_status</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.soft-mode</key>
+	<true/>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AGXCommandQueue</string>

 	<key>com.apple.security.temporary-exception.shared-preference.read-only</key>
 	<array>
 		<string>com.apple.assistant.backedup</string>
+		<string>com.apple.gms.availability</string>
 	</array>
 	<key>com.apple.security.ts.addressbook</key>
 	<true/>

 	<true/>
 	<key>com.apple.siri.scda</key>
 	<true/>
+	<key>com.apple.siri.shared_flow_plugin_service</key>
+	<true/>
 	<key>com.apple.siri.siriaudio-helper</key>
 	<true/>
 	<key>com.apple.siri.sync_deep_verification</key>

```
### akd

> `/System/Library/PrivateFrameworks/AuthKit.framework/akd`

```diff

 	<true/>
 	<key>com.apple.accounts.idms.fullaccess</key>
 	<true/>
+	<key>com.apple.appleaccount.transparency.metadata</key>
+	<true/>
 	<key>com.apple.appletv.pbs.user-presentation-service-access</key>
 	<true/>
 	<key>com.apple.apsd.ios-device-push-token</key>

 	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
+	<key>com.apple.cdp.telemetry</key>
+	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
 	<key>com.apple.cdp.walrus</key>
 	<true/>
 	<key>com.apple.coreidvd.spi</key>

 	<true/>
 	<key>com.apple.private.security.daemon-container</key>
 	<true/>
+	<key>com.apple.private.security.restricted-application-groups</key>
+	<array>
+		<string>group.com.apple.akd</string>
+	</array>
 	<key>com.apple.private.security.storage.Safari</key>
 	<true/>
 	<key>com.apple.private.security.storage.os_eligibility.readonly</key>

 	<key>com.apple.security.application-groups</key>
 	<array>
 		<string>com.apple.CoreODI</string>
+		<string>group.com.apple.akd</string>
 	</array>
 	<key>com.apple.security.attestation.access</key>
 	<true/>

 		<string>com.apple.mobileactivationd</string>
 		<string>com.apple.devicecheckd</string>
 		<string>com.apple.AuthenticationServicesCore.AuthenticationServicesAgent</string>
+		<string>com.apple.appleaccount.transparency</string>
 		<string>com.apple.server.bluetooth.le.att.xpc</string>
 		<string>com.apple.PairingManager</string>
 		<string>com.apple.asktod</string>

 		<string>com.apple.AuthKit.AgeRangeSettingsCache</string>
 		<string>com.apple.AuthKit</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.soft-mode</key>
+	<true/>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AvpFairPlayUserClient</string>

```
### AKFollowUpExtension

> `/System/Library/PrivateFrameworks/AuthKitUI.framework/PlugIns/AKFollowUpExtension.appex/AKFollowUpExtension`

```diff

 	<true/>
 	<key>com.apple.cdp.followup</key>
 	<true/>
+	<key>com.apple.cdp.statemachine</key>
+	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
+	<key>com.apple.cdp.walrus</key>
+	<true/>
 	<key>com.apple.coretelephony.Identity.get</key>
 	<true/>
 	<key>com.apple.icloud.findmydeviced.access</key>

```
### biomed

> `/System/Library/PrivateFrameworks/BiomeStreams.framework/Support/biomed`

```diff

 	<true/>
 	<key>com.apple.private.sqlite.sqlite-encryption</key>
 	<true/>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.userprofiles.read</key>
 	<true/>
 	<key>com.apple.private.xpc.launchd.per-user-lookup</key>

```
### cksharingmanagementd

> `/System/Library/PrivateFrameworks/CKSharingManagementDaemon.framework/Support/cksharingmanagementd`

```diff

 	<true/>
 	<key>com.apple.runningboard.launchprocess</key>
 	<true/>
+	<key>com.apple.security.exception.files.absolute-path.read-only</key>
+	<array>
+		<string>/private/var/containers/Bundle/Application/</string>
+		<string>/Applications/</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.private.alloy.cloudkit.sharing.management-idswake</string>
 	</array>
+	<key>com.apple.security.exception.process-info</key>
+	<true/>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
 		<string>com.apple.CloudKit</string>

```
### calaccessd

> `/System/Library/PrivateFrameworks/CalendarDaemon.framework/Support/calaccessd`

```diff

 		<string>com.apple.DeviceConfigurationAgent.consumer</string>
 		<string>com.apple.deviceconfigurationd.consumer</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.containment.ipc</key>
+	<true/>
+	<key>com.apple.security.hardened-process.dyld-ro</key>
+	<true/>
+	<key>com.apple.security.hardened-process.hardened-heap</key>
+	<true/>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>RootDomainUserClient</string>

```
### callintelligenced

> `/System/Library/PrivateFrameworks/CallIntelligence.framework/callintelligenced`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.callintelligenced.service</string>
+	<key>com.apple.CallHistory.sync.allow</key>
+	<true/>
 	<key>com.apple.CommCenter.fine-grained</key>
 	<array>
 		<string>private</string>

 	<true/>
 	<key>com.apple.coretelephony.Identity.get</key>
 	<true/>
+	<key>com.apple.duet.activityscheduler.allow</key>
+	<true/>
 	<key>com.apple.facetimemessagestored.service</key>
 	<array>
 		<string>access-facetime-messaging</string>

 		<string>com.apple.PerfPowerTelemetryClientRegistrationService</string>
 		<string>com.apple.TextUnderstanding.process</string>
 		<string>com.apple.generativeexperiences.agentSessionStore</string>
+		<string>com.apple.duetactivityscheduler</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.xpc-service-name</key>
 	<array>

 		<string>com.apple.assistant.support</string>
 		<string>com.apple.assistant.backedup</string>
 		<string>com.apple.facetime.bag</string>
+		<string>com.apple.callintelligenced</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### CategoriesService

> `/System/Library/PrivateFrameworks/Categories.framework/XPCServices/CategoriesService.xpc/CategoriesService`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>com.apple.private.applemediaservices</key>
+	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
 	<key>com.apple.private.network.socket-delegate</key>

 	<true/>
 	<key>com.apple.security.network.client</key>
 	<true/>
+	<key>fairplay-client</key>
+	<string>511712240</string>
+	<key>keychain-access-groups</key>
+	<array>
+		<string>apple</string>
+	</array>
 </dict>
 </plist>
 

```
### chronod

> `/System/Library/PrivateFrameworks/ChronoCore.framework/Support/chronod`

```diff

 	<true/>
 	<key>com.apple.private.activitykit.unthrottledAPIRequester</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.application-service-browse</key>
 	<true/>
 	<key>com.apple.private.aps-connection-initiate</key>

 		<string>com.apple.private.corewifi-xpc</string>
 		<string>com.apple.iconservices</string>
 		<string>com.apple.siri.VoiceShortcuts.xpc</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.linkd.extension</string>
 		<string>com.apple.linkd.transcript</string>

```

### 🆕 SimpleClockPosterExtension

> `/System/Library/PrivateFrameworks/ClockFacePosters.framework/PlugIns/SimpleClockPosterExtension.appex/SimpleClockPosterExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>PRWantsLocation</key>
	<true/>
	<key>application-identifier</key>
	<string>com.apple.ClockFacePosters.SimpleAnalogPosterExtension</string>
	<key>com.apple.QuartzCore.global-capture</key>
	<true/>
	<key>com.apple.QuartzCore.secure-mode</key>
	<true/>
	<key>com.apple.application-identifier</key>
	<string>com.apple.ClockFacePosters.SimpleAnalogPosterExtension</string>
	<key>com.apple.backboardd.cancelsTouchesInHostedContent</key>
	<true/>
	<key>com.apple.backboardd.hostCanRequireTouchesFromHostedContent</key>
	<true/>
	<key>com.apple.backboardd.hostCanRequireTouchesFromHostedContent - 2</key>
	<true/>
	<key>com.apple.chrono.widgetRenderer</key>
	<true/>
	<key>com.apple.chronod.toolservices</key>
	<true/>
	<key>com.apple.chronoservices</key>
	<true/>
	<key>com.apple.developer.weatherkit</key>
	<true/>
	<key>com.apple.locationd.effective_bundle</key>
	<true/>
	<key>com.apple.locationd.prompt_behavior</key>
	<true/>
	<key>com.apple.locationd.prompt_from_background</key>
	<true/>
	<key>com.apple.locationd.usage_oracle</key>
	<true/>
	<key>com.apple.nano.nanoregistry.generalaccess</key>
	<true/>
	<key>com.apple.posterkit.enhanced-memory-limits</key>
	<true/>
	<key>com.apple.posterkit.provider</key>
	<true/>
	<key>com.apple.private.associated-domains</key>
	<true/>
	<key>com.apple.private.chrono-extension-host</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.mobiletimerd</key>
	<true/>
	<key>com.apple.private.security.storage.chronod</key>
	<true/>
	<key>com.apple.runningboard.assertions.chronod</key>
	<true/>
	<key>com.apple.runningboard.assertions.frontboard</key>
	<true/>
	<key>com.apple.runningboard.hereditarygrantoriginator</key>
	<true/>
	<key>com.apple.runningboard.launchprocess</key>
	<true/>
	<key>com.apple.runningboard.primitiveattribute</key>
	<true/>
	<key>com.apple.runningboard.process-state</key>
	<true/>
	<key>com.apple.runningboard.terminateprocess</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/Applications/</string>
		<string>/private/var/containers/Bundle/Application/</string>
		<string>/var/mobile/Library/ChronoData/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/com.apple.chrono/</string>
		<string>/Library/Caches/com.apple.chrono/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/Caches/MappedImageCache/</string>
		<string>/Library/Caches/MappedImageCache/com.apple.ClockKitUI.configurableHands</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.systemstatus</string>
		<string>com.apple.MobileTimer.alarmserver</string>
		<string>com.apple.MobileTimer.timerserver</string>
		<string>com.apple.chronoservices</string>
		<string>com.apple.chrono.widgetcenterconnection</string>
		<string>com.apple.chrono.event-service.gamed</string>
		<string>com.apple.MobileTimer.timerserver</string>
		<string>com.apple.MobileTimer.alarmserver</string>
		<string>com.apple.systemstatus</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.Rushmore</string>
	</array>
	<key>com.apple.security.personal-information.location</key>
	<true/>
	<key>com.apple.springboard.widget-metrics</key>
	<true/>
	<key>com.apple.systemstatus.domains</key>
	<array>
		<string>status-bar-overrides</string>
	</array>
</dict>
</plist>

```

### 🆕 SimpleDigitalPosterExtension

> `/System/Library/PrivateFrameworks/ClockFacePosters.framework/PlugIns/SimpleDigitalPosterExtension.appex/SimpleDigitalPosterExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>PRWantsLocation</key>
	<true/>
	<key>application-identifier</key>
	<string>com.apple.ClockFacePosters.SimpleDigitalPosterExtension</string>
	<key>com.apple.QuartzCore.global-capture</key>
	<true/>
	<key>com.apple.QuartzCore.secure-mode</key>
	<true/>
	<key>com.apple.application-identifier</key>
	<string>com.apple.ClockFacePosters.SimpleDigitalPosterExtension</string>
	<key>com.apple.backboardd.cancelsTouchesInHostedContent</key>
	<true/>
	<key>com.apple.backboardd.hostCanRequireTouchesFromHostedContent</key>
	<true/>
	<key>com.apple.chrono.widgetRenderer</key>
	<true/>
	<key>com.apple.chronod.toolservices</key>
	<true/>
	<key>com.apple.chronoservices</key>
	<true/>
	<key>com.apple.developer.weatherkit</key>
	<true/>
	<key>com.apple.locationd.effective_bundle</key>
	<true/>
	<key>com.apple.locationd.prompt_behavior</key>
	<true/>
	<key>com.apple.locationd.prompt_from_background</key>
	<true/>
	<key>com.apple.locationd.usage_oracle</key>
	<true/>
	<key>com.apple.nano.nanoregistry.generalaccess</key>
	<true/>
	<key>com.apple.posterkit.enhanced-memory-limits</key>
	<true/>
	<key>com.apple.posterkit.provider</key>
	<true/>
	<key>com.apple.private.associated-domains</key>
	<true/>
	<key>com.apple.private.chrono-extension-host</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.mobiletimerd</key>
	<true/>
	<key>com.apple.private.security.storage.chronod</key>
	<true/>
	<key>com.apple.runningboard.assertions.chronod</key>
	<true/>
	<key>com.apple.runningboard.assertions.frontboard</key>
	<true/>
	<key>com.apple.runningboard.hereditarygrantoriginator</key>
	<true/>
	<key>com.apple.runningboard.launchprocess</key>
	<true/>
	<key>com.apple.runningboard.primitiveattribute</key>
	<true/>
	<key>com.apple.runningboard.process-state</key>
	<true/>
	<key>com.apple.runningboard.terminateprocess</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/Applications/</string>
		<string>/private/var/containers/Bundle/Application/</string>
		<string>/var/mobile/Library/ChronoData/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/com.apple.chrono/</string>
		<string>/Library/Caches/com.apple.chrono/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/Caches/MappedImageCache/</string>
		<string>/Library/Caches/MappedImageCache/com.apple.ClockKitUI.configurableHands</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.chrono.event-service.gamed</string>
		<string>com.apple.chrono.widgetcenterconnection</string>
		<string>com.apple.chronoservices</string>
		<string>com.apple.MobileTimer.timerserver</string>
		<string>com.apple.MobileTimer.alarmserver</string>
		<string>com.apple.systemstatus</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.Rushmore</string>
	</array>
	<key>com.apple.security.personal-information.location</key>
	<true/>
	<key>com.apple.springboard.widget-metrics</key>
	<true/>
	<key>com.apple.systemstatus.domains</key>
	<array>
		<string>status-bar-overrides</string>
	</array>
</dict>
</plist>

```
### com.apple.CloudDocs.iCloudDriveFileProviderManaged

> `/System/Library/PrivateFrameworks/CloudDocs.framework/PlugIns/com.apple.CloudDocs.iCloudDriveFileProviderManaged.appex/com.apple.CloudDocs.iCloudDriveFileProviderManaged`

```diff

 	<true/>
 	<key>com.apple.private.librarian.container-proxy</key>
 	<true/>
-	<key>com.apple.private.pluginkit.persona</key>
-	<string>host</string>
 	<key>com.apple.private.security.container-required</key>
 	<true/>
 	<key>com.apple.private.security.restricted-application-groups</key>

```
### cloudd

> `/System/Library/PrivateFrameworks/CloudKitDaemon.framework/Support/cloudd`

```diff

 	<array>
 		<string>RootDomainUserClient</string>
 	</array>
+	<key>com.apple.security.exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.sharereportingd</string>
+	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>
 	<key>com.apple.security.exception.shared-preference.read-write</key>

```
### cloudphotod

> `/System/Library/PrivateFrameworks/CloudPhotoLibrary.framework/Support/cloudphotod`

```diff

 	<key>com.apple.developer.icloud-extended-share-access</key>
 	<array>
 		<string>InProcessShareOwnerParticipantInfo</string>
+		<string>InProcessShareAccessRequests</string>
 	</array>
 	<key>com.apple.developer.icloud-services</key>
 	<array>

```
### com.apple.sbd

> `/System/Library/PrivateFrameworks/CloudServices.framework/Helpers/com.apple.sbd`

```diff

 	<array>
 		<string>UniqueDeviceID</string>
 	</array>
+	<key>com.apple.private.darwin-notification.restrict-post.EscrowSecurityAlert.reset</key>
+	<true/>
 	<key>com.apple.private.escrow-update</key>
 	<true/>
 	<key>com.apple.private.iaaccounts</key>

```
### assistant_cdmd

> `/System/Library/PrivateFrameworks/ContinuousDialogManagerService.framework/assistant_cdmd`

```diff

 		<string>com.apple.SiriNaturalLanguageParsing</string>
 		<string>com.apple.assistant.backedup</string>
 		<string>com.apple.assistant.support</string>
+		<string>com.apple.assistant.public</string>
 		<string>com.apple.UnifiedAssetFramework</string>
 		<string>com.apple.siri.vocabulary</string>
 		<string>com.apple.intelligenceflow</string>

```
### accessoryd

> `/System/Library/PrivateFrameworks/CoreAccessories.framework/Support/accessoryd`

```diff

 	</array>
 	<key>com.apple.private.ZhuGeSupport.CopyValue</key>
 	<true/>
+	<key>com.apple.private.accessories.transport-client</key>
+	<true/>
 	<key>com.apple.private.applecredentialmanager.allow</key>
 	<true/>
 	<key>com.apple.private.applecredentialmanager.devicerestrictedmode.allow</key>

 	<true/>
 	<key>com.apple.private.security.storage.Voicemail</key>
 	<true/>
+	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
+	<true/>
 	<key>com.apple.private.smcsensor.user-access</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

 	<true/>
 	<key>com.apple.security.attestation.access</key>
 	<true/>
+	<key>com.apple.security.exception.files.absolute-path.read-only</key>
+	<array>
+		<string>/private/var/db/os_eligibility/eligibility.plist</string>
+	</array>
 	<key>com.apple.security.exception.iokit-user-client-class</key>
 	<array>
 		<string>AppleCredentialManagerUserClient</string>

```
### ACCHWComponentAuthService

> `/System/Library/PrivateFrameworks/CoreAccessories.framework/XPCServices/ACCHWComponentAuthService.xpc/ACCHWComponentAuthService`

```diff

 	<true/>
 	<key>com.apple.keystore.sik.access</key>
 	<true/>
+	<key>com.apple.mobileactivationd.device-identifiers</key>
+	<true/>
+	<key>com.apple.mobileactivationd.spi</key>
+	<true/>
 	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
 	<array>
 		<string>UniqueChipID</string>

 	</array>
 	<key>com.apple.private.ZhuGeSupport.CopyValue</key>
 	<true/>
+	<key>com.apple.security.attestation.access</key>
+	<true/>
+	<key>com.apple.security.exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.mobileactivationd</string>
+	</array>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AppleAuthCPUserClient</string>
 	</array>
+	<key>keychain-access-groups</key>
+	<array>
+		<string>com.apple.mfiaccessory</string>
+	</array>
 </dict>
 </plist>
 

```
### analyticsagent

> `/System/Library/PrivateFrameworks/CoreAnalytics.framework/Support/analyticsagent`

```diff

 <dict>
 	<key>com.apple.accounts.appleaccount.fullaccess</key>
 	<true/>
+	<key>com.apple.bluetooth.system</key>
+	<true/>
 	<key>com.apple.duet.activityscheduler.allow</key>
 	<true/>
 	<key>com.apple.generativeexperiences.availabilityService</key>

 	<true/>
 	<key>com.apple.locationd.status</key>
 	<true/>
+	<key>com.apple.nano.nanoregistry.generalaccess</key>
+	<true/>
 	<key>com.apple.private.CoreAnalytics.ManagementCommands.allow</key>
 	<true/>
 	<key>com.apple.private.CoreAnalytics.Preferences.write</key>

 		<string>com.apple.locationd.desktop.registration</string>
 		<string>com.apple.locationd.desktop.synchronous</string>
 		<string>com.apple.locationd.desktop.spi</string>
+		<string>com.apple.bluetooth.xpc</string>
+		<string>com.apple.nanoprefsync</string>
+		<string>com.apple.FileCoordination</string>
+		<string>com.apple.nano.nanoregistry.paireddeviceregistry</string>
+		<string>com.apple.pairedsyncd.syncstate</string>
+	</array>
+	<key>com.apple.security.exception.nano-preference.read-only</key>
+	<array>
+		<string>com.apple.RelevancePlatform.AudioUnderstanding</string>
+		<string>com.apple.RelevancePlatform.MindPalaceEnrollment</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
 		<string>com.apple.gms.availability</string>
 		<string>kCFPreferencesAnyApplication</string>
+		<string>com.apple.RelevancePlatform.AudioUnderstanding</string>
+		<string>com.apple.RelevancePlatform.MindPalaceEnrollment</string>
+		<string>com.apple.nanoprefsyncd</string>
+		<string>com.apple.assistant.public</string>
+		<string>com.apple.assistant.support</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### cdpd

> `/System/Library/PrivateFrameworks/CoreCDP.framework/cdpd`

```diff

 	<true/>
 	<key>com.apple.authkit.client.internal</key>
 	<true/>
+	<key>com.apple.cdp.followup</key>
+	<true/>
+	<key>com.apple.cdp.recoverykey</key>
+	<true/>
+	<key>com.apple.cdp.statemachine</key>
+	<true/>
+	<key>com.apple.cdp.telemetry</key>
+	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
+	<key>com.apple.cdp.walrus</key>
+	<true/>
+	<key>com.apple.cdp.walrus.pcskeys</key>
+	<true/>
 	<key>com.apple.cdpproximitypairingservice.approvalserver</key>
 	<true/>
 	<key>com.apple.developer.device-information.user-assigned-device-name</key>

```
### contextstored

> `/System/Library/PrivateFrameworks/CoreDuetContext.framework/Resources/contextstored`

```diff

 	<true/>
 	<key>com.apple.CoreRoutine.LocationOfInterest</key>
 	<true/>
+	<key>com.apple.appprotectiond.read.access</key>
+	<true/>
 	<key>com.apple.avfoundation.allow-system-wide-context</key>
 	<true/>
 	<key>com.apple.backboard.client</key>

 	<array>
 		<string>Activity.Level</string>
 		<string>App.ContextualActions</string>
+		<string>App.ExtensionUsage</string>
 		<string>App.InFocus</string>
 		<string>App.Install</string>
 		<string>App.Intent</string>

 		<string>kTCCServiceLiverpool</string>
 		<string>kTCCServiceMicrophone</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.rapport.people</key>
 	<true/>
 	<key>com.apple.realitysimulation.entity-interaction-observer</key>

 		<string>com.apple.rapport.people</string>
 		<string>com.apple.private.corewifi.readonly-xpc</string>
 		<string>com.apple.milod.xpc.service</string>
+		<string>com.apple.appprotectiond.read</string>
 	</array>
 	<key>com.apple.security.hardened-process</key>
 	<true/>

```
### com.apple.siri.embeddedspeech

> `/System/Library/PrivateFrameworks/CoreEmbeddedSpeechRecognition.framework/XPCServices/com.apple.siri.embeddedspeech.xpc/com.apple.siri.embeddedspeech`

```diff

 	<array>
 		<string>com.apple.assistant</string>
 		<string>com.apple.assistant.backedup</string>
+		<string>com.apple.assistant.public</string>
 		<string>com.apple.assistant.support</string>
 		<string>com.apple.UnifiedAssetFramework</string>
 	</array>

```
### speechmaintenanced

> `/System/Library/PrivateFrameworks/CoreEmbeddedSpeechRecognition.framework/speechmaintenanced`

```diff

 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
+		<string>com.apple.assistant</string>
 		<string>com.apple.assistant.backedup</string>
+		<string>com.apple.assistant.public</string>
+		<string>com.apple.assistant.support</string>
 		<string>com.apple.modelcatalog.ajax</string>
 		<string>com.apple.UnifiedAssetFramework</string>
-		<string>com.apple.assistant</string>
 	</array>
 	<key>com.apple.security.ts.tmpdir</key>
 	<array>

```

### 🆕 speechmodeltrainingd

> `/System/Library/PrivateFrameworks/CoreEmbeddedSpeechRecognition.framework/speechmodeltrainingd`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.siri.speech-model-training</string>
	<key>com.apple.accounts.appleaccount.fullaccess</key>
	<true/>
	<key>com.apple.coreduetd.allow</key>
	<true/>
	<key>com.apple.itunesstored.private</key>
	<true/>
	<key>com.apple.private.assets.accessible-asset-types</key>
	<array>
		<string>com.apple.MobileAsset.Trial.Siri.SiriUnderstandingAsrAssistant</string>
		<string>com.apple.MobileAsset.Trial.Siri.SiriDictationAssets</string>
		<string>com.apple.MobileAsset.UAF.Siri.Understanding</string>
		<string>com.apple.MobileAsset.EmbeddedSpeech</string>
	</array>
	<key>com.apple.private.assets.bypass-asset-types-check</key>
	<true/>
	<key>com.apple.private.biome.read-only</key>
	<array>
		<string>SiriDictation</string>
	</array>
	<key>com.apple.private.dprivacyd.allow</key>
	<true/>
	<key>com.apple.private.dprivacyd.metadata.allow</key>
	<true/>
	<key>com.apple.private.imcore.spi.database-access</key>
	<true/>
	<key>com.apple.private.security.storage.SpeechPersonalizedLM</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceMediaLibrary</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/MobileAsset/</string>
		<string>/private/var/db/assetsubscriptiond/</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-write</key>
	<array>
		<string>/private/var/tmp/com.apple.siri-distributed-evaluation/</string>
		<string>/private/var/tmp/com.apple.speechmodeltrainingd/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/Assistant/</string>
		<string>/Library/DES/</string>
		<string>/Library/Caches/com.apple.siri.speech-model-training/</string>
		<string>/Library/HTTPStorages</string>
		<string>/Library/HTTPStorages/com.apple.siri.speech-model-training/</string>
		<string>/Library/Trial/</string>
		<string>/Library/UnifiedAssetFramework/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.dprivacyd</string>
		<string>com.apple.FileCoordination</string>
		<string>com.apple.mobileasset.autoasset</string>
		<string>com.apple.appleneuralengine</string>
		<string>com.apple.parsecd</string>
		<string>com.apple.medialibraryd.xpc</string>
		<string>com.apple.itunescloudd.xpc</string>
		<string>com.apple.voiceservices.tts</string>
		<string>com.apple.privacyaccountingd</string>
		<string>com.apple.sirittsd</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.DataDeliveryServices</string>
		<string>com.apple.parsecd</string>
		<string>com.apple.medialibrary</string>
		<string>com.apple.assistant</string>
		<string>com.apple.UnifiedAssetFramework</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.itunescloud</string>
	</array>
	<key>com.apple.security.network.client</key>
	<true/>
	<key>com.apple.siri.embeddedspeech</key>
	<true/>
	<key>com.apple.trial.client</key>
	<array>
		<string>372</string>
		<string>401</string>
	</array>
	<key>keychain-access-groups</key>
	<array>
		<string>com.apple.icl</string>
	</array>
	<key>platform-application</key>
	<true/>
	<key>seatbelt-profiles</key>
	<array>
		<string>temporary-sandbox</string>
	</array>
</dict>
</plist>

```
### parsecd

> `/System/Library/PrivateFrameworks/CoreParsec.framework/parsecd`

```diff

 	<true/>
 	<key>com.apple.managedconfiguration.profiled-access</key>
 	<true/>
+	<key>com.apple.nano.nanoregistry.generalaccess</key>
+	<true/>
 	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
 	<array>
 		<string>RegionCode</string>

 	</array>
 	<key>com.apple.symptom_diagnostics.report</key>
 	<true/>
+	<key>com.apple.trial.client</key>
+	<array>
+		<string>CORE_PARSEC_DEVICE_GENERIC</string>
+	</array>
 	<key>com.apple.trial.status.deployment-environment.allow</key>
 	<array>
 		<integer>0</integer>

```
### corespeechd

> `/System/Library/PrivateFrameworks/CoreSpeech.framework/corespeechd`

```diff

 	<true/>
 	<key>com.apple.assistant.analytics</key>
 	<true/>
+	<key>com.apple.assistant.audio-session-assertion</key>
+	<true/>
 	<key>com.apple.assistant.client</key>
 	<true/>
 	<key>com.apple.assistant.dictation</key>

 	<true/>
 	<key>com.apple.managedconfiguration.profiled.profile-list-read</key>
 	<true/>
+	<key>com.apple.mediaremote.virtual-voice-input</key>
+	<true/>
 	<key>com.apple.mkb.usersession.info</key>
 	<true/>
 	<key>com.apple.nano.nanoregistry.generalaccess</key>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>MediaLibrary.SharedPlaylist</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>Podcasts.Podcast</key>
 				<dict>
 					<key>mode</key>

 	<true/>
 	<key>com.apple.private.mediaexperience.microphoneattribution.allow</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.mediaexperience.preferredminimummicrophoneindicatorlightontime.allow</key>
 	<true/>
 	<key>com.apple.private.mediaexperience.useindependentinputaudioresourcesession</key>

 	<true/>
 	<key>com.apple.private.sleepd</key>
 	<true/>
+	<key>com.apple.private.speech-framework.server</key>
+	<true/>
 	<key>com.apple.private.speech-model-training</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

 		<string>com.apple.corespeech.mockremoteplugin.xpc</string>
 		<string>com.apple.systemstatus.activityattribution</string>
 		<string>com.apple.assistant.multiuser.service</string>
+		<string>com.apple.assistant.audio-session-assertion</string>
 		<string>com.apple.callkit.callcontrollerhost</string>
 		<string>com.apple.siri.morphunassetsupdaterd</string>
 		<string>com.apple.homehubd.manage</string>

 		<string>com.apple.corespeechdatacollection</string>
 		<string>com.apple.adaptiveSiriVolume</string>
 		<string>com.apple.siri.features.dormancy</string>
+		<string>com.apple.speech.GeoLM</string>
 	</array>
 	<key>com.apple.security.exception.sysctl.read-only</key>
 	<array>

```
### suggestd

> `/System/Library/PrivateFrameworks/CoreSuggestions.framework/suggestd`

```diff

 	<string>serverPreferred</string>
 	<key>com.apple.CoreRoutine.LocationOfInterest</key>
 	<true/>
+	<key>com.apple.Maps.MapsSync.access</key>
+	<true/>
 	<key>com.apple.Pasteboard.background-access</key>
 	<true/>
 	<key>com.apple.Pasteboard.originating-bundle-id-query</key>

 	<true/>
 	<key>com.apple.private.allow-explicit-graphics-priority</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.private.aps-connection-initiate</key>

 				<string>App.InFocus</string>
 			</array>
 		</dict>
+		<key>SGNotificationContextSignals</key>
+		<dict>
+			<key>Streams</key>
+			<array>
+				<string>Notification.Usage</string>
+			</array>
+		</dict>
 		<key>SmartRepliesFilter</key>
 		<dict>
 			<key>Streams</key>

 			</array>
 		</dict>
 	</dict>
+	<key>com.apple.private.intelligenceplatform.views.read-only</key>
+	<array>
+		<string>entityTagging</string>
+		<string>visualIdentifier</string>
+		<string>handleMap</string>
+		<string>hasAssociationSubgraph</string>
+	</array>
+	<key>com.apple.private.intents.delivery</key>
+	<true/>
 	<key>com.apple.private.network.socket-delegate</key>
 	<true/>
 	<key>com.apple.private.reversetemplated</key>

 	<array>
 		<string>kTCCServiceLiverpool</string>
 		<string>kTCCServiceUbiquity</string>
+		<string>kTCCServiceSiriAccess</string>
 	</array>
 	<key>com.apple.private.ubiquity-kvstore-access</key>
 	<array>

```

### 🆕 ThreadDiagnosticExtension

> `/System/Library/PrivateFrameworks/CoreThreadRadio.framework/PlugIns/ThreadDiagnosticExtension.appex/ThreadDiagnosticExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.DiagnosticExtensions.extension</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/mobile/Library/Logs/</string>
	</array>
</dict>
</plist>

```
### DTServiceHub

> `/System/Library/PrivateFrameworks/DVTInstrumentsFoundation.framework/DTServiceHub`

```diff

 	<key>com.apple.private.agx.performance-spi</key>
 	<true/>
 	<key>com.apple.private.amfi.version-restriction</key>
-	<integer>1</integer>
+	<integer>2</integer>
 	<key>com.apple.private.cpu-counters.system-control</key>
 	<true/>
 	<key>com.apple.private.cs.debugger.safe</key>

 	<true/>
 	<key>com.apple.private.memorystatus</key>
 	<true/>
+	<key>com.apple.private.network.statistics</key>
+	<true/>
 	<key>com.apple.private.perfpowerservices.metricmonitor</key>
 	<true/>
 	<key>com.apple.private.pluginkit.manager</key>

```
### LeakAgent

> `/System/Library/PrivateFrameworks/DVTInstrumentsFoundation.framework/LeakAgent`

```diff

 	<true/>
 	<key>com.apple.private.iosurfaceinfo</key>
 	<true/>
+	<key>com.apple.private.runtime-analysis-helper</key>
+	<true/>
 	<key>com.apple.private.security.storage.AppDataContainers</key>
 	<true/>
 	<key>com.apple.security.iokit-user-client-class</key>

```
### RemoteInjectionAgent

> `/System/Library/PrivateFrameworks/DVTInstrumentsFoundation.framework/RemoteInjectionAgent`

```diff

+<?xml version="1.0" encoding="UTF-8"?>
+<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
+<plist version="1.0">
+<dict>
+	<key>com.apple.private.runtime-analysis-helper</key>
+	<true/>
+</dict>
+</plist>
 

```
### com.apple.dt.instruments.dtsecurity

> `/System/Library/PrivateFrameworks/DVTInstrumentsFoundation.framework/XPCServices/com.apple.dt.instruments.dtsecurity.xpc/com.apple.dt.instruments.dtsecurity`

```diff

 	<key>com.apple.private.AppleProcessorTrace.Trace</key>
 	<true/>
 	<key>com.apple.private.amfi.version-restriction</key>
-	<integer>1</integer>
+	<integer>2</integer>
 	<key>com.apple.private.host-exception-port-override</key>
 	<true/>
 	<key>com.apple.private.kernel.get-kext-info</key>

```
### dataaccessd

> `/System/Library/PrivateFrameworks/DataAccess.framework/Support/dataaccessd`

```diff

 	</array>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.appintents.allowed-bundle-identifiers</key>
+	<array>
+		<string>com.apple.mobilecal</string>
+	</array>
 	<key>com.apple.private.calendar.changeIdTrackingOverride</key>
 	<true/>
 	<key>com.apple.private.calendar.dataaccessd</key>

 	<array>
 		<string>com.apple.mobilecal</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.containment.ipc</key>
+	<true/>
+	<key>com.apple.security.hardened-process.dyld-ro</key>
+	<true/>
+	<key>com.apple.security.hardened-process.hardened-heap</key>
+	<true/>
 	<key>com.apple.security.network.client</key>
 	<true/>
 	<key>com.apple.security.system-groups</key>

```
### com.apple.migrationpluginwrapper

> `/System/Library/PrivateFrameworks/DataMigration.framework/XPCServices/com.apple.migrationpluginwrapper.xpc/com.apple.migrationpluginwrapper`

```diff

 	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
+	<key>com.apple.private.appmanagedfeatures.configuration</key>
+	<true/>
 	<key>com.apple.private.appstored</key>
 	<array>
 		<string>Install</string>

 		<string>kTCCServiceMediaLibrary</string>
 		<string>kTCCServiceWillow</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.delete</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.tcc.manager.access.modify</key>
 	<array>
 		<string>kTCCServiceLiverpool</string>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.appmanagedfeatures.configuration</string>
 		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 		<string>com.apple.siri.VoiceShortcuts.xpc</string>
 		<string>com.apple.mobile.keybagd.UserManager.xpc</string>

```
### ArchiveService

> `/System/Library/PrivateFrameworks/DesktopServicesPriv.framework/XPCServices/ArchiveService.xpc/ArchiveService`

```diff

 	<string>com.apple.desktopservices.ArchiveService</string>
 	<key>com.apple.fileprovider.fetch-url</key>
 	<true/>
+	<key>com.apple.private.CacheDelete</key>
+	<array>
+		<string>CLIENT_ENTITLEMENT</string>
+		<string>PURGEABLE_ENTITLEMENT</string>
+		<string>PURGE_ENTITLEMENT</string>
+	</array>
 	<key>com.apple.private.QuarantineService.XPC</key>
 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.cache_delete</string>
 		<string>com.apple.CoreServices.coreservicesd</string>
 	</array>
 	<key>keychain-access-groups</key>

```

### 🆕 ImageConversionService

> `/System/Library/PrivateFrameworks/DesktopServicesPriv.framework/XPCServices/ImageConversionService.xpc/ImageConversionService`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.desktopservices.ImageConversionService</string>
	<key>com.apple.application-identifier</key>
	<string>com.apple.desktopservices.ImageConversionService</string>
	<key>com.apple.private.sandbox.profile:embedded</key>
	<string>temporary-sandbox</string>
	<key>com.apple.security.exception.iokit-user-client-class</key>
	<array>
		<string>IOSurfaceRootUserClient</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.CoreServices.coreservicesd</string>
		<string>com.apple.lsd.mapdb</string>
		<string>com.apple.coremedia.videocodecd.compressionsession</string>
		<string>com.apple.coremedia.videocodecd.decompressionsession</string>
		<string>com.apple.coremedia.videocodecd.decompressionsession.xpc</string>
	</array>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```
### DeviceConfigurationAgent

> `/System/Library/PrivateFrameworks/DeviceConfiguration.framework/DeviceConfigurationAgent`

```diff

 	<true/>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
-		<string>com.apple.deviceconfigurationd.consumer.private.async</string>
+		<string>com.apple.deviceconfigurationd.consumer.private</string>
 		<string>com.apple.deviceconfigurationd.publisher</string>
 		<string>com.apple.deviceconfigurationd.user.private.async</string>
 		<string>com.apple.duetactivityscheduler</string>
 	</array>
+	<key>com.apple.security.ts.tmpdir</key>
+	<array>
+		<string>com.apple.DeviceConfigurationAgent</string>
+	</array>
 </dict>
 </plist>
 

```
### deviceconfigurationd

> `/System/Library/PrivateFrameworks/DeviceConfiguration.framework/deviceconfigurationd`

```diff

 	<array>
 		<string>com.apple.mobile.keybagd.xpc</string>
 	</array>
+	<key>com.apple.security.ts.tmpdir</key>
+	<array>
+		<string>com.apple.deviceconfigurationd</string>
+	</array>
 </dict>
 </plist>
 

```
### devicerecoveryd

> `/System/Library/PrivateFrameworks/DeviceRecovery.framework/Support/devicerecoveryd`

```diff

 	<true/>
 	<key>com.apple.keystore.device.verify</key>
 	<true/>
+	<key>com.apple.mobileactivationd.recovery-activation-record</key>
+	<true/>
 	<key>com.apple.private.CoreAnalytics.ManagementCommands.allow</key>
 	<true/>
 	<key>com.apple.private.CoreAnalytics.RolloverEvents.allow</key>

```

### 🆕 AirPlayDiagnosticExtension

> `/System/Library/PrivateFrameworks/DiagnosticExtensions.framework/PlugIns/AirPlayDiagnosticExtension.appex/AirPlayDiagnosticExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.DiagnosticExtensions.extension</key>
	<true/>
	<key>com.apple.avfoundation.allow-system-wide-context</key>
	<true/>
	<key>com.apple.avfoundation.allows-set-output-device</key>
	<true/>
	<key>com.apple.developer.homekit</key>
	<true/>
	<key>com.apple.homekit.private-spi-access</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceWillow</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.coremedia.endpoint.xpc</string>
		<string>com.apple.coremedia.routediscoverer.xpc</string>
		<string>com.apple.coremedia.routingcontext.xpc</string>
		<string>com.apple.airplay.endpoint.xpc</string>
		<string>com.apple.mediaexperience.endpoint.xpc</string>
		<string>com.apple.symptom_analytics</string>
	</array>
	<key>com.apple.symptoms.NetworkDiagnostics</key>
	<true/>
	<key>com.apple.symptoms.NetworkDiagnostics.query</key>
	<true/>
</dict>
</plist>

```
### BluetoothHeadset

> `/System/Library/PrivateFrameworks/DiagnosticExtensions.framework/PlugIns/BluetoothHeadset.appex/BluetoothHeadset`

```diff

 	<array>
 		<string>com.apple.BTLELoggingManager.xpc</string>
 		<string>com.apple.bluetooth.xpc</string>
+		<string>com.apple.bluetoothuser.xpc</string>
 	</array>
 	<key>com.apple.security.temporary-exception.files.absolute-path.read-only</key>
 	<array>

```
### ContinuousRecordingsDiagnosticExtension

> `/System/Library/PrivateFrameworks/DiagnosticExtensions.framework/PlugIns/ContinuousRecordingsDiagnosticExtension.appex/ContinuousRecordingsDiagnosticExtension`

```diff

 	<array>
 		<string>/Library/Logs/ContinuousRecordings/</string>
 	</array>
+	<key>com.apple.system.diagnostics.iokit-properties</key>
+	<true/>
 </dict>
 </plist>
 

```
### HomeEnergyDiagnosticExtension

> `/System/Library/PrivateFrameworks/DiagnosticExtensions.framework/PlugIns/HomeEnergyDiagnosticExtension.appex/HomeEnergyDiagnosticExtension`

```diff

 		<string>/Library/homeenergyd/</string>
 		<string>/Library/homeenergyd/com.apple.homeenergyd/</string>
 	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.EnergyKit</string>
+	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>
 	<key>com.apple.security.temporary-exception.files.absolute-path.read-only</key>

 		<string>/Library/homeenergyd/</string>
 		<string>/Library/homeenergyd/com.apple.homeenergyd/</string>
 	</array>
+	<key>com.apple.security.temporary-exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.EnergyKit</string>
+	</array>
 </dict>
 </plist>
 

```

### 🆕 IDSDiagnosticExtension

> `/System/Library/PrivateFrameworks/DiagnosticExtensions.framework/PlugIns/IDSDiagnosticExtension.appex/IDSDiagnosticExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.DiagnosticExtensions.IDSDiagnosticExtension</string>
	<key>com.apple.DiagnosticExtensions.extension</key>
	<true/>
	<key>com.apple.application-identifier</key>
	<string>com.apple.DiagnosticExtensions.IDSDiagnosticExtension</string>
	<key>com.apple.private.ids.diagnosticextension</key>
	<true/>
	<key>com.apple.private.logging.diagnostic</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.identityservicesd.nsxpc</string>
	</array>
</dict>
</plist>

```
### IMDiagnosticExtension

> `/System/Library/PrivateFrameworks/DiagnosticExtensions.framework/PlugIns/IMDiagnosticExtension.appex/IMDiagnosticExtension`

```diff

 	<array>
 		<string>/Library/SMS/com.apple.imdpersistence.IMDIndexingThrottleHistory.plist</string>
 	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.MobileSMS.CKDNDList</string>
+	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
 		<string>com.apple.IMCoreSpotlight</string>

```
### ScreenTimeDiagnosticExtension

> `/System/Library/PrivateFrameworks/DiagnosticExtensions.framework/PlugIns/ScreenTimeDiagnosticExtension.appex/ScreenTimeDiagnosticExtension`

```diff

 	<array>
 		<string>App.MediaUsage</string>
 		<string>App.WebUsage</string>
+		<string>Demo.ScreenTime.AppUsage</string>
+		<string>Demo.ScreenTime.DisplayBacklight</string>
+		<string>Demo.ScreenTime.MediaUsage</string>
+		<string>Demo.ScreenTime.Notifications</string>
+		<string>Demo.ScreenTime.NowPlaying</string>
+		<string>Demo.ScreenTime.WebUsage</string>
 		<string>Device.Display.Backlight</string>
 		<string>Intelligence.Usage</string>
 		<string>Media.NowPlaying</string>

```

### 🆕 WirelessPerceptionDiagnosticExtension

> `/System/Library/PrivateFrameworks/DiagnosticExtensions.framework/PlugIns/WirelessPerceptionDiagnosticExtension.appex/WirelessPerceptionDiagnosticExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.DiagnosticExtensions.extension</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-write</key>
	<array>
		<string>/private/var/mobile/tmp/com.apple.wirelessperceptiond/</string>
		<string>/private/var/tmp/com.apple.wirelessperceptiond/</string>
	</array>
	<key>com.apple.security.ts.tmpdir</key>
	<string>com.apple.wirelessperceptiond</string>
</dict>
</plist>

```
### donotdisturbd

> `/System/Library/PrivateFrameworks/DoNotDisturbServer.framework/Support/donotdisturbd`

```diff

 	<true/>
 	<key>com.apple.application-identifier</key>
 	<string>com.apple.donotdisturbd</string>
+	<key>com.apple.appprotectiond.guard.access</key>
+	<true/>
+	<key>com.apple.appprotectiond.read.access</key>
+	<true/>
 	<key>com.apple.developer.icloud-container-environment</key>
 	<string>Production</string>
 	<key>com.apple.developer.icloud-services</key>

 	<true/>
 	<key>com.apple.personalization.notificationCategorization</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.aps-connection-initiate</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.appprotectiond.read</string>
+		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.personalization.notificationCategorization</string>
 		<string>com.apple.locationd.synchronous</string>
 		<string>com.apple.calaccessd</string>

 		<string>com.apple.linkd.mediator</string>
 		<string>com.apple.siri.VoiceShortcuts.xpc</string>
 		<string>com.apple.linkd.extension</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.spotlight.IndexAgent</string>
 		<string>com.apple.spotlight.SearchAgent</string>
 	</array>

```
### com.apple.DocumentManagerCore.Downloads

> `/System/Library/PrivateFrameworks/DocumentManagerCore.framework/XPCServices/com.apple.DocumentManagerCore.Downloads.xpc/com.apple.DocumentManagerCore.Downloads`

```diff

 		<string>com.apple.FileProvider</string>
 		<string>com.apple.ind.xpc</string>
 		<string>com.apple.CoreServices.coreservicesd</string>
+		<string>com.apple.FSEvents</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### com.apple.DocumentManagerCore.Rename

> `/System/Library/PrivateFrameworks/DocumentManagerCore.framework/XPCServices/com.apple.DocumentManagerCore.Rename.xpc/com.apple.DocumentManagerCore.Rename`

```diff

 		<string>com.apple.CoreServices.coreservicesd</string>
 		<string>com.apple.DesktopServicesHelper</string>
 		<string>com.apple.DesktopServicesHelper.FileService</string>
+		<string>com.apple.FSEvents</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

```
### AddTagsActionExtension

> `/System/Library/PrivateFrameworks/DocumentManagerUICore.framework/PlugIns/AddTagsActionExtension.appex/AddTagsActionExtension`

```diff

 		<string>com.apple.FileProvider</string>
 		<string>com.apple.ind.xpc</string>
 		<string>com.apple.CoreServices.coreservicesd</string>
+		<string>com.apple.FSEvents</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### RecentsAvocado

> `/System/Library/PrivateFrameworks/DocumentManagerUICore.framework/PlugIns/RecentsAvocado.appex/RecentsAvocado`

```diff

 	<string>com.apple.DocumentManagerUICore.RecentsAvocado</string>
 	<key>com.apple.private.corespotlight.search.internal</key>
 	<true/>
+	<key>com.apple.private.diskarbitrationd.access</key>
+	<true/>
 	<key>com.apple.private.librarian.unrestricted-container-access</key>
 	<true/>
 	<key>com.apple.private.pluginkit.persona</key>

 		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.CoreServices.coreservicesd</string>
+		<string>com.apple.FSEvents</string>
+		<string>com.apple.DiskArbitration.diskarbitrationd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### RecentsAvocadoIntentHandler

> `/System/Library/PrivateFrameworks/DocumentManagerUICore.framework/PlugIns/RecentsAvocadoIntentHandler.appex/RecentsAvocadoIntentHandler`

```diff

 		<string>com.apple.spotlight.userfs</string>
 		<string>com.apple.FileProvider</string>
 		<string>com.apple.CoreServices.coreservicesd</string>
+		<string>com.apple.FSEvents</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### SaveToFiles

> `/System/Library/PrivateFrameworks/DocumentManagerUICore.framework/PlugIns/SaveToFiles.appex/SaveToFiles`

```diff

 	<string>com.apple.DocumentManagerUICore.SaveToFiles</string>
 	<key>com.apple.private.corespotlight.search.internal</key>
 	<true/>
+	<key>com.apple.private.diskarbitrationd.access</key>
+	<true/>
 	<key>com.apple.private.feedback.drafting</key>
 	<true/>
 	<key>com.apple.private.librarian.unrestricted-container-access</key>

 		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.CoreServices.coreservicesd</string>
 		<string>com.apple.feedbackd.centralized-feedback</string>
+		<string>com.apple.FSEvents</string>
+		<string>com.apple.DiskArbitration.diskarbitrationd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### com.apple.DocumentManager.Service

> `/System/Library/PrivateFrameworks/DocumentManagerUICore.framework/PlugIns/com.apple.DocumentManager.Service.appex/com.apple.DocumentManager.Service`

```diff

 		<string>com.apple.CoreServices.coreservicesd</string>
 		<string>com.apple.SmartNameSuggestionsService</string>
 		<string>com.apple.feedbackd.centralized-feedback</string>
+		<string>com.apple.FSEvents</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### facetimemessagestored

> `/System/Library/PrivateFrameworks/FaceTimeMessageStore.framework/facetimemessagestored`

```diff

 		<string>com.apple.suggestd.contacts</string>
 		<string>com.apple.corerecents.recentsd</string>
 		<string>com.apple.linkd.application-service</string>
+		<string>com.apple.frauddefensed</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 	<string>com.apple.facetimemessagestored</string>
 	<key>com.apple.sensitivecontentanalysis.service</key>
 	<string>videoVoiceMail</string>
+	<key>com.apple.trustkit.frauddefensed</key>
+	<true/>
 	<key>com.apple.usersafety.service</key>
 	<string>videoVoiceMail</string>
 	<key>com.apple.visualvoicemail.client</key>

```
### familycircled

> `/System/Library/PrivateFrameworks/FamilyCircle.framework/familycircled`

```diff

 	<true/>
 	<key>com.apple.private.screen-time</key>
 	<true/>
+	<key>com.apple.private.screen-time-settings</key>
+	<true/>
 	<key>com.apple.private.screentime-setup</key>
 	<true/>
 	<key>com.apple.private.security.daemon-container</key>

 		<string>com.apple.coreduetd.knowledge</string>
 		<string>com.apple.ScreenTimeAgent.setup</string>
 		<string>com.apple.ScreenTimeAgent.private</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 		<string>com.apple.corefollowup.agent</string>
 		<string>com.apple.identityservicesd.pds</string>
 		<string>com.apple.cloudd</string>

```
### DraftingExtension-iOS

> `/System/Library/PrivateFrameworks/Feedback.framework/PlugIns/DraftingExtension-iOS.appex/DraftingExtension-iOS`

```diff

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/db/com.apple.countryd/</string>
+		<string>/AppleInternal/Library/Application Support/com.apple.feedback/</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
 	<array>

```

### 🆕 FindMyLocationQualityService

> `/System/Library/PrivateFrameworks/FindMyLocationQuality.framework/XPCServices/FindMyLocationQualityService.xpc/FindMyLocationQualityService`

- No entitlements *(yet)*
### UserFontManager

> `/System/Library/PrivateFrameworks/FontServices.framework/XPCServices/UserFontManager.xpc/UserFontManager`

```diff

 <dict>
 	<key>com.apple.fontservices.allow-install-fonts</key>
 	<true/>
+	<key>com.apple.fontservices.allow-migrate-fonts</key>
+	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>

```
### GameCenterChallengeIssueExtension

> `/System/Library/PrivateFrameworks/GameCenterUI.framework/PlugIns/GameCenterChallengeIssueExtension.appex/GameCenterChallengeIssueExtension`

```diff

 	<array>
 		<string>com.apple.gamecenter.GameCenterUIService.GameCenterMessageExtension</string>
 	</array>
+	<key>com.apple.private.screen-time-settings</key>
+	<true/>
 	<key>com.apple.private.security.container-required</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

 		<string>com.apple.cdp.daemon</string>
 		<string>com.apple.mobile.keybagd.xpc</string>
 		<string>com.apple.appstorecomponentsd.xpc</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### GameCenterMatchmakerExtension

> `/System/Library/PrivateFrameworks/GameCenterUI.framework/PlugIns/GameCenterMatchmakerExtension.appex/GameCenterMatchmakerExtension`

```diff

 	<array>
 		<string>com.apple.gamecenter.GameCenterUIService.GameCenterMessageExtension</string>
 	</array>
+	<key>com.apple.private.screen-time-settings</key>
+	<true/>
 	<key>com.apple.private.security.container-required</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

 		<string>com.apple.telephonyutilities.callservicesdaemon.callstatecontroller</string>
 		<string>com.apple.group-activities.conversationmanagerhost</string>
 		<string>com.apple.telephonyutilities.callservicesdaemon.neighborhood-activities</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### generativeexperiencesd

> `/System/Library/PrivateFrameworks/GenerativeExperiencesRuntime.framework/generativeexperiencesd`

```diff

 	<true/>
 	<key>com.apple.generativeexperiences.generativeexperiencessession</key>
 	<true/>
+	<key>com.apple.generativeexperiencesd.externalProviders</key>
+	<true/>
 	<key>com.apple.intelligenceflow.context</key>
 	<true/>
 	<key>com.apple.intelligenceplatform.EntityResolution</key>

 	<true/>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
+		<key>RegionalSafetyAnalysisMetrics</key>
+		<dict>
+			<key>Streams</key>
+			<dict>
+				<key>RegionalSafetyAnalysis.Disablement</key>
+				<dict>
+					<key>mode</key>
+					<string>read-write</string>
+				</dict>
+				<key>RegionalSafetyAnalysis.Eligibility</key>
+				<dict>
+					<key>mode</key>
+					<string>read-write</string>
+				</dict>
+			</dict>
+		</dict>
 		<key>com.apple.AppleIntelligence.Reporting.AssetDeliveryLog</key>
 		<dict>
 			<key>Streams</key>

 	<true/>
 	<key>com.apple.private.photos.service.librarymanagement</key>
 	<true/>
+	<key>com.apple.private.replicator.dataProvider</key>
+	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
+	<key>com.apple.private.security.restricted-application-groups</key>
+	<array>
+		<string>group.com.apple.aiml.RapidResourceDelivery</string>
+	</array>
 	<key>com.apple.private.security.storage.AppleIntelligencePlatform</key>
 	<true/>
 	<key>com.apple.private.security.storage.MobileAssetGenerativeModels</key>

 	<true/>
 	<key>com.apple.rootless.storage.triald</key>
 	<true/>
+	<key>com.apple.security.application-groups</key>
+	<array>
+		<string>group.com.apple.aiml.RapidResourceDelivery</string>
+	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/mobile/Library/UnifiedAssetFramework/</string>
+		<string>/private/var/mobile/Library/UserConfigurationProfiles/EffectiveUserSettings.plist</string>
 		<string>/private/var/run/MobileAssetStartupActivation.doneThisBoot</string>
 		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_CN_Guardrail/</string>

 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
 		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
 		<string>/private/var/db/com.apple.countryd/</string>
-		<string>/private/var/db/assetsubscriptiond/UAFAssetSubscriptions.db</string>
+		<string>/private/var/db/assetsubscriptiond/</string>
 		<string>/private/var/db/os_eligibility/eligibility.plist</string>
 		<string>/private/var/installd/Library/MobileInstallation/</string>
+		<string>/private/var/containers/Bundle/Application/</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>

 		<string>com.apple.nsurlsessiond</string>
 		<string>com.apple.siri.analytics.assistant</string>
 		<string>com.apple.siri.uaf.subscription.service</string>
+		<string>com.apple.siriactionsd.xpc</string>
 		<string>com.apple.photos.service</string>
 		<string>com.apple.ind.cloudfeatures</string>
 		<string>com.apple.ind.xpc</string>

 		<string>com.apple.spotlightknowledged</string>
 		<string>com.apple.mobile.installd</string>
 		<string>com.apple.mobile.usermanagerd.xpc</string>
+		<string>com.apple.replicatorservices</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
 		<string>com.apple.assistant.backedup</string>
+		<string>com.apple.assistant.public</string>
 		<string>com.apple.assistant.support</string>
 		<string>com.apple.SummarizationKit</string>
 		<string>com.apple.EmojiPreferences</string>

 		<string>com.apple.sage</string>
 		<string>com.apple.GenerativeFunctions.GenerativeFunctionsInstrumentation</string>
 		<string>com.apple.gms.availability</string>
+		<string>com.apple.gms.availability.reasons</string>
 		<string>com.apple.generativeexperiences.corefollowup</string>
 		<string>com.apple.generativepartnerservicesettings</string>
+		<string>group.com.apple.aiml.RapidResourceDelivery</string>
 		<string>com.apple.siri.generativeassistantsettings</string>
 		<string>com.apple.appleintelligencereporting</string>
 		<string>kCFPreferencesAnyApplication</string>
 	</array>
+	<key>com.apple.security.network.client</key>
+	<true/>
 	<key>com.apple.security.ts.asset-access</key>
 	<true/>
 	<key>com.apple.security.ts.tmpdir</key>

 	<true/>
 	<key>com.apple.timed</key>
 	<true/>
+	<key>com.apple.toolkit.request-immediate-indexing.allow</key>
+	<true/>
 	<key>com.apple.trial.client</key>
 	<array>
 		<string>150</string>

 	</array>
 	<key>com.apple.triald.client</key>
 	<true/>
+	<key>fairplay-client</key>
+	<string>511712240</string>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>com.apple.openai</string>
-		<string>com.apple.openai.xcode</string>
+		<string>com.apple.snowflake</string>
 		<string>apple</string>
 	</array>
 </dict>

```
### HangLogsDiagnosticExtension

> `/System/Library/PrivateFrameworks/HangTracer.framework/PlugIns/HangLogsDiagnosticExtension.appex/HangLogsDiagnosticExtension`

```diff

 	<array>
 		<string>/private/var/tmp/com.apple.HangTracer.HangLogsDiagnosticExtension/</string>
 	</array>
+	<key>com.apple.security.exception.shared-preference.read-write</key>
+	<array>
+		<string>com.apple.da</string>
+	</array>
 </dict>
 </plist>
 

```

### 🆕 HealthAgentsDiagnosticExtension

> `/System/Library/PrivateFrameworks/HealthAgents.framework/PlugIns/HealthAgentsDiagnosticExtension.appex/HealthAgentsDiagnosticExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.DiagnosticExtensions.extension</key>
	<true/>
	<key>com.apple.security.application-groups</key>
	<array>
		<string>group.com.apple.healthagents.diagnostics</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/Caches/com.apple.healthappd/HealthAgents/DiagnosticLogs/</string>
		<string>/Library/Caches/com.apple.HealthAgents.HealthAgentsTester/HealthAgents/DiagnosticLogs/</string>
		<string>/Library/Caches/com.apple.healthappd/HealthAgents/RegenCheckHistory/</string>
		<string>/Library/Caches/com.apple.HealthAgents.HealthAgentsTester/HealthAgents/RegenCheckHistory/</string>
	</array>
</dict>
</plist>

```

### 🆕 HealthAgentsRawDataDiagnosticExtension

> `/System/Library/PrivateFrameworks/HealthAgents.framework/PlugIns/HealthAgentsRawDataDiagnosticExtension.appex/HealthAgentsRawDataDiagnosticExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.DiagnosticExtensions.extension</key>
	<true/>
	<key>com.apple.security.application-groups</key>
	<array>
		<string>group.com.apple.healthagents.diagnostics</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/Caches/com.apple.healthappd/HealthAgents/DiagnosticLogs/</string>
		<string>/Library/Caches/com.apple.HealthAgents.HealthAgentsTester/HealthAgents/DiagnosticLogs/</string>
	</array>
</dict>
</plist>

```

### 🆕 MedicalIDFollowUpExtension

> `/System/Library/PrivateFrameworks/HealthAppSupport.framework/PlugIns/MedicalIDFollowUpExtension.appex/MedicalIDFollowUpExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.developer.healthkit</key>
	<true/>
	<key>com.apple.private.attribution.implicitly-assumed-identity</key>
	<dict>
		<key>type</key>
		<string>bundleID</string>
		<key>value</key>
		<string>com.apple.Health</string>
	</dict>
	<key>com.apple.private.followup</key>
	<true/>
	<key>com.apple.private.healthkit</key>
	<true/>
	<key>com.apple.private.healthkit.medicaliddata</key>
	<true/>
	<key>com.apple.private.tcc.allow-or-regional-prompt.overridable</key>
	<array>
		<string>kTCCServiceAddressBook</string>
	</array>
	<key>com.apple.private.tcc.allow.overridable</key>
	<array>
		<string>kTCCServiceCamera</string>
	</array>
	<key>com.apple.private.usernotifications.bundle-identifiers</key>
	<array>
		<string>com.apple.Bridge</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.corefollowup.agent</string>
		<string>com.apple.healthappd</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.private.healthkit.medicaliddata</string>
		<string>com.apple.private.healthkit</string>
	</array>
	<key>com.apple.springboard.opensensitiveurl</key>
	<true/>
</dict>
</plist>

```
### HealthBalanceDiagnosticExtension

> `/System/Library/PrivateFrameworks/HealthBalance.framework/PlugIns/HealthBalanceDiagnosticExtension.appex/HealthBalanceDiagnosticExtension`

```diff

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/containers/Shared/SystemGroup/systemgroup.com.apple.configurationprofiles/Library/ConfigurationProfiles/UserSettings.plist</string>
+		<string>/private/var/db/com.apple.countryd/</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
 	<array>

```

### 🆕 healthcontentd

> `/System/Library/PrivateFrameworks/HealthContent.framework/healthcontentd`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.healthcontentd</string>
	<key>com.apple.developer.applesignin</key>
	<array>
		<string></string>
	</array>
	<key>com.apple.developer.fairplay-streaming</key>
	<true/>
	<key>com.apple.duet.activityscheduler.allow</key>
	<true/>
	<key>com.apple.itunesstored.lookup</key>
	<true/>
	<key>com.apple.itunesstored.private</key>
	<true/>
	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
	<array>
		<string>SerialNumber</string>
		<string>UniqueDeviceID</string>
	</array>
	<key>com.apple.private.applemediaservices</key>
	<true/>
	<key>com.apple.private.fairplay.FPDI</key>
	<dict>
		<key>capabilities</key>
		<array>
			<integer>4014732562</integer>
		</array>
		<key>client-identifier</key>
		<string>com.apple.healthcontentd</string>
	</dict>
	<key>com.apple.private.network.socket-delegate</key>
	<true/>
	<key>com.apple.private.sandbox.profile:embedded</key>
	<string>temporary-sandbox</string>
	<key>com.apple.private.security.daemon-container</key>
	<true/>
	<key>com.apple.private.security.storage.Health</key>
	<true/>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/Health/</string>
		<string>/Library/Caches/com.apple.healthcontentd/</string>
		<string>/Library/HTTPStorages/com.apple.healthcontentd/</string>
		<string>/tmp/</string>
		<string>/Library/Caches/com.apple.AppleMediaServices/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.fairplaydeviceidentityd</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.healthcontentd</string>
	</array>
	<key>com.apple.security.network.client</key>
	<true/>
	<key>com.apple.security.ts.daemon-container</key>
	<true/>
	<key>com.apple.security.ts.tmpdir</key>
	<string>com.apple.healthcontentd</string>
	<key>fairplay-client</key>
	<string>511712240</string>
	<key>keychain-access-groups</key>
	<array>
		<string>com.apple.healthcontentd</string>
		<string>com.apple.Health</string>
		<string>apple</string>
	</array>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```

### 🆕 HealthPlansDiagnosticExtension

> `/System/Library/PrivateFrameworks/HealthPlans.framework/PlugIns/HealthPlansDiagnosticExtension.appex/HealthPlansDiagnosticExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.DiagnosticExtensions.extension</key>
	<true/>
	<key>com.apple.private.health.control</key>
	<array>
		<string>arbiter</string>
	</array>
	<key>com.apple.private.healthkit</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.healthappd.control</string>
	</array>
</dict>
</plist>

```
### healthappd

> `/System/Library/PrivateFrameworks/HealthPluginHost.framework/healthappd`

```diff

 	<array>
 		<string>spi</string>
 	</array>
+	<key>com.apple.agentmanagerd.learningGeneration</key>
+	<true/>
 	<key>com.apple.bluetooth.system</key>
 	<true/>
 	<key>com.apple.cards.all-access</key>

 	<true/>
 	<key>com.apple.duet.activityscheduler.allow</key>
 	<true/>
+	<key>com.apple.foundationmodels.web-search-entries</key>
+	<true/>
 	<key>com.apple.generativelearningd.learningGeneration</key>
 	<true/>
 	<key>com.apple.intelligenceflow.contextTool</key>

 	<true/>
 	<key>com.apple.itunesstored.private</key>
 	<true/>
+	<key>com.apple.keystore.allow.background-processing-assertions</key>
+	<true/>
 	<key>com.apple.managedconfiguration.profiled-access</key>
 	<true/>
 	<key>com.apple.modelmanager.inference</key>

 	</array>
 	<key>com.apple.private.contacts</key>
 	<true/>
+	<key>com.apple.private.corepersonalization.client.insights</key>
+	<true/>
+	<key>com.apple.private.corepersonalization.client.memory</key>
+	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
 	<key>com.apple.private.corespotlight.internal</key>

 				</dict>
 			</dict>
 		</dict>
+		<key>health-agents.user-state</key>
+		<dict>
+			<key>Search</key>
+			<array>
+				<string>Global</string>
+				<string>HealthCharacteristics</string>
+				<string>MotivatorInsight</string>
+				<string>BarrierInsight</string>
+				<string>ResourceInsight</string>
+				<string>HealthSummaryInsight</string>
+				<string>RoutineHabitInsight</string>
+				<string>UserActivityInsight</string>
+				<string>SocialActivityInsight</string>
+				<string>FrequentLocation</string>
+				<string>WorkoutPlaceInsight</string>
+				<string>PersonInsight</string>
+				<string>VehicleInsight</string>
+				<string>EmploymentInsight</string>
+				<string>OrganizationInsight</string>
+			</array>
+			<key>Sets</key>
+			<dict>
+				<key>Health.Measurement</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+				<key>SensedUserContext.Event</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+				<key>SensedUserContext.Pattern</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+				<key>SensedUserContext.Place</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+			</dict>
+		</dict>
 	</dict>
 	<key>com.apple.private.security.storage.Health</key>
 	<true/>
+	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
+	<true/>
 	<key>com.apple.private.sleepd</key>
 	<true/>
 	<key>com.apple.private.tcc.allow.overridable</key>

 	<array>
 		<string>/private/var/db/com.apple.countryd/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_VideoIntelligence/</string>
+		<string>/private/var/db/os_eligibility/eligibility.plist</string>
+		<string>/private/var/mobile/Library/UserConfigurationProfiles/EffectiveUserSettings.plist</string>
+		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/</string>
+		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_Overrides/purpose_auto/</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>

 	<array>
 		<string>com.apple.healthcontentd</string>
 		<string>com.apple.aa.daemon.xpc</string>
+		<string>com.apple.agentmanager</string>
 		<string>com.apple.appconduitd.device-connection</string>
 		<string>com.apple.backboard.hid.services</string>
 		<string>com.apple.bluetooth.xpc</string>

 		<string>com.apple.coremedia.mediaplaybackd.videoqueue</string>
 		<string>com.apple.coremedia.videocodecd.compressionsession</string>
 		<string>com.apple.coremedia.videocodecd.compressionsession.xpc</string>
+		<string>com.apple.corepersonalization.server.insights</string>
+		<string>com.apple.corepersonalization.server.memory</string>
 		<string>com.apple.corefollowup.agent</string>
 		<string>com.apple.donotdisturb.service</string>
 		<string>com.apple.donotdisturb.service.non-launching</string>

 		<string>com.apple.coremedia</string>
 		<string>com.apple.HealthKit.SensitiveLogsTemporaryEnablement</string>
 		<string>com.apple.demo-settings</string>
+		<string>com.apple.healthcontentd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

 		<string>com.apple.private.health.HearingTest</string>
 		<string>com.apple.private.health.mental-health</string>
 		<string>com.apple.private.health.health-actions</string>
+		<string>com.apple.private.health.HealthReport</string>
 		<string>com.apple.private.health.surveys</string>
 	</array>
 	<key>com.apple.security.network.client</key>

 	<array>
 		<string>access-call-providers</string>
 	</array>
+	<key>com.apple.trial.client</key>
+	<array>
+		<string>SSP_HEALTH_CONFIG</string>
+	</array>
 	<key>fairplay-client</key>
 	<string>1445028844</string>
 	<key>keychain-access-groups</key>

```

### 🆕 com.apple.health.records.assembler

> `/System/Library/PrivateFrameworks/HealthRecordServices.framework/XPCServices/com.apple.health.records.assembler.xpc/com.apple.health.records.assembler`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.health.records.assembler</string>
	<key>com.apple.private.healthkit</key>
	<true/>
	<key>com.apple.private.healthkit.authorization_bypass</key>
	<true/>
	<key>com.apple.private.healthrecordsd</key>
	<true/>
	<key>com.apple.private.sandbox.profile:embedded</key>
	<string>temporary-sandbox</string>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/Caches/com.apple.health.records/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.healthrecordsd</string>
		<string>com.apple.healthd.server</string>
	</array>
	<key>com.apple.security.exception.process-info</key>
	<true/>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```
### com.apple.health.records.legacy-ingestion

> `/System/Library/PrivateFrameworks/HealthRecordServices.framework/XPCServices/com.apple.health.records.legacy-ingestion.xpc/com.apple.health.records.legacy-ingestion`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>com.apple.private.healthrecordsd</key>
+	<true/>
 	<key>com.apple.private.network.socket-delegate</key>
 	<true/>
 </dict>

```

### 🆕 HealthAgeDiagnosticExtension

> `/System/Library/PrivateFrameworks/HealthReport.framework/PlugIns/HealthAgeDiagnosticExtension.appex/HealthAgeDiagnosticExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.DiagnosticExtensions.extension</key>
	<true/>
	<key>com.apple.nano.nanoregistry.generalaccess</key>
	<true/>
	<key>com.apple.private.healthkit</key>
	<true/>
	<key>com.apple.private.healthkit.authorization_bypass</key>
	<true/>
	<key>com.apple.private.healthkit.authorization_manager</key>
	<array>
		<string>read</string>
		<string>write</string>
		<string>reset</string>
	</array>
	<key>com.apple.private.healthkit.feature-availability.read-any</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/db/com.apple.countryd/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/DeviceRegistry.state/ActiveDeviceMiniStore.plist</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.health.shared</string>
		<string>com.apple.private.health.age-gating</string>
		<string>com.apple.private.health.feature-availability-requirement-overrides</string>
	</array>
</dict>
</plist>

```

### 🆕 HealthReportDiagnosticExtension

> `/System/Library/PrivateFrameworks/HealthReport.framework/PlugIns/HealthReportDiagnosticExtension.appex/HealthReportDiagnosticExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.DiagnosticExtensions.extension</key>
	<true/>
	<key>com.apple.nano.nanoregistry.generalaccess</key>
	<true/>
	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
	<array>
		<string>VasUgeSzVyHdB27g2XpN0g</string>
	</array>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.healthcontentd</key>
	<true/>
	<key>com.apple.private.healthkit</key>
	<true/>
	<key>com.apple.private.healthkit.authorization_bypass</key>
	<true/>
	<key>com.apple.private.healthkit.authorization_manager</key>
	<array>
		<string>read</string>
		<string>write</string>
		<string>reset</string>
	</array>
	<key>com.apple.private.healthkit.feature-availability.read-any</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/containers/Shared/SystemGroup/systemgroup.com.apple.configurationprofiles/Library/ConfigurationProfiles/UserSettings.plist</string>
		<string>/private/var/db/com.apple.countryd/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/DeviceRegistry.state/ActiveDeviceMiniStore.plist</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.healthcontentd</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.health.shared</string>
		<string>com.apple.private.health.age-gating</string>
		<string>com.apple.private.health.feature-availability-requirement-overrides</string>
		<string>com.apple.Carousel</string>
		<string>com.apple.demo-settings</string>
		<string>com.apple.nanolifestyle.privacy</string>
	</array>
</dict>
</plist>

```
### heard

> `/System/Library/PrivateFrameworks/HearingCore.framework/heard`

```diff

 		<string>com.apple.LiveListenNotifications</string>
 		<string>com.apple.HearingAidsNotifications</string>
 	</array>
+	<key>com.apple.relevanced.AudioUnderstanding.classification</key>
+	<true/>
 	<key>com.apple.security.exception.files.absolute-path.read-write</key>
 	<array>
 		<string>/private/var/mobile/Library/Logs/CrashReporter/DiagnosticLogs/Accessibility/</string>

 		<string>com.apple.RelevancePlatform.ConsiderateVolume</string>
 		<string>com.apple.bluetooth</string>
 		<string>com.apple.TelephonyUtilities</string>
+		<string>com.apple.purplebuddy</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### homed

> `/System/Library/PrivateFrameworks/HomeKitDaemon.framework/Support/homed`

```diff

 	<true/>
 	<key>com.apple.icloud.fmfd.access</key>
 	<true/>
+	<key>com.apple.intelligentrouting.recommendationservice</key>
+	<true/>
 	<key>com.apple.itunesstored.private</key>
 	<true/>
 	<key>com.apple.keystore.info</key>

 	<true/>
 	<key>com.apple.private.cloudkit.serviceNameForContainerMap</key>
 	<dict>
+		<key>com.apple.home-monitoring</key>
+		<string>com.apple.homekit</string>
 		<key>com.apple.homekit</key>
 		<string>com.apple.homekit</string>
 		<key>com.apple.homekit.camera.clips</key>

 	<array>
 		<string>com.apple.Home.ControlCenter</string>
 	</array>
+	<key>com.apple.private.coreservices.canmaplsdatabase</key>
+	<true/>
 	<key>com.apple.private.corespotlight.bundleid</key>
 	<string>com.apple.homed</string>
 	<key>com.apple.private.corespotlight.internal</key>

 	<true/>
 	<key>com.apple.private.get-system-corpse</key>
 	<true/>
+	<key>com.apple.private.home.extension-host</key>
+	<true/>
 	<key>com.apple.private.home.hindsight.read</key>
 	<true/>
 	<key>com.apple.private.home.hindsight.write</key>

 		<string>com.apple.private.alloy.home</string>
 		<string>com.apple.private.alloy.alarms-timers</string>
 		<string>com.apple.private.alloy.energykit</string>
-		<string>com.apple.private.alloy.homepod.topcap</string>
 		<string>com.apple.private.alloy.home.invite</string>
 	</array>
 	<key>com.apple.private.ids.messaging.high-priority</key>

 		<string>com.apple.private.alloy.home</string>
 		<string>com.apple.private.alloy.alarms-timers</string>
 		<string>com.apple.private.alloy.energykit</string>
-		<string>com.apple.private.alloy.homepod.topcap</string>
 		<string>com.apple.private.alloy.home.invite</string>
 	</array>
 	<key>com.apple.private.ids.registration</key>

 		<string>com.apple.private.alloy.home</string>
 		<string>com.apple.private.alloy.alarms-timers</string>
 		<string>com.apple.private.alloy.energykit</string>
-		<string>com.apple.private.alloy.homepod.topcap</string>
 		<string>com.apple.private.alloy.home.invite</string>
 	</array>
 	<key>com.apple.private.ids.session</key>

 		<string>com.apple.private.alloy.home</string>
 		<string>com.apple.private.alloy.alarms-timers</string>
 		<string>com.apple.private.alloy.energykit</string>
-		<string>com.apple.private.alloy.homepod.topcap</string>
 		<string>com.apple.private.alloy.home.invite</string>
 	</array>
 	<key>com.apple.private.ids.session-private</key>

 		<string>com.apple.private.alloy.home</string>
 		<string>com.apple.private.alloy.alarms-timers</string>
 		<string>com.apple.private.alloy.energykit</string>
-		<string>com.apple.private.alloy.homepod.topcap</string>
 		<string>com.apple.private.alloy.home.invite</string>
 	</array>
 	<key>com.apple.private.imcore.imremoteurlconnection</key>

 	<true/>
 	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
 	<true/>
+	<key>com.apple.private.sessionkit.backgroundAudioUpdater</key>
+	<true/>
 	<key>com.apple.private.sessionkit.custom-platter-target</key>
 	<true/>
 	<key>com.apple.private.sessionkit.permitMultipleProcessInputs</key>

 		<string>kTCCServicePhotos</string>
 		<string>kTCCServiceWillow</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.tcc.manager.check-by-audit-token</key>
 	<array>
 		<string>kTCCServiceWillow</string>

 	<array>
 		<string>/private/var/db/com.apple.countryd/</string>
 		<string>/private/var/db/os_eligibility/eligibility.plist</string>
+		<string>/private/var/containers/Bundle/</string>
 	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-write</key>
 	<array>

 		<string>com.apple.nfcd.hwmanager</string>
 		<string>com.apple.NetworkInfo.DiagnosticExtension.apple-extension-service</string>
 		<string>com.apple.linkd.transcript</string>
+		<string>com.apple.intelligentroutingd.xpc.media</string>
 		<string>com.apple.ProductKitService</string>
 		<string>com.apple.audio.hapticd</string>
+		<string>com.apple.audio.SystemSoundServer-iOS</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 	<array>
 		<string>com.apple.assistant.support</string>
 		<string>com.apple.assistant.backedup</string>
+		<string>com.apple.assistant.public</string>
 		<string>HomeKit</string>
 	</array>
 	<key>com.apple.security.exception.sysctl.read-write</key>

 	<array>
 		<string>systemgroup.com.apple.ReportMemoryException</string>
 	</array>
+	<key>com.apple.security.temporary-exception.files.absolute-path.read-only</key>
+	<array>
+		<string>/private/var/containers/Bundle/</string>
+	</array>
 	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.assistant.settings</string>

 	<true/>
 	<key>com.apple.symptoms.NetworkDiagnostics</key>
 	<true/>
-	<key>com.apple.systemstatus.activityattribution</key>
-	<true/>
 	<key>com.apple.tailspin.dump-output</key>
 	<true/>
 	<key>com.apple.uarp</key>

```
### homeeventsd

> `/System/Library/PrivateFrameworks/HomeKitEvents.framework/Support/homeeventsd`

```diff

 	<array>
 		<string>com.apple.homeeventsd</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.soft-mode</key>
+	<true/>
 	<key>com.apple.security.ts.cloudkit-client</key>
 	<true/>
 	<key>com.apple.security.ts.tmpdir</key>

```
### iapd

> `/System/Library/PrivateFrameworks/IAP.framework/Support/iapd`

```diff

 	<true/>
 	<key>keychain-access-groups</key>
 	<array>
-		<string>apple</string>
 		<string>com.apple.identities</string>
 	</array>
 	<key>platform-application</key>

```
### identityservicesd

> `/System/Library/PrivateFrameworks/IDS.framework/identityservicesd.app/identityservicesd`

```diff

 	<true/>
 	<key>com.apple.private.security.storage.IdentityServices</key>
 	<true/>
+	<key>com.apple.private.sharing.hotspot</key>
+	<true/>
 	<key>com.apple.private.skywalk.observe-stats</key>
 	<true/>
 	<key>com.apple.private.skywalk.register-kernel-pipe</key>

 	</array>
 	<key>com.apple.private.vfs.allow-low-space-writes</key>
 	<true/>
+	<key>com.apple.rapport.AccessPolicy</key>
+	<true/>
+	<key>com.apple.rapport.EndpointContext</key>
+	<true/>
+	<key>com.apple.rapport.LaunchListener</key>
+	<true/>
 	<key>com.apple.security.attestation.access</key>
 	<true/>
 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>

 		<string>com.apple.biome.access.system</string>
 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.cloudtelemetryd</string>
+		<string>com.apple.rapport.AccessPolicy</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

 	<true/>
 	<key>com.apple.symptom_diagnostics.report</key>
 	<true/>
+	<key>com.apple.tailspin.dump-output</key>
+	<true/>
 	<key>com.apple.telephony.cupolicy-monitor-access</key>
 	<true/>
 	<key>com.apple.terminusd.companionlink</key>

```
### imagent

> `/System/Library/PrivateFrameworks/IMCore.framework/imagent.app/imagent`

```diff

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.sharereportingd</string>
 		<string>com.apple.lockdownmoded</string>
 		<string>com.apple.corerecents.recentsd</string>
 		<string>com.apple.feedbackd.centralized-feedback</string>

 		<string>com.apple.cache_delete.public</string>
 		<string>com.apple.messagesescrowd</string>
 		<string>com.apple.asktod</string>
+		<string>com.apple.ak.auth.xpc</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 		<string>com.apple.nanobuddy</string>
 		<string>com.apple.gms.availability</string>
 		<string>com.apple.communicationSafetySettings</string>
-		<string>com.apple.MobileSMS.CKDNDList</string>
 		<string>com.apple.TelephonyUtilities</string>
 	</array>
 	<key>com.apple.private.translation</key>
 	<true/>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
+		<string>com.apple.MobileSMS.CKDNDList</string>
 		<string>com.apple.trustkit</string>
 		<string>com.apple.onetimepasscodes</string>
 		<string>com.apple.MobileSMS</string>

```
### IMDPersistenceAgent

> `/System/Library/PrivateFrameworks/IMDPersistence.framework/XPCServices/IMDPersistenceAgent.xpc/IMDPersistenceAgent`

```diff

 	<true/>
 	<key>com.apple.TextUnderstanding.SmartReplies.Inference</key>
 	<true/>
+	<key>com.apple.businessservicesd.brandLogo</key>
+	<true/>
 	<key>com.apple.compass.cellular-waypoints.alert</key>
 	<true/>
 	<key>com.apple.compass.cellular-waypoints.availability</key>

 	</array>
 	<key>com.apple.private.canGetAppLinkInfo</key>
 	<true/>
+	<key>com.apple.private.communicationsfilter</key>
+	<true/>
 	<key>com.apple.private.contacts</key>
 	<true/>
 	<key>com.apple.private.corerecents</key>

 		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.contacts.poster.api</string>
 		<string>com.apple.ScreenTimeSettingsAgent.private</string>
+		<string>com.apple.businessservicesd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### IMTransferAgent

> `/System/Library/PrivateFrameworks/IMTransferServices.framework/IMTransferAgent.app/IMTransferAgent`

```diff

 	<array>
 		<string>com.apple.private.alloy.idstransfers</string>
 	</array>
+	<key>com.apple.private.ids.region-store</key>
+	<true/>
 	<key>com.apple.private.imcore.imremoteurlconnection</key>
 	<true/>
 	<key>com.apple.private.imcore.imtranscoderservice</key>

 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.cloudd</string>
+		<string>com.apple.identityservicesd.regionstore</string>
 		<string>com.apple.mediaanalysisd.analysis</string>
 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.ScreenTimeAgent.communication</string>
 		<string>com.apple.ManagedSettingsAgent.publisher</string>
+		<string>com.apple.PowerManagement.control</string>
+		<string>com.apple.dnssd.service</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### installcoordinationd

> `/System/Library/PrivateFrameworks/InstallCoordination.framework/Support/installcoordinationd`

```diff

 	<true/>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
+	<key>com.apple.keystore.lockassertion</key>
+	<true/>
 	<key>com.apple.managedconfiguration.profiled.get</key>
 	<array>
 		<string>MDMInfo</string>
 	</array>
+	<key>com.apple.manageddeviced.managed-apps.read</key>
+	<true/>
 	<key>com.apple.nano.nanoregistry.generalaccess</key>
 	<true/>
 	<key>com.apple.private.CacheDelete</key>

 	<true/>
 	<key>com.apple.private.healthkit</key>
 	<true/>
+	<key>com.apple.private.installcoordination.app-data-migration.host</key>
+	<true/>
 	<key>com.apple.private.installcoordinationd.daemon</key>
 	<true/>
 	<key>com.apple.private.managed-settings.override</key>

 		<string>InstallForInstallCoordination</string>
 		<string>UpdateSinfForInstallCoordination</string>
 		<string>UpdateiTunesMetadataForInstallCoordination</string>
+		<string>SetAppReplacementStatus</string>
+		<string>RemoveAppReplacementState</string>
+		<string>PrepareAppReplacement</string>
+		<string>SetAppLaunchProhibited</string>
 	</array>
 	<key>com.apple.private.photos.service.internal.cloud</key>
 	<true/>

 		<string>com.apple.cache_delete.public</string>
 		<string>com.apple.nanoprefsync</string>
 		<string>com.apple.managedappdistributiond.installcoordination</string>
+		<string>com.apple.manageddeviced.managed-apps</string>
 		<string>com.apple.photos.service</string>
 		<string>com.apple.accountsd</string>
 		<string>com.apple.MobileInstallationHelperService</string>

```
### intelligencecontextd

> `/System/Library/PrivateFrameworks/IntelligenceFlowContextRuntime.framework/intelligencecontextd`

```diff

 		<string>eventGraphIndex</string>
 		<string>ontologyIndex</string>
 	</array>
+	<key>com.apple.intents.intents-helper</key>
+	<true/>
 	<key>com.apple.linkd.registry</key>
 	<true/>
 	<key>com.apple.locationd.activity</key>

 	<true/>
 	<key>com.apple.modelmanager.inference</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.live-entities.read</key>
 	<true/>
 	<key>com.apple.private.assets.accessible-asset-types</key>

 		<string>kTCCServiceCalendar</string>
 		<string>kTCCServiceAddressBook</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.xpc.launchd.app-server</key>
 	<true/>
 	<key>com.apple.proactive.eventtracker</key>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/db/com.apple.naturallanguaged/</string>
+		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/</string>
+		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_Siri_Understanding/purpose_auto/</string>
+	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/UnifiedAssetFramework/</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>

 		<string>com.apple.mediaremote</string>
 		<string>com.apple.GenerativeFunctions.GenerativeFunctionsInstrumentation</string>
 		<string>com.apple.assistant.backedup</string>
+		<string>com.apple.assistant.public</string>
 		<string>com.apple.TelephonyUtilities</string>
+		<string>com.apple.UnifiedAssetFramework</string>
 		<string>com.apple.homed</string>
 	</array>
 	<key>com.apple.security.iokit-user-client-class</key>

```

### 🆕 FileAccessService

> `/System/Library/PrivateFrameworks/IntelligenceFlowRuntime.framework/XPCServices/FileAccessService.xpc/FileAccessService`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.fileprovider.fetch-url</key>
	<true/>
	<key>com.apple.private.sandbox.profile:embedded</key>
	<string>temporary-sandbox</string>
	<key>com.apple.security.application-groups</key>
	<array>
		<string>group.com.apple.FileProvider.LocalStorage</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.CoreServices.coreservicesd</string>
		<string>com.apple.lsd.mapdb</string>
		<string>com.apple.FileProvider</string>
	</array>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```
### intelligenceflowd

> `/System/Library/PrivateFrameworks/IntelligenceFlowRuntime.framework/intelligenceflowd`

```diff

 	<true/>
 	<key>com.apple.aned.private.ANEAccess.allow</key>
 	<true/>
+	<key>com.apple.announced.client</key>
+	<true/>
 	<key>com.apple.application-identifier</key>
 	<string>com.apple.intelligenceflow.intelligenceflowd</string>
+	<key>com.apple.appprotectiond.guard.access</key>
+	<true/>
 	<key>com.apple.appprotectiond.read.access</key>
 	<true/>
 	<key>com.apple.arkit.camera-access-private-formats.allow</key>

 	<true/>
 	<key>com.apple.assistant.dictation.prerecorded</key>
 	<true/>
+	<key>com.apple.assistant.flow_service</key>
+	<true/>
 	<key>com.apple.authkit.client.private</key>
 	<true/>
 	<key>com.apple.avfoundation.allow-identifying-output-device-details</key>

 	<true/>
 	<key>com.apple.cards.all-access</key>
 	<true/>
+	<key>com.apple.chronoservices</key>
+	<true/>
 	<key>com.apple.coreaudio.allow-opus-codec</key>
 	<true/>
 	<key>com.apple.coreduetd.allow</key>

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.appintents.live-entities.read</key>

 	</array>
 	<key>com.apple.private.assets.bypass-asset-types-check</key>
 	<true/>
-	<key>com.apple.private.assetsd.xpcstore_restricted.access</key>
-	<array>
-		<string>photos.scene</string>
-		<string>photos.person</string>
-		<string>photos.face</string>
-	</array>
 	<key>com.apple.private.attentionawareness</key>
 	<true/>
 	<key>com.apple.private.attentionawareness.poll</key>

 	<true/>
 	<key>com.apple.private.generativesearch.client.search</key>
 	<true/>
+	<key>com.apple.private.healthkit</key>
+	<true/>
+	<key>com.apple.private.healthkit.authorization_manager</key>
+	<array>
+		<string>read</string>
+		<string>write</string>
+	</array>
 	<key>com.apple.private.healthkit.medicaliddata</key>
 	<true/>
+	<key>com.apple.private.healthkit.source.identities</key>
+	<array>
+		<string>com.apple.siri</string>
+	</array>
 	<key>com.apple.private.homekit</key>
 	<true/>
 	<key>com.apple.private.homekit.allow-secure-access</key>
 	<true/>
+	<key>com.apple.private.homekit.home-location</key>
+	<true/>
 	<key>com.apple.private.ids.agent.GroupRestricted</key>
 	<true/>
 	<key>com.apple.private.ids.messaging</key>

 	</array>
 	<key>com.apple.private.imcore.spi.database-access</key>
 	<true/>
+	<key>com.apple.private.intelligenceflow.FileAccessService.XPC</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
 		<key>Dormancy</key>

 				</dict>
 			</dict>
 		</dict>
+		<key>com.apple.GenerativeSearch.SalientNgramIndex</key>
+		<dict>
+			<key>Sets</key>
+			<dict>
+				<key>SiriSignals.SalientNgramIndex</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+			</dict>
+		</dict>
+		<key>com.apple.intelligenceflow.blocked-apps</key>
+		<dict>
+			<key>Sets</key>
+			<dict>
+				<key>App.BlockedApp</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+			</dict>
+		</dict>
+		<key>com.apple.intelligenceflow.mail-enrichment</key>
+		<dict>
+			<key>Search</key>
+			<array>
+				<string>Mail</string>
+				<string>MailAttachment</string>
+			</array>
+			<key>Sets</key>
+			<dict>
+				<key>App.Intents.IndexedEntity</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+				<key>Cascade.CachedDocument</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+			</dict>
+		</dict>
 	</dict>
 	<key>com.apple.private.intelligenceplatform.views.read-only</key>
 	<array>

 		<string>entitySimilarityFeatures</string>
 		<string>siriRemembers</string>
 	</array>
+	<key>com.apple.private.mediaexperience.systemcontroller.allowappstoinitiateplayback</key>
+	<true/>
 	<key>com.apple.private.memorystatus</key>
 	<true/>
 	<key>com.apple.private.network.socket-delegate</key>

 	<true/>
 	<key>com.apple.private.photoanalysisd.access</key>
 	<true/>
-	<key>com.apple.private.photos.XPCStoreOptIn</key>
-	<true/>
 	<key>com.apple.private.photos.service.multilibrary</key>
 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>

 	<array>
 		<string>group.com.apple.intelligenceflow</string>
 		<string>group.com.apple.siri.inference</string>
+		<string>group.com.apple.sirievaluation</string>
 	</array>
+	<key>com.apple.private.security.storage.DuetExpertCenter</key>
+	<true/>
 	<key>com.apple.private.security.storage.HomeKit</key>
 	<true/>
 	<key>com.apple.private.security.storage.MobileAssetGenerativeModels</key>
 	<true/>
+	<key>com.apple.private.security.storage.PhotosLibraries</key>
+	<true/>
 	<key>com.apple.private.security.storage.SiriFeatureStore</key>
 	<true/>
 	<key>com.apple.private.security.storage.SiriInference</key>

 	<true/>
 	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
 	<true/>
+	<key>com.apple.private.sessionkit.listener</key>
+	<true/>
 	<key>com.apple.private.shazamkit.allow-external-audio-recording</key>
 	<true/>
 	<key>com.apple.private.shazamkit.allow-internal-audio-recording</key>

 	<array>
 		<string>kTCCServiceSiriAccess</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.modify</key>
+	<array>
+		<string>kTCCServiceSiri</string>
+	</array>
 	<key>com.apple.private.tcc.manager.access.read</key>
 	<array>
 		<string>kTCCServiceAll</string>

 	<true/>
 	<key>com.apple.private.userprofiles.read-write</key>
 	<true/>
+	<key>com.apple.proactive.AppPrediction.predictions</key>
+	<true/>
 	<key>com.apple.proactive.PersonalizationPortrait.Contact</key>
 	<true/>
 	<key>com.apple.proactive.PersonalizationPortrait.Location.readOnly</key>

 	<true/>
 	<key>com.apple.rootless.storage.coreduet_knowledge_store</key>
 	<true/>
+	<key>com.apple.rootless.storage.proactivepredictions</key>
+	<true/>
 	<key>com.apple.rootless.storage.shortcuts</key>
 	<true/>
 	<key>com.apple.roya.capture</key>

 		<string>group.is.workflow.my.app</string>
 		<string>group.is.workflow.shortcuts</string>
 		<string>group.com.apple.siri.inference</string>
+		<string>group.com.apple.sirievaluation</string>
 	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>

 		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_GenerativeModels/</string>
 		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
 		<string>/private/var/db/com.apple.countryd/</string>
+		<string>/private/var/containers/Bundle/Application/</string>
+		<string>/private/var/mobile/Library/Spotlight/CoreSpotlight/NSFileProtectionComplete/index.spotlightV2/Cache/</string>
+		<string>/private/var/mobile/Library/Spotlight/CoreSpotlight/NSFileProtectionCompleteUnlessOpen/index.spotlightV2/Cache/</string>
+		<string>/private/var/mobile/Library/Spotlight/CoreSpotlight/NSFileProtectionCompleteUntilFirstUserAuthentication/index.spotlightV2/Cache/</string>
+		<string>/private/var/mobile/Library/Spotlight/CoreSpotlight/NSFileProtectionNone/index.spotlightV2/Cache/</string>
 		<string>/private/var/db/os_eligibility/eligibility.plist</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.team6.buddy.peer</string>
+		<string>com.apple.chronoservices</string>
 		<string>com.apple.generativesearch.server.search</string>
+		<string>com.apple.generativelearning</string>
 		<string>com.apple.mediasetupd.server</string>
 		<string>com.apple.surfboard.entityinteractionservice</string>
 		<string>com.apple.surfboard.environmentservice</string>

 		<string>com.apple.generativeexperiences.ExternalProviderService</string>
 		<string>com.apple.generativeexperiences.ExternalProviderTCCManagingXPC</string>
 		<string>com.apple.homed.xpc</string>
+		<string>com.apple.siri.device_resolution</string>
 		<string>com.apple.mediaanalysisd.service.public</string>
 		<string>com.apple.intelligenceflow.contextTool</string>
 		<string>com.apple.nehelper</string>

 		<string>com.apple.sharingd</string>
 		<string>com.apple.shortcuts.view-service</string>
 		<string>com.apple.siri.attendingstates.xpc</string>
+		<string>com.apple.siri.local-turn-status</string>
 		<string>com.apple.siri.location</string>
 		<string>com.apple.siri.vocabularyupdates</string>
 		<string>com.apple.sirittsd</string>

 		<string>com.apple.siri.orchestration.sirix</string>
 		<string>com.apple.corespeech.corespeechd.xpc</string>
 		<string>com.apple.siri.localspeechrecognitionbridge.xpc</string>
+		<string>com.apple.siri.request.ownership.mutex.service.xpc</string>
 		<string>com.apple.linkd.autoShortcut</string>
 		<string>com.apple.callkit.callcontrollerhost</string>
 		<string>com.apple.tipsd.assistant</string>

 		<string>com.apple.CoreAuthentication.agent</string>
 		<string>com.apple.toolkitd.xpc</string>
 		<string>com.apple.siriactionsd.xpc</string>
+		<string>com.apple.assistant.flow_service</string>
+	</array>
+	<key>com.apple.security.exception.mach-lookup.local-name</key>
+	<array>
+		<string>com.apple.intelligenceflow.FileAccessService</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 		<string>com.apple.modelcatalog.ajax</string>
 		<string>com.apple.gms.availability</string>
 		<string>com.apple.assistant.backedup</string>
+		<string>com.apple.assistant.public</string>
 		<string>com.apple.siri.generativeassistantsettings</string>
+		<string>com.apple.homed.notbackedup</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

 		<string>com.apple.generativeassistanttools.GenerativeAssistantExtension</string>
 		<string>com.apple.siri.identityprovider</string>
 		<string>com.apple.homed</string>
+		<string>com.apple.suggestions</string>
 	</array>
 	<key>com.apple.security.exception.sysctl.read-only</key>
 	<array>

 	<true/>
 	<key>com.apple.siri.VoiceShortcuts.xpc</key>
 	<true/>
+	<key>com.apple.siri.device_resolution</key>
+	<true/>
 	<key>com.apple.siri.flowtools_xpc_service</key>
 	<true/>
+	<key>com.apple.siri.local-turn-status</key>
+	<true/>
 	<key>com.apple.siri.localspeechrecognitionbridge.xpc</key>
 	<true/>
 	<key>com.apple.siri.location</key>

 	<true/>
 	<key>com.apple.symptoms.NetworkDiagnostics</key>
 	<true/>
+	<key>com.apple.team6.buddy.peer.profile-read</key>
+	<true/>
 	<key>com.apple.toolkit.request-immediate-indexing.allow</key>
 	<true/>
 	<key>com.apple.trial.client</key>

 		<string>INTELLIGENCE_FLOW_QUERY_DECORATOR</string>
 		<string>SIRI_SECURITY_IPI</string>
 		<string>SIRI_INTELLIGENCE_FLOW_PLANNER</string>
+		<string>SIRI_INTELLIGENCE_FLOW_TRAFFIC_CLASSIFIER</string>
 	</array>
 	<key>platform-application</key>
 	<true/>

```
### intelligenceplatformd

> `/System/Library/PrivateFrameworks/IntelligencePlatformCore.framework/intelligenceplatformd`

```diff

 	<true/>
 	<key>com.apple.aned.private.ANEAccess.allow</key>
 	<true/>
+	<key>com.apple.appprotectiond.read.access</key>
+	<true/>
 	<key>com.apple.cards.all-access</key>
 	<true/>
 	<key>com.apple.coreduetd.allow</key>

 		<string>kTCCServicePhotos</string>
 		<string>kTCCServiceWillow</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.usage-tracking</key>
 	<true/>
 	<key>com.apple.proactive.eventtracker</key>

 		<string>com.apple.extensionkitservice</string>
 		<string>com.apple.familycircle.agent</string>
 		<string>com.apple.UsageTrackingAgent.private</string>
+		<string>com.apple.appprotectiond.read</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### knowledgeconstructiond

> `/System/Library/PrivateFrameworks/IntelligencePlatformCore.framework/knowledgeconstructiond`

```diff

 	<true/>
 	<key>com.apple.aned.private.ANEAccess.allow</key>
 	<true/>
+	<key>com.apple.appprotectiond.read.access</key>
+	<true/>
 	<key>com.apple.cards.all-access</key>
 	<true/>
 	<key>com.apple.coreduetd.allow</key>

 		<string>kTCCServicePhotos</string>
 		<string>kTCCServiceWillow</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.usage-tracking</key>
 	<true/>
 	<key>com.apple.proactive.PersonalizationPortrait.Contact</key>

 		<string>com.apple.biome.access.system</string>
 		<string>com.apple.extensionkitservice</string>
 		<string>com.apple.UsageTrackingAgent.private</string>
+		<string>com.apple.appprotectiond.read</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

```
### intelligencetasksd

> `/System/Library/PrivateFrameworks/IntelligenceTasksEngine.framework/Support/intelligencetasksd`

```diff

 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.AppleIntelligenceReport</string>
+		<string>com.apple.applicationaccess</string>
+	</array>
 	<key>com.apple.security.ts.mobile-keybag-access</key>
 	<true/>
 	<key>com.apple.security.ts.tmpdir</key>

```
### intentrecommendd

> `/System/Library/PrivateFrameworks/IntentRecommendRuntime.framework/intentrecommendd`

```diff

 	<true/>
 	<key>com.apple.application-identifier</key>
 	<string>com.apple.aeroml.intentrecommend.intentrecommendd</string>
+	<key>com.apple.appprotectiond.read.access</key>
+	<true/>
 	<key>com.apple.corespotlight.privateindex.unsandboxed</key>
 	<true/>
 	<key>com.apple.developer.healthkit</key>

 	<true/>
 	<key>com.apple.private.MobileContainerManager.allowed</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.biome.client-identifier</key>

 		<string>com.apple.linkd.extension</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.linkd.transcript</string>
+		<string>com.apple.linkd.application-service</string>
+		<string>com.apple.appprotectiond.read</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```

### 🆕 journalappd

> `/System/Library/PrivateFrameworks/JournalShared.framework/Support/journalappd`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.appprotectiond.read.access</key>
	<true/>
	<key>com.apple.duet.activityscheduler.allow</key>
	<true/>
	<key>com.apple.private.InstallCoordination.allowed</key>
	<true/>
	<key>com.apple.private.sandbox.profile:embedded</key>
	<string>temporary-sandbox</string>
	<key>com.apple.security.application-groups</key>
	<array>
		<string>group.com.apple.Journal</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.appprotectiond.read</string>
		<string>com.apple.installcoordinationd</string>
		<string>com.apple.mobile.usermanagerd.xpc</string>
		<string>com.apple.mobile.keybagd.UserManager.xpc</string>
	</array>
	<key>com.apple.security.system-groups</key>
	<array>
		<string>systemgroup.com.apple.installcoordinationd</string>
	</array>
	<key>com.apple.springboard.application-removability.proxy</key>
	<true/>
	<key>com.apple.usermanagerd.persona.fetch</key>
	<true/>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```
### Managed Background Assets Helper Service

> `/System/Library/PrivateFrameworks/ManagedBackgroundAssets.framework/XPCServices/Managed Background Assets Helper Service.xpc/Managed Background Assets Helper Service`

```diff

 		<array>
 			<string>com.apple.backgroundassets.managed.helper.service</string>
 		</array>
+		<key>pluginData</key>
+		<true/>
 	</dict>
 	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
 	<array>

```
### destinationd

> `/System/Library/PrivateFrameworks/MapsSuggestions.framework/destinationd`

```diff

 		<string>kTCCServiceCalendar</string>
 		<string>kTCCServiceAddressBook</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.ubiquity-additional-kvstore-identifiers</key>
 	<array>
 		<string>com.apple.weather</string>

```
### navd

> `/System/Library/PrivateFrameworks/MapsSupport.framework/navd`

```diff

 	<true/>
 	<key>com.apple.locationd.usage_oracle</key>
 	<true/>
+	<key>com.apple.maps.suggestions.sources</key>
+	<true/>
 	<key>com.apple.maps.virtualgarage.vehicles</key>
 	<true/>
 	<key>com.apple.mobile.deleted.AllowFreeSpace</key>

 	<array>
 		<string>maps.parkedCar</string>
 	</array>
+	<key>com.apple.private.assets.accessible-asset-types</key>
+	<array>
+		<string>com.apple.MobileAsset.UAF.Siri.TextToSpeech</string>
+	</array>
 	<key>com.apple.private.attribution.implicitly-assumed-identity</key>
 	<dict>
 		<key>type</key>

```
### mediaanalysisd

> `/System/Library/PrivateFrameworks/MediaAnalysis.framework/mediaanalysisd`

```diff

 	<true/>
 	<key>com.apple.private.managed-settings.apply</key>
 	<true/>
+	<key>com.apple.private.photos.allowcollectionshare</key>
+	<true/>
 	<key>com.apple.private.photos.allowmemorymutation</key>
 	<true/>
 	<key>com.apple.private.photos.coresceneunderstanding.taxonomy.read-write</key>

```
### mediaanalysisd-service

> `/System/Library/PrivateFrameworks/MediaAnalysis.framework/mediaanalysisd-service`

```diff

 	<true/>
 	<key>com.apple.private.managed-settings.apply</key>
 	<true/>
+	<key>com.apple.private.photos.allowcollectionshare</key>
+	<true/>
 	<key>com.apple.private.photos.allowmemorymutation</key>
 	<true/>
 	<key>com.apple.private.photos.coresceneunderstanding.taxonomy.read-write</key>

```
### com.apple.photos.ImageConversionService

> `/System/Library/PrivateFrameworks/MediaConversionService.framework/XPCServices/com.apple.photos.ImageConversionService.xpc/com.apple.photos.ImageConversionService`

```diff

 	<true/>
 	<key>com.apple.coremedia.cameraviewfinder</key>
 	<true/>
-	<key>com.apple.developer.hardened-process</key>
-	<true/>
 	<key>com.apple.modelcatalog.full-access</key>
 	<true/>
 	<key>com.apple.modelmanager.inference</key>

 		<string>com.apple.modelcatalog.ajax</string>
 		<string>com.apple.gms.availability</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AppleVideoToolboxParavirtualizationUserClient</string>

```
### com.apple.photos.VideoConversionService

> `/System/Library/PrivateFrameworks/MediaConversionService.framework/XPCServices/com.apple.photos.VideoConversionService.xpc/com.apple.photos.VideoConversionService`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>com.apple.TapToRadarKit.service-access</key>
+	<true/>
 	<key>com.apple.coreaudio.allow-apac-codec</key>
 	<true/>
 	<key>com.apple.coremedia.cameraviewfinder</key>
 	<true/>
-	<key>com.apple.developer.hardened-process</key>
-	<true/>
 	<key>com.apple.private.security.storage.AppDataContainers</key>
 	<true/>
 	<key>com.apple.private.security.storage.Photos</key>
 	<true/>
 	<key>com.apple.private.security.storage.PhotosLibraries</key>
 	<true/>
+	<key>com.apple.security.exception.files.absolute-path.read-only</key>
+	<array>
+		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/</string>
+	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/UnifiedAssetFramework/</string>
+	</array>
+	<key>com.apple.security.exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.siri.uaf.service</string>
+		<string>com.apple.siri.uaf.subscription.service</string>
+		<string>com.apple.mobileasset.autoasset</string>
+		<string>com.apple.mobileassetd.v2</string>
+		<string>com.apple.appledepthd</string>
+	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.UnifiedAssetFramework</string>
+		<string>com.apple.AppleDepth</string>
+	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AppleVideoToolboxParavirtualizationUserClient</string>

 		<string>IOSurfaceAcceleratorClient</string>
 		<string>IOSurfaceRootUserClient</string>
 	</array>
+	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.TapToRadarKit.service</string>
+	</array>
 </dict>
 </plist>
 

```
### mediaremoted

> `/System/Library/PrivateFrameworks/MediaRemote.framework/Support/mediaremoted`

```diff

 	<array>
 		<string>NULL/DeviceName</string>
 	</array>
+	<key>com.apple.private.mediaexperience.endpointuiagent.allow</key>
+	<true/>
 	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
 	<true/>
 	<key>com.apple.private.musicd.client</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.nehelper</string>
 		<string>com.apple.musicd</string>
 		<string>com.apple.apsd</string>

```
### mstreamd

> `/System/Library/PrivateFrameworks/MediaStream.framework/Support/mstreamd`

```diff

 	<true/>
 	<key>com.apple.coreduetd.allow</key>
 	<true/>
-	<key>com.apple.developer.hardened-process</key>
-	<true/>
 	<key>com.apple.developer.icloud-container-environment</key>
 	<string>Production</string>
 	<key>com.apple.developer.icloud-services</key>

 		<string>com.apple.aa.accountService.xpc</string>
 		<string>com.apple.xpc.amsaccountsd</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
 	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.cmfsyncagent.auth</string>

```
### messagesescrowd

> `/System/Library/PrivateFrameworks/MessagesEscrow.framework/Daemon/messagesescrowd.xpc/messagesescrowd`

```diff

 	<array>
 		<string>/Library/SMS/Escrow/</string>
 		<string>/Library/SMS/Attachments/</string>
+		<string>/Library/SMS/StickerCache/</string>
 	</array>
 	<key>com.apple.security.hardened-process</key>
 	<true/>

```
### migrationd

> `/System/Library/PrivateFrameworks/MigrationKit.framework/migrationd`

```diff

 	<true/>
 	<key>com.apple.devicecheck.daemon-client</key>
 	<true/>
+	<key>com.apple.duet.activityscheduler.allow</key>
+	<true/>
 	<key>com.apple.fileprovider.enumerate</key>
 	<true/>
 	<key>com.apple.fileprovider.fetch-url</key>

 		<string>com.apple.passd.library</string>
 		<string>com.apple.accessibility.AXSpringBoardServer</string>
 		<string>com.apple.FileProvider</string>
+		<string>com.apple.identityservicesd.idquery.embedded.auth</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### accessoryupdaterd

> `/System/Library/PrivateFrameworks/MobileAccessoryUpdater.framework/Support/accessoryupdaterd`

```diff

 	<array>
 		<string>InverseDeviceID</string>
 	</array>
+	<key>com.apple.private.accessories.transport-client</key>
+	<true/>
 	<key>com.apple.private.accessoryupdater.client</key>
 	<true/>
 	<key>com.apple.private.assets.accessible-asset-types</key>

 	<true/>
 	<key>com.apple.system.diagnostics.iokit-properties</key>
 	<true/>
-	<key>keychain-access-groups</key>
-	<array>
-		<string>apple</string>
-	</array>
 	<key>platform-application</key>
 	<true/>
 	<key>seatbelt-profiles</key>

```
### auearlyboot

> `/System/Library/PrivateFrameworks/MobileAccessoryUpdater.framework/Support/auearlyboot`

```diff

 	<string>com.apple.auearlyboot</string>
 	<key>com.apple.system.diagnostics.iokit-properties</key>
 	<true/>
-	<key>keychain-access-groups</key>
-	<array>
-		<string>apple</string>
-	</array>
 	<key>platform-application</key>
 	<true/>
 	<key>seatbelt-profiles</key>

```
### UARPUpdaterServiceLegacyAudio

> `/System/Library/PrivateFrameworks/MobileAccessoryUpdater.framework/XPCServices/UARPUpdaterServiceLegacyAudio.xpc/UARPUpdaterServiceLegacyAudio`

```diff

 	<string>com.apple.MobileAccessoryUpdater</string>
 	<key>com.apple.springboard.CFUserNotification</key>
 	<true/>
-	<key>keychain-access-groups</key>
-	<array>
-		<string>apple</string>
-	</array>
 	<key>platform-application</key>
 	<true/>
 	<key>seatbelt-profiles</key>

```
### mobiletimerd

> `/System/Library/PrivateFrameworks/MobileTimer.framework/Executables/mobiletimerd`

```diff

 	<true/>
 	<key>com.apple.private.activitykit.allowOversizedPayloads</key>
 	<true/>
+	<key>com.apple.private.activitykit.assetProviderBundleIdentifier</key>
+	<true/>
 	<key>com.apple.private.activitykit.bypassAuthorizationUI</key>
 	<true/>
 	<key>com.apple.private.activitykit.canBypassActivityCountLimits</key>

 	<true/>
 	<key>com.apple.private.activitykit.unboundedActivityRequester</key>
 	<true/>
+	<key>com.apple.private.activitykit.userPreconsentAsserter</key>
+	<true/>
 	<key>com.apple.private.alarmkit.alarmManager</key>
 	<true/>
 	<key>com.apple.private.alarmkit.authorizationManager</key>

 	<string>com.apple.mobiletimer</string>
 	<key>com.apple.private.appintents-attribution-override</key>
 	<true/>
+	<key>com.apple.private.appintents-bundle-absolute-paths</key>
+	<array>
+		<string>/System/Library/PrivateFrameworks/MobileTimerSupport.framework</string>
+	</array>
 	<key>com.apple.private.appintents.allowed-bundle-identifiers</key>
 	<array>
 		<string>com.apple.mobiletimer</string>
+		<string>com.apple.mobiletimer.Alarms</string>
 		<string>com.apple.clock</string>
 		<string>com.apple.NanoAlarm</string>
 		<string>com.apple.private.NanoTimer</string>
 	</array>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.exception.allow-foreign-bundle-identifiers</key>
 	<true/>
 	<key>com.apple.private.appintents.live-entities.write</key>

```
### modelcatalogd

> `/System/Library/PrivateFrameworks/ModelCatalogRuntime.framework/modelcatalogd`

```diff

 		</dict>
 		<key>ModelCatalogSubscriptionEvaluation</key>
 		<dict>
+			<key>Sets</key>
+			<dict>
+				<key>ModelCatalog.Subscriptions.RequestedUseCases</key>
+				<dict>
+					<key>mode</key>
+					<string>read-write</string>
+				</dict>
+			</dict>
 			<key>Streams</key>
 			<dict>
 				<key>AppleIntelligence.Availability</key>

 					<key>mode</key>
 					<string>read-write</string>
 				</dict>
-				<key>ModelCatalog.Subscriptions.ExplicitRequests</key>
-				<dict>
-					<key>mode</key>
-					<string>read-only</string>
-				</dict>
 			</dict>
 		</dict>
 		<key>RegionalSafetyAnalysisMetrics</key>

 		<string>com.apple.mobile.usermanagerd.xpc</string>
 		<string>com.apple.mobile.keybagd.UserManager.xpc</string>
 		<string>com.apple.mobile.keybagd.xpc</string>
+		<string>com.apple.SetStoreUpdateService</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```

### 🆕 MomentsAlgorithmsService

> `/System/Library/PrivateFrameworks/MomentsAlgorithms.framework/XPCServices/MomentsAlgorithmsService.xpc/MomentsAlgorithmsService`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.MomentsAlgorithmsService</string>
	<key>com.apple.application-identifier</key>
	<string>com.apple.MomentsAlgorithmsService</string>
	<key>com.apple.assistant.cdm.client</key>
	<true/>
	<key>com.apple.developer.foundation-models.allow</key>
	<true/>
	<key>com.apple.developer.private-cloud-compute</key>
	<true/>
	<key>com.apple.intelligenceplatform.EntityResolution</key>
	<true/>
	<key>com.apple.intelligenceplatform.View</key>
	<true/>
	<key>com.apple.modelmanager.inference</key>
	<true/>
	<key>com.apple.private.MobileContainerManager.lookup</key>
	<dict>
		<key>daemon</key>
		<array>
			<string>com.apple.hybridsearchd</string>
		</array>
	</dict>
	<key>com.apple.private.biome.read-write</key>
	<array>
		<string>GenerativeModels.GenerativeFunctions.Instrumentation</string>
	</array>
	<key>com.apple.private.contacts</key>
	<true/>
	<key>com.apple.private.generativesearch.client.search</key>
	<true/>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>com.apple.generativesearch.gstool</key>
		<dict>
			<key>Search</key>
			<array>
				<string>Global</string>
				<string>Calendar</string>
				<string>Message</string>
				<string>Contact</string>
				<string>SensedContextEvent</string>
				<string>SensedContextPlace</string>
				<string>SensedContextPerson</string>
				<string>SensedContextPattern</string>
				<string>SensedContextAugmentedEvent</string>
				<string>NameInsight</string>
			</array>
			<key>Sets</key>
			<dict>
				<key>App.Intents.IndexedEntity</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
				<key>Cascade.CachedDocument</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
	</dict>
	<key>com.apple.private.modelcatalog.allow</key>
	<true/>
	<key>com.apple.private.photos.face-detection.access</key>
	<true/>
	<key>com.apple.private.photos.generated-asset-descriptions.access</key>
	<true/>
	<key>com.apple.private.photos.library-access</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServicePhotos</string>
		<string>kTCCServiceAddressBook</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-write</key>
	<array>
		<string>/private/var/mobile/Library/Application Support/ContextAlgorithms/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.modelmanager</string>
		<string>com.apple.modelcatalog.catalog</string>
		<string>com.apple.mobileasset.autoasset</string>
		<string>com.apple.generativesearch.server.search</string>
		<string>com.apple.generativesearch.server.indexing</string>
		<string>com.apple.assistant.cdm</string>
		<string>com.apple.intelligenceplatform.EntityResolution</string>
		<string>com.apple.intelligenceplatform.View</string>
		<string>com.apple.photolibraryd</string>
		<string>com.apple.photoanalysisd</string>
	</array>
</dict>
</plist>

```
### medialibraryd

> `/System/Library/PrivateFrameworks/MusicLibrary.framework/Support/medialibraryd`

```diff

 					<key>mode</key>
 					<string>read-write</string>
 				</dict>
+				<key>MediaLibrary.SharedPlaylist</key>
+				<dict>
+					<key>mode</key>
+					<string>read-write</string>
+				</dict>
 			</dict>
 		</dict>
 	</dict>

```
### nanosystemsettingsd

> `/System/Library/PrivateFrameworks/NanoSystemSettings.framework/nanosystemsettingsd`

```diff

 	<array>
 		<string>com.apple.Bridge</string>
 	</array>
+	<key>com.apple.runningboard.process-state</key>
+	<true/>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/DeviceRegistry/</string>

 		<string>com.apple.Bridge</string>
 		<string>com.apple.nanosystemsettings</string>
 	</array>
+	<key>com.apple.springboard.opensensitiveurl</key>
+	<true/>
 	<key>seatbelt-profiles</key>
 	<array>
 		<string>temporary-sandbox</string>

```
### com.apple.NanoTimeKit.CreateWatchFace

> `/System/Library/PrivateFrameworks/NanoTimeKit.framework/PlugIns/com.apple.NanoTimeKit.CreateWatchFace.appex/com.apple.NanoTimeKit.CreateWatchFace`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.NanoTimeKit.CreateWatchFace</string>
+	<key>com.apple.chronoservices</key>
+	<true/>
 	<key>com.apple.companionappd.connect.allow</key>
 	<true/>
 	<key>com.apple.developer.auto-elect-plugin</key>

 	</dict>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.replicator.controller</key>
+	<true/>
 	<key>com.apple.private.security.no-sandbox</key>
 	<true/>
 	<key>com.apple.private.security.storage.NanoTimeKit.FaceSupport</key>

 		<string>com.apple.appconduitd.device-connection</string>
 		<string>com.apple.nanotimekit.facesupportserver</string>
 		<string>com.apple.photosface</string>
+		<string>com.apple.chronoservices</string>
+		<string>com.apple.replicatorservices</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### NTKFaceSnapshotService

> `/System/Library/PrivateFrameworks/NanoTimeKit.framework/XPCServices/NTKFaceSnapshotService.xpc/NTKFaceSnapshotService`

```diff

 	<true/>
 	<key>com.apple.companionappd.connect.allow</key>
 	<true/>
+	<key>com.apple.conversation-intelligence.availability</key>
+	<true/>
 	<key>com.apple.depth.divingd</key>
 	<true/>
 	<key>com.apple.developer.healthkit</key>

 		<string>com.apple.itunescloud.music-subscription-status-service</string>
 		<string>com.apple.chronoservices</string>
 		<string>com.apple.depth.divingd</string>
+		<string>com.apple.conversation-intelligence.service</string>
+		<string>com.apple.EligibilityQuorum.com.apple.AudioIntelligence</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### nanotimekitcompaniond

> `/System/Library/PrivateFrameworks/NanoTimeKit.framework/nanotimekitcompaniond`

```diff

 		<string>com.apple.avatar.support</string>
 		<string>com.apple.avatar.service</string>
 		<string>com.apple.SBUserNotification</string>
+		<string>com.apple.conversation-intelligence.service</string>
+		<string>com.apple.EligibilityQuorum.com.apple.AudioIntelligence</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### NFUIService

> `/System/Library/PrivateFrameworks/NearFieldPrivateServices.framework/XPCServices/NFUIService.xpc/NFUIService`

```diff

 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
+	<key>com.apple.runningboard.nfc.ui.scene.service</key>
+	<true/>
 	<key>com.apple.runningboard.process-state</key>
 	<true/>
 	<key>com.apple.security.app-sandbox</key>

 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.seserviced.presentment-authorization</string>
+		<string>com.apple.NFCUISceneService.remote-ui</string>
 	</array>
 	<key>com.apple.seserviced.presentment-authorization</key>
 	<true/>

```
### com.apple.NeighborhoodActivityConduitService

> `/System/Library/PrivateFrameworks/NeighborhoodActivityConduit.framework/XPCServices/com.apple.NeighborhoodActivityConduitService.xpc/com.apple.NeighborhoodActivityConduitService`

```diff

 	<string>com.apple.NeighborhoodActivityConduitService</string>
 	<key>com.apple.appprotectiond.read.access</key>
 	<true/>
+	<key>com.apple.conversation-accessibility.required-host-entitlement</key>
+	<true/>
+	<key>com.apple.developer.conversation-accessibility</key>
+	<true/>
 	<key>com.apple.intelligentrouting.recommendationservice</key>
 	<true/>
+	<key>com.apple.linkd.registry</key>
+	<true/>
 	<key>com.apple.private.CallHistory.read-write</key>
 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>

 	<true/>
 	<key>com.apple.private.aps-connection-initiate</key>
 	<true/>
+	<key>com.apple.private.assets.accessible-asset-types</key>
+	<array>
+		<string>com.apple.MobileAsset.phoneNumberResolver</string>
+	</array>
 	<key>com.apple.private.attribution.implicitly-assumed-identity</key>
 	<dict>
 		<key>type</key>

 		<key>value</key>
 		<string>com.apple.FaceTime</string>
 	</dict>
+	<key>com.apple.private.communicationsfilter</key>
+	<true/>
 	<key>com.apple.private.contacts</key>
 	<true/>
 	<key>com.apple.private.corerecents</key>
 	<true/>
+	<key>com.apple.private.coreservices.canmaplsdatabase</key>
+	<true/>
 	<key>com.apple.private.icfcallserver</key>
 	<true/>
+	<key>com.apple.private.ids.idquery-cache</key>
+	<true/>
 	<key>com.apple.private.ids.messaging</key>
 	<array>
 		<string>com.apple.private.alloy.facetime.multi</string>

 	<array>
 		<string>com.apple.private.alloy.facetime.multi</string>
 	</array>
+	<key>com.apple.private.ids.phone-number-authentication</key>
+	<true/>
 	<key>com.apple.private.ids.registration</key>
 	<array>
 		<string>com.apple.private.alloy.facetime.multi</string>
 	</array>
+	<key>com.apple.private.ids.report-spam-message</key>
+	<true/>
 	<key>com.apple.private.ids.self-session</key>
 	<array>
 		<string>com.apple.private.alloy.facetime.multi</string>

 	</array>
 	<key>com.apple.private.imcore.imagent</key>
 	<true/>
+	<key>com.apple.private.imcore.imremoteurlconnection</key>
+	<true/>
+	<key>com.apple.private.imcore.spi.database-access</key>
+	<true/>
 	<key>com.apple.private.network.socket-delegate</key>
 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>

 	<array>
 		<string>com.apple.mobilephone</string>
 	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/Caches/com.apple.businessservicesd/</string>
+		<string>/Library/UserConfigurationProfiles/EffectiveUserSettings.plist</string>
+	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/CallHistoryDB/</string>

 		<string>com.apple.imagent.embedded.auth</string>
 		<string>com.apple.incoming-call-filter-server</string>
 		<string>com.apple.lsd.xpc</string>
+		<string>com.apple.linkd.registry</string>
+		<string>com.apple.businessservicesd</string>
+		<string>com.apple.identityservicesd.idquery.embedded.auth</string>
+		<string>com.apple.incoming-call-filter-server</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

 	<true/>
 	<key>com.apple.springboard.allowallcallurls</key>
 	<true/>
+	<key>com.apple.system.get-alert-tone</key>
+	<true/>
 	<key>com.apple.telephonyutilities.callservicesd</key>
 	<array>
 		<string>access-calls</string>

 		<string>access-call-history</string>
 		<string>modify-call-history</string>
 		<string>access-screen-calls</string>
+		<string>accessibility-interpreter</string>
 	</array>
 	<key>com.apple.wifi.manager-access</key>
 	<true/>

```
### searchtoold

> `/System/Library/PrivateFrameworks/OmniSearch.framework/searchtoold`

```diff

 	<true/>
 	<key>com.apple.coreduetd.allow</key>
 	<true/>
+	<key>com.apple.developer.healthkit</key>
+	<true/>
 	<key>com.apple.developer.homekit</key>
 	<true/>
 	<key>com.apple.diagnosticpipeline.request</key>
 	<true/>
+	<key>com.apple.duet.activityscheduler.allow</key>
+	<true/>
 	<key>com.apple.fileprovider.enumerate</key>
 	<true/>
+	<key>com.apple.fitnessintelligenced</key>
+	<true/>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
 	<key>com.apple.generativeexperiences.availabilityService</key>

 	<array>
 		<string>/System/Library/PrivateFrameworks/OmniSearch.framework</string>
 	</array>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.private.assets.accessible-asset-types</key>

 	<true/>
 	<key>com.apple.private.generativesearch.client.search</key>
 	<true/>
+	<key>com.apple.private.healthkit</key>
+	<true/>
+	<key>com.apple.private.healthkit.feature-availability.read</key>
+	<array>
+		<string>HealthAge</string>
+	</array>
+	<key>com.apple.private.healthkit.medication-doseEvent.read-write</key>
+	<true/>
+	<key>com.apple.private.healthkit.source.identities</key>
+	<array>
+		<string>com.apple.siri</string>
+	</array>
 	<key>com.apple.private.homekit</key>
 	<true/>
 	<key>com.apple.private.imcore.spi.database-access</key>

 				<string>TextUnderstandingDeliveryTracking</string>
 				<string>TextUnderstandingEvent</string>
 				<string>TextUnderstandingIdentificationDocument</string>
+				<string>SiriTranscript</string>
+				<string>SiriTranscriptConversation</string>
+			</array>
+		</dict>
+		<key>generativesearch</key>
+		<dict>
+			<key>Search</key>
+			<array>
+				<string>SiriTranscript</string>
+				<string>SiriTranscriptConversation</string>
 			</array>
 		</dict>
 	</dict>

 		<string>kTCCServiceWillow</string>
 		<string>kTCCServiceReminder</string>
 		<string>kTCCServiceMediaLibrary</string>
+		<string>kTCCServiceHealthKit</string>
 		<string>kTCCServiceSystemPolicyRemovableVolumes</string>
 		<string>kTCCServiceSystemPolicyNetworkVolumes</string>
 		<string>kTCCServiceSiriAccess</string>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.healthd.server</string>
+		<string>com.apple.fitnessintelligenced</string>
 		<string>com.apple.networkserviceproxy.fetch-token</string>
 		<string>com.apple.carousel.notificationservice</string>
 		<string>com.apple.Maps.xpc.connectionBroker.endpointRecorder</string>

 		<string>com.apple.mediaanalysisd.service.public</string>
 		<string>com.apple.searchd</string>
 		<string>com.apple.searchd.background</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.modelcatalog.catalog</string>
 		<string>com.apple.biome.access.user</string>

 		<string>com.apple.mediaanalysisd.service.public</string>
 		<string>com.apple.searchd</string>
 		<string>com.apple.searchd.background</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.contacts.account-caching</string>
 		<string>com.apple.biome.access.user</string>

 		<string>337</string>
 		<string>755</string>
 	</array>
+	<key>fairplay-client</key>
+	<string>511712240</string>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>appleaccount</string>

```
### amsondevicestoraged

> `/System/Library/PrivateFrameworks/OnDeviceStorage.framework/Support/amsondevicestoraged`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.amsondevicestoraged</string>
+	<key>aps-connection-initiate</key>
+	<true/>
+	<key>com.apple.authkit.client.internal</key>
+	<true/>
+	<key>com.apple.developer.icloud-container-identifiers</key>
+	<array>
+		<string>com.apple.applemediaservices.ondevicestorage</string>
+	</array>
+	<key>com.apple.developer.icloud-services</key>
+	<array>
+		<string>CloudKit</string>
+	</array>
 	<key>com.apple.duet.activityscheduler.allow</key>
 	<true/>
+	<key>com.apple.private.accounts.allaccounts</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
+	<key>com.apple.private.aps-connection-initiate</key>
+	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.icloud-account-access</key>
+	<true/>
 	<key>com.apple.private.jetpackassetd</key>
 	<true/>
 	<key>com.apple.private.jetpackassetd.system-client</key>

 		<string>/Library/HTTPStorages/com.apple.amsondevicestoraged/</string>
 		<string>/Library/HTTPStorages/amsondevicestoraged/</string>
 		<string>/Library/Logs/com.apple.StoreServices/HTTPArchives/</string>
+		<string>/Library/Caches/JetPackCache/</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.apsd</string>
+		<string>com.apple.cloudd</string>
 		<string>com.apple.fairplayd.versioned</string>
 		<string>com.apple.ctkd.token-client</string>
 		<string>com.apple.managedconfiguration.profiled</string>

 	</array>
 	<key>com.apple.security.exception.mach-register.global-name</key>
 	<array>
+		<string>com.apple.aps.amsondevicestoraged</string>
 		<string>com.apple.chrono.event-service.amsondevicestoraged</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
+		<string>com.apple.CloudKit</string>
 		<string>com.apple.servicesanalytics</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>

```
### passd

> `/System/Library/PrivateFrameworks/PassKitCore.framework/passd`

```diff

 	<true/>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
+	<key>com.apple.generativeexperiences.availabilityService</key>
+	<true/>
 	<key>com.apple.icloud.findmydeviced.access</key>
 	<true/>
 	<key>com.apple.idcredentials.biometrics</key>

 	</array>
 	<key>com.apple.security.attestation.access</key>
 	<true/>
+	<key>com.apple.security.exception.files.absolute-path.read-only</key>
+	<array>
+		<string>/private/var/db/eligibilityd/eligibility.plist</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.amsondevicestoraged.xpc</string>
 		<string>com.apple.photos.service</string>
 		<string>com.apple.visualintelligence.visual-action-prediction</string>
+		<string>com.apple.generativeexperiences.availabilityService</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
 		<string>com.apple.suggestions</string>
+		<string>kCFPreferencesAnyApplication</string>
+		<string>com.apple.gms.availability</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```

### 🆕 pebbleplayd

> `/System/Library/PrivateFrameworks/PebblePlayDaemon.framework/pebbleplayd`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.appprotectiond.read.access</key>
	<true/>
	<key>com.apple.avfoundation.allow-system-wide-context</key>
	<true/>
	<key>com.apple.avfoundation.allows-access-to-device-list</key>
	<true/>
	<key>com.apple.avfoundation.allows-set-output-device</key>
	<true/>
	<key>com.apple.developer.device-information.user-assigned-device-name</key>
	<true/>
	<key>com.apple.frontboard.launchapplications</key>
	<true/>
	<key>com.apple.linkd.registry</key>
	<true/>
	<key>com.apple.mediaremote.now-playing-read-access</key>
	<true/>
	<key>com.apple.private.MobileContainerManager.lookup</key>
	<dict>
		<key>appData</key>
		<true/>
	</dict>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.dmd.policy</key>
	<true/>
	<key>com.apple.private.mediaexperience.remoteDeviceControlByConversationApp.allow</key>
	<true/>
	<key>com.apple.private.mediaexperience.systemcontroller.allowappstoinitiateplayback</key>
	<true/>
	<key>com.apple.private.mobileinstall.allowedSPI</key>
	<array>
		<string>CreateSerializedPlaceholder</string>
	</array>
	<key>com.apple.runningboard.assertions.frontboard</key>
	<true/>
	<key>com.apple.runningboard.endowment-originator</key>
	<true/>
	<key>com.apple.runningboard.invalidateanyassertion</key>
	<true/>
	<key>com.apple.runningboard.launchprocess</key>
	<true/>
	<key>com.apple.runningboard.primitiveattribute</key>
	<true/>
	<key>com.apple.runningboard.targetidentities</key>
	<true/>
	<key>com.apple.runningboard.terminateprocess</key>
	<true/>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.mobile.installd</string>
		<string>com.apple.dmd.policy</string>
		<string>com.apple.lsd.xpc</string>
		<string>com.apple.linkd.registry</string>
		<string>com.apple.misagent</string>
		<string>com.apple.mobile.keybagd.UserManager.xpc</string>
		<string>com.apple.mobile.usermanagerd.xpc</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.newscore</string>
		<string>com.apple.newscore2</string>
	</array>
	<key>com.apple.security.network.server</key>
	<true/>
	<key>com.apple.security.ts.read-any-bundle</key>
	<true/>
</dict>
</plist>

```

### 🆕 PerceptionDiagnosticExtension

> `/System/Library/PrivateFrameworks/PerceptionDaemon.framework/PlugIns/PerceptionDiagnosticExtension.appex/PerceptionDiagnosticExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.DiagnosticExtensions.extension</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
</dict>
</plist>

```
### PersonalizedSensingService

> `/System/Library/PrivateFrameworks/PersonalizedSensing.framework/XPCServices/PersonalizedSensingService.xpc/PersonalizedSensingService`

```diff

 					<key>mode</key>
 					<string>read-write</string>
 				</dict>
+				<key>SensedUserContext.EventEnriched</key>
+				<dict>
+					<key>mode</key>
+					<string>read-write</string>
+				</dict>
 				<key>SensedUserContext.Pattern</key>
 				<dict>
 					<key>mode</key>

 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/Caches/com.apple.momentsd/</string>

```
### photoanalysisd

> `/System/Library/PrivateFrameworks/PhotoAnalysis.framework/Support/photoanalysisd`

```diff

 		<string>com.apple.UnifiedAssetFramework</string>
 		<string>com.apple.modelcatalog.ajax</string>
 		<string>com.apple.mobileslideshow</string>
+		<string>com.apple.ambient</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### PhotosDiagnostics

> `/System/Library/PrivateFrameworks/PhotoLibraryServices.framework/PlugIns/PhotosDiagnostics.appex/PhotosDiagnostics`

```diff

 	<true/>
 	<key>com.apple.private.photos.service.sbextensions</key>
 	<true/>
+	<key>com.apple.private.tcc.allow</key>
+	<array>
+		<string>kTCCServicePhotos</string>
+	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/Logs/CrashReporter/DiagnosticLogs/photos/</string>

 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.Photos.CPLDiagnose</string>
+		<string>com.apple.photos.service</string>
 	</array>
 	<key>com.apple.security.system-groups</key>
 	<array>

```
### PerfPowerServicesSignpostService

> `/System/Library/PrivateFrameworks/PowerlogCore.framework/XPCServices/PerfPowerServicesSignpostService.xpc/PerfPowerServicesSignpostService`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.PerfPowerServicesSignpostService</string>
+	<key>com.apple.PerfPowerServices.data-donation</key>
+	<true/>
 	<key>com.apple.application-identifier</key>
 	<string>com.apple.PerfPowerServicesSignpostService</string>
 	<key>com.apple.developer.icloud-container-environment</key>

 	<array>
 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.biome.access.system</string>
+		<string>com.apple.powerlog.plxpclogger.xpc</string>
+		<string>com.apple.powerlogHelperd.XPCService.xpc</string>
+		<string>com.apple.PerfPowerTelemetryClientRegistrationService</string>
 	</array>
 	<key>com.apple.security.system-groups</key>
 	<array>

```
### privacyaccountingd

> `/System/Library/PrivateFrameworks/PrivacyAccounting.framework/Versions/A/Resources/privacyaccountingd`

```diff

 	<string>com.apple.privacyaccountingd</string>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.eligibilityd.bringUpDaemon</key>
+	<true/>
 	<key>com.apple.private.security.storage.PrivacyAccounting</key>
 	<true/>
 	<key>com.apple.private.tcc.manager.get-identity-for-credential</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.eligibilityd</string>
 		<string>com.apple.usernotifications.usernotificationservice</string>
 		<string>com.apple.biome.compute.source</string>
 		<string>com.apple.lsd.xpc</string>

```
### privatecloudcomputed

> `/System/Library/PrivateFrameworks/PrivateCloudCompute.framework/privatecloudcomputed.app/privatecloudcomputed`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.privatecloudcomputed</string>
+	<key>com.apple.accounts.appleaccount.fullaccess</key>
+	<true/>
 	<key>com.apple.duet.activityscheduler.allow</key>
 	<true/>
+	<key>com.apple.private.accounts.allaccounts</key>
+	<true/>
 	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>
 	<true/>
 	<key>com.apple.private.biome.read-write</key>

 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.SBUserNotification</string>
+		<string>com.apple.ind.cloudfeatures</string>
+	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.CloudSubscriptionFeatures.cache</string>
 	</array>
 	<key>com.apple.springboard.CFUserNotification</key>
 	<true/>

```
### RemindersNotificationContentExtension

> `/System/Library/PrivateFrameworks/ReminderKit.framework/PlugIns/RemindersNotificationContentExtension.appex/RemindersNotificationContentExtension`

```diff

 	<true/>
 	<key>com.apple.private.coreservices.canopenactivity</key>
 	<true/>
+	<key>com.apple.private.remindd</key>
+	<array>
+		<string>store</string>
+	</array>
 	<key>com.apple.security.application-groups</key>
 	<array>
 		<string>group.com.apple.reminders</string>

```
### com.apple.ReminderKitUI.ReminderCreationViewService

> `/System/Library/PrivateFrameworks/ReminderKitUI.framework/PlugIns/com.apple.ReminderKitUI.ReminderCreationViewService.appex/com.apple.ReminderKitUI.ReminderCreationViewService`

```diff

 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.remindd</key>
+	<array>
+		<string>store</string>
+	</array>
 	<key>com.apple.private.security.container-required</key>
 	<true/>
 	<key>com.apple.private.suggestions.contacts</key>

```
### RemoteManagementAgent

> `/System/Library/PrivateFrameworks/RemoteManagement.framework/RemoteManagementAgent`

```diff

 	<true/>
 	<key>com.apple.managedconfiguration.mdmd-access</key>
 	<true/>
+	<key>com.apple.managedconfiguration.mdmuserd-access</key>
+	<true/>
 	<key>com.apple.managedconfiguration.profiled-access</key>
 	<true/>
 	<key>com.apple.managedconfiguration.profiled.set</key>

 		<string>com.apple.apsd</string>
 		<string>com.apple.ctkd.token-client</string>
 		<string>com.apple.managedconfiguration.mdmdservice</string>
+		<string>com.apple.managedconfiguration.mdmuserdservice</string>
 		<string>com.apple.managedconfiguration.profiled</string>
 		<string>com.apple.managedconfiguration.teslad</string>
 		<string>com.apple.mobile.keybagd.xpc</string>

```
### AccountSubscriber

> `/System/Library/PrivateFrameworks/RemoteManagement.framework/XPCServices/AccountSubscriber.xpc/AccountSubscriber`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.remotemanagement.AccountSubscriber</string>
+	<key>com.apple.managedconfiguration.profiled.configurationprofiles</key>
+	<array>
+		<string>AccountTakeover</string>
+	</array>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
 	<key>com.apple.private.personas.propagate</key>

 	<key>com.apple.security.application-groups</key>
 	<array>
 		<string>com.apple.MailPersonaStorage</string>
+		<string>group.com.apple.calendar</string>
+		<string>group.com.apple.mail</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>

 		<string>com.apple.accountsd.accountmanager</string>
 		<string>com.apple.calaccessd</string>
 		<string>com.apple.contactsd</string>
+		<string>com.apple.managedconfiguration.profiled</string>
 		<string>com.apple.mobile.keybagd.UserManager.xpc</string>
 		<string>com.apple.mobile.keybagd.xpc</string>
 		<string>com.apple.mobile.usermanagerd.xpc</string>

```
### ManagedStatusSubscriber

> `/System/Library/PrivateFrameworks/RemoteManagement.framework/XPCServices/ManagedStatusSubscriber.xpc/ManagedStatusSubscriber`

```diff

 		<string>UniqueChipID</string>
 		<string>UniqueDeviceID</string>
 	</array>
+	<key>com.apple.private.accounts.allaccounts</key>
+	<true/>
 	<key>com.apple.private.enhancedloggingd.client</key>
 	<true/>
+	<key>com.apple.private.iokit.battery-shipping-charge-limit</key>
+	<true/>
+	<key>com.apple.private.mobilerepair.shipmode</key>
+	<true/>
 	<key>com.apple.private.mobilerepair.xpc</key>
 	<true/>
 	<key>com.apple.private.remotemanagement.subscriber</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.accountsd.accountmanager</string>
 		<string>com.apple.enhancedloggingd.xpc</string>
+		<string>com.apple.iokit.powerdxpc</string>
 		<string>com.apple.managedconfiguration.mdmdservice</string>
 		<string>com.apple.managedconfiguration.mdmuserdservice</string>
+		<string>com.apple.mobile.keybagd.UserManager.xpc</string>
+		<string>com.apple.mobile.keybagd.xpc</string>
+		<string>com.apple.mobilerepair.shipmode</string>
 		<string>com.apple.mobilerepaird</string>
 		<string>com.apple.remotemanagementd.store</string>
 		<string>com.apple.RemoteManagementAgent.store</string>

```
### STSXPCHelper

> `/System/Library/PrivateFrameworks/STSXPCHelperClient.framework/XPCServices/STSXPCHelper.xpc/STSXPCHelper`

```diff

 		<string>com.apple.wifip2pd</string>
 		<string>com.apple.private.corewifi-xpc</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.soft-mode</key>
+	<true/>
 	<key>com.apple.security.network.client</key>
 	<true/>
 	<key>com.apple.security.network.servier</key>

```
### ScreenTimeAgent

> `/System/Library/PrivateFrameworks/ScreenTimeCore.framework/ScreenTimeAgent`

```diff

 	<true/>
 	<key>com.apple.authkit.client.internal</key>
 	<true/>
+	<key>com.apple.authkit.client.private</key>
+	<true/>
+	<key>com.apple.authkit.deviceList</key>
+	<true/>
 	<key>com.apple.chronoservices</key>
 	<true/>
 	<key>com.apple.coreduetd.allow</key>

 	<key>com.apple.private.biome.read-only</key>
 	<array>
 		<string>App.InFocus</string>
+		<string>Demo.ScreenTime.AppUsage</string>
+		<string>Demo.ScreenTime.DisplayBacklight</string>
+		<string>Demo.ScreenTime.MediaUsage</string>
+		<string>Demo.ScreenTime.Notifications</string>
+		<string>Demo.ScreenTime.NowPlaying</string>
+		<string>Demo.ScreenTime.WebUsage</string>
 		<string>Device.Display.Backlight</string>
 		<string>Intelligence.Usage</string>
 		<string>Media.NowPlaying</string>

 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
 	<array>
+		<string>/Library/com.apple.FamilyControlsAgent/Authorizations.plist</string>
 		<string>/Library/com.apple.ManagedSettings/EffectiveSettings.plist</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>

```
### ScreenTimeSettingsDeviceActivityMonitorExtension

> `/System/Library/PrivateFrameworks/ScreenTimeSettingsFoundation.framework/PlugIns/ScreenTimeSettingsDeviceActivityMonitorExtension.appex/ScreenTimeSettingsDeviceActivityMonitorExtension`

```diff

 	<key>com.apple.private.usernotifications.bundle-identifiers</key>
 	<array>
 		<string>com.apple.ScreenTimeNotifications</string>
-		<string>com.apple.ScreenTimeSettingsBedtimeNotifications</string>
+		<string>com.apple.ScreenTimeSettingsDowntimeNotifications</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>

```
### ScreenTimeSettingsAgent

> `/System/Library/PrivateFrameworks/ScreenTimeSettingsFoundation.framework/ScreenTimeSettingsAgent`

```diff

 	<true/>
 	<key>com.apple.asktod</key>
 	<true/>
+	<key>com.apple.chronoservices</key>
+	<true/>
 	<key>com.apple.coreduetd.allow</key>
 	<true/>
 	<key>com.apple.coreduetd.context</key>

 	</array>
 	<key>com.apple.duet.activityscheduler.allow</key>
 	<true/>
+	<key>com.apple.family.ageRange</key>
+	<true/>
 	<key>com.apple.networkd.modify_settings</key>
 	<true/>
 	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>

 	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
+	<key>com.apple.private.appstorecomponents</key>
+	<true/>
 	<key>com.apple.private.appstored</key>
 	<array>
 		<string>AppStore</string>
 	</array>
 	<key>com.apple.private.biome.read-only</key>
 	<array>
+		<string>Demo.ScreenTime.AppUsage</string>
+		<string>Demo.ScreenTime.DisplayBacklight</string>
+		<string>Demo.ScreenTime.MediaUsage</string>
+		<string>Demo.ScreenTime.Notifications</string>
+		<string>Demo.ScreenTime.NowPlaying</string>
+		<string>Demo.ScreenTime.WebUsage</string>
 		<string>Device.Display.Backlight</string>
 		<string>Intelligence.Usage</string>
 		<string>Media.NowPlaying</string>

 	<true/>
 	<key>com.apple.private.settings-search-reindex</key>
 	<true/>
+	<key>com.apple.private.tcc.allow</key>
+	<array>
+		<string>kTCCServiceAddressBook</string>
+	</array>
 	<key>com.apple.private.usage-tracking</key>
 	<true/>
 	<key>com.apple.private.usernotifications.bundle-identifiers</key>

 	<array>
 		<string>/private/var/tmp/ScreenTimeDiagnostics/</string>
 	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/com.apple.FamilyControlsAgent/Authorizations.plist</string>
+	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/Application Support/com.apple.remotemanagementd/</string>

 	<array>
 		<string>com.apple.accountsd.accountmanager</string>
 		<string>com.apple.adid</string>
+		<string>com.apple.appstorecomponentsd.xpc</string>
 		<string>com.apple.appstored.xpc.request</string>
 		<string>com.apple.apsd</string>
 		<string>com.apple.biome.access.system</string>
 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.biome.PublicStreamAccessService</string>
+		<string>com.apple.chronoservices</string>
 		<string>com.apple.cksharingmanagementd</string>
 		<string>com.apple.cloudd</string>
 		<string>com.apple.fairplayd.versioned</string>
 		<string>com.apple.family.ageRange.xpc</string>
 		<string>com.apple.familycircle.agent</string>
 		<string>com.apple.FamilyControlsAgent.private</string>
+		<string>com.apple.frontboard.systemappservices</string>
 		<string>com.apple.iconservices</string>
 		<string>com.apple.ManagedSettingsAgent</string>
 		<string>com.apple.SettingsServices.SearchReindexService</string>

 	</array>
 	<key>com.apple.security.ts.tmpdir</key>
 	<string>com.apple.ScreenTimeSettingsAgent</string>
+	<key>com.apple.springboard.addApplicationIcon</key>
+	<true/>
+	<key>com.apple.springboard.lookupFolderPathForIcon</key>
+	<true/>
 	<key>com.apple.symptom_analytics.query</key>
 	<true/>
 	<key>com.apple.symptoms.NetworkOfInterest</key>

```
### searchd

> `/System/Library/PrivateFrameworks/Search.framework/searchd`

```diff

 		<string>kTCCServiceCalendar</string>
 		<string>kTCCServiceReminders</string>
 	</array>
-	<key>com.apple.private.tcc.manager.read.access</key>
+	<key>com.apple.private.tcc.events.subscriber</key>
+	<true/>
+	<key>com.apple.private.tcc.manager.access.read</key>
 	<array>
 		<string>kTCCServiceAll</string>
 	</array>

 		<string>com.apple.intelligenceplatform.EntityResolution</string>
 		<string>com.apple.intelligenceplatform.Knosis</string>
 		<string>com.apple.intelligenceplatform.View</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.linkd.extension</string>
 		<string>com.apple.linkd.mediator</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.linkd.transcript</string>
 		<string>com.apple.mobileasset.autoasset</string>
 		<string>com.apple.MobileAsset.SpotlightResources</string>
-		<string>com.apple.private.appintents.connection</string>
 		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 		<string>com.apple.symptom_diagnostics</string>
 		<string>com.apple.triald.namespace-management</string>

```
### SecureMessagingAgent

> `/System/Library/PrivateFrameworks/SecureMessaging.framework/SecureMessagingAgent`

```diff

 	<true/>
 	<key>com.apple.security.ts.tmpdir</key>
 	<string>com.apple.securemessagingagent</string>
+	<key>com.apple.symptom_diagnostics.report</key>
+	<true/>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>com.apple.securemessaging</string>

```
### fitcored

> `/System/Library/PrivateFrameworks/SeymourServices.framework/fitcored`

```diff

 	<true/>
 	<key>com.apple.private.security.daemon-container</key>
 	<true/>
+	<key>com.apple.private.servicesintelligence</key>
+	<true/>
 	<key>com.apple.private.seymour.xpc.appstore</key>
 	<true/>
 	<key>com.apple.private.seymour.xpc.asset</key>

 		<string>com.apple.Seymour.Asset.xpc</string>
 		<string>com.apple.Seymour.Health.xpc</string>
 		<string>com.apple.Seymour.AppStore.xpc</string>
+		<string>com.apple.servicesintelligence.xpc.fitness</string>
 		<string>com.apple.spaceattributiond</string>
 		<string>com.apple.AMPIDService</string>
 		<string>com.apple.apsd</string>

```
### SeymourMetricsService

> `/System/Library/PrivateFrameworks/SeymourServicesCore.framework/XPCServices/SeymourMetricsService.xpc/SeymourMetricsService`

```diff

 	<string>690470489</string>
 	<key>application-identifier</key>
 	<string>com.apple.Seymour.Metrics.xpc</string>
+	<key>com.apple.accounts.appleaccount.fullaccess</key>
+	<true/>
 	<key>com.apple.application-identifier</key>
 	<string>com.apple.Seymour.Metrics.xpc</string>
 	<key>com.apple.fitcore</key>

 	<array>
 		<string>Library/Caches/com.apple.AppleMediaServices</string>
 	</array>
+	<key>com.apple.private.accounts.allaccounts</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.runningboard.jetengine</key>

```
### AirDrop

> `/System/Library/PrivateFrameworks/Sharing.framework/PlugIns/AirDrop.appex/AirDrop`

```diff

 	<true/>
 	<key>com.apple.nfcd.hwmanager</key>
 	<true/>
+	<key>com.apple.private.airdrop.client</key>
+	<true/>
 	<key>com.apple.private.airdrop.discovery</key>
 	<true/>
 	<key>com.apple.private.airdrop.settings</key>

```
### siriappintentsd

> `/System/Library/PrivateFrameworks/SiriAppIntentsRuntime.framework/siriappintentsd`

```diff

 		<string>SessionResumptionEventBundle</string>
 		<string>SecurityValidationEvent</string>
 		<string>SecurityValidationProtoSecurityValidationEventPayload</string>
+		<string>SiriTrajectoryInstrumentationEvent</string>
 		<string>TokenGeneration.Inference.Requests</string>
 	</array>
 	<key>com.apple.private.corespotlight.skgupdater</key>

```
### siriinferenced

> `/System/Library/PrivateFrameworks/SiriInference.framework/Support/siriinferenced`

```diff

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.private.assets.accessible-asset-types</key>

 		<string>kTCCServiceWillow</string>
 		<string>kTCCServiceAddressBook</string>
 		<string>kTCCServiceCalendar</string>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
 	</array>
 	<key>com.apple.proactive.PersonalizationPortrait.NamedEntity.readWrite</key>
 	<true/>

 		<string>com.apple.intelligenceplatform.EntityResolution</string>
 		<string>com.apple.homed.xpc</string>
 		<string>com.apple.siri.analytics.assistant</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.extensionkitservice</string>
 		<string>com.apple.biome.PublicStreamAccessService</string>

 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.mobileasset.autoasset</string>
 		<string>com.apple.CallHistorySyncHelper</string>
+		<string>com.apple.tccd</string>
+		<string>com.apple.appprotectiond.read</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 		<string>com.apple.siri.homeAutomation</string>
 		<string>com.apple.assistant.backedup</string>
 		<string>com.apple.voicetrigger</string>
+		<string>com.apple.assistant.public</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

 		<string>com.apple.siri.uaf.subscription.service</string>
 		<string>com.apple.siri.analytics.assistant</string>
 		<string>com.apple.servicesanalytics.xpc</string>
+		<string>com.apple.tccd</string>
 	</array>
 	<key>com.apple.security.ts.geoservices</key>
 	<true/>

 	<array>
 		<string>755</string>
 		<string>910</string>
-		<string>351</string>
-		<string>1320</string>
+		<string>SIRI_VALUE_INFERENCE_CONTACT_RESOLUTION</string>
+		<string>SIRI_VALUE_INFERENCE_MESSAGES_SMART_APP_SELECTION</string>
 		<string>1321</string>
-		<string>1326</string>
-		<string>1327</string>
-		<string>1328</string>
+		<string>SIRI_VALUE_INFERENCE_MEGADOME_ECR</string>
+		<string>SIRI_VALUE_INFERENCE_SIRI_REMEMBERS</string>
+		<string>SIRI_VALUE_INFERENCE_PERVASIVE_ENTITY_RESOLUTION</string>
 		<string>1340</string>
 		<string>1341</string>
 		<string>1342</string>
 		<string>1343</string>
-		<string>1710</string>
+		<string>TV_SEARCH_APP_ORDERING_SIGNAL_COLLECTION</string>
 		<string>SIRI_VIDEO_APP_SELECTION_LP</string>
 	</array>
 	<key>platform-application</key>

```
### MusicAppSelectionPFLPlugin

> `/System/Library/PrivateFrameworks/SiriSignals.framework/PlugIns/MusicAppSelectionPFLPlugin.appex/MusicAppSelectionPFLPlugin`

```diff

 	</array>
 	<key>com.apple.trial.client</key>
 	<array>
-		<string>1329</string>
+		<string>SIRI_VALUE_INFERENCE_MUSIC_APP_SELECTION_PFL</string>
 	</array>
 </dict>
 </plist>

```
### SiriSuggestionsBookkeepingService

> `/System/Library/PrivateFrameworks/SiriSuggestionsSupport.framework/XPCServices/SiriSuggestionsBookkeepingService.xpc/SiriSuggestionsBookkeepingService`

```diff

 	<true/>
 	<key>com.apple.private.sqlite.sqlite-encryption</key>
 	<true/>
+	<key>com.apple.private.tcc.allow</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.rootless.storage.shortcuts</key>
 	<true/>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>

 		<string>com.apple.ak.auth.xpc</string>
 		<string>com.apple.accountsd.accountmanager</string>
 		<string>com.apple.mobileasset.autoasset</string>
+		<string>com.apple.tccd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
 		<string>com.apple.assistant.settings</string>
 		<string>com.apple.assistant.backedup</string>
 		<string>com.apple.suggestions</string>
+		<string>com.apple.assistant.public</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### SiriTTSTrainingAgent

> `/System/Library/PrivateFrameworks/SiriTTSTraining.framework/SiriTTSTrainingAgent`

```diff

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
-		<string>com.apple.siri.uaf.service</string>
-		<string>com.apple.siri.uaf.subscription.service</string>
 		<string>com.apple.audio.AudioComponentRegistrar</string>
-		<string>com.apple.mobileasset.autoasset</string>
 		<string>com.apple.duetactivityscheduler</string>
+		<string>com.apple.mobileasset.autoasset</string>
+		<string>com.apple.mobileassetd.v2</string>
+		<string>com.apple.siri.uaf.service</string>
+		<string>com.apple.siri.uaf.subscription.service</string>
+		<string>com.apple.symptom_diagnostics</string>
+		<string>com.apple.system.opendirectoryd.api</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### sleepd

> `/System/Library/PrivateFrameworks/SleepDaemon.framework/sleepd`

```diff

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/containers/Shared/SystemGroup/systemgroup.com.apple.configurationprofiles/Library/ConfigurationProfiles/UserSettings.plist</string>
+		<string>/private/var/db/com.apple.countryd/</string>
 		<string>/private/var/mobile/Library/UserConfigurationProfiles/EffectiveUserSettings.plist</string>
 		<string>/private/var/mobile/Library/UserConfigurationProfiles/Truth.plist</string>
 	</array>

```
### spaceattributiond

> `/System/Library/PrivateFrameworks/SpaceAttribution.framework/spaceattributiond`

```diff

 	<true/>
 	<key>com.apple.accounts.appleaccount.fullaccess</key>
 	<true/>
+	<key>com.apple.apfs.itod.internal</key>
+	<true/>
 	<key>com.apple.apfs.spec_telemetry</key>
 	<true/>
 	<key>com.apple.duet.activityscheduler.allow</key>

 	<true/>
 	<key>com.apple.private.security.storage.FileProvider</key>
 	<true/>
+	<key>com.apple.private.vfs.unmunged-access-time</key>
+	<true/>
 	<key>com.apple.rootless.datavault.metadata</key>
 	<true/>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>

 		<string>com.apple.springboard.backgroundappservices</string>
 		<string>com.apple.duetactivityscheduler</string>
 		<string>com.apple.softwareupdateservicesd</string>
+		<string>com.apple.coremedia.figvirtualcapturecard.xpc</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### stickersd

> `/System/Library/PrivateFrameworks/Stickers.framework/Support/stickersd`

```diff

 		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_GenerativeModels/</string>
 		<string>/System/Library/PreinstalledAssetsV2/RequiredByOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
 		<string>/private/var/mobile/Library/com.apple.modelcatalog/sideload/</string>
+		<string>/private/var/db/assetsubscriptiond/</string>
 	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-write</key>
 	<array>

 		<string>com.apple.stickers.api</string>
 		<string>com.apple.modelcatalog.catalog</string>
 		<string>com.apple.siri.uaf.service</string>
+		<string>com.apple.siri.uaf.subscription.service</string>
 		<string>com.apple.mobileasset.autoasset</string>
 		<string>com.apple.mobileassetd.v2</string>
 		<string>com.apple.modelmanager</string>

```
### com.apple.StreamingUnzipService.privileged

> `/System/Library/PrivateFrameworks/StreamingZip.framework/XPCServices/com.apple.StreamingUnzipService.privileged.xpc/com.apple.StreamingUnzipService.privileged`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>com.apple.private.quarantine.control</key>
+	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>StreamingUnzipService</string>
 	<key>com.apple.private.vfs.entitled-reserve-access</key>

```
### com.apple.StreamingUnzipService

> `/System/Library/PrivateFrameworks/StreamingZip.framework/XPCServices/com.apple.StreamingUnzipService.xpc/com.apple.StreamingUnzipService`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>com.apple.private.quarantine.control</key>
+	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>StreamingUnzipService</string>
 	<key>com.apple.private.vfs.entitled-reserve-access</key>

```
### imageplaygroundd

> `/System/Library/PrivateFrameworks/SuggestedImage.framework/Support/imageplaygroundd`

```diff

 		<string>photos.person</string>
 		<string>photos.face</string>
 	</array>
+	<key>com.apple.private.biome.client-identifier</key>
+	<string>com.apple.imageplaygroundd</string>
+	<key>com.apple.private.biome.read-only</key>
+	<array>
+		<string>Photos.Delete</string>
+	</array>
 	<key>com.apple.private.biome.read-write</key>
 	<array>
 		<string>GenerativeModels.GenerativeFunctions.Instrumentation</string>
 	</array>
 	<key>com.apple.private.ciphermld.allow</key>
 	<true/>
+	<key>com.apple.private.intelligenceplatform.client-identifier</key>
+	<string>com.apple.imageplaygroundd</string>
+	<key>com.apple.private.intelligenceplatform.use-cases</key>
+	<dict>
+		<key>com.apple.imageplaygroundd.PhotosDelete.reader</key>
+		<dict>
+			<key>Streams</key>
+			<dict>
+				<key>Photos.Delete</key>
+				<dict>
+					<key>mode</key>
+					<string>read-write</string>
+				</dict>
+			</dict>
+		</dict>
+	</dict>
 	<key>com.apple.private.intelligenceplatform.views.read-only</key>
 	<array>
 		<string>visualIdentifier</string>

 		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.duetactivityscheduler</string>
-		<string>com.apple.biome.access.user</string>
+		<string>com.apple.biome.compute.publisher.service.user</string>
 		<string>com.apple.generativeexperiences.generativeexperiencessession</string>
 		<string>com.apple.posterboardservices.dataModel</string>
 		<string>com.apple.ciphermld</string>

 		<string>IOSurfaceAcceleratorClient</string>
 		<string>IOSurfaceRootUserClient</string>
 	</array>
+	<key>com.apple.security.ts.mobile-keybag-access</key>
+	<true/>
+	<key>com.apple.springboard.fetchDisplayConfigs</key>
+	<true/>
+	<key>com.apple.springboard.wallpaper.display-configuration</key>
+	<true/>
 </dict>
 </plist>
 

```
### tccd

> `/System/Library/PrivateFrameworks/TCC.framework/Support/tccd`

```diff

 	<key>com.apple.private.healthkit.authorization_manager</key>
 	<array>
 		<string>reset</string>
+		<string>read</string>
 	</array>
+	<key>com.apple.private.healthkit.data-access-report</key>
+	<true/>
 	<key>com.apple.private.ids.messaging</key>
 	<array>
 		<string>com.apple.private.alloy.tccd.sync</string>

 	<true/>
 	<key>com.apple.springboard.remote-alert</key>
 	<true/>
+	<key>com.apple.surfboard.CFUserNotification</key>
+	<true/>
 	<key>com.apple.tcc.remote-authorization-service</key>
 	<true/>
 </dict>

```
### callservicesd

> `/System/Library/PrivateFrameworks/TelephonyUtilities.framework/callservicesd`

```diff

 	<array>
 		<string>read</string>
 	</array>
+	<key>com.apple.conversation-accessibility.required-host-entitlement</key>
+	<true/>
 	<key>com.apple.conversation-recording.required-host-entitlement</key>
 	<true/>
 	<key>com.apple.coreaudio.private.HasMicrophoneInjectionAccess</key>

 	<true/>
 	<key>com.apple.coretelephony.Calls.allow</key>
 	<true/>
+	<key>com.apple.developer.conversation-accessibility</key>
+	<true/>
 	<key>com.apple.developer.group-session</key>
 	<true/>
 	<key>com.apple.developer.hardened-process</key>
 	<true/>
 	<key>com.apple.developer.hardened-process.hardened-heap</key>
 	<true/>
-	<key>com.apple.developer.icloud-container-identifiers</key>
-	<array>
-		<string>com.apple.facetime</string>
-	</array>
-	<key>com.apple.developer.icloud-services</key>
-	<array>
-		<string>CloudDocuments</string>
-	</array>
+	<key>com.apple.developer.homekit</key>
+	<true/>
 	<key>com.apple.developer.notificationcenter-identifiers</key>
 	<array>
 		<string>com.apple.facetime</string>
 		<string>com.apple.Photos</string>
 	</array>
-	<key>com.apple.developer.ubiquity-container-identifiers</key>
-	<array>
-		<string>com.apple.facetime</string>
-	</array>
 	<key>com.apple.duet.expertcenter.consumer</key>
 	<true/>
 	<key>com.apple.facetimed</key>

 	<true/>
 	<key>com.apple.generativeexperiences.summarization</key>
 	<true/>
+	<key>com.apple.homekit.private-spi-access</key>
+	<true/>
 	<key>com.apple.imagent</key>
 	<true/>
 	<key>com.apple.imagent.av</key>

 	<true/>
 	<key>com.apple.private.carkit.dnd</key>
 	<true/>
-	<key>com.apple.private.clouddocs.auto-accept-share</key>
-	<true/>
-	<key>com.apple.private.clouddocs.sharing.private-interface</key>
-	<true/>
 	<key>com.apple.private.contacts</key>
 	<true/>
 	<key>com.apple.private.contactsui</key>

 	<true/>
 	<key>com.apple.private.corespotlight.search.internal</key>
 	<true/>
+	<key>com.apple.private.device-configuration.effective-configuration-ids.read</key>
+	<array/>
 	<key>com.apple.private.dmd.emergency-mode</key>
 	<true/>
 	<key>com.apple.private.dmd.policy</key>

 	<true/>
 	<key>com.apple.private.hid.client.event-monitor</key>
 	<true/>
+	<key>com.apple.private.homekit</key>
+	<true/>
 	<key>com.apple.private.icfcallserver</key>
 	<true/>
 	<key>com.apple.private.ids.firewall</key>

 	<array>
 		<string>com.apple.private.alloy.dropin.communication</string>
 		<string>com.apple.private.alloy.facetime.multi</string>
-		<string>com.apple.private.alloy.gftaastest.communication</string>
 		<string>com.apple.private.alloy.facetime.video</string>
 		<string>com.apple.private.alloy.facetime.lp</string>
 		<string>com.apple.private.alloy.phonecontinuity</string>

 	<array>
 		<string>com.apple.private.alloy.dropin.communication</string>
 		<string>com.apple.private.alloy.facetime.multi</string>
-		<string>com.apple.private.alloy.gftaastest.communication</string>
 		<string>com.apple.private.alloy.facetime.video</string>
 		<string>com.apple.private.alloy.facetime.lp</string>
 		<string>com.apple.private.alloy.phonecontinuity</string>

 	<array>
 		<string>com.apple.private.alloy.dropin.communication</string>
 		<string>com.apple.private.alloy.facetime.multi</string>
-		<string>com.apple.private.alloy.gftaastest.communication</string>
 		<string>com.apple.private.alloy.facetime.sync</string>
 	</array>
 	<key>com.apple.private.ids.remoteurlconnection</key>

 	<array>
 		<string>com.apple.private.alloy.dropin.communication</string>
 		<string>com.apple.private.alloy.facetime.multi</string>
-		<string>com.apple.private.alloy.gftaastest.communication</string>
 		<string>com.apple.private.alloy.phonecontinuity</string>
 		<string>com.apple.private.alloy.phonecontinuity.ping</string>
 		<string>com.apple.private.alloy.facetime.video</string>

 	<array>
 		<string>com.apple.private.alloy.dropin.communication</string>
 		<string>com.apple.private.alloy.facetime.multi</string>
-		<string>com.apple.private.alloy.gftaastest.communication</string>
 		<string>com.apple.private.alloy.phonecontinuity</string>
 		<string>com.apple.private.alloy.phonecontinuity.ping</string>
 		<string>com.apple.private.alloy.facetime.video</string>

 	<array>
 		<string>com.apple.private.alloy.dropin.communication</string>
 		<string>com.apple.private.alloy.facetime.multi</string>
-		<string>com.apple.private.alloy.gftaastest.communication</string>
 		<string>com.apple.private.alloy.phonecontinuity</string>
 		<string>com.apple.private.alloy.phonecontinuity.ping</string>
 		<string>com.apple.private.alloy.facetime.video</string>

 	<array>
 		<string>com.apple.default-app.phone</string>
 	</array>
-	<key>com.apple.private.librarian.container-proxy</key>
-	<true/>
 	<key>com.apple.private.lockdown.finegrained-get</key>
 	<array>
 		<string>NULL/ActivationState</string>

 	<true/>
 	<key>com.apple.private.mediaexperience.clearmutestatecache.allow</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.mediaexperience.silentmodenotifications.allow</key>
 	<true/>
 	<key>com.apple.private.mediasafetynet.exception.callbanner</key>

 	<true/>
 	<key>com.apple.private.security.storage.Messages</key>
 	<true/>
-	<key>com.apple.private.security.storage.MobileDocuments</key>
-	<true/>
 	<key>com.apple.private.security.storage.Voicemail</key>
 	<true/>
 	<key>com.apple.private.security.storage.os_eligibility.readonly</key>

 		<string>kTCCServiceWillow</string>
 		<string>kTCCServiceMicrophoneInjection</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.tcc.manager.check-by-audit-token</key>
 	<array>
 		<string>kTCCServiceBluetoothAlways</string>

 	</array>
 	<key>com.apple.runningboard.assertions.callservicesd</key>
 	<true/>
+	<key>com.apple.runningboard.launchprocess</key>
+	<true/>
 	<key>com.apple.runningboard.process-state</key>
 	<true/>
 	<key>com.apple.security.application-groups</key>

 		<string>com.apple.callintelligenced.callassistant</string>
 		<string>com.apple.financed.service.financestore</string>
 		<string>com.apple.ScreenTimeSettingsAgent.private</string>
+		<string>com.apple.homed.xpc</string>
+		<string>com.apple.DeviceConfigurationAgent.consumer.async</string>
+		<string>com.apple.DeviceConfigurationAgent.publisher</string>
+	</array>
+	<key>com.apple.security.exception.mach-lookup.xpc-service-name</key>
+	<array>
+		<string>com.apple.extensionkitservice</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### VoiceBankingDiagnostics

> `/System/Library/PrivateFrameworks/TextToSpeechVoiceBankingSupport.framework/PlugIns/VoiceBankingDiagnostics.appex/VoiceBankingDiagnostics`

```diff

 		<string>com.apple.accessibility.livespeech</string>
 		<string>com.apple.accessibility.voicebanking</string>
 	</array>
+	<key>com.apple.voicebanking.services</key>
+	<true/>
 </dict>
 </plist>
 

```
### voicebankingd

> `/System/Library/PrivateFrameworks/TextToSpeechVoiceBankingSupport.framework/Support/voicebankingd`

```diff

 	<true/>
 	<key>com.apple.SystemConfiguration.SCDynamicStore-read-access</key>
 	<true/>
+	<key>com.apple.accessibility.AccessibilityPersonalVoiceAllowSynthesisWhileLocked</key>
+	<true/>
 	<key>com.apple.accessibility.AccessibilityPersonalVoiceUsageOverride</key>
 	<true/>
 	<key>com.apple.accessibility.axassets</key>

```
### UsageTrackingAgent

> `/System/Library/PrivateFrameworks/UsageTracking.framework/UsageTrackingAgent`

```diff

 	<array>
 		<string>App.MediaUsage</string>
 		<string>App.WebUsage</string>
+		<string>Demo.ScreenTime.AppUsage</string>
+		<string>Demo.ScreenTime.DisplayBacklight</string>
+		<string>Demo.ScreenTime.MediaUsage</string>
+		<string>Demo.ScreenTime.Notifications</string>
+		<string>Demo.ScreenTime.NowPlaying</string>
+		<string>Demo.ScreenTime.WebUsage</string>
 		<string>Device.Display.Backlight</string>
 		<string>Intelligence.Usage</string>
 		<string>Media.NowPlaying</string>

 			<array>
 				<string>App.MediaUsage</string>
 				<string>App.WebUsage</string>
+				<string>Demo.ScreenTime.AppUsage</string>
+				<string>Demo.ScreenTime.MediaUsage</string>
+				<string>Demo.ScreenTime.NowPlaying</string>
+				<string>Demo.ScreenTime.WebUsage</string>
 				<string>Intelligence.Usage</string>
 				<string>Media.NowPlaying</string>
 				<string>ScreenTime.AppUsage</string>

```
### useractivityd

> `/System/Library/PrivateFrameworks/UserActivity.framework/Agents/useractivityd`

```diff

 		<string>com.apple.tccd</string>
 		<string>com.apple.tccd.system</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.soft-mode</key>
+	<true/>
 	<key>com.apple.security.temporary-exception.iokit-user-client-class</key>
 	<array>
 		<string>IOUserUserClient</string>

```
### visualintelligenced

> `/System/Library/PrivateFrameworks/VisualIntelligenceServices.framework/visualintelligenced`

```diff

 	<true/>
 	<key>com.apple.duet.activityscheduler.allow</key>
 	<true/>
+	<key>com.apple.feedbackd.remote-evaluation</key>
+	<true/>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
 	<key>com.apple.generativeexperiences.agentMediaStore</key>

```
### siriactionsd

> `/System/Library/PrivateFrameworks/VoiceShortcuts.framework/Support/siriactionsd`

```diff

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.appintents.update-app-shortcut-apps</key>

 		<string>Device.Power.BatteryLevel</string>
 		<string>Device.Power.LowPowerMode</string>
 		<string>Device.Power.PluggedIn</string>
+		<string>Device.ScreenLocked</string>
 		<string>Device.Wireless.AirplaneMode</string>
 		<string>Device.Wireless.Bluetooth</string>
 		<string>Device.Wireless.NFCTag</string>

 	</array>
 	<key>com.apple.private.ids.messaging</key>
 	<array>
+		<string>com.apple.private.alloy.contextsync</string>
+		<string>com.apple.private.alloy.contextsync.local</string>
 		<string>com.apple.private.alloy.shortcuts</string>
 		<string>com.apple.private.alloy.siri.voiceshortcuts</string>
 	</array>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>Device.ScreenLocked</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>Device.Wireless.AirplaneMode</key>
 				<dict>
 					<key>mode</key>

 	</array>
 	<key>com.apple.private.mobiletimerd</key>
 	<true/>
+	<key>com.apple.private.network.socket-delegate</key>
+	<true/>
 	<key>com.apple.private.proactiveagentplatform.group-identifier</key>
 	<string>com.apple.shortcuts</string>
 	<key>com.apple.private.sandbox.profile:embedded</key>

 	<true/>
 	<key>com.apple.private.userprofiles.read</key>
 	<true/>
+	<key>com.apple.privatecloudcompute.knownRateLimits</key>
+	<true/>
+	<key>com.apple.privatecloudcompute.usage</key>
+	<true/>
 	<key>com.apple.proactive.ActionPrediction.predictions</key>
 	<true/>
 	<key>com.apple.proactive.AppPrediction.predictions</key>

 		<string>com.apple.passd.library</string>
 		<string>com.apple.passd.payment</string>
 		<string>com.apple.private.corewifi-xpc</string>
+		<string>com.apple.privatecloudcompute</string>
 		<string>com.apple.proactiveagentplatform.orchestrator</string>
 		<string>com.apple.sessionservices</string>
 		<string>com.apple.shortcuts.view-service</string>

 		<string>com.apple.appleaccount</string>
 		<string>com.apple.generativesearch</string>
 		<string>com.apple.gms.availability</string>
+		<string>com.apple.homed</string>
 		<string>com.apple.mediaaccessibility</string>
 		<string>com.apple.modelcatalog.ajax</string>
 		<string>kCFPreferencesAnyApplication</string>

```
### webprivacyd

> `/System/Library/PrivateFrameworks/WebPrivacy.framework/webprivacyd`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>com.apple.private.imcore.imremoteurlconnection</key>
+	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>

 		<string>/Library/Caches/com.apple.WebPrivacy</string>
 		<string>/Library/Caches/com.apple.WebPrivacy/</string>
 	</array>
+	<key>com.apple.security.exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.duetactivityscheduler</string>
+	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.ids</string>
+		<string>com.apple.webprivacyd</string>
+	</array>
+	<key>com.apple.security.exception.shared-preference.read-write</key>
+	<array>
+		<string>com.apple.webkit.bag</string>
+	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>
 	<key>platform-application</key>

```
### matd

> `/System/Library/PrivateFrameworks/WelcomeKit.framework/matd`

```diff

 	</array>
 	<key>com.apple.private.imcore.imdpersistence.database-access</key>
 	<true/>
+	<key>com.apple.private.iokit.soc-limit</key>
+	<true/>
 	<key>com.apple.private.mobileinstall.allowedSPI</key>
 	<array>
 		<string>UninstallForLaunchServices</string>

 		<string>IOAccessoryManagerUserClient</string>
 		<string>IOUSBDeviceInterfaceUserClient</string>
 	</array>
+	<key>com.apple.voicememod.client</key>
+	<true/>
 	<key>com.apple.wifi.manager-access</key>
 	<true/>
 	<key>fairplay-client</key>

```
### ShortcutsIntents

> `/System/Library/PrivateFrameworks/WorkflowKit.framework/PlugIns/ShortcutsIntents.appex/ShortcutsIntents`

```diff

 	</array>
 	<key>com.apple.private.xpc.launchd.per-user-lookup</key>
 	<true/>
+	<key>com.apple.privatecloudcompute.knownRateLimits</key>
+	<true/>
+	<key>com.apple.privatecloudcompute.usage</key>
+	<true/>
 	<key>com.apple.rootless.storage.shortcuts</key>
 	<true/>
 	<key>com.apple.runningboard.assertions.shortcuts</key>

 		<string>com.apple.donotdisturb.service.non-launching</string>
 		<string>com.apple.familycircle.agent</string>
 		<string>com.apple.frontboard.systemappservices</string>
+		<string>com.apple.generativeexperiences.ExternalPartnerCredentialStorage</string>
 		<string>com.apple.generativeexperiences.ExternalProviderService</string>
 		<string>com.apple.generativeexperiences.ExternalProviderTCCManagingXPC</string>
 		<string>com.apple.generativeexperiences.availabilityService</string>

 		<string>com.apple.posterboardservices.services</string>
 		<string>com.apple.powerui.smartChargeManager</string>
 		<string>com.apple.private.corewifi-xpc</string>
+		<string>com.apple.privatecloudcompute</string>
 		<string>com.apple.remindd</string>
 		<string>com.apple.routined.registration</string>
 		<string>com.apple.safarifetcherd</string>

 	<true/>
 	<key>com.apple.springboard.flash-color</key>
 	<true/>
+	<key>com.apple.springboard.orientation-lock-service</key>
+	<true/>
 	<key>com.apple.springboard.statusbarstyleoverrides</key>
 	<true/>
 	<key>com.apple.telephonyutilities.callservicesd</key>

```
### BackgroundShortcutRunner

> `/System/Library/PrivateFrameworks/WorkflowKit.framework/XPCServices/BackgroundShortcutRunner.xpc/BackgroundShortcutRunner`

```diff

 		<string>com.apple.ShortcutsActions</string>
 		<string>com.apple.ShortcutsActions.ShortcutsTopHitsExtension</string>
 	</array>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extend-timeout-on-progress-updates</key>
 	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
+	<key>com.apple.private.appintents.host-managed-progress-ui</key>
+	<true/>
 	<key>com.apple.private.appintents.trusted-entity-identifier</key>
 	<true/>
 	<key>com.apple.private.applemediaservices</key>

 	<array>
 		<string>com.apple.private.alloy.shortcuts</string>
 	</array>
+	<key>com.apple.private.ind.client</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.client-identifier</key>
 	<string>com.apple.shortcuts</string>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>

 	</array>
 	<key>com.apple.private.xpc.launchd.per-user-lookup</key>
 	<true/>
+	<key>com.apple.privatecloudcompute.knownRateLimits</key>
+	<true/>
+	<key>com.apple.privatecloudcompute.usage</key>
+	<true/>
 	<key>com.apple.rootless.storage.shortcuts</key>
 	<true/>
 	<key>com.apple.runningboard.assertions.shortcuts</key>

 		<string>com.apple.extensionkitservice</string>
 		<string>com.apple.fairplayd.versioned</string>
 		<string>com.apple.familycircle.agent</string>
+		<string>com.apple.generativeexperiences.ExternalPartnerCredentialStorage</string>
 		<string>com.apple.generativeexperiences.ExternalProviderService</string>
 		<string>com.apple.generativeexperiences.ExternalProviderTCCManagingXPC</string>
 		<string>com.apple.generativeexperiences.availabilityService</string>
 		<string>com.apple.generativeexperiences.generativeexperiencessession</string>
 		<string>com.apple.generativesearch.server.search</string>
 		<string>com.apple.homed.xpc</string>
+		<string>com.apple.ind.xpc</string>
 		<string>com.apple.intelligenceflow.contextTool</string>
 		<string>com.apple.intelligenceplatform.EntityResolution</string>
 		<string>com.apple.intelligenceplatform.View</string>

 		<string>com.apple.powerlog.plxpclogger.xpc</string>
 		<string>com.apple.powerui.smartChargeManager</string>
 		<string>com.apple.private.corewifi.internal-xpc</string>
+		<string>com.apple.privatecloudcompute</string>
 		<string>com.apple.remindd</string>
 		<string>com.apple.routined.registration</string>
 		<string>com.apple.sessionservices</string>

 		<string>com.apple.CloudSubscriptionFeatures.optIn</string>
 		<string>com.apple.GenerativeFunctions.GenerativeFunctionsInstrumentation</string>
 		<string>com.apple.UnifiedAssetFramework</string>
+		<string>com.apple.cloud.quota</string>
 		<string>com.apple.generativesearch</string>
 		<string>com.apple.gms.availability</string>
 		<string>com.apple.modelcatalog.ajax</string>

 	<true/>
 	<key>com.apple.springboard.flash-color</key>
 	<true/>
+	<key>com.apple.springboard.orientation-lock-service</key>
+	<true/>
 	<key>com.apple.springboard.statusbarstyleoverrides</key>
 	<true/>
 	<key>com.apple.telephonyutilities.callservicesd</key>

```
### AddShortcutExtension

> `/System/Library/PrivateFrameworks/WorkflowUI.framework/PlugIns/AddShortcutExtension.appex/AddShortcutExtension`

```diff

 		<string>com.apple.ShortcutsActions</string>
 		<string>com.apple.ShortcutsActions.ShortcutsTopHitsExtension</string>
 	</array>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.cloudkit.setEnvironment</key>

 		<string>com.apple.donotdisturb.service.non-launching</string>
 		<string>com.apple.familycircle.agent</string>
 		<string>com.apple.feedbackd.centralized-feedback</string>
+		<string>com.apple.generativeexperiences.ExternalPartnerCredentialStorage</string>
 		<string>com.apple.generativeexperiences.ExternalProviderService</string>
 		<string>com.apple.generativeexperiences.ExternalProviderTCCManagingXPC</string>
 		<string>com.apple.homed.xpc</string>

```
### FocusConfigurationExtension

> `/System/Library/PrivateFrameworks/WorkflowUI.framework/PlugIns/FocusConfigurationExtension.appex/FocusConfigurationExtension`

```diff

 	<true/>
 	<key>com.apple.linkd.transcript.privileged</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>

```
### SystemActionConfigurationExtension

> `/System/Library/PrivateFrameworks/WorkflowUI.framework/PlugIns/SystemActionConfigurationExtension.appex/SystemActionConfigurationExtension`

```diff

 	<true/>
 	<key>com.apple.managedconfiguration.profiled-access</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.attribution.implicitly-assumed-identity</key>

 		<string>com.apple.calaccessd</string>
 		<string>com.apple.controlcenter.remoteservice</string>
 		<string>com.apple.coreduetd.knowledge</string>
+		<string>com.apple.generativeexperiences.ExternalPartnerCredentialStorage</string>
 		<string>com.apple.generativeexperiences.ExternalProviderService</string>
 		<string>com.apple.generativeexperiences.ExternalProviderTCCManagingXPC</string>
 		<string>com.apple.itunescloudd.xpc</string>

```
### WidgetConfigurationExtension

> `/System/Library/PrivateFrameworks/WorkflowUI.framework/PlugIns/WidgetConfigurationExtension.appex/WidgetConfigurationExtension`

```diff

 	<true/>
 	<key>com.apple.managedconfiguration.profiled-access</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.application-service-browse</key>

 		<string>com.apple.calaccessd</string>
 		<string>com.apple.controlcenter.remoteservice</string>
 		<string>com.apple.coreduetd.knowledge</string>
+		<string>com.apple.generativeexperiences.ExternalPartnerCredentialStorage</string>
 		<string>com.apple.generativeexperiences.ExternalProviderService</string>
 		<string>com.apple.generativeexperiences.ExternalProviderTCCManagingXPC</string>
 		<string>com.apple.itunescloudd.xpc</string>

```
### bird

> `/System/Library/PrivateFrameworks/iCloudDriveCore.framework/bird`

```diff

 	<true/>
 	<key>com.apple.private.foundation.fileprovideridentifier</key>
 	<string>com.apple.bird</string>
+	<key>com.apple.private.genstore.icd-fpfs-migration</key>
+	<true/>
 	<key>com.apple.private.iaaccounts</key>
 	<true/>
 	<key>com.apple.private.kernel.global-proc-info</key>

```
### ind

> `/System/Library/PrivateFrameworks/iCloudNotification.framework/ind`

```diff

 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
 		<string>com.apple.CloudSubscriptionFeatures</string>
+		<string>com.apple.assistant.public</string>
+		<string>com.apple.assistant.backedup</string>
 	</array>
 	<key>com.apple.security.ts.springboard-services</key>
 	<true/>

```
### icloudsubscriptionoptimizerd

> `/System/Library/PrivateFrameworks/iCloudSubscriptionOptimizerDaemon.framework/icloudsubscriptionoptimizerd/icloudsubscriptionoptimizerd`

```diff

 	<true/>
 	<key>com.apple.authkit.client.private</key>
 	<true/>
+	<key>com.apple.duet.activityscheduler.allow</key>
+	<true/>
+	<key>com.apple.icloudsubscriptionoptimizerd.xpc.client.entitlement.full-access</key>
+	<true/>
 	<key>com.apple.private.DistributedEvaluation.RecordAccess-com.apple.iCloudSubscriptionOptimizerCore.PFLPlugin</key>
 	<true/>
+	<key>com.apple.private.amsondevicestoraged</key>
+	<true/>
+	<key>com.apple.private.applemediaservices</key>
+	<true/>
 	<key>com.apple.private.assets.accessible-asset-types</key>
 	<array>
 		<string>com.apple.MobileAsset.SubscriptionOptimizerTimingModels</string>

 		<string>UserFocusComputedMode</string>
 		<string>iCloud.Subscription</string>
 	</array>
+	<key>com.apple.private.ciphermld.allow</key>
+	<true/>
 	<key>com.apple.private.ind.client</key>
 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>

 		<string>com.apple.siri-distributed-evaluation</string>
 		<string>com.apple.xpc.activity.unmanaged</string>
 		<string>com.apple.UsageTrackingAgent.private</string>
+		<string>com.apple.ciphermld</string>
+		<string>com.apple.xpc.amsaccountsd</string>
+		<string>com.apple.xpc.amsengagementd</string>
+		<string>com.apple.amsondevicestoraged.xpc</string>
 	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>

 	<true/>
 	<key>com.apple.security.ts.tmpdir</key>
 	<string>com.apple.icloudsubscriptionoptimizerd</string>
+	<key>fairplay-client</key>
+	<string>511712240</string>
 	<key>platform-application</key>
 	<true/>
 </dict>

```
### itunescloudd

> `/System/Library/PrivateFrameworks/iTunesCloud.framework/Support/itunescloudd`

```diff

 	<true/>
 	<key>com.apple.locationd.usage_oracle</key>
 	<true/>
+	<key>com.apple.mediaremote.output-device-passwords.read</key>
+	<true/>
 	<key>com.apple.nano.nanoregistry</key>
 	<true/>
 	<key>com.apple.networkd.set_source_application</key>

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.applemediaservices</key>

 		<string>com.apple.kvsd</string>
 		<string>com.apple.fpsd</string>
 		<string>com.apple.fairplayd</string>
+		<string>com.apple.linkd.application-service</string>
 	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>

```

### 🆕 AppleAccountRUIContent

> `/System/Library/RemoteUI/Plugins/AppleAccountRUIContent.bundle/AppleAccountRUIContent`

- No entitlements *(yet)*

### 🆕 HealthAppAccessSettings

> `/System/Library/Settings/HealthAppAccessSettings.settings/HealthAppAccessSettings`

- No entitlements *(yet)*

### 🆕 SuggestedActionsSettings

> `/System/Library/Settings/SuggestedActionsSettings.settings/SuggestedActionsSettings`

- No entitlements *(yet)*

### 🆕 AppStoreSnippetsUI

> `/System/Library/Snippets/UIPlugins/AppStoreSnippetsUI.bundle/AppStoreSnippetsUI`

- No entitlements *(yet)*

### 🆕 CrisisResourceUIPlugin

> `/System/Library/Snippets/UIPlugins/CrisisResourceUIPlugin.bundle/CrisisResourceUIPlugin`

- No entitlements *(yet)*

### 🆕 HealthUIPlugin

> `/System/Library/Snippets/UIPlugins/HealthUIPlugin.bundle/HealthUIPlugin`

- No entitlements *(yet)*

### 🆕 PodcastsSnippetsUI

> `/System/Library/Snippets/UIPlugins/PodcastsSnippetsUI.bundle/PodcastsSnippetsUI`

- No entitlements *(yet)*

### 🆕 AppUsageEventPlugin

> `/System/Library/UserEventPlugins/AppUsageEventPlugin.plugin/AppUsageEventPlugin`

- No entitlements *(yet)*

### 🆕 com.apple.ScreenTimeSettingsDowntimeNotifications

> `/System/Library/UserNotifications/Bundles/com.apple.ScreenTimeSettingsDowntimeNotifications.bundle/com.apple.ScreenTimeSettingsDowntimeNotifications`

- No entitlements *(yet)*
### AppStore

> `/private/var/staged_system_apps/AppStore.app/AppStore`

```diff

 	<true/>
 	<key>com.apple.private.screen-time-settings</key>
 	<true/>
+	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
+	<true/>
 	<key>com.apple.private.security.system-application</key>
 	<true/>
 	<key>com.apple.private.servicesintelligence</key>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/mobile/Library/Application Support/com.apple.ap.promotedcontentd/shared/all/ro/</string>
+		<string>/private/var/db/os_eligibility/eligibility.plist</string>
 	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-write</key>
 	<array>

 		<string>com.apple.aa.identity.xpc</string>
 		<string>com.apple.servicesintelligenced</string>
 		<string>com.apple.amsondevicestoraged.xpc</string>
+		<string>com.apple.feedbackd.centralized-feedback</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 		<string>AD_PLATFORMS_APPSTORE_SLP_INCREMENTALITYAPPSTORE</string>
 		<string>AD_PLATFORMS_APPSTORE_TT_INCREMENTALITYAPPSTORE</string>
 		<string>AD_PLATFORMS_APPSTORE_PP_INCREMENTALITYAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_SRP_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_SLP_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_TT_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
+		<string>AD_PLATFORMS_APPSTORE_PP_INCREMENTALITYEXPOSURELOGGINGAPPSTORE</string>
 	</array>
 	<key>fairplay-client</key>
 	<string>1699554724</string>

```
### AppleTV

> `/private/var/staged_system_apps/AppleTV.app/AppleTV`

```diff

 	</array>
 	<key>com.apple.runningboard.jetengine</key>
 	<true/>
+	<key>com.apple.runningboard.tv</key>
+	<true/>
 	<key>com.apple.security.application-groups</key>
 	<array>
 		<string>group.tvappservices.container</string>

```
### Books

> `/private/var/staged_system_apps/Books.app/Books`

```diff

 	<string>production</string>
 	<key>com.apple.developer.associated-domains</key>
 	<array/>
+	<key>com.apple.developer.background-tasks.continued-processing.inference</key>
+	<true/>
 	<key>com.apple.developer.carplay-audio</key>
 	<true/>
 	<key>com.apple.developer.declared-age-range</key>

 		<string>Discoverability.Signals</string>
 		<string>Discoverability.Usage</string>
 	</array>
+	<key>com.apple.private.biometrickit.allow-connect</key>
+	<true/>
 	<key>com.apple.private.biometrickit.allow-default</key>
 	<true/>
 	<key>com.apple.private.canGetAppLinkInfo</key>

 	<array>
 		<string>/Library/Logs/AirTraffic/airtraffic.log</string>
 		<string>/Library/Logs/MobileBackup/MobileBackup.log</string>
+		<string>/Library/Logs/AppAnalytics/</string>
 		<string>/Library/Preferences/com.apple.Preferences.plist</string>
 		<string>/Library/Caches/com.apple.AppleMediaServices/</string>
 		<string>/Media/iTunes_Control/Music/</string>

```
### Bridge

> `/private/var/staged_system_apps/Bridge.app/Bridge`

```diff

 	<true/>
 	<key>com.apple.accounts.facebook.defaultaccess</key>
 	<true/>
+	<key>com.apple.appconduit.remote-app-notifications.read</key>
+	<true/>
 	<key>com.apple.appleaccount.identity.read</key>
 	<true/>
 	<key>com.apple.appprotectiond.guard.access</key>

 	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
 	<key>com.apple.chrono.controls</key>
 	<true/>
 	<key>com.apple.chronoservices</key>

 	<true/>
 	<key>com.apple.contacts.private</key>
 	<true/>
+	<key>com.apple.conversation-intelligence.recap</key>
+	<true/>
 	<key>com.apple.coreaudio.CanRecordPastData</key>
 	<true/>
 	<key>com.apple.coreaudio.CanRecordWithoutSessionActivation</key>

 	<true/>
 	<key>com.apple.coremedia.allow-protected-content-playback</key>
 	<true/>
+	<key>com.apple.corespeech.uitrainingservice</key>
+	<true/>
 	<key>com.apple.corespotlight.privateindex.unsandboxed</key>
 	<true/>
 	<key>com.apple.dataaccess.dataaccessd.PersistentPush</key>
 	<string>com.apple.Bridge</string>
+	<key>com.apple.developer.avfoundation.multitasking-camera-access</key>
+	<true/>
 	<key>com.apple.developer.healthkit</key>
 	<true/>
 	<key>com.apple.developer.homekit</key>

 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.device-configuration.effective-configuration-ids.read</key>
+	<array>
+		<string>com.apple.AudioIntelligence</string>
+	</array>
 	<key>com.apple.private.donotdisturb.modeconfiguration.request.client-identifiers</key>
 	<array>
 		<string>com.apple.sleep.sleep-mode</string>

 	<array>
 		<string>com.apple.Health</string>
 		<string>com.apple.Passbook</string>
+		<string>com.apple.campo</string>
 	</array>
 	<key>com.apple.private.userprofiles.read-write</key>
 	<true/>

 		<string>com.apple.userprofiles</string>
 		<string>com.apple.corefollowup.agent</string>
 		<string>com.apple.siri.analytics.assistant</string>
+		<string>com.apple.conversation-intelligence.service</string>
+		<string>com.apple.EligibilityQuorum.com.apple.AudioIntelligence</string>
+		<string>com.apple.siri.location</string>
 		<string>com.apple.odi.legacySPIService</string>
 		<string>com.apple.siri.ssrvtuitrainingservice.xpc</string>
 	</array>

 		<string>com.apple.Sharing</string>
 		<string>com.apple.FitnessIntelligence</string>
 		<string>com.apple.CloudSubscriptionFeatures.optIn</string>
+		<string>com.apple.conversation-intelligence</string>
+		<string>com.apple.reverie</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
 		<string>com.apple.coreaudio</string>
-		<string>com.apple.itunesstored</string>
 		<string>com.apple.NanoRegistry</string>
 		<string>com.apple.mobiletimer</string>
 		<string>com.apple.Bridge</string>

 		<string>com.apple.iBooks</string>
 		<string>com.apple.accessibility.livespeech</string>
 		<string>com.apple.RelevancePlatform.ConsiderateVolume</string>
+		<string>com.apple.RelevancePlatform.AudioUnderstanding</string>
 		<string>com.apple.voicetrigger</string>
 		<string>com.apple.speakerrecognition</string>
 		<string>com.apple.siri.setup</string>
 		<string>com.apple.usernotificationskit</string>
 		<string>com.apple.assistant.backedup</string>
 		<string>com.apple.HeartRate.preferences</string>
+		<string>com.apple.audiointelligence.topic.selection</string>
 		<string>com.apple.NanoHomeScreen.SmartStackSuggestions</string>
 	</array>
 	<key>com.apple.security.exception.sysctl.read-only</key>

 	<true/>
 	<key>com.apple.seserviced.session.dck</key>
 	<true/>
+	<key>com.apple.seserviced.storage-management</key>
+	<true/>
 	<key>com.apple.seserviced.storage-management-presentation</key>
 	<true/>
 	<key>com.apple.siri.VoiceShortcuts.xpc</key>
 	<true/>
+	<key>com.apple.siri.location</key>
+	<true/>
 	<key>com.apple.softposreaderd.provision</key>
 	<true/>
 	<key>com.apple.softposreaderd.unifiedreader</key>

```
### Camera

> `/private/var/staged_system_apps/Camera.app/Camera`

```diff

 	<true/>
 	<key>com.apple.private.avfoundation.capture.deferred-photo-processor.allow</key>
 	<true/>
+	<key>com.apple.private.avfoundation.capture.query-module-sealed-state.allow</key>
+	<true/>
 	<key>com.apple.private.avfoundation.capture.visual-intelligence-camera-client</key>
 	<true/>
 	<key>com.apple.private.barcodesupport.allowNotifications</key>

 	</array>
 	<key>com.apple.private.managed-settings.effective-read</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.network.socket-delegate</key>
 	<true/>
 	<key>com.apple.private.network.system-token-fetch</key>

 		<string>kTCCServiceCalendar</string>
 		<string>kTCCServicePhotosAdd</string>
 		<string>kTCCServiceAddressBook</string>
+		<string>com.apple.private.avatar.store</string>
 	</array>
 	<key>com.apple.private.tcc.allow-or-regional-prompt.overridable</key>
 	<array>

```
### LockScreenCamera

> `/private/var/staged_system_apps/Camera.app/Extensions/LockScreenCamera.appex/LockScreenCamera`

```diff

 	</array>
 	<key>com.apple.private.managed-settings.effective-read</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.network.socket-delegate</key>
 	<true/>
 	<key>com.apple.private.network.system-token-fetch</key>

```
### Contacts

> `/private/var/staged_system_apps/Contacts.app/Contacts`

```diff

 	<true/>
 	<key>com.apple.private.screen-time</key>
 	<true/>
+	<key>com.apple.private.screen-time-settings</key>
+	<true/>
 	<key>com.apple.private.screentime-communication</key>
 	<true/>
 	<key>com.apple.private.security.container-required</key>

 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.biome.compute.source</string>
 		<string>com.apple.ScreenTimeAgent.communication</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 		<string>com.apple.appprotectiond.read</string>
+		<string>com.apple.familycircle.agent</string>
 		<string>com.apple.safetycheckd</string>
 		<string>com.apple.contacts.poster.api</string>
 		<string>com.apple.sharingd.pairedcontactmanager</string>

```
### FaceTime

> `/private/var/staged_system_apps/FaceTime.app/FaceTime`

```diff

 		<string>access-call-capabilities</string>
 		<string>modify-call-capabilities</string>
 		<string>translate-calls</string>
+		<string>accessibility-interpreter</string>
 	</array>
 	<key>com.apple.usersafety.service</key>
 	<array>

```
### Files

> `/private/var/staged_system_apps/Files.app/Files`

```diff

 	<string>com.apple.DocumentsApp</string>
 	<key>com.apple.excludes-extensions</key>
 	<true/>
+	<key>com.apple.filederivatives.derive</key>
+	<true/>
+	<key>com.apple.filederivatives.ocr</key>
+	<true/>
 	<key>com.apple.fileprovider.acl-read</key>
 	<true/>
 	<key>com.apple.fileprovider.acl-write</key>

 	<true/>
 	<key>com.apple.private.corespotlight.search.internal</key>
 	<true/>
+	<key>com.apple.private.desktopservices.ImageConversionService.XPC</key>
+	<true/>
 	<key>com.apple.private.diskarbitrationd.access</key>
 	<true/>
 	<key>com.apple.private.familycircle</key>

 		<string>com.apple.ProgressReporting</string>
 		<string>com.apple.FileProvider.ArchiveService</string>
 		<string>com.apple.desktopservices.ArchiveService</string>
+		<string>com.apple.desktopservices.ImageConversionService</string>
 		<string>com.apple.searchd</string>
 		<string>com.apple.FileProvider</string>
 		<string>com.apple.spotlight.userfs</string>

 		<string>com.apple.CoreServices.coreservicesd</string>
 		<string>com.apple.SmartNameSuggestionsService</string>
 		<string>com.apple.feedbackd.centralized-feedback</string>
+		<string>com.apple.FileDerivativeService</string>
+		<string>com.apple.FSEvents</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### FindMy

> `/private/var/staged_system_apps/FindMy.app/FindMy`

```diff

 		<string>applinks:find.apple.com</string>
 		<string>applinks:find.apple.com.cn</string>
 	</array>
+	<key>com.apple.developer.declared-age-range</key>
+	<true/>
 	<key>com.apple.developer.icloud-services</key>
 	<array>
 		<string>CloudKit</string>
 	</array>
+	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
+	<string>com.apple.findmy</string>
 	<key>com.apple.developer.usernotifications.time-sensitive</key>
 	<true/>
 	<key>com.apple.findmy.findingui</key>

 	<true/>
 	<key>com.apple.icloud.findmydeviced.localfindable</key>
 	<true/>
+	<key>com.apple.icloud.searchparty.beaconManager.deviceManageraccess</key>
+	<true/>
 	<key>com.apple.icloud.searchparty.ownersession.fmipitemaccess</key>
 	<true/>
 	<key>com.apple.icloud.searchpartyd.accessorydiscovery</key>

 	</array>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.ageRange</key>
+	<true/>
 	<key>com.apple.private.appstorecomponents</key>
 	<true/>
 	<key>com.apple.private.aps-connection-initiate</key>

```
### FindMyWidgetItems

> `/private/var/staged_system_apps/FindMy.app/PlugIns/FindMyWidgetItems.appex/FindMyWidgetItems`

```diff

 	</array>
 	<key>com.apple.security.app-sandbox</key>
 	<true/>
+	<key>com.apple.security.application-groups</key>
+	<array>
+		<string>group.com.apple.icloud.fm</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.chronoservices</string>

 		<string>com.apple.icloud.searchpartyd.beaconmanager.simplebeacon</string>
 		<string>com.apple.icloud.searchpartyd.beaconsharingservice</string>
 	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.findmy</string>
+	</array>
 	<key>com.apple.security.files.user-selected.read-only</key>
 	<true/>
 	<key>com.apple.security.personal-information.addressbook</key>

```
### FindMyWidgetPeople

> `/private/var/staged_system_apps/FindMy.app/PlugIns/FindMyWidgetPeople.appex/FindMyWidgetPeople`

```diff

 	</array>
 	<key>com.apple.security.app-sandbox</key>
 	<true/>
+	<key>com.apple.security.application-groups</key>
+	<array>
+		<string>group.com.apple.icloud.fm</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.chronoservices</string>

 		<string>com.apple.icloud.searchpartyd.beaconmanager.simplebeacon</string>
 		<string>com.apple.icloud.searchpartyd.beaconsharingservice</string>
 	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.findmy</string>
+	</array>
 	<key>com.apple.security.files.user-selected.read-only</key>
 	<true/>
 	<key>com.apple.security.personal-information.addressbook</key>

```
### Fitness

> `/private/var/staged_system_apps/Fitness.app/Fitness`

```diff

 	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
+	<key>com.apple.chrono.descriptorEnablement</key>
+	<array>
+		<string>com.apple.Fitness.FitnessWidget</string>
+	</array>
 	<key>com.apple.chrono.invalidate-timelines</key>
 	<true/>
+	<key>com.apple.chronoservices</key>
+	<true/>
 	<key>com.apple.companionappd.connect.allow</key>
 	<true/>
 	<key>com.apple.coreduetd.allow</key>

 	</array>
 	<key>com.apple.developer.siri</key>
 	<true/>
+	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
+	<string>INTERNAL.com.apple.Fitness</string>
 	<key>com.apple.fitcore</key>
 	<true/>
 	<key>com.apple.fitcore.session</key>

 	<true/>
 	<key>com.apple.private.corewifi</key>
 	<true/>
+	<key>com.apple.private.feedback.drafting</key>
+	<true/>
 	<key>com.apple.private.healthkit</key>
 	<true/>
 	<key>com.apple.private.healthkit.authorization_bypass</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.chronoservices</string>
 		<string>com.apple.aa.identity.xpc</string>
 		<string>com.apple.fitnessintelligenced</string>
 		<string>com.apple.frontboard.systemappservices</string>

 		<string>com.apple.siri.external_request</string>
 		<string>com.apple.sirittsd</string>
 		<string>com.apple.identityservicesd.embedded.auth</string>
+		<string>com.apple.feedbackd.centralized-feedback</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```

### 🆕 AppEditIn

> `/private/var/staged_system_apps/Freeform.app/Frameworks/AppEditIn.framework/AppEditIn`

- No entitlements *(yet)*
### Freeform

> `/private/var/staged_system_apps/Freeform.app/Freeform`

```diff

 	<array>
 		<string>L6VBL6N964.com.apple.freeform</string>
 		<string>CXZ9PY4T4T.group.com.analytics.shared.teams</string>
+		<string>CXZ9PY4T4T.com.apple.appsubscriptions.shared</string>
 	</array>
 	<key>platform-application</key>
 	<true/>

```
### Games

> `/private/var/staged_system_apps/Games.app/Games`

```diff

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.amsondevicestoraged</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.private.appstorecomponents</key>

 	<true/>
 	<key>com.apple.private.coreservices.canopenactivity</key>
 	<true/>
+	<key>com.apple.private.feedback.drafting</key>
+	<true/>
 	<key>com.apple.private.fpsd.client</key>
 	<true/>
 	<key>com.apple.private.game-center</key>

 	<true/>
 	<key>com.apple.private.security.system-application</key>
 	<true/>
+	<key>com.apple.private.servicesintelligence</key>
+	<true/>
 	<key>com.apple.private.storekit</key>
 	<array>
 		<string>AdvancedPurchase</string>

 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.ak.anisette.xpc</string>
+		<string>com.apple.amsondevicestoraged.xpc</string>
 		<string>com.apple.AppleMediaServicesUIDynamicService</string>
 		<string>com.apple.appstorecomponentsd.xpc</string>
 		<string>com.apple.appstored.xpc.jobmanager</string>

```
### Health

> `/private/var/staged_system_apps/Health.app/Health`

```diff

 	<true/>
 	<key>com.apple.developer.homekit</key>
 	<true/>
+	<key>com.apple.developer.in-app-payments</key>
+	<array>
+		<string>merchant.com.apple.health.quest.test</string>
+		<string>merchant.com.apple.health.quest</string>
+	</array>
 	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
 	<string>INTERNAL.com.apple.Health</string>
 	<key>com.apple.developer.usernotifications.critical-alerts</key>

 	<true/>
 	<key>com.apple.fitcore</key>
 	<true/>
+	<key>com.apple.fitnesscoachingd</key>
+	<true/>
 	<key>com.apple.fitnessintelligenced</key>
 	<true/>
 	<key>com.apple.frontboard.launchapplications</key>

 	<true/>
 	<key>com.apple.locationd.effective_bundle</key>
 	<true/>
+	<key>com.apple.locationd.place_inference</key>
+	<true/>
 	<key>com.apple.locationd.usage_oracle</key>
 	<true/>
 	<key>com.apple.managedconfiguration.profiled-access</key>

 	</array>
 	<key>com.apple.media.ringtones.read-only</key>
 	<true/>
+	<key>com.apple.mediaremote.set-playback-state</key>
+	<true/>
 	<key>com.apple.modelcatalog.full-access</key>
 	<true/>
 	<key>com.apple.modelmanager.inference</key>

 		<string>com.apple.MobileAsset.SharingDeviceAssets</string>
 		<string>com.apple.MobileAsset.AudiogramAssets</string>
 		<string>com.apple.MobileAsset.UAF.Siri.TextToSpeech</string>
+		<string>com.apple.MobileAsset.VideoIntelligence</string>
 	</array>
 	<key>com.apple.private.assets.change-daemon-config</key>
 	<true/>

 	<true/>
 	<key>com.apple.private.ind.client</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.silentmodenotifications.allow</key>
+	<true/>
 	<key>com.apple.private.octagon</key>
 	<true/>
 	<key>com.apple.private.security.container-required</key>

 		<string>/Applications/MobileTimer.app/</string>
 		<string>/private/var/containers/Shared/SystemGroup/systemgroup.com.apple.configurationprofiles/Library/ConfigurationProfiles/UserSettings.plist</string>
 		<string>/private/var/db/com.apple.countryd/</string>
+		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_VideoIntelligence/</string>
 		<string>/private/var/MobileAsset/</string>
 		<string>/private/var/db/assetsubscriptiond/UAFAssetSubscriptions.db</string>
 		<string>/private/var/db/os_eligibility/eligibility.plist</string>

 	<array>
 		<string>com.apple.CompanionLink</string>
 		<string>com.apple.fitnessintelligenced</string>
+		<string>com.apple.fitnesscoachingd</string>
 		<string>com.apple.healthcontentd</string>
 		<string>com.apple.heartratecoordinatord</string>
 		<string>com.apple.heartratecoordinatord.requestor</string>

 		<string>com.apple.chronoservices</string>
 		<string>com.apple.proactive.sleepSchedule</string>
 		<string>com.apple.health.records</string>
+		<string>com.apple.health.records.assembler</string>
 		<string>com.apple.avfaudio.devicetest.service</string>
 		<string>com.apple.bluetooth.xpc</string>
 		<string>com.apple.HearingModeService</string>

 		<string>com.apple.paired-unlock</string>
 		<string>com.apple.heartratecoordinatord.observer</string>
 		<string>com.apple.feedbackd.centralized-feedback</string>
+		<string>com.apple.modelcatalog.catalog</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 		<string>com.apple.coreaudio.device</string>
 		<string>com.apple.InCallService</string>
 		<string>com.apple.HealthKit.SensitiveLogsTemporaryEnablement</string>
+		<string>com.apple.nanolifestyle</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

 		<string>com.apple.private.HearingTestFramework</string>
 		<string>com.apple.private.health.blood-pressure-best-practices</string>
 		<string>com.apple.private.health.health-actions</string>
+		<string>com.apple.private.health.HealthReport</string>
 		<string>com.apple.MotionHealthAlgorithms</string>
 		<string>com.apple.private.health.surveys</string>
 	</array>

```
### HealthBalanceWidgetExtension

> `/private/var/staged_system_apps/Health.app/PlugIns/HealthBalanceWidgetExtension.appex/HealthBalanceWidgetExtension`

```diff

 	<array>
 		<string>com.apple.Health</string>
 	</array>
+	<key>com.apple.security.exception.files.absolute-path.read-only</key>
+	<array>
+		<string>/private/var/db/com.apple.countryd/</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.appconduitd.device-connection</string>

```
### HealthMentalHealthWidgetExtension

> `/private/var/staged_system_apps/Health.app/PlugIns/HealthMentalHealthWidgetExtension.appex/HealthMentalHealthWidgetExtension`

```diff

 	<true/>
 	<key>com.apple.private.healthkit.feature-availability.read-any</key>
 	<true/>
+	<key>com.apple.security.exception.files.absolute-path.read-only</key>
+	<array>
+		<string>/private/var/db/com.apple.countryd/</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.nano.nanoregistry.paireddeviceregistry</string>

```
### Home

> `/private/var/staged_system_apps/Home.app/Home`

```diff

 	<true/>
 	<key>com.apple.coremedia.endpointremotecontrolsession.xpc</key>
 	<true/>
+	<key>com.apple.corespeech.uitrainingservice</key>
+	<true/>
 	<key>com.apple.developer.declared-age-range</key>
 	<true/>
 	<key>com.apple.developer.device-information.user-assigned-device-name</key>

 	<true/>
 	<key>com.apple.frontboardservices.display-layout-monitor</key>
 	<true/>
+	<key>com.apple.generativeexperiences.availabilityService</key>
+	<true/>
+	<key>com.apple.generativeexperiences.availabilityService.waitlistStatus</key>
+	<true/>
 	<key>com.apple.homekit.private-spi-access</key>
 	<true/>
 	<key>com.apple.intelligentrouting.recommendationservice</key>

 	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
+	<key>com.apple.private.application-service-browse</key>
+	<true/>
 	<key>com.apple.private.appstorecomponents</key>
 	<true/>
 	<key>com.apple.private.appstorecomponents.media-client-id</key>

 	<string>1</string>
 	<key>com.apple.private.assets.accessible-asset-types</key>
 	<array>
+		<string>com.apple.MobileAsset.UAF.Siri.TextToSpeech</string>
 		<string>com.apple.MobileAsset.UAF.Siri.Understanding</string>
 		<string>com.apple.MobileAsset.VoiceTriggerAssets</string>
 		<string>com.apple.MobileAsset.VoiceTriggerAssetsIPad</string>

 	<true/>
 	<key>com.apple.private.cloudkit.spi</key>
 	<true/>
+	<key>com.apple.private.cloudkit.systemService</key>
+	<true/>
 	<key>com.apple.private.contacts</key>
 	<true/>
 	<key>com.apple.private.contactsui</key>

 	<true/>
 	<key>com.apple.private.hid.client.event-dispatch.internal</key>
 	<true/>
+	<key>com.apple.private.home.extension-host</key>
+	<true/>
 	<key>com.apple.private.homeenergy</key>
 	<true/>
 	<key>com.apple.private.homekit.cameraclips</key>
 	<true/>
+	<key>com.apple.private.homekit.delegate-granting</key>
+	<true/>
 	<key>com.apple.private.homekit.diagnostics</key>
 	<true/>
 	<key>com.apple.private.homekit.home-location</key>

 	<array>
 		<string>kTCCServiceAddressBook</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.modify</key>
+	<array>
+		<string>kTCCServiceWillow</string>
+	</array>
 	<key>com.apple.private.tcc.manager.access.read</key>
 	<array>
 		<string>kTCCServiceEnergyKitGuidance</string>
 	</array>
+	<key>com.apple.private.tcc.manager.check-by-audit-token</key>
+	<array>
+		<string>kTCCServiceWillow</string>
+	</array>
 	<key>com.apple.private.ubiquity-additional-kvstore-identifiers</key>
 	<array>
 		<string>com.apple.tipsd</string>

 	<true/>
 	<key>com.apple.rootless.storage.shortcuts</key>
 	<true/>
+	<key>com.apple.runningboard.home-extensions</key>
+	<true/>
 	<key>com.apple.runningboard.launchprocess</key>
 	<true/>
 	<key>com.apple.runningboard.posterkit.host</key>

 		<string>com.apple.findmy.findmylocate.locationservice</string>
 		<string>com.apple.findmy.findmylocate.settings</string>
 		<string>com.apple.frontboard.systemappservices</string>
+		<string>com.apple.generativeexperiences.availabilityService</string>
 		<string>com.apple.homeenergyd.xpc</string>
 		<string>com.apple.identityservicesd.embedded.auth</string>
 		<string>com.apple.ind.cloudfeatures</string>

 		<string>com.apple.security.octagon</string>
 		<string>com.apple.seeding.client</string>
 		<string>com.apple.siri.VoiceShortcuts.xpc</string>
+		<string>com.apple.siri.ssrvtuitrainingservice.xpc</string>
 		<string>com.apple.siri.uaf.service</string>
 		<string>com.apple.siri.uaf.subscription.service</string>
 		<string>com.apple.symptom_analytics</string>

 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
+		<string>com.apple.AuthKit.AgeRangeSettingsCache</string>
 		<string>com.apple.CloudSubscriptionFeatures.optIn</string>
 		<string>com.apple.duetexpertd</string>
 		<string>com.apple.spotlightui</string>

 		<string>com.apple.Preferences</string>
 		<string>com.apple.Sharing</string>
 		<string>com.apple.applejpeg</string>
+		<string>com.apple.assistant.backedup</string>
 		<string>com.apple.avfaudio</string>
 		<string>com.apple.avfoundation.frecents</string>
 		<string>com.apple.corehaptics</string>

 		<string>com.apple.wifi.ui</string>
 		<string>group.is.workflow.my.app</string>
 	</array>
+	<key>com.apple.security.exception.sysctl.read-only</key>
+	<array>
+		<string>kern.exclaves_status</string>
+	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>
 	<key>com.apple.security.network.server</key>

 		<string>com.apple.findmy.findmylocate.locationservice</string>
 		<string>com.apple.findmy.findmylocate.settings</string>
 		<string>com.apple.frontboard.systemappservices</string>
+		<string>com.apple.generativeexperiences.availabilityService</string>
 		<string>com.apple.homeenergyd.xpc</string>
 		<string>com.apple.identityservicesd.embedded.auth</string>
 		<string>com.apple.ind.cloudfeatures</string>

 		<string>com.apple.security.octagon</string>
 		<string>com.apple.seeding.client</string>
 		<string>com.apple.siri.VoiceShortcuts.xpc</string>
+		<string>com.apple.siri.ssrvtuitrainingservice.xpc</string>
 		<string>com.apple.siri.uaf.service</string>
 		<string>com.apple.siri.uaf.subscription.service</string>
 		<string>com.apple.symptom_analytics</string>

 		<string>com.apple.Preferences</string>
 		<string>com.apple.Sharing</string>
 		<string>com.apple.applejpeg</string>
+		<string>com.apple.assistant.backedup</string>
 		<string>com.apple.avfaudio</string>
 		<string>com.apple.avfoundation.frecents</string>
 		<string>com.apple.corehaptics</string>

```

### 🆕 HomeAppMessagesExtension

> `/private/var/staged_system_apps/Home.app/PlugIns/HomeAppMessagesExtension.appex/HomeAppMessagesExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.Home.HomeAppMessagesExtension</string>
	<key>com.apple.appprotectiond.guard.access</key>
	<true/>
	<key>com.apple.appprotectiond.read.access</key>
	<true/>
	<key>com.apple.developer.homekit</key>
	<true/>
	<key>com.apple.developer.homekit.background-mode</key>
	<true/>
	<key>com.apple.frontboard.launchapplications</key>
	<true/>
	<key>com.apple.linkd.registry</key>
	<true/>
	<key>com.apple.linkd.transcript.privileged</key>
	<true/>
	<key>com.apple.locationd.effective_bundle</key>
	<true/>
	<key>com.apple.locationd.usage_oracle</key>
	<true/>
	<key>com.apple.messages.private.AllowConversationIdentifierAccess</key>
	<true/>
	<key>com.apple.messages.private.AllowParticipantAddressAccess</key>
	<true/>
	<key>com.apple.private.appintents.extension-host</key>
	<true/>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.homekit</key>
	<true/>
	<key>com.apple.private.homekit.diagnostics</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceWillow</string>
	</array>
	<key>com.apple.runningboard.launchprocess</key>
	<true/>
	<key>com.apple.runningboard.process-state</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-write</key>
	<array>
		<string>/private/var/mobile/Library/Caches/</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/com.apple.PrivacyDisclosure/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.appprotectiond.guard</string>
		<string>com.apple.appprotectiond.read</string>
		<string>com.apple.linkd.extension</string>
		<string>com.apple.linkd.registry</string>
		<string>com.apple.linkd.transcript</string>
		<string>com.apple.matter.native.xpc</string>
	</array>
	<key>com.apple.security.network.client</key>
	<true/>
	<key>com.apple.security.temporary-exception.files.home-relative-path.read-only</key>
	<array>
		<string>/Library/com.apple.PrivacyDisclosure/</string>
	</array>
	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.appprotectiond.guard</string>
		<string>com.apple.appprotectiond.read</string>
		<string>com.apple.linkd.extension</string>
		<string>com.apple.linkd.registry</string>
		<string>com.apple.linkd.transcript</string>
		<string>com.apple.matter.native.xpc</string>
	</array>
</dict>
</plist>

```
### HomeDiagnosticExtension

> `/private/var/staged_system_apps/Home.app/PlugIns/HomeDiagnosticExtension.appex/HomeDiagnosticExtension`

```diff

 	<true/>
 	<key>com.apple.security.app-sandbox</key>
 	<true/>
-	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<key>com.apple.security.application-groups</key>
 	<array>
-		<string>/Library/Caches/com.apple.home/</string>
+		<string>com.apple.Home.group</string>
 	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>

```
### HomeEnergyWidgetsExtension

> `/private/var/staged_system_apps/Home.app/PlugIns/HomeEnergyWidgetsExtension.appex/HomeEnergyWidgetsExtension`

```diff

 		<string>com.apple.homeenergyd.xpc</string>
 		<string>com.apple.mobileactivationd</string>
 	</array>
+	<key>com.apple.security.temporary-exception.shared-preference.read-write</key>
+	<array>
+		<string>com.apple.Home</string>
+		<string>com.apple.HomeEnergyUI</string>
+		<string>com.apple.sync.NanoHome</string>
+	</array>
 	<key>com.apple.springboard-ui.client</key>
 	<true/>
 	<key>com.apple.springboard.launchapplications</key>

```
### HomeFeedbackDiagnosticExtension

> `/private/var/staged_system_apps/Home.app/PlugIns/HomeFeedbackDiagnosticExtension.appex/HomeFeedbackDiagnosticExtension`

```diff

 	<string>com.apple.Home.HomeFeedbackDiagnosticExtension</string>
 	<key>com.apple.DiagnosticExtensions.extension</key>
 	<true/>
+	<key>com.apple.security.application-groups</key>
+	<array>
+		<string>com.apple.Home.group</string>
+	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
 	<array>
-		<string>/Library/Caches/com.apple.home/</string>
+		<string>/Containers/Data/Application/</string>
+	</array>
+	<key>com.apple.security.temporary-exception.files.home-relative-path.read-only</key>
+	<array>
 		<string>/Containers/Data/Application/</string>
 	</array>
 </dict>

```
### HomeNotification

> `/private/var/staged_system_apps/Home.app/PlugIns/HomeNotification.appex/HomeNotification`

```diff

 	<true/>
 	<key>com.apple.private.tcc.allow</key>
 	<array>
-		<string>kTCCServiceWillow</string>
-		<string>kTCCServicePhotos</string>
-		<string>kTCCServiceCamera</string>
 		<string>kTCCServiceAddressBook</string>
+		<string>kTCCServiceCamera</string>
 		<string>kTCCServiceMicrophone</string>
+		<string>kTCCServicePhotos</string>
+		<string>kTCCServiceWillow</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>

```
### HomeWidget

> `/private/var/staged_system_apps/Home.app/PlugIns/HomeWidget.appex/HomeWidget`

```diff

 		<string>com.apple.intelligentroutingd.xpc.media</string>
 		<string>com.apple.internal.studylogd</string>
 		<string>com.apple.itunescloud.in-app-message-service</string>
-		<string>com.apple.lsd.xpc</string>
 		<string>com.apple.linkd.registry</string>
+		<string>com.apple.lsd.xpc</string>
 		<string>com.apple.managedconfiguration.profiled</string>
 		<string>com.apple.matter.native.xpc</string>
 		<string>com.apple.mediasetupd.server</string>

 		<string>com.apple.Home.ControlCenter</string>
 		<string>com.apple.Home.group</string>
 		<string>com.apple.Home.wallpaper</string>
+		<string>com.apple.HomeEnergyUI</string>
 		<string>com.apple.ImageIO</string>
 		<string>com.apple.Maps</string>
 		<string>com.apple.Preferences</string>

```
### GenerativePlaygroundAppIntents

> `/private/var/staged_system_apps/Image Playground.app/Extensions/GenerativePlaygroundAppIntents.appex/GenerativePlaygroundAppIntents`

```diff

 	<true/>
 	<key>com.apple.photos.bourgeoisie</key>
 	<true/>
+	<key>com.apple.private.accounts.allaccounts</key>
+	<true/>
 	<key>com.apple.private.appintents-attribution-override</key>
 	<true/>
 	<key>com.apple.private.appintents.extend-timeout-on-progress-updates</key>

 	<true/>
 	<key>com.apple.private.hid.client.event-dispatch.internal</key>
 	<true/>
+	<key>com.apple.private.ind.client</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
 		<key>GeneratedImageImageGeneration</key>

 		<string>kTCCServicePhotos</string>
 		<string>kTCCServiceAddressBook</string>
 	</array>
+	<key>com.apple.privatecloudcompute.knownRateLimits</key>
+	<true/>
+	<key>com.apple.privatecloudcompute.usage</key>
+	<true/>
 	<key>com.apple.rootless.storage.shortcuts</key>
 	<true/>
 	<key>com.apple.security.app-sandbox</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.ind.xpc</string>
+		<string>com.apple.privatecloudcompute</string>
 		<string>com.apple.photos.ImageConversionService</string>
 		<string>com.apple.assistant.cdm</string>
 		<string>com.apple.modelmanager</string>

 		<string>com.apple.duetactivityscheduler</string>
 		<string>com.apple.stickers.recency</string>
 		<string>com.apple.generativeexperiences.generativeexperiencessession</string>
+		<string>com.apple.ciphermld</string>
 		<string>com.apple.generativeexperiences.ExternalProviderService</string>
 		<string>com.apple.generativeexperiences.ExternalProviderTCCManagingXPC</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
+		<string>com.apple.applicationaccess</string>
 		<string>com.apple.UnifiedAssetFramework</string>
 		<string>com.apple.modelcatalog.ajax</string>
 		<string>com.apple.GenerativeFunctions.GenerativeFunctionsInstrumentation</string>

 	</array>
 	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.ind.xpc</string>
+		<string>com.apple.privatecloudcompute</string>
 		<string>com.apple.assistant.cdm</string>
 		<string>com.apple.modelmanager</string>
 		<string>com.apple.modelcatalog.catalog</string>

 	</array>
 	<key>com.apple.security.temporary-exception.shared-preference.read-only</key>
 	<array>
+		<string>com.apple.applicationaccess</string>
 		<string>com.apple.UnifiedAssetFramework</string>
 		<string>com.apple.modelcatalog.ajax</string>
 		<string>com.apple.GenerativeFunctions.GenerativeFunctionsInstrumentation</string>

```
### Image Playground

> `/private/var/staged_system_apps/Image Playground.app/Image Playground`

```diff

 	<true/>
 	<key>com.apple.posterboardui.externalEditing</key>
 	<true/>
+	<key>com.apple.private.accounts.allaccounts</key>
+	<true/>
 	<key>com.apple.private.appintents.extend-timeout-on-progress-updates</key>
 	<true/>
 	<key>com.apple.private.applemediaservices</key>

 	<true/>
 	<key>com.apple.private.hid.client.event-dispatch.internal</key>
 	<true/>
+	<key>com.apple.private.ind.client</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
 		<key>GeneratedImageImageGeneration</key>

 	</array>
 	<key>com.apple.privatecloudcompute.knownRateLimits</key>
 	<true/>
+	<key>com.apple.privatecloudcompute.usage</key>
+	<true/>
 	<key>com.apple.rootless.storage.shortcuts</key>
 	<true/>
 	<key>com.apple.runningboard.posterkit.host</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.ind.xpc</string>
 		<string>com.apple.privatecloudcompute</string>
 		<string>com.apple.stickers.recency</string>
 		<string>com.apple.photos.ImageConversionService</string>

 	</array>
 	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.AppleMediaServicesUIDynamicService</string>
+		<string>com.apple.ind.xpc</string>
 		<string>com.apple.privatecloudcompute</string>
 		<string>com.apple.stickers.api</string>
 		<string>com.apple.assistant.cdm</string>

```
### Journal

> `/private/var/staged_system_apps/Journal.app/Journal`

```diff

 		<string>MOUserNotifications</string>
 		<string>MOOnboardingAndSettings</string>
 	</array>
+	<key>com.apple.private.InstallCoordination.allowed</key>
+	<true/>
 	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
 	<array>
 		<string>UniqueDeviceID</string>

 		<string>com.apple.cdp.daemon</string>
 		<string>com.apple.feedbackd.centralized-feedback</string>
 		<string>com.apple.generativeexperiences.availabilityService</string>
+		<string>com.apple.installcoordinationd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 	<array>
 		<string>com.apple.momentsd</string>
 	</array>
+	<key>com.apple.security.system-groups</key>
+	<array>
+		<string>systemgroup.com.apple.installcoordinationd</string>
+	</array>
 	<key>com.apple.security.temporary-exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/db/com.apple.modelcatalog/sideload/</string>

 		<string>com.apple.GenerativeFunctions.GenerativeFunctionsInstrumentation</string>
 		<string>kCFPreferencesAnyApplication</string>
 	</array>
+	<key>com.apple.springboard.application-removability.proxy</key>
+	<true/>
 	<key>com.apple.springboard.opensensitiveurl</key>
 	<true/>
+	<key>com.apple.usermanagerd.persona.fetch</key>
+	<true/>
 	<key>fairplay-client</key>
 	<string>511712240</string>
 	<key>keychain-access-groups</key>

```
### Magnifier

> `/private/var/staged_system_apps/Magnifier.app/Magnifier`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.Magnifier</string>
+	<key>com.apple.AXMediaUtilitiesService-access</key>
+	<true/>
 	<key>com.apple.QuartzCore.secure-mode</key>
 	<true/>
 	<key>com.apple.UIKit.vends-view-services</key>

 		<string>kTCCServiceAddressBook</string>
 		<string>kTCCServiceMediaLibrary</string>
 	</array>
+	<key>com.apple.private.translation</key>
+	<true/>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/mobile/Library/com.apple.modelcatalog/sideload/assets</string>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.AXMediaUtilitiesService</string>
 		<string>com.apple.siriknowledged.koa.donate</string>
 		<string>com.apple.accessibility.AXSpringBoardServer</string>
 		<string>com.apple.modelmanager</string>

 		<string>com.apple.DeviceConfigurationAgent.consumer</string>
 		<string>com.apple.akd</string>
 		<string>com.apple.accountsd.accountmanager</string>
+		<string>com.apple.translationd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### Maps

> `/private/var/staged_system_apps/Maps.app/Maps`

```diff

 	<true/>
 	<key>application-identifier</key>
 	<string>com.apple.Maps</string>
-	<key>com.apple.AudioAccessoryServices</key>
-	<true/>
 	<key>com.apple.CommCenter.fine-grained</key>
 	<array>
 		<string>spi</string>

 	<true/>
 	<key>com.apple.cards.all-access</key>
 	<true/>
+	<key>com.apple.chronoservices</key>
+	<true/>
 	<key>com.apple.coreduetd.allow</key>
 	<true/>
 	<key>com.apple.coreduetd.knowledge</key>

 	<true/>
 	<key>com.apple.maps.model-access</key>
 	<true/>
+	<key>com.apple.maps.suggestions.donations</key>
+	<true/>
+	<key>com.apple.maps.suggestions.predictions</key>
+	<true/>
 	<key>com.apple.maps.suggestions.signalpipeline</key>
 	<true/>
+	<key>com.apple.maps.suggestions.sources</key>
+	<true/>
 	<key>com.apple.maps.virtualgarage.vehicles</key>
 	<true/>
 	<key>com.apple.media.ringtones.read-only</key>

 	<key>com.apple.private.assets.accessible-asset-types</key>
 	<array>
 		<string>com.apple.MobileAsset.GeoPolygonDataAssets</string>
+		<string>com.apple.MobileAsset.UAF.Siri.TextToSpeech</string>
 	</array>
 	<key>com.apple.private.avatar.store</key>
 	<true/>

 			</dict>
 		</dict>
 	</dict>
+	<key>com.apple.private.jetpackassetd</key>
+	<true/>
 	<key>com.apple.private.mediaexperience.silentmodenotifications.allow</key>
 	<true/>
 	<key>com.apple.private.mis.online_auth_agent</key>

 		<string>kTCCServiceCamera</string>
 		<string>kTCCServiceSpeechRecognition</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.ubiquity-additional-kvstore-identifiers</key>
 	<array>
 		<string>com.apple.Maps.recents</string>

 	<true/>
 	<key>com.apple.rootless.storage.coreduet_knowledge_store</key>
 	<true/>
+	<key>com.apple.runningboard.jetengine</key>
+	<true/>
 	<key>com.apple.runningboard.launchprocess</key>
 	<true/>
 	<key>com.apple.safetyalerts.spi</key>

 		<string>com.apple.fairplaydeviceidentityd</string>
 		<string>com.apple.ap.promotedcontent.injectbucketid</string>
 		<string>com.apple.ap.promotedcontent.metrics</string>
-		<string>com.apple.AudioAccessoryServices</string>
 		<string>com.apple.aa.identity.xpc</string>
 		<string>com.apple.appintents.LiveEntityService</string>
 		<string>com.apple.extensionkitservice</string>

 		<string>com.apple.caraccessoryframework.cardata</string>
 		<string>com.apple.CarPlayApp.user-alerts-service</string>
 		<string>com.apple.safetyalerts</string>
+		<string>com.apple.jetpackassetd.xpc</string>
+		<string>com.apple.chronoservices</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

 	</array>
 	<key>com.apple.trial.client</key>
 	<array>
+		<string>AD_PLATFORMS_RN_SEARCH_HOME_RNONDEVICEAATESTFACTOR</string>
+		<string>AD_PLATFORMS_RN_CORE_SEARCH_RNONDEVICEAATESTFACTOR</string>
 		<string>AD_PLATFORMS_APPSTORE_ALL_PLACEMENTS</string>
 		<string>MAPS_SRP_AUTOCOMPLETE</string>
 		<string>2020</string>

```
### GeneralMapsWidget

> `/private/var/staged_system_apps/Maps.app/PlugIns/GeneralMapsWidget.appex/GeneralMapsWidget`

```diff

 	<true/>
 	<key>com.apple.locationd.usage_oracle</key>
 	<true/>
+	<key>com.apple.maps.suggestions.donations</key>
+	<true/>
+	<key>com.apple.maps.suggestions.predictions</key>
+	<true/>
+	<key>com.apple.maps.suggestions.signalpipeline</key>
+	<true/>
+	<key>com.apple.maps.suggestions.sources</key>
+	<true/>
 	<key>com.apple.navigation.spi</key>
 	<true/>
 	<key>com.apple.private.MobileContainerManager.lookup</key>

 	<array>
 		<string>kTCCServiceAddressBook</string>
 	</array>
+	<key>com.apple.rootless.storage.proactivepredictions</key>
+	<true/>
 	<key>com.apple.security.application-groups</key>
 	<array>
 		<string>group.com.apple.Maps</string>

 	<array>
 		<string>/private/var/db/os_eligibility/eligibility.plist</string>
 	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/DuetExpertCenter/streams/</string>
+	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/Caches/com.apple.Maps.Suggestions/</string>

```
### CalendarIntentsExtension

> `/private/var/staged_system_apps/MobileCal.app/Extensions/CalendarIntentsExtension.appex/CalendarIntentsExtension`

```diff

 		<string>appEntityRelevanceRanking</string>
 		<string>personEntityRelevanceRanking</string>
 	</array>
+	<key>com.apple.private.suggestions.events</key>
+	<true/>
 	<key>com.apple.private.tcc.allow</key>
 	<array>
 		<string>kTCCServiceCalendar</string>

 		<string>com.apple.dataaccess.dataaccessd</string>
 		<string>com.apple.intelligenceplatform.EntityResolution</string>
 		<string>com.apple.intelligenceplatform.View</string>
+		<string>com.apple.suggestd.events</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### MobileCal

> `/private/var/staged_system_apps/MobileCal.app/MobileCal`

```diff

 		<string>com.apple.remindd</string>
 		<string>com.apple.mobilecal</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.containment.ipc</key>
+	<true/>
+	<key>com.apple.security.hardened-process.dyld-ro</key>
+	<true/>
+	<key>com.apple.security.hardened-process.hardened-heap</key>
+	<true/>
 	<key>com.apple.security.network.client</key>
 	<true/>
+	<key>com.apple.springboard.homeScreenIconStyle</key>
+	<true/>
 	<key>com.apple.springboard.opensensitiveurl</key>
 	<true/>
 	<key>com.apple.telephonyutilities.callservicesd</key>

```
### MobileNotes

> `/private/var/staged_system_apps/MobileNotes.app/MobileNotes`

```diff

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.internal.SpotlightAutomationTester</string>
 		<string>com.apple.aa.daemon.xpc</string>
 		<string>com.apple.adid</string>
 		<string>com.apple.identityservicesd.pds</string>

```
### MobileSMS

> `/private/var/staged_system_apps/MobileSMS.app/MobileSMS`

```diff

 	<true/>
 	<key>com.apple.backboardd.touchDeliveryObservation</key>
 	<true/>
+	<key>com.apple.businessservicesd.brandLogo</key>
+	<true/>
 	<key>com.apple.carousel.backlightaccess</key>
 	<true/>
 	<key>com.apple.cdp.statemachine</key>

 	<true/>
 	<key>com.apple.private.managed-settings.effective-read</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.mobileinstall.allowedSPI</key>
 	<array>
 		<string>UninstallForLaunchServices</string>
 	</array>
+	<key>com.apple.private.network.socket-delegate</key>
+	<true/>
 	<key>com.apple.private.network.system-token-fetch</key>
 	<true/>
 	<key>com.apple.private.parsec.default-client</key>

 		<string>kTCCServiceMicrophone</string>
 		<string>kTCCServiceCamera</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.tipsd.discoverability</key>
 	<true/>
 	<key>com.apple.private.translation</key>

 		<string>com.apple.MessagesBlastDoorService</string>
 		<string>com.apple.UnknownSendersBlastDoorService</string>
 		<string>com.apple.voicememod.xpc</string>
+		<string>com.apple.voicememod.client</string>
 		<string>com.apple.dprivacyd</string>
 		<string>com.apple.financed.service.financestore</string>
 		<string>com.apple.routined.safetyMonitor</string>

 		<string>com.apple.intelligenceplatform.View</string>
 		<string>com.apple.intelligenceplatform.EntityResolution</string>
 		<string>com.apple.imagent.EnhancedLinkSecurityStore</string>
+		<string>com.apple.internal.SpotlightAutomationTester</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### MessagesNotificationExtension

> `/private/var/staged_system_apps/MobileSMS.app/PlugIns/MessagesNotificationExtension.appex/MessagesNotificationExtension`

```diff

 	<true/>
 	<key>com.apple.backboardd.proximityDetection</key>
 	<true/>
+	<key>com.apple.businessservicesd.brandLogo</key>
+	<true/>
 	<key>com.apple.coreaudio.allow-amr-decode</key>
 	<true/>
 	<key>com.apple.coreaudio.allow-amr-encode</key>

 		<string>com.apple.mobileactivationd</string>
 		<string>com.apple.asktod</string>
 		<string>com.apple.stickers.recency</string>
+		<string>com.apple.businessservicesd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### MessagesPluginNotificationExtension

> `/private/var/staged_system_apps/MobileSMS.app/PlugIns/MessagesPluginNotificationExtension.appex/MessagesPluginNotificationExtension`

```diff

 	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>
+	<key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.asktod</string>
+	</array>
 	<key>com.apple.springboard.homeScreenIconStyle</key>
 	<true/>
 </dict>

```
### MessagesTranscriptExtension

> `/private/var/staged_system_apps/MobileSMS.app/PlugIns/MessagesTranscriptExtension.appex/MessagesTranscriptExtension`

```diff

 	<true/>
 	<key>com.apple.backboardd.proximityDetection</key>
 	<true/>
+	<key>com.apple.businessservicesd.brandLogo</key>
+	<true/>
 	<key>com.apple.coreaudio.allow-amr-decode</key>
 	<true/>
 	<key>com.apple.coreaudio.allow-amr-encode</key>

 		<string>com.apple.mobileactivationd</string>
 		<string>com.apple.asktod</string>
 		<string>com.apple.stickers.recency</string>
+		<string>com.apple.businessservicesd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### SafariLinkExtension

> `/private/var/staged_system_apps/MobileSafari.app/Extensions/SafariLinkExtension.appex/SafariLinkExtension`

```diff

 	<true/>
 	<key>com.apple.private.security.container-required</key>
 	<string>com.apple.mobilesafari</string>
+	<key>com.apple.private.security.storage.Safari</key>
+	<true/>
+	<key>com.apple.security.application-groups</key>
+	<array>
+		<string>group.com.apple.safari.pebble</string>
+	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/Safari/</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.SafariBookmarksSyncAgent</string>

```
### MobileSafari

> `/private/var/staged_system_apps/MobileSafari.app/MobileSafari`

```diff

 	<true/>
 	<key>com.apple.assistant.dictation.prerecorded</key>
 	<true/>
+	<key>com.apple.authentication-services-core.authorization-presenter-client</key>
+	<true/>
 	<key>com.apple.authentication-services.access-credential-identities</key>
 	<true/>
 	<key>com.apple.authentication-services.allow-authentication-request-any-rpid</key>

 	<key>com.apple.private.appintents-bundle-absolute-paths</key>
 	<array>
 		<string>/System/Library/PrivateFrameworks/MobileSafari.framework</string>
+		<string>/System/Library/PrivateFrameworks/MobileSafariUI.framework</string>
 		<string>/AppleInternal/Library/Frameworks/ContextStagingIntents.framework</string>
 	</array>
 	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>

 		<string>Safari.Navigations</string>
 		<string>Safari.PageLoad</string>
 		<string>Safari.WindowProxy</string>
+		<string>Safari.SearchEngine</string>
 		<string>Unilog.SafariSearch.Stage</string>
+		<string>Unilog.SafariFeature.Stage</string>
 		<string>Safari.Browsing.Assistant</string>
 		<string>GenerativeModels.GenerativeFunctions.Instrumentation</string>
 		<string>GenerativeModels.GenerativeFunctions.Events</string>

 	<true/>
 	<key>com.apple.private.coreservices.lsuseractivityd.bestappsuggestion</key>
 	<true/>
+	<key>com.apple.private.corewifi</key>
+	<true/>
+	<key>com.apple.private.corewifi.keychain</key>
+	<true/>
 	<key>com.apple.private.dmd.policy</key>
 	<true/>
 	<key>com.apple.private.dprivacyd.allow</key>
 	<true/>
 	<key>com.apple.private.email</key>
 	<true/>
+	<key>com.apple.private.familycircle</key>
+	<true/>
 	<key>com.apple.private.feedback.drafting</key>
 	<true/>
 	<key>com.apple.private.hid.client.event-dispatch.internal</key>

 		<dict>
 			<key>Streams</key>
 			<dict>
+				<key>Unilog.SafariFeature.Stage</key>
+				<dict>
+					<key>mode</key>
+					<string>read-write</string>
+				</dict>
 				<key>Unilog.SafariSearch.Stage</key>
 				<dict>
 					<key>mode</key>

 	<array>
 		<string>group.com.apple.tipsnext</string>
 		<string>group.com.apple.safari</string>
+		<string>group.com.apple.safari.pebble</string>
 		<string>group.com.apple.BrowserKit</string>
 		<string>group.com.apple.sports</string>
 	</array>

 		<string>com.apple.AuthenticationServicesCore.AuthenticationServicesAgent.CredentialExchange</string>
 		<string>com.apple.AutoUnlock.AuthenticationHintsProvider</string>
 		<string>com.apple.UserNotifications.OneTimeCodeService</string>
+		<string>com.apple.private.corewifi-xpc</string>
 		<string>com.apple.lsd.xpc</string>
 		<string>com.apple.ManagedSettingsAgent.publisher</string>
 		<string>com.apple.sage.summarization</string>

```
### Music

> `/private/var/staged_system_apps/Music.app/Music`

```diff

 	<true/>
 	<key>com.apple.appleaccount.custodian</key>
 	<true/>
+	<key>com.apple.appleaccount.identity.read</key>
+	<true/>
 	<key>com.apple.appstored.xpc.updates</key>
 	<true/>
 	<key>com.apple.assertiond.background-view-services</key>

 	<true/>
 	<key>com.apple.atc.private</key>
 	<true/>
+	<key>com.apple.authkit.birthday</key>
+	<true/>
 	<key>com.apple.authkit.client.internal</key>
 	<true/>
 	<key>com.apple.authkit.client.private</key>

 	</array>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.ageRange</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.private.appstored</key>

 	<true/>
 	<key>com.apple.private.corewifi</key>
 	<true/>
+	<key>com.apple.private.feedback.drafting</key>
+	<true/>
 	<key>com.apple.private.hid.client.event-dispatch.internal</key>
 	<true/>
 	<key>com.apple.private.hsa-authentication-processing</key>

 	<true/>
 	<key>com.apple.private.jetpackassetd</key>
 	<true/>
+	<key>com.apple.private.mediacontentsafety.client</key>
+	<true/>
 	<key>com.apple.private.musicd.client</key>
 	<true/>
 	<key>com.apple.private.network.system-token-fetch</key>

 	<key>com.apple.private.tcc.allow</key>
 	<array>
 		<string>kTCCServiceMediaLibrary</string>
-		<string>kTCCServiceCamera</string>
 		<string>kTCCServiceFaceID</string>
-		<string>kTCCServicePhotos</string>
 	</array>
 	<key>com.apple.private.tcc.allow-or-regional-prompt</key>
 	<array>

 	<array>
 		<string>/private/var/tmp/MediaCache</string>
 		<string>/private/var/staged_system_apps/</string>
+		<string>/private/var/mobile/Library/com.apple.PrivacyDisclosure/</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
 	<array>

 		<string>com.apple.aa.custodian.xpc</string>
 		<string>com.apple.extensionkitservice</string>
 		<string>com.apple.aa.inheritance.xpc</string>
+		<string>com.apple.aa.identity.xpc</string>
 		<string>com.apple.cdp.daemon</string>
 		<string>com.apple.controlcenter.remoteservice</string>
 		<string>com.apple.symptom_diagnostics</string>

 		<string>com.apple.jetpackassetd.xpc</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.musicd</string>
+		<string>com.apple.frontboard.systemappservices</string>
+		<string>com.apple.feedbackd.centralized-feedback</string>
 	</array>
 	<key>com.apple.security.exception.mach-register.global-name</key>
 	<array>

 	<true/>
 	<key>com.apple.springboard.openurlswhenlocked</key>
 	<true/>
+	<key>com.apple.springboard.remote-alert</key>
+	<true/>
 	<key>com.apple.springboard.shortcutitems.customimage</key>
 	<true/>
 	<key>com.apple.springboard.wallpaperAnimationSuspension</key>

```
### News

> `/private/var/staged_system_apps/News.app/News`

```diff

 	<true/>
 	<key>com.apple.chronoservices</key>
 	<true/>
+	<key>com.apple.coreaudio.app-tap</key>
+	<true/>
 	<key>com.apple.coreduetd.allow</key>
 	<true/>
 	<key>com.apple.coreidvd.spi</key>

 	</array>
 	<key>com.apple.private.xpc.domain-extension</key>
 	<true/>
-	<key>com.apple.proactive.PersonalizationPortrait.Config</key>
-	<true/>
-	<key>com.apple.proactive.PersonalizationPortrait.Topic.readOnly</key>
-	<true/>
 	<key>com.apple.proactive.eventtracker</key>
 	<true/>
 	<key>com.apple.rootless.storage.coreduet_knowledge_store</key>

 		<string>com.apple.routined.registration</string>
 		<string>com.apple.routined.internal</string>
 		<string>com.apple.SafariLaunchAgent</string>
-		<string>com.apple.proactive.PersonalizationPortrait.Config</string>
-		<string>com.apple.proactive.PersonalizationPortrait.Topic.readOnly</string>
 		<string>com.apple.duetactivityscheduler</string>
 		<string>com.apple.SharedWebCredentials</string>
 		<string>com.apple.fpsd</string>

 		<string>com.apple.MobileTimer.timerserver</string>
 		<string>com.apple.identityservicesd.embedded.auth</string>
 		<string>com.apple.sportsd.xpc</string>
+		<string>com.apple.nehelper</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

```
### Passbook

> `/private/var/staged_system_apps/Passbook.app/Passbook`

```diff

 	<true/>
 	<key>com.apple.private.LocalAuthentication.RGBCapture</key>
 	<true/>
+	<key>com.apple.private.LocalAuthentication.SaveExtractableCredential</key>
+	<true/>
 	<key>com.apple.private.LocalAuthentication.Storage</key>
 	<true/>
 	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>

 	</array>
 	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>
 	<true/>
+	<key>com.apple.private.applecredentialmanager.allow</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.private.appstorecomponents</key>

 	<array>
 		<string>H11ANEInDirectPathClient</string>
 		<string>AppleVirtIONeuralEngineDeviceUserClient</string>
+		<string>AppleCredentialManagerUserClient</string>
 	</array>
 	<key>com.apple.security.system-group-containers</key>
 	<array>

```
### Passwords

> `/private/var/staged_system_apps/Passwords.app/Passwords`

```diff

 	<true/>
 	<key>com.apple.developer.associated-domains</key>
 	<array/>
+	<key>com.apple.developer.usernotifications.time-sensitive</key>
+	<true/>
 	<key>com.apple.email.maild</key>
 	<true/>
 	<key>com.apple.private.CoreAuthentication.SPI</key>

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.airdrop.client</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
 	<key>com.apple.private.appstorecomponents</key>

 	<true/>
 	<key>com.apple.private.corewifi.keychain</key>
 	<true/>
+	<key>com.apple.private.familycircle</key>
+	<true/>
+	<key>com.apple.private.feedback.drafting</key>
+	<true/>
 	<key>com.apple.private.hid.client.event-dispatch.internal</key>
 	<true/>
 	<key>com.apple.private.imcore.imagent</key>

 		<string>com.apple.ak.privateemail.xpc</string>
 		<string>com.apple.sharing.airdrop.service</string>
 		<string>com.apple.privatecloudcompute</string>
+		<string>com.apple.feedbackd.centralized-feedback</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### Photos

> `/private/var/staged_system_apps/Photos.app/Photos`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>adi-client</key>
+	<string>2463478364</string>
 	<key>application-identifier</key>
 	<string>com.apple.mobileslideshow</string>
 	<key>backupd-connection-initiate</key>

 	<true/>
 	<key>com.apple.privatecloudcompute.knownRateLimits</key>
 	<true/>
+	<key>com.apple.privatecloudcompute.usage</key>
+	<true/>
 	<key>com.apple.proactive.PersonalizationPortrait.NamedEntity.readWrite</key>
 	<true/>
 	<key>com.apple.proactive.ProactiveSuggestionClientModel.xpc</key>

 	<true/>
 	<key>com.apple.proactive.visual-action-prediction</key>
 	<true/>
+	<key>com.apple.rootless.storage.shortcuts</key>
+	<true/>
 	<key>com.apple.runningboard.assertions.frontboard</key>
 	<true/>
 	<key>com.apple.runningboard.posterkit.host</key>

 	<array>
 		<string>group.com.apple.mobileslideshow.PhotosFileProvider</string>
 		<string>group.com.apple.tipsnext</string>
+		<string>group.com.apple.mobileslideshow.SharedAlbums</string>
 	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>

 		<string>/Library/LiveFiles/</string>
 		<string>/Library/Logs/MediaServices/</string>
 		<string>/Library/UnifiedAssetFramework/</string>
+		<string>/Library/Shortcuts/</string>
 	</array>
 	<key>com.apple.security.exception.iokit-user-client-class</key>
 	<array>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.ind.xpc</string>
 		<string>com.apple.privatecloudcompute</string>
 		<string>com.apple.coreduetd.context</string>
 		<string>com.apple.coreduetd</string>

 		<string>com.apple.siri.activation.service</string>
 		<string>com.apple.generativeexperiences.agentMediaStore</string>
 		<string>com.apple.visualintelligence.visual-action-prediction</string>
+		<string>com.apple.appledepthd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 	<true/>
 	<key>com.apple.sharesheet.allow-custom-view</key>
 	<true/>
+	<key>com.apple.shortcuts.stepwise-execution</key>
+	<true/>
+	<key>com.apple.shortcuts.variable-injection</key>
+	<true/>
+	<key>com.apple.siri.VoiceShortcuts.xpc</key>
+	<true/>
 	<key>com.apple.siri.activation</key>
 	<true/>
 	<key>com.apple.siri.activation.service</key>

```
### PhotosReliveWidget

> `/private/var/staged_system_apps/Photos.app/PlugIns/PhotosReliveWidget.appex/PhotosReliveWidget`

```diff

 	<string>com.apple.mobileslideshow.PhotosReliveWidget</string>
 	<key>com.apple.chronoservices</key>
 	<true/>
+	<key>com.apple.developer.sensitivecontentanalysis.client</key>
+	<array>
+		<string>analysis</string>
+	</array>
+	<key>com.apple.mediaanalysisd.client</key>
+	<true/>
 	<key>com.apple.photos.bourgeoisie</key>
 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>

 		<string>photos.memory</string>
 		<string>photos.person</string>
 		<string>photos.scene</string>
+		<string>photos.shareparticipant</string>
 	</array>
 	<key>com.apple.private.attribution.implicitly-assumed-identity</key>
 	<dict>

 	</dict>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.managed-settings.effective-read</key>
+	<true/>
 	<key>com.apple.private.photoanalysisd.access</key>
 	<true/>
 	<key>com.apple.private.photos.XPCStoreOptIn</key>

 	<array>
 		<string>kTCCServicePhotos</string>
 	</array>
+	<key>com.apple.private.tcc.allow-or-regional-prompt</key>
+	<array>
+		<string>kTCCServiceAddressBook</string>
+	</array>
+	<key>com.apple.private.tcc.allow.overridable</key>
+	<array>
+		<string>kTCCServiceAddressBook</string>
+	</array>
 	<key>com.apple.proactive.ProactiveSuggestionClientModel.xpc</key>
 	<true/>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>

 	<array>
 		<string>/Media/DCIM/</string>
 		<string>/Media/PhotoStreamsData/</string>
+		<string>/Library/com.apple.ManagedSettings/EffectiveSettings.plist</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.photoanalysisd</string>
 		<string>com.apple.proactive.ProactiveSuggestionClientModel.xpc</string>
 		<string>com.apple.chronoservices</string>
+		<string>com.apple.ManagedSettingsAgent</string>
+		<string>com.apple.ManagedSettingsAgent.publisher</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```

### 🆕 JetIncubation

> `/private/var/staged_system_apps/Podcasts.app/Frameworks/JetIncubation.framework/JetIncubation`

- No entitlements *(yet)*

### 🆕 PodcastsInsights

> `/private/var/staged_system_apps/Podcasts.app/Frameworks/PodcastsInsights.framework/PodcastsInsights`

- No entitlements *(yet)*

### 🆕 PodcastsLogging

> `/private/var/staged_system_apps/Podcasts.app/Frameworks/PodcastsLogging.framework/PodcastsLogging`

- No entitlements *(yet)*
### RemindersSharingExtension

> `/private/var/staged_system_apps/Reminders.app/PlugIns/RemindersSharingExtension.appex/RemindersSharingExtension`

```diff

 	<true/>
 	<key>com.apple.private.feedback.drafting</key>
 	<true/>
+	<key>com.apple.private.remindd</key>
+	<array>
+		<string>store</string>
+	</array>
 	<key>com.apple.private.security.container-required</key>
 	<true/>
 	<key>com.apple.private.suggestions.contacts</key>

```
### RemindersWidgetExtension

> `/private/var/staged_system_apps/Reminders.app/PlugIns/RemindersWidgetExtension.appex/RemindersWidgetExtension`

```diff

 	</dict>
 	<key>com.apple.private.corerecents</key>
 	<true/>
+	<key>com.apple.private.remindd</key>
+	<array>
+		<string>store</string>
+	</array>
 	<key>com.apple.private.security.container-required</key>
 	<true/>
 	<key>com.apple.private.sessionkit.custom-platter-target</key>

```
### Reminders

> `/private/var/staged_system_apps/Reminders.app/Reminders`

```diff

 		<string>com.apple.SocialLayer</string>
 		<string>com.apple.suggestions</string>
 		<string>com.apple.assistant.backedup</string>
+		<string>com.apple.assistant.public</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### Shortcuts

> `/private/var/staged_system_apps/Shortcuts.app/Shortcuts`

```diff

 		<string>com.apple.ShortcutsActions</string>
 		<string>com.apple.ShortcutsActions.ShortcutsTopHitsExtension</string>
 	</array>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.applemediaservices</key>

 	</array>
 	<key>com.apple.private.imcore.imagent</key>
 	<true/>
+	<key>com.apple.private.ind.client</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
 		<key>DataActionsUsecase</key>

 	</array>
 	<key>com.apple.private.xpc.launchd.per-user-lookup</key>
 	<true/>
+	<key>com.apple.privatecloudcompute.knownRateLimits</key>
+	<true/>
+	<key>com.apple.privatecloudcompute.usage</key>
+	<true/>
 	<key>com.apple.proactive.ActionPrediction.predictions</key>
 	<true/>
 	<key>com.apple.proactive.AppPrediction.predictions</key>

 	<true/>
 	<key>com.apple.rootless.storage.shortcuts</key>
 	<true/>
+	<key>com.apple.runningboard.assertions.shortcuts</key>
+	<true/>
 	<key>com.apple.runningboard.assertions.siri</key>
 	<true/>
 	<key>com.apple.runningboard.launchprocess</key>

 		<string>com.apple.findmy.findmylocate.locationservice</string>
 		<string>com.apple.findmy.findmylocate.settings</string>
 		<string>com.apple.frontboard.systemappservices</string>
+		<string>com.apple.generativeexperiences.ExternalPartnerCredentialStorage</string>
 		<string>com.apple.generativeexperiences.ExternalProviderService</string>
 		<string>com.apple.generativeexperiences.ExternalProviderTCCManagingXPC</string>
 		<string>com.apple.generativeexperiences.availabilityService</string>

 		<string>com.apple.generativesearch.server.search</string>
 		<string>com.apple.homed.xpc</string>
 		<string>com.apple.identityservicesd.embedded.auth</string>
+		<string>com.apple.ind.xpc</string>
 		<string>com.apple.intelligenceplatform.InternalBiome</string>
 		<string>com.apple.intelligenceplatform.KnowledgeConstruction</string>
 		<string>com.apple.intelligenceplatform.View</string>

 		<string>com.apple.posterboardservices.services</string>
 		<string>com.apple.powerui.smartChargeManager</string>
 		<string>com.apple.private.corewifi-xpc</string>
+		<string>com.apple.privatecloudcompute</string>
 		<string>com.apple.proactive.ActionPrediction.predictions</string>
 		<string>com.apple.proactive.AppPrediction.predictions</string>
 		<string>com.apple.proactive.ProactiveSuggestionClientModel.xpc</string>

 		<string>com.apple.SoundDetection</string>
 		<string>com.apple.SpeakSelection</string>
 		<string>com.apple.UnifiedAssetFramework</string>
+		<string>com.apple.cloud.quota</string>
 		<string>com.apple.generativesearch</string>
 		<string>com.apple.gms.availability</string>
 		<string>com.apple.modelcatalog.ajax</string>

 	<true/>
 	<key>com.apple.springboard.opensensitiveurl</key>
 	<true/>
+	<key>com.apple.springboard.orientation-lock-service</key>
+	<true/>
 	<key>com.apple.springboard.remote-alert</key>
 	<true/>
 	<key>com.apple.springboard.removeWebClipFromHomeScreen</key>

```

### 🆕 SiriShareExtension

> `/private/var/staged_system_apps/SiriApp.app/PlugIns/SiriShareExtension.appex/SiriShareExtension`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.campo-client</key>
	<true/>
	<key>com.apple.developer.auto-elect-plugin</key>
	<true/>
</dict>
</plist>

```
### Stocks

> `/private/var/staged_system_apps/Stocks.app/Stocks`

```diff

 	<true/>
 	<key>com.apple.companionappd.connect.allow</key>
 	<true/>
+	<key>com.apple.coreaudio.app-tap</key>
+	<true/>
 	<key>com.apple.developer.applesignin</key>
 	<array>
 		<string></string>
 	</array>
 	<key>com.apple.developer.associated-domains</key>
 	<array/>
+	<key>com.apple.developer.background-tasks.continued-processing.inference</key>
+	<true/>
 	<key>com.apple.developer.declared-age-range</key>
 	<true/>
 	<key>com.apple.developer.icloud-container-environment</key>

 		<string>com.apple.identityservicesd.embedded.auth</string>
 		<string>com.apple.symptom_diagnostics</string>
 		<string>com.apple.aa.daemon.xpc</string>
+		<string>com.apple.nehelper</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### TVRemote

> `/private/var/staged_system_apps/TVRemote.app/TVRemote`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.TVRemoteApp</string>
+	<key>com.apple.PairingManager.HomeKit</key>
+	<true/>
+	<key>com.apple.PairingManager.Read</key>
+	<true/>
+	<key>com.apple.PairingManager.Write</key>
+	<true/>
 	<key>com.apple.QuartzCore.secure-mode</key>
 	<true/>
 	<key>com.apple.UIKit.vends-view-services</key>

 	<true/>
 	<key>com.apple.nearbyinteraction.background</key>
 	<true/>
+	<key>com.apple.nexus</key>
+	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
 	<key>com.apple.private.applemediaservices</key>

 		<string>com.apple.itunescloud.music-subscription-status-service</string>
 		<string>com.apple.itunescloud.remote-request-execution-service</string>
 		<string>com.apple.mediaremoted.xpc</string>
+		<string>com.apple.nexus</string>
+		<string>com.apple.PairingManager</string>
 		<string>com.apple.private.corewifi.internal-xpc</string>
 		<string>com.apple.proactive.PersonalizationPortrait.SocialHighlight</string>
 		<string>com.apple.siri.activation.button-event.listener</string>

```
### WeatherAppIntents

> `/private/var/staged_system_apps/Weather.app/Extensions/WeatherAppIntents.appex/WeatherAppIntents`

```diff

 	<array>
 		<string>com.apple.chronoservices</string>
 		<string>com.apple.routined.registration</string>
+		<string>com.apple.weatherd.notifications</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```

### 🆕 WeatherFace

> `/private/var/staged_system_apps/Weather.app/Extensions/WeatherFace.appex/WeatherFace`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.QuartzCore.secure-mode</key>
	<true/>
	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
	<string>com.apple.weather</string>
	<key>com.apple.locationd.effective_bundle</key>
	<true/>
	<key>com.apple.posterkit.enhanced-memory-limits</key>
	<true/>
	<key>com.apple.posterkit.provider</key>
	<true/>
	<key>com.apple.private.appintents.extension-mediator.bundle-identifier</key>
	<string>com.apple.weather</string>
	<key>com.apple.private.applemediaservices</key>
	<true/>
	<key>com.apple.private.network.socket-delegate</key>
	<true/>
	<key>com.apple.private.security.storage.Weather</key>
	<true/>
	<key>com.apple.security.app-sandbox</key>
	<true/>
	<key>com.apple.security.application-groups</key>
	<array>
		<string>group.com.apple.weather</string>
	</array>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/Weather/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.perceptiond.entitykit</string>
		<string>com.apple.perceptiond.api</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>kCFPreferencesAnyApplication</string>
		<string>/AppleInternal/Library/Bundles/WeatherInternalExtras.bundle/</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.weather</string>
		<string>com.apple.weather.internal</string>
		<string>com.apple.weather.sensitive</string>
	</array>
	<key>com.apple.security.network.client</key>
	<true/>
	<key>com.apple.security.personal-information.location</key>
	<true/>
	<key>fairplay-client</key>
	<string>511712240</string>
	<key>keychain-access-groups</key>
	<array>
		<string>apple</string>
	</array>
</dict>
</plist>

```
### Weather

> `/private/var/staged_system_apps/Weather.app/Weather`

```diff

 	<true/>
 	<key>fairplay-client</key>
 	<string>1445028844</string>
+	<key>keychain-access-groups</key>
+	<array>
+		<string>apple</string>
+		<string>com.apple.weather</string>
+	</array>
 </dict>
 </plist>
 

```
### launchd

> `/sbin/launchd`

```diff

 	<true/>
 	<key>com.apple.developer.hardened-process.hardened-heap</key>
 	<true/>
+	<key>com.apple.developer.lockdown-mode.state</key>
+	<true/>
 	<key>com.apple.private.amfi.can-allow-non-platform</key>
 	<true/>
 	<key>com.apple.private.delegate-signals</key>

```
### fm

> `/usr/bin/fm`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.fmtool</string>
+	<key>com.apple.accounts.appleaccount.fullaccess</key>
+	<true/>
 	<key>com.apple.application-identifier</key>
 	<string>com.apple.fmtool</string>
 	<key>com.apple.modelmanager.inference</key>

 	</array>
 	<key>com.apple.security.app-sandbox</key>
 	<false/>
+	<key>com.apple.security.iokit-user-client-class</key>
+	<array>
+		<string>IOSurfaceRootUserClient</string>
+	</array>
 </dict>
 </plist>
 

```
### modelcatalogdump

> `/usr/bin/modelcatalogdump`

```diff

 	<key>com.apple.private.biome.writer</key>
 	<array>
 		<string>AppleIntelligence.Availability</string>
-		<string>ModelCatalog.Subscriptions.ExplicitRequests</string>
 	</array>
 	<key>com.apple.private.intelligenceplatform.client-identifier</key>
 	<string>com.apple.modelcatalogtool</string>

 					<key>mode</key>
 					<string>read-write</string>
 				</dict>
-				<key>ModelCatalog.Subscriptions.ExplicitRequests</key>
-				<dict>
-					<key>mode</key>
-					<string>read-write</string>
-				</dict>
 			</dict>
 		</dict>
 	</dict>

```
### perfpowermetricd

> `/usr/bin/perfpowermetricd`

```diff

 	<true/>
 	<key>com.apple.private.mcc.datacollection-access</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.memorystatus</key>
 	<true/>
 	<key>com.apple.private.network.statistics</key>

```
### powerlogHelperd

> `/usr/bin/powerlogHelperd`

```diff

 	<true/>
 	<key>com.apple.private.mcc.datacollection-access</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.memorystatus</key>
 	<true/>
 	<key>com.apple.private.network.statistics</key>

```
### ASPCarryLog

> `/usr/libexec/ASPCarryLog`

```diff

 		<string>vm.pagesize</string>
 		<string>kern.osrevision</string>
 		<string>hw.memsize</string>
+		<string>vm.compressor.swapper.swapouts_pressure</string>
+		<string>vm.compressor.swapper.swapouts_freezer</string>
+		<string>vm.compressor.swapper.swapouts_donate</string>
+		<string>vm.compressor.swapper.swapouts_scavenger</string>
+		<string>vm.compressor.swapper.swapouts_darkwake</string>
 	</array>
 	<key>com.apple.storage-data</key>
 	<true/>

```
### BackupAgent2

> `/usr/libexec/BackupAgent2`

```diff

 	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
 	<key>com.apple.coreduetd.allow</key>
 	<true/>
 	<key>com.apple.coretelephony.Identity.get</key>

```
### ContinuityCaptureAgent

> `/usr/libexec/ContinuityCaptureAgent`

```diff

 	<true/>
 	<key>com.apple.private.application-service-browse</key>
 	<true/>
+	<key>com.apple.private.avfoundation.capture.toggle-continuity-capture</key>
+	<true/>
 	<key>com.apple.private.cmio.extension.configuration</key>
 	<true/>
 	<key>com.apple.private.continuitycapture.audioinputprovider</key>

```
### PerfPowerServices

> `/usr/libexec/PerfPowerServices`

```diff

 	<true/>
 	<key>com.apple.private.mcc.datacollection-access</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.memorystatus</key>
 	<true/>
 	<key>com.apple.private.network.ipsec-wake-packet</key>

```
### PerfPowerServicesExtended

> `/usr/libexec/PerfPowerServicesExtended`

```diff

 	<true/>
 	<key>com.apple.private.mcc.datacollection-access</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.memorystatus</key>
 	<true/>
 	<key>com.apple.private.network.statistics</key>

```
### PowerUIAgent

> `/usr/libexec/PowerUIAgent`

```diff

 		<string>com.apple.gridDataServices</string>
 		<string>com.apple.powerui.chargingawarenessnotifications</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.soft-mode</key>
+	<true/>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AGXDeviceUserClient</string>

```
### UserEventAgent

> `/usr/libexec/UserEventAgent`

```diff

 	<true/>
 	<key>com.apple.private.ReportSystemMemory</key>
 	<true/>
+	<key>com.apple.private.accessories.transport-client</key>
+	<true/>
 	<key>com.apple.private.applecredentialmanager.allow</key>
 	<true/>
 	<key>com.apple.private.applecredentialmanager.devicerestrictedmode.allow</key>

```

### 🆕 agentmanagerd

> `/usr/libexec/agentmanagerd`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.AgentManager.agentmanagerd</string>
	<key>com.apple.TapToRadarKit.service-access</key>
	<true/>
	<key>com.apple.duet.activityscheduler.allow</key>
	<true/>
	<key>com.apple.modelmanager.inference</key>
	<true/>
	<key>com.apple.private.biome.read-write</key>
	<array>
		<string>AppleIntelligence.Reporting.Invocation.Step</string>
		<string>GenerativeModels.GenerativeFunctions.Instrumentation</string>
		<string>GenerativeModels.GenerativeFunctions.Events</string>
		<string>GenerativeModels.GenerativeFunctions.ModelIO</string>
	</array>
	<key>com.apple.private.corepersonalization.client.insights</key>
	<true/>
	<key>com.apple.private.corepersonalization.client.workflowExecution</key>
	<true/>
	<key>com.apple.private.generativesearch.client.index</key>
	<true/>
	<key>com.apple.private.generativesearch.client.search</key>
	<true/>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>com.apple.generativelearningplatform</key>
		<dict>
			<key>Search</key>
			<array>
				<string>AutofillExtraction</string>
				<string>Calendar</string>
				<string>Contact</string>
				<string>ExplicitMemory</string>
				<string>FrequentLocation</string>
				<string>Global</string>
				<string>NameInsight</string>
				<string>Mail</string>
				<string>Message</string>
				<string>NLPObservation</string>
				<string>Note</string>
				<string>Reminder</string>
				<string>RoutineHabit</string>
				<string>SensedContextEvent</string>
				<string>SensedContextAugmentedEvent</string>
				<string>SensedContextPattern</string>
				<string>SensedContextPerson</string>
				<string>SensedContextPlace</string>
				<string>SiriTranscript</string>
				<string>SiriTranscriptConversation</string>
				<string>Summary</string>
				<string>UserActivity</string>
				<string>HealthSummary</string>
				<string>FitnessActivityRings</string>
				<string>FitnessMindfulSession</string>
				<string>FitnessWorkout</string>
				<string>HealthCategorySample</string>
				<string>HealthCharacteristics</string>
				<string>HealthClassification</string>
				<string>HealthStatistics</string>
				<string>HealthSleepDaySummary</string>
				<string>HealthStateOfMindSample</string>
				<string>HealthOvernightVitalsSummary</string>
			</array>
			<key>Sets</key>
			<dict>
				<key>App.Intents.IndexedEntity</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
				<key>Cascade.CachedDocument</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>GenerativeLearningPlatform.EchoRecord</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
				<key>GenerativeLearningPlatform.Insight</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
				<key>GenerativeLearningPlatform.SummarizationRecord</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade.sensedcontextevent</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>SensedUserContext.Event</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade.sensedcontexteventenriched</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>SensedUserContext.EventEnriched</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade.sensedcontextpattern</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>SensedUserContext.Pattern</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade.sensedcontextplace</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>SensedUserContext.Place</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
	</dict>
	<key>com.apple.private.sandbox.profile:embedded</key>
	<string>temporary-sandbox</string>
	<key>com.apple.private.security.daemon-container</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServicePhotos</string>
		<string>kTCCServiceAddressBook</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-write</key>
	<array>
		<string>/private/var/mobile/Library/SearchManager/</string>
		<string>/tmp/com.apple.agentmanager/</string>
		<string>/private/var/mobile/Library/generativelearningd/</string>
		<string>/private/var/mobile/Library/Application Support/GenerativeLearningPlatform/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.duetactivityscheduler</string>
		<string>com.apple.modelcatalog.catalog</string>
		<string>com.apple.modelmanager</string>
		<string>com.apple.TapToRadarKit.service</string>
		<string>com.apple.corepersonalization.server.workflowExecution</string>
		<string>com.apple.corepersonalization.server.insights</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.health.shared</string>
	</array>
	<key>com.apple.security.hardened-process</key>
	<true/>
	<key>com.apple.security.hardened-process.checked-allocations</key>
	<true/>
	<key>com.apple.security.network.client</key>
	<true/>
	<key>com.apple.security.ts.daemon-container</key>
	<true/>
	<key>com.apple.security.ts.tmpdir</key>
	<string>com.apple.agentmanager</string>
	<key>com.apple.trial.client</key>
	<array>
		<string>SSP_HEALTH_CONFIG</string>
	</array>
	<key>com.apple.usermanagerd.persona.fetch</key>
	<true/>
</dict>
</plist>

```
### aidearlyboot

> `/usr/libexec/aidearlyboot`

```diff

 	<string>com.apple.aidearlyboot</string>
 	<key>com.apple.system.diagnostics.iokit-properties</key>
 	<true/>
-	<key>keychain-access-groups</key>
-	<array>
-		<string>apple</string>
-	</array>
 	<key>platform-application</key>
 	<true/>
 	<key>seatbelt-profiles</key>

```
### airplayd

> `/usr/libexec/airplayd`

```diff

 	<true/>
 	<key>com.apple.PairingManager.Read</key>
 	<true/>
+	<key>com.apple.PairingManager.RemovePeer</key>
+	<true/>
 	<key>com.apple.PairingManager.Write</key>
 	<true/>
 	<key>com.apple.QuartzCore.displayable-context</key>

 		<string>SerialNumber</string>
 		<string>UniqueDeviceID</string>
 	</array>
+	<key>com.apple.private.accessories.transport-client</key>
+	<true/>
 	<key>com.apple.private.applemediaservices</key>
 	<true/>
+	<key>com.apple.private.audio.driver.extrinsic.registration</key>
+	<true/>
 	<key>com.apple.private.carkit</key>
 	<true/>
 	<key>com.apple.private.carkit.carconnectiontime</key>
 	<true/>
 	<key>com.apple.private.carkit.dnd</key>
 	<true/>
+	<key>com.apple.private.coreaudio.borrowaudiosession.allow</key>
+	<true/>
 	<key>com.apple.private.coreaudio.mxsessionPropertyPipe</key>
 	<true/>
 	<key>com.apple.private.coremedia.pidinheritance.allow</key>
 	<true/>
 	<key>com.apple.private.corewifi</key>
 	<true/>
+	<key>com.apple.private.darwin-notification.restrict-post.AirPlay.DACP.mutetoggle</key>
+	<true/>
+	<key>com.apple.private.darwin-notification.restrict-post.AirPlay.DACP.volumedown</key>
+	<true/>
+	<key>com.apple.private.darwin-notification.restrict-post.AirPlay.DACP.volumeup</key>
+	<true/>
 	<key>com.apple.private.driverkit.driver-access</key>
 	<array>
 		<string>com.apple.private.wifi.driverkit</string>

```
### announced

> `/usr/libexec/announced`

```diff

 		<string>com.apple.assistant.multiuser.service.remora</string>
 		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.siri.VoiceShortcuts.xpc</string>
+		<string>com.apple.userprofiles</string>
+		<string>com.apple.corespeech.corespeechd.xpc</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### anomalydetectiond

> `/usr/libexec/anomalydetectiond`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.anomalydetectiond</string>
+	<key>com.apple.CommCenter.fine-grained</key>
+	<array>
+		<string>spi</string>
+	</array>
 	<key>com.apple.aop.fastpath.user-client</key>
 	<dict>
 		<key>AHAFp</key>

 	</array>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
+	<key>com.apple.private.system-keychain</key>
+	<true/>
 	<key>com.apple.private.tcc.manager.access.read</key>
 	<array>
 		<string>kTCCServiceAll</string>

 		<string>com.apple.mobileassetd.v2</string>
 		<string>com.apple.siri.uaf.subscription.service</string>
 		<string>com.apple.mobileactivationd</string>
+		<string>com.apple.frontboard.systemappservices</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### appleaccountd

> `/usr/libexec/appleaccountd`

```diff

 	<true/>
 	<key>com.apple.bluetooth.system</key>
 	<true/>
+	<key>com.apple.cdp.followup</key>
+	<true/>
 	<key>com.apple.cdp.recovery</key>
 	<true/>
 	<key>com.apple.cdp.recoverykey</key>
 	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
 	<key>com.apple.cdp.walrus</key>
 	<true/>
 	<key>com.apple.cdp.walrus.pcskeys</key>

```

### 🆕 appledepthd

> `/usr/libexec/appledepthd`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.private.sandbox.profile:embedded</key>
	<string>temporary-sandbox</string>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_AppleDepth_MLModel/purpose_auto/</string>
		<string>/private/var/MobileAsset/AssetsV2/locks/com.apple.UnifiedAssetFramework/com.apple.AppleDepth.MLModel/shared_locks/</string>
		<string>/private/var/db/assetsubscriptiond/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.siri.uaf.subscription.service</string>
	</array>
	<key>com.apple.security.ts.asset-access</key>
	<true/>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```
### appleh16camerad

> `/usr/libexec/appleh16camerad`

```diff

 	<true/>
 	<key>com.apple.private.ZhuGeSupport.CopyValue</key>
 	<true/>
+	<key>com.apple.private.camera.isp-setfile-load</key>
+	<true/>
 	<key>com.apple.private.cmio.extension.configuration</key>
 	<true/>
 	<key>com.apple.private.tcc.manager.check-by-audit-token</key>

```
### asktod

> `/usr/libexec/asktod`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>adi-client</key>
+	<string>2132707621</string>
 	<key>com.apple.accounts.appleaccount.fullaccess</key>
 	<true/>
+	<key>com.apple.ams.bag</key>
+	<true/>
 	<key>com.apple.askto.extension.host</key>
 	<true/>
 	<key>com.apple.asktod.responseBroadcasting</key>

 	<true/>
 	<key>com.apple.imagent</key>
 	<true/>
+	<key>com.apple.itunesstored.private</key>
+	<true/>
+	<key>com.apple.keystore.absinthe</key>
+	<true/>
+	<key>com.apple.keystore.sik.access</key>
+	<true/>
 	<key>com.apple.people.legacy.service.extension</key>
 	<true/>
+	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
+	<array>
+		<string>UniqueDeviceID</string>
+		<string>SerialNumber</string>
+	</array>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.applemediaservices</key>
+	<true/>
 	<key>com.apple.private.biome.client-identifier</key>
 	<string>com.apple.asktod</string>
 	<key>com.apple.private.biome.read-only</key>

 	<array>
 		<string>/Library/com.apple.asktod/</string>
 		<string>/Library/Caches/com.apple.asktod/</string>
+		<string>/Library/HTTPStorages/</string>
+		<string>/Library/com.apple.AppleMediaServices/PersistedBags/</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>

 		<string>com.apple.usernotifications.listener</string>
 		<string>com.apple.family.ageRange.xpc</string>
 		<string>com.apple.ScreenTimeSettingsAgent.private</string>
+		<string>com.apple.mobile.keybagd.xpc</string>
+		<string>com.apple.fairplayd.versioned</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

 	<string>com.apple.asktod</string>
 	<key>com.apple.springboard.remote-alert</key>
 	<true/>
+	<key>com.apple.store.ams.bag</key>
+	<true/>
+	<key>fairplay-client</key>
+	<string>511712240</string>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>apple</string>

```
### assessmentagent

> `/usr/libexec/assessmentagent`

```diff

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/mobile/Library/UserConfigurationProfiles/</string>
+		<string>/private/var/mobile/Library/studentd/isLockedToMultipleApps</string>
+	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/WebClips/</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>

```
### atc

> `/usr/libexec/atc`

```diff

 	<true/>
 	<key>com.apple.symptoms.NetworkOfInterest</key>
 	<true/>
+	<key>com.apple.voicememod.client</key>
+	<true/>
 	<key>fairplay-client</key>
 	<integer>177554772</integer>
 	<key>keychain-access-groups</key>

```
### audioanalyticsd

> `/usr/libexec/audioanalyticsd`

```diff

 	<array>
 		<string>com.apple.MobileAsset.AudioAnalytics</string>
 	</array>
+	<key>com.apple.private.attentionawareness</key>
+	<true/>
 	<key>com.apple.private.biome.client-identifier</key>
 	<string>com.apple.coreaudio</string>
 	<key>com.apple.private.biome.writer</key>

 		<string>com.apple.usernotifications.usernotificationservice</string>
 		<string>com.apple.ctcategories.service</string>
 		<string>com.apple.account.AppleAccount</string>
+		<string>com.apple.backlightd</string>
+		<string>com.apple.AttentionAwareness</string>
+		<string>com.apple.iohideventsystem</string>
 	</array>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>

 	<array>
 		<string>com.apple.server.bluetooth.general.xpc</string>
 	</array>
+	<key>com.apple.security.temporary-exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.assistant.backedup</string>
+	</array>
 	<key>com.apple.security.temporary-exception.shared-preference.read-write</key>
 	<array>
 		<string>com.apple.CloudSubscriptionFeatures.optIn</string>

```
### audiomxd

> `/usr/libexec/audiomxd`

```diff

 			<dict/>
 		</dict>
 	</dict>
+	<key>com.apple.aop.hid-driver.hid-service.cma</key>
+	<true/>
 	<key>com.apple.aop.hid-driver.user-client</key>
 	<dict>
 		<key>cma</key>

 	<true/>
 	<key>com.apple.security.ts.power-assertions</key>
 	<true/>
+	<key>com.apple.security.ts.read-any-bundle</key>
+	<true/>
 	<key>com.apple.security.ts.springboard-services</key>
 	<true/>
 	<key>com.apple.security.ts.system-info</key>

```
### avconferenced

> `/usr/libexec/avconferenced`

```diff

 	<array>
 		<string>com.apple.MobileAsset.VoiceTriggerAssets</string>
 	</array>
+	<key>com.apple.private.audio.driver.extrinsic.registration</key>
+	<true/>
 	<key>com.apple.private.audiotranscriptionanalysis.serverhost</key>
 	<true/>
 	<key>com.apple.private.audiotranscriptionanalysisclient</key>

 	<array>
 		<string>analysis</string>
 	</array>
-	<key>com.apple.private.speechtranslation.serverhost</key>
-	<true/>
 	<key>com.apple.private.speechtranslationclient</key>
 	<true/>
 	<key>com.apple.private.spindump.generatespindump</key>

```
### backboardd

> `/usr/libexec/backboardd`

```diff

 	<true/>
 	<key>com.apple.backboardd.replacesystemapp</key>
 	<true/>
+	<key>com.apple.backlight.allowsActivationObservation</key>
+	<true/>
 	<key>com.apple.backlight.allowsPerformingEventObservation</key>
 	<true/>
 	<key>com.apple.bluetooth.system</key>

 	<true/>
 	<key>com.apple.private.accessories.showallconnections</key>
 	<true/>
+	<key>com.apple.private.accessories.transport-client</key>
+	<true/>
 	<key>com.apple.private.aea.haptics.user-access</key>
 	<true/>
 	<key>com.apple.private.allow-explicit-graphics-priority</key>

```
### batteryintelligenced

> `/usr/libexec/batteryintelligenced`

```diff

 		<string>BATTERYINTELLIGENCE_BHF</string>
 		<string>BATTERYINTELLIGENCE_BATTERY_ANALYSIS</string>
 		<string>BATTERYINTELLIGENCE_BATTERY_ANALYSIS_TTL</string>
+		<string>BATTERYINTELLIGENCE_TLC</string>
 	</array>
 	<key>platform-application</key>
 	<true/>

```

### 🆕 bioconvenienced

> `/usr/libexec/bioconvenienced`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.keystore.convenience-bio</key>
	<true/>
	<key>com.apple.keystore.device</key>
	<true/>
	<key>com.apple.keystore.sik.access</key>
	<true/>
	<key>com.apple.mkb.usersession.info</key>
	<true/>
	<key>com.apple.perceptiond.access</key>
	<dict>
		<key>perception</key>
		<true/>
	</dict>
	<key>com.apple.private.exclaves.conclave-host</key>
	<true/>
</dict>
</plist>

```
### biomesyncd

> `/usr/libexec/biomesyncd`

```diff

 	<true/>
 	<key>com.apple.duet.activityscheduler.allow</key>
 	<true/>
-	<key>com.apple.intelligenceplatform.Coordination</key>
-	<true/>
 	<key>com.apple.private.appleaccount.app-hidden-from-icloud-settings</key>
 	<true/>
 	<key>com.apple.private.aps-connection-initiate</key>

 		<string>com.apple.cloudd</string>
 		<string>com.apple.apsd</string>
 		<string>com.apple.identityservicesd.embedded.auth</string>
-		<string>com.apple.intelligenceplatform.Coordination</string>
 		<string>com.apple.SetStoreUpdateService</string>
 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.biome.access.system</string>
+		<string>com.apple.biome.compute.source</string>
+		<string>com.apple.biome.compute.source.user</string>
 		<string>com.apple.userprofiles</string>
 		<string>com.apple.intelligencetasksd.sets.Maintenance</string>
 	</array>

```
### cameracaptured

> `/usr/libexec/cameracaptured`

```diff

 	<true/>
 	<key>com.apple.aop.hid-driver.user-client</key>
 	<dict>
+		<key>cma</key>
+		<dict>
+			<key>send-command</key>
+			<dict/>
+		</dict>
 		<key>crane</key>
 		<dict>
 			<key>send-command</key>

 		<string>com.apple.replaykit.AudioConferenceControlCenterModule</string>
 		<string>com.apple.replaykit.VideoConferenceControlCenterModule</string>
 	</array>
+	<key>com.apple.private.coreaudio.borrowaudiosession.allow</key>
+	<true/>
 	<key>com.apple.private.coreaudio.mxsessionPropertyPipe</key>
 	<true/>
 	<key>com.apple.private.coreaudio.viewInterruptorName.allow</key>

 	<true/>
 	<key>com.apple.private.mediaexperience.cleanvoice.allow</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow</key>
+	<true/>
 	<key>com.apple.private.mediaexperience.suppressregionalcamerasystemsoundbehavior.allow</key>
 	<true/>
 	<key>com.apple.private.privacy.accounting.write</key>

```
### caraccessoryd

> `/usr/libexec/caraccessoryd`

```diff

 	<true/>
 	<key>com.apple.runningboard.launchprocess</key>
 	<true/>
+	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
+	<array>
+		<string>/Library/CarPlay/caraccessoryd/</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.biome.access.system</string>

```
### carkitd

> `/usr/libexec/carkitd`

```diff

 	<true/>
 	<key>com.apple.private.accessories.showallconnections</key>
 	<true/>
+	<key>com.apple.private.accessories.transport-client</key>
+	<true/>
 	<key>com.apple.private.assets.accessible-asset-types</key>
 	<array>
 		<string>com.apple.MobileAsset.CarDDPAssets</string>

```
### ciphermld

> `/usr/libexec/ciphermld`

```diff

 	<true/>
 	<key>com.apple.application-identifier</key>
 	<string>com.apple.ciphermld</string>
+	<key>com.apple.developer.default-data-protection</key>
+	<string>NSFileProtectionCompleteUntilFirstUserAuthentication</string>
 	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
 	<string>com.apple.ciphermld</string>
 	<key>com.apple.duet.activityscheduler.allow</key>

```
### companiond

> `/usr/libexec/companiond`

```diff

 	<true/>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
+	<key>com.apple.frontboardservices.display-layout-monitor</key>
+	<true/>
 	<key>com.apple.homekit.private-spi-access</key>
 	<true/>
 	<key>com.apple.linkd.registry</key>

 	<true/>
 	<key>com.apple.private.bmk.allow</key>
 	<true/>
+	<key>com.apple.private.cloudkit.customAccounts</key>
+	<true/>
 	<key>com.apple.private.cloudkit.serviceNameForContainerMap</key>
 	<dict>
 		<key>com.apple.CompanionServices</key>

 	<array>
 		<string>access-call-capabilities</string>
 	</array>
+	<key>com.apple.usermanagerd.persona.fetch</key>
+	<true/>
 	<key>fairplay-client</key>
 	<string>1445028844</string>
 	<key>keychain-access-groups</key>

```

### 🆕 conversationd

> `/usr/libexec/conversationd`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.conversationd</string>
	<key>aps-environment</key>
	<string>Production</string>
	<key>com.apple.AudioAccessoryServices</key>
	<true/>
	<key>com.apple.PerfPowerServices.data-donation</key>
	<true/>
	<key>com.apple.TextUnderstanding.process</key>
	<true/>
	<key>com.apple.accounts.appleaccount.fullaccess</key>
	<true/>
	<key>com.apple.accounts.idms.fullaccess</key>
	<true/>
	<key>com.apple.appprotectiond.read.access</key>
	<true/>
	<key>com.apple.generativeexperiences.agentSessionStore</key>
	<true/>
	<key>com.apple.mediaremote.remote-control-discovery</key>
	<true/>
	<key>com.apple.modelcatalog.full-access</key>
	<true/>
	<key>com.apple.modelmanager.inference</key>
	<true/>
	<key>com.apple.nano.nanoregistry</key>
	<true/>
	<key>com.apple.nano.nanoregistry.generalaccess</key>
	<true/>
	<key>com.apple.networkrelay.deviceMonitor</key>
	<true/>
	<key>com.apple.networkrelay.devicePreferences</key>
	<true/>
	<key>com.apple.networkrelay.devices.read</key>
	<true/>
	<key>com.apple.private.application-service-browse</key>
	<true/>
	<key>com.apple.private.biome.client-identifier</key>
	<string>com.apple.reverie</string>
	<key>com.apple.private.biome.read-write</key>
	<array>
		<string>GenerativeModels.GenerativeFunctions.Instrumentation</string>
		<string>GenerativeModels.GenerativeFunctions.Events</string>
		<string>GenerativeModels.GenerativeFunctions.ModelIO</string>
	</array>
	<key>com.apple.private.coreservices.canmaplsdatabase</key>
	<true/>
	<key>com.apple.private.device-configuration.effective-configuration-ids.read</key>
	<array>
		<string>com.apple.AudioIntelligence</string>
	</array>
	<key>com.apple.private.exclaves.conclave-host</key>
	<true/>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>ConversationCaptureContextCollection</key>
		<dict>
			<key>Streams</key>
			<array>
				<string>App.InFocus</string>
				<string>Siri.Execution</string>
			</array>
		</dict>
	</dict>
	<key>com.apple.private.managed-settings.effective-read</key>
	<true/>
	<key>com.apple.private.security.storage.os_eligibility.readonly</key>
	<true/>
	<key>com.apple.private.sessionkit.custom-platter-target</key>
	<true/>
	<key>com.apple.private.sessionkit.customPushProcessIdentifier</key>
	<true/>
	<key>com.apple.private.sessionkit.sessionRequest</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceCalendar</string>
	</array>
	<key>com.apple.private.tcc.manager.access.read</key>
	<array>
		<string>kTCCServiceSiriAccess</string>
	</array>
	<key>com.apple.private.trustedclocking.workloop-control</key>
	<true/>
	<key>com.apple.private.usernotifications.bundle-identifiers</key>
	<array>
		<string>com.apple.campo</string>
	</array>
	<key>com.apple.relevanced.AudioUnderstanding.live-rewind</key>
	<true/>
	<key>com.apple.relevanced.AudioUnderstanding.recap</key>
	<true/>
	<key>com.apple.security.application-groups</key>
	<array>
		<string>group.com.apple.reverie</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/mobile/Library/com.apple.ManagedSettings/EffectiveSettings.plist</string>
		<string>/private/var/mobile/Library/com.apple.modelcatalog/</string>
		<string>/private/var/db/os_eligibility/eligibility.plist</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-write</key>
	<array>
		<string>com.apple.RelevancePlatform.AudioUnderstanding</string>
		<string>/private/var/mobile/tmp/</string>
		<string>/dev/exfiltration-adc-conversatio</string>
	</array>
	<key>com.apple.security.exception.iokit-user-client-class</key>
	<array>
		<string>TrustedClockingUserClient</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.private.sessionkit.customPushProcessIdentifier</string>
		<string>com.apple.relevanced.AudioUnderstanding</string>
		<string>com.apple.modelmanager</string>
		<string>com.apple.generativeexperiences.agentSessionStore</string>
		<string>com.apple.nanoprefsync</string>
		<string>com.apple.biome.access.user</string>
		<string>com.apple.biome.compute.publisher.service.user</string>
		<string>com.apple.deviceconfigurationd.consumer</string>
		<string>com.apple.mediaremoted.xpc</string>
		<string>com.apple.AudioAccessoryServices</string>
		<string>com.apple.appprotectiond.read</string>
		<string>com.apple.tccd</string>
		<string>com.apple.accountsd.accountmanager</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.RelevancePlatform.AudioUnderstanding</string>
		<string>com.apple.assistant.backedup</string>
		<string>com.apple.demo-settings</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.reverie</string>
		<string>com.apple.EligibilityQuorum</string>
		<string>com.apple.campo</string>
	</array>
	<key>com.apple.security.exception.sysctl.read-only</key>
	<array>
		<string>kern.stackshot_stats</string>
		<string>kern.exclaves_status</string>
		<string>kern.task_conclave</string>
	</array>
	<key>com.apple.security.exception.sysctl.read-write</key>
	<array>
		<string>kern.bootargs</string>
	</array>
	<key>com.apple.security.hardened-process</key>
	<true/>
	<key>com.apple.security.hardened-process.checked-allocations</key>
	<true/>
	<key>com.apple.security.iokit-user-client-class</key>
	<array>
		<string>IOSurfaceRootUserClient</string>
		<string>AGXDeviceUserClient</string>
		<string>TrustedClockingUserClient</string>
	</array>
	<key>com.apple.security.network.client</key>
	<true/>
	<key>com.apple.security.network.server</key>
	<true/>
	<key>com.apple.siri.speakerprofile.embedding.service.xpc</key>
	<true/>
	<key>nano-preferences-read-write</key>
	<true/>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```
### coreduetd

> `/usr/libexec/coreduetd`

```diff

 	<key>com.apple.private.biome.pruner</key>
 	<array>
 		<string>App.RelevantShortcuts</string>
+		<string>App.ExtensionUsage</string>
 		<string>App.InFocus</string>
 		<string>App.Intent</string>
 		<string>FrontBoard.DisplayElement</string>

 	<key>com.apple.private.biome.read-write</key>
 	<array>
 		<string>App.RelevantShortcuts</string>
+		<string>App.ExtensionUsage</string>
 		<string>App.InFocus</string>
 		<string>App.Intent</string>
 		<string>HomeKit.Client.AccessoryControl</string>

 		<string>kTCCServiceAddressBook</string>
 		<string>kTCCServiceWillow</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.xpc.domain-extension</key>
 	<true/>
 	<key>com.apple.proactive.PersonalizationPortrait.Contact</key>

```

### 🆕 corepersonalizationd

> `/usr/libexec/corepersonalizationd`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.CorePersonalization.corepersonalizationd</string>
	<key>com.apple.developer.healthkit</key>
	<true/>
	<key>com.apple.modelmanager.inference</key>
	<true/>
	<key>com.apple.private.agentmanager.client.registration</key>
	<true/>
	<key>com.apple.private.biome.read-write</key>
	<array>
		<string>AppleIntelligence.Reporting.Invocation.Step</string>
		<string>GenerativeModels.GenerativeFunctions.Instrumentation</string>
		<string>GenerativeModels.GenerativeFunctions.Events</string>
		<string>GenerativeModels.GenerativeFunctions.ModelIO</string>
	</array>
	<key>com.apple.private.generativesearch.client.index</key>
	<true/>
	<key>com.apple.private.generativesearch.client.search</key>
	<true/>
	<key>com.apple.private.healthkit</key>
	<true/>
	<key>com.apple.private.healthkit.key-value.local.read-write</key>
	<array>
		<string>com.apple.private.health.healthplans.featureStatus</string>
	</array>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>com.apple.corepersonalization</key>
		<dict>
			<key>Search</key>
			<array>
				<string>AutofillExtraction</string>
				<string>Calendar</string>
				<string>Contact</string>
				<string>ExplicitMemory</string>
				<string>FrequentLocation</string>
				<string>Global</string>
				<string>NameInsight</string>
				<string>Mail</string>
				<string>Message</string>
				<string>NLPObservation</string>
				<string>Note</string>
				<string>Reminder</string>
				<string>RoutineHabit</string>
				<string>SensedContextEvent</string>
				<string>SensedContextAugmentedEvent</string>
				<string>SensedContextPattern</string>
				<string>SensedContextPerson</string>
				<string>SensedContextPlace</string>
				<string>SiriTranscript</string>
				<string>SiriTranscriptConversation</string>
				<string>Summary</string>
				<string>UserActivity</string>
				<string>HealthSummary</string>
				<string>FitnessActivityRings</string>
				<string>FitnessMindfulSession</string>
				<string>FitnessWorkout</string>
				<string>HealthCategorySample</string>
				<string>HealthCharacteristics</string>
				<string>HealthClassification</string>
				<string>HealthStatistics</string>
				<string>HealthSleepDaySummary</string>
				<string>HealthStateOfMindSample</string>
				<string>HealthOvernightVitalsSummary</string>
			</array>
			<key>Sets</key>
			<dict>
				<key>App.Intents.IndexedEntity</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
				<key>Cascade.CachedDocument</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>CorePersonalization.EchoRecord</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
				<key>CorePersonalization.SummarizationRecord</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
				<key>GenerativeLearningPlatform.Insight</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade.healthmeasurement</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>Fitness.ActivityRings</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
				<key>Fitness.MindfulSession</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
				<key>Fitness.Workout</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
				<key>Health.Measurement</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade.sensedcontextevent</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>SensedUserContext.Event</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade.sensedcontexteventenriched</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>SensedUserContext.EventEnriched</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade.sensedcontextpattern</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>SensedUserContext.Pattern</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade.sensedcontextperson</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>SensedUserContext.Person</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
		<key>com.apple.generativelearningplatform.cascade.sensedcontextplace</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>SensedUserContext.Place</key>
				<dict>
					<key>mode</key>
					<string>read-only</string>
				</dict>
			</dict>
		</dict>
	</dict>
	<key>com.apple.private.sandbox.profile:embedded</key>
	<string>temporary-sandbox</string>
	<key>com.apple.private.security.daemon-container</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServicePhotos</string>
		<string>kTCCServiceAddressBook</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-write</key>
	<array>
		<string>/private/var/mobile/Library/CorePersonalization/</string>
		<string>/tmp/com.apple.corepersonalization/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.agentmanager.server.registration</string>
		<string>com.apple.modelcatalog.catalog</string>
		<string>com.apple.modelmanager</string>
		<string>com.apple.mediaanalysisd.service.public</string>
		<string>com.apple.generativesearch.server.search</string>
		<string>com.apple.contactsd</string>
		<string>com.apple.lsd.modifydb</string>
		<string>com.apple.biome.access.user</string>
		<string>com.apple.biome.access.system</string>
		<string>com.apple.biome.compute.source.user</string>
		<string>com.apple.SetStoreUpdateService</string>
		<string>com.apple.healthd.server</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.health.shared</string>
	</array>
	<key>com.apple.security.network.client</key>
	<true/>
	<key>com.apple.security.ts.daemon-container</key>
	<true/>
	<key>com.apple.security.ts.tmpdir</key>
	<string>com.apple.corepersonalization</string>
</dict>
</plist>

```
### dasd

> `/usr/libexec/dasd`

```diff

 	<true/>
 	<key>com.apple.accounts.appleaccount.fullaccess</key>
 	<true/>
+	<key>com.apple.batteryintelligenced.thermalprediction-read</key>
+	<true/>
 	<key>com.apple.bulletinboard.dataprovider</key>
 	<true/>
 	<key>com.apple.companionappd.connect.allow</key>

 	<true/>
 	<key>com.apple.powerd.lowpowermode.allow</key>
 	<true/>
+	<key>com.apple.powerui.smartcharging</key>
+	<true/>
 	<key>com.apple.private.CacheDelete</key>
 	<array>
 		<string>PURGEABLE_ENTITLEMENT</string>

 		<string>App.Install</string>
 		<string>Device.Power.PluggedIn</string>
 		<string>Device.KeybagLocked</string>
+		<string>Device.Wireless.NFCTag</string>
+		<string>Media.NowPlaying</string>
+		<string>CarPlay.Connected</string>
+		<string>Device.Activity.Prediction</string>
+		<string>Device.Wireless.WiFi</string>
+		<string>Device.Wireless.AirplaneMode</string>
+		<string>Device.Wireless.CellularAvailabilityStatus</string>
+		<string>Device.Wireless.ConnectivityContext</string>
+		<string>App.LocationActivity</string>
 	</array>
 	<key>com.apple.private.biome.read-write</key>
 	<array>

 				<string>App.InFocus</string>
 			</array>
 		</dict>
+		<key>DuetActivitySchedulerDataCollection</key>
+		<dict>
+			<key>Streams</key>
+			<array>
+				<string>App.InFocus</string>
+				<string>App.LocationActivity</string>
+			</array>
+		</dict>
 		<key>DuetActivitySchedulerWidgetRefresh</key>
 		<dict>
 			<key>Streams</key>

 			</array>
 		</dict>
 	</dict>
+	<key>com.apple.private.iokit.batterydataprecise</key>
+	<true/>
 	<key>com.apple.private.kernel.get-task-allow</key>
 	<true/>
 	<key>com.apple.private.kernel.global-proc-info</key>

 	<true/>
 	<key>com.apple.private.network.socket-delegate</key>
 	<true/>
+	<key>com.apple.private.powersource-read</key>
+	<true/>
 	<key>com.apple.private.systemstats.analysis-client</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

 		<string>com.apple.griddatad.registration</string>
 		<string>com.apple.biome.ContextSync</string>
 		<string>com.apple.biomesyncd.sync</string>
+		<string>com.apple.batteryintelligenced.thermalprediction</string>
+		<string>com.apple.powerui.smartChargeManager</string>
 	</array>
 	<key>com.apple.security.exception.process-info</key>
 	<true/>

 		<string>COREOS_DAS</string>
 		<string>COREOS_APRS</string>
 		<string>COREOS_CLAS</string>
+		<string>COREOS_DRM_APRS</string>
 	</array>
 	<key>platform-application</key>
 	<true/>

```
### demod

> `/usr/libexec/demod`

```diff

 	<true/>
 	<key>com.apple.private.CoreAuthentication.SPI</key>
 	<true/>
+	<key>com.apple.private.FileIndexer.client</key>
+	<true/>
 	<key>com.apple.private.InstallCoordination.allowed</key>
 	<true/>
 	<key>com.apple.private.InstallCoordination.ignoreRestrictions</key>

 	</dict>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.corespotlight.internal</key>
+	<true/>
 	<key>com.apple.private.corewifi</key>
 	<true/>
 	<key>com.apple.private.corewifi.keychain</key>

```
### demod_helper

> `/usr/libexec/demod_helper`

```diff

 	<true/>
 	<key>com.apple.private.apfs.revert-to-snapshot</key>
 	<true/>
+	<key>com.apple.private.applesmc.user-access</key>
+	<true/>
 	<key>com.apple.private.iokit.ddl-write</key>
 	<true/>
 	<key>com.apple.private.security.datavault.controller</key>

 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AppleAPFSUserClient</string>
+		<string>AppleSMCClient</string>
 	</array>
 	<key>com.apple.security.system-container</key>
 	<true/>

```
### deviceaccessd

> `/usr/libexec/deviceaccessd`

```diff

 	<true/>
 	<key>com.apple.developer.media-device-discovery-extension</key>
 	<true/>
+	<key>com.apple.duet.activityscheduler.allow</key>
+	<true/>
 	<key>com.apple.private.appstorecomponents</key>
 	<true/>
 	<key>com.apple.private.appstorecomponents.media-client-id</key>

 		<string>kTCCServiceAccessoryWiFiNetworkSharing</string>
 		<string>kTCCServiceBluetoothAlways</string>
 		<string>kTCCServiceAudioAccessoryHeadTrackData</string>
+		<string>kTCCServiceAccessoryWorker</string>
+		<string>kTCCServiceAccessoryWorkerGPU</string>
 	</array>
 	<key>com.apple.private.tcc.manager.access.read</key>
 	<array>

 		<string>kTCCServiceAccessoryWiFiNetworkSharing</string>
 		<string>kTCCServiceBluetoothAlways</string>
 		<string>kTCCServiceAudioAccessoryHeadTrackData</string>
+		<string>kTCCServiceAccessoryWorker</string>
+		<string>kTCCServiceAccessoryWorkerGPU</string>
 	</array>
 	<key>com.apple.private.tcc.manager.service-override.modify</key>
 	<array>

 	</array>
 	<key>com.apple.private.validated-resolver</key>
 	<true/>
+	<key>com.apple.runningboard.extensionkit</key>
+	<true/>
 	<key>com.apple.runningboard.process-state</key>
 	<true/>
 	<key>com.apple.runningboard.terminateprocess</key>

```
### diagnosticextensionsd

> `/usr/libexec/diagnosticextensionsd`

```diff

 	<key>com.apple.private.security.restricted-application-groups</key>
 	<array>
 		<string>group.com.apple.feedback</string>
+		<string>group.com.apple.diagnosticextensionsd</string>
 	</array>
 	<key>com.apple.private.security.storage.AppDataContainers</key>
 	<true/>

 	<key>com.apple.security.application-groups</key>
 	<array>
 		<string>group.com.apple.feedback</string>
+		<string>group.com.apple.diagnosticextensionsd</string>
 	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>

 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
 		<string>group.com.apple.feedback</string>
+		<string>group.com.apple.diagnosticextensionsd</string>
 		<string>com.apple.enhanced-logging-state</string>
 		<string>com.apple.diagnosticextensionsd</string>
 		<string>com.apple.DiagnosticExtensions.extensionTracker</string>

```
### diagnosticscheckupd

> `/usr/libexec/diagnosticscheckupd`

```diff

 	<true/>
 	<key>com.apple.DiagnosticsKit.reportmanager</key>
 	<true/>
+	<key>com.apple.HomePodDisplay</key>
+	<true/>
 	<key>com.apple.application-identifier</key>
 	<string>com.apple.diagnosticscheckupd</string>
+	<key>com.apple.backlight.force_active_assertion</key>
+	<true/>
+	<key>com.apple.backlight.prevent_idle_assertion</key>
+	<true/>
 	<key>com.apple.developer.homekit</key>
 	<true/>
 	<key>com.apple.developer.pluginkit.provide-environment</key>
 	<true/>
+	<key>com.apple.idle-timer-services</key>
+	<true/>
+	<key>com.apple.mobileactivationd.device-identifiers</key>
+	<true/>
+	<key>com.apple.mobileactivationd.spi</key>
+	<true/>
 	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
 	<array>
 		<string>SysCfg</string>

 	</array>
 	<key>com.apple.private.aps-connection-initiate</key>
 	<true/>
+	<key>com.apple.private.corerepair.attestation</key>
+	<true/>
+	<key>com.apple.private.corerepair.diagnostics-delegate</key>
+	<true/>
+	<key>com.apple.private.corerepair.xpc</key>
+	<true/>
 	<key>com.apple.private.ids.messaging</key>
 	<array>
 		<string>com.apple.private.alloy.diagnosticscheckupd</string>

 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.identityservicesd.embedded.auth</string>
+		<string>com.apple.HomePodDisplayService.xpc</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### dietappleh16camerad

> `/usr/libexec/dietappleh16camerad`

```diff

 	<true/>
 	<key>com.apple.private.ZhuGeSupport.CopyValue</key>
 	<true/>
+	<key>com.apple.private.camera.isp-setfile-load</key>
+	<true/>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AGXCommandQueue</string>

```
### duetexpertd

> `/usr/libexec/duetexpertd`

```diff

 	<true/>
 	<key>com.apple.private.WebClips.read-write</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.assets.accessible-asset-types</key>

```
### feedbackd

> `/usr/libexec/feedbackd`

```diff

 	</array>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
+		<key>FeedbackDonationBulkDelete</key>
+		<dict>
+			<key>Streams</key>
+			<array>
+				<string>Feedback.TextToTextEvaluationData</string>
+				<string>Feedback.TextToImageEvaluationData</string>
+				<string>Feedback.TextImageToImageEvaluationData</string>
+			</array>
+		</dict>
 		<key>FeedbackDonationFetch</key>
 		<dict>
 			<key>Streams</key>

 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array>
 		<string>/private/var/db/com.apple.countryd/</string>
+		<string>/AppleInternal/Library/Application Support/com.apple.feedback/</string>
 	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/Cookies/</string>
 		<string>/Library/HTTPStorages/com.apple.feedbackd/</string>
+		<string>/tmp/</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>

```
### gamed

> `/usr/libexec/gamed`

```diff

 	<key>com.apple.private.appstored</key>
 	<array>
 		<string>IAPHistory</string>
+		<string>Library</string>
+		<string>PurchaseHistory</string>
 	</array>
 	<key>com.apple.private.aps-connection-initiate</key>
 	<true/>

 	<true/>
 	<key>com.apple.private.nsurlsession.impersonate</key>
 	<true/>
-	<key>com.apple.private.screen-time</key>
+	<key>com.apple.private.screen-time-settings</key>
 	<true/>
 	<key>com.apple.private.security.daemon-container</key>
 	<true/>

 		<string>com.apple.identityservicesd.embedded.auth</string>
 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.GameOverlayUI</string>
-		<string>com.apple.ScreenTimeAgent.exception</string>
+		<string>com.apple.ScreenTimeSettingsAgent.private</string>
 	</array>
 	<key>com.apple.security.exception.mach-register.global-name</key>
 	<array>

 	<true/>
 	<key>com.apple.surfboard.CFUserNotification</key>
 	<true/>
+	<key>com.apple.symptom_analytics.query</key>
+	<true/>
+	<key>com.apple.symptoms.NetworkOfInterest</key>
+	<true/>
 	<key>com.apple.telephony.cupolicy-monitor-access</key>
 	<true/>
 	<key>com.apple.telephony.cupolicy-rw-access</key>

```
### gamesaved

> `/usr/libexec/gamesaved`

```diff

 	<string>com.apple.gamesaved</string>
 	<key>com.apple.authkit.client.internal</key>
 	<true/>
+	<key>com.apple.fileprovider.iwork-collaboration-messaging</key>
+	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
 	<key>com.apple.private.librarian.container-proxy</key>

```
### hybridsearchd

> `/usr/libexec/hybridsearchd`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.hybridsearchd</string>
-	<key>com.apple.Contacts.database-allow</key>
-	<true/>
 	<key>com.apple.TapToRadarKit.service-access</key>
 	<true/>
 	<key>com.apple.mediaanalysisd.client</key>

 				</dict>
 			</dict>
 		</dict>
+		<key>com.apple.GenerativeSearch.FitnessIntelligenceDonationStore</key>
+		<dict>
+			<key>Sets</key>
+			<dict>
+				<key>Fitness.ActivityRings</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+				<key>Fitness.MindfulSession</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+				<key>Fitness.Workout</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+			</dict>
+		</dict>
 		<key>com.apple.GenerativeSearch.GLPTestDonationStore</key>
 		<dict>
 			<key>Sets</key>

 				</dict>
 			</dict>
 		</dict>
+		<key>com.apple.GenerativeSearch.HealthKitDonationStore</key>
+		<dict>
+			<key>Sets</key>
+			<dict>
+				<key>Health.Measurement</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+			</dict>
+		</dict>
 		<key>com.apple.GenerativeSearch.InsightEntity</key>
 		<dict>
 			<key>Sets</key>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>Cascade.CachedDocument</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 			</dict>
 		</dict>
 		<key>com.apple.GenerativeSearch.RemindersDonationStore</key>

 				</dict>
 			</dict>
 		</dict>
+		<key>com.apple.GenerativeSearch.SiriRecapDonationStore</key>
+		<dict>
+			<key>Sets</key>
+			<dict>
+				<key>Cascade.CachedDocument</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+				<key>Siri.ConversationRecap</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
+			</dict>
+		</dict>
 		<key>com.apple.GenerativeSearch.SiriTranscriptConversationDonationStore</key>
 		<dict>
 			<key>Sets</key>

 				<string>UserActivityInsight</string>
 				<string>VehicleInsight</string>
 				<string>PersonInsight</string>
+				<string>MotivatorInsight</string>
+				<string>BarrierInsight</string>
+				<string>ResourceInsight</string>
+				<string>FitnessActivityRings</string>
+				<string>FitnessMindfulSession</string>
+				<string>FitnessWorkout</string>
+				<string>HealthCategorySample</string>
+				<string>HealthCharacteristics</string>
+				<string>HealthClassification</string>
+				<string>HealthStatistics</string>
+				<string>HealthSleepDaySummary</string>
+				<string>HealthStateOfMindSample</string>
+				<string>HealthOvernightVitalsSummary</string>
+				<string>WorkoutPlaceInsight</string>
+				<string>HealthSummaryInsight</string>
 				<string>Mail</string>
 				<string>Message</string>
 				<string>NLPObservation</string>

 				<string>Reminder</string>
 				<string>SiriTranscript</string>
 				<string>SiriTranscriptConversation</string>
+				<string>SiriRecap</string>
 				<string>MailSearchHistory</string>
 				<string>Summary</string>
 				<string>WritingAssistantProfile</string>

 	<true/>
 	<key>com.apple.private.tcc.allow</key>
 	<array>
-		<string>kTCCServiceAddressBook</string>
+		<string>kTCCServiceCalendar</string>
 	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-only</key>
 	<array/>
-	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
-	<array>
-		<string>/Library/Application Support/AddressBook/</string>
-		<string>/Library/AddressBook/</string>
-	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/Caches/com.apple.hybridsearchd/</string>

 	<true/>
 	<key>com.apple.security.hardened-process.checked-allocations</key>
 	<true/>
-	<key>com.apple.security.personal-information.addressbook</key>
+	<key>com.apple.security.personal-information.calendars</key>
 	<true/>
 	<key>com.apple.security.temporary-exception.shared-preference.read-write</key>
 	<array>

```
### icloudmailagent

> `/usr/libexec/icloudmailagent`

```diff

 	<array>
 		<string>com.apple.kvsd</string>
 		<string>com.apple.apsd</string>
+		<string>com.apple.mediaanalysisd.service.public</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### idcredd

> `/usr/libexec/idcredd`

```diff

 	<string>com.apple.coreidv.idcredd</string>
 	<key>com.apple.TapToRadarKit.service-access</key>
 	<true/>
+	<key>com.apple.accounts.appleaccount.fullaccess</key>
+	<true/>
 	<key>com.apple.duet.activityscheduler.allow</key>
 	<true/>
 	<key>com.apple.internal.seserviced.ptattestation</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.accountsd.accountmanager</string>
 		<string>com.apple.passd.library</string>
 		<string>com.apple.mobileactivationd</string>
 		<string>com.apple.seserviced</string>

```
### inboxupdaterd

> `/usr/libexec/inboxupdaterd`

```diff

 	<true/>
 	<key>com.apple.private.diagnosticscheckupd.launch</key>
 	<true/>
+	<key>com.apple.private.iokit.assertonlidclose</key>
+	<true/>
 	<key>com.apple.private.iokit.limitedpower-wakerequest</key>
 	<true/>
 	<key>com.apple.private.iokit.soc-limit</key>

```
### inputanalyticsd

> `/usr/libexec/inputanalyticsd`

```diff

 	<true/>
 	<key>com.apple.backboardd.displayTraits</key>
 	<true/>
+	<key>com.apple.developer.device-information.user-assigned-device-name</key>
+	<true/>
 	<key>com.apple.duet.activityscheduler.allow</key>
 	<true/>
 	<key>com.apple.feedbackd.remote-evaluation</key>

 	<string>com.apple.inputanalyticsd</string>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
+		<key>GeneratedImageFailureReason</key>
+		<dict>
+			<key>Streams</key>
+			<dict>
+				<key>GenerativeExperiences.GeneratedImageFeatures.FailureReason</key>
+				<dict>
+					<key>mode</key>
+					<string>read-write</string>
+				</dict>
+			</dict>
+		</dict>
 		<key>GeneratedImageImageInteraction</key>
 		<dict>
 			<key>Streams</key>

 			</dict>
 		</dict>
 	</dict>
+	<key>com.apple.private.iokit.batterydataprecise</key>
+	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
 	<key>com.apple.private.security.restricted-application-groups</key>

 		<string>com.apple.audioanalyticsd</string>
 		<string>com.apple.audio.AudioSession</string>
 		<string>com.apple.backboard.display.services</string>
+		<string>com.apple.server.bluetooth.le.att.xpc</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

 		<string>com.apple.keyboard.preferences</string>
 		<string>com.apple.suggestions</string>
 		<string>com.apple.assistant.support</string>
+		<string>com.apple.preferences.sounds</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### locationd

> `/usr/libexec/locationd`

```diff

 			<key>send-command</key>
 			<dict/>
 		</dict>
-		<key>orientation_2</key>
-		<dict>
-			<key>send-command</key>
-			<dict/>
-		</dict>
 		<key>pdr</key>
 		<dict>
 			<key>send-command</key>

 	<true/>
 	<key>com.apple.locationd.status</key>
 	<true/>
+	<key>com.apple.locationd.stored_location</key>
+	<true/>
 	<key>com.apple.locationd.time_zone</key>
 	<true/>
 	<key>com.apple.locationd.usage_oracle</key>

 		<string>/private/var/mobile/Library/Preferences/com.apple.workout.features.dormancy.plist</string>
 		<string>/private/var/mobile/Library/Preferences/com.apple.nanolifestyle.sessiontrackerapp.plist</string>
 		<string>/private/var/db/assetsubscriptiond/</string>
+		<string>/private/var/mobile/Library/DeviceRegistry/</string>
 	</array>
 	<key>com.apple.security.exception.files.absolute-path.read-write</key>
 	<array>

 		<string>com.apple.nanolifestyle.privacy</string>
 		<string>com.apple.UnifiedAssetFramework</string>
 		<string>com.apple.workout.features.dormancy</string>
+		<string>com.apple.RelevancePlatform.AudioUnderstanding</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### logd

> `/usr/libexec/logd`

```diff

 	<array>
 		<string>/private/var/db/secureconfig/</string>
 	</array>
+	<key>com.apple.security.exception.iokit-user-client-class</key>
+	<array>
+		<string>AppleThunderboltSATTimeSyncUserClient</string>
+	</array>
 	<key>com.apple.security.exception.sysctl.read-only</key>
 	<array>
 		<string>kern.exclaves_status</string>

```
### managedappsd

> `/usr/libexec/managedappsd`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.devicemanagementclient.managedappsd</string>
+	<key>com.apple.private.device-configuration.effective-configuration-ids.read</key>
+	<array>
+		<string>com.apple.ManagedApps</string>
+	</array>
+	<key>com.apple.private.device-configuration.provider.allowed-provider-ids</key>
+	<array>
+		<string>com.apple.ManagedApps</string>
+	</array>
 	<key>com.apple.private.remotemanagement.subscriber</key>
 	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>

 	<array>
 		<string>/private/var/Managed Preferences/</string>
 	</array>
+	<key>com.apple.security.exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.deviceconfigurationd.consumer</string>
+		<string>com.apple.deviceconfigurationd.consumer.async</string>
+		<string>com.apple.deviceconfigurationd.publisher</string>
+		<string>com.apple.deviceconfigurationd.provider</string>
+		<string>com.apple.deviceconfigurationd.provider.async</string>
+	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
 		<string>com.apple.devicemanagementclient.managedappsd</string>
 	</array>
 	<key>com.apple.security.system-container</key>
 	<true/>
+	<key>com.apple.security.system-groups</key>
+	<array>
+		<string>systemgroup.com.apple.configurationprofiles</string>
+	</array>
 	<key>com.apple.security.ts.tmpdir</key>
 	<array>
 		<string>com.apple.devicemanagementclient.managedappsd</string>

```
### manageddeviced

> `/usr/libexec/manageddeviced`

```diff

 	<true/>
 	<key>com.apple.springboard.remote-alert</key>
 	<true/>
+	<key>com.apple.surfboard.CFUserNotification</key>
+	<true/>
 	<key>com.apple.surfboard.lock-screen-client</key>
 	<true/>
 	<key>com.apple.usermanagerd.persona.fetch</key>

```
### mdmd

> `/usr/libexec/mdmd`

```diff

 		<string>spi</string>
 		<string>identity</string>
 	</array>
+	<key>com.apple.DeviceRecovery.Control</key>
+	<true/>
+	<key>com.apple.DeviceRecovery.RestrictEraseAndUpdate</key>
+	<true/>
 	<key>com.apple.GAX.SPI</key>
 	<true/>
 	<key>com.apple.MobileInternetSharing.allow</key>

```
### mediaplaybackd

> `/usr/libexec/mediaplaybackd`

```diff

 	</array>
 	<key>com.apple.private.mediaAccessibility.customBundle</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.queryrecordingclients.allow</key>
+	<true/>
 	<key>com.apple.private.memory.ownership_transfer</key>
 	<true/>
 	<key>com.apple.private.network.socket-delegate</key>

```
### mediasetupd

> `/usr/libexec/mediasetupd`

```diff

 		<string>kTCCServiceWillow</string>
 		<string>kTCCServiceMediaLibrary</string>
 	</array>
+	<key>com.apple.private.userprofiles.read</key>
+	<true/>
+	<key>com.apple.security.exception.mach-lookup.global-name</key>
+	<array>
+		<string>com.apple.userprofiles</string>
+	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.home</string>
+	</array>
 	<key>com.apple.symptom_analytics.diagnostics</key>
 	<true/>
 	<key>com.apple.symptom_analytics.query</key>

```

### 🆕 memoryanalyticsd

> `/usr/libexec/memoryanalyticsd`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.accounts.appleaccount.fullaccess</key>
	<true/>
	<key>com.apple.application-identifier</key>
	<string>com.apple.memoryanalyticsd</string>
	<key>com.apple.diagnosticpipeline.request</key>
	<true/>
	<key>com.apple.private.AuthorizationServices</key>
	<array>
		<string>system.preferences.nvram</string>
	</array>
	<key>com.apple.private.osanalytics.defaults.allow </key>
	<true/>
	<key>com.apple.runningboard.process-state</key>
	<true/>
	<key>com.apple.security.system-groups</key>
	<array>
		<string>systemgroup.com.apple.ReportMemoryException</string>
		<string>systemgroup.com.apple.osanalytics</string>
	</array>
	<key>com.apple.system-task-ports.read</key>
	<true/>
	<key>com.apple.trial.client</key>
	<array>
		<string>MEMORY_ANALYSIS_MODEL_LOADING</string>
	</array>
	<key>keychain-access-groups</key>
	<array>
		<string>appleaccount</string>
	</array>
</dict>
</plist>

```
### merchantd

> `/usr/libexec/merchantd`

```diff

 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.corewifi</key>
+	<true/>
 	<key>com.apple.private.payment.remote-network-payment-host-initiate</key>
 	<true/>
 	<key>com.apple.private.payment.remote-network-payment-initiate</key>

```
### misd

> `/usr/libexec/misd`

```diff

 	<true/>
 	<key>com.apple.pf.allow</key>
 	<true/>
+	<key>com.apple.private.xpc.launchd.system-job-bootstrap</key>
+	<true/>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>IOUserEthernetResourceUserClient</string>

```
### mobilerepaird

> `/usr/libexec/mobilerepaird`

```diff

 	<true/>
 	<key>com.apple.private.corerepair.xpc</key>
 	<true/>
+	<key>com.apple.private.device-configuration.effective-configuration-ids.read</key>
+	<array>
+		<string>com.apple.CoreRepair</string>
+	</array>
 	<key>com.apple.private.exclaves.conclave-host</key>
 	<true/>
 	<key>com.apple.private.followup</key>

 	<true/>
 	<key>com.apple.private.iokit.batteryhealthstate</key>
 	<true/>
+	<key>com.apple.private.mobilerepair.shipmode</key>
+	<true/>
 	<key>com.apple.private.security.AppleImage4.user-client</key>
 	<true/>
 	<key>com.apple.private.security.bootpolicy</key>

 		<string>com.apple.ctkd.token-client</string>
 		<string>com.apple.ctkd</string>
 		<string>com.apple.devicedatareset.DeviceDataResetService</string>
+		<string>com.apple.deviceconfigurationd.consumer</string>
+		<string>com.apple.mobilerepair.shipmode</string>
 	</array>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>

```
### modelmanagerd

> `/usr/libexec/modelmanagerd`

```diff

 		<string>com.apple.MobileAsset.UAF.FM.GenerativeModels</string>
 		<string>com.apple.MobileAsset.UAF.FM.Overrides</string>
 		<string>com.apple.MobileAsset.UAF.FM.Visual</string>
+		<string>com.apple.MobileAsset.UAF.FOVI</string>
 		<string>com.apple.MobileAsset.UAF.IF.Planner</string>
+		<string>com.apple.MobileAsset.UAF.IntelligentConversationExtraction</string>
+		<string>com.apple.MobileAsset.UAF.MotionAnomalyFM</string>
 		<string>com.apple.MobileAsset.UAF.Music.ConcertsRanking</string>
 		<string>com.apple.MobileAsset.UAF.Photos.SpatialPhotosRelive</string>
 		<string>com.apple.MobileAsset.UAF.Translation.Assets</string>

 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_GenerativeModels/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_Overrides/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FM_Visual/</string>
+		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_FOVI/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_Handwriting_Synthesis/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_Photos_SpatialPhotosRelive/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_IF_Planner/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_IF_PlannerOverrides/</string>
+		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_IntelligentConversationExtraction/</string>
+		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_MotionAnomalyFM/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_Music_ConcertsRanking/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_Siri_DialogAssets/</string>
 		<string>/private/var/MobileAsset/AssetsV2/com_apple_MobileAsset_UAF_Siri_FindMyConfigurationFiles/</string>

 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_FM_GenerativeModels/</string>
 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_FM_Overrides/</string>
 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_FM_Visual/</string>
+		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_FOVI/</string>
 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_Handwriting_Synthesis/</string>
 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_Photos_SpatialPhotosRelive/</string>
 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_IF_Planner/</string>
 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_IF_PlannerOverrides/</string>
+		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_IntelligentConversationExtraction/</string>
+		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_MotionAnomalyFM/</string>
 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_Music_ConcertsRanking/</string>
 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_Siri_DialogAssets/</string>
 		<string>/private/var/MobileAsset/PreinstalledAssetsV2/InstallWithOs/com_apple_MobileAsset_UAF_Siri_FindMyConfigurationFiles/</string>

```
### momentsd

> `/usr/libexec/momentsd`

```diff

 		<string>Notification.Usage</string>
 		<string>ScreenTime.AppUsage</string>
 		<string>Intelligence.Usage</string>
+		<string>Demo.ScreenTime.AppUsage</string>
+		<string>Demo.ScreenTime.DisplayBacklight</string>
+		<string>Demo.ScreenTime.MediaUsage</string>
+		<string>Demo.ScreenTime.Notifications</string>
+		<string>Demo.ScreenTime.NowPlaying</string>
+		<string>Demo.ScreenTime.WebUsage</string>
 	</array>
 	<key>com.apple.private.biome.read-write</key>
 	<array>

 	<true/>
 	<key>com.apple.private.healthkit.authorization_bypass</key>
 	<true/>
+	<key>com.apple.private.healthkit.database-accessibility-assertion</key>
+	<true/>
+	<key>com.apple.private.healthkit.key-value.local.read-write</key>
+	<array>
+		<string>com.apple.private.health.healthplans.featureStatus</string>
+	</array>
 	<key>com.apple.private.healthkit.metadata.private</key>
 	<true/>
 	<key>com.apple.private.healthkit.read_authorization_bypass</key>

 		<string>kTCCServiceMediaLibrary</string>
 		<string>kTCCServicePhotos</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.private.usage-tracking</key>
 	<true/>
 	<key>com.apple.private.usernotifications.bundle-identifiers</key>

 	<array>
 		<string>group.com.apple.Journal</string>
 	</array>
+	<key>com.apple.security.exception.files.home-relative-path.read-only</key>
+	<array>
+		<string>/Library/com.apple.ManagedSettings/EffectiveSettings.plist</string>
+	</array>
 	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
 	<array>
 		<string>/Library/Caches/com.apple.momentsd/</string>

 		<string>com.apple.private.intelligenceplatform.views.read-only</string>
 		<string>com.apple.extensionkitservice</string>
 		<string>com.apple.MomentsIntelligenceService</string>
+		<string>com.apple.MomentsAlgorithmsService</string>
 		<string>com.apple.biome.access.system</string>
 		<string>com.apple.biome.access.user</string>
 		<string>com.apple.familycircle.agent</string>

```
### nearbyd

> `/usr/libexec/nearbyd`

```diff

 	<true/>
 	<key>application-identifier</key>
 	<string>com.apple.nearbyd</string>
+	<key>com.apple.AccessorySensorManager</key>
+	<true/>
 	<key>com.apple.CommCenter.fine-grained</key>
 	<array>
 		<string>spi</string>

 	<true/>
 	<key>com.apple.aop.hid-driver.hid-service.pdr</key>
 	<true/>
+	<key>com.apple.aop.hid-driver.user-client</key>
+	<dict>
+		<key>eclipse</key>
+		<dict>
+			<key>send-command</key>
+			<dict/>
+		</dict>
+		<key>orientation_1</key>
+		<dict>
+			<key>send-command</key>
+			<dict/>
+		</dict>
+	</dict>
 	<key>com.apple.aop.rose.controller.admin</key>
 	<true/>
 	<key>com.apple.aop.user-client</key>

 	</dict>
 	<key>com.apple.backboardd.launchapplications</key>
 	<true/>
+	<key>com.apple.backlight.allowsActivationObservation</key>
+	<true/>
 	<key>com.apple.bluetooth.internal</key>
 	<true/>
 	<key>com.apple.bluetooth.system</key>

 	<true/>
 	<key>com.apple.frontboardservices.display-layout-monitor</key>
 	<true/>
+	<key>com.apple.hid.system.fast-path-motion-event-privileged</key>
+	<true/>
 	<key>com.apple.keystore.sik.access</key>
 	<true/>
 	<key>com.apple.locationd.Proximity.TagManagement</key>
 	<true/>
+	<key>com.apple.locationd.accessory_location</key>
+	<true/>
 	<key>com.apple.locationd.activity</key>
 	<true/>
+	<key>com.apple.locationd.asmanager</key>
+	<true/>
 	<key>com.apple.locationd.effective_bundle</key>
 	<true/>
 	<key>com.apple.locationd.gnss-extensions</key>
 	<true/>
+	<key>com.apple.locationd.harvest.contribute</key>
+	<true/>
 	<key>com.apple.locationd.inertialodometry</key>
 	<true/>
+	<key>com.apple.locationd.motion_alarms-system-client</key>
+	<true/>
 	<key>com.apple.locationd.slv_configurer</key>
 	<true/>
 	<key>com.apple.locationd.spectator</key>

 	<true/>
 	<key>com.apple.private.avfoundation.metadata-cameras.allow</key>
 	<true/>
+	<key>com.apple.private.breadboard.privacy.read</key>
+	<array>
+		<string>passive-camera</string>
+	</array>
 	<key>com.apple.private.corewifi</key>
 	<true/>
 	<key>com.apple.private.corewifi.countrycode</key>

 	<true/>
 	<key>com.apple.private.hid.client.event-monitor</key>
 	<true/>
+	<key>com.apple.private.hid.client.motion-event-privileged</key>
+	<true/>
 	<key>com.apple.private.hid.client.service-protected</key>
 	<true/>
 	<key>com.apple.private.mediasafetynet.exception.nearbyprecisionfinding</key>

 		<string>com.apple.sessionservices</string>
 		<string>com.apple.cvhwa.xpc</string>
 		<string>com.apple.mediasafetynet.exceptions.cam</string>
+		<string>com.apple.breadboardservices</string>
+		<string>com.apple.AccessorySensorManager</string>
+		<string>com.apple.BacklightServices.backlight</string>
 		<string>com.apple.DeviceAccess.xpc</string>
+		<string>com.apple.locationd.harvester</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### nexusd

> `/usr/libexec/nexusd`

```diff

 	<true/>
 	<key>com.apple.bluetooth.system</key>
 	<true/>
+	<key>com.apple.developer.device-information.user-assigned-device-name</key>
+	<true/>
 	<key>com.apple.developer.driverkit.userclient-access</key>
 	<array>
 		<string>com.apple.DriverKit-AppleBCMWLAN</string>

```
### nsurlsessiond

> `/usr/libexec/nsurlsessiond`

```diff

 		<string>com.apple.chronoservices</string>
 		<string>com.apple.activityprogress.activityprogressui.services</string>
 	</array>
+	<key>com.apple.security.exception.sysctl.read-only</key>
+	<array>
+		<string>security.codesigning.config</string>
+	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>
 	<key>com.apple.security.system-groups</key>

```
### ospredictiond

> `/usr/libexec/ospredictiond`

```diff

 	<true/>
 	<key>com.apple.coremedia.cameraviewfinder</key>
 	<true/>
+	<key>com.apple.das.private.usagepriorities</key>
+	<true/>
 	<key>com.apple.duet.activityscheduler.allow</key>
 	<true/>
 	<key>com.apple.locationd.activity</key>

 	<key>com.apple.private.biome.read-only</key>
 	<array>
 		<string>Activity.Level</string>
+		<string>App.InFocus</string>
 		<string>Device.Power.PluggedIn</string>
 		<string>NowPlaying</string>
 		<string>Device.ScreenLocked</string>

 				<string>Activity.Level</string>
 			</array>
 		</dict>
+		<key>OSPersonalizedScheduling</key>
+		<dict>
+			<key>Streams</key>
+			<array>
+				<string>App.InFocus</string>
+			</array>
+		</dict>
 	</dict>
 	<key>com.apple.private.mobiletimerd</key>
 	<true/>

```

### 🆕 perceptiond

> `/usr/libexec/perceptiond`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>application-identifier</key>
	<string>com.apple.perceptiond</string>
	<key>com.apple.PerfPowerServices.data-donation</key>
	<true/>
	<key>com.apple.bannerkit.post</key>
	<true/>
	<key>com.apple.camera.iokit-user-access</key>
	<true/>
	<key>com.apple.coreaudio.CanRecordWithoutSessionActivation</key>
	<true/>
	<key>com.apple.corespeech.corespeechd.xpc</key>
	<true/>
	<key>com.apple.corespeech.supportheysiriwhenrecord</key>
	<true/>
	<key>com.apple.frontboard.launchapplications</key>
	<true/>
	<key>com.apple.frontboardservices.display-layout-monitor</key>
	<true/>
	<key>com.apple.modelmanager.inference</key>
	<true/>
	<key>com.apple.private.assets.accessible-asset-types</key>
	<array>
		<string>com.apple.MobileAsset.EmbeddedSpeech</string>
		<string>com.apple.MobileAsset.SpeechEndpointAssetsTV</string>
		<string>com.apple.MobileAsset.SpeakerRecognitionAssets</string>
		<string>com.apple.MobileAsset.VoiceTriggerAssetsTV</string>
	</array>
	<key>com.apple.private.avfoundation.background-camera-access</key>
	<true/>
	<key>com.apple.private.avfoundation.capture.allow</key>
	<true/>
	<key>com.apple.private.avfoundation.capture.nonstandard-client.allow</key>
	<true/>
	<key>com.apple.private.avfoundation.metadata-cameras.allow</key>
	<true/>
	<key>com.apple.private.breadboard.ambient-sensing.read</key>
	<true/>
	<key>com.apple.private.breadboard.privacy.read</key>
	<true/>
	<key>com.apple.private.cmcapture.frame-receiver</key>
	<true/>
	<key>com.apple.private.exclaves.conclave-host</key>
	<true/>
	<key>com.apple.private.isolated.audio.coreaudioclient.shareddsp</key>
	<true/>
	<key>com.apple.private.mediaexperience.usesecuresession</key>
	<true/>
	<key>com.apple.private.security.daemon-container</key>
	<true/>
	<key>com.apple.private.tcc.allow</key>
	<array>
		<string>kTCCServiceCamera</string>
		<string>kTCCServiceMicrophone</string>
	</array>
	<key>com.apple.private.userprofiles.read</key>
	<true/>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array>
		<string>/private/var/MobileAsset/</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-write</key>
	<array>
		<string>/private/var/tmp/</string>
		<string>/private/var/mobile/tmp/com.apple.audiomxd/AudioCapture/</string>
	</array>
	<key>com.apple.security.exception.iokit-user-client-class</key>
	<array>
		<string>AGXDeviceUserClient</string>
		<string>AppleJPEGDriverUserClient</string>
		<string>H11ANEInDirectPathClient</string>
		<string>IOAccelContext</string>
		<string>IOAccelDevice</string>
		<string>IOSurfaceRootUserClient</string>
		<string>IOSurfaceAcceleratorClient</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.modelmanager</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-write</key>
	<array>
		<string>com.apple.natvoc</string>
	</array>
	<key>com.apple.security.exception.sysctl.read-only</key>
	<array>
		<string>kern.exclaves_status</string>
		<string>kern.task_conclave</string>
		<string>kern.bootargs</string>
	</array>
	<key>com.apple.security.ts.daemon-container</key>
	<true/>
	<key>com.apple.security.ts.render-images</key>
	<true/>
	<key>com.apple.sigmon.producer</key>
	<array>
		<string>/Perception/AmbientLight</string>
		<string>/Perception/PerceivedPeople</string>
	</array>
	<key>com.apple.siri</key>
	<true/>
	<key>com.apple.siri.activation</key>
	<true/>
	<key>com.apple.siri.activation.service</key>
	<true/>
	<key>com.apple.siri.speakerprofile.embedding.service.xpc</key>
	<true/>
</dict>
</plist>

```
### powerexperienced

> `/usr/libexec/powerexperienced`

```diff

 			<dict/>
 		</dict>
 	</dict>
+	<key>com.apple.batteryintelligenced.thermalprediction-read</key>
+	<true/>
 	<key>com.apple.coremedia.cameraviewfinder</key>
 	<true/>
 	<key>com.apple.locationd.asmanager</key>

 	<true/>
 	<key>com.apple.powerd.extendedbattery</key>
 	<true/>
+	<key>com.apple.powerui.smartcharging</key>
+	<true/>
 	<key>com.apple.private.applesmc.user-access</key>
 	<true/>
 	<key>com.apple.private.clpc.policy</key>

 		<string>com.apple.PerfPowerTelemetryClientRegistrationService</string>
 		<string>com.apple.OSIntelligence.battery</string>
 		<string>com.apple.powerd.extendedbattery</string>
+		<string>com.apple.batteryintelligenced.thermalprediction</string>
+		<string>com.apple.powerui.smartChargeManager</string>
 	</array>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>

```
### promotedcontentd

> `/usr/libexec/promotedcontentd`

```diff

 	<true/>
 	<key>com.apple.private.network.socket-delegate</key>
 	<true/>
+	<key>com.apple.private.security.daemon-container</key>
+	<true/>
 	<key>com.apple.private.tcc.allow</key>
 	<array>
 		<string>kTCCServiceUserTracking</string>

 		<string>AD_PLATFORMS_APPSTORE_SRP_INCREMENTALITYAPPSTORE</string>
 		<string>AD_PLATFORMS_APPSTORE_TT_INCREMENTALITYAPPSTORE</string>
 		<string>AD_PLATFORMS_APPSTORE_PP_INCREMENTALITYAPPSTORE</string>
+		<string>AD_PLATFORMS_RN_CORE_SEARCH_RNONDEVICEAATESTFACTOR</string>
+		<string>AD_PLATFORMS_RN_SEARCH_HOME_RNONDEVICEAATESTFACTOR</string>
+		<string>AD_PLATFORMS_APPSTORE_SLP_ADEVENTKIT</string>
+		<string>AD_PLATFORMS_APPSTORE_SRP_ADEVENTKIT</string>
+		<string>AD_PLATFORMS_APPSTORE_TT_ADEVENTKIT</string>
+		<string>AD_PLATFORMS_APPSTORE_PP_ADEVENTKIT</string>
 	</array>
 	<key>fairplay-client</key>
 	<string>700802717</string>

```
### rapportd

> `/usr/libexec/rapportd`

```diff

 	<true/>
 	<key>com.apple.private.contacts</key>
 	<true/>
+	<key>com.apple.private.continuitycapture.capabilities</key>
+	<true/>
 	<key>com.apple.private.coreservices.canmapbundleidtouuid</key>
 	<true/>
 	<key>com.apple.private.corewifi</key>

 	</array>
 	<key>com.apple.private.homekit</key>
 	<true/>
+	<key>com.apple.private.homekit.home-location</key>
+	<true/>
 	<key>com.apple.private.homekit.pairing-identity</key>
 	<true/>
 	<key>com.apple.private.homekit.pairing-identity.private</key>

 	</array>
 	<key>com.apple.private.userprofiles.read</key>
 	<true/>
+	<key>com.apple.rapport.AccessPolicy</key>
+	<true/>
 	<key>com.apple.rapport.Client</key>
 	<true/>
 	<key>com.apple.rapport.NearbyInvitation</key>

 		<string>com.apple.findmy.findmylocate.friendshipservice</string>
 		<string>com.apple.findmy.findmylocate.locationservice</string>
 		<string>com.apple.rapport</string>
+		<string>com.apple.rapport.AccessPolicy</string>
 		<string>com.apple.rapport.NearbyInvitation</string>
 		<string>com.apple.securityd.ckks</string>
 		<string>com.apple.SharedWebCredentials</string>

 		<string>com.apple.sharing.airdrop.service</string>
 		<string>com.apple.ApplicationService.ServiceDiscovery</string>
 		<string>com.apple.duetactivityscheduler</string>
+		<string>com.apple.continuitycaptured.capabilities</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### remindd

> `/usr/libexec/remindd`

```diff

 	<string></string>
 	<key>com.apple.developer.ubiquity-kvstore-identifier</key>
 	<string>com.apple.reminders</string>
+	<key>com.apple.duet.activityscheduler.allow</key>
+	<true/>
 	<key>com.apple.feedbackd.client-forms</key>
 	<array>
 		<string>framework-reminders-grocerylist</string>

```
### remoteappintentsd

> `/usr/libexec/remoteappintentsd`

```diff

 	<true/>
 	<key>com.apple.private.biometrickit.allow-default</key>
 	<true/>
+	<key>com.apple.private.dmd.policy</key>
+	<true/>
 	<key>com.apple.private.ids.agent.GroupRestricted</key>
 	<true/>
 	<key>com.apple.private.linkd.observationStatusRegistry</key>

 	<string>temporary-sandbox</string>
 	<key>com.apple.private.security.daemon-container</key>
 	<true/>
+	<key>com.apple.private.userprofiles.read</key>
+	<true/>
 	<key>com.apple.runningboard.launchprocess</key>
 	<true/>
 	<key>com.apple.runningboard.process-state</key>

 		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.appprotectiond.read</string>
 		<string>com.apple.diagnosticpipeline.service</string>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.linkd.extension</string>
 		<string>com.apple.linkd.mediator</string>
 		<string>com.apple.linkd.observationStatusRegistry</string>

 		<string>com.apple.linkd.transcript</string>
 		<string>com.apple.PerfPowerTelemetryClientRegistrationService</string>
 		<string>com.apple.powerlog.plxpclogger.xpc</string>
+		<string>com.apple.userprofiles</string>
 	</array>
 	<key>com.apple.security.exception.user-preference.read</key>
 	<array>

```
### remoted

> `/usr/libexec/remoted`

```diff

 	<true/>
 	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
 	<array>
+		<string>CoalescedTargetProperties</string>
 		<string>EthernetMacAddress</string>
 		<string>SerialNumber</string>
 		<string>UniqueChipID</string>

```
### replayd

> `/usr/libexec/replayd`

```diff

 	<true/>
 	<key>com.apple.backboardd.replayClone</key>
 	<true/>
+	<key>com.apple.backboardd.touchStreams</key>
+	<true/>
 	<key>com.apple.backboardd.virtualDisplay</key>
 	<true/>
 	<key>com.apple.coreaudio.app-tap</key>

 	</array>
 	<key>com.apple.private.security.storage.AppDataContainers</key>
 	<true/>
+	<key>com.apple.private.skylight.event-tap.direct-touch</key>
+	<true/>
 	<key>com.apple.private.skylight.expanse</key>
 	<true/>
 	<key>com.apple.private.tcc.allow</key>

```
### riskdatad

> `/usr/libexec/riskdatad`

```diff

 	<true/>
 	<key>com.apple.security.ts.tmpdir</key>
 	<string>com.apple.riskdatad</string>
+	<key>com.apple.systemstatus.domains</key>
+	<array>
+		<string>background-activities</string>
+	</array>
 	<key>com.apple.telephonyutilities.callservicesd</key>
 	<array>
 		<array>

```
### routined

> `/usr/libexec/routined`

```diff

 	<array>
 		<string>AppLaunch</string>
 		<string>AppIntent</string>
+		<string>Device.BootSession</string>
+		<string>Device.Power.BatteryLevel</string>
 		<string>Device.Power.PluggedIn</string>
 		<string>Device.ScreenLocked</string>
 		<string>Device.Wireless.WiFi</string>

 	<true/>
 	<key>com.apple.private.healthkit.authorization_bypass</key>
 	<true/>
+	<key>com.apple.private.healthkit.key-value.local.read-write</key>
+	<array>
+		<string>com.apple.private.health.healthplans.featureStatus</string>
+	</array>
 	<key>com.apple.private.healthkit.medicaliddata</key>
 	<true/>
 	<key>com.apple.private.homekit</key>

 	<key>com.apple.trial.client</key>
 	<array>
 		<string>LOMO_CHECK_IN</string>
+		<string>MOMENTS_TRIAL</string>
 	</array>
 	<key>com.apple.wifi.manager-access</key>
 	<true/>

```
### runningboardd

> `/usr/libexec/runningboardd`

```diff

 		<string>com.apple.runningboardd</string>
 		<string>com.apple.coreos.fast</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.soft-mode</key>
+	<true/>
 	<key>com.apple.spd.anypidmonitoring</key>
 	<true/>
 	<key>com.apple.tailspin.dump-output</key>

```
### safetyalertsd

> `/usr/libexec/safetyalertsd`

```diff

 		<string>com.apple.frontboard.systemappservices</string>
 		<string>com.apple.lsd.xpc</string>
 		<string>com.apple.lsd.mapdb</string>
+		<string>com.apple.ctkd.token-client</string>
 	</array>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>

 	<true/>
 	<key>com.apple.wifi.manager-access</key>
 	<true/>
+	<key>keychain-access-groups</key>
+	<array>
+		<string>com.apple.safetyalertsd.secureAlerts</string>
+	</array>
 </dict>
 </plist>
 

```
### safetycheckd

> `/usr/libexec/safetycheckd`

```diff

 	<true/>
 	<key>com.apple.CoreRoutine.SafetyMonitor</key>
 	<true/>
+	<key>com.apple.Maps.MapsSync.access</key>
+	<true/>
 	<key>com.apple.Maps.tripsharing.sharing</key>
 	<true/>
 	<key>com.apple.activitysharingd</key>

```
### searchpartyd

> `/usr/libexec/searchpartyd`

```diff

 	<true/>
 	<key>com.apple.findmy.findmylocate.settings</key>
 	<true/>
+	<key>com.apple.findmy.locationquality.access</key>
+	<true/>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
 	<key>com.apple.geoanalyticsd.telemetry</key>

 	<true/>
 	<key>com.apple.locationd.effective_bundle</key>
 	<true/>
+	<key>com.apple.locationd.routine</key>
+	<true/>
 	<key>com.apple.locationd.status</key>
 	<true/>
 	<key>com.apple.mobileactivationd.bridge</key>

 	<array>
 		<string>kTCCServiceAddressBook</string>
 		<string>kTCCServiceLiverpool</string>
+		<string>kTCCServiceMotion</string>
 	</array>
 	<key>com.apple.private.usernotifications.bundle-identifiers</key>
 	<array>

```
### securepairingd

> `/usr/libexec/securepairingd`

```diff

 <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
 <plist version="1.0">
 <dict>
+	<key>com.apple.TapToRadarKit.service-access</key>
+	<true/>
 	<key>com.apple.keystore.access-keychain-keys</key>
 	<true/>
 	<key>com.apple.keystore.sik.access</key>

 	<array>
 		<string>/private/var/tmp/</string>
 		<string>/private/var/mobile/tmp/AudioCapture/</string>
+		<string>/private/var/mobile/tmp/com.apple.audiomxd/AudioCapture/adm/</string>
 		<string>/dev/exfiltration-adc-securepairi</string>
 	</array>
 	<key>com.apple.security.hardened-process</key>

```
### securityd

> `/usr/libexec/securityd`

```diff

 	<true/>
 	<key>com.apple.cdp.statemachine</key>
 	<true/>
+	<key>com.apple.cdp.utility</key>
+	<true/>
 	<key>com.apple.developer.aps-environment</key>
 	<string>serverPreferred</string>
 	<key>com.apple.developer.device-information.user-assigned-device-name</key>

```
### seld

> `/usr/libexec/seld`

```diff

 	<array>
 		<string>com.apple.seserviced</string>
 		<string>com.apple.duetactivityscheduler</string>
+		<string>com.apple.symptom_diagnostics</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

```
### seserviced

> `/usr/libexec/seserviced`

```diff

 		<string>com.apple.imessage.bag</string>
 		<string>com.apple.AppSupport.plist</string>
 		<string>com.apple.stockholm</string>
+		<string>com.apple.purplebuddy</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

 	<true/>
 	<key>com.apple.security.ts.identity-services-client</key>
 	<true/>
+	<key>com.apple.security.ts.ipc-posix-sem</key>
+	<string>purplebuddy.sentinel</string>
 	<key>com.apple.security.ts.power-assertions</key>
 	<true/>
 	<key>com.apple.security.ts.read-factory-files</key>

```
### sharereportingd

> `/usr/libexec/sharereportingd`

```diff

 <dict>
 	<key>application-identifier</key>
 	<string>com.apple.sharereportingd</string>
+	<key>com.apple.developer.icloud-container-environment</key>
+	<string>Production</string>
 	<key>com.apple.developer.icloud-services</key>
 	<array>
 		<string>CloudKit-Anonymous</string>

```
### sharingd

> `/usr/libexec/sharingd`

```diff

 	</array>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.airdrop.client</key>
+	<true/>
 	<key>com.apple.private.airdrop.discovery</key>
 	<true/>
 	<key>com.apple.private.appleairpowercharger.set-property</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.symptom_diagnostics</string>
 		<string>com.apple.mobile.keybagd.UserManager.xpc</string>
 		<string>com.apple.AudioAccessoryServices</string>
 		<string>com.apple.accessories.blepairing</string>

 	<true/>
 	<key>com.apple.surfboard.device-tracking-client</key>
 	<true/>
+	<key>com.apple.symptom_diagnostics.report</key>
+	<true/>
 	<key>com.apple.systemstatus.publisher.domains</key>
 	<array>
 		<string>status-items</string>

```
### siriknowledged

> `/usr/libexec/siriknowledged`

```diff

 		<string>com.apple.triald</string>
 		<string>com.apple.assistant.backedup</string>
 		<string>com.apple.assistant.support</string>
+		<string>com.apple.assistant.public</string>
 		<string>com.apple.mobilecal</string>
 		<string>kCFPreferencesAnyApplication</string>
 		<string>com.apple.gms.availability</string>

```

### 🆕 siriusergroundingd

> `/usr/libexec/siriusergroundingd`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.duetactivityscheduler.allow</key>
	<true/>
	<key>com.apple.private.intelligenceplatform.use-cases</key>
	<dict>
		<key>SalientNgramIndexDonation</key>
		<dict>
			<key>Sets</key>
			<dict>
				<key>SiriSignals.SalientNgramIndex</key>
				<dict>
					<key>mode</key>
					<string>read-write</string>
				</dict>
			</dict>
		</dict>
	</dict>
	<key>com.apple.private.sandbox.profile:embedded</key>
	<string>temporary-sandbox</string>
	<key>com.apple.private.security.daemon-container</key>
	<true/>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array>
		<string>/Library/Application Support/com.apple.siriusergroundingd/</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.duetactivityscheduler</string>
		<string>com.apple.SetStoreUpdateService</string>
	</array>
	<key>com.apple.security.exception.mach-register.global-name</key>
	<array>
		<string>com.apple.generativesearch.server.salientpostings</string>
		<string>com.apple.generativesearch.server.salienttokenize</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.siriusergroundingd</string>
	</array>
	<key>com.apple.security.ts.daemon-container</key>
	<true/>
	<key>com.apple.security.ts.tmpdir</key>
	<string>com.apple.siriusergroundingd</string>
</dict>
</plist>

```
### softposreaderd

> `/usr/libexec/softposreaderd`

```diff

 	<true/>
 	<key>com.apple.private.applesse.baa</key>
 	<true/>
+	<key>com.apple.private.mediaexperience.personallyidentifiableinformation.allow </key>
+	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
 	<key>com.apple.private.seserviced.sereservation.client</key>

```
### sportsd

> `/usr/libexec/sportsd`

```diff

 	<true/>
 	<key>com.apple.private.activitykit.activityAuthorizer</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.applemediaservices</key>

 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
+		<string>com.apple.linkd.application-service</string>
 		<string>com.apple.watchlistd.xpc</string>
 		<string>com.apple.appprotectiond.guard</string>
 		<string>com.apple.appprotectiond.read</string>

```
### spotlightknowledged.graph

> `/usr/libexec/spotlightknowledged.graph`

```diff

 	<array>
 		<string>CLIENT_ENTITLEMENT</string>
 	</array>
+	<key>com.apple.private.agentmanager.client.itemStatus</key>
+	<true/>
 	<key>com.apple.private.cascade.donation-requester</key>
 	<true/>
 	<key>com.apple.private.ciphermld.allow</key>
 	<true/>
+	<key>com.apple.private.corepersonalization.client.graphEmbedding</key>
+	<true/>
 	<key>com.apple.private.corespotlight.allowcarplayapps</key>
 	<true/>
 	<key>com.apple.private.corespotlight.allownotifications</key>

 	<true/>
 	<key>com.apple.private.generativesearch.client.index</key>
 	<true/>
+	<key>com.apple.private.generativesearch.client.salientpostings</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.client-identifier</key>
 	<string>com.apple.spotlightknowledge</string>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>

 		<dict>
 			<key>Sets</key>
 			<dict>
+				<key>AmbientSensing.Activity</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>App.Intents.IndexedEntity</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-write</string>
 				</dict>
+				<key>CorePersonalization.IndexableEntity</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>DocumentProcessing.TestItem</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>GenerativeLearningPlatform.Insight</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>GenerativeLearningPlatform.TestItem</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>Health.Measurement</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>Health.Statistics</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>Siri.ConversationRecap</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>Siri.Transcript.Conversation</key>
 				<dict>
 					<key>mode</key>

 		<string>com.apple.mediaanalysisd.service.public</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.generativesearch.server.indexing</string>
+		<string>com.apple.corepersonalization.server.graphEmbedding</string>
+		<string>com.apple.generativesearch.server.salientpostings</string>
+		<string>com.apple.agentmanager.server.itemStatus</string>
 		<string>com.apple.cascade.donationrequest.Siri.Transcript.Turn</string>
 		<string>com.apple.cascade.donationrequest.Siri.Transcript.Conversation</string>
 		<string>com.apple.powerlog.plxpclogger.xpc</string>

 	<key>com.apple.trial.client</key>
 	<array>
 		<string>333</string>
+		<string>336</string>
 	</array>
 </dict>
 </plist>

```
### spotlightknowledged.updater

> `/usr/libexec/spotlightknowledged.updater`

```diff

 	<array>
 		<string>CLIENT_ENTITLEMENT</string>
 	</array>
+	<key>com.apple.private.agentmanager.client.itemStatus</key>
+	<true/>
 	<key>com.apple.private.cascade.donation-requester</key>
 	<true/>
 	<key>com.apple.private.ciphermld.allow</key>
 	<true/>
+	<key>com.apple.private.corepersonalization.client.graphEmbedding</key>
+	<true/>
 	<key>com.apple.private.corespotlight.allowcarplayapps</key>
 	<true/>
 	<key>com.apple.private.corespotlight.allownotifications</key>

 	<true/>
 	<key>com.apple.private.generativesearch.client.index</key>
 	<true/>
+	<key>com.apple.private.generativesearch.client.salientpostings</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.client-identifier</key>
 	<string>com.apple.spotlightknowledge</string>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>

 		<dict>
 			<key>Sets</key>
 			<dict>
+				<key>AmbientSensing.Activity</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>App.Intents.IndexedEntity</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-write</string>
 				</dict>
+				<key>CorePersonalization.IndexableEntity</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>DocumentProcessing.TestItem</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>GenerativeLearningPlatform.Insight</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>GenerativeLearningPlatform.TestItem</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>Health.Measurement</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>Health.Statistics</key>
 				<dict>
 					<key>mode</key>

 					<key>mode</key>
 					<string>read-only</string>
 				</dict>
+				<key>Siri.ConversationRecap</key>
+				<dict>
+					<key>mode</key>
+					<string>read-only</string>
+				</dict>
 				<key>Siri.Transcript.Conversation</key>
 				<dict>
 					<key>mode</key>

 		<string>com.apple.mediaanalysisd.service.public</string>
 		<string>com.apple.linkd.registry</string>
 		<string>com.apple.generativesearch.server.indexing</string>
+		<string>com.apple.corepersonalization.server.graphEmbedding</string>
+		<string>com.apple.generativesearch.server.salientpostings</string>
+		<string>com.apple.agentmanager.server.itemStatus</string>
 		<string>com.apple.cascade.donationrequest.Siri.Transcript.Turn</string>
 		<string>com.apple.cascade.donationrequest.Siri.Transcript.Conversation</string>
 		<string>com.apple.powerlog.plxpclogger.xpc</string>

 	<key>com.apple.trial.client</key>
 	<array>
 		<string>333</string>
+		<string>336</string>
 	</array>
 </dict>
 </plist>

```
### symptomsd

> `/usr/libexec/symptomsd`

```diff

 	<true/>
 	<key>com.apple.private.network.statistics</key>
 	<true/>
+	<key>com.apple.private.networkextension.configuration</key>
+	<true/>
 	<key>com.apple.private.networkserviceproxy</key>
 	<true/>
 	<key>com.apple.private.nlcd-control</key>

```
### symptomsd-helper

> `/usr/libexec/symptomsd-helper`

```diff

 	<true/>
 	<key>com.apple.private.network.statistics</key>
 	<true/>
+	<key>com.apple.private.networkextension.configuration</key>
+	<true/>
 	<key>com.apple.private.networkserviceproxy</key>
 	<true/>
 	<key>com.apple.private.nlcd-control</key>

```
### sysdiagnose_helper

> `/usr/libexec/sysdiagnose_helper`

```diff

 	<true/>
 	<key>com.apple.private.container.debug</key>
 	<true/>
+	<key>com.apple.private.device-configuration.diagnostics</key>
+	<true/>
 	<key>com.apple.private.eligibilityd.dumpSysdiagnoseDataToDir</key>
 	<true/>
 	<key>com.apple.private.endpoint-security.xpc</key>

 		<string>group.com.apple.cv3d.dgn</string>
 	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
-	<string>com.apple.intelligenceplatform.Sysdiagnose</string>
+	<array>
+		<string>com.apple.intelligenceplatform.Sysdiagnose</string>
+		<string>com.apple.deviceconfigurationd.diagnostics.async</string>
+		<string>com.apple.DeviceConfigurationAgent.diagnostics.async</string>
+	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
 		<string>com.apple.voicetrigger.notbackedup</string>

```
### sysdiagnosed

> `/usr/libexec/sysdiagnosed`

```diff

 	<true/>
 	<key>com.apple.private.sysdiagnose_helper</key>
 	<true/>
+	<key>com.apple.security.exception.files.absolute-path.read-only</key>
+	<array>
+		<string>/private/var/db/com.apple.countryd/</string>
+	</array>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<string>com.apple.bluetoothuser.xpc</string>
 	<key>com.apple.security.system-groups</key>

```
### tailspind

> `/usr/libexec/tailspind`

```diff

 	<true/>
 	<key>com.apple.private.stackshot</key>
 	<true/>
+	<key>com.apple.private.vfs.file-leases</key>
+	<true/>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.powerexperienced.powermitigationsmanager.service</string>

```
### terminusd

> `/usr/libexec/terminusd`

```diff

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.application-service-browse</key>
+	<true/>
 	<key>com.apple.private.coreservices.canmapbundleidtouuid</key>
 	<true/>
 	<key>com.apple.private.corewifi</key>

 		<string>net.link.generic.system.companion_sndbuf_limit</string>
 		<string>net.necp.drop_dest_level</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.soft-mode</key>
+	<true/>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AFKMemoryDescriptorManagerUserClient</string>

 	<true/>
 	<key>com.apple.symptoms.linkAdvisory.ULPN</key>
 	<true/>
+	<key>com.apple.trial.client</key>
+	<array>
+		<string>TERMINUS_COMPANION_APL</string>
+	</array>
 	<key>com.apple.wifip2pd</key>
 	<true/>
 	<key>keychain-access-groups</key>

```
### textcontextd

> `/usr/libexec/textcontextd`

```diff

 		<string>com.apple.generativesearch.server.insights</string>
 		<string>com.apple.servicesanalytics.xpc</string>
 	</array>
-	<key>com.apple.security.exception.shared-preference.read-only</key>
-	<array>
-		<string>com.apple.Archetype</string>
-	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
 		<string>kCFPreferencesAnyApplication</string>
+		<string>com.apple.Archetype</string>
 	</array>
 	<key>com.apple.security.personal-information.addressbook</key>
 	<true/>

```
### textunderstandingd

> `/usr/libexec/textunderstandingd`

```diff

 	<true/>
 	<key>com.apple.modelmanager.inference</key>
 	<true/>
+	<key>com.apple.private.appintents.connection</key>
+	<true/>
 	<key>com.apple.private.appintents.extension-host</key>
 	<true/>
 	<key>com.apple.private.assets.accessible-asset-types</key>

 		<string>kTCCServicePhotos</string>
 		<string>kTCCServiceCalendar</string>
 	</array>
+	<key>com.apple.private.tcc.manager.access.read</key>
+	<array>
+		<string>kTCCServiceSiriAccess</string>
+	</array>
 	<key>com.apple.privatecloudcompute.knownRateLimits</key>
 	<true/>
 	<key>com.apple.proactive.PersonalizationPortrait.TextUnderstanding</key>

 		<string>com.apple.powerlog.plxpclogger.xpc</string>
 		<string>com.apple.PerfPowerTelemetryClientRegistrationService</string>
 		<string>com.apple.privatecloudcompute</string>
+		<string>com.apple.linkd.application-service</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>

```
### tipsd

> `/usr/libexec/tipsd`

```diff

 		<string>com.apple.cloudd</string>
 		<string>com.apple.contactsd</string>
 		<string>com.apple.controlcenter.remoteservice</string>
+		<string>com.apple.EligibilityQuorum.com.apple.AudioIntelligence</string>
 		<string>com.apple.enroll.state</string>
 		<string>com.apple.itunescloud.music-subscription-status-service</string>
 		<string>com.apple.mobile.keybagd.UserManager.xpc</string>

```
### toolkitd

> `/usr/libexec/toolkitd`

```diff

 	<true/>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.ids.messaging</key>
+	<array>
+		<string>com.apple.private.alloy.contextsync</string>
+		<string>com.apple.private.alloy.contextsync.local</string>
+	</array>
 	<key>com.apple.private.intelligenceplatform.client-identifier</key>
 	<string>com.apple.shortcuts</string>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>

 		<string>com.apple.powerlog.plxpclogger.xpc</string>
 		<string>com.apple.userprofiles</string>
 	</array>
+	<key>com.apple.security.exception.shared-preference.read-only</key>
+	<array>
+		<string>com.apple.homed</string>
+	</array>
 	<key>com.apple.shortcuts.toolkitd</key>
 	<true/>
 </dict>

```
### triald

> `/usr/libexec/triald`

```diff

 	<key>com.apple.private.biome.read-only</key>
 	<array>
 		<string>Siri.AnalyticsIdentifiers.UserAggregationId</string>
+		<string>Safari.SearchEngine</string>
 	</array>
 	<key>com.apple.private.cloudkit.buddyAccess</key>
 	<true/>

 	</array>
 	<key>com.apple.security.network.client</key>
 	<true/>
+	<key>com.apple.security.system-groups</key>
+	<array>
+		<string>systemgroup.com.apple.powerlog</string>
+	</array>
 	<key>com.apple.triald.system.from-agent</key>
 	<true/>
 	<key>keychain-access-groups</key>

```
### triald_system

> `/usr/libexec/triald_system`

```diff

 	<true/>
 	<key>com.apple.security.attestation.access</key>
 	<true/>
+	<key>com.apple.security.system-groups</key>
+	<array>
+		<string>systemgroup.com.apple.powerlog</string>
+	</array>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>com.apple.triald</string>

```
### tvremoted

> `/usr/libexec/tvremoted`

```diff

 	<true/>
 	<key>com.apple.homekit.private-spi-access</key>
 	<true/>
+	<key>com.apple.homepodaccessorysettings.client</key>
+	<true/>
 	<key>com.apple.icloud.findmydeviced.localfindable.tvremote</key>
 	<true/>
 	<key>com.apple.intelligentrouting.recommendationservice</key>

 	<true/>
 	<key>com.apple.private.homekit</key>
 	<true/>
+	<key>com.apple.private.homekit.home-location</key>
+	<true/>
+	<key>com.apple.private.homekit.location</key>
+	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>tvremoted</string>
 	<key>com.apple.private.tcc.allow</key>

 	<array>
 		<string>/Applications/</string>
 		<string>/private/var/containers/Bundle/Application/</string>
+		<string>/private/var/mobile/Library/UserConfigurationProfiles/EffectiveUserSettings.plist</string>
 		<string>/private/var/preferences/SystemConfiguration/com.apple.wifi.plist</string>
 		<string>/usr/libexec/</string>
 	</array>

 		<string>com.apple.coremedia.volumecontroller.xpc</string>
 		<string>com.apple.frontboard.systemappservices</string>
 		<string>com.apple.homed.xpc</string>
+		<string>com.apple.homepodaccessorysettings.server</string>
 		<string>com.apple.icloud.findmydeviced.localfindable.tvremote</string>
 		<string>com.apple.intelligentroutingd.xpc.media</string>
 		<string>com.apple.iohideventsystem</string>

```
### uarpassetmanagerd

> `/usr/libexec/uarpassetmanagerd`

```diff

 	<true/>
 	<key>com.apple.uarpassetmanagerservice.uarp</key>
 	<true/>
-	<key>keychain-access-groups</key>
-	<array>
-		<string>apple</string>
-	</array>
 	<key>platform-application</key>
 	<true/>
 	<key>seatbelt-profiles</key>

```
### uarpd

> `/usr/libexec/uarpd`

```diff

 	<array>
 		<string>com.apple.ist.ds.appleconnect.mobile.external</string>
 	</array>
+	<key>com.apple.security.hardened-process</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations</key>
+	<true/>
 	<key>com.apple.security.network.client</key>
 	<true/>
 	<key>com.apple.security.ts.asset-access</key>

```
### uarppersonalizationd

> `/usr/libexec/uarppersonalizationd`

```diff

 	</array>
 	<key>com.apple.application-identifier</key>
 	<string>com.apple.uarppersonalizationd</string>
+	<key>com.apple.mobileactivationd.bridge</key>
+	<true/>
+	<key>com.apple.mobileactivationd.device-identifiers</key>
+	<true/>
+	<key>com.apple.mobileactivationd.spi</key>
+	<true/>
+	<key>com.apple.private.MobileGestalt.AllowedProtectedKeys</key>
+	<array>
+		<string>SerialNumber</string>
+		<string>UniqueDeviceID</string>
+	</array>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
 	<key>com.apple.private.tcc.allow</key>

 	</array>
 	<key>com.apple.private.xpc.launchd.per-user-lookup</key>
 	<true/>
+	<key>com.apple.security.attestation.access</key>
+	<true/>
 	<key>com.apple.security.exception.mach-lookup.global-name</key>
 	<array>
 		<string>com.apple.SBUserNotification</string>
 		<string>com.apple.installerauthagent</string>
 		<string>com.apple.AppSSO.service-xpc</string>
 		<string>com.apple.uarp.asset.personalization.complete</string>
+		<string>com.apple.mobileactivationd</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>

 	<true/>
 	<key>com.apple.uarppersonalization.btleserver</key>
 	<true/>
+	<key>keychain-access-groups</key>
+	<array>
+		<string>apple</string>
+		<string>com.apple.narrative.client</string>
+	</array>
 	<key>platform-application</key>
 	<true/>
 </dict>

```
### visionhwserverd

> `/usr/libexec/visionhwserverd`

```diff

 <dict>
 	<key>com.apple.camera.iokit-user-access</key>
 	<true/>
+	<key>com.apple.locationd.device-impact</key>
+	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
 	<key>com.apple.security.exception.iokit-user-client-class</key>

```
### watchdogd

> `/usr/libexec/watchdogd`

```diff

 	<true/>
 	<key>com.apple.private.xpc.launchd.job-manager</key>
 	<string>com.apple.watchdogd</string>
+	<key>com.apple.private.xpc.launchd.system-job-bootstrap</key>
+	<true/>
 	<key>com.apple.security.exception.iokit-user-client-class</key>
 	<array>
 		<string>EndpointSecurityExternalClient</string>

```

### 🆕 wirelessperceptiond

> `/usr/libexec/wirelessperceptiond`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>com.apple.developer.networking.wifi-info</key>
	<true/>
	<key>com.apple.managedconfiguration.profiled.profile-list-read</key>
	<true/>
	<key>com.apple.private.biome.client-identifier</key>
	<string>com.apple.wirelessperceptiond</string>
	<key>com.apple.private.biome.read-only</key>
	<array>
		<string>WirelessPerception.MotionDetection:subscriptions</string>
	</array>
	<key>com.apple.private.biome.read-write</key>
	<array>
		<string>WirelessPerception.MotionDetection</string>
	</array>
	<key>com.apple.private.corewifi</key>
	<true/>
	<key>com.apple.private.corewifi.NDD.setter</key>
	<true/>
	<key>com.apple.private.corewifi.blockedbands.setter</key>
	<true/>
	<key>com.apple.private.corewifi.bssid</key>
	<true/>
	<key>com.apple.private.corewifi.companioncountrycode.setter</key>
	<true/>
	<key>com.apple.private.corewifi.countrycode</key>
	<true/>
	<key>com.apple.private.corewifi.internal</key>
	<true/>
	<key>com.apple.private.corewifi.mac-addr</key>
	<true/>
	<key>com.apple.private.corewifi.readonly</key>
	<true/>
	<key>com.apple.private.managedclient.configurationprofiles</key>
	<true/>
	<key>com.apple.private.security.no-container</key>
	<true/>
	<key>com.apple.security.application-groups</key>
	<array>
		<string>AirPort</string>
	</array>
	<key>com.apple.security.exception.files.absolute-path.read-only</key>
	<array/>
	<key>com.apple.security.exception.files.home-relative-path.read-write</key>
	<array/>
	<key>com.apple.security.exception.iokit-user-client-class</key>
	<array>
		<string>RootDomainUserClient</string>
		<string>AppleSPUUserClient</string>
		<string>IOHIDLibUserClient</string>
		<string>IOSurfaceRootUserClient</string>
		<string>IOSurfaceAcceleratorClient</string>
		<string>H11ANEInDirectPathClient</string>
		<string>AGXDeviceUserClient</string>
		<string>AppleSMCClient</string>
	</array>
	<key>com.apple.security.exception.mach-lookup.global-name</key>
	<array>
		<string>com.apple.wirelessperception.session</string>
	</array>
	<key>com.apple.security.exception.shared-preference.read-only</key>
	<array>
		<string>com.apple.wirelessperception</string>
	</array>
	<key>com.apple.security.ts.tmpdir</key>
	<string>WirelessPerception</string>
	<key>com.apple.symptom_diagnostics.report</key>
	<true/>
	<key>com.apple.wifi.manager-access</key>
	<true/>
	<key>com.apple.wirelessperception.session</key>
	<true/>
	<key>keychain-access-groups</key>
	<array>
		<string>apple</string>
	</array>
	<key>platform-application</key>
	<true/>
</dict>
</plist>

```
### BTLEServer

> `/usr/sbin/BTLEServer`

```diff

 	<true/>
 	<key>com.apple.private.CallHistory.read-write</key>
 	<true/>
+	<key>com.apple.private.accessories.transport-client</key>
+	<true/>
 	<key>com.apple.private.corespeech.xpc</key>
 	<true/>
 	<key>com.apple.private.corespeechd.activation</key>

```
### appleh16camerad

> `/usr/sbin/appleh16camerad`

```diff

 	<true/>
 	<key>com.apple.private.ZhuGeSupport.CopyValue</key>
 	<true/>
+	<key>com.apple.private.camera.isp-setfile-load</key>
+	<true/>
 	<key>com.apple.private.cmio.extension.configuration</key>
 	<true/>
 	<key>com.apple.private.tcc.manager.check-by-audit-token</key>

```
### bluetoothd

> `/usr/sbin/bluetoothd`

```diff

 	<true/>
 	<key>com.apple.private.ZhuGeSupport.CopyValue</key>
 	<true/>
+	<key>com.apple.private.accessories.transport-client</key>
+	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
 	<key>com.apple.private.applecredentialmanager.allow</key>

 	<true/>
 	<key>com.apple.springboard.statusbarstyleoverrides</key>
 	<true/>
-	<key>com.apple.tailspin.config-apply</key>
-	<true/>
-	<key>com.apple.tailspin.dump-output</key>
-	<true/>
 	<key>com.apple.telephonyutilities.callservicesd</key>
 	<array>
 		<string>access-calls</string>

```
### dietappleh16camerad

> `/usr/sbin/dietappleh16camerad`

```diff

 	<true/>
 	<key>com.apple.private.ZhuGeSupport.CopyValue</key>
 	<true/>
+	<key>com.apple.private.camera.isp-setfile-load</key>
+	<true/>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>
 		<string>AGXCommandQueue</string>

```
### wifid

> `/usr/sbin/wifid`

```diff

 		<string>com.apple.mobileasset.autoasset</string>
 		<string>com.apple.triald.namespace-management</string>
 		<string>com.apple.centaurid.xpc</string>
+		<string>com.apple.wirelessperception.session</string>
 		<string>com.apple.AccessorySetupUI</string>
 		<string>com.apple.AccessorySetupUI.services.presenter</string>
 		<string>com.apple.lsd.mapdb</string>

 	<true/>
 	<key>com.apple.wifivelocity</key>
 	<true/>
+	<key>com.apple.wirelessperception.session</key>
+	<true/>
 	<key>com.apple.wlan.authentication</key>
 	<true/>
 	<key>keychain-access-groups</key>

```


### SystemOS

### com.apple.WebKit.WebContent.CaptivePortal

> `/System/Library/ExtensionKit/Extensions/WebContentCaptivePortalExtension.appex/com.apple.WebKit.WebContent.CaptivePortal`

```diff

 		<string>com.apple.mediaaccessibility.audibleMediaSettingsChanged</string>
 		<string>com.apple.mediaaccessibility.captionAppearanceSettingsChanged</string>
 		<string>com.apple.powerlog.state_changed</string>
+		<string>com.apple.powerlog.state_changed.ClientID.*</string>
 		<string>com.apple.preferences.sounds.keyboard-audio.changed</string>
 		<string>com.apple.runningboard.daemonstartup</string>
 		<string>com.apple.system.logging.prefschanged</string>

```
### com.apple.WebKit.WebContent.EnhancedSecurity

> `/System/Library/ExtensionKit/Extensions/WebContentEnhancedSecurityExtension.appex/com.apple.WebKit.WebContent.EnhancedSecurity`

```diff

 		<string>com.apple.mediaaccessibility.audibleMediaSettingsChanged</string>
 		<string>com.apple.mediaaccessibility.captionAppearanceSettingsChanged</string>
 		<string>com.apple.powerlog.state_changed</string>
+		<string>com.apple.powerlog.state_changed.ClientID.*</string>
 		<string>com.apple.preferences.sounds.keyboard-audio.changed</string>
 		<string>com.apple.runningboard.daemonstartup</string>
 		<string>com.apple.system.logging.prefschanged</string>

```
### com.apple.WebKit.WebContent

> `/System/Library/ExtensionKit/Extensions/WebContentExtension.appex/com.apple.WebKit.WebContent`

```diff

 		<string>com.apple.mediaaccessibility.audibleMediaSettingsChanged</string>
 		<string>com.apple.mediaaccessibility.captionAppearanceSettingsChanged</string>
 		<string>com.apple.powerlog.state_changed</string>
+		<string>com.apple.powerlog.state_changed.ClientID.*</string>
 		<string>com.apple.preferences.sounds.keyboard-audio.changed</string>
 		<string>com.apple.runningboard.daemonstartup</string>
 		<string>com.apple.system.logging.prefschanged</string>

 	</array>
 	<key>com.apple.private.verified-jit</key>
 	<true/>
+	<key>com.apple.private.verified-jit-mode</key>
+	<integer>1</integer>
 	<key>com.apple.private.web-browser-engine.webcontent</key>
 	<true/>
 	<key>com.apple.private.webinspector.allow-remote-inspection</key>

```


### AppOS

### AuthenticationServicesAgent

> `/usr/libexec/AuthenticationServicesAgent`

```diff

 	<string>com.apple.mobilesafari</string>
 	<key>aps-connection-initiate</key>
 	<true/>
+	<key>com.apple.BTServer.rawBytesAdvertise</key>
+	<true/>
 	<key>com.apple.CommCenter.fine-grained</key>
 	<array>
 		<string>spi</string>

 	</array>
 	<key>com.apple.private.coreservices.canmaplsdatabase</key>
 	<true/>
+	<key>com.apple.private.familycircle</key>
+	<true/>
 	<key>com.apple.private.imcore.imagent</key>
 	<true/>
 	<key>com.apple.private.keychain.inet_expansion_fields</key>

 	<true/>
 	<key>com.apple.private.octagon</key>
 	<true/>
+	<key>com.apple.private.personas.no.inherit</key>
+	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
 	<key>com.apple.private.security.storage.Safari</key>

```
### SafariBookmarksSyncAgent

> `/usr/libexec/SafariBookmarksSyncAgent`

```diff

 	<true/>
 	<key>com.apple.private.corespotlight.bundleid</key>
 	<string>com.apple.mobilesafari</string>
+	<key>com.apple.private.ids.messaging</key>
+	<array>
+		<string>com.apple.private.alloy.safari.notify</string>
+	</array>
+	<key>com.apple.private.ids.messaging.urgent-priority</key>
+	<array>
+		<string>com.apple.private.alloy.safari.notify</string>
+	</array>
+	<key>com.apple.private.ids.registration</key>
+	<array>
+		<string>com.apple.private.alloy.safari.notify</string>
+	</array>
 	<key>com.apple.private.interstellar.data-access</key>
 	<string>*</string>
 	<key>com.apple.private.security.container-required</key>

 		<string>com.apple.spotlight.IndexAgent</string>
 		<string>com.apple.securityd</string>
 		<string>com.apple.linkd.application-service</string>
+		<string>com.apple.siriactionsd.xpc</string>
+		<string>com.apple.identityservicesd.embedded.auth</string>
+		<string>com.apple.identityservicesd.nsxpc</string>
+		<string>com.apple.identityservicesd.idquery.embedded.auth</string>
+		<string>com.apple.linkd.mediator</string>
+		<string>com.apple.linkd.registry</string>
 		<string>com.apple.spotlight.SearchAgent</string>
 	</array>
+	<key>com.apple.security.exception.mach-register.global-name</key>
+	<array>
+		<string>com.apple.private.alloy.safari.notify-idswake</string>
+	</array>
 	<key>com.apple.security.exception.shared-preference.read-write</key>
 	<array>
 		<string>com.apple.mobilesafarishared</string>
 	</array>
+	<key>com.apple.shortcuts.trigger-editing</key>
+	<true/>
+	<key>com.apple.siri.VoiceShortcuts.xpc</key>
+	<true/>
 	<key>keychain-access-groups</key>
 	<array>
 		<string>com.apple.Safari.WBSDevice</string>

```
### webbookmarksd

> `/usr/libexec/webbookmarksd`

```diff

 	<true/>
 	<key>com.apple.private.accounts.allaccounts</key>
 	<true/>
+	<key>com.apple.private.appintents.attribution.bundle-identifier</key>
+	<string>com.apple.mobilesafari</string>
 	<key>com.apple.private.biome.read-write</key>
 	<array>
 		<string>Unilog.SafariSearch.Stage</string>

```
### webpushd

> `/usr/libexec/webpushd`

```diff

 <dict>
 	<key>aps-connection-initiate</key>
 	<true/>
+	<key>com.apple.developer.hardened-process</key>
+	<true/>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
 	<key>com.apple.private.launchservices.allowopenwithanyhandler</key>

 	<array>
 		<string>/private/var/db/os_eligibility/eligibility.plist</string>
 	</array>
+	<key>com.apple.security.hardened-process.checked-allocations.no-tagged-receive</key>
+	<true/>
+	<key>com.apple.security.hardened-process.checked-allocations.soft-mode</key>
+	<true/>
 	<key>com.apple.security.hardened-process.containment.ipc</key>
 	<true/>
 	<key>com.apple.springboard.opensensitiveurl</key>

```


