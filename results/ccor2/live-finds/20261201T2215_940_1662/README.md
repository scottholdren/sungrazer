# CCOR-2 candidate 20261201T2215_940_1662

**4 frames, 2026-12-01 22:15 to 23:15 UTC, peak 15 sigma, fading.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 23:15 UTC.
- Motion (-0.0, -3.5) px per 15-min frame, 3.5 px/frame.
- Last position 666 px from the Sun at position angle -96 deg, heading 6 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-01 | 2215 | 940 | 1662 | 15.1 |  |
| 2026-12-01 | 2230 | 940 | 1660 | 15.1 | spark |
| 2026-12-01 | 2245 | 940 | 1658 | 13.6 | following |
| 2026-12-01 | 2315 | 940 | 1648 | 7.6 | ALERT |

Form layout (HHMM x y):

```
2215 940 1662
2230 940 1660
2245 940 1658
2315 940 1648
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261201T211514 | 4.8 | 7.5 |  |
| 20261201T213014 | 7.9 | 7.7 |  |
| 20261201T214514 | 8.5 | 8.3 |  |
| 20261201T220014 | 10.4 | 8.7 |  |
| 20261201T221514 | 11.5 | 9.7 | hit |
| 20261201T223014 | 11.2 | 10.7 | hit |
| 20261201T224514 | 11.2 | 11.2 | hit |
| 20261201T230014 | 13.1 | 11.5 |  |
| 20261201T231514 | 13.1 | 10.7 | hit |

*Written 2026-12-01 23:39 UTC.*
