# -*- coding: utf-8 -*-
"""core.py - محرّك المحمّل: سيرفر محلي + yt-dlp (يعمل على Termux / Pydroid / APK)"""
import json, os, re, shutil, subprocess, sys, threading, time, uuid, zipfile
import urllib.request, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from page import PAGE

ANDROID = "ANDROID_ARGUMENT" in os.environ or "ANDROID_PRIVATE" in os.environ
DATA = os.environ.get("ANDROID_PRIVATE") or os.path.join(os.path.expanduser("~"), ".yt_gui")
os.makedirs(DATA, exist_ok=True)
PORT = 8765
UPD = os.path.join(DATA, "yt_dlp_new.zip")  # نسخة yt-dlp المحدّثة (zipapp)
if ANDROID:
    try:
        import certifi
        os.environ.setdefault("SSL_CERT_FILE", certifi.where())
    except Exception:
        pass


def _imp():
    try:
        import yt_dlp
        return yt_dlp
    except Exception:
        return None


if os.path.isfile(UPD) and zipfile.is_zipfile(UPD):
    sys.path.insert(0, UPD)
yt_dlp = _imp()
if yt_dlp is None:
    if UPD in sys.path:
        sys.path.remove(UPD)
    for k in [k for k in sys.modules if k.startswith("yt_dlp")]:
        del sys.modules[k]
    yt_dlp = _imp()
if yt_dlp is None and not ANDROID:
    subprocess.call([sys.executable, "-m", "pip", "install", "-U", "yt-dlp"])
    yt_dlp = _imp()

FF = shutil.which("ffmpeg") is not None
LOCK = threading.RLock()
SF, JF = os.path.join(DATA, "settings.json"), os.path.join(DATA, "jobs.json")


def jload(p, d):
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return d


def jsave(p, o):
    try:
        with open(p + ".tmp", "w", encoding="utf-8") as f:
            json.dump(o, f, ensure_ascii=False)
        os.replace(p + ".tmp", p)
    except Exception:
        pass


SET = {"folder": "", "parallel": 2, "limit": 0, "mp4": False}
SET.update(jload(SF, {}))
JOBS = {}
for _j in jload(JF, []):
    if _j.get("status") in ("queued", "downloading", "processing"):
        _j["status"] = "queued"  # استئناف تلقائي بعد إعادة التشغيل
    JOBS[_j["id"]] = _j
UP = {"s": ""}


def ok_dir(p):
    try:
        os.makedirs(p, exist_ok=True)
        t = os.path.join(p, ".w")
        open(t, "w").close()
        os.remove(t)
        return True
    except Exception:
        return False


def outdir():
    h = os.path.expanduser("~")
    c = [SET["folder"]] if SET["folder"] else []
    c += ["/storage/emulated/0/Download/YT-Downloader", os.path.join(h, "storage/downloads/YT-Downloader")]
    m = re.search(r"/data/(?:user/\d+|data)/([^/]+)/", DATA + "/")
    if m:
        c.append("/storage/emulated/0/Android/data/%s/files/YT-Downloader" % m.group(1))
    c.append(os.path.join(h, "YT-Downloader"))
    for p in c:
        if p and ok_dir(p):
            return p
    return h


def save():
    with LOCK:
        jsave(JF, [{k: v for k, v in j.items() if k[0] != "_"} for j in JOBS.values()])


def base():
    o = {"quiet": True, "no_warnings": True, "noplaylist": True, "retries": 10, "fragment_retries": 10,
         "continuedl": True, "concurrent_fragment_downloads": 4, "socket_timeout": 30,
         "windowsfilenames": ANDROID}
    if shutil.which("node"):
        o["js_runtimes"] = {"node": {}}
    return o


def entry(e):
    u = e.get("url") or e.get("webpage_url") or ""
    if e.get("id") and not u.startswith("http"):
        u = "https://www.youtube.com/watch?v=" + e["id"]
    t = e.get("thumbnail") or ("https://i.ytimg.com/vi/%s/mqdefault.jpg" % e["id"] if "youtube" in u and e.get("id") else "")
    return {"url": u, "title": e.get("title") or u, "dur": e.get("duration") or 0, "thumb": t}


def flat(q):
    with yt_dlp.YoutubeDL({**base(), "skip_download": True, "extract_flat": "in_playlist",
                           "noplaylist": False, "playlistend": 300}) as y:
        i = y.extract_info(q, download=False)
    return {"kind": "list", "title": i.get("title") or q, "entries": [entry(e) for e in i.get("entries") or [] if e]}


def info(q):
    if not re.match(r"https?://", q):
        return flat("ytsearch15:" + q)  # ليس رابطاً = بحث
    if ("list=" in q and not re.search(r"[?&]v=", q)) or "/playlist" in q:
        return flat(q)
    with yt_dlp.YoutubeDL({**base(), "skip_download": True}) as y:
        i = y.extract_info(q, download=False)
    fm = i.get("formats") or []
    ok = lambda c: c not in (None, "none")
    sz = lambda f: f.get("filesize") or f.get("filesize_approx") or 0
    ab = max([sz(f) for f in fm if f.get("vcodec") == "none" and ok(f.get("acodec"))] or [0])
    hs, ph = {}, set()
    for f in fm:
        h = f.get("height")
        if h and ok(f.get("vcodec")):
            hs[h] = max(hs.get(h, 0), sz(f) + (0 if ok(f.get("acodec")) else ab))
            if ok(f.get("acodec")):
                ph.add(h)
    lg = {f["language"]: f.get("format_note") or "" for f in fm
          if f.get("vcodec") == "none" and ok(f.get("acodec")) and f.get("language")}
    return {"kind": "video", "url": q, "title": i.get("title"), "thumb": i.get("thumbnail"),
            "dur": int(i.get("duration") or 0), "by": i.get("uploader") or "",
            "heights": [{"h": h, "size": s, "p": h in ph} for h, s in sorted(hs.items(), reverse=True)],
            "langs": [{"code": k, "note": v} for k, v in sorted(lg.items())],
            "subs": sorted((i.get("subtitles") or {}).keys()),
            "auto": len(i.get("automatic_captions") or {}), "ff": FF}


class Cancel(Exception):
    pass


def schedule():
    with LOCK:
        n = sum(1 for j in JOBS.values() if j.get("_run"))
        for j in sorted(JOBS.values(), key=lambda x: x.get("t", 0)):
            if n >= SET["parallel"]:
                break
            if j["status"] == "queued" and not j.get("_run"):
                j["_run"] = True
                n += 1
                threading.Thread(target=run, args=(j,), daemon=True).start()


def run(j):
    try:
        dl(j)
    finally:
        j["_run"] = False
        save()
        schedule()


def dl(j):
    r, o, st, files = j["req"], base(), {"fin": []}, []
    j.update(status="downloading", error="", cancel=False, speed=0, eta=0)
    save()

    def hook(d):
        if j["cancel"]:
            raise Cancel()
        if d["status"] == "downloading":
            t = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
            g = d.get("downloaded_bytes", 0)
            rf = (d.get("info_dict") or {}).get("requested_formats") or []
            tot = sum(f.get("filesize") or f.get("filesize_approx") or 0 for f in rf)
            p = (sum(st["fin"]) + g) * 100 / tot if tot else (g * 100 / t if t else 0)
            j.update(status="downloading", pct=round(min(p, 99.5), 1), speed=d.get("speed") or 0, eta=d.get("eta") or 0)
        elif d["status"] == "finished":
            st["fin"].append(d.get("total_bytes") or d.get("downloaded_bytes") or 0)

    def pph(d):
        j["status"] = "processing"
        if j["cancel"]:
            raise Cancel()

    h = int(r.get("h") or 0)
    hf = "[height<=%d]" % h if h else ""
    lang = r.get("lang")
    a = "ba[language=%s]" % lang if lang else "ba"
    pps = []
    if r.get("mode") == "a":
        if r.get("kind") == "mp3" and FF:
            o["format"] = a + "/ba/b"
            pps.append({"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"})
        else:
            o["format"] = "%s[ext=m4a]/ba[ext=m4a]/%s/ba" % (a, a)
    elif FF:
        o["format"] = "bv*%s+%s/bv*%s+ba/b%s/b" % (hf, a, hf, hf)
        o["merge_output_format"] = "mp4" if SET["mp4"] else "mkv"
    else:
        o["format"] = "b%s/b" % hf  # بدون ffmpeg: ملف جاهز فيديو+صوت
    subs = r.get("subs") or []
    if subs:
        o.update(writesubtitles=True, writeautomaticsub=True, subtitleslangs=subs, subtitlesformat="srt/vtt/best")
        if r.get("mode") != "a" and r.get("embed") and FF:
            pps.append({"key": "FFmpegEmbedSubtitle"})
    if SET["limit"]:
        o["ratelimit"] = int(SET["limit"]) * 1024
    o.update(outtmpl=os.path.join(outdir(), "%(title).100s.%(ext)s"), progress_hooks=[hook],
             postprocessor_hooks=[pph], post_hooks=[files.append], postprocessors=pps)
    try:
        with yt_dlp.YoutubeDL(o) as y:
            y.download([r["url"]])
        j.update(status="done", pct=100, speed=0, eta=0, files=files)
    except Exception as e:
        if j["cancel"]:
            j["status"] = "paused"
        else:
            j.update(status="error", error=str(e)[-250:])


def rm(j, files):
    if files:
        for f in j.get("files", []):
            try:
                os.remove(f)
            except Exception:
                pass
    JOBS.pop(j["id"], None)


def update():
    def w():
        try:
            UP["s"] = "جاري التحديث..."
            urllib.request.urlretrieve("https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp", UPD + ".tmp")
            if not zipfile.is_zipfile(UPD + ".tmp"):
                raise Exception("ملف غير صالح")
            os.replace(UPD + ".tmp", UPD)
            UP["s"] = "تم التحديث - أعد تشغيل التطبيق"
        except Exception as e:
            UP["s"] = "فشل التحديث: " + str(e)[:80]
    threading.Thread(target=w, daemon=True).start()


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def out(self, code, body, ct="application/json"):
        b = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ct + "; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def safe(self):  # حماية من طلبات المواقع الأخرى / DNS rebinding
        h, o = self.headers.get("Host", ""), self.headers.get("Origin")
        return h.split(":")[0] in ("127.0.0.1", "localhost") and (not o or urllib.parse.urlparse(o).netloc == h)

    def do_GET(self):
        if not self.safe():
            return self.out(403, "{}")
        if self.path == "/api/jobs":
            with LOCK:
                js = [{k: v for k, v in j.items() if k[0] != "_" and k != "req"} for j in JOBS.values()]
            self.out(200, json.dumps({"jobs": sorted(js, key=lambda x: -x.get("t", 0))}))
        elif self.path == "/api/settings":
            v = getattr(getattr(yt_dlp, "version", None), "__version__", "?")
            self.out(200, json.dumps({**SET, "dir": outdir(), "ff": FF, "ver": v, "up": UP["s"]}))
        else:
            self.out(200, PAGE, "text/html")

    def do_POST(self):
        if not self.safe() or "json" not in self.headers.get("Content-Type", ""):
            return self.out(403, "{}")
        try:
            d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            p, res = self.path, {}
            if p == "/api/info":
                res = info(d["url"].strip())
            elif p == "/api/download":
                for it in d["items"]:
                    i = uuid.uuid4().hex[:8]
                    JOBS[i] = {"id": i, "title": it.get("title") or it["url"], "status": "queued", "pct": 0,
                               "speed": 0, "eta": 0, "error": "", "cancel": False, "t": time.time(),
                               "req": {**d["opts"], "url": it["url"]}}
                save()
                schedule()
            elif p == "/api/cancel":
                j = JOBS[d["id"]]
                j["cancel"] = True
                if not j.get("_run"):
                    j["status"] = "paused"
                save()
            elif p in ("/api/resume", "/api/resumeall"):
                for j in list(JOBS.values()):
                    if (p == "/api/resumeall" or j["id"] == d.get("id")) and j["status"] in ("paused", "error"):
                        j["status"] = "queued"
                save()
                schedule()
            elif p == "/api/remove":
                j = JOBS.get(d["id"])
                if j and not j.get("_run"):
                    rm(j, d.get("files"))
                    save()
            elif p == "/api/clear":
                for j in [j for j in JOBS.values() if j["status"] == "done"]:
                    rm(j, False)
                save()
            elif p == "/api/settings":
                SET.update(folder=(d.get("folder") or "").strip(), parallel=max(1, min(5, int(d.get("parallel") or 2))),
                           limit=max(0, int(d.get("limit") or 0)), mp4=bool(d.get("mp4")))
                jsave(SF, SET)
                schedule()
            elif p == "/api/update":
                update()
            self.out(200, json.dumps(res))
        except Exception as e:
            self.out(500, json.dumps({"error": str(e)[-250:]}))


def is_up():
    try:
        urllib.request.urlopen("http://127.0.0.1:%d/api/jobs" % PORT, timeout=1)
        return True
    except Exception:
        return False


def serve():
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", PORT), H)
    except OSError:
        return False  # يعمل بالفعل
    schedule()
    srv.serve_forever()
