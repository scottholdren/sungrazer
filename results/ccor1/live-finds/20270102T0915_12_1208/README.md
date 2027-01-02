# CCOR-1 candidate 20270102T0915_12_1208

**8 frames, 2027-01-02 09:15 to 11:00 UTC, peak 16 sigma, brightening.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 10:15 UTC.
- Motion (+2.1, -1.5) px per 15-min frame, 2.6 px/frame.
- Last position 1008 px from the Sun at position angle -166 deg, heading 21 deg off the Sun direction (Kreutz comets in CCOR-1 arrive from the lower right, position angle -10 to -45 deg, and head within ~20 deg of the Sun).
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
| 2027-01-02 | 0915 | 12 | 1208 | 9.3 |  |
| 2027-01-02 | 0930 | 14 | 1208 | 14.7 | spark |
| 2027-01-02 | 0945 | 16 | 1208 | 14.8 | following |
| 2027-01-02 | 1000 | 18 | 1204 | 14.8 |  |
| 2027-01-02 | 1015 | 20 | 1202 | 16.5 | ALERT |
| 2027-01-02 | 1030 | 24 | 1202 | 15.3 |  |
| 2027-01-02 | 1045 | 24 | 1200 | 14.9 |  |
| 2027-01-02 | 1100 | 26 | 1198 | 14.8 |  |

Form layout (HHMM x y):

```
0915 12 1208
0930 14 1208
0945 16 1208
1000 18 1204
1015 20 1202
1030 24 1202
1045 24 1200
1100 26 1198
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20270102T081525 | 1.7 | 5.5 |  |
| 20270102T083025 | 2.1 | 5.8 |  |
| 20270102T084525 | 4.0 | 7.3 |  |
| 20270102T090025 | 9.4 | 8.0 |  |
| 20270102T091525 | 17.2 | 10.6 | hit |
| 20270102T093025 | 34.1 | 14.1 | hit |
| 20270102T094525 | 55.3 | 19.0 | hit |
| 20270102T100025 | 55.3 | 18.6 | hit |
| 20270102T101525 | 56.0 | 21.6 | hit |
| 20270102T103025 | 56.1 | 23.3 | hit |
| 20270102T104525 | 55.9 | 27.0 | hit |
| 20270102T110025 | 52.9 | 31.5 | hit |

*Written 2027-01-02 11:21 UTC.*
