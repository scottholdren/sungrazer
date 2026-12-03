# Review of 2026-11-25 .. 12-02, and a persistence alert rule

## Outbound: keep the rule

20261201T2245_1074_610 (CCOR-1, reported by Worachate Boonplod) was rejected as outbound. It is a
**Meyer-group** comet that NRL lists as *known*, moving straight away from the Sun at 6.5 px/frame,
3-8 sigma a frame. 97% of CCOR-1 Kreutz reports move inward, and the outbound rule is the largest
rejection class (2,161 of 3,657 candidate tracks on the 2026-10-17..24 scorecard). The rule stays; the
miss is listed under "reported, not followed here" with its reason.

## Finding: comets sit at 8-14 sigma for hours before the alert's 15 sigma

| comet | following | alert | report | |
|---|---|---|---|---|
| CCOR-2 20261128T0615_1238_1842 (Brendan Barraclough) | 06:45, 3.3 h before the report | 12:30 | 10:25 | 8-13 sigma for 6 h |
| CCOR-2 20261126T1400_982_1522 (Zesheng Yang) | 14:30 | 17:00 | 14:03 | 10-14 sigma for 3 h |
| CCOR-2 20261127T0930_904_1378 (Zesheng Yang) | 10:00, 0.7 h before | never | 11:04 | 8-14 sigma for 6 h, never 15 |

## Alert rules scored on every followed object of 2026-11-01..12-02 (31.8 days)

445 objects (pieces and other-camera twins folded in), 32 matched to a hunter's report. Lead = our
alert (frame time + 22 min) minus the first report; negative = we were first.

| rule | reported comets alerted | before the report | median lead | unreported objects alerting |
|---|---|---|---|---|
| now: 4 hits, 15 sigma | 22 / 32 | 10 | +1.1 h | 9 (0.3/day) |
| now OR 6 hits within 8 frames, median 9 sigma | 25 / 32 | 15 | -0.8 h | 15 (0.5/day) |
| **now OR 8 hits within 10 frames, median 9 sigma** | **25 / 32** | **13** | **-0.8 h** | **11 (0.3/day)** |
| 8 hits, median 8 sigma alone | 27 / 32 | 14 | -0.0 h | 13 |
| 10 hits, median 8 sigma alone | 26 / 32 | 13 | +0.4 h | 8 |

"Unreported" is an upper bound on false alarms: it includes archived copies of reported comets (the
265-sigma comet of 11-07, the 180-sigma one of 11-11) and may include real comets nobody reported.

## Bugs found on the way

- A "reported, not followed here" card takes its id from its first backfilled frame, which moves
  every cycle as the 48-h window slides: one report left up to 34 cards in the archive.
- 20261201T2100_940_1668 and 20261201T2215_940_1662 (CCOR-2) are one object in two pieces sharing
  one frame; each sent an alert and a hunter's package.
