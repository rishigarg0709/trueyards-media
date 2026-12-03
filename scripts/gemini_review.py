#!/usr/bin/env python3
"""Gemini watches a video and scores it (Rishi, 3 Dec 2026). Reads review/requests/*.json, writes review/results/<name>.json.
Request: {"name": "...", "video": "<raw GitHub URL of an mp4, any mp4 URL, or a YouTube URL>", "mode": "reel"|"long"|"competitor", "extra": "optional note"}
The key comes only from the GEMINI_API_KEY secret and is never printed."""
import glob, json, os, sys, time, urllib.request, urllib.error

GM = os.environ.get("GEMINI_API_KEY", "")
API = "https://generativelanguage.googleapis.com"
MODELS = [m for m in [os.environ.get("GEMINI_REVIEW_MODEL"), "gemini-pro-latest", "gemini-2.5-pro", "gemini-flash-latest", "gemini-2.5-flash"] if m]

REEL = """You are a strict Instagram Reels editor for TrueYards, an Indian real estate education brand (English, India audience).
Watch the whole video with sound. Score honestly; most reels are average. Return ONLY JSON:
{"hook_0_2s": 0-10, "hook_note": "", "text_readable": 0-10, "text_note": "", "pacing": 0-10, "pacing_note": "",
 "visual_quality": 0-10, "looks_generated": true or false, "generated_note": "", "payoff_clear": 0-10,
 "reason_to_follow": 0-10, "follow_note": "", "facts_to_check": [""], "biggest_problem": "",
 "fixes": ["concrete edit 1", "concrete edit 2", "concrete edit 3"], "verdict": "publish" or "fix"}
The presenter avatar and the narration voice are fixed choices of the owner: never suggest replacing them, a real presenter or a different voice. Judge only whether specific moments are broken (lip-sync drift, frozen face, glitch) and give their timestamps.
Fixes must be edits the team can make in this video: re-cut, shorter face segments, a different B-roll, bigger text, a stronger first line, a clearer follow reason.
Verdict is "fix" if hook_0_2s < 6, text_readable < 6, or any frame looks broken (bad lip-sync, garbled text, glitches, frozen frames)."""
LONG = """You are a senior YouTube documentary editor reviewing a TrueYards long-form video (Indian real estate stories, English).
Watch it fully. Return ONLY JSON:
{"first_30s": 0-10, "first_30s_note": "", "promise_kept_by_60s": true or false, "pacing": 0-10, "dead_spots": ["mm:ss what drags"],
 "visual_quality": 0-10, "looks_generated": true or false, "generated_note": "", "chapter_transitions": 0-10, "subscribe_line_present": true or false,
 "facts_to_check": [""], "legal_risk_words": [""], "biggest_problem": "", "fixes": ["mm:ss concrete edit", "...", "..."], "verdict": "publish" or "fix"}"""
COMP = """Watch this video from another creator and break down why it works. Return ONLY JSON:
{"topic": "", "length_s": 0, "hook_words": "", "hook_visual": "", "hook_type": "", "cuts_per_10s": 0, "on_screen_text": "",
 "voice": "face, voiceover or none", "story_shape": "", "payoff": "", "series_or_follow_prompt": "", "why_it_works": "",
 "what_trueyards_can_copy": ["", "", ""]}"""
RUBRIC = {"reel": REEL, "long": LONG, "competitor": COMP}

def call(url, body=None, headers=None, method=None, timeout=300):
    h = {"x-goog-api-key": GM}; h.update(headers or {})
    data = json.dumps(body).encode() if isinstance(body, (dict, list)) else body
    if isinstance(body, (dict, list)): h["Content-Type"] = "application/json"
    r = urllib.request.Request(url, data, h, method=method or ("POST" if data is not None else "GET"))
    with urllib.request.urlopen(r, timeout=timeout) as resp:
        return resp.headers, resp.read()

def upload(data):
    hd, _ = call(f"{API}/upload/v1beta/files", {"file": {"display_name": "review.mp4"}}, {
        "X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start",
        "X-Goog-Upload-Header-Content-Length": str(len(data)), "X-Goog-Upload-Header-Content-Type": "video/mp4"})
    _, b = call(hd["X-Goog-Upload-URL"], data, {"X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize"}, timeout=900)
    f = json.loads(b)["file"]
    for _ in range(120):
        if f.get("state") == "ACTIVE": return f["uri"]
        if f.get("state") == "FAILED": raise RuntimeError("video processing failed")
        time.sleep(5); f = json.loads(call(f"{API}/v1beta/{f['name']}")[1])
    raise RuntimeError("video not ready after 10 min")

def review(t):
    v = t["video"]
    if "youtube.com" in v or "youtu.be" in v:
        part = {"file_data": {"file_uri": v}}
    else:
        data = urllib.request.urlopen(urllib.request.Request(v, headers={"User-Agent": "TrueYardsBot/1.0"}), timeout=600).read()
        part = {"file_data": {"mime_type": "video/mp4", "file_uri": upload(data)}}
    text = RUBRIC.get(t.get("mode", "reel"), REEL) + ("\n" + t["extra"] if t.get("extra") else "")
    body = {"contents": [{"parts": [part, {"text": text}]}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2}}
    err = None
    for m in ([t["model"]] if t.get("model") else []) + MODELS:
        try:
            j = json.loads(call(f"{API}/v1beta/models/{m}:generateContent", body, timeout=600)[1])
        except urllib.error.HTTPError as e:
            err = f"{m}: HTTP {e.code} {e.read()[:200]!r}"
            if e.code in (400, 404): continue
            raise
        txt = "".join(p.get("text", "") for p in j["candidates"][0]["content"]["parts"])
        try: out = json.loads(txt)
        except Exception: out = {"raw": txt}
        if isinstance(out, list): out = out[0] if out and isinstance(out[0], dict) else {"items": out}  # Gemini sometimes wraps the object in a list
        out["_model"] = m; out["_video"] = v; return out
    return {"error": err}

if __name__ == "__main__":
    os.makedirs("review/results", exist_ok=True)
    for f in sorted(glob.glob("review/requests/*.json")):
        t = json.load(open(f)); name = t.get("name") or os.path.basename(f)[:-5]
        done = f"review/results/{name}.json"
        if os.path.exists(done) and "error" not in json.load(open(done)) and not t.get("rerun"): continue  # already reviewed
        try: out = review(t)
        except Exception as e: out = {"error": repr(e)[:400]}
        out["_ran_at"] = time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())
        json.dump(out, open(f"review/results/{name}.json", "w"), indent=1, ensure_ascii=False)
        print(name, out.get("verdict") or out.get("topic") or out.get("error"))
        os.remove(f)
