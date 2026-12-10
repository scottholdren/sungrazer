# CCOR-2 candidate 20261210T1030_1510_1602

**10 frames, 2026-12-10 10:30 to 12:45 UTC, peak 10 sigma, steady.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 12:45 UTC.
- Motion (-1.9, -1.6) px per 15-min frame, 2.5 px/frame.
- Last position 779 px from the Sun at position angle -51 deg, heading 11 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-10 | 1030 | 1510 | 1602 | 7.7 |  |
| 2026-12-10 | 1045 | 1508 | 1600 | 7.9 |  |
| 2026-12-10 | 1100 | 1506 | 1598 | 7.9 | following |
| 2026-12-10 | 1115 | 1498 | 1592 | 8.9 |  |
| 2026-12-10 | 1130 | 1504 | 1596 | 8.1 | steady |
| 2026-12-10 | 1145 | 1492 | 1586 | 9.0 |  |
| 2026-12-10 | 1200 | 1486 | 1582 | 10.0 | watch |
| 2026-12-10 | 1215 | 1496 | 1590 | 10.2 |  |
| 2026-12-10 | 1230 | 1496 | 1590 | 9.9 |  |
| 2026-12-10 | 1245 | 1496 | 1590 | 9.1 | ALERT |

Form layout (HHMM x y):

```
1030 1510 1602
1045 1508 1600
1100 1506 1598
1115 1498 1592
1130 1504 1596
1145 1492 1586
1200 1486 1582
1215 1496 1590
1230 1496 1590
1245 1496 1590
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261210T094514 | 7.6 | 8.7 |  |
| 20261210T100014 | 6.5 | 8.2 |  |
| 20261210T101514 | 5.1 | 7.4 |  |
| 20261210T103014 | 6.0 | 7.1 | hit |
| 20261210T104514 | 6.4 | 6.8 | hit |
| 20261210T110014 | 6.4 | 6.8 | hit |
| 20261210T111514 | 6.3 | 6.4 | hit |
| 20261210T113014 | 8.2 | 7.2 | hit |
| 20261210T114514 | 10.2 | 7.8 | hit |
| 20261210T120014 | 10.6 | 8.0 | hit |
| 20261210T121514 | 11.9 | 9.8 | hit |
| 20261210T123014 | 13.0 | 10.3 | hit |
| 20261210T124514 | 13.1 | 10.2 | hit |

*Written 2026-12-10 13:08 UTC.*
