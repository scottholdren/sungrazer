# CCOR-2 candidate 20261211T2100_1282_1886

**8 frames, 2026-12-11 21:00 to 23:00 UTC, peak 11 sigma, steady.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 23:00 UTC.
- Motion (-0.9, +0.6) px per 15-min frame, 1.1 px/frame.
- Last position 937 px from the Sun at position angle -73 deg, heading 107 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
- No CCOR-1 or CCOR-2 report matches it on the Sungrazer site.

## Movie

A fixed patch of sky at 2x the camera's resolution: significance maps (stars and corona modelled out), the last 8 maps added along the fitted motion, black below 2.5 sigma. The circle sits on the object's measured positions: yellow on a frame with a measured hit, dim and dashed where it is only carried along the path (before the first hit, across a gap, after the last). A real object crosses the patch inside the circle; noise does not travel.

![movie](movie.gif)

## Full field

The object's quadrant from just outside the occulter out to the field edge, up to the newest hit: each frame minus the median of the previous 24 hours (the static corona and glare cancel; streamers show bright where they have moved to and dark where they were; stars stay), no stacking, no smoothing, on one linear scale with zero near black, so the noise shows as grain that thickens toward the Sun. The circle is the same marker as above (yellow on a frame with a measured hit, dim and dashed otherwise), and the movie runs two hours past the last one. This GIF is every frame at half resolution; the dashboard plays them at the camera's resolution. A faint object is easier to judge in the stacked patch above.

![full field](field.gif)

## Contact sheet

Top: raw frame. Middle: significance map of that frame. Bottom: the detector's view, the last 8 maps stacked along the motion. Ticks mark the predicted position; a comet is a steady dot on the ticks.

![contact sheet](sheet.png)

![stacked cutout around the newest hit](thumb.png)

## Positions

2048x1920 full-resolution frame, origin upper left, x right, y down, 0-based (the Sungrazer 'Upper Left' convention). They are the centre of the stacked detection predicted from the fitted motion, good to about a pixel, not per-frame centroids; hunters' measurements tend to fall ~1 px right and up of these.

The last column is what the track became here on that frame: spark (two bright hits, before it is a track), following (third hit), then each of the dashboard's tiers the first time it stood higher than before (steady, watch, ALERT). The owner's tags carry their clock time and sit on the newest frame that had reached us when they were given; the rest are frame times, and a frame reaches us 15 to 25 minutes after it is taken.

| date | HHMM | x | y | sigma | our status |
|---|---|---|---|---|---|
| 2026-12-11 | 2100 | 1282 | 1886 | 8.5 |  |
| 2026-12-11 | 2115 | 1284 | 1884 | 7.6 |  |
| 2026-12-11 | 2130 | 1280 | 1876 | 9.7 | following |
| 2026-12-11 | 2200 | 1274 | 1870 | 7.4 |  |
| 2026-12-11 | 2215 | 1280 | 1894 | 9.7 |  |
| 2026-12-11 | 2230 | 1278 | 1890 | 11.2 | watch |
| 2026-12-11 | 2245 | 1276 | 1888 | 10.4 |  |
| 2026-12-11 | 2300 | 1276 | 1882 | 10.2 | ALERT |

Form layout (HHMM x y):

```
2100 1282 1886
2115 1284 1884
2130 1280 1876
2200 1274 1870
2215 1280 1894
2230 1278 1890
2245 1276 1888
2300 1276 1882
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261211T200014 | 4.2 | 5.8 |  |
| 20261211T203014 | 3.5 | 6.0 |  |
| 20261211T204514 | 4.4 | 5.6 |  |
| 20261211T210014 | 6.0 | 5.8 | hit |
| 20261211T211514 | 5.7 | 6.4 | hit |
| 20261211T213014 | 6.2 | 7.4 | hit |
| 20261211T220014 | 5.2 | 6.2 | hit |
| 20261211T221514 | 5.7 | 6.7 | hit |
| 20261211T223014 | 7.0 | 6.7 | hit |
| 20261211T224514 | 7.7 | 6.7 | hit |
| 20261211T230014 | 9.8 | 6.3 | hit |
| 20261211T231514 | 7.5 | 5.9 |  |

*Written 2026-12-11 23:33 UTC.*
