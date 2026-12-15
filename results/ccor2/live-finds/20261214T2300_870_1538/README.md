# CCOR-2 candidate 20261214T2300_870_1538

**58 frames, 2026-12-14 23:00 to 2026-12-15 15:15 UTC, peak 47 sigma, brightening.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 00:45 UTC.
- Motion (-0.2, -5.3) px per 15-min frame, 5.3 px/frame.
- Last position 255 px from the Sun at position angle -127 deg, heading 39 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
- Matches NEW USER's CCOR-2 report `report_nu_20261214204546` (posted 2026-12-15T01:45+00:00; our alert came 0.6 h before it; we were following it 1.9 h before the post).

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
| 2026-12-15 | 0115 | 866 | 1492 | 12.6 |  |
| 2026-12-15 | 0130 | 864 | 1490 | 11.8 |  |
| 2026-12-15 | 0145 | 864 | 1484 | 13.2 |  |
| 2026-12-15 | 0200 | 864 | 1478 | 15.4 |  |
| 2026-12-15 | 0215 | 862 | 1474 | 12.1 |  |
| 2026-12-15 | 0230 | 864 | 1468 | 13.0 |  |
| 2026-12-15 | 0245 | 862 | 1464 | 13.5 |  |
| 2026-12-15 | 0300 | 862 | 1458 | 14.8 |  |
| 2026-12-15 | 0315 | 862 | 1454 | 11.7 |  |
| 2026-12-15 | 0330 | 860 | 1450 | 11.5 |  |
| 2026-12-15 | 0345 | 862 | 1444 | 10.5 |  |
| 2026-12-15 | 0545 | 858 | 1404 | 10.9 |  |
| 2026-12-15 | 0600 | 858 | 1398 | 13.8 |  |
| 2026-12-15 | 0615 | 858 | 1392 | 17.0 |  |
| 2026-12-15 | 0630 | 856 | 1388 | 21.0 |  |
| 2026-12-15 | 0645 | 856 | 1384 | 24.5 |  |
| 2026-12-15 | 0700 | 856 | 1378 | 21.6 |  |
| 2026-12-15 | 0715 | 856 | 1372 | 21.5 |  |
| 2026-12-15 | 0730 | 856 | 1366 | 26.4 |  |
| 2026-12-15 | 0745 | 856 | 1362 | 31.1 |  |
| 2026-12-15 | 0800 | 856 | 1356 | 29.2 |  |
| 2026-12-15 | 0815 | 856 | 1352 | 30.4 |  |
| 2026-12-15 | 0830 | 856 | 1346 | 30.9 |  |
| 2026-12-15 | 0845 | 856 | 1340 | 34.3 |  |
| 2026-12-15 | 0900 | 856 | 1334 | 31.9 |  |
| 2026-12-15 | 0915 | 854 | 1330 | 25.5 |  |
| 2026-12-15 | 0930 | 856 | 1324 | 28.7 |  |
| 2026-12-15 | 0945 | 856 | 1318 | 25.7 |  |
| 2026-12-15 | 1000 | 854 | 1314 | 28.5 |  |
| 2026-12-15 | 1015 | 854 | 1308 | 34.3 |  |
| 2026-12-15 | 1030 | 854 | 1302 | 36.0 |  |
| 2026-12-15 | 1045 | 854 | 1298 | 35.9 |  |
| 2026-12-15 | 1100 | 854 | 1290 | 39.8 |  |
| 2026-12-15 | 1115 | 854 | 1284 | 42.9 |  |
| 2026-12-15 | 1130 | 854 | 1280 | 47.2 |  |
| 2026-12-15 | 1145 | 854 | 1274 | 45.9 |  |
| 2026-12-15 | 1200 | 854 | 1268 | 39.8 |  |
| 2026-12-15 | 1215 | 854 | 1262 | 45.0 |  |
| 2026-12-15 | 1230 | 854 | 1256 | 45.9 |  |
| 2026-12-15 | 1245 | 854 | 1250 | 44.4 |  |
| 2026-12-15 | 1300 | 854 | 1244 | 43.3 |  |
| 2026-12-15 | 1315 | 854 | 1238 | 37.8 |  |
| 2026-12-15 | 1330 | 856 | 1232 | 33.6 |  |
| 2026-12-15 | 1345 | 856 | 1226 | 31.3 |  |
| 2026-12-15 | 1400 | 856 | 1220 | 30.9 |  |
| 2026-12-15 | 1415 | 856 | 1214 | 30.4 |  |
| 2026-12-15 | 1430 | 856 | 1208 | 29.2 |  |
| 2026-12-15 | 1445 | 858 | 1202 | 29.3 |  |
| 2026-12-15 | 1500 | 858 | 1196 | 27.3 |  |
| 2026-12-15 | 1515 | 854 | 1190 | 12.0 |  |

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
0115 866 1492
0130 864 1490
0145 864 1484
0200 864 1478
0215 862 1474
0230 864 1468
0245 862 1464
0300 862 1458
0315 862 1454
0330 860 1450
0345 862 1444
0545 858 1404
0600 858 1398
0615 858 1392
0630 856 1388
0645 856 1384
0700 856 1378
0715 856 1372
0730 856 1366
0745 856 1362
0800 856 1356
0815 856 1352
0830 856 1346
0845 856 1340
0900 856 1334
0915 854 1330
0930 856 1324
0945 856 1318
1000 854 1314
1015 854 1308
1030 854 1302
1045 854 1298
1100 854 1290
1115 854 1284
1130 854 1280
1145 854 1274
1200 854 1268
1215 854 1262
1230 854 1256
1245 854 1250
1300 854 1244
1315 854 1238
1330 856 1232
1345 856 1226
1400 856 1220
1415 856 1214
1430 856 1208
1445 858 1202
1500 858 1196
1515 854 1190
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261214T220014 | 5.9 | 5.7 |  |
| 20261214T221514 | 5.5 | 5.4 |  |
| 20261214T223014 | 6.3 | 5.5 |  |
| 20261214T224514 | 7.7 | 5.5 |  |
| 20261214T230014 | 9.9 | 5.3 | hit |
| 20261214T231514 | 9.9 | 5.5 | hit |
| 20261214T233014 | 9.7 | 6.1 | hit |
| 20261214T234514 | 11.7 | 6.1 | hit |
| 20261215T000014 | 12.3 | 5.8 | hit |
| 20261215T001514 | 15.1 | 5.8 | hit |
| 20261215T003014 | 15.1 | 5.6 | hit |
| 20261215T004514 | 15.5 | 5.6 | hit |
| 20261215T011514 | 14.5 | 5.7 | hit |
| 20261215T013014 | 15.1 | 5.5 | hit |
| 20261215T014514 | 17.3 | 5.5 | hit |
| 20261215T020014 | 17.8 | 5.6 | hit |
| 20261215T021514 | 18.2 | 5.6 | hit |
| 20261215T023014 | 17.3 | 5.4 | hit |
| 20261215T024514 | 17.4 | 5.4 | hit |
| 20261215T030014 | 16.9 | 5.6 | hit |
| 20261215T031514 | 17.8 | 5.7 | hit |
| 20261215T033014 | 17.4 | 5.8 | hit |
| 20261215T034514 | 15.3 | 5.8 | hit |
| 20261215T040014 | 13.1 | 6.1 |  |
| 20261215T041514 | 11.4 | 6.2 |  |
| 20261215T043014 | 9.5 | 6.4 |  |
| 20261215T044514 | 7.6 | 6.5 |  |
| 20261215T050014 | 9.3 | 6.8 |  |
| 20261215T051514 | 7.4 | 6.8 |  |
| 20261215T053014 | 10.4 | 7.0 |  |
| 20261215T054514 | 11.3 | 7.1 | hit |
| 20261215T060014 | 13.3 | 6.9 | hit |
| 20261215T061514 | 16.5 | 6.3 | hit |
| 20261215T063014 | 17.2 | 5.9 | hit |
| 20261215T064514 | 20.5 | 5.9 | hit |
| 20261215T070014 | 25.8 | 5.9 | hit |
| 20261215T071514 | 29.0 | 5.8 | hit |
| 20261215T073014 | 32.0 | 5.5 | hit |
| 20261215T074514 | 33.3 | 5.6 | hit |
| 20261215T080014 | 34.1 | 6.4 | hit |
| 20261215T081514 | 34.8 | 5.9 | hit |
| 20261215T083014 | 35.7 | 5.8 | hit |
| 20261215T084514 | 37.5 | 5.9 | hit |
| 20261215T090014 | 35.2 | 5.6 | hit |
| 20261215T091514 | 36.5 | 5.7 | hit |
| 20261215T093014 | 36.0 | 6.0 | hit |
| 20261215T094514 | 33.8 | 6.3 | hit |
| 20261215T100014 | 35.0 | 5.8 | hit |
| 20261215T101514 | 38.0 | 5.7 | hit |
| 20261215T103014 | 39.8 | 6.3 | hit |
| 20261215T104514 | 39.6 | 6.2 | hit |
| 20261215T110014 | 43.4 | 6.0 | hit |
| 20261215T111514 | 43.3 | 5.5 | hit |
| 20261215T113014 | 49.1 | 6.0 | hit |
| 20261215T114514 | 51.8 | 6.3 | hit |
| 20261215T120014 | 52.9 | 6.5 | hit |
| 20261215T121514 | 53.7 | 7.1 | hit |
| 20261215T123014 | 52.5 | 7.0 | hit |
| 20261215T124514 | 51.0 | 6.7 | hit |
| 20261215T130014 | 48.2 | 7.6 | hit |
| 20261215T131514 | 44.6 | 6.8 | hit |
| 20261215T133014 | 39.8 | 6.7 | hit |
| 20261215T134514 | 38.1 | 5.9 | hit |
| 20261215T140014 | 35.9 | 6.1 | hit |
| 20261215T141514 | 31.9 | 6.5 | hit |
| 20261215T143014 | 28.8 | 6.0 | hit |
| 20261215T144514 | 28.4 | 6.0 | hit |
| 20261215T150014 | 28.1 | 5.9 | hit |
| 20261215T151514 | 25.7 | 6.5 | hit |
| 20261215T153014 | 21.2 | 7.4 |  |
| 20261215T154514 | 16.5 | 8.0 |  |
| 20261215T160014 | 12.7 | 8.6 |  |
| 20261215T161514 | 9.1 | 7.5 |  |
| 20261215T163014 | 6.1 | 7.4 |  |
| 20261215T164514 | 6.1 | 7.2 |  |
| 20261215T170014 | 5.9 | 7.0 |  |
| 20261215T171514 | 4.3 | 6.6 |  |

*Written 2026-12-15 17:48 UTC.*
