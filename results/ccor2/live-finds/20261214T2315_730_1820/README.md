# CCOR-2 candidate 20261214T2315_730_1820

**13 frames, 2026-12-14 23:15 to 2026-12-15 03:45 UTC, peak 10 sigma, brightening.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, watch tier since 03:45 UTC.
- Motion (-0.1, +2.0) px per 15-min frame, 2.0 px/frame.
- Last position 893 px from the Sun at position angle -108 deg, heading 165 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-15 | 0015 | 720 | 1838 | 6.8 | steady |
| 2026-12-15 | 0030 | 734 | 1776 | 7.0 |  |
| 2026-12-15 | 0045 | 734 | 1768 | 6.7 |  |
| 2026-12-15 | 0115 | 720 | 1826 | 9.0 |  |
| 2026-12-15 | 0130 | 734 | 1808 | 8.0 |  |
| 2026-12-15 | 0245 | 730 | 1836 | 7.9 |  |
| 2026-12-15 | 0300 | 728 | 1834 | 8.7 |  |
| 2026-12-15 | 0315 | 730 | 1834 | 8.8 |  |
| 2026-12-15 | 0345 | 730 | 1834 | 10.1 | watch |

Form layout (HHMM x y):

```
2315 730 1820
2330 734 1810
2345 732 1802
0000 732 1794
0015 720 1838
0030 734 1776
0045 734 1768
0115 720 1826
0130 734 1808
0245 730 1836
0300 728 1834
0315 730 1834
0345 730 1834
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261214T221514 | 3.6 | 6.2 |  |
| 20261214T223014 | 4.0 | 5.6 |  |
| 20261214T224514 | 3.1 | 5.8 |  |
| 20261214T230014 | 2.8 | 5.4 |  |
| 20261214T231514 | 4.4 | 5.4 | hit |
| 20261214T233014 | 4.9 | 5.5 | hit |
| 20261214T234514 | 5.4 | 5.3 | hit |
| 20261215T000014 | 5.2 | 5.5 | hit |
| 20261215T001514 | 6.4 | 5.7 | hit |
| 20261215T003014 | 6.9 | 5.7 | hit |
| 20261215T004514 | 7.9 | 5.4 | hit |
| 20261215T011514 | 8.9 | 5.7 | hit |
| 20261215T013014 | 7.9 | 5.9 | hit |
| 20261215T014514 | 6.7 | 5.3 |  |
| 20261215T020014 | 5.9 | 5.3 |  |
| 20261215T021514 | 6.2 | 5.7 |  |
| 20261215T023014 | 6.4 | 6.5 |  |
| 20261215T024514 | 7.2 | 6.9 | hit |
| 20261215T030014 | 8.2 | 7.7 | hit |
| 20261215T031514 | 9.8 | 9.6 | hit |
| 20261215T033014 | 12.6 | 11.7 |  |
| 20261215T034514 | 15.3 | 15.3 | hit |
| 20261215T040014 | 18.0 | 17.8 |  |
| 20261215T041514 | 19.5 | 19.2 |  |
| 20261215T043014 | 19.3 | 18.7 |  |
| 20261215T044514 | 20.1 | 18.6 |  |
| 20261215T050014 | 20.3 | 17.6 |  |
| 20261215T051514 | 19.7 | 18.6 |  |
| 20261215T053014 | 18.7 | 17.8 |  |
| 20261215T054514 | 18.0 | 17.0 |  |

*Written 2026-12-15 08:03 UTC.*
