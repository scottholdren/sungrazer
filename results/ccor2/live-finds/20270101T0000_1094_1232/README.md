# CCOR-2 candidate 20270101T0000_1094_1232

**4 frames, 2027-01-01 00:00 to 00:45 UTC, peak 18 sigma, steady.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 00:45 UTC.
- Motion (-1.2, -2.4) px per 15-min frame, 2.7 px/frame.
- Last position 255 px from the Sun at position angle -71 deg, heading 7 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2027-01-01 | 0000 | 1094 | 1232 | 18.0 |  |
| 2027-01-01 | 0015 | 1094 | 1232 | 18.2 | spark |
| 2027-01-01 | 0030 | 1094 | 1226 | 16.0 | following |
| 2027-01-01 | 0045 | 1090 | 1226 | 15.9 | ALERT |

Form layout (HHMM x y):

```
0000 1094 1232
0015 1094 1232
0030 1094 1226
0045 1090 1226
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261231T230014 | 5.3 | 45.5 |  |
| 20261231T231514 | 10.3 | 56.1 |  |
| 20261231T233014 | 14.5 | 58.5 |  |
| 20261231T234514 | 17.4 | 60.8 |  |
| 20270101T000013 | 19.6 | 55.4 | hit |
| 20270101T001514 | 24.7 | 63.6 | hit |
| 20270101T003014 | 23.8 | 45.2 | hit |
| 20270101T004514 | 23.5 | 35.4 | hit |

*Written 2027-01-01 01:02 UTC.*
