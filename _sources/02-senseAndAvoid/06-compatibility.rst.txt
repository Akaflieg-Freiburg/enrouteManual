Compatibility List
##################

**Enroute Flight Navigation** should work with all modern, standard-compliant
traffic receivers that offer Wi-Fi, Bluetooth Classic or Bluetooth Low Energy
connectivity.  If you have experience with a device not listed here, then please
let us know!


Wi-Fi Devices
-------------

The author has tested the following receivers.

- `AT-1 AIR Traffic <https://www.air-avionics.com/traffic-avoidance/>`_ by `Air
  Avionics <https://www.air-avionics.com/>`__.
- `PowerFLARM Fusion <https://www.flarm.com/en/general-aviation/powerflarm-fusion/>`_ by
  `FLARM Technology Ltd <https://flarm.com/>`_, in Wi-Fi mode.
- `Stratux devices <https://stratux.com/>`_


Users reported success with the following traffic receiver hardware.

- Classic FLARM and the `ICFly Connect <https://in-circuit.de/shop/icfly-connect>`_
  Wi-Fi adapter, set to IP 192.168.1.1 and TCP Port 2000.
- `SkyEcho2 <https://uavionix.com/products/skyecho/>`_ -- but see the Sections
  :ref:`skyEcho` and :ref:`gdl90problems`
- `PilotAware Rosetta <https://www.pilotaware.com/help/rosetta>`_
- `pingUSB <https://uavionix.com/products/pingusb>`_ -- but see the Sections
  :ref:`pingUSB` and :ref:`gdl90problems`


Bluetooth Devices
-----------------

The author has tested the following receivers.

- `PowerFLARM Fusion <https://www.flarm.com/en/general-aviation/powerflarm-fusion/>`_ by
  `FLARM Technology Ltd <https://flarm.com/>`_, in Bluetooth mode.
- Classic FLARM and `XCVario <https://xcvario.de/>`_.
- Classic FLARM and `SH-B23A(SH-B30) Bluetooth 2.0 to RS232 Serial Adapter
  <https://www.deshide.com/product-details.html?pid=369175&_t=1668647863>`_ by
  DSD TECH.


Users reported success with the following traffic receiver hardware.

- Classic FLARM and HC-06 Bluetooth Adapter.


Bluetooth LE Devices
--------------------

Users reported success with the following traffic receiver hardware.

- SoftRF `Badge Edition <https://github.com/lyusupov/SoftRF/wiki/Badge-Edition>`_.


Unsupported Devices
-------------------

**Enroute Flight Navigation** does not support traffic receivers that require a
password or PIN code in addition to the Wi-Fi password.  This applies to the
following hardware.

- `AIR Connect <https://www.air-avionics.com/customer-support/>`_ Wi-Fi adapter by
  `Air Avionics <https://www.air-avionics.com/>`__, for instance in combination
  with PowerFLARM Core, if the adapter requires a PIN code.
