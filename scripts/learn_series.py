#!/usr/bin/env python3
"""Series view (D88): learnings/data/<date>-media.csv -> <date>-series.csv. Usage: python3 scripts/learn_series.py <date>"""
import csv, sys, statistics as st
day = sys.argv[1]
rows = [r for r in csv.DictReader(open(f"learnings/data/{day}-media.csv")) if r["exclude"] == "no" and r["format"] == "reel"]
def f(x):
    try: return float(x)
    except: return None
def agg(name, group, rs):
    reach = sum(int(r["reach"]) for r in rs)
    def per1k(k): 
        v = [f(r[k]) for r in rs if f(r[k]) is not None]; return round(1000 * sum(v) / reach, 2) if reach and v else ""
    med = lambda k: round(st.median([f(r[k]) for r in rs if f(r[k]) is not None]), 1) if [r for r in rs if f(r[k]) is not None] else ""
    return dict(view=name, group=group, posts=len(rs), posts_final_72h=sum(r["final"] == "yes" for r in rs), reach=reach,
        median_reach=round(st.median([int(r["reach"]) for r in rs])) if rs else "", median_skip=med("skip_rate"), median_hold=med("hold_ratio_pct"),
        shares_per_1k=per1k("shares"), saves_per_1k=per1k("saves"), profile_visits_per_1k=per1k("profile_visits") or "not returned for reels",
        follows_per_1k=per1k("follows") or "not returned for reels (account level only)",
        vs_target="shares>=5, follows 3-5, skip<30%")
out = []
for s in ("Before You Sign", "India's Hidden Maps", "Why India Looks Like This", "pre-series"):
    out.append(agg("series", s, [r for r in rows if r["series"] == s]))
for sl in ("morning", "midday", "evening", "afternoon"):
    out.append(agg("slot", sl, [r for r in rows if r["slot"] == sl]))
for fc in ("avatar", "faceless", "faceless (voice only)"):
    out.append(agg("face", fc, [r for r in rows if r["face"] == fc]))
# send line / follow line check: lane reels from 1 Dec (D88) vs lane reels 26-30 Nov
out.append(agg("era", "reels from 1 Dec (D88 send + follow lines)", [r for r in rows if r["date_utc"] >= "2026-11-30T21"]))
out.append(agg("era", "reels 26 to 30 Nov (before D88)", [r for r in rows if "2026-11-25T21" <= r["date_utc"] < "2026-11-30T21"]))
# D98: reels with no AI line in the caption (from 2 Dec evening) vs reels from 1 Dec with it
if "no_ai_line" in rows[0]:
    out.append(agg("ai_line", "no AI line (from 2 Dec evening, D98)", [r for r in rows if r.get("no_ai_line") == "yes"]))
    out.append(agg("ai_line", "AI line in caption (1 to 2 Dec)", [r for r in rows if r.get("no_ai_line") != "yes" and r["date_utc"] >= "2026-11-30T21"]))
# D99 morning split test (3 to 9 Dec): Before You Sign trivia + buyer payoff vs evening pure trivia
out.append(agg("d99", "morning trivia + buyer check (from 3 Dec)", [r for r in rows if r["slot"] == "morning" and r["series"] == "Before You Sign" and r["date_utc"] >= "2026-12-02T21"]))
out.append(agg("d99", "evening pure trivia (from 3 Dec, control)", [r for r in rows if r["slot"] == "evening" and r["date_utc"] >= "2026-12-02T21"]))
with open(f"learnings/data/{day}-series.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, list(out[0].keys())); w.writeheader(); w.writerows(out)
for o in out: print(o)
