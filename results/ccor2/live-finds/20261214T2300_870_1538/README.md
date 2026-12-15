# CCOR-2 candidate 20261214T2300_870_1538

**8 frames, 2026-12-14 23:00 to 2026-12-15 00:45 UTC, peak 14 sigma, brightening.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 00:45 UTC.
- Motion (-0.2, -5.1) px per 15-min frame, 5.1 px/frame.
- Last position 535 px from the Sun at position angle -105 deg, heading 17 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-14 | 2300 | 870 | 1538 | 8.1 |  |
| 2026-12-14 | 2315 | 868 | 1532 | 9.9 | spark |
| 2026-12-14 | 2330 | 868 | 1528 | 10.5 | following |
| 2026-12-14 | 2345 | 868 | 1524 | 11.4 |  |
| 2026-12-15 | 0000 | 868 | 1518 | 14.1 | watch |
| 2026-12-15 | 0015 | 868 | 1512 | 12.8 |  |
| 2026-12-15 | 0030 | 868 | 1508 | 11.3 |  |
| 2026-12-15 | 0045 | 868 | 1502 | 13.3 | ALERT |

Form layout (HHMM x y):

```
2300 870 1538
2315 868 1532
2330 868 1528
2345 868 1524
0000 868 1518
0015 868 1512
0030 868 1508
0045 868 1502
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261214T220014 | 5.4 | 5.1 |  |
| 20261214T221514 | 4.4 | 4.7 |  |
| 20261214T223014 | 5.5 | 5.0 |  |
| 20261214T224514 | 7.2 | 5.1 |  |
| 20261214T230014 | 8.3 | 5.3 | hit |
| 20261214T231514 | 8.8 | 5.1 | hit |
| 20261214T233014 | 9.5 | 5.3 | hit |
| 20261214T234514 | 11.2 | 5.7 | hit |
| 20261215T000014 | 12.5 | 6.4 | hit |
| 20261215T001514 | 15.3 | 5.8 | hit |
| 20261215T003014 | 15.1 | 6.7 | hit |
| 20261215T004514 | 15.5 | 6.4 | hit |

*Written 2026-12-15 01:08 UTC.*
