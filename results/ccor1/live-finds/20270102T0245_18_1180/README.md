# CCOR-1 candidate 20270102T0245_18_1180

**5 frames, 2027-01-02 02:45 to 03:45 UTC, peak 31 sigma, steady.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 03:30 UTC.
- Motion (+1.8, -2.0) px per 15-min frame, 2.7 px/frame.
- Last position 1006 px from the Sun at position angle -167 deg, heading 35 deg off the Sun direction (Kreutz comets in CCOR-1 arrive from the lower right, position angle -10 to -45 deg, and head within ~20 deg of the Sun).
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
| 2027-01-02 | 0245 | 18 | 1180 | 29.9 |  |
| 2027-01-02 | 0300 | 24 | 1176 | 28.0 | spark |
| 2027-01-02 | 0315 | 30 | 1176 | 30.7 | following |
| 2027-01-02 | 0330 | 34 | 1172 | 30.4 | ALERT |
| 2027-01-02 | 0345 | 22 | 1172 | 29.9 |  |

Form layout (HHMM x y):

```
0245 18 1180
0300 24 1176
0315 30 1176
0330 34 1172
0345 22 1172
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20270102T014525 | 10.3 | 5.5 |  |
| 20270102T020025 | 45.4 | 10.4 |  |
| 20270102T021525 | 42.4 | 11.6 |  |
| 20270102T023025 | 36.6 | 25.5 |  |
| 20270102T024525 | 51.5 | 27.4 | hit |
| 20270102T030025 | 51.4 | 27.7 | hit |
| 20270102T031525 | 52.3 | 27.5 | hit |
| 20270102T033025 | 50.8 | 27.3 | hit |
| 20270102T034525 | 51.1 | 25.1 | hit |

*Written 2027-01-02 04:05 UTC.*
