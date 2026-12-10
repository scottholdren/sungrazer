# CCOR-2 candidate 20261210T0730_836_1336

**22 frames, 2026-12-10 07:30 to 13:00 UTC, peak 18 sigma, steady.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 08:15 UTC.
- Motion (-0.1, -5.8) px per 15-min frame, 5.8 px/frame.
- Last position 282 px from the Sun at position angle -128 deg, heading 39 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-10 | 0730 | 836 | 1336 | 11.1 |  |
| 2026-12-10 | 0745 | 836 | 1330 | 13.0 | spark |
| 2026-12-10 | 0800 | 836 | 1324 | 11.1 | following |
| 2026-12-10 | 0815 | 834 | 1320 | 15.4 | ALERT |
| 2026-12-10 | 0830 | 836 | 1314 | 13.7 |  |
| 2026-12-10 | 0845 | 836 | 1308 | 12.5 |  |
| 2026-12-10 | 0900 | 834 | 1302 | 11.0 |  |
| 2026-12-10 | 0915 | 834 | 1296 | 14.9 |  |
| 2026-12-10 | 0945 | 834 | 1286 | 17.1 |  |
| 2026-12-10 | 1000 | 834 | 1278 | 18.0 |  |
| 2026-12-10 | 1015 | 834 | 1272 | 18.2 |  |
| 2026-12-10 | 1030 | 834 | 1266 | 16.7 |  |
| 2026-12-10 | 1045 | 834 | 1262 | 15.5 |  |
| 2026-12-10 | 1100 | 834 | 1256 | 15.9 |  |
| 2026-12-10 | 1115 | 834 | 1250 | 17.0 |  |
| 2026-12-10 | 1130 | 834 | 1244 | 17.0 |  |
| 2026-12-10 | 1145 | 834 | 1238 | 16.3 |  |
| 2026-12-10 | 1200 | 834 | 1232 | 14.7 |  |
| 2026-12-10 | 1215 | 834 | 1226 | 14.1 |  |
| 2026-12-10 | 1230 | 834 | 1220 | 13.2 |  |
| 2026-12-10 | 1245 | 834 | 1214 | 12.2 |  |
| 2026-12-10 | 1300 | 834 | 1208 | 10.0 |  |

Form layout (HHMM x y):

```
0730 836 1336
0745 836 1330
0800 836 1324
0815 834 1320
0830 836 1314
0845 836 1308
0900 834 1302
0915 834 1296
0945 834 1286
1000 834 1278
1015 834 1272
1030 834 1266
1045 834 1262
1100 834 1256
1115 834 1250
1130 834 1244
1145 834 1238
1200 834 1232
1215 834 1226
1230 834 1220
1245 834 1214
1300 834 1208
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261210T063014 | 7.7 | 5.7 |  |
| 20261210T064514 | 9.8 | 5.2 |  |
| 20261210T070014 | 12.3 | 5.1 |  |
| 20261210T071514 | 13.0 | 5.5 |  |
| 20261210T073014 | 12.4 | 5.6 | hit |
| 20261210T074514 | 13.2 | 5.8 | hit |
| 20261210T080014 | 14.2 | 6.0 | hit |
| 20261210T081514 | 16.9 | 5.6 | hit |
| 20261210T083014 | 16.9 | 5.9 | hit |
| 20261210T084514 | 15.3 | 5.8 | hit |
| 20261210T090014 | 15.8 | 5.9 | hit |
| 20261210T091514 | 17.2 | 6.0 | hit |
| 20261210T094514 | 17.6 | 5.9 | hit |
| 20261210T100014 | 17.7 | 6.0 | hit |
| 20261210T101514 | 18.8 | 5.8 | hit |
| 20261210T103014 | 17.4 | 5.8 | hit |
| 20261210T104514 | 17.1 | 5.7 | hit |
| 20261210T110014 | 17.6 | 5.3 | hit |
| 20261210T111514 | 17.4 | 5.5 | hit |
| 20261210T113014 | 16.7 | 5.8 | hit |
| 20261210T114514 | 16.1 | 6.1 | hit |
| 20261210T120014 | 15.0 | 6.5 | hit |
| 20261210T121514 | 14.9 | 7.1 | hit |
| 20261210T123014 | 15.1 | 7.6 | hit |
| 20261210T124514 | 14.1 | 7.4 | hit |
| 20261210T130014 | 12.1 | 7.5 | hit |
| 20261210T131514 | 9.1 | 6.7 |  |
| 20261210T133014 | 6.6 | 6.0 |  |
| 20261210T134514 | 6.1 | 5.9 |  |
| 20261210T140014 | 5.6 | 5.5 |  |
| 20261210T141514 | 4.9 | 5.5 |  |
| 20261210T143014 | 3.3 | 5.6 |  |
| 20261210T144514 | 3.2 | 6.0 |  |
| 20261210T150014 | 2.8 | 6.3 |  |

*Written 2026-12-10 15:38 UTC.*
