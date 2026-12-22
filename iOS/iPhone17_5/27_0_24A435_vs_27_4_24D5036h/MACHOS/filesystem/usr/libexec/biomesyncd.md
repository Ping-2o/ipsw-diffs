## biomesyncd

> `/usr/libexec/biomesyncd`

### Sections with Same Size but Changed Content

- `__DATA_CONST.__objc_classlist`
- `__DATA_CONST.__objc_catlist`
- `__DATA_CONST.__objc_protolist`
- `__DATA_CONST.__objc_protorefs`
- `__DATA_CONST.__objc_superrefs`
- `__DATA_CONST.__objc_intobj`
- `__DATA_CONST.__linkguard`
- `__DATA.__objc_data`
- `__DATA.__data`

```diff

-250.0.0.3.0
-  __TEXT.__text: 0x4a748
-  __TEXT.__auth_stubs: 0xd00
-  __TEXT.__objc_stubs: 0x8900
-  __TEXT.__objc_methlist: 0x3c44
-  __TEXT.__const: 0x134a
-  __TEXT.__gcc_except_tab: 0x89c
-  __TEXT.__objc_methname: 0xa3f4
-  __TEXT.__cstring: 0x59f8
+259.7.0.1.0
+  __TEXT.__text: 0x4e84c
+  __TEXT.__auth_stubs: 0xd10
+  __TEXT.__objc_stubs: 0x8e40
+  __TEXT.__objc_methlist: 0x3de4
+  __TEXT.__const: 0x1352
+  __TEXT.__gcc_except_tab: 0x900
+  __TEXT.__objc_methname: 0xac13
+  __TEXT.__cstring: 0x5e98
   __TEXT.__objc_classname: 0x7f2
-  __TEXT.__objc_methtype: 0x1733
-  __TEXT.__oslogstring: 0x6468
-  __TEXT.__unwind_info: 0x10d8
-  __DATA_CONST.__const: 0x1160
-  __DATA_CONST.__cfstring: 0x4740
+  __TEXT.__objc_methtype: 0x17af
+  __TEXT.__oslogstring: 0x6e77
+  __TEXT.__unwind_info: 0x11a0
+  __DATA_CONST.__const: 0x1148
+  __DATA_CONST.__cfstring: 0x4820
   __DATA_CONST.__objc_classlist: 0x1c0
   __DATA_CONST.__objc_catlist: 0x20
   __DATA_CONST.__objc_protolist: 0xb0
   __DATA_CONST.__objc_imageinfo: 0x8
   __DATA_CONST.__objc_protorefs: 0x10
   __DATA_CONST.__objc_superrefs: 0x1a0
-  __DATA_CONST.__objc_arraydata: 0x5a0
-  __DATA_CONST.__objc_arrayobj: 0x8a0
+  __DATA_CONST.__objc_arraydata: 0x5d0
+  __DATA_CONST.__objc_arrayobj: 0x900
   __DATA_CONST.__objc_intobj: 0x2e8
+  __DATA_CONST.__objc_dictobj: 0xa0
   __DATA_CONST.__linkguard: 0xe
-  __DATA_CONST.__objc_dictobj: 0x78
-  __DATA_CONST.__auth_got: 0x690
-  __DATA_CONST.__got: 0x448
-  __DATA.__objc_const: 0x7708
-  __DATA.__objc_selrefs: 0x28e0
+  __DATA_CONST.__auth_got: 0x698
+  __DATA_CONST.__got: 0x460
+  __DATA.__objc_const: 0x7738
+  __DATA.__objc_selrefs: 0x2a28
   __DATA.__objc_ivar: 0x3ec
   __DATA.__objc_data: 0x1180
   __DATA.__data: 0x840

   - /usr/lib/swift/libswiftXPC.dylib
   - /usr/lib/swift/libswift_Builtin_float.dylib
   - /usr/lib/swift/libswiftos.dylib
-  UUID: 59BA6881-5638-369F-B2E5-E71BDC2347BA
-  Functions: 1627
-  Symbols:   356
-  CStrings:  3072
+  UUID: 21798186-5A1D-318F-BCCF-6D61F3C1321A
+  Functions: 1689
+  Symbols:   358
+  CStrings:  3168
 
Symbols:
+ _OBJC_CLASS_$_BMComputeSourceChangeReporter
+ __os_feature_enabled_impl
CStrings:
+ "%@%@_"
+ "%@%@_%@"
+ "-[BMSyncServiceServer cascadeRapportSyncWithReply:]"
+ "@\"<BMViewEventReporter>\""
+ "B32@0:8d16@24"
+ "B40@0:8^d16@24@32"
+ "B48@0:8@16@24Q32^@40"
+ "B56@0:8@16@24@32@40@48"
+ "B56@0:8@16@24@32Q40^@48"
+ "BMXPCSyncChangeReporter: stream %@ remote %@: failed to notify of changes: %@"
+ "BMXPCSyncChangeReporter: stream %@ remote %@: failed to notify of user deletions: %@"
+ "Biome"
+ "DELETE FROM DevicePeer WHERE device_identifier IN (WITH newest(ids, last_sync_date) AS (SELECT ids_device_identifier, MAX(last_sync_date) FROM DevicePeer WHERE ids_device_identifier != '' GROUP BY ids_device_identifier) SELECT older.device_identifier FROM DevicePeer AS older JOIN newest ON newest.ids = older.ids_device_identifier WHERE older.me IS NOT 1 AND older.last_sync_date < newest.last_sync_date) AND device_identifier NOT IN (SELECT site FROM CRDTLocation WHERE state != ?)"
+ "DELETE FROM Metadata WHERE substr(key, 1, ?) = ?"
+ "Dropping malformed deleted location from peer for stream %{public}@"
+ "Failed to clear the local device flag for %@: %@"
+ "Failed to delete device peer %@: %@"
+ "Failed to delete superseded device peers: %@"
+ "HighestPostedEventTimestamp_"
+ "RetiredLocalSiteIdentifiers"
+ "SELECT * FROM DevicePeer WHERE device_identifier NOT IN (WITH newest(ids, last_sync_date) AS (SELECT ids_device_identifier, MAX(last_sync_date) FROM DevicePeer WHERE ids_device_identifier != '' GROUP BY ids_device_identifier) SELECT older.device_identifier FROM DevicePeer AS older JOIN newest ON newest.ids = older.ids_device_identifier WHERE older.me IS NOT 1 AND older.last_sync_date < newest.last_sync_date)"
+ "SELECT value FROM Metadata WHERE key = ?"
+ "TB,R,N,GisSyncSessionInFlight"
+ "TimeTravelDeviceRotation"
+ "TimeTravelPoolCleanup"
+ "Tombstone segment %@ in stream %@ is already gone; assuming the store's configured version %u for bookmark ordering"
+ "_eventReporter"
+ "addRetiredLocalSiteIdentifier:"
+ "adoptMultiStreamManager:"
+ "adoptPrimarySyncManager:"
+ "anySyncStreamHoldsFutureDatedEventsInStreamConfigurations:account:"
+ "anySyncStreamIsFrozenAndRecoveredForSiteIdentifier:primaryDatabase:accountDatabase:account:streamConfigurations:"
+ "arrayByAddingObject:"
+ "cascadeRapportSync called"
+ "clearLocalDeviceFlagForDeviceWithIdentifier:"
+ "com.apple.biomesyncd.cascade.deviceAdded"
+ "configDatastoreVersion"
+ "could not open a transaction to remove retired and superseded device peers"
+ "could not open a transaction to rotate the local device identifier"
+ "d32@0:8@16@24"
+ "deleteSupersededRemotePeersWithoutLocationsOtherThanState:"
+ "deleteSyncDevicePeerWithIdentifier:"
+ "deleted %d superseded device peers that hold no data"
+ "deleted location %@ was already handled, but earlier locations of its site are not deleted; deleting them"
+ "failed to read the device peers that are not superseded: %@"
+ "failed to read the locations of site %@ in stream %{public}@: %@"
+ "failed to read the retired local site identifiers: %@"
+ "failed to read the sites of locations not in state %ld: %@"
+ "failed to rebuild the sync stream manager to adopt a rotated local device identifier"
+ "failed to remove the highest posted timestamps of site %@: %@"
+ "failed to retire site %@ in stream %{public}@"
+ "failed to rotate the local device identifier while sync was frozen"
+ "handleCompanionLinkDeviceAddedWithCompletionHandler:"
+ "handleHighestDeletedLocationDidFetchRecord: can't build location from stream:%{public}@ site:%{public}@ day:%ld"
+ "handleHighestDeletedLocationDidFetchRecord: no location row for stream:%{public}@ site:%{public}@ day:%ld; not recording it as the highest deleted location"
+ "hasElapsed:sinceDate:"
+ "hasLocationForSiteIdentifier:inStream:atOrBeforeDay:withStateOtherThan:error:"
+ "hasLocationForSiteIdentifier:inStream:withStateOtherThan:error:"
+ "hasSavedHighestDeletedLocationRecordsForSiteIdentifier:streamConfigurations:"
+ "highestLocationForSiteIdentifier:inStream:"
+ "highestPostedEventTimestampForSiteIdentifier:inStream:"
+ "highestPostedEventTimestampKeyForSiteIdentifier:inStream:"
+ "isSyncSessionInFlight"
+ "isTimeTravelStreamResetEnabledForConfig:"
+ "newEnumeratorFromStartTime:endTime:maxEvents:options:"
+ "newEnumeratorStartingAfterBookmark:reader:notBefore:"
+ "not rotating the local device identifier: stream %{public}@ cannot be read"
+ "not rotating the local device identifier: stream %{public}@ still holds future dated events"
+ "not rotating the local device identifier: there is no identified local device to retire"
+ "peersExceptSupersededRemotePeers"
+ "populateAtomBatch could not open a reader for bookmark %@, adding a placeholder append: %@"
+ "readNewestEventTimestamp:forStreamConfiguration:account:"
+ "rebuildPrimaryUserSyncStreamManagerIfIdentifierRotationIsDue"
+ "refusing to record an unusable retired local site identifier %@"
+ "remotePeers"
+ "removeHighestPostedEventTimestampsForSiteIdentifier:"
+ "removeRetiredAndSupersededPeersForStreamConfigurations:shouldContinue:"
+ "removeRetiredLocalSiteIdentifiers:"
+ "removed %lu retired local site identifiers that hold no data"
+ "resetImmediateSyncBudget"
+ "retireLocationsForRetiredLocalSiteIdentifiersInManagers:database:"
+ "retireSiteIdentifier:"
+ "retiredLocalSiteIdentifiers"
+ "retiring site %@ in stream %{public}@ up to and including %@; peers will prune everything that site contributed"
+ "rolling back a failed local device identifier rotation"
+ "rolling back removing retired and superseded device peers"
+ "rotateLocalDeviceIdentifier"
+ "rotateLocalDeviceIdentifierIfFrozenAndEveryStreamRecovered:primaryDatabase:accountDatabase:account:streamConfigurations:"
+ "rotated the local device identifier because sync was frozen and every sync stream is free of future dated events"
+ "seedHighestPostedEventTimestampIfLastPostedEventIsGone:reader:"
+ "setHighestPostedEventTimestamp:forSiteIdentifier:inStream:"
+ "shouldRotateLocalDeviceIdentifierForPeerStatusTracker:primaryDatabase:accountDatabase:account:streamConfigurations:"
+ "siteIdentifiersOfLocationsWithStateOtherThan:"
+ "state != ?"
+ "stream %{public}@ has posted atoms whose events are gone from disk; seeding the highest posted timestamp to %f so no earlier event is posted to peers"
+ "stream %{public}@ retracted %lu atoms in %@ whose events are no longer on disk; peers will prune their copies"
+ "stream %{public}@ withheld %lu events at or below the highest already posted timestamp %f; sync for this stream stays frozen until the clock passes it"
+ "streamConfigurations"
+ "streamDeletionWithStreamIdentifier:remoteName:error:"
+ "streamUpdatedWithStreamIdentifier:remoteName:error:"
+ "syncAllPersonasNowWithReason:activity:completionHandler:"
+ "syncSessionInFlight"
+ "syncsInPrimaryDatabase:"
+ "unable to record deleted location %@"
+ "v12@?0B8"
+ "v40@0:8d16@24@32"
- "%@:remotes:%@"
- "@\"<BMGDXPCCoordinationService>\""
- "BMCoordinationXPCSyncEventReporter: stream %@: failed to notify coordination service of changes: %@"
- "BMCoordinationXPCSyncEventReporter: stream %@: failed to notify coordination service of user deletions: %@"
- "GDXPCCoordinationService"
- "_coordinationService"
- "activity \"%s\" not supported on this platform"
- "newEnumeratorFromBookmark:options:"
- "streamRemoteIdentifierForStreamName:deviceIdentifier:"
- "streamUpdatedWithStreamName:isDelete:error:"
```
