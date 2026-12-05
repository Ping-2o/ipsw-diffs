## 🔑 Entitlements

### filesystem

### com.apple.WebKit.Model

> `/System/Library/Frameworks/WebKit.framework/XPCServices/com.apple.WebKit.Model.xpc/com.apple.WebKit.Model`

```diff

 	<true/>
 	<key>com.apple.developer.hardened-process</key>
 	<true/>
+	<key>com.apple.developer.web-browser-engine.webcontent</key>
+	<true/>
 	<key>com.apple.pac.shared_region_id</key>
 	<string>WebKitModel</string>
 	<key>com.apple.private.memorystatus</key>

```
### intelligencecontextd

> `/System/Library/PrivateFrameworks/IntelligenceFlowContextRuntime.framework/intelligencecontextd`

```diff

 		<string>private-controller-api</string>
 		<string>private-provider-api</string>
 	</array>
+	<key>com.apple.developer.homekit</key>
+	<true/>
 	<key>com.apple.frontboard.launchapplications</key>
 	<true/>
 	<key>com.apple.frontboardservices.display-layout-monitor</key>

 	<true/>
 	<key>com.apple.private.dmd.policy</key>
 	<true/>
+	<key>com.apple.private.homekit</key>
+	<true/>
 	<key>com.apple.private.intelligenceplatform.use-cases</key>
 	<dict>
 		<key>ContextRetrieval</key>

 		<string>com.apple.arkit.service.authorization</string>
 		<string>com.apple.arkit.service.cameraFrameProvider</string>
 		<string>com.apple.arkit.service.prediction</string>
+		<string>com.apple.homed.xpc</string>
 		<string>com.apple.siri.device_resolution</string>
 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>

 		<string>com.apple.assistant.public</string>
 		<string>com.apple.TelephonyUtilities</string>
 		<string>com.apple.UnifiedAssetFramework</string>
+		<string>com.apple.homed</string>
 	</array>
 	<key>com.apple.security.iokit-user-client-class</key>
 	<array>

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


