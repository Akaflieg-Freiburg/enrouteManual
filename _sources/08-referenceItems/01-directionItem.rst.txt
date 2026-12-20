.. _directionItem:

Direction Summary
=================

The user interface of **Enroute Flight Navigation** contains numerous items that
present information about specific geographic points. Examples of geographic
points include waypoints in your flight route or METAR/TAF stations.  If
positioning data is available, every item prominently displays a brief direction
summary with the following data.

- **DIST:** Distance from your current position to the geographic point, shown
  in the unit of measurement set in your aircraft preferences.

- **QUJ:** True track from your current position to the geographic point.

- **E:** Gliding ratio required to reach the geographic point from your current
  position by straight flight, arriving at 300 m AGL. If the gliding ratio is
  negative or extremely high, the symbol '∞' is shown. The value is left out if
  you are within 1 km of the geographic point, or if your altitude or the
  elevation of the point is unknown.

.. warning::

  The gliding ratio is computed without regard for terrain. There might be a
  mountain in your way!
