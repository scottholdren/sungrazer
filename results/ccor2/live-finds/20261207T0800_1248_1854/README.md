# CCOR-2 candidate 20261207T0800_1248_1854

**14 frames, 2026-12-07 08:00 to 11:45 UTC, peak 17 sigma, fading.**

- Detected by the kreutz shift-and-stack search (8 frames stacked along the fitted motion); status candidate, alert tier since 09:15 UTC.
- Motion (-0.7, +0.0) px per 15-min frame, 0.7 px/frame.
- Last position 914 px from the Sun at position angle -75 deg, heading 75 deg off the Sun direction (the two Kreutz comets seen in CCOR-2 so far, 2026-11-02 and 11-07, arrived from the lower right, position angle -45 to -55 deg, heading within ~10 deg of the Sun).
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
| 2026-12-07 | 0800 | 1248 | 1854 | 17.2 |  |
| 2026-12-07 | 0815 | 1248 | 1850 | 14.2 | spark |
| 2026-12-07 | 0830 | 1248 | 1846 | 12.0 | following |
| 2026-12-07 | 0915 | 1248 | 1890 | 13.2 | ALERT |
| 2026-12-07 | 0930 | 1250 | 1886 | 9.4 |  |
| 2026-12-07 | 0945 | 1246 | 1886 | 8.1 |  |
| 2026-12-07 | 1000 | 1244 | 1884 | 8.3 |  |
| 2026-12-07 | 1015 | 1244 | 1882 | 8.4 |  |
| 2026-12-07 | 1030 | 1244 | 1882 | 7.3 |  |
| 2026-12-07 | 1045 | 1240 | 1852 | 7.3 |  |
| 2026-12-07 | 1100 | 1242 | 1856 | 8.6 |  |
| 2026-12-07 | 1115 | 1240 | 1872 | 8.1 |  |
| 2026-12-07 | 1130 | 1236 | 1834 | 9.8 |  |
| 2026-12-07 | 1145 | 1240 | 1868 | 8.5 |  |

Form layout (HHMM x y):

```
0800 1248 1854
0815 1248 1850
0830 1248 1846
0915 1248 1890
0930 1250 1886
0945 1246 1886
1000 1244 1884
1015 1244 1882
1030 1244 1882
1045 1240 1852
1100 1242 1856
1115 1240 1872
1130 1236 1834
1145 1240 1868
```

## Movie frames

Sigma inside the ring on the fitted position vs the brightest 0.1% of the whole patch. A real object sits clearly above the tail.

| frame | ring | tail | |
|---|---|---|---|
| 20261207T070014 | 5.6 | 12.4 |  |
| 20261207T071514 | 5.5 | 13.1 |  |
| 20261207T073014 | 6.4 | 13.1 |  |
| 20261207T074514 | 5.2 | 11.9 |  |
| 20261207T080014 | 5.5 | 11.8 | hit |
| 20261207T081514 | 5.8 | 13.1 | hit |
| 20261207T083014 | 6.9 | 13.7 | hit |
| 20261207T084514 | 7.3 | 14.1 |  |
| 20261207T090014 | 8.0 | 11.2 |  |
| 20261207T091514 | 7.8 | 8.7 | hit |
| 20261207T093014 | 7.6 | 7.8 | hit |
| 20261207T094514 | 7.6 | 5.9 | hit |
| 20261207T100014 | 8.1 | 5.9 | hit |
| 20261207T101514 | 9.3 | 6.6 | hit |
| 20261207T103014 | 10.0 | 7.2 | hit |
| 20261207T104514 | 11.1 | 7.4 | hit |
| 20261207T110014 | 12.6 | 6.7 | hit |
| 20261207T111514 | 12.1 | 6.9 | hit |
| 20261207T113014 | 13.6 | 6.9 | hit |
| 20261207T114514 | 13.3 | 7.2 | hit |

*Written 2026-12-07 12:03 UTC.*
