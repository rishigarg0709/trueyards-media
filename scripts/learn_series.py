#!/usr/bin/env python3
"""Series view (D88): learnings/data/<date>-media.csv -> <date>-series.csv. Usage: python3 scripts/learn_series.py <date>
Organic only (boosted and excluded posts left out). Series groups are read from the data, so new series appear on their own."""
import csv, sys, statistics as st, datetime
day = sys.argv[1]
rows = [r for r in csv.DictReader(open(f"learnings/data/{day}-media.csv")) if r["exclude"] == "no" and r["format"] == "reel" and r["boosted"] == "no"]
def f(x):
    try: return float(x)
    except: return None
def agg(view, group, rs):
    reach = sum(int(r["reach"]) for r in rs)
    def per1k(k):
        v = [f(r[k]) for r in rs if f(r[k]) is not None]; return round(1000 * sum(v) / reach, 2) if reach and v else "not returned"
    def med(k):
        v = [f(r[k]) for r in rs if f(r[k]) is not None]; return round(st.median(v), 1) if v else ""
    return dict(view=view, group=group, posts=len(rs), posts_final_72h=sum(r["final"] == "yes" for r in rs), reach=reach,
        median_reach=round(st.median([int(r["reach"]) for r in rs])) if rs else "", median_skip=med("skip_rate"), median_hold=med("hold_ratio_pct"),
        median_avg_watch_s=med("avg_watch_s"), shares_per_1k=per1k("shares"), saves_per_1k=per1k("saves"), likes_per_1k=per1k("likes"),
        comments_per_1k=per1k("comments"), profile_visits_per_1k=per1k("profile_visits"), follows_per_1k=per1k("follows"),
        vs_target="shares>=5, follows 3-5, skip<30%")
d88 = [r for r in rows if r["date_utc"] >= "2026-11-30T21"]
out = []
for s in sorted({r["series"] for r in d88}): out.append(agg("series (from 1 Dec)", s, [r for r in d88 if r["series"] == s]))
for sl in ("morning", "midday", "evening"): out.append(agg("slot (from 1 Dec)", sl, [r for r in d88 if r["slot"] == sl]))
for fc in ("avatar", "faceless"): out.append(agg("face (from 1 Dec)", fc, [r for r in d88 if r["face"].startswith(fc)]))
out.append(agg("send+follow line", "before 1 Dec (26-30 Nov)", [r for r in rows if "2026-11-25T21" <= r["date_utc"] < "2026-11-30T21"]))
out.append(agg("send+follow line", "from 1 Dec", d88))
out.append(agg("ai line", "no AI line (from 3 Dec)", [r for r in d88 if r.get("no_ai_line") == "yes"]))
out.append(agg("ai line", "with AI line (1 to 2 Dec)", [r for r in d88 if r.get("no_ai_line") != "yes"]))
out.append(agg("craft", "D115", [r for r in d88 if r.get("craft") == "D115"]))
out.append(agg("craft", "before D115 (from 1 Dec)", [r for r in d88 if r.get("craft") != "D115"]))
d127 = [r for r in rows if r["date_utc"] >= "2026-12-13T21"]
out.append(agg("D128 language (D127 reels from 14 Dec)", "English (14 to 16 Dec morning)", [r for r in d127 if r.get("language", "English") != "Hinglish"]))
out.append(agg("D128 language (D127 reels from 14 Dec)", "Hinglish (from 16 Dec evening)", [r for r in d127 if r.get("language") == "Hinglish"]))
for fm in sorted({r["craft"] for r in d127 if r.get("craft", "").startswith("D128")}): out.append(agg("D128 format", fm, [r for r in d127 if r.get("craft") == fm]))
end = datetime.date.fromisoformat(day); start = end - datetime.timedelta(days=7)
out.append(agg("last7", f"{start} to {end}", [r for r in d88 if r["date_utc"][:10] >= str(start)]))
with open(f"learnings/data/{day}-series.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, list(out[0].keys())); w.writeheader(); w.writerows(out)
for o in out: print(o["view"], "|", o["group"], o["posts"], o["reach"], "skip", o["median_skip"], "hold", o["median_hold"], "sh", o["shares_per_1k"], "sv", o["saves_per_1k"], "pv", o["profile_visits_per_1k"], "fol", o["follows_per_1k"])
