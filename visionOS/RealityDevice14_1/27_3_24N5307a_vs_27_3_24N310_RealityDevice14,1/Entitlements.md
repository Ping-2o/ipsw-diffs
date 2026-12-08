## 🔑 Entitlements

### filesystem

### Home

> `/private/var/staged_system_apps/Home.app/Home`

```diff

 	</array>
 	<key>com.apple.security.exception.shared-preference.read-only</key>
 	<array>
+		<string>com.apple.AuthKit.AgeRangeSettingsCache</string>
 		<string>com.apple.CloudSubscriptionFeatures.optIn</string>
 		<string>com.apple.duetexpertd</string>
 		<string>com.apple.spotlightui</string>

```
### AuthenticationServicesAgent

> `/usr/libexec/AuthenticationServicesAgent`

```diff

 	<true/>
 	<key>com.apple.private.octagon</key>
 	<true/>
+	<key>com.apple.private.personas.no.inherit</key>
+	<true/>
 	<key>com.apple.private.sandbox.profile:embedded</key>
 	<string>temporary-sandbox</string>
 	<key>com.apple.private.security.storage.Safari</key>

```


