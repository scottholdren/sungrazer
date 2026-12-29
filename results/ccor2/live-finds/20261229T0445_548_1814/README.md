# CCOR-2 candidate 20261229T0445_548_1814

**10 frames, 2026-12-29 04:45 to 07:00 UTC, peak 20 sigma, brightening.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 05:45 UTC.
- Motion (+1.8, +0.5) px per 15-min frame, 1.9 px/frame.
- Last position 947 px from the Sun at position angle -118 deg, heading 78 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-29 | 0445 | 548 | 1814 | 9.5 |  |
| 2026-12-29 | 0500 | 548 | 1810 | 10.3 | spark |
| 2026-12-29 | 0515 | 558 | 1854 | 12.1 | following |
| 2026-12-29 | 0530 | 558 | 1850 | 14.6 |  |
| 2026-12-29 | 0545 | 560 | 1846 | 18.4 | ALERT |
| 2026-12-29 | 0600 | 562 | 1842 | 20.2 |  |
| 2026-12-29 | 0615 | 562 | 1838 | 18.4 |  |
| 2026-12-29 | 0630 | 562 | 1834 | 18.5 |  |
| 2026-12-29 | 0645 | 562 | 1830 | 16.0 |  |
| 2026-12-29 | 0700 | 566 | 1824 | 16.1 |  |

Form layout (HHMM x y):

```
0445 548 1814
0500 548 1810
0515 558 1854
0530 558 1850
0545 560 1846
0600 562 1842
0615 562 1838
0630 562 1834
0645 562 1830
0700 566 1824
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261229T034514 | 3.2 | 5.9 |  |
| 20261229T040014 | 5.8 | 5.8 |  |
| 20261229T041514 | 3.9 | 5.0 |  |
| 20261229T043014 | 3.5 | 5.5 |  |
| 20261229T044514 | 4.3 | 5.4 | hit |
| 20261229T050014 | 4.9 | 5.4 | hit |
| 20261229T051514 | 5.6 | 4.8 | hit |
| 20261229T053014 | 8.6 | 5.7 | hit |
| 20261229T054514 | 12.3 | 5.9 | hit |
| 20261229T060014 | 16.8 | 6.0 | hit |
| 20261229T061514 | 19.8 | 5.6 | hit |
| 20261229T063014 | 22.5 | 7.2 | hit |
| 20261229T064514 | 21.2 | 6.2 | hit |
| 20261229T070014 | 23.8 | 6.7 | hit |

*Written 2026-12-29 07:24 UTC.*
