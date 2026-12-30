# CCOR-2 candidate 20261230T0530_1196_1210

**4 frames, 2026-12-30 05:30 to 06:30 UTC, peak 37 sigma, steady.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 06:30 UTC.
- Motion (-2.1, -2.9) px per 15-min frame, 3.6 px/frame.
- Last position 279 px from the Sun at position angle -50 deg, heading 4 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-30 | 0530 | 1196 | 1210 | 36.0 |  |
| 2026-12-30 | 0545 | 1188 | 1206 | 37.4 | spark |
| 2026-12-30 | 0600 | 1188 | 1204 | 36.6 | following |
| 2026-12-30 | 0630 | 1186 | 1198 | 35.8 | ALERT |

Form layout (HHMM x y):

```
0530 1196 1210
0545 1188 1206
0600 1188 1204
0630 1186 1198
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261230T043014 | 1.9 | 18.9 |  |
| 20261230T044514 | 1.9 | 18.1 |  |
| 20261230T050014 | 3.2 | 18.6 |  |
| 20261230T051514 | 2.5 | 19.8 |  |
| 20261230T053014 | 3.7 | 20.1 | hit |
| 20261230T054514 | 4.5 | 26.1 | hit |
| 20261230T060014 | 4.8 | 29.4 | hit |
| 20261230T061514 | 5.3 | 26.4 |  |
| 20261230T063014 | 3.8 | 31.9 | hit |

*Written 2026-12-30 06:55 UTC.*
