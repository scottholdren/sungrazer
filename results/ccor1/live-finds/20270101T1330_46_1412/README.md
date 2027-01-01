# CCOR-1 candidate 20270101T1330_46_1412

**10 frames, 2027-01-01 13:30 to 16:00 UTC, peak 17 sigma, brightening.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 14:15 UTC.
- Motion (-3.1, +1.4) px per 15-min frame, 3.4 px/frame.
- Last position 1079 px from the Sun at position angle -155 deg, heading 179 deg off the Sun direction (Kreutz comets in CCOR-1 arrive from the lower right, position angle -10 to -45 deg, and head within ~20 deg of the Sun).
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
| 2027-01-01 | 1330 | 46 | 1412 | 7.0 |  |
| 2027-01-01 | 1345 | 50 | 1410 | 7.2 |  |
| 2027-01-01 | 1400 | 54 | 1408 | 7.1 | following |
| 2027-01-01 | 1415 | 38 | 1352 | 16.9 | ALERT |
| 2027-01-01 | 1445 | 14 | 1420 | 7.6 |  |
| 2027-01-01 | 1500 | 14 | 1418 | 10.5 |  |
| 2027-01-01 | 1515 | 20 | 1416 | 9.3 |  |
| 2027-01-01 | 1530 | 20 | 1414 | 10.1 |  |
| 2027-01-01 | 1545 | 26 | 1412 | 9.7 |  |
| 2027-01-01 | 1600 | 28 | 1410 | 10.2 |  |

Form layout (HHMM x y):

```
1330 46 1412
1345 50 1410
1400 54 1408
1415 38 1352
1445 14 1420
1500 14 1418
1515 20 1416
1530 20 1414
1545 26 1412
1600 28 1410
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20270101T123025 | 3.6 | 17.1 |  |
| 20270101T124525 | 2.6 | 20.1 |  |
| 20270101T130025 | 3.4 | 25.7 |  |
| 20270101T131525 | 5.0 | 26.6 |  |
| 20270101T133025 | 4.6 | 28.1 | hit |
| 20270101T134525 | 3.3 | 27.8 | hit |
| 20270101T140025 | 3.4 | 27.9 | hit |
| 20270101T141525 | 2.9 | 12.4 | hit |
| 20270101T143025 | 2.9 | 28.0 |  |
| 20270101T144525 | 14.4 | 19.6 | hit |
| 20270101T150025 | 21.1 | 15.6 | hit |
| 20270101T151525 | 19.5 | 8.4 | hit |
| 20270101T153025 | 18.4 | 9.8 | hit |
| 20270101T154525 | 20.3 | 11.8 | hit |
| 20270101T160025 | 19.7 | 15.3 | hit |

*Written 2027-01-01 16:34 UTC.*
