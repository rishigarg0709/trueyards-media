"""Gemini (Veo) video jobs for website visuals, added 27 Nov 2026 by the Google Ads and YouTube ads chat (pf.gads).
Each file in vjobs/*.json is a list of tasks; results land in library/web/<name>.mp4 and a log in library/web/_last_run.txt.
Kinds: "list" (writes every model name the key can use) and "veo" (image to video, optional last frame).
The key comes from the GitHub secret GEMINI_API_KEY only; nothing secret is printed or written."""
import base64, glob, json, os, sys, time, urllib.request, urllib.error

OUT = "library/web"; os.makedirs(OUT, exist_ok=True)
GM = os.environ.get("GEMINI_API_KEY", ""); BASE = "https://generativelanguage.googleapis.com/v1beta"
log = []

def call(url, body=None, method="POST", raw=False):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method=method, headers={"Content-Type": "application/json", "x-goog-api-key": GM})
    with urllib.request.urlopen(r, timeout=600) as resp:
        b = resp.read()
        return b if raw else json.loads(b)

def list_models(t):
    rows, tok = [], ""
    while True:
        j = call(f"{BASE}/models?pageSize=200" + (f"&pageToken={tok}" if tok else ""), method="GET")
        rows += [f"{m['name']} | {','.join(m.get('supportedGenerationMethods', []))}" for m in j.get("models", [])]
        tok = j.get("nextPageToken")
        if not tok: break
    open(f"{OUT}/{t['name']}.txt", "w").write("\n".join(rows)); print("\n".join(r for r in rows if "veo" in r.lower())); return f"{len(rows)} models"

def _img(p):
    return {"bytesBase64Encoded": base64.b64encode(open(p, "rb").read()).decode(), "mimeType": "image/png" if p.endswith(".png") else "image/jpeg"}

def veo(t):
    model = t.get("model", "veo-3.1-generate-preview")
    inst = {"prompt": t["prompt"]}
    if t.get("image"): inst["image"] = _img(t["image"])
    if t.get("last_frame"): inst["lastFrame"] = _img(t["last_frame"])
    params = {"aspectRatio": t.get("aspect", "16:9")}
    for k_in, k_out in (("seconds", "durationSeconds"), ("resolution", "resolution"), ("negative", "negativePrompt")):
        if t.get(k_in): params[k_out] = t[k_in]
    op = call(f"{BASE}/models/{model}:predictLongRunning", {"instances": [inst], "parameters": params})
    name = op["name"]
    for _ in range(90):  # up to about 15 minutes
        time.sleep(10)
        op = call(f"{BASE}/{name}", method="GET")
        if op.get("done"): break
    if not op.get("done"): return "timed out: " + name
    if op.get("error"): return "error: " + json.dumps(op["error"])[:300]
    resp = op.get("response", {})
    samples = (resp.get("generateVideoResponse") or resp).get("generatedSamples") or resp.get("generatedVideos") or []
    if not samples: return "no video: " + json.dumps(resp)[:300]
    uri = (samples[0].get("video") or {}).get("uri")
    data = call(uri, method="GET", raw=True)
    open(f"{OUT}/{t['name']}.mp4", "wb").write(data)
    os.makedirs("ops", exist_ok=True)
    with open("ops/veo_spend.jsonl", "a") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime()), "model": model, "seconds": params.get("durationSeconds", 8), "by": t.get("by", "")}) + "\n")
    return f"video ok {len(data)} bytes"


def omni(t):
    """30 Nov 2026 (cos): Gemini Omni image-to-video through the Interactions API. Saves the model_output video."""
    model = t.get("model", "gemini-omni-1.2-flash")
    im = _img(t["image"])
    body = {"model": model, "input": [{"type": "image", "data": im["bytesBase64Encoded"], "mime_type": im["mimeType"]}, {"type": "text", "text": t["prompt"]}],
            "generation_config": {"video_config": {"task": "image_to_video"}},
            "response_format": {"type": "video", "aspect_ratio": t.get("aspect", "16:9"), "resolution": t.get("resolution", "720p")},
            "background": False, "store": False, "stream": False}
    if t.get("uri"): body["response_format"]["delivery"] = "uri"; body["store"] = True
    j = call(f"{BASE}/interactions", body)
    for st in j.get("steps", []):
        if st.get("type") != "model_output": continue
        for c in st.get("content", []):
            if c.get("type") != "video": continue
            if c.get("data"):
                data = base64.b64decode(c["data"])
            elif c.get("uri"):
                u = c["uri"]; data = b""
                for _ in range(60):
                    try:
                        data = call(u + ("&" if "?" in u else "?") + "alt=media", method="GET", raw=True)
                        if data[:1] != b"{": break
                    except urllib.error.HTTPError:
                        pass
                    time.sleep(10)
            else:
                continue
            open(f"{OUT}/{t['name']}.mp4", "wb").write(data)
            os.makedirs("ops", exist_ok=True)
            with open("ops/veo_spend.jsonl", "a") as f:
                f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime()), "model": model, "resolution": body["response_format"]["resolution"], "by": t.get("by", ""), "usage": j.get("usage")}) + "\n")
            return f"video ok {len(data)} bytes usage {json.dumps(j.get('usage'))[:200]}"
    return "no video: " + json.dumps({k: v for k, v in j.items() if k != "steps"})[:400] + " steps " + json.dumps([s.get("type") for s in j.get("steps", [])])

KINDS = {"list": list_models, "veo": veo, "omni": omni}
for f in sorted(glob.glob("vjobs/*.json")):
    for t in json.load(open(f)):
        try: msg = KINDS[t["kind"]](t)
        except urllib.error.HTTPError as e: msg = f"HTTP {e.code}: {e.read()[:300]!r}"
        except Exception as e: msg = f"ERR {e!r}"[:300]
        log.append(f"{t.get('name')} [{t['kind']}]: {msg}"); print(log[-1])
    os.remove(f)
open(f"{OUT}/_last_run.txt", "w").write(time.strftime("%Y-%m-%d %H:%M UTC\n", time.gmtime()) + "\n".join(log))
