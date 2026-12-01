# CCOR-2 candidate 20261201T2100_940_1668

**5 frames, 2026-12-01 21:00 to 22:00 UTC, peak 17 sigma, steady.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 21:45 UTC.
- Motion (-0.4, -2.4) px per 15-min frame, 2.4 px/frame.
- Last position 676 px from the Sun at position angle -96 deg, heading 15 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-01 | 2100 | 940 | 1668 | 13.2 |  |
| 2026-12-01 | 2115 | 940 | 1668 | 14.6 | spark |
| 2026-12-01 | 2130 | 940 | 1666 | 16.8 | following |
| 2026-12-01 | 2145 | 940 | 1664 | 17.2 | ALERT |
| 2026-12-01 | 2200 | 938 | 1658 | 15.8 |  |

Form layout (HHMM x y):

```
2100 940 1668
2115 940 1668
2130 940 1666
2145 940 1664
2200 938 1658
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261201T201514 | 4.4 | 5.7 |  |
| 20261201T203014 | 5.6 | 5.6 |  |
| 20261201T204514 | 11.2 | 6.0 |  |
| 20261201T210014 | 14.0 | 7.5 | hit |
| 20261201T211514 | 18.9 | 10.1 | hit |
| 20261201T213014 | 23.0 | 12.5 | hit |
| 20261201T214514 | 24.4 | 14.3 | hit |
| 20261201T220014 | 24.9 | 14.5 | hit |

*Written 2026-12-01 22:24 UTC.*
