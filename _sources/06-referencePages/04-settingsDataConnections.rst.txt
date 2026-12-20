.. _SettingsDataConnections Page:
.. _SettingsDataConnectionsPage:

Settings: Data Connections
==========================

This page lists all data connections that **Enroute Flight Navigation** uses to
communicate with traffic data receivers.  It shows the status of each
connection and allows adding/removing connections to Bluetooth devices that
cannot be automatically configured.  The page also allows configuring additional
data connections through a variety of communication channels.


User Interface
--------------

Connection List
^^^^^^^^^^^^^^^

The body of the page displays a list of configured connections. The list entries
are colored as follows.

Green
  **Enroute Flight Navigation** has successfully opened the connection
  and is receiving heartbeat signals from a traffic data receiver via that
  connection.

Red
  **Enroute Flight Navigation** failed to open the connection.

No color
  The connection is being established, or it is open but no heartbeat signal has
  been received.

Tap on a connection to obtain more detailed information, check the data flow, or
set connection parameters for serial port connections. The tap opens the
"Connection Info" dialog, which is described in the section
:ref:`connectionInfoDialog`.

We recommend removing data connections that you will no longer use.  In order
to remove a data connection, locate the data connection in the list, tap on the
three-dot menu and choose the menu item "Remove".  Note that default data
connections cannot be removed.


Page Footer
^^^^^^^^^^^

The footer of the page contains two buttons.

- The button "Reconnect" resets all configured connections and starts a new
  connection process for each. This can be useful in settings where a connection
  failed and where you do not want to wait until the next reconnection attempt
  starts automatically.

  This button is visible only when no connection is alive.

- If **Enroute Flight Navigation** cannot detect your traffic data receiver
  automatically, use the button "New Connection" to configure a connection. The
  remainder of the present manual section explains how this is done.


Configure New Data Connections
------------------------------

In a typical setup, where traffic data receivers broadcast information via one
of the standard Wi-Fi channels, the default data connections allow **Enroute
Flight Navigation** to automatically detect (and connect to) all customary
devices.  In that case, no user interaction is ever required.  There are however
settings where **Enroute Flight Navigation** cannot detect your traffic data
receiver automatically.  Depending on the communication channel, the following
subsections describe how to configure a new data connection in that case.


Network/TCP (via Wi-Fi or LAN)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Transmission Control Protocol (TCP) is one of the main protocols of the
internet.  Traffic data receivers based on FLARM typically use TCP to transmit
traffic data via Wi-Fi and LAN networks.  To configure a TCP connection, you
need the following data.

- The internet address of the traffic data receiver in its network. This is
  typically a string of the form "192.168.1.1".

- The port number. This is a number between 0 and 65535, but most FLARM based
  devices use port 2000.

.. note:: To simplify the setup process, **Enroute Flight Navigation** includes a number
    of predefined TCP connections.  These suffice to connect to any traffic data
    receiver that we have seen.  Manual configuration of TCP connections should
    never be necessary.  If you are aware of hardware that uses an internet
    address/port combination not covered by the predefined connections, then please
    open the main menu and use the entry "Bug Report" to let us know.

.. note:: Traffic data receivers that require a password in addition to the Wi-Fi
    password are not supported on iPhone and iPad devices.

To configure a new TCP data connection, proceed as follows.

- Read the manual of your traffic data receiver to find out what internet
  address and port number it uses.

- Start the traffic data receiver.

- Connect to the Wi-Fi or LAN network of your traffic data receiver.

- Open **Enroute Flight Navigation** on your phone, navigate to this page and
  tap on "New Connection" at the bottom of the page and choose "Network/TCP"
  from the menu.  A dialog will open.

- Enter the IP address and port number used by your traffic data receiver. While
  all devices that we have seen use IPv4 addresses of the form "192.168.1.1",
  IPv6 addresses and internet host names are also supported.  Tap on "OK".  A
  new data connection has been configured.

- **Enroute Flight Navigation** will try to connect to your traffic data
  receiver. Check the connectivity status by looking at the relevant entry in
  the list of data connections.

In the future, **Enroute Flight Navigation** will automatically detect and
connect to your traffic receiver a few minutes after it becomes visible on Wi-Fi
or LAN.


Network/UDP (via Wi-Fi or LAN)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The User Datagram Protocol (UDP) is one of the main protocols of the internet.
Flight simulators and traffic data receivers based on Garmin hardware typically
use UDP to transmit traffic data via Wi-Fi and LAN networks.  To configure a UDP
connection, you need the following data.

- The port number. This is a number between 0 and 65535, but most devices use
  ports 4000 or 49002.

.. note:: To simplify the setup process, **Enroute Flight Navigation** includes
    a number of predefined UDP connections.  These suffice to connect to any
    traffic data receiver that we have seen.  Manual configuration of UDP
    connections should never be necessary.  If you are aware of hardware that
    uses a port not covered by the predefined connections, then please open the
    main menu and use the entry "Bug Report" to let us know.

To configure a new UDP data connection, proceed as follows.

- Read the manual of your traffic data receiver to find out what port number it
  uses.

- Start the traffic data receiver.

- Connect to the Wi-Fi or LAN network of your traffic data receiver.

- Open **Enroute Flight Navigation** on your phone, navigate to this page and
  tap on "New Connection" at the bottom of the page and choose "Network/UDP"
  from the menu.  A dialog will open.

- Enter the port number used by your traffic data receiver.  Tap on "OK".  A new
  data connection has been configured.

- **Enroute Flight Navigation** will try to connect to your traffic data
  receiver. Check the connectivity status by looking at the relevant entry in
  the list of data connections.

In the future, **Enroute Flight Navigation** will automatically detect and
connect to your traffic receiver a few minutes after it becomes visible on Wi-Fi
or LAN.


Bluetooth
^^^^^^^^^

**Enroute Flight Navigation** is able to communicate with your traffic data
receiver via the "Bluetooth Classic" or "Bluetooth Low Energy" radio standard.

.. note:: Due to limitations of the iOS platform, Bluetooth is not
    supported on iPhone and iPad devices.

To avoid any ambiguity, this manual refers to the device running **Enroute
Flight Navigation** as the "phone", and to your Bluetooth-enabled traffic data
receiver as the "Bluetooth Device".  To configure a new data connection between
your phone and the Bluetooth device, proceed as follows.

- Ensure that your Bluetooth device is switched on and in "discoverable" mode.

- Note that Bluetooth devices support only one data connection.  The following
  steps will fail if another phone is trying to connect to your Bluetooth
  device. Ensure that there are no other phones around that could interfere with
  your phone.  Keep in mind that other phones might be in someone else's bag,
  stowed away in a nearby car, or in the office building next door.

- Ensure that Bluetooth is switched "on" in your phone.

- Depending on the precise version of your operating system, you may need to
  pair your phone with the Bluetooth device.  Pairing never hurts, so we
  recommend pairing if possible.  Note that some Bluetooth devices cannot be
  paired.

- Open **Enroute Flight Navigation** on your phone, navigate to this page, tap
  on "New Connection" at the bottom of the page and choose "Bluetooth" from the
  menu.  A device discovery dialog will open.

- The device discovery dialog shows a list of all nearby Bluetooth devices.
  Please wait for a few minutes until all devices have been discovered.  If
  necessary, tap on the button "Scan for Devices" to re-start the device
  discovery process.

- Choose the relevant Bluetooth device from the list. A data connection to your
  Bluetooth device has now been configured.

- **Enroute Flight Navigation** will try to connect to your Bluetooth device.
  Check the connectivity status by looking at the relevant entry in the list of
  data connections.

In the future, **Enroute Flight Navigation** will automatically detect and
connect to your traffic receiver a few minutes after it becomes visible on
Bluetooth radio.


Serial Port or USB
^^^^^^^^^^^^^^^^^^

**Enroute Flight Navigation** is able to communicate with your traffic data
receiver via the serial port. This includes serial port devices connected via
USB.

.. note:: Due to limitations of the iOS platform, neither serial port nor USB
    communication is supported on iPhone and iPad devices.


USB Connections on Android
..........................

USB communication on Android is particularly easy to set up, as Android
automatically recognizes USB serial port devices.  To configure a new data
connection between your phone and the USB device, proceed as follows.

- Ensure that your traffic data receiver is switched on.

- As soon as you connect the USB cable to your Android device, Android will show a
  dialog asking whether you want to allow **Enroute Flight Navigation** to
  access the USB device.  Choose "Always" to grant permanent access.

- **Enroute Flight Navigation** will start and immediately connect to your
  traffic data receiver.  Check the connectivity status by looking at the
  relevant entry in the list of data connections.

- New connections use a baud rate of 9600, one stop bit and no flow control.  If
  your traffic data receiver uses other settings, tap on the new entry in the
  list of data connections and change the settings in the dialog "Connection
  Info", as described in the section :ref:`connectionInfoDialog`.

In the future, **Enroute Flight Navigation** will automatically detect and
connect to your traffic receiver a few seconds after it is connected to your
device.


Other Serial Port Connections
.............................

If you are not using Android, or if your serial port device is not connected via USB,
you need to configure the serial port connection manually.  To configure a new
data connection between your phone and the serial port device, proceed as follows.

- Ensure that your traffic data receiver is switched on and connected to the
  serial port or USB input of your device.

- Open **Enroute Flight Navigation** on your device, navigate to this page, tap
  on "New Connection" at the bottom of the page and choose "Serial Port or USB"
  from the menu.  A device discovery dialog will open.

- The device discovery dialog shows a list of all nearby serial ports in your
  device.  If necessary, tap on the button "Scan for Devices" to re-start the
  device discovery process.

- Choose the relevant serial port from the list. A data connection to that
  serial port has now been configured.  New connections use a baud rate of 9600,
  one stop bit and no flow control.

- If your traffic data receiver uses other settings, tap on the new entry in the
  list of data connections and change the settings in the dialog "Connection
  Info", as described in the section :ref:`connectionInfoDialog`.

- **Enroute Flight Navigation** will try to connect to your traffic data
  receiver via the serial port.  Check the connectivity status by looking at the
  relevant entry in the list of data connections.

In the future, **Enroute Flight Navigation** will automatically detect and
connect to your traffic receiver a few minutes after it is connected to your
device.


Open Glider Network Connection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The `Open Glider Network <https://wiki.glidernet.org/about>`__ is a network of
ground stations and internet servers operated by volunteers. It collects FLARM
and ADS-B data and distributes this data in real time via an internet service.

Starting with version 2.34.0, **Enroute Flight Navigation** is able to display
traffic data from the Open Glider Network in its moving map. To configure a data
connection to the Open Glider Network, proceed as follows.

- Open **Enroute Flight Navigation** on your phone, navigate to this page and
  tap on "New Connection" at the bottom of the page and choose "Open
  Glider Network" from the menu.

- **Enroute Flight Navigation** will show two warning dialogs, pointing to
  technical restrictions of internet services in flight, aviation safety
  concerns, and consequences for data privacy. Read these texts with care and
  click on "OK" only if you understand the implications.

In the future, **Enroute Flight Navigation** will automatically connect to the
"Open Glider Network".  For reasons of flight safety, **Enroute Flight
Navigation** will always prefer connections to proper traffic data receivers and
will switch connections as soon as a data receiver becomes available.
