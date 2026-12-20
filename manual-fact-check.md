# Fact check of the manual

Checked on 2026-12-20: manual at commit 8ab2dd5, app sources at 4d8cf7ecd (branch feature/cleanup).
The app's source code was taken as the truth. Nothing was tried in the running app.

There are 68 entries. Tick "Done" once an entry is settled. Links to the app expect the repository
`enroute` next to `enrouteManual`. Delete this file when the list is finished.

## To try on the MacBook

### Import on iOS (entry 29)

- [x] Done. Tried on 2026-12-20 in the iOS 27.3 simulator (iPhone and iPad). The steps work for all file types, also for FPL and PLN. The entry in the share menu is called "Enroute"; "Open With" does not offer the app. Manual and the hint in the app corrected.
- **Why:** The new text follows the hint in the app and the file types in `src/ios/Info.plist`. Nobody has tried the steps.
- **Text to check:** The last note in the section "Import Files from Local or Remote Storage" of [09-referenceWorkflow/01-share.rst](src/09-referenceWorkflow/01-share.rst): "Use the app "Files" instead: Locate your file, open the share menu and choose **Enroute Flight Navigation**."
- **Steps:**
  1. Save a few test files in the app "Files", for example a GPX route, a GeoJSON file, a CUP file, a GeoTIFF chart, a TripKit (ZIP), an MBTILES map, and routes in Garmin FPL and MSFS PLN format.
  2. In Enroute, open "Route and Wind" and choose "Import…" from the three-dot-menu. Expected: only a hint, no file dialog. The same on the pages "Maps and Data" and "Waypoints".
  3. In "Files", open the share menu of each test file and choose Enroute. Expected: Enroute opens and asks how to import the file.
- **Look out for:**
  - Is the entry called "Enroute", "Open in Enroute" or "Open with…"? Is it in the share menu at all, or does a tap on the file open Enroute?
  - Is Enroute offered for every file type? If not, the manual should name the exceptions.
  - FPL and PLN are the most likely to fail: `Info.plist` declares these types, but does not list them under `CFBundleDocumentTypes`.
- **If it works differently:** Correct the note in 01-share.rst. The hint in the app says "select 'Open with' from the share menu" and may need the same correction.

## A. Decide first: change the app or the manual?

In these cases the manual may describe the intended behaviour, so the app may be what needs fixing.

### 1. Vertical limit for traffic works only upwards

- [x] Done. Fixed in the app; the manual stays as it is.
- **Manual:** [06-referencePages/01-mainPage.rst:283](src/06-referencePages/01-mainPage.rst#L283), [02-senseAndAvoid/01-whatToExpect.rst:31](src/02-senseAndAvoid/01-whatToExpect.rst#L31), [06-referencePages/06-infoTraffic.rst:79](src/06-referencePages/06-infoTraffic.rst#L79)
- **Says:** "traffic factors only if the vertical distance is less than 1,500 m"
- **Actually:** Traffic more than 1,500 m *above* is hidden, but traffic any distance *below* is shown. `vDist` is signed, and the test has no absolute value.
- **Code:** [TrafficFactor_Abstract.cpp:205](../enroute/src/traffic/TrafficFactor_Abstract.cpp#L205)
- **Suggestion:** App: compare `qAbs(vDist)`. If the app stays as it is: "Traffic more than 1,500 m above you, or more than 20 nm away, is not shown."

### 2. Traffic on the ground is not hidden

- [x] Done. Sentence deleted from the manual.
- **Manual:** [02-senseAndAvoid/01-whatToExpect.rst:33](src/02-senseAndAvoid/01-whatToExpect.rst#L33)
- **Says:** "Aircraft on the ground will not be shown at all"
- **Actually:** The current code has no such filter. Commit d7a79f8fa (2021-03-07) added one, but it is no longer there.
- **Code:** [TrafficFactor_Abstract.cpp:199](../enroute/src/traffic/TrafficFactor_Abstract.cpp#L199)
- **Suggestion:** Restore the filter in the app, or delete the sentence.

### 3. Privacy policy: the OGN server is missing

- [x] Done. Section added to the policy in the app and in the manual, in all languages. The "Privacy Warning" now mentions the map centre.
- **Manual:** [11-appendix/04-privacy.rst:11](src/11-appendix/04-privacy.rst#L11)
- **Says:** "The following sections list the servers that"
- **Actually:** The policy does not mention `aprs.glidernet.org`. With an OGN connection, the app sends that server your position, or the map centre if there is no recent GPS fix.
- **Code:** [TrafficDataSource_Ogn.cpp:108](../enroute/src/traffic/TrafficDataSource_Ogn.cpp#L108), [TrafficDataSource_Ogn.cpp:549](../enroute/src/traffic/TrafficDataSource_Ogn.cpp#L549), [ConnectionManager.qml:332](../enroute/src/qml/pages/ConnectionManager.qml#L332)
- **Suggestion:** Add a section on the Open Glider Network to the policy in the app and in the manual, in all six languages.
- **Note:** The app does show a separate "Privacy Warning" about this when the user adds an OGN connection. That warning does not mention the map centre.

### 4. Privacy policy: external sites open without asking

- [x] Done. The app now asks everywhere, also before it opens the e-mail app. The policy text stays as it is; 01-mainPage.rst quotes the new checkbox label.
- **Manual:** [11-appendix/04-privacy.rst:91](src/11-appendix/04-privacy.rst#L91), [06-referencePages/01-mainPage.rst:167](src/06-referencePages/01-mainPage.rst#L167)
- **Says:** "The app will ask for explicit user authorization before opening any external site or app."
- **Actually:** Many links and buttons open directly, for example the PayPal button, "Open GitHub Issue Page" and the links on the About page. Users can also switch the question off.
- **Code:** [DonatePage.qml:76](../enroute/src/qml/pages/DonatePage.qml#L76), [BugReportPage.qml:198](../enroute/src/qml/pages/BugReportPage.qml#L198), [InfoPage.qml:132](../enroute/src/qml/pages/InfoPage.qml#L132), [main.qml:677](../enroute/src/qml/main.qml#L677)
- **Suggestion:** Ask in the app everywhere, or limit the promise in the policy (app and manual, all six languages). In 01-mainPage.rst, limit the sentence to the Manual menu.

### 5. Android: "Import…" does not add a route to the library

- [x] Done. "Import…" on Android now adds the route to the library, as the manual says; manual unchanged. Tested on the Android emulator.
- **Manual:** [06-referencePages/14-routeLibrary.rst:22](src/06-referencePages/14-routeLibrary.rst#L22), [09-referenceWorkflow/01-share.rst:110](src/09-referenceWorkflow/01-share.rst#L110)
- **Says:** "Choose "Import…" from the three-dot-menu in the header of this page to add a route from a GeoJSON or GPX file."
- **Actually:** This works on Linux and macOS. On Android, the file goes through the general import and becomes the *current* route.
- **Code:** [FlightRouteLibrary.qml:93](../enroute/src/qml/pages/FlightRouteLibrary.qml#L93), [ImportManager.qml:109](../enroute/src/qml/items/ImportManager.qml#L109)
- **Suggestion:** Fix the app, or write: "On Android, "Import…" loads the file as the current route; use "Save to library…" afterwards."

### 6. Dragging text into the window does not work

- [x] Done. The app now treats dropped text like pasted text, as the manual says; manual unchanged.
- **Manual:** [09-referenceWorkflow/01-share.rst:134](src/09-referenceWorkflow/01-share.rst#L134)
- **Says:** "You can import text data items by dragging the text into the"
- **Actually:** The app accepts only a drop with exactly one URL. Plain text leads to the message "Unable to import more than one file at once".
- **Code:** [main.qml:1040](../enroute/src/qml/main.qml#L1040)
- **Suggestion:** Fix the app, or write: "You can import map links by dragging the link into the window. For other text data items, use copy-and-paste."
- **Note:** Read from the code, not tried in the running app.

### 7. iOS: receiver passwords probably do not work at all

- [x] Done. The manual now says that receivers with a password of their own are not supported on iOS. The password feature itself will be removed from the app.
- **Manual:** [02-senseAndAvoid/02-setup-wifi.rst:63](src/02-senseAndAvoid/02-setup-wifi.rst#L63), [02-senseAndAvoid/01-whatToExpect.rst:70](src/02-senseAndAvoid/01-whatToExpect.rst#L70)
- **Says:** "Passwords cannot be stored on iPhone and iPad devices."
- **Actually:** On iOS the Wi-Fi name is always empty. An empty name is not passed to the password dialog, so the password is probably rejected inside the app and never sent.
- **Code:** [PlatformAdaptor_iOS.cpp:53](../enroute/src/platform/PlatformAdaptor_iOS.cpp#L53), [DialogLoader.qml:39](../enroute/src/qml/items/DialogLoader.qml#L39), [PasswordDialog.qml:61](../enroute/src/qml/dialogs/PasswordDialog.qml#L61), [TrafficDataSource_Tcp.cpp:157](../enroute/src/traffic/TrafficDataSource_Tcp.cpp#L157)
- **Suggestion:** Test with a receiver that needs a password. If confirmed, fix the app.
- **Note:** Medium confidence: concluded from the code, not tested on a device.

## B. Wrong in the manual: route and navigation

### 8. "Direct" does not discard the route

- [x] Done. Manual corrected in all three places.
- **Manual:** [03-tutorialBasic/03-plan.rst:132](src/03-tutorialBasic/03-plan.rst#L132), [03-tutorialBasic/01-nearby.rst:9](src/03-tutorialBasic/01-nearby.rst#L9), [07-referenceDialogs/03-waypointDescription.rst:82](src/07-referenceDialogs/03-waypointDescription.rst#L82)
- **Says:** "Tap on "Direct" to discard the current route"
- **Actually:** Only a route with fewer than two waypoints is replaced. Otherwise the app inserts your position, makes the point the next waypoint, skips waypoints that are no longer needed and keeps the rest.
- **Code:** [FlightRoute.cpp:264](../enroute/src/navigation/FlightRoute.cpp#L264)
- **Suggestion:** "Tap on "Direct" to fly from your current position directly to the waypoint. If a route is set, waypoints that are no longer needed are skipped and the rest of the route is kept."

### 9. When the route information is shown

- [x] Done. Manual corrected.
- **Manual:** [03-tutorialBasic/03-plan.rst:43](src/03-tutorialBasic/03-plan.rst#L43)
- **Says:** "shows the info box only when airborne, closer than three nautical miles to the intended route and further than three nautical miles from your destination."
- **Actually:** The limit is 5 nm, and there is no test for being airborne. Otherwise a short message such as "Near destination." is shown.
- **Code:** [Leg.h:222](../enroute/src/navigation/Leg.h#L222), [Navigator.cpp:249](../enroute/src/navigation/Navigator.cpp#L249)
- **Suggestion:** "…only when you are within five nautical miles of the intended route and more than five nautical miles from your destination. Otherwise, a short message such as "Near destination." is shown."
- **Note:** The code comment above Navigator.cpp:249 also still says 3 nm.

### 10. Distances in the route list

- [x] Done. Manual corrected.
- **Manual:** [06-referencePages/09-routeAndWind.rst:82](src/06-referencePages/09-routeAndWind.rst#L82)
- **Says:** "the distance and true course from the previous position"
- **Actually:** Each waypoint shows distance and course from *your current position*. Values between waypoints appear only in the leg entries.
- **Code:** [WaypointDelegate.qml:68](../enroute/src/qml/items/WaypointDelegate.qml#L68)
- **Suggestion:** "Each waypoint is shown with its icon, its name, and a direction summary from your current position."

### 11. When the route menu is available

- [x] Done. Manual corrected.
- **Manual:** [06-referencePages/09-routeAndWind.rst:22](src/06-referencePages/09-routeAndWind.rst#L22)
- **Says:** "Except for "View Library…," all entries are disabled while the route is empty or while the "Wind" tab is selected."
- **Actually:** "Import…" is always enabled. On the "Wind" tab the whole menu is hidden.
- **Code:** [FlightRouteEditor.qml:86](../enroute/src/qml/pages/FlightRouteEditor.qml#L86), [FlightRouteEditor.qml:128](../enroute/src/qml/pages/FlightRouteEditor.qml#L128)
- **Suggestion:** "The menu is available in the "Route" tab only. Except for "View Library…" and "Import…," all entries are disabled while the route is empty."

## C. Wrong in the manual: main page

### 12. Scale of the ICAO map

- [x] Done. Manual corrected.
- **Manual:** [06-referencePages/01-mainPage.rst:193](src/06-referencePages/01-mainPage.rst#L193)
- **Says:** "1:50,000 ICAO maps"
- **Actually:** ICAO charts are 1:500,000, as 11-appendix/02-dataSources.rst says.
- **Suggestion:** "1:500,000"

### 13. Traffic labels

- [x] Done. Manual corrected, the two kinds of label are described separately.
- **Manual:** [06-referencePages/01-mainPage.rst:343](src/06-referencePages/01-mainPage.rst#L343)
- **Says:** "The traffic is labeled with the following pieces of information about the traffic, to the extent known."
- **Actually:** The list fits only traffic with unknown position. Traffic with a known position never shows a callsign, and shows a type only for airships, skydivers and static obstacles. Beyond 400 m vertically the label is "+" or "-", beyond 500 m "++" or "--", without an arrow.
- **Code:** [TrafficFactor_WithPosition.cpp:133](../enroute/src/traffic/TrafficFactor_WithPosition.cpp#L133), [TrafficFactor_DistanceOnly.cpp:38](../enroute/src/traffic/TrafficFactor_DistanceOnly.cpp#L38)
- **Suggestion:** Describe the two kinds of label separately.

### 14. Callsigns and the FLARM database

- [x] Done. Manual corrected.
- **Manual:** [06-referencePages/01-mainPage.rst:356](src/06-referencePages/01-mainPage.rst#L356)
- **Says:** "Traffic callsigns are shown only if the "FLARM Database" has been installed"
- **Actually:** True only for FLARM data. GDL90 messages carry their own callsign.
- **Code:** [TrafficDataSource_Abstract_FLARM.cpp:543](../enroute/src/traffic/TrafficDataSource_Abstract_FLARM.cpp#L543), [TrafficDataSource_Abstract_GDL90.cpp:470](../enroute/src/traffic/TrafficDataSource_Abstract_GDL90.cpp#L470)
- **Suggestion:** "For traffic reported by FLARM devices, callsigns are known only if…"

### 15. Line style of entry routes

- [x] Done. Manual corrected.
- **Manual:** [06-referencePages/01-mainPage.rst:419](src/06-referencePages/01-mainPage.rst#L419)
- **Says:** "Entry routes into control zones, transversal routes as well as holding patterns are shown as solid blue lines."
- **Actually:** Entry routes have long dashes, exit routes short dashes. Only the others are solid.
- **Code:** [FlightMap.qml:454](../enroute/src/qml/items/FlightMap.qml#L454)
- **Suggestion:** "Transit routes and holding patterns are shown as solid blue lines, entry routes into control zones with long dashes, exit routes with short dashes."

### 16. Side view without static pressure

- [x] Done. No change: the warning covers the image, so the side view counts as "not available".
- **Manual:** [06-referencePages/01-mainPage.rst:448](src/06-referencePages/01-mainPage.rst#L448), [06-referencePages/01-mainPage.rst:487](src/06-referencePages/01-mainPage.rst#L487)
- **Says:** "The side view is only available if **Enroute Flight Navigation** has access to static pressure information."
- **Actually:** Without pressure data the side view is still drawn. The app first estimates the pressure altitude from earlier readings, without a warning. If that fails, it uses the geometric altitude and shows a warning.
- **Code:** [SideviewQuickItem.cpp:171](../enroute/src/ui/SideviewQuickItem.cpp#L171), [SideviewQuickItem.cpp:175](../enroute/src/ui/SideviewQuickItem.cpp#L175)
- **Suggestion:** Say that the boundaries are then only approximate and must not be relied on. Also revise "we decided against showing questionable data".

### 17. Line styles in the side view

- [x] Done. Manual corrected.
- **Manual:** [06-referencePages/01-mainPage.rst:549](src/06-referencePages/01-mainPage.rst#L549)
- **Says:** "Outlined with a dashed red line, with light red border."
- **Actually:** Danger, restricted and prohibited areas have a solid red outline, nature preserve areas a solid green one.
- **Code:** [Sideview.qml:96](../enroute/src/qml/items/Sideview.qml#L96), [Sideview.qml:137](../enroute/src/qml/items/Sideview.qml#L137)
- **Suggestion:** Replace "dashed" with "solid" in both entries.

### 18. Transponder Mandatory Zones missing from the side view list

- [x] Done. Manual corrected.
- **Manual:** [06-referencePages/01-mainPage.rst:541](src/06-referencePages/01-mainPage.rst#L541)
- **Says:** "The following airspaces are shown."
- **Actually:** Transponder Mandatory Zones are drawn too, with a dash-dotted line.
- **Code:** [Sideview.qml:116](../enroute/src/qml/items/Sideview.qml#L116)
- **Suggestion:** Add "Transponder Mandatory Zones: Outlined with a black dash-dotted line."

## D. Wrong in the manual: altitude and position

### 19. Source of the pressure altitude

- [x] Done. Manual corrected in all three places.
- **Manual:** [06-referencePages/01-mainPage.rst:88](src/06-referencePages/01-mainPage.rst#L88), [01-gettingStarted/03-firstFlight.rst:74](src/01-gettingStarted/03-firstFlight.rst#L74), [10-referenceTechnology/03-altitude.rst:50](src/10-referenceTechnology/03-altitude.rst#L50)
- **Says:** "The pressure altitude is only available if your device is connected to a traffic receiver"
- **Actually:** The app also uses the device's own pressure sensor if "Use cabin pressure…" is enabled on the Aircraft page.
- **Code:** [PositionProvider.cpp:297](../enroute/src/positioning/PositionProvider.cpp#L297)
- **Suggestion:** Add "…or if your device has a pressure sensor and the option "Use cabin pressure…" is enabled."

### 20. Definition of density altitude

- [x] Done. Manual corrected.
- **Manual:** [10-referenceTechnology/03-altitude.rst:74](src/10-referenceTechnology/03-altitude.rst#L74)
- **Says:** "the ambient pressure/temperature sensors of your device"
- **Actually:** The app computes density altitude from METAR data only, as the next sentence in the manual says.
- **Code:** [METAR.cpp:155](../enroute/src/weather/METAR.cpp#L155)
- **Suggestion:** "…experiences an air density equal to that of the ambient air."

### 21. Simulator position is not always ignored

- [x] Done. Manual corrected in both places, help text in the app and its translations corrected.
- **Manual:** [06-referencePages/03-settings.rst:126](src/06-referencePages/03-settings.rst#L126), [03-tutorialBasic/05-simulator.rst:39](src/03-tutorialBasic/05-simulator.rst#L39)
- **Says:** "As long as the built-in satnav receiver is selected, all position information provided by your flight simulator is ignored."
- **Actually:** If the built-in receiver has no valid position, the app uses the simulator position.
- **Code:** [PositionProvider.cpp:282](../enroute/src/positioning/PositionProvider.cpp#L282)
- **Suggestion:** "As long as the built-in satnav receiver is selected and provides a position, …"
- **Note:** The help text in the app (SettingsPage.qml:311) says the same and needs the same fix.

## E. Wrong in the manual: connections to traffic receivers

### 22. Serial port settings are not guessed

- [x] Done. Manual corrected, also in the Android section.
- **Manual:** [06-referencePages/04-settingsDataConnections.rst:268](src/06-referencePages/04-settingsDataConnections.rst#L268), [06-referencePages/04-settingsDataConnections.rst:240](src/06-referencePages/04-settingsDataConnections.rst#L240)
- **Says:** "attempts to guess the necessary parameters (such as bit rate) automatically"
- **Actually:** New serial and USB connections always use 9600 baud, one stop bit, no flow control.
- **Code:** [ConnectionInfo.h:126](../enroute/src/traffic/ConnectionInfo.h#L126)
- **Suggestion:** State the defaults, and that they can be changed in the dialog "Connection Info". Mention this in the Android section too.

### 23. UDP connections never show "Connected"

- [x] Done. Manual corrected.
- **Manual:** [02-senseAndAvoid/02-setup-wifi.rst:125](src/02-senseAndAvoid/02-setup-wifi.rst#L125), [02-senseAndAvoid/02-setup-wifi.rst:157](src/02-senseAndAvoid/02-setup-wifi.rst#L157)
- **Says:** "If none of the TCP/UDP connections has status "Connected""
- **Actually:** A working UDP connection shows "Receiving Data."
- **Code:** [TrafficDataSource_Udp.cpp:99](../enroute/src/traffic/TrafficDataSource_Udp.cpp#L99), [TrafficDataSource_AbstractSocket.cpp:139](../enroute/src/traffic/TrafficDataSource_AbstractSocket.cpp#L139)
- **Suggestion:** "If no TCP connection has status "Connected" and no UDP connection has status "Receiving Data"…"

### 24. Status text of OGN connections

- [x] Done. Manual corrected.
- **Manual:** [04-tutorialAdvanced/05-OGN.rst:45](src/04-tutorialAdvanced/05-OGN.rst#L45)
- **Says:** "starts with "OGN glidernet.org APRS-IS connection""
- **Actually:** It starts with "Open Glider Network-Connection".
- **Code:** [TrafficDataSource_Ogn.h:118](../enroute/src/traffic/TrafficDataSource_Ogn.h#L118)
- **Suggestion:** Quote the new text.

### 25. Serial port: "discoverable mode"

- [x] Done. Manual corrected.
- **Manual:** [02-senseAndAvoid/04-setup-serialport.rst:55](src/02-senseAndAvoid/04-setup-serialport.rst#L55)
- **Says:** "your device is in discoverable mode"
- **Actually:** That is a Bluetooth term; serial ports have no such mode.
- **Suggestion:** "Make sure that the cable is connected and that the baud rate is correct, then use the button "Reconnect"."

### 26. Serial port: column with the group name

- [x] Done. Manual corrected.
- **Manual:** [02-senseAndAvoid/04-setup-serialport.rst:124](src/02-senseAndAvoid/04-setup-serialport.rst#L124)
- **Says:** "usually the third column from the left"
- **Actually:** In the output of `ls -l`, the third column is the owner; the group is the fourth.
- **Suggestion:** "fourth column"

### 27. Bluetooth Low Energy is supported too

- [x] Done. Manual corrected in all places, including a section title.
- **Manual:** [02-senseAndAvoid/03-setup-bluetooth.rst:5](src/02-senseAndAvoid/03-setup-bluetooth.rst#L5), [02-senseAndAvoid/03-setup-bluetooth.rst:56](src/02-senseAndAvoid/03-setup-bluetooth.rst#L56), [02-senseAndAvoid/06-compatibility.rst:5](src/02-senseAndAvoid/06-compatibility.rst#L5)
- **Says:** "using the Bluetooth Classic radio standard"
- **Actually:** Both Bluetooth Classic and Low Energy work, as other passages of the manual say.
- **Code:** [TrafficDataSource_BluetoothLowEnergy.h:1](../enroute/src/traffic/TrafficDataSource_BluetoothLowEnergy.h#L1)
- **Suggestion:** "Bluetooth Classic or Bluetooth Low Energy"

### 28. Kinds of connection that users can add

- [x] Done. Manual corrected.
- **Manual:** [10-referenceTechnology/01-trafficData.rst:28](src/10-referenceTechnology/01-trafficData.rst#L28)
- **Says:** "traffic data receivers with Bluetooth Classic interfaces"
- **Actually:** TCP, UDP, Bluetooth, serial port/USB and the Open Glider Network can all be added.
- **Code:** [ConnectionManager.qml:242](../enroute/src/qml/pages/ConnectionManager.qml#L242)
- **Suggestion:** List all of them.

## F. Wrong in the manual: import, weather and other pages

### 29. Import on iOS

- [x] Done. Manual corrected, with a hint on the app "Files" for iOS. Tried in the iOS simulator, see "To try on the MacBook" at the top.
- **Manual:** [09-referenceWorkflow/01-share.rst:88](src/09-referenceWorkflow/01-share.rst#L88), [09-referenceWorkflow/01-share.rst:74](src/09-referenceWorkflow/01-share.rst#L74), [06-referencePages/09-routeAndWind.rst:32](src/06-referencePages/09-routeAndWind.rst#L32), [06-referencePages/15-mapsAndData.rst:111](src/06-referencePages/15-mapsAndData.rst#L111), [06-referencePages/16-waypointLibrary.rst:46](src/06-referencePages/16-waypointLibrary.rst#L46)
- **Says:** "A file dialog will open."
- **Actually:** On iOS, "Import…" only shows a hint to open the file from another app.
- **Code:** [FlightRouteEditor.qml:136](../enroute/src/qml/pages/FlightRouteEditor.qml#L136)
- **Suggestion:** Limit the section to Android, Linux and macOS, and describe the way through the app "Files" for iOS.

### 30. Shortened map links

- [x] Done. Manual corrected. The manual now says that links must contain coordinates.
- **Manual:** [09-referenceWorkflow/01-share.rst:188](src/09-referenceWorkflow/01-share.rst#L188), [09-referenceWorkflow/01-share.rst:191](src/09-referenceWorkflow/01-share.rst#L191), [09-referenceWorkflow/01-share.rst:33](src/09-referenceWorkflow/01-share.rst#L33)
- **Says:** "Shortened Google Map Link"
- **Actually:** The app no longer resolves shortened links; it needs coordinates in the link. 05-additionalSoftware/02-mapping.rst says so for Google Maps. Links from mapy.com work but are not listed.
- **Code:** [MapURL.cpp:27](../enroute/src/fileFormats/MapURL.cpp#L27), [FileExchange_Abstract.cpp:275](../enroute/src/platform/FileExchange_Abstract.cpp#L275)
- **Suggestion:** Delete "Shortened Google Map Link", add Mapy.com, and use another example than Google Maps in line 33.
- **Note:** For "Shortened WeGo Link", only links that contain coordinates still work. What the WeGo app sends today was not checked.

### 31. GPX missing from the format table

- [x] Done. Manual corrected.
- **Manual:** [09-referenceWorkflow/01-share.rst:177](src/09-referenceWorkflow/01-share.rst#L177)
- **Says:** "Waypoint Collections"
- **Actually:** GPX also works for waypoint collections. Line 120 of the same file says so.
- **Code:** [WaypointLibrary.cpp:189](../enroute/src/geomaps/WaypointLibrary.cpp#L189)
- **Suggestion:** Add a GPX row.

### 32. QNH in the weather page footer

- [x] Done. Manual corrected.
- **Manual:** [06-referencePages/12-weather.rst:56](src/06-referencePages/12-weather.rst#L56)
- **Says:** "together with the name of the station"
- **Actually:** The footer shows the ICAO code, for example "994 hPa in EDSB".
- **Code:** [WeatherDataProvider.cpp:514](../enroute/src/weather/WeatherDataProvider.cpp#L514)
- **Suggestion:** "together with the ICAO code of the station"

### 33. Title of the METAR dialog

- [x] Done. Manual corrected.
- **Manual:** [07-referenceDialogs/02-metar.rst:30](src/07-referenceDialogs/02-metar.rst#L30)
- **Says:** "Identifiers are shown only if the window is wide enough."
- **Actually:** The identifier always comes first. Long *names* are cut off.
- **Code:** [MetarTafDialog.qml:38](../enroute/src/qml/dialogs/MetarTafDialog.qml#L38)
- **Suggestion:** "Long names are truncated if the window is too narrow."

### 34. Map download at first start

- [x] Done. Manual corrected.
- **Manual:** [01-gettingStarted/02-installation.rst:64](src/01-gettingStarted/02-installation.rst#L64)
- **Says:** "the app will suggest downloading maps that are relevant for your current location"
- **Actually:** The app starts the download by itself if it knows your location, and only suggests additional maps.
- **Code:** [FirstRunDialog.qml:167](../enroute/src/qml/dialogs/FirstRunDialog.qml#L167)
- **Suggestion:** "…the app automatically downloads the maps for your current location and may suggest additional ones."

### 35. Chart folder on Linux

- [x] Done. Manual corrected. The Flathub path was checked on a Linux computer.
- **Manual:** [04-tutorialAdvanced/04-vac.rst:146](src/04-tutorialAdvanced/04-vac.rst#L146)
- **Says:** "~/.local/share/Akaflieg Freiburg/Enroute/VAC"
- **Actually:** The folder is `~/.local/share/Akaflieg Freiburg/enroute flight navigation/VAC`. The Flathub version uses a folder below `~/.var/app/de.akaflieg_freiburg.enroute/data`.
- **Code:** [main.cpp:110](../enroute/src/main.cpp#L110)
- **Suggestion:** Correct the path and add the Flathub one.
- **Note:** The Flathub path was reported by a checker and not re-checked.

### 36. Confirmation when exiting during flight

- [x] Done. Manual corrected.
- **Manual:** [09-referenceWorkflow/02-keyboardShortcuts.rst:39](src/09-referenceWorkflow/02-keyboardShortcuts.rst#L39)
- **Says:** "On Linux, the app asks for confirmation if you exit the app during flight."
- **Actually:** macOS asks too.
- **Code:** [main.qml:1299](../enroute/src/qml/main.qml#L1299)
- **Suggestion:** "On Linux and macOS, …"

### 37. Origin of reporting points

- [x] Done. Manual corrected.
- **Manual:** [11-appendix/02-dataSources.rst:32](src/11-appendix/02-dataSources.rst#L32)
- **Says:** "Reporting Points                  open flightmaps"
- **Actually:** They come from open flightmaps and openAIP; where both have a point, open flightmaps is used. The text on "Class 2" maps on the same page implies this.
- **Suggestion:** "open flightmaps, openAIP"
- **Note:** Source: generateWorldAviationMap.py in enrouteServer.

## G. Links

### 38. Links without https://

- [x] Done. Links corrected.
- **Manual:** [05-additionalSoftware/01-flightPlanning.rst:15](src/05-additionalSoftware/01-flightPlanning.rst#L15), [05-additionalSoftware/01-flightPlanning.rst:25](src/05-additionalSoftware/01-flightPlanning.rst#L25), [05-additionalSoftware/01-flightPlanning.rst:62](src/05-additionalSoftware/01-flightPlanning.rst#L62), [05-additionalSoftware/01-flightPlanning.rst:66](src/05-additionalSoftware/01-flightPlanning.rst#L66), [05-additionalSoftware/01-flightPlanning.rst:70](src/05-additionalSoftware/01-flightPlanning.rst#L70), [05-additionalSoftware/01-flightPlanning.rst:79](src/05-additionalSoftware/01-flightPlanning.rst#L79)
- **Actually:** Six links to autorouter and FL95 lack `https://`, so they point into the manual itself.
- **Suggestion:** Use `https://www.autorouter.aero` and `https://fl95.de`. Both work.

### 39. TripKit specification: not found

- [x] Done. Link corrected.
- **Manual:** [09-referenceWorkflow/01-share.rst:169](src/09-referenceWorkflow/01-share.rst#L169)
- **Actually:** The page returns 404.
- **Suggestion:** https://mpmediasoft.de/products/AIPBrowserDE/help/AIPBrowserDE-Trip-Kit-Spezifikation.html (works)

### 40. GDL90 specification: not found

- [x] Done. Link corrected.
- **Manual:** [10-referenceTechnology/01-trafficData.rst:43](src/10-referenceTechnology/01-trafficData.rst#L43)
- **Actually:** The page returns 404.
- **Suggestion:** https://www.faa.gov/sites/faa.gov/files/air_traffic/technology/adsb/archival/GDL90_Public_ICD_RevA.PDF (works)

### 41. FLARM specification: not found

- [x] Done. Link now leads to the FLARM download page, which always offers the current document (7.23 on 2026-12-20). The manual still cites 7.13.
- **Manual:** [10-referenceTechnology/01-trafficData.rst:39](src/10-referenceTechnology/01-trafficData.rst#L39)
- **Actually:** The page returns 404.
- **Suggestion:** https://www.flarm.com/wp-content/uploads/2024/04/FTD-012-Data-Port-Interface-Control-Document-ICD.pdf (works)
- **Note:** A checker reports that this document is at version 7.18; the manual cites 7.13.

### 42. PowerFLARM Core: not found

- [x] Done. Link removed.
- **Manual:** [02-senseAndAvoid/06-compatibility.rst:19](src/02-senseAndAvoid/06-compatibility.rst#L19)
- **Actually:** The page returns 404.
- **Suggestion:** No replacement found yet.

### 43. Naviair charts: not found

- [x] Done. Link corrected. The text fits the new page; a sentence tells users to choose GeoTIFF.
- **Manual:** [05-additionalSoftware/03-mapConversion.rst:32](src/05-additionalSoftware/03-mapConversion.rst#L32)
- **Actually:** The page returns 404.
- **Suggestion:** https://aim.naviair.dk/charts/ (works; not checked whether it offers the same charts)

### 44. Redirected links

- [x] Done. Links updated and compared with the text. AIR Connect: support page with its manuals. Rosetta: help page. MapTiler: the page fits, a sentence tells users which dataset to choose. The links for AT-1 and PowerFLARM Fusion were redirected too and are updated.
- **Manual:** [02-senseAndAvoid/06-compatibility.rst:20](src/02-senseAndAvoid/06-compatibility.rst#L20), [02-senseAndAvoid/06-compatibility.rst:31](src/02-senseAndAvoid/06-compatibility.rst#L31), [04-tutorialAdvanced/01-customMapsVector.rst:31](src/04-tutorialAdvanced/01-customMapsVector.rst#L31)
- **Actually:** AIR Connect, PilotAware Rosetta and the MapTiler planet download now lead to more general or different pages.
- **Suggestion:** Check whether the new pages still fit the text.

## H. Misleading or imprecise (minor)

### 45. Voice notification categories

- [x] Done. Note added.
- **Manual:** [06-referencePages/03-settings.rst:87](src/06-referencePages/03-settings.rst#L87)
- **Says:** "**Information • Navigation:** Information about your flight."
- **Actually:** The categories "Information • Navigation", "Warning • Navigation" and "Alert" can be selected, but the app never issues such notifications.
- **Code:** [Notification.h:50](../enroute/src/notification/Notification.h#L50)
- **Suggestion:** Say that these categories are reserved for future versions.

### 46. Names of the warning switches

- [x] Done. All four links and check boxes that hide a warning are now quoted.
- **Manual:** [06-referencePages/03-settings.rst:101](src/06-referencePages/03-settings.rst#L101)
- **Says:** "Do not ask again"
- **Actually:** The labels are "Always open external web sites, do not ask again", "Dismiss this warning." and "Hide performance warnings."
- **Code:** [PrivacyWarning.qml:79](../enroute/src/qml/dialogs/PrivacyWarning.qml#L79), [NotamListDialog.qml:149](../enroute/src/qml/dialogs/NotamListDialog.qml#L149), [METAR.cpp:410](../enroute/src/weather/METAR.cpp#L410)
- **Suggestion:** Quote the actual labels.

### 47. Meaning of "White" in the connection list

- [x] Done. Suggestion followed.
- **Manual:** [06-referencePages/04-settingsDataConnections.rst:31](src/06-referencePages/04-settingsDataConnections.rst#L31)
- **Says:** "has opened the connection, but is not receiving any data"
- **Actually:** No colour means neither heartbeat nor error. The connection may still be being established.
- **Code:** [ConnectionManager.qml:130](../enroute/src/qml/pages/ConnectionManager.qml#L130)
- **Suggestion:** "No color: The connection is being established, or it is open but no heartbeat has been received."

### 48. Download of the Flarmnet database

- [x] Done. Suggestion followed.
- **Manual:** [02-senseAndAvoid/01-whatToExpect.rst:44](src/02-senseAndAvoid/01-whatToExpect.rst#L44)
- **Says:** "once the app connects to a FLARM device and receives traffic information, the Flarmnet database will automatically be downloaded"
- **Actually:** No FLARM connection is needed. The app marks the database as outdated, so that it arrives with the next map update.
- **Code:** [FlarmnetDB.cpp:96](../enroute/src/traffic/FlarmnetDB.cpp#L96)
- **Suggestion:** "The Flarmnet database is downloaded and updated together with the maps."

### 49. Name of the USB device

- [x] Done. Says now that Android adds the connection automatically.
- **Manual:** [02-senseAndAvoid/05-setup-usb.rst:37](src/02-senseAndAvoid/05-setup-usb.rst#L37)
- **Says:** "You will need to know or guess the name of the USB device"
- **Actually:** On Android the connection is added automatically.
- **Code:** [PlatformAdaptor_Android.cpp:379](../enroute/src/platform/PlatformAdaptor_Android.cpp#L379)
- **Suggestion:** Limit the sentence to the other platforms.

### 50. "No collision avoidance algorithms"

- [x] Done. Sentence added. The section "Color Coding" of the Main Page now also has a table with the distances for OGN traffic.
- **Manual:** [02-senseAndAvoid/01-whatToExpect.rst:57](src/02-senseAndAvoid/01-whatToExpect.rst#L57)
- **Says:** "no collision avoidance algorithms"
- **Actually:** For OGN data, the app derives the alarm level, and so the colour, from distance and height difference itself.
- **Code:** [TrafficDataSource_Ogn.cpp:432](../enroute/src/traffic/TrafficDataSource_Ogn.cpp#L432)
- **Suggestion:** Add a sentence on the colours of OGN traffic.

### 51. Example for choosing the first list entry

- [x] Done. Suggestion followed.
- **Manual:** [08-referenceItems/02-lists.rst:18](src/08-referenceItems/02-lists.rst#L18)
- **Says:** "open the page "Weather," type "EDDS" and press Return."
- **Actually:** The filter field does not have the focus when the page opens.
- **Code:** [Weather.qml:40](../enroute/src/qml/pages/Weather.qml#L40)
- **Suggestion:** "…tap on the field "Filter by Name" (or press Ctrl+F), type…"

### 52. Table of pages with selection

- [x] Done. Restrictions added.
- **Manual:** [08-referenceItems/02-lists.rst:54](src/08-referenceItems/02-lists.rst#L54)
- **Says:** "Share or export, save, remove"
- **Actually:** "Save" exists on Android only. In the "VAC" tab, the only action is to uninstall.
- **Code:** [WaypointLibraryPage.qml:325](../enroute/src/qml/pages/WaypointLibraryPage.qml#L325), [DataManagerPage.qml:362](../enroute/src/qml/pages/DataManagerPage.qml#L362)
- **Suggestion:** Add the restrictions.

### 53. "Enter coordinates manually"

- [x] Done. Suggestion followed.
- **Manual:** [03-tutorialBasic/03-plan.rst:115](src/03-tutorialBasic/03-plan.rst#L115)
- **Says:** "enter coordinates manually"
- **Actually:** The link is hidden as soon as the user has typed something.
- **Code:** [FlightRouteEditor.qml:1088](../enroute/src/qml/pages/FlightRouteEditor.qml#L1088)
- **Suggestion:** "…clear the text field and use the link…"

### 54. "Add to waypoint library"

- [x] Done. Suggestion followed.
- **Manual:** [06-referencePages/09-routeAndWind.rst:110](src/06-referencePages/09-routeAndWind.rst#L110)
- **Says:** "user-defined waypoints that are not yet contained in the library"
- **Actually:** Not available if *any* library waypoint lies within 2 km.
- **Code:** [FlightRouteEditor.qml:747](../enroute/src/qml/pages/FlightRouteEditor.qml#L747), [Waypoint.cpp:288](../enroute/src/geomaps/Waypoint.cpp#L288)
- **Suggestion:** "…that are at least 2 km away from every waypoint in the library."

### 55. NOTAM list

- [x] Done. Suggestion followed.
- **Manual:** [07-referenceDialogs/05-notam.rst:19](src/07-referenceDialogs/05-notam.rst#L19)
- **Says:** "It contains only NOTAMs that are centered within 20 nm of the point and that cover the point."
- **Actually:** NOTAMs that are not marked for VFR traffic are left out as well.
- **Code:** [NOTAMList.cpp:61](../enroute/src/notam/NOTAMList.cpp#L61)
- **Suggestion:** "It contains only NOTAMs for VFR traffic that…"

### 56. Hiding performance warnings

- [x] Done. The two steps are described.
- **Manual:** [07-referenceDialogs/02-metar.rst:111](src/07-referenceDialogs/02-metar.rst#L111)
- **Says:** "The text contains hyperlinks that can be used to hide the explanatory text, or hide all performance warnings altogether."
- **Actually:** Only one link is shown at a time. The second one appears after the explanation has been hidden.
- **Code:** [METAR.cpp:397](../enroute/src/weather/METAR.cpp#L397)
- **Suggestion:** Describe the two steps.

### 57. Area of the weather stations

- [x] Done. The app rounds the area up to whole degrees, so the text says "about 60 nm or more". The 500 nm limit is mentioned.
- **Manual:** [03-tutorialBasic/02-weather.rst:28](src/03-tutorialBasic/02-weather.rst#L28)
- **Says:** "within 85 nm around your current position or your intended flight route"
- **Actually:** The app requests a box that extends 60 nm in each direction, so about 85 nm at the corners. The route is ignored if the box becomes larger than 500 nm.
- **Code:** [WeatherDataProvider.cpp:538](../enroute/src/weather/WeatherDataProvider.cpp#L538)
- **Suggestion:** "…in an area extending about 60 nm around…"

### 58. Manual weather update

- [x] Done. Sentence added.
- **Manual:** [06-referencePages/12-weather.rst:48](src/06-referencePages/12-weather.rst#L48)
- **Says:** "To request an update manually"
- **Actually:** Data less than five minutes old is not requested again, so pulling the list down may do nothing.
- **Code:** [WeatherDataProvider.cpp:576](../enroute/src/weather/WeatherDataProvider.cpp#L576)
- **Suggestion:** Add a sentence.

### 59. Reading the manual on a computer

- [x] Done. Sentence added.
- **Manual:** [06-referencePages/01-mainPage.rst:167](src/06-referencePages/01-mainPage.rst#L167)
- **Says:** "Read this manual, or download it"
- **Actually:** On Linux and macOS, the manual opens in the web browser.
- **Code:** [main.qml:60](../enroute/src/qml/main.qml#L60)
- **Suggestion:** Mention the difference.

### 60. Autopan in flight

- [x] Done. Sentence added.
- **Manual:** [06-referencePages/01-mainPage.rst:34](src/06-referencePages/01-mainPage.rst#L34)
- **Says:** "the position of your aircraft is near the center of the map display"
- **Actually:** In flight, the aircraft is shown off the centre, to show more of the area ahead.
- **Code:** [MFM.qml:444](../enroute/src/qml/items/MFM.qml#L444)
- **Suggestion:** Add a sentence.

### 61. Third bearing mode

- [x] Done. Third mode added, with the way back (button with the north arrow). Rotating with two fingers or with Ctrl and the mouse wheel is now listed under "Gesture Controls".
- **Manual:** [06-referencePages/01-mainPage.rst:29](src/06-referencePages/01-mainPage.rst#L29)
- **Says:** "The moving map can operate in two "bearing modes"."
- **Actually:** There is a third mode, "User Defined Direction Up", entered by rotating the map.
- **Code:** [MFM.qml:43](../enroute/src/qml/items/MFM.qml#L43)
- **Suggestion:** Add it, and say how to return.

### 62. Height band of the side view

- [x] Done. The limit of 100 ft below the terrain is mentioned.
- **Manual:** [06-referencePages/01-mainPage.rst:524](src/06-referencePages/01-mainPage.rst#L524)
- **Says:** "a height band of 6,000 ft are visible"
- **Actually:** The band reaches 3,000 ft up and down, but not more than 100 ft below the lowest visible terrain. Near the ground it is much smaller.
- **Code:** [SideviewQuickItem.cpp:270](../enroute/src/ui/SideviewQuickItem.cpp#L270)
- **Suggestion:** Mention the lower limit.

### 63. Course column of the route bar

- [x] Done. Item added.
- **Manual:** [06-referencePages/01-mainPage.rst:54](src/06-referencePages/01-mainPage.rst#L54)
- **Says:** "only shown for course to next waypoint"
- **Actually:** The column is also hidden on narrow displays.
- **Code:** [RemainingRouteBar.qml:45](../enroute/src/qml/items/RemainingRouteBar.qml#L45)
- **Suggestion:** Mention this.

### 64. Position of the copyright notice

- [x] Done. Position corrected.
- **Manual:** [06-referencePages/01-mainPage.rst:208](src/06-referencePages/01-mainPage.rst#L208)
- **Says:** "At the very bottom of the screen, there is a copyright notice."
- **Actually:** It is at the bottom right of the map, above the Navigation Bar.
- **Code:** [MFM.qml:747](../enroute/src/qml/items/MFM.qml#L747)
- **Suggestion:** Correct the position.

### 65. "Share Info" on a computer

- [x] Done. Sentence added.
- **Manual:** [06-referencePages/08-about.rst:15](src/06-referencePages/08-about.rst#L15)
- **Says:** "share the information with other apps, such as your e-mail program"
- **Actually:** On Linux and macOS the button saves a text file.
- **Code:** [FileExchange_Linux.cpp:53](../enroute/src/platform/FileExchange_Linux.cpp#L53)
- **Suggestion:** Add this.

### 66. Source of the satnav position

- [x] Done. Both fields corrected.
- **Manual:** [06-referencePages/05-infoSatNav.rst:21](src/06-referencePages/05-infoSatNav.rst#L21), [06-referencePages/05-infoSatNav.rst:27](src/06-referencePages/05-infoSatNav.rst#L27)
- **Says:** "This field shows the position reported by the satellite navigation system."
- **Actually:** The page shows the position that the app uses. It can also come from the traffic receiver.
- **Code:** [PositionProvider.cpp:262](../enroute/src/positioning/PositionProvider.cpp#L262)
- **Suggestion:** "…the position that the app currently uses…"

### 67. True altitude on the traffic receiver page

- [x] Done. Condition corrected.
- **Manual:** [06-referencePages/06-infoTraffic.rst:44](src/06-referencePages/06-infoTraffic.rst#L44)
- **Says:** "Otherwise, this field is invisible."
- **Actually:** The field is visible whenever the receiver reports a position, and shows "-" if there is no altitude.
- **Code:** [TrafficReceiver.qml:417](../enroute/src/qml/pages/TrafficReceiver.qml#L417)
- **Suggestion:** Correct the condition.

### 68. Gliding ratio "E"

- [x] Done. Both exceptions added.
- **Manual:** [08-referenceItems/01-directionItem.rst:17](src/08-referenceItems/01-directionItem.rst#L17)
- **Says:** "Gliding ratio required to reach the geographic point"
- **Actually:** The value is left out within 1 km of the point, or if an altitude is unknown.
- **Code:** [Aircraft.cpp:136](../enroute/src/navigation/Aircraft.cpp#L136)
- **Suggestion:** Mention this.

## I. Not checked

- [ ] **Version number:** [06-import.rst:73](src/07-referenceDialogs/06-import.rst#L73) refers to "Version 3.5.17 and earlier". The app sources still say 3.5.17, so this is right only if the next release has a higher number. (The note about the gallon fix in version 4.0.0 was removed from 02-aircraft.rst.)
- [ ] **Other apps and hardware:** most claims about SkyEcho, pingUSB, Stratux, PowerFLARM, SafeSky, CCAS, flight simulators, autorouter, FL95, QGIS and the map apps.
- [ ] **Flight category limits** in 07-referenceDialogs/02-metar.rst: the app takes the category from the weather server and has no limits of its own.
- [ ] **Opening files from other Android apps:** GeoTIFF and TripKit files may not be offered to the app everywhere. This needs a test on a device.
- [ ] **Screenshots:** only some were compared with the text.
- [ ] **License texts** and the French, Italian, Polish and Spanish privacy texts were not read.

## Checked and correct

The list of 84 map regions with their classes, the list of raster charts, the METAR colours, the network ports,
the export formats and the other keyboard shortcuts match the app and the map server.
