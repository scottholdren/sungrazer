import json
from pathlib import Path
import pytest
import threading
import time
from datetime import datetime, timedelta, timezone
from urllib.request import urlopen

import numpy as np

from kreutz import live, score, serve
from kreutz.detect.stack import Peak
from kreutz.detect.track import Track


def _track(t0: datetime, n: int, x0=1500.0, y0=1200.0, vx=-8.0, vy=-3.0, sig=20.0):
    hits = [{"frame_time": (t0 + timedelta(minutes=15 * i)).isoformat(), "x": x0 + vx * i, "y": y0 + vy * i,
             "sig": sig, "vx": vx, "vy": vy, "edge": 100.0, "elong": 1.2} for i in range(n)]
    return {"id": 7, "camera": "ccor1", "status": "candidate", "merged": 0, "velocity": [vx, vy],
            "first_seen": hits[0]["frame_time"],
            "reached": {"3": hits[2]["frame_time"], "4": hits[3]["frame_time"]} if n >= 4 else {},
            "status_at": {"3": "candidate", "4": "candidate"} if n >= 4 else {},
            "star_drift": None, "sun_xy": [1041, 962], "hits": hits}


def test_track_key_is_stable_and_readable():
    t = _track(datetime(2026, 10, 23, 10, 45, 25, tzinfo=timezone.utc), 5, x0=1933, y0=1347)
    assert live.track_key(t) == "20261023T1045_1933_1347"


def test_merged_track_is_following_no_later_than_its_alert():
    # 20261107T1315_1632_1770: the surviving piece's third hit (reached["3"]) came 75 min after an
    # earlier piece already had four, so the card read "alert 14:00, following since 15:15".
    from kreutz.reports import db

    t0 = datetime(2026, 11, 7, 13, 15, 14, tzinfo=timezone.utc)
    t = _track(t0, 8)
    t["merged"] = 2
    t["reached"]["3"] = t["hits"][5]["frame_time"]
    d = live._track_summary(t, [], 0.0, db.connect(":memory:"), "ccor2")
    assert d["following_at"] == t["hits"][2]["frame_time"]
    assert live._ts(d["following_at"]) <= live._ts(d["alert_at"])


def test_summary_matches_report_and_computes_lead(tmp_path):
    t0 = datetime(2026, 10, 23, 10, 45, 25, tzinfo=timezone.utc)
    t = _track(t0, 6)
    times = np.array([(t0 + timedelta(minutes=15 * i)).timestamp() for i in range(6)])
    truth = score.Truth("report_cw_x", ["report_cw_x"], t0 + timedelta(hours=3), times,
                        np.array([h["x"] for h in t["hits"]]), np.array([h["y"] for h in t["hits"]]), "reported")
    from kreutz.reports import db

    con = db.connect(":memory:")
    con.execute("INSERT INTO reports (report_id, reporter, camera) VALUES (?, ?, ?)", ("report_cw_x", "Chris Wage", "ccor1"))
    d = live._track_summary(t, [truth], 22.6 * 60, con)
    assert d["live"] and d["n_hits"] == 6 and d["missing"] == 0
    assert d["report"]["reporter"] == "Chris Wage"
    # 3rd hit at t0+30min, +22.6 min latency, report posted at t0+3h -> found ~2.1 h before
    assert -2.3 < d["report"]["lead_h"] < -2.0
    unrep = live._track_summary(t, [], 0.0, con)
    assert unrep["report"] is None
    # a LASCO C3 claim overlapping in time is offered as a time-only match
    con.execute("INSERT INTO reports (report_id, reporter, camera, sighting_type, status, report_timestamp) "
                "VALUES (?,?,?,?,?,?)", ("report_cf_x", "Chuck Fields", "c3", "Potential Comet", "reported",
                                         (t0 + timedelta(hours=5)).isoformat()))
    con.execute("INSERT INTO frames VALUES (?,?,?,?,?,?,?,?)",
                ("report_cf_x", 1, (t0 + timedelta(hours=1)).isoformat(), 600, 700, None, None, "0145 600 700"))
    d = live._track_summary(t, [], 0.0, con)
    assert d["report"] is None  # still unreported on CCOR-1 ...
    assert d["lasco"]["camera"] == "C3" and d["lasco"]["reporter"] == "Chuck Fields"  # ... with a LASCO hint
    # a C3 claim hours away is not a hint ...
    con.execute("UPDATE frames SET frame_time=? WHERE report_id='report_cf_x'", ((t0 + timedelta(hours=9)).isoformat(),))
    assert live._track_summary(t, [], 0.0, con)["lasco"] is None
    # ... but a C2 claim up to 12 h after our last hit is: the comet left us for C2
    con.execute("UPDATE reports SET camera='c2' WHERE report_id='report_cf_x'")
    assert live._track_summary(t, [], 0.0, con)["lasco"]["camera"] == "C2"


def test_build_state_splits_live_and_rejected(monkeypatch):
    now = datetime(2026, 10, 24, 12, 0, tzinfo=timezone.utc)
    fresh = _track(now - timedelta(hours=2), 5)
    old = _track(now - timedelta(hours=40), 5)
    bad = dict(_track(now - timedelta(hours=1), 4, x0=1300), status="rejected:extended",
               status_at={"3": "rejected:extended", "4": "rejected:extended"})
    monkeypatch.setattr(live.score, "latency_s", lambda cam: (0.0, "no log"))
    monkeypatch.setattr(live, "_reports", lambda con, cam, now: [])
    chain = Track(1, [Peak(**{k: v for k, v in dict(t=now.timestamp(), x=1.0, y=2.0, sig=6.0, vx=-8.0, vy=-3.0,
                                                   edge=None, elong=None).items()})] * 2)
    from kreutz.reports import db

    state = live.build_state("ccor1", [fresh, old, bad], [chain], [], [], None, db.connect(":memory:"), now)
    assert [t["n_hits"] for t in state["tracks"]] == [5]
    assert [t["status"] for t in state["rejected"]] == ["rejected:extended"]
    assert state["open_chains"] == 1 and state["longest"]["hits"] == 2
    assert state["window"] is None


def test_comet_label_holds_a_track_until_cleared(tmp_path, monkeypatch):
    from kreutz.reports import db

    monkeypatch.setattr(live.paths, "DATA", tmp_path)
    monkeypatch.setattr(live.score, "latency_s", lambda cam: (0.0, "no log"))
    monkeypatch.setattr(live, "_reports", lambda con, cam, now: [])
    now = datetime(2026, 10, 24, 12, 0, tzinfo=timezone.utc)
    t = _track(now - timedelta(hours=2), 5)
    tid = live.track_key(t)
    con = db.connect(":memory:")
    build = lambda tracks, at: live.build_state("ccor1", tracks, [], [], [], None, con, at)
    assert [d.get("held") for d in build([t], now)["tracks"]] == [None]  # live on its own merits
    live.record_label("ccor1", tid, "comet")
    assert [d.get("held") for d in build([t], now)["tracks"]] == [None]  # still on its merits
    # the tracker rejects it: the label keeps it in the list, marked
    bad = dict(t, status="rejected:extended", status_at={"3": "rejected:extended", "4": "rejected:extended"})
    s = build([bad], now)
    assert [d["id"] for d in s["tracks"]] == [tid] and s["tracks"][0]["held"] and s["rejected"] == []
    # the tracker has let it go entirely (aged out, pruned): the kept copy stands in
    s = build([], now + timedelta(days=3))
    assert [d["id"] for d in s["tracks"]] == [tid] and s["tracks"][0]["held"]
    (tmp_path / "live" / "ccor1" / "state.json").write_text(json.dumps(s))
    assert [d["id"] for d in live.merged_state()["cameras"][0]["tracks"]] == [tid]
    # clearing the label drops the hold at once, before the next cycle
    live.record_label("ccor1", tid, "clear")
    assert live.merged_state()["cameras"][0]["tracks"] == []
    assert build([], now + timedelta(days=3))["tracks"] == []
    # ... but a track that is live on its own stays after the label is cleared
    assert [d["id"] for d in build([t], now)["tracks"]] == [tid]


def test_sparks_are_bright_two_hit_chains_that_pass_the_rules(tmp_path, monkeypatch):
    from kreutz.detect.track import Tracker

    t0dt = (datetime.now(timezone.utc) - timedelta(hours=1)).replace(second=25, microsecond=0)
    t0 = t0dt.timestamp()  # recent: the spark log keeps the last few hours
    sun = [1041, 962]
    mk = lambda x, y, sig, vx=-8.0, vy=-3.0: Peak(t=0, x=x, y=y, sig=sig, vx=vx, vy=vy, edge=None, elong=None)
    tr = Tracker()
    for i in range(2):
        t = t0 + 900 * i
        peaks = [mk(1500 - 8 * i, 1200 - 3 * i, 20.0),            # bright, inbound: a spark
                 mk(1300 - 8 * i, 1100 - 3 * i, 6.0),             # too faint
                 mk(700 - 8 * i, 800 - 3 * i, 30.0)]              # bright but outbound (moving away from the Sun)
        peaks = [Peak(**{**p.__dict__, "t": t}) for p in peaks]
        tr.update(t, peaks, None, sun, envelope=None, seed=True)
    assert sum(len(t.hits) == 2 for t in tr.active) == 3
    s = live.sparks(tr, None, sun, None)
    assert [d["id"] for d in s] == [f"{t0dt:%Y%m%dT%H%M}_1500_1200"]
    assert s[0]["hits"][1]["x"] == 1492 and s[0]["min_sig"] == 20.0 and s[0]["speed"] == 8.5
    # a spark riding on a followed object is not listed; the change log announces a new spark once
    monkeypatch.setattr(live.score, "latency_s", lambda cam: (0.0, "no log"))
    monkeypatch.setattr(live, "_reports", lambda con, cam, now: [])
    from kreutz.reports import db
    now = datetime(2026, 10, 24, 10, 30, tzinfo=timezone.utc)
    near = dict(s[0], id="x", hits=[dict(h, x=h["x"] + 20) for h in s[0]["hits"]])
    st = live.build_state("ccor1", [], [], [], [], None, db.connect(":memory:"), now, sparks=[s[0], near])
    assert [d["id"] for d in st["sparks"]] == [s[0]["id"], "x"]
    big = _track(t0dt, 5)  # a followed object on the same path at the same times
    st = live.build_state("ccor1", [big], [], [], [], None, db.connect(":memory:"), now, sparks=[s[0]])
    assert st["sparks"] == []
    monkeypatch.setattr(live.paths, "DATA", tmp_path)
    w = live.Watcher.__new__(live.Watcher)
    w.camera, w.activity, w.pending_posts, w.known = "ccor1", live.Activity("ccor1"), [], {}
    st1 = {"tracks": [], "sparks": [s[0]]}
    w._announce(st1)
    w._announce(st1)
    assert [c["kind"] for c in w.activity.changes] == ["spark"] and s[0]["id"] in w.activity.changes[0]["msg"]
    (e,) = st1["spark_log"]
    assert {k: e[k] for k in ("id", "first_seen", "x", "y", "speed", "sigs", "fate")} == {
        "id": s[0]["id"], "first_seen": s[0]["first_seen"], "x": 1492, "y": 1197, "speed": 8.5, "sigs": [20.0, 20.0], "fate": None}
    assert e["hits"] == s[0]["hits"] and e["velocity"] == s[0]["velocity"]  # kept so the panel can open a logged spark
    # the spark lives one frame; the log records what became of it
    st2 = {"tracks": [{"id": s[0]["id"], "x": 1484, "y": 1194, "speed": 8.5, "report": None, "tier": None, "tier_at": None,
                       "group": s[0]["id"], "first_seen": s[0]["first_seen"], "n_hits": 3, "best_sig": 20.0}], "sparks": []}
    w._announce(st2)
    assert st2["spark_log"][0]["fate"] == "grew"
    w.spark_log = None  # a restart reloads the log from the state on disk
    (tmp_path / "live" / "ccor1").mkdir(parents=True, exist_ok=True)
    (tmp_path / "live" / "ccor1" / "state.json").write_text(json.dumps({"tracks": [], "spark_log": [{**st1["spark_log"][0], "fate": None}]}))
    st3 = {"tracks": [], "sparks": [], "rejected": []}
    w._announce(st3)
    assert st3["spark_log"][0]["fate"] == "gone"


def test_tiers_fire_in_real_time_order():
    con = __import__("kreutz.reports.db", fromlist=["db"]).connect(":memory:")
    t0 = datetime(2026, 10, 25, 1, 0, 25, tzinfo=timezone.utc)
    faint = live._track_summary(_track(t0, 8, sig=8.0), [], 0.0, con)
    assert faint["tier"] is None
    t = _track(t0, 6, sig=12.0)
    t["hits"][5]["sig"] = 30.0  # bright only on its 6th hit
    d = live._track_summary(t, [], 0.0, con)
    assert d["tier"] == "alert" and d["tier_at"] == t["hits"][5]["frame_time"]
    w = live._track_summary(_track(t0, 5, sig=12.0), [], 0.0, con)
    assert w["tier"] == "watch" and w["tier_at"] == w["hits"][4]["t"]
    # steady: five hits in a row at any brightness, started >= 550 px from the Sun (1041, 962)
    s = live._track_summary(_track(t0, 8, x0=1600, sig=8.0), [], 0.0, con)  # r0 = 607 px
    assert s["tier"] == "steady" and s["tier_at"] == s["hits"][4]["t"]
    assert faint["tier"] is None  # the default track starts 517 px out: too close in
    gappy = _track(t0, 9, x0=1600, sig=8.0)
    del gappy["hits"][3]  # a missed frame breaks the run; it restarts after the gap (five more needed)
    g = live._track_summary(gappy, [], 0.0, con)
    assert g["tier"] == "steady" and g["tier_at"] == gappy["hits"][-1]["frame_time"]
    bright = live._track_summary(_track(t0, 7, x0=1600, sig=12.0), [], 0.0, con)
    assert bright["tier"] == "watch"  # the brightness tiers win when they fire
    # persistence: 8 hits within 10 frames at a median of 9 sigma is an alert, never 15 needed
    steady = live._track_summary(_track(t0, 8, x0=1600, sig=12.0), [], 0.0, con)
    assert steady["tier"] == "alert" and steady["tier_at"] == steady["alert_at"] == steady["hits"][7]["t"]
    assert live._track_summary(_track(t0, 8, x0=1600, sig=8.5), [], 0.0, con)["tier"] == "steady"  # median 8.5: not yet
    holey = _track(t0, 11, sig=10.0)
    for k in (8, 5, 2):
        del holey["hits"][k]  # frames 0 1 3 4 6 7 9 10: 8 hits over 11 frames, too spread out
    assert live._alert_at(holey["hits"]) is None


def test_discord_post_once_with_sheet(tmp_path, monkeypatch):
    from kreutz import notify

    monkeypatch.setattr(notify.paths, "STATE_DIR", tmp_path)
    con = __import__("kreutz.reports.db", fromlist=["db"]).connect(":memory:")
    d = live._track_summary(_track(datetime(2026, 10, 25, 1, 0, 25, tzinfo=timezone.utc), 6, sig=30.0), [], 0.0, con)
    assert notify.post_alert(d, "CCOR-1", None) is False  # no webhook configured
    (tmp_path / "discord_webhook.txt").write_text("https://discord.example/webhook\n")
    sheet = tmp_path / "s.png"
    sheet.write_bytes(b"\x89PNG fake")
    calls = []

    class R:
        def raise_for_status(self):
            pass

    class S:
        def post(self, url, data=None, files=None, timeout=None):
            calls.append((url, data["content"], files["file"][0] if files else None))
            return R()

    monkeypatch.setattr(notify.net, "session", lambda: S())
    assert notify.post_alert(d, "CCOR-1", sheet) is True
    assert notify.post_alert(d, "CCOR-1", sheet) is False  # same id again: not reposted
    (url, content, fname), = calls
    assert url.endswith("/webhook") and "ALERT" in content and "UNREPORTED on CCOR-1" in content and fname == "s.png"
    assert "http://dash/" not in content  # the dashboard only opens at home: not in the post
    # ntfy: a push with the sheet attached, ASCII headers, urgent when unreported, once per id
    (tmp_path / "ntfy_url.txt").write_text("https://ntfy.example/kreutz-topic\n")
    pushes = []

    class P:
        ok = True

        def raise_for_status(self):
            pass

    class N:
        def put(self, url, data=None, headers=None, timeout=None):
            pushes.append((url, headers, len(data)))
            return P()

    monkeypatch.setattr(notify.net, "session", lambda: N())
    assert notify.post_alert(d, "CCOR-1", sheet, "http://dash2/") is True  # Discord already has it; ntfy has not
    assert notify.post_alert(d, "CCOR-1", sheet) is False
    (url, h, n), = pushes
    assert url.endswith("/kreutz-topic") and h["Priority"] == "5" and h["Title"] == "CCOR-1 comet alert: UNREPORTED"
    assert h["Click"] == "http://dash2/" and h["Filename"] == "s.png" and n == len(b"\x89PNG fake")
    # "following" goes to Discord only, once, and does not use up the alert
    calls.clear()
    pushes.clear()
    d2 = dict(d, id="20261025T0100_1_2")
    monkeypatch.setattr(notify.net, "session", lambda: S())
    assert notify.post_alert(d2, "CCOR-1", sheet, event="following") is False  # alerts only, on every channel
    assert not calls and not pushes
    assert "30.0 sigma" in h["Message"] and h["Message"].isascii() and d["id"] in h["Message"]


def test_window_shrinks_after_a_gap():
    from kreutz import detect
    from kreutz.detect.frames import FrameMeta

    def meta(slot, ok=True):
        # frame times carry ~0.3 s of jitter, like the real files
        return FrameMeta(f"f{slot}", 1_700_000_000.0 + 900 * slot + 0.3 * (slot % 3), ok, [], None, None, 8, 0, None)

    # good frames in slots 0-5, a gap (6-15 bad), good again from 16
    metas = [meta(s, ok=not 6 <= s <= 15) for s in range(26)]
    # ending at 16: only 16 and 2..5 fit in 14 slots = 5 frames -> unusable
    assert detect.window_members(metas, 16) is None
    assert detect.window_members(metas, 18) is None
    # ending at 20: 20..16 (5) plus 5 would span 15 slots -> still unusable
    assert detect.window_members(metas, 20) is None
    # ending at 21: 8 frames 21..16,5,4 span 17 -> drop 4, then 5 -> 16..21: six frames, usable
    assert detect.window_members(metas, 21) == list(range(16, 22))
    # ending at 23: a full 8-frame window with no gap in it; jitter must not matter
    assert detect.window_members(metas, 23) == list(range(16, 24))


def test_group_objects_joins_satellites_and_continuations():
    t0 = datetime(2026, 10, 25, 1, 0, 25, tzinfo=timezone.utc)
    con = __import__("kreutz.reports.db", fromlist=["db"]).connect(":memory:")
    big = live._track_summary(_track(t0, 10, x0=1600, y0=1260, sig=57.0), [], 0.0, con)
    sat = live._track_summary(_track(t0 + timedelta(minutes=45), 3, x0=1600 - 24 + 30, y0=1260 - 9 + 12, sig=9.0), [], 0.0, con)
    cont = live._track_summary(_track(t0 + timedelta(minutes=15 * 12), 4, x0=1600 - 8 * 12 + 3, y0=1260 - 3 * 12 - 2, sig=8.0), [], 0.0, con)
    far = live._track_summary(_track(t0, 5, x0=1200, y0=900, sig=8.0), [], 0.0, con)
    tracks = [sat, big, cont, far]
    live.group_objects(tracks)
    assert big["group"] == big["id"] and sorted(big["pieces"]) == sorted([sat["id"], cont["id"]])
    assert sat["group"] == big["id"] and cont["group"] == big["id"] and sat["pieces"] == []
    assert far["group"] == far["id"] and far["pieces"] == []


def test_poll_phase_minimises_wait(monkeypatch):
    # files land 14..16 min after exposure start, a few stragglers at 22
    lags = [14.0, 14.5, 15.0, 15.5, 16.0] * 20 + [22.0] * 5
    monkeypatch.setattr(live.fetch, "publication_lags", lambda cam: lags)
    p = live.poll_phase("ccor1")
    assert p["phase_min"] == 1.0  # 16 min after the frame = minute 1 of the next slot
    assert p["expected_wait_min"] < 2
    monkeypatch.setattr(live.fetch, "publication_lags", lambda cam: None)
    assert live.poll_phase("ccor1")["phase_min"] is None


def test_next_poll_takes_the_slot_after_the_last_poll(monkeypatch):
    now = time.time()
    slot_start = (now - 25) // 900 * 900 + 25  # this slot's frame time
    # last poll was this slot's poll, 5 s late: next = next slot's poll, or the guard if later
    monkeypatch.setattr(live.net, "last_poll", lambda name: slot_start + 2 * 60 + 5)
    wait = live.seconds_to_next_poll("ccor1", 2.0)
    assert abs((now + wait) - (slot_start + 900 + 2 * 60 + 5 + 1)) <= 2
    # a smaller phase must not skip a slot: the guard wins, the slot stays the next one
    wait = live.seconds_to_next_poll("ccor1", 1.0)
    assert abs((now + wait) - (slot_start + 900 + 2 * 60 + 5 + 1)) <= 2
    # a larger phase: the slot's poll time wins
    wait = live.seconds_to_next_poll("ccor1", 4.0)
    assert abs((now + wait) - (slot_start + 900 + 4 * 60 + 1)) <= 2
    # after downtime (last poll an hour ago) the next poll is the first slot after now
    monkeypatch.setattr(live.net, "last_poll", lambda name: now - 3600)
    wait = live.seconds_to_next_poll("ccor1", 2.0)
    assert 1 <= wait <= 15 * 60 + 1 and ((now + wait - 25) % 900) // 60 == 2
    # no phase known: just the guard
    assert live.seconds_to_next_poll("ccor1", None) >= 30


def test_tracker_snapshot_leaves_state_alone():
    from kreutz.detect.track import Tracker

    tr = Tracker()
    t0 = 1_700_000_000.0
    for k in range(5):
        tr.update(t0 + 900 * k, [Peak(t0 + 900 * k, 1500 - 8 * k, 1200 - 3 * k, -8.0, -3.0, 20.0, 100.0, 1.2)],
                  None, [1041, 962])
    a = tr.snapshot()
    b = tr.snapshot()
    assert len(a) == len(b) == 1 and a[0].merged == b[0].merged == 0
    assert len(tr.active) == 1  # still running
    tr.prune(t0 + 10 * 900)
    assert tr.done == []


def test_activity_log_rolls_and_tracks_current(tmp_path, monkeypatch):
    monkeypatch.setattr(live.paths, "DATA", tmp_path)
    a = live.Activity("ccor1")
    a.now("stage A", "working", 0, 3, ["CCOR1_1B_20261026T040025_V00_NC.fits"])
    since = a.current["since"]
    a.now("stage A", "working", 1, 3)
    assert a.current["since"] == since and a.current["done"] == 1  # same stage keeps its start time
    for i in range(live.Activity.MAX_EVENTS + 5):
        a.event(f"e{i}")
    saved = json.loads((tmp_path / "live" / "ccor1" / "activity.json").read_text())
    assert len(saved["events"]) == live.Activity.MAX_EVENTS and saved["events"][-1]["msg"].startswith("e")
    assert live.Activity("ccor1").events[-1]["msg"] == saved["events"][-1]["msg"]  # reloaded on restart
    assert live.merged_activity()["cameras"]["ccor1"]["current"]["stage"] == "stage A"
    from datetime import datetime, timezone
    a.now("idle", "next poll", until=datetime(2026, 10, 28, 1, 2, 25, tzinfo=timezone.utc))
    assert a.current["until"] == "2026-10-28T01:02:25+00:00"  # the page renders it in local time
    a.change("t1 grew to 4 hits", "grew", "t1")
    assert live.Activity("ccor1").changes[-1] == {"t": a.changes[-1]["t"], "kind": "grew", "msg": "t1 grew to 4 hits", "track": "t1"}


def test_server_routes_and_labels(tmp_path, monkeypatch):
    from urllib.request import Request

    monkeypatch.setattr(live.paths, "DATA", tmp_path)
    (tmp_path / "live" / "ccor1").mkdir(parents=True)
    (tmp_path / "live" / "ccor1" / "state.json").write_text(json.dumps({"camera": "ccor1", "tracks": [{"id": "t1", "n_hits": 3}]}))
    srv = serve.make_server("127.0.0.1", 0, tmp_path / "live")
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    port = srv.server_address[1]
    try:
        html = urlopen(f"http://127.0.0.1:{port}/").read().decode()
        assert "<title>sungrazer</title>" in html and "kreutz live" not in html
        api = json.loads(urlopen(f"http://127.0.0.1:{port}/api/state").read())
        assert api["cameras"][0]["camera"] == "ccor1" and api["cameras"][0]["tracks"][0]["label"] is None
        raw = json.loads(urlopen(f"http://127.0.0.1:{port}/ccor1/state.json").read())
        assert raw["camera"] == "ccor1"
        req = Request(f"http://127.0.0.1:{port}/api/label", data=json.dumps({"camera": "ccor1", "id": "t1", "label": "noise"}).encode(),
                      headers={"Content-Type": "application/json"}, method="POST")
        rec = json.loads(urlopen(req).read())
        assert rec["label"]["label"] == "noise"
        api = json.loads(urlopen(f"http://127.0.0.1:{port}/api/state").read())
        assert api["cameras"][0]["tracks"][0]["label"]["label"] == "noise"
        lines = (tmp_path / "live" / "ccor1" / "labels" / "labels.jsonl").read_text().splitlines()
        assert len(lines) == 1 and json.loads(lines[0])["track"]["n_hits"] == 3  # frozen copy of the track
        # the system later disagrees: the label stays but is marked contradicted
        live.contradict_label("ccor1", "t1", "reached the alert tier")
        assert live.load_labels("ccor1")["t1"]["contradicted"]["why"] == "reached the alert tier"
        req = Request(f"http://127.0.0.1:{port}/api/label", data=json.dumps({"camera": "ccor1", "id": "t1", "label": "clear"}).encode(),
                      headers={"Content-Type": "application/json"}, method="POST")
        assert json.loads(urlopen(req).read())["label"] is None
    finally:
        srv.shutdown()


def test_movie_fixed_patch_shows_moving_object(tmp_path, monkeypatch):
    """A synthetic object crossing the sig maps lands inside the ring on every shown frame."""
    import numpy as np
    from kreutz import movie
    from kreutz.detect import frames as A

    monkeypatch.setattr(live.paths, "DATA", tmp_path)
    monkeypatch.setattr(live.paths, "FRAMES", tmp_path / "frames")
    day = tmp_path / "frames" / "ccor1" / "20261027"
    day.mkdir(parents=True)
    (tmp_path / "derived" / "ccor1" / A.VERSION / "sig").mkdir(parents=True)
    (tmp_path / "derived" / "ccor1" / A.VERSION / "meta").mkdir(parents=True)
    vx, vy = 6.0, -4.0  # full-res px per frame, report coords (y down)
    x0, y0 = 1000.0, 800.0
    from astropy.io import fits as pyfits

    names = []
    corona = 1000.0 / (1 + np.hypot(*np.indices((1920, 2048)) - np.array([[[960]], [[1024]]])) / 300.0)  # static, bright
    for k in range(10):
        name = f"CCOR1_1B_20261027T{20 + k // 4:02d}{(k % 4) * 15:02d}25_V00_NC.fits"
        sig = np.random.default_rng(k).normal(0, 1, (960, 1024)).astype(np.float32)
        x, y = x0 + vx * k, y0 + vy * k
        col, row = int(round(x / 2)), int(round((1919 - y) / 2))
        sig[row - 1:row + 2, col - 1:col + 2] += 12.0
        np.save(A.sig_path("ccor1", name), sig.astype(np.float16))
        raw = (corona + np.random.default_rng(100 + k).normal(0, 1, (1920, 2048))).astype(np.float32)  # the raw frame
        raw[1919 - int(y) - 2:1919 - int(y) + 3, int(x) - 2:int(x) + 3] += 6.0  # the object, FITS rows from the bottom
        pyfits.PrimaryHDU(raw).writeto(day / name)
        A.meta_path("ccor1", name).write_text(json.dumps({"name": name, "time": 0, "ok": True, "problems": [], "drift": None,
                                                           "drift_dt": None, "star_frames": 8, "n_stars_masked": 0, "sun_xy": None}))
        names.append(name)
    hits = [{"t": f"2026-10-27T{20 + k // 4:02d}:{(k % 4) * 15:02d}:25+00:00", "x": x0 + vx * k, "y": y0 + vy * k, "sig": 9.0}
            for k in (6, 7, 8, 9)]
    d = {"id": "t1", "n_hits": 4, "velocity": [vx, vy], "hits": hits}
    meta = movie.movie("ccor1", d, tmp_path / "live" / "ccor1" / "movies", stack=3)
    assert (tmp_path / "live" / "ccor1" / "movies" / "t1_4_s3f0.png").exists()
    assert len(meta["frames"]) == 1 + movie.LEAD_FRAMES + 3  # lead frames before the first hit, then the hits
    assert [f["hit"] for f in meta["frames"]] == [False] * movie.LEAD_FRAMES + [True] * 4
    assert meta["frames"][-1]["stacked"] == 3
    sheet = _read_png(tmp_path / "live" / "ccor1" / "movies" / "t1_4_s3f0.png")
    T, z = meta["tile"], meta["zoom"]
    for j, f in enumerate(meta["frames"]):
        r, c = divmod(j, meta["cols"])
        tile = sheet[r * T:(r + 1) * T, c * T:(c + 1) * T]
        y, x = int(f["y"]), int(f["x"])
        assert tile[y - 2 * z:y + 2 * z, x - 2 * z:x + 2 * z].max() > 200, f"object missing from frame {j}"
        assert np.median(tile) < 40  # background stays dark
    assert movie.movie("ccor1", d, tmp_path / "live" / "ccor1" / "movies", stack=3) == meta  # cached
    deep = movie.movie("ccor1", d, tmp_path / "live" / "ccor1" / "movies")  # the detector's 8-stack
    assert deep["stack"] == movie.STACK and deep["frames"][-1]["stacked"] == movie.STACK
    # the full field: one PNG per frame at full resolution, the raw frame minus the median of the earlier
    # frames, no stacking or smoothing, zero near black on one linear scale
    fm = movie.movie("ccor1", d, tmp_path / "live" / "ccor1" / "movies", stack=3, full=True)
    assert len(fm["pngs"]) == len(fm["frames"]) == 1 + movie.LEAD_FRAMES + 3
    # cropped to the path with a margin (no Sun position in this fixture), not the whole 2048 x 1920 frame
    x0, y0 = fm["crop"]
    assert 0 < fm["width"] < 2048 and 0 < fm["height"] < 1920 and x0 >= 0 and y0 >= 0
    assert fm["stack"] == 1 and (fm["lo_sigma"], fm["hi_sigma"]) == (movie.FIELD_LO, movie.FIELD_HI)
    zero = (0 - movie.FIELD_LO) / (movie.FIELD_HI - movie.FIELD_LO) * 255  # where zero sits on the PNG
    assert zero < 30  # the sky is near black
    for j, f in enumerate(fm["frames"]):
        img = _read_png(tmp_path / "live" / "ccor1" / "movies" / fm["pngs"][j].split("/")[-1])
        assert img.shape == (fm["height"], fm["width"])
        assert 2 * movie.FIELD_MARGIN - 4 <= f["x"] <= fm["width"] - 2 * movie.FIELD_MARGIN + 4  # path inside, with its margin
        assert 2 * movie.FIELD_MARGIN - 4 <= f["y"] <= fm["height"] - 2 * movie.FIELD_MARGIN + 4
        y, x = int(round(f["y"])), int(round(f["x"]))
        assert img[y - 3:y + 4, x - 3:x + 4].max() > zero + 30, f"object missing from full frame {j}"
        assert zero - 12 < np.median(img) < zero + 12  # the noise is grain around zero, not cut to black
        assert f["stacked"] == 1
    assert fm["frames"][-1]["background"] >= 1 and fm["frames"][-1]["peak"] > 4
    assert movie.movie("ccor1", d, tmp_path / "live" / "ccor1" / "movies", stack=8, full=True) == fm
    # enhanced: the patch's frames, rebuilt from the raw frames at camera resolution, upsampled smoothly
    en = movie.movie("ccor1", d, tmp_path / "live" / "ccor1" / "movies", stack=3, enhanced=True)
    patch = movie.movie("ccor1", d, tmp_path / "live" / "ccor1" / "movies", stack=3)
    assert en["enhanced"] and [f["name"] for f in en["frames"]] == [f["name"] for f in patch["frames"]]
    assert en["zoom"] == movie.ENH_ZOOM and en["width"] == en["height"] == movie.ENH_WINDOW * movie.ENH_ZOOM
    zero = (0 - movie.FIELD_LO) / (movie.FIELD_HI - movie.FIELD_LO) * 255
    seen = 0
    for j, f in enumerate(en["frames"]):
        img = _read_png(tmp_path / "live" / "ccor1" / "movies" / en["pngs"][j].split("/")[-1])
        assert img.shape == (en["height"], en["width"])
        y, x, r = int(round(f["y"])), int(round(f["x"])), 2 * en["zoom"]
        if f["stacked"] >= 1 and img[y - r:y + r + 1, x - r:x + r + 1].max() > zero + 60:
            seen += 1
    assert seen >= len(en["frames"]) - 2  # the object sits in the marker (the first frames may lack a background)
    assert movie.movie("ccor1", d, tmp_path / "live" / "ccor1" / "movies", stack=3, enhanced=True) == en  # cached  # cached; stack ignored
    assert (tmp_path / "live" / "ccor1" / "movies" / "t1_4_s3f0.png").exists()  # both depths of the current size stay
    d["n_hits"] = 5
    movie.movie("ccor1", d, tmp_path / "live" / "ccor1" / "movies")
    assert not list((tmp_path / "live" / "ccor1" / "movies").glob("t1_4_*"))  # stale ones are dropped

    # the hunter's package: a note in the form's layout plus the images, served by the dashboard
    from kreutz import export, serve
    from urllib.request import Request

    monkeypatch.setattr(export.paths, "ROOT", tmp_path / "repo")  # no .git: publish() returns None
    live_root = tmp_path / "live"
    d.update({"status": "candidate", "tier": None, "tier_at": None, "report": None, "label": None,
              "sheet": None, "thumb": None})
    (live_root / "ccor1").mkdir(parents=True, exist_ok=True)
    (live_root / "ccor1" / "state.json").write_text(json.dumps({"camera": "ccor1", "tracks": [d]}))
    (live_root / "ccor1" / "latest.json").write_text(json.dumps({"frame": names[-1], "ds": 4, "width": 512, "height": 480, "sun_xy": [1005.7, 957.1]}))
    srv = serve.make_server("127.0.0.1", 0, live_root)
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    port = srv.server_address[1]
    try:
        req = Request(f"http://127.0.0.1:{port}/api/export", data=json.dumps({"camera": "ccor1", "id": "t1"}).encode(),
                      headers={"Content-Type": "application/json"}, method="POST")
        rec = json.loads(urlopen(req).read())
        assert [f["name"] for f in rec["files"]] == ["README.md", "movie.gif", "field.gif"]  # no sheet/thumb here
        assert rec["text"].startswith("# CCOR-1 candidate t1")
        from kreutz import export
        # the note names the camera it came from (a CCOR-2 package read "CCOR-1 candidate" on 2026-11-07)
        assert export.note("ccor2", d, {"sun_xy": [1018.5, 994.0]}, None).startswith("# CCOR-2 candidate t1") \
            and "seen in CCOR-2" in export.note("ccor2", d, {"sun_xy": [1018.5, 994.0]}, None)
        fg = urlopen(f"http://127.0.0.1:{port}/finds/ccor1/t1/field.gif").read()
        gw, gh = int.from_bytes(fg[6:8], "little"), int.from_bytes(fg[8:10], "little")
        assert fg[:6] == b"GIF89a" and 0 < gw < 1024 and 0 < gh < 960  # the field's crop, not the whole frame
        assert fg.count(b"\x21\xF9\x04") == 1 + movie.LEAD_FRAMES + 3 and "![full field](field.gif)" in rec["text"]
        assert rec["url"] is None  # not a git checkout here
        assert "\n2130 1036 776\n" in rec["text"] and "origin upper left" in rec["text"] and "| ring | tail |" in rec["text"]
        assert "position angle" in rec["text"] and "![movie](movie.gif)" in rec["text"]
        assert urlopen(f"http://127.0.0.1:{port}/finds/ccor1/t1/README.md").read().decode() == rec["text"]
        g = urlopen(f"http://127.0.0.1:{port}/finds/ccor1/t1/movie.gif").read()
        assert g[:6] == b"GIF89a" and g.count(b"\x21\xF9\x04") == len(meta["frames"])  # one graphic-control block per frame
        assert (tmp_path / "repo" / "results" / "ccor1" / "live-finds" / "t1" / "movie.gif").read_bytes() == g
        mv = json.loads(urlopen(f"http://127.0.0.1:{port}/api/movie?camera=ccor1&id=t1&stack=3").read())
        assert mv["stack"] == 3 and len(mv["frames"]) == len(meta["frames"])
    finally:
        srv.shutdown()


def _read_png(path):
    """Grayscale 8-bit PNG with filter 0 on every row (what inspect.write_png writes)."""
    import struct
    import zlib

    import numpy as np

    data, pos, w = path.read_bytes(), 8, 0
    idat = b""
    while pos < len(data):
        n, tag = struct.unpack(">I4s", data[pos:pos + 8])
        body = data[pos + 8:pos + 8 + n]
        if tag == b"IHDR":
            w, h = struct.unpack(">II", body[:8])
        elif tag == b"IDAT":
            idat += body
        pos += 12 + n
    raw = np.frombuffer(zlib.decompress(idat), np.uint8).reshape(h, w + 1)
    assert (raw[:, 0] == 0).all()
    return raw[:, 1:]


def test_announce_logs_candidate_changes(tmp_path, monkeypatch):
    """The change log: a new candidate, then the same one growing, then reaching a tier."""
    monkeypatch.setattr(live.paths, "DATA", tmp_path)
    w = live.Watcher.__new__(live.Watcher)
    w.camera, w.activity, w.pending_posts = "ccor1", live.Activity("ccor1"), []
    w.known = {}
    now = datetime.now(timezone.utc)
    base = {"x": 1400, "y": 1200, "speed": 10.0, "report": None, "tier": None, "tier_at": None, "group": "t1",
            "first_seen": now.isoformat()}
    w._announce({"tracks": [{**base, "id": "t1", "n_hits": 3, "best_sig": 7.5}]})
    w._announce({"tracks": [{**base, "id": "t1", "n_hits": 3, "best_sig": 7.5}]})  # nothing changed: silent
    w._announce({"tracks": [{**base, "id": "t1", "n_hits": 4, "best_sig": 9.0}]})
    w._announce({"tracks": [{**base, "id": "t1", "n_hits": 5, "best_sig": 12.0, "tier": "watch", "tier_at": now.isoformat()}]})
    kinds = [c["kind"] for c in w.activity.changes]
    assert kinds == ["new", "grew", "watch"] and all(c["track"] == "t1" for c in w.activity.changes)
    assert "grew to 4 hits, 9.0σ (was 3 hits, 7.5σ) — UNREPORTED" in w.activity.changes[1]["msg"]
    assert [e["kind"] for e in w.activity.events] == ["track", "track"]  # growth stays out of the activity log


def test_gif_roundtrip():
    """Our LZW encoder against an independent decoder (Pillow, when installed)."""
    import numpy as np
    from kreutz import gif

    PIL = pytest.importorskip("PIL.Image")
    rng = np.random.default_rng(0)
    frames = [gif.gray_to_index(rng.integers(0, 256, (40, 60)).astype(np.uint8)) for _ in range(3)]
    frames[1][10:20, 10:50] = gif.DIM
    frames.append(np.zeros((40, 60), np.uint8))          # a flat frame: long runs, table resets
    frames.append(np.tile(np.arange(60, dtype=np.uint8) * 4, (40, 1)))
    out = Path(__import__("tempfile").mkdtemp()) / "t.gif"
    gif.write_gif(out, frames, delay_cs=10)
    im = PIL.open(out)
    assert im.n_frames == len(frames)
    pal = np.frombuffer(gif.palette(), np.uint8).reshape(256, 3)
    for k, f in enumerate(frames):
        im.seek(k)
        assert np.array_equal(np.array(im.convert("RGB")), pal[f]), f"frame {k} differs"  # Pillow composes later frames in RGB


def test_find_track_falls_back_to_held_and_archived_copies(tmp_path, monkeypatch):
    monkeypatch.setattr(live.paths, "DATA", tmp_path)
    d = live.live_dir("ccor1")
    live._write_json(d / "state.json", {"tracks": [{"id": "20261101T0530_1_1", "hits": []}], "rejected": []})
    live._archive("ccor1", {"id": "20261101T0600_2_2", "first_seen": "2026-11-01T06:00:25+00:00", "hits": [],
                            "sheet": "x.png", "columns": [1]})
    assert live.find_track("ccor1", "20261101T0530_1_1")["id"] == "20261101T0530_1_1"
    a = live.find_track("ccor1", "20261101T0600_2_2")
    assert a["archived"] and a["id"] == "20261101T0600_2_2" and "sheet" not in a
    assert live.find_track("ccor1", "20261101T0700_3_3") is None
    assert live.find_track("ccor1", "../../etc/passwd") is None
    assert live.find_track("nope", "20261101T0530_1_1") is None


def test_find_track_shapes_a_logged_spark_like_a_track(tmp_path, monkeypatch):
    monkeypatch.setattr(live.paths, "DATA", tmp_path)
    hits = [{"t": "2026-11-01T07:45:25+00:00", "x": 920.0, "y": 1430.0, "sig": 9.2},
            {"t": "2026-11-01T08:00:25+00:00", "x": 918.0, "y": 1420.0, "sig": 9.6}]
    live._write_json(live.live_dir("ccor1") / "state.json", {
        "tracks": [], "rejected": [],
        "sparks": [{"id": "20261101T0800_1_1", "hits": hits, "velocity": [-2.0, -10.0], "first_seen": hits[0]["t"], "last_seen": hits[1]["t"], "x": 918, "y": 1420, "speed": 10.2}],
        "spark_log": [{"id": "20261101T0745_922_1426", "fate": "gone", "sigs": [9.2, 9.6], "hits": hits, "velocity": [-2.0, -10.0]},
                      {"id": "20261101T0500_1_1", "fate": "gone", "sigs": [8.1, 8.3]}]})  # an entry from before hits were logged
    t = live.find_track("ccor1", "20261101T0745_922_1426")
    assert t["spark"] and t["status"] == "spark: gone" and t["n_hits"] == 2 and t["best_sig"] == 9.6 and t["last_seen"] == hits[1]["t"]
    assert live.find_track("ccor1", "20261101T0800_1_1")["status"] == "spark"
    assert live.find_track("ccor1", "20261101T0500_1_1") is None


def test_movie_marker_sits_on_the_measured_hits_of_an_accelerating_track():
    # 20261107T1730_1924_1608: 7 -> 10 px/frame over 28 h; one straight line sat up to 29 px off its hits
    import numpy as np
    from kreutz import movie

    k = np.arange(100.0)
    t = k * 900.0
    xs, ys = 1900 - (7 * k + 0.015 * k ** 2), 1600 - (4 * k + 0.01 * k ** 2)
    fit = np.polyval(np.polyfit(k, xs, 1), k)
    assert np.abs(fit - xs).max() > 20  # the old marker
    pos = movie._path(t, xs, ys, [-8.0, -5.0])
    assert all(np.hypot(pos(t[i])[0] - xs[i], pos(t[i])[1] - ys[i]) < 1e-6 for i in range(100))
    mid = pos((t[40] + t[41]) / 2)
    assert abs(mid[0] - (xs[40] + xs[41]) / 2) < 1e-6
    after = pos(t[-1] + 900.0)  # one frame past the last hit: carried at the track's final speed, not its mean
    assert abs((after[0] - xs[-1]) - (xs[-1] - xs[-2])) < 0.5
    before = pos(t[0] - 900.0)
    assert abs((xs[0] - before[0]) - (xs[1] - xs[0])) < 0.5


def test_export_positions_table_says_when_our_status_changed(tmp_path, monkeypatch):
    from kreutz import export
    from kreutz.reports import db

    monkeypatch.setattr(live.paths, "DATA", tmp_path)
    t0 = datetime(2026, 11, 9, 1, 30, 25, tzinfo=timezone.utc)
    d = live._track_summary(_track(t0, 8, sig=20.0), [], 0.0, db.connect(":memory:"))
    h = [x["t"] for x in d["hits"]]
    monkeypatch.setattr(score, "latency_s", lambda camera: (8 * 60.0, ""))
    times = iter([t0 + timedelta(minutes=50), t0 + timedelta(hours=14)])
    monkeypatch.setattr(live, "_now_iso", lambda: next(times).isoformat(timespec="seconds"))
    live.record_label("ccor1", d["id"], "comet")  # tagged at 02:20, while a spark here: no state yet
    live.record_label("ccor1", d["id"], "clear")
    with pytest.raises(ValueError):
        live.record_label("ccor1", "undefined", "comet")  # what the page sent for a spark's buttons
    assert live.label_history("ccor1", d["id"]) == [(f"2026-11-09T02:20:25+00:00", "comet"), ("2026-11-09T15:30:25+00:00", "clear")]
    ch = export.status_changes("ccor1", d)
    assert ch[h[1]] == ["spark"]
    # the 02:15 frame had not reached us at 02:20 (8 min latency here): the tag sits on 02:00
    assert ch[h[2]] == ["following", "tagged comet 02:20"]
    assert ch[h[3]] == ["ALERT"] and h[4] not in ch  # watch, reached a frame later, is below ALERT: not a change
    assert ch[h[-1]] == ["tag cleared 15:30"]
    text = export.note("ccor1", d, None, None)
    assert "| date | HHMM | x | y | sigma | our status |" in text
    assert "| 0200 | 1484 | 1194 | 20.0 | following, tagged comet 02:20 |" in text and "| 0130 | 1500 | 1200 | 20.0 |  |" in text


def test_one_marker_a_circle_yellow_on_a_hit_dim_and_dashed_otherwise():
    from kreutz import export, gif

    yy, xx = np.mgrid[0:101, 0:101]
    hit, carried = np.zeros((101, 101), np.uint8), np.zeros((101, 101), np.uint8)
    export.mark(hit, xx, yy, 50, 50, 20, True)
    export.mark(carried, xx, yy, 50, 50, 20, False)
    assert set(np.unique(hit)) == {0, gif.YELLOW} and set(np.unique(carried)) == {0, gif.DIM}
    r = np.hypot(xx - 50, yy - 50)
    assert np.abs(r[hit > 0] - 20).max() < 1.2 and hit[50, 50] == 0  # a circle around the object, nothing on it
    assert 0.4 < (carried > 0).sum() / (hit > 0).sum() < 0.6  # dashed: half the circle
    pal = gif.palette()
    assert pal[3 * gif.YELLOW:3 * gif.YELLOW + 3] == bytes((255, 211, 77)) and pal[3 * gif.DIM] < 200  # one hue, dimmer


def _maps(tmp_path, monkeypatch, n, obj, sun=(1024.0, 960.0)):
    """n CCOR-1 half-res maps of unit noise 15 min apart with one object: obj(k) -> (x, y, sigma)."""
    import numpy as np
    from kreutz.detect import frames as A

    monkeypatch.setattr(live.paths, "DATA", tmp_path)
    (tmp_path / "derived" / "ccor1" / A.VERSION / "sig").mkdir(parents=True)
    t0 = datetime(2026, 11, 9, 3, 0, 25, tzinfo=timezone.utc)
    metas = []
    for k in range(n):
        tt = t0 + timedelta(minutes=15 * k)
        name = f"CCOR1_1B_{tt:%Y%m%dT%H%M%S}_V00_NC.fits"
        sig = np.random.default_rng(k).normal(0, 1, (960, 1024)).astype(np.float32)
        x, y, s = obj(k)
        r, c = int(round((1919 - y) / 2)), int(round(x / 2))
        sig[r - 1:r + 2, c - 1:c + 2] = s * 0.6
        sig[r, c] = s
        np.save(A.sig_path("ccor1", name), sig.astype(np.float16))
        metas.append(A.FrameMeta(name=name, time=tt.timestamp(), ok=True, problems=[], drift=[1.9, -0.5], drift_dt=1,
                                 star_frames=8, n_stars_masked=0, sun_xy=list(sun)))
    return t0, metas


def test_other_movers_follow_a_bright_object_in_any_direction(tmp_path, monkeypatch):
    # the Kracht II of 2025-08-26 moved up and to the right at 3.4 px/frame, 7-10 sigma a frame
    t0, metas = _maps(tmp_path, monkeypatch, 9, lambda k: (1400 + 2.5 * k, 780 - 2.3 * k, 9.0))
    out = live.other_tracks("ccor1", metas, range(9), [])
    assert len(out) == 1 and out[0]["other"] and len(out[0]["hits"]) == 9
    vx, vy = out[0]["velocity"]
    assert abs(vx - 2.5) < 0.6 and abs(vy + 2.3) < 0.6  # away from the Kreutz lane, outbound, slow: kept
    from kreutz.reports import db
    d = live._track_summary(out[0], [], 0.0, db.connect(":memory:"))
    assert d["tier"] == "other" and d["alert_at"] is None and d["other"] and d["live"]
    assert d["tier_at"] == d["following_at"] == d["hits"][5]["t"]  # a mover from its sixth hit
    # an object the main search follows is not listed twice
    from kreutz.detect.stack import Peak
    from kreutz.detect.track import Track
    lane = Track(1, [Peak(m.time, 1400 + 2.5 * k, 780 - 2.3 * k, 2.5, -2.3, 9.0) for k, m in enumerate(metas)], candidate=True)
    assert live.other_tracks("ccor1", metas, range(9), [lane]) == []
    # too faint to see frame by frame: not obvious
    monkeypatch.undo()
    _, faint = _maps(tmp_path / "faint", monkeypatch, 9, lambda k: (1400 + 2.5 * k, 780 - 2.3 * k, 6.2))
    assert live.other_tracks("ccor1", faint, range(9), []) == []


def test_missed_report_is_laid_over_our_frames_with_a_reason(tmp_path, monkeypatch):
    from kreutz.reports import db

    t0, metas = _maps(tmp_path, monkeypatch, 14, lambda k: (1500 - 8.0 * k, 1300 - 4.0 * k, 4.5))  # there, but faint
    con = db.connect(":memory:")
    con.execute("INSERT INTO reports (report_id, reporter, camera, comet_group) VALUES (?, ?, ?, ?)", ("report_zy_x", "Zesheng Yang", "ccor1", "Meyer"))
    times = np.array([m.time for m in metas[3:6]])
    truth = score.Truth("report_zy_x", ["report_zy_x"], t0 + timedelta(hours=2), times,
                        np.array([1500 - 8.0 * k for k in (3, 4, 5)]), np.array([1300 - 4.0 * k for k in (3, 4, 5)]), "reported")
    out = live.missed_reports("ccor1", [truth], [], [], metas, range(14), 0.0, con)
    (d,) = out
    assert d["tier"] == "missed" and d["report"]["reporter"] == "Zesheng Yang" and d["missed"]["group"] == "Meyer"
    assert d["n_hits"] == 2 + 3 + 8 and not d["live"] and d["alert_at"] is None  # lead, the report's frames, follow
    assert d["missed"]["why"].startswith("never made a track here: 0 of 13 frames reach 6σ") and "brightest 4σ" in d["missed"]["why"] or "brightest 5σ" in d["missed"]["why"]
    assert abs(d["hits"][2]["x"] - (1500 - 24)) < 1 and 3.5 < d["hits"][2]["sig"] < 6
    # a track of ours matched it and was thrown out: say which rule
    rej = {"id": "20261109T0345_1476_1288", "status": "rejected:off-envelope", "report_ids": ["report_zy_x"], "hits": []}
    (d2,) = live.missed_reports("ccor1", [truth], [], [rej], metas, range(14), 0.0, con)
    assert d2["missed"]["why"] == "our track 20261109T0345_1476_1288 of it was rejected as off-envelope"
    # followed: not a miss; retracted: not listed
    assert live.missed_reports("ccor1", [truth], [{"report_ids": ["report_zy_x"], "hits": []}], [], metas, range(14), 0.0, con) == []
    # ... also when the track's card names another hunter's report of the same comet: its hits lie on this one
    on_it = {"report": {"id": "report_other"}, "hits": [{"t": h["t"], "x": h["x"] + 3, "y": h["y"]} for h in d["hits"][2:5]]}
    assert live.missed_reports("ccor1", [truth], [on_it], [], metas, range(14), 0.0, con) == []
    # ... and when that track left the dashboard a day ago
    arch = tmp_path / "live" / "ccor1" / "archive" / "2026-11"
    arch.mkdir(parents=True)
    (arch / "x.json").write_text(json.dumps(on_it))
    assert live.missed_reports("ccor1", [truth], [], [], metas, range(14), 0.0, con) == []
    (arch / "x.json").unlink()
    # ... and when the tracker has a candidate on it that the dashboard no longer shows; a rejected one is the reason
    raw = {"id": 7, "status": "candidate", "hits": [{"frame_time": h["t"], "x": h["x"], "y": h["y"] + 2} for h in d["hits"][2:6]]}
    assert live.missed_reports("ccor1", [truth], [], [], metas, range(14), 0.0, con, every=[raw]) == []
    (d3,) = live.missed_reports("ccor1", [truth], [], [], metas, range(14), 0.0, con, every=[dict(raw, status="rejected:outbound")])
    assert d3["missed"]["why"] == f"our track {live.track_key(raw)} of it was rejected as outbound"
    truth.camera = "ccor2"  # reported on the other camera: that watcher's to list
    assert live.missed_reports("ccor1", [truth], [], [], metas, range(14), 0.0, con) == []
    truth.camera, truth.status = None, "retracted"
    assert live.missed_reports("ccor1", [truth], [], [], metas, range(14), 0.0, con) == []
    # a miss on one camera that the other camera follows is hidden behind that camera's card
    cams = [{"camera": "ccor1", "label": "CCOR-1", "tracks": [dict(d, missed=dict(d["missed"]))]},
            {"camera": "ccor2", "label": "CCOR-2", "tracks": [{"id": "real", "tier": "alert", "report_ids": ["report_zy_x"]}]}]
    live._yield_missed(cams)
    assert cams[0]["tracks"][0]["twin_of"] == {"camera": "ccor2", "id": "real"} and cams[0]["tracks"][0]["missed"]["followed_on"] == "CCOR-2"


def test_alert_carries_the_sheet_as_an_animation_positions_and_then_the_package_link(tmp_path, monkeypatch):
    from kreutz import contact, export, gif, notify
    from kreutz.reports import db

    monkeypatch.setattr(notify.paths, "STATE_DIR", tmp_path)
    # a sheet of 4 columns x 3 rows, each tile a different grey
    T, gap = (2 * contact.HALF + 1) * contact.SCALE, 4
    sheet = np.zeros((gap + 3 * (T + gap), gap + 4 * (T + gap)), np.uint8)
    for k in range(4):
        for r in range(3):
            sheet[gap + r * (T + gap):gap + r * (T + gap) + T, gap + k * (T + gap):gap + k * (T + gap) + T] = 40 + 50 * r + 10 * k
    from kreutz.inspect import write_png
    write_png(tmp_path / "s.png", sheet)
    out = tmp_path / "alerts" / "a.gif"
    export.write_sheet_gif(tmp_path / "s.png", ["20261109T020025", "20261109T021525", "20261109T023025", "20261109T024525"], out)
    b = out.read_bytes()
    w, h = int.from_bytes(b[6:8], "little"), int.from_bytes(b[8:10], "little")
    assert b[:6] == b"GIF89a" and (w, h) == (3 * T * 2 + 2 * gap * 2, 22 + T * 2)  # the three pictures in a row
    assert b.count(b"\x21\xF9\x04") == 4 + export.SHEET_GIF_HOLD - 1  # every column, resting on the newest

    t0 = datetime(2026, 11, 9, 1, 30, 25, tzinfo=timezone.utc)
    d = live._track_summary(_track(t0, 6, sig=20.0), [], 0.0, db.connect(":memory:"))
    text = notify.alert_text(d, "CCOR-1", "alert", {"label": "comet", "at": "2026-11-09T02:17:43+00:00"})
    assert "6 hits, best 20.0σ, steady · " in text and "px from the Sun, 8.5 px/frame, heading" in text
    assert "you tagged it comet 02:17 UTC" in text and "```\n0145 1492 1197\n" in text and text.count("\n02") >= 3
    assert "http" not in text
    short = notify.alert_text(d, "CCOR-1", "following")
    assert short.startswith("following CCOR-1") and "```" not in short  # no positions on the frequent notice

    (tmp_path / "discord_webhook.txt").write_text("https://discord.example/webhook")
    (tmp_path / "ntfy_url.txt").write_text("https://ntfy.example/topic")
    sent = []

    class R:
        ok = True

        def raise_for_status(self):
            pass

    class S:
        def post(self, url, data=None, files=None, headers=None, timeout=None):
            sent.append((url, data, files, headers))
            return R()

        put = post

    monkeypatch.setattr(notify.net, "session", lambda: S())
    assert notify.post_alert(d, "CCOR-1", out, event="alert")
    assert sent[0][2]["file"][0] == "a.gif" and sent[0][2]["file"][2] == "image/gif"  # the animation plays in Discord
    sent.clear()
    notify.post_note("package for CCOR-1 `x`", "CCOR-1 package ready", "https://github.com/o/r/blob/main/results/x/README.md")
    assert sent[0][1]["content"].endswith("/README.md>") and "\n<https://" in sent[0][1]["content"]  # no embed under the link
    assert sent[1][3]["Priority"] == "2" and sent[1][3]["Click"].endswith("/README.md")
    assert notify.auto_export()
    (tmp_path / "auto_export.txt").write_text("off\n")
    assert not notify.auto_export()


def test_one_alert_per_object(tmp_path, monkeypatch):
    from kreutz import notify
    from kreutz.reports import db

    monkeypatch.setattr(notify.paths, "STATE_DIR", tmp_path)
    con = db.connect(":memory:")
    t0 = datetime(2026, 11, 11, 21, 15, 25, tzinfo=timezone.utc)
    a = live._track_summary(_track(t0, 5, sig=30.0), [], 0.0, con)
    b = live._track_summary(_track(t0 + timedelta(minutes=7), 8, sig=40.0), [], 0.0, con)  # takes turns with a
    b["hits"] = [dict(h, x=h["x"] - 4.0, y=h["y"] - 1.5) for h in b["hits"]]
    assert live._same_object(a, b)
    live.group_objects([a, b])
    assert a["group"] == b["group"] == b["id"] and b["pieces"] == [a["id"]]
    notify._mark_posted(a["id"])  # the first piece alerted earlier
    sent = []
    monkeypatch.setattr(notify, "post_alert", lambda *x, **k: sent.append(x) or True)
    monkeypatch.setattr(notify, "configured", lambda: True)
    monkeypatch.setattr(live, "_twin_elsewhere", lambda camera, d, state: None)
    w = live.Watcher.__new__(live.Watcher)
    w.camera, w.pending_posts, w.to_package = "ccor1", [(b["id"], "alert")], []
    w.activity = type("A", (), {"event": lambda self, *x, **k: None})()
    monkeypatch.setattr(live, "load_labels", lambda camera: {})
    w._post_alerts({"tracks": [a, b], "label": "CCOR-1"}, tmp_path)
    assert not sent and notify.already_posted(b["id"]) and notify.already_posted(b["id"], "ntfy")
    text = notify.alert_text(dict(a, same_as={"label": "CCOR-2", "id": "20261111T2115_1384_1896", "n_hits": 5, "best_sig": 44.8}), "CCOR-1")
    assert "also on CCOR-2 as `20261111T2115_1384_1896` (5 hits, best 44.8σ)" in text



def test_no_alert_for_an_object_already_reported(tmp_path, monkeypatch):
    from kreutz import notify
    from kreutz.reports import db

    monkeypatch.setattr(notify.paths, "STATE_DIR", tmp_path)
    d = live._track_summary(_track(datetime(2026, 11, 12, 0, 30, 25, tzinfo=timezone.utc), 6, sig=30.0), [], 0.0, db.connect(":memory:"))
    sent = []
    monkeypatch.setattr(notify, "post_alert", lambda *x, **k: sent.append(x) or True)
    monkeypatch.setattr(notify, "configured", lambda: True)
    monkeypatch.setattr(live, "load_labels", lambda camera: {})
    w = live.Watcher.__new__(live.Watcher)
    w.camera, w.to_package = "ccor1", []
    w.activity = type("A", (), {"event": lambda self, *x, **k: None})()
    for case in ("here", "there"):
        e = dict(d, id=f"{d['id']}{case}")
        if case == "here":
            e["report"] = {"id": "report_cf_x", "reporter": "Chuck Fields"}
            monkeypatch.setattr(live, "_twin_elsewhere", lambda camera, x, state: None)
        else:
            monkeypatch.setattr(live, "_twin_elsewhere", lambda camera, x, state: {"label": "CCOR-2", "id": "y", "n_hits": 9, "best_sig": 50.0,
                                                                                  "report": {"reporter": "Eryk Banach"}})
        w.pending_posts = [(e["id"], "alert")]
        w._post_alerts({"tracks": [e], "label": "CCOR-1"}, tmp_path)
        assert not sent and notify.already_posted(e["id"]) and not w.to_package  # no notice, no package



def test_missed_card_keeps_one_id_as_the_window_slides(tmp_path, monkeypatch):
    from kreutz.reports import db

    t0, metas = _maps(tmp_path, monkeypatch, 14, lambda k: (1500 - 8.0 * k, 1300 - 4.0 * k, 4.5))
    con = db.connect(":memory:")
    con.execute("INSERT INTO reports (report_id, reporter, camera) VALUES (?, ?, ?)", ("report_x", "Soto Tamura", "ccor1"))
    times = np.array([m.time for m in metas[3:6]])
    truth = score.Truth("report_x", ["report_x"], t0 + timedelta(hours=2), times,
                        np.array([1500 - 8.0 * k for k in (3, 4, 5)]), np.array([1300 - 4.0 * k for k in (3, 4, 5)]), "reported")
    (a,) = live.missed_reports("ccor1", [truth], [], [], metas, range(14), 0.0, con)
    (b,) = live.missed_reports("ccor1", [truth], [], [], metas[2:], range(12), 0.0, con)  # two frames later
    assert a["id"] == b["id"] == f"{datetime.fromtimestamp(times[0], timezone.utc):%Y%m%dT%H%M}_1476_1288"


def test_a_later_piece_of_an_alerted_object_does_not_alert_again(tmp_path, monkeypatch):
    from kreutz import notify
    from kreutz.reports import db

    monkeypatch.setattr(notify.paths, "STATE_DIR", tmp_path)
    monkeypatch.setattr(live.paths, "DATA", tmp_path)
    con = db.connect(":memory:")
    t0 = datetime(2026, 12, 1, 21, 0, 25, tzinfo=timezone.utc)
    a = live._track_summary(_track(t0, 6, sig=17.0), [], 0.0, con)
    b = live._track_summary(_track(t0 + timedelta(minutes=75), 4, x0=1500 - 8.0 * 5, y0=1200 - 3.0 * 5, sig=15.0), [], 0.0, con)
    notify._mark_posted(a["id"])
    sent = []
    monkeypatch.setattr(notify, "post_alert", lambda *x, **k: sent.append(x) or True)
    monkeypatch.setattr(notify, "configured", lambda: True)
    monkeypatch.setattr(live, "_twin_elsewhere", lambda camera, d, state: None)
    monkeypatch.setattr(live, "load_labels", lambda camera: {})
    w = live.Watcher.__new__(live.Watcher)
    w.camera, w.pending_posts, w.to_package = "ccor1", [(b["id"], "alert")], []
    w.activity = type("A", (), {"event": lambda self, *x, **k: None})()
    w._post_alerts({"tracks": [a, b], "label": "CCOR-2"}, tmp_path)
    assert not sent and notify.already_posted(b["id"])
