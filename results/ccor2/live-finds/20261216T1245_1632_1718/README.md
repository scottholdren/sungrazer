# CCOR-2 candidate 20261216T1245_1632_1718

**9 frames, 2026-12-16 12:45 to 15:15 UTC, peak 13 sigma, steady.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 15:00 UTC.
- Motion (-2.7, -5.4) px per 15-min frame, 6.0 px/frame.
- Last position 912 px from the Sun at position angle -49 deg, heading 15 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-16 | 1245 | 1632 | 1718 | 11.1 |  |
| 2026-12-16 | 1300 | 1630 | 1714 | 9.7 | spark |
| 2026-12-16 | 1315 | 1628 | 1712 | 8.1 | following |
| 2026-12-16 | 1330 | 1624 | 1710 | 7.2 |  |
| 2026-12-16 | 1345 | 1642 | 1722 | 9.0 | watch |
| 2026-12-16 | 1415 | 1614 | 1700 | 7.9 |  |
| 2026-12-16 | 1445 | 1612 | 1676 | 12.3 |  |
| 2026-12-16 | 1500 | 1608 | 1670 | 12.6 | ALERT |
| 2026-12-16 | 1515 | 1608 | 1670 | 9.4 |  |

Form layout (HHMM x y):

```
1245 1632 1718
1300 1630 1714
1315 1628 1712
1330 1624 1710
1345 1642 1722
1415 1614 1700
1445 1612 1676
1500 1608 1670
1515 1608 1670
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261216T114514 | 3.0 | 7.7 |  |
| 20261216T120014 | 5.1 | 7.0 |  |
| 20261216T121514 | 6.4 | 6.6 |  |
| 20261216T123014 | 8.6 | 6.9 |  |
| 20261216T124514 | 7.7 | 7.8 | hit |
| 20261216T130014 | 6.9 | 6.9 | hit |
| 20261216T131514 | 5.9 | 5.7 | hit |
| 20261216T133014 | 4.7 | 6.5 | hit |
| 20261216T134514 | 6.7 | 6.6 | hit |
| 20261216T140014 | 4.7 | 6.8 |  |
| 20261216T141514 | 5.6 | 6.5 | hit |
| 20261216T143014 | 2.7 | 6.1 |  |
| 20261216T144514 | 2.1 | 6.8 | hit |
| 20261216T150014 | 2.7 | 6.5 | hit |
| 20261216T151514 | 3.1 | 5.7 | hit |

*Written 2026-12-16 15:34 UTC.*
