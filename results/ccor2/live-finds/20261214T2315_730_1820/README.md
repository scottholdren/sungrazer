# CCOR-2 candidate 20261214T2315_730_1820

**16 frames, 2026-12-14 23:15 to 2026-12-15 05:15 UTC, peak 17 sigma, brightening.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 05:00 UTC.
- Motion (+0.3, +3.7) px per 15-min frame, 3.7 px/frame.
- Last position 946 px from the Sun at position angle -106 deg, heading 159 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-15 | 0445 | 738 | 1892 | 14.1 |  |
| 2026-12-15 | 0500 | 738 | 1892 | 17.0 | ALERT |
| 2026-12-15 | 0515 | 738 | 1892 | 15.4 |  |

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
0445 738 1892
0500 738 1892
0515 738 1892
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261214T221514 | 4.0 | 6.1 |  |
| 20261214T223014 | 3.1 | 5.5 |  |
| 20261214T224514 | 3.5 | 5.5 |  |
| 20261214T230014 | 2.9 | 5.3 |  |
| 20261214T231514 | 3.9 | 5.4 | hit |
| 20261214T233014 | 4.9 | 5.2 | hit |
| 20261214T234514 | 4.7 | 5.3 | hit |
| 20261215T000014 | 4.9 | 5.5 | hit |
| 20261215T001514 | 6.5 | 5.8 | hit |
| 20261215T003014 | 6.9 | 5.3 | hit |
| 20261215T004514 | 7.9 | 5.2 | hit |
| 20261215T011514 | 8.9 | 5.5 | hit |
| 20261215T013014 | 7.9 | 5.4 | hit |
| 20261215T014514 | 6.7 | 5.3 |  |
| 20261215T020014 | 5.8 | 5.3 |  |
| 20261215T021514 | 6.1 | 5.2 |  |
| 20261215T023014 | 6.5 | 6.0 |  |
| 20261215T024514 | 7.5 | 6.5 | hit |
| 20261215T030014 | 7.7 | 7.4 | hit |
| 20261215T031514 | 9.2 | 8.9 | hit |
| 20261215T033014 | 12.6 | 11.1 |  |
| 20261215T034514 | 15.1 | 14.4 | hit |
| 20261215T040014 | 14.4 | 14.8 |  |
| 20261215T041514 | 12.1 | 14.5 |  |
| 20261215T043014 | 10.5 | 13.1 |  |
| 20261215T044514 | 10.3 | 12.0 | hit |
| 20261215T050014 | 9.2 | 11.7 | hit |
| 20261215T051514 | 8.1 | 10.2 | hit |
| 20261215T053014 | 8.7 | 10.1 |  |
| 20261215T054514 | 6.9 | 10.6 |  |
| 20261215T060014 | 10.8 | 11.0 |  |
| 20261215T061514 | 10.2 | 11.5 |  |
| 20261215T063014 | 11.0 | 10.3 |  |
| 20261215T064514 | 9.3 | 8.6 |  |
| 20261215T070014 | 6.4 | 7.5 |  |

*Written 2026-12-15 07:33 UTC.*
