# -*- coding: utf-8 -*-
"""core.py - محرّك المحمّل: سيرفر محلي + yt-dlp (يعمل على Termux / Pydroid / APK)"""
import json, os, re, shutil, subprocess, sys, threading, time, uuid, zipfile
import urllib.request, urllib.parse, traceback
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


yt_dlp = None
READY = threading.Event()
PEND = {"reload": False}


def _imp():
    try:
        import yt_dlp as m
        return m
    except Exception:
        return None


def load_ytdlp(fresh=False):  # يُحمَّل في الخلفية كي يفتح السيرفر فوراً
    global yt_dlp
    if fresh:
        READY.clear()
        for k in [k for k in sys.modules if k.startswith("yt_dlp")]:
            del sys.modules[k]
    if os.path.isfile(UPD) and zipfile.is_zipfile(UPD) and UPD not in sys.path:
        sys.path.insert(0, UPD)
    m = _imp()
    if m is None:
        if UPD in sys.path:
            sys.path.remove(UPD)
        for k in [k for k in sys.modules if k.startswith("yt_dlp")]:
            del sys.modules[k]
        m = _imp()
    if m is None and not ANDROID:
        subprocess.call([sys.executable, "-m", "pip", "install", "-U", "yt-dlp"])
        m = _imp()
    if m:
        yt_dlp = m
    READY.set()


def ytd():
    READY.wait(90)
    return yt_dlp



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


DEF = {"folder": "", "subdir": "none", "mode": "v", "h": "0", "container": "mkv", "parallel": 2, "limit": 0,
       "wifi": False, "retries": 10, "timeout": 30, "frag": 4, "minfree": 0, "after": "hide",
       "autoupd": "weekly", "last_check": 0}
SET = dict(DEF)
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


class Q:
    def debug(self, m): pass
    warning = error = info = debug


def sslctx():
    import ssl
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ssl.create_default_context()


def fetch(url, path):
    with urllib.request.urlopen(url, context=sslctx(), timeout=60) as r, open(path, "wb") as f:
        shutil.copyfileobj(r, f)


def base():
    o = {"logger": Q(), "noprogress": True, "consoletitle": False, "no_color": True, "quiet": True, "no_warnings": True, "noplaylist": True, "retries": int(SET["retries"]),
         "fragment_retries": int(SET["retries"]), "continuedl": True,
         "concurrent_fragment_downloads": int(SET["frag"]), "socket_timeout": int(SET["timeout"]),
         "windowsfilenames": ANDROID}
    if shutil.which("node"):
        o["js_runtimes"] = {"node": {}}
    return o


def tt(t):
    return re.sub(r"\s+", " ", str(t or "")).strip()


def entry(e):
    u = e.get("url") or e.get("webpage_url") or ""
    if e.get("id") and not u.startswith("http"):
        u = "https://www.youtube.com/watch?v=" + e["id"]
    t = e.get("thumbnail") or ("https://i.ytimg.com/vi/%s/hqdefault.jpg" % e["id"] if "youtube" in u and e.get("id") else "")
    return {"url": u, "title": tt(e.get("title")) or u, "dur": e.get("duration") or 0, "thumb": t}


def flat(q):
    with ytd().YoutubeDL({**base(), "skip_download": True, "extract_flat": "in_playlist",
                           "noplaylist": False, "playlistend": 300}) as y:
        i = y.extract_info(q, download=False)
    return {"kind": "list", "title": tt(i.get("title")) or q, "entries": [entry(e) for e in i.get("entries") or [] if e]}


def info(q):
    if not re.match(r"https?://", q):
        return flat("ytsearch15:" + q)  # ليس رابطاً = بحث
    if ("list=" in q and not re.search(r"[?&]v=", q)) or "/playlist" in q:
        return flat(q)
    with ytd().YoutubeDL({**base(), "skip_download": True}) as y:
        i = y.extract_info(q, download=False)
    fm = i.get("formats") or []
    ok = lambda c: c not in (None, "none")
    sz = lambda f: f.get("filesize") or f.get("filesize_approx") or 0
    ab = max([sz(f) for f in fm if f.get("vcodec") == "none" and ok(f.get("acodec"))] or [0])
    hs = {}
    for f in fm:
        h = f.get("height")
        if h and ok(f.get("vcodec")):
            e = hs.setdefault(h, {"h": h, "w": f.get("width") or 0, "fps": 0, "size": 0, "p": False, "m": False})
            e["fps"] = max(e["fps"], f.get("fps") or 0)
            e["size"] = max(e["size"], sz(f) + (0 if ok(f.get("acodec")) else ab))
            e["p"] = e["p"] or ok(f.get("acodec"))
            e["m"] = e["m"] or f.get("ext") == "mp4"
    yt = "youtube" in (i.get("extractor_key") or "").lower()  # الدبلجة ليوتيوب فقط
    lg = {f["language"]: 1 for f in fm if yt and f.get("vcodec") == "none" and ok(f.get("acodec")) and f.get("language")}
    hl = [{"h": e["h"], "size": e["size"], "p": e["p"], "m": e["m"],
           "label": "%dp%s" % (min(e["w"], e["h"]) if e["w"] else e["h"], int(e["fps"]) if e["fps"] > 30 else "")}
          for e in sorted(hs.values(), key=lambda e: -e["h"])]
    return {"kind": "video", "url": i.get("webpage_url") or q, "title": tt(i.get("title")) or q,
            "thumb": ("https://i.ytimg.com/vi/%s/hqdefault.jpg" % i["id"]) if yt and i.get("id") else i.get("thumbnail"),
            "dur": int(i.get("duration") or 0), "by": tt(i.get("uploader")), "yt": yt, "ab": ab, "heights": hl,
            "langs": [{"code": k} for k in sorted(lg)], "subs": sorted((i.get("subtitles") or {}).keys()),
            "auto": len(i.get("automatic_captions") or {}), "ff": FF, "mux": ANDROID and not FF}


class Cancel(Exception):
    pass


def schedule():
    apply_reload()
    with LOCK:
        n = sum(1 for j in JOBS.values() if j.get("_run"))
        for j in sorted(JOBS.values(), key=lambda x: x.get("t", 0)):
            if n >= SET["parallel"]:
                break
            if j["status"] == "queued" and not j.get("_run") and net_ok():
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


def mux(v, a, out):  # دمج فيديو MP4 (H.264) مع صوت M4A (AAC) بأدوات أندرويد نفسها بدون ffmpeg
    from jnius import autoclass
    ME, MM = autoclass("android.media.MediaExtractor"), autoclass("android.media.MediaMuxer")
    BI, BB = autoclass("android.media.MediaCodec$BufferInfo"), autoclass("java.nio.ByteBuffer")
    m = MM(out, 0)  # 0 = MPEG_4
    ex = []
    for p, kind in ((v, "video/"), (a, "audio/")):
        e = ME()
        e.setDataSource(p)
        for t in range(e.getTrackCount()):
            f = e.getTrackFormat(t)
            if str(f.getString("mime")).startswith(kind):
                e.selectTrack(t)
                ex.append((e, m.addTrack(f)))
                break
        else:
            raise Exception("لا يوجد مسار " + kind)
    m.start()
    buf, info = BB.allocate(4 << 20), BI()
    for e, t in ex:
        while True:
            n = e.readSampleData(buf, 0)
            if n < 0:
                break
            info.set(0, n, e.getSampleTime(), e.getSampleFlags())
            m.writeSampleData(t, buf, info)
            e.advance()
        e.release()
    m.stop()
    m.release()


FRIENDLY = [("Requested format is not available", "لا يوجد ملف جاهز (فيديو+صوت) لهذا الفيديو بدون ffmpeg. جرّب «صوت فقط» أو «ملفان منفصلان»"),
            ("Sign in to confirm", "يوتيوب يطلب تسجيل الدخول لهذا الفيديو"),
            ("Private video", "هذا الفيديو خاص"), ("Video unavailable", "الفيديو غير متاح"),
            ("HTTP Error 403", "رُفض الطلب (403) - حدّث yt-dlp من الإعدادات"),
            ("Unable to download", "تعذّر الاتصال بالموقع - تحقق من الشبكة")]


def dl(j):
    r, o, st, files = j["req"], base(), {"fin": []}, []
    j.update(status="downloading", error="", cancel=False, speed=0, eta=0, _net=False)
    save()

    def hook(d):
        if SET["wifi"] and time.time() - st.get("n", 0) > 8:
            st["n"] = time.time()
            if on_mobile():
                j["cancel"] = True
                j["_net"] = True
        if j["cancel"]:
            raise Cancel()
        ii = d.get("info_dict") or {}
        if ii.get("title") and not j.get("tfix"):  # تصحيح الاسم والصورة من بيانات الفيديو الفعلية
            j.update(title=ii["title"], tfix=1)
            if ii.get("thumbnail") and not j.get("thumb"):
                j["thumb"] = ii["thumbnail"]
        if d["status"] == "downloading":
            t = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
            g = d.get("downloaded_bytes", 0)
            rf = (d.get("info_dict") or {}).get("requested_formats") or []
            tot = sum(f.get("filesize") or f.get("filesize_approx") or 0 for f in rf)
            p = (sum(st["fin"]) + g) * 100 / tot if tot else (g * 100 / t if t else 0)
            j.update(status="downloading", pct=round(min(p, 99.5), 1), speed=d.get("speed") or 0, eta=d.get("eta") or 0)
        elif d["status"] == "finished":
            st["fin"].append(d.get("total_bytes") or d.get("downloaded_bytes") or 0)
            st.setdefault("fl", []).append(d.get("filename"))

    def pph(d):
        j["status"] = "processing"
        if j["cancel"]:
            raise Cancel()

    h = int(r.get("h") or 0)
    hf = "[height<=%d]" % h if h else ""
    lang = r.get("lang")
    a = "ba[language=%s]" % lang if lang else "ba"
    pps = []
    use_mux = ANDROID and not FF and r.get("mode") != "a" and not r.get("sep")
    if r.get("mode") == "a":
        if r.get("kind") == "mp3" and FF:
            o["format"] = a + "/ba/b"
            pps.append({"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"})
        else:
            o["format"] = "%s[ext=m4a]/ba[ext=m4a]/%s/ba" % (a, a)
    elif FF:
        o["format"] = "bv*%s+%s/bv*%s+ba/b%s/b" % (hf, a, hf, hf)
        o["merge_output_format"] = SET["container"]
    elif use_mux:  # أندرويد بدون ffmpeg: فيديو MP4 + صوت M4A ثم دمج بأدوات النظام
        o["format"] = "bv*[ext=mp4]%s+ba[ext=m4a]/b%s/b" % (hf, hf)
    else:
        o["format"] = "b%s/b" % hf  # بدون ffmpeg: ملف جاهز فيديو+صوت
    subs = r.get("subs") or []
    if subs:
        o.update(writesubtitles=True, writeautomaticsub=True, subtitleslangs=subs, subtitlesformat="srt/vtt/best")
        if r.get("mode") != "a" and r.get("embed") and FF:
            pps.append({"key": "FFmpegEmbedSubtitle"})
    if SET["limit"]:
        o["ratelimit"] = int(SET["limit"]) * 1024
    sub = {"type": "Audio" if r.get("mode") == "a" else "Video", "uploader": "%(uploader).60s"}.get(SET["subdir"], "")
    o.update(outtmpl=os.path.join(outdir(), sub, "%(title).100s.%(ext)s"), progress_hooks=[hook],
             postprocessor_hooks=[pph], post_hooks=[files.append], postprocessors=pps)
    try:
        if SET["minfree"] and shutil.disk_usage(outdir()).free < int(SET["minfree"]) * 1048576:
            raise Exception("المساحة الحرة أقل من الحد المحدد في الإعدادات")
        passes = [("", o["format"])]
        if r.get("sep") and r.get("mode") != "a" and not FF:  # بدون ffmpeg: ملف للفيديو وملف للصوت
            passes = [(" [فيديو]", "bv*%s/bv" % hf), (" [صوت]", "%s/ba" % a)]
        for k, (suf, fm) in enumerate(passes):
            oo = dict(o, format=fm, outtmpl=o["outtmpl"].replace(".%(ext)s", suf + ".%(ext)s"))
            if k:
                st["fin"] = []
            with ytd().YoutubeDL(oo) as y:
                y.download([r["url"]])
        fl = [x for x in st.get("fl", []) if x and os.path.isfile(x)]
        if use_mux and len(fl) == 2:
            j["status"] = "processing"
            v, a2 = fl
            if v.lower().endswith(".m4a"):
                v, a2 = a2, v
            out = re.sub(r"\.f[\w-]+\.\w+$", "", v) + ".mp4"
            mux(v, a2, out)
            for x in (v, a2):
                try:
                    os.remove(x)
                except Exception:
                    pass
            files = [out]
        j.update(status="done", pct=100, speed=0, eta=0, files=files)
    except Exception as e:
        if j["cancel"]:
            j["status"] = "paused"
        else:
            try:
                open(os.path.join(DATA, "last_error.log"), "w", encoding="utf-8").write(traceback.format_exc())
            except Exception:
                pass
            m = str(e).strip() or type(e).__name__
            for k2, v2 in FRIENDLY:
                if k2 in m:
                    m = v2
                    break
            else:
                m = "تعذّر التحميل: " + m[:140] if len(m) < 300 else "تعذّر التحميل لسبب غير متوقع"
            j.update(status="error", error=m[:200])


def rm(j, files):
    if files:
        for f in j.get("files", []):
            try:
                os.remove(f)
            except Exception:
                pass
    JOBS.pop(j["id"], None)


URL_YT = "https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp"


def ver():
    return getattr(getattr(yt_dlp, "version", None), "__version__", "...")


def on_mobile():
    if not ANDROID:
        return False
    try:
        from jnius import autoclass
        c = autoclass("org.kivy.android.PythonService").mService or autoclass("org.kivy.android.PythonActivity").mActivity
        n = c.getSystemService("connectivity").getActiveNetworkInfo()
        return bool(n and n.getType() == 0)
    except Exception:
        return False


def net_ok():
    return not (SET["wifi"] and on_mobile())


def apply_reload():  # تطبيق نسخة yt-dlp الجديدة بدون إعادة تشغيل عند خلو التحميلات
    if not PEND["reload"]:
        return
    with LOCK:
        if any(j.get("_run") for j in JOBS.values()):
            return
        PEND["reload"] = False
        try:
            import zipimport
            zipimport._zip_directory_cache.pop(UPD, None)
            sys.path_importer_cache.pop(UPD, None)
        except Exception:
            pass
        load_ytdlp(True)
        UP["s"] = "تم التحديث إلى " + ver()


def update():
    def w():
        try:
            UP["s"] = "جاري التحديث..."
            fetch(URL_YT, UPD + ".tmp")
            if not zipfile.is_zipfile(UPD + ".tmp"):
                raise Exception("ملف غير صالح")
            os.replace(UPD + ".tmp", UPD)
            SET["last_check"] = time.time()
            jsave(SF, SET)
            PEND["reload"] = True
            UP["s"] = "تم التنزيل، يُطبَّق عند خلو التحميلات"
            apply_reload()
        except Exception as e:
            UP["s"] = "فشل التحديث: " + str(e)[:80]
    threading.Thread(target=w, daemon=True).start()


def auto_update():
    iv = {"launch": 0, "daily": 86400, "weekly": 604800}.get(SET["autoupd"])
    if iv is None or time.time() - SET["last_check"] < iv:
        return
    try:
        tag = json.load(urllib.request.urlopen("https://api.github.com/repos/yt-dlp/yt-dlp/releases/latest", timeout=15, context=sslctx()))["tag_name"]
        READY.wait(60)
        if tag != ver():
            update()
        else:
            SET["last_check"] = time.time()
            jsave(SF, SET)
    except Exception:
        pass


def tick():  # استئناف ما أوقفته قاعدة "Wi-Fi فقط" عند عودة الشبكة
    while True:
        time.sleep(15)
        if net_ok():
            for j in list(JOBS.values()):
                if j.get("_net") and j["status"] == "paused":
                    j["_net"] = False
                    j["status"] = "queued"
            schedule()


def clean():
    n = 0
    for root, _, fs in os.walk(outdir()):
        for f in fs:
            if f.endswith((".part", ".ytdl", ".temp")):
                try:
                    os.remove(os.path.join(root, f))
                    n += 1
                except Exception:
                    pass
    return n


UI = {"hide": False, "pick": False, "storage": False}  # جسر بين الصفحة والتطبيق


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
        elif self.path == "/api/ui":
            f = dict(UI)
            UI.update(hide=False, pick=False, storage=False)
            self.out(200, json.dumps(f))
        elif self.path == "/api/settings":
            d = outdir()
            try:
                free = shutil.disk_usage(d).free
            except Exception:
                free = 0
            self.out(200, json.dumps({**SET, "dir": d, "ff": FF, "ver": ver(), "up": UP["s"], "free": free}))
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
                    JOBS[i] = {"id": i, "title": tt(it.get("title")) or it["url"], "thumb": it.get("thumb") or "",
                               "mode": d["opts"].get("mode", "v"), "q": d["opts"].get("lab") or d["opts"].get("h", ""), "status": "queued", "pct": 0,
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
                SET.update({k: v for k, v in d.items() if k in DEF and k != "last_check"})
                jsave(SF, SET)
                schedule()
            elif p in ("/api/hide", "/api/pick", "/api/storage"):
                UI[p[5:]] = True
            elif p == "/api/clean":
                res = {"n": clean()}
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
    threading.Thread(target=load_ytdlp, daemon=True).start()
    schedule()
    threading.Thread(target=tick, daemon=True).start()
    threading.Thread(target=auto_update, daemon=True).start()
    srv.serve_forever()
