# CCOR-1 candidate 20270102T0800_16_1364

**10 frames, 2027-01-02 08:00 to 11:00 UTC, peak 18 sigma, brightening.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 10:30 UTC.
- Motion (+0.6, -4.3) px per 15-min frame, 4.3 px/frame.
- Last position 1044 px from the Sun at position angle -159 deg, heading 61 deg off the Sun direction (Kreutz comets in CCOR-1 arrive from the lower right, position angle -10 to -45 deg, and head within ~20 deg of the Sun).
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
| 2027-01-02 | 0800 | 16 | 1364 | 7.9 |  |
| 2027-01-02 | 0815 | 18 | 1362 | 8.4 |  |
| 2027-01-02 | 0830 | 20 | 1360 | 9.3 | following |
| 2027-01-02 | 0930 | 14 | 1330 | 8.8 |  |
| 2027-01-02 | 0945 | 16 | 1326 | 8.3 |  |
| 2027-01-02 | 1000 | 18 | 1324 | 11.5 | watch |
| 2027-01-02 | 1015 | 20 | 1324 | 15.0 | ALERT |
| 2027-01-02 | 1030 | 22 | 1322 | 15.2 |  |
| 2027-01-02 | 1045 | 24 | 1320 | 16.3 |  |
| 2027-01-02 | 1100 | 26 | 1318 | 17.6 |  |

Form layout (HHMM x y):

```
0800 16 1364
0815 18 1362
0830 20 1360
0930 14 1330
0945 16 1326
1000 18 1324
1015 20 1324
1030 22 1322
1045 24 1320
1100 26 1318
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20270102T070025 | 5.4 | 6.8 |  |
| 20270102T071525 | 4.9 | 6.0 |  |
| 20270102T073025 | 5.8 | 6.4 |  |
| 20270102T074525 | 6.8 | 5.9 |  |
| 20270102T080025 | 6.7 | 5.4 | hit |
| 20270102T081525 | 8.4 | 5.8 | hit |
| 20270102T083025 | 8.3 | 5.9 | hit |
| 20270102T084525 | 8.4 | 5.8 |  |
| 20270102T090025 | 8.8 | 6.0 |  |
| 20270102T091525 | 10.4 | 7.0 |  |
| 20270102T093025 | 16.0 | 8.5 | hit |
| 20270102T094525 | 15.0 | 8.9 | hit |
| 20270102T100025 | 18.5 | 12.3 | hit |
| 20270102T101525 | 22.2 | 11.7 | hit |
| 20270102T103025 | 23.7 | 12.5 | hit |
| 20270102T104525 | 24.0 | 13.3 | hit |
| 20270102T110025 | 24.1 | 14.4 | hit |

*Written 2027-01-02 11:21 UTC.*
