# CCOR-2 candidate 20261214T2315_730_1820

**8 frames, 2026-12-14 23:15 to 2026-12-15 01:15 UTC, peak 9 sigma, steady.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, steady tier since 00:15 UTC.
- Motion (-0.9, -0.5) px per 15-min frame, 1.0 px/frame.
- Last position 888 px from the Sun at position angle -109 deg, heading 80 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-14 | 2315 | 730 | 1820 | 7.7 |  |
| 2026-12-14 | 2330 | 734 | 1810 | 7.3 |  |
| 2026-12-14 | 2345 | 732 | 1802 | 7.7 | following |
| 2026-12-15 | 0000 | 732 | 1794 | 7.2 |  |
| 2026-12-15 | 0015 | 730 | 1804 | 8.1 | steady |
| 2026-12-15 | 0030 | 734 | 1776 | 7.0 |  |
| 2026-12-15 | 0045 | 734 | 1796 | 7.7 |  |
| 2026-12-15 | 0115 | 720 | 1826 | 9.0 |  |

Form layout (HHMM x y):

```
2315 730 1820
2330 734 1810
2345 732 1802
0000 732 1794
0015 730 1804
0030 734 1776
0045 734 1796
0115 720 1826
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261214T221514 | 3.8 | 5.6 |  |
| 20261214T223014 | 3.5 | 5.4 |  |
| 20261214T224514 | 3.1 | 5.7 |  |
| 20261214T230014 | 3.0 | 5.2 |  |
| 20261214T231514 | 3.5 | 5.4 | hit |
| 20261214T233014 | 4.8 | 5.2 | hit |
| 20261214T234514 | 6.6 | 5.6 | hit |
| 20261215T000014 | 6.8 | 6.2 | hit |
| 20261215T001514 | 7.4 | 5.8 | hit |
| 20261215T003014 | 6.5 | 6.0 | hit |
| 20261215T004514 | 7.4 | 5.8 | hit |
| 20261215T011514 | 8.3 | 5.8 | hit |
| 20261215T013014 | 7.2 | 5.8 |  |
| 20261215T014514 | 6.3 | 5.7 |  |
| 20261215T020014 | 4.8 | 6.2 |  |
| 20261215T021514 | 4.0 | 5.6 |  |
| 20261215T023014 | 4.8 | 6.2 |  |
| 20261215T024514 | 4.7 | 6.5 |  |
| 20261215T030014 | 4.8 | 7.9 |  |
| 20261215T031514 | 5.4 | 9.0 |  |

*Written 2026-12-15 13:43 UTC.*
