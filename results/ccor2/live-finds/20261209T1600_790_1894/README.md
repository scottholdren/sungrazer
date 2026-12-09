# CCOR-2 candidate 20261209T1600_790_1894

**8 frames, 2026-12-09 16:00 to 17:45 UTC, peak 13 sigma, steady.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 17:45 UTC.
- Motion (-1.9, -3.5) px per 15-min frame, 4.0 px/frame.
- Last position 911 px from the Sun at position angle -105 deg, heading 43 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-09 | 1600 | 790 | 1894 | 12.8 |  |
| 2026-12-09 | 1615 | 790 | 1890 | 11.3 | spark |
| 2026-12-09 | 1630 | 790 | 1890 | 10.7 | following |
| 2026-12-09 | 1645 | 790 | 1888 | 9.9 |  |
| 2026-12-09 | 1700 | 790 | 1884 | 9.2 | watch |
| 2026-12-09 | 1715 | 790 | 1880 | 8.6 |  |
| 2026-12-09 | 1730 | 778 | 1878 | 12.3 |  |
| 2026-12-09 | 1745 | 776 | 1866 | 13.1 | ALERT |

Form layout (HHMM x y):

```
1600 790 1894
1615 790 1890
1630 790 1890
1645 790 1888
1700 790 1884
1715 790 1880
1730 778 1878
1745 776 1866
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261209T150014 | 4.1 | 8.5 |  |
| 20261209T151514 | 5.5 | 8.5 |  |
| 20261209T153014 | 7.0 | 8.6 |  |
| 20261209T154514 | 9.0 | 9.0 |  |
| 20261209T160014 | 6.9 | 8.3 | hit |
| 20261209T161514 | 7.7 | 8.1 | hit |
| 20261209T163014 | 7.6 | 8.6 | hit |
| 20261209T164514 | 7.2 | 10.3 | hit |
| 20261209T170014 | 8.4 | 12.2 | hit |
| 20261209T171514 | 8.7 | 12.5 | hit |
| 20261209T173014 | 7.5 | 11.6 | hit |
| 20261209T174514 | 7.6 | 11.9 | hit |

*Written 2026-12-09 18:07 UTC.*
