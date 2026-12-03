#!/usr/bin/env python3
"""Cloud stock-video search and download (Pixabay API), so no agent needs a browser for footage.

Request file stock/requests/<name>.json:
  {"by": "<role>", "queries": [{"q": "gurgaon skyline", "n": 4, "prefix": "dlf-px-skyline",
                                 "min_width": 1920, "min_duration": 4, "max_duration": 60, "order": "popular"}]}
For each query the top n clips (landscape, at least min_width wide) are saved as
library/stockvideo/<prefix>-<k>.mp4, and stock/results/<name>.json lists what was saved:
id, page url, author, tags, duration, size, and a small thumbnail url, so the editor can pick
and the YouTube description can credit the source. The API key comes only from the PIXABAY_KEY
secret and is never printed or written anywhere.
"""
import json, os, sys, time, urllib.parse, urllib.request, glob

KEY = os.environ.get("PIXABAY_KEY", "")
OUT = "library/stockvideo"
UA = {"User-Agent": "TrueYardsMediaBot/1.0 (github.com/rishigarg0709/trueyards-media)"}


def get(url, timeout=60):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def search(q):
    params = {"key": KEY, "q": q["q"][:100], "video_type": "film", "per_page": max(3, min(200, q.get("n", 4) * 4)),
              "order": q.get("order", "popular"), "safesearch": "true"}
    url = "https://pixabay.com/api/videos/?" + urllib.parse.urlencode(params)
    for attempt in range(3):
        try:
            return json.loads(get(url)).get("hits", [])
        except Exception as e:  # rate limit or network: wait and retry (never echo the URL, it holds the key)
            msg = str(e).replace(KEY, "***") if KEY else str(e)
            print(f"  search retry {attempt + 1}: {msg[:120]}")
            time.sleep(5 * (attempt + 1))
    return []


def pick_size(hit, min_w):
    best = None
    for k in ("large", "medium"):
        v = hit.get("videos", {}).get(k) or {}
        if v.get("url") and v.get("width", 0) >= min_w and v.get("width", 0) >= v.get("height", 1):
            if not best or v["width"] < best[1]["width"]:  # the smallest size that is still full HD: 4K files are too big to push
                best = (k, v)
    return best


def push(msg):
    """Commit and push after every query: one huge push of 100+ clips was refused by GitHub (HTTP 500)."""
    if os.environ.get("NO_PUSH"):
        return
    os.system('git add --sparse -A library/stockvideo stock >/dev/null 2>&1')
    if os.system('git diff --cached --quiet') == 0:
        return
    os.system(f'git commit -q -m "{msg}"')
    for i in range(5):
        if os.system('git pull --rebase -q origin main && git push -q') == 0:
            return
        time.sleep(5 * (i + 1))


def run_trims(req, name):
    """4K cut-downs: {"trims": [{"name", "id", "ss", "dur"}]} fetches each Pixabay clip by id at its largest size
    (3840 wide where Pixabay has it), keeps only the part the edit uses, and saves library/stockvideo/4k/<name>.mp4.
    Whole 4K files are too big for git; the cut-downs are a few MB each."""
    import subprocess
    os.makedirs(f"{OUT}/4k", exist_ok=True)
    res = {"by": req.get("by", ""), "at": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime()), "trims": []}
    for i, t in enumerate(req["trims"]):
        row = {"name": t["name"], "id": t["id"]}
        try:
            url = "https://pixabay.com/api/videos/?" + urllib.parse.urlencode({"key": KEY, "id": t["id"]})
            hit = json.loads(get(url))["hits"][0]
            vs = [v for v in hit.get("videos", {}).values() if v.get("url")]
            v = max(vs, key=lambda v: v.get("width", 0))
            row["width"] = v["width"]
            open("/tmp/src.mp4", "wb").write(get(v["url"], timeout=300))
            os.makedirs(f"{OUT}/4k", exist_ok=True)
            out = f"{OUT}/4k/{t['name']}.mp4"
            r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t["ss"]), "-t", str(t["dur"]), "-i", "/tmp/src.mp4", "-an",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", out])
            row["ok"] = r.returncode == 0 and os.path.exists(out)
            row["bytes"] = os.path.getsize(out) if row["ok"] else 0
        except Exception as e:
            row["ok"] = False; row["error"] = (str(e).replace(KEY, "***") if KEY else str(e))[:160]
        res["trims"].append(row); print(row)
        if i % 6 == 5:
            json.dump(res, open(f"stock/results/{name}.json", "w"), indent=1); push(f"stock 4k trims: {name} {i + 1}")
    json.dump(res, open(f"stock/results/{name}.json", "w"), indent=1); push(f"stock 4k trims: {name} done")


def run_request(path):
    req = json.load(open(path))
    name = os.path.splitext(os.path.basename(path))[0]
    if req.get("trims"):
        os.makedirs("stock/results", exist_ok=True)
        run_trims(req, name); os.remove(path); push(f"stock 4k trims {name} request done"); return
    res = {"by": req.get("by", ""), "at": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime()), "source": "Pixabay (Pixabay Content License)", "queries": []}
    for q in req.get("queries", []):
        n, prefix = int(q.get("n", 4)), q.get("prefix") or ("px-" + "".join(c for c in q["q"] if c.isalnum())[:24])
        prefix = "".join(c for c in prefix if c.isalnum() or c in "-_")
        hits, saved = search(q), []
        for h in hits:
            if len(saved) >= n:
                break
            d = h.get("duration", 0)
            if d < q.get("min_duration", 3) or d > q.get("max_duration", 90):
                continue
            sz = pick_size(h, q.get("min_width", 1920))
            if not sz:
                continue
            os.makedirs(OUT, exist_ok=True)  # a sparse pull after a push can remove the folder
            fn = f"{OUT}/{prefix}-{len(saved) + 1}.mp4"
            if sz[1].get("size", 0) > 60e6:
                continue
            try:
                data = get(sz[1]["url"], timeout=300)
                if len(data) > 60e6:
                    continue
                open(fn, "wb").write(data)
            except Exception as e:
                print(f"  download failed for id {h.get('id')}: {str(e)[:80]}")
                continue
            saved.append({"file": fn, "id": h.get("id"), "page": h.get("pageURL"), "author": h.get("user"),
                          "tags": h.get("tags"), "duration": d, "width": sz[1]["width"], "height": sz[1]["height"],
                          "bytes": len(data), "thumb": (h.get("videos", {}).get("tiny") or {}).get("thumbnail", "")})
        print(f"{q['q']}: {len(hits)} found, {len(saved)} saved")
        push(f"stock-search: {q['q']}")
        res["queries"].append({"q": q["q"], "found": len(hits), "saved": saved})
    os.makedirs("stock/results", exist_ok=True); os.makedirs("stock/requests", exist_ok=True)
    json.dump(res, open(f"stock/results/{name}.json", "w"), indent=1)
    os.remove(path)
    push(f"stock-search results {name}")


def main():
    if not KEY:
        print("PIXABAY_KEY secret is not set: add it in GitHub repo settings, Secrets and variables, Actions (NeedsRishi N92).")
        sys.exit(1)
    os.makedirs(OUT, exist_ok=True)
    files = sorted(glob.glob("stock/requests/*.json"))
    if not files:
        print("no requests")
    for f in files:
        print("request", f)
        run_request(f)


if __name__ == "__main__":
    main()
