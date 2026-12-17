# CCOR-2 candidate 20261217T1015_812_1506

**9 frames, 2026-12-17 10:15 to 12:30 UTC, peak 12 sigma, steady.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 12:00 UTC.
- Motion (-0.0, -4.7) px per 15-min frame, 4.7 px/frame.
- Last position 515 px from the Sun at position angle -112 deg, heading 22 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
- Matches Zesheng Yang's CCOR-2 report `report_zy_20261217091925` (posted 2026-12-17T14:19+00:00; our alert came 2.0 h before it; we were following it 3.2 h before the post).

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
| 2026-12-17 | 1015 | 812 | 1506 | 8.7 |  |
| 2026-12-17 | 1030 | 812 | 1500 | 10.0 | spark |
| 2026-12-17 | 1045 | 812 | 1496 | 10.2 | following |
| 2026-12-17 | 1100 | 812 | 1492 | 11.9 |  |
| 2026-12-17 | 1115 | 812 | 1486 | 10.2 | watch |
| 2026-12-17 | 1130 | 812 | 1484 | 9.7 |  |
| 2026-12-17 | 1145 | 812 | 1478 | 9.4 |  |
| 2026-12-17 | 1200 | 812 | 1474 | 8.1 | ALERT |
| 2026-12-17 | 1230 | 812 | 1462 | 8.6 |  |

Form layout (HHMM x y):

```
1015 812 1506
1030 812 1500
1045 812 1496
1100 812 1492
1115 812 1486
1130 812 1484
1145 812 1478
1200 812 1474
1230 812 1462
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261217T091514 | 7.7 | 6.9 |  |
| 20261217T093014 | 8.0 | 6.8 |  |
| 20261217T094514 | 7.9 | 6.7 |  |
| 20261217T100014 | 9.4 | 6.5 |  |
| 20261217T101514 | 9.0 | 6.5 | hit |
| 20261217T103014 | 10.0 | 6.1 | hit |
| 20261217T104514 | 10.5 | 6.1 | hit |
| 20261217T110014 | 11.8 | 6.0 | hit |
| 20261217T111514 | 11.7 | 5.9 | hit |
| 20261217T113014 | 12.4 | 5.8 | hit |
| 20261217T114514 | 11.6 | 5.7 | hit |
| 20261217T120014 | 11.9 | 5.6 | hit |
| 20261217T121514 | 11.8 | 5.3 |  |
| 20261217T123014 | 11.0 | 5.4 | hit |
| 20261217T124514 | 9.5 | 5.3 |  |
| 20261217T130014 | 8.6 | 5.4 |  |
| 20261217T131514 | 7.6 | 5.4 |  |
| 20261217T133014 | 6.7 | 5.4 |  |
| 20261217T134514 | 7.7 | 6.0 |  |
| 20261217T140014 | 8.1 | 6.7 |  |
| 20261217T141514 | 8.2 | 6.8 |  |
| 20261217T143014 | 11.6 | 6.9 |  |

*Written 2026-12-17 15:15 UTC.*
